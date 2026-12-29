# GG135, "The Hood". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who acts like he's from there.
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg pulled up to the hood in a rental,'),
 ('a2', D, 'and started acting like he belonged there.'),
 ('b1', H, 'He parks in the middle of the street, gets out with a whole pizza,'),
 ('b2', D, 'and starts dapping motherfuckers up like he knows them.'),
 ('c1', H, 'Somebody asks who the fuck he is.'),
 ('c2', D, "He says he's been around, and offers them a slice."),
 ('d1', H, 'A dude walks up and tells him to move the car.'),
 ('d2', D, "Greg says, I'ma bust a cap in yo ass,"),
 ('d3', H, "then tells him he'll move that shit after he finishes the pizza."),
 ('e1', D, 'The dude just stares at his ass.'),
 ('e2', H, 'Greg gets back in the rental, locks the doors,'),
 ('e3', D, 'and drives off still eating.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('BELONGED THERE', 'belonged'), 'b2': ('DAPPING PEOPLE UP', 'dapping'), 'c2': ('BEEN AROUND', 'been'), 'd2': ('BUST A CAP', 'bust'), 'e3': ('DRIVES OFF', 'drives')}
HOLD = {'a2': 0.3, 'b2': 0.4, 'c1': 0.1, 'c2': 0.4, 'd2': 0.6, 'd3': 0.35, 'e1': 1.0, 'e2': 0.35, 'e3': 0.5, 'z': 1.7}
