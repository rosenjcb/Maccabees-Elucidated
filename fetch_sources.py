"""Download the reference library in sources/: rabbinic, Josephan, scriptural and Greek texts that bear on
I Maccabees, with the edition, translator and license of each.

Most texts come from Sefaria's API; the Greek of I Maccabees comes from Greek Wikisource (Rahlfs).
Each source becomes one JSON file, and sources/README.md is written from the catalogue below, so the
index always matches the files. The catalogue's "about" lines and verse lists were written for this
project; everything under "segments" in the JSON files is the published text.

usage: python -I fetch_sources.py [key ...]     (default: everything; a key is a file path such as
                                                 bavli/shabbat-21b, or a folder such as bavli)
       python -I fetch_sources.py --readme      (only rewrite sources/README.md from the catalogue)
"""
import datetime
import html.parser
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent / "sources"
UA = {"User-Agent": "maccabees-elucidated-source-fetch/1.0 (research; one request at a time)"}
sys.stdout.reconfigure(encoding="utf-8")

# Preferred versions, by kind of text. Each key of the output segments maps to (Sefaria language, version
# titles in order of preference[, False]). If none of them has the passage, Sefaria's primary version is
# taken, unless it is machine-translated or the tuple ends with False. Licenses are recorded per file; a
# segment taken from another version than the file's names it in "<key>_version".
TALMUD = {"he": ("hebrew", ["Wikisource Talmud Bavli", "William Davidson Edition - Aramaic"]),
          "en": ("english", ["William Davidson Edition - English"])}
MISHNAH = {"he": ("hebrew", ["Mishnah, ed. Romm, Vilna 1913", "Torat Emet 357"]), "en": ("english", ["Mishnah Yomit by Dr. Joshua Kulp"])}
TANAKH = {"he": ("hebrew", ["Tanach with Text Only"]),
          "en": ("english", ["The Holy Scriptures: A New Translation (JPS 1917)"])}
RABBAH = {"he": ("hebrew", ["Midrash Rabbah -- TE"]), "en": ("english", ["The Sefaria Midrash Rabbah, 2022"])}
DEFAULT = {"he": ("hebrew", []), "en": ("english", [])}

# I Maccabees chapter 1 verses are in Sefaria's numbering (62 verses), as in data/ and content.py.
CATALOGUE = [
    # --- The book itself, in other forms -------------------------------------------------------------
    dict(path="maccabees/1-maccabees-greek-rahlfs", wikisource="Μακκαβαίων Α' (Rahlfs)",
         book="1 Maccabees", min_verses=900,
         title="I Maccabees in Greek (Septuagint, ed. Rahlfs 1935)",
         bears_on="the whole book; ch. 1 has 64 verses here (see the verse map below)",
         about="The oldest surviving text of the book: the Greek from which Brenton and Fränkel both translate. "
               "Check any note that says what “the Greek” has against this."),
    dict(path="maccabees/1-maccabees-kahana", refs=["The Book of Maccabees I (Kahana Translation)"],
         versions={"he": ("hebrew", ["ספר המקבים"])},
         title="I Maccabees, Hebrew translation of Avraham Kahana (HaSefarim HaChitzonim, 1937)",
         bears_on="the whole book",
         about="A second, later Hebrew translation from the Greek, with Kahana's bracketed readings. Compare "
               "it with Fränkel where the two differ or where Fränkel's phrasing is unclear. Never replace "
               "Fränkel's text with it."),
    dict(path="maccabees/2-maccabees", refs=["The Book of Maccabees II"],
         versions={"he": ("hebrew", ["כתובים אחרונים - יצחק זעקיל פרענקיל"]),
                   "en": ("english", ["Sefaria Community Translation"])},
         title="II Maccabees (Fränkel's Hebrew; Sefaria community English)",
         bears_on="as for the Greek of II Maccabees below, but under Fränkel's own verse numbers",
         about="An independent account of the same events, with more detail on the Hellenizing high priests "
               "and on the martyrs. Fränkel's verse numbers here often differ from the standard ones (his 4:14 "
               "is the gymnasium of 4:12); cite II Maccabees by the standard numbering, checked in the Greek."),
    dict(path="maccabees/2-maccabees-greek-rahlfs", wikisource="Μακκαβαίων Β' (Rahlfs)",
         book="2 Maccabees", min_verses=500,
         title="II Maccabees in Greek (Septuagint, ed. Rahlfs 1935)",
         bears_on="1:10-17 (Jason, the gymnasium: 4:7-17); 1:22-25 (5:11-21); 1:30-36 (Apollonius: 5:24-26); "
                  "1:42-62 (6:1-11); 1:60-61 (Eleazar, the mother and seven sons: 6:18-7:42); 4:36-57 (10:1-8)",
         about="The original text of II Maccabees, in the standard verse numbering that English Bibles and "
               "the notes use. Check every II Maccabees citation against this file."),

    # --- Josephus -------------------------------------------------------------------------------------
    dict(path="josephus/antiquities-11", refs=["The Antiquities of the Jews 11:8"],
         versions={"en": ("english", ["The Antiquities of the Jews, translated by William Whiston, 1825"])},
         title="Josephus, Antiquities 11.8 (Whiston)",
         bears_on="1:1-9",
         about="Alexander the Great, the Samaritans, and Alexander's visit to Jerusalem, where he bows to "
               "the high priest Jaddua: Josephus's version of the story the Talmud tells of Shimon "
               "HaTzaddik (Yoma 69a)."),
    dict(path="josephus/antiquities-12", refs=["The Antiquities of the Jews 12"],
         versions={"en": ("english", ["The Antiquities of the Jews, translated by William Whiston, 1825"])},
         title="Josephus, Antiquities book 12 (Whiston)",
         bears_on="1:10-62 (12.5 = Whiston 12:5:1-5); chapters 2-9",
         about="From the Diadochi to the death of Judah. 12:5 retells I Maccabees 1 with its own details: "
               "the quarrel of the high priests, the Tobiads, Antiochus's entry, the Akra, the decrees, "
               "and the Samaritans' petition. 12:6-11 parallel chapters 2-9."),
    dict(path="josephus/antiquities-13", refs=["The Antiquities of the Jews 13"],
         versions={"en": ("english", ["The Antiquities of the Jews, translated by William Whiston, 1825"])},
         title="Josephus, Antiquities book 13 (Whiston)",
         bears_on="chapters 9-16",
         about="Jonathan, Shimon and John Hyrcanus: the later chapters of I Maccabees, and beyond."),
    dict(path="josephus/antiquities-14", refs=["The Antiquities of the Jews 14:8"],
         versions={"en": ("english", ["The Antiquities of the Jews, translated by William Whiston, 1825"])},
         title="Josephus, Antiquities 14.8 (Whiston)",
         bears_on="14:25 (Sefaria); 15:15-24",
         about="Hyrcanus II and Antipater; 14.8.5 quotes a decree of the Roman Senate on Jewish envoys, among "
               "them Numenius son of Antiochus, who brought a golden shield. Josephus sets it under Hyrcanus II."),
    dict(path="josephus/war-1", refs=["The War of the Jews 1:1", "The War of the Jews 1:2"],
         versions={"he": ("hebrew", ["The Jewish Wars, trans. Y.N. Simhoni, Warsaw, 1923"]),
                   "en": ("english", ["The War of the Jews, translated by William Whiston"])},
         title="Josephus, Jewish War 1.1-2 (Simhoni's Hebrew; Whiston)",
         bears_on="1:10-62; chapters 2-16",
         about="Josephus's earlier, shorter account of Antiochus's capture of Jerusalem and the revolt, "
               "through John Hyrcanus. Its details sometimes differ from Antiquities (for example, on Onias)."),
    dict(path="josephus/against-apion-2", refs=["Against Apion 2:7", "Against Apion 2:8"],
         versions={"he": ("hebrew", ["Kadmut haYehudim -- ed. Simhoni, Berlin 1928 -- Wikisource"]),
                   "en": ("english", [])},
         title="Josephus, Against Apion 2.7-8",
         bears_on="1:22-24",
         about="Josephus answers the slanders that Greek writers attached to Antiochus's entry into the "
               "Temple, and says he plundered it for want of money."),

    # --- Scripture ------------------------------------------------------------------------------------
    dict(path="scripture/daniel-8", refs=["Daniel 8"], versions=TANAKH, title="Daniel 8",
         bears_on="1:1-13",
         about="The ram and the he-goat: Persia and Greece (8:20-21), the great horn broken into four "
               "(8:8, 22), and the little horn that ends the daily offering (8:9-14, 23-25)."),
    dict(path="scripture/daniel-9", refs=["Daniel 9:24-27"], versions=TANAKH, title="Daniel 9:24-27",
         bears_on="1:53",
         about="The seventy weeks; 9:27 has שקוצים משמם."),
    dict(path="scripture/daniel-11", refs=["Daniel 11"], versions=TANAKH, title="Daniel 11",
         bears_on="1:1-62",
         about="The kings of the north and south. Historians read it as Alexander (11:3-4), the Ptolemies "
               "and Seleucids (11:5-20), and Antiochus IV (11:21-39): the Egyptian campaigns, the ships of "
               "Kittim (11:30), the desecration and השקוץ משומם (11:31), and the Hellenizers, מרשיעי ברית "
               "(11:32). Rashi reads 11:21 onward as Rome (see his commentary)."),
    dict(path="scripture/daniel-12", refs=["Daniel 12"], versions=TANAKH, title="Daniel 12",
         bears_on="1:53", about="12:11: שקוץ שמם."),
    dict(path="scripture/rashi-on-daniel-11", refs=["Rashi on Daniel 11"],
         versions={"he": ("hebrew", ["Sefaria Vocalized Edition", "On Your Way"]),
                   "en": ("english", ["The Judaica Press complete Tanach with Rashi, translated by A. J. Rosenberg"])},
         title="Rashi on Daniel 11", bears_on="1:1-62",
         about="Rashi reads vv. 2-20 as the Persian and Greek kings (Alexander at v. 3, the fourfold "
               "division at v. 4, “Antiochus the wicked, king of Greece” at v. 17, Mattisyahu at v. 20), and "
               "vv. 21 onward as Rome. He cites Sefer Yosippon (“the book of Yosef ben Gurion”)."),
    dict(path="scripture/verses-cited-in-chapter-1", versions=TANAKH,
         title="Verses cited in the notes to chapter 1",
         refs=["Numbers 24:24", "Deuteronomy 8:14", "II Chronicles 26:16", "Genesis 49:15", "Joshua 16:10",
               "Genesis 47:29", "I Kings 2:1", "Exodus 21:18", "Deuteronomy 13:14", "II Kings 17:17",
               "I Kings 21:20", "I Kings 10:22", "Lamentations 2:5", "Lamentations 2:8", "Job 16:16",
               "Joel 2:16", "Isaiah 24:4", "Psalms 55:12", "Jeremiah 12:6", "Leviticus 18:25-28",
               "Amos 8:10", "Numbers 15:16", "Numbers 9:14", "Isaiah 65:4", "II Kings 3:27",
               "Exodus 25:23-40", "Exodus 30:1-10", "Proverbs 27:20"],
         bears_on="1:1-62",
         about="Every Scripture verse the chapter 1 notes quote or cite, outside Daniel, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-2", versions=TANAKH,
         title="Verses cited in the notes to chapter 2",
         refs=["I Chronicles 24:7", "Judges 4:21", "Lamentations 1:1", "Lamentations 1:6", "Lamentations 2:11",
               "Jeremiah 48:15", "Genesis 27:46", "Psalms 114:1", "Exodus 32:26", "Numbers 25:6-15",
               "Esther 8:11", "Esther 9:16", "Genesis 15:6", "Genesis 22:1", "Genesis 45:9", "Numbers 13:30",
               "Numbers 14:6-9", "Numbers 14:24", "Numbers 32:12", "Joshua 14:13-14", "Psalms 101:6",
               "II Samuel 7:16", "I Kings 19:10", "II Kings 2:11", "Daniel 1:6", "Daniel 3:19-27",
               "Daniel 6:17-24", "Psalms 32:10", "Jeremiah 9:21", "Isaiah 51:8", "Psalms 146:4",
               "Deuteronomy 20:19-20", "Leviticus 18:5", "Judges 12:3", "Judges 2:10", "Exodus 16:27-28",
               "Numbers 9:10", "II Kings 19:3"],
         bears_on="2:1-73",
         about="Every Scripture verse the chapter 2 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-3", versions=TANAKH,
         title="Verses cited in the notes to chapter 3",
         refs=["Genesis 49:9", "Micah 5:7", "Psalms 104:21", "Job 38:3", "Proverbs 10:7", "Numbers 25:4",
               "Deuteronomy 28:33", "I Samuel 21:10", "Leviticus 26:25", "Exodus 14:4", "Exodus 14:17-18",
               "Joshua 10:10-11", "Numbers 11:23", "I Samuel 14:6", "Proverbs 21:31", "Psalms 33:16-17",
               "Psalms 83:5", "Ezekiel 22:30", "Psalms 106:23", "I Samuel 7:5-12", "Numbers 6:13-20",
               "Psalms 132:9", "Psalms 132:16-18", "Numbers 10:9", "Exodus 18:21", "Deuteronomy 20:1-9",
               "Esther 8:6", "II Samuel 10:12", "Ezekiel 26:13", "I Samuel 17:45-47", "Deuteronomy 25:19",
               "I Samuel 4:21-22", "Deuteronomy 12:5-6", "Deuteronomy 26:2"],
         bears_on="3:1-60",
         about="Every Scripture verse the chapter 3 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-4", versions=TANAKH,
         title="Verses cited in the notes to chapter 4",
         refs=["Numbers 10:31", "I Samuel 13:22", "I Samuel 17:4-5", "Exodus 14:17-18", "I Kings 8:60",
               "Psalms 25:22", "Deuteronomy 25:17-18", "Joshua 8:20", "Psalms 136:1", "II Chronicles 20:21-22",
               "Ezra 3:10-11", "I Chronicles 29:10", "I Samuel 14:6-15", "Leviticus 26:36", "Exodus 15:16",
               "II Samuel 17:8", "Numbers 13:30", "II Chronicles 29:15-19", "Lamentations 5:18",
               "Ezekiel 44:15", "Leviticus 14:40-45", "Deuteronomy 27:5-6", "Exodus 20:22", "Exodus 40:21",
               "Numbers 7:84-88", "Nehemiah 12:27", "Joshua 5:9", "II Chronicles 7:8-10", "II Chronicles 11:5-7",
               "II Chronicles 28:24", "II Chronicles 29:3",
               "I Samuel 21:3", "Zechariah 6:14"],
         bears_on="4:1-59",
         about="Every Scripture verse the chapter 4 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-5", versions=TANAKH,
         title="Verses cited in the notes to chapter 5",
         refs=["Psalms 83:4-9", "Numbers 34:3-4", "Numbers 21:32", "Judges 11:3", "I Samuel 4:12", "Isaiah 8:23",
               "Exodus 17:9", "Esther 3:13", "Judges 7:16-20", "I Samuel 11:1-11", "Judges 11:29",
               "Numbers 22:5", "I Samuel 14:8-10", "Deuteronomy 20:5-9", "I Samuel 31:10", "Genesis 14:5",
               "Numbers 20:14-21", "Deuteronomy 20:10-14", "Joshua 8:28", "I Samuel 30:18-19",
               "Numbers 31:48-50", "Numbers 9:6-7", "Genesis 11:4", "Numbers 14:40-45", "Deuteronomy 1:41-44",
               "Esther 8:16", "Esther 9:4", "Genesis 23:19", "Joshua 14:13-14", "Joshua 15:44",
               "Deuteronomy 7:5", "Deuteronomy 7:25"],
         bears_on="5:1-65",
         about="Every Scripture verse the chapter 5 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-6", versions=TANAKH,
         title="Verses cited in the notes to chapter 6",
         refs=["Esther 6:1", "Genesis 31:40", "Daniel 10:8", "Lamentations 1:20", "Genesis 42:38", "Judges 9:17",
               "Isaiah 63:12", "Genesis 49:11", "Deuteronomy 32:14", "II Samuel 5:23-24", "I Samuel 3:11",
               "Leviticus 25:1-7", "Leviticus 25:20-22", "Nehemiah 10:32", "Esther 1:1", "Joshua 9:15-20",
               "Ezekiel 9:1-2", "Psalms 15:4", "Ezekiel 17:15-19", "Genesis 10:22", "Leviticus 26:20",
               "I Kings 20:43", "I Kings 21:4", "Exodus 28:28", "I Samuel 17:5", "I Samuel 9:7", "Esther 2:20",
               "Psalms 137:4"],
         bears_on="6:1-67",
         about="Every Scripture verse the chapter 6 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-7", versions=TANAKH,
         title="Verses cited in the notes to chapter 7",
         refs=["Psalms 79:1-3", "Psalms 79:12", "Genesis 31:30", "I Kings 5:4", "Exodus 28:41", "Jeremiah 41:6-9",
               "Ezra 6:10", "Isaiah 56:7", "I Kings 8:29-30", "I Kings 8:43", "II Kings 19:15-19",
               "II Kings 19:35", "Judges 3:11", "Judges 3:30", "Judges 5:31", "Judges 8:28", "Esther 3:13",
               "Esther 9:1", "I Samuel 17:51", "I Samuel 17:54", "Psalms 28:3", "Genesis 13:8", "Joel 2:17",
               "Joshua 8:22"],
         bears_on="7:1-47",
         about="Every Scripture verse the chapter 7 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-8", versions=TANAKH,
         title="Verses cited in the notes to chapter 8",
         refs=["Psalms 76:6", "Obadiah 1:20", "II Kings 14:14", "Job 21:7", "Esther 9:2", "Judges 8:26",
               "I Chronicles 24:10", "Isaiah 10:27",
               "Exodus 17:14", "Leviticus 26:6", "Judges 9:16", "Judges 9:19", "Exodus 9:17", "Numbers 24:24",
               "Deuteronomy 8:9", "Deuteronomy 4:2"],
         bears_on="8:1-37",
         about="Every Scripture verse the chapter 8 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-9", versions=TANAKH,
         title="Verses cited in the notes to chapter 9",
         refs=["Joshua 9:17", "I Samuel 13:8", "I Samuel 13:11", "Numbers 22:6", "Numbers 13:31", "Joshua 7:8",
               "Psalms 4:3", "Numbers 20:29", "II Samuel 1:19", "II Samuel 1:25", "II Samuel 1:27",
               "I Kings 11:41", "Psalms 40:6", "Joshua 1:1", "Judges 1:1", "Jeremiah 5:30", "Numbers 27:17",
               "I Samuel 8:20", "II Chronicles 20:20", "Amos 1:1", "Numbers 21:30", "Amos 8:10", "Genesis 31:2",
               "Deuteronomy 3:5", "Ezra 6:14", "Psalms 38:14", "II Kings 20:1", "Psalms 2:2", "Leviticus 26:20",
               "I Samuel 7:13", "I Samuel 14:31", "Psalms 101:8"],
         bears_on="9:1-75",
         about="Every Scripture verse the chapter 9 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-10", versions=TANAKH,
         title="Verses cited in the notes to chapter 10",
         refs=["Esther 8:15", "Esther 6:9", "I Kings 20:23", "I Samuel 5:2", "I Samuel 5:3", "I Samuel 5:4",
               "Exodus 28:4", "Genesis 34:12", "II Kings 14:9", "Genesis 37:2", "Exodus 21:14", "I Kings 2:28",
               "I Kings 2:34", "Joshua 17:11", "Joel 4:17", "Ezra 6:4", "Numbers 14:37", "Numbers 20:26",
               "Judges 1:18", "Genesis 41:38", "I Samuel 18:1", "Genesis 50:15", "Amos 9:11", "Numbers 35:11",
               "Numbers 20:14", "Numbers 22:17", "Genesis 47:24", "Deuteronomy 24:5", "Exodus 3:9", "Esther 2:18",
               "II Chronicles 26:6", "Joshua 1:5", "I Kings 20:29", "Joshua 8:6", "Isaiah 31:1", "Isaiah 45:13"],
         bears_on="10:1-96",
         about="Every Scripture verse the chapter 10 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-11", versions=TANAKH,
         title="Verses cited in the notes to chapter 11",
         refs=["Joshua 11:4", "Deuteronomy 11:24", "Isaiah 17:1", "Exodus 8:10", "Exodus 14:5",
               "Deuteronomy 22:14", "II Kings 19:32", "Deuteronomy 19:16", "Exodus 14:6", "I Samuel 19:5",
               "Esther 3:1", "Esther 3:9", "Genesis 45:8", "II Samuel 1:26", "Ezra 2:33", "Deuteronomy 15:2",
               "Esther 1:19", "Isaiah 22:23", "Esther 2:7", "Genesis 19:21", "Esther 8:16", "Esther 6:3",
               "Esther 1:2", "Judges 18:7", "Numbers 30:3", "Proverbs 17:13", "Jeremiah 21:9", "Esther 1:7",
               "Amos 1:7", "Deuteronomy 20:10", "Deuteronomy 20:11", "Joshua 20:7", "Joshua 6:1",
               "Numbers 34:11", "Joshua 11:10", "Joshua 7:6", "Exodus 32:28"],
         bears_on="11:1-82",
         about="Every Scripture verse the chapter 11 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-12", versions=TANAKH,
         title="Verses cited in the notes to chapter 12",
         refs=["Exodus 8:11", "Esther 9:30", "Genesis 13:8", "Psalms 119:92", "Ezra 6:10", "Psalms 71:20",
               "I Kings 22:4", "Numbers 34:8", "Song of Songs 3:8", "I Samuel 23:11",
               "Ezra 2:33", "Numbers 25:18", "Esther 2:21", "I Samuel 31:12", "Joshua 7:3",
               "Joshua 7:4", "Genesis 50:11", "Deuteronomy 32:26", "Psalms 83:5"],
         bears_on="12:1-55",
         about="Every Scripture verse the chapter 12 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-13", versions=TANAKH,
         title="Verses cited in the notes to chapter 13",
         refs=["Joshua 2:9", "I Kings 19:4", "I Kings 19:10", "Numbers 31:2", "Genesis 45:27",
               "I Samuel 8:20", "Deuteronomy 5:24", "Judges 16:21", "Exodus 22:7", "Isaiah 32:6", "Exodus 21:30",
               "II Samuel 21:12", "II Samuel 21:13", "II Samuel 21:14", "I Samuel 25:1", "Deuteronomy 3:5",
               "I Kings 6:29", "Genesis 4:8", "Numbers 25:12", "Joshua 16:10", "Psalms 103:10",
               "Leviticus 14:52", "II Kings 23:24", "Leviticus 26:26", "Leviticus 23:40"],
         bears_on="13:1-56",
         about="Every Scripture verse the chapter 13 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-14", versions=TANAKH,
         title="Verses cited in the notes to chapter 14",
         refs=["Joshua 11:23", "Esther 10:3", "Genesis 49:13", "Leviticus 26:4", "Zechariah 8:4",
               "Genesis 41:48", "Esther 9:4", "Esther 8:15", "I Chronicles 22:9", "I Kings 5:5", "Micah 4:4",
               "Isaiah 13:11", "Psalms 107:42", "Psalms 119:77", "Psalms 119:174", "Psalms 148:14",
               "Exodus 24:7", "Esther 2:23", "I Kings 10:17", "Leviticus 25:10", "Exodus 32:16",
               "Nehemiah 6:15", "Deuteronomy 33:5", "Isaiah 12:5", "Judges 9:17", "Genesis 25:8",
               "Genesis 14:14", "Exodus 1:11", "Psalms 33:4", "Genesis 39:3", "Judges 11:11", "Joshua 1:18",
               "Deuteronomy 17:12", "I Kings 6:5", "Numbers 25:13", "Ezra 2:63", "Genesis 42:17",
               "Esther 3:14"],
         bears_on="14:1-52",
         about="Every Scripture verse the chapter 14 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-15", versions=TANAKH,
         title="Verses cited in the notes to chapter 15",
         refs=["Deuteronomy 13:14", "Psalms 46:9", "Nehemiah 10:32", "Deuteronomy 26:19", "Esther 7:7",
               "Joshua 6:1", "Genesis 4:5", "Amos 1:9", "Jeremiah 2:7", "I Kings 10:5", "Judges 11:15",
               "II Kings 18:36", "Exodus 11:8", "Esther 1:12", "II Chronicles 26:6",
               "Deuteronomy 17:18", "Joshua 12:23", "Genesis 14:13", "Numbers 16:13", "Isaiah 1:20", "Numbers 20:18",
               "Esther 1:4", "Zephaniah 2:5"],
         bears_on="15:1-43",
         about="Every Scripture verse the chapter 15 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/verses-cited-in-chapter-16", versions=TANAKH,
         title="Verses cited in the notes to chapter 16",
         refs=["I Samuel 12:2", "Numbers 10:9", "Deuteronomy 17:20",
               "Genesis 37:18", "Zechariah 1:7", "Exodus 21:14", "II Samuel 13:28", "Genesis 44:4",
               "Psalms 22:17", "Genesis 37:21", "Genesis 14:13", "I Samuel 24:12", "Esther 2:23",
               "I Kings 15:23"],
         bears_on="16:1-25",
         about="Every Scripture verse the chapter 16 notes quote or cite, outside Daniel 8-12, to check the "
               "quotations against. Add a verse here when a note starts citing it."),
    dict(path="scripture/commentaries-on-cited-verses",
         refs=["Rashi on I Kings 10:22", "Radak on I Kings 10:22", "Rashi on Deuteronomy 33:11",
               "Ramban on Genesis 32:4", "Onkelos Numbers 24:24",
               "Targum Jonathan on Obadiah 1:20", "Ramban on Genesis 49:10",
               "Rashi on Genesis 1:1"],
         versions={"he": ("hebrew", [])},
         title="Rashi, Radak and Ramban on verses cited in the notes", bears_on="1:19 (elephants); 2:66-70; 14:52; 15:34",
         about="Rashi and Radak on I Melachim 10:22, quoting Targum Yonasan: שנהבים is שן דפיל, "
               "“elephant's tooth.” Rashi on Devarim 33:11: Moshe foresaw Chashmonai and his sons fighting "
               "the Greeks, “twelve sons of Chashmonai and Elazar” against myriads, and prayed for them. Ramban on "
               "Bereishis 49:10: the Hasmoneans, saints without whom the Torah would have been forgotten, were "
               "punished for taking the kingship, which belonged to Yehudah. Rashi on Bereishis 1:1: if the nations "
               "call Israel robbers for taking the land, the whole earth is God's, to give to whom He will."),

    # --- Mishnah --------------------------------------------------------------------------------------
    dict(path="mishnah/middot-1-6", refs=["Mishnah Middot 1:6"], versions=MISHNAH, title="Mishnah Middos 1:6",
         bears_on="1:53, 57; 4:43-45",
         about="In the chamber of the Beis HaMoked the Hasmoneans stored the stones of the Altar "
               "“that the kings of Greece had defiled” (ששקצום מלכי יון)."),
    dict(path="mishnah/middot-2-3", refs=["Mishnah Middot 2:3"], versions=MISHNAH, title="Mishnah Middos 2:3",
         bears_on="1:22-24, 37-39",
         about="The thirteen breaches that the kings of Greece made in the soreg, the lattice around the "
               "Temple; when they were repaired, thirteen prostrations were instituted opposite them."),
    dict(path="mishnah/middot-3", refs=["Mishnah Middot 3"], versions=MISHNAH, title="Mishnah Middos 3",
         bears_on="4:44-47, 55",
         about="The Altar and the court. 3:4: the Altar's stones were whole stones from the valley of Beis "
               "Kerem, dug from below virgin soil, on which no iron had been raised, for iron was created to "
               "shorten man's days and the Altar to lengthen them. 3:8: the crowns (עטרות) seen in the "
               "windows of the Heichal."),
    dict(path="mishnah/yoma-5-2", refs=["Mishnah Yoma 5:2"], versions=MISHNAH, title="Mishnah Yoma 5:2",
         bears_on="4:50",
         about="After the Ark was taken away, a stone stood in its place in the Holy of Holies, from the days "
               "of the early prophets, called the Shesiyah: the Second Temple had no Ark."),
    dict(path="mishnah/bava-metzia-1-8", refs=["Mishnah Bava Metzia 1:8"], versions=MISHNAH,
         title="Mishnah Bava Metzia 1:8", bears_on="4:45",
         about="A found document whose purpose is unknown: “let it lie until Eliyahu comes” (יהא מונח עד "
               "שיבא אליהו), the Mishnah's way of leaving a question open for a prophet."),
    dict(path="mishnah/sukkah-5-8", refs=["Mishnah Sukkah 5:8"], versions=MISHNAH, title="Mishnah Sukkah 5:8",
         bears_on="1:14-17",
         about="The priestly watch of Bilgah always took its share in the south, with its ring fixed and "
               "its window closed. The Gemara (Sukkah 56b) and Tosefta explain why: Miriam bas Bilgah."),
    dict(path="mishnah/avodah-zarah-1-1", refs=["Mishnah Avodah Zarah 1:1"], versions=MISHNAH,
         title="Mishnah Avodah Zarah 1:1", bears_on="10:36 (three days before a festival)",
         about="For three days before the festivals of idolaters, one may not trade with them."),
    dict(path="mishnah/avot-1", refs=["Pirkei Avot 1:2-5"], versions=MISHNAH, title="Mishnah Avos 1:2-5",
         bears_on="background to the period",
         about="Shimon HaTzaddik, Antigonus of Socho, and Yose ben Yoezer and Yose ben Yochanan, the first "
               "pair, who lived in the generation of the persecution."),
    dict(path="mishnah/rosh-hashanah-1-3", refs=["Mishnah Rosh Hashanah 1:3"], versions=MISHNAH,
         title="Mishnah Rosh Hashanah 1:3", bears_on="1:57; 4:51-57",
         about="Messengers go out in Kislev to announce the new month, because of Chanukah."),
    dict(path="mishnah/taanit-2-8-10", refs=["Mishnah Taanit 2:8-10"], versions=MISHNAH,
         title="Mishnah Taanis 2:8-10", bears_on="1:35-36 (the Akra); 4:57",
         about="The days written in Megillas Taanis, on which one may not fast or eulogize (2:8); no public "
               "fast is decreed on Rosh Chodesh, Chanukah or Purim (2:10)."),
    dict(path="mishnah/megillah-3-4-6", refs=["Mishnah Megillah 3:4-6"], versions=MISHNAH,
         title="Mishnah Megillah 3:4-6", bears_on="4:51-57",
         about="The Torah readings for the special Shabbasos and festivals; on Chanukah, the offerings of "
               "the princes (Bamidbar 7)."),
    dict(path="mishnah/bava-kamma-6-6", refs=["Mishnah Bava Kamma 6:6"], versions=MISHNAH,
         title="Mishnah Bava Kamma 6:6", bears_on="4:49",
         about="A Chanukah lamp set outside: the earliest Mishnah to mention the Chanukah light."),
    dict(path="mishnah/avodah-zarah-1-3", refs=["Mishnah Avodah Zarah 1:3"], versions=MISHNAH,
         title="Mishnah Avodah Zarah 1:3", bears_on="1:13",
         about="The pagan festivals: Kalenda, Saturnalia, Kratesis, and the kings' day of genusia (the "
               "Gemara debates whether that is a coronation day or a birthday)."),
    dict(path="mishnah/parah-3-5", refs=["Mishnah Parah 3:5"], versions=MISHNAH, title="Mishnah Parah 3:5",
         bears_on="chapters 13-16",
         about="The red heifers prepared by each Kohen Gadol, Yochanan Kohen Gadol among them."),
    dict(path="mishnah/sotah-9-10", refs=["Mishnah Sotah 9:10"], versions=MISHNAH, title="Mishnah Sotah 9:10",
         bears_on="chapters 13-16",
         about="The ordinances of Yochanan Kohen Gadol."),

    dict(path="mishnah/avot-3-2", refs=["Mishnah Avot 3:2"], versions=MISHNAH, title="Mishnah Avos 3:2",
         bears_on="7:31",
         about="Rabbi Chanina, the deputy of the Kohanim: “Pray for the welfare of the kingdom, for were it not "
               "for fear of it, men would swallow one another alive.”"),
    dict(path="mishnah/menachot-13-10", refs=["Mishnah Menachot 13:10"], versions=MISHNAH,
         title="Mishnah Menachos 13:10", bears_on="10:53-63 (Ptolemy Philometor)",
         about="Beis Chonyo, the temple Onias built in Egypt: Kohanim who served there may not serve in the "
               "Temple in Jerusalem."),
    dict(path="mishnah/pesachim-9-2", refs=["Mishnah Pesachim 9:2"], versions=MISHNAH,
         title="Mishnah Pesachim 9:2", bears_on="2:1",
         about="The “distant journey” that puts off the pesach offering is, for Rabbi Akiva, “from Modiin "
               "outward” (מן המודיעים ולחוץ): Modiin as a measure of distance from Jerusalem."),
    dict(path="mishnah/chagigah-3-5", refs=["Mishnah Chagigah 3:5"], versions=MISHNAH,
         title="Mishnah Chagigah 3:5", bears_on="2:1",
         about="Potters are believed about the purity of earthenware “from Modiin inward” (מן המודיעית "
               "ולפנים), but not beyond it."),
    dict(path="mishnah/sanhedrin-9-6", refs=["Mishnah Sanhedrin 9:6"], versions=MISHNAH,
         title="Mishnah Sanhedrin 9:6", bears_on="2:24-27",
         about="One who cohabits with a gentile woman: “zealots may strike him” (קנאין פוגעין בו), the law "
               "of Pinchas and Zimri."),

    dict(path="mishnah/sotah-8", refs=["Mishnah Sotah 8"], versions=MISHNAH, title="Mishnah Sotah 8",
         bears_on="3:54-58",
         about="The kohen anointed for war and the exemptions of Devarim 20: who built a house, planted a "
               "vineyard, betrothed a wife, or is fearful returns home; but in a war of mitzvah all go out, "
               "“even a bridegroom from his chamber” (8:7)."),

    # --- Tosefta and Yerushalmi -----------------------------------------------------------------------
    dict(path="tosefta/sukkah-4-28", refs=["Tosefta Sukkah (Lieberman) 4:28"],
         versions={"he": ("hebrew", []), "en": ("english", [])},
         title="Tosefta Sukkah 4:28 (ed. Lieberman)", bears_on="1:14-17, 21-23",
         about="Miriam of the watch of Bilgah, who apostatized and married an officer of the Greek kings; "
               "when the gentiles entered the Heichal she struck the roof of the Altar: “Lukos, lukos!” "
               "Also another reason for Bilgah's penalty."),
    dict(path="yerushalmi/sukkah-5-8", refs=["Jerusalem Talmud Sukkah 5:8"],
         versions={"he": ("hebrew", ["The Jerusalem Talmud, edition by Heinrich W. Guggenheimer. Berlin, De Gruyter, 1999-2015"]),
                   "en": ("english", ["The Jerusalem Talmud, translation and commentary by Heinrich W. Guggenheimer. Berlin, De Gruyter, 1999-2015"])},
         title="Yerushalmi Sukkah 5:8 (Guggenheimer's numbering)", bears_on="1:14-17, 21-23",
         about="The Yerushalmi's account of Bilgah's watch and Miriam bas Bilgah."),

    # --- Bavli ----------------------------------------------------------------------------------------
    dict(path="bavli/shabbat-26a", refs=["Shabbat 26a"], versions=TALMUD, title="Bavli Shabbos 26a",
         bears_on="11:68 (the Ladder of Tyre)",
         about="The fishers of the purple-dye snail worked the coast from the Ladder of Tyre to Haifa."),
    dict(path="bavli/shabbat-21b", refs=["Shabbat 21b"], versions=TALMUD, title="Bavli Shabbos 21b",
         bears_on="1:23 (the Menorah); 1:53-57; 4:36-57",
         about="מאי חנוכה: the Greeks defiled the oils of the Heichal; the one cruse sealed by the Kohen "
               "Gadol; the eight days."),
    dict(path="bavli/yoma-69a", refs=["Yoma 69a"], versions=TALMUD, title="Bavli Yoma 69a",
         bears_on="1:1-9",
         about="Alexander of Macedon bows before Shimon HaTzaddik, who came out to meet him at Antipatris "
               "in the priestly garments; the day of Har Gerizim, 25 Teves. (Megillas Taanis puts that day "
               "on 21 Kislev.)"),
    dict(path="bavli/avodah-zarah-9a-10a", refs=["Avodah Zarah 9a", "Avodah Zarah 9b", "Avodah Zarah 10a"],
         versions=TALMUD, title="Bavli Avodah Zarah 9a-10a", bears_on="1:13, 22, 53",
         about="The kingdoms' years “in the presence of the Temple” (Persia 34, Greece 180, the Hasmoneans "
               "103, Herod 103) (9a); “in the Diaspora one counts only by the Greek kings” (10a), the era "
               "later called מנין שטרות. The Talmud itself does not use that phrase."),
    dict(path="bavli/avodah-zarah-52b", refs=["Avodah Zarah 52b"], versions=TALMUD,
         title="Bavli Avodah Zarah 52b", bears_on="1:23, 53-57; 4:43-45",
         about="The stones of the Altar that the Greek kings defiled, and why the Hasmoneans stored them "
               "away; on the gentiles' entry into the Heichal and the status of its vessels."),
    dict(path="bavli/rosh-hashanah-18b", refs=["Rosh Hashanah 18b"], versions=TALMUD,
         title="Bavli Rosh Hashanah 18b", bears_on="1:42-52",
         about="3 Tishrei: the Greek kingdom forbade mentioning the name of Heaven; when the Hasmoneans "
               "prevailed they had it written even in documents. On whether Megillas Taanis still holds."),
    dict(path="bavli/avodah-zarah-8b", refs=["Avodah Zarah 8b"], versions=TALMUD,
         title="Bavli Avodah Zarah 8b", bears_on="chapter 8",
         about="Rome and Israel: Rav Dimi's account of the Romans' thirty-two battles with the Greeks, won "
               "only when they joined with Israel, and how long the Romans kept faith with Israel; the wicked "
               "kingdom's rule over Israel for 180 years before the Temple was destroyed."),
    dict(path="bavli/taanit-18b", refs=["Taanit 18b"], versions=TALMUD, title="Bavli Taanis 18b",
         bears_on="7:41-46",
         about="On the days of Megillas Taanis. Nicanor's Day, 13 Adar: Nicanor, one of the Greek governors, "
               "waved his hand daily against Jerusalem; when the Hasmoneans prevailed they cut off his thumbs "
               "and big toes and hung them at the gates of Jerusalem. Also Trajan's Day, 12 Adar."),
    dict(path="bavli/sukkah-56b", refs=["Sukkah 56b"], versions=TALMUD, title="Bavli Sukkah 56b",
         bears_on="1:14-17, 21-23",
         about="Miriam bas Bilgah, who married a Greek officer and struck the Altar: “Lukos, lukos (wolf, "
               "wolf)!”"),
    dict(path="bavli/gittin-56b", refs=["Gittin 56b"], versions=TALMUD, title="Bavli Gittin 56b",
         bears_on="10:75 (Yavneh)",
         about="Rabban Yochanan ben Zakkai before Vespasian asks for Yavneh and its Sages."),
    dict(path="bavli/gittin-57b", refs=["Gittin 57b"], versions=TALMUD, title="Bavli Gittin 57b",
         bears_on="1:58-61",
         about="The woman and her seven sons, killed for refusing to bow to an idol (cf. II Maccabees 7). "
               "The Talmud sets the story in the Roman period, not under Antiochus."),
    dict(path="bavli/megillah-11a", refs=["Megillah 11a"], versions=TALMUD, title="Bavli Megillah 11a",
         bears_on="background; chapter 2",
         about="On Vayikra 26:44, ולא געלתים: in the days of the Greeks, “I set up for them Shimon HaTzaddik, "
               "Chashmonai and his sons, and Mattisyahu the Kohen Gadol.”"),
    dict(path="bavli/megillah-6a", refs=["Megillah 6a"], versions=TALMUD, title="Bavli Megillah 6a",
         bears_on="11:76 (Gennesar)",
         about="Rabbi Yochanan identifies the towns of Naftali: Kinneres is Ginosar."),
    dict(path="bavli/megillah-9a-9b", refs=["Megillah 9a", "Megillah 9b"], versions=TALMUD,
         title="Bavli Megillah 9a-9b", bears_on="1:18-20 (the Ptolemies); the Greek translation",
         about="King Talmai (Ptolemy II) and the seventy-two elders who translated the Torah into Greek: the "
               "Septuagint, to which our English version belongs."),
    dict(path="bavli/menachot-109b", refs=["Menachot 109b"], versions=TALMUD, title="Bavli Menachos 109b",
         bears_on="10:53-63 (Ptolemy Philometor)",
         about="The Talmud's two accounts of how Chonyo, son of Shimon HaTzaddik, came to build an altar in "
               "Alexandria; it was the setting of Mishnah Menachos 13:10."),
    dict(path="bavli/menachot-28b", refs=["Menachot 28b"], versions=TALMUD, title="Bavli Menachos 28b",
         bears_on="1:23; 4:48",
         about="The Menorah of the Hasmoneans, first of iron spits overlaid with tin, then silver, then gold."),
    dict(path="bavli/tamid-31b-32b", refs=["Tamid 31b", "Tamid 32a", "Tamid 32b"], versions=TALMUD,
         title="Bavli Tamid 31b-32b", bears_on="1:1-9",
         about="Alexander of Macedon questions the elders of the south, and reaches the gate of Gan Eden; "
               "the eye that is never satisfied."),
    dict(path="bavli/sanhedrin-91a", refs=["Sanhedrin 91a"], versions=TALMUD, title="Bavli Sanhedrin 91a",
         bears_on="1:1-9",
         about="Geviha ben Pesisa answers the Africans, Egyptians and Ishmaelites before Alexander of Macedon."),
    dict(path="bavli/bava-kamma-97b", refs=["Bava Kamma 97b"], versions=TALMUD, title="Bavli Bava Kamma 97b",
         bears_on="15:5 (Sefaria)",
         about="The coin of Jerusalem: David and Shlomo on one side, Jerusalem the holy city on the other; and "
               "the coin of Avraham."),
    dict(path="bavli/berakhot-29a", refs=["Berakhot 29a"], versions=TALMUD, title="Bavli Berachos 29a",
         bears_on="16:25 (Sefaria)",
         about="“Do not trust in yourself until the day of your death”: Yochanan the Kohen Gadol served eighty "
               "years in the High Priesthood and in the end became a Sadducee."),
    dict(path="bavli/sotah-33a", refs=["Sotah 33a"], versions=TALMUD, title="Bavli Sotah 33a",
         bears_on="16:25 (Sefaria)",
         about="Yochanan the Kohen Gadol hears a heavenly voice from the Holy of Holies: the young men who "
               "went to war at Antioch have won. Josephus tells the same of Hyrcanus (Antiquities 13.10.3)."),
    dict(path="bavli/sotah-48b", refs=["Sotah 48b"], versions=TALMUD, title="Bavli Sotah 48b",
         bears_on="4:45; 9:27; 14:45 (Sefaria)",
         about="When the last prophets, Chaggai, Zechariah and Malachi, died, the holy spirit departed from "
               "Israel; and the Urim and Tumim ceased with the first prophets."),
    dict(path="bavli/kiddushin-66a", refs=["Kiddushin 66a"], versions=TALMUD, title="Bavli Kiddushin 66a",
         bears_on="14:39-50 (Sefaria); chapters 13-16",
         about="King Yannai's feast: “Let the crown of kingship suffice you; leave the crown of priesthood "
               "to the seed of Aharon.” The Hasmonean union of rule and High Priesthood, questioned."),
    dict(path="bavli/taanit-29a", refs=["Taanit 29a"], versions=TALMUD, title="Bavli Taanis 29a",
         bears_on="2:1; 14:33 (Sefaria)",
         about="The Temple was destroyed on the day the watch of Yehoyariv, the Hasmoneans' watch, served."),
    dict(path="bavli/sotah-49b", refs=["Sotah 49b"], versions=TALMUD, title="Bavli Sotah 49b",
         bears_on="background to 1:14-17",
         about="“Cursed is one who teaches his son Greek wisdom,” said at the siege during the Hasmonean "
               "civil war, generations after our chapter; and Greek language as distinct from Greek wisdom."),

    dict(path="bavli/shabbat-19a", refs=["Shabbat 19a"], versions=TALMUD, title="Bavli Shabbos 19a",
         bears_on="2:32-44",
         about="A siege of gentile towns is not begun less than three days before Shabbos, but once begun it "
               "goes on; Shammai read “until it falls” (Devarim 20:20) as “even on Shabbos.”"),
    dict(path="bavli/eruvin-45a", refs=["Eruvin 45a"], versions=TALMUD, title="Bavli Eruvin 45a",
         bears_on="2:32-44",
         about="Gentiles besieging Jewish towns: for money, one does not take up arms on Shabbos; for lives, "
               "or at a town near the border even for straw, one goes out armed and desecrates Shabbos. David "
               "at Keilah."),
    dict(path="bavli/yoma-85b", refs=["Yoma 85b"], versions=TALMUD, title="Bavli Yoma 85b",
         bears_on="2:32-44",
         about="Why saving life overrides Shabbos: “desecrate one Shabbos for him, that he may keep many” "
               "(R. Shimon ben Menasya), and Shmuel's “live by them (Vayikra 18:5), and not die by them.”"),
    dict(path="bavli/sanhedrin-82a-82b", refs=["Sanhedrin 82a", "Sanhedrin 82b"], versions=TALMUD,
         title="Bavli Sanhedrin 82a-82b", bears_on="2:24-27, 56",
         about="Pinchas and Zimri: one who comes to ask whether he may strike is not told to (הבא לימלך "
               "אין מורין לו); Zimri's names; the miracles done for Pinchas."),

    dict(path="bavli/sotah-44b", refs=["Sotah 44b"], versions=TALMUD, title="Bavli Sotah 44b",
         bears_on="3:54-58",
         about="The exemptions from war apply to a discretionary war, not to a war of mitzvah; Rabbi Yehudah's "
               "“obligatory war”; the “fearful” as one afraid because of his sins."),

    # --- Midrash and chronology -----------------------------------------------------------------------
    dict(path="midrash/bereshit-rabbah-2-4", refs=["Bereshit Rabbah 2:4"],
         versions={"he": ("hebrew", ["Midrash Rabbah -- TE"]), "en": ("english", ["The Sefaria Midrash Rabbah, 2022"])},
         title="Bereishis Rabbah 2:4", bears_on="1:42-52",
         about="“Darkness” (Bereishis 1:2) is the exile of Greece, “which darkened the eyes of Israel with "
               "its decrees, saying: Write on the horn of the ox that you have no portion in the God of "
               "Israel.”"),
    dict(path="midrash/bereshit-rabbah-44-17", refs=["Bereshit Rabbah 44:17"], versions=RABBAH,
         title="Bereishis Rabbah 44:17", bears_on="1:1-13",
         about="The four kingdoms read into Avraham's vision (Bereishis 15:12); Greece among them."),
    dict(path="midrash/bereshit-rabbah-65-22", refs=["Bereshit Rabbah 65:22"], versions=RABBAH,
         title="Bereishis Rabbah 65:22", bears_on="1:44, 51-52; chapter 7",
         about="Yosef Meshisa, who entered the Temple Mount for the enemies and brought out the golden "
               "Menorah; and Yakum of Tzeroros, who mocked his uncle Yose ben Yoezer of Tzereda on the way "
               "to his execution. The Midrash does not name the enemies; Yose ben Yoezer places the story "
               "in the Hasmonean era."),
    dict(path="midrash/vayikra-rabbah-13-5", refs=["Vayikra Rabbah 13:5"], versions=RABBAH,
         title="Vayikra Rabbah 13:5", bears_on="1:1-13",
         about="The four kingdoms in the visions of Daniel and in the unclean animals of Vayikra 11."),
    dict(path="midrash/eichah-rabbah-1-50", refs=["Eikhah Rabbah 1:50"], versions=RABBAH,
         title="Eichah Rabbah 1:50", bears_on="1:58-61",
         about="Miriam bas Nachtom and her seven sons, each commanded by the emperor (קיסר) to bow to an "
               "image: the Midrash's telling, again set under Rome."),
    dict(path="midrash/seder-olam-rabbah-30", refs=["Seder Olam Rabbah 30"],
         versions={"he": ("hebrew", ["Seder Olam, Warsaw 1904"]), "en": ("english", ["Sefaria Community Translation"])},
         title="Seder Olam Rabbah 30", bears_on="1:1-13",
         about="The rabbinic chronology of the Second Temple. The he-goat of Daniel 8:21 and the mighty "
               "king of Daniel 11:3 are “Alexander of Macedon, who reigned twelve years”; with him "
               "prophecy ceased."),

    # --- Megillos of the period -----------------------------------------------------------------------
    dict(path="megillot/megillat-taanit",
         refs=[f"Megillat Ta'anit, {m}" for m in ("Nisan", "Iyar", "Sivan", "Tammuz", "Av", "Elul", "Tishrei",
                                                  "Cheshvan", "Kislev", "Tevet", "Shevat", "Adar")],
         versions={"he": ("hebrew", ["Warsaw, 1874"]),
                   "en": ("english", ["Rabbi Mike Feuer, Jerusalem Anthology"], False)},
         title="Megillas Taanis, with the scholion (Warsaw, 1874)", bears_on="1:35-36 (23 Iyar); 1:53-57 "
         "(3 and 25 Kislev); 6:67 (28 Shevat, Antiochus removed from Jerusalem); chapters 4-16",
         about="The Aramaic list of the Second Temple's days of victory, on which fasting and eulogy are "
               "forbidden, with its Hebrew scholion. Many entries are Hasmonean; the scholion is much later "
               "than the list, and its explanations are not always reliable."),
    dict(path="megillot/megillat-antiochus", refs=["Megillat Antiochus"],
         versions={"arc": ("hebrew", ["the Open Siddur Project - Aramaic"]),
                   "he": ("hebrew", ["the Open Siddur Project"]),
                   "en": ("english", ["the Open Siddur Project"])},
         title="Megillas Antiochus (Aramaic; Hebrew; English)", bears_on="1:1-62; chapters 2-6",
         about="A post-Talmudic Aramaic scroll of the Chanukah story, read in some communities on Chanukah. "
               "It is legendary and confuses persons and events; use it for how the story was told, not as "
               "history."),

    # --- Halachah and liturgy -------------------------------------------------------------------------
    dict(path="halachah/rambam-chanukah-3", refs=["Mishneh Torah, Scroll of Esther and Hanukkah 3:1-3"],
         versions={"he": ("hebrew", ["Wikisource Mishneh Torah", "Torat Emet 363"]),
                   "en": ("english", ["Mishneh Torah, trans. by Eliyahu Touger. Jerusalem, Moznaim Pub. c1986-c2007"])},
         title="Rambam, Hilchos Megillah VaChanukah 3:1-3", bears_on="1:22-62; 4:36-57",
         about="The Rambam's summary: the kings of Greece decreed against Israel, abolished their religion, "
               "seized their property and daughters, entered the Heichal, breached it and defiled what was "
               "pure; then the Hasmoneans prevailed."),
    dict(path="halachah/rambam-fasts-1", refs=["Mishneh Torah, Fasts 1:1-4"],
         versions={"he": ("hebrew", ["Wikisource Mishneh Torah", "Torat Emet 363"]),
                   "en": ("english", ["Mishneh Torah, trans. by Eliyahu Touger. Jerusalem, Moznaim Pub. c1986-c2007"])},
         title="Rambam, Hilchos Taaniyos 1:1-4", bears_on="3:46-54",
         about="It is a positive commandment to cry out and sound the trumpets over every trouble that comes "
               "upon the community (Bamidbar 10:9); this is a way of repentance."),
    dict(path="halachah/rambam-kings-5-1", refs=["Mishneh Torah, Kings and Wars 5:1"],
         versions={"he": ("hebrew", ["Wikisource Mishneh Torah", "Torat Emet 363"]),
                   "en": ("english", ["Mishneh Torah, trans. by Eliyahu Touger. Jerusalem, Moznaim Pub. c1986-c2007"])},
         title="Rambam, Hilchos Melachim 5:1", bears_on="3:54-58",
         about="A war of mitzvah: against the seven nations, against Amalek, and “to help Israel against an "
               "enemy that has come upon them” (ועזרת ישראל מיד צר שבא עליהם)."),
    dict(path="liturgy/al-hanisim",
         refs=["Siddur Ashkenaz, Shabbat, Minchah, Amidah, Thanksgiving, Al Hanisim for Chanukkah"],
         versions={"he": ("hebrew", ["Daat Siddur Ashkenaz"])},
         title="Al HaNissim for Chanukah (Siddur Ashkenaz)", bears_on="1:42-52, 60-62",
         about="“When the wicked Greek kingdom rose against Your people Israel, to make them forget Your "
               "Torah and to remove them from the statutes of Your will.”"),
]


def get_json(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise
        finally:
            time.sleep(0.4)  # be gentle with the servers


class Clean(html.parser.HTMLParser):
    """Sefaria HTML -> plain text. Footnotes are dropped; <b>/<strong> become **...** (in the Davidson
    Talmud, bold is the literal translation and plain is Steinsaltz's explanation)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    VOID = {"br", "img", "hr", "wbr"}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip:
            self.skip += tag not in self.VOID
        elif (tag == "sup" and "footnote-marker" in (a.get("class") or "")) or \
                (tag == "i" and "footnote" in (a.get("class") or "")):
            self.skip = 1
        elif tag in ("b", "strong"):
            self.out.append("**")
        elif tag == "br":
            self.out.append("\n")

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= tag not in self.VOID
        elif tag in ("b", "strong"):
            self.out.append("**")

    def handle_startendtag(self, tag, attrs):
        if tag == "br" and not self.skip:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def clean(s):
    p = Clean()
    p.feed(s)
    p.close()
    s = "".join(p.out)
    s = s.replace("****", "")
    s = re.sub(r"\*\*(\s*)\*\*", r"\1", s)
    s = re.sub(r"[ \t\u00a0]+", " ", s)
    s = re.sub(r" *\n *", "\n", s)
    return s.strip()


def flatten(text, prefix, start, depth_sep):
    """Nested Sefaria text -> [(ref, str)]. depth_sep is the separator before the first index."""
    if isinstance(text, str):
        return [(prefix, text)]
    out = []
    for i, t in enumerate(text):
        idx = start + i if isinstance(start, int) else start
        out += flatten(t, f"{prefix}{depth_sep}{idx}", 1, ":")
    return out


def sefaria(ref, lang, titles, primary_ok=True):
    """Return (version info, [(segment ref, text)]) for the first version that has the passage."""
    for title in titles + ([None] if primary_ok else []):
        v = f"{lang}|{title}" if title else lang
        url = (f"https://www.sefaria.org/api/v3/texts/{urllib.parse.quote(ref)}"
               f"?version={urllib.parse.quote(v)}")
        d = get_json(url)
        vers = [x for x in d.get("versions", []) if x.get("language") == lang[:2] or x.get("actualLanguage") == lang[:2]]
        if not vers:
            continue
        x = vers[0]
        if title is None and re.search(r"AI Translation|\(Russian\)|\[[a-z]{2}\]", x["versionTitle"]):
            return None, []
        secs, tos, depth = d.get("sections", []), d.get("toSections", []), d.get("textDepth", 1)
        if isinstance(x["text"], str):
            segs = [(d["ref"], x["text"])]
        elif len(secs) < depth and secs == tos:  # a whole section (or book): the list is its contents
            segs = flatten(x["text"], d.get("sectionRef") or d["ref"], 1, ":" if secs else " ")
        else:  # a range of segments within one section, such as Daniel 11:21-39
            assert secs[:-1] == tos[:-1] and secs[-1].isdigit(), f"unsupported range {ref}"
            segs = flatten(x["text"], d["sectionRef"], int(secs[-1]), ":")
        segs = [(r, clean(t)) for r, t in segs]
        segs = [(r, t) for r, t in segs if t]
        if not segs:
            continue
        info = {"version": x["versionTitle"], "license": x.get("license") or "unknown",
                "source": x.get("versionSource") or "", "via": "sefaria.org"}
        return info, segs
    return None, []


def fetch_sefaria(entry):
    spec = entry.get("versions", DEFAULT)
    segments, versions, order = {}, {}, []
    for ref in entry["refs"]:
        for key, (lang, titles, *opt) in spec.items():
            info, segs = sefaria(ref, lang, titles, *opt)
            if not info:
                print(f"  {ref}: no {key} text")
                continue
            versions.setdefault(key, info)
            other = versions[key]["version"] != info["version"]
            if other:
                versions[key].setdefault("also", [])
                if info not in versions[key]["also"]:
                    versions[key]["also"].append(info)
            for r, t in segs:
                if r not in segments:
                    segments[r] = {"ref": r}
                    order.append(r)
                segments[r][key] = t
                if other:
                    segments[r][key + "_version"] = info["version"]
    return versions, [segments[r] for r in order]


def wiki_clean(s):
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", s).strip()


def fetch_wikisource(entry):
    url = ("https://el.wikisource.org/w/api.php?action=parse&prop=wikitext&format=json&page="
           + urllib.parse.quote(entry["wikisource"]))
    d = get_json(url)
    w = d["parse"]["wikitext"]["*"]
    segments = []
    for chap, body in re.findall(r"^===\s*(\d+)\s*===\s*$(.*?)(?=^===\s*\d+\s*===|\Z)", w, re.M | re.S):
        for verse, text in re.findall(r"\{\{κ\|(\d+)\}\}(.*?)(?=\{\{κ\|\d+\}\}|\Z)", body, re.S):
            segments.append({"ref": f"{entry['book']} {chap}:{verse}", "grc": wiki_clean(text)})
    assert len(segments) >= entry["min_verses"], f"only {len(segments)} verses parsed"
    versions = {"grc": {"version": "Septuaginta, ed. Alfred Rahlfs (Stuttgart, 1935)",
                        "license": "text public domain; Wikisource transcription CC BY-SA",
                        "source": "https://el.wikisource.org/wiki/" + urllib.parse.quote(entry["wikisource"].replace(" ", "_")),
                        "via": "el.wikisource.org"}}
    return versions, segments


def write_readme():
    rows = []
    for e in CATALOGUE:
        f = ROOT / (e["path"] + ".json")
        if not f.exists():
            continue
        d = json.load(open(f, encoding="utf-8"))
        lic = "; ".join(f"{k}: " + ", ".join(sorted({v["license"]} | {a["license"] for a in v.get("also", [])}))
                        for k, v in d["versions"].items())
        rows.append(f"| [{e['path']}.json]({e['path']}.json) | {e['title']} | {e['bears_on']} | {e['about']} | {lic} |")
    body = README_HEAD + "\n".join(rows) + "\n" + README_TAIL
    (ROOT / "README.md").write_text(body, encoding="utf-8", newline="\n")


README_HEAD = """# Source library

Texts that bear on I Maccabees: the Greek of the book itself, a second Hebrew translation, II Maccabees,
Josephus, the Mishnah, Tosefta, both Talmuds, Midrash, Megillas Taanis, the Rambam and the siddur.
**Use them when writing or revising the notes and introductions:** look up the parallel before writing a
note, quote it from here, and cite it by the reference in the file. Don't cite a source from memory when
it is in this folder; check it here first. When a note needs a source that isn't here, add it to the
catalogue in `fetch_sources.py` and fetch it.

This file is written by `fetch_sources.py`; edit the catalogue there, not this file.

## Files

Each JSON file holds:

- `title`, `refs`, `url`, `fetched`: what the passage is, where it came from, and when.
- `versions`: for each text field (`he`, `en`, `arc`, `grc`, ...), the edition or translation, its
  license and its source.
- `segments`: the passage, one entry per Sefaria segment (a verse, a mishnah, a line of Gemara), with a
  `ref` and one field per version.

The Davidson Talmud English marks the literal translation in `**bold**`; the rest is Steinsaltz's
explanation. Hebrew is stored as published, often with vowels. To compare or quote without vowels, strip
the marks: `re.sub(r"[\\u0591-\\u05bd\\u05bf-\\u05c7]", "", s)` keeps letters and maqaf.

I Maccabees verses below use Sefaria's numbering, as in `data/`, `content.py` and the book (chapter
1 has 62 verses). Sefaria's numbers differ from the standard ones throughout the book (the "very great
gladness" of standard 4:58 is Sefaria's 4:56). The Greek file uses Rahlfs's numbering, which is the
standard one; see the verse map for chapter 1 at the end. II Maccabees is cited by the standard numbers,
which the Greek file has and Fränkel's Hebrew doesn't.

| File | Source | Bears on (I Macc.) | What it is | License |
|------|--------|--------------------|------------|---------|
"""

README_TAIL = """
## Using these sources in the book

- The book's Hebrew and English must not change (see `CLAUDE.md`). These sources are for the notes and
  section introductions only.
- Quote Hebrew and Aramaic from these files, unvocalized, and give the reference: *Shabbos* 21b,
  *Middos* 1:6, *Bereishis Rabbah* 2:4, *Antiquities* 12.5.4 (Whiston's book.chapter.section).
- `check_quotes.py` (run by `build.py`) looks for every Hebrew quotation in the notes in `data/` and
  here, ignoring vowels and punctuation. A quotation it can't find is either wrong or from a source that
  isn't here yet; fetch the source rather than leave the quotation unchecked.
- Translate quotations yourself, or say whose translation it is. Several versions here are CC BY-NC
  (the Davidson Talmud English, the Touger Rambam, the Torat Emet Midrash Rabbah); use them to
  understand a passage, not as text for the book.
- Say what each source is. Megillas Antiochus and the scholion to Megillas Taanis are late and
  legendary; Josephus wrote 250 years after the events; the Talmud places the mother and seven sons
  under Rome. Don't present a legend as history.
- The catalogue's descriptions were written for this project. If one is wrong, fix it in
  `fetch_sources.py`.

## Licenses

Each file names its versions and licenses. Public domain, CC0, CC BY and CC BY-SA texts may be quoted
with attribution (CC BY-SA quotations make that part of the book CC BY-SA, which the English already is).
CC BY-NC texts are kept here for study; don't reproduce them in the book.

## Verse map, I Maccabees 1

Sefaria (Fränkel, Brenton) numbers 62 verses; Rahlfs, Kahana and most English Bibles number 64. Sefaria
divides some verses differently, and Fränkel and Brenton don't always break at the same place (for
example, Fränkel's v. 8 begins with the end of Rahlfs v. 5, and Fränkel's vv. 39-40 are Rahlfs v. 39).

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-2 | 1 | | 23 | 21-22 | | 42-46 | 41-45 |
| 3 | 2 | | 24-29 | 23-28 | | 47 | 46-47 |
| 4-5 | 3 | | 30 | 29 | | 48 | 48-49 |
| 6 | 4 | | 31-32 | 30 | | 49-53 | 50-54 |
| 7 | 5 | | 33-35 | 31-33 | | 54 | 55-56 |
| 8 | 6 | | 36 | 34-35a | | 55-62 | 57-64 |
| 9 | 7 | | 37 | 35b-36 | | | |
| 10 | 8-9a | | 38 | 37-38 | | | |
| 11 | 9b | | 39 | 39 | | | |
| 12-13 | 10 | | 40-41 | 40 | | | |
| 14-15 | 11 | | | | | | |
| 16 | 12-13 | | | | | | |
| 17 | 14-15 | | | | | | |
| 18-22 | 16-20 | | | | | | |

## Verse map, I Maccabees 2

Sefaria numbers 73 verses; Rahlfs and most English Bibles number 70.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-2 | 1-2 | | 25-26a | 24 | | 42-45 | 39-42 |
| 3 | 3-4 | | 26b | 25 | | 46 | 43-44 |
| 4-15 | 5-16 | | 27-29 | 26-28 | | 47 | 45-46 |
| 16-17a | 17 | | 30-31a | 29 | | 48-49 | 47-48 |
| 17b-18 | 18 | | 31b | 30 | | 50-51 | 49 |
| 19-20 | 19 | | 32-33a | 31 | | 52-71 | 50-69 |
| 21-24 | 20-23 | | 33b-34a | 32 | | 72-73 | 70 |
| | | | 34b-35 | 33 | | | |
| | | | 36-39 | 34-37 | | | |
| | | | 40-41 | 38 | | | |

## Verse map, I Maccabees 3

Sefaria and Rahlfs both number 60 verses, but divide them differently in places.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-14 | 1-14 | | 26-28 | 27-29 | | 46-54 | 46-54 |
| 15 | 15-16a | | 29 | 30-31a | | 55 | 55-56 |
| 16 | 16b | | 30 | 31b | | 56 | 57 |
| 17-24 | 17-24 | | 31-43 | 32-44 | | 57-58 | 58 |
| 25 | 25-26 | | 44-45 | 45 | | 59-60 | 59-60 |

## Verse map, I Maccabees 4

Sefaria numbers 59 verses; Rahlfs and most English Bibles number 61.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-2 | 1-2 | | 16-18 | 18-20 | | 35 | 36a |
| 3 | 3-4 | | 19 | 21-22 | | 36 | 36b |
| 4-10 | 5-11 | | 20-25 | 23-28 | | 37-41 | 37-41 |
| 11 | 12-13 | | 26 | 29a | | 42 | 42-43 |
| 12-13 | 14-15 | | 27 | 29b | | 43-50 | 44-51 |
| 14 | 16-17a | | 28 | 30a | | 51 | 52-53 |
| 15 | 17b | | 29 | 30b | | 52-59 | 54-61 |
| | | | 30-34 | 31-35 | | | |

## Verse map, I Maccabees 5

Sefaria numbers 65 verses; Rahlfs and most English Bibles number 68.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-6 | 1-6 | | 26 | 27b | | 40 | 40b |
| 7 | 7-8 | | 27 | 28a | | 41-47 | 41-47 |
| 8 | 9 | | 28 | 28b-29 | | 48 | 48a |
| 9 | 10a | | 29 | 30 | | 49 | 48b |
| 10 | 10b-11 | | 30 | 31-32 | | 50-52 | 49-51 |
| 11-19 | 12-20 | | 31-35 | 33-37 | | 53 | 52-53 |
| 20 | 21-22a | | 36 | 38a | | 54-58 | 54-58 |
| 21 | 22b | | 37 | 38b | | 59 | 59-60 |
| 22-24 | 23-25 | | 38 | 39 | | 60 | 61-62 |
| 25 | 26-27a | | 39 | 40a | | 61 | 63-64 |
| | | | | | | 62-65 | 65-68 |

## Verse map, I Maccabees 6

Sefaria numbers 67 verses; Rahlfs and most English Bibles number 63.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-10 | 1-10 | | 26 | 24b | | 57 | 55a |
| 11 | 11a | | 27-30 | 25-28 | | 58 | 55b |
| 12 | 11b | | 31 | 29-30 | | 59 | 56 |
| 13 | 12a | | 32 | 31a | | 60 | 57a |
| 14 | 12b | | 33 | 31b | | 61 | 57b |
| 15-22 | 13-20 | | 34-53 | 32-51 | | 62 | 58-59a |
| 23 | 21-22a | | 54 | 52-53a | | 63 | 59b |
| 24 | 22b | | 55 | 53b | | 64-67 | 60-63 |
| 25 | 23-24a | | 56 | 54 | | | |

## Verse map, I Maccabees 7

Sefaria numbers 47 verses; Rahlfs and most English Bibles number 50.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-2 | 1-2 | | 7-11 | 7-11 | | 17-19 | 18-20 |
| 3 | 3-4 | | 12 | 12-13 | | 20 | 21-22 |
| 4 | 5 | | 13-14 | 14-15 | | 21-45 | 23-47 |
| 5 | 6a | | 15 | 16a | | 46 | 48-49 |
| 6 | 6b | | 16 | 16b-17 | | 47 | 50 |

## Verse map, I Maccabees 8

Sefaria numbers 37 verses; Rahlfs and most English Bibles number 32. The English follows Rahlfs's order;
in 8:14-15 Fränkel's Hebrew has the two halves the other way round (14 is 12, 15 is 11b).

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-3 | 1-3 | | 14 | 11b-12a | | 29 | 26a |
| 4 | 4a | | 15 | 12b | | 30 | 26b |
| 5 | 4b | | 16-22 | 13-19 | | 31-34 | 27-30 |
| 6-10 | 5-9 | | 23 | 20a | | 35 | 31a |
| 11 | 10a | | 24 | 20b | | 36 | 31b |
| 12 | 10b | | 25-27 | 21-23 | | 37 | 32 |
| 13 | 11a | | 28 | 24-25 | | | |

## Verse map, I Maccabees 9

Sefaria numbers 75 verses; Rahlfs and most English Bibles number 73. Sefaria's 9:68 has Brenton's verse
number "66" left inside the English.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-8 | 1-8 | | 31 | 31-32 | | 59 | 58a |
| 9 | 9a | | 32-35 | 33-36 | | 60 | 58b |
| 10 | 9b | | 36 | 37a | | 61 | 59 |
| 11 | 10 | | 37 | 37b | | 62 | 60a |
| 12 | 11a | | 38-43 | 38-43 | | 63 | 60b |
| 13 | 11b | | 44 | 44a | | 64-67 | 61-64 |
| 14 | 11c-12a | | 45 | 44b | | 68 | 65-66a |
| 15 | 12b-13 | | 46-54 | 45-53 | | 69 | 66b |
| 16 | 14-15 | | 55 | 54a | | 70 | 67-68a |
| 17 | 16 | | 56 | 54b-55a | | 71 | 68b-69 |
| 18 | 17-18 | | 57 | 55b-56 | | 72-75 | 70-73 |
| 19-30 | 19-30 | | 58 | 57 | | | |

## Verse map, I Maccabees 10

Sefaria numbers 96 verses; Rahlfs and most English Bibles number 89. Brenton's text here has stray
punctuation at 10:73 ("in the; hundred"), 10:75 ("Jamnia,...") and 10:83 ("but; they"), and at 10:95 reads
"having any spoils" where the Greek has "many spoils".

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-11 | 1-11 | | 41-46 | 38-43 | | 68 | 63a |
| 12 | 12-13 | | 47 | 44-45 | | 69 | 63b |
| 13-18 | 14-19 | | 48-53 | 46-51 | | 70-74 | 64-68 |
| 19 | 20a | | 54 | 52a | | 75 | 69a |
| 20 | 20b | | 55 | 52b | | 76 | 69b |
| 21-24 | 21-24 | | 56 | 53 | | 77-78 | 70-71 |
| 25 | 25a | | 57 | 54a | | 79 | 72a |
| 26 | 25b | | 58 | 54b | | 80 | 72b |
| 27-30 | 26-29 | | 59 | 55a | | 81 | 73 |
| 31 | 30a | | 60 | 55b-56a | | 82 | 74-75a |
| 32 | 30b | | 61 | 56b | | 83 | 75b |
| 33-38 | 31-36 | | 62-67 | 57-62 | | 84 | 75c-76 |
| 39 | 37a | | | | | 85-95 | 77-87 |
| 40 | 37b | | | | | 96 | 88-89 |

## Verse map, I Maccabees 11

Sefaria numbers 82 verses; Rahlfs and most English Bibles number 74. Brenton's text breaks off at 11:6
("had done,..."). Rahlfs reads Asor at 11:67 (Sefaria 11:76), where Brenton has Nasor.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-3 | 1-3 | | 29 | 25-26 | | 56 | 47b-48 |
| 4 | 4a | | 30-40 | 27-37 | | 57-59 | 49-51 |
| 5 | 4b | | 41 | 38a | | 60 | 52-53a |
| 6 | 5a | | 42 | 38b | | 61 | 53b |
| 7 | 5b | | 43 | 39a | | 62-64 | 54-56 |
| 8-10 | 6-8 | | 44 | 39b | | 65 | 57a |
| 11 | 9a | | 45 | 40 | | 66 | 57b |
| 12 | 9b | | 46 | 41a | | 67-68 | 58-59 |
| 13 | 10 | | 47 | 41b | | 69 | 60a |
| 14 | 11 | | 48 | 42a | | 70 | 60b |
| 15 | 12a | | 49 | 42b | | 71-73 | 61-63 |
| 16 | 12b-13 | | 50-52 | 43-45 | | 74 | 64-65 |
| 17-24 | 14-21 | | 53 | 46a | | 75-79 | 66-70 |
| 25 | 22a | | 54 | 46b | | 80 | 71-72 |
| 26 | 22b | | 55 | 47a | | 81-82 | 73-74 |
| 27-28 | 23-24 | |  |  | |  |  |

## Verse map, I Maccabees 12

Sefaria numbers 55 verses; Rahlfs and most English Bibles number 53. Brenton's text has Darius at 12:8
(Sefaria), where Rahlfs and Fränkel have Areus; "Oniares" at 12:20, where Rahlfs has "to Onias"; and no
stop after "our's are your's" at 12:24.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-2 | 1-2 | | 25-42 | 24-41 | | 47-51 | 46-50 |
| 3 | 3a | | 43 | 42-43 | | 52 | 51-52a |
| 4 | 3b | | 44 | 44 | | 53 | 52b |
| 5-22 | 4-21 | | 45 | 45a | | 54 | 53a |
| 23 | 22-23a | | 46 | 45b | | 55 | 53b |
| 24 | 23b | |  |  | |  |  |

## Verse map, I Maccabees 13

Sefaria numbers 56 verses; Rahlfs and most English Bibles number 53. Brenton's text has a stray "8" inside 13:7 (Sefaria); "the scarlet robe" at 13:36, where Rahlfs has τὴν βαίνην, a palm branch; and Gaza at 13:43,
where Rahlfs has Γαζαρα (Gezer), as Fränkel does.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1 | 1 |  | 22 | 22a |  | 38-46 | 38-46 |
| 2 | 2-3a |  | 23 | 22b |  | 47 | 47a |
| 3 | 3b |  | 24 | 23-24 |  | 48 | 47b-48a |
| 4-6 | 4-6 |  | 25-26 | 25-26 |  | 49 | 48b |
| 7 | 7-8 |  | 27 | 27-28 |  | 50 | 49a |
| 8-15 | 9-16 |  | 28-29 | 29-30 |  | 51 | 49b |
| 16 | 17-18a |  | 30 | 31-32a |  | 52-53 | 50-51 |
| 17 | 18b |  | 31 | 32b |  | 54 | 52a |
| 18-19 | 19-20 |  | 32-35 | 33-36 |  | 55 | 52b |
| 20 | 21a |  | 36 | 37a |  | 56 | 53 |
| 21 | 21b |  | 37 | 37b |  |  |  |

## Verse map, I Maccabees 14

Sefaria numbers 52 verses; Rahlfs and most English Bibles number 49. Brenton's text has "At Saramel"
at 14:31 (Sefaria), where Rahlfs has the untranslated ασαραμελ; "sang" at 14:39, where Rahlfs has "saw"; and Jarib
for Joarib at 14:33.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-17 | 1-17 |  | 29 | 27a |  | 42 | 37 |
| 18 | 18-19 |  | 30 | 27b |  | 43 | 38-39 |
| 19 | 20a |  | 31 | 27c-28 |  | 44-45 | 40-41 |
| 20 | 20b |  | 32 | 29a |  | 46 | 42-43a |
| 21 | 21 |  | 33 | 29b |  | 47 | 43b |
| 22 | 22a |  | 34 | 30a |  | 48-49 | 44-45 |
| 23 | 22b |  | 35 | 30b-31 |  | 50 | 46-47 |
| 24-26 | 23-25 |  | 36-39 | 32-35 |  | 51-52 | 48-49 |
| 27 | 26a |  | 40 | 36a |  |  |  |
| 28 | 26b |  | 41 | 36b |  |  |  |

## Verse map, I Maccabees 15

Sefaria numbers 43 verses; Rahlfs and most English Bibles number 41. Brenton's text has Aradus at
15:21 (Sefaria), where Rahlfs has Phaselis (Fränkel פזילוס), and Aradus again at 15:22, as Rahlfs does.

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1-2 | 1-2 |  | 16-19 | 19-22 |  | 31 | 31a |
| 3 | 3a |  | 20 | 23a |  | 32 | 31b |
| 4 | 3b-4 |  | 21 | 23b |  | 33-35 | 32-34 |
| 5 | 5-6 |  | 22 | 23c |  | 36 | 35a |
| 6-9 | 7-10 |  | 23-26 | 24-27 |  | 37 | 35b-36a |
| 10 | 11-12 |  | 27 | 28a |  | 38 | 36b |
| 11-14 | 13-16 |  | 28 | 28b |  | 39-43 | 37-41 |
| 15 | 17-18 |  | 29-30 | 29-30 |  |  |  |

## Verse map, I Maccabees 16

Sefaria numbers 25 verses; Rahlfs and most English Bibles number 24. Brenton's text has "the holy
trumpets" at 16:9 (Sefaria), where Rahlfs has only "the trumpets".

| Sefaria | Rahlfs | | Sefaria | Rahlfs | | Sefaria | Rahlfs |
|---|---|---|---|---|---|---|---|
| 1 | 1 |  | 13 | 13 |  | 23 | 21b |
| 2 | 2a |  | 14 | 14a |  | 24 | 22 |
| 3 | 2b |  | 15 | 14b |  | 25 | 23-24 |
| 4-11 | 3-10 |  | 16-21 | 15-20 |  |  |  |
| 12 | 11-12 |  | 22 | 21a |  |  |  |

## Not here yet

- **Yosippon** (Sefer Yosippon, 10th century, in Hebrew), which retells the Maccabean history: not on
  Sefaria, and Hebrew Wikisource has only its first chapters.
- The Greek of Josephus, and the Greek and Roman historians (Polybius, Diodorus, Livy) on Antiochus IV.
- Commentaries on Daniel other than Rashi (Ibn Ezra, Malbim), and the Yerushalmi beyond Sukkah 5:7.
"""


def main():
    if "--readme" in sys.argv:
        write_readme()
        return
    want = sys.argv[1:]
    for e in CATALOGUE:
        if want and not any(e["path"] == w or e["path"].startswith(w.rstrip("/") + "/") for w in want):
            continue
        print(e["path"])
        if "wikisource" in e:
            versions, segments = fetch_wikisource(e)
            url = versions["grc"]["source"]
            refs = [e["wikisource"]]
        else:
            versions, segments = fetch_sefaria(e)
            refs = e["refs"]
            url = "https://www.sefaria.org/" + urllib.parse.quote(refs[0].replace(" ", "_"))
        if not segments:
            sys.exit(f"  nothing fetched for {e['path']}")
        doc = {"title": e["title"], "refs": refs, "url": url, "fetched": datetime.date.today().isoformat(),
               "versions": versions, "segments": segments}
        out = ROOT / (e["path"] + ".json")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"  {len(segments)} segments; " + "; ".join(f"{k}={v['version']} ({v['license']})"
                                                         for k, v in versions.items()))
    write_readme()


if __name__ == "__main__":
    main()
