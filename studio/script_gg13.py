# GG13, "The Yawn". One yawn on a bus and the news cannot stay awake. A live emergency broadcast that dares you not to yawn. {shown|spoken}, [.3] is a pause.
# Sent to: anybody, as a dare ("bet you yawn before the end"). Quote: "You're doing it right now, aren't you, asshole."
# Three endings were written: (a) the whole world sleeps, and the man who did it lies awake at 3 AM, (b) they arrest him and the handcuffs yawn, (c) the anchor wins and then sees himself on the monitor.
# (a) won: everybody has been that man at 3 AM, and when his yawn finally comes it is the first picture again.
A, C, S, G = 'anchor', 'carol', 'prof', 'greg'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'goddammit': ('ɡˌɑːddˈæmɪt', 'G AA D AE M IH T'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG'), 'asshole': ('ˈæshoʊl', 'AE S HH OW L')}
CAST = {A: ('am_fenrir', 1.16, 1.0), C: ('af_sarah', 1.10, 1.02), S: ('bm_george', 1.12, .98), G: ('am_puck', 1.02, 1.0)}
LINES = [
 ('look',   A, "Do not look at this man!"),
 ('bus',    A, "Greg yawned, on a bus! Now the whole {f*cking|fucking} bus is asleep!"),
 ('live',   A, "Carol is live! Carol!"),
 ('carol',  C, "Thanks, Chuck. I feel totally fine."),
 ('oh',     C, "Oh, {sh*t.|shit.}"),
 ('lost',   A, "We lost Carol!"),
 ('prof',   S, "If you see it, you yawn. If you hear it, you yawn. If you even think about it,"),
 ('damn',   S, "{g*ddammit.|goddammit.}"),
 ('cows',   A, "The cows are down! The bridge is down! The volcano!"),
 ('good',   A, "Okay, that one's good."),
 ('not',    A, "I will not yawn! I am a {g*ddamn|goddamn} professional!"),
 ('you',    A, "You're doing it right now. [.25] Aren't you, {a**hole.|asshole.}"),
 ('son',    A, "Son of a,"),
 ('sleep',  G, "Well, now I can't {f*cking|fucking} sleep."),
]
