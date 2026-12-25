# Crooked Getaway: how to make a video

Channel @Crookedgetaway, ID UCT3vQmeQHYBzxNZrYl9qacQ. The calendar is in plan.md. Read both, and the GUIDE.md and log.md at the top of the repo.

## The look
"True crimes, heists and escapes." Night-time ink comic: near-black 12141A, off-white F5F1E8, one red E5383B, a rare gold D9A441 for loot. Hard shadows, torchlight, maps and plans with a red line that moves, split panels that slide. Lettering: Anton for big words. The fingerprint or magnifier from the icon may appear once in a video as a small signature. No fixed main character: crooks and detectives are drawn as shapes with hats, coats and hands, faces mostly in shadow. Real people are drawn as simple figures, never as a likeness.

## The voice
A calm, sly case-file reader who is always one step ahead of the crook. Start from af_nicole, bf_emma or am_puck (Kokoro), keep the one that is clearest in `hear.py` and use it from then on; write the choice here. It must not be the voice of Make It To Morning (am_michael) or of Dusty Disasters.

## Crime rules
Closed and old cases. Thefts, cons, forgeries and escapes, not killings. Explain how it was solved, not a how-to: no working instructions for locks, alarms, forgery or explosives. The victims are not the joke, and the crook is not a hero: show what it cost.

## Shared tools
Everything technical is described in the GUIDE.md and log.md at the top of the repo: `sh studio/setup.sh`, voice.py (free Kokoro voices), engine.py, sound.py, sound_more.py, hear.py, whatis.py, cover.py, every.py, finish.sh, widescreen.py, finish_long.py. Import those, and do not change how the Make It To Morning videos render. This channel's own files are named `cg*.py` in studio/ (`cg_kit.py` holds the look, `cgs01.py`, `script_cgs01.py`, `audio_cgs01.py`, `facts_cgs01.md`).

**Never use anything that belongs to Make It To Morning:** no moon-headed hero, no night clock, no A/B cards, no "Can you make it to morning?", none of its set pieces or tunes. A viewer who knows both channels must not notice that they share a studio.

## Facts come first
- Before writing, open at least two independent, solid sources that day: museums, archives, libraries, universities, government pages, court records, newspapers of the time, published histories. Not other videos, not listicles. Wikipedia only to find the real source.
- Write every fact with its link in `facts_<No.>.md`. A number, date, name or quote that is not in there does not go in the script. If sources disagree, say so in the video ("nobody agrees how many") or leave it out.
- Never invent dialogue and present it as real. Jokes are the narrator's and must be recognizable as jokes.
- After the render, compare the finished voice (`hear.py`) line by line with the facts file.

## Originality (this decides whether the channel gets paid)
- Write from the sources. Never retell another creator's video, title, joke or thumbnail. Look at what exists only to find an angle nobody took.
- Every video needs its own way of telling: a question, a trial, a countdown, a map, a letter, the view of an object, backwards, two people who disagree. No fixed intro, no fixed outro, no template script.
- Draw everything ourselves. No photos, no clips, no real logos, no known music.
- Give an opinion or a point at the end: what does this story say? Not only what happened.

## Taste
PG. No gore. People who died are treated with respect: no jokes about them, no title that uses them as bait. No living private person is named, nobody is accused who was not convicted.

## Format
- Shorts: 1080x1920, 50 to 70 seconds, the strangest true thing in the first sentence, a cut every 2 to 4 seconds, last line runs into the first. 
- Long: 1920x1080, 8 to 10 minutes, a strong first 15 seconds, chapters, shots of 4 to 8 seconds, a turn in the middle, a real ending, sources in the description. Thumbnail 1280x720, one clear picture, at most four words.
- Look at a still of every shot and at a frame every second before handing over. Captions readable, nothing cut off, picture matches words, voice at least 6 dB clear.
- Titles: under 70 characters for long videos, under 100 with hashtags for Shorts, true, no lie to get a click. Test 2 or 3 with vidiq_score_title. vidIQ use under about 20 credits a run.
- Description ends with "Written, drawn and voiced with AI. Sources above."
- YouTube category Education (27). Not made for kids.
