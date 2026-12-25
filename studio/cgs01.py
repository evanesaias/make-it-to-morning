"""Crooked Getaway CS01: the Mona Lisa, 1911, told by the four hooks she hung on.
python3 cgs01.py info | sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1]"""
import sys
from cg_kit import *
from cg_kit import _now
G = .07
PLAN = [('hook', 0, G), ('each', G, .12), ('one', G, .12), ('two', G, .12), ('three', G, .12), ('four', G, .30), ('who', G, .08), ('cost', G, .10), ('end', G, .42)]
L, TOTAL = timeline('cgs01', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, each, one, two, three, four, who, cost, end = [L[k] for k, _, _ in PLAN]
HX = [330, 470, 610, 750]                     # the four hooks
# ---------- things ----------
def mona(c, x, y, w, frame=True, a=1.0, rot=0, ghost=False):
    """The lady herself, in our own ink. x, y: the middle. w: width of the picture."""
    c.save(); c.translate(x, y); c.rotate(rot); q = w / 400; c.scale(q, q); hh = 300
    if ghost:
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.rectangle(-200, -hh, 400, 2 * hh); c.set_source_rgb(*RED); c.set_line_width(9); c.set_dash([34, 20], -_now[0] * 3); c.stroke(); c.set_dash([])
        for p in ([(-150, 298), (-128, 130), (-70, 60), (-84, -40), (-92, -150), (-40, -226), (40, -226), (92, -150), (84, -40), (70, 60), (128, 130), (150, 298)],): line(c, p, 9, RED, dash=[30, 18], smooth=True)
        c.restore(); return
    if frame: rect(c, -262 + 18, -hh - 62 + 22, 262 + 18, hh + 62 + 22, INK); slab(c, -262, -hh - 62, 262, hh + 62, GOLD, d=(-14, -12), lw=8); slab(c, -232, -hh - 32, 232, hh + 32, INK, d=None, lw=4); slab(c, -214, -hh - 14, 214, hh + 14, GOLD, d=None, lw=6)
    c.save(); c.rectangle(-200, -hh, 400, 2 * hh); c.clip(); rect(c, -200, -hh, 200, hh, PAPER)
    tint(c, [(-200, -300), (200, -300), (200, -140), (-200, -110)], INK, k=.22, size=11)
    for p in ([(-200, -60), (-150, -150), (-120, -90), (-90, -170), (-50, -40), (-60, 60), (-200, 60)], [(200, -80), (168, -170), (140, -110), (110, -190), (70, -60), (60, 60), (200, 60)]): tint(c, p, INK, 'hatch', .45, 11); line(c, p[:5], 5)
    line(c, [(-200, 20), (-150, 0), (-130, 40), (-170, 70), (-120, 110)], 9, INK, smooth=True); line(c, [(200, 0), (150, 10), (160, 50), (110, 70)], 7, INK, smooth=True); rect(c, -200, 110, 200, 122, INK)
    flat(c, [(-172, 320), (-160, 170), (-118, 86), (-52, 40), (52, 40), (118, 86), (160, 170), (172, 320)], INK, True); flat(c, [(-86, 120), (-104, 0), (-100, -140), (-54, -222), (0, -240), (54, -222), (100, -140), (104, 0), (86, 120)], INK, True)
    flat(c, [(-62, -20), (62, -20), (70, 60), (54, 104), (0, 124), (-54, 104), (-70, 60)], PAPER, True); tint(c, [(6, -10), (62, -20), (70, 60), (54, 104), (10, 118)], INK, k=.42, size=9)
    ink(c, [(-62, -120), (-66, -60), (-46, 0), (0, 26), (46, 0), (66, -60), (62, -120), (40, -176), (0, -190), (-40, -176)], PAPER, d=(-13, -4), lw=4, j=.4)
    for s in (-1, 1): line(c, [(s * 28 - 15, -82), (s * 28, -92), (s * 28 + 15, -82)], 5, INK, smooth=True); dot(c, s * 28 - 3, -83, 6, INK); line(c, [(s * 28 - 13, -74), (s * 28 + 12, -74)], 2.5, INK)
    line(c, [(8, -84), (12, -46), (0, -38), (-8, -42)], 4, INK, smooth=True); line(c, [(-24, -16), (-6, -11), (12, -12), (27, -23)], 5, INK, smooth=True)
    for k in range(4): line(c, [(-96 + 7 * k, -90 + 10 * k), (-100 + 9 * k, 20), (-92 + 12 * k, 96)], 2.5, PAPER, smooth=True); line(c, [(96 - 7 * k, -90 + 10 * k), (100 - 9 * k, 20), (92 - 12 * k, 96)], 2.5, PAPER, smooth=True)
    for k in range(5): line(c, [(-150 + 13 * k, 250 - 20 * k), (-132 + 15 * k, 180 - 16 * k)], 3, PAPER); line(c, [(150 - 13 * k, 250 - 20 * k), (132 - 15 * k, 180 - 16 * k)], 3, PAPER)
    ink(c, [(-140, 236), (-60, 196), (30, 204), (56, 226), (20, 246), (-50, 250), (-136, 276)], PAPER, d=(-4, -7), lw=4, j=.4); ink(c, [(140, 226), (60, 190), (-10, 200), (-40, 224), (-26, 240), (50, 236), (136, 268)], PAPER, d=(-4, -7), lw=4, j=.4); [line(c, [(-34 + 14 * i, 226 + 2 * i), (0 + 12 * i, 214)], 3) for i in range(3)]
    c.restore(); c.restore()
def other(c, x, y, w, h, k=0):
    """Her neighbours on the wall: nobody you know."""
    slab(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, COAL, d=(-10, -8), lw=5); rect(c, x - w / 2 + 24, y - h / 2 + 24, x + w / 2 - 24, y + h / 2 - 24, INK); c.save(); c.rectangle(x - w / 2 + 24, y - h / 2 + 24, w - 48, h - 48); c.clip()
    if k == 0: ink(c, [(x - 60, y + h / 2), (x - 50, y + 30), (x + 50, y + 30), (x + 60, y + h / 2)], COAL, lw=4); disc(c, x, y - 10, 34, PAPER, 44, lw=4)
    if k == 1: tint(c, [(x - w, y + 30), (x, y - 30), (x + w, y + 40), (x + w, y + h), (x - w, y + h)], PAPER, 'hatch', .3); dot(c, x + w * .18, y - h * .2, 20, PAPER)
    if k == 2: line(c, [(x - 60, y + 50), (x + 60, y + 50)], 8, PAPER); ink(c, [(x - 30, y + 48), (x - 40, y), (x, y - 50), (x + 40, y), (x + 30, y + 48)], COAL, lw=4)
    c.restore()
def hook_(c, x, y, s=1.0, hot=False):
    c.save(); c.translate(x, y); c.scale(s, s); line(c, [(16, 14), (30, 74), (62, 78), (72, 46)], 12, INK, smooth=True, a=.55); ink(c, [(-26, -34), (26, -34), (26, 34), (-26, 34)], RED if hot else COAL, smooth=False, d=(-7, -6), lw=5, rim=True); dot(c, -10, -18, 5, PAPER); dot(c, 10, -18, 5, PAPER); p = [(0, 0), (4, 58), (30, 74), (52, 56), (52, 30)]; line(c, p, 26, PAPER, smooth=True); line(c, p, 17, INK, smooth=True); line(c, p, 7, RED if hot else PAPER, smooth=True); c.restore()
def wall(c, z=1.0, y=560, gap=True, light=1.0, sides=True):
    """The place where she used to be."""
    rect(c, 0, 0, W, H, INK); halftone(c, ('gal', y, gap), lambda X, Y: np.where((np.abs(X - 540) < 262) & (np.abs(Y - 560) < 355), 1.0, .78 * np.clip(1 - np.hypot((X - 540) / 620, (Y - 560) / 720), 0, 1) ** 1.1), PAPER, 15, light)
    if gap: c.rectangle(540 - 262, 560 - 355, 524, 710); c.set_source_rgb(*INK); c.set_line_width(5); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    if sides: other(c, 90, 480, 250, 420, 0); other(c, 990, 520, 250, 360, 1); other(c, 110, 860, 220, 240, 2); other(c, 985, 880, 230, 250, 0)
    rect(c, 0, 1070, W, 1082, PAPER); rect(c, 0, 1104, W, 1110, PAPER)
BACKS = [('fedora', INK), ('lady', INK), ('bowler', INK), ('top', INK), ('lady', INK), ('cap', INK), ('fedora', INK), ('bowler', INK)]
def crowd(c, t, y=1700, s=760, n=6, x0=70, step_=190, ph=0, point=-1):
    for i in range(n): h = BACKS[(i + ph) % 8]; bob = 9 * math.sin(t * 3.1 + i * 1.7); person(c, x0 + i * step_, y + 26 * (i % 2) + bob, s + 34 * ((i * 5) % 3), hat=h[0], back=True, belt=i % 2 == 0, dress=h[0] == 'lady', collar=h[0] != 'lady', band=RED if i in (1, 4) else PAPER, armL=(6, 4), armR=(12, 4), hair_='bun' if h[0] == 'lady' else None, tilt=.05 * math.sin(t * 2 + i))
def crook(c, x, y, s, **k): k.setdefault('hat', None); k.setdefault('eyes', 'slit'); k.setdefault('hair_', 'x'); return person(c, x, y, s, coat=PAPER, tash=True, belt=False, collar=False, buttons=True, **k)
def door(c, x, y, w, h, knob=True, open_=0):
    slab(c, x - w / 2 - 40, y - h - 40, x + w / 2 + 40, y, COAL, d=(-12, -10), lw=6)
    if open_ > 0: rect(c, x - w / 2, y - h, x + w / 2, y, PAPER); wv = w * (1 - .72 * open_); ink(c, [(x - w / 2, y - h), (x - w / 2 + wv, y - h + 60 * open_), (x - w / 2 + wv, y + 60 * open_), (x - w / 2, y)], INK, smooth=False, d=(-10, 0), lw=6)
    else:
        slab(c, x - w / 2, y - h, x + w / 2, y, INK, d=(-14, -10), lw=6)
        for a, b in ((.08, .30), (.36, .56), (.66, .94)): slab(c, x - w * .36, y - h + h * a, x + w * .36, y - h + h * b, COAL, d=(-8, -7), lw=4)
        kx, ky = x + w * .40, y - h * .42; slab(c, kx - 20, ky - 40, kx + 20, ky + 60, PAPER, d=(-5, -4), lw=4); (disc(c, kx, ky - 8, 24, RED, lw=5) if knob else dot(c, kx, ky - 8, 9, INK)); dot(c, kx, ky + 34, 7, INK)
def hooks_row(c, upto=0, tags=(), sw=0, hot=-1, y=430):
    for i, x in enumerate(HX): hook_(c, x, y, 1.0, hot=i == hot)
def tagshot(c, t, u, i, name):
    """The camera is close on hook i when its tag drops on it."""
    x = HX[i]; z = 1.75 + .10 * ease(u)
    with Cam(c, z, 540, 640, 540 - 540, 0) as _:
        c.translate(540 - x - 25, 60); wall(c, sides=False)
        for j in range(4): hook_(c, HX[j], 430, 1.0, hot=j == i); (tag(c, HX[j] + 28, 486, j + 1, .80, .03 * (-1) ** j) if j < i else None)
        k = out_back(ramp(t, .05, .30), 1.8); tag(c, x + 28, lerp(-300, 486, k), i + 1, .80, .25 * math.sin(t * 9) * math.exp(-t * 2.2))
    big(c, name, 540, 1290, 150, k=out_back(ramp(t, .55, .75), 2), rot=-.03)
# ---------- the shots ----------
def s_queue(c, t, u, d):
    with Cam(c, 1.0 + .10 * ease(u), 540, 520): wall(c); hooks_row(c)
    crowd(c, t, 1720, 800, 6, 40, 200)
def s_hooks(c, t, u, d):
    with Cam(c, 1.55 + .25 * ease(u), 540, 470): wall(c, sides=False); hooks_row(c)
    big(c, '4 HOOKS', 540, 1240, 210, k=out_back(ramp(t, .1, .3), 2), rot=-.03)
def s_ghost(c, t, u, d):
    with Cam(c, 1.12 + .06 * u, 540, 560): wall(c); hooks_row(c); mona(c, 540, 560, 400, ghost=True); (None if t > .5 else mona(c, 540, 560, 400, a=1))
    k = ramp(t, .5, .75)
    if t > .45: big(c, 'STOLEN!', 540, 1270, 250, col=PAPER, rot=-.05, k=out_back(k, 2.2))
def s_tags(c, t, u, d):
    with Cam(c, 1.28, 540, 560):
        wall(c); hooks_row(c)
        for i, x in enumerate(HX): k = out_back(ramp(t, .10 + .22 * i, .36 + .22 * i), 1.6); (tag(c, x + 28, lerp(-500, 486, k), i + 1, .78, .16 * math.sin(t * 8 + i) * math.exp(-max(0, t - .3 - .22 * i) * 2)) if t > .1 + .22 * i else None)
    p = ease(ramp(t, each.at(14) - each.at(7) - .1, each.at(17) - each.at(7)))
    with Cam(c, 1, 540, 1700, dx=lerp(900, 0, p)): crook(c, 640, 1800, 860, look=-1, armL=(66, 40), armR=(10, 6), lean=-.06)
def s_door(c, t, u, d): tagshot(c, t, u, 0, 'THE DOOR')
def s_closed(c, t, u, d):
    rect(c, 0, 0, W, H, INK); moon(c, 840, 300, 90); pool(c, 540, 1000, 900, core=.1, top=.5)
    # a palace gate in the early morning
    slab(c, -20, 470, W + 20, 560, INK, d=(-6, -10)); [slab(c, 40 + 250 * i, 560, 120 + 250 * i, 1240, COAL, d=(-12, 0)) for i in range(5)]; ink(c, [(300, 470), (540, 330), (780, 470)], INK, smooth=False, d=(-8, -10)); rect(c, 0, 1240, W, 1256, PAPER)
    ink(c, [(300, 1240), (300, 800), (360, 690), (540, 640), (720, 690), (780, 800), (780, 1240)], INK, smooth=False, d=(-10, -8)); [line(c, [(330 + 60 * i, 1236), (330 + 60 * i, 760 - 90 * math.sin(math.pi * (i + .5) / 8))], 9, PAPER) for i in range(8)]; line(c, [(306, 960), (774, 960)], 10, PAPER)
    sw = .06 * math.sin(t * 5) * math.exp(-t); c.save(); c.translate(540, 840); c.rotate(sw); line(c, [(-150, 90), (0, 0), (150, 90)], 7, PAPER); sheet(c, 0, 190, 440, 230); put(c, 'MUSEUM', 0, 158, 54); big(c, 'CLOSED', 0, 258, 100, col=RED, drop=None, edge=PAPER); c.restore(); label(c, 'MONDAY, AUGUST 21, 1911', 540, 1330, 44)
def s_lift(c, t, u, d):
    k = ease(ramp(t, .5, 1.3))
    with Cam(c, 1.06 + .05 * u, 540, 700):
        wall(c); hooks_row(c)
        crook(c, 540, 1560 , 1010, back=True, armL=(158 - 24 * k, 6), armR=(158 - 24 * k, 6), hair=INK); mona(c, 540, 500 + 60 * k, 330, rot=.03 * math.sin(t * 6) * k)
def s_plan(c, t, u, d):
    """A plan of the way out. The line stops at the door."""
    rect(c, 0, 0, W, H, INK); c.save(); c.translate(0, 40); [line(c, [(0, y), (W, y)], 2, PAPER, a=.16) for y in range(0, H, 60)]; [line(c, [(x, 0), (x, H)], 2, PAPER, a=.16) for x in range(0, W, 60)]
    w = [[(140, 240), (940, 240), (940, 620), (700, 620)], [(560, 620), (140, 620), (140, 240)], [(560, 620), (560, 840), (330, 840), (330, 1250), (440, 1250)], [(560, 1250), (700, 1250), (700, 620)], [(330, 960), (430, 960)], [(330, 1050), (430, 1050)], [(330, 1005), (430, 1005)], [(330, 1095), (430, 1095)]]; [line(c, p, 16 if len(p) > 2 else 7, PAPER) for p in w]
    [rect(c, 440 + 0 * i, 1240, 560, 1262, RED if int(t * 5) % 2 or t < d * .6 else PAPER) for i in (0,)]
    trace(c, [(300, 400), (630, 400), (630, 720), (620, 900), (500, 940), (500, 1200)], ease(u / .72), 18); mona(c, 300, 330, 90); put(c, 'GALLERY', 760, 330, 46, PAPER); put(c, 'BACK STAIRS', 860, 780, 40, PAPER); put(c, 'DOOR', 640, 1322, 50, PAPER, 'l'); c.restore()
    if u > .72: big(c, 'LOCKED', 540, 1180, 190, col=RED, drop=None, edge=PAPER, rot=-.08, k=out_back(ramp(u, .72, .86), 2))
def s_knob(c, t, u, d):
    rect(c, 0, 0, W, H, COAL); halftone(c, 'knobwall', lambda X, Y: .55 * np.clip(1 - (X + Y * .4) / 1500, 0, 1), PAPER); slab(c, 90, -20, 990, 2000, INK, d=(-16, 0), lw=8); slab(c, 210, 170, 870, 1350, COAL, d=(-14, -12), lw=6)
    slab(c, 420, 420, 640, 1120, PAPER, d=(-16, -12), lw=8); [dot(c, 530, y, 13, INK) for y in (470, 1070)]; ink(c, [(505, 870), (555, 870), (546, 920), (566, 1000), (494, 1000), (514, 920)], INK, smooth=False, d=None, rim=False)
    k = ease(ramp(t, .55, .95)); dot(c, 530, 660, 40, INK); x, y = lerp(530, 640, k), lerp(660, 600, k); disc(c, x, y, 108, RED, lw=9); ring(c, x, y, 66, 7, INK); hand(c, x + 14, y + 6, 1.35, rot=-.85 + .28 * math.sin(min(t, .55) * 14) * (1 - k), pose='grip', sleeve=PAPER, cuff=PAPER)
    if t > one.at(32) - one.at(27) + .02: big(c, 'STILL LOCKED', 540, 330, 150, col=PAPER, rot=-.03, k=out_back(ramp(t - (one.at(32) - one.at(27)), 0, .2), 2))
def plumber(c, x, y, s, **k): return person(c, x, y, s, coat=COAL, hat='cap', belt=False, collar=False, long_=False, beard=True, eyes='dot', shadow=False, **k)
def s_plumber(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 260, 640, 760, core=.1, top=.7); [line(c, [(x, 0), (x, 1330)], 3, PAPER, a=.35) for x in range(60, 620, 110)]; rect(c, 0, 1500, W, 1510, PAPER); door(c, 830, 1500, 380, 960, knob=False)
    crook(c, 560, 1560, 830, look=-1, eyes='wide', mouth='o', armL=(20, 20), armR=(70, 60)); ink(c, [(520, 1190), (760, 1230), (740, 1500), (500, 1470)], PAPER, smooth=False, d=None) if 0 else None
    x = lerp(-260, 210, ease(u / .7)); plumber(c, x, 1580 - 12 * abs(math.sin(t * 9)) * (u < .7), 820, look=1, armR=(12, 6), armL=(8, 8), walk=.7 * math.sin(t * 9) * (u < .7), bag=True)
def s_out(c, t, u, d):
    rect(c, 0, 0, W, H, INK); k = ease(ramp(t, .1, .45)); door(c, 700, 1480, 520, 1080, open_=max(.02, k)); flat(c, [(440, 1480), (960, 1480), (1200, 1920), (120, 1920)], PAPER, a=1) if k > .3 else None; rect(c, 0, 1480, 400, 1488, PAPER)
    with Cam(c, 1, 700, 1300): crook(c, 720 + 60 * u, 1510 + 30 * u, 800, back=True, walk=.5 * math.sin(t * 9), armL=(16, 40), armR=(16, 40))
    plumber(c, 210, 1620, 900, look=1, armR=(86, 14 + 12 * math.sin(t * 6)), armL=(8, 8), mouth='smile')
    big(c, 'AFTER YOU.', 520, 300, 170, k=out_back(ramp(t, .3, .5), 2), rot=-.03)
def s_wall(c, t, u, d): tagshot(c, t, u, 1, 'THE WALL')
def s_shrug(c, t, u, d):
    wall(c); hooks_row(c); k = .5 + .5 * math.sin(t * 2.4 - 1.2); kw = dict(hat='kepi', buttons=True, collar=False, belt=False, tash=True, shadow=False)
    for i, (x, s) in enumerate(((250, 900), (830, 940))): q = ease(ramp(t, .3 + .5 * i, .6 + .5 * i)); person(c, x, 1660, s, eyes='dot', look=(1, -1)[i], armL=(lerp(8, 40, q), lerp(6, 86, q)), armR=(lerp(8, 40, q), lerp(6, 86, q)), mouth='flat', **kw)
    big(c, '?', 540, 720, 420, col=RED, drop=INK, edge=PAPER, k=out_back(ramp(t, .5, .75), 2))
def camera(c, x, y, s, screen_=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    for a in (-190, 0, 190): line(c, [(a * .25, 120), (a, 720)], 26, PAPER); line(c, [(a * .25, 120), (a, 720)], 15, INK)
    slab(c, -190, -190, 190, 150, INK, d=(-16, -12), lw=7); [slab(c, -150 + 14 * i, -160 + 12 * i, 150 - 14 * i, 120 - 12 * i, COAL if i % 2 else INK, d=None, lw=4, rim=True) for i in range(4)]; disc(c, 0, -20, 92, INK, lw=8); disc(c, 0, -20, 66, COAL, lw=6); dot(c, -22, -44, 16, PAPER); c.restore()
def s_photo(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 300, 560, 760, core=.15, top=.8); rect(c, 0, 1480, W, 1490, PAPER)
    with Cam(c, 1.0 + .06 * u, 540, 800):
        camera(c, 800, 860, .95); slab(c, 148, 1130, 488, 1480, COAL, d=(-12, -8)); mona(c, 318, 760, 330, rot=-.02)
        if t > .95: f = 1 - ramp(t, .95, 1.35); rays(c, 800, 560, 16, 40, 900 * f + 40, PAPER, a=1, turn=.2) if f > .02 else None
        slab(c, 760, 560, 840, 680, INK, d=(-6, -6)); disc(c, 800, 555, 60, PAPER, 26)
    label(c, 'SURELY SHE IS HERE', 540, 240, 60, rot=-.02)
def s_isnt(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 300, 560, 760, core=.15, top=.8); rect(c, 0, 1480, W, 1490, PAPER); camera(c, 800, 860, .95); slab(c, 148, 1130, 488, 1480, COAL, d=(-12, -8)); mona(c, 318, 760, 330, ghost=True); slab(c, 760, 560, 840, 680, INK, d=(-6, -6)); disc(c, 800, 555, 60, PAPER, 26)
    big(c, 'NOPE.', 560, 370, 280, col=RED, edge=PAPER, drop=None, k=out_back(ramp(t, .02, .2), 2.2), rot=-.05)
def s_day(c, t, u, d):
    """The shadow of the hooks goes round like the hand of a clock."""
    rect(c, 0, 0, W, H, INK); x, y, R = 540, 700, 400; h = 26 * ease(u / .8); dot(c, x, y, R + 34, PAPER); dot(c, x, y, R + 18, INK); dot(c, x, y, R, PAPER); a0 = -math.pi / 2; a = a0 + 2 * math.pi * h / 12
    lap = min(1, h / 12); c.new_path(); c.move_to(x, y); c.arc(x, y, R * .94, a0, a0 + 2 * math.pi * lap); c.close_path(); c.set_source(screen(INK, 'dots', .3, 13)); c.fill()
    if h > 12: c.new_path(); c.move_to(x, y); c.arc(x, y, R * .94, a0, a0 + 2 * math.pi * min(1, (h - 12) / 12)); c.close_path(); c.set_source(screen(INK, 'hatch', .5, 13)); c.fill()
    if h > 24: c.new_path(); c.move_to(x, y); c.arc(x, y, R * .94, a0, a0 + 2 * math.pi * (h - 24) / 12); c.close_path(); c.set_source_rgb(*RED); c.fill()
    for i in range(12): b = i * math.pi / 6; line(c, [(x + math.cos(b) * R * .84, y + math.sin(b) * R * .84), (x + math.cos(b) * R * .95, y + math.sin(b) * R * .95)], 16 if i % 3 == 0 else 8)
    line(c, [(x, y), (x + math.cos(a) * R * .56, y + math.sin(a) * R * .56)], 26); b = a0 + 2 * math.pi * (h % 1); line(c, [(x, y), (x + math.cos(b) * R * .78, y + math.sin(b) * R * .78)], 13); dot(c, x, y, 28, RED); big(c, f'{int(h + .01)} HOURS', 540, 1330, 190)
def s_print(c, t, u, d): tagshot(c, t, u, 2, 'THE PRINT')
def s_glass(c, t, u, d):
    rect(c, 0, 0, W, H, INK); fall(c, 200, 1500, top=.45); k = ease(u / .7); mx, my = lerp(900, 560, k), lerp(1200, 690, k)
    c.save(); c.translate(540, 720); c.rotate(-.08); slab(c, -330, -480, 330, 480, GOLD, d=(-16, -14), lw=8); slab(c, -262, -412, 262, 412, PAPER, d=None, lw=6); tint(c, [(-262, -412), (262, -412), (-262, 180)], INK, k=.10, size=14); c.restore(); fingerprint(c, 560, 690, .42, INK, 11)
    magnifier(c, mx, my, 250, lambda: (rect(c, mx - 260, my - 260, mx + 260, my + 260, PAPER), fingerprint(c, 560 + (560 - mx) * 1.2, 690 + (690 - my) * 1.2, 1.18, RED, 10)), rot=-.6)
def card(c, x, y, s=1.0, rot=0, name=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); sheet(c, 0, 0, 820, 620); put(c, 'POLICE', -370, -240, 60, INK, 'l'); rect(c, -370, -214, 370, -208, INK)
    for i, k in enumerate((0, 1)):
        c.save(); c.translate(-280 + 210 * i, -40); rect(c, -90, -120, 90, 130, INK); c.rectangle(-90, -120, 180, 250); c.clip(); ink(c, [(-90, 140), (-70, 70), (70, 70), (90, 140)], PAPER, d=(-10, 0), lw=4); head(c, 0, 0, 62, hat=None, hair_='x', tash=True, look=(0, 1)[i], eyes='slit'); c.restore()
    for i in range(5): slab(c, -370 + 150 * i, 130, -240 + 150 * i, 280, PAPER, d=None, lw=4); fingerprint(c, -305 + 150 * i, 206, .30, INK if i != 1 else RED, 13)
    put(c, 'ARRESTED', 120, -130, 44, INK, 'l'); put(c, 'BEFORE: YES', 120, -72, 44, INK, 'l'); put(c, 'PRINTS: YES', 120, -14, 44, INK, 'l'); typed_lines(c, 120, 26, 240, 2, 34, 8); c.restore()
def s_card(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rays(c, 540, 700, 20, 0, 1500, RED, turn=.05 * t); k = out_back(ramp(t, 0, .3), 1.2); card(c, 540, lerp(1500, 700, k), 1.12, lerp(.4, -.05, k)); stamp(c, 'ON FILE', 640, 1160, 130, INK, -.1, ramp(t, 1.2, 1.4)) if 0 else (big(c, 'ON FILE', 560, 1260, 210, k=out_back(ramp(t, three.at(14) - three.at(8), three.at(14) - three.at(8) + .2), 2), rot=-.04))
def s_files(c, t, u, d):
    """A wall of drawers sorted by heads, arms and feet. Nobody can find a thumb in it."""
    rect(c, 0, 0, W, H, INK); names = ['HEAD', 'ARM', 'FOOT', 'EAR', 'FINGER', 'HEIGHT', 'NOSE', 'REACH']; oy = -60 * u
    for j in range(9):
        for i in range(4):
            x, y = 60 + 245 * i, 80 + 160 * j + oy; o = 26 * max(0, math.sin(t * 2.5 + i * 2 + j * 1.3)) if (i * 3 + j) % 5 == 0 else 0; slab(c, x, y + o, x + 225, y + 140 + o, COAL, d=(-9, -8), lw=5); slab(c, x + 34, y + 24 + o, x + 191, y + 78 + o, PAPER, d=None, lw=3); put(c, names[(i + j * 3) % 8], x + 112, y + 65 + o, 36); line(c, [(x + 84, y + 108 + o), (x + 141, y + 108 + o)], 12, PAPER)
    person(c, 330, 1700, 700, hat=None, hair_='x', specs=True, eyes='dot', coat=PAPER, belt=False, collar=False, buttons=True, look=.8, armR=(100 + 6 * math.sin(t * 5), 40), armL=(30, 90), mouth='frown')
    c.save(); c.translate(700, 1130); c.rotate(.15 * math.sin(t * 4)); line(c, [(-150, 0), (150, 0)], 22, PAPER); line(c, [(-150, 0), (150, 0)], 10, INK); [line(c, [(a, -10), (a * .9, 150)], 18, PAPER) for a in (-140, 60)]; c.restore()
    fingerprint(c, 850, 1190, .34, RED, 13); ring(c, 850, 1190, 84, 8, RED)
def s_half(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); x, y, R = 540, 660, 380; dot(c, x, y, R + 26, INK); dot(c, x, y, R, PAPER); k = ease(ramp(t, .5, 1.7)); c.new_path(); c.move_to(x, y); c.arc(x, y, R * .96, -math.pi / 2, -math.pi / 2 + math.pi * k + .001); c.close_path(); c.set_source_rgb(*RED); c.fill()
    for i in range(12): b = i * math.pi / 6; line(c, [(x + math.cos(b) * R * .84, y + math.sin(b) * R * .84), (x + math.cos(b) * R * .95, y + math.sin(b) * R * .95)], 16 if i % 3 == 0 else 8)
    b = -math.pi / 2 + math.pi * k; line(c, [(x, y), (x + math.cos(b) * R * .8, y + math.sin(b) * R * .8)], 18); line(c, [(x, y), (x + math.cos(-math.pi / 2 + .26 + k * .26) * R * .5, y + math.sin(-math.pi / 2 + .26 + k * .26) * R * .5)], 26); dot(c, x, y, 26, INK); label(c, 'R. B. FOSDICK, 1915', 540, 170, 52, rot=-.015); big(c, '30 MINUTES', 540, 1280, 168, col=PAPER, k=out_back(ramp(t, three.at(34) - three.at(26) - .1, three.at(34) - three.at(26) + .1), 2))
def s_visit(c, t, u, d): tagshot(c, t, u, 3, 'THE VISIT')
def s_street(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 760, 420, 700, core=.05, top=.5); moon(c, 230, 300, 80); slab(c, 330, 240, 1120, 1530, INK, d=(-16, -10), lw=7, tone=False); bricks(c, 350, 270, 1040, 1480, k=.10, a=.5)
    for i in range(3):
        for j in range(3): on = (i, j) == (1, 0); x, y = 420 + 210 * i, 330 + 300 * j; slab(c, x, y, x + 130, y + 190, PAPER if on else COAL, d=None, lw=6, rim=True); line(c, [(x + 65, y), (x + 65, y + 190)], 6, INK if on else PAPER); line(c, [(x, y + 80), (x + 130, y + 80)], 6, INK if on else PAPER)
    head(c, 700, 456, 46, hat=None, hair_='x', tash=True, look=-.8); slab(c, 640, 1240, 810, 1530, COAL, d=(-8, -8)); rect(c, 0, 1530, W, 1540, PAPER)
    x = lerp(-120, 430, ease(u / .85)); beam(c, x + 110, 1150, -1.05 + .1 * math.sin(t * 3), .22, 700, PAPER, .95) if 0 else None; person(c, x, 1620, 820, look=1, armR=(30, 60), armL=(12, 20), walk=.8 * math.sin(t * 8) * (u < .85), band=PAPER)
def room(c, xray=0, t=0):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 380, 900, core=.12, squash=1.1, top=.75); rect(c, 0, 1330, W, 1342, PAPER); boards(c, 1342, n=7); line(c, [(540, 0), (540, 210)], 7, PAPER); ink(c, [(430, 290), (490, 210), (590, 210), (650, 290)], RED, smooth=False, d=(-10, -8)); disc(c, 540, 300, 30, PAPER, d=None)
    slab(c, 60, 420, 250, 700, INK, d=(-8, -8)); line(c, [(155, 420), (155, 700)], 7, PAPER); line(c, [(60, 560), (250, 560)], 7, PAPER)
def trunk(c, x, y, w, h, xray=0, t=0):
    slab(c, x - w / 2, y - h, x + w / 2, y, COAL, d=(-14, -12), lw=7); [slab(c, x - w / 2 + k, y - h, x - w / 2 + k + 34, y, INK, d=(-6, 0), lw=4) for k in (w * .16, w * .74)]; slab(c, x - w / 2, y - h * .72, x + w / 2, y - h * .64, INK, d=None, lw=4, rim=True); slab(c, x - 28, y - h * .74, x + 28, y - h * .52, PAPER, d=(-5, -5), lw=4)
def s_ask(c, t, u, d):
    leave = ramp(t, four.at(16) - four.at(12) - .1, d); room(c); trunk(c, 800, 1400, 420, 250)
    crook(c, 700, 1600, 880, look=-1, eyes='dot', armL=(14, 10), armR=(14, 10), mouth='smile' if leave > .3 else 'flat')
    x = lerp(260, -330, ease(leave)); a, b = person(c, x, 1640, 930, look=1 if leave <= 0 else -1, armR=(16, -96 + 6 * math.sin(t * 16) * (leave <= 0)), armL=(12, -80), band=PAPER, walk=.8 * math.sin(t * 9) * (leave > 0)); 
    box(c, (a[0] + b[0]) / 2, min(a[1], b[1]) - 26, 130, 96, PAPER, -.06, d=None) if leave <= .12 else None
def s_there(c, t, u, d):
    """The same room. The light goes red and one can see into the trunk."""
    room(c); trunk(c, 560, 1330, 760, 540); crook(c, 170, 1560, 800, look=1, armL=(10, 10), armR=(10, 10), mouth='smile'); k = ease(ramp(t, .08, .35)); c.save(); c.rectangle(180, 790, 760 * k, 540); c.clip(); rect(c, 180, 790, 940, 1330, RED); c.save(); c.translate(560, 1065); mona(c, 0, 0, 290, frame=False, rot=math.pi / 2 * 0 - .0) if 0 else None; c.restore(); mona(c, 560, 1062, 330, frame=False); c.restore()
    if k > .5: c.rectangle(180, 790, 760, 540); c.set_source_rgb(*PAPER); c.set_line_width(12); c.set_dash([30, 18]); c.stroke(); c.set_dash([])
def s_mirror(c, t, u, d):
    """Who caught him? Two panels, one man."""
    k = ease(ramp(t, who.at(5) - who.t0 - .1, who.at(5) - who.t0 + .16)); a = [(36, 40), (1044, 44), (1040, 700), (40, 760)]; b = [(40, 786), (1040, 726), (1044, 1880), (36, 1876)]
    def up(): rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 0), (W, 0), (W, 400), (0, 760)], INK, k=.25, size=14); crook(c, 600, 1230, 1150, look=0, eyes='wide', mouth='o', armL=(8, 6), armR=(8, 6))
    def low(): rect(c, 0, 0, W, H, RED); rays(c, 520, 1100, 16, 0, 1500, INK, turn=.1 * t, k=.45); crook(c, 480, 1960, 1200, look=0, armL=(20, 10), armR=(30, 20), mouth='smile'); hand(c, 800, 1010, .8, rot=-.25, pose='point', sleeve=PAPER, cuff=PAPER)
    panel(c, a, up); label(c, 'WHO CAUGHT THIS MAN?', 540, 130, 58, rot=-.02)
    def ask(): rect(c, 0, 0, W, H, INK); pool(c, 540, 1080, 620, RED, core=.05, top=.8); big(c, '?', 540, 1270, 520, col=PAPER, k=out_back(ramp(t, .25, .5), 1.8), rot=.05 * math.sin(t * 3))
    panel(c, b, ask)
    if k > 0:
        with Cam(c, 1, 540, 900, dy=1200 * (1 - k)): panel(c, b, low); big(c, 'THIS MAN.', 400, 1360, 170, k=out_back(ramp(t, who.at(5) - who.t0 + .1, who.at(5) - who.t0 + .3), 2), rot=-.03)
def s_map(c, t, u, d):
    """From Paris to Florence, two years later."""
    rect(c, 0, 0, W, H, INK); [line(c, [(0, y), (W, y)], 2, PAPER, a=.13) for y in range(0, H, 90)]; [line(c, [(x, 0), (x, H)], 2, PAPER, a=.13) for x in range(0, W, 90)]
    fr = [(80, 420), (200, 380), (330, 250), (470, 190), (640, 280), (760, 360), (740, 520), (690, 620), (740, 760), (720, 880), (560, 930), (420, 900), (400, 1010), (200, 960), (150, 820), (190, 640), (70, 500)]; it = [(700, 770), (760, 700), (880, 640), (1010, 650), (1040, 740), (960, 780), (990, 900), (1090, 1060), (1100, 1200), (1010, 1120), (900, 1000), (840, 900), (740, 880)]
    ink(c, it, COAL, smooth=False, lw=5, d=(-9, -8)); ink(c, fr, PAPER, smooth=False, lw=5, d=(-12, -10)); [ink(c, [(700 + 38 * i, 700 - 18 * i), (724 + 38 * i, 640 - 20 * i), (748 + 38 * i, 690 - 18 * i)], INK, smooth=False, d=(-6, -5), lw=4) for i in range(6)]
    p = trace(c, [(400, 380), (520, 520), (640, 700), (720, 790), (800, 830), (900, 860)], ease(ramp(u, .15, .9)), 16); put(c, 'PARIS', 430, 372, 62, INK, 'l'); put(c, 'FLORENCE', 1010, 830, 62, PAPER, 'r') if u > .8 else None
    c.save(); c.translate(p[0], p[1] - 46); trunk(c, 0, 0, 130, 84); c.restore(); big(c, '2 YEARS LATER', 540, 1280, 145, k=out_back(ramp(t, .1, .3), 2), rot=-.02)
def dealer(c, x, y, s, **k): return person(c, x, y, s, coat=INK, tie=RED, hat=None, hair_='x', hair=PAPER, specs=True, belt=False, tash=True, **k)
def s_offer(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 600, 820, core=.15, top=.8)
    for x, y, k in ((120, 330, 1), (970, 330, 0)): other(c, x, y, 220, 280, k)
    person(c, 860, 1640, 960, hat=None, hair_='x', hair=INK, specs=True, tie=RED, belt=False, look=-1, eyes='wide', mouth='o', armL=(20, 100), armR=(20, 100)); crook(c, 200, 1640, 900, look=1, armR=(70, 24), armL=(20, 10), mouth='smile'); k = ease(ramp(t, .15, .5)); mona(c, 530, 900, 300, rot=.02)
    if k < 1: ink(c, [(320, lerp(650, 1250, k)), (740, lerp(650, 1250, k)), (760, 1260), (300, 1260)], PAPER, smooth=False, d=(-20, 0), lw=7)
    slab(c, -20, 1260, W + 20, 1330, COAL, d=(0, -12)); rect(c, 0, 1330, W, H, INK)
def s_call(c, t, u, d):
    a = [(36, 40), (1044, 44), (1044, 940), (36, 1010)]; b = [(36, 1036), (1044, 966), (1044, 1880), (36, 1876)]
    def up(): rect(c, 0, 0, W, H, PAPER); tint(c, [(0, 500), (W, 200), (W, 1100), (0, 1100)], INK, k=.3, size=14); person(c, 330, 1500, 1350, hat=None, hair_='x', specs=True, tie=RED, belt=False, look=1, eyes='dot', mouth='talk' if int(t * 8) % 2 else 'flat', armR=(40, 60), armL=(10, 5)); person(c, 830, 1520, 1300, hat='kepi', buttons=True, collar=False, belt=False, look=-1, eyes='dot', shadow=False, tash=True, armL=(20, 40), armR=(8, 6))
    def low(): rect(c, 0, 0, W, H, RED); [hand(c, x, 1330, 1.0, rot=r, pose='grip', sleeve=PAPER, cuff=PAPER) for x, r in ((330, .5), (750, -.5))]; [(ring(c, x, 1340, 104, 40, INK), ring(c, x, 1340, 104, 18, PAPER)) for x in (340, 740)]; [ring(c, 440 + 50 * i, 1345 + 8 * math.sin(i + t * 9), 26, 12, INK) for i in range(5)]
    panel(c, a, up); k = ease(ramp(t, .16, .40)); 
    if k > 0:
        with Cam(c, 1, 540, 900, dy=1100 * (1 - k)): panel(c, b, low)
def s_jail(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 540, 600, 760, core=.2, top=.8); crook(c, 540, 1700, 1150, look=.2, armL=(10, 6), armR=(10, 6)); [(line(c, [(x, 0), (x, H)], 44, INK), line(c, [(x, 0), (x, H)], 30, PAPER), line(c, [(x + 6, 0), (x + 6, H)], 18, INK)) for x in range(90, 1080, 180)]
    label(c, 'ONE YEAR, 15 DAYS', 540, 1110, 58, rot=-.02); (label(c, 'CUT TO ABOUT 7 MONTHS', 540, 1230, 58, RED, rot=.015) if t > .6 else None)
def s_boss(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 760, 600, 760, core=.1, top=.7); rect(c, 0, 1500, W, 1510, PAPER); door(c, 800, 1500, 440, 1000, open_=.9); x = lerp(560, 330, u); a, b = person(c, x, 1580 - 10 * abs(math.sin(t * 7)), 900, hat='top', tie=RED, beard=True, shadow=False, eyes='shut', look=-.6, belt=False, armL=(14, -70), armR=(14, -70), walk=.6 * math.sin(t * 7)); slab(c, x - 170, 1040, x + 170, 1230, PAPER, d=(-14, -10), lw=7); [box(c, x + k, 1020 - 14 * (i % 2), 60, 90, (RED, COAL, PAPER)[i], .1 * (i - 1), lw=4) for i, k in enumerate((-90, 0, 90))]; slab(c, x - 170, 1060, x + 170, 1230, PAPER, d=(-14, -10), lw=7); label(c, 'DIRECTOR', 800, 420, 44)
def s_mask(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'maskfall', lambda X, Y: .7 * np.clip((Y - 700) / 1100, 0, 1), INK); k = out_back(ramp(t, .5, .8), 1.4); y = lerp(500, 660, ramp(t, 0, .4)); r = .06 * math.sin(t * 4)
    c.save(); c.translate(540, 640); c.rotate(r); [line(c, [(s * 330, -20), (s * 470, -80), (s * 520, 20)], 12, INK, smooth=True) for s in (-1, 1)]; p = [(-350, -60), (-170, -120), (0, -80), (170, -120), (350, -60), (330, 70), (170, 140), (50, 60), (0, 40), (-50, 60), (-170, 140), (-330, 70)]; ink(c, p, INK, d=(-16, -14), lw=8); [ink(c, [(s * 90, 10), (s * 170, -40), (s * 250, 0), (s * 170, 50)], RED, d=None, lw=6) for s in (-1, 1)]; c.restore()
    if k > 0: c.save(); c.translate(540, 640); c.scale(k, k); [(line(c, q, 74, PAPER), line(c, q, 48, INK)) for q in ([(-300, -260), (300, 260)], [(300, -260), (-300, 260)])]; c.restore()
def s_chain(c, t, u, d):
    """Everybody points at the next one."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 620, 860, core=.1, top=.7); rect(c, 0, 1560, W, 1570, PAPER); ks = [dict(hat='kepi', buttons=True, collar=False, belt=False, tash=True, shadow=False), dict(hat='cap', collar=False, belt=False, long_=False, beard=True, coat=COAL), dict(hat='fedora', band=PAPER, shadow=False), dict(hat='top', tie=RED, belt=False, shadow=False, tash=True)]
    for i, kw in enumerate(ks): q = ease(ramp(t, .1 + .28 * i, .3 + .28 * i)); person(c, 140 + 255 * i, 1640 + 20 * (i % 2), 800, eyes='dot', look=.9 * q, armR=(lerp(8, 82, q), lerp(6, 8, q)), armL=(10, 6), mouth='flat', **kw)
    for i in range(4): big(c, 'HIM', 175 + 250 * i, 590 - 30 * (i % 2), 110, col=PAPER, drop=RED, rot=(-.08, .06)[i % 2], k=out_back(ramp(t, .22 + .28 * i, .40 + .28 * i), 2))
def s_late(c, t, u, d):
    """Paris comes running."""
    rect(c, 0, 0, W, H, INK); pool(c, 540, 700, 900, core=.05, top=.75); roofs(c, 760, 5, .4); rect(c, 0, 1500, W, H, INK); rect(c, 0, 1500, W, 1510, PAPER)
    for i in range(7): x = -420 + 210 * i + 260 * u + 30 * math.sin(i * 2.2); h = BACKS[i % 8]; person(c, x, 1600 + 40 * (i % 3), 720 + 40 * (i % 2), hat=h[0], dress=h[0] == 'lady', collar=h[0] != 'lady', look=1, eyes='wide', mouth='o', lean=.10, walk=.9 * math.sin(t * 11 + i), armR=(50 + 20 * math.sin(t * 11 + i), 60), armL=(30 - 20 * math.sin(t * 11 + i), 50), band=RED if i % 3 == 0 else PAPER, belt=False, shadow=False)
    big(c, 'TOO LATE', 540, 420, 230, k=out_back(ramp(t, end.at(20) - end.at(11) - .05, end.at(20) - end.at(11) + .15), 2), rot=-.04)
def s_again(c, t, u, d):
    with Cam(c, 1.0, 540, 520): wall(c); hooks_row(c)
    crowd(c, t, lerp(1960, 1720, ease(u / .6)), 800, 6, 40, 200)
A = lambda l, i, b=.06: l.at(i) - b
SHOTS = [(0, s_queue), (A(hook, 8), s_hooks), (each.t0 - .06, s_ghost), (A(each, 7), s_tags), (one.t0 - .06, s_door), (A(one, 4), s_closed), (A(one, 10), s_lift), (A(one, 21), s_plan), (A(one, 27), s_knob), (A(one, 34), s_plumber), (A(one, 39), s_out),
         (two.t0 - .06, s_wall), (A(two, 4), s_shrug), (A(two, 11), s_photo), (A(two, 17), s_isnt), (A(two, 19), s_day), (three.t0 - .06, s_print), (A(three, 4), s_glass), (A(three, 8), s_card), (A(three, 18), s_files), (A(three, 26), s_half),
         (four.t0 - .06, s_visit), (A(four, 4), s_street), (A(four, 12), s_ask), (A(four, 19), s_there), (who.t0 - .06, s_mirror), (A(who, 7), s_map), (A(who, 12), s_offer), (A(who, 18), s_call), (cost.t0 - .06, s_jail), (A(cost, 6), s_boss), (end.t0 - .06, s_mask), (A(end, 5), s_chain), (A(end, 11), s_late), (A(end, 22), s_again)]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, turns=dict(s_door='down', s_plan='left', s_plumber='right', s_wall='left', s_photo='up', s_print='left', s_files='up', s_visit='left', s_ask='left', s_mirror='ink', s_map='right', s_jail='left', s_boss='left', s_mask='ink', s_late='right'), bare=('s_mirror', 's_call'))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__': main(globals(), 'cgs01')
