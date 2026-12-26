"""Crooked Getaway CL02: Alcatraz, June 1962, and the one guard with a timetable. python3 cgl02.py info | sheet page [n] [where] | shots out.jpg 3,4 .2,.7 | at out.jpg t.. | render out t0 t1"""
import sys, os
from cgl02_base import *
SHOTS, TURNS, BARE = [], {}, []
for part in 'abc':
    try: m = __import__(f'cgl02_{part}')
    except ModuleNotFoundError as e:
        if f'cgl02_{part}' not in str(e): raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part}'); TURNS.update(getattr(m, f'TURNS_{part}')); BARE += getattr(m, f'BARE_{part}', [])
CH = captions(L)
class Film(Show):
    def one(s, c, i, t): NOW[0] = t; super().one(c, i, t)
SHOW = Film(SHOTS, TOTAL, CH, turns=TURNS, bare=BARE); STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
CHAPTERS = [(0, 'The head on the floor'), (S0('rock1') - .4, '1. The best guard on the island'), (S0('men1') - .4, '2. The Tablespoon Trio'), (S0('coat1') - .4, '3. Fifty raincoats'), (S0('night1') - .5, '4. The man who stayed'), (S0('morn1') - .4, '5. Get up for count'), (S0('bay1') - .4, '6. Lost property'), (S0('tide1') - .4, '7. Fifty little boats'), (S0('half1') - .4, '8. Half an hour'), (S0('end1') - .4, 'The report')]
if __name__ == '__main__':
    m = sys.argv[1]; durs = [b - a for a, b in zip(STARTS, STARTS[1:])]
    if m == 'info': [print(f'{i:3d} {a:7.2f} {d:5.2f} {f.__name__}') for i, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(TOTAL, len(SHOTS), 'min', min(durs), 'max', max(durs)); [print(f'{int(a // 60)}:{int(a % 60):02d} {s}') for a, s in CHAPTERS]
    if m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .75; stills(draw, [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n], f'/tmp/cg/s{p}.jpg', 3, .34)
    if m == 'shots': stills(draw, [STARTS[int(i)] + durs[int(i)] * float(w) for i in sys.argv[3].split(',') for w in (sys.argv[4].split(',') if len(sys.argv) > 4 else ['.7'])], sys.argv[2], 3, .34)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    if m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
