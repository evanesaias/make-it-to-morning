"""Long 9, put together: every shot, the clock, the number of roofs that are left, the five squares, captions. Timeline: L9_base.py. Shots: L9_a.py to L9_e.py. Set pieces: lakeside.py, rhymefolk.py, rhymesets.py."""
import sys
from L9_base import *
from rhymesets import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []; NOHUD, FACTS = set(), []
for part in 'abcde':
    try: m = __import__(f'L9_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L9_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}'); NOHUD |= set(getattr(m, 'NOHUD', ())); FACTS += list(getattr(m, 'FACTS', ()))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
def label(t): return 'MORNING' if t >= T_SUN else 'NIGHT 4' if t >= CS[4] else 'NIGHT 3' if t >= CS[3] else 'NIGHT 2' if t >= CS[2] else 'NIGHT 1'
def done9(t): return 5 if t >= HOMET + .5 else sum(t >= q for q in (S0('n1h') + .9, Z('m2', 2), T_CHURCH + 2.5, A('n4i', 7) + .4)) if t >= CS[1] else 0
def icon9(c, i, x, y, s, on, t, road):
    """One of the five squares."""
    rr(c, x - s / 2, y - s / 2, s, s, 7); fillc(c, SUN if on else (1, 1, 1), 1 if on else .14); c.save(); c.translate(x, y + s * .02); c.scale(s * .40, s * .40); q = INK if on else (1, 1, 1); a = 1 if on else .62; f = [ccow, ctrout, cbell, cpier if road else ctoad, chome][i]; c.push_group(); f(c, 0, 1, .11); g = c.pop_group(); c.set_source_rgba(*q, a); c.mask(g); c.restore()
def hud9(c, t, a=1.0):
    hm, ap = fmt(minute9(t)); lab = label(t); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 32 + w1 + 24 + 26 + w2 + 7 + w3 + 30; rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 44 + 32; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if t < S0('p3'): n = count9(t); x0 = 44 + wd + 14; wn = tw(str(n), 42); rr(c, x0, 34, wn + 104, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); housechip9(c, x0 + 42, 68, 34, SUN if n > 9 else EMBER); text(c, str(n), x0 + 74, 83, 42, PAPER, align='l')
    k = done9(t); wd = 5 * 56 + 26; rr(c, W - 44 - wd, 34, wd, 68, 20); c.set_source_rgba(*INK, .80); c.fill(); road = t >= A('n4i', 7) + .4
    for i in range(5):
        on = i < k; T0 = [S0('n1h') + .9, Z('m2', 2), T_CHURCH + 2.5, A('n4i', 7) + .4, HOMET + .5][i]; p = 1 + .5 * hopk(clamp((t - T0) / .45) * .999) if t >= T0 else 1; icon9(c, i, W - 44 - wd + 41 + 56 * i, 68, 48 * p, on, t, road)
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T_SUN + .3, T_SUN + 1.9)) if t < CS[6] else (1.0 if t < CS[7] else 0.0)
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.03, .03, .08); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud9(c, t)
    for a, b, src in FACTS: fact_tag(c, t, a, b, src, y=880)
    e2 = len(L['e2'].words) - 1; subscribe_card(c, t - A('e2', e2) + .15, S1('e2') + .75 - A('e2', e2) + .15)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'One for the cow'), (S0('a1') - .14, 'Two weeks ago'), (CS[1], 'Night 1'), (CS[2], 'Night 2'), (CS[3], 'Night 3'), (CS[4], 'Night 4'), (S0('n4n') - .1, 'The way home'), (CS[5], 'Morning'), (CS[7], 'A hundred years later')]
if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'caps': [print(f"{q['t0']:7.2f} {q['key']:6s} {' '.join(w[0] for w in q['words'])}") for q in CH]
    elif m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L9_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) if q.isdigit() else [f.__name__ for _, f in SHOTS].index(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
