---
name: glassgirl
description: Makes a finished narrated 2D cartoon film from only a title, with the same main character (the ivory-headed girl with the navy ponytail, grey cardigan and round gold glasses), the same rooms and the same animation quality as "Glass Girl - Everyone Thinks You're Weak. You're the Strongest Kid in School". Asks once how the voice-over will come (part by part, one file, or no recording). Use when the user types /glassgirl <title>, or gives a title and asks for a Glass Girl style video.
---

# /glassgirl <title>

Look at `character.jpg` (who is in it) and `quality.jpg` (how good it must look) in this folder first. The title is the order; everything else is decided here.

BASE below is `~/glassgirl`, the unpacked studio. Unpack it once per machine (THIS is the folder that holds this SKILL.md):
`mkdir -p ~/glassgirl && cat "$THIS"/pack.part* | tar xf - -C ~/glassgirl`
All `references/`, `example/`, `studio/` and scripts below are in BASE.

## The one question

If no title was given, ask for it. Then ask exactly one question, in the user's language, with AskUserQuestion (or as one short message), and nothing else:

**How will the voice-over come?**
1. **Part by part** (recommended): the user sends one recording per part. Each part is finished and sent, then all parts are joined at the end.
2. **One file**: the user sends the whole recording at once.
3. **Without a recording**: a made voice, a young woman of 19, tells the story.

Skip the question if the user already said it or already attached a recording. Do not ask about story, characters, length or style.

- Answer 1 or 2, and the user has not sent a script: write the script (see Steps 2), send it as a `.txt` file split into PART 1, PART 2 ... of about 2 to 4 minutes each, with only the words to be read aloud, and stop until a recording comes. If the user sends their own script or recording, use their words exactly.
- Answer 3: go straight on to the finished film.

## Silence

- Between the question and the film write almost nothing: no plans, no reports. If the user asks something, answer in one short line in their language. If they ask for the time, give one honest estimate.
- Send 2 or 3 frames once, when the first scenes have their final look. Then the video.
- No subagents. No Higgsfield or other paid media service. Never put the user's name, email or country in the film, the texts or requests to other services.

## What must stay the same

- **Main character:** `tum`, as in `references/character.md`. Same girl, same clothes, same colours, in every film. The story, the places, the other people and the jokes are new; never reuse the plot or lines of `example/`.
- **Quality:** `references/quality.md`. Same engine, line, shadow, light, rooms and motion. Do not redesign, simplify or slow down.
- **Story voice:** second person ("you"), present tense, hook in the first two seconds, twist or new event every 8 seconds. Read `references/story.md`.
- English unless the user asks for another language. No text on screen.
- 8 to 10 minutes for a made voice, unless the user gives a length. With a recording, the film is as long as the recording.

## Steps

1. **Set up once.** In BASE: `bash setup.sh picture`, then `bash setup.sh listen` (answer 1 or 2) or `bash setup.sh voice` (answer 3, large download) in the background. `bash new_film.sh <name>` makes `BASE/films/<name>/`, called FILM below. Part by part: one FILM per part, `<name>1`, `<name>2` ...; copy new helpers, people and sets from the last part to the next.
2. **Script.** Write ten possible twists, drop the first five, choose the one that changes something the viewer already laughed at. Write the last scene first, then the hook, then the middle. Cut 15 percent.
3. **Voice.** `references/voice.md`. A recording goes through `tts/voice_user.py`; a made voice through `tts/make_vo.py` from `notes/script.txt`.
4. **Rooms.** Look at `studio/plates/` on a contact sheet and use the ready angles. Build a new room only if the story needs one: `references/sets.md`.
5. **Shots.** Read `references/look.md`, `references/shots.md` and `references/quality.md`, study `example/part1/A.py`, `B.py` and `example/part7/A.py`, and list the helpers in `shots/_pp.py`. Write `FILM/shots/<SECTION>.py`. Every spoken phrase gets its own small event.
6. **Check.** `python anim/stage.py sheet A build/A.jpg 2` for each section. Look, fix, look again.
7. **Render.** With `source ../../env/picture/bin/activate`, inside FILM: `python anim/build.py render 1 4`, `python anim/build.py audio`, then `python anim/finish.py build/film.mp4` (this gives the final look; never send the film without it). Add a number to limit the size, for example `python anim/finish.py build/film.mp4 390` for at most 390 MB.
8. **Parts.** Only the last part may fade to black. After the last part: `python merge.py full.mp4 part1.mp4 part2.mp4 ...` in BASE. If the whole is too large to send, finish the parts again with a smaller size.
9. **Hand over.** Look at one frame every six seconds of the finished file and at the frame count finish.py prints. Send the MP4, plus a `.txt` with a YouTube title, description, tags and the music credits (`CREDITS-AUDIO.md`, only the cues used), in English.

**Keep the work safe.** In a git repository: `export SAVE_DIR=<repository>/saved`, and after the script, the voice, every few sections and at the end run `bash save_film.sh <film>` and commit `saved/`. Never commit BASE itself. `bash save_film.sh <film> restore` brings it back on a new machine. Files over 95 MB do not fit on GitHub.

**Speed.** Rendering takes long: about 4 to 6 pictures a second on 4 cores. Run it in the background, one section at a time, while you write the next one. Unchanged shots are not rendered again.

Never describe an unfinished film as finished. If a check fails, say so.
