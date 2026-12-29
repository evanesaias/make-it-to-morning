"""Dusty Disasters DS13: Dagen H, Sweden, 1967, in a mirror. Until five in the morning everything keeps to the left, after it to the right, and the dashes in the frame turn round and drive the other way.
python3 dds13.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .05
PLAN = [('hook', 0, .22), ('left', G, .20), ('vote', G, .20), ('work', G, .20), ('moose', G, .24), ('stop', G, .30), ('safe', G, .24), ('end', G, .75)]
L, TOTAL = timeline('dds13', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, left, vote, work, moose, stop, safe, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
ROAD, ROAD2, LINE, GRASS, GRASS2, PINE, PINE2, YEL, YEL2, RED, RED2, BLUE, BLUE2, SKY, SKY2, DAWN, DAWN2, COAL, GREY, GREY2, STONE, STONE2, WOOD, WOOD2, MINT, PINK, HIDE, HIDE2, HIDE3, ANT, GLASS = [rgb(x) for x in ('60656E', '4A4F58', 'FBF3DD', '8DA557', '6E8A45', '3F6B4F', '2F5240', 'F7C62F', 'D99F14', 'D5402E', '9E2B1F', '2E6EA6', '1D4A75', 'BFE0E6', '9CCBD6', 'F9D5A7', 'F2B48C', '22242B', 'A3A8AD', '747A82', 'E6DAC0', 'C4B595', 'B07A46', '7C5330', '8CC7B0', 'EFA9A0', '6B4A34', '4F3525', '8A6448', 'D9BE8C', 'D5ECEF')]
GO = A(stop, 'go') - .04
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
def dot(c, *a, **k): c.new_path(); K.dot(c, *a, **k)
def tag(c, s, x, y, size, k=1, paper=CREAM, col=NAVY, rot=0, **o):
    if k: c.save(); c.translate(x, y); c.scale(k, k); label(c, s, 0, 0, size, paper, col, rot, **o); c.restore()
# ---------- the frame: a strip of road all the way round, with dashes that drive ----------
_stage = K.stage
def stage_road(c, **k):
    _stage(c, **k); t = K._now[0] / STEP; way = -1 if t < GO else 1; per = 2 * (W + H - 80); n = 34; off = (way * t * 60) % (per / n)
    for i in range(n):
        d = (per / n * i + off) % per; a, b = W - 40, H - 40
        x, y, v = (20 + d, 20, 0) if d < a else (W - 20, 20 + d - a, 1) if d < a + b else (W - 20 - (d - a - b), H - 20, 0) if d < 2 * a + b else (20, H - 20 - (d - 2 * a - b), 1)
        c.rectangle(x - (4 if v else 30), y - (30 if v else 4), 8 if v else 60, 60 if v else 8); c.set_source_rgb(*LINE); c.fill()
K.stage = stage_road
# ---------- the moose ----------
def bigmoose(c, x, y, s, flip=False, col=HIDE, dark=HIDE2, ant=ANT, step=0, head=0, eye=True, sh=1.0, sign=False):
    """x, y: the ground between its feet. It looks to the left unless it is flipped. sign: one flat color, as on a road sign."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); far = col if sign else dark
    for fx, k in ((-70, -1), (214, 1)): strip(c, fx, -260, fx + 34 * step * k, -8, 40, far, 24, sh=.4 * sh); slab(c, fx + 34 * step * k - 20, -20, fx + 34 * step * k + 14, 0, COAL if not sign else col, sh=0, sd=2)
    cut(c, [(-190, -430), (-150, -500), (-70, -545), (0, -520), (110, -490), (230, -480), (290, -430), (300, -340), (262, -250), (150, -225), (0, -215), (-110, -225), (-165, -290)], col, sh=1.1 * sh, sd=3, jit=2)
    cut(c, [(288, -440), (318, -400), (300, -360)], far, sh=.2 * sh, sd=4)
    for fx, k in ((-120, 1), (262, -1)): strip(c, fx, -270, fx + 34 * step * k, -8, 48, col, 26, sh=.6 * sh); slab(c, fx + 34 * step * k - 22, -20, fx + 34 * step * k + 16, 0, COAL if not sign else col, sh=0, sd=5)
    c.save(); c.translate(-150, -440); c.rotate(head)
    if not sign or True:
        for q, w in ((.82, 1), (1, 0)):
            col_ = shade(ant, .2) if w and not sign else ant; dx = 46 if w else 0
            cut(c, [(-60 + dx, -96), (-30 + dx, -150), (-96 + dx, -176), (-120 + dx, -250), (-70 + dx, -218), (-62 + dx, -292), (-18 + dx, -230), (10 + dx, -304), (34 + dx, -232), (80 + dx, -280), (78 + dx, -206), (122 + dx, -214), (84 + dx, -150), (20 + dx, -118), (-24 + dx, -84)], col_, sh=.7 * sh, sd=6, jit=1)
    cut(c, [(30, -80), (60, 40), (-40, 70), (-100, 10), (-70, -100)], col, sh=.4 * sh, sd=7)
    cut(c, [(-30, -120), (30, -80), (0, -10), (-90, 34), (-150, 84), (-206, 82), (-226, 40), (-200, 6), (-120, -60), (-80, -112)], col, sh=.9 * sh, sd=8)
    cut(c, [(8, -112), (74, -150), (60, -90), (24, -76)], far, sh=.5 * sh, sd=9)
    cut(c, [(-90, 30), (-52, 24), (-60, 96), (-78, 104)], far, sh=.3 * sh, sd=10)
    if eye and not sign: dot(c, -92, -50, 11, WHITE); dot(c, -96, -49, 7, INKY); dot(c, -206, 38, 6, INKY); line(c, [(-212, 66), (-164, 62)], 5, INKY)
    c.restore(); c.restore()
def warn(c, x, y, s, flip=1.0, pole=True, col=COAL, t=0):
    """The warning sign. flip: 1 the moose looks left, -1 right, between them it is on its way."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if pole: strip(c, 0, 200, 0, 1200, 40, GREY2, sh=.9); slab(c, -60, 210, 60, 236, GREY2, sh=.5, sd=1)
    cut(c, [(-330, 262), (-346, 228), (-30, -320), (0, -336), (30, -320), (346, 228), (330, 262)], RED, sh=1.8, sd=2, jit=1); cut(c, [(-250, 212), (0, -226), (250, 212)], YEL, sh=.2, sd=3, jit=1)
    f = flip if abs(flip) > .07 else .07; c.save(); c.translate(-6 * f, 196); c.scale(.50 * f, .50); bigmoose(c, 0, 0, 1, col=col, dark=col, ant=col, sign=True, sh=.35, eye=False); c.restore(); pin(c, 0, 50, 11); c.restore()
def worker(c, x, y, s, k=0, **f):
    f.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[(0, 4, 1)[k % 3]], coat=(BLUE, rgb('D9702B'), MINT)[k % 3], legs=(BLUE2, BLUE2, GREY2)[k % 3], hair='short', haircol=(rgb('C9973F'), BROWN, rgb('B5642E'))[k % 3], hat='flat' if k % 3 != 1 else 'cap', hatcol=(COAL, RED, BLUE2)[k % 3], **f)
def pine(c, x, y, s, k=0): tree(c, x, y, s, (PINE, PINE2)[k % 2], WOOD2, 1)
# ---------- cars ----------
def back(c, x, y, s, col, front=False, look=0, blink=0, eyes=False):
    """A round little car from behind, or from the front. y: the road under its wheels."""
    c.save(); c.translate(x, y); c.scale(s, s); [slab(c, a - 26, -56, a + 26, 0, COAL, sh=.4, sd=2) for a in (-104, 104)]; cut(c, [(-102, -170), (-84, -262), (-46, -292), (46, -292), (84, -262), (102, -170)], col, sh=.9, sd=3); cut(c, [(-80, -178), (-66, -250), (-38, -270), (38, -270), (66, -250), (80, -178)], GLASS, sh=.1, sd=4, jit=1)
    if front:
        c.save(); c.rectangle(-76, -272, 152, 94); c.clip(); face(c, 34, -204, 34, SKINS[0], hair='short', haircol=BROWN, mouth='gasp' if eyes else 'flat', look=(look, 0)); c.restore()
        if eyes: face(c, -34, -200, 32, SKINS[4], hair='long', haircol=rgb('C9973F'), mouth='gasp', look=(-look, 0))
    else: [disc(c, a, -206, 27, (rgb('C9973F'), BROWN)[a > 0], 10, sh=.2) for a in (-34, 34)]
    cut(c, [(-130, -48), (-136, -130), (-112, -180), (112, -180), (136, -130), (130, -48)], col, sh=.9, sd=5); slab(c, -136, -66, 136, -44, GREY, sh=.4, sd=6); [disc(c, a, -122, 24, LINE if front else RED, 13, sh=.3) for a in (-94, 94)]; [disc(c, a, -122, 15, WHITE if front else RED2, 11, sh=0) for a in (-94, 94)]
    if front: [slab(c, -44, -134 + 18 * i, 44, -124 + 18 * i, shade(col, .4), sh=0, sd=7) for i in range(3)]
    else: slab(c, -38, -112, 38, -80, LINE, sh=.1, sd=8)
    c.restore()
def side(c, x, y, s, col, t=0, flip=False, who=None, rolling=1):
    """The same car from the side. It drives to the left unless flipped."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); cut(c, [(-130, -120), (-84, -212), (-30, -236), (70, -236), (120, -200), (190, -118)], col, sh=1, sd=2); [cut(c, p, GLASS, sh=.1, sd=3) for p in ([(-102, -124), (-68, -200), (-26, -216), (-10, -216), (-10, -124)], [(12, -124), (12, -216), (64, -216), (98, -190), (130, -124)])]
    if who: who(c)
    cut(c, [(-232, -40), (-240, -96), (-210, -122), (-120, -134), (200, -134), (236, -100), (240, -40)], col, sh=1, sd=4); slab(c, -244, -52, 244, -34, GREY, sh=.3, sd=5); disc(c, -226, -98, 16, LINE, 10, sh=.2)
    for a in (-142, 146): disc(c, a, -34, 46, COAL, 16, sh=.6); disc(c, a, -34, 22, GREY, 10, sh=.1); line(c, [(a, -34), (a + 18 * math.cos(-t * 9 * rolling), -34 + 18 * math.sin(-t * 9 * rolling))], 6, GREY2)
    c.restore()
def bus(c, x, y, s, door=0, who=True, t=0, col=BLUE):
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -430, -420, 430, -40, col, sh=1.6, sd=2); slab(c, -432, -210, 432, -170, LINE, sh=.1, sd=3); slab(c, -420, -444, 420, -412, shade(col, .2), sh=.6, sd=4); [slab(c, a - 52, -372, a + 52, -232, GLASS, sh=.2, sd=5) for a in (-350, -226, 210, 334)]
    for a in (-280, 290): disc(c, a, -40, 70, COAL, 18, sh=.7); disc(c, a, -40, 32, GREY, 12, sh=.1)
    if door > 0: slab(c, -110, -384, 110, -384 + 330 * door, NAVY, sh=0, sd=6)
    c.restore()
HORIZON = 560
def street(c, t, sd, v=1.0, cars=5, dawn=False, eyes=False, houses=True, speed=.16, seed=0):
    """A street into the distance. sd: -1 keeps left, 1 keeps right, between them everybody is crossing. v: how far they have driven (seconds of driving)."""
    sheet(c, DAWN if dawn else SKY, 'dots'); [cloud(c, x, y, s, WHITE if not dawn else CREAM) for x, y, s in ((260, 300, .7), (820, 230, .8))]
    if houses:
        for i, (w, h, col) in enumerate(((190, 330, RED), (170, 260, YEL), (150, 210, MINT), (120, 170, STONE))):
            for a in (-1, 1): x = 540 + a * (610 - 128 * i); cl = (col, (STONE, PINK, RED, YEL)[i])[a > 0]; slab(c, x - w / 2, 650 - h, x + w / 2, 690, cl, sh=.8, sd=i + a); cut(c, [(x - w / 2 - 12, 656 - h), (x, 580 - h), (x + w / 2 + 12, 656 - h)], shade(cl, .4), sh=.6, sd=i + 5); [slab(c, x + b - 15, 690 - h + 80 * j, x + b + 15, 730 - h + 80 * j, GLASS, sh=.1, sd=6) for b in (-w * .22, w * .22) for j in range(int(h / 90))]
    slab(c, -60, 660, W + 60, H + 60, STONE2 if houses else GRASS, sh=.5, sd=8); cut(c, [(470, 662), (610, 662), (1330, H + 60), (-250, H + 60)], ROAD, sh=.4, sd=9, jit=0)
    pr = lambda z: 1 / (1 + z * 5.2)
    X = lambda z, l: 540 + l * 560 * pr(z); Y = lambda z: 660 + 900 * (pr(z) - .02) * .97
    for i in range(9): z0 = ((i - v * speed * 6) % 9) / 9; q, q2 = pr(z0), pr(z0 + .045); y0, y1 = Y(z0), Y(z0 + .045); (cut(c, [(540 - 11 * q, y0), (540 + 11 * q, y0), (540 + 11 * q2, y1), (540 - 11 * q2, y1)], LINE, sh=0, jit=0, sd=2) if y0 - y1 > 2 else None)
    P = []; cols = (RED, YEL, MINT, STONE, BLUE, PINK)
    for i in range(cars): P.append(((.06 + i / cars + v * speed) % 1.0, 1, i))
    for i in range(cars): P.append(((.82 - i / cars - v * speed * 1.0) % 1.0, 0, i))
    for z, away, i in sorted(P, reverse=True): l = (1 if away else -1) * sd * .52; w = (.9 if abs(sd) < 1 else 0); b = 5 * abs(math.sin(t * 9 + i)) * pr(z) if v else 0; back(c, X(z, l), Y(z) - b, 1.55 * pr(z), cols[(i + away * 2) % 6], front=not away, look=math.sin(t * 7 + i * 2), eyes=eyes)
def clock(c, x, y, r, mins, t=0):
    """mins: minutes after four."""
    disc(c, x, y, r * 1.12, BLUE2, 26, sh=1.6); disc(c, x, y, r, CREAM, 26, sh=.3); [line(c, [(x + r * .82 * math.cos(a), y + r * .82 * math.sin(a)), (x + r * .93 * math.cos(a), y + r * .93 * math.sin(a))], r * .05, NAVY) for i in range(12) for a in (i * math.pi / 6,)]
    m, h = math.radians(mins * 6 - 90), math.radians((4 + mins / 60) * 30 - 90); strip(c, x, y, x + r * .5 * math.cos(h), y + r * .5 * math.sin(h), r * .11, NAVY, r * .07, sh=.5); strip(c, x, y, x + r * .8 * math.cos(m), y + r * .8 * math.sin(m), r * .08, RED, r * .04, sh=.6); pin(c, x, y, r * .07)
# ---------- the shots ----------
def s_turn(c, t, u, d):
    """The odd thing first: two men turn a moose."""
    sheet(c, SKY, 'dots'); [pine(c, x, 1240, s, i) for i, (x, s) in enumerate(((90, 2.3), (300, 1.7), (800, 1.8), (1000, 2.4)))]; ridge(c, 1230, GRASS, 16, 700, 1, sd=3); a = .85; k = ease(clamp((t - a) / 1.7)); warn(c, 540, 640, 1.22, -math.cos(math.pi * k)); push = .10 * math.sin(t * 8) if 0 < k < 1 else 0
    worker(c, 210, 1540, 860, 0, look=(.7, -.7), mouth='flat', armR=(142 + 30 * push * 8, 14), armL=(120, 40) if k < 1 else (12, 20)); worker(c, 880, 1540, 860, 1, look=(-.7, -.7), mouth='grin' if k >= 1 else 'flat', armL=(142 - 30 * push * 8, 14), armR=(12, 20))
SWE = [(.30, 1.0), (.18, .90), (.10, .72), (.22, .62), (.24, .48), (.38, .36), (.44, .22), (.60, .08), (.78, 0), (.92, .05), (.98, .19), (.82, .24), (.74, .38), (.56, .50), (.58, .60), (.70, .66), (.62, .74), (.52, .78), (.52, .90), (.42, .92), (.36, 1.0)]
def sweden(c, x, y, h, col=BLUE, sh=1.8): w = h * .46; cut(c, [(x + (a - .5) * w, y + (b - .5) * h) for a, b in SWE], col, sh=sh, sd=4, jit=1)
def s_sides(c, t, u, d):
    """The whole country, over the line."""
    tt = t + T('s_sides'); sheet(c, ROAD, 'salt'); [slab(c, 526, 60 + ((190 * i + 60 * t) % 1900) - 100, 554, 60 + ((190 * i + 60 * t) % 1900), LINE, sh=0, sd=2) for i in range(10)]; q = ease(clamp((tt - A(hook, 'about')) / 1.0)); x = lerp(290, 750, q); y = 740 - 60 * math.sin(q * math.pi); sweden(c, x, y, 1000); [strip(c, x + 14 + a, y - 470 + 300 * i + abs(a) * .2, x + 14 + a, y - 200 + 300 * i, 0.1, YEL) for a in () for i in ()]; label(c, 'SWEDEN', x - 40, y + 130, 100, YEL, BLUE2, -.02)
    [strip(c, x + a * 330, y + 660, x + a * 190, y + 420, 110, (RED, MINT)[a > 0], 96, sh=1.2) for a in (-1, 1)]; [disc(c, x + a * 176, y + 396, 62, SKINS[(0, 4)[a > 0]], 12, sh=.9) for a in (-1, 1)]
def s_left(c, t, u, d): street(c, t, -1, t + .6); label(c, 'LEFT', 250, 420, 150, YEL, NAVY, -.05, sh=1.4)
def flagpole(c, x, y, s, base, cross, inner=None):
    slab(c, x - 100 * s, y - 62 * s, x + 100 * s, y + 62 * s, base, sh=.9, sd=2); [slab(c, *p, cross, sh=0, sd=3) for p in ((x - 50 * s, y - 62 * s, x - 14 * s, y + 62 * s), (x - 100 * s, y - 18 * s, x + 100 * s, y + 18 * s))]
    if inner: [slab(c, *p, inner, sh=0, sd=3) for p in ((x - 41 * s, y - 62 * s, x - 23 * s, y + 62 * s), (x - 100 * s, y - 9 * s, x + 100 * s, y + 9 * s))]
def top(c, x, y, s, col, rot=0, wheel=-1, folks=False):
    """A car from above, nose up. wheel: which side the driver sits on."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); [slab(c, a - 14, b - 34, a + 14, b + 34, COAL, sh=.3, sd=2) for a in (-88, 88) for b in (-110, 110)]; cut(c, [(-70, -196), (70, -196), (88, -150), (90, 150), (74, 194), (-74, 194), (-90, 150), (-88, -150)], col, sh=1.2, sd=3); cut(c, [(-70, -84), (70, -84), (60, -34), (-60, -34)], GLASS, sh=.1, sd=4); cut(c, [(-62, 130), (62, 130), (68, 158), (-68, 158)], GLASS, sh=.1, sd=5)
    if folks:
        slab(c, -72, -34, 72, 126, shade(col, .45), sh=0, sd=6); disc(c, wheel * 36, -22, 30, COAL, 14, sh=.4); disc(c, wheel * 36, -22, 20, shade(col, .45), 12, sh=0); [disc(c, a * 36, 44, 30, cc, 12, sh=.6) for a, cc in ((wheel, BROWN), (-wheel, rgb('C9973F')))]
    else: slab(c, -58, -30, 58, 126, shade(col, -.2), sh=.3, sd=6)
    c.restore()
def s_neigh(c, t, u, d):
    """Three neighbours on the right, and one."""
    tt = t + T('s_neigh'); sheet(c, STONE, 'grid'); q = [clamp((tt - A(left, 'all') - .16 * i) / .2) for i in range(3)]
    for i, (nm, f) in enumerate((('NORWAY', (RED, WHITE, BLUE2)), ('DENMARK', (RED, WHITE, None)), ('FINLAND', (WHITE, BLUE, None)), ('SWEDEN', (BLUE, YEL, None)))):
        x = 185 + 237 * i; slab(c, x - 96, 520, x + 96, 1360, ROAD, sh=1, sd=i); [slab(c, x - 5, 540 + 118 * j, x + 5, 600 + 118 * j, LINE, sh=0, sd=2) for j in range(7)]; flagpole(c, x, 290, .98, *f); ink(c, nm, x, 440, 56, NAVY)
        way = -1 if i == 3 else 1
        for j in range(2): yy = 1300 - ((t * 330 + 420 * j + 130 * i) % 840); c.save(); c.rectangle(x - 96, 520, 192, 840); c.clip(); top(c, x + way * 48, yy, .44, (RED, MINT, PINK, YEL)[i]); c.restore()
    c.new_path(); c.arc(896, 940, 0, 0, 7)
def s_wheel(c, t, u, d):
    """Driver in the gutter."""
    tt = t + T('s_wheel'); sheet(c, ROAD, 'salt'); slab(c, -60, -60, 190, H + 60, GRASS, sh=.9, sd=2); slab(c, 176, -60, 216, H + 60, STONE, sh=.6, sd=3); [slab(c, 860, ((260 * i + 420 * t) % 2080) - 160, 890, ((260 * i + 420 * t) % 2080), LINE, sh=0, sd=4) for i in range(8)]; [disc(c, 90, ((520 * i + 420 * t) % 2080) - 100, 46, GRASS2, 10, sh=.6, sd=i) for i in range(4)]; top(c, 500, 760 + 6 * math.sin(t * 13), 2.5, RED, folks=True); k = popk(tt, A(left, 'steering')); (arrow(c, 250, 560, 210, 110, YEL, .5) if k else None); tag(c, 'DRIVER', 270, 420, 92, k, CREAM, NAVY, -.05)
def s_over(c, t, u, d):
    """The passenger as an instrument."""
    tt = t + T('s_over'); sheet(c, SKY, 'dots'); ridge(c, 700, PINE, 60, 260, 1, sd=3); slab(c, -60, 760, W + 60, H + 60, GRASS, sh=.5, sd=2); cut(c, [(330, 762), (750, 762), (1500, H + 60), (-420, H + 60)], ROAD, sh=.4, sd=9, jit=0); [cut(c, [(540 + 0 * y, y), (556, y), (560, y + 70), (536, y + 70)], LINE, sh=0, jit=0, sd=2) for y in range(1000, 1900, 170)]
    slab(c, 70, 330, 560, 1010, WOOD, sh=1.6, sd=4, tex='lines'); slab(c, 60, 990, 570, 1040, COAL, sh=.8, sd=5); [slab(c, a, 1030, a + 70, 1120, COAL, sh=.5, sd=6) for a in (90, 470)]; label(c, 'TIMBER', 315, 640, 110, CREAM, WOOD2, 0)
    lean = out_back(clamp((tt - A(left, 'overtake')) / .3)); face(c, lerp(470, 640, lean), 960 + 6 * math.sin(t * 8), 92, SKINS[4], hair='long', haircol=rgb('C9973F'), look=(.4, -.4), mouth='o'); back(c, 330, 1350 + 4 * math.sin(t * 20), 1.75, RED); hx = lerp(480, 690, lean); strip(c, 500, 1130, hx + 30, 1000, 60, MINT, 50, sh=.8); strip(c, hx + 30, 1000, hx - 10, 900, 50, MINT, 44, sh=.8); disc(c, hx - 16, 890, 34, SKINS[4], 11, sh=.6)
    if tt > A(left, 'asked'): back(c, 860, 1000 + 60 * (tt - A(left, 'asked')), .72 + .25 * (tt - A(left, 'asked')), YEL, front=True)
def s_vote(c, t, u, d):
    """Eighty three to seventeen, near enough."""
    tt = t + T('s_vote'); sheet(c, MINT, 'dots'); a = A(vote, '83') - .05; slab(c, -60, 1190, W + 60, H + 60, WOOD, sh=1, sd=3, tex='lines')
    n = 2 + int(23 * clamp(t / 1.5))
    for i in range(n): x, y = 340 + 88 * ((i * 7) % 5 - 2), 1160 - 21 * i; c.save(); c.translate(x, y); c.scale(1.25, 1.25); c.rotate(.12 * math.sin(i * 3.1)); slab(c, -92, -26, 92, 26, CREAM, sh=.7, sd=i); ink(c, 'NEJ', 0, 19, 48, RED); c.restore()
    for i in range(min(5, n // 3)): x, y = 850 + 24 * math.sin(i * 4), 1160 - 46 * i; c.save(); c.translate(x, y); c.scale(1.25, 1.25); c.rotate(.1 * math.sin(i * 2.3)); slab(c, -92, -26, 92, 26, CREAM, sh=.7, sd=i); ink(c, 'JA', 0, 19, 48, PINE); c.restore()
    tag(c, '83% NO', 540, 440, 210, popk(tt, a), RED, CREAM, -.03, sh=1.5)
def s_parl(c, t, u, d):
    """Eight years go by on a door."""
    tt = t + T('s_parl'); sheet(c, STONE, 'grid'); slab(c, 170, 330, 910, 1360, STONE2, sh=1.4, sd=2); cut(c, [(120, 340), (540, 130), (960, 340)], STONE2, sh=1.2, sd=3); ink(c, 'PARLIAMENT', 540, 306, 70, BROWN); slab(c, 300, 430, 780, 1360, NAVY, sh=.2, sd=4); o = ease(clamp((tt - A(vote, 'parliament')) / .3)); [slab(c, 540 + (0 if a > 0 else -240 * (1 - .7 * o)) + (240 * .7 * o * 0), 430, 540 + (240 * (1 - .7 * o) if a > 0 else 0), 1360, WOOD, sh=1, sd=5) for a in (-1, 1) if o < .02]
    if o >= .02: [slab(c, *p, WOOD, sh=1, sd=5) for p in ((250, 410, 322, 1380), (758, 410, 830, 1380))]
    y = 1955 + int(8 * clamp((tt - T('s_parl')) / max(.4, A(vote, 'parliament') - T('s_parl') - .15))); label(c, str(y), 540, 560 if o < .02 else 480, 150, CREAM, NAVY, .02 * math.sin(y))
    if o < .02: [pin(c, 540 + a * 30, 930, 16) for a in (-1, 1)]
    k = out_back(clamp((tt - A(vote, 'yes') + .12) / .25), 1.5) if tt > A(vote, 'yes') - .12 else 0; strip(c, 540, 1500, 540, lerp(1400, 1000, k), 110, COAL, 96, sh=1.2) if o >= .02 else None
    if k: disc(c, 540, 990, 62, SKINS[0], 12, sh=.8); label(c, 'YES', 540, 850, 210, CREAM, PINE, -.05, sh=1.5)
def s_doors(c, t, u, d):
    """Cut along the dotted line."""
    sheet(c, YEL, 'dots'); slab(c, -60, 1200, W + 60, H + 60, ROAD, sh=.8, sd=3); k = clamp(t / (d * .8)); bus(c, 540, 1190, 1.16, 0, t=t); X0, X1, Y0, Y1 = 412, 668, 745, 1128; pts = [(X0, Y1), (X0, Y0), (X1, Y0), (X1, Y1)]; line(c, pts, 9, WHITE, dash=[4, 24]); L_ = [(0, 0), (383, 1), (639, 2), (1022, 3)]; dd = 1022 * k
    i = 0 if dd < 383 else 1 if dd < 639 else 2; q = (dd - L_[i][0]) / (L_[i + 1][0] - L_[i][0]); sx, sy = lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q); line(c, pts[:i + 1] + [(sx, sy)], 14, NAVY); r = (-math.pi / 2, 0, math.pi / 2)[i]; a = .28 + .24 * math.sin(t * 22)
    c.save(); c.translate(sx, sy); c.rotate(r)
    for z in (-1, 1): c.save(); c.rotate(z * a); cut(c, [(-10, -10), (120, -4), (126, 4), (-10, 12)], GREY, sh=.8, sd=2); strip(c, -10, 0, -96, 0, 20, RED, sh=.8); disc(c, -126, 0, 42, RED, 14, sh=.8); disc(c, -126, 0, 22, BLUE, 12, sh=0); c.restore()
    pin(c, 0, 0, 12); c.restore(); tag(c, 'NEW DOOR', 540, 480, 150, popk(t, .1), CREAM, NAVY, -.03, sh=1.4)
def roadsign(c, x, y, s, k):
    c.save(); c.translate(x, y); c.scale(s, s); r = k % 6
    if r == 0: disc(c, 0, 0, 74, RED, 22, sh=.8); disc(c, 0, 0, 54, YEL, 20, sh=0)
    if r == 1: cut(c, [(-84, -70), (84, -70), (0, 78)], RED, sh=.8, sd=2); cut(c, [(-54, -52), (54, -52), (0, 42)], YEL, sh=0, sd=3)
    if r == 2: disc(c, 0, 0, 74, BLUE, 22, sh=.8); arrow(c, 0, 0, 100, 60, WHITE, math.pi, sh=0)
    if r == 3: slab(c, -90, -44, 90, 44, YEL, sh=.8, sd=4); ink(c, '50', 0, 28, 74, NAVY)
    if r == 4: disc(c, 0, 0, 74, RED, 22, sh=.8); slab(c, -50, -14, 50, 14, WHITE, sh=0, sd=5)
    if r == 5: slab(c, -70, -70, 70, 70, BLUE, sh=.8, sd=6); ink(c, 'P', 0, 48, 130, WHITE)
    c.restore()
def s_signs(c, t, u, d):
    """Somebody has to carry them."""
    tt = t + T('s_signs'); sheet(c, SKY2, 'dots'); ridge(c, 1160, GRASS, 14, 700, 1, sd=3); x = lerp(330, 640, u); w = math.sin(t * 9); worker(c, x, 1390, 800, 1, look=(.5, 0), mouth='flat', walk=.7 * w, armL=(158, 6), armR=(158, 6)); [roadsign(c, x + 70 * math.sin(i * 2.6) + 10 * math.sin(t * 5 + i * .3) * i * .3, 640 - 62 * i, 1.05, i) for i in range(9)]; tag(c, '360,000', 540, 1200, 220, popk(tt, A(work, '360,000') - .05), CREAM, RED, -.03, sh=1.6)
def s_song(c, t, u, d):
    """Three haircuts and a chorus."""
    sheet(c, PINK, 'dots'); [strip(c, 540, 700, 540 + 1400 * math.cos(a), 700 + 1400 * math.sin(a), 20, YEL, 190, sh=.2) for a in [i * .628 + .25 * math.floor(t * 4) for i in range(10)]]; slab(c, -60, 1210, W + 60, H + 60, RED2, sh=1, sd=3); b = 14 * abs(math.sin(t * 11))
    for i, x in enumerate((220, 540, 860)):
        h = doll(c, x, 1330 - (b if i % 2 else 14 - b), 900, skin=SKINS[(0, 4, 0)[i]], coat=BLUE2, legs=COAL, tie=YEL, hair='short', haircol=(BROWN, rgb('C9973F'), COAL)[i], mouth='talk' if (int(t * 8) + i) % 2 else 'smile', armL=(44, 80 + 10 * math.sin(t * 22)), armR=(100, -14), lean=.04 * math.sin(t * 11 + i)); c.save(); c.translate(x, 960 - (b if i % 2 else 14 - b)); c.rotate(-.35); disc(c, -40, 0, 92, (RED, YEL, MINT)[i], 14, ry=74, sh=1); slab(c, 30, -16, 300, 16, WOOD2, sh=.7, sd=4); slab(c, 290, -30, 360, 30, WOOD2, sh=.6, sd=5); disc(c, -40, 0, 22, COAL, 11, sh=.1); c.restore()
        if i != 1: pass
    label(c, 'KEEP TO THE RIGHT', 540, 330, 118, CREAM, NAVY, -.02, sh=1.3)
def pants(c, x, y, s, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-150, -90), (150, -90), (170, 40), (150, 150), (40, 160), (0, 70), (-40, 160), (-150, 150), (-170, 40)], col, sh=1.2, sd=2); slab(c, -152, -100, 152, -66, shade(col, .16), sh=.2, sd=3); c.restore()
def s_pants(c, t, u, d):
    """On the line, in public."""
    tt = t + T('s_pants'); sheet(c, SKY, 'dots'); cloud(c, 230, 330, .8); ridge(c, 1230, GRASS, 16, 700, 1, sd=3); [strip(c, x, 1300, x, 560, 34, WOOD2, sh=.8) for x in (90, 990)]; sw = .07 * math.sin(t * 4); line(c, [(90, 600), (540, 640), (990, 600)], 8, WOOD2); k = 1
    pants(c, 540, 760, 1.65, WHITE, sw); c.save(); c.translate(540, 760); c.rotate(sw); q = popk(tt, A(work, 'big') - .05); (disc(c, 0, 40, 96 * q, BLUE, 20, sh=.3), ink(c, 'H', 0, 40 + 56 * q, 150 * q, YEL)) if q else None; c.restore(); [pants(c, x, 700, .62, cc, sw * 1.6) for x, cc in ((210, YEL), (870, PINK))]; [ink(c, 'H', x, 740, 80, BLUE2) for x in (210, 870)]; [strip(c, x, y - 34, x, y + 30, 16, WOOD, sh=.4) for x, y in ((330, 626), (750, 626), (160, 612), (260, 616), (820, 616), (920, 612))]
def s_h(c, t, u, d):
    """H."""
    tt = t + T('s_h'); sheet(c, STONE, 'grid'); strip(c, 540, 900, 540, 1700, 46, GREY2, sh=1); a = [(540 + 390 * math.cos(math.pi / 6 + i * math.pi / 3), 700 + 390 * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(6)]; cut(c, a, BLUE, sh=1.8, sd=2, jit=1); letters(c, 'H', 540, 900, 520, YEL, .8); k = popk(tt, A(work, 'höger') - .04); tag(c, 'HÖGER', 540, 1050, 150, k, CREAM, NAVY, -.02, sh=1.3)
    k = popk(tt, A(work, 'right') - .04)
    if k: c.save(); c.translate(540, 1232); c.scale(k, k); arrow(c, 230, 0, 300, 170, RED); label(c, 'RIGHT', -120, 0, 150, CREAM, NAVY, .02); c.restore()
def s_flip(c, t, u, d):
    """The moose changes direction, by screwdriver."""
    tt = t + T('s_flip'); sheet(c, SKY, 'dots'); [pine(c, x, 1010, s, i) for i, (x, s) in enumerate(((60, 1.9), (230, 1.4), (980, 1.8)))]; slab(c, -60, 1000, W + 60, H + 60, GRASS, sh=.6, sd=3); cut(c, [(330, 1002), (420, 1002), (760, H + 60), (-300, H + 60)], ROAD, sh=.4, sd=9, jit=0); k = ease(clamp((tt - A(moose, 'flipped') + .2) / .6)); warn(c, 600, 640, .98, -math.cos(math.pi * k)); side(c, 170, 1330, .74, YEL, t, True, who=lambda c: (face(c, -40, -168, 30, SKINS[0], hair='short', mouth='flat'))); worker(c, 880, 1490, 860, 0, look=(-.6, -.6), armL=(140, 30 + 24 * math.sin(t * 9)), armR=(12, 20), mouth='smile')
    if tt > A(moose, 'dangerous') - .1: q = popk(tt, A(moose, 'dangerous') - .1); c.save(); c.translate(825, 380); c.scale(q, q); arrow(c, 0, 0, 300, 150, RED, math.pi); label(c, 'FROM HERE', -10, -140, 76, CREAM, NAVY, .02); c.restore()
def s_told(c, t, u, d):
    """The one concerned."""
    tt = t + T('s_told'); sheet(c, SKY2, 'dots'); [pine(c, x, 1180, s, i) for i, (x, s) in enumerate(((60, 2.6), (250, 2.0), (1010, 2.7)))]; ridge(c, 1170, GRASS, 16, 700, 1, sd=3); warn(c, 850, 470, .60, 1, True); bigmoose(c, 420, 1370, 1.5, True, head=-.05 + .05 * math.sin(t * 2), step=0); k = popk(tt, A(moose, 'told')); tag(c, '?', 290, 420, 230, k, CREAM, NAVY, .06 * math.sin(t * 5), sh=1.3)
def s_ten(c, t, u, d): sheet(c, DAWN2, 'dots'); [slab(c, x, 1100 - h, x + 190, H, shade(BLUE2, .1), sh=.8, sd=i) for i, (x, h) in enumerate(((-40, 200), (160, 330), (690, 380), (890, 240)))]; slab(c, 420, 700, 660, H, STONE2, sh=1, sd=6); clock(c, 540, 660, 330, lerp(49.2, 50, clamp(t / 1.2)), t); label(c, 'SEPT. 3', 540, 1170, 120, CREAM, NAVY, -.02, sh=1.2)
def s_halt(c, t, u, d):
    """Everything on wheels."""
    tt = t + T('s_halt'); q = A(stop, 'stops') + .10; street(c, t, -1, min(tt, q) - q + 2.4, dawn=True, speed=.10); k = popk(tt, A(stop, 'stops')); tag(c, 'STOP', 540, 360, 220, k, RED, CREAM, -.03, sh=1.5)
    if k: clock(c, 900, 200, 90, 50)
V0 = 0
def s_cross(c, t, u, d):
    """And now over there."""
    street(c, t, lerp(-1, 1, ease(clamp((t - .12) / (d - .35)))), 2.4, dawn=True, speed=.10, eyes=True); clock(c, 900, 200, 90, lerp(50, 53, u))
def s_wait(c, t, u, d):
    """Ten minutes is a long time."""
    sheet(c, DAWN, 'dots'); slab(c, -60, 1210, W + 60, H + 60, ROAD, sh=.8, sd=3); hourglass(c, 540, 900, 1.9, lerp(.4, 1, u)); [slab(c, a, 1230, a + 120, 1250, LINE, sh=0, sd=4) for a in range(-40, 1100, 220)]; worker(c, 160, 1360, 820, 2, look=(.7, .1), armR=(20, 118), mouth='flat', blink=int(t * 3) % 4 == 3); worker(c, 930, 1360, 820, 0, look=(-.7, -.1), armL=(24, 30), armR=(24, 30), mouth='o' if u > .4 else 'flat'); clock(c, 540, 380, 170, lerp(53, 59.6, u))
def s_go(c, t, u, d):
    """The other side of the mirror."""
    street(c, t, 1, 2.4 + max(0, t - (GO - T('s_go'))) * 2.2, dawn=False, speed=.10); tt = t + T('s_go'); clock(c, 540, 300, 190, 60) if tt < GO else tag(c, 'GO!', 540, 330, 300, popk(tt, GO), YEL, NAVY, .03, sh=1.6)
def s_fear(c, t, u, d):
    """Prepared for the worst."""
    sheet(c, SKY, 'dots'); [pine(c, x, 1120, s, i) for i, (x, s) in enumerate(((100, 2.0), (960, 2.2)))]; slab(c, -60, 1110, W + 60, H + 60, ROAD, sh=.8, sd=3); x = lerp(500, 580, u); b = 6 * math.sin(t * 7); side(c, x, 1330 + b * .3, 1.75, MINT, t * .5, True, who=lambda c: face(c, -36, -170, 32, SKINS[0], hair='short', hat='hard', hatcol=RED, mouth='gasp', look=(.8 * math.sin(t * 5), 0), lamp=0))
    for px, py, w, h, r, cl in ((x + 470, 1200, 110, 270, .05, PINK), (x - 470, 1200, 110, 270, -.05, STONE), (x + 30, 872, 380, 100, .02, PINK), (x + 330, 1048, 210, 90, .10, STONE), (x - 330, 1048, 200, 90, -.10, YEL)): c.save(); c.translate(px, py + b); c.rotate(r); slab(c, -w / 2, -h / 2, w / 2, h / 2, cl, sh=1.2, sd=int(w), tex='lines'); [pin(c, a * w * .28, q * h * .28, 7) for a in (-1, 1) for q in (-1, 1)]; c.restore()
    strip(c, x - 420, 1090, x + 420, 1090, 16, WOOD2, sh=.6)
BARS = ((1966, 1313), (1967, 1077), (1968, 1262))
def bars(c, k, hi=None, y0=1180):
    """Drawn to scale from nothing."""
    for i, (y, n) in enumerate(BARS):
        if k[i] <= 0: continue
        x = 250 + 290 * i; h = n * .48 * ease(k[i]); slab(c, x - 100, y0 - h, x + 100, y0, (GREY2, PINE, GREY2)[i], sh=1.1, sd=i); ink(c, str(y), x, y0 + 84, 78, NAVY); (ink(c, f'{n:,}', x, y0 - h - 22, 76, NAVY) if k[i] > .9 else None)
    line(c, [(110, y0), (970, y0)], 8, NAVY)
def s_fewer(c, t, u, d): tt = t + T('s_fewer'); a = A(safe, '236'); sheet(c, CREAM, 'grid'); bars(c, (1, clamp((tt - a + .1) / .5), 0)); (label(c, '236 FEWER', 690, 370, 130, PINE, CREAM, 0, sh=1.2) if tt > a + .1 else None); ink(c, 'KILLED ON SWEDISH ROADS', 540, 220, 66, NAVY)
def s_sure(c, t, u, d): street(c, t, 1, t * .5 + 1.2, eyes=True, speed=.06); [tag(c, '?', x, y, 110, popk(t, .2 + .25 * i), CREAM, NAVY, .1 * math.sin(t * 4 + i)) for i, (x, y) in enumerate(((250, 760), (820, 720), (540, 420)))]
def s_used(c, t, u, d):
    """One hand on the wheel."""
    sheet(c, SKY, 'dots'); [pine(c, (x - 260 * t) % 1500 - 200, 900, 1.6, i) for i, x in enumerate((100, 520, 940, 1300))]; slab(c, -60, 890, W + 60, H + 60, GRASS, sh=.5, sd=2); [cut(c, [(0, 1180), (0, 330), (120, 250), (960, 250), (1080, 330), (1080, 1180), (1010, 1180), (930, 330), (150, 330), (70, 1180)], RED, sh=1.2, sd=3)]; doll(c, 540, 1660, 1120, skin=SKINS[0], coat=BLUE, legs=COAL, hair='short', haircol=rgb('C9973F'), mouth='o' if .3 < u < .9 else 'flat', blink=.25 < u < .95, armL=(30, 70), armR=(150 if u > .2 else 30, -112 if u > .2 else 60)); slab(c, -60, 1130, W + 60, H + 60, RED2, sh=1.2, sd=4); disc(c, 400, 1270, 190, COAL, 24, ry=130, sh=1.2); disc(c, 400, 1270, 152, RED2, 22, ry=98, sh=0); strip(c, 230, 1270, 570, 1270, 30, COAL, sh=.4)
def s_back(c, t, u, d): tt = t + T('s_back'); sheet(c, CREAM, 'grid'); bars(c, (1, 1, clamp((tt - A(end, 'number')) / .7))); ink(c, 'KILLED ON SWEDISH ROADS', 540, 220, 66, NAVY)
def s_still(c, t, u, d):
    """The safest driver in Sweden."""
    sheet(c, SKY, 'dots'); cut(c, [(60, 1200), (150, 420), (930, 420), (1020, 1200)], RED, sh=1.4, sd=3); cut(c, [(150, 1120), (224, 500), (856, 500), (930, 1120)], GLASS, sh=.2, sd=4, jit=1); l = math.sin(t * 4.2); l = clamp(l * 2, -1, 1); face(c, 540 + 18 * l, 850, 200, SKINS[0], hair='short', haircol=rgb('C9973F'), mouth='flat', look=(l, 0), brow=-1, tilt=.05 * l); slab(c, -60, 1110, W + 60, H + 60, RED, sh=1.4, sd=5); [disc(c, x, 1290, 90, LINE, 18, sh=.8) for x in (140, 940)]; [disc(c, 540 + a * 150, 1110, 52, SKINS[0], 12, sh=.8) for a in (-1, 1)]; [slab(c, 380, 1230 + 34 * i, 700, 1246 + 34 * i, RED2, sh=0, sd=6) for i in range(4)]
def s_last(c, t, u, d):
    """It has found the sign, and it has an opinion."""
    tt = t + T('s_last'); sheet(c, SKY, 'dots'); [pine(c, x, 1240, s, i) for i, (x, s) in enumerate(((90, 2.3), (300, 1.7), (1000, 2.4)))]; ridge(c, 1230, GRASS, 16, 700, 1, sd=3); a = end.t1 - .40; k = ease(clamp((tt - a) / .62)); warn(c, 400, 640, 1.1, math.cos(math.pi * k)); x = lerp(1180, 860, ease(clamp(t / 1.1))); bigmoose(c, x, 1410, 1.18, False, step=math.sin(t * 9) * (t < 1.1), head=.12 * math.sin(math.pi * k) - .02)
SHOTS = [(0, s_turn), (A(hook, 'the') - .10, s_sides), (left.t0 - .06, s_left), (A(left, 'all') - .10, s_neigh), (A(left, 'and') - .10, s_wheel), (A(left, 'to') - .10, s_over), (vote.t0 - .06, s_vote), (A(vote, 'eight') - .10, s_parl), (work.t0 - .06, None), (A(work, 'new', 1) - .10, s_signs), (A(work, 'a') - .10, s_song), (A(work, 'even') - .10, s_pants), (A(work, 'h', 1) - .12, s_h), (moose.t0 - .06, s_flip), (A(moose, 'nobody') - .12, s_told),
         (stop.t0 - .06, s_ten), (A(stop, 'everything') - .10, s_halt), (A(stop, 'it') - .14, s_cross), (A(stop, 'it', 1) - .14, s_wait), (A(stop, 'five', 1) - .14, s_go), (safe.t0 - .06, s_fear), (A(safe, 'but') - .10, s_fewer), (A(safe, 'perhaps') - .10, s_sure), (end.t0 - .06, s_used), (A(end, 'and') - .10, s_back), (A(end, 'so') - .12, s_still), (A(end, 'which') - .12, s_last)]
SHOTS = [(a, f or s_doors) for a, f in SHOTS]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_left=(-1, 0), s_vote=(-1, 0), s_doors=(-1, 0), s_flip=(-1, 0), s_ten=(0, -1), s_fear=(1, 0), s_used=(1, 0)), frame=dict(col=ROAD2, inner=YEL, kind='cut', w=40))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd13.jpg', 7 if len(ids) * len(w) > 8 else 4, .26 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
