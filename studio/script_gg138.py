# GG138, "The Same Song". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who takes the aux.
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg showed up uninvited to a house party,'),
 ('a2', D, 'and started pounding drinks on the coffee table.'),
 ('b1', H, "Everybody's looking at him."),
 ('b2', D, 'He finishes one, and starts yelling that the music is weak.'),
 ('c1', H, 'He walks over to the speaker, unplugs the phone,'),
 ('c2', D, 'and starts playing the same song on repeat.'),
 ('d1', H, 'Somebody asks him to stop.'),
 ('d2', D, 'Greg says, fuck that, this is the vibe,'),
 ('d3', H, 'and takes another shot.'),
 ('e1', H, 'The host walks up and tells him to leave.'),
 ('e2', D, 'Greg calls him a bitch, and keeps the song going.'),
 ('f1', H, 'They kick his ass out.'),
 ('f2', D, 'He leaves still yelling that the party was trash.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ('POUNDING DRINKS', 'pounding'), 'b2': ('MUSIC IS WEAK', 'music'), 'c2': ('SAME SONG', 'same'), 'd2': ('THIS IS THE VIBE', 'this'), 'e2': ('CALLS HIM A BITCH', 'calls'), 'f2': ('PARTY WAS TRASH', 'party')}
HOLD = {'a2': 0.3, 'b1': 0.45, 'b2': 0.35, 'c1': 0.35, 'c2': 1.0, 'd2': 0.35, 'd3': 0.45, 'e2': 0.6, 'f1': 0.4, 'f2': 0.4, 'z': 1.9}
