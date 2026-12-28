"""Dusty Disasters DL05: the Olympic marathon of 1904, told by race numbers and one finish tape. Timeline, helpers and set pieces: people who run, cloth numbers, the tape, open cars, a stadium, a road of dust. The frame is a running track with somebody on it."""
import sys, re
import widescreen
from dd_kit import *
import dd_kit as K
import script_ddl05 as SCR
G = .10
HOLD = dict(open1=.55, open2=.75, open3=.60, open4=.95, open5=2.3, sta1=.45, sta2=.45, sta3=.75, sta4=.70, sta5=.60, sta6=.95, lor1=.45, lor2=.50, lor3=.70, lor4=.85, lor5=.50, lor6=.60, lor7=.75, lor8=1.1,
 car1=.45, car2=.55, car3=.60, car4=.55, car5=1.0, car6=1.0, tau1=.50, tau2=.55, tau3=.55, tau4=.85, tau5=.60, tau6=1.4, hic1=.50, hic2=.60, hic3=.65, hic4=.80, hic5=.25, luc1=.60, hic6=.70, hic7=.60, hix1=.65, hic8=1.0,
 man1=.85, man2=.80, man3=.25, luc2=.60, man4=.25, luc3=.60, man5=1.3, dif1=.50, dif2=.65, dif3=1.2, dif4=.20, sul1=.80, dif5=.60, dif6=1.2, cor1=.60, cor2=.55, cor3=1.2, cor4=.75, cor5=.70, cor6=1.1, end1=.60, end2=.80, end3=3.2)
GAP = dict(open1=.25, sta1=.50, lor1=.55, car1=.55, tau1=.60, hic1=.60, man1=.60, dif1=.55, cor1=.60, end1=.55, luc1=.18, hix1=.25, luc2=.15, luc3=.15, sul1=.10)
PLAN = [(k, GAP.get(k, G), HOLD[k]) for k, _, _ in SCR.LINES]
L, TOTAL = timeline('ddl05', PLAN, .06); TOTAL = round(TOTAL * 12) / 12
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word, [w for w, _, _ in L[key].words]); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.30, n=1, lead=.08): return max(0.001, out_back((since(key, word, n) + lead) / d, 2)) if since(key, word, n) + lead > 0 else 0
class At:
    def __init__(s, c, x, y, z=1.0, rot=0, sx=None): z = max(.01, z); s.a = (c, x, y, z, rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx if sx else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Clip:
    def __init__(s, c, x0, y0, x1, y1): s.c, s.b = c, (x0, y0, x1 - x0, y1 - y0)
    def __enter__(s): s.c.save(); s.c.new_path(); s.c.rectangle(*s.b); s.c.clip()
    def __exit__(s, *a): s.c.restore()
def light(c, x, y, r, col=rgb('FFE9A8'), a=.6): g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def dim(c, a, col=(.10, .07, .05)): c.set_source_rgba(*col, a); c.rectangle(0, 0, W, H); c.fill()
def flat(c, pts, col, a=1): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col, a); c.fill()
sin, cos, pi = math.sin, math.cos, math.pi

# ---------- colours ----------
CLAY, CLAY2, DUST, DUST2, DUST3 = rgb('CF6B45'), rgb('A94F33'), rgb('E4C48E'), rgb('D2A96C'), rgb('B5884E'); SKY1, SKY2, HAZE = rgb('F4DFAE'), rgb('EBC98B'), rgb('F8EBC9'); OLIVE, OLIVE2, HAY, HAY2 = rgb('8E9455'), rgb('6C7440'), rgb('DDBB5C'), rgb('C29A3F')
RED, TEAL, PLUM, IRON, STEEL, WOOD, WOOD2, STONE, STONE2, STONE3 = rgb('C5392F'), rgb('2E7C7A'), rgb('6B3F5E'), rgb('3B3D49'), rgb('8F98A3'), rgb('AC7A49'), rgb('77502F'), rgb('D9C6A3'), rgb('BFA67C'), rgb('97805A'); GLASS, ROSE, LEAF, BLUE, PEACH, BRICK = rgb('BFD8D4'), rgb('E7A596'), rgb('7E9A58'), rgb('4A7FA5'), rgb('F4A259'), rgb('A9503A')

# ---------- numbers and the tape ----------
def bib(c, n, x, y, w=150, rot=0, k=1.0, col=WHITE, pins=True, t=0):
    """A race number printed on cloth, held by four pins. w: its width."""
    if k <= .02: return
    with At(c, x, y, w / 150 * min(1.12, k), rot):
        f = 3 * sin(t * 6); cut(c, [(-75, -56), (0, -52 + f * .4), (75, -56), (72 + f * .5, 0), (76, 57), (0, 53 + f), (-76, 57), (-73, 0)], col, sh=.6, sd=3, jit=1); z = min(104, 104 * 128 / width(str(n), 104)); ink(c, str(n), 0, z * .40, z, NAVY)
        if pins: [line(c, [(a - 7, b - 3), (a + 7, b + 3)], 4, STEEL) for a in (-62, 62) for b in (-44, 45)]
def tape(c, x0, x1, y, t, cut_=0.0, knots=0, posts=True, at=None, w=26, h=330, bow=0.0):
    """The finish tape between two posts. cut_: how long ago it was broken (0 = whole). knots: how often it has been tied together again. bow: how far somebody pushes it."""
    if posts: [(strip(c, a, y + h, a, y - 90, 26, WOOD2, sh=.8), disc(c, a, y - 100, 24, MUST, 12, sh=.6)) for a in (x0, x1)]
    xm = at if at is not None else (x0 + x1) / 2; sag = lambda u: 26 * 4 * u * (1 - u) + 4 * sin(t * 3 + u * 9)
    if cut_ <= 0:
        P = [(lerp(x0, x1, i / 22) + bow * math.exp(-((i / 22 - (xm - x0) / (x1 - x0)) * 7) ** 2), y + sag(i / 22)) for i in range(23)]; cut(c, [(a, b - w / 2) for a, b in P] + [(a, b + w / 2) for a, b in P[::-1]], WHITE, sh=.9, jit=.6, sd=2); line(c, [(a, b) for a, b in P], 5, RED)
        for i in range(knots):
            u = (.5, .36, .64)[i % 3]; kx, ky = lerp(x0, x1, u), y + sag(u); [cut(c, [(kx, ky), (kx + e * 40, ky - 28), (kx + e * 50, ky + 4), (kx + e * 32, ky + 12)], WHITE, sh=.6, sd=5 + i) for e in (-1, 1)]; [cut(c, [(kx, ky), (kx + e * 18, ky + 44), (kx + e * 34, ky + 38)], WHITE, sh=.4, sd=8 + i) for e in (-1, 1)]; disc(c, kx, ky, 15, RED, 9, sh=.4)
    else:
        q = min(1, cut_ / .7)
        for e, a in ((1, x0), (-1, x1)):
            l = abs(xm - a); P = [(a + e * l * i / 14 * (1 - .52 * q * (i / 14)), y + sag(0) + (h * .86) * q * (i / 14) ** 1.6 + 26 * (1 - q * .7) * sin(t * 8 + i * .8) * (i / 14)) for i in range(15)]; cut(c, [(p, r - w / 2) for p, r in P] + [(p, r + w / 2) for p, r in P[::-1]], WHITE, sh=.7, jit=.6, sd=3); line(c, P, 5, RED)

# ---------- people ----------
WHO = dict(lorz=dict(n=31, skin=SKINS[0], hair='side', haircol=rgb('8A5A2E'), coat=TEAL, legs=CREAM), hicks=dict(n=20, skin=SKINS[4], hair='short', haircol=rgb('4A3226'), coat=WHITE, legs=NAVY, tash=False), corey=dict(n=7, skin=SKINS[1], hair='short', haircol=INKY, coat=RED, legs=WHITE, tash=True), carv=dict(n=3, skin=SKINS[1], hair='short', haircol=INKY, coat=WHITE, legs=rgb('4B4038'), tash=True, hat='flat', hatcol=NAVY, sleeves=True),
 tau=dict(n=35, skin=SKINS[3], hair='curls', haircol=INKY, coat=rgb('E3D2A6'), legs=rgb('7A6A4E'), bare=True), mash=dict(n=36, skin=SKINS[3], hair='curls', haircol=INKY, coat=rgb('B9C7B0'), legs=rgb('5B5F55')), garcia=dict(n=23, skin=SKINS[1], hair='side', haircol=INKY, coat=HAY, legs=PLUM), newton=dict(n=12, skin=SKINS[0], hair='curls', haircol=rgb('A4532A'), coat=PLUM, legs=WHITE), r1=dict(n=10, skin=SKINS[4], hair='side', haircol=rgb('B0763A'), coat=BLUE, legs=WHITE), r2=dict(n=26, skin=SKINS[1], hair='short', haircol=BROWN, coat=WHITE, legs=BLUE, tash=True), r3=dict(n=13, skin=SKINS[0], hair='rim', haircol=BROWN, coat=OLIVE, legs=CREAM), r4=dict(n=45, skin=SKINS[0], hair='short', haircol=rgb('C9892E'), coat=ROSE, legs=NAVY),
 lucas=dict(coat=rgb('7B5B3E'), legs=rgb('5A412C'), shirt=WHITE, tie=RED, hair='side', haircol=rgb('3D2B22'), tash=True, glasses=True, skin=SKINS[0]), helper=dict(coat=rgb('4E5E48'), legs=IRON, shirt=WHITE, tie=MUST, hair='short', haircol=rgb('9A5A2A'), skin=SKINS[4]), sull=dict(coat=NAVY, legs=NAVY, shirt=WHITE, tie=CLAY, hair='side', haircol=rgb('77706A'), tash=True, skin=SKINS[0]), offi=dict(coat=IRON, legs=IRON, shirt=WHITE, tie=TEAL, hair='rim', haircol=rgb('CFC8BA'), beard=True, skin=SKINS[0]), press=dict(coat=PLUM, legs=BROWN, shirt=WHITE, tie=MUST, hair='short', haircol=BROWN, glasses=True, skin=SKINS[1]), doc=dict(coat=WHITE, legs=IRON, shirt=GLASS, tie=NAVY, hair='rim', haircol=rgb('8A7C6A'), glasses=True, skin=SKINS[4]), prot=dict(coat=rgb('8A3A32'), legs=IRON, shirt=WHITE, tie=NAVY, hair='rim', haircol=BROWN, tash=True, skin=SKINS[4]), hist=dict(coat=TEAL, legs=IRON, shirt=WHITE, tie=MUST, hair='curls', haircol=rgb('B9B2A6'), glasses=True, skin=SKINS[0]), coun=dict(coat=BLUE, legs=NAVY, shirt=WHITE, hair='short', haircol=rgb('5A3A26'), glasses=True, beard=True, skin=SKINS[0]),
 lady=dict(coat=ROSE, legs=ROSE, hair='bun', haircol=rgb('6B4328'), skin=SKINS[0]), lady2=dict(coat=LEAF, legs=LEAF, hair='bun', haircol=rgb('B0763A'), skin=SKINS[4]), gent=dict(coat=rgb('9A7E58'), legs=BROWN, shirt=WHITE, tie=NAVY, hair='short', haircol=BROWN, skin=SKINS[1]))
FACE = ('hair', 'haircol', 'tash', 'beard', 'glasses', 'hat', 'hatcol')
def boater(c, x, y, r, rot=0, band=RED):
    with At(c, x, y, r / 100, rot): cut(c, [(-80, -78), (-76, -138), (76, -138), (80, -78)], HAY, sh=.5, sd=2); box(c, 0, -90, 154, 24, band, sh=0, edge=0); box(c, 0, -76, 250, 18, shade(HAY, -.12), sh=.6)
def man(c, name, x, y, s, hat=None, num=False, **k):
    """Somebody who stands and looks at us. hat: a straw hat, by the colour of its band. num: with the race number."""
    o = {a: b for a, b in WHO[name].items() if a not in ('n', 'bare', 'sleeves')}; o.update(k); lean = o.get('lean', 0); q = s / 1000; r = doll(c, x, y, s, **o); P = lambda u, v: (x + u * q * cos(lean) - v * q * sin(lean), y + u * q * sin(lean) + v * q * cos(lean))
    if name in ('lady', 'lady2') and not o.get('legless') and not o.get('back'):
        with At(c, x, y, q, lean): cut(c, [(-122, -330), (122, -330), (196, -20), (-196, -20)], shade(o['coat'], .10), sh=.7, sd=3); [line(c, [(a * 100, -315), (a * 165, -34)], 6, shade(o['coat'], .26), .6) for a in (-.6, 0, .6)]
    if num: bib(c, WHO[name]['n'], *P(0, -470), 168 * q, lean)
    if hat: boater(c, *P(0, -790), 118 * q, lean + (o.get('tilt') or 0), hat)
    return r
def runner(c, name, x, y, s, p, lean=.13, stride=1.0, mouth='flat', num=True, lift=0, look=(.7, 0), arms=1.0, legs_=None, brow=0, armsL=None, armsR=None, tilt=0, blink=False, left=False, sweat=0, legcol=None):
    """Somebody who runs, seen from the side: knees, elbows and all. x, y: the ground under the body, s: height, p: where he is in his step, in radians (two steps are one round). lift: how far he hangs in the air."""
    o = WHO[name]; q = s / 1000; col, lg, sk = o['coat'], legcol or o['legs'], o['skin']; long_ = o.get('sleeves'); c.save(); c.translate(x, y - lift - 26 * q * abs(cos(p)) * stride); c.scale(-1 if left else 1, 1)
    hipx, hipy = 0, -455 * q; T_, S_ = 215 * q, 225 * q
    def leg(ph, dark):
        a = .12 + .78 * stride * sin(ph); b = .16 + 1.35 * stride * max(0, cos(ph)) + .12 * stride; kx, ky = hipx + T_ * sin(a), hipy + T_ * cos(a); fx, fy = kx + S_ * sin(a - b), ky + S_ * cos(a - b); m = lambda w: shade(w, .16) if dark else w; f = a - b + .1
        strip(c, kx, ky, fx, fy, 62 * q, m(sk), 44 * q, sh=.4); cut(c, [(fx - 26 * q * cos(f), fy + 26 * q * sin(f) - 8 * q), (fx + 80 * q * cos(f), fy - 80 * q * sin(f) + 6 * q), (fx + 84 * q * cos(f) + 26 * q * sin(f), fy - 84 * q * sin(f) + 30 * q), (fx - 30 * q * cos(f) + 26 * q * sin(f), fy + 30 * q * sin(f) + 30 * q)], m(sk) if o.get('bare') else m(INKY if name != 'carv' else WOOD2), sh=.4, sd=2)
        strip(c, hipx, hipy - 10 * q, lerp(hipx, kx, .92), lerp(hipy, ky, .92), 112 * q, m(lg), 92 * q, sh=.5); pin(c, kx, ky, 8 * q)
    dx, dy = 285 * q * sin(lean), -285 * q * cos(lean); shx, shy = hipx + dx, hipy + dy
    def arm(ph, dark, fixed=None):
        a, b = fixed if fixed else (-.30 - .62 * arms * sin(ph), 1.38); m = lambda w: shade(w, .16) if dark else w; ox = 40 * q if dark else -70 * q; ex, ey = shx + ox + 138 * q * sin(a), shy + 44 * q + 138 * q * cos(a); hx, hy = ex + 128 * q * sin(a + b), ey + 128 * q * cos(a + b); disc(c, hx, hy, 34 * q, m(sk), 9, sh=.4); strip(c, ex, ey, hx, hy, 56 * q, m(col if long_ else sk), 44 * q, sh=.4); strip(c, shx + ox, shy + 40 * q, ex, ey, 66 * q, m(col), 56 * q, sh=.5); pin(c, ex, ey, 7 * q); return hx, hy
    arm(p, True, armsL); leg(p + pi, True)
    c.save(); c.translate(hipx, hipy); c.rotate(lean); cut(c, [(-88 * q, 10 * q), (-104 * q, -240 * q), (-70 * q, -318 * q), (70 * q, -318 * q), (108 * q, -240 * q), (90 * q, 10 * q)], col, sh=.7, sd=4, jit=2 * q)
    if num: c.save(); c.scale(-1 if left else 1, 1); bib(c, o['n'], 30 * q, -190 * q, 142 * q, 0); c.restore()
    c.restore(); leg(p, False)
    f = {a: b for a, b in o.items() if a in FACE}; face(c, shx + 170 * q * sin(lean) + 10 * q, shy - 150 * q * cos(lean), 116 * q, sk, look=look, mouth=mouth, brow=brow, tilt=lean * .5 + tilt, blink=blink, **f)
    H_ = arm(p + pi, False, armsR)
    if sweat: [flat(c, [(shx + a * q + 6 * q, shy - b * q), (shx + a * q - 9 * q, shy - (b - 26) * q), (shx + a * q + 9 * q, shy - (b - 30) * q)], BLUE) for a, b in ((-150, 190 + 30 * sin(p)), (-120, 280 + 20 * cos(p)))]
    m = c.get_matrix(); c.restore(); inv = c.get_matrix(); inv.invert(); return inv.transform_point(*m.transform_point(*H_))
def talkm(t, a='flat', on_=True): return a if not on_ or int(t * 8) % 3 == 0 else 'talk'
def saying(key, a='flat'): return talkm(NOW[0], a, S0(key) - .02 < NOW[0] < S1(key))
def crowd(c, y, r, n, t, seed=1, x0=-20, x1=1940, jump=0.0, look=(0, .3), names=('gent', 'lady', 'press', 'lady2', 'offi', 'hist', 'helper', 'prot'), arms=False, mouth='smile'):
    """People in a row, seen down to the shoulders. jump: how much they cheer."""
    g = random.Random(seed)
    for i in range(n):
        k = names[g.randrange(len(names))]; o = {a: b for a, b in WHO[k].items() if a in FACE}; x = lerp(x0, x1, (i + .5) / n) + g.uniform(-9, 9); yy = y + g.uniform(-10, 10) - jump * r * .5 * abs(sin(t * 7 + i * 1.9)); q = WHO[k]['coat']
        if arms and g.random() < .6: [strip(c, x + e * r * 1.0, yy + r * 1.6, x + e * r * (1.5 + .2 * sin(t * 9 + i)), yy - r * 1.3, r * .5, q, sh=.4) or disc(c, x + e * r * (1.5 + .2 * sin(t * 9 + i)), yy - r * 1.5, r * .3, WHO[k]['skin'], 8, sh=.3) for e in (-1, 1)]
        cut(c, [(x - r * 1.5, yy + r * 5), (x - r * 1.25, yy + r * 1.35), (x + r * 1.25, yy + r * 1.35), (x + r * 1.5, yy + r * 5)], q, sh=.6, sd=i); face(c, x, yy, r, WHO[k]['skin'], look=look, mouth=mouth if g.random() < .7 else ('talk' if int(t * 6 + i) % 2 else 'smile') if jump else 'flat', **o)
        if o['hair'] != 'bun' and g.random() < .7: boater(c, x, yy, r, 0, (RED, NAVY, TEAL)[i % 3])
        elif o['hair'] == 'bun': cut(c, [(x - r * 1.5, yy - r * .75), (x - r * .7, yy - r * 1.35), (x + r * .7, yy - r * 1.35), (x + r * 1.5, yy - r * .75)], (CREAM, MUST, ROSE)[i % 3], sh=.5, sd=i); disc(c, x + r * .6, yy - r * 1.2, r * .32, RED, 8, sh=.3)

# ---------- places ----------
def sky(c, mood='hot', t=0, sun=True, clouds=False):
    a, b = dict(hot=(SKY1, SKY2), pale=(HAZE, rgb('EBDCB4')), blue=(rgb('BFD9D3'), rgb('A3C6C2')), dusk=(rgb('E8AE86'), rgb('D48E74')), dust=(rgb('DDB980'), rgb('CDA365')))[mood]; sheet(c, a, 'dots' if mood in ('hot', 'dusk') else None)
    if sun and mood in ('hot', 'dusk'): [strip(c, 1500, 190, 1500 + 900 * cos(q), 190 + 900 * sin(q), 26, mix(a, b, .6), 130, sh=0, edge=0) for q in [2 * pi * i / 14 + t * .05 for i in range(14)]]; disc(c, 1500, 190, 104, rgb('EE8434'), 22, sh=1)
    if clouds: [cloud(c, x + 14 * sin(t * .5 + x), y, s, WHITE) for x, y, s in ((330, 210, .9), (1080, 150, .7), (1660, 260, 1.05))]
def puffs(c, x, y, s, t, n=7, a=.62, col=HAZE, seed=1, up=1.0, drift=-1):
    """A cloud of dust that rolls: thin round pieces that grow and rise, light enough to see through."""
    g = random.Random(seed); c.push_group()
    for i in range(int(n * 1.7)):
        v = (t * g.uniform(.5, .9) + g.random()) % 1; r = s * (22 + 50 * v) * g.uniform(.6, 1.1); disc(c, x + drift * s * (30 + 330 * v) + g.uniform(-40, 40) * s, y - s * up * (20 + 170 * v * g.uniform(.6, 1.2)), r * (1 if v < .85 else (1 - v) / .15 + .02), shade(col, g.uniform(-.05, .16)), 13, sh=.22, edge=.25, sd=i)
    c.pop_group_to_source(); c.paint_with_alpha(a)
def road(c, y, t, v=420, col=DUST, stones=True):
    slab(c, -60, y, W + 60, H + 60, col, sh=1, sd=3); slab(c, -60, y, W + 60, y + 20, shade(col, .14), sh=0, edge=0, sd=4)
    if stones: [cut(c, [(X - 60 * z, Y), (X, Y - 9 * z), (X + 74 * z, Y), (X, Y + 9 * z)], shade(col, .15 if i % 2 else -.2), sh=0, edge=0, sd=i) for i in range(16) for z in (.6 + .5 * (i % 3),) for X, Y in (((i * 317 - t * v) % 2300 - 190, y + 46 + (i * 83) % 260),)]
def country(c, t, v=420, y=720, mood='hot', hills=True, posts=True, sun=True, sd=2, col=DUST):
    """Out of town, along the road. v: how fast it goes by."""
    sky(c, mood, t, sun); ph = lambda k: t * v / 900 * k
    if hills: ridge(c, y - 190, mix(HAY, SKY2, .45), 60, 900, ph(.5), sd=sd); ridge(c, y - 100, HAY, 44, 700, ph(1.1), sd=sd + 1); ridge(c, y - 34, OLIVE, 22, 560, ph(2.2), sd=sd + 2)
    for i in range(4): X = (i * 610 + 130 - t * v * .45) % 2440 - 240; tree(c, X, y - 24, 1.3 + .3 * (i % 2), (OLIVE2, LEAF)[i % 2], WOOD2)
    road(c, y, t, v, col)
    if posts: [strip(c, X, y + 16, X, y - 74, 16, WOOD2, sh=.6) for i in range(9) for X in ((i * 270 - t * v * .8) % 2430 - 230,)]; line(c, [(-40, y - 54), (W + 40, y - 52)], 6, WOOD)
def stadium(c, t, cheer=0.0, y=640, sd=1, track=True, people=True, mood='blue'):
    """Francis Field: a stone gymnasium with two towers, a stand full of hats, and the track."""
    sky(c, mood, t, clouds=mood == 'blue'); [(slab(c, a - 86, 60, a + 86, 420, STONE, sh=1.1, sd=1), [slab(c, a - 90 + 62 * i, 30, a - 52 + 62 * i, 66, STONE, sh=.5, sd=2) for i in range(3)], [slab(c, a - 22, b, a + 22, b + 66, IRON, sh=-.2, edge=0, sd=3) for b in (120, 250)]) for a in (800, 1120)]; slab(c, 330, 170, 1590, 440, STONE2, sh=.8, sd=4); [slab(c, 380 + 95 * i, 210, 430 + 95 * i, 300, IRON, sh=-.2, edge=0, sd=5) for i in range(13) if not 3 <= i <= 8]; cut(c, [(900, 440), (900, 250), (960, 200), (1020, 250), (1020, 440)], WOOD2, sh=-.3, sd=6)
    for i, a in enumerate((180, 560, 1360, 1740)): strip(c, a, 420, a, 90, 10, BROWN, sh=.4); cut(c, [(a, 96), (a + 100, 104 + 9 * sin(t * 5 + i)), (a + 92, 134 + 9 * sin(t * 5 + i + .6)), (a + 104, 160 + 9 * sin(t * 5 + i + 1)), (a, 156)], (RED, TEAL, MUST, NAVY)[i], sh=.6, sd=i)
    slab(c, -60, 372, W + 60, y + 20, WOOD, sh=1, sd=7, tex='lines')
    if people: [crowd(c, 420 + 84 * j, 27, 19 + (j % 2), t + j, seed=sd * 10 + j, jump=cheer, arms=cheer > .4) for j in range(3)]
    slab(c, -60, y - 20, W + 60, y + 34, STONE, sh=1, sd=8)
    if track: slab(c, -60, y + 30, W + 60, H + 60, CLAY, sh=.6, sd=9); [line(c, [(-20, y + 30 + 96 * i + 30), (W + 20, y + 30 + 96 * i + 30)], 7, CREAM, .85) for i in range(1, 5)]

# ---------- cars ----------
def auto(c, x, y, s, t, col=RED, riders=(), v=1.0, rot=0, dead=False, left=False, hats=True, driver='gent', wave_=0, mouths=None):
    """An open car of 1904: big thin wheels, two benches, brass lamps. x, y: the road under its middle. riders: who sits in the back."""
    j = 0 if dead or not v else 5 * sin(t * 19) + 3 * sin(t * 31)
    with At(c, x, y, s, rot):
        if left: c.scale(-1, 1)
        c.translate(0, j * .5); g = shade(col, .22); hs = []
        def sit(k, X, Y, z, **o):
            q = {a: b for a, b in WHO[k].items() if a not in ('n', 'bare', 'sleeves')}; q.update(o); h_ = doll(c, X, Y, z, legless=True, **q); (boater(c, X, Y - .79 * z, .118 * z, 0, (NAVY, RED, TEAL)[int(X) % 3]) if hats and k not in ('lorz', 'carv') and q.get('hair') != 'bun' and not q.get('hat') else None); hs.append(h_)
        for i, k in enumerate(riders): X = -210 + 108 * i; sit(k, X, 30 - 24 * i, 500, look=(.5, 0), mouth=(mouths or {}).get(k, 'flat'), armR=((150 + 24 * sin(t * 9), 20) if wave_ == k else (26, 40)), armL=(16, 20))
        cut(c, [(-330, -120), (-344, -300), (-300, -318), (-270, -200), (-60, -190), (-40, -110)], g, sh=.9, sd=1)
        if driver: sit(driver, 74, 40, 500, look=(.8, 0), armL=(30, 60), armR=(46, 52))
        strip(c, 150, -150, 196, -262, 12, IRON, sh=.4); disc(c, 200, -268, 46, IRON, 14, ry=12, rot=.4, sh=.5); cut(c, [(-60, -110), (-46, -262), (-6, -270), (14, -190), (130, -180), (150, -110)], g, sh=.8, sd=2)
        cut(c, [(-340, -76), (-336, -190), (-40, -178), (180, -170), (196, -214), (334, -206), (344, -76)], col, sh=1.2, sd=3); [line(c, [(224 + 26 * i, -190), (224 + 26 * i, -100)], 6, shade(col, .3)) for i in range(4)]; line(c, [(-320, -128), (170, -122)], 5, MUST); disc(c, 356, -170, 30, MUST, 12, sh=.6); disc(c, 366, -170, 18, HAZE, 10, sh=0)
        for X in (-226, 232):
            r = 92; q = 0 if dead else t * 9 * v; disc(c, X, -r, r, IRON, 24, sh=.8); disc(c, X, -r, r - 17, DUST2, 24, sh=0, edge=0); [line(c, [(X, -r), (X + (r - 14) * cos(q + pi * i / 5), -r + (r - 14) * sin(q + pi * i / 5))], 7, MUST) for i in range(10)]; disc(c, X, -r, 17, IRON, 10, sh=.3); cut(c, [(X - 108, -110), (X - 74, -196), (X, -220), (X + 74, -196), (X + 108, -110), (X + 78, -168), (X, -194), (X - 78, -168)], g, sh=.6, sd=5)
        if dead: [disc(c, 270 + 20 * sin(t * 2 + i) + 14 * i, -230 - ((t * 90 + 70 * i) % 280), 26 + ((t * 90 + 70 * i) % 280) * .16, shade(STEEL, -.3 + .1 * (i % 2)), 11, sh=.4) for i in range(4)]
    return hs

# ---------- things ----------
def table(c, y, col=WOOD): slab(c, -60, y, W + 60, H + 60, col, sh=1.3, sd=2, tex='lines'); slab(c, -60, y, W + 60, y + 26, shade(col, .18), sh=0, edge=0, sd=3)
def well(c, x, y, s, t=0, one=True):
    with At(c, x, y, s): [strip(c, a, -120, a, -420, 26, WOOD2, sh=.7) for a in (-130, 130)]; cut(c, [(-210, -400), (0, -520), (210, -400), (190, -370), (0, -470), (-190, -370)], BRICK, sh=1, sd=1); strip(c, -130, -330, 130, -330, 26, WOOD, sh=.5); line(c, [(20, -330), (20, -210 + 8 * sin(t * 2))], 6, BROWN); cut(c, [(-20, -214 + 8 * sin(t * 2)), (60, -214 + 8 * sin(t * 2)), (50, -140 + 8 * sin(t * 2)), (-10, -140 + 8 * sin(t * 2))], STEEL, sh=.6, sd=2); slab(c, -170, -150, 170, 0, STONE2, sh=1.2, sd=3); [slab(c, -160 + 82 * i + 30 * (j % 2), -140 + 46 * j, -90 + 82 * i + 30 * (j % 2), -102 + 46 * j, shade(STONE3, .1 * ((i + j) % 2)), sh=.2, sd=4) for j in range(3) for i in range(4) if i < 3 or j % 2 == 0]
def dog(c, x, y, s, p, col=rgb('9C6B3C'), left=False, open_=True):
    """A farm dog at full speed, from the side."""
    with At(c, x, y - 22 * s * abs(sin(p)), s, -.06 * sin(p), None):
        if left: c.scale(-1, 1)
        for k, (X, ph) in enumerate(((-130, 0), (-110, .7), (130, pi), (150, pi + .7))): a = .95 * sin(p + ph); kx, ky = X + 70 * sin(a), -110 + 70 * cos(a); strip(c, X, -130, kx, ky, 40, shade(col, .18 * (k % 2 == 0)), 26, sh=.4); strip(c, kx, ky, kx + 70 * sin(a - .5), ky + 62 * cos(a - .5), 26, shade(col, .18 * (k % 2 == 0)), 18, sh=.4)
        strip(c, -180, -180, -290, -250 + 40 * sin(p * 2), 30, col, 12, sh=.5); cut(c, [(-190, -200), (-150, -226), (120, -232), (190, -220), (200, -130), (120, -112), (-40, -140), (-160, -110), (-200, -140)], col, sh=1, sd=1); cut(c, [(150, -230), (210, -300), (290, -296), (300, -250), (240, -190), (180, -170)], col, sh=.7, sd=2); cut(c, [(280, -290), (376, -262), (380, -240), (286, -240)], shade(col, -.15), sh=.5, sd=3); disc(c, 376, -262, 14, INKY, 9, sh=.2)
        if open_: cut(c, [(284, -238), (366, -226 + 10 * sin(p * 2)), (290, -200)], rgb('7A2A24'), sh=.3, sd=4); [flat(c, [(300 + 24 * i, -240), (312 + 24 * i, -240), (306 + 24 * i, -224)], WHITE) for i in range(3)]
        cut(c, [(212, -290), (180, -300 + 12 * sin(p)), (150, -240 + 12 * sin(p)), (196, -236)], shade(col, .3), sh=.5, sd=5); dot(c, 268, -272, 9, INKY)
def fruit(c, x, y, r, kind='peach', rot=0, bad=0):
    with At(c, x, y, r / 60, rot): q = PEACH if kind == 'peach' else rgb('9DB04A'); q = mix(q, BROWN, bad * .45); disc(c, -14, 2, 52, q, 14, sh=.8); disc(c, 16, 0, 50, shade(q, -.08), 14, sh=.2); (dot(c, 24, 6, 20, CLAY, .45) if kind == 'peach' else None); strip(c, 2, -44, 10, -74, 9, BROWN, sh=.3); cut(c, [(8, -62), (44, -84), (62, -64), (30, -52)], LEAF, sh=.4, sd=1); [dot(c, a, b, z, BROWN, .8 * bad) for a, b, z in ((-24, 14, 12), (18, -12, 9), (6, 30, 8))] if bad else None
def bottle(c, x, y, s, lab='BRANDY', col=rgb('8A4A22'), rot=0):
    with At(c, x, y, s, rot): slab(c, -22, -250, 22, -150, shade(col, .1), sh=.6, sd=1); cut(c, [(-66, 0), (-68, -130), (-22, -176), (22, -176), (68, -130), (66, 0)], col, sh=1, sd=2); slab(c, -26, -276, 26, -240, WOOD, sh=.4, sd=3); slab(c, -58, -116, 58, -34, CREAM, sh=.3, sd=4); ink(c, lab, 0, -62, min(38, 38 * 100 / max(1, width(lab, 38))), NAVY)
def eggs(c, x, y, s, n=1):
    for i in range(n): disc(c, x + 80 * s * i, y - 44 * s, 40 * s, WHITE, 16, ry=52 * s, rot=.1 * i, sh=.8)
def cup(c, x, y, s, t=0, steam=True):
    with At(c, x, y, s): disc(c, 0, -8, 130, WHITE, 20, ry=26, sh=.8); cut(c, [(-88, -120), (88, -120), (66, -30), (30, -14), (-30, -14), (-66, -30)], WHITE, sh=.9, sd=1); disc(c, 104, -78, 34, WHITE, 12, sh=.4); disc(c, 104, -78, 18, STONE, 10, sh=0, edge=0); disc(c, 0, -120, 86, BROWN, 18, ry=15, sh=0); [line(c, [(a + 9 * sin(q * .9 + t * 3), -150 - 13 * q) for q in range(9)], 8, WHITE, .75) for a in (-34, 6, 46)] if steam else None
def sponge(c, x, y, s, rot=0):
    with At(c, x, y, s, rot): cut(c, [(-90, -46), (-40, -62), (50, -58), (94, -30), (88, 40), (20, 58), (-70, 50), (-98, 10)], HAY, sh=1, sd=1, smooth=True); [dot(c, a, b, r, HAY2) for a, b, r in ((-50, -20, 11), (-10, 16, 14), (36, -18, 10), (58, 20, 12), (-60, 24, 8), (8, -34, 8))]
def book(c, x, y, s, t1='THE OLYMPIC', t2='GAMES 1904', by='CHARLES J. P. LUCAS', rot=0, k=1.0, col=rgb('7A2E2A')):
    if k > .02:
        with At(c, x, y, s * min(1.08, k), rot): slab(c, -226, -316, 246, 330, shade(WHITE, .08), sh=1.6, sd=1); [line(c, [(238, -300 + 24 * i), (238, -290 + 24 * i)], 6, STONE3, .5) for i in range(26)]; slab(c, -240, -330, 228, 318, col, sh=.6, sd=2); slab(c, -240, -330, -196, 318, shade(col, .25), sh=0, edge=0, sd=3); [line(c, q, 6, MUST) for q in ([(-170, -300), (200, -300), (200, 288), (-170, 288), (-170, -300)],)]; ink(c, t1, 15, -170, 62, MUST); ink(c, t2, 15, -90, min(72, 72 * 330 / width(t2, 72)), MUST); bib(c, 20, 15, 50, 150, 0, pins=False, col=MUST) if False else disc(c, 15, 50, 70, MUST, 20, sh=0, edge=0); ink(c, by, 15, 236, 38, CREAM)
def news(c, x, y, s, head, sub='', name='THE WASHINGTON TIMES', date='SEPT. 4, 1904', rot=0, k=1.0):
    if k > .02:
        with At(c, x, y, s * min(1.06, k), rot):
            slab(c, -430, -300, 430, 330, shade(CREAM, .03), sh=1.6, sd=1); ink(c, name, 0, -226, 58, BROWN); line(c, [(-400, -204), (400, -204)], 5, BROWN); ink(c, date, 0, -168, 30, BROWN); line(c, [(-400, -154), (400, -154)], 3, BROWN); z = min(110, 110 * 780 / width(head, 110)); ink(c, head, 0, -40, z, INKY); (ink(c, sub, 0, 40, min(56, 56 * 780 / width(sub, 56)), BROWN) if sub else None); [line(c, [(-400 + 275 * j, 84 + 26 * i), (-400 + 275 * j + (240 if i % 4 != 3 else 150), 84 + 26 * i)], 5, BROWN, .35) for j in range(3) for i in range(9)]
def tag(c, s, x, y, size, col=MUST, ink_=NAVY, rot=0, k=1.0):
    if k > .02:
        with At(c, x, y, min(1.1, k), rot): label(c, s, 0, 0, size, col, ink_)
def posts_(c, y, h=300): pass
def village(c, t):
    """A wine village in Burgundy: rows of vines, a church, roofs."""
    sky(c, 'blue', t, clouds=True); ridge(c, 560, LEAF, 40, 900, 1, sd=3); [(slab(c, a - 70, 470 - h, a + 70, 590, STONE, sh=.8, sd=i), cut(c, [(a - 86, 474 - h), (a, 400 - h), (a + 86, 474 - h)], CLAY2, sh=.7, sd=i + 5), slab(c, a - 18, 500 - h, a + 18, 545 - h, IRON, sh=-.2, edge=0, sd=9)) for i, (a, h) in enumerate(((560, 0), (720, 30), (1180, 10), (1330, 40), (1480, 0)))]; slab(c, 900, 260, 1010, 590, STONE2, sh=1, sd=20); cut(c, [(886, 264), (955, 90), (1024, 264)], IRON, sh=.8, sd=21); ridge(c, 620, OLIVE, 26, 1200, 2, sd=5)
    for j in range(4): y = 690 + 86 * j; [(strip(c, X, y + 40, X, y - 46, 12, WOOD2, sh=.4), disc(c, X, y - 26, 40 + 6 * j, OLIVE2, 10, sh=.5), [dot(c, X + a, y - 14 + b, 7, PLUM) for a, b in ((-12, 0), (4, 6), (-3, 16), (14, 2))]) for X in range(-20 + 40 * (j % 2), 1960, 150)]
def yards(c, t):
    """The slaughterhouses of Chicago, from the outside only."""
    sheet(c, rgb('BDB3A0')); ridge(c, 260, rgb('A89C88'), 30, 700, t * .3, sd=2); [(slab(c, a, b, a + w, 760, shade(BRICK, .1 * (i % 3)), sh=1, sd=i), [slab(c, a + 30 + 74 * k, b + 50 + 100 * j, a + 70 + 74 * k, b + 104 + 100 * j, rgb('F0D28A') if (i + j + k) % 4 == 0 else IRON, sh=-.2, edge=0, sd=9) for k in range(int((w - 40) / 74)) for j in range(int((700 - b) / 100))]) for i, (a, b, w) in enumerate(((-40, 330, 420), (360, 240, 380), (1180, 290, 400), (1560, 370, 420)))]
    for i, (a, b) in enumerate(((240, 330), (560, 240), (1390, 290))): slab(c, a - 34, b - 210, a + 34, b + 10, BRICK, sh=.9, sd=i + 30); [disc(c, a + 60 * q + 20 * sin(t + q), b - 230 - 46 * q, 40 + 20 * q, shade(IRON, -.25 - .1 * q), 12, sh=.4) for q in [((t * .5 + k / 4) % 1) * 4 for k in range(4)]]
    slab(c, 720, 430, 1200, 760, WOOD2, sh=1.2, sd=40); label(c, 'UNION STOCK YARDS', 960, 345, 60, CREAM, NAVY); slab(c, -60, 750, W + 60, H + 60, STONE3, sh=1, sd=41)
def course(c, x, y, s, u=0.0, t=0, marks=()):
    """The route on paper: five laps, then a loop with seven hills. u: how much of it is drawn."""
    P = [(-560, 150), (-600, 40), (-560, -80), (-420, -160), (-260, -190), (-80, -250), (110, -220), (270, -260), (430, -190), (560, -90), (590, 40), (520, 160), (380, 210), (230, 250), (60, 220), (-110, 262), (-290, 220), (-430, 230), (-560, 150)]; M = []
    for i in range(len(P) - 1): M += [(lerp(P[i][0], P[i + 1][0], k / 6), lerp(P[i][1], P[i + 1][1], k / 6)) for k in range(6)]
    with At(c, x, y, s):
        slab(c, -760, -390, 760, 390, HAZE, sh=1.6, sd=1, tex='grid'); [cut(c, [(a - 60, b), (a - 14, b - 72), (a + 10, b - 76), (a + 62, b)], (OLIVE, HAY2)[i % 2], sh=.6, sd=i) for i, (a, b) in enumerate(((-420, -190), (-200, -226), (60, -262), (330, -276), (560, -140), (470, 190), (120, 236)))]; n = max(2, int(len(M) * clamp(u))); line(c, M[:n], 26, DUST3); line(c, M[:n], 16, DUST); [disc(c, -560, 150, r, col, 20, ry=r * .6, sh=.4) for r, col in ((74, CLAY), (46, LEAF))]
        at = M[min(n, len(M)) - 1]; return [((x + s * at[0]), (y + s * at[1]))] + [(x + s * M[int(q * (len(M) - 1))][0], y + s * M[int(q * (len(M) - 1))][1]) for q in marks]
def chapter(c, t, n, s):
    """The race number of the chapter is pinned on, and next to it a strip that says how he got to the finish."""
    k = out_back(ramp(t, .10, .45), 1.4) - ease(ramp(t, 3.4, 3.7)) * 1.5
    if .05 < t < 3.8 and k > -.3:
        q = -760 * (1 - k); w = width(s, 74) + 90; slab(c, 250 + q, 160, 330 + q + w, 290, MUST, sh=1.2, sd=8); ink(c, s, 372 + q, 254, 74, NAVY, 'l'); bib(c, n, 230 + q, 226, 262, -.05 + .03 * sin(t * 5), t=t)

# ---------- the front of the box: a running track, with somebody on it ----------
def lap(u, m=24):
    """A point on the track around the picture, u from 0 to 1, clockwise from the middle of the top."""
    a, b = W - 2 * m, H - 2 * m; d = (u % 1) * 2 * (a + b)
    for l, f in ((a / 2, lambda q: (W / 2 + q, m, 0)), (b, lambda q: (W - m, m + q, pi / 2)), (a, lambda q: (W - m - q, H - m, pi)), (b, lambda q: (m, H - m - q, -pi / 2)), (a / 2, lambda q: (m + q, m, 0))):
        if d <= l: return f(d)
        d -= l
    return W / 2, m, 0
def track_frame():
    s, x = surface(W, H, True)
    def ring(m, r, col, sh):
        def path():
            x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.new_sub_path(); [x.arc(a, b, r, q, q + pi / 2) for a, b, q in ((m + r, m + r, pi), (W - m - r, m + r, -pi / 2), (W - m - r, H - m - r, 0), (m + r, H - m - r, pi / 2))]; x.close_path()
        x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for a, q in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * sh * q, 12 * sh * q); path(); x.set_source_rgba(.08, .04, .02, a); x.fill(); x.restore()
        path(); x.set_source_rgb(*col); x.fill()
    ring(48, 70, CREAM, 1.5); ring(42, 66, CLAY, .5); x.set_line_width(3)
    for m in (16, 31): x.new_path(); [x.arc(a, b, 60, q, q + pi / 2) for a, b, q in ((m + 60, m + 60, pi), (W - m - 60, m + 60, -pi / 2), (W - m - 60, H - m - 60, 0), (m + 60, H - m - 60, pi / 2))]; x.close_path(); x.set_source_rgba(*CREAM, .8); x.stroke()
    [(x.rectangle(W / 2 - 14 + 7 * (i % 4), 3 + 10 * (i // 4), 7, 10), x.set_source_rgb(*(WHITE if (i + i // 4) % 2 else INKY)), x.fill()) for i in range(16)]; return s
_TR = track_frame()
def stage_track(c, **k):
    c.set_source_surface(_TR); c.paint(); t = NOW[0]; ride = A('lor2', 'got') < t < A('lor3', 'broke'); x, y, r = lap(min(.9995, t / (TOTAL - 2.2)), 24)
    with At(c, x, y, 1.0, r):
        if ride: box(c, 0, 0, 40, 15, RED, sh=.4); [disc(c, a, 9, 8, IRON, 9, sh=.2) for a in (-12, 13)]
        else: p = t * 9; [strip(c, 0, 0, 11 * sin(p + e) , 13, 7, NAVY, sh=.2) for e in (0, pi)]; box(c, 0, -6, 13, 17, WHITE, .1, sh=.4); disc(c, 2, -19, 8, SKINS[0], 9, sh=.3)
K.stage = stage_track
FRAME = {}
C = lambda k, w, n=1: A(k, w, n) - .10
def rug(c, col, y=900, col2=WOOD2): sheet(c, col, 'dots'); slab(c, -60, y, W + 60, H + 60, col2, sh=1, sd=4)
def bignum(c, s, x, y, z, col=MUST, k=1.0, rot=0):
    if k > .02:
        with At(c, x, y, min(1.12, k), rot): letters(c, s, 0, z * .38, z, col, 1.3)
def sign(c, x, y, s, a, b=None, col=CREAM, rot=0, arrow_=False):
    with At(c, x, y, s, rot): strip(c, 0, 0, 0, -330, 30, WOOD2, sh=.8); w = max(260, width(a, 90) + 70); cut(c, [(-w / 2, -470), (w / 2, -470), (w / 2 + (70 if arrow_ else 0), -385 if b is None else -360), (w / 2, -300 if b is None else -250), (-w / 2, -300 if b is None else -250)], col, sh=1, sd=1); ink(c, a, 0, -350, 90, NAVY); (ink(c, b, 0, -280, 52, CLAY2) if b else None)
def cross(c, x, y, r, k=1.0, col=RED):
    if k > 0: k = clamp(k); line(c, [(x - r, y - r), (x - r + 2 * r * min(1, k * 2), y - r + 2 * r * min(1, k * 2))], r * .26, col); (line(c, [(x + r, y - r), (x + r - 2 * r * (k * 2 - 1), y - r + 2 * r * (k * 2 - 1))], r * .26, col) if k > .5 else None)
def tickm(c, x, y, r, k=1.0, col=LEAF):
    if k > 0: line(c, [(x - r, y), (x - r * .3, y + r * .7 * min(1, k * 2))] if k < .5 else [(x - r, y), (x - r * .3, y + r * .7), (lerp(x - r * .3, x + r, k * 2 - 1), lerp(y + r * .7, y - r * .8, k * 2 - 1))], r * .28, col)
def stampw(c, s, x, y, size, k, col=RED, rot=-.10):
    if k > .02:
        with At(c, x, y, lerp(1.8, 1, clamp(k)), rot): w = width(s, size); c.push_group(); line(c, [(-w / 2 - 34, -size * .72), (w / 2 + 34, -size * .72), (w / 2 + 34, size * .62), (-w / 2 - 34, size * .62), (-w / 2 - 34, -size * .72)], 11, col); ink(c, s, 0, size * .36, size, col); c.pop_group_to_source(); c.paint_with_alpha(.93 * clamp(k * 1.5))
def confetti(c, t, n=46, seed=2, y1=930):
    g = random.Random(seed)
    for i in range(n): x, v = g.uniform(40, 1880), g.uniform(160, 330); y = (g.uniform(-900, 0) + t * v) ; (box(c, x + 24 * sin(t * 3 + i), y, 20, 13, (RED, TEAL, MUST, CREAM, PLUM)[i % 5], t * 4 + i, sh=.4) if -40 < y < y1 else None)
def carried(c, x, y, s, t, blink=False, mouth='o', speed=9, helpers=True):
    """The winner between his two helpers: his feet do not touch the ground."""
    if helpers: man(c, 'lucas', x - 265 * s / 700, y, s * 1.06, armR=(62, 40), armL=(10, 12), look=(.6, 0), mouth='flat', walk=.5 * sin(t * 5), lean=.03)
    r = runner(c, 'hicks', x + 10, y - 62 * s / 700, s, t * speed, lean=.02, stride=.72, mouth=mouth, look=(0, -.4), blink=blink, brow=-1, armsL=(1.15, -.5), armsR=(-1.15, .5), tilt=.10 * sin(t * 2.5))
    if helpers: man(c, 'helper', x + 285 * s / 700, y, s * 1.02, armL=(62, 40), armR=(10, 12), look=(-.6, 0), mouth='flat', walk=-.5 * sin(t * 5), lean=-.03)
