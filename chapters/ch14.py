"""Chapter 14: Demetrius taken by Arsaces; the praise of Shimon's days; Rome and Sparta renew the league; the
people's decree of 18 Elul 172, engraved on brass, making Shimon Kohen Gadol and ruler of the nation."""
from chapters import he

SECTIONS = [(1, 3), (4, 15), (16, 25), (26, 31), (32, 42), (43, 49), (50, 52)]

INTROS = [
    "[In the year 172 Demetrius marches east to raise help against Tryphon, and is taken captive by Arsaces, "
    "king of Persia and Media. Judea is at peace all the days of Shimon, and the book praises him in a song: he "
    "took Yafo for a harbor and widened the borders, cleansed Gezer, Beis Tzur and the Akra; the land gave its "
    "fruit, the elders sat in the streets, and every man sat under his vine and his fig tree. Rome and Sparta, "
    "grieved at Yonasan’s death, renew their league with Shimon on tablets of brass, and Shimon sends Numenius to "
    "Rome with a great shield of gold. In gratitude the people engrave on brass what the Hasmoneans had done, "
    "and on 18 Elul of the year 172, in a great assembly, they make Shimon Kohen Gadol, commander and ruler of "
    "the nation for ever, until a faithful prophet should arise. Shimon accepts, and the tablets are set up in "
    "the Temple.]",
    "[Shimon’s days of peace.]",
    "[Rome and Sparta renew the league. The Spartans’ letter.]",
    "[The people’s thanks. The tablets of brass.]",
    "[The decree: what Shimon and his brothers had done.]",
    "[Demetrius confirms him. The people make Shimon their ruler.]",
    "[Shimon accepts. The tablets are set up.]",
]

A = {
    1: [("ויהי בשנת שתים ושבעים ומאה", "«Now in the hundred threescore and twelfth year»{fn:year}"),
        ("ויאסוף דימיטריוס את חילו", "«‹king› Demetrius gathered his forces together,»"),
        ("למלחמה על טריפון", "«to fight against Tryphon»,"),
        ("וילך אל ארץ מדי לבקש עזרה.", "«and went into Media to get him help».")],
    2: [("וישמע ארשקה מלך פרס ומדי", "«But when Arsaces, the king of Persia and Media, heard»{fn:arsaces}"),
        ("כי בא דימיטריוס אל גבול ארצו", "«that Demetrius was entered within his borders,»"),
        ("וישלח אחד משרי צבאו לקראתו", "«he sent one of his princes» [against him,]"),
        ("ויצווהו לתפשו חי ולהביאו לפניו.", "[and commanded him] «to take him alive:» [and bring him before him.]")],
    3: [("וילך ויך את חיל דימיטריוס", "«Who went and smote the host of Demetrius,»"),
        ("ויתפוש אותו חי,", "«and took him,» [alive,]"),
        ("ויביאהו לפני ארשקה,", "«and brought him to Arsaces,»"),
        ("ויצווה המלך ויאספו אותו אל המשמר.", "«by whom he was put in ward.»{fn:mishmar}")],
    4: [("ותשקוט ארץ יהודה ממלחמה", "«As for the land of Judea, that was quiet» [from war]{fn:shakta}"),
        ("כל ימי שמעון,", "«all the days of Simon;»"),
        ("ויעש אך טוב לעמו", "«for he sought the good of his nation»"),
        ("ויהי רצוי ונכבד בממשלתו כל ימיו.",
         "«in such wise, as that evermore his authority and honour pleased them well.»{fn:ratzui}")],
    5: [("וילכוד את יפו ביד חזקה",
         "«‹And as he was honourable in all his acts, so in this, that› he took Joppa» [by a strong hand]"),
        ("ותהי לו לחוף אניות", "«for an haven,»{fn:chof}"),
        ("לעבור ממנה אל איי הים.", "«and made an entrance to the isles of the sea,»")],
    6: [("וירחב את גבולי הארץ לעמו", "«And enlarged the bounds of his nation,»"),
        ("ויאחז בם.", "«and recovered the country,» [lit., and took hold of them.]")],
    7: [("ויהיו לו שבויי חרב לרוב,", "«And gathered together a great number of captives,»"),
        ("ויצר על גזר ועל בית צור ועל המצודה", "«and had the dominion of Gazera, and Bethsura, and the tower,»{fn:three}"),
        ("ויבער כל שקוץ מתוכם,", "«out of the which he took all uncleanness,»"),
        ("ולא עמד איש לפניו.", "«neither was there any that resisted him.»")],
    8: [("כל איש חרש חרישו בבטחה ובשלום",
         "«Then did they till their ground in peace,» [lit., every man plowed his field in safety]"),
        ("והארץ נתנה את יבולה", "«and the earth gave her increase,»"),
        ("וכל עץ פרי עשה את פריו.", "«and the trees of the field their fruit.»{fn:yevulah}")],
    9: [("הזקנים ישבו בחוצות", "«The ancient men sat all in the streets,»{fn:zekeinim}"),
        ("וישיחו בטוב הארץ,", "«communing together of good things,» [lit., of the good of the land,]"),
        ("והבחורים לבשו הדר", "«and the young men put on glorious»"),
        ("ויחגרו כלי מלחמה.", "«and warlike apparel.»")],
    10: [("שמעון נתן אוכל בערים", "«He provided victuals for the cities,»"),
         ("וכלי קרב למלחמה,", "«and set in them all manner of munition,»"),
         ("ושימעו הלך למרחקים.",
          "«so that his honourable name was renowned unto the end of the world.»{fn:ochel}")],
    11: [("שקט ובטחה נתן בארץ", "«He made peace in the land,»"),
         ("ובית ישראל צהלה ושמחה.", "«and Israel rejoiced with great joy:»{fn:sheket}")],
    12: [("בטח ישבו כולם איש תחת גפנו ותחת תאנתו", "«For every man sat under his vine and his fig tree,»"),
         ("ומחריד אין.", "«and there was none to fray them:»{fn:gefen}")],
    13: [("קול מלחמה לא נשמע בארץ",
          "«Neither was there any left in the land to fight against them:» [lit., the sound of war was not "
          "heard in the land,]"),
         ("וגאות עריצים השפל השפלה בימים ההם.",
          "«yea, the kings themselves were overthrown in those days.» [lit., the pride of tyrants was brought "
          "low]{fn:geus}")],
    14: [("נדכאי עמו גברו חיל,", "«Moreover he strengthened all those of his people that were brought low:»"),
         ("ואון ועול קפצו פיהם,",
          "«and every contemner of the law and wicked person he took away.» [lit., iniquity and wrong shut their "
          "mouths,]{fn:kaftzu}"),
         ("ותורת ה׳ שעשועיו.", "«the law he searched out;» [lit., and the Torah of %H% was his delight.]{fn:shaashuim}")],
    15: [("וירם קרן מקדש ה׳", "«He beautified the sanctuary,» [lit., he raised the horn of the Sanctuary of %H%,]{fn:keren}"),
         ("וירב את כלי השרת בקודש.", "«and multiplied vessels of the temple.»")],
    16: [("וישמעו יושבי רומא ואשפרתא", "«Now when it was heard at Rome, and as far as Sparta,»"),
         ("כי מת יונתן", "«that Jonathan was dead,»"),
         ("ויתעצבו אל לבם.", "«they were very sorry.»")],
    17: [("ויהי בשמעם כי הוקם שמעון אחיו לכהן הגדול תחתיו",
          "«But as soon as they heard that his brother Simon was made high priest in his stead,»"),
         ("וכל הארץ וכל הערים תחת ידו.", "«and ruled the country, and the cities therein:»")],
    18: [("ויכתבו לו ספר ברית על לוחות נחושת", "«They wrote unto him in tables of brass,»"),
         ("ברית אהבה ושלום", "«to renew the friendship and league»"),
         ("כאשר כרתו את יהודה ואת יונתן אחיו", "«which they had made with Judas and Jonathan his brethren:»"),
         ("ויקרא באזני כל קהל ישראל בירושלים.",
          "«Which writings were read before the congregation at Jerusalem.»{fn:luchos}")],
    19: [("וזה פתשגן הכתב אשר שלחו אנשי אשפרתא.",
          "«And this is the copy of the letters that the Lacedemonians sent;»{fn:patshegen}")],
    20: [("ראשי בני אשפרתא והעיר,", "«The rulers of the Lacedemonians, with the city,»"),
         ("לשמעון הכהן הגדול ולזקנים ולכוהנים", "«unto Simon the high priest, and the elders, and priests,»"),
         ("ולכל עם יהודה אחינו שלום.",
          "«and residue of the people of the Jews, our brethren, send greeting:»{fn:acheinu}")],
    21: [("המלאכים אשר שלחתם אלינו", "«The ambassadors that were sent unto our people»"),
         ("ספרו לנו את כבודכם ואת גדולתכם בארץ,", "«certified us of your glory and honour:»"),
         ("ושמחנו מאוד לקראתם.", "«wherefore we were glad of their coming,»")],
    22: [("את אשר בקשו ממנו כתבנו", "«And did register the things that they spake»"),
         ("על ספר דברי הימים אשר לקרייתנו לאמור.",
          "«in the council of the people in this manner;» [lit., in the chronicles of our city, saying:]{fn:divrei}")],
    23: [("נומיניוס בן אנטיוכוס ואנטיפטר בן ישוע",
          "«Numenius son of Antiochus, and Antipater son of Jason,»{fn:numenius}"),
         ("שלוחי היהודים באו אלינו", "«the Jews’ ambassadors, came unto us»"),
         ("לחדש את ברית האהבה אשר כרתנו עימהם.", "«to renew the friendship they had with us.»")],
    24: [("וייטב בעיני העם לאסוף את האנשים האלה בכבוד ובתפארת,",
          "«And it pleased the people to entertain the men honourably,»"),
         ("ולכתוב את דבריהם על ספר דברי הימים", "«and to put the copy of their ambassage in publick records,»"),
         ("לזכר עם אשפרתא,", "«to the end the people of the Lacedemonians might have a memorial thereof:»"),
         ("ומשנה הספר שלחנו לשמעון כהן הגדול.", "«furthermore we have written a copy thereof unto Simon the high priest.»")],
    25: [("ואחרי כן שלח שמעון את נומיניוס לרומא", "«After this Simon sent Numenius to Rome»"),
         ("למען הקים את בריתו עם יושביה,", "«to confirm the league with them»,"),
         ("ויתן בידו מנחה מגן זהב אחד", "«with a great shield of gold» [lit., and gave into his hand a gift, a shield of gold]"),
         ("אלף שקל משקלו.", "«of a thousand pound weight».{fn:magen}")],
    26: [("ויהי כשמוע העם את כל הדברים האלה,", "«Whereof when the people heard,»"),
         ("ויאמרו איש אל אחיו", "«they said,» [one to another,]"),
         ("הכי לא נשלם גמול לשמעון ולבניו.", "«What thanks shall we give to Simon and his sons?»")],
    27: [("הלא הוא ואחיו וכל בית אביו", "«For he and his brethren and the house of his father»"),
         ("הרימו את קרן עמנו,", "«have established Israel,» [lit., raised up the horn of our people,]"),
         ("ואחרי הכניעם את כל אויבינו לפנינו", "«and chased away in fight their enemies from them,»"),
         ("קראו דרור בארץ לכל יושביה.", "«and confirmed their liberty.» [lit., proclaimed liberty in the land to all "
          "its inhabitants.]{fn:dror}")],
    28: [("ויגזרו אומר לחרות את כל הקורות", "[They decreed to engrave all that had befallen]"),
         ("על לוחות נחושת,", "«So then they wrote it in tables of brass,»{fn:charus}"),
         ("ולחברם על עמודים בהר ציון.", "«which they set upon pillars in mount Sion:»")],
    29: [("וזה פתשגן הכתב אשר הקימו.", "«and this is the copy of the writing;»")],
    30: [("בשמונה עשר יום לחדש אלול", "«The eighteenth day of the month Elul,»"),
         ("בשנת מאה ושבעים ושתים.", "«in the hundred threescore and twelfth year,»{fn:elul}")],
    31: [("בשנה השלישית לשמעון הכהן הגדול,", "«being the third year of Simon the high priest,»"),
         ("בהתאסף ראשי העם יחד",
          "«‹At Saramel› in the great congregation of the priests, and people, and rulers of the "
          "nation,»{fn:saramel}"),
         ("והכוהנים והזקנים בירושלים.", "«and elders of the country, ‹were these things notified unto us.›»")],
    32: [("מודעת זאת בכל הארץ", "[Be this known in all the land,]"),
         ("כי מלחמות רבות היו בארצנו.", "«Forasmuch as oftentimes there have been wars in the country,»")],
    33: [("ויקם שמעון בן מתתיהו ממשפחת יהויריב ואחיו,",
          "«Simon the son of Mattathias, of the posterity of Jarib, together with his brethren,»{fn:yehoyariv}"),
         ("וישליכו את נפשם מנגד,", "«put themselves in jeopardy,»{fn:mineged}"),
         ("ויתייצבו בפני שונאי עמם", "«and resisting the enemies of their nation»"),
         ("לבל תופר תורת ה׳ ומקדשו,", "«wherein for the maintenance of their sanctuary, and the law,»"),
         ("וירימו את קרן עמם.", "«did their nation great honour:»")],
    34: [("ויונתן הקהיל את העם", "«For after that Jonathan, having gathered his nation together,»"),
         ("ויהי לכוהן גדול.", "«and been their high priest,»")],
    35: [("ויהי בהיאסף יונתן אל עמיו,", "«was added to his people,»{fn:neesaf}"),
         ("וישובו האויבים להשם את ארצנו", "«Their enemies prepared to invade their country, that they might destroy it,»"),
         ("ולשלוח יד במקדש ה׳.", "«and lay hands on the sanctuary:»")],
    36: [("ויקם שמעון", "«At which time Simon rose up,»"),
         ("וירק את חניכיו", "«and armed the valiant men of his nation» [lit., armed his trained men]{fn:chanichav}"),
         ("להלחם בעד עמו,", "«and fought for his nation,»"),
         ("ומכספו נתן להם שכרם.", "«and spent much of his own substance,» «and gave them wages,»")],
    37: [("ויבצר את ערי יהודה", "«And fortified the cities of Judea,»"),
         ("ואת בית צור בקצה הארץ,", "«together with Bethsura, that lieth upon the borders of Judea,»"),
         ("אשר הייתה עיר מסכנות לאויב,",
          "«where the armour of the enemies had been before;» [lit., which had been a store city for the "
          "enemy,]{fn:miskenos}"),
         ("וייתן יהודים למשמר בתוכה.", "«but he set a garrison of Jews there:»")],
    38: [("ויחזק את יפו על שפת הים,", "«Moreover he fortified Joppa, which lieth upon the sea,»"),
         ("ואת גזר בגבול אשדוד", "«and Gazera, that bordereth upon Azotus,»"),
         ("והאויבים ישבו בה לפנים,", "«where the enemies had dwelt before:»"),
         ("וישכן ישראל בתוכה,", "«but he placed Jews there,»"),
         ("ויכלכל אותה בכל אשר חסרה.",
          "«and furnished them with all things convenient for the reparation thereof.»")],
    39: [("וירא העם את שמעון כי כל מעשהו באמונה,",
          "«The people therefore ‹sang› the acts of Simon, ‹and unto what glory he thought to bring his "
          "nation,›» [lit., the people saw that all his deeds were done in faithfulness,]{fn:sang}"),
         ("ודורש אך טוב לעמו,", "«and for that he sought by all means to exalt his people»,"),
         ("ויגמלו לו כצדקתו וכיושר לבבו",
          "«because he had done all these things, and for the justice and faith which he kept to his nation,»"),
         ("ויבחרוהו לנשיא ולכהן גדול עליהם.", "«made him their governor and chief priest».")],
    40: [("ויהי ה׳ עמו", "[%H% was with him,]"),
         ("וכל אשר עשה ה׳ הצליח בידו,", "«For in his time things prospered in his hands,»{fn:yosef}"),
         ("כי הוריש את הגויים מארצנו", "«so that the heathen were taken out of their country,»"),
         ("ומעיר דוד", "«and they also that were in the city of David in Jerusalem,»"),
         ("ומן המצודה אשר נאחזו בה.", "«who had made themselves a tower,»")],
    41: [("כי ממנה פרצו הגויים", "«out of which they issued,»"),
         ("ויטמאו את כל סביבות הקודש,", "«and polluted all about the sanctuary,»"),
         ("וישביתו את עבודת ה׳.",
          "«and did much hurt in the holy place:» [lit., and stopped the service of %H%.]")],
    42: [("והוא לקחה בחוזק יד,", "[But he took it by strength of hand,]"),
         ("וייתן יהודים בתוכה", "«But he placed Jews therein»"),
         ("להגן על הארץ ועל הקריה,", "«and fortified it for the safety of the country and the city,»"),
         ("ויגביה את חומותיה.", "«and raised up the walls of Jerusalem.»")],
    43: [("וגם המלך דימיטריוס הקימו על משמרת הכהונה,",
          "«King Demetrius also confirmed him in the high priesthood ‹according to those "
          "things,›»{fn:demetrius}"),
         ("ויכבדהו ויהי לו לאוהב.", "«And made him one of his friends, and honoured him with great honour.»")],
    44: [("כי שמע את הברית אשר כרת הרומאים את היהודים,",
          "«For he had heard say, that the Romans had called the Jews their friends and confederates»"),
         ("ויקראו אותם בשם אחים", "«and brethren;»"),
         ("ויאספו את שלוחי שמעון בכבוד ובתפארת.",
          "«and that they had entertained the ambassadors of Simon honourably;»{fn:romaim}")],
    45: [("ויואילו כל היהודים והכוהנים", "«Also that the Jews and priests were well pleased»"),
         ("להיות שמעון נשיא וכהן גדול עליהם כל ימיו,",
          "«that Simon should be their governor and high priest for ever,» [lit., all his days,]"),
         ("עד כי יקום נביא אמת בישראל.", "«until there should arise a faithful prophet;»{fn:navi}")],
    46: [("וישימוהו לקצין העם", "«Moreover that he should be their captain,»{fn:katzin}"),
         ("לשמור את מקדש ה׳", "«and should take charge of the sanctuary,»"),
         ("ולהפקיד פקידים על העבודה", "«to set them over their works,»"),
         ("ועל הארץ ועל החלוץ ועל כל עיר מבצר.",
          "«and over the country, and over the armour, and over the fortresses, ‹that, I say, he should take "
          "charge of the sanctuary;›»")],
    47: [("וכל העם ישמעו לקולו", "«Beside this, that he should be obeyed of every man,»"),
         ("וכל הספרים יכתבו בשמו,", "«and that all the writings in the country should be made in his name,»{fn:bishmo}"),
         ("והוא ילבש ארגמן ובגדי זהב.", "«and that he should be clothed in purple, and wear gold:»{fn:argaman}")],
    48: [("ולא יזיד איש מן העם או מן הכוהנים", "«Also that it should be lawful for none of the people or priests»"),
         ("להפר את הדברים האלה", "«to break any of these things,»"),
         ("או למרות את פיו", "«or to gainsay his words,»{fn:yamreh}"),
         ("או לשמוע את העם מבלעדיו", "«or to gather an assembly in the country without him,»"),
         ("או ללבוש ארגמן ולחגור אבנט זהב.", "«or to be clothed in purple, or wear a buckle of gold;»")],
    49: [("ואיש איש אשר יעשה בזדון", "«And whosoever should do otherwise,»{fn:zadon}"),
         ("לעבור על אחת מאלה", "«or break any of these things,»"),
         ("ונשא עונו.", "«he should be punished.»")],
    50: [("וייטב הדבר בעיני העם", "«Thus it liked all the people»"),
         ("לעשות כדבר שמעון.", "«to deal with Simon, and to do as hath been said.»"),
         ("ושמעון הואיל להיות ראש הכוהנים", "«Then Simon accepted hereof, and was well pleased to be high priest,»"),
         ("ונשיא על כל קהל ישראל.",
          "«and captain and governor of the Jews and priests, ‹and to defend them all.›»{fn:ethnarch}")],
    51: [("ויצו העם לחרות את דברי הכתב הזה על לוחות נחושת",
          "«So they commanded that this writing should be put in tables of brass,»"),
         ("ולחברם ביציע הבית", "«and that they should be set up within the compass of the sanctuary»{fn:yatzia}"),
         ("לעיני כל העם.", "«in a conspicuous place;»")],
    52: [("ולתת את משנה הכתב אל אוצר הבית", "«Also that the copies thereof should be laid up in the treasury,»"),
         ("והייתה לשמעון ולבניו למשמרת עולם.",
          "«to the end that Simon and his sons might have them.» [lit., and it shall be for Shimon and his sons "
          "for an everlasting charge.]{fn:olam}")],
}

FN = {
    "year": "140 BCE.",
    "arsaces": "Josephus: “Arsaces, the king of the Parthians,” as every Parthian king was called, after the "
               "founder of the dynasty. Demetrius “lost all his army, and was himself taken alive” "
               "(<i>Antiquities</i> 13.5.11).",
    "mishmar": f"As Yosef held his brothers: {he('ויאסף אתם אל משמר')} (<i>Bereishis</i> 42:17). Arsaces later "
               "“freed him from his captivity” (<i>Antiquities</i> 13.8.4).",
    "shakta": "Here the book breaks into a song of praise (vv. 4–15). Fränkel opens it with the words that close "
              f"Yehoshua’s conquest: {he('והארץ שקטה ממלחמה')} (<i>Yehoshua</i> 11:23).",
    "ratzui": f"From the praise of Mordechai: {he('ורצוי לרב אחיו דרש טוב לעמו')} (<i>Esther</i> 10:3).",
    "chof": f"Yaakov’s blessing of Zevulun: {he('והוא לחוף אניות')} (<i>Bereishis</i> 49:13). Yonasan had taken "
            "Yafo (10:84), and Shimon garrisoned it (13:10).",
    "three": "Gezer (13:43–49), Beis Tzur (11:74–75) and the Akra (13:50–54).",
    "yevulah": f"The Torah’s blessing: {he('ונתנה הארץ יבולה ועץ השדה יתן פריו')} (<i>Vayikra</i> 26:4).",
    "zekeinim": f"Zechariah’s vision of Jerusalem restored: {he('עד ישבו זקנים וזקנות ברחבות ירושלם')} "
                "(<i>Zechariah</i> 8:4).",
    "ochel": f"Fränkel’s Shimon is Yosef, who stored food in the cities, {he('ויתן אכל בערים')} "
             f"(<i>Bereishis</i> 41:48), and Mordechai, {he('ושמעו הולך בכל המדינות')} (<i>Esther</i> 9:4).",
    "sheket": f"As was promised of Shlomo: {he('ושלום ושקט אתן על ישראל בימיו')} (<i>I Divrei HaYamim</i> "
              f"22:9). {he('צהלה ושמחה')} is the joy of Shushan (<i>Esther</i> 8:15).",
    "gefen": f"So in Shlomo’s days: {he('וישב יהודה וישראל לבטח איש תחת גפנו ותחת תאנתו')} (<i>I Melachim</i> "
             f"5:5); and in the end of days, {he('ואין מחריד')} (<i>Michah</i> 4:4).",
    "geus": f"{he('וגאות עריצים אשפיל')} (<i>Yeshayahu</i> 13:11). Demetrius was a captive (vv. 1–3), and the "
            "young Antiochus murdered (13:30).",
    "kaftzu": f"{he('וכל עולה קפצה פיה')}, “and all iniquity shuts its mouth” (<i>Tehillim</i> 107:42).",
    "shaashuim": f"{he('ותורתך שעשעי')}, “Your Torah is my delight” (<i>Tehillim</i> 119:174; so 119:77, 92).",
    "keren": f"{he('וירם קרן לעמו')}, “He has raised up a horn for His people” (<i>Tehillim</i> 148:14).",
    "luchos": "On brass, as the Senate wrote its reply to Yehudah (8:26). Fränkel’s words are those of Moshe at "
              f"Sinai: {he('ויקח ספר הברית ויקרא באזני העם')} (<i>Shemos</i> 24:7).",
    "patshegen": f"{he('פתשגן הכתב')}, “the copy of the writing,” is the Persian word of Megillas Esther "
                 "(<i>Esther</i> 3:14).",
    "acheinu": "As Areus had written: “the Lacedemonians and Jews are brethren” (12:22).",
    "divrei": f"Like the chronicles of Achashverosh: {he('ויכתב בספר דברי הימים לפני המלך')} (<i>Esther</i> 2:23).",
    "numenius": "The envoys Yonasan sent to Rome and Sparta (12:17); the Spartans’ answer reaches Shimon.",
    "magen": "The Greek has a thousand minas, which Brenton calls pounds; Fränkel has shekels. Shlomo’s shields "
             "of gold weighed three minas each (<i>I Melachim</i> 10:17). Josephus quotes a decree of the Roman "
             "Senate for Jewish envoys, among them “Numenius, the son of Antiochus,” who “brought a shield of "
             "gold, as a mark of confederacy”; he sets it under Hyrcanus II, about a century later "
             "(<i>Antiquities</i> 14.8.5).",
    "dror": f"The Torah’s words for the Yovel: {he('וקראתם דרור בארץ לכל ישביה')} (<i>Vayikra</i> 25:10).",
    "charus": f"{he('חרות על הלחת')} is said of the Tablets of the Covenant (<i>Shemos</i> 32:16). Mount Zion "
              "here is the Temple Mount (4:37).",
    "elul": "Late summer of 140 BCE. Elul is named in Scripture when Nechemiah’s wall was finished: "
            f"{he('ותשלם החומה בעשרים וחמשה לאלול')} (<i>Nechemiah</i> 6:15).",
    "saramel": "The Greek has here a word in Greek letters that is not Greek, <i>asaramel</i>. Brenton takes it "
               "for a place; Kahana’s Hebrew translation reads it as a title of Shimon, "
               f"{he('שר עם אל')}, “prince of the people of God.” Fränkel has neither, but “in Jerusalem,” and "
               f"the words of Moshe’s blessing: {he('ויהי בישרון מלך בהתאסף ראשי עם יחד')} "
               "(<i>Devarim</i> 33:5).",
    "yehoyariv": "The first of the priestly watches (2:1). The Talmud: when the First Temple was destroyed, "
                 f"{he('משמרתה של יהויריב היתה')}, the watch of Yehoyariv was serving, {he('וכן בשניה')}, and so "
                 "at the Second (<i>Taanis</i> 29a).",
    "mineged": f"Yotam’s words of Gideon: {he('וישלך את נפשו מנגד')} (<i>Shoftim</i> 9:17).",
    "neesaf": f"As the Torah says of Avraham: {he('ויאסף אל עמיו')} (<i>Bereishis</i> 25:8).",
    "chanichav": f"As Avraham went out to rescue Lot: {he('וירק את חניכיו')} (<i>Bereishis</i> 14:14).",
    "miskenos": f"{he('ערי מסכנות')}, store cities, like Pisom and Raamses (<i>Shemos</i> 1:11). Shimon took Beis "
                "Tzur in Yonasan’s day (11:74–75).",
    "sang": "Rahlfs’s Greek has “saw,” as Fränkel does; Brenton has “sang.” "
            f"{he('וכל מעשהו באמונה')} is said of God’s works (<i>Tehillim</i> 33:4).",
    "yosef": "Fränkel’s words are said of Yosef in Potiphar’s house (<i>Bereishis</i> 39:3).",
    "demetrius": "In his letter of 13:35–40, before his captivity.",
    "romaim": "Josephus: Shimon “did also himself make a league with the Romans” (<i>Antiquities</i> 13.7.3).",
    "navi": "Until a prophet should decide (see 4:45; 9:27). So Ezra put off the priests whose lineage was in doubt "
            f"{he('עד עמד כהן לאורים ולתמים')} (<i>Ezra</i> 2:63); and the Talmud says that is like saying "
            f"{he('עד שיחיו מתים ויבא משיח בן דוד')}, “until the dead live and Mashiach ben David comes” "
            "(<i>Sotah</i> 48b).",
    "katzin": f"As Gilad made Yiftach its leader: {he('וישימו העם אותו עליהם לראש ולקצין')} (<i>Shoftim</i> 11:11).",
    "bishmo": "As they had begun to do in the year 170 (13:42).",
    "argaman": "The kings had sent Yonasan purple and a golden buckle (10:20, 96; 11:67); now the people grant "
               "them to Shimon, and forbid them to anyone else (v. 48).",
    "yamreh": f"Israel’s pledge to Yehoshua: {he('כל איש אשר ימרה את פיך ולא ישמע את דבריך')} … {he('יומת')} "
              "(<i>Yehoshua</i> 1:18).",
    "zadon": "The Torah’s words for one who defies the Kohen and the judge: "
             f"{he('והאיש אשר יעשה בזדון לבלתי שמע אל הכהן')} (<i>Devarim</i> 17:12).",
    "ethnarch": "Brenton’s “governor” is the Greek <i>ethnarch,</i> ruler of the nation; Shimon is not called "
                "king. Rule and the High Priesthood are now joined in Shimon and his sons, and later this was "
                "challenged. The Talmud tells that at a feast of King Yannai a Sage said to him, "
                f"{he('רב לך כתר מלכות הנח כתר כהונה לזרעו של אהרן')}, “The crown of kingship is enough for you; "
                "leave the crown of priesthood to the seed of Aharon,” for it was said that his mother had been "
                "taken captive in Modiin; the rumor was looked into and not found true (<i>Kiddushin</i> 66a). "
                "Josephus tells the same of Shimon’s son Yochanan Hyrcanus, who was told to “lay down the high "
                "priesthood, and content thyself with the civil government of the people” (<i>Antiquities</i> "
                "13.10.5).",
    "yatzia": f"Fränkel’s {he('יציע')} is the structure built around the walls of Shlomo’s Beis HaMikdash "
              "(<i>I Melachim</i> 6:5).",
    "olam": f"Fränkel’s words recall the covenant with Pinchas: {he('והיתה לו ולזרעו אחריו ברית כהנת עולם')} "
            "(<i>Bamidbar</i> 25:13). The Ramban counts the Hasmoneans’ rule a sin, though "
            f"{he('היו חסידי עליון ואלמלא הם נשתכחו התורה והמצות מישראל')}, “they were saints of the Most "
            "High, and but for them the Torah and the mitzvos would have been forgotten in Israel”: the kingship "
            "belonged to the tribe of Yehudah, and perhaps also Kohanim were to serve and not to rule. Therefore, he says, "
            "the sons of Mattisyahu fell by the sword, and in the end his house was cut off (Ramban on "
            "<i>Bereishis</i> 49:10).",
}
