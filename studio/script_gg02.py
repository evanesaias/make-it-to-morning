# GG02, "The Chirp". A smoke alarm interrupts the narrator every time he thinks it is over. No "unfortunately": the chirp does that job. {shown|spoken}, [.3] is a pause.
# Three endings were written: (a) it was in the pocket of his robe all along, (b) it was a small bird that had learned the sound, (c) the whole street has taken its houses down and it was the dog's.
# (a) won: one sees him put it there in the ninth second, the pocket blinks red with every chirp, and it is his own fault.
N = 'narrator'
SAYS = {'shit': ('ʃˈɪt', 'SH IH T'), 'goddamn': ('ɡˌɑːddˈæm', 'G AA D AE M'), 'fucking': ('fˈʌkɪŋ', 'F AH K IH NG')}
CAST = {N: ('am_puck', 1.16, 1.0)}
LINES = [
 ('hook',  N, "That's your smoke alarm. It's {3 AM,|three a m,} and it does that every forty seconds."),
 ('bat',   N, "So you give it a new battery."),
 ('new',   N, "Fine. [.1] You take the little {sh*t|shit} down, and you put up a new one."),
 ('ceil',  N, "Okay. So it's in the ceiling."),
 ('fire',  N, "You call the fire department. Four grown men stand in your bedroom, and listen, for {thirty-nine|thirty nine} seconds."),
 ('none',  N, "Nothing."),
 ('pers',  N, "Now it's personal. By noon, you have no ceiling. By Tuesday, you have no walls."),
 ('house', N, "By Friday, you have no {g*ddamn|goddamn} house."),
 ('ins',   N, "The insurance man asks if there was a fire. [.2] There was no fire. [.15] There was a beep."),
 ('des',   N, "So you move to the desert, two hundred miles from the nearest {nine-volt|nine volt} battery."),
 ('happy', N, "And for {thirty-nine|thirty nine} seconds, you are the happiest man alive."),
 ('end',   N, "Check your {f*cking|fucking} pocket."),
]
