"""Check that every Hebrew or Aramaic quotation in the notes, introductions, Preface, Sources and Glossary
occurs in a source: Fränkel's text (data/he.json) or a file in sources/. Vowels, cantillation and
punctuation are ignored.

A quotation may drop a one-letter prefix of its first word (ו, ש, ד, ...), as quotations usually do.
A quotation that is not found prints a QUOTE: line. Either the quotation is wrong, or its source is not
in sources/ yet: add it to the catalogue in fetch_sources.py and fetch it. Hebrew words that are used as
terms rather than quoted from a text go in TERMS.

usage: python -I check_quotes.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # this repo's own modules (-I leaves the script folder off the path)
import content  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

# Hebrew used as a term, not quoted from a text.
TERMS = {
    "מנין שטרות",  # the later name of the Seleucid era (note "era")
    "מדיחים",  # "those who lead astray", the term of Devarim 13 (note "belial")
    "חסידים",  # "the pious", Fränkel's word for the Assideans (2:45)
    "ספר מקבים א",  # the book's title (the notice)
    "כתובים אחרונים",  # the title of Fränkel's translation (Preface, Sources)
    "הספרים החיצונים",  # the title of Kahana's edition (Sources)
    "צידון",  # Sidon (Glossary); Fränkel has it only with two prefixes, ומצידון (5:14)
    "עלמון",  # Alema (Glossary); Fränkel has it only with two prefixes, ובעלמון (5:25)
}
PREFIXES = "ושדהבכלמ"


def norm(s):
    s = re.sub(r"[\u0591-\u05bd\u05bf-\u05c7]", "", s)  # vowels and cantillation
    s = s.replace("\u05be", " ")  # maqaf
    s = re.sub(r"[^\u05d0-\u05ea ]", " ", s)  # punctuation, geresh, brackets, digits, Latin
    return " " + re.sub(r"\s+", " ", s).strip() + " "


def corpus():
    texts = []
    for book in json.load(open(ROOT / "data" / "he.json", encoding="utf-8"))["text"]:
        texts += book
    for f in sorted((ROOT / "sources").rglob("*.json")):
        for seg in json.load(open(f, encoding="utf-8"))["segments"]:
            texts += [v for k, v in seg.items() if k != "ref" and not k.endswith("_version")]
    return norm(" | ".join(texts))


def main():
    hay = corpus()
    strings = []
    for ch, C in content.CHAPTERS.items():
        strings += [(f"{ch}:{k}", t) for k, t in C.FN.items()]
        strings += [(f"{ch}:intro {i + 1}", t) for i, t in enumerate(C.INTROS)]
    strings += [(f"notice {i + 1}", t) for i, t in enumerate(content.NOTICE)]
    strings += [(f"{name} {i + 1}", t) for name, items in (("preface", content.PREFACE),
                                                           ("sources", content.SOURCES))
                for i, (_, t) in enumerate(items)]
    for head, intro, entries in content.GLOSSARY:
        strings += [(f"glossary {head}", intro)] + [(f"glossary {t}", t + " " + d) for t, d in entries]
    missing = 0
    for key, text in strings:
        for q in re.findall(r'<span lang="he" dir="rtl">(.*?)</span>', text):
            if q in TERMS:
                continue
            n = norm(q)
            if n not in hay and not any(" " + c + n[1:] in hay for c in PREFIXES):
                print(f"QUOTE: {key}: {q}")
                missing += 1
    n = sum(len(re.findall(r'lang="he"', t)) for _, t in strings)
    print(f"{n} Hebrew quotations checked, {missing} not found in data/ or sources/")


if __name__ == "__main__":
    main()
