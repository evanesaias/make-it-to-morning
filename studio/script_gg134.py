# GG134, "One in the Morning". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who still knocks at 1 a.m..
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg was high as fuck,'),
 ('a2', H, "so he showed up at his baby mama's house at {1|one} {a.m.|a m}"),
 ('a3', D, 'asking for gas money and a plate.'),
 ('b1', H, 'She opens the door and says,'),
 ('b2', D, 'what the fuck do you want.'),
 ('b3', H, 'He says he just needs a little gas money, and something to eat.'),
 ('c1', D, 'She tells him no.'),
 ('c2', H, "He starts arguing that it's the least she can do,"),
 ('c3', D, 'since he helped make the kid.'),
 ('d1', H, 'She shuts the door.'),
 ('d2', H, 'He knocks again, and yells through it that she still owes him'),
 ('d3', D, 'for the last time he bought chicken.'),
 ('e1', H, "She doesn't open it."),
 ('e2', D, 'He stands on the porch for ten minutes talking shit,'),
 ('e3', H, 'then leaves with nothing.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('1 A.M.', '1'), 'b3': ('GAS MONEY', 'gas'), 'c3': ('HELPED MAKE THE KID', 'helped'), 'd2': ('STILL OWES HIM', 'still'), 'e3': ('LEAVES WITH NOTHING', 'nothing')}
HOLD = {'a3': 0.3, 'b2': 0.35, 'c1': 0.35, 'c3': 0.4, 'd1': 0.35, 'd3': 0.3, 'e2': 0.45, 'e3': 0.3, 'z': 1.7}
