"""Chapter 6: The death of Antiochus Epiphanes; Antiochus Eupator's campaign, Beis Zecharyah, and the peace."""
from chapters import he

SECTIONS = [(1, 7), (8, 17), (18, 29), (30, 43), (44, 49), (50, 56), (57, 67)]

INTROS = [
    "[Antiochus Epiphanes, beaten off from the temple of Elymais and grieving at the news from Judea, dies in "
    "the east, confessing the evil he did in Jerusalem. Lysias crowns his young son. When Yehudah besieges the "
    "Akra, its men appeal to the new king, who comes with a great army and elephants. At Beis Zecharyah "
    "Elazar, Yehudah’s brother, dies beneath an elephant, and the Jews fall back. Beis Tzur surrenders, and the "
    "Sanctuary, short of food in the Shemittah year, is besieged, until news of Philip’s return moves Lysias to "
    "make peace: the Jews may live by their own laws. The king swears to it, then breaks his oath.]",
    "[Antiochus’s sickness, and his confession on his deathbed.]",
    "[Antiochus dies and Lysias crowns his son. Yehudah besieges the Akra, and its men go to the king.]",
    "[The king’s army: the siege of Beis Tzur, and the array of the elephants.]",
    "[The battle of Beis Zecharyah, and the death of Elazar.]",
    "[Beis Tzur and the Sanctuary besieged in the Shemittah year.]",
    "[Philip’s return; the peace, and the king’s broken oath.]",
]

A = {
    1: [("ויהי בנסוע אנטיוכוס בארצות העליונות",
         "«‹About that time king› Antiochus travelling through the high countries»"),
        ("מעיר לעיר,", "[from city to city,]"),
        ("ויאמר לו", "«heard say,»"),
        ("הנה עיר גדולה בארץ פרס ושמה עילם",
         "«that Elymais in the country of Persia was a city greatly renowned»{fn:elam}"),
        ("והיא מלאה כסף וזהב.", "«for riches, silver, and gold;»")],
    2: [("ובאוצר בית אלוהיה", "«And that there was in it a very rich temple, wherein were»{fn:temple}"),
        ("יריעות זהב ושריונות ושליטים", "«coverings of gold, and breastplates, and shields,»"),
        ("אשר הביאם שם אלכסנדרוס בן פוליפוס מלך מקדוניא.",
         "«which Alexander, son of Philip, the Macedonian king, ‹who reigned first among the Grecians,› had "
         "left there.»")],
    3: [("ויבוא אנטיוכוס ויצבא על העיר", "«Wherefore he came»"),
        ("ללכדה ולבוז את שללה,", "«and sought to take the city, and to spoil it;»"),
        ("אך תם לריק כוחו.", "«but he was not able,»{fn:lariq}")],
    4: [("כי אנשי העיר נזהרו מקודם", "«because they of the city, having had warning thereof,»"),
        ("ויצאו במערכה לקראתו", "«Rose up against him in battle:»"),
        ("וירדפוהו", "[and they pursued him,] «so he fled,»"),
        ("ויפן סר וזעף בבלה.",
         "«and departed thence with great heaviness, and returned to Babylon.»{fn:zaef}")],
    5: [("ואיש בא ארצה פרס ויגד לו לאמור,",
         "«Moreover there came one who brought him tidings into Persia,»{fn:tidings}"),
        ("הנה הצבא אשר שלחת אל ארץ יהודה", "«that the armies, which went against the land of Judea,»"),
        ("כליל נגף.", "«were put to flight:»")],
    6: [("וליזיאש ראש לכל המחנות", "«And that Lysias, who went forth first with a great power»"),
        ("נס מפני העברים,", "«was driven away of the Jews;»"),
        ("וישוסו את מחנהו ויקחו את כל כלי הקרב אשר בתוכה,",
         "«and that ‹they were made strong by› the armour, ‹and power,› and store of spoils, which they had "
         "gotten of the armies, ‹whom they had destroyed:›»"),
        ("ועתה כולם חגורי מלחמה הם ויתחזקו.", "[now they are all girded for war, and have grown strong.]")],
    7: [("ואת השיקוץ אשר הקימות על הבמה בירושלים",
         "«Also that ‹they had pulled down› the abomination, which he had set up upon the altar in "
         "Jerusalem,»"),
        ("השליכו חוצה,", "[they have cast out,]"),
        ("ואת המקדש הקיפו חומות גבוהות כאשר בתחילה,",
         "«and that they had compassed about the sanctuary with high walls, as before,»"),
        ("ויבצרו את בית צור עירך.", "«and his city Bethsura.»{fn:irecha}")],
    8: [("וישמע אנטיוכוס את הדברים האלה", "«Now when the king heard these words,»"),
        ("וייבהל, ויתעצב אל לבו,", "«he was astonished and sore moved:»{fn:daniel}"),
        ("וייפול למשכב ויחל", "«whereupon he laid him down upon his bed, and fell sick ‹for grief,›»"),
        ("כי ראה כל תקותו מאפס.", "«because it had not befallen him as he looked for.»")],
    9: [("ויתמהמה ימים רבים בעיר ההיא,", "«And there he continued many days:»"),
        ("כי עיצבונו היה הלוך וגדול", "«for his grief was ever more and more,»"),
        ("וידע כי חלה את חוליו למות.", "«and he made account that he should die.»")],
    10: [("ויקרא לכל אוהביו ויאמר אליהם:", "«Wherefore he called for all his friends, and said unto them,»"),
         ("הנה נדדה שנתי מעיני", "«The sleep is gone from mine eyes,»{fn:sleep}"),
         ("ותנומה מעפעפי", "[and slumber from my eyelids,]"),
         ("מיגון ומעצב.", "«‹and my heart faileth› for very care.»")],
    11: [("ואומר בלבבי", "«And I thought with myself,»"),
         ("הנה כל כבודי נהפך עלי למשחית",
          "‹Into what tribulation am I come,› [all my glory is turned in me to ruin,]{fn:hod}"),
         ("וצרות כשטף עברו על נפשי.", "«and how great a flood of misery is it, wherein now I am!»")],
    12: [("לו הייתי מחונן ברוב כוחי", "«for I was bountiful» «in my power.»"),
         ("ויקרתי בעיני עמי.", "«and beloved» [in the eyes of my people.]")],
    13: [("ועתה מעי חמרמרו", "«But now» [my inwards burn]{fn:mei}"),
         ("בזוכרי את אשר התעללתי בירושלים.", "«I remember the evils that I did at Jerusalem,»")],
    14: [("את המקדש ניצלתי מכול מחמודיו זהב וכסף,",
          "«and that I took all the vessels of gold and silver that were therein,»{fn:vessels}"),
         ("ואת צבאותיי שלחתי להשמיד את יושבי יהודה על לא דבר.",
          "«and sent to destroy the inhabitants of Judea without a cause.»")],
    15: [("על אלה אחזתני הרעה",
          "«‹I perceive therefore that› for this cause these troubles are come upon me,»{fn:polybius}"),
         ("לרדת ביגון שאולה", "«and, behold, I perish through great grief»{fn:yagon}"),
         ("על אדמת נכר.", "«in a strange land.»")],
    16: [("ויקרא לאחד מאוהביו לפוליפוס", "«Then called he for Philip, one of his friends,»"),
         ("ויצוהו לפקיד על כל מלכותו.", "«who he made ruler over all his realm,»")],
    17: [("וימסור לו את הכתר ואת הלבוש ואת טבעת המלך", "«And gave him the crown, and his robe, and his signet,»"),
         ("להביאם אל אנטיוכוס בנו,", "[to bring them to his son Antiochus,]"),
         ("ויפקידהו על ידו להיות לו לאומן", "«to the end he should bring up ‹his son Antiochus,›»{fn:philip}"),
         ("ולהמליכהו תחתיו.", "«and nourish him up for the kingdom.»")],
    18: [("וימת אנטיוכוס", "«So ‹king› Antiochus died ‹there›»"),
         ("בשנת מאה וארבעים ושמונה.", "«in the hundred forty and» [eighth] (‹ninth›) «year.»{fn:y149}")],
    19: [("וישמע ליזיאש כי מת המלך,", "«Now when Lysias knew that the king was dead,»"),
         ("וימלך את בנו למלך תחתיו,", "«he set up ‹Antiochus› his son,» «to reign in his stead,»"),
         ("כי הוא היה באומנה אתו,", "«whom he had brought up being young,»{fn:omnah}"),
         ("ויקרא את שמו אאופטר.", "«and his name he called Eupator.»{fn:eupator}")],
    20: [("והגויים אשר ישבו עוד על המצודה", "«‹About this time› they that were in the tower»{fn:akra}"),
         ("הרעו לבני ישראל סביבות המקדש מאוד מאוד,",
          "«‹shut up› the Israelites round about the sanctuary, and sought always their hurt,»"),
         ("ויתחזקו שמה.", "«and the strengthening of the heathen.»")],
    21: [("ויתן יהודה את לבו", "«Wherefore Judas, purposing»"),
         ("לצור עליהם ולהחרימם עד כלותם.", "«to destroy them, ‹called all the people together› to besiege "
                                           "them.»")],
    22: [("ויתאספו כל העם", "«So they came together, ‹and besieged them in the hundred and fiftieth year,›»"),
         ("ויגישו כל כלי מפץ ומשחית לפניה.",
          "«and he made mounts for shot against them, and other engines.»{fn:y150}")],
    23: [("וימלטו מקצת הגויים אשר במצודה", "«Howbeit certain of them that were besieged got forth,»"),
         ("והנלווים עליהם מן הזדים בישראל,", "«unto whom some ungodly men of Israel joined themselves:»"),
         ("וילכו אל המלך ויאמרו לו.", "«And they went unto the king, and said,»")],
    24: [("עד מתי תחשוך את ידך מעשות שפטים", "«How long will it be ere thou execute judgment,»"),
         ("להנקם את נקמת אחינו.", "«and avenge our brethren?»")],
    25: [("כמעט הואלנו לעבוד את אביך", "«We have been willing to serve thy father,»{fn:renegades}"),
         ("וללכת בחוקותיו כאשר ציוונו,", "«and to do as he would have us, and to obey his commandments;»"),
         ("והנה אחינו מתעבים אותך בגלל הדבר.",
          "«For which cause they of our nation ‹besiege the tower, and› are alienated from us:»")],
    26: [("כל הנופל בידם יהרגו,", "«moreover as many of us as they could light on they slew,»"),
         ("וכל רכושנו לבז ולמשסה.", "«and spoiled our inheritance.»")],
    27: [("ותקטן בעיניהם לשלוח את ידם בנו,", "«Neither have they stretched out their hand against us only,»"),
         ("כי גם בכל גבולי הארץ ירעו כזאת.", "«but also against their borders.»")],
    28: [("כעת הם חונים על מצודה בירושלים ללוכדה",
          "«And, behold, this day are they besieging the tower at Jerusalem, to take it:»"),
         ("ואת המקדש ואת בית צור בצרו.", "«the sanctuary also and Bethsura have they fortified.»")],
    29: [("ועתה אם לא תעצור אותם", "«Wherefore if thou dost not prevent them ‹quickly,›»"),
         ("וגבה רוחם עוד מקדם", "«they will do the greater things than these,»"),
         ("עד אשר לא תוכל להם.", "«neither shalt thou be able to rule them.»")],
    30: [("כשמוע המלך את הדברים האלה ויקצוף מאוד,", "«Now when the king heard this, he was angry,»"),
         ("ויקרא לכל שרי הצבא", "«and gathered together ‹all his friends, and› the captains of his army,»"),
         ("אשר על הרכב ועל הרגלי.", "«and those that had charge of the horse.»")],
    31: [("ויאסוף עוד חיל בשכר מאת המלכים אשר בבריתו", "«There came also unto him from other kingdoms,» "
                                                       "«bands of hired soldiers»"),
         ("ומאיי הים", "«and from isles of the sea,»"),
         ("ויהיו מספר פקודיו מאת אלף רגלי", "«So that the number of his army was an hundred thousand footmen,»"),
         ("ופרשים עשרים אלף", "«and twenty thousand horsemen,»"),
         ("ופילים שלושים ושנים כולם מלומדי מלחמה.",
          "«and two and thirty elephants exercised in battle.»{fn:numbers}")],
    32: [("ויסעו דרך ארץ אדום", "«These went through Idumea,»"),
         ("ויצבאו על בית צור ימים רבים,",
          "«and pitched against Bethsura, which they assaulted many days,»{fn:bethtzur}"),
         ("ויקריבו כל כלי קרב ומפץ עליה להבקיעה.", "«making engines of war;»")],
    33: [("ויפרצו בני ישראל מן העיר,", "«but they of Bethsura came out,»"),
         ("וישלחו את כלי משחיתם באש,", "«and burned them with fire,»"),
         ("וילחמו כגיבורי חיל.", "«and fought valiantly.»")],
    34: [("ויהודה סר מעל המצודה", "«Upon this Judas removed from the tower,»"),
         ("ויסע את חילו לקראת בית סוחרה", "«and pitched in» [Beis Sochrah] (‹Bathzacharias›),{fn:zecharyah}"),
         ("נוכח מחנה המלך.", "«over against the king’s camp.»")],
    35: [("וישכם המלך למחרתו בטרם אור היום,", "«Then the king rising very early»"),
         ("וימשוך את מחנהו פתאום על הדרך העולה בית סוחרה,",
          "«marched fiercely with his host toward» [Beis Sochrah] (‹Bathzacharias›),"),
         ("ויערוך את מערכותיו", "«where his armies made them ready to battle,»"),
         ("ויתקעו בחצוצרות.", "«and sounded the trumpets.»")],
    36: [("ויזו על השנהבים דם ענבים ומיץ פרי בכאים לחרות אפם למלחמה.",
          "«And to the end they might provoke the elephants to fight, they shewed them the blood of grapes and "
          "mulberries.»{fn:grapes}")],
    37: [("ויחלקום לפי גדודי המחנות,", "«Moreover they divided the beasts among the armies,»"),
         ("ויתנו לכל חיה וחיה אלף איש רגלי", "«and for every elephant they appointed a thousand men,»{fn:array}"),
         ("לבושי שריונות ברזל וכובע נחושת בראשם,",
          "«armed with coats of mail, and with helmets of brass on their heads;»{fn:golyas}"),
         ("וחמש מאות איש בחור רוכבים בסוסים.",
          "«and beside this, for every beast were ordained five hundred horsemen of the best.»")],
    38: [("כל אלה עמדו על צלעי הפיל", "«These were ready at every occasion: wheresoever the beast was,»"),
         ("ולא סרו ממנו, ובכל מקום אשר הלכה החיה שם היו הולכים.",
          "«and whithersoever the beast went, they went also, neither departed they from him.»")],
    39: [("ועל גב כל פיל רכסו צריח עץ", "«And upon the beasts were there strong towers of wood,»"),
         ("לבל יזח למחסה,",
          "«which covered every one of them, and were girt fast unto them with devices:»{fn:choshen}"),
         ("ובצריח שלושים ושנים לוחמים",
          "«there were also upon every one two and thirty strong men, that fought upon them,»{fn:four}"),
         ("מלבד איש הודו המנהיג את החיה.", "«beside the Indian that ruled him.»")],
    40: [("ואת יתר הפרשים", "«As for the remnant of the horsemen,»"),
         ("הציגו על ירכתי הצבא", "«they set them on this side and that side at the two parts of the host»"),
         ("לבל ייפרדו.", "[so that they would not be parted;] ‹giving them signs what to do, and being "
                         "harnessed all over amidst the ranks.›")],
    41: [("ויהי בצאת השמש,", "«Now when the sun shone»"),
         ("וזרח עלי מגיני הזהב והנחושת,", "«upon the shields of gold and brass,»"),
         ("ויאירו פני ההרים מסביב", "«the mountains glistered therewith,»"),
         ("ומראיהם כיקודי אש.", "«and shined like lamps of fire.»")],
    42: [("ויסע מקצת חיל המלך על ההר", "«So part of the king’s army being spread upon the high mountains,»"),
         ("ומקצתו מתחת בשפלה,", "«and part on the valleys below,»"),
         ("וילכו לאיטם במערכה.", "«they marched on safely and in order.»")],
    43: [("כל השומע צללו אוזניו", "«Wherefore all that heard»{fn:tzlil}"),
         ("מקול ענות ההמון במסעם", "«the noise of their multitude, and the marching of the company,»"),
         ("ומקול צלצל כל כלי המלחמה", "«and the rattling of the harness, were moved:»"),
         ("במחנה הגדול והנורא הזה.", "«for the army was very great and mighty.»")],
    44: [("ויהי בנסוע יהודה לקראתם", "«Then Judas and his host drew near, ‹and entered into battle,›»"),
         ("ויך שש מאות איש ממחנה המלך לפי חרב.", "«and there were slain of the king’s army six hundred men.»")],
    45: [("וירא אלעזר החורני", "«Eleazar also, surnamed Savaran, perceiving»{fn:avaran}"),
         ("והנה חיה אחת חגורה ביתר שאת", "«that one of the beasts, armed with royal harness,»"),
         ("וגדולה מן האחרות", "«was higher than all the rest,»"),
         ("ויאמר בלבו אכן המלך עליה.", "«and supposing that the king was upon him,»")],
    46: [("וישלך את נפשו מנגד", "«Put himself in jeopardy,»{fn:yotam}"),
         ("למען הציל את עמו", "«to the end he might deliver his people,»"),
         ("ולעשות לו שם עולם בארץ.", "«and get him a perpetual name:»")],
    47: [("וירוץ כגיבור בתוך גדודי האויב",
          "«Wherefore he ran upon him courageously through the midst of the battle,»"),
         ("וחרבו אכלה בשר ימין ושמאל.",
          "«slaying on the right hand and on the left, ‹so that they were divided from him on both sides.›»")],
    48: [("ויבוא עד הפיל ויכרע בין ברכיו", "«Which done, he crept under the elephant,»"),
         ("וידקרהו,", "«and thrust him under, and slew him:»"),
         ("וייפול הפיל עליו וימות,", "«whereupon the elephant fell down upon him,»"),
         ("ובנפלו המית גם אותו.", "[and in its fall killed him too;] «and there he died.»{fn:crushed}")],
    49: [("והיהודים ראו את חיל המלך כי עצום הוא מאוד",
          "«Howbeit the rest of the Jews seeing the strength of the king, and the violence of his forces,»"),
         ("ויטו מפניו.", "«turned away from them.»{fn:retreat}")],
    50: [("וישם המלך את פניו ירושלימה", "«Then the king’s army went up to Jerusalem ‹to meet them,›»"),
         ("וייחן עם חילו בארץ יהודה", "«and the king pitched his tents against Judea,»"),
         ("נוכח הר ציון.", "«and against mount Sion.»")],
    51: [("ואנשי בית צור לא יכלו לעמוד בעיר כי חזק עליהם הרעב,",
          "[The men of Bethsura could not hold out in the city,] «because they had no victuals there to endure "
          "the siege,»"),
         ("ושנה ההיא הייתה שנת השמיטה", "«it being a year of rest to the land.»{fn:shemittah}"),
         ("וישלם המלך אתם", "«But with them that were in Bethsura he made peace:»"),
         ("ויצאו בטח מן העיר.", "«for they came out of the city,» [in safety.]")],
    52: [("ויקח המלך את בית צור", "«So the king took Bethsura,»"),
         ("ויתן מצב בתוכה לשמרה.", "«and set a garrison there to keep it.»")],
    53: [("ויצר על המקדש ימים רבים", "«As for the sanctuary, he besieged it many days:»"),
         ("ויערוך כל כלי משחית מסביב לו", "«and set there artillery with engines»"),
         ("להשחיתו באש ובחיצים ובאבני קלעים.",
          "«and instruments to cast fire and stones, and pieces to cast darts and slings.»")],
    54: [("ויכוננו גם בני ישראל כלי משחית למולם,", "«Whereupon they also made engines against their engines,»"),
         ("ויתייצבו ימים רבים לפני אויביהם.", "«and held them battle a long season.»")],
    55: [("אך על דבר שנת השמטה", "‹Yet at the last,› «(for that it was the seventh year,»"),
         ("אזל כל לחם מכלי", "«their vessels being without victuals,»{fn:kelim}"),
         ("והעברים הנמלטים מן הגויים אל ארץ יהודה",
          "«and they in Judea that were delivered from the Gentiles,»{fn:refugees}"),
         ("אכלו כל יתר המחיה.", "«had eaten up the residue of the store;)»")],
    56: [("ויותרו אך מתי מספר במקדש,", "«There were but a few left in the sanctuary,»"),
         ("כי כלו ברעב ובחוסר,", "«because the famine did so prevail against them,»"),
         ("וייפרדו איש מעל אחיו וילכו למקומם.",
          "«that they were fain to disperse themselves, every man to his own place.»")],
    57: [("ויהי בעת ההיא ויוגד לליזיאש לאמור.", "«At that time Lysias heard say,»")],
    58: [("המלך אנטיוכוס הפקיד את בנו על יד פוליפוס",
          "«that Philip, whom Antiochus the king, ‹whiles he lived,› had appointed»"),
         ("להיות לו לאומן ולהמליכהו.", "«to bring up his son Antiochus, that he might be king,»")],
    59: [("והנה הוא שב מארץ פרס,", "«Was returned out of Persia ‹and Media,›»"),
         ("וכל אנשי הצבא אתו,", "«and the king’s host also that went with him,»"),
         ("ועתה פן ישלח ידו והחזיק בממלכה.",
          "«and that he sought to take unto him the ruling of the affairs.»{fn:philip2}")],
    60: [("ויבהילו לסור מעל המצודה,", "«Wherefore he went in all haste,»"),
         ("ויאמרו אל המלך ואל שרי הצבא ואל כל אנשי החיל לאמור:",
          "«and said to the king and the captains of the host and the company,»")],
    61: [("הן חסרנו כל בארץ הזאת, והעם הולך וחסר מבלי צדה,", "«We decay daily, and our victuals are but small,»"),
         ("והמקום אשר אנחנו צרים עליו חזק הוא מאוד,", "«and the place we lay siege unto is strong,»"),
         ("הלא טוב לנו לשוב ולשקוד על אודות ארצנו.",
          "«and the affairs of the kingdom lie upon us:»{fn:silent}")],
    62: [("לכן נתנה יד לעם הזה,", "«Now therefore let us be friends with these men,»"),
         ("ונעשה שלום להם,", "«and make peace with them, ‹and with all their nation;›»"),
         ("ונאות להם כי ילכו בחוקותם כמשפטם.",
          "«And covenant with them, that they shall live after their laws, as they did before:»{fn:laws}")],
    63: [("כי כל מלחמתם וכל רוגזם עלינו,", "«for they are therefore displeased, and have done all these things,»"),
         ("עקב אשר הפרענו אותם מעבודת אלוהיהם.", "«because we abolished their laws.»")],
    64: [("וייטב הדבר בעיני המלך והשרים", "«So the king and the princes were content:»"),
         ("וישלח להם לשלום", "«wherefore he sent unto them to make peace;»"),
         ("ויענוהו שלום.", "«and they accepted thereof.»")],
    65: [("ואחר נשבעו המלך והשרים להם,", "«Also the king and the princes made an oath unto them:»"),
         ("ויצאו היהודים מן המבצר.", "«whereupon they went out of the strong hold.»")],
    66: [("ויהי כי בא המלך על הר ציון,", "«Then the king entered into mount Sion;»"),
         ("וירא כי חזק הוא מאוד,", "«but when he saw the strength of the place,»"),
         ("ויפר את ברית שלומו", "«he broke his oath that he had made,»{fn:oath}"),
         ("ויצווה להרוס את החומות", "«and gave commandment to pull down the wall»"),
         ("מסביב עד רדתן.", "«round about.»")],
    67: [("ואחרי כן שב בחיפזון לאנטוכיה,",
          "«Afterward departed he in all haste, and returned unto Antiochia,»{fn:menelaus}"),
         ("וירא את פוליפוס כי שלח ידו בבירה", "«where he found Philip to be master of the city:»"),
         ("וילחם בו ויקחה מידו בחזקה.", "«so he fought against him, and took the city by force.»{fn:taanis}")],
}

ARRAY = r"""\fnfig{THE KING’S ARRAY AT BEIS ZECHARYAH}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round]
\node[anchor=base] at (125,6) {THE LINE (vv.~37--40)};
\draw[line width=.6pt] (0,12) rectangle (40,26); \node[anchor=base] at (20,21.5) {HORSE};
\draw[line width=.6pt] (210,12) rectangle (250,26); \node[anchor=base] at (230,21.5) {HORSE};
\foreach \x in {52,66,80,94,148,162,176,190} \draw[line width=.6pt,fill=black!15] (\x,14) rectangle (\x+8,24);
\node at (125,19) {$\cdots$};
\draw[line width=.4pt,dash pattern=on 1.5pt off 1pt] (80,24)--(30,44) (88,24)--(220,44);
\draw[line width=.6pt] (0,44) rectangle (250,146);
\draw[line width=.7pt] (98,106) .. controls (93,112) .. (94,121);
\draw[line width=.7pt,fill=white] (102,115) rectangle (110,134) (142,115) rectangle (150,134);
\draw[line width=.7pt,fill=black!15] (114,117) rectangle (121,134) (131,117) rectangle (138,134);
\draw[line width=.7pt,fill=white] (125,108) ellipse [x radius=27, y radius=15];
\draw[line width=.7pt,fill=white] (163,102) .. controls (171,114) and (168,126) .. (173,132) -- (168,134) .. controls (163,126) and (165,116) .. (157,108) -- cycle;
\draw[line width=.7pt,fill=white] (156,100) circle [radius=10];
\draw[line width=.6pt,fill=white] (151,102) ellipse [x radius=5, y radius=8];
\fill (160,97) circle [radius=.9];
\draw[line width=.6pt] (163,109) .. controls (169,113) .. (175,110);
\draw[line width=.4pt] (111,93)--(108,122) (135,93)--(139,122);
\draw[line width=.7pt,fill=black!8] (106,78) rectangle (140,94);
\foreach \x in {106,115.7,125.3,135} \draw[line width=.7pt,fill=black!8] (\x,74) rectangle (\x+5,78);
\draw[line width=.6pt,fill=white] (148,85) circle [radius=3]; \draw[line width=.6pt] (148,88)--(148,93);
\draw[line width=.3pt] (80,134)--(190,134);
\node[anchor=base] at (123,57) {ONE OF THE 32 ELEPHANTS};
\node[anchor=base] at (123,69) {TOWER OF WOOD};
\node[anchor=base east] at (246,81) {THE INDIAN};
\draw[line width=.3pt] (189,79)--(152,85);
\node[anchor=base west] at (6,96) {1,000 FOOT,};
\node[anchor=base west] at (6,105.5) {in coats of mail,};
\node[anchor=base west] at (6,115) {helmets of brass};
\node[anchor=base east] at (244,101) {500 HORSE};
\node[anchor=base east] at (244,110.5) {of the best};
\end{tikzpicture}}{After vv.~37--40. Not to scale.}"""

FN = {
    "elam": f"Fränkel’s {he('עילם')}, Elymais, is the land of Shushan: {he('בשושן הבירה אשר בעילם המדינה')} "
            "(<i>Daniel</i> 8:2).",
    "temple": "Josephus calls it “a very rich temple of Diana” (<i>Antiquities</i> 12.9.1). <i>II Maccabees</i> "
              "puts the attempt at Persepolis, where the people routed him (9:2); its opening letter tells "
              "instead that the king and his men were struck down by the priests of Nanaea inside her temple "
              "(1:13–16).",
    "lariq": f"From the curses of the Torah: {he('ותם לריק כחכם')}, “your strength shall be spent in vain” "
             "(<i>Vayikra</i> 26:20).",
    "zaef": f"{he('סר וזעף')}, “sullen and displeased,” as Achav came home (<i>I Melachim</i> 20:43; 21:4). "
            "Josephus adds that Antiochus lost a great many of his army (<i>Antiquities</i> 12.9.1).",
    "tidings": "<i>II Maccabees</i>: the news of Nicanor and Timotheus reached him at Ecbatana, and he set out in "
               "fury, boasting that he would make Jerusalem a common grave of the Jews (9:3–4).",
    "irecha": "Yehudah had fortified it against Idumea (4:59). Fränkel’s messenger speaks to the king: "
              f"{he('עירך')}, “your city.”",
    "daniel": "Those who read <i>Daniel</i> 11:21 onward as Antiochus find his end in 11:44–45: "
              f"{he('ושמעות יבהלהו')}, “tidings shall affright him,” and {he('ובא עד קצו ואין עוזר לו')}, “he "
              "shall come to his end, and none shall help him.” Rashi reads these verses of Rome, and 11:40 "
              "onward of the time “when our redemption draws near.”",
    "sleep": f"So the king’s sleepless night in <i>Esther</i> (6:1), {he('נדדה שנת המלך')}, and Yaakov’s "
             f"{he('ותדד שנתי מעיני')}, “my sleep fled from my eyes” (<i>Bereishis</i> 31:40).",
    "hod": f"Daniel’s words after his vision: {he('והודי נהפך עלי למשחית')}, “my comeliness was turned in me "
           "into corruption” (<i>Daniel</i> 10:8).",
    "mei": f"Jerusalem’s lament, {he('מעי חמרמרו')}, “my inwards burn” (<i>Eichah</i> 1:20). <i>II Maccabees</i> "
           "tells that he was struck with an incurable pain in his bowels and rotted alive, so that worms "
           "swarmed from his body (9:5–9).",
    "vessels": "See 1:23. In <i>II Maccabees</i> the dying king vows to set Jerusalem free, to adorn the Temple "
               "and restore its vessels many times over, and even to become a Jew (9:14–17).",
    "polybius": "Josephus: he confessed “that this calamity was sent upon him for the miseries he had brought "
                "upon the Jewish nation.” Polybius, Josephus notes, said that he died for meaning to rob the "
                "temple in Elymais; “it is much more probable,” Josephus answers, “that this king died on "
                "account of his sacrilegious plundering of the temple at Jerusalem” (<i>Antiquities</i> 12.9.1).",
    "yagon": f"Yaakov’s words, {he('והורדתם את שיבתי ביגון שאולה')} (<i>Bereishis</i> 42:38). "
             "<i>II Maccabees</i>: he died “in a strange land among the mountains” (9:28).",
    "philip": "He had already given the boy into Lysias’s care (3:32). <i>II Maccabees</i> calls Philip the "
              "king’s foster brother; he brought the body home and then, fearing the young king, fled to "
              "Ptolemy Philometor in Egypt (9:29). Here he returns from Persia to claim the kingdom (vv. 58–59).",
    "y149": "So the Greek, and Josephus (<i>Antiquities</i> 12.9.2); Fränkel has 148. The dedication of the Altar "
            "was in Kislev 148 (4:51).",
    "omnah": f"Fränkel’s {he('באומנה אתו')} is said of Esther and Mordechai, {he('כאשר היתה באמנה אתו')}, “as when "
             "she was brought up with him” (<i>Esther</i> 2:20).",
    "eupator": "“Of a noble father,” in Greek. Josephus calls the new king “but a child” (<i>Antiquities</i> "
               "12.9.3).",
    "akra": "The Akra (1:35). Josephus: its soldiers “rushed out upon the sudden, and destroyed such as were going "
            "up to the temple in order to offer their sacrifices, for this citadel adjoined to and overlooked the "
            "temple” (<i>Antiquities</i> 12.9.3).",
    "y150": "Fränkel omits the year; Josephus has it too (<i>Antiquities</i> 12.9.3). His "
            f"{he('כלי מפץ ומשחית')} joins two phrases of Yechezkel’s vision, {he('כלי משחתו')} (9:1) and "
            f"{he('כלי מפצו')} (9:2).",
    "renegades": "Josephus: they complained that “their sufferings were occasioned on his father’s account, while "
                 "they left the religious worship of their fathers, and preferred that which he had commanded "
                 "them to follow” (<i>Antiquities</i> 12.9.3).",
    "numbers": "Josephus gives the same numbers (<i>Antiquities</i> 12.9.3). In the <i>Jewish War</i> he gives "
               "fifty thousand foot, five thousand horse and eighty elephants (1.1.5); <i>II Maccabees</i> has a "
               "hundred and ten thousand foot, five thousand three hundred horse, twenty-two elephants and three "
               "hundred chariots armed with scythes (13:2).",
    "bethtzur": "<i>II Maccabees</i> adds that Yehudah sent the defenders what they needed, and that a Jew named "
                "Rhodocus betrayed their secrets to the enemy (13:19–21).",
    "zecharyah": f"Fränkel writes {he('בית סוחרה')}; the Greek is Baithzacharia, {he('בית זכריה')} in Kahana’s "
                 "Hebrew. Josephus: Yehudah camped “in certain straits,” seventy furlongs from the enemy "
                 "(<i>Antiquities</i> 12.9.4).",
    "grapes": f"Fränkel: “they sprinkled on the elephants.” {he('דם ענבים')}, “the blood of grapes,” is wine "
              f"(<i>Bereishis</i> 49:11; <i>Devarim</i> 32:14). For the mulberries Fränkel takes the {he('בכאים')} "
              "of <i>II Shmuel</i> 5:23, which the Jewish Publication Society’s translation renders "
              "“mulberry-trees.” Here, as in 1:19, he calls the elephants "
              f"{he('שנהבים')}.",
    "array": "Josephus: “round about every elephant there were a thousand footmen, and five hundred horsemen” "
             "(<i>Antiquities</i> 12.9.4).",
    "golyas": f"Fränkel’s words are from the armor of Golyas: {he('וכובע נחשת על ראשו ושריון קשקשים הוא לבוש')} "
              "(<i>I Shmuel</i> 17:5).",
    "choshen": f"Fränkel’s {he('רכסו')} and {he('לבל יזח')} are the words of the Choshen, bound to the Ephod "
               f"so that it would not shift: {he('וירכסו את החשן')} … {he('ולא יזח החשן מעל האפוד')} "
               "(<i>Shemos</i> 28:28).",
    "four": f"So Fränkel and Brenton. Rahlfs’s Greek text has four, and so does Kahana ({he('אנשי חיל ארבעה')}). "
            f"The Indian is the elephant’s driver; India is Scripture’s {he('הדו')} (<i>Esther</i> 1:1). "
            "See the diagram.",
    "tzlil": f"{he('צללו אוזניו')}: “his ears tingled,” as in {he('אשר כל שמעו תצלינה שתי אזניו')}, “whoever "
             "hears it, both his ears shall tingle” (<i>I Shmuel</i> 3:11).",
    "avaran": "Elazar, son of Mattisyahu (2:4), the first of the five brothers to fall. Josephus: “his brother "
              "Eleazar, whom they called Auran” (<i>Antiquities</i> 12.9.4).",
    "yotam": f"Yotam’s words of his father Gideon: {he('וישלך את נפשו מנגד ויצל אתכם')}, “he risked his life, and "
             "delivered you” (<i>Shoftim</i> 9:17).",
    "crushed": "In the <i>Jewish War</i> Josephus says that Elazar could not reach the rider because of the "
               "elephant’s height, and stabbed its belly; the rider was not the king, and the deed was an omen "
               "of how the battle would end (1.1.5). <i>Megillas Antiochus</i>, a late and legendary retelling, "
               f"has him drown in the elephants’ dung: {he('ויטבע בפרש הפילים')}.",
    "retreat": "Josephus: Yehudah retired to Jerusalem (<i>Antiquities</i> 12.9.5), or to Gophna (<i>War</i> "
               "1.1.5). <i>II Maccabees</i> tells of no defeat: Yehudah’s men attack the king’s camp by night, "
               "kill about two thousand men and the leading elephant with its rider (13:15), and later beat the "
               "king again (13:22).",
    "shemittah": f"The Torah: {he('שנת שבתון יהיה לארץ')}, “it shall be a year of rest for the land,” with no "
                 "sowing and no harvest (<i>Vayikra</i> 25:4–5). Josephus: “the land being not ploughed that "
                 "year, continued unsowed, because it was the seventh year” (<i>Antiquities</i> 12.9.5).",
    "kelim": f"Fränkel’s phrase is Shaul’s: {he('כי הלחם אזל מכלינו')}, “for the bread is spent in our vessels” "
             "(<i>I Shmuel</i> 9:7).",
    "refugees": "The Jews whom Shimon and Yehudah had brought from Galilee and Gilead (5:22, 45). For the "
                "Shemittah the Torah promised a sixth-year crop that would last until the ninth year’s harvest "
                f"({he('וצויתי את ברכתי לכם בשנה הששית')}, <i>Vayikra</i> 25:21–22).",
    "philip2": "<i>II Maccabees</i>: Philip, left in charge of affairs, had rebelled at Antioch (13:23).",
    "silent": "Josephus: Lysias spoke to the soldiers “without saying a word about the business of Philip” "
              "(<i>Antiquities</i> 12.9.6).",
    "laws": "The decrees of Antiochus Epiphanes (1:42–52) are revoked. <i>II Maccabees</i> gives the young "
            "king’s letter to Lysias: “we decide that their Temple be restored to them, and that they live "
            "according to the customs of their ancestors” (11:25).",
    "oath": "Fränkel’s words recall Yechezkel’s, of Tzidkiyahu, who broke his oath to Nevuchadnezzar: "
            f"{he('ואשר הפר את בריתו')} (<i>Yechezkel</i> 17:16). Contrast Yehoshua, who would not harm the "
            f"Givonim, though they had tricked him: {he('ולא הכום בני ישראל כי נשבעו להם נשיאי העדה')} "
            "(<i>Yehoshua</i> 9:18).",
    "menelaus": "Josephus: the king took with him Menelaus, the Kohen Gadol, and, because Lysias called him “the "
                "origin of all the mischief,” had him put to death at Berea; Alcimus was made Kohen Gadol in his "
                "place (<i>Antiquities</i> 12.9.7). <i>II Maccabees</i> tells that Menelaus was thrown into a "
                "tower of ashes there (13:4–8).",
    "taanis": "Megillas Taanis keeps 28 Shevat: "
              f"{he('אינטיל אנטיוכוס מלכא מן ירושלים')}, “King Antiochus was removed from Jerusalem.” The list "
              "does not say which Antiochus. Its scholion: he came to destroy Jerusalem, so that Israel could go "
              f"out only by night, {he('ושמע שמועות רעות והלך לו')}, “and he heard evil tidings and went away.”",
}

FIGS = {"four": ARRAY}
