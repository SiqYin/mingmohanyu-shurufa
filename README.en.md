[简体中文](README.md) ｜ [繁體中文](README.zh-Hant.md) ｜ **English** ｜ [日本語](README.ja.md)

> **Xiru Ermuzi series**: [Pinyin Scheme siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi) ｜ [Character Lookup xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin) ｜ **Late-Ming Chinese Pinyin Input Method mingmohanyu-shurufa**

# Late-Ming Chinese Pinyin Input Method · mingmohanyu-shurufa

> A Rime input method based on the phonology of the *Xiru Ermuzi* (西儒耳目資). Variant letters are typed with their base letters (û→u, î→i, é→e); Mandarin pinyin reverse lookup is built in (prefix `x`); the preedit shows the correct pinyin spelling of the default candidate (e.g. type `chun`, default candidate 唇, preedit shows `chûn`).

---

## Contents

1. [What is the Xiru Ermuzi phonology?](#s1)
2. [The pinyin scheme at a glance](#s2)
3. [Installation and activation](#s3)
4. [How to type with this input method](#s4)
5. [Preedit](#s5)
6. [Simplified and traditional output](#s6)
7. [Mandarin pinyin reverse lookup](#s7)
8. [Files](#s8)
9. [Data sources and regeneration](#s9)
10. [Acknowledgements](#s10)
11. [AI-derived readings](#s11)
12. [New input rules](#s12)

---

<a id="s1"></a>

## 1. What is the Xiru Ermuzi phonology?

The *Xiru Ermuzi* (西儒耳目資) is a late-Ming phonological work compiled by the Jesuit missionary Nicolas Trigault (金尼閣), printed in Hangzhou in 1626. It spells the initials, finals and tones of the Mandarin of its time in Roman letters, together with fanqie, xiaoyun and characters. It is an important source for the study of Ming Mandarin and early modern Chinese phonology. The “Xiru Ermuzi phonology” is the system recorded in this work.

The scheme lists 21 initials (including the zero initial), 62 finals (45 open-syllable, 17 entering-tone) and five tones. Source readings consist of an initial letter plus a final (with tone mark); IPA follows UntPhesoca, “AWs-343 Xiru Ermuzi phonology”; pinyin marks the tone with digits 1–5 at the end of the syllable, and entering-tone syllables also take the coda q. Examples: 西 sī [si⁴⁴] si1; 江 kiām [kjaŋ⁴⁴] giang1; 國 kuĕ [kwɛʔ²³] guéq5; 八 pă [paʔ²³] baq5.

The source table comes from the Xiru Ermuzi · Lieyin Yunpu: 10,453 characters and 14,472 readings. Every headword is normalised to the Rime official traditional standard (OpenCC Standard Traditional — the unified forms on the left-hand side of the HK/TW/JP variant tables: 為→爲, 群→羣, 峰→峯, 眾→衆, 裡→裏, 麵→麪, 眞→真, 旣→既, 卽→即, 敎→教): all 10,453 source characters are retained (9,939 kept, 514 converted; identical character-code pairs merged). Where a standard form already exists in the source table, the original variant is kept with its own readings instead of being merged (9,939 characters were kept and 514 normalised before this collision-preserving step; final counts: 10,453 main characters / 14,466 readings). On top of that, AI-derived readings for Cantonese-only characters add 17,158 characters / 25,613 entries, giving 27,661 characters / 40,185 entries in total. See tools/char_normalization.tsv for the mappings.
---

<a id="s2"></a>

## 2. The pinyin scheme at a glance

This is the “Xiru Ermuzi Pinyin Scheme” of this series: 21 initials (including the zero initial), 62 finals (45 open-syllable and 17 entering-tone), and tones numbered 1–5 at the end of a syllable. See the [scheme repository](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi) for full details.

![Xiru Ermuzi Pinyin Scheme overview](images/scheme-overview.en.png)

![Spelling rules](images/scheme-rules.en.png)

### 2.1 Initials (21)

| Xiru original | Unt transcription (IPA) | Pinyin | Examples |
|---|---|---|---|
| `p` | p | b | 八 baq、白 béq、報 bau、奔 buen |
| `p͑` | pʰ | p | 破 po、漂 piau、平 ping |
| `t` | t | d | 東 dung、大 da、多 do、當 dang、刀 dau |
| `t͑` | tʰ | t | 通 tung、天 tién、土 tu、抬 tai、堂 tang、湍 tuon |
| `k` | k | g | 古 gu、襟 gin、更 geng、國 guéq、江 giang、光 guang |
| `k͑` | kʰ | k | 空 kung、開 kai、客 kéq、去 kyu、群 kyun、口 keu |
| `m` | m | m | 謀 meu、名 ming、廟 miau、夢 mung、木 muq |
| `n` | n | n | 難 nan、年 nién、念 nién |
| `g` | ŋ | ng | 甌 ngeu、恩 ngen、危 nguei |
| `c̹` | ts | z | 自/紫 zy、在 zai、走 zeu、坐 zo、作 zoq、盡 zin |
| `c̹͑` | tsʰ | c | 秦 cin、千 cién、清 cing、次 cy、存 cun、愁 ceu |
| `ch` | tʂ | zh | 中 zhung、州 zheu、主 zhû、竹 zhuq、正 zhîng、磚 zhuén |
| `c͑h` | tʂʰ | ch | 長 chang、川 chuén、齒 chî、出 chûq、陳 chîn、成 chîng、唇 chûn |
| `f` | f | f | 方 fang、浮 feu、扶 fu、風 fung、非 fi、肥 fi、費 fi |
| `s` | s | s | 西 si、三 san、掃 sau、索 soq、心 sin、肅 suq |
| `x` | ʂ | sh | 書 shû、誰 shui、少 shau、山 shan、身 shîn、十 sheq |
| `h` | x | h | 喉 heu、下 hia、賢 hién、休 hieu、回 huei、懷 huai、火 huo、懸 hyuén |
| `l` | l | l | 流 lieu、龍 lung、蘭 lan、落 loq、立 liq、連 lién |
| `v` | ʋ | v | 微 vi、無 vu、文/問 vuen、望 vang |
| `j` | ɻ | r | 人 rîn、如 rû、入/日 req、熱 réq、然 rén、肉 ruq |
| `Ø` | ∅ | 零聲母 y-/w-/∅ | 依 yi、延 yén、欲/玉 yiuq、月 yuéq、圓 yuén、雲 yun、二 yl、為 wei、斡 woq、勇 yung |

Notes: the IPA values of `c̹`, `c̹͑`, `ch`, `c͑h`, `g`, `v`, `x`, `h`, `j` are [ts], [tsʰ], [tʂ], [tʂʰ], [ŋ], [ʋ], [ʂ], [x], [ɻ] respectively.

### 2.2 Finals (62)

**Open-syllable finals (45)**

| Source spelling (tone mark omitted) | Unt transcription (IPA) | Pinyin | Examples |
|---|---|---|---|
| `a` | a | a | 大 da |
| `ai` | aj | ai | 再 zai、開 kai、抬 tai |
| `an` | an | an | 三 san、山 shan、蘭 lan、難 nan |
| `ao` | aw | au | 報 bau、刀 dau、考 kau、掃 sau、少 shau |
| `am` | aŋ | ang | 當 dang、常 chang、方 fang、望 vang、堂 tang |
| `i` | i | i（零聲母 yi） | 西 si、幾 gi、旗 ki、微 vi；依 yi；非/肥/費 fi |
| `in` | in | in（零聲母 yin） | 秦 cin、心 sin、今 gin、盡 zin、鱗 lin；吟 yin |
| `im` | iŋ | ing（零聲母 ying） | 情 cing、清 cing、名/明 ming、平 ping、旌 zing；盈 ying |
| `ia` | ja | ia（零聲母 ya） | 下 hia、架 gia |
| `iai` | jaj | iai（零聲母 yai） | 皆 giai |
| `iao` | jaw | iau（零聲母 yau） | 蕭 siau、漂 piau、孝 hiau、廟/渺 miau、眺 tiau；腰/遙 yau；聊 liau |
| `iam` | jaŋ | iang（零聲母 yang） | 江 giang、相 siang；仰 yang；良 liang |
| `ieu` | jəw | ieu（零聲母 yeu） | 流/留 lieu、求 kieu、救 gieu、休/朽 hieu、囚 cieu、岫 sieu；悠 yeu |
| `ie` | jɛ | ié（零聲母 yé） | 夜 yé、野 yé；些 sié |
| `ien` | jɛn | ién（零聲母 yén） | 堅/見 gién、天 tién、年 nién、千 cién、連 lién、面 mién、賢 hién；延/言/顏/眼 yén |
| `ium` | juŋ | iung（零聲母 yung） | 窮/傾 kiung；勇/擁 yung |
| `u` | u | u（零聲母 wu） | 古 gu、扶 fu、無 vu、土 tu、路 lu；烏 wu |
| `ui`／`uei`／`oei` | uj~wəj | ui／uei（零聲母 wei） | 水 shui、眉 mui；歸 guei、回 huei、危 nguei；為 wei |
| `un`／`uen`／`en`／`oen` | un~wən | un／uen（零聲母 wen） | 存 cun、敦 dun；奔 buen、文/問 vuen、昆/困 kuen、分 fuen、門 muen；溫 wen |
| `um` | uŋ | ung | 東 dung、通 tung、中 zhung、風 fung、夢 mung、龍/隴 lung |
| `uai`／`oai` | waj | uai（零聲母 wai） | 懷 huai；乖 guai、快 kuai、外 wai |
| `uam`／`oam` | waŋ | uang（零聲母 wang） | 光 guang；汪/王 wang |
| `ua`／`oa` | wa | ua（零聲母 wa） | 花/華/化 hua、耍 shua、蛙 wa、瓜 gua、誇 kua、瓦 wa、寡 gua、卦/掛 gua、髽/撾 zhua |
| `uan`／`oan` | wan | uan（零聲母 wan） | 還/環/緩/患 huan、關/慣 guan、頑/彎/灣/碗/腕 wan |
| `uem` | wəŋ | ueng（零聲母 weng） | 肱 gueng、鞃 kueng、礦 gueng |
| `uo` | wɔ | uo（零聲母 wo） | 火 huo、過 guo；渦 wo |
| `uon` | wɔn | uon（零聲母 won） | 官/觀 guon、亂 luon、湍 tuon；剜 won |
| `uen`／`oan` | wɛn | uén（零聲母 wén） | 川 chuén、磚/轉 zhuén；栓 shuén |
| `iụ` | y | yu | 懼 gyu、去 kyu、漁/與/譽/雨 yu |
| `iun` | yn | yun（gyun／kyun／yun） | 君 gyun、群 kyun、雲/運 yun |
| `o` | ɔ | o | 多 do、破 po、坐 zo |
| `en` | ən | en | 恩 ngen、根 gen、森 sen |
| `eu` | əw | eu | 喉/後 heu、浮 feu、州 zheu、走/奏 zeu、愁 ceu、口 keu、樓 leu、謀/戊/眸/畝 meu、壽/守/收/首 sheu、甌 ngeu |
| `em` | əŋ | eng | 更 geng、爭 zheng、行 heng |
| `e` | ɛ | é | 者 zhé；遮/車/奢 zhé/ché/shé |
| `en`／`ien` | ɛn | én | 纏 chén、然 rén |
| `iue` | ɥɛ | yué | 靴 hyué、瘸 kyué |
| `iuen` | ɥɛn | yuén | 懸 hyuén、眷 gyuén、戀 lyuén、旋 syuén、圓/願 yuén |
| `i` | ɨ | î | 智/芝 zhî、齒 chî、時/詩 shî |
| `in` | ɨn | în | 陳 chîn、振 zhîn、身/神/森 shîn、人 rîn |
| `im` | ɨŋ | îng | 正 zhîng、成/盛 chîng、盛 shîng |
| `u̇` | ɯ | y | 自/紫 zy、次 cy、事 sy |
| `ul` | ɯ˞ | yl | 二 yl |
| `ụ` | ʉ | û | 主/燭 zhû、書 shû、如 rû |
| `un` | ʊn | ûn | 唇 chûn |

**Entering-tone finals (17)**

| Source spelling (tone mark omitted) | Unt transcription (IPA) | Pinyin | Examples |
|---|---|---|---|
| `a` | aʔ | aq | 八 baq、伐 faq、鍤 chaq |
| `e` | ɛʔ | éq | 白/百 béq、客 kéq、熱 réq、涉 shéq |
| `ia` | jaʔ | iaq（零聲母 yaq） | 軋 yaq；甲 giaq |
| `ie` | jɛʔ | iéq（零聲母 yéq） | 節/接 ziéq、切 ciéq、別 biéq、鐵 tiéq、列 liéq、滅 miéq；葉/咽/噎 yéq |
| `io` | jɔʔ | ioq（零聲母 yoq） | 嶽 yoq；虐 nioq、削 sioq |
| `iȯ` | jʊʔ | iuq（零聲母 yiuq，唯一例外） | 欲/玉 yiuq；曲 kiuq |
| `ue`／`uȯ`／`oe` | wɛʔ | uéq（零聲母 wéq） | 國 guéq；說/拙 shuéq；惑/獲 huéq |
| `uo` | wɔʔ | uoq（零聲母 woq） | 斡 woq；活 huoq、郭 guoq |
| `o` | ɔʔ | oq | 作 zoq、落 loq、索 soq、鶴/闔 hoq、濯 zhoq |
| `ė` | əʔ | eq | 日/入 req、十 sheq |
| `iue` | ɥɛʔ | yuéq | 月 yuéq、決 gyuéq、血 hyuéq |
| `iė` | ɪʔ | iq（零聲母 yiq） | 急 giq、立 liq、跡 ziq；一 yiq；「的」本音 diq |
| `iụ` | ʏʔ | yuq | 恤 syuq |
| `ụ` | ɵʔ | ûq | 出 chûq；「入」又音 rûq |
| `ȯ`／`uȯ`／`u` | ʊʔ | uq（零聲母 wuq） | 不 fuq、肅 suq、六 luq、木/穆 muq、竹/築 zhuq、骨 guq、肉 ruq、矗 chuq；屋/沃 wuq |
| `oe`／`u̇`／`u` | ʊʔ~wəʔ | uq／ueq | 卒 zuq、促 cuq；佛 fueq、物 vueq；率/帥/蟀 sueq |
| `ua`／`oa` | waʔ | uaq（零聲母 waq） | 刷 shuaq、滑 huaq、刮 guaq |

### 2.3 Tones

| Tone | Source mark | Value | Number | Example |
|---|---|---|---|---|
| Yin-ping (clear level) | ¯（ā） | 44 | 1 | 西 si1 |
| Yang-ping (muddy level) | ˆ（â） | 21 | 2 | 秦 cin2 |
| Shang (rising) | ˋ（à） | 53 | 3 | 古 gu3 |
| Qu (departing) | ´（á） | 35 | 4 | 大 da4 |
| Ru (entering) | ˘（ă） | 23 | 5 | 八 baq5 |

Tone digits follow the syllable; entering-tone syllables also take `q`: 八 `baq5`, 國 `guéq5`, 月 `yuéq5`, 出 `chûq5`.

### 2.4 Spelling notes

- Apical vowels: `î` [ɨ] (i after ch, c͑h, x, j: 知 `zhî`, 時 `shî`), `în` [ɨn] (人 `rîn`), `îng` [ɨŋ] (成 `chîng`); `y` [ɯ] (自 `zy`, 次 `cy`, 事 `sy`); `û` [ʉ] (after ch, c͑h, x, j: 書 `shû`, 主 `zhû`, 如 `rû`), `ûn` [ʊn] (唇 `chûn`), `ûq` [ɵʔ] (出 `chûq`).
- `é` [ɛ] and `e` [ə] are distinct: 者 `zhé`, 白 `béq`, 川 `chuén` use `é`; 恩 `ngen`, 更 `geng`, 喉 `heu` use `e`.
- Final `ao` is written `au`, `iao` as `iau`, `yao` as `yau`: 刀 `dau`, 蕭 `siau`, 腰 `yau`.
- Closed finals: `ui` [uj] (水 `shui`, 眉 `mui`), `uei` [uj~wəj] (歸 `guei`, 回 `huei`, 危 `nguei`); `un` [un] (存 `cun`), `uen` [un~wən] (奔 `buen`, 文 `vuen`, 昆 `kuen`). Source `oei` is written `uei` in the pinyin column.
- Zero-initial i-medial finals start with `y`, u-medial finals with `w` (ie→yé, ien→yén, uan→wan, uo→wo); `yi` and `wu` are kept; the exception is `yiuq` (玉, 欲), which coexists with `yuq`; `yun`, `yué` etc. are never written `iun`, `iué`. The zero-initial form of `ium` is written `yung`: here the `u` of [juŋ] does not merge with `y` (`yu`) (as with `yiuq`/`yuq`), so it would theoretically be `yiung`, but since `yiung` and `yung` do not contrast, it is abbreviated to `yung`.

---

<a id="s3"></a>

## 3. Installation and activation

This is a Rime input method schema for Weasel, Squirrel, Trime, fcitx-rime and other Rime frontends.

1. Copy the following files into your Rime user directory (e.g. `%APPDATA%\Rime` on Windows, `~/Library/Rime` on macOS):
   - `xiruermuzi.schema.yaml`
   - `xiruermuzi.dict.yaml`
   - `xiruermuzi.word.dict.yaml`
   - `lua/xiru.lua`, `lua/xiru_fancha.lua`, `lua/xiru_phrases.lua` (keep the `lua` subfolder)
   - `opencc/` (copy the whole folder as-is; used for switching to 吳語漢字, HK, TW, JP, 雪螢漢字, Simplified, etc.)
2. No external `luna_pinyin` (or any other schema) is required: the Mandarin reverse-lookup data is bundled in `lua/xiru_fancha.lua`.
3. Redeploy Rime (Weasel: right-click the tray icon → “Redeploy”; Trime: deploy/redeploy).
4. Switch schema with `F4` or choose **明末漢語** in the schema menu.

### Files and folders required for Rime deployment (self-managed Rime users)

Whether you use Weasel, Squirrel, Trime or fcitx-rime, you **only** need to place the following into your Rime user folder (e.g. Weasel `%APPDATA%\Rime`, Squirrel `~/Library/Rime`, Trime `/storage/emulated/0/rime`):

```text
<Rime user folder>/
├── xiruermuzi.schema.yaml      # schema
├── xiruermuzi.dict.yaml        # main dictionary
├── xiruermuzi.word.dict.yaml   # single-character readings (including AI-derived)
├── default.custom.yaml         # optional: or add - {schema: xiruermuzi} at the top of schema_list
├── lua/                        # this subfolder must be kept
│   ├── xiru.lua                # preedit, tone/shorthand/ng display, phrase translator, reverse lookup
│   ├── xiru_fancha.lua         # embedded Mandarin reverse-lookup data
│   └── xiru_phrases.lua        # extension lexicon data (all reading combinations, frequency-ranked)
└── opencc/                     # must be kept: glyph standards copied verbatim from SiqYin/wugniu_suwu
    ├── s2wy.json / t2wy.json / SWCharacters.txt / SWPhrases.txt   # Wuyu Hanzi standard
    ├── s2sy.json / t2sy.json / SYCharacters.txt                   # Xueying Hanzi standard
    └── TSCharacters.txt/.ocd/.ocd2 / TSPhrases.txt/.ocd/.ocd2
```

**Do not put into the Rime user folder** (development/generation/docs only): `tools/` (including `.cache/`, `source.tsv`, `ai_derived.tsv`, `char_readings.tsv`, `*build*.py`, …), `images/`, `README*.md`, `.git/`, the raw dictionaries `sougouciku.dict.yaml` and `luna_pinyin.sogou.dict.yaml` (only used to generate `xiru_phrases.lua`), and the obsolete `*.xiru.dict.yaml`.

### Files and folders required on Android (Trime)

- **Where**: `/storage/emulated/0/rime/` (Trime's user data folder; not `rime/build/`, and no extra nested folder).
- **Files** (directly under `/storage/emulated/0/rime/`): `xiruermuzi.schema.yaml`, `xiruermuzi.dict.yaml`, `xiruermuzi.word.dict.yaml`, and `default.custom.yaml` (or add `- {schema: xiruermuzi}` at the top of the existing `schema_list:`).
- **Subfolders** (keep hierarchy): `/storage/emulated/0/rime/lua/` (`xiru.lua`, `xiru_fancha.lua`, `xiru_phrases.lua`) and `/storage/emulated/0/rime/opencc/` (copy the whole `opencc/` folder as-is).
- **Do not copy**: `sougouciku.dict.yaml`, `luna_pinyin.sogou.dict.yaml` (raw sources), old `sougouciku.xiru.dict.yaml` / `luna_pinyin.sogou.xiru.dict.yaml` (obsolete — delete if present on the phone), `tools/`, `images/`, `README*`, `.git/`.
- Before deploying, delete stale `build/xiruermuzi.*` (or the whole `rime/build/`) so Trime recompiles.
- If the log says `Failed to deploy theme config file '思无邪45键.trime.yaml'`, the selected Trime theme file is missing; re-select an installed theme in Trime settings (unrelated to this scheme, but it may break the keyboard UI/app).


> The schema requires librime-lua support (included in mainstream Rime frontends).

---

<a id="s4"></a>

## 4. How to type with this input method

### 4.1 Input rules

- **Type letters only; do not type tone digits.** Tone numbers 1–5 are used for annotation and as selection keys; characters with the same syllable but different tones are listed together.
- **Type in this scheme's spelling**: 西 `si`, 秦 `cin`, 古 `gu`, 江 `giang`, 君 `gyun`, 群 `kyun`, 書 `shu`, 人 `rin`, 自 `zy`.
- **Type variant letters as their base letters** — û→u, î→i, é→e:
  - 唇, 春, 純 → `chun`, `shun`
  - 磚, 轉 → `zhuen` (zhuén)
  - 群 → `kyun`; 君 → `gyun`
  - 知, 時, 日 → `zhi`, `shi`, `ri` (zhî, shî, rîn)
  - 書, 主, 如 → `shu`, `zhu`, `ru` (shû, zhû, rû)
  - 出 → `chuq` (chûq)
  - 月 → `yueq`; 國 → `gueq`; 血 → `hyueq`
  - 白, 百 → `beq`; 客 → `keq`; 熱 → `req`
- **The entering-tone coda `q` is typed**: 八 `baq`, 國 `gueq`, 月 `yueq`, 出 `chuq`, 玉 `yiuq`.
- **Some different spellings share a code**: e.g. `chu` matches 除 (`chû`) and 鋤 (`chu`) as well; candidates are listed together and the preedit shows the proper spelling of the highlighted candidate.

### 4.2 Examples

| To type | Keys | Note (preedit example) |
|---|---|---|
| 西 | `si` | si (西) |
| 秦 | `cin` | cin (秦) |
| 江 | `giang` | giang (江) |
| 國 | `gueq` | guéq (國) |
| 月 | `yueq` | yuéq (月) |
| 唇 | `chun` | chûn (唇) |
| 磚 | `zhuen` | zhuén (磚) |
| 群 | `kyun` | kyun (群) |
| 書 | `shu` | shû (書) |
| 人 | `rin` | rîn (人) |
| 恤 | `syuq` | syuq (恤) |
| 玉 | `yiuq` | yiuq (玉) |

---

<a id="s5"></a>

## 5. Preedit

When you type a string, the preedit is not a raw echo of the keys: it shows **the correct Xiru Ermuzi spelling of the default candidate**, keeping û, î, é and omitting tone digits.

- Type `chun`; if the default candidate is 唇 (`chûn2`), the preedit shows **`chûn`**.
- Type `chu`; if the default candidate is 除 (`chû2`), it shows **`chû`**; if it is 鋤 (`chu2`), it shows **`chu`**.
- Type `zhuen`; if the default candidate is 磚 (`zhuén1`), it shows **`zhuén`**.

This is implemented in `lua/xiru.lua` (`lua_filter@*xiru*preedit_filter`): a map from “character + letter code” to the proper spelling rewrites the candidate's preedit and comment without changing ranking. Mandarin reverse lookup is handled by `fancha_translator` (`lua_translator@*xiru*fancha_translator`) in the same file, reading the bundled data in `lua/xiru_fancha.lua`.

---

<a id="s6"></a>

## 6. Glyph standards and multi-standard switching

All dictionary headwords are normalised to the **Rime official traditional standard** (OpenCC Standard Traditional — the unified forms on the left-hand side of the HK/TW/JP variant tables: 為→爲, 群→羣, 峰→峯, 眾→衆, 裡→裏, 麵→麪, 眞→真, 旣→既, 卽→即, 敎→教), which is the default output. The schema menu can also switch to the OpenCC standards copied verbatim from wugniu_suwu: 吳語漢字, 香港漢字, 臺灣漢字, 日本漢字, 汉字, 雪螢漢字 (all derived from this unified standard). Original variants and all readings can be looked up on the [character lookup site](https://github.com/SiqYin/xiruermuzi-ziyin).

**Extension lexicon**: `tools/build_ext.py` turns `sougouciku` and the large `luna_pinyin.sogou` into the sectioned table in `lua/xiru_phrases.lua` (frequency-scored, instant matching across all reading combinations of each character) instead of importing pre-encoded extension dictionaries into Rime; the raw `sougouciku.dict.yaml` and `luna_pinyin.sogou.dict.yaml` remain untouched as conversion sources only. No `.xiru.dict.yaml` files are needed; the compiled `table.bin` is about 0.35 MB, so on-device deployment is fast and stable.

---

<a id="s7"></a>

## 7. Mandarin pinyin reverse lookup

The scheme has no initial `x`, so the `x` key is free and serves as the prefix for Mandarin pinyin reverse lookup:

- Type a backtick `` ` `` followed by Hanyu Pinyin, e.g. `` `guo ``, `` `chun ``, `` `qiu `` (the same prefix as rime-cantonese); candidates come from the Mandarin dictionary and their comments show the corresponding Xiru Ermuzi reading with its tone (丘 → `kieu1`).
- The reverse-lookup data is bundled in `lua/xiru_fancha.lua` and candidates are produced directly by `fancha_translator` in `lua/xiru.lua`, with **no dependency on an external `luna_pinyin` or any other schema**; selection and output work as usual.
- Examples: `` `guo `` → 國, 過, 郭, etc.; `` `qiu `` → 丘 (comment kieu1), 求, etc.

> In Mandarin pinyin, ü is entered as `v` (e.g. `` `nv `` for 女, `` `lv `` for 旅), as usual in Rime.

---

<a id="s8"></a>

## 8. Files

```text
mingmohanyu-shurufa/
├── xiruermuzi.schema.yaml        Rime schema (backtick Mandarin lookup, tone keys & shorthand, lua preedit and phrase translator)
├── xiruermuzi.dict.yaml          主词典（仅引入字音表；扩展词库改由 lua/xiru_phrases.lua 即时比对）
├── xiruermuzi.word.dict.yaml     character readings (10,530 source-derived chars/14,572 entries + 17,158 AI-derived chars/25,613 entries = 27,661 chars, 40,185 entries)
├── sougouciku.dict.yaml          raw Sogou dictionary (conversion source, not imported directly)
├── luna_pinyin.sogou.dict.yaml   raw large Sogou dictionary (~16 MB, conversion source, not imported directly)
├── images/                       localized figures (overview, spelling rules)
├── lua/
│   ├── xiru.lua                  preedit filter + Mandarin reverse lookup (fancha_translator)
│   └── xiru_fancha.lua           bundled Mandarin reverse-lookup data (Mandarin syllable → character / Xiru reading)
├── opencc/                       OpenCC glyph standards and dictionaries (copied verbatim from wugniu_suwu; HK/TW/JP configs come from Rime built-in OpenCC)
├── tools/
│   ├── char_readings.tsv         字音全表（字、基础码、声调、预编辑码；build_ext.py 输入）
│   ├── source.tsv                source table + Unt transcription (1,522 rows)
│   ├── build_dict.py             builds dictionaries, lua/xiru.lua and readings.tsv (normalised to the Rime essay.txt standard)
│   ├── build_reverse.py          builds lua/xiru_fancha.lua (bundled Mandarin reverse-lookup data)
│   ├── build_ext.py              生成 lua/xiru_phrases.lua（扩展到词库与各字读音、词频分数）
│   ├── readings.tsv              Xiru reading table per character (input to build_reverse.py)
│   ├── char_normalization.tsv    source character → standard traditional character (kept / mapped)
│   └── xiru_filter_template.lua  Lua template (preedit filter + reverse lookup)
├── README.md                     Simplified Chinese (default)
├── README.zh-Hant.md             Traditional Chinese
├── README.en.md                  English
└── README.ja.md                  Japanese
```

---

<a id="s9"></a>

## 9. Data sources and regeneration

- Readings come from the *Xiru Ermuzi · Lieyin Yunpu* in osfans/MCPDict; IPA follows UntPhesoca (phesoca), “AWs-343 *Xiru Ermuzi* phonology”; pinyin follows this series' Xiru Ermuzi Pinyin Scheme.
- Headwords are normalised to the **Rime official traditional standard** (OpenCC Standard Traditional), cross-checked with Unihan/OpenCC variant data and manual corrections; characters without a standard counterpart are kept as-is and none are omitted (see `tools/char_normalization.tsv`). Candidate weights follow GB2312 commonness tiers of the simplified form so common characters come first.
- Regenerate with:

```bash
python tools/build_dict.py
```

On first run it downloads the OpenCC dictionaries, Unihan variant data and Rime's essay.txt into `tools/.cache/` (network required).

---

<a id="s10"></a>

## 10. Acknowledgements

- Reading data: *Xiru Ermuzi · Lieyin Yunpu* in osfans/MCPDict (<https://github.com/osfans/MCPDict>).
- IPA transcription: UntPhesoca (phesoca), “AWs-343 *Xiru Ermuzi* phonology” (<https://phesoca.com/aws/343/>).
- Related projects: this series' [siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi) and [xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin); Rime schema structure and reverse lookup inspired by [xinganhua-fuvufa](https://github.com/SiqYin/xinganhua-fuvufa) and [wugniu_suwu](https://github.com/SiqYin/wugniu_suwu). Thanks to the Rime input method platform.

---

<a id="s11"></a>

## 11. AI-derived readings (characters absent from the source table)

- Compared with the rime-cantonese syllabary (27,006 characters with Cantonese readings), 17,208 characters are absent from the source table (10,453 characters).
- `tools/ai_derived.tsv` provides theoretical readings for 17,208 characters; after glyph normalisation and identical character-code merging, 17,158 characters / 25,613 AI-derived readings are written into `xiruermuzi.word.dict.yaml` with lower weight (after an “AI 推導字音” comment), `lua/xiru.lua` and the Mandarin reverse-lookup data. The original `tools/source.tsv` is untouched. The derivation has been fully redone: every reading from 《切韻正心》《廣韻》《集韻》 is merged per character, variants inherit all readings of their source-table target (e.g. 為 inherits all four readings of 爲: nguei2/nguei4/wei2/wei4), and characters without rime-book data are mapped separately for every Cantonese syllable instead of being reduced to a single reading.
- Derivation order: rime-book small rhymes matched to source-table readings → variant-character mapping → Cantonese homophones (same jyutping, matching Mandarin, consistent with rime books) → syllable-level Cantonese correspondence. The lookup site marks such readings with a gold frame and an “AI-derived” tag.


---

<a id="s12"></a>

## 12. New input rules (tones, shorthand, polyphonic words, ranking)

- **Display name**: the schema menu shows **明末漢語**.
- **Optional tone keys**: append `j` (tone 1), `jj` (tone 2), `x` (tone 3), `xx` (tone 4), `q` (entering tone 5) to a syllable, e.g. `baj`, `bax`, `baxx`, `baq`. These keys only narrow candidates; they are never shown in the pinyin annotation and may always be omitted.
- **Entering coda q is optional**: typing `ba` also matches 八, and the preedit still shows the original full spelling `baq` (q kept, no tone digit).
- **Spelling shorthand**: `ui` may stand for `uei`, and `un` for `uen` (typing `gui` yields 歸/傀 and the preedit shows `guei`; typing `chun` also matches `chuen` words such as 川/穿 and the preedit shows `chuén`).
- **Candidate comments carry tones**: pinyin comments next to candidates include the tone digit by default (丘 `kieu1`, 唇 `chûn2`, 八 `baq5`), while the preedit keeps the toneless full spelling.
- **All reading combinations of a word work**: every character’s full reading set is combined, so 明 (meng/ming) + 末 (miq/moq) yields 明末 for all four inputs `ming'mo`, `ming'moq`, `meng'mo`, `meng'miq`. Implemented on the fly by `lua/xiru_phrases.lua` + `phrase_translator`; no Cartesian expansion into the compiled Rime dictionary (`table.bin` stays ~0.35 MB for fast, stable mobile deployment).
- **Word candidates are ranked purely by word frequency** (Rime essay.txt frequency, then character commonness as tiebreak), never by tone or reading order.
- Ng-initial omission: syllables starting with `ng` may be typed without `ng`, e.g. `ngai` → `ai` (哀), `ngan` → `an` (岸), `ngo` → `o` (我); the preedit and candidate comment still show the full original `ngai`, `ngan`, `ngo`.
- **Glyph standard**: all dictionary headwords are normalized to the **Rime official traditional standard** (OpenCC Standard Traditional — the unified forms on the left-hand side of the HK/TW/JP variant tables: 為→爲, 群→羣, 峰→峯, 眾→衆, 裡→裏, 麵→麪, 眞→真, 旣→既, 卽→即, 敎→教). By default this standard is output directly; the imported `opencc/` also offers switchable standards 吳語漢字, 香港漢字, 臺灣漢字, 日本漢字, 汉字, 雪螢漢字 (all derived from this unified standard).
