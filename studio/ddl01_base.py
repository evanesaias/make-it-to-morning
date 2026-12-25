"""Dusty Disasters DL01: the Vasa. Timeline, helpers and set pieces. A letter to the king that nobody writes runs through the whole film."""
import sys, re
import widescreen
from dd_kit import *
import dd_kit as K
G = .10
PLAN = [('open1', .25, .10), ('open2', G, .25), ('open3', G, .30), ('open4', G, .35), ('open5', G, .55), ('open6', G, .55),
 ('ord1', .55, .20), ('ord2', G, .35), ('ord3', G, .20), ('ord4', G, .20), ('ord5', G, .45), ('ord6', G, .35), ('ord7', G, .45), ('ord8', G, .70),
 ('tst1', .55, .25), ('tst2', G, .30), ('tst3', G, .45), ('tst4', G, .35), ('tst5', G, .15), ('f1', .15, .25), ('tst7', G, .20), ('tst8', G, .35), ('m1', .15, .30), ('f2', .10, .40), ('tst10', .10, .55), ('tst11', G, .35), ('f3', .25, .85), ('tst12', G, .85),
 ('sea1', .55, .45), ('sea2', G, .25), ('sea3', G, .60), ('sea4', .15, .30), ('sea5', G, .60), ('sea6', G, .50), ('sea7', G, .40), ('sea8', G, .55), ('sea9', G, .60), ('sea10', .25, .90), ('sea11', .20, .80),
 ('crt1', .50, .15), ('c1', .10, .30), ('crt3', G, .35), ('crt4', G, .45), ('crt5', G, .35), ('crt6', G, .30), ('crt7', G, .30), ('crt8', G, .50), ('crt9', G, .40), ('crt10', G, .45), ('crt11', G, .45), ('crt12', G, .30), ('crt13', G, .60),
 ('wit1', .55, .35), ('wit2', G, .45), ('wit3', G, .35), ('wit4', G, .35), ('wit5', G, .35), ('wit6', G, 1.4), ('wit7', G, .30), ('wit8', G, .40), ('wit9', G, .35), ('wit10', G, .30), ('wit11', G, .70),
 ('app1', .50, .35), ('app2', G, .30), ('app3', G, .30), ('app4', G, .40), ('app5', G, 1.0),
 ('end1', .45, .35), ('end2', G, .45), ('end3', G, .55), ('end4', .15, .40), ('end5', .25, .80), ('end6', .10, 2.4)]
L, TOTAL = timeline('ddl01', PLAN, .06); TOTAL = round(TOTAL * 12) / 12
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.30, n=1, lead=.08): return max(0.001, out_back((since(key, word, n) + lead) / d, 2)) if since(key, word, n) + lead > 0 else 0

# ---------- colours ----------
SKY, SKY2, DUSK = rgb('BFD8D2'), rgb('E9D9B4'), rgb('D8B79A'); W1, W2, W3, W4 = rgb('7FB0A6'), rgb('4F8C86'), rgb('2F6A6B'), rgb('1B4650')
OAK, OAK2, OAK3, HULL = rgb('B07A43'), rgb('8E5C31'), rgb('6B4123'), rgb('8A4B2D'); WAX, PINE, STONE_, IRON = rgb('B8322A'), rgb('3F5F4E'), rgb('A9A294'), rgb('3A3A44')
SAIL, PLUM, ROSE, OCH, GOLD, BLUE = rgb('F5EACB'), rgb('5C3350'), rgb('D69A84'), rgb('D8A24A'), rgb('E9B93C'), rgb('2D5C8A'); WALL, WALL2, GREEN = rgb('C9B08A'), rgb('8D6F55'), rgb('6E9A55')

# ---------- small tools ----------
class At:
    def __init__(s, c, x, y, z=1.0, rot=0, sx=None): z = max(.01, z); s.a = (c, x, y, z, rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx if sx else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Fade:
    def __init__(s, c, a): s.c, s.a = c, a
    def __enter__(s): s.c.push_group()
    def __exit__(s, *q): s.c.pop_group_to_source(); s.c.paint_with_alpha(clamp(s.a))
def light(c, x, y, r, col=rgb('FFE9A8'), a=.6): g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def dim(c, a, col=(.06, .05, .10)): c.set_source_rgba(*col, a); c.rectangle(0, 0, W, H); c.fill()
def sea(c, t, y, cols=(W1, W2, W3), gap=44, amp=12, lam=300, bottom=None, v=1.4, **k):
    for i, q in enumerate(cols): ridge(c, y + i * gap, q, amp, lam, t * (v if i % 2 else -v) + i, bottom, sd=i + 2, sh=.6, **k)
def glass_sea(c, t, y, a=.55, col=W2, **k):
    with Fade(c, a): ridge(c, y, col, 9, 260, t * 1.3, H + 60, sd=8, sh=0, edge=0, **k)
def chapter(c, t, n, s, x=150, y=130, col=WAX):
    """The name of a chapter on a tag that hangs on a thread for the first seconds."""
    k = out_back(ramp(t, .25, .65), 1.6) - ease(ramp(t, 3.6, 4.0)) * 1.3
    if k > -.2 and t > .2 and t < 4.05:
        yy = lerp(-140, y, k); w = width(s, 58) + 150; line(c, [(x + 60, -20), (x + 60, yy - 30)], 3, BROWN, .6); line(c, [(x + w - 60, -20), (x + w - 60, yy - 30)], 3, BROWN, .6)
        cut(c, [(x, yy - 48), (x + w, yy - 48), (x + w, yy + 48), (x, yy + 48)], CREAM, sh=1.3, sd=n); disc(c, x + 56, yy, 35, col, 11, sh=.4); ink(c, str(n), x + 56, yy + 16, 44, CREAM); ink(c, s, x + 112, yy + 22, 58, NAVY, 'l')
def seal(c, x, y, r, col=WAX): disc(c, x, y, r, col, 13, sh=.6); disc(c, x, y, r * .7, shade(col, .16), 11, sh=0); cut(c, [(x - r * .4, y + r * .25), (x - r * .4, y - r * .2), (x - r * .18, y + r * .02), (x, y - r * .34), (x + r * .18, y + r * .02), (x + r * .4, y - r * .2), (x + r * .4, y + r * .25)], shade(col, -.25), sh=0, jit=0, edge=0)
def letter(c, x, y, w, rot=0, say=None, k=1.0, front=False, sealed=False, sh=1.2):
    """The letter. front: folded, with the address. Otherwise the open sheet; say: its one line, k: how much of it is written."""
    h = w * .62; c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], WHITE, sh=sh, sd=77)
    if front:
        cut(c, [(-w / 2 + 6, -h / 2 + 4), (w / 2 - 6, -h / 2 + 4), (0, h * .06)], shade(WHITE, .05), sh=.4, sd=78); ink(c, 'TO THE KING', 0, h * .36, w * .105, NAVY)
        if sealed: seal(c, 0, h * .02, w * .085)
        else: line(c, [(-w * .06, h * .02), (w * .06, h * .02)], 3, WAX, .5, [8, 8])
    else:
        line(c, [(-w / 2 + 8, 0), (w / 2 - 8, 0)], 2, BROWN, .16); line(c, [(0, -h / 2 + 8), (0, h / 2 - 8)], 2, BROWN, .16)
        if say:
            sz = min(w * .115, w * .84 / width(say, 100) * 100); full = width(say, sz); c.save(); c.rectangle(-full / 2 - 10, -h / 2, (full + 20) * clamp(k), h); c.clip(); ink(c, say, 0, sz * .36, sz, NAVY); c.restore()
        else: line(c, [(-w * .36, h * .10), (w * .36, h * .10)], 4, BLUE, .28, [14, 14])
    c.restore()
def quill(c, x, y, s=1, rot=.6, col=WHITE):
    with At(c, x, y, s, rot): strip(c, 0, 0, 0, -90, 7, SAND, 9, sh=.5); cut(c, [(0, -70), (-34, -130), (-40, -230), (-8, -330), (30, -250), (34, -140)], col, sh=.8); line(c, [(0, -60), (-4, -310)], 3, STONE_)
def hand_(c, x, y, s=1, col=SKINS[0], sleeve=NAVY, way=1, cuff=WHITE):
    """A hand that comes in from below on the right (way 1) or left (-1). x, y: the finger tips."""
    with At(c, x, y, s, 0, s * way): strip(c, 330, 330, 120, 120, 130, sleeve, 112, sh=1); strip(c, 146, 146, 108, 108, 124, cuff, sh=.4); disc(c, 66, 66, 62, col, 10, sh=.6); [strip(c, 60 + 14 * i, 40 + 22 * i, 4 + 10 * i, -4 + 26 * i, 26, shade(col, .04 * i), 20, sh=.3) for i in range(3)]; strip(c, 40, 84, 8, 74, 26, shade(col, .1), 20, sh=.3)

# ---------- people of 1628 ----------
def broad(c, x, y, s, col, feather=None, rot=0):
    q = s * .118 / 100
    with At(c, x, y - .79 * s, q, rot):
        cut(c, [(-78, -80), (-62, -170), (0, -184), (62, -170), (78, -80)], col, sh=.6); cut(c, [(-160, -76), (-90, -96), (90, -96), (160, -76), (90, -52), (-90, -52)], shade(col, .12), sh=.7); box(c, 0, -100, 152, 20, shade(col, .4), sh=0)
        if feather: cut(c, [(50, -104), (92, -176), (152, -190), (186, -150), (128, -130), (84, -96)], feather, sh=.6)
def collar(c, x, y, s, col=WHITE): q = s / 1000; cut(c, [(x - 62 * q, y - 672 * q), (x + 62 * q, y - 672 * q), (x + 128 * q, y - 606 * q), (x + 34 * q, y - 566 * q), (x, y - 610 * q), (x - 34 * q, y - 566 * q), (x - 128 * q, y - 606 * q)], col, sh=.35)
WHO = dict(king=dict(coat=GOLD, legs=PLUM, hair='short', haircol=rgb('D9A548'), beard=True, tash=True, skin=SKINS[4]), fleming=dict(coat=NAVY, legs=IRON, hair='long', haircol=rgb('8F8A84'), tash=True, skin=SKINS[0]),
 hansson=dict(coat=WAX, legs=IRON, hair='long', haircol=rgb('4A2F20'), tash=True, skin=SKINS[0]), matsson=dict(coat=PINE, legs=OAK3, hair='short', haircol=rgb('7A4A25'), beard=True, skin=SKINS[1], stripe='lines'), hein=dict(coat=rgb('4F8C86'), legs=OAK3, hair='curls', haircol=rgb('B5562B'), skin=SKINS[4], apron=OAK),
 henrik=dict(coat=OAK3, legs=IRON, hair='rim', haircol=rgb('CFC8BA'), beard=True, skin=SKINS[0], apron=SAND), arendt=dict(coat=PLUM, legs=IRON, hair='side', haircol=rgb('6A5A4A'), tash=True, skin=SKINS[0]), cousin=dict(coat=WAX, legs=IRON, hair='short', haircol=INKY, beard=True, tash=True, skin=SKINS[0]))
HAT = dict(king=(PLUM, WHITE), fleming=(INKY, MUST), hansson=(IRON, None), arendt=(INKY, None), cousin=(IRON, WAX))
def who(c, name, x, y, s, hat=True, neck=True, **k):
    o = dict(WHO[name]); o.update(k); f = o.get('flip'); r = doll(c, x, y, s, **o)
    if neck and name not in ('matsson', 'hein') and not o.get('back'): collar(c, x, y, s)
    if hat and name in HAT: broad(c, x, y, s, *HAT[name])
    return r
def sailor(c, x, y, s, i=0, **k):
    o = dict(skin=SKINS[(i * 3) % 4], coat=(BLUE, WAX, SAND, PINE, OCH, PLUM)[i % 6], legs=(OAK3, IRON, BROWN)[i % 3], hair=('short', None, 'curls', 'side')[i % 4], haircol=(BROWN, INKY, rgb('B5762B'), rgb('8F8A84'))[(i * 5) % 4], stripe=(None, 'lines', None)[i % 3]); o.update(k)
    if i % 4 == 1: o.setdefault('hat', 'cap'); o.setdefault('hatcol', WAX)
    return doll(c, x, y, s, **o)
def head(c, x, y, r, i=0, **k):
    """A head and shoulders in a crowd."""
    col = (WAX, BLUE, OCH, PINE, PLUM, SAND, OAK2)[(i * 4) % 7]; cut(c, [(x - r * 1.5, y + r * 3.4), (x - r * 1.4, y + r * 1.5), (x - r * .7, y + r * 1.1), (x + r * .7, y + r * 1.1), (x + r * 1.4, y + r * 1.5), (x + r * 1.5, y + r * 3.4)], col, sh=.5, sd=i)
    o = dict(hair=('short', 'long', 'side', 'bun', None, 'curls')[i % 6], haircol=(BROWN, rgb('C99A4B'), INKY, rgb('8F8A84'), rgb('B5562B'))[(i * 3) % 5], beard=i % 6 == 4); o.update(k); face(c, x, y, r, SKINS[(i * 2) % 5 if i % 5 else 0], **o)
    if i % 3 == 2 and not o.get('hat'): broad(c, x, y + .79 * r / .118, r / .118, (INKY, OAK3, IRON)[i % 2])
def crowd(c, x0, x1, y, r, n, t, start=0, **k):
    for i in range(n): head(c, lerp(x0, x1, (i + .5) / n), y + 14 * math.sin(i * 2.3) + 4 * math.sin(t * 4 + i * 1.7), r * (1 + .08 * math.sin(i * 5)), i + start, **k)

# ---------- Stockholm ----------
def house(c, x, y, w, h, col, i=0, roof=WAX):
    slab(c, x, y - h, x + w, y + 10, col, sh=.5, sd=i); cut(c, [(x - 8, y - h), (x + w * .28, y - h - w * .34), (x + w * .5, y - h - w * .55), (x + w * .72, y - h - w * .34), (x + w + 8, y - h)], shade(roof, .1 * (i % 3)), sh=.4)
    for a in range(int(h // 48)):
        for b in range(2): box(c, x + w * (.3 + .4 * b), y - h + 28 + 46 * a, w * .16, 24, shade(col, .45), sh=0, edge=0, jit=1)
def castle(c, x, y, s):
    with At(c, x, y, s):
        slab(c, -260, -170, 260, 10, rgb('C98F6B'), sh=.8, sd=1); [cut(c, [(a - 60, -170), (a, -230), (a + 60, -170)], PINE, sh=.4) for a in (-200, 180)]; [box(c, -225 + 50 * i, -110 + 56 * j, 18, 28, OAK3, sh=0, edge=0) for i in range(10) for j in range(2) if abs(-225 + 50 * i) > 60]
        slab(c, -62, -380, 62, 10, rgb('D9A987'), sh=1, sd=2); [box(c, a, -300 + 90 * j, 20, 34, OAK3, sh=0, edge=0) for a in (-26, 26) for j in range(3)]; cut(c, [(-76, -380), (-40, -440), (0, -520), (40, -440), (76, -380)], PINE, sh=.6); strip(c, 0, -510, 0, -600, 8, GOLD, 5, sh=.3)
        for i in range(3): yy = -526 - 28 * i; cut(c, [(-20, yy), (-24, yy - 18), (-10, yy - 8), (0, yy - 22), (10, yy - 8), (24, yy - 18), (20, yy)], GOLD, sh=.3, jit=.5)
def city(c, y, x0=0, s=1.0, far=True):
    if far: ridge(c, y - 60, PINE, 30, 700, 1, y + 40, sd=6, sh=.8)
    cs = (ROSE, OCH, SAND, rgb('C9785C'), WALL)
    for i in range(17): w = (74 + 22 * (i * 7 % 3)) * s; house(c, x0 + i * 118 * s, y, w, (110 + 46 * (i * 5 % 4)) * s, cs[i * 3 % 5], i, (WAX, OAK3, PINE)[i % 3])
    castle(c, x0 + 760 * s, y + 4, .95 * s); xx = x0 + 1360 * s; slab(c, xx, y - 300 * s, xx + 76 * s, y + 6, rgb('C9785C'), sh=.7, sd=5); cut(c, [(xx - 8, y - 300 * s), (xx + 38 * s, y - 520 * s), (xx + 84 * s, y - 300 * s)], PINE, sh=.6)
def quay(c, y, col=STONE_, x1=None):
    slab(c, -60, y, x1 or W + 60, H + 60, col, sh=1.2, sd=4); x = 40
    while x < (x1 or W): line(c, [(x, y + 6), (x, y + 60)], 3, shade(col, .3)); x += 150
    line(c, [(-60, y + 62), (x1 or W + 60, y + 62)], 3, shade(col, .3))

# ---------- the Vasa ----------
def flag(c, x, y, w, t, way=1, cols=(BLUE, GOLD)):
    h = w * .56; f = lambda u: 9 * math.sin(t * 7 - u * 5) * u; top = [(x + way * w * u, y + f(u)) for u in (0, .35, .7, 1)]; cut(c, top + [(x + way * w * .78, y + h * .5 + f(.8))] + [(a, b + h) for a, b in top[::-1]], cols[0], sh=.5, jit=0, sd=3); strip(c, x, y + h * .5, x + way * w * .78, y + h * .5 + f(.8), h * .22, cols[1], sh=0, jit=0, edge=0); strip(c, x + way * w * .3, y + f(.3), x + way * w * .3, y + h + f(.3), h * .22, cols[1], sh=0, jit=0, edge=0)
def _mast(c, x, y0, h, w, sails, t, big=1.0, puff=1.0):
    strip(c, x, y0, x, y0 - h, 16, OAK2, 9, sh=.5); yy = ((.42, 230, .40), (.80, 160, .30))
    for i, (k, hw, hh) in enumerate(yy):
        y = y0 - h * k - h * .12; hw *= big; up = clamp(sails[i] if i < len(sails) else 0)
        if up > .05:
            b = 26 * puff + 5 * math.sin(t * 3 + x); hq = h * hh * up; cut(c, [(x - hw, y), (x + hw, y), (x + hw * 1.04 + b, y + hq * .5), (x + hw * 1.08, y + hq), (x + b * .6, y + hq * .90), (x - hw * 1.08, y + hq), (x - hw * .94 + b, y + hq * .5)], SAIL, sh=.8, jit=1, sd=int(x) + i); line(c, [(x - hw * .3 + b * .5, y + 6), (x - hw * .3 + b * .7, y + hq * .9)], 2.5, STONE_, .5); line(c, [(x + hw * .4 + b * .5, y + 6), (x + hw * .4 + b * .7, y + hq * .9)], 2.5, STONE_, .5)
        else: strip(c, x - hw, y + 9, x + hw, y + 9, 24, SAIL, sh=.4)
        strip(c, x - hw * 1.08, y, x + hw * 1.08, y, 11, OAK3, sh=.4)
def ship(c, x, y, s, t=0, rot=0, sails=(0, 0, 0), ports=1.0, fire=(), flags=True, hull=HULL, trim=GOLD, wide=0, masts=True, wreck=False, cols=(BLUE, GOLD), crew=0):
    """The Vasa from the side, bow to the right. x, y: the water line amidships; about 1000 s long. sails: how far each mast's sails are set."""
    with At(c, x, y, s, rot):
        if masts:
            strip(c, 420, -200, 720, -330, 14, OAK2, 8, sh=.5)
            for i, (mx, h, b) in enumerate(((-300, 500, .62), (-10, 800, 1.0), (285, 690, .85))):
                sv = sails[i]; _mast(c, mx, -180, h, 1, (sv if isinstance(sv, tuple) else (sv, sv)), t, b)
                if flags: flag(c, mx, -180 - h, 120 - 20 * (i == 0), t + i)
            for a, b in ((-300, -430), (-10, -240), (-10, 200), (285, 420)): line(c, [(a, -180 - 420), (b, -210)], 2.5, BROWN, .55)
        for i in range(crew): face(c, -210 + i * 62, -246 - 4 * (i % 2) + 4 * math.sin(t * 5 + i), 21, SKINS[i % 4], hair='short', haircol=(BROWN, INKY, OAK)[i % 3])
        cut(c, [(420, -205), (610, -250), (640, -216), (560, -178), (450, -110)], trim, sh=.6); disc(c, 628, -240, 24, shade(trim, .12), 9, sh=.4)      # the lion at the bow
        cut(c, [(-486, -392), (-400, -372), (-385, -306), (-250, -290), (-235, -226), (60, -206), (300, -226), (330, -262), (430, -262), (470, -180), (440, -10), (380, 130), (-380, 130), (-460, 30), (-500, -140)], hull, sh=1.1, jit=1.5, sd=9)
        for q, (ya, yb) in enumerate(((-338, -322), (-168, -188), (-96, -116), (-24, -44))): strip(c, -484 + 6 * q, ya, (-398 if q == 0 else 452 - 5 * q), yb if q else -330, 11, trim if q < 2 else shade(hull, .3), sh=0, jit=.8)
        if not wreck: [disc(c, -470 + 14 * (i % 3), -372 + 34 * i, 13, trim if i % 2 else WAX, 8, sh=.2) for i in range(8)]; [box(c, -440 + 40 * i, -290 - 14 * (i == 0), 22, 34, rgb('FFE08A'), sh=0, edge=0) for i in range(4)]
        for r, (py, n) in enumerate(((-134, 10), (-62, 10))):
            for i in range(n):
                px = -400 + 86 * i + 14 * r; py_ = py - 16 * (px / 440) ** 2 * (1 if px > 0 else .6)
                if ports > .1:
                    box(c, px, py_, 34, 32, INKY, sh=0, edge=0)
                    if not wreck: strip(c, px, py_ + 3, px + 6, py_ + 15, 15, MUST, 18, sh=.3); disc(c, px + 5, py_ + 13, 8, shade(MUST, .35), 9, sh=0)
                    if not wreck: box(c, px, py_ - 28 * ports, 38, 22, WAX, sh=.4)
                else: box(c, px, py_, 38, 34, WAX, sh=.3)
                if (r, i) in fire: puff(c, px + 14, py_ + 24, .8, fire[(r, i)])
def puff(c, x, y, s, u):
    """A cloud of powder smoke, u from 0 to 1."""
    if 0 < u < 1:
        if u < .22: cut(c, [(x - 20 * s, y), (x, y - 34 * s), (x + 30 * s, y - 10 * s), (x + 90 * s, y + 30 * s), (x + 20 * s, y + 40 * s), (x - 10 * s, y + 60 * s)], MUST, sh=0)
        [disc(c, x + (a * 60 + 90 * u) * s, y + (b * 40 - 60 * u) * s, (36 + 50 * u) * s * (1 - max(0, u - .6) * 2.2), shade(WHITE, .05 * i), 10, sh=.5) for i, (a, b) in enumerate(((0, 0), (1, -.4), (.6, .8), (1.7, .3)))]
def end_on(c, x, y, s, heel=0, t=0, stones=1.0, men=None, sail=0.0, ports=1.0, water=0.0, belly=1.0, wide=1.0, guns=True, cutaway=True, deck2=True, mast=True, heavy=0):
    """The Vasa seen from behind and cut open, like a doll's house. x, y: the water line. heel in radians, + leans to the right. men: -1..1, where on the deck the thirty stand."""
    with At(c, x, y, s, heel):
        w = wide; P = [(-150 * w, -330), (150 * w, -330), (176 * w, -200), (196 * w, -60), (190 * w, 10), (128 * belly * w, 110), (48 * belly * w, 176), (16, 214), (-16, 214), (-48 * belly * w, 176), (-128 * belly * w, 110), (-190 * w, 10), (-196 * w, -60), (-176 * w, -200)]
        if mast:
            strip(c, 0, -320, 0, -930, 20, OAK2, 10, sh=.5)
            for k, hw, hh in ((-560, 250, 200), (-840, 160, 190)):
                if sail > .05: b = 10 * math.sin(t * 3); cut(c, [(-hw * .94, k), (hw * .94, k), (hw * 1.05 + b, k + hh * sail), (0, k + hh * sail * .9), (-hw * 1.05 + b, k + hh * sail)], SAIL, sh=.8, sd=int(hw))
                else: strip(c, -hw, k + 9, hw, k + 9, 22, SAIL, sh=.4)
                strip(c, -hw * 1.06, k, hw * 1.06, k, 11, OAK3, sh=.4)
            flag(c, 0, -930, 110, t)
        cut(c, P, HULL, sh=1.2, jit=1.5, sd=21)
        if cutaway:
            k = .88; cut(c, [(a * k, b * (.93 if b > 0 else .96)) for a, b in P], rgb('E3C48F'), sh=-.3, jit=0, edge=0, sd=22)
            if water > 0:
                c.save(); K._path(c, [(a * k, b * (.93 if b > 0 else .96)) for a, b in P]); c.clip(); lv = lerp(200, -330, water); c.rotate(-heel); c.set_source_rgba(*W2, .85); c.rectangle(-400, lv, 800, 900); c.fill(); c.restore()
            nst = int(20 * stones); r = random.Random(4)
            for i in range(nst): row = 0 if i < 5 else 1 if i < 12 else 2 if i < 20 else 3 if i < 29 else 4; f0 = (0, 5, 12, 20, 29)[row]; cnt = (5, 7, 8, 9, 10)[row]; disc(c, ((i - f0) - (cnt - 1) / 2) * 25 * (.9 + .12 * belly), 176 - 25 * row - (3 * (i % 2)), 15.5, shade(STONE_, .10 * (i % 3)), 8, sh=.3)
            dk = 13 + 12 * heavy
            for j, dy in enumerate((-22, -122) if deck2 else (-60,)):
                hw = (172 if j == 0 else 166) * w; strip(c, -hw, dy, hw, dy, dk, OAK3, sh=.5)
                if guns:
                    for d in (-1, 1): strip(c, d * 92 * w, dy - 30, d * 206 * w, dy - 34, 22, MUST, 18, sh=.4); box(c, d * 100 * w, dy - 17, 58, 18, OAK2, sh=.2); disc(c, d * 84 * w, dy - 12, 9, INKY, 8, sh=0); disc(c, d * 118 * w, dy - 12, 9, INKY, 8, sh=0)
            strip(c, -150 * w, -222, 150 * w, -222, dk, OAK3, sh=.4)
        for d in (-1, 1):
            for dy in ((-54, -156) if deck2 else (-92,)):
                e = 190 * w if dy > -100 else 182 * w; strip(c, d * e, dy - 24, d * (e + 40 * ports), dy - 24 - 14 * ports, 11, WAX, sh=.3) if ports > .1 else strip(c, d * (e + 2), dy - 26, d * (e + 6), dy + 14, 12, WAX, sh=.3)
        strip(c, -164 * w, -330, 164 * w, -330, 14, OAK3, sh=.5)
        if men is not None:
            for i in range(10): mx = clamp(men * 104 + (i - 4.5) * (9 if abs(men) > .8 else 15), -134, 134); r_ = i % 3; sailor(c, mx * w, -336 + 2 * r_, 84 + 6 * r_, i, walk=math.sin(t * 16 + i * 2), lean=-heel * .6 + .10 * math.sin(t * 16 + i), armL=(40 + 30 * math.sin(t * 15 + i), 30), armR=(40 - 30 * math.sin(t * 15 + i), 30), cheeks=False)
        [strip(c, d * 158 * w, -330, d * 158 * w, -372, 9, OAK3, sh=.3) for d in (-1, 1)]
def record(c, x, y, w, h, rot=0, lines=9, mark=None, sd=1):
    """A page from the court record."""
    with At(c, x, y, 1, rot):
        cut(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], rgb('F0DEB4'), sh=1.1, sd=sd); r = random.Random(sd)
        for i in range(lines):
            yy = -h / 2 + h * (i + 1) / (lines + 1); xx = -w * .42; e = w * (.42 - .3 * r.random() * (i % 4 == 3))
            if mark == i: slab(c, -w * .44, yy - h / (lines + 1) * .42, w * .44, yy + h / (lines + 1) * .30, MUST, sh=0, edge=0)
            pts = [(xx + k * 9, yy + r.uniform(-7, 5)) for k in range(int((e - xx) / 9))]; line(c, pts, 3, BROWN, .75)
