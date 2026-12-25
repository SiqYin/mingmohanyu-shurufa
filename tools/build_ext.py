#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把搜狗扩展词库预先编码为西儒耳目資可用的词库。

原始词库 sougouciku.dict.yaml / luna_pinyin.sogou.dict.yaml 不含音節碼，由 Rime
部署时按字表自动编码。本方案字表只收《西儒耳目資》的 10,453 个原字（10,173 个
规范字头），缺少大量现代常用字（如 鐵、型、苯、嗎、啊 等）；若直接导入原始词库，
Rime 会为无法编码的词条大量输出 Encode failure，部署耗时极长甚至卡死。

本脚本读取原始词库，把可映射的简化字／异体字转为本方案字头，写出显式音節碼；
确实包含字表外字符、无法用西儒拼音打出的词条跳过（原始文件保留不动）。
输出：
  sougouciku.xiru.dict.yaml
  luna_pinyin.sogou.xiru.dict.yaml
用法（在仓库根目录）：python tools/build_ext.py
"""
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
WORD = ROOT / "xiruermuzi.word.dict.yaml"
NORM = ROOT / "tools" / "char_normalization.tsv"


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


def load_essay():
    """Rime essay.txt 常用詞表：用於篩選大型擴展詞庫中值得保留的常用詞與成語。"""
    p = CACHE / "essay.txt"
    if not p.exists():
        return set()
    out = set()
    for line in p.read_text("utf-8").splitlines():
        parts = line.split("\t")
        if parts and len(parts[0]) >= 2:
            out.add(parts[0])
    return out


def main():
    code_best = {}
    for line in WORD.read_text("utf-8").splitlines():
        if "\t" in line and not line.startswith("#"):
            parts = line.split("\t")
            if len(parts[0]) == 1 and len(parts) >= 3:
                ch, code, w = parts[0], parts[1], int(parts[2])
                old = code_best.get(ch)
                if old is None or w > old[1]:
                    code_best[ch] = (code, w)
    chars = set(code_best)
    print(f"字表字頭 {len(chars)}")
    essay = load_essay()
    print(f"essay 常用詞 {len(essay)}")

    graph = load_opencc_graph()

    def to_char(ch):
        """把字表外字符映射为字表内最接近的规范／异体字形；找不到返回 None。"""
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

    def encode_phrase(phrase):
        out_chars = []
        codes = []
        changed = False
        for ch in phrase:
            if not is_han(ch):
                return None
            rep = map_char(ch)
            if rep is None:
                return None
            if rep != ch:
                changed = True
            out_chars.append(rep)
            codes.append(code_best[rep][0])
        return "".join(out_chars), " ".join(codes), changed

    def process(src_name, out_name, fmt, prune=False):
        src = ROOT / src_name
        out = ROOT / out_name
        seen = set()
        lines = [
            "# Rime dictionary", "# encoding: utf-8", "#",
            f"# 由 tools/build_ext.py 自原始詞庫 {src_name} 轉換：",
            "# 將可映射字形轉為本方案字頭，預先寫出西儒音節碼；",
            "# 含字表外字符、無法以本方案編碼的詞條不入表（原始檔案保留）。",
        ]
        if prune:
            lines += [
                "# 大型詞庫精簡：只保留單字、雙字詞及 Rime essay 常用詞表內之詞語／成語，",
                "# 以控制行動端部署體積（原始 85 萬條全部預編碼會達 39 MB，手機部署會記憶體爆滿而卡死）。",
            ]
        lines += [
            "---", f"name: {out_name[:-len('.dict.yaml')]}",
            'version: "2022.3.31"', "sort: by_weight", "...", "",
        ]
        total = ok = skip = changed_n = pruned = 0
        started = False
        for raw in src.read_text("utf-8").splitlines():
            line = raw.strip()
            if not started:
                if line == "...":
                    started = True
                continue
            if not line or line.startswith("#"):
                continue
            if fmt == "tab":
                parts = raw.split("\t")
                phrase = parts[0].strip()
                weight = parts[2].strip() if len(parts) >= 3 else ""
            else:
                phrase = line
                weight = ""
            if not phrase:
                continue
            total += 1
            res = encode_phrase(phrase)
            if not res:
                skip += 1
                continue
            out_phrase, code, changed = res
            key = (out_phrase, code)
            if key in seen:
                continue
            seen.add(key)
            if prune and not (len(out_phrase) <= 2 or out_phrase in essay):
                pruned += 1
                continue
            ok += 1
            if changed:
                changed_n += 1
            w = int(weight) if weight.isdigit() and int(weight) > 0 else 100
            lines.append(f"{out_phrase}\t{code}\t{w}")
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"{out_name}：原始 {total}、入表 {ok}、跳過 {skip}、精簡 {pruned}、字形轉換 {changed_n}、{out.stat().st_size} bytes")

    process("sougouciku.dict.yaml", "sougouciku.xiru.dict.yaml", "tab")
    process("luna_pinyin.sogou.dict.yaml", "luna_pinyin.sogou.xiru.dict.yaml", "line", prune=True)


if __name__ == "__main__":
    main()
