"""Paginate the built HTML in Chrome (print media), save the PDF and a PNG preview of every page,
and report how much blank space each page leaves above its footnotes.

usage: python render.py [index.html] [out.pdf] [previews_dir]
defaults: build/index.html "I Maccabees 1 - elucidated.pdf" build/pages
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
args = sys.argv[1:]
src = pathlib.Path(args[0]) if len(args) > 0 else ROOT / "build" / "index.html"
pdf = pathlib.Path(args[1]) if len(args) > 1 else ROOT / "I Maccabees 1 - elucidated.pdf"
shots = pathlib.Path(args[2]) if len(args) > 2 else ROOT / "build" / "pages"
shots.mkdir(parents=True, exist_ok=True)

GAPS = """[...document.querySelectorAll('#book .page')].map(
  p => Math.round(p.querySelector('.sp').getBoundingClientRect().height))"""

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")  # uses the installed Google Chrome
    pg = b.new_page(viewport={"width": 700, "height": 1000})
    pg.emulate_media(media="print")  # measure with the same layout that gets printed
    pg.goto(src.resolve().as_uri(), wait_until="networkidle")
    pg.wait_for_function("window.__done === true", timeout=180000)
    report = pg.evaluate("window.__report")
    print("pages:", report["pages"], "| overflowing pages:", report["overflow"] or "none")
    print("blank px above footnotes, by page:", pg.evaluate(GAPS))
    pg.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
    pages = pg.locator(".page")
    for i in range(pages.count()):
        pages.nth(i).screenshot(path=str(shots / f"p{i:02d}.png"))
    b.close()
print("saved", pdf)
