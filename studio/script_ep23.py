# Episode 23. A hotel fire on the ninth floor, and an elevator that wants him. It waits on every floor with something nicer, he takes the stairs, and the next night, in the woods, it dings again. {shown|spoken} where the caption differs from the voice, [.3] is a pause. Sources: facts_ep23.md
N, E = 'narrator', 'lift'
CAST = {'narrator': ('am_michael', 1.12, 1.0), 'lift': ('bf_isabella', .92, 1.0), 'lift2': ('bf_isabella', .92, 1.0)}      # lift2: the same elevator, a night later
LILT = {'lift': (1.45, .52), 'lift2': (1.55, .52, 1.20, .90)}      # it asks, politely, and the second time it takes its time
LINES = [
 ('hook',  N, "Your hotel is on fire, and the elevator is already waiting. [.12] Do not get in."),
 ('call',  N, "It's {2:14 AM,|two fourteen AM,} on the ninth floor. You take your key, in case you have to come back, and you stay low."),
 ('count', N, "The stairs are six doors down. You counted when you checked in."),
 ('e1',    E, "Going down?"),
 ('no',    N, "No. In a fire, an elevator can stop on the exact floor that's burning."),
 ('title', N, "Can you make it to morning?"),
 ('f8',    N, "Eight. [.62] It's already there. With your suitcase. [.2] Leave it."),
 ('f7',    N, "Seven. [.62] Waffles. [.3] Keep walking."),
 ('f6',    N, "Six. Firefighters. Stay on the right, so they can get past."),
 ('f5',    N, "Five. [.62] A puppy. [.4] Now that's just mean."),
 ('f4',    N, "Four. [.62] It's your mom. [.6] Nice try. Your mom would take the stairs."),
 ('f3',    N, "Three. The lights go out."),
 ('f2',    N, "Two. [.75] No ding. [.3] That's worse."),
 ('f1',    N, "One. There are two exits. One is ice cold. The other one is warm, and it smells like waffles."),
 ('ans',   N, "Take the cold one. In a fire, you never open a warm door."),
 ('out',   N, "You're out. And you don't go back in. Not even for waffles."),
 ('sun',   N, "{7:20.|Seven twenty.} The sun comes up. You made it."),
 ('woods', N, "The next night, you sleep in the woods. No floors. No buttons. Nothing but trees."),
 ('end',   'lift2', "Going down?"),
]
