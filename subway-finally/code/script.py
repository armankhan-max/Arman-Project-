# SUBWAY IS (FINALLY) GETTING WHAT THEY DESERVE...
B = []
def b(say, v, **kw):
    kw['say'] = say; kw['v'] = v; B.append(kw)

# ---------------- COLD OPEN
b("", 'cold_open', dur=3.2, lines=["IN 2011, ONE CHAIN HAD MORE STORES", "THAN McDONALD'S."])
b("In 2011, Subway did something no restaurant chain had ever done.", 'card', img='subsign', title="2011", tags=["SUBWAY"])
b("It passed McDonald's to become the biggest restaurant chain on the planet, with more locations than any other brand on Earth.", 'versus', a=("SUBWAY", 33749), b_=("McDONALD'S", 32737), title="RESTAURANTS WORLDWIDE")
b("But just a few years later, Subway started doing something else no chain had ever done.", 'kinetic', text="THEN IT STARTED SHRINKING.", hi=["SHRINKING."], kicker="WHAT HAPPENED NEXT")
b("It started closing restaurants. Thousands of them. Year after year.", 'linechart', title="SUBWAY U.S. LOCATIONS", pts=[(2015, 27103), (2016, 26744), (2017, 25835), (2018, 24722), (2019, 23802), (2020, 22190), (2021, 21147), (2023, 20133)], peak=0)
b("So how does the biggest restaurant chain in the world lose seven thousand stores in America alone?", 'stat', num=7000, label="U.S. STORES GONE", sub="SINCE THE 2015 PEAK", icon='store')
b("This is the story of how Subway is finally getting what they deserve.", 'title2', line1="SUBWAY IS (FINALLY)", line2="GETTING WHAT THEY DESERVE")

# ---------------- CHAPTER 1: ORIGIN
b("", 'chapter', dur=2.8, num=1, name="THE $1,000 SANDWICH SHOP", years="1965")
b("In the summer of 1965, a seventeen year old named Fred DeLuca needed money for college.", 'card', img='deluca', title="FRED DeLUCA", tags=["AGE 17","1965"])
b("A family friend, a nuclear physicist named Peter Buck, suggested he open a sandwich shop, and loaned him one thousand dollars to do it.", 'equation', items=["$1,000 LOAN","+","1 SANDWICH SHOP"])
b("They opened Pete's Super Submarines in Bridgeport, Connecticut.", 'map_us', title="BRIDGEPORT, CONNECTICUT", hi=["Connecticut"], pin=(-73.2, 41.18), tags=["AUGUST 1965"])
b("The first years were rough, but by 1968 the name was shortened to something simpler. Subway.", 'kinetic', text="1968: IT BECOMES SUBWAY.", hi=["SUBWAY."], kicker="A NEW NAME")
b("Then in 1974, they figured out the move that would change everything. Franchising.", 'video', src='bread.mp4', ss=38, title="1974: FRANCHISING", tags=["WALLINGFORD, CT"])
b("A Subway didn't need a grill, a fryer, or a drive through. Just a counter, some bread, and a few cold toppings. That made it one of the cheapest restaurants in America to open.", 'flow', title="WHY IT SPREAD SO FAST", steps=["NO GRILL","NO FRYER","SMALL SPACE","CHEAP TO OPEN"], bad=None)
b("Owners squeezed Subways into gas stations, malls, hospitals, and even a church.", 'tags_burst', title="SUBWAYS OPENED IN...", items=["GAS STATIONS","MALLS","HOSPITALS","AIRPORTS","WALMARTS","COLLEGES","A CHURCH"])
b("And the brand had the perfect pitch. While everyone else sold greasy burgers, Subway told you to eat fresh.", 'kinetic', text="\"EAT FRESH.\"", hi=["FRESH.\""], kicker="THE SLOGAN")

# ---------------- CHAPTER 2: PEAK
b("", 'chapter', dur=2.8, num=2, name="THE GOLDEN ERA", years="2000 - 2014")
b("In 2000, Subway found the face of its health pitch. A college student named Jared Fogle, who said he lost two hundred and forty five pounds eating Subway sandwiches.", 'mugshot', name="JARED FOGLE", tags=["SUBWAY SPOKESMAN","2000 - 2015"], img=None)
b("He became one of the most famous spokesmen in fast food, appearing in Subway ads for fifteen years.", 'stat', num=15, label="YEARS AS THE FACE OF SUBWAY", sub="2000 - 2015", icon=None)
b("Then in 2008, Subway launched the promotion that defined a generation. The five dollar footlong.", 'price', old=None, new="$5", label="FOOTLONG", sub="2008")
b("The idea came from a franchisee in Miami, and the jingle got stuck in everyone's head. It became one of the most successful promotions in fast food history.", 'kinetic', text="FIVE. FIVE DOLLAR. FOOTLONG.", hi=["FOOTLONG."], kicker="THE JINGLE")
b("By 2011, Subway had more locations than McDonald's, and Fred DeLuca's thousand dollar sandwich shop had become a global empire.", 'stat', num=33749, label="SUBWAY RESTAURANTS", sub="2011  /  MORE THAN McDONALD'S", icon='store')
b("But that growth had a hidden problem. Subway kept opening stores, even when the stores were practically on top of each other.", 'cannibal', title="TOO MANY STORES")

# ---------------- CHAPTER 3: CRACKS
b("", 'chapter', dur=2.8, num=3, name="THE CRACKS", years="2013 - 2015")
b("The first crack was small. In January 2013, a teenager in Australia posted a photo of his Subway footlong next to a tape measure.", 'ruler', title="THE PHOTO THAT WENT VIRAL")
b("It was only eleven inches long.", 'kinetic', text="IT WAS 11 INCHES.", hi=["11","INCHES."], kicker="THE FOOTLONG")
b("The photo went viral, lawsuits followed, and Subway ended up agreeing to measure its bread. But in 2017, a federal appeals court threw out the settlement, calling it utterly worthless.", 'article', site="COURT NEWS", head="Appeals court tosses Subway 'footlong' settlement", body="A federal appeals court rejected the class action deal over 11-inch sandwiches, calling it \"utterly worthless\" to customers.", date="AUG 2017", hl="utterly worthless")
b("Then in 2014, a food blogger pointed out that Subway's bread contained azodicarbonamide, a chemical also used to make yoga mats.", 'label', product="BREAD", lines=["ENRICHED WHEAT FLOUR","WATER","YEAST","SUGAR","SOYBEAN OIL","SALT","AZODICARBONAMIDE","CALCIUM SULFATE"], hi=6)
b("Subway removed it. But the eat fresh image had taken its first real hit.", 'stamp', text="REMOVED", sub="2014", img='subsand')
b("And then came 2015, the worst year in the company's history.", 'kinetic', text="THEN CAME 2015.", hi=["2015."], kicker="THE WORST YEAR")
b("In July, FBI agents raided the Indiana home of Subway's most famous spokesman, Jared Fogle.", 'map_us', title="ZIONSVILLE, INDIANA", hi=["Indiana"], pin=(-86.26, 39.95), tags=["JULY 2015","FBI RAID"])
b("He later pleaded guilty to federal charges involving child sexual abuse material and paying for sex with minors, and was sentenced to more than fifteen years in prison.", 'verdict', verdict="GUILTY", counts="FEDERAL CHARGES", fine="15 YEARS 8 MONTHS", year="NOVEMBER 2015")
b("Subway cut ties immediately. But the face of its brand for fifteen years had become one of the most hated men in America.", 'stamp', text="TIES CUT", sub="SUBWAY  /  2015", img='subsign')
b("Just two months later, in September 2015, founder Fred DeLuca died of leukemia at sixty seven.", 'memorial', name="FRED DeLUCA", sub="1947 - 2015", place="FOUNDER OF SUBWAY", img='deluca')
b("Subway had lost its face and its founder in the same year. And that was exactly when U S sales started falling.", 'linechart', title="THE PEAK", pts=[(2011, 24000), (2013, 25500), (2015, 27103)], peak=2, upto_peak=True)

# ---------------- CHAPTER 4: COLLAPSE
b("", 'chapter', dur=2.8, num=4, name="THE CLOSURES", years="2016 - 2021")
b("Here's the part most customers never saw. The people who actually run Subway restaurants are franchisees, and the deal they get is brutal.", 'card', img='subint', title="THE FRANCHISEES", tags=["SMALL BUSINESS OWNERS"])
b("Subway takes an eight percent royalty on sales, plus four and a half percent for advertising. That's twelve and a half percent of every dollar, before rent, food, or wages.", 'pie', title="FROM EVERY $1 IN SALES", slices=[("ROYALTY", 8.0), ("ADVERTISING", 4.5)], total="12.5%")
b("And because Subway opened so many stores so close together, many owners were fighting each other for the same customers.", 'cannibal', title="STEALING EACH OTHER'S CUSTOMERS")
b("Then headquarters kept pushing deep discount deals like the four ninety nine footlong. Customers loved them. Many franchisees said they were losing money on every sale.", 'price', old="$5", new="$4.99", label="FOOTLONG", sub="FRANCHISEES: \"WE LOSE MONEY\"")
b("The math stopped working, and the stores started disappearing.", 'card', img='substore', title="THE MATH STOPPED WORKING", tags=["THOUSANDS CLOSED"])
b("Subway closed hundreds of U S restaurants in 2016, around nine hundred in 2017, and more than a thousand in 2018.", 'bars', title="NET U.S. CLOSURES", bars=[("2016", 359), ("2017", 909), ("2018", 1108), ("2019", 920)], unit="")
b("By 2021, Subway had about six thousand fewer restaurants in America than at its peak.", 'linechart', title="SUBWAY U.S. LOCATIONS", pts=[(2015, 27103), (2016, 26744), (2017, 25835), (2018, 24722), (2019, 23802), (2020, 22190), (2021, 21147)], peak=0)
b("And while Subway was shrinking, the chains it once laughed at were growing. Chick fil A, Chipotle, and Jersey Mike's were stealing its customers.", 'versus3', title="WHO TOOK SUBWAY'S CUSTOMERS", items=["CHICK-FIL-A","CHIPOTLE","JERSEY MIKE'S"])

# ---------------- CHAPTER 5: SCANDALS
b("", 'chapter', dur=2.8, num=5, name="IS IT EVEN FOOD?", years="2020 - 2021")
b("Then the jokes started writing themselves.", 'kinetic', text="THEN IT GOT WEIRD.", hi=["WEIRD."], kicker="2020")
b("In 2020, Ireland's Supreme Court ruled that Subway's bread had so much sugar that it couldn't legally be considered bread.", 'map_world', title="IRELAND'S SUPREME COURT", hi=["Ireland"], tags=["SEPTEMBER 2020"], extra="\"NOT BREAD\"", pin=(-8.0, 53.3))
b("Under Irish tax law, sugar in bread had to be no more than two percent of the flour's weight. Subway's was around ten percent.", 'compare', title="SUGAR (% OF FLOUR WEIGHT)", bars=[("LEGAL LIMIT FOR 'BREAD'", 2), ("SUBWAY BREAD", 10)], unit="%", hi=1)
b("Then in January 2021, a lawsuit in California claimed that Subway's tuna wasn't really tuna at all.", 'doc', title="LAWSUIT  /  JANUARY 2021", lines=["COURT: FEDERAL, CALIFORNIA","CLAIM: SUBWAY TUNA IS","\"ANYTHING BUT TUNA\"","SUBWAY: \"100% WILD-CAUGHT TUNA\""], stamp="FILED")
b("The New York Times sent sandwiches to a lab, which reported it could not find any amplifiable tuna D N A.", 'article', site="THE NEW YORK TIMES", head="What's Really in a Subway Tuna Sandwich?", body="A lab tested samples from three Los Angeles Subway locations and reported \"no amplifiable tuna DNA was present.\"", date="JUNE 2021", hl="no amplifiable tuna DNA")
b("Experts pointed out that cooked tuna can be hard to test, and the lawsuit eventually fell apart. But the internet had already decided Subway was serving mystery fish.", 'kinetic', text="THE INTERNET HAD ALREADY DECIDED.", hi=["DECIDED."], kicker="THE VERDICT ONLINE")

# ---------------- CHAPTER 6: SELL
b("", 'chapter', dur=2.8, num=6, name="THE SALE", years="2021 - 2024")
b("Subway tried to fight back. In 2021, it launched the eat fresh refresh, the biggest menu overhaul in its history, with new bread, new meats, and new sandwiches.", 'video', src='bread.mp4', ss=665, title="EAT FRESH REFRESH", tags=["2021","20+ MENU CHANGES"])
b("And then, after nearly sixty years as a family owned company, Subway's owners decided to sell.", 'kinetic', text="THEN THE FAMILY SOLD IT.", hi=["SOLD"], kicker="AFTER 58 YEARS")
b("In 2023, Subway agreed to sell itself to Roark Capital, the private equity firm behind Arby's and Dunkin, in a deal reported at around nine and a half billion dollars.", 'stat', num=9.55, prefix="$", suffix="B", label="SOLD TO ROARK CAPITAL", sub="ANNOUNCED AUG 2023  /  CLOSED 2024", icon=None, dec=2)
b("The deal closed in 2024. And the new owners went straight back to the oldest trick in the book. Cheap footlongs.", 'price', old="$5", new="$6.99", label="FOOTLONG DEAL", sub="2024")
b("But this time there was no magic jingle. The five dollar footlong that once felt like a steal now cost nearly seven dollars, and customers kept drifting away.", 'kinetic', text="NO MAGIC THIS TIME.", hi=["NO","MAGIC"], kicker="THE PROBLEM")
b("Today, Subway has around twenty thousand restaurants in America, roughly seven thousand fewer than at its peak, and the closures haven't stopped.", 'linechart', title="SUBWAY U.S. LOCATIONS", pts=[(2015, 27103), (2016, 26744), (2017, 25835), (2018, 24722), (2019, 23802), (2020, 22190), (2021, 21147), (2023, 20133)], peak=0)

# ---------------- OUTRO
b("Subway didn't fall because one scandal hit it. It fell because it grew too fast, squeezed its own owners, and let its promise of eat fresh turn into a punchline.", 'list', items=["IT GREW TOO FAST.","IT SQUEEZED ITS OWNERS.","'EAT FRESH' BECAME A JOKE."])
b("In 1965, a seventeen year old opened a sandwich shop with a thousand dollar loan.", 'card', img='deluca', title="1965", tags=["$1,000"])
b("Sixty years later, the question isn't whether Subway can be the biggest chain in the world again. It's whether anyone still wants to eat there.", 'kinetic', text="DOES ANYONE STILL WANT IT?", hi=["STILL"], kicker="THE REAL QUESTION")
b("So tell me in the comments. When was the last time you ate at Subway, and what did your footlong cost?", 'comment', q="WHEN DID YOU LAST EAT AT SUBWAY?")
b("Subscribe for more stories like this.", 'end')
