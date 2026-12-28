# GG12, "The Sick Day". One friend tells it with a straight face (Evan's model, Dec 28, 2026): H fast and high, D slow and deep on the punch lines.
# He calls in sick, says one wrong thing on the phone, and walks into his own funeral. {shown|spoken}, [.3] is a pause.
H, D = 'narrator', 'deep'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'asshole': ('ˈæshoʊl', 'AE S HH OW L'), 'ass': ('ˈæs', 'AE S'), 'linda': ('lˈɪndə', 'L IH N D AH'), 'pissed': ('pˈɪst', 'P IH S T')}
CAST = {H: ('am_puck', 1.20, 1.13), D: ('am_puck', 1.12, .80)}
LINES = [
 ('call',   H, "So you don't feel like working, so you call in sick."),
 ('cough',  D, "You cough once."),
 ('bad',    H, "And your boss goes, damn, that sounds bad. And you go,"),
 ('bad2',   D, "yeah. It's bad."),
 ('soup',   H, "Ten minutes later, there's soup at your door."),
 ('soup2',  D, "Eleven soups."),
 ('card',   H, "Then there's a card. The whole office signed it. And Linda from accounting wrote,"),
 ('card2',  D, "I never liked your {a**.|ass.} [.12] But damn."),
 ('long',   H, "Then your boss calls again, he's real quiet, and he goes, how long do you have? And you think he means off work,"),
 ('long2',  D, "so you say, two weeks."),
 ('staple', H, "And you hear a stapler hit the floor."),
 ('walk',   H, "Two weeks later you walk back in, with a coffee, feeling {f*cking|fucking} great,"),
 ('walk2',  D, "and it's your funeral."),
 ('room',   H, "In the {g*ddamn|goddamn} break room. There's flowers, there's a photo, and it's the one from your badge."),
 ('room2',  D, "You look like {sh*t.|shit.}"),
 ('sit',    H, "So you panic, and you sit down in the last row. And the guy next to you goes, did you know him?"),
 ('sit2',   D, "And you go, not really."),
 ('sand',   H, "And he goes, me neither, I'm here for the sandwiches."),
 ('boss',   H, "Then your boss gets up, he's crying, and he goes, he was the best worker we ever had."),
 ('boss2',  D, "He was only sick once."),
 ('words',  H, "Then he asks, who wants to say a few words?"),
 ('words2', D, "Nobody. [.25] Not one {a**hole.|asshole.}"),
 ('speech', H, "So now you're {p*ssed,|pissed,} and you get up there yourself, and you talk for forty minutes."),
 ('speech2', D, "You called him handsome. [.2] Four times."),
 ('cry',    H, "Linda's on the floor. The sandwich guy is crying into his sandwich."),
 ('job',    H, "And your boss grabs your hand, looks you dead in the eyes, and goes, listen, we just had a job open up."),
 ('job2',   D, "And it pays double what that dumb {a**hole|asshole} was making."),
]
