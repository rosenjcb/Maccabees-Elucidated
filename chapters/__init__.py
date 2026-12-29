"""The chapters of the edition, one module each: chapters/ch01.py, chapters/ch02.py, ...

Each module defines:
  SECTIONS  verse ranges; each section begins a new paragraph
  INTROS    one bracketed introduction per section; the first is the chapter introduction
  A         verse number -> list of (Hebrew phrase, English markup) units, in Hebrew order
  FN        footnote text by key; keys are local to the chapter, and notes are numbered per chapter
  FIGS      (optional) diagrams by footnote key, in LaTeX

Notes and introductions use a small HTML subset (<i>, <b> and the he() span), which make_tex.py converts
to LaTeX.
"""
import html
import importlib
import pathlib
import re

HE_ORDINAL = {1: "ראשון", 2: "שני", 3: "שלישי", 4: "רביעי", 5: "חמישי", 6: "שישי", 7: "שביעי",
              8: "שמיני", 9: "תשיעי", 10: "עשירי", 11: "אחד עשר", 12: "שנים עשר", 13: "שלושה עשר",
              14: "ארבעה עשר", 15: "חמישה עשר", 16: "שישה עשר"}
EN_ORDINAL = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight",
              9: "Nine", 10: "Ten", 11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen",
              15: "Fifteen", 16: "Sixteen"}


def E(s):
    return html.escape(s, quote=False)


def he(s):
    return f'<span lang="he" dir="rtl">{E(s)}</span>'


def load(only=None):
    """Chapter number -> module, for every chapters/chNN.py (or only those in `only`)."""
    out = {}
    for f in sorted(pathlib.Path(__file__).parent.glob("ch[0-9][0-9].py")):
        n = int(re.search(r"\d+", f.stem).group())
        if only is None or n in only:
            m = importlib.import_module(f"chapters.{f.stem}")
            if not hasattr(m, "FIGS"):
                m.FIGS = {}
            out[n] = m
    return out
