"""Long 13, put together: every shot, the clock, the count, captions. Timeline: L13_base.py. Shots: L13_a.py to L13_f.py. Set pieces: flapboard.py, snowinn.py, inninside.py, bearfolk.py, snowviews.py, L13_set.py."""
import sys
from L13_set import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []; NOHUD, FACTS = set(), []
for part in 'abcdefg':
    try: m = __import__(f'L13_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L13_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}'); NOHUD |= set(getattr(m, 'NOHUD', ())); FACTS += list(getattr(m, 'FACTS', ()))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
sun13 = keyed([(T_GOLD[0], 0), (T_GOLD[1], 1), (TOTAL, 1)])
def draw(c, t):
    SUNNY[0] = ease(sun13(t)) if t > T_GOLD[0] else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.02, .02, .06); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD and not nm.endswith('_card'): hud13(c, t)
    for a, b, src, *yy in FACTS: fact_tag(c, t, a, b, src, y=yy[0] if yy else 872)
    if t > S0('m4') - 1: e = len(L['m4'].words) - 1; subscribe_card(c, t - A('m4', e) + .15, S1('m4') + .70 - A('m4', e) + .15)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'The computer counts the guests'), (CS[1], 'Night 1: One job'), (CS[2], 'Night 2: Footprints'), (CS[3], 'Night 3: The count'), (B3, 'Behind the door'), (CS[4], 'Night 4: A sign for that'), (CS[5], 'Night 5: Keep the snow out'), (CS[6], 'Morning')]
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info':
        for (a, f), b in zip(SHOTS, STARTS[1:]): print(f'{a:7.2f} {b - a:5.2f}  {f.__name__}')
        print(len(SHOTS), 'shots, average', round(TOTAL / len(SHOTS), 2)); print(chapters_text(CHAPTERS)); print('TOTAL', round(TOTAL, 2))
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.0, float(sys.argv[4]) if len(sys.argv) > 4 else None, crf=16)
    elif m == 'at': stills(draw, [float(q) for q in sys.argv[3:]], sys.argv[2], 4 if len(sys.argv) > 6 else 2, .5)
    elif m == 'shots':
        out, which, fr = sys.argv[2], sys.argv[3], [float(q) for q in (sys.argv[4] if len(sys.argv) > 4 else '.5').split(',')]; idx = [i for q in which.split(',') for i in (range(int(q.split('-')[0]), int(q.split('-')[1]) + 1) if '-' in q else [int(q)])]
        T_ = [lerp(STARTS[i], STARTS[i + 1], k) for i in idx for k in fr]; stills(draw, T_, out, min(6, max(3, len(fr))) if len(fr) > 1 else 5, .40)
    elif m == 'sheet': i = int(sys.argv[2]); stills(draw, [lerp(STARTS[j], STARTS[j + 1], .5) for j in range(i * 20, min(len(SHOTS), i * 20 + 20))], f'out/L13_sheet{i}.jpg', 5, .4)
