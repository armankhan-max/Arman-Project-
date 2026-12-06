"""OBSIDIAN FILES - Episode 01
Title: Israel Told America It Was a Textile Plant. Now Iran Is Getting Ready for Radiation.

Merged angle of two reference files: Dimona (the secret that was never admitted) and
Pickaxe Mountain / iodine tablets (the secret Iran is preparing its people for).
Narration is original writing. Facts follow the reference reporting with attributions kept.

Each beat = (spoken text, shot). The shot says what is on screen while that text is read.
`say` replacements fix pronunciation for the TTS only; on-screen text is unaffected.
"""

SAY = {
    "Kuh-e Kolang Gaz La": "Kooh-eh Kolang Gaz Lah",
    "Kolang": "Kolang",
    "NUMEC": "New-mek",
    "HRANA": "Hrana",
    "krytrons": "kry-trons",
    "krytron": "kry-tron",
    "B61-12": "B sixty-one, twelve",
    "F-15E": "F fifteen E",
    "B-2": "B two",
    "U-2": "U two",
    "0.3 kilotons": "zero point three kilotons",
    "IAEA": "I A E A",
    "Scheersberg A": "Sheersberg A",
    "Mojtaba": "Moj-tah-ba",
    "Vanunu": "Vah-noo-noo",
    "Bentov": "Ben-tov",
    "Eisenkot": "Eye-zen-kot",
    "Milchan": "Mil-khan",
    "Eshkol": "Esh-kol",
    "Natanz": "Nah-tanz",
    "Fordow": "For-doe",
    "Bushehr": "Boo-shehr",
    "Qeshm": "Keshm",
    "Minab": "Mee-nahb",
    "Kashan": "Kah-shahn",
    "Hormuz": "Hor-mooz",
    "Zimmt": "Zimt",
    "Kristensen": "Kristensen",
    "Ben-Gurion": "Ben Goo-ree-on",
    "Dimona": "Dee-mona",
    "Negev": "Neg-ev",
    "PLUMBAT": "plum-bat",
    "Scheersberg": "Sheersberg",
    "Isfahan": "Isfa-hahn",
    "1960s": "nineteen sixties",
    "1,600": "sixteen hundred",
    "Kissinger": "Kissinger",
    "Khamenei": "Khah-meh-nay",
    "NPT": "N P T",
    "FAS": "F A S",
    "Brent": "Brent",
    "Hersh": "Hersh",
    "Apollo": "Apollo",
    "Eitan": "Ay-tahn",
}

# ---------------------------------------------------------------- shot helpers
def S(bg, *fg, tag=None, date=None, push=1.0):
    return dict(bg=bg, fg=list(fg), tag=tag, date=date, push=push)


def H(*lines, sub=None, pos="bl", size=96):
    return dict(k="head", lines=list(lines), sub=sub, pos=pos, size=size)


def STAT(label, num, unit="", note=""):
    return dict(k="stat", label=label, num=num, unit=unit, note=note)


def Q(text, hl=(), src=""):
    return dict(k="quote", text=text, hl=list(hl), src=src)


def TL(*items, title=None):
    return dict(k="timeline", items=list(items), title=title)


def L(*items, title=None, pos="bl"):
    return dict(k="list", items=list(items), title=title, pos=pos)


def CH(num, title):
    return dict(k="chapter", num=num, title=title)


def DOC(head, lines, stamp=None, hl=None):
    return dict(k="doc", head=head, lines=list(lines), stamp=stamp, hl=hl)


def CMP(lt, litems, rt, ritems):
    return dict(k="compare", lt=lt, litems=list(litems), rt=rt, ritems=list(ritems))


def MAP(view, hl=(), marks=(), routes=(), rings=(), flash=None):
    return "map", dict(view=view, hl=list(hl), marks=list(marks), routes=list(routes), rings=list(rings), flash=flash)


def K(kind, **kw):
    d = dict(k=kind)
    d.update(kw)
    return d


SAT_TAG = "REAL · SENTINEL-2 CLOUDLESS (2016) · EOX / COPERNICUS"
NIGHT_TAG = "REAL · NASA BLACK MARBLE · NIGHT LIGHTS"
RECON = "RECONSTRUCTION"
ILLU = "ILLUSTRATIVE"

SATMAPS = {"natanz": (33.3, 51.7, 9, "map_natanz")}  # satellite-based map views

TITLE = "Israel Told America It Was a Textile Plant. Now Iran Is Getting Ready for Radiation."

DESCRIPTION_INTRO = (
    "In 1960, an Israeli official in a helicopter told the US ambassador that the construction site below "
    "was a textile plant. 66 years later, Iran is handing out iodine tablets near its own nuclear mountain. "
    "Two countries, two holes in the ground: what the record says, where it stops, and what nobody has ever proven."
)
TAGS = ["Dimona", "Israel nuclear program", "Iran", "Pickaxe Mountain", "Natanz", "iodine tablets", "nuclear",
        "Vanunu", "Kennedy Dimona", "NUMEC", "Plumbat affair", "Vela incident", "B61-12", "Strait of Hormuz",
        "Iran war 2026", "documentary", "declassified", "Obsidian Files"]
HASHTAGS = ["Iran", "Israel", "Dimona", "Documentary"]
SOURCES = [
    "Avner Cohen & William Burr / National Security Archive: declassified Dimona documents and inspection reports",
    "Seymour Hersh, The Samson Option (fake control room account)",
    "The Sunday Times (London), 5 Oct 1986 (Vanunu account)",
    "The New Yorker (the presidential letters, as reported)",
    "Associated Press, 2025 (new construction at Dimona, seven outside experts)",
    "Federation of American Scientists / SIPRI (warhead estimates; B61-12 figures; Kristensen estimate)",
    "Bulletin of the Atomic Scientists (Baneberry release figure, Stephen Schwartz)",
    "National Academies of Sciences, 2005 (earth-penetrating weapons cannot be contained)",
    "The Times (London), Nov 2026 (iodine distribution, one unnamed official)",
    "Institute for Science and International Security, Oct 2026 (Pickaxe Mountain assessment)",
    "HRANA (casualties in Iran); Pentagon figures as of end of October 2026",
    "US CDC guidance on potassium iodide",
]

# kind "pause" beats are silent holds (seconds) used for chapter cards and title.
BEATS = [
    # ------------------------------------------------------------------ COLD OPEN
    ("These are iodine tablets. In early November, an official in Iran's health ministry told The Times of London they were being handed out near the country's nuclear sites.",
     S("render:tablets", H("HANDED OUT NEAR", "IRAN'S NUCLEAR SITES", size=84), tag="RECONSTRUCTION · REPORTED BY THE TIMES (LONDON), NOV 2026")),
    ("A few days earlier, Iranian state media had published a film teaching families how to live through a nuclear explosion. Get inside. Stay inside. Wait at least a day.",
     S("render:city_night", L("GET INSIDE", "STAY INSIDE", "AT LEAST 24 HOURS", title="STATE MEDIA SURVIVAL FILM · OCT 2026"), tag=RECON)),
    ("Those tablets block one thing. Radioactive iodine. And it's made in only two places. Inside a nuclear reactor. Or in a nuclear explosion.",
     S("render:tablets_macro", H("THEY STOP ONE THING", sub="RADIOACTIVE IODINE"), tag=RECON)),
    ("Now go roughly 1,600 kilometers west, to a fenced patch of the Negev Desert with a silver dome in the middle of it.",
     S(MAP("mideast", hl=["ISR", "IRN"], marks=[("NATANZ", 51.73, 33.72, "o"), ("DIMONA", 35.14, 31.00, "r")],
           routes=[([(51.73, 33.72), (35.14, 31.00)], "~1,600 KM")]), tag="MAP")),
    ("In March, two Iranian ballistic missiles got through Israel's air defenses and hit the towns beside it, Dimona and Arad. About 180 people were wounded.",
     S("sat:arad", STAT("WOUNDED IN DIMONA AND ARAD", "180", "", "Two Iranian ballistic missiles got through."), tag=SAT_TAG, date="21 MAR 2026")),
    ("Within hours, the UN's nuclear watchdog issued a statement. It wasn't about the towns. It was about the dome. No indication of damage. No abnormal radiation.",
     S("sat:dimona", Q("No indication of damage. No abnormal radiation.", hl=["No abnormal radiation."], src="UN NUCLEAR WATCHDOG (IAEA) · MARCH 2026 · PARAPHRASED"), tag=SAT_TAG)),
    ("In 1960, an Israeli official flying over that same spot in a helicopter told the American ambassador what was being built down there. A textile plant.",
     S("render:dome_dusk", H("A TEXTILE PLANT", size=120), tag=RECON, date="1960")),
    ("So, two countries. Two holes in the ground. One spent sixty years making sure nobody could prove what was underneath. The other is teaching its people to survive whatever might land on top.",
     S("dark", CMP("DIMONA · ISRAEL", ["Built from 1958", "Never confirmed", "No inspectors since 1969"],
                   "PICKAXE MOUNTAIN · IRAN", ["Tunneling since ~2020", "Never inspected", "Iodine & survival films"]))),
    ("This is the story of both, one level at a time. What the record says, where it stops, and what has never been proven. What you make of it is up to you.",
     S("render:corridor", H("ONE LEVEL", "AT A TIME", size=110), tag=RECON)),
    (3.6, S("render:corridor", K("title"), tag=None)),

    # ------------------------------------------------------------------ FILE 01
    (3.0, S("render:corridor", CH("FILE 01", "THE TEXTILE PLANT"))),
    ("It begins with a war that went wrong. In 1956, Israel, France and Britain moved against Egypt over the Suez Canal. Within days, Washington and Moscow forced all three to stand down.",
     S(MAP("med", hl=["EGY"], marks=[("SUEZ CANAL", 32.35, 30.6, "r"), ("ISRAEL", 34.9, 31.4, "o"), ("FRANCE", 2.3, 46.6, "o"), ("BRITAIN", -1.5, 52.5, "o")]), tag="MAP", date="1956")),
    ("France walked away feeling it owed Israel. A year later, the two countries signed a secret nuclear agreement. France would help build a reactor in the Negev.",
     S(MAP("med", hl=["FRA", "ISR"], marks=[("FRANCE", 2.3, 46.6, "o"), ("NEGEV", 35.0, 30.9, "r")],
           routes=[([(2.3, 46.6), (5.4, 43.3), (20.0, 35.0), (35.0, 30.9)], "SECRET AGREEMENT")]), tag="MAP", date="1957")),
    ("Historians say there were also plans for something deep underground. Something nobody wrote down.",
     S("render:schematic_ghost", H("NEVER PUT", "ON PAPER"), tag="SCHEMATIC · ILLUSTRATIVE")),
    ("Construction began in 1958. By one account, the reactor tank crossed French customs declared as equipment for a desalination plant, headed for Latin America.",
     S("paper", DOC("CUSTOMS DECLARATION · 1958", ["CONSIGNMENT: PRESSURE VESSEL, STEEL", "DECLARED USE: DESALINATION PLANT", "DESTINATION: LATIN AMERICA", "ORIGIN: FRANCE"], stamp="CLEARED", hl=1),
       tag="RECREATED · BASED ON A PUBLISHED ACCOUNT")),
    ("The Americans were slow to notice. A former CIA photo analyst later said U-2 pictures of the dig were shown to President Eisenhower in 1958, and nobody reacted. That's his account. No document confirms it.",
     S("sat:dimona_bw", H("U-2 PHOTOS · 1958", sub="HIS ACCOUNT · NO DOCUMENT CONFIRMS IT"), tag=SAT_TAG + " · DESATURATED")),
    ("In June 1959, the US embassy in Oslo reported that Norway would send Israel twenty tons of heavy water, exactly what a reactor like this runs on. That message got lost in the government for a year and a half.",
     S(MAP("europe", hl=["NOR", "ISR"], marks=[("NORWAY", 10.7, 59.9, "o"), ("ISRAEL", 35.0, 31.0, "r")],
           routes=[([(10.7, 59.9), (4.0, 51.0), (-9.5, 43.0), (-6.0, 36.0), (12.0, 37.0), (35.0, 31.0)], "20 TONS OF HEAVY WATER")]), tag="MAP", date="JUN 1959")),
    ("Then came the helicopter. 1960. The American ambassador, Ogden Reid, is flying over the Negev with an Israeli official named Addy Cohen. Below them, a huge construction site. Cohen says it's a textile plant.",
     S("sat:dimona_wide", H("OGDEN REID", sub="US AMBASSADOR · OVER THE NEGEV"), tag=SAT_TAG, date="1960")),
    ("Years later, Cohen admitted he made it up on the spot. It was not planned, he said. But it stuck.",
     S("dark", Q("It was not planned … but it stuck.", hl=["but it stuck."], src="ADDY COHEN · LATER INTERVIEW · PARAPHRASED"))),
    ("Not for long. On the 8th of December 1960, the CIA gave the White House its verdict. A reactor complex near Beersheba, and plutonium production for weapons was at least one major purpose.",
     S("paper", DOC("POST-MORTEM ON SNIE 100-8-60 · CIA", ["SUBJECT: ISRAELI NUCLEAR REACTOR COMPLEX", "LOCATION: NEAR BEERSHEBA", "…PLUTONIUM PRODUCTION FOR WEAPONS", "IS AT LEAST ONE MAJOR PURPOSE"], stamp="SECRET", hl=2),
       tag="RECREATED · WORDING FROM DECLASSIFIED ESTIMATE", date="8 DEC 1960")),
    ("The story changed. Now it was a metallurgical research installation.",
     S("render:dome_dusk2", H("“METALLURGICAL", "RESEARCH INSTALLATION”", size=80), tag=RECON)),
    ("On the 21st of December, Prime Minister Ben-Gurion finally acknowledged the place in parliament. A research reactor, he said, for industry, agriculture, health and science.",
     S("dark", Q("A research reactor … for industry, agriculture, health and science.", hl=["research reactor"], src="PRIME MINISTER BEN-GURION · KNESSET · 21 DEC 1960"))),
    ("The State Department complained of a clearly apparent lack of candor. That's level one. The part they were eventually willing to show you.",
     S("render:dome_dusk", H("LEVEL 1", sub="THE PART THEY ADMITTED", size=120), tag=RECON)),

    # ------------------------------------------------------------------ FILE 02
    (3.0, S("render:corridor", CH("FILE 02", "THE SHOPPING LIST"))),
    ("But a reactor is hungry, and you can't just buy what it eats. Uranium is tracked, and counted. So, three stories. Israel has never said what they add up to.",
     S("dark", L("A SHIP", "A TOWN IN PENNSYLVANIA", "A MOVIE PRODUCER", title="THREE STORIES · NEVER CONFIRMED"))),
    ("Story one is a ship. November 1968. Two hundred tons of uranium ore are loaded onto a freighter in Antwerp, in drums marked PLUMBAT, a dull word for a lead product. On paper, it's headed for a paint company in Italy.",
     S("sat:antwerp", STAT("URANIUM ORE · DRUMS MARKED “PLUMBAT”", "200", "TONS", "Port of Antwerp. On paper: bound for an Italian paint company."), tag=SAT_TAG, date="NOV 1968")),
    ("The ship, the Scheersberg A, had just been bought by a Liberian company that barely existed. It sailed for Genoa on the 17th of November. It never got there.",
     S(MAP("med", marks=[("ANTWERP", 4.4, 51.2, "o"), ("GENOA", 8.9, 44.4, "x")],
           routes=[([(4.4, 51.2), (-2.0, 49.5), (-9.8, 43.0), (-9.6, 37.0), (-5.6, 36.0), (2.0, 37.5), (8.0, 40.0), (8.9, 44.2)], "17 NOV 1968 · BOUND FOR GENOA")]), tag="MAP", date="NOV 1968")),
    ("Weeks later, it turned up in a port in Turkey. A different crew. No cargo. Pages missing from the log.",
     S("render:drums", L("A DIFFERENT CREW", "NO CARGO", "PAGES MISSING FROM THE LOG", title="WEEKS LATER · TURKEY"), tag=RECON)),
    ("The story that came out nine years later: the drums were moved at night, east of Crete, onto an Israeli ship. Israel said nothing at first. Then it denied it.",
     S(MAP("med", marks=[("CRETE", 24.9, 35.2, "o"), ("TRANSFER AT SEA?", 27.6, 34.4, "r"), ("ISRAEL", 34.9, 32.0, "o")],
           routes=[([(27.6, 34.4), (31.0, 33.3), (34.6, 32.2)], "")]), tag="MAP · ALLEGED ROUTE · REPORTED 1977")),
    ("Story two. Apollo, a small town outside Pittsburgh. In the 1960s, a company there called NUMEC processed highly enriched uranium. Bomb-grade.",
     S("sat:apollo", H("APOLLO, PENNSYLVANIA", sub="NUMEC · HIGHLY ENRICHED URANIUM"), tag=SAT_TAG)),
    ("In 1965, federal auditors came up short. More than two hundred pounds, unexplained. And the total kept growing.",
     S("sat:apollo", STAT("HIGHLY ENRICHED URANIUM · UNACCOUNTED FOR", "200+", "LBS", "Federal audit, 1965. The figure kept growing."), tag=SAT_TAG, date="1965")),
    ("In 1968, the CIA director asked the Attorney General to investigate the company's president, Zalman Shapiro, and in particular, the nature and extent of his relationship with the government of Israel.",
     S("dark", Q("…the nature and extent of his relationship with the government of Israel.", hl=["government of Israel."], src="CIA DIRECTOR TO THE ATTORNEY GENERAL · 1968"))),
    ("That September, four Israelis toured the plant. One was listed as a chemist. Rafi Eitan. Years later, he was exposed as the handler of Jonathan Pollard, the American who spied for Israel.",
     S("render:corridor_dim", H("RAFI EITAN", sub="LISTED AS A CHEMIST"), tag=RECON, date="10 SEP 1968")),
    ("Now, the other side. The FBI dropped its investigation in 1969. Shapiro was never charged, and denied it until he died. A national security adviser wrote there was no evidence to prove a diversion.",
     S("dark", L("NEVER CHARGED", "DENIED IT UNTIL HIS DEATH", "“NO EVIDENCE TO PROVE A DIVERSION”", title="THE OTHER SIDE"))),
    ("Agencies under four presidents looked at it. None of them ever fully accounted for that uranium.",
     S("dark", STAT("PRESIDENTS WHOSE AGENCIES LOOKED", "4", "", "None ever fully accounted for the uranium."))),
    ("Story three goes through Hollywood. In 1985, a California engineer was indicted for shipping about 800 krytrons to Israel without a license. A krytron is an ultra-fast switch. One possible use: triggering a nuclear weapon.",
     S("render:krytron", STAT("KRYTRONS · SHIPPED WITHOUT A LICENSE", "800", "", "High-speed switches. One possible use: a nuclear trigger."), tag=RECON, date="1985")),
    ("He ran for sixteen years, until he was caught in Spain. Israel returned most of the switches, and said they were never meant for weapons.",
     S("dark", L("16 YEARS ON THE RUN", "CAUGHT IN SPAIN · PLEADED GUILTY", "MOST SWITCHES RETURNED", title="THE ENGINEER"))),
    ("The company that received them was reported to belong to Arnon Milchan, the producer behind Pretty Woman and Fight Club. In 2013, he confirmed on Israeli television that he'd worked for Israeli intelligence for years. I did it for my country, he said.",
     S("dark", Q("I did it for my country, and I'm proud of it.", hl=["for my country"], src="ARNON MILCHAN · ISRAELI TELEVISION · 2013"))),
    ("A ship. A town. A movie producer. None of it was ever proven in court. Either way, somebody still had to get it all past the Americans.",
     S("dark", L("A SHIP — NEVER PROVEN", "A TOWN — NEVER PROVEN", "A PRODUCER — NEVER PROVEN", title="LEVEL 2"))),

    # ------------------------------------------------------------------ FILE 03
    (3.0, S("render:corridor", CH("FILE 03", "THE GUIDED TOUR"))),
    ("John F. Kennedy took the spread of nuclear weapons personally, and pushed harder on this place than any president since. The first American visit came in May 1961. They were told it was for training, for nuclear power someday. They found nothing alarming.",
     S("render:dome_dusk2", H("FIRST US VISIT", sub="“TRAINING FOR NUCLEAR POWER, SOMEDAY”"), tag=RECON, date="MAY 1961")),
    ("Kennedy wanted real access. On the 15th of June 1963, he sent Ben-Gurion his toughest letter yet. Visits twice a year, or America's commitment to Israel could be seriously jeopardized.",
     S("paper", DOC("THE WHITE HOUSE · 15 JUNE 1963", ["DEAR MR. PRIME MINISTER,", "…VISITS TWICE A YEAR…", "…THIS GOVERNMENT'S COMMITMENT TO AND SUPPORT", "OF ISRAEL COULD BE SERIOUSLY JEOPARDIZED."], hl=3), tag="RECREATED · WORDING FROM THE DECLASSIFIED LETTER")),
    ("The next day, before the letter could be delivered, Ben-Gurion announced he was resigning. He never received it.",
     S("dark", TL(("15 JUN 1963", "KENNEDY'S LETTER SENT"), ("16 JUN 1963", "BEN-GURION RESIGNS"), ("—", "LETTER NEVER RECEIVED"), title="1963"))),
    ("Kennedy sent the same message to the new prime minister, Levi Eshkol, who agreed to a visit. Three months later, Kennedy was killed in Dallas. People online connect those two things. Nothing in the declassified record does.",
     S("dark", TL(("JUL 1963", "SAME DEMAND TO ESHKOL"), ("AUG 1963", "ESHKOL AGREES"), ("22 NOV 1963", "KENNEDY KILLED IN DALLAS"), title="NO LINK IN THE DECLASSIFIED RECORD"))),
    ("So the inspections happened under Lyndon Johnson. And this is where it gets strange. Weeks of notice. Short visits. In 1964, one day. About eleven hours.",
     S("render:dome_night", STAT("LENGTH OF THE 1964 INSPECTION", "~11", "HOURS", "Weeks of notice. One day on site."), tag=RECON, date="1964")),
    ("According to the journalist Seymour Hersh, they were walking through a set. A fake control room, with false panels and gauges showing the reactor running at exactly the power Israel claimed.",
     S("render:control_room", H("A FAKE CONTROL ROOM", sub="AS REPORTED BY SEYMOUR HERSH"), tag=RECON)),
    ("Technicians rehearsed in it. Others report the elevators leading down were bricked over.",
     S("render:bricks", H("ELEVATORS", "BRICKED OVER", sub="AS REPORTED"), tag=RECON)),
    ("The Americans wrote down what they were shown. 1964, all significant facilities inspected. 1965, no near-term possibility of a weapons program. April 1967, no reprocessing plant in existence, or under construction.",
     S("dark", TL(("1964", "“ALL SIGNIFICANT FACILITIES”"), ("1965", "“NO NEAR-TERM POSSIBILITY”"), ("APR 1967", "“NO REPROCESSING PLANT”"), title="WHAT THE INSPECTORS WROTE"))),
    ("About a month later, with war coming, Israel secretly assembled two or three nuclear devices. That's according to historians Avner Cohen and William Burr.",
     S("render:schematic_ghost", STAT("NUCLEAR DEVICES · SECRETLY ASSEMBLED", "2–3", "", "Per historians Avner Cohen and William Burr."), tag="SCHEMATIC · ILLUSTRATIVE", date="MAY 1967")),
    ("A retired Israeli general later described a plan to set one off on a mountaintop in the Sinai, as a warning. The war ended in six days, and it never happened. It has never been officially confirmed.",
     S(MAP("sinai", hl=["EGY"], marks=[("SINAI", 33.9, 29.5, "r"), ("DIMONA", 35.14, 31.0, "o")]), tag="MAP · UNCONFIRMED ACCOUNT", date="JUN 1967")),
    ("So, were the inspectors fooled? Clearly. But the historians who published these files titled one collection Duplicity and Self-Deception. That second word is the one to sit with. How badly did anyone want to find it?",
     S("render:corridor_dim", H("DUPLICITY", "AND SELF-DECEPTION", size=104), tag="TITLE OF A DECLASSIFIED DOCUMENT COLLECTION")),
    ("Quick one. Most people watching files like this aren't subscribed. If this is worth your time, subscribing is free. It's how the next file finds you. Next level down is where the Americans stopped asking.",
     S("dark", K("subscribe"))),

    # ------------------------------------------------------------------ FILE 04
    (3.0, S("render:corridor", CH("FILE 04", "THE AGREEMENT NOBODY WROTE DOWN"))),
    ("By 1968, the CIA was convinced Israel had the bomb. That year, the Non-Proliferation Treaty opened for signatures. Israel didn't sign. It still hasn't.",
     S("dark", STAT("NON-PROLIFERATION TREATY · OPENED 1968", "0", "SIGNATURES", "From Israel. Then or since."))),
    ("On the 26th of September 1969, Richard Nixon and Golda Meir met alone at the White House. There is no record of what they said.",
     S("sat:washington", H("NIXON & MEIR", sub="ONE-ON-ONE · NO RECORD"), tag=SAT_TAG, date="26 SEP 1969")),
    ("What historians piece together is an understanding. Israel doesn't test, and doesn't announce. America stops the visits, and stops pressing Israel to sign.",
     S("dark", CMP("ISRAEL", ["No test", "No announcement"], "UNITED STATES", ["No more visits", "No pressure to sign"]))),
    ("A draft memo from Kissinger had warned that public knowledge is almost as dangerous as possession itself. The inspections ended that year. They've never come back.",
     S("dark", Q("Public knowledge is almost as dangerous as possession itself.", hl=["almost as dangerous"], src="DRAFT MEMO · KISSINGER TO NIXON · 1969"))),
    ("In 1974, a top-secret US estimate said it plainly. Israel already has produced nuclear weapons. In 1978, the CIA released that page by mistake.",
     S("paper", DOC("SPECIAL NATIONAL INTELLIGENCE ESTIMATE · 1974", ["PROSPECTS FOR FURTHER PROLIFERATION", "OF NUCLEAR WEAPONS", "WE BELIEVE THAT ISRAEL ALREADY HAS", "PRODUCED NUCLEAR WEAPONS."], stamp="TOP SECRET", hl=3), tag="RECREATED · RELEASED IN ERROR 1978")),
    ("Israel's line: it will not be the first to introduce nuclear weapons into the Middle East. But what does introduce mean? To Israel, a test or an announcement. To one American negotiator, having the parts. Both definitions survived.",
     S("dark", CMP("“INTRODUCE” · ISRAEL", ["A test", "A public announcement"], "“INTRODUCE” · USA", ["Having the parts", "of a weapon"]))),
    ("Then, the 22nd of September 1979. An American satellite called Vela, built to catch secret nuclear tests, recorded a double flash over the ocean between South Africa and Antarctica.",
     S(MAP("south_ocean", hl=["ZAF"], marks=[("SOUTH AFRICA", 24.0, -30.5, "o"), ("DOUBLE FLASH", 40.0, -47.0, "r")], flash=(40.0, -47.0)), tag="MAP · APPROXIMATE AREA", date="22 SEP 1979")),
    ("Vela satellites had recorded forty-one double flashes before that night. Every single one had been a nuclear test.",
     S("dark", STAT("EARLIER VELA DOUBLE FLASHES", "41", "", "Every one of them was a nuclear test."))),
    ("A White House panel said it was probably a tiny meteor hitting the satellite. But five months later, Jimmy Carter wrote in his diary of a growing belief among his scientists that the Israelis did indeed conduct a nuclear test.",
     S("dark", Q("We have a growing belief among our scientists that the Israelis did indeed conduct a nuclear test explosion…", hl=["did indeed conduct"], src="PRESIDENT JIMMY CARTER · DIARY · FEB 1980"))),
    ("Decades later, researchers found radioactive iodine in the thyroids of Australian sheep, consistent with a blast on that date. Remember that substance. It comes back. No country has ever claimed that flash.",
     S("dark", H("RADIOACTIVE IODINE", sub="FOUND IN AUSTRALIAN SHEEP THYROIDS", size=96))),
    ("So why would a president write that, and never say it in public? Critics point to a 1976 law restricting aid to countries that acquire this technology outside inspections, unless a president signs a waiver.",
     S("sat:washington", H("THE SYMINGTON AMENDMENT · 1976", sub="RESTRICTS AID · UNLESS WAIVED", size=72), tag=SAT_TAG)),
    ("And according to The New Yorker, there's a letter. Bill Clinton, 1998. George W. Bush. Barack Obama. And in 2017, Donald Trump.",
     S("sat:washington", L("CLINTON · 1998", "BUSH", "OBAMA", "TRUMP · 2017", title="THE LETTER · AS REPORTED BY THE NEW YORKER"), tag=SAT_TAG)),
    ("The reported effect: no pressure on Israel, as long as it doesn't talk. So everybody had a reason to keep quiet. Then one man didn't.",
     S("render:machon2", H("EVERYONE HAD A REASON", "TO KEEP QUIET"), tag=RECON)),

    # ------------------------------------------------------------------ FILE 05
    (3.0, S("render:corridor", CH("FILE 05", "THE MAN WITH THE CAMERA"))),
    ("Mordechai Vanunu started at Dimona in 1977, as a technician in the building with no windows. For almost nine years, he rode its elevators down.",
     S("render:machon2", H("MORDECHAI VANUNU", sub="TECHNICIAN & SHIFT MANAGER"), tag=RECON, date="1977")),
    ("In 1985, he brought a camera to work. Fifty-seven photographs. The control room. The machinery. Models of bomb parts. Then he quit, and drifted until he was washing dishes in Sydney.",
     S("render:schematic_ghost", STAT("PHOTOGRAPHS INSIDE THE BUILDING", "57", "", "The control room, the machinery, models of bomb parts."), tag="SCHEMATIC · ILLUSTRATIVE", date="1985")),
    ("His story reached the Sunday Times in London. In September 1986, they flew him over, had experts check his photographs, and listened to what he said was under that building.",
     S(MAP("world", marks=[("SYDNEY", 151.2, -33.9, "o"), ("LONDON", -0.1, 51.5, "r")],
           routes=[([(151.2, -33.9), (103.8, 1.3), (55.3, 25.2), (-0.1, 51.5)], "SEP 1986")]), tag="MAP", date="SEP 1986")),
    ("Six levels below ground, reached by elevators. A production hall running through the top four, separating plutonium.",
     S("render:schematic_hall", H("SIX LEVELS", sub="PRODUCTION HALL · TOP FOUR"), tag="SCHEMATIC · FROM THE PUBLISHED ACCOUNT")),
    ("Below that, a level where the metal was shaped into weapon parts. Still the most detailed inside account ever made public. And exactly what the American teams never found.",
     S("render:schematic_parts", H("WEAPON PARTS", sub="HIS ACCOUNT"), tag="SCHEMATIC · FROM THE PUBLISHED ACCOUNT")),
    ("But Vanunu was alone in London, and nervous. He met an American tourist who called herself Cindy. She suggested a trip to Rome. Her sister had an apartment there.",
     S("sat:london", H("“CINDY”", sub="AN AMERICAN TOURIST, SHE SAID", size=110), tag=SAT_TAG)),
    ("On the 30th of September, they flew out on British Airways flight 504. He walked into the apartment, and three men grabbed him. Her real name was Cheryl Bentov. She worked for Mossad.",
     S(MAP("europe_s", marks=[("LONDON", -0.1, 51.5, "o"), ("ROME", 12.5, 41.9, "r")],
           routes=[([(-0.1, 51.5), (4.0, 48.0), (12.5, 41.9)], "BA 504")]), tag="MAP", date="30 SEP 1986")),
    ("He was drugged and put on a ship. Five days later, the Sunday Times published anyway. For more than a month, nobody knew where he was.",
     S("dark", TL(("30 SEP", "TAKEN IN ROME"), ("5 OCT", "THE STORY RUNS"), ("NOV 1986", "ISRAEL ADMITS IT HAS HIM"), title="1986"))),
    ("His trial was secret. He was driven to court in a closed van. So one day, he pressed his palm to the window. On it, he'd written that he had been hijacked in Rome, with the date and the flight number.",
     S("dark", K("hand", lines=["Vanunu M", "was hijacked", "in Rome ITL", "30.9.86  21:00", "came to Rome", "by BA fly 504"]), tag="HIS WORDS · THE WRITING HERE IS RECREATED")),
    ("He got eighteen years for treason and espionage, and served all of them, more than eleven in solitary. He still isn't allowed to leave the country.",
     S("render:bricks", L("18 YEARS", "11+ IN SOLITARY", "STILL BARRED FROM LEAVING", pos="bl"), tag=RECON)),
    ("To an Israeli court, he's a traitor. To others, the one person who told the truth. Either way, his is the only real picture of the bottom floors. And it's forty years old.",
     S("render:machon2", H("TO A COURT, A TRAITOR", "TO OTHERS, THE ONE WHO TOLD", size=72), tag=RECON)),

    # ------------------------------------------------------------------ FILE 06
    (3.0, S("render:corridor", CH("FILE 06", "THE BOTTOM FLOOR"))),
    ("So what's down there today? Nobody outside knows. The most cited estimate, from the Federation of American Scientists and SIPRI, is about ninety warheads.",
     S("render:schematic_bottom", STAT("ESTIMATES · THERE IS NO OFFICIAL COUNT", "~90", "WARHEADS", "Federation of American Scientists · SIPRI"), tag="SCHEMATIC · ILLUSTRATIVE")),
    ("There's no official count, because officially, there's nothing to count. No treaty. No inspectors.",
     S("sat:dimona", H("OFFICIALLY,", "NOTHING TO COUNT"), tag=SAT_TAG)),
    ("But you can see it from space. Since around 2018, a very large hole has been dug right beside the sixty-year-old reactor. This image is from before the digging began.",
     S("sat:dimona_close", H("SINCE ~2018", sub="A NEW EXCAVATION BESIDE THE REACTOR"), tag=SAT_TAG + " · BEFORE THE EXCAVATION")),
    ("In 2025, the Associated Press showed new images to seven outside experts. A multi-story structure is rising in that pit. All seven tied it to the weapons program. Israel declined to comment.",
     S("sat:dimona_close", STAT("OUTSIDE EXPERTS · ASSOCIATED PRESS · 2025", "7 / 7", "", "All tied the new construction to the weapons program."), tag=SAT_TAG)),
    ("That's one hole in the ground. Now go 1,600 kilometers east, to the other one.",
     S(MAP("mideast", hl=["IRN", "ISR"], marks=[("DIMONA", 35.14, 31.0, "o"), ("PICKAXE MOUNTAIN", 51.73, 33.66, "r")],
           routes=[([(35.14, 31.0), (51.73, 33.66)], "~1,600 KM")]), tag="MAP")),

    # ------------------------------------------------------------------ FILE 07
    (3.0, S("render:corridor", CH("FILE 07", "TALKS ON FRIDAY, WAR ON SATURDAY"))),
    ("Start with June 2025. Israel strikes Iran's nuclear sites. Nine days in, seven American B-2 bombers drop fourteen of America's heaviest conventional bombs on Fordow and Natanz. Twelve days of war. Then a ceasefire.",
     S(MAP("iran", hl=["IRN"], marks=[("FORDOW", 51.0, 34.88, "r"), ("NATANZ", 51.73, 33.72, "r"), ("TEHRAN", 51.39, 35.69, "o"), ("ISFAHAN", 51.67, 32.65, "o")]), tag="MAP", date="JUN 2025")),
    ("But something went missing. About four hundred and forty kilograms of uranium enriched to sixty percent. By the IAEA's yardstick, enough for about ten weapons, if enriched further. Inspectors last saw it on the 10th of June 2025.",
     S("sat:isfahan", STAT("URANIUM ENRICHED TO 60%", "440", "KG", "Last seen by inspectors: 10 June 2025."), tag=SAT_TAG + " · ISFAHAN")),
    ("Then Iran turned on itself. In December, the currency collapsed. People filled the streets. In January, the internet was cut for more than two weeks. American warships started to move.",
     S("night:iran", TL(("DEC 2025", "CURRENCY COLLAPSES"), ("JAN 2026", "INTERNET CUT 2+ WEEKS"), ("JAN 2026", "US WARSHIPS MOVE"), title="IRAN TURNS INWARD"), tag=NIGHT_TAG)),
    ("Then, in February, peace talks in Geneva. On Thursday the 26th, Oman announced significant progress. On Friday, it said Iran would cut its stockpile to the lowest level possible. On Saturday morning, the bombs fell.",
     S("dark", TL(("THU 26 FEB", "“SIGNIFICANT PROGRESS”"), ("FRI 27 FEB", "STOCKPILE TO “THE LOWEST LEVEL POSSIBLE”"), ("SAT 28 FEB", "THE STRIKES BEGIN"), title="FEBRUARY 2026"))),
    ("Hundreds of American and Israeli strikes. One hit a compound in central Tehran. Inside was Ali Khamenei, Supreme Leader for thirty-six years. By the next morning, state media confirmed he was dead.",
     S("sat:tehran", H("ALI KHAMENEI", sub="SUPREME LEADER FOR 36 YEARS"), tag=SAT_TAG + " · CENTRAL TEHRAN")),
    ("That same morning, a girls' school in Minab was hit. Around one hundred and seventy people were killed, most of them children. The New York Times pointed to an American strike on a nearby base. The Pentagon has not published its findings.",
     S("sat:minab", STAT("KILLED AT A GIRLS' SCHOOL IN MINAB", "~170", "", "Most of them children."), tag=SAT_TAG)),
    ("Eight days later, Iran had a new Supreme Leader. His son, Mojtaba Khamenei, hurt in the same strike. How badly is still disputed.",
     S("night:tehran", H("MOJTABA KHAMENEI", sub="CHOSEN 8 MARCH 2026"), tag=NIGHT_TAG)),
    ("In more than eight months, he has not made a single public appearance. His orders arrive as written statements, read by others. One, in late October: be ready, and respond without geographic limits.",
     S("dark", STAT("PUBLIC APPEARANCES", "0", "", "In more than eight months of war."))),
    ("And his strongest weapon isn't a missile. It's water. Before the war, about twenty million barrels of oil a day went through the Strait of Hormuz. A fifth of the world's oil. From the first days, shipping stalled.",
     S(MAP("hormuz", hl=["IRN"], marks=[("STRAIT OF HORMUZ", 56.4, 26.55, "r"), ("QESHM", 55.9, 26.8, "o")],
           routes=[([(51.0, 25.9), (54.0, 26.2), (55.6, 26.25), (56.4, 26.55), (57.2, 25.9), (58.8, 24.8)], "~20M BARRELS / DAY")]), tag="MAP · SOURCE: US ENERGY INFORMATION ADMINISTRATION")),
    ("Then a pattern. Ceasefire, collapse. A ceasefire in April, then an American blockade. An F-15E shot down, and ninety Americans sent in to get its crew back. A deal in June. Three ships hit in one night in July, and the deal falling apart.",
     S("render:tanker", TL(("APR", "CEASEFIRE → BLOCKADE"), ("APR", "F-15E DOWN · 90+ ON THE GROUND"), ("JUN", "ISLAMABAD MEMORANDUM"), ("JUL", "3 SHIPS HIT IN ONE NIGHT"), title="2026"), tag=RECON)),
    ("The bill so far. Twenty-three Americans killed. Eight hundred and sixty-five wounded. At least forty-seven billion dollars. In Iran, more than three and a half thousand killed by April, according to HRANA. Nearly half of them civilians.",
     S("dark", K("grid", cells=[("23", "AMERICANS KILLED"), ("865", "WOUNDED"), ("$47B+", "SPENT"), ("3,500+", "KILLED IN IRAN BY APRIL")], note="PENTAGON, END OF OCTOBER · HRANA"))),
    ("In late October, Brent crude touched one hundred and seventeen dollars. That's the war most people can see. At the pump. The war Iran is preparing its people for is different. And again, it starts with a mountain.",
     S("render:tanker", STAT("BRENT CRUDE · 30 OCTOBER", "$117", "", "US gasoline back above $4 a gallon."), tag=RECON)),

    # ------------------------------------------------------------------ FILE 08
    (3.0, S("render:corridor", CH("FILE 08", "PICKAXE"))),
    ("Just south of Natanz, Iran's main enrichment site, there's a granite ridge called Kuh-e Kolang Gaz La. Kolang means pickaxe. Since at least 2020, Iran has been tunneling into it.",
     S("sat:pickaxe", H("PICKAXE MOUNTAIN", sub="KUH-E KOLANG GAZ LA"), tag=SAT_TAG)),
    ("Analysts estimate the deepest halls sit about a hundred meters down. Roughly three hundred feet of rock. America's heaviest conventional bomb is estimated to get through about two hundred.",
     S("dark", K("depth"), tag="SCHEMATIC · ESTIMATES · NOT TO SCALE")),
    ("In July, the American president said, we're going to take out Pickaxe Mountain. On the 31st of October: one or two sites, but we can do that in ten minutes.",
     S("sat:pickaxe_wide", Q("One or two sites … but we can do that in 10 minutes.", hl=["in 10 minutes."], src="THE US PRESIDENT · 31 OCT 2026"), tag=SAT_TAG)),
    ("So what's inside? Nobody outside Iran knows. Iran says no nuclear work happens there. In mid-October, analysts at the Institute for Science and International Security judged it neither operational nor under major construction.",
     S("sat:pickaxe", L("NOT OPERATIONAL", "NOT UNDER MAJOR CONSTRUCTION", title="ISIS ASSESSMENT · MID-OCTOBER 2026"), tag=SAT_TAG)),
    ("And the missing uranium? The best public estimates put most of it in tunnels at Isfahan, more than seventy miles away. Not under this mountain.",
     S(MAP("natanz", marks=[("PICKAXE", 51.73, 33.66, "r"), ("ISFAHAN TUNNELS", 51.62, 32.62, "o")],
           routes=[([(51.73, 33.66), (51.62, 32.62)], "70+ MILES")]), tag="MAP \u00b7 " + SAT_TAG)),
    ("Which makes this mountain a strange mirror of Dimona. One site was called a textile plant, and wasn't. The other is called harmless. And nobody is allowed in to check.",
     S("dark", CMP("DIMONA · 1960", ["“A textile plant”", "It wasn't"], "PICKAXE · 2026", ["“No nuclear work”", "Nobody can check"]))),
    ("On the 1st of November, TV host Tucker Carlson claimed a nuclear strike on Pickaxe might be days away. He offered no evidence, and the president has said he wouldn't use one. But the question was out. So, for a few minutes, let's take it seriously.",
     S("sat:pickaxe_wide", H("“WITHIN DAYS”", sub="CLAIMED · NO EVIDENCE OFFERED"), tag=SAT_TAG, date="1 NOV 2026")),
    ("America does have a bomb built for targets like this. The B61-12. It has a dial. 0.3 kilotons, 1.5, 10, or 50. It buries itself a few meters into the ground before it goes off.",
     S("dark", K("dial"), tag="SCHEMATIC")),
    ("Those few meters make even the smallest setting hit like a surface blast twenty times bigger, by one calculation. But they can't hold it in. The National Academies concluded in 2005 that it cannot be contained. The ground opens. The fallout goes up.",
     S("dark", K("section"), tag="SCHEMATIC · ILLUSTRATIVE")),
    ("And here's where the tablets come back. In 1970, an American underground test in Nevada called Baneberry vented by accident. About eighty thousand curies of radioactive iodine. Exactly what those tablets block. A conventional bomb would make none.",
     S("sat:nevada", STAT("RADIOACTIVE IODINE RELEASED · BANEBERRY", "80,000", "CURIES", "Per Stephen Schwartz, Bulletin of the Atomic Scientists."), tag=SAT_TAG + " · NEVADA TEST SITE", date="18 DEC 1970")),
    ("How far would it travel? That depends on the bomb, and the wind. One estimate had debris nearly three hundred kilometers downwind. The town of Natanz is about seventeen miles from the mountain. Kashan, a city of around three hundred thousand, is about twenty-five.",
     S(MAP("natanz", marks=[("PICKAXE", 51.73, 33.66, "r"), ("NATANZ TOWN ~17 MI", 51.92, 33.51, "o"), ("KASHAN ~25 MI", 51.43, 33.98, "o")],
           rings=[(51.73, 33.66, 27.0), (51.73, 33.66, 40.0)]), tag="SATELLITE: SENTINEL-2 2016 / EOX \u00b7 ILLUSTRATIVE · NOT A WIND OR FALLOUT FORECAST")),
    ("Experts call a nuclear strike highly unlikely. Unlikely, one said, but not impossible, because the decision rests with one person. No nuclear weapon has been used in war in eighty-one years.",
     S("dark", STAT("NO NUCLEAR WEAPON USED IN WAR", "81", "YEARS", "Not since Nagasaki, 1945."))),

    # ------------------------------------------------------------------ FILE 09
    (3.0, S("render:corridor", CH("FILE 09", "THE IODINE"))),
    ("Iran isn't waiting to find out. On the 29th of October, during Passive Defense Week, state media published an eight-minute film from emergency services in Isfahan province. The province that holds Natanz.",
     S("sat:natanz_region", H("PASSIVE DEFENSE WEEK", sub="AN 8-MINUTE SURVIVAL FILM"), tag=SAT_TAG + " · ISFAHAN PROVINCE", date="29 OCT 2026")),
    ("Four dangers. The light. The blast. The heat. The radioactive material. Outside? Don't look at the flash. Lie flat behind something solid. And don't stay out to film it.",
     S("render:city_night", L("THE LIGHT", "THE BLAST", "THE HEAT", "THE RADIOACTIVE MATERIAL", title="FOUR DANGERS"), tag=RECON)),
    ("Inside? Get to a basement or an inner room. Turn off the air conditioning. Stay at least twenty-four hours. Afterwards, bag your clothes, and use shampoo, but no conditioner.",
     S("render:city_night2", L("BASEMENT OR AN INNER ROOM", "AIR CONDITIONING OFF", "24 HOURS MINIMUM", "SHAMPOO, NO CONDITIONER", title="IF YOU'RE INSIDE"), tag=RECON)),
    ("And one instruction that surprises people. Don't take iodine tablets, the film says, unless a doctor tells you to.",
     S("render:tablets", H("ONLY IF A DOCTOR", "TELLS YOU TO"), tag=RECON)),
    ("The tablet report itself is thin. One unnamed official, in one newspaper. Yes, we are distributing iodine. No Iranian outlet has confirmed it. No places. No numbers.",
     S("dark", Q("Yes, we are distributing iodine.", hl=["distributing iodine."], src="AN UNNAMED IRANIAN HEALTH-MINISTRY OFFICIAL · VIA THE TIMES (LONDON) · NOV 2026"))),
    ("But there is one documented case. In April, in Bushehr, home to Iran's only nuclear power plant, officials handed out one hundred and eighty thousand tablets. That makes sense. A reactor makes radioactive iodine. Natanz doesn't.",
     S("sat:bushehr", STAT("TABLETS HANDED OUT · BUSHEHR", "180,000", "", "April 2026. Iran's only nuclear power plant."), tag=SAT_TAG)),
    ("In June 2025, Iran's own health ministry said so. No fission at the enrichment sites, no need for iodine. Sixteen months later, the same government is teaching families to survive a nuclear blast.",
     S("dark", Q("No fission at the enrichment sites, so no need for iodine.", hl=["no need for iodine."], src="IRAN HEALTH MINISTRY · JUNE 2025 · PARAPHRASED"))),
    ("And the tablets do less than people think. One gland, the thyroid. One substance. A window of hours. Mostly for children. Against radiation from the fallout itself, the CDC says they offer no protection.",
     S("render:tablets_macro", L("THYROID ONLY", "A WINDOW OF HOURS", "CHILDREN FIRST", "NO PROTECTION FROM FALLOUT RADIATION", title="WHAT IODINE TABLETS DO"), tag=RECON)),
    ("Some in Tehran draw a different lesson. Iran's stance against nuclear weapons rested on a religious ruling by Ali Khamenei. He's dead. And on the 27th of October, one member of parliament said it outright.",
     S("night:tehran", Q("We should leave the NPT and build an atomic bomb.", hl=["build an atomic bomb."], src="AN IRANIAN MEMBER OF PARLIAMENT · 27 OCT 2026 · IN TRANSLATION"), tag=NIGHT_TAG)),
    ("Iran's security chief says no such decision has been made. But look at the lesson they point to. The country that stayed outside the treaty, and stayed quiet, hasn't had an inspector inside since 1969. The country that signed it, and hid parts of its program, is the one being bombed. You can see why some in Tehran draw that conclusion. And why the region is terrified of it.",
     S("dark", CMP("ISRAEL", ["Never signed the NPT", "Never confirmed", "No inspectors since 1969"], "IRAN", ["Signed the NPT", "Inspected for years · hid parts", "Bombed in 2025 and 2026"]))),

    # ------------------------------------------------------------------ FILE 10
    (3.0, S("render:corridor", CH("FILE 10", "FIVE WAYS THIS ENDS"))),
    ("Meanwhile, an Iranian lawmaker warned that if Iran is bombed again, Dimona could be a target. And in Israel's election in October, Benjamin Netanyahu lost his majority. Sixty-seven of a hundred and twenty lawmakers backed Gadi Eisenkot.",
     S("sat:dimona_wide", STAT("MEMBERS OF THE KNESSET BACKING GADI EISENKOT", "67", "/ 120", "Netanyahu stays on as caretaker."), tag=SAT_TAG)),
    ("As caretaker, according to Axios, Netanyahu has pressed for strikes to resume after the US midterms.",
     S("dark", H("“RESUME STRIKES”", sub="AS REPORTED BY AXIOS"))),
    ("On the 3rd of November, Democrats won both houses of Congress. But they won't sit until January, or have the votes to override a veto. In September, a Senate vote to end the war failed by one vote. Forty-nine to fifty.",
     S("sat:washington", STAT("SENATE VOTE TO END THE WAR · SEPTEMBER", "49–50", "", "Failed by a single vote."), tag=SAT_TAG)),
    ("So for now, the decision belongs to one man, and the signals around him point in different directions. Which leaves five ways this goes.",
     S("dark", L("A DEAL", "NO WAR, NO DEAL", "A SHORT, INTENSE CAMPAIGN", "A RAID FOR THE URANIUM", "THE NUCLEAR OPTION", title="FIVE WAYS THIS GOES"))),
    ("One. A deal. Qatar has a draft. Lift the blockade, reopen the strait, ease sanctions. The catch is the order. Each side wants the other to move first.",
     S("render:tanker", H("1 · A DEAL", sub="THE CATCH: WHO MOVES FIRST"), tag=RECON)),
    ("Two. No war, no deal. Everyone waits to see who blinks. The cheapest option on paper. The most expensive way to stand still.",
     S("night:mideast", H("2 · NO WAR, NO DEAL", sub="THE MOST EXPENSIVE WAY TO STAND STILL"), tag=NIGHT_TAG)),
    ("Three. A short, intense campaign. Reports say three to seven days. Israel wants it.",
     S("night:iran", H("3 · A SHORT CAMPAIGN", sub="REPORTED: 3 TO 7 DAYS"), tag=NIGHT_TAG)),
    ("Four. A raid for the uranium. Reportedly ready in May, and judged too risky.",
     S("sat:isfahan", H("4 · A RAID FOR THE URANIUM", sub="REPORTEDLY JUDGED TOO RISKY"), tag=SAT_TAG)),
    ("And five. The nuclear option. The one Iran is teaching its people to survive. Every expert calls it very unlikely, and the president says he won't. As one Israeli analyst put it, there are no good options right now.",
     S("sat:pickaxe", Q("There are no good options right now.", hl=["no good options"], src="RAZ ZIMMT · INSTITUTE FOR NATIONAL SECURITY STUDIES"), tag=SAT_TAG)),

    # ------------------------------------------------------------------ CLOSE
    ("So go back to where we started. Two holes in the ground, sixteen hundred kilometers apart.",
     S(MAP("mideast", hl=["ISR", "IRN"], marks=[("DIMONA", 35.14, 31.0, "r"), ("PICKAXE", 51.73, 33.66, "r")],
           routes=[([(35.14, 31.0), (51.73, 33.66)], "")]), tag="MAP")),
    ("Under one, sixty-six years of building something that will never be named, protected by a silence American presidents keep signing on to.",
     S("render:dome_night", H("66 YEARS", sub="OF SILENCE", size=120), tag=RECON)),
    ("Over the other, families are told they might have ten to fifteen minutes before fallout arrives. Three instructions. Get inside. Stay inside. Listen for updates.",
     S("render:city_night", L("GET INSIDE", "STAY INSIDE", "LISTEN FOR UPDATES", title="IRAN · AS DESCRIBED BY THE TIMES"), tag=RECON)),
    ("That's almost exactly what the US government tells Americans. Get inside. Stay inside. Stay tuned. Two governments at war. They agree on almost nothing. They agree on that.",
     S("dark", CMP("IRAN", ["Get inside", "Stay inside", "Listen for updates"], "UNITED STATES", ["Get inside", "Stay inside", "Stay tuned"]))),
    ("No city has been hit by a nuclear weapon since 1945. Everyone in this story is betting that streak holds. Some say silence is what kept it holding. Others say silence is exactly why everyone else wants a bomb of their own.",
     S("night:mideast", STAT("SINCE A CITY WAS HIT BY A NUCLEAR WEAPON", "81", "YEARS", ""), tag=NIGHT_TAG)),
    ("So, which is it? Should a government have to say out loud what it has? Tell us in the comments. That's this file. If you want to be here when the next one opens, subscribe.",
     S("render:corridor", K("end"))),
    (6.0, S("render:corridor", K("end"))),
]
