"""Dusty Disasters DL04: the Great Stink of London, 1858, told as a parcel that everybody sends on. Timeline, helpers and set pieces: the parcel, the river, Parliament, sewers, a map with a ribbon for the Thames."""
import sys, re
import widescreen
from dd_kit import *
import dd_kit as K
import script_ddl04 as SCR
G = .10
HOLD = dict(open1=.50, open2=.60, open3=.55, open4=.60, open5=2.1, one1=.45, one2=.50, one3=.60, one4=.50, one5=1.1, two1=.25, cub1=.55, two2=.60, two3=.35, far1=.50, two5=.90, two6=.95, thr1=.50, thr2=.75, thr3=.55, thr4=.25, why1=.60, thr5=.65, thr6=.65, thr7=.25, bar1=.60,
 thr8=.55, thr9=.60, thr10=.25, war1=.80, thr11=1.0, fou1=.55, fou2=.55, fou3=.25, sno1=.55, fou4=.20, lan1=.70, fou5=1.3, fou6=1.1, fiv1=.25, dis1=.45, fiv2=.60, fiv3=.70, fiv4=.60, fiv5=.65, fiv6=.75, fiv7=.75, fiv8=1.2, six1=.60, six2=.25, frr1=.60, six3=.25, com1=.55, six4=1.15, six5=1.2,
 sev1=.65, sev2=.65, sev3=.75, sev4=1.4, sev5=.60, sev6=1.1, end1=.45, end2=.65, end3=.75, end4=.65, end5=.95, end6=3.0)
GAP = dict(open1=.25, one1=.50, two1=.50, thr1=.55, fou1=.60, fiv1=.55, six1=.65, sev1=.55, end1=.60, cub1=.15, far1=.15, why1=.15, bar1=.15, war1=.15, sno1=.15, lan1=.12, dis1=.15, frr1=.15, com1=.15, sev4=.55)
PLAN = [(k, GAP.get(k, G) * .9, HOLD[k] * (.92 if k != "end6" else .85)) for k, _, _ in SCR.LINES]
L, TOTAL = timeline('ddl04', PLAN, .06); TOTAL = round(TOTAL * 12) / 12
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
def dim(c, a, col=(.08, .10, .15)): c.set_source_rgba(*col, a); c.rectangle(0, 0, W, H); c.fill()
def flat(c, pts, col, a=1): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col, a); c.fill()
sin, cos, pi = math.sin, math.cos, math.pi

# ---------- colours ----------
HOT, HOT2, PALE, DUSK, NIGHT, NIGHT2 = rgb('F6D27A'), rgb('EDB95C'), rgb('F3E6C6'), rgb('D98E73'), rgb('2A3350'), rgb('1D2439'); MUD, MUD2, MUD3 = rgb('9A9650'), rgb('7B7A3C'), rgb('5C5D2E'); CLEAN, CLEAN2, CLEAN3 = rgb('4FA3A8'), rgb('3A8590'), rgb('286873')
STINK, STINK2 = rgb('A9BE3C'), rgb('7F9430'); POST, ROSE, BRICK, BRICK2, STONE, STONE2, STONE3 = rgb('C8352E'), rgb('E9A6A0'), rgb('B4583C'), rgb('8E3F2B'), rgb('DCC99A'), rgb('C2AC78'), rgb('9A8558')
PLUM, TEAL, SLATE, IRON, WOOD, WOOD2, LAMP, SKYB, LEAF = rgb('6A3B5C'), rgb('2F7F7B'), rgb('6C7A8C'), rgb('363D4A'), rgb('A87546'), rgb('744A2C'), rgb('FFE7A0'), rgb('BFD9DC'), rgb('7E9A58'); TWINE = rgb('8A5A2E'); BOXP, BOXP2 = rgb('D1A066'), rgb('B78449')

# ---------- the parcel ----------
def wisp(c, x, y, s, t, h=300, sd=0, col=STINK, a=.92, w=30):
    """A ribbon of smell that climbs and waves. Paper, like everything else."""
    n = 18; f = lambda i: (x + s * (10 + 46 * i / n) * sin(i * .62 - t * 2.6 + sd * 2.1), y - s * h * i / n); P = [f(i) for i in range(n + 1)]; Z = lambda i: s * w * (sin(pi * min(1, (i + 1.2) / (n + 1.6))) ** .7); q = [(p[0] - Z(i) / 2, p[1]) for i, p in enumerate(P)] + [(p[0] + Z(i) / 2, p[1]) for i, p in reversed(list(enumerate(P)))]
    with_a = col; flat(c, [(u + 6 * s, v + 9 * s) for u, v in q], INKY, .13 * a); flat(c, [(u - 2, v - 3) for u, v in q], shade(col, -.35), a); flat(c, q, with_a, a)
def flies(c, x, y, r, t, n=4, seed=1):
    g = random.Random(seed)
    for i in range(n): a, b, q = g.uniform(0, 6), g.uniform(1.6, 3.2), g.uniform(.6, 1.1); X, Y = x + r * q * cos(a + t * b), y + r * .55 * q * sin(a * 2 + t * b * 1.7); dot(c, X, Y, 6, INKY); [dot(c, X + e * 7, Y - 6, 5, WHITE, .75) for e in (-1, 1)]
def parcel(c, x, y, s, t=0, rot=0, stink=1, legs=0.0, tag_=None, col=BOXP, fl=0, eyes=False, sh=1.2, hat=False):
    """What everybody sends on. x, y: the ground under its middle; 300 wide at s=1. legs: how fast it walks (0 = no legs)."""
    if legs: rot += .05 * sin(t * legs * 2); y -= 74 * s + 8 * s * abs(sin(t * legs))
    for i in range(int(stink)): wisp(c, x + (-70 + 140 * (i + .5) / max(1, int(stink))) * s, y - 190 * s, s * .8, t + i, 250 + 50 * (i % 2), i)
    with At(c, x, y, s, rot):
        if legs: [(strip(c, e * 56, -8, e * 56 + 26 * sin(t * legs + (0 if e < 0 else pi)), 52, 22, NAVY, sh=.4), box(c, e * 56 + 26 * sin(t * legs + (0 if e < 0 else pi)) + 10, 62, 54, 24, BROWN, sh=.5)) for e in (-1, 1)]
        slab(c, -150, -206, 150, 0, col, sh=sh, sd=4); flat(c, [(-150, -206), (150, -206), (124, -168), (-124, -168)], shade(col, -.18), .8); [line(c, [(a, -168), (b, -4)], 3, shade(col, .25), .5) for a, b in ((-124, -118), (124, 116))]
        strip(c, -152, -96, 152, -100, 11, TWINE, sh=.35); strip(c, 2, -206, -2, 0, 11, TWINE, sh=.35); [cut(c, [(0, -206), (e * 34, -250), (e * 76, -246), (e * 66, -214), (e * 24, -202)], TWINE, sh=.5, sd=5) for e in (-1, 1)]; [flat(c, [(e * 14, -214), (e * 38, -238), (e * 62, -236), (e * 54, -220)], shade(TWINE, .4)) for e in (-1, 1)]; disc(c, 0, -206, 13, shade(TWINE, .15), 9, sh=.3)
        if eyes: [(dot(c, e * 70, -140, 17, WHITE), dot(c, e * 70 + 5, -138, 8, INKY)) for e in (-1, 1)]
        if hat: box(c, 0, -262, 130, 16, INKY, sh=.4); box(c, 0, -304, 84, 80, INKY, sh=.5); box(c, 0, -280, 86, 14, POST, sh=0)
        if tag_: w = max(150, width(tag_, 44) + 44); box(c, 62, -48, w, 66, CREAM, -.04, sh=.6); c.save(); c.translate(62, -48); c.rotate(-.04); ink(c, tag_, 0, 16, 44, NAVY); c.restore()
    if fl: flies(c, x, y - 230 * s, 170 * s, t, fl)
def postmark(c, x, y, r, s1, s2, rot=0, col=POST, a=.88, k=1.0):
    """A rubber stamp: ring, words, four waves."""
    if k <= .02: return
    with At(c, x, y, r / 100 * lerp(1.7, 1, clamp(k)), rot):
        c.push_group()
        for R, w in ((96, 7), (72, 3)): c.new_path(); c.arc(0, 0, R, 0, 7); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        z = min(46, 46 * 124 / max(1, width(s1, 46))); ink(c, s1, 0, 4, z, col); ink(c, s2, 0, 42, 32, col); [line(c, [(112 + 10 * i, -44 + 28 * j + 9 * sin(i * .8)) for i in range(17)], 6, col) for j in range(4)]
        c.pop_group_to_source(); c.paint_with_alpha(a * clamp(k))
ADDR = ['UNDER THE FLOOR', 'THE RIVER', 'RETURN TO SENDER', 'THE WRONG NAME', 'FURTHER AWAY', 'NOT CONNECTED', 'BARKING', 'OPEN IT']
def chapter(c, t, i, s, date='1858'):
    """A label is pushed in: the old address is crossed out, the new one is written under it, and the stamp comes down."""
    k = out_cubic(ramp(t, .08, .42)) - ease(ramp(t, 3.7, 4.05)) * 1.15
    if .05 < t < 4.1 and k > -.1:
        with At(c, 90 - 1000 * (1 - k), 92, 1, -.012):
            w = max(760, width(s, 92) + 330); slab(c, 0, 0, w, 250, BOXP, sh=1.4, sd=7); strip(c, 34, -4, 30, 254, 9, TWINE, sh=.3); slab(c, 58, 26, w - 26, 224, CREAM, sh=.5, sd=8); ink(c, 'TO:', 84, 82, 44, POST, 'l')
            if i: q = ADDR[i - 1]; ink(c, q, 156, 82, 44, mix(NAVY, CREAM, .35), 'l'); m = ease(ramp(t, .5, .7)); (line(c, [(150, 66), (lerp(150, 166 + width(q, 44), m), 64)], 8, POST) if m > 0 else None)
            m = ramp(t, .72, 1.05); 
            if m > 0:
                with Clip(c, 60, 90, 84 + (width(s, 92) + 20) * m, 224): ink(c, s, 82, 190, 92, NAVY, 'l')
            postmark(c, w - 170, 122, 78, 'LONDON', date, -.18, k=ramp(t, 1.12, 1.24))

# ---------- people ----------
WHO = dict(mp1=dict(coat=rgb('2E3850'), legs=IRON, shirt=WHITE, tie=POST, hair='side', haircol=rgb('7A4B2B'), tash=True, skin=SKINS[0]), mp2=dict(coat=rgb('4A3A34'), legs=IRON, shirt=WHITE, tie=TEAL, hair='rim', haircol=rgb('D9D4C8'), beard=True, skin=SKINS[4]), mp3=dict(coat=PLUM, legs=IRON, shirt=WHITE, tie=MUST, hair='short', haircol=INKY, glasses=True, skin=SKINS[0]), mp4=dict(coat=rgb('3E5A52'), legs=IRON, shirt=WHITE, tie=ROSE, hair='curls', haircol=rgb('A4532A'), skin=SKINS[4]),
 baz=dict(coat=rgb('35506E'), legs=IRON, shirt=WHITE, tie=MUST, hair='side', haircol=rgb('55392A'), tash=True, brow=.4, skin=SKINS[0]), snow=dict(coat=rgb('6E7F6A'), legs=BROWN, shirt=WHITE, tie=INKY, hair='side', haircol=rgb('3D2B22'), skin=SKINS[0]), farr=dict(coat=rgb('8B5A4A'), legs=BROWN, shirt=WHITE, tie=NAVY, hair='rim', haircol=rgb('CFC8BA'), glasses=True, skin=SKINS[4]), fara=dict(coat=rgb('5A4B63'), legs=IRON, shirt=WHITE, tie=INKY, hair='curls', haircol=rgb('D6D0C3'), skin=SKINS[0]),
 whym=dict(coat=rgb('B5703E'), legs=BROWN, shirt=WHITE, tie=TEAL, hair='short', haircol=rgb('6B4328'), skin=SKINS[0]), dizzy=dict(coat=INKY, legs=INKY, shirt=WHITE, tie=POST, hair='curls', haircol=INKY, skin=SKINS[4]), cub=dict(coat=rgb('7C6A3F'), legs=BROWN, shirt=WHITE, tie=POST, hair='rim', haircol=rgb('8A7C6A'), skin=SKINS[1]), gurn=dict(coat=TEAL, legs=IRON, shirt=WHITE, tie=MUST, hair='rim', haircol=WHITE, beard=True, glasses=True, skin=SKINS[0]), warr=dict(coat=rgb('7A2F35'), legs=IRON, shirt=WHITE, tie=CREAM, hair='side', haircol=rgb('9A9286'), skin=SKINS[0]),
 night=dict(coat=rgb('5B5243'), legs=rgb('3E382F'), hair='short', haircol=INKY, hat='flat', hatcol=rgb('3E382F'), tash=True, skin=SKINS[1]), night2=dict(coat=rgb('48584F'), legs=rgb('3E382F'), hair='short', haircol=rgb('8A4B24'), hat='flat', hatcol=rgb('6B5A44'), skin=SKINS[0]), nav=dict(coat=WHITE, legs=rgb('7C5B3A'), hair='short', haircol=BROWN, hat='flat', hatcol=rgb('8B5A4A'), apron=rgb('A87546'), skin=SKINS[1]), nav2=dict(coat=rgb('9DB0B8'), legs=rgb('5B4A3A'), hair='short', haircol=INKY, beard=True, hat='flat', hatcol=NAVY, skin=SKINS[2]),
 lady=dict(coat=TEAL, legs=TEAL, hair='bun', haircol=rgb('6B4328'), skin=SKINS[0]), lady2=dict(coat=ROSE, legs=ROSE, hair='bun', haircol=rgb('B0763A'), skin=SKINS[4]), lady3=dict(coat=rgb('8E7BA8'), legs=rgb('8E7BA8'), hair='bun', haircol=rgb('B9B2A6'), skin=SKINS[1]), gent=dict(coat=rgb('8C6E4A'), legs=BROWN, shirt=WHITE, tie=NAVY, hair='short', haircol=BROWN, skin=SKINS[1]), prin=dict(coat=POST, legs=NAVY, shirt=WHITE, tie=MUST, hair='side', haircol=rgb('9A6A3A'), badge=MUST, skin=SKINS[4]), sail=dict(coat=NAVY, legs=NAVY, hair='short', haircol=rgb('B0763A'), hat='cap', hatcol=INKY, beard=True, skin=SKINS[1]),
 sci=dict(coat=rgb('4F6B7A'), legs=IRON, shirt=WHITE, tie=POST, hair='short', haircol=rgb('55392A'), glasses=True, skin=SKINS[0]), mod=dict(coat=rgb('F07E2B'), legs=NAVY, hair='short', haircol=INKY, hat='hard', hatcol=WHITE, stripe='lines', skin=SKINS[2]), doc1=dict(coat=rgb('49516B'), legs=IRON, shirt=WHITE, tie=POST, hair='rim', haircol=rgb('8A7C6A'), glasses=True, skin=SKINS[0]), doc2=dict(coat=rgb('6B4A3F'), legs=IRON, shirt=WHITE, tie=TEAL, hair='side', haircol=INKY, tash=True, skin=SKINS[4]), doc3=dict(coat=rgb('55664C'), legs=IRON, shirt=WHITE, tie=MUST, hair='curls', haircol=WHITE, beard=True, skin=SKINS[0]))
LADIES = ('lady', 'lady2', 'lady3')
def tophat(c, x, y, r, rot=0, col=INKY, band=POST):
    with At(c, x, y, r / 100, rot): cut(c, [(-74, -78), (-80, -232), (80, -232), (74, -78)], col, sh=.6, sd=2); box(c, 0, -76, 226, 20, col, sh=.6); box(c, 0, -104, 150, 26, band, sh=0, edge=0)
def who(c, name, x, y, s, top=None, hanky=False, **k):
    """A person of 1858 (or later). top: a top hat, by the colour of its band. hanky: a handkerchief in front of the nose, held by the hand on the right."""
    o = dict(WHO[name]); o.update(k); q = s / 1000; lean = o.get('lean', 0); hx, hy = x + 790 * q * sin(lean), y - 790 * q * cos(lean)
    if hanky: o['armR'] = (140, 118); o['mouth'] = 'flat'
    if name in LADIES and not o.get('legless'):
        with At(c, x, y, 1, lean): cut(c, [(-108 * q, -350 * q), (108 * q, -350 * q), (190 * q, -150 * q), (236 * q, 0), (-236 * q, 0), (-190 * q, -150 * q)], shade(o['coat'], .10), sh=.8, sd=3); [line(c, [(a * 90 * q, -330 * q), (a * 190 * q, -10 * q)], 5 * q + 1, shade(o['coat'], .28), .6) for a in (-.6, 0, .6)]
        o['legless'] = True
    r = doll(c, x, y, s, **o)
    if hanky:
        with At(c, hx, hy, q, lean + (o.get('tilt') or 0)): cut(c, [(-66, 18), (0, 2), (78, 14), (92, 70), (54, 128), (-10, 112), (-58, 122), (-80, 66)], WHITE, sh=.7, sd=6); line(c, [(-50, 60), (60, 52)], 6, SKYB); disc(c, 92, 50, 44, o['skin'], 9, sh=.4)
    if top: tophat(c, hx, hy, 118 * q, lean + (o.get('tilt') or 0), band=top)
    return r
def wig(c, x, y, r):
    """A judge's wig, on a head of radius r at x, y."""
    with At(c, x, y, r / 100): [disc(c, e * 98, -60 + 46 * i, 34, shade(WHITE, .06 + .04 * (i % 2)), 10, sh=.4) for e in (-1, 1) for i in range(5)]; cut(c, [(-108, -30), (-100, -100), (-50, -136), (50, -136), (100, -100), (108, -30), (74, -62), (0, -76), (-74, -62)], WHITE, sh=.5, sd=2); [line(c, [(-80 + 40 * i, -70 - 20 * (i in (1, 2, 3))), (-60 + 40 * i, -100)], 5, STONE2) for i in range(5)]
def talkm(t, a='flat', on_=True): return a if not on_ or int(t * 8) % 3 == 0 else 'talk'
def saying(key, a='flat'): return talkm(NOW[0], a, S0(key) - .02 < NOW[0] < S1(key))
def heads(c, y, r, n, t, seed=1, names=('mp1', 'mp2', 'mp3', 'mp4', 'gent', 'baz'), hats=.6, x0=-30, x1=1950):
    q = random.Random(seed)
    for i in range(n):
        k = names[q.randrange(len(names))]; o = {a: b for a, b in WHO[k].items() if a in ('hair', 'haircol', 'hat', 'hatcol')}; x = lerp(x0, x1, (i + .5) / n); yy = y + q.uniform(-14, 14) + 5 * sin(t * 3 + i); cut(c, [(x - r * 1.6, yy + r * 5), (x - r * 1.35, yy + r * 1.4), (x + r * 1.35, yy + r * 1.4), (x + r * 1.6, yy + r * 5)], WHO[k]['coat'], sh=.6, sd=i); face(c, x, yy, r, WHO[k]['skin'], back=True, **o); (tophat(c, x, yy, r, band=(POST, TEAL, MUST)[i % 3]) if q.random() < hats else None)

# ---------- places ----------
def sky(c, mood='hot', t=0, sun=True, clouds=True):
    a, b = dict(hot=(HOT, HOT2), pale=(PALE, rgb('E4D2A6')), blue=(SKYB, rgb('A5C9CF')), dusk=(rgb('E2A488'), DUSK), night=(NIGHT, NIGHT2), grey=(rgb('C9C6B4'), rgb('B1AE9C')))[mood]; sheet(c, a, 'dots' if mood in ('hot', 'dusk') else None)
    if mood == 'hot' and sun: [strip(c, 1560, 200, 1560 + 900 * cos(q), 200 + 900 * sin(q), 26, mix(a, b, .55), 130, sh=0, edge=0) for q in [2 * pi * i / 14 + t * .05 for i in range(14)]]; disc(c, 1560, 200, 104, rgb('F08A2E'), 22, sh=1)
    if mood == 'night': r = random.Random(4); [dot(c, r.uniform(0, W), r.uniform(0, 520), r.uniform(2, 4.5), LAMP, .8) for _ in range(46)]
    if mood in ('blue', 'pale', 'grey') and clouds: [cloud(c, x + 14 * sin(t * .5 + x), y, s, WHITE if mood != 'grey' else rgb('DEDACB')) for x, y, s in ((330, 210, .9), (1180, 150, .7), (1660, 260, 1.05))]
def water(c, y, t, amp=12, v=.6, cols=(MUD, MUD2, MUD3), lam=190, way=1):
    for i, q in enumerate(cols): ridge(c, y + 66 * i + 4 * sin(t * 1.6 + i), q, amp * (1 + .35 * i), lam + 46 * i, 0, sd=i + 2, x0=-130 + way * ((t * 40 * v * (1 + .3 * i)) % 60), x1=W + 130)
def roofs(c, y, col=STONE3, seed=1, x0=-40, x1=1980, h=(70, 190), win=True, chim=True, sh=.8):
    """A row of London houses, far away."""
    r = random.Random(seed); x = x0
    while x < x1:
        w, q = r.uniform(80, 150), r.uniform(*h); cc = shade(col, r.uniform(-.12, .12)); cut(c, [(x, y), (x, y - q), (x + w / 2, y - q - w * .34), (x + w, y - q), (x + w, y)], cc, sh=sh, sd=int(x) % 97); (box(c, x + w * .78, y - q - w * .24, 18, 50, shade(cc, .2), sh=.4) if chim else None)
        if win: [box(c, x + w * (.28 + .44 * a), y - q + 32 + 46 * b, 18, 26, shade(cc, .45), sh=0, edge=0) for a in (0, 1) for b in range(int((q - 20) / 46))]
        x += w + r.uniform(-4, 8)
def dome(c, x, y, s, col=STONE3):
    """The great dome over the roofs."""
    with At(c, x, y, s): slab(c, -120, -90, 120, 40, shade(col, .1), sh=.6, sd=1); [strip(c, -90 + 36 * i, -92, -90 + 36 * i, -170, 13, col, sh=.3) for i in range(6)]; slab(c, -108, -186, 108, -166, col, sh=.4, sd=2); cut(c, [(-96, -184), (-86, -250), (-50, -300), (0, -318), (50, -300), (86, -250), (96, -184)], col, sh=.6, sd=3); box(c, 0, -336, 34, 40, shade(col, .1), sh=.4); line(c, [(0, -356), (0, -396)], 6, shade(col, .3))
def parliament(c, x, y, s, t=0, lit=False, shut=True, col=STONE, tower=True):
    """The new palace, seen from the river. The clock tower stood in 1858 but had no working clock yet: its face is still blank."""
    g = lambda q: shade(col, q)
    with At(c, x, y, s):
        slab(c, -760, -330, 620, 0, g(.04), sh=1.2, sd=1); 
        for i in range(17):
            X = -735 + 82 * i; strip(c, X, 0, X, -372, 17, g(-.18), sh=.4); cut(c, [(X - 13, -368), (X, -412), (X + 13, -368)], g(-.1), sh=.3, sd=2)
            if i < 16: [(slab(c, X + 20, a, X + 62, a + 74, LAMP if lit and (i * 7 + j) % 3 else rgb('5D6B74'), sh=-.25, edge=0, sd=3), line(c, [(X + 41, a), (X + 41, a + 74)], 4, g(-.1)), (cut(c, [(X + 20, a + 14), (X + 41, a - 12), (X + 62, a + 14)], g(.16), sh=0, sd=4, edge=0))) for j, a in enumerate((-304, -204, -104))]
        [slab(c, -768, a, 628, a + 11, g(.14), sh=.3, sd=5) for a in (-334, -222, -122)]
        slab(c, -900, -560, -752, 0, g(.02), sh=1.1, sd=6); [cut(c, [(a - 18, -556), (a, -640), (a + 18, -556)], g(-.1), sh=.5, sd=7) for a in (-884, -826, -768)]; [slab(c, -864 + 44 * i, a, -836 + 44 * i, a + 80, rgb('5D6B74'), sh=-.2, edge=0, sd=8) for i in range(2) for a in (-500, -380, -260, -140)]
        if tower: slab(c, 640, -640, 760, 0, g(-.03), sh=1.1, sd=9); [strip(c, a, -10, a, -640, 9, g(.14), sh=.2) for a in (668, 700, 732)]; slab(c, 624, -770, 776, -636, g(.03), sh=.8, sd=10); disc(c, 700, -704, 54, WHITE, 20, sh=.3); disc(c, 700, -704, 6, IRON, 8, sh=0); cut(c, [(630, -768), (664, -850), (700, -960), (736, -850), (770, -768)], rgb('5F6E66'), sh=.8, sd=11)
def wall_(c, y, col=STONE2, h=80): slab(c, -60, y, W + 60, y + h, col, sh=1, sd=5); [line(c, [(60 + 120 * i, y + 6), (60 + 120 * i, y + h - 4)], 3, shade(col, .2), .6) for i in range(17)]
def bricks(c, x0, y0, x1, y1, col=BRICK, k=1.0, bw=96, bh=38, gap=5, back=None, sd=1):
    """A wall that is built from below; k: how much of it stands."""
    if back is not None: slab(c, x0, y0, x1, y1, back, sh=0, edge=0, sd=2)
    r = random.Random(sd); rows = int((y1 - y0) / bh); n = rows * (int((x1 - x0) / bw) + 1); m = n * k; i = 0
    for j in range(rows):
        y = y1 - (j + 1) * bh; x = x0 - (bw / 2 if j % 2 else 0)
        while x < x1 - 2:
            q = shade(col, r.uniform(-.10, .14)); i += 1
            if i <= m: a, b = max(x, x0), min(x + bw - gap, x1); flat(c, [(a + 3, y + 5), (b + 3, y + 5), (b + 3, y + bh - gap + 4), (a + 3, y + bh - gap + 4)], INKY, .16); flat(c, [(a, y), (b, y), (b, y + bh - gap), (a, y + bh - gap)], q); flat(c, [(a, y), (b, y), (b, y + 4), (a, y + 4)], shade(q, -.25))
            x += bw
def tunnel(c, t, x=960, y=500, r=470, flow=1.0, col=BRICK, wet=(MUD, MUD2), n=9, dark=1.0, level=.42):
    """Looking along a round brick sewer. flow: how fast the water comes; level: how high it stands."""
    sheet(c, shade(col, .35)); [disc(c, x, y, r * 2.6 * .72 ** i, mix(shade(col, .05 + .10 * (i % 2)), INKY, min(.92, i * .115 * dark)), 34, sh=.7 if i else 0, jit=1, sd=i) for i in range(n)]
    for i in range(n - 1):
        R = r * 2.6 * .72 ** i; r2 = R * .72; c.save(); c.new_path(); c.arc(x, y, R, 0, 7); c.clip(); m = 26; [line(c, [(x + r2 * 1.03 * cos(a), y + r2 * 1.03 * sin(a)), (x + R * .97 * cos(a), y + R * .97 * sin(a))], max(1.5, 5 * .72 ** i), mix(shade(col, .42), INKY, min(.9, i * .115 * dark)), .55) for a in [2 * pi * (j + .5 * (i % 2)) / m for j in range(m)]]; c.restore()
    e = .72 ** (n - 1) * 2.6 * r; q = level; flat(c, [(x - e * .6, y + e * q), (x + e * .6, y + e * q), (x + 1500, y + 1500 * q * .92), (x - 1500, y + 1500 * q * .92)], wet[0]); 
    for i in range(12): z = ((i / 12 + t * .28 * flow) % 1) ** 2.4; yy = y + lerp(e, 1300, z) * q; hw = (yy - y) * .92; line(c, [(x + hw * (sin(i * 5) * .7) - hw * .22, yy), (x + hw * (sin(i * 5) * .7) + hw * .22, yy)], 2 + 16 * z, wet[1], .85)

# ---------- the map: the Thames is a ribbon from west to east ----------
RV = [(-60, 560), (120, 600), (260, 540), (380, 610), (500, 660), (600, 610), (650, 500), (760, 470), (880, 520), (960, 600), (1030, 640), (1090, 540), (1170, 480), (1260, 520), (1360, 560), (1480, 520), (1600, 560), (1720, 540), (1990, 520)]
def river_at(u):
    """0: the western edge of the map, 1: the eastern one. Parliament is at .30, London Bridge at .45, Barking at .72, the sea from .86."""
    q = clamp(u) * (len(RV) - 1); i = min(len(RV) - 2, int(q)); f = q - i; g = lambda j: RV[max(0, min(len(RV) - 1, j))]; a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2); return tuple(.5 * (2 * b[k] + (d[k] - a[k]) * f + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * f * f + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * f ** 3) for k in (0, 1))
def ribbon_(c, u0, u1, w0, w1, col, dy=0, sh=0, n=90):
    P = [river_at(lerp(u0, u1, i / n)) for i in range(n + 1)]; Q = []
    for i, p in enumerate(P): a, b = P[max(0, i - 1)], P[min(n, i + 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; w = lerp(w0, w1, i / n) / 2; Q.append((p[0], p[1] + dy, -(b[1] - a[1]) / l * w, (b[0] - a[0]) / l * w))
    cut(c, [(x + a, y + b) for x, y, a, b in Q] + [(x - a, y - b) for x, y, a, b in reversed(Q)], col, sh=sh, jit=0, sd=1)
def pinflag(c, s, x, y, size=46, col=CREAM, ink_=NAVY, k=1.0, up=110, side=0):
    if k > .02:
        with At(c, x, y, min(1.06, k)): strip(c, 0, 0, 0, -up, 8, BROWN, sh=.5); disc(c, 0, 0, 11, POST, 10, sh=.4); label(c, s, side, -up, size, col, ink_, -.02, 20)
def londonmap(c, t, sew=0.0, river=(MUD, MUD2), names=True, town=True, sea=True, land=rgb('E9D9A8'), tide=0.0):
    """sew: how far the new sewers have come, north and south of the river."""
    sheet(c, land, 'dots'); ridge(c, 330, mix(land, LEAF, .22), 40, 900, 1, sd=3, sh=.4); ridge(c, 760, mix(land, LEAF, .16), 40, 1100, 2, sd=5, sh=.4)
    if town:
        r = random.Random(8)
        for i in range(84): a, b = r.gauss(0, .40), r.gauss(0, .42); X, Y = 700 + 330 * a * 1.2, 560 + 330 * b; q = min(abs(Y - river_at(j / 60)[1]) + abs(X - river_at(j / 60)[0]) for j in range(8, 40)); (box(c, X, Y, r.uniform(26, 48), r.uniform(22, 40), shade((STONE2, STONE3, ROSE, BRICK)[i % 4], r.uniform(-.1, .1)), r.uniform(-.2, .2), sh=.6) if q > 62 else None)
    ribbon_(c, 0, .955, 44, 130, river[1], 5); ribbon_(c, 0, .955, 34, 116, river[0]); [line(c, [(lambda p: (p[0] - 14, p[1] + 5 * sin(i)))(river_at((i / 26 + t * .02) % .90)), (lambda p: (p[0] + 14, p[1] + 5 * sin(i)))(river_at((i / 26 + t * .02) % .90))], 4, shade(river[1], .1), .7) for i in range(26)]
    if tide > 0: ribbon_(c, lerp(.93, .10, tide), .955, 70, 126, CLEAN2)
    if sea: cut(c, [(1700, 380), (1760, 300), (1990, 240), (1990, 860), (1790, 800), (1720, 690), (1680, 560)], CLEAN2, sh=.4, sd=9, smooth=True)
    if sew > 0:
        for dy, x0 in ((-190, 340), (-130, 300), (-74, 420), (150, 400), (92, 330)):
            n = 40; P = [(lerp(x0, 1330, i / n), lerp(river_at(.34)[1] + dy, 470 if dy < 0 else 640, (i / n) ** 1.6) + 14 * sin(i * .5 + dy)) for i in range(int(n * clamp(sew)) + 1)]
            if len(P) > 1: line(c, [(a + 4, b + 6) for a, b in P], 17, INKY, .2); line(c, P, 16, BRICK); line(c, P, 5, shade(BRICK, -.4))
    if names: pinflag(c, 'LONDON', 700, 330, 54, k=1)
def steamer(c, x, y, s, t, col=WHITE, hull=NAVY, smoke=True, lights=False, dark=0.0, deckh=True, rot=0, flip=False):
    """A paddle steamer from the side; x, y: the waterline under its middle."""
    m = lambda q: mix(q, NIGHT2, dark)
    with At(c, x, y, s, rot, -s if flip else s):
        if smoke: [disc(c, -30 - 70 * i - 24 * t % 70, -330 - 34 * i + 8 * sin(t * 2 + i), 34 + 13 * i, m(shade(rgb('B9AE9C'), .06 * i)), 11, sh=.4) for i in range(4)]
        strip(c, -30, -100, -40, -300, 50, m(INKY), 44, sh=.8); box(c, -38, -276, 52, 18, m(POST), sh=0); strip(c, 260, -90, 260, -330, 10, m(WOOD2), 6, sh=.4); (slab(c, -250, -150, 230, -84, m(col), sh=.8, sd=1) if deckh else None); [box(c, -210 + 60 * i, -116, 30, 34, LAMP if lights else m(SLATE), sh=0, edge=0) for i in range(8)] if deckh else None
        cut(c, [(-420, -96), (420, -96), (372, 22), (-352, 22)], m(hull), sh=1, sd=2); line(c, [(-408, -78), (408, -78)], 7, m(MUST)); disc(c, -20, -28, 92, m(shade(col, .08)), 22, sh=.7); c.save(); c.new_path(); c.arc(-20, -28, 74, 0, 7); c.clip(); [line(c, [(-20, -28), (-20 + 78 * cos(a), -28 + 78 * sin(a))], 10, m(POST)) for a in [t * 3 + pi / 4 * i for i in range(8)]]; c.restore(); disc(c, -20, -28, 18, m(MUST), 10, sh=.3)
def lamp_(c, x, y, s, lit=True): strip(c, x, y, x, y - 300 * s, 14 * s, IRON, sh=.6); cut(c, [(x - 26 * s, y - 300 * s), (x + 26 * s, y - 300 * s), (x + 38 * s, y - 372 * s), (x - 38 * s, y - 372 * s)], LAMP if lit else CREAM, sh=.5, sd=1); cut(c, [(x - 44 * s, y - 370 * s), (x + 44 * s, y - 370 * s), (x, y - 410 * s)], IRON, sh=.4, sd=2)

# ---------- things ----------
def bucket(c, x, y, s, col=SLATE, full=None, rot=0):
    with At(c, x, y, s, rot): c.new_path(); c.arc(0, -96, 62, pi, 2 * pi); c.set_source_rgb(*IRON); c.set_line_width(7); c.stroke(); cut(c, [(-66, -100), (66, -100), (50, 0), (-50, 0)], col, sh=.8, sd=1); box(c, 0, -98, 140, 15, shade(col, -.25), sh=.3); (disc(c, 0, -104, 56, full, 14, ry=15, sh=0) if full else None)
def glass(c, x, y, s, col=rgb('B9DDE0'), k=.75, look=0):
    """A drinking glass. y: the table."""
    with At(c, x, y, s): flat(c, [(-74, -230), (74, -230), (56, 0), (-56, 0)], WHITE, .45); h = 214 * k; w = lerp(56, 74, h / 230); flat(c, [(-w + 6, -h), (w - 6, -h), (50, -10), (-50, -10)], col, .92); flat(c, [(-w + 6, -h), (w - 6, -h), (w - 10, -h + 12), (-w + 10, -h + 12)], shade(col, -.4)); line(c, [(-74, -230), (-56, 0), (56, 0), (74, -230)], 7, WHITE); line(c, [(-52, -190), (-42, -60)], 9, WHITE, .7); c.save(); c.translate(0, -230); c.scale(1, .16); c.new_path(); c.arc(0, 0, 74, 0, 7); c.restore(); c.set_source_rgb(*WHITE); c.set_line_width(6); c.stroke()
def table(c, y=800, col=WOOD): slab(c, -60, y, W + 60, H + 60, col, sh=1.3, sd=2, tex='lines'); slab(c, -60, y, W + 60, y + 26, shade(col, .18), sh=0, edge=0, sd=3)
def sheetp(c, x, y, w, h, rot=0, col=CREAM, sh=1.0, sd=1, lines=0):
    with At(c, x, y, 1, rot): slab(c, -w / 2, -h / 2, w / 2, h / 2, col, sh=sh, sd=sd); [line(c, [(-w * .4, -h * .36 + h * .72 * i / max(1, lines - 1)), (w * (.4 - .12 * (i % 3 == 2)), -h * .36 + h * .72 * i / max(1, lines - 1))], 5, BROWN, .35) for i in range(lines)]
def wallpaper(c, col, col2=None, y=850): sheet(c, col, 'lines'); slab(c, -60, y - 70, W + 60, y, shade(col, .28), sh=.6, sd=1); slab(c, -60, y, W + 60, H + 60, col2 or WOOD2, sh=1, sd=2, tex='lines')
def window(c, x, y, w, h, view, k=1.0, curtain=None, frame=WOOD2, open_=0.0):
    """A sash window. view(c): paints a 1920x1080 scene behind it. curtain: colour, k: how far drawn back."""
    slab(c, x - w / 2 - 26, y - h / 2 - 26, x + w / 2 + 26, y + h / 2 + 30, frame, sh=1, sd=1)
    with Clip(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2): z = max(w / W, h / H); c.save(); c.translate(x - 960 * z, y - 540 * z); c.scale(z, z); view(c); c.restore()
    [slab(c, x - 7, a, x + 7, a + h / 2, frame, sh=.3, sd=2) for a in ((y - h / 2 - open_ * 0, y) if open_ < .1 else (y - h / 2,))]; slab(c, x - w / 2, y - 9 - open_ * h * .36, x + w / 2, y + 9 - open_ * h * .36, frame, sh=.4, sd=3); box(c, x, y + h / 2 + 34, w + 110, 30, shade(frame, -.15), sh=.8)
    if curtain:
        for e in (-1, 1): q = lerp(.56, .20, k) * w; X = x + e * (w / 2 + 40); cut(c, [(X, y - h / 2 - 60)] + [(X - e * (q + 40 + 10 * sin(j * 1.3)), y - h / 2 - 60 + (h + 130) * j / 8) for j in range(9)] + [(X, y + h / 2 + 70)], curtain, sh=1, sd=4 + e); [line(c, [(X - e * (q * f), y - h / 2 - 40), (X - e * (q * f + 8), y + h / 2 + 50)], 5, shade(curtain, .25), .6) for f in (.3, .65)]
        strip(c, x - w / 2 - 110, y - h / 2 - 66, x + w / 2 + 110, y - h / 2 - 66, 20, MUST, sh=.8)
def eel(c, x, y, l, t, s=1.0, dead=True, col=rgb('4C5A45')):
    n = 20; w = lambda q: s * 44 * (sin(pi * min(1, q * 1.15 + .12)) ** .5 if q < .8 else (1 - q) * 4.3); P = [(x + l * i / n, y + s * 26 * sin(i * .55 + (0 if dead else t * 5))) for i in range(n + 1)]; cut(c, [(a, b - w(i / n) / 2) for i, (a, b) in enumerate(P)] + [(a, b + w(i / n) / 2) for i, (a, b) in reversed(list(enumerate(P)))], col, sh=.8, jit=0, sd=2); a, b = P[0]; [cut(c, [(P[i][0], P[i][1] - w(i / n) / 2 - 12 * s), (P[i + 1][0], P[i + 1][1] - w((i + 1) / n) / 2 - 12 * s), (P[i + 1][0], P[i + 1][1] - w((i + 1) / n) / 2 + 4), (P[i][0], P[i][1] - w(i / n) / 2 + 4)], shade(col, .2), sh=0, edge=0, jit=0, sd=3) for i in range(7, 18)]; X, Y = a + 24 * s, b - 5 * s
    if dead: [line(c, [(X - 9 * s, Y - 9 * s * e), (X + 9 * s, Y + 9 * s * e)], 5 * s, CREAM) for e in (-1, 1)]
    else: dot(c, X, Y, 7 * s, CREAM); dot(c, X, Y, 4 * s, INKY)
def germ(c, x, y, s, t, col=TEAL, i=0, bib=True):
    """One of the few billion who do not mind."""
    with At(c, x, y, s, .12 * sin(t * 3 + i)):
        [strip(c, 0, 0, 78 * cos(a), 56 * sin(a) + 5 * sin(t * 8 + a * 3), 7, shade(col, .2), 4, sh=.2) for a in [2 * pi * j / 9 + .3 for j in range(9)]]; disc(c, 0, 0, 58, col, 16, ry=40, sh=.8); [(dot(c, e * 18, -8, 11, WHITE), dot(c, e * 18 + 3, -7, 5, INKY)) for e in (-1, 1)]; k = abs(sin(t * 7 + i)); c.new_path(); c.save(); c.translate(0, 14); c.scale(1, .35 + .65 * k); c.arc(0, 0, 12, 0, 7); c.restore(); c.set_source_rgb(*rgb('5A1F1A')); c.fill()
        if bib: cut(c, [(-24, 28), (24, 28), (18, 58), (-18, 58)], WHITE, sh=.3, sd=2)
def fish(c, x, y, s, t, col=MUST, i=0, flip=False):
    with At(c, x, y, s, .06 * sin(t * 4 + i), -s if flip else s): cut(c, [(-66, 0), (-108, -34 + 8 * sin(t * 9 + i)), (-104, 34 + 8 * sin(t * 9 + i))], shade(col, .15), sh=.4, sd=1); cut(c, [(-76, 0), (-30, -36), (30, -34), (78, -4), (76, 6), (28, 32), (-30, 34)], col, sh=.7, sd=2, smooth=True); cut(c, [(-14, -28), (6, -54), (26, -28)], shade(col, .2), sh=.3, sd=3); dot(c, 46, -6, 7, WHITE); dot(c, 48, -6, 4, INKY); [line(c, [(8 - 24 * j, -16), (0 - 24 * j, 14)], 4, shade(col, .25), .7) for j in range(2)]
def seal(c, x, y, s, t, col=rgb('6C6A66')):
    with At(c, x, y, s): cut(c, [(-120, 120), (-112, 10), (-86, -80), (-36, -128), (36, -128), (86, -80), (112, 10), (120, 120)], col, sh=1, sd=1, smooth=True); [disc(c, a, b, 7, shade(col, .3), 8, sh=0, edge=0) for a, b in ((-60, -60), (70, -30), (48, -78), (-78, 10), (90, 40))]; disc(c, 0, -8, 52, shade(col, -.28), 14, ry=36, sh=.3); disc(c, 0, -28, 17, INKY, 10, ry=12, sh=0); line(c, [(0, -18), (0, 0), (-20, 8)], 5, INKY); line(c, [(0, 0), (20, 8)], 5, INKY); [(dot(c, e * 44, -58, 15, INKY), dot(c, e * 44 - 4, -63, 5, WHITE)) for e in (-1, 1)]; [line(c, [(e * 34, -4 + 9 * j), (e * 104, -14 + 18 * j)], 3, CREAM, .8) for e in (-1, 1) for j in range(3)]
def docbox(c, x, y, s, col=rgb('4B6B3E')): 
    with At(c, x, y, s): slab(c, -170, -130, 170, 0, col, sh=1, sd=1); slab(c, -180, -150, 180, -120, shade(col, -.15), sh=.6, sd=2); [box(c, a, -66, 24, 130, MUST, sh=.3) for a in (-130, 130)]; disc(c, 0, -76, 20, MUST, 10, sh=.3)
def benches(c, t, col=rgb('3F6B4A'), y=620, rows=2, n=6, hanky=False, seed=2, names=('mp1', 'mp2', 'mp3', 'mp4', 'warr', 'gent'), look=(0, .3), **k):
    """The green benches with members on them."""
    r = random.Random(seed); sheet(c, rgb('7A5238'), 'lines'); [slab(c, 40 + 320 * i, 50, 320 + 320 * i, y - 270, rgb('8E6245'), sh=.5, sd=i) for i in range(6) if y > 400]; slab(c, -60, y + 200, W + 60, H + 60, rgb('5B3A26'), sh=0, sd=3)
    for j in range(rows):
        Y = y + 210 * j; slab(c, -60, Y - 250, W + 60, Y + 40, shade(col, .10 - .06 * j), sh=.8, sd=j + 1); [line(c, [(a, Y - 236), (a, Y + 30)], 4, shade(col, .3), .5) for a in range(60 + 90 * (j % 2), W, 180)]
        for i in range(n): x = lerp(0, W, (i + .5 + .25 * (j % 2 - .5)) / n); m = names[r.randrange(len(names))]; who(c, m, x, Y + 330, 640, legless=True, hanky=hanky and (i + j) % 3 != 2, look=look, armL=(18, 20), **k)
        slab(c, -60, Y + 60, W + 60, Y + 130, WOOD2, sh=1, sd=j + 5)

# ---------- the front of the box: brown paper with string round it ----------
def string_frame(col=BOXP2, inner=CREAM, w=34):
    s, x = surface(W, H, True); r = random.Random(3)
    def ring(m, colr, sh, jag):
        P = []; f = lambda: r.uniform(-jag, jag)
        P += [(lerp(m, W - m, i / 14), m + f()) for i in range(15)]; P += [(W - m + f(), lerp(m, H - m, i / 9)) for i in range(1, 10)]; P += [(lerp(W - m, m, i / 14), H - m + f()) for i in range(1, 15)]; P += [(m + f(), lerp(H - m, m, i / 9)) for i in range(1, 9)]
        def path(): x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path()
        x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for a, q in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * sh * q, 12 * sh * q); path(); x.set_source_rgba(.06, .04, .02, a); x.fill(); x.restore()
        path(); x.set_source_rgb(*colr); x.fill(); x.set_line_width(3); x.new_path(); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path(); x.set_source_rgba(1, 1, 1, .3); x.stroke()
    ring(w + 13, inner, 1.5, 2); ring(w, col, 1.2, 5)
    for _ in range(60): a = r.uniform(0, 2 * (W + H)); p = (a, r.uniform(2, 24)) if a < W else (W - r.uniform(2, 24), a - W) if a < W + H else (a - W - H, H - r.uniform(2, 24)) if a < 2 * W + H else (r.uniform(2, 24), a - 2 * W - H); line(x, [p, (p[0] + r.uniform(-26, 26), p[1] + r.uniform(-12, 12))], 2, shade(col, .28), .5)
    for X in (W * .22, W * .78): strip(x, X, -10, X + 3, w + 8, 11, TWINE, sh=.5); strip(x, X, H - w - 8, X - 3, H + 10, 11, TWINE, sh=.5)
    for Y in (H * .5,): strip(x, -10, Y, w + 8, Y + 2, 11, TWINE, sh=.5); strip(x, W - w - 8, Y, W + 10, Y - 2, 11, TWINE, sh=.5)
    for a, b in ((W * .22, 17), (W * .78, 17)): [cut(x, [(a, b), (a + e * 20, b - 14), (a + e * 46, b - 8), (a + e * 40, b + 11), (a + e * 12, b + 8)], TWINE, sh=.5, sd=5) for e in (-1, 1)]; disc(x, a, b, 9, shade(TWINE, .2), 9, sh=.4)
    K._frames[(col, inner, 'string', w)] = s
FRAME = dict(col=BOXP2, inner=CREAM, kind='string', w=34); string_frame()
