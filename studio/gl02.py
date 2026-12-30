"""GL02, "House Rules". python3 gl02.py sheet 0 (then 1, 2 ...) | shot out.jpg s_name .1,.5,.95 | at out.jpg 1.2 3 | names | chapters"""
import importlib.util as _u
from gl02_base import *
for _m in ('gl02_a', 'gl02_b', 'gl02_c'):
    if _u.find_spec(_m): __import__(_m)
def clock(f):
    def g(t, u, d): TNOW[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
SHOTS_ = [(a, clock(f)) for a, f in sorted(SA, key=lambda q: q[0])]; play(SHOTS_, TOTAL)
CHAPTERS = [('One inch', 0), ('Any other business', A('m1') - .3), ('Dear sir', A('r1') - .3), ('No rules', A('n1') - .3), ('Eleven hundred feet', A('f1') - .4), ('The footnotes', A('q1') - .4), ('Two minutes', A('s1') - .3), ('Six in the morning', A('e1') - .4)]
if __name__ == '__main__': long_main('gl02', CHAPTERS)
