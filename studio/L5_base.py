"""Long 5: four nights at a phone booth in the desert, and the only one who calls is a robot.
Timeline and the things that pictures and sound (audio_L5.py) both read: every ring, every beep, his whistles, the coyotes, the lamp, how hot it is, the number in line."""
import sys
import widescreen
from boothview import *

class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x=CX): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0

CARD = .42      # how long a card stands before the robot speaks
PLAN = [('h1', .50, .05), ('h2', 1.05, .80), ('h3', .05, .30), ('m0a', .10, .80), ('m0b', .0, .60), ('title', .30, 1.25),
        ('c1', CARD, .80), ('n1a', .10, .22), ('n1b', .10, .40), ('n1c', .10, .22), ('n1d', .08, .85), ('n1e', .10, .55), ('n1f', .10, 1.10), ('m1a', .28, .10), ('n1g', .05, .28), ('m1b', .08, .35), ('n1h', .08, .35), ('n1i', .10, .85), ('n1j', .08, .45), ('n1k', .10, .40), ('m1c', .20, .70), ('n1l', .10, .60), ('n1m', .10, 2.55), ('n1n', .05, 2.25), ('n1o', .05, .85),
        ('c2', CARD, .72), ('n2a', .10, .25), ('n2b', .08, .65), ('n2c', .08, .35), ('n2d', .08, .35), ('n2e', .08, 1.15), ('n2f', .08, .60), ('n2g', .10, .50), ('n2h', .08, .60), ('n2i', .10, 1.15), ('n2j', .05, 2.55), ('n2k', .30, .70), ('n2l', .10, .85), ('m2a', .15, .28), ('n2m', .08, .35), ('n2n', .12, 1.30),
        ('c3', CARD, .72), ('n3a', .10, .25), ('n3b', .10, .60), ('n3c', .10, .72), ('n3d', .10, .25), ('m3b', .12, .35), ('n3e', .08, .50), ('n3f', .10, .40), ('n3g', .10, .28), ('m3c', .15, .70), ('n3h', .10, .50), ('n3i', .10, .40), ('n3j', .10, .60), ('n3k', .10, .95),
        ('c4', CARD, .72), ('n4a', .10, .50), ('n4b', .10, 1.10), ('m4a', .25, .30), ('n4c', .08, .38), ('m4b', .08, .28), ('n4d', .08, 1.20), ('m4c', .08, .28), ('n4e', .08, 1.10), ('m4d', .08, .35), ('n4f', .08, .50), ('n4g', .12, 4.55), ('n4h', .08, .50), ('n4i', .10, 7.60), ('m4e', .10, 2.10), ('m4f', .08, .28), ('n4j', .08, .45), ('n4k', .10, 1.25), ('n4l', .08, .40), ('n4m', .10, 1.05), ('m4g', .08, .40), ('n4n', .08, .95),
        ('l1', .40, .38), ('n5a', .08, .50), ('n5b', .40, .60), ('l2', .15, .28), ('n5c', .08, .32), ('l3', .15, .28), ('n5d', .08, .65), ('n5e', .08, .35), ('l4', .15, .60), ('n5f', .10, 1.10), ('l5', .10, .50), ('n5g', .10, 1.75), ('p1', .30, 2.30), ('n6a', .10, .32), ('n6b', .08, .55), ('n6c', .08, .65), ('p2', .15, 1.05), ('n6d', .15, .35), ('l6', .15, .35), ('n6e', .08, .50), ('n6f', .10, .60), ('n6g', .10, 1.90),
        ('t1', 1.95, 2.35), ('t2', .10, 5.40), ('t3', .10, 1.90)]
SAY.update(hush=SUN, robot=rgb('9FE8FF'), tape=rgb('9FE8FF'), linda=rgb('FFB3D1'), pilot=rgb('FFB27A'))
L, TOTAL = timeline('L5', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {n: S0(f'c{n}') - CARD for n in (1, 2, 3, 4)}   # when each big button comes up
CH = recut(caption_chunks(L), dict(h3={9: [7, 11]}, n1a={10: 8}, n1b={5: None}, n1d={6: 4}, n1h={9: None, 20: 18, 25: 23}, n1o={14: None}, n2b={23: None}, n2g={28: 26}, n3e={16: 15}, n4l={5: 4}, n6c={4: 5}))      # so that every piece can stand alone

# ---------------- what pictures and sound share ----------------
RINGS = [(S1('h1') + .05, 1.00, 'near'), (S1('h2') + .05, .74, 'near'), (S1('n1f') + .05, 1.00, 'near'), (S1('n2e') + .10, 1.00, 'ghost'), (S1('n2i') + .08, 1.00, 'far'), (S1('n2j') + .10, 1.00, 'far'), (S1('n2j') + 1.75, .52, 'far'), (S1('n3c') + .10, .46, 'near'), (S1('n4b') + .05, 1.00, 'near'), (S0('t1') - 1.80, 1.00, 'near')]      # (when, how long, where one hears it from)
def ringing(t, k=None): return max([1.0 if a <= t < a + d else 0.0 for a, d, w in RINGS if k is None or w == k] + [0.0])
T_CUT = S1('n2j') + 1.75 + .52                                   # somebody picks up, in the middle of a ring
T_LAMP = A('n2l', 18)                                            # and the lamp goes on
def lampat(t): return 0.0 if t < T_LAMP else 1.0
def fingt(n): return S1(f'c{n}') + .20 - CS[n]                   # when the finger lands on the big button
T_BEEP1, T_BEEP2 = S1('m1c') + .28, S1('m3c') + .28              # Linda turns off the tape: the sound of the 1
T_TWO, T_NINE = Z('n3i', 22) + .20, Z('n3i', 26) + .20
T_WL, T_WH = Z('n3j', 5) + .25, Z('n3j', 11) + .25
WL = .80
W3 = [[S1('n1m') + .22 + .74 * i for i in range(3)], [S1('n4g') + .25 + .74 * i for i in range(3)]]      # three whistles, each .5 s
T_LONG = S1('n4i') + .85; T_JOIN = T_LONG + 2.45; T_ONE = T_JOIN + 1.15; T_WEND = T_ONE + 1.35             # the long whistle, the coyotes, the 1
HOWLS = [(S1('n1n') + .12, 2.05), (S1('n3j') + .05, .85), (S1('n3k') + .02, .95), (S1('n4g') + 2.45, 2.0), (T_JOIN, T_WEND - T_JOIN + .5)]
T_THUM, T_TDUCK = S1('n4d') + .12, S1('n4e') + .12               # what does not work
T_TA, T_TB, T_T1 = S1('t1') + .12, S1('t1') + .62, S1('t1') + 1.35      # the coyotes do it, too
BEEPS = [(S1(f'c{n}') + .20, .22, str(n), .8) for n in (2, 3, 4)] + [(Z('n1k', 3) + .01, .12, '9', .35), (T_BEEP1, .24, '1', .7)] + [(Z('n3g', i) + .02, .14, '9', .5) for i in (3, 5, 7)] + [(T_BEEP2, .24, '1', .8), (T_TWO, .62, '2', .8), (T_NINE, .62, '9', .8)]
HOLD = (S1('m4e') + .12, S0('l1') - .40); HOLD2 = S1('t2') + .10
def wsine(t, a, d, r=.08): return ease((t - a) / r) * (1 - ease((t - a - d + r) / r)) if a <= t < a + d else 0.0
def line5(t):
    """The number in line."""
    K = [(S0('m4f'), 911), (S0('n4m'), 911), (A('n4m', 8), 600), (A('n4m', 10), 200), (A('n4m', 12), 40), (S1('n4m'), 12), (S0('m4g'), 2), (A('m4g', 3) - .02, 2), (A('m4g', 3), 1)]
    if t <= K[0][0]: return 911
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return lerp(x, y, (t - a) / max(.001, b - a))
    return 1
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def cam(u, d, a, b): return lerp(a, b, ease(u / d))

if __name__ == '__main__' and len(sys.argv) < 2:
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('gaps', round(sum(a + b for _, a, b in PLAN), 1))
