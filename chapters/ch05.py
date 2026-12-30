"""Chapter 5: Wars with the nations around Judea; the rescue of the Jews of Gilead and Galilee."""
from chapters import he

SECTIONS = [(1, 7), (8, 22), (23, 34), (35, 45), (46, 54), (55, 61), (62, 65)]

INTROS = [
    "[The nations around Judea, angered that the Altar has been rebuilt, turn on the Jews among them. Yehudah "
    "strikes Edom and Ammon. Then, called to help, he sends Shimon to Galilee and goes with Yonasan to Gilead, "
    "rescues the besieged Jews, and brings them all to Mount Zion without the loss of a man. Two commanders left "
    "behind in Judea fight against his orders and are routed. The chapter ends with Yehudah’s war in the south, "
    "at Chevron, and in the land of the Philistines.]",
    "[Two letters of distress, from Gilead and from Galilee. Shimon goes to Galilee and brings its Jews to "
    "Judea.]",
    "[Yehudah and Yonasan in Gilead: the desert march and the rescue of the fortress.]",
    "[Timotheus’s last stand, at Raphon and Karnayim.]",
    "[The way home: Ephron, which barred the road, and the joyful ascent to Mount Zion.]",
    "[The defeat of Yosef and Azariah, who went out to battle against Yehudah’s orders.]",
    "[Chevron and the land of the Philistines.]",
]

A = {
    1: [("וישמעו הגויים מסביב כי הוקם המזבח,", "«Now when the nations round about heard that the altar was built»"),
        ("וכי טיהרו את המקדש כבראשונה,", "«and the sanctuary renewed as before,»"),
        ("וייחר אפם במאוד מאוד.", "«it displeased them very much.»")],
    2: [("ויוועצו יחדו להכרית ולעקור את כל עדת יעקב,",
         "«Wherefore they thought to destroy the generation of Jacob ‹that was among them,›»{fn:psalm}"),
        ("ויחלו לשלוח יד ביהודים אשר בגבולם וימיתום.",
         "«and thereupon they began to slay and destroy the people.» [the Jews within their borders.]")],
    3: [("ויהודה יצא לקראת ארץ אדום למלחמה על בני עשו,", "«Then Judas fought against the children of Esau in Idumea»"),
        ("וייפול עליהם במעלה עקרבים", "«at Arabattine,»{fn:akrabim}"),
        ("אשר חנו שם על בני ישראל,", "«because they besieged Gael:»"),
        ("ויך בהם מכה רבה,", "«and he gave them a great overthrow, ‹and abated their courage,›»"),
        ("וייקח את שללם.", "«and took their spoils.»")],
    4: [("וגם יושבי בית און", "«Also ‹he remembered the injury of› the children of Bean,»"),
        ("היו למוקש ולמארב לישראל על הדרך,",
         "«who had been a snare and an offence unto the people, in that they lay in wait for them in the ways.»"),
        ("וימיתו רבים מהם.", "[and killed many of them.]")],
    5: [("ויפקוד יהודה עליהם את פשעם,", "[Yehudah punished them for their transgression:]"),
        ("ויצבא על המגדלים אשר היו בם",
         "«He shut them up therefore in the towers, and encamped against them,»"),
        ("ויחרימם,", "«and destroyed them utterly,»"),
        ("וישרוף אותם וכל האנשים אשר בתוכם.",
         "«and burned the towers of that place with fire, and all that were therein.»")],
    6: [("ומשם פנה מול בני עמון עם גיבורי חיל למלחמה,",
         "«Afterward he passed over to the children of Ammon,» [with mighty men of valor,]"),
        ("וימצאם חמושים,", "«where he found a mighty power, ‹and much people,›»"),
        ("ושם שר צבאם טימוטיוס.", "«with Timotheus their captain.»")],
    7: [("ויעש אתם מלחמות רבות", "«So he fought many battles with them,»"),
        ("ויוכל להם,", "«till at length they were discomfited before him; and he smote them.»"),
        ("וילכוד את יעזר ואת בנותיה",
         "«And when he had taken Jazar, with the towns belonging thereto,»{fn:yazer}"),
        ("וישב אל ארץ יהודה.", "«he returned into Judea.»")],
    8: [("ויהי בעת ההיא ויקומו גם יושבי גלעד",
         "«Then the heathen that were at Galaad assembled themselves together»"),
        ("על היהודים אשר בארצם לכלותם,", "«against the Israelites that were in their quarters, to destroy them;»"),
        ("וימלטו אל מבצר דימון.", "«but they fled to the fortress of» [Dimon] (‹Dathema›).")],
    9: [("וישלחו ספרים אל יהודה ואל אחיו לאמור.", "«And sent letters unto Judas and his brethren,» [saying,]")],
    10: [("כל הגויים אשר סביבותינו שתו עלינו לכלותנו",
          "«The heathen that are round about us are assembled together against us to destroy us:»"),
         ("וטימוטיוס בראשם,", "«Timotheus being captain of their host.»"),
         ("ועתה הם צרים על המבצר אשר נמלטנו שם להבקיעהו.",
          "«And they are preparing to come and take the fortress whereunto we are fled,»")],
    11: [("לכן חושה נא לעזרתנו", "«Come now therefore,» [hasten to our help,]"),
         ("למען הצילנו מידם", "«and deliver us from their hands,»"),
         ("כי רבים ממנו נפלו בחרב.", "«for many of us are slain:»")],
    12: [("וגם מאחינו היושבים בארץ טוב", "«Yea, all our brethren that were in the places of Tobie»{fn:tov}"),
         ("המיתו כאלף נפש,", "«are put to death:» «and they have destroyed there about a thousand men.»"),
         ("ואת נשיהם וטפם הוליכו בשבי,", "«their wives and their children also they have carried away captives,»"),
         ("ויבוזו את שללם.", "«and borne away their stuff;»")],
    13: [("ויהי הם קוראים עוד את המכתב,", "«While these letters were yet reading,»"),
         ("והנה מלאכים באים מן הגליל ומדיהם קרועים,",
          "«behold, there came other messengers from Galilee with their clothes rent,»{fn:madav}"),
         ("ויגידו חדשות כאלה ויאמרו.", "«who reported on this wise,»")],
    14: [("הנה הגויים מכל הערים מסביב", "«And said,» [The gentiles of all the cities around,]"),
         ("מעכו ומצור ומצידון", "«They of Ptolemais, and of Tyrus, and Sidon,» i.e., Acco, Tzor and Tzidon,"),
         ("וכל יושבי הגליל", "«and all Galilee ‹of the Gentiles,›»{fn:goyim}"),
         ("קמו עלינו להשמידנו ותמלא הארץ אותם.",
          "«are assembled together against us to consume us.» [and the land is full of them.]")],
    15: [("ויהי כשמוע יהודה ואנשיו את הדברים האלה", "«Now when Judas and the people heard these words,»"),
         ("ויועצו לב יחדו מה לעשות", "«there assembled ‹a great congregation› together, to consult what they "
                                     "should do»"),
         ("להושיע את אחיהם במבוכה הזאת.", "«for their brethren, that were in trouble, ‹and assaulted of "
                                          "them.›»")],
    16: [("ויצווה יהודה את אחיו את שמעון ויאמר", "«Then said Judas unto Simon his brother,»"),
         ("בחר לך אנשים", "«Choose thee out men,»{fn:bechar}"),
         ("ולך אל הגליל להושיע את אחינו,", "«and go and deliver thy brethren that are in Galilee,»"),
         ("ואני ויונתן אחי ניסע אל הגלעד.",
          "«for I and Jonathan my brother will go into the country of Galaad.»{fn:campaigns}")],
    17: [("וישם את יוסף בן זכריה ואת עזריה", "«So he left Joseph the son of Zacharias, and Azarias,»"),
         ("לנציבים אל שארית העם ועל אנשי המלחמה,", "«captains of the people, with the remnant of the host»"),
         ("ויפקד את ארץ יהודה על ידם לשמרה.", "«in Judea to keep it.»")],
    18: [("ויצווה אתם לאמור,", "«Unto whom he gave commandment, saying,»"),
         ("שפטו את העם,", "«Take ye the charge of this people,»"),
         ("אך הישמרו לכם ואל תצאו למלחמה על הגויים", "«and see that ye make not war against the heathen»"),
         ("עד שובי אליכם.", "«until the time that we come again.»")],
    19: [("ויחלק שמעון שלושת אלפים איש אבירי לב ללכת אל הגליל,",
          "«Now unto Simon were given three thousand men to go into Galilee,» [stouthearted men,]"),
         ("ויהודה שם את פעמיו הגלעד, ומספר פקודיו שמונת אלפים.",
          "«and unto Judas eight thousand men for the country of Galaad.»")],
    20: [("ויהי בבוא שמעון אל הגליל,", "«Then went Simon into Galilee,»"),
         ("וילחם מלחמות רבות את הגויים,", "«where he fought many battles with the heathen,»"),
         ("ותכבד ידו עליהם ויכם", "«so that the heathen were discomfited by him.»"),
         ("וירדפם עד פתח שערי עכו.", "«And he pursued them unto the gate of Ptolemais;»")],
    21: [("ויפלו כשלושת אלפים נפש מן הגויים", "«and there were slain of the heathen about three thousand men,»"),
         ("וישלול את שללם.", "«whose spoils he took.»")],
    22: [("ואת אחיו אשר בגליל ובארפד לקח",
          "«And those that were in Galilee, and in Arbattis,» «took he away with him,»"),
         ("וינהג אתם ואת נשיהם וטפם ואת כל רכושם אל ארץ יהודה,",
          "«with their wives and their children, and all that they had,» «and brought them into Judea»"),
         ("וילכו אתו שמחים וטובי לב.", "«with great joy.»{fn:evacuate}")],
    23: [("ויהודה המכבי ויונתן אחיו עברו את הירדן",
          "«Judas Maccabeus also and his brother Jonathan went over Jordan,»"),
         ("וילכו דרך שלושת ימים במדבר.", "«and travelled three days’ journey in the wilderness,»")],
    24: [("ויפגשו את אנשי נבו", "«Where they met with the Nabathites,»{fn:nabateans}"),
         ("ויקראו להם לשלום,", "«who came unto them in a peaceable manner,»"),
         ("ויספרו לו את הקורות את אחיהם בארץ הגלעד.",
          "«and told them every thing that had happened to their brethren in the land of Galaad:»")],
    25: [("כי הוליכו הגויים אותם בשבי", "[how the gentiles had taken them captive,]"),
         ("ויכלאום בבצרה ובבצר ובעלמון ובחשבון ובמקד ובקרניים,",
          "«And how that many of them were shut up in Bosora, and Bosor, and Alema,» [Cheshbon] (‹Casphor›), "
          "«Maked, and Carnaim;»"),
         ("ערים גדולות ובצורות מאוד,", "«all these cities are strong and great:»"),
         ("וגם רבים מהם אסורים בערי הגלעד.",
          "«And that they were shut up in the rest of the cities of the country of Galaad,»")],
    26: [("וכי נוסדו יחד להתנפל למחרתו על המבצרים האלה",
          "«and that against to morrow they had appointed to bring their host against the forts,»"),
         ("להבקיעם ולכלותם ביום אחד.", "«and to take them, and to destroy them all in one day.»{fn:yomechad}")],
    27: [("ויפן יהודה פתאום עם כל חילו,", "«Hereupon Judas and his host turned suddenly»"),
         ("וילך דרך מדבר בצר,", "«by the way of the wilderness unto Bosora;»"),
         ("וייפול על העיר וילכוד אותה.", "«and when he had won the city,»")],
    28: [("ויהרוג את כל זכורה לפי חרב", "«he slew all the males with the edge of the sword,»"),
         ("ויבוז את שללה,", "«and took all their spoils,»"),
         ("ואת העיר הצית באש,", "«and burned the city with fire,»"),
         ("ובעוד לילה קרב אל המבצר.",
          "«From whence he removed by night, and went till he came to the fortress.»")],
    29: [("הבוקר אור ויישאו את עיניהם ויראו", "«And betimes in the morning they looked up, and,»"),
         ("והנה המון גדול עד אין מספר", "«behold, there was an innumerable people»"),
         ("נושאים סולמות וכל כלי משחית", "«bearing ladders and other engines of war,»"),
         ("לעלות על המבצר ולתפשו.", "«to take the fortress: for they assaulted them.»")],
    30: [("וירא יהודה כי החלה המלחמה,", "«When Judas therefore saw that the battle was begun,»"),
         ("ונאקת אנשי העיר וקול התרועה גדלו עד לב השמים,",
          "«and that the cry of the city went up to heaven, with trumpets, and a great sound,»"),
         ("ויעורר את רוח אנשיו להילחם בעד נפש אחיהם.",
          "[he stirred up the spirit of his men:] «He said unto his host, Fight ‹this day› for your "
          "brethren.»")],
    31: [("ויחץ את עמו לשלשה ראשים,", "«So ‹he went forth behind them› in three companies,»{fn:three}"),
         ("ואחרי נושאם את קולם אל ה׳", "«and cried with prayer.» [to %H%;]"),
         ("תקעו בשופרות ויתגרו באויביהם מאחור.",
          "«who sounded their trumpets,» [and fell upon their enemies from behind.]")],
    32: [("ויהי כי הכירו אנשי טימוטיוס את יהודה בעקבם,",
          "«Then the host of Timotheus, knowing that it was Maccabeus,» [at their heels,]"),
         ("וינוסו מפניו,", "«fled from him:»"),
         ("ויך בהם מכה גדולה,", "«wherefore he smote them with a great slaughter;»"),
         ("ויפלו מהם ביום ההוא כשמונת אלפים נפש.",
          "«so that there were killed of them that day about eight thousand men.»")],
    33: [("ויפן משם יהודה וייסע מול מצפה,", "«This done, Judas turned aside to Maspha;»{fn:alema}"),
         ("ויערוך לקראתה ויתפשה,", "«and after he had assaulted it he took»"),
         ("ויהרוג את כל זכורה", "«and slew all the males therein,»"),
         ("ויבוז את שלל העיר, וייצת אש בקרבה.", "«and received the spoils thereof and burnt it with fire.»")],
    34: [("ואחרי כן שם פעמיו", "«From thence went he,»"),
         ("אל חשבון ובצרה ומקדה", "«and took» [Cheshbon] (‹Casphon›), «Maged, Bosor,»"),
         ("ואל יתר ערי הגלעד ויפלו בידו.", "«and the other cities of the country of Galaad.»")],
    35: [("ויהי אחר הדברים האלה ויאסוף טימוטיוס עוד חיל,", "«After these things gathered Timotheus another host»"),
         ("ויחן על רבה מעבר לנחל.", "«and encamped against» [Rabbah] (‹Raphon›) «beyond the brook.»")],
    36: [("וישלח יהודה מרגלים לתור את מחנה האויב,", "«So Judas sent men to espy the host,»"),
         ("וישובו ויאמרו.", "«who brought him word, saying,»")],
    37: [("הנה כל הגויים מסביב נקבצו יחד", "«All the heathen that be round about us are assembled unto them,»"),
         ("ויכסו את עין הארץ.", "«even a very great host.» [They cover the face of the land.]{fn:ein}")],
    38: [("וכל חיל ערב אתם אשר שכרו בכסף,", "«He hath also hired the Arabians to help them»"),
         ("וכל העם חלוצי מלחמה חונים מעבר לנחל.",
          "«and they have pitched their tents beyond the brook, ready to come and fight against thee.»")],
    39: [("וטימטיוס אמר אל שרי צבאו לאמור:", "«Then Timotheus said unto the captains of his host,»"),
         ("זה לנו האות.", "[This shall be our sign:]{fn:ot}")],
    40: [("אם עבור יעבור יהודה את הנחל ולא יירא מגשת אלינו,", "«When Judas and his host come near the brook,» "
                                                              "«if he pass over first unto us,»"),
         ("לא נוכל לו כי עצום הוא ממנו.",
          "«we shall not be able to withstand him; for he will mightily prevail against us:»")],
    41: [("אולם כי יירא לעבור ותחתיו יעמוד,", "«But if he be afraid, and camp beyond the river,»"),
         ("ועברנו אנחנו כי יכול נוכל לו.", "«we shall go over unto him, and prevail against him.»")],
    42: [("ויהי כי קרב יהודה אל הנחל",
          "‹Upon this Judas went to meet them.› «Now when Judas came near the brook,»"),
         ("ויצג את שוטרי העם על שפת הנחל",
          "«he caused the scribes of the people to remain by the brook:»{fn:shotrim}"),
         ("ויצווה אתם לאמור,", "«unto whom he gave commandment, saying,»"),
         ("האיצו בכל העם לעבור למלחמה,", "«but let all come to the battle.»"),
         ("ולא יוותר איש במחנה.", "«Suffer no man to remain in the camp,»")],
    43: [("ויעבור הוא ראשונה וכל העם אחריו,", "«So he went first over unto them, and all the people after him:»"),
         ("ויינגפו כל הגויים לפניהם", "«then all the heathen, being discomfited before him,»"),
         ("וישליכו איש איש את חרבו,", "«cast away their weapons,»"),
         ("ויברחו אל בית גלוליהם אשר בקרניים להימלט על נפשם.",
          "«and fled unto the temple that was at Carnaim.»{fn:karnayim}")],
    44: [("ויתפוש יהודה את העיר,", "«But they took the city,»"),
         ("וישרוף את בית העשתרות וכל אשר בתוכו,", "«and burned the temple with all that were therein.»"),
         ("ויהרוס את קרניים עד היסוד בה,", "«Thus was Carnaim subdued,»"),
         ("ולא יכלו להתייצב לפני יהודה.", "«neither could they stand any longer before Judas.»")],
    45: [("ויקבוץ אחרי כן כל איש ישראל אשר בגלעד",
          "«Then Judas gathered together all the Israelites that were in the country of Galaad,»"),
         ("למקטון ועד גדול,", "«from the least unto the greatest,»"),
         ("הם ונשיהם וטפם וכל רכושם,", "«even their wives, and their children, and their stuff, ‹a very great "
                                       "host,›»"),
         ("לשוב אל ארץ יהודה.", "«to the end they might come into the land of Judea.»")],
    46: [("ויהי בהיותם בדרך, ויפגעו בעיר גדולה ובצורה היא עפרון,",
          "«Now when they came unto Ephron, (this was a great city in the way as they should go, very well "
          "fortified)»"),
         ("ואין דרך לנטות ימין ושמאל", "«they could not turn from it, either on the right hand or the left,»"),
         ("בלתי עבור בתוכה.", "«but must needs pass through the midst of it.»")],
    47: [("ויסגרו אנשי העיר בעדם,", "«Then they of the city shut them out,»"),
         ("ואת מבואי העיר מלאו אבנים.", "«and stopped up the gates with stones.»")],
    48: [("וישלח להם יהודה דברי שלום לאמור.", "«Whereupon Judas sent unto them in peaceable manner, saying,»")],
    49: [("נעברה נא בעירכם לשוב אל ארצנו,", "«Let us pass through your land to go into our own country,»"),
         ("לא ירע לכם איש,", "«and none shall do you any hurt;»"),
         ("רק אין דבר בלתי עבור ברגלינו.", "«we will only pass through on foot:»{fn:edom}"),
         ("ויקשו את ערפם ולא נתנום לעבור.", "«howbeit they would not open unto him.»")],
    50: [("ויצווה יהודה לכל אנשיו", "«Wherefore Judas commanded a proclamation to be made throughout the host,»"),
         ("לערוך מערכה לקראת העיר איש איש על דגלו.",
          "«that every man should pitch his tent in the place where he was.»")],
    51: [("ויחלצו ויסעו לקראתה", "«So the soldiers pitched,»"),
         ("וילחמו בה כל היום ההוא וכל הלילה,", "«and assaulted the city all that day and all that night,»"),
         ("עד נתנה האלוהים בידם.", "«till at the length the city was delivered into his hands:»")],
    52: [("ויך יהודה את כל זכורה לפי חרב,", "«Who then slew all the males with the edge of the sword,»"),
         ("ויבוז את העיר ויעשה תל עולם,", "«and raised the city, and took the spoils thereof,»"),
         ("וילכו על פגרי מתיהם", "«and passed through the city over them that were slain.»{fn:zachar}"),
         ("עד אשר עברו את הירדן,", "«After this went they over Jordan»"),
         ("ויבואו בערבה מול בית שאן.", "«into the great plain before Bethsan.»{fn:bethshan}")],
    53: [("ויקבץ יהודה את הנחלשים בעם,", "«And Judas gathered together those that came behind,»"),
         ("וידבר על לבם כל הדרך", "«and exhorted the people all the way through,»"),
         ("עד בואם אל ארץ יהודה.", "«till they came into the land of Judea.»")],
    54: [("ויעלו כולם בשמחה על הר ציון,", "«So they went up to mount Sion with joy and gladness,»"),
         ("ויקריבו עולות לה׳", "«where they offered burnt offerings,» [to %H%,]"),
         ("יען כי לא נעדר מהם איש", "«because not one of them were slain»{fn:needar}"),
         ("עד שובם אל ארץ אחזתם.", "«until they had returned ‹in peace.›» [to the land of their possession.]")],
    55: [("ויהי בהיות יהודה ויונתן בארץ הגלעד", "«Now what time as Judas and Jonathan were in the land of Galaad,»"),
         ("ושמעון אחיהם בגליל לצור על עכו.", "«and Simon his brother in Galilee before Ptolemais,»")],
    56: [("ויוסף בן זכריה ועזריה", "«Joseph the son of Zacharias, and Azarias, ‹captains of the garrisons,›»"),
         ("שמעו את כל הגדולות אשר עשו ויאמרו.",
          "«heard of the valiant acts and warlike deeds which they had done. Wherefore they said,»")],
    57: [("למה נגרע מעשות לנו שם בארץ כאחינו,",
          "[Why should we be held back from making a name in the land like our brothers?] «Let us also get us "
          "a name,»{fn:shem}"),
         ("הבה נלחמה גם אנחנו את הגויים אשר סביבותינו.",
          "«and go fight against the heathen that are round about us.»")],
    58: [("ויצוו את אנשי מלחמתם להיחלץ,", "«So when they had given charge unto the garrison that was with them,»"),
         ("ויצאו לקראת יבנה למלחמה.", "«they went toward Jamnia.» i.e., Yavneh.")],
    59: [("ויסע גורגיאש וחילו לקראתם", "«Then came Gorgias and his men ‹out of the city› to fight against "
                                       "them.»"),
         ("ויניסם עד גבולי ארץ יהודה,",
          "«And so it was, that ‹Joseph and Azarias› were put to flight, and pursued unto the borders of "
          "Judea:»"),
         ("ויפקדו מהם כאלפים איש,", "«and there were slain ‹that day› of the people of Israel about two "
                                    "thousand men.»"),
         ("ותהי מהומה גדולה בישראל.", "«Thus was there a great overthrow among the children of Israel,»")],
    60: [("יען אשר לא שמעו לקול יהודה ואחיו", "«because they were not obedient unto Judas and his brethren,»"),
         ("ויחשבו לעשות נפלאות,", "«but thought to do some valiant act.»{fn:maapilim}"),
         ("והם לא היו מזרע האנשים", "«Moreover these men came not of the seed of those,»"),
         ("אשר בחר ה׳ בהם לתת בידם תשועה לעמו.",
          "[whom %H% chose,] «by whose hand deliverance was given unto Israel.»")],
    61: [("וליהודה ולאנשיו היה יקר וגדלה", "«Howbeit the man Judas and his brethren were greatly renowned»{fn:yekar}"),
         ("נגד כל קהל ישראל ונגד כל הגויים", "«in the sight of all Israel, and of all the heathen,»"),
         ("אשר שמעו את שמעם", "«wheresoever their name was heard of;»"),
         ("ויבאו ויברכו אותם.", "«Insomuch as the people assembled unto them with joyful acclamations.»")],
    62: [("ויהי אחרי כן ויצא יהודה ואחיו", "«Afterward went Judas forth with his brethren,»"),
         ("להלחם בבני עשו היושבים בארץ מנגב", "«and fought against the children of Esau in the land toward the south,»"),
         ("וילכדו את חברון ואת בנותיה,", "«where he smote Hebron, and the towns thereof,»{fn:chevron}"),
         ("ויהרסו את המבצר ואת המגדלים מסביב שרפו באש.",
          "«and pulled down the fortress of it, and burned the towers thereof round about.»")],
    63: [("ויפנו משם ויסעו אל גלילות הגויים,", "«From thence he removed to go into ‹the land of the "
                                               "Philistines,›» [the regions of the gentiles,]"),
         ("ויעברו את שומרון.", "«and passed through Samaria.»{fn:marisa}")],
    64: [("ביום ההוא נפלו מן הכוהנים", "«At that time certain priests» «were slain in battle,»"),
         ("אשר נשאם רוחם להראות את כוחם", "«desirous to shew their valour,»"),
         ("וילכו להלחם בלי דעת.", "«for that they went out to fight unadvisedly.»{fn:kohanim}")],
    65: [("ויעתק יהודה משם את מחנהו מול אשדוד בגלילי הגויים,",
          "«So Judas turned to Azotus ‹in the land of the Philistines,›» i.e., Ashdod, [in the regions of the "
          "gentiles,]"),
         ("וייתוץ את המזבחות,", "«and when he had pulled down their altars,»"),
         ("ואת פסילי אלוהיהם שרף באש", "«and burned their carved images with fire,»{fn:pesilim}"),
         ("ואחרי קחתו את שלל הערים", "«and spoiled their cities,»"),
         ("שב אל ארץ יהודה.", "«he returned into the land of Judea.»")],
}

CAMPAIGNS = r"""\fnfig{THE WARS OF CHAPTER 5}{%
\setlength\tabcolsep{2pt}\renewcommand\arraystretch{1.15}%
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.66in}>{\raggedright\arraybackslash}p{1.16in}>{\raggedright\arraybackslash}p{0.34in}@{}}
\textbf{Who}&\textbf{Where}&\textbf{Verses}\\\hline
Yehudah&Idumea; the sons of Bean; Ammon and Jazar&3--7\\\hline
Shimon&Galilee, to the gate of Ptolemais&20--22\\\hline
Yehudah and Yonasan&Gilead: Bosora, the fortress, Maspha, Raphon, Carnaim; Ephron on the way home&23--54\\\hline
Yosef and Azariah&Jamnia, where Gorgias routs them&55--60\\\hline
Yehudah and his brothers&Chevron; the land of the Philistines; Azotus&62--65
\end{tabular}}{Place names as in the English.}"""

FN = {
    "psalm": f"Fränkel’s {he('ויוועצו יחדו')} recalls <i>Tehillim</i> 83: {he('כי נועצו לב יחדו')}, “for they "
             "have consulted together with one consent” (v. 6), a psalm whose list of Israel’s enemies, "
             f"{he('אהלי אדום')} … {he('גבל ועמון ועמלק פלשת עם ישבי צור')}, “the tents of Edom … Gebal, "
             "Ammon and Amalek, Philistia with the inhabitants of Tyre” (vv. 7–8), names the peoples of this "
             "chapter.",
    "akrabim": "Fränkel takes the Greek Akrabattene to be Maaleh Akrabim, the Ascent of Scorpions on the southern "
               f"border of the Land, {he('מנגב למעלה עקרבים')} (<i>Bamidbar</i> 34:4). For Brenton’s Gael, "
               "Rahlfs’s Greek reads “because they besieged Israel,” as Fränkel has it.",
    "yazer": f"Fränkel’s words recall Moshe’s war: {he('וישלח משה לרגל את יעזר וילכדו בנתיה')}, “Moshe sent "
             "to spy out Yazer, and they took its towns” (<i>Bamidbar</i> 21:32). Josephus adds that Yehudah "
             "“took their wives and their children captives, and burnt the city” (<i>Antiquities</i> 12.8.1).",
    "tov": f"Yiftach fled to this land: {he('וישב בארץ טוב')} (<i>Shoftim</i> 11:3). <i>II Maccabees</i> calls the "
           "Jews of the region “Toubiani” (12:17).",
    "madav": "So the runner from the battle in which the Ark was taken came to Shiloh "
             f"{he('ומדיו קרעים ואדמה על ראשו')}, “with his clothes rent and earth upon his head” (<i>I Shmuel</i> "
             "4:12).",
    "goyim": f"Brenton’s phrase is Yeshayahu’s, {he('גליל הגוים')} (<i>Yeshayahu</i> 8:23).",
    "bechar": f"Moshe’s words to Yehoshua before the war with Amalek: {he('בחר לנו אנשים וצא הלחם בעמלק')}, "
              "“choose us men, and go out, fight with Amalek” (<i>Shemos</i> 17:9).",
    "campaigns": "Yehudah divides his forces between the two calls for help. The wars of the chapter are set out "
                 "in the table.",
    "evacuate": "Shimon does not hold Galilee: he brings its Jews to Judea, as Yehudah brings those of Gilead "
                "(v. 45). Josephus says that he brought back “those Jews whom they had made captives, with their "
                "baggage” (<i>Antiquities</i> 12.8.2).",
    "nabateans": "An Arab people of the lands east and south of the Jordan. Josephus says that they urged "
                 "Yehudah to hurry and save his countrymen (<i>Antiquities</i> 12.8.3).",
    "yomechad": "As Haman’s letters ordered, "
                f"{he('להשמיד להרג ולאבד את כל היהודים')} … {he('ביום אחד')}, “to destroy, to slay and to annihilate "
                "all the Jews … in one day” (<i>Esther</i> 3:13).",
    "three": "So Gideon divided his three hundred men into three companies and sounded the shofars "
             "(<i>Shoftim</i> 7:16–20); and so Shaul, coming to rescue Yavesh-Gilead from Ammon, "
             f"{he('וישם שאול את העם שלשה ראשים')}, “put the people in three companies” and came into their camp "
             "in the morning watch (<i>I Shmuel</i> 11:11).",
    "alema": "Fränkel has Mitzpah, Mitzpeh-Gilead of Yiftach’s war with Ammon (<i>Shoftim</i> 11:29). Rahlfs’s "
             "Greek reads Alema here; Josephus, Malle (<i>Antiquities</i> 12.8.3).",
    "ein": f"Balak’s words of Israel: {he('הנה כסה את עין הארץ')}, “behold, they cover the face of the land” "
           "(<i>Bamidbar</i> 22:5).",
    "ot": f"Yonasan’s sign at Michmas: {he('ועמדנו תחתינו')} … {he('וזה לנו האות')}, “we will stand still in "
          "our place … and this shall be the sign to us” (<i>I Shmuel</i> 14:9–10).",
    "shotrim": "Fränkel’s shotrim are the officers who address the army before battle (<i>Devarim</i> 20:5–9).",
    "karnayim": "<i>II Maccabees</i> calls it the Atargateion, the temple of the goddess Atargatis (12:26). "
                f"Fränkel’s {he('בית העשתרות')} is Scripture’s name for the Philistine temple where Shaul’s armor "
                "was hung (<i>I Shmuel</i> 31:10).",
    "edom": "So Moshe asked of Edom, "
            f"{he('נעברה נא בארצך')}, “let us pass through your land” … {he('רק אין דבר ברגלי אעברה')}, “only "
            "let me pass through on my feet”; Edom refused, and Israel turned away from it (<i>Bamidbar</i> "
            "20:17–21). Here there was no way around.",
    "zachar": "So the Torah commands for a city that will not make peace (<i>Devarim</i> 20:10–13): "
              f"{he('והכית את כל זכורה לפי חרב')}, “you shall smite every male of it with the edge of the "
              f"sword.” Yehoshua made Ai {he('תל עולם')}, “a mound forever” (<i>Yehoshua</i> 8:28).",
    "bethshan": "Beis She’an, which the Greeks called Scythopolis (Josephus, <i>Antiquities</i> 12.8.5). "
                "<i>II Maccabees</i> says that the Jews living there spoke of the goodwill its people had shown "
                "them, and Yehudah’s men thanked them and went up to Jerusalem, for Shavuos was near "
                "(12:29–31).",
    "needar": "So the officers reported to Moshe after the war with Midian, "
              f"{he('ולא נפקד ממנו איש')}, “and not a man of us is missing,” and brought an offering to %H% "
              "(<i>Bamidbar</i> 31:49–50); and so David recovered all that Amalek had taken, "
              f"{he('ולא נעדר להם')}, “and nothing was missing” (<i>I Shmuel</i> 30:19). Josephus: “not one of "
              "the Jews was slain in these battles” (<i>Antiquities</i> 12.8.5).",
    "shem": f"Fränkel’s {he('למה נגרע')} is the plea of the men who could not bring the pesach offering "
            f"(<i>Bamidbar</i> 9:7); “let us make us a name,” {he('ונעשה לנו שם')}, that of the builders of "
            "Bavel (<i>Bereishis</i> 11:4).",
    "maapilim": "Like the generation of the wilderness, who went up to fight after %H% told them not to: "
                f"{he('ותמרו את פי')} %H% {he('ותזדו ותעלו ההרה')}, “you rebelled against the word of %H%, and went "
                "up presumptuously into the mountain,” and were routed (<i>Devarim</i> 1:43–44).",
    "yekar": f"Fränkel’s words recall Esther: {he('ליהודים היתה אורה ושמחה וששן ויקר')} (8:16), and of "
             f"Mordechai, {he('ושמעו הולך בכל המדינות')}, “and his fame went out through all the provinces” "
             "(9:4).",
    "chevron": f"Chevron, {he('מערת שדה המכפלה')} … {he('הוא חברון')}, the city of the Cave of Machpelah "
               "(<i>Bereishis</i> 23:19), which Yehoshua gave to Calev (<i>Yehoshua</i> 14:13).",
    "marisa": "Rahlfs’s Greek reads Marisa, as does Josephus (<i>Antiquities</i> 12.8.6): Mareshah, a city of "
              "Yehudah (<i>Yehoshua</i> 15:44).",
    "kohanim": "<i>II Maccabees</i> tells of another loss in these wars. When Yehudah’s men came to bury those who "
               "had fallen in a battle with Gorgias, they found under each one’s tunic tokens of the idols of "
               "Jamnia, which the Torah forbids, and it became clear to all that this was why they had fallen "
               "(12:39–40).",
    "pesilim": f"As the Torah commands: {he('מזבחתיהם תתצו')} … {he('ופסיליהם תשרפון באש')}, “you shall break "
               "down their altars … and burn their graven images with fire” (<i>Devarim</i> 7:5).",
}

FIGS = {"campaigns": CAMPAIGNS}
