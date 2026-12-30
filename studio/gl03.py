"""GL03, "The Heist". python3 gl03.py sheet 0 (then 1, 2 ...) | shot out.jpg s_name .1,.5,.95 | at out.jpg 1.2 3 | names | chapters"""
from gl03_base import *
import importlib.util as _u
for _m in ('gl03_a', 'gl03_b', 'gl03_c'):
    if _u.find_spec(_m): __import__(_m)
play(sorted(SA, key=lambda q: q[0]), TOTAL)
CHAPTERS = [('Eleven steps', 0), ('The crew', A('c1') - .6), ('The dog door', A('h1') - .5), ('The getaway', A('g1') - .1), ('No rush', A('m1') - .5), ('The other way around', A('r1') - .5), ('Pancakes', A('e1') - .4)]
if __name__ == '__main__': long_main('gl03', CHAPTERS)
