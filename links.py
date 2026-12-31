"""The links of the PDF: each citation in the notes, introductions, Preface and back matter becomes a link.

- A reference to this book (4:56, v. 12, vv. 3–9, ch. 8, chs. 10–11, chapter 6) links to that verse or chapter
  in the edition itself. Verses are numbered as Sefaria numbers them, as everywhere in the book.
- A reference to another work (<i>Daniel</i> 11:31, <i>Shabbos</i> 21b, <i>Antiquities</i> 12.5.4) links to
  that passage on Sefaria. <i>II Maccabees</i> links to the chapter only: Sefaria has it in Fränkel's
  translation, whose verse numbers are not the standard ones that the notes cite.

`link(text, ch, where)` puts <a href="..."> around each citation in a string of the notes' HTML subset; an
href is "#v.C.V" (a verse), "#c.C" (a chapter) or a Sefaria URL. A bare reference (11:28, 12.6.2, 9a) belongs
to the work cited just before it when nothing but punctuation, "and" or "cf." stands between them, as in
(<i>Shemos</i> 25:23–40; 30:1–10); otherwise a chapter-and-verse reference is to this book. Where that rule
is wrong, OVERRIDE says which work a reference belongs to.

usage: python -I links.py           list every citation and where it links, to review them
       python -I links.py --check   also ask Sefaria whether each of its references exists (needs internet)
"""
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent

# The names the notes cite, as Sefaria titles them.
SCRIPTURE = {
    "Bereishis": "Genesis", "Shemos": "Exodus", "Vayikra": "Leviticus", "Bamidbar": "Numbers",
    "Devarim": "Deuteronomy", "Yehoshua": "Joshua", "Shoftim": "Judges", "I Shmuel": "I Samuel",
    "II Shmuel": "II Samuel", "I Melachim": "I Kings", "II Melachim": "II Kings", "Yeshayahu": "Isaiah",
    "Yirmiyahu": "Jeremiah", "Yechezkel": "Ezekiel", "Hoshea": "Hosea", "Yoel": "Joel", "Amos": "Amos",
    "Ovadiah": "Obadiah", "Yonah": "Jonah", "Michah": "Micah", "Nachum": "Nahum", "Chavakuk": "Habakkuk",
    "Tzefaniah": "Zephaniah", "Chaggai": "Haggai", "Zechariah": "Zechariah", "Malachi": "Malachi",
    "Tehillim": "Psalms", "Mishlei": "Proverbs", "Iyov": "Job", "Shir HaShirim": "Song of Songs",
    "Rus": "Ruth", "Eichah": "Lamentations", "Koheles": "Ecclesiastes", "Esther": "Esther",
    "Daniel": "Daniel", "Ezra": "Ezra", "Nechemiah": "Nehemiah", "I Divrei HaYamim": "I Chronicles",
    "II Divrei HaYamim": "II Chronicles",
}
TRACTATES = {  # cited by folio (69a): the Bavli; by chapter and mishnah (2:3): the Mishnah
    "Avodah Zarah": "Avodah Zarah", "Avos": "Avot", "Bava Kamma": "Bava Kamma", "Bava Metzia": "Bava Metzia",
    "Berachos": "Berakhot", "Chagigah": "Chagigah", "Eruvin": "Eruvin", "Gittin": "Gittin",
    "Kiddushin": "Kiddushin", "Megillah": "Megillah", "Menachos": "Menachot", "Middos": "Middot",
    "Parah": "Parah", "Pesachim": "Pesachim", "Rosh Hashanah": "Rosh Hashanah", "Sanhedrin": "Sanhedrin",
    "Shabbos": "Shabbat", "Sotah": "Sotah", "Succah": "Sukkah", "Taanis": "Taanit", "Tamid": "Tamid",
    "Yoma": "Yoma",
}
OTHER = {  # cited by chapter and section, or book, chapter and section
    "Bereishis Rabbah": "Bereshit Rabbah", "Vayikra Rabbah": "Vayikra Rabbah", "Eichah Rabbah": "Eikhah Rabbah",
    "Hilchos Chanukah": "Mishneh Torah, Scroll of Esther and Hanukkah", "Hilchos Taaniyos": "Mishneh Torah, Fasts",
    "Hilchos Melachim": "Mishneh Torah, Kings and Wars",
    "Antiquities": "The Antiquities of the Jews", "War": "The War of the Jews", "Jewish War": "The War of the Jews",
    "Against Apion": "Against Apion",
    "II Maccabees": "The Book of Maccabees II",
}
JOSEPHUS = {"Antiquities", "War", "Jewish War", "Against Apion"}
WORKS = {  # works named without a reference: the title links to the work
    "Seder Olam": "Seder Olam Rabbah", "Megillas Antiochus": "Megillat Antiochus",
    "Megillas Taanis": "Megillat Ta'anit",
    "Al HaNissim": "Siddur Ashkenaz, Shabbat, Minchah, Amidah, Thanksgiving, Al Hanisim for Chanukkah",
}

# Bare references that the rule in the docstring gets wrong: (where, reference) -> the work they belong to,
# as the notes name it ("I Maccabees" for this book), or (work, reference), or None for no link. `where` is
# as `python -I links.py` prints it.
OVERRIDE = {
    ("1:amos", "4"): "I Maccabees", ("1:amos", "4:56"): "I Maccabees",
    ("4:sea", "3:14"): "I Maccabees", ("4:shabbos", "3:40"): "I Maccabees", ("4:david", "3:18"): "I Maccabees",
    ("9:yochanan", "5:24"): "I Maccabees",
    ("5:psalm", "6"): ("Tehillim", "83:6"), ("5:psalm", "7–8"): ("Tehillim", "83:7–8"),
    ("5:yekar", "8:16"): "Esther", ("5:yekar", "9:4"): "Esther",
    ("6:y150", "9:1"): "Yechezkel", ("6:y150", "9:2"): "Yechezkel",
    ("6:daniel", "11:40"): "Daniel",
    ("7:sancheriv", "19:19"): "II Melachim",
    ("7:golyas", "17:54"): "I Shmuel",
    ("9:navi", "30"): ("Seder Olam", "30"),
    ("10:feint", "31:1"): "Yeshayahu",
    ("11:yekar", "8:16"): "Esther", ("11:yekar", "6:3"): "Esther",
    ("12:tyaga", "7:4"): "Yehoshua",
    ("preface", "4:59"): None,  # the standard numbering, not this book's; "preface" is any of its paragraphs
}

SEFARIA = "https://www.sefaria.org/"
REF = r"\d+(?:[:.]\d+)*[ab]?(?:[–-]\d+(?:[:.]\d+)*[ab]?)?"
NAMED = (r"(?P<pre>\b(?:Rashi|Radak|Ramban) on |\bMishnah |\bTosefta |\bYerushalmi )?"
         r"<i>(?P<name>[^<]+?)</i>(?:(?P<gap>\s+)(?P<ref>" + REF + r")"
         r"(?P<more>(?:,\s\d+(?:[–-]\d+)?(?=[);,]))*)(?![\w:.–-]*\d))?")  # more verses: 8:8, 21
PATTERN = re.compile(
    NAMED
    + r"|(?P<vw>\bvv?\.\s)(?P<vref>\d+(?:[–-]\d+)?(?:,\s\d+(?:[–-]\d+)?)*)"
    + r"|(?P<cw>\b(?:chs?\.|[Cc]hapters?)\s)(?P<cref>\d+(?:[–-]\d+)?(?:(?:,\s|\sand\s)\d+(?:[–-]\d+)?)*)"
    + r"|(?<![\w:.–-])(?P<bare>\d+:\d+(?:[–-]\d+(?::\d+)?)?(?:,\s\d+(?:[–-]\d+)?(?=[);,]))*)(?!\w|:\d)"
    + r"|(?<![\w:.–-])(?P<jbare>\d+\.\d+(?:\.\d+)?(?:[–-]\d+)?)(?![\d])"
    + r"|(?<![\w:.–-])(?P<daf>\d+[ab])\b"
)
PROTECTED = re.compile(r'<span lang="he"[^>]*>.*?</span>|<a\s[^>]*>.*?</a>')
CONTINUES = re.compile(r"(?:\s|[,;()]|\band\b|\bcf\.|\bsee\b|\balso\b)*")

_verses = None
overridden = set()  # the OVERRIDE keys used, so that one left stale by an edit is reported


def verses():
    """Chapter -> number of verses of I Maccabees, in Sefaria's numbering (data/en.json)."""
    global _verses
    if _verses is None:
        text = json.load(open(ROOT / "data" / "en.json", encoding="utf-8"))["text"]
        _verses = {c + 1: len(v) for c, v in enumerate(text)}
    return _verses


def sefaria(title, ref=""):
    ref = ref.replace("–", "-").replace(":", ".")
    return SEFARIA + (title + ("." + ref if ref else "")).replace(" ", "_") + "?lang=bi"


def work_of(pre, name, ref):
    """(kind, Sefaria title) for a cited name, or None if it is not one this module knows."""
    pre = (pre or "").strip()
    if pre in ("Rashi on", "Radak on", "Ramban on") and name in SCRIPTURE:
        return "scripture", pre + " " + SCRIPTURE[name]
    if name in SCRIPTURE:
        return "scripture", SCRIPTURE[name]
    if name in TRACTATES:
        t = TRACTATES[name]
        if pre == "Tosefta":
            return "mishnah", f"Tosefta {t} (Lieberman)"
        if pre == "Yerushalmi":
            return "mishnah", f"Jerusalem Talmud {t}"
        if ref and re.search(r"\d[ab]$", ref.split("–")[0]):
            return "bavli", t
        return "mishnah", "Pirkei Avot" if t == "Avot" else "Mishnah " + t
    if name in OTHER:
        return ("josephus" if name in JOSEPHUS else "other"), OTHER[name]
    return None


def internal(ref, ch):
    """The href of a reference to this book, or None if there is no such verse or chapter."""
    m = re.match(r"(\d+)(?::(\d+))?", ref)
    c, v = int(m.group(1)), m.group(2)
    if c not in verses() or (v is not None and not 1 <= int(v) <= verses()[c]):
        return None
    return f"#v.{c}.{v}" if v else f"#c.{c}"


def follows(text, last, start):
    """Whether a bare reference at `start` belongs to the work cited or named last: nothing but punctuation,
    "and" or "cf." stands between them, or they are in the same sentence and nothing says "this book"."""
    if not last:
        return False
    gap = text[last[2]:start]
    if CONTINUES.fullmatch(gap):
        return True
    gap = re.sub(r"<[^>]+>", "", PROTECTED.sub("HEB", gap))
    gap = re.sub(r"\b(?:cf|chs?|vv?|i\.e|e\.g|lit|ibid|viz)\.", "", gap)
    return not re.search(r"[.!?][”’)]*\s+[A-Z“‘(]|this book|\bhere\b", gap)


def link(text, ch=None, where="", log=None):
    """`text` with each citation wrapped in <a href="...">. `ch` is the chapter whose notes these are
    (for "v. 12"); `log`, a list, gets a (where, citation, href, context) for each."""
    protected = [(m.start(), m.end()) for m in PROTECTED.finditer(text)]
    out, pos = [], 0
    last = None  # (kind, Sefaria title, end) of the work cited or named last
    last_josephus = last_bavli = None

    def emit(start, end, href, shown):
        nonlocal pos
        out.append(text[pos:start])
        out.append(f'<a href="{href}">{text[start:end]}</a>' if href else text[start:end])
        if log is not None:
            before = re.sub(r"<[^>]+>", "", PROTECTED.sub("HEB", text[max(0, start - 100):start]))
            log.append((where, shown, href, before[-70:]))
        pos = end

    def other(title, kind, ref):
        if title == "The Book of Maccabees II":  # Sefaria has Fränkel's numbering: link the chapter
            ref = ref.split(":")[0]
        return sefaria(title, ref)

    for m in PATTERN.finditer(text):
        if any(a <= m.start() < b for a, b in protected) or m.start() < pos:
            continue
        g = m.groupdict()
        if g["name"] is not None:
            name = g["name"].rstrip(",;.: ")
            if name in WORKS and not g["ref"]:
                last = ("work", WORKS[name], m.end())
                emit(m.start(), m.end(), sefaria(WORKS[name]), name)
                continue
            w = work_of(g["pre"], name, g["ref"])
            if w:
                last = (w[0], w[1], m.end())  # cited, or only named, as <i>II Maccabees,</i> who tells ...
                if w[0] == "josephus":
                    last_josephus = w[1]
                if w[0] == "bavli":
                    last_bavli = w[1]
            if w and g["ref"]:
                emit(m.start(), m.end("ref"), other(w[1], w[0], g["ref"]), f"{g['pre'] or ''}{name} {g['ref']}")
                # more verses (or sections) of the same chapter: Daniel 8:8, 21
                first = g["ref"].split("–")[0]
                cut = max(first.rfind(":"), first.rfind("."))
                for it in re.finditer(r"\d+(?:[–-]\d+)?", g["more"] or ""):
                    r = first[:cut + 1] + it.group() if cut >= 0 else it.group()
                    emit(m.start("more") + it.start(), m.start("more") + it.end(), other(w[1], w[0], r),
                         f"{name} {r}")
            continue
        # A bare reference: to the work just cited, or (chapter and verse) to this book.
        key = next(k for k in ("vref", "cref", "bare", "jbare", "daf") if g[k])
        s, e = m.start(key), m.end(key)
        cont = follows(text, last, m.start()) and key != "vref"  # v. 12 is this chapter's
        k = next((k for k in ((where, g[key]), (where.split(" ")[0], g[key])) if k in OVERRIDE), None)
        overridden.add(k)
        forced = OVERRIDE[k] if k else "?"
        if forced is None:
            emit(s, e, None, g[key])
            continue
        if forced == "I Maccabees":
            cont = False
        elif forced != "?":
            work, ref = forced if isinstance(forced, tuple) else (forced, g[key])
            kind, title = work_of("", work, ref) or ("work", WORKS[work])
            emit(s, e, other(title, kind, ref), f"{g[key]} [{work} {ref}]")
            last = (kind, title, e)
            continue
        if key == "daf":  # a folio: of the tractate cited last, as "the Talmud there ... (9a)"
            if last_bavli:
                emit(s, e, sefaria(last_bavli, g[key]), g[key])
                last = ("bavli", last_bavli, e)
            continue
        if key == "jbare":
            title = last[1] if cont and last[0] == "josephus" else last_josephus
            if title:
                emit(s, e, sefaria(title, g[key]), g[key])
                last = ("josephus", title, e)
            continue
        if key == "vref":  # verses of this chapter of this book
            for it in re.finditer(r"\d+(?:[–-]\d+)?", g[key]):
                href = internal(f"{ch}:{it.group().split('–')[0]}", ch) if ch else None
                emit(s + it.start(), s + it.end(), href, f"v. {it.group()} (ch. {ch})")
            continue
        if key == "cref":  # chapters: of the work just named, as Seder Olam (ch. 30), or of this book
            for it in re.finditer(r"\d+(?:[–-]\d+)?", g[key]):
                first = it.group().split("–")[0]
                if cont and last[0] != "bavli":
                    href = other(last[1], last[0], first)
                else:
                    href = internal(first, ch)
                emit(s + it.start(), s + it.end(), href, g["cw"] + it.group())
            if cont:
                last = (last[0], last[1], e)
            continue
        # chapter and verse, perhaps with more verses of the same chapter: 10:20, 96
        parts = list(re.finditer(r"\d+:\d+(?:[–-]\d+(?::\d+)?)?|\d+(?:[–-]\d+)?", g[key]))
        chap = parts[0].group().split(":")[0]
        for i, it in enumerate(parts):
            r = it.group() if i == 0 else f"{chap}:{it.group()}"
            if cont and last[0] not in ("bavli", "josephus"):
                href = other(last[1], last[0], r)
            else:
                href = internal(r, ch)
            emit(s + it.start(), s + it.end(), href, r)
        if cont:
            last = (last[0], last[1], e)
    out.append(text[pos:])
    return "".join(out)


def everything():
    """(where, text, chapter) for every string that gets links."""
    sys.path.insert(0, str(ROOT))
    from content import CHAPTERS, GLOSSARY, PREFACE, SOURCES
    for ch, C in CHAPTERS.items():
        for i, t in enumerate(C.INTROS):
            yield f"{ch}:intro {i + 1}", t, ch
        for k, t in C.FN.items():
            yield f"{ch}:{k}", t, ch
    for name, items in (("preface", PREFACE), ("sources", SOURCES)):
        for i, (_, t) in enumerate(items):
            yield f"{name} {i + 1}", t, None
    for head, intro, entries in GLOSSARY:
        yield f"glossary {head}", intro, None
        for t, d in entries:
            yield f"glossary {t}", d, None


def check(urls):
    """Ask Sefaria whether each reference exists (a work named without a reference: whether the work does).
    Prints the ones it doesn't know."""
    from concurrent.futures import ThreadPoolExecutor

    def missing(url):
        tref = url[len(SEFARIA):].split("?")[0].replace("_", " ")
        if tref in WORKS.values() and "," not in tref:
            api = SEFARIA + "api/v2/index/" + urllib.parse.quote(tref)
        else:
            api = SEFARIA + "api/v3/texts/" + urllib.parse.quote(tref.replace(".", " ", 1)
                                                                  if re.search(r"\.\d", tref) else tref)
        try:
            req = urllib.request.Request(api, headers={"User-Agent": "maccabees-elucidated link check"})
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
            return None if "error" not in d and (d.get("versions") or d.get("title")) else (tref, d.get("error"))
        except Exception as e:  # noqa: BLE001
            return tref, str(e)

    with ThreadPoolExecutor(4) as pool:
        bad = [r for r in pool.map(missing, sorted(urls)) if r]
    for tref, err in bad:
        print("SEFARIA:", tref, "|", err)
    print(f"{len(urls)} Sefaria references checked, {len(bad)} not found")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    log = []
    for where, text, ch in everything():
        link(text, ch, where, log)
    for where, shown, href, before in log:
        print(f"{where} | {shown} -> {href}")
        if "-v" in sys.argv:
            print(f"      ...{before}[{shown}]")
    print(len(log), "citations,", sum(1 for x in log if x[2] is None), "without a link")
    for k in OVERRIDE.keys() - overridden:
        print("OVERRIDE not used (the note or its reference has changed):", k)
    if "--check" in sys.argv:
        check({h for _, _, h, _ in log if h and h.startswith(SEFARIA)})
