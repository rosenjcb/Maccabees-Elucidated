"""Write build/units.lua: the edition's content (chapters/chNN.py, via content.py) converted to LaTeX
strings, for the page filler in paginate.lua; build/front.tex and build/back.tex, the front matter (the
notice and the Preface) and the back matter (Sources and the Glossary); and build/meta.tex, the title page's
chapter line and the PDF title. build.py runs this.

usage: python -I make_tex.py            (every chapter in chapters/)
       python -I make_tex.py 2  /  2-4  (only those chapters, for a quick look at them)
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # this repo's own modules (-I leaves the script folder off the path)
from chapters import EN_ORDINAL, HE_ORDINAL  # noqa: E402
from content import CHAPTERS, GLOSSARY, NOTICE, PREFACE, SOURCES  # noqa: E402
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


TOK = re.compile(r"«(.*?)»|‹(.*?)›|\{fn:(\w+)\}|%H%")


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
            out.append(rf"\fnref{{{n}}}")
        else:
            out.append(r"\Hashem{}")
        pos = m.end()
    out.append(X(s[pos:]))
    return "".join(out), fns


TAG = re.compile(r'<(/?)(i|b|span)((?:\s[^>]*)?)>')


def XH(s):
    """Escape note text for LaTeX; %H% is HASHEM, as in the alignment markup."""
    return X(s).replace(r"\%H\%", r"\Hashem{}")


def html2tex(s):
    """The small HTML subset used in content.py (<i>, <b>, Hebrew span) -> LaTeX."""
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
            text = re.sub(r"\{ref:(\w+)\}", lambda m: str(fn_num[m.group(1)]), C.FN[k])
            notes[ch * 1000 + n] = (n, html2tex(text))
    # paginate.lua hands each page to TeX as one line, so a "%" would comment out the rest of the page:
    # drop the comment-style line ends and join the lines.
    for k, v in C.FIGS.items():
        figs[ch * 1000 + fn_num[k]] = re.sub(r"%\n", "", v).replace("\n", " ")
    assert not any("%" in v for v in figs.values())
    for si, (a, b) in enumerate(C.SECTIONS):
        tex, fns = conv(C.INTROS[si], fn_num, ch)
        units.append({"t": "intro", "ch": ch, "en": tex, "he": "", "fns": fns, "sec": False})
        first = True
        for v in range(a, b + 1):
            for i, (h, e) in enumerate(C.A.get(v, [])):
                e_tex, fns = conv(e, fn_num, ch)
                hp = re.sub(r"[\s,.:;—]+$", "", h)
                en = (rf"\vn{{{v}}}" if i == 0 else "") + rf"\hp{{{X(hp)}}} — " + e_tex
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
               f'en={lua_str(u["en"])}, he={lua_str(u["he"])}}},')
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


def body(items):
    """Headings ("h"), paragraphs ("p") and hanging entries ("e") -> LaTeX. A paragraph after a heading
    has no indent."""
    out, after_head = [], True
    for kind, text in items:
        if kind == "h":
            out.append(rf"\mhead{{{sc(text)}}}")
            after_head = True
        elif kind == "e":
            out.append(rf"\mentry{{{html2tex(text)}}}")
            after_head = False
        else:
            out.append(("\\noindent " if after_head else "") + html2tex(text) + "\n")
            after_head = False
    return "\n".join(out)


front = [r"\titleverso{" + "\n\n".join(html2tex(p) for p in NOTICE) + "}",
         r"\begin{matter}{הקדמה}{הקדמה}{" + sc("Preface") + "}", body(PREFACE), r"\end{matter}"]
back = [r"\begin{matter}{מקורות}{מקורות}{" + sc("Sources") + "}", body(SOURCES), r"\end{matter}",
        r"\begin{matter}{מילון}{מילון}{" + sc("Glossary") + "}"]
for head, intro, entries in GLOSSARY:
    back.append(rf"\ghead{{{sc(head)}}}{{{html2tex(intro)}}}")
    back.append(r"\begin{glosslist}")
    back += [rf"\gloss{{{html2tex(t)}}}{{{html2tex(d)}}}" for t, d in entries]
    back.append(r"\end{glosslist}")
back.append(r"\end{matter}")
for name, parts in (("front.tex", front), ("back.tex", back)):
    tex = "\n".join(parts) + "\n"
    assert "%" not in tex.replace(r"\%", ""), f"a stray % in {name}"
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
