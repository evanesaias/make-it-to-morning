"""Evan's "he pays more and more" stories (GG129 and on): the girl, her ex, price tags, and the voice that jumps from high to deep."""
import gg_base as GB
from gg_freeze import *
GIRL = dict(skin='C98A5E', hair='241A1E', top='F2C14E', legs='F2C14E', style='long', skirt=True, shoe='FBF7EE'); EX = dict(skin='E3A67A', hair='3A2418', top='3F8A5A', legs='3A4160', style='short', shoe='FBF7EE', wide=1.18); NORMAL = dict(skin='F0C09A', hair='B8763A', top='8FA3B8', legs='5A5E72', style='curl', shoe='C9C2B0')
def girl(M, t=0, **k): return person(M, t, **{**GIRL, **k})
def ex(M, t=0, **k): return person(M, t, **{**EX, **k})
def normal(M, t=0, **k): return person(M, t, **{**NORMAL, **k})
def start(name, SC, HOLD, GAP, hot):
    PLAN = [(k, GAP.get(k, .03), HOLD.get(k, .05)) for k, _, _ in SC.LINES]; L, TOT = timeline(name, PLAN, .03); TOT = round(TOT * 30) / 30; CH.extend(caption_chunks(L)); HOT.update(hot); HOT.update(x for o in L.values() for x in [w[0].upper() for w in o.words] if '$' in x)
    class Voice(dict):
        def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); return rgb('FF4A3A') if o and o.who == 'deep' else d
    GB.COL = Voice(); return L, TOT, lambda key, word, n=0: [a for q, a, _ in L[key].words if word in q.lower()][n]
def pricetag(M, s, u, col='F2F5E8', ink='2F8A4A'):
    """A price tag that slaps in and swings."""
    k = back(ramp(u, 0, .16)); M = M @ RZ(-.12 + .22 * math.exp(-u * 4) * math.sin(u * 16)) @ S(max(.02, k)); put('soft', M @ S(.80, .34, .04), rgb(col)); put('cyl20', M @ T(-.33, 0, .022) @ RX(math.pi / 2) @ S(.030, .01, .030), INK); K.pic(('ptag', s, ink), lambda c: ctext(c, s, 292, 146, min(150, 640 / max(3, len(s))), rgb(ink)), M @ T(.04, 0, .024) @ S(.70, .28, 1), 560, 224, .3)
def run(name, SHOTS_, TOT):
    def clock(f):
        def g(t, u, d): TN[0] = t; return f(t, u, d)
        g.__name__ = f.__name__; return g
    play([(a, clock(f)) for a, f in SHOTS_], TOT)
def hearts(x, y, z, t, n=5): [K.pic('hrt2', lambda c: (c.set_source_rgb(*rgb('FF5A8A')), c.move_to(128, 220), c.curve_to(0, 130, 20, 30, 84, 30), c.curve_to(112, 30, 126, 52, 128, 66), c.curve_to(130, 52, 144, 30, 172, 30), c.curve_to(236, 30, 256, 130, 128, 220), c.fill()), T(x + .20 * math.sin(i * 5 + t), y + .55 * ((t * .7 + i / n) % 1), z) @ S(.13 * (1 - .5 * ((t * .7 + i / n) % 1))), 256, 256, .8) for i in range(n)]
