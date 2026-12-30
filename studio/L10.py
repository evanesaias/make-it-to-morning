"""Long 10, put together: every shot, date and time, the row of empty boxes, captions. Timeline: L10_base.py. Shots: L10_a.py to L10_f.py. Set pieces: leaptrain.py, leapland.py, leapvoid.py, leapfolk.py."""
import sys
from L10_base import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []; NOHUD, FACTS = set(), []
for part in 'abcdefg':
    try: m = __import__(f'L10_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L10_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}'); NOHUD |= set(getattr(m, 'NOHUD', ())); FACTS += list(getattr(m, 'FACTS', ()))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
def hud10(c, t, a=1.0):
    """The date and the time on the left, the last row of February on the right."""
    hm, ap = fmt(minute10(t)); lab = date10(t); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 32 + w1 + 24 + 26 + w2 + 7 + w3 + 30; rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 44 + 32; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if lab == 'MAR 1' and t < A('m1', 12): return
    day = {'FEB 28': 28, 'FEB 29': 29, 'FEB 30': 30, 'FEB 31': 31, 'FEB 32': 32, 'FEB 33': 33}.get(lab, 0); q = 58; wd = 7 * q + 22; x0 = W - 44 - wd; rr(c, x0, 34, wd, 68, 18); c.set_source_rgba(*INK, .80); c.fill()
    if not day: text(c, 'ON TIME', x0 + wd / 2, 83, 42, SUN); return
    for i in range(7):
        n = 28 + i; x = x0 + 11 + i * q; rr(c, x + 3, 42, q - 6, 52, 7)
        if n == day: fillc(c, SUN); k = 1 + .35 * max(0, 1 - (t - CS.get(day - 28, -9)) / .4) if day > 28 else 1; text(c, str(n), x + q / 2, 80, 32 * k, INK)
        elif n < day or n == 28: fillc(c, (1, 1, 1), .16); text(c, str(n), x + q / 2, 80, 30, PAPER); (line(c, [(x + 14, 54), (x + q - 14, 84)], 5, EMBER), line(c, [(x + q - 14, 54), (x + 14, 84)], 5, EMBER)) if n < day else None
        else: c.set_source_rgba(1, 1, 1, .30); c.set_line_width(3); c.stroke()
def draw(c, t):
    SUNNY[0] = ease(ramp(t, T_GOLD, T_GOLD + .7)) if t < S0('m7') - .15 else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.02, .02, .06); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD: hud10(c, t)
    for a, b, src in FACTS: fact_tag(c, t, a, b, src, y=880)
    e = len(L['m3'].words) - 1; subscribe_card(c, t - A('m3', e) + .15, S1('m3') + .85 - A('m3', e) + .15)
    draw_caption(c, CH, t, hide=('title',))
CHAPTERS = [(0, 'There is no February 29'), (S0('a1') - .14, 'A ticket for four dollars'), (CS[1], 'February 29'), (CS[2], 'February 30'), (CS[3], 'February 31'), (CS[4], 'February 32'), (CS[5], 'February 33'), (S0('n5g') - .1, 'Is everybody in?'), (S0('m1') - .3, 'March 1')]
if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(f'{j:3d} {a:7.2f} {d:5.2f} {f.__name__}') for j, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'caps': [print(f"{q['t0']:7.2f} {q['key']:6s} {' '.join(w[0] for w in q['words'])}") for q in CH]
    elif m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .62; ts = [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n]; stills(draw, ts, f'out/_L10_{p}.jpg', 3, .34)
    elif m == 'shots': ids = [int(q) if q.isdigit() else [f.__name__ for _, f in SHOTS].index(q) for q in sys.argv[3].split(',')]; ws = [float(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [STARTS[i] + durs[i] * w for i in ids for w in ws], sys.argv[2], min(4, max(2, len(ws))) if len(ws) > 1 else 3, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
