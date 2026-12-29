-- Fills the pages of book.tex. It places one unit (a Hebrew phrase, its elucidation and its new
-- footnotes) at a time, typesets the whole candidate page into a box and measures it; if it is
-- taller than \textheight, it undoes the unit and starts a new page with it. A footnote stays on the
-- page of its first marker; a diagram that does not fit moves to a later page. Each chapter starts a new
-- page. TeX does the line breaking, hyphenation and columns.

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
    s[#s + 1] = "\\opener{" .. c.he .. "}{" .. c.en .. "}"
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
    elseif u.t == "intro" then
      elu[#elu + 1] = "\\elintro{" .. u.en .. "}"
      elupar = false
    else
      elu[#elu + 1] = "\\colophon{" .. u.en .. "}"
      elupar = false
    end
  end
  if #heb > 0 then s[#s + 1] = "\\hebblock{" .. table.concat(heb) .. "}" end
  s[#s + 1] = "\\elublock{" .. table.concat(elu) .. "}"
  if final then s[#s + 1] = "\\vfill " end
  if #pg.items > 0 then
    local f = {}
    for _, it in ipairs(pg.items) do
      if it.fn then f[#f + 1] = "\\fnitem{" .. D.fns[it.fn].n .. "}{" .. D.fns[it.fn].tex .. "}"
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

function M.put(i) tex.box[PB] = pages[i].box end
texio.write_nl("term and log", "[paginate] " .. #pages .. " pages")
for i = 1, #pages do  -- a chapter's first page has no running head
  tex.sprint((pages[i].first and "\\thispagestyle{empty}" or "") .. "\\setchap{" ..
    D.chapters[pages[i].ch].he .. "}\\directlua{maccabees.put(" .. i .. ")}\\box\\pagebox\\newpage")
end
