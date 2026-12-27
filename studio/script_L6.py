# Long 6. The light in the blizzard: four nights at a frozen lake, counted backwards, and night one is Night 1. {shown|spoken} where the caption differs from the voice, [.3] is a pause. Sources: facts_L6.md
# The whole film hangs on two words, "nobody" and "somebody". Nobody lives out there. Somebody has to go. He waits for somebody, and it is him. The second time he does not wait.
# Two rules, one light: near enough to keep him awake, far enough to keep him in the car. Everything he finds out in nights four, three and two happens again in night one, from the other side.
# The narrator never lies: "you've told this story a hundred times, you stayed awake" is what he tells people. What he leaves out comes at four in the morning.
# d1 is heard twice, the same recording: once next to the driver, once from the lake.
N, D, P = 'narrator', 'driver', 'dispatcher'
H = 'hush'      # the narrator again, slower
CAST = {'narrator': ('am_michael', 1.12, 1.0), 'hush': ('am_michael', 0.96, 1.0), 'driver': ('am_onyx', 0.98, 0.95), 'dispatcher': ('af_sarah', 1.12, 1.0)}
SAYS = {}
LINES = [
 ('h1',    N, "It's the middle of the night, and somebody's standing out on the frozen lake. [.2] With a light."),
 ('h2',    N, "So you wave. [.75] And it waves back."),
 ('h3',    N, "No. [.25] Look again. [1.6] It waved first."),
 ('h4',    N, "It isn't copying you. [.35] You're copying it."),
 ('title', N, "Can you make it to morning?"),

 ('n4a',   N, "Night four. [.2] You're counting backwards. The big storm comes on night one."),
 ('n4b',   N, "You've been here before. A year ago, your car died in a blizzard, on this road. And there was a light, out in the field."),
 ('n4c',   N, "You've told this story a hundred times. You didn't walk to it. You stayed in the car. You stayed awake. Around four, something hit your window. [.2] Only snow. [.2] And at sunrise, the plow came."),
 ('n4d',   N, "You asked the driver who lives out there. [.3] And he went very quiet."),
 ('d1',    D, "Nobody. [.35] That's the lake."),
 ('n4e',   N, "And then you saw the footprints. They came from the light, across the ice, and they stopped at your window. [.35] No boots. [.25] Just bare feet."),
 ('n4f',   N, "You've been thinking about those feet for a year."),
 ('n4g',   N, "So now you're back, and you live in an ice cream stand. It was cheap. It's January. [.3] There's a beach, a lifeguard chair, and a row of swans, numbered one to seven. [.3] There are eight swans."),
 ('n4h',   N, "The plow driver stops by. He remembers you. He looks at your boots, for a very long time."),
 ('d2',    D, "What size are those?"),
 ('n4i',   N, "Ten. [.2] Why?"),
 ('d3',    D, "Just asking."),
 ('n4j',   N, "{9:47.|Nine forty seven.} That's when your car died. You look out over the lake. No houses. No road. [.2] Nobody. [.5] And then, there it is."),
 ('n4k',   N, "Right in the middle. And it's snowing on it. [.5] It isn't snowing here. [.35] It's only snowing there."),

 ('n3a',   N, "Night three. [.2] First, you go out and look. And you do it right. You tell the driver where you're going, and when you'll be back. You wear a life jacket. And you keep checking how thick the ice is."),
 ('n3b',   N, "Four inches of clear ice, and you can walk on it. White ice is only half as strong, so you need eight. [.2] And no ice is ever a hundred percent safe."),
 ('n3c',   N, "In the middle of the lake, there's a circle of fresh snow. And in the circle, there are footprints. Bare feet. [.3] They don't come from anywhere. [.2] They just start."),
 ('n3d',   N, "They go straight to the road, to where your car was. You look for the ones that come back. [.5] There aren't any."),
 ('n3e',   N, "And you can't follow them. There's a creek, coming in under the road, and moving water keeps the ice thin. You drill one more hole. [.3] Two inches. [.4] Nobody could walk here. [.45] Somebody did."),
 ('n3f',   N, "That night, something wakes you up. [1.6] It's the lake. When it gets colder, or warmer, the ice stretches, and it cracks, and it sings. [.3] Lakes do that."),
 ('n3g',   N, "But somebody out there is humming along. [3.9] Lakes don't do that."),
 ('n3h',   N, "You know that song. You made it up, that night, in the car, so you wouldn't fall asleep. [.4] You've never sung it to anybody."),

 ('n2a',   N, "Night two. [.2] You're going to say hello."),
 ('n2b',   N, "You raise your hand. [.35] It's already waving. [.4] You hop. [.35] It's already hopping. [.35] You spin around, until you're dizzy. [.4] It's already dizzy."),
 ('n2c',   N, "So you do your worst dance. [1.3] It does the same one. [.3] But better. Like it's had a whole year to practice."),
 ('n2e',   N, "And then it stops. [.5] And it points. [.4] Not at you. [.35] Behind you."),
 ('n2f',   N, "You turn around, very slowly. [1.0] Nothing. [.3] Just an old lantern, on a hook."),

 ('n1a',   N, "Night one."),
 ('n1b',   N, "Wind, over {thirty-five|thirty five} miles an hour. You can't see a quarter of a mile. And it won't stop for at least three hours. That's what makes it a blizzard."),
 ('n1c',   N, "The road's closed. The power's out. The plow can't come until sunrise. [.2] But you're fine. You've got blankets, and forty gallons of vanilla. You're not going anywhere."),
 ('n1d',   N, "You look for the light. [1.0] There's no light. [.6] But there's a car."),
 ('n1e',   N, "Over there, on the road, with its lights blinking. There are Christmas presents on the back seat. [.4] You know that car. It's parked right behind you. [.6] It's also over there."),
 ('n1f',   N, "You call {911.|nine one one.}"),
 ('p1',    P, "We have his location. But nobody can reach him until the plow comes through, at sunrise."),
 ('n1g',   N, "You've heard that before. [.35] Word for word."),
 ('n1h',   H, "So that's not tonight, over there. That's last year. That's you. [.5] And you're all alone."),
 ('n1i',   H, "But you weren't. There was a light. [.35] All night long. [.5] So where is it?"),
 ('n1j',   H, "Somebody has to go out there, and turn it on. [.9] Any second now. [1.7] Oh."),

 ('n1k',   N, "Don't go out in a blizzard. Don't go out on thin ice. Never go alone. [.3] Nobody should ever do this. [.3] You only do it, because you already did."),
 ('n1l',   N, "If you have to go out on bad ice, push a light boat in front of you. If the ice breaks, you're in a boat. [.25] And you've got eight boats. [.4] They're all swans."),
 ('n1m',   N, "And if you have to go out in a blizzard, tie a lifeline, so you can find your way back. [.25] You don't have a rope. But you still owe Mom a ribbon. So you bought five hundred yards. [.3] It was on sale."),
 ('n1n',   N, "There's a coat in the lost and found. [.3] And you take the lantern off its hook."),

 ('w1',    N, "Ten steps, and the whole world is white. You can't see your own boots. You don't know where you are. [.5] And after a while, you don't know when you are."),
 ('w2',    N, "The snow goes soft. [.3] It's mud. It smells like the sea. And a guy with a yellow backpack walks the wrong way. [.35] You remember that night. The mud took his boots. And in the morning, there was another pair, right here, and they fit. [.4] You always wondered who does that."),
 ('w3',    N, "So you sit down, and you take them off."),
 ('w4',    N, "And then they all come by. All the nights you almost didn't make it. [.3] You pick up a phone. You tie a ribbon across a bridge. You sit in a truck, with a man who's lost his dog. You push a bed up a hill. [.25] That one takes three hours."),
 ('w5',    N, "Everybody gets a piece of the ribbon. [.5] And that's why, when it finally goes tight, [.3] you're a hundred and fifty steps short."),

 ('x1',    N, "So this is as far as you go. [.3] You hold up the light. [.6] And over there, in the car, [.3] somebody looks up."),
 ('x2',    N, "That's you. [.4] You look terrible. [.3] You look scared to death. [.35] Of you."),
 ('x3',    N, "You want to tell him it's okay. So you take one step. [.45] And the car door opens."),
 ('x4',    N, "If you come closer, he'll come out. And between the two of you, there's two inches of ice. [.35] The most dangerous thing out here tonight [.2] is your light."),
 ('x5',    N, "So you go back. [.35] The door closes. [.3] Fine. You'll just turn it off. [.6] He stays in the car. [.35] And then his head goes down."),
 ('x6',    N, "If you're alone in a cold car, you have to stay awake. Getting sleepy is a warning sign. [.3] So you turn it on. [.4] And he sits up."),
 ('x7',    H, "So that's what it's for. [.5] Near enough to keep him awake. [.4] Far enough to keep him in the car."),

 ('y1',    N, "So you stand there, all night, and you watch yourself do everything right. He runs the engine, ten minutes every hour. And he always digs out the tailpipe first. [.3] You're actually kind of proud."),
 ('y2',    N, "On the beach, there's a tiny guy with binoculars. He's about to wave. [.35] So you wave. [.6] You point at the lantern. [.35] He doesn't get it. [.3] He will."),
 ('y3',    N, "At three, he ties Mom's ribbon to the antenna. [.3] And you know what comes next. [.4] You've told this story a hundred times. And every time, you leave something out. [.6] You fell asleep."),

 ('z1',    N, "The windows freeze over. He can't see the light any more. At four, the engine comes on. Ten minutes. [.4] Twenty. [.4] Thirty. [.6] And then, the smoke stops. [.6] The engine doesn't."),
 ('z2',    N, "The snow just buried the tailpipe. That's carbon monoxide. You can't see it, and you can't smell it. [.2] And he's asleep. [.35] Somebody has to go over there."),
 ('z3',    N, "This time, you don't wait to see who."),
 ('z4',    N, "You leave the light on the swan, so he'll still have it. You let go of the ribbon. [.3] No boat. No boots. Two inches of ice. [.35] Nobody could walk here."),
 ('z5',    H, "But you've seen the footprints. [.5] So you know exactly where to step."),
 ('z6',    N, "You dig, with both hands. [.9] And the smoke comes out."),
 ('z7',    N, "But he doesn't wake up. So you lift your hand, to knock. [.5] And you stop. If you'd seen a face that night, you'd remember. [.4] You don't remember a face. [.4] You remember [.2] snow."),
 ('z8',    N, "Only snow."),
 ('z9',    H, "He wakes up. He turns off the engine, and he opens the window. And the first thing he looks for, is the light. [.5] It's right where he left it. [.6] He never looks down."),
 ('z10',   H, "And then he starts to hum, so he won't fall asleep again. [4.0] It's only half a song. [.35] It always was."),

 ('m1',    N, "You go back the way you came. Backwards. In your own footprints. That ice held you once, so it's the best ice you've got. [.3] And that's why you never found the ones that come back."),
 ('m2',    N, "{7:41.|Seven forty one.} The plow stops, for a red ribbon. And he gets out. He made it to morning. [.35] And then he points, right at you."),
 ('m3',    N, "And the driver looks. [.5] He looks at you. [.4] He looks at him. [.5] Same hat. [.7] And he goes very quiet."),
 ('d4',    D, "Nobody. [.35] That's the lake."),
 ('m4',    N, "It's morning. Nobody needs a light any more. [.4] So you turn it off. [.5] Until next Sunday. [.2] Subscribe."),
 ('m5',    N, "You leave the swan. They'll find it in the spring. [.3] It's a number seven. [.4] And you follow the ribbon home. A lifeline doesn't just know where. [.3] It knows when."),

 ('e1',    N, "The plow's already there. And the driver's got a box. It's been in his truck for a year."),
 ('d5',    D, "Size ten. [.5] You were barefoot."),
 ('e2',    N, "You don't know what to say. [.35] He does."),
 ('d6',    D, "Forty years ago, my truck died on that road. And there was a light. All night long. [.5] I never got to say thank you."),
 ('e3',    N, "You tell him, that wasn't you."),
 ('d7',    D, "Not yet."),
]
