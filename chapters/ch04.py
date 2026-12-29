"""Chapter 4: Emmaus and Beis Tzur, and the purification and dedication of the Sanctuary."""
from chapters import he

SECTIONS = [(1, 11), (12, 22), (23, 34), (35, 50), (51, 59)]

INTROS = [
    "[The chapter of the dedication. Yehudah slips away from his camp by night, while Gorgias goes out to "
    "surprise it, and falls on the king’s army at Emmaus; the next year he defeats Lysias himself at Beis Tzur. "
    "Then the people go up to the ruined Sanctuary, purify it, build a new Altar, and dedicate it on the "
    "twenty-fifth of Kislev, three years to the day after the heathen defiled it, and ordain that the eight "
    "days of the dedication be kept every year.]",
    "[The battle of Emmaus. The army in the camp flees; Gorgias’s men, seeing their camp in flames, flee "
    "without a fight.]",
    "[Lysias himself marches on Judea, and is beaten at Beis Tzur.]",
    "[The purification of the Sanctuary.]",
    "[The dedication of the new Altar, and the eight days that Yehudah and all Israel ordained for every "
    "year after: Chanukah.]",
]

A = {
    1: [("ויקם גורגיאש לילה", "[Gorgias rose up] «‹and removed out of the camp› by night;»"),
        ("ויבחר חמשת אלפים איש רגלי ואלף פרשים.",
         "«Then took ‹Gorgias› five thousand footmen, and a thousand of the best horsemen,»")],
    2: [("ויקרבו בלאט אל מחנה היהודים", "[They drew near in secret] «To the end he might rush in upon the camp "
                                         "of the Jews,»"),
        ("להתנפל פתאום עליהם,", "«and smite them suddenly.»"),
        ("ואנשי המצודה היו להם לעיניים.", "«And the men of the fortress were his guides.»{fn:eyes}")],
    3: [("וישמע יהודה", "«Now when Judas heard thereof»"),
        ("ויקום עם אנשי צבאו", "«he himself removed, and the valiant men with him,»"),
        ("לרדת אל מחנה המלך אשר באמה,", "«that he might smite the king’s army which was at Emmaus,»"),
        ("ולהכותם בעודם נטושים על פני השדה.", "«While as yet the forces were dispersed from the camp.»")],
    4: [("ויהי כאשר הקריב גורגיאש לבוא אל מחנה יהודה,",
         "«In the mean season came Gorgias ‹by night› into the camp of Judas:»"),
        ("וירא כי אין איש,", "«and when he found no man there,»{fn:fires}"),
        ("וישתאה ויאמר, אך נסים הם לפנינו,", "[he wondered,] «for said he, These fellows flee from us»"),
        ("וייסע אחריהם ההרה.", "«he sought them in the mountains:»")],
    5: [("וכמו השחר עלה,", "«But as soon as it was day,»"),
        ("והנה יהודה בערבה,", "«Judas shewed himself in the plain»"),
        ("ושלושת אלפים איש בחור עמו,", "«with three thousand men,»"),
        ("ושריונות וחרבות לא היו להם עוד די מחסורם.",
         "«who nevertheless had neither armour nor swords to their minds.»{fn:armour}")],
    6: [("ויהי בראותם את מחנה הגויים כי עצום הוא,", "«And they saw the camp of the heathen, that it was strong»"),
        ("ואיש איש לבוש שריון קשקשים,", "«and well harnessed,» [every man clad in a coat of mail;]{fn:mail}"),
        ("וגם פרשים להם", "«and compassed round about with horsemen;»"),
        ("כולם מלומדי מלחמה, וייראו.", "«and these were expert of war.» [And they were afraid.]")],
    7: [("ויאמר יהודה אליהם,", "«Then said Judas to the men that were with him,»"),
        ("אל תיראו מפני המונם,", "«Fear ye not their multitude,»"),
        ("ואל תחפזו מפני רוב כוחם.", "«neither be ye afraid of their assault.»")],
    8: [("זכרו את אבותינו אשר הצילם ה׳ על ים סוף",
         "«Remember how our fathers were delivered» [by %H%] «in the Red sea,»"),
        ("ברדוף פרעה אחריהם ברכבו ובפרשיו.",
         "«when Pharaoh pursued them with an army.» [with his chariots and his horsemen.]{fn:sea}")],
    9: [("קומו נא ונצעק אל ה׳ אלוהינו", "«Now therefore let us cry unto heaven,» [to %H% our God,]"),
        ("לתת לנו חסד ורחמים,", "«if peradventure the Lord will have mercy upon us,»"),
        ("ויזכור את בריתו אשר כרת את אבותינו,", "«and remember the covenant of our fathers,»"),
        ("וישמיד את כל החיל הזה לעינינו.", "«and destroy this host before our face ‹this day:›»")],
    10: [("למען ידעו העמים כולם", "«That so all the heathen may know»"),
         ("כי ה׳ הוא האלוהים", "[that %H% is God,]{fn:yeda}"),
         ("הפודה את עמו ישראל מכל צרותיו.",
          "«that there is one who delivereth and saveth Israel.» [from all his troubles.]")],
    11: [("ויהי כי ראו הגויים את מחנה היהודים נוסעים לקראתם,",
          "«Then the strangers lifted up their eyes, and saw them coming over against them.»"),
         ("ויצאו גם הם מן המחנה, ויסעו במערכה לקראתם,", "«Wherefore they went out of the camp to battle;»"),
         ("ואנשי יהודה תוקעים בשופרות.", "«but they that were with Judas sounded their trumpets.»")],
    12: [("ויפגעו באויביהם,", "«So they joined battle,»"),
         ("וינגעו לפני בני ישראל,", "«and the heathen being discomfited» [before the Children of Israel]"),
         ("וינוסו דרך הערבה.", "«fled into the plain.»")],
    13: [("ויזנבו את הנחשלים בהם", "«Howbeit all the hindmost of them were slain ‹with the "
                                   "sword:›»{fn:stragglers}"),
         ("וידלקו אחריהם עד חצרון", "«for they pursued them unto» [Chetzron] (‹Gazera›),"),
         ("ועד שדה אדום מול אשדוד ויבנה,",
          "«and unto the plains of Idumea, and Azotus, and Jamnia,» i.e., Ashdod and Yavneh,"),
         ("ויפלו מהם כשלושת אלפים איש.", "«so that there were slain of them upon a three thousand men.»")],
    14: [("ויהי כי שב יהודה מרדוף אחריהם,", "«This done, Judas returned again ‹with his host› from pursuing "
                                            "them,»"),
         ("ויצווה את אנשיו לאמור.", "«And said to the people,»")],
    15: [("הישמרו לכם פן תפשטו על השלל אשר במחנה,", "«Be not greedy of the spoil» [in the camp,]"),
         ("כי לא כלתה עוד המלחמה.", "«inasmuch as there is a battle before us,»")],
    16: [("הנה גורגיאש וגדודיו לפנינו על ההר,", "«And Gorgias and his host are here by us in the mountain:»"),
         ("לכן עמדו על נפשכם במערכה,", "«but stand ye now against our enemies,»"),
         ("ואחרי הכותכם אותם", "«and overcome them,»"),
         ("תפשטו על השלל ואין מחריד.", "«and after this ye may boldly take the spoils.»")],
    17: [("עודנו מדבר,", "«As ‹Judas› was yet speaking these words,»"),
         ("והנה גדוד האויב נראה בראש ההר.", "«there appeared a part of them looking out of the mountain:»")],
    18: [("וישא גורגיאש את עיניו,", "[Gorgias lifted up his eyes:]"),
         ("וירא כי נסו אנשיו", "«Who when they perceived that ‹the Jews had put› their host to flight»"),
         ("וכי הוצת אש במחנה,", "«and were burning the tents;»"),
         ("כי הקיטור עלה השמיימה,", "«for the smoke that was seen» [rising heavenward]{fn:ai}"),
         ("ויראהו את אשר נעשה.", "«declared what was done:»")],
    19: [("ויהי בראותם את יהודה וחילו ערוכי מלחמה עומדים במערכה,",
          "«When therefore they perceived these things,» «and seeing also the host of Judas in the plain ready "
          "to fight,»"),
         ("וייבהלו מאוד,", "«they were sore afraid,»"),
         ("ויפנו עורף וינוסו אל ארץ הגויים.",
          "[they turned their backs:] «They fled every one into the land of strangers.»")],
    20: [("וישב יהודה ואנשיו אל המחנה, ויעוטו אל השלל,", "«Then Judas returned to spoil the tents,»"),
         ("ויבוזו זהב וכסף ובגדי תכלת וארגמן",
          "«where they got much gold, and silver, and blue silk, and purple of the sea,»"),
         ("ורכוש עד אין מספר.", "«and great riches.»{fn:shabbos}")],
    21: [("ואחרי כן שבו אל ארצם,", "«After this they went home,»"),
         ("ויהללו את ה׳ בשירים,", "«and sung a song of thanksgiving, and praised the Lord in heaven:»"),
         ("ויזמרו הודו לה׳ כי טוב כי לעולם חסדו.",
          "[singing, Give thanks to %H%,] «because it is good, because his mercy endureth forever.»{fn:hodu}")],
    22: [("ויהי ביום ההוא תשועה גדולה לישראל.", "«Thus Israel had a great deliverance that day.»")],
    23: [("והגויים מן יתר הפליטה", "«Now all the strangers that had escaped»"),
         ("באו אל ליזיאש ויספרו לו את הקורות אותם.", "«came and told Lysias what had happened:»")],
    24: [("וישמע ליזיאש,", "«Who, when he heard thereof,»"),
         ("ותפעם רוחו ויתעלף,", "«was confounded and discouraged,»"),
         ("כי ראה כי כשל כוחו בישראל", "«because neither such things as he would were done unto Israel,»"),
         ("וכי לא נפל הדבר כרצון המלך.", "«nor such things as the king commanded him were come to pass.»")],
    25: [("ויהי לתקופת השנה", "«The next year therefore following»"),
         ("וישב ליזיאש ויקהל ששים אלף איש בחור",
          "«Lysias gathered together threescore thousand choice men of foot,»"),
         ("וחמשת אלפים רוכבים בסוסים", "«and five thousand horsemen,»"),
         ("לכבוש את ירושלים.", "«that he might subdue them.» [to conquer Jerusalem.]")],
    26: [("ויעתק את מחנהו בארץ אדום", "«So they came into Idumea,»"),
         ("ויחן לפני בית צור.", "«and pitched their tents at Bethsura,»{fn:bethzur}")],
    27: [("ויצא יהודה לקראתו ועשרת אלפים איש אתו.", "«and Judas met them with ten thousand men.»")],
    28: [("וירא את מחנה האויב כי כבד הוא מאוד,", "«And when he saw that mighty army,»"),
         ("ויתפלל אל ה׳ ויאמר.", "«he prayed» [to %H%] «and said,»")],
    29: [("ברוך אתה ה׳ אלוהי ישראל וגואלו,", "«Blessed art thou,» [%H%, God of Israel,] «O Saviour of Israel,»"),
         ("אתה הכית את בן הענק ביד דוד עבדך,",
          "«who didst quell the violence of the mighty man by the hand of thy servant David,»"),
         ("ונתת את חיל הגויים ביד יונתן בן שאול ונושא כליו.",
          "«and gavest the host of strangers into the hands of Jonathan the son of Saul, and his armour "
          "bearer;»{fn:david}")],
    30: [("תנה גם עתה את המחנה הלזה ביד עמך ישראל,", "«Shut up this army in the hand of thy people Israel,»"),
         ("למען יבושו וייכלמו ברב כוחם והמונם.", "«and let them be confounded in their power and horsemen:»")],
    31: [("תן מורך בלבבם,", "«Make them to be of no courage,»{fn:morech}"),
         ("והפל עליהם אימה ופחד,", "«and cause the boldness of their strength to fall away,»"),
         ("שלח ידך בהם להומם ולאבדם.", "«and let them quake at their destruction:»")],
    32: [("למען יפלו בחרב אוהביך,", "«Cast them down with the sword of them that love thee,»"),
         ("וכל יודעי שמך יזמרו שירי תהילתך.",
          "«and let all those that know thy name praise thee with thanksgiving.»")],
    33: [("ויתגר בם יהודה", "«So they joined battle;»"),
         ("וינגף ליזיאש לפניו", "[and Lysias was struck down before him:] «even before them were they slain.»"),
         ("ויהיו המתים במגפה ההיא חמשת אלפים איש.",
          "«and there were slain ‹of the host of Lysias› about five thousand men,»")],
    34: [("וירא ליזיאש כי נסו אנשיו,", "«Now when Lysias saw his army put to flight,»"),
         ("והעברים אנשים מרי נפש הם", "«and the manliness of Judas’ soldiers,»{fn:marei}"),
         ("ונכונים למוות ולחיים כבני חיל,", "«and how they were ready either to live or die valiantly,»"),
         ("וישוב לאנטוכיא", "«he went into Antiochia,»"),
         ("לאסוף עוד חיל גדול מבראשונה,",
          "«and gathered together ‹a company of strangers,› and having made his army greater than it was,»"),
         ("ולצאת לקראת יהודה למלחמה.", "«he purposed to come again into Judea.»{fn:battles}")],
    35: [("וידבר יהודה ואחיו אל העם לאמור.", "«Then said Judas and his brethren,» [to the people,]")],
    36: [("הן האויב ניגף לפנינו,", "«Behold, our enemies are discomfited:»"),
         ("ועתה עלה נעלה", "«let us go up»{fn:naaleh}"),
         ("וטיהרנו את מקדש ה׳.", "«to cleanse ‹and dedicate› the sanctuary.»{fn:taher}")],
    37: [("וייקהלו כל אנשי הצבא", "«Upon this all the host assembled themselves together,»"),
         ("ויעלו יחדו על הר ציון.", "«and went up into mount Sion.»{fn:zion}")],
    38: [("ויהי בראותם את המקדש כי שמם,", "«And when they saw the sanctuary desolate,»"),
         ("ואת המזבח כי חולל,", "«and the altar profaned,»"),
         ("והדלתות שרופות באש", "«and the gates burned up,»"),
         ("והלשכות נהרסות,", "«yea, and the priests’ chambers pulled down;»"),
         ("ועשב השדה צמח בכל גבולו מסביב.",
          "«and shrubs growing in the courts ‹as in a forest, or in one of the mountains,›»{fn:shamem}")],
    39: [("ויקרעו את בגדיהם", "«They rent their clothes,»"),
         ("ויזרקו עפר על ראשם", "«and cast ashes upon their heads,»"),
         ("ויתאבלו מאוד.", "«and made great lamentation,»")],
    40: [("ויריעו בחצוצרות תרועה,", "«and blew an alarm with the trumpets,»"),
         ("ויפלו על פניהם", "«And fell down flat to the ground upon their faces,»"),
         ("ותעל שוועתם השמיימה.", "«and cried toward heaven.»")],
    41: [("ויצווה יהודה את גדוד אחד מאנשיו", "«Then Judas appointed certain men»"),
         ("לצור על המצודה", "«to fight against those that were in the fortress,»"),
         ("עד טהרם את המקדש.", "«until he had cleansed the sanctuary.»")],
    42: [("ויבחר מן הכוהנים אשר לא נטמאו", "«So he chose priests of blameless conversation,»"),
         ("ואשר לא עזבו את ברית אלוהיהם,", "«such as had pleasure in the law:»{fn:tzadok}"),
         ("ויצוום לטהר את המקדש", "«Who cleansed the sanctuary,»"),
         ("ולהשליך את האבנים אשר נטמאו", "«and bare out the defiled stones»"),
         ("אל מקום טמא.", "«into an unclean place.»{fn:tamei}")],
    43: [("ויראו את מזבח העולה כי חולל,", "[They saw] «the altar of burnt offerings, which was profaned;»"),
         ("ויועצו לב יחדו כדת מה לעשות.",
          "«And when as they consulted what to do with» [it, as the law required,]")],
    44: [("ותהי העצה היעוצה לנתוץ את המזבח עד רדתו,", "«They thought it best to pull it down,» [to the "
                                                       "ground,]"),
         ("לבלתי היות להם למכשול,", "«lest it should be a reproach to them,»"),
         ("יען כי חיללוהו זרים.", "«because the heathen had defiled it:»"),
         ("וייתצו אתו.", "«wherefore they pulled it down,»")],
    45: [("ויניחו את האבנים על הר הבית", "«And laid up the stones in the mountain of the temple»"),
         ("אל מקום פלוני אלמוני,", "«in a convenient place,»{fn:geniza}"),
         ("עד אשר יקום נביא בישראל", "«until there should come a prophet»{fn:navi}"),
         ("להורותם את אשר יעשון.", "«to shew what should be done with them.»")],
    46: [("ויקחו אבנים שלמות אשר לא עלה עליהן ברזל,",
          "«Then they took whole stones» [on which no iron had come,]"),
         ("ככתוב בתורת ה׳", "«according to the law,»{fn:shleimos}"),
         ("ויבנו מזבח חדש כתבנית הראשון.", "«and built a new altar according to the former;»")],
    47: [("וישובו לבנות את פרצי המקדש", "«And made up the sanctuary,» [rebuilding its breaches,]{fn:pirtzei}"),
         ("ואת כל אשר מבית להיכל,", "«and the things that were within the temple,»"),
         ("ויחטאו את החצר ואת כל אשר בו.", "«and hallowed the courts.»")],
    48: [("ויחדשו את כל כלי הקודש,", "«They made also new holy vessels,»{fn:kelim}"),
         ("וישימו את המנורה אל ההיכל", "«and into the temple they brought the candlestick,»"),
         ("ואת מזבח הקטורת", "«and the altar ‹of burnt offerings, and› of incense,»{fn:ketores}"),
         ("ואת שולחן הפנים.", "«and the table.»")],
    49: [("וישימו את הקטורת על המזבח,", "«And upon the altar they burned incense,»"),
         ("ועל המנורה העלו את נרותיה", "«and the lamps that were upon the candlestick they lighted,»{fn:oil}"),
         ("להאיר במקדש.", "«that they might give light in the temple.»")],
    50: [("ויתנו את לחם הפנים על השולחן,", "«Furthermore they set the loaves upon the table,»"),
         ("ואת הפרוכת המסך על הארון,", "«and spread out the veils,» [the screening curtain over the "
                                       "Ark;]{fn:aron}"),
         ("ותכל כל העבודה כאשר בתחילה.", "«and finished all the works which they had begun to make.»")],
    51: [("ויהי ביום החמישי ועשרים לחדש התשיעי הוא כסלו,",
          "«Now on the five and twentieth day of the ninth month, which is called the month Casleu,»"),
         ("בשנת שמונה וארבעים ומאה,", "«in the hundred forty and eighth year,»"),
         ("וישכימו בבוקר", "«they rose up betimes in the morning,»"),
         ("ויעלו עולות על המזבח החדש כמשפט.",
          "«And offered sacrifice according to the law upon the new altar of burnt offerings, ‹which they had "
          "made.›»")],
    52: [("ויחנכו את המזבח בעצם היום אשר טמאו אותו הגויים,",
          "«Look, at what time and what day the heathen had profaned it, even in that was it "
          "dedicated»{fn:sameday}"),
         ("ויהללו לה׳ בשירים ובכינורות בחלילים ובמצלצלים.",
          "[with praise to %H%,] «with songs, and citherns, and harps, and cymbals.»{fn:nechemyah}")],
    53: [("ויפלו על פניהם", "«Then ‹all the people› fell upon their faces,»"),
         ("וישתחוו לה׳", "«worshipping and praising the God of heaven,»"),
         ("על אשר נתן להם עוז ותשועה.", "«who had given them good success.»")],
    54: [("ויחוגו את חנוכת המזבח שמונת ימים,", "«And so they kept the dedication of the altar eight days»{fn:eight}"),
         ("ויעלו עולות ותודות בשמחת לבבם.",
          "«and offered burnt offerings with gladness, and sacrificed the sacrifice of deliverance and "
          "praise.»")],
    55: [("ויפארו את פני ההיכל בעטרות ובמגיני זהב",
          "«They decked also the forefront of the temple with crowns of gold, and with shields;»{fn:crowns}"),
         ("ויחטאו את השערים ואת לשכות הכוהנים,", "«and the gates and the chambers they renewed,»"),
         ("וישימו את הדלתות.", "«and hanged doors upon them.»")],
    56: [("ותהי שמחה גדולה בכל העם,", "«Thus was there very great gladness among the people,»"),
         ("כי גלל ה׳ את חרפת הגויים מעליהם.",
          "«for that the reproach of the heathen was put away.» [by %H%.]{fn:galal}")],
    57: [("ויצווה יהודה ואחיו וכל קהל ישראל",
          "«Moreover Judas and his brethren with the whole congregation of Israel ordained,»"),
         ("לחוג את חנוכת המזבח", "«that the days of the dedication of the altar should be kept in their season»"),
         ("ביום החמישה ועשרים לחדש כסלו", "«from the five and twentieth day of the month Casleu,»"),
         ("שמונת ימים מדי שנה בשנה", "«from year to year by the space of eight days,»"),
         ("בהלל ובתודה לה׳.", "«with mirth and gladness.» [with praise and thanksgiving to %H%.]{fn:hallel}")],
    58: [("ויבנו גם בעת ההיא חומות בצרות ומגדלים גבוהים",
          "«At that time also they builded up» «with high walls and strong towers»"),
         ("מסביב למקדש על הר ציון", "«round about,» [the Sanctuary on] «the mount Sion»"),
         ("למען לא יוסיפו הגויים עוד לשחתו כבראשונה.",
          "«lest the Gentiles should come and tread it down as they had done before.»")],
    59: [("ויתן יהודה מצב בתוכם, לשמור את המקדש,", "«And they set there a garrison to keep it,»"),
         ("ויבצר גם את בית צור", "«and fortified Bethsura ‹to preserve it;›»"),
         ("למען היות להם למבצר מנגד לאדום.", "«that the people might have a defence against Idumea.»{fn:walls}")],
}

BATTLES = r"""\fnfig{YEHUDAH’S FIRST FOUR BATTLES}{%
\setlength\tabcolsep{2pt}\renewcommand\arraystretch{1.15}%
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.74in}>{\raggedright\arraybackslash}p{0.96in}>{\raggedright\arraybackslash}p{0.40in}@{}}
\textbf{Against}&\textbf{Forces}&\textbf{Fell}\\\hline
Apollonius (3:10--12)&Gentiles, and a great host from Samaria&many\\\hline
Seron, at Beis Choron (3:13--24)&a mighty host, against Yehudah’s small company&about 800\\\hline
Lysias’s generals, at Emmaus (3:38--4:22)&40,000 foot and 7,000 horse, against 3,000&about 3,000\\\hline
Lysias, at Beis Tzur (4:23--34)&60,000 foot and 5,000 horse, against 10,000&about 5,000
\end{tabular}}{The numbers are the book’s.}"""

FN = {
    "eyes": "The men of the Akra, the fortress the king’s men built in the City of David (1:35); Josephus calls "
            "them “runagate Jews” (<i>Antiquities</i> 12.7.4). Fränkel’s "
            f"{he('היו להם לעיניים')} are Moshe’s words to Chovav, {he('והיית לנו לעינים')}, “you will be "
            "our eyes” (<i>Bamidbar</i> 10:31).",
    "fires": "Josephus: Yehudah’s men “had left many fires in their camp” and marched all night "
             "(<i>Antiquities</i> 12.7.4).",
    "armour": "So it was in Shaul’s war with the Philistines: "
              f"{he('ולא נמצא חרב וחנית ביד כל העם')}, “neither sword nor spear was found in the hand of any "
              "of the people” (<i>I Shmuel</i> 13:22). Josephus: “ill armed, by reason of their poverty” "
              "(<i>Antiquities</i> 12.7.4).",
    "mail": f"{he('שריון קשקשים')} is the armor of Goliath (<i>I Shmuel</i> 17:5), whom Yehudah recalls in v. 29.",
    "sea": f"Fränkel’s {he('ברכבו ובפרשיו')} are from %H%’s words at the sea: "
           f"{he('ואכבדה בפרעה ובכל חילו ברכבו ובפרשיו')}, “I will get Me glory over Pharaoh and all his host, "
           "his chariots and his horsemen” (<i>Shemos</i> 14:17), words Seron took up for his boast (3:14).",
    "yeda": "Shlomo prayed at the dedication of the First Temple "
            f"{he('למען דעת כל עמי הארץ כי')} %H% {he('הוא האלהים אין עוד')}, “that all the peoples of the "
            "earth may know that %H% is God; there is none else” (<i>I Melachim</i> 8:60); and "
            f"{he('פדה אלהים את ישראל מכל צרותיו')}, “redeem Israel, O God, out of all his troubles” "
            "(<i>Tehillim</i> 25:22).",
    "stragglers": f"Fränkel’s words recall Amalek, who {he('ויזנב בך כל הנחשלים אחריך')}, “struck at all the "
                  f"stragglers behind you” (<i>Devarim</i> 25:18). Fränkel names the place {he('חצרון')}; the Greek, "
                  "and Brenton after it, have Gazera, that is, Gezer, where the hills meet the coastal plain.",
    "ai": "So the men of Ai looked back, "
          f"{he('ויראו והנה עלה עשן העיר השמימה ולא היה בהם ידים לנוס הנה והנה')}, “and saw the smoke of the "
          "city rising to heaven, and they had no strength to flee this way or that” (<i>Yehoshua</i> 8:20).",
    "shabbos": "<i>II Maccabees</i>, which tells this campaign as Nicanor’s, adds that Yehudah’s men took the money "
               "of those who had come to buy them as slaves (see 3:40), broke off the pursuit because it was "
               "the eve of Shabbos, and kept Shabbos with praise and thanks; after Shabbos they gave of the "
               "spoil to the tortured, the widows and the orphans (8:25–28).",
    "hodu": "The refrain of <i>Tehillim</i> 136. Yehoshafat’s singers went out before his army singing "
            "“Give thanks to %H%, for His kindness endures forever” (<i>II Divrei HaYamim</i> 20:21), and the "
            "people sang "
            f"{he('כי טוב כי לעולם חסדו')} when the foundation of the Second Temple was laid (<i>Ezra</i> 3:11).",
    "bethzur": "Beis Tzur, on the road from Jerusalem south to Chevron, guarded the border of Idumea (v. 59); "
               "Rechavam fortified it (<i>II Divrei HaYamim</i> 11:7). <i>II Maccabees</i> tells of a siege "
               "of Beis Tzur by Lysias after the Temple was dedicated, in which a horseman in white, "
               "brandishing golden weapons, appeared at the head of Yehudah’s men (11:5–12).",
    "david": "Fränkel opens with David’s blessing, "
             f"{he('ברוך אתה')} %H% {he('אלהי ישראל אבינו')} (<i>I Divrei HaYamim</i> 29:10). The two "
             "victories are David’s over Goliath (<i>I Shmuel</i> 17) and Yonasan’s, with only his "
             "armor-bearer, over the Philistine garrison (<i>I Shmuel</i> 14:6–15), whose words Yehudah "
             "quoted at 3:18.",
    "morech": f"The words of the curse, {he('והבאתי מרך בלבבם')}, “I will bring faintness into their hearts” "
              "(<i>Vayikra</i> 26:36), and of the Song at the Sea, "
              f"{he('תפל עליהם אימתה ופחד')}, “terror and dread fall upon them” (<i>Shemos</i> 15:16).",
    "marei": f"Chushai’s words of David and his men: {he('גברים המה ומרי נפש המה')}, “they are mighty men, and "
             "embittered” (<i>II Shmuel</i> 17:8). Josephus: Lysias was “afraid of their desperate way of "
             "fighting, as if it were real strength” (<i>Antiquities</i> 12.7.5).",
    "battles": "He comes again, with the boy king, in chapter 6.",
    "naaleh": f"Calev’s words, {he('עלה נעלה וירשנו אתה')}, “let us go up at once and possess it” "
              "(<i>Bamidbar</i> 13:30).",
    "taher": "So Chizkiyahu’s Kohanim, after Achaz had closed the Temple, brought out its uncleanness, "
             f"{he('ויקדשו את בית')} %H% {he('לימים שמונה')}, “and sanctified the House of %H% in eight days” "
             "(<i>II Divrei HaYamim</i> 29:16–17).",
    "zion": "In this book Mount Zion is the Temple Mount; the City of David is the Akra (1:35).",
    "shamem": f"{he('על הר ציון ששמם שועלים הלכו בו')}, “for Mount Zion, which is desolate, foxes walk upon "
              "it” (<i>Eichah</i> 5:18). Josephus: “plants growing in the temple of their own accord” "
              "(<i>Antiquities</i> 12.7.6).",
    "tzadok": "In Yechezkel’s vision, the Kohanim who serve in the Sanctuary are the sons of Tzadok, "
              f"{he('אשר שמרו את משמרת מקדשי בתעות בני ישראל מעלי')}, “who kept the charge of My Sanctuary "
              "when the Children of Israel went astray from Me” (<i>Yechezkel</i> 44:15).",
    "tamei": "So the Torah commands for the stones of a house with <i>tzaraas:</i> "
             f"{he('והשליכו אתהן')} … {he('אל מקום טמא')}, “cast them … into an unclean place” "
             "(<i>Vayikra</i> 14:40).",
    "geniza": f"The Mishnah tells where: {he('בה גנזו בני חשמונאי את אבני המזבח ששקצום מלכי יון')}, “in it "
              "the Hasmoneans stored away the stones of the Altar that the kings of Greece had defiled,” the "
              "northeast chamber of the Beis HaMoked (<i>Middos</i> 1:6). The Talmud asks why they did not "
              "break them up or put them to common use: the Altar must be of whole stones, and no iron may be "
              "lifted on them (<i>Devarim</i> 27:5–6); and stones that had served on high were not fit for "
              "common use (<i>Avodah Zarah</i> 52b).",
    "navi": "The book comes back to this: there was great affliction “since the time that a prophet was not "
            "seen among them” (9:27), and Shimon is made leader “until there should arise a faithful prophet” "
            f"(14:45). The Mishnah sets aside a case it cannot decide in the same words: {he('יהא מונח עד שיבא אליהו')}, "
            "“let it lie until Eliyahu comes” (<i>Bava Metzia</i> 1:8).",
    "shleimos": f"{he('אבנים שלמות תבנה את מזבח')} %H% {he('אלהיך')}, “of whole stones you shall build the "
                f"Altar of %H% your God”; {he('לא תניף עליהם ברזל')}, “you shall lift up no iron upon them” "
                "(<i>Devarim</i> 27:5–6). The Mishnah: they dug below the virgin soil in the valley of Beis "
                f"Kerem and brought up whole stones, for {he('הברזל נברא לקצר ימיו של אדם והמזבח נברא להאריך ימיו של אדם')}, "
                "“iron was created to shorten man’s days, and the Altar to lengthen them” (<i>Middos</i> 3:4).",
    "pirtzei": f"The Mishnah: in the <i>soreg,</i> the low lattice around the Temple, "
               f"{he('שלש עשרה פרצות היו שם שפרצום מלכי יון')}, “there were thirteen breaches, which the kings of "
               "Greece had made”; when they were repaired, thirteen prostrations were ordained opposite them "
               "(<i>Middos</i> 2:3).",
    "kelim": "Antiochus had carried off the golden altar, the Menorah and the Table (1:23). The Talmud says "
             "that the Hasmoneans’ first Menorah was of iron spits covered with tin; when they grew richer "
             "they made it of silver, and then of gold (<i>Menachos</i> 28b).",
    "ketores": "The Greek names only the altar of incense, which stood in the Heichal with the Menorah and the "
               "Table; the Altar of burnt offerings stood outside, in the court (vv. 44–46).",
    "oil": "Of oil the book says nothing. The Talmud: when the Greeks entered the Heichal they defiled all the "
           "oil there, and the Hasmoneans found only one cruse sealed with the seal of the Kohen Gadol, "
           f"{he('ולא היה בו אלא להדליק יום אחד נעשה בו נס והדליקו ממנו שמונה ימים')}, “and it held enough to "
           "light for only one day; a miracle was done with it, and they lit from it for eight days” "
           "(<i>Shabbos</i> 21b).",
    "aron": f"Fränkel’s words are from the setting up of the Mishkan: {he('וישם את פרכת המסך ויסך על ארון העדות')} "
            "(<i>Shemos</i> 40:21). The Second Temple had no Ark: "
            f"{he('משניטל הארון אבן היתה שם מימות נביאים ראשונים')}, “after the Ark was taken away, a stone "
            "was there from the days of the early prophets” (<i>Yoma</i> 5:2).",
    "sameday": "On 25 Kislev of the year 145 the heathen had first sacrificed on the idol altar (1:53, 57); "
               "the new Altar was dedicated on the same day three years later, in 164 BCE, as Josephus also "
               "notes (<i>Antiquities</i> 12.7.6). <i>II Maccabees</i> counts two years (10:3, 5).",
    "nechemyah": "So the wall of Jerusalem was dedicated in Nechemyah’s day: "
                 f"{he('לעשת חנכה ושמחה ובתודות ובשיר מצלתים נבלים ובכנרות')}, “to keep the dedication with "
                 "gladness, with thanksgiving and with song, with cymbals, lutes and harps” (<i>Nechemyah</i> "
                 "12:27).",
    "eight": f"{he('זאת חנכת המזבח')}, “this was the dedication of the Altar,” the Torah says of the "
             "princes’ offerings when the Mishkan was set up (<i>Bamidbar</i> 7:84, 88), and this is the "
             "Torah reading of Chanukah (<i>Megillah</i> 3:6). Why eight days, asks the scholion of <i>Megillas "
             "Taanis,</i> when the dedications of Moshe and of Shlomo lasted seven (<i>II Divrei HaYamim</i> "
             "7:9)? Because the Hasmoneans were busy eight days building and plastering the Altar and repairing "
             "the vessels. <i>II Maccabees</i> says that they kept the eight days in the manner of Sukkos, "
             "remembering how they had spent Sukkos in the mountains and caves like beasts (10:6).",
    "crowns": "The Mishnah tells of golden chains in the roof of the Temple porch, by which young Kohanim "
              f"climbed to see the crowns, {he('והעטרות תהיה')} … {he('לזכרון בהיכל')} %H%, “and the crowns shall be a memorial in "
              "the Heichal of %H%” (<i>Middos</i> 3:8; <i>Zechariah</i> 6:14).",
    "galal": f"{he('היום גלותי את חרפת מצרים מעליכם')}, “this day I have rolled away the reproach of Egypt from "
             "you,” %H% said to Yehoshua when the people were circumcised at Gilgal (<i>Yehoshua</i> 5:9).",
    "hallel": "The Talmud: when the miracle was done, "
              f"{he('לשנה אחרת קבעום ועשאום ימים טובים בהלל והודאה')}, “the next year they fixed them and made "
              "them festivals with Hallel and thanksgiving” (<i>Shabbos</i> 21b); and <i>Al HaNissim</i>: "
              f"{he('וקבעו שמונת ימי חנכה אלו להודות ולהלל לשמך הגדול')}. Josephus: “from that time to this "
              "we celebrate this festival, and call it Lights” (<i>Antiquities</i> 12.7.7).",
    "walls": "Josephus says that Yehudah rebuilt “the walls round about the city” (<i>Antiquities</i> 12.7.7). "
             "Yehudah fights the sons of Esav, in Idumea, in the next chapter (5:3).",
}

FIGS = {"naaleh": BATTLES}
