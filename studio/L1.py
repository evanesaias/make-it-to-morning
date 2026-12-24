"""Long 1, put together: every shot, the week bar on top, captions. Timeline and helpers: L1_base.py. Shots: L1_a.py, L1_b.py, L1_c.py."""
import sys
from L1_base import *
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L1_{part}')
    except ModuleNotFoundError: continue
    SHOTS += next(getattr(m, n) for n in dir(m) if n.startswith('SHOTS_'))
STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]

# ---------------- the clock of the week, in minutes since midnight before night one ----------------
D = 1440
KEYS = [(0, 979), (S0('n1a'), 979), (S0('n1b'), 1000), (S0('n1c'), 1110), (S0('q1'), 1180), (S0('n1g'), 1290), (A('n1g', 11), 1330), (CS[2] - .35, D + 424),
        (CS[2], D + 1265), (S0('r2a'), D + 1282), (S0('a2'), D + 1300), (S0('n2d'), D + 1350), (S0('n2e') - .3, D + 1385), (S0('n2e'), 2 * D + 70), (S1('n2e') + .2, 2 * D + 75), (CS[3] - .35, 2 * D + 424),
        (CS[3], 2 * D + 1092), (S0('n3c'), 2 * D + 1130), (S0('n3d'), 2 * D + 1190), (S0('n3f'), 2 * D + 1300), (S0('n3g'), 2 * D + 1310), (S1('n3g'), 3 * D + 10), (CS[4] - .35, 3 * D + 425),
        (CS[4], 3 * D + 861), (S0('r4'), 3 * D + 880), (S0('q4'), 3 * D + 905), (S0('n4d'), 3 * D + 955), (S0('n4e') + .5, 3 * D + 960), (S0('n4f') - .30, 3 * D + 1000), (S0('n4f') - .05, 4 * D + 240), (CS[5] - .4, 4 * D + 250),
        (CS[5], 4 * D + 1040), (S0('n5a'), 4 * D + 1070), (A('n5a', 8), 4 * D + 1195), (S0('n5c'), 4 * D + 1260), (S0('q5'), 4 * D + 1320), (S0('n5h'), 4 * D + 1334), (S0('n5i') - .50, 4 * D + 1360), (S0('n5i') - .05, 5 * D + 132), (S0('n5k'), 5 * D + 140), (S0('n5l'), 5 * D + 160), (CS[6] - .35, 5 * D + 423),
        (CS[6], 5 * D + 1085), (S0('n6b'), 5 * D + 1120), (S0('n6c2'), 5 * D + 1210), (S0('n6d'), 5 * D + 1290), (S0('n6e') - .35, 5 * D + 1330), (S0('n6e') - .05, 6 * D + 180), (A('n6g', 9), 6 * D + 190), (S0('n6h') - .4, 6 * D + 250), (S0('n6h') + .3, 6 * D + 422), (CS[7] - .05, 6 * D + 424),
        (CS[7], 6 * D + 1245), (A('n7a', 2), 6 * D + 1290), (A('n7a', 11), 7 * D), (S0('n7b'), 7 * D + 15), (S0('n7d'), 7 * D + 60), (S0('n7e'), 7 * D + 90), (A('n7e', 8) - .5, 7 * D + 180), (A('n7e', 8), 7 * D + 421), (S0('n7f'), 7 * D + 424),
        (S0('n8a') - .10, 7 * D + 430), (S0('n8a'), 7 * D + 480), (A('n8a', 2), 7 * D + 484), (A('n8a', 3) - .10, 7 * D + 500), (A('n8a', 3), 7 * D + 540), (S0('n8b') - .3, 7 * D + 560), (S0('n8b'), 7 * D + 584), (S0('n8c'), 7 * D + 590), (S0('n8g'), 7 * D + 640), (TOTAL, 7 * D + 660)]
KEYS = sorted(KEYS); minute = clock(KEYS)
T7 = A('n7e', 13) - .06        # the seventh night turns to gold
def status(t):
    """Night on the clock, nights survived, bundles left, and which moon is turning to gold."""
    n = max([k for k, a in CS.items() if t >= a - .01], default=0); done = max(0, n - 1); pop = None
    if n > 1:
        u = t - CS[n] - .55; done = n - 2 + (u >= 0)
        if 0 <= u < .5: pop = (n - 2, 1 - ease(u / .5))
    if t >= T7: done = 7; u = t - T7; pop = (6, 1 - ease(u / .7)) if u < .7 else None
    wood = {0: 4, 1: 4, 2: 3, 3: 2, 4: 1}.get(n, 0) if not (n == 4 and t > A('n4f', 6)) else 0
    return (8 if t >= S0('n8a') - .1 else n), done, wood, pop
NOHUD = {'s_title', 's_open', 's_gate', 's_four', 's_bookpull', 's_flips', 's_words', 's_R', 's_mile', 's_lefthand', 's_fall', 's_truck'}     # the opening and the looks back have no clock
END_HUD = S0('end') - .2 if 'end' in L else TOTAL
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T7, T7 + 1.2))
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f.__name__ not in NOHUD:
        n, done, wood, pop = status(t); a = ease((t - CS[1]) / .3) * (1 - ease(ramp(t, END_HUD, END_HUD + .4))); hud(c, t, max(1, n), minute(t), done, wood if n < 8 else None, a, 7, pop, low=True)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'Seven nights, four bundles of wood')] + [(CS[n] + .0, s) for n, s in enumerate(('Night 1: One room', 'Night 2: The fridge goes quiet', 'Night 3: Surrounded by water', 'Night 4: The roof', 'Night 5: Three words', 'Night 6: What burns', 'Night 7: The last thing left'), 1)] + [(S0('n8a') - .3, 'Morning: The road')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L1.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L1_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
