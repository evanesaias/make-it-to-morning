"""GL04, "No Weirdos". python3 gl04.py sheet 0 (then 1, 2 ...) | shot out.jpg s_name .1,.5,.95 | at out.jpg 1.2 3 | names | chapters"""
from gl04_base import *
import importlib.util as _u
for _m in ('gl04_a', 'gl04_b', 'gl04_c'):
    if _u.find_spec(_m): __import__(_m)
play(sorted(SA, key=lambda q: q[0]), TOTAL)
CHAPTERS = [('Forty dollars', 0), ('No weirdos', A('b1') - .5), ('Rent went up', A('c1') - 1.0), ('Nobody wakes the bear', A('d1') - .5), ('All in favor', A('e1') - .5), ('The basement', A('f1') - .6), ('A good idea', A('g1') - .5), ('On sale', A('h1') - .5)]
if __name__ == '__main__': long_main('gl04', CHAPTERS)
