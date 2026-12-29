"""Chapter 2: Mattisyahu at Modiin, the flight to the wilderness, and Mattisyahu's last words."""
from chapters import he

SECTIONS = [(1, 13), (14, 28), (29, 41), (42, 49), (50, 73)]

INTROS = [
    "[The persecution has reached every town of Judea. Now the book turns to the family that will lead the "
    "resistance: the Kohen Mattisyahu and his five sons, of Modiin. When the king’s officers come to Modiin to "
    "make its people sacrifice, Mattisyahu refuses, strikes down the first Jew who comes forward to obey, and "
    "flees with his sons to the hills. Before his death, a year later, he charges his sons to fight for the "
    "Torah. The chapter opens with his lament over Jerusalem.]",
    "[The king’s officers arrive in Modiin and call on Mattisyahu, as the town’s leading man, to set the "
    "example.]",
    "[Mattisyahu and his sons flee to the hills, and many who are faithful to the Torah go out to the "
    "wilderness. One band, hidden in a cave, is attacked on Shabbos and dies without lifting a hand.]",
    "[Mattisyahu and his followers resolve to defend themselves even on Shabbos. Joined by the Chasidim, they "
    "go through the land, pulling down the idolatrous altars and restoring the bris.]",
    "[Mattisyahu’s last words to his sons: the deeds of the fathers, from Avraham to Daniel, as a lesson for a "
    "time of trial, and his charge to them. He names Shimon their counselor and Yehudah their commander, and "
    "dies.]",
]

A = {
    1: [("בימים ההם", "«In those days ‹arose›»"),
        ("היה כהן בישראל", "[there was] «a priest» [in Israel,]"),
        ("ושמו מתתיהו", "[whose name was] «Mattathias»,{fn:hasmonean}"),
        ("בן יוחנן בן שמעון", "«the son of John, the son of Simeon,»"),
        ("מבני יהויריב", "«of the sons of Joarib,»{fn:joarib}"),
        ("בירושלים", "«from Jerusalem,»"),
        ("והוא יושב בהר מודעית.", "«and dwelt in Modin», i.e., Modiin, [in the hills].{fn:modin}")],
    2: [("ויהיו לו חמישה בנים", "«And he had five sons,»{fn:sons}"),
        ("ואלה שמותם.", "[and these are their names:]"),
        ("יוחנן הקדשי,", "«Joannan, called Caddis:»")],
    3: [("שמעון התסי", "«Simon; called Thassi:»"),
        ("ויהודה המכבי.", "«Judas, who was called Maccabeus:»{fn:maccabee}")],
    4: [("אלעזר החורני", "«Eleazar, called Avaran:»"),
        ("ויונתן הופסי.", "«and Jonathan, whose surname was Apphus.»")],
    5: [("וירא מתתיהו את התועבות", "«And when he» [Mattisyahu] «saw the blasphemies»"),
        ("אשר ביהודה ובירושלים", "«that were committed in Juda and Jerusalem,»"),
        ("ויקונן ויאמר:", "[he lamented, and] «He said,»")],
    6: [("אוי לי", "«Woe is me!»"),
        ("כי נולדתי לחזות את שבר עמי", "«wherefore was I born to see this misery of my people,»{fn:lament}"),
        ("וקריה הקדושה בידי בני נכר.",
         "«and of the holy city, ‹and to dwell there,› when it was delivered into the hand of the enemy,»")],
    7: [("מקדש אלוה בכף זרים,", "«and the sanctuary into the hand of strangers?»"),
        ("והיכלו לזרא כאיש חרם.", "«Her temple is become as a man without glory.»")],
    8: [("כל מחמודיו נהלכו,", "«Her glorious vessels are carried away into captivity,»"),
        ("עוללים בחוצות נחנקו,", "«her infants are slain in the streets,»"),
        ("ומבחר בחורים לטבח הובלו.", "«her young men with the sword of the enemy.»")],
    9: [("צבי תפארתנו לחבל שוסים,", "[The pride of our glory is given to a band of plunderers,]"),
        ("ורכושנו שלל גויים.",
         "[and our wealth is the spoil of nations:] «What nation hath not ‹had a part in her kingdom and› "
         "gotten of her spoils?»")],
    10: [("חלפה כלתה כל הדרה,", "«All her ornaments are taken away;»"),
         ("שרתי במדינות נהפכה לשפחה.", "«of a free woman she is become a bondslave.»")],
    11: [("מקדש ה׳ לשמה,", "«And, behold, our sanctuary,» [the Sanctuary of %H%,] «is laid waste,»"),
         ("ותפארתנו למשיסה.", "«even our beauty and our glory,» [is given over to plunder;]"),
         ("שדוד ושמם בכף עם לועז.",
          "[it is robbed and desolate in the hand of a people of foreign speech:] «and the Gentiles ‹have "
          "profaned it.›»")],
    12: [("ועתה", "[And now,]"),
         ("איככה לא אקוץ בחיי.",
          "[how shall I not loathe my life?] ‹To what end therefore shall we live any longer?›")],
    13: [("ויקרעו מתתיהו ובניו את בגדיהם", "«Then Mattathias and his sons rent their clothes,»"),
         ("וילבשו שק", "«and put on sackcloth,»"),
         ("ויתאבלו מאוד.", "«and mourned very sore.»")],
    14: [("ויהי כאשר באו פקידי המלך עיר מודעית",
          "«In the mean while the king’s officers,» «came into the city Modin,»{fn:officers}"),
         ("להעביר את העם מתורת ה׳ לעבודת האלילים",
          "«such as compelled the people to revolt,» [to turn the people from the Torah of %H% to the worship "
          "of idols,]"),
         ("ולזבוח להם.", "«to make them sacrifice.»")],
    15: [("וילוו אליהם רבים מבני ישראל,", "«And when many of Israel came unto them,»"),
         ("ומתתיהו ובניו התחזקו.", "«Mattathias also and his sons ‹came together›» [and stood firm].")],
    16: [("ויאמרו שרי המלך אל מתתיהו לאמור.",
          "«Then answered the king’s officers, and said to Mattathias on this wise,»")],
    17: [("הן איש נגיד ונכבד אתה בקרב עמך,",
          "«Thou art a ruler, and an honourable and great man in this city,» [among your people,]"),
         ("ומספר בניך רבים וגם רבה משפחתך,", "«and strengthened with sons and brethren:»"),
         ("לכן קרב נא אתה ראשונה", "«Now therefore come thou first,»"),
         ("לעשות את מצות המלך", "«and fulfil the king’s commandment,»"),
         ("כאשר עשו בכל מדינות מלכותו,",
          "«like as all the heathen have done,» [in all the provinces of his kingdom,]"),
         ("וגם כל אנשי יהודה וירושלים.",
          "«yea, and the men of Juda also, and such as remain at Jerusalem:»")],
    18: [("ואתה ובניך תמצאו חן בעיני המלך,",
          "«so shalt thou and thy house be in the number of the king’s friends,»{fn:friends}"),
         ("וייתן לכם זהב וכסף ומתנות יקרות.",
          "«and thou and thy children shall be honoured with silver and gold, and many rewards.»")],
    19: [("וישא מתתיהו את קולו ויאמר.", "«Then Mattathias answered and spake with a loud voice,»")],
    20: [("אם אמנם יסורו כל עבדי המלך", "«Though all the nations that are under the king’s dominion»"),
         ("גוי גוי מאלוהיו", "«and fall away every one» [nation from its god,]"),
         ("וישמעון לקולו", "«obey him,» «and give consent to his commandments:»"),
         ("להמיר את חוקות אבותיהם.",
          "[to exchange the statutes of their fathers,] «from the religion of their fathers,»")],
    21: [("לא כן אנכי ומשפחתי,", "[not so] «Yet will I and my sons and my brethren»"),
         ("כי לא נסור ימין ושמאל", "[we will not turn aside] «either on the right hand, or the left.»"),
         ("מאחרי חוקות אבותינו.", "«walk in the covenant of our fathers.»")],
    22: [("חלילה לנו", "«God forbid»"),
         ("לשוב ממצוות ה׳ אלוהינו", "«that we should forsake the law and the ordinances» [of %H% our God,]"),
         ("ולהפר בריתו אתנו.", "[and break His covenant with us.]")],
    23: [("לכן את דתי המלך לא נעשה,", "«We will not hearken to the king’s words,»"),
         ("ואת חוקותינו לא נמיר בחוקות המלך.",
          "[nor exchange our statutes for the king’s statutes,] «to go from our religion,»")],
    24: [("ויהי ככלותו לדבר,", "«Now when he had left speaking these words,»"),
         ("ויגש איש מבני ישראל", "«there came one of the Jews»"),
         ("לעיני כל הניצבים", "«in the sight of all» [who stood there,]"),
         ("אל הבמה אשר במודעית לזבוח זבח", "«to sacrifice on the altar which was at Modin,»"),
         ("כאשר ציוה המלך.", "«according to the king’s commandment.»")],
    25: [("וירא מתתיהו,", "«Which thing when Mattathias saw,»"),
         ("ויחם לבבו", "«and his reins trembled,»"),
         ("ותבער קנאתו על תורת אלוהיו.",
          "«he was inflamed with zeal,» [for the Torah of his God;] ‹neither could he forbear to shew his "
          "anger according to judgment:›")],
    26: [("וירוץ בחמתו אל האיש,", "«wherefore he ran,» [in his fury, at the man,]"),
         ("וימיתהו אצל הבמה,", "«and slew him upon the altar.»"),
         ("וגם את הפקיד המית,",
          "«Also the king’s commissioner, ‹who compelled men to sacrifice,› he killed ‹at that "
          "time,›»{fn:apelles}"),
         ("ויתוץ את הבמה.", "«and the altar he pulled down.»")],
    27: [("ויקנא לתורת אלוהיו", "«Thus dealt he zealously for the law of God»"),
         ("כאשר עשה פנחס לזמרי בן סלוא.",
          "«like as Phinees did unto Zambri the son of Salom», i.e., Pinchas to Zimri ben Salu.{fn:pinchas}")],
    28: [("וירץ אחרי כן בתוך העיר", "[Then he ran] «throughout the city»"),
         ("ויקרא בקול גדול ויאמר:", "«And ‹Mattathias› cried» «with a loud voice, saying,»"),
         ("מי האיש החרד לתורת אלוהיו", "«Whosoever is zealous of the law,»{fn:milashem}"),
         ("ומחזיק בבריתו —", "«and maintaineth the covenant,»"),
         ("יבא אחרי.", "«let him follow me.»")],
    29: [("ויברח הוא ובניו אל הרי המדבר,",
          "«So he and his sons fled into the mountains,» [of the wilderness,]{fn:flight}"),
         ("ויעזבו כל אשר להם בתוך העיר.", "«and left all that ever they had in the city.»")],
    30: [("וכל האנשים אשר נגעה תורת ה׳ בלבבם",
          "«Then many ‹that sought after justice and judgment›», [all whose hearts the Torah of %H% had "
          "touched,]"),
         ("הלכו אחריהם וינוסו המדברה.", "[followed them, and] «went down into the wilderness,»")],
    31: [("וישבו שם", "«to dwell there:»"),
         ("הם ונשיהם וטפם ומקניהם,", "«Both they, and their children, and their wives; and their cattle;»"),
         ("כי גבר הקצף מאוד מאוד.", "«because afflictions increased sore upon them.»")],
    32: [("וישמעו אנשי המלך", "«Now when it was told the king’s servants, ‹and the host›»"),
         ("בעיר דוד אשר בירושלים", "«that was at Jerusalem, in the city of David,»"),
         ("כי רבים הכבידו את לבם לבלתי עשות את מצות המלך.",
          "«that certain men, who had broken the king’s commandment,» [had hardened their hearts against "
          "it,]")],
    33: [("וכי גם עזבו את הערים", "[and that they had left the towns,]"),
         ("להסתתר במדבר", "«were gone down into the secret places in the wilderness,»"),
         ("ונקבצו אליהם עם רב.", "[and many people gathered to them.] ‹They pursued after them a "
                                 "great number,›")],
    34: [("ויקומו פתאום", "[They rose up suddenly,] ‹and having overtaken them, they camped against them,›"),
         ("להתגולל עליהם ביום השבת.", "«and made war against them on the sabbath day.»"),
         ("ויאמר להם:", "«And they said unto them,»")],
    35: [("עד אנה מיאנתם לשמוע בקול המלך,",
          "[How long have you refused to obey the king?]{fn:manna} ‹Let that which ye have done hitherto "
          "suffice;›"),
         ("קומו נא וצאו מזה", "«come forth,»"),
         ("ועשו את מצוותיו", "«and do according to the commandment of the king,»"),
         ("וישבתם בטח.", "«and ye shall live» [in safety].")],
    36: [("ויענו ויאמרו,", "«But they said,»"),
         ("לא נצא,", "«We will not come forth,»"),
         ("כי את דבר המלך לא נעשה,", "«neither will we do the king’s commandment,»"),
         ("ואת השבת לא נחלל.", "[nor will we consent] «to profane the sabbath day».")],
    37: [("וייגשו אל המערה", "[They drew near to the cave,]"),
         ("ויערכו כלי מלחמה לקראתה.", "«So then they gave them the battle ‹with all speed.›»")],
    38: [("והאנשים אשר בקרבה לא הרימו את ידיהם",
          "‹Howbeit they answered them not,› [the men inside did not lift a hand,]"),
         ("לירות אבן", "«neither cast they a stone at them,»"),
         ("או לסכור את פיה.", "«nor stopped the places where they lay hid;»")],
    39: [("ויאמרו אליהם:", "«But said,»"),
         ("נמותה הפעם בניקיון כפנו,", "«Let us die all in our innocency:»"),
         ("והשמים והארץ עדים בנו", "«heaven and earth will testify for us,»"),
         ("כי בזדון תהרגונו.", "«that ye put us to death wrongfully.»")],
    40: [("ויפלו עליהם ביום השבת,", "«So they rose up against them in battle on the sabbath,»"),
         ("ויהרגו כל אשר במערה.", "«and they slew them,» [all who were in the cave;]"),
         ("וימותו הם ונשיהם וטפם ומקניהם.", "[they died,] «with their wives and children and their cattle,»")],
    41: [("ויהיו המתים כאלף נפש.", "«to the number of a thousand people.»{fn:caves}")],
    42: [("ומתתיהו ורעיו שמעו את הדבר", "«Now when Mattathias and his friends understood hereof,»"),
         ("וייצר להם מאוד.", "«they mourned for them right sore.»")],
    43: [("ויאמרו איש אל אחיו:", "«And one of them said to another,»"),
         ("אם עשה נעשה כאשר עשו אחינו,", "«If we all do as our brethren have done,»"),
         ("לבלתי התייצב לפני הגויים בעד נפשנו ותורתנו,",
          "«and fight not for our lives and laws against the heathen,»"),
         ("עוד מעט והשמידונו.", "«they will now quickly root us out of the earth.»")],
    44: [("ויוועצו כולם ביום ההוא לאמור", "«At that time therefore they decreed, saying,»"),
         ("אם הילחם ילחמו אויבינו בנו ביום השבת,",
          "«Whosoever shall come to make battle with us on the sabbath day,»"),
         ("ויצאנו לקראתם ועמדנו על נפשנו,",
          "«we will fight against him;» [we will go out to meet them and stand up for our lives,]"),
         ("ולא נמות כמות אחינו במערות.",
          "«neither will we die all, as our brethren that were murdered in the secret places.»{fn:pikuach}")],
    45: [("ויתקבצו אליהם רבים מחסידי בני ישראל",
          "«Then came there unto him a company of Assideans ‹who were mighty men› of Israel,»{fn:hasidim}"),
         ("אשר יראת ה׳ בלבבם,",
          "[in whose hearts was the fear of %H%,] ‹even all such as were voluntarily devoted unto the law.›"),
         ("וכל הממלטים את נפשם מפני עוכריהם", "«Also all they that fled for persecution joined themselves unto them,»"),
         ("ויתחזקו בם.", "«and were a stay unto them.»")],
    46: [("ויהי כי חזקו וגם גברו חיל,", "«So they joined their forces,»"),
         ("ויכו באפם ובחמתם כל הפושעים בישראל,",
          "«and smote sinful men in their anger, and wicked men in their wrath:»"),
         ("והנמלטים נסו אל הגויים.", "«but the rest fled to the heathen for succour.»")],
    47: [("ומתתיהו ורעיו עברו בכל גבולי ישראל,",
          "«Then Mattathias and his friends went round about,» «within the coast of Israel»"),
         ("ויתצו את הבמות,", "«and pulled down the altars:»"),
         ("וימולו את הילדים אשר לא נמול בשר ערלתם.",
          "«And what children soever they found» «uncircumcised, those they circumcised "
          "‹valiantly.›»{fn:milah}")],
    48: [("ותצלח המלאכה בידם,", "«and the work prospered in their hand.»"),
         ("וירדפו ביד רמה אחרי רודפיהם.",
          "«They pursued also after ‹the proud men,›» [with a high hand, after their pursuers.]")],
    49: [("ויצילו את תורת ה׳ מיד הגויים ומלכיהם,",
          "«So they recovered the law out of the hand of the Gentiles, and out of the hand of kings,»"),
         ("ולא נתנום עוד הרים את קרנם.", "«neither suffered they the sinner to triumph.»")],
    50: [("ויהי כי זקן מתתיהו", "[When Mattisyahu grew old]"),
         ("וקרבו ימיו למות", "«Now when the time drew near that ‹Mattathias› should die,»"),
         ("ויקרא אל בניו ויאמר אליהם.", "[he called] «he said unto his sons,»")],
    51: [("הנה עת רעה וזוועה", "«Now ‹hath pride and rebuke gotten strength,› and the time of destruction,»"),
         ("עת צרה ותוכחה לישראל.", "[a time of trouble and rebuke for Israel,] ‹and the wrath of "
                                   "indignation:›")],
    52: [("לכן קומו בני", "«Now therefore, my sons,» [arise,]"),
         ("וקנאו לתורת אלוהינו,", "«be ye zealous for the law,»"),
         ("שימו נפשכם בכפיכם", "«and give your lives»"),
         ("על ברית אלוהינו.", "«for the covenant» [of our God,] ‹of your fathers.›")],
    53: [("זכרו את המעשים אשר עשו אבותינו בימי קדם,",
          "«Call to remembrance what acts our fathers did in their time;»{fn:fathers}"),
         ("והיו לכם לשם ולתפארת לדורות עולם.", "«so shall ye receive great honour and an everlasting name.»")],
    54: [("אברהם אבינו נוסה במסה,", "«Was not Abraham found faithful in temptation,»"),
         ("והאמין בה׳ ותחשב לו לצדקה.",
          "[he believed in %H%,] «and it was imputed unto him for righteousness?»{fn:avraham}")],
    55: [("יוסף שמר את משמרת ה׳ בעת צרתו,", "«Joseph in the time of his distress kept the commandment»"),
         ("ויהי לאדון במצרים.", "«and was made lord of Egypt.»")],
    56: [("פינחס אבינו קנא לאלוהיו,", "«Phinees our father in being zealous and fervent»"),
         ("ותהי לו ברית כהונת עולם.", "«obtained the covenant of an everlasting priesthood.»{fn:kehunah}")],
    57: [("יהושע מלא אחרי ה׳,", "«Joshua for fulfilling the word»{fn:spies}"),
         ("ויהי לראש ולנגיד על ישראל.", "«was made a judge in Israel.»")],
    58: [("כלב ענה עדות אמת בקהל עם,", "«Caleb for bearing witness before the congregation»"),
         ("ותהי לו נחלת סגולה.", "«received the heritage of the land.»")],
    59: [("דוד הלך בדרך תמים,", "«David» [for walking in the way of integrity,] or ‹for being "
                                "merciful›{fn:david}"),
         ("ותהי לו המלוכה לירושת עולם.", "«possessed the throne of an everlasting kingdom»")],
    60: [("אליהו קנא לאלוהיו,", "«Elias for being zealous and fervent» [for his God,] ‹for the "
                                "law›{fn:eliyahu}"),
         ("ויעל השמיימה.", "«was taken up into heaven.»")],
    61: [("חנניה מישאל ועזריה בטחו בה׳,", "«Ananias, Azarias, and Misael, by believing»{fn:furnace}"),
         ("וינצלו מתוך כבשן האש.", "«were saved out of the flame.»")],
    62: [("וגם דניאל בתומת לבבו", "«Daniel for his innocency»"),
         ("ניצל מגוב האריות.", "«was delivered from the mouth of lions.»")],
    63: [("לכן אם תבינו שנות דור ודור,", "«And thus consider ye throughout all ages,»"),
         ("וידעתם כי כל הבוטח בה׳ יסובבנהו חסד.",
          "«that none that put their trust in him shall be overcome.»{fn:bote}")],
    64: [("ועתה אל תגורו מפני כעס הרשע,", "«Fear not then the words of a sinful man:»"),
         ("כי כל כבודו כעש וכדומן על פני השדה.", "«for his glory shall be dung and worms.»")],
    65: [("היום יעלה וישגה ומחר איננו,",
          "«To day he shall be lifted up and to morrow he shall not be found,»"),
         ("וכי ישוב אל עפרו אבדו עשתנותיו.",
          "«because he is returned into his dust, and his thought is come to nothing.»{fn:eshtonos}")],
    66: [("לכן התאוששו בני", "«Wherefore, ye my sons, be valiant and shew yourselves men»"),
         ("וחזקו לבבכם בתורת ה׳,", "[strengthen your hearts] «in the behalf of the law;»"),
         ("וירם אלוהים קרנכם.", "[and God will raise up your horn:] ‹for by it shall ye obtain glory.›")],
    67: [("שמעו לקול שמעון אחיכם,",
          "«‹And behold, I know that› your brother Simon ‹is a man of counsel,› give ear unto him "
          "alway:»{fn:shimon}"),
         ("כי איש חכם ונבון הוא", "[for he is a wise and understanding man;]"),
         ("ויהי לכם לאב.", "«he shall be a father unto you.»")],
    68: [("יהודה המכבי", "«As for Judas Maccabeus,»"),
         ("איש גיבור ובן חיל מנעוריו,", "«he hath been mighty and strong, even from his youth up:»"),
         ("הוא יהיה לכם לראש במלחמה.", "«let him be your captain, and fight the battle of the people.»{fn:levi}")],
    69: [("ועתה אספו לכם כל הדבקים בתורת ה׳,", "«Take also unto you all those that observe the law,»"),
         ("לנקום את נקמת עמנו בצריכם.", "«and avenge ye the wrong of your people» [on your enemies.]")],
    70: [("השיבו להם כפועלם", "«Recompense fully the heathen,» [according to their deeds,]"),
         ("ושימרו את מצות ה׳ בכל לבבכם.",
          "«and take heed to the commandments of the law» [with all your heart.]")],
    71: [("ויברך אותם", "«So he blessed them,»"),
         ("וייאסף אל אבותיו.", "«and was gathered to his fathers»")],
    72: [("וימת בשנת מאה וארבעים ושש,", "«And he died in the hundred forty and sixth year,»{fn:y146}"),
         ("ויקברו בניו אותו אל קבר אבותיו בעיר מודעית.",
          "«and his sons buried him in the sepulchres of his fathers at Modin,»{fn:tomb}")],
    73: [("ויבכו אתו כל בית ישראל,", "[All the house of Israel wept for him,]"),
         ("ויעשו לו אבל כבד מאוד.", "«and ‹all Israel› made great lamentation for him.»")],
}

SONS = r"""\fnfig{THE FIVE SONS OF MATTISYAHU}{%
\setlength\tabcolsep{2pt}\renewcommand\arraystretch{1.15}%
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.48in}>{\raggedright\arraybackslash}p{0.54in}>{\raggedright\arraybackslash}p{1.14in}@{}}
\textbf{Son}&\textbf{Called}&\textbf{End}\\\hline
Yochanan&Caddis&Killed by the sons of Jambri (9:35--42)\\\hline
Shimon&Thassi&Murdered by his son-in-law (16:16--17)\\\hline
Yehudah&Maccabeus&Fell in battle (9:18)\\\hline
Elazar&Avaran&Crushed by an elephant (6:45--48)\\\hline
Yonasan&Apphus&Put to death by Tryphon (13:24)
\end{tabular}}{In order of birth, as in vv.~2--4.}"""

FN = {
    "hasmonean": "Mattisyahu is the father of the Hasmonean house. Josephus gives his line as “Mattathias … the "
                 "son of John, the son of Simeon, the son of Asamoneus” (<i>Antiquities</i> 12.6.1), and from "
                 "this forebear the family took the name <i>Chashmonai.</i> The Talmud lists, among the leaders "
                 "God raised up for Israel in each exile, in the days of the Greeks "
                 f"{he('שמעון הצדיק וחשמונאי ובניו')}, “Shimon HaTzaddik, and Chashmonai and his sons,” and "
                 "Mattisyahu the Kohen Gadol (<i>Megillah</i> 11a). <i>Al HaNissim</i> recalls the miracles "
                 f"{he('בימי מתתיהו בן יוחנן כהן גדול חשמונאי ובניו')}, “in the days of Mattisyahu son of "
                 "Yochanan, the Kohen Gadol, the Hasmonean, and his sons.” In this book he is simply “a priest.”",
    "joarib": "Yehoyariv was the first of the twenty-four <i>mishmaros,</i> the watches of Kohanim that served in "
              f"the Beis HaMikdash in turn: {he('ויצא הגורל הראשון ליהויריב')}, “The first lot fell to "
              "Yehoyariv” (<i>I Divrei HaYamim</i> 24:7).",
    "modin": "The family were of Jerusalem (Josephus calls Mattisyahu “a citizen of Jerusalem,” "
             "<i>Antiquities</i> 12.6.1) but lived in Modiin, in the foothills northwest of the city. The Mishnah uses "
             "Modiin as a measure of distance from Jerusalem. Rabbi Akiva defines the “distant journey” that "
             "puts off one’s <i>pesach</i> offering to Pesach Sheni (<i>Bamidbar</i> 9:10) as "
             f"{he('מן המודיעים ולחוץ')}, “from Modiin outward” (<i>Pesachim</i> 9:2); and potters are "
             "believed about the purity of their earthenware "
             f"{he('מן המודיעית ולפנים')}, “from Modiin inward,” but not beyond it (<i>Chagigah</i> 3:5).",
    "sons": "Each son is known by a second name, which Fränkel gives in Hebrew letters. What the names mean is not "
            "known, except perhaps for “Maccabee” (note {ref:maccabee}). None of the five died in his bed.",
    "maccabee": "From Yehudah’s name the whole family, and the books that tell their story, came to be called the "
                f"Maccabees. The name is commonly explained from {he('מקבת')}, “hammer” (as in "
                "<i>Shoftim</i> 4:21).",
    "lament": "Mattisyahu’s lament (vv. 6–12) is a dirge in the manner of <i>Eichah,</i> and Fränkel builds it "
              f"from Scripture: {he('שרתי במדינות')} and {he('כל הדרה')} (v. 10) are from <i>Eichah</i> 1:1 "
              f"and 1:6; {he('ומבחר בחורים לטבח')} (v. 8) adapts <i>Yirmiyahu</i> 48:15, said of Moab; "
              f"{he('עם לועז')} (v. 11) recalls Egypt, the “people of foreign speech” of <i>Tehillim</i> 114:1; "
              f"and {he('איככה לא אקוץ בחיי')} (v. 12) echoes Rivkah’s {he('קצתי בחיי')} "
              "(<i>Bereishis</i> 27:46).",
    "officers": "These are the officers whom the king set over every town to enforce his decrees (1:50).",
    "friends": "“Friends” of the king was a rank at the Seleucid court; Yonasan is later enrolled among the king’s "
               "“chief friends” (10:71). Fränkel has only “you will find favor in the eyes of the king.”",
    "apelles": "Josephus names him Apelles, “the king’s general,” and adds that Mattisyahu’s sons, who had swords, "
               "fell upon them with him, and that a few of Apelles’ soldiers were slain too (<i>Antiquities</i> "
               "12.6.2). <i>Megillas Antiochus,</i> a late and legendary work, tells a like story of Yochanan son "
               "of Mattisyahu: the king’s commander Nicanor promised him, if he would slaughter a swine on the "
               f"altar, {he('וכאחד מאוהבי המלך תהיה')}, “and you shall be as one of the king’s friends” (19), "
               "and Yochanan slew him.",
    "pinchas": "When Zimri ben Salu, a prince of the tribe of Shimon, took a Midianite woman before the eyes of all "
               "Israel, Pinchas son of Elazar the Kohen thrust them both through, and the plague against Israel was "
               "stayed (<i>Bamidbar</i> 25:6–15). The Mishnah learns from it that one who cohabits with a gentile "
               f"woman, {he('קנאין פוגעין בו')}, “zealots may strike him” (<i>Sanhedrin</i> 9:6); but one who "
               f"comes to ask whether he may do so is not told to: {he('הבא לימלך אין מורין לו')} (<i>Sanhedrin</i> "
               "82a). Mattisyahu holds up Pinchas to his sons as “our father” (v. 56).",
    "milashem": "Mattisyahu’s call recalls Moshe’s, after the Golden Calf: “Whoever is for %H%, to me!” "
                f"{he('ויאספו אליו כל בני לוי')}, “and all the sons of Levi gathered to him” (<i>Shemos</i> 32:26). "
                "The Hasmoneans, Kohanim, were of the tribe of Levi.",
    "flight": "<i>II Maccabees,</i> which does not mention Mattisyahu at all, tells that Yehudah, with about nine "
              "others, withdrew to the wilderness and lived in the mountains like the wild beasts, eating what grew "
              "there, so as not to share in the defilement (5:27).",
    "manna": "Fränkel puts in the officers’ mouths %H%’s words to Israel when some went out to gather manna on "
             f"Shabbos: {he('עד אנה מאנתם לשמר מצותי ותורתי')}, “How long will you refuse to keep My commandments "
             "and My teachings?” (<i>Shemos</i> 16:28).",
    "caves": "In <i>II Maccabees</i>, others who kept the seventh day in secret in caves nearby were betrayed to "
             "Philip, the king’s governor, and burned together, for their reverence for the holy day kept them "
             "from defending themselves (6:11). Josephus says that the thousand here were burned in the caves "
             "with their wives and children (<i>Antiquities</i> 12.6.2).",
    "pikuach": "Josephus says that Mattisyahu taught them to fight on Shabbos, a rule that “continues among us to "
               "this day” (<i>Antiquities</i> 12.6.2). "
               "The Talmud rules that if gentiles besiege a Jewish town to take lives, or a border town for any "
               f"cause, {he('יוצאין עליהן בכלי זיינן ומחללין עליהן את השבת')}, “one goes out against them "
               "with weapons and desecrates Shabbos” (<i>Eruvin</i> 45a). Of the commandments, “live by them” "
               f"(<i>Vayikra</i> 18:5) means {he('וחי בהם ולא שימות בהם')}, “live by them, and not die by "
               "them” (<i>Yoma</i> 85b).",
    "hasidim": f"Brenton’s “Assideans” is the Greek form of {he('חסידים')}, “the pious,” Fränkel’s word. They "
               "were the first to seek peace with Alcimus, trusting him as a Kohen (7:12–13); in <i>II "
               "Maccabees</i> Alcimus calls Yehudah their leader (14:6).",
    "milah": "Josephus adds that Mattisyahu drove away those appointed to prevent the circumcisions "
             "(<i>Antiquities</i> 12.6.2).",
    "fathers": "Each of the fathers named in vv. 54–62 was rewarded for faithfulness in a time of trial. The last, "
               "Chananiah, Mishael and Azariah in the furnace and Daniel in the lions’ den, were saved from death "
               "after refusing a king’s command against God’s: the choice now before Mattisyahu’s sons.",
    "avraham": "The trial is the <i>Akeidah:</i> "
               f"{he('והאלהים נסה את אברהם')}, “God tested Avraham” (<i>Bereishis</i> 22:1). The reward is "
               "what Scripture says of Avraham’s faith in the promise of offspring: "
               f"{he('ויחשבה לו צדקה')}, “and He reckoned it to him as righteousness” (<i>Bereishis</i> 15:6).",
    "kehunah": f"{he('ברית כהנת עולם')} (<i>Bamidbar</i> 25:13), the reward of Pinchas’s zeal (note "
               "{ref:pinchas}).",
    "spies": f"Scripture says of Kalev and Yehoshua together, {he('כי מלאו אחרי')} %H%, “for they followed %H% "
             "wholeheartedly” (<i>Bamidbar</i> 32:12). Of the twelve spies, they alone spoke well of the Land "
             "(<i>Bamidbar</i> 14:6–9). Yehoshua succeeded Moshe; Kalev was given Chevron as his inheritance "
             "(<i>Yehoshua</i> 14:13–14).",
    "david": f"Fränkel: {he('דוד הלך בדרך תמים')}, “David walked in the way of integrity” (cf. <i>Tehillim</i> "
             "101:6); Brenton, following the Greek, praises his mercy. The reward is the promise "
             f"{he('כסאך יהיה נכון עד עולם')}, “your throne shall be established forever” (<i>II Shmuel</i> "
             "7:16).",
    "eliyahu": f"{he('קנא קנאתי')} %H%, “I have been very zealous for %H%,” Eliyahu said at Chorev (<i>I "
               "Melachim</i> 19:10). He went up to heaven in a whirlwind (<i>II Melachim</i> 2:11).",
    "furnace": "<i>Daniel</i> 3:19–27; the lions’ den, <i>Daniel</i> 6:17–24. Brenton follows the Greek order of "
               "the three names; Fränkel restores that of <i>Daniel</i> 1:6.",
    "bote": "Fränkel adapts <i>Tehillim</i> 32:10: “one who trusts in %H%, "
            f"{he('חסד יסובבנו')}, kindness surrounds him.”",
    "eshtonos": f"{he('ביום ההוא אבדו עשתנתיו')}, “on that day his plans perish,” is said of man in "
                "<i>Tehillim</i> 146:4. The image of the previous verse, "
                f"{he('כדמן על פני השדה')}, “as dung upon the field,” is <i>Yirmiyahu</i>’s (9:21).",
    "shimon": "Shimon, the second son, outlived all his brothers. In his time the people and the Kohanim made him "
              "their leader and Kohen Gadol “for ever, until there should arise a faithful prophet” (14:45).",
    "levi": f"Moshe blessed Levi, {he('מחץ מתנים קמיו')}, “smite the loins of those who rise against him” (<i>Devarim</i> 33:11). Rashi "
            f"explains: {he('ראה שעתידין חשמונאי ובניו להלחם עם היונים והתפלל עליהם')}, “he saw that "
            "Chashmonai and his sons would fight the Greeks, and prayed for them,” for they were few against "
            "many myriads.",
    "y146": "166 BCE, about a year after the revolt began. Josephus says that Mattisyahu fell ill “when he had "
            "ruled one year” (<i>Antiquities</i> 12.6.3). <i>Megillas Antiochus</i> tells it otherwise: there "
            "Mattisyahu outlives Yehudah and goes out to battle at the head of his remaining sons (57–61).",
    "tomb": "Yehudah was buried in the same tomb (9:19). Shimon later raised a monument of hewn stone over the "
            "graves of his father and brothers, “and it standeth yet unto this day” (13:27–29).",
}

FIGS = {"sons": SONS}
