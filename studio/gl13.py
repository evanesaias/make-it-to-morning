"""GL13, "The Lamp". python3 gl13.py sheet 0 (then 1, 2 ...) | shot out.jpg s_name .1,.5,.95 | at out.jpg 1.2 3 | names | chapters"""
from gl13_base import *
import importlib.util as _u
for _m in ('gl13_a', 'gl13_b', 'gl13_c'):
    if _u.find_spec(_m): __import__(_m)
play(sorted(SA, key=lambda q: q[0]), TOTAL)
CHAPTERS = [('One dollar', 0), ('What does he know?', A('b1') - .5), ('Five bucks', A('c1') - .5), ("It's signed", A('d1') - .4), ('Everything you own', A('e1') - .3), ('Going once', A('f1') - .5), ('What he knew', A('g1') - .8), ('Prove it', A('h1') - .5), ('Saturday', A('i1') - .5)]
if __name__ == '__main__': long_main('gl13', CHAPTERS)
