# GG11, "The Spider". The spider tells it. He says about Greg what people say about spiders. H fast, D slow and deep on the punch lines (Evan's model), Donna yells. {shown|spoken}, [.3] is a pause.
# Three endings were written: (a) next morning there are two of them, burn the house down, (b) Greg leaves a one-star review, (c) somebody puts an even bigger glass over Frank.
# (a) won: it is what everybody says about spiders, and "two of them" runs back into "there's a man in my apartment".
H, D, W, X, K = 'narrator', 'deep', 'donna', 'guy', 'kids'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'ass': ('ˈæs', 'AE S'), 'greg': ('ɡɹˈɛɡ', 'G R EH G'), 'donna': ('dˈɑːnə', 'D AA N AH')}
CAST = {H: ('am_puck', 1.20, .97), D: ('am_puck', 1.12, .80), W: ('af_bella+af_kore', 1.12, 1.10), X: ('am_michael', 1.02, .96), K: ('af_kore', 1.0, 1.38)}
LINES = [
 ('man',    H, "So there's a man in my apartment."),
 ('man2',   D, "I don't know how he got in. [.15] Probably the drain."),
 ('kill',   W, "Kill it, Frank! Kill the {f*cking|fucking} thing!"),
 ('calm',   H, "And I'm like, Donna, honey,"),
 ('calm2',  D, "he's more scared of you, than you are of him."),
 ('good',   H, "Plus, he eats all the pizza."),
 ('good2',  D, "You want pizza everywhere?"),
 ('stay',   H, "So I let him stay. And I'm nice about it. I come down every morning, and I go,"),
 ('stay2',  D, "morning, Greg."),
 ('day',    D, "Every {g*ddamn|goddamn} day."),
 ('web',    H, "Then I make us a nice curtain. Nine hours, that took me. And he walks right through it,"),
 ('web2',   D, "with his whole {a**|ass} face."),
 ('kar',    H, "And then he starts doing karate."),
 ('kar2',   D, "At nobody."),
 ('guy',    H, "Tuesday, he calls a guy. With a tank. And the guy looks at me, looks at the lease, and he goes,"),
 ('guy2',   X, "Sir. [.25] It's his {g*ddamn|goddamn} apartment."),
 ('kids',   H, "And then the kids come home from school."),
 ('kids2',  D, "All four hundred."),
 ('hi',     K, "Hi, Greg!"),
 ('him',    W, "It's him or me, Frank!"),
 ('glass',  H, "So I get the glass. I put it over him, I slide a piece of paper under his dumb {a**,|ass,} and I carry him outside."),
 ('glass2', D, "Because I'm not a {f*cking|fucking} monster."),
 ('next',   H, "Next morning, I pull back the shower curtain, and holy {sh*t,|shit,}"),
 ('next2',  D, "there's two of them."),
 ('burn',   W, "Burn it down, Frank! Burn the whole {f*cking|fucking} house down!"),
]
