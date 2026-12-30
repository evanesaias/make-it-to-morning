# GG36, "The Nap". He wakes up with a beard and thinks it is the future. {shown|spoken}, [.3] is a pause.
# Sent to: the friend who says "just twenty minutes". Everything he sees is true for both: a terrible future, and a furniture store.
# Three endings were written: (1) "Sir. That's a rug." and out, (2) the family buys the couch with him on it, (3) this one: twenty more minutes, and the beard is real.
H, D, W, E, G = 'narrator', 'deep', 'wife', 'clerk', 'greg'
SAYS = {'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'shit': ('ʃˈɪt', 'SH IH T'), 'dumbass': ('dˈʌmæs', 'D AH M AE S'), 'ow': ('ˈaʊ', 'AW')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80), W: ('af_sarah', 1.14, 1.05), E: ('am_michael', 1.0, .96), G: ('am_puck', 1.14, 1.04)}
LINES = [
 ('wake',  H, "So you take a twenty minute nap, and you wake up with a beard,"),
 ('knee',  D, "down to your {f*cking|fucking} knees."),
 ('fam',   H, "There's a family on your couch. You've never seen these people in your life. And the wife goes,"),
 ('one',   W, "This is the one! We've been looking for years!"),
 ('oh',    D, "Oh, {sh*t.|shit.} You got married."),
 ('fut',   H, "And the future is bad. The fruit is plastic. The TV is cardboard. There's arrows on the floor, telling you where to walk."),
 ('exit',  D, "And nobody can find the {g*ddamn|goddamn} exit."),
 ('table', H, "So you climb up on the table, and you scream,"),
 ('home',  G, "Daddy's home! Put down the {f*cking|fucking} fruit!"),
 ('sir',   E, "Sir. [.35] That's a rug."),
 ('dumb',  H, "So you feel like a {dumba**,|dumbass,} and you lie back down. Just twenty more minutes."),
 ('again', H, "And you wake up with a beard."),
 ('funny', D, "Yeah, yeah. Very {f*cking|fucking} funny."),
 ('pull',  H, "Then you pull on it."),
 ('ow',    D, "Ow."),
]
