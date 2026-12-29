# Notes for agents working on this repo

Read `README.md` first for what the project is and how to build it. This file covers what the
README doesn't: the owner's expectations, the rules that keep the edition honest, and the
pitfalls already hit.

## What the owner wants

- **The deliverable is a PDF** that closely copies the page structure of an ArtScroll elucidated
  edition (Schottenstein style). It is not a web page and not a Claude artifact. Don't publish
  artifacts for this project.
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
  geresh for apostrophes, and an em dash for " - ". `texts.check` checks this, and both builds
  (`build.py` and `latex/make_tex.py`) run it.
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

## Where the content lives: `content.py`

| Name | Holds |
|------|-------|
| `SECTIONS` | Verse ranges. Each section begins a new paragraph and gets a large bold first word in the Hebrew. |
| `INTROS` | One bracketed introduction per section; the first is the chapter introduction. |
| `A` | Verse number → list of `(Hebrew phrase, English markup)` units, in Hebrew order. A unit is the smallest piece the paginator will move. |
| `FN` | Footnote text by key. Cite a note in the markup with `{fn:key}`; numbers are assigned in order of first citation. Write `{ref:key}` inside a note to print another note's number. |
| `FIGS` | Diagrams attached to a footnote key. They are placed separately from the note's text, so a diagram can move to the next page. |
| `END` | The closing sources paragraph. |

English markup: `«...»` is bold Brenton text, `{fn:key}` is a footnote marker, `%H%` is HASHEM.
Everything else is escaped as plain text. Notes (`FN`, `INTROS`, `END`) are a small HTML subset:
`<i>`, `<b>` and `<span lang="he" dir="rtl">`. `latex/make_tex.py` converts exactly these and stops
on any other tag, so add a conversion there before you use a new one.

`content.py` holds the content for both builds. Only the two diagrams are drawn twice: as SVG in
`content.py` and as TikZ in `latex/make_tex.py`. Change both together.

## How pagination works

The JavaScript inside the generated page places one unit at a time. Each placement appends the
unit's Hebrew phrase to the top block, its elucidation to the middle and its new footnotes to the
bottom. If the page then overflows, the placement is undone and the unit starts the next page. A
footnote always stays on the page of its first marker; only diagrams are deferred. `render.py`
emulates print media before the page loads, so the layout that is measured is the layout that
gets printed.

## Checking your work

1. Run `python -I build.py`. The only `CHECK:` line should be the known "And" in verse 10.
2. Run `python render.py`. There should be no overflowing pages. A blank gap above the footnotes of
   more than about 60px, on any page but the last, means something needs fixing: usually a long
   footnote, or a diagram that should be deferred.
3. **Look at the previews** in `build/pages/` with the Read tool, at least the opener, any page with
   a diagram, and the last page. Check for overlapping labels in diagrams, and for Hebrew and
   English running into each other.
4. Rebuild the PDF and commit it together with the source changes.
5. If you changed the content, rebuild the LaTeX prototype too (`cd latex; python make_pdf.py`),
   look at its previews in `latex/build/pages/`, and commit `latex/prototype.pdf`.

## Pitfalls already hit

- Run `build.py` and `fetch_texts.py` with `python -I`, since they read downloaded files. Don't
  use `-I` for `render.py`: Playwright is installed in the user site-packages, which `-I` hides.
- Don't name a helper script after a standard-library module. A script called `inspect.py` broke
  Playwright's imports.
- The Windows console is cp1252. Printing Hebrew raises `UnicodeEncodeError`, so use
  `sys.stdout.reconfigure(encoding="utf-8")`, or don't print Hebrew.
- Headless Chrome has a minimum window width, so screenshots narrower than about 500px are cropped
  wrongly. The previews here are fixed-size pages and aren't affected.
- Hebrew inside English needs `lang="he" dir="rtl"` on its span. Without it, a trailing geresh or
  punctuation mark can end up on the wrong side.
- The Sefaria "merged" English splits verse 1 mid-sentence ("…the Makedonian, son" / "of
  Philippos…"). Align by sense across the two verses, as `A[1]` and `A[2]` do.

## The LaTeX prototype (`latex/`)

The owner wants to know whether LaTeX makes this easier and better; `latex/` is the trial. It reads
the same `content.py`, so the text checks are shared. Build it with `python make_pdf.py` from
`latex/` (not with `-I`, since it runs `preview.py`, which needs Playwright).

How it works: `make_tex.py` turns each unit into two LaTeX strings (its Hebrew for the top block,
its elucidation) and writes them, with the notes and diagrams, to `build/units.lua`. Then
`prototype.tex` runs `paginate.lua`, which fills pages with the same algorithm as the browser
version. To measure a page, it typesets the whole candidate page into a box with `tex.runtoks`
and compares the height with `\textheight`. The footnotes are set in one column and then split
into two columns of nearly equal height with `\vsplit`.

Pitfalls already hit:

- `paginate.lua` passes each page to TeX as a single line. A `%` in any string comments out the
  rest of the page and TeX fails with "File ended while scanning use of \fnblock". The
  diagrams' TeX is joined into one line with its `%` line endings removed, and an assert
  guards this.
- The fonts are static TTFs without small caps. `\textsc` falls back to upright type and logs
  "Font shape ... /m/sc undefined". Use `\fakesc{...}` (capitals at 80%) instead; `make_pdf.py`
  reports any missing font shape.
- Every measurement typesets the page again, so each warning appears many times in the log. Count
  distinct warnings, not lines. Some Underfull warnings for the narrow footnote columns and the
  table are expected. Overfull lines are not: fix them.
- MiKTeX was installed per user with winget. A shell opened before the install doesn't have it on
  `PATH`, so `make_pdf.py` falls back to `%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64`.
- `preview.py` loads pdf.js from cdnjs, so it needs internet access.
- In the elucidation, a verse number comes before its Hebrew phrase in English order, so it
  prints to the left of the Hebrew, next to the phrase's last word. This is correct bidi, not a bug.

## Adding another chapter

`texts.load_texts` currently reads chapter index `[0]` and asserts that there are 62 verses. To
add chapter N:

1. Generalize `load()` and `load_texts()` to take the chapter number and drop the hard-coded 62.
2. Write `SECTIONS`, `INTROS`, `A` and `FN` for that chapter, in their own module or file.
3. Change the running heads to that chapter's Hebrew ordinal, for example "פרק שני": `D.sec`
   and the opener in `build.py`, and `\chaptitle` and `\opener` in `latex/prototype.tex`.
4. Get the build checks to pass, then look at the previews.

Keep each chapter's content separate, so that the checks can confirm every verse.
