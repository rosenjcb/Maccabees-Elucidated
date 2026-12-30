"""Chapter 13: Shimon takes command; Tryphon kills Yonasan; the tomb at Modin; Judea freed of tribute in the
year 170; Gazara; the men of the Akra surrender on 23 Iyar."""
from chapters import he

SECTIONS = [(1, 10), (11, 19), (20, 29), (30, 40), (41, 42), (43, 49), (50, 56)]

INTROS = [
    "[Tryphon marches on Judea with Yonasan in chains. Shimon rallies the people, who make him their leader, "
    "and he hurries to finish the walls of Jerusalem. Tryphon asks a hundred talents and two of Yonasan’s sons "
    "as the price of his release; Shimon, who knows it is a trick, pays, so that none can say he let his "
    "brother die. Tryphon keeps Yonasan; a heavy snow stops his night march to the Akra; he kills Yonasan and "
    "goes home. Shimon buries his brother at Modin under a great monument. Tryphon murders the young Antiochus "
    "and takes the crown, and Shimon turns to Demetrius, who frees Judea of tribute. In the year 170 the yoke of "
    "the nations is lifted, and documents are dated by Shimon’s years. Shimon takes Gazara, and the starving "
    "men of the Akra surrender. On 23 Iyar of the year 171 the Jews enter it with palm branches and songs, and "
    "Shimon orders the day kept every year.]",
    "[Tryphon’s ransom.]",
    "[The snow. Yonasan is killed and buried at Modin.]",
    "[Tryphon kills the young king. Demetrius’s letter to Shimon.]",
    "[The year 170: the yoke is lifted.]",
    "[Shimon takes Gazara.]",
    "[The men of the Akra surrender.]",
]

A = {
    1: [("וישמע שמעון כי אסף טריפון חיל גדול", "«Now when Simon heard that Tryphon had gathered together a great host»"),
        ("לצבוא על ארץ יהודה ולשחתה.", "«to invade the land of Judea, and destroy it,»")],
    2: [("וכי נמוגו כל יושבי הארץ,",
         "«And saw that the people was in great trembling and fear,» [lit., that all the inhabitants of the land "
         "melted away,]{fn:namogu}"),
        ("ויקם ויעל ירושלימה ויאסוף את העם", "«he went up to Jerusalem, and gathered the people together,»"),
        ("וידבר על לבם ויאמר.", "«And gave them exhortation, saying,» [lit., spoke to their hearts]")],
    3: [("אתם ידעתם את אשר עשיתי אני ואחי וכל בית אבי",
         "«Ye yourselves know what great things I, and my brethren, and my father’s house, have done»"),
        ("בעד תורת ה׳ ומקדשו,", "«for the laws and the sanctuary,» [lit., for the Torah of %H% and His Sanctuary,]"),
        ("וגם ידעתם את המלחמות אשר נלחמנו, וכל התלאות אשר מצאונו.",
         "«the battles also and troubles which we have seen.»{fn:speech}")],
    4: [("ראו כי כל אחי שכלה החרב בעבור ישראל",
         "«By reason whereof all my brethren are slain for Israel’s sake,» [lit., See, the sword has bereaved me "
         "of all my brothers]"),
        ("ואותר רק אני לבדי.", "«and I am left alone.»{fn:levadi}")],
    5: [("ועתה חלילה לי משמור את נפשי לעת צרה",
         "«Now therefore be it far from me, that I should spare mine own life in any time of trouble:»"),
        ("כי לא טוב אנוכי מאחי.", "«for I am no better than my brethren.»{fn:better}")],
    6: [("כי אם קום אקום לנקום את נקמת עם ה׳ ומקדשו,",
         "«Doubtless I will avenge my nation, and the sanctuary,» [lit., the people of %H% and His "
         "Sanctuary,]{fn:nekamah}"),
        ("ואת נקמת נשינו וטפנו", "«and our wives, and our children:»"),
        ("מאת הגויים אשר התאספו מסביב למחות את שמנו בשנאתם אותנו.",
         "«for all the heathen are gathered to destroy us of very malice.» [lit., to blot out our name in their "
         "hatred of us.]")],
    7: [("ויהי כשומעם את הדברים האלה,", "«Now as soon as the people heard these words,»"),
        ("ותחי רוח העם,", "«their spirit revived.»{fn:ruach}"),
        ("ויענו פה אחד ויאמרו,", "«And they answered with a loud voice, saying,» [lit., with one mouth,]"),
        ("היה אתה לנגיד עלינו תחת יהודה ויונתן אחיך.",
         "«Thou shalt be our leader instead of Judas and Jonathan thy brother.»{fn:leader}")],
    8: [("ועתה צא ולחם את לוחמינו,",
         "«Fight thou our battles,» [lit., go out and fight those who fight us,]{fn:milchamteinu}"),
        ("ושמענו ועשינו ככל אשר תצווה עלינו.", "«and whatsoever, thou commandest us, that will we do.»")],
    9: [("וישמע שמעון כל אנשי חיל", "«So then he gathered together all the men of war,»"),
        ("וימהר לבנות את חומות ירושלים", "«and made haste to finish the walls of Jerusalem,»{fn:shur}"),
        ("ולחזק את העיר מסביב.", "«and he fortified it round about.»")],
    10: [("וישלח את יונתן בן אבשלום בחיל כבד לצבא על יפו",
          "«Also he sent Jonathan the son of Absalom, and with him a great power, to Joppa:»{fn:yafo}"),
         ("ויגרש את יושבי העיר ויאחז בה.", "«who casting out them that were therein remained there in it.»")],
    11: [("וטריפון נסע בחיל גדול מעכו להתנפל על ארץ יהודה",
          "«So Tryphon removed from Ptolemais with a great power to invade the land of Judea,»"),
         ("וינהג את יונתן אתו אסור בנחושתיים.",
          "«and Jonathan was with him in ward.» [bound in bronze fetters.]{fn:nechushtayim}")],
    12: [("ושמעון חנה נכחו בערבה אשר על פני חדידה.",
          "«But Simon pitched his tents at Adida, over against the plain.»{fn:adida}")],
    13: [("ויהי כשמוע טריפון כי שמו את שמעון לפקיד תחת יונתן אחיו,",
          "«Now when Tryphon knew that Simon was risen up instead of his brother Jonathan,»"),
         ("וכי גם קרב להלחם אתו,", "«and meant to join battle with him,»"),
         ("וישלח אליו מלאכים לאמור.", "«he sent messengers unto him, saying,»")],
    14: [("החזק החזקתי ביונתן אחיך,", "«Whereas we have Jonathan thy brother in hold,»"),
         ("עקב אשר שלח ידו באוצר המלך בפקודת משמרתו.",
          "«it is for money that he is owing unto the kings treasure, concerning the business that was committed "
          "unto him.» [lit., because he laid his hand on the king’s treasury in his office.]{fn:shalach}")],
    15: [("ועתה בשלחך לי מאת ככר כסף", "«Wherefore now send an hundred talents of silver,»"),
         ("ושני בניו לבני ערובה,", "«and two of his sons for hostages,»"),
         ("לבל יפשע בי אם אשלחנו לחופשי,", "«that when he is at liberty he may not revolt from us,»"),
         ("השב אשיבנו לך.", "«and we will let him go.»")],
    16: [("ויצווה שמעון לשלוח לו את הכסף ואת הילדים,",
          "«Hereupon Simon,» [ordered the money and the children sent,]"),
         ("אף כי ידע כי בנבלה ידבר,", "«albeit he perceived that they spake deceitfully unto him»{fn:nevalah}"),
         ("ויעש כן", "«yet sent he the money and the children,»"),
         ("לבל ילונו עליו העם לאמור:",
          "«lest peradventure he should procure to himself great hatred of the people: Who might have said,»")],
    17: [("יונתן נהרג על ידו", "[Yonasan was killed because of him:]"),
         ("יען כי לא שלח לו את הכסף ואת הילדים לפדיון נפשו.",
          "«Because I sent him not the money and the children, therefore is Jonathan dead.» [lit., because he did "
          "not send the money and the children for his ransom.]{fn:pidyon}")],
    18: [("ויהי אחרי שלחו את הילדים ואת מאת הכיכר", "«So he sent them the children and the hundred talents:»"),
         ("ויחל טריפון את דברו", "«howbeit Tryphon dissembled»{fn:yachel}"),
         ("ולא שלח את יונתן.", "«neither would he let Jonathan go.»")],
    19: [("ויסע הלוך וקרב אל ארץ יהודה לשחתה,", "«And after this came ‹Tryphon› to invade the land, and "
                                                "destroy it,»"),
         ("ויתהלך מנגד לארץ דרך אדר,", "«going round about by the way that leadeth unto Adora:»{fn:adora}"),
         ("ושמעון הלך למולו אל כל מקום אשר פנה שם.",
          "«but Simon ‹and his host› marched against him in every place, wheresoever he went.»")],
    20: [("ואנשי המצודה שלחו אל טריפון לאמור.", "«Now they that were in the tower sent messengers unto Tryphon,»")],
    21: [("מהר ובא בסתר דרך המדבר אלינו",
          "«to the end that he should hasten his coming unto them by the wilderness,» [lit., Hurry, and come to "
          "us secretly by way of the wilderness,]"),
         ("למען נצטייד כי אפסה כל מחיה.",
          "«and send them victuals.» [lit., that we may take provisions, for all food is gone.]")],
    22: [("וימהר טריפון ויאסוף את כל פרשיו לשלחם,", "«Wherefore Tryphon made ready all his horsemen to come that night:»"),
         ("ויעצרו מלכת כי ירד בלילה ההוא שלג רב מן השמים.",
          "«but there fell a very great snow, by reason whereof he came not.»{fn:snow}")],
    23: [("ויפן משם וישם את פניו גלעדה.", "«So he departed, and came into the country of Galaad.»")],
    24: [("ויהי בבואו לפני בית שאן,", "«And when he came near to» [Beis Shean] (‹Bascama›),{fn:baskama}"),
         ("ויהרוג את יונתן ויקבר שם,", "«he slew Jonathan, who was buried there.»"),
         ("ואחרי כן שב אל ארצו.", "«Afterward ‹Tryphon› returned and went into his own land.»")],
    25: [("וישלח שמעון לקחת את עצמות אחיו,", "«Then sent Simon, and took the bones of ‹Jonathan› his "
                                             "brother,»{fn:atzamos}"),
         ("ויקבור אותם אל קבורת אבותיו במודעית.", "«and buried them in Modin, the city of his fathers.»")],
    26: [("ויספדו לו כל בית ישראל,", "«And all Israel made great lamentation for him,»{fn:hesped}"),
         ("ויבכו אותו ימים רבים.", "«and bewailed him many days.»")],
    27: [("ויקם שמעון על קברות אבותיו ואחיו מצבה גדולה,",
          "«Simon also built a monument upon the sepulchre of his father and his brethren, and raised it aloft to "
          "the sight,»"),
         ("אבנים מהוקצעות משני עבריהן,", "«with hewn stone behind and before.»"),
         ("ויצג עליה שבעה עמודים אחד מול אחד:", "«Moreover he set up seven pyramids, one against another,»{fn:seven}"),
         ("לאביו ולאמו ולארבעה אחיו.", "«for his father, and his mother, and his four brethren.»")],
    28: [("ויקף אותם קרנות גבוהות מעשה מקלעות,",
          "«And in these he made cunning devices, about the which he set great pillars,»{fn:miklaos}"),
         ("ועליהן מפותחים כל כלי מלחמה לזכר עולם,",
          "«and upon the pillars he made all their armour for a perpetual memory,»"),
         ("וגם תבנית אניות מחוטבות", "«and by the armour ships carved,»"),
         ("הנשקפות על פני הים.", "«that they might be seen of all that sail on the sea.»")],
    29: [("והמצבה הזאת במודעית עד היום הזה.",
          "«This is the sepulchre which he made at Modin, and it standeth yet unto this day.»")],
    30: [("וטריפון ארב במרמה לנפש אנטיוכוס הנער", "«Now Tryphon dealt deceitfully with the young king Antiochus,»"),
         ("ויהי בהיותם בדרך ויקם עליו וימיתהו.",
          "«and slew him.» [lit., when they were on the way, he rose up against him and killed him.]{fn:kayin}")],
    31: [("וישם את כתר אסיא בראשו,", "«‹And he reigned in his stead,› and crowned himself king of Asia,»"),
         ("וירוצץ את העם במאוד מאוד.", "«and brought a great calamity upon the land.»")],
    32: [("ושמעון החזיק את מבצרי ארץ יהודה,", "«Then Simon built up the strong holds in Judea,»"),
         ("ויסובב אותם חומות בצורות ומגדלים גבוהים דלתיים ובריח,",
          "«and fenced them about with high towers, and great walls, and gates, and bars,»{fn:bariach}"),
         ("וימלא את מסכנותיהם בר ואוכל.", "«and laid up victuals therein.»")],
    33: [("ויבחר שמעון אנשים,", "«Moreover Simon chose men,»"),
         ("וישלח אותם אל דימיטריוס ויבקש ממנו להסיר את המשאות מעל הארץ,",
          "«and sent to ‹king› Demetrius, to the end he should give the land an immunity,»"),
         ("כי כל מעשי טריפון רק שוד וחמס.", "«because all that Tryphon did was to spoil.»")],
    34: [("ויען דימיטריוס ויכתוב לו כדברים האלה.", "«Unto whom ‹king› Demetrius answered and wrote after this "
                                                   "manner:»")],
    35: [("המלך דימיטריוס לשמעון הכהן הגדול ואוהב המלך,", "«King Demetrius unto Simon the high priest, and friend of kings,»"),
         ("ולזקני העם, ולכל בית יהודה שלום.", "«as also unto the elders and nation of the Jews, sendeth greeting:»")],
    36: [("הנה לקחתי את עטרת הזהב ואת אדרת הארגמן אשר שלחתם אלי,",
          "«The golden crown, and the scarlet robe, which ye sent unto us, we have received:»{fn:baine}"),
         ("והנני נכון לתת להם את בריתי שלום.",
          "«and we are ready to make a stedfast peace with you, yea,»{fn:berisi}")],
    37: [("וציוויתי לכל פקידי ארצותי", "«and to write unto our officers,»"),
         ("לנטוש כל משא אשר אסיר מעליכם.", "«to confirm the immunities which we have granted.»")],
    38: [("והקימותי את אשר הבטחתי לכם,", "«And whatsoever covenants we have made with you shall stand;»"),
         ("והערים הבצורות אשר בניתם תהיינה לכם לצמיתות.",
          "«and the strong holds, which ye have builded, shall be your own.»")],
    39: [("ונשאתי לכם כל מעל אשר מעלתם בי עד היום הזה,",
          "«As for any oversight or fault committed unto this day, we forgive it,»"),
         ("ואת מנת המלך", "«and the crown tax also, which ye owe us:»{fn:kelila}"),
         ("ואת התרומות אשר הורמו מירושלים שמוט אשמוט את ידי.",
          "«and if there were any other tribute paid in Jerusalem, it shall no more be paid.»")],
    40: [("וכל איש בכם אשר יכשר להסתפח אל עבודתי יספח,",
          "«And look who are meet among you to be in our court, let then be enrolled,»"),
         ("והיה אך שלום ורעות בינינו.", "«and let there be peace betwixt us.»")],
    41: [("ויהי בשנת שבעים ומאה,", "«in the hundred and seventieth year»"),
         ("וישבר עול הגויים מעל בני ישראל.", "«Thus the yoke of the heathen was taken away from Israel».{fn:year}")],
    42: [("ומאז החלו לכתוב בדברי הימים ובכל ספריהם,",
          "«Then the people of Israel began to write in their instruments and contracts,»"),
         ("בשנה הראשונה לשמעון הכהן הגדול שר ונשיא ליהודים.",
          "«In the first year of Simon the high priest, the governor and leader of the Jews.»{fn:shetaros}")],
    43: [("ויהי בימים ההם וייחן שמעון על גזר ויקף את העיר,",
          "«In those days Simon camped against» [Gezer] (‹Gaza›) «and besieged it round about;»{fn:gezer}"),
         ("ואחרי הגישו כלי מפץ לקראתה", "«he made also an engine of war, and set it by the city,»"),
         ("וילכוד המגדל.", "«and battered a certain tower, and took it.»")],
    44: [("ויהי כי ירדו אנשי המגדל אל תוך העיר,", "«And they that were in the engine leaped into the city;»"),
         ("ותהי מהומה גדולה בקרב העם.", "«whereupon there was a great uproar in the city:»")],
    45: [("ויעלו כולם אנשים ונשים וטף על החומות", "«and climbed upon the walls with their wives and children,»"),
         ("ויקרעו את בגדיהם,", "«Insomuch as the people of the city rent their clothes,»"),
         ("ויקראו בקול גדול אל שמעון, אהה תן לנו ימינך.",
          "«and cried with a loud voice, beseeching Simon to grant them peace.» [lit., Alas, give us your right "
          "hand.]")],
    46: [("ויאמרו אל נא כחטאינו תעשה לנו,", "«And they said, Deal not with us according to our wickedness,»{fn:chataeinu}"),
         ("אך עשה עמנו חסד ורחמים.", "«but according to thy mercy.»")],
    47: [("ויחמול שמעון עליהם ולא המיתם,", "«So Simon was appeased toward them, and fought no more against them,»"),
         ("ויגרש אותם מן העיר", "«but put them out of the city,»"),
         ("ויחטא את הבתים אשר שמרו בהם את אליליהם.", "«and cleansed the houses wherein the idols were,»{fn:chitei}")],
    48: [("ויסע אחרי כן אל תוך העיר,", "«and so entered into it»"),
         ("ויתן תודה והלל לה׳,", "«with songs and thanksgiving.» [to %H%;]"),
         ("ויבער את השיקוצים ואת הגלולים.", "«Yea, he put all uncleanness out of it,»{fn:yoshiyahu}")],
    49: [("וישכן אנשים שומרי תורת ה׳ בקרבה,", "«and placed such men there as would keep the law,»"),
         ("ויחזק את העיר", "«and made it stronger than it was before,»"),
         ("ויבן לו בית בתוכה.", "«and built therein a dwelling place for himself.»")],
    50: [("ויושבי המצודה אשר בירושלים מסוגרים בתוכה,", "«They also of the tower in Jerusalem were kept so strait,»"),
         ("אין יוצא ואין בא לקנות או למכור.",
          "«that they could neither come forth, nor go into the country, nor buy, nor sell:»{fn:market}")],
    51: [("ויהי כי נשבר להם מטה לחם", "«wherefore they were in great distress for want of victuals,»{fn:mateh}"),
         ("וימותו רבים מרעב ומחוסר כל.", "«and a great number of them perished through famine.»")],
    52: [("ויצעקו אל שמעון לתת להם את ימינו,", "«Then cried they to Simon, beseeching him to be at one with them:»"),
         ("וייתן להם את ימינו", "«which thing he granted them;»"),
         ("ויגרשם מעל המצודה,", "«and when he had put them out from thence,»"),
         ("ויחטא אותה ויסר כל שקוץ מקרבה.", "«he cleansed the tower from pollutions:»")],
    53: [("ויהי בשנת מאה ושבעים ואחת בחודש השני בשלושה ועשרים יום בו,",
          "«And entered into it the three and twentieth day of the second month in the hundred seventy and first "
          "year,»{fn:iyar}"),
         ("ויבואו אל המצודה בזמירות ובכפות תמרים", "«with thanksgiving, and branches of palm trees,»{fn:lulav}"),
         ("בכינורות ובעוגבים ובנבלים,", "«and with harps, and cymbals, and with viols, ‹and hymns, and "
                                        "songs:›»"),
         ("ויהללו את ה׳ אשר פדם מיד הצר הצורר אותם.",
          "«because there was destroyed a great enemy out of Israel.» [lit., and they praised %H%, Who redeemed "
          "them from the hand of the oppressor.]")],
    54: [("ויצווה שמעון לחוג את היום הזה שנה בשנה.",
          "«He ordained also that that day should be kept every year with gladness.»")],
    55: [("ויקם חומות על הר הבית אשר על יד המצודה,",
          "«Moreover the hill of the temple that was by the tower he made stronger than it was,»{fn:raze}"),
         ("וישב שם הוא וכל האנשים אשר אתו.", "«and there he dwelt himself with his company.»")],
    56: [("וירא את יוחנן בנו כי איש חיל הוא,", "«And when ‹Simon› saw that John his son was a valiant "
                                               "man,»{fn:yochanan}"),
         ("ויפקד אותו לפקיד על כל אנשי הצבא", "«he made him captain of all the hosts;»"),
         ("וישב בגזר.", "«and he dwelt in Gazera.»")],
}

FN = {
    "namogu": f"Rachav’s words of the Canaanites before Israel: {he('וכי נמגו כל ישבי הארץ מפניכם')} "
              "(<i>Yehoshua</i> 2:9).",
    "speech": "Josephus: Shimon gathered the people in the Temple and said, “our father, myself, and my brethren, "
              "have ventured to hazard our lives, and that willingly, for the recovery of your liberty” "
              "(<i>Antiquities</i> 13.6.3).",
    "levadi": f"Fränkel gives Shimon the words of Eliyahu: {he('ואותר אני לבדי')} (<i>I Melachim</i> 19:10); "
              f"and in v. 5, {he('כי לא טוב אנכי מאבתי')} (19:4).",
    "better": "Josephus: “for neither am I better than my brethren that I should be sparing of my own life” "
              "(<i>Antiquities</i> 13.6.3).",
    "nekamah": f"The Torah’s words against Midian: {he('נקם נקמת בני ישראל מאת המדינים')} (<i>Bamidbar</i> 31:2).",
    "ruach": f"As when Yaakov heard that Yosef lived: {he('ותחי רוח יעקב אביהם')} (<i>Bereishis</i> 45:27).",
    "leader": "Josephus: “the whole multitude of the people cried out all at once that Simon should be their "
              "leader” (<i>Antiquities</i> 13.6.4).",
    "milchamteinu": f"As the people said when they asked Shmuel for a king: {he('ויצא לפנינו ונלחם את מלחמתנו')} "
                    f"(<i>I Shmuel</i> 8:20). {he('ושמענו ועשינו')} is Israel’s promise to Moshe at Sinai "
                    "(<i>Devarim</i> 5:24).",
    "shur": f"Megillas Taanis keeps 7 Iyar as {he('חנוכת שור ירושלים')}, the dedication of the wall of "
            f"Jerusalem; its late scholion speaks of the wall {he('כשפרצוהו מלכי יון וגדרוהו בית חשמונאי')}, "
            "breached by the Greek kings and repaired by the Hasmoneans.",
    "yafo": "Josephus: “a friend of his, one Jonathan, the son of Absalom,” sent “for he was afraid lest they "
            "should deliver up the city to Trypho” (<i>Antiquities</i> 13.6.4).",
    "nechushtayim": f"As the Pelishtim bound Shimshon: {he('ויאסרוהו בנחשתים')} (<i>Shoftim</i> 16:21).",
    "adida": "Which he had fortified (12:39). Josephus: “Adida, which is upon a hill, and beneath it lie the "
             "plains of Judea” (<i>Antiquities</i> 13.6.5).",
    "shalach": f"The Torah’s words for a keeper who uses what was left in his care: "
               f"{he('אם לא שלח ידו במלאכת רעהו')} (<i>Shemos</i> 22:7). Josephus: Yonasan was held “on account "
               "of the money he had borrowed of the king” (<i>Antiquities</i> 13.6.5).",
    "nevalah": f"{he('כי נבל נבלה ידבר')} (<i>Yeshayahu</i> 32:6). Josephus: Shimon knew that “Trypho would not "
               "set his brother free,” but feared “a calumny raised against him among the multitude as the "
               "cause of his brother’s death” (<i>Antiquities</i> 13.6.5).",
    "pidyon": f"The Torah’s word for a ransom: {he('ונתן פדין נפשו')} (<i>Shemos</i> 21:30).",
    "yachel": "Like Demetrius before him (11:60).",
    "adora": "Josephus: he meant to reach Jerusalem “by the way of Idumea, while Simon went over against him "
             "with his army, and all along pitched his own camp over against his” (<i>Antiquities</i> 13.6.5).",
    "snow": "Josephus: “so great a quantity of snow fell in the night, that it covered the roads, and made them "
            "so deep, that there was no passing, especially for the cavalry” (<i>Antiquities</i> 13.6.6).",
    "baskama": "Fränkel has Beis Shean; the Greek, Baskama; Josephus, Basca, in Gilead. Josephus: Yonasan had been Kohen "
               "Gadol “four years” (<i>Antiquities</i> 13.6.6); by this book, since the year 160 (10:21).",
    "atzamos": f"As David took {he('את עצמות שאול ואת עצמות יהונתן בנו')} from the square of Beis Shan and "
               f"buried them {he('בקבר קיש אביו')} (<i>II Shmuel</i> 21:12–14).",
    "hesped": f"As for Shmuel: {he('ויקבצו כל ישראל ויספדו לו')} (<i>I Shmuel</i> 25:1).",
    "seven": "Seven, though six are named; Fränkel has pillars. Josephus: “seven pyramids also for his parents and his "
             "brethren, one for each of them,” still standing in his day (<i>Antiquities</i> 13.6.6).",
    "miklaos": f"Fränkel’s words are from the carvings of Shlomo’s Beis HaMikdash: {he('פתוחי מקלעות')} "
               "(<i>I Melachim</i> 6:29).",
    "kayin": f"Fränkel’s words recall Kayin: {he('ויהי בהיותם בשדה ויקם קין אל הבל אחיו ויהרגהו')} "
             "(<i>Bereishis</i> 4:8). Josephus: the boy had reigned four years, and Tryphon “gave it out that he "
             "died under the hands of the surgeons” (<i>Antiquities</i> 13.7.1).",
    "bariach": f"Like the cities of Og: {he('ערים בצרות חומה גבהה דלתים ובריח')} (<i>Devarim</i> 3:5).",
    "baine": "Rahlfs’s Greek has “the golden crown and the palm branch”; Brenton has a scarlet robe, Fränkel a "
             "purple mantle. Alcimus had brought Demetrius I “a golden crown and a palm” (<i>II Maccabees</i> "
             "14:4).",
    "berisi": f"The words of the covenant with Pinchas: {he('הנני נתן לו את בריתי שלום')} (<i>Bamidbar</i> 25:12).",
    "kelila": f"Megillas Taanis keeps 27 Iyar, when {he('איתנטילו כלילאי מיהודה ומירושלם')}, “the crowns were "
              "removed from Judea and Jerusalem”; its late scholion explains them as garlands hung at the doors "
              "of idol houses.",
    "year": "142 BCE. Josephus: Shimon “set his people free from their slavery under the Macedonians, and "
            "permitted them to pay tribute to them no longer,” after “a hundred and seventy years … of the "
            "kingdom of the Assyrians” (<i>Antiquities</i> 13.6.7).",
    "shetaros": "Josephus: “in the first year of Simon the benefactor and ethnarch of the Jews” "
                "(<i>Antiquities</i> 13.6.7). The Talmud says that when the Hasmoneans prevailed they wrote the "
                f"Name of Heaven even in documents: {he('בשנת כך וכך ליוחנן כהן גדול לאל עליון')}. The Sages "
                "abolished it, lest a paid note lie on a dunghill, and made the day a festival "
                "(<i>Rosh Hashanah</i> 18b).",
    "gezer": f"Rahlfs’s Greek has Gazara, as do Josephus and Fränkel, {he('גזר')}; Brenton has Gaza. Gezer had "
             f"held out since Yehoshua’s day: {he('ולא הורישו את הכנעני היושב בגזר')} (<i>Yehoshua</i> 16:10).",
    "chataeinu": f"The Psalmist’s words of God: {he('לא כחטאינו עשה לנו')} (<i>Tehillim</i> 103:10).",
    "chitei": f"The Torah’s word for purifying a stricken house: {he('וחטא את הבית')} (<i>Vayikra</i> 14:52).",
    "yoshiyahu": f"As Yoshiyahu removed {he('את הגללים ואת כל השקצים')} (<i>II Melachim</i> 23:24).",
    "market": "The wall of 12:37 had done its work.",
    "mateh": f"The Torah’s words: {he('בשברי לכם מטה לחם')} (<i>Vayikra</i> 26:26).",
    "iyar": f"23 Iyar, in 141 BCE. Megillas Taanis lists the day: {he('בעשרין ותלתא ביה נפקו בני חקרא מירושלם')}, "
            "“on the twenty-third of it the men of the Akra went out of Jerusalem.”",
    "lulav": f"The palm of Sukkos is {he('כפת תמרים')} (<i>Vayikra</i> 23:40). At the first Chanukah, too, they "
             "carried palm fronds (<i>II Maccabees</i> 10:7).",
    "raze": "In this book Shimon keeps the Akra and puts Jews in it (14:42). Josephus says he “cast it down to "
            "the ground,” and the people leveled the hill it stood on, which “cost them three whole years” "
            "(<i>Antiquities</i> 13.6.7).",
    "yochanan": "Josephus calls him Hyrcanus: “John the third son, whose name was Hyrcanus” "
                "(<i>Antiquities</i> 13.7.4).",
}
