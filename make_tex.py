"""Write build/units.lua: the edition's content (from content.py) converted to LaTeX strings, for the
page filler in paginate.lua. build.py runs this.

usage: python -I make_tex.py
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # this repo's own modules (-I leaves the script folder off the path)
from content import A, END, FIGS, FN, INTROS, SECTIONS  # noqa: E402
from texts import check, fn_order, gem, load_texts  # noqa: E402

EN, HE = load_texts(ROOT / "data" / "en.json", ROOT / "data" / "he.json")
for p in check(EN, HE, SECTIONS, INTROS, A, FN):
    print("CHECK:", p)
fn_num = fn_order(SECTIONS, INTROS, A)

SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def X(s):
    """Escape plain text for LaTeX."""
    return "".join(SPECIAL.get(c, c) for c in s)


TOK = re.compile(r"«(.*?)»|\{fn:(\w+)\}|%H%")


def conv(s):
    """Alignment markup -> LaTeX, plus the footnote numbers it cites."""
    out, fns, pos = [], [], 0
    for m in TOK.finditer(s):
        out.append(X(s[pos:m.start()]))
        if m.group(1) is not None:
            out.append(r"\textbf{" + X(m.group(1)) + "}")
        elif m.group(2):
            n = fn_num[m.group(2)]
            fns.append(n)
            out.append(rf"\fnref{{{n}}}")
        else:
            out.append(r"\Hashem{}")
        pos = m.end()
    out.append(X(s[pos:]))
    return "".join(out), fns


TAG = re.compile(r'<(/?)(i|b|span)((?:\s[^>]*)?)>')


def html2tex(s):
    """The small HTML subset used in content.py (<i>, <b>, Hebrew span) -> LaTeX."""
    out, pos = [], 0
    for m in TAG.finditer(s):
        out.append(X(html.unescape(s[pos:m.start()])))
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
    out.append(X(html.unescape(s[pos:])))
    return "".join(out)


# paginate.lua hands each page to TeX as one line, so a "%" would comment out the rest of the page:
# drop the comment-style line ends and join the lines.
FIG_TEX = {k: re.sub(r"%\n", "", v).replace("\n", " ") for k, v in FIGS.items()}
assert not any("%" in v for v in FIG_TEX.values())

units = []
for si, (a, b) in enumerate(SECTIONS):
    tex, fns = conv(INTROS[si])
    units.append({"t": "intro", "en": tex, "he": "", "fns": fns, "sec": False})
    first = True
    for v in range(a, b + 1):
        for i, (h, e) in enumerate(A[v]):
            e_tex, fns = conv(e)
            hp = re.sub(r"[\s,.:;—]+$", "", h)
            en = (rf"\vn{{{v}}}" if i == 0 else "") + rf"\hp{{{X(hp)}}} — " + e_tex
            words = X(h).split(" ", 1)
            he = (rf"\open{{{words[0]}}} " + (words[1] if len(words) > 1 else "")) if first else X(h)
            if i == 0:
                he = rf"\hv{{{gem(v)}}}" + he
            he += "".join(rf"\hsup{{{n}}}" for n in fns)
            units.append({"t": "u", "en": en, "he": he, "fns": fns, "sec": first})
            first = False
units.append({"t": "end", "en": html2tex(END), "he": "", "fns": [], "sec": False})


def lua_str(s):
    assert "]==]" not in s
    return "[==[" + s + "]==]"


out = ["return {", "units = {"]
for u in units:
    fns = ", ".join(str(n) for n in u["fns"])
    out.append(f'  {{t="{u["t"]}", sec={str(u["sec"]).lower()}, fns={{{fns}}}, '
               f'en={lua_str(u["en"])}, he={lua_str(u["he"])}}},')
out.append("},")
out.append("fns = {")
for k, n in sorted(fn_num.items(), key=lambda kv: kv[1]):
    text = re.sub(r"\{ref:(\w+)\}", lambda m: str(fn_num[m.group(1)]), FN[k])
    out.append(f"  [{n}] = {lua_str(html2tex(text))},")
out.append("},")
out.append("figs = {")
for k, tex in FIG_TEX.items():
    out.append(f"  [{fn_num[k]}] = {lua_str(tex)},")
out.append("},")
out.append("}")

dest = ROOT / "build" / "units.lua"
dest.parent.mkdir(exist_ok=True)
dest.write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote", dest, len(units), "units,", len(fn_num), "footnotes")
