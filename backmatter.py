"""The back matter: Sources (the texts of the edition and the works its notes cite) and the Glossary.

SOURCES is a list of ("h", heading), ("p", paragraph) and ("e", entry) items; an entry is set with a hanging
indent. GLOSSARY is a list of (heading, introduction, entries), each entry a (term, definition) pair, set in
two columns. Both use the HTML subset of the notes (<i>, <b> and he()), and %H% for HASHEM. make_tex.py
turns them into build/back.tex.

Editions and licenses are those recorded in data/*.json and sources/*.json ("versions"); the lists of
tractates are those the notes cite. Keep both in step with the notes when they change. The works' titles
link to them (<a href>; make_tex.py links the citations in these strings itself, as in the notes).
"""
from chapters import he
from links import sefaria


def a(url, text):
    return f'<a href="{url}">{text}</a>'


def on_sefaria(title, text):
    """text, linked to the work on Sefaria."""
    return a(sefaria(title), text)


TAANIS = on_sefaria("Megillat Ta'anit", "Megillas Taanis,")
AL_HANISSIM = on_sefaria("Siddur Ashkenaz, Shabbat, Minchah, Amidah, Thanksgiving, Al Hanisim for Chanukkah",
                         "Al HaNissim,")
GREEK_1 = ("https://el.wikisource.org/wiki/"
           "%CE%9C%CE%B1%CE%BA%CE%BA%CE%B1%CE%B2%CE%B1%CE%AF%CF%89%CE%BD_%CE%91%27_%28Rahlfs%29")

SOURCES = [
    ("p",
     "The texts of this edition, and the works cited in its notes and introductions, with the editions "
     "consulted. The Hebrew and English texts were taken from Sefaria’s public text export and are printed "
     "as published there. The other works were consulted in the digital editions published by Sefaria "
     f"({a('https://www.sefaria.org/', 'sefaria.org')}), which records the source and license of each, except "
     "the Greek of I and II Maccabees, which was taken from Greek Wikisource. In the digital edition the "
     "titles below and the citations in the notes are links to the texts."),

    ("h", "The Texts of This Edition"),
    ("e",
     f"<b>The Hebrew text.</b> Seckel Isaac Fränkel, {he('כתובים אחרונים')}, <i>Kesuvim Acharonim</i> "
     "(Leipzig, 1830), a Hebrew translation of the Apocrypha from the Greek. Public domain. Digitized by "
     f"Da’at ({a('https://www.daat.ac.il/', 'daat.ac.il')}) and published by Sefaria as the Hebrew of "
     f"{on_sefaria('The Book of Maccabees I', '<i>The Book of Maccabees I.</i>')}"),
    ("e",
     "<b>The English text.</b> The version that Sefaria publishes as “Brenton’s Septuagint,” taken from "
     "Wikisource’s <i>1 Maccabees</i> (en.wikisource.org, “"
     f"{a('https://en.wikisource.org/wiki/Translation:1_Maccabees', 'Translation:1 Maccabees')}”). In all but "
     "a few verses it is the text of the King James Version (1611); see the <a href=\"#preface.3\">Preface</a>. Verse 2:57 is from "
     "Sefaria’s “Brenton’s Septuagint — updated.” Both are licensed CC BY-SA."),
    ("e",
     "<b>The Greek text.</b> <i>Septuaginta,</i> ed. Alfred Rahlfs (Stuttgart, 1935): I and II Maccabees, "
     f"as transcribed on {a(GREEK_1, 'Greek Wikisource')}. The text is in the public domain; the "
     "transcription is licensed CC BY-SA."),
    ("e",
     f"<b>Kahana.</b> Avraham Kahana, {he('הספרים החיצונים')}, <i>HaSefarim HaChitzonim</i> (1937): a "
     "second Hebrew translation of I Maccabees from the Greek, cited where it reads differently from "
     f"Fränkel. Published by {on_sefaria('The Book of Maccabees I (Kahana Translation)', 'Sefaria')} from "
     "Hebrew Wikisource."),

    ("h", "Works Cited in the Notes"),
    ("e",
     "<b>Scripture.</b> The Hebrew text of the Tanach as published by Sefaria (“Tanach with Text Only,” "
     "from tanach.us), with the English of the Jewish Publication Society’s translation of 1917; both are "
     "in the public domain. Books are cited by their Hebrew names; the "
     "<a href=\"#glossary.3\">Glossary</a> gives the English."),
    ("e",
     "<b>Targum and commentaries.</b> Targum Onkelos on the Torah and Targum Yonasan on the Prophets; Rashi "
     "on the Torah, on the Prophets and on <i>Daniel;</i> Radak on the Prophets; the Ramban on the Torah. "
     "Texts as published by Sefaria."),
    ("e",
     "<b><i>II Maccabees.</i></b> The Greek in Rahlfs’s edition, above, and Fränkel’s Hebrew in "
     "<i>Kesuvim Acharonim,</i> which Sefaria publishes as "
     f"{on_sefaria('The Book of Maccabees II', '<i>The Book of Maccabees II.</i>')} Cited by the standard "
     "verse numbers, which Fränkel’s text does not follow; for that reason a citation links to the chapter "
     "on Sefaria, not to the verse."),
    ("e",
     f"<b>Josephus.</b> {on_sefaria('The Antiquities of the Jews', '<i>Antiquities of the Jews,</i>')} books "
     f"11–14; {on_sefaria('The War of the Jews', '<i>The Jewish War,</i>')} book 1; "
     f"{on_sefaria('Against Apion', '<i>Against Apion,</i>')} book 2. Quoted in the translation of William "
     "Whiston (1737), as published by Sefaria from Wikisource, and cited by Whiston’s book, chapter and "
     "section, as <i>Antiquities</i> 12.5.4."),
    ("e",
     "<b>Mishnah.</b> The text of the Romm edition (Vilna, 1913), cited by chapter and mishnah. Tractates "
     "cited: Avos, Avodah Zarah, Bava Metzia, Chagigah, Megillah, Menachos, Middos, Pesachim, Sanhedrin, "
     "Sotah, Succah, Yoma."),
    ("e",
     "<b>Talmud Bavli.</b> The text as published by Sefaria from Hebrew Wikisource, cited by the folio and "
     "side of the Vilna edition. Tractates cited: Avodah Zarah, Bava Kamma, Berachos, Eruvin, Gittin, "
     "Kiddushin, Megillah, Menachos, Rosh Hashanah, Sanhedrin, Shabbos, Sotah, Succah, Taanis, Tamid, Yoma."),
    ("e",
     f"<b>Midrash.</b> {on_sefaria('Bereshit Rabbah', '<i>Bereishis Rabbah</i>')} and "
     f"{on_sefaria('Eikhah Rabbah', '<i>Eichah Rabbah,</i>')} in the text of the Torat Emet edition, cited by "
     f"chapter and section; {on_sefaria('Seder Olam Rabbah', '<i>Seder Olam Rabbah</i>')} (Warsaw, 1904)."),
    ("e",
     f"<b>{TAANIS}</b> the Aramaic list of the days of the Second Temple on which fasting and "
     "eulogy were forbidden, many of them Hasmonean victories, with its Hebrew scholion (Warsaw, 1874). The "
     "scholion is later than the list, and its stories are cited as such."),
    ("e",
     f"<b>{on_sefaria('Megillat Antiochus', 'Megillas Antiochus,')}</b> an Aramaic scroll of the Chanukah "
     "story written after the Talmud, legendary in character; the text of the Open Siddur Project."),
    ("e",
     "<b>Rambam,</b> <i>Mishneh Torah:</i> "
     f"{on_sefaria('Mishneh Torah, Scroll of Esther and Hanukkah', '<i>Hilchos Chanukah</i>')} (of "
     f"<i>Hilchos Megillah VaChanukah</i>), {on_sefaria('Mishneh Torah, Fasts', '<i>Hilchos Taaniyos</i>')} and "
     f"{on_sefaria('Mishneh Torah, Kings and Wars', '<i>Hilchos Melachim,</i>')} cited by chapter and halachah."),
    ("e",
     f"<b>{AL_HANISSIM}</b> the thanksgiving said on Chanukah, in the text of the Siddur Ashkenaz published by "
     "Da’at."),
    ("e",
     "<b>Polybius,</b> the Greek historian of the second century BCE, cited in the notes to chapter 1 and, "
     "through Josephus, chapter 6."),

    ("h", "Licenses"),
    ("p",
     "The Hebrew text is in the public domain. The English text is licensed under Creative Commons "
     "Attribution-ShareAlike (CC BY-SA), and this edition, which reproduces it, is published under the same "
     "license: the elucidation, introductions, notes and diagrams, written for this edition, may be shared "
     "and adapted on the same terms, with attribution. Some of the digital texts that were consulted are "
     "licensed for noncommercial use only: the William Davidson translation of the Talmud, Eliyahu "
     "Touger’s translation of the <i>Mishneh Torah</i> and the Torat Emet text of Midrash Rabbah. The notes "
     "quote neither translation, but give translations of their own, and they quote the Midrash only in "
     "brief passages of its ancient text."),
    ("p",
     "This edition owes its texts to Sefaria, to Da’at, to Wikisource and to the Open Siddur Project, "
     "whose editors made them freely available."),
]

GLOSSARY = [
    ("Terms",
     "Hebrew and other terms used in the introductions and notes.",
     [
         ("Akeidah", "the binding of Yitzchak (<i>Bereishis</i> 22)."),
         ("Akra", "the fortress that the king’s men built in the City of David, overlooking the Temple; its "
                  "garrison held out until Shimon took it."),
         ("Al HaNissim", "“for the miracles”: the thanksgiving for Chanukah and Purim, said in the Shemoneh "
                         "Esrei and in the Grace after Meals."),
         ("Altar", "the Altar of burnt offerings in the Temple court."),
         ("Aron", "the Ark of the Covenant."),
         ("Beis HaMikdash", "the Holy Temple in Jerusalem; also called the Temple, or the Sanctuary."),
         ("Beis HaMoked", "a chamber of the Temple, in which the Hasmoneans stored away the stones of the "
                          "Altar that the Greek kings had defiled (<i>Middos</i> 1:6)."),
         ("bris milah", "circumcision."),
         ("Chanukah", "“dedication”: the eight days from the twenty-fifth of Kislev, kept for the dedication "
                      "of the Altar (4:51–57)."),
         ("Chashmonai", "the forebear from whom the family of Mattisyahu took its name, the Hasmoneans "
                        "(Josephus’s Asamoneus)."),
         ("Chasidim", "“the pious”; the Assideans of the English."),
         ("Diadochi", "“successors”: the generals of Alexander who divided his empire."),
         ("Eretz Yisrael", "the Land of Israel."),
         ("ethnarch", "“ruler of the nation,” the Greek title given to Shimon; the English has “governor” or “prince.”"),
         ("%H%", "“the Name”: the four-letter Name of God, as this edition writes it."),
         ("Heichal", "the sanctuary building of the Temple, in which the Menorah, the Table and the golden "
                     "Altar of incense stood."),
         ("Hellenizers", "Jews who took up Greek ways and sided with the Greek kings."),
         ("Kohen", "(pl. Kohanim) a priest, of the descendants of Aharon."),
         ("Kohen Gadol", "the High Priest."),
         ("Menorah", "the golden lampstand of the Temple."),
         ("Midrash", "the Sages’ expositions of Scripture."),
         ("Mishkan", "the Tabernacle of the wilderness."),
         ("Mishnah", "the Oral Law as compiled by Rabbi Yehudah HaNasi."),
         ("mitzvah", "a commandment."),
         ("nazir", "one who has taken the vow of a Nazirite (<i>Bamidbar</i> 6)."),
         ("Pesach, Shavuos, Sukkos", "the three pilgrimage festivals."),
         ("Sages", "the rabbis of the Mishnah and the Talmud."),
         ("Seleucid era", "the count of years “of the kingdom of the Greeks” by which the book dates events, "
                          "from 312/311 BCE; later called the count of documents."),
         ("Shabbos", "the Sabbath."),
         ("Shemittah", "the seventh year, in which the land lies fallow (<i>Vayikra</i> 25)."),
         ("soreg", "the low lattice fence around the Temple courts, which the kings of Greece breached in "
                   "thirteen places (<i>Middos</i> 2:3)."),
         ("Talmud", "the discussion of the Mishnah by the Sages who followed it; cited here from the "
                    "Talmud Bavli."),
         ("Torah", "the Five Books of Moshe, and the law they teach."),
         ("tzaraas", "the affliction of <i>Vayikra</i> 13–14, which can strike the stones of a house."),
         ("Yovel", "the Jubilee, the fiftieth year (<i>Vayikra</i> 25)."),
     ]),
    ("Months",
     "Counted from Nissan, in the spring.",
     [
         ("Iyar", "the second month."),
         ("Elul", "the sixth month."),
         ("Kislev", "the ninth month; the English has Casleu."),
         ("Shevat", "the eleventh month; the English has Sabat."),
         ("Adar", "the twelfth month."),
     ]),
    ("Books of Scripture",
     "The Hebrew names by which the notes cite them.",
     [
         ("Amos", "Amos"),
         ("Bamidbar", "Numbers"),
         ("Bereishis", "Genesis"),
         ("Daniel", "Daniel"),
         ("Devarim", "Deuteronomy"),
         ("Divrei HaYamim", "Chronicles"),
         ("Eichah", "Lamentations"),
         ("Esther", "Esther"),
         ("Ezra", "Ezra"),
         ("Iyov", "Job"),
         ("Melachim", "Kings"),
         ("Michah", "Micah"),
         ("Mishlei", "Proverbs"),
         ("Nechemiah", "Nehemiah"),
         ("Ovadiah", "Obadiah"),
         ("Shemos", "Exodus"),
         ("Shir HaShirim", "Song of Songs"),
         ("Shmuel", "Samuel"),
         ("Shoftim", "Judges"),
         ("Tehillim", "Psalms"),
         ("Tzefaniah", "Zephaniah"),
         ("Vayikra", "Leviticus"),
         ("Yechezkel", "Ezekiel"),
         ("Yehoshua", "Joshua"),
         ("Yeshayahu", "Isaiah"),
         ("Yirmiyahu", "Jeremiah"),
         ("Yoel", "Joel"),
         ("Zechariah", "Zechariah"),
     ]),
    ("Persons and Peoples",
     "The English text’s name, then the Hebrew text’s, and the name used in the introductions and notes.",
     [
         ("Aaron", f"{he('אהרן')}, Aharon."),
         ("Abraham", f"{he('אברהם')}, Avraham."),
         ("Absalom", f"{he('אבשלום')}, Avshalom."),
         ("Alcimus", f"{he('אליקים')}, Elyakim; the notes call him Alcimus. The Kohen Gadol appointed by "
                     "Demetrius I (chs. 7, 9)."),
         ("Alexander", f"{he('אלכסנדרוס')}: Alexander the Great (ch. 1); Alexander Balas, who claimed the "
                       "throne as a son of Antiochus IV (chs. 10–11)."),
         ("Ananias, Azarias, Misael", f"{he('חנניה')}, {he('עזריה')}, {he('מישאל')}: Chananiah, Azariah, "
                                      "Mishael."),
         ("Antiochus", f"{he('אנטיוכוס')}: Antiochus IV Epiphanes (chs. 1–6); his son Antiochus V Eupator "
                       "(chs. 6–7); Antiochus VI, son of Alexander Balas, the child whom Tryphon made king "
                       "(chs. 11–13); Antiochus VII, son of Demetrius I (ch. 15)."),
         ("Assideans", f"{he('חסידים')}, the Chasidim."),
         ("Caleb", f"{he('כלב')}, Kalev."),
         ("Demetrius", f"{he('דימיטריוס')}: Demetrius I, son of Seleucus (chs. 7–10); his son Demetrius II "
                       "(chs. 10–14)."),
         ("Eleazar, called Avaran", f"{he('אלעזר החורני')}, Elazar: the fourth son of Mattisyahu, killed "
                                    "beneath an elephant at Beis Zecharyah (ch. 6)."),
         ("Elias", f"{he('אליהו')}, Eliyahu."),
         ("Esau", f"{he('עשו')}, Esav."),
         ("Jacob", f"{he('יעקב')}, Yaakov."),
         ("Jambri, the children of", f"{he('בני ימברי')}, a clan of Medaba (ch. 9)."),
         ("Joannan, called Caddis", f"{he('יוחנן הקדשי')}, Yochanan: the eldest son of Mattisyahu, killed by "
                                    "the children of Jambri (ch. 9)."),
         ("Joarib, Jarib", f"{he('יהויריב')}, Yehoyariv: the priestly family of Mattisyahu."),
         ("John", f"{he('יוחנן')}, Yochanan: the father of Mattisyahu (ch. 2); the son of Shimon, whom "
                  "Josephus calls Hyrcanus, and who succeeded him (chs. 13, 16)."),
         ("Jonathan, called Apphus", f"{he('יונתן הופסי')}, Yonasan: the youngest son of Mattisyahu, leader "
                                     "after Yehudah and Kohen Gadol, taken and killed by Tryphon (chs. 9–13)."),
         ("Joseph", f"{he('יוסף')}, Yosef."),
         ("Joshua", f"{he('יהושע')}, Yehoshua."),
         ("Judas Maccabeus", f"{he('יהודה המכבי')}, Yehudah HaMakabi: the third son of Mattisyahu, leader "
                             "after his father, killed in battle (chs. 3–9)."),
         ("Lacedemonians", f"{he('אנשי אשפרתא')}, the Spartans."),
         ("Mattathias", f"{he('מתתיהו')}, Mattisyahu: a Kohen of the family of Yehoyariv, who began the "
                        "revolt at Modiin; the father of the five brothers (ch. 2)."),
         ("Nabathites", f"{he('אנשי נבו')}, the Nabateans, an Arab people east and south of the Jordan."),
         ("Phinees", f"{he('פינחס')}, Pinchas."),
         ("Ptolemee", f"{he('תלמי')}, Ptolemy: kings of Egypt (chs. 1, 10–11), and officers of that name, "
                      "among them Ptolemy son of Abubus, Shimon’s son-in-law, who murdered him (ch. 16)."),
         ("Saul", f"{he('שאול')}, Shaul."),
         ("Simon, called Thassi", f"{he('שמעון התסי')}, Shimon: the second son of Mattisyahu, leader after "
                                  "Yonasan, Kohen Gadol and ethnarch, murdered at Dok (chs. 13–16)."),
         ("Zambri", f"{he('זמרי')}, Zimri."),
     ]),
    ("Places",
     "The English text’s name, then the Hebrew text’s, with the name the introductions and notes use when "
     "it is another.",
     [
         ("Accaron", f"{he('עקרון')}, Ekron."),
         ("Adasa", f"{he('חדשה')} in the Hebrew text."),
         ("Adida", f"{he('חדידה')}, Chadid."),
         ("Alema", f"{he('עלמון')} in the Hebrew text."),
         ("Azotus", f"{he('אשדוד')}, Ashdod."),
         ("Bathzacharias", f"{he('בית סוחרה')} in the Hebrew text; Beis Zecharyah in the notes."),
         ("Bethbasi", f"{he('בית בשן')}; Beis Basi in the notes."),
         ("Bethhoron", f"{he('בית חורון')}, Beis Choron."),
         ("Bethsan", f"{he('בית שאן')}, Beis Shean."),
         ("Bethsura", f"{he('בית צור')}, Beis Tzur."),
         ("Capharsalama", f"{he('כפר שלמה')}, Kfar Shalom."),
         ("Carnaim", f"{he('קרניים')}, Karnayim."),
         ("Casphor, Casphon", f"{he('חשבון')}, Cheshbon."),
         ("Cedron", f"{he('קדרון')}, Kidron: a town between Judea and the coast, not the brook by "
                    "Jerusalem."),
         ("Celosyria", f"{he('ארם תחתון')}, “lower Aram”: Coele-Syria."),
         ("Chanaan", f"{he('כנען')}, Canaan."),
         ("Citims, Khettiim", f"{he('כתים')}, Kittim."),
         ("Dora", f"{he('דואר')}, Dor."),
         ("Elymais", f"{he('עילם')}, Eilam; Elymais in the notes."),
         ("Emmaus", f"{he('אמה')} in the Hebrew text."),
         ("Galaad", f"{he('גלעד')}, Gilead."),
         ("Galgala", f"{he('הגלגל')}, Gilgal."),
         ("Gazera", f"{he('גזר')}, Gezer."),
         ("Gennesar", f"{he('ים כינרת')}, the Sea of Kinneres."),
         ("Hebron", f"{he('חברון')}, Chevron."),
         ("Idumea", f"{he('אדום')}, Edom."),
         ("Jamnia", f"{he('יבנה')}, Yavneh."),
         ("Jericho", f"{he('יריחו')}, Yericho."),
         ("Joppa", f"{he('יפו')}, Yafo."),
         ("Juda, Judea", f"{he('יהודה')}; Judea in the notes."),
         ("Lydda", f"{he('לוד')}, Lod."),
         ("Machmas", f"{he('מכמש')}, Michmas."),
         ("Maspha", f"{he('מצפה')}, Mizpah."),
         ("Modin", f"{he('מודעית')}, Modiin."),
         ("Nasor", f"{he('חצר')}, Chatzor."),
         ("Ptolemais", f"{he('עכו')}, Acco; Ptolemais in the notes."),
         ("Raphon", f"{he('רבה')} in the Hebrew text."),
         ("Samaria", f"{he('שמרון')}, Shomron."),
         ("Sion", f"{he('ציון')}, Zion: in this book, the Temple Mount."),
         ("Sparta", f"{he('אשפרתא')}."),
         ("Thecoe", f"{he('תקוע')}, Tekoa."),
         ("Tyrus, Sidon", f"{he('צור')}, {he('צידון')}: Tzor and Tzidon."),
     ]),
]
