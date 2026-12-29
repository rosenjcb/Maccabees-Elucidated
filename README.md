# Maccabees, Elucidated

A typeset Hebrew–English edition of **I Maccabees, chapter 1**. It is laid out like the classic
elucidated Jewish editions: Hebrew text at the top of each page, a phrase-by-phrase English
elucidation below it, and footnotes in two columns at the bottom.

The finished book is [`I Maccabees 1 - elucidated.pdf`](I%20Maccabees%201%20-%20elucidated.pdf)
(a title page and 12 pages, 6.5 × 9.75 in), typeset with LuaLaTeX.

## What the page looks like

- **Running head:** page number and the book's Hebrew title on the outer edge, the chapter on the
  inner edge. The sides swap between left- and right-hand pages.
- **Hebrew text at the top:** each page shows only the Hebrew phrases explained on that page, so a
  page can begin or end partway through a verse.
- **Elucidation below a rule:** each Hebrew phrase is followed by "—" and its English.
  - **Bold** is Brenton's English, word for word, reordered by clause to follow the Hebrew.
  - [Brackets] render Hebrew words that the English version has no equivalent for.
  - Plain type is explanation.
- **Section introductions:** each section opens with a bracketed paragraph.
- **Footnotes:** two columns, with Hebrew quotations, a chart of the Seleucid dates and a plan of
  the Heichal. A diagram that doesn't fit on its page moves to the next one.

## Building it

You need:

- Python 3.10 or later.
- A TeX distribution with LuaLaTeX. On Windows, MiKTeX:
  ```sh
  winget install --id MiKTeX.MiKTeX --scope user
  initexmf --set-config-value=[MPM]AutoInstall=1   # fetch missing LaTeX packages without asking
  ```
- For the page previews only: Google Chrome and Playwright (`pip install -r requirements.txt`).
  Playwright drives the installed Chrome, so there's no browser download.
- An internet connection on the first build, for the fonts (Frank Ruhl Libre and STIX Two Text,
  from Google Fonts) and any LaTeX packages MiKTeX lacks.

```sh
python -I fetch_texts.py     # optional: download data/en.json and data/he.json again
python -I fetch_sources.py   # optional: download the source library in sources/ again
python build.py              # -> "I Maccabees 1 - elucidated.pdf", plus build/pages/pNN.png previews
```

`build.py` prints a `CHECK:` line for anything wrong with the alignment. Today it prints one
expected line: a single "And" in verse 10 isn't used. It prints a `QUOTE:` line for any Hebrew
quotation in the notes that it can't find in `data/` or `sources/`; today there are none. It also
prints the unused height on each page, and any line too long for its column. Use `python build.py --no-preview` to skip the
previews.

## Files

| File | What it does |
|------|--------------|
| `content.py` | The content: sections, phrase alignment, notes, section introductions, diagrams. |
| `texts.py` | Loads and normalizes the Sefaria texts, numbers the footnotes, and checks the alignment against the texts. |
| `build.py` | Builds the PDF from start to finish. |
| `make_tex.py` | Converts the content to LaTeX strings in `build/units.lua`. |
| `book.tex` | Fonts, sizes, running heads, the title page and the page blocks (Hebrew, elucidation, footnotes). |
| `paginate.lua` | Fills the pages: each page shows only the Hebrew explained on it. |
| `fetch_texts.py` | Downloads the two texts from Sefaria's public export. |
| `fetch_sources.py` | Downloads the source library into `sources/`, and writes `sources/README.md` from its catalogue. |
| `check_quotes.py` | Checks that every Hebrew quotation in the notes occurs in `data/` or `sources/`. |
| `fetch_fonts.py` | Downloads the fonts into `fonts/`. |
| `preview.py` | Renders a PDF's pages to PNG with pdf.js in Chrome. |
| `data/` | The Sefaria text files (the whole book in each language). |
| `sources/` | The texts the notes draw on: the Greek of I and II Maccabees, Josephus, Daniel, Mishnah, Talmud, Midrash, Megillas Taanis, the Rambam and Al HaNissim. Its `README.md` lists each file, the verses it bears on, and its license. |
| `build/`, `fonts/` | Generated or downloaded, not committed. |

## Sources and licenses

- **Hebrew:** Yitzchak Seckel Fränkel, *Kesuvim Acharonim* (Leipzig, 1830), a translation of the
  Apocrypha into Hebrew. Public domain; digitized by Da'at and published by
  [Sefaria](https://www.sefaria.org/The_Book_of_Maccabees_I.1).
- **English:** "Brenton's Septuagint — updated", published by Sefaria under
  **CC BY-SA**. `data/en.json` and the PDF carry that license.
- The texts come from [Sefaria-Export](https://github.com/Sefaria/Sefaria-Export). That repository
  is now only an index; the files are in the public bucket at
  `storage.googleapis.com/sefaria-export`.
- **Source library:** the texts in `sources/` come from [Sefaria](https://www.sefaria.org) and
  [Wikisource](https://el.wikisource.org) (Rahlfs's Greek of I and II Maccabees). Each file records
  its versions and licenses; `sources/README.md` summarizes them. Some English versions there are
  CC BY-NC, for study only: the notes translate their own quotations.
- The elucidation glosses, section introductions, footnotes and diagrams were written for this
  project. Their quotations and citations were checked against the source library, not against the
  scholarly literature.

## Limitations

- The Hebrew has no vowels, because Fränkel's text on Sefaria has none.
- Only chapter 1 is done. Each chapter needs its own hand-made phrase alignment and notes.
- The original Hebrew of I Maccabees is lost. Fränkel and Brenton both translate the Greek, so they
  sometimes differ, for example in verse 17.
- Sefaria's verse numbers run to 62 and split verses 1–2 mid-sentence. Most English Bibles
  number this chapter to 64.
