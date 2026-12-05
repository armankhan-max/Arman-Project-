# Quarklight: upload kit

## Channel
- **Name:** Quarklight (quark + light: the smallest building block + light)
- **Handle idea:** @QuarklightPhysics
- **Tagline:** the strangest parts of physics, explained simply
- **Logo:** `branding/logo_1200.png` (profile picture: `branding/logo_icon_only_1200.png`)
- **Banner:** `branding/banner_2560x1440.png`

## Title format (from the reference channel)
The titles that worked best follow 3 patterns:
1. **A curiosity question with "Actually":** "Where Do Photons Actually Go When You Turn Off The Light..."
2. **A statement that breaks a belief:** "The Speed of Light Was NEVER About Light. Its About..."
3. **A shock tag at the end:** "(SHOCKING)", "(Its Impossible!)", "Like THIS!"

Common traits: an everyday thing (a light switch, a wall), a sentence cut off with "...", and one word in CAPITALS.

## Video 1
**Title (main):** Atoms Are 99.9999% Empty... So Why Can't You Walk Through Walls? (SHOCKING)

Other titles to A/B test:
- You Have NEVER Actually Touched Anything. Here's Why...
- Why Your Hand Can't Pass Through a Wall (It's Not What You Think)

**Thumbnail:** `thumbnail_1280x720.png`

**Description:**
```
Your hand is made of atoms. So is the wall. And atoms are almost completely empty, so why does your hand stop?

The real answer isn't "electrons repel." It's one of the strangest rules in the universe: Pauli's exclusion principle. The same rule holds up white dwarf stars, explains why you've never truly touched anything, and is the only reason matter takes up space at all.

0:00 Why can't your hand pass through a wall?
1:43 Bullets fired at a sheet of gold
4:03 How empty is an atom, really?
5:28 Why electrons don't crash into the nucleus
7:56 Is it just electric repulsion?
10:06 Pauli's exclusion principle
12:27 You have never touched anything
13:21 White dwarfs, Chandrasekhar and neutron stars
15:42 Neutrinos: when walls really are empty
16:32 Could you tunnel through a wall?
17:37 Bringing it all together

Subscribe to Quarklight for more of the strangest parts of physics, explained simply.

#physics #quantumphysics #science
```

**Tags:** physics, quantum physics, atoms, why can't you walk through walls, atoms are empty, pauli exclusion principle, electron cloud, rutherford gold foil experiment, neutron star, white dwarf, chandrasekhar limit, quantum tunneling, neutrinos, science explained, physics explained simply

**Captions:** upload `captions_en.srt` in YouTube Studio → Subtitles.

## How to rebuild
```
python tts.py <kokoro_dir> <build_dir>                     # voiceover + timeline.json
python audio_walls.py <build>/timeline.json <build>/voice.wav <build>/mix.wav
python render.py <build>/timeline.json --seg 0 99999 video.mp4
python branding.py branding/
```
The voice is Kokoro-82M (local, free, voice `bm_george`). Fonts: Space Grotesk and DM Serif Display (OFL).
