"""Dusty Disasters DS53: the mad honey of the Black Sea. A warning gets written down, and three hundred years later an army walks past it.
python3 dds53.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .06
PLAN = [('hook', 0, .16), ('raid', G, .10), ('dose', G, .34), ('book', G, .30), ('years', G, .24), ('rome', G, .12), ('free', G, .30), ('trap', G, .40), ('bees', G, .22), ('end', G, .55)]
L, TOTAL = timeline('dds53', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, raid, dose, book, years, rome, free, trap, bees, end = [L[k] for k, _, _ in PLAN]
SKY, DAWN, SEA, HILL, HILL2, GRASS, ROAD, PURP, PURP2, HONEY, RED, BRONZE, STONE, LEAF, NIGHT, GREY = [rgb(x) for x in ('A9CFD8', 'F0C98E', '2F6E86', '8C9A55', '5F7A4C', 'B2B25E', 'DDBE86', '8A4FA3', '5E2F78', 'E79A1C', 'C23B2A', 'B9853A', 'A9A294', '4F7A3F', '2A3352', '8D8A86')]
# ---------- things ----------
def helmet(c, x, y, r, greek=True, tilt=0):
    """Over a face of size r. Greek: a bronze cap with a tall crest. Roman: cheek plates and a red brush across."""
    c.save(); c.translate(x, y); c.rotate(tilt); q = r / 100
    if greek:
        cut(c, [(-20 * q, -100 * q), (-84 * q, -150 * q), (-70 * q, -214 * q), (0, -236 * q), (76 * q, -210 * q), (84 * q, -150 * q), (24 * q, -100 * q)], RED, sh=.5)
        cut(c, [(-104 * q, -28 * q), (-98 * q, -92 * q), (-52 * q, -138 * q), (52 * q, -138 * q), (98 * q, -92 * q), (104 * q, -28 * q), (70 * q, -46 * q), (-70 * q, -46 * q)], BRONZE, sh=.6)
    else:
        box(c, 0, -166 * q, 210 * q, 60 * q, RED, sh=.5); cut(c, [(-100 * q, -36 * q), (-94 * q, -96 * q), (-50 * q, -140 * q), (50 * q, -140 * q), (94 * q, -96 * q), (100 * q, -36 * q)], rgb('B8BDC0'), sh=.6); box(c, 0, -44 * q, 220 * q, 24 * q, rgb('8F979C'), sh=.4)
        for s in (-1, 1): cut(c, [(s * 98 * q, -40 * q), (s * 104 * q, 50 * q), (s * 62 * q, 84 * q), (s * 66 * q, -36 * q)], rgb('A9B0B4'), sh=.4)
    c.restore()
def drips(c, x, y, r, t=0):
    """Honey round the mouth."""
    q = r / 100; cut(c, [(x - 46 * q, y + 52 * q), (x + 46 * q, y + 52 * q), (x + 40 * q, y + 84 * q), (x + 26 * q, y + 118 * q), (x + 14 * q, y + 86 * q), (x - 10 * q, y + 134 * q), (x - 24 * q, y + 86 * q), (x - 40 * q, y + 88 * q)], HONEY, sh=.3, edge=.6, jit=1)
def soldier(c, x, y, s, greek=True, k=0, honey=False, lean=0, fall=0, side=1, shield=True, legless=False, **f):
    """A paper soldier. fall: 0 stands, 1 lies on the ground (tips over around his feet)."""
    c.save(); c.translate(x, y); c.rotate(side * fall * math.pi / 2 * .97 + lean); q = s / 1000; skin = SKINS[(1, 0, 4, 2)[k % 4]]; f.setdefault('mouth', 'flat'); coat = (rgb('D8CDB4'), rgb('C9B48A'), rgb('E3D8C0'))[k % 3] if greek else RED
    h = doll(c, 0, 0, s, skin=skin, coat=coat, legs=skin, hair='short', haircol=BROWN, legless=legless, **f)
    cut(c, [(-126 * q, -400 * q), (126 * q, -400 * q), (156 * q, -236 * q), (-156 * q, -236 * q)], coat if greek else shade(RED, .15), sh=.4, tex='lines')
    if not greek: cut(c, [(-108 * q, -640 * q), (108 * q, -640 * q), (118 * q, -400 * q), (-118 * q, -400 * q)], rgb('A9B0B4'), sh=.4, tex='lines')
    helmet(c, 0, -790 * q, 118 * q, greek); (drips(c, 0, -790 * q, 118 * q) if honey else None)
    if shield:
        if greek: disc(c, -190 * q, -400 * q, 150 * q, (BRONZE, HILL2, SEA)[k % 3], 16, sh=.8); disc(c, -190 * q, -400 * q, 84 * q, CREAM, 14, sh=0); disc(c, -190 * q, -400 * q, 30 * q, RED, 9, sh=.2)
        else: slab(c, -300 * q, -600 * q, -110 * q, -230 * q, RED, sh=.8, sd=k); box(c, -205 * q, -415 * q, 60 * q, 260 * q, MUST, sh=.2); disc(c, -205 * q, -415 * q, 40 * q, rgb('B8BDC0'), 10, sh=.4)
    c.restore(); return h
def hive(c, x, y, s, k=0):
    """A coiled straw hive."""
    c.save(); c.translate(x, y); c.scale(s, s); [cut(c, [(-w, -b), (-w * .94, -b - 44), (w * .94, -b - 44), (w, -b)], shade(rgb('D9A94E'), .06 * (i % 2)), sh=.5, sd=i + k) for i, (w, b) in enumerate(((112, 0), (110, 40), (98, 80), (78, 120), (48, 158)))]; disc(c, 0, -26, 26, BROWN, 9, sh=0); c.restore()
def bee(c, x, y, s, t=0, big=False, flip=False, **f):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); w = 16 * math.sin(t * 40)
    for a in (-1, 1): c.save(); c.translate(6, -34); c.rotate(a * .45 + .02 * w); disc(c, 0, -48, 28, WHITE, 11, ry=52, sh=.4); c.restore()
    cut(c, [(-86, 0), (-62, -36), (-10, -46), (44, -36), (66, 0), (44, 36), (-10, 46), (-62, 36)], MUST, sh=.8, sd=3); [cut(c, [(a, -44 + abs(a + 8) * .16), (a + 20, -44 + abs(a + 12) * .16), (a + 20, 44 - abs(a + 12) * .16), (a, 44 - abs(a + 8) * .16)], INKY, sh=0, edge=0, sd=a + 90) for a in (-46, -6)]
    disc(c, 72, -4, 34, INKY, 12, sh=.5); dot(c, 84, -10, 10, WHITE); dot(c, 87, -10, 5, INKY); line(c, [(78, -34), (92, -62)], 5, INKY); line(c, [(92, -30), (112, -54)], 5, INKY); c.restore()
def bowl(c, x, y, s, full=1.0, tilt=0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); disc(c, 0, -62, 120, shade(rgb('B5613C'), .15), 20, ry=30, sh=.5); (disc(c, 0, -62, 104, HONEY, 18, ry=22, sh=0) if full else None); cut(c, [(-122, -62), (122, -62), (86, 14), (40, 34), (-40, 34), (-86, 14)], rgb('B5613C'), sh=.9, sd=2); box(c, 0, -26, 190, 14, CREAM, sh=0, edge=0)
    if full: cut(c, [(-60, -62), (-20, -62), (-26, -10), (-40, 18), (-52, -14)], HONEY, sh=.2, sd=4)
    c.restore()
def jar(c, x, y, s, rot=0, drip=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-96, 0), (-128, -120), (-96, -220), (-60, -256), (60, -256), (96, -220), (128, -120), (96, 0)], rgb('C77A45'), sh=1, sd=2); box(c, 0, -262, 150, 34, rgb('A85F30'), sh=.6); (cut(c, [(-66, -278), (66, -278), (62, -226), (40, -170), (22, -224), (-8, -140), (-30, -224), (-62, -210)], HONEY, sh=.4, sd=5) if drip else None); box(c, 0, -110, 210, 24, CREAM, sh=.1); c.restore()
def flower(c, x, y, s, t=0):
    """A rhododendron: a ball of purple flowers on dark leaves."""
    c.save(); c.translate(x, y); c.scale(s, s); [(c.save(), c.rotate(a), cut(c, [(0, -20), (120, -46), (210, 0), (120, 46), (0, 20)], shade(LEAF, .06 * (i % 3)), sh=.7, sd=i), line(c, [(20, 0), (190, 0)], 4, shade(LEAF, .3)), c.restore()) for i, a in enumerate((2.7, .4, 3.5, -.35, 2.0, 1.1))]
    for i, (a, b) in enumerate(((-96, -30), (96, -30), (-56, -112), (56, -112), (0, -30), (-50, 40), (50, 40), (0, -160))):
        c.save(); c.translate(a, b); c.rotate(.5 * i + .05 * math.sin(t * 2 + i))
        for j in range(5): c.save(); c.rotate(j * 1.2566); disc(c, 0, -36, 27, (PURP, rgb('A968BF'))[(i + j) % 2], 10, ry=36, sh=.35); c.restore()
        disc(c, 0, 0, 16, PURP2, 8, sh=0); [dot(c, 13 * math.cos(q * 2.1), 13 * math.sin(q * 2.1), 5, MUST) for q in range(3)]; c.restore()
    c.restore()
def scroll(c, x, y, w, h, fn=None, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], CREAM, sh=1.3, tex='dots')
    for s in (-1, 1): strip(c, -w / 2 - 34, s * h / 2, w / 2 + 34, s * h / 2, 56, rgb('E3C993'), sh=.9); [disc(c, k * (w / 2 + 46), s * h / 2, 26, BROWN, 9, sh=.6) for k in (-1, 1)]
    (fn() if fn else None); c.restore()
def star(c, x, y, r, col, sh=.6, rot=0): c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .44), math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * .44)) for i in range(10)], col, sh=sh, jit=.8, sd=int(r)); c.restore()
def hut(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); box(c, 0, -80, 240, 160, STONE, sh=.7, tex='grid'); box(c, 0, -60, 66, 120, BROWN, sh=0); cut(c, [(-160, -150), (0, -270), (160, -150)], rgb('A9713B'), sh=.9, tex='lines'); c.restore()
def hills(c, g=1300, sky=SKY, t=0, sea=False, tint=0):
    sheet(c, sky, 'dots'); (disc(c, 850, 430, 110, CREAM if sky != NIGHT else rgb('F4E3B0'), 20, sh=.7) if not tint else None); [cloud(c, (x + t * 18) % 1400 - 150, y, s) for x, y, s in ((220, 420, .7), (800, 620, .5))]
    if sea: slab(c, -60, 820, W + 60, H, SEA, sh=.6, tex='lines')
    ridge(c, g - 330, shade(HILL2, -.18 + tint), 90, 420, 1, sd=2, sharp=False); ridge(c, g - 190, shade(HILL2, tint), 60, 340, 2, sd=5); ridge(c, g - 40, shade(HILL, tint), 16, 500, 1, sd=7, sh=.7)
def road(c, g=1300): cut(c, [(-60, g + 60), (W + 60, g + 20), (W + 60, g + 190), (-60, g + 230)], ROAD, sh=.4, sd=3, tex='dots')
def lying(c, x, y, s, k=0, flip=False, greek=True, t=0, honey=True):
    """Flat on his back, seen from the side."""
    c.save(); c.translate(x, y); c.scale(-1 if flip else 1, 1); soldier(c, 0, 0, s, greek, k, honey, fall=1, blink=True, mouth=('o', 'flat', 'grin')[k % 3], armL=(60 + 20 * math.sin(t * 2 + k), 30), armR=(50, 40), shield=False); c.restore()
# ---------- the shots ----------
LANES = [(500, 1075, 470, 2), (250, 1185, 560, 3), (430, 1320, 650, 1), (170, 1640, 860, 0)]      # x, y, size, who: every one has his own strip of ground to fall on
def tumble(c, t, starts, lanes, greek=True, honey=True):
    for (x, y, s, i), a in zip(lanes, starts):
        k = clamp((t - a) / .34) ** 2; q = t - a - .34; b = .05 * abs(math.sin(q * 14)) * math.exp(-q * 7) if q > 0 else 0
        soldier(c, x, y, s, greek, i, honey, lean=.05 * math.sin(t * 9 + i) * (1 - k), fall=k - b, mouth='gasp' if k < .9 else 'o', blink=q > .2, look=(.4, 0), armL=(30 + 60 * k, 20), armR=(30 + 60 * k, 20), shield=False)
        if 0 < q < .30: [disc(c, x + s * z, y - 20 - 60 * q, (60 - 120 * q) * s / 800, CREAM, 10, sh=.3) for z in (.35, .7, 1.0)]
def s_flop(c, t, u, d):
    """Four of them, and over they go."""
    hills(c, 1130, SKY, t); road(c, 1180); tumble(c, t, (1.42, 1.0, .58, .14), LANES)
def s_field(c, t, u, d):
    z = 1.12 - .10 * ease(u); c.save(); c.translate(540, 860); c.scale(z, z); c.translate(-540, -860); sheet(c, GRASS, 'dots'); r = random.Random(4); [disc(c, r.uniform(0, W), r.uniform(200, 1700), r.uniform(60, 130), shade(GRASS, .06), 12, sh=.2) for _ in range(9)]
    for i in range(9): x, y = 170 + 330 * (i % 3) + 60 * (i // 3 % 2), 640 + 260 * (i // 3); c.save(); c.translate(x, y); c.rotate((-.5, .3, 1.1, 2.2, -1.2, .1, 2.8, -.2, .7)[i]); soldier(c, 0, 170, 360, True, i, True, blink=True, mouth='o', armL=(70 + 15 * math.sin(t * 3 + i), 20), armR=(80, 20), shield=False); c.restore()
    [bowl(c, x, y, .5, 0, a) for x, y, a in ((400, 780, 1.1), (760, 1060, -1.2), (300, 1240, .9))]; c.restore()
def s_map(c, t, u, d):
    sheet(c, SEA, 'lines'); cut(c, [(-60, 1010), (120, 960), (300, 1000), (470, 930), (640, 980), (800, 930), (930, 850), (1140, 700), (1140, 2000), (-60, 2000)], HILL, sh=1.4, tex='dots', sd=2); [cut(c, [(x - 80 * s, y), (x, y - 130 * s), (x + 80 * s, y)], shade(HILL2, .05 * i), sh=.7) for i, (x, y, s) in enumerate(((330, 1200, 1), (500, 1240, 1.3), (690, 1190, 1.1), (860, 1130, 1.3), (190, 1290, 1)))]; ink(c, 'BLACK SEA', 480, 720, 130, CREAM); k = out_back(clamp((t - .15) / .3), 2)
    if k > .06: disc(c, 760, 965, 44 * k, RED, 12, sh=.9); disc(c, 760, 965, 16 * k, CREAM, 8, sh=0)
    label(c, '400 B.C.', 540, 400, 150, CREAM, RED, -.03, sh=1.3)
def s_raid(c, t, u, d):
    hills(c, 1290, SKY, t); [hut(c, x, y, s) for x, y, s in ((180, 1270, 1.1), (900, 1250, 1.2), (560, 1210, .8))]; road(c)
    for i in (2, 1, 0): x = -160 + 300 * i + 620 * u + 130 * (i % 2); soldier(c, x, 1420 + 40 * (2 - i) - 10 * abs(math.sin(t * 9 + i)), 700, True, i, walk=.7 * math.sin(t * 9 + i), look=(1, 0), mouth='grin', armR=(80, 60)); c.save(); c.translate(x + 150, 1420 + 40 * (2 - i) - 400); disc(c, 0, 0, 74, ROAD, 11, sh=.7); box(c, 0, -76, 50, 30, BROWN, sh=.3); c.restore()
def s_hives(c, t, u, d):
    hills(c, 1000, SKY, t); r = random.Random(3)
    for i in range(11): row, q = divmod(i, 4); k = out_back(clamp((t - .05 * i) / .22), 2); (hive(c, 150 + 260 * q + 120 * (row % 2), 960 + 210 * row, (1.0 + .18 * row) * max(.06, k), i) if k > 0 else None)
    [bee(c, 540 + 420 * math.sin(t * 1.6 + i * 1.3), 620 + 60 * i + 40 * math.sin(t * 4 + i), .62, t + i, flip=math.cos(t * 1.6 + i * 1.3) < 0) for i in range(6)]
def s_little(c, t, u, d):
    sheet(c, DAWN, 'dots'); ridge(c, 1330, HILL, 16, 500, 1, sd=7); a = .16 * math.sin(t * 4.2); soldier(c, 540 + 60 * math.sin(t * 2.1), 1640, 1040, True, 1, True, lean=a, mouth='grin', blink=int(t * 5) % 3 == 0, look=(math.sin(t * 5), math.cos(t * 5)), armL=(50 + 30 * math.sin(t * 4), 20), armR=(60 + 30 * math.cos(t * 4), 20), shield=False); label(c, 'A LITTLE', 540, 380, 130, CREAM, BROWN, -.03, sh=1.2); jar(c, 930, 1420, .55)
def s_lot(c, t, u, d):
    tt = t + T('s_lot'); sheet(c, rgb('C9D08A'), 'dots'); [disc(c, 540, 900, 760 - 150 * i, (rgb('B7C274'), rgb('C9D08A'))[i % 2], 26, sh=.5, rot=t * (1.2 if i % 2 else -1.2)) for i in range(4)]; c.save(); c.translate(540, 900); c.rotate(.5 * math.sin(t * 2.4) + 1.2); soldier(c, 0, 390, 860, True, 0, True, mouth='gasp', look=(math.sin(t * 6), math.cos(t * 6)), armL=(120, 30), armR=(130, 30), shield=False); c.restore(); label(c, 'A LOT', 540, 380, 150, CREAM, RED, .03, sh=1.2); jar(c, 220, 1500, 1.25, -.1)
def s_ground(c, t, u, d):
    hills(c, 1020, DAWN, t); [lying(c, x, y, s, i, f, t=t) for i, (x, y, s, f) in enumerate(((160, 1080, 380, 0), (900, 1090, 380, 1), (560, 1150, 430, 0), (60, 1260, 500, 0), (1040, 1290, 520, 1), (330, 1390, 600, 0)))]; [strip(c, x, y, x + a, y - 330, 14, BROWN, sh=.6) for x, y, a in ((250, 1120, 60), (780, 1180, -40), (690, 1330, 80))]
def s_breakfast(c, t, u, d):
    sheet(c, RED, 'dots'); [cut(c, [(540, 900), (540 + math.cos(a) * 1500, 900 + math.sin(a) * 1500), (540 + math.cos(a + .17) * 1500, 900 + math.sin(a + .17) * 1500)], shade(RED, -.12), sh=0, edge=0) for a in [i * math.pi / 9 + t * .15 for i in range(18)]]; k = out_back(clamp(t / .25), 2); slab(c, -60, 1240, W + 60, H + 60, BROWN, sh=1.2, sd=3); jar(c, 400, 1240, 1.9 * max(.06, k)); c.save(); c.translate(400, 1240 - 530 * max(.1, k)); strip(c, 0, 0, 0, -190, 14, BROWN, sh=.5); cut(c, [(6, -190), (150, -170 + 10 * math.sin(t * 8)), (6, -110)], MUST, sh=.6); c.restore(); lying(c, 640, 1240, 430, 2, t=t); label(c, 'BREAKFAST 1, ARMY 0', 540, 420, 100, CREAM, NAVY, -.02, sh=1.3)
def s_up(c, t, u, d):
    tt = t + T('s_up'); hills(c, 1130, SKY, t); road(c, 1140); a = book.at(5) - .1
    for i in range(4): k = 1 - out_back(clamp((tt - a - .16 * i) / .4), 1.2); x = (190, 430, 670, 900)[i]; soldier(c, x, 1230 + 45 * (i % 2) , 560, True, i, True if k > .5 else False, fall=k * (.95), side=-1 if i > 1 else 1, mouth='flat' if k > .4 else 'smile', blink=k > .5, armL=(20, 20), armR=(20, 20) if k > .3 else (150, 20), shield=False)
    if tt > book.at(2) - .06: label(c, 'DAY 4', 540, 400, 150, CREAM, HILL2, -.02, sh=1.3)
    else: label(c, 'NOBODY DIES', 540, 400, 130, CREAM, HILL2, -.02, sh=1.3)
def s_writer(c, t, u, d):
    hills(c, 1200, DAWN, t); [soldier(c, x, 1300, 430, True, i, look=(.6, .3), shield=False, mouth='flat') for i, x in ((1, 120), (2, 960))]; h = soldier(c, 540, 1800, 1220, True, 1, look=(.2, .9), mouth='flat', brow=.6, armL=(24, 60), armR=(34, 70 + 10 * math.sin(t * 14)), shield=False); scroll(c, 540, 1340, 420, 200, lambda: [line(c, [(-160, -50 + 34 * i), (-160 + min(320, max(1, (t * 420 - 250 * i))), -50 + 34 * i)], 8, NAVY) for i in range(4) if t * 420 > 250 * i], -.03); x, y = 600 + 60 * math.sin(t * 14), 1330; strip(c, x, y, x + 60, y - 190, 20, BROWN, 8, sh=.7)
def s_book(c, t, u, d):
    tt = t + T('s_book'); sheet(c, rgb('6E4B7C'), 'dots')
    def page():
        ink(c, 'XENOPHON', 0, -330, 120, NAVY); line(c, [(-300, -290), (300, -290)], 8, NAVY)
        for i, (w, s) in enumerate(((26, 'THE PLACE'), (28, 'THE HIVES'), (30, 'THE SYMPTOMS'))):
            k = clamp((tt - book.at(w) + .12) / .15)
            if k > 0:
                y = -170 + 225 * i; c.save(); c.translate(-275, y); q = max(.1, out_back(k, 2)); c.scale(q, q)
                if i == 0: cut(c, [(-80, 60), (0, -70), (80, 60)], HILL2, sh=.6); cut(c, [(-20, 60), (50, -30), (110, 60)], HILL, sh=.6)
                if i == 1: hive(c, 0, 64, .72)
                if i == 2: face(c, 0, 0, 62, SKINS[1], hair='short', mouth='gasp'); drips(c, 0, 0, 62)
                c.restore(); ink(c, s, -150, y + 36, 92, INKY if i < 2 else RED, 'l')
    scroll(c, 540, 830, 860, 960, page, .012 * math.sin(t * 2))
def s_review(c, t, u, d):
    tt = t + T('s_review'); sheet(c, MUST, 'dots'); [bee(c, x + 30 * math.sin(t * 3 + i), y, .7, t + i) for i, (x, y) in enumerate(((180, 420), (900, 1290)))]; c.save(); c.translate(540, 830); c.rotate(-.025); box(c, 0, 0, 860, 720, WHITE, sh=1.6); face(c, -310, -210, 74, SKINS[0], hair='short', mouth='frown', brow=-1); helmet(c, -310, -210, 74); ink(c, 'LOCAL HONEY', -190, -180, 100, NAVY, 'l'); one = tt > book.at(35) - .12
    for i in range(5): on = one and i == 0; k = out_back(clamp((tt - book.at(35) + .12) / .25), 2.4) if on else 1; star(c, -290 + 145 * i, 10, 66 * max(.3, k), HONEY if on else rgb('D6D2C6'), .6, 0)
    ink(c, 'Could not stand up.', -355, 190, 92, INKY, 'l'); ink(c, 'Would not raid again.', -355, 300, 80, GREY, 'l') if tt > book.at(35) + .35 else None; c.restore()
def s_years(c, t, u, d):
    sheet(c, rgb('4A3A2E'), 'lines'); slab(c, -60, 1180, W + 60, 1240, WHITE and rgb('8A5F38'), sh=1.3, sd=2); k = ease(u); c.save(); c.translate(360, 1110); strip(c, -230, 0, 230, 0, 130, CREAM, sh=1.1); [disc(c, s * 236, 0, 65, rgb('E3C993'), 14, sh=.6) or disc(c, s * 236, 0, 34, BROWN, 10, sh=0) for s in (-1, 1)]; label(c, 'XENOPHON', 0, 0, 52, CREAM, NAVY, 0, sh=.2); c.restore(); cut(c, [(120, 1052 + 30 * (1 - k)), (240, 1040 - 14 * k), (400, 1046 - 26 * k), (560, 1040 - 12 * k), (610, 1056)], rgb('B9AE9C'), sh=.2, sd=4) if u > .2 else None
    [line(c, [(980, 260), (980 - 60 * i, 260 + 90 * i)], 3, CREAM, .5 * k) for i in range(1, 5)]; line(c, [(740, 260), (980, 300), (1000, 640)], 3, CREAM, .5 * k); hourglass(c, 820, 1010, 1.15, lerp(.05, .95, k)); label(c, f'{int(lerp(1, 300, ease(clamp(u * 1.25))))}{"+" if u > .8 else ""} YEARS', 540, 520, 180, MUST, BROWN, -.02, sh=1.4)
def s_rome(c, t, u, d):
    hills(c, 1230, rgb('B9D7E0'), t); [cut(c, [(x - 300, 1080), (x, y), (x + 300, 1080)], shade(HILL2, .16), sh=1, sd=i, tex='dots') or cut(c, [(x - 60, y + 108), (x, y), (x + 60, y + 108), (x + 20, y + 84), (x - 14, y + 120)], WHITE, sh=.3, sd=i) for i, (x, y) in enumerate(((200, 560), (820, 480)))]; ridge(c, 1090, HILL2, 40, 300, 1, sd=5); road(c, 1230)
    for i in range(6): x = (i * 240 + t * 210) % 1440 - 180; b = abs(math.sin(t * 8 + i)); soldier(c, x, 1420 + 26 * (i % 2) - 10 * b, 640, False, i, walk=.7 * math.sin(t * 8 + i), look=(1, 0), brow=.7, armR=(150, 14)); strip(c, x + 128, 1200 - 10 * b, x + 128, 760 - 10 * b, 14, BROWN, sh=.5); cut(c, [(x + 110, 770 - 10 * b), (x + 128, 700 - 10 * b), (x + 146, 770 - 10 * b)], rgb('B8BDC0'), sh=.4)
    label(c, 'ROME', 540, 380, 190, RED, CREAM, -.03, sh=1.4)
def s_strabo(c, t, u, d):
    tt = t + T('s_strabo'); hills(c, 1000, rgb('B9D7E0'), t); cut(c, [(300, 2000), (470, 1010), (600, 1010), (1200, 2000)], ROAD, sh=.4, tex='dots'); n = tt - rome.at(24) + .15
    for i in range(6): k = out_back(clamp(((n - .10 * i) if i != 3 else tt - rome.at(15) + .05) / .2), 2); (bowl(c, (560, 590, 640, 700, 780, 880)[i], (1040, 1090, 1155, 1240, 1345, 1500)[i], (.28, .38, .5, .68, .9, 1.25)[i] * max(.06, k)) if k > 0 else None)
    k = ease(clamp(t / .3)); doll(c, lerp(-260, 230, k), 1640, 1010, skin=SKINS[0], coat=WHITE, legs=SKINS[0], hair='rim', haircol=rgb('D9D4C8'), beard=True, look=(1, .4), armR=(78, 10), armL=(24, 90), mouth='flat', brow=-.5); scroll(c, lerp(-300, 190, k), 1170, 170, 210, None, .1); label(c, 'STRABO', 270, 560, 90, CREAM, PURP2, -.03, sh=1) if tt > rome.at(18) - .1 else None
def s_free(c, t, u, d):
    sheet(c, HONEY, 'dots'); [cut(c, [(540, 900), (540 + math.cos(a) * 1500, 900 + math.sin(a) * 1500), (540 + math.cos(a + .16) * 1500, 900 + math.sin(a + .16) * 1500)], shade(HONEY, -.25), sh=0, edge=0) for a in [i * math.pi / 10 + t * .3 for i in range(20)]]; bowl(c, 540, 1060, 3.1 + .12 * math.sin(t * 8)); label(c, 'FREE!', 540, 520, 260, RED, CREAM, -.05, sh=1.6)
def bush(c, x, y, s, t, k=0, eyes=True):
    [disc(c, x + a * s, y + b * s, r * s, shade(LEAF, .05 * i), 12, sh=.6) for i, (a, b, r) in enumerate(((-120, 0, 110), (120, 0, 110), (0, -60, 130), (0, 30, 120)))]
    if eyes: [(dot(c, x + a * s, y - 40 * s, 22 * s, WHITE), dot(c, x + (a + 7 * math.sin(t * 2)) * s, y - 40 * s, 10 * s, INKY)) for a in (-34, 34)] if (t + k * .5) % 2.0 > .14 else None
def s_war(c, t, u, d):
    hills(c, 1040, rgb('B9D7E0'), t); [bush(c, x, y, s, t, i) for i, (x, y, s) in enumerate(((170, 1010, .9), (880, 1000, 1.0), (520, 940, .8)))]; road(c, 1100); [bowl(c, x, y, 1.0) for x, y in ((200, 1270), (540, 1300), (880, 1260))]; [cut(c, [(x - 16, y), (x, y - 70), (x + 16, y)], rgb('B8BDC0'), sh=.4) or strip(c, x, y, x, y + 160, 12, BROWN, sh=.3) for x, y in ((60, 840), (990, 820), (650, 780))]; [bush(c, x, y, s, t, i + 3) for i, (x, y, s) in enumerate(((60, 1010, .6), (700, 1000, .7)))]
def s_ate(c, t, u, d):
    sheet(c, shade(ROAD, -.1), 'dots'); ridge(c, 1000, HILL2, 40, 300, 1, sd=5); ridge(c, 1170, HILL, 14, 500, 1, sd=7)
    for i, x in enumerate((180, 540, 900)): b = 14 * math.sin(t * 10 + i); soldier(c, x, 1760, 1020, False, i, blink=True, mouth='flat', armL=(56, 116), armR=(56, 116), shield=False); bowl(c, x, 960 + b, 1.05, 1, 0)
    label(c, 'GLUG', 260, 470, 110, CREAM, BROWN, -.08, sh=1) if t > .1 else None; label(c, 'GLUG', 800, 400, 130, CREAM, BROWN, .06, sh=1) if t > .28 else None
def local(c, x, y, s, k=0, **f): return doll(c, x, y, s, skin=SKINS[(1, 2, 0)[k % 3]], coat=(LEAF, rgb('7A5A3A'), rgb('5B6B4A'))[k % 3], legs=BROWN, hair='short', haircol=INKY, beard=k % 2 == 0, hat='flat', hatcol=rgb('6B4A2E'), **f)
def s_wait(c, t, u, d):
    k = out_back(clamp((t - .12) / .4), 1.3); hills(c, 1100, rgb('B9D7E0'), t); [local(c, x, lerp(1500, 1130 + 20 * (i % 2), k), 640, i, look=((.5, .8), (0, .9), (-.5, .8))[i % 3], brow=.9, armR=(140, 20), armL=(30, 40)) for i, x in enumerate((180, 420, 660, 900))]; [strip(c, x + 90, lerp(1300, 930, k), x + 90, lerp(900, 520, k), 14, BROWN, sh=.5) or cut(c, [(x + 72, lerp(910, 530, k)), (x + 90, lerp(840, 460, k)), (x + 108, lerp(910, 530, k))], rgb('B8BDC0'), sh=.4) for x in (180, 420, 660, 900)]; [bush(c, x, 1120, 1.1, t, i, False) for i, x in enumerate((60, 300, 540, 780, 1020))]; road(c, 1150); [soldier(c, x, 1400, 460, False, i, True, fall=.86, side=s, blink=True, mouth='o', shield=False) for i, (x, s) in enumerate(((420, -1), (560, 1), (1010, -1)))]; [bowl(c, x, 1420, .6, 0, a) for x, a in ((200, 1.2), (820, -1.3))]
def s_home(c, t, u, d):
    """Quiet: three standards and an empty road."""
    hills(c, 1180, rgb('8FA0B8'), t, tint=.25); cut(c, [(400, 2000), (500, 1130), (580, 1130), (760, 2000)], shade(ROAD, .25), sh=.4, tex='dots')
    for i, x in enumerate((230, 540, 850)): c.save(); c.translate(x, 1330); c.rotate((-.10, .05, .12)[i]); strip(c, 0, 0, 0, -640, 20, BROWN, sh=.8); box(c, 0, -600, 170, 16, BROWN, sh=.5); cut(c, [(-76, -592), (76, -592), (72 + 8 * math.sin(t * 2 + i), -400), (-72 + 8 * math.sin(t * 2 + i), -400)], shade(RED, .2), sh=.8, tex='lines'); disc(c, 0, -672, 34, MUST, 12, sh=.5); c.restore(); helmet(c, x + 90, 1345, 66, False, .5)
def s_bee(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 230, 520, .8); cloud(c, 870, 1200, .7); c.save(); c.translate(0, 14 * math.sin(t * 5)); bee(c, 500, 860, 3.6, t); c.restore(); label(c, 'JUST LUNCH', 540, 420, 120, CREAM, NAVY, -.03, sh=1.2) if t > .25 else None
def s_flower(c, t, u, d):
    sheet(c, rgb('CFE0B8'), 'dots'); flower(c, 540, 900, 2.0 + .12 * u, t); [bee(c, x + 40 * math.sin(t * 2.6 + i), y + 24 * math.cos(t * 3 + i), .95, t + i, flip=i % 2 == 0) for i, (x, y) in enumerate(((880, 560), (180, 700), (840, 1200)))]
def s_chain(c, t, u, d):
    tt = t + T('s_chain'); sheet(c, PURP2, 'dots'); flower(c, 540, 480, .82, t); k = clamp((tt - bees.at(15)) / .3); k2 = clamp((tt - bees.at(16)) / .3); k3 = clamp((tt - bees.at(20) + .15) / .25); arrow(c, 540, 700, 130 * max(.1, k), 90, CREAM, math.pi / 2); [bee(c, 540 + 60 * math.sin(t * 4), 830, 1.3, t) if k > .5 else None]; (arrow(c, 540, 950, 130 * max(.1, k2), 90, CREAM, math.pi / 2) if k2 > 0 else None); (jar(c, 540, 1340, 1.15 * max(.06, out_back(k3, 1.8)), .04 * math.sin(t * 6)) if k3 > 0 else None)
    for i in range(5): y = lerp(560, 1230, (t * .9 + i * .2) % 1); dot(c, 540 + 34 * math.sin(i * 2 + t * 5), y, 13, rgb('D9A0F0'), .9)
def s_still(c, t, u, d):
    sheet(c, NAVY, 'grid'); slab(c, -60, 1230, W + 60, H + 60, rgb('8A5F38'), sh=1.2, sd=2); c.save(); c.translate(540, 1230); cut(c, [(-190, 0), (-200, -380), (-170, -430), (170, -430), (200, -380), (190, 0)], HONEY, sh=1.2, sd=3); slab(c, -180, -500, 180, -420, RED, sh=.7, sd=4); box(c, 0, -200, 330, 190, CREAM, sh=.4); ink(c, 'MAD', 0, -215, 84, PURP2); ink(c, 'HONEY', 0, -130, 84, PURP2); c.restore(); label(c, 'TODAY', 540, 480, 170, MUST, BROWN, -.03, sh=1.4)
def s_warn(c, t, u, d):
    tt = t + T('s_warn'); hills(c, 1010, rgb('B9D7E0'), t); road(c, 1040)
    def page(): ink(c, 'HONEY HERE:', 0, -130, 104, NAVY); ink(c, 'DO NOT EAT', 0, 0, 124, RED); (line(c, [(-270, 150), (-150, 90), (-20, 160), (110, 100), (230, 140)], 9, NAVY, dash=[20, 16]), line(c, [(206, 116), (254, 164)], 12, RED), line(c, [(254, 116), (206, 164)], 12, RED)) if tt > end.at(7) - .15 else None
    scroll(c, 540, 820, 760, 520, page, -.02); [soldier(c, x, 1500, 420, False, i, walk=.7 * math.sin(t * 9 + i), look=(1, 0), shield=True) for i, x in enumerate([(-100 + 230 * j + t * 200) for j in range(5)])]
def s_reader(c, t, u, d):
    """One of them reads. The others go over the way the first army did."""
    hills(c, 1130, SKY, t); road(c, 1180); tt = t + T('s_reader')
    a = end.at(14) - T('s_reader'); tumble(c, t, (a + .9, a + .45, a), [(600, 1060, 440, 1), (540, 1180, 500, 2), (600, 1310, 560, 3)], False)
    soldier(c, 270, 1640, 1000, False, 0, look=(.3, .9), mouth='flat' if tt < end.at(17) else 'o', brow=-.8, armL=(34, 74), armR=(34, 74), shield=False); scroll(c, 270, 1250, 270, 220, lambda: star(c, 0, 4, 62, HONEY, .3), .02)
SHOTS = [(0, s_flop), (hook.at(8) - .30, s_field), (raid.t0 - .06, s_map), (raid.at(8) - .08, s_raid), (raid.at(14) - .02, s_hives), (dose.t0 - .06, s_little), (dose.at(7) - .08, s_lot), (dose.at(15) - .08, s_ground), (dose.at(28) - .10, s_breakfast), (book.t0 - .06, s_up), (book.at(11) - .04, s_writer), (book.at(18) - .08, s_book), (book.at(31) - .08, s_review), (years.t0 - .06, s_years), (rome.t0 - .06, s_rome), (rome.at(11) - .06, s_strabo), (free.t0 - .06, s_free), (free.at(2) - .08, s_war), (free.at(9) - .10, s_ate),
         (trap.t0 - .06, s_wait), (trap.at(6) - .08, s_home), (bees.t0 - .06, s_bee), (bees.at(6) - .08, s_flower), (bees.at(13) - .04, s_chain), (bees.at(21) - .08, s_still), (end.t0 - .06, s_warn), (end.at(8) - .08, s_reader)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_map=(0, 1), s_book=(1, 0), s_rome=(1, 0), s_bee=(0, -1), s_warn=(1, 0)), frame=dict(col=PURP2, inner=MUST, kind='zig', w=30))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd.jpg', 7 if len(ids) * len(w) > 8 else 4, .27 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
