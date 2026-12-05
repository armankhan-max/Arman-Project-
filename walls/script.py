"""Narration script for "Atoms Are 99.9999% Empty... So Why Can't You Walk Through Walls?"

Each beat = (scene_id, [sentences]). A scene_id names a drawing function in scenes.py.
Captions on screen are the sentences themselves (shortened automatically if long).
'||' after a sentence = longer pause (paragraph break).
"""

BEATS = [
    # ------------------------------------------------------------------ HOOK
    ("hand_wall", [
        "Put your hand flat against a wall and push.",
        "Nothing happens. The wall pushes back, and your hand stops.",
        "It's one of the most ordinary things in the world. ||",
    ]),
    ("zoom_atoms", [
        "But here's the strange part.",
        "Your hand is made of atoms. So is the wall.",
        "And atoms are almost completely empty.",
    ]),
    ("salt_grain", [
        "Not a little bit empty.",
        "If you could squeeze all the empty space out of every atom in your body, what was left would be far smaller than a grain of salt.",
        "Too small to see.",
    ]),
    ("sugar_cube", [
        "And if you did the same for every human being on Earth, all eight billion of us would fit into something about the size of a sugar cube. ||",
    ]),
    ("questions", [
        "So if atoms are mostly nothing, and your hand is mostly nothing, and the wall is mostly nothing, why can't nothing pass through nothing?",
        "Why does your hand stop?",
        "Why don't you sink through the floor?",
        "Why doesn't your chair swallow you whole? ||",
    ]),
    ("school_answer", [
        "The answer most of us learn at school is simple. Electrons repel each other.",
        "And that's part of the truth. But it isn't the whole truth.",
    ]),
    ("teaser", [
        "The real reason involves one of the strangest rules in the universe.",
        "A rule that holds up dying stars,",
        "explains why you have never truly touched anything,",
        "and is the only reason matter takes up space at all. ||",
    ]),
    ("promise", [
        "In this video, we're going to find out what's really stopping your hand, step by step.",
        "By the end, you'll see a wall, a table, even your own body, in a completely different way.",
        "Let's start with a man who fired bullets at a sheet of gold. ||",
    ]),
    # ------------------------------------------------------------ RUTHERFORD
    ("electron_1897", [
        "At the start of the twentieth century, nobody knew what an atom looked like on the inside.",
        "Scientists knew that atoms contained tiny negative particles called electrons, discovered in 1897.",
        "And since atoms are neutral overall, there had to be some positive stuff in there too, to balance them out. ||",
    ]),
    ("plum_pudding", [
        "The most popular idea was called the plum pudding model.",
        "The atom was pictured as a soft ball of positive charge, with electrons dotted through it like raisins in a cake.",
        "Solid, all the way through. ||",
    ]),
    ("manchester_1909", [
        "In 1909, in a laboratory in Manchester, two young scientists, Hans Geiger and Ernest Marsden, working under the physicist Ernest Rutherford, put that idea to the test.",
        "They took a sheet of gold, hammered so thin it was only a few hundred atoms thick.",
        "And they fired tiny particles at it. Alpha particles, shooting out of a radioactive source at around fifteen thousand kilometres per second. ||",
    ]),
    ("foil_pass", [
        "If atoms really were soft puddings, the alpha particles should have punched straight through, maybe wobbling slightly.",
        "And almost all of them did. They sailed through as if the gold wasn't even there. ||",
    ]),
    ("foil_bounce", [
        "But a very small number did something nobody expected.",
        "About one in every eight thousand bounced back.",
        "They hit something, and came flying back towards the source. ||",
    ]),
    ("tissue_paper", [
        "Rutherford was stunned.",
        "He later said it was almost as incredible as if you had fired a huge artillery shell at a piece of tissue paper, and it had come back and hit you. ||",
    ]),
    ("nucleus_reveal", [
        "By 1911, he had worked out what it meant.",
        "Almost all of an atom's mass, and all of its positive charge, must be packed into a tiny, dense core at the very centre.",
        "He called it the nucleus.",
        "The rest of the atom was almost entirely empty space, with the electrons somewhere far out in it.",
        "Most alpha particles passed straight through the emptiness. Only the rare few that came close to a nucleus were thrown back. ||",
    ]),
    # ----------------------------------------------------------------- SCALE
    ("blueberry", [
        "So just how empty is an atom?",
        "Let's take the simplest one, hydrogen. A single proton at the centre, and a single electron.",
        "If the nucleus of a hydrogen atom were the size of a blueberry, the electron would typically be found about three hundred metres away.",
        "That's three football pitches laid end to end.",
        "And in between? Nothing. No air. No material. Just empty space. ||",
    ]),
    ("empty_percent", [
        "In terms of volume, the nucleus takes up about one millionth of a billionth of the atom.",
        "That means an atom is about ninety nine point nine nine nine nine nine nine nine nine nine nine nine nine nine nine percent empty.",
        "And yet that tiny nucleus holds more than ninety nine point nine percent of the atom's mass. ||",
    ]),
    ("wall_atoms", [
        "So when you look at a solid brick wall, what you're really looking at is a vast, empty scaffold.",
        "Tiny specks of mass, separated by enormous gaps, with clouds of electrons spread thinly between them.",
        "And that's what makes the sugar cube possible.",
        "As we'll see later, the universe actually does this. There are objects out there where the empty space really has been crushed out of atoms.",
        "But first, the obvious question. If atoms are this empty, how does anything feel solid at all? ||",
    ]),
    # ------------------------------------------------------------ ELECTRONS
    ("solar_atom", [
        "To answer that, we need to fix one picture that's stuck in almost everyone's head.",
        "You've probably seen atoms drawn like tiny solar systems, with electrons circling the nucleus like planets around the Sun.",
        "It's a lovely picture. It's also wrong. And the reason it's wrong is the key to everything. ||",
    ]),
    ("spiral_death", [
        "In the 1910s, physicists realised there was a serious problem with the planet picture.",
        "An electron moving in a circle is constantly changing direction, and an accelerating electric charge should give off light.",
        "Giving off light means losing energy. So an orbiting electron should spiral inwards and crash into the nucleus.",
        "The calculation says this would happen in a tiny fraction of a billionth of a second. ||",
    ]),
    ("collapse_universe", [
        "If that were true, every atom in the universe would collapse almost instantly.",
        "There would be no chemistry. No planets. No you.",
        "But atoms are clearly stable. Many of them have lasted for billions of years.",
        "So something about the picture had to be wrong. ||",
    ]),
    ("electron_cloud", [
        "The answer came from quantum mechanics.",
        "An electron isn't a tiny ball following a neat path.",
        "It's better described as a cloud. A spread out wave that tells you where you're likely to find it.",
        "Physicists call this cloud an orbital. Where the cloud is bright, the electron is likely to be found. Where it's faint, it's unlikely. ||",
    ]),
    ("uncertainty", [
        "And here's the important part.",
        "There's a rule in quantum mechanics called the uncertainty principle.",
        "Roughly, it says that the more tightly you squeeze a particle into a small space, the more wildly it has to move.",
        "If the electron fell into the nucleus, it would be squeezed into an incredibly tiny space, and its energy of motion would shoot up.",
        "So the electron settles at a balance point. Close enough to be held by the nucleus, but spread out enough not to be squeezed.",
        "That balance sets the size of every atom. ||",
    ]),
    ("fuzzy_question", [
        "So the outside of an atom isn't a hard shell. It's a fuzzy region of probability.",
        "Which makes our question even more puzzling.",
        "How can a fuzzy cloud of almost nothing stop your hand? ||",
    ]),
    # ------------------------------------------------------- ELECTRIC FORCE
    ("repel", [
        "Let's start with the answer most of us learn at school.",
        "The outside of every atom is covered in electrons, and electrons carry a negative charge.",
        "Like charges repel.",
        "So when your hand gets close to the wall, the electrons on the outside of your atoms push against the electrons on the outside of the wall's atoms. ||",
    ]),
    ("magnet_strength", [
        "And the electric force is astonishingly strong.",
        "Between two protons, it's about a trillion trillion trillion times stronger than gravity.",
        "It's the reason a tiny fridge magnet can hold up a sheet of paper against the pull of the entire planet. ||",
    ]),
    ("neutral_atoms", [
        "So it's tempting to stop there. Electrons repel electrons. Case closed.",
        "But there's a problem.",
        "Atoms aren't just electrons. Every atom also has a positive nucleus, and overall, the atom is neutral.",
        "From the outside, the positive and negative charges almost cancel out.",
        "In fact, as two atoms get close, the electrons of one atom are attracted to the nucleus of the other.",
        "That attraction is exactly how atoms stick together to make molecules. ||",
    ]),
    ("collapse_matter", [
        "And physicists have shown something surprising.",
        "If electric forces were the only thing at work, matter would not be stable.",
        "Pile enough atoms together, and the attractions would win.",
        "The atoms would squeeze closer and closer, and everything would collapse.",
        "Walls, hands, planets. All of it would shrink into a dense, crushed lump.",
        "So something else must be stopping it. And it isn't a force at all. At least, not in the usual sense. ||",
    ]),
    ("subscribe", [
        "But before we meet it, a quick favour.",
        "If you're enjoying this, and you'd like more videos that make the strangest parts of physics feel simple, consider subscribing and turning on notifications.",
        "It genuinely helps a new channel grow, and it means you won't miss the next one.",
        "Okay. Let's meet the rule. ||",
    ]),
    # ------------------------------------------------------------------ PAULI
    ("pauli_1925", [
        "In 1925, a twenty five year old Austrian physicist named Wolfgang Pauli discovered a rule that changed everything.",
        "It's called the exclusion principle.",
        "And it says this. No two electrons can be in exactly the same quantum state, at the same time, in the same place. ||",
    ]),
    ("hotel", [
        "Here's one way to picture it.",
        "Think of an atom as a hotel, with floors of rooms around the nucleus.",
        "Each room can hold at most two electrons, and only if they spin in opposite directions.",
        "Once the rooms on the lower floors are full, any new electron has to go to a higher floor.",
        "And the higher floors cost more energy. ||",
    ]),
    ("periodic", [
        "This one rule is why atoms have structure.",
        "It's why chemistry works, and why the periodic table looks the way it does.",
        "Without it, every electron would crowd into the lowest room, and every element would behave almost the same. ||",
    ]),
    ("overlap", [
        "Now, back to your hand.",
        "As the atoms in your hand approach the atoms in the wall, their electron clouds begin to overlap.",
        "In that overlapping region, the electrons from your hand and the electrons from the wall would be trying to fill the same rooms.",
        "And Pauli says no.",
        "To squeeze any closer, electrons have to be pushed up into higher energy states. And that costs energy.",
        "More and more energy, the harder you push. ||",
    ]),
    ("pauli_push", [
        "You feel that cost as a push back.",
        "Physicists call it Pauli repulsion, or degeneracy pressure.",
        "Together with the electric force, it's what makes the wall feel hard.",
        "It's not that electrons are hard. It's that they refuse to share. ||",
    ]),
    ("dyson_1967", [
        "In 1967, the physicists Freeman Dyson and Andrew Lenard proved this with mathematics.",
        "They showed that without the exclusion principle, ordinary matter would collapse.",
        "Pauli's rule isn't carried by any particle. It isn't pulling or pushing in the usual way.",
        "It's simply a rule about how identical particles are allowed to behave.",
        "And yet, it's the reason your hand stops at the wall. ||",
    ]),
    # ------------------------------------------------------------- NEVER TOUCH
    ("never_touch", [
        "Which leads to a strange conclusion.",
        "When you press on the wall, the nuclei in your hand never get anywhere near the nuclei in the wall.",
        "What you feel is the push of electron clouds against electron clouds.",
        "Nerve endings in your skin detect that push, and send a signal to your brain, which reads it as solid. ||",
    ]),
    ("touch_meaning", [
        "So have you ever really touched anything?",
        "If touching means your atoms meeting the atoms of something else, then no. Never.",
        "If it means your electron clouds pressing against another object's electron clouds, then that's all touching has ever been. ||",
    ]),
    ("chair_hover", [
        "The same is true right now, wherever you're sitting.",
        "You aren't really resting on your chair in the way it feels.",
        "You're being held up by trillions of electrons, all refusing to share their rooms. ||",
    ]),
    # ------------------------------------------------------------------ STARS
    ("push_harder", [
        "So Pauli's rule holds your hand against a wall.",
        "But what happens if you push harder? Much, much harder?",
        "The universe has already run that experiment for us, inside dying stars. ||",
    ]),
    ("star_balance", [
        "A star like the Sun spends its life in a balancing act.",
        "Gravity pulls everything inwards, while the heat of nuclear fusion in the core pushes outwards.",
        "But eventually, the fuel runs out. The heat fades. And gravity begins to win. ||",
    ]),
    ("white_dwarf", [
        "The core of the star collapses, squeezing its atoms closer and closer.",
        "So what finally stops it? Not heat. Not the electric force.",
        "It's Pauli's rule. The electrons are packed so tightly that they can't share states, and they push back.",
        "The result is a white dwarf. Roughly the mass of the Sun, crushed into a ball about the size of the Earth.",
        "A single teaspoon of it would weigh about as much as an elephant. ||",
    ]),
    ("chandrasekhar", [
        "In 1930, a nineteen year old Indian student named Subrahmanyan Chandrasekhar was on a ship sailing from India to England.",
        "During that voyage, he worked out something remarkable.",
        "Pauli's pressure has a limit.",
        "If a dead star's core is more than about one point four times the mass of the Sun, even the electrons can't hold it up.",
        "Decades later, that idea helped win him the Nobel Prize. ||",
    ]),
    ("neutron_star", [
        "Beyond that limit, gravity crushes the electrons into the protons, turning them into neutrons.",
        "The empty space inside the atoms is finally squeezed out.",
        "What's left is a neutron star. More mass than the Sun, packed into a ball about twenty kilometres across. The size of a city.",
        "A teaspoon of neutron star would weigh billions of tonnes.",
        "And even here, what holds it up is partly the very same rule. Neutrons obey Pauli's principle too. ||",
    ]),
    ("sugar_callback", [
        "This is the sugar cube idea, made real.",
        "A neutron star is what matter looks like when the emptiness is removed.",
        "And if even that isn't enough to stop gravity, nothing can. The star collapses into a black hole. ||",
    ]),
    # -------------------------------------------------------------- NEUTRINOS
    ("glass_light", [
        "But here's another twist. For some things, you really are mostly empty.",
        "Light passes straight through glass, because the electrons in glass can't absorb visible light. ||",
    ]),
    ("neutrinos", [
        "And then there are neutrinos. Ghostly particles made in huge numbers by the Sun.",
        "Right now, around sixty billion of them are passing through every square centimetre of your body, every second.",
        "Almost all of them pass straight through the entire Earth without hitting a thing.",
        "Neutrinos don't feel the electric force, so electron clouds mean nothing to them.",
        "For a neutrino, a wall really is almost entirely empty. ||",
    ]),
    ("who_asks", [
        "So solid isn't something a wall simply is.",
        "It depends on who is asking. ||",
    ]),
    # -------------------------------------------------------------- TUNNELING
    ("tunnel_intro", [
        "So could you ever walk through a wall?",
        "Quantum mechanics has one more surprise. It's called tunnelling.",
        "A particle facing a barrier it doesn't have enough energy to cross can sometimes simply appear on the other side. ||",
    ]),
    ("tunnel_real", [
        "This isn't science fiction. It happens all the time.",
        "The Sun shines because protons in its core tunnel close enough to each other to fuse.",
        "And the memory chips in your phone store information using electrons that tunnel through thin barriers. ||",
    ]),
    ("tunnel_you", [
        "But the chance of tunnelling drops dramatically as things get heavier and barriers get thicker.",
        "For a single electron, it's routine.",
        "For you, every one of your octillions of particles would have to tunnel at once, in exactly the right way.",
        "You could walk into a wall every second since the Big Bang, and you would almost certainly never pass through even once.",
        "So, technically, the chance isn't zero. But in practice, it's never going to happen. ||",
    ]),
    # ------------------------------------------------------------------ RECAP
    ("recap", [
        "So let's bring it all together.",
        "Rutherford showed that atoms are almost entirely empty, with a tiny nucleus at the centre.",
        "Quantum mechanics showed that electrons are spread out clouds, kept from collapsing by the uncertainty principle.",
        "The electric force pushes those clouds apart, but on its own, it can't keep matter stable.",
        "The missing piece is Pauli's exclusion principle. Electrons refuse to share the same state, and that refusal is what makes matter take up space.",
        "The same rule holds up white dwarfs, until Chandrasekhar's limit is broken and neutron stars are born. ||",
    ]),
    ("outro", [
        "Here's a thought to leave you with.",
        "The next time you rest your hand on a table, remember what's really happening.",
        "Not solid stuff meeting solid stuff. But clouds of almost nothing, obeying a rule.",
        "The solidity of the world isn't made of matter. It's made of rules.",
        "If you enjoyed this, subscribe to Quarklight for more. Thanks for watching. See you next time.",
    ]),
]

# On-screen caption overrides (spoken text -> what the caption shows)
CAPTIONS = {
    "That means an atom is about ninety nine point nine nine nine nine nine nine nine nine nine nine nine nine nine nine percent empty.":
        "That means an atom is about 99.9999999999999% empty.",
    "And yet that tiny nucleus holds more than ninety nine point nine percent of the atom's mass. ||":
        "And yet that tiny nucleus holds more than 99.9% of the atom's mass.",
    "In 1925, a twenty five year old Austrian physicist named Wolfgang Pauli discovered a rule that changed everything.":
        "In 1925, a 25-year-old Austrian physicist named Wolfgang Pauli discovered a rule that changed everything.",
    "In 1930, a nineteen year old Indian student named Subrahmanyan Chandrasekhar was on a ship sailing from India to England.":
        "In 1930, a 19-year-old Indian student named Subrahmanyan Chandrasekhar was on a ship sailing from India to England.",
    "If a dead star's core is more than about one point four times the mass of the Sun, even the electrons can't hold it up.":
        "If a dead star's core is more than about 1.4 times the mass of the Sun, even the electrons can't hold it up.",
}
