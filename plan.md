# Plan: Dec 25, 2026 to Jan 31, 2027

Evan's choice (Dec 24, 2026): 2 Shorts a day plus 1 long video every Sunday, made in advance. (Since Dec 25 he does not approve each week any more, see the next section.) Every Short also goes on TikTok: everyone can watch, comments on, AI label on, music terms accepted. YouTube: public at its time, not made for kids, Entertainment, realistic-AI answer No.

## Evan's decisions of Dec 25, 2026 (they replace the older rules about approval in this file)
- Evan, Dec 25, 2026 (in the Crooked Getaway chat): January 17, 2027 is a hard deadline, because his Claude plan runs out then. After that no run can build, upload or set a time. So a video only counts as done when it is on YouTube with its time set (and on TikTok, where that applies), not when it is waiting somewhere. Quality rules stay as they are.
- "When you get the videos done just start scheduling them on all accounts", and yes to: schedule weeks 1 and 2 now, and from now on schedule every new video as soon as it is done, without showing him each week first. (Said in the chat of the daily Shorts run.)
- So the run that finishes a video also schedules it: YouTube at its time in this file, and every Short on TikTok at the same time, the way "Posting" in log.md describes, with his settings below. Long videos: YouTube only. Look at `vidiq_social_post_list` first: nothing goes out twice. Read the times back, then set the status to `scheduled`.
- `ready` means finished but not scheduled. The daily Shorts run looks for such videos first (also long ones that another run has built) and schedules them before it builds anything new.
- Nobody looks at a video between the run that makes it and the public, so the checks in GUIDE.md are the last ones. If it is not good enough, it stays `todo`.
- Dec 25, 2026, 19:03 UTC: he said OK to changing all four scheduled tasks, so their instructions now say the same as this section. A run that was started before that with the older text (ask him first) follows this section too: finished videos are scheduled, nobody asks him.
- Dusty Disasters and Crooked Getaway started on Dec 25, 2026 with the same rule. Their plans are in their folders.

## Times and money (vidIQ, Dec 25, 2026, Evan: "Have vidiq optimize every channel")
- YouTube Shorts go out at 12:00 AM and 5:00 PM Pacific, long videos on Sunday at 3:00 PM Pacific. vidIQ's data on English channels: 5:00 PM is the best hour of every day, 5:00 AM is a weak one, and our own two 5:00 AM Shorts did far worse than the two afternoon ones. 12:00 AM means the first minute of that date (08:00 UTC, 07:00 UTC from March 14).
- TikTok stays at 5:00 AM and 5:00 PM Pacific: there the 5:00 AM Short did as well as the evening one. (The task text says "TikTok at the same time"; this line is newer.)
- Around Jan 2 compare the midnight Shorts (6, 8, 10, 12) with the 5:00 AM ones (2, 4) and write the answer here. If midnight is not better, try 8:00 PM.
- YouTube's bar for ad money goes up on February 1, 2027 for channels that are not in yet: 1,000 subscribers plus 8,000 watch hours in 365 days or 20 million Shorts views in 90 days (until then 4,000 hours or 10 million). The smaller step stays: 500 subscribers plus 3,000 hours or 3 million Shorts views, for memberships and Super Thanks. Source: https://support.google.com/youtube/answer/12843009 . Views in the Shorts feed do not count as watch hours, so the hours have to come from the long videos: give them the best stories and titles.
- Subscribers are the slow part (19 from about 20,000 views). Give people a reason to come back for the next night, without breaking the loop.

## Open uploads (first thing in every run after Dec 26, 2026, 18:45 UTC, 10:45 AM Pacific)
YouTube takes 10 uploads a day from a channel that is not verified by phone, and on Dec 25 that was reached after Night 15. The videos below (ten since Dec 25, Nights 24 and 25 since Dec 26, 02:41 UTC) are waiting at vidIQ (status `submitted`, `waitingUntil` 2026-12-26 18:44 UTC). They go up by themselves then, as private, and nobody can see them until they get a time. So do NOT publish them again. TikTok is done for all of them. What is left:
1. `vidiq_social_post_list` (free): is the YouTube one `completed`? Then `platformPostId` is the video ID.
2. `vidiq_update_video` with private plus the time below as `publishAt` (5 credits each). Send the tags from the post file in the same call, and for L1 and L2 also the description (`python3 studio/post_texts.py long-L1` writes it to a file): both were improved after the upload was handed in. The earliest first: L1 is due on Sunday, Dec 27.
3. One `vidiq_user_videos` at the end: are all times and tags there? (Tags missing: `python3 studio/post_texts.py night-016` prints them; send them with the time.) Then set the status in the tables to `scheduled` and delete the row here.
4. If one still waits, leave it. If one says `failed` with `limitReached`: send that destination again with all its settings and `allowDeferral` true (see "Posting" in log.md). Never a new draft.

| Video | YouTube time (UTC) | postId | publicationId (YouTube) |
|---|---|---|---|
| Extra 1 (The Ice Hut) | **2026-12-27T01:00:00Z, tonight** | 43ce7e62-3cd0-4749-8cfd-d3d55d29e9c0 | 4a9203d8-747c-457c-a68d-07cc7aec95d6 |
| L1 | 2026-12-27T23:00:00Z | d3f128dc-1dbd-419e-8118-740048fe51a9 | ecd4f7b3-aa8c-47c3-8f93-55be41738908 |
| Night 16 | 2026-12-31T08:00:00Z | 149c86b4-e47b-43ef-a00f-ac8c5acb817f | aac56e38-c7ce-4f96-b20c-c07db0aabd2a |
| Night 17 | 2027-01-01T01:00:00Z | e84c01ff-f9ff-4a97-97b8-d1f993ae7201 | 90f7d0e5-e224-43d7-80c0-261bdd742061 |
| Night 18 | 2027-01-01T08:00:00Z | e96df70d-e0c9-47c9-9567-f32de355edd1 | e0009f6b-c20a-4209-b0fd-44aeafcdb2ba |
| Night 19 | 2027-01-02T01:00:00Z | a1e5631f-c126-42e4-97e3-cc79c62d67f7 | df958ce5-ea9b-44db-a9bd-4c77bce519f9 |
| Night 20 | 2027-01-02T08:00:00Z | 7dd86b08-5adb-4710-8ea7-90e9627707e2 | 1d522b4f-2e9e-48c2-b7bf-e96d787d1764 |
| Night 21 | 2027-01-03T01:00:00Z | 9db4aa6f-6afa-4d7c-8878-9d1106b9e6e6 | 3bf290b1-7d0d-423e-afaf-814821ec2f7c |
| Night 22 | 2027-01-03T08:00:00Z | 3010f363-4c03-41d8-8f50-1d1f3264536e | c5679384-a7af-4874-9ff6-121d279656ca |
| L2 | 2027-01-03T23:00:00Z | 0bb3cdcd-79f4-4129-af9d-757763e02fe7 | 59dbd408-34d1-457c-ab9b-ec35b3f43b72 |
| Night 23 | 2027-01-04T01:00:00Z | bf3095a8-da9c-47c8-a040-a2ec86bbf53c | a6ef31f0-e821-403e-8b80-8be39079da77 **draft** since Dec 26, 07:48 UTC |
| Night 24 | 2027-01-04T08:00:00Z | bb64de60-90bb-4141-bf9a-622f3ab67812 | 522575e9-4d0f-4bd4-93cc-1f50ffee03b0 **draft** since Dec 26, 07:48 UTC |
| Night 25 | 2027-01-05T01:00:00Z | d698c74a-e12b-462a-af68-f02da1c29a45 | c6ad74e5-74ad-433b-9bd9-d902d51b3172 **draft** since Dec 26, 07:48 UTC |
| Night 26 | 2027-01-05T08:00:00Z | b13afddf-373d-48d6-9c77-61a58aed1875 | be81937e-bc59-4da9-b3bf-07c1d6a3d6e0 **draft**: not published yet (Dec 26, 10:20 UTC) |
| Night 27 | 2027-01-06T01:00:00Z | 14f3994f-d127-4d52-8f48-007715a43ef2 | 05680cdd-6eb3-4799-aed9-0a4fb1dde3dd **draft**: not published yet (Dec 26, 10:41 UTC) |
| Night 28 | 2027-01-06T08:00:00Z | 96b2945d-b973-40cc-ad0b-b2bf633fc54a | 6b74db2c-5da3-452c-9b87-a2c269958e1f **draft**: not published yet (Dec 26, 18:18 UTC) |
| L3 | 2027-01-10T23:00:00Z | 9c779473-c502-44b8-adad-d27ca71326cb | 2c7b2c58-fd5a-4f53-bb34-7e2980a908f9 **draft**: nobody has published it yet |
| L4 | 2027-01-17T23:00:00Z | cea4a2d8-8345-465b-904d-8d0bdfeae1f7 | 94944b6f-cbaa-4147-9f60-f8dae05d3f37 **draft**: nobody has published it yet |

**Changed on Dec 26, 07:48 UTC, because Evan asked for a new Short on every channel to go out next ("I want them to be posted next on the channels").** Extra 1 (posts/extra-1.md) takes tonight's 7:00 PM Central slot. To make room for it and for L1, Nights 23, 24 and 25 were taken out of the line and are drafts now, so exactly ten are waiting. Publish those three (YouTube part only) once L1 AND Extra 1 are up. Night 7 (https://youtu.be/00i5DMpaXhY) moves to Feb 1, 2027, 5:00 PM Pacific (Feb 2, 01:00 UTC): on TikTok that is done; on YouTube it still has the old time on purpose, until Extra 1 is up. The chat that built Extra 1 looks at 18:52 UTC, sets the time of Extra 1 and then moves Night 7. If a run sees after 20:00 UTC that this has not happened, it does both, Extra 1 first. If Extra 1 is not on YouTube by 00:30 UTC, Night 7 stays tonight and Extra 1 takes Feb 2, 01:00 UTC on YouTube.

**L1 goes first (rule since Dec 26, 02:45 UTC).** Twelve are waiting now, and YouTube takes ten a day: all of them are tried again on Dec 26 at 18:44 UTC, and whatever is refused then waits another day. Nobody knows for sure in which order vidIQ sends them, and L1 is due on Sunday, Dec 27, 23:00 UTC. So until L1 is on YouTube, put nothing more into that line:
- A Short finished before that: make the draft with both destinations as usual, but publish only its TikTok part (`vidiq_social_post_publish` with `publicationIds`). A long video: only make the draft. Add a row here with "draft" behind the publicationId. The next run after L1 is up publishes the YouTube part (read the draft again first for its new revision) and sets the time once it has a video ID.
- The Shorts run that starts on Dec 26 at 9:17 AM Pacific is still working at 10:45 AM: look at this list again at the end of it. If L1 was refused that day, it is tried again on Sunday, Dec 27, about 18:45 UTC (10:45 AM Pacific), so a run has to set its time between then and 3:00 PM Pacific. Too late for that: next free time, and note it in the table.
- After that ten a day are enough for everything (about 135 uploads until January 17), as long as each run looks here first.

## How a building run works
1. Pull `main`. Take the two lowest nights with status `todo` (or `building` for more than 3 hours). Set them to `building <UTC time>` and push at once. If the push is refused, pull and pick again: another run may be working.
2. NEW RULE from Evan, Dec 25, 2026: everything through July 4, 2027 (Night 123, L28) must be ready by January 17, 2027, so ALL weeks are open now. Build in order, lowest number first. The rest of this point no longer applies. (Old rule: Never build past the week that is open. A week opens on the Thursday eight days before it starts (week 1 and week 2: Dec 24; week 3: Dec 31; week 4: Jan 7; week 5: Jan 14; week 6: Jan 21). If nothing in an open week is left, stop.)
3. Settings are a plan, not a promise. From week 2 on, look at the results in log.md and swap a setting if something else is clearly holding viewers better. Write the swap here. If a setting has no good official source, swap it.
4. Follow GUIDE.md. From Night 26 and L4 on, "Evan's variety rules" there decide the kind of title and the shape of the story by the night number, and story.md holds the running story (Evan, Dec 26, 2026). Stories must not feel like one template: change the structure as well as the scenery (no A/B cards some nights, a different narrator problem, a choice where both are wrong, a story told backwards from sunrise). Read the last ten rows of log.md for twists already used.
5. Push the finished mp4 (under 95 MB) to branch `outbox-w<week>` as `night-004.mp4`, adding to the branch and keeping what is there. Import it into vidIQ with `vidiq_video_upload`.
6. Write `posts/night-004.md`: title (score 90 or more), description with sources, tags, vidIQ uploadId, raw URL with commit SHA, length. Set status `ready`. Add the row to log.md.
7. Schedule it (Evan's decisions of Dec 25, above), set the status in the table, in the post file and in log.md. Do not message him about single videos.
8. When every video of a week has been public for two days, delete that week's outbox branch.

## Sunday long videos (16:9, 8 to 10 minutes, 3:00 PM Pacific, YouTube only)

| No. | Sunday | Story | Status |
|---|---|---|---|
| L1 | Dec 27 | Snowed in at a mountain cabin: 7 nights until the road opens | YouTube waits in vidIQ, first in line (see "Open uploads") |
| L2 | Jan 3 | Fire lookout tower: 5 nights alone above the trees | YouTube waits in vidIQ (see "Open uploads") |
| L3 | Jan 10 | Life raft: 6 nights on the open ocean, and every night the same ship comes back ("The Same Ship") | finished; its YouTube upload is a draft at vidIQ and waits until L1 is up (see "Open uploads") |
| L4 | Jan 17 | Zombie week: 5 nights with the government's own zombie rules, which the CDC really wrote in 2011 ("The Slowest Parade") | finished; its YouTube upload is a draft at vidIQ and waits until L1 is up (see "Open uploads") |
| L5 | Jan 24 | Lost in the desert: 4 nights to the highway | todo |
| L6 | Jan 31 | The light in the blizzard: the whole story behind Night 1 | todo |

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
| 7 | Feb 1, 5:00 PM (was Dec 26) | You fall through lake ice | TikTok moved; YouTube moves once Extra 1 is up (see "Open uploads") |
| Extra 1 | Dec 26, 5:00 PM | Ice fishing hut, a shadow on the canvas (Evan's request, Dec 26) | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 8 | Dec 27, 12:00 AM (TikTok 5:00 AM) | Wolves around the cabin | scheduled |
| 9 | Dec 27, 5:00 PM | Knock at the door in a winter blackout | scheduled |
| 10 | Dec 28, 12:00 AM (TikTok 5:00 AM) | Boat capsized on a night sea | scheduled |
| 11 | Dec 28, 5:00 PM | Lost on a desert hike with no water | scheduled |
| 12 | Dec 29, 12:00 AM (TikTok 5:00 AM) | A shark circling your kayak at dusk | scheduled |
| 13 | Dec 29, 5:00 PM | Train dead in a tunnel | scheduled |
| 14 | Dec 30, 12:00 AM (TikTok 5:00 AM) | Moose blocking the trail | scheduled |
| 15 | Dec 30, 5:00 PM | Flashlight dies deep in a cave | scheduled |
| 16 | Dec 31, 12:00 AM (TikTok 5:00 AM) | New Year's Eve firework that did not go off | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 17 | Dec 31, 5:00 PM | Car stalled on the railroad tracks after midnight | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |

## Week 2: Jan 1 to Jan 7

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 18 | Jan 1, 12:00 AM (TikTok 5:00 AM) | Avalanche buries the trail | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 19 | Jan 1, 5:00 PM | House fire and the door handle is hot | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 20 | Jan 2, 12:00 AM (TikTok 5:00 AM) | Alligator by the canal | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 21 | Jan 2, 5:00 PM | Flooded road at night | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 22 | Jan 3, 12:00 AM (TikTok 5:00 AM) | Gas smell in the basement | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 23 | Jan 3, 5:00 PM | Hotel fire on the ninth floor | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 24 | Jan 4, 12:00 AM (TikTok 5:00 AM) | Rip current at sunset | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 25 | Jan 4, 5:00 PM | Tornado siren in the dark | TikTok scheduled, YouTube waits in vidIQ (see "Open uploads") |
| 26 | Jan 5, 12:00 AM (TikTok 5:00 AM) | Power line down on your car (true story: 34 cars in Maryland) | TikTok scheduled, YouTube is a draft at vidIQ (see "Open uploads") |
| 27 | Jan 5, 5:00 PM | Swallowed by a grain bin (Carl) | TikTok scheduled, YouTube is a draft at vidIQ (see "Open uploads") |
| 28 | Jan 6, 12:00 AM (TikTok 5:00 AM) | Canoe flips on a cold river (the beaver) | TikTok scheduled, YouTube is a draft at vidIQ (see "Open uploads") |
| 29 | Jan 6, 5:00 PM | Tide coming in over the mudflats | building 2026-12-26 17:21 UTC |
| 30 | Jan 7, 12:00 AM (TikTok 5:00 AM) | Tent collapsing under snow | todo |
| 31 | Jan 7, 5:00 PM | Lightning on an open ridge | todo |

## Week 3: Jan 8 to Jan 14

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 32 | Jan 8, 12:00 AM (TikTok 5:00 AM) | Tsunami siren at a beach motel | todo |
| 33 | Jan 8, 5:00 PM | Earthquake while you sleep | todo |
| 34 | Jan 9, 12:00 AM (TikTok 5:00 AM) | Eye of the hurricane | todo |
| 35 | Jan 9, 5:00 PM | Snakebite far from the road | todo |
| 36 | Jan 10, 12:00 AM (TikTok 5:00 AM) | Cut off by the tide in a sea cave | todo |
| 37 | Jan 10, 5:00 PM | Car sinking in a lake | todo |
| 38 | Jan 11, 12:00 AM (TikTok 5:00 AM) | Bison in the campground | todo |
| 39 | Jan 11, 5:00 PM | Volcano ash falling at night | todo |
| 40 | Jan 12, 12:00 AM (TikTok 5:00 AM) | Heat wave with the power out | todo |
| 41 | Jan 12, 5:00 PM | Whiteout on a summit | todo |
| 42 | Jan 13, 12:00 AM (TikTok 5:00 AM) | Bee swarm on the trail | todo |
| 43 | Jan 13, 5:00 PM | Locked out on a roof in January | todo |
| 44 | Jan 14, 12:00 AM (TikTok 5:00 AM) | Small boat in thick fog | todo |
| 45 | Jan 14, 5:00 PM | Flash flood in a slot canyon | todo |

## Week 4: Jan 15 to Jan 21

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 46 | Jan 15, 12:00 AM (TikTok 5:00 AM) | Wildfire crossing the only road out | todo |
| 47 | Jan 15, 5:00 PM | Mudslide after the rain stops | todo |
| 48 | Jan 16, 12:00 AM (TikTok 5:00 AM) | Life raft, first night | todo |
| 49 | Jan 16, 5:00 PM | Frostbite on the walk home | todo |
| 50 | Jan 17, 12:00 AM (TikTok 5:00 AM) | Black ice on a bridge | todo |
| 51 | Jan 17, 5:00 PM | A bat in your bedroom | todo |
| 52 | Jan 18, 12:00 AM (TikTok 5:00 AM) | Your friend stops shivering | todo |
| 53 | Jan 18, 5:00 PM | Upside down in a tree well | todo |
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
| L7 | Feb 7, 3:00 PM | Fishing boat with a dead engine: 5 nights adrift | todo |

## Week 8: Feb 8 to Feb 14

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 82 | Feb 9, 5:00 PM | Bridge that sways too much | todo |
| 83 | Feb 12, 5:00 PM | Locked in a museum after closing | todo |
| L8 | Feb 14, 3:00 PM | Alone at a polar research hut: 6 nights | todo |

## Week 9: Feb 15 to Feb 21

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 84 | Feb 16, 5:00 PM | Snowplow driver, alone on the pass | todo |
| 85 | Feb 19, 5:00 PM | Rowboat with one oar on a foggy lake | todo |
| L9 | Feb 21, 3:00 PM | A flooded valley: 4 nights on the roofs | todo |

## Week 10: Feb 22 to Feb 28

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 86 | Feb 23, 5:00 PM | Farmhouse, dust devils and a missing barn roof | todo |
| 87 | Feb 26, 5:00 PM | Subway car stopped under the river | todo |
| L10 | Feb 28, 3:00 PM | The night train that never arrives | todo |

## Week 11: Mar 1 to Mar 7

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 88 | Mar 2, 5:00 PM | A hiking hut with one bunk too many | todo |
| 89 | Mar 5, 5:00 PM | Greenhouse in a hailstorm | todo |
| L11 | Mar 7, 3:00 PM | Lost in a cave system: 5 nights by sound | todo |

## Week 12: Mar 8 to Mar 14

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 90 | Mar 9, 5:00 PM | Night bus at the last stop | todo |
| 91 | Mar 12, 5:00 PM | Ice storm at a radio tower | todo |
| L12 | Mar 14, 3:00 PM | Desert island with a lighthouse: 7 nights | todo |

## Week 13: Mar 15 to Mar 21

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 92 | Mar 16, 5:00 PM | A quarry at dusk with the pumps off | todo |
| 93 | Mar 19, 5:00 PM | Houseboat that has come untied | todo |
| L13 | Mar 21, 3:00 PM | A closed ski resort in a storm: 5 nights | todo |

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
| 99 | Apr 9, 5:00 PM | Beach cave with a high-water line above your head | todo |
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
| L23 | May 30, 3:00 PM | Moon base, seven nights that last two weeks each | todo |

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
| L27 | Jun 27, 3:00 PM | A town with no clocks: 7 nights | todo |

## Week 28: Jun 28 to Jul 4

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 122 | Jun 29, 5:00 PM | Raft on a river that goes underground | todo |
| 123 | Jul 2, 5:00 PM | Fireflies over a bog you cannot cross | todo |
| L28 | Jul 4, 3:00 PM | The other hikers: one trail, 5 nights, told by five people | todo |
