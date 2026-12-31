-- Fills the pages of book.tex. It places one unit (a Hebrew phrase, its elucidation and its new
-- footnotes) at a time, typesets the whole candidate page into a box and measures it; if it is
-- taller than \textheight, it undoes the unit and starts a new page with it. A footnote stays on the
-- page of its first marker; a diagram that does not fit moves to a later page. Each chapter starts a new
-- page. TeX does the line breaking, hyphenation and columns.
--
-- book.tex loads this file before the front matter: every page of the chapters is planned and set into
-- a box first, so that the contents can give each chapter's page. maccabees.ship() sends the pages out
-- after the front matter. maccabees.mark() and mpage() keep the pages of the front and back matter for
-- the contents (build/pagemarks.lua, from the last run).

maccabees = maccabees or {}
local M = maccabees
local D = dofile("build/units.lua")
local TB = luatexbase.registernumber("trialbox")
local PB = luatexbase.registernumber("pagebox")
local TH = tex.dimen.textheight

local function page_tex(pg, final)
  local s = { "\\setbox", TB, "=\\vbox", final and " to\\textheight" or "", "{\\pagesetup " }
  if pg.first then
    local c = D.chapters[pg.ch]
    s[#s + 1] = "\\chdest{c." .. pg.ch .. "}\\opener{" .. c.he .. "}{" .. c.en .. "}"
  end
  local heb, elu = {}, {}
  local hebpar, elupar = false, false
  for _, i in ipairs(pg.units) do
    local u = D.units[i]
    if u.t == "u" then
      if u.sec and hebpar then heb[#heb + 1] = "\\par " end
      hebpar = true
      heb[#heb + 1] = u.he .. " "
      if u.sec then elu[#elu + 1] = "\\par\\indent "
      elseif not elupar then elu[#elu + 1] = "\\par\\noindent " end
      elupar = true
      elu[#elu + 1] = u.en .. " "
    else -- a section introduction
      elu[#elu + 1] = "\\elintro{" .. u.dest .. "}{" .. u.en .. "}"
      elupar = false
    end
  end
  if #heb > 0 then s[#s + 1] = "\\hebblock{" .. table.concat(heb) .. "}" end
  s[#s + 1] = "\\elublock{" .. table.concat(elu) .. "}"
  if final then s[#s + 1] = "\\vfill " end
  if #pg.items > 0 then
    local f = {}
    for _, it in ipairs(pg.items) do
      if it.fn then  -- the note's place (n.<chapter>.<number>), for the links to it, goes with its number
        local n = D.fns[it.fn].n
        f[#f + 1] = "\\fnitem{\\vdest{n." .. it.fn // 1000 .. "." .. n .. "}" .. n .. "}{" .. D.fns[it.fn].tex .. "}"
      else f[#f + 1] = D.figs[it.fig] end
    end
    s[#s + 1] = "\\fnblock{" .. table.concat(f) .. "}"
  end
  s[#s + 1] = "\\kern0pt}"
  return table.concat(s)
end

local function measure(pg)
  tex.runtoks(function() tex.sprint(page_tex(pg, false)) end)
  local b = tex.box[TB]
  return b.height + b.depth
end

local pages, placed, pending = {}, {}, {}
local function newpage(first, ch) return { first = first, ch = ch, units = {}, items = {} } end

local function try_figs(pg)
  while #pending > 0 do
    table.insert(pg.items, { fig = pending[1] })
    if #pg.units > 0 and measure(pg) > TH then table.remove(pg.items); return end
    table.remove(pending, 1)
  end
end

local function place(pg, i, force)
  local u = D.units[i]
  local nitems, newF, deferred = #pg.items, {}, {}
  table.insert(pg.units, i)
  for _, n in ipairs(u.fns) do
    if not placed[n] then
      placed[n] = true
      newF[#newF + 1] = n
      table.insert(pg.items, { fn = n })
    end
  end
  for _, n in ipairs(newF) do
    if D.figs[n] then
      table.insert(pg.items, { fig = n })
      if not force and measure(pg) > TH then table.remove(pg.items); deferred[#deferred + 1] = n end
    end
  end
  if not force and measure(pg) > TH then
    table.remove(pg.units)
    for k = #pg.items, nitems + 1, -1 do table.remove(pg.items, k) end
    for _, n in ipairs(newF) do placed[n] = nil end
    return false
  end
  for _, n in ipairs(deferred) do pending[#pending + 1] = n end
  return true
end

local function finish(pg, last)
  local gap = (TH - measure(pg)) / 65536   -- unused height on the page, in pt (reported below)
  texio.write_nl("term and log", string.format("[paginate] page %d (chapter %d): %.1fpt unused%s",
    #pages + 1, pg.ch, gap, last and ", end of chapter" or ""))
  tex.runtoks(function() tex.sprint(page_tex(pg, true)) end)
  pages[#pages + 1] = { box = node.copy(tex.box[TB]), ch = pg.ch, first = pg.first }
end

-- Take back everything placed on pg since the snapshot s (units, footnotes, deferred diagrams).
local function snapshot(pg) return { nu = #pg.units, ni = #pg.items, np = #pending } end
local function restore(pg, s)
  for k = #pg.units, s.nu + 1, -1 do table.remove(pg.units, k) end
  for k = #pg.items, s.ni + 1, -1 do
    if pg.items[k].fn then placed[pg.items[k].fn] = nil end
    table.remove(pg.items, k)
  end
  for k = #pending, s.np + 1, -1 do table.remove(pending, k) end
end

-- A section introduction should not end a page without any of the text it introduces. If it and
-- the unit after it don't both fit, the introduction moves to the next page, unless that would leave
-- more than KEEP unused here; then it stays, as any other unit would.
local KEEP = 30 * 65536
local cur = newpage(true, D.units[1].ch)
local i = 1
while i <= #D.units do
  if D.units[i].ch ~= cur.ch then
    -- A new chapter: set any diagrams still waiting, then start the chapter on a new page.
    while #pending > 0 do
      try_figs(cur)
      if #pending > 0 then finish(cur); cur = newpage(false, cur.ch); try_figs(cur) end
    end
    finish(cur, true); cur = newpage(true, D.units[i].ch)
  end
  try_figs(cur)
  if D.units[i].t == "intro" and i < #D.units and D.units[i + 1].ch == cur.ch and #cur.units > 0 then
    local s = snapshot(cur)
    if place(cur, i, false) and place(cur, i + 1, false) then
      i = i + 2
    else
      restore(cur, s)
      if TH - measure(cur) <= KEEP or not place(cur, i, false) then
        finish(cur); cur = newpage(false, cur.ch)
      else
        i = i + 1
      end
    end
  elseif place(cur, i, #cur.units == 0) then
    i = i + 1
  else
    finish(cur); cur = newpage(false, cur.ch); try_figs(cur); place(cur, i, true); i = i + 1
  end
end
while #pending > 0 do
  try_figs(cur)
  if #pending > 0 then finish(cur); cur = newpage(false, cur.ch); try_figs(cur) end
end
finish(cur, true)

texio.write_nl("term and log", "[paginate] " .. #pages .. " pages")

-- The page on which chapter c opens; chapter 1 opens on page 1.
function M.chpage(c)
  for i, p in ipairs(pages) do
    if p.first and p.ch == c then return tostring(i) end
  end
  return "?"
end

local shipping = false
function M.put(i) tex.box[PB] = pages[i].box end
function M.ship()
  shipping = true
  -- The PDF's page labels follow the printed numbers: roman for the front matter, then 1, 2, ...
  local front = status.total_pages
  tex.sprint("\\pdfextension catalog{/PageLabels<</Nums[0<</S/r>>" .. front .. "<</S/D>>]>>/PageMode/UseOutlines}")
  for i = 1, #pages do  -- a chapter's first page has no running head
    tex.sprint((pages[i].first and "\\thispagestyle{empty}" or "") .. "\\setchap{" ..
      D.chapters[pages[i].ch].he .. "}\\directlua{maccabees.put(" .. i .. ")}\\box\\pagebox\\newpage")
  end
end

-- The front matter's pages (roman) are kept as numbers; the back matter's as their distance from the last
-- page of the chapters, which changes only when the back matter does.
local MARKS = "build/pagemarks.lua"
local ok, last = pcall(dofile, MARKS)
local old, new = ok and type(last) == "table" and last or {}, {}
local function roman(n)
  local out = ""
  for _, p in ipairs({ { 10, "x" }, { 9, "ix" }, { 5, "v" }, { 4, "iv" }, { 1, "i" } }) do
    while n >= p[1] do out, n = out .. p[2], n - p[1] end
  end
  return out
end
function M.mpage(key)
  local m = old[key]
  if not m then return "?" end
  return m.n and roman(m.n) or tostring(#pages + m.off)
end
function M.mark(key, page)  -- called as the page is shipped out (\latelua)
  local m = shipping and { off = page - #pages } or { n = page }
  local o = old[key]
  if not o or o.n ~= m.n or o.off ~= m.off then
    texio.write_nl("term and log", "[contents] the page of " .. key .. " has changed: run LuaLaTeX again")
  end
  new[key] = m
  local f = io.open(MARKS, "w")
  f:write("return {\n")
  for k, v in pairs(new) do
    f:write(string.format("  [%q] = {%s = %d},\n", k, v.n and "n" or "off", v.n or v.off))
  end
  f:write("}\n")
  f:close()
end
