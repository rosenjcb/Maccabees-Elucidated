# Source library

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
the marks: `re.sub(r"[\u0591-\u05bd\u05bf-\u05c7]", "", s)` keeps letters and maqaf.

I Maccabees verses below use Sefaria's numbering, as in `data/`, `content.py` and the book (chapter
1 has 62 verses). Sefaria's numbers differ from the standard ones throughout the book (the "very great
gladness" of standard 4:58 is Sefaria's 4:56). The Greek file uses Rahlfs's numbering, which is the
standard one; see the verse map for chapter 1 at the end. II Maccabees is cited by the standard numbers,
which the Greek file has and Fränkel's Hebrew doesn't.

| File | Source | Bears on (I Macc.) | What it is | License |
|------|--------|--------------------|------------|---------|
| [maccabees/1-maccabees-greek-rahlfs.json](maccabees/1-maccabees-greek-rahlfs.json) | I Maccabees in Greek (Septuagint, ed. Rahlfs 1935) | the whole book; ch. 1 has 64 verses here (see the verse map below) | The oldest surviving text of the book: the Greek from which Brenton and Fränkel both translate. Check any note that says what “the Greek” has against this. | grc: text public domain; Wikisource transcription CC BY-SA |
| [maccabees/1-maccabees-kahana.json](maccabees/1-maccabees-kahana.json) | I Maccabees, Hebrew translation of Avraham Kahana (HaSefarim HaChitzonim, 1937) | the whole book | A second, later Hebrew translation from the Greek, with Kahana's bracketed readings. Compare it with Fränkel where the two differ or where Fränkel's phrasing is unclear. Never replace Fränkel's text with it. | he: unknown |
| [maccabees/2-maccabees.json](maccabees/2-maccabees.json) | II Maccabees (Fränkel's Hebrew; Sefaria community English) | as for the Greek of II Maccabees below, but under Fränkel's own verse numbers | An independent account of the same events, with more detail on the Hellenizing high priests and on the martyrs. Fränkel's verse numbers here often differ from the standard ones (his 4:14 is the gymnasium of 4:12); cite II Maccabees by the standard numbering, checked in the Greek. | he: Public Domain; en: CC0 |
| [maccabees/2-maccabees-greek-rahlfs.json](maccabees/2-maccabees-greek-rahlfs.json) | II Maccabees in Greek (Septuagint, ed. Rahlfs 1935) | 1:10-17 (Jason, the gymnasium: 4:7-17); 1:22-25 (5:11-21); 1:30-36 (Apollonius: 5:24-26); 1:42-62 (6:1-11); 1:60-61 (Eleazar, the mother and seven sons: 6:18-7:42); 4:36-57 (10:1-8) | The original text of II Maccabees, in the standard verse numbering that English Bibles and the notes use. Check every II Maccabees citation against this file. | grc: text public domain; Wikisource transcription CC BY-SA |
| [josephus/antiquities-11.json](josephus/antiquities-11.json) | Josephus, Antiquities 11.8 (Whiston) | 1:1-9 | Alexander the Great, the Samaritans, and Alexander's visit to Jerusalem, where he bows to the high priest Jaddua: Josephus's version of the story the Talmud tells of Shimon HaTzaddik (Yoma 69a). | en: CC-BY-SA |
| [josephus/antiquities-12.json](josephus/antiquities-12.json) | Josephus, Antiquities book 12 (Whiston) | 1:10-62 (12.5 = Whiston 12:5:1-5); chapters 2-9 | From the Diadochi to the death of Judah. 12:5 retells I Maccabees 1 with its own details: the quarrel of the high priests, the Tobiads, Antiochus's entry, the Akra, the decrees, and the Samaritans' petition. 12:6-11 parallel chapters 2-9. | en: CC-BY-SA |
| [josephus/antiquities-13.json](josephus/antiquities-13.json) | Josephus, Antiquities book 13 (Whiston) | chapters 9-16 | Jonathan, Shimon and John Hyrcanus: the later chapters of I Maccabees, and beyond. | en: CC-BY-SA |
| [josephus/antiquities-14.json](josephus/antiquities-14.json) | Josephus, Antiquities 14.8 (Whiston) | 14:25 (Sefaria); 15:15-24 | Hyrcanus II and Antipater; 14.8.5 quotes a decree of the Roman Senate on Jewish envoys, among them Numenius son of Antiochus, who brought a golden shield. Josephus sets it under Hyrcanus II. | en: CC-BY-SA |
| [josephus/war-1.json](josephus/war-1.json) | Josephus, Jewish War 1.1-2 (Simhoni's Hebrew; Whiston) | 1:10-62; chapters 2-16 | Josephus's earlier, shorter account of Antiochus's capture of Jerusalem and the revolt, through John Hyrcanus. Its details sometimes differ from Antiquities (for example, on Onias). | he: Public Domain; en: Public Domain |
| [josephus/against-apion-2.json](josephus/against-apion-2.json) | Josephus, Against Apion 2.7-8 | 1:22-24 | Josephus answers the slanders that Greek writers attached to Antiochus's entry into the Temple, and says he plundered it for want of money. | he: CC-BY-SA; en: CC-BY-SA |
| [scripture/daniel-8.json](scripture/daniel-8.json) | Daniel 8 | 1:1-13 | The ram and the he-goat: Persia and Greece (8:20-21), the great horn broken into four (8:8, 22), and the little horn that ends the daily offering (8:9-14, 23-25). | he: Public Domain; en: Public Domain |
| [scripture/daniel-9.json](scripture/daniel-9.json) | Daniel 9:24-27 | 1:53 | The seventy weeks; 9:27 has שקוצים משמם. | he: Public Domain; en: Public Domain |
| [scripture/daniel-11.json](scripture/daniel-11.json) | Daniel 11 | 1:1-62 | The kings of the north and south. Historians read it as Alexander (11:3-4), the Ptolemies and Seleucids (11:5-20), and Antiochus IV (11:21-39): the Egyptian campaigns, the ships of Kittim (11:30), the desecration and השקוץ משומם (11:31), and the Hellenizers, מרשיעי ברית (11:32). Rashi reads 11:21 onward as Rome (see his commentary). | he: Public Domain; en: Public Domain |
| [scripture/daniel-12.json](scripture/daniel-12.json) | Daniel 12 | 1:53 | 12:11: שקוץ שמם. | he: Public Domain; en: Public Domain |
| [scripture/rashi-on-daniel-11.json](scripture/rashi-on-daniel-11.json) | Rashi on Daniel 11 | 1:1-62 | Rashi reads vv. 2-20 as the Persian and Greek kings (Alexander at v. 3, the fourfold division at v. 4, “Antiochus the wicked, king of Greece” at v. 17, Mattisyahu at v. 20), and vv. 21 onward as Rome. He cites Sefer Yosippon (“the book of Yosef ben Gurion”). | he: CC0; en: CC-BY |
| [scripture/verses-cited-in-chapter-1.json](scripture/verses-cited-in-chapter-1.json) | Verses cited in the notes to chapter 1 | 1:1-62 | Every Scripture verse the chapter 1 notes quote or cite, outside Daniel, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-2.json](scripture/verses-cited-in-chapter-2.json) | Verses cited in the notes to chapter 2 | 2:1-73 | Every Scripture verse the chapter 2 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-3.json](scripture/verses-cited-in-chapter-3.json) | Verses cited in the notes to chapter 3 | 3:1-60 | Every Scripture verse the chapter 3 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-4.json](scripture/verses-cited-in-chapter-4.json) | Verses cited in the notes to chapter 4 | 4:1-59 | Every Scripture verse the chapter 4 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-5.json](scripture/verses-cited-in-chapter-5.json) | Verses cited in the notes to chapter 5 | 5:1-65 | Every Scripture verse the chapter 5 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-6.json](scripture/verses-cited-in-chapter-6.json) | Verses cited in the notes to chapter 6 | 6:1-67 | Every Scripture verse the chapter 6 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-7.json](scripture/verses-cited-in-chapter-7.json) | Verses cited in the notes to chapter 7 | 7:1-47 | Every Scripture verse the chapter 7 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-8.json](scripture/verses-cited-in-chapter-8.json) | Verses cited in the notes to chapter 8 | 8:1-37 | Every Scripture verse the chapter 8 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-9.json](scripture/verses-cited-in-chapter-9.json) | Verses cited in the notes to chapter 9 | 9:1-75 | Every Scripture verse the chapter 9 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-10.json](scripture/verses-cited-in-chapter-10.json) | Verses cited in the notes to chapter 10 | 10:1-96 | Every Scripture verse the chapter 10 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-11.json](scripture/verses-cited-in-chapter-11.json) | Verses cited in the notes to chapter 11 | 11:1-82 | Every Scripture verse the chapter 11 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-12.json](scripture/verses-cited-in-chapter-12.json) | Verses cited in the notes to chapter 12 | 12:1-55 | Every Scripture verse the chapter 12 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-13.json](scripture/verses-cited-in-chapter-13.json) | Verses cited in the notes to chapter 13 | 13:1-56 | Every Scripture verse the chapter 13 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-14.json](scripture/verses-cited-in-chapter-14.json) | Verses cited in the notes to chapter 14 | 14:1-52 | Every Scripture verse the chapter 14 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-15.json](scripture/verses-cited-in-chapter-15.json) | Verses cited in the notes to chapter 15 | 15:1-43 | Every Scripture verse the chapter 15 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/verses-cited-in-chapter-16.json](scripture/verses-cited-in-chapter-16.json) | Verses cited in the notes to chapter 16 | 16:1-25 | Every Scripture verse the chapter 16 notes quote or cite, outside Daniel 8-12, to check the quotations against. Add a verse here when a note starts citing it. | he: Public Domain; en: Public Domain |
| [scripture/commentaries-on-cited-verses.json](scripture/commentaries-on-cited-verses.json) | Rashi, Radak and Ramban on verses cited in the notes | 1:19 (elephants); 2:66-70; 14:52; 15:34 | Rashi and Radak on I Melachim 10:22, quoting Targum Yonasan: שנהבים is שן דפיל, “elephant's tooth.” Rashi on Devarim 33:11: Moshe foresaw Chashmonai and his sons fighting the Greeks, “twelve sons of Chashmonai and Elazar” against myriads, and prayed for them. Ramban on Bereishis 49:10: the Hasmoneans, saints without whom the Torah would have been forgotten, were punished for taking the kingship, which belonged to Yehudah. Rashi on Bereishis 1:1: if the nations call Israel robbers for taking the land, the whole earth is God's, to give to whom He will. | he: CC-BY, CC-BY-NC, CC0, Public Domain |
| [mishnah/middot-1-6.json](mishnah/middot-1-6.json) | Mishnah Middos 1:6 | 1:53, 57; 4:43-45 | In the chamber of the Beis HaMoked the Hasmoneans stored the stones of the Altar “that the kings of Greece had defiled” (ששקצום מלכי יון). | he: Public Domain; en: CC-BY |
| [mishnah/middot-2-3.json](mishnah/middot-2-3.json) | Mishnah Middos 2:3 | 1:22-24, 37-39 | The thirteen breaches that the kings of Greece made in the soreg, the lattice around the Temple; when they were repaired, thirteen prostrations were instituted opposite them. | he: Public Domain; en: CC-BY |
| [mishnah/middot-3.json](mishnah/middot-3.json) | Mishnah Middos 3 | 4:44-47, 55 | The Altar and the court. 3:4: the Altar's stones were whole stones from the valley of Beis Kerem, dug from below virgin soil, on which no iron had been raised, for iron was created to shorten man's days and the Altar to lengthen them. 3:8: the crowns (עטרות) seen in the windows of the Heichal. | he: Public Domain; en: CC-BY |
| [mishnah/yoma-5-2.json](mishnah/yoma-5-2.json) | Mishnah Yoma 5:2 | 4:50 | After the Ark was taken away, a stone stood in its place in the Holy of Holies, from the days of the early prophets, called the Shesiyah: the Second Temple had no Ark. | he: Public Domain; en: CC-BY |
| [mishnah/bava-metzia-1-8.json](mishnah/bava-metzia-1-8.json) | Mishnah Bava Metzia 1:8 | 4:45 | A found document whose purpose is unknown: “let it lie until Eliyahu comes” (יהא מונח עד שיבא אליהו), the Mishnah's way of leaving a question open for a prophet. | he: Public Domain; en: CC-BY |
| [mishnah/sukkah-5-8.json](mishnah/sukkah-5-8.json) | Mishnah Sukkah 5:8 | 1:14-17 | The priestly watch of Bilgah always took its share in the south, with its ring fixed and its window closed. The Gemara (Sukkah 56b) and Tosefta explain why: Miriam bas Bilgah. | he: Public Domain; en: CC-BY |
| [mishnah/avodah-zarah-1-1.json](mishnah/avodah-zarah-1-1.json) | Mishnah Avodah Zarah 1:1 | 10:36 (three days before a festival) | For three days before the festivals of idolaters, one may not trade with them. | he: Public Domain; en: CC-BY |
| [mishnah/avot-1.json](mishnah/avot-1.json) | Mishnah Avos 1:2-5 | background to the period | Shimon HaTzaddik, Antigonus of Socho, and Yose ben Yoezer and Yose ben Yochanan, the first pair, who lived in the generation of the persecution. | he: Public Domain; en: CC-BY |
| [mishnah/rosh-hashanah-1-3.json](mishnah/rosh-hashanah-1-3.json) | Mishnah Rosh Hashanah 1:3 | 1:57; 4:51-57 | Messengers go out in Kislev to announce the new month, because of Chanukah. | he: Public Domain; en: CC-BY |
| [mishnah/taanit-2-8-10.json](mishnah/taanit-2-8-10.json) | Mishnah Taanis 2:8-10 | 1:35-36 (the Akra); 4:57 | The days written in Megillas Taanis, on which one may not fast or eulogize (2:8); no public fast is decreed on Rosh Chodesh, Chanukah or Purim (2:10). | he: Public Domain; en: CC-BY |
| [mishnah/megillah-3-4-6.json](mishnah/megillah-3-4-6.json) | Mishnah Megillah 3:4-6 | 4:51-57 | The Torah readings for the special Shabbasos and festivals; on Chanukah, the offerings of the princes (Bamidbar 7). | he: Public Domain; en: CC-BY |
| [mishnah/bava-kamma-6-6.json](mishnah/bava-kamma-6-6.json) | Mishnah Bava Kamma 6:6 | 4:49 | A Chanukah lamp set outside: the earliest Mishnah to mention the Chanukah light. | he: Public Domain; en: CC-BY |
| [mishnah/avodah-zarah-1-3.json](mishnah/avodah-zarah-1-3.json) | Mishnah Avodah Zarah 1:3 | 1:13 | The pagan festivals: Kalenda, Saturnalia, Kratesis, and the kings' day of genusia (the Gemara debates whether that is a coronation day or a birthday). | he: Public Domain; en: CC-BY |
| [mishnah/parah-3-5.json](mishnah/parah-3-5.json) | Mishnah Parah 3:5 | chapters 13-16 | The red heifers prepared by each Kohen Gadol, Yochanan Kohen Gadol among them. | he: Public Domain; en: CC-BY |
| [mishnah/sotah-9-10.json](mishnah/sotah-9-10.json) | Mishnah Sotah 9:10 | chapters 13-16 | The ordinances of Yochanan Kohen Gadol. | he: Public Domain; en: CC-BY |
| [mishnah/avot-3-2.json](mishnah/avot-3-2.json) | Mishnah Avos 3:2 | 7:31 | Rabbi Chanina, the deputy of the Kohanim: “Pray for the welfare of the kingdom, for were it not for fear of it, men would swallow one another alive.” | he: Public Domain; en: CC-BY |
| [mishnah/menachot-13-10.json](mishnah/menachot-13-10.json) | Mishnah Menachos 13:10 | 10:53-63 (Ptolemy Philometor) | Beis Chonyo, the temple Onias built in Egypt: Kohanim who served there may not serve in the Temple in Jerusalem. | he: Public Domain; en: CC-BY |
| [mishnah/pesachim-9-2.json](mishnah/pesachim-9-2.json) | Mishnah Pesachim 9:2 | 2:1 | The “distant journey” that puts off the pesach offering is, for Rabbi Akiva, “from Modiin outward” (מן המודיעים ולחוץ): Modiin as a measure of distance from Jerusalem. | he: Public Domain; en: CC-BY |
| [mishnah/chagigah-3-5.json](mishnah/chagigah-3-5.json) | Mishnah Chagigah 3:5 | 2:1 | Potters are believed about the purity of earthenware “from Modiin inward” (מן המודיעית ולפנים), but not beyond it. | he: Public Domain; en: CC-BY |
| [mishnah/sanhedrin-9-6.json](mishnah/sanhedrin-9-6.json) | Mishnah Sanhedrin 9:6 | 2:24-27 | One who cohabits with a gentile woman: “zealots may strike him” (קנאין פוגעין בו), the law of Pinchas and Zimri. | he: Public Domain; en: CC-BY |
| [mishnah/sotah-8.json](mishnah/sotah-8.json) | Mishnah Sotah 8 | 3:54-58 | The kohen anointed for war and the exemptions of Devarim 20: who built a house, planted a vineyard, betrothed a wife, or is fearful returns home; but in a war of mitzvah all go out, “even a bridegroom from his chamber” (8:7). | he: Public Domain; en: CC-BY |
| [tosefta/sukkah-4-28.json](tosefta/sukkah-4-28.json) | Tosefta Sukkah 4:28 (ed. Lieberman) | 1:14-17, 21-23 | Miriam of the watch of Bilgah, who apostatized and married an officer of the Greek kings; when the gentiles entered the Heichal she struck the roof of the Altar: “Lukos, lukos!” Also another reason for Bilgah's penalty. | he: CC-BY |
| [yerushalmi/sukkah-5-8.json](yerushalmi/sukkah-5-8.json) | Yerushalmi Sukkah 5:8 (Guggenheimer's numbering) | 1:14-17, 21-23 | The Yerushalmi's account of Bilgah's watch and Miriam bas Bilgah. | he: CC-BY; en: CC-BY |
| [bavli/shabbat-26a.json](bavli/shabbat-26a.json) | Bavli Shabbos 26a | 11:68 (the Ladder of Tyre) | The fishers of the purple-dye snail worked the coast from the Ladder of Tyre to Haifa. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/shabbat-21b.json](bavli/shabbat-21b.json) | Bavli Shabbos 21b | 1:23 (the Menorah); 1:53-57; 4:36-57 | מאי חנוכה: the Greeks defiled the oils of the Heichal; the one cruse sealed by the Kohen Gadol; the eight days. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/yoma-69a.json](bavli/yoma-69a.json) | Bavli Yoma 69a | 1:1-9 | Alexander of Macedon bows before Shimon HaTzaddik, who came out to meet him at Antipatris in the priestly garments; the day of Har Gerizim, 25 Teves. (Megillas Taanis puts that day on 21 Kislev.) | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/avodah-zarah-9a-10a.json](bavli/avodah-zarah-9a-10a.json) | Bavli Avodah Zarah 9a-10a | 1:13, 22, 53 | The kingdoms' years “in the presence of the Temple” (Persia 34, Greece 180, the Hasmoneans 103, Herod 103) (9a); “in the Diaspora one counts only by the Greek kings” (10a), the era later called מנין שטרות. The Talmud itself does not use that phrase. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/avodah-zarah-52b.json](bavli/avodah-zarah-52b.json) | Bavli Avodah Zarah 52b | 1:23, 53-57; 4:43-45 | The stones of the Altar that the Greek kings defiled, and why the Hasmoneans stored them away; on the gentiles' entry into the Heichal and the status of its vessels. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/rosh-hashanah-18b.json](bavli/rosh-hashanah-18b.json) | Bavli Rosh Hashanah 18b | 1:42-52 | 3 Tishrei: the Greek kingdom forbade mentioning the name of Heaven; when the Hasmoneans prevailed they had it written even in documents. On whether Megillas Taanis still holds. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/avodah-zarah-8b.json](bavli/avodah-zarah-8b.json) | Bavli Avodah Zarah 8b | chapter 8 | Rome and Israel: Rav Dimi's account of the Romans' thirty-two battles with the Greeks, won only when they joined with Israel, and how long the Romans kept faith with Israel; the wicked kingdom's rule over Israel for 180 years before the Temple was destroyed. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/taanit-18b.json](bavli/taanit-18b.json) | Bavli Taanis 18b | 7:41-46 | On the days of Megillas Taanis. Nicanor's Day, 13 Adar: Nicanor, one of the Greek governors, waved his hand daily against Jerusalem; when the Hasmoneans prevailed they cut off his thumbs and big toes and hung them at the gates of Jerusalem. Also Trajan's Day, 12 Adar. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sukkah-56b.json](bavli/sukkah-56b.json) | Bavli Sukkah 56b | 1:14-17, 21-23 | Miriam bas Bilgah, who married a Greek officer and struck the Altar: “Lukos, lukos (wolf, wolf)!” | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/gittin-56b.json](bavli/gittin-56b.json) | Bavli Gittin 56b | 10:75 (Yavneh) | Rabban Yochanan ben Zakkai before Vespasian asks for Yavneh and its Sages. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/gittin-57b.json](bavli/gittin-57b.json) | Bavli Gittin 57b | 1:58-61 | The woman and her seven sons, killed for refusing to bow to an idol (cf. II Maccabees 7). The Talmud sets the story in the Roman period, not under Antiochus. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/megillah-11a.json](bavli/megillah-11a.json) | Bavli Megillah 11a | background; chapter 2 | On Vayikra 26:44, ולא געלתים: in the days of the Greeks, “I set up for them Shimon HaTzaddik, Chashmonai and his sons, and Mattisyahu the Kohen Gadol.” | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/megillah-6a.json](bavli/megillah-6a.json) | Bavli Megillah 6a | 11:76 (Gennesar) | Rabbi Yochanan identifies the towns of Naftali: Kinneres is Ginosar. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/megillah-9a-9b.json](bavli/megillah-9a-9b.json) | Bavli Megillah 9a-9b | 1:18-20 (the Ptolemies); the Greek translation | King Talmai (Ptolemy II) and the seventy-two elders who translated the Torah into Greek: the Septuagint, to which our English version belongs. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/menachot-109b.json](bavli/menachot-109b.json) | Bavli Menachos 109b | 10:53-63 (Ptolemy Philometor) | The Talmud's two accounts of how Chonyo, son of Shimon HaTzaddik, came to build an altar in Alexandria; it was the setting of Mishnah Menachos 13:10. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/menachot-28b.json](bavli/menachot-28b.json) | Bavli Menachos 28b | 1:23; 4:48 | The Menorah of the Hasmoneans, first of iron spits overlaid with tin, then silver, then gold. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/tamid-31b-32b.json](bavli/tamid-31b-32b.json) | Bavli Tamid 31b-32b | 1:1-9 | Alexander of Macedon questions the elders of the south, and reaches the gate of Gan Eden; the eye that is never satisfied. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sanhedrin-91a.json](bavli/sanhedrin-91a.json) | Bavli Sanhedrin 91a | 1:1-9 | Geviha ben Pesisa answers the Africans, Egyptians and Ishmaelites before Alexander of Macedon. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/bava-kamma-97b.json](bavli/bava-kamma-97b.json) | Bavli Bava Kamma 97b | 15:5 (Sefaria) | The coin of Jerusalem: David and Shlomo on one side, Jerusalem the holy city on the other; and the coin of Avraham. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/berakhot-29a.json](bavli/berakhot-29a.json) | Bavli Berachos 29a | 16:25 (Sefaria) | “Do not trust in yourself until the day of your death”: Yochanan the Kohen Gadol served eighty years in the High Priesthood and in the end became a Sadducee. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sotah-33a.json](bavli/sotah-33a.json) | Bavli Sotah 33a | 16:25 (Sefaria) | Yochanan the Kohen Gadol hears a heavenly voice from the Holy of Holies: the young men who went to war at Antioch have won. Josephus tells the same of Hyrcanus (Antiquities 13.10.3). | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sotah-48b.json](bavli/sotah-48b.json) | Bavli Sotah 48b | 4:45; 9:27; 14:45 (Sefaria) | When the last prophets, Chaggai, Zechariah and Malachi, died, the holy spirit departed from Israel; and the Urim and Tumim ceased with the first prophets. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/kiddushin-66a.json](bavli/kiddushin-66a.json) | Bavli Kiddushin 66a | 14:39-50 (Sefaria); chapters 13-16 | King Yannai's feast: “Let the crown of kingship suffice you; leave the crown of priesthood to the seed of Aharon.” The Hasmonean union of rule and High Priesthood, questioned. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/taanit-29a.json](bavli/taanit-29a.json) | Bavli Taanis 29a | 2:1; 14:33 (Sefaria) | The Temple was destroyed on the day the watch of Yehoyariv, the Hasmoneans' watch, served. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sotah-49b.json](bavli/sotah-49b.json) | Bavli Sotah 49b | background to 1:14-17 | “Cursed is one who teaches his son Greek wisdom,” said at the siege during the Hasmonean civil war, generations after our chapter; and Greek language as distinct from Greek wisdom. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/shabbat-19a.json](bavli/shabbat-19a.json) | Bavli Shabbos 19a | 2:32-44 | A siege of gentile towns is not begun less than three days before Shabbos, but once begun it goes on; Shammai read “until it falls” (Devarim 20:20) as “even on Shabbos.” | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/eruvin-45a.json](bavli/eruvin-45a.json) | Bavli Eruvin 45a | 2:32-44 | Gentiles besieging Jewish towns: for money, one does not take up arms on Shabbos; for lives, or at a town near the border even for straw, one goes out armed and desecrates Shabbos. David at Keilah. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/yoma-85b.json](bavli/yoma-85b.json) | Bavli Yoma 85b | 2:32-44 | Why saving life overrides Shabbos: “desecrate one Shabbos for him, that he may keep many” (R. Shimon ben Menasya), and Shmuel's “live by them (Vayikra 18:5), and not die by them.” | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sanhedrin-82a-82b.json](bavli/sanhedrin-82a-82b.json) | Bavli Sanhedrin 82a-82b | 2:24-27, 56 | Pinchas and Zimri: one who comes to ask whether he may strike is not told to (הבא לימלך אין מורין לו); Zimri's names; the miracles done for Pinchas. | he: CC-BY-SA; en: CC-BY-NC |
| [bavli/sotah-44b.json](bavli/sotah-44b.json) | Bavli Sotah 44b | 3:54-58 | The exemptions from war apply to a discretionary war, not to a war of mitzvah; Rabbi Yehudah's “obligatory war”; the “fearful” as one afraid because of his sins. | he: CC-BY-SA; en: CC-BY-NC |
| [midrash/bereshit-rabbah-2-4.json](midrash/bereshit-rabbah-2-4.json) | Bereishis Rabbah 2:4 | 1:42-52 | “Darkness” (Bereishis 1:2) is the exile of Greece, “which darkened the eyes of Israel with its decrees, saying: Write on the horn of the ox that you have no portion in the God of Israel.” | he: CC-BY-NC; en: CC-BY |
| [midrash/bereshit-rabbah-44-17.json](midrash/bereshit-rabbah-44-17.json) | Bereishis Rabbah 44:17 | 1:1-13 | The four kingdoms read into Avraham's vision (Bereishis 15:12); Greece among them. | he: CC-BY-NC; en: CC-BY |
| [midrash/bereshit-rabbah-65-22.json](midrash/bereshit-rabbah-65-22.json) | Bereishis Rabbah 65:22 | 1:44, 51-52; chapter 7 | Yosef Meshisa, who entered the Temple Mount for the enemies and brought out the golden Menorah; and Yakum of Tzeroros, who mocked his uncle Yose ben Yoezer of Tzereda on the way to his execution. The Midrash does not name the enemies; Yose ben Yoezer places the story in the Hasmonean era. | he: CC-BY-NC; en: CC-BY |
| [midrash/vayikra-rabbah-13-5.json](midrash/vayikra-rabbah-13-5.json) | Vayikra Rabbah 13:5 | 1:1-13 | The four kingdoms in the visions of Daniel and in the unclean animals of Vayikra 11. | he: CC-BY-NC; en: CC-BY |
| [midrash/eichah-rabbah-1-50.json](midrash/eichah-rabbah-1-50.json) | Eichah Rabbah 1:50 | 1:58-61 | Miriam bas Nachtom and her seven sons, each commanded by the emperor (קיסר) to bow to an image: the Midrash's telling, again set under Rome. | he: CC-BY-NC; en: CC-BY |
| [midrash/seder-olam-rabbah-30.json](midrash/seder-olam-rabbah-30.json) | Seder Olam Rabbah 30 | 1:1-13 | The rabbinic chronology of the Second Temple. The he-goat of Daniel 8:21 and the mighty king of Daniel 11:3 are “Alexander of Macedon, who reigned twelve years”; with him prophecy ceased. | he: Public Domain; en: CC0 |
| [megillot/megillat-taanit.json](megillot/megillat-taanit.json) | Megillas Taanis, with the scholion (Warsaw, 1874) | 1:35-36 (23 Iyar); 1:53-57 (3 and 25 Kislev); 6:67 (28 Shevat, Antiochus removed from Jerusalem); chapters 4-16 | The Aramaic list of the Second Temple's days of victory, on which fasting and eulogy are forbidden, with its Hebrew scholion. Many entries are Hasmonean; the scholion is much later than the list, and its explanations are not always reliable. | he: Public Domain; en: CC-BY |
| [megillot/megillat-antiochus.json](megillot/megillat-antiochus.json) | Megillas Antiochus (Aramaic; Hebrew; English) | 1:1-62; chapters 2-6 | A post-Talmudic Aramaic scroll of the Chanukah story, read in some communities on Chanukah. It is legendary and confuses persons and events; use it for how the story was told, not as history. | arc: CC-BY-SA; he: CC-BY-SA; en: CC-BY-SA |
| [halachah/rambam-chanukah-3.json](halachah/rambam-chanukah-3.json) | Rambam, Hilchos Megillah VaChanukah 3:1-3 | 1:22-62; 4:36-57 | The Rambam's summary: the kings of Greece decreed against Israel, abolished their religion, seized their property and daughters, entered the Heichal, breached it and defiled what was pure; then the Hasmoneans prevailed. | he: CC-BY-SA; en: CC-BY-NC |
| [halachah/rambam-fasts-1.json](halachah/rambam-fasts-1.json) | Rambam, Hilchos Taaniyos 1:1-4 | 3:46-54 | It is a positive commandment to cry out and sound the trumpets over every trouble that comes upon the community (Bamidbar 10:9); this is a way of repentance. | he: CC-BY-SA; en: CC-BY-NC |
| [halachah/rambam-kings-5-1.json](halachah/rambam-kings-5-1.json) | Rambam, Hilchos Melachim 5:1 | 3:54-58 | A war of mitzvah: against the seven nations, against Amalek, and “to help Israel against an enemy that has come upon them” (ועזרת ישראל מיד צר שבא עליהם). | he: CC-BY-SA; en: CC-BY-NC |
| [liturgy/al-hanisim.json](liturgy/al-hanisim.json) | Al HaNissim for Chanukah (Siddur Ashkenaz) | 1:42-52, 60-62 | “When the wicked Greek kingdom rose against Your people Israel, to make them forget Your Torah and to remove them from the statutes of Your will.” | he: Public Domain |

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
