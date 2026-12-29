"""Everything a long Bad Idea Greg video needs and no single one owns (taken out of gl28_base.py for GL02). `from gl_kit import *`, then
TOTAL = setup('gl02', LINES, GAP, HOLD). A('line', 'word', n) is the moment a word starts, talk('line', t) the mouth of whoever says it. SA is the list of shots, filled by @cut('line', 'word', n, seconds)."""
import widescreen
from gg_folk import *
import gg_base as BASE
from gg_base import *
import re, g3d
g3d.fast(K)
L, SA, TNOW = {}, [], [0.0]
def setup(ep, lines, gap, hold, g0=.28):
    q, tot = timeline(ep, [(k, gap.get(k, g0), hold.get(k, .08)) for k, _, _ in lines], 0); L.update(q); return round(tot * 30) / 30
def cut(*w):
    def g(f): dt = w[-1] if isinstance(w[-1], float) else -.05; q = w[:-1] if isinstance(w[-1], float) else w; SA.append((max(0, A(*q) + dt), f)); return f
    return g
BACK = RY(math.pi)
def wsheet(ts, path, cols=4, s=.27): BASE.sheet(ts, path, cols, s)
def long_main(ep, chapters):
    """names | sheet 0 | at out.jpg 1.2 | shot out.jpg s_name .1,.5,.95 | chapters | render"""
    m = sys.argv[1] if len(sys.argv) > 1 else 'names'
    if m == 'sheet': i = int(sys.argv[2]) * 20; wsheet([a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])][i:i + 20], f'/tmp/s/{ep}_{sys.argv[2]}.jpg', 4, .26)
    elif m == 'at': wsheet([float(x) for x in sys.argv[3:]], sys.argv[2], 4, .27)
    elif m == 'shot': n = sys.argv[3].split(','); wsheet([STARTS[i] + (STARTS[i + 1] - STARTS[i]) * float(k) for i in range(len(SHOTS)) if SHOTS[i][1].__name__ in n for k in (sys.argv[4] if len(sys.argv) > 4 else '.1,.5,.95').split(',')], sys.argv[2], 3, .34)
    elif m == 'chapters': [print(f'{int(b // 60)}:{int(b % 60):02d} {a}') for a, b in chapters]
    else: main(ep)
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
WALLH = rgb('F4C98B'); TOWEL = rgb('3E7FD8')
def door_(M, col=rgb('7FB8C8'), k=0.0, w=1.05, h=2.15, light=0.0, knob=1):
    """A door in a frame, the front looks to +z. k 0..1 opens it inward."""
    put('box', M @ T(0, h / 2, -.03) @ S(w + .22, h + .12, .08), WHITE); put('box', M @ T(0, h / 2, .0) @ S(w, h, .06), INK if k else col); D_ = M @ T(-w / 2, 0, .02) @ RY(-1.4 * k) @ T(w / 2, 0, 0); put('box', D_ @ T(0, h / 2, .01) @ S(w, h, .06), col); [put('soft', D_ @ T(0, y, .045) @ S(w * .72, z, .02), mix(col, INK, .10)) for y, z in ((h * .72, h * .38), (h * .26, h * .32))]; put('ball', D_ @ T(knob * w * .38, h * .47, .10) @ S(.050), GOLD); put('cyl20', D_ @ T(knob * w * .38, h * .47, .055) @ RX(math.pi / 2) @ S(.06, .02, .06), GOLD)
    if light: put('box', M @ T(0, .025, .062) @ S(w * .96, .035, .02), rgb('FFF2A8'), 1.0)
def jug(M, k=1.0): put('cyl20', M @ T(0, .17, 0) @ S(.13, .34, .13), rgb('CFE6EE')); k > .02 and put('cyl20', M @ T(0, .02 + .15 * k, 0) @ S(.134, .30 * k, .134), rgb('B5652A')); put('cone20', M @ T(0, .38, 0) @ S(.13, .10, .13), rgb('CFE6EE')); put('cyl', M @ T(0, .44, 0) @ S(.045, .06, .045), RED); ring(M @ T(.16, .22, 0), .07, .03, rgb('CFE6EE'), 8)
def umb(M, c=RED, k=1.0): """Open umbrella, the grip at the origin.""" ; put('cyl', M @ T(0, .45, 0) @ S(.014, .95, .014), INK); [put('cone', M @ T(0, .92, 0) @ RY(i * math.pi / 4) @ S(.56 * k, .28, .56 * k), mix(c, WHITE, .0)) for i in (0,)]; put('ball', M @ T(0, 1.08, 0) @ S(.02), INK)
def spark(c): c.set_source_rgb(1, 1, 1); c.new_path(); [c.line_to(64 + (60 if i % 2 == 0 else 12) * math.sin(i * math.pi / 4), 64 - (60 if i % 2 == 0 else 12) * math.cos(i * math.pi / 4)) for i in range(8)]; c.close_path(); c.fill()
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

