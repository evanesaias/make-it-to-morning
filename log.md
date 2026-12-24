# Log of nights (newest first)

| Night | Setting | Twist | Choices | Status |
|---|---|---|---|---|
| 4 | Christmas special, 3 AM: thumps on the roof, a present that beeps (carbon monoxide) | The gift tag says "Sorry about the chimney!": whoever got stuck at midnight came back at 3 with an alarm. A giant boot was in the flue | look up the chimney or pull the batteries: BOTH wrong, a third card says get out. No second choice | Ready, not approved. Week 1 file and texts in posts/night-004.md |
| 3 | Mountain lion on a night trail | It was never looking at you: the sunrise throws two shadows, and the light goes off his face | run or stand tall; pick up the flashlight or leave it | Approved by Evan Dec 23. Goes public Dec 24, 2026 5:00 PM Pacific on YouTube (https://youtube.com/shorts/yuLn-KWvq1A) and TikTok (scheduled in vidIQ, post 2550164a-653a-4c02-97d2-1ee5e4acccc9) |
| 2 | Elevator stuck on Christmas Eve | The dead speaker says "It isn't sunrise yet": the clock on screen is the clue. Third A/B card has no answer | climb out the hatch or leave it shut; force the doors or sit and breathe; go with him or listen to her | Approved by Evan Dec 23. Goes public Dec 24, 2026 5:00 AM Pacific on YouTube (https://youtube.com/shorts/67RB909LA8o) and TikTok (scheduled in vidIQ, post 09e5158b-3e8c-4bb3-ac19-0dec46ebb2d6) |
| 1 | Car dead in a blizzard | The field is a lake; bare footprints lead to the window | engine all night or 10 min an hour; eat or melt snow | Public since Dec 23, 2026, posted by hand in YouTube Studio: https://youtube.com/shorts/mUwoJ_9mtYY . On TikTok since Dec 23, 7:55 PM Pacific: https://www.tiktok.com/@make.it.to.mornin/video/7722713918694509837 . Leftover vidIQ draft must NOT be published (it would post twice) |

## Results
- Dec 23, 2026, 11:05 PM Pacific: Night 1 had 1,510 views and 28 likes on YouTube after 8.5 hours, still no comments. Views keep coming (about 160 an hour), likes have slowed. Nights 2 and 3 are uploaded and scheduled, not public yet, so there is nothing to compare with.
- Dec 23, 2026, 8:05 PM Pacific: Night 1 had 1,043 views and 27 likes on YouTube after 5.5 hours, still no comments.
- Dec 23, 2026, 5:20 PM Pacific: Night 1 had 359 views and 9 likes in under 3 hours, no comments yet. Too early to say what holds viewers. That is why nights 2 and 3 end on something people can answer (A or B; "where did you first see it?").

## What was breaking out (Dec 23, 2026)
- A bear in your tent: 2.4M views in 2 days (Little Joys). Never sleep on the forest floor: 7M. Surrounded by wolves: 1M. Stuck in an elevator: 302K in 6 days. Horror "rules" for Christmas: 264K in 5 days.
- Titles that score best: "If (danger), DO NOT (order)". 98 for night 2, 95 for night 3.

## Posting (this worked Dec 23, 2026; only after Evan says yes to the exact videos)
- YouTube: vidIQ drops `publishAt` on a YouTube draft. The reply shows the time, but reading the draft back does not, and a draft with no time goes public the moment it is published. So: set the draft to private with `publishAt` null, read it back, publish it, and wait for the video ID (under a minute). Then call `vidiq_update_video` with privacyStatus private and `publishAt` in UTC, and check `scheduledPublishAt` with `vidiq_user_videos`. Never publish a public draft that reads back without a time.
- Check the tags after the upload. Night 3 arrived on YouTube with none, so they were added with `vidiq_update_video` (send the time again in the same call).
- TikTok: here the time does stick. Put `publishAt` on the draft, read it back, publish it, and the status says `scheduled`. For nights 1 to 3 Evan chose: everyone can watch, comments on, AI label on, music terms accepted. He has not said yet if every new night goes on TikTok, so ask him.
- vidIQ has no "made for kids" setting. Evan chose not made for kids, so the channel default in YouTube Studio has to say that.

## For the next nights
- Do not repeat these devices soon: a voice on a speaker, a stranger who comes too early, a hidden figure in the background, footprints, a second shadow, "help comes at sunrise".
- Settings not used yet: chairlift stopped overnight, capsized boat, lost in a cave, flooded house (attic or roof), broken-down train, fire lookout tower.
- New in the kit: `[.3]` in a script line is a pause; `hear.py` writes down what a viewer hears; `sound.put_voices`, `by_shot` and `mixdown` replace the copied mixing code; `assets.py` has the forest, mountain lion, deer, Christmas tree, phone, sitting pose, moon and title lettering. The renderer now keeps the exact drawn colours (they were slightly off in night 1).
