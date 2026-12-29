# GG137, "The Frat Party". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who peaks at the pregame.
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg showed up to a frat party,'),
 ('a2', D, 'and started chugging in the kitchen like it was normal.'),
 ('b1', H, "Everybody's looking at him."),
 ('b2', D, 'He starts yelling chug,'),
 ('b3', H, "and trying to get people to shotgun beers while he's still holding his cup."),
 ('c1', H, "Some dude asks what the fuck he's doing."),
 ('c2', D, "Greg says, I'm just getting fucked up, bro,"),
 ('c3', H, 'and offers him a drink.'),
 ('d1', H, 'The guy says no.'),
 ('d2', D, 'Greg calls him a pussy,'),
 ('d3', H, 'and starts shotgunning another one on the counter.'),
 ('e1', H, 'Security shows up.'),
 ('e2', H, 'Greg tries to hide the cups,'),
 ('e3', D, 'and says he was just pregaming.'),
 ('f1', H, 'They kick his ass out.'),
 ('f2', D, 'He leaves still holding the cup, and yelling that the party was weak.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('CHUGGING', 'chugging'), 'b2': ('CHUG', 'chug'), 'c2': ('GETTING FUCKED UP', 'getting'), 'd2': ('CALLS HIM A PUSSY', 'calls'), 'e3': ('JUST PREGAMING', 'just'), 'f2': ('PARTY WAS WEAK', 'party')}
HOLD = {'a2': 0.25, 'b1': 0.4, 'b2': 0.4, 'c2': 0.2, 'c3': 0.2, 'd1': 0.25, 'd2': 0.35, 'd3': 0.35, 'e2': 0.4, 'e3': 0.4, 'f1': 0.35, 'f2': 0.3, 'z': 1.7}
