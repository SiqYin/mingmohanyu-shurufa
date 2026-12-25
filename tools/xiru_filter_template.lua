-- lua/xiru.lua —— 明末漢語（西儒耳目資音系）輸入法 Lua 組件
-- 由 tools/build_dict.py 由 tools/xiru_filter_template.lua 與字音表生成，勿手改。
--
-- 功能：
--   1. 預編輯碼嚴格基於用戶實際輸入的字母，僅在完整音節無歧義對應變體字母（û、î、é）時自動折合顯示，
--      絕不依賴首選候選詞推測補全未輸入的字母（如 q、ng、e）或吞掉聲調輔助鍵（j/jj/x/xx/q）。
--   2. 候選註釋（漢字上方／後方的拼音注音）預設帶完整西儒拼音與聲調數字，如 唇 chûn2、八 baq5。
--   3. 讀音輸入相容：聲調輸入字母 j/jj/x/xx/q 可省略；ui/uei、un/uen 可作簡拼；疑母 ng 可省略。
--   4. 普通話拼音反查（` 前綴）：資料內嵌於 lua/xiru_fancha.lua，按需載入。
--   5. 詞語擴展詞庫：由 lua/xiru_phrases.lua 依「字的所有讀音組合」即時比對，不依賴預先展開的龐大詞典。
local M = {}

local RAW = [==[
@@DATA@@
]==]

-- MAP[漢字|基礎碼|聲調] = 預編輯碼寫法 .. '|' .. 帶調注音；MBASE[漢字|基礎碼] 為該字此基礎碼的首個讀音
local MAP, MBASE = {}, {}
for line in RAW:gmatch('[^\n]+') do
  local ch, base, tone, pre, com = line:match('^(.-)|(.-)|(%d)|(.-)|(.*)$')
  if ch and base and ch ~= '' and base ~= '' then
    local val = pre .. '|' .. com
    MAP[ch .. '|' .. base .. '|' .. tone] = val
    local k = ch .. '|' .. base
    if not MBASE[k] then MBASE[k] = val end
  end
end

local SYL_RAW = [==[
@@SYLS@@
]==]

local VAR_OPEN_RAW = [==[
@@VAR_OPEN@@
]==]

local VAR_Q_RAW = [==[
@@VAR_Q@@
]==]

local VAR_OPEN, VAR_Q = {}, {}
for line in VAR_OPEN_RAW:gmatch('[^\n]+') do
  local b, v = line:match('^([a-z]+)|(.+)$')
  if b and v then VAR_OPEN[b] = v end
end
for line in VAR_Q_RAW:gmatch('[^\n]+') do
  local b, v = line:match('^([a-z]+)|(.+)$')
  if b and v then VAR_Q[b] = v end
end

-- 僅將用戶實際輸入的單個音節片段中無歧義的字母折合為變體字母（û/î/é），
-- 保留所有原始字母、前綴、簡拼與聲調輔助鍵（j/jj/x/xx/q），絕不補入未輸入的字母。
local function fold_preedit_token(tok)
  if not tok or tok == '' then return tok end
  local base, suf = tok, ''
  if #tok > 2 and (tok:sub(-2) == 'jj' or tok:sub(-2) == 'xx') then
    base, suf = tok:sub(1, -3), tok:sub(-2)
  elseif #tok > 1 then
    local last = tok:sub(-1)
    if last == 'j' or last == 'x' or last == 'q' then
      base, suf = tok:sub(1, -2), last
    end
  end
  if suf == 'q' then
    local v = VAR_Q[base]
    return v and (v .. 'q') or tok
  end
  local v = VAR_OPEN[base]
  return v and (v .. suf) or tok
end

local function fold_preedit_str(s)
  if not s or s == '' then return s end
  return (s:gsub('[a-z]+', fold_preedit_token))
end

local function clean_code(code)
  code = (code or ''):lower():gsub('[^a-z0-9]', '')
  return code
end

-- 由輸入碼或註釋音節碼解析出 (基礎碼, 聲調) 候選清單：
-- 支援聲調數字（字典碼，如 ming2）與可省略的聲調字母（輸入碼，如 mingjj）；
-- 並嘗試 ui→uei、un→uen 簡拼還原。
local function parse_forms(c)
  local forms = {}
  local function add(x, tone)
    if not x or x == '' then return end
    local variant = { x }
    if x:sub(-2) == 'ui' then variant[#variant + 1] = x:sub(1, -3) .. 'uei' end
    if x:sub(-2) == 'un' then variant[#variant + 1] = x:sub(1, -3) .. 'uen' end
    -- 疑母 ng 可省略：輸入 ai 可對應讀音 ngai
    local vn = #variant
    for i = 1, vn do
      if variant[i]:sub(1, 2) ~= 'ng' then variant[#variant + 1] = 'ng' .. variant[i] end
    end
    for _, v in ipairs(variant) do
      local k = v .. '|' .. tone
      if not forms[k] then forms[k] = { base = v, tone = tone }; forms[#forms + 1] = forms[k] end
    end
  end
  local digit = c:match('(%d)$')
  local b = c:gsub('%d+$', '')
  if digit then
    add(b, tonumber(digit))
  else
    local base, tone = b, 0
    if base:sub(-2) == 'jj' then base, tone = base:sub(1, -3), 2
    elseif base:sub(-2) == 'xx' then base, tone = base:sub(1, -3), 4
    elseif base:sub(-1) == 'j' then base, tone = base:sub(1, -2), 1
    elseif base:sub(-1) == 'x' then base, tone = base:sub(1, -2), 3
    elseif base:sub(-1) == 'q' then base, tone = base:sub(1, -2), 5
    end
    add(base, tone)
    if tone ~= 0 then add(base, 0) end
  end
  return forms
end

-- 以「漢字 + 輸入碼／注釋碼」查 (預編輯碼寫法, 帶調注音)
local function map_word(text, code)
  if not text or text == '' or not code or code == '' then return nil, nil end
  local c = clean_code(code)
  if c == '' then return nil, nil end
  for _, f in ipairs(parse_forms(c)) do
    local v = nil
    if f.tone ~= 0 then
      v = MAP[text .. '|' .. f.base .. '|' .. f.tone]
    else
      v = MBASE[text .. '|' .. f.base]
      if not v then
        for t = 1, 5 do
          v = MAP[text .. '|' .. f.base .. '|' .. t]
          if v then break end
        end
      end
    end
    if v then
      local pre, com = v:match('^(.-)|(.*)$')
      return pre, com
    end
  end
  return nil, nil
end

-- 計算字串的 Unicode 字元數（純位元組模式，不依賴 Lua 5.3+ 的 utf8 庫，兼容 Trime／LuaJIT）
local function nchars(s)
  local n = 0
  for _ in (s or ''):gmatch('[%z\1-\127\194-\244][\128-\191]*') do
    n = n + 1
  end
  return n
end

local function split_chars(s)
  local out = {}
  for ch in (s or ''):gmatch('[%z\1-\127\194-\244][\128-\191]*') do
    out[#out + 1] = ch
  end
  return out
end

-- 將註釋中的一個或多個字母碼改寫為西儒拼音寫法（用於普通話反查）
local function map_comment(text, comment)
  if not comment or comment == '' then return nil end
  local out = {}
  local changed = false
  for tok in comment:gmatch('[^%s,，;；/]+') do
    local pre, com = map_word(text, tok)
    if pre then
      out[#out + 1] = com or pre
      changed = true
    else
      out[#out + 1] = tok
    end
  end
  if not changed then return nil end
  return table.concat(out, ' ')
end

function M.preedit_filter(input, env)
  local ctx = env.engine.context
  local inp = ctx.input or ''
  local is_reverse = inp:match('^`') ~= nil

  for cand in input:iter() do
    local genuine = cand
    local ok_g, g = pcall(function() return cand:get_genuine() end)
    if ok_g and g then genuine = g end

    local text = cand.text or ''
    local comment = cand.comment or ''
    local preedit = cand.preedit or ''
    local new_preedit = nil
    local new_comment = comment

    if is_reverse then
      -- 普通話反查（` 前綴）：只改寫註釋，不動普通話預編輯碼
      local mc = map_comment(text, comment)
      if mc then new_comment = mc end
    else
      -- 預編輯碼一律嚴格基於用戶實際輸入的字母，僅做無歧義的變體字母（û/î/é）折合；
      -- 絕不以首選候選詞的完整音節覆蓋／補全預編輯碼。
      if cand.type ~= 'xiru_phrase' and preedit ~= '' then
        local fp = fold_preedit_str(preedit)
        if fp ~= preedit then new_preedit = fp end
      end
      local nchar = nchars(text)
      if nchar == 1 then
        local pre, com
        if comment ~= '' then
          local first = comment:match('^[^%s,，;；/]+')
          if first then pre, com = map_word(text, first) end
        end
        if not pre and preedit ~= '' then
          pre, com = map_word(text, preedit)
        end
        if com then
          new_comment = com
        end
      end
    end

    if new_preedit ~= nil or new_comment ~= comment then
      local nc = Candidate(cand.type, cand.start, cand._end, text, new_comment or comment)
      nc.preedit = new_preedit or preedit
      yield(nc)
    else
      yield(cand)
    end
  end
end

-- 普通話拼音反查（` 前綴）：資料內嵌於 lua/xiru_fancha.lua，按需載入
local FANCHA = nil
local function fancha_map()
  if FANCHA then return FANCHA end
  FANCHA = {}
  local ok, data = pcall(require, 'xiru_fancha')
  if not ok or type(data) ~= 'string' then return FANCHA end
  for line in data:gmatch('[^\n]+') do
    local code, ch, w, comment = line:match('^([^|]+)|([^|]+)|([^|]+)|(.*)$')
    if code and ch then
      local list = FANCHA[code]
      if not list then list = {}; FANCHA[code] = list end
      list[#list + 1] = { ch = ch, w = tonumber(w) or 0, comment = comment or '' }
    end
  end
  for _, list in pairs(FANCHA) do
    table.sort(list, function(a, b)
      if a.w ~= b.w then return a.w > b.w end
      return a.ch < b.ch
    end)
  end
  return FANCHA
end

function M.fancha_translator(input, seg, env)
  if not seg or not seg.has_tag or not seg:has_tag('fancha') then return end
  local suffix = (input or ''):lower():gsub("'", ''):gsub('^`', '')
  if suffix == '' then return end
  local list = fancha_map()[suffix]
  if not list then return end
  for _, item in ipairs(list) do
    yield(Candidate('xiru_fancha', seg.start, seg._end, item.ch, item.comment))
  end
end

-- ───────────────────────── 詞語擴展詞庫（所有讀音組合即時比對、按詞頻組合排序） ─────────────────────────
-- 資料由 lua/xiru_phrases.lua 提供：syl 音節表、index 分區索引、read 各字讀音、data 分區詞表。
-- 為避免每次按鍵都解析全部詞庫，依「詞長 + 首字讀音基礎碼」分區，只在需要時解析對應分區並快取。
local SYL_SET = {}
-- 分詞時同樣接受簡拼（ui 代 uei、un 代 uen）與疑母 ng 省略，否則如 yinngui（因为）無法切出音節
local function add_syl(s)
  if SYL_SET[s] then return end
  SYL_SET[s] = true
  if s:sub(-3) == 'uei' then add_syl(s:sub(1, -4) .. 'ui') end
  if s:sub(-3) == 'uen' then add_syl(s:sub(1, -4) .. 'un') end
  if s:sub(1, 2) == 'ng' and #s > 2 then add_syl(s:sub(3)) end
end
for s in SYL_RAW:gmatch('[^|]+') do add_syl(s) end

local PH = nil

local function load_ph()
  if PH then return PH end
  PH = { idx = {}, sets = {}, sets_bt = {}, read = {}, sec_cache = {}, sec_n = 0, data = '', loaded = false }
  local ok, D = pcall(require, 'xiru_phrases')
  if not ok or type(D) ~= 'table' then return PH end
  for ln, base, st, en in (D.index or ''):gmatch('(%d+),([a-z]+),(%d+),(%d+)') do
    PH.idx[ln .. '|' .. base] = { tonumber(st), tonumber(en) }
  end
  PH.data = D.data or ''
  local read_raw = D.read or ''
  for line in read_raw:gmatch('[^\n]+') do
    local ch, rest = line:match('^(.-)|(.*)$')
    if ch then
      local list = {}
      local idx = 0
      for b, t, pre, tier_s in rest:gmatch('([a-z]+),(%d),([^,;]+),(%d)') do
        idx = idx + 1
        local tn = tonumber(t)
        local tr = tonumber(tier_s) or 1
        -- 記錄每個讀音（已按優先級降序排列）
        list[#list + 1] = { base = b, tone = tn, pre = pre, tier = tr, idx = idx }
        -- Tier 4 罕見／疑誤音不納入詞組比對集合（單字仍保留在 xiruermuzi.word.dict.yaml）
        if tr < 4 then
          local sb = PH.sets[b]
          if not sb then sb = {}; PH.sets[b] = sb end
          sb[ch] = true
          local k = b .. '|' .. tn
          local sbt = PH.sets_bt[k]
          if not sbt then sbt = {}; PH.sets_bt[k] = sbt end
          sbt[ch] = true
        end
      end
      PH.read[ch] = list
    end
  end
  PH.loaded = true
  return PH
end

local function base_variants(base)
  local v = { base }
  if base:sub(-2) == 'ui' then v[#v + 1] = base:sub(1, -3) .. 'uei' end
  if base:sub(-2) == 'un' then v[#v + 1] = base:sub(1, -3) .. 'uen' end
  -- 疑母 ng 聲母可省略：打的音節（如 ai）亦可匹配 ngai 等疑母讀音
  local n = #v
  for i = 1, n do
    if v[i]:sub(1, 2) ~= 'ng' then v[#v + 1] = 'ng' .. v[i] end
  end
  return v
end

local function char_ok(P, ch, base, tone)
  if tone == 0 then
    local s = P.sets[base]
    return s ~= nil and s[ch] == true
  end
  local s = P.sets_bt[base .. '|' .. tone]
  return s ~= nil and s[ch] == true
end

local function match_variant(P, ch, base, tone)
  for _, vb in ipairs(base_variants(base)) do
    if char_ok(P, ch, vb, tone) then return vb end
  end
  return nil
end

-- 查詢字 ch 匹配 (base, tone) 的最佳合法讀音（排除 Tier 4 罕音；回傳 pre, tone, tier, idx）
local function best_reading(P, ch, base, tone)
  local rs = P.read[ch]
  if not rs then return nil, 0, 9, 99 end
  local best_pre, best_tn, best_tr, best_idx = nil, 0, 9, 99
  for _, vb in ipairs(base_variants(base)) do
    for _, r in ipairs(rs) do
      if r.tier < 4 and r.base == vb and (tone == 0 or r.tone == tone) then
        if (r.tier < best_tr) or (r.tier == best_tr and r.idx < best_idx) then
          best_pre, best_tn, best_tr, best_idx = r.pre, r.tone, r.tier, r.idx
        end
        break  -- rs 已按優先級降序排列，首個命中即為該 vb 最佳讀音
      end
    end
  end
  return best_pre, best_tn, best_tr, best_idx
end

local TONE_MARKS = { {'jj', 2}, {'xx', 4}, {'j', 1}, {'x', 3}, {'q', 5} }
local SEG_CACHE_RAW, SEG_CACHE = nil, nil

local function segment_chunk(chunk, out, path)
  if #out >= 12 then return end
  if chunk == '' then
    local copy = {}
    for i, v in ipairs(path) do copy[i] = v end
    out[#out + 1] = copy
    return
  end
  local maxl = math.min(#chunk, 6)
  if maxl > 8 then maxl = 8 end
  for l = maxl, 1, -1 do
    local b = chunk:sub(1, l)
    if SYL_SET[b] then
      local rest = chunk:sub(l + 1)
      if rest == '' then
        path[#path + 1] = { base = b, tone = 0, raw = b }
        segment_chunk(rest, out, path)
        path[#path] = nil
      else
        path[#path + 1] = { base = b, tone = 0, raw = b }
        segment_chunk(rest, out, path)
        path[#path] = nil
      end
      for _, mk in ipairs(TONE_MARKS) do
        if rest:sub(1, #mk[1]) == mk[1] then
          path[#path + 1] = { base = b, tone = mk[2], raw = b .. mk[1] }
          segment_chunk(rest:sub(#mk[1] + 1), out, path)
          path[#path] = nil
        end
      end
    end
  end
end

-- 取得（並快取）某「詞長|首音節」分區的詞語清單（分數為負對數機率，例如 -5228）
local function get_section(P, key)
  local c = P.sec_cache[key]
  if c then return c end
  local range = P.idx[key]
  if not range then return nil end
  local chunk = P.data:sub(range[1] + 1, range[1] + range[2])
  local list = {}
  for line in chunk:gmatch('[^\n]+') do
    local ph, sc = line:match('^(.-)|(%-?%d+)$')
    if ph then
      list[#list + 1] = { ph = ph, score = tonumber(sc) or -8000, chars = split_chars(ph) }
    end
  end
  if P.sec_n >= 40 then P.sec_cache = {}; P.sec_n = 0 end
  P.sec_cache[key] = list
  P.sec_n = P.sec_n + 1
  return list
end

-- 讀音層級懲罰：T1=0（存古首選 +10 決勝），T2=-1200，T3=-3500，T4 直接拒絕
local TIER_PENALTY = { [1] = 0, [2] = -1200, [3] = -3500 }

-- 比對從 sylls[i] 起、長度 L 的詞語；回傳依「詞頻＋讀音層級」降序的候選詞清單
local function match_at(P, sylls, i, L)
  local res, seen = {}, {}
  local base1 = sylls[i].base
  for _, vb in ipairs(base_variants(base1)) do
    local list = get_section(P, L .. '|' .. vb)
    if list then
      for k = 1, #list do
        local item = list[k]
        if not seen[item.ph] then
          local chars = item.chars
          local okall = true
          local read_adj = 0
          local pres, coms = {}, {}
          for j = 1, L do
            local ch = chars[j]
            local s = sylls[i + j - 1]
            if not ch then okall = false; break end
            local pre, tn, tr, ridx = best_reading(P, ch, s.base, s.tone)
            if not pre or tr >= 4 then
              okall = false; break
            end
            read_adj = read_adj + (TIER_PENALTY[tr] or -3500)
            if tr == 1 and ridx == 1 then read_adj = read_adj + 10 end
            pres[j] = fold_preedit_token(s.raw or s.base)
            coms[j] = pre .. tn
          end
          if okall then
            seen[item.ph] = true
            res[#res + 1] = {
              ph = item.ph,
              pre = table.concat(pres, ''),
              com = table.concat(coms, ' '),
              score = (item.score or -8000) + read_adj,
            }
          end
        end
      end
    end
  end
  if #res > 1 then
    table.sort(res, function(a, b)
      if a.score ~= b.score then return a.score > b.score end
      return a.ph < b.ph
    end)
  end
  -- 每個音節片段只取綜合得分最高的 16 個同音詞，避免組合爆炸
  if #res > 16 then
    local cut = {}
    for k = 1, 16 do cut[k] = res[k] end
    return cut
  end
  return res
end

function M.phrase_translator(input, seg, env)
  if not input or input == '' then return end
  if input:match('^`') then return end
  local raw = input:lower():gsub('[^a-z]', '')
  if raw == '' or #raw < 2 then return end
  local segs
  if raw == SEG_CACHE_RAW then
    segs = SEG_CACHE
  else
    segs = {}
    segment_chunk(raw, segs, {})
    local has_multi = false
    for _, s in ipairs(segs) do if #s >= 2 then has_multi = true; break end end
    if not has_multi then return end
    SEG_CACHE_RAW, SEG_CACHE = raw, segs
  end

  local P = load_ph()
  if not P.loaded then return end

  local out_map = {}

  local function add_out(text, pre, com, score)
    local old = out_map[text]
    if (not old) or score > old.score then
      out_map[text] = { ph = text, pre = pre, com = com, score = score }
    elseif old and old.pre == nil then
      old.pre = pre; old.com = com
    end
  end

  for _, sylls in ipairs(segs) do
    local n = #sylls
    if n >= 2 then
      -- 先算好各位置的詞語匹配（動態規劃用）
      local matches = {}
      for i = 1, n do
        for L = 2, math.min(8, n - i + 1) do
          local ms = match_at(P, sylls, i, L)
          if #ms > 0 then matches[i .. '|' .. L] = ms end
        end
      end
      -- 負對數 Viterbi 動態規劃：每多一次詞語切分扣 -600，使單一整詞（如 心神不寧）自然壓過 2+2 拼接
      local dp = { [0] = { { score = 0, segs = 0, text = '', pre = '', com = '' } } }
      for i = 0, n - 1 do
        local states = dp[i]
        if states then
          for L = 2, math.min(8, n - i) do
            local ms = matches[(i + 1) .. '|' .. L]
            if ms then
              local target = dp[i + L]
              if not target then target = {}; dp[i + L] = target end
              local existing = {}
              for k = 1, #target do existing[target[k].text] = target[k] end
              for _, st in ipairs(states) do
                local split_pen = (st.segs > 0) and -600 or 0
                for k = 1, #ms do
                  local w = ms[k]
                  local ntext = st.text .. w.ph
                  local nscore = st.score + w.score + split_pen
                  local nsegs = st.segs + 1
                  local old = existing[ntext]
                  if old then
                    if nscore > old.score then
                      old.score = nscore
                      old.segs = nsegs
                      old.pre = (st.pre == '' and '' or st.pre) .. w.pre
                      old.com = (st.com == '' and '' or (st.com .. ' ')) .. w.com
                    end
                  else
                    local ns = {
                      score = nscore, segs = nsegs, text = ntext,
                      pre = (st.pre == '' and '' or st.pre) .. w.pre,
                      com = (st.com == '' and '' or (st.com .. ' ')) .. w.com,
                    }
                    existing[ntext] = ns
                    target[#target + 1] = ns
                  end
                end
              end
              -- 每個位置只保留得分最高的 24 個組合
              if #target > 24 then
                table.sort(target, function(a, b)
                  if a.score ~= b.score then return a.score > b.score end
                  return a.text < b.text
                end)
                for k = #target, 25, -1 do target[k] = nil end
              end
            end
          end
        end
      end
      local finals = dp[n]
      if finals then
        for k = 1, #finals do
          local st = finals[k]
          add_out(st.text, st.pre, st.com, st.score)
        end
      end
    end
  end

  local out = {}
  for _, v in pairs(out_map) do out[#out + 1] = v end
  table.sort(out, function(a, b)
    if a.score ~= b.score then return a.score > b.score end
    return a.ph < b.ph
  end)
  local limit = #out
  if limit > 60 then limit = 60 end
  for i = 1, limit do
    local it = out[i]
    local c = Candidate('xiru_phrase', seg.start, seg._end, it.ph, it.com)
    c.preedit = it.pre
    yield(c)
  end
end

return M
