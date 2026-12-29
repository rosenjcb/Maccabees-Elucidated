"""Chapter 10: Alexander and Demetrius bid for Yonasan; Yonasan made Kohen Gadol; the wedding at Ptolemais;
Apollonius, Joppa and Azotus."""
from chapters import he

SECTIONS = [(1, 13), (14, 21), (22, 49), (50, 63), (64, 72), (73, 81), (82, 96)]

INTROS = [
    "[Alexander, son of Antiochus Epiphanes, seizes Ptolemais, and the two kings bid for Yonasan’s help. "
    "Demetrius lets him raise an army and frees the hostages; Alexander makes him Kohen Gadol, and he puts on the "
    "vestments at Sukkos. Demetrius answers with a letter of sweeping grants, which the people do not believe. "
    "Demetrius falls in battle; Alexander marries the daughter of Ptolemy of Egypt at Ptolemais and honors Yonasan "
    "there before his accusers. When Demetrius’s son lands from Crete, Apollonius challenges Yonasan to fight in "
    "the plain. Yonasan takes Joppa, defeats Apollonius at Azotus, burns the house of Dagon, and receives Ekron.]",
    "[Alexander’s letter: Yonasan is made Kohen Gadol.]",
    "[Demetrius’s letter and its promises, which the people refuse.]",
    "[Demetrius falls. Alexander marries the daughter of Ptolemy at Ptolemais.]",
    "[Yonasan is honored at Ptolemais.]",
    "[Demetrius son of Demetrius comes from Crete, and Apollonius challenges Yonasan.]",
    "[Joppa, the battle at Azotus, and the gift of Ekron.]",
]

A = {
    1: [("ויהי בשנת ששים ומאה,", "«In the hundred and sixtieth year»"),
        ("ויעל אלכסנדרוס בן אנטיוכוס המפואר,",
         "«Alexander, the son of Antiochus surnamed Epiphanes, went up»{fn:alexander}"),
        ("וילכוד את עכו,", "«and took Ptolemais:» i.e., Acco,"),
        ("ויאספוהו העירה בשלום", "«for the people had received him,» [into the city in peace,]"),
        ("וימלוך שם.", "«by means whereof he reigned there,»")],
    2: [("וישמע דימיטריוס,", "«Now when ‹king› Demetrius heard thereof,»"),
        ("ויזעק חיל גדול מאוד", "«he gathered together an exceeding great host,»"),
        ("לצאת למלחמה לקראתו.", "«and went forth against him to fight.»")],
    3: [("וישלח דימיטריוס ספרי שלום אל יונתן,", "«Moreover Demetrius sent letters unto Jonathan with loving words,»"),
        ("ויחניף לו בחלק לשון", "«so as he magnified him» [with smooth words,]"),
        ("להטות לבבו אליו.", "[to turn his heart toward himself.]")],
    4: [("כי אמר בלבו:", "«For said he,» [in his heart,]"),
        ("טוב לי כי יקשור נפשו בנפשי,",
         "«Let us first make peace with him,» [lit., better that he bind his soul to mine]{fn:nefesh}"),
        ("מהתקשרו עם אלכסנדרוס עלי.", "«before he join with Alexander against us:»")],
    5: [("הלא פקוד יפקוד את כל הרע אשר עשיתי לו", "«Else he will remember all the evils that we have done against him,»"),
        ("ולאחיו ולכל עמו.", "«and against his brethren and his people.»")],
    6: [("ויכתוב לו לאמור:", "«Wherefore» [he wrote to him, saying:]"),
        ("הנני נותן לך יד לעשות חיל", "«he gave him authority to gather together an host,»"),
        ("ולהחלץ,", "«and to provide weapons,»"),
        ("ונכרתה ברית יחדו,", "‹that he might aid him in battle:› [Let us make a covenant together;]"),
        ("וציותי להשיב לך את בני הערובה אשר בידי.",
         "«he commanded also that the hostages ‹that were in the tower› should be delivered "
         "him.»{fn:hostages}")],
    7: [("וילך יונתן ירושלימה,", "«Then came Jonathan to Jerusalem,»"),
        ("ויקרא את הספר באזני העם", "«and read the letters in the audience of all the people,»"),
        ("ובאזני האנשים אשר על המצודה.", "«and of them that were in the tower:»")],
    8: [("ויהי כשמעם כי נתן לו המלך יד לעשות חיל,",
         "«‹Who were sore afraid,› when they heard that the king had given him authority to gather together "
         "an host.»"),
        ("וימס לבבם וייראו מפניו.", "[Their hearts melted, and they feared him.]")],
    9: [("וישלח את בני הערובה לחופשי,",
         "«Whereupon ‹they of the tower› delivered their hostages ‹unto Jonathan,›» [setting them free,]"),
        ("ויונתן השיבם לאבותיהם.", "«and he delivered them unto their parents.»")],
    10: [("וישוב יונתן לשבת בירושלים", "«This done, Jonathan settled himself in Jerusalem,»"),
         ("ולבנות את העיר ולהקים את הריסותיה.", "«and began to build and repair the city.»{fn:harisot}")],
    11: [("ויצווה את עושי המלאכה", "«And he commanded the workmen»"),
         ("להקיף את הר ציון חומות אבני גזית לחזקו",
          "«to build the walls and the mount Sion and about with square stones for fortification;»{fn:zion}"),
         ("ויעשו כן.", "«and they did so.»")],
    12: [("ויברחו כל בני הנכר מן הערים אשר בנה בכחידס,",
          "«Then the strangers, that were in the fortresses which Bacchides had built, fled away;»"),
         ("ויעזוב איש את מקומו", "«Insomuch as every man left his place,»"),
         ("וילך לו אל ארצו.", "«and went into his own country.»{fn:forts}")],
    13: [("רק בבית צור נשארו", "«Only at Bethsura»"),
         ("כל הנסוגים מאחרי ה׳ ומצוותיו",
          "«certain of those that had forsaken the law and the commandments remained still:»"),
         ("ותהי להם למקלט.", "«for it was their place of refuge.»{fn:miklat}")],
    14: [("ויהי כשמוע אלכסנדרוס את כל הדברים אשר כתב דימיטריוס ליונתן,",
          "«Now when ‹king› Alexander had heard what promises Demetrius had sent unto Jonathan:»"),
         ("ואת המלחמות וכל הגדולות אשר עשה הוא ואחיו",
          "«when also it was told him of the battles and noble acts which he and his brethren had done,»"),
         ("בכל התלאה אשר מצאתם,", "«and of the pains that they had endured,»{fn:telaah}"),
         ("ויאמר:", "«He said,»")],
    15: [("הנמצא כמוהו איש בארץ,", "«Shall we find such another man?»{fn:nimtza}"),
         ("לכה נכרתה ברית אתו", "«now therefore we will make him our friend and confederate.»"),
         ("ונבקשה את אהבתו.", "[Let us seek his friendship.]")],
    16: [("ויכתוב לו את הדברים האלה:",
          "«Upon this he wrote a letter, ‹and sent it unto him,› according to these words, saying,»")],
    17: [("המלך אלכסנדרוס ליונתן אחיו שלום.", "«King Alexander to his brother Jonathan sendeth greeting:»")],
    18: [("הנה שמעתי את שמעך", "«We have heard of thee,»"),
         ("כי איש חיל אתה,", "«that thou art a man of great power,»"),
         ("וכי יקרת להיות מאנשי בריתי.", "«and meet to be our friend.»")],
    19: [("לכן הנני נותן אותך כוהן הגדול לעמך",
          "«Wherefore now ‹this day› we ordain thee to be the high priest of thy nation,»"),
         ("ואוהב המלך יקרא לך.", "«and to be called the king’s friend;»{fn:kohengadol}")],
    20: [("ועתה קח נא מידי את נזר הזהב, ואת בגד הארגמן אשר שלחתי לך,",
          "«and therewithal he sent him a purple robe and a crown of gold:»{fn:argaman}"),
         ("ותהי נא ידך אתי", "«and require thee to take our part,»"),
         ("לדרוש את טובתי.", "«and keep friendship with us.»")],
    21: [("וילבש יונתן את בגדי הכהונה", "«Jonathan put on the holy robe,»"),
         ("בחודש השביעי בחג הסוכות, בשנת ששים ומאה,",
          "«So in the seventh month of the hundred and sixtieth year, at the feast of the tabernacles,»{fn:sukkos}"),
         ("ויאסוף חיל וכלי מלחמה.", "«and gathered together forces, and provided much armour.»")],
    22: [("ויהי כי הגיעו הדברים האלה אל אזני דימיטריוס,", "«Whereof when Demetrius heard,»"),
         ("ויצר לו מאוד ויאמר.", "«he was very sorry, and said,»")],
    23: [("מה זאת עשיתי", "«What have we done,»"),
         ("כי הקדימני אלכסנדרוס", "«that Alexander hath prevented us»"),
         ("להסב את לב העברים אליו", "«in making amity with the Jews»"),
         ("ולהתחזק בהם.", "«to strengthen himself?»")],
    24: [("ועתה אכתוב להם גם אני,", "«I also will write unto them ‹words of encouragement,›»"),
         ("וכבד אכבדם ביקר ובמתן,", "«and promise them dignities and gifts,»{fn:kabed}"),
         ("למען יפנו אלי להושיעני.", "«that I may have their aid.»")],
    25: [("וישלח להם ספרים לאמור.", "«He sent unto them therefore to this effect:»")],
    26: [("המלך דימיטריוס לעם יהודה שלום.",
          "«King Demetrius unto the people of the Jews sendeth greeting:»")],
    27: [("הנה שמעתי וישמח לבי", "«we have heard hereof, and are glad.»"),
         ("כי לא סרתם מאחרי לדבקה בפושעים בי,",
          "«and continued in our friendship, not joining yourselves with our enemies,»"),
         ("וכי שמרתם את בריתי אתכם.", "«Whereas ye have kept covenants with us,»{fn:letter}")],
    28: [("לכן שקדו ושמרו את ברית אהבה הזאת כל הימים.",
          "«Wherefore now continue ye still to be faithful unto us,»")],
    29: [("וגמלתי אף אני לכם ככל הטוב אשר תעשון עמדי,",
          "«and we will well recompense you for the things ye do in our behalf,»"),
         ("והסר אסיר כל עול מעל שכמכם", "«And will grant you many immunities,»"),
         ("והגדלתי חסדי עמכם.", "«and give you rewards.»")],
    30: [("והסירותי מכם ומכל היהודים כל מכס ותרומה,",
          "«And now do I free you, and for your sake I release all the Jews, from tributes,»"),
         ("את מכס המלח ואת מנת המלך.", "«and from the customs of salt, and from crown taxes,»{fn:crowns}")],
    31: [("את השלישית מתבואות הארץ", "«for the third part or the seed,»"),
         ("ואת החצי מכל פרי עץ", "«and the half of the fruit of the trees,»{fn:third}"),
         ("אשר לי המה.", "«And from that which appertaineth unto me to receive»")],
    32: [("והוסר כל משא מארץ יהודה",
          "«I release it ‹from this day forth,› so that they shall not be taken of the land of Judea,»"),
         ("ומשלושת הנפות החוברות לה בשומרון ובגליל",
          "«nor of the three governments which are added thereunto out of the country of Samaria and "
          "Galilee,»{fn:nafos}"),
         ("למן היום ועד עולם.", "«from this day forth for evermore.»")],
    33: [("והעיר ירושלים עם כל גבולה תהיה קודש,",
          "«Let Jerusalem also be holy and free, with the borders thereof,»{fn:kodesh}"),
         ("וחופשית מכל תרומה ומעשר המלך.", "«both from tenths and tributes.»")],
    34: [("גם את המצודה אשר בירושלים", "«And as for the tower which is at Jerusalem,»"),
         ("אתן ביד הכהן הגדול, להיאחז בה", "«I yield up authority over it, and give the high priest,»"),
         ("ולתת מצב בתוכה לשמרה כאוות נפשו.",
          "«that he may set in it such men as he shall choose to keep it.»{fn:akra}")],
    35: [("וכל שבויי היהודים אשר בארץ מלכותי",
          "«every one of the Jews, that were carried captives ‹out of the land of Judea› into any part of my "
          "kingdom,»"),
         ("לחופשי אשלחם בלי קחת פדיון נפשם,", "«Moreover I freely set at liberty»{fn:pidyon}"),
         ("וכל מכס וכל תרומה לא יורם מהם וממקניהם.",
          "«and I will that ‹all my officers› remit the tributes even of their cattle.»")],
    36: [("וכל החגים והשבתות וראשי החודשים ומועדי השנה,",
          "«Furthermore I will that all the feasts, and sabbaths, and new moons, and solemn days,»"),
         ("וגם שלושת ימים לפני החג ושלושת ימים אחר החג,",
          "«and the three days before the feast, and the three days after the feast»{fn:threedays}"),
         ("יהיו ימי חופש והרווחה לכל היהודים הדרים בארצי.",
          "«shall be all of immunity and freedom for all the Jews in my realm.»")],
    37: [("לא יפריע ולא ישבית איש אותם",
          "«Also no man shall have authority to meddle with or to molest any of them»"),
         ("ולא יעבור עליהם לכל דבר.", "«in any matter.»{fn:loyaavor}")],
    38: [("ושלושים אלף איש יחלצו מהם לחילי המלך,",
          "«I will further, that there be enrolled among the king’s forces about thirty thousand men of the "
          "Jews,»"),
         ("ונתתי להם את שכרם חלף עבודתם כאשר יינתן לחיילי,",
          "«unto whom pay shall be given, as belongeth to all king’s forces.»"),
         ("ומהם ישרתו בערי מבצר מלכותי.", "«And of them some shall be placed in the king’s strong holds,»")],
    39: [("וגם יבחרו מהם אנשים ליועצי המלך", "«of whom also some shall be set over the affairs of the kingdom,»"),
         ("ולשקוד על כל דבר גדול להיעשות באמונה.", "«which are of trust:»")],
    40: [("וראשיהם ונציביהם מקרבם ייקחו,", "«and I will that their overseers and governors be of themselves,»"),
         ("למען ישמרו כולם את חוקותם", "«and that they live after their own laws,»"),
         ("כאשר יסד עליהם המלך בארץ יהודה.", "«even as the king hath commanded in the land of Judea.»")],
    41: [("ושלושת הנפות בארץ שומרון והגליל הנוספות על ארץ יהודה",
          "«And concerning the three governments that are added to Judea from the country of Samaria,»"),
         ("לכהן הגדול תהיינה למנה,", "[they shall be the high priest’s portion;] ‹let them be joined with "
                                     "Judea,›"),
         ("ולו יעבדו,", "«that they may be reckoned to be under one,»"),
         ("למען דעת כי הוא אדוני הארץ לבדו.",
          "«nor bound to obey other authority than the high priest’s.»")],
    42: [("והעיר עכו ומגרשיה", "«As for Ptolemais, and the land pertaining thereto,»{fn:acco}"),
         ("הנני נותן אותה מתן להיכל בירושלים,", "«I give it as a free gift to the sanctuary at Jerusalem»"),
         ("לכל מלאכת עבודת הקודש.", "«for the necessary expenses of the sanctuary.»")],
    43: [("ומדי שנה בשנה אשקול חמש עשרה אלף שקל כסף",
          "«Moreover I give every year fifteen thousand shekels of silver»{fn:shekels}"),
         ("מבית אוצרי ומתבואת אדמתי.", "«out of the king’s accounts from the places appertaining.»")],
    44: [("ואת אשר לא שולם עוד מן הפקידים מימים אשר עברו,",
          "«And all the overplus, which the officers payed not in as in former time,»"),
         ("שלם ישלמו לעבודת ההיכל.", "«from henceforth shall be given toward the works of the temple.»")],
    45: [("וחמשת אלפים שקל כסף", "«And beside this, the five thousand shekels of silver,»"),
         ("אשר לקחו פקידי שנה בשנה מתבואת ההיכל",
          "«which they took from the uses of the temple out of the accounts year by year,»"),
         ("יינתנו לכוהנים אשר עבודת הקודש עליהם.",
          "«even those things shall be released, because they appertain to the priests that minister.»")],
    46: [("וכל איש אשר יאשם למלך בכל אשר יעשה לאשמה בה,",
          "«being indebted unto the king, or for any other matter,»"),
         ("ונס אל תוך ההיכל או אל כל סביבותיו,",
          "«And whosoever they be that flee unto the temple ‹at Jerusalem,› or be within the liberties "
          "hereof,»{fn:asylum}"),
         ("נקה ינקה", "«let them be at liberty,»"),
         ("ויד לא תיגע בו ובכל אשר לו בכל מדינות מלכותי.",
          "[No hand shall touch them,] «and all that they have in my realm.»")],
    47: [("וגם כסף יישקל מבית אוצרי לבנות ולחדש את הבית",
          "«For the building also and repairing of the works of the sanctuary expenses shall be given of the "
          "king’s accounts.»{fn:ezra}"),
         ("ולתקן את חומות ירושלים",
          "«Yea, and for the building of the walls of Jerusalem, ‹and the fortifying thereof round about, "
          "expenses shall be given out of the king’s accounts,›»"),
         ("וכל ארץ יהודה.", "«as also for the building of the walls in Judea.»")],
    48: [("ויהי כשמוע יונתן והעם את הדברים האלה,", "«Now when Jonathan and the people heard these words,»"),
         ("לא האמינו בהם, ולא פנו אליהם", "«they gave no credit unto them, nor received them,»"),
         ("כי זכרו את כל הרע אשר עשה לישראל,", "«because they remembered the great evil that he had done in Israel;»"),
         ("ואת הלחץ אשר לחץ אותם.", "«for he had afflicted them very sore.»{fn:lachatz}")],
    49: [("וייטבו דברי אלכסנדרוס בעיניהם,", "«But with Alexander they were well pleased,»"),
         ("יען אשר קדם אותם באהבה ובשלום,", "«because he was the first that entreated of true peace with them,»"),
         ("ויהיו בעוזריו כל הימים.", "«and they were confederate with him always.»")],
    50: [("והמלך אלכסנדרוס אסף חיל גדול", "«Then gathered king Alexander great forces,»"),
         ("ויצא למלחמה לקראת דימיטריוס.", "«and camped over against Demetrius.»")],
    51: [("ויהי הם נלחמים במערכה,", "«And after the two kings had joined battle,»"),
         ("וינוסו אנשי דימיטריוס.", "«Demetrius’ host fled:»"),
         ("ויהי ברדוף אחריהם,", "«but Alexander followed after him,»"),
         ("וגבר אלכסנדרוס.", "«and prevailed against them.»")],
    52: [("ותהי המלחמה ארוכה עד בא השמש,", "«And he continued the battle very sore until the sun went down:»"),
         ("ויפול דימיטריוס בין החללים.", "«and that day was Demetrius slain.»{fn:demetriusdeath}")],
    53: [("ויהי אחרי כן וישלח אלכסנדרוס מלאכים", "«Afterward Alexander sent ambassadors»"),
         ("אל תלמי מלך מצרים לאמור.", "«to Ptolemee king of Egypt with a message to this effect:»{fn:ptolemy}")],
    54: [("אחרי שובי אל ארץ אבותי", "«Forasmuch as I am come again to my realm,»"),
         ("ושבתי על כסא מלכותי", "«and am set in the throne of my progenitors,»"),
         ("והממשלה נכונה בידי.", "«and have gotten the dominion,»")],
    55: [("ואחרי הכותי את דימיטריוס", "«and overthrown Demetrius, ‹and recovered our country;›»"),
         ("במערכה,", "«For after I had joined battle with him,»"),
         ("והוא וחילו נגפו לפני,", "«both he and his host was discomfited by us,»"),
         ("וישבתי על כסא מלכותי.", "«so that we sit in the throne of his kingdom:»")],
    56: [("הנה אנוכי יצאתי לשחר פניך ולבקש את אהבתך.",
          "[Behold, I have come to seek your favor:] «let us make a league of amity together,»")],
    57: [("ועתה אם נא מצאתי חן בעינך", "«Now therefore» [if I have found favor in your eyes,]"),
         ("תנה את בתך לי לאשה.", "«and give me now thy daughter to wife:»")],
    58: [("ואנוכי אהיה לך לחתן", "«and I will be thy son in law,»"),
         ("והקרבתי לך אשכר", "«and will give both thee» [a gift,]"),
         ("ולבתך אתן מוהר ומתן כיד המלך.",
          "«and her» [a bride-price and gifts,] «as according to thy dignity.»{fn:bitcha}")],
    59: [("ויענהו המלך תלמי ויאמר.", "«Then Ptolemee the king gave answer, saying,»")],
    60: [("ברוך היום אשר שבת בו אל ארץ אבותיך", "«Happy be the day wherein thou didst return into the land of thy fathers,»"),
         ("וישבת על כסא מלכותם,", "«and satest in the throne of their kingdom.»"),
         ("ועלי לעשות ככל אשר שאלת.", "«And now will I do to thee, as thou hast written:»")],
    61: [("אך בא נא לקראתי לעכו", "«meet me therefore at Ptolemais,»"),
         ("ונראה פנים", "«that we may see one another;»"),
         ("והתחתנתי בך כאשר דברת.", "«for I will marry my daughter to thee according to thy desire.»")],
    62: [("ויהי בשנת מאה וששים ושתים,", "«in the hundred threescore and second year:»"),
         ("ויצא המלך תלמי ממצרים עם קליאופטרה בתו,",
          "«So Ptolemee went out of Egypt with his daughter Cleopatra,»{fn:cleopatra}"),
         ("ויבואו לעכו.", "«and they came unto Ptolemais»")],
    63: [("ואלכסנדרוס בא לקראתו", "«Where ‹king› Alexander meeting him,»"),
         ("וייתן לו תלמי את בתו לאשה,", "«he gave unto him his daughter ‹Cleopatra,›»"),
         ("ויעשו משתה גדול בעכו", "«and celebrated her marriage at Ptolemais with great glory,»"),
         ("כיד המלכים.", "«as the manner of kings is.»{fn:mishteh}")],
    64: [("ויכתוב אלכסנדרוס ספרים ליונתן,", "«Now ‹king› Alexander had written unto Jonathan,»"),
         ("ויבקש ממנו לבוא אליו ולהראות לפניו.", "«that he should come and meet him.»")],
    65: [("ויבוא יונתן בתפארת גדולה לעכו,", "«Who thereupon went honourably to Ptolemais,»"),
         ("וימצא שם את שני המלכים", "«where he met the two kings,»"),
         ("וייתן להם ולאוהביהם משאות יקרות זהב וכסף",
          "«and gave them and their friends silver and gold, and many presents,»"),
         ("וימצא חן בעיניהם.", "«and found favour in their sight.»")],
    66: [("ויבואו גם מאנשי רשע בישראל שמה",
          "«At that time certain pestilent fellows of Israel, men of a wicked life, assembled themselves against "
          "him,»"),
         ("להוציא את דיבתם רעה על יונתן,", "«to accuse him:»{fn:dibah}"),
         ("ולא אבה המלך שמוע לקולם.", "«but the king would not hear them.»")],
    67: [("ויצווה להפשיט את יונתן את בגדיו",
          "«Yea more than that, the king commanded to take off his garments,»{fn:hafshet}"),
         ("ולהלבישו בגדי ארגמן.", "«and clothe him in purple:»"),
         ("ויעשו כן,", "«and they did so.»"),
         ("ויושיבהו המלך אצלו.", "«And he made him sit by himself,»")],
    68: [("ויצווה אחרי כן את שריו", "«and said into his princes,»"),
         ("להעבירו ברחובות העיר ולקרא לפניו.",
          "«Go with him into the midst of the city, and make proclamation,»{fn:mordechai}")],
    69: [("איש איש אשר יעז פניו למרות כבוד יונתן", "«that no man complain against him of any matter,»"),
         ("או לעשות לו רעה גדולה או קטנה", "«and that no man trouble him for any manner of cause.»"),
         ("דמו בראשו.", "[His blood shall be upon his own head.]")],
    70: [("ויהי כי ראו מלשיניו כי כבדהו המלך", "«Now when his accusers saw that he was honoured»"),
         ("והלבישו ארגמן,", "«and clothed in purple,»"),
         ("וכי קראו ככה לפניו,", "«according to the proclamation,»"),
         ("ויברחו כולם וינוסו.", "«they fled all away.»")],
    71: [("ויכבדהו המלך נגד כל העם,", "«So the king honoured him,» [before all the people,]"),
         ("ויפקוד אותו כמספר אוהביו,", "«and wrote him among his chief friends,»"),
         ("וישם אותו לראש ולנגיד.", "«and made him a duke, and partaker of his dominion.»{fn:friends}")],
    72: [("ואחרי כן שב יונתן", "«Afterward Jonathan returned»"),
         ("בשלום ובשמחה ירושלימה.", "«to Jerusalem with peace and gladness.»")],
    73: [("ויהי בשנת חמש וששים ומאה,", "«Furthermore in the» «hundred threescore and fifth year»"),
         ("ויבוא דימיטריוס בן דימיטריוס מאי קריטה",
          "«came Demetrius son of Demetrius out of Crete»{fn:demetrius2}"),
         ("וישב אל ארץ אבותיו.", "«into the land of his fathers:»")],
    74: [("וישמע אלכסנדרוס", "«Whereof when ‹king› Alexander heard tell,»"),
         ("ויזעף לבו,", "«he was right sorry,»"),
         ("וילך וישוב מהר לאנטוכיא.", "«and returned into Antioch.»")],
    75: [("ויפקד דימיטריוס פקיד את אפולוניוס", "«Then Demetrius made Apollonius»"),
         ("אשר היה נציב ארם תחתון", "«the governor of Celosyria his general,»{fn:apollonius}"),
         ("ויזעק חיל גדול", "«who gathered together a great host,»"),
         ("וייחן על יבנה.", "«and camped in Jamnia,»{fn:yavneh}")],
    76: [("וישלח מלאכים אל יונתן הכהן לאמור.", "«and sent unto Jonathan the high priest, saying,»")],
    77: [("לא התייצב איש לפני בלתי אתה לבדך,", "«Thou alone liftest up thyself against us,»{fn:yisyatzev}"),
         ("ורק למענך הייתי לחרפה,", "«and I am laughed to scorn for thy sake, and reproached:»"),
         ("ועתה הגד לי הרק על ההרים כוחך.", "«and why dost thou vaunt thy power against us in the mountains?»")],
    78: [("אם איש חיל אתה", "«Now therefore, if thou trustest in thine own strength,»"),
         ("רדה אלי אל המישור", "«come down to us into the plain field,»{fn:mishor}"),
         ("ויבחן כוחנו,", "«and there let us try the matter together:»"),
         ("כי כוח הערים אתי.", "«for with me is the power of the cities.»")],
    79: [("וכי תשאלך נפשך לאמור", "«Ask and learn»"),
         ("מה כוחי וכוח העם אשר לרגלי כי בטחתי בו.", "«who I am, and the rest that take our part,»")],
    80: [("והגדתי לך", "«and they shall tell thee»"),
         ("כי לא תוכל לעמוד לפני העם", "«that thy foot is not able to stand before our face;»"),
         ("אשר הכו את אבותיך פעמים בארץ מושבותם.", "«for thy fathers have twice been put to flight in their own land.»")],
    81: [("ואיך תוכל לקום לפני החיל הנורא הזה עם סוס ורכב במישור",
          "«Wherefore now thou shalt not be able to abide the horsemen and so great a power in the plain,»"),
         ("אשר אין שם הרים וסלעים", "«where is neither stone nor flint,»"),
         ("לנוס ולהסתתר בם.", "«nor place to flee unto.»")],
    82: [("ויהי כשמוע יונתן את דברי אפולוניוס", "«So when Jonathan heard these words of Apollonius,»"),
         ("ויתעצב אל לבו,", "«he was moved in his mind,»"),
         ("ויקח עשרת אלפים איש בחור ויצא מירושלים,", "«and choosing ten thousand men he went out of Jerusalem,»"),
         ("ושמעון אחיו בא לקראתו לעזור לו,", "«where Simon his brother met him for to help him.»"),
         ("ויעתק את מחנהו לפני יפו.", "«And he pitched his tents against Joppa:»")],
    83: [("וימאנו יושבי יפו לתיתו בוא העירה,", "«but» «they of Joppa shut him out of the city,»"),
         ("כי אנשי אפולוניוס בקרבה.", "«because Apollonius had a garrison there.»")],
    84: [("ויהי כי הרעיש את החומות,", "«Then ‹Jonathan› laid siege unto it:»"),
         ("ויחרדו יושבי העיר ויפתחו את השערים,", "«whereupon they of the city let him in for fear:»"),
         ("ותהי העיר ביד יונתן.", "«and so Jonathan won Joppa.»{fn:yafo}")],
    85: [("וישמע אפולוניוס", "«Whereof when Apollonius heard,»"),
         ("וייחן את פני העיר", "[camped before the city;]"),
         ("עם שלושת אלפים פרשים וחיל כבד רגלי", "«he took three thousand horsemen, with a great host of footmen,»"),
         ("ויתנכל ללכת אשדודה,", "«and went to Azotus as one that journeyed,»"),
         ("למען התיקו מן העיר אל המישור,", "«and therewithal drew him forth into the plain.»{fn:feint}"),
         ("כי נשען על רוב סוסיו.",
          "«because he had a great number of horsemen, in whom he put his trust.»")],
    86: [("וייסע יונתן אחריהם על דרך אשדוד,", "«Then Jonathan followed after him to Azotus,»"),
         ("ותחל המלחמה בין שתי המחנות.", "«where the armies joined battle.»")],
    87: [("ואפלוניוס השאיר בהיחבא אלף פרש במחנה מאחריו.",
          "«Now Apollonius had left a thousand horsemen in ambush.» [behind them]{fn:square}")],
    88: [("ויהי כי הכיר יונתן כי המארב בעקבו,", "«And Jonathan knew that there was an ambushment behind him;»"),
         ("וכי הוא משוטט סביב למחנה לירות בחצים על העם,",
          "«for they had compassed in his host, and cast darts at the people,»"),
         ("ויצווה יונתן את אנשי צבאו לעמוד איש תחתיו.",
          "«But the people stood still, as Jonathan had commanded them:»")],
    89: [("ויורו המורים מן הבוקר עד הערב", "[The archers shot] «from morning till evening.»"),
         ("עד הלאות הסוסים.", "«and so the enemies’ horses were tired.»")],
    90: [("וירא שמעון כי עייפים הם,", "[Shimon saw that they were weary] «(for the horsemen were spent)»"),
         ("וימהר וינהג את חילו לקראתם,", "«Then brought ‹Simon› forth his host, and set them against the "
                                         "footmen,»"),
         ("ויתגר בם וינוסו.", "«who were discomfited by him, and fled.»")],
    91: [("וישוטו על פני השדה אנה ואנה", "«The horsemen also, being scattered in the field,»"),
         ("וינוסו אשדודה,", "«fled to Azotus,»"),
         ("ויחפזו אל בית דגון אלוהיהם להימלט שמה.",
          "«and went into Bethdagon, their idol’s temple, for safety.»")],
    92: [("ויבוז יונתן את אשדוד ואת בנותיה",
          "«But Jonathan ‹set fire on› Azotus, and the cities round about it, and took their spoils;»"),
         ("וישרוף את העיר ואת בית דגון וכל הנמלטים בתוכו.",
          "«and the temple of Dagon, with them that were fled into it, he burned with fire.»{fn:dagon}")],
    93: [("ויהי מספר החללים והנשרפים כשמונת אלפים נפש.",
          "«Thus there were burned and slain with the sword well nigh eight thousand men.»")],
    94: [("ויפן יונתן משם ויצר על אשקלון,",
          "«And from thence Jonathan removed his host, and camped against Ascalon,»"),
         ("ויצאו אנשי העיר לקראתו", "«where the men of the city came forth,»"),
         ("ויאספוהו בכבוד גדול העירה.", "«and met him with great pomp.»")],
    95: [("וייקח יונתן אחרי כן את חילו", "«After this returned Jonathan and his host»"),
         ("ואת הרכוש אשר רכוש", "«having any spoils.»{fn:any}"),
         ("וישב ירושלימה.", "«unto Jerusalem,»")],
    96: [("וישמע אלכסנדרוס", "«Now when king Alexander heard these things,»"),
         ("ויוסף עוד לכבדו מקדם", "«he honoured ‹Jonathan› yet more.»"),
         ("וישלח לו אבנט זהב", "«And sent him a buckle of gold,»{fn:avnet}"),
         ("כאשר יחגרו שארי המלכים", "«as the use is to be given to such as are of the king’s blood:»"),
         ("וייתן לו את עקרון ואת גבולה לאחוזת עולם.",
          "«he gave him also Accaron with the borders thereof in possession.»{fn:ekron}")],
}

AZOTUS = r"""\fnfig{THE BATTLE OF AZOTUS}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round,>=stealth]
\draw[line width=.6pt,fill=black!15] (196,0) rectangle (250,22);
\node[anchor=base] at (223,9) {AZOTUS}; \node[anchor=base] at (223,18) {Beis Dagon};
\draw[line width=.6pt] (20,30) rectangle (140,44); \node[anchor=base] at (80,39.5) {APOLLONIUS: FOOT};
\draw[dash pattern=on 2pt off 1.2pt,line width=.7pt] (110,92) ellipse [x radius=78, y radius=27];
\draw[line width=.6pt,fill=black!15] (62,80) rectangle (114,104);
\node[anchor=base] at (88,90) {YONASAN}; \node[anchor=base] at (88,99) {stands fast};
\draw[line width=.6pt] (122,82) rectangle (162,100); \node[anchor=base] at (142,93.5) {SHIMON};
\draw[->,line width=.7pt] (32.4,97) -- (32,91); \draw[->,line width=.7pt] (187.6,87) -- (188,93);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (20,92) {1};
\node[anchor=base] at (110,131) {1,000 HORSE ON EVERY SIDE};
\draw[->,line width=.7pt] (142,81) -- (128,45);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (145,60) {2};
\draw[->,line width=.7pt] (176,70) .. controls (200,58) .. (218,23);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (212,50) {3};
\end{tikzpicture}}{\textbf{1} The thousand horse surround Yonasan’s army and shoot at it all day; it stands fast
(vv.~87--89); \textbf{2} Shimon attacks the foot, which breaks (v.~90); \textbf{3} the horse flee to Beis Dagon
(v.~91). Not to scale.}"""

FN = {
    "alexander": "Known to historians as Alexander Balas. The year 160 is 152 BCE. Josephus: the soldiers in "
                 "Ptolemais betrayed it to him, “for they were at enmity with Demetrius, on account of his insolence "
                 "and difficulty of access” "
                 "(<i>Antiquities</i> 13.2.1).",
    "nefesh": f"Fränkel’s words recall another Yonasan: {he('ונפש יהונתן נקשרה בנפש דוד')} (<i>I Shmuel</i> "
              "18:1). And Demetrius fears as Yosef’s brothers did after Yaakov died, "
              f"{he('והשב ישיב לנו את כל הרעה אשר גמלנו אתו')} (<i>Bereishis</i> 50:15).",
    "hostages": "The sons of the leading men, whom Bacchides had shut up in the Akra (9:54).",
    "harisot": f"As Amos foretold of the fallen booth of David: {he('והרסתיו אקים ובניתיה כימי עולם')} "
               "(<i>Amos</i> 9:11).",
    "zion": "Yehudah had walled Mount Zion (4:58), and Antiochus Eupator had pulled the wall down (6:66). Josephus: the "
            "walls were “rebuilt with square stones” (<i>Antiquities</i> 13.2.1).",
    "forts": "The forts of 9:51–53. Josephus: they “fled to Antioch, excepting those that were in the city "
             "Bethsura, and those that were in the citadel” (<i>Antiquities</i> 13.2.1).",
    "miklat": f"Fränkel’s {he('מקלט')} is the Torah’s word for the cities of refuge, {he('ערי מקלט')} "
              "(<i>Bamidbar</i> 35:11). Shimon took Beis Tzur from them later (11:74–75).",
    "telaah": f"Moshe’s words to the king of Edom: {he('אתה ידעת את כל התלאה אשר מצאתנו')} (<i>Bamidbar</i> "
              "20:14).",
    "nimtza": f"As Pharaoh said of Yosef, {he('הנמצא כזה איש')} (<i>Bereishis</i> 41:38). Josephus: Alexander "
              "“told his friends that he could not at present find any one else that might afford him better "
              "assistance than Jonathan” (<i>Antiquities</i> 13.2.2).",
    "kohengadol": "The kings had made the office theirs to give and to sell: Yason bought it from Antiochus IV, "
                  "and Menelaus outbid him by three hundred talents (<i>II Maccabees</i> 4:7–10, 24). Demetrius had "
                  "given it to Alcimus (7:9), who died in the year 153 (9:55–57).",
    "argaman": f"So Mordechai went out from the king {he('בלבוש מלכות')} … "
               f"{he('ועטרת זהב גדולה ותכריך בוץ וארגמן')} (<i>Esther</i> 8:15). On purple, see 8:17.",
    "sukkos": "Sukkos of the year 160, in the autumn of 152 BCE. Josephus: “four years after the death of his "
              "brother Judas, for at that time no high priest had been made” (<i>Antiquities</i> 13.2.3); by this "
              "book’s dates it was eight years (9:3). Josephus counts Yehudah himself as Kohen Gadol (12.11.2); "
              "this book gives the office to none of the family before Yonasan.",
    "kabed": f"Balak’s promise to Bilam: {he('כי כבד אכבדך מאד')} (<i>Bamidbar</i> 22:17).",
    "letter": "The letter never names Yonasan, whom Alexander had just made Kohen Gadol; it speaks only of “the "
              "high priest” (vv. 34, 41). Josephus’s copy is addressed “to Jonathan, and to the nation of the "
              "Jews” (<i>Antiquities</i> 13.2.3).",
    "crowns": "Josephus: “I forgive you the tax upon salt, and the value of the crowns which you used to offer to "
              "me” (<i>Antiquities</i> 13.2.3).",
    "third": f"Pharaoh, through Yosef, took a fifth: {he('ונתתם חמישית לפרעה')} (<i>Bereishis</i> 47:24).",
    "nafos": f"Fränkel’s word is from the list of Menashe’s cities, {he('שלשת הנפת')} (<i>Yehoshua</i> 17:11). "
             "The three districts are named in 11:37: Apherema, Lydda and Ramathem.",
    "kodesh": f"Yoel’s promise: {he('והיתה ירושלם קדש וזרים לא יעברו בה עוד')} (<i>Yoel</i> 4:17). Josephus: "
              "“holy and inviolable, and free from the tithe, and from the taxes” (<i>Antiquities</i> 13.2.3).",
    "akra": "It was not handed over. The men of the Akra held out until Shimon starved them out, in the year 171 "
            "(13:50–53).",
    "pidyon": f"As Yeshayahu said of Koresh: {he('וגלותי ישלח לא במחיר ולא בשחד')} (<i>Yeshayahu</i> 45:13).",
    "threedays": "Josephus has only “three days before each of them” (<i>Antiquities</i> 13.2.3). The Mishnah, "
                 "too, counts three days before a festival, but of idolaters: "
                 f"{he('שלשה ימים אסור לשאת ולתת עמהן')}, for three days one may not do business with them "
                 "(<i>Avodah Zarah</i> 1:1).",
    "loyaavor": f"The Torah’s words for the new husband: {he('לא יצא בצבא ולא יעבר עליו לכל דבר')} "
                "(<i>Devarim</i> 24:5).",
    "acco": "A gift of what was not his: Alexander held Ptolemais (v. 1). Josephus’s copy of the letter leaves it "
            "out.",
    "shekels": "Josephus: yearly, “for the expenses about the sacrifices, one hundred and fifty thousand "
               "[drachmae]”; and, for v. 45, “those ten thousand drachmae which the kings received from the temple” "
               "(<i>Antiquities</i> 13.2.3).",
    "asylum": "The Torah gives the altar no power to shield a murderer: "
              f"{he('מעם מזבחי תקחנו למות')} (<i>Shemos</i> 21:14). Yoav took hold of its horns, and was put to "
              "death all the same (<i>I Melachim</i> 2:28, 34).",
    "ezra": f"As Koresh decreed for the Second Temple: {he('ונפקתא מן בית מלכא תתיהב')}, “and let the expenses be "
            "given out of the king’s house” (<i>Ezra</i> 6:4).",
    "lachatz": f"Fränkel’s words are said of Egypt: {he('וגם ראיתי את הלחץ אשר מצרים לחצים אתם')} "
               "(<i>Shemos</i> 3:9). What Demetrius feared (v. 5) had come about.",
    "demetriusdeath": "Josephus: Demetrius’s left wing routed the enemy, but “his horse carried him into a deep "
                      "bog,” and he fell under many wounds, having “reigned eleven years” (<i>Antiquities</i> "
                      "13.2.4).",
    "ptolemy": "Ptolemy Philometor (<i>Antiquities</i> 13.4.1). In his reign, Josephus says, Onias, son of the "
               "Kohen Gadol Onias, built a temple at Leontopolis, “like indeed to that in Jerusalem, but smaller "
               "and poorer” (13.3.1–3). The Talmud tells of Chonyo son of Shimon HaTzaddik, who fled "
               f"{he('לאלכסנדריא של מצרים ובנה שם מזבח')}; Rabbi Meir says it was for idolatry, Rabbi Yehudah "
               "for the sake of Heaven (<i>Menachos</i> 109b). Kohanim who served in Beis Chonyo may not serve in "
               "the Beis HaMikdash (<i>Menachos</i> 13:10).",
    "bitcha": "Fränkel’s words recall the thistle’s message to the cedar in Yehoash’s parable, "
              f"{he('תנה את בתך לבני לאשה')} (<i>II Melachim</i> 14:9), and Shechem’s offer, "
              f"{he('מהר ומתן')} (<i>Bereishis</i> 34:12).",
    "cleopatra": "The year 162 is 150 BCE. Josephus: “for her portion gave her as much silver and gold as became "
                 "such a king to give” (<i>Antiquities</i> 13.4.1). Ptolemy later took her from Alexander and gave "
                 "her to Demetrius II (11:12, 15).",
    "mishteh": f"Fränkel tells it in the words of Esther’s wedding feast: {he('ויעש המלך משתה גדול')} … "
               f"{he('ויתן משאת כיד המלך')} (<i>Esther</i> 2:18).",
    "dibah": f"Fränkel joins Yosef’s report, {he('ויבא יוסף את דבתם רעה')} (<i>Bereishis</i> 37:2), to the "
             f"spies’, {he('מוצאי דבת הארץ רעה')} (<i>Bamidbar</i> 14:37).",
    "hafshet": "In the words of the passing of the Kehunah from Aharon to Elazar: "
               f"{he('והפשט את אהרן את בגדיו והלבשתם את אלעזר בנו')} (<i>Bamidbar</i> 20:26).",
    "mordechai": f"As Mordechai was honored: {he('והרכיבהו על הסוס ברחוב העיר וקראו לפניו ככה')} "
                 "(<i>Esther</i> 6:9; see v. 70).",
    "friends": "The Greek: “among the first friends,” a rank at court, and “general and meridarch,” governor of a "
               "district.",
    "demetrius2": "The year 165 is 147 BCE. Josephus: he came “with a great number of mercenary soldiers, which "
                  "Lasthenes, the Cretian, brought him” (<i>Antiquities</i> 13.4.3). On Lasthenes, see 11:34–35.",
    "apollonius": f"Celosyria, “hollow Syria”; Fränkel has {he('ארם תחתון')}, “lower Aram.” Josephus makes "
                  "Apollonius Alexander’s governor of Celesyria, and has Alexander pretend “to be glad” of his "
                  "defeat, “because he had fought with Jonathan his friend and ally against his directions” "
                  "(<i>Antiquities</i> 13.4.3–4).",
    "yavneh": f"A Philistine city: Uziyahu breached {he('את חומת גת ואת חומת יבנה ואת חומת אשדוד')} "
              "(<i>II Divrei HaYamim</i> 26:6). In the siege of Jerusalem, Rabban Yochanan ben Zakkai asked "
              f"Vespasian, {he('תן לי יבנה וחכמיה')}, “give me Yavneh and its Sages” (<i>Gittin</i> 56b).",
    "yisyatzev": f"The promise to Yehoshua: {he('לא יתיצב איש לפניך כל ימי חייך')} (<i>Yehoshua</i> 1:5).",
    "mishor": "So the servants of the king of Aram advised him: "
              f"{he('ואולם נלחם אתם במישור אם לא נחזק מהם')} (<i>I Melachim</i> 20:23); they were beaten in the "
              "plain too (20:29). Josephus: “let us have the battle in such a place of the country where we may "
              "fight with weapons, and not with stones” (<i>Antiquities</i> 13.4.3).",
    "yafo": "Yehudah had burned the harbor of Joppa by night, after its people drowned at least two hundred Jews "
            "(<i>II Maccabees</i> 12:3–7). Shimon later made it Judea’s port (14:5).",
    "feint": f"Fränkel tells it in the words of the ambush at Ai, {he('עד התיקנו אותם מן העיר')} "
             f"(<i>Yehoshua</i> 8:6), and of Yeshayahu’s rebuke, {he('על סוסים ישענו ויבטחו על רכב כי רב')} "
             "(31:1).",
    "square": "Josephus: Yonasan set “his army to stand in a square battle-array,” and the darts fell “upon "
              "the shields that were united and conjoined together” "
              "(<i>Antiquities</i> 13.4.4). See the diagram.",
    "dagon": "Dagon fell before the Aron there (<i>I Shmuel</i> 5:2–4). Yehudah had pulled down its altars "
             "(5:65); its people showed Ptolemy the ruins (11:4).",
    "any": "So the English; the Greek has “many spoils.”",
    "avnet": f"The Greek has a golden clasp, Fränkel an {he('אבנט')}, the Kohen’s sash (<i>Shemos</i> "
             "28:4). Josephus: “a golden button,” given to “the king’s kinsmen” (<i>Antiquities</i> 13.4.4).",
    "ekron": f"From the conquests of Yehudah: {he('ואת עקרון ואת גבולה')} (<i>Shoftim</i> 1:18).",
}

FIGS = {"square": AZOTUS}
