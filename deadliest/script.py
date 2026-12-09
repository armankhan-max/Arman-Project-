"""The Deadliest Money Ever Printed: narration + on-screen captions.

SCENES = [(scene_id, chapter_or_None, [(narration, caption), ...]), ...]
Caption words wrapped in *stars* are highlighted.
"""

P = "[pengő](/pˈɛŋɡO/)"
MILP = "[milpengő](/mˈɪlpɛŋɡO/)"
BILP = "[bilpengő](/bˈɪlpɛŋɡO/)"
HAR = "[Harare](/həɹˈɑɹA/)"
DM = "[Deutsche](/dˈYʧə/) Marks"

SCENES = [
    ("budapest", "Money that dies", [
        ("Budapest. July, nineteen forty-six.", "Budapest · July 1946"),
        ("A man gets paid in the morning. And he doesn't walk to the shops. He runs.",
         "Paid in the morning. He *runs*."),
        ("Because by late that night, his wages will buy about half as much.",
         "By night: his wages buy *half* as much."),
        ("By the next morning, about a third.", "Next morning: about *a third*."),
        ("Nobody stole his money. Nobody taxed it. It just... died.", "Nobody stole it. It just *died*."),
    ]),
    ("still", None, [
        ("Money isn't supposed to do that. It's supposed to be the one thing that stays still, while everything "
         "else moves.", "Money is supposed to *stay still*."),
        ("But every so often in history, a country's money stops standing still, and starts falling. Faster. "
         "And faster. Until it hits zero.", "Sometimes it falls. Faster. Faster. *Zero.*"),
    ]),
    ("questions", None, [
        ("So how does a whole country's money die?", "How does money *die*?"),
        ("Why does it always seem to die the same way?", "Why always the *same way*?"),
        ("And what does it actually feel like, to be holding it when it does?", "What does it *feel* like?"),
    ]),
    ("promise", None, [
        ("Today, we're ranking the six deadliest currencies ever printed.",
         "The *6 deadliest* currencies ever printed"),
        ("Not by how much they were worth, but by how fast they died. By their half-life.",
         "Ranked by how fast they died: their *half-life*."),
        ("And number one is so extreme, its government ran out of names for its own numbers.",
         "#1 ran out of *names for numbers*."),
    ]),
    ("halflife", "The half-life of money", [
        ("In physics, a radioactive sample has a half-life: the time it takes for half of its atoms to decay.",
         "Half-life: the time for *half* to decay."),
        ("For uranium two thirty-eight, that's four and a half billion years. Some isotopes are half gone in "
         "less than a second.", "Uranium-238: *4.5 billion years*. Some isotopes: *under 1 second*."),
        ("Money has a half-life too. It's the time it takes for prices to double, because that's when your money "
         "buys half as much.", "Money's half-life = time for *prices to double*."),
        ("At two percent inflation, a dollar's half-life is about thirty-five years. Slow enough to ignore.",
         "2% a year → half-life ≈ *35 years*."),
        ("The money on this list had half-lives measured in days. And then, in hours.",
         "This list: *days*. Then *hours*."),
    ]),
    ("rules", None, [
        ("So here are the rules. Six currencies. Each one gets a timer: its half-life at the very worst moment.",
         "6 currencies. Each gets a timer: its *worst moment*."),
        ("The shorter the timer, the deadlier the money.", "Shorter timer = *deadlier* money."),
        ("Let's start the countdown.", ""),
    ]),
    ("china", "#6 · China, 1949", [
        ("Number six. China. Nineteen forty-nine.", ""),
        ("In August nineteen forty-eight, the government launched a brand-new currency: the gold yuan.",
         "August 1948: the *gold yuan* is born."),
        ("The name was a promise. People were ordered to hand over their gold, their silver and their foreign "
         "money, and take the new notes instead.", "Hand over your gold. Take the *paper*."),
        ("But the government was fighting a civil war, and it paid for that war the easiest way it could. "
         "It printed.", "A civil war, paid for with a *printing press*."),
        ("By the spring of nineteen forty-nine, prices were doubling every five days.",
         "Spring 1949: prices double every *5.3 days*."),
        ("The gold yuan didn't even last a year. And many historians believe its collapse helped cost that "
         "government the entire country.", "It lasted *under a year*."),
    ]),
    ("greece", "#5 · Greece, 1944", [
        ("Number five. Greece. Nineteen forty-four.", ""),
        ("The country was under occupation. Its food was taken, its trade was cut off, and it was forced to pay "
         "the costs of its own occupation.", "Food taken. Trade cut. Forced to *pay the occupiers*."),
        ("There was only one way to pay. Print.", "Only one way to pay: *print*."),
        ("By late nineteen forty-four, Greece was issuing a single banknote worth one hundred billion drachmas.",
         "1944: a *100,000,000,000* drachma note."),
        ("Prices were doubling every four and a quarter days.", "Prices double every *4.3 days*."),
        ("When the new drachma finally arrived, one new drachma was worth fifty billion of the old ones.",
         "1 new drachma = *50 billion* old ones."),
    ]),
    ("germany", "#4 · Germany, 1923", [
        ("Number four. The one everybody's heard of. Germany. Nineteen twenty-three.", ""),
        ("In January, a loaf of bread in Berlin cost about two hundred and fifty marks. By November, it cost two "
         "hundred billion.", "Bread: *250* marks → *200,000,000,000* marks."),
        ("Workers were paid twice a day, and rushed to spend their wages before the next price rise.",
         "Paid *twice a day*. Spend it before it dies."),
        ("People papered their walls with banknotes. Children built towers out of bundles of cash. And families "
         "burned money in their stoves, because it was cheaper than the wood it could buy.",
         "Cash as *wallpaper*. As toys. As *fuel*."),
        ("At the peak, prices were doubling every three point seven days.", "Prices double every *3.7 days*."),
        ("By the end, one US dollar was worth four point two trillion marks.",
         "$1 = *4,200,000,000,000* marks."),
    ]),
    ("feedback", "Why money dies", [
        ("Before we go further, here's the strange part. None of these governments wanted this to happen.",
         "Nobody *wanted* this."),
        ("So why couldn't they stop it? Physics has a perfect picture for it.", "So why couldn't they *stop* it?"),
        ("Hold a microphone close to a speaker. A tiny sound goes in, comes out louder, goes back in, and comes out "
         "louder again.", "Mic → speaker → mic → *louder*."),
        ("Within a second, a whisper becomes a scream. That's a feedback loop.",
         "A whisper becomes a scream: *feedback*."),
    ]),
    ("loop", None, [
        ("Hyperinflation is the same loop, built out of money.", "Hyperinflation: the same loop, made of *money*."),
        ("The government prints money to pay its bills. Prices rise.", "Print → *prices rise*."),
        ("People see prices rising, so they spend their money as fast as they can, before it loses more value. "
         "That pushes prices up even faster.", "Everyone spends faster → prices rise *faster*."),
        ("Now the government's bills are bigger. So it prints even more.", "Bigger bills → print *more*."),
        ("And here's the cruel part. Taxes arrive late. By the time a tax payment reaches the treasury, it's worth "
         "a fraction of what it was. So the government prints even more to fill the gap.",
         "Taxes arrive late, and *worth less*."),
        ("Each trip around the loop comes back louder. And once the loop is stronger than the brakes, there's no "
         "turning back.", "Louder every lap. Then: *no brakes*."),
    ]),
    ("subscribe", None, [
        ("By the way, if you're enjoying this, subscribing is the easiest way to help us make more videos like it. "
         "It's free. And unlike these currencies, it won't lose value overnight.",
         "Subscribing is free. It won't lose value *overnight*."),
        ("Now, back to the countdown. Because from here on, the timers stop counting days.",
         "From here on, the timers stop counting *days*."),
    ]),
    ("yugo", "#3 · Yugoslavia, 1994", [
        ("Number three. Yugoslavia. Nineteen ninety-four.", ""),
        ("War, sanctions, and a government that kept printing money to pay for both.",
         "War. Sanctions. *Printing*."),
        ("The central bank issued a five hundred billion dinar note. Within weeks, it was almost worthless.",
         "A *500,000,000,000* dinar note."),
        ("Prices in the shops changed through the day, and many people stopped using dinars at all. The real "
         "prices were in " + DM + ".", "The real prices: *Deutsche Marks*."),
        ("In January nineteen ninety-four, prices were doubling every thirty-four hours.",
         "Prices double every *34 hours*."),
        ("Your money's half-life was now shorter than a weekend.", "Half-life: shorter than *a weekend*."),
    ]),
    ("zim", "#2 · Zimbabwe, 2008", [
        ("Number two. Zimbabwe. Two thousand and eight.", ""),
        ("Farm output collapsed, the economy shrank, and the central bank printed money to cover the government's "
         "spending.", "Farms collapse. Economy shrinks. *Print*."),
        ("The official inflation rate reached two hundred and thirty-one million percent. Economists who measured "
         "it later put the peak at about eighty-nine sextillion percent.",
         "Official: *231 million %*. Estimated peak: *89.7 sextillion %*."),
        ("The country printed a one hundred trillion dollar note. That's a one, followed by fourteen zeros.",
         "A *$100,000,000,000,000* note."),
        ("In November two thousand and eight, prices doubled roughly every twenty-five hours.",
         "Prices double every *24.7 hours*."),
        ("In two thousand and nine, Zimbabwe gave up, and let people use foreign currencies instead. And as "
         "unbelievable as all of that sounds, it's only number two.",
         "2009: abandoned. And it's only *#2*."),
    ]),
    ("hungary", "#1 · Hungary, 1946", [
        ("Number one. The deadliest money ever printed. Hungary. Nineteen forty-six.", ""),
        ("The war had wrecked the country's factories, railways and bridges, and Hungary owed huge reparations.",
         "Factories. Railways. Bridges: *destroyed*."),
        ("The government printed to keep things running, and the " + P + " began to fall.",
         "Print → the *pengő* falls."),
        ("Then it fell faster than any money in history. By July nineteen forty-six, prices were tripling every "
         "single day.", "July 1946: prices *triple every day*."),
        ("They doubled every fifteen hours.", "Prices double every *15 hours*."),
    ]),
    ("zeros", None, [
        ("The numbers got so big, the government invented new names for them. First the " + MILP + ": a million "
         + P + ". Then the " + BILP + ": a million million.",
         "New units: *milpengő* (10⁶) and *bilpengő* (10¹²)."),
        ("Hungary issued the largest banknote in history: one hundred million " + BILP + ". That's one hundred "
         "quintillion " + P + ". A one, followed by twenty zeros.",
         "The largest banknote ever: *10²⁰* pengő."),
        ("Street sweepers brushed banknotes off the pavement, like dead leaves.",
         "Swept off the streets like *dead leaves*."),
        ("When the new currency, the forint, arrived in August, one forint was worth four hundred octillion "
         + P + ". A four, followed by twenty-nine zeros.", "1 forint = *4 × 10²⁹* pengő."),
    ]),
    ("catch", "The catch", [
        ("But here's the catch. Every one of these disasters ended the same way. And it didn't take decades.",
         "Every one ended the *same way*."),
        ("Hungary's forint arrived on the first of August, nineteen forty-six, and prices calmed within weeks. "
         "That same forint is still Hungary's money today.", "The forint calmed prices in *weeks*. Still in use."),
        ("Germany's new money stopped its inflation in a matter of weeks, too. So did Yugoslavia's.",
         "Germany 1923. Yugoslavia 1994. *Weeks*."),
        ("In a nuclear reactor, a chain reaction is tamed with control rods. Push them in, they soak up the "
         "neutrons, and the reaction calms down.", "Reactors are tamed with *control rods*."),
        ("For money, the control rods are simple to describe, and painful to do. Stop printing. Tie the new money "
         "to something people trust. And prove it, day after day.",
         "Stop printing. *Anchor* it. *Prove* it."),
    ]),
    ("twist", "The twist", [
        ("And here's the twist. These collapses don't build up slowly, like a leaky tyre. They behave more like "
         "water coming to a boil.", "Not a slow leak. A *boil*."),
        ("Heat water from twenty degrees to ninety-nine, and nothing dramatic happens. Add one more degree, and "
         "everything changes at once.", "20° to 99°: calm. *100°*: everything changes."),
        ("Money runs on trust. While people trust it, they hold it, and it stays calm. But past a certain point, "
         "everyone tries to get rid of it at the same moment.", "Past a point, *everyone* lets go at once."),
        ("Physicists call that a phase transition. In economics, it's the moment money stops being money, and "
         "becomes paper.", "A *phase transition*: money → paper."),
        ("Which means the scariest thing about every currency on this list is this: a few years earlier, each one "
         "looked perfectly normal.", "A few years earlier, each one looked *normal*."),
    ]),
    ("recap", "Bringing it together", [
        ("So let's bring it all together.", ""),
        ("Six currencies. Six timers. Five point three days in China. Four point three in Greece. Three point seven "
         "in Germany.", "China *5.3 d* · Greece *4.3 d* · Germany *3.7 d*"),
        ("Thirty-four hours in Yugoslavia. Twenty-five in Zimbabwe. And fifteen hours in Hungary.",
         "Yugoslavia *34 h* · Zimbabwe *25 h* · Hungary *15 h*"),
        ("Every one started with a government that needed more money than it had, and a printing press that made "
         "the problem feel free.", "A press that made the problem feel *free*."),
        ("Every one ran on the same feedback loop. And every one ended when someone finally pushed the control "
         "rods back in.", "Same loop. Same *control rods*."),
    ]),
    ("ending", "A thought to leave you with", [
        ("Here's a thought to leave you with.", ""),
        ("The money in your pocket has a half-life too. For most of us, it's decades. Slow enough that we never "
         "hear it ticking.", "Your money has a half-life too: *decades*."),
        ("The people of Budapest, Berlin and " + HAR + " once held money that felt just as solid.",
         "Budapest. Berlin. Harare. It felt *solid* too."),
        ("Money isn't a thing. It's an agreement. And the deadliest money ever printed was simply what's left "
         "when that agreement breaks.", "Money isn't a thing. It's an *agreement*."),
        ("Which story shocked you the most? Tell us in the comments. Thanks for watching, and see you next time.",
         "Which one shocked you most?"),
    ]),
]
