# Dusty Disasters: how to make a video

Channel @DustyDisasters, ID UC1fM35OOke-4mv3Fx2-7sLg. The calendar is in plan.md. Read both, and the GUIDE.md and log.md at the top of the repo.

## The look
"True stories of history gone wrong." Old paper come alive: cut-paper figures with a small shadow, on warm paper with a little print grain, like a museum box theater. Colors: mustard F2B33D, navy 1E2A44, cream FFF4DC, dark brown 3B1F0E, one accent per story. Lettering: Anton for big words. The hourglass from the icon may appear once in a video as a small signature, somewhere else each time. No fixed main character: every story has its own people, drawn with simple faces.

**Built Dec 25, 2026: `studio/dd_kit.py`.** Paper box theater. Everything is a piece with crooked scissor cuts and a shadow (`cut`, `box`, `disc`, `strip`, `slab`), moved by hand at 12 pictures a second. People are paper dolls with brass pins (`doll`, `face`: hats, hair, moods, arm angles). `ridge` cuts hills and water, `letters` and `label` make lettering, `rule` is a yellow carpenter's rule, `hourglass` is the mark of the channel, `stage` is the frame of the box (another color and edge for every story), `slide` pushes the next scene in like a flat. `Show(...)` puts it together, `captions` prints strips with the spoken word on yellow. It also works in 16:9 (`import widescreen` first). Look at `dds01.py` and `dds02.py` for how to use it, not for scenes to repeat.

## The voice
A dry, curious storyteller who cannot quite believe the archive. British: start from bm_george or bm_fable (Kokoro), keep the one that is clearest in `hear.py` and use it from then on; write the choice here. **Chosen Dec 25, 2026: `bm_george`, speed 1.2 in Shorts, with `LANG = 'en-gb'` in the script** (1.12 in long videos; words from a record are spoken by other British voices: bm_lewis, bm_daniel, bm_fable). Both voices were heard almost without mistakes, but bm_fable said "mine" like "mind". Funny because it is exact, never because it is loud.

## Shared tools
Everything technical is described in the GUIDE.md and log.md at the top of the repo: `sh studio/setup.sh`, voice.py (free Kokoro voices), engine.py, sound.py, sound_more.py, hear.py, whatis.py, cover.py, every.py, finish.sh, widescreen.py, finish_long.py. `dd_sound.py` has this channel's narrator room, paper sounds, plucked strings, bassoon, harpsichord and `seq` for tunes. Import those, and do not change how the Make It To Morning videos render. This channel's own files are named `dd*.py` in studio/ (`dd_kit.py` holds the look, `dds01.py`, `script_dds01.py`, `audio_dds01.py`, `facts_dds01.md`).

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
- Titles: under 70 characters for long videos, under 100 with hashtags for Shorts, true, no lie to get a click. One test with vidiq_score_title, 90 or higher.
- Titles and tags (vidIQ, Dec 25, 2026). What breaks out in this niche, also on channels with 600 subscribers: ONE person, ONE odd thing or number, and a second sentence that turns it. Examples of ours: "He Buried 29,000 Frozen Pizzas. The Governor Came to the Funeral." Animals, food and machines that should not be there work best. Leave the year and "why" out of a Short's title. Our own words every time, never theirs.
- Tags: the names people search first, then always `history documentary`, `disaster documentary`, `history disasters`, `animated history`, `true story`, `dusty disasters`. Long videos start their description with one plain sentence that has the searched words in it ("The Vasa disaster, an animated history documentary.").
- Best hour: 7:00 PM Central. The first picture has to show the odd thing, because in the feed nobody reads the title first.
- Description ends with "Written, drawn and voiced with AI. Sources above."
- YouTube category Education (27). Not made for kids.
