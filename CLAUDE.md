# Notes for agents working on this repo

Read `README.md` first for what the project is and how to build it. This file covers what the
README doesn't: the owner's expectations, the rules that keep the edition honest, and the
pitfalls already hit.

## What the owner wants

- **The deliverable is a PDF** that closely copies the page structure of an ArtScroll elucidated
  edition (Schottenstein style). It is not a web page and not a Claude artifact. Don't publish
  artifacts for this project.
- **One PDF in the repo:** `I Maccabees - elucidated.pdf`, the book, typeset with LuaLaTeX. It holds
  all sixteen chapters, each starting on a new page. Everything else in the repo is source
  or scripts. Don't commit other PDFs, previews or build output. (An earlier version laid the pages
  out in Chrome; the owner chose LaTeX for its better line breaking and fuller pages, and that
  version was removed.)
- **The owner wants every chapter done, one commit per chapter,** pushed to GitHub after each
  (`git push origin main`): the chapter's content, any new sources, and the rebuilt PDF together.
- The reference layout, from the owner's sample scans:
  - The running head: page number and an ornament with the Hebrew book title, and the section title.
  - Vocalized Hebrew at the top, containing exactly the phrases elucidated on that page.
  - A rule.
  - The elucidation: Hebrew phrase, "—", the literal translation in bold, explanation in regular type.
  - Bracketed section introductions.
  - A rule, then two-column footnotes with Hebrew quotations and the occasional boxed diagram.
  - An earlier sample, Mishnah with Yad Avraham, also had a Rashi-script commentary band and
    centered section numbers.
  - Match these closely; don't add a design of your own.
- **No ArtScroll name, logo or publisher marks** anywhere in the output. Copy the structure, not the
  brand.
- Use Ashkenazi transliteration in the notes, as ArtScroll does: *Devarim*, *Shemos*, *Beis
  HaMikdash*, *Kohen Gadol*, *bris*, *Shabbos*. Write God's name as `%H%` in the alignment
  markup; it prints as HASHEM in small caps.

## Rules for the text

- **Never alter the source texts.** The Hebrew phrases of each verse, joined with single spaces,
  must equal Fränkel's verse exactly, after the normalization in `clean_he`: maqaf for hyphens,
  geresh for apostrophes, and an em dash for " - ". `texts.check` checks this on every build.
- **Bold text must be Brenton's words, verbatim.** Write it as `«...»` in the alignment. Chunks may
  be reordered within a section, so a chunk may come from another verse of the same section.
  The check confirms that every chunk occurs in that section's English, and lists any Brenton words
  left over. Leave only trivial words unused, such as the one "And" in verse 10, and say which ones.
- **Bold only what the Hebrew phrase says.** As in an elucidated edition, bold is the translation of
  the words printed above it. Brenton translates the Greek and Fränkel translated it again, so Brenton
  often has words the Hebrew phrase lacks: a name where the Hebrew has only a verb ("And after that
  Antiochus had smitten Egypt" for ויהי אחרי שובו מהכות את מצרים), a title ("king Demetrius"), "that
  day", "almost all", a whole clause. Mark these `‹...›`, inside a bold chunk or alone: they print in
  regular type and the check still holds them to Brenton's text. A synonym or a looser rendering of the
  same words stays bold. Where Brenton says something else, translate the Hebrew in brackets and set
  Brenton's words in `‹...›` after it. Where the two name a different place or number, write
  `«...unto» [Chetzron] (‹Gazera›)`; note 1 of chapter 1 explains the parentheses.
- Words the Hebrew has and Brenton lacks go in `[brackets]` in regular type. Other glosses are
  plain text, such as "i.e., Alexander the Great". Never put your own words in bold.
- **Mark your own work as yours.** Footnote 1 of chapter 1, the notice on the back of the title page,
  the Preface and the Sources at the end tell the reader that the elucidation, notes, introductions
  and diagrams were written for this edition. Keep them, and keep the CC BY-SA attribution for the
  English.
- **Facts in the notes must be right.** Cite only references you are sure of (book, chapter, verse;
  Talmud page). When unsure, cut the claim rather than hedge it. Quote Hebrew unvocalized unless you
  are certain of the vowels; the main text has no vowels either.
- **Check notes against the source library, not memory.** Every quotation and citation in a note
  should be confirmed in `sources/` (see the next section) or in `data/`. Some claims made from memory
  in the first draft turned out wrong when checked: the Talmud never uses the phrase מנין שטרות, Rashi
  reads Daniel 11:21 onward as Rome rather than Antiochus, and the Talmud's mother and seven sons are
  set under Rome.

## The source library: `sources/`

`sources/` holds the texts the notes draw on, so that they can be quoted and checked rather than
recalled: the Greek of I and II Maccabees (Rahlfs), Kahana's Hebrew translation of I Maccabees,
Fränkel's II Maccabees, Josephus (*Antiquities* 11.8, 12, 13; *War* 1.1-2; *Against Apion* 2.7-8),
Daniel 8, 9, 11 and 12 with Rashi on 11, every other verse the chapter 1 notes cite, Mishnah, Tosefta,
Yerushalmi and Bavli passages (Chanukah, Alexander, the Seleucid era, Bilgah, the Altar stones, the
breaches in the soreg, the decrees), Midrash Rabbah, Seder Olam, Megillas Taanis, Megillas Antiochus,
the Rambam's Hilchos Chanukah and Al HaNissim. **Read `sources/README.md` before writing or revising
notes**: it lists each file, the verses of I Maccabees it bears on, what it says, and its license.

- **Use it for every chapter.** Before annotating a verse, look up the files that bear on it, and
  look for parallels the notes don't use yet. Josephus and II Maccabees often add a detail or tell
  the same event differently; the Talmud and Midrash preserve how the Sages remembered it.
- **Get more from Sefaria first** (its API is easy and most texts are there), then Wikisource. To add
  a source, add an entry to `CATALOGUE` in `fetch_sources.py` (path, Sefaria refs, preferred versions,
  the verses it bears on, a one-line description) and run `python -I fetch_sources.py <path>`. Each
  later chapter will need its own passages: Josephus and II Maccabees are already whole, but add the
  rabbinic passages for that chapter.
- `check_quotes.py`, run by `build.py`, looks for every Hebrew quotation in the notes in `data/` and
  `sources/`, ignoring vowels and punctuation (a quotation may drop a one-letter prefix such as ש).
  It prints `QUOTE:` for any it can't find. Hebrew used as a term rather than a quotation goes in
  its `TERMS`.
- **Verse numbers.** The book, `data/` and cross-references to other chapters of I Maccabees use
  Sefaria's numbering, which differs from the standard numbering throughout (standard 4:58 is
  Sefaria's 4:56); `sources/README.md` maps chapter 1. Cite II Maccabees by the standard numbering,
  checked in the Greek file: Fränkel's II Maccabees is numbered differently. Cite Josephus by
  Whiston's book.chapter.section, as Sefaria does (*Antiquities* 12.5.4).
- **Say what kind of source it is.** Megillas Antiochus and the scholion of Megillas Taanis are late
  and legendary; where the Talmud and the historians differ (Rashi on Daniel 11, Josephus's dating of
  the plunder), say so.
- **Licenses.** Quote freely from public domain, CC0, CC BY and CC BY-SA texts. CC BY-NC versions
  (the Davidson Talmud English, the Touger Rambam, the Torat Emet Midrash Rabbah) are for study only:
  translate quotations yourself. The ancient texts themselves are not under copyright.

## Where the content lives: `chapters/`

Each chapter is a module, `chapters/ch01.py`, `chapters/ch02.py`, ..., found by `chapters.load()`.
`content.py` loads them all as `CHAPTERS`, with the front and back matter (next section). A chapter
module defines:

| Name | Holds |
|------|-------|
| `SECTIONS` | Verse ranges. Each section begins a new paragraph and gets a large bold first word in the Hebrew. |
| `INTROS` | One bracketed introduction per section; the first is the chapter introduction. |
| `A` | Verse number → list of `(Hebrew phrase, English markup)` units, in Hebrew order. A unit is the smallest piece the paginator will move. |
| `FN` | Footnote text by key. Keys belong to the chapter, and notes are numbered from 1 in each chapter. Cite a note in the markup with `{fn:key}`; numbers are assigned in order of first citation. Write `{ref:key}` inside a note to print another note's number. |
| `FIGS` | Diagrams attached to a footnote key, written in LaTeX (a `tabular` and a TikZ picture). They are placed separately from the note's text, so a diagram can move to the next page. |

English markup: `«...»` is bold Brenton text, `‹...›` (inside `«»` or alone) is Brenton text in regular
type, for words the Hebrew phrase lacks, `{fn:key}` is a footnote marker, `%H%` is HASHEM (in
notes too). Everything else is escaped as plain text. Notes (`FN`, `INTROS`, and the front and back
matter) use a small HTML subset:
`<i>`, `<b>`, `<span lang="he" dir="rtl">` (from `he()`) and `<a href="...">`. `make_tex.py` converts
exactly these and stops on any other tag, so add a conversion there before you use a new one.

`chapters/__init__.py` also holds `SUMMARY`, the line on each chapter that the contents prints under
its title. Keep it to what the chapter's introduction says, and short enough for one line.

## The front and back matter: `preface.py`, `backmatter.py`

- `preface.py`: `NOTICE`, the paragraphs on the back of the title page (texts, licenses, fonts), and
  `PREFACE`, a list of `("h", heading)` and `("p", paragraph)` items: what the book is, why this
  edition, the two texts and their limits, how to read a page, names and numbering, the notes.
- `backmatter.py`: `SOURCES`, the same kind of list plus `("e", entry)` items with a hanging indent
  (the texts of the edition, every work the notes cite, licenses), and `GLOSSARY`, a list of
  `(heading, intro, [(term, definition)])` sections set in two columns: terms, months, books of
  Scripture, persons, places.
- **Keep them in step with the chapters.** A note that cites a work, tractate or commentary not yet
  in `SOURCES`, or uses a term or name not yet in `GLOSSARY`, needs an entry there too. The same rule
  for facts applies: each claim in the Preface has a comment saying where it was checked.
- The English is, in all but a few verses, the King James Version of 1611; Brenton's Apocrypha of 1851
  were largely an adaptation of it (the introduction to ebible.org's Updated Brenton says so).
  Compared with Wikisource's "Bible (King James)/1 Maccabees", 875 of its 954 verses agree word for
  word, and most of the rest differ in a spelling. The real revisions are at 1:1-3, 2:57 and a handful of others. The Preface
  and Sources say so; they still call it "the version that Sefaria publishes as Brenton's Septuagint",
  which is how Sefaria labels it.
- The front matter has roman page numbers (title page i, notice ii, contents iii, Preface from v), and
  chapter 1 opens on page 1, a right-hand page; `\clearblank` adds a blank page before the Preface and
  before chapter 1 when needed, so that each opens on a right-hand page. These pages, and Sources and
  the Glossary after the last chapter, are set by LaTeX's own page breaking, not by `paginate.lua`.
  The macros (`matter`, `\mhead`, `\mentry`, `\ghead`, `glosslist`, `\gloss`, `\tocchap`) are in
  `book.tex`; `make_tex.py` writes `build/front.tex` and `build/back.tex`.

## Links: `links.py`

The PDF is made to be read on screen too. Its citations are links, and so are the contents, the note
numbers in the elucidation and `{ref:key}`. It has bookmarks (the chapters and their sections, and the
headings of the Preface and back matter) and page labels that match the printed numbers. A link's text is
set in dark blue (`linkcolor` in `book.tex`), so that a reader can see it on screen; the contents stays black,
and no link has a border (Chrome's viewer doesn't draw borders, so an underline drawn as one isn't seen
there). The color is a `luacolor` attribute, which adds no node to the line and so doesn't change the line
breaks; don't color the links any other way.

- `links.py` finds the citations in the notes, introductions, Preface, Sources and Glossary, and
  `make_tex.py` wraps each in `<a href>`. A reference to this book (`4:56`, `v. 12`, `vv. 3–9`, `ch. 8`,
  `chs. 10–11`) links to that verse or chapter. A reference to another work (`<i>Daniel</i> 11:31`,
  `<i>Shabbos</i> 21b`, Mishnah `<i>Middos</i> 2:3`, `<i>Antiquities</i> 12.5.4`) links to Sefaria. Write
  citations in these forms and the links follow. A name that isn't in its tables (`SCRIPTURE`,
  `TRACTATES`, `OTHER`, `WORKS`) gets no link: add it there, with Sefaria's title.
- A bare reference (`11:28`, `9a`, `12.6.2`) belongs to the work cited or named just before it in the
  same sentence. Otherwise a chapter and verse belongs to this book, and `v. 12` always belongs to this
  chapter. Where that rule is wrong, add the reference to `OVERRIDE`, keyed by the note (`"4:sea"`); for the
  Preface use `"preface"`, since its paragraphs are numbered and the numbers move. After writing or revising
  a note, run `python -I links.py`, which lists each citation and where it links, and read the lines for
  that note. It also reports an `OVERRIDE` that no longer matches anything. Then run
  `python -I links.py --check`, which asks Sefaria whether each reference exists. All 569 did when this was
  written.
- *II Maccabees* links to the chapter only: Sefaria has Fränkel's text, whose verse numbers are not the
  standard ones the notes cite. Sources says so.
- Places are named `v.C.V` (a verse), `c.C` (a chapter's opener), `s.C.I` (a section's introduction),
  `n.C.N` (a note), and `contents`, `preface`, `sources` and `glossary`, with their headings as
  `preface.3` and `glossary.2`. Links written by hand in `preface.py` and `backmatter.py` use these names
  (`<a href="#sources">`).
- A verse's place is inside its superscript number, and a note mark's link is inside its superscript, so
  that the links don't change the line breaks. Keep it so: a link or place put between the words of
  the elucidation can change the hyphenation, and with it the page.

## How the book is built

`python build.py` runs everything (not with `-I`: its last step, `preview.py`, needs Playwright).
`python build.py --chapters 2` (or `2-4`) builds only those chapters into `build/book.pdf`, for a
quick look while writing one; it leaves the book's PDF alone. The full book takes a few minutes.

1. `fetch_fonts.py`, if `fonts/` is missing: Frank Ruhl Libre and STIX Two Text as static TTFs.
2. `make_tex.py`: runs the text checks and turns each unit into two LaTeX strings, its Hebrew for
   the top block and its elucidation, with the citations made links. It writes them, with the notes
   and diagrams, to `build/units.lua`. It writes the front matter (bookmarks, notice, contents,
   Preface) to `build/front.tex` and the back matter to `build/back.tex`. Then `check_quotes.py`
   checks the Hebrew quotations of the notes, Preface, Sources and Glossary against `data/` and
   `sources/`.
3. `lualatex book.tex`. `book.tex` sets up the fonts, sizes, running heads, title page and page
   blocks. It runs `paginate.lua` first, which plans every page of the chapters and sets each into a
   box before anything is printed, so that the contents can give the page each chapter opens on. Then
   it sets the front matter, sends out the chapters' pages (`maccabees.ship()`), and sets the back
   matter. The contents takes the pages of the Preface, Sources and Glossary from the last run
   (`build/pagemarks.lua`). When one of them has moved, the log says `[contents] ... run LuaLaTeX
   again`, and `build.py` runs it a second time. `paginate.lua` places one unit at a time: it appends the unit's Hebrew
   phrase to the top block, its elucidation to the middle and its new footnotes to the bottom,
   typesets the whole candidate page into a box with `tex.runtoks`, and compares its height with
   `\textheight`. If the page is too tall, the unit is taken back and starts the next page. A
   footnote always stays on the page of its first marker; only diagrams move to a later page. A
   section introduction is kept with the unit after it, so that it doesn't end a page alone, unless
   moving it would leave more than 30pt unused. Each chapter starts a new page, with its opener
   and no running head. The footnotes are set in one column, then split into two columns of nearly
   equal height with `\vsplit`; a diagram taller than half the notes makes its column the longer.
4. The PDF is copied to `I Maccabees - elucidated.pdf`, the only PDF in the repo, and
   `preview.py` renders its pages to `build/pages/pNNN.png` (p001 is the title page).

## Checking your work

1. Run `python build.py`. The only `CHECK:` line should be the known "And" in 1:10. There
   should be no `QUOTE:`, `Overfull` or `font shape missing` lines.
2. It prints the unused height on each page. More than about 30pt on any page but the last of a
   chapter means something needs fixing: usually a long footnote (shorten it, or move its marker),
   a diagram that should move on, or a long unit that could be split in two.
3. **Look at the previews** in `build/pages/` with the Read tool: at least the title page, the
   opener, any page with a diagram, and the last page. Check for overlapping labels in diagrams,
   and for Hebrew and English running into each other. For detail, render larger:
   `python preview.py "I Maccabees - elucidated.pdf" build/zoom 3 5-7` (pages 5 to 7).
4. Commit the rebuilt PDF together with the source changes.

## Pitfalls already hit

- Run `make_tex.py`, `fetch_texts.py` and `fetch_fonts.py` with `python -I`, since they read
  downloaded files; `build.py` does this for you. Don't use `-I` for `build.py` or `preview.py`:
  Playwright is installed in the user site-packages, which `-I` hides.
- In LuaTeX the PDF catalog is set with `\pdfextension catalog`, not `\pdfvariable catalog`; the second
  typesets its argument as text.
- `paginate.lua` passes each page to TeX as a single line. A `%` in any string comments out the
  rest of the page, and TeX fails with "File ended while scanning use of \fnblock".
  `make_tex.py` joins each diagram into one line and drops its `%` line endings, and an assert
  guards this. Don't put a literal `%` in a diagram.
- A note string that uses `{he(...)}` must be an f-string, including each continuation line that
  holds one. Otherwise the braces print literally, the Hebrew is set in the Latin font, and the log
  shows "Missing character: There is no ... in font STIXTwoText" (chapter 13's note on Megillas
  Taanis had this). Look for those lines in `build/book.log` after a build.
- The fonts are static TTFs without small caps. `\textsc` falls back to upright type and logs
  "Font shape ... /m/sc undefined". Use `\fakesc{...}` (capitals at 80%) instead.
- Every measurement typesets the page again, so each warning appears many times in the log. Count
  distinct warnings, not lines. Some Underfull warnings for the narrow footnote columns and the
  table are expected. Overfull lines are not: fix them.
- In `book.tex`, a size change for a line must end with its own `\par` inside the group, as in
  `{\fontsize{54}{60}\selectfont ...\par}`. Otherwise the line keeps the surrounding line spacing,
  and big type overlaps the line above.
- The `article` class in `twoside` mode doesn't reset the page number after the title page;
  `book.tex` sets it to 1 so that chapter 1 opens on a right-hand page 1.
- MiKTeX was installed per user with winget. A shell opened before the install doesn't have it on
  `PATH`, so `build.py` falls back to `%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64`.
- `preview.py` loads pdf.js from cdnjs, so it needs internet access.
- In the elucidation, a verse number comes before its Hebrew phrase in English order, so it
  prints to the left of the Hebrew, next to the phrase's last word. This is correct bidi, not a bug.
- Don't name a helper script after a standard-library module. A script called `inspect.py` broke
  Playwright's imports.
- The Windows console is cp1252. Printing Hebrew raises `UnicodeEncodeError`, so use
  `sys.stdout.reconfigure(encoding="utf-8")`, or don't print Hebrew.
- On Windows, `curl --data-urlencode` with Hebrew or Greek arguments sends mangled text (Wikisource
  answers "invalid or non-normalized data"). Build such URLs in Python with `urllib.parse.quote`, as
  `fetch_sources.py` does. Wikimedia also rate-limits bursts of API calls: fetch one page at a time.
- Sefaria's I Maccabees numbering is not the standard one (see "The source library"). A reference
  remembered from an English Bible will often be a verse or two off here: look it up in `data/`.
- The Sefaria "merged" English splits verses mid-sentence (1:1-2: "…the Makedonian, son" / "of
  Philippos…"). Align by sense across the two verses, as chapter 1's `A[1]` and `A[2]` do. Fränkel
  and Brenton also often say different things in a verse: chunks of Brenton may move to another
  verse of the same section, as in 2:6-7 and 2:21-23.
- The English is the version Sefaria calls "Brenton's Septuagint" (from Wikisource), except 2:57,
  which Sefaria's merged text takes from "Brenton's Septuagint -- updated". Sources says so. If a later
  chapter mixes versions too, say so there.
- Sefaria's merge left a stray verse number inside Brenton's text at 7:3 ("4"), 9:68 ("66") and
  13:7 ("8"). Leave it out of the bold chunks; `texts.check` ignores a leftover that is a bare number.
- Bold chunks must match Brenton exactly, punctuation included: put a comma that Brenton lacks
  outside the `«»`. Brenton uses curly apostrophes (`king’s`).

## Adding another chapter

1. Read the chapter in both texts side by side (`texts.load_texts(en, he, N)`), and the Greek in
   `sources/maccabees/1-maccabees-greek-rahlfs.json`.
2. Look up its parallels in `sources/` (Josephus, II Maccabees, the rabbinic texts) and fetch what's
   missing: a `verses-cited-in-chapter-N` entry for the Scripture the notes cite, and the rabbinic
   passages. Add the chapter's verse map (Sefaria to Rahlfs) to `README_TAIL` in `fetch_sources.py`.
3. Write `chapters/chNN.py`: `SECTIONS`, `INTROS`, `A`, `FN` and any `FIGS`. The chapter's Hebrew
   and English ordinals for the opener and running head are in `chapters/__init__.py`.
4. `python build.py --chapters N` until there are no `CHECK:` or `QUOTE:` lines and no page but the
   last has more than 30pt unused; look at the previews.
5. Build the whole book with `python build.py`, then commit and push.

All sixteen chapters are written; the steps above are for revising one. The title page names a chapter
range ("Chapters 1–2") only when the build holds fewer than all sixteen, as `--chapters` does; the PDF's
title says the same (`build/meta.tex`, written by `make_tex.py`).
