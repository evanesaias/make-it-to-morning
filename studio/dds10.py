"""Dusty Disasters DS10: the bombing of Boise City, Oklahoma, 1943. It is night, and only what is lit can be seen, or hit. The frame is a row of light bulbs on the same wire as the town: when the man at the power plant pulls the switch, they go out too.
python3 dds10.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .26), ('town', G, .20), ('crew', G, .22), ('one', G, .18), ('sand', G, .20), ('phone', G, .22), ('off', G, .30), ('aim', G, .24), ('choice', G, .22), ('end', G, .95)]
L, TOTAL = timeline('dds10', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, town, crew, one, sand, phone, off, aim, choice, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
NIGHT, NIGHT2, NIGHT3, LAMP, LAMP2, GRASS, DIRT, DIRT2, BRICK, BRICK2, STONE, STONE2, OLIVE, OLIVE2, OLIVE3, RED, TEAL, GREY, GREY2, WOOD, WOOD2, SKYD, DAWN, WHEAT, COAL, BLUE, GLASS, CLOUDY = [rgb(x) for x in ('1B2440', '2B3760', '42527F', 'FFD767', 'FFF1B5', '6E7F4C', 'B98A5A', '8E6640', 'B0573D', '7E3A2B', 'E2D0A8', 'BCA77C', '6F7650', '515839', '8B9268', 'C9392C', '3E8079', '979AA0', '686C76', 'A9713F', '744A28', '9CC9DA', 'F4C08A', 'DDB45C', '23232B', '3565A8', 'BFDDE6', 'DDE3E8')]
OFF = A(off, 'pulls') + .30
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
def dot(c, *a, **k): c.new_path(); K.dot(c, *a, **k)
# ---------- night: cut from dark paper, with round holes where a lamp burns ----------
_n, _nc = surface(W, H, True)
def night(c, lights, a=.72, col=(.045, .06, .15)):
    """Lay the night over a finished scene. lights: (x, y, radius). Three rings of paper, no soft glow."""
    _nc.save(); _nc.set_operator(cairo.OPERATOR_SOURCE); _nc.set_source_rgba(*col, a); _nc.paint()
    for q, z in ((1.0, .62), (.74, .30), (.50, 0)):
        for i, (x, y, r) in enumerate(lights):
            n = 22; _nc.new_path(); [_nc.line_to(x + math.cos(6.2832 * k / n) * r * q * (1 + .012 * ((k * 7 + i) % 3)), y + math.sin(6.2832 * k / n) * r * q * (1 + .012 * ((k * 5 + i) % 3))) for k in range(n)]; _nc.close_path(); _nc.set_operator(cairo.OPERATOR_DEST_IN if False else cairo.OPERATOR_SOURCE); _nc.set_source_rgba(*col, a * z); _nc.fill()
    _nc.restore(); c.set_source_surface(_n); c.paint()
def stars(c, n=26, seed=3, y1=900, t=0):
    r = random.Random(seed)
    for i in range(n): x, y, s = r.uniform(40, W - 40), r.uniform(60, y1), r.uniform(4, 9) * (1 + .3 * math.sin(t * 3 + i)); cut(c, [(x, y - s), (x + s, y), (x, y + s), (x - s, y)], CREAM, sh=.3, jit=.3, sd=i)
def nightsky(c, t=0, seed=3, y1=900): sheet(c, NIGHT, 'dots'); stars(c, 28, seed, y1, t)
# ---------- the town ----------
def lamp(c, x, y, s, on=1, t=0):
    """A street lamp. x, y: its foot."""
    c.save(); c.translate(x, y); c.scale(s, s); strip(c, 0, 0, 0, -300, 16, COAL, 12, sh=.6); slab(c, -26, -14, 26, 4, COAL, sh=.5, sd=2); disc(c, 0, -326, 40, LAMP if on else GREY2, 16, sh=.7, sd=3); (disc(c, 0, -326, 24, LAMP2, 14, sh=0, sd=4) if on else None); cut(c, [(-34, -352), (34, -352), (0, -386)], COAL, sh=.4, sd=5); c.restore(); return x, y - 326 * s
def court(c, x, y, s, lit=1):
    """The Cimarron County courthouse, more or less: a plain box with a tall door."""
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -300, -400, 300, 0, STONE, sh=1.4, sd=2); slab(c, -320, -430, 320, -390, STONE2, sh=.8, sd=3); slab(c, -120, -470, 120, -426, STONE, sh=.7, sd=4); [slab(c, a - 12, -390, a + 12, -20, STONE2, sh=.4, sd=5) for a in (-290, -104, 104, 290)]
    for a in (-240, -160, 0, 160, 240):
        for b in (-340, -226, -112): (slab(c, a - 27, b, a + 27, b + 72, LAMP if lit and (a + b) % 3 == 0 else NIGHT2, sh=.1, sd=6) if a or b < -120 else None)
    slab(c, -46, -128, 46, 0, WOOD2, sh=.4, sd=7); [slab(c, -80 - 20 * i, -14 + 14 * i, 80 + 20 * i, 2 + 14 * i, STONE2, sh=.4, sd=8 + i) for i in range(2)]; ink(c, 'COURT HOUSE', 0, -440, 34, BROWN); c.restore()
def shop(c, x, y, w, h, col, name=None, seed=1, roof=True):
    slab(c, x - w / 2, y - h, x + w / 2, y, col, sh=1, sd=seed); slab(c, x - w / 2 - 10, y - h - 24, x + w / 2 + 10, y - h + 8, shade(col, .2), sh=.6, sd=seed + 1); slab(c, x - w * .36, y - h * .5, x + w * .1, y - h * .12, NIGHT2, sh=.2, sd=seed + 2); slab(c, x + w * .18, y - h * .56, x + w * .38, y, shade(col, .35), sh=.2, sd=seed + 3); (ink(c, name, x, y - h * .66, h * .17, CREAM) if name else None)
def bomb(c, x, y, s, rot=0):
    """A hundred pounds, most of it sand. Nose down when rot is 0."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); [cut(c, [(a * 18, -150), (a * 64, -214), (a * 64, -130), (a * 34, -88)], GREY2, sh=.5, sd=3) for a in (-1, 1)]; cut(c, [(-30, -150), (30, -150), (52, -80), (54, 50), (34, 120), (0, 156), (-34, 120), (-54, 50), (-52, -80)], BLUE, sh=1, sd=4, jit=1); slab(c, -53, -40, 53, -18, CREAM, sh=.1, sd=5); cut(c, [(-10, -160), (10, -160), (10, -216), (-10, -216)], GREY, sh=.4, sd=6); c.restore()
def bang(c, x, y, s, t, sandy=True):
    """Mostly sand: a jump of dust and very little fire."""
    if t < 0: return
    k = out_cubic(clamp(t / .25)); r = random.Random(4); [cut(c, [(x + math.cos(a) * 40 * s, y + math.sin(a) * 40 * s), (x + math.cos(a + .16) * 230 * s * k, y - abs(math.sin(a + .16)) * 230 * s * k), (x + math.cos(a + .32) * 40 * s, y + math.sin(a + .32) * 40 * s)], (LAMP, RED)[i % 2], sh=.4, sd=i) for i in range(11) for a in (math.pi + i * .285,)] if t < .28 else None
    for i in range(16): a, v = r.uniform(3.3, 6.1), r.uniform(.5, 1.2); z = clamp(t / 1.3); disc(c, x + math.cos(a) * 270 * s * v * out_cubic(z), y + math.sin(a) * 300 * s * v * out_cubic(z) + 330 * s * z * z, (34 - 22 * z) * s * v, (DIRT, WHEAT, DIRT2)[i % 3], 9, sh=.4, sd=i) if t < 1.3 else None
def crater(c, x, y, s): disc(c, x, y, 120 * s, DIRT, 18, ry=52 * s, sh=.6, sd=3); disc(c, x, y + 5 * s, 88 * s, DIRT2, 16, ry=34 * s, sh=0, sd=4); disc(c, x, y + 10 * s, 56 * s, shade(DIRT2, .45), 14, ry=20 * s, sh=0, sd=5)
# ---------- the bomber ----------
def fort(c, x, y, s, t=0, flip=False, bay=0):
    """A four-engined bomber from the side."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); cut(c, [(-430, -30), (-500, -250), (-420, -250), (-250, -80), (-200, -40)], OLIVE2, sh=1, sd=2); cut(c, [(-470, -30), (-300, -76), (190, -86), (330, -60), (396, -8), (330, 40), (150, 64), (-240, 40), (-460, 0)], OLIVE, sh=1.4, sd=3); cut(c, [(-460, 0), (-240, 40), (150, 64), (330, 40), (380, 12), (150, 26), (-240, 14)], CLOUDY, sh=0, sd=4); cut(c, [(180, -84), (230, -128), (110, -132), (70, -86)], GLASS, sh=.5, sd=5); cut(c, [(326, -58), (396, -8), (330, 38)], GLASS, sh=.3, sd=6); disc(c, -190, -20, 46, NAVY, 18, sh=.1); cut(c, [(-190 + 40 * math.sin(i * math.pi / 5) * (1 if i % 2 == 0 else .42), -20 - 40 * math.cos(i * math.pi / 5) * (1 if i % 2 == 0 else .42)) for i in range(10)], WHITE, sh=0, jit=.4, sd=7); [disc(c, a, -38, 13, GLASS, 10, sh=.1) for a in (-70, -20, 30)]
    if bay: slab(c, -40, 52, 70, 68, COAL, sh=0, sd=8); [cut(c, [(a, 60), (a + 10, 60), (a + 10 + z * 16, 108), (a + z * 16, 108)], OLIVE2, sh=.5, sd=9) for a, z in ((-44, -1), (66, 1))]
    cut(c, [(-150, -14), (130, -14), (60, 34), (-210, 44)], OLIVE2, sh=1.1, sd=10); [(disc(c, a, 12 + b, 34, OLIVE3, 13, sh=.7), slab(c, a + 34, 12 + b - 70 * abs(math.sin(t * 33 + a)) - 8, a + 43, 12 + b + 70 * abs(math.sin(t * 33 + a)) + 8, GREY2, sh=.2, sd=11)) for a, b in ((20, 0), (100, 6))]; c.restore()
def airman(c, x, y, s, k=0, phones=True, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(0, 1, 4, 2)[k % 4]], coat=WOOD2, legs=OLIVE2, shirt=WHEAT, hair='short', haircol=(BROWN, COAL, rgb('B9763A'), COAL)[k % 4], **f); q = 1.18 * s / 1000; fy = y - 790 * s / 1000; cut(c, [(x - 98 * q, fy - 44 * q), (x - 88 * q, fy - 104 * q), (x - 40 * q, fy - 134 * q), (x + 40 * q, fy - 134 * q), (x + 88 * q, fy - 104 * q), (x + 98 * q, fy - 44 * q)], WOOD, sh=.6, sd=3); (([disc(c, x + a * 100 * q, fy + 4 * q, 32 * q, COAL, 12, sh=.6) for a in (-1, 1)]) if phones else None); [disc(c, x + a * 38 * q, fy - 84 * q, 26 * q, GLASS, 12, sh=.4) for a in (-1, 1)]; return h
def private(c, x, y, s, k=0, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(4, 1)[k % 2]], coat=OLIVE3, legs=OLIVE2, tie=OLIVE2, shirt=OLIVE3, hair='short', haircol=(COAL, BROWN)[k % 2], **f); q = 1.18 * s / 1000; fy = y - 790 * s / 1000; cut(c, [(x - 86 * q, fy - 84 * q), (x - 20 * q, fy - 160 * q), (x + 60 * q, fy - 148 * q), (x + 96 * q, fy - 84 * q)], OLIVE2, sh=.7, sd=3); return h
def man(c, x, y, s, k=0, **f): f.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[(0, 1, 4, 0)[k % 4]], coat=(TEAL, NAVY, RED, BRICK)[k % 4], legs=(BLUE, GREY2, COAL, BROWN)[k % 4], hair=('short', 'rim', 'bun', 'curls')[k % 4], haircol=(BROWN, GREY, COAL, WOOD)[k % 4], **f)
def sight(c, draw, t, wob=1):
    """What the bombardier sees: a round window with a cross in it."""
    sheet(c, COAL, 'dots'); c.save(); c.new_path(); c.arc(540, 800, 430, 0, 7); c.clip(); c.translate(10 * math.sin(t * 1.9) * wob, 8 * math.cos(t * 1.5) * wob); draw(c); c.restore()
    c.new_path(); c.arc(540, 800, 436, 0, 7); c.set_source_rgb(*GREY2); c.set_line_width(26); c.stroke(); c.new_path(); c.arc(540, 800, 452, 0, 7); c.set_source_rgb(*GREY); c.set_line_width(8); c.stroke(); line(c, [(118, 800), (962, 800)], 5, RED); line(c, [(540, 378), (540, 1222)], 5, RED); c.new_path(); c.arc(540, 800, 70, 0, 7); c.set_source_rgb(*RED); c.set_line_width(5); c.stroke(); [pin(c, 540 + 510 * math.cos(a), 800 + 510 * math.sin(a), 14) for a in (.79, 2.36, 3.93, 5.5)]
def switch(c, x, y, s, p, t=0):
    """A big knife switch on a slab of slate. p: 0 on, 1 off."""
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -210, -330, 210, 330, GREY2, sh=1.7, sd=2); slab(c, -186, -306, 186, 306, shade(GREY2, .25), sh=.1, sd=3); [pin(c, a * 176, b * 296, 12) for a in (-1, 1) for b in (-1, 1)]; [slab(c, a - 22, -210, a + 22, -120, MUST, sh=.7, sd=4) for a in (-76, 76)]; [slab(c, a - 22, 60, a + 22, 130, MUST, sh=.7, sd=5) for a in (-76, 76)]; ink(c, 'ON', 0, -232, 62, CREAM); ink(c, 'OFF', 0, 280, 62, CREAM)
    f = math.cos(lerp(.12, math.pi - .5, p)); y1 = 95 - 270 * f; [strip(c, a, 95, a, y1, 26, rgb('D98B3A'), sh=.9) for a in (-76, 76)]; strip(c, -104, y1, 104, y1, 34, COAL, sh=1); strip(c, 0, y1, 0, y1 - 96 * (1 if f > 0 else -1) * max(.35, abs(f)), 46, RED, 54, sh=1.2); c.restore(); return x, y + s * (y1 - 80 * (1 if f > 0 else -1) * max(.35, abs(f)))
# ---------- the frame: a string of bulbs ----------
_ring = {}
def bulbs_on(t):
    if t < OFF: return 1
    h = T('s_home') + .45
    return clamp((t - h) / .6) if t > h else 0
_stage = K.stage
def stage_bulbs(c, **k):
    _stage(c, **k); t = K._now[0] / STEP; p = bulbs_on(t); n = 0; P = [(60 + 96 * i, 24) for i in range(11)] + [(W - 24, 120 + 105 * i) for i in range(17)] + [(W - 60 - 96 * i, H - 24) for i in range(11)] + [(24, H - 120 - 105 * i) for i in range(17)]
    for i, (x, y) in enumerate(P):
        on = p >= 1 or i / len(P) < p; b = .92 + .08 * math.sin(t * 9 + i * 2.1); disc(c, x, y, 17, mix(LAMP, LAMP2, b - .5) if on else rgb('5A6078'), 12, sh=.6, sd=i); dot(c, x - 4, y - 5, 5, WHITE, .95 if on else .35)
K.stage = stage_bulbs
# ---------- the shots ----------
def square(c, t, lights=1, dy=0, court_lit=1):
    """The square at night, from across the street."""
    shop(c, 150, 1010 + dy, 230, 250, BRICK, None, 3); shop(c, 930, 1010 + dy, 250, 280, TEAL, None, 5); court(c, 540, 1080 + dy, .82, court_lit); ridge(c, 1090 + dy, DIRT, 5, 600, 1, sd=3); slab(c, -60, 1180 + dy, W + 60, H + 60, shade(DIRT2, .2), sh=.5, sd=4)
    return [lamp(c, x, y + dy, s, lights, t) for x, y, s in ((270, 1120, .92), (810, 1120, .92), (130, 1290, 1.25), (950, 1290, 1.25))]
def s_drop(c, t, u, d):
    """The odd thing first: a bomb over a little town with its lights on."""
    nightsky(c, t, 3, 700); P = square(c, t, 1, 60); night(c, [(x, y, 210) for x, y in P] + [(540, 1010, 300)], .60); k = clamp(t / d); fort(c, lerp(300, 720, k), 330, .74, t, bay=1); bomb(c, 540 + 30 * k, lerp(520, 800, k * k), 1.35, .10 * math.sin(t * 5))
def s_fall(c, t, u, d):
    """From the bomber: the square with its four lamps, and something blue that gets smaller."""
    fourview(c, t); slab(c, 0, -60, W, 262, shade(NIGHT2, .15), sh=0, sd=8); slab(c, 0, 1338, W, H + 60, shade(NIGHT2, .15), sh=0, sd=9); [slab(c, x, y, x + 190, y + 170, col, sh=.5, sd=i) for i, (x, y, col) in enumerate(((90, 340, BRICK2), (820, 330, shade(TEAL, .4)), (80, 1100, shade(TEAL, .4)), (820, 1100, BRICK2)))]; night(c, [(x, y, 190) for x, y in ((365, 610), (720, 610), (365, 1000), (720, 1000))], .45); k = clamp(t / d); bomb(c, 540 + 14 * math.sin(t * 6), lerp(700, 800, k), lerp(2.6, .5, k ** .7), math.pi * .06 + .3 * t)
def s_us(c, t, u, d):
    nightsky(c, t, 8, 1500); [cloud(c, (x - 260 * t) % 1500 - 200, y, s, NIGHT3) for x, y, s in ((200, 420, .9), (900, 1250, 1.1))]; fort(c, 520, 800 + 10 * math.sin(t * 4), 1.18, t); airman_head = face(c, 716, 690 + 10 * math.sin(t * 4), 44, SKINS[0], hair='short', mouth='smile'); label(c, 'U.S. ARMY', 540, 420, 150, CREAM, NAVY, -.03, sh=1.4)
def s_fight(c, t, u, d):
    sheet(c, BRICK2, 'lines'); y = switch(c, 540, 800, 1.35, 0, t); q = out_back(clamp(t / .4), 1.2); hx, hy = lerp(1300, 560, q), y[1]; strip(c, hx + 520, hy + 260, hx + 60, hy + 40, 130, TEAL, 110, sh=1.4); disc(c, hx, hy, 86, SKINS[0], 13, sh=1); [strip(c, hx + 20, hy - 46 + 32 * i, hx - 74, hy - 44 + 32 * i, 30, SKINS[0], 26, sh=.4) for i in range(4)]
def s_name(c, t, u, d):
    nightsky(c, t, 5, 700); ridge(c, 1010, NIGHT2, 6, 700, 1, sd=3); [shop(c, x, 1060, w, h, col, None, i) for i, (x, w, h, col) in enumerate(((170, 170, 150, BRICK), (350, 140, 190, TEAL), (740, 170, 160, WHEAT), (910, 150, 200, BRICK)))]; court(c, 545, 1070, .42); ridge(c, 1070, DIRT2, 6, 500, 2, sd=5); slab(c, 230, 1080, 256, 1420, WOOD2, sh=.8, sd=6); slab(c, 824, 1080, 850, 1420, WOOD2, sh=.8, sd=7); night(c, [(545, 960, 300), (540, 1200, 480)], .5); slab(c, 150, 1080, 930, 1330, TEAL, sh=1.5, sd=8); ink(c, 'BOISE CITY', 540, 1210, 124, CREAM); ink(c, 'OKLAHOMA', 540, 1300, 72, LAMP)
def s_beds(c, t, u, d):
    """Mostly in bed."""
    sheet(c, NIGHT3, 'lines'); H_ = (('short', BROWN, 0), ('bun', COAL, 1), ('rim', GREY, 4), ('curls', WOOD, 2), ('long', rgb('B9763A'), 0), ('side', COAL, 1))
    for i, (h, col, sk) in enumerate(H_):
        x, y = 290 + 500 * (i % 2), 470 + 330 * (i // 2); slab(c, x - 205, y - 130, x + 205, y + 20, WOOD2, sh=.9, sd=i); slab(c, x - 120, y - 74, x + 120, y + 30, WHITE, sh=.5, sd=i + 7); face(c, x, y - 26 + 3 * math.sin(t * 2 + i), 74, SKINS[sk], hair=h, haircol=col, blink=True, mouth='o' if i % 3 == 0 else 'smile'); b = 6 * math.sin(t * 2 + i); cut(c, [(x - 190, y + 40 + b), (x, y + 28 + b), (x + 190, y + 40 + b), (x + 200, y + 160), (x - 200, y + 160)], (RED, TEAL, WHEAT, BLUE, OLIVE3, BRICK)[i], sh=.8, sd=i + 3, tex='dots')
    night(c, [(540, 760, 260)], .46); [ink(c, 'Z', 470 + 44 * i + 300 * j, 420 + 300 * j - 34 * i - 12 * math.sin(t * 3 + i), 50 + 14 * i, CREAM) for i in range(3) for j in range(2)]
def s_four(c, t, u, d):
    """One, two, three, four."""
    tt = t + T('s_four'); a = A(town, 'four') - .25; nightsky(c, t, 6, 640); P = square(c, t, 1); n = [clamp((tt - a - .16 * i) / .08) for i in range(4)]; order = (2, 0, 1, 3); night(c, [(P[j][0], P[j][1], 250 * n[i] + 1) for i, j in enumerate(order)] + [(540, 980, 260 * (sum(n) / 4) + 1)], .74); [ink(c, str(i + 1), P[j][0], P[j][1] - 74, 100, LAMP2) for i, j in enumerate(order) if n[i] > .5]
def s_crew(c, t, u, d):
    """In the nose of the bomber."""
    sheet(c, OLIVE2, 'lines'); disc(c, 540, 700, 470, OLIVE, 34, sh=1); disc(c, 540, 700, 410, NIGHT, 34, sh=0); c.save(); c.new_path(); c.arc(540, 700, 405, 0, 7); c.clip(); stars(c, 20, 9, 1000, t); c.restore(); [strip(c, 540 + 410 * math.cos(q), 700 + 410 * math.sin(q), 540 - 410 * math.cos(q), 700 - 410 * math.sin(q), 18, OLIVE2, sh=.6) for q in (.5, 2.64)]; h = airman(c, 330, 1690, 1040, 0, look=(.5, .2), mouth='smile', armR=(40, 90), armL=(20, 60)); airman(c, 780, 1690, 1010, 1, look=(-.6, .1), mouth='talk' if int(t * 8) % 2 else 'flat', armL=(24, 70), armR=(24, 70)); night(c, [(540, 1000, 760)], .35)
def fourview(c, t, dark=0, name=True):
    slab(c, 0, 260, W, 1340, NIGHT2, sh=0, sd=2); [slab(c, 0, y, W, y + 34, shade(NIGHT2, .3), sh=0, sd=3) for y in (560, 1000)]; [slab(c, x, 260, x + 34, 1340, shade(NIGHT2, .3), sh=0, sd=4) for x in (330, 720)]; slab(c, 440, 700, 640, 900, NIGHT3, sh=.6, sd=5)
    if not dark: [(disc(c, x, y, 58, LAMP, 16, sh=0, sd=6), disc(c, x, y, 34, LAMP2, 14, sh=0, sd=7)) for x, y in ((365, 610), (720, 610), (365, 1000), (720, 1000))]
def s_target(c, t, u, d): sight(c, lambda c: fourview(c, t), t); k = popk(t, .25); label(c, 'FOUR LIGHTS', 540, 340, 128 * k, CREAM, NAVY, -.02, sh=1.4) if k else None
def s_map(c, t, u, d):
    """Right lights, wrong state."""
    tt = t + T('s_map'); sheet(c, WHEAT, 'grid'); cut(c, [(-60, -60), (W + 60, -60), (W + 60, 760), (-60, 780)], rgb('D98F5C'), sh=.9, sd=3, jit=5); ink(c, 'OKLAHOMA', 330, 330, 90, BRICK2); ink(c, 'TEXAS', 270, 1310, 130, BRICK2)
    def quad(x, y): [(disc(c, x + a * 48, y + b * 48, 26, COAL, 12, sh=.4), disc(c, x + a * 48, y + b * 48, 18, LAMP, 12, sh=0)) for a in (-1, 1) for b in (-1, 1)]
    quad(330, 560); quad(790, 1110); label(c, 'BOISE CITY', 330, 445, 62, CREAM, NAVY, .0, 18); label(c, 'TARGET', 800, 1230, 76, RED, CREAM, .02); q = clamp((tt - A(crew, 'more') + .05) / .6); fort(c, 560, 640, .46, t, True) if q <= .02 else None
    if q > 0: line(c, [(770 - 60, 1010), (lerp(710, 420, q), lerp(1010, 650, q))], 12, RED, dash=[2, 30]); fort(c, lerp(700, 560, q), lerp(840, 590, q), .5, t, True); k = popk(tt, A(crew, 'forty')); label(c, '40+ MILES', 640, 900, 130 * k, CREAM, RED, -.04, sh=1.4) if k else None
def s_garage(c, t, u, d):
    """Bomb one."""
    tt = t + T('s_garage'); hit = A(one, 'roof') - .04; nightsky(c, t, 11, 560); b = 10 * math.exp(-max(0, tt - hit) * 6) * math.sin(tt * 60) * (tt > hit); c.save(); c.translate(b, 0); slab(c, 170, 780, 910, 1290, WHEAT, sh=1.4, sd=3); slab(c, 330, 940, 750, 1290, COAL, sh=.2, sd=4); disc(c, 440, 1262, 44, BROWN, 14, sh=.4); disc(c, 640, 1262, 44, BROWN, 14, sh=.4); cut(c, [(370, 1250), (380, 1140), (450, 1130), (490, 1050), (620, 1050), (660, 1130), (710, 1150), (710, 1250)], RED, sh=.5, sd=5); cut(c, [(140, 790), (230, 640), (850, 640), (940, 790)], BRICK, sh=1.2, sd=6, tex='lines'); label(c, 'GARAGE', 540, 862, 92, CREAM, NAVY, 0)
    if tt > hit: cut(c, [(470, 650), (520, 690), (500, 740), (560, 780), (620, 750), (600, 700), (640, 660), (590, 636)], COAL, sh=.1, sd=7); [strip(c, 540 + a * 60 + a * 260 * z, 660 - 330 * z + 520 * z * z, 540 + a * 60 + a * 260 * z + 60 * math.cos(z * 9 + a), 660 - 330 * z + 520 * z * z + 60 * math.sin(z * 9 + a), 20, BRICK2, sh=.6, sd=i) for i, a in enumerate((-1.3, -.7, -.2, .4, .9, 1.4)) for z in (clamp((tt - hit) / .9),) if z < 1]
    c.restore(); slab(c, -60, 1285, W + 60, H + 60, DIRT2, sh=.8, sd=8); night(c, [(540, 860, 520)], .50); (bomb(c, 550, lerp(180, 620, clamp((tt - hit + .45) / .45) ** 1.5), 1.1, .05) if tt < hit else bang(c, 550, 690, .9, tt - hit)); label(c, '1', 170, 420, 190, CREAM, RED, -.06, 34, 1.4)
def church(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -250, -330, 250, 0, WHITE, sh=1.4, sd=2, tex='lines'); cut(c, [(-290, -320), (0, -520), (290, -320)], GREY2, sh=1, sd=3); slab(c, -60, -640, 60, -430, WHITE, sh=.9, sd=4); cut(c, [(-78, -636), (0, -830), (78, -636)], GREY2, sh=.8, sd=5); [strip(c, *p, 12, MUST, sh=.4) for p in ((0, -822, 0, -900), (-26, -872, 26, -872))]; [cut(c, [(a - 34, -90), (a - 34, -220), (a, -262), (a + 34, -220), (a + 34, -90)], LAMP, sh=.2, sd=6) for a in (-160, 160)]; cut(c, [(-56, 0), (-56, -170), (0, -226), (56, -170), (56, 0)], WOOD2, sh=.3, sd=7); c.restore()
def s_church(c, t, u, d):
    """Bomb two."""
    tt = t + T('s_church'); hit = A(one, 'beside') - .12; nightsky(c, t, 12, 620); b = 8 * math.exp(-max(0, tt - hit) * 6) * math.sin(tt * 60) * (tt > hit); church(c, 400 + b, 1200, 1.0); slab(c, -60, 1195, W + 60, H + 60, GRASS, sh=.8, sd=8); (crater(c, 830, 1230, 1.15) if tt > hit else None); night(c, [(430, 900, 520), (830, 1180, 260)], .46); (bomb(c, 830, lerp(120, 1090, clamp((tt - hit + .5) / .5) ** 1.4), 1.0, -.04) if tt < hit else bang(c, 830, 1200, .95, tt - hit)); label(c, '2', 900, 420, 190, CREAM, RED, .05, 34, 1.4)
def s_sand(c, t, u, d):
    """Cut open."""
    tt = t + T('s_sand'); sheet(c, SKYD, 'grid'); a, b = A(sand, 'four') - .05, A(sand, 'ninety') - .05; cut(c, [(-60 + 340, 330), (-60 + 460, 330), (440, 420), (560 - 60, 420), (520, 470), (524, 1080), (470, 1230), (340, 1340), (210, 1230), (156, 1080), (160, 470), (180, 420), (240, 420)], BLUE, sh=1.7, sd=3, jit=1); cut(c, [(200, 500), (480, 500), (484, 1070), (440, 1200), (340, 1286), (240, 1200), (196, 1070)], NIGHT, sh=.1, sd=4, jit=1); [cut(c, [(z * 20 + 340, 420), (340 + z * 190, 290), (340 + z * 190, 420), (340 + z * 120, 470)], GREY2, sh=.7, sd=5) for z in (-1, 1)]; q = ease(clamp((tt - b) / .7)); y = lerp(1190, 600, q)
    if tt > b: cut(c, [(200, max(600, y)), (340, max(600, y) - 14), (482, max(600, y)), (484, 1070), (440, 1200), (340, 1286), (240, 1200), (196, 1070)], WHEAT, sh=.1, sd=6, jit=1, tex='salt')
    if tt > a: slab(c, 214, 516, 466, 580, RED, sh=.5, sd=7); label(c, '4 LB', 770, 545, 150 * popk(tt, a), CREAM, RED, .03, sh=1.3); ink(c, 'EXPLOSIVE', 770, 745, 74, NAVY)
    if tt > b: label(c, '96 LB', 770, 930, 170 * popk(tt, b), CREAM, BROWN, -.03, sh=1.3); ink(c, 'SAND', 770, 1155, 100, NAVY)
def s_truck(c, t, u, d):
    """And one for the man with the petrol."""
    tt = t + T('s_truck'); hit = A(sand, 'misses') + .06; nightsky(c, t, 14, 620); shop(c, 200, 1040, 280, 330, BRICK, 'SHOES', 3); shop(c, 560, 1040, 320, 280, TEAL, 'CAFE', 6); shop(c, 920, 1040, 280, 340, WHEAT, None, 9); slab(c, -60, 1035, W + 60, H + 60, GREY2, sh=.8, sd=4); q = max(0, tt - hit); x = 440 - 130 * out_cubic(clamp(q / .8)); b = 14 * abs(math.sin(q * 12)) * math.exp(-q * 3); c.save(); c.translate(x, 1250 - b); disc(c, 60, -160, 190, RED, 24, ry=104, sh=1.3); slab(c, -130, -190, 250, -168, CREAM, sh=.1, sd=5); ink(c, 'FUEL', 60, -92, 86, CREAM); cut(c, [(-330, -40), (-330, -150), (-270, -160), (-240, -270), (-140, -270), (-140, -40)], BRICK2, sh=1.2, sd=6); cut(c, [(-262, -166), (-234, -250), (-166, -250), (-166, -166)], GLASS, sh=.2, sd=7); face(c, -204, -196, 34, SKINS[0], hat='cap', hatcol=TEAL, mouth='gasp' if tt > hit - .1 else 'flat', look=(.9, 0)); slab(c, -340, -60, 250, -30, COAL, sh=.7, sd=8); [(disc(c, a, -16, 54, COAL, 16, sh=.7), disc(c, a, -16, 22, GREY, 10, sh=.2)) for a in (-240, 40, 170)]; c.restore()
    (crater(c, 880, 1290, .95) if tt > hit else None); night(c, [(420, 1090, 440), (880, 1240, 260)], .44); (bomb(c, 880, lerp(150, 1150, clamp((tt - hit + .5) / .5) ** 1.4), 1.0, .03) if tt < hit else bang(c, 880, 1260, .9, tt - hit))
def puff(c, x, y, s, col): cut(c, [(x - 150 * s, y + 34 * s), (x - 168 * s, y), (x - 130 * s, y - 38 * s), (x - 84 * s, y - 34 * s), (x - 56 * s, y - 84 * s), (x + 10 * s, y - 96 * s), (x + 58 * s, y - 56 * s), (x + 112 * s, y - 60 * s), (x + 158 * s, y - 18 * s), (x + 150 * s, y + 34 * s), (x, y + 62 * s)], col, sh=1, smooth=True)
def s_tells(c, t, u, d):
    """It is a good story, and they have told it before."""
    sheet(c, DAWN, 'dots'); shop(c, 540, 1230, 900, 800, WHEAT, None, 3); slab(c, -60, 1225, W + 60, H + 60, DIRT, sh=.8, sd=4); man(c, 350, 1610, 960, 1, look=(.6, 0), mouth='talk' if int(t * 9) % 2 else 'grin', armR=(96 + 16 * math.sin(t * 7), 30), armL=(12, 20)); man(c, 780, 1610, 920, 2, look=(-.8, -.6), mouth='smile', armR=(12, 20), armL=(12, 20)); slab(c, 90, 1300, 990, 1340, WOOD2, sh=1.2, sd=5); [slab(c, x, 1335, x + 34, 1560, WOOD2, sh=.6, sd=6) for x in (130, 920)]; label(c, 'SO THEY SAY', 540, 380, 140, CREAM, BRICK2, -.02, sh=1.3)
def s_picnic(c, t, u, d):
    """Two men with a basket and a telephone."""
    sheet(c, rgb('6E5A6E'), 'dots'); slab(c, 640, 330, 960, 700, WOOD2, sh=1.1, sd=2); [disc(c, 690 + 72 * (i % 4), 390 + 72 * (i // 4), 15, LAMP if (i + int(t * 6)) % 5 == 0 else COAL, 10, sh=.3) for i in range(16)]; h = private(c, 370, 1640, 1050, 0, look=(.3, .2), mouth='talk' if int(t * 9) % 2 else 'o', armR=(20, 142), armL=(30, 60)); hx, hy = h[1]; strip(c, hx + 6, hy + 50, hx - 26, hy - 90, 34, COAL, sh=.9); [disc(c, hx + a, hy + b, 32, COAL, 12, sh=.6) for a, b in ((8, 56), (-28, -96))]; line(c, [(hx + 8, hy + 80), (hx + 60, hy + 260), (640, 1290)], 7, COAL); h = private(c, 780, 1640, 1000, 1, look=(-.7, 0), mouth='frown', armL=(8, 6), armR=(14, 10), brow=-1); slab(c, -60, 1280, W + 60, H + 60, WOOD, sh=1.2, sd=3, tex='lines'); slab(c, 560, 1120, 820, 1284, WHEAT, sh=1.2, sd=4, tex='grid'); c.new_path(); c.arc(690, 1124, 96, math.pi, 0); c.set_source_rgb(*WOOD); c.set_line_width(18); c.stroke(); cut(c, [(540, 1110), (840, 1110), (806, 1180), (760, 1130), (700, 1190), (640, 1130), (590, 1184)], RED, sh=.7, sd=5, tex='grid'); disc(c, 620, 1090, 34, RED, 13, sh=.6)
def s_white(c, t, u, d):
    """The nearest thing they had to a white flag."""
    nightsky(c, t, 15, 700); court(c, 540, 1290, 1.15); strip(c, 540, 760, 540, 330, 18, GREY, sh=.8); n = 9; P = [(552 + 40 * i, 350 + 16 * math.sin(t * 8 - i * .8) * i / 4) for i in range(n)]; cut(c, P + [(x, y + 230) for x, y in reversed(P)], CREAM, sh=1.2, sd=4, jit=1); [cut(c, [(P[i][0], P[i][1] + 46 * j), (P[i + 1][0], P[i + 1][1] + 46 * j), (P[i + 1][0], P[i + 1][1] + 46 * j + 46), (P[i][0], P[i][1] + 46 * j + 46)], RED, sh=0, edge=0, jit=0) for i in range(n - 1) for j in range(5) if (i + j) % 2]; slab(c, -60, 1310, W + 60, H + 60, DIRT2, sh=.7, sd=5); night(c, [(600, 560, 440), (540, 1080, 460)], .42); label(c, 'WE GIVE UP', 540, 1010, 132 * (popk(t, .25) or .06), CREAM, NAVY, -.03, sh=1.4)
def s_plant(c, t, u, d):
    """The power plant, one man, one lever."""
    tt = t + T('s_plant'); p = ease(clamp((tt - OFF + .20) / .20)); sheet(c, BRICK2, 'lines'); slab(c, -60, 1330, W + 60, H + 60, GREY2, sh=.8, sd=2); [(disc(c, 200, y, 74, CREAM, 20, sh=.8), disc(c, 200, y, 60, WHITE, 20, sh=0), line(c, [(200, y), (200 + 48 * math.cos(a), y + 48 * math.sin(a))], 7, RED)) for y, a in ((430, -.8 - 1.9 * p), (630, -1.2 - 1.6 * p))]; hourglass(c, 200, 900, .72, .5 + .1 * u, sand=LAMP); hx, hy = switch(c, 790, 700, 1.12, p, t); sx, sy = 520, 1000; man(c, 420, 1640, 1040, 0, look=(.7, -.3), mouth='flat', brow=1, armR=(4, 0), armL=(18, 20), hat='cap', hatcol=NAVY); ex, ey = lerp(650, 700, p), lerp(850, 1060, p); strip(c, 542, 1010, ex, ey, 80, TEAL, 74, sh=1); strip(c, ex, ey, hx - 10, hy + 6, 74, TEAL, 64, sh=1); disc(c, hx, hy, 50, SKINS[0], 11, sh=.9); pin(c, ex, ey, 12); pin(c, 542, 1010, 13); night(c, [], .86) if tt >= OFF else None
def s_dark(c, t, u, d):
    """What the town looks like now."""
    nightsky(c, t, 6, 640); P = square(c, t, 0, 0, 0); night(c, [], .78)
def s_notarget(c, t, u, d): sight(c, lambda c: (fourview(c, t, 1), night(c, [], .80)), t); k = popk(t, .22); label(c, '?', 540, 800, 330 * k, CREAM, NAVY, .05 * math.sin(t * 4), 60, 1.4) if k else None
def s_quiet(c, t, u, d):
    """And off he goes."""
    sheet(c, NIGHT, 'dots'); stars(c, 44, 16, 1150, t); disc(c, 800, 460, 96, CREAM, 24, sh=.8); fort(c, lerp(760, 330, u), lerp(620, 520, u), .42, t, True); [slab(c, x, 1250 - h, x + w, 1270, shade(NIGHT, .5), sh=.6, sd=i) for i, (x, w, h) in enumerate(((60, 150, 60), (250, 110, 76), (410, 260, 118), (450, 180, 136), (720, 130, 66), (890, 140, 52)))]; ridge(c, 1246, shade(NIGHT, .5), 4, 700, 1, sd=3, sh=.4)
def s_six(c, t, u, d):
    """Next morning, from above."""
    tt = t + T('s_six'); sheet(c, rgb('E6C48E'), 'dots'); [slab(c, -60, y, W + 60, y + 90, shade(DIRT, .02), sh=.2, sd=i) for i, y in enumerate((470, 1080))]; [slab(c, x, -60, x + 90, H + 60, shade(DIRT, .02), sh=.2, sd=i) for i, x in enumerate((210, 780))]; slab(c, 390, 660, 690, 980, STONE, sh=1.5, sd=4); slab(c, 420, 690, 660, 950, STONE2, sh=.3, sd=5); ink(c, 'COURT', 540, 810, 74, BROWN); ink(c, 'HOUSE', 540, 890, 74, BROWN); [slab(c, x, y, x + 110, y + 110, col, sh=1, sd=i) for i, (x, y, col) in enumerate(((70, 340, BRICK), (900, 330, TEAL), (60, 1200, WHEAT), (430, 330, TEAL)))]
    for i, (x, y) in enumerate(((330, 560), (745, 610), (320, 850), (760, 1010), (510, 1140), (935, 1265))): k = popk(tt, aim.t0 + .02 + .13 * i, .16); (disc(c, x, y, 62 * k, DIRT, 16, sh=.5, sd=3), disc(c, x, y, 44 * k, DIRT2, 15, sh=0, sd=4), disc(c, x, y, 25 * k, shade(DIRT2, .45), 13, sh=0, sd=5), ink(c, str(i + 1), x, y + 22 * k, 58 * k, CREAM)) if k else None
def s_nobody(c, t, u, d):
    """Everybody comes to look at the hole."""
    sheet(c, DAWN, 'dots'); disc(c, 540, 640, 170, LAMP, 26, sh=.8); church(c, 860, 1000, .55); ridge(c, 1010, GRASS, 6, 500, 1, sd=3); crater(c, 540, 1330, 2.6); [man(c, x, y, s, k, look=(lk, .9), mouth=m, armR=ar, armL=(16, 30)) for x, y, s, k, lk, m, ar in ((190, 1330, 700, 0, .6, 'o', (20, 30)), (410, 1240, 620, 2, .3, 'smile', (16, 30)), (660, 1240, 640, 1, -.3, 'o', (150, 30)), (890, 1330, 690, 3, -.6, 'smile', (16, 30)))]
def s_mayor(c, t, u, d):
    """With a tape measure. All but one within 93 feet."""
    sheet(c, SKYD, 'dots'); court(c, 200, 1230, .72, 0); slab(c, -60, 1225, W + 60, H + 60, GRASS, sh=.8, sd=3); crater(c, 880, 1330, 1.1); h = doll(c, 610, 1610, 950, skin=SKINS[0], coat=NAVY, legs=GREY2, hair='rim', haircol=WHITE, tash=True, tie=RED, shirt=WHITE, hat='bowler', hatcol=COAL, mouth='smile', look=(.5, .3), armR=(44, 30), armL=(44, 30)); (x0, y0), (x1, y1) = h; strip(c, x0, y0, x1, y1, 38, LAMP, sh=1); [line(c, [(lerp(x0, x1, i / 13), lerp(y0, y1, i / 13) - 17), (lerp(x0, x1, i / 13), lerp(y0, y1, i / 13) - 2)], 4, BROWN) for i in range(1, 13)]; [disc(c, x, y, 40, SKINS[0], 10, sh=.6) for x, y in h]; label(c, '93 FEET', 300, 1130, 84, CREAM, NAVY, .02); k = popk(t, .5); label(c, 'NICE SHOOTING', 540, 400, 140 * k, CREAM, RED, -.03, sh=1.4) if k else None
def s_nav(c, t, u, d):
    """An empty stool, and the map the wrong way up."""
    sheet(c, OLIVE2, 'lines'); disc(c, 830, 470, 130, SKYD, 24, sh=.4); slab(c, 80, 890, 760, 940, WOOD, sh=1.3, sd=2); [slab(c, x, 935, x + 34, 1330, WOOD2, sh=.6, sd=3) for x in (130, 600)]; c.save(); c.translate(470, 640); c.rotate(math.pi + .06); slab(c, -270, -190, 270, 190, WHEAT, sh=1.2, sd=4, tex='grid'); ink(c, 'TEXAS', 0, 40, 130, BRICK2); line(c, [(-200, 130), (0, 90), (180, -120)], 8, RED, dash=[2, 20]); c.restore(); slab(c, 745, 1110, 935, 1150, RED, sh=1, sd=5); [strip(c, 840 + a * 50, 1148, 840 + a * 78, 1390, 22, GREY, sh=.6) for a in (-1, 1)]; slab(c, -60, 1325, W + 60, H + 60, OLIVE, sh=.8, sd=6); a = .10 * math.exp(-t * 2) * math.sin(t * 9); c.save(); c.translate(840, 1035); c.rotate(a); label(c, 'VACANT', 0, 0, 88, CREAM, NAVY, -.05, 18); c.restore()
def s_doors(c, t, u, d):
    sheet(c, TEAL, 'dots'); tt = t + T('s_doors')
    for x, w1, w2, a, col in ((300, 'COURT', 'MARTIAL', A(choice, 'court') - .05, BRICK), (780, 'THE', 'WAR', A(choice, 'war') - .05, OLIVE)): slab(c, x - 190, 420, x + 190, 1290, WOOD2, sh=1.4, sd=2); slab(c, x - 160, 450, x + 160, 1290, col, sh=.2, sd=3); dot(c, x + 124, 890, 16, LAMP); k = popk(tt, a); (c.save(), c.translate(x, 640), c.scale(k, k), slab(c, -140, -110, 140, 110, CREAM, sh=1, sd=4), ink(c, w1, 0, -10, 84, NAVY), ink(c, w2, 0, 80, 84, NAVY), c.restore()) if k else None
    slab(c, -60, 1285, W + 60, H + 60, WOOD, sh=.8, sd=5, tex='lines'); [airman(c, x, 1690, 560, k, False, look=(math.sin(t * 5 + k), -.5)) for x, k in ((210, 0), (430, 1), (650, 2), (870, 3))]
def s_went(c, t, u, d):
    """Through the right-hand door."""
    sheet(c, SKYD, 'dots'); [cloud(c, x, y, s) for x, y, s in ((230, 460, .9), (860, 560, .7))]; slab(c, -60, 1200, W + 60, H + 60, GRASS, sh=.8, sd=3); fort(c, 610, 960, 1.05, 0); [strip(c, x, 1030, x, 1190, 22, GREY2, sh=.6) for x in (700, 250)]; [disc(c, x, 1200, 46, COAL, 14, sh=.6) for x in (700, 250)]; [airman(c, x + 230 * t, 1560 + 10 * abs(math.sin(t * 9 + k)), 520, k, False, walk=math.sin(t * 9 + k), look=(.8, 0), armL=(20 + 14 * math.sin(t * 9), 10), armR=(20 - 14 * math.sin(t * 9), 10)) for x, k in ((20, 3), (190, 2), (360, 1), (530, 0))]
def s_lead(c, t, u, d):
    """They are the one in front."""
    sheet(c, SKYD, 'dots'); [cloud(c, (x - 170 * t) % 1500 - 200, y, s) for x, y, s in ((300, 1290, 1.2), (900, 1210, 1.0), (1300, 520, .6))]; [fort(c, x + 8 * math.sin(t * 2 + i), y + 8 * math.sin(t * 3 + i), s, t + i) for i, (x, y, s) in enumerate(((150, 430, .24), (120, 640, .26), (190, 860, .28), (170, 1080, .28), (390, 520, .32), (370, 1000, .36)))]; fort(c, 680, 770 + 10 * math.sin(t * 3), .84, t)
def front(c, x, y, s, t, down=False):
    """The bomber from the front. down: wheels out and the whole load still on board."""
    c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 2 + x)); c.scale(s, s); cut(c, [(-470, -6), (-60, -34), (60, -34), (470, -6), (470, 12), (60, 26), (-60, 26), (-470, 12)], OLIVE2, sh=1.4, sd=6); cut(c, [(-14, -60), (14, -60), (22, -250), (-10, -250)], OLIVE2, sh=.7, sd=7)
    if down: [bomb(c, -87 + 58 * i, 128, .46, 0) for i in range(4)]; slab(c, -124, 64, 124, 84, COAL, sh=.4, sd=9)
    disc(c, 0, 0, 92, OLIVE, 22, sh=1); disc(c, 0, 10, 54, GLASS, 18, sh=.3); cut(c, [(-54, -40), (54, -40), (40, -82), (-40, -82)], GLASS, sh=.3, sd=8)
    for a in (-290, -160, 160, 290): z = 74; g = t * 24 + a; disc(c, a, 4, 38, OLIVE3, 14, sh=.7); strip(c, a - z * math.cos(g), 4 - z * math.sin(g), a + z * math.cos(g), 4 + z * math.sin(g), 11, GREY, sh=.3); disc(c, a, 4, 12, COAL, 9, sh=.2)
    [(strip(c, a, 26, a, 140, 14, GREY, sh=.4), disc(c, a, 150, 32, COAL, 13, ry=40, sh=.6)) for a in (-190, 190)] if down else None; c.restore()
def s_head(c, t, u, d):
    """Broad daylight this time, and they are out in front."""
    tt = t + T('s_head'); sheet(c, SKYD, 'dots'); k = popk(tt, A(end, 'daylight') - .05); (disc(c, 850, 420, 130 * k, LAMP, 26, sh=.8), [strip(c, 850 + math.cos(i * .524 + t * .3) * 155, 420 + math.sin(i * .524 + t * .3) * 155, 850 + math.cos(i * .524 + t * .3) * 205, 420 + math.sin(i * .524 + t * .3) * 205, 26, MUST, 10, sh=.5) for i in range(12)]) if k else None; [front(c, x, y + 6 * math.sin(t * 4 + i), z, t + i) for i, (x, y, z) in enumerate(((160, 470, .16), (330, 520, .20), (560, 500, .20), (190, 640, .27), (880, 660, .27)))]; front(c, 540, 860 + 8 * math.sin(t * 4), .98, t); [cloud(c, (x - 60 * t) % 1400 - 160, y, z) for x, y, z in ((200, 1240, 1.1), (900, 1290, 1.2))]; k = popk(tt, A(end, 'berlin') - .05); label(c, 'TO BERLIN', 540, 1140, 140 * k, CREAM, NAVY, -.03, sh=1.3) if k else None
def s_cloud(c, t, u, d):
    sheet(c, CLOUDY, 'dots'); fort(c, 540, 700 + 12 * math.sin(t * 4), .8, t); r = random.Random(5); [puff(c, r.uniform(-60, 1140) - 120 * t * (1 + i % 3), 400 + 80 * i, 1.4 + .5 * (i % 3), shade(CLOUDY, -.6 + .22 * (i % 4))) for i in range(17)]
def s_radar(c, t, u, d):
    """The set that could see through cloud."""
    sheet(c, OLIVE2, 'lines'); slab(c, 160, 330, 920, 1290, GREY2, sh=1.6, sd=2); disc(c, 540, 740, 300, COAL, 32, sh=.9); disc(c, 540, 740, 262, rgb('1E3B34'), 32, sh=0); on = t < .22 or .32 < t < .38; G_ = rgb('74D9A0') if on else rgb('2C5148'); [(c.new_path(), c.arc(540, 740, r, 0, 7), c.set_source_rgb(*G_), c.set_line_width(4), c.stroke()) for r in (90, 175, 255)]; line(c, [(540, 740), (540 + 250 * math.cos(t * 4), 740 + 250 * math.sin(t * 4))], 9, G_); [disc(c, x, 1170, 38, COAL, 13, sh=.7) for x in (300, 780)]; disc(c, 540, 1170, 26, RED if int(t * 6) % 2 else BRICK2, 12, sh=.6); k = popk(t, .42); label(c, 'NOTHING', 540, 750, 160 * k, CREAM, RED, -.06, sh=1.4) if k else None
def s_blind(c, t, u, d):
    """The same window as before."""
    def f(c): slab(c, 0, 260, W, 1340, CLOUDY, sh=0, sd=2); [puff(c, (x - 90 * t * s) % 1300 - 110, y, s, shade(CLOUDY, -.6 + .3 * (i % 3))) for i, (x, y, s) in enumerate(((100, 480, 1.4), (700, 560, 1.7), (350, 760, 1.9), (980, 860, 1.6), (200, 1020, 1.6), (720, 1120, 1.9)))]
    sight(c, f, t)
def s_home(c, t, u, d):
    """Lights on: this time they are there to come home to."""
    tt = t + T('s_home'); q = out_cubic(clamp(t / 2.0)); sheet(c, rgb('5B6FA6'), 'dots'); [disc(c, 540, 1010, r, col, 34, sh=.3, sd=i) for i, (r, col) in enumerate(((420, rgb('B98AA0')), (320, rgb('E9A27E')), (210, LAMP)))]; ridge(c, 1040, NIGHT2, 10, 600, 2, sd=3); slab(c, -60, 1100, W + 60, H + 60, GRASS, sh=.8, sd=4); cut(c, [(440, 1100), (640, 1100), (1010, H + 60), (70, H + 60)], GREY2, sh=.6, sd=5); [cut(c, [(540 - w, y), (540 + w, y), (540 + w * 1.4, y + h), (540 - w * 1.4, y + h)], CREAM, sh=.1, sd=i) for i, (y, w, h) in enumerate(((1140, 6, 26), (1210, 9, 40), (1310, 13, 60), (1650, 22, 100)))]
    n = int(clamp((t - .45) / .6) * 5.01)
    for i, (y, x, r) in enumerate(((1130, 116, 13), (1200, 160, 17), (1290, 214, 22), (1560, 380, 32), (1730, 480, 38))): [(disc(c, 540 + a * x, y, r * 1.5, LAMP if i < n else COAL, 14, sh=.4), disc(c, 540 + a * x, y, r * .8, LAMP2, 12, sh=0) if i < n else None) for a in (-1, 1)]
    front(c, 540, lerp(480, 860, q) + 6 * math.sin(t * 5), lerp(.62, 1.0, q), t, True)
SHOTS = [(0, s_drop), (A(hook, 'was') - .10, s_fall), (A(hook, 'by') - .10, s_us), (A(hook, 'it') - .10, s_fight), (town.t0 - .06, s_name), (A(town, 'about') - .08, s_beds), (A(town, 'and') - .10, s_four), (crew.t0 - .06, s_crew), (A(crew, 'their') - .08, s_target), (A(crew, 'in') - .12, s_map), (one.t0 - .06, s_garage), (A(one, 'the', 2) - .08, s_church), (sand.t0 - .06, s_sand), (A(sand, 'another') - .08, s_truck),
         (phone.t0 - .06, s_tells), (A(phone, 'two') - .08, s_picnic), (A(phone, 'and') - .08, s_white), (off.t0 - .06, s_plant), (A(off, 'no') - .10, s_dark), (A(off, 'no', 1) - .08, s_notarget), (A(off, 'and') - .08, s_quiet), (aim.t0 - .06, s_six), (A(aim, 'and') - .08, s_nobody), (A(aim, 'the') - .10, s_mayor), (choice.t0 - .06, s_nav), (A(choice, 'the', 1) - .08, s_doors), (A(choice, 'they') - .10, s_went),
         (end.t0 - .06, s_lead), (A(end, 'the') - .10, s_head), (A(end, 'thick') - .08, s_cloud), (A(end, 'no') - .08, s_radar), (A(end, 'they', 1) - .08, s_blind), (A(end, 'so') - .12, s_home)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_name=(1, 0), s_crew=(0, -1), s_map=(1, 0), s_sand=(1, 0), s_tells=(-1, 0), s_plant=(1, 0), s_nav=(1, 0), s_lead=(0, -1)), frame=dict(col=NAVY, inner=LAMP, kind='cut', w=46))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL, 'OFF', OFF); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd10.jpg', 8 if len(ids) * len(w) > 8 else 4, .24 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
