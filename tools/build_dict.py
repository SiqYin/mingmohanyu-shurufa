#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 tools/source.tsv（＋ tools/ai_derived.tsv）生成 Rime 詞庫與 Lua 預編輯資料。

字形標準化原則（純淨 OpenCC Standard Traditional 單步轉寫）：
  - 直接對齊 Rime 內建繁體標準（OpenCC Standard Traditional，即 HKVariants / TWVariants / JPVariants 左側原字體）；
  - 徹底廢棄「先轉台灣正體 → Big5/essay → Unihan kSemanticVariant BFS → SW/SY 吳語表」的舊拼湊鏈；
  - 嚴格排除條件詞組異體與不同義字（TW: 參/睪；JP: 缶/緒/遙；ST: 咤/戯）；
  - 原表同時收錄正體與異體時，兩字皆保留原表高權重與自身讀音；
  - 原表僅收異體、未收標準正體時，標準正體獲得原表高權重與全部讀音，同時保留原異體字形（較低權重）不丟失；
  - 嚴格阻止 AI 推導字與規範字之間的跨音合併（兩字形並存、各自保留自身讀音）。

輸出：
  xiruermuzi.word.dict.yaml   單字字音表（碼＝本體字母折合後的拼音＋調號數字）
  lua/xiru.lua                預編輯過濾器（含 漢字|基礎碼|聲調 -> 預編輯碼|帶調注音 對照）
  tools/readings.tsv          字頭讀音表（供 tools/build_reverse.py）
  tools/char_readings.tsv     字音全表（供 tools/build_ext.py）
  tools/char_normalization.tsv 西表原字 -> Rime 官方標準繁體對映表
"""
import collections
import csv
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

# 明確同音異體白名單（原表舊字形／異體字形 → Rime 常用標準繁體字）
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

# 排除條件詞組異體與不同義字（避免誤改獨立正字）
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
    """聲調輸入字母之前的字典碼：本體字母折合、去掉入聲韻尾 q，再加聲調數字。"""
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
    """優先使用本機 Python opencc 套件內建字典作為快取源，避免不必要的網路下載。"""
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
    """構建純淨的 Rime 官方標準繁體（OpenCC Standard Traditional）單跳映射。

    回傳 (std_map, jp_rev_clean, oc_canon_pure)：
      - std_map: 原表字形 -> 官方標準繁體（僅含確實需要標準化的字形，絕無自映射與反向轉錯）
      - oc_canon_pure: 供 AI 推導字使用的純淨規範函數（絕不讀 SW/SY 吳語雪螢表）
    """
    # 凡本身位於 HKVariants / TWVariants 左側者，即是 OpenCC 官方標準繁體，絕對禁止被改寫！
    protected_std = set(hk.keys()) | set(tw.keys())

    # 構建 JPVariants 反向（右側新字體 -> 左側舊字體/OpenCC標準，排除語義獨立字）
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

    # 1. 明確同音異體白名單
    for src_ch, tgt_ch in MANUAL_STD_NORM.items():
        _register(src_ch, tgt_ch)

    # 2. HKVariantsRev（香港異體 -> OpenCC 標準繁體）
    for src_ch, vals in hk_rev.items():
        tgs = [v for v in vals if v != src_ch]
        if len(tgs) == 1:
            _register(src_ch, tgs[0])

    # 3. TWVariantsRev（台灣異體 -> OpenCC 標準繁體，排除 參/睪）
    for src_ch, vals in tw_rev.items():
        if src_ch in TW_EXCLUDE:
            continue
        tgs = [v for v in vals if v != src_ch]
        if len(tgs) == 1:
            _register(src_ch, tgs[0])

    # 4. JPVariants 反向（日本新字體 -> OpenCC 標準繁體，排除 缶/緒/遙）
    for src_ch, vals in jp_rev.items():
        if len(vals) == 1:
            _register(src_ch, vals[0])

    # 5. STCharacters 嚴格單目標簡體字形（排除 咤/戯）
    for src_ch, vals in st.items():
        if src_ch in ST_EXCLUDE or src_ch in ts:
            continue
        if len(vals) == 1 and vals[0] != src_ch:
            _register(src_ch, vals[0])

    # 6. TSCharacters 舊體 -> 標準繁體（如 眞→真、敎→教、汙→污、泝/遡→溯、挱→挲、飱→飧、餬→糊）
    for src_ch, vals in ts.items():
        if src_ch in st:
            continue
        t0 = vals[0]
        if t0 != src_ch and t0 not in st:
            _register(src_ch, t0)

    # 安全斷言：絕不改寫任何 HKVariants / TWVariants 左側標準繁體字！
    for p_ch in protected_std:
        assert p_ch not in std_map, f"Protected OpenCC standard char leaked into std_map: {p_ch} -> {std_map[p_ch]}"

    def oc_canon_pure(ch):
        """僅基於官方 HK/TW/JP 反向表的純淨單步規範函數（供 AI 推導字做雙字形／跨音檢測）。"""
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


def weight_of(simp, ch):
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
        w -= 10
    return w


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

    raw = SRC.read_text(encoding="utf-8-sig").splitlines()
    reader = csv.reader(raw, delimiter="\t")
    header = next(reader)
    assert header[0] == "攝號", header
    rows_all = [row for row in reader if len(row) >= 12]

    # 原表全部字頭集合（用於判斷「正體與異體是否同時存在於原表」）
    src_raw_chars = set()
    for row in rows_all:
        for c in row[5] + row[6]:
            if is_han(c):
                src_raw_chars.add(c)

    # 預讀 AI 推導字音原始集合
    ai_raw_rows = []
    ai_raw_codes = defaultdict(set)
    ai_path = ROOT / "tools" / "ai_derived.tsv"
    if ai_path.exists():
        ai_raw_rows = list(csv.DictReader(ai_path.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
        for r in ai_raw_rows:
            ai_raw_codes[r["字"]].add(input_code(r["拼音"], int(r["调"])))

    entries = {}  # (char, code) -> (display_py, weight)
    orig_table_codes = defaultdict(set)
    norm_map = {}  # orig_char -> (norm_target, action)

    def _put_entry(ch, code, py, w):
        key = (ch, code)
        old = entries.get(key)
        if old is None or w > old[1]:
            entries[key] = (py, w)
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
            std = std_map.get(ch, ch)
            if std == ch:
                # Case A: 本身即為標準繁體（或無官方標準替換）
                norm_map[ch] = (ch, "kept")
                simp = ts.get(ch, ch)
                _put_entry(ch, code, py, weight_of(simp, ch))
            elif std in src_raw_chars:
                # Case B: 原表同時收錄正體與異體 -> 兩字各自保留原表高權重與自身讀音！
                norm_map[ch] = (ch, "kept")
                simp = ts.get(ch, ch)
                _put_entry(ch, code, py, weight_of(simp, ch))
            else:
                # Case C: 原表僅收異體、未收標準正體 ->
                #   1) 標準正體 std 獲得原表高權重與全部讀音（確保打字首選為 Rime 官方標準繁體）
                #   2) 原異體 ch 同時保留（權重低於正體、高於 AI 的 200），不丟失原表字形！
                norm_map[ch] = (std, "mapped")
                simp_std = ts.get(std, std)
                w_std = weight_of(simp_std, std)
                w_var = min(max(w_std - 100, 400), 1000)
                _put_entry(std, code, py, w_std)
                _put_entry(ch, code, py, w_var)

    # AI 推導字音（獨立權重 200）：
    # 1. 嚴格阻止跨音合併（兩字形各自保留自身字音，互不污染）；
    # 2. 同音正異體原則上同時保留兩個字形，各自享有完整讀音。
    ai_entries = {}
    blocked_cross_merges = []
    dual_kept = []
    seen_pairs = set()
    for r in ai_raw_rows:
        orig = r["字"]
        py_r = r["拼音"]
        tone_r = int(r["调"])
        code = input_code(py_r, tone_r)
        canon = oc_canon_pure(orig)

        # 一律保留原字形 orig 及其自身讀音（若已在原表 entries 中有更高權重則不重複寫入）
        if (orig, code) not in entries and (orig, code) not in ai_entries:
            ai_entries[(orig, code)] = (py_r, 200)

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
                    ai_entries[(canon, code)] = (py_r, 200)

    if blocked_cross_merges or dual_kept:
        print(f"AI 跨音合併已阻止 {len(blocked_cross_merges)} 對；雙字形並存 {len(dual_kept)} 對")
        for o, c, oc_s, cc_s in blocked_cross_merges:
            print(f"  [阻止跨音合併] {o} {oc_s} <-> {c} {cc_s}")

    # 主詞典
    lines = [
        "# Rime dictionary", "# encoding: utf-8", "#",
        "# 明末漢語拼音輸入法（西儒耳目資音系）字音表",
        "# 由 tools/build_dict.py 自 tools/source.tsv 生成，勿手改。",
        "# 字形標準：Rime 官方標準繁體（OpenCC Standard Traditional）；原表正異雙存、跨音禁合併。",
        "# 碼為本體字母折合後的拼音＋聲調數字（û→u、î→i、é→e）；輸入時聲調數字不入碼。",
        "---", "name: xiruermuzi.word", 'version: "0.2.0"',
        "sort: by_weight", "...", "",
    ]
    for (ch, code), (py, w) in sorted(entries.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        lines.append(f"{ch}\t{code}\t{w}")
    if ai_entries:
        lines.append("")
        lines.append("# ── 以下為 AI 推導字音（原表未收；由韻書、粵音同音字等折合之理論讀音） ──")
        for (ch, code), (py, w) in sorted(ai_entries.items(), key=lambda kv: (kv[0][0], kv[0][1])):
            lines.append(f"{ch}\t{code}\t{w}")
    lines.append("")
    (ROOT / "xiruermuzi.word.dict.yaml").write_text("\n".join(lines), encoding="utf-8")

    # Lua 對照：漢字|基礎碼|聲調 -> (預編輯碼寫法, 候選註釋帶調寫法)
    disp = {}
    conflicts = 0

    def add_disp(ch, bare, py, tone):
        key = f"{ch}|{bare}|{tone}"
        val = (py, f"{py}{tone}")
        if key in disp and disp[key] != val:
            conflicts += 1
            return
        disp[key] = val

    for (ch, code), (py, w) in entries.items():
        bare = re.sub(r"\d+$", "", code)
        tone = int(code[-1])
        add_disp(ch, bare, py, tone)
        add_disp(ts.get(ch, ch), bare, py, tone)
    for (ch, code), (py, w) in ai_entries.items():
        bare = re.sub(r"\d+$", "", code)
        tone = int(code[-1])
        add_disp(ch, bare, py, tone)
    data = "\n".join(f"{k}|{v[0]}|{v[1]}" for k, v in sorted(disp.items()))
    syls = sorted({code[:-1] for (ch, code) in list(entries.keys()) + list(ai_entries.keys())})
    template = TEMPLATE.read_text(encoding="utf-8")
    lua = template.replace("@@DATA@@", data).replace("@@SYLS@@", "|".join(syls))
    (ROOT / "lua" / "xiru.lua").write_text(lua, encoding="utf-8")

    # 字頭讀音表（供 tools/build_reverse.py）
    readings = defaultdict(list)
    for (ch, code), (py, w) in entries.items():
        readings[ch].append((w, py + str(code[-1])))
    for (ch, code), (py, w) in ai_entries.items():
        readings[ch].append((w, py + str(code[-1])))
    read_lines = ["漢字\t拼音\t權重"]
    for ch in sorted(readings):
        for w, py in sorted(readings[ch], key=lambda x: (-x[0], x[1])):
            read_lines.append(f"{ch}\t{py}\t{w}")
    (ROOT / "tools" / "readings.tsv").write_text("\n".join(read_lines) + "\n", encoding="utf-8")

    # 字音全表（供 tools/build_ext.py）
    cr = {}
    for (ch, code), (py, w) in entries.items():
        key = (ch, code[:-1], int(code[-1]))
        cr.setdefault(key, (py, py + str(code[-1])))
    for (ch, code), (py, w) in ai_entries.items():
        key = (ch, code[:-1], int(code[-1]))
        cr.setdefault(key, (py, py + str(code[-1])))
    cr_lines = ["漢字\t基礎碼\t聲調\t預編輯碼\t注音"]
    for (ch, base, tone) in sorted(cr, key=lambda x: (x[0], x[1], x[2])):
        pre, com = cr[(ch, base, tone)]
        cr_lines.append(f"{ch}\t{base}\t{tone}\t{pre}\t{com}")
    (ROOT / "tools" / "char_readings.tsv").write_text("\n".join(cr_lines) + "\n", encoding="utf-8")

    # 異體字對映表：西表原字 -> Rime 官方標準繁體（保留／雙存轉寫）
    norm_lines = ["西表原字\t規範繁體\t處理"]
    stats = collections.Counter()
    for ch in sorted(norm_map):
        std, act = norm_map[ch]
        stats[act] += 1
        norm_lines.append(f"{ch}\t{std}\t{act}")
    (ROOT / "tools" / "char_normalization.tsv").write_text("\n".join(norm_lines) + "\n", encoding="utf-8")

    chars_used = len({k[0] for k in entries})
    ai_chars_used = len({k[0] for k in ai_entries})
    tot_chars = len({k[0] for k in entries} | {k[0] for k in ai_entries})
    print(f"原表衍生詞條 {len(entries)}、字頭 {chars_used}（原字 {len(norm_map)}：保留原字 {stats['kept']}、標準正體賦高權重並雙保留 {stats['mapped']}）")
    print(f"AI 詞條 {len(ai_entries)}、字頭 {ai_chars_used}；合計詞條 {len(entries) + len(ai_entries)}、字頭 {tot_chars}")
    print(f"Lua 對照 {len(disp)}（衝突 {conflicts}）")


if __name__ == "__main__":
    main()
