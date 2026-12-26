"""Crooked Getaway CS53: Yoshie Shiratori and the soup, told as a repair list. After every escape the prison writes a slip: what to fix.
python3 cgs53.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
G = .07
PLAN = [('hook', 0, .16), ('who', G, .14), ('one', G, .16), ('two', G, .16), ('soup', G, .18), ('three', G, .20), ('four', G, .22), ('hero', G, .30), ('last', G, .26), ('end', G, .60)]
L, TOTAL = timeline('cgs53', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, who, one, two, soup, three, four, hero, last, end = [L[k] for k, _, _ in PLAN]
def T_(l, i, k0=None): return l.at(i) - (l.at(k0) if k0 is not None else l.t0) + .06
RUST = rgb('B8432A')
def pop(t, a, d=.2, k=2): return out_back(ramp(t, a - .05, a + d - .05), k)
# ---------- things ----------
def soupbowl(c, x, y, s, tilt=0, full=True, t=0, col=RED):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    if full and abs(tilt) < .2: [line(c, [(-60 + 60 * i, -150), (-74 + 60 * i + 14 * math.sin(t * 4 + i), -200), (-52 + 60 * i, -250)], 9, PAPER, smooth=True) for i in range(3)]
    ink(c, [(-190, -110), (190, -110), (150, 10), (80, 70), (-80, 70), (-150, 10)], col, smooth=False, d=(-20, -14), lw=9); slab(c, -80, 66, 80, 96, col, d=None, lw=8); disc(c, 0, -110, 190, PAPER if full else INK, 40, 22, d=None, rim=True, lw=8)
    if full: disc(c, 0, -110, 164, GOLD, 30, 20, d=(-10, -8), lw=6); [box(c, a, -112 + b, 34, 20, PAPER, .3, d=None, lw=5) for a, b in ((-70, 4), (20, -8), (80, 8))]
    c.restore()
def cuffs(c, x, y, s, rust=0, broken=0, wrists=True, bolt=False, t=0):
    """A pair of iron cuffs from the front. rust: 0..1. broken: 0..1, the halves fly apart."""
    c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(5)
    for k in (-1, 1):
        cx = k * 210 + k * 170 * broken; cy = 260 * broken * broken
        if wrists:
            X = k * 210; ink(c, [(X - 118, -470), (X + 118, -470), (X + 104, -150), (X - 104, -150)], RED, smooth=False, d=(-22, -4), lw=9); slab(c, X - 78, -160, X + 78, 60, PAPER, d=(-22, 0), lw=9)
            ink(c, [(X - 76, 30), (X + 76, 30), (X + 104, 130), (X + 92, 230), (X - 92, 230), (X - 104, 130)], PAPER, d=(-22, -4), lw=9); w = 5 * math.sin(t * 5 + k)
            [finger(c, [(X - k * -1 * 0 - 66 + 44 * i, 215), (X - 70 + 46 * i + w, 300), (X - 64 + 43 * i + w, 372 - 12 * abs(i - 1.3))], 40, lw=7) for i in range(4)]; finger(c, [(X - k * 84, 90), (X - k * 142, 168), (X - k * 134, 250)], 42, lw=7)
        c.save(); c.translate(cx, cy); c.rotate(k * .9 * broken); slab(c, -128, -76, 128, 76, COAL, d=(-16, -18), lw=11, rim=True)
        if rust > 0:
            c.save(); c.rectangle(-128, -76, 256, 152); c.clip()
            for i in range(26):
                a, b, q = r.uniform(-120, 120), r.uniform(-70, 70), r.uniform(.0, .8)
                if rust > q: disc(c, a, b, min(1, (rust - q) * 3) * r.uniform(16, 44), RED if i % 3 else RUST, 9, d=None, lw=1, line=RED)
            c.restore()
        [disc(c, z * 96, 0, 20, PAPER if rust < .5 else RED, d=(-4, -4), lw=6) for z in (-1, 1)]; (slab(c, -34, -120, 34, -70, COAL, d=(-6, -8), lw=9, rim=True) if bolt else None); c.restore()
    if broken < .05: [disc(c, a, 0, 30, COAL if rust < .6 else RUST, 22, d=None, rim=True, lw=10) for a in (-46, 0, 46)]
    else: [disc(c, a * (1 + 3 * broken), -200 * broken + 500 * broken ** 2 + 40 * i, 28, RED, 20, d=None, rim=True, lw=9) for i, a in enumerate((-46, 0, 46))]
    c.restore()
def drop(c, x, y, s=1.0, col=GOLD): ink(c, [(x, y - 40 * s), (x + 22 * s, y + 6 * s), (x, y + 28 * s), (x - 22 * s, y + 6 * s)], col, d=(-5 * s, -5 * s), lw=6)
def him(c, x, y, s, **k):
    k.setdefault('coat', RED); k.setdefault('eyes', 'dot'); k.setdefault('legs', RED); return person(c, x, y, s, hat=None, hair_='x', belt=False, collar=False, long_=False, **k)
def guard(c, x, y, s, **k): k.setdefault('eyes', 'slit'); return person(c, x, y, s, hat='cap', hatcol=INK, coat=COAL, shadow=False, belt=True, long_=False, buttons=True, **k)
def door(c, x, y, s, hatch=0, rust=0, drips=0, t=0, inside=True):
    """A cell door: planks, iron straps, a small hatch at the bottom. x, y: the middle of the sill."""
    c.save(); c.translate(x, y); c.scale(s, s); slab(c, -330, -1000, 330, 0, PAPER, d=(-22, -10), lw=12); [line(c, [(q, -1000), (q, 0)], 7, INK) for q in (-198, -66, 66, 198)]; [slab(c, -330, -b - 34, 330, -b + 34, COAL, d=(0, -8), lw=8, rim=False) or [disc(c, q, -b, 13, PAPER, d=None, lw=5) for q in (-264, -132, 0, 132, 264)] for b in (860, 520)]
    slab(c, -200, -330, 200, -90, INK, d=None, lw=12, rim=True)
    if hatch < .5: [line(c, [(q, -326), (q, -94)], 24, INK) or line(c, [(q, -326), (q, -94)], 14, PAPER if rust < .4 else RED) for q in (-120, -40, 40, 120)]
    else: c.save(); c.translate(-200, -90); c.rotate(.0); ink(c, [(0, 0), (-150, 90), (240, 90), (390, 0)], COAL, smooth=False, d=None, rim=True, lw=8); c.restore()
    for q, b in ((-222, -330), (222, -330), (-222, -90), (222, -90)): disc(c, q, b, 26, PAPER if rust < .3 else RED, d=(-5, -5), lw=7); ([line(c, [(q, b + 20), (q + 3, b + 20 + 70 * rust)], 12, RED)] if rust > .3 else None)
    c.restore()
def cell(c, col=INK, y=1330): rect(c, 0, 0, W, H, col); bricks(c, 40, 60, 1040, y, k=.16, a=.5 if dark(col) else 1, col=PAPER if dark(col) else INK); rect(c, 0, y, W, H, COAL if dark(col) else INK); line(c, [(0, y), (W, y)], 8, PAPER if dark(col) else INK)
def slip(c, x, y, n, title, fn=None, rot=0, k=1.0, s=1.0, done=0, size=104):
    """A repair slip on a nail. fn draws the picture in the middle of it."""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, lerp(-1500, 0, k)); c.rotate(rot); sheet(c, 0, 0, 780, 930); rect(c, -390, -465, 390, -310, RED); put(c, f'FIX NO. {n}', 0, -345, 124, PAPER, font='Anton'); (fn() if fn else None); put(c, title, 0, 400, size, INK, font='Anton'); disc(c, 0, -480, 26, GOLD, d=(-5, -5), lw=6)
    if done > 0: stamp(c, 'FAILED', 0, 40, 190, INK if False else RED, -.22, done)
    c.restore()
def i_cell():
    c = _c[0]; slab(c, -150, -270, 150, 250, INK, d=None, lw=9); [line(c, [(x, -270), (x, 250)], 12, PAPER) for x in (-150, 150)]; slab(c, -50, -262, 50, -200, PAPER, d=None, lw=6); person(c, 0, 250, 170, hat=None, hair_='x', belt=False, collar=False, long_=False, coat=RED, legs=RED); [line(c, [(210, 250), (210, -270)], 10, RED), flat(c, [(180, -230), (210, -290), (240, -230)], RED), flat(c, [(180, 210), (210, 270), (240, 210)], RED)]
def i_map():
    c = _c[0]; c.save(); c.translate(-10, -10); c.scale(.92, .92); ink(c, [(60, -270), (150, -200), (250, -170), (200, -90), (110, -70), (40, -110), (20, -190)], RED, d=(-12, -10), lw=9); ink(c, [(60, -40), (110, 20), (90, 110), (30, 190), (-60, 240), (-170, 260), (-180, 220), (-80, 180), (-10, 110), (20, 30)], PAPER, d=(-12, -10), lw=9); ink(c, [(-210, 270), (-160, 290), (-190, 350), (-240, 330)], PAPER, d=None, lw=8); disc(c, 215, -165, 24, GOLD, lw=8); c.restore()
def i_cuffs(): cuffs(_c[0], 0, 20, 1.0, wrists=False, bolt=True)
_c = [None]
def flakes(c, t, n=60, v=260, col=PAPER):
    r = random.Random(5); [dot(c, (r.uniform(0, W) + 40 * math.sin(t * 2 + i)) % W, (r.uniform(0, H) + t * v * r.uniform(.7, 1.2)) % H, r.uniform(5, 11), col) for i in range(n)]
# ---------- the shots ----------
def s_drip(c, t, u, d):
    """The picture of the whole story: soup on iron, and the iron goes red."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 800, 860, core=.12, top=.75); cuffs(c, 540, 960, 1.05, rust=ramp(t, .15, d + .2)); soupbowl(c, 420, 400, 1.25, .62, True); ink(c, [(585, 420), (640, 440), (650, 700), (622, 890), (604, 700)], GOLD, d=(-10, 0), lw=7)
    for i in range(3): q = (t * 1.9 + i / 3) % 1; drop(c, 622 + 60 * (i - 1) * q, lerp(700, 930, q * q), .9)
def s_break(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 540, 830, 18, 0, 1700, INK, turn=.1 * t, k=.32); k = out_cubic(ramp(t, .22, .75)); cuffs(c, 540 + (6 * math.sin(t * 70) if t < .24 else 0), 800, 1.05, rust=1, broken=k); r = random.Random(3); [disc(c, 540 + math.cos(i) * 700 * k, 800 + math.sin(i * 1.7) * 560 * k + 300 * k * k, r.uniform(8, 22), RUST, 7, lw=5) for i in range(18) if k > 0]; big(c, 'BREAK OUT', 540, 380, 220, k=pop(t, T_(hook, 11, 7)), rot=-.05, drop=INK)
def s_him(c, t, u, d):
    cell(c); pool(c, 540, 620, 760, core=.1, top=.75); him(c, 540, 1560, 1180, look=.25 * math.sin(t * 2), mouth='flat', armL=(26, 120), armR=(26, 120)); [line(c, [(x, 60), (x, 1330)], 54, INK) or line(c, [(x, 60), (x, 1330)], 34, PAPER) for x in (110, 300, 780, 970)]; label(c, 'YOSHIE SHIRATORI', 540, 220, 88, rot=-.02) if t > T_(who, 2) - .05 else None; label(c, 'JAPAN', 540, 340, 70, RED, rot=.015) if t > T_(who, 5) - .05 else None
def s_board(c, t, u, d):
    """The man with the hammer always comes afterwards."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 5, INK, a=.4) for y in range(150, 1330, 150)]; rect(c, 0, 1330, W, H, INK); a = -40 + 70 * abs(math.sin(t * 7)); [(c.save(), c.translate(x, y), c.rotate(q), sheet(c, 0, 0, 250, 300), rect(c, -125, -150, 125, -90, RED), put(c, f'FIX {i + 1}', 0, -100, 50, PAPER, font='Anton'), typed_lines(c, -95, -50, 190, 4, 42, 10, sd=i), c.restore()) for i, (x, y, q) in enumerate(((200, 380, -.05), (500, 330, .04), (800, 390, -.03))) if t > .12 + .36 * i]
    h = guard(c, 690, 1560, 940, look=-.6, armL=(118 + .35 * a, 30), armR=(16, 10), mouth='flat'); x, y = h[0]; c.save(); c.translate(x, y); c.rotate(-.6 + a / 90); line(c, [(0, 60), (0, -150)], 32, INK); line(c, [(0, 60), (0, -150)], 18, GOLD); slab(c, -84, -200, 66, -136, COAL, d=(-8, -8), lw=8, rim=True); c.restore()
def s_wire(c, t, u, d):
    rect(c, 0, 0, W, H, INK); k = ease(ramp(t, T_(one, 7), T_(one, 9) + .2)); slab(c, 90, 90, 990, 1700, PAPER, d=(-20, -10), lw=12); [line(c, [(x, 90), (x, 1700)], 7, INK) for x in (270, 450, 630, 810)]; slab(c, 330, 420, 750, 1120, COAL, d=(-18, -16), lw=12, rim=False); [disc(c, x, y, 24, PAPER, d=None, lw=6) for x in (380, 700) for y in (470, 1070)]; disc(c, 540, 700, 84, PAPER, d=(-10, -10), lw=9); disc(c, 540, 690, 34, INK, d=None, rim=False); flat(c, [(522, 700), (558, 700), (574, 780), (506, 780)], INK); w = 14 * math.sin(t * 16) * (1 - k); line(c, [(540, 720), (650, 800 + w), (760, 760 + w), (900, 900 + w)], 26, INK, smooth=True); line(c, [(540, 720), (650, 800 + w), (760, 760 + w), (900, 900 + w)], 13, GOLD, smooth=True); hand(c, 900, 920 + w, .85, rot=-.35, pose='pinch', sleeve=RED, cuff=RED)
    big(c, '1936', 300, 330, 210, rot=-.05); (big(c, 'CLICK!', 740, 330, 150, col=GOLD, k=pop(t, T_(one, 9)), rot=.06) if t > T_(one, 9) - .05 else None)
def s_fix1(c, t, u, d):
    _c[0] = c; rect(c, 0, 0, W, H, RED); halftone(c, 'fx', lambda X, Y: .5 * np.clip((Y - 500) / 1300, 0, 1), INK); k = out_cubic(ramp(t, 0, .22)); slip(c, 540, 740, 1, 'ESCAPE-PROOF CELL', i_cell, -.03, k, size=92); q = pop(t, T_(one, 18, 10)); (c.save(), c.translate(560, 1275), c.rotate(-.04), c.scale(max(.05, q), max(.05, q)), rect(c, -230, -92, 230, 92, INK), slab(c, -222, -84, 222, 84, GOLD, d=None, lw=6), cuffs(c, 0, 0, .46, wrists=False), c.restore()) if q > .02 else None
def s_climb(c, t, u, d):
    """Up the wall like a gecko, the cuffs left behind."""
    cell(c); fall(c, 300, 1500, top=.35); y = lerp(1500, 640, ease(ramp(t, T_(two, 5) - .1, d))); h = .5 + .5 * math.sin(t * 13); on = t > T_(two, 5) - .1; slab(c, 430, 60, 650, 190, PAPER, d=(-10, 0), lw=9); [line(c, [(x, 60), (x, 190)], 9, INK) for x in (505, 578)]
    him(c, 540, y, 820, back=True, armL=(120 + 40 * h, 14) if on else (30, 40), armR=(160 - 40 * h, 14) if on else (30, 40), walk=.5 * (h - .5) if on else 0); cuffs(c, 300, 1270, .44, wrists=False, broken=.12); big(c, '1942', 790, 420, 200, rot=.05)
def s_sky(c, t, u, d):
    rect(c, 0, 0, W, H, INK); moon(c, 760, 380, 130); k = ease(u); him(c, 540, lerp(1420, 900, k), 900, armL=(150, 10), armR=(150, 10), look=.4, mouth='smile'); [flat(c, [(x0, 1000), (x1, 1000), (x1, 1330), (x0, 1330)], INK) for x0, x1 in ((0, 270), (810, W))]; roofs(c, 1180, 4, lit_=.1, paris=False, h=(60, 120)) if 0 else None; slab(c, -40, 1010, 300, 1090, PAPER, d=(0, -12), lw=9); slab(c, 780, 1010, W + 40, 1090, PAPER, d=(0, -12), lw=9); rect(c, 0, 1090, W, H, COAL); [line(c, [(0, y), (W, y)], 5, INK) for y in range(1150, 1900, 90)]; rect(c, 300, 1085, 780, H, INK); c.save(); c.translate(790, 1010); c.rotate(-1.9 + .1 * math.sin(t * 5)); slab(c, -480, -20, 0, 20, PAPER, d=None, lw=9); c.restore(); r = random.Random(4); [line(c, [(x, (y + t * 1500) % 1900), (x - 20, (y + t * 1500) % 1900 + 90)], 5, PAPER, a=.6) for x, y in ((r.uniform(0, W), r.uniform(0, H)) for _ in range(26))]
def s_fix2(c, t, u, d):
    _c[0] = c; rect(c, 0, 0, W, H, INK); pool(c, 540, 740, 900, core=.15, top=.75); slip(c, 540, 740, 2, 'AS FAR NORTH AS IT GOES', i_map, .03, out_cubic(ramp(t, 0, .22)), size=78); flakes(c, t, 70); arr = pop(t, T_(two, 16, 13)); (label(c, 'ABASHIRI', 800, 500, 66, RED, rot=.05) if arr > .5 else None)
def s_fix3(c, t, u, d):
    _c[0] = c; rect(c, 0, 0, W, H, RED); halftone(c, 'fx', lambda X, Y: .5 * np.clip((Y - 500) / 1300, 0, 1), INK); slip(c, 540, 740, 3, 'CUFFS THAT STAY ON', i_cuffs, -.02, out_cubic(ramp(t, 0, .22)), size=88)
def s_feed(c, t, u, d):
    """He looks after them like a pet."""
    cell(c); pool(c, 540, 700, 800, core=.1, top=.75); him(c, 540, 1720, 1250, look=0, eyes='dot', mouth='smile', armL=(30, -92), armR=(30, -92)); cuffs(c, 540, 1190, .62, wrists=False, bolt=True); a = .25 + .3 * abs(math.sin(t * 4)); soupbowl(c, 540, 960 - 10 * a, .62, .0, True, t); [drop(c, 470 + 140 * i, lerp(1010, 1110, (t * 2 + i * .5) % 1), .7) for i in range(2)]
def s_salt(c, t, u, d):
    rect(c, 0, 0, W, H, GOLD); [ring(c, 540, 760, 160 + 170 * ((i + t * .6) % 5), 9, INK, a=.35) for i in range(5)]; r = random.Random(8); [(c.save(), c.translate(r.uniform(90, 990), r.uniform(220, 1330)), c.rotate(r.uniform(0, 3) + t * .6), slab(c, -q, -q, q, q, PAPER, d=(-q * .3, -q * .3), lw=7), c.restore()) for q in [r.uniform(22, 62) for _ in range(26)]]; big(c, 'SALT', 540, 830, 380, k=pop(t, T_(soup, 8, 6)), rot=-.04)
def s_hatch(c, t, u, d):
    rect(c, 0, 0, W, H, INK); z = 1.28; k = ease(ramp(t, T_(soup, 14, 9) - .15, T_(soup, 14, 9) + .15)); c.save(); c.translate(0, 0); door(c, 540, 1420, z, rust=.25 * k + .2 * u); c.restore(); soupbowl(c, lerp(-200, 300, ease(ramp(t, .0, .35))), 760, .9, .55); [drop(c, 440 + 26 * math.sin(i * 3), lerp(780, 1010, (t * 1.8 + i / 3) % 1), .8) for i in range(3)]; label(c, 'A LITTLE EVERY DAY', 540, 230, 78, rot=-.02)
def s_days(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); n = int(ramp(t, 0, T_(soup, 25, 22)) * 60)
    for i in range(n):
        g, q = divmod(i, 5); x, y = 110 + 235 * (g % 4), 180 + 190 * (g // 4); line(c, [(x + 38 * q, y), (x + 38 * q + 4, y + 120)] if q < 4 else [(x - 20, y + 100), (x + 140, y + 16)], 15, INK if q < 4 else RED)
    k = ramp(t, T_(soup, 25, 22), d - .1); cuffs(c, 540, 1230, .92, rust=.25 + .75 * k, wrists=False, bolt=True); big(c, 'ROT', 540, 700, 330, col=RED, drop=INK, edge=PAPER, k=pop(t, T_(soup, 28, 22)), rot=-.05)
def s_pop(c, t, u, d):
    cell(c); pool(c, 540, 700, 800, core=.1, top=.75); k = pop(t, T_(three, 6), .16, 3); him(c, 540, 1700, 1250, look=0, eyes='wide' if k > .3 else 'slit', mouth='o' if k > .3 else 'flat', armL=(14 + 20 * k, 6 - 60 * k), armR=(14 + 20 * k, 6 - 60 * k)); [([line(c, [(540 + s * 190 + math.cos(a) * 80, 870 + math.sin(a) * 80), (540 + s * 190 + math.cos(a) * 150, 870 + math.sin(a) * 150)], 14, RED) for a in [q * .785 for q in range(8)]], big(c, 'POP', 540 + s * 330, 760, 130, k=k, rot=s * .15)) for s in (-1, 1) if k > .1]; label(c, 'AUGUST 1944', 540, 220, 88, rot=-.02)
def s_slide(c, t, u, d):
    """From the corridor: he comes out of the hatch like a letter."""
    rect(c, 0, 0, W, H, INK); beam(c, 1000, -60, 2.3, .5, 2200, COAL); c.translate(0, -150); door(c, 540, 1230, 1.12, hatch=1, rust=1); k = ease(u); c.save(); c.translate(540, 0); y = lerp(1010, 1240, k); c.rectangle(-222, 868, 444, 900) if k < .9 else c.rectangle(-900, 868, 1800, 1200); c.clip(); c.translate(0, y); c.scale(1.15, 1.15); ink(c, [(-90, -300), (90, -300), (120, -90), (150, 30), (60, 70), (-60, 70), (-150, 30), (-120, -90)], RED, d=(-16, -10), lw=9); [line(c, [(s * 120, -10), (s * 150, 110), (s * 90, 190)], 56, INK, smooth=True) or line(c, [(s * 120, -10), (s * 150, 110), (s * 90, 190)], 42, RED, smooth=True) or disc(c, s * 84, 206, 32, PAPER, d=(-5, -5), lw=6) for s in (-1, 1)]; head(c, 0, 110, 84, hat=None, hair_='x', eyes='wide', mouth='smile'); c.restore(); rect(c, 0, 1560, W, H + 200, COAL)
    cuffs(c, 850, 1370, .36, rust=1, wrists=False, broken=.15)
def s_new(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); dot(c, 840, 330, 130, RED); slab(c, -40, 620, W + 40, 1330, COAL, d=(-16, -16), lw=10, rim=False); bricks(c, 0, 650, W, 1320, k=.2, a=.5); [slab(c, x, 420, x + 170, 1330, COAL, d=(-14, -14), lw=10) or slab(c, x - 20, 360, x + 190, 440, RED, d=(0, -10), lw=9) for x in (90, 820)]; slab(c, 400, 860, 680, 1330, INK, d=None, rim=True, lw=10); [line(c, [(x, 860), (x, 1330)], 12, PAPER) for x in (470, 540, 610)]; [line(c, [(x, 620), (x + 40, 560)], 8, INK) for x in range(270, 810, 60)]; rect(c, 0, 1330, W, H, INK); big(c, '1947', 540, 330, 230, rot=-.04)
def s_dig(c, t, u, d):
    """Cut open: the guard above, the man below."""
    rect(c, 0, 0, W, H, INK); rect(c, 0, 0, W, 560, PAPER); [line(c, [(x, 0), (x, 560)], 16, INK) for x in range(60, 1080, 120)]; guard(c, 300, 560, 440, look=-.8, eyes='shut' if int(t * 1.4) % 2 else 'slit'); slab(c, -20, 560, W + 20, 620, GOLD, d=(0, -10), lw=9); [line(c, [(x, 560), (x, 620)], 7, INK) for x in range(80, 1080, 160)]
    rect(c, 0, 622, W, H, COAL); tint(c, [(0, 622), (W, 622), (W, H), (0, H)], PAPER, k=.07, size=22); k = ease(u); x1 = lerp(560, 980, k); tun = [(700, 622), (860, 622), (850, 820), (900, 900), (x1 + 40, 960), (x1 + 60, 1160), (700, 1230), (560, 1160), (620, 900)]; tun = [(180, 622), (380, 622), (400, 840), (560, 930), (x1, 940), (x1 + 50, 1060), (x1, 1200), (420, 1210), (240, 1080)]; ink(c, tun, INK, d=None, rim=True, lw=11); q = math.sin(t * 11); X = x1 - 210
    him(c, X, 1190, 470, look=.9, armR=(70 + 24 * q, 20), armL=(40, 60), mouth='flat', lean=.25); soupbowl(c, X + 190 + 20 * q, 1010 + 10 * q, .30, .9, False); [disc(c, X - 60 - 40 * i - 60 * ((t * 1.6 + i * .3) % 1), 1130 - 160 * math.sin(math.pi * ((t * 1.6 + i * .3) % 1)), 16, GOLD, 7, lw=5) for i in range(4)]
def s_nohero(c, t, u, d):
    rect(c, 0, 0, W, H, INK); c.save(); c.translate(540, 740); c.rotate(-.02); sheet(c, 0, 0, 780, 1080); put(c, 'HERO', 0, -335, 200, INK, font='Anton'); c.save(); c.rectangle(-300, -290, 600, 660); c.clip(); rect(c, -300, -290, 300, 370, RED); him(c, 0, 830, 1080, eyes='dot'); c.restore(); c.rectangle(-300, -290, 600, 660); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); k = ramp(t, T_(hero, 2) - .02, T_(hero, 3)); (line(c, [(-270, -430), (-270 + 540 * k, -430 + 40 * k)], 40, RED) if k > 0 else None); (put(c, 'JAILED FOR A DEADLY ROBBERY', 0, 470, 54, INK, font='Anton') if t > T_(hero, 9) - .05 else None); c.restore()
def s_farm(c, t, u, d):
    """Quiet. A field, a fence, a hat."""
    rect(c, 0, 0, W, H, INK); moon(c, 250, 380, 90); [line(c, [(540 + (i - 6) * 40, 900), (540 + (i - 6) * 260, H)], 6, PAPER, a=.5) for i in range(13)]; line(c, [(0, 900), (W, 900)], 7, PAPER); [slab(c, x, 700, x + 34, 1180, PAPER, d=(-8, 0), lw=7) for x in (160, 520, 880)]; [slab(c, -20, y, W + 20, y + 30, PAPER, d=(0, -8), lw=7) for y in (790, 960)]; ink(c, [(390, 712), (470, 660), (490, 590), (590, 590), (610, 660), (690, 712), (540, 736)], GOLD, d=(-14, -10), lw=8)
def s_tokyo(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [line(c, [(540, 470), (540 + math.cos(a) * 1600, 470 + math.sin(a) * 1600)], 5, INK, a=.25) for a in [i * math.pi / 14 for i in range(28)]]; dot(c, 540, 470, 210, RED); slab(c, 90, 700, 990, 1330, PAPER, d=(-18, -16), lw=11); [slab(c, 160 + 170 * i, 780, 260 + 170 * i, 940, INK, d=None, rim=False, lw=6) for i in range(5)]; slab(c, 400, 1010, 680, 1330, COAL, d=(-8, 0), lw=9); rect(c, 0, 1330, W, H, INK); label(c, 'TOKYO', 540, 250, 120, RED, rot=-.02) if t > T_(last, 6) - .05 else None; put(c, 'NO. 5', 540, 1190, 96, PAPER, font='Anton')
def s_plain(c, t, u, d):
    """Everybody the same bowl."""
    rect(c, 0, 0, W, H, PAPER); rect(c, 0, 1330, W, H, INK); [line(c, [(x, 0), (x, 1330)], 5, INK, a=.3) for x in range(90, W, 180)]; [person(c, x, 1500, 860, hat=None, hair_='x', belt=False, collar=False, long_=False, coat=RED if i == 1 else COAL, legs=RED if i == 1 else COAL, eyes='dot', mouth='smile' if i == 1 and t > T_(last, 14, 8) else 'flat', look=(.4, 0, -.4)[i], armL=(22, -96), armR=(22, -96)) for i, x in enumerate((200, 540, 880))]; [soupbowl(c, x, 1010, .42, 0, True, t + x) for x in (200, 540, 880)]; label(c, 'SAME AS EVERYBODY', 540, 250, 84, rot=-.02) if t > T_(last, 14, 8) - .05 else None
def s_stay(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rect(c, 280, 180, 800, 1330, PAPER); rays(c, 540, 700, 16, 0, 900, GOLD, k=.4, turn=t * .08) if 0 else None; [line(c, [(x, 180), (x, 1330)], 10, INK) for x in (280, 800)]; ink(c, [(800, 180), (1010, 90), (1010, 1480), (800, 1330)], RED, smooth=False, d=(-16, 0), lw=10); flat(c, [(280, 1330), (800, 1330), (980, 1800), (120, 1800)], PAPER); him(c, 250, 1560, 860, look=.5, coat=RED, armL=(12, 8), armR=(12, 8)); label(c, 'OPEN?', 540, 330, 90, RED) if 0 else None
def s_open(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); rays(c, 540, 640, 20, 0, 1700, GOLD, turn=.06 * t, k=.5); k = ease(ramp(t, 0, .5)); [ink(c, [(540 + s * 20, 160), (540 + s * lerp(20, 60, k) + s * 440, 160 - 70 * k), (540 + s * lerp(20, 60, k) + s * 440, 1400 + 70 * k), (540 + s * lerp(20, 330, k), 1330)][:0] or [(540 + s * lerp(6, 330, k), 180), (540 + s * 560, 180 - 80 * k), (540 + s * 560, 1420), (540 + s * lerp(6, 330, k), 1330)], COAL, smooth=False, d=(-14, 0), lw=10) for s in (-1, 1)]; him(c, 540, lerp(1330, 1420, u), lerp(620, 740, u), coat=PAPER, legs=INK, look=0, mouth='smile', walk=.4 * math.sin(t * 8)); rect(c, 0, 1480, W, H, INK); big(c, '1961', 540, 400, 250, k=pop(t, T_(last, 28, 20)), rot=-.04)
def s_four(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'fx', lambda X, Y: .5 * np.clip((Y - 500) / 1300, 0, 1), INK)
    for i, (x, y, q) in enumerate(((290, 480, -.05), (790, 460, .04), (300, 1040, .03), (780, 1060, -.04))): c.save(); c.translate(x, y); c.rotate(q); sheet(c, 0, 0, 400, 480); rect(c, -200, -240, 200, -150, INK); put(c, f'FIX NO. {i + 1}', 0, -168, 70, PAPER, font='Anton'); ring(c, 0, -20, 60, 26, INK); slab(c, -96, -10, 96, 130, GOLD, d=(-10, -10), lw=8); disc(c, 0, 50, 20, INK, d=None, rim=False); stamp(c, 'FAILED', 0, 60, 92, RED, -.2, ramp(t, .12 + .30 * i, .26 + .30 * i)); c.restore()
def s_fifth(c, t, u, d):
    """No lock this time: a bowl of soup, handed over with both hands. It is the bowl of the first picture."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 740, 900, core=.2, top=.85); k = out_cubic(ramp(t, 0, .3)); [hand(c, 540 + s * 250, lerp(1700, 880, k), .95, rot=-s * .35, pose='grip', sleeve=COAL, cuff=PAPER, flip=s > 0) for s in (-1, 1)]; soupbowl(c, 540, lerp(1600, 840, k), 1.45, 0, True, t); q = pop(t, T_(end, 8, 5)); (label(c, 'FIX NO. 5', 540, 260, 110, PAPER, RED, -.03) if q > .3 else None); (label(c, 'TREAT HIM LIKE A PERSON', 540, 405, 62, rot=.015) if t > T_(end, 10, 5) - .1 else None)
A = lambda l, i, b=.06: l.at(i) - b
S0 = lambda l: l.t0 - .06
SHOTS = [(0, s_drip), (A(hook, 7), s_break), (S0(who), s_him), (A(who, 6), s_board), (S0(one), s_wire), (A(one, 10), s_fix1), (S0(two), s_climb), (A(two, 8), s_sky), (A(two, 13), s_fix2), (A(two, 21), s_fix3), (S0(soup), s_feed), (A(soup, 6), s_salt), (A(soup, 9), s_hatch), (A(soup, 22), s_days),
         (S0(three), s_pop), (A(three, 10), s_slide), (S0(four), s_new), (A(four, 3), s_dig), (S0(hero), s_nohero), (A(hero, 11), s_farm), (S0(last), s_tokyo), (A(last, 8), s_plain), (A(last, 17), s_stay), (A(last, 20), s_open), (S0(end), s_four), (A(end, 5), s_fifth)]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_him='left', s_board='up', s_wire='left', s_climb='down', s_fix2='ink', s_feed='left', s_pop='ink', s_new='left', s_nohero='up', s_tokyo='ink', s_plain='left', s_four='left', s_fifth='up'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs53')
