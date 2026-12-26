"""Dusty Disasters DS06: the circus riot of Toronto, 1855, as an identity parade where the police recognise nobody.
In every scene of the riot a policeman stands in the picture and looks at something else. python3 dds06.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .06
PLAN = [('hook', 0, .26), ('night', G, .16), ('won', G, .26), ('next', G, .16), ('riot', G, .24), ('court', G, .22), ('ladder', G, .55), ('lodge', G, .22), ('sack', G, .22), ('end', G, .75)]
L, TOTAL = timeline('dds06', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, night, won, next_, riot, court, ladder_, lodge, sack, end = [L[k] for k, _, _ in PLAN]
SKY, DUSK, NIGHT, LAWN, LAWN2, LAKE, LAKE2, RED, PINK, FIRE, FIRE2, COP, COP2, LEATH, WOOD, STONE, WALL, GREY, ORANGE, MINT = [rgb(x) for x in ('BCDDE3', 'F2C6A0', '2B2B4F', 'A3B765', '7F9A52', '5C9DB5', '3B7894', 'C8372D', 'DB5C7E', 'F28A2E', 'FFD166', '26324E', '34456B', '6A3B22', 'B9854F', 'A9A294', 'D9CDB4', '8E9196', 'E98324', '8CC7B0')]
# ---------- people ----------
def out(h, x, y, a): return [(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in h]
def clown(c, x, y, s, k=0, lean=0, hat=True, mood='grin', **f):
    """An old clown: white face, red triangles, a ruff, a cone for a hat."""
    c.save(); c.translate(x, y); c.rotate(lean); q = s / 1000; A, B = ((PINK, CREAM), (MINT, RED), (MUST, PLUMC))[k % 3]
    h = doll(c, 0, 0, s, skin=WHITE, coat=A, legs=B, mouth=mood, cheeks=False, stripe='dots', **f); fy = -790 * q; r = 1.18 * q
    lx, ly = f.get('look', (0, 0)); [cut(c, [((a * 36 - 13) * r + lx * 15 * q, fy + z * r), ((a * 36 + 13) * r + lx * 15 * q, fy + z * r), (a * 36 * r + lx * 15 * q, fy + (z + d_) * r)], RED, sh=0, edge=0, jit=.4, sd=2) for a in (-1, 1) for z, d_ in ((-40, -34), (14, 32))]
    disc(c, lx * 15 * q, fy + 22 * r, 23 * r, RED, 11, sh=.4); [disc(c, a * 104 * r, fy - 30 * r, 40 * r, ORANGE, 9, sh=.4) for a in (-1, 1)]
    for i in range(7): a = -1 + i / 3; disc(c, a * 118 * q, -652 * q + 22 * q * (1 - a * a), 38 * q, (WHITE, B)[i % 2], 10, sh=.35)
    if hat: cut(c, [(-66 * r, fy - 84 * r), (4 * r, fy - 262 * r), (66 * r, fy - 84 * r)], B, sh=.6, sd=3); disc(c, 4 * r, fy - 262 * r, 22 * r, A, 9, sh=.4); disc(c, 0, fy - 140 * r, 15 * r, A, 9, sh=.2)
    c.restore(); return out(h, x, y, lean)
PLUMC = rgb('6E4B7C')
def fireman(c, x, y, s, k=0, lean=0, helmet=True, n=None, **f):
    """A volunteer of 1855: red shirt, leather helmet with a long brim behind."""
    c.save(); c.translate(x, y); c.rotate(lean); q = s / 1000; f.setdefault('mouth', 'flat'); h = doll(c, 0, 0, s, skin=SKINS[(0, 1, 4)[k % 3]], coat=RED, legs=NAVY, hair='short', haircol=(BROWN, INKY, rgb('B5672E'))[k % 3], tash=k % 2 == 0, beard=k % 3 == 1, **f); r = 1.18 * q; fy = -790 * q
    box(c, 0, -330 * q, 254 * q, 40 * q, INKY, sh=.3); box(c, 0, -330 * q, 46 * q, 48 * q, MUST, sh=.2); [dot(c, a * 34 * q, (-600 + 60 * i) * q, 9 * q, MUST) for a in (-1, 1) for i in range(4)]
    if helmet: cut(c, [(-128 * r, fy - 40 * r), (-96 * r, fy - 74 * r), (96 * r, fy - 74 * r), (128 * r, fy - 40 * r), (60 * r, fy - 58 * r), (-60 * r, fy - 58 * r)], LEATH, sh=.6, sd=2); cut(c, [(-88 * r, fy - 68 * r), (-70 * r, fy - 142 * r), (0, fy - 174 * r), (70 * r, fy - 142 * r), (88 * r, fy - 68 * r)], LEATH, sh=.5, sd=3); cut(c, [(-34 * r, fy - 80 * r), (-40 * r, fy - 158 * r), (0, fy - 186 * r), (40 * r, fy - 158 * r), (34 * r, fy - 80 * r)], CREAM, sh=.4, sd=4); ink(c, str(n or 1), 0, fy - 96 * r, 62 * r, RED)
    c.restore(); return out(h, x, y, lean)
def cop(c, x, y, s, k=0, lean=0, fake=False, slip=0, hatdy=0, tashcol=None, **f):
    """A constable: dark coat, brass buttons, a stovepipe hat. fake: a false moustache on a wire; slip: how far it has slid."""
    c.save(); c.translate(x, y); c.rotate(lean); q = s / 1000; f.setdefault('mouth', 'flat'); h = doll(c, 0, 0, s, skin=SKINS[(4, 0, 1)[k % 3]], coat=COP, legs=COP2, hair='short', haircol=(rgb('7A4A28'), INKY, GREY)[k % 3], **f); r = 1.18 * q; fy = -790 * q
    [dot(c, 0, (-610 + 62 * i) * q, 11 * q, MUST) for i in range(5)]; box(c, 0, -332 * q, 252 * q, 34 * q, INKY, sh=.3); box(c, 0, -332 * q, 40 * q, 42 * q, GREY, sh=.2)
    c.save(); c.translate(0, hatdy * r); cut(c, [(-78 * r, fy - 78 * r), (-84 * r, fy - 226 * r), (84 * r, fy - 226 * r), (78 * r, fy - 78 * r)], INKY, sh=.6, sd=3); box(c, 0, fy - 80 * r, 232 * r, 22 * r, INKY, sh=.5); box(c, 0, fy - 104 * r, 158 * r, 24 * r, COP2, sh=0); c.restore()
    if fake: c.save(); lx = f.get('look', (0, 0))[0] * 10 * q; c.translate(lx, fy + (48 + 40 * slip) * r); c.rotate(.5 * slip); cut(c, [(-74 * r, -16 * r), (-60 * r, 8 * r), (-20 * r, 12 * r), (0, 2 * r), (20 * r, 12 * r), (60 * r, 8 * r), (74 * r, -16 * r), (30 * r, -22 * r), (0, -12 * r), (-30 * r, -22 * r)], tashcol or INKY, sh=.7, sd=5); c.restore()
    c.restore(); return out(h, x, y, lean)
def mayor(c, x, y, s, **f): f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[0], coat=rgb('4B5A3C'), legs=INKY, hair='rim', haircol=GREY, hat='bowler', hatcol=INKY, tie=CREAM, shirt=WHITE, **f); q = s / 1000; [disc(c, x + math.sin(a) * 118 * q, y - 610 * q + math.cos(a) * 150 * q, 19 * q, MUST, 8, sh=.4) for a in (-1.3, -.9, -.45, 0, .45, .9, 1.3)]; disc(c, x, y - 440 * q, 42 * q, MUST, 12, sh=.5); return h
# ---------- things ----------
def axe(c, x, y, s, rot=0, flip=False): c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s); strip(c, 0, 230, 0, -230, 24, WOOD, sh=.8); cut(c, [(-20, -220), (56, -240), (120, -274), (132, -196), (120, -112), (56, -148), (-20, -166)], GREY, sh=.8, sd=3); cut(c, [(104, -266), (120, -274), (132, -196), (120, -112), (104, -122), (112, -196)], WHITE, sh=0, sd=4); c.restore()
def pike(c, x, y0, y1): strip(c, x, y0, x, y1, 16, WOOD, sh=.6); cut(c, [(x - 20, y1 + 20), (x, y1 - 90), (x + 20, y1 + 20)], GREY, sh=.5, sd=2); cut(c, [(x + 6, y1 + 16), (x + 60, y1 + 4), (x + 54, y1 + 66), (x + 40, y1 + 30), (x + 6, y1 + 34)], GREY, sh=.4, sd=3)
def ladder(c, x, y, h, w=130, rot=0, col=WOOD):
    c.save(); c.translate(x, y); c.rotate(rot); [strip(c, a * w / 2, 0, a * w / 2, -h, 24, col, sh=.8) for a in (-1, 1)]; [box(c, 0, -50 - i * 92, w + 26, 20, shade(col, .1), sh=.5) for i in range(int((h - 60) / 92) + 1)]; c.restore()
def flame(c, x, y, s, t, k=0):
    a = math.sin(t * 11 + k * 2) * 16; q = 1 + .10 * math.sin(t * 14 + k); c.save(); c.translate(x, y); c.scale(s, s * q)
    for col, z in ((RED, 1), (FIRE, .74), (FIRE2, .44)): cut(c, [(-90 * z, 0), (-104 * z, -80 * z), (-58 * z, -130 * z), (-60 * z + a * .5, -206 * z), (-10 * z, -160 * z), (14 * z + a, -300 * z), (48 * z, -170 * z), (84 * z + a * .4, -196 * z), (100 * z, -84 * z), (84 * z, 0)], col, sh=.7 * z, sd=int(z * 10))
    c.restore()
def tent(c, x, y, s, fall=0.0, burn=0.0, t=0):
    """The big top, striped. fall: it folds up and goes down."""
    c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.transform(cairo.Matrix(1, 0, .30 * fall, 1 - .72 * fall, 0, 0)); n = 10
    for i in range(n): a, b = -400 + 800 * i / n, -400 + 800 * (i + 1) / n; cut(c, [(a, 0), (a * .97, -250), (b * .97, -250), (b, 0)], (RED, CREAM)[i % 2], sh=.5 if i in (0, n - 1) else 0, jit=0, sd=i)
    cut(c, [(-80, 0), (-20, -190), (20, -190), (80, 0)], BROWN, sh=0, sd=3)
    for i in range(n): a, b = -430 + 860 * i / n, -430 + 860 * (i + 1) / n; cut(c, [(a, -240), (0, -560), (b, -240), ((a + b) / 2, -196)], (CREAM, RED)[i % 2], sh=.4 if i in (0, n - 1) else 0, jit=0, sd=i + 20)
    strip(c, 0, -540, 0, -680, 14, BROWN, sh=.5); cut(c, [(6, -680), (130, -650 + 10 * math.sin(t * 8)), (6, -610)], MUST, sh=.6, sd=4); c.restore()
    if burn: [flame(c, fx, fy * (1 - .70 * fall), .62 * burn * z, t, i) for i, (fx, fy, z) in enumerate(((-300, -240, 1), (-150, -360, 1.1), (20, -500, 1.2), (180, -340, 1), (320, -230, .9), (-60, -200, 1), (240, -90, .9), (-330, -40, .8)))]
    c.restore()
def wagon(c, x, y, s, rot=0, col=PLUMC, word='CIRCUS'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, 0, -170, 420, 210, col, sh=1); box(c, 0, -286, 470, 36, MUST, sh=.7); box(c, 0, -170, 370, 130, CREAM, sh=.2); ink(c, word, 0, -126, 118, RED); [(disc(c, a, -36, 62, WOOD, 16, sh=.7), disc(c, a, -36, 42, shade(LAWN, .3), 14, sh=0), [strip(c, a, -36, a + 52 * math.cos(j * 1.05), -36 + 52 * math.sin(j * 1.05), 10, WOOD, sh=0) for j in range(6)], pin(c, a, -36, 10)) for a in (-140, 140)]; c.restore()
def green(c, t=0, g=1230, sky=SKY, lake=False):
    """The Fair Green by the lake."""
    sheet(c, sky, 'dots'); [cloud(c, (x + t * 16) % 1400 - 150, y, s) for x, y, s in ((230, 330, .7), (900, 470, .5))]
    if lake: slab(c, -60, g - 210, W + 60, H, LAKE, sh=.5, tex='lines')
    ridge(c, g - 70, LAWN2, 16, 420, 1, sd=4); ridge(c, g, LAWN, 12, 520, 2, sd=6, tex='dots')
def street(c, t=0):
    sheet(c, NIGHT, 'dots'); disc(c, 860, 330, 84, CREAM, 18, sh=.8); r = random.Random(4); [dot(c, r.uniform(70, 1010), r.uniform(120, 620), r.uniform(2, 5), CREAM, .8) for _ in range(28)]
    for i, (x, w, h, col) in enumerate(((120, 280, 560, '5A5478'), (960, 280, 620, '4E4A6E'))): slab(c, x - w / 2, 1180 - h, x + w / 2, 1200, rgb(col), sh=.8, sd=i); [box(c, x + a, 1180 - h + 110 + 150 * b, 62, 86, FIRE2 if (a > 0) == (b % 2 == 0) else rgb('38365A'), sh=.1) for a in (-60, 60) for b in range(3)]
    ridge(c, 1190, rgb('6B6785'), 5, 500, 1, sd=6)
def badhouse(c, t, k=1):
    slab(c, 270, 560, 810, 1200, rgb('8C4152'), sh=1.3, sd=2, tex='grid'); cut(c, [(230, 580), (300, 440), (780, 440), (850, 580)], rgb('43304F'), sh=1, sd=3); [(box(c, x, y, 110, 140, FIRE2, sh=.3), cut(c, [(x - 55, y - 70), (x, y - 70), (x - 45, y + 70), (x - 55, y + 70)], RED, sh=.2, sd=1), cut(c, [(x + 55, y - 70), (x, y - 70), (x + 45, y + 70), (x + 55, y + 70)], RED, sh=.2, sd=2)) for x in (390, 690) for y in (700,)]; slab(c, 460, 890, 620, 1200, FIRE2, sh=.2, sd=5); slab(c, 440, 880, 472, 1200, BROWN, sh=.4, sd=6); disc(c, 540, 830, 46 + 3 * math.sin(t * 6), RED, 14, sh=.8); disc(c, 540, 830, 24, FIRE2, 10, sh=0)
def cloudfight(c, x, y, s, t):
    [disc(c, x + math.cos(i * .9 + t * 3) * 190 * s, y + math.sin(i * .9 + t * 3) * 140 * s, (120 + 24 * math.sin(t * 9 + i * 2)) * s, shade(CREAM, .05 * (i % 3)), 11, sh=.7) for i in range(7)]; disc(c, x, y, 190 * s, CREAM, 14, sh=.3)
    for i in range(5): a = i * 1.256 + t * 5; cut(c, [(x + math.cos(a + j * .628) * (250 if j % 2 else 236) * s * .3 + math.cos(a) * 240 * s, y + math.sin(a + j * .628) * (110 if j % 2 else 50) * s * .7 + math.sin(a) * 190 * s) for j in range(10)], (MUST, RED)[i % 2], sh=.5, sd=i)
def height(c):
    """The wall of the identity parade."""
    sheet(c, WALL); [(line(c, [(-10, y), (W + 10, y)], 5, GREY, .8), ink(c, s, 84, y - 14, 58, GREY, 'l')) for y, s in ((420, '7 FT'), (640, '6 FT'), (860, '5 FT'), (1080, '4 FT'))]; slab(c, -60, 1500, W + 60, H + 60, WOOD, sh=1, sd=3, tex='lines')
def accused(c, x, y, s, n):
    """Not all of the seventeen wore a helmet."""
    if n % 3: fireman(c, x, y, s, n, n=n, brow=.4)
    else: doll(c, x, y, s, skin=SKINS[n % 2], coat=(WOOD, PLUMC, LAWN2)[n // 3 % 3], legs=BROWN, hair='short', haircol=INKY, hat='flat', hatcol=LEATH, brow=.4, beard=n % 2 == 0)
def card(c, x, y, n, s=1.0, rot=0, col=NAVY): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, 0, 0, 190, 130, CREAM, sh=.9); ink(c, str(n), 0, 42, 118, col); c.restore()
# ---------- the shots ----------
def s_fire(c, t, u, d):
    """The odd thing first: the men in the helmets are the ones who light it."""
    green(c, t, 1200, DUSK); k = clamp((t - .3) / .9); tent(c, 540, 1160, 1.08, 0, max(.35, k), t); cop(c, 940, 1190, 330, 0, look=(1, -.6)); [cloud(c, 540 + (i - 1) * 170 + 30 * math.sin(t + i), 330 - 50 * i, .7, rgb('8B7F86'), .7) for i in range(3)]
    for i, x in enumerate((170, 500, 800)):
        a = 120 + 12 * math.sin(t * 9 + i); h = fireman(c, x, 1440 + 30 * (i % 2), 560, i, look=(.2, -.7), mouth='grin' if i != 1 else 'flat', brow=.7, armR=(a, 24), armL=(20, 20)); hx, hy = h[1]; strip(c, hx, hy + 60, hx + 6, hy - 110, 20, WOOD, sh=.6); flame(c, hx + 6, hy - 90, .34, t, i)
def s_clowns(c, t, u, d):
    sheet(c, PINK, 'dots'); [cut(c, [(540, 900), (540 + math.cos(a) * 1500, 900 + math.sin(a) * 1500), (540 + math.cos(a + .17) * 1500, 900 + math.sin(a + .17) * 1500)], shade(PINK, -.16), sh=0, edge=0) for a in [i * math.pi / 9 + t * .2 for i in range(18)]]; ridge(c, 1390, PLUMC, 6, 500, 1, sd=4)
    clown(c, 230, 1410, 760, 1, look=(.5, 0), armL=(110, 80), armR=(110, 80)); clown(c, 850, 1410, 760, 2, look=(-.5, 0), armL=(110, 80), armR=(110, 80)); clown(c, 540, 1500 - 24 * abs(math.sin(t * 8)), 1000, 0, armL=(130, 50), armR=(130, 50)); label(c, 'WINNERS', 540, 380, 170, MUST, BROWN, -.03, sh=1.4) if t > .5 else None
def s_police(c, t, u, d): green(c, t, 1200, DUSK); tent(c, 560, 1120, .62, 0, 1, t); [cop(c, x, 1480, 860, i, look=((-1, -.4), (0, -1), (1, -.4))[i], mouth='flat', armL=(16, 0), armR=(16, 0)) for i, x in enumerate((210, 540, 870))]
def s_nobody(c, t, u, d): k = out_back(clamp((t - .1) / .2), 2); green(c, t, 1200, DUSK); tent(c, 560, 1120, .62, 0, 1, t); [cop(c, x, 1480, 860, i, hatdy=lerp(0, 92, k), look=(0, 0), armL=(lerp(16, 150, k), lerp(0, 26, k)), armR=(lerp(16, 150, k), lerp(0, 26, k))) for i, x in enumerate((210, 540, 870))]; label(c, 'SAW NOBODY', 540, 390, 160, CREAM, COP, -.02, sh=1.4) if t > .3 else None
def s_house(c, t, u, d):
    street(c, t); badhouse(c, t); [clown(c, lerp(-150 - 230 * i, 420 - 190 * i, ease(clamp(u * 1.25))), 1390 + 20 * (i % 2) - 12 * abs(math.sin(t * 8 + i)), 600, i, look=(1, -.3), walk=.7 * math.sin(t * 8 + i), armR=(60, 60)) for i in (2, 1, 0)]; label(c, 'TORONTO, JULY 12', 540, 330, 104, CREAM, NAVY, -.02, sh=1.1)
def s_company(c, t, u, d):
    street(c, t); badhouse(c, t); clown(c, 540, 1200, 400, 0, look=(.8, 0)); k = ease(clamp(u * 1.4)); [fireman(c, lerp(1250 + 220 * i, 700 + 230 * i, k), 1400 - 10 * abs(math.sin(t * 9 + i)), 640, i, look=(-1, 0), walk=.6 * math.sin(t * 9 + i), brow=.6, armL=(50, 80), armR=(40, 90)) for i in (1, 0)]; ladder(c, lerp(1100, 480, k), 1080, 620, 110, math.pi / 2)
def s_hat(c, t, u, d):
    tt = t + T('s_hat'); street(c, t); slab(c, -60, 1180, W + 60, 2000, rgb('8C5A3A'), sh=.8, sd=3, tex='lines'); cloudfight(c, 540, 940, 1.25, t); q = (t * 1.1) % 1.0; x = 540 + 300 * math.sin(t * 2.3); y = 680 - 110 * abs(math.sin(t * 3))
    if tt > night.at(23) - .2: c.save(); c.translate(x, y); c.rotate(t * 5); cut(c, [(-100, 40), (0, -160), (100, 40)], MINT, sh=1, sd=2); disc(c, 0, -160, 34, RED, 10, sh=.5); c.restore()
    cop(c, 930, 1400, 480, 1, look=(1, -.3)); label(c, 'A HAT?', 330, 330, 130, CREAM, RED, -.05, sh=1.2) if tt > night.at(23) - .1 else None
def s_queue(c, t, u, d):
    street(c, t); badhouse(c, t); fireman(c, 730, 1400, 660, 0, look=(-1, 0), brow=1, mouth='o'); fireman(c, 930, 1420, 660, 1, look=(-1, 0), brow=1); clown(c, lerp(80, 440, out_back(clamp(t / .35), 1.3)), 1420, 700, 1, lean=.10, look=(1, 0), armR=(80, 0), armL=(80, 0)); label(c, 'QUEUE HERE', 700, 380, 110, MUST, BROWN, .03, sh=1.2); arrow(c, 700, 500, 150, 80, MUST, math.pi / 2)
def s_who(c, t, u, d):
    sheet(c, COP2, 'grid'); box(c, 540, 760, 860, 720, rgb('2F5546'), sh=1.6, rot=-.012); box(c, 540, 410, 900, 40, WOOD, sh=.8); ink(c, 'STARTED BY', 540, 640, 130, CREAM); ink(c, '?', 540 + 8 * math.sin(t * 9), 860, 210, MUST); ink(c, 'FINISHED BY', 540, 1040, 130, CREAM) if t > 1.2 else None
def s_finish(c, t, u, d):
    tt = t + T('s_finish'); street(c, t); slab(c, -60, 1180, W + 60, 2000, rgb('8C5A3A'), sh=.8, sd=3, tex='lines'); [(fireman(c, x, 1610, 640, i, lean=l + .04 * math.sin(t * 3 + i), look=(math.sin(t * 5 + i), math.cos(t * 5)), mouth='o', brow=-1, armL=(12, 0), armR=(12, 0), helmet=i == 0), box(c, x + (8 if i == 0 else -8), 1610 - 556, 104, 26, WHITE, .2, sh=.4)) for i, (x, l) in enumerate(((190, .10), (890, -.10)))]
    [cut(c, [(x + math.cos(t * 4 + j * 1.57) * 100 + 22 * math.cos(-1.57 + i * .628) * (1 if i % 2 == 0 else .45), 950 + math.sin(t * 4 + j * 1.57) * 26 + 22 * math.sin(-1.57 + i * .628) * (1 if i % 2 == 0 else .45)) for i in range(10)], MUST, sh=.4, jit=.5, sd=j) for x in (200, 880) for j in range(4)]
    k = out_back(clamp((tt - won.at(10) + .15) / .25), 1.6); clown(c, 540, 1430 - 60 * max(0, k), 900, 0, armL=(lerp(20, 140, k), lerp(0, 40, k)), armR=(lerp(20, 140, k), lerp(0, 40, k)), mood='grin' if k > .5 else 'flat'); label(c, 'CLOWNS 1, FIREMEN 0', 540, 400, 104, CREAM, RED, -.02, sh=1.3) if k > .5 else None
def s_march(c, t, u, d):
    tt = t + T('s_march'); green(c, t, 1130); tent(c, 700, 1090, .60, 0, 0, t); wagon(c, 220, 1110, .55); label(c, 'JULY 13', 540, 300, 130, CREAM, RED, .02, sh=1.1)
    for i in range(4):
        x = -330 + 290 * i + 330 * u; y = 1450 + 26 * (i % 2) - 14 * abs(math.sin(t * 9 + i)); h = fireman(c, x, y, 720, i, look=(1, 0), walk=.7 * math.sin(t * 9 + i), brow=1, armR=(70, 88), armL=(14, 0)); hx, hy = h[1]
        if i % 2: axe(c, hx, hy - 60, .82, .08, False) if tt > next_.at(6) else None
        else: pike(c, hx, hy + 260, hy - 330)
def s_notout(c, t, u, d):
    sheet(c, MINT, 'dots'); slab(c, -60, 1250, W + 60, H + 60, WOOD, sh=1.1, sd=3, tex='lines'); c.save(); c.translate(320, 1250); cut(c, [(-150, 0), (-110, -270), (110, -270), (150, 0)], GREY, sh=1.2, sd=2); [box(c, 0, y, w, 22, shade(GREY, .25), sh=.2) for y, w in ((-60, 290), (-210, 236))]; c.restore(); ink(c, 'WATER', 320, 1140, 84, CREAM)
    pts = [(450 + 27 * i + 34 * math.sin(i * .9), 1215 - 130 * abs(math.sin(i * .55)) * (i < 12) - i * 4) for i in range(17)]; line(c, [(a + 8, b + 12) for a, b in pts], 50, BROWN, .3); line(c, pts, 48, rgb('B58A54')); line(c, pts, 6, shade(rgb('B58A54'), .25), dash=[18, 16]); x, y = pts[-1]; strip(c, x - 10, y, x - 60, y - 170, 46, MUST, 30, sh=.8)
    k = clamp((t - .25) / .22); label(c, 'DAY OFF', 540, 640, 205 * max(.06, out_back(k, 2)), CREAM, RED, -.05, sh=1.5, pins=True) if k > 0 else None
def s_wagons(c, t, u, d):
    k = clamp((t - .25) / .45) ** 2; b = .08 * math.sin(clamp((t - .7) / .3) * 9) * (t > .7); green(c, t, 1150, DUSK); tent(c, 260, 1100, .5, 0, 0, t); cop(c, 640, 1170, 400, 2, look=(1, -.8)); c.save(); c.translate(520, 1370); c.rotate(-(1.62 * k - b)); wagon(c, 200, 0, 1.15); c.restore(); [fireman(c, x, 1440, 640, i, lean=-.22 * (1 - k) , look=(-1, 0), brow=1, armL=(96, 10), armR=(60, 20)) for i, x in enumerate((790, 940))]
    if t > .7: [disc(c, 240 + a * (120 + 300 * (t - .7)), 1370 - 60 * (t - .7), max(6, 70 - 90 * (t - .7)), CREAM, 10, sh=.4) for a in (-1, -.3, .4, 1.1)]
def s_top(c, t, u, d):
    tt = t + T('s_top'); k = ease(clamp((tt - riot.at(6) + .2) / .7)); b = clamp((tt - riot.at(9) + .25) / .4); green(c, t, 1220, DUSK); tent(c, 540, 1230, 1.12, k, b, t); [cloud(c, 540 + (i - 1) * 190, 560 - 70 * i - 60 * t, .8, rgb('8B7F86'), .7) for i in range(3)] if b > .5 else None; [fireman(c, x, 1480, 560, i, look=(l, -.5), brow=.8, armL=(100, 20), armR=(100, 20)) for i, (x, l) in enumerate(((150, 1), (930, -1)))]; line(c, [(200, 1130), (lerp(400, 330, k), lerp(720, 1050, k))], 9, BROWN); line(c, [(880, 1130), (lerp(680, 760, k), lerp(720, 1050, k))], 9, BROWN)
def s_lake(c, t, u, d):
    tt = t + T('s_lake'); sheet(c, DUSK, 'dots'); slab(c, -60, 760, W + 60, H, LAKE, sh=.6, tex='lines'); cut(c, [(-60, 1010), (330, 1030), (470, 1120), (520, 1320), (430, 1560), (300, 2000), (-60, 2000)], LAWN, sh=1, sd=3, tex='dots'); cop(c, 150, 1130, 400, 1, look=(-1, -.6)); a = riot.at(15) - T('s_lake')
    for i in range(4):
        q = t - a * .35 - .42 * i + .85; x0 = 120 + 270 * q * 1.5
        if q < 0: continue
        if x0 < 470: clown(c, x0, 1390 + 14 * (i % 2) - 20 * abs(math.sin(t * 11 + i)), 560, i, look=(1, 0), mood='o', walk=math.sin(t * 11 + i), armL=(140, 20), armR=(140, 20))
        else:
            z = clamp((x0 - 470) / 170); x = 470 + (140 + 105 * i) * z; y = 1390 - 330 * math.sin(z * math.pi * .95) + 90 * z
            if z < 1: clown(c, x, y, 540, i, lean=.9 * z, mood='gasp', armL=(150, 10), armR=(150, 10))
            else: c.save(); c.rectangle(0, 0, W, 1300 - 90 * (i % 2)); c.clip(); clown(c, x, 1690 - 90 * (i % 2) + 12 * math.sin(t * 4 + i), 560, i, mood='o', look=(0, -.6), armL=(130, 30), armR=(130, 30)); c.restore(); disc(c, x, 1302 - 90 * (i % 2), 150, WHITE, 16, ry=26, sh=.4)
def s_mayor(c, t, u, d):
    """He gets hold of the axe, and it changes hands."""
    tt = t + T('s_mayor'); k = ease(clamp((tt - riot.at(23) + .1) / .55)); green(c, t, 1150, DUSK); tent(c, 200, 1090, .42, 1, 1, t); j = 5 * math.sin(t * 30) * (0 < k < 1); fireman(c, 840, 1500, 880, 0, look=(-1, -.2), brow=1, mouth='grin' if k < .3 else 'o', armL=(lerp(140, 120, k), 20), armR=(20, 0), lean=.05 * k); mayor(c, 360, 1500, 900, look=(1, -.2), brow=1, mouth='flat', armR=(lerp(60, 132, clamp(k * 3)), 20), armL=(16, 0)); axe(c, lerp(655, 560, k) + j, lerp(860, 800, k), 1.1, lerp(.25, -.15, k), True); label(c, 'THE MAYOR', 380, 380, 130, CREAM, BROWN, -.03, sh=1.1)
def s_phew(c, t, u, d):
    tt = t + T('s_phew'); green(c, t, 1150, DUSK); axe(c, 880, 590 + 20 * math.sin(t * 5), 1.6, -.7 + .06 * math.sin(t * 9), True); clown(c, 420, 1560, 1100, 0, look=(1, -.6), mood='gasp', armL=(20, 0), armR=(30, 110)); cop(c, 930, 1400, 470, 0, look=(1, -.6), mouth='smile')
def s_seventeen(c, t, u, d):
    height(c); n = 0
    for r in range(3):
        for q in range((6, 6, 5)[r]):
            a = .05 * n; k = clamp((t - a) / .14); n += 1
            if k > 0: x = 165 + 150 * q + 70 * (r == 2) ; y = 800 + 270 * r; accused(c, x, lerp(y + 60, y, out_back(k, 2)), 300, n); card(c, x, y - 128, n, .36)
    label(c, '17 ACCUSED', 540, 370, 140, NAVY, CREAM, -.02, sh=1.3) if t > .4 else None
def s_ask(c, t, u, d):
    """The bench, two constables, and the mark of the channel."""
    sheet(c, rgb('6B4A33'), 'lines'); [cop(c, x, 1560, 960, i, look=(math.sin(t * 3 + i * 2), -.7), mouth='flat', brow=-.5) for i, x in enumerate((270, 810))]; slab(c, -60, 1180, W + 60, 1560, WOOD, sh=1.4, sd=3, tex='lines'); slab(c, -60, 1160, W + 60, 1200, shade(WOOD, -.2), sh=.8, sd=4); hourglass(c, 540, 1040, .85, .1 + .8 * u, sand=PINK); label(c, 'WHO WAS IT?', 540, 330, 160, CREAM, RED, .02, sh=1.4) if t + T('s_ask') > court.at(8) - .1 else None
def s_axeman(c, t, u, d):
    tt = t + T('s_axeman'); height(c); h = fireman(c, 430, 1660, 1180, 2, n=2, look=(math.sin(t * 2), 0), mouth='smile', armR=(70, 86), armL=(20, 100)); axe(c, h[1][0], h[1][1] - 40, 1.6, .05); card(c, 400, 1130, 2, 1.2, -.03); say_no(c, tt, court.at(16))
def say_no(c, tt, a):
    k = clamp((tt - a + .06) / .2)
    if k > 0: label(c, 'NO IDEA', 540, 360, 170 * max(.06, out_back(k, 2)), COP, CREAM, -.04, sh=1.5)
def s_ladderman(c, t, u, d):
    tt = t + T('s_ladderman'); height(c); ladder(c, 800, 1510, 1180, 190, .05); h = fireman(c, 460, 1660, 1180, 7, n=7, look=(-.6 * math.sin(t * 2), 0), mouth='smile', armR=(86, 20), armL=(20, 100)); card(c, 430, 1130, 7, 1.2, .03); say_no(c, tt, court.at(25))
def s_ladder(c, t, u, d):
    """A ladder in an identity parade, with a number."""
    height(c); ladder(c, 540, 1520, 1130, 230, .02 * math.sin(t * 2)); card(c, 540, 1010, 18, 1.5, -.02, RED)
def s_bro(c, t, u, d):
    tt = t + T('s_bro'); k = clamp((tt - lodge.at(11) + .15) / .3); sheet(c, rgb('E9D3A4'), 'dots'); [cut(c, [(i * 180 - 90, 60), (i * 180 + 90, 60), (i * 180, 210 + 8 * math.sin(t * 4 + i))], (ORANGE, COP)[i % 2], sh=.7, sd=i) for i in range(7)]; ridge(c, 1430, WOOD, 4, 500, 1, sd=4); sw = .035 * math.sin(t * 4)
    P = ((180, 0), (420, 1), (660, 0), (900, 1))
    for i, (x, f_) in enumerate(P): (fireman if f_ else cop)(c, x, 1480, 800, i, lean=sw, look=(.6 if i < 2 else -.6, 0), mouth='smile', armL=(92, 6), armR=(92, 6))
    if k > 0:
        for i, (x, f_) in enumerate(P): c.save(); c.translate(x, 1480); c.rotate(sw); q = clamp(k * 1.6 - .15 * i); y1 = lerp(-520, -262, q); strip(c, -78, -524, lerp(-78, 84, q), y1, 34, ORANGE, sh=.5); c.restore()
        label(c, 'SAME BROTHERHOOD', 540, 400, 112, ORANGE, BROWN, -.02, sh=1.3) if k > .6 else None
def s_count(c, t, u, d):
    tt = t + T('s_count'); sheet(c, NAVY, 'grid'); [accused(c, 150 + 130 * (i % 7) + (260 if i > 13 else 0), 800 + 265 * (i // 7), 250, i + 1) for i in range(17)]; one = tt > lodge.at(18) - .1
    if one: c.save(); c.set_source_rgba(*NAVY, .82); c.paint(); c.restore(); fireman(c, 540, 1390, 760, 5, n=5, look=(0, .2), mouth='o', brow=-1)
    label(c, '1 CONVICTED' if one else '17 CHARGED', 540, 370, 160, RED if one else CREAM, CREAM if one else NAVY, -.02, sh=1.4)
def s_scandal(c, t, u, d):
    sheet(c, rgb('B9A68A'), 'dots')
    for i, (y, s) in enumerate((('JUNE 1855', "FIREMEN'S RIOT"), ('JULY 1855', 'CIRCUS RIOT'), ('MARCH 1858', 'ANOTHER RIOT'), ('OCTOBER 1858', 'PRISONER LET GO'))):
        k = clamp((t - .30 * i) / .18)
        if k > 0: c.save(); c.translate(540 + (i % 2 * 50 - 25), 420 + 262 * i); c.rotate((-.05, .04, -.03, .05)[i] + .5 * (1 - k)); c.scale(2 - k, 2 - k); box(c, 0, 0, 800, 270, (WHITE, CREAM)[i % 2], sh=1.4); ink(c, y, -365, -45, 66, GREY, 'l'); ink(c, 'POLICE NEWS', 365, -45, 66, NAVY, 'r'); line(c, [(-365, -26), (365, -26)], 6, NAVY); ink(c, s, 0, 96, 112, RED); c.restore()
def s_sacked(c, t, u, d):
    """The trapdoor of the paper theater."""
    tt = t + T('s_sacked'); a = sack.at(10) - T('s_sacked'); sheet(c, rgb('7E8FA8'), 'dots'); q = t - a; r = clamp(q / .15)
    for i, x in enumerate((190, 420, 660, 890)): z = max(0, q - .07 * i - .08); y = 1180 + 2300 * z * z; (cop(c, x, y, 620, i, look=(0, .8 if z else 0), mouth='gasp' if z else 'flat', armL=(150 if z else 14, 10), armR=(150 if z else 14, 10)) if y < 2500 else None)
    cut(c, [(-60, 1180), (60, 1180), (60, 2000), (-60, 2000)], WOOD, sh=.4, sd=1); slab(c, 60, 1180, 1020, 2000, INKY, sh=0, sd=2) if False else None
    for s in (-1, 1): c.save(); c.translate(540 + s * 500, 1185); c.rotate(-s * 1.45 * out_back(r, 1.2) if r else 0); slab(c, *((0, 0, 500, 40) if s < 0 else (-500, 0, 0, 40)), WOOD, sh=1.1, sd=4); c.restore()
    slab(c, -60, 1300, W + 60, H + 60, shade(WOOD, .2), sh=1.3, sd=5, tex='lines'); label(c, 'EVERYONE', 540, 400, 190, RED, CREAM, -.03, sh=1.5) if q > .1 else None
def s_new(c, t, u, d):
    tt = t + T('s_new'); k = clamp((tt - sack.at(20) + .1) / .3); sheet(c, MINT, 'dots'); c.save(); c.translate(540, 760); box(c, 0, 20, 640, 700, WHITE, sh=1.6); box(c, 0, -290, 640, 130, RED, sh=.4); ink(c, 'FEBRUARY 1859', 0, -258, 92, CREAM); ink(c, '9', 0, 300, 500, NAVY)
    if k < 1: c.save(); c.translate(0, -225); c.rotate(.9 * k); c.translate(0, 900 * k * k); box(c, 0, 295, 640, 600, WHITE, sh=1); ink(c, '8', 0, 525, 500, NAVY); c.restore()
    c.restore()
def grid(c, t, n, marks=0):
    for i in range(51):
        if i < n:
            q, r = i % 9, i // 9; x, y = 156 + 96 * q + (3 * 48 if r == 5 else 0), 470 + 150 * r; o = i * 7 % 51 < 24; hot = marks and o; (box(c, x, y, 90, 140, MUST, sh=.2) if hot else None); q_ = .036; face(c, x, y + 26, 33, SKINS[(4, 0, 1)[i % 3]], hair='short', haircol=(BROWN, INKY)[i % 2], cheeks=False); cut(c, [(x - 25, y), (x - 27, y - 48), (x + 27, y - 48), (x + 25, y)], INKY, sh=.3, sd=3); box(c, x, y, 74, 8, INKY, sh=.2)
            if hot: cut(c, [(x - 24, y + 36), (x - 18, y + 48), (x, y + 43), (x + 18, y + 48), (x + 24, y + 36), (x, y + 36)], INKY, sh=.2, sd=5, jit=.6)
def s_fifty(c, t, u, d):
    tt = t + T('s_fifty'); sheet(c, rgb('A8C4CC'), 'dots'); m = tt > end.at(3) - .05; grid(c, t, int(clamp(t / .8) * 51) + 1, m); label(c, '24 OLD ONES' if m else '51 NEW ONES', 540, 300, 130, MUST if m else CREAM, BROWN if m else NAVY, -.02, sh=1.3)
def s_tash(c, t, u, d):
    """Same man, new moustache. It does not stay on."""
    tt = t + T('s_tash'); height(c); sl = ease(clamp((tt - end.at(14) + .1) / .5)); [cop(c, x, 1660, 1000, k, look=(lx, 0), fake=True, tashcol=col) for x, k, lx, col in ((170, 1, .6, rgb('B5672E')), (910, 2, -.6, INKY))]; cop(c, 540, 1760, 1240, 0, fake=True, slip=sl, tashcol=INKY, look=(0, .9 * sl), mouth='o' if sl > .5 else 'smile', brow=-1 if sl > .5 else 0); label(c, 'NEVER SEEN HIM', 540, 330, 130, COP, CREAM, -.02, sh=1.3) if tt > end.at(12) - .1 else None
SHOTS = [(0, s_fire), (hook.at(9) - .08, s_clowns), (hook.at(14) - .08, s_police), (hook.at(18) - .08, s_nobody), (night.t0 - .06, s_house), (night.at(11) - .08, s_company), (night.at(16) - .08, s_hat), (night.at(25) - .08, s_queue), (won.t0 - .06, s_who), (won.at(5) - .02, s_finish), (next_.t0 - .06, s_march), (next_.at(12) - .08, s_notout),
         (riot.t0 - .06, s_wagons), (riot.at(3) - .08, s_top), (riot.at(10) - .08, s_lake), (riot.at(19) - .08, s_mayor), (riot.at(29) - .08, s_phew), (court.t0 - .06, s_seventeen), (court.at(6) - .08, s_ask), (court.at(11) - .08, s_axeman), (court.at(19) - .08, s_ladderman), (ladder_.t0 - .10, s_ladder), (lodge.t0 - .06, s_bro), (lodge.at(16) - .08, s_count), (sack.t0 - .06, s_scandal), (sack.at(7) - .08, s_sacked), (sack.at(15) - .10, s_new), (end.t0 - .06, s_fifty), (end.at(10) - .10, s_tash)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_house=(1, 0), s_who=(0, 1), s_march=(-1, 0), s_seventeen=(1, 0), s_ladderman=(1, 0), s_ladder=(1, 0), s_bro=(0, -1), s_fifty=(1, 0)), frame=dict(col=PINK, inner=CREAM, kind='flag', w=32))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd6.jpg', 8 if len(ids) * len(w) > 8 else 4, .24 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
