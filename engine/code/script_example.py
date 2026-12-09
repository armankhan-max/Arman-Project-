# THE DEADLIEST SNACKS EVER SOLD
B = []
def b(say, v, **kw):
    kw['say'] = say; kw['v'] = v; B.append(kw)

# ---------------- COLD OPEN
b("", 'cold_open', dur=3.4, lines=["SOME SNACKS COME WITH A WARNING.", "SOME COME WITH A BODY COUNT."])
b("On September first, twenty twenty three, a fourteen year old boy in Massachusetts ate a single tortilla chip.", 'hero', img='onechip', title="ONE CHIP.", callouts=["SEPTEMBER 1, 2023", "AGE 14", "MASSACHUSETTS"])
b("It came sealed inside a tiny coffin. By that evening, he was dead.", 'kinetic', text="IT CAME IN A COFFIN.", hi=["COFFIN."], kicker="THE PACKAGING")
b("But that chip isn't even the deadliest snack on this list.", 'evidence', title="THE SUSPECTS", items=[('jelly', "JELLY CUP"), ('onechip', "ONE CHIP"), ('pixy', "PIXY STIX"), ('bluebell', "ICE CREAM"), ('peanuts', "PEANUTS"), ('humbug', "HUMBUGS")])
b("There's a candy laced with arsenic, a peanut company that shipped salmonella on purpose, and an ice cream that kept making people sick for five years before anyone noticed.", 'tags_burst3', title="WHAT WAS INSIDE", items=["ARSENIC", "SALMONELLA", "LISTERIA", "CYANIDE", "CAPSAICIN", "CHOKING HAZARD"])
b("These are the deadliest snacks ever sold.", 'title3', l1="THE DEADLIEST", big="SNACKS", l3="EVER SOLD")

# ---------------- #6 JELLY CUPS
b("Number six. The mini fruit jelly cup.", 'case3d', num=6, name="MINI JELLY CUPS", crime="CHOKING HAZARD", years="1990s - 2002", img='jelly')
b("In the late nineteen nineties, tiny fruit jelly cups were all over store shelves. They were cheap, colorful, and sold as a snack for kids.", 'photo3d', img='jelly', title="MINI FRUIT JELLY CUPS", tags=["CHEAP", "COLORFUL", "FOR KIDS"])
b("But unlike normal gelatin, many of these jellies were made with konjac, a plant root that sets into a firm, rubbery gel that doesn't melt in your mouth.", 'label', product="JELLY", lines=["WATER", "SUGAR", "FRUIT JUICE", "KONJAC GUM", "CITRIC ACID", "CARRAGEENAN", "COLORING"], hi=3)
b("Kids were told to suck the jelly straight out of the cup. And when it shot into the back of the throat, it could block the airway completely.", 'flow', title="HOW IT KILLED", steps=["SUCK FROM CUP", "SHOOTS INTO THROAT", "BLOCKS AIRWAY", "WON'T DISSOLVE"], bad=2)
b("You couldn't easily cough it out, and it wouldn't dissolve.", 'kinetic', text="IT WOULDN'T DISSOLVE.", hi=["DISSOLVE."], kicker="THE PROBLEM")
b("Children began choking to death. In the United States, Canada, Australia and across Asia, the deaths kept coming.", 'map_world', title="CHOKING DEATHS REPORTED", hi=["United States of America", "Canada", "Australia", "Japan", "South Korea", "Taiwan"], tags=["CHILDREN", "1990s - 2001"])
b("In two thousand one, the FDA warned the public and moved to stop imports. A year later, the European Union banned konjac in jelly sweets altogether.", 'timeline', title="THE CRACKDOWN", pts=[("2001", "FDA WARNING + IMPORT ALERT"), ("2002", "EU BANS KONJAC JELLY SWEETS"), ("TODAY", "STILL BANNED IN THE EU")])
b("More than a dozen children died, killed by a snack about the size of a bottle cap.", 'counter', num=12, suffix="+", label="CHILDREN DEAD", sub="WORLDWIDE")

# ---------------- #5 ONE CHIP
b("Number five. The One Chip Challenge.", 'case3d', num=5, name="THE ONE CHIP CHALLENGE", crime="EXTREME CAPSAICIN", years="2016 - 2023", img='onechip')
b("Paqui's One Chip Challenge started as a marketing stunt. One single chip, sold in a coffin shaped box, for around ten dollars.", 'hero', img='onechip', title="THE ONE CHIP CHALLENGE", callouts=["COFFIN-SHAPED BOX", "ONE CHIP", "ABOUT $10"])
b("The twenty twenty three version was made with two of the hottest peppers on Earth, the Carolina Reaper and the Naga Viper.", 'photo3d', img='reaper', title="CAROLINA REAPER", tags=["1.5M+ SCOVILLE", "+ NAGA VIPER"])
b("The rules were simple. Eat the whole chip, then wait as long as you can before eating or drinking anything. And film it.", 'flow', title="THE RULES", steps=["EAT THE CHIP", "NO WATER", "NO FOOD", "FILM IT"], bad=None)
b("The videos pulled in millions of views, and soon, kids were doing it at school.", 'kinetic', text="KIDS WERE DOING IT AT SCHOOL.", hi=["SCHOOL."], kicker="IT WENT VIRAL")
b("On September first, twenty twenty three, Harris Wolobah, a fourteen year old in Worcester, Massachusetts, ate the chip at school. Later that afternoon, he collapsed at home and died.", 'map_us', title="WORCESTER, MASSACHUSETTS", hi=["Massachusetts"], pin=(-71.80, 42.26), tags=["SEPT 1, 2023", "AGE 14"])
b("Within a week, Paqui asked stores to pull the chip off their shelves.", 'stamp', text="PULLED", sub="SEPTEMBER 2023", img='onechip')
b("In twenty twenty four, the medical examiner ruled he died of cardiac arrest after eating food with a very high concentration of capsaicin. He also had an enlarged heart and a heart defect.", 'doc', title="AUTOPSY FINDINGS / MAY 2024", lines=["CAUSE: CARDIOPULMONARY ARREST", "AFTER EATING FOOD WITH A HIGH", "CONCENTRATION OF CAPSAICIN", "ALSO: ENLARGED HEART + DEFECT"], stamp="RULED")
b("The One Chip Challenge never came back.", 'kinetic', text="IT NEVER CAME BACK.", hi=["NEVER"], kicker="THE END OF THE CHALLENGE")

# ---------------- #4 PIXY STIX
b("Number four. The Halloween Pixy Stix.", 'case3d', num=4, name="THE HALLOWEEN PIXY STIX", crime="CYANIDE", years="1974", img=None)
b("Halloween night, nineteen seventy four. Deer Park, Texas. Eight year old Timothy O'Bryan went trick or treating with his sister, his father, and a family friend.", 'video', src='hallo.mp4', ss=150, title="HALLOWEEN, 1974", tags=["DEER PARK, TEXAS", "TIMOTHY, AGE 8"])
b("When they got home, his father, Ronald Clark O'Bryan, handed out giant Pixy Stix. He claimed they came from a house in the neighborhood.", 'mugshot', name="RONALD CLARK O'BRYAN", tags=["THE FATHER", "OPTICIAN"])
b("Before bed, Timothy picked one to eat. The powder inside was clumped, so his father helped him get it out. Timothy said it tasted bitter.", 'kinetic', text="\"IT TASTES BITTER.\"", hi=["BITTER.\""], kicker="TIMOTHY, AGE 8")
b("Within an hour, he was dead.", 'flatline')
b("The candy straw had been filled with potassium cyanide.", 'doc', title="TOXICOLOGY / 1974", lines=["VICTIM: TIMOTHY O'BRYAN, 8", "FOUND IN CANDY:", "POTASSIUM CYANIDE", "DOSE: LETHAL"], stamp="POISON")
b("Investigators found that O'Bryan was deep in debt, and had recently taken out life insurance policies on his children.", 'equation', items=["DEBT", "+", "LIFE INSURANCE", "=", "MOTIVE"])
b("He had also handed poisoned Pixy Stix to four other children, including his own daughter. By pure luck, none of them ate it.", 'counter', num=5, suffix="", label="POISONED PIXY STIX", sub="ONLY ONE WAS EATEN")
b("He was convicted of capital murder and executed in nineteen eighty four. The press called him the Candy Man.", 'verdict', verdict="GUILTY", counts="CAPITAL MURDER", fine="EXECUTED 1984", year="1975")
b("And his crime is one big reason parents still check their kids' Halloween candy today.", 'video', src='hallo.mp4', ss=324, title="THE MAN WHO KILLED HALLOWEEN", tags=["\"THE CANDY MAN\""])

# ---------------- #3 BLUE BELL
b("Number three. Blue Bell ice cream.", 'case3d', num=3, name="BLUE BELL ICE CREAM", crime="LISTERIA", years="2010 - 2015", img='bluebell')
b("In Texas, Blue Bell was more than an ice cream. Made in the small town of Brenham since nineteen oh seven, it was a state icon.", 'photo3d', img='bluebell', title="BLUE BELL CREAMERIES", tags=["BRENHAM, TEXAS", "SINCE 1907"])
b("In early twenty fifteen, health officials in Kansas noticed something strange. Patients at a hospital in Wichita were getting sick with listeria, and some of them were dying.", 'map_us', title="WICHITA, KANSAS", hi=["Kansas"], pin=(-97.34, 37.69), tags=["2015", "HOSPITAL PATIENTS"])
b("The source was the ice cream the hospital had been serving its patients. Blue Bell.", 'micro', title="LISTERIA", sub="FOUND IN BLUE BELL ICE CREAM")
b("Investigators then linked illnesses as far back as twenty ten. Ten people in four states got sick, and three of them died.", 'stat3', items=[(10, "SICK"), (4, "STATES"), (3, "DEAD")])
b("In April twenty fifteen, Blue Bell recalled every single product it made, for the first time in its history. Around eight million gallons of ice cream were pulled.", 'counter', num=8000000, suffix="", label="GALLONS RECALLED", sub="APRIL 2015")
b("Then came the worst part. Prosecutors said the company had found listeria in its plant back in twenty thirteen, and kept shipping anyway, without telling customers.", 'paper_spin', paper="U.S. DEPARTMENT OF JUSTICE", date="MAY 1, 2020", head="Blue Bell Creameries agrees to plead guilty and pay $19.35 million", sub="Company admits shipping contaminated ice cream products linked to a listeria outbreak.", hl="plead guilty")
b("In twenty twenty, Blue Bell pleaded guilty and agreed to pay seventeen and a quarter million dollars in criminal penalties, the largest ever in a food safety case at that time.", 'stat', num=17.25, prefix="$", suffix="M", dec=2, label="CRIMINAL PENALTY", sub="A FOOD SAFETY RECORD AT THE TIME", icon=None)

# ---------------- #2 PCA
b("Number two. The Peanut Corporation of America.", 'case3d', num=2, name="PEANUT CORPORATION OF AMERICA", crime="SALMONELLA", years="2008 - 2009", img='peanuts')
b("In two thousand eight, a small company called the Peanut Corporation of America was selling peanut butter and peanut paste to hundreds of food companies.", 'photo3d', img='peanuts', title="PEANUT CORPORATION OF AMERICA", tags=["LYNCHBURG, VIRGINIA", "PEANUT PASTE"])
b("Its peanuts went into crackers, cookies, ice cream, snack bars, and even dog treats.", 'tags_burst3', title="PCA PEANUTS ENDED UP IN", items=["CRACKERS", "COOKIES", "ICE CREAM", "SNACK BARS", "CANDY", "DOG TREATS"])
b("Then people across America started getting sick with salmonella. The outbreak reached forty six states.", 'video', src='bact.mp4', ss=62, title="SALMONELLA", tags=["46 STATES", "2008 - 2009"])
b("Investigators traced it to one PCA plant in Blakely, Georgia.", 'map_us', title="BLAKELY, GEORGIA", hi=["Georgia"], pin=(-84.93, 31.38), tags=["THE PCA PLANT"])
b("Inside, inspectors found a leaking roof, mold, roaches, and signs of rodents.", 'list', items=["LEAKING ROOF.", "MOLD.", "ROACHES.", "RODENTS."])
b("But the worst discovery was in the company's own records. Lab tests had found salmonella in its products again and again, and the company shipped them anyway.", 'doc', title="PCA INTERNAL RECORDS", lines=["LAB TEST: SALMONELLA - POSITIVE", "ACTION: RE-TEST ELSEWHERE", "RESULT: NEGATIVE", "STATUS: SHIPPED"], stamp="SHIPPED")
b("When the owner, Stewart Parnell, was told that shipments were being held up by the tests, he wrote an email that would later be read in court.", 'email', frm="STEWART PARNELL", to="PLANT MANAGER", subj="RE: Salmonella test results", text="Just ship it. I cannot afford to loose another customer.", hl="Just ship it.")
b("Just ship it.", 'kinetic', text="\"JUST SHIP IT.\"", hi=["SHIP", "IT.\""], kicker="THE EMAIL")
b("Nine people died, more than seven hundred got sick, and nearly four thousand products were recalled, one of the largest food recalls in American history.", 'stat3', items=[(9, "DEAD"), (714, "SICK"), (3900, "PRODUCTS RECALLED")])
b("The company went bankrupt. And in twenty fifteen, Stewart Parnell was sentenced to twenty eight years in prison, the toughest sentence ever handed out in an American food safety case.", 'verdict', verdict="28 YEARS", counts="FRAUD / CONSPIRACY", fine="28 YEARS IN PRISON", year="SEPTEMBER 2015")

# ---------------- #1 BRADFORD
b("And number one. The Bradford humbugs.", 'case3d', num=1, name="THE BRADFORD HUMBUGS", crime="ARSENIC", years="1858", img='humbug')
b("Bradford, England. October eighteen fifty eight. A street seller named William Hardaker, known to locals as Humbug Billy, sold peppermint sweets at the town market.", 'map_world', title="BRADFORD, ENGLAND", hi=["United Kingdom"], tags=["OCTOBER 1858", "\"HUMBUG BILLY\""], pin=(-1.75, 53.79))
b("Back then, sugar was expensive. So sweet makers secretly cut it with a cheap white powder called daff, usually plaster of Paris or powdered limestone.", 'equation', items=["SUGAR", "+", "\"DAFF\"", "=", "CHEAP SWEETS"])
b("The sweet maker, Joseph Neal, sent for some daff from a local chemist. But the chemist was ill that day, and his young assistant took the powder from the wrong barrel.", 'flow', title="THE MISTAKE", steps=["SWEET MAKER", "CHEMIST'S SHOP", "WRONG BARREL", "ARSENIC"], bad=3)
b("Instead of daff, he sold twelve pounds of arsenic trioxide.", 'stamp', text="ARSENIC", sub="12 POUNDS", img='arsenic')
b("A confectioner named James Appleton mixed it into about forty pounds of peppermint humbugs. He fell ill while making them. Nobody stopped.", 'video', src='choc.mp4', ss=312, title="40 POUNDS OF HUMBUGS", tags=["MADE BY HAND", "1858"])
b("Humbug Billy sold about five pounds of them at the market that Saturday night.", 'hero', img='humbug', title="PEPPERMINT HUMBUGS", callouts=["SATURDAY NIGHT", "5 POUNDS SOLD", "CHEAP TREAT"])
b("Each sweet contained enough arsenic to kill two people.", 'kinetic', text="EACH SWEET COULD KILL TWO PEOPLE.", hi=["KILL", "TWO"], kicker="THE DOSE")
b("Within days, around twenty one people were dead, many of them children, and more than two hundred were seriously ill.", 'stat3', items=[(21, "DEAD"), (200, "POISONED"), (12, "LBS OF ARSENIC")])
b("Bradford was in a panic. Police went door to door, and town criers warned people not to eat any sweets they had bought.", 'paper_spin', paper="THE BRADFORD POISONING", date="NOVEMBER 1858", head="Deadly arsenic found in market sweets", sub="Town criers warn every family: do not eat the peppermint lozenges.", hl="arsenic", old=True)
b("Three men were charged with manslaughter. Not one of them was convicted.", 'verdict', verdict="NOT CONVICTED", counts="MANSLAUGHTER", fine="NO ONE PUNISHED", year="1859")
b("But the tragedy changed the law. It helped push Britain to pass some of its first laws against adulterated food, and the Pharmacy Act of eighteen sixty eight, which controlled how poisons like arsenic could be sold.", 'timeline', title="WHAT CHANGED", pts=[("1858", "BRADFORD POISONING"), ("1860", "FOOD ADULTERATION ACT"), ("1868", "PHARMACY ACT")])

# ---------------- OUTRO
b("From a jelly cup to a peppermint sweet, every snack on this list was sold as a treat.", 'evidence', title="EVERY ONE WAS SOLD AS A TREAT", items=[('jelly', "JELLY CUP"), ('onechip', "ONE CHIP"), ('pixy', "PIXY STIX"), ('bluebell', "ICE CREAM"), ('peanuts', "PEANUTS"), ('humbug', "HUMBUGS")], final="SOLD AS A TREAT")
b("And in almost every case, someone knew something was wrong before it reached the store.", 'kinetic', text="SOMEONE ALWAYS KNEW.", hi=["ALWAYS", "KNEW."], kicker="THE PATTERN")
b("So which one of these shocked you the most? Tell me in the comments.", 'comment', q="WHICH ONE SHOCKED YOU THE MOST?")
b("And subscribe, because these snacks are not the only deadly things ever sold.", 'end')
