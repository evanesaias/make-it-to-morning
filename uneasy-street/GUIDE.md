# Uneasy Street: how to make a video

Fourth channel, Evan's order of Dec 26, 2026 ("I like it lets make the channel", after the sample Short). Channel ID: NOT THERE YET (Evan has to make it on YouTube and connect it to vidIQ; write the ID and the handle here). The calendar is in plan.md. Read both, and the GUIDE.md and log.md at the top of the repo.

Name checked Dec 26, 2026: "Don't Wave Back" is an existing animated scary channel (UC_-dr7LzSjDZ2JAnrXV4sLg) and "Porch Light" is used by at least five; do not use either as a name. On "Uneasy Street" there were only two empty old channels with 0 subscribers.

## The idea
One street, about thirty houses, every video is told by somebody who lives in one of them. Each story stands alone and is scary alone. Together they tell one long story. Evan prefers storytelling to facts: story first, always.

**What is really going on (never said before month three):** there is one more house on the street than there are residents to fill it, No. 14. The tall one, whom everybody ends up calling the Neighbor, wants what neighbors have: to be greeted, answered, invited. He never breaks in and never hurts anybody on screen. He only comes as far as he is let: a wave, a reply, a door held open, a plate set for him. Whoever has answered him three times lives in No. 14 from then on. That is why every narrator keeps their voice down: they are all telling their story from inside the same house, and he is a good listener.

Rules that follow from it:
- Nobody in a story knows the whole. One small true clue in each video, visible or spoken, listed in log.md. Never contradict an older clue.
- No. 14 has no lights, no power, and is never anybody's address. Nobody says "I live at No. 14" before the last long video.
- End card: black, UNEASY STREET, and the house number of the teller. The number is a clue too.
- He may be hidden in a picture without a word about it. Not every time.

## What scares here
Quiet, creepy, first person. An ordinary thing in a house that is a little wrong, then the turn, then one last line that makes the viewer go back to the start. No jump scares that are only loud. **No gore, no blood, nobody dies on screen, no harm to children or animals, no self-harm, no abuse, no real cases, no real places, no real people.** A child may be in a story and may be the one who understands first; a child is never hurt or threatened. PG-13 at most. Not made for kids.

## Say what it is
Made up from start to finish. Never "true story", never "based on real events", never "this happened to a viewer". Every description says "Original fiction". No survival tips and no "what would you do" (that is Make It To Morning), no real history (Dusty Disasters), no crimes (Crooked Getaway). A viewer who knows all four must not notice that they share a studio.

## Originality
The genre is crowded and most of it is alike: waving figures, 3:07 AM, lists of rules, the voice of mom from downstairs, mirrors that lag, the babysitter and the clown statue. Do not write those. Do not retell a creepypasta, a Reddit story, a film or another channel's video. If an idea in the plan turns out to be told already in the same way, change the turn. Every video needs its own shape: a phone call, a list, a letter, one single shot, backwards, two people who remember it differently, an object that tells it.

## The look
`studio/ss_kit.py`. No outlines. Night built from soft blurred layers, cold blue-green, one sick yellow light, slow fog, film grain, a camera that breathes. Captions without a box, Lora bold, that light up word by word. `sss01.py` holds `tall()` (the Neighbor: narrow, no face, fingers too long), `house()`, `herface()`; reuse the Neighbor exactly, draw new houses, rooms and people for every story. Bright enough for a phone in daylight: check the average brightness (about 40 to 100 of 255) and that the scary thing can be read at 300 pixels wide. Icon and banner: `ss_brand.py`.

## The voice
First Short: Kokoro `af_nicole`, whispered, speed 1.22. Every teller is another person, so cast by the story (young, old, man, woman, British or American), but all of them speak low and close. Few words: 60 to 100 in a Short. Leave holes. Check every voice in `hear.py`.

## Sound
Almost nothing, and it has to be real: room, wind, one hum that belongs to the light, one thing that stops when it should not. Voice at least 9 dB clear in the speech band. Last sound on black.

## Format
- Shorts: 1080x1920, 40 to 60 seconds, the wrong thing in the first sentence and in the first picture.
- Long: 1920x1080 (`import widescreen` first), 9 to 12 minutes, one story with one teller or a few houses that touch, chapters, a turn in the middle, an ending. Thumbnail 1280x720, one clear picture, at most four words. Own long stories can later be joined into a compilation when there are enough of them.
- Look at a still of every shot and one frame a second. Captions readable, nothing cut off, picture matches words.
- Titles: the odd thing, plainly, in our own words, true to the story. Under 70 characters for long videos. One test with vidiq_score_title, 90 or higher.
- Tags: `scary stories`, `animated horror stories`, `horror stories`, `scary story animated`, `creepy stories`, `uneasy street`, then those of the story.
- Description ends with "Original fiction. Written, drawn and voiced with AI."
- YouTube category Entertainment (24). Not made for kids.

## Shared tools
As in the other channels: voice.py, engine.py, sound.py, sound_more.py, hear.py, whatis.py, finish.sh, widescreen.py, finish_long.py. Import them; do not change how the other channels' videos render. This channel's files: `ss_kit.py`, `ss_brand.py`, `sss<No.>.py` (Shorts), `ssl<No.>.py` (long), with their `script_` and `audio_` files.
