"""Crooked Getaway CS04: Mister 880, the one-dollar counterfeiter, told by a cash register. Whatever happens gets rung up.
python3 cgs04.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
from cg_kit import _now
G = .07
PLAN = [('hook', 0, .14), ('who', G, .16), ('rule', G, .12), ('hunt', G, .20), ('greed', G, .14), ('fire', G, .14), ('poker', G, .18), ('admit', G, .10), ('never', .04, .16), ('sum', G, .16), ('end', G, .20)]
L, TOTAL = timeline('cgs04', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, who, rule, hunt, greed, fire, poker, admit, never, sum_, end = [L[k] for k, _, _ in PLAN]
def T_(l, i, k0=None): return l.at(i) - (l.at(k0) if k0 is not None else l.t0) + .06      # a word's time inside its shot
# ---------- things ----------
def dollar(c, x, y, w, rot=0, bad=True, name='WAHSINGTON', big_=False, col=PAPER):
    """Our own play dollar: a badly drawn gentleman between two ones. Nothing on it is copied from a real note."""
    c.save(); c.translate(x, y); c.rotate(rot); s = w / 1000; c.scale(s, s); slab(c, -500, -215, 500, 215, col, d=(-10, -9), lw=max(8, 4 / s)); c.rectangle(-468, -183, 936, 366); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    if w > 200:
        for k in (-1, 1): put(c, '1', k * 370, 92, 260, INK, font='Anton'); c.new_path(); c.save(); c.translate(k * 370, 0); c.scale(.62, 1); c.arc(0, 0, 150, 0, 7); c.restore(); c.set_line_width(6); c.stroke()
        disc(c, 0, -36, 150, PAPER, 134, d=None, lw=9); c.save(); c.translate(6, -40); c.rotate(.07 if bad else 0); ink(c, [(-70, -20), (-84, 30), (-44, 76), (0, 92), (52, 74), (80, 26), (72, -26), (40, -72), (-40, -74)], PAPER, d=(-14, -4), lw=7); [disc(c, k * 84, 10 + 44 * j, 26, PAPER, d=None, lw=6) for k in (-1, 1) for j in (-1, 0)]; ink(c, [(-84, -26), (-60, -92), (0, -112), (64, -90), (86, -26), (40, -58), (-36, -60)], PAPER, d=None, lw=7)
        (flat(c, [(-46, -12), (-10, -18), (-8, 20), (-30, 28), (-50, 14)], INK) if bad else dot(c, -26, 2, 9, INK)); dot(c, 34, -2 if bad else 2, 9, INK); line(c, [(4, 0), (16, 34), (0, 40)], 6, INK); line(c, [(-24, 62), (4, 54), (34, 64)] if bad else [(-20, 58), (20, 58)], 7, INK, smooth=True); c.restore()
        slab(c, -230, 106, 230, 176, PAPER, d=None, lw=6); put(c, name, 0, 162, 62, INK, font='Anton')
        put(c, 'ONE', 0, 0, 1, INK) if 0 else None
    else: put(c, '1', 0, 130, 370, INK, font='Anton')
    c.restore()
def till(c, x, y, s, flag=None, k=1.0, open_=0, t=0, press=None, inside=None):
    """The one who tells it. x, y: the counter under it. flag: what pops up; k: how far it is up."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if flag and k > 0:
        kk = out_back(k, 1.6); w = max(300, width(flag, 190, 'Anton') + 90); [line(c, [(q * 70, -620), (q * 70, -620 - 260 * kk)], 16, INK) or line(c, [(q * 70, -620), (q * 70, -620 - 260 * kk)], 7, PAPER) for q in (-1, 1)]; slab(c, -w / 2, -640 - 280 * kk, w / 2, -400 - 280 * kk, PAPER, d=(-14, -12), lw=9); put(c, flag, 0, -448 - 280 * kk, 190, RED, font='Anton')
    ink(c, [(-330, -470), (-300, -640), (-200, -690), (200, -690), (300, -640), (330, -470)], COAL, d=(-16, -14), lw=9); slab(c, -240, -650, 240, -560, INK, d=None, rim=True, lw=7); [ring(c, q * 60, -605, 18, 5, GOLD) for q in range(-3, 4)]
    ink(c, [(-360, -190), (-330, -480), (330, -480), (360, -190)], RED, smooth=False, d=(-18, -14), lw=9)
    for j in range(3):
        for i in range(7):
            px, py = -252 + 84 * i, -420 + 78 * j; dn = 10 if press is not None and (i + j * 7) == press else 0; line(c, [(px, py + 26), (px, py + dn)], 9, INK); disc(c, px, py + dn, 28, PAPER, d=(-6, -6), lw=6)
    line(c, [(352, -330), (430, -330 - 60 * math.cos(t)), (430, -430 - 60 * math.cos(t))], 22, INK); line(c, [(352, -330), (430, -330 - 60 * math.cos(t)), (430, -430 - 60 * math.cos(t))], 11, PAPER); disc(c, 430, -440 - 60 * math.cos(t), 30, GOLD, lw=6)
    slab(c, -400, -190, 400, 0, COAL, d=(-16, -12), lw=9); o = 150 * open_
    if open_ > .02: ink(c, [(-350, -160), (350, -160), (390, -40 + o * .55), (-390, -40 + o * .55)], INK, smooth=False, d=None, rim=True, lw=7); [line(c, [(q * 116, -158), (q * 130, -44 + o * .55)], 7, PAPER) for q in range(-2, 3)]; (inside() if inside else None)
    slab(c, -390 - o * .1, -160 + o, 390 + o * .1, -20 + o, PAPER, d=(-14, -12), lw=9); disc(c, 0, -90 + o, 30, GOLD, lw=6); c.restore()
def old(c, x, y, s, **k):
    """A small old man with a white moustache."""
    k.setdefault('eyes', 'dot'); k.setdefault('hat', 'cap'); k.setdefault('hatcol', COAL); k.setdefault('shadow', False); r = person(c, x, y, s, coat=k.pop('coat', PAPER), belt=False, hair=PAPER, collar=k.pop('collar', True), **k); q = s / 1000; f = -1 if k.get('flip') else 1; lk = k.get('look', 0) * 22 * q * .96 * 1.2 * f
    if not k.get('back'):
        P = lambda a, b: (x + lk + a * q, y + b * q)
        for e in (-1, 1): ink(c, [P(e * 2, -806), P(e * 34, -808), P(e * 66, -786), P(e * 74, -764), P(e * 40, -768), P(e * 6, -776)], PAPER, d=None, lw=max(3, 5 * q)); line(c, [P(e * 22, -874), P(e * 40, -884), P(e * 58, -872)], max(6, 16 * q), INK, smooth=True); line(c, [P(e * 22, -874), P(e * 40, -884), P(e * 58, -872)], max(3, 9 * q), PAPER, smooth=True)
    return r
def dog(c, x, y, s, t=0, flip=False, walk=0, sit=False):
    """No breed in particular."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); w = math.sin(t * 9) * 16 * walk
    for i, lx in enumerate((-96, -66, 60, 90)): line(c, [(lx, -80), (lx + (w if i % 2 else -w), -6)], 34, INK); line(c, [(lx, -80), (lx + (w if i % 2 else -w), -6)], 20, PAPER)
    line(c, [(-120, -150), (-170, -200 + 14 * math.sin(t * 12)), (-160, -250 + 20 * math.sin(t * 12))], 26, INK, smooth=True); line(c, [(-120, -150), (-170, -200 + 14 * math.sin(t * 12)), (-160, -250 + 20 * math.sin(t * 12))], 13, PAPER, smooth=True)
    ink(c, [(-130, -170), (-40, -182), (70, -186), (124, -150), (110, -80), (20, -66), (-100, -66), (-140, -110)], PAPER, d=(-14, -12), lw=7); flat(c, [(-70, -176), (10, -180), (30, -130), (-20, -104), (-76, -126)], INK, True)
    ink(c, [(80, -250), (150, -268), (196, -236), (258, -212), (254, -176), (180, -160), (100, -160), (72, -200)], PAPER, d=(-10, -10), lw=7); ink(c, [(84, -248), (62, -300), (118, -262)], INK, lw=6); ink(c, [(130, -260), (150, -310), (170, -250)], INK, lw=6); dot(c, 170, -222, 9, INK); disc(c, 256, -204, 14, INK, d=None, rim=False); line(c, [(250, -184), (214, -178)], 6, INK); line(c, [(84, -176), (126, -156)], 14, RED); c.restore()
def cart(c, x, y, s, t=0, sd=1):
    """A pushcart full of what other people threw away. Handles on the left."""
    c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(sd)
    box(c, -110, -330, 90, 250, INK, -.3, lw=7); disc(c, 60, -330, 88, PAPER, lw=7); disc(c, 60, -330, 40, INK, d=None, lw=6); box(c, 190, -300, 120, 170, RED, .25, lw=7); line(c, [(-10, -260), (10, -470)], 16, INK); line(c, [(-10, -260), (10, -470)], 7, PAPER); ink(c, [(-50, -470), (70, -470), (110, -390), (-90, -390)], PAPER, smooth=False, lw=7); box(c, -30, -260, 150, 100, COAL, .1, lw=7); [line(c, [(130 + 18 * i, -420), (120 + 18 * i, -300)], 6, INK) for i in range(4)]
    line(c, [(-420, -270), (-240, -190)], 26, INK); line(c, [(-420, -270), (-240, -190)], 13, PAPER); slab(c, -250, -230, 290, -110, PAPER, d=(-14, -12), lw=8); [line(c, [(-250, y0), (290, y0)], 5, INK) for y0 in (-190, -150)]
    for wx in (0,): disc(c, wx + 20, -90, 90, INK, lw=7); dot(c, wx + 20, -90, 68, PAPER); [line(c, [(wx + 20, -90), (wx + 20 + math.cos(t + i * math.pi / 4) * 68, -90 + math.sin(t + i * math.pi / 4) * 68)], 9, INK) for i in range(8)]; dot(c, wx + 20, -90, 18, RED)
    c.restore()
def brown(c, y, sd=1, x0=-30, n=4, w=290, h=820, lit=None):
    """A row of New York houses by day."""
    r = random.Random(sd)
    for i in range(n):
        x, hh, cc = x0 + i * w, h + r.uniform(-60, 60), (RED, PAPER, COAL, PAPER)[(i + sd) % 4]; slab(c, x, y - hh, x + w - 6, y, cc, d=(-14, -10), lw=8); slab(c, x - 10, y - hh - 34, x + w + 4, y - hh + 12, INK if cc != COAL else PAPER, d=None, lw=6); lc = PAPER if dark(cc) else INK
        for j in range(3):
            for q in range(2): xx, yy = x + 44 + 124 * q, y - hh + 60 + 200 * j; slab(c, xx, yy, xx + 76, yy + 124, INK if cc != COAL else PAPER, d=None, rim=False, lw=5); line(c, [(xx, yy + 62), (xx + 76, yy + 62)], 5, lc if cc != COAL else INK)
        slab(c, x + 100, y - 150, x + 190, y, INK, d=None, rim=True, lw=6)
def shop(c, x, y, w, name_, col):
    slab(c, x, y - 560, x + w, y, PAPER, d=(-14, 0), lw=8); slab(c, x + 20, y - 540, x + w - 20, y - 440, INK, d=None, lw=5); put(c, name_, x + w / 2, y - 462, 66, PAPER, font='Anton'); n = 6; q = (w + 30) / n
    for i in range(n): ink(c, [(x - 15 + q * i, y - 440), (x - 15 + q * (i + 1), y - 440), (x - 15 + q * (i + 1), y - 350), (x - 15 + q * (i + .5), y - 326), (x - 15 + q * i, y - 350)], col if i % 2 == 0 else PAPER, smooth=False, d=None, lw=6)
    slab(c, x + 30, y - 300, x + w * .60, y - 80, INK, d=None, lw=6); slab(c, x + w * .68, y - 300, x + w - 26, y, col, d=(-8, 0), lw=6)
def agent(c, x, y, s, **k): k.setdefault('eyes', 'slit'); return person(c, x, y, s, hat='fedora', band=PAPER, coat=INK, belt=False, tie=INK, **k)
def boy(c, x, y, s, **k): k.setdefault('eyes', 'dot'); return person(c, x, y, s, hat='cap', shadow=False, belt=False, long_=False, **k)
def pin(c, x, y, k, s=1.0):
    if k <= 0: return
    y2 = y - 160 * (1 - k); line(c, [(x, y2), (x + 14 * s, y2 - 46 * s)], 6 * s, INK); disc(c, x + 16 * s, y2 - 56 * s, 21 * s, RED, d=(-5 * s, -5 * s), lw=5 * s)
def day(c, y=1330, sun=None): rect(c, 0, 0, W, H, PAPER); (dot(c, sun[0], sun[1], sun[2], RED) if sun else None); rect(c, 0, y, W, H, INK)
def flakes(c, t, n=60, col=INK, v=260):
    r = random.Random(5); [ (ring(c, (r.uniform(0, W) + 40 * math.sin(t * 2 + i)) % W, (r.uniform(0, H) + t * v * r.uniform(.7, 1.2)) % H, r.uniform(6, 13), 4, col) if col == INK else dot(c, (r.uniform(0, W) + 40 * math.sin(t * 2 + i)) % W, (r.uniform(0, H) + t * v * r.uniform(.7, 1.2)) % H, r.uniform(5, 11), col)) for i in range(n)]
# ---------- the shots ----------
def s_bill(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 660, 20, 0, 1500, INK, turn=.06 * t, k=.30); z = 1 + .05 * ease(u); dollar(c, 540, 690 + 8 * math.sin(t * 4), 880 * z, -.05); [hand(c, x, 930, .95, rot=r, pose='pinch', sleeve=INK, flip=f) for x, r, f in ((150, .25, True), (930, -.25, False))]
def s_spell(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 1000), (W, 800), (W, H), (0, H)], INK, k=.22, size=15); slab(c, -30, 560, W + 30, 900, PAPER, d=(0, -14), lw=10); w = width('WAHSINGTON', 176, 'Anton'); put(c, 'WAHSINGTON', 540, 796, 176, INK, font='Anton'); a = 540 - w / 2 + width('WA', 176, 'Anton'); b = a + width('HS', 176, 'Anton'); k = ease(ramp(t, .15, .55)); mx = lerp(1000, (a + b) / 2, k); my = lerp(250, 730, k)
    magnifier(c, mx, my, 178, lambda: (rect(c, 0, 400, W, 1100, PAPER), c.save(), c.translate(mx, my), c.scale(1.3, 1.3), c.translate(-(a + b) / 2, -730), put(c, 'WA', a, 796, 176, INK, 'r', font='Anton'), put(c, 'HS', a, 796, 176, RED, 'l', font='Anton'), put(c, 'INGTON', b, 796, 176, INK, 'l', font='Anton'), c.restore()), rot=-.5)
    if t > T_(hook, 7, 4) - .05: big(c, 'OOPS', 540, 380, 220, k=out_back(ramp(t, T_(hook, 7, 4) - .05, T_(hook, 7, 4) + .12), 2), rot=-.05)
def s_walk(c, t, u, d):
    day(c, 1330, (850, 230, 90)); brown(c, 1330, 2); x = lerp(120, 560, u); [agent(c, ax, 1335, 760, look=-lk, flip=False, armL=(10, 6), armR=(60, 100) if i else (10, 6)) for i, (ax, lk) in enumerate(((300, .9), (850, -.9)))]; cart(c, x + 330, 1350, .62, t * 5); old(c, x, 1350, 640, look=.8, armL=(40, 40), armR=(44, 40), walk=.4 * math.sin(t * 8), mouth='smile', coat=PAPER)
def counter(c, col=INK, kind=0):
    rect(c, 0, 0, W, H, col); pool(c, 540, 700, 980, core=.12, top=.75) if dark(col) else rays(c, 540, 760, 20, 0, 1500, INK, k=.25, turn=.05 * kind); slab(c, -20, 1290, W + 20, 1360, PAPER, d=(0, -14), lw=9); rect(c, 0, 1360, W, H, INK)
def s_ten(c, t, u, d): counter(c, RED); till(c, 510, 1290, 1.04, '10 YEARS', ramp(t, .10, .28), ease(ramp(t, .12, .35)) * .0, t=ease(ramp(t, 0, .12)) * 2.4)
def s_ny(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); dot(c, 540, 420, 260, RED); [slab(c, x, 1100 - h, x + w, 1500, INK, d=(-12, 0), lw=6) for x, w, h in ((20, 150, 380), (190, 120, 560), (720, 130, 500), (880, 170, 340))]; ink(c, [(470, 1200), (470, 520), (500, 520), (500, 380), (524, 380), (540, 220), (556, 380), (580, 380), (580, 520), (610, 520), (610, 1200)], INK, smooth=False, d=(-10, 0), lw=6); brown(c, 1330 + 70, 1, h=420); rect(c, 0, 1400, W, H, INK); label(c, 'NEW YORK, 1938', 540, 200, 84, rot=-.02)
def s_him(c, t, u, d):
    """Two chairs, one of them empty."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 460, 760, core=.15, top=.85); line(c, [(540, 0), (540, 190)], 6, PAPER); ink(c, [(430, 270), (480, 190), (600, 190), (650, 270)], RED, smooth=False, lw=7)
    slab(c, 800, 700, 832, 1330, PAPER, d=(-6, 0), lw=6); [slab(c, 800 + 0, 700 + 90 * i, 960, 730 + 90 * i, PAPER, d=(0, -5), lw=6) for i in range(3)]; slab(c, 928, 700, 960, 1330, PAPER, d=(-6, 0), lw=6); old(c, 270, 1540, 1080, look=.5, eyes='shut' if .9 < t < 1.05 else 'dot', hat=None, hair_='x', armL=(12, 8), armR=(34, 70), coat=COAL); slab(c, 120, 1110, 960, 1170, PAPER, d=(0, -12), lw=8); slab(c, 160, 1170, 920, 1420, RED, d=(-14, 0), lw=8); [line(c, [(x, 1180), (x, 1410)], 6, INK) for x in range(220, 900, 90)]; rect(c, 0, 1420, W, H, INK)
    disc(c, 620, 1090, 80, PAPER, 24, d=(0, -6), lw=6); slab(c, 420, 1020, 490, 1106, RED, d=(-7, -7), lw=6); [line(c, [(440 + 26 * i, 990), (432 + 26 * i + 10 * math.sin(t * 4 + i), 950), (446 + 26 * i, 910)], 6, PAPER, smooth=True) for i in range(2)]
def s_junk(c, t, u, d):
    day(c, 1330, (180, 260, 90)); brown(c, 1330, 3, h=640); x = lerp(60, 330, u); cart(c, x + 440, 1350, .95, t * 4); old(c, x, 1355, 860, look=.8, armL=(38, 44), armR=(42, 44), walk=.45 * math.sin(t * 8)); dog(c, x + 470, 1520, .62, t, walk=1) if 0 else None
def s_kitchen(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 4, INK) for y in range(1000, 1400, 80)]; [line(c, [(x, 1000), (x, 1330)], 4, INK) for x in range(60, W, 110)]; rect(c, 0, 1330, W, H, INK); slab(c, 90, 180, 420, 560, INK, d=(-14, -12), lw=9); moon(c, 300, 300, 44); line(c, [(255, 180), (255, 560)], 12, PAPER)
    for j, y in enumerate((640, 0)):
        if j: continue
        line(c, [(0, y - 40), (540, y + 26), (W, y - 40)], 6, INK, smooth=True)
        for i in range(4): on = ramp(t, .12 + .28 * i, .3 + .28 * i); xx = 170 + 250 * i; (dollar(c, xx, y + 130 + 50 * (1 - on), 230, math.pi / 2 * 0 + .05 * math.sin(t * 3 + i), name='') if on > 0 else None); (slab(c, xx - 12, y - 24, xx + 12, y + 50, RED, d=None, lw=5) if on > 0 else None)
    slab(c, 640, 980, 1100, 1330, COAL, d=(-16, -14), lw=9); [disc(c, 730 + 190 * i, 978, 70, INK, 18, d=None, rim=True, lw=6) for i in range(2)]; ink(c, [(660, 960), (650, 860), (690, 800), (780, 800), (820, 860), (810, 960)], RED, d=(-12, -10), lw=8); line(c, [(690, 800), (735, 740), (782, 800)], 10, INK, smooth=True); a, b = old(c, 230, 1650, 1000, look=.7, hat=None, hair_='x', armR=(96, 40), armL=(12, 8), coat=COAL, specs=True)
def s_badly(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'bad', lambda X, Y: .55 * np.clip((Y - 500) / 1300, 0, 1), INK); c.save(); c.translate(540, 540); z = 2.3 + .1 * u; c.scale(z, z); c.rotate(-.04); dollar(c, 0, 20, 1000, 0); c.restore(); big(c, 'BADLY.', 540, 1290, 230, k=out_back(ramp(t, .02, .2), 2), rot=-.04)
def shopper(c, t, bill=True):
    rect(c, 0, 0, W, H, PAPER); [rect(c, 0, 170 + 190 * i, W, 180 + 190 * i, INK) for i in range(3)]; r = random.Random(4); [slab(c, 40 + 92 * i, 170 + 190 * j - r.uniform(80, 130), 104 + 92 * i, 170 + 190 * j, (INK, RED, PAPER)[(i * 2 + j) % 3], d=(-6, -6), lw=5) for i in range(11) for j in range(3)]
def s_why(c, t, u, d):
    shopper(c, t); k = ease(ramp(t, .35, .85)); person(c, 790, 1560, 1050, hat=None, hair_='x', tash=True, look=-.6, coat=PAPER, tie=RED, belt=False, eyes='dot', armL=(48, 36), mouth='smile'); old(c, 250, 1600, 900, look=.8, armR=(58, 36), mouth='smile', coat=COAL); dollar(c, lerp(470, 600, k), 1010, 230, .1 * math.sin(t * 5), name=''); slab(c, -20, 1200, W + 20, 1290, RED, d=(0, -14), lw=9); rect(c, 0, 1290, W, H, INK)
def s_ring1(c, t, u, d): counter(c); till(c, 510, 1290, 1.04, '1.00', ramp(t, .06, .22), t=ease(ramp(t, 0, .10)) * 2.4)
def s_shops(c, t, u, d):
    day(c, 1330); z = lerp(0, -1240, ease(ramp(t, .1, d - .15))); names = (('CIGARS', RED), ('GROCERY', INK), ('NEWS', RED), ('BAKERY', INK), ('DRUGS', RED)); c.save(); c.translate(z, 0)
    for i, (n_, col) in enumerate(names):
        x = 40 + 455 * i; shop(c, x, 1330, 430, n_, col); on = ramp(t, .08 + .42 * i, .28 + .42 * i); (dollar(c, x + 215, lerp(420, 640, out_back(on, 1.4)), 260, .06 * (-1) ** i, name='') if on > 0 else None); q = ramp(t, .34 + .42 * i, .46 + .42 * i)
        if q > 0: line(c, [(x + 90, 830), (x + 90 + 250 * q, 1180)], 30, INK); line(c, [(x + 90, 830), (x + 90 + 250 * q, 1180)], 18, RED); line(c, [(x + 340, 830), (x + 340 - 250 * q, 1180)], 30, INK); line(c, [(x + 340, 830), (x + 340 - 250 * q, 1180)], 18, RED)
    c.restore(); label(c, 'ONE, AND NEVER AGAIN', 540, 230, 64, rot=-.02)
def s_drawer(c, t, u, d):
    """In it goes, and nobody looks down."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 520, 900, core=.1, top=.7); person(c, 540, 1950, 1500, hat=None, hair_='x', tash=True, look=.9, coat=PAPER, tie=RED, belt=False, eyes='shut', mouth='talk' if int(t * 8) % 2 else 'flat', armL=(24, 40), armR=(24, 40)); slab(c, 130, 1130, 950, 1330, RED, d=(-16, -14), lw=9); slab(c, 170, 1160, 910, 1300, INK, d=None, lw=6); k = ease(ramp(t, .1, .55)); [dollar(c, 340 + 200 * (i % 3), 1240 - 8 * i, 210, .03 * (-1) ** i, bad=False) for i in range(6)]; dollar(c, 540, lerp(700, 1200, k), 330, .3 * (1 - k), name='')
def s_agents(c, t, u, d):
    rect(c, 0, 0, W, H, INK); beam(c, 540, -40, math.pi / 2, .75, 1500); [agent(c, x, 1620, 1080, look=lk, armR=(30, 70) if lk > 0 else (10, 6), armL=(30, 70) if lk < 0 else (10, 6)) for x, lk in ((210, .7), (870, -.7))]; slab(c, 160, 1180, 920, 1250, PAPER, d=(0, -12), lw=8); dollar(c, 540, 1040, 420, 0); magnifier(c, 540 + 60 * math.sin(t * 3), 1030, 90, lambda: dollar(c, 540, 1040, 640, 0), rot=-.7) if 0 else None; label(c, 'SECRET SERVICE', 540, 230, 74, rot=-.02)
def s_file(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'fil', lambda X, Y: .5 * np.clip((Y - 700) / 1100, 0, 1), INK); k = out_cubic(ramp(t, 0, .25)); c.save(); c.translate(540, lerp(1900, 740, k)); c.rotate(-.04); ink(c, [(-400, -430), (-120, -430), (-80, -360), (400, -360), (400, 440), (-400, 440)], PAPER, smooth=False, d=(-18, -14), lw=10); put(c, 'FILE NO.', -240, -372, 50, INK) if 0 else None; put(c, 'FILE NUMBER', 0, -210, 80); kk = T_(hunt, 8, 4); big(c, '880', 0, 200, 420, col=RED, drop=INK, edge=PAPER, k=out_back(ramp(t, kk - .05, kk + .14), 2)); c.restore()
def s_pins(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 0), (W, 0), (W, H), (0, H)], INK, k=.20, size=16); isl = [(520, 90), (640, 130), (650, 420), (720, 700), (700, 980), (600, 1250), (500, 1360), (430, 1230), (400, 960), (420, 600), (470, 300)]; ink(c, isl, PAPER, d=None, lw=11); c.save(); c.new_path(); curve(c, isl); c.clip(); [line(c, [(300, 120 + 56 * i), (800, 90 + 56 * i)], 4, INK, a=.6) for i in range(25)]; [line(c, [(440 + 52 * i, 60), (420 + 52 * i, 1400)], 4, INK, a=.6) for i in range(6)]; line(c, [(600, 90), (560, 600), (480, 1360)], 12, INK, smooth=True); c.restore(); label(c, 'MANHATTAN', 830, 250, 58, rot=.03)
    r = random.Random(21); [pin(c, x, y, ease(ramp(t, .08 + .040 * i, .20 + .040 * i)), 1.5) for i, (x, y) in enumerate(sorted(((r.uniform(450, 660), r.uniform(230, 1180)) for _ in range(28)), key=lambda p: r.random()))]
    hand(c, 700, 640 + 40 * math.sin(t * 20), .8, rot=-.8, pose='pinch', sleeve=INK, cuff=PAPER)
def s_warn(c, t, u, d):
    rect(c, 0, 0, W, H, RED); r = random.Random(6)
    for i in range(34):
        x, v, a0 = r.uniform(40, W - 40), r.uniform(420, 820), r.uniform(-.4, .4); y = (r.uniform(-1900, 900) + t * v) ; c.save(); c.translate(x + 40 * math.sin(t * 3 + i), y); c.rotate(a0 + .25 * math.sin(t * 4 + i)); s = .62; c.scale(s, s); sheet(c, 0, 0, 260, 330); rect(c, -130, -165, 130, -80, INK); put(c, 'WARNING', 0, -100, 62, PAPER, font='Anton'); dollar(c, 0, -10, 190, 0); typed_lines(c, -100, 60, 200, 3, 30, 9, sd=i); c.restore()
    big(c, '200,000', 540, 760, 290, k=out_back(ramp(t, T_(hunt, 17, 15), T_(hunt, 17, 15) + .2), 2), rot=-.04); (label(c, '10,000 SHOPS', 540, 930, 84, rot=-.04) if t > T_(hunt, 22, 15) else None)
def s_nosale(c, t, u, d): counter(c); till(c, 510, 1290, 1.04, 'NO SALE', ramp(t, .04, .20), ease(ramp(t, .10, .3)), t=2.4, inside=lambda: line(c, [(60, -110), (90, -96), (120, -110)], 6, PAPER, smooth=True))
def s_trap(c, t, u, d):
    """The kind of trap that works on the other kind of man."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 800, 900, core=.1, top=.7); rect(c, 0, 1330, W, H, COAL); slab(c, 90, 1230, 990, 1330, PAPER, d=(-14, -14), lw=9); ink(c, [(520, 1230), (560, 1010), (700, 940), (840, 1010), (880, 1230)], GOLD, d=(-22, -18), lw=9); put(c, '$', 700, 1160, 190, INK, font='Anton'); ink(c, [(650, 960), (640, 900), (760, 900), (750, 960)], GOLD, lw=8); a = lerp(-.62, -.55, .5 + .5 * math.sin(t * 6)); c.save(); c.translate(150, 1230); c.rotate(a - .35); line(c, [(0, 0), (700, 0)], 38, INK); line(c, [(0, 0), (700, 0)], 22, RED); line(c, [(690, -10), (690, 70)], 34, INK); line(c, [(690, -10), (690, 70)], 18, RED); c.restore(); [ring(c, 150, 1230, 60 - 14 * i, 7, PAPER) for i in range(3)]
    person(c, lerp(60, 235, ease(ramp(t, .1, d))), 1232, 560, hat='top', look=.9, tash=True, shadow=False, eyes='wide', tie=RED, armR=(70, 30), armL=(20, 20), mouth='smile'); label(c, 'FOR GREEDY MEN', 540, 260, 74, rot=-.02)
def s_little(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 800, 900, core=.1, top=.7); rect(c, 0, 1330, W, H, COAL); slab(c, 90, 1230, 990, 1330, PAPER, d=(-14, -14), lw=9); ink(c, [(520, 1230), (560, 1010), (700, 940), (840, 1010), (880, 1230)], GOLD, d=(-22, -18), lw=9); put(c, '$', 700, 1160, 190, INK, font='Anton'); c.save(); c.translate(150, 1230); c.rotate(-.94); line(c, [(0, 0), (700, 0)], 38, INK); line(c, [(0, 0), (700, 0)], 22, RED); c.restore(); x = lerp(120, 700, u); old(c, x, 1345, 520, look=.9, walk=.5 * math.sin(t * 10), coat=PAPER, armL=(12, 8), armR=(12, 8)); dog(c, x + 190, 1345, .62, t, walk=1)
def s_15(c, t, u, d): counter(c, RED); till(c, 510, 1290, 1.04, '$15', ramp(t, .04, .20), t=ease(ramp(t, 0, .10)) * 2.4)
def s_list(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 5, INK) for y in (520, 900)]; ks = [out_back(ramp(t, max(0, T_(greed, i, 17) - .05), T_(greed, i, 17) + .13), 1.8) for i in (17, 18, 23)]
    if ks[0] > .01: c.save(); c.translate(540, 310); c.scale(ks[0], ks[0]); ink(c, [(-250, 90), (-270, -20), (-190, -100), (0, -120), (190, -100), (270, -20), (250, 90)], RED, d=(-20, -16), lw=9); [line(c, [(-130 + 110 * i, -80), (-90 + 110 * i, 0)], 14, INK) for i in range(3)]; c.restore()
    if ks[1] > .01: c.save(); c.translate(540, 710); c.scale(ks[1], ks[1]); c.rotate(-.1); ink(c, [(-20, -26), (270, -26), (270, 26), (230, 26), (230, 84), (186, 84), (186, 26), (150, 26), (150, 66), (110, 66), (110, 26), (-20, 26)], GOLD, smooth=False, lw=8); disc(c, -110, 0, 110, GOLD, lw=9); disc(c, -120, 0, 46, PAPER, d=None, lw=8); c.restore()
    if ks[2] > .01: dog(c, 480, 1330 + 90 * (1 - ks[2]), 1.25, t); box(c, 880, 1290, 160, 34, PAPER, .1, lw=7); [disc(c, 880 + q * 84, 1290 + q * 8 + z, 26, PAPER, lw=6) for q in (-1, 1) for z in (-16, 16)]
    rect(c, 0, 1330, W, H, INK)
def house(c, y, burn=0, t=0):
    slab(c, 250, y - 1050, 830, y, RED, d=(-20, -14), lw=10); slab(c, 225, y - 1110, 855, y - 1040, INK, d=(0, -10), lw=8, rim=True)
    for j in range(4):
        for i in range(3): xx, yy = 310 + 170 * i, y - 960 + 240 * j; top = j == 0 and i == 1; slab(c, xx, yy, xx + 120, yy + 160, PAPER if top else INK, d=None, rim=not top, lw=8); (line(c, [(xx, yy + 80), (xx + 120, yy + 80)], 6, PAPER) if not top else None)
def flame(c, x, y, s, t, sd=0):
    a = math.sin(t * 11 + sd) * 12; ink(c, [(x - 60 * s, y), (x - 74 * s, y - 70 * s), (x - 30 * s + a, y - 150 * s), (x + a, y - 230 * s), (x + 34 * s + a, y - 140 * s), (x + 72 * s, y - 70 * s), (x + 56 * s, y)], GOLD, d=None, lw=8); ink(c, [(x - 30 * s, y), (x - 34 * s, y - 40 * s), (x + a * .6, y - 120 * s), (x + 34 * s, y - 40 * s), (x + 28 * s, y)], RED, d=None, lw=6)
def s_fire(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 420, 700, core=.05, top=.6); house(c, 1330); [disc(c, 540 + 50 * math.sin(i * 2.1 + t * 2), 300 - 70 * i - (t * 60) % 70, 70 + 22 * i, COAL, d=(-12, -10), lw=6) for i in range(4)]; flame(c, 540, 530, 1.1, t); rect(c, 0, 1330, W, H, PAPER); [line(c, [(910, 1330), (700 - 0, 460)], 26, PAPER), line(c, [(990, 1330), (760, 440)], 26, PAPER)] ; [line(c, [(lerp(910, 700, q / 12), lerp(1330, 460, q / 12)), (lerp(990, 760, q / 12), lerp(1330, 440, q / 12))], 12, PAPER) for q in range(1, 12)]; person(c, 880, 1240 - 60 * ease(u), 420, hat='kepi', band=RED, coat=COAL, back=True, armL=(130, 20), armR=(140, 20), long_=False)
def s_throw(c, t, u, d):
    rect(c, 0, 0, W, H, INK); slab(c, -40, -40, 560, H + 40, RED, d=(-20, 0), lw=10); slab(c, 90, 300, 470, 820, PAPER, d=(-12, -12), lw=10); rect(c, 120, 330, 440, 790, INK); person(c, 300, 1180, 820, hat='kepi', band=RED, coat=COAL, look=.8, armR=(80, 30), armL=(70, 30), long_=False, eyes='slit'); slab(c, 60, 790, 500, 850, PAPER, d=(0, -10), lw=9); slab(c, -40, 850, 552, H, RED, d=None, lw=1); [line(c, [(0, y), (550, y)], 4, INK) for y in range(920, 1900, 90)]
    for i in range(9):
        a = t * 1.15 - .16 * i + .55
        if a <= 0: continue
        x, y = 470 + 330 * a + 60 * (i % 3), 520 - 260 * a + 900 * a * a; c.save(); c.translate(x, y); c.rotate(a * (3 + i % 4) * (-1) ** i); k = i % 5
        if k == 0: slab(c, -70, -80, 70, 80, PAPER, d=(-8, -8), lw=7); [line(c, [(-70, q), (70, q)], 6, INK) for q in (-30, 20)]
        if k == 1: disc(c, 0, 0, 80, COAL, lw=7); disc(c, 0, 0, 36, INK, d=None, rim=True, lw=5)
        if k == 2: dollar(c, 0, 0, 190, 0)
        if k == 3: slab(c, -60, -44, 60, 44, GOLD, d=(-8, -8), lw=7); c.save(); c.scale(-1, 1); put(c, '1', 0, 34, 80, INK, font='Anton'); c.restore()
        if k == 4: line(c, [(0, 60), (0, -60)], 16, PAPER); ink(c, [(-60, -60), (60, -60), (90, 0), (-90, 0)], RED, smooth=False, lw=7)
        c.restore()
def drift(c, y0, y1, k):
    ink(c, [(-60, 1700), (-60, lerp(y0 + 260, y1 + 160, k)), (180, lerp(y0 + 160, y1 + 60, k)), (420, lerp(y0 + 40, y1, k)), (640, lerp(y0, y1 - 40, k)), (860, lerp(y0 + 130, y1 + 40, k)), (1140, lerp(y0 + 240, y1 + 130, k)), (1140, 1700)], PAPER, d=(18, -20), lw=9)
def s_snow(c, t, u, d):
    rect(c, 0, 0, W, H, INK); [slab(c, x, 200, x + 340, 1400, COAL, d=(-10, 0), lw=6) for x in (-120, 860)]; k = ease(u); box(c, 330, 1130, 200, 200, RED, -.3, lw=8); disc(c, 620, 1100, 120, COAL, lw=8); disc(c, 620, 1100, 54, INK, d=None, rim=True); box(c, 800, 1170, 160, 220, PAPER, .4, lw=8); line(c, [(480, 1150), (430, 900)], 18, PAPER); ink(c, [(360, 900), (480, 860), (540, 940), (400, 990)], GOLD, smooth=False, lw=7); dollar(c, 520, 1240, 200, .2); drift(c, 1380, 960, k); rect(c, 0, 1500, W, H, PAPER); flakes(c, t, 90, PAPER, 420)
def s_dig(c, t, u, d):
    day(c, 1900, (840, 260, 90)); slab(c, -60, 260, 200, 1500, RED, d=(-14, 0), lw=9); [line(c, [(-60, y), (200, y)], 4, INK) for y in range(330, 1400, 80)]; k = ramp(t, T_(fire, 25, 19) - .1, T_(fire, 25, 19) + .15); k2 = 0
    [boy(c, x, 1300, 620, look=lk, coat=cc, armR=ar, armL=al, mouth='o' if k > .5 else 'flat') for x, lk, cc, ar, al in ((330, .7, INK, (40, 60) if k < .5 else (130, 20), (10, 6)), (640, -.2, PAPER, (12, 8), (40, 60) if k < .5 else (120, 20)), (900, -.8, COAL, (14, 8), (60, 50)))]; drift(c, 1130, 1130, 1); rect(c, 0, 1500, W, H, PAPER); [flat(c, [(x, 1290 + 30 * i), (x + 60, 1276 + 30 * i), (x + 110, 1300 + 30 * i), (x + 40, 1316 + 30 * i)], INK, True) for i, x in enumerate((430, 610))]
    if k > 0: [dollar(c, 540 + (i - 1) * 270, lerp(1180, 520 + 50 * (i % 2), out_back(k, 1.3)), 250, .1 * (i - 1), name='') for i in range(3)]
    if k2 > 0: c.save(); c.translate(540, lerp(1300, 790, out_back(k2, 1.3))); slab(c, -170, -78, 170, 78, GOLD, d=(-12, -10), lw=9); c.scale(-1, 1); put(c, 'ONE', 0, 44, 120, INK, font='Anton'); c.restore()
def s_plates(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 860, core=.12, top=.8); k = out_back(ramp(t, 0, .3), 1.3)
    for q, (x, y, rr) in enumerate(((400, 560, -.10), (680, 860, .08))): c.save(); c.translate(x, lerp(1700, y, k)); c.rotate(rr + .02 * math.sin(t * 4 + q)); slab(c, -310, -150, 310, 150, GOLD, d=(-16, -14), lw=10); c.rectangle(-280, -122, 560, 244); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.scale(-1, 1); put(c, 'ONE' if q == 0 else 'DOLLAR', 0, 66, 180 if q == 0 else 150, INK, font='Anton'); c.restore()
    drift(c, 1250, 1180, u); rect(c, 0, 1500, W, H, PAPER); flakes(c, t, 40, PAPER, 200)
def s_poker(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 560, 760, core=.15, top=.8); [boy(c, x, 1560 + y, 940, look=lk, coat=cc, eyes='slit' if i == 0 else 'dot', mouth='smile' if i == 1 else 'flat', armL=(30, 90), armR=(30, 90)) for i, (x, y, lk, cc) in enumerate(((200, 0, .8, COAL), (540, -60, 0, PAPER), (880, 0, -.8, INK)))]; disc(c, 540, 1290, 620, RED, 150, d=(0, -14), lw=9); k = ease(ramp(t, .2, .6)); dollar(c, 540, lerp(1180, 1260, k), 300, .1 - .15 * k, name='')
    for i, x in enumerate((230, 540, 850)): [box(c, x + 34 * (q - 1), 1080 - 8 * (q == 1), 66, 96, PAPER, .22 * (q - 1), lw=5) or put(c, '?', x + 34 * (q - 1), 1100, 50, RED, font='Anton') for q in range(3)]
    [disc(c, 330 + 24 * (i % 2), 1260 - 14 * i, 30, GOLD, 12, d=None, lw=4) for i in range(4)]; rect(c, 0, 1440, W, H, INK)
def s_father(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); slab(c, 160, 120, 920, 1900, INK, d=None, rim=False); pool(c, 540, 520, 700, core=.05, top=.6) if 0 else None; person(c, 540, 1980, 1480, hat=None, hair_='x', tash=True, specs=True, eyes='dot', look=-.1, coat=COAL, tie=RED, belt=False, armL=(30, 100), armR=(30, 100), mouth='flat'); k = ease(ramp(t, .1, .5)); dollar(c, 540, lerp(1400, 1130, k), 520, .04 * math.sin(t * 4))
def s_looks(c, t, u, d):
    """At last: an eye."""
    rect(c, 0, 0, W, H, RED); k = out_back(ramp(t, .0, .22), 1.2); h = 380 * k; ink(c, [(-40, 760), (240, 760 - h * .8), (540, 760 - h), (840, 760 - h * .8), (1120, 760), (840, 760 + h * .72), (540, 760 + h * .86), (240, 760 + h * .72)], PAPER, d=(0, -26), lw=14); dot(c, 540, 750, min(290, h * .8), INK); ring(c, 540, 750, min(260, h * .7), 10, PAPER); dollar(c, 540, 760, 400 * k, 0, name=''); line(c, [(60, 330), (540, 180), (1020, 330)], 80, INK, smooth=True)
def s_door(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rect(c, 270, 200, 810, 1500, PAPER); c.rectangle(270, 200, 540, 1300); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); ink(c, [(270, 200), (110, 130), (110, 1600), (270, 1500)], RED, smooth=False, lw=9); old(c, 540, 1500, 960, look=0, coat=COAL, hat=None, hair_='x', mouth='talk' if int(t * 9) % 2 else 'smile', armL=(20, 20), armR=(40, 100)); [agent(c, x, 2130, 1250, back=True) for x in (120, 960)]; rect(c, 0, 1500, W, H, INK, 0)
def s_one(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 900), (W, 700), (W, H), (0, H)], INK, k=.25, size=15); old(c, 440, 2010, 1500, look=.4, coat=COAL, hat=None, hair_='x', mouth='talk' if int(t * 9) % 2 else 'smile', armL=(10, 8), armR=(10, 8)); hand(c, 860, 690, 1.25, rot=.08 * math.sin(t * 4), pose='point', sleeve=COAL)
    big(c, '1', 860, 520, 260, col=RED, drop=INK, edge=PAPER, k=out_back(ramp(t, T_(never, 6), T_(never, 6) + .18), 2))
def s_sum(c, t, u, d):
    counter(c); k = ease(ramp(t, .1, d)); till(c, 540, 1290, 1.02, 'TOTAL', ramp(t, .04, .2), t=2.4 + t * 6); c.save(); c.translate(790, 610); ph = 40 + 640 * k; r = random.Random(3); p = [(-110, 0), (110, 0), (120, ph * .5), (100, ph)] + [(100 - 20 * i, ph + (14 if i % 2 else 0)) for i in range(1, 11)] + [(-110, ph * .5)]; ink(c, p, PAPER, smooth=False, d=(-8, 0), lw=7); [put(c, '1.00', 70, ph - 24 - 52 * i, 42, INK, 'r') for i in range(int((ph - 20) / 52))]; c.restore()
def s_5000(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'fiv', lambda X, Y: .5 * np.clip((900 - Y) / 900, 0, 1), INK); r = random.Random(14)
    for i in range(120):
        on = ramp(t, .008 * i, .008 * i + .12)
        if on > 0: j = i // 6; y = 1420 - 46 * j + r.uniform(-14, 14); dollar(c, 90 + 180 * (i % 6) + r.uniform(-40, 40), lerp(y - 500, y, on * on), 270, r.uniform(-.3, .3))
    k = T_(sum_, 5, 5); big(c, '5,000+', 540, 480, 330, k=out_back(ramp(t, k, k + .2), 2), rot=-.04)
def s_cost(c, t, u, d):
    """Every bad one stopped with somebody."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 4, INK, a=.4) for y in range(200, 1300, 220)]; rect(c, 0, 1330, W, H, INK); person(c, 400, 1480, 1080, hat='lady', dress=True, collar=False, coat=RED, band=PAPER, look=.3, mouth='frown', eyes='dot', armL=(14, 10), armR=(70, 24), belt=False); k = ramp(t, T_(sum_, 16, 9) - .05, T_(sum_, 16, 9) + .15); dollar(c, 790, 800, 330, .08 * math.sin(t * 5), name=''); [line(c, [(650, 700), (650 + 290 * k, 910)], 34, INK), line(c, [(650, 700), (650 + 290 * k, 910)], 20, RED), line(c, [(940, 700), (940 - 290 * k, 910)], 34, INK), line(c, [(940, 700), (940 - 290 * k, 910)], 20, RED)] if k > 0 else None; (label(c, '- $1.00', 820, 1060, 90, RED, rot=-.04) if k > .5 else None)
def s_year(c, t, u, d):
    rect(c, 0, 0, W, H, INK); bricks(c, 40, 60, 1040, 1330, k=.16, a=.5); rect(c, 300, 200, 780, 640, PAPER); dot(c, 660, 340, 60, RED); [line(c, [(x, 180), (x, 660)], 40, INK) or line(c, [(x, 180), (x, 660)], 22, PAPER) for x in (380, 500, 620, 740)] ; old(c, 540, 1560, 860, look=0, hat=None, hair_='x', coat=COAL, buttons=True); n = int(ramp(t, .2, d - .2) * 24); [line(c, [(110 + 30 * (i % 6) + (110 if False else 0), 800 + 110 * (i // 6)), (110 + 30 * (i % 6), 870 + 110 * (i // 6))], 9, PAPER) if i % 6 < 5 else line(c, [(100, 855 + 110 * (i // 6)), (242, 815 + 110 * (i // 6))], 9, RED) for i in range(n)]
def s_out(c, t, u, d):
    day(c, 1330, (820, 280, 120)); slab(c, -40, 260, 520, 1330, COAL, d=(-18, -16), lw=10); bricks(c, 0, 290, 500, 1300, k=.14, a=.4); rect(c, 170, 760, 420, 1330, INK); [line(c, [(x, 760), (x, 1330)], 12, PAPER) for x in (170, 420)]; k = ease(ramp(t, .05, .4)); ink(c, [(420, 760), (420 + 170 * k, 720), (420 + 170 * k, 1400), (420, 1330)], RED, smooth=False, lw=8); old(c, lerp(330, 860, ease(ramp(t, .2, d))), 1430, 640, look=.8, walk=.45 * math.sin(t * 9), coat=PAPER, mouth='smile'); label(c, 'FOUR MONTHS LATER', 560, 180, 64, rot=-.02)
def s_judge(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 480, 860, core=.12, top=.8); person(c, 540, 1500, 1150, hat=None, hair_='x', hair=PAPER, look=0, specs=True, eyes='slit', coat=INK, belt=False, mouth='flat', armL=(14, 10), armR=(80, 60)); slab(c, 90, 1090, 990, 1330, RED, d=(-18, -16), lw=10); slab(c, 50, 1040, 1030, 1100, PAPER, d=(0, -12), lw=9); a = -.9 + 1.0 * ramp(t, .35, .45) - .5 * ramp(t, .5, .8); c.save(); c.translate(880, 960); c.rotate(a); line(c, [(0, 60), (-190, 0)], 30, INK); line(c, [(0, 60), (-190, 0)], 16, PAPER); box(c, -200, 0, 100, 170, GOLD, 0, lw=8); c.restore(); rect(c, 0, 1330, W, H, INK); put(c, 'ORDER', 540, 1250, 110, PAPER, font='Anton')
def s_fine(c, t, u, d): counter(c, RED); till(c, 510, 1290, 1.04, '1.00', ramp(t, .02, .2), ease(ramp(t, .2, .4)), t=2.4)
def s_check(c, t, u, d):
    """Held up to the light, the way somebody should have done ten years before."""
    rect(c, 0, 0, W, H, INK); rays(c, 540, 330, 18, 0, 1700, PAPER, turn=.05 * t, k=.35); dot(c, 540, 330, 190, PAPER); dollar(c, 540, 690 + 8 * math.sin(t * 4), 940, -.05 + .03 * math.sin(t * 2), name='?' * 5, bad=True); [hand(c, x, 930, .95, rot=r, pose='pinch', sleeve=INK, flip=f) for x, r, f in ((150, .25, True), (930, -.25, False))]
A = lambda l, i, b=.06: l.at(i) - b
S0 = lambda l: l.t0 - .06
SHOTS = [(0, s_bill), (A(hook, 4), s_spell), (A(hook, 8), s_walk), (A(hook, 18), s_ten), (S0(who), s_ny), (A(who, 3), s_him), (A(who, 8), s_junk), (A(who, 14), s_kitchen), (A(who, 26), s_badly), (S0(rule), s_why), (A(rule, 6), s_ring1), (A(rule, 8), s_shops), (A(rule, 17), s_drawer),
         (S0(hunt), s_agents), (A(hunt, 4), s_file), (A(hunt, 9), s_pins), (A(hunt, 15), s_warn), (A(hunt, 25), s_nosale), (S0(greed), s_trap), (A(greed, 8), s_little), (A(greed, 13), s_15), (A(greed, 17), s_list), (S0(fire), s_fire), (A(fire, 7), s_throw), (A(fire, 15), s_snow), (A(fire, 19), s_dig), (A(fire, 28), s_plates),
         (S0(poker), s_poker), (A(poker, 7), s_father), (A(poker, 13), s_looks), (S0(admit), s_door), (S0(never), s_one), (S0(sum_), s_sum), (A(sum_, 5), s_5000), (A(sum_, 9), s_cost), (S0(end), s_year), (A(end, 7), s_out), (A(end, 13), s_judge), (A(end, 20), s_fine), (A(end, 22), s_check)]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_walk='left', s_ny='up', s_why='left', s_agents='ink', s_trap='left', s_fire='ink', s_snow='up', s_poker='left', s_door='left', s_sum='up', s_year='left', s_shops='left'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs04')
