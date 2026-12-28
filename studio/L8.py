"""Long 8, put together: every shot, the date and the little curve of the sun on top, captions. Timeline: L8_base.py. Shots: L8_a.py to L8_d.py. Set pieces: polekit.py, polefolk.py, poleroom.py, poleviews.py."""
import sys
from L8_base import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []
for part in 'abcd':
    try: m = __import__(f'L8_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L8_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}')
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
START = {f.__name__: a for a, f in SHOTS}; END = {f.__name__: b for (a, f), b in zip(SHOTS, STARTS[1:])}
S = lambda n, d=1e9: START.get(n, d)
NOHUD, FACTS = set(), []
for part in 'abcd':
    m = sys.modules.get(f'L8_{part}'); NOHUD |= set(getattr(m, 'NOHUD', ())); FACTS += list(getattr(m, 'FACTS', ()))
NOHUD |= {'o_job', 'o_leave', 'o_freezer', 'o_dinners', 'o_sept', 'o_alone', 'o_radio', 'o_title', 'card1', 'card2', 'card3', 'card4', 'card5', 'card6', 'a_contract', 'a_globe', 'a_sunset', 'a_trip', 'a_dark', 'a_every', 'a_notes', 'a_board'}
FACTS += [(A('n1b', 0) + .1, A('n1b', 6) + .4, 'National Science Foundation'), (A('n1b', 19), A('n1b', 25) + .5, 'NOAA'), (A('n1c', 5), A('n1c', 13) + .5, 'NOAA'), (A('n1g', 0) + .3, A('n1g', 10) + .4, 'NOAA'), (A('n1i', 4), A('n1i', 8) + .8, 'NASA')]
def label(t):
    if t >= CS[6]: return 'NIGHT 2'
    if t >= S1('m1') - .3: return 'MORNING'
    return 'NIGHT 1'
def draw(c, t):
    SUNNY[0] = ease(ramp(t, S('f_sun', T_SUNUP) + .8, S('f_sun', T_SUNUP) + 2.6)) if t < CS[6] else (1.0 if t >= S('g_open', T_OPEN) else 0.0)
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.03, .03, .08); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud8(c, label(t), day8(t)); gauge8(c, day8(t) if t < CS[6] else day8(t) - 187)
    for a, b, src in FACTS: fact_tag(c, t, a, b, src, y=880)
    subscribe_card(c, t - A('n5k', 14) + .15, S1('n5k') + .85 - A('n5k', 14) + .15)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'Only one night'), (CS[1], 'Night 1: March'), (CS[2], 'Night 1, still: April and May'), (CS[3], 'Night 1: June'), (CS[4], "Night 1: June's gone"), (CS[5], 'Night 1: July and August'), (S0('m1'), 'Morning'), (CS[6], 'Night 2')]

if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'caps': [print(f"{q['t0']:7.2f} {q['key']:6s} {' '.join(w[0] for w in q['words'])}") for q in CH]
    elif m == 'sheet':      # L8.py sheet <page> [per page] [where in the shot, 0..1]
        p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L8_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) if q.isdigit() else [f.__name__ for _, f in SHOTS].index(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
