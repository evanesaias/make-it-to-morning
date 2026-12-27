"""Long 6: the light in the blizzard. Four nights at a frozen lake, counted backwards, and night one is Night 1.
Timeline and the things that pictures and sound (audio_L6.py) both read: every wave, every hop, the hum and its missing half, the clock, the lantern, the doors, the smoke, the ribbon."""
import sys
import widescreen
from lakekit import *

class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x=CX): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0

CARD = .55      # how long the sign with the number hangs there before he says it
PLAN = [('h1', .45, .15), ('h2', .15, .40), ('h3', .10, .30), ('h4', .12, .45), ('title', .25, 1.05),
        ('n4a', CARD, .25), ('n4b', .10, .28), ('n4c', .10, .30), ('n4d', .10, .45), ('d1', .10, .65), ('n4e', .10, .60), ('n4g', .15, .40), ('n4h', .10, .30), ('d2', .08, .30), ('n4i', .05, .45), ('d3', .05, .80), ('n4j', .12, .45), ('n4k', .10, .95),
        ('n3a', CARD, .25), ('n3b', .10, .30), ('n3c', .10, .40), ('n3d', .10, .40), ('n3e', .10, .85), ('n3f', .15, .30), ('n3g', .10, .35), ('n3h', .10, .85),
        ('n2a', CARD, .35), ('n2b', .10, .30), ('n2c', .10, .55), ('n2e', .10, .30), ('n2f', .10, 1.05),
        ('n1a', CARD, 1.55), ('n1b', .10, .30), ('n1c', .10, .45), ('n1d', .12, .40), ('n1e', .10, .55), ('n1f', .10, .35), ('p1', .20, .45), ('n1g', .08, .55), ('n1h', .10, .45), ('n1i', .10, .55), ('n1j', .10, 1.15),
        ('n1k', .12, .40), ('n1l', .10, .45), ('n1m', .10, .45), ('n1n', .10, .75),
        ('w1', .55, .55), ('w2', .12, .40), ('w3', .10, 1.40), ('w4', .10, .50), ('w5', .10, .85),
        ('x1', .20, .50), ('x2', .10, .50), ('x3', .10, .55), ('x4', .10, .50), ('x5', .10, .45), ('x6', .10, .55), ('x7', .15, 1.00),
        ('y1', .12, .40), ('y2', .10, .50), ('y3', .10, .70),
        ('z1', .12, .60), ('z2', .10, .35), ('z3', .10, .70), ('z4', .10, .50), ('z5', .10, 4.50), ('z6', .10, .55), ('z7', .10, 1.45), ('z8', .15, .55), ('z9', .10, .55), ('z10', .10, 8.60),
        ('m1', .15, .45), ('m2', .15, .45), ('m3', .10, .35), ('d4', .12, .75), ('m4', .10, .85), ('m5', .10, .85),
        ('e1', .15, .40), ('d5', .10, .50), ('e2', .10, .45), ('d6', .12, .55), ('e3', .10, .75), ('d7', .10, 6.60)]
PLAN = [(k, a, round(b * .92, 3) if .2 < b < .9 else b) for k, a, b in PLAN]      # a little tighter everywhere, so that it stays under ten minutes
SAY.update(hush=SUN)
L, TOTAL = timeline('L6', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {4: S0('n4a') - CARD, 3: S0('n3a') - CARD, 2: S0('n2a') - CARD, 1: S0('n1a') - CARD}   # when each number is hung up
CH = recut(caption_chunks(L), dict(h1={11: 9}, n4d={5: 4}, n3a={35: 34}, n3f={13: [13, 15]}, n3g={6: 4}, n1b={19: 18}, n1e={14: 13}, w2={16: 18}, w4={11: 9}, x4={23: [22, 25]}, y1={12: 10, 26: 24}, m1={25: 23}))      # so that every piece can stand alone

# ---------------- what pictures and sound share ----------------
# the first wave, and the same one again, slower: the light is always first
HW = [(S0('h2') - .16, A('h2', 2) + .22, S1('h2') + .34)]                       # the light lifts its lamp, he lifts his hand, both stop
RW = (Z('h3', 2) + .16, Z('h3', 2) + 1.10, S1('h3') + .25)                       # the replay: light, he, end
LEAD = .60                                                                        # how much the light is ahead of him on night two
TR, TH, TS, TD = (A('n2b', 1) + .10, A('n2b', 6) + .30), (A('n2b', 7) + .10, A('n2b', 7) + 1.02), (A('n2b', 12) - .02, A('n2b', 16) + .25), (A('n2c', 3) - .10, A('n2c', 10) + .35)
HOP, SPIN, STEP6 = .46, .62, .46                                                  # seconds of one hop, one turn, one step of the worst dance
T_STILL, T_POINT = A('n2e', 3) - .10, A('n2e', 6) - .05
def between(t, a, b, r=.18): return ease((t - a) / r) * (1 - ease((t - b) / r)) if a - .01 <= t <= b + r else 0.0
def pose6(t):
    """What he does on night two at the moment t. The light does it LEAD seconds sooner. l, r: his arms (0 down, 1 up), wag, hop, rot, ph, lean, dizzy."""
    q = dict(l=0.0, r=0.0, wag=0.0, hop=0.0, rot=0.0, ph=0.0, lean=0.0, dizzy=0.0, dance=0.0); w = between(t, *TR); q['r'] = w; q['wag'] = w * math.sin((t - TR[0]) * 11)
    if TH[0] <= t < TH[0] + 2 * HOP: v = ((t - TH[0]) / HOP) % 1; q['hop'] = .20 * 4 * v * (1 - v); q['l'] = q['r'] = .55 * math.sin(math.pi * v)
    if TS[0] <= t < TS[1]: v = (t - TS[0]) / (TS[1] - TS[0]); n = round((TS[1] - TS[0]) / SPIN); q['turn'] = n * ease(v); q['l'] = q['r'] = .45 * math.sin(math.pi * min(1, v * 1.2))
    if t >= TS[1] and t < TD[0]: q['dizzy'] = between(t, TS[1], TD[0] - .15, .12); q['lean'] = .10 * math.sin((t - TS[1]) * 5) * q['dizzy']
    if TD[0] <= t < TD[1]:
        v = (t - TD[0]) / STEP6; j = int(v); f = v - j; e = ease(min(1, f * 2.4)); m = j % 8; k = 1 if j % 2 else -1; q['dance'] = 1.0; q['ph'] = math.pi * v; q['lean'] = .16 * k * math.sin(math.pi * f)
        a, b = [(1, 0), (0, 1), (1, 1), (0, 0), (1, 0), (0, 1), (1, 1), (.4, .4)][m]; a0, b0 = [(1, 0), (0, 1), (1, 1), (0, 0), (1, 0), (0, 1), (1, 1), (.4, .4)][(m - 1) % 8]; q['l'], q['r'] = lerp(a0, a, e), lerp(b0, b, e); q['wag'] = .5 * math.sin(v * math.pi * 2); q['hop'] = .07 * abs(math.sin(math.pi * v)) + (.12 * math.sin(math.pi * f) if m in (2, 6) else 0)
    return q
# the hum: his half in the car, and the half that was always missing. (when, beats, note, who): 0 the one in the car, 1 the one outside
BT = .60; HA, HA2 = ((69, 1), (65, 1), (64, 1), (62, 2.6)), ((69, 1), (72, 1), (70, 1), (69, 2.6)); HB = ((62, .5), (69, 1.5), (67, .5), (64, .5), (65, 1), (62, 1.7))
def phrase(t0, notes, who):
    out = []
    for n, b in notes: out.append((t0, b * BT, n, who)); t0 += (b if b < 1.7 else round(b)) * BT
    return out
H_NIGHT = phrase(Z('n3g', 6) + .10, HA, 0) + phrase(Z('n3g', 6) + .10, HB, 1)      # night three, from the beach: both of them, far away
H1 = Z('z10', 11) + .22; H2 = S1('z10') + .22; H3 = H2 + 6 * BT; H4 = H3 + 6 * BT
HUM = phrase(H1, HA, 0) + phrase(H2, HB, 1) + phrase(H3, HA2, 0) + phrase(H3, HB, 1)
def hums(t, who): return max([math.sin(math.pi * clamp((t - a) / d)) ** .5 if a <= t < a + d else 0.0 for a, d, n, w in HUM if w == who] + [0.0])
# the lake sings on night three
PINGS = [(Z('n3f', 5) + .14, 1.0, 380, .20), (Z('n3f', 5) + .62, .7, 1380, .74), (Z('n3f', 5) + 1.02, .9, 860, .48), (A('n3f', 17) + .1, .5, 1500, .6), (A('n3f', 20) + .1, .5, 500, .3), (A('n3f', 23) + .28, .8, 1100, .5)]      # (when, how loud, where in the picture x, y)
# the light, the car, and the two rules
T_LIFT = A('x1', 9); T_LOOK = A('x1', 20); T_STEP, T_OPEN = A('x3', 9), A('x3', 14) + .05; T_BACK, T_SHUT = A('x5', 1), A('x5', 5) + .05; T_OFF, T_DOWN = A('x5', 12) - .05, A('x5', 21); T_ON, T_UP = A('x6', 22) - .02, A('x6', 25)
def lampon(t): return 1.0 - ease((t - T_OFF) / .10) * (1 - ease((t - T_ON) / .12)) if t < A('m4', 9) + .2 else 1 - ease((t - A('m4', 11)) / .22)
def dooropen(t): return ease((t - T_OPEN) / .30) * (1 - ease((t - T_SHUT) / .24))
T_WAVE2 = A('y2', 13) - .05; T_PT2 = A('y2', 16)
T_ENG, T_STOP = A('z1', 15), A('z1', 25); T_DIG, T_FREE = S0('z6') - .1, A('z6', 7) + .05
T_THROW = S1('z7') + .62; T_THUMP = S1('z7') + 1.05; T_KEYOFF, T_WIN = A('z9', 5), A('z9', 10)
T_FOUR = A('n4c', 23) + .02      # the same thump, told the first time
STEPSZ = [S1('z5') + .30 + .52 * i for i in range(8)]                             # bare feet on two inches of ice
CRACKS = [(STEPSZ[2] + .05, .5), (STEPSZ[4] + .05, .8), (STEPSZ[5] + .10, 1.0), (STEPSZ[7] + .02, .6)]
T_BLOW = A('m4', 11)
CS87 = S1('d7') + .85; T87, T87B = CS87 + 1.55, CS87 + 2.45                       # forty years ago: the light waves, then the young man does
def smoke6(t): return clamp((t - T_ENG) / .5) * (1 - ease((t - T_STOP + .25) / .5)) if t < T_FREE else ease((t - T_FREE) / .35)
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def cam(u, d, a, b): return lerp(a, b, ease(u / d))
def far_pose(t, lead=0.0, **k):
    """The one with the light, from the same list of moves."""
    q = pose6(t + lead); r, l = q['r'], q['l']; g = 1.15 if q['dance'] else 1.0; p = q['ph']
    return dict(lan=(lerp(.13, .10 + .24 * q['wag'], r), lerp(-.17, -.42, r) * (g if r > .5 else 1)), free=(lerp(-.14, -.26 - .10 * q['wag'], l), lerp(.24, -.30, l)), feet=((-.07 - .06 * math.sin(p), -.10 * max(0, math.sin(p))), (.07 + .06 * math.sin(p), -.10 * max(0, -math.sin(p)))), up=q['hop'] * g, lean=q['lean'] * 1.2)

if __name__ == '__main__' and len(sys.argv) < 2:
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('gaps', round(sum(a + b for _, a, b in PLAN), 1))
