"""Episode 01 script: "Your Money in 2050 If We Get AI Wrong".

Each scene is one visual setting. Each line is one narrated sentence (one TTS clip, one subtitle).
A line is either a plain string, or a tuple (display_text, tts_text) when the voice needs a different
spelling than the subtitle (numbers, years, abbreviations). A line may end with "|p=0.8" to set the
pause after it (seconds). Default pause is 0.35 s; scene ends add 0.6 s.

All "Back in the twenties" facts are real and sourced in SOURCES.md.
"""

TITLE = "Your Money in 2050 If We Get AI Wrong"

SCENES = [
    # ------------------------------------------------------------------ COLD OPEN
    dict(id="open_title", hud=("MONDAY · 6:58 AM", ""), lines=[
        ("This is your money in 2050, if we get AI wrong.", "This is your money in twenty fifty, if we get A.I. wrong.|p=0.7"),
        "Odds are, you'll live to see it.|p=0.6",
        ("Superintelligence came. It worked perfectly.", "Superintelligence came. It worked, perfectly.|p=0.45"),
        "Just not for you.|p=0.9",
    ]),
    dict(id="open_room", hud=("MONDAY · 7:00 AM", "PART 1 · THE WALLET"), lines=[
        "You wake up to the only sound you still hear every morning.",
        "A payment notice.|p=0.6",
        "Your grandson is holding your old wallet.",
        "Cracked leather, stuffed with paper.|p=0.5",
        "What was this for?|p=0.6",
        "You try to explain. It held the money you earned. From a job.|p=0.5",
        "He thinks you're joking.",
        "He has never met anyone who earns money from a job.|p=0.6",
        "And here's the part that should scare you.",
        "He isn't rich, either.|p=0.7",
        "So where did all the money go?",
        "Let's follow it. One hour at a time.|p=0.9",
    ]),
    # ------------------------------------------------------------------ PART 2: THE STIPEND
    dict(id="street_morning", hud=("MONDAY · 7:30 AM", "PART 2 · THE STIPEND"), lines=[
        "You open the front door.",
        "It's your street. Same houses. Same corner.",
        "But every window glows the same blue, and nobody leaves for work.|p=0.5",
        "There is no work to leave for.|p=0.7",
        "In your old life, the end of the month was payday.",
        "Here, it's the day the stipend lands.|p=0.4",
        ("1,100 credits. Flat. The same for everyone on the street.", "Eleven hundred credits. Flat. The same for everyone on the street.|p=0.5"),
        "It covers food. Mostly.|p=0.8",
    ]),
    dict(id="jobs_taken", hud=("MONDAY · 7:30 AM", "PART 2 · THE STIPEND"), lines=[
        "The paperwork. The customer calls. The code. The contracts. The diagnoses.",
        "The machines took those first.|p=0.4",
        "Not the hard jobs. The well-paid ones.|p=0.8",
    ]),
    dict(id="warnings", hud=("MONDAY · 7:30 AM", "PART 2 · THE STIPEND"), lines=[
        "Back in the twenties, the warnings were already on paper.|p=0.5",
        ("The IMF said almost 40% of jobs on Earth were exposed to AI.", "The I.M.F. said almost forty percent of jobs on Earth were exposed to A.I."),
        ("In rich countries, 60%.", "In rich countries, sixty percent.|p=0.5"),
        ("Goldman Sachs put it at the equivalent of 300 million full-time jobs.", "Goldman Sachs put it at the equivalent of three hundred million full-time jobs.|p=0.5"),
        "And the head of one of the biggest AI labs warned it could wipe out half of all entry-level white-collar jobs.|p=0.7",
        "Most people heard those numbers and went back to work.",
        "Because new jobs always came.",
        "They did this time, too.|p=0.5",
        "For a while.|p=1.0",
    ]),
    dict(id="gigs", hud=("MONDAY · 7:30 AM", "PART 2 · THE STIPEND"), lines=[
        "The forecasts in your day were hopeful.",
        ("The World Economic Forum expected 170 million new jobs by 2030, and 92 million lost.", "The World Economic Forum expected a hundred and seventy million new jobs by twenty thirty, and ninety-two million lost.|p=0.5"),
        "More created than destroyed.|p=0.5",
        "Then the machines learned the new jobs, too.|p=0.5",
        "Every time a new kind of work appeared, a model could do it a few months later.",
        "For less.|p=0.7",
        "So you did what everyone did. You picked up gigs.",
        "Driving. Delivering. Writing. Designing.|p=0.5",
        "But every gig had a bidder you couldn't see.",
        "A machine that never sleeps, asking for a fraction of a cent.|p=0.7",
        "You didn't lose your job in one day.",
        "You lost it a few dollars at a time.|p=1.0",
    ]),
    # ------------------------------------------------------------------ PART 3: THE OWNERS
    dict(id="datacenter", hud=("MONDAY · 9:00 AM", "PART 3 · THE BUILDING ON THE HILL"), lines=[
        "So if nobody earns a salary, where does the money go?|p=0.5",
        "Look up at the hill.",
        "A grey building with no windows. It hums all night.|p=0.4",
        "It employs eleven people.",
        "It earns more than the whole town.|p=0.6",
        "Every task this town used to be paid for now flows up that hill.",
        "And from there, to whoever owns it.|p=0.8",
    ]),
    dict(id="owners", hud=("MONDAY · 9:00 AM", "PART 3 · THE BUILDING ON THE HILL"), lines=[
        "That's the part nobody explained to you in your day.|p=0.4",
        "When machines do the work, the money doesn't go to workers.",
        "It goes to owners.|p=0.7",
        "And in the twenties, the owning was already lopsided.|p=0.4",
        ("The richest 10% of American households held close to 90% of all stocks.", "The richest ten percent of American households held close to ninety percent of all stocks.|p=0.5"),
        "Workers' share of national income had been sliding for decades.|p=0.5",
        ("Then a single chip company became worth 4 trillion dollars.", "Then a single chip company became worth four trillion dollars."),
        "The first in history.|p=0.7",
        "The machines didn't steal anything.",
        "They just made the line between owners and everybody else permanent.|p=1.0",
    ]),
    # ------------------------------------------------------------------ PART 4: THE RENT
    dict(id="rent", hud=("MONDAY · 11:00 AM", "PART 4 · THE PRICE OF YOU"), lines=[
        "Your rent changed again this morning.",
        "It changes every morning.|p=0.5",
        "An algorithm sets it.",
        "It knows your stipend to the last credit.",
        "It knows exactly how much you can pay.",
        "So that's what it charges.|p=0.7",
        "Everything is priced that way now. Groceries. Insurance. The bus.|p=0.4",
        "Not what it costs.",
        "What you can bear.|p=0.8",
    ]),
    dict(id="rent_fact", hud=("MONDAY · 11:00 AM", "PART 4 · THE PRICE OF YOU"), lines=[
        "Back in the twenties, it had already started.|p=0.4",
        "The U.S. Justice Department sued a company whose software helped landlords set their rents.",
        "The charge: it helped landlords push rents up together.|p=0.6",
        "In your day, that was a lawsuit.",
        "Here, it's simply how prices work.|p=1.0",
    ]),
    # ------------------------------------------------------------------ PART 5: THE SAVINGS
    dict(id="savings", hud=("MONDAY · 1:00 PM", "PART 5 · THE SAVINGS"), lines=[
        "So you did the sensible thing. You saved.|p=0.4",
        "Your whole life. Every month. A careful little pile.|p=0.6",
        "Here's what happened to it.|p=0.6",
        "When machines can make almost anything, the things they can't make get expensive.",
        "Land. Water. Power. The building on the hill.|p=0.5",
        "Those were owned.",
        "Your savings account wasn't any of those.|p=0.5",
        "Cash sat still while everything worth owning ran away from it.|p=0.8",
    ]),
    dict(id="pension", hud=("MONDAY · 1:00 PM", "PART 5 · THE SAVINGS"), lines=[
        "And the pension?",
        "It was built on a promise. Young workers pay for old ones.|p=0.5",
        "Fewer workers. Fewer paychecks.",
        "The promise ran dry.|p=0.7",
        "Your grandson learned about money in one school lesson.",
        "The word salary is in the history unit.|p=1.0",
    ]),
    dict(id="subscribe_mid", hud=("MONDAY · 1:00 PM", "PART 5 · THE SAVINGS"), lines=[
        "This channel exists for one reason.",
        "So that when superintelligence arrives, nobody ends up on the wrong side of it.|p=0.4",
        "Want that too?",
        "Then subscribe.|p=1.0",
    ]),
    # ------------------------------------------------------------------ PART 6: THE SCORE
    dict(id="score", hud=("MONDAY · 3:00 PM", "PART 6 · THE NUMBER"), lines=[
        "Every person on your street has a number.|p=0.4",
        "Not a credit score. Something bigger.",
        "An AI reads everything you've ever bought, said and searched.",
        "Then it decides what you're worth.",
        "To a lender. To an insurer. To a landlord.|p=0.6",
        "Your number dropped last week.",
        "Nobody can tell you why. Not even the company.",
        "The model just decided.|p=0.6",
        "You can't argue with it.",
        "There's no one left to argue with.|p=0.9",
    ]),
    dict(id="helpline", hud=("MONDAY · 3:00 PM", "PART 6 · THE NUMBER"), lines=[
        "The customer service line is a machine too.|p=0.5",
        "Back in the twenties, one payments company said its AI assistant was already doing the work of seven hundred customer service agents.",
        "In its first month.|p=0.6",
        "That was the beginning of never talking to a human again.|p=1.0",
    ]),
    # ------------------------------------------------------------------ PART 7: THE OTHER TOWN
    dict(id="other_town", hud=("MONDAY · 6:00 PM", "PART 7 · ACROSS THE RIVER"), lines=[
        "At sunset, you can see it.",
        "Across the river. The other town.|p=0.5",
        "Same machines. Same superintelligence.|p=0.5",
        "But there, every citizen owns a share of the machines.",
        "Every month, a dividend.|p=0.7",
        "Back in the twenties, the people building AI were already describing this fork.",
        "One lab chief wrote about a fund that would give every adult a share of the biggest companies and the land.",
        "Paid out every year.|p=0.6",
        "Some countries listened.",
        "Yours argued about it. For too long.|p=0.7",
        "The machines were the same on both sides of the river.",
        "The difference was a decision.",
        "Who owns them.|p=1.1",
    ]),
    # ------------------------------------------------------------------ PART 8: THE WALLET (ending)
    dict(id="ending", hud=("MONDAY · 8:00 PM", "PART 8 · THE QUESTION"), lines=[
        "Your grandson sits down beside you, the wallet still in his hand.|p=0.5",
        "If you knew it was coming, why didn't you do anything?|p=0.7",
        "You try to explain.",
        "Everyone was busy.",
        "The numbers sounded far away.",
        ("2050 felt like science fiction.", "Twenty fifty felt like science fiction.|p=0.6"),
        "He listens the way you'd listen to a story about people who saw a flood coming, and kept building by the river.|p=1.0",
    ]),
    dict(id="not_yet", hud=("TODAY", "IT ISN'T 2050"), lines=[
        ("But here's the thing. It isn't 2050.", "But here's the thing. It isn't twenty fifty.|p=0.6"),
        "It's now.|p=0.9",
        "Nothing in this story is settled.",
        "Every warning in it was real.",
        "And every one of them can still be answered.|p=0.6",
        "By what you learn.",
        "By what you own, even a small piece.",
        "And by what you vote for, when someone asks who all this is for.|p=0.8",
        "The machines will make the money either way.",
        "The only question left is whose name is on it.|p=1.0",
    ]),
    dict(id="outro", hud=("MONDAY · 8:30 PM", "PART 8 · THE QUESTION"), lines=[
        "This channel exists so the answer is, everybody's.",
        "If you want that too, subscribe.|p=0.9",
        "Your grandson opens the old wallet.",
        "Inside, a single paper banknote from your day.|p=0.5",
        "He holds it up to the light like it's treasure.|p=0.7",
        "To him, it is.|p=2.0",
    ]),
]
