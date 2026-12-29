"""Chapter 7: Demetrius, Alcimus and Bacchides; Nicanor, and the thirteenth of Adar."""
from chapters import he

SECTIONS = [(1, 4), (5, 11), (12, 20), (21, 30), (31, 36), (37, 47)]

INTROS = [
    "[Demetrius, son of Seleucus, comes from Rome and takes the throne, and Antiochus V and Lysias are put to "
    "death. Alcimus, who wants the high priesthood, comes with the renegades to accuse Yehudah. Bacchides "
    "installs him, and sixty of the Chasidim, who trusted him, are killed in one day. Then Nicanor is sent: he "
    "tries to seize Yehudah by deceit, swears to burn the Temple, and falls at Adasa on the thirteenth of Adar, "
    "which is made a festival for every year.]",
    "[Alcimus and the renegades accuse Yehudah; Bacchides is sent, with Alcimus as Kohen Gadol.]",
    "[The Chasidim trust Alcimus, and sixty of them are killed in one day.]",
    "[Alcimus goes to the king again. Nicanor comes, tries to take Yehudah by deceit, and is beaten at Kfar "
    "Shalom.]",
    "[Nicanor threatens the Temple, and the Kohanim pray.]",
    "[Yehudah’s prayer, and Nicanor’s defeat at Adasa on the thirteenth of Adar.]",
]

A = {
    1: [("ויהי בשנת מאה וחמישים ואחת", "«In the hundred and one and fiftieth year»"),
        ("ויצא דימיטריוס בן סליקוס מרומא", "«Demetrius the son of Seleucus departed from Rome,»{fn:demetrius}"),
        ("וילכוד במתי מעט עיר על שפת הים", "«and came up with a few men unto a city of the sea coast,»"),
        ("וימלוך שם.", "«and reigned there.»")],
    2: [("ויהי בבואו אל הבירה ואל בית אבותיו,", "«And as he entered into the palace of his ancestors,»"),
        ("ויאחזו אנשיו את אנטיוכוס ואת ליזיאש", "«so it was, that his forces had taken Antiochus and Lysias,»"),
        ("להסגירם ביד דימיטריוס.", "«to bring them unto him.»")],
    3: [("וישמע המלך ויקרא:", "«Wherefore, when he knew it, he said,»"),
        ("הסירו אותם מעל פני,", "«Let me not see their faces.»"),
        ("ויפגעו בם אנשיו וימותו.", "«So his host slew them.»{fn:twoyears}"),
        ("וישוב דימיטריוס על כסא מלכותו.", "«Now when Demetrius was set upon the throne of his kingdom,»")],
    4: [("ויקבצו אליו כל הפוחזים והבוגדים בישראל,", "«There came unto him all the wicked and ungodly men of Israel,»"),
        ("ואליקים בראשם,", "«having Alcimus,» «for their captain:»{fn:alcimus}"),
        ("והוא נכסוף נכסף אל משמרת הכהונה.", "«who was desirous to be high priest,»{fn:nichsaf}")],
    5: [("ויצעקו חמס על יהודה ועל עמו,", "«And they accused the people»"),
        ("ויאמרו אל המלך.", "«to the king, saying,»")],
    6: [("הנה יהודה ואחיו המיתו כל אוהביך,", "«Judas and his brethren have slain all thy friends,»"),
        ("ואותנו גרשו מן הארץ.", "«and driven us out of our own land.»")],
    7: [("ועתה שלח נא איש אשר בטחתה בו,", "«Now therefore send some man whom thou trustest,»"),
        ("לראות את הרע אשר עשו לנו ולארצך,",
         "«and let him go and see what havock he hath made among us, and in the king’s land,»"),
        ("ולייסרם ואת כל עדתם.", "«and let him punish them with all them that aid them.»")],
    8: [("ויבחר המלך באחד מרעיו ושמו בכחידס,", "«Then the king chose Bacchides, a friend of the king,»"),
        ("הרודה בעבר הנהר,", "«who ruled beyond the flood,»{fn:river}"),
        ("כי בטח בו המלך", "«and faithful to the king,»"),
        ("ושמו אדיר בארץ.", "«and was a great man in the kingdom,»")],
    9: [("וישלח אתו את הבוגד אליקים,", "«And him he sent with that wicked Alcimus,»"),
        ("וימלא את ידיו לכהן,", "«whom he made high priest,»{fn:milui}"),
        ("ויצווהו לעשות שפטים בבני ישראל.", "«and commanded that he should take vengeance of the children of Israel.»")],
    10: [("ויסעו בחיל גדול אל ארץ יהודה,", "«So they departed, and came with a great power into the land of Judea,»"),
         ("וישלחו מלאכים אל יהודה ואל אחיו", "«where they sent messengers to Judas and his brethren»"),
         ("ודברי שלום בפיהם למען התעותם.", "«with peaceable words deceitfully.»{fn:shalom}")],
    11: [("ויהודה ראה כי חיל גדול בעקבם, ויכר כי עורמה בפיהם ולא האמין להם.",
          "«But they gave no heed to their words; for they saw that they were come with a great power.»"
          "{fn:army}")],
    12: [("ועדת סופרים התקבצו אל אליקים ואל בכחידס",
          "«Then did there assemble unto Alcimus and Bacchides a company of scribes,»"),
         ("לדבר אתם במישרים", "«to require justice.»"),
         ("ונלוו אליהם החסידים ראשי בני ישראל",
          "«Now the Assideans were the first among the children of Israel»{fn:chasidim}"),
         ("לשאול להם לשלום.", "«that sought peace of them:»")],
    13: [("כי אמרו בלבם", "«For said they,»"),
         ("הלא אליקים כהן הוא, מזרע אהרן אשר בא עם החיל הזה,",
          "«One that is a priest of the seed of Aaron is come with this army,»"),
         ("ובגוד לא יבגוד באחיו.", "«and he will do us no wrong.»")],
    14: [("וידבר אליקים להם לשלום", "«So he spake unto them, peaceably,»"),
         ("וישבע לאמור,", "«and sware unto them, saying,»"),
         ("חי ה׳ אם אשקר לכם לעשות עמכם כל רע.",
          "[As %H% lives,] «we will procure the harm neither of you nor your friends.»")],
    15: [("ויהי כי האמינו לשבועתו,", "«Whereupon they believed him:»"),
         ("ויאחז ששים איש מהם", "«howbeit he took of them threescore men,»{fn:sixty}"),
         ("וישחטם ביום אחד.", "«and slew them in one day,»")],
    16: [("ככתוב", "«according to the words which he wrote,»{fn:psalm}"),
         ("בשר חסידיך לחיתו ארץ,", "«The flesh of thy saints have they cast out,»"),
         ("שפכו דמם כמים סביבות ירושלים", "«and their blood have they shed round about Jerusalem,»"),
         ("ואין קובר.", "«and there was none to bury them.»")],
    17: [("ויחרד כל העם חרדה גדולה עד מאוד,", "«Wherefore the fear and dread of them fell upon all the people,»"),
         ("ויילילו ויאמרו", "[and they wailed,] «who said,»"),
         ("הלא אין אמון בם", "«There is neither truth nor righteousness in them;»"),
         ("כי הפרו את הברית ואת השבועה אשר נשבעו לנו.",
          "«for they have broken the covenant and oath that they made.»")],
    18: [("ויפן בכחידס מירושלים", "«After this, removed Bacchides from Jerusalem,»"),
         ("ויחן על בית סוכו", "«and pitched his tents in Bezeth,»"),
         ("וישלח בכל הארץ מסביב לאחוז את האנשים אשר נמלטו מידו",
          "«where he sent and took many of the men that had forsaken him, and certain of the people also,»"),
         ("וישחטם וישליכם אל הפחת.", "«and when he had slain them, he cast them into the great pit.»{fn:pit}")],
    19: [("ואחרי כן הפקיד את אליקים על הארץ", "«Then committed he the country to Alcimus,»"),
         ("ויעזוב אנשים אתו לעזור לו", "«and left with him a power to aid him:»"),
         ("וישב אל המלך.", "«so Bacchides went to the king.»")],
    20: [("ואליקים נלחם בעד הכהונה הגדולה,", "«But Alcimus contended for the high priesthood.»"),
         ("ויתקבצו אליו כל עוכרי ישראל", "«And unto him resorted all such as troubled the people,»"),
         ("ותכבד ידם על ארץ יהודה וירושלים.",
          "«who, after they had gotten the land of Juda into their power, did much hurt in Israel.»")],
    21: [("וירא יהודה את אליקים ועדתו",
          "«Now when Judas saw all the mischief that Alcimus and his company had done among the Israelites,»"),
         ("כי ירעו עוד מן הגויים.", "«even above the heathen,»")],
    22: [("ויקום ויעבור בכל גבולי יהודה,", "«He went out into all the coasts of Judea round about,»"),
         ("וינקם בכל הפושעים,", "«and took vengeance of them that had revolted from him,»"),
         ("ויעצרו משוט בארץ.", "«so that they durst no more go forth into the country.»")],
    23: [("ויהי כראות אליקים את יהודה ואת עמו כי שגבו ממנו,",
          "«On the other side, when Alcimus saw that Judas and his company had gotten the upper hand,»"),
         ("ואין לאל ידו להתייצב לפניהם,", "«and knew that he was not able to abide their force,»"),
         ("וישב וילך אל המלך", "«he went again to the king,»"),
         ("ויצעק חמס עליהם.", "«and said all the worst of them that he could.»{fn:crown}")],
    24: [("וישלח המלך את ראש כל שריו את נקנור,", "«Then the king sent Nicanor, one of his honourable princes,»"
          "{fn:nicanor}"),
         ("והוא שונא את ישראל מאוד,", "«a man that bare deadly hate unto Israel,»"),
         ("ויצוהו להשמיד ולאבד את כל העם.", "«with commandment to destroy the people.»")],
    25: [("וייסע נקנור בחיל כבד ירושלימה,", "«So Nicanor came to Jerusalem with a great force;»"),
         ("וישלח במרמה מלאכים אל יהודה ואל אחיו", "«and sent unto Judas and his brethren deceitfully»"),
         ("ודברי שלום בפיהם לאמור.", "«with friendly words, saying,»")],
    26: [("אל נא תהי מריבה ביני וביניכם", "«Let there be no battle between me and you;»{fn:merivah}"),
         ("לכן במתי מעט אבוא אליכם", "«I will come with a few men,»"),
         ("ונדברה יחד.", "«that I may see you in peace.»")],
    27: [("ויבוא אל יהודה", "«He came therefore to Judas,»"),
         ("וישאלו איש את אחיו לשלום,", "«and they saluted one another peaceably.»{fn:friends}"),
         ("והאויב ארב במארב לתפשו.", "«Howbeit the enemies were prepared to take away Judas by violence.»")],
    28: [("ויוגד ליהודה כי בא אליו נקנור בצדיה,",
          "«Which thing after it was known to Judas, to wit, that he came unto him with deceit,»"),
         ("ויירא מפניו וימאן לראותו עוד.", "«he was sore afraid of him, and would see his face no more.»")],
    29: [("וירא נקנור כי נודעה עקבתו,", "«Nicanor also, when he saw that his counsel was discovered,»"),
         ("ויצא בחרב לקראת יהודה על יד כפר שלמה.", "«went out to fight against Judas beside Capharsalama:»")],
    30: [("וינגף חיל נקנור לפניו ויפלו כחמשת אלפים איש במגפה ההיא",
          "«Where there were slain of Nicanor’s side about five thousand men,»"),
         ("והנשארים נמלטו אל עיר דוד.", "«and the rest fled into the city of David.»{fn:kfar}")],
    31: [("ויהי אחר הדברים האלה ויעל נקנור על הר (הבית?)", "«After this went Nicanor up to mount Sion,»{fn:har}"),
         ("ויצאו מן הכוהנים ומזקני העם לקראתו",
          "«and there came out of the sanctuary certain of the priests and certain of the elders of the people,»"),
         ("ויאספוהו בטוב לב הביתה", "«to salute him peaceably,»"),
         ("ויראוהו את הקורבנות אשר הקריבו בעד שלום המלך.",
          "«and to shew him the burnt sacrifice that was offered for the king.»{fn:forking}")],
    32: [("ויתעלל בהם נקנור ויצחק", "«But he mocked them, and laughed at them,»"),
         ("ויגאל אותם", "«and abused them shamefully,»"),
         ("וידבר אתם קשות.", "«and spake proudly,»")],
    33: [("וישבע שבועה לאמור:", "«And sware in his wrath, saying,»"),
         ("אם לא תסגירו את יהודה ואת אנשיו בידי", "«Unless Judas and his host be now delivered into my hands,»"),
         ("שרוף אשרוף את הבית הזה בשובי בשלום", "«if ever I come again in safety, I will burn up this house:»"
          "{fn:dionysus}"),
         ("וילך בחרי אף.", "«and with that he went out in a great rage.»")],
    34: [("וישובו הכוהנים ויגשו אל מזבח ה׳",
          "«Then the priests entered in, and stood before the altar and the temple,»"),
         ("וישאו את קולם בבכי ויאמרו.", "«weeping, and saying,»{fn:yoel}")],
    35: [("ה׳ אלוהים", "«Thou, O Lord,»"),
         ("יען אשר רצית בבית הזה להיקרא בו שמך הגדול", "«didst choose this house to be called by thy name,»"),
         ("והוא בית תפלה לעמך ישראל.", "«and to be a house of prayer and petition for thy people:»{fn:tefillah}")],
    36: [("אנא אנא ה׳", "[We beseech You, %H%,]"),
         ("נקום נקמתך באיש הזה ובחילו", "«Be avenged of this man and his host,»"),
         ("זכור את חרפתם אשר חרפוך", "«remember their blasphemies,»{fn:cherpah}"),
         ("והפל אותם בחרב", "«and let them fall by the sword:»"),
         ("לבל יקומון עוד.", "«and suffer them not to continue any longer.»")],
    37: [("ויפן נקנור מירושלים", "«So Nicanor went out of Jerusalem,»"),
         ("ויחן על בית חורון", "«and pitched his tents in Bethhoron,»{fn:choron}"),
         ("וחיל ארם בא לעזרתו.", "«where an host out of Syria met him.»")],
    38: [("ויסע יהודה את מחנהו על יד חדשה", "«But Judas pitched in Adasa»"),
         ("ופקודיו שלושת אלפים איש", "«with three thousand men,»{fn:adasa}"),
         ("ויתפלל אל ה׳ ויאמר:", "«and there he prayed, saying,»")],
    39: [("ה׳ אלוהים", "«O Lord,»"),
         ("עת חרפוך שלוחי סנחריב,", "«when they that were sent from the king of the Assyrians blasphemed,»"),
         ("שלחת את מלאכך", "«thine angel went out,»"),
         ("ויך בחילו מאה ושמונים וחמשה אלף.",
          "«and smote an hundred fourscore and five thousand of them.»{fn:sancheriv}")],
    40: [("שלח נא גם היום את מגפתך על החיל הזה לעינינו", "«Even so destroy thou this host before us this day,»"),
         ("למען ידעו כל הגויים כי אנפת בם עקב אשר חרפו את משכן כבודך",
          "«that the rest may know that he hath spoken blasphemously against thy sanctuary,»"),
         ("וכי שפטת אותם כפי רשעתם.", "«and judge thou him according to his wickedness.»")],
    41: [("ויהי ביום שלושה עשר לחודש אדר", "«So the thirteenth day of the month Adar»{fn:adar}"),
         ("ויערכו מלחמה,", "«the hosts joined battle:»"),
         ("ויינגף חיל נקנור,", "«but Nicanor’s host was discomfited,»"),
         ("והוא נפל ראשונה במערכה.", "«and he himself was first slain in the battle.»")],
    42: [("וירא העם כי נפל שר צבאם,", "«Now when Nicanor’s host saw that he was slain,»{fn:golyas}"),
         ("וישליכו את הנשק וינוסו.", "«they cast away their weapons, and fled.»")],
    43: [("וירדוף יהודה אחריהם דרך יום אחד", "«Then they pursued after them a day’s journey,»"),
         ("מחדשה ועד גזר,", "«from Adasa unto Gazera,»"),
         ("ויריעו בחצוצרות אחריהם", "«sounding an alarm after them with their trumpets.»"),
         ("לתת אות לבני ישראל.", "[to give a sign to the children of Israel.]")],
    44: [("ויצאו מכל חוות ארץ יהודה מסביב", "«Whereupon they came forth out of all the towns of Judea round about,»"),
         ("ויפלו עליהם.", "«and closed them in;»"),
         ("ויהי בפנות האויב לקראתם,", "«so that they, turning back upon them that pursued them,»"),
         ("ויפלו כולם בחרב", "«were all slain with the sword,»"),
         ("עד לא נשאר שריד ופליט.", "«and not one of them was left.»{fn:sarid}")],
    45: [("ויעט העם אל השלל,", "«Afterwards they took the spoils, and the prey,»"),
         ("ויכרתו את ראש נקנור", "«and smote off Nicanor’s head,»"),
         ("ואת ידו הימנית אשר נשא בגאון לבבו,", "«and his right hand, which he stretched out so proudly,»"),
         ("ויוקיעום בירושלים.", "«and brought them away, and hanged them up toward Jerusalem.»")],
    46: [("ותחי רוח העם", "«For this cause the people rejoiced greatly,»"),
         ("ויחוגו את היום ההוא בשמחה גדולה,", "«and they kept that day a day of great gladness.»"),
         ("ויצוו לחוג את יום השלושה עשר לחודש אדר מימים ימימה.",
          "«Moreover they ordained to keep yearly this day, being the thirteenth of Adar.»{fn:yomnicanor}")],
    47: [("ותשקוט ארץ יהודה ימים מספר.", "«Thus the land of Juda was in rest a little while.»{fn:shaket}")],
}

FN = {
    "demetrius": "Demetrius I, son of Seleucus IV, the brother and predecessor of Antiochus Epiphanes. He had been "
                 "kept at Rome, as Antiochus Epiphanes once was (1:12); Josephus says that he fled, and took "
                 "Tripoli, a city of Syria (<i>Antiquities</i> 12.10.1). <i>II Maccabees</i>: he sailed into the "
                 "harbor of Tripolis with a strong army and fleet (14:1).",
    "twoyears": "Josephus: “when Antiochus had reigned two years” (<i>Antiquities</i> 12.10.1).",
    "alcimus": f"Fränkel calls him {he('אליקים')}; Josephus, “Alcimus, who was also called Jacimus” "
               "(<i>Antiquities</i> 12.9.7). Josephus says that he was not of the high priests’ family "
               "(<i>ibid.</i>); <i>II Maccabees</i>, that he had been high priest before, and had defiled "
               "himself of his own will “in the times of separation” (14:3).",
    "nichsaf": f"Lavan’s words to Yaakov: {he('כי נכסף נכספתה לבית אביך')}, “because you longed greatly for your "
               "father’s house” (<i>Bereishis</i> 31:30).",
    "river": f"The words are said of Shlomo, {he('כי הוא רדה בכל עבר הנהר')}, “for he ruled over all beyond the "
             "River” (<i>I Melachim</i> 5:4). Josephus: Bacchides “had been intrusted with all Mesopotamia” "
             "(<i>Antiquities</i> 12.10.2).",
    "milui": f"The Torah’s term for installing a Kohen: {he('ומלאת את ידם')} (<i>Shemos</i> 28:41). Here a heathen "
             "king does it. In <i>II Maccabees</i> Nicanor is ordered to install him (14:13).",
    "shalom": f"{he('דברי שלום עם רעיהם ורעה בלבבם')}, “who speak peace with their neighbors, but evil is in "
              "their hearts” (<i>Tehillim</i> 28:3).",
    "army": "Josephus: “he saw that he came with so great an army as men do not bring when they come to make "
            "peace, but to make war” (<i>Antiquities</i> 12.10.2).",
    "chasidim": "The Chasidim who had joined Mattisyahu (2:45). Josephus: some of the people went over, "
                "“supposing they should undergo no considerable harm from Alcimus, who was their countryman” "
                "(<i>Antiquities</i> 12.10.2).",
    "sixty": "Josephus says it was Bacchides who broke the oaths and slew the sixty (<i>Antiquities</i> 12.10.2).",
    "psalm": f"<i>Tehillim</i> 79:2–3, Asaf’s psalm that begins {he('באו גוים בנחלתך טמאו את היכל קדשך')}, “the "
             "heathen are come into Your inheritance; they have defiled Your holy Temple.”",
    "pit": f"Fränkel’s {he('בית סוכו')} is Bezeth, {he('בית זית')} in Kahana’s Hebrew; Josephus calls it “the "
           "village called Bethzetho” (<i>Antiquities</i> 12.10.2). So Yishmael ben Nesanyah went out weeping to "
           f"meet the men who came to Gedalyahu, {he('וישחטם ישמעאל בן נתניה אל תוך הבור')}, “and slew them into "
           "the pit” (<i>Yirmiyahu</i> 41:6–7).",
    "crown": "In <i>II Maccabees</i> Alcimus brings the king a golden crown and a palm, with olive branches of the "
             "Temple, and tells him that the Chasidim, “whom Yehudah the Maccabee leads,” keep up the war "
             "(14:4–6).",
    "nicanor": "<i>II Maccabees</i> calls him “Nicanor, who had been master of the elephants” (14:12); Josephus, "
               "“the most kind and most faithful of all his friends; for he it was who fled away with him from "
               "the city of Rome” (<i>Antiquities</i> 12.10.4).",
    "merivah": f"Avraham’s words to Lot: {he('אל נא תהי מריבה ביני וביניך')} (<i>Bereishis</i> 13:8).",
    "friends": "<i>II Maccabees</i> tells that Nicanor made a covenant with Yehudah, kept him always near, and "
               "urged him to marry and have children; then Alcimus denounced Nicanor to the king, who ordered "
               "him to send Yehudah to Antioch in chains (14:18–27).",
    "kfar": "The Akra (1:35). Rahlfs’s Greek has five hundred, not five thousand. Josephus tells this battle the "
            "other way: Nicanor “beat Judas, and forced him to fly to that citadel which was at Jerusalem” "
            "(<i>Antiquities</i> 12.10.4).",
    "har": f"The Hebrew has {he('הר')} followed by {he('(הבית?)')}, “the Mount (of the House?),” with a question "
           "mark. The Greek has Mount Zion, which in this book is the Temple Mount (4:37).",
    "forking": "So Darius had decreed: the Jews should offer sacrifices to the God of heaven "
               f"{he('ומצלין לחיי מלכא ובנוהי')}, “and pray for the life of the king and of his sons” "
               "(<i>Ezra</i> 6:10). In the Mishnah, Rabbi Chanina, the deputy of the Kohanim, teaches: "
               f"{he('הוי מתפלל בשלומה של מלכות')}, “pray for the welfare of the kingdom” (<i>Avos</i> 3:2).",
    "dionysus": "<i>II Maccabees</i>: stretching out his right hand toward the Temple, he swore that unless "
                "Yehudah were handed over in chains he would level the sanctuary, tear down the Altar, and build "
                "a splendid temple to Dionysus there (14:33).",
    "yoel": f"As the prophet bade: {he('בין האולם ולמזבח יבכו הכהנים')}, “let the Kohanim weep between the porch "
            "and the Altar” (<i>Yoel</i> 2:17).",
    "tefillah": f"From Shlomo’s prayer, {he('כי שמך נקרא על הבית הזה אשר בניתי')}, “that Your name is called upon "
                f"this House which I have built” (<i>I Melachim</i> 8:43), and {he('כי ביתי בית תפלה יקרא')}, "
                "“for My House shall be called a house of prayer” (<i>Yeshayahu</i> 56:7).",
    "cherpah": f"{he('חרפתם אשר חרפוך')}, from the same psalm as v. 16 (<i>Tehillim</i> 79:12).",
    "choron": "Where Yehudah had routed Seron (3:13–24).",
    "adasa": "Josephus: Adasa was thirty furlongs from Bethoron, and Yehudah had “no more than one thousand "
             "soldiers” (<i>Antiquities</i> 12.10.5).",
    "sancheriv": f"{he('ויך במחנה אשור מאה שמונים וחמשה אלף')} (<i>II Melachim</i> 19:35). Chizkiyahu had "
                 f"prayed, {he('וידעו כל ממלכות הארץ')}, “that all the kingdoms of the earth may know” (19:19), "
                 "as Yehudah prays in the next verse. In <i>II Maccabees</i> too Yehudah recalls Sancheriv’s "
                 "army before this battle (15:22).",
    "adar": "The day Haman had set for the destruction of the Jews, "
            f"{he('בשלושה עשר לחדש שנים עשר הוא חדש אדר')} (<i>Esther</i> 3:13), which was turned about, "
            f"{he('ונהפוך הוא')} (9:1). <i>II Maccabees</i> calls it “the day before Mordechai’s day” (15:36).",
    "golyas": f"As at the fall of Golyas: {he('ויראו הפלשתים כי מת גבורם וינסו')} (<i>I Shmuel</i> 17:51). "
              "David too brought his enemy’s head to Jerusalem (17:54).",
    "sarid": "Josephus: they were nine thousand (<i>Antiquities</i> 12.10.5); <i>II Maccabees</i>: no fewer "
             "than thirty-five thousand (15:27).",
    "yomnicanor": f"Megillas Taanis: {he('בתליסר ביה יום נקנור')}, “on the thirteenth of it is Nicanor’s Day.” "
                  "The Talmud explains the day: Nicanor would wave his hand over Judea and Jerusalem every day, "
                  f"and when the Hasmoneans prevailed, {he('קצצו בהונות ידיו ורגליו ותלאום בשערי ירושלים')}, “they "
                  "cut off his thumbs and his great toes and hung them at the gates of Jerusalem” (<i>Taanis</i> "
                  "18b). In <i>II Maccabees</i> the head is hung from the Akra (15:35). Josephus: “the Jews thereon "
                  "celebrate this victory every year, and esteem it as a festival day” (<i>Antiquities</i> 12.10.5).",
    "shaket": f"After the victories of the judges {he('ותשקט הארץ ארבעים שנה')}, “the land had rest forty years” "
              "(<i>Shoftim</i> 3:11; 5:31; 8:28); here, “a little while.”",
}
