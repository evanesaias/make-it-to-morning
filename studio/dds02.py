"""Dusty Disasters DS02: the Great Michigan Pizza Funeral, 1973, told as an order of service.
python3 dds02.py sheet | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .06
PLAN = [('hook', 0, G), ('dead', G, G), ('cause', G, .10), ('mice', G, .52), ('call', G, G), ('grave', .42, G), ('lunch', G, .10), ('lab', G, .10), ('quote', G, .16), ('court', G, .14), ('end', G, .60)]
L, TOTAL = timeline('dds02', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, dead, cause, mice, call, grave, lunch, lab, quote, court, end = [L[k] for k, _, _ in PLAN]
TOM, TOM_D, CHEESE, CRUST, MUSH, BASIL = rgb('D9482B'), rgb('A8321C'), rgb('F6D27A'), rgb('C9853F'), rgb('EADCC4'), rgb('4F7F4F'); SKY, LAWN, SOIL, SOIL2, PIT = rgb('C9D3CF'), rgb('8A9A62'), rgb('7E5230'), rgb('633F27'), rgb('2B1D1A'); LAV = rgb('CFC6DA'); BLACK = rgb('26242C')
# ---------- things ----------
def shroom(c, x, y, s, rot=0):
    """A slice of mushroom."""
    c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-34 * s, 0), (-30 * s, -20 * s), (-12 * s, -34 * s), (12 * s, -34 * s), (30 * s, -20 * s), (34 * s, 0), (12 * s, 4 * s), (13 * s, 32 * s), (-13 * s, 32 * s), (-12 * s, 4 * s)], MUSH, sh=.35, jit=1); line(c, [(-15 * s, -6 * s), (15 * s, -6 * s)], 5 * s, shade(MUSH, .28)); c.restore()
SPOTS = [(-.42, -.40, .3), (.30, -.48, -.5), (.02, -.05, .9), (-.52, .14, -.4), (.50, .10, .2), (-.18, .50, 2.2), (.34, .50, -1.0)]
def pizza(c, x, y, r, rot=0, flat=1.0, tops=True, sh=1.0):
    c.save(); c.translate(x, y); c.scale(1, flat); c.rotate(rot); disc(c, 0, 0, r, CRUST, 20, sh=sh); disc(c, 0, 0, r * .86, TOM, 18, sh=.2); disc(c, 0, 0, r * .80, CHEESE, 16, sh=.2)
    if tops: [shroom(c, a * r, b * r, r / 170, q) for a, b, q in SPOTS]
    c.restore()
def slice_(c, x, y, s, rot=0, bite=0):
    c.save(); c.translate(x, y); c.rotate(rot); p = [(-60, -90), (60, -90)] + ([(26, 20), (6, 8), (-14, 26), (-32, 10)] if bite else [(0, 90)]); cut(c, [(a * s, b * s) for a, b in p], CHEESE, sh=.7); box(c, 0, -96 * s, 142 * s, 30 * s, CRUST, sh=.4); shroom(c, -8 * s, -48 * s, .5 * s, .3); (None if bite else shroom(c, 8 * s, 6 * s, .4 * s, -.4)); c.restore()
def carton(c, x, y, w, rot=0): c.save(); c.translate(x, y); c.rotate(rot); box(c, 0, 0, w, w * .20, WHITE, sh=.6); box(c, 0, 0, w, w * .07, TOM, sh=0); c.restore()
def mario(c, x, y, s, **k):
    k.setdefault('mouth', 'smile'); k.setdefault('hat', 'chef'); k.setdefault('coat', rgb('E9E2D2')); k.setdefault('apron', TOM); return doll(c, x, y, s, skin=SKINS[0], hair='short', haircol=INKY, tash=True, **k)
def governor(c, x, y, s, **k): return doll(c, x, y, s, skin=SKINS[4], coat=NAVY, shirt=WHITE, tie=rgb('7A2E3A'), legs=NAVY, hair='side', haircol=rgb('6B6460'), **k)
FOLK = [dict(skin=SKINS[1], coat=BLACK, hair='bun', haircol=BROWN), dict(skin=SKINS[0], coat=rgb('4A4E63'), hat='bowler', hatcol=BLACK), dict(skin=SKINS[3], coat=rgb('3E3B45'), hair='curls', haircol=INKY), dict(skin=SKINS[4], coat=rgb('5B4A52'), hair='long', haircol=rgb('B5803E')), dict(skin=SKINS[2], coat=BLACK, hat='flat', hatcol=rgb('5E5A55')), dict(skin=SKINS[0], coat=rgb('3A4A4A'), hair='rim', haircol=rgb('9A948A'), glasses=True)]
def folk(c, i, x, y, s, **k): q = dict(FOLK[i % 6]); q.update(k); q.setdefault('mouth', 'frown'); q.setdefault('brow', -.6); q.setdefault('legs', BLACK); return doll(c, x, y, s, **q)
def mouse(c, x, y, s, look=1, munch=0, bib=True):
    c.save(); c.translate(x, y); c.scale(look * s, s); g = rgb('B9B4BC'); line(c, [(-80, -8), (-130, -20), (-150, -70), (-190, -80)], 9, rgb('E5A8A0')); cut(c, [(-90, 0), (-84, -70), (-30, -118), (40, -108), (64, -40), (56, 0)], g, sh=.7); [disc(c, a, -178, 36, k, 11, sh=.5) for a, k in ((-2, g), (62, g))]; [disc(c, a, -178, 21, rgb('E5A8A0'), 9, sh=0) for a in (-2, 62)]
    cut(c, [(-20, -120), (-10, -166), (40, -180), (84, -158), (134, -112), (90, -86), (10, -84)], g, sh=.5); dot(c, 62, -136, 8, INKY); disc(c, 134, -112, 10, rgb('D9786C'), 8, sh=.2); [line(c, [(104, -106), (150, -96 + 16 * i)], 2.5, INKY, .6) for i in (-1, 0, 1)]
    if bib: cut(c, [(-4, -84), (62, -84), (72, -26), (28, -10), (-10, -26)], WHITE, sh=.3); shroom(c, 30, -44, .5)
    disc(c, 78, -52 - 6 * munch, 15, g, 8, sh=.4); c.restore()
def can(c, x, y, s, swell=0, ok=True):
    c.save(); c.translate(x, y); c.scale(s, s); w = 24 * swell
    cut(c, [(-62, -160), (62, -160), (62 + w, -110), (62 + w * 1.6, -80), (62 + w, -50), (62, 0), (-62, 0), (-62 - w, -50), (-62 - w * 1.6, -80), (-62 - w, -110)], rgb('A9B2B8'), sh=.8, jit=1); cut(c, [(-60, -136), (60, -136), (62 + w * 1.5, -80), (60, -24), (-60, -24), (-62 - w * 1.5, -80)], BASIL, sh=0, jit=1); disc(c, 0, -80, 40, CREAM, 14, sh=.2); shroom(c, 0, -78, .8)
    disc(c, 0, -160, 62, shade(rgb('A9B2B8'), -.35), 16, ry=12 + 16 * swell, sh=.3); c.restore()
def dump(c, x, y, s, tip=0, n=5, ribbon=True, col=rgb('46607A')):
    c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.translate(-250, -90); c.rotate(-tip); [carton(c, 60 + 62 * (i % 4), -96 - 24 * (i // 4), 120, .06 * (-1) ** i) for i in range(n)]; cut(c, [(-20, -96), (290, -96), (270, 0), (0, 0)], col, sh=.9, tex='lines')
    if ribbon: strip(c, -8, -52, 282, -52, 22, BLACK, sh=.3); disc(c, 130, -52, 24, BLACK, 8, sh=.4)
    c.restore(); cut(c, [(50, -50), (50, -220), (150, -220), (196, -134), (252, -118), (252, -50)], TOM_D, sh=.8); cut(c, [(72, -136), (72, -198), (140, -198), (170, -136)], rgb('BFD6D6'), sh=0); face(c, 108, -150, 28, SKINS[1], hat='flat', hatcol=BLACK, mouth='frown', brow=-1); box(c, 0, -60, 500, 22, BLACK, sh=.4)
    for a in (-190, -90, 178): disc(c, a, -36, 42, INKY, 14, sh=.5); disc(c, a, -36, 17, SAND, 9, sh=0)
    c.restore()
def flower(c, x, y, r, col, i=0): [disc(c, x + math.cos(a + i) * r * .55, y + math.sin(a + i) * r * .55, r * .52, shade(col, .05 * (k % 2)), 8, sh=.3) for k, a in enumerate((0, 1.26, 2.51, 3.77, 5.03))]; disc(c, x, y, r * .30, shade(col, .3) if col != WHITE else MUST, 8, sh=.2)
def wreath(c, x, y, R, red=1, white=1, stand=True):
    if stand: strip(c, x - R * .5, y + R * 1.9, x, y - R * .6, 18, BROWN, sh=.5); strip(c, x + R * .5, y + R * 1.9, x, y - R * .6, 18, BROWN, sh=.5)
    for i in range(20): a = i * math.pi / 10; c.save(); c.translate(x + math.cos(a) * R, y + math.sin(a) * R); c.rotate(a + .8); cut(c, [(-R * .24, 0), (0, -R * .13), (R * .28, 0), (0, R * .13)], shade(BASIL, .1 * (i % 3)), sh=.4); c.restore()
    for i in range(12):
        a = i * math.pi / 6 + .1; k = (red, white)[i % 2]
        if k > .02: flower(c, x + math.cos(a) * R, y + math.sin(a) * R, R * .25 * out_back(k, 2), (TOM, WHITE)[i % 2], i)
def bubble(c, x, y, s, way=1): cut(c, [(x - 70 * s, y - 50 * s), (x + 70 * s, y - 56 * s), (x + 80 * s, y + 34 * s), (x + 10 * s, y + 38 * s), (x - way * 40 * s, y + 80 * s), (x - 24 * s, y + 38 * s), (x - 78 * s, y + 36 * s)], WHITE, sh=.7); shroom(c, x, y - 6 * s, .95 * s)
def page(c, u=0, dx=0):
    """The order of service, printed on cream."""
    sheet(c, rgb('6B4A3A'), 'lines'); c.save(); c.translate(540 + dx, 780); c.rotate(-.02 + .015 * u); z = 1 + .05 * ease(u); c.scale(z, z); box(c, 16, 22, 840, 1130, SAND, .015, sh=1); box(c, 0, 0, 840, 1130, CREAM, sh=1.5); [c.rectangle(-a / 2, -b / 2, a, b) or c.set_source_rgb(*BLACK) or c.set_line_width(w) or c.stroke() for a, b, w in ((776, 1066, 9), (744, 1034, 3))]
def graveside(c, t, talk=True, bubbles=0, gov=True):
    sheet(c, SKY, 'dots'); cloud(c, 230, 560, .8, shade(SKY, -.5)); cloud(c, 880, 470, .7, shade(SKY, -.5)); ridge(c, 830, shade(LAWN, .12), 20, 480, 1, sd=4); [tree(c, a, 830, q, shade(BASIL, .1), kind=1) for a, q in ((90, 1.2), (985, 1.3), (880, .9))]; ridge(c, 930, LAWN, 12, 600, 2, sd=5, sh=.8)
    for i, x in enumerate((110, 262, 830, 975)): folk(c, i, x, 1090 + 14 * (i % 2), 500, look=((1, .4) if x < 540 else (-1, .4)), blink=(t * 1.1 + i * .37) % 1.7 < .1, mouth='talk' if bubbles and int(t * 7 + i) % 2 else 'frown')
    if gov: governor(c, 540, 1075, 560, mouth='talk' if talk and int(t * 7) % 2 else 'flat', look=(0, .3), armR=(80 + 26 * math.sin(t * 5), 60), armL=(30, 100), brow=-.7); cut(c, [(440, 860), (640, 860), (620, 900), (606, 1110), (474, 1110), (460, 900)], shade(CRUST, .2), sh=1); box(c, 540, 850, 190, 16, CREAM, -.02, sh=.5)
    cut(c, [(190, 1130), (890, 1130), (985, 1330), (95, 1330)], shade(LAWN, .35), sh=.5); cut(c, [(230, 1146), (850, 1146), (930, 1312), (150, 1312)], PIT, sh=0); cut(c, [(230, 1146), (850, 1146), (846, 1190), (236, 1190)], SOIL2, sh=0)
    cut(c, [(780, 1290), (840, 1190), (930, 1160), (1010, 1210), (1100, 1330), (760, 1340)], SOIL, sh=1, tex='dots'); strip(c, 960, 1210, 1010, 960, 16, CRUST, sh=.6); wreath(c, 140, 1200, 74)
    [bubble(c, x, y, .95 * out_back(clamp(bubbles * 4 - i), 2), w) for i, (x, y, w) in enumerate(((180, 600, 1), (380, 490, 1), (720, 520, -1), (930, 620, -1))) if bubbles * 4 > i]
# ---------- the shots ----------
def s_grave(c, t, u, d): 
    with Cam(c, 1 + .07 * ease(u), 540, 1150): graveside(c, t + .1)
    letters(c, '1973', 540, 340, 230, TOM, rot=-.03)
def s_speech(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 230, 470, 1.0, shade(SKY, -.5)); ridge(c, 900, shade(LAWN, .12), 20, 480, 1, sd=4); [tree(c, a, 900, 1.7, shade(BASIL, .1), kind=1) for a in (100, 970)]; tt = t + T('s_speech')
    governor(c, 540, 1660, 1220, mouth='talk' if int(t * 7) % 2 else 'flat', look=(0, .9 if t < .8 else 0), armR=(74 + 26 * math.sin(t * 5), 70), armL=(24, 40), brow=-.7); cut(c, [(300, 1130), (780, 1130), (730, H + 60), (350, H + 60)], shade(CRUST, .2), sh=1.2, tex='lines'); box(c, 540, 1110, 520, 44, shade(CRUST, .05), sh=.8); box(c, 540, 1070, 260, 60, CREAM, -.02, sh=.6); strip(c, 700, 1090, 650, 960, 14, BLACK, sh=.4); disc(c, 646, 950, 24, BLACK, 9, sh=.5); disc(c, 540, 1270, 90, CREAM, 18, sh=.6); pizza(c, 540, 1270, 70, sh=.3)
def s_rain(c, t, u, d):
    sheet(c, SKY, 'dots'); ridge(c, 420, LAWN, 10, 500, 1, sd=4); slab(c, 100, 440, 980, 1500, PIT, sh=0, sd=3); cut(c, [(-60, 440), (160, 440), (210, 900), (200, 1420), (-60, 1420)], SOIL, sh=1.3, tex='dots'); cut(c, [(W + 60, 440), (920, 440), (870, 900), (880, 1420), (W + 60, 1420)], SOIL, sh=1.3, tex='dots'); c.save(); c.rectangle(0, 440, W, H); c.clip(); c.restore()
    r = random.Random(3); fill = lerp(1290, 900, ease(u))
    for i in range(26):
        v = r.uniform(900, 1300); p = r.uniform(0, 1.2); y = 120 + ((t + p) * v) % 1350
        if y < fill + 90: pizza(c, r.uniform(290, 790), y, 92 * r.uniform(.8, 1.1), t * r.uniform(-4, 4) + i, .75, i % 2 == 0, .9)
    for row in range(6):
        y = fill + 80 + row * 88
        if y < 1500: [pizza(c, 262 + 112 * i + 50 * (row % 2), y, 96, i + row, .42, (i + row) % 2 == 0, .7) for i in range(6 - row % 2)]
    slab(c, -60, 1400, W + 60, H + 60, SOIL2, sh=1.2, sd=6, tex='dots'); n = int(29000 * clamp((t + .15) / (hook.at(15) - T('s_rain') + .1))); label(c, f'{n:,}', 540, 340, 170, CREAM, TOM, -.02, sh=1.4)
def s_card(c, t, u, d):
    page(c, u); ink(c, 'THE DECEASED', 0, -390, 104, BLACK); disc(c, 0, -90, 250, BLACK, 26, ry=262, sh=.5); disc(c, 0, -90, 226, LAV, 26, ry=238, sh=0); pizza(c, 0, -90, 176, .1 * math.sin(t * 2)); tt = t + T('s_card')
    if tt > dead.at(2) - .08: label(c, 'MUSHROOM', 0, 280, 116, TOM, CREAM, -.02)
    if tt > dead.at(3) - .08: label(c, 'FAMILY SIZE', 0, 430, 78, CREAM, BLACK, .015)
    c.restore()
def s_kitchen(c, t, u, d):
    sheet(c, rgb('E8C9A0'), 'grid'); box(c, 830, 560, 270, 320, WHITE, sh=1); box(c, 830, 560, 230, 280, rgb('A9CFCB'), sh=0); box(c, 830, 560, 14, 280, WHITE, sh=.2); [strip(c, 80 + i * 90, 330, 80 + i * 90, 460 + 20 * (i % 2), 14, rgb('7B858D'), sh=.6) or disc(c, 80 + i * 90, 500 + 20 * (i % 2), 38, (TOM_D, rgb('7B858D'), MUST)[i], 12, sh=.8) for i in range(3)]
    f = (t * 1.25) % 1; y = 640 - 330 * math.sin(math.pi * f); mario(c, 520, 1330, 880, armL=(125, 25), armR=(125, 25), look=(0, -1 if y < 560 else -.3), mouth='grin', name=None) if 0 else mario(c, 520, 1330, 880, armL=(125, 25), armR=(125, 25), look=(0, -1), mouth='grin')
    disc(c, 520, min(y - 60, 560), 170, rgb('F2DFB8'), 18, ry=60 + 70 * abs(math.sin(t * 7)), rot=.1 * math.sin(t * 9), sh=1.2); slab(c, -60, 1180, W + 60, 1240, CRUST, sh=1.2, sd=3); slab(c, -60, 1240, W + 60, H + 60, shade(CRUST, .35), sh=.4, sd=4); [disc(c, 200 + 60 * i, 1160 - 10 * (i % 2), 34, TOM, 10, sh=.6) for i in range(3)]; [shroom(c, 800 + 70 * i, 1160, 1.0, .2 * i) for i in range(3)]; label(c, 'MARIO', 200, 780, 76, CREAM, TOM, -.05)
def s_factory(c, t, u, d):
    sheet(c, rgb('B9C9C9'), 'lines'); [slab(c, x, 300, x + 200, 620, rgb('DCE8E4'), sh=.8, sd=x) for x in (90, 440, 790)]
    for r, y in enumerate((840, 1180)):
        w = (-1) ** r; slab(c, -60, y + 30, W + 60, y + 86, BLACK, sh=1, sd=r); [disc(c, 40 + i * 140, y + 58, 22, rgb('8A9299'), 9, rot=t * 5 * w, sh=.3) for i in range(8)]
        for i in range(6): x = (i * 230 + t * 300 * w) % 1380 - 150; pizza(c, x, y + 4, 104, 0, .40, i % 2 == 0) if r == 0 else carton(c, x, y + 4, 190)
    q = abs(math.sin(t * 6)); box(c, 540, 700 + 50 * q, 260, 80, TOM, sh=1); strip(c, 540, 260, 540, 670 + 50 * q, 60, rgb('7B858D'), sh=.8); shroom(c, 540, 706 + 50 * q, .9); mario(c, 880, 1160, 480, armR=(140, 10), armL=(30, 100)); label(c, 'FACTORY', 300, 420, 110, CREAM, TOM, -.03, sh=1.2)
def s_card2(c, t, u, d):
    page(c, u); ink(c, 'CAUSE OF', 0, -330, 150, BLACK); ink(c, 'DEATH', 0, -120, 230, TOM); [line(c, [(-300, 40 + 80 * i), (300, 40 + 80 * i)], 5, SAND) for i in range(5)]; letters(c, '?', 0, 380, 330, BLACK, rot=.05 * math.sin(t * 8)); c.restore()
def s_cans(c, t, u, d):
    sheet(c, rgb('CDB894'), 'lines'); tt = t + T('s_cans')
    for r, y in enumerate((620, 950, 1280)): slab(c, 40, y, W - 40, y + 40, CRUST, sh=1.1, sd=r); [can(c, 190 + i * 235, y, 1.35, (ease(ramp(tt, cause.at(11) - .1, cause.at(12) + .2)) * (1 + .12 * math.sin(t * 20 + i)) if (r, i) in ((0, 1), (1, 3), (2, 0), (1, 0)) else 0)) for i in range(4)]
    label(c, 'OHIO', 540, 330, 100, CREAM, NAVY, -.02, sh=1.1)
def s_botu(c, t, u, d):
    sheet(c, rgb('CDB894'), 'lines'); slab(c, -60, 1220, W + 60, 1280, CRUST, sh=1, sd=2); slab(c, -60, 1280, W + 60, H + 60, shade(CRUST, .35), sh=0, sd=4); can(c, 430, 1220, 4.2, 1 + .10 * math.sin(t * 14)); x, y = lerp(980, 700, out_cubic(u * 1.6)), 800; strip(c, x + 110, y + 130, x + 330, y + 420, 56, BROWN, sh=1); disc(c, x, y, 200, MUST, 24, sh=1.2); disc(c, x, y, 172, rgb('E6F0EA'), 22, sh=0); [box(c, x + 80 * math.cos(i * 1.3 + t) * (.4 + i % 3 * .35), y + 80 * math.sin(i * 1.3 + t * 1.2) * (.4 + i % 3 * .35), 58, 20, rgb('7A5A8C'), i + t * 2, sh=.3) for i in range(7)]
    if t > cause.at(16) - T('s_botu') - .1: label(c, 'BOTULISM?', 540, 420, 130, TOM, CREAM, -.03, sh=1.3)
def labroom(c): sheet(c, rgb('BFD6CF'), 'grid'); slab(c, 90, 420, 480, 446, WHITE, sh=.9, sd=1); [cut(c, [(x - 16, 340), (x + 16, 340), (x + 16, 370), (x + 40, 418), (x - 40, 418), (x - 16, 370)], k, sh=.5) for x, k in ((160, TOM), (280, MUST), (400, rgb('7A5A8C')))]
def tablelab(c, y=1160): slab(c, -60, y, W + 60, y + 50, WHITE, sh=1.2, sd=3); slab(c, -60, y + 50, W + 60, H + 60, rgb('8FA8A2'), sh=.4, sd=4)
def scientist(c, x, y, s, **k): return doll(c, x, y, s, skin=SKINS[2], coat=WHITE, shirt=rgb('BFD6CF'), tie=BASIL, hair='bun', haircol=INKY, glasses=True, **k)
def s_lab(c, t, u, d):
    labroom(c); k = ease(ramp(t, 0, .9)); scientist(c, 540, 1500, 1050, armL=(lerp(20, 55, k), 40), armR=(lerp(20, 55, k), 40), look=(0, 1), mouth='flat', brow=-.4); tablelab(c); hourglass(c, 540, 1070, .62, .15 + .6 * u, MUST, BROWN)
    y = lerp(900, 1140, k); [disc(c, x, y + 8, 84, WHITE, 16, ry=20, sh=.6) or slice_(c, x, y - 30, .62, .2) for x in (350, 730)]; m = abs(math.sin(t * 15)) if k == 1 else 0; mouse(c, 180, 1160, 1.15, 1, m); mouse(c, 900, 1160, 1.15, -1, m)
def s_mice(c, t, u, d):
    with Cam(c, 1.12 + .08 * u, 540, 1120, dy=-90):
        labroom(c); tablelab(c)
        for x in (300, 780): disc(c, x, 1150, 110, WHITE, 18, ry=26, sh=.7); [dot(c, x + a, 1146 + b, 5, CRUST) for a, b in ((-30, 0), (14, 6), (40, -4))]; line(c, [(x - 60, 1176), (x - 20, 1232), (x + 20, 1232), (x + 60, 1176)], 6, WHITE); cut(c, [(x - 62, 1226), (x - 24, 1226), (x, 1250), (x + 24, 1226), (x + 62, 1226), (x + 76, 1318), (x, 1350), (x - 76, 1318)], WHITE, sh=.9); shroom(c, x, 1292, 1.0)
        box(c, 540, 1105, 150, 90, CREAM, sh=.7); ink(c, 'R.I.P.', 540, 1128, 58, BLACK)
def s_sick(c, t, u, d):
    sheet(c, rgb('A9BBC4'), 'lines'); box(c, 540, 640, 820, 560, CREAM, -.01, sh=1.3); ink(c, 'CONFIRMED SICK', 540, 480, 100, NAVY); [box(c, 440, 700, 230, 290, BLACK, sh=.6)]; ink(c, '0', 440, 806, 270, WHITE); doll(c, 830, 1530, 640, skin=SKINS[1], coat=rgb('6B7A6B'), shirt=WHITE, tie=NAVY, hair='side', haircol=BROWN, armL=(60, 90), armR=(60, 90), look=(0, -.6), mouth='flat', brow=-.7); slab(c, 60, 1300, W - 60, 1360, CRUST, sh=1.2, sd=2); slab(c, 90, 1360, W - 90, H + 60, shade(CRUST, .35), sh=.4, sd=3); [box(c, 230, 1282 - 22 * i, 240, 20, (CREAM, SAND)[i % 2], .02 * (-1) ** i, sh=.4) for i in range(5)]; box(c, 520, 1250, 130, 90, BLACK, sh=.7); strip(c, 450, 1200, 590, 1200, 40, BLACK, sh=.6)
def s_recall(c, t, u, d):
    sheet(c, rgb('CFE0E3'), 'grid'); label(c, 'FROZEN', 760, 330, 84, W_ICE, WHITE, .01)
    slab(c, 520, 400, W + 60, 1300, rgb('EAF2F4'), sh=1.2, sd=2); [slab(c, 560, y, W + 60, y + 24, rgb('8FA8B4'), sh=.6, sd=y) for y in (640, 900, 1160)]; n = int(u * 16)
    for i in range(15): r, k = divmod(i, 5); (carton(c, 780 + (i * 37 % 40), 626 + 260 * (i // 5) - 40 * k, 330) if i >= n else None)
    k = (t * 3.2) % 1; hl, hr = mario(c, 250, 1340, 840, hat=None, armR=(80 + 14 * math.sin(t * 20), 0), armL=(30, 40), lean=-.08, mouth='flat', brow=-.8, look=(1, 0)); [carton(c, hr[0] + 60 + 0 * i, hr[1] - 40 - 44 * i, 330, .05 * (-1) ** i) for i in range(4)]
W_ICE = rgb('3E8FA3')
def s_plan(c, t, u, d):
    sheet(c, rgb('5E7F6B'), 'lines'); box(c, 540, 760, 860, 900, CREAM, .01, sh=1.4, tex='grid'); ink(c, 'PLAN 1', 540, 480, 150, NAVY); x = 380 + 60 * math.sin(t * 3); ridge(c, 1050, SOIL, 10, 300, 1, bottom=1190, sd=3, x0=130, x1=950, sh=.5)
    cut(c, [(640, 1060), (690, 940), (780, 900), (860, 960), (910, 1060)], SOIL2, sh=.6); [carton(c, 700 + 60 * (i % 3), 940 - 30 * (i // 3), 120, .4 * (-1) ** i) for i in range(5)]; box(c, x, 960, 220, 100, MUST, sh=.9); box(c, x - 30, 860, 120, 110, MUST, sh=.7); box(c, x - 30, 856, 84, 66, rgb('BFD6D6'), sh=0); cut(c, [(x + 130, 880), (x + 160, 880), (x + 176, 1050), (x + 136, 1050)], rgb('7B858D'), sh=.8); box(c, x, 1030, 250, 56, BLACK, sh=.6)
    label(c, 'LANDFILL', 540, 640, 96, MUST, BROWN, -.02)
    if t > call.at(19) - T('s_plan') + .42: k = out_cubic(ramp(t, call.at(19) - T('s_plan') + .42, call.at(19) - T('s_plan') + .62)); strip(c, 180, 430, lerp(180, 900, k), lerp(430, 1100, k), 44, TOM, sh=.8)
def s_plan2(c, t, u, d):
    sheet(c, rgb('5B5568'), 'lines'); [cut(c, [(x0, -60), (x0 + s * 300, -60), (x0 + s * 230, 500), (x0 + s * 90, 900), (x0, 1100)], BLACK, sh=1.2) for x0, s in ((-10, 1), (W + 10, -1))]; ink(c, 'PLAN 2', 540, 440, 150, CREAM); mario(c, 540, 1400, 900, hat='bowler', hatcol=BLACK, coat=BLACK, apron=None, shirt=WHITE, tie=BLACK, legs=BLACK, armL=(34, -78), armR=(34, -78), mouth='frown', brow=-1, look=(0, .5), blink=.5 < t < .65); pizza(c, 540, 1010, 130, .2)
    if t > call.at(24) - T('s_plan2') - .08: label(c, 'FUNERAL', 540, 1270, 130, CREAM, BLACK, -.02, sh=1.2)
def s_trucks(c, t, u, d):
    sheet(c, SKY, 'dots'); ridge(c, 760, shade(LAWN, .1), 24, 460, 1, sd=4); [tree(c, a, 780, 1.1, shade(BASIL, .1), kind=1) for a in (160, 520, 930)]; [(ridge(c, y - 20, (LAWN, shade(LAWN, .08))[i], 6, 500, i, sd=i + 5, sh=.6), slab(c, -60, y - 12, W + 60, y + 44, rgb('8A8078'), sh=.5, sd=i), dump(c, 200 + i * 80 + 420 * u, y + 10 - 4 * abs(math.sin(t * 15 + i)), 1.15 + .15 * i, n=8), dump(c, -560 + i * 60 + 420 * u + 0, y + 10 - 4 * abs(math.sin(t * 15 + 2 + i)), 1.15 + .15 * i, n=8)) for i, y in enumerate((940, 1290))]
def s_hole(c, t, u, d):
    k = ease(ramp(t, .1, d - .55)); y0, y1 = 480, 1330; ft = (y1 - y0) / 18; sheet(c, SKY, 'dots'); cloud(c, 260, 320, .6, shade(SKY, -.5)); slab(c, 0, y0, W, H, PIT, sh=0, sd=1); cut(c, [(-60, y0), (230, y0), (270, 800), (250, y1 + 200), (-60, y1 + 200)], SOIL, sh=1.4, tex='dots'); cut(c, [(W + 60, y0), (790, y0), (760, 900), (780, y1 + 200), (W + 60, y1 + 200)], SOIL, sh=1.4, tex='dots'); slab(c, -60, y0 - 24, 236, y0 + 20, LAWN, sh=.6, sd=5); slab(c, 786, y0 - 24, W + 60, y0 + 20, LAWN, sh=.6, sd=6); slab(c, -60, y1, W + 60, H + 60, SOIL2, sh=1, sd=2)
    folk(c, 4, 400, y1 + 4, ft * 6, look=(0, -1), mouth='gasp'); [strip(c, x, y0 - 60, x, y1, 13, CRUST, sh=.5) for x in (590, 670)]; [strip(c, 588, y, 672, y, 11, CRUST, sh=.3) for y in range(y0 - 20, y1, 60)]
    rule(c, 900, y0, lerp(y0 + 60, y1, k), ft, {}); label(c, f'{round(18 * max(.05, k))} FT', 900, lerp(y0 + 60, y1, k), 104, MUST, BROWN, .02, sh=1.1, pins=True); [folk(c, i, x, y0 - 18, 230, look=(.6 if x < 500 else -.6, 1)) for i, x in enumerate((80, 180, 980))]
def s_wreath(c, t, u, d):
    tt = t + T('s_wreath'); sheet(c, SKY, 'dots'); ridge(c, 1130, LAWN, 12, 500, 1, sd=4); wreath(c, 540, 800, 300, ease(ramp(tt, grave.at(10) - .1, grave.at(10) + .35)), ease(ramp(tt, grave.at(15) - .1, grave.at(15) + .35))); pizza(c, 540, 800, 150, .05 * math.sin(t * 3))
    if tt > grave.at(14) - .1: label(c, 'SAUCE', 230, 1240, 100, TOM, CREAM, -.05, sh=1.1)
    if tt > grave.at(18) - .1: label(c, 'CHEESE', 830, 1240, 100, WHITE, BROWN, .05, sh=1.1)
def s_lunch(c, t, u, d):
    tt = t + T('s_lunch'); sheet(c, SKY, 'dots'); ridge(c, 830, LAWN, 14, 500, 1, sd=4); [folk(c, i, x, 1190, 600, armR=(40, 100), armL=(40, 100), mouth='o' if tt > lunch.at(6) else 'flat', look=(.5 - x / 1080, .7)) for i, x in ((0, 130), (2, 320), (3, 760), (5, 950))]; mario(c, 540, 1190, 660, armL=(60, 60), armR=(60, 60), mouth='grin')
    slab(c, 40, 1150, W - 40, 1210, WHITE, sh=1.2, sd=3); cut(c, [(60, 1210), (W - 60, 1210), (W - 40, 1420), (900, 1390), (720, 1424), (540, 1390), (360, 1424), (180, 1390), (40, 1420)], WHITE, sh=.6); k = out_back(ramp(tt, lunch.at(6) - .1, lunch.at(6) + .15), 1.5); 
    if tt < lunch.at(6) - .1: disc(c, 540, 1140, 190, rgb('A9B2B8'), 18, ry=22, sh=.8); cut(c, [(370, 1134), (400, 1040), (470, 980), (540, 966), (610, 980), (680, 1040), (710, 1134)], rgb('C5CDD2'), sh=1); disc(c, 540, 950, 22, MUST, 9, sh=.5)
    else: pizza(c, 540, 1120, 200 * max(.1, k), 0, .42)
def s_bite(c, t, u, d):
    sheet(c, rgb('D8C48F'), 'dots'); b = t > .62; governor(c, 540, 1560, 1250, armR=(62, 118 if not b else 122), armL=(16, 8), mouth='talk' if (.45 < t < .62) else 'grin' if b and int(t * 6) % 2 else 'flat', look=(.6, .5), brow=0, blink=t > .9 and int(t * 3) % 4 == 0); slice_(c, 760, 690, 1.25, math.pi - .5, b); label(c, 'THE GOVERNOR', 540, 1270, 90, CREAM, NAVY, -.02, sh=1.2)
def s_press(c, t, u, d):
    sheet(c, rgb('B8A48A'), 'lines'); mario(c, 540, 1470, 960, armR=(138, 20), armL=(24, 20), mouth='talk' if int(t * 7) % 2 else 'smile', brow=0); [(strip(c, x, H * .74, a, b, 50, k, sh=.8), disc(c, a, b, 48, BLACK, 11, sh=.7), box(c, a, b + 60, 100, 46, k, sh=.4)) for x, a, b, k in ((180, 360, 1010, TOM), (900, 730, 1030, W_ICE), (540, 545, 1090, MUST))]
    [face(c, x, 1420, 130, SKINS[i], back=True, haircol=h) for i, (x, h) in enumerate(((110, BROWN), (970, INKY)))]
    if t > lunch.at(18) - T('s_press') - .1: label(c, 'STILL ALIVE', 540, 370, 140, TOM, CREAM, -.03, sh=1.3)
def s_lab2(c, t, u, d):
    tt = t + T('s_lab2'); labroom(c); scientist(c, 620, 1500, 1050, armL=(56, 60), armR=(24, 20), look=(-1, .7), mouth='o' if tt > lab.at(4) else 'flat', brow=-.6); tablelab(c); box(c, 300, 1130, 260, 40, BLACK, sh=.7); strip(c, 330, 1120, 250, 860, 40, BLACK, sh=.8); strip(c, 250, 800, 330, 1010, 62, rgb('5C656E'), sh=.8); box(c, 340, 1060, 160, 22, rgb('8A9299'), sh=.5)
    box(c, 720, 640, 0, 0, CREAM) if 0 else None
    if tt > lab.at(5) - .08: label(c, 'NOT BOTULISM', 540, 610 - 260, 130, BASIL, CREAM, -.03, sh=1.3)
def s_innocent(c, t, u, d):
    sheet(c, rgb('8C5A45'), 'lines'); [c.save() or c.translate(540, 760) or c.rotate(i * math.pi / 7 + t * .2) or cut(c, [(-34, -240), (34, -240), (100, -1300), (-100, -1300)], shade(rgb('8C5A45'), -.22), sh=0, edge=0) or c.restore() for i in range(14)]; pizza(c, 540, 800 - 14 * abs(math.sin(t * 6)), 260, .08 * math.sin(t * 4)); disc(c, 540, 460, 190, MUST, 22, ry=44, sh=.9); disc(c, 540, 460, 146, rgb('A57A64'), 20, ry=25, sh=0); slab(c, 160, 1050, 920, 1100, CRUST, sh=1.2, sd=3); slab(c, 200, 1100, 880, H + 60, shade(CRUST, .3), sh=.5, sd=4, tex='lines')
    if t > lab.at(15) - T('s_innocent') - .1: label(c, 'INNOCENT', 540, 1230, 150, CREAM, BASIL, -.03, sh=1.3)
def s_theory(c, t, u, d):
    w = ease(ramp(t, quote.at(4) - T('s_theory') - .1, quote.at(4) - T('s_theory') + .25)); sheet(c, rgb('E3B7A0'), 'dots'); mario(c, 540, 1500, 1060, armL=(lerp(18, 60, w), lerp(20, 88, w)), armR=(lerp(18, 60, w), lerp(20, 88, w)), mouth='talk' if w and int(t * 7) % 2 else 'flat' if not w else 'smile', brow=-1 * w, look=(.3, -.4), tilt=.08 * w)
    if w > .1: k = out_back(ramp(t, quote.at(4) - T('s_theory'), quote.at(4) - T('s_theory') + .2), 2); [mouse(c, x, 510, .85 * k, l) for x, l in ((190, 1), (890, -1))]; slice_(c, 540, 330, .62 * k, .1) if 0 else None; [line(c, [(x - 60, 300), (x + 60, 420)], 0.1, TOM) for x in ()]
def s_court(c, t, u, d):
    sheet(c, rgb('6B4A3A'), 'lines'); [slab(c, x, 260, x + 90, 1300, CREAM, sh=1, sd=x, tex='lines') for x in (70, 920)]; g = ramp(t % .7, 0, .12); doll(c, 540, 1370, 860, skin=SKINS[3], coat=BLACK, shirt=WHITE, hair='curls', haircol=rgb('B8B2AC'), glasses=True, armR=(lerp(110, 60, g), 40), armL=(30, 60), mouth='flat', brow=.5); slab(c, 190, 1130, 890, 1190, CRUST, sh=1.2, sd=3); slab(c, 230, 1190, 850, H + 60, shade(CRUST, .3), sh=.5, sd=4)
    if t > court.at(4) - T('s_court') - .1: k = ease(ramp(t, court.at(4) - T('s_court') - .1, court.at(4) - T('s_court') + .8)); label(c, f'${int(211000 * k):,}', 540, 420, 180, MUST, BROWN, -.03, sh=1.4)
def s_pie(c, t, u, d):
    """A pizza as a chart: ten slices, eight with mushrooms, then one."""
    tt = t + T('s_pie'); sheet(c, rgb('C96A4E'), 'dots'); aft = ramp(tt, court.at(18) - .05, court.at(18) + .55); R = 370; cx, cy = 540, 810; disc(c, cx, cy, R + 34, WHITE, 28, sh=1.4)
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; m = a + math.pi / 10; q = 12; x, y = cx + math.cos(m) * q, cy + math.sin(m) * q; on = i < 8; P = [(x, y)] + [(x + math.cos(a + k * math.pi / 15) * R, y + math.sin(a + k * math.pi / 15) * R) for k in range(4)]; cut(c, P, CRUST, sh=.6, jit=1, sd=i); cut(c, [(x + (p - x) * .86 + math.cos(m) * 6, y + (r - y) * .86 + math.sin(m) * 6) for p, r in P], CHEESE, sh=0, jit=1, sd=i)
        if on:
            f = clamp(aft * 1.8 - i * .1) if i else 0
            for rr_, da, s in ((.70, -.13, 1.15), (.72, .15, 1.0), (.42, 0, 1.0)):
                X, Y = x + math.cos(m + da) * R * rr_, y + math.sin(m + da) * R * rr_
                if f < .99: shroom(c, X + f * 60 * math.cos(m), Y + 1300 * f * f, s, da * 3 + i + f * 5)
    n = '8 IN 10' if tt < court.at(21) - .1 else '1 IN 10'
    if tt > court.at(10) - .12: label(c, 'BEFORE' if tt < court.at(18) - .05 else 'AFTER', 250, 330, 84, CREAM, NAVY, -.04); (label(c, n, 700, 330, 140, NAVY if n[0] == '8' else TOM_D, CREAM, .02, sh=1.3) if tt < court.at(18) - .05 or tt > court.at(21) - .1 else None)
def s_field(c, t, u, d):
    sheet(c, rgb('F0D9A8'), 'dots'); disc(c, 820, 560 + 60 * u, 110, MUST, 20, sh=.6); ridge(c, 860, shade(LAWN, .12), 26, 500, 1, sd=4); [tree(c, a, 860, 1.2, shade(BASIL, .1), kind=1) for a in (110, 960)]; ridge(c, 1010, LAWN, 14, 520, 2, sd=6); cut(c, [(250, 1190), (300, 1090), (430, 1050), (650, 1050), (780, 1090), (830, 1190)], SOIL, sh=1, tex='dots')
    cut(c, [(410, 1070), (410, 760), (460, 690), (540, 664), (620, 690), (670, 760), (670, 1070)], rgb('B9B4AC'), sh=1.3); pizza(c, 540, 830, 84); ink(c, '1973', 540, 1010, 78, BLACK); [strip(c, x, 1210 + 10 * (i % 3), x + 10 * math.sin(t * 3 + i), 1160 + 10 * (i % 3), 10, shade(LAWN, .25), 3, sh=.2) for i, x in enumerate(range(60, 1040, 46))]
def s_rumor(c, t, u, d):
    graveside(c, t, talk=False, bubbles=ramp(t, end.at(9) - T('s_rumor') - .1, end.at(11) - T('s_rumor') + .25), gov=True)
SHOTS = [(0, s_grave), (hook.at(6) - .06, s_speech), (hook.at(13) - .10, s_rain), (dead.t0 - .06, s_card), (dead.at(5) - .08, s_kitchen), (dead.at(14) - .06, s_factory), (cause.t0 - .06, s_card2), (cause.at(4) - .08, s_cans), (cause.at(13) - .08, s_botu), (cause.at(17) - .08, s_lab), (mice.t0 - .04, s_mice), (call.t0 - .08, s_sick), (call.at(9) - .08, s_recall), (call.at(15) - .08, s_plan), (call.at(20) - .06, s_plan2),
         (grave.t0 - .38, s_trucks), (grave.at(2) - .06, s_hole), (grave.at(7) - .08, s_wreath), (lunch.t0 - .06, s_lunch), (lunch.at(7) - .08, s_bite), (lunch.at(12) - .08, s_press), (lab.t0 - .06, s_lab2), (lab.at(12) - .08, s_innocent), (quote.t0 - .06, s_theory), (court.t0 - .06, s_court), (court.at(5) - .08, s_pie), (end.t0 - .06, s_field), (end.at(8) - .08, s_rumor)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_card=(1, 0), s_card2=(1, 0), s_recall=(-1, 0), s_trucks=(-1, 0), s_lunch=(0, 1), s_court=(1, 0), s_field=(0, -1)), frame=dict(col=TOM_D, inner=rgb('E8C27A'), kind='zig', w=30))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/claude-0/s2.jpg', 7 if len(ids) * len(w) > 8 else 4, .30 if len(ids) * len(w) > 8 else .45)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
