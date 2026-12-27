"""Long 6, put together: every shot, the clock and the ribbon on top, captions. Timeline: L6_base.py. Shots: L6_a.py, L6_b.py, L6_c.py. Set pieces: lakekit.py, nightwalk.py."""
import sys
from L6_base import *
from follow import subscribe_card
from longform import fact_tag, chapters_text, stamp
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L6_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L6_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}')
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
START = {f.__name__: a for a, f in SHOTS}; END = {f.__name__: b for (a, f), b in zip(SHOTS, STARTS[1:])}

# ---------------- the clock: minutes since midnight of the day before night four ----------------
D = 1440
def J(t, before, after): return [(t - .002, before), (t, after)]      # a jump that nobody sees: exactly on the cut
hm_ = lambda h, m=0, ap='P': (h % 12 + (12 if ap == 'P' else 0)) * 60 + m
NOON = lambda n: (4 - n) * D      # night four is day 0, night one is day 3
KEYS = [(0, 1307), (CS[4] - .01, 1307)] + J(CS[4], 1307, 1020) + J(START.get('s_died', 2), 1022, 1307) + J(START.get('s_story', 3), 1310, 1080) + J(START.get('s_arrive', 4), 1082, 990) + [(S0('n4h'), 1010), (S0('n4j') - .25, 1018), (S0('n4j') - .2, 1307), (S1('n4k'), 1312)] \
    + J(CS[3], 1312, D + 540) + [(S0('n3b'), D + 600), (S0('n3c'), D + 690), (S1('n3e'), D + 900)] + J(S0('n3f') - .10, D + 905, D + 1390) + [(S1('n3g'), D + 1393), (S1('n3h'), D + 1400)] \
    + J(CS[2], D + 1400, 2 * D + 1306) + [(S0('n2a'), 2 * D + 1307), (S1('n2f'), 2 * D + 1322)] + J(CS[1], 2 * D + 1322, 3 * D + 1010) + [(S0('n1c'), 3 * D + 1100), (S1('n1c'), 3 * D + 1290), (S0('n1d'), 3 * D + 1306), (A('n1d', 8), 3 * D + 1307), (S1('n1j'), 3 * D + 1308), (S1('n1n'), 3 * D + 1318)]
LAST0 = START.get('s_solift', S0('x1'))      # from here on it is last year
KEYS += J(LAST0, 3 * D + 1320, 3 * D + 1307) + [(S0('x3'), 3 * D + 1312), (S0('x5'), 3 * D + 1330), (S0('x6'), 3 * D + 1400), (S1('x7'), 3 * D + 1440), (S0('y1'), 3 * D + 1450), (S1('y1'), 4 * D + 95), (S0('y2'), 4 * D + 100), (S1('y2'), 4 * D + 104), (S0('y3') - .1, 4 * D + 178), (A('y3', 1), 4 * D + 180), (A('y3', 9), 4 * D + 183), (A('y3', 29) - .2, 4 * D + 220), (START.get('s_freeze', S0('z1')) - .002, 4 * D + 220.9), (START.get('s_freeze', S0('z1')), 4 * D + 225), (A('z1', 12), 4 * D + 240), (A('z1', 18), 4 * D + 250), (A('z1', 19), 4 * D + 260), (A('z1', 20), 4 * D + 270), (S0('z2'), 4 * D + 271), (S0('z4'), 4 * D + 272), (S1('z5'), 4 * D + 274), (S0('z6'), 4 * D + 276), (T_THUMP, 4 * D + 278), (S1('z9'), 4 * D + 281), (S1('z10') + 8.0, 4 * D + 288)] + J(S0('m1') - .12, 4 * D + 293, 4 * D + 300) + [(S1('m1'), 4 * D + 330)] + J(S0('m2') - .10, 4 * D + 332, 4 * D + 461) + [(S1('d4'), 4 * D + 463), (S0('m5') - .1, 4 * D + 466), (S1('m5'), 4 * D + 480), (S0('e1'), 4 * D + 481), (S1('d7'), 4 * D + 484), (TOTAL, 4 * D + 484)]
KEYS = sorted(KEYS, key=lambda q: q[0]); minute = clock(KEYS)
YEAR = {'s_died', 's_fieldlight', 's_four', 's_dawn', 's_asks', 's_nobody', 's_islake', 's_prints', 's_bare', 's_song'}      # what he remembers
JUMPS = []      # the whiteout: (when, label, hour) set by L6_b
def label(t, nm):
    if nm in YEAR: return 'LAST YEAR'
    if t >= S0('e1') - .1: return 'MORNING'
    if t >= LAST0: return 'LAST YEAR'
    n = max([1 if False else k for k, q in CS.items() if t >= q - .01 and (k == min([j for j, p in CS.items() if t >= p - .01]))], default=4); return f'NIGHT {n}'
FIX = {'s_died': 1307, 's_fieldlight': 1307, 's_four': 278, 's_dawn': 461, 's_asks': 463, 's_nobody': 463, 's_islake': 464, 's_prints': 466, 's_bare': 467, 's_song': 195}
def pill6(c, x, w): rr(c, x, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill()
def hud6(c, t, nm, a):
    if a <= .01: return
    if a < .999: c.push_group()
    try: W_ = __import__('L6_b').walkhud(t, nm)
    except (ModuleNotFoundError, AttributeError): W_ = None
    lab, mi = (label(t, nm), FIX.get(nm, minute(t))) if not W_ else W_; gl = W_ and mi is None
    hm, ap = fmt(mi) if mi is not None else ('?:??', ''); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 34 + w1 + 26 + 4 + 24 + w2 + (7 + w3 if ap else 0) + 30; pill6(c, 44, wd); x = 76; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    try: right = __import__('L6_c').righthud
    except (ModuleNotFoundError, AttributeError): right = None
    if right: right(c, t, nm)
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
NOHUD = {'s_open', 's_wave', 's_again', 's_copy', 's_title', 'card1', 'card2', 'card3', 'card4', 's_story', 's_slides', 's_947', 's_empty', 's_there', 's_eight', 's_looks', 's_bare', 's_nobody', 's_facea', 's_hello', 's_behind', 's_turn', 's_hook', 's_stormcard', 's_three', 's_vanilla', 's_word', 's_split', 's_rules', 's_boat', 's_spool', 's_coat', 's_core', 's_eyes2', 's_two', 's_co', 's_under', 's_splat2', 's_drv', 's_same', 's_quiet2', 's_nobody2', 's_swan7', 's_leaveswan', 's_home', 's_knowswhen', 's_boots10', 's_dontsay', 's_forty', 's_memory', 's_thank', 's_notyou', 's_notyet', 's_1987', 's_you', 's_ofyou', 's_slides2', 's_next', 's_goes', 's_half', 's_hum1', 's_duet', 's_duet2', 's_lookdown', 's_letgo', 's_leaves', 's_ball', 's_throw', 's_remsnow', 's_bestice', 's_neverfound', 's_drvlooks', 's_sub'}
FACTS = [(A('n3a', 13), S1('n3a') + .3, 'Minnesota DNR'), (S0('n3b'), S1('n3b') + .2, 'Minnesota DNR'), (A('n3e', 13), S1('n3e') - 2.6, 'Minnesota DNR'), (S0('n1b') + .1, S1('n1b') + .2, 'National Weather Service'), (S0('n1l') + .1, A('n1l', 24) + .6, 'Minnesota DNR'), (S0('n1m') + .1, A('n1m', 19) + .5, 'National Weather Service'), (S0('x6') + .1, A('x6', 17) + .6, 'National Weather Service, CDC'), (A('y1', 13), A('y1', 28) + .5, 'National Weather Service'), (A('z2', 6), A('z2', 17) + .6, 'CDC'), (A('m1', 8), A('m1', 19) + .5, 'Minnesota DNR')]
def draw(c, t):
    SUNNY[0] = ease(ramp(t, START.get('s_plow2', 1e9) + .1, START.get('s_plow2', 1e9) + 1.6)) * (t < CS87) if t > S0('m2') - 1 else (1.0 if START.get('s_asks', 1e9) <= t < START.get('s_arrive', 0) else 0.0)
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.03, .03, .08); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud6(c, t, nm, 1.0)
    for a, b, src in FACTS: fact_tag(c, t, a, b, src, y=880)
    subscribe_card(c, t - A('m4', 13) + .1, S1('m4') + .75 - A('m4', 13))
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'It waved first'), (CS[4], 'Night 4: the light on the lake'), (CS[3], 'Night 3: bare footprints'), (CS[2], 'Night 2: say hello'), (CS[1], 'Night 1: the blizzard'), (S0('w1') - .3, 'Whiteout'), (S0('x1') - .2, 'As far as you go'), (S0('z1') - .1, 'Four o\'clock'), (S0('m2') - .1, 'Morning')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L6.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L6_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) if q.isdigit() else [f.__name__ for _, f in SHOTS].index(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
