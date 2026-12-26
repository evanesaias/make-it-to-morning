# Episode 25. Two tornadoes side by side at 1:52 AM, and one only sees them when the lightning does. He does what one does: lowest floor, smallest room, helmet. One comes down on the left of the house, one on the right, and the house is fine. At sunrise there are two circles in the field. "That wasn't two tornadoes. That was one step." The moon has been over the house in every picture. {shown|spoken} where the caption differs from the voice, [.3] is a pause. Sources: facts_ep25.md
N = 'narrator'
CAST = {'narrator': ('am_michael', 1.10, 1.0), 'ask': ('am_michael', 1.06, 1.0), 'slow': ('am_michael', .98, 1.0)}      # the same man: hopeful, and very quiet at the end
LILT = {'ask': (1.38, .50)}
LINES = [
 ('hook',  N, "There are two tornadoes outside your house, side by side. [.12] Do not look up."),
 ('call',  N, "It's {1:52 AM,|one fifty two AM,} and the siren is going. Tornadoes are deadlier at night, because nobody sees them coming. You only see these two, when the lightning does."),
 ('title', N, "Can you make it to morning?"),
 ('left',  N, "Flash. [.3] They're not moving left. [.2] Flash. [.3] They're not moving right."),
 ('good',  'ask', "That's good, right?"),
 ('no',    N, "No. If a tornado doesn't seem to move, it may be coming straight at you."),
 ('room',  N, "So get away from that window. Lowest floor. Smallest room. Helmet on. Cover your neck."),
 ('train', N, "It sounds like a freight train. [.3] One comes down on your left. [.7] One comes down on your right. [.7] And your house is fine."),
 ('light', N, "Then, moonlight comes in. It goes from window to window. [.3] Moonlight doesn't do that."),
 ('siren', N, "The siren stops. That's not the all clear. So you stay right there."),
 ('sun',   N, "{6:52.|Six fifty two.} The sun comes up. Every house on the street is still here. [.1] But there are two perfect circles in the field. One on each side of your house."),
 ('one',   'slow', "That wasn't two tornadoes. [.5] That was one step."),
 ('end',   'slow', "So you look up. [.5] And the moon looks down."),
]
