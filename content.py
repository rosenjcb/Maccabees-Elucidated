"""The edition's content: the chapters (chapters/chNN.py) and the closing sources paragraph.

usage: from content import CHAPTERS, END
"""
from chapters import load

CHAPTERS = load()

END = ("<b>Sources.</b> Hebrew text: Y. S. Fränkel, <i>Kesuvim Acharonim</i> (Leipzig, 1830), public domain; "
       "digitized by Da’at and published by Sefaria. English text: the version that Sefaria (sefaria.org) "
       "publishes as “Brenton’s Septuagint,” taken from Wikisource, with 2:57 from its “Brenton’s Septuagint — "
       "updated”; both are licensed CC BY-SA and reproduced here under the same license. Both texts were taken "
       "from Sefaria’s public text export. The elucidation, footnotes and diagrams were prepared for this "
       "edition. Quotations from the Talmud, Midrash, Josephus and other works were checked against the texts "
       "published by Sefaria, and the Greek of I and II Maccabees against Rahlfs’s Septuagint.")
