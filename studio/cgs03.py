"""Crooked Getaway CS03: Dillinger and the pistol that may have been wood, told as a police line-up of guns. The one that matters is number four.
python3 cgs03.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
from cg_kit import _now
G = .07
PLAN = [('hook', 0, .12), ('one', G, .12), ('two', G, .12), ('three', G, .14), ('jury', G, .14), ('work', G, .14), ('four', G, .16), ('line', G, .14), ('cost', .12, .22), ('end', G, .22)]
L, TOTAL = timeline('cgs03', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, one, two, three, jury, work, four, line_, cost, end = [L[k] for k, _, _ in PLAN]
def T_(l, i, k0): return l.at(i) - l.at(k0) + .06 if k0 is not None else l.at(i) - l.t0 + .06      # a word's time inside its shot
# ---------- things ----------
GUN = [(-160, -72), (188, -72), (202, -56), (202, -6), (44, -6), (22, 12), (-48, 12), (-86, 172), (-182, 172), (-150, 24), (-176, -8)]
def gunpath(c): c.new_path(); poly(c, GUN)
def pistol(c, x, y, s, kind='wood', rot=0, flip=False, eyes=False, polish=0, lw=8):
    """A shape, not a weapon anybody could name. kind: wash | wood | steel. polish 0..1: how far the blacking has come."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s); line(c, [(52, -8), (48, 44), (4, 58), (-44, 42)], 26, PAPER if kind == 'steel' else INK, smooth=True); line(c, [(52, -8), (48, 44), (4, 58), (-44, 42)], 13, COAL if kind == 'steel' else PAPER, smooth=True); line(c, [(10, 8), (2, 36)], 11, PAPER if kind == 'steel' else INK)
    ink(c, GUN, COAL if kind == 'steel' else PAPER, smooth=False, d=(-12, -10), lw=lw, j=.5, tone=kind != 'wash'); c.save(); gunpath(c); c.clip()
    if kind == 'wash': [(line(c, [(-190 + 26 * i, -76), (-190 + 26 * i, 16)], 7, INK), ) for i in range(16)]; [line(c, [(-190, 40 + 24 * i), (-60, 40 + 24 * i)], 7, INK) for i in range(6)]
    if kind == 'wood':
        for i in range(4): line(c, [(-190, -58 + 17 * i), (-90, -52 + 17 * i + 6 * (-1) ** i), (20, -60 + 17 * i), (120, -54 + 17 * i), (210, -58 + 17 * i)], 4, INK, smooth=True)
        for i in range(3): c.new_path(); c.save(); c.translate(-118, 96); c.scale(.62, 1); c.arc(0, 0, 14 + 17 * i, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if kind == 'steel': line(c, [(-160, -30), (202, -30)], 5, PAPER); [line(c, [(-140 + 15 * i, -66), (-140 + 15 * i, -36)], 6, PAPER) for i in range(5)]; tint(c, [(-140, 40), (-60, 40), (-90, 165), (-176, 165)], PAPER, 'hatch', .3, 13)
    if polish: r = 420 * polish; flat(c, [(220, -90), (220 - r, -90), (220 - r - 40, 40), (220 - r + 10, 190), (220, 190)], INK); line(c, [(150 - r * .6, -58), (180, -58)], 7, PAPER) if polish > .4 else None
    c.restore(); gunpath(c); c.set_source_rgb(*(PAPER if kind == 'steel' or polish > .9 else INK)); c.set_line_width(lw); c.stroke()
    if eyes:
        for ex in (88, 138): dot(c, ex, -40, 19, PAPER); ring(c, ex, -40, 19, 5, INK); dot(c, ex + 6, -39, 8, INK); line(c, [(ex - 20, -62 + (4 if ex < 100 else 0)), (ex + 20, -58)], 9, INK)
    c.restore()
def suspect(c, x, y, s, kind, n, t=0, walk=0, hat='fedora', eyes=True):
    """A gun that has to stand there with a number, like everybody else. x, y: the floor."""
    c.save(); c.translate(x, y); c.scale(s, s); b = 8 * abs(math.sin(t * 9)) if walk else 3 * math.sin(t * 2.4)
    for k in (-1, 1): f = -132 + k * 34 + walk * 34 * math.sin(t * 9 + (k > 0) * math.pi); line(c, [(-132 + k * 22, -120 - b), (f, -14)], 24, INK); line(c, [(-132 + k * 22, -120 - b), (f, -14)], 12, PAPER); ink(c, [(f - 26, 0), (f - 26, -26), (f + 14, -32), (f + 52, -10), (f + 52, 0)], INK, d=(-5, -5), lw=5)
    pistol(c, 0, -280 - b, 1, kind, eyes=eyes)
    c.save(); c.translate(-20, -350 - b); q = .62; ink(c, [(-78 * q, 0), (-70 * q, -90 * q), (-6 * q, -78 * q), (66 * q, -92 * q), (78 * q, 0)], INK, d=(-10, -8), lw=5); slab(c, -78 * q, -28 * q, 78 * q, 0, RED, d=None, lw=3); ink(c, [(-140 * q, 4), (0, -12), (140 * q, 4), (90 * q, 16), (-90 * q, 16)], INK, d=(-8, -6), lw=5); c.restore() if True else None
    line(c, [(40, -286 - b), (105, -190 - b), (170, -286 - b)], 5, INK); slab(c, 28, -196 - b, 182, -52 - b, INK, d=None, rim=True, lw=6); put(c, str(n), 105, -78 - b, 124, PAPER, font='Anton'); c.restore()
def wall(c, y=1330, light=1, x0=None):
    """The wall with the lines everybody is measured against."""
    rect(c, 0, 0, W, H, PAPER); [rect(c, 0, y - 150 * i, W, y - 150 * i + (9 if i % 2 == 0 else 4), INK) for i in range(1, 9)]; [put(c, f'{3 * i} IN', 60, y - 150 * i - 14, 40, INK, 'l') for i in range(1, 9)]
    rect(c, 0, y, W, H, INK); rect(c, 0, y, W, y + 10, RED)
def dimmed(c, x, r, y=900):
    """Everything but the spot is printed over."""
    c.save(); c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, W, H); poly(c, [(x - r * .35, 0), (x + r * .35, 0), (x + r, y + 440), (x - r, y + 440)]); c.clip(); rect(c, 0, 0, W, H, INK, .86); c.restore()
def wheel(c, x, y, r, a=0): disc(c, x, y, r, INK, d=(-r * .12, -r * .10), lw=6); dot(c, x, y, r * .62, PAPER); [line(c, [(x, y), (x + math.cos(a + i * math.pi / 5) * r * .6, y + math.sin(a + i * math.pi / 5) * r * .6)], r * .06, INK) for i in range(10)]; dot(c, x, y, r * .20, RED)
def ford(c, x, y, s, a=0, col=COAL, lamp=True, driver=False, star=True):
    """The sheriff's car from the side, nose to the right. x, y: the road under it."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = 7
    if lamp: beam(c, 486, -222, .10, .34, 1500)
    disc(c, -470, -190, 80, INK, d=(-8, -8), lw=6); disc(c, -470, -190, 40, PAPER, d=None, lw=5)
    ink(c, [(-450, -86), (-452, -230), (-416, -372), (-330, -440), (40, -440), (108, -410), (172, -276), (440, -262), (462, -240), (462, -86)], col, smooth=False, d=(-16, -14), lw=lw)
    for p in ([(-372, -290), (-340, -396), (-190, -396), (-190, -290)], [(-166, -290), (-166, -396), (30, -396), (74, -378), (112, -290)]): flat(c, p, PAPER); line(c, p + [p[0]], 6, INK)
    if driver: head(c, 10, -318, 40, hat='fedora', look=1); line(c, [(74, -290), (60, -330)], 8, INK)
    line(c, [(-178, -270), (-178, -96)], 5, PAPER); line(c, [(150, -262), (150, -100)], 5, PAPER); [line(c, [(210 + 26 * i, -220), (210 + 26 * i, -130)], 7, PAPER) for i in range(7)]; line(c, [(-440, -262), (440, -250)], 5, PAPER); line(c, [(-150, -232), (-122, -232)], 9, PAPER)
    if star: badge(c, -30, -178, 50)
    for wx in (-300, 330): ink(c, [(wx - 176, -70), (wx - 140, -170), (wx - 40, -216), (wx + 70, -200), (wx + 140, -120), (wx + 160, -66), (wx + 110, -70), (wx + 60, -140), (wx - 50, -146), (wx - 110, -70)], INK, d=(-12, -12), lw=lw)
    slab(c, -200, -84, 200, -56, INK, d=(0, -8), lw=6); [wheel(c, wx, -78, 82, a) for wx in (-300, 330)]; slab(c, 470, -110, 500, -76, PAPER, d=None, lw=5); disc(c, 470, -222, 34, PAPER, d=(-6, -6), lw=6); c.restore()
def badge(c, x, y, r):
    flat(c, [(x + math.cos(-math.pi / 2 + i * math.pi / 5) * r * (1 if i % 2 == 0 else .5), y + math.sin(-math.pi / 2 + i * math.pi / 5) * r * (1 if i % 2 == 0 else .5)) for i in range(10)], GOLD); [dot(c, x + math.cos(-math.pi / 2 + i * math.pi * .4) * r, y + math.sin(-math.pi / 2 + i * math.pi * .4) * r, r * .13, GOLD) for i in range(5)]
def fordface(c, x, y, s, lit=1, card=None, rays_=0):
    """The same car looking at you."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = 7
    for k in (-1, 1): slab(c, k * 250 - 46, -170, k * 250 + 46, 0, INK, d=(-8, 0), lw=6)
    ink(c, [(-206, -300), (-196, -480), (-150, -560), (150, -560), (196, -480), (206, -300)], COAL, smooth=False, d=(-14, -12), lw=lw); flat(c, [(-164, -350), (-154, -470), (-126, -510), (126, -510), (154, -470), (164, -350)], PAPER); line(c, [(0, -510), (0, -350)], 8, INK); line(c, [(-20, -356), (-104, -446)], 6, INK)
    for k in (-1, 1): ink(c, [(k * 100, -150), (k * 130, -290), (k * 240, -310), (k * 320, -230), (k * 330, -110), (k * 230, -90)], INK, d=(-10, -12), lw=lw)
    ink(c, [(-150, -330), (150, -330), (160, -210), (60, -70), (-60, -70), (-160, -210)], COAL, smooth=False, d=(-12, -12), lw=lw); flat(c, [(-92, -300), (92, -300), (100, -200), (0, -76), (-100, -200)], PAPER); [line(c, [(q * 18, -298), (q * 18, -84 - abs(q) * 24)], 6, INK) for q in range(-5, 6)]
    for k in (-1, 1): disc(c, k * 186, -262, 62, PAPER if lit else COAL, d=(-8, -8) if lit else (-6, -6), lw=8); (ring(c, k * 186, -262, 40, 5, INK) if lit else None)
    line(c, [(-300, -88), (300, -88)], 34, INK); line(c, [(-300, -88), (300, -88)], 20, PAPER)
    if card is not None: line(c, [(-60, -90), (0, -130), (60, -90)], 5, PAPER); slab(c, -92, -96, 92, 66, INK, d=None, rim=True, lw=7); put(c, str(card), 0, 40, 146, RED, font='Anton')
    c.restore()
def bars(c, x0, x1, n, y0=-20, y1=H + 20, w=34):
    for i in range(n): x = lerp(x0, x1, i / max(1, n - 1)); line(c, [(x, y0), (x, y1)], w + 14, INK); line(c, [(x, y0), (x, y1)], w, PAPER); line(c, [(x + w * .2, y0), (x + w * .2, y1)], w * .55, INK)
def crook(c, x, y, s, **k): k.setdefault('eyes', 'slit'); k.setdefault('hat', 'fedora'); return person(c, x, y, s, tie=RED, belt=False, **k)
def guard(c, x, y, s, **k): k.setdefault('eyes', 'dot'); return person(c, x, y, s, hat='kepi', band=GOLD, coat=COAL, buttons=True, long_=False, **k)
def county(c, y, sign=0, lit_=.3):
    """The jail behind the sheriff's house."""
    slab(c, 110, y - 720, 970, y, INK, d=(-18, -14), lw=8); bricks(c, 126, y - 690, 960, y - 20, k=.14, a=.5); [slab(c, 90 + 150 * i, y - 790, 180 + 150 * i, y - 716, INK, d=(-10, -8), lw=6) for i in range(6)]
    for i in range(4):
        for j in range(2): x0, y0 = 180 + 200 * i, y - 640 + 230 * j; rect(c, x0, y0, x0 + 120, y0 + 160, PAPER if (i, j) == (1, 0) else COAL); [line(c, [(x0 + 24 * q, y0), (x0 + 24 * q, y0 + 160)], 8, INK if (i, j) == (1, 0) else PAPER) for q in range(1, 5)]; c.rectangle(x0, y0, 120, 160); c.set_source_rgb(*PAPER); c.set_line_width(6); c.stroke()
    slab(c, 460, y - 200, 620, y, RED, d=(-12, 0), lw=7)
def morning(c, x, y):
    """He got out at half past nine in the morning, so it is day."""
    rect(c, 0, 0, W, H, PAPER); rays(c, x, y, 16, 150, 230, RED, k=.35); dot(c, x, y, 120, RED)
# ---------- the shots ----------
def s_wood(c, t, u, d):
    """First picture: a piece of wood that opens a jail."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 980, core=.2, top=.9); bars(c, -40, 1120, 7); z = 1 + .10 * ease(u)
    with Cam(c, z, 540, 760): hand(c, 405, 930, 1.28, rot=.10, pose='grip', sleeve=PAPER) if 0 else None; pistol(c, 560, 700, 2.05, 'wood', rot=-.05 + .02 * math.sin(t * 5)); hand(c, 356, 900, 1.35, rot=.16, pose='grip', sleeve=INK)
def s_proof(c, t, u, d):
    morning(c, 860, 250); county(c, 1330); rect(c, 0, 1330, W, H, INK); k = ease(ramp(t, .35, .55)); c.save(); c.translate(180, 470); c.rotate(.42 * k + .05 * math.sin(t * 14) * k * math.exp(-max(0, t - .5) * 3)); slab(c, -30, -70, 750, 70, PAPER, d=(-12, -10), lw=8); put(c, 'ESCAPE-PROOF', 360, 42, 118, INK, font='Anton'); dot(c, 0, -30, 12, RED); c.restore()
    crook(c, lerp(560, 960, ease(ramp(t, .25, 1.3))), 1380, 520, look=.8, walk=.5 * math.sin(t * 9), mouth='smile')
def s_maybe(c, t, u, d):
    k = T_(hook, 14, 8); rect(c, 0, 0, W, H, RED if t > k else PAPER); (rays(c, 540, 700, 20, 0, 1500, INK, turn=.1 * t, k=.35) if t > k else tint(c, [(0, 900), (W, 500), (W, H), (0, H)], INK, k=.22, size=15))
    pistol(c, 540, 760, 2.3, 'wood', rot=-.10 + .05 * math.sin(t * 3))
    if t < k: label(c, 'WOOD', 540, 330, 120, RED, rot=-.04) if t > T_(hook, 13, 8) - .05 else None
    else: big(c, 'MAYBE.', 540, 400, 260, k=out_back(ramp(t, k, k + .16), 2), rot=-.04)
def s_lineup(c, t, u, d):
    wall(c); [suspect(c, lerp(-900, 0, ease(ramp(t, .0, .95))) + 205 + 262 * i, 1330, .66, k, i + 1, t + i * .3, walk=1 if t < .95 else 0) for i, k in enumerate(('wash', 'wood', 'steel'))]
    slab(c, 935, 1170, 1035, 1300, INK, d=None, lw=6); put(c, '4', 985, 1276, 110, PAPER, font='Anton'); put(c, '?', 985, 1130, 200, RED, font='Anton')
def number(c, t, kind, n, words, x=540):
    wall(c); [suspect(c, 540 + 560 * (i + 1 - n), 1330, 1.0, k, i + 1, t) for i, k in enumerate(('wash', 'wood', 'steel')) if i + 1 != n]; dimmed(c, 540, 430); suspect(c, 540, 1330, 1.75, kind, n, t); [label(c, w, 540, 210 + 100 * i, 66, rot=-.02) for i, w in enumerate(words)]
def s_one(c, t, u, d): number(c, t, 'wash', 1, ['NUMBER ONE'])
def s_board(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'brd', lambda X, Y: .5 * np.clip((Y - 700) / 1200, 0, 1), INK); k = ease(ramp(t, .35, .75)); c.save(); c.translate(540, 720); c.rotate(-.05); [slab(c, sx, -540, sx + 70, 640, PAPER, d=(-10, 0), lw=8) for sx in (-400, 330)]; slab(c, -400, -470, 400, -330, PAPER, d=(0, -12), lw=8); rect(c, -330, -330, 330, 470, INK); [slab(c, -330, -318 + 53 * i, 330, -284 + 53 * i, PAPER, d=(0, -8), lw=4) for i in range(15)]; slab(c, -400, 470, 400, 540, PAPER, d=(0, -12), lw=8)
    c.save(); c.translate(0, 60); c.scale(1.35, 1.35); gunpath(c); c.set_source_rgb(*RED); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.restore(); pistol(c, 60 * k, 60 + 130 * k, 1.35 + .25 * k, 'wash', rot=.12 * k); c.restore()
def s_paper(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 950, core=.1, top=.6); k = out_cubic(ramp(t, 0, .22)); c.save(); c.translate(540, 720); c.rotate(lerp(1.2, -.04, k)); c.scale(lerp(.3, 1, k), lerp(.3, 1, k)); sheet(c, 0, 0, 860, 1130); put(c, 'THE LOCAL PAPER', 0, -480, 60); rect(c, -390, -455, 390, -447, INK); put(c, 'MARCH 1934', 0, -400, 42); rect(c, -390, -380, 390, -374, INK); put(c, 'WOODEN', 0, -225, 170, INK, font='Anton'); put(c, 'GUN!', 0, -50, 170, RED, font='Anton'); pistol(c, -180, 170, .85, 'wash'); typed_lines(c, 60, 60, 320, 8, 44, 10, sd=5); typed_lines(c, -390, 420, 780, 3, 40, 10, sd=6); c.restore()
def s_whittle(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 460, 560, 820, core=.1, top=.7); bars(c, 700, 1120, 4); q = (t * 2.4) % 1; pistol(c, 470, 780, 1.9, 'wash', rot=.04); hand(c, 220, 1000, 1.2, rot=.35, pose='grip', sleeve=PAPER); x = lerp(420, 800, ease(q)); slab(c, x - 80, 530, x + 100, 660, RED, d=(-8, -8), lw=7); line(c, [(x - 50, 595), (x + 70, 595)], 14, INK); hand(c, x + 30, 540, .95, rot=2.6, pose='pinch', sleeve=PAPER)
    r = random.Random(3)
    for i in range(14):
        a = (t * 1.1 + i / 14) % 1; px, py = 560 + r.uniform(-240, 300), 640 + 760 * a * a; c.save(); c.translate(px, py); c.rotate(a * 5 + i); line(c, [(-26, 0), (-8, -18), (14, -10), (12, 10), (-2, 8)], 9, PAPER if py < 1360 else COAL, smooth=True); c.restore()
def s_polish(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 1000), (W, 860), (W, H), (0, H)], INK, k=.4, size=15); k = ease(ramp(t, .10, .95)); pistol(c, 540, 700, 2.2, 'wash', rot=-.04, polish=k); bx = lerp(960, 160, k) + 60 * math.sin(t * 22); box(c, bx, 560, 270, 90, RED, -.05, lw=8); [line(c, [(bx - 120 + 20 * i, 604), (bx - 122 + 20 * i, 650)], 9, INK) for i in range(13)]; hand(c, bx, 520, .9, rot=2.9, pose='grip', sleeve=INK)
    disc(c, 800, 1230, 190, INK, 74, d=(-14, -10), lw=8); disc(c, 800, 1200, 190, RED, 74, d=(-14, -10), lw=8); put(c, 'SHOE', 800, 1200, 52, PAPER, font='Anton'); put(c, 'POLISH', 800, 1248, 52, PAPER, font='Anton')
def s_two(c, t, u, d): number(c, t, 'wood', 2, ['NUMBER TWO'])
def s_order(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [rect(c, 0, 130 + 210 * i, W, 138 + 210 * i, INK) for i in range(3)]; r = random.Random(8); [slab(c, 70 + 120 * i, 340 - r.uniform(90, 180) + (i % 2) * 210, 130 + 120 * i, 340 + (i % 2) * 210, INK if i % 3 else RED, d=(-6, -6), lw=5) for i in range(8)]
    k = ease(ramp(t, 0, .3)); slab(c, -20, 1080, W + 20, 1180, PAPER, d=(0, -16), lw=9); [slab(c, x, 1180, x + 90, 1700, PAPER, d=(-14, 0), lw=8) for x in (90, 900)]; pistol(c, 540, 830, 1.5, 'wood')
    c.save(); c.translate(330, 1000); c.rotate(-.12 + .05 * math.sin(t * 4)); line(c, [(0, 0), (90, -110)], 6, INK); slab(c, -150, 0, 170, 180, RED, d=(-10, -8), lw=7); put(c, 'TO ORDER', 10, 112, 74, PAPER, font='Anton'); c.restore()
def s_woodman(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 860, core=.15, top=.8); person(c, 270, 1530, 1050, coat=PAPER, hat='cap', look=.7, eyes='dot', beard=True, armR=(52, 40), armL=(10, 10), belt=True, long_=True); k = ease(ramp(t, .25, .75)); a, b = person(c, 830, 1530, 1050, hat='bowler', look=-.7, flip=False, tie=PAPER, belt=False, armL=(54, 34), armR=(10, 6), shadow=False, eyes='dot', specs=True); pistol(c, lerp(430, 610, k), lerp(900, 880, k) - 60 * math.sin(math.pi * k), .75, 'wood'); slab(c, -20, 1180, W + 20, 1290, PAPER, d=(0, -16), lw=9); rect(c, 0, 1290, W, H, INK); label(c, "THE LAWYER'S MAN", 700, 250, 58, rot=.02)
def s_brought(c, t, u, d):
    k = T_(two, 21, 16); rect(c, 0, 0, W, H, PAPER); county(c, 1180); rect(c, 0, 1180, W, H, PAPER); rect(c, 0, 1180, W, 1190, INK); x = lerp(60, 470, clamp(t / max(.3, k))); a, b = person(c, x, 1330, 640, hat='bowler', look=.7, walk=.5 * math.sin(t * 9), bag=True, belt=False, specs=True, shadow=False, eyes='dot'); c.save(); c.translate(b[0], b[1] + 74); dot(c, 0, 0, 66, RED); pistol(c, 8, -10, .24, 'wood', lw=12); c.restore()
    stamp(c, 'ONE STORY', 540, 250, 170, RED, -.08, ramp(t, k, k + .13))
def s_three(c, t, u, d): number(c, t, 'steel', 3, ['NUMBER THREE'])
def s_smuggle(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 760, 16, 0, 1500, INK, turn=.06 * t, k=.4); k = ease(ramp(t, .0, .55)); x = lerp(-160, 520, k); pistol(c, x + 130, 700, 1.3, 'steel'); hand(c, x, 830, 1.0, rot=.9, pose='grip', sleeve=INK, cuff=PAPER); bars(c, 120, 1120, 5); hand(c, 960, 860, .95, rot=-1.0, pose='flat', sleeve=PAPER, flip=True)
def s_paid(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 620, 520, 840, core=.1, top=.75); bricks(c, 40, 60, 1040, 1300, k=.12, a=.4); guard(c, 640, 1880, 1440, look=.9, eyes='shut', mouth='o', armL=(10, 10), armR=(14, 10)); k = ease(ramp(t, .25, .75)); x = lerp(-120, 330, k); box(c, x + 90, 1120, 300, 180, PAPER, -.08, lw=7); line(c, [(x - 40, 1050), (x + 90, 1130), (x + 230, 1030)], 6, INK); put(c, '$', x + 90, 1200, 100, RED, font='Anton'); hand(c, x - 20, 1180, .9, rot=1.2, pose='pinch', sleeve=INK, cuff=PAPER); [put(c, '~', 960 + 30 * i, 420 - 60 * i, 90, PAPER, font='Anton') for i in range(0)]
def s_suspect(c, t, u, d):
    rect(c, 0, 0, W, H, INK); r = random.Random(12)
    for i in range(15):
        x, y = 540 + 310 * (i % 3 - 1) + (45 if (i // 3) % 2 else -45), 190 + 235 * (i // 3); on = ramp(t, .03 * i, .03 * i + .12); hgt = 62 * on * (1 - .45 * ramp(t, .55, .8))
        if on > 0: ink(c, [(x - 130, y), (x - 50, y - hgt), (x + 50, y - hgt), (x + 130, y), (x + 50, y + hgt), (x - 50, y + hgt)], PAPER, d=None, lw=6); dot(c, x + clamp((540 - x) / 8, -44, 44), y + clamp((760 - y) / 24, -14, 14), min(34, hgt * .8), INK); dot(c, x + clamp((540 - x) / 8, -44, 44) - 10, y - 10, 8, PAPER); line(c, [(x - 130, y - 40 - 50 * (1 - ramp(t, .55, .8))), (x + 120, y - 66)], 18, RED if i % 4 == 0 else PAPER)
def s_noproof(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); rect(c, 0, 0, W, 170, INK); a = .10 * math.sin(t * 4) * math.exp(-t * .5); c.save(); c.translate(540, 170); c.rotate(a); line(c, [(0, 0), (0, 90)], 10, RED); ink(c, [(-330, 90), (330, 90), (370, 1080), (-370, 1080)], PAPER, smooth=False, d=(-16, -12), lw=9); slab(c, -330, 90, 330, 200, RED, d=None, lw=8); put(c, 'EVIDENCE', 0, 178, 92, PAPER, font='Anton'); c.save(); c.translate(0, 620); c.scale(1.35, 1.35); gunpath(c); c.set_source_rgb(*INK); c.set_line_width(7); c.set_dash([24, 18]); c.stroke(); c.restore(); put(c, '(EMPTY)', 0, 980, 80, INK); [line(c, [(-270 + 40 * i, 270), (-300 + 40 * i, 470)], 6, INK, a=.6) for i in range(2)]; c.restore()
def s_jury(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 900, core=.1, top=.6); hs = [None, 'lady', None, 'x', None, 'lady', None, None, 'x', None, 'lady', None]; k = T_(jury, 4, None)
    for j in range(2):
        for i in range(6):
            n = j * 6 + i; x = 150 + 156 * i; y = 1290 + 330 * j - 160; up = ease(ramp(t, k - .30 + .02 * n, k - .08 + .02 * n)); person(c, x, y + 330, 760, hat=None, hair_='x' if n % 3 else 'bun', look=0, eyes='dot', mouth='flat', belt=False, coat=INK if n % 2 else COAL, tash=n % 5 == 2, specs=n % 4 == 1, armL=(8, 6), armR=(8, 6))
            if up > 0 and j == 0: line(c, [(x + 40, y - 120), (x + 40, y - 250 - 130 * up)], 12, PAPER); box(c, x, y - 330 - 130 * up, 138, 104, RED if n % 2 else PAPER, .04 * (-1) ** n, lw=6); put(c, 'WOOD', x - 8, y - 310 - 130 * up, 44, PAPER if n % 2 else INK, font='Anton')
        slab(c, -20, 1200 + 330 * j, W + 20, 1290 + 330 * j, PAPER if j == 0 else COAL, d=(0, -14), lw=9); rect(c, 0, 1290 + 330 * j, W, H, INK)
    big(c, 'GRAND JURY', 540, 330, 190)
def s_pose(c, t, u, d):
    k = T_(jury, 11, 5); fl = math.exp(-max(0, t - k) * 9) if t >= k else 0; rect(c, 0, 0, W, H, INK)
    if t < k: pool(c, 540, 700, 900, core=.1, top=.6); crook(c, 540, 1700, 1080, look=.1, armR=(62, 66), armL=(12, 6), mouth='smile', shadow=False); pistol(c, 836, 930, .72, 'wood', rot=-.5); [line(c, [(220, 1930), (330, 1330)], 18, PAPER), line(c, [(430, 1930), (330, 1330)], 18, PAPER)]; slab(c, 190, 1130, 470, 1330, COAL, d=(-12, -12), lw=8); disc(c, 330, 1230, 60, PAPER, d=(-10, -10), lw=7); dot(c, 330, 1230, 28, INK)
    else:
        rect(c, 0, 0, W, H, RED); c.save(); c.translate(540, 700); c.rotate(-.06 + .03 * out_back(ramp(t, k, k + .3))); sheet(c, 0, 0, 840, 1080); c.rectangle(-370, -490, 740, 820); c.clip(); rect(c, -370, -490, 370, 330, INK); [line(c, [(-370 + 105 * i, -490), (-370 + 105 * i, 330)], 5, PAPER, a=.6) for i in range(8)]; crook(c, 0, 720, 1080, look=.1, armR=(62, 66), armL=(12, 6), mouth='smile', shadow=False); pistol(c, 300, -52, .72, 'wood', rot=-.5); c.restore(); c.save(); c.translate(540, 700); c.rotate(-.03); put(c, 'ME, WITH GUN', 0, 460, 80); c.restore(); rect(c, 0, 0, W, H, PAPER, fl)
def s_which(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [slab(c, -20, y, W + 20, y + 50, INK, d=None, lw=6, rim=False) for y in (1250,)]; tint(c, [(0, 1300), (W, 1300), (W, H), (0, H)], INK, k=.5, size=15); k = out_back(ramp(t, .05, .3), 1.4); j = out_back(ramp(t, .35, .6), 1.4)
    c.save(); c.translate(350, lerp(-700, 780, k)); c.rotate(-.04); slab(c, -270, -460, 270, 460, RED, d=(-18, -14), lw=10); put(c, 'I DID IT', 0, -290, 110, PAPER, font='Anton'); put(c, 'WITH A', 0, -165, 110, PAPER, font='Anton'); put(c, 'STICK', 0, 40, 190, PAPER, font='Anton'); pistol(c, 0, 225, .95, 'wood'); disc(c, 200, 400, 96, GOLD, d=(-12, -10), lw=8); put(c, 'WOW!', 200, 424, 64, INK, font='Anton'); c.restore()
    c.save(); c.translate(860, lerp(-500, 1010, j)); c.rotate(.05); slab(c, -140, -230, 140, 230, COAL, d=(-10, -8), lw=8); put(c, 'I PAID', 0, -110, 62, PAPER, font='Anton'); put(c, 'SOMEBODY', 0, -30, 56, PAPER, font='Anton'); c.restore(); label(c, 'WHICH ONE SELLS?', 540, 200, 62, rot=-.02) if t > T_(jury, 16, 14) else None
def s_shadow(c, t, u, d):
    """What the gun did: a shadow is all it had to be."""
    rect(c, 0, 0, W, H, PAPER); [rect(c, 0, y, W, y + 4, INK) for y in range(150, 1330, 150)]; k = ease(u); c.save(); c.translate(640, 440); c.scale(-(2.2 + .35 * k), 2.2 + .35 * k); gunpath(c); c.set_source_rgb(*INK); c.fill(); line(c, [(52, -8), (48, 44), (4, 58), (-44, 42)], 13, INK, smooth=True); c.restore(); rect(c, 0, 1330, W, H, INK); pistol(c, 880, 1130, .62, 'wood', flip=True); hand(c, 962, 1180, .52, rot=-.35, pose='grip', sleeve=INK, flip=True)
    for i, x in enumerate((130, 330)): guard(c, x, 1420 + 20 * i, 700, look=.9, eyes='wide', mouth='o', armL=(158, 12), armR=(158, 12))
def s_cells(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 600, 900, core=.1, top=.7); [guard(c, x, y, s, look=lk, eyes=e, mouth=m, armL=(12, 8), armR=(12, 8)) for x, y, s, lk, e, m in ((200, 1500, 960, .5, 'dot', 'frown'), (520, 1450, 1000, 0, 'wide', 'flat'), (850, 1520, 940, -.5, 'dot', 'frown'))]; k = T_(work, 12, 7); q = ramp(t, k - .30, k); x = lerp(-1100, 0, q * q); c.save(); c.translate(x + (8 * math.sin(t * 60) * math.exp(-(t - k) * 14) if t > k else 0), 0); bars(c, 60, 1020, 7); [slab(c, 20, y, 1060, y + 60, PAPER, d=(0, -14), lw=8) for y in (130, 1240)]; slab(c, 900, 660, 1040, 860, RED, d=(-12, -10), lw=8); dot(c, 970, 740, 20, INK); slab(c, 961, 740, 979, 800, INK, d=None, rim=False); c.restore()
def tommy(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ink(c, [(-330, -10), (-170, -34), (150, -34), (150, 26), (-160, 26), (-330, 74)], COAL, smooth=False, d=(-10, -8), lw=6); line(c, [(150, -10), (360, -10)], 26, PAPER); line(c, [(150, -10), (360, -10)], 14, INK); disc(c, 20, 84, 74, COAL, d=(-12, -10), lw=6); ring(c, 20, 84, 40, 5, PAPER); slab(c, 190, 0, 230, 90, COAL, d=(-6, 0), lw=5); c.restore()
def s_machine(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 460, 900, core=.2, top=.9); rect(c, 0, 1330, W, H, COAL); rect(c, 0, 1330, W, 1338, PAPER); z = lerp(1.05, .92, u); s = 1180 * z; crook(c, 560, 1420, s, back=True, walk=.35 * math.sin(t * 8), armL=(40, -70), armR=(40, -70)); tommy(c, 330, 860, .85, -1.05); tommy(c, 800, 860, .85, -2.05 + math.pi) if 0 else None; c.save(); c.translate(790, 860); c.scale(-1, 1); tommy(c, 0, 0, .85, -1.05); c.restore(); suspect(c, 215, 1440, .52, 'wood', 0, t) if 0 else None; pistol(c, 900, 1352, .62, 'wood', rot=.0); label(c, 'NOT NEEDED ANY MORE', 730, 1240, 38, rot=-.03) if t > .55 else None
def s_dark4(c, t, u, d):
    k = T_(four, 4, None); wall(c); suspect(c, 60, 1330, 1.0, 'steel', 3, t)
    dimmed(c, 1200 if t < k else 620, 430 if t < k else 520); rect(c, 0, 0, W, 1330, INK, .35) if t < k else None; big(c, '4', 620, 860, 640, k=1) if t < k and int(t * 6) % 2 == 0 else None
    if t >= k: rays(c, 620, 1010, 16, 120, 1300, INK, k=.18, turn=t * .2); [(dot(c, 620 + q * 210, 1000, 110 + 14 * math.sin(t * 20), PAPER), ring(c, 620 + q * 210, 1000, 110, 14, INK), ring(c, 620 + q * 210, 1000, 70, 6, INK)) for q in (-1, 1)]
def s_car(c, t, u, d):
    wall(c); k = out_back(ramp(t, 0, .25), 1.1); [line(c, [(lerp(0, W, i / 9), 1330), (lerp(-400, W + 400, i / 9), H)], 4, PAPER, a=.4) for i in range(10)]; fordface(c, 540, 1255, 1.42 * lerp(.86, 1, k), 1, 4); c.save(); badge(c, 540, 260, 150); put(c, 'SHERIFF', 540, 286, 62, INK, font='Anton'); c.restore()
IND = [(560, 330), (980, 330), (980, 1330), (560, 1330)]
def s_map(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); ink(c, [(500, 20), (640, 90), (720, 240), (820, 260), (930, 190), (1100, 200), (1100, 20)], INK, d=None, rim=False); [line(c, [(560 + 60 * i, 80 + 30 * (i % 2)), (600 + 60 * i, 72 + 30 * (i % 2)), (640 + 60 * i, 80 + 30 * (i % 2))], 5, PAPER, smooth=True) for i in range(7)]; put(c, 'LAKE MICHIGAN', 850, 60, 38, PAPER) if 0 else None
    tint(c, [(620, 100), (720, 240), (820, 260), (930, 190), (1100, 200), (1100, H), (620, H)], INK, k=.10, size=16); line(c, [(620, 100), (620, H)], 20, INK, dash=[46, 34]); put(c, 'ILLINOIS', 300, 300, 104, INK, font='Anton'); label(c, 'INDIANA', 850, 1255, 96, font='Anton'); [line(c, p, 7, INK, a=.55) for p in ([(1100, 640), (820, 700), (480, 900), (0, 960)], [(300, 1400), (380, 700), (420, 100)])]
    k = ease(ramp(t, .15, d - .1)); dot(c, 850, 700, 26, INK); label(c, 'CROWN POINT', 830, 610, 48); p = trace(c, [(850, 700), (760, 760), (620, 860), (430, 900), (330, 980)], k, 18); c.save(); c.translate(p[0], p[1] - 24); c.scale(-1, 1); ford(c, 0, 0, .26, a=t * 12, lamp=False, star=False); c.restore(); dot(c, 420, 130, 26, INK); label(c, 'CHICAGO', 260, 130, 44)
def s_cross(c, t, u, d):
    morning(c, 860, 260); [line(c, [(x, 1120 - 14 * (x // 90 % 2)), (x + 90, 1120 - 14 * ((x // 90 + 1) % 2))], 6, INK) for x in range(0, W, 90)]; rect(c, 0, 1240, W, H, COAL); rect(c, 0, 1240, W, 1252, INK); lx = lerp(760, 260, ease(u)); flat(c, [(lx - 26, 1250), (lx + 26, 1250), (lx + 120, H), (lx - 40, H)], RED); slab(c, lx - 12, 560, lx + 12, 1240, INK, d=None, rim=False, lw=6)
    for k, w in ((-1, 'INDIANA'), (1, 'ILLINOIS')): slab(c, lx + (24 if k > 0 else -384), 520, lx + (384 if k > 0 else -24), 650, PAPER if k < 0 else RED, d=(-10, -8), lw=7); put(c, w, lx + k * 204, 616, 84, INK if k < 0 else PAPER, font='Anton')
    [line(c, [((x - t * 1500) % 1500 - 200, 1620), ((x - t * 1500) % 1500 - 20, 1620)], 14, PAPER) for x in range(0, 1500, 375)]; ford(c, lerp(300, 620, ease(u)), 1370 + 4 * math.sin(t * 30), .92, a=t * 14, driver=True, lamp=False)
def s_federal(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'fed', lambda X, Y: .5 * np.clip(1 - (Y - 100) / 1300, 0, 1), INK); c.save(); c.translate(540, 720); c.rotate(.03); sheet(c, 0, 0, 840, 1060); put(c, '1 STOLEN CAR', -360, -400, 72, INK, 'l'); rect(c, -360, -370, 360, -362, INK); ford(c, -10, 60, .62, lamp=False); put(c, '1 STATE LINE', -360, 190, 72, INK, 'l'); line(c, [(-360, 260), (360, 260)], 22, RED, dash=[46, 34]); c.restore(); stamp(c, 'FEDERAL', 540, 1130, 250, INK, -.10, ramp(t, T_(line_, 18, 16) - .06, T_(line_, 18, 16) + .08))
def s_agents(c, t, u, d):
    rect(c, 0, 0, W, H, INK); [beam(c, 120 + 210 * i, 960 - 40 * (i % 2), -math.pi / 2 + .25 * math.sin(t * 2.2 + i * 1.7), .20, 1300, PAPER) for i in range(5)]
    for j in range(3):
        for i in range(5 - j % 2): person(c, 120 + 210 * i + 105 * (j % 2), 1640 + 190 * j, 900, hat='fedora', band=PAPER if (i + j) % 2 else RED, look=0, eyes='slit', belt=False, coat=COAL if (i + j) % 2 else INK, armL=(8, 6), armR=(8, 6), walk=.2 * math.sin(t * 8 + i))
def courtroom(c, light=1):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 820, 760, core=.1, top=.75 * light, a=1) if light else None; slab(c, 190, 330, 890, 640, COAL, d=(-14, -14), lw=8); slab(c, 150, 280, 930, 340, PAPER if light else COAL, d=(0, -12), lw=8); slab(c, 430, 100, 650, 282, INK, d=(-10, -10), lw=7); line(c, [(0, 1180), (W, 1180)], 26, PAPER if light else COAL); [line(c, [(x, 1190), (x, 1400)], 14, PAPER if light else COAL) for x in range(60, W, 120)]
    ink(c, [(430, 1100), (430, 760), (470, 720), (610, 720), (650, 760), (650, 1100), (610, 1100), (610, 980), (470, 980), (470, 1100)], RED if light else COAL, smooth=False, d=(-14, -10), lw=8); line(c, [(450, 950), (630, 950)], 12, INK)
def s_court(c, t, u, d): courtroom(c); label(c, 'THE CHAIR FOR THE ACCUSED', 540, 1300, 52, rot=-.01)
def s_officer(c, t, u, d):
    """Quiet: the policeman's cap and his name."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 620, 760, core=.1, top=.7); slab(c, 330, 820, 750, 1330, COAL, d=(-16, -12), lw=8); slab(c, 290, 780, 790, 830, PAPER, d=(0, -12), lw=8); head_ = [(330, 700), (320, 560), (420, 490), (660, 490), (760, 560), (750, 700)]; ink(c, head_, COAL, d=(-18, -16), lw=9); slab(c, 338, 660, 742, 712, INK, d=None, rim=True, lw=7); ink(c, [(350, 712), (730, 712), (700, 780), (540, 796), (380, 780)], INK, d=(-10, -10), lw=8); badge(c, 540, 600, 54); put(c, 'WILLIAM', 540, 980, 72, PAPER); put(c, "O'MALLEY", 540, 1060, 72, PAPER); put(c, 'JANUARY 15, 1934', 540, 1160, 42, PAPER)
def s_summer(c, t, u, d):
    rect(c, 0, 0, W, H, INK); slab(c, 90, 180, 990, 520, INK, d=(-14, -12), lw=9); [dot(c, 120 + 42 * i, y, 13, PAPER if (i + int(t * 8)) % 3 else RED) for i in range(21) for y in (210, 490)]; put(c, 'CHICAGO', 540, 350, 130, PAPER, font='Anton'); put(c, 'JULY 22, 1934', 540, 450, 70, PAPER); pool(c, 540, 1080, 620, core=.1, top=.8, squash=.5); c.save(); c.translate(540, 1100); c.rotate(-.22); c.scale(2.0, 2.0); ink(c, [(-78, 0), (-70, -66), (-44, -108), (-6, -92), (40, -110), (72, -66), (78, 0)], INK, d=(-12, -8), lw=5); slab(c, -77, -28, 77, 0, RED, d=None, lw=3); ink(c, [(-146, 14), (-80, -6), (80, -6), (146, 10), (90, 28), (0, 34), (-90, 30)], INK, d=(-12, -8), lw=5); c.restore(); line(c, [(0, 1330), (W, 1330)], 8, PAPER)
def s_never(c, t, u, d):
    courtroom(c, 0); k = T_(cost, 20, 17); c.save(); c.translate(540, 560); c.rotate(-.03); sheet(c, 0, 0, 620, 640); rect(c, -310, -320, 310, -190, RED); put(c, 'TRIAL', 0, -218, 110, PAPER, font='Anton'); [line(c, [(-250, -90 + 110 * i), (250, -90 + 110 * i)], 7, INK) for i in range(4)]; c.restore(); stamp(c, 'NEVER', 540, 600, 220, RED, -.10, ramp(t, k - .05, k + .09))
def s_argue(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 1100), (W, 1100), (W, H), (0, H)], INK, k=.35, size=15); [person(c, x, 1760, 1220, hat=h, look=lk, flip=False, eyes='wide', mouth='talk' if int(t * 8 + i) % 2 else 'o', shadow=False, belt=False, tie=RED if i else None, armR=(60, 70 + 14 * math.sin(t * 9)) if i == 0 else (10, 6), armL=(60, 70 + 14 * math.sin(t * 9 + 2)) if i else (10, 6), dress=False) for i, (x, h, lk) in enumerate(((150, 'cap', .9), (930, 'bowler', -.9)))]
    slab(c, 330, 980, 750, 1800, RED, d=(-16, -12), lw=9); slab(c, 330, 560, 750, 980, INK, d=None, rim=False, lw=9); magnifier(c, 540, 700, 200, lambda: (rect(c, 300, 460, 780, 940, PAPER), pistol(c, 540, 700, 1.0, 'wood')), rot=.0) if 0 else (rect(c, 344, 574, 736, 966, PAPER), pistol(c, 540, 770, .85, 'wood')); put(c, 'EXHIBIT', 540, 1100, 86, PAPER, font='Anton')
    k = ease(ramp(t, .3, .8)); magnifier(c, lerp(980, 560, k), lerp(300, 740, k), 150, lambda: (rect(c, 0, 0, W, H, PAPER), pistol(c, 540 + 10, 780, 1.7, 'wood')), rot=-.6)
def s_half(c, t, u, d):
    k = T_(end, 8, 6); rect(c, 0, 0, W, H, PAPER); rect(c, 540, 0, W, H, INK); pt = .02 * math.sin(t * 6)
    for side, kind in ((0, 'wood'), (1, 'steel')): c.save(); c.rectangle(540 * side, 0, 540, H); c.clip(); pistol(c, 540, 760, 2.3, kind, rot=pt); c.restore()
    line(c, [(540, 40), (540, 1880)], 14, RED); big(c, 'WOOD', 290, 380, 180, k=out_back(ramp(t, 0, .16), 2)); big(c, 'STEEL', 800, 380, 180, k=out_back(ramp(t, k - .04, k + .14), 2)); put(c, '?', 540, 1250, 260, RED, font='Anton')
def s_opened(c, t, u, d):
    rect(c, 0, 0, W, H, INK); bricks(c, 40, 60, 1040, 1880, k=.18, a=.5); k = ease(ramp(t, .1, .6)); rect(c, 260, 260, 820, 1330, PAPER); flat(c, [(260, 1330), (820, 1330), (lerp(820, 1040, k), H), (lerp(820, 60, k), H)], PAPER); xe = lerp(820, 330, k); ink(c, [(260, 260), (xe, 260 - 60 * k), (xe, 1330 + 90 * k), (260, 1330)], RED, smooth=False, d=(-14, -10), lw=9); [line(c, [(lerp(260, xe, q), 330), (lerp(260, xe, q), 560)], 14, INK) for q in (.2, .4, .6, .8)]; suspect(c, 580, 1320, .84, 'wood', 2, t)
def s_hunt(c, t, u, d):
    """The car, and everything it brought along."""
    rect(c, 0, 0, W, H, INK); r = random.Random(9); vy = 420
    for j in range(7, 0, -1):
        f = 1 / (1 + j * .55); y = vy + 900 * f; n = 3 + j
        for i in range(n): x = 540 + (i - (n - 1) / 2) * 640 * f + r.uniform(-20, 20); on = ramp(t, .05 + .05 * (7 - j), .12 + .05 * (7 - j)); [dot(c, x + k * 75 * f * 1.6, y - 200 * f, 44 * f * 1.6 * on, PAPER) for k in (-1, 1)]; rect(c, x - 150 * f, y - 120 * f, x + 150 * f, y - 90 * f, RED if (i + j) % 3 == 0 else PAPER, on)
    k = 1 + .10 * ease(u); fordface(c, 540, 1265, 1.42 * k, 1, 4)
A = lambda l, i, b=.06: l.at(i) - b
S0 = lambda l: l.t0 - .06
SHOTS = [(0, s_wood), (A(hook, 5), s_proof), (A(hook, 8), s_maybe), (A(hook, 15), s_lineup), (S0(one), s_one), (A(one, 3), s_board), (A(one, 6), s_paper), (A(one, 10), s_whittle), (A(one, 17), s_polish),
         (S0(two), s_two), (A(two, 4), s_order), (A(two, 8), s_woodman), (A(two, 16), s_brought), (S0(three), s_three), (A(three, 4), s_smuggle), (A(three, 7), s_paid), (A(three, 13), s_suspect), (A(three, 17), s_noproof),
         (S0(jury), s_jury), (A(jury, 5), s_pose), (A(jury, 14), s_which), (S0(work), s_shadow), (A(work, 7), s_cells), (A(work, 13), s_machine), (S0(four), s_dark4), (A(four, 5), s_car),
         (S0(line_), s_map), (A(line_, 8), s_cross), (A(line_, 16), s_federal), (A(line_, 20), s_agents), (S0(cost), s_court), (A(cost, 5), s_officer), (A(cost, 11), s_summer), (A(cost, 17), s_never), (S0(end), s_argue), (A(end, 6), s_half), (A(end, 9), s_opened), (A(end, 14), s_hunt)]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_lineup='up', s_one='left', s_paper='ink', s_two='left', s_three='left', s_jury='up', s_shadow='ink', s_dark4='left', s_map='left', s_court='ink', s_argue='left', s_cross='left'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs03')
