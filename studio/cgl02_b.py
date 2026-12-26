"""CL02, middle part: the raincoats, the heads, the night."""
from cgl02_base import *
from cgl02_a import roofs_, section, tier, chips, bigcell, sea_front, CREW
def block(c, t, top=True):
    """The building cut open: three floors of cells, the top of the block, the roof."""
    rect(c, 0, 0, W, H, INK); slab(c, 100, 90, 1820, 124, COAL, d=(0, -10), lw=7); slab(c, 100, 124, 130, 900, COAL, d=(-8, 0), lw=6); slab(c, 1790, 124, 1820, 900, COAL, d=(-8, 0), lw=6)
    for j in range(3):
        for i in range(8):
            x, y = 420 + 136 * i, 400 + 164 * j; slab(c, x, y, x + 126, y + 154, COAL, d=(-5, -5), lw=5); bars(c, x + 4, y, x + 122, y + 154, 5, 5, cross=()) if (i, j) != (3, 2) else rect(c, x + 6, y + 6, x + 120, y + 150, PAPER)
    slab(c, 406, 372, 1520, 398, PAPER, d=(0, -8), lw=6); slab(c, 100, 900, 1820, 916, PAPER, d=None)
def d1(c, t, u, d):
    block(c, t); k = on('coat1', 'through', d=2.6); trace(c, [(890, 830), (890, 770), (964, 770), (964, 330)], k, 14); chapter(c, t, 3, 'FIFTY RAINCOATS')
    saylabel(c, 'coat1', 'top', 'TOP OF THE CELLS', 1310, 290, 54, rot=-.02); 
    if since('coat1', 'over') > -.1: [who(c, 'officer', 250 + 40 * math.sin(t), 900, 330, look=1)]
def d2(c, t, u, d):
    """The factory."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 520, 900, top=.8); slab(c, -20, 800, W + 20, 850, COAL, d=(0, -12), lw=8); line(c, [(60, 130), (W - 60, 110)], 7, PAPER); [raincoat(c, 200 + 210 * i, 122, .86, .05 * math.sin(t * 2 + i), (COAL, RED, COAL)[i % 3]) for i in (0, 1, 2, 5, 6, 7)]
    for i, w in enumerate(('morris', 'john', 'clar_')): who(c, w, 640 + 330 * i, 1150, 740, look=(.4, 0, -.4)[i], armL=(30, 70 + 14 * math.sin(t * 7 + i)), armR=(30, 70 + 14 * math.sin(t * 6 + i * 2)), eyes='dot')
    ink(c, [(300, 800), (380, 752), (900, 738), (1400, 748), (1620, 800)], COAL, d=(-10, -14), lw=8); [line(c, [(480 + 160 * i, 748), (470 + 164 * i, 800)], 5, PAPER, dash=[12, 10]) for i in range(7)]; rect(c, 0, 850, W, H, INK); label(c, 'THE FACTORY', 960, 890, 60, col=PAPER, paper=RED)
def d3(c, t, u, d):
    """One hook after the other goes empty."""
    night(c, 960, 380, 1050, .6); n = clamp((since('coat2', 'disappear') + .5) / 3.2) * 53
    for j in range(2): line(c, [(60, 100 + 390 * j), (W - 60, 100 + 390 * j)], 7, PAPER)
    for i in range(16):
        x, y = 170 + 226 * (i % 8), 100 + 390 * (i // 8); g = clamp(n / 53 * 17 - (i * 7 % 16)); 
        if g < 1: raincoat(c, x, y - 900 * g * g, .72, .3 * g, RED if i % 5 == 2 else COAL)
        line(c, [(x, y - 4), (x, y + 24), (x + 12, y + 32)], 7, PAPER)
    if n > 1: big(c, str(int(n)) if n < 51 else '50 +', 960, 860, 210)
def d4(c, t, u, d):
    """Vests, and the raft from above with its measure."""
    night(c, 1150, 460, 900, .6); s = since('coat3', 'raft')
    for i in range(3): vest(c, 200, 190 + 280 * i, .60, .05 * math.sin(t * 2 + i), (COAL, RED, PAPER)[i])
    if s > -.2:
        k = ease((s + .2) / .4); x0, x1, y0, y1 = 560, 560 + 1120 * k, 230, 710
        c.save(); ink(c, [(x0, y0 + 60), (x0 + 60, y0), (x1 - 60, y0), (x1, y0 + 60), (x1, y1 - 60), (x1 - 60, y1), (x0 + 60, y1), (x0, y1 - 60)], COAL, d=(-16, -16), lw=10); ink(c, [(x0 + 96, y0 + 96), (x1 - 96, y0 + 96), (x1 - 96, y1 - 96), (x0 + 96, y1 - 96)], INK, smooth=False, d=None, lw=6) if k > .5 else None; c.restore()
        r = 0; [line(c, [(x0 + 110 + 150 * i, y0 + 8), (x0 + 110 + 150 * i, y0 + 88)], 5, PAPER, dash=[12, 10]) or line(c, [(x0 + 110 + 150 * i, y1 - 88), (x0 + 110 + 150 * i, y1 - 8)], 5, PAPER, dash=[12, 10]) for i in range(int(7 * k))]
    if since('coat3', 'feet') > -.4: line(c, [(1760, 230), (1760, 710)], 9, RED); [line(c, [(1735, y), (1785, y)], 9, RED) for y in (230, 710)]; label(c, '6 FT', 1760, 470, 60)
    if since('coat3', 'fourteen') > -.1: line(c, [(560, 790), (1680, 790)], 9, RED); [line(c, [(x, 765), (x, 815)], 9, RED) for x in (560, 1680)]; label(c, '14 FT', 1120, 790, 60)
def concertina(c, x, y, s, q):
    with At(c, x, y, s):
        h = lerp(60, 190, q); n = 7; [ink(c, [(-90 + (14 if i % 2 else 0), lerp(-h, h, i / n)), (90 - (14 if i % 2 else 0), lerp(-h, h, i / n)), (90 - (0 if i % 2 else 14), lerp(-h, h, (i + 1) / n)), (-90 + (0 if i % 2 else 14), lerp(-h, h, (i + 1) / n))], PAPER if i % 2 else COAL, smooth=False, d=None, lw=5, rim=True) for i in range(n)]
        for k in (-1, 1): ink(c, [(math.cos(a) * 118, k * (h + 26) + math.sin(a) * 34) for a in [i * math.pi / 3 for i in range(6)]], RED, smooth=False, d=(-8, -6), lw=7)
def d5(c, t, u, d):
    """A small instrument with a new job."""
    night(c, 900, 520, 1000, .7); q = .5 + .5 * math.cos(t * 2 * math.pi / .8); k = ease(t / max(.1, d - .4)); concertina(c, 480, 470, 1.25, q); hand(c, 480, 470 - 1.25 * (lerp(60, 190, q) + 40), .8, rot=math.pi, pose='flat', sleeve=COAL)
    line(c, [(590, 690), (760, 780), (900, 740)], 40, INK, smooth=True); line(c, [(590, 690), (760, 780), (900, 740)], 26, RED, smooth=True)
    raft(c, 1310, 790, 1.45, 0, men=0, puff=.35 + .75 * k, row=False); [line(c, [(1500 + 60 * i, 560 - 30 * q), (1520 + 60 * i, 500 - 40 * q)], 8, PAPER) for i in range(3)] if q < .4 else None
def d6(c, t, u, d):
    night(c, 960, 430, 950, .7); accordion(c, 480, 400, .95, .55); concertina(c, 1440, 400, 1.0, .5); [tag(c, x, 520, n, .7, .06) for x, n in ((640, 1), (1560, 2))]; k = ramp(since('coat3', 'two'), -.05, .12); stamp(c, 'CRIMES AGAINST MUSIC', 960, 790, 130, rot=-.03, k=k)
def d7(c, t, u, d):
    """Two tests, forty-one years apart."""
    s = since('coat4', '2003'); 
    def L_():
        rect(c, 0, 0, W, H, PAPER); halftone(c, 'daytop', lambda X, Y: .42 * np.clip(1 - Y / 480, 0, 1), INK); g = since('coat4', 'hardly'); y = 560 + (56 * ease((g + .1) / 1.2)); who(c, 'agent', 470, y + 400, 640, armL=(30, 100), armR=(30, 100), shadow=False, eyes='dot', mouth='frown' if g > 0 else 'flat'); ink(c, [(300, y + 60), (640, y + 60), (660, y + 110), (280, y + 110)], COAL, d=(-9, -9), lw=7); sea(c, 690, t, PAPER); label(c, '1962: NO', 470, 160, 90)
    def R_():
        rect(c, 0, 0, W, H, INK); slab(c, 1040, 130, 1840, 760, COAL, d=(-16, -14), lw=10); [line(c, [(1440, 130), (1440 + q, -10)], 9, PAPER) for q in (-130, 150)]
        with Clip(c, box4(1080, 170, 1720, 720)): rect(c, 1080, 170, 1720, 720, PAPER); bridge(c, 1400, 540, .34); raft(c, lerp(1200, 1560, clamp(s / 3)), 590, .62, t, men=3); sea_part(c, 1080, 1720, 590, 720, t)
        line(c, box4(1080, 170, 1720, 720) + [(1080, 170)], 8, PAPER); [disc(c, 1782, 260 + 120 * i, 26, RED, lw=6) for i in range(2)]; label(c, '2003: YES', 1440, 840, 90)
    panel(c, [(30, 30), (950, 30), (910, H - 30), (30, H - 30)], L_)
    if s > -.25: k = ease((s + .25) / .3); c.save(); c.translate(W * (1 - k), 0); panel(c, [(970, 30), (W - 30, 30), (W - 30, H - 30), (930, H - 30)], R_); c.restore()
    else: panel(c, [(970, 30), (W - 30, 30), (W - 30, H - 30), (930, H - 30)], lambda: (rect(c, 0, 0, W, H, INK), big(c, '?', 1430, 640, 480)))
    saylabel(c, 'coat4', 'maybe', 'MAYBE', 960, 480, 130, rot=-.06, col=PAPER, paper=RED)
def sea_part(c, x0, x1, y0, y1, t): rect(c, x0, y0, x1, y1, PAPER); [wavy(c, y0 + 8 + 26 * j, t + j, INK, 5, 5, x0, x1) for j in range(int((y1 - y0) / 26))]
def d8(c, t, u, d):
    """Three recipes for one head."""
    night(c, 1380, 440, 800, .8); fake(c, 1400, 420, 250, .03 * math.sin(t), eyes='shut')
    for i, (w, a, b) in enumerate((('fbi', 'THE FBI', 'PLASTER'), ('radio', 'THE RADIO', 'SOAP + PAPER'), ('historian', 'A HISTORIAN', 'CEMENT POWDER + TOILET PAPER'))):
        k = popin('coat5', w)
        if k:
            with At(c, 540, 190 + 260 * i, 1, (-.03, .02, -.015)[i]): sheet(c, 0, 0, 860, 220); put(c, a, -400, -36, 60, RED, 'l', 'Anton'); put(c, b, -400, 52, 72 if i < 2 else 50, INK, 'l')
        else:
            with At(c, 540, 190 + 260 * i, 1, (-.03, .02, -.015)[i]): slab(c, -430, -110, 430, 110, COAL, d=(-8, -8), lw=6); put(c, '?', 0, 50, 130, PAPER, font='Anton')
def d9(c, t, u, d):
    """The barber, and what falls down. The channel's magnifier looks at one hair."""
    rect(c, 0, 0, W, H, INK); [slab(c, x, 0, x + 60, H, PAPER if i % 2 else RED, d=None, lw=2) for i, x in enumerate(range(-20, 180, 60))]; pool(c, 860, 400, 760, top=.8); who(c, 'morris', 760, 1180, 960, eyes='shut'); ink(c, [(560, 480), (960, 480), (1080, 960), (1060, 1120), (460, 1120), (440, 960)], PAPER, d=(-24, -10), lw=9)
    q = .16 * math.sin(t * 16)
    with At(c, 1050, 226, 1.0, -.10): [(line(c, [(0, 0), (-190, s * (30 + 150 * abs(q)))], 20, INK), line(c, [(0, 0), (-190, s * (30 + 150 * abs(q)))], 11, PAPER), line(c, [(0, 0), (120, -s * 50)], 12, PAPER), ring(c, 160, -s * 66, 40, 13, RED)) for s in (-1, 1)]
    r = random.Random(3); [line(c, [(x := r.uniform(560, 1000), y := (r.uniform(0, 700) + 330 * t) % 760 + 230), (x + r.uniform(-20, 20), y + 26)], 6, INK) for _ in range(26)]
    magnifier(c, 1560, 440, 230, lambda: (rect(c, 1280, 140, 1880, 740, PAPER), [line(c, [(1410 + 50 * i, 260 + 20 * (i % 3)), (1440 + 46 * i, 440), (1390 + 56 * i, 630)], 12, INK, smooth=True) for i in range(6)]))
def d10(c, t, u, d):
    """Every hour, a lamp."""
    rect(c, 0, 0, W, H, INK)
    for i in range(3): x = 40 + 630 * i; cell(c, x, 880, 580, 700, who=True); bars(c, x, 180, x + 580, 880, 7, 13)
    rect(c, 0, 880, W, 890, PAPER); x = lerp(-260, 1500, u); beam(c, x + 230, 560, .42, .30, 520, PAPER, .85); who(c, 'officer', x, 1010, 820, look=1, walk=.7 * math.sin(t * 7), armR=(64, 30)); saylabel(c, 'coat6', 'hour', 'EVERY HOUR', 960, 110, 64)
def d11(c, t, u, d):
    """What he looks for."""
    rect(c, 0, 0, W, H, INK); dot(c, 760, 430, 420, PAPER); c.save(); c.new_path(); c.arc(760, 430, 420, 0, 7); c.clip(); ink(c, [(240, 640), (400, 420), (900, 400), (1150, 520), (1200, 900), (240, 900)], PAPER, d=(-16, -16), lw=9); fake(c, 750, 400, 220, -.5); c.restore()
    k = popin('coat6', 'pillow', lead=.2)
    if k:
        with At(c, 1520, 400, k, .02): sheet(c, 0, 0, 520, 560); put(c, 'LOOK FOR:', 0, -190, 56); [put(c, s, -200, -80 + 100 * i, 66, INK, 'l', 'Anton') for i, s in enumerate(('1 HEAD', '1 PILLOW'))]; [line(c, [(110, -104 + 100 * i), (136, -78 + 100 * i), (200, -150 + 100 * i)], 14, RED) for i in range(2)]; put(c, 'DO NOT WAKE', 0, 190, 48, RED)
# ---- 4 the man who stayed ----
def e1(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); o = since('night1', 'out'); lit = 1 - ease((o + .5) / .8); island(c, 960, 690, 1.0, t, lit=lit * 1.01 - .01); sea(c, 690, t); chapter(c, t, 4, 'THE MAN WHO STAYED'); saylabel(c, 'night1', 'monday', 'MONDAY, JUNE 11', 1560, 400, 58) if t > 0 else None
    if since('night1', 'half') > -.1: chip(c, '9:30 P.M.', 1590, 250, 92, k=popin('night1', 'half'))
def e2(c, t, u, d):
    night(c, 960, 420, 1000, .6); g = since('night2', 'heads') + .45
    for i in range(3):
        x = 330 + 630 * i; slab(c, x - 280, 120, x + 280, 860, COAL, d=(-10, -10), lw=7); k = ease((since('night2', 'come') + .25 - .12 * i) / .35)
        grille(c, x + 60, 310, 200, open_=1); (grille(c, x + 60 - 40 * k, 310 + 470 * k * k, 200, card=True, rot=.5 * k) if k < 1 else None); cot(c, x - 6, 850, .55, False)
        if g > .14 * i: q = clamp((g - .14 * i) / .3); fake(c, x - 165, lerp(200, 632, ease(q)), 46, -1.15)
def e3(c, t, u, d):
    """The fourth cell."""
    rect(c, 0, 0, W, H, INK); slab(c, 380, 80, 1540, 860, COAL, d=(-14, -12), lw=8); pool(c, 960, 460, 520, top=.8); j = 9 * math.sin(t * 26); grille(c, 1230 + j * .3, 560, 300); k = math.sin(t * 13); hl, hr = who(c, 'west', 900, 1030, 860, look=1, lean=.14 + .02 * k, armL=(10, 20), armR=(66 + 4 * k, 22), eyes='slit', mouth='frown', walk=.5); chips(c, 1110, 640, t, 5); line(c, [(1090 + j, 560), (1060 + j, 520)], 8, RED); label(c, 'ALLEN WEST', 640, 170, 60, rot=-.02); rect(c, 0, 868, W, 876, PAPER)
def e4(c, t, u, d):
    """Stuck; and above him three shapes that go."""
    section(c, t); who(c, 'west', 860, 880, 560, look=1, lean=.10, armR=(70, 14), armL=(60, 30), eyes='slit', mouth='frown'); k = since('night3', 'and') + .1; up = 260 * max(0, k)
    for i in range(3): yy = 900 + 330 * i - up - (90 * t if False else 0); (shade(c, 1560, yy, 300, armL=(150, 20), armR=(140, 30)) if yy < 1500 else None) if k > -9 else None
    rect(c, 0, 878, W, H, INK); rect(c, 0, 868, W, 878, PAPER); saybig(c, 'night3', 'hard', 'STUCK', 560, 330, 200, rot=-.05)
def e5(c, t, u, d):
    """The next morning, with the FBI."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 460, 900, top=.85); line(c, [(960, 0), (960, 130)], 6, PAPER); ink(c, [(860, 200), (920, 130), (1000, 130), (1060, 200)], RED, smooth=False, d=(-10, -6)); who(c, 'west', 580, 1080, 820, look=.7, mouth='talk' if int(t * 6) % 2 else 'flat', armR=(40, 60), armL=(14, 10)); who(c, 'agent', 1360, 1080, 840, look=-.7, armL=(40, 80)); slab(c, 420, 760, 1500, 810, COAL, d=(0, -12), lw=8); rect(c, 0, 812, W, H, INK); label(c, 'WHAT WEST TOLD THE FBI', 960, 870, 60); box(c, 1120, 742, 230, 34, PAPER, 0, d=None, lw=6)
def e6(c, t, u, d):
    night(c, 960, 460, 950, .7)
    with At(c, 960, 455, 1, -.015):
        sheet(c, 0, 0, 1080, 800); put(c, 'STATEMENT', 0, -290, 120, RED, font='Anton'); rect(c, -480, -262, 480, -254, INK)
        for i, w in enumerate(('spoons', 'coats', 'raft', 'plan', 'ends')):
            y = -166 + 106 * i; g = since('night4', w); put(c, ('THE SPOONS', 'THE COATS', 'THE RAFT', 'THE PLAN', 'THE END')[i], -440, y, 74, INK, 'l') if g > -.1 else None
            if g > 0 and i < 4: line(c, [(320, y - 30), (350, y), (430, y - 80)], 18, RED)
            if g > 0 and i == 4: put(c, '?', 380, y + 34, 110, RED, font='Anton')
def e7(c, t, u, d):
    """Up the pipes, and out. Bang."""
    rect(c, 0, 0, W, H, INK); stars(c, 60, 330); g = since('night5', 'push'); k = clamp((g - .1) / .25)
    slab(c, -20, 470, 820, 520, COAL, d=(0, -12), lw=8); slab(c, 1100, 470, W + 20, 520, COAL, d=(0, -12), lw=8); [slab(c, x, 520, x + w, H, PAPER if x == 860 else COAL, d=(-9, 0), lw=6) for x, w in ((860, 40), (1010, 60))]; slab(c, 800, 380, 830, 520, COAL, d=(-7, 0), lw=6); slab(c, 1090, 380, 1120, 520, COAL, d=(-7, 0), lw=6)
    y = lerp(1010, 700, ease(clamp(t / 1.6))); [shade(c, 960, y + 260 * i + 120, 420, armL=(165, 6), armR=(165, 6)) for i in (2, 1, 0)]
    a = 0 if g < .1 else 1; bg = since('night5', 'bang'); hx, hy, hr = (960, 372, .02 * math.sin(t * 30)) if not a else (960 + 520 * (g - .1), 372 - 1500 * (g - .1), 5 * (g - .1)) if bg < -.6 else (1500, 440 - 1700 * min(0, bg) ** 2, .35 + 6 * min(0, bg))
    with At(c, hx, hy, 1, hr): ink(c, [(-190, 14), (-150, -34), (0, -84), (150, -34), (190, 14)], RED, smooth=False, d=(-12, -10), lw=8)
    if since('night5', 'bang') > -.08: big(c, 'BANG!', 420, 340, 260, k=popin('night5', 'bang'), rot=-.06)
def e8(c, t, u, d):
    """The lieutenant hears a hubcap."""
    night(c, 700, 420, 800, .8); who(c, 'lieut', 560, 1080, 860, look=.5, armR=(34, 128), eyes='wide', mouth='flat'); s = since('night5', 'hubcap')
    if s > -.2:
        k = clamp((s + .2) / 2.2); x = lerp(1100, 1660, k); y = 760; w = .35 + .65 * abs(math.cos(t * 7)); bubble(c, 1370, 420, 860, 640, (760, 330)); x = lerp(1060, 1600, k)
        with At(c, x, 560, 1, k * 8, None): disc(c, 0, 0, 120, COAL, lw=8); ring(c, 0, 0, 84, 9, RED); [line(c, [(math.cos(q) * 34, math.sin(q) * 34), (math.cos(q) * 78, math.sin(q) * 78)], 13, PAPER) for q in [i * math.pi / 3 for i in range(6)]]; dot(c, 0, 0, 24, PAPER)
        line(c, [(990, 690), (1750, 690)], 8, INK); label(c, 'LIKE A HUBCAP', 1370, 220, 64, col=PAPER, paper=RED)
def e9(c, t, u, d):
    """Steps overhead."""
    rect(c, 0, 0, W, H, INK); stars(c, 40, 300); slab(c, -20, 440, W + 20, 490, COAL, d=(0, -12), lw=8); pool(c, 960, 800, 700, top=.6, squash=.5); [shade(c, 560 + 210 * i + 150 * t, 440, 300, walk=math.sin(t * 8 + i), lean=.08) for i in range(3)]; who(c, 'officer', 960, 1240, 700, look=.3, eyes='wide', mouth='o', armR=(20, 10)); [label(c, 'TAP', 700 + 220 * i, 560 + 16 * (i % 2), 50) for i in range(3) if (t * 3) % 3 > i]
def plan_(c):
    """The prison from above."""
    rect(c, 0, 0, W, H, INK); [line(c, [(0, y), (W, y)], 2, PAPER, a=.12) for y in range(0, H, 60)]; [line(c, [(x, 0), (x, H)], 2, PAPER, a=.12) for x in range(0, W, 60)]
    ink(c, [(120, 520), (260, 300), (560, 170), (1000, 120), (1420, 150), (1740, 300), (1820, 520), (1700, 760), (1280, 880), (760, 890), (340, 800)], COAL, d=(-14, -14), lw=9, tone=False); slab(c, 420, 400, 1240, 680, INK, d=(-12, -12), lw=8); [slab(c, 500 + 150 * i, 510, 590 + 150 * i, 570, COAL, d=(-6, -6), lw=5) for i in range(5)]; line(c, [(330, 330), (1420, 300), (1480, 760), (380, 780), (330, 330)], 6, PAPER, dash=[6, 16])
    label(c, 'CELL HOUSE', 640, 620, 46); label(c, 'FENCE', 1500, 640, 40)
def e10(c, t, u, d):
    plan_(c); a = on('night6', 'roof', d=.9, lead=.5); b = on('night6', 'pipe', d=.6, lead=.4); f = on('night6', 'fence', d=.7, lead=.3); g = on('night6', 'shore', d=.7, lead=.3); p = .45 * a + .10 * b + .20 * f + .25 * g
    trace(c, [(700, 540), (1000, 470), (1240, 420), (1290, 400), (1420, 330), (1520, 250), (1640, 210)], p, 16); saylabel(c, 'night6', 'roof', 'ROOF', 980, 340, 50); saylabel(c, 'night6', 'pipe', 'PIPE', 1330, 480, 50); saylabel(c, 'night6', 'shore', 'SHORE', 1720, 130, 54, col=PAPER, paper=RED)
    with At(c, 210, 160, 1): line(c, [(0, 70), (0, -40)], 9, PAPER); flat(c, [(-24, -30), (0, -84), (24, -30)], PAPER); put(c, 'N', 0, 130, 60, PAPER, font='Anton')
def e11(c, t, u, d):
    """At the edge of the rock."""
    rect(c, 0, 0, W, H, INK); stars(c); sea(c, 620, t); ink(c, [(-40, H), (-40, 560), (300, 600), (760, 640), (1080, 740), (1240, 900), (1280, H)], COAL, smooth=False, d=(-12, -16), lw=9); q = .5 + .5 * math.sin(t * 7); raft(c, 760, 760, 1.05, 0, men=0, puff=.3 + .7 * u, row=False); shade(c, 330, 800, 560, armR=(40, 60)); concertina(c, 440, 640, .5, q); shade(c, 1040, 850, 520, flip=True, lean=.15, armR=(40, 50)); shade(c, 200, 780, 520); 
    [line(c, [(x, 620), (x + 30, 616)], 6, GOLD) for x in range(1300, 1900, 90)]
def e12(c, t, u, d):
    """It touches the water. Behind them, somebody opens its eyes."""
    rect(c, 0, 0, W, H, INK); stars(c, 40); s = since('night7', 'water'); k = ease((s + .6) / .9); eyes_(c, 960, 330, 1.7, look=-.1, k=ease((s - .2) / .5)) if s > .2 else None; sea(c, 640, t); raft(c, 960, lerp(420, 730, k), .95, t if k >= 1 else 0, men=3, row=s > 1.2)
    if k >= .9 and s < 1.3: [line(c, [(960 + q * 330, 740), (960 + q * (420 + 160 * (s - .3)), 690 - 60 * (s - .3))], 7, PAPER) for q in (-1, 1)]
def e13(c, t, u, d):
    """An empty line in the book."""
    night(c, 960, 460, 950, .75)
    with At(c, 960, 450, 1, -.02):
        sheet(c, 0, 0, 1200, 720); put(c, 'OFFICER\'S LOG, JUNE 11', 0, -260, 76, RED, font='Anton'); rect(c, -540, -230, 540, -222, INK); put(c, 'LEFT THE ISLAND: 3 MEN', -530, -110, 64, INK, 'l'); put(c, 'SEEN BY:', -530, 20, 64, INK, 'l'); put(c, 'HEARD BY:', -530, 130, 64, INK, 'l'); put(c, 'AT WHAT TIME:', -530, 250, 64, INK, 'l'); [line(c, [(x, y), (520, y)], 5, INK, dash=[4, 14]) for x, y in ((-170, 24), (-140, 134), (30, 254))]
        for w, y in (('saw', 0), ('heard', 110)): k = popin('night7', w); (put(c, 'NOBODY', 180, y + 14, 76 * k, RED, font='Anton') if k else None)
        k = popin('night7', 'time', lead=.15); (big(c, '?', 280, 262, 104 * k, drop=None, col=RED, edge=PAPER) if k else None)
def e14(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); water(c, 560, 930, 1.02, t, look=.7, mouth='smile', arm=lambda c, x, y: table(c, x + 170, y + 40, .95, title='TIMETABLE', rows=QROWS, hi=int(t * 3) % 4 if since('night8', 'whole') < 0 else None)); sea_front(c, 800, t); saybig(c, 'night8', 'whole', 'WHAT TIME WAS IT?', 1420, 850, 110) if False else saylabel(c, 'night8', 'whole', 'WHAT TIME WAS IT?', 1480, 760, 70, rot=-.03, col=PAPER, paper=RED)
q = A
SHOTS_b = [(S0('coat1') - .4, d1), (q('coat1', 'and', 2) - .1, d2), (S0('coat2') - .08, d3), (S0('coat3') - .08, d4), (q('coat3', 'to', 1) - .1, d5), (q('coat3', 'which') - .1, d6), (S0('coat4') - .08, d7), (S0('coat5') - .08, d8), (q('coat5', 'but') - .1, d9), (S0('coat6') - .08, d10), (q('coat6', 'a') - .15, d11),
 (S0('night1') - .5, e1), (S0('night2') - .08, e2), (q('night2', 'and') - .1, e3), (S0('night3') - .08, e4), (S0('night4') - .08, e5), (q('night4', 'the', 4) - .12, e6), (S0('night5') - .08, e7), (q('night5', 'the', 4) - .1, e8), (S0('night6') - .08, e9), (q('night6', 'they', 1) - .1, e10), (q('night6', 'and', 3) - .1, e11), (S0('night7') - .08, e12), (q('night7', 'and') - .1, e13), (S0('night8') - .08, e14)]
TURNS_b = dict(d1='ink', d3='left', d6='down', d8='left', d10='right', e1='ink', e4='right', e6='up', e8='down', e10='left', e12='up', e14='ink')
BARE_b = ['d7']
