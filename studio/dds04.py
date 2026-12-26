"""Dusty Disasters DS04: the bomb of Mars Bluff, 1958, on two floors at once. A plank runs across the picture: above it the bomber, below it the yard. At 4:19 something comes through the plank.
python3 dds04.py sheet | render out.mp4 [t0 t1] | info"""
import sys
from dd_kit import *
G = .06
PLAN = [('hook', 0, G), ('up1', G, G), ('dn1', G, .10), ('up2', G, G), ('dn2', G, .10), ('up3', G, .16), ('fall', G, .55), ('boom', G, .95), ('after', G, .12), ('hens', G, .14), ('end', G, .75)]
L, TOTAL = timeline('dds04', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, up1, dn1, up2, dn2, up3, fall, boom, after, hens, end = [L[k] for k, _, _ in PLAN]
SKY, SKY2, HAY, PINE, CLAY, CLAY2, PIT = rgb('8FBCD6'), rgb('B9D7E0'), rgb('D9B65C'), rgb('3F6B50'), rgb('B5613C'), rgb('8C452B'), rgb('4A2418'); GRASS, SILVER, OLIVE, BOMB, RED, TEAL, WOOD, STEEL, BLACK, BRICK = rgb('8FA35A'), rgb('C3CBD0'), rgb('6F7448'), rgb('4C6A5C'), rgb('D8432B'), rgb('2E6E72'), rgb('9A6A3C'), rgb('98A2AA'), rgb('22242C'), rgb('B24A35')
# ---------- things ----------
def bomber(c, x, y, s, rot=0, doors=0):
    """A swept-wing jet from the side, flying to the right."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(30, -20), (110, -20), (-60, -150), (-110, -150)], shade(SILVER, .22), sh=.5); cut(c, [(-250, -18), (-196, -26), (-262, -150), (-318, -150)], TEAL, sh=.6)
    if doors: [strip(c, a, 24, a + b, 74, 12, shade(SILVER, .3), sh=.3) for a, b in ((-34, -12), (62, 12))]; box(c, 14, 26, 96, 16, BLACK, sh=0)
    cut(c, [(-330, -16), (-250, -34), (170, -38), (250, -26), (300, 0), (262, 20), (170, 30), (-180, 28), (-320, 4)], SILVER, sh=.9); cut(c, [(196, -36), (224, -56), (262, -48), (276, -18)], NAVY, sh=.3); line(c, [(-300, -4), (270, -2)], 5, TEAL); [disc(c, a, -14, 8, NAVY, 8, sh=0) for a in (120, 150)]
    for a, b in ((-20, 62), (-96, 104)): disc(c, a, b, 52, shade(SILVER, .12), 14, ry=17, sh=.6); disc(c, a + 46, b, 9, NAVY, 8, ry=14, sh=0)
    cut(c, [(70, 6), (-10, 8), (-170, 128), (-120, 130)], shade(SILVER, .10), sh=.9); c.restore()
def bomb(c, x, y, s, rot=0, inside=0, fill=0, star=True, sh=1.0):
    """Fat, with fins. The nose points to the right."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for k in (-1, 1): cut(c, [(-120, k * 30), (-200, k * 92), (-232, k * 92), (-220, k * 14)], shade(BOMB, .25), sh=.6 * sh)
    cut(c, [(-226, -22), (-120, -62), (-30, -88), (70, -88), (150, -60), (192, -18), (192, 18), (150, 60), (70, 88), (-30, 88), (-120, 62), (-226, 22)], BOMB, sh=sh); cut(c, [(-60, -80), (-34, -87), (-34, 87), (-60, 80)], MUST, sh=0, edge=0); box(c, -200, 0, 60, 14, shade(BOMB, .3), sh=.2)
    if inside:
        cut(c, [(-20, -70), (66, -70), (134, -46), (166, 0), (134, 46), (66, 70), (-20, 70)], BLACK, sh=0)
        for i in range(8):
            a = i * math.pi / 4; k = clamp(fill * 3 - i * .22)
            if k > 0: box(c, 62 + math.cos(a) * 52, math.sin(a) * 52, 42 * out_back(k, 2), 20 * out_back(k, 2), RED, a + math.pi / 2, sh=.4)
        c.set_dash([10, 8]); c.new_path(); c.arc(62, 0, 25, 0, 7); c.set_source_rgb(*CREAM); c.set_line_width(4); c.stroke(); c.set_dash([])
    elif star: disc(c, 50, 0, 44, NAVY, 16, sh=.2); cut(c, [(50 + math.cos(-math.pi / 2 + i * math.pi / 5) * (38 if i % 2 == 0 else 16), math.sin(-math.pi / 2 + i * math.pi / 5) * (38 if i % 2 == 0 else 16)) for i in range(10)], WHITE, sh=.1, jit=0, edge=0)
    c.restore()
def house(c, x, y, s, wreck=0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(3)
    if wreck: c.rotate(.03)
    box(c, 0, -100, 380, 200, CREAM, sh=1, tex='lines'); [box(c, a, -112, 62, 76, BLACK if wreck else rgb('A9CFCB'), sh=.2) for a in (-120, 120)]; [box(c, a + b, -112, 18, 80, TEAL, (.5 if wreck and (a + b) % 3 else 0), sh=.3) for a in (-120, 120) for b in (-42, 42)]; box(c, 0, -76, 74, 150, BRICK, .25 if wreck else 0, sh=.4); box(c, 110, -300, 44, 90, BRICK, .2 if wreck else 0, sh=.5)
    if wreck: cut(c, [(-230, -196), (-150, -300), (-60, -290), (-20, -206), (30, -250), (80, -190), (150, -262), (226, -190), (180, -170), (-190, -174)], shade(CLAY2, .1), sh=.9); [strip(c, a, b, a + q, b - 90, 14, WOOD, sh=.5) for a, b, q in ((-60, -200, 30), (0, -210, -20), (60, -190, 40))]; [box(c, r.uniform(-300, 300), r.uniform(-10, 40), r.uniform(40, 100), 16, r.choice([WOOD, CREAM, CLAY2]), r.uniform(-.6, .6), sh=.5) for _ in range(12)]
    else: cut(c, [(-230, -196), (-150, -310), (150, -310), (230, -196)], shade(CLAY2, .1), sh=1, tex='lines')
    c.restore()
def playhouse(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); [strip(c, a, 0, a, -190, 16, WOOD, sh=.5) for a in (-120, 120)]; box(c, 0, -96, 240, 190, rgb('E7B8A8'), sh=.6, tex='lines'); box(c, 0, -80, 90, 160, PIT, sh=0); box(c, -84, -110, 44, 48, rgb('A9CFCB'), sh=.2); box(c, 84, -110, 44, 48, rgb('A9CFCB'), sh=.2); cut(c, [(-156, -182), (-140, -232), (150, -258), (160, -204)], STEEL, sh=.9, tex='lines'); c.restore()
KIDS = [dict(skin=SKINS[4], coat=RED, hair='long', haircol=rgb('B5803E')), dict(skin=SKINS[0], coat=TEAL, hair='bun', haircol=BROWN), dict(skin=SKINS[4], coat=MUST, hair='long', haircol=rgb('6E3B22'))]
def kid(c, k, x, y, s, walk=0, **f): q = dict(KIDS[k]); q.update(f); q.setdefault('mouth', 'smile'); r = doll(c, x, y, s, legs=SKINS[0], walk=walk, **q); w = s / 1000; cut(c, [(x - 120 * w, y - 420 * w), (x + 120 * w, y - 420 * w), (x + 190 * w, y - 190 * w), (x - 190 * w, y - 190 * w)], q['coat'], sh=.5); return r
def hen(c, x, y, s, flip=False, peck=0, col=WHITE, look=0, alarm=0):
    c.save(); c.translate(x, y); c.scale((-1 if flip else 1) * s, s); [strip(c, a, -34, a + 4, 0, 7, HAY, sh=.3) for a in (-12, 14)]; cut(c, [(-86, -112), (-60, -60), (-30, -30), (30, -30), (62, -66), (56, -104), (20, -92), (-30, -88), (-60, -116)], col, sh=.7); cut(c, [(-30, -78), (24, -78), (10, -46), (-24, -50)], shade(col, .12), sh=.4)
    c.save(); c.translate(48, -92); c.rotate(peck * 1.5); cut(c, [(-20, 10), (-8, -44), (26, -44), (24, 14)], col, sh=.4); disc(c, 12, -52, 27, col, 11, sh=.4); [disc(c, -2 + 13 * i, -80 + 3 * abs(i - 1), 10, RED, 7, sh=.2) for i in range(3)]; cut(c, [(34, -60), (62, -48), (34, -42)], HAY, sh=.3); disc(c, 32, -32, 9, RED, 7, ry=13, sh=.2); (dot(c, 18, -56, 9, WHITE), dot(c, 19, -56, 4, INKY)) if alarm else dot(c, 18, -56, 5, INKY); c.restore(); c.restore()
def flyer(c, x, y, s, k=0, **f):
    f.setdefault('coat', OLIVE); r = doll(c, x, y, s, skin=SKINS[(0, 1, 4)[k]], legs=OLIVE, shirt=CREAM, hat='cap', hatcol=shade(OLIVE, .25), hair='short', haircol=BROWN, **f); return r
def clock(c, x, y, r, m):
    """m: minutes after four o'clock."""
    disc(c, x, y, r, BROWN, 24, sh=1.1); disc(c, x, y, r * .86, CREAM, 22, sh=0); [dot(c, x + math.cos(i * math.pi / 6) * r * .70, y + math.sin(i * math.pi / 6) * r * .70, r * .045, INKY) for i in range(12)]
    a = (4 + m / 60) * math.pi / 6 - math.pi / 2; line(c, [(x, y), (x + math.cos(a) * r * .44, y + math.sin(a) * r * .44)], r * .12, INKY); a = m * math.pi / 30 - math.pi / 2; line(c, [(x, y), (x + math.cos(a) * r * .68, y + math.sin(a) * r * .68)], r * .08, RED); dot(c, x, y, r * .08, INKY)
def two(c, y, up, dn, m, cx=930):
    """Two floors with a plank between them, and one clock for both."""
    c.save(); c.rectangle(0, 0, W, y); c.clip(); up(y); c.restore(); c.save(); c.rectangle(0, y, W, H - y); c.clip(); dn(y); c.restore(); slab(c, -60, y - 20, W + 60, y + 20, WOOD, sh=1.6, sd=3); slab(c, -60, y - 20, W + 60, y - 10, shade(WOOD, -.25), sh=0, sd=3, edge=0); clock(c, cx, y, 78, m)
def air(c, y, t, v=300, n=1): sheet(c, SKY, 'dots'); [cloud(c, (x - t * v * k) % 1500 - 200, yy, s, shade(SKY2, -.4)) for x, yy, s, k in ((200, y - 90, .9, 1), (900, y * .42 + 60, .7, .7), (1300, y - 200, .8, .85), (620, 250, .5, .5))]
def farm(c, y0, t=0, g=1230, trees=1): sheet(c, SKY2, 'dots'); ridge(c, g - 150, shade(PINE, .05), 30, 260, 1, sd=4); [tree(c, a, g - 60 + b, q, PINE, kind=1) for a, b, q in ((90, 0, 1.3), (230, -20, 1.0), (980, 0, 1.35), (850, -20, 1.0))[:4 * trees]]; ridge(c, g - 40, GRASS, 8, 600, 2, sd=6, sh=.7)
def bay(c, y=H, t=0, lamp=None):
    """Inside the bomb bay: ribs and pipes."""
    sheet(c, rgb('4B5560'), 'grid'); [slab(c, x, -60, x + 46, y + 60, rgb('66727D'), sh=.8, sd=x) for x in (70, 330, 700, 960)]; [strip(c, -40, yy, W + 40, yy + 10, 22, k, sh=.6) for yy, k in ((300, RED), (352, HAY))]
def beam(c, x, y, a, l=700): c.new_path(); c.move_to(x, y); c.line_to(x + math.cos(a - .2) * l, y + math.sin(a - .2) * l); c.line_to(x + math.cos(a + .2) * l, y + math.sin(a + .2) * l); c.close_path(); c.set_source_rgba(*rgb('FFF0B0'), .45); c.fill()
def handle(c, x, y, s, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); strip(c, 0, -110, 0, -30, 18, STEEL, sh=.5); c.new_path(); c.arc(0, 14, 44, 0, 7); c.set_line_width(24); c.set_source_rgba(.1, .05, .03, .3); c.save(); c.translate(6, 9); c.restore(); c.stroke(); c.new_path(); c.arc(0, 10, 44, 0, 7); c.set_source_rgb(*RED); c.set_line_width(22); c.stroke(); c.restore()
def crater(c, x, y, w, h=300):
    cut(c, [(x - w / 2 - 70, y + 14), (x - w / 2, y - 34), (x - w * .3, y - 6), (x + w * .3, y - 8), (x + w / 2, y - 36), (x + w / 2 + 70, y + 14), (x + w * .34, y + h * .6), (x + w * .12, y + h), (x - w * .12, y + h), (x - w * .34, y + h * .6)], CLAY, sh=1, tex='dots'); cut(c, [(x - w * .42, y + 8), (x + w * .42, y + 6), (x + w * .28, y + h * .55), (x + w * .09, y + h * .86), (x - w * .09, y + h * .86), (x - w * .28, y + h * .55)], CLAY2, sh=0); cut(c, [(x - w * .30, y + 10), (x + w * .30, y + 8), (x + w * .16, y + h * .5), (x, y + h * .74), (x - w * .16, y + h * .5)], PIT, sh=0)
def feather(c, x, y, s, rot): c.save(); c.translate(x, y); c.rotate(rot); cut(c, [(-50 * s, 0), (-20 * s, -16 * s), (36 * s, -10 * s), (56 * s, 0), (36 * s, 10 * s), (-20 * s, 14 * s)], WHITE, sh=.6); line(c, [(-66 * s, 0), (44 * s, 0)], 3, STEEL); c.restore()
FAM = [dict(skin=SKINS[0], coat=rgb('5C6E86'), hair='side', haircol=BROWN), dict(skin=SKINS[4], coat=rgb('B98A9A'), hair='bun', haircol=BROWN), dict(skin=SKINS[4], coat=rgb('7E8B5A'), hair='short', haircol=rgb('B5803E'))]
def family(c, y, t, s=1.0, look=None, ouch=True, x0=540, **f):
    """Two grown-ups and a boy, and the three girls. Dusty, some with a bandage."""
    for i, (dx, h) in enumerate(((-370, 640), (-190, 600), (-20, 430))): q = dict(FAM[i]); q.update(f); x = x0 + dx * s; doll(c, x, y, h * s, legs=BROWN, look=look or (0, .1), mouth=f.get('mouth', 'flat'), brow=-.8, blink=(t + i * .6) % 2.1 < .12, **{k: v for k, v in q.items() if k != 'mouth'}); (box(c, x + 10 * s, y - h * s * .85, 60 * s, 20 * s, WHITE, -.3, sh=.2) if ouch and i == 1 else None)
    for k, dx in enumerate((130, 260, 390)): h = (380, 440, 460)[k]; x = x0 + dx * s; kid(c, k, x, y, h * s, look=look or (0, .1), brow=-.8, mouth='flat', blink=(t + k * .7) % 2.3 < .12); (box(c, x, y - h * s * .87, 66 * s, 20 * s, WHITE, .1, sh=.2) if ouch and k == 2 else None)
# ---------- the shots ----------
def s_fall(c, t, u, d):
    farm(c, 0, t, 1300); house(c, 370, 1310, 1.05); [hen(c, x, 1390, .62, f, 0, look=1, alarm=1) for x, f in ((690, 0), (820, 1), (950, 0))]; y = lerp(560, 760, u); [line(c, [(690 + a, y - 330 - 60 * (i % 2)), (690 + a, y - 560 - 40 * (i % 2) - 60 * math.sin(t * 20 + i) ** 2)], 8, WHITE, .8) for i, a in enumerate((-80, 0, 80))]; bomb(c, 690, y, 1.35, math.pi / 2 + .05 * math.sin(t * 5)); letters(c, '1958', 270, 480, 210, RED, rot=-.04)
def s_state(c, t, u, d):
    sheet(c, SKY, 'grid'); z = 1 + .06 * u; c.save(); c.translate(540, 830); c.scale(z, z); cut(c, [(-420, -160), (-300, -270), (-150, -300), (-90, -270), (60, -280), (170, -200), (400, -70), (330, 40), (250, 150), (120, 240), (40, 400), (-40, 330), (-130, 180), (-260, 40)], HAY, sh=1.5, tex='dots'); [tree(c, a, b, .7, PINE, kind=1) for a, b in ((-250, -120), (-120, -60), (0, 120), (-60, -170))]; k = out_back(clamp(t / .3), 2); disc(c, 170, -40, 40 * k, RED, 14, sh=.9); disc(c, 170, -40, 16 * k, CREAM, 9, sh=0); label(c, 'MARS BLUFF', 60, 60, 88, CREAM, RED, -.03, sh=1.2); c.restore(); label(c, 'SOUTH CAROLINA', 540, 400, 112, CREAM, NAVY, .015, sh=1.2)
def s_ours(c, t, u, d): air(c, H, -t, 0); [line(c, [(x, (y - t * 2600) % 2100 - 100), (x, (y - t * 2600) % 2100 + 60)], 9, WHITE, .7) for x, y in ((100, 0), (240, 900), (860, 400), (990, 1300), (70, 1500), (960, 700))]; k = ease(clamp(t / .5)); bomb(c, 540 + 8 * math.sin(t * 13), 860, 2.35 + .1 * u, lerp(1.0, .12, k)); (label(c, 'U.S. AIR FORCE', 540, 420, 130, RED, CREAM, -.04, sh=1.4) if t > .32 else None)
def s_up1(c, t, u, d):
    y = 1010; m = -7 + 2 * u
    two(c, y, lambda y: (air(c, y, t), bomber(c, 520 + 20 * math.sin(t * 1.4), 640 + 12 * math.sin(t * 2.2), 1.35, -.03)), lambda y: (farm(c, y, t, 1330), house(c, 330, 1345, .62), playhouse(c, 860, 1330, .5), hen(c, 560, 1380, .4, 0, max(0, math.sin(t * 5)))), m); label(c, 'UPSTAIRS', 330, 300, 110, CREAM, TEAL, -.03, sh=1.2)
    if t + T('s_up1') > up1.at(4) - .06: label(c, 'NEARLY 3 MILES UP', 590, 880, 74, MUST, BROWN, .015, sh=1)
def s_core(c, t, u, d):
    tt = t + T('s_core'); sheet(c, TEAL, 'grid'); bomb(c, 540, 800, 2.1 + .06 * u, 0, 1, clamp((tt - up1.at(21) + .1) / .6)); (label(c, 'CORE: NOT ON BOARD', 540, 400, 96, CREAM, NAVY, -.02, sh=1.2) if tt > up1.at(17) - .1 else None); (label(c, 'EXPLOSIVES: ON BOARD', 540, 1210, 96, RED, CREAM, .015, sh=1.2) if tt > up1.at(22) - .1 else None)
def yard_play(c, y, t, bored=False, g=1310):
    farm(c, y, t, g); [tree(c, a, g + 10, q, shade(PINE, .1), kind=1) for a, q in ((60, 2.3), (1010, 2.5), (300, 1.7))]; playhouse(c, 600, g, 1.75)
    for k, x in enumerate((250, 540, 850)): kid(c, k, x, g + 40, (360, 400, 420)[k], look=(0, -.6) if bored else ((1, .2), (0, .3), (-1, .2))[k], mouth='flat' if bored else ('grin' if int(t * 5 + k) % 3 else 'smile'), armL=(20, 14) if bored else (50 + 30 * math.sin(t * 5 + k), 60), armR=(20, 14) if bored else (50 + 30 * math.sin(t * 5 + k + 1), 60), blink=bored and int(t * 3 + k) % 3 == 0)
def s_play(c, t, u, d): two(c, 560, lambda y: (air(c, y, t), bomber(c, 430, 380, .72, -.03)), lambda y: yard_play(c, y, t), -3); label(c, 'DOWNSTAIRS', 330, 690, 100, CREAM, RED, -.03, sh=1.2)
def s_pin(c, t, u, d):
    """The shackle, the bomb and the pin that should lock them."""
    tt = t + T('s_pin'); bay(c); bomb(c, 540, 1190, 1.7, 0); box(c, 540, 640, 380, 300, STEEL, sh=1.2); [strip(c, a, 700, a, 1020, 60, shade(STEEL, .2), sh=.8) for a in (440, 640)]; box(c, 540, 1010, 290, 54, shade(STEEL, .3), sh=.7); disc(c, 540, 640, 62, BLACK, 16, sh=0); no = tt > up2.at(11) - .1; x = 150 + (70 * abs(math.sin(t * 9)) if no else 40 * ease(u)); strip(c, x - 90, 640, x + 160, 640, 74, MUST, sh=1); disc(c, x - 100, 640, 66, MUST, 14, sh=.9); disc(c, x - 100, 640, 28, BLACK, 10, sh=0); (label(c, 'THE PIN', 270, 480, 100, CREAM, NAVY, -.03, sh=1.2) if tt > up2.at(3) - .1 else None); (label(c, 'WON’T GO IN', 700, 330, 110, RED, CREAM, .02, sh=1.2) if no else None)
def s_crawl(c, t, u, d):
    two(c, 1120, lambda y: (bay(c, y), bomb(c, 640, 860, 1.45, 0), flyer(c, lerp(40, 250, ease(u)), 1110, 720, look=(1, 0), brow=-.6, armR=(80 + 10 * math.sin(t * 8), 20), armL=(20 + 10 * math.sin(t * 8), 30), walk=.4 * math.sin(t * 8), mouth='flat')), lambda y: (farm(c, y, t, 1370), playhouse(c, 330, 1370, .55), house(c, 760, 1380, .5)), -2 + u, 930); label(c, 'BOMB BAY', 700, 390, 110, CREAM, TEAL, .02, sh=1.2)
def s_bored(c, t, u, d): two(c, 520, lambda y: (air(c, y, t), bomber(c, 520, 350, .72, -.02)), lambda y: yard_play(c, y, t, True), 0, 540)
def s_move(c, t, u, d):
    tt = t + T('s_move')
    def dn(y):
        farm(c, y, t, 1240); [tree(c, a, 1240, q, shade(PINE, .1), kind=1) for a, q in ((60, 2.0), (330, 1.8))]; playhouse(c, 190, 1250, .9); house(c, 880, 1230, .85); x = lerp(400, 640, ease(u)); [kid(c, k, x + 120 * k - 60, 1345, (300, 330, 345)[k], walk=.8 * math.sin(t * 9 + k), look=(1, 0), mouth='smile') for k in range(3)]
    two(c, 520, lambda y: (air(c, y, t), bomber(c, 620, 350, .72, -.02)), dn, 1 + 2 * u, 540)
    if tt > dn2.at(8) - .1: arrow(c, 540, 830, 640, 70, MUST); label(c, '200 FEET', 540, 740, 104, CREAM, RED, -.015, sh=1.2)
def s_search(c, t, u, d):
    a = -.5 + .6 * math.sin(t * 2.6)
    def up(y): bay(c, y); bomb(c, 640, 910, 1.4, 0); hl, hr = flyer(c, 210, 1110, 760, look=(math.cos(a), math.sin(a)), brow=-.8, armR=(70 - math.degrees(a) * .6, 20), armL=(20, 30), mouth='o', blink=int(t * 2.4) % 4 == 3); beam(c, *hr, a); strip(c, hr[0] - 40 * math.cos(a), hr[1] - 40 * math.sin(a), hr[0] + 60 * math.cos(a), hr[1] + 60 * math.sin(a), 36, RED, 54, sh=.7)
    def dn(y): farm(c, y, t, 1350); [kid(c, k, 200 + 150 * k, 1390, 220, look=(0, .8), armL=(40, 60), armR=(40, 60)) for k in range(3)]; [box(c, 640 + 54 * (i % 5) + 26 * (i // 5 % 2), 1376 - 26 * (i // 5), 50, 23, BRICK, sh=.4) for i in range(12)]
    two(c, 1120, up, dn, lerp(8, 16, u), 930)
    if t + T('s_search') > up3.at(9) - .1: label(c, '12 MINUTES', 660, 440, 120, MUST, BROWN, .02, sh=1.2)
def s_jump(c, t, u, d):
    tt = t + T('s_jump'); a = up3.at(15) - .05; k = clamp((tt - a) / .3); j = math.sin(k * math.pi / 2) * 190; bay(c); [strip(c, x, -40, x, 560, 40, rgb('66727D'), sh=.6) for x in (180, 880)]; box(c, 650, 430, 330, 150, shade(STEEL, .1), sh=1); handle(c, 650, 600, 1.25); bomb(c, 540, 1560, 2.0, 0); r = 1 if k > 0 else 0; flyer(c, 480, 1500 - j, 760, look=(.5, -1), mouth='o' if r else 'flat', armR=((158, 16) if r else (40, 30)), armL=((120, 40) if r else (30, 40)), brow=-.5); (label(c, 'HIGHER?', 300, 420, 110, CREAM, TEAL, -.04, sh=1.2) if tt < a and tt > up3.at(13) - .15 else None)
def s_release(c, t, u, d):
    tt = t + T('s_release'); bay(c); q = 26 * math.sin(t * 40) * math.exp(-t * 4); box(c, 540, 420, 640, 300, STEEL, sh=1.4); handle(c, 540, 700 + 40 * ease(clamp(t / .25)), 2.3); strip(c, 700, 1420, 600, 860 + q, 170, OLIVE, 150, sh=1.2); strip(c, 612, 920 + q, 598, 850 + q, 160, CREAM, sh=.4); [strip(c, 500 + 50 * i, 850 + q, 494 + 50 * i, 740 + q, 44, SKINS[0], sh=.6) for i in range(4)]; disc(c, 580, 850 + q, 88, SKINS[0], 12, sh=.6)
    if tt > up3.at(23) - .12: label(c, 'EMERGENCY', 540, 380, 120, RED, CREAM, 0, sh=1)
    if tt > up3.at(24) - .12: label(c, 'RELEASE', 540, 520, 120, RED, CREAM, 0, sh=1)
def doors_(c, y, o):
    """The two doors in the floor. o: how far open."""
    for s in (-1, 1): c.save(); c.translate(540 + s * 500, y); c.rotate(-s * o * 1.25); slab(c, min(0, -s * 500), -26, max(0, -s * 500), 26, SILVER, sh=1.1, sd=4, tex='lines'); c.restore()
def s_lands(c, t, u, d):
    tt = t + T('s_lands'); bay(c); a = fall.at(1) - .1; b = fall.at(6) + .05; k = clamp((tt - a) / .28) ** 2; h = lerp(560, 1090, k) - 26 * abs(math.sin(clamp((tt - a - .28) / .3) * math.pi)); doors_(c, 1290 + (10 * math.sin(t * 50) if a + .28 < tt < a + .5 else 0), .02); bomb(c, 540, h, 1.75, .02); q = clamp((tt - b) / .30) ** 2
    if tt > b - .02: flyer(c, 470, lerp(420, 1230, q) , 700, look=(0, .7), mouth='gasp', armL=(120 - 40 * q, 20), armR=(120 - 40 * q, 20), legless=True, lean=.08); [strip(c, 470 + s * 40, lerp(200, 1000, q), 470 + s * 190, lerp(230, 1090, q), 62, OLIVE, 50, sh=.6) for s in (-1, 1)]
def s_doors(c, t, u, d):
    tt = t + T('s_doors'); o = ease(clamp((tt - fall.at(14) + .1) / .35)); sheet(c, SKY2, 'dots'); ridge(c, 1250, PINE, 20, 160, 1, sd=4); ridge(c, 1330, GRASS, 10, 300, 1, sd=5); c.save(); c.rectangle(0, 0, W, 760); c.clip(); bay(c, 760); c.restore(); doors_(c, 760, max(.02, o)); y = lerp(560, 740, o); bomb(c, 540, y, 1.75, .14 * o); flyer(c, 420, y + 110, 660, look=(0, 1), mouth='gasp', legless=True, armL=(110, 30), armR=(110, 30), lean=.25 * o); [strip(c, 400 + s * 40, y - 100, 400 + s * 190, y - 20, 60, OLIVE, 50, sh=.6) for s in (-1, 1)]
def s_hold(c, t, u, d):
    sheet(c, SKY2, 'dots'); [disc(c, x, y, r, k, 13, sh=.4) for x, y, r, k in ((160, 1240, 130, GRASS), (420, 1330, 170, HAY), (800, 1260, 190, GRASS), (980, 1120, 120, PINE), (60, 1040, 90, PINE))]; cloud(c, 850, 900, .7); c.save(); c.rectangle(0, 0, W, 520); c.clip(); bay(c, 520); c.restore(); slab(c, -60, 500, 250, 550, SILVER, sh=1.2, sd=2); slab(c, 830, 500, W + 60, 550, SILVER, sh=1.2, sd=3)
    c.save(); c.translate(560, 420); c.rotate(.10 * math.sin(t * 4)); strip(c, 0, -90, 0, 120, 26, WOOD, sh=.7); box(c, 0, 170, 200, 130, HAY, sh=.9); box(c, 0, 130, 120, 20, WOOD, sh=.4); c.restore(); x = 560 - 90 * math.sin(.10 * math.sin(t * 4)) * 3; flyer(c, x, 1310, 760, armL=(166, 12), armR=(166, 12), look=(0, 1), mouth='gasp', walk=.9 * math.sin(t * 9), lean=.05 * math.sin(t * 4 + .6))
def s_through(c, t, u, d):
    """The bomb comes through the plank, from their floor to ours."""
    k = clamp(t / (d - .10)); y = lerp(150, 1010, k ** 1.6); br = clamp((y + 150 - 640) / 120)
    c.save(); c.rectangle(0, 0, W, 640); c.clip(); air(c, 640, t); bomber(c, 760 + 120 * u, 330, .62, -.03, 1); c.restore(); c.save(); c.rectangle(0, 640, W, H); c.clip(); farm(c, 640, t, 1300); playhouse(c, 540, 1310, 1.1); house(c, 940, 1290, .5); c.restore()
    [(c.save(), c.translate(540 + s * 600, 640), c.rotate(-s * .16 * ease(br)), slab(c, min(0, -s * 602), -20, max(0, -s * 602), 20, WOOD, sh=1.4, sd=5), c.restore()) for s in (-1, 1)]; [box(c, 540 + math.cos(i * 1.3) * 60 + math.cos(i * 1.3) * 260 * br, 640 - 130 * math.sin(i) ** 2 * br + 90 * br * br, 56, 15, WOOD, i + t * 5, sh=.5) for i in range(8) if br > 0]; bomb(c, 540, y, 1.0, math.pi / 2); clock(c, 930, 640 - 30 * br, 78, 18.6 + .4 * u)
def s_419(c, t, u, d):
    tt = t + T('s_419'); b = boom.t1 + .10
    if tt < b: sheet(c, HAY, 'dots'); clock(c, 540, 800, 340, 19); label(c, '4:19', 540, 1230, 130, CREAM, RED, -.02, sh=1.2) if tt > boom.at(1) - .1 else None; return
    k = out_cubic(clamp((tt - b) / .30)); q = 1 + .10 * math.sin(t * 30) * (1 - clamp((tt - b) / .9)); sheet(c, HAY, 'dots')
    for j, (r, col) in enumerate(((980, RED), (760, CLAY), (560, MUST), (330, WHITE))): n = 22; cut(c, [(540 + math.cos(i * math.pi / n) * r * k * q * (1.12 if i % 2 else .74), 860 + math.sin(i * math.pi / n) * r * k * q * (1.12 if i % 2 else .74)) for i in range(2 * n)], col, sh=1.2, sd=j)
    r = random.Random(2); [box(c, 540 + math.cos(a) * g * k, 860 + math.sin(a) * g * k, r.uniform(40, 110), 20, r.choice([STEEL, WOOD, BRICK, PINE]), a * 3 + t * 6, sh=.8) for a, g in ((r.uniform(0, 6.28), r.uniform(300, 760)) for _ in range(20))]
def s_crater(c, t, u, d):
    tt = t + T('s_crater'); farm(c, 0, t, 960); [tree(c, a, 960, q, shade(PINE, .2), kind=1, rot=w) for a, q, w in ((70, 2.0, -.5), (250, 1.6, -.35), (850, 1.7, .4), (1010, 2.0, .5))]; crater(c, 540, 1010, 800, 390); [box(c, x, y, 130, 24, STEEL, r, sh=.8, tex='lines') for x, y, r in ((190, 1010, .3), (820, 1000, -.4), (560, 960, .1))]; [disc(c, 540 + 90 * math.sin(i * 2 + t * .8), 900 - 110 * i - 30 * t, 70 + 26 * i, shade(CREAM, .10 + .05 * i), 13, sh=.5) for i in range(4)]; label(c, '50+ FEET ACROSS', 540, 350, 110, MUST, BROWN, -.015, sh=1.2)
def s_wreck(c, t, u, d):
    sheet(c, SKY2, 'dots'); ridge(c, 900, PINE, 30, 260, 1, sd=4); ridge(c, 1130, GRASS, 8, 600, 2, sd=6, sh=.7); house(c, 480, 1180, 1.65, 1, t); hourglass(c, 930, 1290, .62, .62, rot=1.45); r = random.Random(5); [box(c, r.uniform(60, 1020), (r.uniform(0, 700) + t * 330) % 800 + 260, 22, 13, r.choice([CREAM, CLAY2, WOOD]), t * 4 + i, sh=.4) for i in range(14)]
def s_family(c, t, u, d):
    sheet(c, rgb('D8CDB4'), 'dots'); ridge(c, 1000, shade(PINE, -.15), 26, 300, 1, sd=4); ridge(c, 1180, GRASS, 8, 600, 2, sd=6, sh=.7); family(c, 1340, t, .98); 
    if t + T('s_family') > after.at(13) - .1: label(c, 'EVERYBODY ALIVE', 540, 420, 112, CREAM, TEAL, -.02, sh=1.2)
def s_feathers(c, t, u, d):
    farm(c, 0, t, 1180); [strip(c, x, 1300, x, 1010, 24, WOOD, sh=.6) for x in (250, 830)]; strip(c, 200, 1040, 880, 1040, 26, WOOD, sh=.8); r = random.Random(8)
    for i in range(13): p = r.uniform(0, 1); y = 300 + ((p * 900 + t * 190) % 960); feather(c, r.uniform(110, 970) + 60 * math.sin(t * 2.4 + i), y, r.uniform(.8, 1.4), .7 * math.sin(t * 2.4 + i + 1))
    hen(c, 540, 1032, 1.15, 0, 0, alarm=1); label(c, 'WHERE IS EVERYBODY?', 540, 380, 84, CREAM, BROWN, .015, sh=1) if t > .5 else None
def officer(c, x, y, s, **f): return doll(c, x, y, s, skin=SKINS[1], coat=rgb('4E6A8E'), legs=NAVY, shirt=CREAM, tie=NAVY, hat='cap', hatcol=rgb('3D5674'), hair='short', haircol=INKY, badge=MUST, **f)
def s_claim(c, t, u, d):
    tt = t + T('s_claim'); sheet(c, rgb('C9A98A'), 'lines'); officer(c, 780, 1500, 900, look=(-.7, .3), mouth='talk' if int(t * 7) % 2 else 'flat', armL=(60, 80), armR=(20, 60)); slab(c, -60, 1210, W + 60, 1262, WOOD, sh=1.3, sd=3); slab(c, -60, 1262, W + 60, H + 60, shade(WOOD, .3), sh=.3, sd=4); c.save(); c.translate(320, 740); c.rotate(-.03); box(c, 0, 0, 470, 700, CREAM, sh=1.4); ink(c, 'WE OWE', 0, -240, 100, NAVY); line(c, [(-180, -215), (180, -215)], 7, NAVY); [(ink(c, w, -190, -90 + 130 * i, 90, RED if i == 2 else INKY, 'l'), line(c, [(120, -120 + 130 * i), (144, -92 + 130 * i), (190, -156 + 130 * i)], 12, TEAL) if i < 2 else None) for i, w in enumerate(('HOUSE', 'CAR', 'CHICKENS')) if i < 2 or tt > hens.at(8) - .1]; ink(c, '?', 170, 175, 100, RED) if tt > hens.at(9) else None; c.restore()
def s_count(c, t, u, d):
    tt = t + T('s_count'); sheet(c, TEAL, 'grid'); n = 14 if tt > hens.at(14) - .08 else 6 if tt > hens.at(13) - .08 else 0
    for i in range(n): r, q = divmod(i, 4); v = clamp((tt - (hens.at(13 if i < 6 else 14) - .08) - .03 * (i % 6 if i < 6 else i - 6)) / .15); hen(c, 190 + 225 * q + (110 if r == 3 else 0), 800 + 170 * r, 1.05 * max(.05, out_back(v, 2)), q > 1, max(0, math.sin(t * 6 + i)) * .8, (WHITE, rgb('E3C08A'), rgb('B9795A'))[i % 3])
    label(c, 'HOW MANY?' if not n else f'{n}?', 540, 400, 150 if not n else 200, MUST, BROWN, -.03, sh=1.4)
def s_bodies(c, t, u, d):
    farm(c, 0, t, 1180); officer(c, 740, 1400, 860, look=(-.8, .8), mouth='talk' if int(t * 7) % 2 else 'flat', brow=.6, armL=(48, 80), armR=(30, 110)); box(c, 590, 1040, 190, 240, WOOD, -.12, sh=1); box(c, 590, 1050, 160, 200, CREAM, -.12, sh=.3); hen(c, 270, 1390, 2.5, 0, .05 * math.sin(t * 8), alarm=1); (cut(c, [(130, 640), (440, 620), (450, 830), (360, 840), (330, 930), (290, 844), (120, 850)], WHITE, sh=1), ink(c, '...', 285, 770, 170, INKY)) if t > .5 else None
def s_radio(c, t, u, d):
    tt = t + T('s_radio'); two(c, 1080, lambda y: (air(c, y, t), bomber(c, 430, 860, 1.05, -.05, 1)), lambda y: (farm(c, y, t, 1370), crater(c, 640, 1360, 260, 90), house(c, 250, 1385, .5, 1)), 24, 930); k = out_back(clamp(t / .25), 1.5); c.save(); c.translate(560, 510); c.scale(max(.06, k), max(.06, k)); cut(c, [(-370, -190), (380, -200), (390, 130), (250, 140), (190, 260), (140, 140), (-380, 130)], CREAM, sh=1.3); ink(c, 'LOST:', 0, -50, 130, NAVY) if tt > end.at(9) - .1 else [disc(c, -80 + 80 * i, -30, 18 + 8 * math.sin(t * 9 + i), NAVY, 9, sh=0) for i in range(3)]; ink(c, '1 DEVICE', 0, 95, 130, RED) if tt > end.at(11) - .1 else None; c.restore()
def s_found(c, t, u, d):
    tt = t + T('s_found'); y = 440; c.save(); c.rectangle(0, 0, W, y); c.clip(); air(c, y, t); bomber(c, lerp(760, 1000, u), 270, .5, -.05, 1); c.restore(); c.save(); c.rectangle(0, y, W, H); c.clip(); farm(c, y, t, 1010); family(c, 1040, t, .92, look=(.1, 1), mouth='o' if tt > end.at(15) else 'flat'); crater(c, 540, 1060, 900, 360); [box(c, x, yy, 90, 20, STEEL, r, sh=.7) for x, yy, r in ((420, 1180, .4), (650, 1230, -.5))]; c.restore(); slab(c, -60, y - 20, 330, y + 20, WOOD, sh=1.4, sd=3); slab(c, 760, y - 20, W + 60, y + 20, WOOD, sh=1.4, sd=4); [cut(c, [(x, y - 18), (x + s * 70, y - 6), (x + s * 20, y + 2), (x + s * 54, y + 16), (x, y + 18)], shade(WOOD, -.2), sh=.7) for x, s in ((322, 1), (768, -1))]
    if tt > end.at(16) - .1: label(c, 'FOUND IT', 540, 1285, 130, RED, CREAM, -.03, sh=1.3)
SHOTS = [(0, s_fall), (hook.at(10) - .08, s_state), (hook.at(13) - .10, s_ours), (up1.t0 - .06, s_up1), (up1.at(14) - .08, s_core), (dn1.t0 - .06, s_play), (up2.t0 - .06, s_pin), (up2.at(15) - .08, s_crawl), (dn2.t0 - .06, s_bored), (dn2.at(7) - .08, s_move), (up3.t0 - .06, s_search), (up3.at(11) - .08, s_jump), (up3.at(21) - .10, s_release), (fall.t0 - .06, s_lands), (fall.at(12) - .08, s_doors), (fall.at(17) - .08, s_hold), (fall.at(22) - .08, s_through), (boom.t0 - .06, s_419),
         (after.t0 - .06, s_crater), (after.at(4) - .08, s_wreck), (after.at(9) - .08, s_family), (after.at(17) - .08, s_feathers), (hens.t0 - .06, s_claim), (hens.at(10) - .08, s_count), (hens.at(15) - .08, s_bodies), (end.t0 - .06, s_radio), (end.at(13) - .08, s_found)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_up1=(0, 1), s_play=(0, 1), s_pin=(0, -1), s_bored=(0, 1), s_search=(0, -1), s_claim=(1, 0)), frame=dict(col=TEAL, inner=CREAM, kind='notch', w=32))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.6]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/claude-0/s4.jpg', 5 if len(ids) * len(w) > 8 else 4, .36 if len(ids) * len(w) > 8 else .45)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
