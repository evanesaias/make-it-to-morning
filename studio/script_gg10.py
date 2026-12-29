# GG10, "The Free Trial". Greg calls to cancel Dennis. A cheerful phone menu hears what it wants to hear. No narrator. {shown|spoken}, [.3] is a pause.
# Sent to: the friend who still pays for a free trial ("this is you trying to cancel that thing from 2019"). Quote: "To cancel Greg, say what." "What?"
# Three endings were written: (a) all the Dennises cry, he feels bad and takes one more month, (b) "To cancel Greg, say what." "What?" "Greg is canceled.", (c) Greg himself is sent to a stranger's door as a free trial.
# (b) won: the trap is one word long, everybody has said it to a phone, and a Dennis in the robe says "Hi, I'm Greg" with the words the others came in with. It runs back into "Thank you for loving Dennis!".
R, G, D, P, W = 'robot', 'greg', 'dennis', 'premium', 'gregw'
SAYS = {'what': ('wˈʌt', 'W AH T'), 'shit': ('ʃˈɪt', 'SH IH T'), 'bullshit': ('bˈʊlʃɪt', 'B UH L SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'asshole': ('ˈæshoʊl', 'AE S HH OW L'), 'greg': ('ɡɹˈɛɡ', 'G R EH G'), 'dennis': ('dˈɛnɪs', 'D EH N IH S')}
CAST = {R: ('af_bella', 1.13, 1.04), G: ('am_puck', 1.16, 1.02), D: ('am_michael', .98, .97), P: ('am_onyx', .98, .90), W: ('am_puck', .90, 1.02)}
LINES = [
 ('thank',  R, "Thank you for loving Dennis!"),
 ('cancel', G, "I want to cancel {f*cking|fucking} Dennis!"),
 ('eleven', R, "I heard, eleven more Dennis!"),
 ('hi',     D, "Hi. I'm Dennis."),
 ('no',     G, "No! No more!"),
 ('more',   R, "More! Great choice!"),
 ('trial',  G, "It was a free trial! For one damn week!"),
 ('keep',   R, "To keep Dennis, say yes. To keep two Dennis, say no."),
 ('noth',   R, "You said nothing! Enjoy Dennis Premium!"),
 ('hell',   G, "What the hell is Premium?"),
 ('watch',  P, "I don't watch you sleep."),
 ('holy',   G, "Holy {sh*t.|shit.}"),
 ('human',  G, "Give me a {g*ddamn|goddamn} human!"),
 ('conn',   R, "Connecting you to a human!"),
 ('this',   D, "This is Dennis."),
 ('press',  R, "Okay! To cancel Dennis, press one."),
 ('what',   R, "To cancel Greg, say, what."),
 ('wh',     W, "What?"),
 ('gone',   R, "Greg is canceled!"),
 ('bull',   G, "This is {bullsh*t!|bullshit!} That's my robe, {a**hole!|asshole!}"),
 ('end',    D, "Hi. I'm Greg."),
]
