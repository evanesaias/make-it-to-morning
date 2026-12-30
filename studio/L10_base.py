"""Long 10, The 29th: the night train to Morning gets in on February 29, and it is 2027, so it rolls into the empty boxes at the end of the calendar page.
Timeline and what pictures and sound (audio_L10.py) both read: which box, what time, how the lanterns swing (lampx10, lampy10), what is written in the sky and how far (WRITES), the nod, the page (page10), the whistle (WHIS), the beat of the rails."""
import sys, json
import widescreen
from leapvoid import *

CARD = 1.35                                  # how long a box stands there before he says its number
PLAN = [('h1', .15, .30), ('h2', .10, .45), ('h3', .10, .40), ('h4', .10, .50), ('h5', .10, .60), ('title', .25, 1.15),
        ('a1', .15, .40), ('a2', .12, .40), ('a2b', .12, .40), ('a3', .12, .45), ('c1', .10, .75), ('a4', .12, .40), ('a5', .12, 1.30),
        ('n1a', CARD, .45), ('n1b', .12, .60), ('n1c', .12, .50), ('n1d', .12, .95), ('c2', .10, .60), ('n1e', .12, .50), ('n1f', .12, .35), ('w1', .10, 1.50),
        ('n2a', CARD, .50), ('n2b', .12, .45), ('n2c', .12, .90), ('n2d', .12, .75), ('n2e', .12, 1.30), ('n2f', .12, 1.50),
        ('n3a', CARD + .2, .75), ('n3b', .12, .90), ('n3c', .12, .35), ('n3d', .12, .90), ('n3e', .12, .45), ('n3f', .12, .45), ('j1', .15, .70), ('n3g', .12, .85), ('n3h', .15, .45), ('j2', .15, .60), ('n3i', .12, .25), ('j3', .12, .55), ('n3j', .12, .85), ('n3k', .15, 1.20),
        ('n4a', CARD, .45), ('n4b', .12, .50), ('n4c', .12, .35), ('w2', .10, .28), ('j4', .10, .40), ('w3', .10, .95), ('n4d', .15, .75), ('n4e', .15, .60), ('n4f', .12, .65), ('n4g', .12, 3.60), ('j5', .10, .45), ('j6', .10, .65), ('n4h', .15, .90), ('n4i', .15, 1.10),
        ('n5a', CARD, .55), ('n5b', .12, 1.00), ('n5c', .12, 2.30), ('n5d', .12, .60), ('n5e', .12, .55), ('j7', .10, .45), ('n5f', .12, .55), ('j8', .10, 1.55), ('j9', .10, .80), ('n5g', .15, .90), ('n5h', .20, 2.70), ('n5i', .15, 2.60), ('c3', .10, 4.20), ('n5j', .12, .55), ('g1', .15, .75), ('j10', .20, 2.10), ('n5k', .12, 1.60),
        ('n6a', .40, .70), ('n6b', .15, .90), ('n6c', .15, 8.60), ('n6d', .15, .55), ('n6e', .15, .55), ('n6f', .12, .55), ('g2', .15, .85), ('n6g', .15, 1.40),
        ('m1', .30, .45), ('d1', .10, .85), ('m2', .12, .95), ('m3', .12, .85), ('m4', .15, .75), ('m5', .15, .85), ('m6', .20, 1.20), ('m7', .20, 3.60)]
SAY.update(hush=SUN, jim=rgb('8FD0FF'), wren=rgb('D9B8FF'), conductor=rgb('FF9FA8'), gus=rgb('FFC48A'), dad=rgb('9CE6B4'))
L, TOTAL = timeline('L10', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {1: S0('n1a') - CARD, 2: S0('n2a') - CARD, 3: S0('n3a') - CARD - .2, 4: S0('n4a') - CARD, 5: S0('n5a') - CARD}      # the boxes 29 to 33
CH = caption_chunks(L)
# ---------------- what pictures and sound share ----------------
SWING = 1.72                                 # one swing of a lantern, over and back
T_LIGHT = A('n3c', 2) - .15                  # Jim's light comes on
T_BRAKE = Z('n3d', 7) + .12                  # the brakes
T_HALT = A('n3d', 8) - .10                   # the train stands
def swing10(t, a=1.0): return a * math.sin(2 * math.pi * (t - T_LIGHT) / SWING)      # side to side, -1..1
WRITE1 = (S1('n4g') + .12, 3.25, ['JIM?', 'IS THAT YOU?'])      # start, seconds, words
WRITE2 = (A('n5c', 3) + .10, 3.30, ['IS EVERYBODY', 'IN?'])
def written(t, w): n = sum(len(q) for q in w[2]); return n * clamp((t - w[0]) / w[1])
T_UP, T_DOWN = A('n5b', 6) - .05, A('n5b', 8) - .05            # Jim's lantern: up, and down
T_DROP = A('n5b', 13) - .55                  # the drop is on its way; it lands on "One drop"
T_SPLASH = A('n5b', 13) + .10
NODS = [Z('n5h', 4) + .10, Z('n5h', 4) + 1.20]                  # he nods, twice; the light goes down and up
NOD2 = [Z('n6g', 1) + .05]                   # and once more, when it is true
def nod10(t, N=NODS, d=.95):
    """0 up, 1 down."""
    return max([math.sin(math.pi * (t - a) / d) if a <= t < a + d else 0.0 for a in N] or [0.0])
SHAKES = (A('n5a', 22), S1('n5a'))           # "side to side is no"
T_TURN = A('n5i', 2)                         # somebody picks up the page
T_OPEN, T_SHUT = A('n5j', 0) - .1, S0('n5k') + .25              # the gap one can see the platform through, and when it closes
WHIS = [S1('n6c') + 2.10 + 1.62 * i for i in range(4)]; WLEN = 1.22                   # four long ones
T_LIFT = A('n6f', 2)                         # the corner goes up again
T_GOLD = A('n6g', 2)                         # his head turns gold
# ---------------- date and time ----------------
HM = [(0, 21 * 60 + 38), (S0('c1'), 21 * 60 + 40), (CS[1] - .002, 21 * 60 + 58), (CS[1], 0), (S0('n1d'), 134), (S0('n1f'), 180), (CS[2] - .002, 330), (CS[2], 0), (S1('n2b'), 80), (S1('n2d'), 200), (CS[3] - .002, 340), (CS[3], 0), (S0('n3b'), 60), (S0('n3c'), 134), (S0('n3h'), 170), (CS[4] - .002, 345), (CS[4], 0), (S0('n4d'), 160), (S0('n4g'), 255), (CS[5] - .002, 350), (CS[5], 0), (S0('n5c'), 70), (S0('j7'), 190), (S0('n5g'), 225), (S1('n5g'), 352), (T_TURN, 372), (S1('n5k'), 372), (S0('n6a'), 377), (S1('n6c'), 401), (S0('m1') - .3, 405), (S0('m1') - .299, 372), (S0('m2'), 374), (S0('m3'), 440), (S0('m6'), 455), (TOTAL, 460)]
minute10 = clock(HM)
def date10(t): return 'MAR 1' if t >= S0('m1') - .30 else 'FEB 33' if t >= CS[5] else 'FEB 32' if t >= CS[4] else 'FEB 31' if t >= CS[3] else 'FEB 30' if t >= CS[2] else 'FEB 29' if t >= CS[1] else 'FEB 28'
# ---------------- small helpers ----------------
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def popt(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def lin(u, d, a, b): return lerp(a, b, clamp(u / d))
def eas(u, d, a, b): return lerp(a, b, ease(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # somebody blinks
def mitt10(c, x, y, s, rot=0.0, col=EMBER, cuff=PAPER, sl=TEAL, thumb=1):
    """One big mitten from above, its sleeve coming from below."""
    with At(c, x, y, s, rot): rr(c, -.34, .40, .68, 3.2, .20); fs(c, sl, .085); rr(c, -.40, .30, .80, .30, .12); fs(c, cuff, .075); oval(c, thumb * .40, .02, .15, .26, thumb * .55); fs(c, col, .075); rr(c, -.36, -.52, .72, .92, .34); fs(c, col, .085)
def label10(c, s, x, y, size=52, k=1.0, col=PAPER, bg=INK, rot=0.0, pad=30, rim=True):
    """A word on a rounded strip."""
    if k < .02: return
    w = tw(s, size) + 2 * pad
    with At(c, x, y, k, rot): rr(c, -w / 2, -size * .72, w, size * 1.44, size * .5); fill_stroke(c, bg if isinstance(bg, tuple) else rgb(bg), 5, PAPER if rim else INK); text(c, s, 0, size * .36, size, col if isinstance(col, tuple) else rgb(col))
def bubble10(c, x, y, w, h, tail, k=1.0, col=PAPER):
    """A speech bubble with room inside; tail: where it points to."""
    if k < .02: return
    with At(c, x, y, k): a = math.atan2(tail[1] - y, tail[0] - x); poly(c, [(26 * math.cos(a + 1.57), 26 * math.sin(a + 1.57)), (tail[0] - x, tail[1] - y), (26 * math.cos(a - 1.57), 26 * math.sin(a - 1.57))]); c.set_source_rgb(*INK); c.fill_preserve(); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); rr(c, -w / 2, -h / 2, w, h, min(w, h) * .32); fill_stroke(c, col, 10); poly(c, [(24 * math.cos(a + 1.57), 24 * math.sin(a + 1.57)), ((tail[0] - x) * .97, (tail[1] - y) * .97), (24 * math.cos(a - 1.57), 24 * math.sin(a - 1.57))]); fillc(c, col)
def himwalk10(c, x, y, s, t, v=1.0, face=1, lan=True, **k):
    """He walks, with his lantern."""
    if lan: backglow10(c, x + .17 * face * s, y - s * .36, s * .15, t)
    p = t * 8.5 * v; r = hero(c, x, y, s, feet=((.13 * math.cos(p) * face, -.05 * max(0, math.sin(p))), (-.13 * math.cos(p) * face, -.05 * max(0, -math.sin(p)))), hands=((-.10 * face, .20), (.17 * face, .12 + .012 * math.sin(p * 2))), facing=face, **k); (lanternhand10(c, (r['shoulder'][0] + .17 * face * s, r['shoulder'][1] + s * (.12 + .012 * math.sin(p * 2))), s * .15, t) if lan else None); return r
def himlan10(c, x, y, s, t, face=1, hand=(.17, .12), **k):
    """He stands, with his lantern."""
    backglow10(c, x + hand[0] * face * s, y - s * (.56 - hand[1]) + s * .09, s * .15, t)
    r = hero(c, x, y, s, hands=((-.13 * face, .20), (hand[0] * face, hand[1])), facing=face, **k); lanternhand10(c, (r['shoulder'][0] + hand[0] * face * s, r['shoulder'][1] + s * hand[1]), s * .15, t); return r
def blend10(c, a, fa, fb):
    """Picture fa, with fb over it at strength a."""
    if a < .999: fa(c)
    if a > .001: c.push_group(); fb(c); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a))
def title10(c, u, y=330, size=1.0):
    g = cairo.LinearGradient(0, y - 80, 0, y + 140); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, popk(u, .26, 1.5)) * size, 960, y, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, y - 80, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, y + 125, 220, source=g, stroke=24, track=2)
RECUT = {'a1': {15: 13}, 'a2': {5: 6}, 'a5': {5: 7}, 'n1c': {5: 3}, 'n1e': {18: 17}, 'n1f': {19: 18}, 'n2b': {6: 4, 33: 32}, 'n3f': {9: 6, 15: 16}, 'n4h': {14: 12}, 'n6e': {5: 4}, 'm3': {5: 4}, 'm5': {20: 19}}
CH = recut(CH, RECUT) if RECUT else CH
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('cards', {k: round(v, 1) for k, v in CS.items()})
