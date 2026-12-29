# GG133, "The Drive-Thru". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who orders like that at 2 a.m..
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg was high as fuck,'),
 ('a2', H, 'so he decided to order {30|thirty} chicken sandwiches,'),
 ('a3', D, 'and pay with {EBT.|E B T.}'),
 ('b1', H, "Drive-thru says they don't take {EBT.|E B T.}"),
 ('b2', D, 'He pulls up to the window anyway, and starts arguing.'),
 ('c1', H, 'He tells them the government should cover it,'),
 ('c2', D, 'and tries to hand them a single chicken wing as a tip.'),
 ('d1', H, 'They close the window.'),
 ('d2', D, 'He sits in the drive-thru for {20|twenty} minutes yelling at the speaker.'),
 ('e1', H, 'Eventually he leaves.'),
 ('e2', D, 'The sandwiches never come.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('30 SANDWICHES', 'sandwiches'), 'b1': ("DON'T TAKE EBT", 'take'), 'c2': ('CHICKEN WING TIP', 'tip'), 'd2': ('YELLING AT THE SPEAKER', 'yelling'), 'e2': ('SANDWICHES NEVER COME', 'never')}
HOLD = {'a3': 0.4, 'b1': 0.25, 'b2': 0.45, 'c1': 0.2, 'c2': 0.6, 'd1': 0.55, 'd2': 0.7, 'e1': 0.5, 'e2': 0.7, 'z': 1.7}
