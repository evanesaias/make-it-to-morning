# Bad Idea Greg: log (newest first)

| No. | Story | How it is told | Opening and ending | Status |
|---|---|---|---|---|
| GG03 | The Wave: he waves back at a man who meant somebody else, is too polite to explain, and becomes Carlos in Lisbon | One gesture: the arm goes up in the first second and stays up for eleven years, at the same place on the screen in every cut (wave, taxi, seat, pointing, fishing, hug, oath, statue). A street waltz, flute and accordion in town, guitar in Lisbon, and a taxi meter that ticks under everything from "he'll wait" on | Opens on a man waving at you. Ends: a man waves, this time really at him: "It's the taxi driver. He said he'd wait." ($402,118.50 on the meter), and the arm goes up again | scheduled for Dec 28, 2026, 2:00 AM Central, https://youtu.be/05G5FZVDmRU |
| GG02 | The Chirp: a smoke alarm beeps every forty seconds, so the battery goes, the alarm, the ceiling, the house | The beep interrupts the narrator nine times and does the job of "unfortunately" (the word is not in it). A lounge band that every beep cuts dead and that comes back one player bigger; one slide guitar in the desert, then nothing | Opens on the beep and an open eye. Ends: "Check your f*cking pocket." He puts the old alarm in there in second nine, one can see it, and it blinks small and red with every beep. Runs into the first beep | scheduled for Dec 27, 2026, 7:00 PM Central, https://youtu.be/lUnIHbY1QYo |
| GG01 | The Sign: a dog, a lawn, a sign | A chain of fixes, straight through: lawn, school, deed, court, doghouse, night. Ukulele and tuba, a tango in court, a bassoon at night | Opens on the dog squatting and looking at you. Ends with the roles swapped: "he puts up a sign. And you can read." | public Dec 27, 2026, 3:56 AM Central, https://youtu.be/7h3UI5p-Uz8 |

## Used, so leave alone for a while
It was in his own pocket, a sound that interrupts the narrator, tearing down a house, the desert, an insurance form, "for thirty-nine seconds", one gesture held through match cuts, taking on a stranger's name, becoming mayor, a statue, somebody who waited for years. Last pictures used: a sign, a thing held up to the camera, a wave.
An animal that goes to school or becomes a lawyer, a courtroom with a surprise witness, losing the house, revenge at 3 AM, roles swapped as the ending, a sign as the last picture.

## Learned
- First look at the numbers (`vidiq_user_videos`, step 4 of plan.md): due Dec 29, GG01 was an hour old when GG02 and GG03 were built.
- Dec 27, 2026: `gg_base.py` now holds what all videos share (light, camera, `yard`, `room`, `court`, `armchair`, captions, stills, renderer). Start a video with `from gg_folk import *` and `from gg_base import *`, fill `CH`, `HOT`, `COL` (a caption word with its own color), call `play(SHOTS_, TOTAL)` and `main('ggNN')`. gg01 draws the same as before, checked bit by bit on 66 frames.
- `gg_folk.py`: `person(M, t, **LOOK)` is any other adult (styles short, bun, long, curl, bald; hats, stache, skirt, coat, tie), ready looks: `FIREMAN`, `INSURER`, `CROWD` (nine), `WAVER`, `WOMAN`, `DRIVER`, `HOPEFUL`, `MAMA`. Props: smokealarm, battery, chair, bed, sledge, firetruck, cactus, lawnchair, stars, pigeon, taxi (also with seaweed), building, suitcase, plane, `thumb`, `palm`, `shine` (hopeful eyes). gg02 has a bedroom, an open field, a desert; gg03 a street, a square, an airport hall, the inside of a taxi and Greg eleven years older.
- One finger up on a round hand looks like the rude one. Always `thumb` or `palm`.
- `python3 ggNN.py shot out.jpg s_name,s_other .1,.5,.95` shows single shots at several moments, `names` lists them with their lengths. Reach of his hand: at most 1.70 above his feet, or the thing he holds floats.
- An indoor ceiling throws its shadow on his face: put the sun low (`sun=(.25, .05, .95)`).
- A pupil gets small from eye 1.15 on (fear); a hopeful face needs 1.1, brow 1.1 and a smile. Give a face in close-up `t=1.0`, so that it does not blink.
- No invented product name without thinking: "Smoke Buddy" is something real, it became "Mister Beep".
- mp4 files are in .gitignore: `git add -f` on the outbox branch.
- Dec 27, 2026: the rebrand was done in Evan's Chrome (YouTube Studio, Customization, Profile). Name, handle, picture, banner and text are live. Name and handle can each be changed twice in 14 days.
- Setting a scheduled video to private with `vidiq_update_video` and no `publishAt` also takes its time away (read back for all ten).
- `studio/gg_brand.py icon|banner <file>` draws the picture and the banner again; the files are in brand/.
