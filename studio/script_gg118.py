# GG118, "The Password", total chaos. The bank reads his secret out loud and the kitchen loses it. {shown|spoken}, [.3] is a pause.
# Three endings were written: (a) what he screams is the password, and there are four dollars in there, (b) the toaster gets the account, (c) the cat changes the password.
# (a) won: the scream solves the first line, and the boo from second six gets the last word.
N, B, Q, U, K, G = 'narrator', 'bank', 'toaster', 'booer', 'kevin', 'greg'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'dumbass': ('dˈʌmæs', 'D AH M AE S'), 'boo': ('bˈuː', 'B UW')}
CAST = {N: ('am_puck', 1.22, 1.0), B: ('af_sarah', 1.10, 1.0), Q: ('am_echo', 1.0, 1.22), U: ('am_echo', .55, 1.12), K: ('am_eric', 1.10, .96), G: ('am_puck', 1.0, 1.06)}
LINES = [
 ('bad',    B, "Your password is {f*cking|fucking} garbage."),
 ('num',    N, "Okay, damn. So you add a number."),
 ('boo',    U, "Boo!"),
 ('toast',  N, "The toaster is booing you. Since when does the toaster talk?"),
 ('since',  Q, "Since always, {dumba**.|dumbass.}"),
 ('sec',    B, "Now add a secret."),
 ('type',   N, "So you type in one tiny secret, and the bank pulls out a megaphone."),
 ('shrimp', B, "He ate the cat's birthday shrimp!"),
 ('cat',    N, "The cat drops her coffee. [.1] Oh, {sh*t.|shit.}"),
 ('fridge', N, "The fridge opens, and your brother Kevin falls out. He's been in there since Tuesday."),
 ('kev',    K, "That was my {f*cking|fucking} shrimp!"),
 ('war',    N, "Now the toaster is shooting toast, the cat has a baguette, and Kevin is losing a fight to the {g*ddamn|goddamn} blender. So you scream,"),
 ('shut',   G, "Shut the {f*ck|fuck} up!"),
 ('acc',    B, "Password, accepted."),
 ('in',     N, "Holy {sh*t.|shit.} You're in. You have, [.4] four dollars."),
 ('boo2',   U, "Boo!"),
]
