"""GL01, "The Lemonade Stand", the first long video. python3 gl01.py sheet 0 (then 1, 2 ...) | shot out.jpg s_name .1,.5,.95 | at out.jpg 1.2 3 | names | chapters"""
import widescreen, sys
from gl01_base import *
import importlib.util as _u
from gl01_a import SA
SHOTS_ = list(SA)
for _m in ('gl01_b', 'gl01_c'):
    if _u.find_spec(_m): _q = __import__(_m); SHOTS_ += _q.SHOTS_B
SHOTS_ = sorted(SHOTS_, key=lambda q: q[0]); play(SHOTS_, TOTAL)
CHAPTERS = [('Five cents short', 0), ('45 cents', A('a1') - .30), ('Every lemon there is', A('b1') - .3), ('She owns the word', A('c1') - .4), ('900 pages', A('e1') - .4), ('The last night of summer', A('f1') - .6), ('41 floors', A('g1') - .4), ('Fifty cents', A('h1') - .4)]
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'names'
    if m == 'sheet': i = int(sys.argv[2]) * 20; T_ = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])][i:i + 20]; wsheet(T_, f'/tmp/s/gl01_{sys.argv[2]}.jpg', 4, .27)
    elif m == 'at': wsheet([float(x) for x in sys.argv[3:]], sys.argv[2], 4, .27)
    elif m == 'shot': n = sys.argv[3].split(','); wsheet([STARTS[i] + (STARTS[i + 1] - STARTS[i]) * float(k) for i in range(len(SHOTS)) if SHOTS[i][1].__name__ in n for k in (sys.argv[4] if len(sys.argv) > 4 else '.1,.5,.95').split(',')], sys.argv[2], 3, .36)
    elif m == 'chapters': [print(f'{int(b // 60)}:{int(b % 60):02d} {a}') for a, b in CHAPTERS]
    else: main('gl01')
