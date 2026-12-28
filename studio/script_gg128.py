# GG128, "Seat Belt Sign". Evan's own script (Dec 28, 2026). One friend tells it: H fast and high, D slow and deep, W a whisper. Voice: vidIQ's Liam, cut by mk7.py and liam_voice.py.
H, D, W = 'narrator', 'deep', 'whisper'
SAYS = {'shit': ('', 'SH IH T'), 'shitting': ('', 'SH IH T IH NG'), 'fucking': ('', 'F AH K IH NG'), 'fuck': ('', 'F AH K'), 'fucked': ('', 'F AH K T'), 'motherfucker': ('', 'M AH DH ER F AH K ER'), 'pissing': ('', 'P IH S IH NG'), 'porta': ('', 'P AO R T AH'), 'diapers': ('', 'D AY P ER Z'), 'stall': ('', 'S T AO L'), 'fixture': ('', 'F IH K S CH ER'), 'constipated': ('', 'K AA N S T AH P EY T IH D'), 'clinically': ('', 'K L IH N IH K L IY'), 'turbulence': ('', 'T ER B Y AH L AH N S')}
CAST = {}
LINES = [
 ('l00', H, "You're in the middle of a {sh*t|shit} in a plane bathroom, when the plane hits turbulence,"),
 ('l01', H, 'and the flight attendants start checking seats.'),
 ('l02', D, 'You freeze.'),
 ('l03', H, 'One of them opens the door, sees you, and says,'),
 ('l04', D, 'Damn. They really captured the, I {sh*t|shit} myself at thirty thousand feet, look.'),
 ('l05', H, 'She closes the door. You sit there'),
 ('l06', D, 'for the rest of the flight.'),
 ('l07', H, 'Your {a**|ass} goes numb. Your legs start shaking.'),
 ('l08', H, 'People keep using the other bathroom.'),
 ('l09', H, 'When you finally land, the guy in the next bathroom says,'),
 ('l10', D, "I've been constipated since takeoff."),
 ('l11', H, "Don't move. Once they think you're a statue,"),
 ('l12', D, "you're stuck till the plane empties."),
]
