"""Load and normalize the Sefaria texts, and check the content against them."""
import json
import re


def load(p, chapter):
    return json.load(open(p, encoding="utf-8"))["text"][chapter - 1]


def clean_en(s):
    return re.sub(r"\s+", " ", s).strip()


def clean_he(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"(?<=[\u05d0-\u05ea])-(?=[\u05d0-\u05ea])", "\u05be", s)  # hyphen -> maqaf
    s = re.sub(r"(?<=[\u05d0-\u05ea])'", "\u05f3", s)  # apostrophe -> geresh
    return s.replace(" - ", " \u2014 ")


def load_texts(en_path, he_path, chapter):
    """The chapter's verses, English and Hebrew, as lists (verse v is index v - 1)."""
    EN = [clean_en(v) for v in load(en_path, chapter)]
    HE = [clean_he(v) for v in load(he_path, chapter)]
    assert len(EN) == len(HE) > 0, (chapter, len(EN), len(HE))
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


def brenton_chunks(e):
    """The pieces of Brenton's text in one unit's English markup: each «...» chunk, read whole (the
    ‹...› inside it are Brenton's words too, printed in regular type), and each ‹...› outside them."""
    chunks = [c.replace("‹", "").replace("›", "") for c in re.findall(r"«(.*?)»", e)]
    return chunks + re.findall(r"‹(.*?)›", re.sub(r"«.*?»", "", e))


def markup_problems(e):
    """Unbalanced «» or ‹› in one unit's English markup."""
    out = []
    rest = re.sub(r"«[^«»]*»", "", e)
    if "«" in rest or "»" in rest:
        out.append(f"unbalanced «»: {e!r}")
    for c in re.findall(r"«([^«»]*)»", e) + [rest]:
        if re.sub(r"‹[^‹›]*›", "", c).count("‹") or re.sub(r"‹[^‹›]*›", "", c).count("›"):
            out.append(f"unbalanced ‹›: {e!r}")
    return out


def check(EN, HE, SECTIONS, INTROS, A, FN):
    """Return a list of problems: Hebrew that doesn't match Fränkel, bold text that isn't Brenton's,
    Brenton words left unused, and footnotes that are undefined or never cited."""
    problems = []
    for a, b in SECTIONS:
        sec_text = " ".join(EN[v - 1] for v in range(a, b + 1))
        used = [False] * len(sec_text)
        for v in range(a, b + 1):
            if v not in A:
                problems.append(f"verse {v} missing")
                continue
            if " ".join(h for h, _ in A[v]) != HE[v - 1]:
                problems.append(f"Hebrew mismatch v{v}")
            for _, e in A[v]:
                problems += [f"v{v}: {p}" for p in markup_problems(e)]
                for chunk in brenton_chunks(e):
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
        # A bare number left over is a verse number that Sefaria's merge left inside Brenton's text
        # (7:3, 9:68, 13:7), not a word of the translation.
        words = [w for w in re.split(r"\0+", leftover)
                 if re.search(r"\w", w) and not re.fullmatch(r"\s*\d+\s*", w)]
        if words:
            problems.append(f"section {a}-{b}: English not used: {words}")
    covered = [v for a, b in SECTIONS for v in range(a, b + 1)]
    if covered != list(range(1, len(HE) + 1)):
        problems.append(f"sections cover verses {covered[0]}-{covered[-1]} with gaps or overlaps, "
                        f"not 1-{len(HE)}")
    if len(INTROS) != len(SECTIONS):
        problems.append(f"{len(INTROS)} introductions for {len(SECTIONS)} sections")
    cited = fn_order(SECTIONS, INTROS, A)
    if set(cited) - set(FN):
        problems.append(f"footnotes cited but not defined: {sorted(set(cited) - set(FN))}")
    if set(FN) - set(cited):
        problems.append(f"footnotes never cited: {sorted(set(FN) - set(cited))}")
    return problems
