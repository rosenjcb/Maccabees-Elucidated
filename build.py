"""Build an elucidated Hebrew/English page layout of I Maccabees 1 (HTML, paginated in the browser).

usage: python -I build.py [en.json] [he.json] [out.html]
defaults: data/en.json data/he.json build/index.html
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # this repo's own modules (-I leaves the script folder off the path)
from content import A, END, FIGS, FN, INTROS, SECTIONS  # noqa: E402
from texts import check, fn_order, gem, load_texts  # noqa: E402

args = sys.argv[1:]
en_path = args[0] if len(args) > 0 else ROOT / "data" / "en.json"
he_path = args[1] if len(args) > 1 else ROOT / "data" / "he.json"
out_path = pathlib.Path(args[2]) if len(args) > 2 else ROOT / "build" / "index.html"
out_path.parent.mkdir(parents=True, exist_ok=True)

EN, HE = load_texts(en_path, he_path)


def E(s):
    return html.escape(s, quote=False)


fn_num = fn_order(SECTIONS, INTROS, A)
TOK = re.compile(r"«(.*?)»|\{fn:(\w+)\}|%H%")
HS = '<span class="sc">Hashem</span>'


def conv(s):
    out, fns, pos = [], [], 0
    for m in TOK.finditer(s):
        out.append(E(s[pos:m.start()]))
        if m.group(1) is not None:
            out.append("<b>" + E(m.group(1)) + "</b>")
        elif m.group(2):
            n = fn_num[m.group(2)]
            fns.append(n)
            out.append(f'<sup class="fr">[{n}]</sup>')
        else:
            out.append(HS)
        pos = m.end()
    out.append(E(s[pos:]))
    return "".join(out), fns


units = []
for si, (a, b) in enumerate(SECTIONS):
    en_html, fns = conv(INTROS[si])
    units.append({"t": "intro", "en": en_html, "fns": fns})
    first = True
    for v in range(a, b + 1):
        for i, (h, e) in enumerate(A[v]):
            e_html, fns = conv(e)
            vn = f'<sup class="vn">{v}</sup>' if i == 0 else ""
            hp = re.sub(r"[\s,.:;—]+$", "", h)
            el = f'{vn}<span class="hp" lang="he" dir="rtl">{E(hp)}</span> — {e_html}'
            top = E(h)
            if first:
                w = top.split(" ", 1)
                top = f'<b class="open">{w[0]}</b> ' + (w[1] if len(w) > 1 else "")
            if i == 0:
                top = f'<span class="hv">{gem(v)}</span>' + top
            top += "".join(f"<sup>{n}</sup>" for n in fns)
            units.append({"t": "u", "sec": first, "he": top, "en": el, "fns": fns})
            first = False
units.append({"t": "end", "en": END, "fns": []})

for p in check(EN, HE, SECTIONS, INTROS, A, FN):
    print("CHECK:", p)

data = {
    "figs": {str(fn_num[k]): v for k, v in FIGS.items()},
    "units": units,
    "fns": {str(n): re.sub(r"\{ref:(\w+)\}", lambda m: str(fn_num[m.group(1)]), FN[k]) for k, n in fn_num.items()},
    "book": "ספר מקבים א",
    "sec": "פרק ראשון",
}
DATA = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

CSS = r"""
@page{size:6.5in 9.75in;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#111}
body{font-family:"STIX Two Text","Times New Roman",serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
[lang=he]{font-family:"Frank Ruhl Libre","Times New Roman",serif}
.page{width:6.5in;height:9.75in;position:relative;overflow:hidden;break-after:page;background:#fff}
.in{position:absolute;top:.5in;bottom:.6in;display:flex;flex-direction:column}
.recto .in{left:.8in;right:.62in}.verso .in{left:.62in;right:.8in}
.in>*{flex:none}.in>.sp{flex:1 1 0;min-height:0}
.hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:11pt;padding-bottom:3pt}
.hdr .bk{display:flex;align-items:center;gap:7pt;font:700 11pt "Frank Ruhl Libre",serif}
.hdr .bk b{font:700 11pt "STIX Two Text",serif}
.hdr .st{font:500 10.5pt "Frank Ruhl Libre",serif}
.orn{display:inline-block;width:4.5pt;height:4.5pt;background:#111;transform:rotate(45deg)}
.heb{font:500 15pt/1.5 "Frank Ruhl Libre",serif;text-align:justify}
.heb p{margin:0}.heb p+p{margin-top:2pt}
.hv{font-size:8.5pt;font-weight:400;vertical-align:4pt;margin-left:3pt;line-height:0}
.heb sup{font:7.5pt "STIX Two Text",serif;vertical-align:6pt;line-height:0}
.open{font-weight:800;font-size:1.36em}
.heb:empty,.heb:empty+.rule{display:none}
.rule{border-top:.9pt solid #111;margin:6pt 0 7pt}
.elu{font-size:10.2pt;line-height:1.4;text-align:justify;hyphens:auto}
.elu p{margin:0;text-indent:1.5em}
.elu p.cont{text-indent:0}
.elu p.intro{margin:3pt 0 4pt}
.elu p.end{font-size:8.3pt;line-height:1.35;text-indent:0;margin-top:14pt;padding-top:5pt;border-top:.5pt solid #111}
.hp{font:600 1.08em "Frank Ruhl Libre",serif}
.vn{font-weight:700;font-size:.68em;vertical-align:.45em;line-height:0;margin-right:1.5pt}
sup.fr{font-size:.64em;vertical-align:.5em;line-height:0}
.sc{font-variant:small-caps}
.fnw{border-top:.6pt solid #111;padding-top:5pt;margin-top:8pt}
.fnw:has(.fns:empty){display:none}
.fns{columns:2;column-gap:.24in;font-size:8.3pt;line-height:1.32;text-align:justify;hyphens:auto}
.fn{margin:0 0 2.5pt;text-indent:1em}
.fn [lang=he]{font-size:1.1em}
.fig{break-inside:avoid;border:.6pt solid #111;padding:4pt 5pt 5pt;margin:4pt 0 4pt;text-indent:0}
.fig h5{margin:0 0 3pt;text-align:center;font-size:7.4pt;letter-spacing:.05em;font-weight:700}
.fig svg{display:block;width:100%;height:auto}
.fig figcaption{font-size:7.2pt;text-align:center;margin-top:2pt;font-style:italic}
.tl{list-style:none;margin:0;padding:0}
.tl li{display:grid;grid-template-columns:2.3em 3.7em minmax(0,1fr);gap:3pt;padding:1.6pt 0;border-top:.4pt solid #888;font-size:7.6pt;line-height:1.25;text-align:left}
.tl li:first-child{border-top:0;font-weight:700}
.opener{text-align:center;margin:.05in 0 10pt}
.opener .rl{width:55%;margin:0 auto;height:3.5pt;border-top:1.6pt solid #111;border-bottom:.5pt solid #111}
.opener h1{font:700 27pt/1.1 "Frank Ruhl Libre",serif;margin:7pt 0 0}
.opener p{font-size:10.5pt;letter-spacing:.2em;margin:2pt 0 7pt;font-variant:small-caps}
.tp .in{left:.8in;right:.8in;justify-content:center;text-align:center}
.tp .s{font:500 20pt "Frank Ruhl Libre",serif;margin:0}
.tp h1{font:800 58pt/1 "Frank Ruhl Libre",serif;margin:4pt 0 14pt}
.tp .rl{width:40%;margin:0 auto 16pt;height:4pt;border-top:1.8pt solid #111;border-bottom:.6pt solid #111}
.tp h2{font:600 19pt/1.2 "STIX Two Text",serif;margin:0 0 6pt;font-variant:small-caps;letter-spacing:.06em}
.tp .c{font:italic 13pt "STIX Two Text",serif;margin:0 0 40pt}
.tp .d{font-size:10.5pt;line-height:1.6;margin:0}
"""

JS = r"""
(async () => {
  const D = JSON.parse(document.getElementById('data').textContent);
  await document.fonts.ready;
  await Promise.all(['500 15pt "Frank Ruhl Libre"', '600 15pt "Frank Ruhl Libre"', '700 15pt "Frank Ruhl Libre"',
    '800 15pt "Frank Ruhl Libre"', '400 10pt "STIX Two Text"', '700 10pt "STIX Two Text"',
    'italic 400 10pt "STIX Two Text"'].map(f => document.fonts.load(f, 'אבג abc')));
  const book = document.getElementById('book');
  const mk = (t, c) => { const e = document.createElement(t); if (c) e.className = c; return e; };
  const frag = h => { const t = document.createElement('template'); t.innerHTML = h; return [...t.content.childNodes]; };
  const placed = new Set(), pending = [];
  function tryFigs(P) {
    while (pending.length) {
      const f = mk('div', 'fn'); f.innerHTML = D.figs[pending[0]]; P.fns.append(f);
      if (P.count > 0 && over(P)) { f.remove(); return; }
      pending.shift();
    }
  }
  let n = 0;
  function page() {
    n++;
    const recto = n % 2 === 1;
    const pg = mk('section', 'page ' + (recto ? 'recto' : 'verso'));
    const inn = mk('div', 'in'); pg.append(inn);
    if (n === 1) {
      inn.append(...frag('<div class="opener"><div class="rl"></div><h1 lang="he" dir="rtl">פרק ראשון</h1><p>Chapter One</p><div class="rl"></div></div>'));
    } else {
      const h = mk('div', 'hdr');
      const bk = `<span class="bk">${recto ? '' : `<b>${n}</b><i class="orn"></i>`}<span lang="he">${D.book}</span>${recto ? `<i class="orn"></i><b>${n}</b>` : ''}</span>`;
      const st = `<span class="st" lang="he">${D.sec}</span>`;
      h.innerHTML = recto ? st + bk : bk + st;
      inn.append(h);
    }
    const heb = mk('div', 'heb'); heb.dir = 'rtl'; heb.lang = 'he';
    const fw = mk('div', 'fnw'), fns = mk('div', 'fns'); fw.append(fns);
    const elu = mk('div', 'elu');
    inn.append(heb, mk('div', 'rule'), elu, mk('div', 'sp'), fw);
    book.append(pg);
    return { inn, heb, elu, fns, hp: null, ep: null, count: 0 };
  }
  const over = P => P.inn.scrollHeight > P.inn.clientHeight + 1;
  function place(P, u, force) {
    const added = [], saved = { hp: P.hp, ep: P.ep }, newF = [];
    const add = (parent, nodes) => { for (const x of nodes) { parent.append(x); added.push(x); } };
    if (u.t !== 'u') {
      const p = mk('p', u.t); p.innerHTML = u.en; add(P.elu, [p]); P.ep = null;
    } else {
      if (u.sec || !P.ep) { const p = mk('p', u.sec ? '' : 'cont'); add(P.elu, [p]); P.ep = p; }
      add(P.ep, frag(u.en + ' '));
      if (u.sec || !P.hp) { const p = mk('p', u.sec ? '' : 'cont'); add(P.heb, [p]); P.hp = p; }
      add(P.hp, frag(u.he + ' '));
    }
    for (const k of u.fns) {
      if (placed.has(k)) continue;
      const d = mk('div', 'fn'); d.innerHTML = `<b>${k}.</b> ` + D.fns[k];
      add(P.fns, [d]); placed.add(k); newF.push(k);
    }
    const deferred = [];
    for (const k of newF) if (D.figs[k]) {
      const f = mk('div', 'fn'); f.innerHTML = D.figs[k]; P.fns.append(f);
      if (!force && over(P)) { f.remove(); deferred.push(k); } else added.push(f);
    }
    if (!force && over(P)) {
      for (const x of added.reverse()) x.remove();
      P.hp = saved.hp; P.ep = saved.ep; newF.forEach(k => placed.delete(k));
      return false;
    }
    pending.push(...deferred);
    P.count++; return true;
  }
  let P = page();
  for (const u of D.units) {
    tryFigs(P);
    if (!place(P, u, P.count === 0)) { P = page(); tryFigs(P); place(P, u, true); }
  }
  while (pending.length) { tryFigs(P); if (pending.length) { P = page(); tryFigs(P); } }
  const all = [...document.querySelectorAll('.page')];
  all[all.length - 1].style.breakAfter = 'auto';
  window.__report = { pages: n, overflow: [...document.querySelectorAll('#book .in')].map((e, i) => e.scrollHeight > e.clientHeight + 1 ? i + 1 : 0).filter(Boolean) };
  window.__done = true;
})();
"""

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>I Maccabees, chapter 1 — elucidated</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;500;600;700;800&family=STIX+Two+Text:ital,wght@0,400;0,500;0,600;0,700;1,400;1,700&display=block">
<style>{CSS}</style>
</head>
<body>
<section class="page tp"><div class="in">
<p class="s" lang="he" dir="rtl">ספר</p>
<h1 lang="he" dir="rtl">מקבים א</h1>
<div class="rl"></div>
<h2>The First Book of Maccabees</h2>
<p class="c">Chapter One</p>
<p class="d">The Hebrew text of Yitzchak Seckel Fränkel<br>with the English of Brenton’s version,<br>an elucidation, notes and diagrams</p>
</div></section>
<div id="book"></div>
<script type="application/json" id="data">{DATA}</script>
<script>{JS}</script>
</body>
</html>
"""
open(out_path, "w", encoding="utf-8").write(page)
print("wrote", out_path, len(page), "chars;", len(units), "units;", len(fn_num), "footnotes")
