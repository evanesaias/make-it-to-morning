# Plan: Dec 25, 2026 to Jan 31, 2027

Evan's choice (Dec 24, 2026): 2 Shorts a day plus 1 long video every Sunday, built a week at a time. He approves a whole week at once, then it is scheduled. Every Short also goes on TikTok: everyone can watch, comments on, AI label on, music terms accepted. YouTube: public at its time, not made for kids, Entertainment, realistic-AI answer No.

## How a building run works
1. Pull `main`. Take the two lowest nights with status `todo` (or `building` for more than 3 hours). Set them to `building <UTC time>` and push at once. If the push is refused, pull and pick again: another run may be working.
2. NEW RULE from Evan, Dec 25, 2026: everything through July 4, 2027 (Night 123, L28) must be ready by January 17, 2027, so ALL weeks are open now. Build in order, lowest number first. The rest of this point no longer applies. (Old rule: Never build past the week that is open. A week opens on the Thursday eight days before it starts (week 1 and week 2: Dec 24; week 3: Dec 31; week 4: Jan 7; week 5: Jan 14; week 6: Jan 21). If nothing in an open week is left, stop.)
3. Settings are a plan, not a promise. From week 2 on, look at the results in log.md and swap a setting if something else is clearly holding viewers better. Write the swap here. If a setting has no good official source, swap it.
4. Follow GUIDE.md. Stories must not feel like one template: change the structure as well as the scenery (no A/B cards some nights, a different narrator problem, a choice where both are wrong, a story told backwards from sunrise). Read the last ten rows of log.md for twists already used.
5. Push the finished mp4 (under 95 MB) to branch `outbox-w<week>` as `night-004.mp4`, adding to the branch and keeping what is there. Import it into vidIQ with `vidiq_video_upload`.
6. Write `posts/night-004.md`: title (score 90 or more), description with sources, tags, vidIQ uploadId, raw URL with commit SHA, length. Set status `ready`. Add the row to log.md with status `Ready, not approved`.
7. Do not create public posts, do not schedule, do not message Evan about single videos.
8. When every video of a week has been public for two days, delete that week's outbox branch.

## Approval
From February on, up to four finished weeks go in one message, with one question for all of them (Evan wants everything ready early, Dec 25, 2026). January stays one week per message. If vidIQ or TikTok does not take a date that far ahead, schedule YouTube now, write the open TikTok posts in plan.md, and schedule them closer to the day: his yes covers them.

The run that finishes a week sends Evan all of its videos with titles and times and asks for one yes for the week (week 1 is handled in the chat where he planned this). After his yes: post exactly as "Posting" in log.md says. If YouTube or TikTok refuses more uploads that day, do the earliest videos first and finish the next day: his yes covers those exact videos. Anything changed after his yes needs a new yes.

## Sunday long videos (16:9, 8 to 10 minutes, noon Pacific, YouTube only)

| No. | Sunday | Story | Status |
|---|---|---|---|
| L1 | Dec 27 | Snowed in at a mountain cabin: 7 nights until the road opens | ready (posts/long-L1.md) |
| L2 | Jan 3 | Fire lookout tower: 5 nights alone above the trees | ready (posts/long-L2.md) |
| L3 | Jan 10 | Life raft: 6 nights on the open ocean | todo |
| L4 | Jan 17 | A city with no power: 7 winter nights | todo |
| L5 | Jan 24 | Lost in the desert: 4 nights to the highway | todo |
| L6 | Jan 31 | The light in the blizzard: the whole story behind Night 1 | todo |

Long videos are new stories, never Shorts glued together: several nights with rising trouble, chapters, shots of 4 to 8 seconds, a real ending. Under 95 MB.

## Christmas special, Night 4 (Evan's request, Dec 24)
Christmas in every shot: tree lights, stockings, snow on the roof, cookies and milk, sleigh bells in the score (own music, no known carols). Story idea: 3 AM, thumps on the roof, then the alarm goes off. The order: do NOT go check the chimney, get outside to fresh air and call for help from there (check every step with CPSC, CDC or USFA that day). At sunrise the crew finds what blocked the chimney, and that is the twist. Keep it playful and PG, and never say whether Santa is real. Title starts with Christmas danger; use #christmas as one of the title hashtags.

## Week 1: Dec 25 to Dec 31

Nights 4 and 5 are approved by Evan (Dec 24, in the chat of the run that built them) and SCHEDULED on YouTube and TikTok since Dec 24 08:21 UTC, times read back. Nobody may post them again, and they do not need another yes. The rest of week 1 is approved in the chat where he planned it. Before posting anything, check log.md and `vidiq_social_post_list`: nothing may go out twice.

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 4 | Dec 25, 5:00 AM | CHRISTMAS SPECIAL (Evan asked for this one): 3 AM on Christmas, thumps on the roof, then the carbon monoxide alarm | scheduled |
| 5 | Dec 25, 5:00 PM | A bear standing outside your tent | scheduled |
| 6 | Dec 26, 5:00 AM | Chairlift stopped overnight | scheduling 2026-12-25 19:00 UTC |
| 7 | Dec 26, 5:00 PM | You fall through lake ice | scheduling 2026-12-25 19:00 UTC |
| 8 | Dec 27, 5:00 AM | Wolves around the cabin | scheduling 2026-12-25 19:00 UTC |
| 9 | Dec 27, 5:00 PM | Knock at the door in a winter blackout | scheduling 2026-12-25 19:00 UTC |
| 10 | Dec 28, 5:00 AM | Boat capsized on a night sea | scheduling 2026-12-25 19:00 UTC |
| 11 | Dec 28, 5:00 PM | Lost on a desert hike with no water | scheduling 2026-12-25 19:00 UTC |
| 12 | Dec 29, 5:00 AM | A shark circling your kayak at dusk | scheduling 2026-12-25 19:00 UTC |
| 13 | Dec 29, 5:00 PM | Train dead in a tunnel | scheduling 2026-12-25 19:00 UTC |
| 14 | Dec 30, 5:00 AM | Moose blocking the trail | scheduling 2026-12-25 19:00 UTC |
| 15 | Dec 30, 5:00 PM | Flashlight dies deep in a cave | scheduling 2026-12-25 19:00 UTC |
| 16 | Dec 31, 5:00 AM | New Year's Eve firework that did not go off | scheduling 2026-12-25 19:00 UTC |
| 17 | Dec 31, 5:00 PM | Car stalled on the railroad tracks after midnight | scheduling 2026-12-25 19:00 UTC |

## Week 2: Jan 1 to Jan 7

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 18 | Jan 1, 5:00 AM | Avalanche buries the trail | scheduling 2026-12-25 19:00 UTC |
| 19 | Jan 1, 5:00 PM | House fire and the door handle is hot | scheduling 2026-12-25 19:00 UTC |
| 20 | Jan 2, 5:00 AM | Alligator by the canal | scheduling 2026-12-25 19:00 UTC |
| 21 | Jan 2, 5:00 PM | Flooded road at night | scheduling 2026-12-25 19:00 UTC |
| 22 | Jan 3, 5:00 AM | Gas smell in the basement | building 2026-12-25 17:21 UTC |
| 23 | Jan 3, 5:00 PM | Hotel fire on the ninth floor | building 2026-12-25 17:21 UTC |
| 24 | Jan 4, 5:00 AM | Rip current at sunset | todo |
| 25 | Jan 4, 5:00 PM | Tornado siren in the dark | todo |
| 26 | Jan 5, 5:00 AM | Power line down on your car | todo |
| 27 | Jan 5, 5:00 PM | Swallowed by a grain bin | todo |
| 28 | Jan 6, 5:00 AM | Canoe flips on a cold river | todo |
| 29 | Jan 6, 5:00 PM | Tide coming in over the mudflats | todo |
| 30 | Jan 7, 5:00 AM | Tent collapsing under snow | todo |
| 31 | Jan 7, 5:00 PM | Lightning on an open ridge | todo |

## Week 3: Jan 8 to Jan 14

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 32 | Jan 8, 5:00 AM | Tsunami siren at a beach motel | todo |
| 33 | Jan 8, 5:00 PM | Earthquake while you sleep | todo |
| 34 | Jan 9, 5:00 AM | Eye of the hurricane | todo |
| 35 | Jan 9, 5:00 PM | Snakebite far from the road | todo |
| 36 | Jan 10, 5:00 AM | Cut off by the tide in a sea cave | todo |
| 37 | Jan 10, 5:00 PM | Car sinking in a lake | todo |
| 38 | Jan 11, 5:00 AM | Bison in the campground | todo |
| 39 | Jan 11, 5:00 PM | Volcano ash falling at night | todo |
| 40 | Jan 12, 5:00 AM | Heat wave with the power out | todo |
| 41 | Jan 12, 5:00 PM | Whiteout on a summit | todo |
| 42 | Jan 13, 5:00 AM | Bee swarm on the trail | todo |
| 43 | Jan 13, 5:00 PM | Locked out on a roof in January | todo |
| 44 | Jan 14, 5:00 AM | Small boat in thick fog | todo |
| 45 | Jan 14, 5:00 PM | Flash flood in a slot canyon | todo |

## Week 4: Jan 15 to Jan 21

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 46 | Jan 15, 5:00 AM | Wildfire crossing the only road out | todo |
| 47 | Jan 15, 5:00 PM | Mudslide after the rain stops | todo |
| 48 | Jan 16, 5:00 AM | Life raft, first night | todo |
| 49 | Jan 16, 5:00 PM | Frostbite on the walk home | todo |
| 50 | Jan 17, 5:00 AM | Black ice on a bridge | todo |
| 51 | Jan 17, 5:00 PM | A bat in your bedroom | todo |
| 52 | Jan 18, 5:00 AM | Your friend stops shivering | todo |
| 53 | Jan 18, 5:00 PM | Upside down in a tree well | todo |
| 54 | Jan 19, 5:00 AM | Night swim among jellyfish | todo |
| 55 | Jan 19, 5:00 PM | Trapped in a parking garage | todo |
| 56 | Jan 20, 5:00 AM | Plane evacuation slide in the dark | todo |
| 57 | Jan 20, 5:00 PM | Dust storm on the highway | todo |
| 58 | Jan 21, 5:00 AM | Lost in a corn maze after closing | todo |
| 59 | Jan 21, 5:00 PM | Fallen tree blocks the way out in an ice storm | todo |

## Week 5: Jan 22 to Jan 28

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 60 | Jan 22, 5:00 AM | Headache and stumbling at high altitude | todo |
| 61 | Jan 22, 5:00 PM | Locked in a walk-in freezer | todo |
| 62 | Jan 23, 5:00 AM | Ferris wheel stuck at the top | todo |
| 63 | Jan 23, 5:00 PM | Shut in a shopping mall overnight | todo |
| 64 | Jan 24, 5:00 AM | Lighthouse in a storm | todo |
| 65 | Jan 24, 5:00 PM | Wild hogs around the truck | todo |
| 66 | Jan 25, 5:00 AM | Crocodile river crossing | todo |
| 67 | Jan 25, 5:00 PM | Left behind by the dive boat | todo |
| 68 | Jan 26, 5:00 AM | Old mine shaft in a ghost town | todo |
| 69 | Jan 26, 5:00 PM | Shelter-in-place alert on every phone | todo |
| 70 | Jan 27, 5:00 AM | Off the boardwalk at the hot springs | todo |
| 71 | Jan 27, 5:00 PM | Snowmobile dead miles from camp | todo |
| 72 | Jan 28, 5:00 AM | Hot air balloon down in the trees | todo |
| 73 | Jan 28, 5:00 PM | Stuck in a storm drain when it rains | todo |

## Week 6: Jan 29 to Jan 31

| Night | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 74 | Jan 29, 5:00 AM | Sinkhole opens in the street | todo |
| 75 | Jan 29, 5:00 PM | Airboat dead in the swamp | todo |
| 76 | Jan 30, 5:00 AM | Cable car swinging in the wind | todo |
| 77 | Jan 30, 5:00 PM | Swinging bridge with broken planks | todo |
| 78 | Jan 31, 5:00 AM | A week-long blackout, first night | todo |
| 79 | Jan 31, 5:00 PM | Back to the blizzard: who was carrying the light (sequel to Night 1) | todo |


# February and March (Evan's order, Dec 24, 2026: 3 months in advance)

From Feb 1 the pace is 2 Shorts and 1 long video a week. All weeks are open (Evan, Dec 25, 2026), in order, after everything through Night 79 and L6 is ready. Before building one, look at the results in log.md and swap settings that work badly. Same rules, same weekly approval, TikTok for the Shorts as before. The settings are ideas: check that a good official source exists, or swap.


## Week 7: Feb 1 to Feb 7

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 80 | Feb 2, 5:00 PM | Attic of a flooded house | todo |
| 81 | Feb 5, 5:00 PM | Elevator at the bottom of a flooding shaft | todo |
| L7 | Feb 7, noon | Fishing boat with a dead engine: 5 nights adrift | todo |

## Week 8: Feb 8 to Feb 14

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 82 | Feb 9, 5:00 PM | Bridge that sways too much | todo |
| 83 | Feb 12, 5:00 PM | Locked in a museum after closing | todo |
| L8 | Feb 14, noon | Alone at a polar research hut: 6 nights | todo |

## Week 9: Feb 15 to Feb 21

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 84 | Feb 16, 5:00 PM | Snowplow driver, alone on the pass | todo |
| 85 | Feb 19, 5:00 PM | Rowboat with one oar on a foggy lake | todo |
| L9 | Feb 21, noon | A flooded valley: 4 nights on the roofs | todo |

## Week 10: Feb 22 to Feb 28

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 86 | Feb 23, 5:00 PM | Farmhouse, dust devils and a missing barn roof | todo |
| 87 | Feb 26, 5:00 PM | Subway car stopped under the river | todo |
| L10 | Feb 28, noon | The night train that never arrives | todo |

## Week 11: Mar 1 to Mar 7

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 88 | Mar 2, 5:00 PM | A hiking hut with one bunk too many | todo |
| 89 | Mar 5, 5:00 PM | Greenhouse in a hailstorm | todo |
| L11 | Mar 7, noon | Lost in a cave system: 5 nights by sound | todo |

## Week 12: Mar 8 to Mar 14

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 90 | Mar 9, 5:00 PM | Night bus at the last stop | todo |
| 91 | Mar 12, 5:00 PM | Ice storm at a radio tower | todo |
| L12 | Mar 14, noon | Desert island with a lighthouse: 7 nights | todo |

## Week 13: Mar 15 to Mar 21

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 92 | Mar 16, 5:00 PM | A quarry at dusk with the pumps off | todo |
| 93 | Mar 19, 5:00 PM | Houseboat that has come untied | todo |
| L13 | Mar 21, noon | A closed ski resort in a storm: 5 nights | todo |

## Week 14: Mar 22 to Mar 28

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 94 | Mar 23, 5:00 PM | A theater when the lights go out | todo |
| 95 | Mar 26, 5:00 PM | Wind turbine, stuck at the top | todo |
| L14 | Mar 28, noon | The bridge is out: 4 nights in a border town | todo |

## Week 15: Mar 29 to Apr 4

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 96 | Mar 30, 5:00 PM | A ferry in heavy swell | todo |
| 97 | Apr 2, 5:00 PM | The last night shift at a mountain observatory | todo |
| L15 | Apr 4, noon | The very last night: why he has a moon for a head | todo |


# April to July (Evan's order, Dec 25, 2026: enough videos for 6 months)

Same pace and rules as February and March.


## Week 16: Apr 5 to Apr 11

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 98 | Apr 6, 5:00 PM | A drive-in movie after the last car leaves | todo |
| 99 | Apr 9, 5:00 PM | Beach cave with a high-water line above your head | todo |
| L16 | Apr 11, noon | A circus train stopped in the prairie: 4 nights | todo |

## Week 17: Apr 12 to Apr 18

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 100 | Apr 13, 5:00 PM | A cattle stampede in the dark | todo |
| 101 | Apr 16, 5:00 PM | The top of a water slide in a thunderstorm | todo |
| L17 | Apr 18, noon | The dam keeper: 6 nights of rain | todo |

## Week 18: Apr 19 to Apr 25

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 102 | Apr 20, 5:00 PM | Rope bridge camp in the rain forest | todo |
| 103 | Apr 23, 5:00 PM | A canoe among icebergs | todo |
| L18 | Apr 25, noon | Jungle river without a map: 6 nights | todo |

## Week 19: Apr 26 to May 2

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 104 | Apr 27, 5:00 PM | Library with one light still moving | todo |
| 105 | Apr 30, 5:00 PM | A sandbar in a rising river | todo |
| L19 | May 2, noon | An airport closed by snow: 4 nights | todo |

## Week 20: May 3 to May 9

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 106 | May 4, 5:00 PM | The zoo during a blackout | todo |
| 107 | May 7, 5:00 PM | Paraglider in a tree at dusk | todo |
| L20 | May 9, noon | The oil platform after the last helicopter: 5 nights | todo |

## Week 21: May 10 to May 16

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 108 | May 11, 5:00 PM | A caboose that has come loose | todo |
| 109 | May 14, 5:00 PM | Lost in a sunflower field | todo |
| L21 | May 16, noon | A canyon with one way out: 4 nights | todo |

## Week 22: May 17 to May 23

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 110 | May 18, 5:00 PM | A pontoon boat and a waterspout | todo |
| 111 | May 21, 5:00 PM | The escalator in the empty station | todo |
| L22 | May 23, noon | The island ferry that stopped running: 6 nights | todo |

## Week 23: May 24 to May 30

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 112 | May 25, 5:00 PM | Treehouse in a windstorm | todo |
| 113 | May 28, 5:00 PM | A desert gas station with no phone | todo |
| L23 | May 30, noon | Moon base, seven nights that last two weeks each | todo |

## Week 24: May 31 to Jun 6

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 114 | Jun 1, 5:00 PM | Glacier crevasse with a ledge | todo |
| 115 | Jun 4, 5:00 PM | The school gym as a storm shelter | todo |
| L24 | Jun 6, noon | The lock keeper and the flood: 5 nights | todo |

## Week 25: Jun 7 to Jun 13

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 116 | Jun 8, 5:00 PM | A sailboat with no wind and no water | todo |
| 117 | Jun 11, 5:00 PM | Fog on a runway | todo |
| L25 | Jun 13, noon | A hospital ship in fog: 5 nights | todo |

## Week 26: Jun 14 to Jun 20

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 118 | Jun 15, 5:00 PM | Old fort at high tide | todo |
| 119 | Jun 18, 5:00 PM | A swarm of mosquitoes and a torn net | todo |
| L26 | Jun 20, noon | The mountain railway: 4 nights in a snowshed | todo |

## Week 27: Jun 21 to Jun 27

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 120 | Jun 22, 5:00 PM | The bell tower and the storm | todo |
| 121 | Jun 25, 5:00 PM | Motel with a flooded parking lot | todo |
| L27 | Jun 27, noon | A town with no clocks: 7 nights | todo |

## Week 28: Jun 28 to Jul 4

| No. | Goes out (Pacific) | Setting | Status |
|---|---|---|---|
| 122 | Jun 29, 5:00 PM | Raft on a river that goes underground | todo |
| 123 | Jul 2, 5:00 PM | Fireflies over a bog you cannot cross | todo |
| L28 | Jul 4, noon | The other hikers: one trail, 5 nights, told by five people | todo |
