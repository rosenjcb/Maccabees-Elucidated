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
# What each chapter tells, for the contents: one line, drawn from the chapter's introduction (INTROS[0]).
SUMMARY = {
    1: "Antiochus Epiphanes, the Hellenizers, the plunder of the Sanctuary, and the decrees",
    2: "Mattisyahu at Modiin: his lament, the revolt, and his charge to his sons",
    3: "Yehudah’s first victories, and the assembly at Mizpah",
    4: "Emmaus, Beis Tzur, and the dedication of the Altar",
    5: "The wars with Edom and Ammon, and the rescue of the Jews of Galilee and Gilead",
    6: "The death of Antiochus Epiphanes, the battle of Beis Zecharyah, and the peace",
    7: "Alcimus, Bacchides, and Nicanor’s Day",
    8: "The league with Rome",
    9: "Yehudah’s death; Yonasan in his place; the peace with Bacchides",
    10: "Yonasan made Kohen Gadol; Alexander’s wedding at Ptolemais; the battle of Azotus",
    11: "Ptolemy and Alexander, Demetrius II, Tryphon, and the plain of Chatzor",
    12: "Rome and Sparta, Hamath, the walls of Jerusalem, and Yonasan taken at Ptolemais",
    13: "Shimon succeeds Yonasan; the monument at Modiin; Gezer and the Akra taken",
    14: "Demetrius captured; the praise of Shimon; the league renewed; the decree of 18 Elul",
    15: "Antiochus VII’s letter, the siege of Dor, Rome’s letter, and Shimon’s answer to Athenobius",
    16: "The defeat of Cendebeus, Shimon murdered at Dok, and his son Yochanan",
}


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
