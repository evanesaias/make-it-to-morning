# Log of nights (newest first)

| Night | Setting | Twist | Choices | Status |
|---|---|---|---|---|
| 3 | Mountain lion on a night trail | It was never looking at you: the sunrise throws two shadows, and the light goes off his face | run or stand tall; pick up the flashlight or leave it | vidIQ draft 1b94fb73-3f5a-44da-ba2d-6b1e9b192429, planned Dec 24, 2026 5:00 PM Pacific. WAITING for Evan's yes, not scheduled |
| 2 | Elevator stuck on Christmas Eve | The dead speaker says "It isn't sunrise yet": the clock on screen is the clue. Third A/B card has no answer | climb out the hatch or leave it shut; force the doors or sit and breathe; go with him or listen to her | vidIQ draft 197bcc58-4a32-4650-bd04-3572cf4cb1a9, planned Dec 24, 2026 5:00 AM Pacific. WAITING for Evan's yes, not scheduled |
| 1 | Car dead in a blizzard | The field is a lake; bare footprints lead to the window | engine all night or 10 min an hour; eat or melt snow | Public since Dec 23, 2026, posted by hand in YouTube Studio: https://youtube.com/shorts/mUwoJ_9mtYY . Leftover vidIQ draft must NOT be published (it would post twice) |

## Results
- Dec 23, 2026, 5:20 PM Pacific: Night 1 had 359 views and 9 likes in under 3 hours, no comments yet. Too early to say what holds viewers. That is why nights 2 and 3 end on something people can answer (A or B; "where did you first see it?").

## What was breaking out (Dec 23, 2026)
- A bear in your tent: 2.4M views in 2 days (Little Joys). Never sleep on the forest floor: 7M. Surrounded by wolves: 1M. Stuck in an elevator: 302K in 6 days. Horror "rules" for Christmas: 264K in 5 days.
- Titles that score best: "If (danger), DO NOT (order)". 98 for night 2, 95 for night 3.

## Posting: vidIQ drops the planned time (seen Dec 23, 2026)
- Setting `publishAt` on a draft looks right in the reply, but reading the draft back shows no time (tried on create, on update, and on the YouTube destination itself). A draft with no time goes public the moment it is published.
- So, only after Evan says yes: set the draft to private, publish it, then call `vidiq_update_video` with privacyStatus private and the `publishAt` time in UTC, and check it. Do one video first. Never publish a public draft that reads back without a time.
- vidIQ has no "made for kids" setting. Evan chose not made for kids, so the channel default in YouTube Studio has to say that.

## For the next nights
- Do not repeat these devices soon: a voice on a speaker, a stranger who comes too early, a hidden figure in the background, footprints, a second shadow, "help comes at sunrise".
- Settings not used yet: chairlift stopped overnight, capsized boat, lost in a cave, flooded house (attic or roof), broken-down train, fire lookout tower.
- New in the kit: `[.3]` in a script line is a pause; `hear.py` writes down what a viewer hears; `sound.put_voices`, `by_shot` and `mixdown` replace the copied mixing code; `assets.py` has the forest, mountain lion, deer, Christmas tree, phone, sitting pose, moon and title lettering. The renderer now keeps the exact drawn colours (they were slightly off in night 1).
