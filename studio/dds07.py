"""Dusty Disasters DS07: the Kentucky meat shower of 1876, told at a butcher's counter where nobody knows what to write on the label.
A label on a skewer goes through the story and gets another word every time. python3 dds07.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .26), ('yard', G, .20), ('taste', G, .24), ('label', G, .20), ('seven', G, .26), ('who', G, .26), ('sick', G, .26), ('proof', G, .26), ('end', G, .95)]
L, TOTAL = timeline('dds07', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, yard, taste, label_, seven, who, sick, proof, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
SKY, SKY2, GRASS, GRASS2, MEAT, MEAT2, FAT, BONE, TEAL, TEAL2, TILE, WOOD, WOOD2, RED, PINK, GREY, LILAC, SAGE, FROG, STRAW, BARN, COAL, RUST, BLUE = [rgb(x) for x in ('8FC4DA', 'BFE0E6', '9DB35A', '7B9444', 'C2433C', 'A2302E', 'F6D9C0', 'FFF3E0', '2F6F73', '1F4E52', 'E6EFE9', 'A8703F', '7C4D29', 'C8372D', 'E79C97', '8E9196', 'B7A3C9', '8FA886', '6FA04B', 'E9C46A', '9A4A3A', '2B2622', 'B5562F', '4C7FA8')]
# ---------- the box: a butcher's awning over the stage ----------
def awning_frame(col=TEAL, inner=CREAM, w=30):
    s, x = surface(W, H, True); r = random.Random(3); m = 34; P = [(m, m)] + [(W - m + r.uniform(-3, 3), m + (H - 2 * m) * i / 26) for i in range(27)] + [(W - m - (W - 2 * m) * i / 14, H - m + r.uniform(-3, 3)) for i in range(15)] + [(m + r.uniform(-3, 3), H - m - (H - 2 * m) * i / 26) for i in range(27)]
    def path(): x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path()
    x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for a, q in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * q, 12 * q); path(); x.set_source_rgba(.08, .05, .04, a); x.fill(); x.restore()
    path(); x.set_source_rgb(*col); x.fill(); x.set_fill_rule(cairo.FILL_RULE_WINDING); n = 11; b = (W + 40) / n
    def flap(i, dx=0, dy=0):
        a = -20 + b * i; x.new_path(); x.move_to(a + dx, -20); x.line_to(a + b + dx, -20); x.line_to(a + b + dx, 122 + dy); x.arc(a + b / 2 + dx, 122 + dy, b / 2, 0, math.pi); x.close_path()
    for a, q in SHADOW: [(flap(i, 7 * q, 16 * q), x.set_source_rgba(.08, .05, .04, a), x.fill()) for i in range(n)]
    for i in range(n): flap(i); x.set_source_rgb(*((col, inner)[i % 2])); x.fill(); x.set_line_width(3); flap(i); x.set_source_rgba(0, 0, 0, .12); x.stroke()
    x.rectangle(0, 104, W, 6); x.set_source_rgba(0, 0, 0, .13); x.fill(); K._frames[(col, inner, 'awning', w)] = s
awning_frame()
# ---------- meat, labels ----------
def steak(c, x, y, s, rot=0, k=0, bone=True):
    """Fresh from the sky: a red piece with a fat edge."""
    sh = ([(-100, -20), (-70, -72), (-6, -84), (62, -60), (104, -6), (84, 54), (22, 78), (-48, 70), (-92, 36)], [(-88, -48), (-20, -80), (70, -66), (98, -10), (60, 40), (40, 84), (-30, 66), (-84, 40)], [(-104, 0), (-60, -56), (20, -62), (96, -34), (92, 26), (30, 62), (-50, 56)])[k % 3]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, sh, FAT, sh=.9 / max(.5, s), sd=k, smooth=True); cut(c, [(a * .84 + 3, b * .82 + 2) for a, b in sh], (MEAT, MEAT2, MEAT)[k % 3], sh=.15, sd=k + 4, smooth=True)
    for a, b, l, q in ((-40, -20, 46, .3), (10, 20, 52, -.4), (30, -26, 34, .7)): line(c, [(a, b), (a + l * math.cos(q) * .5, b + l * math.sin(q) * .5 - 6), (a + l * math.cos(q), b + l * math.sin(q))], 6, PINK)
    if bone and k % 3 == 0: disc(c, -44, 14, 19, BONE, 9, sh=.3, sd=2); dot(c, -44, 14, 8, PINK)
    c.restore()
def flag(c, x, y, words, s=1.0, rot=0, col=NAVY, paper=CREAM, size=92, skewer=190):
    """The label of a butcher: a card on a skewer that is stuck into the goods at x, y."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); words = words if isinstance(words, (list, tuple)) else [words]; w = max([width(q, size) for q in words] + [120]) + 70; h = size * 1.16 * len(words) + 46; strip(c, 0, 0, 0, -skewer - h + 10, 13, GREY, sh=.6); disc(c, 0, -skewer - h - 8, 17, RED, 10, sh=.5); slab(c, -w / 2, -skewer - h, w / 2, -skewer, paper, sh=1.2, sd=len(words) + 3); line(c, [(-w / 2 + 16, -skewer - h + 16), (w / 2 - 16, -skewer - h + 16), (w / 2 - 16, -skewer - 16), (-w / 2 + 16, -skewer - 16), (-w / 2 + 16, -skewer - h + 16)], 5, RED)
    for i, q in enumerate(words): ink(c, q, 0, -skewer - h + 23 + size * (.98 + 1.16 * i), size, col)
    c.restore()
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
def popflag(c, tt, a, x, y, words, s=1.0, **k):
    q = popk(tt, a)
    if q: flag(c, x, y, words, s * q, **k)
def tagshape(c, x, y, s, draw_, word, rot=0, col=CREAM):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-190, -150), (-140, -200), (140, -200), (190, -150), (190, 200), (-190, 200)], col, sh=1.2, sd=4); dot(c, 0, -165, 14, BROWN); draw_(c); ink(c, word, 0, 168, 104, NAVY); c.restore()
def sheephead(c):
    [disc(c, math.cos(i * .785) * 66, -40 + math.sin(i * .785) * 52, 40, WHITE, 10, sh=.3, sd=i) for i in range(8)]; [c.save() or c.translate(a * 70, -40) or c.rotate(a * .5) or cut(c, [(0, -14), (a * 58, -6), (a * 52, 22), (0, 16)], COAL, sh=.3, sd=2) or c.restore() for a in (-1, 1)]; cut(c, [(-40, -70), (40, -70), (32, 20), (0, 44), (-32, 20)], COAL, sh=.4, sd=3); [dot(c, a * 18, -34, 9, WHITE) for a in (-1, 1)]; [dot(c, a * 18, -34, 4.5, INKY) for a in (-1, 1)]; disc(c, 0, -84, 34, WHITE, 9, sh=.3)
def deerhead(c):
    for a in (-1, 1): line(c, [(a * 18, -80), (a * 46, -128), (a * 36, -168)], 11, WOOD2); line(c, [(a * 46, -128), (a * 84, -156)], 11, WOOD2); cut(c, [(a * 30, -64), (a * 98, -84), (a * 60, -38)], WOOD, sh=.3, sd=2)
    cut(c, [(-44, -84), (44, -84), (36, 0), (18, 46), (-18, 46), (-36, 0)], WOOD, sh=.5, sd=3); cut(c, [(-18, 10), (18, 10), (16, 46), (-16, 46)], FAT, sh=.1, sd=4); dot(c, 0, 34, 12, INKY); [dot(c, a * 26, -36, 9, INKY) for a in (-1, 1)]
# ---------- people ----------
def crouch(c, x, y, s, arms=((40, 30), (40, 30)), look=(0, 0), mouth='flat', brow=0, lean=0, **f):
    """The farmer's wife: a long dress, an apron, a bonnet."""
    c.save(); c.translate(x, y); c.rotate(lean); q = s / 1000; D = rgb('7B5C8C'); cut(c, [(-110 * q, -400 * q), (110 * q, -400 * q), (250 * q, 0), (-250 * q, 0)], D, sh=.8, tex='dots', sd=3); cut(c, [(-86 * q, -390 * q), (86 * q, -390 * q), (140 * q, -60 * q), (-140 * q, -60 * q)], CREAM, sh=.4, sd=4)
    r = 1.18 * q; fy = -790 * q; cut(c, [(-136 * r, fy - 40 * r), (-100 * r, fy - 140 * r), (0, fy - 172 * r), (100 * r, fy - 140 * r), (136 * r, fy - 40 * r), (120 * r, fy + 80 * r), (-120 * r, fy + 80 * r)], CREAM, sh=.7, sd=5)
    h = doll(c, 0, 0, s, skin=SKINS[0], coat=D, legless=True, apron=CREAM, hair='side', haircol=rgb('7A4A28'), look=look, mouth=mouth, brow=brow, armL=arms[0], armR=arms[1], stripe='dots', **f); cut(c, [(-122 * r, fy - 62 * r), (-86 * r, fy - 128 * r), (0, fy - 150 * r), (86 * r, fy - 128 * r), (122 * r, fy - 62 * r), (60 * r, fy - 90 * r), (-60 * r, fy - 90 * r)], WHITE, sh=.5, sd=6); cut(c, [(-20 * r, fy + 108 * r), (-60 * r, fy + 96 * r), (-54 * r, fy + 138 * r), (0, fy + 118 * r), (54 * r, fy + 138 * r), (60 * r, fy + 96 * r), (20 * r, fy + 108 * r)], RED, sh=.4, sd=7)
    c.restore(); return [(x + a * math.cos(lean) - b * math.sin(lean), y + a * math.sin(lean) + b * math.cos(lean)) for a, b in h]
def gent(c, x, y, s, k=0, napkin=True, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(4, 0)[k]], coat=(rgb('4B5A3C'), rgb('3D4A72'))[k], legs=INKY, hair='rim' if k else 'short', haircol=(rgb('8A4B25'), GREY)[k], tash=k == 1, beard=k == 0, hat='bowler', hatcol=(COAL, rgb('5A4632'))[k], shirt=WHITE, tie=None if napkin else RED, **f); q = s / 1000
    if napkin: cut(c, [(x - 92 * q, y - 655 * q), (x + 92 * q, y - 655 * q), (x + 60 * q, y - 520 * q), (x, y - 420 * q), (x - 60 * q, y - 520 * q)], WHITE, sh=.6, sd=3, tex='grid')
    return h
def butcher(c, x, y, s, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[1], coat=WHITE, legs=NAVY, apron=RED, hair='short', haircol=COAL, tash=True, stripe=None, **f); q = s / 1000; fy = y - 790 * q; r = 1.18 * q; cut(c, [(x - 100 * r, fy - 74 * r), (x - 90 * r, fy - 122 * r), (x + 90 * r, fy - 122 * r), (x + 100 * r, fy - 74 * r)], CREAM, sh=.6, sd=2); box(c, x, fy - 74 * r, 210 * r, 16 * r, RED, sh=.3); return h
def prof(c, x, y, s, k=0, **f): f.setdefault('mouth', 'talk'); return doll(c, x, y, s, skin=SKINS[(0, 4)[k]], coat=(rgb('5B4A6B'), rgb('4F6B5A'))[k], legs=INKY, hair=('rim', 'curls')[k], haircol=(GREY, rgb('8A4B25'))[k], glasses=True, beard=k == 0, tie=(MUST, RED)[k], shirt=WHITE, **f)
def fork(c, x, y, s, rot=0, meat=None):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); strip(c, 0, 130, 0, -60, 16, GREY, sh=.6); box(c, 0, -70, 62, 22, GREY, sh=.4); [strip(c, a * 22, -70, a * 22, -150, 11, GREY, sh=.4) for a in (-1, 0, 1)]
    if meat is not None: steak(c, 0, -150, .62, .3, meat, False)
    c.restore()
# ---------- birds ----------
def vulture(c, x, y, s, look=0, napkin=False, mood='flat', hop=0, flip=False, wings=0, lean=0):
    """A turkey vulture that sits: black, hunched, a bald red head."""
    c.save(); c.translate(x, y - hop); c.rotate(lean); c.scale(-s if flip else s, s); B = COAL; B2 = rgb('443B35')
    for a in (-1, 1): line(c, [(a * 34, -60), (a * 34, 0)], 13, rgb('C9A58F')); [line(c, [(a * 34, 0), (a * 34 + b * 24, 8)], 9, rgb('C9A58F')) for b in (-1, 0, 1)]
    cut(c, [(-60, -40), (0, 70), (60, -40)], B, sh=.6, sd=2); disc(c, 0, -190, 128, B, 14, ry=158, sh=1.0, sd=4)
    for a in (-1, 1): w = wings * 1.7; c.save(); c.translate(a * 92, -286); c.rotate(-a * w); cut(c, [(a * -30, -40), (a * 40, -30), (a * 62, 60), (a * 48, 190), (a * 10, 270), (a * -8, 200), (a * -34, 90)], B2, sh=.7, sd=5); [line(c, [(a * 6, 60 + 50 * i), (a * 40, 80 + 50 * i)], 5, B) for i in range(3)]; c.restore()
    [disc(c, math.cos(i * .7 + .2) * 74, -322 + math.sin(i * .7 + .2) * 26, 34, rgb('6B5D52'), 9, sh=.4, sd=i) for i in range(9)]
    lx = look * 16; strip(c, 0, -330, lx * .6, -400, 60, rgb('B4483F'), 52, sh=.3); disc(c, lx, -430, 66, rgb('C9544A'), 13, sh=.7, sd=3); [line(c, [(lx - 30, -474 + 9 * i), (lx + 30, -474 + 9 * i)], 4, rgb('A23C35')) for i in range(2)]
    for a in (-1, 1): ex = lx + a * 27; dot(c, ex, -436, 17 if mood != 'gasp' else 23, WHITE); dot(c, ex + look * 6, -434, 8, INKY); line(c, [(ex - 20, -462 + a * (4 if mood == 'flat' else -5)), (ex + 20, -462 - a * (4 if mood == 'flat' else -5))], 7, rgb('7E2C27'))
    o = 18 if mood in ('open', 'gasp') else 0; cut(c, [(lx - 22, -420), (lx + 22, -420), (lx + 15, -376), (lx, -352), (lx - 15, -376)], BONE, sh=.5, sd=6)
    if o: cut(c, [(lx - 16, -376), (lx + 16, -376), (lx, -334)], rgb('5A1F1A'), sh=0, sd=7); cut(c, [(lx - 14, -350), (lx + 14, -350), (lx, -322)], BONE, sh=.3, sd=8)
    if napkin: cut(c, [(-74, -318), (74, -318), (46, -210), (0, -140), (-46, -210)], WHITE, sh=.7, sd=9, tex='grid')
    c.restore()
def flyer(c, x, y, s, t, k=0, open_=False, flip=False):
    """The same bird from the side, high up."""
    a = .22 * math.sin(t * 5 + k); c.save(); c.translate(x, y); c.scale(-s if flip else s, s); cut(c, [(-150, 6), (-215, -26), (-222, 24)], COAL, sh=.5, sd=1); disc(c, -20, 0, 140, COAL, 16, ry=48, sh=1, sd=2)
    for q in (-1, 1): c.save(); c.translate(0, -12); c.scale(1, .62 + .38 * math.sin(t * 6 + k + (0 if q > 0 else .3))); cut(c, [(-60, 0), (-130 + 40 * q, -250), (-96 + 40 * q, -300), (-66 + 40 * q, -262), (-36 + 40 * q, -306), (-6 + 40 * q, -258), (24 + 40 * q, -290), (60, 0)], rgb('443B35') if q < 0 else rgb('544941'), sh=.8, sd=4 + q); c.restore()
    disc(c, 116, -10, 36, rgb('6B5D52'), 10, sh=.4); disc(c, 152, -8, 34, rgb('C9544A'), 11, sh=.5); dot(c, 162, -16, 8, WHITE); dot(c, 165, -15, 4, INKY)
    if open_: cut(c, [(178, -20), (226, -14), (182, -2)], BONE, sh=.3, sd=6); cut(c, [(176, 6), (216, 26), (170, 20)], BONE, sh=.3, sd=7)
    else: cut(c, [(178, -18), (228, 0), (214, 12), (178, 8)], BONE, sh=.3, sd=6)
    c.restore()
# ---------- places ----------
def farm(c, t, g=1160, house=True, fence=True, sun=True):
    sheet(c, SKY, 'dots'); disc(c, 880, 360, 92, MUST, 18, sh=.8) if sun else None; ridge(c, g - 130, rgb('A9C0A0'), 40, 520, 1, sd=3); ridge(c, g - 50, GRASS2, 26, 460, 2, sd=5)
    if house: slab(c, 90, g - 330, 400, g - 30, CREAM, sh=1, sd=4, tex='lines'); cut(c, [(50, g - 320), (245, g - 470), (440, g - 320)], BARN, sh=1, sd=5); slab(c, 316, g - 500, 362, g - 380, RUST, sh=.6, sd=6); slab(c, 210, g - 190, 290, g - 30, WOOD2, sh=.3, sd=7); [box(c, a, g - 232, 60, 70, SKY2, sh=.2) for a in (145, 350)]
    ridge(c, g, GRASS, 12, 520, 2, sd=6, tex='dots')
    if fence: fence_(c, g + 40)
def fence_(c, y, x0=-40, x1=None, s=1.0):
    x1 = x1 or W + 60; [strip(c, x0, y - q * s, x1, y - q * s + 6, 24 * s, WOOD, sh=.6) for q in (130, 60)]; n = int((x1 - x0) / (170 * s)) + 1; [cut(c, [(x0 + 60 + i * 170 * s - 18 * s, y), (x0 + 60 + i * 170 * s - 18 * s, y - 180 * s), (x0 + 60 + i * 170 * s, y - 204 * s), (x0 + 60 + i * 170 * s + 18 * s, y - 180 * s), (x0 + 60 + i * 170 * s + 18 * s, y)], WOOD2, sh=.6, sd=i) for i in range(n)]
def rain(c, t, n=16, y0=-150, y1=1500, s=.62, v=900, sd=2, stop=1e9):
    """It rains meat."""
    r = random.Random(sd)
    for i in range(n):
        x, ph, k, z, w = r.uniform(70, 1010), r.random(), r.randrange(3), r.uniform(.6, 1.15), r.uniform(-3, 3); d = y1 - y0; p = (ph + (min(t, stop)) * v * (.8 + .4 * z) / d) % 1; steak(c, x + 20 * math.sin(t * 3 + i), y0 + d * p, s * z, w * t + ph * 6, k)
def kettle(c, x, y, s, t, hot=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(4): a = math.sin(t * 12 + i * 2) * 10; cut(c, [(-90 + 52 * i, 60), (-70 + 52 * i + a, -30 - 14 * (i % 2)), (-42 + 52 * i, 60)], (RED, MUST)[i % 2], sh=.4, sd=i)
    [strip(c, a * 120, 70, a * 84, -60, 20, COAL, sh=.5) for a in (-1, 1)]; cut(c, [(-170, -200), (170, -200), (150, -60), (84, 14), (-84, 14), (-150, -60)], COAL, sh=1.2, sd=3); disc(c, 0, -204, 178, rgb('4A423C'), 20, ry=38, sh=.5); disc(c, 0, -204, 152, rgb('F0E3C4'), 20, ry=27, sh=0)
    if hot: [disc(c, -110 + 44 * i + 8 * math.sin(t * 5 + i), -214 - 12 * abs(math.sin(t * 4 + i * 1.3)), 15 + 7 * (i % 3), WHITE, 10, sh=.3) for i in range(6)]
    c.restore()
def shop(c, t, y=1140):
    """Behind the counter: tiles, a rail with hooks."""
    sheet(c, TILE); [line(c, [(x, 120), (x, y)], 4, rgb('C6D6CD')) for x in range(0, W + 1, 120)]; [line(c, [(0, q), (W, q)], 4, rgb('C6D6CD')) for q in range(180, y, 120)]
def counter(c, y=1140): slab(c, -60, y + 50, W + 60, H + 60, TEAL, sh=1.2, sd=3); [slab(c, 60 + 330 * i, y + 120, 350 + 330 * i, H, shade(TEAL, .10), sh=.2, sd=5 + i) for i in range(3)]; slab(c, -60, y, W + 60, y + 60, WHITE, sh=1.3, sd=4)
def tray(c, x, y, s=1.0, n=3): c.save(); c.translate(x, y); c.scale(s, s); cut(c, [(-280, 0), (280, 0), (240, 46), (-240, 46)], GREY, sh=1, sd=2); [steak(c, a, b, z, r_, k) for a, b, z, r_, k in ((-130, -40, 1.05, .1, 0), (130, -36, 1.0, -.2, 1), (0, -66, 1.15, .15, 2))[:n]]; c.restore()
def bottle(c, x, y, s, k=0, rot=0, word=None, old=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); g = rgb('D6E8E2'); cut(c, [(-60, 0), (-64, -170), (-26, -214), (-26, -262), (26, -262), (26, -214), (64, -170), (60, 0)], g, sh=1, sd=2); cut(c, [(-52, -6), (-55, -128), (55, -128), (52, -6)], rgb('EFE2A6'), sh=0, sd=3); steak(c, 0, -62, .46, k * 1.3, k, False) if not old else cut(c, [(-36, -66), (-6, -92), (34, -78), (38, -44), (0, -28), (-32, -38)], rgb('FBF3E6'), sh=.5, sd=6, smooth=True); box(c, 0, -276, 46, 44, WOOD, sh=.5); line(c, [(-44, -160), (-44, -40)], 7, WHITE, .8); (box(c, 0, -36, 110, 44, CREAM, sh=.4), ink(c, word, 0, -22, 34, NAVY)) if word else None; c.restore()
# ---------- the shots ----------
def s_rain(c, t, u, d):
    farm(c, t); kettle(c, 790, 1360, .82, t); crouch(c, 430, 1420, 800, ((130, 30), (60, 90)), look=(.2, -1), mouth='gasp', brow=-1, lean=-.03); [steak(c, x, y, .5, r_, k) for x, y, r_, k in ((110, 1390, .3, 1), (610, 1420, -.4, 0), (960, 1410, .1, 2), (250, 1455, .2, 2))]; rain(c, t + .9, 17, -200, 1500, .66, 900, 5)
def s_cow(c, t, u, d):
    """Somebody in the field takes it personally."""
    farm(c, t, 1120, house=False); W2 = rgb('F3EADB'); z = clamp((t - .15) / .5); c.save(); c.translate(560, 1420); [strip(c, a, -200, a + 6, 0, 54, W2, 42, sh=.5) for a in (-60, 60, 230, 340)]; cut(c, [(-110, -430), (380, -440), (420, -200), (380, -130), (-90, -130), (-140, -260)], W2, sh=1.1, sd=3); cut(c, [(60, -432), (240, -436), (210, -300), (90, -310)], BROWN, sh=.1, sd=4); cut(c, [(300, -200), (400, -240), (380, -140), (300, -134)], BROWN, sh=.1, sd=5); line(c, [(400, -400), (450, -300 + 20 * math.sin(t * 5)), (440, -190)], 14, W2); disc(c, 440, -180, 24, BROWN, 9, sh=.3)
    c.translate(-170, -470); c.rotate(-.10 + .02 * math.sin(t * 24)); [cut(c, [(a * 90, -90), (a * 180, -110), (a * 150, -40), (a * 84, -44)], BROWN, sh=.5, sd=6) for a in (-1, 1)]; [cut(c, [(a * 50, -130), (a * 96, -200), (a * 84, -120)], BONE, sh=.4, sd=7) for a in (-1, 1)]; cut(c, [(-100, -140), (100, -140), (92, 40), (60, 120), (-60, 120), (-92, 40)], W2, sh=1, sd=8); cut(c, [(10, -138), (100, -138), (92, 0), (20, -20)], BROWN, sh=.1, sd=9); disc(c, 0, 90, 84, PINK, 14, ry=58, sh=.4); [dot(c, a * 34, 76, 9, rgb('8C4A4A')) for a in (-1, 1)]; dot(c, 0, 116, 17, rgb('5A1F1A')); [(dot(c, a * 44, -60, 30, WHITE), dot(c, a * 44 - 6, -56 + 26 * z - 14, 13, INKY)) for a in (-1, 1)]; c.restore()
    steak(c, 220, lerp(200, 1390, z * z) if z < 1 else 1390, 1.1, 3 * (1 - z), 0); rain(c, t + 2, 9, -200, 1300, .5, 900, 12)
def s_raw(c, t, u, d):
    sheet(c, SKY, 'dots'); ridge(c, 1180, GRASS, 14, 460, 1, sd=4, tex='dots'); fence_(c, 1520, -60, W + 80, 2.5); k = .03 * math.sin(t * 5); c.save(); c.translate(560, 1100); c.rotate(k); steak(c, 0, 60, 2.7, .12, 0); c.restore(); popflag(c, t, .30, 640, 1010, 'RAW', 1.35, rot=.09)
def s_sky(c, t, u, d):
    sheet(c, SKY); disc(c, 540, 560, 210 + 5 * math.sin(t * 3), MUST, 26, sh=1); [strip(c, 540 + math.cos(i * .524 + t * .3) * 260, 560 + math.sin(i * .524 + t * .3) * 260, 540 + math.cos(i * .524 + t * .3) * 350, 560 + math.sin(i * .524 + t * .3) * 350, 34, MUST, 16, sh=.7) for i in range(12)]; [dot(c, 540 + a * 74, 530, 15, INKY) for a in (-1, 1)]; [line(c, [(540 + a * 74 - 30, 480 - 8 * a), (540 + a * 74 + 30, 480 - 24 + 8 * a)], 10, BROWN) for a in (-1, 1)]; dot(c, 540, 640, 20, rgb('5A1F1A')); [dot(c, 540 + a * 120, 600, 30, rgb('E98324'), .5) for a in (-1, 1)]
    y = lerp(120, 1330, u ** 1.4); steak(c, 330 + 40 * math.sin(t * 3), y, 1.25, t * 2, 1); steak(c, 800, y - 420, 1.0, -t * 2, 2)
def s_soap(c, t, u, d):
    tt = t + T('s_soap'); q = clamp((tt - A(yard, 'when') + .28) / .30); farm(c, t); kettle(c, 640, 1400, 1.25, t); a = .5 * math.sin(t * 4); hit = q >= 1; h = crouch(c, 300, 1430, 960, ((20, 10), (58 + 8 * a, 34)), look=(1, .4) if not hit else (1, .7), mouth='smile' if not hit else 'o', brow=0 if not hit else -1); hx, hy = h[1]; strip(c, hx - 30, hy - 90, 640 + 60 * a, 1150, 22, WOOD, sh=.7)
    if q > 0 and not hit: steak(c, 690, lerp(120, 1130, q * q), .95, q * 3, 0)
    if hit: z = tt - A(yard, 'when') - .02; [disc(c, 640 + b * (60 + 260 * z), 1130 - 240 * z * 2 + 900 * z * z, 24, WHITE, 9, sh=.4) for b in (-1.2, -.6, .1, .7, 1.3)] if z < .6 else None; steak(c, 690, 1132, .8, .2, 0)
def s_down(c, t, u, d):
    farm(c, t); r = rain; r(c, t + .3, 13, -200, 1450, .6, 1000, 9); k = ease(clamp(t / .3)); h = crouch(c, 540, 1440, 940, ((150, 20), (150, 20)), look=(0, -1), mouth='gasp', brow=-1); y = 1440 - 968; cut(c, [(300, y + 60), (330, y - 30), (540, y - 74), (750, y - 30), (780, y + 60)], GREY, sh=1.3, sd=3); box(c, 540, y + 56, 520, 30, shade(GREY, .2), sh=.5); [steak(c, 540 + a, y - 60 - 130 * abs(math.sin(t * 5 + i * 1.4)), .52, t * 4 + i, i) for i, a in enumerate((-150, 10, 160))]
def s_strip(c, t, u, d):
    """From above: a field, a strip of paper, a rule."""
    tt = t + T('s_strip'); sheet(c, GRASS, 'dots'); slab(c, 90, 230, 330, 470, CREAM, sh=1, sd=2); cut(c, [(90, 230), (210, 350), (330, 230)], BARN, sh=.5, sd=3); cut(c, [(90, 470), (210, 350), (330, 470)], shade(BARN, .15), sh=.5, sd=4); [tree(c, x, y, .8) for x, y in ((930, 420), (820, 330), (980, 1310))]; c.save(); c.translate(560, 860); c.rotate(-.14); slab(c, -430, -215, 430, 215, rgb('C4D07E'), sh=.5, sd=6); r = random.Random(8); n = int(clamp(t / 1.3) * 34); [steak(c, r.uniform(-390, 390), r.uniform(-180, 180), .34, r.uniform(0, 6), r.randrange(3)) if i < n else None for i in range(34)]
    k = ease(clamp((tt - A(yard, 'hundred') + .1) / .5)); (slab(c, -430, 240, -430 + 860 * k, 320, MUST, sh=.8, sd=7), [line(c, [(-430 + 43 * i, 244), (-430 + 43 * i, 262 if i % 5 else 280)], 4, BROWN) for i in range(int(20 * k) + 1)]) if k > .02 else None; ink(c, '100 YARDS', 0, 312, 64, BROWN) if k > .9 else None; c.restore()
def s_neigh(c, t, u, d):
    farm(c, t, 1010, house=False, fence=False); P = ((150, 720, 0), (400, 800, 2), (660, 760, 3), (920, 800, 1))
    for i, (x, s, k) in enumerate(P): b = 8 * math.sin(t * 5 + i); doll(c, x, 1400 + b, s, skin=SKINS[k], coat=(BLUE, RUST, SAGE, BROWN)[i], legs=COAL, hair=('short', 'long', 'curls', 'side')[i], haircol=(COAL, BROWN, INKY, rgb('B5672E'))[i], hat=('flat', None, None, 'bowler')[i], hatcol=WOOD2, look=(math.sin(t * 2 + i) * .5, 1), mouth=('o', 'flat', 'frown', 'o')[i], brow=-.6, armL=(20, 100 if i % 2 else 10), armR=(20, 10))
    fence_(c, 1480, -60, W + 80, 1.45); [steak(c, x, y, .85, r_, k) for x, y, r_, k in ((250, 1300, .2, 0), (560, 1290, -.2, 1), (850, 1310, .3, 2))]
def table(c, y=1180): slab(c, -60, y, W + 60, y + 70, CREAM, sh=1.3, sd=2, tex='grid'); cut(c, [(-60, y + 60), (W + 60, y + 60), (W + 60, H + 60), (-60, H + 60)], shade(CREAM, .06), sh=.5, sd=3, tex='grid')
def s_two(c, t, u, d):
    tt = t + T('s_two'); k = ease(clamp((tt - A(taste, 'taste') + .1) / .3)); sheet(c, SKY2, 'dots'); ridge(c, 980, GRASS2, 26, 460, 2, sd=5)
    for i, x in enumerate((290, 790)): h = gent(c, x, 1660, 1060, i, look=((.3, -.3) if i == 0 else (-.3, -.3)) if k < 1 else (0, 0), mouth='o' if k > .3 else 'flat', blink=k > .95, armR=(lerp(60, 34, k), lerp(70, 128, k)) if i == 0 else (12, 0), armL=(12, 0) if i == 0 else (lerp(60, 34, k), lerp(70, 128, k))); hx, hy = h[1 - i]; fork(c, hx, hy - 10, .85, lerp(.1, -.9 if i == 0 else .9, k), i)
    table(c, 1290); [(disc(c, x, 1320, 150, WHITE, 22, ry=34, sh=.8), steak(c, x, 1306, .7, .2, i)) for i, x in enumerate((290, 790))]
def s_verdict(c, t, u, d, k, word, head, bg):
    sheet(c, bg, 'dots'); ch = math.sin(t * 13) * 10; h = gent(c, 540 + (-250 if k == 0 else 250), 1700, 1350, k, look=(.7 if k == 0 else -.7, -.6), mouth='flat' if int(t * 5) % 2 else 'o', brow=.5, armL=(20, 110) if k else (12, 0), armR=(20, 110) if k == 0 else (12, 0)); q = popk(t, .10); tagshape(c, 770 if k == 0 else 310, 560, 1.12 * q, head, word, .06 if k == 0 else -.06) if q else None; line(c, [(770 if k == 0 else 310, 380), (770 if k == 0 else 310, 100)], 5, BROWN) if q > .8 else None
def s_mutton(c, t, u, d): s_verdict(c, t, u, d, 0, 'MUTTON', sheephead, STRAW)
def s_venison(c, t, u, d): s_verdict(c, t, u, d, 1, 'VENISON', deerhead, SAGE)
def s_counter(c, t, u, d):
    shop(c, t); h = butcher(c, 700, 1560, 1180, look=(-.8, .3), mouth='o', brow=-.8, armL=(28, 60), armR=(40, 135)); counter(c); tray(c, 360, 1090, 1.05); popflag(c, t, .15, 360, 1000, '?', 1.5, size=150)
def s_bottles(c, t, u, d):
    tt = t + T('s_bottles'); sheet(c, WOOD, 'lines'); go = ease(clamp((tt - A(label_, 'experts') + .02) / .55)); c.save(); c.translate(1300 * go, 0); slab(c, 90, 820, 990, 1300, KRAFT, sh=1.4, sd=2)
    for i in range(5): k = popk(t, .10 * i); bottle(c, 190 + 175 * i, 1000 - 40 * (1 - k), 1.12 * k, i, .03 * (-1) ** i) if k else None
    slab(c, 70, 960, 1010, 1330, rgb('B98A50'), sh=1.0, sd=3); label(c, 'TO THE EXPERTS', 540, 1130, 118, CREAM, NAVY, -.02); c.restore()
    [line(c, [(80 + 90 * i, 1180 + 46 * i), (330 + 140 * i, 1180 + 46 * i)], 10, CREAM, .7) for i in range(3)] if go > .3 else None
def s_frog(c, t, u, d):
    shop(c, t); prof(c, 300, 1590, 1150, 0, look=(.6, .3), armR=(70, 40), armL=(14, 0)); counter(c); c.save(); c.translate(740, 1130); disc(c, 0, 20, 250, WHITE, 24, ry=44, sh=1); steak(c, 0, -34, 1.5, .1, 1); b = 12 * abs(math.sin(t * 6)); c.translate(0, -150 - b)
    [cut(c, [(a * 70, 40), (a * 150, 20), (a * 170, 74), (a * 90, 84)], FROG, sh=.6, sd=3) for a in (-1, 1)]; disc(c, 0, 20, 112, FROG, 16, ry=74, sh=.9); disc(c, 0, 40, 78, rgb('C9DB8C'), 14, ry=46, sh=.1); [(disc(c, a * 52, -52, 34, FROG, 11, sh=.4), dot(c, a * 52, -54, 22, WHITE), dot(c, a * 52 - 7, -52, 11, INKY)) for a in (-1, 1)]; line(c, [(-54, 12), (0, 0), (54, 12)], 8, rgb('33551F')); c.restore(); popflag(c, t, .08, 740, 860, ['FROG', 'SPAWN'], 1.2, rot=.03, skewer=60)
def s_plant(c, t, u, d):
    shop(c, t); h = prof(c, 780, 1590, 1150, 1, look=(-.6, .3), armL=(76, 20), armR=(14, 0)); counter(c); hx, hy = h[0]
    c.save(); c.translate(330, 1140); g = out_back(clamp(t / .5), 1.4); line(c, [(0, -170), (10 * math.sin(t * 3), -170 - 240 * max(.06, g))], 20, FROG); [cut(c, [(0, -240), (a * 90, -300), (a * 110, -240), (a * 40, -216)], FROG, sh=.5, sd=4) for a in (-1, 1)]; steak(c, 10 * math.sin(t * 3), -200 - 250 * max(.06, g), 1.15, .1 * math.sin(t * 3), 0); cut(c, [(-130, -180), (130, -180), (96, 10), (-96, 10)], RUST, sh=1, sd=2); box(c, 0, -180, 290, 46, shade(RUST, .1), sh=.6); c.restore()
    c.save(); c.translate(hx - 30, hy - 10); c.rotate(-.35); cut(c, [(-60, -60), (60, -60), (70, 60), (-70, 60)], BLUE, sh=.9, sd=5); strip(c, -60, 20, -150, -50, 22, BLUE, sh=.6); c.restore(); [line(c, [(hx - 190 - 14 * i, hy - 10 + ((t * 420 + 70 * i) % 170)), (hx - 193 - 14 * i, hy + 18 + ((t * 420 + 70 * i) % 170))], 7, SKY) for i in range(4)]; popflag(c, t, .08, 330, 560 + 40, 'A PLANT', 1.2, rot=-.04, skewer=-20)
def s_scope(c, t, u, d):
    """A microscope, and an eye that gets very big in it."""
    sheet(c, rgb('3A3550'), 'grid'); slab(c, -60, 1300, W + 60, H + 60, WOOD2, sh=1.1, sd=2, tex='lines'); c.save(); c.translate(540, 1300); BR = rgb('C98A1F'); cut(c, [(-210, 0), (210, 0), (150, -60), (-150, -60)], BR, sh=1.2, sd=3); c.new_path(); c.arc(-20, -330, 250, -.9, 1.35); c.set_source_rgb(*shade(BR, .15)); c.set_line_width(52); c.stroke(); strip(c, 150, -520, -70, -470, 54, shade(BR, .15), sh=.8); box(c, -10, -190, 330, 34, COAL, sh=1); steak(c, -10, -218, .7, .05, 1); c.save(); c.translate(0, -240); c.rotate(-.16); y = -20 + 16 * math.sin(t * 5); box(c, 0, -80 + y, 60, 100, GREY, sh=.7); box(c, 0, -300 + y, 120, 380, BR, sh=1.2); box(c, 0, -500 + y, 160, 60, COAL, sh=.8); c.restore(); c.restore()
    k = popk(t, .12, .3); r = 250 * k; x, y = 400, 470; disc(c, x, y, r + 26, BR, 26, sh=1.3); disc(c, x, y, r, WHITE, 26, sh=0); ex = x + 60 * math.sin(t * 2.4) * k; disc(c, ex, y + 10, r * .52, BLUE, 20, sh=0); disc(c, ex, y + 10, r * .27, INKY, 14, sh=0); dot(c, ex - r * .12, y - r * .1, r * .08, WHITE)
def dish(c, x, y, k, s=1.0, hot=True):
    """k: 0 lung, 1 muscle, 2 gristle."""
    c.save(); c.translate(x, y); c.scale(s, s); disc(c, 0, 0, 112, WHITE, 20, sh=1); disc(c, 0, 0, 94, rgb('DDEBE4'), 20, sh=0)
    if k == 0: [disc(c, a, b, 26, PINK, 9, sh=.2, sd=i) for i, (a, b) in enumerate(((-34, -22), (4, -38), (38, -12), (22, 28), (-20, 24), (0, -4)))]
    if k == 1: [strip(c, -52 + 6 * (i % 2), -44 + 22 * i, 54 - 6 * (i % 2), -40 + 22 * i, 17, (MEAT, MEAT2)[i % 2], sh=.2) for i in range(5)]
    if k == 2: cut(c, [(-52, -20), (-10, -50), (50, -26), (40, 30), (-12, 48), (-50, 22)], BONE, sh=.4, sd=3, smooth=True); [dot(c, a, b, 6, LILAC) for a, b in ((-20, -6), (6, -20), (18, 14), (-14, 22), (30, -6))]
    c.restore()
SEVEN = [(0, 235, 640), (0, 845, 640), (1, 235, 890), (1, 540, 890), (1, 845, 890), (2, 390, 1140), (2, 700, 1140)]
def s_samp(c, t, u, d):
    sheet(c, TEAL2, 'dots'); [dish(c, x, y, k, 1.12 * popk(t, .06 * i)) if popk(t, .06 * i) else None for i, (k, x, y) in enumerate(SEVEN)]; letters(c, '7', 540, 730, 280, MUST) if t > .3 else None; label(c, 'SAMPLES', 540, 360, 130, CREAM, NAVY, -.02)
def s_chart(c, t, u, d):
    """The chart on a butcher's wall. The animal gets put together from what fell, and it is no animal."""
    tt = t + T('s_chart'); sheet(c, TILE); slab(c, 80, 260, 1000, 1330, CREAM, sh=1.6, sd=2); a0, a1, a2 = A(seven, 'lung') - .15, A(seven, 'muscle') - .15, A(seven, 'gristle') - .15; c.save(); c.translate(540, 800 + 6 * math.sin(t * 3))
    body = [(-330, -60), (-290, -190), (-100, -230), (150, -220), (300, -180), (350, -60), (330, 90), (200, 160), (-200, 160), (-310, 90)]; line(c, body + [body[0]], 9, BROWN, .75, [26, 18]); [line(c, [(x, 150), (x - 8, 330), (x + 44, 330), (x + 40, 150)], 9, BROWN, .75, [26, 18]) for x in (-250, -120, 110, 230)]; line(c, [(330, -110), (430, -40), (420, 60)], 9, BROWN, .75, [26, 18]); line(c, [(-300, -170), (-370, -290), (-250, -340), (-170, -220)], 9, BROWN, .75, [26, 18]); ink(c, '?', -275, -236, 110, RED)
    for k_, (x, y) in ((popk(tt, a0), (-190, -50)), (popk(tt, a0 + .12), (-60, -50))): (disc(c, x, y, 62 * k_, PINK, 12, ry=94 * k_, sh=.9), [dot(c, x + p, y + q, 9, MEAT, .5) for p, q in ((-20, -20), (16, 10), (-10, 40), (12, -44))]) if k_ else None
    for i, (x, y) in enumerate(((70, -110), (200, -90), (140, 40))): k_ = popk(tt, a1 + .10 * i); (steak(c, x, y, .72 * k_, .2 * i, 2), None) if k_ else None
    for i, (x, y) in enumerate(((-150, 240), (150, 240))): k_ = popk(tt, a2 + .12 * i); cut(c, [(x - 30 * k_, y - 80 * k_), (x + 30 * k_, y - 80 * k_), (x + 24 * k_, y + 80 * k_), (x - 24 * k_, y + 80 * k_)], LILAC, sh=.9, sd=5) if k_ else None
    c.restore(); wd = 'TWO GRISTLE' if tt > a2 else 'THREE MUSCLE' if tt > a1 else 'TWO LUNG'; label(c, wd, 540, 370, 120, (LILAC if tt > a2 else MEAT if tt > a1 else PINK), CREAM if a1 < tt <= a2 else NAVY, -.015, sh=1)
def s_weather(c, t, u, d):
    """A forecast with something new in it."""
    sheet(c, BLUE, 'grid')
    for i, (y, w) in enumerate(((430, 'SUN'), (770, 'RAIN'), (1110, 'HAM'))):
        slab(c, 110, y - 145, 970, y + 145, CREAM, sh=1.2, sd=i); ink(c, w, 640, y + 58, 170, NAVY); x = 270
        if i == 0: disc(c, x, y, 74, MUST, 18, sh=.6); [strip(c, x + math.cos(j * .785 + t) * 88, y + math.sin(j * .785 + t) * 88, x + math.cos(j * .785 + t) * 118, y + math.sin(j * .785 + t) * 118, 16, MUST, sh=.3) for j in range(8)]
        if i == 1: [line(c, [(x - 60 + 40 * j, y + 40 + (t * 160 + 30 * j) % 60), (x - 66 + 40 * j, y + 66 + (t * 160 + 30 * j) % 60)], 10, BLUE) for j in range(4)]; cut(c, [(x - 110, y + 30), (x - 100, y - 30), (x - 40, y - 80), (x + 40, y - 74), (x + 104, y - 20), (x + 100, y + 30)], GREY, sh=.6, sd=4)
        if i == 2: ham(c, x, y, .8, .12 * math.sin(t * 5))
    k = clamp((t - .45) / .25); (strip(c, 130, 1240, lerp(130, 950, k), lerp(1240, 980, k), 34, RED, sh=.8), None) if k > 0 else None
def ham(c, x, y, s, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); strip(c, 50, -50, 130, -130, 34, BONE, sh=.6); [disc(c, 136 + a, -138 + b, 22, BONE, 9, sh=.4) for a, b in ((-8, -14), (16, 10))]; disc(c, -20, 20, 104, rgb('D98880'), 14, ry=92, rot=.6, sh=.9); disc(c, -44, 42, 62, MEAT, 13, ry=54, sh=.2); disc(c, -44, 42, 18, BONE, 9, sh=.2); c.restore()
def sausage(c, x, y, n, t, s=1.0): [disc(c, x + 16 * math.sin(i + t * 2) * s, y + 92 * s * i, 34 * s, (RUST, rgb('A8543C'))[i % 2], 12, ry=52 * s, sh=.7, sd=i) for i in range(n)]
def s_window(c, t, u, d):
    sheet(c, TEAL2); slab(c, 90, 330, 990, 1330, rgb('F7EBD0'), sh=.6, sd=3); strip(c, 90, 400, 990, 400, 20, GREY, sh=.8); sw = .05 * math.sin(t * 3)
    [(line(c, [(x, 400), (x, 470)], 9, GREY), sausage(c, x, 520, n, t + x)) for x, n in ((190, 5), (890, 5))]; [(line(c, [(x, 400), (x, 500)], 9, GREY), ham(c, x, 610, 1.05, sw + r_)) for x, r_ in ((400, -.6), (680, -.6))]; tray(c, 540, 1200, 1.25); popflag(c, t, .25, 540, 1130, ["TODAY'S", 'SPECIAL'], 1.05, size=84, skewer=50, col=RED); [strip(c, 100, y, 980, y + 6, 14, WHITE, sh=.5) for y in (1330,)]; slab(c, 60, 1330, 1020, 1400, WOOD, sh=1, sd=4); slab(c, 60, 230, 1020, 330, RED, sh=1, sd=5); ink(c, 'SKY & SONS, BUTCHERS', 540, 308, 78, CREAM)
def farmer(c, x, y, s, **f):
    f.setdefault('mouth', 'smile'); h = doll(c, x, y, s, skin=SKINS[0], coat=rgb('B5562F'), legs=BLUE, hair='rim', haircol=WHITE, beard=True, stripe='grid', **f); q = s / 1000; r = 1.18 * q; fy = y - 790 * q; [strip(c, x + a * 70 * q, y - 650 * q, x + a * 56 * q, y - 420 * q, 30 * q, BLUE, sh=.3) for a in (-1, 1)]; slab(c, x - 100 * q, y - 440 * q, x + 100 * q, y - 300 * q, BLUE, sh=.3, sd=3); cut(c, [(x - 190 * r, fy - 62 * r), (x - 84 * r, fy - 92 * r), (x - 70 * r, fy - 172 * r), (x + 70 * r, fy - 172 * r), (x + 84 * r, fy - 92 * r), (x + 190 * r, fy - 62 * r), (x, fy - 46 * r)], STRAW, sh=.9, sd=4, tex='lines'); box(c, x, fy - 100 * r, 160 * r, 22 * r, RED, sh=.2); return h
def s_farmer(c, t, u, d):
    sheet(c, STRAW, 'dots'); ridge(c, 930, GRASS2, 30, 460, 2, sd=5); slab(c, 640, 560, 980, 960, BARN, sh=1, sd=2, tex='lines'); cut(c, [(600, 570), (690, 440), (930, 440), (1020, 570)], COAL, sh=.9, sd=3); ridge(c, 1010, GRASS, 14, 520, 2, sd=6, tex='dots'); h = farmer(c, 430, 1600, 1150, look=(.5, .1), blink=(t % 1.6) > 1.45, armR=(62, 74), armL=(30, 40), lean=.02 * math.sin(t * 3)); line(c, [(h[1][0], h[1][1] - 10), (h[1][0] + 10, h[1][1] - 130)], 9, FROG); fence_(c, 1500, -60, W + 80, 1.35); label(c, 'OHIO', 800, 330, 120, CREAM, NAVY, .04, sh=1.1)
def s_dont(c, t, u, d):
    """The question on the label changes."""
    tt = t + T('s_dont'); a = A(who, 'ask', 1); sheet(c, TEAL2, 'dots'); steak(c, 540, 1270, 3.0, .05, 0); w = tt > a - .05; k = popk(tt, a - .05); flag(c, 540, 1190, 'WHAT?' if not w else 'WHO?', 1.75 * (1 if not w else max(.4, min(1.08, k))), size=170, skewer=170, col=NAVY if not w else RED, rot=.03 * math.sin(t * 4)); q = clamp((tt - A(who, 'was') - .05) / .2)
    if not w and q > 0: strip(c, 260, 830, lerp(260, 830, q), lerp(830, 640, q), 30, RED, sh=.6)
def branch(c, y): strip(c, -60, y + 10, W + 60, y - 14, 54, WOOD2, 40, sh=1.1); strip(c, 120, y, 40, y - 220, 26, WOOD2, 12, sh=.7); strip(c, 960, y - 10, 1060, y - 260, 26, WOOD2, 12, sh=.7)
def s_vult(c, t, u, d):
    tt = t + T('s_vult'); sheet(c, rgb('F2C48D'), 'dots'); disc(c, 540, 620, 330, rgb('FBE3B5'), 26, sh=.4); branch(c, 1230)
    for i, (x, s) in enumerate(((225, 1.12), (540, 1.42), (860, 1.12))): vulture(c, x, 1215, s, look=0 if t > .8 else (1, 0, -1)[i] * (1 if t > .3 else -1), napkin=True, hop=16 * max(0, math.sin(t * 9 - i)) * (t < .5))
def s_fright(c, t, u, d):
    """Boo. Then lunch comes back up."""
    tt = t + T('s_fright'); a = A(sick, 'throws') - .05; b = tt - a; g = clamp(b / .1); sheet(c, rgb('F2C48D') if b < 0 else MUST, 'dots'); branch(c, 1230); vulture(c, 340, 1215, 1.75, look=1, mood='gasp' if b < 0 else 'open', wings=.10 if b < 0 else .55 + .1 * math.sin(t * 22), hop=0 if b < 0 else 40, lean=.02 * math.sin(t * 40) if b < 0 else .10); k = popk(t, .08); label(c, 'BOO!', 770, 460, 190 * k, RED, CREAM, .07, sh=1.3) if k and b < 0 else None
    if b > 0: [(lambda z: steak(c, 420 + 620 * z, 560 - 520 * z + 1500 * z * z, .85, z * 7 + i, i))(b - .13 * i) for i in range(7) if 0 < b - .13 * i < 1.2]
def s_said(c, t, u, d):
    """Two who know about vultures."""
    farm(c, t, 1010, house=False, fence=False); [flyer(c, 540 + 260 * math.cos(t * .9 + i * 2.1), 480 + 110 * math.sin(t * .9 + i * 2.1), .42, t, i, False, math.sin(t * .9 + i * 2.1) > 0) for i in range(3)]; fence_(c, 1180, -60, W + 80, 1.2); g = int(t * 6) % 2; doll(c, 320, 1520, 960, skin=SKINS[2], coat=BLUE, legs=COAL, hair='short', haircol=COAL, hat='flat', hatcol=WOOD2, look=(.6, -.5), mouth='talk' if g else 'flat', armR=(120, 40), armL=(14, 0)); doll(c, 790, 1520, 900, skin=SKINS[0], coat=RUST, legs=BROWN, hair='bun', haircol=GREY, look=(-.5, -.7), mouth='smile', armL=(20, 100), armR=(14, 0), blink=.5 < t < .62)
def s_join(c, t, u, d):
    """They fly in a row, and it goes down the line."""
    tt = t + T('s_join'); a = A(sick, 'starts') - .05; b = A(sick, 'others') - .1; sheet(c, SKY, 'dots'); [cloud(c, (x - t * 60) % 1500 - 200, y, s) for x, y, s in ((300, 1240, .9), (1000, 1120, .7), (1350, 330, .6))]; P = ((800, 420), (330, 560), (790, 790), (300, 930), (760, 1130))
    for i, (x, y) in enumerate(P):
        s0 = a if i == 0 else b + .11 * (i - 1); z = tt - s0; x += 30 * math.sin(t * 1.3 + i)
        if z > 0: [(lambda q: steak(c, x + 190 * .9 + 30 * q, y + 20 + 1500 * q * q + 90 * q, .52, q * 6 + j, j))(z - .16 * j) for j in range(9) if 0 < z - .16 * j < 1]
        flyer(c, x, y + 14 * math.sin(t * 2.4 + i * 2), .86, t, i * 2, z > 0)
def s_empty(c, t, u, d):
    farm(c, t, 1260, fence=False, sun=False); x = 540 + 260 * math.sin(t * 1.6); h = crouch(c, 540, 1560, 900, ((14, 0), (70 + 30 * math.sin(t * 1.6), 130)), look=(math.sin(t * 1.6), -1), mouth='flat', brow=-.4); label(c, 'BIRDS SEEN: 0', 540, 380, 142, CREAM, NAVY, -.02, sh=1.3) if t > .55 else None
def s_theory(c, t, u, d):
    tt = t + T('s_theory'); shop(c, t); butcher(c, 800, 1560, 1100, look=(-.8, .1), mouth='flat', armL=(50, 105), armR=(14, 0)); counter(c); hourglass(c, 930, 1000, .62, .2 + .6 * u, sand=MEAT); tray(c, 350, 1090, 1.0); flag(c, 350, 1000, 'VULTURES', 1.12, size=110, skewer=120, rot=-.02); k = popk(tt, A(proof, 'theory') - .10)
    if k: label(c, 'MAYBE', 400, 640, 100 * k, RED, CREAM, -.16, sh=1.2)
def s_jar(c, t, u, d):
    """The piece in the jar. Kept, with a label."""
    sheet(c, rgb('4B3A4E')); cut(c, [(420, 100), (660, 100), (980, 1240), (100, 1240)], rgb('6D586E'), sh=0, edge=0, sd=2); slab(c, -60, 1230, W + 60, 1310, WOOD, sh=1.4, sd=3); slab(c, -60, 1310, W + 60, H + 60, rgb('38293B'), sh=.3, sd=4); c.save(); c.translate(540, 1232); s = 2.5; c.scale(s, s); cut(c, [(-100, 0), (-104, -210), (-60, -250), (-60, -286), (60, -286), (60, -250), (104, -210), (100, 0)], rgb('D6E8E2'), sh=.8, sd=2); cut(c, [(-92, -8), (-95, -180), (95, -180), (92, -8)], rgb('EFE2A6'), sh=0, sd=3); y = -100 + 5 * math.sin(t * 2); cut(c, [(-52, y - 14), (-10, y - 46), (48, y - 26), (56, y + 18), (6, y + 40), (-44, y + 26)], rgb('F5EBDC'), sh=.5, sd=6, smooth=True); [line(c, [(a, y + b), (a + 22, y + b + 6)], 4, FAT) for a, b in ((-30, -8), (4, 10), (10, -16))]; box(c, 0, -306, 104, 50, WOOD, sh=.6); line(c, [(-78, -200), (-78, -50)], 9, WHITE, .75); slab(c, -72, -62, 72, -16, CREAM, sh=.4, sd=5); ink(c, 'OLYMPIA SPRINGS', 0, -32, 22, NAVY); c.restore()
def s_uni(c, t, u, d):
    """The same jar, seen by people who came for it."""
    sheet(c, rgb('D9C6A5'), 'lines'); slab(c, 400, 700, 680, 1300, WHITE, sh=1.2, sd=2); slab(c, 370, 690, 710, 730, CREAM, sh=.7, sd=3); bottle(c, 540, 692, 1.35, 0, old=True); label(c, 'PLEASE DO NOT TASTE', 540, 330, 104, CREAM, RED, -.015, sh=1.2); slab(c, -60, 1290, W + 60, H + 60, WOOD, sh=1, sd=4, tex='lines')
    doll(c, 215, 1560, 920, skin=SKINS[3], coat=MUST, legs=BLUE, hair='curls', haircol=INKY, look=(.9, .1), mouth='o', armR=(30, 60), armL=(20, 100)); doll(c, 870, 1560, 960, skin=SKINS[4], coat=TEAL, legs=COAL, hair='long', haircol=rgb('B5672E'), look=(-.9, .1), mouth='frown', brow=-.6, armL=(40, 100), armR=(14, 0))
def s_gents(c, t, u, d):
    tt = t + T('s_gents'); q = clamp((tt - A(end, 'farmer') + .2) / 1.5); sheet(c, SKY2, 'dots'); ridge(c, 980, GRASS2, 26, 460, 2, sd=5); flyer(c, lerp(-260, 1340, q), 470 + 30 * math.sin(t * 3), .95, t, 0, False); lk = lerp(-1, 1, q); [gent(c, x, 1660, 1060, i, look=(lk if q > .02 else (.5, -.5)[i], -.9 if .02 < q < .98 else 0), mouth='smile' if q < .3 else 'flat' if q < .9 else 'o', brow=0 if q < .3 else -.7, armR=(30, 40 + 12 * math.sin(t * 5)), armL=(30, 40)) for i, x in enumerate((290, 790))]; table(c, 1290); [(disc(c, x, 1320, 150, WHITE, 22, ry=34, sh=.8), [dot(c, x - 40 + 40 * j, 1318, 6, MEAT) for j in range(3)]) for x in (290, 790)]
def s_notmut(c, t, u, d):
    tt = t + T('s_notmut'); sheet(c, STRAW, 'dots')
    for x, w, h_, a, r_ in ((300, 'MUTTON', sheephead, A(end, 'mutton'), -.04), (780, 'VENISON', deerhead, A(end, 'venison'), .04)):
        z = max(0, tt - a - .16); line(c, [(x, 560), (x, 100)], 5, BROWN) if z == 0 else line(c, [(x, 330 + 8 * math.sin(t * 20)), (x, 100)], 5, BROWN); tagshape(c, x + 40 * z * (1 if r_ > 0 else -1), 760 + 1900 * z * z, 1.18, h_, w, r_ + z * 1.6 * (1 if r_ > 0 else -1) + .02 * math.sin(t * 5))
def s_seconds(c, t, u, d):
    """The one who had the first helping sits between them."""
    tt = t + T('s_seconds'); a = A(end, 'seconds') - .08; k = popk(tt, a); up = out_back(clamp(t / .28), 1.3); sheet(c, SKY2, 'dots'); ridge(c, 980, GRASS2, 26, 460, 2, sd=5); g = tt > a + .05; [gent(c, x, 1660, 980, i, look=((.9, 0), (-.9, 0))[i], mouth='gasp' if g else 'smile', brow=-1 if g else 0, armR=(14, 0), armL=(14, 0)) for i, x in enumerate((215, 865))]; vulture(c, 540, lerp(1900, 1500, up), 1.75, look=0 if g else math.sin(t * 4), napkin=True, mood='flat'); table(c, 1290); [(disc(c, x, 1320, 130, WHITE, 22, ry=30, sh=.8)) for x in (215, 865)]; disc(c, 540, 1322, 150, WHITE, 22, ry=34, sh=.8); steak(c, 540, 1306, .9, .1, 0)
    if k: flag(c, 540, 700, 'SECONDS', 1.25 * k, size=130, skewer=-10, col=RED, rot=-.03) if False else label(c, 'SECONDS', 540, 370, 190 * k, CREAM, RED, -.03, sh=1.4)
SHOTS = [(0, s_rain), (A(hook, 'on') - .08, s_cow), (A(hook, 'raw') - .08, s_raw), (A(hook, 'clear') - .20, s_sky), (yard.t0 - .06, s_soap), (A(yard, 'starts') - .08, s_down), (A(yard, 'it', 1) - .08, s_strip), (taste.t0 - .06, s_neigh), (A(taste, 'and') - .08, s_two), (A(taste, 'mutton') - .08, s_mutton), (A(taste, 'or') - .08, s_venison),
         (label_.t0 - .06, s_counter), (A(label_, 'bits') - .08, s_bottles), (A(label_, 'frog') - .08, s_frog), (A(label_, 'a') - .08, s_plant), (seven.t0 - .06, s_scope), (A(seven, 'seven') - .08, s_samp), (A(seven, 'two') - .08, s_chart), (A(seven, "that's") - .08, s_weather), (A(seven, "that's", 1) - .08, s_window),
         (who.t0 - .06, s_farmer), (A(who, "don't") - .08, s_dont), (A(who, 'vultures') - .10, s_vult), (sick.t0 - .06, s_fright), (A(sick, 'and') - .08, s_said), (A(sick, 'when') - .08, s_join), (proof.t0 - .06, s_empty), (A(proof, 'so') - .08, s_theory), (A(proof, 'but') - .08, s_jar), (A(proof, 'at') - .08, s_uni), (end.t0 - .06, s_gents), (A(end, "didn't") - .08, s_notmut), (A(end, 'they') - .12, s_seconds)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_soap=(1, 0), s_strip=(0, -1), s_neigh=(-1, 0), s_counter=(1, 0), s_plant=(1, 0), s_scope=(0, 1), s_farmer=(-1, 0), s_empty=(1, 0), s_jar=(-1, 0), s_gents=(0, 1)), frame=dict(col=TEAL, inner=CREAM, kind='awning', w=30))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.7]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd7.jpg', 8 if len(ids) * len(w) > 8 else 4, .24 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
