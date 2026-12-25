#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 tools/source.tsv 生成 Rime 詞庫與 Lua 預編輯資料。

輸出：
  xiruermuzi.word.dict.yaml   單字字音表（碼＝本體字母折合後的拼音＋調號數字）
  lua/xiru.lua                預編輯過濾器（含 漢字|字母碼 -> 正確寫法 對照）
用法（在倉庫根目錄）：python tools/build_dict.py
首次執行會下載 OpenCC TSCharacters.txt 到 tools/.cache/（需網路）。
"""
import csv
import io
import collections
import re
import unicodedata
import urllib.request
import zipfile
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
    """聲調輸入字母之前的字典碼：本體字母折合、去掉入聲韻尾 q，再加聲調數字。
    入聲的 q 改由 speller.algebra 依聲調數字 5 衍生為聲調輸入字母。"""
    base = fold(py)
    if base.endswith("q"):
        base = base[:-1]
    return base + str(tone)


def is_han(ch):
    o = ord(ch)
    return (0x3400 <= o <= 0x4DBF or 0x4E00 <= o <= 0x9FFF or 0xF900 <= o <= 0xFAFF
            or 0x20000 <= o <= 0x2A6DF or 0x2A700 <= o <= 0x2EBEF
            or 0x30000 <= o <= 0x3134F or 0x2F800 <= o <= 0x2FA1F)


def load_opencc(name):
    p = CACHE / name
    if not p.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        url = "https://raw.githubusercontent.com/BYVoid/OpenCC/master/data/dictionary/" + name
        print("下載", url)
        urllib.request.urlretrieve(url, p)
    table = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) == 2 and len(parts[0].strip()) == 1 and parts[1].split():
            table[parts[0].strip()] = parts[1].split()
    return table


MANUAL_NORM = {
    "甎": "磚", "塼": "磚", "𫭞": "磚", "畱": "留", "畄": "留",
    "䘏": "恤", "賉": "恤", "卹": "恤", "畆": "畝", "𤱈": "畝",
    "擡": "抬", "濵": "濱", "廪": "廩",
}


def fetch_file(url, path):
    if path.exists() and path.stat().st_size > 0:
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    print("下載", url)
    urllib.request.urlretrieve(url, path)


def load_essay():
    """Rime 八股文（essay.txt）單字詞表：用作標準繁體字集與候選排序。"""
    p = CACHE / "essay.txt"
    fetch_file("https://raw.githubusercontent.com/rime/rime-essay/master/essay.txt", p)
    weights = {}
    for line in p.read_text("utf-8").splitlines():
        parts = line.split("\t")
        if len(parts) == 2 and len(parts[0]) == 1:
            try:
                w = int(parts[1])
            except ValueError:
                continue
            if w > weights.get(parts[0], 0):
                weights[parts[0]] = w
    return weights


def load_unihan_links(graph):
    p = CACHE / "Unihan_Variants.txt"
    if not p.exists():
        z = CACHE / "Unihan.zip"
        fetch_file("https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip", z)
        with zipfile.ZipFile(z) as zf:
            p.write_bytes(zf.read("Unihan_Variants.txt"))
    fields = {"kTraditionalVariant", "kSimplifiedVariant", "kZVariant"}
    for line in p.read_text("utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < 3 or parts[1] not in fields:
            continue
        a = chr(int(parts[0][2:], 16))
        for m in re.finditer(r"U\+([0-9A-Fa-f]{4,6})", parts[2]):
            b = chr(int(m.group(1), 16))
            if a != b:
                graph[a].add(b)
                graph[b].add(a)


def load_unihan_extra():
    """Unihan kSemanticVariant 与 kDefinition 中可确定的标准字对应（仅作补充映射）。"""
    p = CACHE / "Unihan_Variants.txt"
    sem = {}
    for line in p.read_text("utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        parts = line.split("	")
        if len(parts) < 3:
            continue
        if parts[1] in ("kSemanticVariant", "kSpecializedSemanticVariant"):
            a = chr(int(parts[0][2:], 16))
            targets = sem.setdefault(a, set())
            for m in re.finditer(r"U\+([0-9A-Fa-f]{4,6})", parts[2]):
                targets.add(chr(int(m.group(1), 16)))
    defs = {}
    z = CACHE / "Unihan.zip"
    with zipfile.ZipFile(z) as zf:
        for line in zf.read("Unihan_Readings.txt").decode("utf-8", "ignore").splitlines():
            parts = line.split("	")
            if len(parts) >= 3 and parts[1] == "kDefinition":
                defs[chr(int(parts[0][2:], 16))] = parts[2]
    return sem, defs


def big5_ok(ch):
    try:
        ch.encode("big5")
        return True
    except UnicodeEncodeError:
        return False


def tw_chain(x, tw):
    seen = {x}
    while x in tw:
        y = tw[x][0]
        if y == x or y in seen:
            break
        seen.add(y)
        x = y
    return x


def build_graph(st, ts, hk, tw):
    graph = defaultdict(set)

    def link(a, b):
        if a != b:
            graph[a].add(b)
            graph[b].add(a)

    for table in (st, ts, hk, tw):
        for k, vs in table.items():
            for v in vs:
                link(k, v)
    load_unihan_links(graph)
    for a, b in [("懸", "縣"), ("恤", "䘏"), ("恤", "賉"), ("䘏", "賉"),
                 ("留", "畱"), ("磚", "甎"), ("濱", "濵"), ("鍤", "臿"), ("擡", "抬")]:
        link(a, b)
    return graph


def make_normalizer(st, tw, graph, essay_w, sem=None, defs=None):
    """把西表原字轉為「Rime 八股文標準」的規範繁體字；無對應者保留原字，絕不剔除。"""
    sem = sem or {}
    defs = defs or {}

    def is_std(x):
        return big5_ok(x) and x in essay_w

    def extra_target(ch):
        # 1) Unihan 语义异体（直接关联，去重后唯一；多候选时与释义目标取交集）
        st = {t for t in sem.get(ch, ()) if is_std(t)}
        d = defs.get(ch, "")
        dt = set()
        for m in re.finditer(r"(?:same as|interchangeable(?: with)?|variant of|see also)\s+([㐀-鿿𠀀-𯿿])", d):
            if is_std(m.group(1)):
                dt.add(m.group(1))
        if len(st) == 1:
            return next(iter(st))
        if len(st) > 1:
            inter = st & dt
            if len(inter) == 1:
                return next(iter(inter))
            return None
        if len(dt) == 1:
            return next(iter(dt))
        return None

    def norm(ch):
        x = tw_chain(MANUAL_NORM.get(ch, ch), tw)
        if is_std(x):
            return x, ("kept" if x == ch else "mapped")
        cands = set()
        for t in st.get(x, ()):
            t2 = tw_chain(t, tw)
            if is_std(t2):
                cands.add(t2)
        seen = {x}
        q = collections.deque([x])
        while q:
            u = q.popleft()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        for m in seen:
            m2 = tw_chain(m, tw)
            if is_std(m2):
                cands.add(m2)
        if not cands:
            alt = extra_target(ch)
            if alt is not None:
                return alt, "mapped"
            # 無八股文標準字對應者保留原字，不剔除
            return x, ("kept" if x == ch else "mapped")
        best = max(cands, key=lambda z: (not (z in tw and z not in tw[z]), essay_w.get(z, 0), -ord(z)))
        return best, "mapped"

    return norm


def build_oc_standard(st, ts, tw, hk, essay_w):
    """再規範化到 Rime 官方繁體標準（OpenCC Standard Traditional）：
    即 HKVariants / TWVariants 左側的統一標準字形（如 為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪），
    並以 TSCharacters 處理眞→真、旣→既、卽→即、敎→教 等傳統異體（保護本身即為標準字者，如 才/參/著/聽）。
    其餘港臺、吳語、雪螢、日本、簡體等標準由此標準再經 opencc/ 過濾器折合。
    """
    keys = set(tw) | set(hk)
    st_targets = {x for vs in st.values() for x in vs}
    protect = keys | st_targets
    rev = {}
    for d in (tw, hk):
        for k, vs in d.items():
            for v in vs:
                if v not in protect:
                    rev.setdefault(v, k)
    extra_rev = {}
    oc_dir = ROOT / "opencc"
    for name in ("SWCharacters.txt", "SYCharacters.txt"):
        fp = oc_dir / name
        if not fp.exists():
            continue
        for line in fp.read_text(encoding="utf-8").splitlines():
            q = line.split("\t")
            if len(q) < 2 or len(q[0]) != 1:
                continue
            for v in q[1].split():
                if len(v) == 1 and v != q[0] and v not in protect and v not in st:
                    extra_rev.setdefault(v, q[0])

    def canon(x):
        seen = set()
        while x not in seen:
            seen.add(x)
            if x in protect:
                break
            if x in rev:
                x = rev[x]
                continue
            if x in extra_rev and essay_w.get(x, 0) < 1000:
                x = extra_rev[x]
                continue
            t = ts.get(x)
            if t:
                targets = t if isinstance(t, (set, list, tuple)) else [t]
                t0 = sorted(targets)[0] if targets else None
                if t0 and t0 != x and t0 not in st and t0 not in protect and essay_w.get(x, 0) < 1000:
                    x = t0
                    continue
            break
        return x

    return canon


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
    st = load_opencc("STCharacters.txt")
    ts_list = load_opencc("TSCharacters.txt")
    hk = load_opencc("HKVariants.txt")
    tw = load_opencc("TWVariants.txt")
    ts = {k: v[0] for k, v in ts_list.items()}
    essay_w = load_essay()
    graph = build_graph(st, ts_list, hk, tw)
    sem, defs = load_unihan_extra()
    normalize = make_normalizer(st, tw, graph, essay_w, sem, defs)
    oc_canon = build_oc_standard(st, ts_list, tw, hk, essay_w)
    norm_map = {}
    raw = SRC.read_text(encoding="utf-8-sig").splitlines()
    reader = csv.reader(raw, delimiter="\t")
    header = next(reader)
    assert header[0] == "攝號", header

    # 原表原有字集合：若某字的規範目標字本來就在原表中，則保留原字，不把它轉併入目標字
    src_raw_chars = set()
    for row in reader:
        if len(row) >= 12:
            for c in row[5] + row[6]:
                if is_han(c):
                    src_raw_chars.add(c)
    reader = csv.reader(raw, delimiter="\t")
    next(reader)

    # 預讀 AI 推導字音原始集合：用於阻止「原表字↔AI 字」與「AI 字↔規範字」之間的跨音合併
    ai_raw_rows = []
    ai_raw_codes = defaultdict(set)
    ai_path = ROOT / "tools" / "ai_derived.tsv"
    if ai_path.exists():
        ai_raw_rows = list(csv.DictReader(ai_path.read_text(encoding="utf-8").splitlines(), delimiter="\t"))
        for r in ai_raw_rows:
            ai_raw_codes[r["字"]].add(input_code(r["拼音"], int(r["调"])))

    entries = {}          # (char, code) -> (display, weight)
    orig_table_codes = defaultdict(set)
    for row in reader:
        if len(row) < 12:
            continue
        it, fin = row[1], row[2]
        c6 = row[5] if len(row) > 5 else ""
        c7 = row[6] if len(row) > 6 else ""
        chars = c6 + c7
        if not chars.strip():
            continue
        py, tone = pinyin_syllable(it, fin)
        code = input_code(py, tone)
        for ch in chars:
            if not is_han(ch):
                continue
            if ch not in norm_map:
                base, act = normalize(ch)
                if base is not None:
                    std = oc_canon(base)
                    if std != base:
                        act = "mapped"
                    # 原表已有規範目標字時保留原字，不合併、不吞掉原字音
                    if std != ch and std in src_raw_chars:
                        std = ch
                        act = "kept"
                    # 若規範目標字在 AI 表中已有記錄，亦保留原字不跨音覆蓋
                    elif std != ch and std in ai_raw_codes:
                        std = ch
                        act = "kept"
                    norm_map[ch] = (std, act)
                else:
                    norm_map[ch] = (None, act)
            std, act = norm_map[ch]
            if std is None:
                continue
            simp = ts.get(std, std)
            w = weight_of(simp, std)
            key = (std, code)
            old = entries.get(key)
            if old is None or w > old[1]:
                entries[key] = (py, w)
            orig_table_codes[std].add(code)

    # AI 推導字音（原表未收、由韻書與粵音折合之理論讀音）：獨立於原表，權重較低
    # 嚴格原則：
    # 1. 徹底阻止跨音合併（如 枱 [sy2/sy3/yi2] vs 檯 [tai2]、桝 vs 枡、秘 vs 祕、叁 vs 叄 等）；
    # 2. 原則上同時保留原字形 orig 與規範目標字形 canon，使兩字形各自享有字音！
    ai_entries = {}
    blocked_cross_merges = []
    dual_kept = []
    seen_pairs = set()
    for r in ai_raw_rows:
        orig = r["字"]
        py_r = r["拼音"]
        tone_r = int(r["调"])
        code = input_code(py_r, tone_r)
        canon = oc_canon(orig)

        # 一律保留原字形 orig 及其自身讀音
        if (orig, code) not in entries and (orig, code) not in ai_entries:
            ai_entries[(orig, code)] = (py_r, 200)

        if canon != orig:
            orig_codes = ai_raw_codes.get(orig, set())
            canon_codes = orig_table_codes.get(canon, set()) | ai_raw_codes.get(canon, set())
            pair_key = (orig, canon)
            if canon_codes and orig_codes != canon_codes:
                # 跨音差異：嚴禁合併！兩字各自保留自身字音，互不污染
                if pair_key not in seen_pairs:
                    seen_pairs.add(pair_key)
                    blocked_cross_merges.append((orig, canon, sorted(orig_codes), sorted(canon_codes)))
            else:
                # 同音正異體（或 canon 尚無讀音）：同時保留兩個字形，各自享有完整讀音
                if pair_key not in seen_pairs:
                    seen_pairs.add(pair_key)
                    dual_kept.append((orig, canon))
                if (canon, code) not in entries and (canon, code) not in ai_entries:
                    ai_entries[(canon, code)] = (py_r, 200)

    if blocked_cross_merges or dual_kept:
        print(f"跨音合併已阻止 {len(blocked_cross_merges)} 對；雙字形並存 {len(dual_kept)} 對")
        for o, c, oc_s, cc_s in blocked_cross_merges:
            print(f"  [阻止跨音合併] {o} {oc_s} <-> {c} {cc_s}")

    # 主詞典
    lines = [
        "# Rime dictionary", "# encoding: utf-8", "#",
        "# 明末漢語拼音輸入法（西儒耳目資音系）字音表",
        "# 由 tools/build_dict.py 自 tools/source.tsv 生成，勿手改。",
        "# 碼為本體字母折合後的拼音＋聲調數字（û→u、î→i、é→e）；輸入時聲調數字不入碼。",
        "---", "name: xiruermuzi.word", 'version: "0.1.0"',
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

    # 字頭讀音表（供 tools/build_reverse.py 生成普通話反查 Lua 資料）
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

    # 字音全表（供 tools/build_ext.py 生成 lua/xiru_phrases.lua）
    cr = {}
    for (ch, code), (py, w) in entries.items():
        key = (ch, code[:-1], int(code[-1]))
        cr.setdefault(key, (py, py + str(code[-1])))
    for (ch, code), (py, w) in ai_entries.items():
        key = (ch, code[:-1], int(code[-1]))
        cr.setdefault(key, (py, py + str(code[-1])))
    cr_lines = ["漢字	基礎碼	聲調	預編輯碼	注音"]
    for (ch, base, tone) in sorted(cr, key=lambda x: (x[0], x[1], x[2])):
        pre, com = cr[(ch, base, tone)]
        cr_lines.append(f"{ch}	{base}	{tone}	{pre}	{com}")
    (ROOT / "tools" / "char_readings.tsv").write_text("\n".join(cr_lines) + "\n", encoding="utf-8")

    # 異體字對映表：西表原字 -> 規範繁體字（保留／轉換）
    norm_lines = ["西表原字\t規範繁體\t處理"]
    stats = collections.Counter()
    for ch in sorted(norm_map):
        std, act = norm_map[ch]
        stats[act] += 1
        norm_lines.append(f"{ch}\t{std or ''}\t{act}")
    (ROOT / "tools" / "char_normalization.tsv").write_text("\n".join(norm_lines) + "\n", encoding="utf-8")
    chars_used = len({k[0] for k in entries})
    print(f"詞條 {len(entries)}、字頭 {chars_used}、Lua 對照 {len(disp)}（衝突 {conflicts}）")
    print(f"原字 {len(norm_map)}：保留原字 {stats['kept']}、轉換標準字 {stats['mapped']}")


if __name__ == "__main__":
    main()
