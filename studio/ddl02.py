"""Dusty Disasters DL02: Skylab, told as five bets. python3 ddl02.py info | sheet page [n] [where] | at out.jpg t.. | render out t0 t1"""
import sys, os
from ddl02_base import *
import ddl02_base as BASE
SHOTS, SLIDES = [], {}
for part in 'abcd':
    try: m = __import__(f'ddl02_{part}')
    except ModuleNotFoundError: continue
    SHOTS += getattr(m, f'SHOTS_{part}'); SLIDES.update(getattr(m, f'SLIDES_{part}'))
CH = captions(L)
class Film(Show):
    def one(s, c, i, t): a, b = s.STARTS[i], s.STARTS[i + 1]; NOW[0] = t; c.save(); s.SHOTS[i][1](c, t - a, clamp((t - a) / (b - a)), b - a); c.restore()
SHOW = Film(SHOTS, TOTAL, CH, slides=SLIDES, frame=dict(col=RUST, inner=NIGHT, kind='perf')); STARTS, SHOTS, _draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
_last = [None, None, None]
def draw(c, tt):
    """The picture changes 12 times a second; frames in between are copied."""
    ch = next((i for i, q in enumerate(CH) if q['t0'] <= tt < q['t1']), None); key = (hand(tt), ch, ch is not None and tuple(a - .03 <= tt < b + .06 for _, a, b in CH[ch]['words']), ch is not None and tt - CH[ch]['t0'] < .1 and tt)
    if os.environ.get('NOCACHE'): return _draw(c, tt)
    if _last[0] != key:
        if _last[1] is None: _last[1], _last[2] = surface()
        q = _last[2]; q.save(); _draw(q, tt); q.restore(); _last[1].flush(); _last[0] = key
    c.set_source_surface(_last[1]); c.paint()
if os.environ.get('NOCACHE'): draw = _draw
CHAPTERS = [(0, 'The ticket'), (S0('one1') - .4, 'Bet 1: Something will turn up'), (S0('two1') - .4, 'Bet 2: It stays up until 1983'), (S0('thr1') - .4, 'Bet 3: The shuttle will get there'), (S0('fou1') - .4, 'Bet 4: It won’t hurt anybody'), (S0('fiv1') - .4, 'Bet 5: It lands in the sea'), (S0('six1') - .4, 'Just after midnight'), (S0('sev1') - .4, 'Finders keepers'), (S0('end1') - .4, 'The price of a way down')]
if __name__ == '__main__':
    m = sys.argv[1]; durs = [b - a for a, b in zip(STARTS, STARTS[1:])]
    if m == 'info': [print(f'{i:3d} {a:7.2f} {d:5.2f} {f.__name__}') for i, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(TOTAL, len(SHOTS), 'min', min(durs)); [print(f'{int(a // 60)}:{int(a % 60):02d} {s}') for a, s in CHAPTERS]
    if m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .7; stills(draw, [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n], f'out/_dl_{p}.jpg', 3, .34)
    if m == 'shots': stills(draw, [STARTS[int(i)] + durs[int(i)] * float(w) for i in sys.argv[3].split(',') for w in (sys.argv[4].split(',') if len(sys.argv) > 4 else ['.7'])], sys.argv[2], 3, .34)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    if m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
