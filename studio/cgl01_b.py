"""CL01, second part: the jeweler, the engineer, the man on the train."""
from cgl01_base import *
from cgl01_a import arrow, billiard, boat
def y1(c, t, u, d):
    """Ten boxes, and one of them goes to New York."""
    night(c, 960, 520, 950, .7); floor(c, 800); k = ease((since('jew1', 'so') + .1) / 1.0)
    for i in range(10):
        x, y = 300 + 300 * (i % 5), 520 + 270 * (i // 5)
        if i == 4: x += 520 * k * (since('jew1', 'so') > -.1); y -= 60 * math.sin(math.pi * k)
        slab(c, x - 105, y - 150, x + 105, y, COAL if i != 4 else RED, d=(-10, -9), lw=6); heap(c, x, y - 142, 170, 9, 21, i, .3)
    rect(c, 0, 520, W, 526, PAPER); chapter(c, t, 3, 'THE JEWELER')
    if since('jew1', 'tenth') > -.1: big(c, '1/10', 1500, 250, 150, col=PAPER, k=popin('jew1', 'tenth'), rot=.04)
def y2(c, t, u, d):
    night(c, 960, 380, 900, .8); [slab(c, 180 + 420 * i, 520, 540 + 420 * i, 1010, COAL, d=(-12, -10), lw=7) for i in range(4)]; [[slab(c, 214 + 420 * i + 78 * j, 700, 262 + 420 * i + 78 * j, 800, PAPER, d=(-6, -6), lw=5) for j in range(4)] for i in range(4)]; slab(c, 160, 480, 1840, 530, INK, d=(-6, -10)); floor(c, 1010); rect(c, 0, 1018, W, H, INK)
    with At(c, 960, 640, popin('jew1', 'best', lead=.1), -.02): slab(c, -560, -170, 560, 90, PAPER, d=(-14, -12), lw=10); put(c, 'CHARLES LEWIS', 0, -84, 70); put(c, 'TIFFANY', 0, 60, 150, RED, font='Anton')
    star(c, 1560, 260, 70 + 20 * math.sin(t * 6)); star(c, 380, 300, 46 + 14 * math.sin(t * 5 + 2))
def y3(c, t, u, d):
    """The room on Madison Avenue."""
    night(c, 960, 400, 1000, .75); lamp(c, 960, 0, 70); [slab(c, x - 130, 180, x + 130, 520, COAL, d=(-10, -10), lw=7) for x in (330, 1590)]; [mt(c, x, 350) for x in (330, 1590)]
    lab = []
    for nm, x, key, lb in (('gen1', 330, 'mcclellan', 'McCLELLAN'), ('gen2', 700, 'butler', 'BUTLER'), ('greeley', 1590, 'greeley', 'GREELEY')):
        if since('jew2', key) > -.35: k = out_back((since('jew2', key) + .35) / .35, 1.3); who(c, nm, x, 1040 + 500 * (1 - k), 720, look=(960 - x) / 800, eyes='dot'); lab.append((lb, x))
    if since('jew2', 'and') > -.2: k = ease((since('jew2', 'and') + .2) / .4); who(c, 'tiff', 1200, 1040 + 500 * (1 - k), 740, look=-.6)
    table(c, 960, 700, 420, 260); heap(c, 960, 700, 260, 18, 22, 4, .4); [label(c, q, x, 850, 46) for q, x in lab]; label(c, 'NEW YORK, OCTOBER 1871', 960, 240, 50) if since('jew2', 'general') < -.1 else None
def y3a(c, t, u, d):
    """A house on Madison Avenue."""
    rect(c, 0, 0, W, H, INK); moon(c, 330, 220, 80); stars(c, 50, 400); halftone(c, 'mad', lambda X, Y: .45 * np.clip((Y - 300) / 500, 0, 1) * (Y < 900), PAPER)
    with Cam(c, 1 + .05 * u, 960, 600):
        for i, x in enumerate((180, 640, 1100, 1560)):
            hot = i == 2; slab(c, x, 210 + 30 * (i % 2), x + 440, 940, RED if hot else COAL, d=(-13, -12), lw=8); slab(c, x - 14, 180 + 30 * (i % 2), x + 454, 226 + 30 * (i % 2), INK, d=(-6, -8), lw=6); [slab(c, x + 50 + 126 * k, 300 + 190 * j, x + 130 + 126 * k, 430 + 190 * j, PAPER if hot or (k + j + i) % 3 == 0 else INK, d=(-8, -8), lw=5) for k in range(3) for j in range(2)]; slab(c, x + 170, 700, x + 280, 940, INK, d=(-8, -8), lw=6)
    floor(c, 940); rect(c, 0, 948, W, H, INK); label(c, 'NEW YORK, OCTOBER 1871', 960, 110, 60, rot=-.02)
def mt(c, x, y): tint(c, [(x - 110, y + 90), (x - 30, y - 40), (x + 30, y + 20), (x + 70, y - 20), (x + 110, y + 90)], PAPER, 'hatch', .35)
def y4(c, t, u, d):
    rect(c, 0, 0, W, H, RED); halftone(c, 'tsay', lambda X, Y: .55 * np.clip((X - 700) / 1300, 0, 1), INK); talk = math.sin(t * 17) > 0
    bust(c, 'tiff', 560, 440, 190, look=.4, mouth='talk' if talk else 'flat'); hand(c, 900, 600, .95, rot=.05, pose='pinch', sleeve=INK); gem(c, 892, 556, 84, 'diamond', .1, shine=.8)
    bubble(c, 1400, 330, 760, 330, (1080, 610)); put(c, 'BEYOND', 1400, 300, 120, INK, font='Anton'); put(c, 'QUESTION', 1400, 440, 130, RED, font='Anton'); label(c, 'CHARLES LEWIS TIFFANY', 1400, 720, 46)
def y5(c, t, u, d):
    """The number, and what they make of it."""
    night(c, 960, 460, 950, .8); a = since('jew3', 'hundred'); b = since('jew3', 'so')
    if b < -.1:
        if a > -.2: slab(c, 660, 650, 1260, 830, RED, d=(-12, -10), lw=8); heap(c, 960, 660, 460, 34, 30, 4, .34); big(c, money(150000 * ease((a + .2) / .8)), 960, 330, 240, k=popin('jew3', 'hundred', lead=.15), rot=-.02)
        if since('jew3', 'tenth') > -.1: big(c, '1/10', 960, 800, 130, k=popin('jew3', 'tenth'))
        if a <= -.2: big(c, '2 DAYS LATER', 960, 560, 190, k=popin('jew3', None), rot=-.02)
    else:
        for i in range(10): q = out_back((b + .1 - .05 * i) / .25, 1.5); x, y = 330 + 315 * (i % 5), 640 + 210 * (i // 5); (slab(c, x - 120, y - 80 * q, x + 120, y + 40, RED if i == 4 else COAL, d=(-9, -8), lw=6), put(c, '$150,000', x, y + 8, 52, PAPER, font='Anton')) if q > .1 else None
        big(c, money(lerp(150000, 1500000, ease((since('jew3', 'one') + .1) / .9))), 960, 380, 250, col=PAPER, rot=-.02)
def y6(c, t, u, d):
    """What he knew, and what he was shown."""
    rect(c, 0, 0, W, H, INK); flat(c, [(0, 0), (990, 0), (930, H), (0, H)], PAPER); halftone(c, 'unc', lambda X, Y: .8 * np.clip(1 - np.hypot(X - 1440, Y - 460) / 600, 0, 1) * (X > 995 - Y * .056), PAPER); line(c, [(990, 0), (930, H)], 14, INK)
    brilliant(c, 480, 470, 260); star(c, 700, 270, 80 + 20 * math.sin(t * 6), RED)
    ink(c, [(1300, 330), (1420, 270), (1560, 310), (1640, 430), (1600, 590), (1470, 660), (1330, 620), (1260, 480)], PAPER, d=(-26, -20), lw=10); [line(c, [(1360 + 60 * i, 400 + 40 * (i % 2)), (1400 + 60 * i, 440 + 40 * (i % 2))], 6, INK) for i in range(3)]
    label(c, 'CUT', 480, 840, 64); label(c, 'UNCUT', 1450, 840, 64)
    if since('jew4', 'hardly') > -.1: big(c, '?', 1450, 580, 330, col=RED, edge=INK, drop=None, k=popin('jew4', 'hardly'))
def brilliant(c, x, y, r):
    p = [(-1, -.25), (-.55, -.62), (.55, -.62), (1, -.25), (0, .85)]; q = [(x + a * r, y + b * r) for a, b in p]; ink(c, q, PAPER, smooth=False, d=(-18, -14), lw=11); line(c, [q[0], q[3]], 8); [line(c, [(x + a * r, y - .25 * r), (x, y + .85 * r)], 6) for a in (-.45, .45)]; line(c, [q[0], (x - .75 * r * .4, y - .62 * r), (x - .45 * r, y - .25 * r), (x, y - .62 * r), (x + .45 * r, y - .25 * r), (x + .3 * r, y - .62 * r), q[3]], 6) if 0 else line(c, [q[1], (x - .45 * r, y - .25 * r), (x, y - .62 * r), (x + .45 * r, y - .25 * r), q[2]], 6)
def chicken(c, x, y, s, t):
    with At(c, x, y, s):
        for k in (-30, 40): line(c, [(k, -60), (k + 4, 0)], 12, RED); line(c, [(k - 26, 2), (k + 4, -8), (k + 34, 2)], 10, RED)
        b = 14 * abs(math.sin(t * 5)); ink(c, [(-190, -250), (-120, -200), (0, -210), (70, -290 + b * .3), (110, -360 + b), (160, -350 + b), (176, -290 + b), (150, -160), (60, -60), (-60, -56), (-150, -120)], PAPER, d=(-16, -14), lw=9); ink(c, [(100, -352 + b), (104, -396 + b), (124, -372 + b), (138, -404 + b), (152, -370 + b), (170, -382 + b), (166, -340 + b)], RED, smooth=False, d=None, lw=6); flat(c, [(174, -322 + b), (220, -304 + b), (172, -292 + b)], GOLD); dot(c, 146, -322 + b, 9, INK); line(c, [(-60, -160), (0, -120), (60, -150)], 8, INK, smooth=True)
def y7(c, t, u, d):
    rect(c, 0, 0, W, H, INK); k = since('jew4', 'mainly')
    if k < -.08: day(c, (1560, 220)); rect(c, 0, 850, W, 860, INK); [bush(c, x, 860, 1, INK) for x in (200, 560, 1500, 1790)]; chicken(c, 960, 850, 1.6, t)
    else:
        night(c, 960, 480, 900, .9, .1); slab(c, -20, 760, W + 20, H + 20, RED, d=(0, -14)); ink(c, [(520, 740), (1400, 740), (1300, 810), (620, 810)], PAPER, d=(-14, -8), lw=8); ink(c, [(680, 730), (700, 560), (860, 470), (1060, 480), (1190, 580), (1220, 730)], COAL, d=(-30, -24), lw=9); [(line(c, [(1160, 620), (1330, 520)], 40, PAPER), dot(c, 1340, 510, 34, PAPER)) for _ in (0,)]; line(c, [(380, 560), (380, 900)], 16, PAPER); [line(c, [(350 + 30 * i, 480), (350 + 30 * i, 570)], 9, PAPER) for i in range(3)]; ink(c, [(1520, 480), (1560, 520), (1560, 720), (1520, 720)], PAPER, smooth=False, d=(-6, 0)); line(c, [(1540, 720), (1540, 900)], 20, PAPER); [line(c, [(840 + 90 * i, 420 - 30 * math.sin(t * 3 + i)), (860 + 90 * i, 360), (840 + 90 * i, 300)], 8, PAPER, smooth=True) for i in range(3)]
B3 = [('ROBERTS', COAL, 1), ('RALSTON', COAL, 1), ('HARPENDING', COAL, 1)]
def y8(c, t, u, d):
    """Tiffany goes on the scale."""
    night(c, 960, 480, 1000, .55); q = ease(ramp(t, .5, .85)); g = ease(ramp(t, .1, .4)); hit = max(0, t - .85); tl = lerp(.42, .85, ease(ramp(t, .8, 1.1))) + .12 * math.sin(hit * 11) * math.exp(-hit * 3) * (t > .85)
    scale(c, tl, B3 + [('McCLELLAN', COAL, g), ('TIFFANY', RED, q), ('BUTLER', COAL, g)])
    if since('jew5', 'empty') > -.1 and since('jew5', 'because') < 0: P = 1375; big(c, 'STILL EMPTY', 1400, 440, 100, k=popin('jew5', 'empty'), rot=-.04)
    if since('jew5', 'stones') > -.1: label(c, 'STONES: YES', 960, 120, 60) if since('jew5', 'ground') < -.1 else label(c, 'GROUND: NOBODY ASKED', 960, 120, 60, col=RED)
# ---- 4 the engineer ----
def y9(c, t, u, d):
    rect(c, 0, 0, W, H, INK); [ink(c, [(1060 + 76 * i, 900), (1060 + 76 * i, 330 + 38 * i), (1470, 170 + 74 * i), (1880 - 76 * i, 330 + 38 * i), (1880 - 76 * i, 900)], COAL if i % 2 else INK, smooth=False, d=(-12, -10), lw=7) for i in range(4)]; line(c, [(1400, 900), (1440, 620)], 7, PAPER); line(c, [(1540, 900), (1500, 620)], 7, PAPER)
    halftone(c, 'jan', lambda X, Y: .7 * np.clip(1 - np.hypot(X - 520, Y - 440) / 560, 0, 1), PAPER); bust(c, 'janin', 540, 500, 160, look=.5); chapter(c, t, 4, 'THE ENGINEER')
    if since('eng1', 'henry') > -.1: label(c, 'HENRY JANIN', 540, 860, 64, rot=-.02)
    if since('eng1', 'six') > -.1: big(c, f"{int(600 * ease((since('eng1', 'six') + .1) / .9))} MINES", 1470, 560, 190, k=popin('eng1', 'six'), rot=-.03)
def share(c, x, y, w, rot=0, txt='$10', col=INK, k=1.0):
    with At(c, x, y, k, rot): h = w * .62; sheet(c, 0, 0, w, h); slab(c, -w / 2 + 16, -h / 2 + 16, w / 2 - 16, h / 2 - 16, PAPER, d=None, lw=4); put(c, 'ONE SHARE', 0, -h * .24, w * .075); put(c, txt, 0, h * .16, w * .27, col, font='Anton'); [gem(c, q * w * .36, h * .27, w * .05) for q in (-1, 1)]; line(c, [(-w * .2, h * .33), (w * .2, h * .33)], 4)
def y10(c, t, u, d):
    night(c, 960, 480, 900, .8); r = random.Random(3); [share(c, 960 + r.uniform(-60, 60), 560 - 8 * i, 700, r.uniform(-.06, .06), '$10') for i in range(int(2 + 9 * ease(ramp(t, 0, 1.2))))]; label(c, '1,000 SHARES, CHEAP', 960, 190, 64, rot=-.02)
def y11(c, t, u, d):
    """Rawlins, and then horses."""
    k = since('eng2', 'and')
    if k < -.05: day(c, (380, 230)); rect(c, 0, 800, W, 810, INK); loco(c, lerp(500, 1500, u * 1.2 if u < .8 else 1), 800, 1.05, t, 3); rect(c, 0, 826, W, 832, INK); label(c, 'RAWLINS, WYOMING', 1500, 330, 56, rot=.02)
    else:
        mesa(c, 620, 'day', bushes=False); [bush(c, (x * 260 - t * 230) % 2200 - 100, 960 + 60 * (x % 2), 1.1, INK) for x in range(8)]; o = ['slack', 'rubery', 'harp', 'janin', 'arnold']
        for i, nm in enumerate(o): horse(c, 210 + 370 * i, 890 + 30 * (i % 2), .86, t + i * .37, 1, nm, COAL if i % 2 else INK)
        n = min(4, 1 + int(max(0, since('eng2', 'four') + .3) / .28)); big(c, f'DAY {n}', 960, 300, 170, k=1, rot=-.02) if since('eng2', 'four') > -.3 else None
WY = [(300, 760), (470, 640), (420, 480), (620, 380), (760, 520), (640, 660), (840, 760), (1010, 620), (900, 430), (1090, 300), (1260, 420), (1180, 600), (1330, 740), (1500, 610)]
def y12(c, t, u, d):
    """The way Arnold took them (only a drawing: nobody wrote the route down)."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 2, INK, a=.12) for y in range(0, H, 60)]; [line(c, [(x, 0), (x, H)], 2, INK, a=.12) for x in range(0, W, 60)]; r = random.Random(6)
    for _ in range(26): a, b = r.uniform(60, W - 60), r.uniform(120, 900); line(c, [(a - 30, b + 20), (a, b - 20), (a + 30, b + 20)], 5, INK, a=.55)
    k = ease(clamp((since('eng2', 'arnold') + .3) / 3.4)); e = trace(c, WY, k, 14); label(c, 'RAILROAD', 300, 850, 48); label(c, 'SOMEWHERE', 1560, 520, 48, col=PAPER, paper=INK)
    if since('eng2', 'lost') > -.6: big(c, '?', e[0] + 50, e[1] - 60, 190, col=RED, edge=PAPER, drop=INK, k=popin('eng2', 'lost', lead=.6))
    put(c, 'NOT TO SCALE. NOTHING ABOUT THIS WAS.', 960, 1000 - 80, 34) if 0 else None
def y13(c, t, u, d):
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 2, INK, a=.12) for y in range(0, H, 60)]; [line(c, [(x, 0), (x, H)], 2, INK, a=.12) for x in range(0, W, 60)]; r = random.Random(6)
    for _ in range(26): a, b = r.uniform(60, W - 60), r.uniform(120, 900); line(c, [(a - 30, b + 20), (a, b - 20), (a + 30, b + 20)], 5, INK, a=.3)
    line(c, WY, 8, RED, dash=[4, 18], a=.5); k = ease((since('eng3', 'rode') + .1) / 1.4); trace(c, [WY[-1], (900, 700), WY[0]][::1], k, 22, INK); label(c, 'RAILROAD', 300, 850, 48); label(c, 'THE PLACE', 1560, 520, 48, col=PAPER, paper=INK)
    if since('eng3', 'fortyfive') > -.1: big(c, '45 MILES', 960, 420, 230, col=RED, edge=PAPER, drop=INK, k=popin('eng3', 'fortyfive'), rot=-.03)
def y14(c, t, u, d):
    mesa(c, 640, 'day')
    for i, (nm, x, p) in enumerate((('harp', 300, 0), ('arnold', 640, 1), ('slack', 930, 2), ('janin', 1290, 3), ('rubery', 1640, 4))):
        dig = since('eng4', 'everybody') > -.1; q = .5 + .5 * math.sin(t * 7 + p); kw = dict(armR=(lerp(50, 80, q), 30), armL=(20, 50), lean=.10 + .08 * q) if dig else dict(look=.3 * math.sin(t + p)); hl, hr = who(c, nm, x, 990 + 24 * (i % 2), 600, **kw)
        if dig and nm not in ('arnold', 'slack'): line(c, [(hr[0] - 60, hr[1] - 60), (hr[0] + 80, hr[1] + 150)], 14, INK); flat(c, [(hr[0] + 50, hr[1] + 130), (hr[0] + 116, hr[1] + 116), (hr[0] + 120, hr[1] + 200)], INK)
    label(c, 'COLORADO, JUNE 4, 1872', 520, 180, 56, rot=-.02)
def y15(c, t, u, d):
    k = on('eng4', 'yell', d=.35, lead=.2); rect(c, 0, 0, W, H, PAPER); rays(c, 960, 560, 20, 0, 1500, RED, turn=t * .05, a=1) if k > .3 else halftone(c, 'yl', lambda X, Y: .4 * np.clip(1 - Y / 700, 0, 1), INK)
    who(c, 'rubery', 860, 1180 + 40 * (1 - k), 900, eyes='wide' if k > .2 else 'dot', mouth='o' if k > .2 else 'flat', armR=(lerp(30, 150, k), 10), armL=(lerp(20, 60, k), 60)); 
    if k > .5: gem(c, 1160, 300 + 6 * math.sin(t * 20), 92, 'diamond', .1, shine=.8 + .2 * math.sin(t * 9)); big(c, 'AAAH!', 480, 380, 210, k=popin('eng4', 'yell', lead=.0), rot=-.08)
def cracks(c, sd=2, col=INK, y0=0):
    r = random.Random(sd)
    for i in range(9):
        x, y = r.uniform(0, W), r.uniform(y0, H); p = [(x, y)]
        for _ in range(5): x += r.uniform(60, 170); y += r.uniform(-70, 70); p.append((x, y))
        line(c, p, 7, col)
def y16(c, t, u, d):
    """The ground from above. It sparkles."""
    rect(c, 0, 0, W, H, PAPER); halftone(c, 'grd', lambda X, Y: .22 + .12 * np.sin(X / 210) * np.cos(Y / 160), INK, 17); cracks(c); r = random.Random(12)
    for i in range(34):
        q = out_back((t - .12 - i * .085) / .2, 2); x, y = r.uniform(120, 1800), r.uniform(90, 880); k = 'ruby' if since('eng5', 'rubies') > 0 and i % 2 else ('diamond', 'garnet')[i % 5 == 0]; rr = r.uniform(26, 52); a = r.uniform(0, 3); gem(c, x, y, rr * q, k, a, shine=max(0, math.sin(t * 4 + i)) * .7) if q > .05 else None
def y17(c, t, u, d):
    day(c, (330, 230)); rect(c, 0, 830, W, 838, INK); [bush(c, x, 836, 1.2, INK) for x in (120, 1760, 1660)]; anthill(c, 960, 834, 2.1, side=1, ruby=1); r = random.Random(2)
    for i in range(7): gem(c, 960 + r.uniform(-1, 1) * 420, 800 - r.uniform(0, 60), 22, ('ruby', 'diamond')[i % 2], i)
    star(c, 1240, 540, 60 + 20 * math.sin(t * 7), RED)
def y18(c, t, u, d):
    """Three thousand acres."""
    k = on('eng6', 'stakes', d=1.2); rect(c, 0, 0, W, H, INK); [line(c, [(0, y), (W, y)], 2, PAPER, a=.16) for y in range(0, H, 54)]; [line(c, [(x, 0), (x, H)], 2, PAPER, a=.16) for x in range(0, W, 54)]
    [line(c, [(q, 900), (q + 120, 700), (q + 60, 480), (q + 200, 260), (q + 160, 60)], 4, PAPER, smooth=True, a=.45) for q in range(-100, 1900, 180)]; P = [(420, 170), (1500, 170), (1500, 850), (420, 850), (420, 170)]
    if k > 0: tint(c, P[:4], PAPER, 'hatch', .12, 15); trace(c, P, k, 14, head=k < 1); [ (line(c, [(x, y), (x, y - 90)], 12, PAPER), flat(c, [(x + 4, y - 90), (x + 70, y - 68), (x + 4, y - 46)], RED)) for i, (x, y) in enumerate(P[:4]) if k > i * .27]
    if since('eng6', 'three') > -.1: big(c, '3,000 ACRES', 960, 580, 200, k=popin('eng6', 'three'), rot=-.02)
def y19(c, t, u, d):
    night(c, 1200, 460, 900, .8); bust(c, 'janin', 420, 480, 160, look=.6, mouth='talk' if math.sin(t * 15) > 0 else 'flat', eyes='wide'); big(c, '$1,000,000', 1290, 420, 220, k=popin('eng6', 'million'), rot=-.02) if since('eng6', 'million') > -.1 else None
    if since('eng6', 'every') > -.1: label(c, 'EVERY MONTH', 1290, 580, 84, rot=.02)
    n = int(clamp((since('eng6', 'million')) / 1.6) * 12); [coins(c, 860 + 80 * (i % 12), 860, 1 + (i * 7) % 5, 34) for i in range(n)]
def y20(c, t, u, d):
    night(c, 960, 460, 950, .75); k = on('eng7', 'sold', d=.5); share(c, 960, 480, 900, -.02 + .02 * math.sin(t * 1.4), '$40' if k > .5 else '$10', RED if k > .5 else INK, k=1 + .10 * math.sin(math.pi * k))
    if since('eng7', 'bought') > 0 and k <= .5: label(c, 'BOUGHT', 1500, 200, 60, rot=.06)
    if k > .5: label(c, 'SOLD, AFTER HIS OWN REPORT', 960, 150, 60, rot=-.02)
def y21(c, t, u, d):
    night(c, 700, 420, 850, .8); who(c, 'janin', 700, 1060, 860, look=.2, eyes='dot', mouth='flat', armL=(40, 86), armR=(40, 86)); label(c, 'FOOLED', 1330, 320, 90, rot=-.03)
    if since('eng7', 'profit') > -.2: big(c, '+ $30,000', 1330, 580, 180, k=popin('eng7', 'profit', lead=.2), rot=.02); coins(c, 1150, 850, 7, 50); coins(c, 1290, 850, 10, 50); coins(c, 1430, 850, 5, 50)
def y22(c, t, u, d):
    """How much of it had stones in it."""
    rect(c, 0, 0, W, H, INK); k = since('eng8', 'about'); z = 1 + .03 * u
    with Cam(c, z, 960, 510):
        slab(c, 420, 90, 1500, 890, COAL, d=(-12, -12), lw=8, tone=False)
        n = 55
        [line(c, [(420 + 1080 * i / n, 92), (420 + 1080 * i / n, 888)], 1.6, PAPER, a=.35) for i in range(1, n)]; [line(c, [(422, 90 + 800 * i / n), (1498, 90 + 800 * i / n)], 1.6, PAPER, a=.35) for i in range(1, n)]
        if k > -.1: a, b = 420 + 1080 * 31 / n, 90 + 800 * 24 / n; rect(c, a, b, a + 1080 / n, b + 800 / n, RED); q = 1 + max(0, 1 - (k + .1) * 1.4) * 6; ring(c, a + 10, b + 7, 34 * q + 5 * math.sin(t * 6), 9, RED)
    if since('eng8', 'three') > -.1 and k < -.1: big(c, '3,000 ACRES', 960, 530, 170, k=popin('eng8', 'three'))
    if k > .2: label(c, '1 ACRE', 1260, 360, 70, col=RED)
# ---- 5 the man on the train ----
def y23(c, t, u, d):
    rect(c, 0, 0, W, H, INK); halftone(c, 'crt', lambda X, Y: .5 * np.clip((Y - 200) / 900, 0, 1), PAPER); r = random.Random(7)
    for i in range(24): v = r.uniform(.25, .5); y = ((t * v + r.random()) % 1.3 - .2) * 1300; share(c, 150 + (i % 6) * 330 + r.uniform(-40, 40), y, 330, r.uniform(-.4, .4) + .1 * math.sin(t * 2 + i), '$100', RED)
    chapter(c, t, 5, 'THE MAN ON THE TRAIN')
    if since('trn1', 'hundred') > -.1: big(c, '100,000 SHARES', 960, 560, 230, k=popin('trn1', 'hundred'), rot=-.02)
def y24(c, t, u, d):
    """A house in Kentucky."""
    night(c, 1000, 430, 900, .7); moon(c, 300, 200, 70); floor(c, 880); slab(c, 640, 330, 1420, 880, RED, d=(-18, -14), lw=9); ink(c, [(590, 330), (700, 210), (1360, 210), (1470, 330)], COAL, smooth=False, d=(-10, -10), lw=8); bricks(c, 660, 350, 1400, 860, INK, 3, .16); [slab(c, 700 + 180 * i, 390, 800 + 180 * i, 540, PAPER, d=(-8, -8), lw=6) for i in range(4)]; [slab(c, 700 + 180 * i, 630, 800 + 180 * i, 790, PAPER, d=(-8, -8), lw=6) for i in (0, 3)]; slab(c, 920, 620, 1130, 880, INK, d=(-10, -9), lw=7)
    who(c, 'arnold', 400, 1010, 680, look=.6, armR=(60, 30)); 
    if since('trn2', 'five') > -.1 and since('trn2', 'gone') < 0: big(c, '$550,000', 960, 600, 260, k=popin('trn2', 'five'), rot=-.03)
    if since('trn2', 'wifes') > -.3:
        with At(c, 1560, 640, popin('trn2', 'wifes', lead=.3), .06): sheet(c, 0, 0, 380, 300); put(c, 'OWNER', 0, -84, 44); line(c, [(-150, -56), (150, -56)], 4); put(c, 'MARY', 0, 30, 90, font='Anton'); put(c, 'ARNOLD', 0, 112, 70, font='Anton')
def y25(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c, 80, 420); halftone(c, 'trk', lambda X, Y: .5 * np.clip((Y - 330) / 360, 0, 1) * (Y < 700), PAPER); ink(c, [(-60, 700), (260, 560), (600, 640), (1000, 520), (1400, 630), (1700, 560), (W + 60, 660), (W + 60, H), (-60, H)], INK, smooth=False, d=(-8, -10)); rect(c, 0, 850, W, 858, PAPER); loco(c, lerp(900, 1500, u), 850, 1.15, t * 1.4, 3); rect(c, 0, 874, W, 878, PAPER); label(c, 'OCTOBER 6, 1872', 420, 170, 60, rot=-.02)
def y26(c, t, u, d):
    """The carriage: one man writes, the others hold their hats."""
    j = 3 * math.sin(t * 17)
    with Cam(c, 1.0, 960, 540, dy=j):
        rect(c, 0, -20, W, H + 20, INK); [(slab(c, 90 + 470 * i, 150, 470 + 470 * i, 480, PAPER if 0 else COAL, d=(-10, -10), lw=8), [line(c, [(110 + 470 * i + q, 470), (110 + 470 * i + q + 60, 420)], 5, PAPER, a=.5) for q in range(int(-t * 420) % 90, 330, 90)]) for i in range(4)]; halftone(c, 'car', lambda X, Y: .55 * np.clip(1 - np.hypot(X - 450, Y - 480) / 560, 0, 1), PAPER)
        for i, (nm, x) in enumerate((('wilson', 1130), ('slack', 1450), ('berry', 1740))): who(c, nm, x, 1240, 850, look=-.9 if math.sin(t * 1.5 + i * 2) > .2 else .4, beard=True, armR=(22, -62), armL=(22, -62), hat='fedora', eyes='slit', shadow=True); bag(c, x, 930, .5)
        who(c, 'emmons', 420, 1250, 920, look=.9 if since('trn3', 'then') < 0 else .2, armL=(20, -60), armR=(20, -70)); slab(c, 340, 790, 560, 930, PAPER, d=(-8, -7), lw=6); line(c, [(540 + 14 * math.sin(t * 15) * (since('trn3', 'then') > 0), 800), (600, 720)], 12, RED); label(c, 'SAMUEL EMMONS', 420, 110, 52)
def y27(c, t, u, d):
    """His diary."""
    rect(c, 0, 0, W, H, COAL); slab(c, 260, 90, 1660, 900, PAPER, d=(-14, -12), lw=9); line(c, [(960, 92), (960, 898)], 6); [line(c, [(300, 230 + 74 * i), (920, 230 + 74 * i)], 2, INK, a=.3) for i in range(9)]; [line(c, [(1000, 230 + 74 * i), (1620, 230 + 74 * i)], 2, INK, a=.3) for i in range(9)]
    W_ = L['s1'].words; put(c, 'OCTOBER 6', 330, 190, 50, RED, 'l'); rows = [('"Suspicious looking', 0, 2), ('characters on the', 2, 5), ('train are returning', 5, 8), ('diamond hunters."', 8, 10)]
    for i, (s, a, b) in enumerate(rows):
        t0, t1 = W_[a][1], W_[b - 1][2]; k = clamp((NOW[0] - t0 + .05) / (t1 - t0)); w = width(s, 56, 'Special Elite'); c.save(); c.rectangle(320, 200, w * k + 14, 640); c.clip(); put(c, s, 330, 298 + 148 * i, 56, INK, 'l'); c.restore(); (line(c, [(330 + w * k, 290 + 148 * i), (330 + w * k + 70, 200 + 148 * i)], 14, RED) if 0 < k < 1 else None)
    for i in range(3): x = 1130 + 170 * i; head(c, x, 470, 66, hat='fedora', look=-.5, beard=True); ink(c, [(x - 90, 640), (x - 70, 560), (x + 70, 560), (x + 90, 640)], INK, smooth=False, d=(-8, -7), lw=5)
def theodolite(c, x, y, s=1.0):
    with At(c, x, y, s): [line(c, [(0, -330), (q, 0)], 20, INK) for q in (-120, 0, 120)]; [line(c, [(0, -330), (q, 0)], 9, PAPER) for q in (-120, 0, 120)]; slab(c, -50, -380, 50, -330, COAL, d=(-7, -6)); slab(c, -130, -450, 130, -390, GOLD if 0 else RED, d=(-10, -9), lw=7); slab(c, 130, -462, 160, -378, PAPER, d=None, lw=6)
def y28(c, t, u, d):
    mesa(c, 720, 'day'); who(c, 'king', 700, 1010, 760, look=.6, armR=(70, 20)); theodolite(c, 1130, 990, 1.25); label(c, 'CLARENCE KING', 480, 180, 70, rot=-.02) if since('trn4', 'clarence') > -.1 else None
STRIP = [(330, 340), (900, 300), (912, 420), (342, 462)]
def y29(c, t, u, d):
    """The strip he has measured."""
    usa(c); k = ease((since('trn4', 'strip') + .3) / 1.2); p = [(250, 395), (930, 365)]; c.save(); c.new_path(); poly(c, USA); c.clip(); e = lerp(200, 960, k); flat(c, [(200, 440), (e, 440 - 40 * k), (e, 510 - 40 * k), (200, 510)], RED) if k > 0 else None; [line(c, [(210 + 50 * i, 440 - 40 * k * (10 + 50 * i) / (e - 200)), (210 + 50 * i, 468 - 40 * k * (10 + 50 * i) / (e - 200))], 3, INK) for i in range(int((e - 200) // 50))]; c.restore()
    if since('trn4', 'hundred') > -.1: label(c, '100 MILES WIDE', 600, 610, 56)
    if since('trn4', 'five') < .9 and since('trn4', 'strip') < 0: big(c, '5 YEARS', 960, 500, 200, k=popin('trn4', 'five'))
def y30(c, t, u, d):
    k = ease(u); z = lerp(1, 2.5, k)
    with Cam(c, z, 700, 440, dx=lerp(0, 260, k), dy=lerp(0, 60, k)):
        usa(c); c.save(); c.new_path(); poly(c, USA); c.clip(); flat(c, [(200, 440), (960, 400), (960, 470), (200, 510)], RED); [line(c, [(210 + 50 * i, 440 - 2.63 * i), (210 + 50 * i, 468 - 2.63 * i)], 3, INK) for i in range(15)]; c.restore(); gem(c, 712, 446, 24 * popin('trn5', 'in', lead=.3), 'diamond', .1, shine=.8)
def y31(c, t, u, d):
    rect(c, 0, 0, W, H, INK); halftone(c, 'awk', lambda X, Y: .75 * np.clip(1 - np.hypot(X - 620, Y - 460) / 640, 0, 1), PAPER); bust(c, 'king', 560, 480, 180, look=.5, eyes='wide')
    with At(c, 1360, 470, 1, .04): sheet(c, 0, 0, 700, 720); put(c, 'REPORT', 0, -270, 70); rect(c, -300, -240, 300, -232, INK); [ (put(c, s, -290, -160 + 88 * i, 50, INK, 'l'), put(c, v, 290, -160 + 88 * i, 50, RED if v == '0' else INK, 'r')) for i, (s, v) in enumerate((('MOUNTAINS', 'YES'), ('RIVERS', 'YES'), ('COAL', 'YES'), ('SAND', 'YES'), ('DIAMONDS', '0')))]; ring(c, 266, 176, 54 + 4 * math.sin(t * 7), 9, RED) if since('trn5', 'any') > -.1 else None
def y32(c, t, u, d):
    """Two questions."""
    k = ease((since('trn6', 'king') + .1) / .3); x0 = lerp(W + 100, 1000, k); rect(c, 0, 0, W, H, INK); halftone(c, 'q2', lambda X, Y: .5 * np.clip(1 - np.hypot(X - 480, Y - 400) / 700, 0, 1), PAPER)
    for i, nm in enumerate(('ralston', 'harp', 'tiff', 'janin', 'gen1')): who(c, nm, 170 + 330 * i if k <= 0 else lerp(170 + 330 * i, 110 + 190 * i, k), 1130 + 20 * (i % 2), 700, look=.1 * i, mouth='talk' if math.sin(t * 13 + i * 2) > 0 else 'flat')
    if since('trn6', 'how') > -.15: big(c, 'HOW MUCH?', lerp(960, 490, k), 290, lerp(250, 160, k), k=popin('trn6', 'how', lead=.15), rot=-.03)
    if k > 0: flat(c, [(x0 + 60, 0), (W + 100, 0), (W + 100, H), (x0 - 20, H)], RED); line(c, [(x0 + 60, 0), (x0 - 20, H)], 14, PAPER); c.save(); c.rectangle(x0, 0, W, H); c.clip(); bust(c, 'king', 1480 + (x0 - 1000), 600, 160, look=-.3); c.restore(); big(c, 'HOW DID I MISS IT?', 1462, 220, 100, k=popin('trn6', 'how', n=2, lead=.1), rot=-.02) if since('trn6', 'how', 2) > -.1 else None
def y33(c, t, u, d):
    """Crossing out the places it cannot be."""
    rect(c, 0, 0, W, H, PAPER); [line(c, [(0, y), (W, y)], 2, INK, a=.12) for y in range(0, H, 60)]; [line(c, [(x, 0), (x, H)], 2, INK, a=.12) for x in range(0, W, 60)]
    [line(c, [(q, 960), (q + 160, 760), (q + 60, 520), (q + 240, 260), (q + 150, 0)], 4, INK, smooth=True, a=.35) for q in range(-200, 1900, 210)]; P = [(360, 300), (640, 640), (900, 260), (1500, 280), (420, 760), (1580, 700), (1240, 760)]; a = (since('trn7', 'king') + .2) / 2.0
    for i, (x, y) in enumerate(P):
        r = random.Random(i); peak(c, x, y + 50, .26, INK)
        if a > i / 7: line(c, [(x - 80, y - 60), (x + 80, y + 60)], 16, RED); line(c, [(x + 80, y - 60), (x - 80, y + 60)], 16, RED)
    peak(c, 1130, 540, .36, INK)
    if since('trn7', 'only') > -.1: k = popin('trn7', 'only'); ring(c, 1130, 500, 170 * k + 5 * math.sin(t * 5), 16, RED); label(c, 'ONLY ONE PLACE', 1130, 180, 62, col=RED)
def y34(c, t, u, d):
    """Out from Fort Bridger, into the cold."""
    mesa(c, 660, 'night', bushes=False)
    for i, nm in enumerate(('wilson', 'emmons', 'king')): horse(c, 420 + 520 * i, 900 + 20 * (i % 2), 1.05, t * .8 + i * .5, 1, nm, COAL, low=True)
    r = random.Random(3)
    for i in range(130): v = r.uniform(.5, 1.1); x = (r.uniform(0, 2100) - t * 620 * v) % 2100 - 90; y = (r.uniform(0, 1100) + t * 210 * v) % 1100; line(c, [(x, y), (x + 26 * v, y - 9 * v)], 5 * v, PAPER)
    label(c, 'LATE OCTOBER', 420, 170, 60, rot=-.02) if since('trn8', 'hundred') < -.1 else big(c, '150 MILES', 960, 300, 190, k=popin('trn8', 'hundred'), rot=-.02)
def y35(c, t, u, d):
    """Legs in the creek."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 300, 1000, core=0, top=.45); rect(c, 0, 700, W, H, COAL); k = ease(ramp(t, .5, 1.8))
    for i, x in enumerate((420, 700, 1180, 1480)):
        sw = 16 * math.sin(t * 5 + i * 1.6) * (1 - k * .4); ink(c, [(x - 74, -40), (x + 74, -40), (x + 40 + sw, 330), (x + 34 + sw, 640), (x + 66 + sw, 800), (x - 44 + sw, 800), (x - 34 + sw, 640), (x - 42 + sw, 330)], COAL, smooth=False, d=(-18, 0), lw=9)
        if k > 0: r = random.Random(i); [flat(c, [(x - 60 + 22 * q + sw, 560 + 14 * (q % 2)), (x - 36 + 22 * q + sw, 560 + 14 * (q % 2)), (x - 48 + 22 * q + sw, 560 + (90 + r.uniform(0, 110)) * k)], PAPER) for q in range(6)]; [disc(c, x + r.uniform(-60, 60) + sw, 560 + r.uniform(-30, 60), r.uniform(12, 26) * k, PAPER, lw=4) for q in range(6)]
    rect(c, 0, 760, W, H, INK); [line(c, [(x + ((t * 120 + j * 90) % 260) - 130 + 40 * q, 780 + 60 * j + 9 * math.sin(q * 1.6 + t * 5)) for q in range(5)], 7, PAPER, smooth=True) for j in range(5) for x in range(-60, W + 100, 260)]
s = S0
SHOTS_b = [(s('jew1') - .4, y1), (A('jew1', 'to', 2) - .1, y2), (s('jew2') - .1, y3a), (A('jew2', 'general') - .4, y3), (s('t1') - .08, y4), (s('jew3') - .1, y5), (s('jew4') - .1, y6), (A('jew4', 'they') - .1, y7), (s('jew5') - .1, y8),
 (s('eng1') - .4, y9), (A('eng1', 'he') - .08, y10), (s('eng2') - .1, y11), (A('eng2', 'arnold') - .1, y12), (s('eng3') - .1, y13), (s('eng4') - .1, y14), (A('eng4', 'and') - .1, y15), (s('eng5') - .1, y16), (A('eng5', 'even') - .1, y17), (s('eng6') - .1, y18), (A('eng6', 'a') - .1, y19), (s('eng7') - .1, y20), (A('eng7', 'as') - .1, y21), (s('eng8') - .1, y22),
 (s('trn1') - .4, y23), (s('trn2') - .1, y24), (s('trn3') - .1, y25), (A('trn3', 'he') - .1, y26), (s('s1') - .08, y27), (s('trn4') - .1, y28), (A('trn4', 'for', 2) - .1, y29), (s('trn5') - .1, y30), (A('trn5', 'which') - .1, y31), (s('trn6') - .1, y32), (s('trn7') - .1, y33), (s('trn8') - .1, y34), (A('trn8', 'when') - .1, y35)]
TURNS_b = dict(y1='ink', y3a='left', y6='up', y8='up', y9='ink', y11='left', y14='left', y18='down', y20='up', y22='left', y23='ink', y25='left', y28='left', y30='left', y33='up', y34='ink')
