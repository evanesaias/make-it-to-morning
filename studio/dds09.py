"""Dusty Disasters DS09: the moon hoax of the New York Sun, 1835. The moon is a boarding house with rooms to let; every day the paper moves a new tenant in, and in the end somebody looks at the lease.
The moon has windows and a front door and never a face. python3 dds09.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .24), ('tue', G, .22), ('wed', G, .24), ('thu', G, .22), ('fri', G, .24), ('best', G, .22), ('mon', G, .26), ('made', G, .06), ('pity', .10, .36), ('end', G, .80)]
L, TOTAL = timeline('dds09', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, tue, wed, thu, fri, best, mon, made, pity, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
PLUM, PLUM2, PLUM3, MOON, MOON2, MOON3, SAPH, SAPH2, COPPER, COPPER2, GOAT, GOAT2, BISON, BISON2, BEAV, BEAV2, NEWS, GAS, BRICK, BRICK2, LEAF, SEA, GREY, WOOD, WOOD2, RED, TAN, ROSE, COAL = [rgb(x) for x in ('2E2347', '463765', '6A578C', 'F4E6BC', 'DCC68E', 'BFA66C', '2F62B0', '7FA8DC', 'C8743A', '8E4A22', '8AA0CC', '6177AA', '7A5232', '503420', 'A06A3E', '6E4526', 'F1E8D2', 'F7C65B', 'A9543C', '7F3B2B', '6F9160', '5F9EA8', '8D8A96', 'A8713F', '77492A', 'C23B31', 'D9B27C', 'D98A8A', '2A2430')]
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
_new = [None]
def dot(c, *a, **k): c.new_path(); K.dot(c, *a, **k)
# ---------- sky and moon ----------
def sky(c, t, col=PLUM, n=26, seed=4):
    sheet(c, col, 'dots'); r = random.Random(seed)
    for i in range(n):
        x, y, s = r.uniform(40, W - 40), r.uniform(60, 1500), r.uniform(6, 15) * (1 + .25 * math.sin(t * 3 + i)); cut(c, [(x, y - s * 1.6), (x + s * .4, y - s * .4), (x + s * 1.6, y), (x + s * .4, y + s * .4), (x, y + s * 1.6), (x - s * .4, y + s * .4), (x - s * 1.6, y), (x - s * .4, y - s * .4)], (CREAM, GAS)[i % 2], sh=.4, jit=.4, sd=i)
def craters(c, r, seed=2, n=9):
    q = random.Random(seed)
    for i in range(n): a, d, s = q.uniform(0, 6.28), q.uniform(.25, .86) * r, q.uniform(.04, .09) * r; disc(c, math.cos(a) * d, math.sin(a) * d, s, MOON2, 13, ry=s * .8, sh=0, sd=i); disc(c, math.cos(a) * d + s * .15, math.sin(a) * d + s * .15, s * .7, MOON3, 11, ry=s * .5, sh=0, sd=i + 9)
def window(c, x, y, w, h, lit, who=None, t=0, blind=0):
    slab(c, x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12, WOOD2, sh=.7, sd=2); slab(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, GAS if lit else PLUM2, sh=0, sd=3)
    if who and lit:
        c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); who(c, x, y + h / 2, h / 170, t); c.restore()
    if not lit or not who: line(c, [(x, y - h / 2), (x, y + h / 2)], 7, WOOD2); line(c, [(x - w / 2, y), (x + w / 2, y)], 7, WOOD2)
    if blind: slab(c, x - w / 2, y - h / 2, x + w / 2, y - h / 2 + h * blind, ROSE, sh=.4, sd=4)
    slab(c, x - w / 2 - 24, y + h / 2 + 8, x + w / 2 + 24, y + h / 2 + 28, WOOD, sh=.6, sd=5)
WIN = [(-190, -150), (15, -205), (215, -130), (235, 80)]      # four rooms, off to the sides so that it can never be a face
def house(c, x, y, r, t, n=0, sign='ROOMS TO LET', door=0, rot=0):
    """The moon as a boarding house. n: how many rooms are taken."""
    c.save(); c.translate(x, y); c.rotate(rot); s = r / 400; disc(c, 0, 0, r * 1.09, shade(MOON, -.4), 40, sh=0, sd=8); c.scale(s, s); disc(c, 0, 0, 400, MOON, 44, sh=1.6, sd=7); craters(c, 400); T_ = (w_bison, w_goat, w_beaver, w_bat)
    for i, (a, b) in enumerate(WIN): window(c, a, b, 122, 140, i < n, T_[i], t + i)
    slab(c, -150, 60, 20, 330, WOOD2, sh=.8, sd=9); slab(c, -132, 78, 2, 330, SAPH if not door else COAL, sh=.1, sd=10); (dot(c, -18, 214, 10, GAS) if not door else None); cut(c, [(-180, 60), (-65, -14), (50, 60)], WOOD, sh=.8, sd=11); [slab(c, -170 - 18 * i, 326 + 22 * i, 40 + 18 * i, 352 + 22 * i, shade(MOON3, .1 * i), sh=.7, sd=12 + i) for i in range(2)]
    if sign: c.save(); c.translate(125, 255); c.rotate(.05 * math.sin(t * 2.2)); label(c, sign, 0, 0, 58, CREAM, RED, -.03, 18); c.restore()
    c.restore()
def ground(c, y=1180, col=MOON, t=0): ridge(c, y, col, 14, 620, 1, sd=3, sh=1.4); [disc(c, x, y + b, s, shade(col, .13), 14, ry=s * .34, sh=0, sd=i) for i, (x, b, s) in enumerate(((160, 120, 90), (820, 90, 70), (560, 230, 120), (960, 250, 80), (250, 330, 110)))]
def porch(c, t, door=1, lx=250):
    """The front of the house, close: a wall of moon, the door, the bell."""
    sheet(c, MOON, 'dots'); [disc(c, x, y, s, MOON2, 15, ry=s * .8, sh=0, sd=i) for i, (x, y, s) in enumerate(((930, 300, 90), (980, 960, 60), (80, 1010, 50), (560, 250, 44)))]; slab(c, lx - 190, 420, lx + 190, 1290, WOOD2, sh=1.2, sd=3); slab(c, lx - 156, 456, lx + 156, 1290, COAL if door else SAPH, sh=.1, sd=4)
    if door: cut(c, [(lx - 156, 456), (lx - 60, 500), (lx - 60, 1330), (lx - 156, 1290)], SAPH, sh=1, sd=5); dot(c, lx - 76, 900, 11, GAS)
    slab(c, -60, 1285, W + 60, 1340, MOON3, sh=1.2, sd=6); slab(c, -60, 1335, W + 60, H + 60, shade(MOON3, .15), sh=.6, sd=7)
def case(c, x, y, s, col=RED, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.arc(0, -62, 26, math.pi, 0); c.set_source_rgb(*COAL); c.set_line_width(10); c.stroke(); slab(c, -88, -60, 88, 60, col, sh=1, sd=2); [strip(c, a, -60, a, 60, 14, shade(col, .3), sh=.1) for a in (-50, 50)]; box(c, 0, -10, 40, 28, CREAM, -.1, sh=.2); c.restore()
def day(c, s, t, x=540, y=375, col=NAVY):
    k = popk(t, .04); label(c, s, x, y, 150 * k, CREAM, col, -.03, 34, 1.4, True) if k else None
# ---------- the tenants ----------
def bisonhead(c, x, y, s, t=0, look=0):
    c.save(); c.translate(x, y); c.scale(s, s); [cut(c, [(a * 74, -64), (a * 128, -84), (a * 138, -150), (a * 104, -118), (a * 60, -100)], CREAM, sh=.6, sd=3) for a in (-1, 1)]; cut(c, [(-110, -90), (-50, -140), (50, -140), (110, -90), (104, 30), (60, 110), (0, 190), (-60, 110), (-104, 30)], BISON2, sh=.9, sd=4, jit=5); cut(c, [(-56, -30), (56, -30), (62, 60), (34, 104), (-34, 104), (-62, 60)], BISON, sh=.4, sd=5); disc(c, 0, 72, 44, shade(BISON, -.25), 12, ry=28, sh=.2)
    for a in (-1, 1): dot(c, a * 46, -26, 15, WHITE); dot(c, a * 46 + 5 * look, -24, 8, INKY); dot(c, a * 17, 70, 7, BISON2); disc(c, a * 100, -44, 24, BISON2, 9, ry=14, sh=.4)
    c.restore()
def bison(c, x, y, s, t=0, look=0, flip=False, hat=True):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); b = 5 * math.sin(t * 5); [strip(c, a, -170, a + 6 * math.sin(t * 6 + i), -6, 44, BISON2, 30, sh=.5) for i, a in enumerate((-20, 60, 210, 280))]; cut(c, [(-90, -330 + b), (0, -420 + b), (110, -400 + b), (230, -320 + b), (330, -300 + b), (340, -170), (250, -130), (40, -110), (-80, -170)], BISON, sh=1.2, sd=3, jit=4); cut(c, [(-100, -330 + b), (-10, -430 + b), (90, -400 + b), (110, -230), (40, -110), (-70, -150)], BISON2, sh=.6, sd=4, jit=7); strip(c, 334, -280, 372, -170 + 14 * math.sin(t * 4), 12, BISON2, sh=.5); bisonhead(c, -110, -250 + b, .92, t, look)
    if hat: c.save(); c.translate(-110, -390 + b); c.rotate(-.08); slab(c, -84, -16, 84, 8, NAVY, sh=.6, sd=5); cut(c, [(-54, -14), (-50, -86), (50, -86), (54, -14)], NAVY, sh=.6, sd=6); slab(c, -54, -36, 54, -16, RED, sh=0, sd=7); c.restore()
    c.restore()
def goathead(c, x, y, s, look=0, wink=False):
    c.save(); c.translate(x, y); c.scale(s, s); cut(c, [(-15, -96), (15, -96), (4, -262)], CREAM, sh=.8, sd=3); [line(c, [(-12 + 2.4 * i, -118 - 28 * i), (12 - 2.0 * i, -126 - 28 * i)], 4, MOON3) for i in range(4)]; [cut(c, [(a * 52, -60), (a * 130, -84), (a * 122, -40), (a * 60, -24)], GOAT2, sh=.6, sd=4) for a in (-1, 1)]; cut(c, [(-64, -92), (64, -92), (62, -10), (38, 86), (-38, 86), (-62, -10)], GOAT, sh=.9, sd=5); cut(c, [(-30, 82), (30, 82), (10, 170), (-6, 170)], WHITE, sh=.5, sd=6); disc(c, 0, 60, 32, shade(GOAT, -.3), 11, ry=22, sh=.1)
    for a in (-1, 1): (line(c, [(a * 34 - 12, -30), (a * 34 + 12, -30)], 6, INKY) if wink and a > 0 else (dot(c, a * 34, -30, 16, GAS), slab(c, a * 34 - 10 + 3 * look, -34, a * 34 + 10 + 3 * look, -26, INKY, sh=0, edge=0, jit=0))); dot(c, a * 12, 58, 5, GOAT2)
    c.restore()
def goat(c, x, y, s, t=0, look=0, **k):
    c.save(); c.translate(x, y); c.scale(s, s); b = 6 * math.sin(t * 5); [strip(c, a, -170, a + 4 * math.sin(t * 6 + i), -8, 30, GOAT2, 20, sh=.5) for i, a in enumerate((-30, 30, 170, 220))]; cut(c, [(-60, -290 + b), (60, -310 + b), (230, -290 + b), (262, -200), (220, -140), (0, -130), (-60, -180)], GOAT, sh=1.1, sd=3, jit=3); cut(c, [(-80, -400 + b), (10, -380 + b), (60, -240), (-60, -210)], GOAT, sh=.5, sd=4); cut(c, [(246, -290), (300, -330 + b), (280, -260)], GOAT2, sh=.6, sd=5); goathead(c, -50, -430 + b, .95, look, **k); c.restore()
def beaverhead(c, x, y, s, look=0, bow=False, mouth=0):
    c.save(); c.translate(x, y); c.scale(s, s); [disc(c, a * 74, -72, 28, BEAV2, 11, sh=.5) for a in (-1, 1)]; cut(c, [(-88, -60), (-44, -104), (44, -104), (88, -60), (100, 30), (60, 84), (-60, 84), (-100, 30)], BEAV, sh=.9, sd=3); disc(c, 0, 34, 54, shade(BEAV, -.28), 14, ry=38, sh=.2); cut(c, [(-22, 4), (22, 4), (0, 28)], COAL, sh=.2, sd=5); [slab(c, a * 11 - 10, 54, a * 11 + 10, 92 + mouth * 6, WHITE, sh=.2, jit=.6, sd=6) for a in (-1, 1)]
    for a in (-1, 1): dot(c, a * 40, -26, 17, WHITE); dot(c, a * 40 + 6 * look, -24, 10, INKY); [line(c, [(a * 50, 34 + 10 * i), (a * 112, 24 + 20 * i)], 3, BEAV2) for i in range(2)]
    if bow: [cut(c, [(0, -108), (b * 62, -146), (b * 62, -80)], RED, sh=.5, sd=7) for b in (-1, 1)]; disc(c, 0, -110, 14, shade(RED, .2), 9, sh=.2)
    c.restore()
def beaver(c, x, y, s, t=0, baby=True, look=0, rot=0, bow=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); b = 4 * math.sin(t * 5); c.save(); c.translate(120, -40); c.rotate(1.0 + .06 * math.sin(t * 6)); disc(c, 0, -90, 60, BEAV2, 16, ry=118, sh=.8); [line(c, [(-40, -150 + 40 * i), (40, -130 + 40 * i)], 4, shade(BEAV2, .3)) for i in range(4)]; c.restore(); [cut(c, [(a * 26 - 44, 0), (a * 40 - 30, -46), (a * 40 + 34, -46), (a * 26 + 52, 0)], COAL, sh=.5, sd=3 + a) for a in (-1, 1)]; cut(c, [(-96, -330 + b), (96, -330 + b), (142, -170), (118, -30), (-118, -30), (-142, -170)], BEAV, sh=1.1, sd=5, jit=4); disc(c, 0, -150, 84, shade(BEAV, -.3), 16, ry=112, sh=.2); beaverhead(c, 0, -400 + b, 1.05, look, bow)
    if baby: c.save(); c.translate(-14, -200 + b); c.rotate(.22 + .05 * math.sin(t * 3)); cut(c, [(-92, -44), (70, -52), (104, 10), (60, 62), (-70, 56)], CREAM, sh=.9, sd=6); beaverhead(c, 62, -14, .42, 0); c.restore()
    [(strip(c, a * 104, -296 + b, a * 126, -200, 44, BEAV2, sh=.6), strip(c, a * 126, -200, a * 46, -160 + b, 40, BEAV2, 34, sh=.8)) for a in (-1, 1)]; c.restore()
def wings(c, p, s=1.0):
    """Two wings of thin skin, from folded (0) to wide open (1). Drawn at the shoulders."""
    for a in (-1, 1):
        c.save(); c.scale(a, 1); c.rotate(lerp(1.05, -.10, p) if a > 0 else lerp(1.05, -.10, p)); q = lerp(.55, 1.0, p); cut(c, [(0, -10), (150 * q * s, -190 * s), (330 * q * s, -150 * s), (430 * q * s, 20 * s), (360 * q * s, 0), (330 * q * s, 120 * s), (240 * q * s, 50 * s), (190 * q * s, 170 * s), (110 * q * s, 80 * s), (30, 120 * s)], shade(COPPER, -.32), sh=1.1, sd=3); [line(c, [(10, 0), (150 * q * s, -190 * s), (x * q * s, y * s)], 7, COPPER2) for x, y in ((430, 20), (330, 120), (190, 170))]; c.restore()
def bat(c, x, y, s, t=0, p=1.0, k=0, look=(0, 0), mouth='smile', armL=(30, 40), armR=(30, 40), lean=0, legs=True, hair='curls', blink=False):
    """One of the bat people: a small person in short copper fur, with wings. s: height."""
    q = s / 1000; c.save(); c.translate(x, y); c.rotate(lean); c.save(); c.translate(0, -600 * q); wings(c, p, 1.55 * q * 1000 / 900); c.restore(); h = doll(c, 0, 0, s, skin=SKINS[(4, 1, 0)[k % 3]], coat=COPPER, legs=COPPER, stripe='salt', hair=hair, haircol=COPPER2, armL=armL, armR=armR, look=look, mouth=mouth, blink=blink, legless=not legs); c.restore(); return h
def w_bison(c, x, y, s, t): bisonhead(c, x, y - 78 * s, .52 * s, t, math.sin(t))
def w_goat(c, x, y, s, t): goathead(c, x, y - 48 * s, .48 * s, math.sin(t * .8))
def w_beaver(c, x, y, s, t): beaverhead(c, x, y - 52 * s, .66 * s, math.sin(t * 1.3), True)
def w_bat(c, x, y, s, t): c.save(); c.translate(x, y - 12 * s); wings(c, .5 + .3 * math.sin(t * 6), .22 * s); c.restore(); face(c, x, y - 66 * s, 50 * s, SKINS[4], hair='curls', haircol=COPPER2, mouth='smile')
# ---------- New York ----------
def city(c, y, t=0, col=PLUM3, n=9, seed=3):
    r = random.Random(seed); x = -40
    while x < W + 40:
        w, h = r.uniform(100, 170), r.uniform(130, 300); slab(c, x, y - h, x + w, y + 400, shade(col, r.uniform(0, .2)), sh=.9, sd=int(x)); (cut(c, [(x - 8, y - h), (x + w / 2, y - h - 60), (x + w + 8, y - h)], shade(col, .3), sh=.6, sd=int(x) + 1) if r.random() < .6 else slab(c, x + 20, y - h - 40, x + 44, y - h, BRICK2, sh=.5)); [slab(c, x + 22 + 48 * a, y - h + 36 + 62 * b, x + 46 + 48 * a, y - h + 70 + 62 * b, GAS if r.random() < .6 else PLUM, sh=0, jit=1) for a in range(int(w // 52)) for b in range(int(h // 72))]; x += w
def newspaper(c, x, y, s, rot=0, big=('GREAT', 'DISCOVERIES'), pic=None, t=0, burnt=0):
    """The Sun of 1835: a small sheet, tight print, one penny."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); slab(c, -330, -460, 330, 460, shade(NEWS, .10), sh=1.6, sd=2); slab(c, -330, -466, 326, 452, NEWS, sh=.3, sd=3); ink(c, 'THE SUN', 0, -340, 132, NAVY); line(c, [(-290, -312), (290, -312)], 5, NAVY); ink(c, 'NEW YORK', -286, -276, 34, NAVY, 'l'); ink(c, 'ONE PENNY', 286, -276, 34, RED, 'r'); line(c, [(-290, -262), (290, -262)], 5, NAVY); [ink(c, w, 0, -168 + 92 * i, 90, NAVY) for i, w in enumerate(big)]
    for a in range(3):
        for b in range(17):
            yy = 20 + 24 * b
            if pic and a != 0 and b < 11: continue
            line(c, [(-290 + 200 * a, yy), (-290 + 200 * a + (172 if b % 5 else 120), yy)], 7, GREY, .75)
    if pic: slab(c, -84, 8, 290, 270, PLUM, sh=.2, sd=5); pic(c, 103, 270)
    c.restore()
def coin(c, x, y, r, t=0): k = abs(math.cos(t * 5)) * .85 + .15; c.save(); c.translate(x, y); c.scale(k, 1); disc(c, 0, 0, r, COPPER, 24, sh=1); disc(c, 0, 0, r * .8, shade(COPPER, -.2), 22, sh=0); ink(c, '1', 0, r * .42, r * 1.15, COPPER2); c.restore()
def scope(c, x, y, s, rot=-.7, t=0):
    """An enormous telescope on a wooden frame."""
    c.save(); c.translate(x, y); c.scale(s, s); [strip(c, a * 230, 420, a * 40, -40, 44, WOOD2, sh=1) for a in (-1, 1)]; strip(c, -190, 330, 190, 330, 30, WOOD, sh=.7); c.save(); c.rotate(rot); cut(c, [(-300, -62), (420, -120), (420, 120), (-300, 62)], SAPH, sh=1.5, sd=2); [cut(c, [(a, -h), (a + 34, -h - 3), (a + 34, h + 3), (a, h)], GAS, sh=.5, sd=3) for a, h in ((-300, 66), (-60, 88), (200, 108), (404, 126))]; disc(c, 438, 0, 30, SAPH2, 18, ry=120, sh=.5); cut(c, [(-380, -34), (-296, -34), (-296, 34), (-380, 34)], WOOD2, sh=.8, sd=4); c.restore(); disc(c, 0, -10, 46, GAS, 16, sh=1); pin(c, 0, -10, 14); c.restore()
def gent(c, x, y, s, k=0, **f): f.setdefault('hair', ('side', 'short', 'rim', 'curls')[k % 4]); f.setdefault('haircol', (BROWN, COAL, GREY, COPPER2)[k % 4]); return doll(c, x, y, s, skin=SKINS[(0, 4, 1, 3)[k % 4]], coat=(NAVY, BRICK2, LEAF, PLUM3)[k % 4], legs=(TAN, COAL, GREY, BROWN)[k % 4], tie=(RED, GAS, SAPH, CREAM)[k % 4], shirt=WHITE, **f)
def tophat(c, x, y, s, r, col=COAL): fy = y - 790 * s / 1000; q = 1.18 * s / 1000; slab(c, x - 122 * q, fy - 92 * q, x + 122 * q, fy - 66 * q, col, sh=.6, sd=3); cut(c, [(x - 74 * q, fy - 86 * q), (x - 86 * q, fy - 250 * q), (x + 86 * q, fy - 250 * q), (x + 74 * q, fy - 86 * q)], col, sh=.6, sd=4); slab(c, x - 78 * q, fy - 122 * q, x + 78 * q, fy - 92 * q, r, sh=.1, sd=5)
# ---------- the frame: the edge of a moon, with craters bitten out of it ----------
def crater_frame(col=MOON2, inner=SAPH, w=30):
    s, x = surface(W, H, True)
    def ring(m, amp, colr, sh, off):
        P = []; per = 2 * (W + H - 4 * m); n = 760
        for i in range(n):
            d = per * i / n; z = ((d + off) % 196) / 196; b = amp * math.sqrt(max(0, 1 - ((z - .5) / .30) ** 2)) if abs(z - .5) < .30 else 0; q = m - b; a, h = W - 2 * m, H - 2 * m
            P.append((m + d, q) if d < a else (W - q, m + d - a) if d < a + h else (W - m - (d - a - h), H - q) if d < 2 * a + h else (q, H - m - (d - 2 * a - h)))
        def path(): x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path()
        x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for a, q in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * sh * q, 12 * sh * q); path(); x.set_source_rgba(.08, .05, .10, a); x.fill(); x.restore()
        path(); x.set_source_rgb(*colr); x.fill(); x.set_line_width(3); x.new_path(); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path(); x.set_source_rgba(1, 1, 1, .3); x.stroke()
    ring(w + 22, 16, inner, 1.5, 98); ring(w + 4, 22, col, 1.2, 0); K._frames[(col, inner, 'crater', w)] = s
crater_frame()
# ---------- the shots ----------
def s_bat(c, t, u, d):
    """The odd thing first: somebody with wings, on the moon, waving."""
    sky(c, t); ridge(c, 1130, MOON, 60, 1500, .6, sd=3, sh=1.6); [disc(c, x, y, r, MOON2, 15, ry=r * .4, sh=0, sd=i) for i, (x, y, r) in enumerate(((180, 1290, 100), (900, 1240, 80), (620, 1400, 130)))]; fl = .80 + .20 * math.sin(t * 7); bat(c, 540, 1230 + 8 * math.sin(t * 7), 860, t, fl, armR=(140 + 16 * math.sin(t * 11), 24), armL=(24, 60), mouth='grin'); [bat(c, x, y + 14 * math.sin(t * 5 + i), s, t, .7 + .3 * math.sin(t * 8 + i), i + 1, mouth='o', hair=('short', 'side')[i]) for i, (x, y, s) in enumerate(((170, 560, 250), (915, 640, 280)))]
def s_paper(c, t, u, d):
    """A boy sells it for a penny."""
    sheet(c, SEA, 'dots'); city(c, 1010, t, BRICK); slab(c, -60, 1290, W + 60, H + 60, GREY, sh=1, sd=2, tex='lines'); k = out_back(clamp(t / .3), 1.2); h = doll(c, 250, 1620, 900, skin=SKINS[0], coat=LEAF, legs=BROWN, hat='flat', hatcol=BRICK2, hair='short', mouth='talk' if int(t * 8) % 2 else 'o', armR=(96, 10), armL=(150, 10), look=(.4, 0)); newspaper(c, lerp(1500, 690, k), 760, .98, .04 + .015 * math.sin(t * 5), pic=lambda c, x, y: house_small(c, x, y - 128, t))
def house_small(c, x, y, t): c.save(); c.translate(x, y); disc(c, 0, 0, 112, MOON, 26, sh=.3); craters(c, 112, 5, 6); c.restore()
def s_wings(c, t, u, d):
    """Close: folded, and then not."""
    sheet(c, SAPH, 'dots'); disc(c, 540, 830, 520, MOON, 40, sh=1.4); p = out_back(clamp((t - .10) / .30), 1.4); bat(c, 540, 1700, 1350, t, clamp(p, 0, 1.1), 0, mouth='smile', armL=(20, 40), armR=(20, 40), blink=t > .8 and t < .95)
def s_tolet(c, t, u, d): sky(c, t, seed=9); house(c, 540, 800, 440, t, 0); [cloud(c, x + 20 * t, y, .7, PLUM3) for x, y in ((90, 1290), (960, 1250))]
def s_sun(c, t, u, d):
    """Tuesday, August 25, 1835."""
    sheet(c, WOOD, 'lines'); newspaper(c, 520, 930, .92, -.05, ('GREAT', 'DISCOVERIES')); day(c, 'TUESDAY', t, 520, 330); tt = t + T('s_sun'); q = clamp((tt - A(tue, 'one') + .1) / .3)
    if q: coin(c, 830, lerp(-100, 1130, out_cubic(q)), 118, (1 - q) * 2)
def s_scope(c, t, u, d):
    sky(c, t, PLUM2, 18, 5); disc(c, 890, 340, 110, MOON, 24, sh=.8); ground(c, 1240, LEAF); scope(c, 520, 860, 1.12, lerp(-.35, -.72, ease(clamp(t / .9))), t); [gent(c, x, 1390 + 10 * i, 250, i, armR=(140, 10) if i == 1 else (30, 40), look=(.5, -.8), mouth='o') for i, x in enumerate((150, 860, 960))]; k = popk(t, .9); label(c, '24 FEET ACROSS', 470, 345, 104 * k, CREAM, SAPH, -.03, sh=1.2) if k else None
def bells(c, x, y, s, n, t, on=-1):
    """The bells by the door, with a card for every tenant."""
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -330, -420, 330, 420, GAS, sh=1.6, sd=2); slab(c, -306, -396, 306, 396, shade(GAS, .12), sh=.1, sd=3); [pin(c, a * 300, b * 390, 12) for a in (-1, 1) for b in (-1, 1)]
    for i, (w, col) in enumerate((('BISON', BISON2), ('BLUE GOAT', GOAT2), ('BEAVER & CO.', BEAV2), ('BAT PEOPLE', COPPER2))):
        yy = -285 + 190 * i; slab(c, -270, yy - 62, 130, yy + 62, CREAM, sh=.6, sd=4 + i); (ink(c, w, -70, yy + 30, 74 if len(w) < 11 else 68, col) if i < n else line(c, [(-220, yy + 20), (80, yy + 20)], 4, GREY, .6)); disc(c, 220, yy, 56, WOOD2, 18, sh=.7); disc(c, 220, yy, 38 - 6 * (i == on), RED if i == on else CREAM, 16, sh=.4)
    c.restore()
def s_empty(c, t, u, d):
    """Four bells and no names."""
    sheet(c, MOON, 'dots'); bells(c, 540, 830, 1.12, 0, t); line(c, [(190, 380), (300, 480), (250, 560), (205, 470), (190, 380)], 4, WHITE, .9); y = 560 + 60 * math.sin(t * 2); line(c, [(300, 480), (300, y + 100)], 3, WHITE, .9); dot(c, 300, y + 110, 17, COAL); [line(c, [(300, y + 110), (300 + a * 34, y + 110 + b)], 4, COAL) for a in (-1, 1) for b in (-18, 0, 18)]
def s_bison(c, t, u, d): porch(c, t); q = out_cubic(clamp(t / .7)); bison(c, lerp(1350, 700, q), 1340, 1.22, t if q < 1 else t * .4, math.sin(t * 2)); case(c, lerp(1100, 452, q), 1275, .95, SAPH, .04 * math.sin(t * 9) * (q < 1)); day(c, 'WEDNESDAY', t, 600, 345)
def s_goat(c, t, u, d): porch(c, t); q = out_cubic(clamp(t / .5)); goat(c, lerp(1400, 660, q), 1335, 1.42, t if q < 1 else t * .5, -.6 * (t > .7), wink=1.4 < t < 1.7); case(c, lerp(1250, 400, q), 1280, .9, MUST); [cut(c, [(x, y - 34 * z), (x + 9 * z, y - 9 * z), (x + 34 * z, y), (x + 9 * z, y + 9 * z), (x, y + 34 * z), (x - 9 * z, y + 9 * z), (x - 34 * z, y), (x - 9 * z, y - 9 * z)], SAPH, sh=.5, sd=3) for x, y, z in ((740, 420, .6 + .4 * math.sin(t * 9)), (480, 370, .6 - .4 * math.sin(t * 9)))]
def s_beaver(c, t, u, d): porch(c, t); q = out_cubic(clamp(t / .8)); beaver(c, lerp(1300, 700, q), 1345, 1.62, t, True, -.6, .05 * math.sin(t * 9) * (q < 1)); case(c, lerp(1080, 425, q), 1280, .85, LEAF); day(c, 'THURSDAY', t, 600, 345)
def s_baby(c, t, u, d):
    """Closer: rocked to sleep on the doorstep."""
    sheet(c, MOON, 'dots'); [disc(c, x, y, s, MOON2, 15, ry=s * .8, sh=0, sd=i) for i, (x, y, s) in enumerate(((160, 380, 100), (930, 520, 80), (110, 1180, 70)))]; beaver(c, 540, 1660, 2.75, t, True, .3 * math.sin(t * 2), .05 * math.sin(t * 4.2))
def s_hut(c, t, u, d):
    """Better built than ours, said the paper."""
    sky(c, t, PLUM, 16, 7); ground(c, 1200); cut(c, [(180, 1250), (210, 900), (340, 700), (540, 620), (740, 700), (870, 900), (900, 1250)], BEAV2, sh=1.5, sd=3, jit=6); r = random.Random(4); [strip(c, x, y, x + r.uniform(90, 160), y + r.uniform(-40, 40), 24, (WOOD, WOOD2, BEAV)[i % 3], sh=.4, sd=i) for i in range(26) for x, y in ((r.uniform(230, 730), r.uniform(790, 1200)),) if abs(x - 540) / 340 < (y - 560) / 640]
    slab(c, 640, 540, 730, 780, BRICK, sh=.9, sd=4); [(lambda z: disc(c, 685 + 60 * math.sin(z * 4 + i), 520 - 260 * z, 34 + 60 * z, shade(PLUM3, -.2), 13, ry=30 + 44 * z, sh=.5, sd=i))((t * .55 + i * .25) % 1) for i in range(4)]; slab(c, 370, 900, 710, 1170, WOOD2, sh=.9, sd=5); slab(c, 392, 922, 688, 1150, GAS, sh=0, sd=6); f = 1 + .15 * math.sin(t * 17); [cut(c, [(x - 46 * z, 1130), (x - 30 * z, 1070 - 20 * z), (x, 1130 - 150 * z * f), (x + 34 * z, 1060), (x + 46 * z, 1130)], col, sh=.2, sd=7) for x, z, col in ((600, 1.0, RED), (604, .66, MUST))]; beaverhead(c, 470, 1060, .78, .5, True); beaverhead(c, 545, 1112, .34)
def s_bats(c, t, u, d):
    sky(c, t, seed=12); house(c, 540, 1010, 380, t, 3, None, 1); day(c, 'FRIDAY', t, 540, 345)
    for i, (x, y, s, k) in enumerate(((190, 640, 330, 0), (880, 660, 350, 1), (540, 560, 300, 2))): q = out_cubic(clamp((t - .1 * i) / .8)); xx, yy = lerp((-300, 1400, 540)[i], x, q), lerp(200, y + 160 + 12 * math.sin(t * 5 + i), q); bat(c, xx, yy, s, t, .7 + .3 * math.sin(t * 9 + i * 2), k, armL=(16, 0), armR=(16, 0), hair=('curls', 'long', 'side')[i], mouth='grin'); case(c, xx + 62 * s / 330 * 1.1, yy - 40, .42, (RED, MUST, LEAF)[i])
def s_four(c, t, u, d):
    """Measured against a wall, like children."""
    sheet(c, SAPH2, 'dots'); slab(c, 120, 300, 290, 1330, GAS, sh=1.1, sd=2)
    for i in range(5): y = 1300 - 205 * i; line(c, [(200, y), (284, y)], 9, BROWN); ink(c, str(i), 158, y + 26, 76, BROWN)
    y4 = 1300 - 205 * 4; slab(c, -60, 1300, W + 60, H + 60, WOOD2, sh=1, sd=3, tex='lines'); bat(c, 640, 1340, 900, t, .30 + .05 * math.sin(t * 5), 0, look=(-.7, -.4), mouth='smile', armL=(8, 0), armR=(8, 0)); k = ease(clamp(t / .4)); strip(c, 200, lerp(300, y4 - 4, k), 760, lerp(300, y4 - 4, k), 26, RED, sh=1); kk = popk(t, .5); label(c, '4 FEET', 800, 345, 130 * kk, CREAM, COPPER2, .04, sh=1.2) if kk else None
def s_fun(c, t, u, d):
    """The blind is down. The paper is shocked."""
    sheet(c, MOON, 'dots'); [disc(c, x, y, s, MOON2, 15, ry=s * .8, sh=0, sd=i) for i, (x, y, s) in enumerate(((90, 420, 80), (980, 1220, 90)))]; slab(c, 170, 330, 910, 1180, WOOD2, sh=1.5, sd=2); slab(c, 205, 365, 875, 1145, GAS, sh=0, sd=3); c.save(); c.rectangle(205, 365, 670, 780); c.clip(); DK = rgb('B97F2E')
    for i, x in enumerate((340, 560, 760)):
        b = 34 * abs(math.sin(t * 7.5 + i * 1.1)); a = .25 * math.sin(t * 7.5 + i); c.save(); c.translate(x, 1190 - b); c.rotate(a); q = 1.0; cut(c, [(-54, -60), (-60, -300), (60, -300), (54, -60)], DK, sh=0, edge=0, sd=4); disc(c, 0, -370, 66, DK, 18, sh=0, edge=0); [cut(c, [(z * 40, -290), (z * 150, -430 + 60 * math.sin(t * 9 + i)), (z * 210, -300), (z * 150, -240), (z * 60, -170)], DK, sh=0, edge=0, sd=5) for z in (-1, 1)]; [strip(c, z * 26, -70, z * 40, 60, 34, DK, sh=0, edge=0) for z in (-1, 1)]; cut(c, [(-60, -420), (60, -420), (0, -520)], DK, sh=0, edge=0, sd=6) if i != 1 else None; c.restore()
    c.restore(); [line(c, [(205, y), (875, y)], 3, shade(GAS, .18)) for y in range(420, 1140, 52)]; slab(c, 190, 1120, 890, 1150, WOOD, sh=.7, sd=7); line(c, [(540, 1150), (540, 1220)], 5, BROWN); disc(c, 540, 1235, 18, RED, 12, sh=.6); slab(c, 150, 1180, 930, 1215, WOOD, sh=1, sd=8); tt = t + T('s_fun'); k = popk(tt, A(fri, "isn't") - .06); label(c, 'NOT FIT TO PRINT', 540, 620, 116 * k, CREAM, RED, -.06, sh=1.5) if k else None
def s_stack(c, t, u, d):
    """One pile grows until it leaves the picture."""
    sheet(c, SEA, 'dots'); slab(c, -60, 1300, W + 60, H + 60, WOOD2, sh=1, sd=2, tex='lines'); n = int(4 + 30 * ease(clamp(t / 1.7))); [(lambda x, m: [slab(c, x - 105, 1296 - 24 * i - 24, x + 105, 1296 - 24 * i, NEWS if i % 2 else shade(NEWS, .1), sh=.4, sd=i) for i in range(m)])(x, m) for x, m in ((190, 9), (890, 7))]; [slab(c, 380 + 7 * math.sin(i * 2.1), 1296 - 26 * i - 26, 700 + 7 * math.sin(i * 2.1), 1296 - 26 * i, NEWS if i % 2 else shade(NEWS, .1), sh=.4, sd=i) for i in range(n)]; y = 1296 - 26 * n; h = gent(c, 540, y + 8, 330, 0, armL=(130, 20), armR=(130 + 20 * math.sin(t * 12), 20), mouth='grin'); label(c, 'THE SUN', 540, 1180, 92, GAS, NAVY, .0, sh=.8); k = popk(t, 1.4); label(c, '19,360 A DAY', 540, 1010, 104 * k, CREAM, RED, -.03, sh=1.4) if k else None
def s_rivals(c, t, u, d):
    """The one on the left laughs. The one on the right has a pair of scissors."""
    tt = t + T('s_rivals'); sheet(c, TAN, 'dots'); slab(c, 530, -60, 550, 1330, WOOD2, sh=1, sd=2); q = tt > A(best, 'others') - .06; b = 12 * abs(math.sin(t * 13)) * (not q); h = gent(c, 280, 1610 - b, 960, 3, mouth='grin' if int(t * 9) % 2 else 'talk', armR=(30, 130), armL=(40, 110), lean=-.05, blink=not q); h = gent(c, 800, 1610, 960, 1, look=(-.2, 1) if q else (-1, 0), mouth='flat', armL=(8, 0), armR=(4, 0)); slab(c, -60, 1290, W + 60, H + 60, WOOD, sh=1.2, sd=3, tex='lines')
    if q: z = clamp((tt - A(best, 'others')) / .8); slab(c, 640, 1130, 1010, 1310, NEWS, sh=1, sd=4); [line(c, [(670, 1160 + 28 * i), (670 + 300 * clamp(z * 5 - i), 1160 + 28 * i)], 8, NAVY) for i in range(5) if z * 5 > i]; i = min(4, int(z * 5)); px, py = 670 + 300 * clamp(z * 5 - i), 1160 + 28 * i; cut(c, [(px, py), (px + 26, py - 40), (px + 120, py - 210), (px + 60, py - 170), (px + 6, py - 44)], WHITE, sh=.9, sd=5); strip(c, 908, 1050, min(960, px + 70), py - 66, 70, BRICK2, 60, sh=.8); disc(c, px + 40, py - 60, 44, SKINS[4], 10, sh=.6)
    label(c, 'HA!', 210, 420 - 10 * math.sin(t * 12), 150, CREAM, RED, -.1) if t > .3 else None; label(c, 'DITTO', 800, 420, 130, CREAM, NAVY, .05) if q else None
def s_lens(c, t, u, d):
    """Morning, and nobody has turned it round."""
    sheet(c, rgb('F3A95B'), 'dots'); disc(c, 850, 440, 170 + 6 * math.sin(t * 6), GAS, 26, sh=1); [strip(c, 850 + math.cos(i * .524 + t * .3) * 200, 440 + math.sin(i * .524 + t * .3) * 200, 850 + math.cos(i * .524 + t * .3) * 262, 440 + math.sin(i * .524 + t * .3) * 262, 32, MUST, 12, sh=.6) for i in range(12)]; ground(c, 1240, LEAF); q = clamp((t - .5) / .7); scope(c, 480, 860, 1.10, -.72, t); cut(c, [(700, 520), (800, 610), (470, 900), (450, 880)], rgb('FFF1B8'), sh=0, edge=0, sd=3) if q > .3 else None; r = 34 + 40 * q; (lambda x, y: [disc(c, x, y, r * z * (1 + .1 * math.sin(t * 20)), col, 13, sh=.3) for z, col in ((1.2, RED), (.8, MUST), (.4, WHITE))])(180, 1125) if q else None; gent(c, 850, 1420, 330, 2, blink=True, mouth='o', armL=(6, 0), armR=(6, 0), lean=.25); [ink(c, 'Z', 900 + 40 * i, 1090 - 46 * i - 14 * math.sin(t * 3 + i), 60 + 16 * i, NAVY) for i in range(3)]
def s_hole(c, t, u, d):
    """Fifteen feet round, according to the paper."""
    sheet(c, rgb('F3A95B'), 'dots'); ground(c, 1230, LEAF); slab(c, 230, 760, 850, 1270, CREAM, sh=1.4, sd=2); cut(c, [(200, 770), (230, 600), (340, 460), (540, 400), (740, 460), (850, 600), (880, 770)], SAPH, sh=1.2, sd=3); cut(c, [(500, 396), (600, 404), (640, 770), (480, 770)], PLUM, sh=.2, sd=4); slab(c, 640, 1040, 760, 1270, WOOD2, sh=.6, sd=5); r = random.Random(3); P = [(400 + math.cos(i * .35) * r.uniform(105, 140), 980 + math.sin(i * .35) * r.uniform(105, 140)) for i in range(18)]; cut(c, [(400 + (x - 400) * 1.18, 980 + (y - 980) * 1.18) for x, y in P], BROWN, sh=.1, sd=6); cut(c, P, COAL, sh=0, sd=7); [(lambda z: disc(c, 400 + 50 * math.sin(z * 5 + i) + 60 * z, 900 - 520 * z, 46 + 80 * z, shade(COAL, -.25 - .1 * (i % 2)), 13, ry=40 + 60 * z, sh=.5, sd=i))((t * .5 + i * .2) % 1) for i in range(5)]; gent(c, 905, 1440, 430, 2, mouth='gasp', armL=(120, 40), armR=(120, 40), look=(-.8, -.2), lean=.04 * math.sin(t * 9));
def s_nonews(c, t, u, d):
    """The page they did not have."""
    sheet(c, PLUM2, 'dots'); newspaper(c, 540, 830, 1.12, -.03, ('NO MORE', 'MOON'), None, t); r = random.Random(6); x0, y0 = 600, 1010; q = .75 + .25 * ease(clamp(t / .9)); P = [(x0 + math.cos(i * .35) * r.uniform(150, 200) * q, y0 + math.sin(i * .35) * r.uniform(150, 200) * q) for i in range(18)]; cut(c, [(x0 + (x - x0) * 1.12, y0 + (y - y0) * 1.12) for x, y in P], BROWN, sh=0, sd=6); cut(c, P, PLUM2, sh=0, sd=7); [(lambda z: disc(c, 640 + 30 * math.sin(z * 6 + i), 960 - 340 * z, 16 + 30 * z, GREY, 11, sh=.3, sd=i))((t * .6 + i * .33) % 1) for i in range(3)]
def string(c, x, y0, y): line(c, [(x, y0), (x, y)], 4, CREAM, .9)
def s_editor(c, t, u, d):
    """All of them, on strings."""
    sheet(c, rgb('5C3A4A'), 'dots'); gent(c, 540, 1130, 900, 0, armL=(74, 14 + 4 * math.sin(t * 4)), armR=(74, 14 - 4 * math.sin(t * 4)), mouth='grin', look=(0, .9)); strip(c, 90, 640, 440, 620, 22, WOOD, sh=.8); strip(c, 640, 620, 990, 640, 22, WOOD, sh=.8); slab(c, -60, 1010, W + 60, 1060, WOOD2, sh=1.4, sd=2); slab(c, -60, 1055, W + 60, H + 60, WOOD, sh=.5, sd=3, tex='lines'); b = [14 * math.sin(t * 5 + i * 1.7) for i in range(4)]
    [string(c, x, 636, y + b[i]) for i, (x, y) in enumerate(((150, 1010), (390, 960), (690, 1010), (930, 1010)))]; bison(c, 190, 1330 + b[0], .58, t, 0); goat(c, 420, 1330 + b[1], .62, t); beaver(c, 690, 1330 + b[2], .72, t); bat(c, 930, 1330 + b[3], 330, t, .6 + .3 * math.sin(t * 7), 0)
def cape(c, t):
    """The Cape of Good Hope: a mountain with a flat top."""
    sheet(c, rgb('F6D9A0'), 'dots'); cut(c, [(-60, 900), (120, 850), (230, 620), (300, 590), (820, 580), (880, 620), (980, 850), (W + 60, 890), (W + 60, 1100), (-60, 1100)], rgb('7F8FA6'), sh=1.3, sd=3, jit=5); [cloud(c, x + 14 * t, y, s, WHITE, .6) for x, y, s in ((420, 600, .8), (700, 590, .9))]; ridge(c, 1010, SEA, 8, 260, t, sd=4); ridge(c, 1130, LEAF, 12, 500, 2, sd=5)
def s_astro(c, t, u, d): cape(c, t); scope(c, 770, 900, .72, -.8, t); gent(c, 330, 1580, 960, 2, look=(.7, -.7), mouth='smile', armR=(100, 40), armL=(20, 50), haircol=WHITE); label(c, 'SOUTH AFRICA', 540, 350, 124, CREAM, NAVY, -.02)
def s_told(c, t, u, d):
    """The moon is behind him, with everybody in."""
    sheet(c, PLUM3, 'dots'); house(c, 770, 620, 270, t, 4, None, 0); ridge(c, 1130, LEAF, 12, 500, 2, sd=5); bat(c, 200, 700 + 14 * math.sin(t * 5), 300, t, .7 + .3 * math.sin(t * 9), 1, mouth='grin', armR=(140 + 14 * math.sin(t * 11), 10), armL=(20, 0)); gent(c, 480, 1640, 980, 2, look=(0, .3), mouth='flat', haircol=WHITE, armL=(34, 62), armR=(34, 62)); label(c, '?', 480, 560, 170, CREAM, SAPH, .06 * math.sin(t * 4), 40, 1.2)
def wife(c, x, y, s, **f): return doll(c, x, y, s, skin=SKINS[4], coat=LEAF, legs=LEAF, hair='bun', haircol=BROWN, legless=True, **f)
def s_wife(c, t, u, d):
    sheet(c, ROSE, 'dots'); slab(c, 620, 300, 930, 760, WOOD2, sh=1.2, sd=2); slab(c, 646, 326, 904, 734, PLUM, sh=0, sd=3); disc(c, 790, 480, 84, MOON, 24, sh=.4); h = wife(c, 400, 1660, 1050, look=(.5, .8), mouth='smile', armR=(22, 38 + 5 * math.sin(t * 9)), armL=(8, 0)); slab(c, -60, 1240, W + 60, 1300, WOOD2, sh=1.4, sd=4); slab(c, -60, 1295, W + 60, H + 60, WOOD, sh=.4, sd=5, tex='lines'); cut(c, [(560, 1190), (860, 1190), (910, 1290), (520, 1290)], CREAM, sh=.6, sd=6); x, y = h[1]; cut(c, [(x - 6, y + 44), (x + 14, y), (x + 84, y - 170), (x + 30, y - 130)], WHITE, sh=.9, sd=7); disc(c, x, y, 40, SKINS[4], 10, sh=.4); slab(c, 930, 1160, 1010, 1250, NAVY, sh=.8, sd=8)
def s_letter(c, t, u, d):
    """Her sentence, and what it does to the house: the lights go out, room by room."""
    tt = t + T('s_letter'); sky(c, t, PLUM, 16, 21); n = 4 - int(clamp((tt - pity.t0 - .3) / 1.9) * 4.01); house(c, 540, 660, 330, t, max(0, n), None, 0); c.save(); c.translate(540, 1190); c.rotate(-.02); slab(c, -420, -150, 420, 150, CREAM, sh=1.6, sd=3); ink(c, 'ONLY A GREAT PITY', 0, -24, 104, SAPH); ink(c, 'THAT IT IS NOT TRUE', 0, 96, 92, SAPH); c.restore()
def s_claim(c, t, u, d):
    """The small print, made large."""
    sheet(c, SAPH2, 'dots'); newspaper(c, 540, 900, 1.12, .02, ('GREAT', 'DISCOVERIES'), t=t); k = ease(clamp((t - .15) / .3)); c.save(); c.translate(540, lerp(800, 930, k)); c.scale(lerp(.3, 1, k), lerp(.3, 1, k)); c.rotate(-.03); slab(c, -430, -170, 430, 170, CREAM, sh=1.8, sd=3); ink(c, 'FROM THE EDINBURGH', 0, -28, 100, RED); ink(c, 'JOURNAL OF SCIENCE', 0, 96, 100, RED); c.restore()
def s_journal(c, t, u, d):
    sheet(c, rgb('4C5C4A'), 'dots'); c.save(); c.translate(540, 820); c.rotate(.03 * math.sin(t * 2)); slab(c, -320, -450, 320, 450, BRICK2, sh=1.8, sd=2); slab(c, -290, -420, 290, 420, BRICK, sh=.2, sd=3); line(c, [(-250, -380), (250, -380), (250, 380), (-250, 380), (-250, -380)], 5, GAS); [ink(c, w, 0, y, s, GAS) for w, y, s in (('EDINBURGH', -210, 112), ('JOURNAL', -60, 130), ('OF', 24, 60), ('SCIENCE', 170, 130))]; c.restore()
def s_closed(c, t, u, d):
    """Nobody has been here for a while."""
    sheet(c, rgb('7C8A93'), 'lines'); slab(c, 230, 330, 850, 1320, COAL, sh=1.5, sd=2); slab(c, 265, 365, 815, 1320, BRICK2, sh=.2, sd=3); [slab(c, x, y, x + 210, y + h, shade(BRICK2, .2), sh=.1, sd=4) for x in (300, 570) for y, h in ((410, 330), (880, 380))]; dot(c, 770, 850, 20, GAS); slab(c, -60, 1310, W + 60, H + 60, GREY, sh=1, sd=5); k = out_back(clamp(t / .4)); a = .20 * math.exp(-t * 2.2) * math.sin(t * 11); c.save(); c.translate(540, 620); c.rotate(a); [line(c, [(0, -90), (z * 190, 60)], 6, CREAM) for z in (-1, 1)]; label(c, 'CLOSED', 0, 140, 190, CREAM, RED, 0, 40, 1.5); c.restore(); pin(c, 540, 530, 14); [line(c, [(265, 365), (265 + 190 * math.cos(q), 365 + 190 * math.sin(q))], 3, WHITE, .8) for q in (.1, .5, 1.0, 1.45)]; [line(c, [(265 + z * math.cos(q), 365 + z * math.sin(q)) for q in (.1, .5, 1.0, 1.45)], 3, WHITE, .8) for z in (70, 120, 170)]
def s_look(c, t, u, d):
    """The answer has been standing on a shelf the whole time."""
    sheet(c, WOOD2, 'lines'); r = random.Random(8)
    for j, y in enumerate((640, 960, 1290)):
        slab(c, 60, y, 1020, y + 34, WOOD, sh=1.2, sd=j); x = 90
        while x < 960:
            w, h = r.uniform(46, 84), r.uniform(190, 262); col = (BRICK, SAPH, LEAF, PLUM3, TAN, GAS, COPPER2)[r.randrange(7)]
            if j == 1 and 420 < x + w / 2 < 680: x += w; continue
            if j == 2 and x > 740: break
            slab(c, x, y - h, x + w - 4, y, col, sh=.6, sd=int(x)); slab(c, x + 6, y - h + 34, x + w - 10, y - h + 54, shade(col, -.45), sh=0, jit=.5); x += w
    p = out_back(clamp((t - .15) / .35)); c.save(); c.translate(552, 960 + 26 * p); c.scale(1 + .22 * p, 1 + .22 * p); slab(c, -92, -250, 92, 0, CREAM, sh=1.4, sd=3); [ink(c, w, 0, -168 + 66 * i, 62, RED) for i, w in enumerate(('LOOK', 'IT', 'UP'))]; c.restore(); hourglass(c, 880, 1158, .92, .35 + .3 * u, sand=GAS)
def s_up(c, t, u, d):
    """And up there somebody waves."""
    sky(c, t, seed=31); house(c, 540, 560, 270, t, 4, None, 0); q = clamp(t / .5); bat(c, 890, 560 + 14 * math.sin(t * 5), 330, t, .7 + .3 * math.sin(t * 9), 0, mouth='grin', armL=(140 + 16 * math.sin(t * 11), 14), armR=(20, 0)); city(c, 1190, t, PLUM3, seed=6); slab(c, -60, 1290, W + 60, H + 60, COAL, sh=1, sd=2)
    for i, (x, s, k) in enumerate(((130, 640, 1), (345, 720, 0), (560, 660, 2), (765, 730, 3), (965, 640, 1))): y = 1690; gent(c, x, y, s, k, look=(0, -1.4), mouth='o', armL=(14, 20), armR=(160, 8) if i == 1 else (14, 20)); tophat(c, x, y, s, (RED, GAS, SAPH, LEAF)[k]) if i != 2 else None
SHOTS = [(0, s_bat), (A(hook, 'a') - .08, s_paper), (A(hook, 'with') - .10, s_wings), (tue.t0 - .06, s_tolet), (A(tue, 'tuesday') - .10, s_sun), (A(tue, 'describes') - .08, s_scope), (A(tue, 'the', 1) - .10, s_empty), (wed.t0 - .06, s_bison), (A(wed, 'and') - .08, s_goat), (thu.t0 - .06, s_beaver), (A(thu, 'carries') - .08, s_baby), (A(thu, 'and') - .08, s_hut),
         (fri.t0 - .06, s_bats), (A(fri, 'four') - .08, s_four), (A(fri, 'what') - .08, s_fun), (best.t0 - .06, s_stack), (A(best, 'some') - .10, s_rivals), (mon.t0 - .06, s_lens), (A(mon, 'and') - .08, s_hole), (A(mon, 'so') - .10, s_nonews), (made.t0 - .06, s_editor), (A(made, 'but') - .08, s_astro), (A(made, 'and') - .08, s_told), (A(made, 'his') - .08, s_wife), (pity.t0 - .08, s_letter),
         (end.t0 - .06, s_claim), (A(end, 'science') - .30, s_journal), (A(end, 'that') - .10, s_closed), (A(end, 'anybody') - .10, s_look), (A(end, 'they') - .14, s_up)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_tolet=(0, -1), s_bison=(1, 0), s_beaver=(1, 0), s_bats=(0, -1), s_stack=(-1, 0), s_lens=(1, 0), s_editor=(0, 1), s_astro=(-1, 0), s_claim=(1, 0)), frame=dict(col=MOON2, inner=SAPH, kind='crater', w=30))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd9.jpg', 7 if len(ids) * len(w) > 8 else 4, .26 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
