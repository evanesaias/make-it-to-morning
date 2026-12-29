# Bad Idea Greg: how to make a video

Channel @BadIdeaGreg, ID UCT3vQmeQHYBzxNZrYl9qacQ. Until Dec 27, 2026 it was Crooked Getaway (true crime); those ten videos are private and stay private. The calendar is in plan.md, what was used is in log.md. Read all three (the "Three rules for every Short" first), then the tools part of GUIDE.md and log.md at the top of the repo.

## The show
One small everyday problem. Greg has an idea. **Every fix works, and makes it worse.** Shorts of 30 to 45 seconds and one long video a week, low-poly 3D, told to "you" by a cheerful, dry narrator who is never surprised. Evan loved GG01, "The Sign" (`studio/gg01.py`, `script_gg01.py`, `audio_gg01.py`): that is the bar. Watch the finished file or a sheet of it before writing anything.

Greg is "you": mint bathrobe, white socks, orange slides, reddish-brown curls, big round eyes. The same Greg in every video. The dog next door (sometimes in a suit) and the cat (shades, pearls) may come back, not in every video. All characters, stories, jokes and pictures are our own. Never take a line, a story, a character or a scene from another creator, and never use a famous character, a real person, a brand or a logo.

## Three rules for every Short (Evan, Dec 28, 2026, evening: "lets implement those"; they win over older lines here)
Why: every Short so far stopped at 1,100 to 1,400 views, and on Make It To Morning about half the people swipe away.
1. **The craziest picture comes first.** In frame 1 Greg is already in trouble, large, and one can see what is wrong with the sound off. The first word comes within .2 seconds. No walking in, no setting up, nobody standing around. If the best picture is in the middle of the story, start there and let the next line say how it came to that, but keep the last turn a secret. Look at `python3 ggNN.py open`: would a stranger stop at that?
2. **Never over 45 seconds, 32 to 42 is best.** That is about 90 to 115 words with the pauses. Too long: cut a whole step, do not just speed up the voice. `ggNN.py` prints TOO LONG over 45. Only scripts that Evan wrote himself may be longer: his words are not cut without him.
3. **Something to send to a friend.** Loud and stupid, about a thing everybody knows (a waiter, a password, a self-checkout, a spider). Before building write down in one sentence who sends it to whom and with which words ("this is you at the self-checkout"). No such sentence: take another idea. One line in it should be good enough to quote. Never ask for shares or subscribers. The sentence goes into the row in log.md.

## Writing (this is where a video is won)
1. The first line is the problem, in under 3 seconds, and it is already funny or odd to look at. No greeting, no title card.
2. Each step follows from the one before by "so" or "unfortunately". If two steps could swap places, the story is a list: write it again. "Unfortunately" at most four times.
3. Be exact. "Eleven months", "a mortgage at 2.1%", "twelve other dogs" are funny; "a long time" is not.
4. The logic is serious. Nobody in the story knows it is a joke. The narrator reports.
5. The stakes climb: annoying, expensive, legal, absurd. One short moment of hope just before the worst part.
6. The ending is a turn, not a stop: the first picture comes back with the roles swapped, or a small thing from the start pays off. The last line has to be the best line. It should run back into the first line.
7. About 90 to 115 words. Read it aloud. Cut every line that only explains.
8. Write three different endings and keep the best. Then ask: would a stranger send this to a friend? If not, take another idea. A video that is only fine is not posted.

Change the way it is told from video to video, not only the subject: a trial, a job interview, a bill that gets longer, a weather report, a nature film, one shot, backwards, a phone call, an instruction leaflet, the other side's view. No fixed first or last sentence. That is what keeps the channel from looking mass-produced, and YouTube does not pay for mass-produced channels.

## Swearing (Evan wants it)
**Six to nine strong words in a Short (Evan, Dec 27, 2026: "I want more cussing"; before that it was two to four)**, spoken plainly, where a person would really say them: shit, ass, asshole, hell, damn, goddamn, fucking. In captions and on signs with a star (SH*T). **Never in titles, descriptions, tags, thumbnails or the channel text.** No slurs, nothing sexual, no jokes about what people are (race, religion, body, disability, illness, sex, country). Animals are never hurt; they win. No drugs, no suicide, no weapons used on people, no politics, no real events. Nothing a kid could copy and get hurt by: the bad ideas are absurd, not dangerous stunts.
For the voice, give each swear word its sound in `SAYS` of the script (see script_gg01.py), or it comes out wrong.

## Funnier (Evan, Dec 27, 2026, about GG06 and GG07: "this is not funny")
- He wants more cussing, more jokes and light trend jokes, in every video from now on. Dry and polite is not enough: a real laugh every few seconds, not only a clever story.
- One or two trend words at most, light ones that everybody knows, and mostly in videos that go out within a few weeks. They get old fast, so go easy on them in videos for spring and summer. No real people, no brands, no jokes taken from other creators.
- **The kind of funny he picked: TOTAL CHAOS.** Fast, loud and stupid, something insane every two seconds, no logic needed. This wins over rules 2, 4 and 5 under "Writing" and over "dry narrator" under "The show": no more polite chains of "so" and "unfortunately". His sample: "You too." The waiter EXPLODES into tears. The soup starts clapping. A horse walks in. He's the manager. "Who the f*ck said you too?" Everybody points at Greg.
- So: things that should not talk do (soup, lamp, horse), people overreact at once, somebody yells in nearly every shot, the narrator is as lost as Greg. 30 to 40 seconds, short lines, two or three loud extra voices, hard zooms, shaking camera, big sounds and one sudden silence before the best line. Every beat has to be a picture that is funny with the sound off.
- It still needs a stupid little want at the start and a last line that hits it again. Chaos is not a list of random words.
- Everything else stays: nobody really hurt, animals win, no slurs, nothing sexual.
- Titles, descriptions, tags and thumbnails stay clean.

## The voice
Kokoro `am_puck`, speed 1.16. Nobody else on the other channels uses it. One extra voice for a line or two is fine if that character is on screen.

## How to build
- `sh studio/setup.sh`, then `sh studio/setup3d.sh`.
- `g3d.py` is the 3D kit (Kit, put, pic for flat drawings in the scene, shoot for the camera; T, S, RX, RY, RZ). `gg_cast.py` has the cast and the props: `you`, `dog`, `suitdog`, `cat`, `poop`, `sign`, `paper`, `tree`, `bush`, `cloud`, `house`, `fence`, `doghouse`, `mug`. Add new props and people there; do not change how the old ones look.
- `gg_base.py` has the light, the camera, the places `yard`, `room`, `court`, the captions and the renderer; `gg_folk.py` has everybody who is not Greg, and more props (list in log.md, "Learned"). gg02.py and gg03.py show how a video uses them. Put new people and props into gg_folk.py and leave the old ones as they are.
- Names: `ggNN.py`, `script_ggNN.py`, `audio_ggNN.py`. `python3 ggNN.py sheet` draws a still of every shot, `at out.jpg 1.2 3` single moments. `sh studio/fin3d.sh ggNN "GGNN - Name"` renders and mixes (about 5 minutes, two cores).
- 1080x1920, 30 fps, 25 to 35 shots, a cut every 1 to 2 seconds. Every shot shows the thing the narrator is naming, at the moment he names it, never before (a joke seen early is dead). Faces do most of the work: eyes, brows, a look into the camera.
- Things that went wrong in GG01: shots cut off at the sides (widen with `WIDE`), captions over a face or a sign (captions sit at y 1210 to 1510, keep that band free), a label over the caption, the music too loud (voice at least 7.5 dB clear), a character on screen a word too soon.
- `gg_genius.py` (GG132 to GG140): yellow stickers for on-screen text (`TEXT` in the script), the open car `ride`, `street`, `road`, `porch`, cup, can, wing, pizza, milk, phone chat, guards. `audio_genius.py`: `Sound(ep)` with `play` (tune), `x` (effect), `done`. gg140.py has a moving blanket (a mesh made new for every frame).
- Sound: a small band that belongs to the story (GG01: ukulele and tuba, a tango in court). Not the same tune twice. A sound for every joke, and silence before the best one.

## Long videos (one a week, Sunday)
- 1920x1080, 30 fps, 8 to 9 minutes (never under 8:05), about 1,450 to 1,600 words with am_puck at 1.12. `import widescreen` first: g3d.py then draws 1920x1080 too (tested Dec 27, 2026). `finish_long.py` draws in parts, mixes and presses under 95 MB.
- **One story, not Shorts glued together.** One want, one bad idea, and a chain where each fix causes the next problem. Four or five parts, each in a new place with a new person against him, a real turn in the middle (he gets what he wanted, and it is the worst thing so far), a low point where it is quiet for a moment, and an ending that pays off something from the first minute.
- The first 15 seconds: the problem, a picture of how bad it will get, no greeting. A joke or a turn at least every 10 seconds. Let it breathe too: a look, a pause, a silent shot.
- The people around Greg want something of their own. Two or three of them talk, each with an own voice and only while on screen. A long video can have some warmth: he is an idiot, not a mean one.
- Shots of 2 to 5 seconds, 130 to 180 of them. Build five or six good places and shoot them from many sides, at different hours. Moving cameras, not only cuts. No captions burned in; signs and numbers in the picture are fine. Upload nothing with a gap in it: look at a frame every second.
- Swearing: six to twelve strong words in the whole video, none in the first 7 seconds, none in the title or thumbnail.
- Chapters in the description (0:00 first), a title under 70 characters, a 1280x720 thumbnail drawn with the 3D kit (one clear picture, Greg's face large, at most four words, under 2 MB). If YouTube refuses the thumbnail (it did on this channel), leave it out and note it.
- If one run cannot finish it well, commit what is there, write the state in plan.md (`building, half done: ...`) and let the next run go on.

## Checks before posting
1. A still of every shot, large enough to read. 2. A frame every half second of the finished file: nothing cut off, nothing through a wall, captions free. 3. `hear.py` on the finished file, line by line against the script. 4. Length (45 seconds at most), 1080x1920, sound at about -14 LUFS. The first second once more (`open`). 5. Read the story once more as a stranger. Not good enough: set it back to todo and say why in log.md.

## Title, text, settings
- Title: one odd sentence and what came of it, clean, under 100 characters with hashtags. Third person ("He Taught the Neighbor's Dog to Read. Now the Dog Owns His House."). No vidiq_score_title on this channel (credits are short).
- Description: one or two plain sentences, then "New bad ideas every day. Every story is made up. Written, drawn and voiced with AI.", then #comedy #animation #funny.
- Tags: the subject, then funny animation, animated comedy, comedy shorts, 3d animation, funny shorts, bad ideas, bad idea greg.
- Category Comedy (23), not made for kids, realistic-AI answer No (it is a cartoon).
