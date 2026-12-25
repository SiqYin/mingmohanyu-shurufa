#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成普通話拼音反查資料 lua/xiru_fancha.lua。

字頭取自 tools/readings.tsv（由 tools/build_dict.py 生成）；普通話讀音取自
Rime 朙月拼音（luna_pinyin.dict.yaml），缺字以 Unihan kMandarin 補全。
以 lua_translator 內嵌資料查詢，不依賴外部 luna_pinyin 方案或額外詞典編譯。
"""
import re
import unicodedata
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
READINGS = ROOT / "tools" / "readings.tsv"
OUT = ROOT / "lua" / "xiru_fancha.lua"


def fetch(url, path):
    if path.exists() and path.stat().st_size > 0:
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    print("下載", url)
    urllib.request.urlretrieve(url, path)


def main():
    weights = defaultdict(int)
    xiru_readings = defaultdict(list)
    lines = READINGS.read_text("utf-8").splitlines()
    for line in lines[1:]:
        if "\t" not in line:
            continue
        ch, py, w = line.split("\t")[:3]
        weights[ch] = max(weights[ch], int(w))
        xiru_readings[ch].append(py)
    # 每个字的西儒读数按权重降序排列（readings.tsv 已排好），去重
    for ch in xiru_readings:
        seen = set()
        uniq = []
        for py in xiru_readings[ch]:
            if py not in seen:
                seen.add(py)
                uniq.append(py)
        xiru_readings[ch] = uniq

    luna_path = CACHE / "luna_pinyin.dict.yaml"
    fetch("https://raw.githubusercontent.com/rime/rime-luna-pinyin/master/luna_pinyin.dict.yaml", luna_path)
    codes = defaultdict(set)
    for line in luna_path.read_text("utf-8").splitlines():
        if "\t" in line and not line.startswith("#"):
            p = line.split("\t")
            if len(p[0]) == 1 and len(p) >= 2:
                for code in p[1].split():
                    if re.fullmatch(r"[a-z]+", code):
                        codes[p[0]].add(code)

    # Unihan kMandarin 補全朙月未收字
    uz = CACHE / "Unihan.zip"
    fetch("https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip", uz)
    with zipfile.ZipFile(uz) as zf:
        for line in zf.read("Unihan_Readings.txt").decode("utf-8", "ignore").splitlines():
            parts = line.split("\t")
            if len(parts) >= 3 and parts[1] == "kMandarin":
                ch = chr(int(parts[0][2:], 16))
                if ch in codes:
                    continue
                for code in parts[2].split():
                    s = unicodedata.normalize("NFD", code)
                    s = "".join(c for c in s if not ("\u0300" <= c <= "\u036f"))
                    s = s.replace("ü", "v").replace("u:", "v")
                    if re.fullmatch(r"[a-z]+", s):
                        codes[ch].add(s)

    rows = []
    for ch in codes:
        if ch not in weights:
            continue
        comment = " ".join(xiru_readings.get(ch, []))
        for code in codes[ch]:
            rows.append((code, ch, weights[ch], comment))
    rows.sort(key=lambda r: (r[0], -r[2], r[1]))

    data = "\n".join(f"{code}|{ch}|{w}|{comment}" for code, ch, w, comment in rows)
    lua = (
        "-- lua/xiru_fancha.lua —— 普通話拼音反查資料（供 lua/xiru.lua 的 x 前綴反查使用）\n"
        "-- 由 tools/build_reverse.py 生成，勿手改。\n"
        "-- 格式：普通話音節|漢字|權重|西儒耳目資讀音\n"
        "return [==[\n" + data + "\n]==]\n"
    )
    OUT.write_text(lua, encoding="utf-8")
    print(f"已寫入 lua/{OUT.name}：字頭 {len(set(c for c in codes if c in weights))}、條目 {len(rows)}")


if __name__ == "__main__":
    main()
