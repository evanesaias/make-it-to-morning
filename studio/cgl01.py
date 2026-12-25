"""Crooked Getaway CL01: the diamond hoax of 1872, told with a scale and an ant. python3 cgl01.py info | sheet page [n] [where] | shots out.jpg 3,4 .2,.7 | at out.jpg t.. | render out t0 t1"""
import sys, os
from cgl01_base import *
SHOTS, TURNS, BARE = [], {}, []
for part in 'abc':
    try: m = __import__(f'cgl01_{part}')
    except ModuleNotFoundError as e:
        if f'cgl01_{part}' not in str(e): raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part}'); TURNS.update(getattr(m, f'TURNS_{part}'))
CH = captions(L)
class Film(Show):
    def one(s, c, i, t): NOW[0] = t; super().one(c, i, t)
SHOW = Film(SHOTS, TOTAL, CH, turns=TURNS); STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
CHAPTERS = [(0, 'The witness'), (S0('bag1') - .3, '1. The bag'), (S0('tab1') - .4, '2. The billiard table'), (S0('jew1') - .4, '3. The jeweler'), (S0('eng1') - .4, '4. The engineer'), (S0('trn1') - .4, '5. The man on the train'), (S0('ant1') - .4, '6. The anthill'), (S0('hr1') - .4, '7. Not a single hour'), (S0('who1') - .4, '8. Who did it?'), (S0('end1') - .4, 'Diamond Field')]
if __name__ == '__main__':
    m = sys.argv[1]; durs = [b - a for a, b in zip(STARTS, STARTS[1:])]
    if m == 'info': [print(f'{i:3d} {a:7.2f} {d:5.2f} {f.__name__}') for i, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(TOTAL, len(SHOTS), 'min', min(durs), 'max', max(durs)); [print(f'{int(a // 60)}:{int(a % 60):02d} {s}') for a, s in CHAPTERS]
    if m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .75; stills(draw, [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n], f'out/_cg_{p}.jpg', 3, .34)
    if m == 'shots': stills(draw, [STARTS[int(i)] + durs[int(i)] * float(w) for i in sys.argv[3].split(',') for w in (sys.argv[4].split(',') if len(sys.argv) > 4 else ['.7'])], sys.argv[2], 3, .34)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    if m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
