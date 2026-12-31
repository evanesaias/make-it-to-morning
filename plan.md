# Plan: Dec 25, 2026 to Jan 31, 2027

Evan's choice (Dec 24, 2026): 2 Shorts a day plus 1 long video every Sunday, made in advance. (Since Dec 25 he does not approve each week any more, see the next section.) Every Short also goes on TikTok: everyone can watch, comments on, AI label on, music terms accepted. YouTube: public at its time, not made for kids, Entertainment, realistic-AI answer No.

## Posting times since Dec 30, 2026 (Evan's decision; it replaces every older time and every "2 a day" in this file, in GUIDE.md and in log.md)
- **Shorts: 7:00 PM America/Chicago, at most one per calendar day, the same time on YouTube, TikTok and Instagram.** In UTC that is 01:00 of the next day, and 00:00 of the next day from March 14 on (summer time). One a day through January 31, 2027, then two a week, on the days in the tables below (Tuesday and Friday), through July 2.
- Long videos stay as they are: one each Sunday, 3:00 PM Pacific, YouTube only.
- A new Short takes the next free slot after the last queued one. So the column "Goes out" is out of date for Shorts: what counts is the queue at vidIQ, and for nights that are not made yet only the weekday (Tuesday, Friday).
- Before scheduling any Short: `vidiq_social_post_list` for all three accounts. If any future day still has two Shorts of this channel on the same platform, the queue is still being respaced: schedule no Shorts in this run, leave them `ready`, a later run does it.
- **The queue, read on Dec 30, 2026, 18:40 UTC and again, unchanged, at 20:00 UTC and on Dec 31 at 01:21 and 02:46 UTC: the respacing was begun in another chat at 08:59 UTC and stopped at 09:01 UTC.** (On Dec 31, by Chicago's calendar: TikTok still has two or three Shorts on each day from Jan 2 to Jan 16, Instagram two on each of the same days and on Feb 1. At vidIQ nothing waits any more for YouTube, so its own times are only seen with `vidiq_user_videos`.) Evan was told on Dec 30 at 18:43 UTC (one notification, do not send it again). Whoever goes on with it, this is what is done and what is not (all times UTC, one Short a day at 01:00):
  - YouTube: Nights 15 to 26 are moved (Dec 31 to Jan 11, one a day). Nights 27 to 45 still have their old times (01:00 and 08:00 UTC), so on Chicago's calendar Jan 5 to Jan 14 have two or three each. Nights 46 to 49 are up, private, without a time, see "Open uploads".
  - TikTok: Nights 16 to 19 are moved (Jan 1, 2, 3, 4). Nights 20 to 49 still have their old times, so Jan 2 and Jan 3 have three each (Nights 18 and 21 at the same minute, 19 and 23 as well). The new posts of Nights 16 and 17 have the YouTube description as their TikTok text instead of the TikTok one.
  - Instagram: Nights 16 to 19 are cancelled and have no new time. Night 3 now goes out on Jan 31, Night 5 on Feb 1, Night 6 on Feb 2 (the same minute as Night 7). Nights 20 to 49 still have their old times.
- Counted on Dec 30, if the queue keeps the order of the numbers (Night 15 on Dec 30, Night 47 on Jan 31, Night 7 on Feb 1, Nights 48 and 49 on Feb 2 and 5): Night 50 goes out on Feb 9, Night 51 on Feb 12, Night 52 on Feb 16, Night 53 on Feb 19, and the last slot, July 2, belongs to about Night 91. Nights 92 to 123 have no slot any more. So everything from Night 48 on goes out AFTER L6 (Jan 31), see "Which part a night belongs to" in story.md, and the promise in the description is "New nights every Tuesday and Friday, and a big one every Sunday."

## Evan's decisions of Dec 25, 2026 (they replace the older rules about approval in this file)
- Evan, Dec 25, 2026 (in the Crooked Getaway chat): January 17, 2027 is a hard deadline, because his Claude plan runs out then. After that no run can build, upload or set a time. So a video only counts as done when it is on YouTube with its time set (and on TikTok, where that applies), not when it is waiting somewhere. Quality rules stay as they are.
- "When you get the videos done just start scheduling them on all accounts", and yes to: schedule weeks 1 and 2 now, and from now on schedule every new video as soon as it is done, without showing him each week first. (Said in the chat of the daily Shorts run.)
- So the run that finishes a video also schedules it: YouTube at its time in this file, and every Short on TikTok at the same time, the way "Posting" in log.md describes, with his settings below. Long videos: YouTube only. Look at `vidiq_social_post_list` first: nothing goes out twice. Read the times back, then set the status to `scheduled`.
- `ready` means finished but not scheduled. The daily Shorts run looks for such videos first (also long ones that another run has built) and schedules them before it builds anything new.
- Nobody looks at a video between the run that makes it and the public, so the checks in GUIDE.md are the last ones. If it is not good enough, it stays `todo`.
- Dec 25, 2026, 19:03 UTC: he said OK to changing all four scheduled tasks, so their instructions now say the same as this section. A run that was started before that with the older text (ask him first) follows this section too: finished videos are scheduled, nobody asks him.
- Dusty Disasters was stopped and deleted by Evan on Dec 29, 2026 (he wants to rebrand that channel). Never schedule, publish or rebuild its videos. `studio/dd_sound.py` stays only because Bad Idea Greg uses it. Crooked Getaway became Bad Idea Greg (3D comedy, folder bad-idea-greg) on Dec 27, 2026.

## Instagram (Evan, Dec 27, 2026, 05:05 UTC: "I connected a instagram for make it to morning so set it up for me")
- Account @makeit_to_morning, platformAccountId 29529505996676514 (`vidiq_social_account_list`, it can publish). It belongs to Make It To Morning only, never to Dusty Disasters or Crooked Getaway.
- So every Short now goes to three places: YouTube, TikTok and Instagram. Where a task text or an older line only says "YouTube and TikTok", this section is newer. Long videos stay YouTube only.
- Instagram goes out at the TikTok time, with the TikTok caption, as a normal Reel. It costs no credits.
- Make it a draft of its own with only the Instagram destination (media: the uploadId of the video, `publishAt` on the destination) and publish that. Do not add it to a post whose YouTube part is still waiting. Look at `vidiq_social_post_list` with platform INSTAGRAM first: nothing goes out twice.
- Scheduled on Dec 27: Nights 8 to 31 and Night 7 (Feb 2), 25 Reels. The first is Night 8, Dec 27, 13:00 UTC. Still to do for every Short from Night 32 on, by the run that makes it.
- Extra 1 is up too (Dec 27, 05:35 UTC, Evan: "lets post the most recent video on reels for me"): https://www.instagram.com/reel/DhcLwhGBhWc/
- Nights 1 to 6 are scheduled there too (Evan said yes, Dec 27), one a day at 19:00 UTC: Night 1 Dec 27, Night 4 Dec 28, Night 2 Dec 29, Night 3 Dec 30, Night 5 Dec 31, Night 6 Jan 1. So every finished Short is on Instagram or has its time.
- The AI info label of Instagram is off (vidIQ only sets it when the owner asks). The caption says that the video is made with AI.

## Times and money (vidIQ, Dec 25, 2026, Evan: "Have vidiq optimize every channel")
- YouTube Shorts go out at 12:00 AM and 5:00 PM Pacific, long videos on Sunday at 3:00 PM Pacific. vidIQ's data on English channels: 5:00 PM is the best hour of every day, 5:00 AM is a weak one, and our own two 5:00 AM Shorts did far worse than the two afternoon ones. 12:00 AM means the first minute of that date (08:00 UTC, 07:00 UTC from March 14).
- TikTok stays at 5:00 AM and 5:00 PM Pacific: there the 5:00 AM Short did as well as the evening one. (The task text says "TikTok at the same time"; this line is newer.)
- Around Jan 2 compare the midnight Shorts (6, 8, 10, 12) with the 5:00 AM ones (2, 4) and write the answer here. If midnight is not better, try 8:00 PM.
- YouTube's bar for ad money goes up on February 1, 2027 for channels that are not in yet: 1,000 subscribers plus 8,000 watch hours in 365 days or 20 million Shorts views in 90 days (until then 4,000 hours or 10 million). The smaller step stays: 500 subscribers plus 3,000 hours or 3 million Shorts views, for memberships and Super Thanks. Source: https://support.google.com/youtube/answer/12843009 . Views in the Shorts feed do not count as watch hours, so the hours have to come from the long videos: give them the best stories and titles.
- Subscribers are the slow part (19 from about 20,000 views). Give people a reason to come back for the next night, without breaking the loop.

## Subscribers (Evan, Dec 27, 2026: "so what can we do to make them subscribe", and yes to the proposal)
- Decided: Shorts from Night 32 on and long videos from L6 on carry the four things in GUIDE.md, "Follow him" (night number, more of the one with the light, asking once, a promise that is true). Where a task text says nothing about it, this counts.
- By hand in YouTube Studio, told to him: "Related video" on Nights 1 and 3 to the first long video, end screens on the long videos, phone verification.

## Open uploads (nothing is waiting at vidIQ any more; Nights 46 to 49 only need a time)
YouTube takes 10 uploads in 24 hours from a channel that is not verified by phone. On Dec 28 ten went up between 19:14 and 19:33 UTC (Nights 31 to 37, L5, L6, L7), on Dec 29 ten more between 19:29 and 19:48 UTC (Nights 38 to 45, L8, L9). All twenty have their times and tags, read back on Dec 29 at 19:50 UTC. How it goes with later ones: they wait at vidIQ (status `submitted`) and go up by themselves as soon as the limit allows it, one every two minutes, in the order they came in, as private, and nobody can see them until they get a time. Then:
**Dec 30, 2026, 20:00 UTC: L10, Nights 46 to 49 and L11 went up between 19:44 and 19:55 UTC.** L10 and L11 have their times and tags. Nights 46 to 49 are private and have NO time on purpose: the old times below are two a day, and the queue is still being respaced. Whoever finishes the respacing gives them their new 01:00 UTC slots with `vidiq_update_video` (video IDs in the table; tags are already right, read back). L12 went up at 21:07 UTC and has its time and tags, read back. Three more uploads are free on Dec 30, and ten again from Dec 31, 19:44 UTC on.

1. `vidiq_social_post_list` (free; from 2026-12-25, limit 50, only the YouTube account): is the YouTube one `completed`? Then `platformPostId` is the video ID.
2. `vidiq_update_video` with private plus its time as `publishAt` (Shorts: the next free 01:00 UTC slot by the rule at the top, never one of the old times) (5 credits each), and the tags from the post file in the same call (`python3 studio/post_texts.py night-031` prints them). The earliest first.
3. One `vidiq_user_videos` at the end: are all times and tags there? (This is the daily check, too: write the views into "Results" in log.md.) Then set the status in the tables to `scheduled` and delete the row here.
   Never cancel one because it waits; vidIQ may show an earlier `waitingUntil` and then wait again.
4. If one still waits, leave it. If one says `failed` with `limitReached`: send that destination again with all its settings and `allowDeferral` true (see "Posting" in log.md). Never a new draft.

| Video | YouTube time (UTC) | postId | publicationId (YouTube) |
|---|---|---|---|
| Night 46, video ID `6m6LlDGlE7E` | none yet (was 2027-01-15T08:00:00Z) | 19dad300-5247-414b-9228-6dd867cae746 | 86ce1882-7d92-4c35-a105-0dbd3f811f58 |
| Night 47, video ID `L8ebZPGpxHk` | none yet (was 2027-01-16T01:00:00Z) | 7cd077bb-8fc0-4003-8026-1935c42d3c28 | 0f5c5a81-1218-4b25-bdc6-f18a5a383404 |
| Night 48, video ID `T97oEIR-oAo` | none yet (was 2027-01-16T08:00:00Z) | 566bde6a-23a8-44ae-9370-c0e90cf9e1f5 | bfa7accd-c641-4b6c-836d-60096101c15d |
| Night 49, video ID `V1sJRAzz6EU` | none yet (was 2027-01-17T01:00:00Z) | 2025ca57-d27d-43b4-bb0c-71adb37bbde1 | 8071c757-7099-4f42-90ec-aa88e8cceb5d |

**The line is open again (Dec 26, 19:10 UTC).** L1, L2, Extra 1 and Nights 16 to 22 are up, with their times and tags, read back. So a finished video is handed in right away again, YouTube and TikTok together (YouTube with `allowDeferral` true), and gets a row here. Nothing is kept back as a draft any more. Only if a video is due in less than two days: count how many are waiting, because number eleven goes up a day later. Ten a day are enough for everything (about 130 uploads until January 17).

**Extra 1 and Night 7 are done (Dec 26, 19:12 UTC).** Evan asked for a new Short on every channel to go out next, so Extra 1 (https://youtu.be/Xkww43pSEUk) has Night 7's old slot, Dec 27, 01:00 UTC, and Night 7 (https://youtu.be/00i5DMpaXhY) goes out on Feb 2, 2027, 01:00 UTC, on YouTube and TikTok.

## How a building run works
1. Pull `main`. Take the two lowest nights with status `todo` (or `building` for more than 3 hours). Set them to `building <UTC time>` and push at once. If the push is refused, pull and pick again: another run may be working.
2. NEW RULE from Evan, Dec 25, 2026: everything through July 4, 2027 (Night 123, L28) must be ready by January 17, 2027, so ALL weeks are open now. Build in order, lowest number first. The rest of this point no longer applies. (Old rule: Never build past the week that is open. A week opens on the Thursday eight days before it starts (week 1 and week 2: Dec 24; week 3: Dec 31; week 4: Jan 7; week 5: Jan 14; week 6: Jan 21). If nothing in an open week is left, stop.)
3. Settings are a plan, not a promise. From week 2 on, look at the results in log.md and swap a setting if something else is clearly holding viewers better. Write the swap here. If a setting has no good official source, swap it.
4. Follow GUIDE.md. From Night 26 and L4 on, "Evan's variety rules" there decide the kind of title and the shape of the story by the night number, and story.md holds the running story (Evan, Dec 26, 2026). Stories must not feel like one template: change the structure as well as the scenery (no A/B cards some nights, a different narrator problem, a choice where both are wrong, a story told backwards from sunrise). Read the last ten rows of log.md for twists already used.
5. Push the finished mp4 (under 95 MB) to branch `outbox-w<week>` as `night-004.mp4`, adding to the branch and keeping what is there (`sh studio/outbox.sh outbox-w3 "studio/out/Night 33 - Name.mp4" night-033.mp4 "Night 33: video"` does it without fetching the other videos). Import it into vidIQ with `vidiq_video_upload`.
6. Write `posts/night-004.md`: title (score 90 or more), description with sources, tags, vidIQ uploadId, raw URL with commit SHA, length. Set status `ready`. Add the row to log.md.
7. Schedule it (Evan's decisions of Dec 25, above), set the status in the table, in the post file and in log.md. Do not message him about single videos.
8. When every video of a week has been public for two days, delete that week's outbox branch.

## Sunday long videos (16:9, 8 to 10 minutes, 3:00 PM Pacific, YouTube only)

| No. | Sunday | Story | Status |
|---|---|---|---|
| L1 | Dec 27 | Snowed in at a mountain cabin: 7 nights until the road opens | scheduled |
| L2 | Jan 3 | Fire lookout tower: 5 nights alone above the trees | scheduled |
| L3 | Jan 10 | Life raft: 6 nights on the open ocean, and every night the same ship comes back ("The Same Ship") | scheduled |
| L4 | Jan 17 | Zombie week: 5 nights with the government's own zombie rules, which the CDC really wrote in 2011 ("The Slowest Parade") | scheduled |
| L5 | Jan 24 | Lost in the desert: 4 nights at a phone booth that rings ("We've been trying to reach you") | scheduled |
| L6 | Jan 31 | The light in the blizzard: four nights at a frozen lake, counted backwards, and night one is Night 1 ("It waved first"). The answer of the running story | scheduled |

Long videos are new stories, never Shorts glued together: several nights with rising trouble, chapters, shots of 4 to 8 seconds, a real ending. Under 95 MB.

## Christmas special, Night 4 (Evan's request, Dec 24)
Christmas in every shot: tree lights, stockings, snow on the roof, cookies and milk, sleigh bells in the score (own music, no known carols). Story idea: 3 AM, thumps on the roof, then the alarm goes off. The order: do NOT go check the chimney, get outside to fresh air and call for help from there (check every step with CPSC, CDC or USFA that day). At sunrise the crew finds what blocked the chimney, and that is the twist. Keep it playful and PG, and never say whether Santa is real. Title starts with Christmas danger; use #christmas as one of the title hashtags.

## Week 1: Dec 25 to Dec 31

Nights 5 to 15 are scheduled on YouTube and TikTok, times read back on Dec 25, 18:36 UTC. Nobody may post them again. Before posting anything, look at `vidiq_social_post_list`: nothing may go out twice.

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 4 | Dec 25, 5:00 AM | CHRISTMAS SPECIAL (Evan asked for this one): 3 AM on Christmas, thumps on the roof, then the carbon monoxide alarm | scheduled |
| 5 | Dec 25, 5:00 PM | A bear standing outside your tent | scheduled |
| 6 | Dec 26, 12:00 AM (TikTok 5:00 AM) | Chairlift stopped overnight | scheduled |
| 7 | Feb 1, 5:00 PM (was Dec 26) | You fall through lake ice | scheduled |
| Extra 1 | Dec 26, 5:00 PM | Ice fishing hut, a shadow on the canvas (Evan's request, Dec 26) | scheduled |
| 8 | Dec 27, 12:00 AM (TikTok 5:00 AM) | Wolves around the cabin | scheduled |
| 9 | Dec 27, 5:00 PM | Knock at the door in a winter blackout | scheduled |
| 10 | Dec 28, 12:00 AM (TikTok 5:00 AM) | Boat capsized on a night sea | scheduled |
| 11 | Dec 28, 5:00 PM | Lost on a desert hike with no water | scheduled |
| 12 | Dec 29, 12:00 AM (TikTok 5:00 AM) | A shark circling your kayak at dusk | scheduled |
| 13 | Dec 29, 5:00 PM | Train dead in a tunnel | scheduled |
| 14 | Dec 30, 12:00 AM (TikTok 5:00 AM) | Moose blocking the trail | scheduled |
| 15 | Dec 30, 5:00 PM | Flashlight dies deep in a cave | scheduled |
| 16 | Dec 31, 12:00 AM (TikTok 5:00 AM) | New Year's Eve firework that did not go off | scheduled |
| 17 | Dec 31, 5:00 PM | Car stalled on the railroad tracks after midnight | scheduled |

## Week 2: Jan 1 to Jan 7

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 18 | Jan 1, 12:00 AM (TikTok 5:00 AM) | Avalanche buries the trail | scheduled |
| 19 | Jan 1, 5:00 PM | House fire and the door handle is hot | scheduled |
| 20 | Jan 2, 12:00 AM (TikTok 5:00 AM) | Alligator by the canal | scheduled |
| 21 | Jan 2, 5:00 PM | Flooded road at night | scheduled |
| 22 | Jan 3, 12:00 AM (TikTok 5:00 AM) | Gas smell in the basement | scheduled |
| 23 | Jan 3, 5:00 PM | Hotel fire on the ninth floor | scheduled |
| 24 | Jan 4, 12:00 AM (TikTok 5:00 AM) | Rip current at sunset | scheduled |
| 25 | Jan 4, 5:00 PM | Tornado siren in the dark | scheduled |
| 26 | Jan 5, 12:00 AM (TikTok 5:00 AM) | Power line down on your car (true story: 34 cars in Maryland) | scheduled |
| 27 | Jan 5, 5:00 PM | Swallowed by a grain bin (Carl) | scheduled |
| 28 | Jan 6, 12:00 AM (TikTok 5:00 AM) | Canoe flips on a cold river (the beaver) | scheduled |
| 29 | Jan 6, 5:00 PM | Tide coming in over the mudflats (the long way) | scheduled |
| 30 | Jan 7, 12:00 AM (TikTok 5:00 AM) | Tent collapsing under snow | scheduled |
| 31 | Jan 7, 5:00 PM | Lightning on an open ridge | scheduled |

## Week 3: Jan 8 to Jan 14

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 32 | Jan 8, 12:00 AM (TikTok and Instagram 5:00 AM) | A 1,578-foot wave in Alaska (true story, August 10, 2025: one tent, and the water stops inches from it). Swapped on Dec 27 for "Tsunami siren at a beach motel": 32 is a true-story night, and this one is true | scheduled |
| 33 | Jan 8, 5:00 PM | Earthquake while you sleep (the bed has wheels) | scheduled |
| 34 | Jan 9, 12:00 AM (TikTok and Instagram 5:00 AM) | Eye of the hurricane (you are the pelican) | scheduled |
| 35 | Jan 9, 5:00 PM | Snakebite far from the road (the bag that talks) | scheduled |
| 36 | Jan 10, 12:00 AM (TikTok and Instagram 5:00 AM) | Cut off by the tide in a sea cave (a piece of the ocean stays, it thinks he is the moon) | scheduled |
| 37 | Jan 10, 5:00 PM | Car sinking in a lake (one minute in real time, his mom's tape) | scheduled |
| 38 | Jan 11, 12:00 AM (TikTok and Instagram 5:00 AM) | Water in a space helmet (true story, July 16, 2013: a spacewalk, a night that is half an hour long). Swapped on Dec 28 for "Bison in the campground": 38 is a true-story night, and the bison fit Night 40 | scheduled |
| 39 | Jan 11, 5:00 PM | Volcano ash falling at night | scheduled |
| 40 | Jan 12, 12:00 AM (TikTok and Instagram 5:00 AM) | Bison in the campground (from the bison's side: a guided tour; came from Night 38, "Heat wave with the power out" is free again) | scheduled |
| 41 | Jan 12, 5:00 PM | Whiteout on a summit (a cabin that does not get any bigger) | scheduled |
| 42 | Jan 13, 12:00 AM (TikTok and Instagram 5:00 AM) | Bee swarm on the trail (he is in the car, the bees are on it, and they vote) | scheduled |
| 43 | Jan 13, 5:00 PM | Locked out on a roof in January (forty-one pigeons, and the man who feeds them) | scheduled |
| 44 | Jan 14, 12:00 AM (TikTok and Instagram 5:00 AM) | Overboard forty miles out with two rubber boots, a true story (was "Small boat in thick fog", which is free again) | scheduled |
| 45 | Jan 14, 5:00 PM | Flash flood in a slot canyon (and who has stitched it) | scheduled |

## Week 4: Jan 15 to Jan 21

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 46 | Jan 15, 12:00 AM (TikTok and Instagram 5:00 AM) | Wildfire crossing the only road out (told by a tortoise with a hole of fifteen feet) | TikTok and Instagram scheduled, on YouTube as private without a time until the queue is respaced (see "Open uploads") |
| 47 | Jan 15, 5:00 PM | Mudslide after the rain stops (a picture that will not hang straight) | TikTok and Instagram scheduled, on YouTube as private without a time until the queue is respaced (see "Open uploads") |
| 48 | Jan 16, 12:00 AM (TikTok and Instagram 5:00 AM) | A bat in your bedroom, and who bit whom (came from Night 51; "Life raft, first night" is gone, because L3 is a life raft) | TikTok and Instagram scheduled, on YouTube as private without a time until the queue is respaced (see "Open uploads") |
| 49 | Jan 16, 5:00 PM | Frostbite on the walk home: twelve streetlights, three doors, and the last two are broken (a real ending) | TikTok and Instagram scheduled, on YouTube as private without a time until the queue is respaced (see "Open uploads") |
| 50 | next free slot after Night 49 | Lost on the highest mountain in Colorado at night, and a number he does not know keeps calling (a true story, October 2021). Swapped on Dec 30 for "Black ice on a bridge": 50 is a true-story night, and the bridge went to Night 51 | ready since Dec 30 (vidIQ uploadId ea6d6dea-e610-4017-b0a3-c34feb0c2994, texts in posts/night-050.md). Not scheduled: the queue was still being respaced, see the rule at the top |
| 51 | next free slot after Night 50 | Black ice on a bridge, and somebody is sweeping in front of his car (came from Night 50. "Heat wave with the power out" is free again: it belongs into June, see log.md; also free: small boat in thick fog, tsunami siren at a beach motel) | ready since Dec 30 (vidIQ uploadId 1fe9a4ea-d8e5-4734-b528-bf51c0877b8a, texts in posts/night-051.md). Not scheduled: the queue was still being respaced, see the rule at the top |
| 52 | next free slot after Night 51 | Your friend stops shivering, told by a wood frog in Alaska | ready since Dec 31 (vidIQ uploadId 87aa88af-47ab-4623-b9da-91819f6c0c59, texts in posts/night-052.md). Not scheduled: the queue was still being respaced, see the rule at the top |
| 53 | next free slot after Night 52 | Upside down in a tree well: two boots in the snow, and everybody thinks that is only Gary, the dummy | ready since Dec 31 (vidIQ uploadId 38a98eea-321c-48e1-a2cf-ac4af91689f5, texts in posts/night-053.md). Not scheduled: the queue was still being respaced, see the rule at the top |
| 54 | Jan 19, 12:00 AM (TikTok 5:00 AM) | Night swim among jellyfish | todo |
| 55 | Jan 19, 5:00 PM | Trapped in a parking garage | todo |
| 56 | Jan 20, 12:00 AM (TikTok 5:00 AM) | Plane evacuation slide in the dark | todo |
| 57 | Jan 20, 5:00 PM | Dust storm on the highway | todo |
| 58 | Jan 21, 12:00 AM (TikTok 5:00 AM) | Lost in a corn maze after closing | todo |
| 59 | Jan 21, 5:00 PM | Fallen tree blocks the way out in an ice storm | todo |

## Week 5: Jan 22 to Jan 28

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 60 | Jan 22, 12:00 AM (TikTok 5:00 AM) | Headache and stumbling at high altitude | todo |
| 61 | Jan 22, 5:00 PM | Locked in a walk-in freezer | todo |
| 62 | Jan 23, 12:00 AM (TikTok 5:00 AM) | Ferris wheel stuck at the top | todo |
| 63 | Jan 23, 5:00 PM | Shut in a shopping mall overnight | todo |
| 64 | Jan 24, 12:00 AM (TikTok 5:00 AM) | Lighthouse in a storm | todo |
| 65 | Jan 24, 5:00 PM | Wild hogs around the truck | todo |
| 66 | Jan 25, 12:00 AM (TikTok 5:00 AM) | Crocodile river crossing | todo |
| 67 | Jan 25, 5:00 PM | Left behind by the dive boat | todo |
| 68 | Jan 26, 12:00 AM (TikTok 5:00 AM) | Old mine shaft in a ghost town | todo |
| 69 | Jan 26, 5:00 PM | Shelter-in-place alert on every phone | todo |
| 70 | Jan 27, 12:00 AM (TikTok 5:00 AM) | Off the boardwalk at the hot springs | todo |
| 71 | Jan 27, 5:00 PM | Snowmobile dead miles from camp | todo |
| 72 | Jan 28, 12:00 AM (TikTok 5:00 AM) | Hot air balloon down in the trees | todo |
| 73 | Jan 28, 5:00 PM | Stuck in a storm drain when it rains | todo |

## Week 6: Jan 29 to Jan 31

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 74 | Jan 29, 12:00 AM (TikTok 5:00 AM) | Sinkhole opens in the street | todo |
| 75 | Jan 29, 5:00 PM | Airboat dead in the swamp | todo |
| 76 | Jan 30, 12:00 AM (TikTok 5:00 AM) | Cable car swinging in the wind | todo |
| 77 | Jan 30, 5:00 PM | Swinging bridge with broken planks | todo |
| 78 | Jan 31, 12:00 AM (TikTok 5:00 AM) | A week-long blackout, first night | todo |
| 79 | Jan 31, 5:00 PM | Back to the blizzard: who was carrying the light (sequel to Night 1) | todo |


# February and March (Evan's order, Dec 24, 2026: 3 months in advance)

From Feb 1 the pace is 2 Shorts and 1 long video a week. All weeks are open (Evan, Dec 25, 2026), in order, after everything through Night 79 and L6 is ready. Before building one, look at the results in log.md and swap settings that work badly. Same rules, same weekly approval, TikTok for the Shorts as before. The settings are ideas: check that a good official source exists, or swap.


## Week 7: Feb 1 to Feb 7

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 80 | Feb 2, 5:00 PM | Attic of a flooded house | todo |
| 81 | Feb 5, 5:00 PM | Elevator at the bottom of a flooding shaft | todo |
| L7 | Feb 7, 3:00 PM | Fishing boat with a dead engine: 5 nights adrift, tied to a buoy that never moves, and every night the lighthouse is somewhere else ("Stay Put") | scheduled |

## Week 8: Feb 8 to Feb 14

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 82 | Feb 9, 5:00 PM | Bridge that sways too much | todo |
| 83 | Feb 12, 5:00 PM | Locked in a museum after closing | todo |
| L8 | Feb 14, 3:00 PM | A job at the South Pole for one night, and the night lasts six months; a voice on the radio says good morning from the other end of the world ("Only One Night"; was "Alone at a polar research hut: 6 nights") | scheduled |

## Week 9: Feb 15 to Feb 21

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 84 | Feb 16, 5:00 PM | Snowplow driver, alone on the pass | todo |
| 85 | Feb 19, 5:00 PM | Rowboat with one oar on a foggy lake | todo |
| L9 | Feb 21, 3:00 PM | A town with no lake fills up with water, four nights on the roofs, and a hopscotch rhyme that comes true one line a night ("One for the Cow"; was "A flooded valley: 4 nights on the roofs") | scheduled |

## Week 10: Feb 22 to Feb 28

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 86 | Feb 23, 5:00 PM | Farmhouse, dust devils and a missing barn roof | todo |
| 87 | Feb 26, 5:00 PM | Subway car stopped under the river | todo |
| L10 | Feb 28, 3:00 PM | The night train to Morning gets in on February 29, and it is 2027, so it rolls into the empty boxes at the end of the calendar page ("The 29th"; was "The night train that never arrives") | scheduled |

## Week 11: Mar 1 to Mar 7

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 88 | Mar 2, 5:00 PM | A hiking hut with one bunk too many | todo |
| 89 | Mar 5, 5:00 PM | Greenhouse in a hailstorm | todo |
| L11 | Mar 7, 3:00 PM | Five nights in a flooded cave, told by sound: his lights go out one by one, and he does not tell her ("How's Your Head") | scheduled |

## Week 12: Mar 8 to Mar 14

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 90 | Mar 9, 5:00 PM | Night bus at the last stop | todo |
| 91 | Mar 12, 5:00 PM | Ice storm at a radio tower | todo |
| L12 | Mar 14, 3:00 PM | Seven nights on a desert island with a lighthouse: every morning a bottle brings an answer made of his own words ("Far Enough") | scheduled |

## Week 13: Mar 15 to Mar 21

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 92 | Mar 16, 5:00 PM | A quarry at dusk with the pumps off | todo |
| 93 | Mar 19, 5:00 PM | Houseboat that has come untied | todo |
| L13 | Mar 21, 3:00 PM | A closed ski resort in a storm: 5 nights (Night 53 already has a ski hill: `assets_gary.py` has the slope in four lights, a hut, a sled, skiers and Gary the dummy, who may come back; not the tree well, the three whistles or the dummy joke again) | building since Dec 31, 04:26 UTC |

## Week 14: Mar 22 to Mar 28

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 94 | Mar 23, 5:00 PM | A theater when the lights go out | todo |
| 95 | Mar 26, 5:00 PM | Wind turbine, stuck at the top | todo |
| L14 | Mar 28, 3:00 PM | A city with no power: 7 winter nights | todo |

## Week 15: Mar 29 to Apr 4

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 96 | Mar 30, 5:00 PM | A ferry in heavy swell | todo |
| 97 | Apr 2, 5:00 PM | The last night shift at a mountain observatory | todo |
| L15 | Apr 4, 3:00 PM | The very last night: why he has a moon for a head | todo |


# April to July (Evan's order, Dec 25, 2026: enough videos for 6 months)

Same pace and rules as February and March.


## Week 16: Apr 5 to Apr 11

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 98 | Apr 6, 5:00 PM | A drive-in movie after the last car leaves | todo |
| 99 | Apr 9, 5:00 PM | Beach cave with a high-water line above your head (Night 36 already is a sea cave with a high-water mark: take another place, or something quite different about it) | todo |
| L16 | Apr 11, 3:00 PM | A circus train stopped in the prairie: 4 nights | todo |

## Week 17: Apr 12 to Apr 18

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 100 | Apr 13, 5:00 PM | A cattle stampede in the dark | todo |
| 101 | Apr 16, 5:00 PM | The top of a water slide in a thunderstorm | todo |
| L17 | Apr 18, 3:00 PM | The dam keeper: 6 nights of rain | todo |

## Week 18: Apr 19 to Apr 25

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 102 | Apr 20, 5:00 PM | Rope bridge camp in the rain forest | todo |
| 103 | Apr 23, 5:00 PM | A canoe among icebergs | todo |
| L18 | Apr 25, 3:00 PM | Jungle river without a map: 6 nights | todo |

## Week 19: Apr 26 to May 2

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 104 | Apr 27, 5:00 PM | Library with one light still moving | todo |
| 105 | Apr 30, 5:00 PM | A sandbar in a rising river | todo |
| L19 | May 2, 3:00 PM | An airport closed by snow: 4 nights | todo |

## Week 20: May 3 to May 9

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 106 | May 4, 5:00 PM | The zoo during a blackout | todo |
| 107 | May 7, 5:00 PM | Paraglider in a tree at dusk | todo |
| L20 | May 9, 3:00 PM | The oil platform after the last helicopter: 5 nights | todo |

## Week 21: May 10 to May 16

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 108 | May 11, 5:00 PM | A caboose that has come loose | todo |
| 109 | May 14, 5:00 PM | Lost in a sunflower field | todo |
| L21 | May 16, 3:00 PM | A canyon with one way out: 4 nights | todo |

## Week 22: May 17 to May 23

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 110 | May 18, 5:00 PM | A pontoon boat and a waterspout | todo |
| 111 | May 21, 5:00 PM | The escalator in the empty station | todo |
| L22 | May 23, 3:00 PM | The island ferry that stopped running: 6 nights | todo |

## Week 23: May 24 to May 30

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 112 | May 25, 5:00 PM | Treehouse in a windstorm | todo |
| 113 | May 28, 5:00 PM | A desert gas station with no phone | todo |
| L23 | May 30, 3:00 PM | Moon base, seven nights that last two weeks each (not again a night that will not end, and nobody far away on a radio: that was L8) | todo |

## Week 24: May 31 to Jun 6

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 114 | Jun 1, 5:00 PM | Glacier crevasse with a ledge | todo |
| 115 | Jun 4, 5:00 PM | The school gym as a storm shelter | todo |
| L24 | Jun 6, 3:00 PM | The lock keeper and the flood: 5 nights | todo |

## Week 25: Jun 7 to Jun 13

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 116 | Jun 8, 5:00 PM | A sailboat with no wind and no water | todo |
| 117 | Jun 11, 5:00 PM | Fog on a runway | todo |
| L25 | Jun 13, 3:00 PM | A hospital ship in fog: 5 nights | todo |

## Week 26: Jun 14 to Jun 20

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 118 | Jun 15, 5:00 PM | Old fort at high tide | todo |
| 119 | Jun 18, 5:00 PM | A swarm of mosquitoes and a torn net | todo |
| L26 | Jun 20, 3:00 PM | The mountain railway: 4 nights in a snowshed | todo |

## Week 27: Jun 21 to Jun 27

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 120 | Jun 22, 5:00 PM | The bell tower and the storm | todo |
| 121 | Jun 25, 5:00 PM | Motel with a flooded parking lot | todo |
| L27 | Jun 27, 3:00 PM | A town with no clocks: 7 nights (L8 already has a night counter that stands still) | todo |

## Week 28: Jun 28 to Jul 4

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 122 | Jun 29, 5:00 PM | Raft on a river that goes underground | todo |
| 123 | Jul 2, 5:00 PM | Fireflies over a bog you cannot cross | todo |
| L28 | Jul 4, 3:00 PM | The other hikers: one trail, 5 nights, told by five people | todo |
