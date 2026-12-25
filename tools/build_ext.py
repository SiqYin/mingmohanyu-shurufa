#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把搜狗擴展詞庫與 essay.txt 核心詞彙編入 Lua 短語資料 lua/xiru_phrases.lua。

五大升級（徹底根治「心神不寧被擠到第 11 位」與非標準字形混入）：
  1. 負對數機率評分：徹底取代舊版 10^12 固定底分（避免 2+2 拆段 2×10^12 > 單一 4 字成語 1×10^12 的反轉 Bug）；
     改為 score = round(1000 * log10(ew / 1e8))（範圍約 -8000..-1500，配合 Lua DP 切分懲罰 -600）。
  2. 罕音隔離索引：建立「長度|首音節」分區時排除 Tier 4（罕見／疑誤音，如 馬 sin1、武 fu1、就 liang4、東 dang1），
     從源頭杜絕罕音拼詞汙染常用音節。
  3. 去噪＋補漏：
     - 保留 sougouciku.dict.yaml 全部有效 2–8 字詞條；
     - 補入 essay.txt 中 freq >= 500 的全部 2–8 字核心常用詞彙（補齊 事情/別人/回來/心神/不寧 等缺失基礎詞）；
     - 對 luna_pinyin.sogou.dict.yaml 僅保留在 essay.txt 中有詞頻者（ew > 0），剔除 46,207 條無詞頻冷僻雙字人名（如 馬信/馬辰）。
  4. 純淨 Rime 官方標準繁體映射：詞條先經 OpenCC STPhrases/STCharacters 簡轉繁，再統一套用 build_dict.py 的 std_map
     （確保 群→羣、峰→峯、麵→麪、衛→衞、強→强、為→爲、裡→裏、眾→衆、啟→啓 100% 一致，杜絕非標準字形殘留）。
  5. PH.read 按優先級降序輸出 4 欄格式：base,tone,pre,tier，供 Lua 執行期做讀音層級懲罰與存古決勝。

輸入：
  tools/char_readings.tsv     由 tools/build_dict.py 生成（含層級與優先分）
  tools/.cache/essay.txt      Rime 官方詞頻表
  sougouciku.dict.yaml        小型搜狗擴展詞库
  luna_pinyin.sogou.dict.yaml 大型搜狗擴展詞庫
輸出：
  lua/xiru_phrases.lua
"""
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
READINGS = ROOT / "tools" / "char_readings.tsv"
OUT = ROOT / "lua" / "xiru_phrases.lua"

sys.path.insert(0, str(ROOT / "tools"))
from build_dict import is_han, load_opencc, build_rime_standard_map  # noqa: E402

CORPUS_N = 10 ** 8
ESSAY_ADD_MIN_FREQ = 500


def load_st_phrases():
    """載入 OpenCC STPhrases.txt（若本機套件內建則讀取），用於詞組級精準簡轉繁。"""
    p = CACHE / "STPhrases.txt"
    if not p.exists() or p.stat().st_size == 0:
        try:
            import opencc
            cand = Path(opencc.__file__).resolve().parent / "dictionary" / "STPhrases.txt"
            if cand.exists() and cand.stat().st_size > 0:
                p = cand
        except Exception:
            pass
    phrases = {}
    if p.exists():
        max_len = 1
        for ln in p.read_text("utf-8").splitlines():
            if not ln or ln.startswith("#"):
                continue
            parts = ln.split("\t")
            if len(parts) == 2 and parts[0] and parts[1]:
                src = parts[0].strip()
                tgt = parts[1].split()[0].strip()
                if len(src) >= 2 and src != tgt and len(src) <= 8:
                    phrases[src] = tgt
                    if len(src) > max_len:
                        max_len = len(src)
        return phrases, max_len
    return {}, 1


def phrase_score(ew, charsum):
    """負對數機率整數分數（越大越常見，全為負數，可直接作為 Viterbi DP 加總分）。"""
    if ew > 0:
        p = min(ew, CORPUS_N - 1) / float(CORPUS_N)
        return int(round(1000.0 * math.log10(p)))
    # 無 essay 詞頻者（僅來自 sougouciku）：落在 -8000..-7750，低於一切有 essay 詞頻之詞語
    return -8000 + min(250, int(40.0 * math.log10(max(1, charsum))))


def main():
    # 1. 載入字音表（保持 build_dict.py 的優先級降序排列）
    readings = defaultdict(list)  # ch -> [(base, tone, pre, tier, pri)]
    count = 0
    for line in READINGS.read_text("utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) < 5:
            continue
        ch, base, tone, pre = p[0], p[1], p[2], p[3]
        tier = int(p[5]) if len(p) >= 6 else 1
        pri = int(p[6]) if len(p) >= 7 else 4000
        readings[ch].append((base, tone, pre, tier, pri))
        count += 1
    chars = set(readings)

    # 2. 載入 OpenCC 官方標準繁體映射（與 build_dict.py 完全一致）
    hk = load_opencc("HKVariants.txt")
    hk_rev = load_opencc("HKVariantsRev.txt")
    tw = load_opencc("TWVariants.txt")
    tw_rev = load_opencc("TWVariantsRev.txt")
    jp = load_opencc("JPVariants.txt")
    st = load_opencc("STCharacters.txt")
    ts_list = load_opencc("TSCharacters.txt")
    std_map, _ = build_rime_standard_map(hk, hk_rev, tw, tw_rev, jp, st, ts_list)
    st_phrases, max_stp = load_st_phrases()

    # 構建統一單字標準化映射：優先 std_map（嚴格 OpenCC 官方標準繁體）；
    # 若為簡體則先走 st（單目標）再走 std_map；若目標不在字表則退回原字（若原字在字表）。
    norm_char_cache = {}

    def norm_char(ch):
        if ch in norm_char_cache:
            return norm_char_cache[ch]
        res = None
        cand = std_map.get(ch, ch)
        if cand in chars:
            res = cand
        elif ch in chars:
            res = ch
        else:
            # 僅允許單步簡->繁 / 港台異體->標準繁體映射
            st_vs = st.get(ch)
            if st_vs and len(st_vs) == 1:
                c2 = std_map.get(st_vs[0], st_vs[0])
                if c2 in chars:
                    res = c2
                elif st_vs[0] in chars:
                    res = st_vs[0]
            if res is None:
                for rev_tb in (hk_rev, tw_rev):
                    vs = rev_tb.get(ch)
                    if vs:
                        for v in vs:
                            c2 = std_map.get(v, v)
                            if c2 in chars:
                                res = c2
                                break
                            if v in chars:
                                res = v
                                break
                    if res is not None:
                        break
        norm_char_cache[ch] = res
        return res

    def normalize_phrase(raw_ph):
        """詞組級簡轉繁（若有 STPhrases 命中）+ 逐字統一轉為 Rime 官方標準繁體。"""
        s = raw_ph
        if st_phrases:
            out = []
            i = 0
            n = len(s)
            while i < n:
                matched = False
                for l in range(min(max_stp, n - i), 1, -1):
                    sub = s[i:i + l]
                    if sub in st_phrases:
                        out.append(st_phrases[sub])
                        i += l
                        matched = True
                        break
                if not matched:
                    out.append(s[i])
                    i += 1
            s = "".join(out)
        out_ch = []
        for ch in s:
            if not is_han(ch):
                return None
            rep = norm_char(ch)
            if rep is None:
                return None
            out_ch.append(rep)
        return "".join(out_ch)

    # 3. 讀取 essay.txt 詞頻表
    freq = {}
    epath = CACHE / "essay.txt"
    if epath.exists():
        for line in epath.read_text("utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2 and parts[1].strip().isdigit():
                freq[parts[0]] = int(parts[1].strip())
    print(f"字表字頭 {len(chars)}、字音 {count}、essay 總詞條 {len(freq)}、STPhrases {len(st_phrases)}")

    # 彙總所有候選詞 -> 取最大有效 essay 詞頻
    phrase_ew = {}  # norm_ph -> max essay freq seen
    stats = defaultdict(int)

    def register_phrase(raw_ph, source_tag, require_essay=False, min_essay=1):
        stats[f"{source_tag}_in"] += 1
        if len(raw_ph) < 2 or len(raw_ph) > 8:
            stats["length"] += 1
            return
        if not all(is_han(c) for c in raw_ph):
            stats["nonhan"] += 1
            return
        ph = normalize_phrase(raw_ph)
        if ph is None or len(ph) < 2 or len(ph) > 8:
            stats["unmappable"] += 1
            return
        ew = max(freq.get(ph, 0), freq.get(raw_ph, 0))
        if require_essay and ew < min_essay:
            stats["pruned_no_essay"] += 1
            return
        old = phrase_ew.get(ph)
        if old is None or ew > old:
            phrase_ew[ph] = ew
            if old is None:
                stats[f"{source_tag}_kept"] += 1

    # 來源 A：sougouciku.dict.yaml（全部有效 2–8 字詞條）
    sogou_small = ROOT / "sougouciku.dict.yaml"
    started = False
    for raw in sogou_small.read_text("utf-8").splitlines():
        line = raw.strip()
        if not started:
            if line == "...":
                started = True
            continue
        if not line or line.startswith("#"):
            continue
        w = raw.split("\t")[0].strip()
        if w:
            register_phrase(w, "small", require_essay=False)

    # 來源 B：luna_pinyin.sogou.dict.yaml（僅保留在 essay.txt 中有詞頻者，剔除冷僻雙字雜名）
    sogou_big = ROOT / "luna_pinyin.sogou.dict.yaml"
    started = False
    for raw in sogou_big.read_text("utf-8").splitlines():
        line = raw.strip()
        if not started:
            if line == "...":
                started = True
            continue
        if not line or line.startswith("#"):
            continue
        w = line
        if w:
            register_phrase(w, "big", require_essay=True, min_essay=1)

    # 來源 C：補入 essay.txt 中 freq >= ESSAY_ADD_MIN_FREQ 的核心常用詞（解決 事情/別人/回來/心神/不寧 等缺詞）
    for w, ef in freq.items():
        if ef >= ESSAY_ADD_MIN_FREQ and 2 <= len(w) <= 8:
            register_phrase(w, "essay", require_essay=True, min_essay=ESSAY_ADD_MIN_FREQ)

    # 4. 計算最終負對數分數
    phrases = {}
    for ph, ew in phrase_ew.items():
        charsum = sum(freq.get(c, 0) for c in ph)
        phrases[ph] = phrase_score(ew, charsum)

    # 5. 依「長度 + 首字讀音基礎碼」分區，並嚴格排除首字 Tier 4（罕見／疑誤音）
    sections = {}
    t4_blocked_idx = 0
    for ph, score in phrases.items():
        ch0 = ph[0]
        # 只允許非 Tier 4 的讀音作為首字索引鍵；若極端罕見字僅有 Tier 4（不應發生，單音字已保護），才回退
        rds0 = readings.get(ch0, [])
        bases_ok = sorted({b for b, t, pre, tier, pri in rds0 if tier < 4})
        if not bases_ok and rds0:
            bases_ok = sorted({b for b, t, pre, tier, pri in rds0})
        else:
            all_bases = {b for b, t, pre, tier, pri in rds0}
            t4_blocked_idx += len(all_bases - set(bases_ok))
        for base in bases_ok:
            sections.setdefault((len(ph), base), []).append((score, ph))

    data_parts = []
    idx_entries = []
    pos = 0
    for key in sorted(sections):
        ln, base = key
        items = sorted(sections[key], key=lambda x: (-x[0], x[1]))
        chunk = "".join(f"{ph}|{score}\n" for score, ph in items)
        blen = len(chunk.encode("utf-8"))
        idx_entries.append(f"{ln},{base},{pos},{blen}")
        data_parts.append(chunk)
        pos += blen

    syls = sorted({b for ch in readings for b, t, pre, tier, pri in readings[ch]})
    read_lines = []
    for ch in sorted(readings, key=ord):
        # 每字內部已按優先級降序排列，輸出 4 欄：base,tone,pre,tier
        items = ";".join(f"{b},{t},{pre},{tier}" for b, t, pre, tier, pri in readings[ch])
        read_lines.append(f"{ch}|{items}")

    out = (
        "-- lua/xiru_phrases.lua —— 擴展詞庫詞語與各字讀音表（供 lua/xiru.lua 的 phrase_translator 使用）\n"
        "-- 由 tools/build_ext.py 生成；評分為負對數機率（-8000..-1500），並已隔離 Tier 4 罕見首音。\n"
        "-- 結構：syl 音節表；index 分區索引（長度,首音節,起,長）；read 各字讀音（碼,調,寫法,層級）；data 分區詞表（詞|分）。\n"
        "return {\n"
        f'syl = "{"|".join(syls)}",\n'
        f'index = "{";".join(idx_entries)}",\n'
        "read = [==[\n" + "\n".join(read_lines) + "\n]==],\n"
        "data = [==[\n" + "".join(data_parts) + "]==],\n"
        "}\n"
    )
    OUT.write_text(out, encoding="utf-8")
    print(f"詞語 {len(phrases)}（{dict(stats)}）、分區 {len(sections)}、攔截首字 T4 索引 {t4_blocked_idx} 次")
    print(f"{OUT.name} 體積: {OUT.stat().st_size:,} bytes ({OUT.stat().st_size/1024/1024:.2f} MB)")


if __name__ == "__main__":
    main()
