"""Dusty Disasters DL05: the Olympic marathon of 1904, told by race numbers. python3 ddl05.py info | sheet page [n] [where] | at out.jpg t.. | render out t0 t1"""
import sys, os
from ddl05_base import *
import ddl05_base as BASE
SHOTS, SLIDES = [], {}
for part in 'abcdef':
    try: m = __import__(f'ddl05_{part}')
    except ModuleNotFoundError: continue
    SHOTS += getattr(m, f'SHOTS_{part}'); SLIDES.update(getattr(m, f'SLIDES_{part}'))
CH = captions(L)
class Film(Show):
    def one(s, c, i, t): a, b = s.STARTS[i], s.STARTS[i + 1]; NOW[0] = t; c.save(); s.SHOTS[i][1](c, t - a, clamp((t - a) / (b - a)), b - a); c.restore()
SHOW = Film(SHOTS, TOTAL, CH, slides=SLIDES, frame=FRAME); STARTS, SHOTS, _draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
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
CHAPTERS = [(0, 'One finish line, too many winners'), (S0('sta1') - .4, 'Thirty two men, one well'), (S0('lor1') - .4, 'No. 31: by car'), (S0('car1') - .4, 'No. 3: by peach'), (S0('tau1') - .4, 'Nos. 35 and 36: by way of a dog'), (S0('hic1') - .4, 'No. 20: by hand'), (S0('man1') - .4, 'The man in the car'), (S0('dif1') - .4, 'What is the difference?'), (S0('cor1') - .4, 'No. 7: on foot'), (S0('end1') - .4, 'What a tape is for')]
if __name__ == '__main__':
    m = sys.argv[1]; durs = [b - a for a, b in zip(STARTS, STARTS[1:])]
    if m == 'info': [print(f'{i:3d} {a:7.2f} {d:5.2f} {f.__name__}') for i, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(TOTAL, len(SHOTS), 'min', min(durs)); [print(f'{int(a // 60)}:{int(a % 60):02d} {s}') for a, s in CHAPTERS]
    if m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .7; stills(draw, [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n], f'out/_d5_{p}.jpg', 3, .34)
    if m == 'shots': stills(draw, [STARTS[int(i)] + durs[int(i)] * float(w) for i in sys.argv[3].split(',') for w in (sys.argv[4].split(',') if len(sys.argv) > 4 else ['.7'])], sys.argv[2], 3, .34)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    if m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
