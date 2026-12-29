"""Load and normalize the Sefaria texts, and check the content against them."""
import json
import re


def load(p):
    return json.load(open(p, encoding="utf-8"))["text"][0]


def clean_en(s):
    return re.sub(r"\s+", " ", s).strip()


def clean_he(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"(?<=[\u05d0-\u05ea])-(?=[\u05d0-\u05ea])", "\u05be", s)  # hyphen -> maqaf
    s = re.sub(r"(?<=[\u05d0-\u05ea])'", "\u05f3", s)  # apostrophe -> geresh
    return s.replace(" - ", " \u2014 ")


def load_texts(en_path, he_path):
    EN = [clean_en(v) for v in load(en_path)]
    HE = [clean_he(v) for v in load(he_path)]
    assert len(EN) == len(HE) == 62
    return EN, HE


def gem(n):
    ones, tens = "אבגדהוזחט", "יכלמנסעפצ"
    if n in (15, 16):
        return {15: "טו", 16: "טז"}[n]
    s = ""
    if n >= 10:
        s += tens[n // 10 - 1]
        n %= 10
    if n:
        s += ones[n - 1]
    return s


def fn_order(SECTIONS, INTROS, A):
    """Footnote key -> number, in order of first citation."""
    order = {}
    for si, (a, b) in enumerate(SECTIONS):
        texts = [INTROS[si]] + [e for v in range(a, b + 1) for _, e in A[v]]
        for t in texts:
            for k in re.findall(r"\{fn:(\w+)\}", t):
                order.setdefault(k, len(order) + 1)
    return order


def check(EN, HE, SECTIONS, INTROS, A, FN):
    """Return a list of problems: Hebrew that doesn't match Fränkel, bold text that isn't Brenton's,
    Brenton words left unused, and footnotes that are undefined or never cited."""
    problems = []
    for a, b in SECTIONS:
        sec_text = " ".join(EN[v - 1] for v in range(a, b + 1))
        used = [False] * len(sec_text)
        for v in range(a, b + 1):
            if " ".join(h for h, _ in A[v]) != HE[v - 1]:
                problems.append(f"Hebrew mismatch v{v}")
            for _, e in A[v]:
                for chunk in re.findall(r"«(.*?)»", e):
                    start = 0
                    while True:
                        j = sec_text.find(chunk, start)
                        if j < 0:
                            problems.append(f"v{v}: bold not in English: {chunk!r}")
                            break
                        if not any(used[j:j + len(chunk)]):
                            used[j:j + len(chunk)] = [True] * len(chunk)
                            break
                        start = j + 1
        leftover = "".join(c if not u else "\0" for c, u in zip(sec_text, used))
        words = [w for w in re.split(r"\0+", leftover) if re.search(r"\w", w)]
        if words:
            problems.append(f"section {a}-{b}: English not used: {words}")
    cited = fn_order(SECTIONS, INTROS, A)
    if set(cited) - set(FN):
        problems.append(f"footnotes cited but not defined: {sorted(set(cited) - set(FN))}")
    if set(FN) - set(cited):
        problems.append(f"footnotes never cited: {sorted(set(FN) - set(cited))}")
    return problems
