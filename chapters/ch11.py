"""Chapter 11: Ptolemy turns on Alexander; Demetrius II and the letter to Lasthenes; the Jews at Antioch;
Antiochus VI and Tryphon; Gaza, Beis Tzur and the plain of Chatzor."""
from chapters import he

SECTIONS = [(1, 9), (10, 22), (23, 40), (41, 45), (46, 61), (62, 72), (73, 82)]

INTROS = [
    "[Ptolemy of Egypt comes into Syria as Alexander’s ally, and leaves garrisons in its cities. At Azotus he "
    "is shown the ruins Yonasan made, and says nothing; Yonasan escorts him with honor. Then Ptolemy turns on "
    "Alexander, gives his daughter to Demetrius son of Demetrius, and puts on the crowns of Asia and Egypt. "
    "Alexander is beaten and killed in Arabia, and Ptolemy dies three days later. Yonasan besieges the Akra; "
    "summoned to Ptolemais, he wins the new king over, and Judea and three districts are freed from tax. "
    "Yonasan’s men save Demetrius from the mob of Antioch, and Demetrius breaks his word. Tryphon crowns "
    "Alexander’s young son Antiochus, who confirms Yonasan and makes Shimon governor of the coast. Gaza "
    "submits; Shimon takes Beis Tzur; and in the plain of Chatzor, deserted by all but two captains, Yonasan "
    "turns the battle.]",
    "[Ptolemy turns against Alexander. The deaths of Alexander and of Ptolemy.]",
    "[Yonasan besieges the Akra, and wins Demetrius over at Ptolemais. The king’s letter.]",
    "[Demetrius dismisses his army. Tryphon goes to the Arab who is raising Alexander’s son.]",
    "[Yonasan’s men save Demetrius at Antioch, and Demetrius breaks his word.]",
    "[The young Antiochus is crowned, and honors Yonasan. Ascalon and Gaza.]",
    "[Shimon takes Beis Tzur. The battle in the plain of Chatzor.]",
]

A = {
    1: [("ותלמי מלך מצרים", "«And the king of Egypt» [Ptolemy]{fn:ptolemy}"),
        ("הקהיל עם רב כחול אשר על שפת הים",
         "«gathered together a great host, like the sand that lieth upon the sea shore,»{fn:chol}"),
        ("ויאסוף אניות רבות", "«and many ships,»"),
        ("כי מלאו לבו לרשת את ממלכת אלכסנדרוס בערמה",
         "[for his heart moved him] «and went about through deceit to get Alexander’s kingdom,»"),
        ("ולהוסיפה על ממלכתו.", "«and join it to his own.»")],
    2: [("וייסע כאוהב ארצה ארם,", "«Whereupon he took his journey into Syria in peaceable manner,» [lit., as a friend,]"),
        ("ויפתחו כל העם את שערי עירם", "«so as they of the cities opened unto him,» [their gates,]"),
        ("ויצאו בשמחה לקראת חותן המלך ויכבדוהו,",
         "«and met him:» [with joy, and honored the king’s father-in-law;]{fn:choten}"),
        ("כי כן ציוה אותם המלך.", "«for king ‹Alexander› had commanded them so to do, ‹because he was his "
                                  "brother in law.›»")],
    3: [("אולם בכל עיר ועיר אשר דרכה בה כף רגלו",
         "«Now as ‹Ptolemee› entered into the cities,» [lit., in every city on which the sole of his foot "
         "trod,]{fn:kaf}"),
        ("השאיר מצב בקרבה.", "«he set in every one of them a garrison of soldiers to keep it.»")],
    4: [("ויהי כי הקריב לבוא אשדודה,", "«And when he came near to Azotus,»"),
        ("ויראוהו את בית דגון כי שורף,", "«they shewed him the temple of Dagon that was burnt,»{fn:dagon}"),
        ("ואת העיר ומגרשיה מעי מפלה.",
         "«and Azotus and the suburbs thereof that were destroyed,» [lit., a heap of ruins,]{fn:mei}")],
    5: [("ואת פגרי החללים אשר נפלו",
         "«and the bodies that were cast abroad ‹and them that he had burnt› in the battle;»"),
        ("חומרים חומרים על אם הדרך",
         "«for they had made heaps of them by the way where he should pass.»{fn:chomer}"),
        ("מבלי נתון להם קבר.", "[left unburied.]")],
    6: [("ויאמרו אליו", "«Also they told the king»"),
        ("הבט נא וראה את המהפכה אשר עשה יונתן בארץ.",
         "[Look now, and see the overthrow] «whatsoever Jonathan had done,» [in the land.]")],
    7: [("ויאמרו כן למען הבאישו בעיני המלך.",
         "[They said so] «to the intent he might blame him:» [lit., to make him odious in the king’s eyes.]"),
        ("ויחרש המלך ולא ענה אותם דבר.", "«but the king held his peace.» [and answered them not a word.]{fn:silent}")],
    8: [("ויונתן יצא לקראת המלך עד יפו,", "«Then Jonathan met the king ‹with great pomp› at Joppa,»{fn:yafo}"),
        ("וישאלו איש את אחיו לשלום", "«where they saluted one another,»"),
        ("וילינו שם בלילה ההוא.", "«and lodged.» [there that night.]")],
    9: [("ויהי בבוקר וילך יונתן עם המלך עד נחל הליטרון",
         "[In the morning] «Jonathan, when he had gone with the king to the river called Eleutherus,»{fn:eleutherus}"),
        ("ואחרי כן שב ירושלימה.", "«Afterward» [he] «returned again to Jerusalem.»")],
    10: [("ותלמי לכד את כל הערים עד סליקיא אשר על יד הים,",
          "«‹King› Ptolemee therefore, having gotten the dominion of the cities by the sea unto Seleucia upon "
          "the sea coast,»"),
         ("כי נהפך לבבו על אלכסנדרוס.",
          "«imagined wicked counsels against Alexander.» [lit., for his heart was turned against Alexander.]{fn:nehpach}")],
    11: [("וישלח מלאכים אל דימיטריוס לאמור.",
          "«Whereupon he sent ambassadors unto ‹king› Demetrius, saying,»{fn:demetrius}")],
    12: [("בוא נא לקראתי ונכרות ברית יחדו,", "«Come,» [to meet me,] «let us make a league betwixt us,»"),
         ("ואת בתי אשר נתתי לאלכסנדרוס אתן לך לאשה,",
          "«and I will give thee my daughter whom Alexander hath,» [to wife,]{fn:bat}"),
         ("ועזרתיך לרשת את נחלת אביך.",
          "«and thou shalt reign in thy father’s kingdom:» [lit., I will help you inherit your father’s "
          "inheritance.]")],
    13: [("כי נחמתי את אשר עשיתי", "«For I repent» [of what I did,]"),
         ("לתת את בתי לאיש אשר יבקש את נפשי.",
          "«that I gave my daughter unto him, for he sought to slay me.»{fn:ammonius}")],
    14: [("וישם לו עלילות דברים", "«Thus did he slander him,»{fn:alilos}"),
         ("רק למען היאחז בארצו.",
          "«because he was desirous of his kingdom.» [lit., only to take hold of his land.]")],
    15: [("ותגלה שנאתו את אלכסנדרוס לעיני כל העם, כי סר ממנו",
          "«and forsook Alexander, so that their hatred was openly known» [to all the people.]"),
         ("וייקח את בתו ויתנה לדימיטריוס.", "«Wherefore he took his daughter from him, and gave her to Demetrius,»")],
    16: [("ויהי כבוא תלמי לאנטוכיא", "«Then Ptolemee entered into Antioch,»"),
         ("וישם שני כותרים בראשו,", "«where he set two crowns upon his head,»"),
         ("את כתר אסיא ואת כתר מצרים.", "«the crown of Asia, and of Egypt.»{fn:crowns}")],
    17: [("והמלך אלכסנדרוס היה בעת ההיא בארץ קיליקיא,", "«In the mean season was king Alexander in Cilicia,»"),
         ("יען כי מרדו בו יושבי הארץ ההיא.",
          "«because those that dwelt in those parts had revolted from him.»{fn:cilicia}")],
    18: [("ויהי כשמעו את אשר עשה לו חותנו,",
          "«But when ‹Alexander› heard of this,» [what his father-in-law had done to him,]"),
         ("ויפן להלחם בו,", "«he came to war against him:»"),
         ("ויצא תלמי ביד חזקה לקראתו",
          "«whereupon ‹king› Ptolemee brought forth his host, and met him with a mighty power,»"),
         ("ויך אותו ויניסהו.", "[and smote him,] «and put him to flight.»")],
    19: [("ויברח אלכסנדרוס ארצה ערב להימלט על נפשו,",
          "«So Alexander fled into Arabia there to be defended;» [lit., to escape for his life;]"),
         ("ותלמי היה הלוך וגדל.", "«but ‹king› Ptolemee was exalted:» [lit., kept growing greater.]")],
    20: [("ויכרות זבריאל הערבי את ראש אלכסנדרוס",
          "«For Zabdiel the Arabian took off Alexander’s head,»{fn:zabdiel}"),
         ("וישלח אותו אל תלמי.", "«and sent it unto Ptolemee.»")],
    21: [("ויהי מקץ שלושת ימים וימת תלמי,", "«‹King› Ptolemee also died the third day after,»{fn:third}"),
         ("ויכו כל האנשים אשר הניח בכל ערי המבצר",
          "«and they that were in the strong holds» [whom he had left in the fortified cities]"),
         ("מאנשי המלחמה אשר היו בם מקדם.",
          "«were slain one of another.» [lit., by the soldiers who had been in them before.]{fn:garrisons}")],
    22: [("ותיסוב המלוכה לדימיטריוס", "«By this means Demetrius reigned»"),
         ("בשנת שבע וששים ומאה.", "«in the hundred threescore and seventh year.»{fn:year}")],
    23: [("ויהי בעת ההיא ויקהל יונתן את אנשיו בארץ יהודה",
          "«At the same time Jonathan gathered together them that were in Judea»"),
         ("לכבוש את המצודה אשר בירושלים", "«to take the tower that was in Jerusalem:»{fn:akra}"),
         ("וישפוך סוללה עליה", "[and heaped up a siege mound against it,]{fn:solelah}"),
         ("ויכן כלי מפץ לקראתה.", "«and he made many engines of war against it.»")],
    24: [("ויקומו אנשי בלייעל ושונאי בני ישראל", "«Then came ungodly persons, who hated their own people,»"),
         ("וילכו אל המלך לענות סרה ביונתן,", "«went unto the king,» [to bear false witness against Jonathan,]{fn:sarah}"),
         ("ויאמרו הנה יונתן הביא את המצודה במצור.", "«and told him that Jonathan besieged the tower,»")],
    25: [("וישמע המלך ויתאנף בו", "«Whereof when he heard, he was angry,»"),
         ("ויאסור את רכבו וילך אל עכו",
          "«and immediately removing, he came to Ptolemais,» [lit., he harnessed his chariot]{fn:rechev}"),
         ("ויכתוב לו לאמור.", "«and wrote ‹unto Jonathan,›»")],
    26: [("הישמר לך פן תלחם על המצודה,",
          "«that he should not lay siege to the tower,» [lit., Take heed lest you fight against the citadel;]"),
         ("אך קום מהר ואל תעמוד מבוא אלי לעכו ונדברנו יחד.",
          "«but come and speak with him at Ptolemais in great haste.»")],
    27: [("ויהי כשמוע יונתן את הדברים האלה", "«Nevertheless Jonathan, when he heard this,»"),
         ("ויצווה את אנשיו לבלתי סור מן הצור", "«commanded to besiege it still:»"),
         ("ויבחר לו מזקני ישראל ומכוהני העם", "«and he chose certain of the elders of Israel and the priests,»"),
         ("וישם נפשו בכפו וילך.", "«and put himself in peril;» [and went.]{fn:kapo}")],
    28: [("וייקח בידו כסף וזהב ושמלות ומתנות יקרות,",
          "«And took silver and gold, and raiment, and divers presents besides,»{fn:gifts}"),
         ("ויבא אל המלך לעכו", "«and went to Ptolemais unto the king,»"),
         ("וימצא חן בעיניו.", "«where he found favour in his sight.»")],
    29: [("ואף אמנם הבאישוהו הפושעים בעם,",
          "«And though certain ungodly men of the people had made complaints against him,»"),
         ("כבדהו המלך כאשר עשו המלכים לפניו,", "«Yet the king entreated him as his predecessors had done before,»"),
         ("וינשאהו לעיני שריו ועבדיו.",
          "«and promoted him in the sight of all his friends,» [lit., his princes and servants.]")],
    30: [("וישב ויקם אותו על משמרת הכהונה", "«And confirmed him in the high priesthood,»"),
         ("ויושיבהו על כנו הראשון,",
          "«and in all the honours that he had before,» [lit., restored him to his former place,]"),
         ("וישם את כיסאו מעל כל השרים אשר אתו.", "«and gave him preeminence among his chief friends.»{fn:haman}")],
    31: [("ויבקש יונתן מידו להסיר המס מערי ארץ יהודה",
          "«Then Jonathan desired the king, that he would make Judea free from tribute,»"),
         ("ומשלושת הנפות אשר בשומרון ובגליל,",
          "«as also the three governments, with the country of Samaria;» [and Galilee;]{fn:nafos}"),
         ("ויאמר לשקול במחירו שלוש מאות ככר כסף אל גנזי המלך.",
          "«and he promised him three hundred talents.» [of silver, to be weighed into the king’s "
          "treasuries.]{fn:ginzei}")],
    32: [("ויאות לו המלך ככל אשר שאל", "«So the king consented,» [to all he asked,]"),
         ("וייתן לו ספר כתוב כדברים האלה.", "«and wrote letters ‹unto Jonathan› of all these things after "
                                            "this manner:»")],
    33: [("המלך דימיטריוס ליונתן אחיו", "«King Demetrius unto his brother Jonathan,»{fn:brother}"),
         ("ולכל עם יהודה שלום.", "«and unto the nation of the Jews, sendeth greeting:»")],
    34: [("הנה אנוכי שולח לכם את משנה הספר", "«We send you here a copy of the letter»"),
         ("אשר שלחתי בגללכם ללסטינס אבי",
          "«which we did write unto our cousin Lasthenes concerning you,» [lit., my father,]{fn:lasthenes}"),
         ("למען תדעון את הכתוב בו.", "«that ye might see it.»")],
    35: [("המלך דימיטריוס נותן את ברכתו שלום ללסטינס אביו.",
          "«King Demetrius unto his father Lasthenes sendeth greeting:»{fn:av}")],
    36: [("הנה יש את נפשי להיטיב עם אוהבי עם עם יהודה",
          "«We are determined to do good to the people of the Jews, who are our friends,»"),
         ("עקב נפלאתה אהבתם לי", "«because of their good will toward us»{fn:niflasa}"),
         ("ולבבם שלם עמי.", "«and keep covenants with us» [lit., their heart is whole with me.]")],
    37: [("לכן גזרתי אומר כל גבולי ארץ יהודה", "«Wherefore we have ratified unto them the borders of Judea,»"),
         ("ושלושת הנפות אפרימה ולוד ורמה",
          "«with the three governments of Apherema and Lydda and Ramathem,»{fn:lod}"),
         ("הנוספות לה מאדמת שומרון וחצריהן",
          "«that are added unto Judea from the country of Samaria, and all things appertaining unto them,»"),
         ("למקריבי קרבן בירושלים תהיינה לאחוזת עולם.",
          "«for all such as do sacrifice in Jerusalem,» [shall be an everlasting possession.]{fn:makrivei}")],
    38: [("והוסר מהם המכס אשר נתנו למלך מדי שנה בשנה",
          "«instead of the payments which the king received of them yearly aforetime»"),
         ("מתבואת הארץ ומפרי העץ,", "«out of the fruits of the earth and of trees.»"),
         ("ואת מכס המלח",
          "«‹And as for other things that belong unto us, of the tithes and› customs ‹pertaining unto us,› as "
          "also the saltpits,»"),
         ("ואת מנת המלך", "«and the crown taxes,» [lit., the king’s portion,]{fn:crown}"),
         ("ואת המעשר לא ישלמו עוד.",
          "[and the tithe,] «which are due unto us, we discharge them of them all ‹for their relief.›»")],
    39: [("את כל אלה שמוט אשמוט,", "[All these I release entirely,]{fn:shamot}"),
         ("והייתה זאת להם לחוק לדורות עולם ולא יעבור.",
          "«And nothing hereof shall be revoked from this time forth for ever.»")],
    40: [("ומשנה הספר הזה יינתן ביד יונתן הכהן",
          "«Now therefore see that thou make a copy of these things, and let it be delivered unto Jonathan,» "
          "[the Kohen,]"),
         ("למען הניחו לזיכרון במקום נאמן על הר הקודש.",
          "[to be laid up as a memorial,] «and set upon the holy mount in a conspicuous place.»{fn:makom}")],
    41: [("וירא דימיטריוס כי שקטה הארץ",
          "«After this, when ‹king› Demetrius saw that the land was quiet before him,»"),
         ("ואין איש עומד לשטנו,", "«and that no resistance was made against him,»"),
         ("וישלח את כל חילו את ילידי הארץ מעליו,", "«he sent away all his forces,» [the natives of the land,]"),
         ("וילכו איש איש למקומו.", "«every one to his own place,»")],
    42: [("ויוותר עמו רק החיל מבני הנכר אשר הביא מאיי הים.",
          "«except certain bands of strangers, whom he had gathered from the isles of the heathen:»{fn:crete}"),
         ("וירע הדבר מאוד בעיני אנשי חיל אבותיו, וישטמו את המלך.",
          "«wherefore all the forces of his fathers hated him.» [lit., the thing was very evil in their eyes.]")],
    43: [("ואיש היה בחצר המלך ושמו טריפון,", "«Moreover there was one Tryphon,» [in the king’s court,]"),
         ("והוא היה אוהב למלך אלכסנדרוס.", "«that had been of Alexander’s part afore, who,»{fn:tryphon}")],
    44: [("וירא את דימיטריוס רע בעיני החיל,", "«seeing that all the host murmured against Demetrius,»"),
         ("ויקום וילך אל אמלכיאל הערבי,", "«went to Simalcue the Arabian»"),
         ("והוא היה אומן לאנטיוכוס בן אלכסנדרוס.",
          "«that brought up Antiochus the young son of Alexander,»{fn:omen}")],
    45: [("ויבקש ממנו לתת את הנער על ידו", "«And lay sore upon him to deliver him this young Antiochus,»"),
         ("לרשת את כסא אביו", "«that he might reign in his father’s stead:»"),
         ("ויספר לו את מעשה דימיטריוס", "«he told him therefore all that Demetrius had done,»"),
         ("ושנאת אנשי הצבא אותו", "«and how his men of war were at enmity with him,»"),
         ("וישב עם הערבי ימים רבים.", "«and there he remained a long season.»{fn:long}")],
    46: [("ויונתן שלח בעת ההיא אל דימיטריוס לאמור.", "«In the mean time Jonathan sent unto ‹king› Demetrius,»")],
    47: [("הואל נא וצו את אנשיך לצאת מן המצודה אשר בירושלים,",
          "«that he would cast those of the tower out of Jerusalem,»"),
         ("ומן המבצרים,", "«and those also in the fortresses:»"),
         ("כי לא חדלו עוד מהרע לבני ישראל.", "«for they fought against Israel.»")],
    48: [("ויען דימיטריוס את יונתן ויאמר.", "«So Demetrius sent unto Jonathan, saying,»")],
    49: [("גם בדבר אשר שאלת בעדך ובעד העם אשא פניך,",
          "«I will not only do this for thee and thy people,»{fn:nasati}"),
         ("וגם הרבה ארבה את חסדי עמכם", "«but I will greatly honour thee and thy nation,»"),
         ("לעת נכונה.", "«if opportunity serve.»")],
    50: [("אמנם כעת היטיב תיטיב אתה עמדי", "«Now therefore thou shalt do well,»"),
         ("בשלחך לי מאנשי מלחמתך לעמוד לימיני", "«if thou send me men to help me;»"),
         ("כי כל צבאותיי סרו מעלי.", "«for all my forces are gone from me.»")],
    51: [("וישלח לו יונתן שלושת אלפים איש בחור,", "«Upon this Jonathan sent him three thousand strong men»"),
         ("ויבואו אל המלך לאנטוכיא", "«unto Antioch: and when they came to the king,»"),
         ("וישמח לקראתם.", "«the king was very glad of their coming.»")],
    52: [("ואנשי העיר נקהלו ברחובות,",
          "«Howbeit they that were of the city gathered themselves together into the midst of the city,»"),
         ("ומספרם כעשרים ומאה אלף איש,", "«to the number of an hundred and twenty thousand men,»"),
         ("ויבקשו להרוג את המלך.", "«and would have slain the king.»")],
    53: [("וימלט המלך אל תוך הארמון.", "«Wherefore the king fled into the court,» [i.e., the palace,]")],
    54: [("ויהי כי כבשו אנשי העיר את מבואי העיר,", "«but they of the city kept the passages of the city,»"),
         ("ויחלו להרעיש את החומות.", "«and began to fight.» [lit., to shake the walls.]")],
    55: [("ויקרא המלך אל היהודים לקום לעזרתו,", "«Then the king called to the Jews for help,»"),
         ("ויתקבצו אליו", "«who came unto him all at once,»"),
         ("וישוטו על פני כל העיר.", "«and dispersing themselves through the city»{fn:roofs}")],
    56: [("ויהרגו ביום ההוא כמאה אלף נפש,",
          "«slew that day in the city to the number of an hundred thousand.»"),
         ("ויציתו אש בעיר", "«Also they set fire on the city,»"),
         ("וישללו שלל רב", "«and gat many spoils ‹that day,›»"),
         ("ויפדו את המלך.", "«and delivered the king.»")],
    57: [("ויראו אנשי העיר כי גברה יד היהודים עליהם,",
          "«So when they of the city saw that the Jews had got the city as they would,»"),
         ("וימס לבבם", "«their courage was abated:»"),
         ("ויתחננו אל המלך ויבקשו רחמים ויאמרו.",
          "«wherefore they made supplication to the king, and cried, saying,»")],
    58: [("תנה לנו ידך להצילנו,", "«Grant us peace,» [lit., give us your hand to save us,]"),
         ("ולא ילחמו היהודים עוד בנו ובעירנו.", "«and let the Jews cease from assaulting us and the city.»")],
    59: [("וישליכו איש איש את חרבו וישלימו,", "«With that they cast away their weapons, and made peace;»"),
         ("וליהודים הייתה יקר וגדולה", "«and the Jews were honoured»{fn:yekar}"),
         ("בעיני המלך ובעיני עם הארץ",
          "«in the sight of the king, and in the sight of all that were in his realm;»"),
         ("וישובו ברכוש גדול ירושלימה.", "«and they returned to Jerusalem, having great spoils.»")],
    60: [("ויהי כשבת דימיטריוס בטח על כסא מלכותו,", "«So ‹king› Demetrius sat on the throne of his kingdom,»"),
         ("ואין מכלים דבר בארץ,", "«and the land was quiet before him.»{fn:laish}"),
         ("ויחל דברו", "«Nevertheless he dissembled in all that ever he spake,»{fn:yachel}"),
         ("כי לא שמר מאומה מכל הדברים אשר דבר ליונתן וישנאהו.",
          "«and estranged himself from Jonathan,» [for he kept nothing of all he had promised Yonasan, and "
          "hated him.]")],
    61: [("ויגמול לו רעה תחת טובה,",
          "«neither rewarded he him according to the benefits which he had received of him,» [lit., he repaid "
          "him evil for good,]{fn:raah}"),
         ("וימעל בו רוב מעל.", "«but troubled him very sore.»")],
    62: [("ויהי אחר הדברים האלה וישב טריפון עם אנטיוכוס הנער,",
          "«After this returned Tryphon, and with him the young child Antiochus,»{fn:antiochus}"),
         ("וישם את הכתר בראשו וימליכהו.", "«who reigned, and was crowned.»")],
    63: [("ויקבצו אליו כל אנשי הצבא אשר שלח דימיטריוס מעליו",
          "«Then there gathered unto him all the men of war, whom Demetrius had put away,»"),
         ("וילחמו בו, וינס,", "«and they fought against ‹Demetrius,› who turned his back and fled.»"),
         ("ותהי לו נפשו לשלל.", "[and his life was all his spoil.]{fn:shalal}")],
    64: [("ויקח טריפון את הפילים", "«Moreover Tryphon took the elephants,»{fn:elephants}"),
         ("וילכוד את אנטוכיא.", "«and won Antioch.»")],
    65: [("ויכתוב אנטיוכוס הנער אל יונתן לאמור.", "«‹At that time› young Antiochus wrote unto Jonathan, "
                                                  "saying,»")],
    66: [("הנני מקים אותך כהן הראש לעמך,", "«I confirm thee in the high priesthood,» [over your people,]"),
         ("וארבע הנפות תהיינה תחת ידך", "«and appoint thee ruler over the four governments,»{fn:four}"),
         ("למען לא תסור אהבתך ממני.",
          "[that your love may not turn from me;] ‹and to be one of the king’s friends.›")],
    67: [("וישלח לו כלי זהב רבים למנחה,", "«Upon this he sent him golden vessels to be served in,» [as a gift,]"),
         ("וישליטהו לשרת בם על שולחנו",
          "«and gave him leave to drink in gold,» [lit., to use them at his table,]{fn:zahav}"),
         ("וללבוש ארגמן", "«and to be clothed in purple,»"),
         ("ולחגור אזור זהב על מותניו.",
          "«and to wear a golden buckle.» [lit., to gird a golden belt on his loins.]{fn:buckle}")],
    68: [("ואת שמעון אחי יונתן שם לפקיד על הארץ", "«His brother Simon also he made captain»"),
         ("מחבל צור ועד קצה ארץ מצרים.",
          "«from the place called The ladder of Tyrus unto the borders of Egypt.»{fn:sulam}")],
    69: [("ויצא יונתן מירושלים", "«Then Jonathan went forth,» [from Jerusalem,]"),
         ("ויעבור בכל הערים אשר מעבר לנהר", "«and passed through the cities beyond the water,»"),
         ("וינהרו אליו כל שולפי חרב מארץ ארם",
          "«and all the forces of Syria gathered themselves unto him»{fn:syria}"),
         ("ויבואו לעזרתו.", "«for to help him:»")],
    70: [("ויהי כי הקריב לבא אשקלונה,", "«and when he came to Ascalon,»"),
         ("ויצאו אנשי העיר לקראתו", "«they of the city met him ‹honourably.›»"),
         ("ויביאוהו בכבוד העירה.", "[and brought him into the city with honor.]{fn:ashkelon}")],
    71: [("ויעבור משם עזתה,", "«From whence he went to Gaza,»"),
         ("וימאנו אנשי עזה לתתו בוא העירה,", "«but they of Gaza shut him out;»"),
         ("ויצר עליה", "«wherefore he laid siege unto it,»"),
         ("ויבער אש במגרשיה", "«and burned the suburbs thereof with fire,»{fn:gaza}"),
         ("וייקח את שללם.", "«and spoiled them.»")],
    72: [("ויקראו יושבי עזה לשלום,",
          "«Afterward, when they of Gaza made supplication ‹unto Jonathan,›» [lit., called for peace,]"),
         ("ויען להם יונתן שלום,", "«he made peace with them,»{fn:shalom}"),
         ("ויבחר מבני קציני העיר לבני ערובה,", "«and took the sons of their chief men for hostages,»"),
         ("וישלחם ירושלימה,", "«and sent them to Jerusalem,»"),
         ("ויוסף לעבור בארץ עד לבא דמשק.", "«and passed through the country unto Damascus.»")],
    73: [("וישמע שם יונתן לאמור", "«Now when Jonathan heard»"),
         ("הנה נציבי דימיטריוס באו בחיל גדול הגלילה והנם בקדש",
          "«that Demetrius’ princes were come to Cades, which is in Galilee, with a great power,»{fn:kedesh}"),
         ("לגרשך מן הארץ.", "«purposing to remove him out of the country,»")],
    74: [("ויצא לקראתם,", "«He went to meet them,»"),
         ("ויעזוב את שמעון אחיו בארץ,", "«and left Simon his brother in the country.»"),
         ("ויצור שמעון על בית צור ימים רבים",
          "«Then Simon encamped against Bethsura and fought against it a long season,»{fn:betzur}"),
         ("אין יוצא ואין בא.", "«and shut it up:» [lit., none went out and none came in.]")],
    75: [("ויקראו לו לשלום,", "«But they desired to have peace with him,»"),
         ("וישלם שמעון עימהם", "«which he granted them,»"),
         ("ויוציאם מן העיר", "«and then put them out from thence, ‹and took the city,›»"),
         ("ויתן מצב בתוכה.", "«and set a garrison in it.»")],
    76: [("יונתן חנה את מחנהו על יד ים כינרת,",
          "«As for Jonathan and his host, they pitched at the water of Gennesar,»{fn:kinneret}"),
         ("וישכימו בבוקר", "«from whence betimes in the morning»"),
         ("ויבואו לפני ערבות חצר.", "«they gat them to the plain of Nasor.»{fn:chatzor}")],
    77: [("וישא את עיניו, וירא", "[He lifted up his eyes and saw:]"),
         ("והנה חיל הגויים נוסעים לקראתו בערבה,", "«And, behold, the host of strangers met them in the plain,»"),
         ("ומקצתם שמו למארב בהרים.",
          "«who, having laid men in ambush for him in the mountains, ‹came themselves over against "
          "him.›»{fn:ambush}")],
    78: [("ויהי בנוסעו לקראתם,", "[As he advanced to meet them,]"),
         ("וירד המארב מן המחבואים ויתגר בם.",
          "«So when they that lay in ambush rose out of their places and joined battle,»")],
    79: [("וירא העם אשר את יונתן וינוסו,", "«all that were of Jonathan’s side fled;» [when they saw it;]"),
         ("ולא נשארו אתו", "«Insomuch as there was not one of them left,»"),
         ("זולתי שרי הצבא מתתיהו בן אבשלום ויהודה בן כלבי",
          "«except Mattathias the son of Absalom, and Judas the son of Calphi, the captains of the host.»"),
         ("עם אנשיהם.", "[with their men.]{fn:fifty}")],
    80: [("ויקרע יונתן את בגדיו ויזרוק עפר על ראשו",
          "«Then Jonathan rent his clothes, and cast earth upon his head,»{fn:afar}"),
         ("ויתחנן אל ה׳,", "«and prayed» [to %H%.]"),
         ("ואחרי כן שב להלחם באויביו", "«Afterwards turning again to battle,»"),
         ("ויניסם.", "«he put them to flight, and so they ran away.»")],
    81: [("וירא העם אשר נפוצו מעליו", "«Now when his own men that were fled saw this,»"),
         ("וישובו אליו,", "«they turned again unto him,»"),
         ("וידלקו כולם אחריהם", "«and with him pursued them»"),
         ("עד בואם אל מקום מחניהם אשר בקדש", "«to Cades, even unto their own tents,»"),
         ("ויחנו שם.", "«and there they camped.»")],
    82: [("ויפלו מן הגויים ביום ההוא כשלושת אלפים נפש",
          "«So there were slain of the heathen that day about three thousand men:»{fn:three}"),
         ("ויונתן שב לירושלים.", "«but Jonathan returned to Jerusalem.»")],
}

CHATZOR = r"""\fnfig{THE BATTLE IN THE PLAIN OF CHATZOR}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round,>=stealth]
\draw[line width=.6pt,fill=black!15] (95,0) rectangle (155,22);
\node[anchor=base] at (125,9) {KEDESH}; \node[anchor=base] at (125,18) {their camp};
\draw[line width=.6pt] (95,42) rectangle (155,56); \node[anchor=base] at (125,51.5) {THE ENEMY};
\node[anchor=base] at (206,74) {PLAIN OF CHATZOR};
\draw[line width=.6pt,fill=black!15] (85,80) rectangle (165,104);
\node[anchor=base] at (125,90) {YONASAN}; \node[anchor=base] at (125,99) {and two captains};
\draw[line width=.6pt] (2,64) -- (12,50) -- (20,58) -- (30,44) -- (40,58) -- (48,52) -- (58,64);
\draw[line width=.6pt] (4,68) rectangle (56,82); \node[anchor=base] at (30,77.5) {AMBUSH};
\draw[line width=.6pt,fill=black!8] (196,128) ellipse [x radius=50, y radius=11];
\node[anchor=base] at (196,130) {SEA OF KINNERET};
\draw[->,line width=.7pt] (178,117) -- (166,99);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (182,104) {1};
\draw[->,line width=.7pt] (56,79) -- (84,96);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (64,96) {2};
\draw[->,dash pattern=on 2pt off 1.2pt,line width=.7pt] (105,105) -- (92,134);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (88,118) {3};
\draw[->,line width=.7pt] (125,79) -- (125,57);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (135,68) {4};
\draw[->,line width=.7pt] (125,41) -- (125,23);
\node[draw,circle,inner sep=.5pt,line width=.4pt] at (135,32) {5};
\end{tikzpicture}}{\textbf{1} At dawn Yonasan marches from the Sea of Kinneret into the plain (v.~76); \textbf{2} the
ambush comes down from the hills (vv.~77--78); \textbf{3} all flee but two captains (v.~79); \textbf{4} Yonasan
turns and routs the enemy (v.~80); \textbf{5} he pursues them to their camp at Kedesh (v.~81). Not to scale.}"""

FN = {
    "ptolemy": "Ptolemy VI Philometor, father of Cleopatra, Alexander’s wife (10:62–63). Josephus has him come "
               "“to the assistance of Alexander, who was his son-in-law” (<i>Antiquities</i> 13.4.5); this book "
               "says he came to take his kingdom.",
    "chol": f"Like the kings of the north who gathered against Yehoshua, {he('עם רב כחול אשר על שפת הים')} "
            "(<i>Yehoshua</i> 11:4). Their leader was the king of Chatzor, where this chapter ends (v. 76).",
    "choten": f"Ptolemy was Alexander’s father-in-law, {he('חותן המלך')}, as the Greek says too; Brenton’s "
              "“brother in law” is a slip.",
    "kaf": f"The Torah’s words for the land promised to Israel: {he('כל המקום אשר תדרך כף רגלכם')} "
           "(<i>Devarim</i> 11:24).",
    "dagon": "Yonasan had burned it, with those who fled into it (10:92). Josephus: they “accused Jonathan of "
             "having laid it waste, and destroyed the country adjoining with fire, and slain a great number of "
             "them” (<i>Antiquities</i> 13.4.5).",
    "mei": f"Yeshayahu’s words of Damascus: {he('והיתה מעי מפלה')} (<i>Yeshayahu</i> 17:1).",
    "chomer": f"As the dead frogs of Egypt: {he('ויצברו אתם חמרם חמרם')} (<i>Shemos</i> 8:10).",
    "silent": "Josephus: “Ptolemy heard these accusations, but said nothing” (<i>Antiquities</i> 13.4.5).",
    "yafo": "Yonasan had taken Joppa (10:84). Josephus: Yonasan “obtained from him hospitable "
            "presents, and those glorious in their kinds, with all the marks of honor” (<i>Antiquities</i> "
            "13.4.5).",
    "eleutherus": "Far to the north, beyond Tyre and Sidon. Demetrius’s generals later "
                  "escape Yonasan across it (12:31).",
    "nehpach": f"As Pharaoh’s heart was turned against Israel: {he('ויהפך לבב פרעה ועבדיו אל העם')} "
               "(<i>Shemos</i> 14:5).",
    "demetrius": "Demetrius II, son of the Demetrius who fell in battle against Alexander (10:52). He had come "
                 "from Crete in the year 165 (10:73).",
    "bat": "Cleopatra. Josephus: Ptolemy “dissolved his relation to him, and took his daughter away from him,” and "
           "promised Demetrius “to restore him to the principality of his fathers” (<i>Antiquities</i> 13.4.7).",
    "ammonius": "Josephus names the plotter: Ammonius, Alexander’s friend, at Ptolemais. When Alexander would "
                "not punish him, Ptolemy “perceived that it was he himself who laid the design” "
                "(<i>Antiquities</i> 13.4.6).",
    "alilos": f"{he('ושם לה עלילת דברים')} is the Torah’s phrase for the husband who falsely accuses his wife "
              "(<i>Devarim</i> 22:14). This book calls the charge false; Josephus believes it.",
    "crowns": "Josephus: he was “forced to put on two diadems,” but persuaded Antioch to receive Demetrius, "
              "“contented with the kingdom of Egypt” (<i>Antiquities</i> 13.4.7).",
    "cilicia": "Josephus: the people of Antioch, who hated Alexander, “were easily prevailed with to cast him out "
               "of Antioch; who, thus expelled out of Antioch, came into Cilicia” (<i>Antiquities</i> 13.4.7).",
    "zabdiel": f"Fränkel spells it {he('זבריאל')}; Josephus has “Zabdiel, a prince among the Arabians,” and adds "
               "that “Alexander, who was called Balas, reigned over Asia five years” (<i>Antiquities</i> 13.4.8).",
    "third": "Josephus: Ptolemy was thrown by his horse at “the noise of an elephant” and wounded in the head; "
             "for four days he could not speak, and on the fifth he saw Alexander’s head, and soon died "
             "(<i>Antiquities</i> 13.4.8).",
    "garrisons": "Ptolemy’s garrisons of v. 3. Josephus: Demetrius treated Ptolemy’s soldiers “very hardly,” and "
                 "they fled to Alexandria; “but Demetrius kept his elephants” (<i>Antiquities</i> 13.4.9).",
    "year": "145 BCE. Josephus calls him “Demetrius, who was styled Nicator” (<i>Antiquities</i> 13.4.9).",
    "akra": "Josephus: it “was held by a garrison of Macedonians, and by some of those wicked men who had "
            "deserted the customs of their forefathers,” who “at first despised the attempts of Jonathan” "
            "(<i>Antiquities</i> 13.4.9).",
    "solelah": f"Turning the promise to Chizkiyahu that Sancheriv would not besiege Jerusalem: "
               f"{he('ולא ישפך עליה סללה')} (<i>II Melachim</i> 19:32).",
    "sarah": f"The Torah’s words for the false witness: {he('כי יקום עד חמס באיש לענות בו סרה')} "
             "(<i>Devarim</i> 19:16).",
    "rechev": f"As Pharaoh set out after Israel: {he('ויאסר את רכבו')} (<i>Shemos</i> 14:6). In Josephus the "
              "king writes from Antioch, summoning Yonasan “to come to him quickly to Ptolemais” "
              "(<i>Antiquities</i> 13.4.9).",
    "kapo": f"The words of the first Yonasan to Shaul, of David: {he('וישם את נפשו בכפו')} (<i>I Shmuel</i> "
            "19:5).",
    "gifts": "Josephus: with these he “pacified the king’s anger” (<i>Antiquities</i> 13.4.9).",
    "haman": f"Fränkel tells Yonasan’s rise in the words of Haman’s: {he('וינשאהו וישם את כסאו מעל כל השרים אשר אתו')} "
             "(<i>Esther</i> 3:1).",
    "nafos": "Named in v. 37. Demetrius I had offered them before (10:32, 41). Josephus: “three hundred talents "
             "for the tribute of all Judea, and the three toparchies of Samaria, and Perea, and Galilee” "
             "(<i>Antiquities</i> 13.4.9).",
    "ginzei": f"Haman’s words, offering ten thousand talents to destroy the Jews: {he('להביא אל גנזי המלך')} "
              "(<i>Esther</i> 3:9).",
    "brother": "A courtly title. Alexander had written “to his brother Jonathan” too (10:17).",
    "lasthenes": "The Greek calls him the king’s kinsman here and his father in v. 35; Fränkel has “my father” "
                 "both times. Josephus too has “Lasthones our kinsman” and “Lasthenes our father” "
                 "(<i>Antiquities</i> 13.4.9).",
    "av": f"A title of honor, as Yosef said: {he('וישימני לאב לפרעה')} (<i>Bereishis</i> "
          "45:8).",
    "niflasa": f"David’s lament for the first Yonasan: {he('נפלאתה אהבתך לי')} (<i>II Shmuel</i> 1:26).",
    "lod": f"Lod is the Lod of the returning exiles, {he('בני לד חדיד ואונו')} (<i>Ezra</i> 2:33).",
    "makrivei": "Josephus reads it as a tax remitted: “what the kings my predecessors received from those that "
                "offered sacrifices in Jerusalem” (<i>Antiquities</i> 13.4.9).",
    "crown": "The crown taxes of 10:30. Josephus: “with the salt-pits, and the crowns that used to be presented "
             "to us” (<i>Antiquities</i> 13.4.9).",
    "shamot": f"The Torah’s word for the release of debts in the seventh year, {he('שמוט כל בעל משה ידו')} "
              f"(<i>Devarim</i> 15:2). {he('ולא יעבור')} is said of the laws of Persia and Media (<i>Esther</i> "
              "1:19).",
    "makom": f"{he('במקום נאמן')}, “in a sure place” (<i>Yeshayahu</i> 22:23). Josephus: “set up in an eminent "
             "place of their holy temple” (<i>Antiquities</i> 13.4.9).",
    "crete": "Josephus: he kept in pay only “such foreigners as came up with him from Crete, and from the other "
             "islands” (<i>Antiquities</i> 13.4.9).",
    "tryphon": "Josephus: a commander of Alexander’s, “whose name was Diodotus, and was also called Trypho” "
               "(<i>Antiquities</i> 13.5.1).",
    "omen": f"Fränkel’s {he('אומן')} is Mordechai’s part toward Esther: {he('ויהי אמן את הדסה')} (<i>Esther</i> "
            "2:7). The Greek has Imalkoue, Josephus “Malchus the Arabian” (<i>Antiquities</i> 13.5.1).",
    "long": "Josephus: “Malchus at the first opposed him in this attempt, because he could not believe him; but "
            "when Trypho lay hard at him for a long time, he over-persuaded him” (<i>Antiquities</i> 13.5.1).",
    "nasati": f"The angel’s words to Lot: {he('הנה נשאתי פניך גם לדבר הזה')} (<i>Bereishis</i> 19:21). "
              "Josephus: “after the war, which he was now deeply engaged in, was over, he would not only grant "
              "him that, but greater things” (<i>Antiquities</i> 13.5.2).",
    "roofs": "Josephus: the Jews “went up to the top of the palace, and shot at them”; the fire “spread itself "
             "over the whole city,” whose houses were “generally built of wood”; and “the Jews leaped from the "
             "top of one house to the top of another” in pursuit (<i>Antiquities</i> 13.5.3).",
    "yekar": f"Fränkel joins two verses of Esther: {he('ליהודים היתה אורה ושמחה וששן ויקר')} (8:16) and "
             f"{he('מה נעשה יקר וגדולה למרדכי')} (6:3).",
    "laish": f"Fränkel’s words describe Laish, quiet and secure before its fall: {he('ואין מכלים דבר בארץ')} "
             f"(<i>Shoftim</i> 18:7). {he('כשבת המלך')} … {he('על כסא מלכותו')} opens <i>Esther</i> (1:2).",
    "yachel": f"The Torah forbids it of a vow: {he('לא יחל דברו')} (<i>Bamidbar</i> 30:3).",
    "raah": f"{he('משיב רעה תחת טובה')}, and the verse goes on: evil shall not leave his house (<i>Mishlei</i> "
            "17:13). Demetrius was later taken captive by the king of Persia and Media (14:2–3). Josephus: he "
            "threatened war “unless he would pay all that tribute which the Jewish nation owed to the first "
            "kings” (<i>Antiquities</i> 13.5.3).",
    "antiochus": "Antiochus VI, son of Alexander. Josephus: Tryphon came “with the child Antiochus, for he was yet "
                 "in age but a youth, and put the diadem on his head” (<i>Antiquities</i> 13.5.3).",
    "shalal": f"Yirmiyahu’s words of one who escapes with his life: {he('והיתה לו נפשו לשלל')} "
              "(<i>Yirmiyahu</i> 21:9). Josephus: “Demetrius, upon this defeat, retired into Cilicia” "
              "(<i>Antiquities</i> 13.5.4).",
    "elephants": "Those Demetrius had kept from Ptolemy’s army (note {ref:garrisons}).",
    "four": "Three are named in v. 37; this book does not name the fourth.",
    "zahav": f"As at Achashverosh’s feast: {he('והשקות בכלי זהב')} (<i>Esther</i> 1:7).",
    "buckle": "Alexander had sent him one (10:96). Josephus: “vessels and cups of gold, and a purple garment… "
              "He also presented him with a golden button” (<i>Antiquities</i> 13.5.4).",
    "sulam": f"Fränkel has {he('חבל צור')}, the district of Tyre. The Talmud speaks of the catchers of the "
             f"chilazon {he('מסולמות של צור ועד חיפה')}, from the Ladder of Tyre to Haifa (<i>Shabbos</i> 26a).",
    "syria": "Josephus: the cities “received him splendidly indeed, but put no forces into his hands” "
             "(<i>Antiquities</i> 13.5.5).",
    "ashkelon": "As before (10:94). Josephus: they “met him in a splendid manner” (<i>Antiquities</i> "
                "13.5.5).",
    "gaza": f"Amos foretold it: {he('ושלחתי אש בחומת עזה')} (<i>Amos</i> 1:7). Josephus: “although they had "
            "deserted Demetrius, they had not resolved to join themselves to Antiochus” (<i>Antiquities</i> "
            "13.5.5).",
    "shalom": f"The Torah’s law of war, reversed: {he('וקראת אליה לשלום')}, {he('אם שלום תענך')} "
              "(<i>Devarim</i> 20:10–11). Here the city calls for peace, and Yonasan answers.",
    "kedesh": f"{he('קדש בגליל בהר נפתלי')}, a city of refuge (<i>Yehoshua</i> 20:7). Josephus: “the place lies "
              "between the land of the Tyrians and Galilee” (<i>Antiquities</i> 13.5.6).",
    "betzur": "The king had taken it (6:51–52), and the apostates held it as their refuge (10:13). Josephus: "
              "“that being the strongest place in all Judea” (<i>Antiquities</i> 13.5.6). "
              f"{he('אין יוצא ואין בא')} is said of Yericho (<i>Yehoshua</i> 6:1).",
    "kinneret": f"Fränkel uses the Scriptural name, {he('ים כנרת')} (<i>Bamidbar</i> 34:11). The Talmud: "
                f"{he('כינרת זו גינוסר')} (<i>Megillah</i> 6a).",
    "chatzor": "The city Yehoshua took, “the head of all those kingdoms” (<i>Yehoshua</i> 11:10). Rahlfs’s Greek reads "
               "Asor, as does Josephus: “the plain that is called Asor” (<i>Antiquities</i> "
               "13.5.7).",
    "ambush": "Josephus: they “knew a day beforehand that Jonathan was coming,” and his men “were afraid lest they "
              "should be caught in the midst between two bodies” (<i>Antiquities</i> 13.5.7).",
    "fifty": "Josephus: “a few there were, in number about fifty, who staid with him, and with them Mattathias, the "
             "son of Absalom, and Judas, the son of Chapseus” (<i>Antiquities</i> 13.5.7).",
    "afar": "So Yehoshua and the elders after the rout at Ai (<i>Yehoshua</i> 7:6). The Greek has only “and "
            "prayed”; the Greek book never names God. In Josephus it is the fifty who “marched boldly, and like "
            "men desperate, against the enemy” (<i>Antiquities</i> 13.5.7).",
    "three": f"The number of those who fell after the golden calf: {he('ויפל מן העם ביום ההוא כשלשת אלפי איש')} "
             "(<i>Shemos</i> 32:28). Josephus: “slain two thousand of the enemy” (<i>Antiquities</i> 13.5.8).",
}

FIGS = {"three": CHATZOR}
