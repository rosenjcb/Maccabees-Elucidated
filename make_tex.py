"""Write build/units.lua: the edition's content (chapters/chNN.py, via content.py) converted to LaTeX
strings, for the page filler in paginate.lua; build/front.tex and build/back.tex, the front matter (the
bookmarks, the notice, the contents and the Preface) and the back matter (Sources and the Glossary); and
build/meta.tex, the title page's chapter line and the PDF title. build.py runs this.

Citations become links (links.py): a reference to this book goes to its verse or chapter, a reference to
another work to Sefaria. The places they go to are named: v.C.V (a verse), c.C (a chapter), s.C.I (a
section's introduction), n.C.N (a note), and contents, preface, sources, glossary and their headings.

usage: python -I make_tex.py            (every chapter in chapters/)
       python -I make_tex.py 2  /  2-4  (only those chapters, for a quick look at them)
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # this repo's own modules (-I leaves the script folder off the path)
from chapters import EN_ORDINAL, HE_ORDINAL, SUMMARY  # noqa: E402
from content import CHAPTERS, GLOSSARY, NOTICE, PREFACE, SOURCES  # noqa: E402
from links import link  # noqa: E402
from texts import check, fn_order, gem, load_texts  # noqa: E402

if len(sys.argv) > 1:
    a, _, b = sys.argv[1].partition("-")
    CHAPTERS = {n: m for n, m in CHAPTERS.items() if int(a) <= n <= int(b or a)}
    assert CHAPTERS, f"no chapters in {sys.argv[1]}"

SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def X(s):
    """Escape plain text for LaTeX."""
    return "".join(SPECIAL.get(c, c) for c in s)


TOK = re.compile(r"«(.*?)»|‹(.*?)›|\{fn:(\w+)\}|%H%|<a href=\"([^\"]*)\">|</a>")


def golink(href):
    """The opening of a link (its text and a closing brace follow) to href: a place in the book ("#v.4.56")
    or a web page. A link to a chapter that this build leaves out is plain text."""
    if href.startswith("#"):
        m = re.match(r"#[vcsn]\.(\d+)", href)
        if m and int(m.group(1)) not in CHAPTERS:
            return "{"
        return rf"\golink{{{href[1:]}}}{{"
    # Inside \urllink the URL is written to the PDF, not typeset; a % must not end the line (in a PDF
    # string, \% is a %).
    assert re.fullmatch(r"[A-Za-z0-9:/._,'()?=%-]+", href), href
    return rf"\urllink{{{href.replace('%', chr(92) + '%')}}}{{"


def conv(s, fn_num, ch):
    """Alignment markup -> LaTeX, plus the footnotes it cites (as global ids, chapter * 1000 + number).
    «...» is Brenton's text in bold; ‹...›, inside it or alone, is Brenton's text in regular type: words of
    the English that have no counterpart in the Hebrew phrase."""
    out, fns, pos = [], [], 0
    for m in TOK.finditer(s):
        out.append(X(s[pos:m.start()]))
        if m.group(1) is not None:
            # Brenton's words in bold, except those marked ‹...›, which the Hebrew lacks.
            for i, part in enumerate(re.split(r"‹(.*?)›", m.group(1))):
                if part:
                    out.append(X(part) if i % 2 else r"\textbf{" + X(part) + "}")
        elif m.group(2) is not None:
            out.append(X(m.group(2)))
        elif m.group(3):
            n = fn_num[m.group(3)]
            fns.append(ch * 1000 + n)
            out.append(rf"\fnref{{n.{ch}.{n}}}{{{n}}}")
        elif m.group(4) is not None:
            out.append(golink(m.group(4)))
        elif m.group(0) == "</a>":
            out.append("}")
        else:
            out.append(r"\Hashem{}")
        pos = m.end()
    out.append(X(s[pos:]))
    return "".join(out), fns


TAG = re.compile(r'<(/?)(i|b|span|a)((?:\s[^>]*)?)>')


def XH(s):
    """Escape note text for LaTeX; %H% is HASHEM, as in the alignment markup."""
    return X(s).replace(r"\%H\%", r"\Hashem{}")


def html2tex(s):
    """The small HTML subset used in content.py (<i>, <b>, Hebrew span, and the <a href> of links.py) ->
    LaTeX."""
    out, pos = [], 0
    for m in TAG.finditer(s):
        out.append(XH(html.unescape(s[pos:m.start()])))
        close, tag, attrs = m.groups()
        if close:
            out.append("}")
        elif tag == "i":
            out.append(r"\textit{")
        elif tag == "b":
            out.append(r"\textbf{")
        elif tag == "a":
            out.append(golink(re.search(r'href="([^"]*)"', attrs).group(1)))
        elif 'lang="he"' in attrs:
            out.append(r"\heb{")
        else:
            sys.exit(f"unsupported tag: {m.group(0)}")
        pos = m.end()
    out.append(XH(html.unescape(s[pos:])))
    return "".join(out)


units, notes, figs = [], {}, {}
for ch, C in CHAPTERS.items():
    EN, HE = load_texts(ROOT / "data" / "en.json", ROOT / "data" / "he.json", ch)
    for p in check(EN, HE, C.SECTIONS, C.INTROS, C.A, C.FN):
        print(f"CHECK: chapter {ch}: {p}")
    fn_num = fn_order(C.SECTIONS, C.INTROS, C.A)
    for k, n in fn_num.items():
        if k in C.FN:
            text = re.sub(r"\{ref:(\w+)\}", lambda m: f'<a href="#n.{ch}.{fn_num[m.group(1)]}">'
                          f"{fn_num[m.group(1)]}</a>", C.FN[k])
            notes[ch * 1000 + n] = (n, html2tex(link(text, ch, f"{ch}:{k}")))
    # paginate.lua hands each page to TeX as one line, so a "%" would comment out the rest of the page:
    # drop the comment-style line ends and join the lines.
    for k, v in C.FIGS.items():
        figs[ch * 1000 + fn_num[k]] = re.sub(r"%\n", "", v).replace("\n", " ")
    assert not any("%" in v for v in figs.values())
    for si, (a, b) in enumerate(C.SECTIONS):
        tex, fns = conv(link(C.INTROS[si], ch, f"{ch}:intro {si + 1}"), fn_num, ch)
        units.append({"t": "intro", "ch": ch, "en": tex, "he": "", "fns": fns, "sec": False,
                      "dest": f"s.{ch}.{si + 1}"})
        first = True
        for v in range(a, b + 1):
            for i, (h, e) in enumerate(C.A.get(v, [])):
                e_tex, fns = conv(e, fn_num, ch)
                hp = re.sub(r"[\s,.:;—]+$", "", h)
                en = (rf"\vn{{v.{ch}.{v}}}{{{v}}}" if i == 0 else "") + rf"\hp{{{X(hp)}}} — " + e_tex
                words = X(h).split(" ", 1)
                he = (rf"\open{{{words[0]}}} " + (words[1] if len(words) > 1 else "")) if first else X(h)
                if i == 0:
                    he = rf"\hv{{{gem(v)}}}" + he
                he += "".join(rf"\hsup{{{n % 1000}}}" for n in fns)
                units.append({"t": "u", "ch": ch, "en": en, "he": he, "fns": fns, "sec": first})
                first = False


def lua_str(s):
    assert "]==]" not in s
    return "[==[" + s + "]==]"


out = ["return {", "chapters = {"]
for ch in CHAPTERS:
    w = EN_ORDINAL[ch]
    en = w[0] + r"\fakesc{" + w[1:].upper() + "}"
    out.append(f"  [{ch}] = {{he={lua_str(HE_ORDINAL[ch])}, en={lua_str(en)}}},")
out.append("},")
out.append("units = {")
for u in units:
    fns = ", ".join(str(n) for n in u["fns"])
    out.append(f'  {{t="{u["t"]}", ch={u["ch"]}, sec={str(u["sec"]).lower()}, fns={{{fns}}}, '
               f'en={lua_str(u["en"])}, he={lua_str(u["he"])}' + (f', dest="{u["dest"]}"' if "dest" in u else "")
               + "},")
out.append("},")
out.append("fns = {")
for gid, (n, tex) in sorted(notes.items()):
    out.append(f"  [{gid}] = {{n={n}, tex={lua_str(tex)}}},")
out.append("},")
out.append("figs = {")
for gid, tex in sorted(figs.items()):
    out.append(f"  [{gid}] = {lua_str(tex)},")
out.append("},")
out.append("}")

dest = ROOT / "build" / "units.lua"
dest.parent.mkdir(exist_ok=True)
dest.write_text("\n".join(out) + "\n", encoding="utf-8")


def sc(title):
    """A heading in capitals and small capitals, as the chapter openers set "Chapter One"."""
    return " ".join(rf"\fakesc{{{w.upper()}}}" if w.islower() else w[0] + rf"\fakesc{{{w[1:].upper()}}}"
                    for w in title.split())


def tex_text(t, where):
    return html2tex(link(t, None, where))


def body(items, name):
    """Headings ("h"), paragraphs ("p") and hanging entries ("e") -> LaTeX. A paragraph after a heading
    has no indent. The headings are the places name.1, name.2, ... for the bookmarks."""
    out, after_head, h = [], True, 0
    for i, (kind, text) in enumerate(items):
        where = f"{name} {i + 1}"
        if kind == "h":
            h += 1
            out.append(rf"\mhead{{\vdest{{{name}.{h}}}{sc(text)}}}")
            after_head = True
        elif kind == "e":
            out.append(rf"\mentry{{{tex_text(text, where)}}}")
            after_head = False
        else:
            out.append(("\\noindent " if after_head else "") + tex_text(text, where) + "\n")
            after_head = False
    return "\n".join(out)


def pdf_text(s):
    """A bookmark's title, as a PDF text string (UTF-16, so that it may hold any character)."""
    return "<FEFF" + s.encode("utf-16-be").hex().upper() + ">"


def outline(dest, title, kids=()):
    """A bookmark, closed, with its children: (dest, title) pairs."""
    return ([rf"\outlineentry{{{dest}}}{{{-len(kids)}}}{{{pdf_text(title)}}}"]
            + [rf"\outlineentry{{{d}}}{{0}}{{{pdf_text(t)}}}" for d, t in kids])


def heads(items, name):
    return [(f"{name}.{i + 1}", t) for i, t in enumerate(t for k, t in items if k == "h")]


bookmarks = outline("contents", "Contents") + outline("preface", "Preface", heads(PREFACE, "preface"))
for ch, C in CHAPTERS.items():
    bookmarks += outline(f"c.{ch}", f"Chapter {ch}",
                         [(f"s.{ch}.{i + 1}", f"{ch}:{a}–{b}" if a != b else f"{ch}:{a}")
                          for i, (a, b) in enumerate(C.SECTIONS)])
bookmarks += outline("sources", "Sources", heads(SOURCES, "sources"))
bookmarks += outline("glossary", "Glossary", [(f"glossary.{i + 1}", h) for i, (h, _, _) in enumerate(GLOSSARY)])

contents = [r"\tocentry{preface}{" + sc("Preface") + r"}{\mpage{preface}}"]
for ch in CHAPTERS:
    contents.append(rf"\tocchap{{c.{ch}}}{{{sc('Chapter ' + EN_ORDINAL[ch])}}}{{פרק {HE_ORDINAL[ch]}}}"
                    rf"{{{X(SUMMARY[ch])}}}{{\chpage{{{ch}}}}}")
contents += [r"\tocentry{sources}{" + sc("Sources") + r"}{\mpage{sources}}",
             r"\tocentry{glossary}{" + sc("Glossary") + r"}{\mpage{glossary}}"]

front = bookmarks + [
    r"\titleverso{" + "\n\n".join(tex_text(p, "notice") for p in NOTICE) + "}",
    r"\begin{matter}{contents}{תוכן העניינים}{תוכן העניינים}{" + sc("Contents") + "}", *contents,
    r"\end{matter}",
    r"\clearblank% the Preface opens on a right-hand page",
    r"\begin{matter}{preface}{הקדמה}{הקדמה}{" + sc("Preface") + "}", body(PREFACE, "preface"), r"\end{matter}"]
back = [r"\begin{matter}{sources}{מקורות}{מקורות}{" + sc("Sources") + "}", body(SOURCES, "sources"),
        r"\end{matter}",
        r"\begin{matter}{glossary}{מילון}{מילון}{" + sc("Glossary") + "}"]
for i, (head, intro, entries) in enumerate(GLOSSARY):
    back.append(rf"\ghead{{\vdest{{glossary.{i + 1}}}{sc(head)}}}{{{tex_text(intro, 'glossary ' + head)}}}")
    back.append(r"\begin{glosslist}")
    back += [rf"\gloss{{{html2tex(t)}}}{{{tex_text(d, 'glossary ' + t)}}}" for t, d in entries]
    back.append(r"\end{glosslist}")
back.append(r"\end{matter}")
for name, parts in (("front.tex", front), ("back.tex", back)):
    tex = "\n".join(parts) + "\n"
    assert "%" not in re.sub(r"\\%|% the Preface.*", "", tex), f"a stray % in {name}"
    (ROOT / "build" / name).write_text(tex, encoding="utf-8")

# The title page names the chapters in the book until it has all sixteen.
chs = sorted(CHAPTERS)
span = "" if chs == list(range(1, 17)) else (
    f"Chapter {EN_ORDINAL[chs[0]]}" if len(chs) == 1 else f"Chapters {chs[0]}–{chs[-1]}")
title = "I Maccabees - elucidated" + (f", {span}" if span else "")
(ROOT / "build" / "meta.tex").write_text(
    f"\\newcommand\\chapspan{{{span}}}\n\\pdfextension info{{/Title ({title.replace('–', '-')})}}\n",
    encoding="utf-8")
print("wrote", dest, len(units), "units,", len(notes), "footnotes,", f"chapters {chs[0]}-{chs[-1]}")
