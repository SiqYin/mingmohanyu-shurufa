#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把两个搜狗扩展词库编入 Lua 短语资料 lua/xiru_phrases.lua。

为何不用 Rime 词典展开：每个词中每个字都有多个读音（明 meng/ming、末 miq/moq…），
若要所有读音组合都能搜到该词，必须在词典中枚举笛卡尔积，条目会从 17 万暴涨到百万级，
手机端部署再次卡死。改由 lua/xiru.lua 的 phrase_translator 在输入时即时按「各字读音组合」
比对该词表，既保证所有组合可搜，又不增加编译词典体积。

输入：
  tools/char_readings.tsv     由 tools/build_dict.py 生成的字音全表（字、基础码、声调、预编辑码）
  sougouciku.dict.yaml        小型搜狗扩展词库（原始）
  luna_pinyin.sogou.dict.yaml 大型搜狗扩展词库（原始）
输出：
  lua/xiru_phrases.lua
用法（在仓库根目录）：python tools/build_ext.py
"""
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
READINGS = ROOT / "tools" / "char_readings.tsv"
NORM = ROOT / "tools" / "char_normalization.tsv"
OUT = ROOT / "lua" / "xiru_phrases.lua"


def is_han(ch):
    o = ord(ch)
    return (0x3400 <= o <= 0x4DBF or 0x4E00 <= o <= 0x9FFF or 0xF900 <= o <= 0xFAFF
            or 0x20000 <= o <= 0x2A6DF or 0x2A700 <= o <= 0x2EBEF
            or 0x30000 <= o <= 0x3134F or 0x2F800 <= o <= 0x2FA1F)


def load_opencc_graph():
    graph = defaultdict(set)

    def link(a, b):
        if a != b:
            graph[a].add(b)
            graph[b].add(a)

    for name in ("STCharacters.txt", "TSCharacters.txt", "TWVariants.txt", "HKVariants.txt"):
        p = CACHE / name
        if not p.exists():
            continue
        for line in p.read_text("utf-8").splitlines():
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and len(parts[0]) == 1:
                for v in parts[1].split():
                    if len(v) == 1 and is_han(v) and is_han(parts[0]):
                        link(parts[0], v)
    if NORM.exists():
        for line in NORM.read_text("utf-8").splitlines()[1:]:
            parts = line.split("\t")
            if len(parts) >= 2 and len(parts[0]) == 1 and len(parts[1]) == 1 and is_han(parts[0]) and is_han(parts[1]):
                link(parts[0], parts[1])
    return graph


def main():
    readings = defaultdict(list)
    count = 0
    for line in READINGS.read_text("utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) < 5:
            continue
        ch, base, tone, pre = p[0], p[1], p[2], p[3]
        readings[ch].append((base, tone, pre))
        count += 1
    chars = set(readings)
    essay = set()
    freq = {}
    epath = CACHE / "essay.txt"
    if epath.exists():
        for line in epath.read_text("utf-8").splitlines():
            parts = line.split("	")
            if len(parts) >= 2:
                w = parts[1].strip()
                if w.isdigit():
                    freq[parts[0]] = int(w)
                if parts and len(parts[0]) >= 2:
                    essay.add(parts[0])
    print(f"字表字頭 {len(chars)}、字音 {count}、essay 常用詞 {len(essay)}")

    graph = load_opencc_graph()

    def to_char(ch):
        if ch in chars:
            return ch
        seen = {ch}
        q = deque([ch])
        while q:
            u = q.popleft()
            for v in graph.get(u, ()):
                if v in chars:
                    return v
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return None

    cache = {}

    def map_char(ch):
        if ch not in cache:
            cache[ch] = to_char(ch)
        return cache[ch]

    phrases = {}
    stats = defaultdict(int)
    for src_name, fmt in (("sougouciku.dict.yaml", "tab"), ("luna_pinyin.sogou.dict.yaml", "line")):
        src = ROOT / src_name
        started = False
        for raw in src.read_text("utf-8").splitlines():
            line = raw.strip()
            if not started:
                if line == "...":
                    started = True
                continue
            if not line or line.startswith("#"):
                continue
            phrase = raw.split("\t")[0].strip() if fmt == "tab" else line
            if not phrase:
                continue
            stats["total"] += 1
            if len(phrase) < 2 or len(phrase) > 8:
                stats["length"] += 1
                continue
            out = []
            ok = True
            for ch in phrase:
                if not is_han(ch):
                    ok = False
                    break
                rep = map_char(ch)
                if rep is None or rep not in chars:
                    ok = False
                    break
                out.append(rep)
            if not ok:
                stats["unmappable"] += 1
                continue
            ph = "".join(out)
            # 大型擴展詞庫精簡：只保留單字、雙字詞及 Rime essay 常用詞表內之詞語／成語，
            # 控制 Lua 資料與行動端記憶體體積（原始 85 萬條全部載入過於龐大）。
            if src_name.startswith("luna_") and not (len(ph) <= 2 or ph in essay):
                stats["pruned"] += 1
                continue
            if ph in phrases:
                continue
            # 詞頻排序分數（完全不看聲調）：優先 Rime essay 詞頻，次以各字常用度加總
            ew = freq.get(ph, 0) or freq.get(phrase, 0)
            charsum = sum(freq.get(c, 0) for c in ph)
            score = (10 ** 12 if ew > 0 else 0) + ew * 10 ** 6 + min(charsum, 999999)
            phrases[ph] = score
            stats[src_name] += 1

    out_lines = [
        "-- lua/xiru_phrases.lua —— 擴展詞庫詞語與各字讀音表（供 lua/xiru.lua 的 phrase_translator 使用）",
        "-- 由 tools/build_ext.py 自 sougouciku.dict.yaml、luna_pinyin.sogou.dict.yaml 轉換。",
        "-- 格式：R|字|基礎碼,聲調,預編輯碼寫法;...   P|詞頻分數|詞語",
        "return [==[",
    ]
    for ch in sorted(readings, key=ord):
        items = ";".join(f"{b},{t},{pre}" for b, t, pre in readings[ch])
        out_lines.append(f"R|{ch}|{items}")
    for ph, score in sorted(phrases.items(), key=lambda kv: (-kv[1], kv[0])):
        out_lines.append(f"P|{score}|{ph}")
    out_lines.append("]==]")
    OUT.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"詞語 {len(phrases)}（{dict(stats)}）；{OUT.name} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
