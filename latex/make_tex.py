"""Write latex/build/units.lua: the edition's content (from ../content.py) converted to LaTeX strings,
for the LuaLaTeX paginator in paginate.lua.

usage: python -I make_tex.py
"""
import html
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))  # this repo's own modules (-I leaves the script folder off the path)
from content import A, END, FN, INTROS, SECTIONS  # noqa: E402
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


TIMELINE = r"""\fnfig{THE SELEUCID ERA IN THIS CHAPTER}{%
\setlength\tabcolsep{2pt}\renewcommand\arraystretch{1.15}%
\begin{tabular}{@{}p{0.28in}p{0.42in}>{\raggedright\arraybackslash}p{1.42in}@{}}
\textbf{Year}&\textbf{BCE}&\textbf{Event}\\\hline
1&312/311&The era begins\\\hline
137&175&Antiochus IV becomes king (v.~13)\\\hline
143&169&The Sanctuary plundered (v.~22)\\\hline
145&167&Idol altar set on the Altar, 15 Kislev (v.~53)\\\hline
148&164&The Altar rededicated, 25 Kislev (4:52)
\end{tabular}}{}"""

# Same plan as the SVG in content.py (3 units per amah, west at left, north up); y runs downward.
HEICHAL = r"""\fnfig{THE HEICHAL}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round]
\fill[black!10] (20,35) rectangle (80,95);
\draw[line width=1.1pt] (20,35) rectangle (80,95);
\draw[line width=1.1pt] (80,35)--(200,35) (80,95)--(200,95) (200,35)--(200,55) (200,75)--(200,95);
\draw[line width=.5pt,dash pattern=on 2pt off 1.4pt] (77.5,35)--(77.5,95) (82.5,35)--(82.5,95);
\begin{scope}[font=\fontsize{4.7}{5}\selectfont]\node[anchor=base] at (49,62) {KODESH}; \node[anchor=base] at (49,70) {HAKODASHIM};\end{scope}
\node[anchor=base] at (81,110) {PAROCHES}; \node[anchor=base] at (81,118) {(two curtains)};
\draw[line width=.4pt] (81,103)--(81,97);
\draw[line width=.7pt,fill=white] (118,42) rectangle (136,50); \node[anchor=base west] at (140,49) {TABLE};
\draw[line width=.8pt] (127,89)--(127,77) (120,78) .. controls (120,84) .. (127,84) .. controls (134,84) .. (134,78)
  (123,78) .. controls (123,82) .. (127,82) .. controls (131,82) .. (131,78);
\node[anchor=base west] at (138,87) {MENORAH};
\draw[line width=.7pt,fill=white] (150,60) rectangle (160,70);
\node[anchor=base west] at (164,64) {GOLDEN}; \node[anchor=base west] at (164,72) {ALTAR};
\node[anchor=base west] at (208,63) {EAST}; \node[anchor=base west] at (208,71) {(entrance)};
\draw[line width=.7pt,-{Stealth[length=3pt]}] (235,30)--(235,12); \node[anchor=base] at (235,38) {N};
\end{tikzpicture}}{Positions approximate. The furnishings taken by Antiochus (v.~23).}"""

# paginate.lua hands each page to TeX as one line, so a "%" would comment out the rest of the page:
# drop the comment-style line ends and join the lines.
FIG_TEX = {k: re.sub(r"%\n", "", v).replace("\n", " ") for k, v in {"era": TIMELINE, "heichal": HEICHAL}.items()}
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

dest = HERE / "build" / "units.lua"
dest.parent.mkdir(exist_ok=True)
dest.write_text("\n".join(out) + "\n", encoding="utf-8")
print("wrote", dest, len(units), "units,", len(fn_num), "footnotes")
