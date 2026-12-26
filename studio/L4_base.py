"""Long 4: zombie week in Lower Pickle. Five nights with the government's real zombie rules, a hundred zombies, one drum.
Timeline and the things that pictures and sound (audio_L4.py) both read: the drum, everybody's steps, the feet in the dark, the humming, who is together, how much of him is human."""
import sys
import widescreen
from picklecards import *
from longform import *
from pickleprops import tag3
class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x=CX): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0

CARD = 1.50      # how long a chapter card stands before its line starts
PLAN = [('h1', .45, 0.12), ('h2', .10, 0.3), ('h3', .12, 0.41), ('title', .30, 1.45),
        ('n1a', CARD, 0.37), ('n1b', .10, 0.37), ('n1c', .10, 0.51), ('n1d', .10, 0.69), ('n1e', .10, 0.83), ('n1f', .10, 5.75), ('n1g', .12, 0.69), ('n1h', .15, 0.55), ('n1i', .15, 4.7),
        ('n2a', CARD, 0.41), ('n2b', .10, 0.46), ('n2c', .15, 0.87), ('n2d', .15, 0.55), ('n2e', .10, 0.28), ('z1', .15, 0.97), ('n2f', .15, 0.6), ('n2g', .10, 0.37), ('n2h', .10, 0.41), ('n2i', .15, 0.78), ('n2j', .20, 1.9),
        ('n3a', CARD, 0.46), ('n3b', .15, 0.69), ('n3c', .10, 0.46), ('n3d', .10, 1.43), ('n3e', .15, 0.55), ('n3f', .15, 1.01), ('n3g', .20, 0.51), ('n3h', .10, 0.37), ('n3i', .15, 0.92),
        ('n4a', CARD, 0.37), ('n4b', .10, 0.46), ('n4c', .10, 0.92), ('n4d', .15, 0.41), ('n4e', .10, 0.74), ('n4f', .15, 0.51), ('r1', .30, 0.3), ('n4g', .20, 0.78), ('n4h', .10, 0.41), ('n4i', .15, 0.55), ('n4j', .20, 0.55), ('n4k', .15, 0.46), ('n4l', .15, 0.46), ('n4m', .25, 2.3), ('n4n', .10, 1.6),
        ('n5a', CARD, 0.37), ('n5b', .15, 1.33), ('n5c', .10, 0.69), ('n5d', .15, 0.74), ('n5e', .10, 0.51), ('n5f', .20, 3.3), ('n5g', .10, 1.2), ('n5h', .15, 0.51), ('n5i', .15, 0.64), ('n5j', .20, 0.97), ('n5k', .20, 0.83), ('n5l', .20, 0.92), ('n5m', .15, 0.69), ('n5n', .15, 1.06), ('n5o', .20, 1.01), ('n5p', .15, 2.4), ('n5q', .10, 1.56), ('n5r', .15, 1.01), ('n5s', .20, 5.2),
        ('n6a', .30, 0.74), ('d1', .25, 0.35), ('n6b', .15, 7.4), ('n6c', .20, 0.46), ('d2', .25, 0.41), ('n6d', .25, 1.93), ('n6e', .35, 0.41), ('g1', .25, 0.78), ('n6f', .15, 1.2), ('n6g', .15, 0.87), ('n6h', .10, 1.2), ('n6i', .30, 1.06), ('n6j', .35, 7.0)]
SAY.update(hush=SUN, radio=rgb('9FF0D8'), doctor=rgb('9CC8FF'), gary=rgb('A8E08A'), zgary=rgb('A8E08A'))
L, TOTAL = timeline('L4', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {n: S0(k) - CARD for n, k in enumerate(('n1a', 'n2a', 'n3a', 'n4a', 'n5a'), 1)}   # when each chapter card comes up
CH = recut(caption_chunks(L), dict(h1={13: 11}, n2a={7: 6}, n2b={5: 4, 22: 21}, n2e={6: None}, n3a={7: 6}, n3c={5: 4}, n3h={27: None}, n4c={1: None}, n4e={5: None}, n4h={5: 4}, n4l={9: 7}, n5c={6: 3}, n5h={13: None, 28: 26}, n5k={17: 15}))

# ---------------- what pictures and sound share ----------------
T_BLACKOUT = Z('n1e', 17) + .30      # the power goes, right before "It's electric"
HUM = .40                            # one beat of the birthday song when he hums it
H0 = S1('n1f') + .25; H1 = H0 + 5.6 * HUM + .42
HUM1 = [(H0 + b * HUM, d * HUM, m) for b, d, m in ((0, .75, 67), (.75, .25, 67), (1, 1, 69), (2, 1, 67), (3, 1, 72), (4, 1.6, 71))]      # (when, how long, note): him
HUM2 = [(H1 + b * .47, d * .47, m) for b, d, m in ((0, .75, 67), (.75, .25, 67), (1, 1, 69), (2, 1, 67), (3, 1, 74), (4, 1.9, 72))]     # and somebody outside
T_19 = [A('n2c', 3) + .25, S1('n2c') + .42]                        # his toe goes over the line, and back
T_TRIKE = S1('n3d') + .16
T_HAND = Z('n3g', 6) + .55
T_BOOM = S1('n4m') + .62
T_BITE = S1('n5b') + .10
T_DRUM = S1('n5f') + .55
def _hits():
    """Every stroke of the big drum in the parade. Two steps to a stroke. (when, how hard)"""
    tempo = [(T_DRUM, 58), (S0('n5g'), 66), (S1('n5g'), 84), (S0('n5h') + 1.5, 94), (S0('n5j'), 94), (A('n5j', 8), 88), (A('n5j', 14), 82), (S1('n5j'), 78), (S0('n5m'), 74), (S0('n5n'), 66), (Z('n5n', 3), 50), (S1('n5n'), 34)]; H_ = []; t = T_DRUM
    while t < S0('n5o') - .35:
        H_.append((t, 1.0 if t < S0('n5j') else lerp(1.0, .55, ramp(t, S0('n5j'), S1('n5n'))))); v = tempo[-1][1]
        for (a, x), (b, y) in zip(tempo, tempo[1:]):
            if a <= t < b: v = lerp(x, y, (t - a) / (b - a)); break
        t += 120 / v
    return H_ + [(Z('n5o', 0) + .10, .50), (Z('n5o', 1) + .10, .42), (Z('n5o', 2) + .10, .36)]
HITS = _hits(); T_STOP = HITS[-1][0]
def beat(t):
    """1 on a stroke, then falling to 0: for the stick, the skin of the drum, everybody's knees."""
    h = [a for a, _ in HITS if a <= t + 1e-6]; return max(0, 1 - (t - h[-1]) / .28) if h else 0.0
def strike(t):
    """The stick itself: 1 on the skin; it swings forward just before the stroke and goes back up after it."""
    h = [a for a, _ in HITS if a <= t + 1e-6]; n = next((a for a, _ in HITS if a > t + 1e-6), None); back = 1 - ease((t - h[-1] - .05) / .30) if h else 0.0; return max(back, ease(1 - (n - t) / .16) if n else 0.0)
STEP = .60                                                       # one step when their feet take over
T_FEET = Z('n5q', 1) + .55
FEET = [(T_FEET + i * STEP, 'LR'[i % 2], min(1.0, .16 + .055 * i)) for i in range(400) if (i >= 16 or i % 8 in (0, 2, 4, 5, 6)) and T_FEET + i * STEP < S0('n6a') - .25]
T_HALT = FEET[-1][0]
def walk4(t):
    """Phase of everybody's step (2 pi is left and right). One stroke of the drum is two steps, so nobody can fall out of step with the sound."""
    if t < HITS[0][0]: return 0.0
    if t < T_STOP:
        i = max(j for j, (a, _) in enumerate(HITS) if a <= t); a, b = HITS[i][0], HITS[i + 1][0]; return 2 * math.pi * (i + (t - a) / (b - a))
    p = 2 * math.pi * (len(HITS) - 1)
    if t < T_FEET: return p + .8 * ease((t - T_STOP) / .9)
    return p + math.pi * (min(t, T_HALT) - T_FEET) / STEP
SLOW = 1.5                                                       # one beat of the march when nobody keeps time (it should be .5)
# the march of the Marching Pickles: (beat, length in beats, midi note), in B flat
MARCH = [(-1, 1, 65), (0, 1, 70), (1, 1, 69), (2, 1, 70), (3, 1, 65), (4, 2, 67), (6, 2, 62), (8, 1, 63), (9, 1, 62), (10, 1, 63), (11, 1, 60), (12, 3, 65), (15, 1, 65), (16, 1, 70), (17, 1, 69), (18, 1, 70), (19, 1, 65), (20, 1, 67), (21, 1, 69), (22, 1, 70), (23, 1, 72), (24, 2, 74), (26, 1, 72), (27, 1, 69), (28, 3, 70)]
T_BAND = S1('n6b') + .30                                         # one, two, and off they go
TOG = [(S0('n3i') + .35, 5), (A('n4b', 3) + 1.0, 10), (A('n4b', 17) + .5, 12), (Z('n4c', 8) + .55, 13)]      # who is together: (when, how many)
def together(t):
    """The number in the corner and how fresh it is."""
    n, at = 0, -9
    for a, k in TOG:
        if t >= a: n, at = k, a
    a, b = S0('n4d'), A('n4f', 3) + .2
    if a <= t < b: n = int(lerp(13, 80, ease(ramp(t, a, b)))); at = t if t > b - .1 else at
    if t >= b: n, at = 80, b
    if t >= Z('n4l', 2) - .1: n, at = 99, Z('n4l', 2) - .1
    if t >= T_GARY: n, at = 100, T_GARY
    return n, max(0, 1 - (t - at) / .55)
T_TIM = S1('n5s') + .10; T_GARY = S1('n5s') + 1.75               # the small hand, and the one with the leaf in it
HUMAN = [(T_BITE + .9, 100), (S0('n5f'), 96), (S0('n5h'), 88), (S0('n5i'), 80), (A('n5j', 5), 70), (A('n5j', 12), 58), (S1('n5j'), 44), (S0('n5l'), 40), (S0('n5m'), 31), (S0('n5n'), 24), (S1('n5n'), 11), (T_STOP, 5), (S0('n5q'), 3), (T_GARY, 2), (S0('n6a') + .4, 1), (A('n6a', 4), 0)]
def human(t):
    if t <= HUMAN[0][0]: return 100.0
    for (a, x), (b, y) in zip(HUMAN, HUMAN[1:]):
        if t < b: return lerp(x, y, (t - a) / (b - a))
    return 0.0 if t < T_CURE else 100 * ease((t - T_CURE) / 1.6)
T_CURE = S1('d1') + .30
def turned(t):
    """How green he is, 0..1."""
    return clamp(1 - human(t) / 100) ** 1.15
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('hits', [round(a, 2) for a, _ in HITS]); print('feet', len(FEET), round(T_FEET, 2), round(T_HALT, 2))
