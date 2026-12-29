"""Download the Hebrew and English text of I Maccabees from Sefaria's public export.

The Sefaria-Export GitHub repo is only an index; the text files live in a public
Google Cloud Storage bucket.

usage: python -I fetch_texts.py [dest_dir]     (default: data/)
"""
import json
import pathlib
import sys
import urllib.request

BASE = ("https://storage.googleapis.com/sefaria-export/json/"
        "Second%20Temple/Apocrypha/The%20Book%20of%20Maccabees%20I")
FILES = {"en.json": "English/merged.json", "he.json": "Hebrew/merged.json"}

dest = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "data"
dest.mkdir(parents=True, exist_ok=True)
for name, path in FILES.items():
    req = urllib.request.Request(f"{BASE}/{path}", headers={"User-Agent": "text-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    doc = json.loads(body)  # fail before writing if it isn't the expected JSON
    print(f"{name}: {doc['title']} ({doc['language']}), {len(doc['text'])} chapters")
    (dest / name).write_bytes(body)
