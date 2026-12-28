"""GL28, "Somebody's in Your Bathroom". python3 gl28.py sheet 0 (then 1, 2 ...) | shot out.jpg s_name .1,.5,.95 | at out.jpg 1.2 3 | names | chapters"""
import widescreen, sys
from gl28_base import *
import importlib.util as _u
from gl28_a import SA
SHOTS_ = list(SA)
for _m in ('gl28_b', 'gl28_c'):
    if _u.find_spec(_m): SHOTS_ += __import__(_m).SA_
def clock(f):
    def g(t, u, d): TNOW[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
SHOTS_ = [(a, clock(f)) for a, f in sorted(SHOTS_, key=lambda q: q[0])]; play(SHOTS_, TOTAL)
CHAPTERS = [('One minute!', 0), ('Customers only', A('a1') - .3), ('Happy Water Day', A('c1') - .3), ('The grand prize', A('h1') - .3), ('The quietest place there is', A('e1') - .4), ('Not a toilet', A('f1') - .2), ('Four minutes past nine', A('k1') - .5)]
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'names'
    if m == 'sheet': i = int(sys.argv[2]) * 20; T_ = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])][i:i + 20]; wsheet(T_, f'/tmp/s/gl28_{sys.argv[2]}.jpg', 4, .26)
    elif m == 'at': wsheet([float(x) for x in sys.argv[3:]], sys.argv[2], 4, .27)
    elif m == 'shot': n = sys.argv[3].split(','); wsheet([STARTS[i] + (STARTS[i + 1] - STARTS[i]) * float(k) for i in range(len(SHOTS)) if SHOTS[i][1].__name__ in n for k in (sys.argv[4] if len(sys.argv) > 4 else '.1,.5,.95').split(',')], sys.argv[2], 3, .34)
    elif m == 'chapters': [print(f'{int(b // 60)}:{int(b % 60):02d} {a}') for a, b in CHAPTERS]
    else: main('gl28')
