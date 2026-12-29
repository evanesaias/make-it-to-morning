# GG136, "The Call Center". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who answers scam calls.
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg got a job at a scam call center in India,'),
 ('a2', D, 'and started answering calls with a fake American accent.'),
 ('b1', H, 'He tells some guy his Social Security got stolen,'),
 ('b2', D, 'and he needs to send gift cards right now.'),
 ('c1', H, 'The guy says okay, and sends the codes.'),
 ('c2', H, 'Greg tries to redeem them,'),
 ('c3', D, "and they're already used."),
 ('d1', H, 'Greg calls back and yells,'),
 ('d2', D, 'why did you redeem the card!'),
 ('e1', H, 'The guy just laughs and says,'),
 ('e2', D, 'I was trolling, dumbass.'),
 ('e3', H, 'Greg starts cussing him out.'),
 ('f1', H, 'His supervisor walks over. Greg tells him the guy was trolling.'),
 ('f2', D, 'They fire his ass after three hours.'),
 ('g1', H, 'He leaves with nothing'),
 ('g2', D, 'but a plate of chicken he stole from the break room.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('FAKE AMERICAN ACCENT', 'fake'), 'b2': ('GIFT CARDS', 'gift'), 'c3': ('ALREADY USED', 'already'), 'd2': ('WHY DID YOU REDEEM THE CARD', 'why'), 'e2': ('I WAS TROLLING', 'trolling'), 'f2': ('FIRE HIM', 'fire'), 'g2': ('STOLE FROM THE BREAK ROOM', 'stole')}
HOLD = {'a2': 0.25, 'b2': 0.25, 'c3': 0.5, 'd2': 0.6, 'e2': 0.4, 'e3': 0.4, 'f2': 0.4, 'g2': 0.3, 'z': 1.7}
