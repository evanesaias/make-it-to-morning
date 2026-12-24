# Episode 15. A flashlight dies deep in a cave, and the echo is not quite right. No choice cards: the viewer counts the whistles. It is another lost caver, who thinks that HE is the echo. Then both stop laughing. {shown|spoken} where the caption differs from the voice, [.3] is a pause. Sources: facts_ep15.md
N, E, C = 'narrator', 'echo', 'caver'      # the echo and the caver are the same voice: once through the whole cave, once from three feet away
CAST = {'echo': ('af_kore', 1.0, 1.0), 'caver': ('af_kore', 1.0, 1.0)}
LINES = [
 ('hook',  N, "Your flashlight dies, deep in a cave. [.12] Do not answer the echo."),
 ('call',  N, "It's {8:17 PM.|eight seventeen PM.} You're alone, and you can't see your own hand. [.25] You think you can. But that's just your brain, making it up."),
 ('title', N, "Can you make it to morning?"),
 ('stay',  N, "Rule one. Do not feel your way out. Sit down, and stay put."),
 ('yell',  N, "So you yell. [.12] Hello? Is anybody there?"),
 ('e1',    E, "Hello? Is anybody there?"),
 ('just',  N, "Perfect. Just the echo. [.2] Nice voice, for a cave."),
 ('wh',    N, "Save your own voice. Use a whistle. Three blasts means, help."),
 ('four',  N, "You only blew three."),
 ('bag',   N, "By midnight, you're freezing. So you climb into a trash bag. Real cavers do that."),
 ('three', N, "At {3 AM,|three AM,} the echo says hello."),
 ('e2',    E, "Hello?"),
 ('didnt', N, "You didn't say anything."),
 ('quiet', N, "So you don't move. You don't breathe. You don't make a sound. [.35] And neither does the echo."),
 ('sun',   N, "{6:57.|Six fifty seven.} The sun comes up, and a little light falls through a crack in the rock. It hits your boots. [.5] Then it hits another pair of boots."),
 ('she',   C, "Wait. [.25] You're the echo?"),
 ('laugh', N, "You laugh so hard, the whole cave laughs with you. [.2] Then you stop. [.4] And she stops."),
 ('end',   N, "The echo doesn't."),
]
