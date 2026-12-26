"""Dusty Disasters DS05: the whale of Florence, Oregon, 1970, as a school exam that is marked with a red pen.
python3 dds05.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .06
PLAN = [('hook', 0, .20), ('q1', G, .16), ('q2', G, .16), ('q3', G, .16), ('sum', G, .20), ('down', G, 1.75), ('rain', G, .26), ('marks', G, .26), ('again', G, .26), ('end', G, .55)]
L, TOTAL = timeline('dds05', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, q1, q2, q3, sum_, down, rain, marks, again, end = [L[k] for k, _, _ in PLAN]
SKY, SEA, SEA2, SANDY, DUNE, GRID, REDP, WHALE, WHALE2, FAT, FAT2, TEAL, GREEN, WOOD, GREY, BOARD, PLUM = [rgb(x) for x in ('BFDCE0', '4F8FA3', '2F6C80', 'EBCF94', 'D8B470', 'F6F1DF', 'D0342C', '5B6675', '46505E', 'F3C9BE', 'E79F95', '2D8C86', '6E8B4E', 'C08A4E', '9AA0A6', '2F5546', '5B4B8A')]
# ---------- things ----------
def page(c, n=None, head=None):
    """A sheet from an exercise book: blue squares, a red margin."""
    sheet(c, GRID); c.set_line_width(2.4); c.set_source_rgba(*rgb('8FB6CF'), .55); c.new_path()
    [(c.move_to(x, 0), c.line_to(x, H)) for x in range(24, W, 60)]; [(c.move_to(0, y), c.line_to(W, y)) for y in range(18, H, 60)]; c.stroke(); line(c, [(174, -10), (174, H + 10)], 5, REDP, .55)
    if n: number(c, n, 250, 330, 1)
    if head: ink(c, head, 350, 372, 104, NAVY, 'l')
def number(c, n, x, y, k=1.0):
    """The number of a question."""
    disc(c, x, y, 84 * k, REDP, 16, sh=1.1); ink(c, str(n), x, y + 44 * k, 118 * k, CREAM)
def pen(c, pts, k=1, w=14):
    """A stroke of the red pen, drawn up to k."""
    if k <= 0: return
    d = [0]; [d.append(d[-1] + math.dist(a, b)) for a, b in zip(pts, pts[1:])]; e = d[-1] * min(k, 1); q = [pts[0]]
    for (a, b), (s0, s1) in zip(zip(pts, pts[1:]), zip(d, d[1:])):
        if s1 <= e: q.append(b)
        else: z = (e - s0) / max(1e-6, s1 - s0); q.append((lerp(a[0], b[0], z), lerp(a[1], b[1], z))); break
    line(c, q if len(q) > 1 else q * 2, w, REDP)
def ring(x, y, a, b, n=26): return [(x + math.cos(-2.2 + 6.6 * i / n) * a * (1 + .03 * i / n), y + math.sin(-2.2 + 6.6 * i / n) * b) for i in range(n + 1)]
def cross(c, x, y, r, k): pen(c, [(x - r, y - r), (x + r, y + r)], k * 2, r * .28); pen(c, [(x + r, y - r), (x - r, y + r)], k * 2 - 1, r * .28)
def tick(c, x, y, r, k): pen(c, [(x - r, y), (x - r * .3, y + r * .8), (x + r * 1.2, y - r)], k, r * .28)
def whale(c, x, y, s, smell=0, t=0, part=False):
    """A sperm whale on its side of the story: a head like a box, a thin jaw, eyes shut. x, y: middle of its belly line. part: only the big rest that stayed."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if not part: cut(c, [(300, -100), (430, -70), (520, -150), (590, -160), (560, -92), (600, -20), (530, -26), (440, -24), (300, -20)], WHALE2, sh=.8, sd=3)
    cut(c, [(-420, -14), (-250, 0), (-110, 2), (-96, -26), (-420, -44)], FAT, sh=.4, sd=2)
    P = [(-440, -190), (-400, -236), (-200, -246), (0, -232), (150, -196), (170, -226), (210, -176), (330, -104), (340, -30), (200, 0), (-80, 6), (-130, -32), (-420, -40), (-448, -80)]
    if part: P = [(-440, -190), (-400, -236), (-200, -246), (-60, -236), (-20, -180), (-54, -130), (0, -90), (-30, -40), (10, 0), (-80, 6), (-130, -32), (-420, -40), (-448, -80)]
    cut(c, P, WHALE, sh=1.1, sd=5, tex='lines')
    if part: cut(c, [(-60, -236), (-20, -180), (-54, -130), (0, -90), (-30, -40), (10, 0), (-50, 4), (-86, -44), (-52, -92), (-104, -130), (-74, -184), (-104, -238)], FAT, sh=.2, sd=6)
    cut(c, [(-60, -40), (20, -36), (40, 26), (-10, 40), (-56, 4)] if not part else [(-190, -40), (-120, -36), (-100, 26), (-150, 40), (-196, 4)], WHALE2, sh=.6, sd=7); line(c, [(-190, -84), (-168, -76), (-146, -84)], 7, INKY); [line(c, [(-400 + 34 * i, -46), (-396 + 34 * i, -34)], 5, WHITE) for i in range(8)]
    c.restore()
    if smell:
        for i, a in enumerate((-280, -60, 150)):
            pts = [(x + (a + 26 * math.sin(j * .9 + t * 5 + i)) * s, y - (270 + 26 * j) * s) for j in range(9)]; line(c, pts, 20 * s, rgb('93A83A'), .85 * smell)
def chunk(c, x, y, s, rot=0, k=0):
    """A piece of blubber: dark skin, pale fat. Paper, no gore."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-110, -10), (-70, -58), (20, -64), (96, -40), (112, 14), (60, 56), (-40, 60), (-100, 34)], (FAT, FAT2)[k % 2], sh=1, sd=k + 2); cut(c, [(-116, -14), (-74, -66), (22, -74), (102, -48), (100, -26), (18, -46), (-64, -38), (-98, 4)], WHALE, sh=.4, sd=k + 3); c.restore()
def car(c, x, y, s, crush=0.0, load=False):
    """A new sedan. crush: how far the roof has gone down."""
    c.save(); c.translate(x, y); c.scale(s, s); q = 1 - .74 * crush; top = -150 - 130 * q
    cut(c, [(-190, -150), (-140 - 30 * crush, top), (110 + 40 * crush, top + 12 * crush), (190, -150)], shade(TEAL, .12), sh=.8, sd=2)
    cut(c, [(-158, -152), (-122 - 24 * crush, top + 22 * q + 6), (-14, top + 22 * q + 6 + 22 * crush), (-14, -152)], rgb('D8ECEC'), sh=0, sd=3); cut(c, [(8, -152), (8, top + 22 * q + 6 + 22 * crush), (98 + 34 * crush, top + 22 * q + 6), (154, -152)], rgb('D8ECEC'), sh=0, sd=4)
    if load: chunk(c, -14, top - 30, 1.42, -.06, 0)
    cut(c, [(-350, -60), (-344, -130), (-200, -158), (200, -158), (330, -138), (352, -60), (340, -36), (-340, -36)], TEAL, sh=1, sd=5); box(c, 0, -92, 660, 12, CREAM, sh=0); [disc(c, k * 334, -108, 20, (MUST if k < 0 else REDP), 9, sh=.3) for k in (-1, 1)]; box(c, 0, -44, 730, 18, GREY, sh=.4); box(c, 40, -118, 44, 9, CREAM, sh=.2)
    for k in (-1, 1): disc(c, k * 210 + 10 * k * crush, -34, 58, INKY, 16, sh=.6); disc(c, k * 210 + 10 * k * crush, -34, 28, WHITE, 12, sh=.2)
    c.restore()
def gull(c, x, y, s, t=0, fly=0, napkin=False, flip=False, look=0, bag=False):
    """A seagull, for lunch."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    if fly:
        f = math.sin(t * 9) * 60
        for k in (-1, 1): cut(c, [(k * 10, -20), (k * 120, -70 - f), (k * 240, -30 - f * 1.5), (k * 130, -24 - f * .7), (k * 20, 20)], shade(WHITE, .16), sh=.8, sd=4 + k); cut(c, [(k * 180, -52 - f * 1.2), (k * 240, -30 - f * 1.5), (k * 186, -28 - f)], INKY, sh=0, sd=8)
    else: [line(c, [(a, -10), (a, 52), (a + 22, 54)], 8, MUST) for a in (-14, 18)]
    cut(c, [(-130, -34), (-60, -74), (40, -84), (84, -40), (60, 6), (-20, 24), (-96, -4)], WHITE, sh=.8, sd=3)
    if not fly: cut(c, [(-150, -30), (-60, -66), (34, -58), (10, -14), (-70, -6)], shade(WHITE, .22), sh=.4, sd=5); cut(c, [(-176, -24), (-120, -40), (-104, -12)], INKY, sh=.2, sd=6)
    disc(c, 84, -112, 48, WHITE, 14, sh=.6); cut(c, [(118, -124), (182, -104), (178, -90), (116, -92)], MUST, sh=.4, sd=2); dot(c, 162, -96, 6, REDP); dot(c, 96 + 6 * look, -122, 9, INKY); line(c, [(78, -144), (110, -138)], 6, shade(WHITE, .4))
    if napkin: cut(c, [(48, -76), (126, -74), (96, 6), (60, -6)], REDP, sh=.5, sd=2); [dot(c, a, b, 6, CREAM) for a, b in ((74, -52), (100, -48), (82, -22))]
    if bag: line(c, [(10, 30), (10, 66)], 6, BROWN); box(c, 10, 110, 130, 92, WOOD, sh=.8); box(c, 10, 110, 14, 92, BROWN, sh=0)
    c.restore()
def crate(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, 0, -50, 210, 100, WOOD, sh=.8, tex='lines'); box(c, 0, -50, 170, 44, REDP, sh=.2); ink(c, 'DYNAMITE', 0, -37, 36, CREAM); c.restore()
def boulder(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); cut(c, [(-200, 0), (-220, -110), (-130, -210), (20, -240), (150, -190), (215, -80), (190, 0)], GREY, sh=1.1, sd=4, tex='dots'); cut(c, [(-130, -204), (20, -232), (60, -150), (-60, -120)], shade(GREY, -.25), sh=.2, sd=5); line(c, [(60, -150), (110, -70), (90, -10)], 6, shade(GREY, .3)); c.restore()
def beach(c, t=0, g=1230, sky=SKY, sea=True):
    sheet(c, sky, 'dots'); [cloud(c, (x + t * 16) % 1400 - 150, y, s) for x, y, s in ((230, 330, .7), (900, 470, .5))]
    if sea: ridge(c, g - 300, SEA2, 8, 240, t * 1.2, sd=2, tex='lines'); ridge(c, g - 220, SEA, 12, 300, 1 - t * 1.4, sd=3); ridge(c, g - 158, WHITE, 14, 330, t, sd=4, sh=.4)
    ridge(c, g - 130, SANDY, 12, 520, 1, sd=5, tex='dots')
def dunes(c, y, sd=2):
    ridge(c, y, DUNE, 40, 620, sd, sd=sd, tex='dots'); r = random.Random(sd)
    for i in range(11): x = 40 + 100 * i + r.uniform(-20, 20); [strip(c, x + a, y + 60, x + a * 2.6, y - 30 - r.uniform(0, 40), 9, GREEN, 3, sh=.2) for a in (-16, 0, 16)]
def engineer(c, x, y, s, **f): f.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[0], coat=rgb('B9A27A'), legs=rgb('4A4F5C'), hair='short', haircol=BROWN, hat='hard', hatcol=MUST, lamp=0, **f)
def visitor(c, x, y, s, **f): f.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[4], coat=PLUM, legs=NAVY, hair='side', haircol=rgb('6B4A2E'), tie=MUST, shirt=WHITE, **f)
PEOPLE = [dict(skin=SKINS[1], coat=rgb('D77A3B'), hair='long', haircol=BROWN), dict(skin=SKINS[0], coat=GREEN, hair='rim', haircol=GREY, glasses=True), dict(skin=SKINS[3], coat=rgb('E3B23C'), hair='curls', haircol=INKY), dict(skin=SKINS[4], coat=rgb('B84A62'), hair='bun', haircol=rgb('A8552A')), dict(skin=SKINS[2], coat=SEA2, hair='short', haircol=INKY)]
def person(c, x, y, s, k, **f): return doll(c, x, y, s, legs=(NAVY, BROWN)[k % 2], **{**PEOPLE[k % 5], 'mouth': 'flat', **f})
def umbrella(c, x, y, s, col, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); strip(c, 0, 0, 0, -330, 12, BROWN, sh=.5); cut(c, [(-190, -300), (-140, -390), (-50, -446), (50, -446), (140, -390), (190, -300), (126, -322), (64, -298), (0, -322), (-64, -298), (-126, -322)], col, sh=1, sd=3); c.restore()
def drops(c, t, n=26, sd=3, y1=1300, v=900, s=.30):
    r = random.Random(sd)
    for i in range(n): x, a, z = r.uniform(70, 1010), r.uniform(0, 1), r.uniform(.6, 1.3); y = (a * (y1 + 200) + t * v * (.8 + .4 * z)) % (y1 + 200) - 100; chunk(c, x, y, s * z, t * 5 * (1 if i % 2 else -1) + i, i)
def pencil(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); slab(c, -300, -34, 210, 34, MUST, sh=1.1, sd=2); slab(c, -300, -10, 210, 12, shade(MUST, .12), sh=0, sd=3, jit=1); cut(c, [(208, -34), (300, 0), (208, 34)], SAND, sh=.4, sd=4); cut(c, [(268, -13), (304, 0), (268, 13)], INKY, sh=0, sd=5); slab(c, -336, -34, -296, 34, GREY, sh=.2, sd=6); slab(c, -384, -32, -334, 32, FAT2, sh=.3, sd=7); c.restore()
def mike(c, x, y, s, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); strip(c, 0, 0, 0, 190, 34, INKY, sh=.8); disc(c, 0, -18, 44, GREY, 12, sh=.8); box(c, 0, 30, 60, 18, REDP, sh=.2); c.restore()
# ---------- the shots ----------
def fallcar(c, t, hit, slab_=True):
    beach(c, t, 1010); dunes(c, 1010, 3); slab(c, -60, 1120, W + 60, 2000, rgb('77787C'), sh=.6, sd=9); [box(c, x, 1330, 130, 16, CREAM, sh=0) for x in (170, 540, 910)]; k = clamp((t - hit) / .12); b = 26 * math.sin(clamp((t - hit) / .5) * 14) * math.exp(-max(0, t - hit) * 6) if t > hit else 0
    car(c, 540, 1280 + b * .4, 1.24, out_back(k, 2) if k else 0, load=t > hit + .02)
    if t <= hit + .02 and slab_: q = clamp(t / hit) ** 1.6; chunk(c, lerp(690, 522, q), lerp(330, 880, q), lerp(1.7, 1.76, q), lerp(-2.4, -.06, q))
    if 0 < t - hit < .5:
        z = (t - hit) / .5; [disc(c, 540 + a * (160 + 330 * z), 1010 - 90 * z * abs(a), 70 * (1 - z), CREAM, 10, sh=.4) for a in (-1.2, -.7, .7, 1.2)]
def s_slab(c, t, u, d): fallcar(c, t, hook.at(12) + .05)
def s_sum(c, t, u, d):
    page(c); k = lambda a: max(.06, out_back(clamp((t - a) / .22), 2)); whale(c, 545, 560, .72); ink(c, '8 TONS', 600, 720, 110, NAVY); (letters(c, '+', 270, 960, 220 * k(.25), REDP) if t > .25 else None)
    if t > .30: [crate(c, 520 + 210 * (i % 2), 960 - 96 * (i // 2), 1.0) for i in range(4)]
    line(c, [(230, 1030), (960, 1030)], 10, NAVY)
    if t > .6: letters(c, '= ?', 590, 1290, 230 * k(.6), REDP)
def s_whale(c, t, u, d): beach(c, t, 1180); whale(c, 476, 1240, .89 + .02 * u); [gull(c, x, y, s, t, 0, False, f) for x, y, s, f in ((200, 1375, .55, False), (930, 1330, .5, True))]; number(c, 1, 210, 330, max(.06, out_back(clamp(t / .25), 2))); label(c, 'OREGON, 1970', 640, 330, 96, CREAM, NAVY, -.02, sh=1.1) if t > q1.at(6) - T('s_whale') - .1 else None
def s_smell(c, t, u, d):
    tt = t + T('s_smell'); beach(c, t, 1180, rgb('D5DDA8')); whale(c, 760, 1250, 1.75, clamp((tt - q1.at(15)) / .3), t); label(c, '8 TONS', 400, 420, 170, NAVY, CREAM, -.03, sh=1.4) if tt > q1.at(12) else None
    if tt > q1.at(16): gull(c, 220, 1330, .9, t); strip(c, 330, 1200, 380, 1260, 30, WOOD, sh=.7); strip(c, 390, 1200, 340, 1262, 26, shade(WOOD, .15), sh=.5)
def s_phone(c, t, u, d):
    tt = t + T('s_phone'); sheet(c, TEAL, 'dots'); slab(c, -60, 1190, W + 60, H + 60, WOOD, sh=1.2, sd=3, tex='lines'); r = tt < q1.at(22); j = 8 * math.sin(t * 60) if r and t % .8 < .5 else 0
    cut(c, [(290, 1250), (330, 1010), (430, 930), (650, 930), (750, 1010), (790, 1250)], REDP, sh=1.4, sd=2); disc(c, 540, 1090, 112, CREAM, 20, sh=.6); [disc(c, 540 + 78 * math.cos(i * .57 - 1), 1090 + 78 * math.sin(i * .57 - 1), 17, INKY, 9, sh=0) for i in range(10)]; disc(c, 540, 1090, 34, MUST, 12, sh=.4)
    c.save(); c.translate(540 + j, 880 + j * .4 - (60 if not r else 0)); c.rotate(0 if r else -.12); cut(c, [(-300, 40), (-290, -40), (-190, -78), (190, -78), (290, -40), (300, 40), (190, 40), (170, -6), (-170, -6), (-190, 40)], shade(REDP, .15), sh=1.3, sd=5); c.restore()
    if not r: k = max(.06, out_back(clamp((tt - q1.at(22)) / .25), 2)); label(c, 'HIGHWAY DEPT.', 540, 520, 150 * k, MUST, BROWN, -.03, sh=1.5)
def s_road(c, t, u, d):
    beach(c, t, 1180); whale(c, 640, 1200, .68); number(c, 2, 210, 330, max(.06, out_back(clamp(t / .25), 2))); engineer(c, 230, 1400, 760, look=(1, .2), armR=(60, 118), armL=(20, 60), brow=-.4); [cut(c, [(x - 34, 1390), (x, 1270), (x + 34, 1390)], rgb('E8752A'), sh=.8, sd=i) or box(c, x, 1340, 44, 18, WHITE, sh=0) for i, x in enumerate((560, 760, 960))]; label(c, '?', 380, 640, 170, CREAM, REDP, .1, sh=1.1) if t > .8 else None
def s_equal(c, t, u, d):
    tt = t + T('s_equal'); page(c); whale(c, 540, 560, .74); k = out_back(clamp((tt - q2.at(13)) / .25), 2); letters(c, '=', 590, 800, 220, REDP); (boulder(c, 590, 1220, 1.35 * max(.06, k)) if tt > q2.at(13) else None)
def s_crates(c, t, u, d):
    beach(c, t, 1120); whale(c, 520, 1150, .95); n = 0
    for r in range(4):
        for q in range(5):
            a = .06 * n; n += 1; k = clamp((t - a) / .16)
            if k > 0: crate(c, 144 + 198 * q + 6 * (r % 2), lerp(-200, 1400 - 96 * r, k ** 1.5), .93)
    label(c, 'HALF A TON', 540, 420, 160, REDP, CREAM, -.03, sh=1.4) if t > .35 else None
def s_table(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 800, 480, .7); ridge(c, 1120, SANDY, 10, 500, 1, sd=5, tex='dots'); [gull(c, x, 1182 + 6 * math.sin(t * 6 + i), .92, t, 0, True, False, look=math.sin(t * 3 + i)) for i, x in enumerate((220, 530, 840))] if t + T('s_table') > q3.at(5) else label(c, 'RESERVED', 540, 1128, 96, CREAM, REDP, -.02, sh=1)
    slab(c, 60, 1200, 1020, 1262, WHITE, sh=1.2, sd=2); cut(c, [(60, 1250), (1020, 1250), (1000, 1560), (80, 1560)], REDP, sh=.8, sd=3, tex='grid'); [disc(c, x, 1212, 84, WHITE, 18, ry=22, sh=.7) for x in (230, 540, 850)]; number(c, 3, 210, 330, max(.06, out_back(clamp(t / .25), 2)))
def s_plan(c, t, u, d):
    tt = t + T('s_plan'); sheet(c, rgb('2C5C8A')); c.set_line_width(2); c.set_source_rgba(1, 1, 1, .16); c.new_path(); [(c.move_to(x, 0), c.line_to(x, H)) for x in range(0, W, 54)]; [(c.move_to(0, y), c.line_to(W, y)) for y in range(0, H, 54)]; c.stroke(); label(c, 'THE PLAN', 540, 330, 130, CREAM, NAVY, -.02, sh=1.1)
    whale(c, 520, 640, .62); k = clamp((tt - q3.at(12) + .1) / .3); arrow(c, 540, 720, 100, 80, MUST, math.pi / 2)
    if k > 0: [chunk(c, 540 + (i % 5 - 2) * 150 * k, 860 + 66 * (i // 5), .36, i) for i in range(10)]
    if tt > q3.at(14) - .1: arrow(c, 540, 1010, 100, 80, MUST, math.pi / 2); [gull(c, 220 + 300 * i, 1250 + 10 * abs(math.sin(t * 8 + i)), .85, t, 0, True) for i in range(3)]
def s_check(c, t, u, d):
    tt = t + T('s_check'); page(c); whale(c, 540, 540, .74); ink(c, '8 TONS', 590, 690, 110, NAVY); [crate(c, 380 + 210 * (i % 3), 930 - 96 * (i // 3), 1.0) for i in range(6)]; ink(c, '1/2 TON', 590, 1060, 110, NAVY); (label(c, 'RIGHT?', 590, 1230, 150, CREAM, REDP, -.04, sh=1.2) if tt > sum_.at(8) - .1 else None); pen(c, ring(590, 1020, 300, 84), (tt - sum_.at(5)) / .5, 12); pencil(c, 900, 380 + 20 * math.sin(t * 9), .55, 2.2)
def s_shrug(c, t, u, d):
    tt = t + T('s_shrug'); beach(c, t, 1130); whale(c, 640, 1130, .5); un = tt > sum_.at(13); k = clamp((tt - sum_.at(13)) / .2); engineer(c, 540, 1690, 1230, look=(-.6, 0) if un else (.6, .3), mouth='flat' if un else ('talk' if int(t * 8) % 2 else 'flat'), brow=-1 if un else 0, armL=(lerp(14, 60, k), lerp(0, 88, k)), armR=(lerp(14, 60, k), lerp(0, 88, k))); mike(c, 800, 1180, 1.25, -.7); label(c, 'NOT SURE', 540, 330, 130, CREAM, REDP, .03, sh=1.2) if tt > sum_.at(15) - .05 else None
def s_visitor(c, t, u, d):
    tt = t + T('s_visitor'); beach(c, t, 1130); dunes(c, 1140, 4); w = tt > sum_.at(25); visitor(c, 330, 1660, 1180, look=(1, .1), mouth='talk' if w and int(t * 8) % 2 else 'flat', brow=.6 if w else 0, armR=(100, 30) if w else (30, 40), armL=(16, 0)); c.save(); c.translate(790, 780); c.rotate(.04); box(c, 0, 0, 380, 520, WHITE, sh=1.4); ink(c, '8 TONS', 0, -140, 84, NAVY); ink(c, '1/2 TON', 0, -20, 84, NAVY); line(c, [(-140, 20), (140, 20)], 8, NAVY); ink(c, 'OK!', 0, 150, 110, NAVY); cross(c, 0, 20, 170, clamp((tt - sum_.at(26)) / .35)); c.restore(); label(c, 'LEARNED IT IN THE WAR', 540, 330, 84, CREAM, PLUM, -.02) if sum_.at(20) < tt else None
def s_brush(c, t, u, d):
    k = ease(clamp((t - .25) / 1.1)); beach(c, t, 1130); dunes(c, 1140, 4); x = 430 + 900 * k; visitor(c, x, 1420, 860, lean=.35 * k, mouth='o', look=(-1, 0), armL=(80, 20), armR=(80, 20)); c.save(); c.translate(x - 250, 1390); c.rotate(-.35 + .1 * math.sin(t * 16)); strip(c, 0, -60, -200, -860, 30, WOOD, sh=1); cut(c, [(-130, -90), (130, -90), (170, 40), (-170, 40)], MUST, sh=1, sd=3, tex='lines'); box(c, 0, -92, 280, 40, REDP, sh=.6); c.restore()
def s_pencils(c, t, u, d):
    page(c); k = lambda i: out_cubic(clamp((t - .06 * i) / .16)); [pencil(c, 560 + 30 * (i % 2), lerp(200 + 90 * i, 560 + 190 * i, k(i)), 1.0, lerp(-1.1, (.03, -.04, .02)[i], k(i))) for i in range(3)]; label(c, '3:45 P.M.', 560, 1220, 150, NAVY, CREAM, -.03, sh=1.3) if t > .3 else None
def s_boom(c, t, u, d):
    """One breath of quiet beach, then the column."""
    a = .42; q = max(0, t - a); sh = 16 * math.exp(-q * 2.4) if q > 0 else 0; c.save(); c.translate(sh * math.sin(t * 70), sh * math.cos(t * 55)); beach(c, t, 1180); (whale(c, 540, 1180, .55) if not q else None); z = out_cubic(clamp(q / .55))
    if q:
        r = random.Random(8); hgt = 960 * z
        for col, w, top, n in ((DUNE, 1.0, 1.0, 13), (SANDY, .72, .90, 11), (rgb('C79C62'), .46, .74, 9)):
            cut(c, [(540 - 130 * w, 1215), (540 - 90 * w, 1215 - hgt * .5 * top), (540 - 200 * w, 1215 - hgt * .86 * top), (540 + 200 * w, 1215 - hgt * .86 * top), (540 + 90 * w, 1215 - hgt * .5 * top), (540 + 130 * w, 1215)], col, sh=.8, sd=n)
            for i in range(n): a_ = r.uniform(0, 1); y = 1215 - hgt * top * (.45 + .55 * a_); disc(c, 540 + (i / (n - 1) * 2 - 1) * (110 + 210 * a_) * w * (.4 + .6 * z), y, (60 + 70 * a_) * w * (.4 + .6 * z), shade(col, .05 * (i % 2)), 11, sh=.5)
        for i in range(26): an = r.uniform(-2.7, -.44); v = r.uniform(500, 1150); chunk(c, 540 + math.cos(an) * v * z * 1.05, 900 + math.sin(an) * v * z + 330 * q * q, r.uniform(.22, .6), t * 6 + i, i)
    c.restore(); ridge(c, 1310, DUNE, 26, 500, 2, sd=6, tex='dots'); [person(c, x, 1660, 480, i, back=True, armL=(150 if q > .1 else 14, 10), armR=(150 if q > .1 else 14, 10)) for i, x in enumerate((130, 330, 760, 960))]
def s_rain(c, t, u, d):
    beach(c, t, 1000, rgb('CFC9C4')); dunes(c, 1010, 3); [person(c, x, y, s, i, mouth='gasp', look=(0, -.9), armR=(158, 6), armL=(30, 60)) for i, (x, y, s) in enumerate(((250, 1220, 560), (820, 1230, 560), (540, 1420, 700)))]; [umbrella(c, x, y, s, col, .06 * math.sin(t * 5 + i)) for i, (x, y, s, col) in enumerate(((310, 900, .85, REDP), (880, 905, .85, MUST), (625, 1010, 1.05, TEAL)))]; drops(c, t, 24, 3)
    tt = t + T('s_rain'); label(c, '1/4 MILE AWAY', 540, 350, 130, CREAM, NAVY, -.02, sh=1.3) if tt > rain.at(10) - .1 else None
def s_nobody(c, t, u, d):
    beach(c, t, 1000, rgb('CFC9C4')); dunes(c, 1040, 3); [person(c, x, 1480, 760, i + 1, mouth='flat', look=(math.sin(t * 5 + i), 0), blink=int(t * 7 + i) % 6 == 0, armL=(20, 0), armR=(24, 20)) for i, x in enumerate((200, 540, 880))]; [chunk(c, x, y, .36, i, i) for i, (x, y) in enumerate(((214, 770), (560, 760), (850, 1010), (470, 1040), (930, 1250), (240, 1190)))]; label(c, 'NOBODY HURT', 540, 380, 150, GREEN, CREAM, -.02, sh=1.3)
def s_car(c, t, u, d): z = 1.18; c.save(); c.translate(540, 1180); c.scale(z, z); c.translate(-540, -1180); fallcar(c, t, rain.at(22) - T('s_car') + .06); c.restore()
def s_owner(c, t, u, d):
    tt = t + T('s_owner'); beach(c, t, 960); dunes(c, 970, 3); slab(c, -60, 1090, W + 60, 2000, rgb('77787C'), sh=.6, sd=9); car(c, 690, 1230, 1.0, 1, True); h = visitor(c, 250, 1520, 960, look=(.9, -.1), mouth='o' if tt < rain.at(31) else 'flat', brow=-.9, armR=(70, 60), armL=(14, 0)); x, y = h[1]; line(c, [(x, y), (x + 6, y + 40)], 5, GREY); disc(c, x + 6, y + 58, 20, MUST, 9, sh=.5); strip(c, x + 6, y + 70, x + 10 + 6 * math.sin(t * 7), y + 130, 14, GREY, sh=.4)
def s_marks(c, t, u, d):
    page(c); [ink(c, f'{i + 1}.', 236, 480 + 240 * i, 100, NAVY, 'l') for i in range(3)]; whale(c, 560, 500, .42); boulder(c, 560, 740, .55); gull(c, 540, 950, .8, t, 0, True); [cross(c, 890, 450 + 240 * i, 62, clamp((t - .12 - .26 * i) / .22)) for i in range(3)]
def s_left(c, t, u, d):
    beach(c, t, 1130); cut(c, [(420, 1200), (520, 1160), (900, 1150), (1010, 1200), (930, 1330), (760, 1400), (560, 1350)], shade(DUNE, .3), sh=.6, sd=4); whale(c, 560, 1200, 1.05, 1, t, True); [chunk(c, x, y, s, i, i) for i, (x, y, s) in enumerate(((720, 1260, .5), (880, 1210, .4), (820, 1320, .6), (640, 1300, .35)))]; label(c, 'STILL HERE', 540, 400, 150, CREAM, REDP, .03, sh=1.3) if t + T('s_left') > marks.at(11) - .1 else None
def s_gone(c, t, u, d):
    sheet(c, SKY, 'dots'); cloud(c, 220, 420, .7); ridge(c, 1120, SANDY, 10, 500, 1, sd=5, tex='dots'); slab(c, 60, 1200, 1020, 1262, WHITE, sh=1.2, sd=2); cut(c, [(60, 1250), (1020, 1250), (1000, 1560), (80, 1560)], REDP, sh=.8, sd=3, tex='grid'); [disc(c, x, 1212, 84, WHITE, 18, ry=22, sh=.7) for x in (230, 540, 850)]; [cut(c, [(x - 40, 1196), (x + 40, 1190), (x + 22, 1140), (x - 16, 1130)], REDP, sh=.5, sd=i) for i, x in enumerate((230, 540, 850))]; [gull(c, 240 + 250 * i + 300 * u, 900 - 150 * i - 220 * u, .8 - .12 * i, t + i * .3, 1, False, bag=i < 2) for i in range(3)]
def s_again(c, t, u, d):
    tt = t + T('s_again'); page(c, None); label(c, '1979', 590, 420, 220, NAVY, CREAM, -.02, sh=1.3) if tt > again.at(1) else None; ink(c, '1. A WHALE LIES', 220, 760, 104, NAVY, 'l'); ink(c, 'ON A BEACH.', 220, 880, 104, NAVY, 'l'); ink(c, 'WHAT DO YOU DO?', 220, 1000, 104, NAVY, 'l'); pen(c, [(220, 1030), (500, 1022), (820, 1034)], (tt - again.at(4)) / .5, 12)
def s_tally(c, t, u, d):
    """Forty-one strokes, no jokes: these whales were alive when they came."""
    beach(c, t * .5, 1500, rgb('9FB4C4')); k = clamp(t / 1.3) * 41
    for i in range(41):
        if i < k: g, j = divmod(i, 5); x, y = 200 + 262 * (g % 3), 420 + 260 * (g // 3); line(c, [(x - 20, y + 170), (x + 170, y + 30)], 14, NAVY) if j == 4 else line(c, [(x + 44 * j, y + 6 * (j % 2)), (x + 44 * j + 5, y + 196)], 14, NAVY)
def s_dug(c, t, u, d):
    tt = t + T('s_dug'); dig = tt > again.at(20) - .1; beach(c, t, 1100, rgb('B7CBD3'))
    if not dig: crate(c, 540, 1010, 2.6); cross(c, 540, 880, 250, clamp((tt - again.at(17)) / .4))
    else:
        cut(c, [(120, 1180), (330, 1020), (560, 960), (760, 1030), (960, 1180)], DUNE, sh=1.1, sd=4, tex='dots'); cut(c, [(90, 1180), (990, 1180), (880, 1370), (200, 1370)], shade(DUNE, .35), sh=.5, sd=5)
        for i, x in enumerate((270, 540, 810)): c.save(); c.translate(x, 1190); c.rotate((-.2, .06, .22)[i] + .05 * math.sin(t * 7 + i)); strip(c, 0, 0, 0, -330, 22, WOOD, sh=.8); box(c, 0, -340, 96, 24, WOOD, sh=.6); cut(c, [(-56, -20), (56, -20), (50, 80), (0, 118), (-50, 80)], GREY, sh=.8, sd=3); c.restore()
        tick(c, 540, 560, 150, clamp((t - (again.at(20) - T('s_dug'))) / .3))
def s_learn(c, t, u, d):
    sheet(c, WOOD, 'lines'); c.save(); c.translate(500, 800); c.rotate(-.05); box(c, 0, 0, 720, 980, GRID, sh=1.6); [line(c, [(-300, -300 + 120 * i), (300 - 90 * (i % 3), -300 + 120 * i)], 10, NAVY, .55) for i in range(6)]; [cross(c, 280, -300 + 240 * i, 40, 1) for i in range(3)]; letters(c, '1/4', 0, -350, 150, REDP); pen(c, ring(0, -400, 150, 110), 1, 10); tick(c, 270, 400, 60, clamp((t - .7) / .3)); c.restore(); hourglass(c, 900, 1130, .95, .2 + .5 * u, rot=.04); pencil(c, 330, 1330, .8, -.12)
def s_there(c, t, u, d):
    tt = t + T('s_there'); beach(c, t, 1100); whale(c, 760, 1110, .42); [crate(c, 700 + 130 * (i % 3), 1190 - 58 * (i // 3), .6) for i in range(6)]; up = tt > end.at(10); visitor(c, 300, 1430, 800, look=(1, 0), mouth='talk' if up and int(t * 8) % 2 else 'flat', armR=(172, 0) if up else (14, 0), armL=(14, 0), brow=-.3); engineer(c, 740, 1540, 960, look=(.7, .6), mouth='smile', armL=(24, 80), armR=(24, 80)); c.save(); c.translate(740, 1060); c.rotate(-.04); box(c, 0, 0, 260, 200, WHITE, sh=1); ink(c, '1/2 TON', 0, 30, 76, NAVY); c.restore(); label(c, 'I CAN CHECK THAT', 440, 390, 92, CREAM, PLUM, -.03, sh=1.1) if tt > end.at(12) - .1 else None
def s_parked(c, t, u, d):
    beach(c, t, 1010); dunes(c, 1010, 3); slab(c, -60, 1120, W + 60, 2000, rgb('77787C'), sh=.6, sd=9); [box(c, x, 1330, 130, 16, CREAM, sh=0) for x in (170, 540, 910)]; car(c, 540, 1280, 1.24); k = clamp(t / (d * .8)); c.save(); c.translate(540, 1300); c.scale(1, .22); dot(c, 0, 0, 90 + 330 * k, INKY, .10 + .28 * k); c.restore(); label(c, 'BRAND NEW', 540, 600, 130, MUST, BROWN, -.03, sh=1.2) if t < d * .75 else None
SHOTS = [(0, s_slab), (hook.at(17) - .08, s_sum), (q1.t0 - .06, s_whale), (q1.at(11) - .08, s_smell), (q1.at(18) - .08, s_phone), (q2.t0 - .06, s_road), (q2.at(10) - .08, s_equal), (q2.at(16) - .10, s_crates), (q3.t0 - .06, s_table), (q3.at(8) - .08, s_plan), (sum_.t0 - .06, s_check), (sum_.at(9) - .08, s_shrug), (sum_.at(17) - .08, s_visitor), (sum_.at(29) - .10, s_brush), (down.t0 - .06, s_pencils), (down.t1 + .10, s_boom),
         (rain.t0 - .06, s_rain), (rain.at(16) - .08, s_nobody), (rain.at(19) - .08, s_car), (rain.at(27) - .08, s_owner), (marks.t0 - .06, s_marks), (marks.at(4) - .08, s_left), (marks.at(15) - .08, s_gone), (again.t0 - .06, s_again), (again.at(9) - .08, s_tally), (again.at(15) - .08, s_dug), (end.t0 - .06, s_learn), (end.at(7) - .08, s_there), (end.at(19) - .10, s_parked)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_whale=(0, -1), s_road=(0, -1), s_table=(0, -1), s_check=(1, 0), s_marks=(1, 0), s_again=(-1, 0), s_learn=(0, 1)), frame=dict(col=PLUM, inner=SAND, kind='holes', w=34))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd5.jpg', 8 if len(ids) * len(w) > 8 else 4, .24 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
