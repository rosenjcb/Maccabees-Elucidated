"""Chapter 3: Yehudah's first victories, Antiochus goes east, and the assembly at Mizpah."""
from chapters import he

SECTIONS = [(1, 9), (10, 25), (26, 36), (37, 45), (46, 60)]

INTROS = [
    "[Yehudah takes his father’s place. After a poem in his praise, the chapter tells of his first victories, "
    "over Apollonius and over Seron at the ascent of Beis Choron. Antiochus, short of money, leaves for the "
    "east and charges Lysias to destroy Judea; Lysias sends a great army, which camps at Emmaus. Yehudah "
    "gathers the people at Mizpah to fast and pray, and makes ready for battle.]",
    "[The first battles: two royal commanders march against Yehudah, and both are routed.]",
    "[The king’s answer: Antiochus goes east, leaving Lysias to destroy Judea.]",
    "[Lysias’s generals camp at Emmaus with an army of forty-seven thousand. Slave dealers follow them, "
    "expecting captives to buy.]",
    "[At Mizpah, the old place of prayer, the people fast and lay their plight before %H%. Yehudah orders his "
    "army as the Torah commands.]",
]

A = {
    1: [("ויקם יהודה המכבי", "«Then ‹his son› Judas, called Maccabeus, rose up»"),
        ("תחת מתתיהו אביו.", "«in his stead», [in place of his father Mattisyahu].")],
    2: [("וכל אחיו וכל ההולכים אחרי אביו באו לעזרתו,",
         "«And all his brethren helped him, and so did all they that held with his father,»"),
        ("ויסעו ביד רמה להלחם באויביהם.",
         "[they set forth with a high hand] «and they fought ‹with cheerfulness› the battle ‹of Israel.›»")],
    3: [("ויהי כי־שינס כגבר חלציו",
         "[He girded his loins like a mighty man:] ‹and put on a breastplate as a giant, and girt his warlike "
         "harness about him,›{fn:poem}"),
        ("וייסך על עמו בחרבו ובקשתו,",
         "«‹and he made battles,› protecting the host with his sword.» [and with his bow;]"),
        ("וינחל כבוד וגדולה ליעקב.", "«So he gat his people great honour,» [and greatness for Yaakov.]")],
    4: [("מהיר במלאכתו כליש ביער,", "«In his acts he was like a lion,» [swift in his work, as a lion in the forest;]"),
        ("ודמיונו כאריה שואג לטרף.", "«and like a lion’s whelp roaring for his prey.»{fn:lion}")],
    5: [("רדף בזעם את זועמי עמו,",
         "«For he pursued the wicked, ‹and sought them out,›» [in fury, those who raged against his people;]"),
        ("ואש נשקו נשקה בעוכרימו.",
         "[the fire of his weapons blazed against them:] «and burnt up those that vexed his people.»")],
    6: [("פחדו ורגזו הזדים מפחדו,", "«Wherefore the wicked shrunk for fear of him,»"),
        ("ופועלי עוולה יחדו נאלחו,", "«and all the workers of iniquity were troubled,»"),
        ("כי תשועת עמו צלחה בימינו.", "«because salvation prospered in his hand.»")],
    7: [("מלכי לאומים שמעו וירגזון,", "«He grieved also many kings,» [kings of nations heard and trembled;]"),
        ("ויעקב שמח ועלז במעשיו,", "«and made Jacob glad with his acts,»"),
        ("על כן זיכרו לברכה עד עולם.", "«and his memorial is blessed for ever.»")],
    8: [("ויעבור בכל ערי יהודה", "«Moreover he went through the cities of Juda,»"),
        ("ויכרת כל רשעי ארץ,", "«destroying the ungodly out of them,»"),
        ("ויסר חרון אף ה׳ מישראל.", "«and turning away wrath» [of %H%] «from Israel:»{fn:charon}")],
    9: [("ויגדל שמו בקרב הארץ", "«So that he was renowned unto the utmost part of the earth,»"),
        ("וכל עשוק ורצוץ נקבצו אליו.",
         "«and he received unto him such as were ready to perish.» [All the oppressed and the crushed "
         "gathered to him.]")],
    10: [("ואפלוניוס הזעיק עם רב ועצום מן הגויים", "«Then Apollonius gathered the Gentiles together,»"),
         ("ומאנשי שמרון", "«and a great host out of Samaria,»"),
         ("לצאת בחרב לקראת ישראל.", "«to fight against Israel.»")],
    11: [("וישמע יהודה ויסע לקראתו,", "«Which thing when Judas perceived, he went forth to meet him,»"),
         ("ויכהו וימיתהו", "«and so he smote him, and slew him:»"),
         ("ויפלו חללים רבים,", "«many also fell down slain,»"),
         ("והשרידים ברחו לנפשם.", "«but the rest fled.»")],
    12: [("וישלול את שללם", "«Wherefore ‹Judas› took their spoils,»"),
         ("ויחגור את חרב אפלוניוס", "«and Apollonius’ sword also,»{fn:sword}"),
         ("ותהי לו לחרב נוקמת כל הימים.",
          "«and therewith he fought all his life long.» [It was to him an avenging sword.]")],
    13: [("וישמע סירון שר צבא ארם", "«Now when Seron, a prince of the army of Syria, heard say»"),
         ("כי נאספו כל יראי ה׳ אל יהודה,",
          "«that Judas had gathered unto him a multitude and company of the faithful» [all who feared %H%,]"),
         ("וכי נקבצו אליו עם רב למלחמה,", "«to go out with him to war;»"),
         ("ויאמר.", "«He said,»")],
    14: [("אכבדה ביהודה ובעמו",
          "[I will get glory over Yehudah and his people:]{fn:akabdah} «‹for I will go fight with› Judas and "
          "them that are with him,»"),
         ("ובכל בוזי דבר המלך,", "«who despise the king’s commandment.»"),
         ("לעשות לי שם בארץ", "«I will get me a name and honour in the kingdom;»")],
    15: [("ויאסור את רכבו,", "[He harnessed his chariot:] «So he made him ready to go up,»"),
         ("וחיל כבד מן הגויים עלו אתו", "«and there went with him a mighty host of the ungodly ‹to help "
                                        "him,›»"),
         ("להינקם בישראל,", "«and to be avenged of the children of Israel.»"),
         ("ויבוא עד מעלה בית חורון.", "«And when he came near to the going up of Bethhoron,»{fn:bethhoron}")],
    16: [("ויהודה יצא אך במתי מעט לקראתם.", "«Judas went forth to meet him with a small company:»")],
    17: [("ויהי בראותם את מחנה האויבים,", "«Who, when they saw the host coming to meet them,»"),
         ("ויאמרו", "«said ‹unto Judas,›»"),
         ("הנה אנחנו יוצאים במתי מעט,", "[Behold, we go out] «being so few,»"),
         ("ונפשנו יבשה מבלי אוכל,", "«seeing we are ready to faint with fasting ‹all this day?›»"),
         ("ואיך נעמוד לפני החיל הנורא הזה.", "«How shall we be able» «to fight against so great a multitude "
                                             "and so strong,»")],
    18: [("ויען יהודה ויאמר:", "«Unto whom Judas answered,»"),
         ("היד ה׳ תקצר לתת רבים ביד מעטים,",
          "«It is no hard matter for many to be shut up in the hands of a few;» [Is the hand of %H% too "
          "short?]"),
         ("ואם יש מעצור לו להושיע ברב או במעט.",
          "«and with the God of heaven it is all one, to deliver with a great multitude, or a small "
          "company:»{fn:yad}")],
    19: [("הן לה׳ התשועה,", "[Salvation is %H%’s:] «but strength cometh from heaven.»{fn:heaven}"),
         ("ורוב חיל לא ימלט.", "«For the victory of battle standeth not in the multitude of an host;»")],
    20: [("הם בוטחים על המונם ועל רוב חילם",
          "‹They come against us in much pride and iniquity› [trusting in their numbers and in their great "
          "army,]"),
         ("להשמידנו עם נשינו וטפנו", "«to destroy us, and our wives and children,»"),
         ("ולבוז את שללינו.", "«and to spoil us:»")],
    21: [("ואנחנו נעמוד על נפשנו", "[and we will stand up for our lives.]"),
         ("להילחם בעד חיינו ותורתנו.", "«But we fight for our lives and our laws.»")],
    22: [("לכן אל תיראון ואל תעצרון מפניהם,", "«and as for you, be ye not afraid of them.»"),
         ("כי השמד ישמידם ה׳ לעינינו.", "«Wherefore the Lord himself will overthrow them before our face:»")],
    23: [("ויהי ככלותו לדבר", "«Now as soon as he had left off speaking,»"),
         ("ויפול בחתף עליהם, בטרם ידעו בבואו,",
          "«he leapt suddenly upon them,» [before they knew he was coming,]"),
         ("ויך את סירון ואת עמו לפי חרב.", "«and so Seron and his host was overthrown before him.»")],
    24: [("וירדפם ממורד בית חורון עד הערבה,",
          "«And they pursued them from the going down of Bethhoron unto the plain,»"),
         ("ויפלו מהם שמונה מאות איש,", "«where were slain about eight hundred men of them;»"),
         ("והנשארים נסו אל ארץ פלשתים.", "«and the residue fled into the land of the Philistines.»")],
    25: [("ותיפול פחד יהודה ואחיו על כל העמים מסביב,",
          "«Then began the fear of Judas and his brethren, and an exceeding great dread, to fall upon the "
          "nations round about them:»"),
         ("ויספרו בגויים את מעשי יהודה הגדולים", "«and all nations talked of the battles of Judas.»"),
         ("ויגיעו עד אזני המלך.", "«Insomuch as his fame came unto the king,»")],
    26: [("ויהי כשמוע אנטיוכוס את הדברים האלה", "«Now when king Antiochus heard these things,»"),
         ("ותבער כאש חמתו", "«he was full of indignation:»"),
         ("וישלח בכל מדינות מלכותו", "«wherefore he sent and gathered together all the forces of his realm,»"),
         ("ויזעק חיל גדול ועצום מאוד.", "«even a very strong army.»")],
    27: [("ויפתח את אוצרו", "«He opened also his treasure,»"),
         ("וייתן לכל צבאו שכר שנה תמימה,", "«and gave his soldiers pay for a year,»"),
         ("ויצוום להיות נכונים יום יום.", "«commanding them to be ready whensoever he should need them.»")],
    28: [("וירא כי לא מצאה ידו די כסף,", "«Nevertheless, when he saw that the money of his treasures failed»"),
         ("וכי מעטו תרומות העם,", "«and that the tributes in the country were small,»"),
         ("יען כי פרוע הוא על דבר השערורייה אשר עשה בקרבו",
          "«because of the dissension and plague, which he had brought upon the land»"),
         ("נגד דתי הארץ הקדמוניות.", "«in taking away the laws which had been of old time;»")],
    29: [("ויירא פן תכבד עליו העבודה מנשוא כפעם בפעם,",
          "«He feared that he should not be able to bear the charges any longer, nor to have such gifts to "
          "give so liberally as he did before:»"),
         ("יען כי פיזר שכר ומתן מכל המלכים לפניו,",
          "«for he had abounded above the kings that were before him.»{fn:pizer}"),
         ("ויתעצב אל לבו.", "«Wherefore, being greatly perplexed in his mind,»")],
    30: [("ויוועץ ללכת אל ארץ פרס", "«he determined to go into Persia,»"),
         ("להרים את התרומות,", "«there to take the tributes of the countries,»"),
         ("למען הרבות לו כסף.", "«and to gather much money.»")],
    31: [("ויישאר אחריו איש מזרע המלוכה ושמו ליזיאש,",
          "«So he left Lysias, a nobleman, and one of the blood royal,»{fn:lysias}"),
         ("וישם אותו לפקיד על כל הארץ", "«to oversee the affairs of the king»"),
         ("מנהר פרת ועד קצה ארץ מצרים.", "«from the river Euphrates unto the borders of Egypt:»")],
    32: [("ואת בנו אנטיוכוס הפקיד על ידו לגדלו ולחנכו", "«And to bring up his son Antiochus,»"),
         ("עד שובו מארץ נכריה.", "«until he came again.» [from a foreign land.]")],
    33: [("ויחלק לו את מחצית החיל,", "«Moreover he delivered unto him the half of his forces,»"),
         ("ואת מחצית השנהבים,", "«and the elephants,» [half of them,]"),
         ("ויצווהו על כל אודותיו", "«and gave him charge of all things that he would have done,»"),
         ("ועל כל ארץ יהודה וירושלים.", "«as also concerning them that dwelt in Juda and Jerusalem:»")],
    34: [("לשלוח אנשי צבא לקראתם", "«To wit, that he should send an army against them,»"),
         ("ולהשמיד ולהכרית את שארית יהודה וירושלים,",
          "«to destroy and root out ‹the strength of Israel, and› the remnant» [of Yehudah and] «of "
          "Jerusalem,»"),
         ("ולמחות זכרם מתחת השמים.",
          "«and to take away their memorial ‹from that place;›» [from under the heavens;]{fn:zichram}")],
    35: [("ויצווה להושיב גויים בקרבה,", "«And that he should place strangers in all their quarters,»"),
         ("ולחלק את הארץ בגורל לכל בני הנכר.", "«and divide their land by lot.» [among the foreigners.]")],
    36: [("ויהי בשנת שבע וארבעים ומאה", "«the hundred forty and seventh year;»{fn:y147}"),
         ("וייקח המלך את מחצית כל חילו", "«So the king took the half of the forces that remained,»"),
         ("ויסע מאנטוכיא הבירה,", "«and departed from Antioch, his royal city,»"),
         ("ויעבור את נהר פרת", "«and having passed the river Euphrates,»"),
         ("לעלות אל הארצות העליונות.", "«he went through the high countries.»")],
    37: [("ויבחר לו ליזיאש", "«Then Lysias chose»"),
         ("מנכבדי הארץ ומקרובי המלך", "«mighty men of the king’s friends:»"),
         ("את תלמי בן דורימון ואת נקנור ואת גורגיאש.",
          "«Ptolemee the son of Dorymenes, Nicanor, and Gorgias,»{fn:generals}")],
    38: [("ויחלק להם ארבעים אלף איש רגלי,", "«And with them he sent forty thousand footmen,»"),
         ("ושבעת אלפים פרשים,", "«and seven thousand horsemen,»"),
         ("וישלחם אל ארץ יהודה לשחתה,", "«to go into the land of Juda, and to destroy it,»"),
         ("כאשר ציוה המלך", "«as the king commanded.»")],
    39: [("ויהי בנוסעם עם כל המחנה הזה,", "«So they went forth with all their power,»"),
         ("ויחנו ראשונה בערבה אשר על יד אמה.", "«and came and pitched by Emmaus in the plain country.»")],
    40: [("ויוודע הדבר לסוחרי הארץ מסביב,", "«And the merchants of the country, hearing the fame of them,»"),
         ("ויבואו אל המחנה וכסף רב בידם,",
          "«took silver ‹and gold› very much, ‹with servants,› and came into the camp»"),
         ("לקנות את שבויי העברים לעבדים,", "«to buy the children of Israel for slaves:»{fn:slaves}"),
         ("ויילוו אליהם עם רב מארם ומגויי הארץ מסביב.",
          "«a power also of Syria and» [of the nations round about,] ‹of the land of the Philistines› «joined "
          "themselves unto them.»")],
    41: [("וירא יהודה ואחיו כי הקצף הולך וגדל,", "«Now when Judas and his brethren saw that miseries were multiplied,»"),
         ("וכי קרב הצר אל קצה גבולי הארץ,", "«and that the forces did encamp themselves in their borders:»"),
         ("וגם שמעו את דבר המלך", "«for they knew how the king had given commandment»"),
         ("אשר אמר להכריתם מגוי.", "«to destroy the people, and utterly abolish them;»")],
    42: [("ויאמרו איש אל אחיו,", "«They said one to another,»"),
         ("הבה נעמוד בפרץ עמנו",
          "[Let us stand in the breach for our people:] «Let us restore the decayed fortune of our "
          "people,»{fn:peretz}"),
         ("ונלחמה בעד נפשנו ומקדשנו.", "«and let us fight for our people and the sanctuary.»")],
    43: [("וייקהלו קהל גדול", "«Then was the congregation gathered together,»"),
         ("ויחלצו למלחמה,", "«that they might be ready for battle,»"),
         ("ויתחננו אל ה׳ לתת להם ישועה ורחמים.",
          "«and that they might pray, and ask mercy and compassion.» [of %H%.]")],
    44: [("והעיר ירושלים הייתה שממה מאין יושב", "«Now Jerusalem lay void as a wilderness,»"),
         ("אין יוצא ואין בא מכל בניה,", "«there was none of her children that went in or out:»"),
         ("ומקדש ה׳ מחולל.", "«the sanctuary also was trodden down,»")],
    45: [("המצודה הייתה למושב זרים,",
          "«and aliens kept the strong hold; the heathen had their habitation in that place;»"),
         ("וכל כבוד גלה מיעקב,", "«and joy was taken from Jacob,»{fn:galah}"),
         ("קול חליל וכינור לא נשמע בכל הארץ.", "«and the pipe with the harp ceased.»")],
    46: [("ויתקבץ העם במצפה מול ירושלים,",
          "«Wherefore the Israelites assembled themselves together, and came to Maspha, over against "
          "Jerusalem;» i.e., Mizpah,"),
         ("כי מצפה לפנים מקום תפילה לישראל.",
          "«for in Maspha was the place where they prayed aforetime in Israel.»{fn:mizpah}")],
    47: [("ויצומו ביום ההוא", "«Then they fasted that day,»"),
         ("וילבשו שק", "«and put on sackcloth,»"),
         ("ויעלו עפר על ראשם", "«and cast ashes upon their heads,»"),
         ("ויקרעו את בגדיהם.", "«and rent their clothes,»")],
    48: [("ויפרשו את ספרי תורת ה׳", "«And laid open the book of the law,»"),
         ("אשר חפשו אותם הגויים להתוות בם את פסילי גילוליהם,",
          "«wherein the heathen had sought to paint the likeness of their images.»{fn:scrolls}"),
         ("וגם את פארי הכהונה הביאו שמה.", "«They brought also the priests’ garments,»")],
    49: [("ואת המעשרות ואת הביכורים", "«and the firstfruits, and the tithes:»"),
         ("ואת הנזירים אשר מלאו את ימי נזרם.",
          "«and the Nazarites they stirred up, who had accomplished their days.»{fn:nazir}")],
    50: [("ויצעקו בקול בכי אל ה׳ אלוהים ויאמרו:", "«Then cried they with a loud voice toward heaven, saying,»"),
         ("אהה אנה נפלט את אלה היום.", "«What shall we do with these, and whither shall we carry them away?»")],
    51: [("הן מקדשך לטמאה", "«For thy sanctuary is trodden down and profaned,»"),
         ("וכוהניך נרדפו וילבשו בושת.", "«and thy priests are in heaviness, and brought low.»{fn:boshes}")],
    52: [("כל העמים כולם קמו עלינו לכלותנו,", "«And lo, the heathen are assembled together against us to destroy us:»"),
         ("ולא נכחד ממך את אשר יזמו לעשות.", "«what things they imagine against us, thou knowest.»")],
    53: [("איככה נעמוד לפניהם", "«How shall we be able to stand against them,»"),
         ("אם לא תושיענו ימינך.", "«except thou, O God, be our help?»")],
    54: [("ויצווה יהודה ויתקעו בשופרות ויריעו תרועה,",
          "[Yehudah commanded, and] «Then sounded they with trumpets, and cried with a loud voice.»{fn:trumpets}"),
         ("ויתן ראשים על העם", "«‹And after this Judas› ordained captains over the people,»"),
         ("שרי מאות ושרי חמישים ושרי עשרות.",
          "«even captains ‹over thousands,› and over hundreds, and over fifties, and over tens.»{fn:captains}")],
    55: [("ויעבר קול במחנה לאמור:", "[They proclaimed through the camp:]"),
         ("מי האיש אשר בנה בית חדש ולא חנכו,", "«But as for such as were building houses,»"),
         ("או ארש אשה ולא לקחה,", "«or had betrothed wives,»"),
         ("או נטע כרם ולא חללו,", "«or were planting vineyards,»"),
         ("או איש אשר ירך לבבו —", "«or were fearful,»"),
         ("ילך וישוב לביתו,", "«those he commanded that they should return, every man to his own house,»{fn:coward}"),
         ("ככתוב בספר תורת ה׳.", "«according to the law.»{fn:exempt}")],
    56: [("ואחרי כן נסעו", "«So the camp removed,»"),
         ("ויטו את אוהליהם מנגד לאמה.", "«and pitched ‹upon the south side› of Emmaus.»")],
    57: [("וידבר יהודה אל העם לאמור.", "«And Judas said,»")],
    58: [("התקדשו למחר",
          "[Prepare yourselves for the morrow,] «and see that ye be in readiness against the morning,»"),
         ("והיו לבני חיל", "«‹arm yourselves,› and be valiant men,»"),
         ("להלחם באויביכם", "«that ye may fight with these nations,»"),
         ("אשר התקבצו להכריתנו ולאבד את מקדשנו.",
          "«that are assembled together against us to destroy us and our sanctuary:»")],
    59: [("כי טוב לנו למות במלחמה,", "«For it is better for us to die in battle,»"),
         ("מראות ברע אשר ימצא את עמנו ואת מקדשנו.",
          "«than to behold the calamities of our people and our sanctuary.»{fn:esther}")],
    60: [("וה׳ אלוהים את הטוב בעיניו יעשה.",
          "«Nevertheless, as the will of God is in heaven, so let him do.»{fn:yoav}")],
}

FN = {
    "poem": "The book breaks into a poem in Yehudah’s praise (vv. 3–9), and Fränkel answers with Scripture’s "
            f"language: {he('שינס כגבר חלציו')} recalls %H%’s words to Iyov, {he('אזר נא כגבר חלציך')}, "
            "“gird your loins like a man” (<i>Iyov</i> 38:3); and v. 7, "
            f"{he('זיכרו לברכה')}, <i>Mishlei</i> 10:7, {he('זכר צדיק לברכה')}, “the memory of the righteous "
            "is for a blessing.”",
    "lion": f"Yaakov blessed Yehudah, {he('גור אריה יהודה')}, “Yehudah is a lion’s whelp” (<i>Bereishis</i> "
            "49:9). Fränkel’s images are from <i>Michah</i> 5:7, "
            f"{he('כאריה בבהמות יער')}, “as a lion among the beasts of the forest,” and <i>Tehillim</i> 104:21, "
            f"{he('הכפירים שאגים לטרף')}, “the young lions roar for prey.”",
    "charon": f"The words of <i>Bamidbar</i> 25:4, {he('וישב חרון אף')} %H% {he('מישראל')}, “that the fierce "
              "anger of %H% may turn away from Israel,” said when Israel sinned at Baal Peor, before the zeal "
              "of Pinchas.",
    "sword": "So David took the sword of Goliath, whom he had slain: "
             f"{he('אין כמוה תננה לי')}, “there is none like it; give it to me” (<i>I Shmuel</i> 21:10). "
             f"Fränkel’s {he('חרב נוקמת')} recalls {he('חרב נקמת נקם ברית')}, “a sword that avenges the "
             "covenant” (<i>Vayikra</i> 26:25). Josephus calls Apollonius “the general of the Samaritan "
             "forces” (<i>Antiquities</i> 12.7.1).",
    "akabdah": f"Seron boasts in the words %H% spoke of Pharaoh: {he('ואכבדה בפרעה ובכל חילו')}, “I will "
               "get Me glory over Pharaoh and all his host” (<i>Shemos</i> 14:4).",
    "bethhoron": "The road from the coastal plain up to Jerusalem climbs through the pass of Beis Choron. There "
                 "Yehoshua routed the kings of the Emorites, pursuing them "
                 f"{he('דרך מעלה בית חורן')} and {he('במורד בית חורן')} (<i>Yehoshua</i> 10:10–11): the "
                 "“ascent” of this verse and the “descent” of v. 24.",
    "yad": f"Fränkel’s Yehudah answers in Scripture’s words: {he('היד ה׳ תקצר')}, %H%’s reply to Moshe "
           "(<i>Bamidbar</i> 11:23), and "
           f"{he('מעצור להושיע ברב או במעט')}, “nothing restrains %H% from saving by many or by few,” "
           "Yonasan’s words before he and his armor-bearer attacked the Philistine garrison (<i>I Shmuel</i> "
           "14:6).",
    "heaven": "Here and elsewhere the Greek says “heaven” for God (vv. 18, 19, 50, 60); Fränkel writes the "
              f"Name. {he('הן לה׳ התשועה')} recalls <i>Mishlei</i> 21:31, “salvation is %H%’s,” and "
              f"{he('ורוב חיל לא ימלט')}, <i>Tehillim</i> 33:17, {he('וברב חילו לא ימלט')}, “nor shall it "
              "deliver any by its great strength.”",
    "pizer": f"Daniel foretells of a king who would do what his fathers had not done: {he('בזה ושלל ורכוש להם יבזור')}, "
             "“he shall scatter among them plunder, spoil and wealth” (<i>Daniel</i> 11:24). Historians read "
             "these verses of Antiochus IV; Rashi, of Rome.",
    "lysias": "After the king’s death Lysias ruled in the name of his son, the young Antiochus V Eupator (6:19).",
    "zichram": f"Fränkel gives the king’s order the words of the commandment against Amalek: "
               f"{he('תמחה את זכר עמלק מתחת השמים')} (<i>Devarim</i> 25:19).",
    "y147": "165 BCE. Antiochus would not return: he died in the east two years later (6:18).",
    "generals": "In <i>II Maccabees</i> the order comes from Ptolemy, governor of Coele-Syria and Phoenicia: "
                "he sent Nicanor son of Patroclus, “one of the king’s chief friends,” at the head of no fewer "
                "than twenty thousand men, and with him Gorgias, a general experienced in war (8:8–9).",
    "slaves": "<i>II Maccabees</i> explains: Nicanor meant to raise the two thousand talents the king owed the "
              "Romans by selling the Jews he captured, and invited the coastal cities to buy them, at ninety "
              "slaves for a talent (8:10–11). Josephus says that the merchants brought bonds to bind the "
              "prisoners (<i>Antiquities</i> 12.7.3).",
    "peretz": f"As Moshe {he('עמד בפרץ לפניו')}, “stood in the breach before Him,” to turn away His wrath "
              "(<i>Tehillim</i> 106:23).",
    "galah": f"The cry when the Ark was captured: {he('גלה כבוד מישראל')}, “the glory is departed from "
             "Israel” (<i>I Shmuel</i> 4:21–22).",
    "mizpah": "Mizpah, in the land of Binyamin, north of Jerusalem. When the Philistines threatened Israel, "
              f"Shmuel said there, {he('קבצו את כל ישראל המצפתה ואתפלל בעדכם')}, “gather all Israel to "
              f"Mizpah, and I will pray for you”; {he('ויצומו ביום ההוא')}, “and they fasted on that day” — "
              "Fränkel’s words in v. 47 — and %H% thundered against the Philistines, and they were routed "
              "(<i>I Shmuel</i> 7:5–11).",
    "scrolls": "In the persecution the king’s men burned the Torah scrolls they found (1:54). The Greek of this "
               "verse is obscure: “the book of the law, concerning which the gentiles searched out the "
               "likenesses of their idols.” Brenton and Fränkel both take it that the gentiles drew the images "
               "of their gods in the scrolls.",
    "nazir": "None of these could be used as the Torah prescribes while the Sanctuary was defiled. The priestly "
             "garments were for the service; tithes and offerings were to be brought to the place %H% would "
             "choose (<i>Devarim</i> 12:5–6), and the first fruits set before the Altar (<i>Devarim</i> 26:2); "
             "and a nazir could not end his term without bringing his offerings to the Sanctuary "
             "(<i>Bamidbar</i> 6:13–18). So they brought them all to Mizpah and cried, “What shall we do with "
             "these?”",
    "boshes": f"<i>Tehillim</i> 132 prays, {he('כהניך ילבשו צדק')}, “may Your Kohanim be clothed in "
              f"righteousness” (v. 9), and promises, {he('אויביו אלביש בשת')}, “his enemies I will clothe in "
              "shame” (v. 18). Here it is Israel’s Kohanim who are clothed in shame.",
    "trumpets": "So the Torah commands: when you go to war against an enemy that oppresses you, "
                f"{he('והרעתם בחצצרות')}, “you shall sound the trumpets, and you shall be remembered before %H% "
                "your God” (<i>Bamidbar</i> 10:9). The Rambam counts it a positive commandment "
                f"{he('לזעוק ולהריע בחצוצרות על כל צרה שתבא על הצבור')}, “to cry out and sound the trumpets "
                "over every trouble that comes upon the community” (<i>Hilchos Taaniyos</i> 1:1).",
    "captains": "The divisions Yisro proposed to Moshe: "
                f"{he('שרי אלפים שרי מאות שרי חמשים ושרי עשרת')} (<i>Shemos</i> 18:21). Josephus: “he set "
                "them in their ancient order of battle used by their forefathers” (<i>Antiquities</i> 12.7.3).",
    "exempt": "<i>Devarim</i> 20:5–8. The Mishnah limits these exemptions to a discretionary war; in a war of "
              f"mitzvah {he('הכל יוצאין אפילו חתן מחדרו וכלה מחופתה')}, “all go out, even a bridegroom "
              "from his chamber and a bride from her canopy” (<i>Sotah</i> 8:7). Among wars of mitzvah the "
              f"Rambam counts {he('עזרת ישראל מיד צר שבא עליהם')}, “helping Israel against an enemy that "
              "has come upon them” (<i>Hilchos Melachim</i> 5:1).",
    "coward": "Josephus: he sent them home “that they might not fight in a cowardly manner, out of an "
              "inordinate love of life” (<i>Antiquities</i> 12.7.3).",
    "esther": f"Esther’s plea to the king: {he('כי איככה אוכל וראיתי ברעה אשר ימצא את עמי')}, “for how can I "
              "bear to see the evil that shall befall my people?” (<i>Esther</i> 8:6).",
    "yoav": "So Yoav said to Avishai before the battle with Aram and Ammon: "
            f"{he('חזק ונתחזק בעד עמנו ובעד ערי אלהינו')}, “be strong, and let us show ourselves strong for "
            "our people and for the cities of our God, and %H% will do what is good in His eyes” (<i>II "
            "Shmuel</i> 10:12). Compare v. 42.",
}
