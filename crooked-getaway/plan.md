# Crooked Getaway: plan, Dec 25, 2026 to Jun 25, 2027

**PAUSED on Dec 27, 2026, 3:22 AM Central. Evan: "These funny videos is what we need to do more instead of the crime channel we need to rebrand."** The channel becomes a comedy channel in low-poly 3D: one small problem, and every fix makes it worse. No new crime videos. The scheduled task is turned off. The crime videos that are already scheduled stay until he decides about them. The new kit: studio/g3d.py (3D), studio/gg_cast.py (cast and props), studio/gg01.py with script and audio (the sample, "The Sign"), studio/fin3d.sh. He wants cussing: spoken words plain, captions and signs with a star, never in titles or thumbnails (YouTube's ad rules). The look, cast and stories are our own; his example video from TikTok is only the kind of video, not something to copy. New name: open. The sample is not posted.

Evan's order (Dec 24, 2026): 2 Shorts and 1 long video every week for 6 months (extended Dec 25, 2026), made in advance. Finished videos are scheduled right away (his decision of Dec 25, see below). YouTube only for now (no TikTok account is connected for this channel).

## How a building run works
1. Pull `main`. Take the next open job in this order: week 1 Shorts (both), week 1 long, week 2 Shorts, week 2 long, and so on. One run makes either the two Shorts of a week or one long video. Set the rows to `building <UTC time>` and push at once. If the push is refused, pull and pick again. A row that says `building` for more than 6 hours is free again.
2. The story in the table is a lead, NOT a checked fact. Check it first. If it turns out to be a legend, poorly sourced, or already told the same way by everybody, swap it and write the swap here.
3. Follow GUIDE.md in this folder. Read the whole log.md so that structure, opening, ending, sound and set pieces differ from the videos before it.
4. Finished files (under 95 MB) go to branch `outbox-crooked-w<week>` in this repo, then into vidIQ with `vidiq_video_upload` and the raw URL that uses the commit SHA.
5. Write `posts/<No.>.md` in this folder: title, description with sources, tags, vidIQ uploadId, raw URL, length. Set the status to `ready`, add a row to log.md, commit everything to main.
6. Schedule it (see "Evan's decisions" below).

## Evan's decisions of Dec 25, 2026 (newest first)
- Evan, Dec 25, 2026 (in the Crooked Getaway chat): January 17, 2027 is a hard deadline, because his Claude plan runs out then. After that no run can build, upload or set a time. So a video only counts as done when it is on YouTube with its time set (and on TikTok, where that applies), not when it is waiting somewhere. Quality rules stay as they are.
- "I want the 2 new accounts started today." The first video goes out on Dec 25, 2026, and every date below has moved up. Slots since vidIQ looked at them (Dec 25): Shorts Monday and Thursday 7:00 PM Central (5:00 PM Pacific, the best hour of every day), the long video Saturday 7:00 PM Central (the best hour of the week).
- He asked for videos on both new channels and 6 months of them (these 78), and for new videos to be scheduled as soon as they are done, without showing him each week first. He said it in the chat of the Make It To Morning daily run. So: a finished and checked video is scheduled for its time below by the run that made it, the way "Posting" in the log.md at the top of the repo describes, with this channel's ID (UCT3vQmeQHYBzxNZrYl9qacQ) and no other. Look at `vidiq_social_post_list` first: nothing goes out twice. Read the time back, then set the status to `scheduled`.
- Dec 25, 2026, 19:03 UTC: he said OK to changing all four scheduled tasks, so their instructions now say the same as this section. A run that was started before that with the older text (ask him first) follows this section too: finished videos are scheduled, nobody asks him.
- "Have vidiq optimize every channel" (Dec 25): new times, new order for the next weeks (escapes and odd objects first), new titles and tags. What vidIQ found is in GUIDE.md, "Titles and tags". Use it for every video.
- Nobody looks at a video between the run that makes it and the public, so the checks in GUIDE.md are the last ones. If something is not good enough, leave it `todo`.
- If the time of a video has passed or is less than an hour away, use the next free time and write it here. If YouTube refuses more uploads that day, do the earliest first and finish in the next run.
- If he asks for a change to the look or the voice, write it in GUIDE.md and use it in every later video.
- Checked Dec 26, 2026: CS01 went public on time and its comments can be read (an empty list, no error), so the channel is not set as made for kids.

## Asked
- Dec 25, 2026, by the run that built CL01: sent him CS01, CS02 and CL01 with titles and times and asked: is week 1 approved, and are the look and the voice right? That run was started with the instruction to schedule nothing before his yes in its own conversation, so it did NOT schedule CL01 (ready, not on YouTube yet, due Jan 1, 3:00 PM Central). Check `vidiq_social_post_list` before anybody schedules it. ANSWERED the same day in the Make It To Morning chat: he wants every finished video scheduled without being asked. CL01 is on YouTube since Dec 25 (https://youtu.be/3xr4tbBXyfo, private, goes public Jan 2, 7:00 PM Central). Nobody may upload it again, also not after a yes in the other chat.

## Week 1: Dec 25, 2026 to Jan 1, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS01 | Dec 25, 2026, 7:00 PM | The Mona Lisa walks out of the Louvre, 1911 (Evan's approved thumbnail STOLEN! belongs to this one) | scheduled |
| CS02 | Dec 28, 2026, 7:00 PM | Victor Lustig sells the Eiffel Tower, 1925 (told as an audit: nobody can show a record of the sale) | scheduled |
| CS53 | Dec 26, 2026, 7:00 PM | EXTRA (Evan, Dec 26): Yoshie Shiratori and the miso soup, four escapes, 1936 to 1947 | scheduled |
| CL01 | Jan 2, 2027, 7:00 PM | The Great Diamond Hoax of 1872 (told with a scale and an ant) | scheduled |

## Week 2: Dec 31, 2026 to Jan 8, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS03 | Dec 31, 2026, 7:00 PM | Dillinger and the pistol that may have been wood, 1934 (sources disagree: say so) | scheduled |
| CS04 | Jan 4, 2027, 7:00 PM | Mister 880: the worst counterfeiter who could not be caught, 1938 to 1948 | scheduled |
| CL02 | Jan 9, 2027, 7:00 PM | The escape from Alcatraz, 1962 | scheduled |

## Week 3: Jan 7, 2027 to Jan 15, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS05 | Jan 7, 2027, 7:00 PM | Jack Sheppard, London, 1724: he went back into Newgate for his blanket | scheduled |
| CS06 | Jan 11, 2027, 7:00 PM | Goya's Duke of Wellington vanishes, 1961 (told by the frame, the only thing anybody was convicted for) | scheduled |
| CL03 | Jan 16, 2027, 7:00 PM | Colonel Blood and the Crown Jewels, 1671 (told as a book of good manners, with a pair of white gloves) | scheduled |

## Week 4: Jan 14, 2027 to Jan 22, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS07 | Jan 14, 2027, 7:00 PM | Princess Caraboo, 1817 | todo |
| CS08 | Jan 18, 2027, 7:00 PM | The Captain of Koepenick, 1906: a fake uniform takes a town hall | todo |
| CL04 | Jan 23, 2027, 7:00 PM | The Brink's robbery, Boston, 1950 | todo |

## Week 5: Jan 21, 2027 to Jan 29, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS09 | Jan 21, 2027, 7:00 PM | The Cardiff Giant, 1869 | todo |
| CS10 | Jan 25, 2027, 7:00 PM | Denis Vrain-Lucas, 1860s: letters from Cleopatra, in French | todo |
| CL05 | Jan 30, 2027, 7:00 PM | Adam Worth and the stolen Duchess, 1876 | todo |

## Week 6: Jan 28, 2027 to Feb 5, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS11 | Jan 28, 2027, 7:00 PM | Casanova breaks out of the Leads, 1756 | todo |
| CS12 | Feb 1, 2027, 7:00 PM | The Baker Street robbery, London, 1971, and the man with the radio | todo |
| CL06 | Feb 6, 2027, 7:00 PM | The Portuguese Bank Note Crisis, 1925 | todo |

## Week 7: Feb 4, 2027 to Feb 12, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS13 | Feb 4, 2027, 7:00 PM | Cassie Chadwick, the fake Carnegie daughter, 1904 | todo |
| CS14 | Feb 8, 2027, 7:00 PM | The Dreadnought hoax, 1910 | todo |
| CL07 | Feb 13, 2027, 7:00 PM | The Irish Crown Jewels, 1907 | todo |

## Week 8: Feb 11, 2027 to Feb 19, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS15 | Feb 11, 2027, 7:00 PM | Gregor MacGregor and the country that did not exist, 1822 | todo |
| CS16 | Feb 15, 2027, 7:00 PM | Ferdinand Demara, the great impostor | todo |
| CL08 | Feb 20, 2027, 7:00 PM | Isaac Newton hunts a counterfeiter: William Chaloner, 1699 | todo |

## Week 9: Feb 18, 2027 to Feb 26, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS17 | Feb 18, 2027, 7:00 PM | Soapy Smith and the prize soap | todo |
| CS18 | Feb 22, 2027, 7:00 PM | Deacon Brodie, Edinburgh, 1788: cabinet maker by day | todo |
| CL09 | Feb 27, 2027, 7:00 PM | Han van Meegeren, the forger who fooled experts | todo |

## Week 10: Feb 25, 2027 to Mar 5, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS19 | Feb 25, 2027, 7:00 PM | The Bottle Conjuror, London, 1749 | todo |
| CS20 | Mar 1, 2027, 7:00 PM | Ponzi before the scheme fell, Boston, 1920 | todo |
| CL10 | Mar 6, 2027, 7:00 PM | The Great Gold Robbery, 1855 | todo |

## Week 11: Mar 4, 2027 to Mar 12, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS21 | Mar 4, 2027, 7:00 PM | The Stone of Scone, Christmas 1950 | todo |
| CS22 | Mar 8, 2027, 7:00 PM | George Parker and the Brooklyn Bridge (check what is legend) | todo |
| CL11 | Mar 13, 2027, 7:00 PM | The Tichborne Claimant | todo |

## Week 12: Mar 11, 2027 to Mar 19, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS23 | Mar 11, 2027, 7:00 PM | Therese Humbert and the safe with nothing in it, Paris, 1902 | todo |
| CS24 | Mar 15, 2027, 7:00 PM | The Washing of the Lions, Tower of London, 1857: tickets to nothing | todo |
| CL12 | Mar 20, 2027, 7:00 PM | The Affair of the Diamond Necklace, 1785 | todo |

## Week 13: Mar 18, 2027 to Mar 26, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS25 | Mar 18, 2027, 7:00 PM | The Hope Diamond's first theft: the French Blue, 1792 | todo |
| CS26 | Mar 22, 2027, 7:00 PM | Amy Bock, New Zealand, 1909: the con artist who posed as a rich gentleman to get a dowry | todo |
| CL13 | Mar 27, 2027, 7:00 PM | D. B. Cooper, 1971 (unsolved: give theories as theories, accuse nobody) | todo |


# Months 4 to 6 (Evan's order, Dec 25, 2026: enough videos for 6 months, ready before their dates)


## Week 14: Mar 25, 2027 to Apr 2, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS27 | Mar 25, 2027, 7:00 PM | The Cottingley Fairies, 1917 | todo |
| CS28 | Mar 29, 2027, 7:00 PM | The dog that found the World Cup, 1966 | todo |
| CL14 | Apr 3, 2027, 7:00 PM | The Great Salad Oil Swindle, 1963 | todo |

## Week 15: Apr 1, 2027 to Apr 9, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS29 | Apr 1, 2027, 7:00 PM | The missing panel of the Ghent Altarpiece, 1934 (unsolved) | todo |
| CS30 | Apr 5, 2027, 7:00 PM | The Berners Street hoax, 1810 | todo |
| CL15 | Apr 10, 2027, 7:00 PM | Piltdown Man, 1912 | todo |

## Week 16: Apr 8, 2027 to Apr 16, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS31 | Apr 8, 2027, 7:00 PM | The Tucson artifacts, 1924 | todo |
| CS32 | Apr 12, 2027, 7:00 PM | William Ireland writes a new Shakespeare, 1796 | todo |
| CL16 | Apr 17, 2027, 7:00 PM | The Hitler diaries, 1983 (name only the convicted) | todo |

## Week 17: Apr 15, 2027 to Apr 23, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS33 | Apr 15, 2027, 7:00 PM | George Psalmanazar, the man from nowhere, 1704 | todo |
| CS34 | Apr 19, 2027, 7:00 PM | The Cock Lane ghost, 1762 | todo |
| CL17 | Apr 24, 2027, 7:00 PM | Jonathan Wild, the thief-taker, 1725 | todo |

## Week 18: Apr 22, 2027 to Apr 30, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS35 | Apr 22, 2027, 7:00 PM | The Mechanical Turk, 1770 | todo |
| CS36 | Apr 26, 2027, 7:00 PM | Louis de Rougemont, 1898 | todo |
| CL18 | May 1, 2027, 7:00 PM | The Match King: Ivar Kreuger, 1932 | todo |

## Week 19: Apr 29, 2027 to May 7, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS37 | Apr 29, 2027, 7:00 PM | Drake's Plate of Brass, 1936 | todo |
| CS38 | May 3, 2027, 7:00 PM | Ern Malley, the poet who never lived, 1943 | todo |
| CL19 | May 8, 2027, 7:00 PM | The South Sea Bubble, 1720 | todo |

## Week 20: May 6, 2027 to May 14, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS39 | May 6, 2027, 7:00 PM | The plot to steal Lincoln's body, 1876 | todo |
| CS40 | May 10, 2027, 7:00 PM | The Vinland Map | todo |
| CL20 | May 15, 2027, 7:00 PM | The fake autobiography of Howard Hughes, 1972 | todo |

## Week 21: May 13, 2027 to May 21, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS41 | May 13, 2027, 7:00 PM | Black Bart and the laundry mark, 1883 | todo |
| CS42 | May 17, 2027, 7:00 PM | The stolen Stradivarius, 1936 | todo |
| CL21 | May 22, 2027, 7:00 PM | The Gunpowder Plot, 1605 | todo |

## Week 22: May 20, 2027 to May 28, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS43 | May 20, 2027, 7:00 PM | The Fiji mermaid, 1842 | todo |
| CS44 | May 24, 2027, 7:00 PM | The Spanish Prisoner letters | todo |
| CL22 | May 29, 2027, 7:00 PM | John Gerard's rope out of the Tower, 1597 | todo |

## Week 23: May 27, 2027 to Jun 4, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS45 | May 27, 2027, 7:00 PM | The Kensington Runestone, 1898 | todo |
| CS46 | May 31, 2027, 7:00 PM | The Keely Motor, 1872 | todo |
| CL23 | Jun 5, 2027, 7:00 PM | Vidocq: the criminal who became the detective | todo |

## Week 24: Jun 3, 2027 to Jun 11, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS47 | Jun 3, 2027, 7:00 PM | Lord Gordon-Gordon fools a railroad king, 1872 | todo |
| CS48 | Jun 7, 2027, 7:00 PM | Lord Nithsdale leaves the Tower in a dress, 1716 | todo |
| CL24 | Jun 12, 2027, 7:00 PM | Kate Warne and the Baltimore Plot, 1861 | todo |

## Week 25: Jun 10, 2027 to Jun 18, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS49 | Jun 10, 2027, 7:00 PM | Mary, Queen of Scots, gets out of Lochleven, 1568 | todo |
| CS50 | Jun 14, 2027, 7:00 PM | The king in the oak tree, 1651 | todo |
| CL25 | Jun 19, 2027, 7:00 PM | Teapot Dome, 1922 | todo |

## Week 26: Jun 17, 2027 to Jun 25, 2027

| No. | Goes out (Central) | Story | Status |
|---|---|---|---|
| CS51 | Jun 17, 2027, 7:00 PM | Hugo Grotius and the book chest, 1621 | todo |
| CS52 | Jun 21, 2027, 7:00 PM | The Jackalope and other postcards: fake animals for sale | todo |
| CL26 | Jun 26, 2027, 7:00 PM | The Star of India and the museum window, 1964 | todo |
