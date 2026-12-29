"""Render the pages of a PDF to PNG, using pdf.js inside Chrome (no PDF tools need installing).

usage: python preview.py [file.pdf] [out_dir] [scale] [first-last]
       (default: the book, build/pages, 1.5, every page; pages are numbered from 1, the title page)
"""
import base64
import pathlib
import shutil
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
pdf = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "I Maccabees - elucidated.pdf"
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "build" / "pages"
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
first, _, last = (sys.argv[4] if len(sys.argv) > 4 else "1-0").partition("-")
if len(sys.argv) <= 4 and out.is_dir():
    shutil.rmtree(out)  # a full render replaces the old pages, so none are left over from a longer book
out.mkdir(parents=True, exist_ok=True)
PDFJS = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174"

OPEN = """async ([b64, worker]) => {
  pdfjsLib.GlobalWorkerOptions.workerSrc = worker;
  const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
  window.doc = await pdfjsLib.getDocument({data: bytes}).promise;
  return window.doc.numPages;
}"""
RENDER = """async ([i, scale]) => {
  const page = await window.doc.getPage(i);
  const vp = page.getViewport({scale});
  const c = document.createElement('canvas'); c.width = vp.width; c.height = vp.height;
  await page.render({canvasContext: c.getContext('2d'), viewport: vp}).promise;
  return c.toDataURL('image/png').split(',')[1];
}"""

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page()
    pg.set_content(f'<script src="{PDFJS}/pdf.min.js"></script>', wait_until="networkidle")
    n = pg.evaluate(OPEN, [base64.b64encode(pdf.read_bytes()).decode(), f"{PDFJS}/pdf.worker.min.js"])
    pages = range(int(first), min(int(last or first), n) + 1 if last != "0" else n + 1)
    for i in pages:
        (out / f"p{i:03d}.png").write_bytes(base64.b64decode(pg.evaluate(RENDER, [i, scale])))
    b.close()
print(f"{len(pages)} of {n} pages -> {out}")
