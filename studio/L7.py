"""Long 7, put together: every shot, the clock, the compass and the four dots on top, captions. Timeline: L7_base.py. Shots: L7_a.py, L7_b.py, L7_c.py. Set pieces: putkit.py."""
import sys
from L7_base import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []
for part in 'abc':
    try: m = __import__(f'L7_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L7_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}')
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
START = {f.__name__: a for a, f in SHOTS}; END = {f.__name__: b for (a, f), b in zip(SHOTS, STARTS[1:])}

# ---------------- the clock: minutes since midnight of the first day ----------------
D = 1440
def J(t, before, after): return [(t - .002, before), (t, after)]      # a jump that nobody sees: exactly on the cut
S = lambda n, d=0.0: START.get(n, d)
KEYS = [(0, 1320)] + J(CS[1], 1320, 1040) + [(S0('n1b'), 1060), (S1('n1b'), 1064)] + J(S('s_out', S0('n1c')), 1064, 1259) + [(A('n1c', 2), 1260), (S1('n1c'), 1261)] + [(S0('n1d'), 1262), (S1('n1d'), 1272)] + J(S('s_drift', S0('n1e')), 1273, 1304) + [(A('n1e', 13), 1330), (S1('n1f'), 1341), (S0('n1h'), 1346), (S1('n1j'), 1350), (S1('n1k'), 1353)] + J(S('s_night', S0('n1l')), 1354, 1425) + [(CS[2] - .01, 1432)] \
    + J(CS[2], 1432, D + 840) + [(S0('n2b'), D + 850), (S1('n2c'), D + 852)] + J(S('s_sundown', S0('n2d')), D + 853, D + 1118) + [(A('n2d', 8), D + 1125)] + J(S('s_comeson', A('n2d', 14)), D + 1130, D + 1190) + [(S1('n2e'), D + 1275), (CS[3] - .01, D + 1290)] \
    + J(CS[3], D + 1290, 2 * D + 1200) + [(S0('n3b'), 2 * D + 1205), (A('n3b', 6), 2 * D + 1265), (S1('n3b'), 2 * D + 1290), (S0('n3c') + 1.0, 2 * D + 1396), (A('n3c', 7) - .1, 2 * D + 1397)] + J(S('s_midnight', S0('n3d')), 2 * D + 1398, 3 * D) + [(S1('n3d'), 3 * D + 1)] + J(S('s_tip', S0('n3e')), 3 * D + 2, 3 * D + 398) + [(S1('n3e'), 3 * D + 402), (S1('n3i'), 3 * D + 418)] \
    + J(CS[4], 3 * D + 418, 3 * D + 1340) + [(S1('n4b'), 3 * D + 1390), (S0('n4c'), 4 * D + 70), (S1('n4c'), 4 * D + 71), (T_UP7 := S0('v3') + .6, 4 * D + 72), (S1('n4d'), 4 * D + 84), (S0('n4e'), 4 * D + 90), (A('n4e', 20), 4 * D + 200)] + J(S('s_straight', S0('n4f')), 4 * D + 230, 4 * D + 352) + [(CS[5] - .01, 4 * D + 362)] \
    + J(CS[5], 4 * D + 362, 5 * D + 20) + [(S0('n5b'), 5 * D + 62), (S1('n5b'), 5 * D + 71), (S0('n5h'), 5 * D + 96), (S0('n5i'), 5 * D + 98), (S1('n5k'), 5 * D + 101), (S0('n5m'), 5 * D + 108), (T_OWN, 5 * D + 111), (S1('n5r'), 5 * D + 118), (S0('m1'), 5 * D + 124), (A('m1', 25), 5 * D + 190), (S1('m1'), 5 * D + 352), (S0('m2') - .1, 5 * D + 380), (S0('m2') + 1.4, 5 * D + 402), (S1('m2'), 5 * D + 428), (S0('m5'), 5 * D + 440), (S1('m8'), 5 * D + 455)] \
    + J(S('s_six', S0('m9')), 5 * D + 456, 5 * D + 1200) + [(S('s_tender', S0('m11')) - .01, 5 * D + 1212)] + J(S('s_tender', S0('m11')), 5 * D + 1212, 6 * D + 720) + [(TOTAL, 6 * D + 1130)]
KEYS = sorted(KEYS, key=lambda q: q[0]); minute = clock(KEYS)
T_WEST, T_SOUTH = A('n2d', 19) - .05, A('n3c', 7) - .05
def bearing(t):
    """Where the lighthouse stands: (degrees, lost 0..1)."""
    b = lerp(360, 270, ease((t - T_WEST) / .5)) if t < CS[3] else lerp(270, 180, ease((t - T_SOUTH) / .4)); l = ease((t - A('n3i', 0)) / .5) if t < CS[5] + .5 else 0
    return (b if t < CS[5] - .5 else 228), l
def label(t):
    if t >= S('s_tender', 1e9): return 'TUESDAY'
    if t >= S('s_six', 1e9): return 'NIGHT 6'
    if t >= S0('m2') - .1: return 'MORNING'
    if S('s_tip', 1e9) <= t < CS[4]: return 'MORNING'
    if CS[2] + 1.5 <= t < S('s_comeson', 1e9): return 'DAY 2'
    return f'NIGHT {max([n for n, q in CS.items() if t >= q - .01], default=1)}'
def hud7(c, t, nm, a=1.0):
    """NIGHT n and the clock on the left; on the right the compass with the lighthouse on its rim, later the four dots he counts."""
    if a <= .01: return
    if a < .999: c.push_group()
    lab, (hm, ap) = label(t), fmt(minute(t)); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 34 + w1 + 54 + w2 + 7 + w3 + 30; rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); x = 76; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if nm not in NOCOMP and (S('s_north', 1e9) + 3 > 0) and (S('s_safe', 1e9) <= t < CS[4] or CS[5] + 1.2 <= t < S0('n5g')):
        b, l = bearing(t); big = 1 + .35 * math.exp(-((t - T_WEST - .3) / .35) ** 2) + .35 * math.exp(-((t - T_SOUTH - .3) / .35) ** 2); k = ease((t - S('s_safe', 1e9)) / .3) if t < CS[2] else 1
        with Cam(c, max(.02, k * big), W - 118, 116): compass7(c, W - 118, 116, 64, b, t, lost=l, lw=5)
    if S0('e1') - .6 <= t < S('s_sunup', S0('m2')):
        k = ease((t - S0('e1') + .6) / .3); c.save(); c.translate(W - 210, 70); c.scale(max(.02, k), max(.02, k)); rr(c, -164, -36, 328, 72, 36); c.set_source_rgba(*INK, .84); c.fill(); q = (t % G) if t < T_OWN or True else 0; nb = [i for i, z in enumerate((1.0, 1.9, 2.75, 3.5)) if q >= z] if t < T_OWN else [i for i, z in enumerate((.8, 1.6, 2.4, 3.2)) if q >= z]
        for i in range(4): c.arc(-118 + 58 * i, 0, 16, 0, 2 * math.pi); (fillc(c, PAPER) if i in nb else fillc(c, (1, 1, 1), .22))
        v = fl(t); glow(c, 122, 0, 60, RIB, .9 * v) if v > .02 else None; c.arc(122, 0, 21, 0, 2 * math.pi); fillc(c, mix(rgb('7A1E2C'), rgb('FF5A5A'), v)); c.restore()
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
NOHUD = {'s_open', 's_else', 's_one', 's_two', 's_three', 's_four', 's_title', 'card1', 'card2', 'card3', 'card4', 'card5', 's_board', 's_law', 's_chained', 's_never', 's_look', 's_teeth', 's_ink1', 's_ink2', 's_ink3', 's_ink4', 's_ink5', 's_tiny', 's_north', 's_west', 's_rule', 's_rule2', 's_both', 's_never3', 's_all', 's_notthere', 's_side', 's_roll', 's_need', 's_drift5', 's_kid', 's_see5', 's_nosee5', 's_rule2', 's_seven', 's_anch', 's_twenty', 's_one7', 's_rhythm', 's_worst', 's_along', 's_tide', 's_hooks', 's_fine', 's_job', 's_toast', 's_sub', 's_key', 's_faces'}
NOCOMP = {'s_tiptoe', 's_abyss', 's_three3', 's_chain', 's_bored', 's_oldchart', 's_window', 's_eyes'}
FACTS = [(A('n1b', 1), A('n1b', 15) + .5, 'U.S. Coast Guard'), (S0('n1d') + .1, A('n1d', 9) + .5, 'State of Maine'), (S0('n1g') + .3, A('n1g', 12) + .5, 'U.S. law: 14 U.S.C. 543'), (A('n1h', 10), A('n1h', 23) + .4, 'U.S. Coast Guard'), (A('n2c', 0) + .2, S1('n2c') + .3, 'U.S. Naval Institute'), (A('n3h', 9), A('n3h', 32) + .6, 'U.S. law: 33 CFR 62.23'), (A('n4d', 8), A('n4d', 47) + .4, 'State of Maine'), (A('n5e', 9), S1('n5e') + .2, 'U.S. Coast Guard'), (A('n5g', 5), A('n5g', 24) + .5, 'Boat-Ed, Maine'), (A('n5m', 8), A('n5m', 21) + .3, 'U.S. law: 33 CFR 62.45')]
def draw(c, t):
    SUNNY[0] = ease(ramp(t, S('s_sunup', 1e9) + .5, S('s_sunup', 1e9) + 2.2)) if t < S('s_six', 1e9) else 1.0 if S('s_tender', 1e9) <= t < S('s_hooks', 1e9) else 0.0
    if CS[2] + 1.6 <= t < S('s_comeson', 0) or S('s_tip', 1e9) <= t < CS[4]: SUNNY[0] = 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.03, .03, .08); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud7(c, t, nm)
    for a, b, src in FACTS: fact_tag(c, t, a, b, src, y=880)
    subscribe_card(c, t - S0('m10') - .15, S1('m10') + .55 - S0('m10') - .15)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'The lighthouse is somewhere else'), (CS[1], 'Night 1: Buoy six'), (CS[2], 'Night 2: On your left'), (CS[3], 'Night 3: Behind you'), (S('s_tip', S0('n3e')), 'Morning: The bottom of the buoy'), (CS[4], 'Night 4: Every four seconds'), (CS[5], 'Night 5: Half an hour from home'), (S0('m2') - .1, 'Morning: The Molars'), (S('s_six', S0('m9')), 'Night 6: Twelve lights')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet':      # L7.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L7_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) if q.isdigit() else [f.__name__ for _, f in SHOTS].index(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
