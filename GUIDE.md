# Make It To Morning: how to make a night

The calendar and the building rules are in plan.md. Read it after this file.

Faceless YouTube Shorts channel (@MakeItToMorningYT, UCmERwEGLALfPauUm8IlOj6A). One person, one bad night, a clock that runs to sunrise, A-or-B choices, real survival facts, and a last line that changes the story.

## Hero and brand (do not change)
A small guy with a cratered MOON for a head, orange ball cap with a sunrise badge, teal turtleneck jacket, yellow pack, orange mittens. His head turns gold after sunrise (`SUNNY[0]` in rig.py). Never a beanie: that is another channel's character (Beanie Survives). Never copy another channel's character, story or lines.

## Story rules
- 60 to 75 seconds, about 180 to 205 spoken words, second person, present tense.
- First sentence = the danger. By second 4 give an order that raises a question ("Do not walk to it."). The answer comes only at the end.
- Night clock, then "Can you make it to morning?", then two A/B choices with a 3-2-1 timer.
- End on a twist or eerie question that makes people comment, and that loops into the first line.
- A cut every 2 to 4 seconds. New setting, new set pieces and new twist every time: YouTube refuses to monetize repetitive, template-style channels. Do not reuse a setting from log.md.
- Keep it PG: no gore, no self-harm, no real people, no real disasters with victims, not aimed at small children.
- Every survival claim must come from an official source opened that day (NWS, CDC, Ready.gov, Red Cross, NPS, Coast Guard and similar). If sources disagree, leave the claim out. A wrong tip can hurt someone.

## Make it
1. `sh studio/setup.sh`
2. Write `script_epNN.py` (see script_ep01.py; `{shown|spoken}` for numbers), then `python3 voice.py epNN`. If the voice says a word wrong, add it to `SAYS` in voice.py.
3. Write `epNN.py` from ep01.py: PLAN, KEYS (clock), shot functions `f(c,t,u,d)`, SHOTS cued to words with `line.at(i)`. engine.py has captions, night_clock, choice, snow, stills, render. If a caption piece says something else on its own, keep the line together with `join_caption(CH, key, n)`. assets.py has skies, car, cabin, bust, people. The other `assets_*.py` files are listed in log.md. Draw new set pieces for each story.
4. `python3 epNN.py sheet 0` (then 1, 2, 3) and look at every still: nothing cut off, captions readable, picture matches words. Fix before rendering.
5. Write `audio_epNN.py` from audio_ep06.py with effects that fit (`sound.py`, `sound_more.py`). `EFFECT['who'] = some_filter` sends one voice through a filter (behind a door, on a phone). It prints voice clarity: aim for 6 dB or more in the speech band on every line. Wind and effects should be clearly audible. `clear_words` and `shot_levels` (sound_more.py) before `mixdown` do most of that work. Then `python3 hear.py epNN "out/Night N - Short Name.mp4"` writes down what a viewer hears. `python3 whatis.py mix epNN 32.2 34.8` asks a sound tagger what an effect sounds like to somebody who does not know the script: on Dec 24 it called our snoring a helicopter and our laughter a speech synthesizer. For a sound the story hangs on, try variants until it hears the right thing.
6. `sh studio/finish.sh epNN "Night N - Short Name"`, then look at a contact sheet of the final file.

## Make a long video (16:9, 8 to 10 minutes)
L1 and L2 show the files and the pace, not a template: every long video needs its own structure, set pieces, tune and kind of ending. What held L1 together was one story over all nights, one object that runs through it (the guest book), a count that goes down (the wood) and one that goes up (seven moons turning gold).
1. `import widescreen` must be the first import of the timeline file. It switches the whole kit to 1920x1080 with one-row captions; without it everything stays vertical, frame for frame (checked against ep03 on Dec 24, 2026).
2. `script_LN.py` can carry its own `CAST` for new voices; add their caption color to `SAY` in engine.py and their room to `ROOM` and `GAIN` in sound.py. `python3 voice.py LN key1 key2` records only those lines again.
3. Files: `LN_base.py` (timeline, `A(line, word)`, card times), `LN_a.py`, `LN_b.py`, `LN_c.py` (shots), `LN.py` (clock, week bar, chapters). `python3 LN.py info` prints shots and chapter times, `sheet 0..`, `shots <file> 12,13 .1,.5,.9` and `at <file> 61.5 80` draw stills.
4. Set pieces: longform.py (week bar with clock and supplies, night cards, fact tags, chapters) and mountain.py (cabin outside, inside and cut open, stove, kitchen, open book with handwriting, mountain pass with avalanche, road gate, fox, driver, snow blower). Every long video needs new ones too.
5. Before drawing: `python3 cover.py LN .01,.25,.5,.75,.99` finds every place a shot leaves unpainted (it would show the frame before). `Look(..., box=ROOM_BOX)` keeps the camera inside the picture. It works for vertical nights too: `python3 cover.py ep05`. Then look at a frame every second (`every.py`), not only one still per shot: that is how overlapping handwriting on the last page was found. `python3 crash.py LN` draws every frame very small in four minutes and finds the ones that crash (a pop that starts at size 0), before the real drawing trips over them. `python3 ends.py LN out.jpg 0` shows the first and the last moment of every shot, where clocks and labels go wrong. Read every caption piece on its own as well: `recut(CH, {'n5h': {5: 4}})` in engine.py moves a cut from word 5 to word 4 of a line ("SHOWS / YOU WHAT'S BEHIND YOU" reads badly without sound).
6. Sound: `LongMix` and `mixdown_long` in sound.py keep nine minutes in memory and turn music and effects down under any line that is less than 9 dB clear. Give each story its own tune: audio_L1.py has seven rising notes, one per morning, and a music box tune for the guest book. The easiest way to good levels is in audio_L3.py: `PeakMix` brings every effect to peak 1 first, so the number behind it is its loudness (.05 to .15 small things, .3 to .5 hits, .9 the one big bang), and `song(t0, t1, db)` sets the music by decibels (-33 under talk, -29 when it may be heard, -26 for the big moments). `python3 audio_L3.py levels` prints one line per shot.
7. `python3 finish_long.py LN "Long N - Name"` draws in parts (about 20 minutes on two cores), mixes, and presses to about 89 MB in two passes. After a fix, `finish_long.py LN "Long N - Name" 243.5 301` draws again only the parts that hold those seconds; `sound` mixes only the sound, and `sound swap` puts it under the finished picture in a minute. Start the drawing and the press with `nohup ... &`: the drawing took 15 minutes for L2 and the two passes of the press another 12, longer than one command may run.
8. Thumbnail: `thumb_L1.py` (1280x720, a face, one clear picture, at most four words, strong colors, readable at 168 pixels wide). The title must not repeat its words. vidIQ's thumbnail score needs a video ID, so give it any public video of the channel plus the `imageId` and the planned title: pale colors scored 62, the same picture with strong colors and one red word 69.
9. Hand over: `long-LN.mp4` and `long-LN.jpg` in the week's outbox branch, `posts/long-LN.md` with chapter times in the description.

## Hand over
Public file: branch `outbox-w<week>`, see plan.md. Import into vidIQ with `vidiq_video_upload` and the raw.githubusercontent.com URL that uses the commit SHA.
Title: under 100 characters, the danger first, then #scarystories #survival #animation (swap one for the topic if it scores better). The pattern "If X, DO NOT Y" scored 94 to 98 every time, so one test with vidiq_score_title is enough; use 90 or higher.
Description: two-line story hook, the tips, sources with links, "Written, drawn and voiced with AI. In a real emergency, call 911.", then 5 hashtags. Entertainment (24). Realistic-AI question: No (cartoon), as the owner chose. Long videos start with "An animated survival story."
Tags (vidIQ, Dec 25, 2026): the danger in the words people type, then always `survival animation`, `animated survival story`, `animated survival stories`, `survival story`, `what would you do`: searched a lot, little competition. For long videos also look at `zombie survival` and `bunker survival` as subjects: over a million and half a million searches a month, and we have real rules to tell.
What breaks out in scary Shorts right now (vidIQ, Dec 25, 2026): one small thing that is wrong in a normal home (an extra toothbrush, 1.5 million views), a rule that everybody follows and nobody explains (step over the salt), a voice that is not who it says. Take the kind of idea, never the story, the picture or the words.
Since Dec 25, 2026 the owner wants every finished video scheduled right away on all accounts, without seeing it first (see "Evan's decisions" in plan.md). So the checks above are the last ones before the public.
