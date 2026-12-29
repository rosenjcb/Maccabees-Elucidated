"""Chapter 9: Yehudah's last battle; Yonasan, the sons of Jambri, the Jordan, Alcimus's end, and Beis Basi."""
from chapters import he

SECTIONS = [(1, 10), (11, 22), (23, 31), (32, 42), (43, 50), (51, 58), (59, 75)]

INTROS = [
    "[Bacchides returns with the king’s best troops. Most of Yehudah’s men desert him; he will not flee, and "
    "falls in battle. Yonasan is chosen in his place, avenges his brother Yochanan, and escapes Bacchides across "
    "the Jordan. Bacchides fortifies Judea; Alcimus, tearing down the wall of the inner court, is struck and "
    "dies. When Bacchides comes once more, Yonasan and Shimon defeat him at Beis Basi, and he makes peace and "
    "leaves for good.]",
    "[Yehudah’s last battle, his death, and Israel’s lament.]",
    "[The wicked rise, and Yonasan is chosen in Yehudah’s place.]",
    "[Yochanan is killed by the sons of Jambri, and his brothers avenge him.]",
    "[The battle at the Jordan.]",
    "[Bacchides fortifies Judea. Alcimus tears down the wall of the inner court, and dies.]",
    "[The siege of Beis Basi, and the peace with Bacchides.]",
]

A = {
    1: [("ויהי כשמוע דימיטריוס את מפלת נקנור וחילו,",
         "«Furthermore, when Demetrius heard the Nicanor and his host were slain in battle,»"),
        ("ויוסף לשלוח את בכחידס ואת אליקים על ארץ יהודה",
         "«he sent Bacchides and Alcimus into the land of Judea the second time,»"),
        ("עם מבחר צבאו אשר עומד תמיד לימינו במערכה.", "«and with them the chief strength of his host:»{fn:yamin}")],
    2: [("ויסעו וילכו דרך הגלגל", "«Who went forth by the way that leadeth to Galgala,»"),
        ("ויחנו על מסילות אשר בארבל", "«and pitched their tents before Masaloth, which is in Arbela,»{fn:arbel}"),
        ("וילכדוה,", "«and after they had won it,»"),
        ("וישפכו שם דם רב.", "«they slew much people.»")],
    3: [("ובחודש הראשון בשנת מאה וחמישים ושתים", "«Also the first month of the hundred fifty and second year»"),
        ("נסעו ירושלימה ויחנו עליה.", "«they encamped before Jerusalem:»")],
    4: [("ומשם נסעו אל בארות,", "«From whence they removed, and went to Berea,»{fn:beeros}"),
        ("ופקודיהם עשרים אלף איש רגלי ופרשים אלפים.", "«with twenty thousand footmen and two thousand horsemen.»")],
    5: [("ויהודה תקע את מחנהו בליש,", "«Now Judas had pitched his tents at Eleasa,»"),
        ("ושלושת אלפים איש בחור עמו.", "«and three thousand chosen men with him:»{fn:thousand}")],
    6: [("ויהי בראותם את מחנה האויב כי עצום הוא מאוד,", "«Who seeing the multitude of the other army to be so great»"),
        ("וייראו,", "«were sore afraid;»"),
        ("וינוסו רבים מן המחנה,", "«whereupon many conveyed themselves out of the host,»"),
        ("ולא נשארו עם יהודה בלתי שמונה מאות איש.", "«insomuch as abode of them no more but eight hundred men.»")],
    7: [("וירא יהודה כי נפוץ העם מעליו,", "«When Judas therefore saw that his host slipt away,»{fn:nafotz}"),
        ("והמלחמה נגד פניו,", "«and that the battle pressed upon him,»"),
        ("ויפג לבו,", "«he was sore troubled in mind,»"),
        ("כי קצרה העת להשיב את הנפוצים,", "«for that he had no time to gather them together.»"),
        ("וייצר לו מאוד.", "«and much distressed,»")],
    8: [("ובכל זאת אמר אל הנשארים:", "«Nevertheless unto them that remained he said,»"),
        ("קומו ונלחמה את אויבינו,", "«Let us arise and go up against our enemies,»"),
        ("אולי נוכל נכה בם.", "«if peradventure we may be able to fight with them.»{fn:ulai}")],
    9: [("וימאן העם ויאמרו:", "«But they dehorted him, saying,»"),
        ("לא נוכל להם,", "«We shall never be able:»"),
        ("אך את נפשנו נציל", "«let us now rather save our lives,»"),
        ("ונסורה הפעם.", "[and turn aside this time;] ‹and hereafter we will return with our brethren, and "
                         "fight against them:›")],
    10: [("כי אחרי הפרד אחינו מעלינו דל כוחנו מאוד,", "[since our brothers parted from us,] «for we are but few.»"),
         ("ואיך נוכל להלחם בם.", "[And how can we fight them?]")],
    11: [("ויען יהודה ויאמר", "«Then Judas said,»"),
         ("חלילה לי מתת עורף.", "«God forbid that I should do this thing, and flee away from them:»"),
         ("כי אם קרבה עתנו,", "«if our time be come,»"),
         ("ומתנו כאנשי חיל", "«let us die manfully ‹for our brethren,›»"),
         ("ואל יהי כבודנו לכלימה.", "«and let us not stain our honour.»{fn:oref}")],
    12: [("ויצא החיל מן המחנה וייסע לקראתם.",
          "«With that the host ‹of Bacchides› removed out of their tents, and stood over against them,»")],
    13: [("תופשי הקשת והקלעים", "«and their slingers and archers»"),
         ("וכל גיבורי החיל הלכו בראשם,",
          "«going before the host and they that marched in the foreward were all mighty men.»"),
         ("והפרשים משני עבריהם,", "«their horsemen being divided into two troops,»"),
         ("ושר צבאם בכחידס מימינם.", "«As for Bacchides, he was in the right wing:»{fn:array}")],
    14: [("כזאת נסעו משני קצותם לקראתם", "«so the host drew near on the two parts,»"),
         ("ויריעו בחצוצרות.", "«and sounded their trumpets.»")],
    15: [("ויתקעו גם אנשי יהודה לקראתם,", "«They also of Judas’ side, even they sounded their trumpets also,»"),
         ("ותרעש הארץ מקול שאון המחנות,", "«so that the earth shook at the noise of the armies,»"),
         ("ותהי המלחמה מן הבוקר עד הערב.", "«and the battle continued from morning till night.»")],
    16: [("וירא יהודה את בכחידס עומד מימין עם תוקף חילו,",
          "«Now when Judas perceived that Bacchides and the strength of his army were on the right side,»"),
         ("ויתקבצו אליו כל אבירי לב,", "«he took with him all the hardy men,»"),
         ("ויינגף האגף הימין לפניהם,", "«Who discomfited the right wing,»"),
         ("וירדפו אחריהם עד רגל הר אשדוד.", "«and pursued them unto the mount Azotus.»{fn:azotus}")],
    17: [("ויהי בראות העם משמאל", "«But when they of the left wing saw»"),
         ("כי ניגף האגף הימין,", "«that they of the right wing were discomfited,»"),
         ("ויפנו וירדפו אחרי יהודה ואנשיו.",
          "«they followed upon Judas and those that were with him hard at the heels from behind:»")],
    18: [("ותהי המלחמה חזקה,", "«Whereupon there was a sore battle,»"),
         ("ויפלו חללים רבים משני עבריהם,", "«insomuch as many were slain on both parts.»"),
         ("וגם יהודה נפל בין החללים", "«Judas also was killed,»{fn:fell}"),
         ("והנשארים נסו לנפשם.", "«and the remnant fled.»")],
    19: [("וייקח יונתן ושמעון את גופת אחיהם,", "«Then Jonathan and Simon took ‹Judas› their brother,»"),
         ("ויקברו אותה בקברות אבותיו בעיר מודעית.",
          "«and buried him in the sepulchre of his fathers in Modin.»{fn:modiin}")],
    20: [("ויבכו אותו כל בית ישראל",
          "«Moreover they bewailed him, and all Israel made great lamentation for him,»"),
         ("ויתאבלו עליו ימים רבים", "«and mourned many days,»"),
         ("ויקוננו ויאמרו:", "[and lamented,] «saying,»")],
    21: [("הוי כי נפל גיבור במלחמה,", "«How is the valiant man fallen,»{fn:kinah}"),
         ("חוסן ישראל ומגינו.", "[the strength of Israel and its shield,] «that delivered Israel!»")],
    22: [("ויתר מעשי יהודה ומלחמותיו,", "«As for the other things concerning Judas and his wars,»"),
         ("וכל הגדולות אשר עשה,", "«and the noble acts which he did, and his greatness,»"),
         ("אינם בכתובים,", "«they are not written:»{fn:yeter}"),
         ("כי עצמו מספר.", "«for they were very many.»")],
    23: [("ויהי אחרי מות יהודה", "«Now after the death of Judas»{fn:acharei}"),
         ("וירבו המתפרצים בכל גבולות ישראל",
          "«the wicked began to put forth their heads in all the coasts of Israel,»"),
         ("וכל עושי עולה נשאו את ראשם.", "«and there arose up all such as wrought iniquity.»")],
    24: [("ויהי כי כבד הרעב בארץ", "«In those days also was there a very great famine,»"),
         ("וילכו כל העם ויתענו תחת יד בכחידס.", "«by reason whereof the country revolted, and went with them.»")],
    25: [("ויבחר לו בכחידס אנשי בלייעל", "«Then Bacchides chose the wicked men,»"),
         ("וייתן אותם לראשים על העם.", "«and made them lords of the country.»")],
    26: [("ויחקרו ויחפשו את הדבקים ביהודה,", "«And they made enquiry and search for Judas’ friends,»"),
         ("ויביאו אותם אל בכחידס", "«and brought them unto Bacchides,»"),
         ("להתעלל ולהינקם בהם.", "«who took vengeance of them, and used them despitefully.»")],
    27: [("ותהי שערורה גדולה בישראל", "«So was there a great affliction in Israel,»"),
         ("אשר לא נהייתה כמוה מאז אפס נביא מארץ.",
          "«the like whereof was not since the time that a prophet was not seen among them.»{fn:navi}")],
    28: [("ויוועדו יחדו כל אוהבי יהודה,", "«For this cause all Judas’ friends came together,»"),
         ("ויבואו אל יונתן ויאמרו לו.", "«and said unto Jonathan,»")],
    29: [("אחרי מות יהודה אחיך", "«Since thy brother Judas died,»"),
         ("אין כמוך בארץ,", "«we have no man like him»"),
         ("לצאת ולבוא לפנינו", "«to go forth»"),
         ("להצילנו מכף בכחידס", "«against our enemies, and Bacchides,»"),
         ("ומכף כל דורשי רעת עמנו.", "«and against them of our nation that are adversaries to us.»")],
    30: [("לכן בחרנו בך", "«Now therefore we have chosen thee ‹this day›»"),
         ("להיות לראש ולנגיד עלינו תחת יהודה אחיך,", "«to be our prince and captain in his stead,»"),
         ("וללחום את מלחמותינו.", "«that thou mayest fight our battles.»{fn:leader}")],
    31: [("ויואל יונתן להיות להם לראש,", "«Upon this Jonathan took the governance upon him ‹at that "
                                         "time,›»{fn:yonasan}"),
         ("ויקם תחת יהודה אחיו.", "«and rose up instead of his brother Judas.»"),
         ("וישמע בכחידס", "«But when Bacchides gat knowledge thereof,»"),
         ("ויצווה לבקש אותו ולהמיתו.", "«he sought for to slay him.»")],
    32: [("ויוגד הדבר ליונתן ולשמעון,", "«Then Jonathan, and Simon ‹his brother,›»"),
         ("וינוסו עם כל הנלווים אליהם", "«and all that were with him, perceiving that, fled»"),
         ("אל מדבר תקוע,", "«into the wilderness of Thecoe,»{fn:tekoa}"),
         ("ויחנו על שפת ים המלח.", "«and pitched their tents by the water of» [the Salt Sea] (‹the pool "
                                   "Asphar›).")],
    33: [("וישמע בכחידס את הדבר ביום השביעי,", "«Which when Bacchides understood,» «upon the sabbath day.»"),
         ("ויסע עם כל חילו ויעבור את הירדן.", "«he came near to Jordan with all his host»")],
    34: [("ויונתן שלח את אחיו את יוחנן", "«Now Jonathan had sent his brother John,»{fn:yochanan}"),
         ("אשר היה פקיד על העם,", "«a captain of the people,»"),
         ("אל אוהביו אל אנשי נבו,", "«to pray his friends the Nabathites,»"),
         ("לבקש מהם לשמור את קניינם ואת רכושם תחת ידם,", "«that they might leave with them their carriage,»"),
         ("כי רכוש רב היה להם.", "«which was much.»")],
    35: [("ויוודע הדבר לבני ימברי,", "«But the children of Jambri» [learned of it,]"),
         ("ויצאו ממדבא", "«came out of Medaba,»"),
         ("ויפלו על יוחנן ויתפשו אותו ואת כל אשר אתו", "«and took John, and all that he had,»"),
         ("וילכו.", "«and went their way with it.»")],
    36: [("ויהי אחר הדברים האלה,", "«After this»"),
         ("ויוגד ליונתן ולשמעון אחיו לאמור.", "«came word to Jonathan and Simon his brother,»")],
    37: [("הנה יום משתה וחתונה לבני ימברי,", "«that the children of Jambri made a great marriage,»"),
         ("ועתה הם מביאם את הנערה בתפארת רבה ממדבא,",
          "«and were bringing the bride from» [Medaba] (‹Nadabatha›) «with a great train,»"),
         ("כי בת נשיא היא מארץ כנען.", "«as being the daughter of one of the great princes of Chanaan.»")],
    38: [("ויזכרו את יוחנן אחיהם,", "«Therefore they remembered John their brother,»"),
         ("ויעלו ההרה ויתחבאו במערת ההר.", "«and went up, and hid themselves under the covert of the mountain:»")],
    39: [("וישאו את עיניהם ויראו", "«Where they lifted up their eyes, and looked,»"),
         ("והנה החתן בא עם אחיו וקרוביו ההולכים לקראתם",
          "«and, behold,» «and the bridegroom came forth, and his friends and brethren, to meet them»"),
         ("בתופים ובנבלים", "«with drums, and instruments of musick, ‹and many weapons.›»"),
         ("ובהמון גדול,", "«there was much ado and great carriage:»"),
         ("וקול המולה עולה עד לב השמים.", "[and the sound of the tumult rose to the heart of heaven.]")],
    40: [("ויפרצו מן המארב עליהם",
          "«Then ‹Jonathan and they that were with him› rose up against them from the place where they lay in "
          "ambush,»"),
         ("ויפגעו בם, ויפלו חללים רבים,", "«and made a slaughter of them in such sort, as many fell down dead,»"),
         ("ויבוזו את כל רכושם,", "«and they took all their spoils.»"),
         ("והנשארים נסו ההרה.", "«and the remnant fled into the mountain,»")],
    41: [("ותהפך להם התאווה לדאבה,", "«Thus was the marriage turned into mourning,»"),
         ("ושיר הנבל לאבל.", "«and the noise of their melody into lamentation.»{fn:amos}")],
    42: [("ויהי אחרי הנקמם את דם אחיהם", "«So when they had avenged fully the blood of their brother,»"),
         ("וישובו ויחנו על יד הירדן.", "«they turned again to the marsh of Jordan.»")],
    43: [("וישמע בכחידס ויסע לקראתם", "«Now when Bacchides heard hereof,»"),
         ("ויבא בחיל גדול על שפת הירדן", "«he came» «unto the banks of Jordan with a great power.»"),
         ("ביום השבת.", "«on the sabbath day»{fn:shabbos}")],
    44: [("ויאמר יונתן אל אנשיו לאמור:", "«Then Jonathan said to his company,»")],
    45: [("קומו ונלחמה בעד נפשנו,", "«Let us go up now and fight for our lives,»"),
         ("כי לא כתמול שלשום היום הזה.", "«for it standeth not with us to day, as in time past:»{fn:etmol}")],
    46: [("הנה האויב מפנים ומאחור,", "«For, behold, the battle is before us and behind us,»"),
         ("ומי הירדן מקצה מזה", "«and the water of Jordan on this side and that side,»"),
         ("ויערות וביצות מקצה מזה,", "«the marsh likewise and wood,»"),
         ("ומקום לנוס אין.", "«neither is there place for us to turn aside.»")],
    47: [("ועתה הרימו קולכם אל ה׳", "«Wherefore cry ye now unto heaven,»{fn:heaven}"),
         ("להושיעכם מיד אויביכם.", "«that ye may be delivered from the hand of your enemies.»")],
    48: [("ויהי כי החלו להלחם,", "«With that they joined battle,»"),
         ("וישלח יונתן את חרבו להכות את בכחידס,", "«and Jonathan stretched forth his hand to smite Bacchides,»"),
         ("ויט בכחידס מפניו.", "«but he turned back from him.»")],
    49: [("וירד יונתן ועמו אל תוך הירדן", "«Then Jonathan and they that were with him leapt into Jordan,»"),
         ("וישחו ויעבורו,", "«and swam over unto the other bank:»"),
         ("ומאנשי בכחידס לא עבר איש אחריהם.", "«howbeit the other passed not over Jordan unto them.»")],
    50: [("ויפלו מאנשי בכחידס ביום ההוא כאלף נפש.",
          "«So there were slain of Bacchides’ side that day about a thousand men.»{fn:alpayim}")],
    51: [("ויפן בכחידס וישב ירושלימה,", "«Afterward returned Bacchides to Jerusalem»"),
         ("ויחל לחזק את ערי יהודה,", "«and repaired the strong cites in Judea;»"),
         ("ויסב את יריחו ואת אמה ואת בית חורון ואת בית אל",
          "«the fort in Jericho, and Emmaus, and Bethhoron, and Bethel,»"),
         ("ואת תמנה ואת פארן ואת טפו", "«and Thamnatha, Pharathoni, and Taphon,»"),
         ("חומות גבוהות דלתיים ובריח.",
          "«these did he strengthen with high walls, with gates and with bars.»{fn:forts}")],
    52: [("וישם מצב בתוכם", "«And in them he set a garrison,»"),
         ("להצר לבני ישראל.", "«that they might work malice upon Israel.»")],
    53: [("ויחזק גם את בית צור ואת גזר ואת המצודה,", "«He fortified also the city Bethsura, and Gazera, and the tower,»"),
         ("וייתן משמר בתוכה,", "«and put forces in them,»"),
         ("וימלא את מסכנותיה בר ואוכל.", "«and provision of victuals.»")],
    54: [("ואת בני נשיאי הארץ לקח לבני ערובה", "«Besides, he took the chief men’s sons in the country for hostages,»"),
         ("ויכלאם במצודה בירושלים.", "«and put them into the tower at Jerusalem to be kept.»")],
    55: [("ויהי בחודש השני, בשנת שלוש וחמישים ומאה,",
          "«Moreover in the hundred fifty and third year, in the second month,»"),
         ("ויצווה אליקים להרוס את החומה התיכונה לדביר הבית",
          "«Alcimus commanded that the wall of the inner court of the sanctuary should be pulled down;»{fn:soreg}"),
         ("אשר הקימו הנביאים לפנים.", "«he pulled down also the works of the prophets.»{fn:neviim}")],
    56: [("ויהי בהחילם להרוס,", "«And as he began to pull down,»"),
         ("ויד ה׳ נגעה באליקים —", "«even at that time was Alcimus plagued,»"),
         ("ולא יספו.", "«and his enterprises hindered:»")],
    57: [("ויהי כאילם לא יפתח פיו,",
          "«for his mouth was stopped, ‹and he was taken with a palsy,› so that he could no more speak any "
          "thing,»{fn:ilem}"),
         ("ולא יכול לצוות את ביתו,", "«nor give order concerning his house.»"),
         ("וימת בצירים וחבלים.", "«So ‹Alcimus› died ‹at that time› with great torment.»{fn:alcimusdeath}")],
    58: [("וירא בכחידס כי מת אליקים,", "«Now when Bacchides saw that Alcimus was dead,»"),
         ("וילך וישב אל המלך,", "«he returned to the king:»"),
         ("ותשקוט ארץ יהודה שנתיים ימים.", "«whereupon the land of Judea was in rest two years.»")],
    59: [("ויוסדו כל רשעי הארץ יחד ויאמרו.", "«Then all the ungodly men held a council, saying,»{fn:nosdu}")],
    60: [("הנה יונתן ועדתו", "«Behold, Jonathan and his company»"),
         ("שלווים ושקטים המה", "«are at ease, and dwell without care:»"),
         ("ועתה לכו ונביא את בכחידס עליהם", "«now therefore we will bring Bacchides hither,»"),
         ("לצוד אותם בלילה אחד.", "«who shall take them all in one night.»")],
    61: [("וילכו אל בכחידס ויגידו לו את עצתם.", "«So they went and consulted with him.»")],
    62: [("ויזעק בכחידס חיל גדול,", "«Then removed he, and came with a great host,»"),
         ("וישלח בסתר ספרים לכל הנלווים אליו", "«and sent letters privily to his adherents in Judea,»"),
         ("לתפוש את יונתן ואת כל עדתו.", "«that they should take Jonathan and those that were with him:»")],
    63: [("ויוודע הדבר", "«because their counsel was known unto them.»"),
         ("ותישאר עצתם מעל ותהי להפך.", "«howbeit they could not,» [and their treachery was turned against "
                                        "them.]")],
    64: [("כי תפוש תפשו יונתן ושמעון", "«Wherefore they took» [, Yonasan and Shimon,]"),
         ("חמישים איש מראשי הארץ הנועדים עליהם",
          "«of the men of the country, that were authors of that mischief, about fifty persons,»{fn:fifty}"),
         ("וישחטום.", "«and slew them.»")],
    65: [("וינוסו אחרי כן עם כל ההולכים אחריהם",
          "«Afterward ‹Jonathan, and Simon, and› they that were with him, got them away»"),
         ("אל בין בשן אשר במדבר,", "«to Bethbasi, which is in the wilderness,»{fn:basi}"),
         ("ויבנו את הריסותיה וישבו שם.", "«and they repaired the decays thereof, and made it strong.»")],
    66: [("וישמע בכחידס ויקהל את כל חילו", "«Which thing when Bacchides knew, he gathered together all his host,»"),
         ("וישמע גם את היהודים אשר בארץ.", "«and sent word to them that were of Judea.»")],
    67: [("ויסע ויבוא לפני בית בשן", "«Then went he and laid siege against Bethbasi;»"),
         ("וילחם עליה ימים רבים,", "«and they fought against it a long season»"),
         ("ויערוך כל כלי משחית לקראתה.", "«and made engines of war.»")],
    68: [("ויעזוב יונתן את העיר ביד שמעון אחיו,", "«But Jonathan left his brother Simon in the city,»"),
         ("ויצא ממנה עם מקצת אנשיו,",
          "«and went forth himself ‹into the country,› and with a certain number went he forth.»"),
         ("ויך את הדר ואת אחיו ואת בני פשרון באוהליהם.",
          "«And he smote Odonarkes and his brethren, and the children of Phasiron in their tent.»")],
    69: [("ויהי בהחילו להכות בהם,", "«And when he began to smite them,»"),
         ("וירבו עוזריו וילך הלוך וחזק.", "«and came up with his forces,»")],
    70: [("ושמעון ואנשיו פרצו מן העיר", "«Simon and his company went out of the city,»"),
         ("ויציתו את כל כלי משחיתם באש,", "«and burned up the engines of war,»"),
         ("ויכו את חיל בכחידס", "«And fought against Bacchides,»"),
         ("וינגף לפניהם.", "«who was discomfited by them, and they afflicted him sore:»")],
    71: [("וירא כי תם לריק כוחו,", "«for his counsel and travail was in vain.»{fn:larik}"),
         ("ותבער חמתו ביהודים", "«Wherefore he was very wroth at the wicked men»"),
         ("אשר הסיתוהו לבוא בארץ,", "«that gave him counsel to come into the country,»"),
         ("ויהרוג רבים מהם,", "«inasmuch as he slew many of them,»"),
         ("וייתן את לבו לשוב אל ארצו.", "«and purposed to return into his own country.»")],
    72: [("וישמע יונתן וישלח אליו מלאכים", "«Whereof when Jonathan had knowledge, he sent ambassadors unto him,»"),
         ("לקרוא לו לשלום,", "«to the end he should make peace with him,»"),
         ("ולבקש מידו להשיב לו את השבויים.", "«and deliver them the prisoners.»")],
    73: [("ויואל בכחידס לעשות ככל אשר שאל,", "«Which thing he accepted, and did according to his demands,»"),
         ("וישבע לו לבלתי הרע לו עוד כל ימיו.",
          "«and sware unto him that he would never do him harm all the days of his life.»")],
    74: [("וישב לו את כל השבי מארץ יהודה,",
          "«When therefore he had restored unto him the prisoners that he had taken aforetime out of the land "
          "of Judea,»"),
         ("ויפן וישב אל ארצו", "«he returned and went his way into his own land,»"),
         ("ולא יסף עוד לבוא בגבול ארץ יהודה.", "«neither came he any more into their borders.»{fn:loyasaf}")],
    75: [("ותשבות המלחמה בישראל", "«Thus the sword ceased from Israel:»"),
         ("וישב יונתן במכמש", "«but Jonathan dwelt at Machmas,»"),
         ("וישפוט את העם,", "«and began to govern the people;»"),
         ("ויכרת את הפושעים מקרב ישראל.", "«and he destroyed the ungodly men out of Israel.»{fn:michmash}")],
}

BATTLE = r"""\fnfig{THE LAST BATTLE OF YEHUDAH}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round,>=stealth]
\node[anchor=base] at (125,8) {YEHUDAH, 800 MEN};
\draw[line width=.6pt,fill=black!15] (103,13) rectangle (147,24);
\node[anchor=base] at (115,51) {SLINGERS AND ARCHERS};
\foreach \x in {80,89,...,152} \fill (\x,57) circle [radius=1.1];
\draw[line width=.6pt] (0,64) rectangle (62,84); \node[anchor=base] at (31,72) {LEFT WING}; \node[anchor=base] at (31,80) {and horse};
\draw[line width=.6pt] (72,64) rectangle (160,84); \node[anchor=base] at (116,76.5) {FOOT};
\draw[line width=.6pt] (188,64) rectangle (250,84); \node[anchor=base] at (219,72) {RIGHT WING}; \node[anchor=base] at (219,80) {and horse};
\node[anchor=base] at (226,59) {BACCHIDES};
\draw[->,line width=.7pt] (147,20) .. controls (180,24) .. (192,63);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (167,38) {1};
\draw[->,line width=.7pt,dash pattern=on 2pt off 1.2pt] (226,85) -- (237,111);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (242,97) {2};
\node[anchor=base east] at (250,124) {TO MOUNT AZOTUS};
\draw[->,line width=.7pt] (31,85) .. controls (40,122) and (160,122) .. (212,108);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (110,124) {3};
\end{tikzpicture}}{\textbf{1} Yehudah attacks the right wing; \textbf{2} it breaks, and he pursues it (v.~16);
\textbf{3} the left wing turns and comes after him from behind (v.~17). Not to scale.}"""

FN = {
    "yamin": "The Greek has “the right wing,” which Fränkel takes as the picked troops at the king’s right hand. "
             "In the battle Bacchides commands the right wing (v. 13).",
    "arbel": "Josephus: Bacchides “pitched his camp at Arbela, a city of Galilee; and having besieged and taken "
             "those that were there in caves, (for many of the people fled into such places,) he removed, and made "
             "all the haste he could to Jerusalem” (<i>Antiquities</i> 12.11.1).",
    "beeros": f"Fränkel’s {he('בארות')} is one of the cities of the Givonim (<i>Yehoshua</i> 9:17); the Greek "
              "has Berea.",
    "thousand": "Josephus: Yehudah camped “at a certain village whose name was Bethzetho,” and “had no more "
                "soldiers than one thousand” (<i>Antiquities</i> 12.11.1).",
    "nafotz": "So Shaul at Gilgal, waiting for Shmuel while the Philistines gathered at Michmash, saw his men "
              f"scatter: {he('כי ראיתי כי נפץ העם מעלי')} (<i>I Shmuel</i> 13:11).",
    "ulai": f"Fränkel’s words are Balak’s, {he('אולי אוכל נכה בו')} (<i>Bamidbar</i> 22:6); and his men answer "
            f"as the spies did, {he('לא נוכל לעלות אל העם')} (13:31).",
    "oref": "Josephus: “Let not the sun ever see such a thing, that I should show my back to the enemy” "
            f"(<i>Antiquities</i> 12.11.1). Fränkel’s {he('מתת עורף')} recalls Yehoshua’s cry after Ai, "
            f"{he('אחרי אשר הפך ישראל ערף לפני איביו')} (<i>Yehoshua</i> 7:8); his {he('כבודנו לכלימה')}, "
            f"{he('עד מה כבודי לכלמה')} (<i>Tehillim</i> 4:3).",
    "array": "Josephus: “He set the horsemen on both the wings, and the light soldiers and the archers he placed "
             "before the whole army, but he was himself on the right wing” (<i>Antiquities</i> 12.11.2). See the "
             "diagram.",
    "azotus": "Josephus: “as far as to a mountain called Aza” (<i>Antiquities</i> 12.11.2).",
    "fell": "Josephus: “when he had slain a great many of those that came against him, he at last was himself "
            "wounded, and fell and gave up the ghost” (<i>Antiquities</i> 12.11.2). It was 160 BCE, six years "
            "after Mattisyahu died in the year 146 (2:72).",
    "modiin": "Josephus: his brothers “received his dead body by a treaty from the enemy” (<i>Antiquities</i> "
              "12.11.2). Mattisyahu was buried there too (2:72).",
    "kinah": f"As all Israel wept for Aharon, {he('ויבכו את אהרן שלשים יום כל בית ישראל')} (<i>Bamidbar</i> "
             f"20:29); and as David lamented Shaul and Yonasan, {he('איך נפלו גברים בתוך המלחמה')} "
             "(<i>II Shmuel</i> 1:25).",
    "yeter": "The words that close a reign in <i>Melachim</i>, "
             f"{he('ויתר דברי שלמה וכל אשר עשה')} … {he('הלוא הם כתבים')} (<i>I Melachim</i> 11:41), turned "
             f"about: Yehudah’s are not written. {he('עצמו מספר')} is from <i>Tehillim</i> 40:6. Josephus: “he "
             "left behind him a glorious reputation and memorial, by gaining freedom for his nation” "
             "(<i>Antiquities</i> 12.11.2).",
    "acharei": f"So begin <i>Yehoshua</i> and <i>Shoftim</i>: {he('ויהי אחרי מות משה')}, "
               f"{he('ויהי אחרי מות יהושע')}. Josephus: “all the wicked, and those that transgressed the laws "
               "of their forefathers, sprang up again in Judea” (<i>Antiquities</i> 13.1.1).",
    "navi": f"Fränkel’s {he('שערורה')} … {he('נהייתה')} is Yirmiyahu’s: {he('שמה ושערורה נהיתה בארץ')} "
            "(<i>Yirmiyahu</i> 5:30). Seder Olam ends prophecy with Alexander: "
            f"{he('עד כאן היו הנביאים מתנבאים ברוח הקדש, מכאן ואילך הט אזנך ושמע דברי חכמים')}, “until now the "
            "prophets prophesied by the holy spirit; from now on, incline your ear and hear the words of the "
            "wise” (ch. 30). See also 4:45.",
    "leader": "Fränkel’s words recall two requests for a leader: Moshe’s, for one "
              f"{he('אשר יצא לפניהם ואשר יבא לפניהם')} (<i>Bamidbar</i> 27:17), and the people’s, for a king who "
              f"{he('ויצא לפנינו ונלחם את מלחמתנו')} (<i>I Shmuel</i> 8:20).",
    "yonasan": "Yonasan, called Apphus (2:4). Josephus: he said “that he was ready to die for them,” and “was "
               "appointed to be the general of the Jewish army” (<i>Antiquities</i> 13.1.1).",
    "tekoa": f"The town of Amos (<i>Amos</i> 1:1). Yehoshafat’s army went out to its wilderness, "
             f"{he('ויצאו למדבר תקוע')}, before the rout of Ammon and Moav (<i>II Divrei HaYamim</i> 20:20). "
             "Fränkel sets the camp by the Dead Sea; the Greek has “the water of the pool Asphar,” Josephus “a "
             "lake called Asphar” (<i>Antiquities</i> 13.1.2).",
    "yochanan": "Yochanan, called Caddis (2:2). Josephus: “the sons of Ambri laid an ambush for John from the "
                "city Medaba, and seized upon him … They also slew John, and all his companions” "
                f"(<i>Antiquities</i> 13.1.2). Medaba is Moav’s {he('מידבא')} (<i>Bamidbar</i> 21:30); on the "
                "Nabateans see 5:24.",
    "amos": f"As Amos warned: {he('והפכתי חגיכם לאבל וכל שיריכם לקינה')} (<i>Amos</i> 8:10). Josephus: about "
            "four hundred perished (<i>Antiquities</i> 13.1.4).",
    "shabbos": "Josephus: Bacchides “observed when their sabbath day came, and then assaulted him,” thinking he "
               "would not fight on it (<i>Antiquities</i> 13.1.3). Since Mattisyahu’s ruling they defended "
               "themselves on Shabbos (2:44).",
    "etmol": f"As Yaakov saw in Lavan’s face, {he('והנה איננו עמו כתמול שלשום')} (<i>Bereishis</i> 31:2).",
    "heaven": "The Greek of this book never names God; it says “Heaven,” as here. Fränkel writes the Name. "
              "Josephus: Yonasan “prayed to God to give them the victory” (<i>Antiquities</i> 13.1.3).",
    "alpayim": "Josephus: about two thousand (<i>Antiquities</i> 13.1.3).",
    "forts": f"Fränkel’s last words describe the cities of Og: {he('ערים בצרות חומה גבהה דלתים ובריח')} "
             "(<i>Devarim</i> 3:5). Josephus’s list is much the same, with Tekoa for Tephon (<i>Antiquities</i> "
             "13.1.3).",
    "soreg": "The Mishnah remembers breaches that the kings of Greece made in the soreg, the lattice around the "
             f"Temple court: {he('שלש עשרה פרצות היו שם שפרצום מלכי יון')} (<i>Middos</i> 2:3).",
    "neviim": "The Second Temple was built at the word of the prophets: "
              f"{he('ושבי יהודיא בנין ומצלחין בנבואת חגי')}, “and the elders of the Jews built and prospered, "
              "through the prophesying of Chaggai” and Zechariah (<i>Ezra</i> 6:14). Josephus: the wall “had "
              "been built by the holy prophets” (<i>Antiquities</i> 12.10.6).",
    "ilem": f"David’s words, {he('וכאלם לא יפתח פיו')} (<i>Tehillim</i> 38:14). Yeshayahu told Chizkiyahu, "
            f"{he('צו לביתך')}, “set your house in order” (<i>II Melachim</i> 20:1); Alcimus could not.",
    "alcimusdeath": "Josephus: “undergoing torments for many days, he at length died, when he had been high "
                    "priest four years”; he sets this before Yehudah’s death (<i>Antiquities</i> 12.10.6).",
    "nosdu": f"{he('ורוזנים נוסדו יחד')}, “and the rulers take counsel together” (<i>Tehillim</i> 2:2).",
    "fifty": "The Greek says only “they took”; Fränkel names Yonasan and Shimon. In Josephus it is Bacchides who "
             "slays fifty of the deserters’ leaders (<i>Antiquities</i> 13.1.5).",
    "basi": "Josephus: “Bethagla, a village that lay in the wilderness” (<i>Antiquities</i> 13.1.5).",
    "larik": f"From the curses of the Torah: {he('ותם לריק כחכם')} (<i>Vayikra</i> 26:20).",
    "loyasaf": "So it was said after Shmuel’s victory over the Philistines: "
               f"{he('ולא יספו עוד לבוא בגבול ישראל')} (<i>I Shmuel</i> 7:13). Josephus: “after this his "
               "departure, he never came into Judea again” (<i>Antiquities</i> 13.1.6).",
    "michmash": "Where Yonasan son of Shaul routed the Philistines: "
                f"{he('ויכו ביום ההוא בפלשתים ממכמש אילנה')} (<i>I Shmuel</i> 14:31). Josephus: he “lived in "
                "the city Michmash; and there governed the multitude, and punished the wicked and ungodly” "
                f"(<i>Antiquities</i> 13.1.6). Compare David’s vow, {he('לבקרים אצמית כל רשעי ארץ')} "
                "(<i>Tehillim</i> 101:8).",
}

FIGS = {"array": BATTLE}
