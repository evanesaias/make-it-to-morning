# GG09, "Unexpected Item", total chaos, told over the store loudspeaker: no narrator, only Kyle at his microphone (P), the self-checkout (M), Gladys (G) and a man with a shopping cart (S). {shown|spoken}, [.3] is a pause.
# Second version (Evan, Dec 28, 2026: craziest picture first, 45 seconds at most). It opens in the middle of the sale, then Kyle says how it came to that; the last line runs back into the first.
# He wants one banana. He leans on the scale, and the machine scans him.
# Three endings were written: (a) Kyle comes down to help, leans on the scale himself, and Greg has the microphone, (b) the banana buys Greg, (c) Gladys brings back the banana too.
# (a) won: the man who sold him gets sold, and his own first words run into the start again.
P, K, M, G, S, E, F = 'pa', 'kyle', 'machine', 'gladys', 'stock', 'greg', 'gregpa'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'assholes': ('ˈæshoʊlz', 'AE S HH OW L Z'), 'dumbass': ('dˈʌmˌæs', 'D AH M AE S'), 'fuck': ('fˈʌk', 'F AH K'), 'greg': ('ɡɹˈɛɡ', 'G R EH G'), 'gladys': ('ɡlˈædɪs', 'G L AE D IH S'), 'kyle': ('kˈaɪl', 'K AY L')}
CAST = {P: ('am_liam', 1.10, 1.0), K: ('am_liam', 1.10, 1.0), M: ('bf_emma+af_heart', 1.0, 1.0), G: ('bf_isabella+af_kore', 1.08, 1.08), S: ('am_fenrir', 1.08, 1.05), E: ('am_puck', 1.02, 1.07), F: ('am_puck', .98, 1.0)}
LINES = [
 ('down',  P, "Ma'am! Put him the {f*ck|fuck} down! One Greg per family!"),
 ('att',   P, "Okay, so. [.1] Some {dumba**|dumbass} leaned on register four."),
 ('rem',   M, "Please remove, the {f*cking|fucking} item."),
 ('she',   P, "Sir. [.2] She means you."),
 ('scan',  M, "Greg. [.2] Four ninety nine."),
 ('clear', S, "He's on clearance!"),
 ('coup',  G, "I have a coupon, {a**holes!|assholes!}"),
 ('sold',  P, "Sold. To Gladys. [.15] God help him."),
 ('back',  P, "Attention, shoppers. Gladys, is back."),
 ('broke', G, "He's broken! He won't shut up, about a {g*ddamn|goddamn} banana!"),
 ('come',  P, "Ma'am. [.15] They all come like that."),
 ('want',  E, "I just want, one banana."),
 ('help',  P, "Oh my god. I'm coming down there."),
 ('hard',  K, "It's a banana. How {f*cking|fucking} hard can it be?"),
 ('kyle',  M, "Kyle. [.3] Ninety nine cents."),
 ('oh',    K, "Oh, {sh*t.|shit.}"),
 ('end',   F, "Attention, shoppers."),
]
