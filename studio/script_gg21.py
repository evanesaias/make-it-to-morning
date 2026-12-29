# GG21, "The Lunch". Somebody steals his lunch, so he hides on the buffet as a salad. {shown|spoken}, [.3] is a pause.
# Sent to: the one at work who heats up fish. Everything before the janitor is true for both stories: the notes are from somebody who wants to help him.
# Three endings were written: (1) he is the thief himself, asleep (too well known), (2) he gets fired as expired food, (3) this one: the turkey, and Linda with sauce on her face.
H, D, U, N = 'narrator', 'deep', 'gus', 'linda'
SAYS = {'why': ('wˈaɪ', 'W AY'), 'asshole': ('ˈæshoʊl', 'AE S HH OW L'), "asshole's": ('ˈæshoʊlz', 'AE S HH OW L Z'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'fuck': ('fˈʌk', 'F AH K'), 'shit': ('ʃˈɪt', 'SH IH T'), 'gus': ('ɡˈʌs', 'G AH S'), 'lasagna': ('ləzˈɑːnjə', 'L AH Z AA N Y AH'), "lasagna's": ('ləzˈɑːnjəz', 'L AH Z AA N Y AH Z')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80), U: ('am_onyx', 1.10, .92), N: ('af_nicole', 1.10, 1.0)}
LINES = [
 ('salad',  H, "So you've been a salad for three days,"),
 ('thief',  D, "because some [.05] {a**hole|asshole} keeps stealing your lunch."),
 ('name',   H, "First, you put your name on it. [.12] Gone. There's just a note."),
 ('note',   D, "Greg. [.2] Why?"),
 ('sauce',  H, "So you make tuna, with a hot sauce that's illegal in nine states. [.1] Gone."),
 ('note2',  D, "Get {f*cking|fucking} help."),
 ('now',    H, "So now you're a {g*ddamn|goddamn} salad. Linda from payroll walks up, eats a crouton off your head, and goes,"),
 ('linda',  N, "Morning, Greg."),
 ('care',   D, "Nobody gives a {sh*t.|shit.}"),
 ('night',  H, "{3 AM.|Three a m.} There's ranch in your ear. And the door opens."),
 ('gus',    D, "It's [.06] Gus. The janitor."),
 ('trash',  H, "He picks up your lunch with tongs, and puts it in the trash."),
 ('two',    U, "I've been saving this {a**hole's|asshole's} life, for two {f*cking|fucking} years."),
 ('las',    H, "And he leaves you a homemade lasagna."),
 ('cry',    D, "You cry right into your own lettuce."),
 ('next',   H, "Next morning, the lasagna's gone."),
 ('hole',   D, "Some [.06] {a**hole.|asshole.}"),
 ('again',  H, "So you're a salad again. And the turkey next to you goes,"),
 ('scoot',  U, "Scoot the {f*ck|fuck} over."),
 ('end',    N, "Morning, Greg. [.45] Morning, Gus."),
]
