"""Set pieces for Night 45 (a slot canyon, and what the trees in it are for). The canyon from its floor in real depth, in six kinds of light, dry or with water at any height (`Slot45`: `S.P(x, h, z)` is a point in feet, `S.draw(c, {z: [function, ...]}, water=h)`); the same canyon seen straight up from its floor (`up45`) and straight down from the sky (`top45`): one curve (`slit45`), the same trees in the same places, once dark around a bright gap and once bright around a dark one; walls of flowing stone from near (`stone45`), a tree trunk that bends and breaks (`log45`), a ledge with somebody's collection on it (`ledge45`: a thimble as big as a bucket, a button), a pack rat (`rat45`), a storm twenty-five miles away (`storm45`), a race against water on a map (`race45`), a wall of water (`flood45`), an old lady with a measuring tape (`dot45`), her needle (`needle45`), her truck (`truck45`), a pincushion like a sofa."""
import rig
from assets import *
from assets_moose import path, flip_x, mt, mink
from assets_ice import lgrad, soft, sun_, rays, bubble_
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26
from assets_roof import view
from assets_white import ring41, barefoot41
from runstory import bow, carrier, heropack, RIB
from assets_tide import fd, boot29, away29
from assets_over import cooler44, burger44

def q45(v): return rgb(v) if isinstance(v, str) else v
def fs45(c, col, lw, ink=INK): rig.fill_stroke(c, q45(col), lw, q45(ink))
_c45 = {}
def once45(key, w, h, fn, alpha=True):
    if key not in _c45: s, c = surface(w, h, alpha); fn(c); _c45[key] = s
    return _c45[key]
def put45(c, s, x, y, k=1.0, a=1.0, pad=False):
    c.save(); c.translate(x, y); (c.scale(k, k) if k != 1 else None); c.set_source_surface(s, 0, 0); p = c.get_source(); p.set_filter(cairo.FILTER_BILINEAR); (p.set_extend(cairo.EXTEND_PAD) if pad else None); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
TOD45 = {
 'day':   dict(sky=('2F92E8', '9AD8FA'), hi='FFC680', mid='EC7A42', lo='9A3C5C', deep='5A234E', line='FFE3B0', dark='B4483E', sand='F0B27A', sand2='B4664E', glow='FFE0A0', lit=1.0, creek='A4DCF2', flood=('C07A46', '7A4438'), star=0),
 'late':  dict(sky=('3E7CD4', 'A9C4F0'), hi='E8A06E', mid='C25C40', lo='74304F', deep='421A3E', line='F6C898', dark='8E3840', sand='C98A66', sand2='8A4C48', glow='F0B890', lit=.90, creek='8CBCDC', flood=('A8683E', '643A34'), star=0),
 'dusk':  dict(sky=('3A3F92', 'C98AB0'), hi='B878A0', mid='7E4474', lo='43265A', deep='22153C', line='E0A8C0', dark='5C3064', sand='7A5478', sand2='43305C', glow='D890A0', lit=.72, creek='8A92C8', flood=('7E5458', '46304C'), star=.3),
 'night': dict(sky=('0B123E', '2A3A84'), hi='7A70B8', mid='4A4088', lo='251F56', deep='100D30', line='A8A0E4', dark='322A68', sand='443C78', sand2='1E1A48', glow='7E90EC', lit=.62, creek='5C6CB4', flood=('665074', '2C2248'), star=1),
 'dawn':  dict(sky=('6CA4EE', 'FFDCB4'), hi='FFDA94', mid='FF9450', lo='CC4E60', deep='7A2E58', line='FFF4CC', dark='E0603E', sand='F8C084', sand2='CE7E5E', glow='FFEEB0', lit=1.0, creek='C4E0F0', flood=('D08A54', '8E4E44'), star=0),
}
def P45(tod): return TOD45[tod]
# ---------------- the canyon from its floor ----------------
ZL45 = (9.0, 6.4, 4.7, 3.5, 2.6, 1.95, 1.45, 1.08, .80, .57, .40, .28)
RIM45, RES45 = 78, 24
def cx45(z): return 2.3 * math.sin(z * .95 + .4) - .9 + 2.6 * max(0, z - 3.6) ** 1.15 * .55      # the middle of the gap at depth z, in feet: far back it turns to the right
def gap45(i, h): return 5.4 + 1.5 * math.sin(h * .135 + i * 1.7) + .8 * math.sin(h * .31 + i * 2.9) + .035 * max(0, h - 20) - (1.3 if 8 < h < 16 else 0) * math.sin(math.pi * (h - 8) / 8)
def _layer45(c, i, tod):
    P = P45(tod); R = random.Random(i * 13 + 5); z = ZL45[i]; far = clamp((z - .8) / 6); near = clamp((1.0 - z) / .72); w2 = 30 * RES45; Y = lambda h: (RIM45 + 2 - h) * RES45
    mixf = lambda col: mix(mix(rgb(col), rgb(P['glow']), .62 * far), rgb(P['deep']), .72 * near); H_ = [h * 1.0 for h in range(-2, RIM45 + 1)]
    for m in (-1, 1):
        ed = lambda h: w2 + m * gap45(i + (0 if m < 0 else 40), h) * RES45; pts = [(ed(h), Y(h)) for h in H_]; poly(c, pts + [(w2 + m * 40 * RES45, Y(RIM45)), (w2 + m * 40 * RES45, Y(-2))]); lgrad(c, 0, Y(RIM45), 0, Y(0), ((0, mixf(P['hi'])), (.42, mixf(P['mid'])), (.80, mixf(P['lo'])), (1, mix(mixf(P['lo']), rgb(P['deep']), .5)))); c.fill()
        c.save(); poly(c, pts + [(w2 + m * 40 * RES45, Y(RIM45)), (w2 + m * 40 * RES45, Y(-2))]); c.clip(); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(17):      # the stone flows along the edge
            d = (.7 + j * 1.55 + R.uniform(-.3, .3)) * RES45; ph = R.uniform(0, 6); lt = j % 3 != 1; a = (.42 if lt else .50) * (1 - .018 * j); line(c, [(ed(h) + m * (d + (.5 + .04 * j) * RES45 * math.sin(h * .23 + ph)), Y(h)) for h in H_[::2]], RES45 * R.uniform(.20, .85), mixf(P['line'] if lt else P['dark']), a)
        for j in range(15): h0 = R.uniform(0, RIM45); s_ = R.uniform(.25, .75); line(c, [(ed(h0) + m * q * RES45, Y(h0 + s_ * q + 1.3 * math.sin(q * .5 + j))) for q in range(-1, 26, 2)], RES45 * R.uniform(.10, .30), mixf(P['line']), .30)
        line(c, [(ed(h) + m * .55 * RES45, Y(h)) for h in H_], RES45 * .55, mixf(P['line']), .75 * (1 - near)); c.restore(); line(c, pts, RES45 * .26, mix(rgb(P['deep']), mixf(P['mid']), .25 + .45 * far), .95)
class Slot45:
    """z: how far away, 1 is where he is 110 pixels tall. zc: where the camera is on the way in, camh its height in feet."""
    def __init__(s, t, tod='day', zc=0.0, camx=0.0, camh=12.0, hy=950, S=20.0): s.t, s.tod, s.V, s.zc, s.camx, s.camh, s.hy, s.S = t, tod, P45(tod), zc, camx, camh, hy, S
    def m(s, z): return s.S / max(.02, z - s.zc)
    def P(s, x, h, z): k = s.m(z); return 540 + (x - s.camx) * k, s.hy - (h - s.camh) * k
    def cx(s, z): return cx45(z)
    def back(s, c, sun=None):
        V = s.V; y = s.P(0, RIM45, 9.0)[1]; c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, -100, 0, y + 60, ((0, rgb(V['sky'][0])), (1, rgb(V['sky'][1])))); c.fill()
        if V['star']: R = random.Random(45); [(c.new_path(), c.arc(R.uniform(150, 1000), R.uniform(0, y + 20), R.choice((1.4, 2.0, 2.8, 3.6)), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.3, .95) * V['star']), c.fill()) for _ in range(110)]
        c.rectangle(-400, s.hy - 4, W + 800, H + 900); lgrad(c, 0, s.hy, 0, s.hy + 760, ((0, mix(rgb(V['sand']), rgb(V['glow']), .5)), (.3, rgb(V['sand'])), (1, rgb(V['sand2'])))); c.fill()
    def stream(s, c, w=1.0, col=None, a=.9, k=1.0, z0=.2, z1=8.0):
        """A little water on the floor. k: how far it has come (0 at the back, 1 all the way to us)."""
        Z = [z1 * (z0 / z1) ** (i / 34) for i in range(35)]; Z = [z for z in Z if z - s.zc > .12][:max(2, int(35 * k))]; f = lambda z: cx45(z) + 1.6 * math.sin(z * 2.6 + 1) - .4; n = len(Z); tp = lambda i: 1.0 if k >= 1 else math.sqrt(max(0, 1 - max(0, 1 - (n - 1 - i) / 4.0) ** 2)); L_, R_ = [s.P(f(z) - w * tp(i) * (1 + .25 * math.sin(z * 9)), 0, z) for i, z in enumerate(Z)], [s.P(f(z) + w * tp(i) * (1 + .25 * math.cos(z * 7)), 0, z) for i, z in enumerate(Z)]; poly(c, L_ + R_[::-1]); fillc(c, col or s.V['creek'], a); line(c, L_, 4, (1, 1, 1), .5 * s.V['lit']); [line(c, [s.P(f(z) + w * q, 0, z), s.P(f(z) + w * (q + .5), 0, z)], max(1.5, .10 * s.m(z)), (1, 1, 1), .45) for i, z in enumerate(Z[:-4:2]) for q in (-.6 + .5 * math.sin(s.t * 3 + i),)]
    def draw(s, c, at=None, water=None, col=None, under=None, shift=0.0, lo=0, hi=99, foam=1.0):
        """at: {z: [functions]}, drawn when everything farther away is there. water: its height in feet. shift: the walls move apart (feet)."""
        at = sorted((at or {}).items(), key=lambda q: -q[0]); s.back(c); [f() for f in (under or ())]
        for i, z in enumerate(ZL45):
            while at and at[0][0] >= z: [f() for f in at.pop(0)[1]]
            if not lo <= i <= hi: continue
            if z - s.zc > .16:
                k = s.m(z) / RES45; L_ = once45(('slot', i, s.tod), 60 * RES45, (RIM45 + 4) * RES45, lambda q: _layer45(q, i, s.tod)); x, y = s.P(cx45(z) - 30, RIM45 + 2, z)
                c.save(); c.rectangle(-9999, -9999, 29999, 9999 + s.P(0, 0, z)[1]); c.clip()
                if shift: [(c.save(), c.rectangle(*((-9999, -9999, 9999 + s.P(cx45(z), 0, z)[0], 29999) if m < 0 else (s.P(cx45(z), 0, z)[0], -9999, 9999, 29999))), c.clip(), put45(c, L_, x + m * shift * s.m(z), y, k), c.restore()) for m in (-1, 1)]
                else: put45(c, L_, x, y, k)
                c.restore()
            nz = next((q for q in ZL45[i + 1:] if q - s.zc > .16), None); j = i if nz is None else ZL45.index(nz); nz = s.zc + .10 if nz is None else nz
            if z - s.zc > .16 and nz < z and i + 1 <= max(hi, i + 1):      # the foot of the walls, on to the next piece of them
                V = s.V; far = clamp((nz - .8) / 6); near = clamp((1.0 - nz) / .72); fc = mix(mix(mix(rgb(V['lo']), rgb(V['deep']), .45), rgb(V['glow']), .50 * far), rgb(V['deep']), .72 * near)
                for m in (-1, 1):
                    o = 0 if m < 0 else 40; a, b = (s.P(cx45(q) + m * (gap45(n + o, 0) + shift), 0, q) for q, n in ((z, i), (nz, j))); E_ = [s.P(cx45(z) + m * (gap45(i + o, h) + shift), h, z) for h in (0, 2, 4, 6, 8, 10)]
                    poly(c, E_ + [(m * 9000 + 540, E_[-1][1]), (m * 9000 + 540, E_[0][1])]); g = cairo.LinearGradient(0, E_[-1][1], 0, E_[0][1]); g.add_color_stop_rgba(0, *fc, 0); g.add_color_stop_rgba(.55, *fc, .55); g.add_color_stop_rgba(1, *fc, 1); c.set_source(g); c.fill()
                    poly(c, [a, b, (m * 9000 + 540, b[1]), (m * 9000 + 540, a[1] - 1)]); fillc(c, fc); line(c, [a, b], max(1.5, .22 * min(60, s.m(nz))), mix(rgb(V['deep']), INK, .3), .8)
            hw = water(z) if callable(water) else water
            if hw is not None and z - s.zc > .16: s.surface(c, z, hw, col or s.V['flood'], foam)
        while at: [f() for f in at.pop(0)[1]]
    def surface(s, c, z, hw, col, foam=1.0):
        k = s.m(z); y0 = s.P(0, hw, z)[1]
        if y0 > H + 300: return
        A = .55 * k; X = list(range(-60, W + 61, 24)); f = lambda x: y0 + A * (.6 * math.sin(x * .021 + s.t * 9 + z * 5) + .4 * math.sin(x * .047 - s.t * 13 + z * 3)); far = clamp((z - s.zc) / 6); poly(c, [(x, f(x)) for x in X] + [(W + 60, H + 400), (-60, H + 400)]); lgrad(c, 0, y0, 0, y0 + 14 * k + 60, ((0, mix(rgb(col[0]), rgb(s.V['glow']), .45 * far)), (1, rgb(col[1])))); c.fill(); line(c, [(x, f(x)) for x in X], max(2, .30 * k), rgb('F6E2C0') if s.V['lit'] > .8 else rgb('B8A8D8'), .75 * foam)
        R = random.Random(int(z * 100)); [oval(c, (R.uniform(0, 1200) - s.t * 60 * k ** .7 * (1 if i % 2 else .7)) % 1240 - 80, y0 + k * R.uniform(.5, 3.4), k * R.uniform(.5, 1.8), k * R.uniform(.08, .22)) or fillc(c, 'F6E2C0' if s.V['lit'] > .8 else 'B8A8D8', .40 * foam) for i in range(7)]
def log45(c, x0, y0, x1, y1, th, lit=1.0, seed=1, bend=0.0, crack=0.0, t=0.0, gone=0.0, snow=0.0, ends=True):
    """A dead tree between two walls, from (x0, y0) to (x1, y1). th: how thick. bend: down in the middle (in its own thickness); crack: splinters; gone: 0 to 1, it breaks in two and both halves fall."""
    ink = mink(lit + .1); R = random.Random(seed * 7 + 3); L_ = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0); col, dk, li = mt('8A5A40', lit), mt('5E3A2E', lit), mt('B98A64', lit)
    def half(u0, u1, rot=0.0, dy=0.0, dx=0.0):
        n = 14; U = [u0 + (u1 - u0) * i / n for i in range(n + 1)]; B = lambda u: bend * th * math.sin(math.pi * u); T_ = lambda u: th * (.56 - .10 * u + .035 * math.sin(u * 17 + seed)); c.save(); c.translate(x0 + dx, y0 + dy); c.rotate(a + rot)
        top = [(u * L_, B(u) - T_(u)) for u in U]; bot = [(u * L_, B(u) + T_(u)) for u in U]; jag = [(u1 * L_ + th * R.uniform(-.1, .7), B(u1) + T_(u1) * q) for q in (-.8, -.45, -.1, .3, .7)] if u1 < 1 else []; jag0 = [(u0 * L_ - th * R.uniform(-.1, .7), B(u0) + T_(u0) * q) for q in (.7, .3, -.1, -.45, -.8)] if u0 > 0 else []
        poly(c, top + jag + bot[::-1] + jag0); c.set_line_join(cairo.LINE_JOIN_ROUND); fs45(c, col, max(2, th * .13), ink); c.save(); poly(c, top + jag + bot[::-1] + jag0); c.clip(); line(c, [(q[0], q[1] - th * .06 + T_(0) * .52) for q in bot], th * .34, dk, .55); line(c, [(q[0], q[1] + T_(0) * .40) for q in top], th * .16, li, .75)
        for i in range(int(6 * (u1 - u0) + 1)): v = u0 + (u1 - u0) * R.random(); w = .10 + .12 * R.random(); o = R.uniform(-.5, .5) * th; line(c, [(q * L_, B(q) + o) for q in (v, v + w * .5, v + w)], th * .06, dk, .9)
        c.restore()
        if u0 <= .22 < u1: x, y = .22 * L_, B(.22) - T_(.22) * .8; line(c, [(x, y), (x + th * .5, y - th * 1.0)], th * .46, ink); line(c, [(x, y), (x + th * .5, y - th * 1.0)], th * .24, col)
        if u0 <= .70 < u1: x, y = .70 * L_, B(.70) + T_(.70) * .8; line(c, [(x, y), (x + th * .35, y + th * .75)], th * .38, ink); line(c, [(x, y), (x + th * .35, y + th * .75)], th * .18, col)
        c.restore()
    if gone <= 0:
        half(0, 1)
        if crack > .02: c.save(); c.translate(x0, y0); c.rotate(a); m = bend * th; [line(c, [(.5 * L_ + th * (o + .10 * j * (1 if j % 2 else -1)), m + th * (.62 - .30 * j * crack)) for j in range(4)], th * .10, ink) for o in (-.35, .05, .42)]; c.restore()
    elif gone < 1: g = gone * gone; half(0, .5, .9 * g, 1500 * g); half(.5, 1, -.9 * g, 1500 * g + L_ * .5 * math.sin(.9 * g), L_ * .06 * g)
def bridge45(c, S, z, h=30.0, lit=None, seed=1, **k):
    """A tree across the gap at depth z, h feet over the floor."""
    i = min(range(len(ZL45)), key=lambda j: abs(ZL45[j] - z)); a, b = cx45(z) - gap45(i, h) - 1.8, cx45(z) + gap45(i + 40, h) + 1.8; p, q = S.P(a, h + .5, z), S.P(b, h - .4, z); log45(c, *p, *q, 2.1 * S.m(z), S.V['lit'] if lit is None else lit, seed, t=S.t, **k); return (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
ZT45 = (1.08, 1.95, 2.82, 3.69, 4.56, 5.43)      # the trees: always the same distance apart
def trees45(c, S, skip=(), z0=0, **k): return {z: [lambda z=z, i=i: bridge45(c, S, z, seed=i + 1, **k)] for i, z in enumerate(ZT45) if z - S.zc > .25 and i not in skip and i >= z0}

# ---------------- straight up, and straight down ----------------
STEP45 = 236      # from one tree to the next, in the picture
def slit45(y): return 540 + 74 * math.sin(y * .0026 + .7) + 26 * math.sin(y * .0071 + 2.1), 78 + 15 * math.sin(y * .0053 + 1.0) + 8 * math.sin(y * .0137)      # the middle of the gap and half its width
def cut45(n): return 118 + STEP45 * n      # where tree number n lies
def lips45(y0, y1, w=1.0, st=20): Y = [y0 + st * i for i in range(int((y1 - y0) / st) + 2)]; return [(slit45(y)[0] - slit45(y)[1] * w, y) for y in Y], [(slit45(y)[0] + slit45(y)[1] * w, y) for y in Y]
def _up45(c, tod):
    P = P45(tod); R = random.Random(9); A, B_ = lips45(-700, H + 700)
    for m, E_ in ((-1, A), (1, B_)):
        far = 900 * m; poly(c, E_ + [(540 + far, H + 700), (540 + far, -700)]); g = cairo.LinearGradient(540 + m * 70, 0, 540 + m * 620, 0); [g.add_color_stop_rgb(p, *q) for p, q in ((0, rgb(P['hi'])), (.16, rgb(P['mid'])), (.55, rgb(P['lo'])), (1, rgb(P['deep'])))]; c.set_source(g); c.fill(); c.save(); poly(c, E_ + [(540 + far, H + 700), (540 + far, -700)]); c.clip()
        for j in range(20): d = 16 + 33 * j + R.uniform(-9, 9); ph = R.uniform(0, 6); line(c, [(x + m * (d * (1 + .06 * math.sin(y * .004 + ph)) + 10 * math.sin(y * .013 + ph)), y) for x, y in E_[::2]], R.uniform(5, 22), rgb(P['line'] if j % 3 != 1 else P['dark']), .50 - .017 * j)
        line(c, [(x + m * 9, y) for x, y in E_], 17, rgb(P['line']), .85); c.restore(); line(c, E_, 9, rgb(P['deep']), .9)
def up45(c, t, tod='day', dy=0.0, trees=None, w=1.0, sky=None, behind=None, lit=None, cloud=0.0, over=None):
    """Lying on the floor of the canyon and looking up: a bright gap, and the trees across it like the rungs of a ladder. trees: a function (n) that gives the settings of tree number n (None: it is not there). w: how far the gap is open. behind: things in the sky; over: things on the edge."""
    P = P45(tod); c.rectangle(-400, -800, W + 800, H + 1600); lgrad(c, 0, 0, 0, H, ((0, rgb(P['sky'][0])), (1, rgb(P['sky'][1])))); c.fill(); c.save(); c.translate(0, dy)
    if P['star']: R = random.Random(12); [(c.new_path(), c.arc(R.uniform(380, 720), R.uniform(-300, H + 300), R.choice((1.8, 2.6, 3.4, 4.6)), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.35, 1) * P['star']), c.fill()) for _ in range(120)]
    if behind: behind(c)
    L_ = once45(('up', tod), 1960, H + 1400, lambda q: (q.translate(440, 700), _up45(q, tod)))
    for m in (-1, 1): c.save(); X0 = (w - 1) * 78 * m; c.rectangle(*((-9999, -9999, 9999 + 540 + X0, 29999) if m < 0 else (540 + X0, -9999, 9999, 29999))); c.clip(); (put45(c, L_, -440 + X0, -700)); c.restore()
    if over: over(c)
    for n in range(-2, 11):
        k = {} if trees is None else trees(n)
        if k is None: continue
        y = cut45(n); a, b = slit45(y); r = (n * 37 % 11 - 5) * .008; o = b + 46 + (w - 1) * 78; log45(c, a - o, y - r * o, a + o, y + r * o, 50, (P['lit'] if lit is None else lit) * .82, n + 3, t=t, **k)
    c.restore()
def ribbon45(c, y, k, w=1.0, t=0.0, lit=1.0, tie=0.0, wd=17):
    """The red ribbon across the gap: k 0 to 1, over and back and over, then the bow (tie)."""
    a, b = slit45(y); b += (w - 1) * 78; P_ = [(a - b - 20, y - 52), (a + b + 20, y - 24), (a - b - 20, y + 6), (a + b + 20, y + 34), (a - b - 20, y + 60)]; n = k * 4
    for i in range(4):
        u = clamp(n - i)
        if u > .01: p, q = P_[i], P_[i + 1]; e = (lerp(p[0], q[0], u), lerp(p[1], q[1], u)); sag = 9 * math.sin(math.pi * u) * (1 - tie) * math.sin(t * 5 + i); Q = [(lerp(p[0], e[0], j / 8), lerp(p[1], e[1], j / 8) + sag * math.sin(math.pi * j / 8)) for j in range(9)]; line(c, Q, wd + 9, mink(lit)); line(c, Q, wd, mix(INK, RIB, .35 + .65 * lit)); line(c, [(x, y_ - wd * .22) for x, y_ in Q], wd * .18, (1, 1, 1), .30)
    if tie > .02: bow(c, a, y + 4, 176 * out_back(min(1, tie), 1.8), t, .35, clamp(lit + .2), mink(lit))
    u = clamp(n - int(min(3, n))); i = int(min(3, n)); return lerp(P_[i][0], P_[i + 1][0], u), lerp(P_[i][1], P_[i + 1][1], u)
def _down45(c):
    P = P45('dawn'); R = random.Random(21); c.rectangle(-1400, -1400, 3900, 4800); fillc(c, 'F2A766')
    A, B_ = lips45(-1400, H + 1400)
    for m, E_ in ((-1, A), (1, B_)):      # the ground is pulled together along the seam
        for j in range(26): d = 26 + 52 * j + R.uniform(-10, 10); ph = R.uniform(0, 6); f = math.exp(-j * .13); line(c, [(x + m * (d + 30 * f * (0 if j > 9 else 1) * math.cos((y - 118) / STEP45 * 6.283) * -.55 + 26 * (1 - f) * math.sin(y * .0031 + ph)), y) for x, y in E_[::2]], R.uniform(12, 40), rgb('FFD79C' if j % 2 == 0 else 'D9804A'), .50 - .012 * j)
    for _ in range(210):
        x, y = R.uniform(-1300, 2400), R.uniform(-1300, 3300)
        if abs(x - slit45(y)[0]) > 210: s_ = R.uniform(7, 19); oval(c, x + s_ * .7, y + s_ * .5, s_ * 1.3, s_ * .8); fillc(c, '8A4634', .30); c.new_path(); c.arc(x, y, s_, 0, 7); fillc(c, R.choice(('7E9A5A', '9CAE68', '6B8450')))
def down45(c, t, trees=None, w=1.0, breathe=0.0, bow_=None, z=1.0):
    """The same canyon from the sky: bright ground, a dark gap, and the trees that hold it together. trees: as in up45."""
    b_ = .5 + .5 * math.sin(breathe); put45(c, once45('down', 3900, 4800, lambda q: (q.translate(1400, 1400), _down45(q)), False), -1400, -1400, 1, 1, True); X0 = lambda q: q * (w - 1) * 78
    A, B_ = lips45(-1400, H + 1400, w + .10 * b_)
    for m, E_ in ((-1, A), (1, B_)): line(c, [(x + m * 34, y) for x, y in E_], 70, rgb('FFE4B4'), .45 + .25 * b_); line(c, [(x + m * 4, y) for x, y in E_], 26, rgb('B4522F'), .8)
    poly(c, A + B_[::-1]); lgrad(c, 460, 0, 620, 0, ((0, '2A1238'), (.5, '12081E'), (1, '3A1A40'))); c.fill(); line(c, [(x + 13, y) for x, y in A], 16, rgb('7E3A4A'), .8); [line(c, E_, 7, INK) for E_ in (A, B_)]
    for n in range(-6, 14):
        k = {} if trees is None else trees(n); y = cut45(n); a, b = slit45(y); r = (n * 37 % 11 - 5) * .008; o = b * (w + .10 * b_) + 58
        for m in (-1, 1): x = a + m * (o - 6); [line(c, [(x + m * (12 + 30 * q), y + q * 26 * e), (x + m * (62 + 30 * q), y + 15 * e + q * 40 * e)], 8 - 2 * q, rgb('A8482E'), .55) for e in (-1, 1) for q in (0, 1)]; oval(c, x, y, 26, 30); fillc(c, '8A3A2C', .55)      # where it goes in, the ground is puckered
        if k is None: continue
        c.save(); c.translate(14, 18); line(c, [(a - o + 10, y - r * o), (a + o - 10, y + r * o)], 40, (.10, .03, .12), .35); c.restore(); log45(c, a - o, y - r * o, a + o, y + r * o, 48, 1.0, n + 3, t=t, **k)
    if bow_ is not None: ribbon45(c, cut45(bow_), 1, w + .10 * b_, t, 1.0, 1.0, 20)
# ---------------- stone from near ----------------
def _stone45(c, tod, seed):
    P = P45(tod); R = random.Random(seed); c.rectangle(0, 0, 1500, 2300); lgrad(c, 0, 0, 500, 2300, ((0, rgb(P['hi'])), (.45, rgb(P['mid'])), (1, rgb(P['lo'])))); c.fill(); ph, k = R.uniform(0, 6), R.uniform(.55, .9)
    f = lambda x, j: -300 + 92 * j + 150 * math.sin(x * .0030 + ph) + 46 * math.sin(x * .0081 + ph * 2 + j * .12) + k * .34 * x
    for j in range(30): line(c, [(x, f(x, j)) for x in range(-60, 1600, 40)], R.uniform(14, 62), rgb(P['line'] if j % 3 != 1 else P['dark']), R.uniform(.20, .46)); line(c, [(x, f(x, j) + 40) for x in range(-60, 1600, 40)], R.uniform(3, 8), rgb(P['deep']), .28)
def stone45(c, tod='day', seed=1, dx=0.0, dy=0.0): put45(c, once45(('stone', tod, seed), 1500, 2300, lambda q: _stone45(q, tod, seed), False), -210 + dx, -190 + dy, 1, 1, True)

# ---------------- somebody else lives here ----------------
def rat45(c, x, y, s, t=0.0, lit=1.0, face=1, look=(0, 0), blink=0.0, case=0.0, ears=0.0, stand=0.0, hold=None, scared=0.0):
    """A pack rat, sitting and facing us a little to one side: big ears, big eyes, a white belly and a collection. x, y: the ground; s: its height. hold: a function (c, x, y) for what it has in its hands; case: it carries a suitcase."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s * face, s); lw = .032; b = .012 * math.sin(t * 5.5)
    T_ = [(-.22, -.10), (-.46, -.04), (-.66, -.16 + .05 * math.sin(t * 2.2)), (-.78, -.38 + .08 * math.sin(t * 2.2 + .6)), (-.72, -.60 + .10 * math.sin(t * 2.2 + 1.2))]; line(c, T_, .15, ink); line(c, T_, .09, q('A08468')); [line(c, [(a, b_), (a - .05, b_ - .09)], .025, ink, .7) for a, b_ in T_[2:]]
    path(c, ('M', -.30, 0), ('C', -.42, -.24, -.30, -.50, -.10, -.54), ('L', .14, -.54), ('C', .30, -.46, .34, -.20, .26, 0), 'Z'); fs45(c, q('B09070'), lw, ink); oval(c, .06, -.21, .16, .20); fillc(c, q('FBF2E4')); [(oval(c, a, -.015, .11, .045), fs45(c, q('F2C4B0'), lw * .8, ink)) for a in (-.12, .17)]
    c.save(); c.translate(.03, -.62 + b); c.rotate(-.05 * scared)
    for m, a in ((-1, -.27), (1, .23)): c.save(); c.translate(a, -.20); c.rotate(m * (.22 - .30 * ears)); oval(c, 0, -.06, .155, .20); fs45(c, q('B09070'), lw, ink); oval(c, 0, -.045, .095, .135); fillc(c, q('F0B8A8')); c.restore()
    path(c, ('M', -.34, .02), ('C', -.36, -.30, .20, -.34, .34, -.10), ('C', .44, .04, .47, .12, .40, .17), ('C', .20, .28, -.28, .28, -.34, .02), 'Z'); fs45(c, q('B09070'), lw, ink); path(c, ('M', .02, .20), ('C', .10, .06, .34, .06, .42, .13), ('C', .36, .22, .16, .26, .02, .20), 'Z'); fillc(c, q('FBF2E4')); oval(c, .425, .085, .038, .030); fs45(c, q('E88A94'), .018, ink)
    for a, r in ((-.10, .085), (.17, .080)):
        if blink > .5: line(c, [(a - r, -.03), (a + r, -.03)], .030, ink)
        else: k = 1 + .35 * scared; c.new_path(); c.arc(a, -.03, r * k, 0, 7); fillc(c, ink); c.new_path(); c.arc(a + .028 + .03 * look[0], -.06 + .03 * look[1], .030 * k, 0, 7); fillc(c, 'FFFFFF')
    [line(c, [(.36, .12), (.36 + .22 * math.cos(a), .12 + .22 * math.sin(a) + .008 * math.sin(t * 14))], .010, ink, .7) for a in (-.35, 0, .35)]; c.restore()
    for a, e, h in (((-.16, -.36), (-.06, -.24), (.06, -.27)), ((.20, -.36), (.26, -.24), (.15, -.25))): line(c, [a, e, h], .085, ink); line(c, [a, e, h], .045, q('B09070')); c.new_path(); c.arc(h[0], h[1], .036, 0, 7); fs45(c, q('F2C4B0'), .02, ink)
    if hold: hold(c)
    if case: c.save(); c.translate(-.02, -.16); rr(c, .10, -.10, .40, .28, .04); fs45(c, q('C9503C'), lw, ink); rr(c, .22, -.17, .16, .08, .03); c.set_source_rgb(*ink); c.set_line_width(.03); c.stroke(); line(c, [(.18, -.09), (.18, .17)], .03, q('FFD98A')); line(c, [(.42, -.09), (.42, .17)], .03, q('FFD98A')); c.restore()
    c.restore()
def thimble45(c, x, y, s, lit=1.0, up=True, rot=0.0):
    """A thimble as big as a bucket. up: it stands with the opening down, and one can sit on it. x, y: the middle of its lower edge; s: its height."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); (c.scale(1, -1), c.translate(0, s)) if not up else None; w = s * .50; path(c, ('M', -w, 0), ('L', -w * .80, -s * .84), ('C', -w * .74, -s * 1.03, w * .74, -s * 1.03, w * .80, -s * .84), ('L', w, 0), 'Z'); fs45(c, mt('D5DCEC', lit), s * .035, ink); c.save(); path(c, ('M', -w, 0), ('L', -w * .80, -s * .84), ('C', -w * .74, -s * 1.03, w * .74, -s * 1.03, w * .80, -s * .84), ('L', w, 0), 'Z'); c.clip(); c.rectangle(-w, -s, w * .34, s); fillc(c, (1, 1, 1), .55); c.rectangle(w * .45, -s, w, s); fillc(c, ink, .14)
    [(oval(c, -w * .74 + w * .245 * i + (w * .12 if j % 2 else 0), -s * (.92 - .125 * j), s * .036, s * .030), fillc(c, ink, .38)) for j in range(6) for i in range(7)]; c.restore(); rr(c, -w * 1.08, -s * .14, w * 2.16, s * .14, s * .05); fs45(c, mt('B8C2DA', lit), s * .035, ink); c.restore()
def button45(c, x, y, s, lit=1.0, rot=0.0, col='E8375A', sq=1.0): ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, sq); c.new_path(); c.arc(0, 0, s, 0, 7); fs45(c, mt(col, lit), s * .10, ink); c.new_path(); c.arc(0, 0, s * .74, 0, 7); c.set_source_rgba(*ink, .4); c.set_line_width(s * .07); c.stroke(); [(c.new_path(), c.arc(a * s * .24, b * s * .24, s * .11, 0, 7), fillc(c, ink)) for a in (-1, 1) for b in (-1, 1)]; oval(c, -s * .4, -s * .45, s * .24, s * .10, -.7); fillc(c, (1, 1, 1), .5); c.restore()
def shelf45(c, t, tod='night', y=1090, x0=-300, x1=780, seed=2, water=None, far=True):
    """A ledge from the side, close enough to sit on. y: its top; it ends at x1. water: where the water stands (or None)."""
    P = P45(tod); stone45(c, tod, seed, 0, -100); wash(c, rgb(P['deep']), .16 if P['lit'] > .8 else .30); R = random.Random(seed)
    E_ = [(x0, y)] + [(x0 + (x1 - x0) * i / 9, y + R.uniform(-5, 5)) for i in range(1, 9)] + [(x1 - 14, y), (x1 + 8, y + 26), (x1 - 34, y + 120), (x1 + 4, y + 260), (x1 - 60, y + 420), (x1 - 20, y + 640), (x1 - 80, y + 1300), (x0, y + 1300)]
    if water is not None:
        f = lambda x, k=0: water + 40 * k + 11 * math.sin(x * .013 + t * 7 + k) + 6 * math.sin(x * .031 - t * 11 + k * 2); X = list(range(-80, W + 90, 24))
        for k in range(3): poly(c, [(x, f(x, k)) for x in X] + [(W + 80, H + 300), (-80, H + 300)]); fillc(c, mix(rgb(P['flood'][0]), rgb(P['flood'][1]), .1 + .32 * k)); line(c, [(x, f(x, k)) for x in X], 9 - 2 * k, rgb('F6E2C0') if P['lit'] > .8 else rgb('B8A8D8'), .75 - .18 * k)
    poly(c, E_); lgrad(c, 0, y, 0, y + 700, ((0, mix(rgb(P['mid']), rgb(P['lo']), .3)), (.4, rgb(P['lo'])), (1, rgb(P['deep'])))); c.fill(); c.save(); poly(c, E_); c.clip(); [line(c, [(x0 + 60 * i, y + 66 + 74 * j + 16 * math.sin(i * .6 + j)) for i in range(20)], R.uniform(8, 24), rgb(P['line'] if j % 2 else P['dark']), .26) for j in range(9)]; c.restore(); line(c, E_[:11], 12, mink(P['lit'])); line(c, [(x0, y + 13), (x1 - 26, y + 13)], 13, rgb(P['hi']), .75); line(c, E_[10:16], 11, mink(P['lit']))
    if water is not None: f2 = lambda x: water + 104 + 13 * math.sin(x * .012 + t * 8) + 6 * math.sin(x * .029 - t * 12); X = list(range(-80, W + 90, 24)); poly(c, [(x, f2(x)) for x in X] + [(W + 80, H + 300), (-80, H + 300)]); lgrad(c, 0, water + 90, 0, water + 700, ((0, rgb(P['flood'][0])), (1, rgb(P['flood'][1])))); c.fill(); line(c, [(x, f2(x)) for x in X], 12, rgb('F6E2C0') if P['lit'] > .8 else rgb('B8A8D8'), .85)
def nest45(c, x, y, t, lit=1.0):
    """What it has collected so far."""
    ink = mink(lit); R = random.Random(3); [line(c, [(x + R.uniform(-150, 110), y - R.uniform(0, 40)), (x + R.uniform(-110, 150), y - R.uniform(0, 70))], R.uniform(6, 12), mt(R.choice(('8A6A48', 'A08458', '6A5038')), lit)) for _ in range(34)]; button45(c, x - 96, y - 64, 58, lit, .3, 'E8375A'); button45(c, x + 72, y - 38, 36, lit, -.4, '2BB5A8'); line(c, [(x + 10, y - 150), (x + 26, y - 30)], 16, ink); line(c, [(x + 10, y - 150), (x + 26, y - 30)], 7, mt('D5DCEC', lit)); c.new_path(); c.arc(x + 9, y - 158, 17, 0, 7); fs45(c, mt('FFC23D', lit), 6, ink)
# ---------------- far away ----------------
def storm45(c, t, u, x0=0.0):
    """Twenty-five miles from the side, 4,300 wide: the storm on the left, him in the sun on the right, and the way of the water between them. x0: where the camera is; u: how far the water has come (0 to 1)."""
    g = lambda x: 1010 - 330 * math.exp(-((x - 560) / 520) ** 2) + .045 * x + 20 * math.sin(x * .006) + 9 * math.sin(x * .021)      # the ground
    c.save(); c.translate(-x0, -240); c.rectangle(-300, -300, 5200, H + 900); s_ = cairo.LinearGradient(500, 0, 2100, 0); s_.add_color_stop_rgb(0, *rgb('4A5488')); s_.add_color_stop_rgb(1, *rgb('4FB0F2')); c.set_source(s_); c.fill(); c.rectangle(-300, 500, 5200, 900); lgrad(c, 0, 520, 0, 1060, ((0, 'FFE9C0', 0), (1, 'FFE0A8', .85))); c.fill()
    [(poly(c, [(x, 1010), (x + 60, 1010 - h), (x + w - 60, 1010 - h), (x + w, 1010)]), fillc(c, 'D88A6A', .55)) for x, w, h in ((1500, 420, 190), (2150, 300, 260), (2700, 520, 170), (3400, 360, 230))]
    G = [(x, g(x)) for x in range(-300, 4700, 30)]; poly(c, G + [(4700, H + 500), (-300, H + 500)]); lgrad(c, 0, 700, 0, 1700, ((0, 'F0A05E'), (.35, 'C8603E'), (1, '6E2C4A'))); c.fill(); [line(c, [(x, g(x) + 60 + 62 * j + 12 * math.sin(x * .008 + j)) for x in range(-300, 4700, 40)], 13, rgb('FFD79C' if j % 2 else '9A3C40'), .28) for j in range(12)]; line(c, G, 11, INK)
    sx, y0 = 3890, g(3890)      # the canyon, cut open: him at the bottom of it
    path(c, ('M', sx - 74, y0 - 6), ('C', sx - 30, y0 + 90, sx - 110, y0 + 170, sx - 52, y0 + 260), ('L', sx + 58, y0 + 260), ('C', sx + 6, y0 + 170, sx + 96, y0 + 90, sx + 60, y0 - 6), 'Z'); fs45(c, '4FB0F2', 11); c.save(); path(c, ('M', sx - 74, y0 - 6), ('C', sx - 30, y0 + 90, sx - 110, y0 + 170, sx - 52, y0 + 260), ('L', sx + 58, y0 + 260), ('C', sx + 6, y0 + 170, sx + 96, y0 + 90, sx + 60, y0 - 6), 'Z'); c.clip(); c.rectangle(sx - 200, y0 - 20, 400, 300); lgrad(c, 0, y0, 0, y0 + 260, ((0, '8ED0F4'), (1, 'FFC680'))); c.fill(); heropack(c, sx + 2, y0 + 256, 104, t, look=(0, -1), mood='happy'); c.restore(); log45(c, sx - 74, y0 + 60, sx + 74, y0 + 66, 20, 1.0, 2, t=t); sun_(c, sx - 150, 690, 66, t)
    xe = lerp(560, sx - 60, u); Q = [(x, g(x) - 9 + 4 * math.sin(x * .04 - t * 9)) for x in range(560, int(max(600, xe)), 24)]; line(c, Q, 30, INK); line(c, Q, 17, rgb('B4703E')); [(oval(c, q[0], q[1] - 6, 15, 5), fillc(c, 'F6E2C0', .8)) for i, q in enumerate(Q) if (i + int(t * 9)) % 7 == 0]
    for i, (x, y, r) in enumerate(((180, 560, 190), (420, 470, 240), (700, 450, 250), (960, 540, 200), (560, 590, 230), (820, 610, 190), (300, 640, 170))): c.new_path(); c.arc(x + 9 * math.sin(t + i), y + 40, r, 0, 7); fillc(c, mix(rgb('2C3154'), rgb('555E92'), .15 * (i % 4)))
    R = random.Random(2); [line(c, [(x, y), (x - 16, y + 60)], 6, rgb('A9C4F0'), .7) for _ in range(90) for x in [R.uniform(130, 1010)] for y in [680 + (R.uniform(0, 420) + t * 900) % 420] if y + 40 < g(x)]
    if (t * 1.3) % 1 < .16: Z = [(610, 640), (560, 760), (625, 770), (566, g(566))]; line(c, Z, 26, SUN_L); line(c, Z, 12, (1, 1, 1))
    for a, b in ((610, sx - 100),): y = 1270; line(c, [(a, y), (b, y)], 10, PAPER); [line(c, [(x, y - 26), (x, y + 26)], 10, PAPER) for x in (a, b)]
    c.restore()
WIG45 = [(760, 470), (640, 560), (800, 650), (560, 740), (430, 690), (330, 800), (470, 900), (700, 880), (780, 990), (610, 1080), (400, 1050), (300, 1150)]
def wig45(k):
    """A point on the canyon of the map, k from 0 (up there) to 1 (the way out)."""
    P_ = WIG45; n = len(P_) - 1; v = clamp(k) * n; i = min(n - 1, int(v)); f = v - i; p0, p1, p2, p3 = P_[max(0, i - 1)], P_[i], P_[i + 1], P_[min(n, i + 2)]; q = lambda j: .5 * (2 * p1[j] + (p2[j] - p0[j]) * f + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * f * f + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * f ** 3); return q(0), q(1)
def race45(c, t, him, water, out=True):
    """A map: the canyon, him, and what is behind him."""
    c.rectangle(-300, -300, W + 600, H + 700); fillc(c, 'F2A766'); R = random.Random(6); [line(c, [(x, y + 70 * j + 22 * math.sin(x * .009 + j * .7)) for x in range(-100, 1240, 40)], R.uniform(12, 34), rgb('FFD79C' if j % 2 else 'DB8450'), .42) for y in (300,) for j in range(24)]
    Q = [wig45(i / 120) for i in range(121)]; line(c, Q, 104, rgb('B4522F')); line(c, Q, 82, rgb('6A2A44')); line(c, Q, 60, rgb('F0B27A'))
    n = int(120 * clamp(water)); (line(c, Q[:n + 1], 60, rgb('A8623A')), [(oval(c, q[0] + 13 * math.sin(i * 2.1), q[1] + 13 * math.cos(i * 1.7), 15, 6), fillc(c, 'F6E2C0', .8)) for i, q in enumerate(Q[:n + 1]) if (i + int(t * 14)) % 5 == 0], [(c.new_path(), c.arc(Q[n][0] + 22 * math.cos(a), Q[n][1] + 22 * math.sin(a), 25, 0, 7), fs45(c, 'F6E2C0', 7)) for a in (t * 5, t * 5 + 2.1, t * 5 + 4.2)]) if n > 1 else None
    x, y = wig45(him); c.save(); c.translate(x, y - 10 * abs(math.sin(t * 16))); head(c, 0, -8, 35, 'scared', halo=False); c.restore()
    if out: x, y = WIG45[-1]; c.save(); c.translate(x - 96, y + 40); rr(c, -76, -36, 152, 72, 12); fs45(c, '2FA36B', 9); text(c, 'EXIT', 0, 20, 54, PAPER); c.restore()

# ---------------- alterations ----------------
def needle45(c, x, y, L_, rot=0.0, lit=1.0, thread=0.0, t=0.0, w=1.0):
    """A needle as long as a telephone pole. x, y: its eye end; it points to rot."""
    ink = mink(lit); th = L_ * .022 * w; c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', 0, -th * .9), ('C', -th * 2.2, -th * 1.2, -th * 2.2, th * 1.2, 0, th * .9), ('L', L_ * .72, th * .72), ('L', L_, 0), ('L', L_ * .72, -th * .72), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fs45(c, mt('D5DCEC', lit), max(4, th * .5), ink); line(c, [(L_ * .10, -th * .30), (L_ * .80, -th * .22)], th * .34, (1, 1, 1), .85); rr(c, th * .2, -th * .34, L_ * .062, th * .68, th * .34); fillc(c, ink)
    if thread > .02: Q = [(L_ * .035, 0), (L_ * .02, th * 4), (-L_ * .05, th * 9 + 6 * math.sin(t * 3)), (-L_ * .12 * thread, th * 12), (-L_ * .24 * thread, th * 9 + 9 * math.sin(t * 2.3))]; line(c, Q, th * 1.05, ink); line(c, Q, th * .55, mt('A8683A', lit))
    c.restore()
def tomato45(c, x, y, s, lit=1.0, pins=True):
    """A pincushion the size of a sofa. x, y: the ground under it; s: its width."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030
    if pins: [(line(c, [(x + s * a, y - s * .44), (x + s * a1, y - s * h)], s * .040, ink), line(c, [(x + s * a, y - s * .44), (x + s * a1, y - s * h)], s * .018, q('E6ECFA')), c.new_path(), c.arc(x + s * a1, y - s * h, s * .046, 0, 7), fs45(c, q(k), s * .018, ink)) for a, a1, h, k in ((-.26, -.36, .86, 'FFC23D'), (-.06, -.10, 1.0, '2BB5A8'), (.13, .17, .90, 'F4F7FF'), (.30, .42, .80, '4A78DC'))]
    path(c, ('M', x - s * .5, y - s * .28), ('C', x - s * .52, y - s * .62, x + s * .52, y - s * .62, x + s * .5, y - s * .28), ('C', x + s * .48, y + s * .03, x - s * .48, y + s * .03, x - s * .5, y - s * .28), 'Z'); fs45(c, q('E0463C'), lw, ink); [(path(c, ('M', x, y - s * .53), ('C', x + s * a, y - s * .46, x + s * a, y - s * .10, x + s * a * .5, y - s * .02)), c.set_source_rgba(*ink, .55), c.set_line_width(s * .020), c.stroke()) for a in (-.40, -.20, .0, .20, .40)]
    poly(c, [(x + s * (.17 if i % 2 == 0 else .065) * math.cos(b), y - s * .52 + s * (.075 if i % 2 == 0 else .030) * math.sin(b)) for i, b in enumerate([math.pi * j / 6 for j in range(12)])]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs45(c, q('4FA35A'), s * .018, ink)
def spool45(c, x, y, s, lit=1.0):
    """Thread, by the mile. x, y: the ground; s: its height."""
    ink = mink(lit); q = lambda v: mt(v, lit); rr(c, x - s * .32, y - s * .88, s * .64, s * .76, s * .06); fs45(c, q('A8683A'), s * .035, ink); [line(c, [(x - s * .31, y - s * (.20 + .075 * i)), (x + s * .31, y - s * (.17 + .075 * i))], s * .018, ink, .45) for i in range(9)]; [(rr(c, x - s * .42, b, s * .84, s * .14, s * .05), fs45(c, q('EBD9B4'), s * .035, ink)) for b in (y - s, y - s * .14)]
def truck45(c, x, y, s, t=0.0, lit=1.0, load=True, sign=True, tilt=0.0, who=None):
    """Her pickup from the side, its nose to the right. x, y: the ground under its middle; s: its length."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .011; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if load: spool45(c, -.355, -.20, .30, lit); tomato45(c, -.10, -.21, .26, lit)
    path(c, ('M', .02, -.21), ('L', .06, -.40), ('C', .07, -.43, .09, -.44, .12, -.44), ('L', .24, -.44), ('C', .27, -.44, .285, -.43, .30, -.40), ('L', .345, -.265), ('L', .345, -.20), 'Z'); fs45(c, q('3FB6B0'), lw, ink); path(c, ('M', .075, -.27), ('L', .10, -.395), ('L', .245, -.395), ('L', .295, -.27), 'Z'); fs45(c, q('BDEBFF'), lw * .8, ink)
    if who: c.save(); path(c, ('M', .075, -.27), ('L', .10, -.395), ('L', .245, -.395), ('L', .295, -.27), 'Z'); c.clip(); who(c); c.restore()
    path(c, ('M', -.50, -.27), ('L', .345, -.27), ('C', .42, -.27, .47, -.25, .49, -.20), ('L', .50, -.085), ('L', -.50, -.085), 'Z'); fs45(c, q('3FB6B0'), lw, ink); c.save(); path(c, ('M', -.50, -.27), ('L', .345, -.27), ('C', .42, -.27, .47, -.25, .49, -.20), ('L', .50, -.085), ('L', -.50, -.085), 'Z'); c.clip(); c.rectangle(-.6, -.135, 1.2, .1); fillc(c, q('F4EBDD')); c.restore(); line(c, [(.035, -.27), (.035, -.09)], .006, ink, .8); line(c, [(.33, -.27), (.33, -.09)], .006, ink, .8)
    if sign: rr(c, -.475, -.255, .485, .112, .012); fs45(c, q('FFF6E2'), lw * .8, ink); text(c, 'ALTERATIONS', -.232, -.170, .074, q('C9313F'))
    c.new_path(); c.arc(.475, -.185, .022, 0, 7); fs45(c, q('FFF3C9'), lw * .8, ink); rr(c, .40, -.105, .115, .03, .01); fs45(c, q('C8D2E8'), lw * .7, ink)
    for a in (-.30, .27): c.new_path(); c.arc(a, -.075, .078, 0, 7); fs45(c, '2C3154', lw, ink); c.new_path(); c.arc(a, -.075, .036, 0, 7); fs45(c, q('E6ECFA'), lw * .8, ink)
    c.restore()
def dot45(c, x, y, r, t=0.0, look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, mood='calm', hands=None, lit=1.0, tape=True, whisper=0.0):
    """The old lady: white bun with pins in it, round glasses, a measuring tape around her neck. x, y: the middle of her face. hands: ((elbow), (hand)) twice, or None. mood: calm, squint, warn."""
    ink = mink(lit); q = lambda v: mt(v, lit); SK = 'C98F6A'
    path(c, ('M', x - r * 1.42, y + r * 9), ('C', x - r * 1.45, y + r * 1.8, x - r * 1.05, y + r * 1.15, x, y + r * 1.02), ('C', x + r * 1.05, y + r * 1.15, x + r * 1.45, y + r * 1.8, x + r * 1.42, y + r * 9), 'Z'); fs45(c, q('5E7FC0'), r * .11, ink); [line(c, [(x + m * r * .16, y + r * 1.1), (x + m * r * .10, y + r * 9)], r * .06, ink, .6) for m in (-1, 1)]; poly(c, [(x - r * .52, y + r * .98), (x, y + r * 1.85), (x + r * .52, y + r * .98)]); fs45(c, q('F2E4D0'), r * .08, ink)
    if tape:
        for m, L_ in ((-1, 3.5), (1, 4.3)): Q = [(x + m * r * .50, y + r * .98), (x + m * r * .80, y + r * 1.7), (x + m * r * .74, y + r * 2.6), (x + m * (r * .80 + r * .05 * math.sin(t * 2 + m)), y + r * L_)]; line(c, Q, r * .44, ink); line(c, Q, r * .30, q('FFD23F')); [line(c, [(x + m * r * .66, y + r * (1.75 + .26 * i)), (x + m * r * (.80 if i % 2 else .74), y + r * (1.75 + .26 * i))], r * .045, ink) for i in range(int((L_ - 1.8) / .26))]
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .10; c.new_path(); c.arc(.05, -1.18, .46, 0, 7); fs45(c, q('EDEAF6'), lw, ink); [(line(c, [(a, -1.0), (b_, d)], .10, ink), line(c, [(a, -1.0), (b_, d)], .045, q('D5DCEC')), c.new_path(), c.arc(b_, d, .10, 0, 7), fs45(c, q(k), .05, ink)) for a, b_, d, k in ((-.15, -.52, -1.72, 'E8375A'), (.30, .66, -1.70, '2BB5A8'))]
    [(oval(c, m * .97, .06, .16, .22), fs45(c, q(SK), lw, ink)) for m in (-1, 1)]; c.new_path(); c.arc(0, 0, .96, 0, 7); fs45(c, q(SK), lw, ink); path(c, ('M', -.98, -.02), ('C', -1.10, -1.20, 1.10, -1.20, .98, -.02), ('C', .80, -.50, .40, -.66, .02, -.60), ('C', -.40, -.66, -.80, -.50, -.98, -.02), 'Z'); fs45(c, q('EDEAF6'), lw, ink); [oval(c, m * .56, .40, .16, .10) or fillc(c, q('F08A72'), .5) for m in (-1, 1)]
    for m in (-1, 1):
        ex, ey = m * .37 + look[0] * .11, .06 + look[1] * .09
        if blink > .5: line(c, [(ex - .12, ey), (ex + .12, ey)], .075, INK)
        else:
            oval(c, ex, ey, .085, .115 if mood != 'squint' else .070); fillc(c, INK); c.new_path(); c.arc(ex + .03, ey - .04, .028, 0, 7); fillc(c, 'FFFFFF')
        b = {'calm': 0, 'squint': .05, 'warn': -.06}[mood]; line(c, [(m * .24 + look[0] * .05, -.34 + b), (m * .54 + look[0] * .05, -.36 - b)], .070, q('B8B4CC'))
        c.new_path(); c.arc(m * .38 + look[0] * .03, .06, .30, 0, 7); c.set_source_rgba(.8, .95, 1, .22); c.fill_preserve(); c.set_source_rgb(*rgb('D9A441')); c.set_line_width(.070); c.stroke()
    line(c, [(-.09, .02), (.09, .02)], .06, rgb('D9A441')); path(c, ('M', -.02, .14), ('C', .12, .26, .10, .34, -.03, .32)); c.set_source_rgba(*INK, .6); c.set_line_width(.06); c.stroke(); my = .62
    if talk > .08: oval(c, 0, my, .16 - .05 * whisper, .04 + (.13 - .05 * whisper) * min(1, talk)); fs45(c, '6A2430', .055, INK)
    else: c.new_path(); c.arc(0, my - .14 if mood != 'warn' else my + .16, .20, math.pi * .2 if mood != 'warn' else math.pi * 1.25, math.pi * .8 if mood != 'warn' else math.pi * 1.75); c.set_source_rgb(*INK); c.set_line_width(.07); c.stroke()
    [line(c, [(m * .62, .30), (m * .74, .24)], .035, INK, .45) for m in (-1, 1)]; c.restore()
    for i, h in enumerate(hands or ()):
        if h: a = (x + (-1, 1)[i] * r * 1.05, y + r * 1.95); e, p = h; w = r * .56; line(c, [a, e, p], w * 1.30, ink); line(c, [a, e, p], w, q('5E7FC0')); c.new_path(); c.arc(p[0], p[1], w * .60, 0, 7); fs45(c, q(SK), w * .17, ink); (thimble45(c, p[0] + w * .1, p[1] - w * .35, w * .8, lit) if i == 1 else None)
# ---------------- the edge, at night ----------------
def rim45(c, t, k, tie=0.0, w=1.0, tod='night', pull=0.0):
    """The edge from the side, from near: two rocks, the gap between them, and the ribbon that holds them. k: how much of the ribbon is there. Returns where the ribbon ends."""
    P = P45(tod); c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 0, 0, 1300, ((0, rgb(P['sky'][0])), (1, rgb(P['sky'][1])))); c.fill(); R = random.Random(4); [(c.new_path(), c.arc(R.uniform(-60, 1140), R.uniform(0, 1100), R.choice((1.8, 2.6, 3.6)), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.3, .95) * P['star']), c.fill()) for _ in range(90)]
    g = 120 * w - 34 * pull
    for m in (-1, 1):
        E_ = [(540 + m * g, H + 500), (540 + m * (g + 30), 1500), (540 + m * (g - 8), 1290), (540 + m * (g + 16), 1130), (540 + m * (g + 6), 1030), (540 + m * (g + 60), 1000), (540 + m * 900, 985), (540 + m * 900, H + 500)]; poly(c, E_); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 540 + m * g, 0, 540 + m * 700, 500, ((0, rgb(P['hi'])), (.4, rgb(P['mid'])), (1, rgb(P['lo'])))); c.fill(); c.save(); poly(c, E_); c.clip(); [line(c, [(540 + m * (g + 40 * i), 1080 + 70 * j + 20 * math.sin(i * .5 + j)) for i in range(-1, 22)], R.uniform(8, 24), rgb(P['line'] if j % 2 else P['dark']), .30) for j in range(13)]; c.restore(); line(c, E_[:7], 12, mink(P['lit'])); line(c, [(540 + m * (g + 62), 1013), (540 + m * 900, 998)], 14, rgb(P['line']), .6)
    P_ = [(540 - g - 8, 1040), (540 + g + 8, 1062), (540 - g - 8, 1092), (540 + g + 8, 1118), (540 - g - 8, 1150)]; n = k * 4; e = P_[0]
    for i in range(4):
        u = clamp(n - i)
        if u > .01: p, q = P_[i], P_[i + 1]; e = (lerp(p[0], q[0], u), lerp(p[1], q[1], u)); line(c, [p, e], 38, mink(.9)); line(c, [p, e], 25, RIB); line(c, [(p[0], p[1] - 6), (e[0], e[1] - 6)], 5, (1, 1, 1), .35)
    if tie > .02: bow(c, 540 - g - 6, 1052, 210 * out_back(min(1, tie), 1.8), t, .35, 1.0)
    return e, g
