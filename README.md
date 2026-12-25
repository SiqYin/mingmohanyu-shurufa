**简体中文** ｜ [繁體中文](README.zh-Hant.md) ｜ [English](README.en.md) ｜ [日本語](README.ja.md)

> **西儒耳目资系列**：[拼音方案 siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi) ｜ [字音查询 xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin) ｜ **明末汉语拼音输入法 mingmohanyu-shurufa**

# 明末汉语拼音输入法 · mingmohanyu-shurufa

> **西儒耳目资音系拼音输入法**。为 Rime 输入法平台而整理，拼写以明末金尼阁《西儒耳目资》所记官话音系为据；支持变体字母按本体字母输入（û→u、î→i、é→e），内嵌普通话拼音反查（` 起头）、声调辅助输入与 ui/un 简拼，预编辑码显示默认候选的正确拼音写法（如敲 `chun`，首选「唇」，预编辑码显示 `chûn`）。

---

## 目录

1. [什么是「西儒耳目资音系」](#s1)
2. [拼音方案速览](#s2)
3. [安装与启用](#s3)
4. [怎么用这套输入法打字](#s4)
5. [预编辑码（preedit）](#s5)
6. [简体与繁体输出](#s6)
7. [普通话拼音反查](#s7)
8. [文件清单](#s8)
9. [字音来源与重新生成](#s9)
10. [致谢](#s10)
11. [AI 推導字音（原表未收之字）](#s11)
12. [新版输入规则（声调、简拼、多音词与排序）](#s12)

---

<a id="s1"></a>

## 一、什么是「西儒耳目资音系」

《西儒耳目资》是明末来华耶稣会传教士金尼阁（Nicolas Trigault）编撰的一部用罗马字母标注汉字读音的音韵著作，明天启六年（1626）刊行于杭州。全书以罗马字母拼写当时官话的声母、韵母与声调，并附反切、小韵与用字，是研究明代官话、近代汉语语音的重要文献。所谓「西儒耳目资音系」，就是这部书所记录的明末官话音系。

本方案列 21 个声母（含零声母）、62 个韵母（舒声 45、入声 17）与五类声调。原书注音由声母字母与小韵（带调号）组成；IPA 依 UntPhesoca〈AWs-343《西儒耳目资》音系〉转写；拼音在音节末尾以数字 1–5 标调，入声另带韵尾 q。例：西 sī [si⁴⁴] si1；江 kiām [kjaŋ⁴⁴] giang1；国 kuĕ [kwɛʔ²³] guéq5；八 pă [paʔ²³] baq5。

原始字音表取自《西儒耳目资·列音韵谱》，共 10,453 个单字、14,472 条读音。生成输入法词库时，全部字头规范到 Rime 官方繁体标准（OpenCC Standard Traditional，即港台日变体表左侧的统一标准：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教 等）：原表 10,453 字全部收录，不作剔除；其中保留原字 10,223 字、转换标准字 230 字（转换后同字同码合并；凡规范字本身已在原表中者，原表异体字保留原字与原读音，不并入规范字）。主词表共 10,453 字、14,466 条读音；另加入粤拼对照 AI 推导字音（原表未收）17,220 字、25,731 条，词库合计 27,673 字、40,197 条。原字与规范字对应见 tools/char_normalization.tsv。
---

<a id="s2"></a>

## 二、拼音方案速览

本方案即本系列的「西儒耳目资拼音方案」：声母 21 个（含零声母），韵母 62 个（舒声 45、入声 17），声调以数字 1–5 标于音节末尾。完整说明见[拼音方案仓库](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi)。

![西儒耳目资拼音方案总览](images/scheme-overview.zh-Hans.png)

![拼写规则例解](images/scheme-rules.zh-Hans.png)

### 2.1 声母（21）

| 西儒原拼 | Unt 转写（IPA） | 拼音 | 例 |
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
| `Ø` | ∅ | 零声母 y-/w-/∅ | 依 yi、延 yén、欲/玉 yiuq、月 yuéq、圓 yuén、雲 yun、二 yl、為 wei、斡 woq、勇 yung |

说明：`c̹`、`c̹͑`、`ch`、`c͑h`、`g`、`v`、`x`、`h`、`j` 的 IPA 分别为 [ts]、[tsʰ]、[tʂ]、[tʂʰ]、[ŋ]、[ʋ]、[ʂ]、[x]、[ɻ]。

### 2.2 韵母（62）

**舒声（45）**

| 西表拼写（小韵去调号） | Unt 转写（IPA） | 拼音 | 例 |
|---|---|---|---|
| `a` | a | a | 大 da |
| `ai` | aj | ai | 再 zai、開 kai、抬 tai |
| `an` | an | an | 三 san、山 shan、蘭 lan、難 nan |
| `ao` | aw | au | 報 bau、刀 dau、考 kau、掃 sau、少 shau |
| `am` | aŋ | ang | 當 dang、常 chang、方 fang、望 vang、堂 tang |
| `i` | i | i（零声母 yi） | 西 si、幾 gi、旗 ki、微 vi；依 yi；非/肥/費 fi |
| `in` | in | in（零声母 yin） | 秦 cin、心 sin、今 gin、盡 zin、鱗 lin；吟 yin |
| `im` | iŋ | ing（零声母 ying） | 情 cing、清 cing、名/明 ming、平 ping、旌 zing；盈 ying |
| `ia` | ja | ia（零声母 ya） | 下 hia、架 gia |
| `iai` | jaj | iai（零声母 yai） | 皆 giai |
| `iao` | jaw | iau（零声母 yau） | 蕭 siau、漂 piau、孝 hiau、廟/渺 miau、眺 tiau；腰/遙 yau；聊 liau |
| `iam` | jaŋ | iang（零声母 yang） | 江 giang、相 siang；仰 yang；良 liang |
| `ieu` | jəw | ieu（零声母 yeu） | 流/留 lieu、求 kieu、救 gieu、休/朽 hieu、囚 cieu、岫 sieu；悠 yeu |
| `ie` | jɛ | ié（零声母 yé） | 夜 yé、野 yé；些 sié |
| `ien` | jɛn | ién（零声母 yén） | 堅/見 gién、天 tién、年 nién、千 cién、連 lién、面 mién、賢 hién；延/言/顏/眼 yén |
| `ium` | juŋ | iung（零声母 yung） | 窮/傾 kiung；勇/擁 yung |
| `u` | u | u（零声母 wu） | 古 gu、扶 fu、無 vu、土 tu、路 lu；烏 wu |
| `ui`／`uei`／`oei` | uj~wəj | ui／uei（零声母 wei） | 水 shui、眉 mui；歸 guei、回 huei、危 nguei；為 wei |
| `un`／`uen`／`en`／`oen` | un~wən | un／uen（零声母 wen） | 存 cun、敦 dun；奔 buen、文/問 vuen、昆/困 kuen、分 fuen、門 muen；溫 wen |
| `um` | uŋ | ung | 東 dung、通 tung、中 zhung、風 fung、夢 mung、龍/隴 lung |
| `uai`／`oai` | waj | uai（零声母 wai） | 懷 huai；乖 guai、快 kuai、外 wai |
| `uam`／`oam` | waŋ | uang（零声母 wang） | 光 guang；汪/王 wang |
| `ua`／`oa` | wa | ua（零声母 wa） | 花/華/化 hua、耍 shua、蛙 wa、瓜 gua、誇 kua、瓦 wa、寡 gua、卦/掛 gua、髽/撾 zhua |
| `uan`／`oan` | wan | uan（零声母 wan） | 還/環/緩/患 huan、關/慣 guan、頑/彎/灣/碗/腕 wan |
| `uem` | wəŋ | ueng（零声母 weng） | 肱 gueng、鞃 kueng、礦 gueng |
| `uo` | wɔ | uo（零声母 wo） | 火 huo、過 guo；渦 wo |
| `uon` | wɔn | uon（零声母 won） | 官/觀 guon、亂 luon、湍 tuon；剜 won |
| `uen`／`oan` | wɛn | uén（零声母 wén） | 川 chuén、磚/轉 zhuén；栓 shuén |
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

| 西表拼写（小韵去调号） | Unt 转写（IPA） | 拼音 | 例 |
|---|---|---|---|
| `a` | aʔ | aq | 八 baq、伐 faq、鍤 chaq |
| `e` | ɛʔ | éq | 白/百 béq、客 kéq、熱 réq、涉 shéq |
| `ia` | jaʔ | iaq（零声母 yaq） | 軋 yaq；甲 giaq |
| `ie` | jɛʔ | iéq（零声母 yéq） | 節/接 ziéq、切 ciéq、別 biéq、鐵 tiéq、列 liéq、滅 miéq；葉/咽/噎 yéq |
| `io` | jɔʔ | ioq（零声母 yoq） | 嶽 yoq；虐 nioq、削 sioq |
| `iȯ` | jʊʔ | iuq（零声母 yiuq，唯一例外） | 欲/玉 yiuq；曲 kiuq |
| `ue`／`uȯ`／`oe` | wɛʔ | uéq（零声母 wéq） | 國 guéq；說/拙 shuéq；惑/獲 huéq |
| `uo` | wɔʔ | uoq（零声母 woq） | 斡 woq；活 huoq、郭 guoq |
| `o` | ɔʔ | oq | 作 zoq、落 loq、索 soq、鶴/闔 hoq、濯 zhoq |
| `ė` | əʔ | eq | 日/入 req、十 sheq |
| `iue` | ɥɛʔ | yuéq | 月 yuéq、決 gyuéq、血 hyuéq |
| `iė` | ɪʔ | iq（零声母 yiq） | 急 giq、立 liq、跡 ziq；一 yiq；「的」本音 diq |
| `iụ` | ʏʔ | yuq | 恤 syuq |
| `ụ` | ɵʔ | ûq | 出 chûq；「入」又音 rûq |
| `ȯ`／`uȯ`／`u` | ʊʔ | uq（零声母 wuq） | 不 fuq、肅 suq、六 luq、木/穆 muq、竹/築 zhuq、骨 guq、肉 ruq、矗 chuq；屋/沃 wuq |
| `oe`／`u̇`／`u` | ʊʔ~wəʔ | uq／ueq | 卒 zuq、促 cuq；佛 fueq、物 vueq；率/帥/蟀 sueq |
| `ua`／`oa` | waʔ | uaq（零声母 waq） | 刷 shuaq、滑 huaq、刮 guaq |

### 2.3 声调

| 调类 | 原书调号 | 调值 | 标调数字 | 例 |
|---|---|---|---|---|
| 阴平（清平） | ¯（ā） | 44 | 1 | 西 si1 |
| 阳平（浊平） | ˆ（â） | 21 | 2 | 秦 cin2 |
| 上声 | ˋ（à） | 53 | 3 | 古 gu3 |
| 去声 | ´（á） | 35 | 4 | 大 da4 |
| 入声 | ˘（ă） | 23 | 5 | 八 baq5 |

声调数字标在音节末尾；入声另带韵尾 `q`，如 八 `baq5`、国 `guéq5`、月 `yuéq5`、出 `chûq5`。

### 2.4 拼写要点

- 舌尖元音：`î` [ɨ]（ch、c͑h、x、j 后之 i，如 知 `zhî`、时 `shî`）、`în` [ɨn]（人 `rîn`）、`îng` [ɨŋ]（成 `chîng`）；`y` [ɯ]（如 自 `zy`、次 `cy`、事 `sy`）；`û` [ʉ]（ch、c͑h、x、j 后，如 书 `shû`、主 `zhû`、如 `rû`）、`ûn` [ʊn]（唇 `chûn`）、`ûq` [ɵʔ]（出 `chûq`）。
- `é` [ɛ] 与 `e` [ə] 分立：者 `zhé`、白 `béq`、川 `chuén` 用 `é`；恩 `ngen`、更 `geng`、喉 `heu` 用 `e`。
- 韵母 `ao` 作 `au`，`iao` 作 `iau`、`yao` 作 `yau`：刀 `dau`、萧 `siau`、腰 `yau`。
- 合口韵：`ui` [uj]（水 `shui`、眉 `mui`）、`uei` [uj~wəj]（归 `guei`、回 `huei`、危 `nguei`）；`un` [un]（存 `cun`）、`uen` [un~wən]（奔 `buen`、文 `vuen`、昆 `kuen`）。原书 `oei` 拼写在拼音列作 `uei`。
- 零声母齐齿韵以 `y` 起首、合口韵以 `w` 起首（`ie`→`yé`、`ien`→`yén`、`uan`→`wan`、`uo`→`wo`）；保留 `yi`、`wu`；例外是 `yiuq`（玉、欲），与 `yuq` 并存；`yun`、`yué` 等不写作 `iun`、`iué`。`ium` 的零声母形式作 `yung`：此处 [juŋ] 的 `u` 不与 `y`（`yu`）相混（与 `yiuq`／`yuq` 同理），理论上应作 `yiung`，但由于不构成 `yiung`／`yung` 对立，故简写为 `yung`。

---

<a id="s3"></a>

## 三、安装与启用

本方案为 Rime 输入法方案，适用于小狼毫（Weasel）、鼠须管（Squirrel）、同文（Trime）、fcitx-rime 等 Rime 系列前端。

1. 将本仓库以下文件复制到 Rime 用户资料夹（如 Windows 小狼毫的 `%APPDATA%\Rime`、macOS 鼠须管的 `~/Library/Rime`）：
   - `xiruermuzi.schema.yaml`
   - `xiruermuzi.dict.yaml`
   - `xiruermuzi.word.dict.yaml`
   - `lua/xiru.lua`、`lua/xiru_fancha.lua`、`lua/xiru_phrases.lua`（需保留 `lua` 子目录）
   - `opencc/`（整个子目录原样复制；用于切换吳語漢字、香港、臺灣、日本、雪螢漢字与简体等字形标准）
2. 不需另装 `luna_pinyin`（朙月拼音）或其他外部方案：普通话反查资料已内嵌于 `lua/xiru_fancha.lua`。
3. 重新部署（小狼毫：右键托盘图标 →「重新部署」；同文 Trime：部署/重新部署）。
4. 切换方案：按 `F4`，或在方案选单中选择「**明末漢語**」。

### Rime 部署所需文件与目录（自行配置 Rime 的使用者）

不论使用小狼毫（Weasel）、鼠须管（Squirrel）、同文（Trime）还是 fcitx-rime，部署本方案时**只需**把下列文件按结构放入 Rime 用户资料夹（如 Weasel `%APPDATA%\Rime`、Squirrel `~/Library/Rime`、Trime `/storage/emulated/0/rime`）：

```text
<Rime 用户资料夹>/
├── xiruermuzi.schema.yaml      # 方案
├── xiruermuzi.dict.yaml        # 主词典
├── xiruermuzi.word.dict.yaml   # 单字字音表（含 AI 推导字音）
├── default.custom.yaml         # 可选：或在自己现有的同名文件 schema_list 顶部加 - {schema: xiruermuzi}
├── lua/                        # 必须保留此子文件夹
│   ├── xiru.lua                # 预编辑、声调/简拼/ng 显示、短语翻译、反查
│   ├── xiru_fancha.lua         # 普通话反查内嵌资料
│   └── xiru_phrases.lua        # 扩展词库资料（所有读音组合即时比对、按词频排序）
└── opencc/                     # 必须保留此子文件夹：字形标准（原封不动搬自 SiqYin/wugniu_suwu）
    ├── s2wy.json / t2wy.json / SWCharacters.txt / SWPhrases.txt   # 吳語漢字标准
    ├── s2sy.json / t2sy.json / SYCharacters.txt                   # 雪螢漢字标准
    └── TSCharacters.txt/.ocd/.ocd2 / TSPhrases.txt/.ocd/.ocd2     # 配套简繁字典
```

**不需要放进 Rime 用户资料夹**（仅开发、生成或说明用途）：`tools/`（含 `.cache/`、`source.tsv`、`ai_derived.tsv`、`char_readings.tsv`、`*build*.py` 等）、`images/`、`README*.md`、`.git/`，以及原始词库 `sougouciku.dict.yaml`、`luna_pinyin.sogou.dict.yaml`（仅供生成 `xiru_phrases.lua`）和已淘汰的 `*.xiru.dict.yaml`。放入无关文件不影响 Rime，但没有必要，也容易混淆。

### 手机端（同文 Trime）所需文件与目录

- **放在哪个目录**：`/storage/emulated/0/rime/`（即 Trime 的「用户资料夹」；不是 `rime/build/`，也不要多套一层子目录）。
- **放哪些文件**（直接放在 `/storage/emulated/0/rime/` 下）：
  - `xiruermuzi.schema.yaml`
  - `xiruermuzi.dict.yaml`
  - `xiruermuzi.word.dict.yaml`
  - `default.custom.yaml`（或在自己现有的 `default.custom.yaml` 的 `schema_list:` 顶部加入 `- {schema: xiruermuzi}`）
- **放哪些子文件夹**（保持层级）：`/storage/emulated/0/rime/lua/`（`xiru.lua`、`xiru_fancha.lua`、`xiru_phrases.lua`）与 `/storage/emulated/0/rime/opencc/`（`opencc/` 整个文件夹原样复制，勿改文件名）。
- **不需要复制**：`sougouciku.dict.yaml`、`luna_pinyin.sogou.dict.yaml`（原始词库，仅转换来源）、旧版 `sougouciku.xiru.dict.yaml`、`luna_pinyin.sogou.xiru.dict.yaml`（已淘汰，如手机上仍有请删除）、`tools/`、`images/`、`README*`、`.git/`。
- 部署前建议删除 `/storage/emulated/0/rime/build/` 中旧的 `xiruermuzi.*`（或整个 `build/`），让 Trime 重新编译。
- 日志若出现 `Failed to deploy theme config file '思无邪45键.trime.yaml'`，是 Trime 当前所选皮肤文件缺失，请在 Trime 设置中重新选择已安装的皮肤（与方案无关，但可能导致键盘显示或应用异常）。


> 本方案需要 librime-lua 支持（主流 Rime 前端已内建）。

---

<a id="s4"></a>

## 四、怎么用这套输入法打字

### 4.1 输入规则

- **只打字母，不打声调数字**：声调数字 1–5 只用于注音与选词键，不参与输入；同音同韵不同调的字会一起列入候选。
- **按本方案拼写输入**：如 西 `si`、秦 `cin`、古 `gu`、江 `giang`、君 `gyun`、群 `kyun`、书 `shu`、人 `rin`、自 `zy`。
- **变体字母按本体字母输入**——û→u、î→i、é→e：
  - 唇、春、纯 → `chun`、`shun`
  - 砖、转 → `zhuen`（zhuén）
  - 群 → `kyun`；君 → `gyun`
  - 知、时、日 → `zhi`、`shi`、`ri`（zhî、shî、rîn）
  - 书、主、如 → `shu`、`zhu`、`ru`（shû、zhû、rû）
  - 出 → `chuq`（chûq）
  - 月 → `yueq`；国 → `gueq`；血 → `hyueq`
  - 白、百 → `beq`；客 → `keq`；热 → `req`
- **入声韵尾 `q` 要输入**：如 八 `baq`、国 `gueq`、月 `yueq`、出 `chuq`、玉 `yiuq`。
- **部分不同拼写会同码**：如 `chu` 同时对应「除」(`chû`)、「锄」(`chu`) 与「出」(`chuq` 不同码)、「处」等；候选一并列出，预编辑码会随首选候选取正确写法。

### 4.2 常用示例

| 想打 | 输入 | 备注（预编辑码示例） |
|---|---|---|
| 西 | `si` | si（西） |
| 秦 | `cin` | cin（秦） |
| 江 | `giang` | giang（江） |
| 国 | `gueq` | guéq（国） |
| 月 | `yueq` | yuéq（月） |
| 唇 | `chun` | chûn（唇） |
| 砖 | `zhuen` | zhuén（砖） |
| 群 | `kyun` | kyun（群） |
| 书 | `shu` | shû（书） |
| 人 | `rin` | rîn（人） |
| 恤 | `syuq` | syuq（恤） |
| 玉 | `yiuq` | yiuq（玉） |

---

<a id="s5"></a>

## 五、预编辑码（preedit）

输入一串字母时，输入法不是简单把按键原样显示，而是把**默认候选的正确西儒拼音写法**显示在预编辑码上：保留 û、î、é 等变体字母，不显示声调数字。

- 输入 `chun`，默认候选为「唇」（读 `chûn2`）→ 预编辑码显示 **`chûn`**。
- 输入 `chu`，默认候选若为「除」（`chû2`）→ 显示 **`chû`**；若为「锄」（`chu2`）→ 显示 **`chu`**。
- 输入 `zhuen`，默认候选「砖」（`zhuén1`）→ 显示 **`zhuén`**。

实现位于 `lua/xiru.lua`（`lua_filter@*xiru*preedit_filter`）：依词库读音生成「字＋字母码 → 正确写法」对照，改写候选的 preedit 与注释；不改变候选排序。普通话反查由同一文件的 `fancha_translator`（`lua_translator@*xiru*fancha_translator`）读取 `lua/xiru_fancha.lua` 的资料。

---

<a id="s6"></a>

## 六、字形标准与多标准切换

词库字头全部规范为 **Rime 官方繁体标准**（OpenCC Standard Traditional，即香港、台湾、日本变体表左侧的统一标准：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教 等），默认直接输出此标准。方案选单另可切换原样搬自 wugniu_suwu 的 OpenCC 标准：吳語漢字、香港漢字、臺灣漢字、日本漢字、汉字、雪螢漢字（均由该统一标准折合）。原始异体字形与全部读音可在[字音查询站](https://github.com/SiqYin/xiruermuzi-ziyin)查阅。

**扩展词库**：`tools/build_ext.py` 将 `sougouciku` 与大型 `luna_pinyin.sogou` 转为 `lua/xiru_phrases.lua` 的分区分段词表（按词频分数排序，逐字全部读音组合即时比对），不再把预编码扩展词典导入 Rime；原始词库 `sougouciku.dict.yaml`、`luna_pinyin.sogou.dict.yaml` 保留不动，仅作转换来源。因此无需复制任何 `.xiru.dict.yaml`，编译后的 `table.bin` 约 0.35 MB，手机部署快速稳定。

---

<a id="s7"></a>

## 七、普通话拼音反查

普通话拼音反查以 ` 起头（与粤拼输入法 rime-cantonese 的普通话反查符号相同）：

- 输入 `` ` `` 加普通话拼音，如 `` `qiu ``、`` `chun ``、`` `guo ``；候选注释显示对应的西儒耳目资读音（带声调，如 丘 → `kieu1`）。
- 反查资料内嵌于 `lua/xiru_fancha.lua`，由 `lua/xiru.lua` 的 `fancha_translator` 直接生成候选，**不依赖外部 `luna_pinyin` 或其他方案**。

> 普通话拼音中 ü 以 `v` 输入（如 `` `nv `` 女、`` `lv `` 旅），依 Rime 惯例。

---

<a id="s8"></a>

## 八、文件清单

```text
mingmohanyu-shurufa/
├── xiruermuzi.schema.yaml        Rime 方案（` 前缀普通话反查、声调与简拼、lua 预编辑及短语翻译）
├── xiruermuzi.dict.yaml          主词典（仅引入字音表；扩展词库改由 lua/xiru_phrases.lua 即时比对）
├── xiruermuzi.word.dict.yaml     单字字音表（原表 10,453 字、14,466 条 + AI 推导 17,220 字、25,731 条，合计 27,673 字、40,197 条）
├── sougouciku.dict.yaml          原始搜狗词库（转换来源，不直接导入）
├── luna_pinyin.sogou.dict.yaml   原始大型搜狗词库（约 16 MB，转换来源，不直接导入）
├── images/                       四语例图（总览、拼写规则）
├── lua/
│   ├── xiru.lua                  Lua 组件（预编辑过滤、声调／简拼显示、扩展词库短语翻译、普通话反查）
│   ├── xiru_fancha.lua           普通话反查内嵌资料（普通话读音 → 汉字／西儒读音带调）
│   └── xiru_phrases.lua          扩展词库资料（各字全部读音 + 词频分数字，供所有读音组合即时比对）
├── opencc/                       OpenCC 字形标准与字典（原样搬自 wugniu_suwu；港臺日標準由 Rime 內建 OpenCC 提供）
├── tools/
│   ├── char_readings.tsv         字音全表（字、基础码、声调、预编辑码；build_ext.py 输入）
│   ├── source.tsv                《西儒耳目资·列音韵谱》＋Unt 转写（1,522 行）
│   ├── build_dict.py             生成词库、lua/xiru.lua 与 readings.tsv（按 Rime 八股文标准繁体归一）
│   ├── build_reverse.py          生成 lua/xiru_fancha.lua（普通话反查内嵌资料）
│   ├── build_ext.py              生成 lua/xiru_phrases.lua（扩展到词库与各字读音、词频分数）
│   ├── readings.tsv              字头西儒读音表（build_reverse.py 输入）
│   ├── char_normalization.tsv    西表原字 → 规范繁体字（保留／转换）
│   └── xiru_filter_template.lua  lua 模板（预编辑过滤 + 反查）
├── README.md                     简体中文（默认）
├── README.zh-Hant.md             繁體中文
├── README.en.md                  English
└── README.ja.md                  日本語
```

---

<a id="s9"></a>

## 九、字音来源与重新生成

- 字音来自 osfans/MCPDict 所收《西儒耳目资·列音韵谱》，音标依 UntPhesoca（phesoca）〈AWs-343《西儒耳目资》音系〉转写；拼音依据本系列「西儒耳目资拼音方案」。
- 詞庫字頭依 **Rime 官方繁體標準**（OpenCC Standard Traditional）規範化，並以 Unihan／OpenCC 異體資料與人工補充校核；無標準字對應者保留原字，不剔除任何字，對照見 `tools/char_normalization.tsv`。候選權重按簡體字在 GB2312 中的常用層級排序，常用字優先。
- 重新生成：

```bash
python tools/build_dict.py
```

首次执行会下载 OpenCC 字典、Unihan 变体资料与 Rime 八股文 `essay.txt` 至 `tools/.cache/`（需联网）。

---

<a id="s10"></a>

## 十、致谢

- 字音来源：osfans/MCPDict《西儒耳目资·列音韵谱》（<https://github.com/osfans/MCPDict>）。
- 音标转写：UntPhesoca（phesoca）〈AWs-343《西儒耳目资》音系〉（<https://phesoca.com/aws/343/>）。
- 方案参考：本系列 [siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi)、[xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin)；Rime 方案结构与反查思路参考 [xinganhua-fuvufa](https://github.com/SiqYin/xinganhua-fuvufa)、[wugniu_suwu](https://github.com/SiqYin/wugniu_suwu)；感谢 Rime 输入法平台。

---

<a id="s11"></a>

## 十一、AI 推導字音（原表未收之字）

- 對照粵拼字庫（rime-cantonese）27,006 個有粵語拼音的漢字，其中 17,208 字為原表（10,453 字）所未收。
- `tools/ai_derived.tsv` 為這些字折合 17,208 字的理論讀音；經字形規範與同字同碼合併後，寫入詞庫的 AI 推導為 17,220 字、25,731 條讀音，均以較低權重併入 `xiruermuzi.word.dict.yaml`（檔內以「AI 推導字音」註解區隔）及 `lua/xiru.lua`、普通話反查資料；原表 `tools/source.tsv` 未改動。推導已整體重做：逐字合併《切韻正心》《廣韻》《集韻》全部小韻讀音、繼承原表異體目標字的全部讀音（如 為 完整繼承 爲 的 nguei2/nguei4/wei2/wei4 四讀），無韻書者則按該字全部粵拼音節逐一對應，不再把多音字裁成單讀。
- 推導次序：韻書（《切韻正心》《廣韻》《集韻》）小韻對應原表字音 → 異體字映射 → 粵語同音字（同粵拼、官話音相合、與韻書對得上者優先）→ 粵拼音節對應。查詢站中同類讀音以金色框線及「AI推導」標籤標示。


---

<a id="s12"></a>

## 十二、新版输入规则（声调、简拼、多音词与排序）

- **方案显示名**：系统方案菜单显示为「明末漢語」。
- **声调辅助输入（可省略）**：音节后加 `j` 一声、`jj` 二声、`x` 三声、`xx` 四声、`q` 入声。例如 `baj` 一声（巴）、`bax` 三声（把）、`baxx` 四声（伯）、`baq` 入声（八）；声调输入字母仅用于辅助选词，永远不会出现在拼音显示中，且全部可省略（直接打 `ba`）。
- **入声 q 可省略**：打 `ba` 同样会列出「八」，但预编辑码仍会显示正确的原版全拼 `baq`（保留 q，不显示调号数字）。
- **简拼相容**：`ui` 可代 `uei`、`un` 可代 `uen`（如打 `gui` 得 归/傀，预编辑码显示 `guei`；打 `chun` 可兼容 `chuen` 的 川/穿，预编辑码显示 `chuén`）。
- **候选注音带声调**：候选注释（汉字旁的拼音注音）默认带声调数字，如 丘 `kieu1`、唇 `chûn2`、八 `baq5`；预编辑码仍显示不带调号的原始全拼。
- **多音词所有组合均可搜出**：对扩展词库中每个词，逐字枚举其全部读音组合。例如「明」有 meng/ming 两读、「末」有 miq/moq 两读，`ming'mo`、`ming'moq`、`meng'mo`、`meng'miq` 四种输入均可搜出「明末」。实现方式为 `lua/xiru_phrases.lua` + `phrase_translator` 即时比对（不再把组合展开进 Rime 词典，编译后的 `table.bin` 仅约 0.35 MB，手机部署快速稳定）。
- **候选词排序完全按词频**：候选词的先后只取决于词频（取 Rime `essay.txt` 常用词频，未收录者再按各字常用度加总），与声调、读音顺序完全无关。
- 疑母 ng 聲母可省略：`ngai` 可簡輸為 `ai`（哀）、`ngan`→`an`（岸）、`ngo`→`o`（我）；預編輯碼與候選注音仍會顯示 `ngai`、`ngan`、`ngo` 完整原拼。
- **字形標準**：詞庫字頭全部規範為 **Rime 官方繁體標準**（OpenCC Standard Traditional，即港臺日變體表左側的統一標準：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教 等），預設即輸出此標準。原樣搬入的 `opencc/` 另提供可切換標準：吳語漢字、香港漢字、臺灣漢字、日本漢字、汉字、雪螢漢字（均由此統一標準折合）。
