"""Long 11, put together: every shot, the night, the time, his three lights, captions. Timeline: L11_base.py. Shots: L11_a.py to L11_f.py. Set pieces: L11_set.py, caverooms.py, lucykit.py; the light: cavelight.py."""
import sys
from L11_set import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []; NOHUD, FACTS = set(), []
for part in 'abcdefg':
    try: m = __import__(f'L11_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L11_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}'); NOHUD |= set(getattr(m, 'NOHUD', ())); FACTS += list(getattr(m, 'FACTS', ()))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T_GOLD, T_GOLD + .9)) if t >= CS[6] and t < S0('m8') - .15 else (1.0 if t > S0('l48') - .2 else 0.0)
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.02, .02, .06); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud11(c, t)
    for a, b, src in FACTS: fact_tag(c, t, a, b, src, y=880)
    if t > S0('m6') - 1 and 'm6' in L: e = len(L['m6'].words) - 1; subscribe_card(c, t - A('m6', e) + .15, S1('m6') + .85 - A('m6', e) + .15)
    draw_caption(c, CH, t, hide=('title', 'd17'))
CHAPTERS = [(0, "She doesn't know"), (CS[1], 'Night 1: Knock'), (CS[2], 'Night 2: Breath'), (CS[3], 'Night 3: Tk'), (CS[4], 'Night 4: Nothing'), (CS[5], 'Night 5: Shhh'), (CS[6], 'Morning')]
if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'caps': [print(f"{q['t0']:7.2f} {q['key']:6s} {' '.join(w[0] for w in q['words'])}") for q in CH]
    elif m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L11_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) if q.isdigit() else [f.__name__ for _, f in SHOTS].index(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
