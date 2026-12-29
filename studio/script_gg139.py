# GG139, "The Bar Fight". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who starts it and then says he didn't.
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg walks into a bar,'),
 ('a2', D, 'and starts talking shit to some random motherfucker at the pool table.'),
 ('b1', H, 'The guy tells him to shut the fuck up.'),
 ('b2', D, 'Greg says, make me, bitch,'),
 ('b3', H, 'and throws a chicken wing at his ass.'),
 ('c1', H, 'The dude swings. Greg ducks, slips,'),
 ('c2', D, 'and falls into a table full of drinks like a dumbass.'),
 ('d1', H, "He gets back up yelling that he's"),
 ('d2', D, 'gonna fuck him up,'),
 ('d3', H, 'and throws another wing.'),
 ('e1', H, 'Security grabs him.'),
 ('e2', D, 'Greg starts cussing them the fuck out,'),
 ('e3', H, 'and says the other guy started it.'),
 ('f1', H, 'They throw his ass out.'),
 ('f2', D, 'He leaves still holding a wing, and yelling that the bar is weak as fuck.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('TALKING SHIT', 'talking'), 'b3': ('CHICKEN WING', 'chicken'), 'c2': ('FALLS INTO A TABLE', 'falls'), 'd2': ('FUCK HIM UP', 'fuck'), 'e3': ('OTHER GUY STARTED IT', 'other'), 'f2': ('BAR IS WEAK', 'bar')}
HOLD = {'a2': 0.25, 'b1': 0.15, 'b2': 0.25, 'b3': 0.55, 'c1': 0.2, 'c2': 0.75, 'd2': 0.3, 'd3': 0.5, 'e1': 0.2, 'e2': 0.3, 'e3': 0.35, 'f1': 0.35, 'f2': 0.35, 'z': 1.7}
