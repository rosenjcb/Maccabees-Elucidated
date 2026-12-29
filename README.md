# Maccabees, Elucidated

A typeset Hebrew–English edition of **I Maccabees, chapter 1**. It is laid out like the classic
elucidated Jewish editions: Hebrew text at the top of each page, a phrase-by-phrase English
elucidation below it, and footnotes in two columns at the bottom.

The finished book is [`I Maccabees 1 - elucidated.pdf`](I%20Maccabees%201%20-%20elucidated.pdf)
(13 pages, 6.5 × 9.75 in).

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

You need Python 3.10 or later, Google Chrome, and an internet connection (the fonts, Frank Ruhl
Libre and STIX Two Text, load from Google Fonts).

```sh
pip install -r requirements.txt   # Playwright; it drives the installed Chrome, so no browser download
python -I fetch_texts.py          # optional: download data/en.json and data/he.json again
python -I build.py                # data/*.json -> build/index.html, and check the text alignment
python render.py                  # build/index.html -> the PDF, plus build/pages/pNN.png previews
```

`build.py` prints a `CHECK:` line for anything wrong with the alignment. Today it prints one
expected line: a single "And" in verse 10 isn't used. `render.py` prints the page count, any
page whose content overflows, and the blank space left above the footnotes on each page.

## LaTeX prototype

[`latex/`](latex/) typesets the same content with LuaLaTeX instead of Chrome. The result is
[`latex/prototype.pdf`](latex/prototype.pdf) (11 pages). TeX breaks the lines of each paragraph
together and hyphenates the English, so the spacing is more even and the pages are fuller: no
page except the last leaves more than 28pt unused above the footnotes. It has no title page yet.

You need a TeX distribution with LuaLaTeX. On Windows:

```sh
winget install --id MiKTeX.MiKTeX --scope user
initexmf --set-config-value=[MPM]AutoInstall=1   # fetch missing LaTeX packages without asking
cd latex
python make_pdf.py   # fonts (first run), content -> build/units.lua -> lualatex -> prototype.pdf -> previews
```

`make_pdf.py` prints the unused height on each page, and any overfull line. The page previews go
to `latex/build/pages/`.

## Files

| File | What it does |
|------|--------------|
| `content.py` | The content: sections, phrase alignment, notes, section introductions, diagrams. |
| `texts.py` | Loads and normalizes the Sefaria texts, numbers the footnotes, and checks the alignment against the texts. |
| `build.py` | Writes `build/index.html` from the content. The pagination code runs inside that page. |
| `render.py` | Opens the page in Chrome with print styles, waits for pagination to finish, and saves the PDF and page previews. |
| `fetch_texts.py` | Downloads the two texts from Sefaria's public export. |
| `latex/make_pdf.py` | Builds the LaTeX prototype from start to finish. |
| `latex/make_tex.py` | Converts the content to LaTeX strings in `latex/build/units.lua`. |
| `latex/prototype.tex` | Fonts, sizes, running heads and the page blocks (Hebrew, elucidation, footnotes). |
| `latex/paginate.lua` | Fills the pages, the same way the browser version does. |
| `latex/fetch_fonts.py` | Downloads Frank Ruhl Libre and STIX Two Text from Google Fonts into `latex/fonts/`. |
| `latex/preview.py` | Renders a PDF's pages to PNG with pdf.js in Chrome. |
| `data/` | The Sefaria text files (the whole book in each language). |
| `build/`, `latex/build/`, `latex/fonts/` | Generated or downloaded, not committed. |

## Sources and licenses

- **Hebrew:** Yitzchak Seckel Fränkel, *Kesuvim Acharonim* (Leipzig, 1830), a translation of the
  Apocrypha into Hebrew. Public domain; digitized by Da'at and published by
  [Sefaria](https://www.sefaria.org/The_Book_of_Maccabees_I.1).
- **English:** "Brenton's Septuagint — updated", published by Sefaria under
  **CC BY-SA**. `data/en.json` and the PDF carry that license.
- The texts come from [Sefaria-Export](https://github.com/Sefaria/Sefaria-Export). That repository
  is now only an index; the files are in the public bucket at
  `storage.googleapis.com/sefaria-export`.
- The elucidation glosses, section introductions, footnotes and diagrams were written for this
  project from general knowledge. They have not been checked against the scholarly literature.

## Limitations

- The Hebrew has no vowels, because Fränkel's text on Sefaria has none.
- Only chapter 1 is done. Each chapter needs its own hand-made phrase alignment and notes.
- The original Hebrew of I Maccabees is lost. Fränkel and Brenton both translate the Greek, so they
  sometimes differ, for example in verse 17.
- Sefaria's verse numbers run to 62 and split verses 1–2 mid-sentence. Most English Bibles
  number this chapter to 64.
