"""Long 13, Do Not Disturb: five nights alone in a snowed-in ski hotel, and a computer that counts the guests.
Timeline and everything that pictures and sound (audio_L13.py) both read: the board (what stands on it and every single flap, `cells13`), the number of guests, the heart (one beat every 7.5 seconds, THUMPS), how high the snow is outside and inside, the avalanche, the hum, the cannon, the clock."""
import sys, json, random
import widescreen
from leapfolk import *

CARD = 1.50                                  # how long the board stands before somebody speaks
PER = 7.5                                    # her heart: eight beats a minute
PLAN = [('h1', .45, .25), ('c1', .95, .16), ('h2', .10, .40), ('c2', .85, .80), ('c3', .80, .45), ('title', .15, 1.10),
        ('n1a', CARD, .30), ('b1', .12, .50), ('n1b', .12, .45), ('n1c', .12, .35), ('c4', .50, .14), ('n1d', .10, .50), ('n1e', .12, .40), ('n1f', .10, .55), ('n1g', .10, .30), ('c5', .12, .20), ('n1h', .10, .45), ('c6', .30, .60), ('n1i', .12, .35), ('n1k', 1.05, 2.15),
        ('c7', .60, .40), ('n2a', .12, .45), ('n2b', .12, .35), ('n2c', .12, .55), ('n2d', .12, .40), ('n2e', .10, .40), ('n2f', .10, .10), ('c8', .55, .14), ('n2g', .10, .40), ('n2h', .10, .65), ('n2i', .12, .40), ('n2j', .12, .85), ('n2k', .10, .10), ('n2l', 1.55, .60), ('n2m', .20, 1.75),
        ('c9', .60, .40), ('n3a', .12, .55), ('n3b', .12, .45), ('n3c', .12, .50), ('n3d', .15, .60), ('c10', .80, .55), ('n3e', .12, .60), ('c11', .80, .35), ('c12', .75, .70), ('n3f', .12, .55), ('c13', .55, .40), ('n3g', .12, .45), ('n3h', .12, .30), ('n3i', 4.70, 1.25), ('n3j', .35, .10), ('n3k', 6.20, .10), ('n3l', 1.25, .85), ('n3m', .12, .50), ('n3n', .12, .85), ('n3o', .12, .10), ('n3p', 2.10, .45), ('n3q', .12, .50), ('n3r', .12, .45), ('n3s', .12, .55), ('n3t', .12, .60), ('n3u', .15, .95), ('n3v', .12, .55), ('n3w', .15, 1.50),
        ('c14', .60, .45), ('n4a', .12, .45), ('o1', .45, .40), ('n4b', .10, .55), ('o2', .15, .70), ('n4c', .12, .95), ('n4d', .12, .60), ('n4e', .12, .45), ('c15', .25, .02), ('n4f', .55, .60), ('n4g', .12, .10), ('n4h', 4.35, .85),
        ('c16', .60, .45), ('n5a', .12, .45), ('n5b', .12, .55), ('n5c', .12, .40), ('b2', .15, .40), ('n5d', .12, .10), ('n5e', 3.70, .40), ('n5f', .12, .55), ('n5g', .12, 1.55), ('n5h', .15, 1.20), ('n5i', .15, .70), ('n5j', .20, .90), ('n5k', 7.55, 1.35),
        ('m1', .15, .45), ('m2', .12, .70), ('c17', 1.10, .45), ('m3', .12, .45), ('c18', .85, .55), ('m4', .10, .70), ('m5', .12, .55), ('b3', .45, .75), ('m6', .12, .70), ('b4', 1.45, .45), ('m7', .12, .65), ('m8', .75, .40), ('c19', .35, .30), ('c20', .95, .14), ('m9', .10, 3.40)]
SAY.update(hush=SUN, hotel=rgb('7FE0F2'), barb=rgb('FFA07E'), ranger=rgb('A6E37A'))
L, TOTAL = timeline('L13', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
def wd(k, w, n=0, end=False):
    """When the n-th word that begins like w is said in line k (end: when it is over)."""
    q = [i for i, x in enumerate(L[k].words) if x[0].lower().strip('".,!?:;').startswith(w.lower())]; assert len(q) > n, (k, w, [x[0] for x in L[k].words]); return Z(k, q[n]) if end else A(k, q[n])
CS = {1: S0('n1a') - CARD, 2: S0('c7') - .60, 3: S0('c9') - .60, 4: S0('c14') - .60, 5: S0('c16') - .60, 6: S0('m1') - .15}      # where each night begins; 6 is the morning
T_APR = S0('m8') - .75
CH = caption_chunks(L)

# ---------------- her heart ----------------
def _beats(a, b, anchor):
    k0 = math.ceil((a - anchor) / PER - 1e-6); return [anchor + PER * k for k in range(k0, 400) if anchor + PER * k < b]
B1 = S1('n1i') + .40                                                  # the first one that he hears; the next one comes after "seven and a half"
B2 = S1('n2k') + .85                                                  # after "There is no boiler."
B3 = S1('n3j') + .50                                                  # in front of the open door
B4 = S1('n4g') + .75                                                  # the only sound that is left
T_BOOM = S1('n5j') + 3.60                                             # six in the morning
B5 = T_BOOM + 2.55                                                    # and she goes on sleeping
THUMPS = (_beats(1.0, CS[1], S1('h1') - 3.30) + _beats(S0('n1f'), CS[2], B1) + _beats(CS[2], CS[3], B2) + _beats(CS[3], S1('n3h') + .1, S1('n3d') + .30 - PER) + _beats(B3 - .1, CS[4], B3) + _beats(CS[4], CS[5], B4) + _beats(CS[5], S0('m5'), B5))
def beat13(t):
    """1 at the moment of a beat and quickly less: keys on the rack, water in a glass, the light on the fur."""
    q = [t - b for b in THUMPS if 0 <= t - b < 1.2]; return math.exp(-q[-1] * 5.5) if q else 0.0

# ---------------- the board ----------------
NC, NR = 14, 4
def _r(a, b=''): return (a + ' ' * NC)[:NC - len(b)] + b
def _report(head, snow_, lifts, guests): return (_r(head), _r('SNOW', snow_), _r('LIFTS', lifts), _r('GUESTS', guests))
BLANK = (' ' * NC,) * 4
N3 = _report('NIGHT 3', '13 FT', '0', '1')
WARN = (_r('AVALANCHE'), _r('DANGER', 'MAX'), _r('GO TO'), _r('BASEMENT', 'NOW'))
GUN = (_r('TOMORROW', '6 AM'), _r('AVALANCHE'), _r('CONTROL'), _r('WITH A', 'CANNON'))
def _g(rows, n): return rows[:3] + (_r('GUESTS', str(n)),)
APR = _report('APRIL', 'GONE', 'SOON', '5')
T_WARN = S0('c13') - .52
FLIPS = [      # (when, what stands there afterwards, how many flaps a cell makes at most[, rows that turn even if nothing changes])
    (-9.0, _g(N3, ' '), 1), (S1('h1') + .12, N3, 9), (S0('c2') - .74, _g(N3, 2), 8), (S0('c3') - .74, _g(N3, 3), 8),
    (CS[1] - .001, BLANK, 0), (CS[1] + .06, _report('NIGHT 1', '1 FT', '0', '1'), 7), (S0('c4') - .46, _report('NIGHT 1', '1 FT', '0', '1'), 7, (3,)),
    (CS[2] + .04, _report('NIGHT 2', '7 FT', '0', '1'), 7), (S0('c8') - .50, _report('NIGHT 2', '7 FT', '0', '1'), 8, (3,)),
    (CS[3] + .04, N3, 7), (S0('c10') - .74, _g(N3, 2), 8), (S0('c11') - .74, _g(N3, 3), 8), (S0('c12') - .70, _g(N3, 4), 8), (T_WARN, WARN, 6), (S1('n3h') + .3, _g(N3, 4), 6),
    (CS[4] + .04, _report('NIGHT 4', '19 FT', '?', '4'), 7), (B4 + 1.35, GUN, 8),
    (CS[5] + .04, _report('NIGHT 5', '24 FT', 'SHH', '4'), 7),
    (CS[6] - .001, _report('MORNING', 'ENOUGH', 'SOON', '4'), 0), (S0('c17') - .95, _report('MORNING', 'ENOUGH', 'SOON', '5'), 10),
    (T_APR - .001, APR, 0)] + [(wd('c19', 'goodbye', i) + .34, _g(APR, 4 - i), 5) for i in range(4)]
FDT = .068                                   # one flap falls
ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def _seq(k, r, j):
    """The flaps of cell (r, j) in flip number k: (start, [letters])."""
    t0, new, n, *more = FLIPS[k]; old = FLIPS[k - 1][1] if k else BLANK; a, b = old[r][j], new[r][j]
    if n == 0 or (a == b and not (more and r in more[0] and b != ' ' and j > 8)): return None
    R = random.Random(k * 977 + r * 31 + j); m = max(2, n - R.randrange(0, 3)); pool = '0123456789' if (b.isdigit() or a.isdigit()) and n > 6 else ABC; return t0 + .012 * j + .03 * r + R.uniform(0, .05), [a] + [R.choice(pool) for _ in range(m - 1)] + [b]
SEQ = [[[_seq(k, r, j) for j in range(NC)] for r in range(NR)] for k in range(len(FLIPS))]
def cells13(t):
    """For every cell of the board: (letter that leaves, letter that comes, how far it has fallen 0..1)."""
    k = max(i for i, f in enumerate(FLIPS) if f[0] <= t); out = []
    for r in range(NR):
        row = []
        for j in range(NC):
            q = SEQ[k][r][j]; b = FLIPS[k][1][r][j]
            if q is None: row.append((b, b, 1.0)); continue
            u = (t - q[0]) / FDT; m = len(q[1]) - 1
            row.append((q[1][0], q[1][0], 1.0) if u < 0 else (b, b, 1.0) if u >= m else (q[1][int(u)], q[1][int(u) + 1], u - int(u)))
        out.append(row)
    return out
def ticks13():
    """Every flap that falls, for the sound: (when, column)."""
    return sorted((q[0] + FDT * (i + .85), j) for k in SEQ for r in k for j, q in enumerate(r) if q and q[0] > -5 for i in range(len(q[1]) - 1))
def _count():
    out = []
    for k, f in enumerate(FLIPS):
        q = SEQ[k][3][NC - 1]; v = f[1][3][NC - 1]
        if 'GUESTS' in f[1][3]: out.append((f[0] if q is None else q[0] + FDT * (len(q[1]) - 1), v))
    return out
COUNT = _count()
def guests13(t): return ([v for a, v in COUNT if a <= t] or [' '])[-1]
T_FOUR, T_FIVE = next(a for a, v in COUNT if v == '4' and a > CS[3]), next(a for a, v in COUNT if v == '5')
TWOS = [next(a for a, v in COUNT if v == str(n) and a > CS[3]) for n in (2, 3, 4)]

# ---------------- what else pictures and sound share ----------------
T_BELL = wd('n1f', 'bell') + .02                                      # he rings the bell
T_DARKTUB = wd('n1g', 'off') - .02                                    # the lights go off
T_AV = S1('n3h') + .25                                                # the slab breaks
T_HIT = T_AV + 2.15                                                   # it reaches the hotel
T_SIGNOFF = wd('n3i', 'sign') - .1                                    # the big sign comes off
T_SIGNGO = S1('n3i') - 1.0
LAMPS = [S0('n2m') + 1.95 + .62 * i for i in range(7)]                # the lights in the hallway, one after the other, coming closer
T_HANDLE = S1('n2m') + .55                                            # the handle of room twelve goes down
T_LANT = (B3 + 1.2, B3 + 5.4)                                         # the lantern goes up the fur
T_HUM = (wd('n3o', 'hums') + .15, S0('n3p') + 1.9)                    # they hum
T_SOCK = S1('c15') - .12
T_OPEN = S1('n5d') + .30                                              # the door that he opens himself
T_WALL = T_OPEN + 1.25                                                # the snow comes in
T_BARE = wd('n5g', 'boots', end=True) + .15
T_SUN = wd('m1', 'sun') - .15                                         # the sun comes in
T_GOLD = (wd('m2', 'sun') - .1, wd('m2', 'fifty', end=True))
T_AUTO = S0('c18') - .72                                              # the door opens by itself
QUIET = dict(ice=wd('n4e', 'ice') + .55, lift=wd('n4e', 'elevator') + .5, clocks=wd('n4e', 'clocks') + .28, drip=wd('n4e', 'towel') + .1, voice=T_SOCK)      # when each noise stops
def keyed(K):
    xs, ys = [k[0] for k in K], [k[1] for k in K]; return lambda t: float(np.interp(t, xs, ys))
feet13 = keyed([(0, 13), (CS[1] - .01, 13.2), (CS[1], 1), (S0('n1i'), 2.2), (CS[2] - .01, 4), (CS[2], 7), (CS[3] - .01, 10), (CS[3], 13), (S0('n3d'), 15.5), (T_HIT, 16), (T_HIT + 1.2, 19), (CS[5] - .01, 21), (CS[5], 24), (T_APR - .01, 24), (T_APR, 0), (TOTAL, 0)])      # how high the snow stands at the front door
insnow13 = keyed([(0, 0), (T_WALL, 0), (T_WALL + 1.6, .10), (S0('n5e'), .16), (S0('n5f'), .45), (S0('n5h'), 1.0), (S0('m5'), 1.0), (S0('m7'), .85), (T_APR - .01, .8), (T_APR, 0)])       # how much of it is inside
def shake13(t):
    """How hard the building shakes."""
    return clamp((t - T_HIT + .5) / .5) * math.exp(-max(0, t - T_HIT - .9) * 1.5) if T_HIT - .5 < t < T_HIT + 5 else 0.0

# ---------------- time ----------------
hm13 = lambda h, m=0, d=0: 1440 * d + 60 * h + m
HM = [(0, hm13(1, 56)), (S0('c2') - .3, hm13(2, 0)), (CS[1] - .002, hm13(2, 2)),
      (CS[1], hm13(16, 40)), (S0('n1c'), hm13(16, 52)), (S0('n1f') - .06, hm13(17, 10)), (S0('n1f') - .05, hm13(18, 30)), (S0('n1g'), hm13(21, 40)), (S0('n1i'), hm13(22, 50)), (B1 - .5, hm13(23, 40)), (CS[2] - .002, hm13(23, 58)),
      (CS[2], hm13(7, 0)), (S0('n2c'), hm13(7, 25)), (S0('n2f'), hm13(8, 10)), (S0('n2h') - .15, hm13(8, 14)), (S0('n2h') - .14, hm13(19, 30)), (S0('n2i') - .15, hm13(19, 33)), (S0('n2i') - .14, hm13(22, 40)), (S0('n2j'), hm13(23, 5)), (S0('n2m') - .06, hm13(23, 20)), (S0('n2m') - .05, hm13(3, 12)), (CS[3] - .002, hm13(3, 15)),
      (CS[3], hm13(7, 0)), (S0('n3b') - .06, hm13(7, 20)), (S0('n3b') - .05, hm13(22, 30)), (A('n3c', 0) - .02, hm13(23, 58)), (A('n3c', 0), hm13(0, 0)), (A('n3c', 2) - .02, hm13(0, 2)), (A('n3c', 2), hm13(1, 0)), (S0('n3d') - .01, hm13(1, 58)), (wd('n3d', 'two'), hm13(2, 0)), (T_WARN, hm13(2, 9)), (T_AV, hm13(2, 31)), (S0('n3m'), hm13(2, 40)), (S0('n3t'), hm13(3, 5)), (CS[4] - .002, hm13(3, 40)),
      (CS[4], hm13(7, 0)), (S0('n4a'), hm13(7, 40)), (S0('n4c'), hm13(8, 5)), (S0('n4d') - .01, hm13(20, 10)), (S0('n4e'), hm13(20, 20)), (S0('n4g'), hm13(23, 50)), (B4, hm13(0, 0, 1)), (CS[5] - .002, hm13(0, 6, 1)),
      (CS[5], hm13(7, 0)), (S0('n5b'), hm13(14, 0)), (S0('n5c'), hm13(17, 30)), (S0('n5d'), hm13(18, 0)), (S0('n5e'), hm13(18, 20)), (S0('n5g'), hm13(2, 40, 1)), (S0('n5h'), hm13(5, 30, 1)), (S0('n5j'), hm13(5, 50, 1)), (T_BOOM - .001, hm13(5, 59, 1)), (T_BOOM, hm13(6, 0, 1)), (CS[6] - .002, hm13(6, 1, 1)),
      (CS[6], hm13(7, 20)), (T_SUN, hm13(7, 31)), (S0('m5'), hm13(7, 40)), (S0('m5') + .01, hm13(9, 30)), (S0('m7'), hm13(9, 50)), (T_APR - .002, hm13(10, 0)), (T_APR, hm13(9, 0)), (TOTAL, hm13(9, 12))]
def minute13(t):
    """Minutes of the day. It only runs softly inside a scene; between two scenes it jumps with the cut."""
    for (a, x), (b, y) in zip(HM, HM[1:]):
        if t < b: return lerp(x, y, ramp(t, a, b)) if y >= x else x
    return HM[-1][1]
def night13(t): return 'NIGHT 3' if t < CS[1] else 'APRIL' if t >= T_APR else 'MORNING' if t >= CS[6] else f'NIGHT {max(k for k in range(1, 6) if t >= CS[k])}'

# ---------------- small helpers ----------------
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def popt(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def eas(u, d, a, b): return lerp(a, b, ease(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # somebody blinks
def since(t, T_, d=9.0): q = [t - a for a in T_ if a <= t]; return min(min(q), d) if q else d
def walkk(t, v=1.0, face=1): p = t * 7.0 * v; return dict(feet=((.13 * math.cos(p) * face, -.05 * max(0, math.sin(p))), (-.13 * math.cos(p) * face, -.05 * max(0, -math.sin(p)))), hands=((-.13 * face, .18 + .02 * math.sin(p)), (.16 * face, .13 - .02 * math.sin(p))), facing=face)
def runk(t, v=1.0, face=1): p = t * 12.5 * v; return dict(feet=((.20 * math.cos(p) * face, -.09 * max(0, math.sin(p))), (-.20 * math.cos(p) * face, -.09 * max(0, -math.sin(p)))), hands=((-.20 * face, .06 + .06 * math.sin(p)), (.22 * face, .02 - .06 * math.sin(p))), facing=face, lean=.16 * face)
def boom13(c, s, x, y, size, u, col=SUN, rot=-.08, hold=.9, stroke=None, a0=1.0):
    """A sound as a word, the way comics do it."""
    if u < 0 or u > hold: return
    k = (1 + .8 * (1 - out_cubic(u / .12))) * (1 - .25 * ease((u - hold + .2) / .2)); a = a0 * clamp(u / .04) * (1 - ease((u - hold + .2) / .2)); c.push_group()
    with Cam(c, k, x, y, rot=rot): text(c, s, x, y + size * .35, size, col if isinstance(col, tuple) else rgb(col), stroke=stroke or size * .12, track=size * .02)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def title13(c, u, y=330, size=1.0):
    g = cairo.LinearGradient(0, y - 80, 0, y + 140); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, popk(u, .26, 1.5)) * size, 960, y, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, y - 80, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, y + 125, 220, source=g, stroke=24, track=2)
RECUT = {}
CH = recut(CH, RECUT) if RECUT else CH
if __name__ == '__main__':
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('nights', {k: round(v, 1) for k, v in CS.items()}, 'april', round(T_APR, 1)); print('beats', [round(b, 1) for b in THUMPS]); print('flaps', len(ticks13()), 'count', [(round(a, 2), v) for a, v in COUNT])
