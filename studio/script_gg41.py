# GG41, "The Alarm Clock". He hits snooze and it hits back. {shown|spoken}, [.3] is a pause.
# Sent to: the friend who sets eleven alarms ("this is you every goddamn morning").
# Three endings were written: (1) the whole office has a glove print on the face, (2) the clock wins a belt and he has to wake IT up, (3) this one: it is Saturday, the clock is in his bed and says his own words, he hits it, first picture.
H, D, G, R, M, C = 'narrator', 'deep', 'greg', 'ref', 'mom', 'clock'
SAYS = {'asshole': ('ˈæshoʊl', 'AE S HH OW L'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'shit': ('ʃˈɪt', 'SH IH T'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'snooze': ('snˈuːz', 'S N UW Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80), G: ('am_puck', 1.14, 1.04), R: ('am_fenrir', 1.10, 1.0), M: ('af_nova', 1.06, 1.0), C: ('am_echo', 1.04, 1.22)}
LINES = [
 ('hit',   H, "So you hit snooze, and the clock hits you back."),
 ('mouth', D, "Right in the {f*cking|fucking} face."),
 ('up',    H, "And a normal person would get up. But you go,"),
 ('five',  G, "Five more minutes, {a**hole!|asshole!}"),
 ('ref',   H, "So now there's a referee in your bedroom."),
 ('count', R, "Stay down! One! [.12] Two! [.12] Three!"),
 ('warm',  H, "And you're lying there, and it's warm, and you realize,"),
 ('free',  D, "getting knocked out is free {g*ddamn|goddamn} sleep."),
 ('want',  H, "So now you want it. You're going in head first."),
 ('me',    G, "Hit me, you little {b*tch!|bitch!}"),
 ('dirty', H, "So the clock fights dirty. It takes your blanket. [.2] It calls your mom."),
 ('mom',   M, "Gregory? [.15] Are you still in bed?"),
 ('plug',  H, "So you pull the plug. And you sleep. [.3] You wake up, the birds are singing, you feel amazing."),
 ('shit',  D, "Oh, {sh*t.|shit.}"),
 ('run',   H, "So you run to work in your bathrobe, you kick in the door, and you scream,"),
 ('late',  G, "Sorry I'm late!"),
 ('sat',   D, "It's [.12] Saturday."),
 ('bed',   H, "So you walk all the way home, and the clock's in your bed. And it goes,"),
 ('again', C, "Five more minutes, {a**hole.|asshole.}"),
]
