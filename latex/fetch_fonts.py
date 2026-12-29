"""Download static TTFs of Frank Ruhl Libre and STIX Two Text (SIL Open Font License) into latex/fonts/.

Google Fonts serves one static .ttf per weight to clients that don't ask for woff2, which is what
LuaLaTeX needs. Files are named like FrankRuhlLibre-500.ttf and STIXTwoText-400italic.ttf.

usage: python -I fetch_fonts.py
"""
import pathlib
import re
import urllib.request

CSS = ("https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;600;700;800"
       "&family=STIX+Two+Text:ital,wght@0,400;0,700;1,400;1,700")
DEST = pathlib.Path(__file__).resolve().parent / "fonts"
DEST.mkdir(exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "font-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


css = get(CSS).decode("utf-8")
for block in re.findall(r"@font-face\s*{(.*?)}", css, re.S):
    family = re.search(r"font-family:\s*'([^']+)'", block).group(1).replace(" ", "")
    style = re.search(r"font-style:\s*(\w+)", block).group(1)
    weight = re.search(r"font-weight:\s*(\d+)", block).group(1)
    url = re.search(r"url\((https://[^)]+\.ttf)\)", block).group(1)
    data = get(url)
    if data[:4] not in (b"\x00\x01\x00\x00", b"true", b"OTTO"):
        raise SystemExit(f"not a font file: {url}")
    name = f"{family}-{weight}{'italic' if style == 'italic' else ''}.ttf"
    (DEST / name).write_bytes(data)
    print(f"{name}: {len(data):,} bytes")
