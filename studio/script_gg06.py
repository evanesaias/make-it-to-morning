# GG06, "The Password". A conversation in one kitchen, in real time: the bank asks, he types, and somebody reads along. {shown|spoken}, [.3] is a pause.
# Three endings were written: (a) the cat calls Kevin, and he is still wet, (b) the bank asks the cat instead and she gets the account, (c) the cat changes the password and he is back at "too weak".
# (a) won: the secret from the middle walks in through the door, it has been behind him since the first second, and nobody has to explain anything.
N, B = 'narrator', 'bank'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG')}
CAST = {N: ('am_puck', 1.16, 1.0), B: ('af_sarah', 1.08, 1.0)}
LINES = [
 ('weak',  B, "Your password is too weak."),
 ('cap',   N, "So you add a capital, and a number."),
 ('feel',  B, "Still weak. [.18] Add a feeling."),
 ('fine',  N, "Okay, fine. You add a feeling."),
 ('honey', B, "Oh, honey. [.25] Add a secret."),
 ('boat',  N, "So you type in what you did to your brother Kevin's boat, in {2009.|two thousand nine.}"),
 ('holy',  B, "Holy {sh*t.|shit.}"),
 ('strong', B, "Strong password."),
 ('quest', B, "Security question. Who is your favorite pet?"),
 ('easy',  N, "Easy. You have one cat. Her name is Diane, and she's right behind you."),
 ('wrong', B, "Diane is incorrect."),
 ('rem',   N, "Then you remember. You set this up last spring, and you were mad at her. [.2] It's Biscuit. [.12] Biscuit is the neighbor's {g*ddamn|goddamn} dog."),
 ('quiet', N, "So you type it very, very quietly."),
 ('corr',  B, "Biscuit is correct!"),
 ('turn',  N, "You don't turn around. [.3] She's been standing there the whole {f*cking|fucking} time. She saw the feeling. [.1] She saw the boat."),
 ('phone', N, "She picks up the phone."),
 ('end',   N, "Nine minutes later, there's a knock at the door. [.2] It's Kevin. [.8] He's still wet."),
]
