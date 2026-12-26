"""Long 3: six nights in a life raft, and every night the same ship comes back. She is his own boat, and she never sank.
Timeline and the things that pictures and sound (audio_L3.py) both read: the bell, the light in the window, the flare, the waves."""
import sys
import widescreen
from raftkit import *
from longform import *

CARD = 1.75      # how long a chapter card stands before its line starts
PLAN = [('h1', .45, .12), ('h2', .10, .30), ('h3', .15, .55), ('title', .30, 1.55),
        ('n1a', CARD, .30), ('n1b', .10, .35), ('n1c', .10, 1.15), ('n1d', .15, .55), ('n1e', .10, 1.50), ('n1f', .20, 1.25), ('n1g', .45, .40), ('n1h', .10, .40), ('n1i', .10, .35), ('n1j', .10, .80), ('n1k', .10, .40), ('n1l', .10, .60), ('n1m', .25, 3.30), ('n1n', .20, 1.30),
        ('n2a', CARD, .45), ('n2b', .10, .75), ('n2c', .15, .70), ('n2d', .10, .55), ('n2e', .15, .35), ('n2f', .15, .75), ('n2g', .10, 1.30), ('n2h', .15, .70), ('n2i', .35, 1.05),
        ('n3a', CARD, .40), ('n3b', .10, .80), ('n3c', .10, .40), ('n3d', .10, .65), ('n3e', .10, .75), ('n3f', .30, .60), ('n3g', .15, .60), ('n3h', .20, 1.10), ('n3i', .05, 1.20),
        ('n4a', CARD, .50), ('n4b', .10, 1.50), ('n4c', .15, .75), ('g1', .30, .85), ('n4d', .15, .75), ('n4e', .10, .70), ('n4f', .20, 1.10), ('n4g', .15, .70), ('n4h', .20, 1.20),
        ('n5a', CARD, .80), ('n5b', .10, .45), ('n5c', .10, .70), ('n5d', .10, 3.10), ('n5e', .60, 1.30), ('n5f', .15, .75), ('n5g', .20, .70), ('n5h', .10, 1.70), ('n5i', .10, 2.30), ('n5j', .05, 1.00), ('n5k', .20, 1.60),
        ('n6a', CARD, .55), ('n6b', .10, 2.20), ('n6c', .10, 1.10), ('n6d', .15, .50), ('n6e', .20, 1.90), ('n6f', .05, 2.60), ('n6g', .20, .50), ('n6h', .15, 2.60), ('n6i', .35, .55), ('n6j', .10, .50), ('n6k', .10, .80), ('n6l', .10, 1.10), ('n6m', .40, .85), ('g2', .15, .40), ('r1', .05, .70), ('n6n', .15, .60), ('n6o', .15, 1.60),
        ('n7a', .50, .90), ('r2', .40, .55), ('n7b', .20, 1.30), ('n7c', .80, .75), ('n7d', .15, .55), ('n7d2', .05, 1.80), ('n7e', .10, .95), ('n7f', .05, 9.60)]
SAY['hush'] = SUN; SAY['radio'] = rgb('9FF0D8')
L, TOTAL = timeline('L3', PLAN)
A = lambda k, i: L[k].at(i)          # when word i of line k starts
Z = lambda k, i: L[k].words[i][2]    # when word i of line k ends
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
CS = {n: S0(k) - CARD for n, k in enumerate(('n1a', 'n2a', 'n3a', 'n4a', 'n5a', 'n6a'), 1)}   # when each chapter card comes up
CH = recut(caption_chunks(L), dict(n1i={3: None}, n1k={19: 18, 29: 30}, n2d={8: 7}, n3c={5: 4, 21: 20}, n4b={32: 30}, n4h={18: 16}, n5d={13: 15}, n5g={19: 21}, n5h={5: 4}, n6b={5: 3}, n6g={25: [24, 29]}, n6n={19: 18}, n7d={6: 4, 24: 23}))      # so that every piece can stand alone

# ---------------- what pictures and sound share ----------------
BELL = []      # (time, loudness 0..1): in the rhythm of her name, pe-NEL-o-pe
def rings(t0, a=.5, n=4, tag=None): BELL.extend((t0 + d, a * k, tag) for d, k in list(zip((0, .31, .93, 1.24), (.7, 1, .72, .62)))[:n])
rings(S1('n1m') + 1.05, .30, tag='n1'); rings(A('n2c', 7) - .20, .40, tag='n2'); rings(S1('n4b') + .10, .55, tag='n4'); rings(A('n6h', 9) + 1.05, 1.0, tag='up'); rings(A('n7c', 21) - .05, .75, tag='tow'); rings(S1('n7f') + .75, .85, tag='end')
T_BANG = S1('n1c') + .12
EYE = [(A('n3g', 10) - .05, A('n3g', 11) - .05), (A('n3g', 12) - .05, CS[4] - .35)]      # when the window is lit on night three
def eye(t):
    """The light in her window, 0..1: a fridge door that swings with the waves."""
    for a, b in EYE:
        if a <= t < b: return ease((t - a) / .22) * (1 - ease((t - b + .22) / .22))
    return 0.0
def swing(t, per=3.1, on=.55, ph=0.0):
    """The same door on any other night: open for a while, shut for a while."""
    u = ((t + ph) / per) % 1; return ease(u / .08) * (1 - ease((u - on) / .08)) if u < on + .1 else 0.0
FLARE = (A('n2d', 18) - .02, A('n2g', 12) + .10)                                           # the flare burns
def flarelight(t):
    a, b = FLARE
    if t < a: return 0.0
    if t < b: return min(1, (t - a) / .12) * (.93 + .07 * noise(t * 2.2))
    return max(0, 1 - (t - b) / .9) * (.6 + .4 * max(0, math.sin(t * 38)))
T_SPLAT = Z('n3b', 16) + .22
T_FLIP = S1('n5d') + 1.55; T_RIGHT = A('n5f', 21) - .05; T_LIGHTNING = S1('n5h') + .30
BUMPS = (S1('n6b') + .75, S1('n6b') + 1.75)
T_UP = A('n6h', 9)

# ---------------- helpers of this film ----------------
SBOX = (-250, 0, W + 250, H)
class Mir:
    """with Mir(c, x): everything is mirrored left to right about x."""
    def __init__(s, c, x=CX): s.c, s.x = c, x
    def __enter__(s): s.c.save(); s.c.translate(s.x, 0); s.c.scale(-1, 1); s.c.translate(-s.x, 0); return s.c
    def __exit__(s, *a): s.c.restore()
def sea3(c, t, tod, hz=520, ins=(), moon=None, sun=None, clouds=(), glit=None, tw=1.0, **k):
    """Sky, moon or sun, water with things in it. ins: [(row, fn(c, w))]; moon: (x, y, r, phase); sun: (x, y, r)."""
    w = Water(tod, hz, **k); sky3(c, tod, hz, t, clouds, tw)
    if moon: moon3(c, *moon)
    if sun: sun3(c, *sun)
    w.draw(c, t, [(i, (lambda c, fn=fn: fn(c, w))) for i, fn in ins], over=(lambda c, i: path_of_light(c, w, glit[0], t, *glit[1:]) if i == w.n - 4 else None) if glit else None); return w
def raft_on(i, x, s, t, look=(0, 0), mood='calm', sink=.05, hero_=True, tk=1.0, dy=0.0, him=None, rk=None, **k):
    """For sea3: the raft on row i."""
    def fn(c, w):
        y, a = float_(w, i, x, t); who, front = him_in(t, look, mood, **(him or {})) if hero_ else (None, None)
        with light_(w.tod, rk if rk is not None else min(1, .45 + .60 * OC[w.tod]['k'])): raft3(c, x, y + s * sink + dy, s, t, a * tk, who, front=front, **k)
    return i, fn
def ship_on(i, x, s, t, dark=None, sink=.045, tk=.5, own=.16, tod=None, flip=False, **k):
    def fn(c, w):
        y, a = float_(w, i, x, t)
        with light_(tod or w.tod, dark, own) if dark is not None else light_(w.tod):
            if flip:
                with Mir(c, x): penelope(c, x, y + s * sink, s, t, -a * tk, **k)
            else: penelope(c, x, y + s * sink, s, t, a * tk, **k)
    return i, fn
def bow_on(i, x, s, t, dark=None, sink=.055, tk=.4, own=.16, **k):
    def fn(c, w):
        y, a = float_(w, i, x, t)
        with light_(w.tod, dark, own) if dark is not None else light_(w.tod): penfront(c, x, y + s * sink, s, t, a * tk + .02 * math.sin(t * .9), **k)
    return i, fn
def helm(t, mood='calm', look=(0, 0), hands=None, lean=0.0, h=.27, **k):
    """Him at her wheel, for penelope(who=...)."""
    def who(c): herov(c, -.385, -.128, h, hands=hands or ((.10, .10), (.17, .08)), lean=lean, lit=max(.55, AMB[0]), mood=mood, look=look, **k)
    return who
def fade_in(c, u, d=.25, col=(.02, .02, .06)): wash(c, col, 1 - ease(u / d)) if u < d else None
def fade_out(c, u, d, k=.3, col=(.02, .02, .06)): wash(c, col, ease((u - d + k) / k)) if u > d - k else None
def pop(t, a, d=.25, k=1.6): return max(0.0, out_back((t - a) / d, k)) if t > a else 0.0
def tag3(c, s, x, y, size, k=1.0, col=INK, bg=PAPER, rot=0.0, lw=11):
    """A word on a paper label."""
    if k <= .02: return
    w = tw(s, size) + size * .9
    with Cam(c, k, x, y, rot=rot): rr(c, x - w / 2, y - size * .72, w, size * 1.44, size * .36); fill_stroke(c, bg if not isinstance(bg, str) else rgb(bg), lw); text(c, s, x, y + size * .35, size, col if not isinstance(col, str) else rgb(col))
def big_time(c, hm, ap, x, y, z=1.0):
    if z < .02: return
    w1, w2 = tw(hm, 110), tw(ap, 46); w = w1 + 14 + w2; c.save(); c.translate(x, y); c.scale(z, z); rr(c, -w / 2 - 44, -74, w + 88, 148, 74); c.set_source_rgba(*INK, .88); c.fill(); text(c, hm, -w / 2, 39, 110, PAPER, align='l'); text(c, ap, -w / 2 + w1 + 14, 37, 46, SUN, align='l'); c.restore()
def soundrings(c, x, y, t, times, r0=40, v=620, life=1.5, col=PAPER, w=7, a=.7, flat=1.0, arc=(0, 2 * math.pi)):
    """Rings that leave a sounding thing: times = [(when, loudness)]."""
    for t0, k, *_ in times:
        u = t - t0
        if 0 <= u < life: r = r0 + v * u; c.save(); c.translate(x, y); c.scale(1, flat); c.new_path(); c.arc(0, 0, r, *arc); c.restore(); c.set_source_rgba(*col, a * min(1, k + .25) * (1 - u / life) ** 1.4); c.set_line_width(w); c.stroke()
def bellswing(t):
    """How far the bell hangs over right now."""
    v = 0.0
    for t0, k, *_ in BELL:
        u = t - t0
        if 0 <= u < 2.5: v += k * math.exp(-u * 1.5) * math.sin(u * 8.2)
    return max(-1, min(1, v))

if __name__ == '__main__' and len(sys.argv) < 2:
    for k, _, _ in PLAN: o = L[k]; print(f"{k:6s} {o.t0:7.2f} {o.t1:7.2f}  " + ' '.join(f'{i}:{w[0]}' for i, w in enumerate(o.words)))
    print('TOTAL', round(TOTAL, 1), f'{int(TOTAL // 60)}:{int(TOTAL % 60):02d}')
