"""Long 6: the light in the blizzard. Four nights at a frozen lake, counted backwards, and night one is Night 1.
Timeline and the things that pictures and sound (audio_L6.py) both read: every wave, every hop, the hum and its missing half, the clock, the lantern, the doors, the smoke, the ribbon."""
import sys
import widescreen
from lakekit import *

class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x=CX): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0

CARD = .55      # how long the sign with the number hangs there before he says it
PLAN = [('h1', .45, .15), ('h2', .15, .40), ('h3', .10, .30), ('h4', .12, .45), ('title', .25, 1.20),
        ('n4a', CARD, .25), ('n4b', .10, .28), ('n4c', .10, .30), ('n4d', .10, .45), ('d1', .10, .65), ('n4e', .10, .45), ('n4f', .10, .45), ('n4g', .12, .45), ('n4h', .10, .30), ('d2', .08, .30), ('n4i', .05, .45), ('d3', .05, .80), ('n4j', .12, .45), ('n4k', .10, .95),
        ('n3a', CARD, .25), ('n3b', .10, .30), ('n3c', .10, .40), ('n3d', .10, .40), ('n3e', .10, .85), ('n3f', .15, .30), ('n3g', .10, .35), ('n3h', .10, .85),
        ('n2a', CARD, .35), ('n2b', .10, .30), ('n2c', .10, .55), ('n2e', .10, .30), ('n2f', .10, 1.05),
        ('n1a', CARD, 1.70), ('n1b', .10, .30), ('n1c', .10, .45), ('n1d', .12, .40), ('n1e', .10, .55), ('n1f', .10, .35), ('p1', .20, .45), ('n1g', .08, .55), ('n1h', .10, .45), ('n1i', .10, .55), ('n1j', .10, 1.15),
        ('n1k', .12, .40), ('n1l', .10, .45), ('n1m', .10, .45), ('n1n', .10, .75),
        ('w1', .55, .55), ('w2', .12, .40), ('w3', .10, 1.55), ('w4', .10, .50), ('w5', .10, .85),
        ('x1', .20, .50), ('x2', .10, .50), ('x3', .10, .55), ('x4', .10, .50), ('x5', .10, .45), ('x6', .10, .55), ('x7', .15, 1.00),
        ('y1', .12, .40), ('y2', .10, .50), ('y3', .10, .70),
        ('z1', .12, .60), ('z2', .10, .35), ('z3', .10, .70), ('z4', .10, .50), ('z5', .10, 4.70), ('z6', .10, .55), ('z7', .10, 1.45), ('z8', .15, .55), ('z9', .10, .55), ('z10', .10, 8.90),
        ('m1', .15, .45), ('m2', .15, .45), ('m3', .10, .35), ('d4', .12, .75), ('m4', .10, .85), ('m5', .10, .85),
        ('e1', .15, .40), ('d5', .10, .50), ('e2', .10, .45), ('d6', .12, .55), ('e3', .10, .75), ('d7', .10, 7.20)]
SAY.update(hush=SUN)
L, TOTAL = timeline('L6', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {4: S0('n4a') - CARD, 3: S0('n3a') - CARD, 2: S0('n2a') - CARD, 1: S0('n1a') - CARD}   # when each number is hung up
CH = caption_chunks(L)

if __name__ == '__main__' and len(sys.argv) < 2:
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); print('gaps', round(sum(a + b for _, a, b in PLAN), 1))
