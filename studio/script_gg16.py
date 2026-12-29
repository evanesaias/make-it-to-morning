# GG16, "The Vacay". Evan's own script (Dec 29, 2026), word for word; only the rental brand is a plain "rental". {shown|spoken}, [.3] is a pause.
# Sent to: the friend who checks her page at night. The last picture is silent and answers the first one: his own post, with a fish in it.
H, D = 'narrator', 'deep'
SAYS = {'shee': ('ʃˈiː', 'SH IY'), 'pics': ('pˈɪks', 'P IH K S'), 'ex': ('ˈɛks', 'EH K S'), 'cancun': ('kænkˈuːn', 'K AE N K UW N'), 'overwater': ('ˌoʊvɚwˈɔːɾɚ', 'OW V ER W AO T ER'), 'rebook': ('ɹiːbˈʊk', 'R IY B UH K'), 'campsite': ('kˈæmpsaɪt', 'K AE M P S AY T'), 'buyout': ('bˈaɪaʊt', 'B AY AW T'), 'photoshoot': ('fˈoʊɾoʊʃˌuːt', 'F OW T OW SH UW T')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('post',  H, "{She|Shee} posts beach pics with her {ex,|ex,}"),
 ('book',  D, "so you book a {$2,800|twenty eight hundred dollar} trip to Cancun."),
 ('ex',    H, "He takes her to a {$400|four hundred dollar} rental"),
 ('pool',  D, "with a {pool.|pool!}"),
 ('up',    H, "You upgrade to a {$6,400|sixty four hundred dollar} overwater villa."),
 ('storm', D, "A storm cancels the flight."),
 ('pay',   H, "You pay {$1,900|nineteen hundred dollars} to rebook"),
 ('last',  D, "{last-minute.|last minute.}"),
 ('arr',   H, "You arrive, and she's already posted"),
 ('camp',  D, "from a free campsite with a new guy."),
 ('isle',  H, "You book a {$14,000|fourteen thousand dollar} {private-island|private island} buyout for the following month"),
 ('shoot', H, "and finance a {$9,200|ninety two hundred dollar} underwater photoshoot package"),
 ('end',   D, "so the pictures look more expensive than theirs."),
]
