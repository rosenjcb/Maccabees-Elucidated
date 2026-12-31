"""The front matter: the notice on the back of the title page, and the Preface.

NOTICE is a list of paragraphs. PREFACE is a list of ("h", heading) and ("p", paragraph) items; a paragraph
right after a heading is set without an indent. Both use the HTML subset of the notes (<i>, <b> and he()),
and %H% for HASHEM. make_tex.py turns them into build/front.tex.

Facts here follow the same rule as the notes: check them against data/, sources/ or the reference given in
the comment, and cut what can't be checked.
"""
from chapters import he

NOTICE = [
    f"{he('ספר מקבים א')} · <i>The First Book of Maccabees,</i> with an elucidation, notes and diagrams.",
    "<b>Hebrew text:</b> Seckel Isaac Fränkel, <i>Kesuvim Acharonim</i> (Leipzig, 1830). Public domain.",
    "<b>English text:</b> the version that Sefaria publishes as “Brenton’s Septuagint,” from Wikisource. "
    "Licensed under Creative Commons Attribution-ShareAlike (CC BY-SA).",
    "The elucidation, introductions, notes and diagrams were written for this edition. The edition is "
    "published under the same license as its English text, CC BY-SA: it may be copied, shared and adapted, "
    "with attribution, under the same terms. The sources of every text are listed under "
    "<a href=\"#sources\">Sources</a> at the end of the book.",
    "Set in Frank Ruhl Libre and STIX Two Text.",
]

PREFACE = [
    ("p",
     # Sefaria numbering: 1:22 Egypt, 1:53 the abomination on the Altar, 2:24-25 Modiin, 4:51-57 the
     # dedication and the annual decree, 13:41 the yoke removed, 16:16 Shimon killed, 16:24 Yochanan.
     "The First Book of Maccabees is the history of the Hasmoneans. It opens with Alexander of Macedon and "
     "the kingdoms that his generals divided among themselves, and it tells how Antiochus IV Epiphanes "
     "plundered the Beis HaMikdash, set up an idolatrous altar upon its Altar and forbade the Torah on pain "
     "of death; how Mattisyahu the Kohen rose against the decrees at Modiin; how his son Yehudah HaMakabi "
     "defeated the king’s armies, purified the Sanctuary and dedicated a new Altar on the twenty-fifth of "
     "Kislev, and ordained that the eight days of the dedication be kept every year (4:51–57); and how "
     "Yehudah’s brothers Yonasan and Shimon, by war and by diplomacy, freed Judea from the yoke of the Greek "
     "kings, until Shimon was murdered and his son Yochanan took his place. After its opening survey, the "
     "book covers forty years, from the year 137 of the kingdom of the Greeks, 175 BCE, to the year 177."),
    ("p",
     # Jerome, Prologus Galeatus (c. 391): "Machabaeorum primum librum hebraicum repperi." Origen's title:
     # Eusebius, Ecclesiastical History 6.25. Shabbos 21b and Al HaNissim are in sources/.
     "It tells the history behind Chanukah, and it was written in Hebrew. "
     "Origen, in the third century, knew it by a Hebrew title, Sarbeth Sabanaiel, as Eusebius records; "
     "Jerome, about the year 391, wrote that he had found the first book of the Maccabees in Hebrew. That "
     "Hebrew is lost. The book is not one of the twenty-four books of Scripture, and the Sages did not hand "
     "it down; it survives in Greek, in the Septuagint, the Greek Bible that the Church preserved, and in "
     "translations made from the Greek. Jewish memory of those days was carried instead by the Talmud’s "
     "account of the cruse of oil (<i>Shabbos</i> 21b), by Al HaNissim, and in later generations by Megillas "
     "Antiochus. The book itself says nothing of the oil; it tells of the eight days of the dedication of "
     "the Altar."),

    ("h", "An Elucidated Edition"),
    ("p",
     "Readers of English today study Scripture, Mishnah and Talmud in editions that set the Hebrew text "
     "above a phrase-by-phrase English: each phrase is translated in bold type, the explanation is woven "
     "around the translation in regular type, and notes below draw on the Sages and the commentators. The "
     "First Book of Maccabees has had no such edition. Its English translations are made from the Greek and "
     "printed without a Hebrew text, and its Hebrew translations have no English. This edition was made to "
     "fill that gap. It follows the pattern of those editions closely, and it adds what this book needs: an "
     "account, phrase by phrase, of where its two translations agree and where they part."),

    ("h", "The Hebrew Text"),
    ("p",
     # Jewish Encyclopedia, "Fränkel, Seckel Isaac" (banker; Parchim 1765 - Hamburg 1835); Wikipedia, "Seckel
     # Isaac Fränkel" (the Hamburg Temple prayer book with Bresselau, 1818; the Latin title page).
     "The Hebrew is the translation of Seckel Isaac Fränkel (1765–1835), a banker and scholar of Hamburg, "
     "who with Meyer Israel Bresselau edited the prayer book of the new Hamburg Temple (1818), the first "
     "prayer book of the Reform movement. In 1830 he published at Leipzig a Hebrew translation of most of "
     f"the Apocrypha, {he('כתובים אחרונים')}, <i>Kesuvim Acharonim,</i> “the later writings.” Its Latin "
     "title page calls them books hitherto unknown to the Israelites, now turned from the Greek text into "
     "the Hebrew language."),
    ("p",
     # The examples are in the notes: 15:29 ("nachalasi", Yirmiyahu 2:7), 16:25 (the close of a reign in
     # Melachim). In the text: 5:25 and 5:34 (Casphor and Casphon, חשבון), 4:13 (Chetzron for Gazera).
     "Fränkel wrote in the language of Scripture. Where the Greek recalls a verse, he often renders it in "
     "that verse’s own words, and many notes in this edition point out the verse he echoes: the king’s "
     "charges against Shimon in the words of Yirmiyahu, the close of the book in the words with which the "
     "Book of Melachim closes a reign. He gives many places the biblical names he took them to be, so that "
     "the Greek’s Casphor becomes Cheshbon, and at times his name for a place, or his number, differs from "
     "the Greek’s altogether. His text is printed here without change, as Sefaria publishes it from the "
     "digitization of Da’at, and, like that text, without vowels."),

    ("h", "The English Text"),
    ("p",
     # Wikipedia, "The Septuagint version of the Old Testament (Brenton)": 1844 without the Apocrypha, added
     # from 1851. ebible.org, "Updated Brenton English Septuagint Introduction": the Apocrypha of 1851 were
     # "largely an adaptation of the Authorized Version". The comparison with the King James Version
     # (Wikisource, "Bible (King James)/1 Maccabees") was made for this edition: 875 of 954 verses agree word
     # for word, and 67 of the rest differ in at most two words. Sefaria's 1:1-3 and 2:57 are the exceptions
     # named below.
     "The English is the version that Sefaria publishes as “Brenton’s Septuagint,” and the notes call it "
     "Brenton, as Sefaria does. Sir Lancelot Brenton’s English Septuagint first appeared in 1844 without the "
     "Apocrypha; he added them in the edition of 1851, for the most part adapting the King James Version of "
     "1611. Sefaria took its text from Wikisource, and in nearly every verse it is the King James Version "
     "itself: of its 954 verses, 875 agree with the King James Version word for word, and most of the rest "
     "differ in a word or two of spelling or wording. The opening verses of chapter 1 read differently "
     "(“Alexandros the Makedonian”), and 2:57 comes from Sefaria’s “Brenton’s Septuagint — updated,” which "
     "reads Joshua where the King James Version has Jesus, the Greek form of the name."),
    ("p",
     "This English is printed as Sefaria publishes it, with its old spellings and its archaic words. The "
     "bold type of the elucidation reproduces it exactly; the words around it in regular type do the work "
     "of making it plain."),

    ("h", "Two Translations of a Lost Original"),
    ("p",
     "Fränkel and the King James translators both worked from the Greek, two centuries apart, and they "
     "made different choices. Often they agree closely. Often, too, the English has words that the Hebrew phrase "
     "lacks — a name where the Hebrew has only a verb, a title, a phrase or a whole clause — and the Hebrew "
     "has words that the English lacks; and sometimes the two name a different place or give a different "
     "number. Neither is the original, and where they differ, neither is necessarily nearer to the lost "
     "Hebrew. The elucidation shows each difference rather than smoothing it over, and the notes cite the "
     "Greek, in Rahlfs’s edition, where it helps to explain one. This edition does not try to reconstruct "
     "the original, or to correct either translation."),

    ("h", "How to Read This Edition"),
    ("p",
     "Each page opens with the Hebrew text, holding exactly the phrases that are explained on that page, so "
     "that a page may begin or end in the middle of a verse. In the Hebrew the verses are numbered with "
     "Hebrew letters, and in the elucidation with numerals. The first word of each section is set large."),
    ("p",
     "Below the rule, each Hebrew phrase is followed by a dash and its English. Words in <b>bold</b> are the "
     "English version’s own, quoted exactly, where they translate that Hebrew phrase; at times they are "
     "rearranged to follow the order of the Hebrew. Words of the English version that have no counterpart "
     "in the Hebrew phrase are printed in regular type, so that the bold always translates what is printed "
     f"above it. Thus {he('ויהי אחרי שובו מהכות את מצרים')} (1:22) reads “<b>And after that</b> Antiochus "
     "<b>had smitten Egypt, he returned again</b>,” with Antiochus in regular type, for the Hebrew does "
     "not name him."),
    ("p",
     "Words in [brackets] translate words of the Hebrew that the English lacks. Where the two name a "
     "different place or number, the Hebrew’s reading is given in brackets and the English’s follows in "
     "parentheses: “<b>for they pursued them unto</b> [Chetzron] (Gazera)” (4:13). Other words in regular "
     "type are explanation: <i>i.e.</i> identifies a person or place, and <i>lit.</i> gives the literal "
     "sense of the Hebrew."),
    ("p",
     "Each section opens with an introduction in brackets, and the first introduces the chapter. The notes "
     "stand at the foot of the page in two columns, numbered from 1 in each chapter. A diagram is printed "
     "with its note, or on a following page when its own is full."),
    ("p",
     "On screen, the references set in blue are links. A reference to a verse or chapter of this book leads "
     "to it, and a reference to another work opens that passage on Sefaria. The note numbers in the "
     "elucidation, also in blue, lead to their notes, and the entries of the contents and the bookmarks to "
     "their places."),

    ("h", "Names, Terms and Numbers"),
    ("p",
     "The English keeps the Greek forms of names: Judas, Jonathan, Joppa, Gazera. The introductions and "
     "notes use the Hebrew forms, in the Ashkenazi pronunciation customary in English works of Torah "
     "literature: Yehudah, Yonasan, Yafo, Gezer; and so Beis HaMikdash, Kohen Gadol, Shabbos. God’s "
     "four-letter Name is written %H%. Books of Scripture are cited by their Hebrew names. The "
     "<a href=\"#glossary\">Glossary</a> at "
     "the end of the book gives the English names of the books, the Hebrew terms used in the notes, and "
     "the names of persons and places in both forms."),
    ("p",
     # data/: chapter 1 has 62 verses; 4:57 is the annual decree, 4:59 in the King James Version.
     "Verse numbers follow Sefaria, whose numbering differs from that of most English Bibles throughout the "
     "book: chapter 1 has 62 verses here and 64 in most Bibles, and the decree to keep Chanukah every year, "
     "4:59 in most Bibles, is 4:57 here. References to other chapters of this book use the same numbers. "
     "<i>II Maccabees</i> is cited by the standard numbers, and Josephus by book, chapter and section in "
     "Whiston’s translation."),
    ("p",
     # Chapter 1, note "era": the Seleucid era began in 312/311 BCE.
     "The book dates events by the years of the kingdom of the Greeks, the Seleucid era, which began in "
     "312/311 BCE, and the notes convert its years to years before the common era. Since the era was "
     "counted from the autumn of 312 in some places and from the spring of 311 in others, a converted date "
     "may be a year off."),

    ("h", "The Notes"),
    ("p",
     "The notes draw on the Greek text and on Avraham Kahana’s Hebrew translation; on <i>II Maccabees,</i> "
     "which tells many of the same events in its own way; on Josephus, who retells this book with details "
     "of his own; and on Scripture, Mishnah, Talmud, Midrash, Megillas Taanis and the Rambam, which preserve "
     "how the Sages remembered these years. They say what kind of source each is. Where the Sages remember "
     "an event differently from the historians, the notes say so: the Talmud sets the martyrdom of the "
     "mother and her seven sons in the days of Rome, and Rashi reads <i>Daniel</i> 11:21 and the verses "
     "after it as Rome, not Antiochus. Megillas Antiochus and the scholion to Megillas Taanis are late, and "
     "are cited for how the story came to be told, not as history."),
    ("p",
     "Every Hebrew and Aramaic quotation in the notes was checked against the texts listed under Sources. "
     "Josephus is quoted in Whiston’s translation; other "
     "translations of quotations were made for this edition."),

    ("h", "Limitations"),
    ("p",
     "This is an elucidation of two translations, not of the original. Its notes do not survey modern "
     "scholarship, and they leave unsettled much that a critical commentary would discuss: the date and "
     "author of the book, the text of the Greek, and the many places whose location is uncertain. Readers "
     "who need these should turn to the Greek and to the scholarly commentaries."),
    ("p",
     "The texts are printed as Sefaria publishes them. The Hebrew has no vowels, and the notes quote Hebrew "
     "without vowels. Sefaria divides some verses in the middle of a sentence, and its Hebrew and English "
     "do not always divide at the same place, so that the elucidation, which aligns them by sense, sometimes "
     "draws a phrase of English from the neighboring verse. The English is four centuries old; its words "
     "are kept exactly, even where their meaning has changed."),
    ("p",
     "The elucidation, introductions, notes and diagrams were written for this edition, and their errors "
     "are its own. The texts it reproduces and the works its notes cite are listed, with their editions and "
     "licenses, under <a href=\"#sources\">Sources</a> at the end of the book."),
]
