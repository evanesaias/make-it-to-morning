"""Long 11, How's Your Head: five nights in a flooded cave, told by sound.
Timeline and everything that pictures and sound (audio_L11.py) both read: when it knocks, ticks and clicks, when he hits his head, how much light his head still has (ph11), which way the cave breathes (WHI), how high the water stands (lev11), how high the hum is (hum11), how loud the waterfall."""
import sys, json
import widescreen
from lucykit import *

CARD = 1.55                                  # how long a night's card stands before he says the day
PLAN = [('h1', .45, .35), ('h2', .10, .40), ('h3', .10, .55), ('l1', .10, .45), ('h4', .15, .55), ('title', .20, 1.15),
        ('a1', CARD, 1.60), ('a2', .10, .35), ('a3', .12, .45), ('a4', .12, .50), ('a5', .12, .30), ('a6', .12, 1.85), ('a7', .10, .75),
        ('l2', 1.75, .30), ('a8', .12, .18), ('l3', .08, .22), ('a9', .08, 1.15), ('l4', .10, .35), ('a10', .12, .40), ('l5', .15, .70), ('a11', .15, .40), ('a12', .12, .50), ('a13', .12, .30), ('l6', .10, .45), ('a14', .12, .40), ('l7', .15, .55), ('a15', .15, .45), ('a16', .12, .40), ('l8', .12, 1.00),
        ('b1', CARD, .55), ('b2', .12, .50), ('l9', .10, .35), ('b3', .12, .95), ('b4', .15, .45), ('b5', .12, .45), ('l10', .12, .35), ('b6', .12, .40), ('b7', .15, .30), ('l11', .10, .55), ('l12', .15, .28), ('b8', .12, .35), ('l13', .15, .45), ('b9', .15, .80), ('l14', .12, .95),
        ('c1', CARD, .40), ('l15', .20, .90), ('l16', .10, .95), ('c2', .12, .40), ('c3', .12, .55), ('c4', .12, .60), ('l17', .12, .35), ('c5', .12, .50), ('c6', .12, 1.90), ('c7', .10, .60), ('c8', .12, .65), ('l18', .10, .30), ('c9', .12, 1.30),
        ('d1', CARD + .2, .40), ('d2', .12, .40), ('d3', .12, .40), ('l19', .12, .22), ('d4', .12, .30), ('l20', .12, .60), ('d5', .12, .45), ('l21', .12, .50), ('d6', .15, .40), ('l22', .15, .50), ('d7', .12, .35), ('l23', .15, 1.25), ('d8', .12, .60), ('l24', .15, .42), ('d9', .12, .25), ('l25', .12, .40), ('d10', .30, .25), ('l26', .12, .45), ('d11', .22, .25), ('l27', .15, .80), ('d12', .12, .30), ('l28', .15, .50), ('d13', .12, .25), ('l29', .12, .50), ('l30', .15, .35), ('d14', .12, .80), ('l31', .12, .30), ('d15', .15, .20), ('l32', .12, .30), ('d16', .15, .45), ('l33', .15, .65), ('l34', .15, .35), ('l35', .12, .50), ('d17', .20, .80), ('l36', .15, .85), ('d18', .15, 1.45),
        ('e1', CARD, .40), ('l37', .12, .25), ('e2', .12, .22), ('l38', .12, 3.40), ('e3', .12, .45), ('e4', 1.55, .65), ('l40', .12, .75), ('e5', .15, .80), ('l41', .12, .30), ('e6', .12, .70), ('e7', .15, 3.60), ('e8', .15, 1.20), ('e9', 1.30, 1.30), ('l42', .75, 1.15),
        ('m1', CARD, 1.50), ('m2', .15, .75), ('l43', .15, .32), ('m3', .12, .40), ('l44', .15, .42), ('m4', .15, .75), ('m5', .15, .32), ('l45', .15, .70), ('m6', .15, .75), ('l46', .15, .40), ('m7', .15, .85), ('m8', .20, .80), ('m9', .20, 4.20), ('l47', .10, .95), ('l48', .10, .25), ('m10', .12, 1.90)]
PINK, GOLDS, BLUE, AIR = (1.0, .36, .62), (1.0, .76, .28), (.38, .66, 1.0), (.80, .92, 1.0)      # whose sound it is: hers, his, the water's, the air's
SAY.update(whisper=rgb('9FB4FF'), hush=SUN, lucy=rgb('FF9CC4'))
L, TOTAL = timeline('L11', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {1: S0('a1') - CARD, 2: S0('b1') - CARD, 3: S0('c1') - CARD, 4: S0('d1') - CARD - .2, 5: S0('e1') - CARD, 6: S0('m1') - CARD}      # where each night begins; 6 is the morning
CH = caption_chunks(L)
# ---------------- what pictures and sound share ----------------
KN = .30                                                            # from one knock to the next
def three(t): return [t, t + KN, t + 2 * KN]
T_IN, T_OUT = Z('b3', 19) + .02, Z('b3', 23) + .02                    # how it sounds when the cave breathes in, and out
KNOCKS = three(CS[1] + .32) + three(S1('a1') + .22) + three(S1('a1') + 1.10)[:1] * 0 + three(Z('l29', 2) + .42) + three(TOTAL * 0 + S1('m9') + .55)
TICKS = [S1('a7') + .95, S1('a7') + 1.42, S1('a7') + 1.89] + [S1('l23') + .30, S1('l23') + .78] + [S1('m9') + 1.95, S1('m9') + 2.35]
BONKS = [S1('a9') + .02, S1('l15') + .16, S1('l47') + .14]          # he hits his head
T_SPLASH = S1('l16') + .14                                           # and steps into a puddle
T_ROAR = S1('a6') + .04                                              # the water is there
T_FLASH = Z('a7', 22) + .16                                          # the flashlight falls into it
T_LANT = Z('b4', 5) + .20                                            # the lantern goes out
T_DARK = S1('c6') + .03                                              # his head goes out
T_STOPWH, T_LOWWH = Z('b9', 4) + .04, Z('b9', 9) + .08              # the whistle stops; it comes back, low
T_HUM, T_HSTOP = Z('d3', 7) + .10, S0('d17') - .10                   # the cave starts to hum; it stops, and nobody notices at first
CLICKS = [Z('c2', 8) + .22, Z('c2', 8) + .56, S1('l38') + .22, S1('l38') + 1.12, S1('l38') + 2.02, A('e3', 0) - .16, A('e3', 5) - .16, S1('e3') + .82, S1('e3') + 1.16, Z('e5', 11) + .34, Z('e5', 11) + .70, S1('e9') + .62, S1('e9') + 1.00, S1('m9') + 3.05, S1('m9') + 3.40]      # her tongue
TKSOFT = [A('c2', 2) + .30, Z('c2', 5) + .04, A('c2', 8) - .05]      # and some more, quietly, while he talks about it
T_FILL, T_FULL = S1('e7') + .35, S1('e7') + 2.75                     # the moon looks into his head
T_FADE = (S1('e8') + .30, S1('e9') + .40)                            # and it only lasts a minute
CHIRPS = [(CS[6] + .30, 0), (CS[6] + .62, 0), (S0('m1') + .62, 1), (S0('m1') + .92, 1), (S0('m1') + 1.62, 2), (A('m1', 4) + .10, 3), (A('m1', 5) + .40, 0), (A('m1', 7) + .10, 4), (A('m1', 8) + .15, 1), (S1('m1') + .10, 2), (S1('m1') + .45, 3), (S1('m1') + .85, 0), (S1('m1') + 1.15, 4)]      # which bird sings when
T_GOLD = S1('m2') + .10                                              # the sun is on his head
PHK = [(0, 0.0), (CS[1] - .002, 0.0), (CS[1], 1.0), (S0('b5'), .97), (S0('l10'), .52), (CS[3] - .002, .45), (CS[3], .30), (S0('l17'), .17), (S0('c6'), .13), (T_DARK - .9, .10), (T_DARK - .02, .035), (T_DARK, 0.0), (T_FILL, 0.0), (T_FULL, 1.0), (T_FADE[0], 1.0), (T_FADE[1], .02), (T_FADE[1] + .01, 0.0), (CS[6] - .002, 0.0), (CS[6], 1.0), (TOTAL, 1.0)]
def keyed(K):
    xs, ys = [k[0] for k in K], [k[1] for k in K]; return lambda t: float(np.interp(t, xs, ys))
ph11 = keyed(PHK)                                                    # how much of his head shines
LVK = [(0, .90), (CS[1] - .002, .90), (CS[1], .0), (S0('a6') + 4.6, .0), (T_ROAR, .10), (S1('a7') - 2.8, .44), (S0('l2'), .47), (CS[2], .47), (CS[3] - .002, .47), (CS[3], .52), (CS[4] - .002, .70), (CS[4], .74), (T_HUM, .84), (S0('d5'), .955), (T_HSTOP, .97), (CS[5] - .002, .97), (CS[5], .70), (S1('e1'), .06), (TOTAL, .05)]
lev11 = keyed(LVK)                                                   # the water in the cave: 0 a little stream, .45 the way out is under water, .97 at their boots
def hum11(t):
    """The note of the cave in half steps above its first one, None when it is not there. It climbs like in a bottle under a tap: slowly first, then faster."""
    if not T_HUM <= t < T_HSTOP: return None
    u = (t - T_HUM) / (T_HSTOP - T_HUM); return 17.0 * (.55 * u + .45 * u ** 2.2)
def whi11(t):
    """The breath of the cave: 1 in (high), -1 out (low), 0 nothing."""
    if CS[2] <= t < T_STOPWH: return 1
    if T_LOWWH <= t < S1('l14') + .6: return -1
    if CS[5] <= t < S1('e2'): return 1
    if T_FADE[1] + .9 <= t < CS[6]: return 1
    return 0
# ---------------- time ----------------
HM = [(0, 21 * 60 + 12), (S0('title'), 21 * 60 + 14), (CS[1] - .002, 21 * 60 + 14), (CS[1], 18 * 60 + 40), (S0('a3'), 18 * 60 + 44), (S0('a4'), 19 * 60 + 2), (S0('a5'), 19 * 60 + 6), (S1('a5'), 19 * 60 + 31), (S0('a6'), 19 * 60 + 33), (A('a6', 14), 19 * 60 + 40), (T_ROAR, 20 * 60 + 38), (S0('l2'), 21 * 60 + 40), (S0('a11'), 21 * 60 + 44), (S0('a15'), 22 * 60 + 5), (CS[2] - .002, 23 * 60 + 10), (CS[2], 60 * 6 + 5), (S0('b4'), 60 * 13), (S0('l10'), 60 * 19 + 20), (CS[3] - .002, 60 * 21 + 40), (CS[3], 60 * 9 + 12), (S0('c3'), 60 * 14), (S0('l17'), 60 * 18 + 30), (T_DARK, 60 * 19 + 4), (CS[4] - .002, 60 * 19 + 20), (CS[4], 60 * 20 + 55), (S0('d6'), 60 * 21 + 22), (CS[5] - .002, 60 * 21 + 55), (CS[5], 60 * 23 + 5), (S0('e5'), 60 * 23 + 48), (S0('e7'), 1440), (S0('l42'), 1452), (CS[6] - .002, 1465), (CS[6], 1440 + 5 * 60 + 38), (S0('l43'), 1440 + 5 * 60 + 52), (S0('m5'), 1440 + 6 * 60 + 4), (TOTAL, 1440 + 6 * 60 + 30)]
minute11 = clock(HM)
def night11(t): return 'NIGHT 4' if t < CS[1] else 'MORNING' if t >= CS[6] else f'NIGHT {max(k for k in range(1, 6) if t >= CS[k])}'
# ---------------- small helpers ----------------
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def popt(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def talks(t, who='lucy'):
    """Is somebody of this name speaking right now, and how wide is the mouth."""
    for k, o in L.items():
        if o.who == who and o.t0 <= t < o.t1: return talk_amt(o, t)
    return 0.0
def lin(u, d, a, b): return lerp(a, b, clamp(u / d))
def eas(u, d, a, b): return lerp(a, b, ease(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # somebody blinks
def since(t, T_, d=9.0):
    """Seconds since the last of these moments, or d."""
    q = [t - a for a in T_ if a <= t]; return min(min(q), d) if q else d
def label11(c, s, x, y, size=52, k=1.0, col=PAPER, bg=INK, rot=0.0, pad=30, rim=True):
    """A word on a rounded strip."""
    if k < .02: return
    w = tw(s, size) + 2 * pad
    with At(c, x, y, k, rot): rr(c, -w / 2, -size * .72, w, size * 1.44, size * .5); fill_stroke(c, bg if isinstance(bg, tuple) else rgb(bg), 5, PAPER if rim else INK); text(c, s, 0, size * .36, size, col if isinstance(col, tuple) else rgb(col))
def boom11(c, s, x, y, size, u, col=SUN, rot=-.08, hold=.9, stroke=None):
    """A sound as a word, the way comics do it."""
    if u < 0 or u > hold: return
    k = (1 + .8 * (1 - out_cubic(u / .12))) * (1 - .25 * ease((u - hold + .2) / .2)); a = clamp(u / .04) * (1 - ease((u - hold + .2) / .2)); c.push_group()
    with Cam(c, k, x, y, rot=rot): text(c, s, x, y + size * .35, size, col if isinstance(col, tuple) else rgb(col), stroke=stroke or size * .12, track=size * .02)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def title11(c, u, y=330, size=1.0):
    g = cairo.LinearGradient(0, y - 80, 0, y + 140); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, popk(u, .26, 1.5)) * size, 960, y, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, y - 80, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, y + 125, 220, source=g, stroke=24, track=2)
RECUT = {'h2': {5: 6}, 'a3': {32: 30}, 'b2': {8: 7}, 'b5': {11: 10}, 'c5': {23: 24}, 'c6': {8: 9}, 'd2': {13: None}, 'd6': {23: None}, 'l29': {8: 7, 16: 15}, 'l30': {5: 4}, 'e7': {18: 19}, 'm6': {5: 4}}
CH = recut(CH, RECUT) if RECUT else CH
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('nights', {k: round(v, 1) for k, v in CS.items()})
