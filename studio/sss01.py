"""Uneasy Street, first Short: The House Across the Street. python3 sss01.py info | sheet .3,.8 | at t.. | render out.mp4 [t0 t1]"""
import sys, re
from ss_kit import *
PLAN = [('h1', .35, .45), ('h2', .10, .55), ('h3', .10, .85), ('h4', .10, .90), ('h5', .15, .60), ('h6', .10, .50), ('h7', .55, .25), ('h8', .55, 1.0), ('h9', .20, .70), ('h10', .10, .90), ('h11', .35, 2.4)]
L, TOTAL = timeline('sss01', PLAN, 0); TOTAL = round(TOTAL * 30) / 30; NOW = [0]
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, w, n=1): return [a for q, a, _ in L[key].words if norm(q) == w][n - 1]
S0, S1 = (lambda k: L[k].t0), (lambda k: L[k].t1)
def since(key, w=None, n=1): return NOW[0] - (A(key, w, n) if w else S0(key))
flick = lambda t: .90 + .10 * math.sin(t * 13) * math.sin(t * 5.3) - (.35 if (t * 1.7) % 3.1 < .05 else 0)
# ---------- the thing ----------
def tall(c, x, y, s, col, a=1, wave=None, t=0, head=0, side=1):
    """Tall, narrow, no face. x, y: the middle of the shoulders. wave: None = the arm hangs, 0..1 = how far it is up."""
    c.save(); c.translate(x, y); c.scale(s, s)
    blob(c, [(-92, 26), (-60, -14), (0, -30), (60, -14), (92, 26), (100, 200), (84, 520), (96, 1200), (-96, 1200), (-84, 520), (-100, 200)], col, a); taper(c, [(0, 0), (4, -60)], 44, 38, col, a); c.save(); c.translate(6, -78); c.rotate(head); blob(c, [(0, -196), (50, -170), (64, -108), (52, -40), (22, 6), (-18, 8), (-50, -36), (-64, -104), (-50, -170)], col, a); c.restore()
    taper(c, [(-side * 80, 40), (-side * 112, 270), (-side * 104, 520)], 46, 26, col, a); [taper(c, [(-side * 104, 510), (-side * (104 + 8 * (i - 1.5)), 600), (-side * (100 + 13 * (i - 1.5)), 700 - 10 * abs(i - 1.5))], 14, 5, col, a) for i in range(4)]
    if wave is None: taper(c, [(side * 80, 40), (side * 112, 270), (side * 104, 520)], 46, 26, col, a); [taper(c, [(side * 104, 510), (side * (104 + 8 * (i - 1.5)), 600), (side * (100 + 13 * (i - 1.5)), 700 - 10 * abs(i - 1.5))], 14, 5, col, a) for i in range(4)]
    else:
        k = ease(wave); sw = .22 * math.sin(t * 2.6) * k; ex, ey = side * lerp(112, 200, k), lerp(270, 190, k); an = lerp(math.pi / 2, -math.pi / 2 + .05 * side, k) + sw * .5; hx, hy = ex + math.cos(an) * 250 * side * (0 if k > .99 else 1) * .2 + math.sin(sw) * 160, ey + math.sin(an) * 290; taper(c, [(side * 80, 40), (ex, ey), (hx, hy)], 46, 26, col, a); hand(c, hx, hy, 1.0, an + sw, col, a, side)
    c.restore()
def hand(c, x, y, s, an, col, a=1, side=1):
    """Five fingers, each a little too long. an: where they point."""
    c.save(); c.translate(x, y); c.rotate(an + math.pi / 2); c.scale(s * side, s); oval(c, 0, -26, 30, 40, col, a)
    for i, (b, l) in enumerate(((-.42, 150), (-.16, 186), (.06, 194), (.30, 166))): q = b * 1.15; taper(c, [(-22 + 15 * i, -46), (-22 + 15 * i + math.sin(q) * l * .5, -46 - math.cos(q) * l * .5), (-22 + 15 * i + math.sin(q * .8) * l, -46 - math.cos(q * .8) * l)], 17, 6, col, a)
    taper(c, [(26, -14), (66, -44), (82, -96)], 18, 7, col, a); c.restore()
# ---------- the house ----------
UP = (540, 640)       # the upstairs window
def house(c, lit=0, day=False, paper=False, col=None):
    b, b2, r = (rgb('6E7D7D'), rgb('56656A'), rgb('3A4448')) if day else (rgb('223A45'), rgb('182C35'), rgb('0C171D'))
    poly(c, [(240, 1190), (240, 640), (540, 380), (840, 640), (840, 1190)], b); [rect(c, 240, y, 600, 3, b2) for y in range(560, 1190, 26)]; poly(c, [(190, 660), (540, 350), (890, 660), (862, 684), (540, 398), (218, 684)], r); rect(c, 700, 400, 56, 130, r)
    rect(c, 180, 930, 720, 26, r); poly(c, [(150, 934), (200, 880), (880, 880), (930, 934)], r); [rect(c, x, 950, 18, 240, b2) for x in (200, 420, 640, 862)]; rect(c, 150, 1180, 780, 30, r)
    rect(c, 470, 985, 130, 200, r); [(rect(c, x, 1000, 130, 120, mix(r, (0, 0, 0), .5)), [line(c, [(x - 12, 1012 + 36 * i), (x + 142, 1022 + 34 * i)], 22, b2, smooth=False) for i in range(3)]) for x in (280, 690)]; [rect(c, x, 610, 74, 110, mix(r, (0, 0, 0), .5)) for x in (330, 676)]; [line(c, [(x - 6, 620), (x + 80, 712)], 16, b2) for x in (330, 676)]
    x, y = UP; rect(c, x - 62, y - 92, 124, 184, r); rect(c, x - 50, y - 80, 100, 160, mix(rgb('05090C') if not day else rgb('1E272A'), LAMP, lit))
    if lit > 0: c.new_path(); c.rectangle(x - 50, y - 80, 100, 160); g = cairo.RadialGradient(x, y - 30, 6, x, y, 120); g.add_color_stop_rgba(0, *mix(LAMP, (1, 1, 1), .35), lit); g.add_color_stop_rgba(1, *LAMP2, lit); c.set_source(g); c.fill()
def panes(c, day=False): x, y = UP; k = rgb('0C171D') if not day else rgb('3A4448'); rect(c, x - 50, y + 14, 100, 6, k)
def tree(c, x, y, s, col, sd=1):
    r = random.Random(sd)
    def br(x, y, a, l, w, n):
        x2, y2 = x + math.cos(a) * l, y + math.sin(a) * l; taper(c, [(x, y), ((x + x2) / 2 + r.uniform(-14, 14), (y + y2) / 2), (x2, y2)], w, w * .62, col)
        if n: [br(x2, y2, a + r.uniform(-.75, .75), l * r.uniform(.62, .82), w * .6, n - 1) for _ in range(3 if n > 2 else 2)]
    br(x, y, -math.pi / 2 + .06, 230 * s, 46 * s, 5)
def street(c, t, lit=0, z=1.0, zx=540, zy=640, fig=None, paper=0, amt=1.0, fogk=1.0):
    """The house across the street. Everything in front of it is out of focus."""
    with Cam(c, t, z, zx, zy, amt):
        rect(c, -300, -300, W + 600, H + 600, vgrad([(0, N0), (.35, N2), (.62, N3), (.66, N1), (1, N0)])); layer(c, lambda x: (glow(x, 540, 900, 760, FOG, .55), [tree(x, a, 1200, b, rgb('1F3840'), s) for a, b, s in ((60, .9, 3), (1010, 1.05, 5))]), 9, .25, key='far')
        fog(c, t, .55 * fogk, 420, 1300, FOG, 2, 14); layer(c, lambda x: house(x), 1.6, .75, key='house0')
        if lit > 0:
            layer(c, lambda x: (glow(x, UP[0], UP[1], 620, LAMP2, .50), glow(x, UP[0], UP[1], 230, LAMP, .75)), 0, .25, lit, key='spill'); layer(c, lambda x: house(x, 1), 1.6, .75, lit, key='house1')
            c.save(); c.rectangle(UP[0] - 50, UP[1] - 80, 100, 160); c.clip()
            if fig: layer(c, fig, 1.2, 1.0, lit)
            c.restore(); panes(c)
            if paper: c.save(); c.translate(UP[0] + 4, UP[1] + 24); c.rotate(-.04); rect(c, -27, -34, 54, 68, rgb('E9D9B0')); mini(c, .054 * 1.0); c.restore()
            layer(c, lambda x: poly(x, [(500, 700), (580, 700), (860, 1330), (300, 1330)], vgrad([(0, (*LAMP, .30)), (1, (*LAMP, 0))], 700, 1330)), 30, .25, lit * .8, key='shaft')
        rect(c, -300, 1206, W + 600, 900, vgrad([(0, N2), (.2, N1), (1, N0)], 1206, 1920)); layer(c, lambda x: (rect(x, 0, 1262, W, 10, FOG, .5), [poly(x, [(500 + 6, 1330 + 120 * i), (580 - 6, 1330 + 120 * i), (592 + 14 * i, 1390 + 120 * i), (488 - 14 * i, 1390 + 120 * i)], FOG, .28) for i in range(4)], rect(x, 128, 1080, 12, 150, N0), rect(x, 96, 1060, 86, 46, N0), line(x, [(128, 1100), (90, 1120)], 6, N0)), 3, .5, key='road'); fog(c, t + 20, .62 * fogk, 1000, 1560, FOG, 5, 34)
def mini(c, s):
    """The drawing, far away."""
    c.save(); c.scale(s, s); line(c, [(-300, 200), (-300, -150), (0, -400), (300, -150), (300, 200), (-300, 200)], 46, rgb('27343C'), smooth=False); c.restore()
# ---------- her ----------
def herback(c, x, y, s, t, lamp_=0, wave=0, rim=FOG, arms=True):
    """From behind, close: we are in her room. x, y: the base of the neck."""
    br = 5 * math.sin(t * 1.5); c.save(); c.translate(x, y + br); c.scale(s, s)
    body = [(-70, -30), (-190, 40), (-292, 130), (-330, 340), (-350, 900), (350, 900), (330, 340), (292, 130), (190, 40), (70, -30)]; blob(c, body, vgrad([(0, mix(KNIT, N0, .45)), (.5, mix(KNIT, N0, .78)), (1, N0)], 0, 800)); [line(c, [(-300 + 24 * i, 180 + abs(i - 12) * 3), (-310 + 25 * i, 880)], 3, N0, .35) for i in range(26)]
    line(c, [(-80, -26), (-194, 40), (-296, 134), (-336, 346)], 9, rim, .55); line(c, [(80, -26), (194, 40), (296, 134), (336, 346)], 9, mix(rim, LAMP, lamp_), .55 + .3 * lamp_)
    if wave > 0:
        k = ease(wave); hx, hy = lerp(330, 392, k) + 26 * math.sin(t * 6.5) * k, lerp(520, -170, k); taper(c, [(286, 170), (lerp(330, 440, k), lerp(380, 190, k)), (hx, hy)], 120, 70, mix(KNIT, N0, .5)); taper(c, [(hx, hy + 30), (hx, hy - 30)], 52, 50, SKIND); [taper(c, [(hx - 26 + 17 * i, hy - 40), (hx - 38 + 25 * i + 8 * math.sin(t * 6.5), hy - 118 + 10 * abs(i - 1.5))], 19, 13, SKIND) for i in range(4)]; taper(c, [(hx - 24, hy - 14), (hx - 62, hy - 56)], 19, 13, SKIND)
    hair = [(-10, -400), (-120, -372), (-186, -270), (-196, -120), (-206, 40), (-170, 150), (-60, 176), (60, 172), (168, 146), (204, 36), (196, -120), (184, -272), (112, -374)]; blob(c, hair, HAIR); r = random.Random(4)
    for i in range(34): u = i / 33 * 2 - 1; line(c, [(u * 60, -392), (u * 170, -250), (u * 188 + r.uniform(-8, 8), -60), (u * 190 + r.uniform(-14, 14), 150)], 3.2, mix(HAIR, rim, r.uniform(.12, .42)), .8)
    line(c, [(-128, -366), (-192, -262), (-203, -110), (-211, 30)], 7, rim, .7); line(c, [(116, -370), (189, -262), (202, -110), (209, 30)], 7, mix(rim, LAMP, lamp_), .7 + .3 * lamp_); c.restore()
def frame_(c, t, z=1.0, col=N0):
    """Her own window frame, very close and soft."""
    layer(c, lambda x: (rect(x, -20, 0, 92, H, col), rect(x, W - 72, 0, 100, H, col), rect(x, 0, 0, W, 90, col), poly(x, [(70, 0), (190, 0), (150, 700), (168, 1500), (70, 1920)], mix(N1, col, .3), .96), [line(x, [(92 + 26 * i, 0), (84 + 20 * i, 800), (90 + 24 * i, 1700)], 7, col, .6) for i in range(4)]), 12, .25, key=('frame', col))
def herface(c, x, y, s, t, light=0, look=(0, 0), wide=0, warm=LAMP, mouth_=0, alpha=1):
    """From the front. Half of it belongs to the dark. light: how much of the yellow window falls on her."""
    br = 3 * math.sin(t * 1.5); c.save(); c.translate(x, y + br); c.scale(s, s); sk = mix(rgb('43595D'), mix(SKIN, warm, .30), light); sh = mix(rgb('1A2A30'), rgb('5B3D28'), light * .7)
    blob(c, [(0, -420), (-170, -380), (-262, -230), (-276, 0), (-290, 260), (-250, 430), (250, 430), (290, 260), (276, 0), (262, -230), (170, -380)], HAIR, alpha); blob(c, [(-84, 200), (-90, 400), (-300, 470), (-420, 560), (-460, 1100), (460, 1100), (420, 560), (300, 470), (90, 400), (84, 200)], mix(mix(KNIT, N0, .45), mix(KNIT, warm, .3), light * .5), alpha); blob(c, [(-80, 180), (-84, 380), (0, 440), (84, 380), (80, 180)], sh, alpha)
    f = [(0, -290), (-120, -262), (-184, -140), (-190, 20), (-160, 150), (-92, 252), (0, 296), (92, 252), (160, 150), (190, 20), (184, -140), (120, -262)]; g = cairo.LinearGradient(-190, 0, 190, 0); g.add_color_stop_rgba(0, *sh, alpha); g.add_color_stop_rgba(.42, *mix(sh, sk, .75), alpha); g.add_color_stop_rgba(.8, *sk, alpha); g.add_color_stop_rgba(1, *mix(sk, sh, .35), alpha); blob(c, f, g); c.save(); c.new_path(); curve(c, f); c.clip()
    for k in (-1, 1): oval(c, k * 82, -14, 70, 50, rgrad(k * 82, -14, 78, sh, .85)); oval(c, k * 112, 104, 62, 60, rgrad(k * 112, 104, 64, mix(sk, RUST, .45), .32))
    poly(c, [(-6, -20), (-34, 86), (0, 104), (8, 90), (10, -10)], sh, .38); oval(c, 0, 296, 120, 30, sh, .30); c.restore()
    for k in (-1, 1):
        ex = k * 82; o = lerp(24, 37, wide); bl = 1 if (t + .6) % 3.4 > .12 or wide > .5 else .12; o *= bl; e = [(ex - 50, 0), (ex - 22, -o), (ex + 16, -o), (ex + 50, -2), (ex + 20, o * .72), (ex - 20, o * .72)]; blob(c, e, mix(rgb('93A3A3'), rgb('F2E3C6'), light), alpha); c.save(); c.new_path(); curve(c, e); c.clip(); ix, iy = ex + look[0] * 20, look[1] * 12 - 2; oval(c, ix, iy, 24, 24, rgb('2A1D16'), alpha); oval(c, ix, iy, lerp(12, 7, wide), lerp(12, 7, wide), (0, 0, 0), alpha)
        if light > .1: rect(c, ix + 5, iy - 15, 10, 15, LAMP, light * alpha)
        oval(c, ex, -o - 8, 60, 16, (0, 0, 0), .38 * alpha); c.restore(); line(c, [(ex - 52, 1), (ex - 22, -o - 2), (ex + 16, -o - 2), (ex + 54, -3)], 8, (.02, .02, .03), alpha); line(c, [(ex - k * 34 - 18 * k * 0, -66 - 10 * wide), (ex, -78 - 12 * wide), (ex + k * 48, -62 - 4 * wide)], 13, HAIR, .92 * alpha)
    line(c, [(-20, 96), (-4, 106), (16, 97)], 6, sh, .9 * alpha); m = 18 * mouth_; blob(c, [(-46, 176), (-14, 166), (0, 171), (14, 166), (46, 176), (18, 192 + m), (-18, 192 + m)], mix(sk, RUST, .42), alpha); line(c, [(-46, 177), (0, 180), (46, 177)], 4 + m * .7, (.05, .02, .02), .9 * alpha)
    blob(c, [(-190, 60), (-206, -120), (-150, -290), (0, -348), (-2, -206), (-66, -196), (-130, -140), (-168, -30)], HAIR, alpha); blob(c, [(190, 60), (206, -120), (150, -290), (-6, -348), (-4, -206), (60, -200), (128, -146), (169, -30)], HAIR, alpha); [line(c, [(q * 30, -340), (q * 100, -240), (q * 176, -80), (q * 196, 120)], 3, mix(HAIR, FOG, .35), .6 * alpha) for q in (-1.05, -.9, .9, 1.05)]; c.restore()
# ---------- the drawing ----------
_wax = {}
def crayon(c, p, w, col, sd=1, passes=3):
    r = random.Random(sd)
    for _ in range(passes): line(c, [(x + r.uniform(-7, 7), y + r.uniform(-7, 7)) for x, y in p], w * r.uniform(.5, .9), col, .72, len(p) > 7)
def drawing(c):
    """Somebody has drawn it with children's crayons, and pressed too hard."""
    P = rgb('EADBB4'); rect(c, 0, 0, W, H, P); r = random.Random(1); K, B, G, Y = rgb('20262B'), rgb('2F5878'), rgb('41613A'), rgb('D79A2B')
    [crayon(c, [(60 + 34 * i, 1780), (76 + 34 * i, 1650 + r.uniform(-20, 20))], 12, G, i, 2) for i in range(29)]; crayon(c, [(170, 1690), (170, 760), (540, 420), (910, 760), (910, 1690), (170, 1690)], 22, K, 3, 4); crayon(c, [(110, 800), (540, 390), (970, 800)], 26, RUST, 5, 4); [crayon(c, [(200, 860 + 90 * i), (330, 852 + 90 * i)], 9, K, 40 + i, 1) for i in range(9)]; [crayon(c, [(780, 880 + 90 * i), (880, 872 + 90 * i)], 9, K, 60 + i, 1) for i in range(9)]; crayon(c, [(440, 1690), (440, 1480), (640, 1480), (640, 1690)], 18, K, 8, 3); circ_ = [(860 + 60 * math.cos(a * .7), 230 + 60 * math.sin(a * .7)) for a in range(11)]; crayon(c, circ_, 16, Y, 9, 3)
    crayon(c, [(330, 800), (750, 800), (750, 1330), (330, 1330), (330, 800)], 22, K, 11, 4); [crayon(c, [(345, 820 + 26 * i), (735, 828 + 26 * i)], 13, Y, 100 + i, 1) for i in range(20)]
    # behind
    for i in range(60): y = 836 + i * 8.1; w = (32 * math.sin(math.pi * clamp((y - 820) / 100)) + 6 if y < 912 else 13 if y < 930 else 42); crayon(c, [(628 - w + r.uniform(-8, 8), y), (628 + w + r.uniform(-8, 8), y + r.uniform(-26, 26))], 15, (.05, .05, .06), 200 + i, 2)
    crayon(c, [(660, 990), (716, 930), (712, 850)], 20, (.05, .05, .06), 300, 4); [crayon(c, [(712, 856), (690 + 13 * i, 806 + 5 * abs(i - 2))], 7, (.05, .05, .06), 310 + i, 3) for i in range(5)]
    # me
    crayon(c, [(478 + 46 * math.cos(a * .7), 1010 + 50 * math.sin(a * .7)) for a in range(11)], 13, K, 21, 3); [crayon(c, [(430 + 8 * i, 972 - 4 * i * (i < 6)), (424 + 9 * i, 1090)], 10, K, 30 + i, 2) for i in (0, 1, 2, 10, 11, 12)]; [oval(c, 462 + 32 * i, 1006, 6, 8, K) for i in (0, 1)]; line(c, [(458, 1030), (478, 1042), (498, 1030)], 7, RUST); [crayon(c, [(420 + r.uniform(-8, 8), 1100 + 15 * i), (538 + r.uniform(-8, 8), 1104 + 15 * i)], 13, B, 70 + i, 2) for i in range(15)]; crayon(c, [(424, 1120), (378, 1060), (372, 970)], 15, B, 90, 3); [crayon(c, [(372, 972), (356 + 11 * i, 936)], 6, K, 95 + i, 2) for i in range(4)]
def paper_(c, z, x, y, blur=0, a=1):
    """The drawing with the lamp behind it, zoomed to (x, y)."""
    if 'd' not in _wax: q = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); drawing(cairo.Context(q)); _wax['d'] = q
    def f(c2): c2.save(); c2.translate(CX, 830); c2.scale(z, z); c2.translate(-x, -y); c2.set_source_surface(_wax['d']); c2.paint(); c2.restore(); c2.set_operator(cairo.OPERATOR_MULTIPLY); c2.set_source(cairo_glow()); c2.paint(); c2.set_operator(cairo.OPERATOR_OVER)
    layer(c, f, blur, .5 if blur > 3 else 1.0, a)
def cairo_glow(): g = cairo.RadialGradient(CX, 800, 80, CX, 830, 1150); g.add_color_stop_rgb(0, 1, .93, .70); g.add_color_stop_rgb(.5, .80, .58, .30); g.add_color_stop_rgb(1, .16, .10, .06); return g
def binoc(c, t, k=1):
    """Two round holes and a shaking hand."""
    def m(x): rect(x, 0, 0, W, H, (0, 0, 0)); x.set_operator(cairo.OPERATOR_CLEAR); oval(x, 400, 820, 430, 560, (0, 0, 0)); oval(x, 690, 820, 430, 560, (0, 0, 0)); x.set_operator(cairo.OPERATOR_OVER)
    layer(c, m, 14, .25, k, key='bin')
# ---------- shots ----------
def s1(c, t, u, d):
    street(c, t, 0, lerp(1.0, 1.10, u)); layer(c, lambda x: herback(x, 540, 1560, .92, t), 7, .5); frame_(c, t); post(c, t)
def s1b(c, t, u, d): street(c, t + 4, 0, lerp(1.75, 1.95, u), 540, 760, amt=.8); post(c, t + 4)
def s2(c, t, u, d):
    k = since('h2', 'light') + .02; l = 0 if k < 0 else (1 if k > .42 else (.75 if (k < .07 or .16 < k < .24) else .12)); street(c, t + 8, l * flick(t), lerp(1.22, 1.30, u)); layer(c, lambda x: herback(x, 540, 1560, .92, t, l), 7, .5); frame_(c, t); post(c, t + 8)
def s3(c, t, u, d):
    w = clamp((since('h3', 'they') + .55) / .9); f = lambda x: tall(x, UP[0] - 13, UP[1] - 2, .185, (.03, .03, .035), 1, w if w > 0 else None, t, .10 * w); street(c, t + 12, flick(t), lerp(3.2, 5.2, ease(u)), 540, 640, f, amt=.35, fogk=.7); post(c, t + 12, vig=1)
def s4(c, t, u, d):
    """She waves. Look over her shoulder."""
    with Cam(c, t, lerp(1.0, 1.08, u), 540, 800, .7):
        rect(c, -100, -100, W + 200, H + 200, vgrad([(0, rgb('0A1318')), (.5, rgb('12232A')), (1, N0)])); layer(c, lambda x: (rect(x, 40, 300, 300, 1300, rgb('172A31')), rect(x, 62, 322, 256, 1300, rgb('213B43')), tall(x, 176, 560, .92, rgb('0A1318'), 1), rect(x, 740, 520, 300, 22, rgb('1B3038')), [rect(x, 760 + 44 * i, 430 + 9 * (i % 3), 34, 90 - 9 * (i % 3), rgb('223D46')) for i in range(6)]), 11, .5, key='room4'); herface(c, 540, 860, 1.02, t, .62 * flick(t), (.1, 0), .1)
        k = ease(ramp(t, .25, .8)); hx, hy = 880 + 34 * math.sin(t * 7) * k, lerp(1750, 1010, k); layer(c, lambda x: (taper(x, [(960, 2000), (hx + 20, hy + 260), (hx, hy + 60)], 190, 120, mix(KNIT, LAMP2, .25)), taper(x, [(hx, hy + 60), (hx, hy)], 86, 84, mix(mix(SKIN, LAMP, .30), N0, .22)), [taper(x, [(hx - 42 + 27 * i, hy - 10), (hx - 58 + 38 * i + 10 * math.sin(t * 7), hy - 142 + 16 * abs(i - 1.5))], 31, 21, mix(mix(SKIN, LAMP, .30), N0, .22)) for i in range(4)], taper(x, [(hx - 38, hy + 24), (hx - 100, hy - 40)], 31, 21, mix(mix(SKIN, LAMP, .30), N0, .22))), 2.4, .5)
    post(c, t + 16)
def s5(c, t, u, d):
    """Morning. The wire hangs."""
    with Cam(c, t, lerp(1.18, 1.05, u), 540, 800, .6):
        rect(c, -200, -200, W + 400, H + 400, vgrad([(0, rgb('8E9C9C')), (.6, rgb('A9B1AC')), (.64, rgb('66706C')), (1, rgb('3C4646'))])); layer(c, lambda x: [tree(x, a, 1220, b, rgb('6E7B7B'), s) for a, b, s in ((60, .9, 3), (1010, 1.05, 5))], 6, .5, key='dfar'); fog(c, t, .7, 300, 1300, rgb('BAC2BE'), 2, 12); layer(c, lambda x: house(x, 0, True), 1.4, .75, key='dhouse'); panes(c, True)
        rect(c, 948, 150, 26, 1130, rgb('3A4242')); rect(c, 870, 230, 190, 18, rgb('3A4242')); sw = 16 * math.sin(t * 1.3); line(c, [(880, 236), (800, 420), (742 + sw, 640), (726 + sw * 1.8, 820), (740 + sw * 2.2, 900)], 7, rgb('1C2222')); [line(c, [(740 + sw * 2.2, 898), (728 + 10 * i + sw * 2.4, 926)], 3, rgb('8A5A30')) for i in range(3)]; line(c, [(1040, 236), (1200, 300)], 6, rgb('1C2222'))
        rect(c, -200, 1206, W + 400, 900, vgrad([(0, rgb('707A76')), (1, rgb('2E3636'))], 1206, 1920)); layer(c, lambda x: [blob(x, [(a, 1330), (a + 24, 1190 - h), (a + 50, 1330)], rgb('4B5650')) for a, h in ((160, 0), (230, 40), (300, 10), (760, 30), (830, 60), (900, 20))], 2, .5, key='weeds'); fog(c, t + 9, .5, 1050, 1500, rgb('BAC2BE'), 5, 24)
    post(c, t + 20, vig=.6)
def s6(c, t, u, d): street(c, t + 24, flick(t), lerp(1.6, 3.6, ease(u)), 540, 640, None, 1, amt=.5, fogk=.8); (layer(c, lambda x: herback(x, 540, 1640 + 300 * u, .92, t, 1), 9, .5) if u < .55 else None); post(c, t + 24)
def look_(c, t, z, x, y, blur=0): j = (7 * math.sin(t * 9.1) + 5 * math.sin(t * 13.7), 7 * math.sin(t * 8.3 + 1) + 4 * math.sin(t * 15.1)); paper_(c, z, x + j[0] / z, y + j[1] / z, blur); binoc(c, t)
def s7(c, t, u, d):
    """Through the binoculars: the house, the window, me."""
    a, b, e = since('h7', 'house'), since('h7', 'window'), since('h7', 'waving'); m = since('h7', 'me')
    P = [(-99, 1.0, 540, 900), (A('h7', 'my') - .25, 1.0, 540, 940), (A('h7', 'my', 2) - .25, 1.75, 540, 1060), (A('h7', 'me') - .30, 3.1, 470, 1075)]; z, x, y = P[0][1:]; bl = 26 * (1 - ease(ramp(t, .25, .9)))
    for q in P[1:]: k = ease((NOW[0] - q[0]) / .45); z, x, y = lerp(z, q[1], k), lerp(x, q[2], k), lerp(y, q[3], k); bl += 9 * math.sin(math.pi * clamp((NOW[0] - q[0]) / .5))
    look_(c, t, z, x, y, bl); post(c, t + 28, vig=.5)
def s8(c, t, u, d): k = ease(ramp(t, .15, 1.5)); g = ease(ramp(t, 2.0, d)); look_(c, t, lerp(3.1, lerp(2.15, 3.3, g), k), lerp(470, lerp(570, 634, g), k), lerp(1075, lerp(1000, 885, g), k), 8 * math.sin(math.pi * clamp(t / 1.5)) * .6); post(c, t + 32, vig=.5)
def s9(c, t, u, d):
    """Her eyes. Nothing else moves."""
    with Cam(c, t, lerp(1.9, 2.1, u), 540, 850, .5): rect(c, -100, -100, W + 200, H + 200, rgb('05090C')); herface(c, 540, 800, 1.0, t, .55 * flick(t), (.75 * ease(ramp(t, .8, 1.15)) - .75 * ease(ramp(t, 1.5, 1.8)), .1), ease(ramp(t, .0, .3)), mouth_=.5)
    post(c, t + 36, vig=1)
def s10(c, t, u, d):
    k = since('h10', 'goes') + .12; l = flick(t) if k < 0 else (.15 if .05 < k < .11 else 0); street(c, t + 40, l, 1.25, 540, 640, None, 1); layer(c, lambda x: herback(x, 540, 1560, .92, t, l), 7, .5); frame_(c, t); post(c, t + 40, dark=.35 * ease(k / .5) if k > 0 else 0)
def glass(c, t, seen, wave, dark=0, push=0):
    """Her window at night is a mirror. seen: how well we can make out the room."""
    with Cam(c, t, 1 + .10 * push, 640, 760, .6):
        rect(c, -100, -100, W + 200, H + 200, vgrad([(0, rgb('0A141A')), (.5, rgb('101E25')), (1, N0)]))
        def room(x): glow(x, 180, 520, 560, LAMP2, .55); rect(x, 60, 640, 250, 24, rgb('20302F')); poly(x, [(110, 560), (150, 460), (236, 460), (272, 560)], rgb('8A6A33')); rect(x, 184, 560, 14, 82, rgb('20302F')); rect(x, 500, 230, 460, 1300, rgb('16282F')); rect(x, 526, 256, 408, 1280, vgrad([(0, rgb('4C7A80')), (1, rgb('1D363E'))], 256, 1400)); rect(x, 60, 300, 300, 10, rgb('1B2D33')); [rect(x, 70 + 40 * i, 214 + 8 * (i % 3), 30, 86 - 8 * (i % 3), rgb('1E3239')) for i in range(6)]
        layer(c, room, 5, .5, .25 + .75 * seen, key='mroom')
        layer(c, lambda x: tall(x, 672, 560, .86, rgb('03060A'), 1, wave, t, .14), 2.4, .5, clamp(.05 + seen * 1.25))
        herface(c, 330, 1050, .74, t, .22 + .12 * seen, (-.1 + .9 * ease(clamp((since('h11', 'waving') - .55) / .4)), -.35 * ease(clamp((since('h11', 'waving') - .55) / .4))), ease(clamp((since('h11') + .1) / .5)), warm=LAMP2, mouth_=.6 * ease(clamp((since('h11') + .1) / .5)), alpha=.93)
        layer(c, lambda x: [poly(x, [(a, 0), (a + 90, 0), (a - 500, H), (a - 590, H)], FOG, .10) for a in (700, 900, 1500)], 20, .25, key='streak')
    frame_(c, t)
def s11(c, t, u, d): glass(c, t, ease(ramp(since('h10', 'dark'), .1, 1.7)) * .55, None); post(c, t + 44, dark=.45 * (1 - ease(ramp(t, 0, 1.2))))
def s12(c, t, u, d):
    """Count the hands."""
    e = since('h11', 'isnt') - 1.35
    if e > 0:
        rect(c, 0, 0, W, H, (0, 0, 0)); k = ease(ramp(e, .12, .7)); 
        for i, s in enumerate(('UNEASY STREET', 'No. 11')): font(c, (104, 72)[i]); w = c.text_extents(s)[4]; c.move_to(CX - w / 2, 860 + 126 * i); c.set_source_rgba(*mix(LAMP, (1, 1, 1), .35), k * flick(t)); c.show_text(s)
        post(c, t + 48, grain=.6); return
    glass(c, t, .55 + .45 * ease(ramp(t, 0, 1.4)), clamp((t - .1) / 1.5), push=ease(ramp(t, 1.0, 4.4))); post(c, t + 48)
SHOTS = [(0, s1), (A('h1', 'since') - .1, s1b), (S0('h2') - .30, s2), (S0('h3') - .30, s3), (S0('h4') - .45, s4), (S0('h5') - .35, s5), (S0('h6') - .35, s6), (S0('h7') - .75, s7), (S0('h8') - .30, s8), (S0('h9') - .55, s9), (S0('h10') - .30, s10), (A('h10', 'and') - .35, s11), (S0('h11') - .45, s12)]
SHOTS = [(round(a * 30) / 30, f) for a, f in SHOTS]; STARTS = [a for a, _ in SHOTS] + [TOTAL]; CH = captions(L)
def draw(c, t):
    NOW[0] = t; i = max(k for k, a in enumerate(STARTS[:-1]) if a <= t + 1e-4); a, b = STARTS[i], STARTS[i + 1]; c.save(); SHOTS[i][1](c, t - a, clamp((t - a) / (b - a)), b - a); c.restore(); draw_caps(c, CH, t)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]; print(TOTAL)
    if m == 'sheet': w = [float(x) for x in sys.argv[2].split(',')]; stills(draw, [a + (b - a) * q for a, b in zip(STARTS, STARTS[1:]) for q in w], 'out/_ss.jpg', 6, .32, 92)
    if m == 'at': stills(draw, [float(x) for x in sys.argv[2:]], 'out/_ss.jpg', 4, .48, 92)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
