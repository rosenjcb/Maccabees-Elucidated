"""Build the book: content -> build/units.lua -> LuaLaTeX -> "I Maccabees - elucidated.pdf" -> page previews.

usage: python build.py               (not with -I: preview.py needs Playwright from the user site-packages)
       python build.py --no-preview  (skip the PNG previews; then Playwright isn't needed)
       python build.py --chapters 2  (or 2-4: only those chapters, into build/book.pdf, for a quick look;
                                      the book's PDF is left alone)
"""
import os
import pathlib
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(line_buffering=True)  # keep our lines in order with the subprocesses' output
ROOT = pathlib.Path(__file__).resolve().parent
BUILD = ROOT / "build"
PDF = ROOT / "I Maccabees - elucidated.pdf"
CHAPTERS = sys.argv[sys.argv.index("--chapters") + 1] if "--chapters" in sys.argv else None


def lualatex():
    found = shutil.which("lualatex")
    if found:
        return found
    # MiKTeX installed per user (winget --scope user) is not on PATH until a new shell starts.
    guess = pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/MiKTeX/miktex/bin/x64/lualatex.exe"
    if guess.exists():
        return str(guess)
    sys.exit("lualatex not found: install MiKTeX or TeX Live (see README.md)")


if not (ROOT / "fonts").is_dir():
    subprocess.run([sys.executable, "-I", "fetch_fonts.py"], cwd=ROOT, check=True)
subprocess.run([sys.executable, "-I", "make_tex.py"] + ([CHAPTERS] if CHAPTERS else []), cwd=ROOT, check=True)
subprocess.run([sys.executable, "-I", "check_quotes.py"], cwd=ROOT, check=True)  # quotations vs. sources/

BUILD.mkdir(exist_ok=True)
for run in (1, 2):
    with open(BUILD / "run.txt", "wb") as out:
        r = subprocess.run([lualatex(), "-interaction=nonstopmode", "-halt-on-error", "-output-directory=build",
                            "book.tex"], cwd=ROOT, stdout=out, stderr=subprocess.STDOUT)
    log = (BUILD / "book.log").read_text(encoding="utf-8", errors="replace")
    # The contents takes the pages of the front and back matter from the last run (build/pagemarks.lua):
    # when one has moved, run once more.
    if r.returncode or run == 2 or "[contents]" not in log:
        break
    print("the pages of the front or back matter have moved: running LuaLaTeX again for the contents")
for line in log.splitlines():
    if line.startswith(("[paginate]", "[contents]", "Overfull", "!")):
        print(re.sub(r"( \[\d+\]?)+$", "", line))  # the page count line runs into TeX's page markers
if r.returncode:
    sys.exit(f"lualatex failed (exit {r.returncode}); see build/book.log")
for shape in sorted(set(re.findall(r"Font shape `([^']+)' undefined", log))):
    print("font shape missing:", shape)

if CHAPTERS:
    print("wrote build/book.pdf (chapters", CHAPTERS + ")")
else:
    shutil.copyfile(BUILD / "book.pdf", PDF)
    print("wrote", PDF.name)
if "--no-preview" not in sys.argv:
    subprocess.run([sys.executable, "preview.py", str(BUILD / "book.pdf")], cwd=ROOT, check=True)
