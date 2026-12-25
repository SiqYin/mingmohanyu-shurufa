#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 tools/source.tsv（＋ tools/ai_derived.tsv ＋ tools/reading_priority.tsv）生成 Rime 詞庫與 Lua 預編輯資料。

字形標準化原則（純淨 OpenCC Standard Traditional 單步轉寫）：
  - 直接對齊 Rime 內建繁體標準（OpenCC Standard Traditional，即 HKVariants / TWVariants / JPVariants 左側原字體）；
  - 徹底廢棄「先轉台灣正體 → Big5/essay → Unihan kSemanticVariant BFS → SW/SY 吳語表」的舊拼湊鏈；
  - 嚴格排除條件詞組異體與不同義字（TW: 參/睪；JP: 缶/緒/遙；ST: 咤/戯）；
  - 原表同時收錄正體與異體時，兩字皆保留原表高權重與自身讀音；
  - 原表僅收異體、未收標準正體時，標準正體獲得原表高權重與全部讀音，同時保留原異體字形（較低權重）不丟失；
  - 嚴格阻止 AI 推導字與規範字之間的跨音合併（兩字形並存、各自保留自身讀音）。

字音優先級與分層權重原則（絕不刪除任何一條讀音）：
  - 讀取 tools/reading_priority.tsv（tier 1–4、priority 存古優先分）；
  - 結合 essay.txt 單字字頻對數平滑與 tier 係數：
      * 原表 Tier 1（常用主流音，存古優先）：100,000 ~ 400,000（同中古位存古異讀額外 +3,000）
      * 原表 Tier 2（合法次要多音／現代次讀）：基準分的 ~35%（約 15,000 ~ 80,000）
      * 原表 Tier 3（文言／切韻獨見冷僻讀音，如 潭 sin2、信 shîn1、下 hu3）：800 ~ 2,500
      * 原表 Tier 4（罕見異讀／刻本疑誤音，如 馬 sin1、武 fu1、就 liang4）：60 ~ 120（低於常用字與正常 AI 字，仍可單字查得）
      * AI Tier 1 = 220（存古加分至 240）、AI Tier 2 = 150、AI Tier 3 = 90、AI Tier 4 = 40
  - Lua RAW/MBASE 與 tools/char_readings.tsv 均按 priority 由高到低排序，確保預設注音與組詞選音優先取存古常用音。

輸出：
  xiruermuzi.word.dict.yaml   單字字音表（碼＝本體字母折合後的拼音＋調號數字）
  lua/xiru.lua                預編輯過濾器（含 漢字|基礎碼|聲調 -> 預編輯碼|帶調注音 對照）
  tools/readings.tsv          字頭讀音表（供 tools/build_reverse.py）
  tools/char_readings.tsv     字音全表（供 tools/build_ext.py，含層級與優先分）
  tools/char_normalization.tsv 西表原字 -> Rime 官方標準繁體對映表
"""
import collections
import csv
import math
import re
import shutil
import urllib.request
import zipfile  # noqa: F401
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "source.tsv"
CACHE = ROOT / "tools" / ".cache"
TEMPLATE = ROOT / "tools" / "xiru_filter_template.lua"
PRIORITY_TSV = ROOT / "tools" / "reading_priority.tsv"

TONES = "\u0304\u0302\u0300\u0301\u0306"
TONE_NUM = {"\u0304": 1, "\u0302": 2, "\u0300": 3, "\u0301": 4, "\u0306": 5}
INIT_PY = {
    "p": "b", "p͑": "p", "t": "d", "t͑": "t", "k": "g", "k͑": "k",
    "m": "m", "n": "n", "g": "ng", "c̹": "z", "c̹͑": "c", "ch": "zh", "c͑h": "ch",
    "f": "f", "v": "v", "s": "s", "x": "sh", "h": "h", "l": "l", "j": "r", "Ø": "",
}
R_INIT = {"ch", "c͑h", "x", "j"}

_OPEN = {
    "a": "a", "ai": "ai", "am": "ang", "an": "an", "ao": "au",
    "e": "é", "eam": "iang", "eao": "iau", "em": "eng", "eu": "eu",
    "ia": "ia", "iai": "iai", "iam": "iang", "iao": "iau", "ie": "ié",
    "ieu": "ieu", "iue": "yué", "iuen": "yuén", "ium": "iung", "iun": "yun", "iụ": "yu",
    "o": "o", "oa": "ua", "oai": "uai", "oam": "uang", "oei": "uei", "oen": "uen",
    "u": "u", "ua": "ua", "uai": "uai", "uam": "uang", "uan": "uan",
    "uei": "uei", "uem": "ueng", "ui": "ui", "um": "ung",
    "uo": "uo", "uon": "uon", "u̇": "y", "ụ": "û",
}
_ENTER = {
    "a": "aq", "e": "éq", "ė": "eq", "ia": "iaq", "ie": "iéq", "iė": "iq",
    "io": "ioq", "iȯ": "iuq", "iue": "yuéq", "iụ": "yuq", "o": "oq", "oa": "uaq",
    "ȯ": "uq", "ua": "uaq", "ue": "uéq", "uo": "uoq",
}
_ZERO_OPEN = {
    "i": "yi", "ia": "ya", "iai": "yai", "iam": "yang", "iao": "yau", "ie": "yé",
    "ien": "yén", "ieu": "yeu", "im": "ying", "in": "yin", "iuen": "yuén",
    "ium": "yung", "iun": "yun", "iụ": "yu", "o": "o", "u": "wu", "ua": "wa",
    "uai": "wai", "uam": "wang", "uan": "wan", "uei": "wei", "uen": "wen",
    "ui": "wei", "ul": "yl", "um": "wung", "uo": "wo", "uon": "won",
}
_ZERO_ENTER = {
    "ia": "yaq", "ie": "yéq", "iė": "yiq", "io": "yoq", "iȯ": "yiuq",
    "iue": "yuéq", "iụ": "yuq", "o": "oq", "ua": "waq", "uo": "woq", "uȯ": "wuq",
}

MANUAL_STD_NORM = {
    "甎": "磚", "塼": "磚", "𫭞": "磚",
    "畱": "留", "畄": "留",
    "䘏": "恤", "賉": "恤", "卹": "恤",
    "畆": "畝", "𤱈": "畝",
    "濵": "濱",
    "鎭": "鎮",
    "塡": "填",
    "娯": "娛",
    "奬": "獎",
    "揷": "插",
    "倂": "併",
}

TW_EXCLUDE = {"參", "睪"}
JP_EXCLUDE = {"缶", "緒", "遙"}
ST_EXCLUDE = {"咤", "戯"}


def strip_tone(f):
    return "".join(c for c in f if c not in TONES)


def tone_number(f):
    for m, n in TONE_NUM.items():
        if m in f:
            return n
    return 0


def pinyin_syllable(init, final):
    b = strip_tone(final)
    ru = "\u0306" in final
    tone = tone_number(final)
    if init == "Ø":
        name = _ZERO_ENTER.get(b) if ru else _ZERO_OPEN.get(b)
        if name is None:
            raise KeyError(("zero", b, ru))
        return name, tone
    r = init in R_INIT
    ip = INIT_PY[init]
    if ru:
        if b in _ENTER:
            pf = _ENTER[b]
        elif b == "oe":
            pf = "uéq" if init == "h" else "ueq"
        elif b == "u":
            pf = "uq"
        elif b == "u̇":
            pf = "ueq"
        elif b == "uȯ":
            pf = "uéq" if init == "k" else "uq"
        elif b == "ụ":
            pf = "yuq" if init == "s" else "ûq"
        else:
            raise KeyError(("enter", b, init))
    else:
        if b in _OPEN:
            pf = _OPEN[b]
        elif b == "en":
            pf = "én" if r else ("uen" if init == "v" else "en")
        elif b == "i":
            pf = "î" if r else "i"
        elif b == "ien":
            pf = "én" if r else "ién"
        elif b == "im":
            pf = "îng" if r else "ing"
        elif b == "in":
            pf = "în" if r else "in"
        elif b == "oan":
            pf = "uén" if init == "x" else "uan"
        elif b == "uen":
            pf = "uén" if r else "uen"
        elif b == "un":
            pf = "ûn" if r else "un"
        else:
            raise KeyError(("open", b, init))
    return ip + pf, tone


def fold(s):
    return (s.replace("û", "u").replace("î", "i").replace("é", "e")
             .replace("ü", "u").replace("ê", "e"))


def input_code(py, tone):
    base = fold(py)
    if base.endswith("q"):
        base = base[:-1]
    return base + str(tone)


def is_han(ch):
    o = ord(ch)
    return (0x3400 <= o <= 0x4DBF or 0x4E00 <= o <= 0x9FFF or 0xF900 <= o <= 0xFAFF
            or 0x20000 <= o <= 0x2A6DF or 0x2A700 <= o <= 0x2EBEF
            or 0x30000 <= o <= 0x3134F or 0x2F800 <= o <= 0x2FA1F)


def _find_local_opencc_dict(name):
    try:
        import opencc
        cand = Path(opencc.__file__).resolve().parent / "dictionary" / name
        if cand.exists() and cand.stat().st_size > 0:
            return cand
    except Exception:
        pass
    return None


def load_opencc(name):
    p = CACHE / name
    if not p.exists() or p.stat().st_size == 0:
        CACHE.mkdir(parents=True, exist_ok=True)
        local_src = _find_local_opencc_dict(name)
        if local_src is not None:
            shutil.copy2(local_src, p)
        else:
            url = "https://raw.githubusercontent.com/BYVoid/OpenCC/master/data/dictionary/" + name
            print("下載", url)
            urllib.request.urlretrieve(url, p)
    table = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) == 2 and len(parts[0].strip()) == 1 and parts[1].split():
            vals = [v for v in parts[1].split() if len(v) == 1 and is_han(v)]
            if vals:
                table[parts[0].strip()] = vals
    return table


def build_rime_standard_map(hk, hk_rev, tw, tw_rev, jp, st, ts):
    protected_std = set(hk.keys()) | set(tw.keys())
    jp_rev = defaultdict(list)
    for left, rights in jp.items():
        for r in rights:
            if r != left and r not in JP_EXCLUDE:
                if left not in jp_rev[r]:
                    jp_rev[r].append(left)

    std_map = {}

    def _register(src_ch, tgt_ch):
        if not src_ch or not tgt_ch or src_ch == tgt_ch:
            return
        if src_ch in protected_std:
            return
        if src_ch not in std_map:
            std_map[src_ch] = tgt_ch

    for src_ch, tgt_ch in MANUAL_STD_NORM.items():
        _register(src_ch, tgt_ch)
    for src_ch, vals in hk_rev.items():
        tgs = [v for v in vals if v != src_ch]
        if len(tgs) == 1:
            _register(src_ch, tgs[0])
    for src_ch, vals in tw_rev.items():
        if src_ch in TW_EXCLUDE:
            continue
        tgs = [v for v in vals if v != src_ch]
        if len(tgs) == 1:
            _register(src_ch, tgs[0])
    for src_ch, vals in jp_rev.items():
        if len(vals) == 1:
            _register(src_ch, vals[0])
    for src_ch, vals in st.items():
        if src_ch in ST_EXCLUDE or src_ch in ts:
            continue
        if len(vals) == 1 and vals[0] != src_ch:
            _register(src_ch, vals[0])
    for src_ch, vals in ts.items():
        if src_ch in st:
            continue
        t0 = vals[0]
        if t0 != src_ch and t0 not in st:
            _register(src_ch, t0)

    for p_ch in protected_std:
        assert p_ch not in std_map, f"Protected OpenCC standard char leaked into std_map: {p_ch} -> {std_map[p_ch]}"

    def oc_canon_pure(ch):
        if ch in protected_std:
            return ch
        if ch in hk_rev:
            tgs = [v for v in hk_rev[ch] if v != ch]
            if len(tgs) == 1:
                return tgs[0]
        if ch in tw_rev and ch not in TW_EXCLUDE:
            tgs = [v for v in tw_rev[ch] if v != ch]
            if len(tgs) == 1:
                return tgs[0]
        if ch in jp_rev and len(jp_rev[ch]) == 1:
            return jp_rev[ch][0]
        return ch

    return std_map, oc_canon_pure


def load_essay_char_freq():
    freq = {}
    ep = CACHE / "essay.txt"
    if ep.exists():
        for ln in ep.read_text(encoding="utf-8").splitlines():
            p = ln.split("\t")
            if len(p) == 2 and p[1].isdigit() and len(p[0]) == 1:
                freq[p[0]] = int(p[1])
    return freq


def load_reading_priority():
    """回傳 (orig_pri, ai_pri)，鍵為 (ch, code) -> (tier, priority)。"""
    orig_pri = {}
    ai_pri = {}
    if not PRIORITY_TSV.exists():
        print(f"[WARN] 未找到 {PRIORITY_TSV}，將使用預設層級 T1/4000")
        return orig_pri, ai_pri
    with open(PRIORITY_TSV, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            src = r["來源"]
            ch = r["漢字"]
            code = input_code(r["拼音"], int(r["聲調"]))
            tier = int(r["層級"])
            pri = int(r["優先分"])
            target = orig_pri if src == "ORIG" else ai_pri
            old = target.get((ch, code))
            if old is None or (tier < old[0]) or (tier == old[0] and pri > old[1]):
                target[(ch, code)] = (tier, pri)
    return orig_pri, ai_pri


def base_char_weight(simp, ch, essay_freq):
    """基礎常用度權重（未乘層級係數）：GB2312 基準 + essay 單字頻對數平滑。"""
    ef = essay_freq.get(ch, 0) or essay_freq.get(simp, 0)
    if ef > 0:
        # log10(ef) ∈ [1, 6.5] -> 映射到 ~110,000 .. ~380,000
        w = int(100000 + min(280000, max(0, (math.log10(ef) - 1.0) * 52000)))
    else:
        w = 500
        try:
            b = simp.encode("gb2312")
            if len(b) == 2 and 0xB0 <= b[0] <= 0xD7:
                w = 100000
            elif len(b) == 2:
                w = 20000
        except UnicodeEncodeError:
            pass
    if simp != ch:
        w = max(w - 50, 100)
    return w


def tiered_orig_weight(base_w, tier, priority):
    """原表讀音按 tier 1–4 嚴格分層賦權，無截斷保留現代頻率與同位存古梯度。"""
    sub = max(0, priority - (5 - tier) * 1000)
    if tier == 1:
        # 常用主流音：100k ~ 400k；sub*20 完整保留 Pinlu 頻率差與同位存古差（無 300 截斷）
        return base_w + sub * 20
    if tier == 2:
        # 合法次要多音：基準的 ~30%（約 30k ~ 115k，顯著低於同音 T1 常用字）
        if base_w >= 80000:
            return int(base_w * 0.30) + sub * 10
        return max(3000, int(base_w * 0.55) + sub * 5)
    if tier == 3:
        # 文言／切韻獨見冷僻音：壓低至 800 ~ 2,500
        scaled = int(800 + min(1500, (base_w / 400000.0) * 1500)) + min(200, sub)
        return min(2500, max(800, scaled))
    # Tier 4 罕見異讀／疑誤音（如 馬 sin1, 武 fu1, 就 liang4, 潭 sin2）：60 ~ 120（絕不刪音）
    return min(120, max(60, 60 + int(min(300, sub) * 0.2)))


def tiered_ai_weight(tier, priority):
    """AI 推導字音權重分層（始終低於原表 T1-T3 主流字）。"""
    sub = max(0, min(250, priority - (5 - tier) * 1000))
    if tier == 1:
        return 220 + min(25, sub // 10)
    if tier == 2:
        return 150 + min(15, sub // 15)
    if tier == 3:
        return 90 + min(10, sub // 20)
    return 40


def main():
    hk = load_opencc("HKVariants.txt")
    hk_rev = load_opencc("HKVariantsRev.txt")
    tw = load_opencc("TWVariants.txt")
    tw_rev = load_opencc("TWVariantsRev.txt")
    jp = load_opencc("JPVariants.txt")
    st = load_opencc("STCharacters.txt")
    ts_list = load_opencc("TSCharacters.txt")
    ts = {k: v[0] for k, v in ts_list.items()}

    std_map, oc_canon_pure = build_rime_standard_map(hk, hk_rev, tw, tw_rev, jp, st, ts_list)
    essay_freq = load_essay_char_freq()
    orig_pri, ai_pri = load_reading_priority()
    print(f"已載入讀音優先級：原表 {len(orig_pri)} 條、AI {len(ai_pri)} 條；essay 單字頻 {len(essay_freq)} 字")

    raw = SRC.read_text(encoding="utf-8-sig").splitlines()
    reader = csv.reader(raw, delimiter="\t")
    header = next(reader)
    assert header[0] == "攝號", header
    rows_all = [row for row in reader if len(row) >= 12]

    src_raw_chars = set()
    for row in rows_all:
        for c in row[5] + row[6]:
            if is_han(c):
                src_raw_chars.add(c)

    ai_raw_rows = []
    ai_raw_codes = defaultdict(set)
    ai_path = ROOT / "tools" / "ai_derived.tsv"
    if ai_path.exists():
        ai_raw_rows = list(csv.DictReader(ai_path.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
        for r in ai_raw_rows:
            ai_raw_codes[r["字"]].add(input_code(r["拼音"], int(r["调"])))

    entries = {}  # (char, code) -> (display_py, weight, tier, priority)
    orig_table_codes = defaultdict(set)
    norm_map = {}

    def _put_entry(ch, code, py, w, tier, pri):
        key = (ch, code)
        old = entries.get(key)
        if old is None or w > old[1]:
            entries[key] = (py, w, tier, pri)
        orig_table_codes[ch].add(code)

    for row in rows_all:
        it, fin = row[1], row[2]
        chars = (row[5] if len(row) > 5 else "") + (row[6] if len(row) > 6 else "")
        if not chars.strip():
            continue
        py, tone = pinyin_syllable(it, fin)
        code = input_code(py, tone)
        for ch in chars:
            if not is_han(ch):
                continue
            tier, pri = orig_pri.get((ch, code), (1, 4100))
            std = std_map.get(ch, ch)
            if std == ch:
                norm_map[ch] = (ch, "kept")
                simp = ts.get(ch, ch)
                w = tiered_orig_weight(base_char_weight(simp, ch, essay_freq), tier, pri)
                _put_entry(ch, code, py, w, tier, pri)
            elif std in src_raw_chars:
                # 原表同時收錄正體與異體 -> 兩字各自保留原表高權重與自身讀音
                norm_map[ch] = (ch, "kept")
                simp = ts.get(ch, ch)
                w = tiered_orig_weight(base_char_weight(simp, ch, essay_freq), tier, pri)
                _put_entry(ch, code, py, w, tier, pri)
            else:
                # 原表僅收異體、未收標準正體 -> 標準正體獲高權重，原異體雙保留但權重低於正體
                norm_map[ch] = (std, "mapped")
                simp_std = ts.get(std, std)
                w_std = tiered_orig_weight(base_char_weight(simp_std, std, essay_freq), tier, pri)
                if tier == 4:
                    w_var = max(45, w_std - 15)
                elif tier == 3:
                    w_var = max(400, w_std - 300)
                else:
                    w_var = min(max(w_std - 500, 400), 1000)
                _put_entry(std, code, py, w_std, tier, pri)
                _put_entry(ch, code, py, w_var, tier, max(0, pri - 5))

    ai_entries = {}  # (ch, code) -> (py, w, tier, pri)
    blocked_cross_merges = []
    dual_kept = []
    seen_pairs = set()
    for r in ai_raw_rows:
        orig = r["字"]
        py_r = r["拼音"]
        tone_r = int(r["调"])
        code = input_code(py_r, tone_r)
        tier, pri = ai_pri.get((orig, code), (2, 3100))
        w_ai = tiered_ai_weight(tier, pri)
        canon = oc_canon_pure(orig)

        if (orig, code) not in entries and (orig, code) not in ai_entries:
            ai_entries[(orig, code)] = (py_r, w_ai, tier, pri)

        if canon != orig:
            orig_codes = ai_raw_codes.get(orig, set())
            canon_codes = orig_table_codes.get(canon, set()) | ai_raw_codes.get(canon, set())
            pair_key = (orig, canon)
            if canon_codes and orig_codes != canon_codes:
                if pair_key not in seen_pairs:
                    seen_pairs.add(pair_key)
                    blocked_cross_merges.append((orig, canon, sorted(orig_codes), sorted(canon_codes)))
            else:
                if pair_key not in seen_pairs:
                    seen_pairs.add(pair_key)
                    dual_kept.append((orig, canon))
                if (canon, code) not in entries and (canon, code) not in ai_entries:
                    ai_entries[(canon, code)] = (py_r, w_ai, tier, pri)

    if blocked_cross_merges or dual_kept:
        print(f"AI 跨音合併已阻止 {len(blocked_cross_merges)} 對；雙字形並存 {len(dual_kept)} 對")

    # 1. 主詞典 xiruermuzi.word.dict.yaml
    lines = [
        "# Rime dictionary", "# encoding: utf-8", "#",
        "# 明末漢語拼音輸入法（西儒耳目資音系）字音表",
        "# 由 tools/build_dict.py 自 tools/source.tsv ＋ reading_priority.tsv 生成，勿手改。",
        "# 字形標準：Rime 官方標準繁體（OpenCC Standard Traditional）；原表正異雙存、跨音禁合併。",
        "# 字音分層：T1 常用主流（存古優先）> T2 合法次讀 > T3 文言冷讀 > T4 罕見疑誤音（絕不刪音）。",
        "---", "name: xiruermuzi.word", 'version: "0.3.0"',
        "sort: by_weight", "...", "",
    ]
    for (ch, code), (py, w, tier, pri) in sorted(entries.items(), key=lambda kv: (kv[0][0], -kv[1][1], kv[0][1])):
        lines.append(f"{ch}\t{code}\t{w}")
    if ai_entries:
        lines.append("")
        lines.append("# ── 以下為 AI 推導字音（原表未收；由韻書、粵音同音字等折合之理論讀音） ──")
        for (ch, code), (py, w, tier, pri) in sorted(ai_entries.items(), key=lambda kv: (kv[0][0], -kv[1][1], kv[0][1])):
            lines.append(f"{ch}\t{code}\t{w}")
    lines.append("")
    (ROOT / "xiruermuzi.word.dict.yaml").write_text("\n".join(lines), encoding="utf-8")

    # 2. Lua 對照：漢字|基礎碼|聲調 -> (預編輯碼寫法, 候選註釋帶調寫法)
    #    重要：按 priority 降序排序寫入 RAW，讓 Lua 的 MBASE[ch|base] 自動選取最高優先級（存古常用）讀音！
    disp = {}  # key -> (pre, com, tier, pri, ch, bare, tone)
    conflicts = 0

    def add_disp(ch, bare, py, tone, tier, pri):
        key = f"{ch}|{bare}|{tone}"
        val = (py, f"{py}{tone}")
        if key in disp:
            old = disp[key]
            if (old[0], old[1]) != val:
                conflicts += 1
                return
            if pri > old[3]:
                disp[key] = (val[0], val[1], tier, pri, ch, bare, tone)
            return
        disp[key] = (val[0], val[1], tier, pri, ch, bare, tone)

    for (ch, code), (py, w, tier, pri) in entries.items():
        bare = re.sub(r"\d+$", "", code)
        tone = int(code[-1])
        add_disp(ch, bare, py, tone, tier, pri)
        add_disp(ts.get(ch, ch), bare, py, tone, tier, pri)
    for (ch, code), (py, w, tier, pri) in ai_entries.items():
        bare = re.sub(r"\d+$", "", code)
        tone = int(code[-1])
        add_disp(ch, bare, py, tone, tier, pri)

    sorted_disp = sorted(disp.values(), key=lambda v: (v[4], v[5], -v[3], v[2], v[6]))
    data = "\n".join(f"{v[4]}|{v[5]}|{v[6]}|{v[0]}|{v[1]}" for v in sorted_disp)
    syls = sorted({code[:-1] for (ch, code) in list(entries.keys()) + list(ai_entries.keys())})

    # 確定性變體字母折合表（僅依用戶實際輸入音節判定，絕不依賴候選詞推測補全）
    open_sets = defaultdict(set)
    q_sets = defaultdict(set)
    for (ch, code), (py, w, tier, pri) in list(entries.items()) + list(ai_entries.items()):
        base = code[:-1]
        tone = int(code[-1])
        py_noq = py[:-1] if py.endswith("q") else py
        if tone == 5:
            q_sets[base].add(py_noq)
        else:
            open_sets[base].add(py_noq)
    var_open_pairs = []
    var_q_pairs = []
    for base in sorted(set(open_sets) | set(q_sets)):
        oset = open_sets.get(base) or q_sets.get(base) or set()
        if len(oset) == 1:
            v = next(iter(oset))
            if v != base:
                var_open_pairs.append(f"{base}|{v}")
        qset = q_sets.get(base) or set()
        if len(qset) == 1:
            v = next(iter(qset))
            if v != base:
                var_q_pairs.append(f"{base}|{v}")

    template = TEMPLATE.read_text(encoding="utf-8")
    lua = (template
           .replace("@@DATA@@", data)
           .replace("@@SYLS@@", "|".join(syls))
           .replace("@@VAR_OPEN@@", "\n".join(var_open_pairs))
           .replace("@@VAR_Q@@", "\n".join(var_q_pairs)))
    (ROOT / "lua" / "xiru.lua").write_text(lua, encoding="utf-8")
    print(f"確定性變體折合表：VAR_OPEN {len(var_open_pairs)} 項、VAR_Q {len(var_q_pairs)} 項")

    # 3. 字頭讀音表（供 tools/build_reverse.py）
    readings = defaultdict(list)
    for (ch, code), (py, w, tier, pri) in entries.items():
        readings[ch].append((w, py + str(code[-1])))
    for (ch, code), (py, w, tier, pri) in ai_entries.items():
        readings[ch].append((w, py + str(code[-1])))
    read_lines = ["漢字\t拼音\t權重"]
    for ch in sorted(readings):
        for w, py in sorted(readings[ch], key=lambda x: (-x[0], x[1])):
            read_lines.append(f"{ch}\t{py}\t{w}")
    (ROOT / "tools" / "readings.tsv").write_text("\n".join(read_lines) + "\n", encoding="utf-8")

    # 4. 字音全表（供 tools/build_ext.py）：新增層級、優先分兩欄，並按 priority 降序排列！
    cr = {}  # (ch, base, tone) -> (py, py+tone, tier, pri)
    for (ch, code), (py, w, tier, pri) in entries.items():
        key = (ch, code[:-1], int(code[-1]))
        old = cr.get(key)
        if old is None or pri > old[3]:
            cr[key] = (py, py + str(code[-1]), tier, pri)
    for (ch, code), (py, w, tier, pri) in ai_entries.items():
        key = (ch, code[:-1], int(code[-1]))
        if key not in cr:
            cr[key] = (py, py + str(code[-1]), tier, pri)
    cr_lines = ["漢字\t基礎碼\t聲調\t預編輯碼\t注音\t層級\t優先分"]
    for (ch, base, tone) in sorted(cr, key=lambda x: (ord(x[0]), -cr[x][3], cr[x][2], x[1], x[2])):
        pre, com, tier, pri = cr[(ch, base, tone)]
        cr_lines.append(f"{ch}\t{base}\t{tone}\t{pre}\t{com}\t{tier}\t{pri}")
    (ROOT / "tools" / "char_readings.tsv").write_text("\n".join(cr_lines) + "\n", encoding="utf-8")

    # 5. 異體字對映表
    norm_lines = ["西表原字\t規範繁體\t處理"]
    stats = collections.Counter()
    for ch in sorted(norm_map):
        std, act = norm_map[ch]
        stats[act] += 1
        norm_lines.append(f"{ch}\t{std}\t{act}")
    (ROOT / "tools" / "char_normalization.tsv").write_text("\n".join(norm_lines) + "\n", encoding="utf-8")

    orig_tier_dist = collections.Counter(v[2] for v in entries.values())
    ai_tier_dist = collections.Counter(v[2] for v in ai_entries.values())
    chars_used = len({k[0] for k in entries})
    ai_chars_used = len({k[0] for k in ai_entries})
    tot_chars = len({k[0] for k in entries} | {k[0] for k in ai_entries})
    print(f"原表衍生詞條 {len(entries)}、字頭 {chars_used}（原字 {len(norm_map)}：保留 {stats['kept']}、雙存轉寫 {stats['mapped']}）；層級={dict(sorted(orig_tier_dist.items()))}")
    print(f"AI 詞條 {len(ai_entries)}、字頭 {ai_chars_used}；層級={dict(sorted(ai_tier_dist.items()))}；合計詞條 {len(entries) + len(ai_entries)}、字頭 {tot_chars}")
    print(f"Lua 對照 {len(disp)}（衝突 {conflicts}）")


if __name__ == "__main__":
    main()
