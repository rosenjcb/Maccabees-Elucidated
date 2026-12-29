"""Chapter 16: Yochanan and Yehudah defeat Cendebeus; Ptolemy son of Abubus murders Shimon and two of his sons
at Dok; Yochanan, forewarned at Gezer, survives; the close of the book."""
from chapters import he

SECTIONS = [(1, 4), (5, 11), (12, 18), (19, 24), (25, 25)]

INTROS = [
    "[Yochanan comes up from Gezer and tells his father what Cendebeus has done. Shimon, now old, gives the war "
    "over to his two eldest sons, Yehudah and Yochanan. With twenty thousand men they spend the night at "
    "Modiin; in the morning Yochanan crosses the stream first, and the people follow him. Cendebeus is routed, "
    "Yehudah is wounded, and Yochanan pursues the enemy to Kedron and burns the towers by Ashdod. Then Ptolemy "
    "son of Abubus, governor of the plain of Yericho and Shimon’s son-in-law, sets his heart on ruling the land. "
    "In Shevat of the year 177 Shimon comes to Yericho with his sons Mattisyahu and Yehudah; Ptolemy receives "
    "them in his little fortress of Dok, makes them a great feast, and when they have drunk, murders them. He "
    "writes to the king for an army, and sends men to seize Jerusalem and the Temple Mount and to kill Yochanan "
    "at Gezer. But Yochanan is warned, and seizes the assassins and puts them to death. The rest of his acts, "
    "the book ends, are written in the chronicles of his High Priesthood.]",
    "[The battle with Cendebeus.]",
    "[Ptolemy son of Abubus murders Shimon at Dok.]",
    "[Yochanan is warned at Gezer.]",
    "[The close of the book.]",
]

A = {
    1: [("ויעל יוחנן מגזר", "«Then came up John from Gazera,»{fn:gezer}"),
        ("ויספר לשמעון אביו את כל אשר עשה קינדיביוש בארץ.",
         "«and told Simon his father what Cendebeus had done» [in the land].")],
    2: [("ויקרא שמעון אל יהודה ואל יוחנן בניו הגדולים",
         "«Wherefore Simon called his two eldest sons, Judas and John,»{fn:sons}"),
        ("ויאמר אליהם.", "«and said unto them,»")],
    3: [("מנעורינו ועד עתה", "«have ever from my youth unto this day»"),
        ("נלחמנו בשונאי ישראל", "«fought against the enemies of Israel;»"),
        ("גם אני ואחי וכל בית אבי", "«I, and my brethren, and my father’s house,»"),
        ("וה׳ הצליח דרכנו", "«and things have prospered so well in our hands,» [lit., and %H% prospered our way,]"),
        ("להציל את ישראל מידם.", "«that we have delivered Israel ‹oftentimes.›»")],
    4: [("ועתה הנה זקנתי ושבתי", "«But now I am old,»{fn:zakanti}"),
        ("ואתם צעירים ממני לימים,", "«and ye,» [are younger than I;] ‹by God’s mercy, are of a sufficient "
                                    "age:›"),
        ("לכן התחזקו והיו לאנשים תחתינו,",
         "«be ye instead of me and my brother,» [lit., be strong and be men in our place,]"),
        ("וצאו ללחום את מלחמותינו,", "«and go and fight for our nation,»"),
        ("ואלוהי השמים יהיה עמכם להושיעכם.", "«and the help from heaven be with you.»")],
    5: [("ויקומו ויבחרו עשרים אלף איש רגלי ופרשים",
         "«So he chose ‹out of the country› twenty thousand men of war with horsemen,»"),
        ("ויצאו לקראת קנדיביוש למלחמה", "«who went out against Cendebeus,»"),
        ("וילינו הלילה במודעית.", "«and rested that night at Modin.»{fn:modiin}")],
    6: [("ויהי בבוקר באתם המערכה", "«And when as they rose in the morning, ‹and went into the plain,›»"),
        ("ויישאו את עיניהם ויראו", "[they lifted up their eyes and saw,]"),
        ("והנה חיל גדול רגלי ופרשים לקראתם,",
         "«behold, a mighty great host both of footmen and horsemen came against them:»"),
        ("ונחל היה מבדיל בין שתי המחנות.", "«howbeit there was a water brook betwixt them.»")],
    7: [("ויהי כי הקריב יוחנן את מחנהו ללכת לקראתו,", "«So he and his people pitched over against them:»"),
        ("וירא והנה העם ירא לרדת אל תוך הנחל,",
         "«and when he saw that the people were afraid to go over the water brook,»"),
        ("וירד הוא ראשונה", "«he went first over himself,»{fn:rishonah}"),
        ("ויעבור כל העם אחריו.", "«and then the men ‹seeing him› passed through after him.»")],
    8: [("ויהי בערכו את העם", "«That done, he divided his men,»"),
        ("ויצג את הפרשים בין צבא הרגלים בתוך,", "«and set the horsemen in the midst of the footmen:»"),
        ("כי פרשי האויב היו רבים מהם.", "«for the enemies’ horsemen were very many.»")],
    9: [("ויצווה יוחנן ויתקעו בחצוצרות,", "«Then sounded they with the ‹holy› trumpets:»{fn:chatzotzros}"),
        ("וינגף קנדיביוש וינס הוא וכל אנשיו,", "«whereupon Cendebeus and his host were put to flight,»"),
        ("ויפלו מהם חללים רבים,", "«so that many of them were slain,»"),
        ("והנשארים נסו אל תוך המבצר.", "«and the remnant gat them to the strong hold.»")],
    10: [("וימחץ גם יהודה אחי יוחנן במלחמה ההיא,", "«At that time was Judas John’s brother wounded;»"),
         ("ויוחנן רדף אחריהם עד קדרון", "«but John still followed after them, until he came to Cedron,»"),
         ("אל המבצר אשר בנו.", "«which ‹Cendebeus› had built.»{fn:kidron}")],
    11: [("וינוסו גם אל המגדלים אשר על דרך אשדוד,", "«So they fled even unto the towers in the fields of Azotus;»"),
         ("וישרוף אותם יוחנן", "«wherefore he burned it with fire:»"),
         ("וימותו כאלפים נפש,", "«so that there were slain of them about two thousand men.»"),
         ("ויוחנן שב בשלום אל ארץ יהודה.", "«Afterward he returned into the land of Judea in peace.»")],
    12: [("ותלמי בן אבובי היה פקיד בערבות יריחו,",
          "«Moreover in the plain of Jericho was Ptolemeus the son of Abubus made captain,»"),
         ("ויהי לו זהב וכסף לרוב,", "«and he had abundance of silver and gold:»"),
         ("והוא היה חתן לכוהן הגדול.", "«For he was the high priest’s son in law.»{fn:chasan}")],
    13: [("ויהי כי רם לבבו", "«Wherefore his heart being lifted up,»{fn:ram}"),
         ("למשול בארץ,", "«he thought to get the country to himself,»"),
         ("ויתנכל לשלוח יד בשמעון ובבניו להמיתם.",
          "«and thereupon consulted deceitfully against Simon and his sons to destroy them.»{fn:yisnakel}")],
    14: [("ויהי בשנת שבע ושבעים ומאה,", "«in the hundred threescore and seventeenth year,»"),
         ("בחודש העשתי עשר הוא חדש שבט,", "«in the eleventh month, called Sabat:»{fn:shevat}"),
         ("ויעבור שמעון בכל ארץ יהודה", "«Now Simon was visiting the cities that were in the country,»"),
         ("לשום את עיניו על הארץ.", "«and taking care for the good ordering of them;»")],
    15: [("ויבא גם יריחו", "«at which time he came down himself to Jericho»"),
         ("ושני בניו מתתיהו ויהודה עמו.", "«with his sons, Mattathias and Judas»,")],
    16: [("ויעש בן אבובי בערמה", "«Where the son of Abubus receiving them deceitfully»{fn:ormah}"),
         ("ויאספם במבצר קטן אשר בנה לו ושמו דואך,", "«into a little hold, called Docus, which he had built,»{fn:dok}"),
         ("ויכן להם משתה גדול,", "«made them a great banquet:»"),
         ("וייחבא שם אנשים לארוב להם.", "«howbeit he had hid men there.»")],
    17: [("ויהי כטוב לב שמעון ובניו ביין", "«So when Simon and his sons had drunk largely,»{fn:tov}"),
         ("ויקום תלמי ואנשיו וייקחו את חרבם", "«Ptolemee and his men rose up, and took their weapons,»"),
         ("ויבואו אל חדר המשתה,", "«and came ‹upon Simon› into the banqueting place,»"),
         ("ויהרגו אותו ואת שני בניו ומקצת עבדיו.",
          "«and slew him, and his two sons, and certain of his servants.»{fn:end}")],
    18: [("זאת התועבה אשר עשה תלמי בישראל", "«In which doing he committed a great treachery,»"),
         ("בגומלו רעה תחת טובה.", "«and recompensed evil for good.»{fn:raah}")],
    19: [("ויכתוב את הדבר אל המלך,", "«Then ‹Ptolemee› wrote these things, and sent to the king,»"),
         ("וישאל ממנו חיל", "«that he should send him an host to aid him,»"),
         ("לרשת את ארץ יהודה וכל עריה.", "«and he would deliver him the country and cities.»")],
    20: [("ועדת מרעים שלח לגזר", "«He sent others also to Gazera» [lit., a band of evildoers]{fn:edah}"),
         ("להכות את יוחנן נפש,", "«to kill John:»"),
         ("וישלח לכל שרי החיל לבוא ולהתקשר אתו,", "«and unto the tribunes he sent letters to come unto him,»"),
         ("ויאמר לתת להם כסף וזהב ומתנות.", "«that he might give them silver, and gold, and rewards.»")],
    21: [("ואחרים שלח ירושלימה לתפוש את העיר ואת הר הבית.",
          "«And others he sent to take Jerusalem, and the mountain of the temple.»{fn:jerusalem}")],
    22: [("ויבא הפליט ויגד ליוחנן בגזר לאמור.", "«Now one had run afore to Gazera and told John»{fn:palit}")],
    23: [("הנה אביך ואחיך הומתו בצדיה,", "«that his father and brethren were slain,» [by treachery,]"),
         ("ואורבים שולחו לקחת גם את נפשך.",
          "«and, quoth he, ‹Ptolemee› hath sent to slay thee also.»{fn:nafshecha}")],
    24: [("וישמע יוחנן ותאחזהו פלצות,", "«Hereof when he heard, he was sore astonished:»"),
         ("ויצווה לתפוש את האנשים אשר שולחו להמיתו,", "«so he laid hands on them that were come to destroy him,»"),
         ("ויבוקש הדבר וימצא,", "[The matter was looked into and found true;]{fn:yevukash} ‹for he knew that "
                                "they sought to make him away.›"),
         ("ויצווה להמיתם.", "«and slew them»."),],
    25: [("ויתר מעשי יוחנן", "«As concerning the rest of the acts of John,»{fn:hyrcanus}"),
         ("ואת המלחמות ואת כל הגדולות אשר עשה,", "«and his wars, and worthy deeds which he did,»{fn:wars}"),
         ("ואת החומות אשר בנה,", "«and the building of the walls which he made, ‹and his doings,›»"),
         ("הלא הם כתובים על ספר דברי הימים לכוהנים הגדולים,",
          "«Behold, these are written in the chronicles of his priesthood,»{fn:yeser}"),
         ("למן היום אשר הוקם לכהן תחת אביו עד יום מותו.",
          "«from the time he was made high priest after his father.» [until the day of his death.]{fn:yochanan}")],
}

HOUSE = r"""\fnfig{THE HOUSE OF SHIMON}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round]
\draw[line width=.6pt,fill=black!15] (75,0) rectangle (175,22);
\node[anchor=base] at (125,9) {SHIMON}; \node[anchor=base] at (125,18) {Kohen Gadol; slain at Dok};
\draw[line width=.6pt] (125,22) -- (125,31); \draw[line width=.6pt] (29,31) -- (218,31);
\draw[line width=.6pt] (29,31) -- (29,40); \draw[line width=.6pt] (88,31) -- (88,40);
\draw[line width=.6pt] (151,31) -- (151,40); \draw[line width=.6pt] (218,31) -- (218,40);
\draw[line width=.6pt,fill=black!15] (0,40) rectangle (58,72);
\node[anchor=base] at (29,49) {YEHUDAH}; \node[anchor=base] at (29,58) {wounded, then};
\node[anchor=base] at (29,67) {slain at Dok};
\draw[line width=.6pt] (60,40) rectangle (116,72);
\node[anchor=base] at (88,49) {YOCHANAN}; \node[anchor=base] at (88,58) {escapes;};
\node[anchor=base] at (88,67) {succeeds him};
\draw[line width=.6pt,fill=black!15] (118,40) rectangle (184,72);
\node[anchor=base] at (151,49) {MATTISYAHU}; \node[anchor=base] at (151,58) {slain at Dok};
\node[anchor=base] at (151,67) {(v.~17)};
\draw[line width=.6pt] (186,40) rectangle (250,72);
\node[anchor=base] at (218,49) {A DAUGHTER}; \node[anchor=base] at (218,58) {Ptolemy’s wife};
\node[anchor=base] at (218,67) {(v.~12)};
\end{tikzpicture}}{Shimon’s children named or implied in this chapter: Yehudah and Yochanan, his eldest (v.~2),
Mattisyahu (v.~15), and the daughter whose husband murdered him (v.~12). Shaded: slain at Dok (v.~17).}"""

FIGS = {"yochanan": HOUSE}

FN = {
    "gezer": "Where Shimon had set him over the army (13:56).",
    "sons": "Josephus calls Yochanan “the third son, whose name was Hyrcanus” (<i>Antiquities</i> 13.7.4), and "
            "says that Shimon himself, though old, “went like a young man to act as general of his army” "
            "against Cendebeus (13.7.3).",
    "zakanti": "Shimon speaks as Shmuel did when he gave the people over to a king: "
               f"{he('ואני זקנתי ושבתי')} … {he('ואני התהלכתי לפניכם מנערי עד היום הזה')} (<i>I Shmuel</i> "
               "12:2).",
    "modiin": "The family’s town (2:1; 13:25–29).",
    "rishonah": "As Yehudah had crossed the brook first against Timotheus (5:43).",
    "chatzotzros": "Rahlfs’s Greek has only “the trumpets.” The Torah commands: "
                   f"{he('וכי תבאו מלחמה בארצכם')} … {he('והרעתם בחצצרות')} (<i>Bamidbar</i> 10:9).",
    "kidron": "Built by Cendebeus (15:41, 43).",
    "chasan": "Josephus: “the treachery of his son-in-law Ptolemy” (<i>Antiquities</i> 13.7.4).",
    "ram": f"The Torah warns the king {he('לבלתי רום לבבו מאחיו')} (<i>Devarim</i> 17:20).",
    "yisnakel": f"As Yosef’s brothers {he('ויתנכלו אתו להמיתו')} (<i>Bereishis</i> 37:18).",
    "shevat": f"Zechariah dates a prophecy {he('לעשתי עשר חדש הוא חדש שבט')} (<i>Zechariah</i> 1:7). The winter "
              "of 135/134 BCE. Josephus: Shimon “was the ruler of the Jews in all eight years” "
              "(<i>Antiquities</i> 13.7.4).",
    "ormah": f"The Torah’s word for murder by guile: {he('וכי יזד איש על רעהו להרגו בערמה')} (<i>Shemos</i> "
             "21:14).",
    "dok": "Josephus calls it Dagon, “one of the fortresses that was above Jericho” (<i>Antiquities</i> 13.8.1).",
    "tov": f"As Avshalom had his brother Amnon killed at a feast: {he('ראו נא כטוב לב אמנון ביין')} "
           "(<i>II Shmuel</i> 13:28).",
    "end": "So died the last of the sons of Mattisyahu. Josephus: Ptolemy “caught also his wife, and two of his "
           "sons” (<i>Antiquities</i> 13.7.4); he tormented them on the wall during "
           "Yochanan’s siege, and killed them when the Sabbatical year halted it (13.8.1).",
    "raah": f"The words Yosef gave his steward: {he('למה שלמתם רעה תחת טובה')} (<i>Bereishis</i> 44:4).",
    "edah": f"{he('עדת מרעים הקיפוני')} (<i>Tehillim</i> 22:17).",
    "jerusalem": "Josephus: Yochanan “made haste into the city,” and “when Ptolemy was endeavoring to enter the "
                 "city by another gate, they drove him away” (<i>Antiquities</i> 13.7.4).",
    "palit": f"As the fugitive came to Avraham: {he('ויבא הפליט ויגד לאברם')} (<i>Bereishis</i> 14:13).",
    "nafshecha": f"David’s words to Shaul: {he('ואתה צדה את נפשי לקחתה')} (<i>I Shmuel</i> 24:12).",
    "yevukash": f"As the plot against Achashverosh was found out: {he('ויבקש הדבר וימצא')} (<i>Esther</i> 2:23).",
    "yeser": "The book closes with the words with which the Book of Melachim closes a reign: "
             f"{he('ויתר כל דברי אסא וכל גבורתו וכל אשר עשה והערים אשר בנה הלא המה כתובים על ספר דברי הימים')} "
             "(<i>I Melachim</i> 15:23).",
    "hyrcanus": "Yochanan, called Hyrcanus, ruled thirty-one years; Josephus counts him worthy of “the government "
                "of his nation, the dignity of the high priesthood, and prophecy” (<i>Antiquities</i> 13.10.7). The "
                "Mishnah records his ordinances (<i>Sotah</i> 9:10).",
    "wars": "The Talmud tells that he heard a voice from the Holy of Holies: "
            f"{he('נצחו טליא דאזלו לאגחא קרבא לאנטוכיא')}, “The young men who went to wage war at Antioch have "
            "won” (<i>Sotah</i> 33a); Josephus tells the same (<i>Antiquities</i> 13.10.3).",
    "yochanan": f"Yet the Talmud teaches, {he('אל תאמין בעצמך עד יום מותך')}, “Do not trust in yourself until the "
                "day of your death,” for Yochanan the Kohen Gadol served in the High Priesthood eighty years and "
                "in the end became a Sadducee (<i>Berachos</i> 29a).",
}
