# Maccabees, Elucidated

A typeset Hebrew–English edition of **I Maccabees**, all sixteen chapters. It is laid out like the classic
elucidated Jewish editions: Hebrew text at the top of each page, a phrase-by-phrase English
elucidation below it, and footnotes in two columns at the bottom.

The book is [`I Maccabees - elucidated.pdf`](I%20Maccabees%20-%20elucidated.pdf)
(6.5 × 9.75 in), typeset with LuaLaTeX. Each chapter starts on a new page. A table of contents and a
Preface, which explains the two texts, the method and its limits, come first; at the end, Sources lists
every text and work cited, with editions and licenses, and a Glossary gives the terms, months, books of
Scripture, persons and places.

The PDF is also made for reading on screen. Its bookmarks list the chapters and their sections, and
its page numbers are the printed ones (Preface v, chapter 1 on page 1). The contents, the note numbers
and every citation are links: a reference to another verse of the book goes to that verse, and a
reference to another work (*Daniel* 11:31, *Shabbos* 21b, *Antiquities* 12.5.4) opens it on
[Sefaria](https://www.sefaria.org). The links are set in dark blue, so that they can be seen on screen.

## What the page looks like

- **Running head:** page number and the book's Hebrew title on the outer edge, the chapter on the
  inner edge. The sides swap between left- and right-hand pages.
- **Hebrew text at the top:** each page shows only the Hebrew phrases explained on that page, so a
  page can begin or end partway through a verse.
- **Elucidation below a rule:** each Hebrew phrase is followed by "—" and its English.
  - **Bold** is Brenton's English, word for word, reordered by clause to follow the Hebrew, and only
    where it renders words that the Hebrew phrase has.
  - [Brackets] render Hebrew words that the English version has no equivalent for. Where the English
    names another place or number, its reading follows in parentheses.
  - Plain type is explanation, and Brenton's words that the Hebrew lacks: a name the Hebrew leaves to
    the verb, an added "king" or "that day", a clause the Greek has and Fränkel does not.
- **Section introductions:** each section opens with a bracketed paragraph.
- **Footnotes:** two columns, numbered from 1 in each chapter, with Hebrew quotations and the
  occasional diagram (a chart of the Seleucid dates, a plan of the Heichal, the sons of Mattisyahu).
  A diagram that doesn't fit on its page moves to the next one.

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
python build.py              # -> "I Maccabees - elucidated.pdf", plus build/pages/pNNN.png previews
python build.py --chapters 2 # only chapter 2, into build/book.pdf, for a quick look
```

`build.py` prints a `CHECK:` line for anything wrong with the alignment. Today it prints one
expected line: a single "And" in 1:10 isn't used. It prints a `QUOTE:` line for any Hebrew
quotation in the notes that it can't find in `data/` or `sources/`; today there are none. It also
prints the unused height on each page, and any line too long for its column. Use `python build.py --no-preview` to skip the
previews. When the front or back matter has moved, it runs LuaLaTeX a second time so that the contents
has the right pages.

`python -I links.py` lists every citation and where it links; `python -I links.py --check` also asks
Sefaria whether each of its references exists.

## Files

| File | What it does |
|------|--------------|
| `chapters/chNN.py` | One chapter's content: sections, phrase alignment, notes, section introductions, diagrams. |
| `content.py` | Loads the chapters and the front and back matter. |
| `preface.py` | The notice on the back of the title page, and the Preface. |
| `backmatter.py` | Sources and the Glossary, printed after the last chapter. |
| `links.py` | Finds the citations in the notes and turns them into links: to a verse of the book, or to Sefaria. |
| `texts.py` | Loads and normalizes the Sefaria texts, numbers the footnotes, and checks the alignment against the texts. |
| `build.py` | Builds the PDF from start to finish. |
| `make_tex.py` | Converts the chapters to LaTeX strings in `build/units.lua`, and the front and back matter (with the bookmarks and contents) to `build/front.tex` and `build/back.tex`. |
| `book.tex` | Fonts, sizes, running heads, the title page, the page blocks (Hebrew, elucidation, footnotes) and the links. |
| `paginate.lua` | Fills the pages: each page shows only the Hebrew explained on it. It plans every page before the front matter is set, so that the contents knows where each chapter opens. |
| `fetch_texts.py` | Downloads the two texts from Sefaria's public export. |
| `fetch_sources.py` | Downloads the source library into `sources/`, and writes `sources/README.md` from its catalogue. |
| `check_quotes.py` | Checks that every Hebrew quotation in the notes, Preface, Sources and Glossary occurs in `data/` or `sources/`. |
| `fetch_fonts.py` | Downloads the fonts into `fonts/`. |
| `preview.py` | Renders a PDF's pages to PNG with pdf.js in Chrome. |
| `data/` | The Sefaria text files (the whole book in each language). |
| `sources/` | The texts the notes draw on: the Greek of I and II Maccabees, Josephus, Daniel, Mishnah, Talmud, Midrash, Megillas Taanis, the Rambam and Al HaNissim. Its `README.md` lists each file, the verses it bears on, and its license. |
| `build/`, `fonts/` | Generated or downloaded, not committed. |

## Sources and licenses

- **Hebrew:** Yitzchak Seckel Fränkel, *Kesuvim Acharonim* (Leipzig, 1830), a translation of the
  Apocrypha into Hebrew. Public domain; digitized by Da'at and published by
  [Sefaria](https://www.sefaria.org/The_Book_of_Maccabees_I.1).
- **English:** the version Sefaria publishes as "Brenton's Septuagint" (from Wikisource), with one
  verse (2:57) from its "Brenton's Septuagint — updated"; both **CC BY-SA**. `data/en.json` and the
  PDF carry that license. In all but a few verses this text is the King James Version of 1611: 875 of
  its 954 verses match Wikisource's KJV word for word.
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
- All sixteen chapters are done, each with its own hand-made phrase alignment and notes.
- The original Hebrew of I Maccabees is lost. Fränkel and Brenton both translate the Greek, so they
  sometimes differ, for example in verse 17.
- Sefaria's verse numbers differ from those of most English Bibles (62 verses in chapter 1, not 64;
  73 in chapter 2, not 70), and it splits some verses mid-sentence. The book follows Sefaria;
  `sources/README.md` maps the numbers.
