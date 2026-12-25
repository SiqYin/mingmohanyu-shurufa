-- lua/xiru.lua —— 明末漢語（西儒耳目資音系）輸入法 Lua 組件
-- 由 tools/build_dict.py 由 tools/xiru_filter_template.lua 與字音表生成，勿手改。
--
-- 功能：
--   1. 預編輯碼顯示預設候選的正確西儒拼音全拼（保留 û、î、é 等變體字母與入聲韻尾 q，不顯示聲調數字）。
--   2. 候選註釋（漢字上方／後方的拼音注音）預設帶聲調數字，如 唇 chûn2、八 baq5。
--   3. 讀音輸入相容：聲調輸入字母 j/jj/x/xx/q 可省略；ui/uei、un/uen 可作簡拼，但預編輯碼一律還原為原始全拼。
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
    local v = f.tone ~= 0 and MAP[text .. '|' .. f.base .. '|' .. f.tone] or nil
    if not v then v = MBASE[text .. '|' .. f.base] end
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
        if pre then
          new_preedit = pre
          new_comment = com or pre
        end
      else
        -- 多字候選：嘗試逐字取得音節碼，拼出完整西儒拼音全拼
        local ok_s, sent = pcall(function() return genuine:to_sentence() end)
        if ok_s and sent then
          local ok_e, comps = pcall(function() return sent.entrys end)
          if ok_e and type(comps) == 'table' and #comps > 0 then
            local parts = {}
            local all = true
            for _, comp in ipairs(comps) do
              local ok_t, ctext = pcall(function() return comp.text end)
              local ok_p, cpre = pcall(function() return comp.preedit end)
              local pre, com = map_word(ok_t and ctext or '', ok_p and cpre or '')
              if pre then
                parts[#parts + 1] = pre
              else
                all = false
                break
              end
            end
            if all and #parts > 0 then
              new_preedit = table.concat(parts, '')
            end
          end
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

-- ───────────────────────── 詞語擴展詞庫（所有讀音組合即時比對） ─────────────────────────
-- 資料格式（lua/xiru_phrases.lua，由 tools/build_ext.py 生成）：
--   R|漢字|基礎碼,聲調,預編輯碼寫法;...   （該字所有讀音）
--   P|詞頻分數|詞語                        （擴展詞庫詞語，長度 2–8 字；分數與聲調無關）
local PHRASES = nil

local function phrases_data()
  if PHRASES then return PHRASES end
  PHRASES = { idx = {}, by_len = {}, readings = {}, syls = {}, first_by_syl = {} }
  local ok, data = pcall(require, 'xiru_phrases')
  if not ok or type(data) ~= 'string' then return PHRASES end
  for line in data:gmatch('[^\n]+') do
    local tag = line:sub(1, 1)
    if tag == 'R' then
      local ch, rest = line:match('^R|(.-)|(.*)$')
      if ch then
        local list = {}
        for item in rest:gmatch('[^;]+') do
          local b, t, pre = item:match('^([a-z]+),(%d),(.*)$')
          if b then
            list[#list + 1] = { base = b, tone = tonumber(t), pre = pre }
            PHRASES.syls[b] = true
          end
        end
        PHRASES.readings[ch] = list
      end
    elseif tag == 'P' then
      local score, ph = line:match('^P|(%d+)|(.*)$')
      if ph then
        local n = nchars(ph)
        if n >= 2 and n <= 8 then
          local idx = PHRASES.idx[n]
          if not idx then idx = {}; PHRASES.idx[n] = idx end
          local chars = split_chars(ph)
          local first = chars[1]
          local list = idx[first]
          if not list then list = {}; idx[first] = list end
          list[#list + 1] = { chars = chars, ph = ph, score = tonumber(score) or 0 }
        end
      end
    end
  end
  -- 建立「基礎音節 → 可作詞首的字」索引，加快每次按鍵查詢
  for n, idx in pairs(PHRASES.idx) do
    for first in pairs(idx) do
      local rs = PHRASES.readings[first]
      if rs then
        for _, r in ipairs(rs) do
          local t = PHRASES.first_by_syl[r.base]
          if not t then t = {}; PHRASES.first_by_syl[r.base] = t end
          t[first] = true
        end
      end
    end
  end
  return PHRASES
end

local function char_has(d, ch, base, tone)
  local rs = d.readings[ch]
  if not rs then return false end
  for _, rd in ipairs(rs) do
    if rd.base == base and (tone == 0 or rd.tone == tone) then return true end
  end
  return false
end

local function base_variants(base)
  local v = { base }
  if base:sub(-2) == 'ui' then v[#v + 1] = base:sub(1, -3) .. 'uei' end
  if base:sub(-2) == 'un' then v[#v + 1] = base:sub(1, -3) .. 'uen' end
  return v
end

local TONE_MARKS = { {'jj', 2}, {'xx', 4}, {'j', 1}, {'x', 3}, {'q', 5} }

local function segment_chunk(chunk, out, path)
  if #out >= 12 then return end
  if chunk == '' then
    local copy = {}
    for i, v in ipairs(path) do copy[i] = v end
    out[#out + 1] = copy
    return
  end
  local d = phrases_data()
  for l = math.min(#chunk, 6), 1, -1 do
    local b = chunk:sub(1, l)
    if d.syls[b] then
      local rest = chunk:sub(l + 1)
      path[#path + 1] = { base = b, tone = 0 }
      segment_chunk(rest, out, path)
      path[#path] = nil
      for _, mk in ipairs(TONE_MARKS) do
        if rest:sub(1, #mk[1]) == mk[1] then
          path[#path + 1] = { base = b, tone = mk[2] }
          segment_chunk(rest:sub(#mk[1] + 1), out, path)
          path[#path] = nil
        end
      end
    end
  end
end

function M.phrase_translator(input, seg, env)
  if not input or input == '' then return end
  if input:match('^`') then return end
  local raw = input:lower():gsub('[^a-z]', '')
  if raw == '' then return end
  local d = phrases_data()
  local segs = {}
  segment_chunk(raw, segs, {})
  if #segs == 0 then return end
  local out, seen = {}, {}
  for _, sylls in ipairs(segs) do
    local n = #sylls
    local idx = n >= 2 and d.idx[n] or nil
    if idx then
      local firsts = {}
      for _, vb in ipairs(base_variants(sylls[1].base)) do
        local t = d.first_by_syl[vb]
        if t then for f in pairs(t) do firsts[f] = true end end
      end
      for first in pairs(firsts) do
        local okfirst = false
        for _, vb in ipairs(base_variants(sylls[1].base)) do
          if char_has(d, first, vb, sylls[1].tone) then okfirst = true; break end
        end
        if okfirst then
          local items = idx[first]
          if items then
          for k = 1, #items do
            local item = items[k]
            local chars = item.chars
            local okall = true
            for i = 2, n do
              local oki = false
              for _, vb in ipairs(base_variants(sylls[i].base)) do
                if char_has(d, chars[i], vb, sylls[i].tone) then oki = true; break end
              end
              if not oki then okall = false; break end
            end
            if okall and not seen[item.ph] then
              seen[item.ph] = true
              local pres, coms = {}, {}
              for i = 1, n do
                local ch = chars[i]
                local rs = d.readings[ch] or {}
                local hit = nil
                for _, vb in ipairs(base_variants(sylls[i].base)) do
                  for _, r in ipairs(rs) do
                    if r.base == vb and (sylls[i].tone == 0 or r.tone == sylls[i].tone) then hit = r; break end
                  end
                  if hit then break end
                end
                local pre = hit and hit.pre or sylls[i].base
                pres[#pres + 1] = pre
                coms[#coms + 1] = hit and (pre .. hit.tone) or pre
              end
              out[#out + 1] = {
                ph = item.ph,
                pre = table.concat(pres, ''),
                com = table.concat(coms, ' '),
                score = item.score or 0,
              }
            end
          end
          end
        end
      end
    end
  end
  -- 候選詞排序：完全按詞頻分數（不以聲調排序）；分數相同時按字形排序
  table.sort(out, function(a, b)
    if a.score ~= b.score then return a.score > b.score end
    return a.ph < b.ph
  end)
  for i = 1, #out do
    local it = out[i]
    local c = Candidate('xiru_phrase', seg.start, seg._end, it.ph, it.com)
    c.preedit = it.pre
    yield(c)
  end
end

return M
