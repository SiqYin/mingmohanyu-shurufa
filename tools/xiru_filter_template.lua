-- lua/xiru.lua —— 明末漢語拼音輸入法（西儒耳目資音系）預編輯過濾器
-- 由 tools/build_dict.py 由 tools/xiru_filter_template.lua 與字音表生成，勿手改。
--
-- 功能：
--   1. 正常輸入時：把預編輯碼改寫為預設候選的正確西儒拼音寫法
--      （保留 û、î、é 等變體字母，不顯示聲調數字）。
--      例：敲 chun，預設候選「唇」→ 預編輯碼顯示 chûn。
--   2. 普通話反查（x 起頭）時：把候選註釋中的西儒碼改寫為西儒拼音寫法。
local M = {}

local RAW = [==[
@@DATA@@
]==]

local MAP = {}
for line in RAW:gmatch('[^\n]+') do
  local ch, ascii, disp = line:match('^(.-)|(.-)|(.-)$')
  if ch and ascii and ch ~= '' and ascii ~= '' then
    MAP[ch .. '|' .. ascii] = disp
  end
end

local function clean_code(code)
  code = (code or ''):lower():gsub('[^a-z0-9]', '')
  return code
end

local function strip_tone(code)
  return (code:gsub('%d+$', ''))
end

-- 以「漢字 + 字母碼（可帶調號數字）」查正確寫法
local function map_word(text, code)
  if not text or text == '' or not code or code == '' then return nil end
  local c = clean_code(code)
  if c == '' then return nil end
  local key = text .. '|' .. c
  if MAP[key] then return MAP[key] end
  local bare = strip_tone(c)
  if MAP[text .. '|' .. bare] then return MAP[text .. '|' .. bare] end
  return nil
end

-- 計算字串的 Unicode 字元數（純位元組模式，不依賴 Lua 5.3+ 的 utf8 庫，兼容 Trime／LuaJIT）
local function nchars(s)
  local n = 0
  for _ in (s or ''):gmatch('[%z\1-\127\194-\244][\128-\191]*') do
    n = n + 1
  end
  return n
end

-- 將註釋中的一個或多個字母碼改寫為西儒拼音寫法
local function map_comment(text, comment)
  if not comment or comment == '' then return nil end
  local out = {}
  local changed = false
  for tok in comment:gmatch('[^%s,，;；/]+') do
    local d = map_word(text, tok)
    if d then
      out[#out + 1] = d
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
  local is_reverse = inp:match('^x') ~= nil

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
      -- 普通話反查：只改寫註釋，不動普通話預編輯碼
      local mc = map_comment(text, comment)
      if mc then new_comment = mc end
    else
      local nchar = nchars(text)
      if nchar == 1 then
        local d = nil
        if comment ~= '' then
          local first = comment:match('^[^%s,，;；/]+')
          if first then d = map_word(text, first) end
        end
        if not d and preedit ~= '' then
          d = map_word(text, preedit)
        end
        if d then
          new_preedit = d
          if comment ~= '' then new_comment = d end
        end
      else
        -- 多字候選：嘗試逐字取得音節碼，拼出完整西儒拼音
        local ok_s, sent = pcall(function() return genuine:to_sentence() end)
        if ok_s and sent then
          local ok_e, comps = pcall(function() return sent.entrys end)
          if ok_e and type(comps) == 'table' and #comps > 0 then
            local parts = {}
            local all = true
            for _, comp in ipairs(comps) do
              local ok_t, ctext = pcall(function() return comp.text end)
              local ok_p, cpre = pcall(function() return comp.preedit end)
              local d = map_word(ok_t and ctext or '', ok_p and cpre or '')
              if d then
                parts[#parts + 1] = d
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

-- 普通話拼音反查（x 前綴）：資料內嵌於 lua/xiru_fancha.lua，按需載入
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
  local suffix = (input or ''):lower():gsub("'", ''):gsub('^x', '')
  if suffix == '' then return end
  local list = fancha_map()[suffix]
  if not list then return end
  for _, item in ipairs(list) do
    yield(Candidate('xiru_fancha', seg.start, seg._end, item.ch, item.comment))
  end
end

return M
