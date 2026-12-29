"""Chapter 8: Yehudah hears of Rome, and the league with the Senate."""
from chapters import he

SECTIONS = [(1, 9), (10, 19), (20, 25), (26, 34), (35, 37)]

INTROS = [
    "[Yehudah hears of the Romans: their wars in the west and the east, their loyalty to their friends, and "
    "their Senate. He sends Eupolemus and Jason to Rome to make a league, so that the yoke of the Greeks may be "
    "lifted from Israel. The Senate agrees, writes the terms on tablets of bronze, and warns Demetrius.]",
    "[What else Yehudah heard: how Rome dealt with its enemies and its friends, and how it was governed.]",
    "[The embassy to Rome.]",
    "[The terms of the league, as the Senate wrote them.]",
    "[The Senate’s warning to Demetrius.]",
]

A = {
    1: [("וישמע יהודה את שמע אנשי רומא", "«Now Judas had heard of the fame of the Romans,»{fn:shema}"),
        ("כי אבירי לב המה,", "«that they were mighty and valiant men,»{fn:abirei}"),
        ("ונותנים יד לחפצי אהבתם,", "«and such as would lovingly accept all that joined themselves unto them,»"),
        ("וכורתים ברית למבקשי שלומם", "«and make a league of amity with all that came unto them;»"),
        ("וכי עצמו במאוד מאוד.", "«And that they were men of great valour.»")],
    2: [("וגם שמע את המלחמות ואת הגדולות", "«It was told him also of their wars and noble acts»"),
        ("אשר עשו בארץ גלתי,", "«which they had done among the Galatians,»"),
        ("כי הכניעו את העם למשמעתם", "«and how they had conquered them,»"),
        ("ויתנו אותם למס עובד.", "«and brought them under tribute;»")],
    3: [("ואת המעשים אשר עשו באשפניא,", "«And what they had done in the country of Spain,»{fn:spain}"),
        ("ויכבשו את הרי הנחושת", "«for the winning of the mines»"),
        ("אשר ימצא שם זהב וכסף.", "«of the silver and gold which is there;»")],
    4: [("ואת הארצות הרחוקות מהם אשר כבשו",
         "«And that» «they had conquered all the place, though it were very far from them;»"),
        ("וירדו בהן בדעת ובחוכמה.", "[and ruled them] «by their policy and patience»")],
    5: [("וכל המלכים אשר יצאו מקצווי ארץ למלחמה לקראתם",
         "«and the kings also that came against them from the uttermost part of the earth,»"),
        ("הוכו במגפה ויכניעום", "«till they had discomfited them, and given them a great overthrow,»"),
        ("ויתנום למס.", "«so that the rest did give them tribute ‹every year:›»")],
    6: [("כאשר עשו לשני מלכי הכתים, לפוליפוס ולבנו פרזיוס,",
         "«Beside this, how they ‹had discomfited in battle› Philip, and» [his son] «Perseus, king of the "
         "Citims,»{fn:kittim}"),
        ("אשר קמו עליהם,", "«‹with others› that lifted up themselves against them,»"),
        ("ויכו אותם עד הישמדם.", "«and had overcome them:»")],
    7: [("ואת אשר עשו לאנטיוכוס הגדול מלך אסיא,", "«How also Antiochus the great king of Asia,»{fn:magnesia}"),
        ("אשר יצא בחרב לקראתם", "«that came against them in battle,»"),
        ("ואתו מאה ועשרים שנהבים", "«having an hundred and twenty elephants,»"),
        ("וסוס ורכב וחיל רב עד אין מספר", "«with horsemen, and chariots, and a very great army,»"),
        ("ויינגף לפניהם.", "«was discomfited by them;»")],
    8: [("ויתפשו אותו חי", "«And how they took him alive,»{fn:alive}"),
        ("וישימו אותו ואת זרעו אחריו למס עובד,",
         "«and covenanted that he and such as reigned after him should pay a great tribute,»"),
        ("ויצוו לשלוח להם בני תערובות.", "«and give hostages,»{fn:hostages} ‹and that which was agreed upon,›")],
    9: [("וייקחו את מיטב ארצותיו מידו,", "«and of the goodliest countries, which they took of him,»"),
        ("את ארץ הודו ומדי ולוד", "«And the country of India, and Media and Lydia»"),
        ("ויתנו אותם למלך אאומינס.", "«and gave to king Eumenes:»{fn:eumenes}")],
    10: [("וכאשר התייעצו יושבי יון", "«Moreover how the Grecians had determined»"),
         ("לנפול עליהם ולהכריתם", "«to come and destroy them;»"),
         ("ויוודע הדבר להם.", "«And that they, having knowledge thereof»")],
    11: [("וישלחו אחד משלישיהם", "«sent against them a certain captain,»"),
         ("ויך אותם במערכה, ויפלו חללים רבים,", "«and fighting with them slew many of them,»"),
         ("וישבו מהם שבי", "«and carried away captives»"),
         ("וינהגו את נשיהם ואת טפם ואת רכושם.", "«their wives and their children, and spoiled them,»")],
    12: [("ויירשו את ארצם", "«and took possession of their lands,»"),
         ("ויהרסו את מבצריהם", "«and pulled down their strong holds,»"),
         ("ויתנום לעבדים עד היום הזה.", "«and brought them to be their servants unto this day:»")],
    13: [("וכן השמידו את כל הממלכות", "«‹It was told him besides,› how they destroyed» «all other kingdoms»"),
         ("וכל איי הים המתקוממים בם", "«and isles that at any time resisted them;»"),
         ("הכניעו תחת ידם.", "«and brought under their dominion»")],
    14: [("הקרובים והרחוקים שמעו לקולם,", "«and that they had conquered kingdoms both far and nigh,»"),
         ("כי נפל פחדם על כל העמים.", "«insomuch as all that heard of their name were afraid of them:»{fn:pachdam}")],
    15: [("אולם היטב היטיבו לכל אוהביהם ולאנשי בריתם.",
          "«But with their friends and such as relied upon them they kept amity:»")],
    16: [("את אשר יושיעו נושע והוקם על ממלכתו", "«Also that, whom they would help to a kingdom, those reign;»"),
         ("ואת אשר לא יחפצו בו יורידו מכיסאו", "«and whom again they would, they displace:»"),
         ("כי עתקו גם גברו מאוד.", "«finally, that they were greatly exalted:»{fn:atku}")],
    17: [("ובכל זאת אין בהם לא מעוטר עטרה", "«Yet for all this none of them wore a crown»"),
         ("ולא לבוש ארגמן", "«or was clothed in purple,»{fn:argaman}"),
         ("להראות את גדלו.", "«to be magnified thereby:»")],
    18: [("כי אם בית משפט להם,", "«Moreover how they had made for themselves a senate house,»"),
         ("וזקני הארץ שלוש מאות ועשרים", "«wherein three hundred and twenty men» [, the elders of the land,]{fn:senate}"),
         ("ישפטו בו יום יום את העם.",
          "«sat in council daily, consulting alway for the people, ‹to the end they might be well ordered:›»")],
    19: [("ומדי שנה בשנה יבחרו להם איש אחד לנגיד עליהם",
          "«And that they committed their government to one man every year,»{fn:consul}"),
         ("ועל כל ארצותם", "«who ruled over all their country,»"),
         ("ולו ישמעון", "«and that all were obedient to that one,»"),
         ("וגאה וקנאה אין בינותם.", "«and that there was neither envy nor emulation among them.»")],
    20: [("ויבחר יהודה", "«‹In consideration of these things,› Judas chose»"),
         ("את אאופולימוס בן יוחנן בן הקוץ", "«Eupolemus the son of John, the son of Accos,»{fn:hakkoz}"),
         ("ואת ישוע בן אלעזר", "«and Jason the son of Eleazar,»{fn:jason}"),
         ("וישלחם לרומא", "«and sent them to Rome,»"),
         ("להקים ברית אהבה ושלום אתם.", "«to make a league of amity and confederacy with them,»{fn:ramban}")],
    21: [("למען הסיר את העול מעל שכמם,", "«And to intreat them that they would take the yoke from them;»{fn:ol}"),
         ("ובני ישראל לא ידוכאו עוד תחת רגלי היונים.",
          "[that Israel be trodden no more under the feet of the Greeks;] ‹for they saw that the kingdom of "
          "the Grecians did oppress Israel with servitude.›")],
    22: [("ויישאו את רגלם וילכו מהלך רב עד בואם לרומא,",
          "«They went therefore to Rome, which was a very great journey,»"),
         ("ויבואו לפני זקני העם", "«and came into the senate,»"),
         ("ויאמרו.", "«where they spake and said.»")],
    23: [("יהודה המכבי ואחיו ועם היהודים", "«Judas Maccabeus with his brethren, and the people of the Jews,»"),
         ("שלחונו אליכם", "«have sent us unto you,»"),
         ("להקים ברית שלום אתכם.", "«to make a confederacy and peace with you,»")],
    24: [("ועתה הואילו נא כתוב זיכרון בספר,",
          "[Now, if you please, write a remembrance in a book,] «and that we might be registered»{fn:zikaron}"),
         ("כי אחיכם ואנשי בריתכם המה.", "[as your brothers, and] «your confederates and friends.»")],
    25: [("וייטב הדבר בעיני זקני העם.", "«So that matter pleased the Romans well.»")],
    26: [("וזאת משנה הספר", "«And this is the copy of the epistle»"),
         ("אשר כתבו על לוחות נחושת", "«which the senate wrote back again in tables of brass,»{fn:brass}"),
         ("וישלחו אותו ירושלימה", "«and sent to Jerusalem,»"),
         ("להיות להם לזכר הברית.", "«that there they might have by them a memorial of peace and confederacy:»")],
    27: [("יצו ה׳ את ברכתו שלום", "[May %H% command His blessing:] «Good success be»"),
         ("לעם רומא ולעם יהודה", "«to the Romans, and to the people of the Jews,»"),
         ("גם בים וגם ביבשה,", "«by sea and by land»"),
         ("וחרב לא תעבור בארצם עד עולם.", "«for ever:» «the sword also and enemy be far from them,»{fn:blessing}")],
    28: [("אולם כי תקרה מלחמה ברומא", "«If there come first any war upon the Romans»"),
         ("או בכל ארץ ממשלתם או בארץ בעלי בריתם", "«or any of their confederates throughout all their dominion,»"),
         ("יעזרו אותם היהודים", "«The people of the Jews shall help them,»"),
         ("באמת ובתמים", "«with all their heart:»{fn:betamim}"),
         ("כפי מצב הדבר.", "«as the time shall be appointed,»")],
    29: [("ולא יכלכלו את אויבי רומא",
          "«Neither shall they give any thing unto them that make war upon them,»"),
         ("לא בציד ולא בנשק לא בכסף ולא באניות", "«or aid them with victuals, weapons, money, or ships,»"),
         ("כרצון הרומאים.", "«as it hath seemed good unto the Romans;»")],
    30: [("כל אלה ישמרו לעשות", "«but they shall keep their covenants»"),
         ("חנם בלי קחת דבר.", "«without taking any thing therefore.»")],
    31: [("וכי תקרה מלחמה בארץ היהודים", "«In the same manner also, if war come first upon the nation of the Jews,»"),
         ("יבואו חיל רומא לעזרתם באמת ובתמים", "«the Romans shall help them with all their heart,»"),
         ("כפי מצב הדבר.", "«according as the time shall be appointed them:»")],
    32: [("ונתון לא יתנו לאויבי היהודים לא אוכל",
          "«Neither shall victuals be given to them that take part against them,»"),
         ("ולא נשק לא כסף ולא אניות,", "«or weapons, or money, or ships,»"),
         ("כי זה רצון הרומאים,", "«as it hath seemed good to the Romans;»"),
         ("ואת אלה ישמרו לעשות", "«but they shall keep their covenants,»"),
         ("בלי מעל ומרמה.", "«and that without deceit.»")],
    33: [("על פי הדברים האלה", "«According to these articles»"),
         ("הוקמה הברית בין בני רומא ובין היהודים.",
          "«did the Romans make a covenant with the people of the Jews.»{fn:dimi}")],
    34: [("וכי יעלה על לב שניהם", "«Howbeit if hereafter the one party or the other shall think to meet»"),
         ("להוסיף על אלה או לגרוע מהם —", "«to add or diminish any thing,»{fn:lehosif}"),
         ("כחפצם יעשו,", "«they may do it at their pleasures,»"),
         ("וכל אשר יוסיפו או יגרעו יקום.", "«and whatsoever they shall add or take away shall be ratified.»")],
    35: [("ועל אודות דימיטריוס אשר עשק את היהודים",
          "«And as touching the evils that Demetrius doeth to the Jews,»"),
         ("כתבו לו לאמור.", "«we have written unto him, saying,»")],
    36: [("מה לך כי תסתולל ביהודים", "«Wherefore thou made thy yoke heavy upon» «the Jews?»{fn:mistolel}"),
         ("והם אחינו ואנשי בריתנו.", "[They are our brothers, and] «our friends and confederates».")],
    37: [("והיה כי ישובו אלינו לצעוק עליך", "«If therefore they complain any more against thee,»"),
         ("בוא נבוא לעזרתם", "«we will do them justice,»"),
         ("ונלחמה בך בים וביבשה.", "«and fight with thee by sea and by land.»{fn:toolate}")],
}

WARS = r"""\fnfig{ROME’S WARS IN VERSES 3--9}{%
\setlength\tabcolsep{2pt}\renewcommand\arraystretch{1.15}%
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.30in}>{\raggedright\arraybackslash}p{0.86in}>{\raggedright\arraybackslash}p{0.94in}@{}}
\textbf{Verse}&\textbf{Against}&\textbf{Outcome}\\\hline
3&Carthage, in Spain&Spain won in the Second Punic War, 218--201 BCE\\\hline
6&Philip V of Macedon&beaten at Cynoscephalae, 197 BCE\\\hline
6&Perseus, his son&beaten at Pydna, 168 BCE; the kingdom ended\\\hline
7--8&Antiochus III the Great&beaten at Magnesia, 190 BCE; Peace of Apamea, 188 BCE\\\hline
9&Eumenes II of Pergamon, Rome’s ally&given the Seleucid lands in Asia Minor
\end{tabular}}{The dates are the historians’; the book gives none.}"""

FN = {
    "shema": "Josephus: Yehudah, “hearing of the power of the Romans, and that they had conquered in war Galatia, "
             "and Iberia, and Carthage, and Libya; and that, besides these, they had subdued Greece, and their "
             "kings, Perseus, and Philip, and Antiochus the Great also,” resolved on a league with them "
             "(<i>Antiquities</i> 12.10.6). Josephus sets this after the death of Alcimus, when “the people "
             "bestowed the high priesthood on Judas” (<i>ibid.</i>); in this book Alcimus outlives Yehudah "
             "(9:18, 55–57).",
    "abirei": f"{he('אבירי לב')}, “stout of heart,” as in {he('אשתוללו אבירי לב')} (<i>Tehillim</i> 76:6).",
    "spain": f"Fränkel’s {he('אשפניא')} is Spain, which Targum Yonasan names for Ovadiah’s {he('ספרד')}: "
             f"{he('וגלות ירושלם דבאספמיא')} (<i>Ovadiah</i> 1:20). His {he('הרי הנחושת')} recall the Land "
             f"{he('ומהרריה תחצב נחשת')}, “out of whose hills you may dig copper” (<i>Devarim</i> 8:9). "
             "See the table.",
    "kittim": f"Philip V of Macedon and his son Perseus, Fränkel’s {he('שני מלכי הכתים')}; on the name, "
              "see 1:1. Onkelos renders the Kittim of Bilam’s prophecy as the Romans, "
              f"{he('וסיען יצטרחן מרומאי')} (<i>Bamidbar</i> 24:24).",
    "magnesia": "Antiochus III, father of Antiochus Epiphanes and of Seleucus IV, whose son Demetrius now "
                "reigned (7:1).",
    "alive": "He was not taken alive: beaten at Magnesia, he sued for peace. The indemnity still weighed on his "
             "sons; <i>II Maccabees</i> tells that Nicanor meant to raise the king’s tribute to the Romans, two "
             "thousand talents, by selling Jewish captives (8:10).",
    "hostages": f"{he('בני תערובות')}, as Yehoash king of Israel took {he('בני התערבות')} from Judah "
                "(<i>II Melachim</i> 14:14). Among the hostages was the king’s son Antiochus, later Epiphanes "
                "(1:12).",
    "eumenes": "Eumenes II, king of Pergamon, received most of what Antiochus gave up in Asia Minor, Lydia "
               "among it. India and Media were never Rome’s to give.",
    "pachdam": f"Fränkel’s words are said of the Jews in Mordechai’s day: {he('כי נפל פחדם על כל העמים')} "
               "(<i>Esther</i> 9:2).",
    "atku": f"{he('עתקו גם גברו')} is Iyov’s complaint about the wicked who prosper: "
            f"{he('מדוע רשעים יחיו עתקו גם גברו חיל')}, “why do the wicked live, become old, yea, wax mighty in "
            "power?” (<i>Iyov</i> 21:7).",
    "argaman": f"Purple was the dress of kings: {he('ובגדי הארגמן שעל מלכי מדין')} (<i>Shoftim</i> 8:26). "
               "Rome had had no king for more than three hundred years; it was a republic, governed by its "
               "Senate and its magistrates.",
    "senate": f"Fränkel’s {he('בית משפט')}, “house of judgment,” is the Senate, and {he('זקני הארץ')} are its "
              "members. It numbered about three hundred.",
    "consul": "Rome elected two consuls each year, not one.",
    "hakkoz": f"Hakkoz was a family of Kohanim, the seventh of the twenty-four priestly watches: "
              f"{he('להקוץ השבעי')} (<i>I Divrei HaYamim</i> 24:10). <i>II Maccabees</i>: Yochanan, the "
              "envoy’s father, had won the Jews privileges from the kings (4:11).",
    "jason": f"Fränkel gives Jason the Hebrew name {he('ישוע')}: Josephus says that the Hellenizing Kohen Gadol "
             "Jesus, that is, Yeshua, “changed his name to Jason” (<i>Antiquities</i> 12.5.1).",
    "ramban": "Ramban saw in this league the beginning of the end. Yaakov, who sent messengers to Esav "
              "unbidden, foreshadowed it: "
              f"{he('אנחנו התחלנו נפילתנו ביד אדום, כי מלכי בית שני באו בברית עם הרומיים')}, “our fall into "
              "the hand of Edom began when the kings of the Second Temple entered into a covenant with the "
              "Romans” (on <i>Bereishis</i> 32:4).",
    "ol": f"So Yeshayahu promised of Ashur: {he('יסור סבלו מעל שכמך ועלו מעל צוארך')}, “his burden shall "
          "depart from off your shoulder, and his yoke from off your neck” (<i>Yeshayahu</i> 10:27).",
    "zikaron": f"{he('כתב זאת זכרון בספר')}, “write this for a memorial in a book,” was said of Amalek "
               "(<i>Shemos</i> 17:14).",
    "brass": "Josephus: the decree “was also laid up in the capitol, and engraven in brass.” He gives a shorter "
             "text of it, dated “when Judas was high priest of the nation, and Simon his brother was general of "
             "the army,” and adds, “this was the first league that the Romans made with the Jews” "
             "(<i>Antiquities</i> 12.10.6).",
    "blessing": "The Greek opens simply, “May it be well with the Romans.” Fränkel gives the Senate the "
                f"Torah’s blessing, {he('וחרב לא תעבר בארצכם')}, “neither shall the sword go through your "
                "land” (<i>Vayikra</i> 26:6).",
    "betamim": f"{he('באמת ובתמים')}, “in truth and in sincerity,” the words of Yotam’s parable "
               "(<i>Shoftim</i> 9:16, 19).",
    "dimi": "The Sages remembered the alliance. Rav Dimi reported that the Romans fought thirty-two battles with "
            f"the Greeks, {he('ולא יכלו להו עד דשתפינהו לישראל בהדייהו')}, “and could not overcome them until "
            "they made Israel their partner”; and "
            f"{he('עשרין ושית שנין קמו להו בהימנותייהו בהדי ישראל מכאן ואילך אישתעבדו בהו')}, “for twenty-six "
            "years they kept faith with Israel; from then on they enslaved them” (<i>Avodah Zarah</i> 8b).",
    "lehosif": "The Torah forbids it to Israel: "
               f"{he('לא תספו על הדבר אשר אנכי מצוה אתכם ולא תגרעו ממנו')} (<i>Devarim</i> 4:2).",
    "mistolel": f"{he('תסתולל')}: Moshe’s word to Pharaoh, {he('עודך מסתולל בעמי לבלתי שלחם')}, “you still "
                "exalt yourself against My people, not to let them go” (<i>Shemos</i> 9:17).",
    "toolate": "Demetrius did not wait. When he heard of Nicanor’s death he sent Bacchides again "
               "(<i>Antiquities</i> 12.11.1), and in the first month of the year 152 Yehudah fell "
               "(9:1–3, 18).",
}

FIGS = {"magnesia": WARS}
