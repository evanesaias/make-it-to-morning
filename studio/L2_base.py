"""Long 2: five fire towers and a light check at nine. Every night one light fewer, and the last one never says what he thinks it says.
Timeline, and the light signals: BL is the one list that the pictures, the big dashes and dots, and the music (audio_L2.py) all read."""
import sys
import widescreen
from lookout import *
from longform import *

CARD = 1.55      # how long a chapter card stands before its line starts
PLAN = [('h1', .45, .12), ('h2', .10, .75), ('title', .30, 1.75),
        ('n1a', CARD, .30), ('n1b', .10, .45), ('n1c', .10, .50), ('n1d', .10, .75), ('n1e', .10, .45), ('n1f', .15, .55), ('n1g', .10, .75), ('n1h', .30, 3.30), ('n1i', .45, .75),
        ('n1j', .55, .75), ('n1k', .25, .30), ('n1l', .15, .40), ('n1m', .15, .45), ('n1n', .20, 1.15),
        ('n2a', CARD, .30), ('n2b', .10, .45), ('n2c', .10, .75), ('n2d', .10, .60), ('n2e', .15, .50), ('n2e2', .25, .45), ('n2f', .10, 2.55), ('n2g', .10, .95), ('n2h', .10, .45), ('n2i', .20, .85), ('n2j', .15, 1.45),
        ('n3a', CARD, .45), ('n3b', .10, .65), ('n3c', .10, .45), ('n3d', .15, 1.20), ('n3e', .10, .75), ('n3f', .20, .85), ('n3g', .15, .55), ('n3h', .15, 1.05),
        ('n4a', CARD, .65), ('n4b', .10, .55), ('n4c', .10, .45), ('n4d', .20, .55), ('n4e', .15, .55), ('n4f', .15, 1.50),
        ('n5a', CARD, .30), ('n5b', .10, .50), ('n5c', .10, .70), ('n5d', .15, .55), ('n5e', .25, .60), ('n5f', .10, .55), ('n5g', .10, 1.95), ('n5h', .10, .65), ('n5i', .10, 1.15),
        ('n5j', .25, .35), ('r1', .15, .45), ('n5k', .10, .90), ('n5l', .10, .95), ('n5m', .15, .65), ('n5n', .10, .85), ('n5o', .20, 2.30), ('n5p', .10, 7.05),
        ('n5r', .10, .30), ('n5s', .10, .25), ('n5s2', .10, .35), ('n5t', .10, 1.10),
        ('n6a', .45, .55), ('n6b', .15, 1.05), ('n6c', .55, .60), ('n6d', .30, 10.20),
        ('n7a', .60, .55), ('n7b', .15, .60), ('n7c', .15, 4.10), ('n7d', 1.10, .85), ('n7e', .60, .75), ('n7f', 2.00, .75), ('n7g', .20, .65), ('n7h', .25, 3.95), ('f1', .25, .95),
        ('n7i', .15, .95), ('n7j', .30, 9.20)]
SAY['hush'] = SUN; SAY['five'] = TC[5]
L, TOTAL = timeline('L2', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {n: S0(k) - CARD for n, k in enumerate(('n1a', 'n2a', 'n3a', 'n4a', 'n5a'), 1)}   # when each chapter card comes up
CH = caption_chunks(L)

# ---------------- the light signals ----------------
UNIT = {1: .155, 2: .088, 3: .12, 4: .105, 5: .130}      # one dot, in seconds: everybody has his own hand
BL = []
def send(who, t0, word='OK', unit=None, bow=None, tag=None, a=1.0):
    """Tower `who` blinks a word from t0 on. tag: which scene it belongs to. Returns the end."""
    u = unit or UNIT[who]; q = morse(word, u, bow=(who == 4) if bow is None else bow, jit=.22 if who == 2 else 0, seed=len(BL)); b = dict(who=who, t0=t0, t1=t0 + q[-1][1], word=word, q=q, unit=u, tag=tag, a=a); BL.append(b); return b['t1']
# the opening
send(3, A('h1', 14) - .05, unit=.066, tag='h'); [send(n, A('h1', 21) + d, unit=u, tag='h') for n, d, u in ((1, .0, .075), (2, .22, .058), (4, .10, .060), (5, .34, .070))]
send(5, A('h2', 9) - .10, 'GO', .085, tag='h'); send(5, A('h2', 9) + 2.45, 'GO', .085, tag='h')
# night one: the roll call
send(3, S1('n1h') + .10, tag='n1'); send(1, S0('n1j') - .55, tag='n1'); send(2, A('n1k', 2) - .10, tag='n1'); send(4, S0('n1l') + .05, tag='n1'); send(5, S0('n1m') + .10, tag='n1')
# night two
send(3, A('n2i', 2) - .10, unit=.075, tag='n2'); send(2, A('n2i', 4) - .10, unit=.060, tag='n2'); send(4, A('n2i', 7) - .10, unit=.062, tag='n2'); send(5, A('n2i', 10) - .10, unit=.070, tag='n2'); send(3, A('n2j', 0) - .05, unit=.080, tag='n2b')
# night three: from here on the answers are G O
send(3, A('n3f', 2) - .10, unit=.075, tag='n3'); send(4, A('n3g', 1) - .10, 'GO', .098, tag='n3'); send(5, A('n3g', 4) - .10, 'GO', .118, tag='n3')
# night four
send(3, A('n4d', 2) - .10, unit=.075, tag='n4'); _t = A('n4d', 9) - .25
while _t < S0('n5a') - CARD - 1.0: _t = send(5, _t, 'GO', .112, tag='n4') + .95
# night five
_t = A('n5d', 2) - .35
while _t < A('n5e', 0) - 3.2: _t = send(5, _t, 'GO', .112, tag='n5') + .60
T_GO = [A('n5e', i) - .03 for i in range(6)]                                  # the pencil writes what the voice says
BL.append(dict(who=5, t0=T_GO[0], t1=T_GO[5] + .46, word='GO', q=[(a - T_GO[0], a - T_GO[0] + (.15 if i == 2 else .46), '.' if i == 2 else '-', 0 if i < 3 else 1) for i, a in enumerate(T_GO)], unit=.15, tag='pen', a=1.0))
send(3, A('n5i', 1) - .05, 'YOUGO', .050, tag='spell'); send(5, A('n5i', 11) - .20, 'YOUFIRST', .036, tag='spell')
send(3, A('n5k', 18) - .10, 'OK', .100, tag='flip'); send(5, S1('n5l') + .30, 'GO', .100, tag='flip')
send(5, S1('n5p') + 1.05, 'OK', .130, tag='last'); T_LAST = BL[-1]['t0']; T_OUT = BL[-1]['t1'] + .62      # Five says OK. Then the light goes out
# the lake and the gym
send(3, A('n6a', 11) - .33, 'OK', .062, tag='n6'); send(3, A('n6a', 13) - .26, 'OK', .062, tag='n6'); T_MIR = S1('n6d') + .85; send(3, T_MIR, 'OK', .115, tag='mir'); T_REP = BL[-1]['t1'] + 1.55; send(5, T_REP, 'OK', .130, tag='mir')
send(3, S1('n7c') + .10, 'OK', .118, tag='n7'); send(1, S0('n7d') - .95, 'OK', .150, tag='n7'); send(2, S0('n7e') - .30, 'OK', .088, tag='n7'); send(4, A('n7f', 5) + .32 - morse('OK', .105, bow=True)[-1][1] + .0, 'OK', .105, tag='n7'); send(5, S1('n7h') + .25, 'OK', .130, tag='n7')
def flash(n, t, tag=None):
    """How bright the signal lamp of tower n is right now, 0..1. It comes on fast and goes out a little slower, like a real bulb."""
    v = 0.0
    for b in BL:
        if b['who'] != n or not b['t0'] - .1 < t < b['t1'] + .4 or (tag and b['tag'] != tag): continue
        for a, z, *_ in b['q']: a += b['t0']; z += b['t0']; v = max(v, min(1, (t - a) / .022) if a <= t < z else (math.exp(-(t - z) / .045) if t >= z else 0))
    return v
def sig(tag, who, k=0): return [b for b in BL if b['tag'] == tag and b['who'] == who][k]

T_BOOM = Z('n2f', 2) + .10
FLASH = [(A('n2b', 9) + .1, .35, 6), (A('n2b', 16) + .30, .55, 4), (A('n2c', 5) + .28, .70, 3), (A('n2c', 8) + .22, .85, 2.5), (A('n2c', 14) + .1, .45, 3), (A('n2d', 6), .40, 4), (A('n2d', 15) + .2, .6, 3), (A('n2e', 3) - .04, 1.0, 2.2), (S1('n2e') + .06 - 5.0, 1.0, 5.0), (S0('n2f') - .02, 1.0, 1), (T_BOOM, 1.4, 0)]      # when, how bright, seconds until its thunder
def storm(t):
    """How bright the lightning is right now: two or three quick flickers and a fade."""
    v = 0.0
    for a, k, _ in FLASH:
        u = t - a
        if 0 <= u < 1.2: v = max(v, k * (math.exp(-u / .055) + .75 * math.exp(-abs(u - .13) / .035) + .5 * math.exp(-max(0, u - .22) / .16) * (u > .22)))
    return min(1.0, v)
DOGS = [(1010, 905, 1), (330, 850, -1), (1560, 960, 1), (640, 900, 1), (1850, 860, -1), (1240, 1000, -1), (2190, 930, 1), (820, 1010, 1), (1420, 820, -1), (490, 1000, -1), (238, 560, 1)]      # scraps of fog; the eleventh is none

# ---------------- helpers of this film ----------------
class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def he(c, x, y, s, left=False, **k):
    if left:
        with Mir(c, x): return hero(c, x, y, s, **k)
    return hero(c, x, y, s, **k)
def walk(t, k=.13, up=.05, v=7.0): p = t * v; return ((-k * math.cos(p), -up * max(0, math.sin(p))), (k * math.cos(p), -up * max(0, -math.sin(p))))
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None

if __name__ == '__main__' and len(sys.argv) < 2:
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}'); [print(b['who'], b['word'], round(b['t0'], 2), round(b['t1'], 2), b['tag']) for b in BL]
def bigclock(c, hm, ap, x, y, z=1.0):
    """A big time in the picture: 12:00 AM."""
    w1, w2 = tw(hm, 118), tw(ap, 48); w = w1 + 14 + w2; c.save(); c.translate(x, y); c.scale(z, z); rr(c, -w / 2 - 46, -78, w + 92, 156, 78); c.set_source_rgba(*INK, .88); c.fill(); text(c, hm, -w / 2, 42, 118, PAPER, align='l'); text(c, ap, -w / 2 + w1 + 14, 40, 48, SUN, align='l'); c.restore()
def vlook(c, x, y, z):
    """Look() that never leaves the big valley picture."""
    hw, hh = W / 2 / z + 2, H / 2 / z + 2; return Look(c, min(max(x, hw), VW - hw), min(max(y, hh), 1350 - hh), z)
