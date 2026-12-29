"""Build an elucidated Hebrew/English page layout of I Maccabees 1 (HTML, paginated in the browser).

usage: python -I build.py [en.json] [he.json] [out.html]
defaults: data/en.json data/he.json build/index.html
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
args = sys.argv[1:]
en_path = args[0] if len(args) > 0 else ROOT / "data" / "en.json"
he_path = args[1] if len(args) > 1 else ROOT / "data" / "he.json"
out_path = pathlib.Path(args[2]) if len(args) > 2 else ROOT / "build" / "index.html"
out_path.parent.mkdir(parents=True, exist_ok=True)


def load(p):
    return json.load(open(p, encoding="utf-8"))["text"][0]


def clean_en(s):
    return re.sub(r"\s+", " ", s).strip()


def clean_he(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"(?<=[\u05d0-\u05ea])-(?=[\u05d0-\u05ea])", "\u05be", s)  # hyphen -> maqaf
    s = re.sub(r"(?<=[\u05d0-\u05ea])'", "\u05f3", s)  # apostrophe -> geresh
    return s.replace(" - ", " \u2014 ")


EN = [clean_en(v) for v in load(en_path)]
HE = [clean_he(v) for v in load(he_path)]
assert len(EN) == len(HE) == 62


def E(s):
    return html.escape(s, quote=False)


def gem(n):
    ones, tens = "אבגדהוזחט", "יכלמנסעפצ"
    if n in (15, 16):
        return {15: "טו", 16: "טז"}[n]
    s = ""
    if n >= 10:
        s += tens[n // 10 - 1]
        n %= 10
    if n:
        s += ones[n - 1]
    return s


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
    4: [("וילך הלוך ונסוע עד קצווי ארץ,", "«And went through to the ends of the earth,»"),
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
         ("ויעזבו את ברית הקודש ללכת בחקותם,", "«and forsook the holy covenant, and joined themselves to the heathen,»"),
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
    22: [("ויהי אחרי שובו מהכות את מצרים,", "«And after that Antiochus had smitten Egypt, he returned again»"),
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
         ("וכל אוצר טמון אשר מצא,", "«also he took the hidden treasures which he found.»"),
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
         ("וישפכו דם נקי סביבותיו ויחללוהו,", "«Thus they shed innocent blood on every side of the sanctuary, and defiled it:»"),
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
         ("להעבירם מחוקות אלוהים", "«To the end they might forget the law,»"),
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

TIMELINE = (
    '<figure class="fig"><h5>THE SELEUCID ERA IN THIS CHAPTER</h5><ul class="tl">'
    "<li><span>Year</span><span>BCE</span><span>Event</span></li>"
    "<li><span>1</span><span>312/311</span><span>The era begins</span></li>"
    "<li><span>137</span><span>175</span><span>Antiochus IV becomes king (v. 13)</span></li>"
    "<li><span>143</span><span>169</span><span>The Sanctuary plundered (v. 22)</span></li>"
    "<li><span>145</span><span>167</span><span>Idol altar set on the Altar, 15 Kislev (v. 53)</span></li>"
    "<li><span>148</span><span>164</span><span>The Altar rededicated, 25 Kislev (4:52)</span></li>"
    "</ul></figure>"
)

# Heichal plan at 3px per amah: Kodesh HaKodashim 20x20, Heichal 40x20, west at left, north at top.
HEICHAL = (
    '<figure class="fig"><h5>THE HEICHAL</h5>'
    '<svg viewBox="0 0 250 150" xmlns="http://www.w3.org/2000/svg" font-family="STIX Two Text, serif" font-size="7">'
    '<rect x="20" y="35" width="60" height="60" fill="#e9e9e9" stroke="#111" stroke-width="1.4"/>'
    '<path d="M80 35 H200 M80 95 H200 M200 35 V55 M200 75 V95" fill="none" stroke="#111" stroke-width="1.4"/>'
    '<path d="M78 35 V95 M83 35 V95" stroke="#111" stroke-width=".8" stroke-dasharray="3 2"/>'
    '<text x="50" y="62" text-anchor="middle">KODESH</text><text x="50" y="71" text-anchor="middle">HAKODASHIM</text>'
    '<text x="81" y="108" text-anchor="middle">PAROCHES</text><text x="81" y="116" text-anchor="middle">(two curtains)</text>'
    '<line x1="81" y1="100" x2="81" y2="96" stroke="#111" stroke-width=".6"/>'
    '<rect x="118" y="42" width="18" height="8" fill="#fff" stroke="#111"/>'
    '<text x="140" y="49" text-anchor="start">TABLE</text>'
    '<g stroke="#111" fill="none" stroke-width=".9"><path d="M127 89 V77 M120 78 Q120 84 127 84 Q134 84 134 78 M123 78 Q123 82 127 82 Q131 82 131 78"/></g>'
    '<text x="138" y="87" text-anchor="start">MENORAH</text>'
    '<rect x="150" y="60" width="10" height="10" fill="#fff" stroke="#111"/>'
    '<text x="164" y="64" text-anchor="start">GOLDEN</text><text x="164" y="72" text-anchor="start">ALTAR</text>'
    '<text x="212" y="63" text-anchor="start">EAST</text><text x="212" y="71" text-anchor="start">(entrance)</text>'
    '<path d="M235 30 V12 M231 17 L235 11 L239 17" stroke="#111" fill="none" stroke-width=".9"/>'
    '<text x="235" y="38" text-anchor="middle">N</text>'
    "</svg><figcaption>Positions approximate. The furnishings taken by Antiochus (v. 23).</figcaption></figure>"
)

FN = {
    "method": "The Hebrew text is that of Yitzchak Seckel Fränkel’s translation of the Apocrypha, "
              "<i>Kesuvim Acharonim</i> (Leipzig, 1830); the English is “Brenton’s Septuagint — updated,” as "
              "published by Sefaria. The original Hebrew of I Maccabees is lost, and both are translations of the "
              "Greek, so they do not always agree. In the elucidation, words in <b>bold</b> are the English "
              "version, at times rearranged to follow the order of the Hebrew; words in brackets render Fränkel’s "
              "Hebrew where the English has no counterpart; other words in regular type are explanatory.",
    "alex": "Alexander the Great (356–323 BCE). His victory over Darius III at Gaugamela in 331 BCE ended the "
            "Persian Empire, under which the Jews had lived since the return from Babylon. The Talmud records "
            "his meeting with Shimon HaTzaddik, the Kohen Gadol, who went out to greet him (<i>Yoma</i> 69a).",
    "kittim": f"{he('כתים')}, <i>Kittim,</i> named for Kition on Cyprus. Scripture extends the name to the peoples "
              f"of the western sea ({he('וצים מיד כתים')}, <i>Bamidbar</i> 24:24). In <i>Daniel</i> 11:30 the "
              "“ships of Kittim” are generally understood as the Roman fleet that would force Antiochus out of "
              "Egypt (see note {ref:ptolemy}); this book uses the name for Macedon.",
    "heart": f"{he('וירום לבו ויגבה')} — Fränkel uses Scripture’s language for the pride that precedes a fall: "
             f"{he('ורם לבבך')} (<i>Devarim</i> 8:14), and, of King Uzziah, {he('גבה לבו עד להשחית')} "
             "(<i>II Divrei HaYamim</i> 26:16).",
    "mas": f"{he('למס עובד')}, lit., <i>a laboring tribute,</i> the phrase of <i>Bereishis</i> 49:15 and "
           "<i>Yehoshua</i> 16:10.",
    "karvu": f"{he('וירא כי קרבו ימיו למות')} echoes the deathbed scenes of Yaakov (<i>Bereishis</i> 47:29) and of "
             f"David (<i>I Melachim</i> 2:1). Fränkel’s {he('וייפול למשכב')} in the preceding verse is taken from "
             "<i>Shemos</i> 21:18.",
    "twelve": "336–323 BCE. Alexander died in Babylon at the age of thirty-two.",
    "diadochi": "The <i>Diadochi</i> (“successors”), Alexander’s generals, divided his empire among themselves. "
                "Eretz Yisrael fell first to the Ptolemies of Egypt and, about 200 BCE, to the Seleucids of Syria.",
    "epiphanes": f"Antiochus IV (reigned 175–164 BCE). <i>Epiphanes</i> means “[god] manifest”; his critics "
                 f"punned <i>Epimanes,</i> “the madman” (Polybius). Fränkel renders it {he('המפואר')}, “the "
                 "glorified.” He had been held in Rome as a hostage under the Peace of Apamea (188 BCE), which "
                 "ended his father Antiochus III’s war with Rome.",
    "era": "The book dates by the Seleucid era, which began in 312/311 BCE; year 137 is 175 BCE. This is the "
           f"count the Talmud calls {he('מנין שטרות')}, the “count of contracts,” long used in Jewish documents "
           "(<i>Avodah Zarah</i> 10a). See the chart.",
    "belial": "Fränkel casts this verse in the words of <i>Devarim</i> 13:14, the law of the city led astray into "
              f"idolatry: {he('יצאו אנשים בני בליעל מקרבך וידיחו את ישבי עירם לאמר')}. The Hellenizers are thus "
              f"branded as {he('מדיחים')}, those who lead the people astray.",
    "gym": f"Greek <i>gymnasion,</i> Fränkel’s {he('בית משחק')}. It was built under the Hellenizing Kohen Gadol "
           "Jason [Yehoshua], who had bought the office from Antiochus (<i>II Maccabees</i> 4:7–12).",
    "uncirc": "The Greek says they “made themselves foreskins”: since athletes exercised unclothed, Hellenizers "
              "surgically disguised their circumcision. Fränkel’s Hebrew says instead that they no longer "
              f"circumcised their sons: {he('ולא מלו עוד את בניהם')}.",
    "sold": f"{he('ויתמכרו לעשות הרע בעיני ה׳')} is the language of <i>II Melachim</i> 17:17; cf. "
            "<i>I Melachim</i> 21:20, said of Ahab.",
    "elephants": f"Fränkel writes {he('שנהבים')}, the word <i>I Melachim</i> 10:22 uses for ivory, which the "
                 "commentators there explain as elephant tusk.",
    "ptolemy": "Ptolemy VI Philometor, Antiochus’s nephew, in the Sixth Syrian War (170–168 BCE). A second "
               "campaign ended when the Roman envoy Popilius Laenas drew a circle in the sand around Antiochus and "
               "demanded his answer before he stepped out of it.",
    "y143": "169 BCE. According to <i>II Maccabees</i> 5:15, the Kohen Gadol Menelaus himself guided Antiochus "
            "into the Sanctuary.",
    "heichal": "The furnishings of the Heichal: the golden Altar of incense, the Menorah and the Table of the "
               "showbread (<i>Shemos</i> 25:23–40; 30:1–10). The Talmud’s account of Chanukah begins with this "
               f"desecration: {he('כשנכנסו יוונים להיכל טמאו כל השמנים שבהיכל')}, “when the Greeks entered the "
               "Heichal, they defiled all the oils in the Heichal” (<i>Shabbos</i> 21b). See the diagram.",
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
    "akra": "The Akra, a fortress overlooking the Temple Mount, garrisoned by the king’s troops and by "
            "Hellenizing Jews. It held out for a quarter century, until Shimon the Hasmonean took it in the year "
            "171 [141 BCE] (<i>I Maccabees</i> 13:49–51). <i>Megillas Taanis</i> counts the day its garrison left "
            "Jerusalem, 23 Iyar, among the days of celebration on which fasting is forbidden.",
    "vomit": f"Fränkel’s Hebrew is starker: {he('ותקיא את בניה')}, “it vomited out its children,” the language "
             "with which the Torah warns that the Land expels a sinful people (<i>Vayikra</i> 18:25–28).",
    "amos": f"From <i>Amos</i> 8:10, {he('והפכתי חגיכם לאבל')}, quoted almost word for word in the Greek as "
            "well. Chapter 4 will reverse it: at the rededication “there was very great gladness among the "
            "people” (4:58).",
    "onelaw": f"The Hebrew reads {he('אך תורה אחת וחוקה אחת')}, “only one law and one statute,” an ironic "
              f"inversion of the Torah’s own formula, {he('תורה אחת ומשפט אחד')} (<i>Bamidbar</i> 15:16; cf. "
              "9:14). Historians find no evidence of such an empire-wide decree; the persecution seems to have "
              "fallen on Judea alone.",
    "decrees": "The decrees strike at each pillar of Jewish life in turn: the Temple service, Shabbos and the "
               "festivals, <i>bris milah,</i> and the dietary laws.",
    "piggul": f"{he('דבר פיגול')}; cf. <i>Yeshayahu</i> 65:4, where {he('פגלים')} appears beside "
              f"{he('האכלים בשר החזיר')}, “those who eat the flesh of swine.”",
    "overseers": "Chapter 2 opens with one such visit, to Modein, where Mattathias refuses to sacrifice and "
                 "begins the revolt.",
    "kislev15": "Kislev of 167 BCE.",
    "abom": f"{he('שיקוץ משומם')} is the phrase of <i>Daniel</i> 11:31 and 12:11, generally understood as a "
            "bitter pun on the name of the Syrian god <i>Baal Shamem,</i> “Lord of Heaven,” whose altar was "
            "erected upon the Altar. <i>II Maccabees</i> 6:2 says that the Temple was renamed for Olympian Zeus.",
    "kislev25": "Exactly three years later, on 25 Kislev of the year 148 [164 BCE], Yehudah and his brothers "
                "purified the Sanctuary and dedicated a new Altar, on the very day on which the gentiles had "
                "defiled it (<i>I Maccabees</i> 4:52–54): the origin of Chanukah.",
    "women": "<i>II Maccabees</i> 6:10 tells of two such mothers, who were paraded about the city with their "
             "infants at their breasts and then thrown from the wall.",
    "martyrs": "Their stories are told at length in <i>II Maccabees</i> 6–7: the aged scribe Eleazar, and the "
               "mother and her seven sons, whose story the Talmud also tells (<i>Gittin</i> 57b).",
    "wrath": f"Fränkel closes with the words of <i>II Melachim</i> 3:27, {he('ויהי קצף גדול על ישראל')}. "
             "Whose wrath, the verse does not say; <i>II Maccabees</i> 6:12–16 presents the persecution as "
             "chastisement meant to discipline the nation, not to destroy it.",
}

END = ("<b>Sources.</b> Hebrew text: Y. S. Fränkel, <i>Kesuvim Acharonim</i> (Leipzig, 1830), public domain; "
       "digitized by Da’at and published by Sefaria. English text: “Brenton’s Septuagint — updated,” Sefaria "
       "(sefaria.org), licensed CC BY-SA and reproduced here under the same license. Both were taken from "
       "Sefaria’s public text export. The elucidation, footnotes and diagrams were prepared for this edition.")

# ---------------------------------------------------------------- build units + validate
fn_num = {}
TOK = re.compile(r"«(.*?)»|\{fn:(\w+)\}|%H%")
HS = '<span class="sc">Hashem</span>'


def conv(s):
    out, fns, pos = [], [], 0
    for m in TOK.finditer(s):
        out.append(E(s[pos:m.start()]))
        if m.group(1) is not None:
            out.append("<b>" + E(m.group(1)) + "</b>")
        elif m.group(2):
            k = m.group(2)
            if k not in FN:
                sys.exit(f"undefined footnote {k}")
            fn_num.setdefault(k, len(fn_num) + 1)
            fns.append(fn_num[k])
            out.append(f'<sup class="fr">[{fn_num[k]}]</sup>')
        else:
            out.append(HS)
        pos = m.end()
    out.append(E(s[pos:]))
    return "".join(out), fns


problems = []
units = []
for si, (a, b) in enumerate(SECTIONS):
    en_html, fns = conv(INTROS[si])
    units.append({"t": "intro", "en": en_html, "fns": fns})
    sec_text = " ".join(EN[v - 1] for v in range(a, b + 1))
    used = [False] * len(sec_text)
    first = True
    for v in range(a, b + 1):
        if " ".join(h for h, _ in A[v]) != HE[v - 1]:
            problems.append(f"Hebrew mismatch v{v}")
        for i, (h, e) in enumerate(A[v]):
            for chunk in re.findall(r"«(.*?)»", e):
                start = 0
                while True:
                    j = sec_text.find(chunk, start)
                    if j < 0:
                        problems.append(f"v{v}: bold not in English: {chunk!r}")
                        break
                    if not any(used[j:j + len(chunk)]):
                        used[j:j + len(chunk)] = [True] * len(chunk)
                        break
                    start = j + 1
            e_html, fns = conv(e)
            vn = f'<sup class="vn">{v}</sup>' if i == 0 else ""
            hp = re.sub(r"[\s,.:;—]+$", "", h)
            el = f'{vn}<span class="hp" lang="he" dir="rtl">{E(hp)}</span> — {e_html}'
            top = E(h)
            if first:
                w = top.split(" ", 1)
                top = f'<b class="open">{w[0]}</b> ' + (w[1] if len(w) > 1 else "")
            if i == 0:
                top = f'<span class="hv">{gem(v)}</span>' + top
            top += "".join(f"<sup>{n}</sup>" for n in fns)
            units.append({"t": "u", "sec": first, "he": top, "en": el, "fns": fns})
            first = False
    leftover = "".join(c if not u else "\0" for c, u in zip(sec_text, used))
    words = [w for w in re.split(r"\0+", leftover) if re.search(r"\w", w)]
    if words:
        problems.append(f"section {a}-{b}: English not used: {words}")
units.append({"t": "end", "en": END, "fns": []})

unused = set(FN) - set(fn_num)
if unused:
    problems.append(f"footnotes never cited: {sorted(unused)}")
for p in problems:
    print("CHECK:", p)

FIGS = {"era": TIMELINE, "heichal": HEICHAL}
data = {
    "figs": {str(fn_num[k]): v for k, v in FIGS.items()},
    "units": units,
    "fns": {str(n): re.sub(r"\{ref:(\w+)\}", lambda m: str(fn_num[m.group(1)]), FN[k]) for k, n in fn_num.items()},
    "book": "ספר מקבים א",
    "sec": "פרק ראשון",
}
DATA = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

CSS = r"""
@page{size:6.5in 9.75in;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#111}
body{font-family:"STIX Two Text","Times New Roman",serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
[lang=he]{font-family:"Frank Ruhl Libre","Times New Roman",serif}
.page{width:6.5in;height:9.75in;position:relative;overflow:hidden;break-after:page;background:#fff}
.in{position:absolute;top:.5in;bottom:.6in;display:flex;flex-direction:column}
.recto .in{left:.8in;right:.62in}.verso .in{left:.62in;right:.8in}
.in>*{flex:none}.in>.sp{flex:1 1 0;min-height:0}
.hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:11pt;padding-bottom:3pt}
.hdr .bk{display:flex;align-items:center;gap:7pt;font:700 11pt "Frank Ruhl Libre",serif}
.hdr .bk b{font:700 11pt "STIX Two Text",serif}
.hdr .st{font:500 10.5pt "Frank Ruhl Libre",serif}
.orn{display:inline-block;width:4.5pt;height:4.5pt;background:#111;transform:rotate(45deg)}
.heb{font:500 15pt/1.5 "Frank Ruhl Libre",serif;text-align:justify}
.heb p{margin:0}.heb p+p{margin-top:2pt}
.hv{font-size:8.5pt;font-weight:400;vertical-align:4pt;margin-left:3pt;line-height:0}
.heb sup{font:7.5pt "STIX Two Text",serif;vertical-align:6pt;line-height:0}
.open{font-weight:800;font-size:1.36em}
.heb:empty,.heb:empty+.rule{display:none}
.rule{border-top:.9pt solid #111;margin:6pt 0 7pt}
.elu{font-size:10.2pt;line-height:1.4;text-align:justify;hyphens:auto}
.elu p{margin:0;text-indent:1.5em}
.elu p.cont{text-indent:0}
.elu p.intro{margin:3pt 0 4pt}
.elu p.end{font-size:8.3pt;line-height:1.35;text-indent:0;margin-top:14pt;padding-top:5pt;border-top:.5pt solid #111}
.hp{font:600 1.08em "Frank Ruhl Libre",serif}
.vn{font-weight:700;font-size:.68em;vertical-align:.45em;line-height:0;margin-right:1.5pt}
sup.fr{font-size:.64em;vertical-align:.5em;line-height:0}
.sc{font-variant:small-caps}
.fnw{border-top:.6pt solid #111;padding-top:5pt;margin-top:8pt}
.fnw:has(.fns:empty){display:none}
.fns{columns:2;column-gap:.24in;font-size:8.3pt;line-height:1.32;text-align:justify;hyphens:auto}
.fn{margin:0 0 2.5pt;text-indent:1em}
.fn [lang=he]{font-size:1.1em}
.fig{break-inside:avoid;border:.6pt solid #111;padding:4pt 5pt 5pt;margin:4pt 0 4pt;text-indent:0}
.fig h5{margin:0 0 3pt;text-align:center;font-size:7.4pt;letter-spacing:.05em;font-weight:700}
.fig svg{display:block;width:100%;height:auto}
.fig figcaption{font-size:7.2pt;text-align:center;margin-top:2pt;font-style:italic}
.tl{list-style:none;margin:0;padding:0}
.tl li{display:grid;grid-template-columns:2.3em 3.7em minmax(0,1fr);gap:3pt;padding:1.6pt 0;border-top:.4pt solid #888;font-size:7.6pt;line-height:1.25;text-align:left}
.tl li:first-child{border-top:0;font-weight:700}
.opener{text-align:center;margin:.05in 0 10pt}
.opener .rl{width:55%;margin:0 auto;height:3.5pt;border-top:1.6pt solid #111;border-bottom:.5pt solid #111}
.opener h1{font:700 27pt/1.1 "Frank Ruhl Libre",serif;margin:7pt 0 0}
.opener p{font-size:10.5pt;letter-spacing:.2em;margin:2pt 0 7pt;font-variant:small-caps}
.tp .in{left:.8in;right:.8in;justify-content:center;text-align:center}
.tp .s{font:500 20pt "Frank Ruhl Libre",serif;margin:0}
.tp h1{font:800 58pt/1 "Frank Ruhl Libre",serif;margin:4pt 0 14pt}
.tp .rl{width:40%;margin:0 auto 16pt;height:4pt;border-top:1.8pt solid #111;border-bottom:.6pt solid #111}
.tp h2{font:600 19pt/1.2 "STIX Two Text",serif;margin:0 0 6pt;font-variant:small-caps;letter-spacing:.06em}
.tp .c{font:italic 13pt "STIX Two Text",serif;margin:0 0 40pt}
.tp .d{font-size:10.5pt;line-height:1.6;margin:0}
"""

JS = r"""
(async () => {
  const D = JSON.parse(document.getElementById('data').textContent);
  await document.fonts.ready;
  await Promise.all(['500 15pt "Frank Ruhl Libre"', '600 15pt "Frank Ruhl Libre"', '700 15pt "Frank Ruhl Libre"',
    '800 15pt "Frank Ruhl Libre"', '400 10pt "STIX Two Text"', '700 10pt "STIX Two Text"',
    'italic 400 10pt "STIX Two Text"'].map(f => document.fonts.load(f, 'אבג abc')));
  const book = document.getElementById('book');
  const mk = (t, c) => { const e = document.createElement(t); if (c) e.className = c; return e; };
  const frag = h => { const t = document.createElement('template'); t.innerHTML = h; return [...t.content.childNodes]; };
  const placed = new Set(), pending = [];
  function tryFigs(P) {
    while (pending.length) {
      const f = mk('div', 'fn'); f.innerHTML = D.figs[pending[0]]; P.fns.append(f);
      if (P.count > 0 && over(P)) { f.remove(); return; }
      pending.shift();
    }
  }
  let n = 0;
  function page() {
    n++;
    const recto = n % 2 === 1;
    const pg = mk('section', 'page ' + (recto ? 'recto' : 'verso'));
    const inn = mk('div', 'in'); pg.append(inn);
    if (n === 1) {
      inn.append(...frag('<div class="opener"><div class="rl"></div><h1 lang="he" dir="rtl">פרק ראשון</h1><p>Chapter One</p><div class="rl"></div></div>'));
    } else {
      const h = mk('div', 'hdr');
      const bk = `<span class="bk">${recto ? '' : `<b>${n}</b><i class="orn"></i>`}<span lang="he">${D.book}</span>${recto ? `<i class="orn"></i><b>${n}</b>` : ''}</span>`;
      const st = `<span class="st" lang="he">${D.sec}</span>`;
      h.innerHTML = recto ? st + bk : bk + st;
      inn.append(h);
    }
    const heb = mk('div', 'heb'); heb.dir = 'rtl'; heb.lang = 'he';
    const fw = mk('div', 'fnw'), fns = mk('div', 'fns'); fw.append(fns);
    const elu = mk('div', 'elu');
    inn.append(heb, mk('div', 'rule'), elu, mk('div', 'sp'), fw);
    book.append(pg);
    return { inn, heb, elu, fns, hp: null, ep: null, count: 0 };
  }
  const over = P => P.inn.scrollHeight > P.inn.clientHeight + 1;
  function place(P, u, force) {
    const added = [], saved = { hp: P.hp, ep: P.ep }, newF = [];
    const add = (parent, nodes) => { for (const x of nodes) { parent.append(x); added.push(x); } };
    if (u.t !== 'u') {
      const p = mk('p', u.t); p.innerHTML = u.en; add(P.elu, [p]); P.ep = null;
    } else {
      if (u.sec || !P.ep) { const p = mk('p', u.sec ? '' : 'cont'); add(P.elu, [p]); P.ep = p; }
      add(P.ep, frag(u.en + ' '));
      if (u.sec || !P.hp) { const p = mk('p', u.sec ? '' : 'cont'); add(P.heb, [p]); P.hp = p; }
      add(P.hp, frag(u.he + ' '));
    }
    for (const k of u.fns) {
      if (placed.has(k)) continue;
      const d = mk('div', 'fn'); d.innerHTML = `<b>${k}.</b> ` + D.fns[k];
      add(P.fns, [d]); placed.add(k); newF.push(k);
    }
    const deferred = [];
    for (const k of newF) if (D.figs[k]) {
      const f = mk('div', 'fn'); f.innerHTML = D.figs[k]; P.fns.append(f);
      if (!force && over(P)) { f.remove(); deferred.push(k); } else added.push(f);
    }
    if (!force && over(P)) {
      for (const x of added.reverse()) x.remove();
      P.hp = saved.hp; P.ep = saved.ep; newF.forEach(k => placed.delete(k));
      return false;
    }
    pending.push(...deferred);
    P.count++; return true;
  }
  let P = page();
  for (const u of D.units) {
    tryFigs(P);
    if (!place(P, u, P.count === 0)) { P = page(); tryFigs(P); place(P, u, true); }
  }
  while (pending.length) { tryFigs(P); if (pending.length) { P = page(); tryFigs(P); } }
  const all = [...document.querySelectorAll('.page')];
  all[all.length - 1].style.breakAfter = 'auto';
  window.__report = { pages: n, overflow: [...document.querySelectorAll('#book .in')].map((e, i) => e.scrollHeight > e.clientHeight + 1 ? i + 1 : 0).filter(Boolean) };
  window.__done = true;
})();
"""

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>I Maccabees, chapter 1 — elucidated</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;500;600;700;800&family=STIX+Two+Text:ital,wght@0,400;0,500;0,600;0,700;1,400;1,700&display=block">
<style>{CSS}</style>
</head>
<body>
<section class="page tp"><div class="in">
<p class="s" lang="he" dir="rtl">ספר</p>
<h1 lang="he" dir="rtl">מקבים א</h1>
<div class="rl"></div>
<h2>The First Book of Maccabees</h2>
<p class="c">Chapter One</p>
<p class="d">The Hebrew text of Yitzchak Seckel Fränkel<br>with the English of Brenton’s version,<br>an elucidation, notes and diagrams</p>
</div></section>
<div id="book"></div>
<script type="application/json" id="data">{DATA}</script>
<script>{JS}</script>
</body>
</html>
"""
open(out_path, "w", encoding="utf-8").write(page)
print("wrote", out_path, len(page), "chars;", len(units), "units;", len(fn_num), "footnotes")
