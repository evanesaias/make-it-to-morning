# GG23, "The Haircut". One friend tells it with a straight face (Evan's model, Dec 28, 2026): H fast and high, D slow and deep on the punch lines.
# He says he loves a terrible haircut, so the whole town gets it. The last line runs into the first: the chair turns, "you like it?"
H, D = 'narrator', 'deep'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'greg': ('ɡɹˈɛɡ', 'G R EH G')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('spin',   H, "So the barber spins you around, and goes, you like it?"),
 ('spin2',  D, "You look like a thumb that got divorced."),
 ('no',     H, "And you could just say no,"),
 ('no2',    D, "like a normal {f*cking|fucking} person."),
 ('love',   H, "But he's smiling so hard, that you go, oh my god, I love it."),
 ('love2',  D, "You even tip him."),
 ('pic',    H, "Now he's so {g*ddamn|goddamn} happy, he takes a picture of you, and hangs it on his building."),
 ('pic2',   D, "It's four stories tall."),
 ('mail',   H, "And the next morning, the mailman has it."),
 ('mail2',  D, "The same {f*cking|fucking} head."),
 ('baby',   H, "Then the bus driver has it. Then a baby has it."),
 ('baby2',  D, "That baby did not ask for this {sh*t.|shit.}"),
 ('dog',    H, "Then the dog next door walks by with it, and the worst part is,"),
 ('dog2',   D, "it looks good on him."),
 ('mom',    H, "So you call your mom, because you need one normal person. And she picks up, and goes,"),
 ('mom2',   D, "Twins, {m*therf*cker.|motherfucker.}"),
 ('news',   H, "By Friday it's on the news, and it has a name."),
 ('news2',  D, "The Greg."),
 ('drive',  H, "So you drive four hours, to a town with one road and one barber. He looks at your head, and he goes,"),
 ('drive2', D, "who the hell did this to you?"),
 ('fix',    H, "And you almost cry. And he fixes it. And you look incredible. You look like the guy on the shampoo bottle."),
 ('home',   H, "So you drive home, you get out of the car, and the whole street goes quiet."),
 ('home2',  D, "What the {f*ck|fuck} happened to your hair?"),
 ('kid',    H, "A kid starts crying. The dog can't even look at you. And here comes your barber, running, with the scissors, and he goes,"),
 ('kid2',   D, "oh, buddy. [.25] Sit down. [.25] I can fix it."),
]
