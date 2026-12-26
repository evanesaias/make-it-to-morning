"""Long 4, put together: every shot, the clock and the counters on top, captions. Timeline: L4_base.py. Shots: L4_a.py, L4_b.py, L4_c.py. Set pieces: picklefolk.py, pickletown.py, pickleprops.py, picklecards.py."""
import sys
from L4_base import *
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L4_{part}')
    except ModuleNotFoundError: continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}')
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]

# ---------------- the clock, in minutes since midnight before night one ----------------
D = 1440
KEYS = [(0, 900), (CS[1], 960), (S0('n1b') - .080, 1078), (S0('n1c'), 1105), (S0('n1d') - .102, 1120), (S0('n1d') - .100, 1140), (S0('n1e'), 1160), (T_BLACKOUT, 1200), (S0('n1f'), 1225), (S0('n1h'), 1262), (S0('n1i'), 1330), (CS[2] - .002, D + 40),
        (CS[2], D + 1080), (S0('n2b') - .1, D + 1140), (S0('n2c') - .152, D + 1200), (S0('n2c') - .150, D + 1290), (S0('n2d'), D + 1300), (S0('n2f'), D + 1322), (S0('n2g'), D + 1345), (S0('n2j'), D + 1380), (CS[3] - .002, D + 1400),
        (CS[3], 2 * D + 1200), (S0('n3b'), 2 * D + 1275), (S0('n3c'), 2 * D + 1290), (S0('n3d') - .1, 2 * D + 1360), (A('n3d', 7) - .3, 2 * D + 1531), (S0('n3e'), 2 * D + 1538), (S0('n3g'), 2 * D + 1542), (S0('n3i'), 2 * D + 1552), (CS[4] - .002, 2 * D + 1565),
        (CS[4], 3 * D + 1140), (S0('n4b'), 3 * D + 1170), (A('n4f', 1), 3 * D + 1440), (S0('n4i'), 3 * D + 1470), (S0('n4j'), 3 * D + 1490), (S0('n4m'), 3 * D + 1530), (CS[5] - .002, 3 * D + 1532),
        (CS[5], 4 * D + 1050), (S0('n5b'), 4 * D + 1080), (S0('n5d'), 4 * D + 1090), (S0('n5e'), 4 * D + 1100), (S0('n5f') - .102, 4 * D + 1140), (S0('n5f') - .100, 4 * D + 1290), (S0('n5h'), 4 * D + 1330), (A('n5j', 1), 4 * D + 1440), (A('n5j', 7), 4 * D + 1560), (A('n5j', 14), 4 * D + 1620), (S0('n5k'), 4 * D + 1660), (S0('n5m') - .14, 4 * D + 1760), (S0('n5n') - .12, 4 * D + 1761), (S0('n5p'), 4 * D + 1812), (S0('n5q'), 4 * D + 1818), (S0('n5s'), 4 * D + 1842), (S0('n6a'), 4 * D + 1862), (S1('n6a'), 4 * D + 1866), (S0('d1'), 4 * D + 1870), (S0('n6b'), 4 * D + 1880), (S0('n6e') - .4, 4 * D + 1950), (TOTAL, 4 * D + 1960)]
KEYS = sorted(KEYS); minute = clock(KEYS)
def label(t):
    n = max([k for k, q in CS.items() if t >= q - .01], default=1)
    return f'NIGHT {n}' if t < A('n6a', 2) else 'MORNING'
def hud4(c, t, a, left=1.0, right=1.0):
    """NIGHT n and the clock on the left; on the right who is together, and from the bite on how much of him is human."""
    if a <= .01: return
    if a < .999: c.push_group()
    lab = label(t); hm, ap = fmt(minute(t)); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 34 + w1 + 26 + 4 + 24 + w2 + 7 + w3 + 30
    if left > .5: rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); x = 76; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if right > .5:
        n, new = together(t); mode = 'zombies' if n == 0 else 'together'; k = ease((t - S0('n1b')) / .4); num = 100 if mode == 'zombies' else n
        if t > T_CURE + 1.2: mode, num, new = 'people', 101, max(0, 1 - (t - T_CURE - 1.2) / .55)
        x0 = chip4(c, W - 44, num, t, k, mode, new)
        if T_BITE + .9 < t < T_CURE + 3.5: human4(c, x0 - 16, human(t), t, ease((t - T_BITE - .9) / .3) * (1 - ease((t - T_CURE - 3.1) / .4)))
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
NOHUD = {'s_officers', 's_hundred', 's_rules0', 's_crash', 's_every', 's_bitten', 's_title'}
NOLEFT = {'s_hour', 's_six', 'card1', 'card2', 'card3', 'card4', 'card5', 's_sneeze', 's_leave', 's_onebite', 's_pentagon', 's_two', 's_dontstop'}      # no clock: a card, another day, or a thing that is explained
NORIGHT = {'card1', 'card2', 'card3', 'card4', 'card5', 's_sneeze', 's_leave', 's_phones', 's_onebite', 's_pentagon'}
END_HUD = S0('n6e') - .45
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T_CURE + .6, T_CURE + 2.2)); zombify(turned(t) if t > T_BITE + .9 else 0); HURT[0] = 1.0 if t > A('n5e', 14) else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i])
    if f.__name__ not in NOHUD: hud4(c, t, ease((t - CS[1] - .1) / .3) * (1 - ease(ramp(t, END_HUD, END_HUD + .4))), 0 if f.__name__ in NOLEFT else 1, 0 if f.__name__ in NORIGHT else 1)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'A hundred zombies')] + [(CS[n], s) for n, s in enumerate(('Night 1: The list', 'Night 2: The can opener', 'Night 3: The slowest chase in the world', 'Night 4: You read their fridges', 'Night 5: The parade'), 1)] + [(S0('n6a') - .3, 'Morning: Patients')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L4.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L4_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
