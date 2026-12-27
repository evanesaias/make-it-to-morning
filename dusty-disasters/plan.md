# Dusty Disasters: plan, Dec 25, 2026 to Jun 25, 2027

Evan's order (Dec 24, 2026): 2 Shorts and 1 long video every week for 6 months (extended Dec 25, 2026), made in advance. Finished videos are scheduled right away (his decision of Dec 25, see below). YouTube only for now (no TikTok account is connected for this channel).

## How a building run works
1. Pull `main`. Take the next open job in this order: week 1 Shorts (both), week 1 long, week 2 Shorts, week 2 long, and so on. One run makes either the two Shorts of a week or one long video. Set the rows to `building <UTC time>` and push at once. If the push is refused, pull and pick again. A row that says `building` for more than 6 hours is free again.
2. The story in the table is a lead, NOT a checked fact. Check it first. If it turns out to be a legend, poorly sourced, or already told the same way by everybody, swap it and write the swap here.
3. Follow GUIDE.md in this folder. Read the whole log.md so that structure, opening, ending, sound and set pieces differ from the videos before it.
4. Finished files (under 95 MB) go to branch `outbox-dusty-w<week>` in this repo, then into vidIQ with `vidiq_video_upload` and the raw URL that uses the commit SHA.
5. Write `posts/<No.>.md` in this folder: title, description with sources, tags, vidIQ uploadId, raw URL, length. Set the status to `ready`, add a row to log.md, commit everything to main.
6. Schedule it (see "Evan's decisions" below).

## Evan's decisions of Dec 25, 2026 (newest first)
- Evan, Dec 25, 2026 (in the Crooked Getaway chat): January 17, 2027 is a hard deadline, because his Claude plan runs out then. After that no run can build, upload or set a time. So a video only counts as done when it is on YouTube with its time set (and on TikTok, where that applies), not when it is waiting somewhere. Quality rules stay as they are.
- "I want the 2 new accounts started today." The first video goes out on Dec 25, 2026, and every date below has moved up. Slots since vidIQ looked at them (Dec 25): Shorts Friday and Tuesday 7:00 PM Central (5:00 PM Pacific, the best hour of every day), the long video Saturday 7:00 PM Central (the best hour of the week).
- He asked for videos on both new channels and 6 months of them (these 78), and for new videos to be scheduled as soon as they are done, without showing him each week first. He said it in the chat of the Make It To Morning daily run. So: a finished and checked video is scheduled for its time below by the run that made it, the way "Posting" in the log.md at the top of the repo describes, with this channel's ID (UC1fM35OOke-4mv3Fx2-7sLg) and no other. Look at `vidiq_social_post_list` first: nothing goes out twice. Read the time back, then set the status to `scheduled`.
- Dec 25, 2026, 19:03 UTC: he said OK to changing all four scheduled tasks, so their instructions now say the same as this section. A run that was started before that with the older text (ask him first) follows this section too: finished videos are scheduled, nobody asks him.
- "Have vidiq optimize every channel" (Dec 25): new times, new order for the next weeks (stories with one odd object or animal first: the wired cat, the bomb in the garden, the whale, the clowns), new titles and tags. What vidIQ found is in GUIDE.md, "Titles and tags". Use it for every video.
- Nobody looks at a video between the run that makes it and the public, so the checks in GUIDE.md are the last ones. If something is not good enough, leave it `todo`.
- If the time of a video has passed or is less than an hour away, use the next free time and write it here. If YouTube refuses more uploads that day, do the earliest first and finish in the next run.
- If he asks for a change to the look or the voice, write it in GUIDE.md and use it in every later video.
- Checked Dec 26, 2026: DS01 is public and `vidiq_video_comments` answers (no comments yet), so the channel is not set as made for kids.

## Open uploads (first thing in every run)
Handed in on Dec 27, 2026, 08:08 UTC, as private, without a time. YouTube answered "rateLimitExceeded" five times until 08:28 UTC (only five uploads of this channel in the 24 hours before, so it is not the ten a day). vidIQ keeps trying by itself (status `submitted`). Do NOT publish them again while they say `submitted`. What is left:
1. `vidiq_social_post_status` with the postId (free). `completed`: `platformPostId` is the video ID. If it says `failed`: "Posting" in the log.md at the top of the repo tells how to hand it in again on the same post.
2. `vidiq_update_video` with private plus the time below as `publishAt`, and the tags from the post file in the same call. Check the answer.
3. Set the rows in the tables, the post files and log.md to scheduled, with the video ID, and delete the row here.

| Video | publishAt (UTC) | postId |
|---|---|---|
| DS07 | 2027-01-16T01:00:00Z | 809d8891-3e65-456b-bcfe-e4b332c3cb42 |
| DS08 | 2027-01-20T01:00:00Z | 1c61e97d-1050-4983-ac03-199007481378 |

## Week 1: Dec 25, 2026 to Dec 29, 2026

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS01 | Dec 25, 2026, 7:00 PM | Lake Peigneur, Louisiana, 1980: an oil rig drills into a salt mine and the lake drains like a bathtub | scheduled |
| DS02 | Dec 29, 2026, 7:00 PM | The Great Michigan Pizza Funeral, 1973: thousands of frozen pizzas get a burial | scheduled |
| DS53 | Dec 26, 2026, 6:00 PM | EXTRA (Evan, Dec 26): mad honey, a Greek army and then a Roman one, 400 and 65 B.C. | scheduled |
| DL01 | Dec 26, 2026, 7:00 PM | The Vasa, 1628: the pride of Sweden sails for about twenty minutes | scheduled |

## Week 2: Jan 1, 2027 to Jan 5, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS03 | Jan 1, 2027, 7:00 PM | Acoustic Kitty, 1960s: the CIA wires a cat | scheduled |
| DS04 | Jan 5, 2027, 7:00 PM | Mars Bluff, South Carolina, 1958: a bomber drops an unarmed atomic bomb on a family's garden | scheduled |
| DL02 | Jan 2, 2027, 7:00 PM | Skylab falls on Australia, 1979, and a town sends a littering fine | scheduled |

## Week 3: Jan 8, 2027 to Jan 12, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS05 | Jan 8, 2027, 7:00 PM | The exploding whale of Florence, Oregon, 1970 | scheduled |
| DS06 | Jan 12, 2027, 7:00 PM | The Toronto Circus Riot, 1855: clowns against firefighters | scheduled |
| DL03 | Jan 9, 2027, 7:00 PM | The Tacoma Narrows Bridge, 1940 | scheduled |

## Week 4: Jan 15, 2027 to Jan 19, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS07 | Jan 15, 2027, 7:00 PM | The Kentucky meat shower, 1876 | ready, YouTube waits in vidIQ (see "Open uploads") |
| DS08 | Jan 19, 2027, 7:00 PM | The bat bomb test that burned down its own base, 1943 | ready, YouTube waits in vidIQ (see "Open uploads") |
| DL04 | Jan 16, 2027, 7:00 PM | The Great Stink of London, 1858 | todo |

## Week 5: Jan 22, 2027 to Jan 26, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS09 | Jan 22, 2027, 7:00 PM | The Great Moon Hoax, 1835 | todo |
| DS10 | Jan 26, 2027, 7:00 PM | The Boise City bombing, Oklahoma, 1943: a US crew bombs the wrong town | todo |
| DL05 | Jan 23, 2027, 7:00 PM | The 1904 Olympic marathon | todo |

## Week 6: Jan 29, 2027 to Feb 2, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS11 | Jan 29, 2027, 7:00 PM | The balloon riot, Leicester, 1864 | todo |
| DS12 | Feb 2, 2027, 7:00 PM | The Madison butter fire, Wisconsin, 1991 | todo |
| DL06 | Jan 30, 2027, 7:00 PM | The Crash at Crush, Texas, 1896 | todo |

## Week 7: Feb 5, 2027 to Feb 9, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS13 | Feb 5, 2027, 7:00 PM | Dagen H, Sweden, 1967: a whole country changes sides of the road overnight | todo |
| DS14 | Feb 9, 2027, 7:00 PM | The Battle of Los Angeles, 1942: guns fire all night at nothing | todo |
| DL07 | Feb 6, 2027, 7:00 PM | The year without a summer, 1816 | todo |

## Week 8: Feb 12, 2027 to Feb 16, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS15 | Feb 12, 2027, 7:00 PM | The Boston molasses flood, 1919 (Evan's approved thumbnail SYRUP?! belongs to this one) | todo |
| DS16 | Feb 16, 2027, 7:00 PM | Big Ben cracks, twice, 1857 and 1859 | todo |
| DL08 | Feb 13, 2027, 7:00 PM | The Carrington Event, 1859: the telegraphs catch fire | todo |

## Week 9: Feb 19, 2027 to Feb 23, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS17 | Feb 19, 2027, 7:00 PM | The Great Sheep Panic, England, 1888 | todo |
| DS18 | Feb 23, 2027, 7:00 PM | The Panjandrum, 1944: a giant rocket wheel turns on its own audience | todo |
| DL09 | Feb 20, 2027, 7:00 PM | Krakatoa, 1883: the loudest sound | todo |

## Week 10: Feb 26, 2027 to Mar 2, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS19 | Feb 26, 2027, 7:00 PM | The Cuyahoga River catches fire, again, 1969 | todo |
| DS20 | Mar 2, 2027, 7:00 PM | Niagara Falls goes silent, March 1848 | todo |
| DL10 | Feb 27, 2027, 7:00 PM | The Halifax Explosion, 1917, told through the telegraph office (respectful, no gore) | todo |

## Week 11: Mar 5, 2027 to Mar 9, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS21 | Mar 5, 2027, 7:00 PM | Mars Climate Orbiter, 1999: lost over a unit of measurement | todo |
| DS22 | Mar 9, 2027, 7:00 PM | The Gavle Goat, Sweden: a straw goat that keeps burning down | todo |
| DL11 | Mar 6, 2027, 7:00 PM | The trial after the molasses flood: how engineers took a company apart | todo |

## Week 12: Mar 12, 2027 to Mar 16, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS23 | Mar 12, 2027, 7:00 PM | The Dublin whiskey fire, 1875 (people died from what they drank: tell it with respect) | todo |
| DS24 | Mar 16, 2027, 7:00 PM | The Mary Rose, 1545: why did it really tip over? | todo |
| DL12 | Mar 13, 2027, 7:00 PM | The Darien scheme, 1698: Scotland bets everything on a swamp | todo |

## Week 13: Mar 19, 2027 to Mar 23, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS25 | Mar 19, 2027, 7:00 PM | Project Habakkuk, 1943: a ship made of ice and sawdust | todo |
| DS26 | Mar 23, 2027, 7:00 PM | The cheese fire in a Norwegian tunnel, 2013 | todo |
| DL13 | Mar 20, 2027, 7:00 PM | The airship Italia, 1928: a crash on the ice and a faint radio | todo |


# Months 4 to 6 (Evan's order, Dec 25, 2026: enough videos for 6 months, ready before their dates)


## Week 14: Mar 26, 2027 to Mar 30, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS27 | Mar 26, 2027, 7:00 PM | The London Beer Flood, 1814 (people died: respectful) | todo |
| DS28 | Mar 30, 2027, 7:00 PM | The Straw Hat Riot, New York, 1922 | todo |
| DL14 | Mar 27, 2027, 7:00 PM | The Great Eastern: a ship too big to launch, 1857 | todo |

## Week 15: Apr 2, 2027 to Apr 6, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS29 | Apr 2, 2027, 7:00 PM | An elephant on the frozen Thames, 1814 (check what is legend) | todo |
| DS30 | Apr 6, 2027, 7:00 PM | The Loch Ness hippo-foot hoax, 1933 | todo |
| DL15 | Apr 3, 2027, 7:00 PM | The Tay Bridge, 1879 (respectful) | todo |

## Week 16: Apr 9, 2027 to Apr 13, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS31 | Apr 9, 2027, 7:00 PM | The BBC's spaghetti harvest, 1957 | todo |
| DS32 | Apr 13, 2027, 7:00 PM | The New York to Paris auto race, 1908 | todo |
| DL16 | Apr 10, 2027, 7:00 PM | Fordlandia: a car town in the jungle, 1928 | todo |

## Week 17: Apr 16, 2027 to Apr 20, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS33 | Apr 16, 2027, 7:00 PM | Stonehenge goes to auction, 1915 | todo |
| DS34 | Apr 20, 2027, 7:00 PM | The Washington Monument and the stolen stone, 1854 | todo |
| DL17 | Apr 17, 2027, 7:00 PM | The Eddystone lighthouses: four tries on one rock | todo |

## Week 18: Apr 23, 2027 to Apr 27, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS35 | Apr 23, 2027, 7:00 PM | The garbage barge nobody wanted, 1987 | todo |
| DS36 | Apr 27, 2027, 7:00 PM | The rubber ducks that crossed the oceans, 1992 | todo |
| DL18 | Apr 24, 2027, 7:00 PM | Black Sunday and the Dust Bowl, 1935 | todo |

## Week 19: Apr 30, 2027 to May 4, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS37 | Apr 30, 2027, 7:00 PM | The Centralia mine fire, 1962 | todo |
| DS38 | May 4, 2027, 7:00 PM | The bridge that wobbled: London, 2000 | todo |
| DL19 | May 1, 2027, 7:00 PM | The French try to dig Panama, 1881 | todo |

## Week 20: May 7, 2027 to May 11, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS39 | May 7, 2027, 7:00 PM | The skyscraper that melted a car, London, 2013 | todo |
| DS40 | May 11, 2027, 7:00 PM | The grasshopper plague in Kansas, 1874 | todo |
| DL20 | May 8, 2027, 7:00 PM | The accident that made the Salton Sea, 1905 | todo |

## Week 21: May 14, 2027 to May 18, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS41 | May 14, 2027, 7:00 PM | The eleven days that vanished, 1752 | todo |
| DS42 | May 18, 2027, 7:00 PM | The US Army buys camels, 1856 | todo |
| DL21 | May 15, 2027, 7:00 PM | The St. Francis Dam, 1928 (respectful) | todo |

## Week 22: May 21, 2027 to May 25, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS43 | May 21, 2027, 7:00 PM | The plan to farm hippos in Louisiana, 1910 | todo |
| DS44 | May 25, 2027, 7:00 PM | USS William D. Porter, the unluckiest destroyer, 1943 | todo |
| DL22 | May 22, 2027, 7:00 PM | The Spruce Goose, 1947 | todo |

## Week 23: May 28, 2027 to Jun 1, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS45 | May 28, 2027, 7:00 PM | The Pastry War, 1838 | todo |
| DS46 | Jun 1, 2027, 7:00 PM | The whisky ship: SS Politician, 1941 | todo |
| DL23 | May 29, 2027, 7:00 PM | Saving the Leaning Tower of Pisa | todo |

## Week 24: Jun 4, 2027 to Jun 8, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS47 | Jun 4, 2027, 7:00 PM | Mrs. O'Leary's cow did not do it, 1871 | todo |
| DS48 | Jun 8, 2027, 7:00 PM | The volcano prank of Sitka, Alaska, 1974 | todo |
| DL24 | Jun 5, 2027, 7:00 PM | Tulip mania: what really happened, 1637 | todo |

## Week 25: Jun 11, 2027 to Jun 15, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS49 | Jun 11, 2027, 7:00 PM | The day of two noons: American railroads change the clocks, 1883 | todo |
| DS50 | Jun 15, 2027, 7:00 PM | Cane toads arrive in Australia, 1935 | todo |
| DL25 | Jun 12, 2027, 7:00 PM | Tunguska, 1908 | todo |

## Week 26: Jun 18, 2027 to Jun 22, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| DS51 | Jun 18, 2027, 7:00 PM | The Sydney Harbour Bridge ribbon is cut by the wrong man, 1932 | todo |
| DS52 | Jun 22, 2027, 7:00 PM | The fishing fleet in the sand: the Aral Sea | todo |
| DL26 | Jun 19, 2027, 7:00 PM | The airship R101, 1930 (respectful) | todo |
