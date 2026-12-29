"""Chapter 12: the embassies to Rome and Sparta; the flight from Hamath; the walls of Jerusalem; Tryphon takes
Yonasan at Ptolemais."""
from chapters import he

SECTIONS = [(1, 5), (6, 19), (20, 24), (25, 33), (34, 39), (40, 48), (49, 55)]

INTROS = [
    "[With the land at rest, Yonasan sends envoys to renew the league with Rome, and writes to the Spartans, "
    "whose king Areus had once written to the Kohen Gadol Chonyo that Spartans and Jews are brothers, sons of "
    "Avraham. Demetrius’s generals march again; Yonasan meets them at Hamath, and they flee by night, leaving "
    "their fires burning. He strikes the Zabadean Arabs, and Shimon secures Joppa. In Jerusalem the walls are "
    "raised, and a mound cuts the Akra off from the city. Tryphon, plotting to seize the throne from the young "
    "Antiochus, fears Yonasan. He meets him at Beis Shean, flatters him into sending his army home, and brings "
    "him to Ptolemais with a thousand men. There the gates are shut: Yonasan is taken and his men are killed. "
    "All Israel mourns, and the nations around set out to destroy them.]",
    "[Yonasan’s letter to the Spartans.]",
    "[The letter of Areus to Chonyo.]",
    "[Demetrius’s generals flee from Hamath.]",
    "[Shimon secures Joppa. The walls of Jerusalem are raised.]",
    "[Tryphon deceives Yonasan at Beis Shean.]",
    "[Yonasan is taken at Ptolemais.]",
]

A = {
    1: [("וירא יונתן כי הייתה לו הרווחה מסביב,",
         "«Now when Jonathan saw that time served him,» [lit., that he had relief all around,]{fn:revacha}"),
        ("ויבחר לו אנשים וישלחם לרומא", "«he chose certain men, and sent them to Rome,»"),
        ("להקים ולחדש את הברית את יושביה.",
         "«for to confirm and renew the friendship that they had with them.»{fn:rome}")],
    2: [("וגם לאנשי אשפרתא ולמקומות אחרים", "«He sent letters also to the Lacedemonians, and to other places,»"),
        ("כתב ספרים דברי שלום ואמת.",
         "«for the same purpose.» [lit., he wrote letters, words of peace and truth.]{fn:sparta}")],
    3: [("ויהי בבואם לרומא", "«So they went unto Rome,»"),
        ("ויעמדו לפני זקני העם ויאמרו.",
         "«and entered into the senate, and said,» [lit., stood before the elders of the people,]")],
    4: [("יונתן הכהן ועם היהודים שלחונו אליכם,", "«Jonathan the high priest, and the people of the Jews, sent us unto you,»"),
        ("לחדש את ברית האהבה אשר הקימותם אתנו זה ימים.",
         "«to the end ye should renew the friendship, which ye had with them, and league, as in former time.»")],
    5: [("ויאותו להם זקני רומא,", "[The elders of Rome consented,]"),
        ("ויתנו להם ספרים לאנשי בריתם אשר בכל מדינה ומדינה על הדרך,",
         "«Upon this the Romans gave them letters unto the governors of every place» [on the way,]"),
        ("למען השיבם בטח אל ארץ יהודה.",
         "«that they should bring them into the land of Judea peaceably.»{fn:senate}")],
    6: [("וזה משנה הספר אשר שלח יונתן ליושבי אשפרתא.",
         "«And this is the copy of the letters which Jonathan wrote to the Lacedemonians:»")],
    7: [("יונתן כהן הגדול וזקני העם והכוהנים",
         "«Jonathan the high priest, and the elders of the nation, and the priests,»"),
        ("וכל עם היהודים", "«and the other of the Jews,»"),
        ("לאחיהם אנשי אשפרתא שלום.", "«unto the Lacedemonians their brethren send greeting:»")],
    8: [("הנה זה ימים רבים ואריוש מלככם שלח ספרים אל חוניו כהן הגדול",
         "«There were letters sent in times past unto Onias the high priest from Darius, who reigned then among "
         "you,»{fn:areus}"),
        ("לאמור כי אנשים אחים אנחנו,", "«to signify that ye are our brethren,»{fn:achim}"),
        ("ככתוב במשנה הספר אשר מתחת.", "«as the copy here underwritten doth specify.»")],
    9: [("וחוניו שמח לקראת הציר אשר שולח,", "«At which time Onias entreated the ambassador that was sent honourably,»"),
        ("ויקח את ספר הברית והאהבה מידו.",
         "«and received the letters, wherein declaration was made of the league and friendship.»{fn:seal}")],
    10: [("ועתה אם אמנם לא חסרנו דבר", "«Therefore we also, albeit we need none of these things,»"),
         ("ותורת ה׳ אשר בידינו", "«that we have the holy books of scripture in our hands» [lit., the Torah of %H%]{fn:torah}"),
         ("לתנחומים לנו.", "«to comfort us,»")],
    11: [("לא חדלנו משלוח לכם את מלאכינו אלה", "«Have nevertheless attempted to send unto you»"),
         ("לחדש ולחזק את ברית האהבה והאחווה עמכם,", "«for the renewing of brotherhood and friendship,»"),
         ("פן נחשב כזרים בעיניכם", "«lest we should become strangers unto you altogether:»"),
         ("כי ארכו הימים אשר שלחתם אלינו.", "«for there is a long time passed since ye sent unto us.»")],
    12: [("לכן דעו נא כי כל שבת ומועד",
          "«We therefore at all times without ceasing, both in our feasts, and other convenient days,» [lit., "
          "Know, then, that on every Shabbos and festival]"),
         ("אשר נקריב בהם קרבן לאלוהים,", "[on which we offer sacrifice to God,]"),
         ("ונזכרתם גם אתם על עולותינו ובתפילתנו,",
          "«do remember you in the sacrifices which we offer, and in our prayers,»{fn:pray}"),
         ("כאשר יאות להעתיר אל ה׳ בעד שלום האחים.",
          "«as reason is, and as it becometh us to think upon our brethren:» [lit., to entreat %H% for the "
          "welfare of brothers.]")],
    13: [("כי בשלומם ובכבודם יגל וישמח לבנו.",
          "«And we are right glad of your honour.» [lit., for in their welfare and honor our heart rejoices.]")],
    14: [("ואף כי צרות רבות ורעות עברו על נפשנו,",
          "«As for ourselves, we have had great troubles» [lit., many and evil troubles have passed over our "
          "soul,]{fn:tzaros}"),
         ("כי נלחמנו עם כל המלכים מסביב אשר קמו עלינו להשחיתנו.",
          "«and wars on every side, forsomuch as the kings that are round about us have fought against us.» "
          "[rising up to destroy us.]")],
    15: [("לא עלה על לבנו להוגיע אתכם או את בעלי בריתנו",
          "«Howbeit we would not be troublesome unto you, nor to others of our confederates and friends,»"),
         ("לבקש עזרה מידם במלחמות האלה.", "[to seek help from them] «in these wars:»")],
    16: [("כי ה׳ אלוהים היה בעזרנו,",
          "«For we have help from heaven that succoureth us,» [lit., %H% God was our help,]{fn:heaven}"),
         ("והצילנו מכף צרינו", "«so as we are delivered from our enemies,»"),
         ("ויכניעם לפנינו.", "«and our enemies are brought under foot.»")],
    17: [("אולם בשלחנו כעת את מלאכינו", "[And now, as we send our envoys,]"),
         ("את נומיניוס בן אנטיוכוס ואת אנטיפטר בן ישוע",
          "«‹For this cause we chose› Numenius the son of Antiochus, and Antipater the son of "
          "Jason,»{fn:envoys}"),
         ("לאחינו בני רומא", "«and sent them unto the Romans,» [our brothers,]"),
         ("לחדש את ברית האהבה הנושנת עימהם.",
          "«to renew the amity that we had with them, and the former league.»")],
    18: [("הפקדנו אותם ללכת גם אליכם לשאול בשלומכם,", "«We commanded them also to go unto you, and to salute»"),
         ("ולתת את הספר הזה בידכם,", "«and to deliver you our letters»"),
         ("ולחדש את בריתנו אתכם.", "«concerning the renewing of our brotherhood.»")],
    19: [("ואם ייטב בעיניכם תשיבו אותנו דבר.",
          "«Wherefore now ye shall do well to give us an answer thereto.»{fn:reply}")],
    20: [("וזה משנה הספר אשר שלח אריוש לחוניו.",
          "«And this is the copy of the letters which Oniares sent.»{fn:oniares}")],
    21: [("אריוש מלך אשפרתא לחוניו כהן הגדול שלום.",
          "«Areus king of the Lacedemonians to Onias the high priest, greeting:»")],
    22: [("מצאנו כתוב בדברי הימים", "«It is found in writing,» [in the chronicles,]"),
         ("כי יושבי אשפרתא והיהודים אנשים אחים המה", "«that the Lacedemonians and Jews are brethren,»"),
         ("ואברהם אב לשניהם.",
          "«and that they are of the stock of Abraham:» [lit., and Avraham is father of both.]{fn:avraham}")],
    23: [("ועתה כי ידענו זאת,", "«Now therefore, since this is come to our knowledge,»"),
         ("הואילו נא וכתבו לנו השלום לכם,", "«ye shall do well to write unto us of your prosperity.»"),
         ("וגם אנחנו נכתוב לכם.", "«We do write back again to you,»")],
    24: [("גורל אחד יהיה לכולנו,", "[We shall all share one lot:]"),
         ("מקנינו וקניינינו יהיו לכם, ומקניכם וקנייניכם יהיו לנו,",
          "«that your cattle and goods are our’s, and our’s are your’s»{fn:kemoni}"),
         ("אנוכי שפטתי אל נכון להודיעכם את כל אלה.",
          "«We do command therefore ‹our ambassadors› to make report unto you on this wise.»")],
    25: [("ויהי אחר הדברים האלה", "[After these things,]"),
         ("וישמע יונתן כי שבו פקידי דימיטריוס,", "«Now when Jonathan heard that Demetrius’ princes were come»"),
         ("וכי הם נוסעים לקראתו בחיל גדול מבראשונה.",
          "«to fight against him with a greater host than afore,»{fn:greater}")],
    26: [("ויסע מירושלים,", "«He removed from Jerusalem,»"),
         ("ויצא לקראתם עד לבוא חמת", "«and met them in the land of Amathis:»{fn:chamas}"),
         ("בטרם בואם אל ארצו.", "«for he gave them no respite to enter his country.»")],
    27: [("וישלח מרגלים לתור את מחניהם,", "«He sent spies also unto their tents,»"),
         ("וישובו ויאמרו", "«who came again, and told him»"),
         ("כי נכונים הם להתנפל עליו הלילה.",
          "«that they were appointed to come upon them in the night season.»{fn:spies}")],
    28: [("ויהי כבוא השמש", "«Wherefore so soon as the sun was down,»"),
         ("ויצווה יונתן את אנשיו לאמור, עורו ושקדו הלילה,",
          "«Jonathan commanded his men to watch,» [saying: Awake, and keep watch tonight,]"),
         ("ושימו איש חרבו על ירכו,", "«and to be in arms,» [lit., let each man put his sword on his thigh,]{fn:cherev}"),
         ("ויהיו נכונים להלחם.", "«that all the night long they might be ready to fight:»"),
         ("ויצב צופים סביבות המחנה.", "«also he sent forth sentinels round about the host.»")],
    29: [("ויראו האויבים את מחנה יונתן כי כולם חגורי כלי מלחמה ועומדים במערכה,",
          "«But when the adversaries heard that Jonathan and his men were ready for battle,» [lit., saw that "
          "they were all girded with weapons and standing in array,]"),
         ("ויחרדו חרדה גדולה", "«they feared, and trembled in their hearts,»"),
         ("ויבעירו אש הנה והנה במחנה", "«and they kindled fires in their camp.» [here and there,]{fn:fires}"),
         ("וינוסו.", "[and fled.]")],
    30: [("ולא ידע יונתן ואנשיו עד אור הבוקר", "«Howbeit Jonathan and his company knew it not till the morning:»"),
         ("כי נתעו מן האש במחנה.",
          "«for they saw the lights burning.» [lit., for they were misled by the fire in the camp.]")],
    31: [("וירדוף יונתן אחריהם ולא השיגם,", "«Then Jonathan pursued after them, but overtook them not:»"),
         ("כי כבר עברו את נחל הליטרון.", "«for they were gone over the river Eleutherus.»")],
    32: [("ויפן יונתן לקראת הערבים ממטה זבדי",
          "«Wherefore Jonathan turned to the Arabians, who were called Zabadeans,»{fn:zabadeans}"),
         ("ויכם ויקח את שללם.", "«and smote them, and took their spoils.»")],
    33: [("ויסע משם ויפגע בדמשק", "«And removing thence, he came to Damascus,»"),
         ("ויעבור בכל הארץ ההיא.", "«and so passed through all the country,»")],
    34: [("ושמעון נסע אשקלונה ואל המבצרים הקרובים אליה,",
          "«Simon also went forth, ‹and passed through the country› unto Ascalon, and the holds there "
          "adjoining,»"),
         ("ויפן ליפו וילכדה.", "«from whence he turned aside to Joppa, and won it.»")],
    35: [("כי שמע את מזימת יושבי יפו להסגיר את העיר בידי פקידי דימיטריוס,",
          "«For he had heard that they would deliver the hold unto them that took Demetrius’ part;»{fn:keilah}"),
         ("וישכן מצב בתוכה לשמרה.", "«wherefore he set a garrison there to keep it.»")],
    36: [("וישב יונתן אחרי כן ירושלימה,", "«After this came Jonathan home again,»"),
         ("ויקרא אל זקני העם,", "«and calling the elders of the people together,»"),
         ("ויועץ עימהם לחזק את מבצרי ארץ יהודה", "«he consulted with them about building strong holds in Judea,»"),
         ("ולהגביה את חומות ירושלים.", "«And making the walls of Jerusalem higher,»")],
    37: [("ולהקים רמה להבדיל בין העיר ובין המצודה", "«and raising a great mount between the tower and the city,»"),
         ("למען תיפרד,", "«for to separate it from the city, that so it might be alone,»"),
         ("ואנשי המצודה לא יקרבו עוד לקנות או למכור.", "«that men might neither sell nor buy in it.»{fn:market}")],
    38: [("ויהי בהתאסף העם לבנות,", "«Upon this they came together to build up the city,»"),
         ("ויתקנו גם את פרצי החומה הישנה", "[and they repaired the breaches of the old wall,]"),
         ("ושמה כפינתא", "«and they repaired that which was called Caphenatha»"),
         ("אשר התרועעה מקדם לנחל.",
          "[which had long since been shaken;] «forasmuch as part of the wall toward the brook ‹on the east "
          "side› was fallen down».{fn:wall}")],
    39: [("ושמעון בנה את מבצר חדידה בשפלה", "«Simon also set up Adida in Sephela,»{fn:chadid}"),
         ("ויחזק את המבצר בדלתיים ובריח.", "«and made it strong with gates and bars.»")],
    40: [("וטריפון נכל נכלים להסב את ממלכת אסיא אליו,", "«Now Tryphon went about to get the kingdom of Asia,»{fn:nechalim}"),
         ("ולתת את הכתר בראשו,", "«that he might set the crown upon his own head»,"),
         ("ולשלוח יד במלך אנטיוכוס.", "«and to kill Antiochus the king».{fn:bigsan}")],
    41: [("ויהי כי ירא את יונתן פן יהיה לו לשטן,",
          "«Howbeit he was afraid that Jonathan would not suffer him, and that he would fight against him;»"),
         ("ויערם לתפוש גם אותו ולהמיתו", "«wherefore he sought a way how to take Jonathan, that he might kill him.»"),
         ("ויקם וילך אל בית שאן.", "«So he removed, and came to Bethsan.»{fn:beitshean}")],
    42: [("ויבוא גם יונתן שמה,", "«Then Jonathan went out to meet him» «and came to Bethsan.»"),
         ("וארבעים אלף איש בחור עמו.", "«with forty thousand men chosen for the battle,»")],
    43: [("וירא טריפון את חיל יונתן כי רב הוא,", "«Now when Tryphon saw Jonathan came with so great a force,»"),
         ("ויירא משלוח בו יד,", "«he durst not stretch his hand against him;»"),
         ("ויתחסד ויבא בכבוד לקראתו", "«But received him honourably,» [feigning kindness,]"),
         ("ויהלל אותו אל כל אוהביו,", "«and commended him unto all his friends,»"),
         ("ויתן לו מתנות,", "«and gave him gifts,»"),
         ("ויצווה על עבדיו לשמוע אל קול יונתן כאשר לקולו.",
          "«and commanded his men of war to be as obedient unto him, as to himself.»{fn:careless}")],
    44: [("ויאמר אליו", "«Unto Jonathan also he said,»"),
         ("מדוע תיגע את העם אשר ברגליך", "«Why hast thou brought all this people to so great trouble,»{fn:tyaga}"),
         ("ואין מריבה בינינו.", "«seeing there is no war betwixt us?»")],
    45: [("שלח אותם איש לאוהלו", "«Therefore send them now home again,»"),
         ("ובחר לך מתי מעט ויעמדו אתך", "«and choose a few men to wait on thee,»"),
         ("ובא עמדי לעכו.", "«and come thou with me to Ptolemais,»")],
    46: [("ונתתיה בידך עם כל המבצרים", "«for I will give it thee, and the rest of the strong holds»"),
         ("וגם אנשי הצבא ועושי המלאכה אתן תחת ידך", "«and forces, and all that have any charge:»"),
         ("ואשובה לי,", "«as for me, I will return and depart:»"),
         ("כי על כן יצאתי לקראתך.", "«for this is the cause of my coming.»")],
    47: [("ויאמן יונתן לדבריו,", "«So Jonathan believing him»{fn:believed}"),
         ("ויעש ככל אשר דיבר,", "«did as he bade him,»"),
         ("וישלח את עמו מעליו וישובו אל ארץ יהודה.", "«and sent away his host, who went into the land of Judea.»")],
    48: [("ולא נשארו אתו בלתי שלושת אלפים איש,", "«And with himself he retained but three thousand men,»"),
         ("ומהם שלח אלפים אל הגליל,", "«of whom he sent two thousand into Galilee,»"),
         ("ואלף נפש נסעו אתו.", "«and one thousand went with him.»{fn:thousand}")],
    49: [("ויהי בבואו לעכו,", "«Now as soon as ‹Jonathan› entered into Ptolemais,»"),
         ("ויסגרו אנשי עכו את דלתי העיר,", "«they of Ptolemais shut the gates»"),
         ("ויתפשו את יונתן,", "«and took him,»{fn:taken}"),
         ("ואת אנשיו הכו לפי חרב.", "«and all them that came with him they slew with the sword.»")],
    50: [("וישלח טריפון חיל רגלי ופרשים", "«Then sent Tryphon an host of footmen and horsemen»"),
         ("דרך הגליל אל הערבה הגדולה,", "«into Galilee, and into the great plain,»"),
         ("לרדוף אחרי אנשי יונתן ולכלותם.", "«to destroy all Jonathan’s company.»")],
    51: [("ויהי בשמעם כי נשבה יונתן וכל אנשיו נגפו,",
          "«But when they knew that Jonathan and they that were with him were taken and slain,»{fn:slain}"),
         ("ויתעודדו", "«they encouraged one another;»"),
         ("ויתייצבו להלחם ברודפיהם.", "«and went close together, prepared to fight.»")],
    52: [("ויראו האויבים כי קמו להלחם בעד נפשם,",
          "«They therefore that followed upon them, perceiving that they were ready to fight for their lives,»"),
         ("וישובו לדרכם,", "«turned back again.»"),
         ("והיהודים נסעו בטח אל ארצם.", "«Whereupon they all came into the land of Judea peaceably,»")],
    53: [("ויבכו העם את יונתן ואת אשר נפלו בחרב אתו,",
          "«and there they bewailed Jonathan, and them that were with him, ‹and they were sore afraid;›»"),
         ("ויהי אבל כבד לכל ישראל.", "«wherefore all Israel made great lamentation.»{fn:evel}")],
    54: [("וכל הגויים מסביב חשבו לבער את העם מן הארץ.",
          "«Then all the heathen that were round about then sought to destroy them:»")],
    55: [("כי אמרו", "«for said they,»"),
         ("אבד ראש מיהודה ועוזר אין", "«They have no captain, nor any to help them:»"),
         ("ועתה נקומה עליהם", "«now therefore let us make war upon them,»"),
         ("ונשבית מאנוש זכרם.", "«and take away their memorial from among men.»{fn:zichram}")],
}

FORTY = r"""\fnfig{YONASAN’S FORTY THOUSAND}{%
\begin{tikzpicture}[x=0.0088in,y=-0.0088in,font=\fontsize{5.4}{6}\selectfont,line join=round,>=stealth]
\draw[line width=.6pt,fill=black!15] (70,0) rectangle (180,22);
\node[anchor=base] at (125,9) {40,000 CHOSEN MEN}; \node[anchor=base] at (125,18) {at Beis Shean (v.~42)};
\draw[line width=.6pt] (10,42) rectangle (100,64);
\node[anchor=base] at (55,51) {THE REST}; \node[anchor=base] at (55,60) {sent home (v.~47)};
\draw[line width=.6pt] (150,42) rectangle (240,64);
\node[anchor=base] at (195,51) {3,000 KEPT}; \node[anchor=base] at (195,60) {(v.~48)};
\draw[line width=.6pt] (64,86) rectangle (160,108);
\node[anchor=base] at (112,95) {2,000 IN GALILEE}; \node[anchor=base] at (112,104) {escape (vv.~50--52)};
\draw[line width=.6pt,fill=black!15] (166,86) rectangle (250,108);
\node[anchor=base] at (208,95) {1,000 WITH HIM}; \node[anchor=base] at (208,104) {slain (v.~49)};
\draw[->,line width=.7pt] (110,22) -- (65,41); \draw[->,line width=.7pt] (140,22) -- (185,41);
\draw[->,line width=.7pt] (185,64) -- (130,85); \draw[->,line width=.7pt] (204,64) -- (208,85);
\end{tikzpicture}}{Tryphon persuades Yonasan to send his army home and come to Ptolemais with a few men. There
the thousand with him are killed and he is taken; the two thousand left in Galilee stand ready to fight, and
reach Judea safely.}"""

FN = {
    "revacha": f"Fränkel’s words are those of Pharaoh after the frogs: {he('וירא פרעה כי היתה הרוחה')} "
               "(<i>Shemos</i> 8:11).",
    "rome": "The league Yehudah made (ch. 8). Josephus: “being desirous of renewing that friendship which their "
            "nation had with them formerly” (<i>Antiquities</i> 13.5.8).",
    "sparta": f"Fränkel’s {he('אשפרתא')} is Sparta, whose people are the Lacedemonians. "
              f"{he('דברי שלום ואמת')} are the words of Mordechai’s letters (<i>Esther</i> 9:30).",
    "senate": "Josephus: the senate “gave them letters to carry to all the kings of Asia and Europe, and to the "
              "governors of the cities, that they might safely conduct them to their own country” "
              "(<i>Antiquities</i> 13.5.8).",
    "areus": f"Rahlfs’s Greek has Areus, as in v. 21, and so does Fränkel, {he('אריוש')}; Brenton has Darius. "
             f"Onias is Fränkel’s {he('חוניו')}, Chonyo.",
    "achim": f"Avraham’s words to Lot: {he('כי אנשים אחים אנחנו')} (<i>Bereishis</i> 13:8).",
    "seal": "Josephus gives the letter, sent to Chonyo son of Shimon (<i>Antiquities</i> 12.4.10); its seal was “an "
            "eagle, with a dragon in his claws” (12.4.12).",
    "torah": f"The Greek has “the holy books.” So the Psalmist: {he('לולי תורתך שעשעי אז אבדתי בעניי')} "
             "(<i>Tehillim</i> 119:92).",
    "pray": f"So Daryavesh asked that the Jews offer sacrifices {he('ומצלין לחיי מלכא ובנוהי')}, “and pray for "
            "the life of the king and his sons” (<i>Ezra</i> 6:10); and the Mishnah: "
            f"{he('הוי מתפלל בשלומה של מלכות')}, pray for the welfare of the government (<i>Avos</i> 3:2).",
    "tzaros": f"The Psalmist’s words: {he('צרות רבות ורעות')} (<i>Tehillim</i> 71:20).",
    "heaven": "The Greek has “help from heaven” (see 3:19); Fränkel writes the Name.",
    "envoys": f"Fränkel renders Jason as {he('ישוע')}: the Kohen Gadol Yason was born Yeshua, “This Jesus changed "
              "his name to Jason” (<i>Antiquities</i> 12.5.1). The Spartans’ reply names the same envoys "
              "(14:23).",
    "reply": "The Spartans’ answer reached Shimon after Yonasan’s death (14:20–23).",
    "oniares": "Rahlfs’s Greek: the letters “which they sent to Onias”; Fränkel: which Areus sent to Chonyo. "
               "Brenton’s Oniares runs the two names together.",
    "avraham": "Josephus: “both the Jews and the Lacedemonians are of one stock, and are derived from the kindred "
               "of Abraham” (<i>Antiquities</i> 12.4.12). Yason, driven from Jerusalem, set out for the "
               "Lacedemonians, hoping for shelter there because of their kinship (<i>II Maccabees</i> 5:9).",
    "kemoni": f"So Yehoshafat to Achav: {he('כמוני כמוך כעמי כעמך כסוסי כסוסיך')} (<i>I Melachim</i> 22:4). "
              "Josephus: “esteem your concerns as our own” (<i>Antiquities</i> 12.4.12).",
    "greater": "After their defeat at Chatzor (11:73–82). Josephus: “being willing to recover the defeat they "
               "had had” (<i>Antiquities</i> 13.5.10).",
    "chamas": f"{he('לבא חמת')} is the northern border of the land (<i>Bamidbar</i> 34:8). Josephus: “for he "
              "resolved to give them no opportunity of coming into Judea”; he camped “at fifty furlongs’ "
              "distance from the enemy” (<i>Antiquities</i> 13.5.10).",
    "spies": "Josephus: the spies “had seized upon some of them by night, who told him the enemy would soon "
             "attack him” (<i>Antiquities</i> 13.5.10).",
    "cherev": f"Like the guard about Shlomo’s bed: {he('איש חרבו על ירכו מפחד בלילות')} (<i>Shir HaShirim</i> "
              "3:8).",
    "fires": "Josephus: “having lighted many fires, that when the enemy saw them they might suppose they were "
             "there still, they retired” (<i>Antiquities</i> 13.5.10).",
    "zabadeans": "Josephus: “he went into Arabia, and fought against the Nabateans, and drove away a great deal of "
                 "their prey,” and sold it at Damascus (<i>Antiquities</i> 13.5.10). This book counts the "
                 "Nabateans as friends (5:24; 9:34).",
    "keilah": f"As David asked of Keilah: {he('היסגרני בעלי קעילה בידו')} (<i>I Shmuel</i> 23:11). Yonasan had "
              "taken Joppa before (10:84).",
    "market": "Josephus: a wall “in the midst of the city, in order to exclude the market-place from the "
              "garrison, which was in the citadel, and by that means to hinder them from any plenty of "
              "provisions” (<i>Antiquities</i> 13.5.11). It worked in the end (13:50).",
    "wall": "Josephus: “to rebuild the wall that encompassed the temple, which had been thrown down” "
            "(<i>Antiquities</i> 13.5.11).",
    "chadid": f"Chadid, beside Lod: {he('בני לד חדיד ואונו')} (<i>Ezra</i> 2:33). Shimon camped there against "
              "Tryphon (13:12).",
    "nechalim": f"The Torah’s word for Midian’s plots: {he('בנכליהם אשר נכלו לכם')} (<i>Bamidbar</i> 25:18).",
    "bigsan": f"As Bigsan and Teresh {he('ויבקשו לשלח יד במלך אחשורש')} (<i>Esther</i> 2:21). Josephus: when "
              "Tryphon learned that Demetrius had been taken by the Parthians, “he was no longer firm to "
              "Antiochus” (<i>Antiquities</i> 13.6.1).",
    "beitshean": f"Where the bodies of Shaul and his sons, the first Yonasan among them, were hung: "
                 f"{he('מחומת בית שן')} (<i>I Shmuel</i> 31:12). Josephus: “Bethshan, which by the Greeks is "
                 "called Scythopolis” (<i>Antiquities</i> 13.6.1).",
    "careless": "Josephus: “that so he might make him careless and inconsiderate, and might take him when he was "
                "unguarded” (<i>Antiquities</i> 13.6.1).",
    "tyaga": f"The words of the spies before Ai, who advised sending only two or three thousand: "
             f"{he('אל תיגע שמה את כל העם')} (<i>Yehoshua</i> 7:3). The three thousand fled (7:4).",
    "believed": "Josephus: “Yet did not Jonathan suspect any thing at all by this his management, but believed "
                "that Trypho gave him this advice out of kindness” (<i>Antiquities</i> 13.6.2).",
    "thousand": "Josephus: “and left two thousand in Galilee; and he himself, with one thousand, came with Trypho "
                "to Ptolemais” (<i>Antiquities</i> 13.6.2).",
    "taken": "Josephus: the gates were shut “as it had been commanded by Trypho” (<i>Antiquities</i> 13.6.2). "
             "Yonasan was not killed here; Tryphon put him to death later, at Bascama (13:24).",
    "slain": "So they heard; Yonasan was still alive (note {ref:taken}).",
    "evel": f"As at Yaakov’s burial: {he('אבל כבד זה למצרים')} (<i>Bereishis</i> 50:11). Josephus: they feared "
            "“lest… the nations about them should bear them ill-will” (<i>Antiquities</i> 13.6.3).",
    "zichram": f"The words of Haazinu, {he('אשביתה מאנוש זכרם')} (<i>Devarim</i> 32:26); and of the nations in "
               f"<i>Tehillim</i> 83:5, {he('לכו ונכחידם מגוי ולא יזכר שם ישראל עוד')}.",
}

FIGS = {"zichram": FORTY}
