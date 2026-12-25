"""Dusty Disasters DS01: the lake that went down the drain (Lake Peigneur, Louisiana, 1980). Everything hangs on depth: a yellow rule runs from the lake to the mine.
python3 dds01.py sheet | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .05
PLAN = [('hook', 0, G), ('lake', G, G), ('under', G, G), ('drums', G, .12), ('lights', G, G), ('lift', G, .28), ('whirl', G, G), ('canal', G, .1), ('who', G, G), ('report', G, .22), ('end', G, .62)]
L, TOTAL = timeline('dds01', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, lake, under, drums, lights, lift, whirl, canal, who, report, end = [L[k] for k, _, _ in PLAN]
SKY, W1, W2, W3, W4 = rgb('A9CFCB'), rgb('6FB3B8'), rgb('3E8FA3'), rgb('2B6F88'), rgb('1C4E68')
E1, E2, E3, E4 = rgb('9A6B3F'), rgb('7E5230'), rgb('633F27'), rgb('4A2E20'); SALT, SALT2, CAVE, RED = rgb('E9DFE0'), rgb('CFC1C8'), rgb('332D45'), rgb('D9482B'); GRASS = rgb('6E9A55')
CLIPS = {}
# ---------- things ----------
def derrick(c, x, y, s, rot=0, crew=False, legs=True):
    """The drilling platform. y: the water."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if legs: [strip(c, k * 150, -40, k * 150, 130, 26, shade(RED, .25), sh=.5) for k in (-1, 1)]
    for k in (-1, 1): strip(c, k * 86, -96, k * 20, -640, 18, NAVY, 13, sh=.6)
    for i in range(6): a, b = i / 6, (i + 1) / 6; xa, xb, ya, yb = lerp(86, 20, a), lerp(86, 20, b), lerp(-96, -640, a), lerp(-96, -640, b); strip(c, -xa, ya, xb, yb, 9, shade(NAVY, -.2), sh=.3); strip(c, xa, ya, -xb, yb, 9, shade(NAVY, -.12), sh=.3); strip(c, -xb, yb, xb, yb, 9, NAVY, sh=.3)
    box(c, 0, -655, 74, 34, RED, sh=.6); strip(c, 0, -640, 0, -100, 6, BROWN, sh=0); box(c, 0, -70, 390, 54, MUST, sh=.9, tex='lines'); box(c, 118, -134, 104, 76, CREAM, sh=.6); box(c, 118, -140, 60, 32, W3, sh=0)
    if crew: [face(c, a, -128, 26, SKINS[i], hat='hard', hatcol=WHITE, lamp=0) for i, a in enumerate((-150, -100))]
    c.restore()
def barge(c, x, y, s, col=RED, rot=0, load=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if load: [box(c, a, -50, 66, 44, k, sh=.4) for a, k in ((-78, MUST), (0, CREAM), (78, W1))]
    cut(c, [(-160, -30), (160, -30), (134, 34), (-134, 34)], col, sh=.7); box(c, 0, -26, 324, 14, shade(col, .25), sh=0); c.restore()
def tug(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, -16, -92, 84, 70, CREAM, sh=.5); box(c, -16, -98, 48, 26, W4, sh=0); box(c, 46, -96, 30, 88, RED, sh=.5); box(c, 46, -132, 30, 16, INKY, sh=0); cut(c, [(-120, -58), (100, -58), (140, -76), (112, 30), (-96, 30)], NAVY, sh=.7); [disc(c, a, -14, 15, INKY, 9, sh=.2) for a in (-70, 0, 70)]; c.restore()
def drum(c, x, y, s, rot=0, col=RED): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, 0, 0, 96, 138, col, sh=.8); [box(c, 0, a, 104, 9, shade(col, .28), sh=0) for a in (-58, -20, 20, 58)]; box(c, 0, 0, 56, 26, CREAM, sh=0); ink(c, 'FUEL', 0, 9, 24, BROWN); c.restore()
def truck(c, x, y, s, heads=0, col=rgb('D98B2B')):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(heads): face(c, -200 + i * 62, -178 - 6 * (i % 2), 36, SKINS[i], hat='hard', hatcol=(MUST, WHITE, RED, W1)[i], lamp=1, mouth='grin' if i % 2 else 'gasp')
    box(c, -100, -100, 300, 100, col, sh=.8); box(c, -100, -140, 316, 18, shade(col, .2), sh=.4); cut(c, [(56, -50), (56, -226), (150, -226), (200, -140), (268, -126), (268, -50)], col, sh=.8); cut(c, [(78, -140), (78, -206), (142, -206), (176, -140)], W1, sh=0); face(c, 112, -160, 30, SKINS[3], hat='hard', lamp=1, look=(1, 0), mouth='grin'); disc(c, 262, -96, 18, rgb('FFF3B0'), sh=.3)
    for a in (-170, 190): disc(c, a, -40, 48, INKY, 14, sh=.5); disc(c, a, -40, 20, SAND, 9, sh=0)
    c.restore()
def vortex(c, x, y, R, dep, t, n=9, flat=.30, spin=2.6):
    """The whirlpool cut open: rings of paper, each a little smaller and lower."""
    cols = (W2, W1, W3, W2, W1, W3, W2, W3, W4)
    for i in range(n): k = i / (n - 1); r = R * (1 - k) ** 1.35 + 26; disc(c, x + math.sin(t * spin * 2 + i * .9) * 16 * (1 - k), y + dep * k ** 1.15, r, cols[i % 9], 18, ry=r * flat, sh=.5, sd=i)
def whirl_top(c, x, y, R, t, spin=1.8, hole=True):
    """The whirlpool from above."""
    disc(c, x, y, R, W1, 26, sh=1)
    for j in range(5):
        r1 = R * (1 - j * .175); a0 = t * spin * (1 + j * .35) + j * 1.1; cols = (W2, W3, W2, W3, W4)
        for q in range(4):
            a = a0 + q * math.pi / 2; pts = [(x + math.cos(a + u * 1.5) * r1 * (1 - .30 * u), y + math.sin(a + u * 1.5) * r1 * (1 - .30 * u)) for u in (0, .2, .4, .6, .8, 1)] + [(x + math.cos(a + u * 1.5) * r1 * (.93 - .30 * u) * (1 - .14 * math.sin(u * math.pi)), y + math.sin(a + u * 1.5) * r1 * (.93 - .30 * u) * (1 - .14 * math.sin(u * math.pi))) for u in (1, .8, .6, .4, .2, 0)]; cut(c, pts, cols[j], sh=.4, jit=0, sd=j)
    if hole: disc(c, x, y, R * .17, INKY, 14, sh=0)
def waves(c, y, t, deep=None, amp=13, cols=(W1, W2, W3), gap=34, lam=230, **k):
    for i, q in enumerate(cols): ridge(c, y + i * gap, q, amp, lam, t * (1.6 if i % 2 else -1.6) + i, deep, sd=i + 2, sh=.6, **k)
def chain(c, x, y0, y1):
    y, i = y1, 0
    while y > y0: disc(c, x, y, 17, MUST if i % 2 else shade(MUST, .18), 9, sh=.4); y -= 30; i += 1
def plug(c, x, y, s=1): cut(c, [(x - 95 * s, y - 34 * s), (x + 95 * s, y - 34 * s), (x + 70 * s, y + 44 * s), (x - 70 * s, y + 44 * s)], rgb('4A4A55'), sh=1); box(c, x, y - 40 * s, 220 * s, 26 * s, rgb('5E5E6B'), sh=.6); disc(c, x, y - 62 * s, 22 * s, MUST, 10, sh=.5)
def hand_(c, x, y, s=1, col=SKINS[0], sleeve=NAVY): strip(c, x + 230 * s, y - 330 * s, x + 40 * s, y - 60 * s, 150 * s, sleeve, 130 * s, sh=1); strip(c, x + 62 * s, y - 92 * s, x + 34 * s, y - 52 * s, 142 * s, WHITE, sh=.4); disc(c, x, y, 74 * s, col, 10, sh=.8); [strip(c, x - 44 * s, y - 34 * s + i * 32 * s, x + 26 * s, y - 24 * s + i * 32 * s, 30 * s, shade(col, .05 * i), sh=.3) for i in range(4)]
def cave(c, lit=1.0, t=0, floor=1230):
    """A room in the salt: pillars with the marks of the machine, a dark floor."""
    sheet(c, mix(rgb('1D1A2B'), CAVE, lit)); f = lambda q: mix(shade(q, .82), q, lit)
    ridge(c, 600, f(SALT2), 30, 420, 1, sd=5, sharp=False); [slab(c, x, 330, x + w, floor - 60, f(rgb('6E6480')), sd=x) for x, w in ((250, 170), (640, 150))]
    cut(c, [(-50, -50), (W + 50, -50), (W + 50, 400), (900, 430), (700, 380), (420, 420), (180, 370), (-50, 430)], f(SALT2), sh=1.4, tex='salt'); slab(c, -60, 330, 130, floor + 40, f(SALT), sh=1.3, tex='salt', sd=9); slab(c, 950, 330, W + 60, floor + 40, f(SALT), sh=1.3, tex='salt', sd=8); ridge(c, floor, f(SALT), 12, 500, 2, sd=4, sh=1.2)
def lamps(c, lit, y=470, n=5):
    line(c, [(60 + (W - 120) * i / 20, y - 40 + 46 * math.sin(math.pi * (i / 20 * n % 1))) for i in range(21)], 6, INKY)
    for i in range(n):
        x = 60 + (W - 120) * (i + .5) / n; yy = y + 26
        if lit > .1: g = cairo.RadialGradient(x, yy, 5, x, yy, 230); g.add_color_stop_rgba(0, 1, .93, .6, .55 * lit); g.add_color_stop_rgba(1, 1, .9, .5, 0); c.set_source(g); c.arc(x, yy, 230, 0, 7); c.fill()
        box(c, x, yy - 24, 30, 22, INKY, sh=.3); disc(c, x, yy + 8, 25, mix(rgb('5B5668'), rgb('FFF0A8'), lit), 9, sh=.3)
def electrician(c, x, y, s, **k): k.setdefault('mouth', 'flat'); k.setdefault('lamp', 1); return doll(c, x, y, s, skin=SKINS[2], coat=W3, stripe='lines', badge=MUST, hat='hard', tash=True, haircol=INKY, **k)
def depth(c, y, s, x=930, rot=.02): label(c, s, x, y, 66, MUST, BROWN, rot, sh=1, pins=True)
def lakeview(c, t, y=900, hills=True):
    sheet(c, SKY, 'dots'); cloud(c, 250, 380, .95); cloud(c, 830, 520, .7)
    if hills: ridge(c, y - 80, GRASS, 26, 420, 1, sd=6, sh=1); [tree(c, a, y - 66 + b, q, shade(GRASS, .2)) for a, b, q in ((120, 0, .9), (230, 8, .7), (900, 0, .95), (1000, 6, .75))]
# ---------- the shots ----------
def basin(c, t, lvl, spin=2.6, ships=True):
    lakeview(c, t, 830); cut(c, [(-60, 800), (110, 800), (200, 980), (420, 1190), (480, 1230), (480, 1500), (-60, 1500)], E1, sh=1.4); cut(c, [(W + 60, 800), (970, 800), (880, 980), (660, 1190), (600, 1230), (600, 1500), (W + 60, 1500)], E1, sh=1.4)
    slab(c, -60, 1500, W + 60, H + 60, E3, sh=1, sd=2); slab(c, 484, 1200, 596, 1560, INKY, sh=0, sd=3)
    cut(c, [(190, 1560), (890, 1560), (950, 1900), (130, 1900)], CAVE, sh=0); strip(c, 540, 1180, 540, 1800, 84, W1, 120, sh=.4); strip(c, 552, 1180, 556, 1800, 26, W2, 40, sh=0); [disc(c, 540 + 150 * math.cos(i * 2.4) * (.5 + (t * 3 + i * .3) % 1), 1800 - 60 * math.sin(math.pi * ((t * 3 + i * .3) % 1)), 26, W1, 8, sh=.3) for i in range(7)]
    y = 830 + 150 * lvl; R = 440 - 190 * lvl; P = []
    for i in range(3): a = t * spin + i * 2.1; P.append((math.sin(a), 540 + math.cos(a) * R * .74, y + math.sin(a) * R * .2, i, a))
    vortex(c, 540, y, R, 350 - 110 * lvl, t)
    if ships:
        for q, x, yy, i, a in sorted(P): (barge(c, x, yy, .62 + .16 * q, (RED, MUST, NAVY)[i], .13 * math.cos(a), i < 2) if i < 2 else tug(c, x, yy, .72 + .16 * q, .12 * math.cos(a)))
def s_drain(c, t, u, d):
    basin(c, t, .9 * u); k = ease(ramp(t, .1, 1.5)); y = lerp(720, 420, k); chain(c, 540, -40, y - 80); plug(c, 540, y, 1.15)
    letters(c, '1980', 540, 300, 210, CREAM, rot=-.03)
def s_three(c, t, u, d):
    sheet(c, SKY, 'dots'); ridge(c, 760, GRASS, 24, 420, 1, sd=6, sh=1); [tree(c, a, 770, q, shade(GRASS, .2)) for a, q in ((130, .9), (960, .9))]; ridge(c, 860, E1, 30, 700, .4, sd=3); ridge(c, 960, E2, 44, 520, 2, sd=4); ridge(c, 1150, E3, 30, 600, 1, sd=5)
    barge(c, 250, 1040, .9, RED, -.3); tug(c, 860, 1120, .9, .36); [strip(c, a, b, a + 60, b + 6, 14, E4, sh=0) for a, b in ((420, 1250), (620, 1080), (130, 1210), (760, 1290))]
    hourglass(c, 540, 700, 1.75, .25 + .75 * ease(u * 1.1), W2, NAVY, .03 * math.sin(t * 5)); label(c, '3 HOURS', 540, 1080, 96, CREAM, RED, -.03, sh=1.2)
LA = [(-94.04, 33.02), (-91.17, 33.0), (-91.1, 32.6), (-90.9, 32.3), (-91.1, 31.9), (-91.5, 31.5), (-91.6, 31.0), (-89.73, 31.0), (-89.85, 30.65), (-89.55, 30.18), (-89.2, 30.1), (-89.4, 29.75), (-89.1, 29.2), (-89.4, 28.95), (-89.85, 29.3), (-90.2, 29.1), (-90.85, 29.05), (-91.3, 29.35), (-91.85, 29.5), (-92.3, 29.55), (-93.2, 29.78), (-93.85, 29.7), (-93.7, 30.1), (-93.72, 30.6), (-93.55, 31.2), (-94.04, 31.99)]
def s_map(c, t, u, d):
    sheet(c, W1, 'lines'); z = 1 + .10 * ease(u); q = lambda a, b: (540 + (a + 91.55) * 178, 800 - (b - 30.95) * 206)
    with Cam(c, z, *q(-91.98, 29.98)):
        cut(c, [(-80, -80), (W + 80, -80), (W + 80, q(0, 30.25)[1]), (890, q(0, 30.3)[1]), (760, 900), (300, 1000), (-80, q(0, 29.7)[1])], SAND, sh=.8, tex=None)
        cut(c, [q(*p) for p in LA], MUST, sh=1.6, jit=1); ink(c, 'LOUISIANA', q(-92.6, 0)[0] + 10, q(0, 31.75)[1], 84, BROWN)
        x, y = q(-91.98, 29.98); disc(c, x, y, 22, W3, 10, sh=.4)
    k = out_back(ramp(t, .10, .38), 2); yy = y - 700 * (1 - min(1, k)) if k < 1 else y; strip(c, x, yy - 150, x, yy, 13, INKY, 4, sh=.7); disc(c, x, yy - 160, 40, RED, 12, sh=.9)
    if t > .30: label(c, 'LAKE PEIGNEUR', x + 90, y + 130, 62, CREAM, NAVY, -.03, sh=1.1)
def s_deep(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 800, 330, .8); y0, y1 = 560, 1300; waves(c, y0, t, cols=(W1, W2), gap=40); ridge(c, y1, SAND, 14, 500, 1, sd=7, sh=1); slab(c, -60, y1 + 90, W + 60, H + 60, E1, sd=2)
    px = (y1 - y0) / 15; doll(c, 470, y1 + 6, px * 6.0, skin=SKINS[1], coat=RED, legs=RED, stripe='lines', mouth='o', armL=(80 + 20 * math.sin(t * 6), 40), armR=(80 - 20 * math.sin(t * 6), 40), hair='short', haircol=INKY); [disc(c, 500 + 14 * math.sin(t * 5 + i), y1 - px * 6 - 60 - ((t * 190 + i * 110) % 330), 10 + 3 * i, shade(W1, -.4), 8, sh=.2) for i in range(3)]
    x, y = 250 + 20 * u, y0 - 6 + 6 * math.sin(t * 4); cut(c, [(x - 80, y - 20), (x + 60, y - 20), (x + 96, y - 56), (x + 74, y + 26), (x - 56, y + 26)], CREAM, sh=.6); disc(c, x + 72, y - 74, 32, CREAM, 10, sh=.5); cut(c, [(x + 98, y - 84), (x + 136, y - 70), (x + 98, y - 62)], MUST, sh=.3); dot(c, x + 78, y - 82, 5, INKY)
    rule(c, 880, y0, y1, px, {}); depth(c, y0 - 4, '0 FT', 890); depth(c, y1, '15 FT', 890, -.02)
def s_rig(c, t, u, d):
    lakeview(c, t, 900); tip = ramp(t, lake.at(17) - T('s_rig') - .06, d + .5); k = tip ** 1.8; derrick(c, 500 + 60 * k, 960 + 90 * k, 1.02, .62 * k + .01 * math.sin(t * 3), tip < .2)
    if tip > 0: [disc(c, 500 + 300 * math.cos(i), 930 - 90 * math.sin(math.pi * min(1, tip * 1.5 + .1 * i)), 20, W1, 8, sh=.3) for i in range(6)]
    waves(c, 930, t)
def s_gone(c, t, u, d):
    lakeview(c, t, 900); k = ease(ramp(t, 0, .85)); derrick(c, 470 - 40 * k, 1060 + 680 * k, 1.02, .60 - .12 * k)
    waves(c, 930, t, amp=20 - 8 * k); x, y = 560, 950 + 8 * math.sin(t * 5)
    if t > .5: v = out_back(ramp(t, .5, .75), 2); [disc(c, 600 + 60 * i, 975 + 10 * (i % 2), (10 + 6 * i) * max(.05, 1 - ((t * 1.5 + i * .3) % 1)), CREAM, 8, sh=.2) for i in range(4)]; c.save(); c.translate(x - 90, y + 60 * (1 - v)); c.scale(1.2, 1.2); c.rotate(.12 * math.sin(t * 4)); cut(c, [(-60, 0), (-52, -34), (-24, -56), (24, -56), (52, -34), (60, 0)], WHITE, sh=.6); box(c, 0, 0, 146, 14, shade(WHITE, .12), sh=.4); c.restore(); ridge(c, 990, W2, 12, 230, t * 1.6, sd=9, sh=.6)
def s_tower(c, t, u, d):
    sheet(c, SAND, 'grid'); y0, y1 = 330, 1270; k = ease(ramp(t, 0, .4)); slab(c, 60, y1 - 60, W - 60, y1 + 24, BROWN, sh=.6, sd=3) if 0 else None; derrick(c, 300, y1 + 58, (y1 - y0) / 600, legs=False)
    h = (y1 - y0) / 10; slab(c, 590, y1 - h, 960, y1, W2, sh=1, tex='lines', sd=4); ridge(c, y1 - h, W1, 7, 120, t * 2, y1 - h + 26, sd=3, x0=590, x1=960, sh=.3); doll(c, 860, y1, 62, coat=RED); label(c, 'THE LAKE', 775, y1 - h - 70, 58, CREAM, NAVY, .02); label(c, '15 FT', 775, y1 - h / 2 + 4, 52, W4, CREAM, 0, sh=.3)
    if t > lake.at(26) - T('s_tower') - .1: label(c, '150 FT', 520, lerp(700, 640, k), 104, RED, CREAM, -.05, sh=1.3); arrow(c, 520, 500, 160, 60, RED, -math.pi / 2); arrow(c, 520, 800, 160, 60, RED, math.pi / 2)
def s_under(c, t, u, d):
    """From the lake down to 1,300 feet, along the rule."""
    S = 2.6; k = ease(ramp(t, .10, d - .25)); cam = lerp(-430, 1300 * S - 760, k); c.save(); c.translate(0, -cam)
    sheet(c, SKY); [cloud(c, a, b, q) for a, b, q in ((250, -210, .8), (800, -120, .6))]
    ridge(c, -46, GRASS, 14, 500, 1, bottom=100, sd=3); waves(c, 0, t, 80, amp=5, cols=(W1, W2), gap=14, lam=150)
    for i, (a, b, col, tx) in enumerate(((44, 420, E1, 'dots'), (400, 900, E2, None), (880, 1360, E3, 'dots'))): ridge(c, a, col, 16, 420, i, 4600, sd=i + 5, sh=1, tex=tx)
    ridge(c, 1500, SALT2, 60, 700, 1.3, 4700, sd=11, sh=1.6, tex='salt'); [slab(c, a, b, a + w, b + 60, E4, sh=0, sd=int(a)) for a, b, w in ((140, 300, 90), (560, 640, 130), (300, 1040, 110), (640, 1280, 80))]
    for lv in (800, 1000, 1300): y = lv * S; slab(c, 60, y - 130, 760, y + 34, CAVE, sh=-.6, edge=0, sd=lv); [slab(c, a, y - 130, a + 54, y + 34, SALT, sh=.6, tex='salt', sd=a) for a in (200, 380, 560)]
    slab(c, 640, 60, 700, 3500, CAVE, sh=0, sd=5); box(c, 670, 1300 * S - 30, 76, 104, MUST, sh=.5)
    electrician(c, 470, 1300 * S + 32, 120); rule(c, 890, 0, 1300 * S + 60, 50 * S, {}); [depth(c, f * S, f'{f:,} FT', 880, .02 * (-1) ** (f // 100)) for f in (0, 400, 800, 1300)]; c.restore()
def s_elec(c, t, u, d):
    cave(c, 1, t); lamps(c, 1); w = ramp(t, under.at(11) - T('s_elec') - .1, under.at(11) - T('s_elec') + .15); a = lerp(20, 128, ease(w)); electrician(c, 600, 1290, 900, armL=(a, 40 * w), armR=(14, 25), look=(-1, 0) if w > .3 else (0, 0), brow=-1 if w > .3 else 0, mouth='o' if w > .6 else 'flat', lean=-.05 * w)
    for i, (x, y, s) in enumerate(((180, 690, 74), (230, 830, 92), (190, 980, 110))):
        k = ramp(t, under.at(13) - T('s_elec') + .22 * i, under.at(13) - T('s_elec') + .22 * i + .14)
        if k > 0: letters(c, 'BONK', x + 10 * noise_(t + i), y, s * 1.15 * out_back(k, 2), RED, rot=-.12 + .1 * i)
def noise_(t): return math.sin(t * 31) * .6 + math.sin(t * 47) * .4
def s_drums(c, t, u, d):
    cave(c, 1, t, 1330); lamps(c, 1); waves(c, 1010, t * 1.6, amp=20, cols=(rgb('8C8A6A'), rgb('75745A')), gap=60, lam=300)
    for i in range(4): x = -160 + (t * 330 + i * 300) % 1400; hit = math.sin(t * 9 + i * 2); drum(c, x, 1010 + 20 * math.sin(t * 5 + i * 1.7), 1.35, .22 * hit, (RED, W3, RED, MUST)[i])
    ridge(c, 1110, rgb('8C8A6A'), 20, 280, -t * 7, sd=8, sh=.9); ridge(c, 1210, rgb('66664F'), 18, 320, -t * 5, sd=9, sh=.8)
def s_nostream(c, t, u, d):
    cave(c, 1, t); box(c, 760, 720, 420, 640, CREAM, .02, sh=1.4); ink(c, 'MINE MAP', 762, 490, 74, NAVY)
    for i, (s, ok) in enumerate((('SALT', 1), ('LIFT', 1), ('LUNCH', 1), ('STREAM', 0))):
        y = 610 + i * 108; ink(c, s, 590, y, 66, NAVY if ok else RED, 'l')
        if ok: line(c, [(860, y - 30), (884, y - 6), (926, y - 60)], 12, rgb('4F8F4A'))
        elif t > .75: line(c, [(862, y - 56), (922, y - 4)], 13, RED); line(c, [(922, y - 56), (862, y - 4)], 13, RED)
    electrician(c, 300, 1490, 1130, look=(.2, 0) if t < .9 else (0, 0), blink=.95 < t < 1.12, brow=-.6)
    ridge(c, 1330 - 60 * u, rgb('8C8A6A'), 16, 280, -t * 6, sd=8, sh=.9)
FL = [lights.at(4) - .02 + .27 * i for i in range(3)]
def power(tt): return 0.0 if any(a <= tt < a + .135 for a in FL) else 1.0
def s_flick(c, t, u, d):
    on = power(t + T('s_flick')); cave(c, .35 + .65 * on, t); lamps(c, on); box(c, 330, 850, 380, 520, rgb('8A9299'), sh=1.3); box(c, 330, 850, 300, 430, rgb('5C656E'), sh=.3); label(c, 'POWER', 330, 680, 58, MUST, BROWN, 0, sh=.4); y = 800 if on else 930; strip(c, 330, 870, 330, y - 10 if on else y + 40, 40, INKY, sh=.6); disc(c, 330, y if on else y + 50, 42, RED, 10, sh=.7)
    electrician(c, 740, 1330, 900, armL=(84 if on else 66, 14 if on else 10), look=(-.6, 0), mouth='flat', brow=1)
    n = sum(t + T('s_flick') >= a for a in FL)
    if n: letters(c, f'{n}', 540, 440, 300, RED, rot=.06)
def s_out(c, t, u, d):
    cave(c, 1, t); lamps(c, 1); box(c, 880, 900, 260, 640, MUST, sh=1.2); box(c, 880, 920, 200, 560, INKY, sh=0); label(c, 'UP', 880, 560, 86, RED, CREAM, 0); 
    for i in range(3): x = -80 + 420 * u * 1.5 + i * 235; st = math.sin(t * 16 + i * 2); doll(c, x, 1280 - 16 * abs(st), 640, skin=SKINS[i], coat=(RED, W2, GRASS)[i], hat='hard', hatcol=(MUST, WHITE, MUST)[i], lamp=1, walk=st, lean=.10, armL=(40 * st, 50), armR=(-40 * st, 60), look=(1, 0), mouth='gasp', brow=-1)
def s_four(c, t, u, d):
    on = 0 if int(t * 7.5) % 2 else 1; sheet(c, rgb('1D1A2B')); slab(c, -60, 330, W + 60, 1240, shade(SALT2, .45), sh=0, tex='salt', sd=2); cut(c, [(-60, -60), (W + 60, -60), (W + 60, 420), (700, 390), (400, 430), (-60, 380)], shade(SALT2, .62), sh=1.3); ridge(c, 1210, shade(SALT2, .55), 12, 500, 2, sd=4, sh=1.2)
    for x in (240, 540, 840): g = cairo.RadialGradient(x, 720, 10, x, 720, 330); g.add_color_stop_rgba(0, 1, .95, .7, .55); g.add_color_stop_rgba(1, 1, .9, .5, 0); c.set_source(g); c.arc(x, 720, 330, 0, 7); c.fill()
    for i, x in enumerate((180, 420, 660, 900)): q = math.sin(t * 13 + i * 1.6); doll(c, x, 1300, 690, skin=SKINS[(i + 1) % 4], coat=(RED, W2, GRASS, MUST)[i], hat='hard', hatcol=WHITE, back=True, haircol=(BROWN, INKY, BROWN, INKY)[i], lamp=0, armL=(138 + 14 * q, 20), armR=(138 - 14 * q, 20)); [disc(c, x - 70 + 50 * k, 780 + ((t * 420 + k * 90 + i * 60) % 380), 12, SALT, 6, sh=.2) for k in range(3)]
    label(c, 'NOT LOOKING', 540, 420, 76, CREAM, RED, -.02, sh=1.1)
def s_drive(c, t, u, d):
    cave(c, .9, t); lamps(c, 1); x = lerp(-60, 720, out_cubic(u * 1.05)); g = cairo.LinearGradient(x + 300, 0, x + 900, 0); g.add_color_stop_rgba(0, 1, .95, .65, .55); g.add_color_stop_rgba(1, 1, .95, .65, 0); c.set_source(g); c.move_to(x + 320, 1080); c.line_to(x + 1000, 900); c.line_to(x + 1000, 1260); c.close_path(); c.fill()
    truck(c, x, 1262 - 8 * abs(math.sin(t * 14)), 1.45, 4); [disc(c, x - 420 - 70 * i, 1240 - 20 * i * ((t * 3) % 1), 26 + 8 * i, SALT2, 8, sh=.3) for i in range(3)]
def s_lift(c, t, u, d):
    sheet(c, E3, 'dots'); ridge(c, 420, SALT2, 20, 500, 1, sd=4, sh=1, tex='salt'); slab(c, 330, -60, 750, H + 60, CAVE, sh=-.8, edge=0, sd=2); [strip(c, x, -60, x, H, 14, shade(MUST, .3), sh=.4) for x in (356, 724)]
    k = t / (lift.at(4) - T('s_lift')) * 4; n = min(3, int(k)); f = k - int(k) if k < 4 else 1; y = lerp(1215, 330, ease(min(1, f * 1.12))); strip(c, 540, -60, 540, y - 250, 10, INKY, sh=.3)
    box(c, 540, y - 60, 330, 400, shade(MUST, .55), sh=1); [face(c, 440 + 100 * i, y - 30 - 10 * (i % 2), 48, SKINS[(i + n) % 5], hat='hard', hatcol=(MUST, WHITE, RED)[(i + n) % 3], lamp=1, look=(0, -1), mouth='o') for i in range(3)]; box(c, 540, y + 90, 330, 110, MUST, sh=.7, tex='lines'); box(c, 540, y - 260, 350, 34, MUST, sh=.7); [strip(c, 540 + s * 160, y - 250, 540 + s * 160, y + 130, 18, MUST, sh=.5) for s in (-1, 1)]
    box(c, 900, 760, 230, 320, CREAM, .03, sh=1.2); ink(c, 'TRIPS', 900, 680, 58, NAVY); [strip(c, 836 + i * 42, 730, 828 + i * 42, 870, 16, RED, sh=.3) for i in range(n + 1)]
def s_lives(c, t, u, d):
    sheet(c, rgb('F6D98B'), 'dots'); [c.save() or c.translate(540, 700) or c.rotate(i * math.pi / 8 + t * .15) or cut(c, [(-40, -300), (40, -300), (110, -1500), (-110, -1500)], shade(rgb('F6D98B'), -.35), sh=0, edge=0) or c.restore() for i in range(16)]; ridge(c, 1130, GRASS, 16, 500, 1, sd=3)
    for i, x in enumerate((230, 430, 640, 850)): j = abs(math.sin(t * 8 + i)); doll(c, x, 1150 - 30 * j, 520, skin=SKINS[(i + 2) % 5], coat=(W2, RED, NAVY, GRASS)[i], hat='hard', hatcol=(WHITE, MUST, MUST, RED)[i], armL=(150, 10), armR=(150, 10), mouth='grin', lamp=0)
    electrician(c, 330, 1330 - 24 * abs(math.sin(t * 7)), 640, armL=(150, 0), armR=(30, 90), mouth='smile'); doll(c, 740, 1330 - 24 * abs(math.sin(t * 7 + 1)), 640, skin=SKINS[0], coat=MUST, hat='hard', hatcol=WHITE, armL=(150, 0), armR=(150, 0), mouth='grin', lamp=0, beard=True); label(c, 'EVERYBODY', 540, 400, 120, CREAM, RED, -.03, sh=1.3)
def s_whirl(c, t, u, d):
    sheet(c, GRASS, 'dots'); [disc(c, 540 + math.cos(a) * r, 780 + math.sin(a) * r * 1.12, 46, shade(GRASS, .18 + .05 * (i % 3)), 9, sh=.7) for i in range(26) for a, r in ((i * .2417 * math.pi, 560 + 60 * (i * 7 % 5) / 4),)]; whirl_top(c, 540, 780, 470, t + 2)
    for i in range(4): a = t * 1.25 + i * 1.6; r = 380 - 46 * i - 50 * u; c.save(); c.translate(540 + math.cos(a) * r, 780 + math.sin(a) * r); c.rotate(a + math.pi / 2); box(c, 0, 0, 120 - 12 * i, 54 - 5 * i, (RED, MUST, NAVY, CREAM)[i], sh=.8); box(c, 0, 0, 80 - 8 * i, 24, shade((RED, MUST, NAVY, CREAM)[i], .25), sh=0); c.restore()
    if t > whirl.at(7) - T('s_whirl') - .05: k = ease(ramp(t, whirl.at(7) - T('s_whirl') - .05, whirl.at(7) - T('s_whirl') + .3)); box(c, 540, 1190, 900 * k, 60, MUST, sh=1); [line(c, [(540 - 440 * k + 88 * k * i, 1165), (540 - 440 * k + 88 * k * i, 1195)], 5, BROWN) for i in range(11)]; label(c, '¼ MILE', 540, 1290, 104, CREAM, RED, .02, sh=1.2)
def s_swallow(c, t, u, d):
    lakeview(c, t, 760); waves(c, 830, t, amp=16); vortex(c, 540, 1010, 500, 330, t, flat=.34); disc(c, 540, 1352, 60, INKY, 10, ry=20, sh=0)
    t0, t1 = whirl.at(15) - T('s_swallow') - .15, whirl.at(17) - T('s_swallow') - .15; n = int(clamp((t - t0) / (t1 - t0)) * 11 + .001)
    for i in range(3): f = ((t * 1.7 + i / 3) % 1); a = f * 5 + i * 2; r = 420 * (1 - f) ** 1.2; x, y = 540 + math.cos(a) * r, 1010 + 300 * f + math.sin(a) * r * .3; barge(c, x, y, .85 * (1 - .75 * f), (RED, MUST, NAVY)[i], .5 * f * math.cos(a), f < .6) if t < t1 + .1 or i else None
    if t > t1: f = ramp(t, t1, d); tug(c, 540 + 330 * math.cos(3.6 + 4 * f) * (1 - f), 960 + 330 * f + 60 * math.sin(3.6 + 4 * f), 1.25 * (1 - .8 * f * f), .2 + 1.0 * f)
    box(c, 540, 440, 900, 230, CREAM, -.01, sh=1.2); ink(c, f'BARGES: {n}', 540, 430, 88, NAVY); [cut(c, [(120 + i * 77, 478), (182 + i * 77, 478), (174 + i * 77, 512), (128 + i * 77, 512)], RED if i < n else SAND, sh=.4, sd=i) for i in range(11)]
def s_land(c, t, u, d):
    lakeview(c, t, 760, False); k = ease(ramp(t, .15, d + .2)); ridge(c, 1120, W2, 18, 300, t * 2, sd=4); vortex(c, 250, 1190, 430, 330, t, flat=.34); c.save(); c.translate(980, 1240); c.rotate(-.42 * k); c.translate(-980 - 60 * k, -1240 + 170 * k)
    cut(c, [(330, 840), (W + 400, 820), (W + 400, 1700), (560, 1660), (470, 1300), (380, 1080)], E1, sh=1.5, tex='dots'); cut(c, [(300, 860), (330, 810), (W + 400, 786), (W + 400, 870)], GRASS, sh=.6)
    [tree(c, x, 824, s, col, kind=q) for x, s, q, col in ((390, 1.3, 0, shade(GRASS, .25)), (560, 1.6, 1, rgb('4F7F4F')), (760, 1.2, 0, shade(GRASS, .2)), (930, 1.7, 1, rgb('5B8A4A')))]; c.restore()
    tree(c, 330 - 60 * k, 1010 + 260 * k, .9, shade(GRASS, .3), rot=-1.0 - k); label(c, '65 ACRES', 400, 480, 120, CREAM, RED, -.03, sh=1.3)
def s_canal(c, t, u, d):
    """The canal runs off to the sea on the left; the lake was on the right. Then the arrow turns round."""
    q = ramp(t, canal.at(6) - T('s_canal'), canal.at(8) - T('s_canal') + .1); fl = ease(q); v = lerp(1, -1, fl); sheet(c, SKY, 'dots'); cloud(c, 260, 330, .8); cloud(c, 860, 430, .6); ridge(c, 830, GRASS, 22, 500, 2, sd=3); [tree(c, a, 850, .9, shade(GRASS, .2)) for a in (90, 210, 520)]
    slab(c, 690, 820, W + 60, H, shade(CAVE, .1), sh=0, sd=8); cut(c, [(-60, 1130), (720, 1130), (690, 1300), (730, 1480), (690, H + 60), (-60, H + 60)], E1, sh=1.4, tex='dots'); [ridge(c, a, b, 14, 400, i, sd=i, x0=720, sh=.8) for i, (a, b) in enumerate(((1610, W3), (1660, W4)))]
    off = -(S_int(t, canal.at(6) - T('s_canal'), canal.at(8) - T('s_canal') + .1)) * 1.0
    ridge(c, 960, W2, 13, 260, off * 2.2, 1150, sd=2, x1=742, sh=.8); ridge(c, 1020, W1, 11, 230, off * 3, 1150, sd=3, x1=736, sh=.4); ridge(c, 1080, W3, 10, 250, off * 2.6, 1160, sd=5, x1=730, sh=.4)
    if fl > .5: k = ramp(t, canal.at(8) - T('s_canal') - .1, canal.at(10) - T('s_canal') + .2); yb = lerp(1000, 1620, k * k); [strip(c, 740 + 26 * i, 968 + 8 * i, 752 + 34 * i, yb - 30 * (i % 2), 46, (W2, W1, W3)[i % 3], 60, sh=.5) for i in range(4)]; [disc(c, 800 + 90 * math.cos(i * 2.1), 1620 - 60 * abs(math.sin(t * 7 + i)), 30, W1, 8, sh=.4) for i in range(6 if k > .95 else 0)]
    tug(c, 330 - 30 * off * 1.2, 985 + 5 * math.sin(t * 6), .95 if v > 0 else .95, .02); strip(c, 420, 830, 420, 560, 26, BROWN, sh=.6); c.save(); c.translate(420, 560); c.rotate(math.pi * (1 + fl) + .05 * math.sin(t * 9) * (1 if 0 < q < 1 else 0)); arrow(c, 0, 0, 470, 190, RED, 0, 1.2); c.restore(); pin(c, 420, 560, 15)
    label(c, 'TO THE SEA' if fl < .5 else 'NEVER MIND', 420, 390, 72, CREAM, NAVY, -.02, sh=1)
    if t > canal.at(13) - T('s_canal') - .1: label(c, '2 DAYS', 850, 640, 84, MUST, BROWN, .04, sh=1.1)
def S_int(t, a, b):       # how far the water has gone: forward, then slower, then back
    if t < a: return t
    if t < b: q = (t - a) / (b - a); return a + (t - a) - (t - a) * q
    return a - (t - b)
def s_pop(c, t, u, d):
    lakeview(c, t, 760); P = [(210, 940), (540, 900), (850, 950), (330, 1080), (690, 1070), (930, 1170), (160, 1200), (460, 1230), (770, 1290)]; O = (4, 1, 6, 2, 8, 0, 5, 3, 7); t0 = canal.at(16) - T('s_pop') - .1; n = 0; ridge(c, 840, W1, 14, 260, t * 1.6, sd=2, sh=.6)
    for r, y in enumerate((900, 1040, 1180)):
        ridge(c, y - 10, (W2, W1, W3)[r], 14, 260, t * 1.6 * (-1) ** r, sd=r + 3, sh=.6)
        for i, (x, yy) in enumerate(P[r * 3:r * 3 + 3]):
            a = t0 + .19 * O[r * 3 + i]; f = t - a
            if f > 0: n += 1; h = 230 * abs(math.sin(min(f * 4.2, math.pi))) * (1 if f * 4.2 < math.pi else 0) + 6 * math.sin(t * 5 + i); barge(c, x, yy - h, .84, (RED, MUST, NAVY, W4)[(r * 3 + i) % 4], .25 * math.sin(f * 9) * math.exp(-f * 2.5), i != 1); [disc(c, x + 130 * math.cos(k * 1.3 + 3.3), yy - 120 * f * (1 - f) * 4 * .8, 15, WHITE, 7, sh=.2) for k in range(4) if f < .55]
        ridge(c, y + 62, (W1, W3, W2)[r], 12, 240, -t * 1.6 * (-1) ** r, sd=r + 6, sh=.5)
    label(c, f'{n} OF 11', 540, 450, 130, CREAM, RED, -.02, sh=1.3)
def oil(c, x, y, s, **k): k.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[4], coat=NAVY, shirt=WHITE, tie=MUST, hat='hard', hatcol=INKY, lamp=0, hair='side', haircol=BROWN, **k)
def salt(c, x, y, s, **k): k.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[1], coat=rgb('8C5A6B'), shirt=WHITE, tie=W2, hat='hard', hatcol=WHITE, lamp=0, tash=True, haircol=rgb('6B5B50'), **k)
def floor_(c, a, b, y=1240): sheet(c, a, 'lines'); ridge(c, y, b, 5, 700, 1, sd=3, sh=1)
def s_plug(c, t, u, d):
    floor_(c, rgb('E3B7A0'), E2); w = 6 * math.sin(t * 12); oil(c, 270, 1290, 830, armR=(88 + w, 0), armL=(20, 10), look=(1, 0), brow=1, mouth='talk' if int(t * 6) % 2 else 'flat'); salt(c, 810, 1290, 830, armL=(88 - w, 0), armR=(20, 10), look=(-1, 0), brow=1, mouth='flat' if int(t * 6) % 2 else 'talk')
    chain(c, 540, -40, 1010); plug(c, 540, 1080, 1.0); label(c, 'OIL', 250, 1090, 84, INKY, CREAM, -.04); label(c, 'SALT', 830, 1090, 84, WHITE, NAVY, .04); letters(c, '?', 540, 640, 300, RED, rot=.08 * math.sin(t * 5))
def s_money(c, t, u, d):
    floor_(c, rgb('BFD0C0'), E2); k = ease(ramp(t, who.at(8) - T('s_money') - .1, who.at(13) - T('s_money'))); oil(c, 230, 1290, 820, armR=(84, 10), armL=(16, 10), look=(1, .5), mouth='frown', brow=-1); salt(c, 850, 1290, 820, armL=(84, 10), armR=(16, 10), look=(-1, .5), mouth='smile' if k > .6 else 'flat')
    label(c, 'OIL', 215, 1100, 76, INKY, CREAM, -.04); label(c, 'SALT', 865, 1100, 76, WHITE, NAVY, .04); x = lerp(430, 640, k); c.save(); c.translate(x, 860); c.rotate(-.05 + .1 * k); box(c, 0, 0, 420, 200, rgb('CFE3C4'), sh=1.3); box(c, 0, 0, 380, 160, rgb('E3F0DA'), sh=0); ink(c, '$32,000,000' if t > who.at(14) - T('s_money') - .1 else 'PAY: SALT', 0, 26, 70, rgb('2F5E3A')); c.restore()
    if t > who.at(14) - T('s_money') - .1: label(c, '$32 MILLION', 540, 390, 130, MUST, BROWN, -.03, sh=1.3)
def s_door(c, t, u, d):
    """The drill comes through somebody's ceiling."""
    sheet(c, rgb('B9A9B8'), 'salt'); slab(c, -60, -60, W + 60, 560, E2, sh=0, tex='dots', sd=2); cut(c, [(-60, 440), (W + 60, 420), (W + 60, 590), (640, 600), (600, 560), (480, 560), (440, 600), (-60, 580)], SALT, sh=1.3, tex='salt'); ridge(c, 1260, SALT, 8, 600, 1, sd=3, sh=1.2)
    k = out_cubic(ramp(t, .25, .55)); y = lerp(440, 630, k); strip(c, 540, -60, 540, y - 80, 64, rgb('7B858D'), sh=.9); [strip(c, 512, a, 568, a + 34, 12, rgb('4E565E'), sh=0) for a in range(int(y) - 760 + int(t * 300) % 80, int(y) - 100, 80)]; cut(c, [(460, y - 90), (620, y - 90), (600, y - 20), (566, y + 36), (540, y + 4), (514, y + 36), (480, y - 20)], MUST, sh=1.1)
    if k > .1: [disc(c, 540 + (i - 3) * 60, 600 + ((t - .25) * 900 + i * 53) % 640, 15 + i % 3 * 5, SALT, 7, sh=.4) for i in range(7) if t < 1.6]
    a = 1 if t > .4 else 0; doll(c, 540, 1490, 780, skin=SKINS[3], coat=GRASS, hat='hard', lamp=1, look=(0, -1 if a else .4), mouth='gasp' if a else 'smile', brow=-1 if a else 0, armL=(46, 60), armR=(46, 60)); slab(c, 180, 1190, 900, 1240, E3, sh=1.2, sd=4); [strip(c, x, 1240, x, 1480, 40, E4, sh=.5) for x in (240, 840)]; box(c, 380, 1160, 130, 56, CREAM, sh=.6); box(c, 380, 1160, 130, 14, GRASS, sh=0); box(c, 700, 1146, 60, 90, RED, sh=.6)
    label(c, 'DOWNSTAIRS', 540, 330, 100, CREAM, NAVY, -.02, sh=1.2)
def s_report(c, t, u, d):
    sheet(c, E2, 'lines'); c.save(); c.translate(540, 800); c.rotate(-.04 + .02 * u); z = 1 + .06 * ease(u); c.scale(z, z); box(c, 26, 30, 800, 1060, SAND, .03, sh=1); box(c, 0, 0, 800, 1060, CREAM, sh=1.4); ink(c, 'OFFICIAL REPORT', 0, -400, 98, NAVY); line(c, [(-340, -360), (340, -360)], 7, NAVY)
    for i in range(6): line(c, [(-330, -290 + i * 48), (330 - (i * 97 % 200), -290 + i * 48)], 13, SAND)
    ink(c, 'CAUSE:', -330, 110, 96, NAVY, 'l'); line(c, [(-60, 112), (330, 112)], 8, NAVY); [line(c, [(-330, 200 + i * 48), (330 - (i * 71 % 180), 200 + i * 48)], 13, SAND) for i in range(6)]
    if t > report.at(4) - T('s_report') - .05: k = out_back(ramp(t, report.at(4) - T('s_report') - .05, report.at(4) - T('s_report') + .14), 2); c.save(); c.translate(130, 60); c.rotate(-.16); c.scale(2 - k, 2 - k); letters(c, '?', 0, 90, 260, RED, sh=.5); c.restore()
    c.restore(); box(c, 950, 1090, 60, 420, MUST, .25, sh=1)
def s_look(c, t, u, d):
    """The lake is back, the mine is under it, and somebody would have to go and look."""
    k = ease(ramp(t, .25, d)); c.save(); c.translate(0, -250 * k); sheet(c, SKY, 'dots'); cloud(c, 260, 330, .8); c.rectangle(0, 700, W, 2400); c.set_source_rgb(*W3); c.fill(); waves(c, 640, t, amp=12, cols=(W1, W2, W3), gap=46)
    c.save(); c.translate(540, 640); by = 6 * math.sin(t * 4); doll(c, 0, 230 + by, 620, coat=rgb('B07A3C'), skin=SKINS[0], armL=(50, 60), armR=(50, 70), look=(0, 1), mouth='frown', brow=-1); disc(c, 0, -262 + by, 118, rgb('C98A3A'), 14, sh=.8); disc(c, 0, -254 + by, 78, shade(W1, -.4), 12, sh=0); face(c, 0, -254 + by, 58, SKINS[0], look=(0, 1), mouth='frown', brow=-1, cheeks=False); c.restore(); waves(c, 740, t, 1000, amp=12, cols=(W1, W2), gap=46)
    for y, col in ((930, W4), (1150, shade(W4, .3))): ridge(c, y, col, 18, 500, t + y, sd=y, sh=.4)
    cut(c, [(-60, 620), (150, 640), (230, 1000), (350, 1290), (300, 2300), (-60, 2300)], E2, sh=1.3, tex='dots'); cut(c, [(W + 60, 620), (930, 640), (850, 1000), (730, 1290), (780, 2300), (W + 60, 2300)], E2, sh=1.3, tex='dots'); slab(c, 200, 1330, 880, 2300, E3, sh=0, sd=3); cut(c, [(200, 1300), (880, 1300), (940, 1620), (140, 1620)], INKY, sh=0); label(c, 'THE MINE', 540, 1270, 84, CREAM, NAVY, .02); letters(c, '?', 540, 1555, 230, MUST)
    c.restore()
def s_quote(c, t, u, d):
    floor_(c, rgb('C7B58F'), E3, 1330); box(c, 540, 700, 760, 640, rgb('A98B5F'), sh=1); w = ease(ramp(t, report.at(19) - T('s_quote') - .1, report.at(19) - T('s_quote') + .25)); doll(c, 540, 1500, 1000, skin=SKINS[0], coat=rgb('7A7F6B'), shirt=WHITE, tie=RED, hair='rim', haircol=rgb('8A8078'), glasses=True, armL=(lerp(20, 62, w), lerp(60, 84, w)), armR=(lerp(20, 62, w), lerp(60, 84, w)), mouth='talk' if int(t * 7) % 2 else 'flat', brow=-1 * w, blink=.55 < t < .68, tilt=.07 * w)
    slab(c, 60, 1250, W - 60, 1310, E1, sh=1.2, sd=3); slab(c, 90, 1310, W - 90, H + 60, E2, sh=.6, sd=4); box(c, 290, 1215, 260, 70, CREAM, -.03, sh=.7); box(c, 300, 1190, 260, 26, SAND, .02, sh=.5); box(c, 800, 1200, 90, 100, RED, sh=.6)
def s_end(c, t, u, d):
    """The hand takes the chain. The last picture is the first one again."""
    k = ease(ramp(t, end.at(2) - T('s_end') - .15, d - .30)); y = lerp(985, 720, k)
    if k < .30:
        lakeview(c, t, 830); cut(c, [(-60, 800), (110, 800), (200, 980), (420, 1190), (480, 1230), (480, 1500), (-60, 1500)], E1, sh=1.4); cut(c, [(W + 60, 800), (970, 800), (880, 980), (660, 1190), (600, 1230), (600, 1500), (W + 60, 1500)], E1, sh=1.4); slab(c, -60, 1500, W + 60, H + 60, E3, sh=1, sd=2); slab(c, 484, 1200, 596, 1560, INKY, sh=0, sd=3); cut(c, [(190, 1560), (890, 1560), (950, 1900), (130, 1900)], CAVE, sh=0)
        cut(c, [(120, 815), (960, 815), (880, 980), (660, 1195), (420, 1195), (200, 980)], W3, sh=0); ridge(c, 826, W1, 8, 200, t * 2, 900, sd=3, x0=118, x1=962, sh=.4); barge(c, 270, 822, .62, RED); tug(c, 850, 820, .72); chain(c, 540, -40, y + 100); plug(c, 540, 1185 - 300 * k, 1.15)
    else: basin(c, (t - d) * 1.0, 0.0); chain(c, 540, -40, y - 80); plug(c, 540, y, 1.15)
    hand_(c, 556, lerp(620, 400, k) - 90 * ease(ramp(t, d - .4, d)) * 6, 1.15)
SHOTS = [(0, s_drain), (hook.at(9) - .06, s_three), (lake.t0 - .06, s_map), (lake.at(3) - .06, s_deep), (lake.at(11) - .06, s_rig), (lake.at(19) - .04, s_gone), (lake.at(23) - .08, s_tower), (under.t0 - .06, s_under), (under.at(9) - .08, s_elec), (drums.t0 - .05, s_drums), (drums.at(8) - .12, s_nostream),
         (lights.t0 - .05, s_flick), (lights.at(6) - .06, s_out), (lights.at(10) - .06, s_four), (lights.at(16) - .08, s_drive), (lift.t0 - .06, s_lift), (lift.at(4) - .06, s_lives), (whirl.t0 - .06, s_whirl), (whirl.at(13) - .08, s_swallow), (whirl.at(19) - .06, s_land), (canal.t0 - .06, s_canal), (canal.at(15) - .08, s_pop),
         (who.t0 - .06, s_plug), (who.at(5) - .08, s_money), (who.at(15) - .08, s_door), (report.t0 - .06, s_report), (report.at(8) - .08, s_look), (report.at(16) - .08, s_quote), (end.t0 - .06, s_end)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_map=(1, 0), s_tower=(1, 0), s_drums=(-1, 0), s_whirl=(0, -1), s_canal=(1, 0), s_plug=(-1, 0), s_report=(0, 1)), frame=dict(col=W4, inner=NAVY, kind='wave'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': sel = SHOTS; w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/claude-0/s1.jpg', 6 if len(ids) * len(w) > 8 else 4, .32 if len(ids) * len(w) > 8 else .45)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
