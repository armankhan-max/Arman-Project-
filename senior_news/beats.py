"""Script + shot list for: IRS Just Released the 2027 Tax Rules for Seniors.

Each beat = one narration chunk + one whiteboard "board" (template + data).
pen=True  -> the hand with the marker draws it.
pen=False -> it builds itself (wipe / pop / slide), no hand.
Colors: B=blue, R=red, G=green, Y=yellow, K=black.

Facts used (checked against the 2027 releases):
  IRS Rev. Proc. 2026-35 (Nov 5 2026): std deduction 16,600 / 33,200 / 24,925 HOH;
    extra 65+: 2,100 single/HOH, 1,700 per married spouse; 22% bracket starts 52,026 / 104,051;
    37% above 661,375 / 793,650.
  OBBBA senior deduction: 6,000 per person 65+, 2025-2028, phase-out 6% above MAGI 75k/150k.
  SSA (Oct 14 2026): COLA 3.6%; earnings test 25,560 / 67,920; taxable max 192,300.
  CMS (Nov 17 2026): Part B 209.40 / mo, deductible 292; IRMAA above 112,000 / 224,000.
  IRS Notice 2026-66: 401(k) 25,500; catch-up 8,500; age 60-63 11,750; IRA 7,500 + 1,100.
"""

BEATS = [
    # ---------------------------------------------------------------- HOOK
    dict(vo="The IRS just released the twenty twenty-seven tax rules. And if you are sixty-five or older, "
            "you can now deduct up to twenty-four thousand seven hundred dollars before you owe a single dollar of federal income tax.",
         v=("hero", dict(top="IRS", big="2027", sub="BORN BEFORE 1963?", color="R")), pen=True),
    dict(vo="Married, and both of you over sixty-five? That number jumps to forty-eight thousand six hundred dollars.",
         v=("compare", dict(left=("SINGLE 65+", "$24,700", "B"), right=("MARRIED, BOTH 65+", "$48,600", "R"))), pen=True),
    dict(vo="That is the biggest senior tax break the IRS has ever printed in its yearly inflation update. "
            "But here is the catch: most retirees will never see the full amount.",
         v=("photo", dict(img="senior_bills", caption="MOST WILL MISS IT", side="right")), pen=False),
    dict(vo="Because the bonus part of it shrinks as your income goes up, and a few common moves, "
            "like a big IRA withdrawal at the wrong time, can quietly erase it.",
         v=("warning", dict(title="THE CATCH", lines=["Income too high?", "Deduction shrinks"])), pen=True),
    dict(vo="At the same time, your Social Security check is going up three point six percent, "
            "your Medicare premium is going up, and the income limits that decide your tax bracket have all moved.",
         v=("icons", dict(items=[("ss", "COLA +3.6%", "G"), ("medical", "PART B $209.40", "R"), ("stairs", "NEW BRACKETS", "B")])), pen=True),
    dict(vo="So in this video, I am going to walk you through every twenty twenty-seven change that matters if you are retired, "
            "or close to it, using the official numbers.",
         v=("book", dict(title=["AMERICAN", "RETIREES"], sub="2027 RULEBOOK")), pen=True),
    dict(vo="We will cover nine changes: the new standard deduction, the extra deduction for age sixty-five, "
            "the six thousand dollar senior bonus, the new tax brackets,",
         v=("numlist", dict(items=["Standard deduction", "65+ extra amount", "$6,000 senior bonus", "New tax brackets"], start=1)), pen=False),
    dict(vo="the Social Security raise, Medicare costs, retirement account limits, required minimum distributions, "
            "and the zero percent capital gains window.",
         v=("numlist", dict(items=["Social Security raise", "Medicare costs", "401(k) & IRA limits", "RMD rules", "0% capital gains"], start=5)), pen=False),
    dict(vo="And stay with me to the very end, because I will give you a simple twenty twenty-seven checklist, "
            "the exact steps to make sure you actually collect every dollar of this.",
         v=("checklist", dict(title="2027 [65+] CHECKLIST", items=["", "", ""], stamp="DEC 31")), pen=True),

    # ---------------------------------------------------------------- 1. SOURCE
    dict(vo="First, where do these numbers come from? Every fall, the IRS publishes a document called a Revenue Procedure.",
         v=("doc", dict(title="REV. PROC.", sub="2026-35", stamp="OFFICIAL")), pen=True),
    dict(vo="This year it is Revenue Procedure twenty twenty-six, thirty-five, released on November fifth. "
            "It adjusts almost seventy different tax numbers for inflation.",
         v=("bignum", dict(value="~70", label="TAX NUMBERS ADJUSTED", color="B", note="Released Nov 5, 2026")), pen=False),
    dict(vo="These new numbers apply to tax year twenty twenty-seven. That means the money you earn from January first to December thirty-first, twenty twenty-seven, "
            "and the return you will file in early twenty twenty-eight.",
         v=("timeline", dict(points=[("JAN 1", "2027"), ("DEC 31", "2027"), ("APR 15", "2028")], labels=["TAX YEAR 2027", "FILE"])), pen=True),
    dict(vo="Why does this matter to you? Because when the limits go up and your income stays about the same, "
            "you keep more of your own money. That is called avoiding bracket creep.",
         v=("photo", dict(img="couple_laptop", caption="KEEP MORE OF YOUR MONEY", side="left")), pen=False),
    dict(vo="Think of each limit as a ceiling. Every year the IRS raises the ceiling a little, "
            "about three point two percent this time, so that inflation alone does not push you into paying more tax.",
         v=("ceiling", dict(old="2026", new="2027", pct="+3.2%")), pen=True),

    # ---------------------------------------------------------------- 2. STANDARD DEDUCTION
    dict(vo="Change number one: the standard deduction. This is the amount of income the IRS lets you subtract "
            "before any tax is calculated, no receipts needed.",
         v=("title", dict(n="1", text="STANDARD DEDUCTION", color="B")), pen=True),
    dict(vo="For twenty twenty-seven, a single filer gets sixteen thousand six hundred dollars. That is up five hundred dollars.",
         v=("table", dict(head=["FILING", "2027", "CHANGE"], rows=[["SINGLE", "$16,600", "+$500"]], hl=0)), pen=True),
    dict(vo="Married couples filing jointly get thirty-three thousand two hundred dollars, up one thousand dollars.",
         v=("table", dict(head=["FILING", "2027", "CHANGE"], rows=[["SINGLE", "$16,600", "+$500"], ["JOINT", "$33,200", "+$1,000"]], hl=1)), pen=True),
    dict(vo="And head of household, which applies to some widows and single grandparents raising a grandchild, "
            "gets twenty-four thousand nine hundred twenty-five dollars, up seven hundred seventy-five dollars.",
         v=("table", dict(head=["FILING", "2027", "CHANGE"], rows=[["SINGLE", "$16,600", "+$500"], ["JOINT", "$33,200", "+$1,000"], ["HEAD OF HH", "$24,925", "+$775"]], hl=2)), pen=True),
    dict(vo="Now, nearly nine out of ten Americans take the standard deduction instead of itemizing. "
            "So for most retirees, this is the single most important number on the whole return.",
         v=("pie", dict(pct=0.9, label="TAKE THE STANDARD DEDUCTION", color="B")), pen=False),
    dict(vo="But it is not the end of the story. Because once you turn sixty-five, the IRS stacks extra money on top of it.",
         v=("stack", dict(blocks=[("$16,600", "B")], ghost=["?", "?"], total=None)), pen=True),

    # ---------------------------------------------------------------- 3. AGE 65 EXTRA
    dict(vo="Change number two: the additional standard deduction for age sixty-five and older. This one has existed for decades, "
            "and it also goes up with inflation.",
         v=("title", dict(n="2", text="EXTRA FOR AGE 65+", color="R")), pen=True),
    dict(vo="In twenty twenty-seven, if you are single or head of household and sixty-five or older, "
            "you add two thousand one hundred dollars to your standard deduction.",
         v=("stack", dict(blocks=[("$16,600", "B"), ("+$2,100", "R")], total=None, tag="SINGLE 65+")), pen=True),
    dict(vo="So a single senior's base deduction becomes sixteen thousand six hundred plus two thousand one hundred. "
            "That is eighteen thousand seven hundred dollars.",
         v=("equation", dict(parts=["$16,600", "+", "$2,100", "="], result="$18,700", color="B")), pen=True),
    dict(vo="For married couples, the extra amount is one thousand seven hundred dollars per spouse who is sixty-five or older.",
         v=("stack", dict(blocks=[("$33,200", "B"), ("+$1,700", "R"), ("+$1,700", "R")], total=None, tag="JOINT, BOTH 65+")), pen=True),
    dict(vo="If both of you qualify, that is thirty-three thousand two hundred, plus one thousand seven hundred, plus one thousand seven hundred. "
            "Thirty-six thousand six hundred dollars.",
         v=("equation", dict(parts=["$33,200", "+", "$3,400", "="], result="$36,600", color="R")), pen=True),
    dict(vo="And here is a detail many people miss. You count as sixty-five for the whole year if your sixty-fifth birthday falls on or before January first of the next year.",
         v=("calendar", dict(month="JAN", day="1", note="Birthday by Jan 1, 2028 = 65 for all of 2027")), pen=True),
    dict(vo="So if you were born on January first, nineteen sixty-three, the IRS treats you as sixty-five for all of twenty twenty-seven. "
            "Anyone born on January second, nineteen sixty-two, or earlier, already qualifies too.",
         v=("bignum", dict(value="BORN BEFORE 1963", label="YOU QUALIFY FOR 2027", color="R", note="Jan 1, 1963 counts too")), pen=False),
    dict(vo="There is also an extra amount if you are legally blind. Same dollar figures, and it stacks with the age amount. "
            "So a blind senior gets it twice.",
         v=("icons", dict(items=[("person", "AGE 65+", "R"), ("eye", "BLIND", "B"), ("plus", "STACKS x2", "G")])), pen=True),

    # ---------------------------------------------------------------- 4. SENIOR BONUS
    dict(vo="Change number three, and this is the big one: the six thousand dollar senior bonus deduction.",
         v=("title", dict(n="3", text="$6,000 SENIOR BONUS", color="G")), pen=True),
    dict(vo="This came from the tax law passed in July of twenty twenty-five. It gives every taxpayer who is sixty-five or older "
            "an extra deduction of up to six thousand dollars per person.",
         v=("photo", dict(img="capitol", caption="NEW LAW: 2025 - 2028", side="right")), pen=False),
    dict(vo="It is on top of the standard deduction, and on top of the age sixty-five amount we just covered. "
            "And a married couple where both spouses are sixty-five or older can claim up to twelve thousand dollars.",
         v=("split", dict(left=("EACH 65+", "$6,000", "G"), right=("COUPLE", "$12,000", "G"))), pen=True),
    dict(vo="Now let's put it all together. A single senior: sixteen thousand six hundred, plus two thousand one hundred, plus six thousand.",
         v=("stack", dict(blocks=[("$16,600", "B"), ("+$2,100", "R"), ("+$6,000", "G")], total=None, tag="SINGLE 65+")), pen=True),
    dict(vo="That is twenty-four thousand seven hundred dollars of income that is completely shielded from federal income tax.",
         v=("bignum", dict(value="$24,700", label="SINGLE, 65+  (2027)", color="B", note="Before any tax is owed")), pen=True),
    dict(vo="A married couple, both over sixty-five: thirty-three thousand two hundred, plus three thousand four hundred, plus twelve thousand.",
         v=("stack", dict(blocks=[("$33,200", "B"), ("+$3,400", "R"), ("+$12,000", "G")], total=None, tag="JOINT, BOTH 65+")), pen=True),
    dict(vo="Forty-eight thousand six hundred dollars. For many retired couples living mainly on Social Security and a modest pension, "
            "that can mean owing little or no federal income tax at all.",
         v=("bignum", dict(value="$48,600", label="MARRIED, BOTH 65+  (2027)", color="R", note="Std + 65+ extra + senior bonus")), pen=True),
    dict(vo="Here is something good about this bonus. You get it whether you take the standard deduction or you itemize. "
            "Most deductions make you choose one or the other. This one does not.",
         v=("compare", dict(left=("STANDARD", "YES", "G"), right=("ITEMIZE", "YES", "G"))), pen=True),
    dict(vo="But there are three rules. Rule one: you must be sixty-five or older by the end of the tax year.",
         v=("rules", dict(items=["65+ by Dec 31", "Valid Social Security #", "Married? File JOINTLY"], show=1)), pen=True),
    dict(vo="Rule two: you need a valid Social Security number. Rule three: if you are married, you must file a joint return. "
            "Married filing separately gets nothing.",
         v=("rules", dict(items=["65+ by Dec 31", "Valid Social Security #", "Married? File JOINTLY"], show=3)), pen=True),
    dict(vo="And now, the catch I warned you about at the start. The income phase-out.",
         v=("warning", dict(title="THE PHASE-OUT", lines=["Above $75,000 single", "Above $150,000 joint"])), pen=True),
    dict(vo="If your modified adjusted gross income is above seventy-five thousand dollars as a single filer, "
            "or above one hundred fifty thousand as a couple, the bonus starts to shrink.",
         v=("bar", dict(start="$75,000", end="$175,000", label="SINGLE  MAGI", color="R", fill=0.0)), pen=True),
    dict(vo="It shrinks by six percent of every dollar over that line. For a single filer, it is completely gone at one hundred seventy-five thousand. "
            "For a couple, it is gone at two hundred fifty thousand.",
         v=("bar", dict(start="$75,000", end="$175,000", label="-6% OF EVERY $ OVER", color="R", fill=1.0)), pen=False),
    dict(vo="Let me show you how it works with real numbers. Say you are single, and your modified adjusted gross income is ninety-five thousand dollars.",
         v=("calc", dict(lines=["MAGI          $95,000", "Limit        -$75,000", "Over          $20,000"], result=None)), pen=True),
    dict(vo="You are twenty thousand dollars over the line. Six percent of twenty thousand is one thousand two hundred. "
            "So your bonus drops from six thousand to four thousand eight hundred.",
         v=("calc", dict(lines=["Over          $20,000", "x 6%           $1,200", "$6,000 - $1,200"], result="$4,800")), pen=True),
    dict(vo="And here is why this matters. Your modified adjusted gross income includes things you might not think about: "
            "IRA withdrawals, capital gains, and in many cases part of your Social Security.",
         v=("icons", dict(items=[("doc", "IRA WITHDRAWALS", "B"), ("chart", "CAPITAL GAINS", "G"), ("ss", "PART OF SOCIAL SEC.", "R")])), pen=True),
    dict(vo="So one large withdrawal, like taking money out of your IRA to buy a car or fix the roof, could push you over the line "
            "and cost you part of this bonus. Timing matters.",
         v=("photo", dict(img="house_roof", caption="BIG WITHDRAWAL = LESS BONUS", side="left")), pen=False),
    dict(vo="One more thing. This six thousand dollar bonus is temporary. Under current law, it only covers tax years twenty twenty-five through twenty twenty-eight.",
         v=("timeline", dict(points=[("2025", ""), ("2026", ""), ("2027", "YOU ARE HERE"), ("2028", "LAST YEAR")], labels=["$6,000 BONUS WINDOW", ""])), pen=True),
    dict(vo="That means twenty twenty-seven and twenty twenty-eight are your last two years to use it, unless Congress extends it. "
            "So if you are planning income moves, these two years are the window.",
         v=("bignum", dict(value="2 YEARS LEFT", label="UNLESS CONGRESS EXTENDS IT", color="R", note="2027 + 2028")), pen=False),

    # ---------------------------------------------------------------- 5. BRACKETS
    dict(vo="Change number four: the new tax brackets. The rates themselves did not change. There are still seven of them, "
            "from ten percent up to thirty-seven percent.",
         v=("title", dict(n="4", text="TAX BRACKETS", color="B")), pen=True),
    dict(vo="What changed is where each bracket starts and stops. Picture a staircase. Each step is a higher rate, "
            "but you only pay that rate on the dollars that land on that step.",
         v=("stairs", dict(steps=["10%", "12%", "22%", "24%", "32%", "35%", "37%"], note="Only dollars ON a step pay that rate")), pen=True),
    dict(vo="For twenty twenty-seven, the twelve percent bracket now runs all the way up to fifty-two thousand twenty-five dollars of taxable income for a single filer.",
         v=("range", dict(rate="12%", lo="", hi="$52,025", who="SINGLE", color="B")), pen=True),
    dict(vo="And for married couples filing jointly, all the way up to one hundred four thousand and fifty dollars.",
         v=("range", dict(rate="12%", lo="", hi="$104,050", who="JOINT", color="B")), pen=True),
    dict(vo="Above that, the twenty-two percent bracket begins. And the top thirty-seven percent rate only starts above six hundred sixty-one thousand dollars for singles, "
            "and about seven hundred ninety-four thousand for couples.",
         v=("table", dict(head=["RATE", "SINGLE", "JOINT"], rows=[["12%", "to $52,025", "to $104,050"], ["22%", "from $52,026", "from $104,051"], ["37%", "> $661,375", "> $793,650"]], hl=1)), pen=True),
    dict(vo="Why should retirees care about this so much? Because the gap between twelve and twenty-two percent is the biggest jump in the whole system. "
            "It is almost double.",
         v=("compare", dict(left=("12%", "LOW", "B"), right=("22%", "ALMOST 2x", "R"))), pen=True),
    dict(vo="So the top of the twelve percent bracket is a line you want to know. Let me show you how much room a typical retired couple really has.",
         v=("photo", dict(img="couple_advisor", caption="KNOW YOUR 12% LINE", side="right")), pen=False),
    dict(vo="Take a married couple, both sixty-eight. Pension and IRA income of seventy thousand dollars, plus forty thousand in Social Security.",
         v=("calc", dict(lines=["Pension + IRA      $70,000", "Social Security    $40,000", "Taxable SS (est.)  ~$25,000"], result=None)), pen=True),
    dict(vo="Depending on their total income, part of that Social Security is taxable. Let's say around twenty-five thousand of it. "
            "That gives them about ninety-five thousand of income.",
         v=("bignum", dict(value="~$95,000", label="INCOME BEFORE DEDUCTIONS", color="B", note="Example couple, both 68")), pen=False),
    dict(vo="Now subtract their full deduction of forty-eight thousand six hundred. Their taxable income is only about forty-six thousand four hundred dollars.",
         v=("equation", dict(parts=["$95,000", "-", "$48,600", "="], result="$46,400", color="G")), pen=True),
    dict(vo="That is far below the one hundred four thousand dollar top of the twelve percent bracket. "
            "Which means this couple has almost fifty-eight thousand dollars of room before they ever touch twenty-two percent.",
         v=("range", dict(rate="12%", lo="$46,400", hi="$104,050", who="ROOM: ~$57,650", color="G")), pen=True),
    dict(vo="Room like that is valuable. We will come back to how to use it when we talk about Roth conversions and capital gains.",
         v=("arrowto", dict(a="12% ROOM", b="ROTH / 0% GAINS")), pen=True),

    # ---------------------------------------------------------------- 6. SOCIAL SECURITY
    dict(vo="Change number five: Social Security. The Social Security Administration announced a three point six percent cost of living adjustment for twenty twenty-seven.",
         v=("title", dict(n="5", text="SOCIAL SECURITY +3.6%", color="G")), pen=True),
    dict(vo="That raise shows up in the check you receive in January twenty twenty-seven. "
            "If you get Supplemental Security Income, your increase starts with the payment dated December thirty-first, twenty twenty-six.",
         v=("calendar", dict(month="JAN", day="2027", note="First bigger check")), pen=True),
    dict(vo="So what does three point six percent look like in real dollars? On a two thousand dollar monthly check, it is a raise of seventy-two dollars a month.",
         v=("equation", dict(parts=["$2,000", "x", "3.6%", "="], result="+$72", color="G")), pen=True),
    dict(vo="On a fifteen hundred dollar check, about fifty-four dollars. And on a three thousand dollar check, about one hundred eight dollars.",
         v=("table", dict(head=["CHECK", "RAISE / MO", "PER YEAR"], rows=[["$1,500", "+$54", "+$648"], ["$2,000", "+$72", "+$864"], ["$3,000", "+$108", "+$1,296"]], hl=1)), pen=True),
    dict(vo="Your exact new amount is on the notice Social Security sends you. If you have a my Social Security account online, "
            "you can usually see it there in early December, before the paper letter even arrives.",
         v=("photo", dict(img="woman_letter", caption="CHECK YOUR COLA NOTICE", side="right")), pen=False),
    dict(vo="Now, if you are still working and collecting benefits before your full retirement age, the earnings limit went up too.",
         v=("photo", dict(img="senior_worker", caption="STILL WORKING?", side="left")), pen=False),
    dict(vo="In twenty twenty-seven, you can earn up to twenty-five thousand five hundred sixty dollars. "
            "Above that, Social Security holds back one dollar for every two dollars you earn.",
         v=("compare", dict(left=("UNDER FRA", "$25,560", "B"), right=("OVER LIMIT", "$1 PER $2", "R"))), pen=True),
    dict(vo="In the year you reach full retirement age, the limit is much higher, sixty-seven thousand nine hundred twenty dollars, "
            "and they only hold back one dollar for every three.",
         v=("compare", dict(left=("YEAR YOU HIT FRA", "$67,920", "B"), right=("OVER LIMIT", "$1 PER $3", "R"))), pen=True),
    dict(vo="And once you reach full retirement age, there is no limit at all. And remember, that money is not lost forever. "
            "Your benefit is recalculated upward later to give you credit for it.",
         v=("bignum", dict(value="NO LIMIT", label="AFTER FULL RETIREMENT AGE", color="G", note="Held-back money is credited later")), pen=False),
    dict(vo="And if you have not claimed yet, remember this. For every year you wait past full retirement age, up to age seventy, "
            "your benefit grows by eight percent. Plus every COLA raise along the way.",
         v=("bignum", dict(value="+8% / YEAR", label="WAIT PAST FULL RETIREMENT AGE", color="G", note="Up to age 70")), pen=True),
    dict(vo="For workers, the maximum amount of wages subject to Social Security tax rises to one hundred ninety-two thousand three hundred dollars.",
         v=("bignum", dict(value="$192,300", label="SOCIAL SECURITY WAGE CAP", color="B", note="Up from $184,500")), pen=True),
    dict(vo="But here is something that did not change, and it frustrates a lot of retirees. The income thresholds that decide whether your Social Security is taxed "
            "have never been adjusted for inflation.",
         v=("warning", dict(title="NEVER ADJUSTED", lines=["$25,000 single", "$32,000 joint"])), pen=True),
    dict(vo="They are still twenty-five thousand dollars for singles, and thirty-two thousand for couples, the same numbers set back in nineteen eighty-three. "
            "Every COLA raise pushes more retirees over those lines.",
         v=("timeline", dict(points=[("1983", "$25,000"), ("2027", "$25,000")], labels=["STILL THE SAME", ""])), pen=True),
    dict(vo="That is why up to eighty-five percent of your benefit can be taxable. And it is one more reason the bigger deductions in twenty twenty-seven matter so much.",
         v=("pie", dict(pct=0.85, label="UP TO 85% CAN BE TAXABLE", color="R")), pen=False),

    # ---------------------------------------------------------------- 7. MEDICARE
    dict(vo="Change number six: Medicare. And this is where part of your Social Security raise goes right back out the door.",
         v=("title", dict(n="6", text="MEDICARE 2027", color="R")), pen=True),
    dict(vo="The standard Medicare Part B premium for twenty twenty-seven is two hundred nine dollars and forty cents a month. That is up six dollars and fifty cents.",
         v=("bignum", dict(value="$209.40", label="PART B / MONTH", color="R", note="Up $6.50 from $202.90")), pen=True),
    dict(vo="The good news? That is about a three percent increase, much smaller than the nearly ten percent jump retirees got hit with in twenty twenty-six.",
         v=("compare", dict(left=("2026 JUMP", "~10%", "R"), right=("2027 JUMP", "3.2%", "G"))), pen=True),
    dict(vo="The Part B deductible goes up to two hundred ninety-two dollars for the year, up nine dollars.",
         v=("bignum", dict(value="$292", label="PART B DEDUCTIBLE / YEAR", color="B", note="Up $9")), pen=False),
    dict(vo="Because Part B is usually taken right out of your Social Security check, let's look at what you actually keep. "
            "Back to that two thousand dollar check with a seventy-two dollar raise.",
         v=("photo", dict(img="doctor_visit", caption="WHAT YOU ACTUALLY KEEP", side="right")), pen=False),
    dict(vo="Subtract the six dollar and fifty cent premium increase, and your real raise is about sixty-five dollars and fifty cents a month.",
         v=("equation", dict(parts=["+$72", "-", "$6.50", "="], result="+$65.50", color="G")), pen=True),
    dict(vo="Now, if your income is higher, you may pay more for Medicare. This is called IRMAA, the income related monthly adjustment amount.",
         v=("doc", dict(title="IRMAA", sub="INCOME SURCHARGE", stamp="HIGHER INCOME")), pen=True),
    dict(vo="For twenty twenty-seven, the surcharges begin when modified adjusted gross income is above one hundred twelve thousand dollars for singles, "
            "or two hundred twenty-four thousand for couples.",
         v=("split", dict(left=("SINGLE", "$112,000", "R"), right=("JOINT", "$224,000", "R"))), pen=True),
    dict(vo="And here is the trap. Medicare looks back two years. Your twenty twenty-seven premium is based on your twenty twenty-five tax return.",
         v=("lookback", dict(a="2025 RETURN", b="2027 PREMIUM")), pen=True),
    dict(vo="So a big one-time event, like selling a house, a large IRA withdrawal, or a big Roth conversion, "
            "can raise your Medicare premium two years later.",
         v=("icons", dict(items=[("house", "HOME SALE", "B"), ("doc", "BIG IRA WITHDRAWAL", "R"), ("chart", "ROTH CONVERSION", "G")])), pen=True),
    dict(vo="If your income dropped because of a life-changing event, like retirement, the death of a spouse, or divorce, "
            "you can ask Social Security to use your newer, lower income. That request is form S S A forty-four.",
         v=("doc", dict(title="FORM SSA-44", sub="LIFE-CHANGING EVENT", stamp="APPEAL")), pen=True),

    # ---------------------------------------------------------------- 8. RETIREMENT ACCOUNTS
    dict(vo="Change number seven: retirement account limits. If you or your spouse are still working, these matter.",
         v=("title", dict(n="7", text="401(k) & IRA LIMITS", color="B")), pen=True),
    dict(vo="The four oh one k contribution limit goes up to twenty-five thousand five hundred dollars. "
            "If you are fifty or older, you can add a catch-up of eight thousand five hundred, for a total of thirty-four thousand.",
         v=("stack", dict(blocks=[("$25,500", "B"), ("+$8,500", "R")], total="$34,000", tag="401(k), AGE 50+")), pen=True),
    dict(vo="And if you are sixty, sixty-one, sixty-two or sixty-three, you get a super catch-up of eleven thousand seven hundred fifty dollars instead. "
            "That is up to thirty-seven thousand two hundred fifty in total.",
         v=("stack", dict(blocks=[("$25,500", "B"), ("+$11,750", "G")], total="$37,250", tag="AGE 60-63")), pen=True),
    dict(vo="For IRAs, the limit stays at seven thousand five hundred dollars, plus a one thousand one hundred dollar catch-up if you are fifty or older.",
         v=("split", dict(left=("IRA LIMIT", "$7,500", "B"), right=("CATCH-UP 50+", "+$1,100", "R"))), pen=True),
    dict(vo="One new rule to watch. If you earned more than one hundred fifty-five thousand dollars in wages last year, "
            "your catch-up contributions at work must now go into the Roth side of the plan.",
         v=("warning", dict(title="ROTH CATCH-UP RULE", lines=["Wages over $155,000?", "Catch-up must be Roth"])), pen=True),
    dict(vo="That means no tax deduction today, but tax-free withdrawals later. For many people near retirement, that is actually not a bad trade.",
         v=("arrowto", dict(a="PAY TAX NOW", b="TAX-FREE LATER")), pen=True),

    # ---------------------------------------------------------------- 9. RMDs
    dict(vo="Change number eight: required minimum distributions. This is the money the IRS forces you to take out of traditional IRAs and four oh one ks each year.",
         v=("title", dict(n="8", text="RMD RULES", color="R")), pen=True),
    dict(vo="Right now, the starting age is seventy-three. That covers anyone born from nineteen fifty-one through nineteen fifty-nine.",
         v=("table", dict(head=["BORN", "RMD AGE", ""], rows=[["1950 or earlier", "72 (started)", ""], ["1951 - 1959", "73", ""], ["1960 or later", "75", ""]], hl=1)), pen=True),
    dict(vo="If you were born in nineteen sixty or later, your required distributions do not start until age seventy-five. "
            "That gives you two extra years of tax-deferred growth.",
         v=("bignum", dict(value="AGE 75", label="IF BORN 1960 OR LATER", color="G", note="2 extra years to plan")), pen=False),
    dict(vo="The deadline each year is December thirty-first. The one exception is your very first R M D, which you can delay until April first of the following year.",
         v=("calendar", dict(month="DEC", day="31", note="First RMD only: April 1 next year")), pen=True),
    dict(vo="But be careful. If you delay the first one, you will take two distributions in the same year, which can push you into a higher bracket, "
            "shrink your senior bonus, and trigger IRMAA.",
         v=("warning", dict(title="DOUBLE RMD YEAR", lines=["2 withdrawals = more income", "Bracket + IRMAA risk"])), pen=True),
    dict(vo="Miss an R M D and the penalty is twenty-five percent of the amount you should have taken. "
            "If you fix it within two years, it drops to ten percent.",
         v=("compare", dict(left=("MISSED RMD", "25%", "R"), right=("FIXED IN 2 YRS", "10%", "G"))), pen=True),
    dict(vo="Now here is one of the most powerful tools retirees have, and it is underused. The qualified charitable distribution, or Q C D.",
         v=("photo", dict(img="charity", caption="QCD: GIVE DIRECTLY FROM YOUR IRA", side="left")), pen=False),
    dict(vo="Once you are seventy and a half, you can send money directly from your IRA to a charity, more than one hundred thousand dollars a year, "
            "and the limit is now adjusted for inflation.",
         v=("flow", dict(a="IRA", b="CHARITY", label="DIRECT  (age 70 1/2+)")), pen=True),
    dict(vo="That money counts toward your R M D, but it never shows up in your income. "
            "Which means it can help protect your six thousand dollar senior bonus, and keep you under the Medicare surcharge line.",
         v=("icons", dict(items=[("check", "COUNTS AS RMD", "G"), ("shield", "NOT INCOME", "B"), ("medical", "LOWER IRMAA RISK", "R")])), pen=True),
    dict(vo="If you already give to your church or a charity every year, this is often a better way to do it than writing a check.",
         v=("compare", dict(left=("WRITE A CHECK", "TAXED", "R"), right=("QCD FROM IRA", "NOT TAXED", "G"))), pen=True),

    # ---------------------------------------------------------------- 10. CAPITAL GAINS
    dict(vo="Change number nine: the zero percent capital gains window. This is one of the best kept secrets in the tax code for retirees.",
         v=("title", dict(n="9", text="0% CAPITAL GAINS", color="G")), pen=True),
    dict(vo="If you sell investments you have held for more than a year, the profit is taxed at special rates: zero, fifteen, or twenty percent.",
         v=("rates", dict(items=[("0%", "G"), ("15%", "B"), ("20%", "R")], note="Held more than 1 year")), pen=True),
    dict(vo="And in twenty twenty-seven, the zero percent rate covers taxable income up to roughly fifty-one thousand dollars for singles, "
            "and roughly one hundred two thousand for married couples.",
         v=("table", dict(head=["", "0% UP TO", "15% UP TO"], rows=[["SINGLE", "~$51,000", "~$563,000"], ["MARRIED", "~$102,000", "~$633,600"]], hl=1)), pen=True),
    dict(vo="Remember our example couple with forty-six thousand four hundred of taxable income? They could sell investments with around fifty-five thousand dollars of gains "
            "and pay zero federal tax on those gains.",
         v=("bignum", dict(value="0% TAX", label="ON ~$55,000 OF GAINS", color="G", note="Example couple, if nothing else changes")), pen=True),
    dict(vo="Some retirees use this to reset the cost basis of their investments. They sell, pay nothing, and buy back, so future gains are smaller.",
         v=("flow", dict(a="SELL", b="BUY BACK", label="0% GAINS RESET")), pen=True),
    dict(vo="Just remember the earlier warning. Those gains still count in your modified adjusted gross income, so they can affect the senior bonus "
            "and Medicare. Run the numbers first.",
         v=("warning", dict(title="RUN THE NUMBERS", lines=["Gains raise MAGI", "Check bonus + IRMAA"])), pen=True),
    dict(vo="Also, the extra three point eight percent investment income tax still kicks in above two hundred thousand for singles and two hundred fifty thousand for couples. "
            "Those lines are not adjusted for inflation either.",
         v=("split", dict(left=("SINGLE", "$200,000", "R"), right=("JOINT", "$250,000", "R"))), pen=True),

    # ---------------------------------------------------------------- BONUS: ROTH + GIFTS
    dict(vo="Now let's talk about a bonus strategy that ties all of this together. The Roth conversion.",
         v=("title", dict(n="+", text="ROTH CONVERSIONS", color="B")), pen=True),
    dict(vo="A Roth conversion means moving money from a traditional IRA into a Roth IRA. You pay tax on it now, at today's rate. "
            "After that, it grows tax-free, and Roth IRAs have no required distributions for you.",
         v=("flow", dict(a="TRADITIONAL", b="ROTH IRA", label="PAY 12% NOW")), pen=True),
    dict(vo="The tax brackets from the twenty twenty-five law were made permanent. But nobody knows what future Congresses will do, "
            "and your own future RMDs could push you higher.",
         v=("photo", dict(img="capitol", caption="FUTURE RATES = UNKNOWN", side="right")), pen=False),
    dict(vo="So a lot of retirees use the room in the twelve percent bracket to convert a little each year. For example, ten thousand dollars a year, at twelve percent, is twelve hundred dollars of tax today.",
         v=("calc", dict(lines=["Convert          $10,000", "x 12%", "Tax today"], result="$1,200")), pen=True),
    dict(vo="But this is exactly where you need to be careful. Every dollar converted raises your income. It can reduce the senior bonus, "
            "make more Social Security taxable, and raise Medicare two years later.",
         v=("icons", dict(items=[("down", "LESS BONUS", "R"), ("ss", "MORE SS TAXED", "R"), ("medical", "IRMAA IN 2 YRS", "R")])), pen=True),
    dict(vo="So convert in small, planned amounts. Not in one big chunk. And ideally, with a tax professional running the numbers with you.",
         v=("photo", dict(img="couple_advisor", caption="SMALL, PLANNED STEPS", side="left")), pen=False),
    dict(vo="A quick word on gifts and estates. In twenty twenty-seven, you can give up to twenty thousand dollars per person, per year, "
            "to as many people as you like, without filing a gift tax return.",
         v=("gifts", dict(amount="EACH $20,000", n=3)), pen=True),
    dict(vo="A married couple can give forty thousand to each child or grandchild. And the estate tax exemption is now over fifteen million dollars per person, "
            "so most families will never owe federal estate tax.",
         v=("split", dict(left=("COUPLE, PER PERSON", "$40,000", "G"), right=("ESTATE EXEMPTION", "$15M+", "B"))), pen=True),

    # ---------------------------------------------------------------- MISTAKES
    dict(vo="Now, before we get to the scam warning, let me show you three costly mistakes retirees make with these new rules.",
         v=("title", dict(n="!", text="3 COSTLY MISTAKES", color="R")), pen=True),
    dict(vo="Mistake number one: not claiming the senior bonus at all. It is claimed on a new schedule attached to your Form ten forty, called Schedule One-A. "
            "If you do your own taxes, make sure your software asks about it. If someone prepares your return, ask them directly.",
         v=("doc", dict(title="SCHEDULE 1-A", sub="SENIOR DEDUCTION", stamp="DON'T MISS IT")), pen=True),
    dict(vo="Mistake number two: letting a one-time windfall land in a single year. Selling a rental property, cashing out a big piece of an IRA, "
            "and a large capital gain can all stack up. When you can, spread big moves across two or more tax years.",
         v=("warning", dict(title="ONE-TIME WINDFALL", lines=["Spread it over 2+ years", "Protect bonus + Medicare"])), pen=True),
    dict(vo="Mistake number three: forgetting about state taxes. Everything in this video is federal. Most states do not tax Social Security, "
            "but several still tax pensions and IRA withdrawals, and every state has its own rules.",
         v=("photo", dict(img="senior_bills", caption="CHECK YOUR STATE RULES TOO", side="right")), pen=False),
    dict(vo="And one more: the surviving spouse trap. After a spouse passes away, the survivor usually files as single in later years, "
            "with lower brackets and a lower phase-out line, even though the household income may not drop nearly as much. If that is your situation, plan ahead.",
         v=("compare", dict(left=("FILING JOINTLY", "$150,000", "B"), right=("FILING SINGLE", "$75,000", "R"))), pen=True),

    # ---------------------------------------------------------------- SCAM WARNING
    dict(vo="And before the checklist, I need to warn you about something. Every time new numbers come out, scammers come out too.",
         v=("photo", dict(img="phone_scam", caption="SCAM ALERT", side="right")), pen=False),
    dict(vo="The IRS will never call you demanding immediate payment. The IRS will never ask for gift cards, wire transfers, or crypto. "
            "And it will never threaten to have you arrested.",
         v=("never", dict(items=["Call demanding payment", "Ask for gift cards", "Threaten arrest"])), pen=True),
    dict(vo="The IRS usually contacts you first by mail. Social Security does not suspend your number. "
            "And no real agency will ever tell you to move your savings to keep them safe.",
         v=("icons", dict(items=[("mail", "IRS USES MAIL", "B"), ("shield", "NUMBER IS SAFE", "G"), ("bank", "DON'T MOVE SAVINGS", "R")])), pen=True),
    dict(vo="If someone pressures you to act within twenty-four hours, hang up. Then call the agency yourself, using the number on its official website.",
         v=("warning", dict(title="PRESSURE = SCAM", lines=["Hang up", "Call the official number"])), pen=True),

    # ---------------------------------------------------------------- CHECKLIST
    dict(vo="Alright. Here is your twenty twenty-seven checklist. Pause the video, grab a pen, and write these down.",
         v=("checklist", dict(title="2027 [65+] CHECKLIST", items=["", "", "", ""], stamp="2027")), pen=True),
    dict(vo="Number one. Check your new benefit. Log in to my Social Security, or read your COLA letter, and confirm your new monthly amount and your Medicare deduction.",
         v=("checklist", dict(title="2027 [65+] CHECKLIST", items=["Check new SS amount", "", "", ""], stamp="2027")), pen=True),
    dict(vo="Number two. Estimate your twenty twenty-seven income. Pensions, IRA withdrawals, required distributions, capital gains, and Social Security. "
            "Know where you stand compared with the seventy-five thousand and one hundred fifty thousand dollar lines.",
         v=("checklist", dict(title="2027 [65+] CHECKLIST", items=["Check new SS amount", "Estimate MAGI vs $75K / $150K", "", ""], stamp="2027")), pen=True),
    dict(vo="Number three. Fix your withholding. If your deduction is bigger, you may be over-withholding from your pension or IRA. "
            "Update your form W four P, or your Social Security withholding with form W four V.",
         v=("checklist", dict(title="2027 [65+] CHECKLIST", items=["Check new SS amount", "Estimate MAGI vs $75K / $150K", "Update W-4P / W-4V", ""], stamp="2027")), pen=True),
    dict(vo="Number four. Plan your R M D and charitable giving before December. If you give, consider a Q C D. "
            "And if you have room in the twelve percent bracket, talk to a professional about a small Roth conversion or harvesting zero percent gains.",
         v=("checklist", dict(title="2027 [65+] CHECKLIST", items=["Check new SS amount", "Estimate MAGI vs $75K / $150K", "Update W-4P / W-4V", "RMD + QCD + 12% room"], stamp="2027")), pen=True),
    dict(vo="And here are the dates. January twenty twenty-seven: your higher Social Security check arrives, and the new Medicare premium starts.",
         v=("timeline", dict(points=[("JAN", "2027"), ("DEC 31", "2027"), ("APR 15", "2028")], labels=["NEW CHECK + PART B", ""])), pen=True),
    dict(vo="December thirty-first, twenty twenty-seven: deadline for R M Ds, Q C Ds, and Roth conversions for the year. "
            "And April fifteenth, twenty twenty-eight: you file your twenty twenty-seven return with all these new deductions.",
         v=("timeline", dict(points=[("JAN", "2027"), ("DEC 31", "2027"), ("APR 15", "2028")], labels=["NEW CHECK + PART B", "RMD / QCD / ROTH  ->  FILE"])), pen=True),
    dict(vo="Let's recap the big three numbers. Single and sixty-five or older: twenty-four thousand seven hundred dollars before you owe federal income tax.",
         v=("bignum", dict(value="$24,700", label="SINGLE, 65+", color="B", note="2027")), pen=False),
    dict(vo="Married and both sixty-five or older: forty-eight thousand six hundred. And a three point six percent raise on your Social Security, "
            "minus six dollars fifty for Medicare.",
         v=("compare", dict(left=("COUPLE 65+", "$48,600", "R"), right=("SS RAISE", "+3.6%", "G"))), pen=True),
    dict(vo="This video is general education, not personal tax advice. Everyone's situation is different, so check with a tax professional, "
            "or the free IRS Tax Counseling for the Elderly program, before making big moves.",
         v=("photo", dict(img="couple_walk", caption="GENERAL INFO, NOT TAX ADVICE", side="right")), pen=False),
    dict(vo="If this helped you, share it with a friend or family member who is sixty-five or older. This is money that belongs to them, "
            "and most people have no idea it exists.",
         v=("photo", dict(img="grandparents", caption="SHARE WITH SOMEONE 65+", side="left")), pen=False),
    dict(vo="Subscribe so you do not miss the next update. And tell me in the comments: which of these twenty twenty-seven changes affects you the most? "
            "I read every one. Thank you for watching, and I will see you in the next video.",
         v=("end", dict(title="SENIOR NEWS", sub="SUBSCRIBE FOR 2027 UPDATES")), pen=True),
]
