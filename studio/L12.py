"""Long 12, put together: every shot, the night, the time, the mailbox, captions. Timeline: L12_base.py. Shots: L12_a.py to L12_e.py. Set pieces: islekit.py, pagekit.py, idakit.py, roomkit12.py, L12_set.py. The letters: L12_mail.py."""
import sys
from L12_set import *
from follow import subscribe_card
from longform import fact_tag, chapters_text
SHOTS = []; NOHUD, FACTS = set(), []
for part in 'abcdefg':
    try: m = __import__(f'L12_{part}')
    except ModuleNotFoundError as e:
        if e.name != f'L12_{part}': raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part.upper()}'); NOHUD |= set(getattr(m, 'NOHUD', ())); FACTS += list(getattr(m, 'FACTS', ()))
SHOTS = sorted(SHOTS, key=lambda q: q[0]); STARTS = [a for a, _ in SHOTS] + [TOTAL]
assert all(b - a > .2 for a, b in zip(STARTS, STARTS[1:])), [(f.__name__, round(b - a, 2)) for (a, f), b in zip(SHOTS, STARTS[1:]) if b - a <= .2]
def draw(c, t):
    SUNNY[0] = ease(ramp(t, CS[8] + 1.4, CS[8] + 2.6)) if t >= CS[8] else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; c.set_source_rgb(.02, .02, .06); c.paint(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); nm = f.__name__
    if nm not in NOHUD and not nm.endswith('_card'): hud12(c, t)
    if 'm5' in L and t > S0('m5') - 1: e = len(L['m5'].words) - 1; subscribe_card(c, t - A('m5', e) + .15, S1('m5') + .70 - A('m5', e) + .15)
    draw_caption(c, CH, t, hide=('title', 'i9'))
CHAPTERS = [(0, 'Somebody writes back'), (CS[1], "Night 1: Far Enough"), (CS[2], 'Night 2: What are the odds'), (CS[3], 'Night 3: Under the house'), (CS[4], 'Night 4: The O'), (CS[5], 'Night 5: The light from the side'), (CS[6], 'Night 6: Except crab'), (CS[7], 'Night 7: The switch'), (CS[8], 'Morning')]
if __name__ == '__main__':
    durs = [b - a for a, b in zip(STARTS, STARTS[1:])]; print(f'length {TOTAL:.1f} s ({int(TOTAL // 60)}:{int(TOTAL % 60):02d}), {len(SHOTS)} shots, average {sum(durs) / len(durs):.1f} s, longest {max(durs):.1f} s'); m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'info': [print(i, f.__name__, round(a, 2), round(d, 2)) for i, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(chapters_text(CHAPTERS))
    elif m == 'sheet': k = int(sys.argv[2]); q = SHOTS[k * 20:k * 20 + 20]; i0 = k * 20; stills(draw, [lerp(STARTS[i0 + j], STARTS[i0 + j + 1], .62) for j in range(len(q))], f'out/sheet{k}.jpg', 5, .26)
    elif m == 'shots': n = [int(x) for x in sys.argv[3].split(',')]; f = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [.62]; stills(draw, [lerp(STARTS[i], STARTS[i + 1], q) for i in n for q in f], sys.argv[2], len(f) if len(f) > 2 else 3, .42)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .42)
    elif m == 'frame': stills(draw, [float(sys.argv[3])], sys.argv[2], 1, 1.0, 92)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
