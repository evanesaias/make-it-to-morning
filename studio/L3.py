"""Long 3, put together: every shot, the clock and the distance strip on top, captions. Timeline: L3_base.py. Shots: L3_a.py, L3_b.py, L3_c.py. Set pieces: raftkit.py."""
import sys
from L3_base import *
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L3_{part}')
    except ModuleNotFoundError: continue
    SHOTS += next(getattr(m, n) for n in dir(m) if n.startswith('SHOTS_'))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]

# ---------------- the clock, in minutes since midnight before night one ----------------
D = 1440
KEYS = [(0, 1150), (CS[1], 1125), (S0('n1b'), 1140), (S0('n1c'), 1170), (A('n1c', 4), 1230), (S0('n1d'), 1300), (S0('n1f'), 1312), (S0('n1g') - .352, 1318), (S0('n1g') - .350, 1405), (S0('n1h'), 1412), (S0('n1k'), 1428), (S0('n1m'), D + 25), (CS[2] - .4, D + 195),
        (CS[2], D + 1290 - 960), (S0('n2a') + .3, D + 380), (A('n2a', 6) - .042, D + 420), (A('n2a', 6) - .040, D + 600), (A('n2a', 9) - .042, D + 605), (A('n2a', 9) - .040, D + 720), (S0('n2b'), D + 750), (S0('n2c') - .122, D + 900), (S0('n2c') - .120, D + 1110), (A('n2c', 9), D + 1175), (S0('n2d'), D + 1290), (S0('n2h'), D + 1301), (S0('n2i') - .3, D + 1440), (S0('n2i') - .1, 2 * D + 365), (CS[3] - .002, 2 * D + 375),
        (CS[3], 2 * D + 1270 - 720), (S0('n3a') + .8, 2 * D + 660), (A('n3a', 15), 2 * D + 735), (A('n3a', 31), 2 * D + 750), (S0('n3b'), 2 * D + 780), (S0('n3d'), 2 * D + 850), (S0('n3e'), 2 * D + 930), (S0('n3f') - .252, 2 * D + 1010), (S0('n3f') - .250, 2 * D + 1300), (S0('n3g'), 2 * D + 1372), (CS[4] - .002, 2 * D + 1395),
        (CS[4], 3 * D + 1260), (S0('n4c'), 3 * D + 1300), (S0('n4g'), 3 * D + 1330), (S0('n4h') - .141, 3 * D + 1345), (S0('n4h') + .3, 4 * D + 380), (CS[5] - .002, 4 * D + 392),
        (CS[5], 4 * D + 1160), (A('n5a', 15), 4 * D + 1190), (S0('n5c'), 4 * D + 1196), (S0('n5d'), 4 * D + 1201), (T_FLIP, 4 * D + 1240), (S0('n5g'), 4 * D + 1262), (S0('n5h'), 4 * D + 1300), (S0('n5k'), 4 * D + 1330), (CS[6] - .002, 5 * D + 290),
        (CS[6], 5 * D + 1200), (S0('n6a') + 1.0, 5 * D + 1215), (S0('n6b'), 5 * D + 1395), (S0('n6h'), 5 * D + 1410), (T_UP, 5 * D + 1411), (S0('n6i'), 5 * D + 1414), (S0('n6o'), 5 * D + 1425), (S1('n6o') + 1.0, 5 * D + 1427), (S0('n7a') - .1, 6 * D + 350), (S0('n7a') + 2.0, 6 * D + 366), (S0('r2') - .3, 6 * D + 520), (S0('n7b') + 2.0, 6 * D + 524), (S0('n7c') - .452, 6 * D + 526), (S0('n7c') - .450, 6 * D + 1240), (TOTAL, 6 * D + 1262)]
KEYS = sorted(KEYS); minute = clock(KEYS)
T_SUN = A('n7a', 2)
# how far away the ship is: (when, 1 far .. 0 here, words)
FAR = [(S0('n1n') + 1.6, .97, '? MILES'), (CS[2] + .3, .97, '? MILES'), (A('n2c', 9), .80, '2 MILES'), (A('n2g', 4), .66, '1 MILE'), (S0('n2i') + .3, .97, '?'), (CS[3] + .2, .97, '?'), (A('n3g', 4), .46, 'HALF A MILE'), (CS[4] + .2, .97, '?'), (S0('n4c') - 1.0, .27, '300 FEET'), (A('n4f', 14), .21, '200 FEET'), (A('n4h', 2), .97, '?'), (CS[5] + .2, .97, '?'), (T_LIGHTNING, .10, '50 FEET'), (S0('n5j'), .06, '20 FEET'), (CS[6] + .2, .05, '10 FEET'), (BUMPS[0] - .1, .0, '0 FEET')]
def far(t):
    """Distance, words, and how fresh the news is."""
    d, w, at = .97, '', -9
    for a, q, s in FAR:
        if t >= a: d0 = d; d = lerp(d0, q, ease((t - a) / .7)); w = s; at = a
    return d, w, max(0, 1 - (t - at) / .5)
def strip(c, t, a, left=1.0):
    """NIGHT n and the clock on the left, the ship and the raft on the right."""
    if a <= .01: return
    if a < .999: c.push_group()
    n = max([k for k, q in CS.items() if t >= q - .01], default=1); lab = f'NIGHT {n}' if t < T_SUN else ('MORNING' if t < S0('n7c') - .451 else 'NIGHT 7'); lab = 'DAY 3' if A('n3a', 2) - .1 < t < S0('n3f') - .251 else ('DAY 2' if A('n2a', 2) - .1 < t < S0('n2c') + .8 else lab); hm, ap = fmt(minute(t)); w1 = tw(lab, 40); w2 = tw(hm, 40); w3 = tw(ap, 24); wd = 34 + w1 + 26 + 4 + 24 + w2 + 7 + w3 + 30
    if left > .5: rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); x = 76; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    T0 = FAR[0][0]
    if t > T0:
        k = ease((t - T0) / .5); d, w, new = far(t); home = ease(ramp(t, T_UP, T_UP + 1.2)); lit = eye(t) if t < CS[4] else 0
        if home < .5: tracker(c, W - 44, d, w if d > .02 else '0 FEET', t, k * (1 - 2 * home), 0 if '?' in w else 1, 0, new * .6, lit)
        else: tracker_home(c, W - 44, t, 2 * home - 1)
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def tracker_home(c, x1, t, a):
    """From now on the raft follows her."""
    if a <= .01: return
    w = 330; x0 = x1 - w; c.push_group(); rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); y = 78 + 2 * math.sin(t * 2); line(c, sagline((x0 + 96, 80), (x0 + 205, 78), 9), 4, rgb(ROPE)); miniraft(c, x0 + 76, 78, 40); miniship(c, x0 + 246, y, 38, SUN, 1, 0, True); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
NOHUD = {'s_raft0', 's_same', 's_nolights', 's_noengine', 's_nobody', 's_closer', 's_talk', 's_title'}
NOLEFT = {'card1', 'card2', 'card3', 'card4', 'card5', 'card6', 's_rail', 's_nightpump', 's_jumped', 's_lost', 's_replay'}      # no clock here: the number itself, or something he remembers
END_HUD = S0('n7e') - .5
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T_SUN + .3, T_SUN + 2.2)) if t < S0('n7c') - .451 else 0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f.__name__ not in NOHUD: strip(c, t, ease((t - CS[1] - .1) / .3) * (1 - ease(ramp(t, END_HUD, END_HUD + .5))), 0 if f.__name__ in NOLEFT else 1)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'The same ship')] + [(CS[n], s) for n, s in enumerate(('Night 1: There\'s a bang', 'Night 2: One minute of light', 'Night 3: One window', 'Night 4: There\'s no step for this', 'Night 5: Eleven minutes', 'Night 6: Step three'), 1)] + [(S0('n7a') - .3, 'Morning: Breakfast')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L3.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L3_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
