"""The content of the edition: phrase alignment, section introductions, footnotes and diagrams.

Footnote, introduction and END strings use a small HTML subset (<i>, <b> and the he() span), which
make_tex.py converts to LaTeX. The diagrams (TIMELINE, HEICHAL) are LaTeX: a tabular and a TikZ picture.
"""
import html


def E(s):
    return html.escape(s, quote=False)


def he(s):
    return f'<span lang="he" dir="rtl">{E(s)}</span>'


SECTIONS = [(1, 9), (10, 17), (18, 21), (22, 29), (30, 41), (42, 52), (53, 62)]

# Markup in the English column: «...» = Brenton's words (bold, verbatim); [..] = Frankel's Hebrew where the
# English has nothing; other plain text = explanation; {fn:key} = footnote; %H% = HASHEM in small caps.
INTROS = [
    "[The book opens with a rapid survey of how the Jews of Eretz Yisrael came under the rule of the Greek "
    "kings: Alexander’s conquests, the division of his empire, and the rise of Antiochus IV Epiphanes. It then "
    "turns to the Hellenizers of Jerusalem, the plunder of the Beis HaMikdash, the sack of the city and the "
    "building of the Akra, and Antiochus’s decrees against the Torah, which culminate in an idolatrous altar "
    "set upon the Altar.{fn:method}]",
    "[From the successors of Alexander comes the “wicked root,” Antiochus IV. The book lays the first blame "
    "not on the king but on Jews who sought to join the nations around them; the king merely granted their "
    "request.]",
    "[Antiochus turns first to Egypt. It is on his return from there that he will plunder the Sanctuary.]",
    "[Antiochus enters the Sanctuary and strips it of its vessels. The narrative then breaks into a lament "
    "(vv. 26–29).]",
    "[Two years later a royal officer comes to Jerusalem with words of peace, then falls upon the city. A "
    "fortified citadel is built in the City of David, and a second lament mourns the desolate Sanctuary "
    "(vv. 39–41).]",
    "[Antiochus now decrees against the observance of the Torah itself, on pain of death.]",
    "[The decrees reach their climax in Kislev of 167 BCE, when an idolatrous altar is set up upon the Altar "
    "of the Beis HaMikdash. The chapter closes with those who chose death over defilement.]",
]

A = {
    1: [("ויהי אחרי הכות", "«And it came to pass, after the triumph of»"),
        ("אלכסנדרוס מלך מקדוניא", "«Alexandros the Makedonian,» i.e., Alexander the Great, king of Macedon,{fn:alex}"),
        ("את דריוש מלך פרס,", "when he «had defeated Dareios king of the Persians and the Medes:»"),
        ("וימלוך תחתיו.", "[and he reigned in his stead].")],
    2: [("הוא אלכסנדרוס בן פוליפוס", "[He was Alexandros,] «son of Philippos,»"),
        ("אשר יצא מארץ כיתים,", "«who came out of the land of Khettiim,»{fn:kittim}"),
        ("וימלוך בארץ יון לראשונה.", "«who first reigned in Hellas,» i.e., Greece.")],
    3: [("ויוסף להלחם מלחמות רבות,", "«And He fought a lot of battles,»"),
        ("וילכד ערים בצורות,", "«and took almost all the strong holds,»"),
        ("ויך את מלכי הארץ לפי חרב.", "«and slew almost all the kings of the earth,» [by the sword].")],
    4: [("וילך הלוך ונסוע עד קצווי ארץ,", "«And went through to the ends of the earth,»{fn:tamid}"),
        ("וייקח שלל גויים רבים.", "«and took spoils of many nations,»")],
    5: [("ויהי כי נכבשו כל הארצות לפניו,", "«insomuch that the earth was quiet before him;»"),
        ("וירום לבו ויגבה מאוד.", "«whereupon he was exalted and his heart was lifted up.»{fn:heart}")],
    6: [("ויאסוף עוד חיל גדול,", "«And he gathered a mighty strong host»"),
        ("וימלוך על ממלכות רבות בארצותם לגוייהם,", "«and ruled over countries, and nations, and kings,»"),
        ("ויהיו לו למס עובד.", "«who became tributaries unto him.»{fn:mas}")],
    7: [("ויהי אחר הדברים האלה,", "«And after these things»"),
        ("וייפול למשכב ויחל.", "«he fell sick,»")],
    8: [("וירא כי קרבו ימיו למות,", "«and perceived that he should die.»{fn:karvu}"),
        ("ויקרא לכל שריו ועבדיו", "«Wherefore he called his servants, such as were honourable,»"),
        ("אשר גדלו אתו מנעוריו,", "«and had been brought up with him from his youth,»"),
        ("ויחלק להם את מלכותו בעודנו חי.", "«and parted his kingdom among them, while he was yet alive.»")],
    9: [("וימלוך אלכסנדרוס שתים עשרה שנה", "«So Alexander reigned twelve years,»{fn:twelve}"),
        ("וימות.", "«and then died.»")],
    10: [("ויהי אחרי מותו", "«And after his death»"),
         ("ויירשו שריו את כל מדינות מלכותו,", "«his servants bare rule» [over all the provinces of his kingdom],{fn:diadochi}"),
         ("וילכדו איש איש את ארצו.", "«every one in his place.»")],
    11: [("וישימו כתר מלכות בראשם,", "«they all put crowns upon themselves;»"),
         ("וימלכו הם וזרעם אחריהם ימים רבים,", "«so did their sons after them many years:»"),
         ("והרעות גברו מאוד בארץ.", "«and evils were multiplied in the earth.»")],
    12: [("מהם יצא שורש רע על הארץ,", "«And there came out of them a wicked root,» [upon the earth:]"),
         ("הוא אנטיוכוס המפואר", "«Antiochus surnamed Epiphanes,»{fn:epiphanes}"),
         ("בן־אנטיוכוס,", "«son of Antiochus the king,»"),
         ("אשר היה בן ערובה ברומא.", "«who had been an hostage at Rome,»")],
    13: [("ותהי ראשית מלכותו", "«and he reigned»"),
         ("בשנת שבע ושלושים ומאה למלכות יון.", "«in the hundred and thirty and seventh year of the kingdom of the Greeks.»{fn:era}")],
    14: [("ויהי בעת ההיא", "«In those days»"),
         ("ויצאו אנשים בני־בלייעל מקרב ישראל,", "«went there out of Israel wicked men,»{fn:belial}"),
         ("וידיחו את עם הארץ לאמור.", "«who persuaded many, saying,»")],
    15: [("הבה נכרתה ברית את הגויים אשר סביבותינו,", "«“Let us go and make a covenant with the heathen that are round about us:»"),
         ("כי מאז אשר סרנו מאחריהם", "«for since we departed from them»"),
         ("מצאונו צרות רבות ורעות.", "«we have had much sorrow.”»")],
    16: [("וייטב הדבר בעיני העם,", "«So this device pleased them well.»"),
         ("וישלחו מלאכים אל המלך,", "«Then certain of the people were so forward herein, that they went to the king,» [sending messengers to him,]"),
         ("ויצווה המלך בידם ללכת בדרכי הגויים ובחוקותיהם.", "«who gave them a license to do after the ordinances of the heathen,»")],
    17: [("ויקימו בית משחק בירושלים במשפט הגויים,", "«whereupon they built a place of exercise» — a gymnasium{fn:gym} — «at Jerusalem according to the customs of the heathen»"),
         ("ולא מלו עוד את בניהם,", "«and made themselves uncircumcised,»{fn:uncirc}"),
         ("ויעזבו את ברית הקודש ללכת בחקותם,", "«and forsook the holy covenant, and joined themselves to the heathen,»{fn:bilgah}"),
         ("ויתמכרו לעשות הרע בעיני ה׳.", "«and were sold to do mischief» [in the eyes of %H%].{fn:sold}")],
    18: [("ויהי כשבת אנטיוכוס בטח על כסא מלכותו,", "«Now when the kingdom was established before Antiochus,»"),
         ("וישאהו לבו לכבוש את ארץ מצרים", "«he thought to reign over Egypt»"),
         ("ולהשתרר על שתי הממלכות.", "«that he might have the dominion of two realms.»")],
    19: [("ויקום וילך ארצה מצרים,", "«Wherefore he entered into Egypt»"),
         ("ואת עמו לקח עמו,", "[taking his people with him,]"),
         ("ויהי לו רכב ופרשים ושנהבים ואוניות,", "«with chariots, and elephants,»{fn:elephants} «and horsemen, and a great navy,»"),
         ("מחנה כבד מאוד.", "«with a great multitude,»")],
    20: [("וילחם את תלמי מלך מצרים.", "«and made war against Ptolemee king of Egypt:»{fn:ptolemy}"),
         ("ויירא תלמי מפניו וינוס,", "«but Ptolemee was afraid of him, and fled;»"),
         ("והעם נפלו חללים חללים.", "«and many were wounded to death.»")],
    21: [("וילכוד כל עיר מבצר במצרים,", "«Thus they got the strong cities in the land of Egypt»"),
         ("ויבוז שלל רב מאוד.", "«and he took the spoils thereof.»")],
    22: [("ויהי אחרי שובו מהכות את מצרים,", "«And after that Antiochus had smitten Egypt, he returned again»{fn:dan28}"),
         ("בשנת שלוש וארבעים ומאה,", "«in the hundred forty and third year,»{fn:y143}"),
         ("ויעל על ישראל למלחמה,", "«and went up against Israel»"),
         ("ויבוא בחיל כבד ועצום ירושלימה.", "«and Jerusalem with a great multitude,»")],
    23: [("ויבוא בעזות מצח אל הקודש פנימה,", "«And entered proudly into the sanctuary,»"),
         ("ויקח את מזבח הזהב", "«and took away the golden altar,»{fn:heichal}"),
         ("ואת המנורה ואת כל כליה,", "«and the candlestick of light, and all the vessels thereof,»"),
         ("ואת שולחן הפנים ואת קערותיו ואת כפותיו,", "«And the table of the shewbread, and the pouring vessels, and the vials,»"),
         ("ואת המזרקות", "«and the censers of gold,»"),
         ("ואת פרוכת המסך", "«and the veil,»"),
         ("ואת הכותרות,", "«and the crown,»"),
         ("וכל עדי הזהב אשר לפני ההיכל,", "«and the golden ornaments that were before the temple,»"),
         ("ויקצץ אותם.", "«all which he pulled off.»")],
    24: [("וייקח גם את הכסף ואת הזהב", "«He took also the silver and the gold,»"),
         ("וכל כלי חמדה", "«and the precious vessels:»"),
         ("וכל אוצר טמון אשר מצא,", "«also he took the hidden treasures which he found.»{fn:treasure}"),
         ("וייקחם ויעבירם אל ארצו.", "«And when he had taken all away, he went into his own land,»")],
    25: [("ויך מכה רבה בעם,", "«having made a great massacre,»"),
         ("וידבר אליהם בגאווה ובוז.", "«and spoken very proudly.»")],
    26: [("ויהי אבל גדול לישראל", "«Therefore there was a great mourning in Israel,»{fn:dirge}"),
         ("בכל מושבותם.", "«in every place where they were,»")],
    27: [("שרים וזקנים נאנחו,", "«so that the princes and elders mourned,»"),
         ("בחורים ובתולות אומללו,", "«the virgins and young men were made feeble,»"),
         ("ופני נשים יפות חמרמרו.", "«and the beauty of women was changed.»")],
    28: [("חתן וכלה בחופתם ספדו ויילילו", "«Every bridegroom took up lamentation, and she that sat in the marriage chamber was in heaviness,»")],
    29: [("אבלה נבלה הארץ על יושביה,", "«and the land also was moved for the inhabitants thereof,»{fn:avlah}"),
         ("ובכל בית יעקב תאניה ואנייה.", "«and all the house of Jacob was covered with confusion.»")],
    30: [("ויהי מקץ שנתיים ימים,", "«And after two years fully expired»"),
         ("וישלח המלך את שר המסים על ערי יהודה,", "«the king sent his chief collector of tribute unto the cities of Juda,»{fn:mysarch}"),
         ("ויעל בעם כבד ירושלימה.", "«who came unto Jerusalem with a great multitude,»")],
    31: [("וידבר אתם טובות,", "«And spake peaceable words unto them,»"),
         ("אך תוך ומרמה היו בלבבו.", "«but all was deceit:»{fn:deceit}")],
    32: [("כי כאשר האמינו לחלקת שפתיו,", "«for when they had given him credence,»"),
         ("ויאספוהו העירה,", "[and had brought him into the city,]"),
         ("וייפול עליה באגרוף רשע,", "«he fell suddenly upon the city, and smote it very sore,»"),
         ("ויהרוג עם רב מישראל.", "«and destroyed much people of Israel.»")],
    33: [("ויבוז את העיר,", "«And when he had taken the spoils of the city,»"),
         ("ויצת אש בקרבה,", "«he set it on fire,»"),
         ("ויהרוס את הבתים ואת החומות מסביב.", "«and pulled down the houses and walls thereof on every side.»")],
    34: [("וייקח את הנשים ואת הטף ויוליכם בשבי,", "«But the women and children took they captive,»"),
         ("וינהג את מקניהם.", "«and possessed the cattle.»")],
    35: [("ויבצר את עיר דוד", "«Then builded they the city of David»"),
         ("בחומות גבוהות ומגדלים,", "«with a great and strong wall, and with mighty towers,»"),
         ("ותהי להם למצודה.", "«and made it a strong hold for them.»{fn:akra}")],
    36: [("וישכן אנשי בלייעל בקרבה,", "«And they put therein a sinful nation, wicked men,»"),
         ("ויתחזקו בה,", "«and fortified themselves therein.»"),
         ("ויצברו בה אוכל ונשק", "«They stored it also with armour and victuals,»"),
         ("וכל רכוש ירושלים העבירו שמה.", "«and when they had gathered together the spoils of Jerusalem, they laid them up there,»")],
    37: [("ויארבו מעל המצודה למקדש ה׳,", "«For it was a place to lie in wait against the sanctuary,» [of %H%;]"),
         ("וישפכו דם נקי סביבותיו ויחללוהו,", "«Thus they shed innocent blood on every side of the sanctuary, and defiled it:»{fn:breaches}"),
         ("ותהי לשטן ולמוקש לישראל ימים רבים.", "«and so they became a sore snare:» «and an evil adversary to Israel» [for many days].")],
    38: [("וינוס כל אזרח בישראל מירושלים,", "«Insomuch that the inhabitants of Jerusalem fled because of them:»"),
         ("וזרים ישבו תחתם.", "«whereupon the city was made an habitation of strangers,»"),
         ("ותהי העיר זרה לזרעה,", "«and became strange to those that were born in her;»"),
         ("ותקיא את בניה.", "«and her own children left her.»{fn:vomit}")],
    39: [("מקדשה היה לשמה,", "«Her sanctuary was laid waste like a wilderness,»"),
         ("ומועדיה נהפכו לאבל.", "«her feasts were turned into mourning,»{fn:amos}")],
    40: [("שבתו שבתותיה", "«her sabbaths into reproach»"),
         ("וכל כבודה לאין,", "«her honour into contempt.»")],
    41: [("ותרב חרפתה וקלונה", "«As had been her glory, so was her dishonour increased,»"),
         ("מתפארתה והדריה.", "«and her excellency was turned into mourning.»")],
    42: [("ויכתוב המלך אנטיוכוס אל כל מדינות מלכותו לאמור:", "«Moreover king Antiochus wrote to his whole kingdom,»"),
         ("אך תורה אחת וחוקה אחת לכל יושבי ארצנו.", "«that all should be one people,»{fn:onelaw}")],
    43: [("ויעזבו כל עמי הארץ את חוקותיהם", "«And every one should leave his laws:»"),
         ("ויעשו כאשר ציוה אותם המלך.", "«so all the heathen agreed according to the commandment of the king.»")],
    44: [("ויאותו גם רבים מבני ישראל", "«Yea, many also of the Israelites consented to his religion,»"),
         ("ויזבחו לאלילים", "«and sacrificed unto idols,»"),
         ("ויחללו את השבת.", "«and profaned the sabbath.»")],
    45: [("וישלח המלך ספרים ביד הרצים", "«For the king had sent letters by messengers»{fn:decrees}"),
         ("אל ירושלים ולכל ערי יהודה,", "«unto Jerusalem and the cities of Juda»"),
         ("ויצוום ללכת בדרכי גויי הארץ.", "«that they should follow the strange laws of the land,»")],
    46: [("לבלתי הקריב עוד עולה ומנחה בקודש,", "«And forbid burnt offerings, and sacrifice,»"),
         ("ולבלתי הסך נסך לה׳,", "«and drink offerings,» [poured to %H%,] «in the temple;»"),
         ("ולהפר את השבתות ואת המועדים.", "«and that they should profane the sabbaths and festival days:»")],
    47: [("לחלל את המקדש ואת הכוהנים,", "«And pollute the sanctuary and holy people:» the Kohanim;"),
         ("ולהקים במות ובתים לאלילים,", "«Set up altars, and groves, and chapels of idols,»"),
         ("ולהקריב בשר חזיר וכל בהמה טמאה.", "«and sacrifice swine’s flesh, and unclean beasts:»")],
    48: [("ויצווה לבלתי המול להם כל זכר,", "«That they should also leave their children uncircumcised,»"),
         ("ולשקץ את נפשותם בכל דבר פיגול,", "«and make their souls abominable with all manner of uncleanness and profanation:»{fn:piggul}"),
         ("להעבירם מחוקות אלוהים", "«To the end they might forget the law,»{fn:hanissim}"),
         ("ולשנות את דרכם.", "«and change all the ordinances.»")],
    49: [("וכל איש אשר ימרה את פי המלך —", "«And whosoever would not do according to the commandment of the king,»"),
         ("מות יומת.", "«he said, he should die.»")],
    50: [("אלה הדברים אשר העביר בכל מדינות מלכותו,", "«In the selfsame manner wrote he to his whole kingdom,»"),
         ("ויפקד פקידים על הארץ לעשותם.", "«and appointed overseers over all the people,»{fn:overseers}"),
         ("וישלח לכל ערי יהודה, ויצוום לזבוח זבח.", "«commanding the cities of Juda to sacrifice, city by city.»")],
    51: [("וייסוגו רבים ממצות ה׳ וייצמדו לגויים,", "«Then many of the people were gathered unto them, to wit every one that forsook the law;»"),
         ("ותשחת כל הארץ לפניהם.", "«and so they committed evils in the land;»")],
    52: [("ויהי הם נוגשים את העם,", "«And drove the Israelites»"),
         ("ויתחבאו במערות", "«into secret places,» [into caves,]"),
         ("ובכל מקום אשר מצאו שם מפלט.", "«even wheresoever they could flee for succour.»")],
    53: [("ויהי בשנת מאה וארבעים וחמש,", "«Now» «in the hundred forty and fifth year,»"),
         ("בחמשה עשר יום לחודש כסלו,", "on «the fifteenth day of the month Casleu,»{fn:kislev15}"),
         ("ויקימו שיקוץ משומם על מזבח ה׳,", "«they set up the abomination of desolation upon the altar,» [of %H%,]{fn:abom}"),
         ("ויבנו במות בכל ערי יהודה מסביב.", "«and builded idol altars throughout the cities of Juda on every side;»")],
    54: [("ויזבחו ויקטרו בחוצות העיר ולפני פתחי ביתם,", "«And burnt incense at the doors of their houses, and in the streets.»"),
         ("ויקרעו את ספרי תורת ה׳ לקרעים,", "«And when they had rent in pieces the books of the law which they found,»"),
         ("וישרפו אותם באש.", "«they burnt them with fire.»")],
    55: [("וכל אשר נמצא אתו ספר ברית ה׳,", "«And whosoever was found with any the book of the testament,»"),
         ("וכל השומר את פי ה׳,", "«or if any committed to the law,»"),
         ("היכו לפי חרב כאשר ציוה המלך.", "«the king’s commandment was, that they should put him to death.»")],
    56: [("כמשפט הזה עשו לבני ישראל", "«Thus did they by their authority unto the Israelites»"),
         ("מדי חודש בחודשו", "«every month,»"),
         ("בהיקבץ העם אל הערים.", "«to as many as were found in the cities.»")],
    57: [("ובחמישה ועשרים יום לחודש", "«Now the five and twentieth day of the month»{fn:kislev25}"),
         ("זבחו את זבחיהם על הבמה", "«they did sacrifice upon the idol altar,»"),
         ("אשר הקימו נוכח מזבח ה׳.", "«which was upon the altar of God.»")],
    58: [("והנשים אשר מלו את בניהן הומתו על פי המלך.", "«At which time according to the commandment they put to death certain women, that had caused their children to be circumcised.»{fn:women}")],
    59: [("את העוללים תלו בצווארם,", "«And they hanged the infants about their necks,»"),
         ("ואת המלים אותם הרגו בחרב", "«and slew them that had circumcised them.»"),
         ("ויבוזו את בתיהם.", "«and rifled their houses,»")],
    60: [("ורבים מבני ישראל דבקו בתורת ה׳", "«Howbeit many in Israel were fully resolved and confirmed in themselves»"),
         ("ויישמרו מאכול כל דבר טמא.", "«not to eat any unclean thing.»{fn:martyrs}")],
    61: [("ויבחרו את המוות", "«Wherefore» [they chose] «the rather to die,»"),
         ("משקץ את נפשותם,", "«that they might not be defiled with meats,»"),
         ("ומחלל את ברית ה׳,", "«and that they might not profane the holy covenant:»"),
         ("וימותו.", "«so then they died»")],
    62: [("ויהי קצף גדול על כל ישראל.", "«And there was very great wrath upon Israel.»{fn:wrath}")],
}

TIMELINE = r"""\fnfig{THE SELEUCID ERA IN THIS CHAPTER}{%
\setlength\tabcolsep{2pt}\renewcommand\arraystretch{1.15}%
\begin{tabular}{@{}p{0.28in}p{0.42in}>{\raggedright\arraybackslash}p{1.42in}@{}}
\textbf{Year}&\textbf{BCE}&\textbf{Event}\\\hline
1&312/311&The era begins\\\hline
137&175&Antiochus IV becomes king (v.~13)\\\hline
143&169&The Sanctuary plundered (v.~22)\\\hline
145&167&Idol altar set on the Altar, 15 Kislev (v.~53)\\\hline
148&164&The Altar rededicated, 25 Kislev (4:51)
\end{tabular}}{}"""

# Plan of the Heichal at 3 units per amah: Kodesh HaKodashim 20x20, Heichal 40x20, west at left, north up.
# y runs downward.
HEICHAL = r"""\fnfig{THE HEICHAL}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round]
\fill[black!10] (20,35) rectangle (80,95);
\draw[line width=1.1pt] (20,35) rectangle (80,95);
\draw[line width=1.1pt] (80,35)--(200,35) (80,95)--(200,95) (200,35)--(200,55) (200,75)--(200,95);
\draw[line width=.5pt,dash pattern=on 2pt off 1.4pt] (77.5,35)--(77.5,95) (82.5,35)--(82.5,95);
\begin{scope}[font=\fontsize{4.7}{5}\selectfont]\node[anchor=base] at (49,62) {KODESH}; \node[anchor=base] at (49,70) {HAKODASHIM};\end{scope}
\node[anchor=base] at (81,110) {PAROCHES}; \node[anchor=base] at (81,118) {(two curtains)};
\draw[line width=.4pt] (81,103)--(81,97);
\draw[line width=.7pt,fill=white] (118,42) rectangle (136,50); \node[anchor=base west] at (140,49) {TABLE};
\draw[line width=.8pt] (127,89)--(127,77) (120,78) .. controls (120,84) .. (127,84) .. controls (134,84) .. (134,78)
  (123,78) .. controls (123,82) .. (127,82) .. controls (131,82) .. (131,78);
\node[anchor=base west] at (138,87) {MENORAH};
\draw[line width=.7pt,fill=white] (150,60) rectangle (160,70);
\node[anchor=base west] at (164,64) {GOLDEN}; \node[anchor=base west] at (164,72) {ALTAR};
\node[anchor=base west] at (208,63) {EAST}; \node[anchor=base west] at (208,71) {(entrance)};
\draw[line width=.7pt,-{Stealth[length=3pt]}] (235,30)--(235,12); \node[anchor=base] at (235,38) {N};
\end{tikzpicture}}{Positions approximate. The furnishings taken by Antiochus (v.~23).}"""

FN = {
    "method": "The Hebrew text is that of Yitzchak Seckel Fränkel’s translation of the Apocrypha, "
              "<i>Kesuvim Acharonim</i> (Leipzig, 1830); the English is “Brenton’s Septuagint — updated,” as "
              "published by Sefaria. The original Hebrew of I Maccabees is lost, and both are translations of the "
              "Greek, so they do not always agree. In the elucidation, words in <b>bold</b> are the English "
              "version, at times rearranged to follow the order of the Hebrew; words in brackets render Fränkel’s "
              "Hebrew where the English has no counterpart; other words in regular type are explanatory. The "
              "notes, introductions and diagrams were written for this edition. Verse numbers, here and in "
              "references to other chapters of I Maccabees, follow Sefaria’s text; most English Bibles divide "
              "this chapter into 64 verses.",
    "alex": "Alexander the Great (356–323 BCE). His victory over Darius III at Gaugamela in 331 BCE ended the "
            "Persian Empire, under which the Jews had lived since the return from Babylon. The Talmud relates that "
            "when the Cutheans had obtained his leave to destroy the Beis HaMikdash, Shimon HaTzaddik went out to "
            "meet him dressed in the priestly garments. Alexander stepped down from his chariot and bowed before "
            f"him, explaining, {he('דמות דיוקנו של זה מנצחת לפני בבית מלחמתי')}, “the likeness of this man’s "
            "image leads me to victory in my battles” (<i>Yoma</i> 69a). Josephus tells the story of the Kohen "
            "Gadol Jaddua (<i>Antiquities</i> 11.8.5).",
    "kittim": f"{he('כתים')}, <i>Kittim,</i> named for Kition on Cyprus. Scripture extends the name to the peoples "
              f"of the western sea ({he('וצים מיד כתים')}, <i>Bamidbar</i> 24:24). In <i>Daniel</i> 11:30 Rashi "
              f"explains {he('כתים')} as the Romans, and historians read that verse’s “ships of Kittim” as the "
              "Roman fleet that would force Antiochus out of Egypt (see note {ref:ptolemy}); this book uses the "
              "name for Macedon.",
    "tamid": "The Talmud tells that at the gate of Gan Eden Alexander demanded a gift, and was given an eyeball "
             "that outweighed all his gold and silver until it was covered with a little earth: the eye of man is "
             "never satisfied (<i>Tamid</i> 32b, citing <i>Mishlei</i> 27:20).",
    "heart": f"{he('וירום לבו ויגבה')} — Fränkel uses Scripture’s language for the pride that precedes a fall: "
             f"{he('ורם לבבך')} (<i>Devarim</i> 8:14), and, of King Uzziah, {he('גבה לבו עד להשחית')} "
             "(<i>II Divrei HaYamim</i> 26:16).",
    "mas": f"{he('למס עובד')}, lit., <i>a laboring tribute,</i> the phrase of <i>Bereishis</i> 49:15 and "
           "<i>Yehoshua</i> 16:10.",
    "karvu": f"{he('וירא כי קרבו ימיו למות')} echoes the deathbed scenes of Yaakov (<i>Bereishis</i> 47:29) and of "
             f"David (<i>I Melachim</i> 2:1). Fränkel’s {he('וייפול למשכב')} in the preceding verse is taken from "
             "<i>Shemos</i> 21:18.",
    "twelve": "336–323 BCE; he died in Babylon at thirty-two. <i>Seder Olam</i> (ch. 30) also gives him twelve "
              "years, and identifies him with the great horn of Daniel’s he-goat, “the first king” of Greece, "
              "broken at the height of its strength (<i>Daniel</i> 8:8, 21).",
    "diadochi": "The <i>Diadochi</i> (“successors”), Alexander’s generals, divided his empire among themselves. "
                "Josephus, who says that this happened only after his death, names Antigonus in Asia, Seleucus in "
                "Babylon, Lysimachus at the Hellespont, Cassander in Macedonia and Ptolemy in Egypt "
                "(<i>Antiquities</i> 12.1.1). Daniel had foreseen it: "
                f"{he('תשבר מלכותו ותחץ לארבע רוחות השמים ולא לאחריתו')}, “his kingdom shall be broken, and "
                "shall be divided toward the four winds of heaven, but not to his posterity” (<i>Daniel</i> 11:4). "
                "Eretz Yisrael fell first to the Ptolemies of Egypt and, about 200 BCE, to the Seleucids of Syria.",
    "epiphanes": f"Antiochus IV (reigned 175–164 BCE). <i>Epiphanes</i> means “[god] manifest”; his critics "
                 f"punned <i>Epimanes,</i> “the madman” (Polybius). Fränkel renders it {he('המפואר')}, “the "
                 "glorified.” He had been held in Rome as a hostage under the Peace of Apamea (188 BCE), which "
                 "ended his father Antiochus III’s war with Rome.",
    "era": "The book dates by the Seleucid era, which began in 312/311 BCE; year 137 is 175 BCE. Jewish "
           "documents were dated by this era for many centuries: "
           f"{he('בגולה אין מונין אלא למלכי יונים בלבד')}, “in the Diaspora one counts only by the Greek kings” "
           f"(<i>Avodah Zarah</i> 10a). Later generations called it {he('מנין שטרות')}, the “count of "
           "documents.” The Talmud there reckons that the Greeks ruled for 180 years while the Temple stood (9a). "
           "See the chart.",
    "belial": "Fränkel casts this verse in the words of <i>Devarim</i> 13:14, the law of the city led astray into "
              f"idolatry: {he('יצאו אנשים בני בליעל מקרבך וידיחו את ישבי עירם לאמר')}. The Hellenizers are thus "
              f"branded as {he('מדיחים')}, those who lead the people astray.",
    "gym": f"Greek <i>gymnasion,</i> Fränkel’s {he('בית משחק')}. It was built under the Hellenizing Kohen Gadol "
           "Jason, who had bought the office from Antiochus and set the gymnasium right below the citadel "
           "(<i>II Maccabees</i> 4:7–12). His Hebrew name was Yeshua (Josephus, <i>Antiquities</i> 12.5.1).",
    "uncirc": "The Greek says they “made themselves foreskins”: since athletes exercised unclothed, Hellenizers "
              "surgically disguised their circumcision. Josephus, too, says that they hid it so as to pass for "
              "Greeks when unclothed (<i>Antiquities</i> 12.5.1). Fränkel’s Hebrew says instead that they no longer "
              f"circumcised their sons: {he('ולא מלו עוד את בניהם')}.",
    "bilgah": "Among those who forsook the covenant the Sages record Miriam, of the priestly family of Bilgah, who "
              "abandoned her faith and married an officer of the Greek kings. When the Greeks entered the Heichal "
              f"she kicked the Altar with her sandal, crying, {he('לוקוס לוקוס')}, “<i>Lukos, lukos</i> [Wolf, "
              "wolf]! How long will you consume the wealth of Israel, yet not stand by them in their time of "
              "distress?” When the Sages heard of it, they penalized her family’s priestly watch for all time "
              "(<i>Succah</i> 56b; Mishnah <i>Succah</i> 5:8).",
    "sold": f"{he('ויתמכרו לעשות הרע בעיני ה׳')} is the language of <i>II Melachim</i> 17:17; cf. "
            "<i>I Melachim</i> 21:20, said of Ahab.",
    "elephants": f"Fränkel writes {he('שנהבים')}, the word <i>I Melachim</i> 10:22 uses for ivory, which Targum "
                 f"Yonasan there renders {he('שן דפיל')}, “elephant’s tooth” (cited by Rashi and Radak).",
    "ptolemy": "Ptolemy VI Philometor, Antiochus’s nephew, in the Sixth Syrian War (170–168 BCE). A second "
               "campaign ended when the Roman envoy Popilius Laenas drew a circle in the sand around Antiochus and "
               "demanded his answer before he stepped out of it. This is not King Talmai of the Talmud, at whose "
               "command seventy-two elders translated the Torah into Greek (<i>Megillah</i> 9a); that was Ptolemy "
               "II, about a century earlier.",
    "dan28": "Historians read <i>Daniel</i> 11:25–28 as this campaign: the king of the north stirs up his army "
             "against the king of the south, and then "
             f"{he('וישב ארצו ברכוש גדול ולבבו על ברית קדש')}, “he shall return to his land with great "
             "substance, and his heart shall be against the holy covenant” (11:28). Rashi reads the passage as "
             "Rome.",
    "y143": "169 BCE. Josephus says that the king’s partisans opened the gates to him (<i>Antiquities</i> "
            "12.5.3); according to <i>II Maccabees</i> 5:15, the Kohen Gadol Menelaus himself guided him into the "
            "Sanctuary.",
    "heichal": "The furnishings of the Heichal: the golden Altar of incense, the Menorah and the Table of the "
               "showbread (<i>Shemos</i> 25:23–40; 30:1–10). The Talmud’s account of Chanukah begins with this "
               f"desecration: {he('כשנכנסו יוונים להיכל טמאו כל השמנים שבהיכל')}, “when the Greeks entered the "
               "Heichal, they defiled all the oils in the Heichal” (<i>Shabbos</i> 21b). See the diagram.",
    "treasure": "<i>II Maccabees</i> 5:21 puts the plunder at 1,800 talents. Josephus places the stripping of the "
                "Sanctuary two years later, on the king’s second visit (compare vv. 30–33), and says that he was "
                "“led by his covetous inclination” (<i>Antiquities</i> 12.5.4). Answering the slanders of Apion, he "
                "adds that the king robbed the Temple because he needed money (<i>Against Apion</i> 2.8).",
    "dirge": "The narrative breaks here into a lament in biblical parallelism (vv. 26–29), which Fränkel weaves "
             f"out of Scriptural phrases: {he('אומללו')} (<i>Eichah</i> 2:8), {he('חמרמרו')} (<i>Iyov</i> 16:16), "
             f"and the bridegroom and bride of <i>Yoel</i> 2:16.",
    "avlah": f"{he('אבלה נבלה הארץ')} is <i>Yeshayahu</i> 24:4; {he('תאניה ואניה')}, <i>Eichah</i> 2:5.",
    "mysarch": "<i>II Maccabees</i> 5:24 names him: Apollonius, the <i>Mysarch,</i> commander of the king’s "
               "Mysian mercenaries. Many scholars suggest that the lost Hebrew original read "
               f"{he('שר המסים')}, which can be vocalized <i>sar ha-Musim,</i> “chief of the Mysians,” or "
               "<i>sar ha-missim,</i> “chief of tribute”; the Greek translator chose the latter. Fränkel, working "
               "back from the Greek, arrives at the same consonants.",
    "deceit": f"{he('תוך ומרמה')} is <i>Tehillim</i> 55:12; {he('וידבר אתם טובות')} recalls <i>Yirmiyahu</i> "
              f"12:6, {he('אל תאמן בם כי ידברו אליך טובות')}. According to <i>II Maccabees</i> 5:25–26, he "
              "waited for the Sabbath, when the Jews would not fight, before he struck.",
    "akra": "The Akra. Josephus describes it as a citadel in the lower city, high enough to overlook the Temple, "
            "walled and towered, and held by a Macedonian garrison and by the lawless among the Jews "
            "(<i>Antiquities</i> 12.5.4). It held out for a quarter century, until Shimon the Hasmonean took it in "
            "the year 171 [141 BCE] (13:50–53). <i>Megillas Taanis</i> makes that day a festival: "
            f"{he('בעשרין ותלתא ביה נפקו בני חקרא מירושלם')}, “On the twenty-third of [Iyar] the men of the "
            "Akra went out of Jerusalem.”",
    "breaches": "The Mishnah records thirteen breaches that “the kings of Greece” made in the <i>soreg,</i> the "
                "low lattice fence that ringed the inner precincts of the Temple Mount; when they were closed, the "
                "Sages instituted thirteen prostrations, one opposite each (<i>Middos</i> 2:3). The Rambam counts "
                f"this among the Greek outrages: {he('ונכנסו להיכל ופרצו בו פרצות וטמאו הטהרות')}, “they "
                "entered the Heichal, made breaches in it, and defiled what was pure” (<i>Hilchos Chanukah</i> 3:1).",
    "vomit": f"Fränkel’s Hebrew is starker: {he('ותקיא את בניה')}, “it vomited out its children,” the language "
             "with which the Torah warns that the Land expels a sinful people (<i>Vayikra</i> 18:25–28).",
    "amos": f"From <i>Amos</i> 8:10, {he('והפכתי חגיכם לאבל')}, quoted almost word for word in the Greek as "
            "well. Chapter 4 will reverse it: at the rededication “there was very great gladness among the "
            "people” (4:56).",
    "onelaw": f"The Hebrew reads {he('אך תורה אחת וחוקה אחת')}, “only one law and one statute,” an ironic "
              f"inversion of the Torah’s own formula, {he('תורה אחת ומשפט אחד')} (<i>Bamidbar</i> 15:16; cf. "
              "9:14). Historians find no evidence of such an empire-wide decree; the persecution seems to have "
              "fallen on Judea alone. The Samaritans, Josephus relates, petitioned the king to exempt them as no "
              "kin of the Jews, and to name their temple on Mount Gerizim for Zeus (<i>Antiquities</i> 12.5.5; cf. "
              "<i>II Maccabees</i> 6:2).",
    "decrees": "The decrees strike at each pillar of Jewish life in turn: the Temple service, Shabbos and the "
               "festivals, <i>bris milah,</i> and the dietary laws. The Sages remembered others: the Greek kingdom "
               "forbade the mention of the Name of Heaven (<i>Rosh Hashanah</i> 18b), and commanded, "
               f"{he('כתבו על קרן השור שאין לכם חלק באלהי ישראל')}, “Write on the horn of the ox that you have no "
               "portion in the God of Israel” (<i>Bereishis Rabbah</i> 2:4).",
    "hanissim": "The two aims named here, that Israel forget the Torah and be turned from its statutes, are those "
                "of <i>Al HaNissim,</i> the thanksgiving said on Chanukah: the wicked kingdom of Greece rose "
                f"against Israel {he('להשכיחם תורתך ולהעבירם מחקי רצונך')}, “to make them forget Your Torah and "
                "to turn them from the statutes of Your will.” Fränkel’s wording is close to the prayer’s.",
    "piggul": f"{he('דבר פיגול')}; cf. <i>Yeshayahu</i> 65:4, where {he('פגלים')} appears beside "
              f"{he('האכלים בשר החזיר')}, “those who eat the flesh of swine.”",
    "overseers": "In chapter 2 the king’s officers come to Modein (2:14), where Mattathias refuses to sacrifice "
                 "and begins the revolt.",
    "kislev15": "Kislev of 167 BCE.",
    "abom": f"{he('שיקוץ משומם')} is the phrase of <i>Daniel</i> 11:31 (cf. 9:27; 12:11), generally understood "
            "as a bitter pun on the name of the Syrian god <i>Baal Shamem,</i> “Lord of Heaven,” whose altar was "
            "erected upon the Altar. <i>II Maccabees</i> 6:2 says that the Temple was renamed for Olympian Zeus.",
    "kislev25": "Exactly three years later, on 25 Kislev of the year 148 [164 BCE], Yehudah and his brothers "
                "purified the Sanctuary and dedicated a new Altar, on the very day on which the gentiles had "
                "defiled it (4:51–54): the origin of Chanukah. The stones of the defiled Altar were stored away "
                "(4:44–45); the Mishnah places them in a chamber of the Beis HaMoked, "
                f"{he('בה גנזו בני חשמונאי את אבני המזבח ששקצום מלכי יון')}, “in which the Hasmoneans stored away "
                "the stones of the Altar that the kings of Greece had defiled” (<i>Middos</i> 1:6).",
    "women": "<i>II Maccabees</i> 6:10 tells of two such mothers, who were paraded about the city with their "
             "infants at their breasts and then thrown from the wall.",
    "martyrs": "Their stories are told at length in <i>II Maccabees</i>: the aged scribe Eleazar (6:18–31), and "
               "the mother and her seven sons (ch. 7). The Talmud tells of a mother and seven sons who would not bow "
               "to an idol, but sets the story under the Roman emperor (<i>Gittin</i> 57b; <i>Eichah Rabbah</i> "
               "1:50 calls her Miriam bas Nachtom).",
    "wrath": f"Fränkel closes with the words of <i>II Melachim</i> 3:27, {he('ויהי קצף גדול על ישראל')}. "
             "Whose wrath, the verse does not say; <i>II Maccabees</i> 6:12–16 presents the persecution as "
             "chastisement meant to discipline the nation, not to destroy it.",
}

END = ("<b>Sources.</b> Hebrew text: Y. S. Fränkel, <i>Kesuvim Acharonim</i> (Leipzig, 1830), public domain; "
       "digitized by Da’at and published by Sefaria. English text: “Brenton’s Septuagint — updated,” Sefaria "
       "(sefaria.org), licensed CC BY-SA and reproduced here under the same license. Both were taken from "
       "Sefaria’s public text export. The elucidation, footnotes and diagrams were prepared for this edition. "
       "Quotations from the Talmud, Midrash, Josephus and other works were checked against the texts published "
       "by Sefaria, and the Greek of I and II Maccabees against Rahlfs’s Septuagint.")

# Diagrams shown with a footnote (by its key). The page filler may move a diagram to a later page.
FIGS = {"era": TIMELINE, "heichal": HEICHAL}
