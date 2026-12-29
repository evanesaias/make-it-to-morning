# GG140, "The Water Bottle". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who looks guilty doing nothing.
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg was on a plane,'),
 ('a2', D, 'and as soon as the turbulence hit, he started moving under the blanket.'),
 ('b1', H, "The flight attendant walks by, and asks if he's okay."),
 ('b2', D, 'He says, yeah, just stretching,'),
 ('b3', H, 'while his shoulders keep moving.'),
 ('c1', H, 'Turbulence gets worse.'),
 ('c2', D, 'He starts going harder, and the person next to him looks over.'),
 ('d1', H, 'The guy next to him says, what the fuck are you doing.'),
 ('d2', D, 'Greg says, mind your business, bitch.'),
 ('e1', H, 'The seatbelt sign comes on. He keeps going.'),
 ('e2', D, 'The flight attendant comes back, and tells him to stop.'),
 ('w1', H, 'She pulls off the blanket.'),
 ('w2', D, "It's a fucking water bottle. The cap was stuck."),
 ('f1', H, 'They land. Security is waiting at the gate.'),
 ('f2', D, 'He walks off still adjusting his wet pants, and yelling that the turbulence made him do it.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('TURBULENCE', 'turbulence'), 'b2': ('JUST STRETCHING', 'just'), 'c2': ('GOING HARDER', 'going'), 'd2': ('MIND YOUR BUSINESS', 'mind'), 'e2': ('STOP', 'stop'), 'w2': ('WATER BOTTLE', 'water'), 'f2': ('TURBULENCE MADE HIM', 'turbulence')}
HOLD = {'a2': 0.2, 'b2': 0.2, 'b3': 0.25, 'c1': 0.2, 'c2': 0.3, 'd1': 0.1, 'd2': 0.35, 'e1': 0.3, 'e2': 0.4, 'w1': 0.4, 'w2': 0.8, 'f1': 0.2, 'f2': 0.3, 'z': 1.7}
