# GG132, "The Milk". Evan's own script (Dec 29, 2026), his words, uncensored ("Make me uncensored ones for this scripts"). TEXT is the text he wants on the screen: key: (text, the word it comes with).
# Sent to: the friend who "isn't ready".
H, D = 'narrator', 'deep'
SAYS = {'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'fucked': ('fˈʌkt', 'F AH K T'), 'bullshit': ('bˈʊlʃˌɪt', 'B UH L SH IH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'motherfucker': ('mˈʌðɚfˌʌkɚ', 'M AH DH ER F AH K ER'), 'motherfuckers': ('mˈʌðɚfˌʌkɚz', 'M AH DH ER F AH K ER Z'), 'ass': ('ˈæs', 'AE S'), 'bitch': ('bˈɪtʃ', 'B IH CH'), 'pussy': ('pˈʊsi', 'P UH S IY'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), "i'ma": ('ˈaɪmə', 'AY M AH'), 'dapping': ('dˈæpɪŋ', 'D AE P IH NG'), 'shotgunning': ('ʃˈɑːtɡˌʌnɪŋ', 'SH AA T G AH N IH NG'), 'pregaming': ('pɹˈiːɡˌeɪmɪŋ', 'P R IY G EY M IH NG'), 'uninvited': ('ˌʌnɪnvˈaɪtɪd', 'AH N IH N V AY T IH D'), 'yo': ('jˈoʊ', 'Y OW'), 'seatbelt': ('sˈiːtbˌɛlt', 'S IY T B EH L T'), 'unplugs': ('ʌnplˈʌɡz', 'AH N P L AH G Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('a1', H, 'Greg was fucking this girl for a few months,'),
 ('a2', D, "and the whole time he was telling her he wasn't ready for any of this bullshit."),
 ('b1', H, 'She kept pushing like a dumbass.'),
 ('b2', D, 'He kept saying they should just keep it casual,'),
 ('b3', H, "and stop acting like it's a real fucking relationship."),
 ('c1', H, "One night she tells him she's pregnant."),
 ('c2', H, 'He stares at her for a second, and says,'),
 ('c3', D, 'we should probably get some fucking milk.'),
 ('d1', H, "She asks if he's coming back."),
 ('d2', D, "He says, yeah, I'm just grabbing milk real quick, chill the fuck out."),
 ('e1', H, 'He walks out, gets in the car,'),
 ('e2', D, 'and starts driving like a piece of shit.'),
 ('f1', H, 'Two hours later she texts him.'),
 ('f2', D, 'He replies, traffic,'),
 ('f3', H, 'and turns his phone the fuck off.'),
 ('g1', H, "It's been six years."),
 ('g2', D, 'She and the kid never saw his ass again.'),
 ('z', D, 'Good thinking, genius.'),
]
TEXT = {'a2': ("WASN'T READY", 'ready'), 'b2': ('KEEP IT CASUAL', 'casual'), 'c3': ('GET SOME MILK', 'milk'), 'd2': ('GRABBING MILK', 'milk'), 'e2': ('STARTS DRIVING', 'driving'), 'f3': ('PHONE OFF', 'off'), 'g2': ('NEVER SAW HIM AGAIN', 'again')}
HOLD = {'a2': 0.15, 'c2': 0.55, 'c3': 0.35, 'd2': 0.15, 'e2': 0.35, 'f3': 0.2, 'g2': 0.35, 'z': 1.7}
