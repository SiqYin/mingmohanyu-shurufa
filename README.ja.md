[简体中文](README.md) ｜ [繁體中文](README.zh-Hant.md) ｜ [English](README.en.md) ｜ **日本語**

> **西儒耳目資シリーズ**：[拼音方案 siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi) ｜ [字音検索 xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin) ｜ **明末漢語拼音入力方式 mingmohanyu-shurufa**

# 明末漢語拼音入力方式 · mingmohanyu-shurufa

> **西儒耳目資音系拼音入力方式**。Rime 入力方式プラットフォーム向けに整理した方案で、明末の金尼閣『西儒耳目資』に記された官話音系に基づきます。変体字母は本体字母で入力でき（û→u、î→i、é→e）、普通話拼音の逆引きを内蔵し（x で始める）、未確定文字列（preedit）には既定候補の正しい拼音表記を表示します（例：`chun` と入力し既定候補が「唇」なら preedit は `chûn`）。

---

## 目次

1. [「西儒耳目資音系」とは](#s1)
2. [拼音方案の概要](#s2)
3. [インストールと有効化](#s3)
4. [入力方法](#s4)
5. [未確定文字列（preedit）](#s5)
6. [簡体字・繁体字の出力](#s6)
7. [普通話拼音の逆引き](#s7)
8. [ファイル一覧](#s8)
9. [字音データと再生成](#s9)
10. [謝辞](#s10)

---

<a id="s1"></a>

## 1. 「西儒耳目資音系」とは

『西儒耳目資』は、明末に来華したイエズス会宣教師ニコラ・トリゴー（Nicolas Trigault、金尼閣）が編纂し、天啓六年（1626）に杭州で刊行された、漢字音をローマ字で表記する音韻資料です。当時の官話の声母・韻母・声調をローマ字で記し、反切・小韻・用字を併記しています。明代官話・近代漢語音韻研究の重要な文献です。ここでいう「西儒耳目資音系」とは、この書に記録された明末官話の音系を指します。

本方案は声母 21（ゼロ声母を含む）、韻母 62（舒声 45・入声 17）、声調五類を列挙します。原書の注音は声母字母と小韻（声調記号付き）からなり、IPA は UntPhesoca「AWs-343『西儒耳目資』音系」による転写、拼音は音節末の数字 1–5 で声調を示し、入声は韻尾 q を伴います。例：西 sī [si⁴⁴] si1、江 kiām [kjaŋ⁴⁴] giang1、國 kuĕ [kwɛʔ²³] guéq5、八 pă [paʔ²³] baq5。

原表は『西儒耳目資·列音韻譜』で、10,453 字・14,472 条です。入力辞書の生成時には Rime 八股文（essay.txt）の字集に合わせて可能な限り正規の繁体字へ統一し、原表の 10,453 字はすべて収録して除外は行いません。うち 486 字を対応する規範繁体字へ変換し、標準字の対応がない異体字・生僻字 9,967 字は原字のまま収録しました。最終的な辞書は 10,173 字・14,282 条です（変換後に同一字・同一コードは統合）。原字と規範字の対応は tools/char_normalization.tsv にあります。さらに粤拼対照による AI 推定 17,208 字・20,036 条の読音を追加し（AI 推定と標示）、辞書全体で 27,175 字・34,318 条となります。
---

<a id="s2"></a>

## 2. 拼音方案の概要

本系列の「西儒耳目資拼音方案」に従います。声母 21（ゼロ声母を含む）、韻母 62（舒声 45・入声 17）、声調は音節末の数字 1–5 で表します。詳細は[拼音方案リポジトリ](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi)を参照してください。

![西儒耳目資拼音方案の概要](images/scheme-overview.ja.png)

![表記規則](images/scheme-rules.ja.png)

### 2.1 声母（21）

| 西儒原表記 | Unt 転写（IPA） | 拼音 | 例 |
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

注：`c̹`・`c̹͑`・`ch`・`c͑h`・`g`・`v`・`x`・`h`・`j` の IPA はそれぞれ [ts]・[tsʰ]・[tʂ]・[tʂʰ]・[ŋ]・[ʋ]・[ʂ]・[x]・[ɻ]。

### 2.2 韻母（62）

**舒声（45）**

| 原表記（声調記号を除く） | Unt 転写（IPA） | 拼音 | 例 |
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

**入声（17）**

| 原表記（声調記号を除く） | Unt 転写（IPA） | 拼音 | 例 |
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

### 2.3 声調

| 声調 | 原書の調号 | 調値 | 声調番号 | 例 |
|---|---|---|---|---|
| 陰平（清平） | ¯（ā） | 44 | 1 | 西 si1 |
| 陽平（濁平） | ˆ（â） | 21 | 2 | 秦 cin2 |
| 上声 | ˋ（à） | 53 | 3 | 古 gu3 |
| 去声 | ´（á） | 35 | 4 | 大 da4 |
| 入声 | ˘（ă） | 23 | 5 | 八 baq5 |

声調数字は音節末に付けます。入声はさらに韻尾 `q` を伴います（八 `baq5`・國 `guéq5`・月 `yuéq5`・出 `chûq5`）。

### 2.4 表記の要点

- 舌尖母音：`î` [ɨ]（ch・c͑h・x・j の後の i：知 `zhî`・時 `shî`）、`în` [ɨn]（人 `rîn`）、`îng` [ɨŋ]（成 `chîng`）；`y` [ɯ]（自 `zy`・次 `cy`・事 `sy`）；`û` [ʉ]（ch・c͑h・x・j の後：書 `shû`・主 `zhû`・如 `rû`）、`ûn` [ʊn]（唇 `chûn`）、`ûq` [ɵʔ]（出 `chûq`）。
- `é` [ɛ] と `e` [ə] を区別：者 `zhé`・白 `béq`・川 `chuén` は `é`、恩 `ngen`・更 `geng`・喉 `heu` は `e`。
- 韻母 `ao` は `au`、`iao` は `iau`、`yao` は `yau`：刀 `dau`・蕭 `siau`・腰 `yau`。
- 合口韻：`ui` [uj]（水 `shui`・眉 `mui`）、`uei` [uj~wəj]（歸 `guei`・回 `huei`・危 `nguei`）；`un` [un]（存 `cun`）、`uen` [un~wən]（奔 `buen`・文 `vuen`・昆 `kuen`）。原書の `oei` は拼音列で `uei` と書く。
- ゼロ声母の斉歯韻は `y`、合口韻は `w` で始めます（ie→yé、ien→yén、uan→wan、uo→wo）。`yi`・`wu` は保持し、例外は `yiuq`（玉・欲、`yuq` と並存）。`yun`・`yué` などは `iun`・`iué` と書きません。`ium` のゼロ声母形は `yung` と書きます：ここでは [juŋ] の `u` が `y`（`yu`）と混同されない（`yiuq`／`yuq` と同様）ため、理論上は `yiung` となりますが、`yiung`／`yung` は対立しないので `yung` と簡略化します。

---

<a id="s3"></a>

## 3. インストールと有効化

小狼毫（Weasel）・鼠鬚管（Squirrel）・同文（Trime）・fcitx-rime などの Rime 系フロントエンドで使えます。

1. 次のファイルを Rime ユーザーディレクトリ（Windows 小狼毫なら `%APPDATA%\Rime`、macOS 鼠鬚管なら `~/Library/Rime`）へコピーします：
   - `xiruermuzi.schema.yaml`
   - `xiruermuzi.dict.yaml`
   - `xiruermuzi.word.dict.yaml`
   - `sougouciku.xiru.dict.yaml`・`luna_pinyin.sogou.xiru.dict.yaml`（既定で有効になる 2 つの搜狗拡張辞書。事前に符号化済み。元の `sougouciku.dict.yaml`・`luna_pinyin.sogou.dict.yaml` は変換元であり実行時は不要）
   - `lua/xiru.lua`・`lua/xiru_fancha.lua`（`lua` サブディレクトリごと）
2. `luna_pinyin`（朙月拼音）などの外部方案は不要です。普通話逆引きデータは `lua/xiru_fancha.lua` に内蔵されています。
3. Rime を再配置します（小狼毫：トレイアイコン右クリック →「重新部署」、同文 Trime：部署／再部署）。
4. `F4` または方案メニューから「**明末漢語**」を選びます。

### Rime 展開に必要なファイルとフォルダ（Rime を自分で設定する人向け）

Weasel・Squirrel・Trime・fcitx-rime のいずれでも、本方案を展開するには次のファイルを Rime のユーザーフォルダ（Weasel は `%APPDATA%\Rime`、Squirrel は `~/Library/Rime`、Trime は `/storage/emulated/0/rime`）へ示す構造のとおりに置く**だけ**です：

```text
<Rime ユーザーフォルダ>/
├── xiruermuzi.schema.yaml      # 方案
├── xiruermuzi.dict.yaml        # 主辞書
├── xiruermuzi.word.dict.yaml   # 単字字音表（AI 推定字音を含む）
├── default.custom.yaml         # 任意：既存の schema_list 先頭に - {schema: xiruermuzi} を追加でも可
├── lua/                        # このサブフォルダは必須
│   ├── xiru.lua                # 予編集・声調/簡拼/ng 表示・短語翻訳・逆引き
│   ├── xiru_fancha.lua         # 普通話逆引き内蔵データ
│   └── xiru_phrases.lua        # 拡張語彙データ（全読音組合を即時照合・詞頻順）
└── opencc/                     # 必須：SiqYin/wugniu_suwu からそのまま移した字形標準
    ├── s2wy.json / t2wy.json / SWCharacters.txt / SWPhrases.txt   # 吳語漢字標準
    ├── s2sy.json / t2sy.json / SYCharacters.txt                   # 雪螢漢字標準
    └── TSCharacters.txt/.ocd/.ocd2 / TSPhrases.txt/.ocd/.ocd2
```

**Rime ユーザーフォルダに置かないもの**（開発・生成・説明用）：`tools/`（`.cache/`、`source.tsv`、`ai_derived.tsv`、`char_readings.tsv`、`*build*.py` など）、`images/`、`README*.md`、`.git/`、元の `sougouciku.dict.yaml`・`luna_pinyin.sogou.dict.yaml`（`xiru_phrases.lua` の生成専用）、廃止した `*.xiru.dict.yaml`。

### Android（同文 Trime）で必要なファイルとフォルダ

- **置き場所**：`/storage/emulated/0/rime/`（Trime のユーザーフォルダ。`rime/build/` ではない。余分な階層も作らない）。
- **ファイル**（`/storage/emulated/0/rime/` 直下）：`xiruermuzi.schema.yaml`、`xiruermuzi.dict.yaml`、`xiruermuzi.word.dict.yaml`、`default.custom.yaml`（既存の `schema_list:` 先頭に `- {schema: xiruermuzi}` を追加でも可）。
- **サブフォルダ**（階層維持）：`/storage/emulated/0/rime/lua/`（`xiru.lua`・`xiru_fancha.lua`・`xiru_phrases.lua`）と `/storage/emulated/0/rime/opencc/`（`opencc/` フォルダを丸ごとコピー）。
- **コピー不要**：`sougouciku.dict.yaml`・`luna_pinyin.sogou.dict.yaml`（変換元）、旧 `sougouciku.xiru.dict.yaml`・`luna_pinyin.sogou.xiru.dict.yaml`（廃止。端末に残っていれば削除）、`tools/`、`images/`、`README*`、`.git/`。
- 展開前に `/storage/emulated/0/rime/build/` 内の古い `xiruermuzi.*`（または `build/` 全体）を削除してください。
- ログに `Failed to deploy theme config file '思无邪45键.trime.yaml'` と出る場合、Trime の選択中テーマファイルが欠けています。Trime 設定でインストール済みテーマを選び直してください（本方案とは無関係ですがキーボード表示やアプリ異常の原因になります）。


> librime-lua 対応が必要です（主要な Rime フロントエンドには組み込まれています）。

---

<a id="s4"></a>

## 4. 入力方法

### 4.1 入力規則

- **アルファベットのみ入力し、声調数字は入力しない**：声調数字 1–5 は注音と選択キー用で、入力コードには含めません。同音同韻で声調違いの字はまとめて候補に出ます。
- **本方案の表記で入力**：西 `si`・秦 `cin`・古 `gu`・江 `giang`・君 `gyun`・群 `kyun`・書 `shu`・人 `rin`・自 `zy`。
- **変体字母は本体字母で入力**（û→u、î→i、é→e）：
  - 唇・春・純 → `chun`・`shun`
  - 磚・轉 → `zhuen`（zhuén）
  - 群 → `kyun`、君 → `gyun`
  - 知・時・日 → `zhi`・`shi`・`ri`（zhî・shî・rîn）
  - 書・主・如 → `shu`・`zhu`・`ru`（shû・zhû・rû）
  - 出 → `chuq`（chûq）
  - 月 → `yueq`、國 → `gueq`、血 → `hyueq`
  - 白・百 → `beq`、客 → `keq`、熱 → `req`
- **入声韻尾 `q` は入力する**：八 `baq`・國 `gueq`・月 `yueq`・出 `chuq`・玉 `yiuq`。
- **表記が異なっても同じコードになる場合がある**：`chu` は「除」(`chû`)・「鋤」(`chu`) などに対応し、候補に並びます。preedit は選択候補に応じて正しい表記を表示します。

### 4.2 例

| 入力したい字 | キー | 備考（preedit の例） |
|---|---|---|
| 西 | `si` | si（西） |
| 秦 | `cin` | cin（秦） |
| 江 | `giang` | giang（江） |
| 國 | `gueq` | guéq（國） |
| 月 | `yueq` | yuéq（月） |
| 唇 | `chun` | chûn（唇） |
| 磚 | `zhuen` | zhuén（磚） |
| 群 | `kyun` | kyun（群） |
| 書 | `shu` | shû（書） |
| 人 | `rin` | rîn（人） |
| 恤 | `syuq` | syuq（恤） |
| 玉 | `yiuq` | yiuq（玉） |

---

<a id="s5"></a>

## 5. 未確定文字列（preedit）

文字列を入力している間、preedit はキーの生の表示ではなく、**既定候補の正しい西儒表記**を表示します。û・î・é などの変体字母は残し、声調数字は表示しません。

- `chun` と入力し、既定候補が「唇」（`chûn2`）なら **`chûn`**。
- `chu` と入力し、既定候補が「除」（`chû2`）なら **`chû`**、「鋤」（`chu2`）なら **`chu`**。
- `zhuen` と入力し、既定候補が「磚」（`zhuén1`）なら **`zhuén`**。

実装は `lua/xiru.lua`（`lua_filter@*xiru*preedit_filter`）にあります。「漢字＋字母コード → 正しい表記」の対応表で候補の preedit とコメントを書き換え、候補順には影響しません。普通話逆引きは同じファイルの `fancha_translator`（`lua_translator@*xiru*fancha_translator`）が `lua/xiru_fancha.lua` の内蔵データを読んで処理します。

---

<a id="s6"></a>

## 6. 簡体字・繁体字の出力

辞書の字頭は整理した規範的な伝統字形です。**既定では繁体字で出力**し、方案の切替で「简体」にすると Rime の simplifier により簡体字で出力します。原表の異体字（羣・畱・甎・脣・䘏・賉・擡 など）は日常利用のため現代の通行字形（群・留・磚・唇・恤・抬）に統一しました。原表の異体字形と全読音は[字音検索サイト](https://github.com/SiqYin/xiruermuzi-ziyin)で確認できます。

**拡張辞書**：`sougouciku` と大型の `luna_pinyin.sogou` は既定でどちらも有効で、`xiruermuzi.dict.yaml` が事前符号化済みの `sougouciku.xiru.dict.yaml`・`luna_pinyin.sogou.xiru.dict.yaml` を読み込みます。元の辞書は音節コードを持たない純粋な語彙表で、Rime が字表から自動符号化します。本方案の字表は『西儒耳目資』の原字 10,453 字（規範字頭 10,173 字）のみで、現代の常用字（鐵・型・苯・嗎・啊 など）を多く欠くため、元の辞書をそのまま読み込むと符号化できない語条ごとに Encode failure が発生し、配置が極端に遅くなる／止まることがあります。`tools/build_ext.py` が簡体字・異体字を字表の字頭へ変換し、西儒音節コードを明示的に書き出し、本方案で入力可能な語条だけを収録します（元の `sougouciku.dict.yaml`・`luna_pinyin.sogou.dict.yaml` はそのまま保持）。辞書を更新する際は同スクリプトを再実行してください。大型辞書の 85 万条をすべて事前符号化すると 39 MB、コンパイル後の table は 38.5 MB になり、携帯端末では展開が長時間止まりメモリ不足で落ちます。そのため `tools/build_ext.py` は大型辞書を、全 1・2 字語および Rime essay 常用語表に含まれる語句・成語（133,314 条、約 4 MB）に絞り込み、小型 `sougouciku` は全量（35,759 条）を保持します。字音表と合わせ約 20.3 万条で、ローカル展開は約 1.5 秒、table は約 6.25 MB となり、両辞書とも有効のまま使えます。

---

<a id="s7"></a>

## 7. 普通話拼音の逆引き

西儒拼音方案には `x` 声母がないため、`x` キーを普通話拼音の逆引き接頭辞に使います。

- バッククォート `` ` `` の後に普通話拼音を入力（`` `guo ``・`` `chun ``・`` `qiu `` など、粤拼入力法と同じ記号）。候補のコメントに対応する西儒耳目資の読音が声調付きで表示されます（丘 → `kieu1`）。
- 逆引きデータは `lua/xiru_fancha.lua` に内蔵され、`lua/xiru.lua` の `fancha_translator` が直接候補を生成します。**外部の `luna_pinyin` などの方案には依存しません**。選択と出力は通常どおりです。
- 例：`` `guo `` → 國・過・郭 など、`` `qiu `` → 丘（コメント kieu1）・求 など。

> 普通話拼音では ü を `v` で入力します（`` `nv `` 女、`` `lv `` 旅 など）。Rime の慣例どおりです。

---

<a id="s8"></a>

## 8. ファイル一覧

```text
mingmohanyu-shurufa/
├── xiruermuzi.schema.yaml        Rime 方案（` 接頭辞の普通話逆引き・声調キーと簡拼・lua preedit と短語翻訳）
├── xiruermuzi.dict.yaml          主词典（仅引入字音表；扩展词库改由 lua/xiru_phrases.lua 即时比对）
├── xiruermuzi.word.dict.yaml     単字字音表（原表 10,173 字・14,282 条＋AI 推定 17,208 字・20,036 条＝27,175 字・34,318 条）
├── sougouciku.dict.yaml          元の搜狗辞書（変換元、直接読み込まない）
├── luna_pinyin.sogou.dict.yaml   元の大型搜狗辞書（約 16 MB、変換元、直接読み込まない）
├── images/                       4言語の例図（概要、表記規則）
├── lua/
│   ├── xiru.lua                  preedit フィルタ + 普通話逆引き（fancha_translator）
│   └── xiru_fancha.lua           普通話逆引きの内蔵データ（普通話音節 → 漢字／西儒読音）
├── tools/
│   ├── char_readings.tsv         字音全表（字、基础码、声调、预编辑码；build_ext.py 输入）
│   ├── source.tsv                原表＋Unt 転写（1,522 行）
│   ├── build_dict.py             辞書・lua/xiru.lua・readings.tsv を生成（Rime 八股文標準の繁体字に統一）
│   ├── build_reverse.py          lua/xiru_fancha.lua（普通話逆引き内蔵データ）を生成
│   ├── build_ext.py              生成 lua/xiru_phrases.lua（扩展到词库与各字读音、词频分数）
│   ├── readings.tsv              字頭ごとの西儒読音表（build_reverse.py の入力）
│   ├── char_normalization.tsv    原表の字 → 規範繁体字（保持／変換）
│   └── xiru_filter_template.lua  Lua テンプレート（preedit フィルタ + 逆引き）
├── README.md                     简体中文（既定）
├── README.zh-Hant.md             繁體中文
├── README.en.md                  English
└── README.ja.md                  日本語
```

---

<a id="s9"></a>

## 9. 字音データと再生成

- 字音は osfans/MCPDict 所収の『西儒耳目資·列音韻譜』、音標は UntPhesoca（phesoca）「AWs-343『西儒耳目資』音系」、拼音は本系列の「西儒耳目資拼音方案」によります。
- 字頭は Rime 八股文（`essay.txt`）の字集を基準とし、OpenCC・Unihan の異体資料と手動補完で可能な限り規範的な繁体字に統一しています。標準字の対応がない字は原字のまま保持し、除外は行いません（`tools/char_normalization.tsv`）。候補の重みは簡体字の GB2312 常用度に基づいて並べています。
- 再生成：

```bash
python tools/build_dict.py
```

初回実行時は OpenCC 辞書・Unihan の異体資料・Rime 八股文 `essay.txt` を `tools/.cache/` にダウンロードします（ネットワークが必要）。

---

<a id="s10"></a>

## 10. 謝辞

- 字音データ：osfans/MCPDict『西儒耳目資·列音韻譜』（<https://github.com/osfans/MCPDict>）。
- 音標転写：UntPhesoca（phesoca）「AWs-343『西儒耳目資』音系」（<https://phesoca.com/aws/343/>）。
- 関連プロジェクト：本系列の [siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi)・[xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin)。Rime 方案の構成と逆引きの着想は [xinganhua-fuvufa](https://github.com/SiqYin/xinganhua-fuvufa)・[wugniu_suwu](https://github.com/SiqYin/wugniu_suwu) を参考にしました。Rime 入力方式プラットフォームに感謝します。

---

## 十一、AI 推定読音（原表未収録の字）

- 粤拼字庫（rime-cantonese）で粤語拼音を持つ 27,006 字のうち、17,208 字が原表（10,453 字）に未収録です。
- `tools/ai_derived.tsv` がこれらに 20,229 条の理論読音（重複除去後 20,036 条）を与え、`xiruermuzi.word.dict.yaml` に低い重みで追記し（「AI 推導字音」コメントで区別）、`lua/xiru.lua` と普通話逆引きデータにも反映しています。原表 `tools/source.tsv` は変更していません。
- 導出順序：韻書の小韻を原表字音に対応 → 異体字対応 → 粤語同音字（同一粤拼・官話音一致・韻書と整合）→ 粤拼音節対応。検索サイトでは金色の枠線と「AI推定」タグで表示します。


---

## 13. 新しい入力規則（声調・簡拼・多音字語・並び順）

- **表示名**：方案メニューでは「明末漢語」と表示されます。
- **声調キー（省略可）**：音節の後に `j`（一声）・`jj`（二声）・`x`（三声）・`xx`（四声）・`q`（入声）を付けられます（`baj`・`bax`・`baxx`・`baq`）。これらは候補を絞るためだけのもので、ピンイン表示には決して出ず、常に省略可能です。
- **入声 q の省略可**：`ba` でも「八」が候補に出ます。予編集コードは元の全拼 `baq` のまま（q を保持し、声調数字は表示しない）。
- **簡拼互換**：`ui` で `uei`、`un` で `uen` を代用できます（`gui` で 歸・傀、予編集コードは `guei`；`chun` は `chuen` の 川・穿 にも対応し、予編集コードは `chuén`）。
- **候補コメントに声調**：候補横のピンイン注記は既定で声調数字付き（丘 `kieu1`、唇 `chûn2`、八 `baq5`）。予編集コードは声調数字なしの元の全拼です。
- **多音字語は全組み合わせで検索可能**：各字の全読音を組み合わせるため、明（meng/ming）＋末（miq/moq）は `ming'mo`・`ming'moq`・`meng'mo`・`meng'miq` の 4 通りすべてで「明末」が出ます。`lua/xiru_phrases.lua` と `phrase_translator` が即時照合するため、Rime 辞書へ展開せず、`table.bin` は約 0.35 MB のままで携帯展开も高速・安定です。
- **候補語の並びは詞頻のみ**（Rime essay.txt の常用詞頻、未収録は各字の常用度合計）。声調や読音順は一切考慮しません。
- 疑母 ng の省略可：`ng` 声母の音節は `ng` を省いて入力できます（`ngai`→`ai` 哀、`ngan`→`an` 岸、`ngo`→`o` 我）。予編集コードと候補コメントは元の `ngai`・`ngan`・`ngo` を保持します。
- **字形標準**：辞書の見出し字はすべて **Rime 公式繁体標準**（OpenCC Standard Traditional、すなわち香港・台湾・日本の変体表の左側にある統一標準：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教）に正規化され、既定ではこの標準で出力します。取り込んだ `opencc/` により 吳語漢字・香港漢字・臺灣漢字・日本漢字・汉字・雪螢漢字 へ切替可能（いずれもこの統一標準から変換）。
