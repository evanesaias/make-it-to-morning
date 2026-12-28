"""Long 7, Stay Put: four nights tied to a buoy that never moves, and every night the lighthouse is somewhere else.
Timeline and the things that pictures and sound (audio_L7.py) both read. The buoy flashes once every four seconds, on the seconds 0, 4, 8 ... of the film, from the first picture to the last (fl(t)); lines that have to hit a flash are moved until they do (`snap` in PLAN)."""
import sys, json
import widescreen
from putkit import *
from assets_ice import ripples, splash, bubble_

G = 4.0                                                     # one flash every four seconds
def timeline7(ep, plan, t0=.08):
    """plan: (key, gap before, hold after[, (word, 'a' or 'z', phase)]): the line waits until that word starts ('a') or ends ('z') at this phase of the four seconds."""
    rows = {r['key']: r for r in json.load(open(f'audio/{ep}/lines.json'))}; L = {}; t = t0; wait = {}
    for key, gap, hold, *snap in plan:
        r = rows[key]; o = Line(); o.key = key; o.who = r['who']; o.t0 = t + gap
        if snap: i, e, ph = snap[0]; q = r['words'][i][1 if e == 'a' else 2]; d = (ph - (o.t0 + q)) % G; o.t0 += d; wait[key] = d
        o.t1 = o.t0 + r['dur']; o.hold = hold; o.words = [(w, o.t0 + a, o.t0 + b) for w, a, b in r['words']]; o.wav = f'audio/{ep}/{key}.wav'; L[key] = o; t = o.t1 + hold; o.at = (lambda o: lambda i: o.words[i][1])(o)
    return L, t, wait
CARD = 1.25      # how long the compass with the number stands there before he says it
PLAN = [('h1', .35, .30), ('h2', .12, .42), ('h3', .10, .42), ('h4', .10, .48), ('h5', .10, .75), ('title', .35, 1.05),
        ('n1a', CARD, .45), ('n1b', .12, .50), ('n1c', .12, 2.20), ('n1d', .15, 1.50), ('n1e', .10, .20, (-1, 'a', .02)), ('c1', .05, .05, (0, 'a', 1.0)), ('c2', .05, .05, (0, 'a', 1.9)), ('c3', .05, .05, (0, 'a', 2.75)), ('c4', .05, .05, (0, 'a', 3.5)), ('n1f', .20, .55, (0, 'a', .75)), ('n1g', .10, .55), ('n1h', .12, .40), ('d1', .10, .40), ('n1i', .08, .40), ('d2', .10, .30), ('n1j', .10, .50), ('d3', .10, .45), ('n1k', .10, .60), ('n1l', .12, 1.30),
        ('n2a', CARD, .60), ('n2b', .15, .75), ('n2c', .15, 1.00), ('n2d', .15, .50), ('n2e', .12, .55), ('n2f', .10, 3.00),
        ('n3a', CARD, .30), ('n3b', .10, .65), ('n3c', .10, .85), ('n3d', .12, .75), ('n3e', .15, 1.05), ('n3f', .20, .75), ('n3g', .15, 1.10), ('n3h', .15, .65), ('n3i', .12, 1.30),
        ('n4a', CARD, .60), ('n4b', .12, .45), ('n4c', .10, .10, (-1, 'z', 3.75)), ('v1', .02, .05, (0, 'a', .42)), ('v2', .02, .05, (0, 'a', .42)), ('v3', 4.0, .05, (0, 'a', .42)), ('n4d', .60, .45), ('n4e', .12, .80), ('n4f', .15, .60), ('n4g', .12, .60), ('n4h', .15, .10, (4, 'z', 3.80)), ('n4i', .10, .10, (0, 'a', .85)), ('n4j', .10, 3.2, (0, 'a', .85)),
        ('n5a', CARD, .45), ('n5b', .12, .55), ('n5c', .12, .65), ('n5d', .10, .75), ('n5e', .12, .55), ('n5f', .12, .70), ('n5g', .12, .60), ('n5h', .20, 1.05), ('n5i', .10, .90), ('n5j', .10, .55), ('n5k', .60, 1.60), ('n5l', .20, .50), ('n5m', .12, .60),
        ('e1', .05, .05, (0, 'a', 1.0)), ('e2', .05, .05, (0, 'a', 1.9)), ('e3', .05, .05, (0, 'a', 2.75)), ('e4', .05, .05, (0, 'a', 3.5)), ('n5n', .30, .05, (-1, 'z', 3.45)), ('n5o', .05, .05, (-1, 'z', 3.45)), ('n5p', .05, .60, (0, 'a', 1.2)), ('n5q', .15, 1.0), ('n5r', .25, 1.0),
        ('m1', .15, 4.6, (-1, 'z', 3.70)), ('m2', .15, 1.9), ('m3', .15, .80), ('d4', .15, .50), ('m4', .12, .70), ('d5', .12, .50), ('m5', .12, .80), ('m6', .15, 1.0), ('m7', .10, 2.9), ('m8', .20, 1.2),
        ('m9', .20, .70), ('m10', .10, .70), ('m11', .15, .75), ('m12', .20, 6.14)]
SAY.update(hush=SUN, pearl=rgb('9FE8E0'))
L, TOTAL, WAIT = timeline7('L7', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {n: S0(k) - CARD for n, k in enumerate(('n1a', 'n2a', 'n3a', 'n4a', 'n5a'), 1)}      # when each number comes up
CH = caption_chunks(L)


# ---------------- what pictures and sound share ----------------
T_SUNK = 348.0                              # the last flash of buoy six, far down
T_OWN = 456.0                               # his own first flash, after "four"
T_DAY6 = S0('m2') + 1.2                     # sunrise: he can put his hat back on
def _pulse(u, on=.44): return min(1.0, u / .05) if u < .05 else 1.0 if u < on else math.exp(-(u - on) * 8.5)
def fl(t):
    """The red light, 0..1, on the seconds 0, 4, 8 ... Buoy six until it lies on the bottom, then he himself."""
    if t < .3: return 1.0      # the very first picture has the light on
    if t < T_SUNK + 3.9 or t >= T_OWN - .01: return _pulse(t % G)
    return 0.0
def beam(t, t0=0.0): return math.pi / 2 + 2 * math.pi * (t - t0) / 8.0      # where the lighthouse points: straight at us at t0, once every eight seconds
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def talk(k, t): return talk_amt(L[k], t) if S0(k) <= t < S1(k) else 0.0
def cam(u, d, a, b): return lerp(a, b, ease(u / d))
def lin(u, d, a, b): return lerp(a, b, clamp(u / d))
def bl(t, s=0.0): q = (t + s) % 3.7; return 1.0 if q < .13 else 0.0      # he blinks
class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x=CX): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def redlight(c, x, y, a, r=1500, amb=.10):
    """The flash falls on everything near it."""
    if a < .01: return
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, .95, .16, .20, .62 * a); g.add_color_stop_rgba(.35, .85, .10, .16, .30 * a); g.add_color_stop_rgba(1, .7, .05, .10, amb * a); c.set_source(g); c.paint(); c.restore()
def float7(w, i, x, t, k=.6): return w.at(i, x, t), w.tilt(i, x, t) * k
def boat_on(i, x, s, t, tod=None, sink=.050, k=.55, dk=None, him=None, dy=0.0, **q):
    """For Sea7.draw: the boat on row i. him: dict for herov on the aft deck, or a function."""
    def fn(c, w):
        y, a = float7(w, i, x, t, k); face = q.get('face', 1); who = q.pop('who', None) or ((lambda c: herov(c, him.get('x', -.17), -.105, him.get('s', .36), lit=max(.55, AMB[0]), facing=him.get('facing', 1), **{z: v for z, v in him.items() if z not in ('x', 's', 'facing')})) if isinstance(him, dict) else him)
        with light_(tod or w.tod, dk): stay7(c, x, y + s * sink + dy, s, t, a * face if face < 0 else a, who=who, **q)
    return i, fn
def buoy_on(i, x, s, t, f=None, tod=None, sink=.02, k=.9, dk=None, bird=None, lean=0.0, dy=0.0, refl=True, **q):
    def fn(c, w):
        y, a = float7(w, i, x, t, k); v = fl(t) if f is None else f
        with light_(tod or w.tod, dk): buoy7(c, x, y + s * sink + dy, s, t, a + lean, v, bird=bird, **q)
        shine7(c, w, x, t, mix(RIB, (1, .6, .55), .4), .75 * v, .22, 18, 5, y0=y + s * .10, y1=min(H + 40, y + s * .9)) if refl and v > .02 else None
    return i, fn
def on_top(t, s=.40, **q): return lambda c: corm7(c, .0, -.935, s, t, **q)      # the bird on his roof
def tie(c, a, b, sag=60, w=11): rope(c, sagline(a, b, sag), w, 'F2C27A')
def num_pop(c, n, x, y, size, u, col=PAPER, life=.85):
    """A count that jumps in and fades."""
    if u < 0 or u > life: return
    k = .7 + .3 * out_back(u / .16, 2.2); al = 1 - ease((u - life + .25) / .25); c.push_group()
    with Cam(c, k, x, y): text(c, str(n), x, y + size * .36, size, col, stroke=size * .09)
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(al)
CH = recut(CH, dict(n1c={13: None}, n1g={18: 16, 28: 26}, n1k={13: None}, n2a={39: 37}, n3d={11: 10}, n3h={49: 48}, n4e={6: None}, n5b={5: 4}, n5f={5: 4}, n5g={10: 8, 15: 14, 36: 35}, n5j={18: None}, n5l={17: 18}, m8={18: 17}, m10={5: None}, m12={5: 4}))      # so that every piece can stand alone
if __name__ == '__main__' and len(sys.argv) < 2:
    for k, *_ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f} {('+%.1f' % WAIT[k]) if k in WAIT else '':5s} " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}')
