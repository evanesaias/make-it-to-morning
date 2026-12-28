# GG119, "The Door", as chaos: two sports commentators lose their minds because Greg holds a door for a woman who is 200 yards away. No narrator at all.
# {shown|spoken}, [.3] is a pause. The sign AUTOMATIC DOOR hangs over his head from the first second and nobody says a word about it.
# Three endings were written: (a) the door is automatic, and he is still holding it, (b) she forgot her wallet and never comes back, (c) she takes the other door.
# (a) won: it was in the picture the whole time, and the last line is the first line again. (b) became the cruel moment in the middle.
P, D, W = 'narrator', 'dale', 'woman'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'dumbass': ('dˈʌmæs', 'D AH M AE S')}
CAST = {P: ('am_puck', 1.26, 1.03), D: ('am_onyx+am_michael', 1.16, .96), W: ('af_bella', .98, 1.0)}
LINES = [
 ('hold',  P, "He's holding the door! [.08] He's holding the {f*cking|fucking} door!"),
 ('who',   D, "For who, Rick? There's nobody there!"),
 ('far',   P, "Way out there, Dale! A woman! Two hundred yards!"),
 ('dumb',  D, "Two hundred?! Oh, you beautiful {dumba**!|dumbass!}"),
 ('jog',   P, "She sees him! And now, she has to do the little jog!"),
 ('hate',  D, "Nobody wants the little jog, Rick! She hates his {a**!|ass!}"),
 ('arm',   P, "His arm is shaking! A cow walks in! A marching band! A guy with a canoe!"),
 ('thank', D, "And not one {g*ddamn|goddamn} thank you!"),
 ('ten',   P, "Ten feet! Five feet! She's right there! [.15] Wait. [.18] She forgot her wallet."),
 ('evil',  D, "Oh, that is some evil {sh*t.|shit.}"),
 ('back',  P, "She's back! The whole stadium is up! He just wants one thank you!"),
 ('auto',  W, "It's an automatic door, [.25] {dumba**.|dumbass.}"),
 ('well',  D, "Well, {sh*t.|shit.}"),
 ('still', P, "Dale. [.3] He's still holding the {f*cking|fucking} door!"),
]
