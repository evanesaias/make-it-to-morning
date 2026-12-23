# Episode 1. {shown|spoken} where the caption differs from the voice. Every survival claim is sourced in facts_ep01.md
N, D, P = 'narrator', 'dispatcher', 'driver'
LINES = [
 ('hook',   N, "Your car dies in a blizzard. There's a light across the field. Do not walk to it."),
 ('call',   N, "It's {9:47|nine forty seven} at night. You call {911.|nine one one.}"),
 ('disp',   D, "We have your location. But nobody can reach you until the plow comes through, at sunrise."),
 ('title',  N, "Can you make it to morning?"),
 ('q1',     N, "First problem, the cold. Run the engine all night, or ten minutes an hour?"),
 ('a1',     N, "Ten minutes. Because the snow just buried your tailpipe, and carbon monoxide has no smell."),
 ('dig',    N, "So you dig the pipe out, crack a window, and only then, turn the key."),
 ('mid',    N, "Midnight. The light is still there. It almost looks closer. But in blowing snow, you get lost fast. And they're looking for a car, not for you."),
 ('q2',     N, "{3 AM.|Three a m.} You're so thirsty, and there's snow everywhere. Eat it, or melt it?"),
 ('a2',     N, "Melt it. Eating snow makes you colder."),
 ('ribbon', N, "You pull the red ribbon off a Christmas present, and tie it to the antenna. You keep your arms and legs moving. And you wait."),
 ('plow',   N, "{7:41.|Seven forty one.} Headlights. The plow driver says he only stopped because he saw the ribbon."),
 ('ask',    N, "So you ask him who lives out there, where the light is."),
 ('quiet',  N, "He goes quiet."),
 ('driver', P, "Nobody. That's the lake."),
 ('end',    N, "Then whose footprints are those, outside your window?"),
]
