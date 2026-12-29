"""Chapter 15: Antiochus VII writes to Shimon; the siege of Tryphon at Dor; the consul Lucius's letter; Antiochus
turns against Shimon and demands Yafo, Gezer and the Akra; Shimon's answer; Cendebeus at Yavneh and Kedron."""
from chapters import he

SECTIONS = [(1, 8), (9, 12), (13, 23), (24, 32), (33, 38), (39, 43)]

INTROS = [
    "[Antiochus, son of Demetrius and brother of the captive king, writes to Shimon from the isles of the sea. "
    "He confirms all that the kings before him had granted, gives Shimon leave to coin money, declares "
    "Jerusalem and the Sanctuary free, and promises more honor once he has won his kingdom. In the year 174 he "
    "lands in Syria; Tryphon’s army goes over to him, and he besieges Tryphon at Dor by land and sea. Numenius "
    "returns from Rome with letters from the consul Lucius to the kings and lands, bidding them do the Jews no "
    "harm and hand over to Shimon the wicked men who flee to them. But Antiochus, now strong, refuses the two "
    "thousand men Shimon sends him, breaks his covenant, and sends Athenobius to demand Yafo, Gezer and the Akra, "
    "or a thousand talents. Shimon answers that the land is the inheritance of his fathers; for Yafo and Gezer "
    "he offers a hundred talents. Tryphon escapes by ship, and the king sends Cendebeus to the coast, who "
    "fortifies Kedron and raids Judea.]",
    "[Antiochus besieges Tryphon at Dor.]",
    "[Numenius returns with the letter of Rome.]",
    "[Antiochus breaks his covenant and sends Athenobius.]",
    "[Shimon’s answer.]",
    "[Tryphon escapes. Cendebeus at Yavneh.]",
]

A = {
    1: [("והמלך אנטיוכוס בן דימיטריוס", "«Moreover Antiochus son of Demetrius the king»{fn:antiochus}"),
        ("שלח ספרים מאיי הים", "«sent letters from the isles of the sea»"),
        ("אל שמעון הכהן נשיא ישראל", "«unto Simon the priest and prince of the Jews,»{fn:prince}"),
        ("ואל כל העם לאמור.", "«and to all the people;»")],
    2: [("המלך אנטיוכוס", "«The contents whereof were these: King Antiochus»"),
        ("לשמעון הכהן הגדול", "«to Simon the high priest and prince of his nation,»"),
        ("ולעם יהודה שלום.", "«and to the people of the Jews, greeting:»")],
    3: [("הנה יצאו אנשים בני בלייעל", "«Forasmuch as certain pestilent men»{fn:beliyaal}"),
        ("ויאחזו באחוזת אבותי,", "«have usurped the kingdom of our fathers,»"),
        ("ועתה אקום לקחת אותה מידם", "«and my purpose is to challenge it again,»"),
        ("ולהשיבה אל מכונה הראשון.", "«that I may restore it to the old estate,»")],
    4: [("לכן אספתי לי חיל,", "«and to that end have gathered a multitude of foreign soldiers together,»"),
        ("והכינותי אניות לצאת למלחמה לקראתם,",
         "«and prepared ships of war; My meaning also being to go through the country,»"),
        ("ולהינקם בפשעים אשר שמו שמות בארצי", "«that I may be avenged of them that have destroyed it,»{fn:shamos}"),
        ("וישחיתו ערים רבות בקרבה.", "«and made many cities in the kingdom desolate:»")],
    5: [("ועתה הנה הניחותי לך כל אשר הניחו המלכים לפני,",
         "«Now therefore I confirm unto thee all the oblations which the kings before me granted thee, and "
         "whatsoever gifts besides they granted.»"),
        ("והכוח בידך לעשות מטבעות זהב וכסף", "«I give thee leave also to coin money» [of gold and silver]{fn:matbea}"),
        ("בארצך כנפשך.", "«for thy country with thine own stamp.»")],
    6: [("העיר ירושלים תהיה קודש וחופשית,",
         "«And as concerning Jerusalem and the sanctuary, let them be free;»{fn:free}"),
        ("והערים הבצורות אשר בנית", "«and fortresses that thou hast built,»"),
        ("וכל כלי קרב אשר אספת", "«and all the armour that thou hast made,»"),
        ("יהיו תחת ידיך.", "«and keepest in thine hands, let them remain unto thee.»")],
    7: [("ואת אשר חבתם למלך, ואת אשר יכון לתת לו,", "«And if anything be, or shall be, owing to the king,»"),
        ("נטשתי מעתה ועד עולם.", "«let it be forgiven thee from this time forth for evermore.»{fn:natash}")],
    8: [("והיה בשבתי על כסא מלכותי", "«Furthermore, when we have obtained our kingdom,»"),
        ("והפלאתי עוד את חסדי עמך ואת עמך,", "«we will honour thee, and thy nation,»"),
        ("והוספתי כבוד וגדולה להיכל ה׳", "«and thy temple, with great honour,»"),
        ("והייתם לשם ולתפארת בכל הארץ.",
         "«so that your honour shall be known throughout the world.»{fn:tiferes}")],
    9: [("ויהי בשנת מאה ושבעים וארבע,", "«In the hundred threescore and fourteenth year»{fn:year}"),
        ("וישוב אנטיוכוס אל ארץ אבותיו,", "«went Antiochus into the land of his fathers:»"),
        ("וכל אנשי המלחמה הלכו אחריו,", "«at which time all the forces came together unto him,»"),
        ("ולא נותרו עם טריפון בלתי מתי מספר.", "«so that few were left with Tryphon.»{fn:desert}")],
    10: [("וירדוף אנטיוכוס אחריו,", "«Wherefore being pursued by king Antiochus,»"),
         ("וינס טריפון אל דואר אשר על שפת הים,", "«he fled unto Dora, which lieth by the sea side:»{fn:dor}"),
         ("כי ראה כי כלתה אליו הרעה", "«For he saw that troubles came upon him all at once,»{fn:kalsa}"),
         ("וכל גדודיו סרו מעליו.", "«and that his forces had forsaken him.»")],
    11: [("ויצבא אנטיוכוס על דואר,", "«Then camped Antiochus against Dora,»"),
         ("ומספר פקודיו מאה ועשרים אלף רגלי", "«having with him an hundred and twenty thousand men of war,»"),
         ("וסוסים שמונת אלפים.", "«and eight thousand horsemen.»")],
    12: [("ויקף בחילו את העיר", "«And when he had compassed the city round about,»"),
         ("ואת האניות הקריב מפאת הים,",
          "«and joined ships close to the town on the sea side, he vexed the city by land and by sea,»"),
         ("ותהי העיר מסוגרת אין יוצא ואין בא.", "«neither suffered he any to go out or in.»{fn:yericho}")],
    13: [("ויהי בעת ההיא", "«In the mean season»"),
         ("וישב נומיניוס ואשר הלכו אתו מרומא", "«came Numenius and his company from Rome,»{fn:numenius}"),
         ("וספרים בידם לכל המלכים ולכל המדינות לאמור.",
          "«having letters to the kings and countries; wherein were written these things:»")],
    14: [("לוקיאש זקן אנשי רומא,", "«Lucius, consul of the Romans»{fn:lucius}"),
         ("למלך תלמי שלום.", "«unto king Ptolemee, greeting:»")],
    15: [("שמעון ראש הכוהנים ועם היהודים", "[Shimon, chief of the Kohanim, and the people of the Jews,]"),
         ("בעלי בריתנו,", "«our friends and confederates,»{fn:baalei}"),
         ("שלחו מלאכים אלינו",
          "«The Jews’ ambassadors,» «being sent from Simon the high priest, and from the people of the Jews:» "
          "«came unto us»"),
         ("לחדש את ברית שלומם אתנו,", "«to renew the old friendship and league,»"),
         ("ויגישו לנו מנחה מגן זהב אחד", "«And they brought a shield of gold» [as a gift,]"),
         ("אלף שקל משקלו.", "«of a thousand pound.»")],
    16: [("לכן חשבנו למשפט לכתוב לכל המלכים ולכל העמים",
          "«We thought it good therefore to write unto the kings and countries,»"),
         ("לבל ירעו עם היהודים,", "«that they should do them no harm,»"),
         ("ולא יצאו למלחמה על ארצם ועריהם.", "«nor fight against them, their cities, or countries,»")],
    17: [("גם לא יבואו לעזרת איש אשר יצא למלחמה עליהם,", "«nor yet aid their enemies against them.»"),
         ("כי לקחנו את מנחתם את מגן הזהב מידם.", "«It seemed also good to us to receive the shield of them.»")],
    18: [("וכי ינוכו אנשי רשע אליכם",
          "«If therefore there be any pestilent fellows, that have fled from their country unto you,»"),
         ("אשר העוו בארצם,", "[who have done wrong in their land,]"),
         ("והסגרתם אותם ביד שמעון הכהן", "«deliver them unto Simon the high priest,»"),
         ("ליסרם כמשפטם.", "«that he may punish them according to their own law.»")],
    19: [("אלה הדברים אשר כתב", "«The same things wrote he likewise»"),
         ("למלך דימיטריוס", "«unto Demetrius the king,»{fn:demetrius}"),
         ("ואתלוס אריטה וארשקה", "«and Attalus, to Ariarathes, and Arsaces,»{fn:kings}"),
         ("ולכל המדינות מסביב.", "«And to all the countries» [around,]")],
    20: [("ליושבי זמשקי ואשפרתא", "«and to Sampsames, and the Lacedemonians,»"),
         ("דילוס מנדוס שיקיאן קריאה וזמוש.", "«and to Delus, and Myndus, and Sicyon, and Caria, and Samos,»")],
    21: [("גם ליושבי פמפילה ליקיא הליקרנסא רודש", "«and Pamphylia, and Lycia, and Halicarnassus, and Rhodus,»"),
         ("פזילוס וקו.", "«and Aradus, and Cos,»{fn:phaselis}")],
    22: [("ולאנשי זידוש הרדון קורתינא גנידוס קיפרי וקירני.",
          "«and Side, and Aradus, and Gortyna, and Cnidus, and Cyprus, and Cyrene.»")],
    23: [("ואת משנה הספרים האלה שלח לשמעון ראש הכוהנים.", "«And the copy hereof they wrote to Simon the high priest.»")],
    24: [("ואנטיוכוס חנה על דאר,", "«So Antiochus the king camped against Dora»"),
         ("ויערוך ביום השני כלי תותח ומפץ לקראתה", "«the second day,» «and making engines,»"),
         ("וירעש אותה בלי חשך", "«assaulting it continually,»"),
         ("לבלתי תת יוצא ובא,", "«by which means he shut up Tryphon, that he could neither go out nor in.»"),
         ("וטריפון סגור בתוכה.", "[and Tryphon was shut up within it.]")],
    25: [("ושמעון שלח לאנטיוכוס אלפים איש בחור לעזרו,",
          "«At that time Simon sent him two thousand chosen men to aid him;»"),
         ("וגם כסף וזהב לרוב.", "«silver also, and gold, and much armour.»")],
    26: [("ולא שעה אליהם אנטיוכוס,", "«Nevertheless he would not receive them,»"),
         ("ולא זכר את בריתו אתו,", "«but brake all the covenants which he had made with him afore,»{fn:shaah}"),
         ("ויפן ממנו.", "«and became strange unto him.»{fn:josephus}")],
    27: [("וישלח לו אחד מקרוביו את אתינוביוש", "«Furthermore he sent unto him Athenobius, one of his friends,»"),
         ("לאמור לו.", "«to commune with him, and say,»")],
    28: [("אתם לכדתם את יפו ואת גזר", "«Ye withhold Joppa and Gazera;»"),
         ("ואת המצודה אשר בירושלים", "«with the tower that is in Jerusalem,»"),
         ("והם ערי מלכותי.", "«which are cities of my realm.»")],
    29: [("את גבולי הארץ השימותם", "«The borders thereof ye have wasted,»"),
         ("ונחלתי שמתם לחרבה", "«and done great hurt in the land,»"),
         ("ועל ערי ממשלתי תשתררו.", "«and got the dominion of many places within my kingdom.»{fn:nachalasi}")],
    30: [("ועתה השיבו לי את הערים אשר לקחתם", "«Now therefore deliver the cities which ye have taken,»"),
         ("ואת כל תרומות הערים אשר הרימותם", "«and the tributes of the places, whereof ye have gotten dominion»"),
         ("מחוץ לגבולי יהודה.", "«without the borders of Judea:»")],
    31: [("ואם לא ונתתם לי את כסף מכרם", "«Or else give me for them»"),
         ("חמש מאות ככר כסף בעד הערים", "«five hundred talents of silver;»"),
         ("וחמש מאות בעד השמות והתרומות.",
          "«and for the harm that ye have done, and the tributes of the cities, other five hundred talents:»")],
    32: [("ואם תמאנו ומריתם", "«if not,»"),
         ("ויצאתי בחרב לקראתכם.", "«we will come and fight against you».{fn:temaanu}")],
    33: [("ויהי בבוא אתינוביוש אוהב המלך ירושלימה", "«So Athenobius the king’s friend came to Jerusalem:»"),
         ("וירא את יקר גדולת שמעון", "«and when he saw the glory of Simon,»"),
         ("ואת כל תפארת הזהב והכסף וכלי השרת,",
          "«and the cupboard of gold and silver plate, and his great attendance,»"),
         ("וישתומם", "«he was astonished,»{fn:sheva}"),
         ("ויגד לשמעון את אשר ציוהו המלך.", "«and told him the king’s message.»")],
    34: [("ויען שמעון ויאמר:", "«Then answered Simon, and said unto him,»"),
         ("הארץ אשר שבנו לרשתה",
          "«We have neither taken other men’s land, nor holden that which appertaineth to others,»"),
         ("אחוזת אבותינו היא,", "«but the inheritance of our fathers,»{fn:yiftach}"),
         ("ואין לאיש זר חלק ונחלה בתוכה.",
          "[and no stranger has portion or inheritance in it.]{fn:canaan}")],
    35: [("כי אויבינו שדדו נחלתנו ויאחזו בה באון ובעוול,",
          "«which our enemies had wrongfully in possession a certain time.»"),
         ("ועתה כי הצליח ה׳ את דרכנו",
          "«Wherefore we, having opportunity,» [lit., now that %H% has prospered our way,]"),
         ("לקחנו את נחלת אבותינו וישבנו בה.", "«hold the inheritance of our fathers.»")],
    36: [("ועל אודות יפו וגזר אשר לכדנו,", "«And whereas thou demandest Joppa and Gazera,»"),
         ("ידוע תדע כי הערים האלה הרעו לנו ולארצנו במאוד מאוד.",
          "«albeit they did great harm unto the people in our country,»")],
    37: [("אולם שקול אשקול מאת ככר כסף במחירן.", "«yet will we give thee an hundred talents for them.»{fn:hundred}"),
         ("ולא ענה אתינוביוש אותו דבר.", "«Hereunto Athenobius answered him not a word;»{fn:loanu}")],
    38: [("וילך בחרי אף וישב אל המלך", "«But returned in a rage to the king,»{fn:chori}"),
         ("ויספר לו את דברי שמעון", "«and made report unto him of these speeches,»"),
         ("ואת יקר תפארת גדולתו", "«and of the glory of Simon,»"),
         ("ואת כל אשר ראו עיניו", "«and of all that he had seen:»"),
         ("ויקצוף המלך מאוד וחמתו בערה בו.", "«whereupon the king was exceeding wroth.»{fn:esther}")],
    39: [("וטריפון ירד באוניה", "«In the mean time fled Tryphon by ship»"),
         ("וימלט דרך הים לארתושה.", "«unto Orthosias.»{fn:tryphon}")],
    40: [("וישם המלך את קנדיביוש לפקיד על כל חבל הים", "«Then the king made Cendebeus captain of the sea coast,»{fn:cendebeus}"),
         ("ויתן על ידו חיל גדול רגלי ופרשים.", "«and gave him an host of footmen and horsemen,»")],
    41: [("ויפקידהו לחנות את צבאו על גבולי ארץ יהודה,", "«And commanded him to remove his host toward Judea;»"),
         ("ולבנות את קדרון ולחזק את שעריה,", "«also he commanded him to build up Cedron, and to fortify the gates,»"),
         ("ולצאת למלחמה לקראת העם.", "«and to war against the people;»"),
         ("והמלך רדף אחר טריפון לתפשו.", "«but as for the king himself, he pursued Tryphon.»")],
    42: [("ויהי בבוא קנדיביוש ליבנה,", "«So Cendebeus came to Jamnia»{fn:yavneh}"),
         ("ויחל להציק לעם הארץ", "«and began to provoke the people»"),
         ("וייפול על ארץ יהודה", "«and to invade Judea,»"),
         ("ויהרוג עם רב, וישב מהם שבי.", "«and to take the people prisoners, and slay them.»")],
    43: [("ויבן את קדרון", "«And when he had built up Cedron,»{fn:kidron}"),
         ("וישם מצב פרשים ורגלי בתוכה,", "«he set horsemen there, and an host of footmen,»"),
         ("לעבור ולפשוט ממנה בכל אורחות הארץ",
          "«to the end that issuing out they might make outroads upon the ways of Judea,»"),
         ("כאשר ציוהו המלך.", "«as the king had commanded him.»")],
}

FN = {
    "antiochus": "Antiochus VII, brother of the captive Demetrius (14:3). Josephus: he “was not admitted by any of "
                 "the cities on account of Trypho,” until Cleopatra, Demetrius’s wife, “invited him to marry her, "
                 "and to take the kingdom” (<i>Antiquities</i> 13.7.1).",
    "prince": "The Greek has <i>ethnarch,</i> the title the people gave him (14:50).",
    "beliyaal": f"The Torah’s words: {he('יצאו אנשים בני בליעל מקרבך')} (<i>Devarim</i> 13:14).",
    "shamos": f"{he('אשר שם שמות בארץ')}, “who has made desolations in the earth” (<i>Tehillim</i> 46:9).",
    "matbea": "The Greek has only “coin of thine own, money for thy country”; Fränkel adds gold and silver. The "
              "Talmud remembers the coin of Jerusalem: "
              f"{he('דוד ושלמה מצד אחד וירושלים עיר הקודש מצד אחר')}, “David and Shlomo on one side, and "
              "Jerusalem the holy city on the other” (<i>Bava Kamma</i> 97b).",
    "free": "As Demetrius I had offered Yonasan (10:33).",
    "natash": f"Fränkel’s word for a release, as in {he('ונטש את השנה השביעית ומשא כל יד')} (<i>Nechemiah</i> "
              "10:32).",
    "tiferes": f"The king speaks the Torah’s words of a king of Israel, {he('והיה כשבתו על כסא ממלכתו')} "
               f"(<i>Devarim</i> 17:18), and promises what the Torah promises Israel, {he('לתהלה ולשם ולתפארת')} "
               "(<i>Devarim</i> 26:19).",
    "year": "138 BCE.",
    "desert": "Josephus: “the soldiery hated him, and revolted from him to Cleopatra, the wife of Demetrius” "
              "(<i>Antiquities</i> 13.7.1).",
    "dor": "The Canaanite royal city of Dor (<i>Yehoshua</i> 12:23), on the coast south of the Carmel. Josephus: "
           "“a fortress hard to be taken” (<i>Antiquities</i> 13.7.2).",
    "kalsa": f"Fränkel’s words are said of Haman: {he('כי ראה כי כלתה אליו הרעה')} (<i>Esther</i> 7:7).",
    "yericho": f"As Yericho was shut before Yehoshua: {he('סגרת ומסגרת')} … {he('אין יוצא ואין בא')} "
               "(<i>Yehoshua</i> 6:1).",
    "numenius": "Who had brought the shield to Rome (14:25).",
    "lucius": "The Greek calls him consul; Fränkel, an elder. The Senate’s decree on Numenius’s embassy that "
              "Josephus quotes (see 14:25) was referred to the Senate by “Lucius Valerius, the son of Lucius the "
              "praetor” (<i>Antiquities</i> 14.8.5).",
    "baalei": f"So Avraham’s allies were {he('בעלי ברית אברם')} (<i>Bereishis</i> 14:13).",
    "demetrius": "Though he was a captive in Parthia (14:3).",
    "kings": "Attalus was king of Pergamon, Ariarathes of Cappadocia, and Arsaces of Parthia (14:2).",
    "phaselis": f"Rahlfs’s Greek has Phaselis, and Fränkel {he('פזילוס')}; Brenton has Aradus, here and in "
                "v. 22. The letter went to kings, lands and cities around the eastern Mediterranean, from "
                "Greece to Cyrene.",
    "shaah": f"As God did not regard Kayin’s offering: {he('ואל קין ואל מנחתו לא שעה')} (<i>Bereishis</i> 4:5). "
             f"Tzor is condemned because {he('ולא זכרו ברית אחים')} (<i>Amos</i> 1:9).",
    "josephus": "Josephus tells it otherwise: Shimon “readily accepted” Antiochus’s offer of friendship, “and "
                "sent to Antiochus great sums of money and provisions for those that besieged Dora”; only "
                "afterward did the king forget “the kind assistance that Simon had afforded him in his "
                "necessity” (<i>Antiquities</i> 13.7.2–3).",
    "nachalasi": "The king’s charges are in Scripture’s words: God’s against Israel, "
                 f"{he('ונחלתי שמתם לתועבה')} (<i>Yirmiyahu</i> 2:7), and Dasan and Aviram’s against Moshe, "
                 f"{he('כי תשתרר עלינו גם השתרר')} (<i>Bamidbar</i> 16:13).",
    "temaanu": f"Yeshayahu’s warning, {he('ואם תמאנו ומריתם חרב תאכלו')} (<i>Yeshayahu</i> 1:20), and Edom’s "
               f"threat to Israel, {he('פן בחרב אצא לקראתך')} (<i>Bamidbar</i> 20:18).",
    "sheva": "The Greek has a sideboard of gold and silver vessels. So the Queen of Sheba, when she saw Shlomo’s "
             f"court, {he('ולא היה בה עוד רוח')} (<i>I Melachim</i> 10:5).",
    "yiftach": "Like Yiftach’s answer to the king of Ammon: "
               f"{he('לא לקח ישראל את ארץ מואב ואת ארץ בני עמון')} (<i>Shoftim</i> 11:15). Rashi opens his "
               f"commentary on the Torah with this claim: if the nations say to Israel, "
               f"{he('לסטים אתם')}, “You are robbers,” for taking the land of the seven nations, Israel answers "
               "that the whole earth is God’s, to give to whom He sees fit (Rashi on <i>Bereishis</i> 1:1).",
    "canaan": "The Talmud tells that the people of Africa claimed before Alexander of Macedon, "
              f"{he('ארץ כנען שלנו היא')}, “The land of Canaan is ours.” Geviha ben Pesisa answered them from "
              "the Torah, and they fled (<i>Sanhedrin</i> 91a).",
    "hundred": "A tenth of what the king demanded (v. 31).",
    "loanu": f"So the people kept silent before Ravshakeh: {he('והחרישו העם ולא ענו אתו דבר')} "
             "(<i>II Melachim</i> 18:36).",
    "chori": f"As Moshe left Pharaoh: {he('ויצא מעם פרעה בחרי אף')} (<i>Shemos</i> 11:8).",
    "esther": f"Fränkel tells it in the words of Megillas Esther: {he('יקר תפארת גדולתו')} (<i>Esther</i> 1:4); "
              f"{he('ויקצף המלך מאד וחמתו בערה בו')} (1:12).",
    "tryphon": "Josephus: Tryphon “fled from Dora to Apamia, where he was taken during the siege, and put to "
               "death, when he had reigned three years” (<i>Antiquities</i> 13.7.2).",
    "cendebeus": "Josephus: Antiochus, “by reason of his covetous and wicked disposition,” sent Cendebeus “to "
                 f"ravage Judea, and to seize Simon” (<i>Antiquities</i> 13.7.3). Fränkel’s {he('חבל הים')} is "
                 "the coast of the Pelishtim (<i>Tzefaniah</i> 2:5).",
    "yavneh": "Yavneh, whose wall Uzziyahu broke down (<i>II Divrei HaYamim</i> 26:6). After the Second Temple’s "
              f"destruction Rabban Yochanan ben Zakkai asked of Vespasian, {he('תן לי יבנה וחכמיה')}, “Give me "
              "Yavneh and its Sages” (<i>Gittin</i> 56b).",
    "kidron": "Not the brook Kidron by Jerusalem, but a town between Judea and the coast (16:10–11).",
}
