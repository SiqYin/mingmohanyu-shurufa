[简体中文](README.md) ｜ **繁體中文** ｜ [English](README.en.md) ｜ [日本語](README.ja.md)

> **西儒耳目資系列**：[拼音方案 siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi) ｜ [字音查詢 xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin) ｜ **明末漢語拼音輸入法 mingmohanyu-shurufa**

# 明末漢語拼音輸入法 · mingmohanyu-shurufa

> **西儒耳目資音系拼音輸入法**。為 Rime 輸入法平臺而整理，拼寫以明末金尼閣《西儒耳目資》所記官話音系為據；支援變體字母按本體字母輸入（û→u、î→i、é→e），內嵌普通話拼音反查（` 起頭）、聲調輔助輸入與 ui/un 簡拼，預編輯碼顯示預設候選的正確拼音寫法（如輸入 `chun`，首選「唇」，預編輯碼顯示 `chûn`）。

---

## 目錄

1. [認識「西儒耳目資音系」](#s1)
2. [拼音方案總覽](#s2)
3. [安裝與啟用](#s3)
4. [輸入法使用說明](#s4)
5. [預編輯碼（preedit）](#s5)
6. [簡體與繁體輸出](#s6)
7. [普通話拼音反查](#s7)
8. [檔案清單](#s8)
9. [字音來源與重新產生](#s9)
10. [致謝](#s10)
11. [AI 推導字音（原表未收之字）](#s11)
12. [新版輸入規則（聲調、簡拼、多音詞與排序）](#s12)

---

<a id="s1"></a>

## 一、認識「西儒耳目資音系」

《西儒耳目資》係明末來華耶穌會傳教士金尼閣（Nicolas Trigault）所編撰、以羅馬字母標註漢字讀音之音韻著作，明天啟六年（1626）刊行於杭州。全書以羅馬字母拼寫當時官話之聲母、韻母與聲調，並附反切、小韻與用字，為研究明代官話及近代漢語語音之重要文獻。所謂「西儒耳目資音系」，即該書所記錄之明末官話音系。

本方案列 21 個聲母（含零聲母）、62 個韻母（舒聲 45、入聲 17）與五類聲調。原書注音由聲母字母與小韻（帶調號）組成；IPA 依 UntPhesoca〈AWs-343《西儒耳目資》音系〉轉寫；拼音在音節末尾以數字 1–5 標調，入聲另帶韻尾 q。例：西 sī [si⁴⁴] si1；江 kiām [kjaŋ⁴⁴] giang1；國 kuĕ [kwɛʔ²³] guéq5；八 pă [paʔ²³] baq5。

原始字音表取自《西儒耳目資·列音韻譜》，共 10,453 個單字、14,472 條讀音。產生輸入法詞庫時，全部字頭規範到 Rime 官方繁體標準（OpenCC Standard Traditional，即港臺日變體表左側的統一標準：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教 等）：原表 10,453 字全部收錄，不作剔除；其中保留原字 10,223 字、轉換標準字 230 字（轉換後同字同碼合併；凡規範字本身已在原表中者，原表異體字保留原字與原讀音，不併入規範字）。主詞表共 10,453 字、14,466 條讀音；另加入粵拼對照 AI 推導字音（原表未收）17,220 字、25,731 條，詞庫合計 27,673 字、40,197 條。原字與規範字對應見 tools/char_normalization.tsv。
---

<a id="s2"></a>

## 二、拼音方案總覽

本方案即本系列「西儒耳目資拼音方案」：聲母 21 個（含零聲母），韻母 62 個（舒聲 45、入聲 17），聲調以數字 1–5 標於音節末尾。完整說明見[拼音方案倉庫](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi)。

![西儒耳目資拼音方案總覽](images/scheme-overview.zh-Hant.png)

![拼寫規則例解](images/scheme-rules.zh-Hant.png)

### 2.1 聲母（21）

| 西儒原拼 | Unt 轉寫（IPA） | 拼音 | 例 |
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

說明：`c̹`、`c̹͑`、`ch`、`c͑h`、`g`、`v`、`x`、`h`、`j` 的 IPA 分別為 [ts]、[tsʰ]、[tʂ]、[tʂʰ]、[ŋ]、[ʋ]、[ʂ]、[x]、[ɻ]。

### 2.2 韻母（62）

**舒聲（45）**

| 西表拼寫（小韻去調號） | Unt 轉寫（IPA） | 拼音 | 例 |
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

**入聲（17）**

| 西表拼寫（小韻去調號） | Unt 轉寫（IPA） | 拼音 | 例 |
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

### 2.3 聲調

| 調類 | 原書調號 | 調值 | 標調數字 | 例 |
|---|---|---|---|---|
| 陰平（清平） | ¯（ā） | 44 | 1 | 西 si1 |
| 陽平（濁平） | ˆ（â） | 21 | 2 | 秦 cin2 |
| 上聲 | ˋ（à） | 53 | 3 | 古 gu3 |
| 去聲 | ´（á） | 35 | 4 | 大 da4 |
| 入聲 | ˘（ă） | 23 | 5 | 八 baq5 |

聲調數字標於音節末尾；入聲另帶韻尾 `q`，如 八 `baq5`、國 `guéq5`、月 `yuéq5`、出 `chûq5`。

### 2.4 拼寫要點

- 舌尖元音：`î` [ɨ]（ch、c͑h、x、j 後之 i，如 知 `zhî`、時 `shî`）、`în` [ɨn]（人 `rîn`）、`îng` [ɨŋ]（成 `chîng`）；`y` [ɯ]（如 自 `zy`、次 `cy`、事 `sy`）；`û` [ʉ]（ch、c͑h、x、j 後，如 書 `shû`、主 `zhû`、如 `rû`）、`ûn` [ʊn]（唇 `chûn`）、`ûq` [ɵʔ]（出 `chûq`）。
- `é` [ɛ] 與 `e` [ə] 分立：者 `zhé`、白 `béq`、川 `chuén` 用 `é`；恩 `ngen`、更 `geng`、喉 `heu` 用 `e`。
- 韻母 `ao` 作 `au`，`iao` 作 `iau`、`yao` 作 `yau`：刀 `dau`、蕭 `siau`、腰 `yau`。
- 合口韻：`ui` [uj]（水 `shui`、眉 `mui`）、`uei` [uj~wəj]（歸 `guei`、回 `huei`、危 `nguei`）；`un` [un]（存 `cun`）、`uen` [un~wən]（奔 `buen`、文 `vuen`、昆 `kuen`）。原書 `oei` 拼寫在拼音列作 `uei`。
- 零聲母齊齒韻以 `y` 起首、合口韻以 `w` 起首（`ie`→`yé`、`ien`→`yén`、`uan`→`wan`、`uo`→`wo`）；保留 `yi`、`wu`；例外是 `yiuq`（玉、欲），與 `yuq` 並存；`yun`、`yué` 等不寫作 `iun`、`iué`。`ium` 的零聲母形式作 `yung`：此處 [juŋ] 的 `u` 不與 `y`（`yu`）相混（與 `yiuq`／`yuq` 同理），理論上應作 `yiung`，但由於不構成 `yiung`／`yung` 對立，故簡寫為 `yung`。

---

<a id="s3"></a>

## 三、安裝與啟用

本方案適用於小狼毫（Weasel）、鼠鬚管（Squirrel）、同文（Trime）、fcitx-rime 等 Rime 系列前端。

1. 將本倉庫以下檔案複製至 Rime 使用者資料夾（如 Windows 小狼毫之 `%APPDATA%\Rime`、macOS 鼠鬚管之 `~/Library/Rime`）：
   - `xiruermuzi.schema.yaml`
   - `xiruermuzi.dict.yaml`
   - `xiruermuzi.word.dict.yaml`
   - `lua/xiru.lua`、`lua/xiru_fancha.lua`、`lua/xiru_phrases.lua`（需保留 `lua` 子目錄）
   - `opencc/`（整個子目錄原樣複製；用於切換吳語漢字、香港、臺灣、日本、雪螢漢字與簡體等字形標準）
2. 無須另裝 `luna_pinyin`（朙月拼音）或其他外部方案：普通話反查資料已內嵌於 `lua/xiru_fancha.lua`。
3. 重新部署（小狼毫：右鍵系統匣圖示 →「重新部署」；同文 Trime：部署／重新部署）。
4. 切換方案：按 `F4`，或於方案選單中選擇「**明末漢語**」。

### Rime 部署所需檔案與目錄（自行設定 Rime 的使用者）

不論使用小狼毫（Weasel）、鼠鬚管（Squirrel）、同文（Trime）還是 fcitx-rime，部署本方案時**只需**把下列檔案按結構放入 Rime 使用者資料夾（如 Weasel `%APPDATA%\Rime`、Squirrel `~/Library/Rime`、Trime `/storage/emulated/0/rime`）：

```text
<Rime 使用者資料夾>/
├── xiruermuzi.schema.yaml      # 方案
├── xiruermuzi.dict.yaml        # 主詞典
├── xiruermuzi.word.dict.yaml   # 單字字音表（含 AI 推導字音）
├── default.custom.yaml         # 可選：或於現有同名檔案 schema_list 頂部加入 - {schema: xiruermuzi}
├── lua/                        # 必須保留此子資料夾
│   ├── xiru.lua                # 預編輯、聲調／簡拼／ng 顯示、短語翻譯、反查
│   ├── xiru_fancha.lua         # 普通話反查內嵌資料
│   └── xiru_phrases.lua        # 擴展詞庫資料（所有讀音組合即時比對、按詞頻排序）
└── opencc/                     # 必須保留此子資料夾：字形標準（原封不動搬自 SiqYin/wugniu_suwu）
    ├── s2wy.json / t2wy.json / SWCharacters.txt / SWPhrases.txt   # 吳語漢字標準
    ├── s2sy.json / t2sy.json / SYCharacters.txt                   # 雪螢漢字標準
    └── TSCharacters.txt/.ocd/.ocd2 / TSPhrases.txt/.ocd/.ocd2     # 配套簡繁字典
```

**不需要放入 Rime 使用者資料夾**（僅開發、生成或說明用途）：`tools/`（含 `.cache/`、`source.tsv`、`ai_derived.tsv`、`char_readings.tsv`、`*build*.py` 等）、`images/`、`README*.md`、`.git/`，以及原始詞庫 `sougouciku.dict.yaml`、`luna_pinyin.sogou.dict.yaml`（僅供生成 `xiru_phrases.lua`）與已淘汰的 `*.xiru.dict.yaml`。

### 手機端（同文 Trime）所需檔案与目录

- **放在哪个目录**：`/storage/emulated/0/rime/`（即 Trime 的「使用者資料夾」；不是 `rime/build/`，也不要多套一層子資料夾）。
- **放哪些檔案**（直接放在 `/storage/emulated/0/rime/` 下）：
  - `xiruermuzi.schema.yaml`
  - `xiruermuzi.dict.yaml`
  - `xiruermuzi.word.dict.yaml`
  - `default.custom.yaml`（或在自己现有的 `default.custom.yaml` 的 `schema_list:` 顶部加入 `- {schema: xiruermuzi}`）
- **放哪些子資料夾**（保持層級）：`/storage/emulated/0/rime/lua/`（`xiru.lua`、`xiru_fancha.lua`、`xiru_phrases.lua`）與 `/storage/emulated/0/rime/opencc/`（整份 `opencc/` 資料夾原樣複製）。
- **不需要複製**：`sougouciku.dict.yaml`、`luna_pinyin.sogou.dict.yaml`（轉換來源）、舊版 `*.xiru.dict.yaml`（已淘汰，如手機上仍有請刪除）、`tools/`、`images/`、`README*`、`.git/`。
- 部署前建议刪除 `/storage/emulated/0/rime/build/` 中舊的 `xiruermuzi.*`（或整个 `build/`），让 Trime 重新編譯。
- 日誌若出现 `Failed to deploy theme config file '思无邪45键.trime.yaml'`，是 Trime 当前所选面板檔案缺失，请在 Trime 設定中重新选择已安装的面板（與方案無關，但可能導致键盘显示或應用程式異常）。


> 本方案需要 librime-lua 支援（主流 Rime 前端已內建）。

---

<a id="s4"></a>

## 四、輸入法使用說明

### 4.1 輸入規則

- **僅輸入字母，不輸入聲調數字**：聲調數字 1–5 僅用於注音與選字鍵，不參與輸入；同音同韻不同調之字一併列入候選。
- **依本方案拼寫輸入**：如 西 `si`、秦 `cin`、古 `gu`、江 `giang`、君 `gyun`、群 `kyun`、書 `shu`、人 `rin`、自 `zy`。
- **變體字母按本體字母輸入**——û→u、î→i、é→e：
  - 唇、春、純 → `chun`、`shun`
  - 磚、轉 → `zhuen`（zhuén）
  - 群 → `kyun`；君 → `gyun`
  - 知、時、日 → `zhi`、`shi`、`ri`（zhî、shî、rîn）
  - 書、主、如 → `shu`、`zhu`、`ru`（shû、zhû、rû）
  - 出 → `chuq`（chûq）
  - 月 → `yueq`；國 → `gueq`；血 → `hyueq`
  - 白、百 → `beq`；客 → `keq`；熱 → `req`
- **入聲韻尾 `q` 須輸入**：如 八 `baq`、國 `gueq`、月 `yueq`、出 `chuq`、玉 `yiuq`。
- **部分不同拼寫同碼**：如 `chu` 同時對應「除」(`chû`)、「鋤」(`chu`) 等；候選一併列出，預編輯碼隨首選候選顯示正確寫法。

### 4.2 常用示例

| 擬輸入 | 按鍵 | 備註（預編輯碼示例） |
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

## 五、預編輯碼（preedit）

輸入一串字母時，輸入法並非單純回顯按鍵，而是將**預設候選的正確西儒拼音寫法**顯示於預編輯碼：保留 û、î、é 等變體字母，不顯示聲調數字。

- 輸入 `chun`，預設候選為「唇」（讀 `chûn2`）→ 預編輯碼顯示 **`chûn`**。
- 輸入 `chu`，預設候選若為「除」（`chû2`）→ 顯示 **`chû`**；若為「鋤」（`chu2`）→ 顯示 **`chu`**。
- 輸入 `zhuen`，預設候選「磚」（`zhuén1`）→ 顯示 **`zhuén`**。

實作位於 `lua/xiru.lua`（`lua_filter@*xiru*preedit_filter`）：依詞庫讀音建立「字＋字母碼 → 正確寫法」對照，改寫候選之 preedit 與註釋；不更動候選排序。普通話反查另由同一檔案之 `fancha_translator`（`lua_translator@*xiru*fancha_translator`）讀取 `lua/xiru_fancha.lua` 之資料。

---

<a id="s6"></a>

## 六、字形標準與多標準切換

詞庫字頭全部規範為 **Rime 官方繁體標準**（OpenCC Standard Traditional，即香港、臺灣、日本變體表左側的統一標準：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教 等），預設直接輸出此標準。方案選單另可切換原樣搬自 wugniu_suwu 的 OpenCC 標準：吳語漢字、香港漢字、臺灣漢字、日本漢字、汉字、雪螢漢字（均由該統一標準折合）。原始異體字形與全部讀音可在[字音查詢站](https://github.com/SiqYin/xiruermuzi-ziyin)查閱。

**擴展詞庫**：`tools/build_ext.py` 將 `sougouciku` 與大型 `luna_pinyin.sogou` 轉為 `lua/xiru_phrases.lua` 的分區分段詞表（按詞頻分數排序，逐字全部讀音組合即時比對），不再把預編碼擴展詞典導入 Rime；原始詞庫 `sougouciku.dict.yaml`、`luna_pinyin.sogou.dict.yaml` 保留不動，僅作轉換來源。因此無需複製任何 `.xiru.dict.yaml`，編譯後的 `table.bin` 約 0.35 MB，手機部署快速穩定。

---

<a id="s7"></a>

## 七、普通話拼音反查

普通話拼音反查以 ` 起頭（與粵拼輸入法 rime-cantonese 的普通話反查符號相同）：

- 輸入 `` ` `` 加普通話拼音，如 `` `qiu ``、`` `chun ``、`` `guo ``；候選註釋顯示對應的西儒耳目資讀音（帶聲調，如 丘 → `kieu1`）。
- 反查資料內嵌於 `lua/xiru_fancha.lua`，由 `lua/xiru.lua` 的 `fancha_translator` 直接產生候選，**不依賴外部 `luna_pinyin` 或其他方案**。

> 普通話拼音中 ü 以 `v` 輸入（如 `` `nv `` 女、`` `lv `` 旅），依 Rime 慣例。

---

<a id="s8"></a>

## 八、檔案清單

```text
mingmohanyu-shurufa/
├── xiruermuzi.schema.yaml        Rime 方案（` 前綴普通話反查、聲調與簡拼、lua 預編輯及短語翻譯）
├── xiruermuzi.dict.yaml          主词典（仅引入字音表；扩展词库改由 lua/xiru_phrases.lua 即时比对）
├── xiruermuzi.word.dict.yaml     單字字音表（原表 10,453 字、14,466 條 + AI 推導 17,220 字、25,731 條，合計 27,673 字、40,197 條）
├── sougouciku.dict.yaml          原始搜狗詞庫（轉換來源，不直接導入）
├── luna_pinyin.sogou.dict.yaml   原始大型搜狗詞庫（約 16 MB，轉換來源，不直接導入）
├── images/                       四語例圖（總覽、拼寫規則）
├── lua/
│   ├── xiru.lua                  預編輯過濾 + 普通話反查（fancha_translator）
│   └── xiru_fancha.lua           普通話反查內嵌資料（普通話音節 → 漢字／西儒讀音）
├── opencc/                       OpenCC 字形標準與字典（原樣搬自 wugniu_suwu；港臺日標準由 Rime 內建 OpenCC 提供）
├── tools/
│   ├── char_readings.tsv         字音全表（字、基础码、声调、预编辑码；build_ext.py 输入）
│   ├── source.tsv                《西儒耳目資·列音韻譜》＋Unt 轉寫（1,522 行）
│   ├── build_dict.py             產生詞庫、lua/xiru.lua 與 readings.tsv（按 Rime 八股文標準繁體歸一）
│   ├── build_reverse.py          產生 lua/xiru_fancha.lua（普通話反查內嵌資料）
│   ├── build_ext.py              生成 lua/xiru_phrases.lua（扩展到词库与各字读音、词频分数）
│   ├── readings.tsv              字頭西儒讀音表（build_reverse.py 輸入）
│   ├── char_normalization.tsv    西表原字 → 規範繁體字（保留／轉換）
│   └── xiru_filter_template.lua  lua 模板（預編輯過濾 + 反查）
├── README.md                     简体中文（預設）
├── README.zh-Hant.md             繁體中文
├── README.en.md                  English
└── README.ja.md                  日本語
```

---

<a id="s9"></a>

## 九、字音來源與重新產生

- 字音來自 osfans/MCPDict 所收《西儒耳目資·列音韻譜》，音標依 UntPhesoca（phesoca）〈AWs-343《西儒耳目資》音系〉轉寫；拼音依據本系列「西儒耳目資拼音方案」。
- 詞庫字頭依 **Rime 官方繁體標準**（OpenCC Standard Traditional）規範化，並以 Unihan／OpenCC 異體資料與人工補充校核；無標準字對應者保留原字，不剔除任何字，對照見 `tools/char_normalization.tsv`。候選權重按簡體字在 GB2312 中的常用層級排序，常用字優先。
- 重新產生：

```bash
python tools/build_dict.py
```

首次執行會下載 OpenCC 字典、Unihan 變體資料與 Rime 八股文 `essay.txt` 至 `tools/.cache/`（需網路）。

---

<a id="s10"></a>

## 十、致謝

- 字音來源：osfans/MCPDict《西儒耳目資·列音韻譜》（<https://github.com/osfans/MCPDict>）。
- 音標轉寫：UntPhesoca（phesoca）〈AWs-343《西儒耳目資》音系〉（<https://phesoca.com/aws/343/>）。
- 方案參考：本系列 [siqyin-pinyin-xiruermuzi](https://github.com/SiqYin/siqyin-pinyin-xiruermuzi)、[xiruermuzi-ziyin](https://github.com/SiqYin/xiruermuzi-ziyin)；Rime 方案結構與反查思路參考 [xinganhua-fuvufa](https://github.com/SiqYin/xinganhua-fuvufa)、[wugniu_suwu](https://github.com/SiqYin/wugniu_suwu)；感謝 Rime 輸入法平臺。

---

<a id="s11"></a>

## 十一、AI 推導字音（原表未收之字）

- 對照粵拼字庫（rime-cantonese）27,006 個有粵語拼音的漢字，其中 17,208 字為原表（10,453 字）所未收。
- `tools/ai_derived.tsv` 為這些字折合 17,208 字的理論讀音；經字形規範與同字同碼合併後，寫入詞庫的 AI 推導為 17,220 字、25,731 條讀音，均以較低權重併入 `xiruermuzi.word.dict.yaml`（檔內以「AI 推導字音」註解區隔）及 `lua/xiru.lua`、普通話反查資料；原表 `tools/source.tsv` 未改動。推導已整體重做：逐字合併《切韻正心》《廣韻》《集韻》全部小韻讀音、繼承原表異體目標字的全部讀音（如 為 完整繼承 爲 的 nguei2/nguei4/wei2/wei4 四讀），無韻書者則按該字全部粵拼音節逐一對應，不再把多音字裁成單讀。
- 推導次序：韻書（《切韻正心》《廣韻》《集韻》）小韻對應原表字音 → 異體字映射 → 粵語同音字（同粵拼、官話音相合、與韻書對得上者優先）→ 粵拼音節對應。查詢站中同類讀音以金色框線及「AI推導」標籤標示。


---

<a id="s12"></a>

## 十二、新版輸入規則（聲調、簡拼、多音詞與排序）

- **方案顯示名稱**：系統方案選單顯示為「明末漢語」。
- **聲調輔助輸入（可省略）**：音節後加 `j` 一聲、`jj` 二聲、`x` 三聲、`xx` 四聲、`q` 入聲。例如 `baj` 一聲（巴）、`bax` 三聲（把）、`baxx` 四聲（伯）、`baq` 入聲（八）；聲調輸入字母僅輔助選詞，永不顯示於拼音，且皆可省略（直接打 `ba`）。
- **入聲 q 可省略**：打 `ba` 同樣列出「八」，但預編輯碼仍顯示正確原版全拼 `baq`（保留 q，不顯示調號數字）。
- **簡拼相容**：`ui` 可代 `uei`、`un` 可代 `uen`（打 `gui` 得 歸／傀，預編輯碼顯示 `guei`；打 `chun` 相容 `chuen` 的 川／穿，預編輯碼顯示 `chuén`）。
- **候選注音帶聲調**：候選註釋（漢字旁的拼音注音）預設帶聲調數字，如 丘 `kieu1`、唇 `chûn2`、八 `baq5`；預編輯碼仍顯示不帶調號的原始全拼。
- **多音詞所有組合皆可搜出**：每個詞逐字枚舉全部讀音組合。例：「明」有 meng/ming 兩讀、「末」有 miq/moq 兩讀，`ming'mo`、`ming'moq`、`meng'mo`、`meng'miq` 四種輸入皆可搜出「明末」。由 `lua/xiru_phrases.lua` + `phrase_translator` 即時比對（不展開進 Rime 詞典，`table.bin` 僅約 0.35 MB，手機部署快速穩定）。
- **候選詞排序完全按詞頻**：只依詞頻（Rime `essay.txt` 常用詞頻，未收者再按各字常用度加總），與聲調、讀音順序完全無關。
- 疑母 ng 聲母可省略：`ngai` 可簡輸為 `ai`（哀）、`ngan`→`an`（岸）、`ngo`→`o`（我）；預編輯碼與候選注音仍會顯示 `ngai`、`ngan`、`ngo` 完整原拼。
- **字形標準**：詞庫字頭全部規範為 **Rime 官方繁體標準**（OpenCC Standard Traditional，即港臺日變體表左側的統一標準：為→爲、群→羣、峰→峯、眾→衆、裡→裏、麵→麪、眞→真、旣→既、卽→即、敎→教 等），預設即輸出此標準。原樣搬入的 `opencc/` 另提供可切換標準：吳語漢字、香港漢字、臺灣漢字、日本漢字、汉字、雪螢漢字（均由此統一標準折合）。
