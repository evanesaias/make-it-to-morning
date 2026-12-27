"""Crooked Getaway CL03: Thomas Blood, the perfect guest, 1671. python3 cgl03.py info | sheet page [n] [where] | shots out.jpg 3,4 .2,.7 | at out.jpg t.. | render out t0 t1"""
import sys, os
from cgl03_base import *
SHOTS, TURNS, BARE = [], {}, []
for part in 'abc':
    try: m = __import__(f'cgl03_{part}')
    except ModuleNotFoundError as e:
        if f'cgl03_{part}' not in str(e): raise
        continue
    SHOTS += getattr(m, f'SHOTS_{part}'); TURNS.update(getattr(m, f'TURNS_{part}')); BARE += getattr(m, f'BARE_{part}', [])
CH = captions(L)
class Film(Show):
    def one(s, c, i, t): NOW[0] = t; super().one(c, i, t)
SHOW = Film(SHOTS, TOTAL, CH, turns=TURNS, bare=BARE); STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
CHAPTERS = [(0, 'He had been invited')] + [(S0(k) - .55, s) for k, s in (('wife1', '1. Always bring your wife'), ('gift1', '2. Never come back with empty hands'), ('grace1', '3. Be good company'), ('kids1', '4. Take an interest in the children'), ('early1', '5. Never come too early'))] + [(S0('port1') - .3, 'A crown is hard to carry'), (S0('king1') - .55, '6. Ask for the host'), (S0('pay1') - .55, '7. Never leave with less'), (S0('host1') - .4, 'And what about the host?'), (S0('last1') - .55, 'The last rule')]
if __name__ == '__main__':
    m = sys.argv[1]; durs = [b - a for a, b in zip(STARTS, STARTS[1:])]
    if m == 'info': [print(f'{i:3d} {a:7.2f} {d:5.2f} {f.__name__}') for i, ((a, f), d) in enumerate(zip(SHOTS, durs))]; print(TOTAL, len(SHOTS), 'min', min(durs), 'max', max(durs)); [print(f'{int(a // 60)}:{int(a % 60):02d} {s}') for a, s in CHAPTERS]
    if m == 'sheet': p = int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 12; w = float(sys.argv[4]) if len(sys.argv) > 4 else .75; stills(draw, [a + d * w for a, d in zip(STARTS, durs)][p * n:p * n + n], f'/tmp/cg/s{p}.jpg', 3, .34)
    if m == 'shots': stills(draw, [STARTS[int(i)] + durs[int(i)] * float(w) for i in sys.argv[3].split(',') for w in (sys.argv[4].split(',') if len(sys.argv) > 4 else ['.7'])], sys.argv[2], 3, .34)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .34)
    if m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), crf=12)
