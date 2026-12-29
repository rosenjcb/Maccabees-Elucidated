"""Render each page of a PDF to PNG, using pdf.js inside Chrome (no PDF tools need installing).

usage: python preview.py [file.pdf] [out_dir] [scale]   (default: build/prototype.pdf build/pages 1.5)
"""
import base64
import pathlib
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
pdf = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "build" / "prototype.pdf"
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "build" / "pages"
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
out.mkdir(parents=True, exist_ok=True)
PDFJS = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174"

RENDER = """async ([b64, worker, scale]) => {
  pdfjsLib.GlobalWorkerOptions.workerSrc = worker;
  const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
  const doc = await pdfjsLib.getDocument({data: bytes}).promise;
  const pages = [];
  for (let i = 1; i <= doc.numPages; i++) {
    const page = await doc.getPage(i);
    const vp = page.getViewport({scale});
    const c = document.createElement('canvas'); c.width = vp.width; c.height = vp.height;
    await page.render({canvasContext: c.getContext('2d'), viewport: vp}).promise;
    pages.push(c.toDataURL('image/png').split(',')[1]);
  }
  return pages;
}"""

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page()
    pg.set_content(f'<script src="{PDFJS}/pdf.min.js"></script>', wait_until="networkidle")
    pages = pg.evaluate(RENDER, [base64.b64encode(pdf.read_bytes()).decode(), f"{PDFJS}/pdf.worker.min.js", scale])
    b.close()
for i, data in enumerate(pages, 1):
    (out / f"p{i:02d}.png").write_bytes(base64.b64decode(data))
print(f"{len(pages)} pages -> {out}")
