# GG117, "You Too", total chaos (Evan's pick). Everybody yells. The first "you too" comes back at the worst moment. {shown|spoken}, [.3] is a pause.
# Three endings were written: (a) it was his birthday party, and he says it again, (b) the horse says "love you" and he runs again, (c) the lamp gets the job.
# (a) won: it is the same mistake again, right when everybody loves him.
N, W, H, Q = 'narrator', 'waiter', 'horse', 'lamp'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'asshole': ('ˈæshoʊl', 'AE S HH OW L')}
CAST = {N: ('am_puck', 1.22, 1.0), W: ('am_fenrir', 1.0, 1.08), H: ('am_michael+am_onyx', 1.04, .90), Q: ('am_liam', 1.0, 1.0)}
LINES = [
 ('meal',  N, "The waiter says, enjoy your meal. And your dumb {a**|ass} says, you too."),
 ('what',  W, "You too?!"),
 ('cry',   N, "He explodes, into tears. [.15] Now the soup is clapping."),
 ('flip',  N, "Some guy flips his table. He's not even mad. He just loves this {sh*t.|shit.}"),
 ('door',  N, "A horse kicks the door in. That's the manager."),
 ('who',   H, "Who the {f*ck|fuck} said, you too?!"),
 ('point', N, "Everybody points at you. [.12] Even the soup."),
 ('blame', N, "So you panic, and you blame the lamp."),
 ('lamp',  Q, "Bro. [.25] I'm a {f*cking|fucking} lamp."),
 ('wall',  N, "Minus nine thousand aura. You run through the {g*ddamn|goddamn} wall."),
 ('taxi',  N, "Now there's a horse behind you, in a taxi, doing ninety."),
 ('back',  H, "Get back here, you little {sh*t!|shit!}"),
 ('cake',  N, "He corners you. It's over. He pulls out a, [.3] birthday cake."),
 ('happy', H, "Happy birthday, {a**hole!|asshole!}"),
 ('party', N, "Holy {sh*t.|shit.} It's a surprise party. They all love you."),
 ('say',   N, "And you look him right in the eyes, and you say, [.6] you too."),
 ('get',   H, "Get his {a**!|ass!}"),
]
