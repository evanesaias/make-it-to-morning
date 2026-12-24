# Episode 16. A New Year's firework that does not go off, and a narrator who gives very good advice about it. He is the firework: every rule is also a request. It never took off because it is afraid of heights. {shown|spoken} where the caption differs from the voice, [.3] is a pause. Sources: facts_ep16.md
N, K, R = 'narrator', 'kyle', 'rocket'      # the rocket is the narrator's own voice, heard through cardboard
CAST = {'kyle': ('am_liam', .96, 1.05), 'rocket': ('am_michael', 1.02, 1.0)}
SAYS = {'sparkler': ('spˈɑːɹklɚ', 'S P AA R K L ER')}
LINES = [
 ('hook',  N, "Your New Year's firework does not go off. [.12] Do not light it again."),
 ('call',  N, "It's midnight. Everybody's staring at it. And Kyle has a lighter. [.12] Take the lighter away from Kyle."),
 ('rules', N, "Don't pick it up. Don't shake it. And never put your face over it. [.2] Especially after onion dip."),
 ('back',  N, "Now back up. [.4] More. [.4] More. [.4] Thank you."),
 ('title', N, "Can we make it to morning?"),
 ('label', N, "The label says, to the moon. [.2] That's {239,000|two hundred and thirty nine thousand} miles. [.3] Straight up."),
 ('wait',  N, "So. Wait {20|twenty} minutes. And nobody touches it. [.3] Nobody, Kyle."),
 ('spark', N, "That's a sparkler. It can hit {2,000|two thousand} degrees. [.1] Kyle, no."),
 ('buck',  N, "{12:20.|Twelve twenty.} Get a bucket of water, and a shovel. And lower it in, gently. [.3] Gently!"),
 ('soak',  N, "It has to soak all night. [.35] In January?"),
 ('torch', N, "At {1 AM,|one AM,} Kyle comes back with a blowtorch. [.2] We don't like Kyle."),
 ('two',   N, "At {2 AM,|two AM,} you put a blanket around the bucket. [.35] That's really nice of you."),
 ('three', N, "At {3 AM,|three AM,} the bucket sneezes. [1.2] Excuse me."),
 ('sleep', N, "It's just a firework. [.25] Go back to sleep."),
 ('sun',   N, "{8:14.|Eight fourteen.} The sun comes up. We made it!"),
 ('ask',   K, "So. [.15] Can we light it now?"),
 ('end',   R, "Please don't. [.45] I'm afraid of heights."),
]
