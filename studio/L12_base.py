"""Long 12, Far Enough: seven nights on a desert island with a lighthouse, and every morning there is mail.
Timeline and everything that pictures and sound (audio_L12.py) both read: when it knocks, when the light goes on and off, when the light from the side runs over the letters (SWEEPS), when the phone rings, when a thumb rubs, when the plane comes."""
import sys, json
import widescreen
from roomkit12 import *

CARD = 1.40                                  # how long the stamp of a night stands before he speaks
PLAN = [('h1', .45, .28), ('h2', .10, .32), ('h3', .10, .28), ('h4', .10, .40), ('g0', .15, .75), ('title', .15, 1.15),
        ('a1', CARD, 1.45), ('a2', .10, .40), ('a3', .12, .50), ('a4', .12, .40), ('a5', .12, .30), ('a6', .12, .50), ('a7', .12, .60), ('a8', .12, .30), ('w1', .15, .40), ('a9', .12, 1.05),
        ('b1', CARD, .28), ('b2', .12, .35), ('g1', .12, .45), ('b3', .12, .45), ('b4', .12, .45), ('b5', .12, .28), ('w2', .15, .35), ('b6', .12, .90),
        ('c1', CARD, .40), ('g2', .15, .50), ('c2', .12, .50), ('c3', .12, .28), ('c4', .12, .70), ('c5', .12, .75), ('c6', .12, .50), ('w3', .15, .35), ('c8', .12, .85),
        ('d1', CARD, .50), ('d2', .12, .35), ('g3', .15, .55), ('d3', .12, .75), ('d3b', .12, .30), ('d4', .12, .40), ('w4', .15, .28), ('d5', .12, .85),
        ('e1', CARD, .40), ('g4', .15, .55), ('e2', .12, .50), ('e3', .12, .35), ('e4', .12, 1.35), ('e5', .10, 1.45), ('e6', .10, .50), ('e7', .70, .85), ('e8', .12, .75), ('e9', .12, .50), ('e10', .12, .90), ('e11', .12, .50), ('e12', .15, .60), ('e13', .15, 1.90),
        ('f1', CARD, .70), ('f2', .12, .50), ('f3', .12, .50), ('f4', .12, .70), ('f5', .12, .45), ('f6', .12, .75), ('i1', .50, .40), ('i2', .12, .40), ('i3', .15, .45), ('i4', .15, .90), ('f7', .12, .30), ('f8', .12, .50), ('f9', .12, .90),
        ('k1', CARD, .50), ('i5', .35, .60), ('k2', .12, .45), ('k3', .12, .55), ('i6', .15, .70), ('k4', .12, .35), ('k5', .12, .15), ('w7', .15, .70), ('k6', .12, 1.00), ('k7', 1.60, .80), ('k8', .10, 1.20), ('k9', .20, 2.40), ('k10', .12, 1.80), ('k11', .12, .28), ('k12', .15, .45), ('k13', .12, .85),
        ('m1', CARD, .80), ('m2', .12, 2.20), ('m3', .10, .60), ('m4', .12, 1.00), ('i7', .12, .75), ('i8', .10, .60), ('m5', .12, .70), ('m6', .12, .80), ('m7', .12, 4.60), ('i9', .10, 2.30)]
CORALC = rgb('FFA98C')
SAY.update(hush=SUN, letter=rgb('9DB4FF'), neighbor=rgb('8FC4FF'), ida=rgb('FF9E80'))
L, TOTAL = timeline('L12', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
def wd(k, w, n=0, end=False):
    """When the n-th word that begins like w is said in line k (end: when it is over)."""
    q = [i for i, x in enumerate(L[k].words) if x[0].lower().strip('".,!?:;').startswith(w.lower())]; assert len(q) > n, (k, w, [x[0] for x in L[k].words]); return Z(k, q[n]) if end else A(k, q[n])
CS = {1: S0('a1') - CARD, 2: S0('b1') - CARD, 3: S0('c1') - CARD, 4: S0('d1') - CARD, 5: S0('e1') - CARD, 6: S0('f1') - CARD, 7: S0('k1') - CARD, 8: S0('m1') - CARD}      # where each night begins; 8 is the morning
CH = caption_chunks(L)
# ---------------- what pictures and sound share ----------------
T_CRUNCH = S1('a1') + .42                                             # the reef
T_DOWN = wd('a3', 'down') + .10                                       # the boat is gone
KN12 = [wd('a4', 'knock', end=True) + .16 + .23 * i for i in range(3)]      # he knocks
T_ON = wd('a4', 'turns') + .06                                        # the light turns itself on
T_WING = wd('c6', 'wiggles') - .10                                    # the plane wiggles its wings
T_O = wd('d1', 'O', end=True) + .16                                   # the wave takes the O
T_LEAF = (wd('d3', 'two'), wd('d3', 'leaves', end=True))              # two more leaves
SWEEPS = [S1('e4') + .30, S1('e5') + .22, wd('e6', 'light') + .05, S0('e7') - .28, wd('e7', 'please') - .42, S0('e8') + .55, wd('e8', 'yours') + .42, wd('e8', "they're") + .25, wd('e4', 'light') + .05]      # the light runs over the table; the middle of the pass is .55 s later
SWD = 1.10                                                            # how long one pass takes
def sweep12(t):
    """(where the stripe is on the table 0..1, how strong), or None."""
    for a in SWEEPS:
        if a <= t < a + SWD: u = (t - a) / SWD; return (lerp(-.12, 1.12, u), math.sin(math.pi * u) ** .5)
    return None
T_PRINT = wd('f1', 'thumbprint') - .10
T_GO = S1('k6') + .62                                                  # clack: the light is off
T_STAR1 = wd('k8', 'one') - .05                                       # the first star
T_STARS = wd('k8', 'all') - .42                                              # and all the others
T_WAVE = wd('k9', 'waving') - .15                                     # one of them waves
T_HAT = wd('k10', 'hat', end=True) + .12                              # his hat is off
T_HELLO = wd('k10', 'hello') - .05
RINGS = [(wd('k11', 'rings') + .02, 1.5), (wd('k12', 'rings') + .42 - .30, 1.15), (wd('k12', 'rings', 1) + .12, 1.15), (S1('k12') - .10, .55)]      # (from, how long)
T_FINE = wd('m2', 'say', 1, end=True) + .12                           # what he always says is in the bubble
T_WIPE = (wd('m2', 'take'), S1('m2') + 1.35)                          # and then he takes a few words out
T_BACKON = S0('m5') + 9e9                                             # (not used: the light is back on from the meeting on)
T_37 = wd('m6', 'thirty', 1) - .12
RUB7 = (S1('m7') + .20, S1('m7') + 3.35)                              # she rubs: first two rows, then the row with the question
T_CAN = S1('m7') + 3.35                                               # and at last one word
BOLTS = [A('d4', 5) - .05, A('d4', 11), A('d4', 19) + .25, S0('w4') + 3.3, A('w4', 20) - .05, A('d5', 6) + .10, S1('d5') - .55]      # lightning on night four
def flash12(t): return max([math.exp(-(t - b) * 9) + (.7 * math.exp(-(t - b - .17) * 9) if t > b + .17 else 0) for b in BOLTS if 0 <= t - b < 1.2] or [0.0])
def lit12(t): return t < T_GO or t > S0('m4') - .3                    # does the lighthouse shine (at night)?
def keyed(K):
    xs, ys = [k[0] for k in K], [k[1] for k in K]; return lambda t: float(np.interp(t, xs, ys))
def ringing(t): return max([1.0 - .25 * ((t - a) / d) for a, d in RINGS if a <= t < a + d] or [0.0])
def rubwin(key, n=None, a=None, b=None):
    """Lets a thumb rub out the pieces that do not stay, one after the other, between the seconds a and b: rub(t) -> fn(piece) and where the thumb is."""
    seg, _ = layout12(key); Q_ = [k for k, q in enumerate(seg) if not q[4]]; W_ = [seg[k][2] - seg[k][1] for k in Q_]; tot = sum(W_); acc = [0]; [acc.append(acc[-1] + w / tot) for w in W_]
    def f(t):
        u = clamp((t - a) / (b - a)); R_ = {k: clamp((u - acc[i]) / (acc[i + 1] - acc[i])) for i, k in enumerate(Q_)}; j = next((i for i in range(len(Q_)) if u < acc[i + 1]), len(Q_) - 1); k = Q_[j]; q = R_[k]; s = seg[k]; return (lambda k: R_.get(k, 0.0)), (lerp(s[1], s[2], q), s[5] - 26)
    return f
def inkby(key, line_, lead=.03):
    """His pen writes word i while the voice says it. Returns ink(t) -> fn(word), and the point where the pen is."""
    ws = layout12(key)[1]; o = L[line_]; n = len(ws); S = [(w[1], w[2]) for w in o.words]; T = []; j = -1
    for i, w in enumerate(ws):      # a comma or a dot that stands in the next piece belongs to the word before it
        if w[5]: a, b = S[j]; m = lerp(a, b, .85); T[-1] = (a, m); T.append((m, b))
        else: j += 1; T.append(S[j] if j < len(S) else (0, 0))
    assert j + 1 == len(S), (key, len(T), n, [w[3] for w in ws], [w[0] for w in o.words])
    def f(t):
        def ink(i): a, b = T[i]; b = max(b, a + .10); return clamp((t - a + lead) / (b - a))
        j = max([i for i in range(n) if t >= T[i][0] - lead] or [0]); return ink, wordat12(key, j, ink(j))
    return f
# ---------------- time ----------------
hm12 = lambda h, m=0, d=0: 1440 * d + 60 * h + m
HM = [(0, hm12(20, 50)), (S0('title'), hm12(20, 55)), (CS[1] - .002, hm12(20, 56)),
      (CS[1], hm12(19, 20)), (T_CRUNCH, hm12(19, 48)), (S0('a4'), hm12(20, 6)), (S0('a5'), hm12(20, 14)), (S0('a7'), hm12(21, 58)), (S0('a8'), hm12(22, 6)), (CS[2] - .002, hm12(22, 40)),
      (CS[2], hm12(7, 5)), (S0('b4'), hm12(7, 12)), (S0('b5'), hm12(13, 30)), (S0('w2'), hm12(20, 10)), (CS[3] - .002, hm12(20, 50)),
      (CS[3], hm12(7, 10)), (S0('c3'), hm12(7, 14)), (S0('c5'), hm12(8, 40)), (S0('c6'), hm12(13, 0)), (S0('w3'), hm12(20, 5)), (CS[4] - .002, hm12(20, 45)),
      (CS[4], hm12(3, 30)), (T_O, hm12(3, 40)), (T_O + .9, hm12(6, 55)), (S0('d3'), hm12(7, 5)), (S0('d3b'), hm12(7, 40)), (S0('d4'), hm12(12, 0)), (S0('w4'), hm12(22, 10)), (CS[5] - .002, hm12(22, 50)),
      (CS[5], hm12(7, 30)), (S0('e3') - .13, hm12(8, 5)), (S0('e3') - .12, hm12(19, 40)), (S0('e4') - .002, hm12(19, 55)), (S0('e4'), hm12(21, 0)), (S0('e9'), hm12(21, 25)), (CS[6] - .002, hm12(22, 30)),
      (CS[6], hm12(7, 20)), (S0('f7') - .4, hm12(7, 40)), (S0('f7'), hm12(20, 30)), (S0('f9'), hm12(4, 0, 1)), (CS[7] - .002, hm12(4, 20, 1)),
      (CS[7], hm12(7, 15)), (S0('k4'), hm12(7, 40)), (S0('k5') - .13, hm12(7, 55)), (S0('k5') - .12, hm12(19, 30)), (S0('k6'), hm12(20, 45)), (T_GO, hm12(20, 47)), (S0('k8') - .3, hm12(21, 16)), (S0('k11'), hm12(21, 30)), (CS[8] - .002, hm12(23, 40)),
      (CS[8], hm12(6, 12)), (S0('m2'), hm12(6, 40)), (S0('m4'), hm12(7, 5)), (S0('m7') - .12, hm12(7, 30)), (S0('m7'), hm12(9, 0)), (TOTAL, hm12(9, 4))]
def minute12(t):
    """Minutes of the day. It only runs softly inside a scene; between two scenes it jumps with the cut."""
    for (a, x), (b, y) in zip(HM, HM[1:]):
        if t < b: return lerp(x, y, ramp(t, a, b)) if y >= x else x
    return HM[-1][1]
def night12(t): return 'NIGHT 4' if t < CS[1] else 'MORNING' if CS[8] <= t < S0('m7') - .12 else 'ONE WEEK LATER' if t >= S0('m7') - .12 else f'NIGHT {max(k for k in range(1, 8) if t >= CS[k])}'
# how many letters have come back so far: the little mailbox in the corner
GOT = [CS[2] + .30, CS[3] + .30, S0('d2') - .10, S0('e1') + 1.2, CS[6] + .30, CS[7] + .30, S0('m7')]
# ---------------- small helpers ----------------
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def popt(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def lin(u, d, a, b): return lerp(a, b, clamp(u / d))
def eas(u, d, a, b): return lerp(a, b, ease(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # somebody blinks
def since(t, T_, d=9.0): q = [t - a for a in T_ if a <= t]; return min(min(q), d) if q else d
def boom12(c, s, x, y, size, u, col=SUN, rot=-.08, hold=.9, stroke=None):
    """A sound as a word, the way comics do it."""
    if u < 0 or u > hold: return
    k = (1 + .8 * (1 - out_cubic(u / .12))) * (1 - .25 * ease((u - hold + .2) / .2)); a = clamp(u / .04) * (1 - ease((u - hold + .2) / .2)); c.push_group()
    with Cam(c, k, x, y, rot=rot): text(c, s, x, y + size * .35, size, col if isinstance(col, tuple) else rgb(col), stroke=stroke or size * .12, track=size * .02)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def title12(c, u, y=330, size=1.0):
    g = cairo.LinearGradient(0, y - 80, 0, y + 140); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, popk(u, .26, 1.5)) * size, 960, y, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, y - 80, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, y + 125, 220, source=g, stroke=24, track=2)
def bubble12(c, x, y, w, h, tail, k=1.0, col=PAPER):
    if k < .02: return
    with At(c, x, y, k): a = math.atan2(tail[1] - y, tail[0] - x); T_ = [(26 * math.cos(a + 1.57), 26 * math.sin(a + 1.57)), (tail[0] - x, tail[1] - y), (26 * math.cos(a - 1.57), 26 * math.sin(a - 1.57))]; poly(c, T_); c.set_source_rgb(*INK); c.fill_preserve(); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); rr(c, -w / 2, -h / 2, w, h, min(w, h) * .32); fill_stroke(c, col, 10); poly(c, T_); fillc(c, col)
def walkk(t, v=1.0, face=1): p = t * 7.0 * v; return dict(feet=((.13 * math.cos(p) * face, -.05 * max(0, math.sin(p))), (-.13 * math.cos(p) * face, -.05 * max(0, -math.sin(p)))), hands=((-.13 * face, .18 + .02 * math.sin(p)), (.16 * face, .13 - .02 * math.sin(p))), facing=face)
def runk(t, v=1.0, face=1): p = t * 12.5 * v; return dict(feet=((.20 * math.cos(p) * face, -.09 * max(0, math.sin(p))), (-.20 * math.cos(p) * face, -.09 * max(0, -math.sin(p)))), hands=((-.20 * face, .06 + .06 * math.sin(p)), (.22 * face, .02 - .06 * math.sin(p))), facing=face, lean=.16 * face)
RECUT = {'a7': {13: 12}, 'b5': {12: 10}, 'c4': {11: 10}, 'd4': {12: 10}, 'e6': {22: 21}, 'k2': {12: 10}, 'k4': {5: 7}, 'k6': {5: 4}, 'k12': {10: 11}, 'k13': {9: 8}, 'm4': {8: 10}, 'a2': {11: None}, 'b3': {4: None, 9: None}, 'd1': {7: None}, 'w3': {26: None}}      # every caption has to make sense alone
CH = recut(CH, RECUT) if RECUT else CH
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('nights', {k: round(v, 1) for k, v in CS.items()})
