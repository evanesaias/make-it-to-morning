"""GL28, "Somebody's in Your Bathroom": timeline, Gary, people and places. Greg looks to +z unless a shot turns him."""
import widescreen
from gg_folk import *
import gg_base as BASE
from gg_base import *
import re, g3d
g3d.fast(K)
from script_gl28 import LINES
GAP = dict(o1=.15, v1=.35, o2=.35, v2=.20, o3=.45, o4=.35, g1=.12, o5=.30, o6=.35, v3=.30, o7=.15, v4=.18, o8=.25, v5=.20, o9=.35, v6=.45, g2=.40, o10=.30, o11=.18, a1=.65, a2=.55, a3=.40, a4=.35, g3=.35, a5=.30, b1=.12, a6=.25, b2=.45, a7=.10, b3=.12, a8=.30, g4=.25, a9=.35, a10=.30, a11=.45, a12=.65, a13=.30, a14=.30, t1=.45, a15=.55, t2=.30, c1=.75, c2=.40, g5=.45, c3=.35, c4=.35, c5=.45, c6=.55, c7=.35, h1=.55, d1=.45, h2=.40, d2=.25, d3=.55, h3=.75, d4=.40, h4=.15, d5=.40, g6=.20, d6=.30, g7=.75, d7=.45, h5=.45, e1=.85, e2=.35, e3=.40, e4=.55, e5=1.90, kv1=.75, e6=.65, g8=.45, e7=.55, e8=.45, e9=.60, g9=1.10, e10=.70, g10=1.10, f1=.30, f2=.55, f3=.55, p1=.25, f4=.25, p2=.25, f5=.35, p3=.20, f6=.30, f7=.95, f8=.35, f9=.35, g11=.35, f10=.25, f11=.45, k1=1.10, k2=.45, k3=.45, g12=3.20, k4=.90, k5=.65, k6=.60, x1=.55, k7=.30, x2=.20, k8=.40, x3=.30, x4=.30, x5=.30, k9=.45, x6=.70, k10=.55, w1=.65, k11=.70, g13=.55, x7=.55)
HOLD = dict(k11=.55, x7=2.1, e9=.5, e10=.6, a12=.2, h5=.5, c3=.2, d7=.2, k6=.1, g12=.5, a2=.35, b1=.35, b2=.15, e6=.5, o11=.25, v6=.25, f9=.3, d4=.0)
PLAN = [(k, GAP.get(k, .25), HOLD.get(k, .08)) for k, _, _ in LINES]
L, TOTAL = timeline('gl28', PLAN, 0); TOTAL = round(TOTAL * 30) / 30
_c = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def A(key, word=None, n=1, end=False):
    """When a word of a line starts (end: ends)."""
    o = L[key]
    if word is None: return o.t1 if end else o.t0
    h = [q for q in o.words if _c(q[0]) == _c(word)]; assert len(h) >= n, (key, word, [q[0] for q in o.words]); return h[n - 1][2 if end else 1]
def talk(key, t, rest='flat', big='yell', small='open'):
    for w, a, b in L[key].words:
        if a - .02 <= t < b: return big if math.sin((t - a) * 23 + 1.2) > -.25 else small
    return rest
def on(t, w, d=.22): return back(ramp(t, w - .06, w - .06 + d))
# ---------- light ----------
IN = dict(sun=(.35, .70, .85), sunc=(.55, .50, .42), ambs=(.60, .58, .60), ambg=(.44, .40, .40), low=rgb('F3E3CC'), high=rgb('E9CFAE'), fogd=0); INB = dict(IN, sun=(.35, .70, -.85)); COOL = dict(sun=(.04, .55, .85), sunc=(.44, .46, .50), ambs=(.62, .66, .74), ambg=(.48, .50, .56), low=rgb('DDE6F2'), high=rgb('BFD0E6'), fogd=0); COOLB = dict(COOL, sun=(.3, .75, -.8))
OUT = dict(sun=(.45, .85, .60), sunc=(.74, .67, .52), ambs=(.50, .55, .66), fogd=.006); OUTB = dict(OUT, sun=(.45, .8, -.6)); RAY = dict(sun=(.30, .70, .85), sunc=(.42, .36, .30), ambs=(.74, .68, .66), ambg=(.58, .50, .48), fogd=0); SHOW = dict(sun=(.2, .8, .7), sunc=(.42, .34, .46), ambs=(.52, .44, .64), ambg=(.38, .28, .46), low=rgb('3A1F5A'), high=rgb('1A0F34'), fogd=0, lampp=(0, 3.2, 1.0), lampc=(.55, .45, .25), lampr=7.0)
SPOT = dict(SHOW, sunc=(.34, .30, .30), ambs=(.42, .37, .50), ambg=(.27, .22, .36), lampp=(0, 3.2, .6), lampc=(.9, .78, .55), lampr=6.5)
EVE = dict(sun=(.75, .42, .45), sunc=(1.0, .70, .42), ambs=(.52, .48, .60), ambg=(.38, .31, .34), low=rgb('FFD09A'), high=rgb('6F8FD8'), fogd=.004); RAINL = dict(sun=(-.3, .8, .7), sunc=(.26, .29, .38), ambs=(.48, .53, .68), ambg=(.33, .36, .46), low=rgb('5A6A86'), high=rgb('39445E'), fogd=.012); LAB = dict(COOL, sun=(.10, .16, .95), sunc=(.40, .40, .42), ambs=(.74, .76, .80), ambg=(.60, .62, .66), low=rgb('EEF3FA'), high=rgb('D4DEEC')); INK_ = dict(RAY, low=INK, high=INK); HALLL = dict(LAB, sunc=(.02, .02, .03), ambs=(.98, .98, 1.0), ambg=(.80, .82, .86)); TUBL = dict(COOL, sun=(-.55, .45, .75), sunc=(.40, .42, .46))
def rays(c1, c2, t=0.0, z=-1.6, y=1.5): put('box', T(0, y, z - .1) @ S(24, 16, .05), rgb(c1), .8); [put('cone', T(0, y, z) @ RZ(a + t * .8) @ T(0, 4.6, 0) @ RX(math.pi) @ S(1.25, 9.2, .02), rgb(c2), .8) for a in np.arange(12) * math.pi / 6]
def shot(eye, to, fov, t, light, a=0.0, **k): x, y = a * math.sin(t * 71), a * math.sin(t * 93 + 1); return cam((eye[0] + x, eye[1] + y, eye[2]), (to[0] + x * .4, to[1] + y * .4, to[2]), fov, t, light, **k)
def punch(u, a, b, d=.16): return lerp(a, b, back(ramp(u, 0, d)))
def yell(t, r=16): return 'yell' if math.sin(t * r) > -.3 else 'open'
def fwalk(ph, w=.26, up=.12): return dict(feet=FEET(ph, w, up), hands=((.28, .84, .06 - .20 * math.sin(ph)), (-.28, .84, .06 + .20 * math.sin(ph))))
def knees(ph): """The walk: knees together, feet out.""" ; s = math.sin(ph); return dict(hip=.72 + .03 * abs(s), feet=((.17, .10 * max(0, s), .08 * s), (-.17, .10 * max(0, -s), -.08 * s)), hands=((.10, .74, .22), (-.10, .74, .22)), lean=.16)
def confetti(u, n=70, y=3.4, w=3.2, z0=-1.6, z1=1.2, seed=5): r = np.random.default_rng(seed); [put('box', T(a, y - ((u * .5 + b) % 1) * y, c) @ RX(u * 6 + a) @ RZ(b * 9) @ S(.06, .09, .004), q) for a, b, c, q in zip(r.uniform(-w, w, n), r.uniform(0, 1, n), r.uniform(z0, z1, n), [RED, GOLD, rgb('4F9BE8'), WHITE, rgb('4DB356')] * n)]
def card(lines, col=rgb('FFF6DF'), ink=RED, sizes=None, w=768, h=480, inks=None):
    def d(c):
        c.set_source_rgb(*col); c.paint(); n = len(lines); z = sizes or [min(h / n * .80, 1.60 * w / max(2, len(s))) for s in lines]; tot = sum(z) * 1.08; y = (h - tot) / 2
        for i, s in enumerate(lines): y += z[i] * 1.08; ctext(c, s, w / 2, y - z[i] * .24, z[i], (inks or [ink] * n)[i])
    return d
def plate(M, lines, w=1.0, h=.6, wood=WOOD, e=0.0, pw=768, **k): put('soft', M @ S(w + .08, h + .08, .04), wood); K.pic(('plate', tuple(lines), w, h), card(lines, w=pw, h=int(pw * h / w), **k), M @ T(0, 0, .026) @ S(w, h, 1), pw, int(pw * h / w), e)
def clockf(M, h): put('cyl20', M @ RX(math.pi / 2) @ S(.82, .06, .82), INK); put('cyl20', M @ T(0, 0, .02) @ RX(math.pi / 2) @ S(.74, .06, .74), WHITE); [put('box', M @ T(0, 0, .056) @ RZ(-i * math.pi / 6) @ T(0, .62, 0) @ S(.05, .13, .01), INK) for i in range(12)]; put('box', M @ T(0, 0, .062) @ RZ(-h * math.pi / 6) @ T(0, .18, 0) @ S(.085, .40, .01), INK); put('box', M @ T(0, 0, .068) @ RZ(-h * 2 * math.pi) @ T(0, .27, 0) @ S(.05, .58, .01), RED)
NINE = 9 + 4 / 60
# ---------- Gary ----------
PCT = [(0, 60), (A('g2'), 65), (A('a3', 'drink'), 70), (A('g3'), 72), (A('a8', 'drink'), 75), (A('g4'), 78), (A('a9'), 80), (A('a13'), 82), (A('c1'), 84), (A('g5'), 86), (A('c5'), 88), (A('c6'), 90), (A('c7'), 92), (A('h1'), 93), (A('g6'), 94), (A('d6'), 95), (A('e1'), 96), (A('e4'), 97), (A('g8'), 98), (A('g10'), 99), (A('f2'), 100), (A('f6'), 102), (A('g11'), 104), (A('k1'), 105)]
TNOW = [0.0]       # the real time of the frame; a shot may draw people at a fixed t, Gary's size and color must not freeze with them
R0 = A('g12') - 3.05; R1 = R0 + 2.5       # when he finally can
def pct(t):
    if R0 <= t: return int(round(105 * (1 - ease(ramp(t, R0, R1)))))
    return [p for a, p in PCT if a <= t][-1]
def gsize(t):
    """How big he is: half his width in the scene. An egg at 60, a beach ball at 94, too much at 104."""
    t = TNOW[0]
    if t >= R0: return lerp(.47, .10, ease(ramp(t, R0, R1)))
    q = [(a, p) for a, p in PCT if a <= t]; p1 = q[-1][1]; p0 = q[-2][1] if len(q) > 1 else p1; p = lerp(p0, p1, min(1.15, on(t, q[-1][0] + .06, .35))); return float(np.interp(p, [60, 65, 72, 80, 88, 94, 98, 100, 105], [.11, .125, .15, .20, .25, .31, .37, .41, .47]))
def gcol(p): return mix(rgb('FFE24A'), rgb('FF8A2A'), clamp((p - 70) / 28)) if p < 99 else mix(rgb('FF8A2A'), rgb('FF4A3A'), clamp((p - 98) / 5))
def gary(M, t, s=None, mouth='smile', brow=.3, by=0, eye=1.05, look_=(0, 0), arms=None, sweat=False, tear=False, col=None, legs=True, wob=1.0, j=0.0, yaw=0.0):
    """A bladder: a water balloon with a face, a knot on top, white gloves and red boots. Stands on y = 0. s is half his width."""
    s = s or gsize(t); c = col or gcol(pct(TNOW[0])); w = .035 * math.sin(t * 7.3) * wob; M = M @ T(j * math.sin(t * 61), 0, 0) @ S(s) @ RY(yaw); lg = .34 if legs else 0; B = M @ T(0, 1.0 + lg, 0) @ RZ(.05 * math.sin(t * 5.1) * wob)
    put('ball2', B @ S(1.06 + w, 1.0 - w, 1.0 + w), c); put('ball2', B @ T(0, -.10, -.02) @ S(1.075 + w, .92 - w, 1.0 + w), mix(c, rgb('FFFFFF'), .10)); put('cone', B @ T(0, 1.02, 0) @ S(.20, .26, .20), mix(c, INK, .12)); ring(B @ T(0, 1.15, 0) @ RX(math.pi / 2), .13, .08, mix(c, INK, .18), 8); put('ball', B @ T(-.42, .56, .62) @ S(.16, .11, .10), WHITE, .5)
    a, b = C.HAIR, C.SKIN; C.HAIR, C.SKIN = rgb('6A3A12'), c; bl = 0.0 if (t % 2.7) < .09 and .4 < eye < 1.2 else eye; q = (round(brow, 1), int(round(by / 4) * 4), round(bl, 1), round(look_[0], 1), round(look_[1], 1), mouth, sweat, False, tear); K.pic(('gary', c) + q, lambda x: face_you(x, *q), B @ T(0, -.04, .02) @ S(1.09 + w, 1.0 - w, 1.03 + w), face=True); C.HAIR, C.SKIN = a, b
    if legs: [(put('cyl', M @ along((x * .36, .55, 0), (x * .40, .16, .05), .09), INK), put('soft', M @ T(x * .40, .11, .16) @ S(.36, .22, .56), RED)) for x in (1, -1)]
    for x, h in zip((1, -1), arms or ((1.35, .75 + .10 * math.sin(t * 6), .45), (-1.35, .75 - .10 * math.sin(t * 6), .45))): p = (x * .98, 1.05 + lg, .10); e, z = ik(p, (h[0], h[1] + lg, h[2]), .55, .55, (x, -.5, 0)); put('cyl', M @ along(p, e, .075), INK); put('cyl', M @ along(e, z, .075), INK); put('ball2', M @ T(*z) @ S(.20), WHITE)
    return B
def panic(t, k=1.0): """His arms, waving.""" ; return ((1.25 + .2 * math.sin(t * 19), 1.9 + .35 * math.sin(t * 23) * k, .4), (-1.25 - .2 * math.sin(t * 21), 1.9 - .35 * math.sin(t * 23) * k, .4))
def carry(M, t, s=None, dy=0.0, **k):
    """Greg carries him in front of his belly: returns the hands for you()."""
    s = s or gsize(t); y = .90 - s * .55 + dy; gary(M @ T(0, y - .34 * s, .20 + s), t, s, legs=True, wob=1.3, **k); return ((s * .92, y + s * .72, .20 + s * .9), (-s * .92, y + s * .72, .20 + s * .9))
# ---------- the corner: how full ----------
_bar = {}
def gauge(a, t):
    if t < A('g1') - .15 or t > A('g12') + .25 and t < A('g13') - .06 or t > A('g13', end=True) + .4: return a
    late = t > A('g13') - .3; p = pct(t) if not late else 109; key = p
    if key not in _bar:
        w, h = 440, 132; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); R = lambda x, y, q, z, r: (c.new_path(), c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi), c.arc(x + q - r, y + r, r, 1.5 * math.pi, 0), c.arc(x + q - r, y + z - r, r, 0, .5 * math.pi), c.arc(x + r, y + z - r, r, .5 * math.pi, math.pi), c.close_path())
        R(8, 8, w - 16, h - 16, 30); c.set_source_rgb(*INK); c.fill(); R(24, 76, w - 48, 32, 16); c.set_source_rgb(*rgb('4A4660')); c.fill(); R(24, 76, max(34, (w - 48) * min(1, p / 100)), 32, 16); c.set_source_rgb(*gcol(p)); c.fill(); ctext(c, 'GARY', 86, 62, 42, WHITE); ctext(c, f'{p}%', w - 92, 64, 48, gcol(p)); s.flush(); _bar[key] = np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4).copy()
    q = _bar[key]; t0 = [z for z, _ in PCT if z <= t][-1] if not late else A('g13'); k = 1 + .30 * math.exp(-(t - t0) * 6) * math.cos((t - t0) * 15) if 0 < t0 and t - t0 < 1 else 1; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if abs(k - 1) > .004 else q
    sh = 5 * math.sin(t * 60) if p >= 94 else 0; IN_ = out(ramp(t, A('g1') - .15, A('g1') + .15)) if not late else 1; x = int(W - 36 - q.shape[1] + 500 * (1 - IN_) + sh); y = 34; a = a.copy(); x0, x1 = max(0, x), min(W, x + q.shape[1])
    if x1 <= x0: return a
    q = q[:, x0 - x:x1 - x]; al = q[:, :, 3:].astype(np.uint16); r = a[y:y + q.shape[0], x0:x1]; r[:] = np.minimum(255, r.astype(np.uint16) * (255 - al) // 255 + q[:, :, 2::-1]).astype(np.uint8); return a
BASE.captions = gauge
def wsheet(ts, path, cols=4, s=.27): BASE.sheet(ts, path, cols, s)
# ---------- his home ----------
WALLH = rgb('F4C98B'); TOWEL = rgb('3E7FD8')
def door_(M, col=rgb('7FB8C8'), k=0.0, w=1.05, h=2.15, light=0.0, knob=1):
    """A door in a frame, the front looks to +z. k 0..1 opens it inward."""
    put('box', M @ T(0, h / 2, -.03) @ S(w + .22, h + .12, .08), WHITE); put('box', M @ T(0, h / 2, .0) @ S(w, h, .06), INK if k else col); D_ = M @ T(-w / 2, 0, .02) @ RY(-1.4 * k) @ T(w / 2, 0, 0); put('box', D_ @ T(0, h / 2, .01) @ S(w, h, .06), col); [put('soft', D_ @ T(0, y, .045) @ S(w * .72, z, .02), mix(col, INK, .10)) for y, z in ((h * .72, h * .38), (h * .26, h * .32))]; put('ball', D_ @ T(knob * w * .38, h * .47, .10) @ S(.050), GOLD); put('cyl20', D_ @ T(knob * w * .38, h * .47, .055) @ RX(math.pi / 2) @ S(.06, .02, .06), GOLD)
    if light: put('box', M @ T(0, .025, .062) @ S(w * .96, .035, .02), rgb('FFF2A8'), 1.0)
def hall(t, door=0.0, shake=0.0, rev=False):
    """The bathroom door is in the middle of the back wall, z = -2.4."""
    room(WALLH, rgb('B9794A'), -2.5); rev and put('box', T(0, 2.6, 2.4) @ S(18, 5.4, .1), WALLH); door_(T(.012 * math.sin(t * 70) * shake, 0, -2.42), light=1.0, k=door); clockf(T(1.10, 1.86, -2.42) @ S(.27), NINE)
    K.pic('wcs', lambda c: (c.set_source_rgb(*rgb('FFF6DF')), c.paint(), ctext(c, 'BATHROOM', 256, 98, 88, INK)), T(0, 1.86, -2.345) @ S(.52, .15, 1), 512, 148); frame_('ich', lambda c: (c.set_source_rgb(*rgb('8FD0F0')), c.paint(), c.set_source_rgb(*GRASS), c.rectangle(0, 330, 512, 300), c.fill(), c.set_source_rgb(*SKIN), c.arc(256, 260, 90, 0, 7), c.fill(), c.set_source_rgb(*HAIR), c.arc(256, 190, 80, 0, 7), c.fill(), ctext(c, 'ME', 256, 460, 110, WHITE)), -1.35, 1.72, -2.42, .55, .62)
    put('soft', T(-1.55, .42, -2.1) @ S(.7, .06, .45), WOOD); [put('box', T(-1.55 + s * .3, .2, -2.1) @ S(.05, .4, .35), WOOD_D) for s in (1, -1)]; put('taper', T(-1.55, .56, -2.1) @ RX(math.pi) @ S(.2, .22, .2), rgb('E0563F')); [put('soft', T(-1.55, .72, -2.1) @ RY(i * 1.2) @ RX(.7) @ T(0, .16, 0) @ S(.08, .32, .02), rgb('4DB356')) for i in range(5)]
    put('soft', T(0, .012, -1.35) @ S(1.5, .02, .8), rgb('C84A4A'))
def jug(M, k=1.0): put('cyl20', M @ T(0, .17, 0) @ S(.13, .34, .13), rgb('CFE6EE')); k > .02 and put('cyl20', M @ T(0, .02 + .15 * k, 0) @ S(.134, .30 * k, .134), rgb('B5652A')); put('cone20', M @ T(0, .38, 0) @ S(.13, .10, .13), rgb('CFE6EE')); put('cyl', M @ T(0, .44, 0) @ S(.045, .06, .045), RED); ring(M @ T(.16, .22, 0), .07, .03, rgb('CFE6EE'), 8)
def toilet(M, col=WHITE, e=0.0):
    put('taper', M @ T(0, .19, .02) @ S(.30, .38, .38), col, e); put('cyl20', M @ T(0, .42, .06) @ S(.23, .10, .28), col, e); put('cyl20', M @ T(0, .48, .06) @ S(.25, .03, .30), mix(col, INK, .10), e); put('soft', M @ T(0, .72, -.26) @ S(.50, .48, .20), col, e); put('soft', M @ T(0, .98, -.26) @ S(.54, .06, .24), mix(col, INK, .06), e); put('ball', M @ T(-.17, .86, -.14) @ S(.035), METAL)
def roll(M): put('cyl20', M @ RZ(math.pi / 2) @ S(.075, .13, .075), WHITE); put('box', M @ T(0, -.10, .07) @ S(.12, .20, .006), WHITE)
SIT = dict(hip=.60, feet=((.15, 0, .46), (-.15, 0, .46)), lean=.06)
def bath(t, curtain=1.0, open_=0.0, steam=0):
    """White tiles. The toilet stands in the middle, the tub on the right (x > 0) behind a curtain, the sink with the mirror on the left."""
    put('box', T(0, -.05, 0) @ S(12, .1, 12), rgb('DCE8EE')); [put('box', T(-3 + .5 * i, .003, 0) @ S(.02, .006, 8), rgb('B8CCD8')) for i in range(13)]; [put('box', T(0, .003, -2 + .5 * i) @ S(8, .006, .02), rgb('B8CCD8')) for i in range(11)]
    def wall(M, w): put('box', M @ T(0, 1.6, 0) @ S(w, 3.4, .06), rgb('F2F8FA')); [put('box', M @ T(-w / 2 + .5 * i, 1.6, .032) @ S(.016, 3.4, .01), rgb('C8DCE6')) for i in range(int(w / .5) + 1)]; [put('box', M @ T(0, .5 * i, .032) @ S(w, .016, .01), rgb('C8DCE6')) for i in range(7)]; put('box', M @ T(0, 1.52, .036) @ S(w, .10, .01), TOWEL)
    wall(T(0, 0, -1.45), 6.4); wall(T(-2.2, 0, 0) @ RY(math.pi / 2), 6); wall(T(2.62, 0, 0) @ RY(-math.pi / 2), 6); toilet(T(0, 0, -1.05)); roll(T(-.62, .80, -1.36)); clockf(T(0, 2.10, -1.40) @ S(.25), NINE)
    put('soft', T(.62, 1.42, -1.38) @ S(.62, .04, .05), METAL); put('soft', T(.62, 1.10, -1.35) @ S(.50, .62, .04), TOWEL)
    M = T(-1.62, 0, -1.02); put('taper', M @ T(0, .42, 0) @ S(.22, .84, .22), WHITE); put('soft', M @ T(0, .86, .02) @ S(.66, .16, .52), WHITE); put('cyl', M @ T(0, 1.0, -.16) @ S(.025, .16, .025), METAL); put('soft', M @ T(0, 1.62, -.39) @ S(.72, .86, .04), WOOD); put('soft', M @ T(0, 1.62, -.365) @ S(.62, .76, .02), rgb('A8D0E4'), .25); put('cyl20', M @ T(.25, 1.0, .05) @ S(.05, .12, .05), rgb('F2C14E')); put('box', M @ T(.265, 1.10, .05) @ RZ(-.2) @ S(.018, .24, .018), RED); put('box', M @ T(.292, 1.20, .062) @ RZ(-.2) @ S(.02, .06, .035), WHITE)
    tub(t, curtain, open_)
TX = 2.05
def tub(t, k=1.0, wob=0.0):
    """k 1: the curtain is shut, 0: pulled to the back."""
    put('soft', T(TX, .28, -.30) @ S(1.0, .56, 2.3), WHITE); put('soft', T(TX, .50, -.30) @ S(.82, .14, 2.1), rgb('BFDCEA')); put('cyl', T(TX - .48, 2.86, -.30) @ RX(math.pi / 2) @ S(.018, 2.4, .018), METAL); n = 13; z1 = lerp(-1.25, .86, k)
    for i in range(n): z = lerp(-1.40, z1, i / (n - 1)); put('soft', T(TX - .50 + .035 * math.sin(i * 2.2 + t * 3 * wob) + .05 * wob * math.sin(t * 9 + i), 1.66, z) @ S(.035, 2.40, (z1 + 1.4) / n * 1.25 + .02), rgb('FF9AB0') if i % 2 else rgb('FFD0DA'))
def umb(M, c=RED, k=1.0): """Open umbrella, the grip at the origin.""" ; put('cyl', M @ T(0, .45, 0) @ S(.014, .95, .014), INK); [put('cone', M @ T(0, .92, 0) @ RY(i * math.pi / 4) @ S(.56 * k, .28, .56 * k), mix(c, WHITE, .0)) for i in (0,)]; put('ball', M @ T(0, 1.08, 0) @ S(.02), INK)
# ---------- the goat ----------
def goat(M, t=0.0, walk=None, mouth=0.0, eye=1.0, key=True, bangs=False, shiny=False, yaw=0.0, nod=0.0, bouquet=False, up=0.0):
    """White, small horns, eyes that look both ways. About 1.15 high, looks to +z."""
    w = rgb('F4F0E6'); d = rgb('CFC6B4'); h = rgb('4A4038'); M = M @ RX(-up); put('soft', M @ T(0, .62, -.08) @ S(.38, .40, .82), w); put('ball', M @ T(0, .66, .28) @ S(.20, .22, .18), w); put('cone', M @ T(0, .86, -.50) @ RX(-.7) @ S(.05, .18, .05), w)
    for i, (s, z) in enumerate(((1, .24), (-1, .24), (1, -.38), (-1, -.38))): q = 0 if walk is None else math.sin(walk + (0 if i in (0, 3) else math.pi)); put('cyl', M @ along((s * .12, .48, z), (s * .12, .06, z + .20 * q), .045), w); put('cyl', M @ along((s * .12, .08, z + .19 * q), (s * .12, .0, z + .21 * q), .052), h)
    put('cyl', M @ along((0, .74, .30), (0, 1.0, .46), .11), w); H_ = M @ T(0, 1.04, .50) @ RY(yaw) @ RX(nod); put('soft', H_ @ S(.24, .26, .24), w); put('soft', H_ @ T(0, -.05, .17) @ S(.18, .15, .22), w); put('soft', H_ @ T(0, -.02, .285) @ S(.14, .08, .02), rgb('F0A8A8')); J = H_ @ T(0, -.125, .05) @ RX(mouth * .55); put('soft', J @ T(0, -.012, .12) @ S(.15, .04, .20), d); put('cone', J @ T(0, -.10, .15) @ RX(math.pi) @ S(.055, .18, .045), d)
    if mouth > .15: put('soft', H_ @ T(0, -.115, .20) @ S(.12, .03, .10), rgb('7A1F2B')); put('soft', J @ T(0, .016, .16) @ S(.07, .014, .15), rgb('FF7C93'))
    for s in (1, -1):
        E = H_ @ T(s * .115, .06, .075) @ RY(s * .75); put('ball', E @ S(.062, .066 * eye, .045), rgb('FFE27A')); put('box', E @ T(0, 0, .040) @ S(.062, .018, .02), INK); put('cone', H_ @ T(s * .065, .20, -.02) @ RX(-.5) @ RZ(-s * .15) @ S(.034, .24, .034), h); put('soft', H_ @ T(s * .20, .05, -.06) @ RZ(-s * .35) @ S(.20, .07, .04), d)
    if bangs: [put('soft', H_ @ T(x, .125, .128) @ RZ(x * 1.5) @ S(.042, .085, .03), rgb('E8B84A')) for x in (-.07, -.035, 0, .035, .07)]; put('ball', H_ @ T(0, .155, .04) @ S(.095, .05, .10), rgb('E8B84A'))
    if key: put('cyl', M @ T(0, .86, .36) @ RX(.9) @ S(.135, .035, .135), RED); q = M @ T(0, .66, .50) @ RZ(.15 * math.sin(t * 9)); ring(q, .045, .016, GOLD, 8); put('box', q @ T(0, -.12, 0) @ S(.022, .16, .016), GOLD); [put('box', q @ T(.03, -.15 - .035 * i, 0) @ S(.045, .018, .014), GOLD) for i in (0, 1)]
    if bouquet: q = H_ @ T(0, -.11, .30); [put('ball', q @ T(.06 * math.cos(i * 1.26) + .06, .02 + .05 * math.sin(i * 1.26), .04) @ S(.042), c) for i, c in enumerate((RED, WHITE, rgb('F08AC0'), GOLD, WHITE))]; put('cone', q @ T(-.06, -.03, .02) @ RZ(-1.2) @ S(.035, .18, .035), rgb('4DB356'))
    if shiny: [K.pic('spk', spark, M @ T(x, y, z) @ S(.20 + .08 * math.sin(t * 9 + i * 2)), 128, 128, 1.0) for i, (x, y, z) in enumerate(((.26, .9, .30), (-.24, 1.25, .62), (.2, .45, .35)))]
    return H_
def spark(c): c.set_source_rgb(1, 1, 1); c.new_path(); [c.line_to(64 + (60 if i % 2 == 0 else 12) * math.sin(i * math.pi / 4), 64 - (60 if i % 2 == 0 else 12) * math.cos(i * math.pi / 4)) for i in range(8)]; c.close_path(); c.fill()
# ---------- people ----------
BREN = dict(skin='E3A67A', hair='D8487A', top='F08A2E', legs='4A4E62', style='bun'); CHIP = dict(skin='E8A070', hair='F2D9A8', top='8A2FD0', legs='5A1F9A', tie='FFC533', style='short', shoe='FBF7EE'); PROF = dict(skin='F4C6A0', hair='E4E6EE', top='F6F8FA', legs='4A4E62', style='curl', coat=True, stache=True, tie='3FA36A'); PROF2 = dict(skin='8A5638', hair='1D1512', top='F6F8FA', legs='3A3040', style='bun', coat=True); KID = dict(skin='C98A5E', hair='2A1512', top='4DB3A2', legs='EE5A4A', style='curl'); BRIDE = dict(skin='F0B48A', hair='8A3A22', top='FFFFFF', legs='FFFFFF', style='bun', skirt=True); GROOM = dict(skin='8A5638', hair='1D1512', top='23212E', legs='23212E', tie='F08AC0'); CHOIR = 'F6F0E0'
def chipm(M, t, **k): H_ = person(M, t, **{**CHIP, **k}); [put('rock', H_ @ T(x, .24 - abs(x) * .4, .08) @ S(.10, .09, .13), rgb('F2D9A8')) for x in (-.13, -.05, .05, .13)]; return H_
def mic(M): put('cyl', M @ S(.022, .16, .022), INK); put('ball', M @ T(0, .11, 0) @ S(.042), METAL)
def brenda(M, t, **k): H_ = person(M, t, **{**BREN, **dict(eye=.62, brow=-.1, mouth='flat'), **k}); B = M @ T(0, k.get('hip', .80), 0); put('soft', B @ T(.11, .32, .165) @ RX(-.15) @ S(.15, .06, .015), WHITE); K.pic('bren', lambda c: ctext(c, 'BRENDA', 200, 82, 84, INK), B @ T(.11, .32, .176) @ RX(-.15) @ S(.14, .055, 1), 400, 120); return H_
def profm(M, t, **k): H_ = person(M, t, **{**PROF, **k}); specs(H_); return H_
def mini(M, i, t, eye=1.0, mouth='flat', up=0.0, brow=0.0):
    """A cheap person for crowds."""
    c = CROWD[i % 9]; M = M @ T(0, up, 0); put('bell', M @ T(0, .92, 0) @ S(.21, .56, .16), rgb(c['top'])); put('bell2', M @ T(0, .38, 0) @ S(.17, .76, .14), rgb(c['legs'])); put('ball2', M @ T(0, 1.38, 0) @ S(.20, .23, .20), rgb(c['skin'])); put('ball', M @ T(0, 1.47, -.05) @ S(.20, .18, .19), rgb(c['hair'])); a, b = C.HAIR, C.SKIN; C.HAIR, C.SKIN = rgb(c['hair']), rgb(c['skin']); K.pic(('mini', c['skin'], c['hair'], eye, mouth, brow), lambda q: face_you(q, brow, 0, eye, 0, 0, mouth, False, False, False), M @ T(0, 1.38, 0) @ S(.205, .235, .205), 256, 256, face=True) if 0 else K.pic(('mini', c['skin'], c['hair'], eye, mouth, brow), lambda q: face_you(q, brow, 0, eye, 0, 0, mouth, False, False, False), M @ T(0, 1.38, 0) @ S(.205, .235, .205), face=True); C.HAIR, C.SKIN = a, b
def cloudy(): [cloud(x, y, -46, q) for x, y, q in ((-22, 14, 1.6), (-8, 19, 1.5), (7, 15, 1.3), (22, 19, 1.7))]
"""colors of the houses in town"""
HC = ('E8A070', '8FB8D8', 'F2D08A', 'D98A8A', '9AC0A0', 'C8A8E0')
def road(x=0.0, w=4.6, c='555B6B'): lawn(rgb('CFC9BE'), 160); put('box', T(x, .006, 0) @ S(w, .02, 120), rgb(c)); [put('box', T(x + s * (w / 2 + .12), .05, 0) @ S(.22, .12, 120), rgb('E4DFD4')) for s in (1, -1)]
def town(s=0.0, v=8.0, w=4.6, side=5.6):
    """A street along z that runs toward us when s grows."""
    road(0, w); [building(T(sd * (side + 1.2), 0, -60 + ((i * 7.0 + v * s) % 77)) @ RY(-sd * math.pi / 2), 6.4, 6 + (i * 5 % 4), rgb(HC[(i * 2 + (sd > 0)) % 6]), i) for sd in (1, -1) for i in range(11)]; [put('box', T(0, .03, -60 + ((i * 3.5 + v * s) % 70)) @ S(.14, .02, 1.6), WHITE) for i in range(20)]
