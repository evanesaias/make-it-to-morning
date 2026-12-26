# Crooked Getaway CL02. Alcatraz, June 1962, told with the one guard who keeps a timetable: the water. {shown|spoken}, [.3] is a pause. Sources: facts_cgl02.md
N, O, B, D = 'narrator', 'officer', 'bennett', 'deputy'
LANG = 'en-gb'
CAST = {N: ('bf_emma', 1.10, 1.0), O: ('am_fenrir', 1.02, .96), B: ('am_onyx', 1.02, 1.0), D: ('am_echo', 1.0, 1.0)}
LANGS = {w: 'en-us' for w in (O, B, D)}
SAYS = {'alcatraz': ('ˈælkɐtɹˌaz', 'AE L K AH T R AE Z'), 'anglin': ('ˈaŋɡlɪn', 'AE NG G L IH N'), 'cronkhite': ('kɹˈɒnkaɪt', 'K R AA NG K AY T'), 'marin': ('məɹˈɪn', 'M ER IH N'), "raincoats'": ('ɹˈeɪnkəʊts', 'R EY N K OW T S')}
LINES = [
 ('open1', N, "Alcatraz. June the twelfth, {1962.|nineteen sixty two.} It's a quarter past seven in the morning, and one of the prisoners won't get up. So an officer goes to wake him. He told the story himself, years later."),
 ('q1', O, "I reached my left hand in through the bars, and hit the pillow, and hollered, get up for count."),
 ('q2', O, "Bam. The head flopped off on the floor."),
 ('open2', N, "It had painted skin, and real hair. And all night long, it had been counted as a man."),
 ('open3', N, "There were two more like it. Three prisoners were gone, from the one prison in America that nobody was supposed to leave."),
 ('open4', N, "They had beaten the walls, the bars, and the guards. That left just one. [.25] The one that never slept, never looked away, and as far as the record shows, had never lost."),
 ('open5', N, "The water. [.5] And it had one weakness. It kept a timetable."),
 # 1 the best guard on the island
 ('rock1', N, "So, let's start with that guard. Alcatraz is a rock in San Francisco Bay. To swim ashore is a mile and a quarter, at the very least."),
 ('rock2', N, "People said the bay was full of man-eating sharks. It isn't. The prison service says so itself. There are a few small ones, and they eat off the bottom."),
 ('rock3', N, "But this bay doesn't need sharks. It has the cold. And it has the current. All that water has one way out to the ocean, through the Golden Gate. So the whole bay breathes. For some hours, out. And then, for some hours, in."),
 ('rock4', N, "{36|Thirty six} men tried to get off the island. {23|Twenty three} were caught. Six were shot. Two drowned. And five are in the books as missing, and presumed drowned. [.3] Three of those five, are ours."),
 ('rock5', N, "Oh, and one more thing. There was all that water around the prison, and none of it to drink. Nearly a million gallons had to come in by boat. [.2] Every week. Hold on to that. It'll matter at the end."),
 # 2 the tablespoon trio
 ('men1', N, "Now, the crew. Frank Morris. John Anglin, and his brother Clarence. And Allen West. Bank robbers, mostly, with a habit of leaving prisons early."),
 ('men2', N, "At the back of each cell, there's a small air vent. Behind it, there's a narrow passage, full of pipes. And in between, there's a concrete wall, that has been standing in salt air for fifty years."),
 ('men3', N, "They went at it with spoons. [.3] Time magazine called them the Tablespoon Trio. Which is catchy. But you'll have noticed that there are four of them. [.25] We'll get to that."),
 ('men4', N, "They also made a drill, from the motor of a broken vacuum cleaner. Now, a drill is loud. But in the evening, the prison had a music hour. And Frank Morris had an accordion."),
 ('men5', N, "So for months, if you walked past those cells, this is what you heard."),
 ('men6', N, "He never seemed to get any better. [.25] By the end of the evening, there was a little less wall. And in front of the hole, there was a piece of cardboard, painted to look like a vent."),
 # 3 fifty raincoats
 ('coat1', N, "Through the hole, and up the pipes, you come out on top of the cells. It's still inside the building, but it's over everybody's head. [.2] And that's where they put the factory."),
 ('coat2', N, "Prisoners were given raincoats. And the raincoats began to disappear. More than fifty of them. Some were stolen, and some were borrowed. [.2] Nobody got one back."),
 ('coat3', N, "They became life vests. And they became a raft, six feet wide, and fourteen feet long. To blow it up, they took a small musical instrument, and turned it into a pump. [.3] Which makes two crimes against music."),
 ('coat4', N, "Would it float? In {1962,|nineteen sixty two,} officials tried out a raincoat, and said it hardly held anybody up. In {2003,|two thousand and three,} a television show built the whole raft, and paddled it to shore. So, maybe."),
 ('coat5', N, "And then, the heads. Nobody agrees on the recipe. The FBI says plaster. A radio report says soap and paper. A historian says cement powder, and toilet paper. But everyone agrees about the hair. [.2] That came from the prison barber."),
 ('coat6', N, "Because at night, the guards counted. Every hour, somebody came by, and looked for one thing. A head on a pillow. [.35] So that's what he was going to get."),
 # 4 the man who stayed
 ('night1', N, "Monday, June the eleventh. Half past nine. The lights go out."),
 ('night2', N, "Three vents come off the wall. Three heads go to bed. And in the fourth cell, Allen West is still fighting with his."),
 ('night3', N, "It won't come out. By one account, the cement had set too hard. He's helped to plan this for months. And the others can't wait."),
 ('night4', N, "So he's still there in the morning. And that is why we know anything at all. West told the FBI everything. The spoons, the coats, the raft, the plan. He knew the whole story. [.4] Except how it ends."),
 ('night5', N, "The other three climb the pipes, and push out a ventilator on the roof. And down below, there's a bang. The lieutenant on duty said it was like a hubcap, rolling on a floor."),
 ('night6', N, "Another officer thinks he hears footsteps, overhead. [.25] And still, nobody raises the alarm. They cross the roof. They slide down a pipe. They get over the fence, and down to the shore. And there, on the northeast side, they blow up the raft."),
 ('night7', N, "Then they put it in the water. [.5] And nobody saw that. Nobody heard it. And nobody wrote down the time."),
 ('night8', N, "Which is a pity. Because I think the time is the whole case."),
 # 5 get up for count
 ('morn1', N, "Meanwhile, every hour, somebody comes by and counts. Morris is asleep. Anglin is asleep. The other Anglin is asleep. [.3] Model prisoners."),
 ('morn2', N, "Until a quarter past seven. Then the siren goes, and the whole island is awake. They search the rock with bloodhounds. They search the bay with boats."),
 ('morn3', N, "But those three heads had given them a head start. [.3] I'm sorry. Of nearly ten hours."),
 ('morn4', N, "At least there's West. He tells them where the raft was going. To Angel Island, he says. From there, across to the mainland, in Marin County. So that's where they look."),
 # 6 lost property
 ('bay1', N, "And then, one piece at a time, the bay begins to hand things back."),
 ('bay2', N, "A paddle. It was floating about two hundred yards from Angel Island."),
 ('bay3', N, "A packet, sealed up to keep it dry. Inside were names and addresses, of people on the outside. The head of the prison service said what he thought of that."),
 ('b1', B, "They would not abandon these names, which they obviously carried for contacts, unless they were drowning."),
 ('bay4', N, "It's a good argument. But it isn't proof. You can also lose a thing, because you're busy paddling."),
 ('bay5', N, "Ten days after the escape, there's a homemade life vest, on Cronkhite Beach. And that's outside the Golden Gate. On the ocean side."),
 ('bay6', N, "And that summer, the crew of a Norwegian freighter spotted a body, far out at sea, in what looked like prison clothes. They didn't report it for months. So nobody knows who he was."),
 ('bay7', N, "Oh, and a policeman in San Francisco had seen a boat that night, close to Alcatraz. At one in the morning, says the newspaper of {1962.|nineteen sixty two.} Just before midnight, he said, many years later. [.3] You see? It's always the time."),
 ('bay8', N, "The FBI worked on it for seventeen years. No stolen car they could tie to the men. Nobody they could prove had seen them. In {1979,|nineteen seventy nine,} they closed the file, and said, they most likely didn't make it."),
 # 7 fifty little boats
 ('tide1', N, "Then, in {2014,|two thousand and fourteen,} three Dutch researchers had a computer model of the bay. It was made to show what happens when the sea rises. So it knew where the water goes. And the tide of any night can be worked out. Even that one."),
 ('tide2', N, "So they went back to June the eleventh. And every half hour, from eight in the evening until four in the morning, they put fifty little boats in the water."),
 ('tide3', N, "Leave at ten, and the bay is breathing out. You go under the Golden Gate Bridge. And you keep going."),
 ('tide4', N, "Leave after one, and it's breathing in. You're pushed back, deep into the bay, for hours. In that cold, that's too long."),
 ('tide5', N, "But leave around half past eleven. Then it carries you out toward the bridge. And just as you get there, the water slows down. It stops. [.3] It turns."),
 ('tide6', N, "And if you paddle for your life, you can reach the land, at the north end of the bridge. And the things you dropped on the way? They'd drift back in. Toward Angel Island. [.3] That's where the paddle was."),
 ('tide7', N, "And if you'd rowed straight for Angel Island, like the plan said? Very likely, that would not have worked. [.25] The plan was the one thing that could have sunk them."),
 # 8 half an hour
 ('half1', N, "So, what time was it? The investigators always assumed, about ten o'clock. If that's right, the bay took them out to sea."),
 ('half2', N, "But it was only ever a guess. All we really have is half past nine, when the lights went out. And a quarter past seven, when a head fell on the floor. Everything in between belongs to the water."),
 ('half2b', N, "Can anybody live through that water? Yes. In December, another prisoner went in, John Paul Scott. The current took him all the way to the Golden Gate Bridge. Teenagers found him there, worn out, freezing cold, and alive. [.3] He was back on Alcatraz soon after."),
 ('half3', N, "Did they know about the tide? They thought of the hair. They thought of the pillow. But whether anybody looked up the tide, the researchers couldn't say."),
 ('half4', N, "In {2013,|two thousand and thirteen,} the police got a letter, signed with the name of John Anglin. We all made it, was the story, and the other two have died since. The FBI's laboratory examined it. The result was: inconclusive."),
 ('half5', N, "The {U.S.|U S} Marshals still have the case. And the deputy who worked on it for years knows exactly what he's hoping for."),
 ('d1', D, "I hope they did escape, because then I can catch them."),
 ('half6', N, "They've said they'll go on, until each man is arrested, or proven dead, or ninety-nine years old. [.4] Frank Morris would be a hundred now."),
 # end
 ('end1', N, "The prison didn't last, either. It closed nine months after the escape. People like to say that it was beaten by three men with spoons. It wasn't. That had been decided before they left."),
 ('end2', N, "It was the water. [.3] Salt in the walls, and millions of dollars for repairs. And everything had to come by boat, down to the last drink. A man on Alcatraz cost three times as much as a man in Atlanta."),
 ('end3', N, "It was the best guard they ever had. And they couldn't afford it."),
 ('end4', N, "Everybody asks if those three were clever enough. I think they were. Everything that can be fooled, they fooled. The guards, the count, the pillow."),
 ('end5', N, "But you can't trick the tide. You can only be on time. [.3] And they may have been on time, without ever knowing it. Or late, by half an hour."),
 ('end6', N, "So there was one guard who saw them go. [.7] It never filed a report."),
]
