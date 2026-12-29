# Notes for agents working on this repo

Read `README.md` first for what the project is and how to build it. This file covers what the
README doesn't: the owner's expectations, the rules that keep the edition honest, and the
pitfalls already hit.

## What the owner wants

- **The deliverable is a PDF** that closely copies the page structure of an ArtScroll elucidated
  edition (Schottenstein style). It is not a web page and not a Claude artifact. Don't publish
  artifacts for this project.
- **One PDF in the repo:** `I Maccabees 1 - elucidated.pdf`, the finished book, typeset with
  LuaLaTeX. Everything else in the repo is source or scripts. Don't commit other PDFs, previews or
  build output. (An earlier version laid the pages out in Chrome; the owner chose LaTeX for its
  better line breaking and fuller pages, and that version was removed.)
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
- Words the Hebrew has and Brenton lacks go in `[brackets]` in regular type. Other glosses are
  plain text, such as "i.e., Alexander the Great". Never put your own words in bold.
- **Mark your own work as yours.** Footnote 1 and the closing "Sources" paragraph tell the reader
  that the notes, introductions and diagrams were written for this edition. Keep both, and keep the
  CC BY-SA attribution for the English.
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

## Where the content lives: `content.py`

| Name | Holds |
|------|-------|
| `SECTIONS` | Verse ranges. Each section begins a new paragraph and gets a large bold first word in the Hebrew. |
| `INTROS` | One bracketed introduction per section; the first is the chapter introduction. |
| `A` | Verse number → list of `(Hebrew phrase, English markup)` units, in Hebrew order. A unit is the smallest piece the paginator will move. |
| `FN` | Footnote text by key. Cite a note in the markup with `{fn:key}`; numbers are assigned in order of first citation. Write `{ref:key}` inside a note to print another note's number. |
| `FIGS` | Diagrams attached to a footnote key, written in LaTeX (a `tabular` and a TikZ picture). They are placed separately from the note's text, so a diagram can move to the next page. |
| `END` | The closing sources paragraph. |

English markup: `«...»` is bold Brenton text, `{fn:key}` is a footnote marker, `%H%` is HASHEM.
Everything else is escaped as plain text. Notes (`FN`, `INTROS`, `END`) use a small HTML subset:
`<i>`, `<b>` and `<span lang="he" dir="rtl">` (from `he()`). `make_tex.py` converts exactly these
and stops on any other tag, so add a conversion there before you use a new one.

## How the book is built

`python build.py` runs everything (not with `-I`: its last step, `preview.py`, needs Playwright):

1. `fetch_fonts.py`, if `fonts/` is missing: Frank Ruhl Libre and STIX Two Text as static TTFs.
2. `make_tex.py`: runs the text checks and turns each unit into two LaTeX strings, its Hebrew for
   the top block and its elucidation. It writes them, with the notes and diagrams, to
   `build/units.lua`. Then `check_quotes.py` checks the notes' Hebrew quotations against `data/`
   and `sources/`.
3. `lualatex book.tex`. `book.tex` sets up the fonts, sizes, running heads, title page and page
   blocks, then runs `paginate.lua`. That places one unit at a time: it appends the unit's Hebrew
   phrase to the top block, its elucidation to the middle and its new footnotes to the bottom,
   typesets the whole candidate page into a box with `tex.runtoks`, and compares its height with
   `\textheight`. If the page is too tall, the unit is taken back and starts the next page. A
   footnote always stays on the page of its first marker; only diagrams move to a later page. A
   section introduction is kept with the unit after it, so that it doesn't end a page alone, unless
   moving it would leave more than 30pt unused. The
   footnotes are set in one column, then split into two columns of nearly equal height with
   `\vsplit`.
4. The PDF is copied to `I Maccabees 1 - elucidated.pdf`, the only PDF in the repo, and
   `preview.py` renders its pages to `build/pages/pNN.png`.

## Checking your work

1. Run `python build.py`. The only `CHECK:` line should be the known "And" in verse 10. There
   should be no `QUOTE:`, `Overfull` or `font shape missing` lines.
2. It prints the unused height on each page. More than about 30pt on any page but the last means
   something needs fixing: usually a long footnote, or a diagram that should move on.
3. **Look at the previews** in `build/pages/` with the Read tool: at least the title page, the
   opener, any page with a diagram, and the last page. Check for overlapping labels in diagrams,
   and for Hebrew and English running into each other. For detail, render larger:
   `python preview.py "I Maccabees 1 - elucidated.pdf" build/zoom 3`.
4. Commit the rebuilt PDF together with the source changes.

## Pitfalls already hit

- Run `make_tex.py`, `fetch_texts.py` and `fetch_fonts.py` with `python -I`, since they read
  downloaded files; `build.py` does this for you. Don't use `-I` for `build.py` or `preview.py`:
  Playwright is installed in the user site-packages, which `-I` hides.
- `paginate.lua` passes each page to TeX as a single line. A `%` in any string comments out the
  rest of the page, and TeX fails with "File ended while scanning use of \fnblock".
  `make_tex.py` joins each diagram into one line and drops its `%` line endings, and an assert
  guards this. Don't put a literal `%` in a diagram.
- The fonts are static TTFs without small caps. `\textsc` falls back to upright type and logs
  "Font shape ... /m/sc undefined". Use `\fakesc{...}` (capitals at 80%) instead.
- Every measurement typesets the page again, so each warning appears many times in the log. Count
  distinct warnings, not lines. Some Underfull warnings for the narrow footnote columns and the
  table are expected. Overfull lines are not: fix them.
- In `book.tex`, a size change for a line must end with its own `\par` inside the group, as in
  `{\fontsize{54}{60}\selectfont ...\par}`. Otherwise the line keeps the surrounding line spacing,
  and big type overlaps the line above.
- The `article` class in `twoside` mode doesn't reset the page number after the title page;
  `book.tex` sets it to 1 so that the chapter opens on a right-hand page 1.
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
- The Sefaria "merged" English splits verse 1 mid-sentence ("…the Makedonian, son" / "of
  Philippos…"). Align by sense across the two verses, as `A[1]` and `A[2]` do.

## Adding another chapter

`texts.load_texts` currently reads chapter index `[0]` and asserts that there are 62 verses. To
add chapter N:

1. Generalize `load()` and `load_texts()` to take the chapter number and drop the hard-coded 62.
2. Write `SECTIONS`, `INTROS`, `A` and `FN` for that chapter, in their own module or file.
3. Change the chapter's Hebrew ordinal, for example "פרק שני", and its English name in
   `book.tex`: `\chaptitle` (running head), `\opener` and the title page.
4. Get the build checks to pass, then look at the previews.
5. Decide with the owner whether each chapter gets its own PDF or the chapters share one book.

Keep each chapter's content separate, so that the checks can confirm every verse.
