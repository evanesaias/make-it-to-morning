# GG120, "Forty Floors", as chaos: a whodunit in an elevator. Everything the others yell is about the buttons. He thinks it is about something else.
# {shown|spoken}, [.3] is a pause. The baby did it: he wants a lawyer in the middle, and he has the last look.
# Three endings were written: (a) he confesses to the wrong crime with 38 stops to go, (b) the old lady takes the blame and is carried out as a hero, (c) the detective did it.
# (a) won: every line before it means something else the second time.
N, M, D, O, G, E = 'narrator', 'man', 'cop', 'lady', 'greg', 'lift'
SAYS = {'lawyer': ('lˈɔɪɚ', 'L OY ER'), 'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fuck': ('fˈʌk', 'F AH K'), 'asshole': ('ˈæshoʊl', 'AE S HH OW L'), 'assholes': ('ˈæshoʊlz', 'AE S HH OW L Z'), 'farted': ('fˈɑːɹɾᵻd', 'F AA R T IH D')}
CAST = {N: ('am_puck', 1.22, 1.0), M: ('am_fenrir', 1.08, 1.05), D: ('am_onyx', 1.10, .94), O: ('af_kore+bf_emma', 1.08, 1.10), G: ('am_puck', 1.06, 1.07), E: ('af_nicole+af_heart', .98, 1.0)}
LINES = [
 ('one',   N, "You let out one tiny fart, in a packed elevator."),
 ('who',   M, "Who the {f*ck|fuck} did that?!"),
 ('fall',  N, "Holy {sh*t.|shit.} A detective falls through the ceiling."),
 ('sick',  D, "Nobody moves! One of you {a**holes|assholes} did this!"),
 ('dog',   N, "He brought a dog. The dog is sniffing everybody's fingers."),
 ('old',   O, "I'm ninety one! I don't have time for this {sh*t!|shit!}"),
 ('baby',  N, "The plant passes out. The baby wants a lawyer."),
 ('meet',  M, "I had a meeting! On nine!"),
 ('look',  N, "Now he's looking right at you. You're cooked. So you crack."),
 ('conf',  G, "Okay! It was me! I farted!"),
 ('butt',  D, "Somebody pressed, all the {g*ddamn|goddamn} buttons."),
 ('you',   M, "You farted?!"),
 ('floor', E, "Floor two. [.95] Thirty eight to go, {a**hole.|asshole.}"),
]
