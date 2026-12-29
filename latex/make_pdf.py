"""Build the LaTeX prototype: content -> build/units.lua -> LuaLaTeX -> prototype.pdf -> page previews.

usage: python make_pdf.py          (not with -I: preview.py needs Playwright from the user site-packages)
"""
import os
import pathlib
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(line_buffering=True)  # keep our lines in order with the subprocesses' output
HERE = pathlib.Path(__file__).resolve().parent
BUILD = HERE / "build"


def lualatex():
    found = shutil.which("lualatex")
    if found:
        return found
    # MiKTeX installed per user (winget --scope user) is not on PATH until a new shell starts.
    guess = pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/MiKTeX/miktex/bin/x64/lualatex.exe"
    if guess.exists():
        return str(guess)
    sys.exit("lualatex not found: install MiKTeX or TeX Live (see README.md)")


if not (HERE / "fonts").is_dir():
    subprocess.run([sys.executable, "-I", "fetch_fonts.py"], cwd=HERE, check=True)
subprocess.run([sys.executable, "-I", "make_tex.py"], cwd=HERE, check=True)

BUILD.mkdir(exist_ok=True)
with open(BUILD / "run.txt", "wb") as out:
    r = subprocess.run([lualatex(), "-interaction=nonstopmode", "-halt-on-error", "-output-directory=build",
                        "prototype.tex"], cwd=HERE, stdout=out, stderr=subprocess.STDOUT)
log = (BUILD / "prototype.log").read_text(encoding="utf-8", errors="replace")
for line in log.splitlines():
    if line.startswith("[paginate]") or line.startswith("Overfull") or line.startswith("!"):
        print(re.sub(r" \[\d+$", "", line))  # the page count line runs into TeX's "[1" page marker
if r.returncode:
    sys.exit(f"lualatex failed (exit {r.returncode}); see build/prototype.log")
undefined = sorted(set(re.findall(r"Font shape `([^']+)' undefined", log)))
for shape in undefined:
    print("font shape missing:", shape)

shutil.copyfile(BUILD / "prototype.pdf", HERE / "prototype.pdf")
print("wrote", HERE / "prototype.pdf")
subprocess.run([sys.executable, "preview.py"], cwd=HERE, check=True)
