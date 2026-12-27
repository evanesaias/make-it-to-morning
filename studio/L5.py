"""Long 5, put together: every shot, the clock, the heat and the number in line on top, captions. Timeline: L5_base.py. Shots: L5_a.py, L5_b.py, L5_c.py. Set pieces: boothland.py, boothkit.py, boothview.py."""
import sys
from L5_base import *
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L5_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L5_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}')
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
START = {f.__name__: a for a, f in SHOTS}

# ---------------- the clock, in minutes since midnight before night one; how hot it is ----------------
D = 1440
def J(t, before, after): return [(t - .002, before), (t, after)]      # a jump that nobody sees: exactly on the cut
at = lambda k, i=0: (A(k, i) if i else S0(k))
KEYS = [(0, 859), (CS[1], 860)] + J(START.get('s_known', at('n1c')), 893, 895) + [(START.get('s_shortcut2', 1), 900)] + J(START.get('s_sixhours', 2), 904, 1255) + [(A('n1f', 17) - .06, 1258), (A('n1f', 17) - .05, 1259), (S0('n1h'), 1262), (S0('n1k'), 1268), (S1('m1c'), 1290)] + J(START.get('s_whistle', 3), 1295, 1405) + [(S1('n1o'), 1415)] \
    + J(CS[2], 1420, D + 700) + [(S0('n2b'), D + 722), (S1('n2b'), D + 930), (S0('n2d'), D + 950), (S0('n2g') - .13, D + 1000), (S0('n2g') - .128, D + 1090), (S0('n2h'), D + 1110), (A('n2h', 35), D + 1255), (S0('n2i') - .05, D + 1258), (S0('n2i'), D + 1259), (S0('n2k'), D + 1261), (S0('m2a'), D + 1272), (S1('n2n'), D + 1285)] \
    + J(CS[3], D + 1290, 2 * D + 580) + [(S0('n3b'), 2 * D + 600), (S1('n3b'), 2 * D + 690)] + J(S0('n3c') - .10, 2 * D + 692, 2 * D + 1259) + [(S0('n3e'), 2 * D + 1262)] + J(S0('n3f') - .10, 2 * D + 1270, 2 * D + 1355) + [(S0('n3g'), 2 * D + 1362), (A('n3g', 8), 2 * D + 1438), (S0('n3h'), 2 * D + 1445), (S1('n3k'), 2 * D + 1470)] \
    + J(CS[4], 2 * D + 1475, 3 * D + 780) + [(S1('n4a'), 3 * D + 960)] + J(S0('n4b') - .10, 3 * D + 962, 3 * D + 1259) + [(S0('n4g'), 3 * D + 1262), (S0('m4e'), 3 * D + 1264), (S0('n4k'), 3 * D + 1270), (S0('n4l'), 3 * D + 1400), (S0('n4m'), 3 * D + 1480), (S1('n4m'), 4 * D + 350), (S0('l1'), 4 * D + 386), (S0('n5c'), 4 * D + 389), (S0('l4'), 4 * D + 394), (S0('n5f'), 4 * D + 396), (S0('l5'), 4 * D + 512), (S0('p1'), 4 * D + 516), (S1('p1') + 2.3, 4 * D + 517), (TOTAL, 4 * D + 520)]
KEYS = sorted(KEYS, key=lambda q: q[0]); minute = clock(KEYS)
def night5(t): return max([k for k, q in CS.items() if t >= q - .01], default=1)
def label(t):
    m = minute(t); d = int(m // D) + 1; h = m % D
    if t >= S0('p1') - .5: return 'MORNING'
    n = d - 1 if h < 400 else d; return f"{'DAY' if 400 <= h < 1160 else 'NIGHT'} {n}"
def heat(t):
    """Degrees by the hour of the day: 100 at three, 48 before sunrise."""
    h = (minute(t) % D) / 60; return 74 + 26 * math.cos((h - 15) * math.pi / 12) - 4 * (t > S0('n4l')) * ease((t - S0('n4l')) / 2)
def hud5(c, t, a, left=1, right=1):
    if a <= .01: return
    if a < .999: c.push_group()
    lab = label(t); hm, ap = fmt(minute(t)); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 34 + w1 + 26 + 4 + 24 + w2 + 7 + w3 + 30
    if left: rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); x = 76; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if right: (chip5(c, W - 44, line5(t), t, 'line', 1, max(0, 1 - (t - A('m4g', 3)) / .6) if t > A('m4g', 3) else 0) if S0('m4f') - .05 <= t < S0('l1') - .4 and not (START.get('s_cold', 1e9) <= t < START.get('s_queue', 0)) else chip5(c, W - 44, heat(t), t))
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
NOHUD = {'s_lost', 's_booth', 's_ring', 's_pick', 's_beautiful', 's_warranty', 's_title', 'card1', 'card2', 'card3', 'card4', 's_menu', 's_history', 's_bars', 's_real', 's_world', 's_gone', 's_still', 's_straight', 's_never2', 's_wrong4', 's_years', 's_linda', 's_favorite', 's_stay', 's_reads', 's_them', 's_hangsup', 's_where', 's_quiet', 's_sawcar', 's_waited', 's_short', 's_leaves', 's_number1', 's_stunned', 's_finger', 's_tell', 's_good', 's_quit', 's_hoodup', 's_stillwater', 's_gas', 's_last5', 's_center', 's_cards', 's_package', 's_call', 's_plan', 's_last', 's_tagring', 's_tagtalk', 's_taghowl', 's_end', 's_sheriff', 's_bignumber'}
NORIGHT = {'s_drive', 's_eleven', 's_phoneoff', 's_note', 's_rule', 's_heat', 's_queue', 's_press4'}
def draw(c, t):
    SUNNY[0] = ease(ramp(t, S0('l5') - 1.0, S0('p1') - .2)) * (t < CS_TAG)
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.03, .03, .08); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud5(c, t, ease((t - S0('n1a')) / .3), 1, nm not in NORIGHT)
    draw_caption(c, CH, t, hide=('title',))
CS_TAG = S0('t1') - 2.0
CHAPTERS = [(0, "It's ringing"), (CS[1], 'For night one, press one'), (CS[2], 'For night two, press two'), (CS[3], 'For night three, press three'), (CS[4], 'For night four, press four'), (S0('m4e') - .1, 'Please hold'), (S0('p1') - .3, 'Morning: trying to reach you')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L5.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L5_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
