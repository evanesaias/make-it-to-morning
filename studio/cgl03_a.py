"""CL03, first part: the flat crown, the wife, the gloves, the grace."""
from cgl03_base import *
def family(c, y=1000, s=640, t=0, xs=(700, 960, 1220), happy=True):
    folk(c, 'keeper', xs[0], y, s, armL=(12, 10), armR=(18, 30)); folk(c, 'wife', xs[1], y, s * .95, armL=(16, 50), armR=(16, 50)); folk(c, 'miss', xs[2], y, s * .92, armL=(12, 16), armR=(12, 16))
def a1(c, t, u, d):
    day(c, (330, 210)); fortress(c, 1080, 720, .92, PAPER, lit=()); ground(c, 726, PAPER); boards(c, 735, INK, 11, 1080)
    k = ease(t / d); x = lerp(1060, 620, k); s = lerp(330, 900, k); y = lerp(770, 1090, k); folk(c, 'parson', x, y, s, walk=.8 * math.sin(t * 11), armL=(24, 88), armR=(20, 92), eyes='dot', look=-.4, lean=-.05)
    if since('open1', 'tower') > -.1: label(c, 'THE TOWER OF LONDON, 1671', 1290, 140, 58, rot=.012)
def a2(c, t, u, d):
    """Under the cloak: the crown. And then what is wrong with it."""
    h = since('open1', 'flat'); 
    if h < -.12:
        rect(c, 0, 0, W, H, INK); rays(c, 960, 520, 20, 0, 1500, RED, turn=t * .04, k=.4); k = on('open1', 'crown', d=.5, lead=.5)
        bust(c, 'parson', 960, 250, 150, eyes='dot', look=.5 * math.sin(t * 3), armL=(30, 100), armR=(30, 100)); [ink(c, [(960 + q * 40, 470), (960 + q * lerp(200, 420, k), 520), (960 + q * lerp(250, 620, k), 900), (960 + q * 60, 1080)] if False else [(960 + q * lerp(10, 210, k), 430), (960 + q * lerp(300, 560, k), 520), (960 + q * lerp(330, 640, k), 1100), (960 + q * lerp(0, 300, k), 1100)], INK, d=(-20, -14), lw=9) for q in (-1, 1)]
        if k > .3: crown(c, 960, 800, 1.0 * k, flat_=1, lost=False)
    else:
        rect(c, 0, 0, W, H, RED); rays(c, 960, 520, 22, 0, 1500, INK, k=.4); j = math.exp(-max(0, h) * 8); crown(c, 960, 730 - 60 * j, 2.1, rot=.05 * math.sin(h * 30) * j, flat_=1); big(c, 'FLAT', 960, 320, 260, k=out_back(clamp((h + .12) / .25)), drop=INK)
def a3(c, t, u, d):
    """The mallet."""
    night(c, 960, 560, 900, .8); slab(c, 330, 760, 1590, 830, PAPER, d=(0, -18), lw=9); q = (t * 1.6) % 1; hit = q > .55; f = min(1, int(t * 1.6 + .45) / 3); crown(c, 960, 720, 1.5, flat_=f)
    a = lerp(.75, 0, ease(clamp((q - .30) / .25))) if q < .62 else lerp(0, .75, ease((q - .62) / .38)); 
    with At(c, 1560, 330 + 120 * f, 1, a): mallet(c, -560, 110, 1.35, rot=math.pi * .5 - math.pi); hand(c, -90, 116, .8, rot=-1.57 + .0, pose='grip', sleeve=INK)
    if .55 < q < .72: rays(c, 960, 520, 13, 260, 420, RED, k=.3)
def padlock(c, x, y, s=1.0): 
    with At(c, x, y, s): line(c, [(-70, -40), (-70, -130), (0, -190), (70, -130), (70, -40)], 40, INK, smooth=True); line(c, [(-70, -40), (-70, -130), (0, -190), (70, -130), (70, -40)], 26, PAPER, smooth=True); slab(c, -120, -50, 120, 130, GOLD, d=(-18, -14), lw=9); dot(c, 0, 26, 22, INK); flat(c, [(-10, 30), (10, 30), (18, 86), (-18, 86)], INK)
def a4(c, t, u, d):
    """What he did not do: a ladder nobody climbed, a lock nobody touched."""
    night(c, 500, 420, 900, .55); slab(c, -20, 170, 900, 1100, COAL, d=(-16, -14), lw=9); merlons(c, 0, 880, 170, COAL, 90, 80); bricks(c, 10, 200, 890, 900, k=.3); k = popin('open2', 'climbed')
    if k > .01:
        with At(c, 430, 930, k, .14): [line(c, [(q, 0), (q, -760)], 20, PAPER) for q in (-70, 70)]; [line(c, [(-70, -60 - 84 * i), (70, -60 - 84 * i)], 14, PAPER) for i in range(9)]
        web_(c, 520, 420)
    k = popin('open2', 'picked')
    if k > .01: padlock(c, 1420, 500, 1.9 * k); web_(c, 1500, 330) if k > .9 else None
def web_(c, x, y, s=130): [line(c, [(x, y), (x + math.cos(a) * s, y + math.sin(a) * s)], 4, PAPER) for a in [i * math.pi / 4 for i in range(8)]]; [line(c, [(x + math.cos(i * math.pi / 4) * r, y + math.sin(i * math.pi / 4) * r) for i in range(9)], 3, PAPER) for r in (s * .35, s * .62, s * .88)]
def a5(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 960, 460, 24, 0, 1600, INK, turn=t * .05, k=.35); k = ease(t / .4); 
    with At(c, 960, lerp(1300, 430, k), 1, lerp(.3, -.03, k)): sheet(c, 0, 0, 980, 560); border(c, -455, -245, 455, 245); fell(c, 'Mr. Edwards of the Tower', 0, -120, 66, it=True); fell(c, 'Requests the Pleasure', 0, 0, 90, sc=True); fell(c, 'of your company.', 0, 90, 66, it=True); flower(c, 0, 180)
    glove(c, 420, lerp(1500, 640, k), 1.3, rot=-.5, pose='pinch', flip=True)
def dinner(c, t, y=690, pray=False, who_=('keeper', 'wife', 'parson', 'miss'), xs=(420, 780, 1170, 1530), food=True, look=0, up=True):
    """The table in the parlour, everybody behind it."""
    panels(c, 760); [candle(c, x, y - 4, 1.0, t) for x in (600, 1350)] if False else None
    for i, (n, x) in enumerate(zip(who_, xs)):
        p = dict(armL=(26, 118), armR=(26, 118)) if pray else dict(armL=(30, 70), armR=(30, 70)); folk(c, n, x, 1160, 860, eyes='shut' if pray and n != 'parson' else FOLK[n].get('eyes', 'dot'), **p)
    tablecloth(c, 150, 1770, y, 420)
    if food: plate(c, 960, y + 12, 1.25, bird); plate(c, 420, y + 20, .95, pie); plate(c, 1530, y + 20, .95, pie); [goblet(c, x, y + 16, 1.0) for x in (640, 1300, 1700, 250)]
    [candle(c, x, y + 10, 1.25, t) for x in (780, 1160)]
def a6(c, t, u, d):
    with Cam(c, 1.0 + .05 * u, 960, 420): dinner(c, t, pray=since('open3', 'grace') > -.2 and since('open3', 'charming') < -.5)
    saylabel(c, 'open3', 'presents', 'PRESENTS', 330, 150, 64, rot=-.03, col=PAPER, paper=RED); saylabel(c, 'open3', 'grace', 'PRAYERS', 1580, 150, 64, rot=.03, col=PAPER, paper=RED); saylabel(c, 'open3', 'charming', 'CHARMING', 960, 150, 84, rot=-.01)
def throne(c, x, y, s=1.0):
    with At(c, x, y, s): ink(c, [(-250, 0), (-270, -640), (-200, -760), (0, -840), (200, -760), (270, -640), (250, 0)], RED, d=(-22, -16), lw=10); ink(c, [(-190, -40), (-200, -600), (0, -720), (200, -600), (190, -40)], GOLD, d=(-14, -10), lw=7); ink(c, [(-150, -60), (-160, -580), (0, -670), (160, -580), (150, -60)], INK, d=None, lw=6); crown(c, 0, -860, .52)
def curtains(c, col=RED): 
    for k in (-1, 1): x = 960 + k * 960; ink(c, [(x, -20), (x - k * 430, -20), (x - k * 330, 240), (x - k * 190, 470), (x - k * 230, 1100), (x, 1100)], col, d=(-20, 0), lw=9); [line(c, [(x - k * (70 + 70 * i), 0), (x - k * (50 + 46 * i), 420), (x - k * (40 + 40 * i), 1090)], 5, INK, smooth=True) for i in range(5)]
def court(c, t, king=True, **k):
    rect(c, 0, 0, W, H, INK); halftone(c, 'court', lambda X, Y: .5 * np.clip(1 - np.hypot(X - 960, Y - 420) / 1000, 0, 1), PAPER); curtains(c); ground(c, 880); boards(c, 890, n=11); throne(c, 960, 960, .84)
    if king: k.setdefault('armL', (20, 26)); k.setdefault('armR', (20, 26)); return folk(c, 'king', 960, 1020, 800, **k)
def a7(c, t, u, d):
    """The King finds out, and pays."""
    g = on('open4', 'gave', d=.6); court(c, t, eyes='wide' if g < .1 and since('open4', 'found') > -.1 else 'dot', armL=(20 + 40 * g, 30), look=-.4 * g); spaniel(c, 1450, 1000, 1.1, t, True)
    if since('open4', 'king') > -.4: folk(c, 'blood', lerp(-200, 470, on('open4', 'king', d=.5, lead=.4)), 1060, 860, look=.6, armR=(40 + 20 * g, 60))
    if g > 0: purse(c, lerp(840, 650, g), 640 - 120 * math.sin(math.pi * g), .9); saylabel(c, 'open4', '500' if False else 'five', '£500 A YEAR', 960, 130, 100, rot=-.02, col=PAPER, paper=RED)
def a7b(c, t, u, d):
    """Good manners: the gloves meet."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 460, 900, top=.8, core=.3); k = ease(t / .7); q = 26 * math.sin(max(0, t - .7) * 9) * math.exp(-max(0, t - .7) * .8); x = lerp(700, 150, k); glove(c, 960 - x, 470 + q, 1.75, rot=1.25, pose='open', cuff=RED); glove(c, 960 + x, 470 + q, 1.75, rot=-1.25, pose='open', cuff=INK, flip=True); label(c, 'HOW DO YOU DO', 960, 170, 84, rot=-.015) if t > .8 else None
def a8(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 960, 500, 820, core=.25, top=.9); b = math.sin(clamp((t - .9) / 1.2) * math.pi); gloveskey(c, 960, 480, 1.75, t, pose='open', gap=185, bow=-b * .5)
# ---- rule 1 ----
def r1(c, t, u, d):
    def P(c):
        x = 1372; folk(c, 'parson', x - 130, 800, 560, armR=(34, 40), look=.3); folk(c, 'lady', x + 130, 800, 520, armL=(34, 40), look=-.3); [line(c, [(1062, 800 + 6 * i), (1683, 800 + 6 * i)], 3, INK) for i in range(4)]
        if since('wife1', 'yours') > -.3: k = popin('wife1', 'yours', lead=.3); fell(c, '(borrowed)', 1502, 210, 66 * k, RED, it=True) if k > .01 else None
    book(c, t, 1, [('Always', 'always', 1), ('Bring Your', 'bring', 1), ('Wife', 'wife', 1)], P, 'wife1')
def b2(c, t, u, d):
    """People may come and look."""
    panels(c, 780); niche(c, 960, 470, 1.08, shut=True); r = [(330, 'man2', 0), (640, 'miss', 0), (1290, 'man3', 0), (1600, 'maid', 0)]; [folk(c, n, x, 1130, 700 + 20 * (i % 2), back=True) for i, (x, n, _) in enumerate(r)]
    saylabel(c, 'wife2', 'tower', 'MARTIN TOWER', 960, 96, 46, rot=-.01)
def b3(c, t, u, d):
    paperroom(c); window(c, 1640, 110, 260, 380); family(c, 1010, 730, t, (560, 1040, 1390)); saylabel(c, 'wife2', 'talbot', 'TALBOT EDWARDS, KEEPER', 560, 130, 56, rot=-.015); saylabel(c, 'wife2', 'seventyseventh', 'AGED 76', 250, 420, 66, rot=-.04, col=PAPER, paper=RED)
def b4(c, t, u, d):
    """The King's treasury."""
    night(c, 960, 520, 900, .7); k = on('wife3', 'empty', d=.5, lead=.4)
    with At(c, 960, 860, 1.15):
        ink(c, [(-380, -270), (-400, -270 - 190 * k), (-340, -330 - 230 * k), (340, -330 - 230 * k), (400, -270 - 190 * k), (380, -270)], RED, smooth=False, d=(-16, -12), lw=9) if k > .05 else ink(c, [(-390, -270), (-370, -380), (370, -380), (390, -270)], RED, smooth=False, d=(-16, -12), lw=9)
        if k > .05: ink(c, [(-370, -270), (-340, -330 - 150 * k), (340, -330 - 150 * k), (370, -270)], INK, smooth=False, d=None, lw=6)
        slab(c, -390, -280, 390, 0, RED, d=(-18, -14), lw=9); [slab(c, q - 24, -290, q + 24, 4, GOLD, d=(-6, 0), lw=6) for q in (-250, 250)]; slab(c, -60, -290, 60, -170, GOLD, d=(-8, -8), lw=7); dot(c, 0, -230, 14, INK); put(c, 'HIS MAJESTY', 0, -70, 78, PAPER, font='Anton')
    if k > .5: m = t * 2.4; x, y = 960 + 190 * math.sin(m), 420 - 90 * math.sin(m * 1.7) - 60 * k; w = .5 + .5 * abs(math.sin(t * 16)); [ink(c, [(x, y), (x + q * 62 * w, y - 44), (x + q * 70 * w, y + 14), (x + q * 26 * w, y + 34)], PAPER, d=None, lw=5) for q in (-1, 1)]; line(c, [(x, y - 24), (x, y + 30)], 10, INK)
    saylabel(c, 'wife3', 'salary', 'SALARY: NONE', 1500, 190, 72, n=2, rot=.03)
def coin(c, x, y, r=34, sq=1.0): disc(c, x, y, r, GOLD, r * sq, lw=5); ring(c, x, y, r * .62 * min(1, sq + .1), 4, INK)
def b5(c, t, u, d):
    """What the visitors pay goes from hand to hand."""
    day(c); ground(c, 860, PAPER); folk(c, 'keeper', 1330, 1040, 860, flip=True, armR=(46, 60), look=.4); xs = [(300, 'man3'), (30, 'maid'), (-240, 'man2')]; mv = 160 * u
    for i, (x, n) in enumerate(xs): folk(c, n, x + mv + 300 * (i == 0), 1040, 780 - 20 * i, armR=(52, 40) if i == 0 else (12, 10), look=.6, eyes='dot')
    for i in range(3): q = (t * .9 + i / 3) % 1; coin(c, lerp(800 + mv * .3, 1120, q), 600 - 170 * math.sin(math.pi * q), 34, abs(math.cos(t * 9 + i)) * .8 + .2)
    saylabel(c, 'wife3', 'visitors', 'TIPS', 960, 170, 120, rot=-.03, col=PAPER, paper=RED); saylabel(c, 'wife3', 'needed', 'NEEDED: GUESTS', 960, 330, 74, rot=.015)
def b6(c, t, u, d):
    k = ease(t / .9); panels(c, 780); niche(c, 1330, 400, 1.15); folk(c, 'keeper', 1640, 1100, 760, flip=True, armR=(60, 40), look=.5); w = .7 * math.sin(t * 9) * (k < 1); folk(c, 'parson', lerp(-300, 420, k), 1130, 860, walk=w, look=.7, armR=(20, 80), eyes='dot'); folk(c, 'lady', lerp(-100, 800, k), 1120, 780, look=.7, armR=(30 + 20 * math.sin(t * 2), 90))
def b7(c, t, u, d):
    """The qualm."""
    g = since('wife4', 'qualm'); j = 9 * math.sin(t * 20) if g > 0 else 0; rect(c, 0, 0, W, H, PAPER if g < 0 else RED); (rays(c, 900, 560, 20, 0, 1500, INK, turn=t * .3, k=.35) if g > 0 else halftone(c, 'daytop', lambda X, Y: .42 * np.clip(1 - Y / 480, 0, 1), INK)); bust(c, 'lady', 900 + j, 380, 230, eyes='wide' if g > 0 else 'dot', mouth='o' if g > 0 else 'smile', tilt=.16 * ease(g / .3) if g > 0 else 0, armL=(20, 104), armR=(20, 104))
    if g > -.1: big(c, 'A QUALM!', 430, 260, 170, rot=-.07, k=popin('wife4', 'qualm'), drop=INK)
    if since('wife4', 'could') > -.1: bubble(c, 1480, 300, 560, 220, (1130, 470)); fell(c, 'A little something,', 1480, 290, 62, it=True); fell(c, 'to settle it?', 1480, 362, 62, it=True)
def b8(c, t, u, d):
    paperroom(c); g = on('wife5', 'bed', d=.6, lead=.6); bed(c, 1230, 960, 1.05); 
    if g > 0: head_r(c, 'lady', 975, 625, 88, -1.35, 'shut'); ink(c, [(1040, 690), (1070, 640), (1260, 610), (1500, 630), (1660, 660), (1680, 700)], RED, d=(-12, -12), lw=7)
    else: folk(c, 'lady', 700, 1040, 760, armL=(20, 100), eyes='shut', mouth='frown', lean=.06)
    folk(c, 'wife', 440 if g <= 0 else 560, 1060, 780, armR=(50, 60), look=.6); k = on('wife5', 'spirits', d=.5)
    if k > 0:
        with At(c, 230, lerp(1300, 760, k), 1.3): slab(c, -22, -190, 22, -110, COAL, d=None, lw=6); ink(c, [(-24, -120), (-70, -70), (-74, 70), (74, 70), (70, -70), (24, -120)], COAL, d=(-10, -8), lw=7); slab(c, -58, -40, 58, 30, PAPER, d=None, lw=5); fell(c, 'Spirits', 0, 10, 34)
def head_r(c, name, x, y, r, rot, eyes='dot', **k):
    """Only a head, lying down."""
    with At(c, x, y, 1, rot):
        o = FOLK[name]; wigback(c, r, o['x_wig'], o.get('x_long', 1)) if o.get('x_wig') else None
        q = r / .096 / 1000
        with Clip(c, box4(-r * 3, -r * 3, r * 3, r * 1.25)): head(c, 0, 0, r, hat='none', eyes=eyes, mouth=k.get('mouth', 'smile'), hair=o.get('hair', INK), tash=o.get('tash', False), beard=o.get('beard', False))
        if o.get('x_wig'): wigfront(c, r, o['x_wig'], o.get('x_long', 1))
        if o.get('x_head') == 'coif': coif(c, r)
def b9(c, t, u, d):
    """The word on the tag changes."""
    night(c, 960, 460, 950, .85); g = since('wife5', 'guests') + .12; f = clamp(g / .3); sx = abs(math.cos(math.pi * f)) if g > 0 else 1
    line(c, [(960, -20), (900, 90), (960, 190)], 9, PAPER, smooth=True)
    with At(c, 960, 460, 1, .03 * math.sin(t * 2), max(.02, sx)): ink(c, [(-480, -230), (480, -230), (560, -150), (560, 190), (480, 250), (-480, 250), (-560, 190), (-560, -150)], PAPER, smooth=False, d=(-18, -14), lw=11); dot(c, 0, -170, 24, INK); put(c, 'GUESTS' if f >= .5 else 'VISITORS', 0, 150, 300, RED if f >= .5 else INK, font='Anton')
def b10(c, t, u, d):
    """What comes off."""
    rect(c, 0, 0, W, H, INK); rect(c, 0, 0, 955, H, RED); halftone(c, 'half', lambda X, Y: .5 * np.clip(Y / 1000, 0, 1) * (X < 950), INK); pool(c, 1450, 430, 640, top=.7)
    bust(c, 'lady', 480, 430, 190, look=.3 * math.sin(t), eyes='dot'); saylabel(c, 'wife6', 'actress', 'AN ACTRESS', 480, 130, 80, rot=-.03)
    g = since('wife6', 'beard'); k = ease((g + .05) / .5) if g > -.05 else 0; bust(c, 'parson', 1440, 430, 190, beard=k <= 0, look=-.2, eyes='slit', mouth='smile')
    if k > 0: q = 1.9; x, y = 1440 + 300 * k, 430 + 130 * k + 260 * k * k; c.save(); c.translate(x, y); c.rotate(.9 * k); flat(c, [(-80 * q, 10 * q), (-46 * q, 44 * q), (46 * q, 44 * q), (80 * q, 10 * q), (62 * q, 84 * q), (0, 126 * q), (-62 * q, 84 * q)], INK, True); line(c, [(-80 * q, 10 * q), (-46 * q, 44 * q), (46 * q, 44 * q), (80 * q, 10 * q), (62 * q, 84 * q), (0, 126 * q), (-62 * q, 84 * q), (-80 * q, 10 * q)], 6, PAPER, smooth=True); c.restore(); glove(c, x + 60, y + 190, 1.0, rot=-.2, pose='pinch')
    saybig(c, 'wife6', 'blood', 'THOMAS BLOOD', 1440, 880, 150, rot=-.02)
# ---- rule 2 ----
def giftbox(c, x, y, s=1.0, n=4, lid=1.0):
    with At(c, x, y, s): [glove(c, -150 + 100 * i, -90 + 8 * (i % 2), .62, rot=-.12 + .08 * i, pose='limp', cuff=RED) for i in range(n)]; slab(c, -240, -20, 240, 130, RED, d=(-14, -12), lw=9); slab(c, -24, -20, 24, 130, GOLD, d=None, lw=6)
def r2(c, t, u, d):
    def P(c): archdoor(c, 1372, 800, .98, .0); giftbox(c, 1372, 700, .72)
    book(c, t, 2, [('Never', 'never', 1), ('Come Back', 'come', 1), ('with', 'with', 1), ('Empty Hands', 'empty', 1)], P, 'gift1')
def stonewall(c, y=880): rect(c, 0, 0, W, H, PAPER); bricks(c, 0, 20, W, y, INK, 5, .22); ground(c, y, PAPER); boards(c, y + 9, INK, 11)
def c2(c, t, u, d):
    stonewall(c); k = on('gift2', 'gloves', d=.4, lead=.3); o = ease((t - .4) / .6); archdoor(c, 1300, 900, 1.12, o, inside=lambda c: (rect(c, -200, -700, 200, 0, COAL), folk(c, 'wife', 0, 20, 560, eyes='wide' if k > 0 else 'dot', armL=(20, 100), armR=(20, 100))))
    folk(c, 'parson', 640, 1070, 880, look=.6, armR=(52, 50), armL=(20, 20), mouth='smile'); (giftbox(c, 890, 590, .9 * k) if k > .02 else None); saylabel(c, 'gift2', 'four', '4 PAIRS', 330, 170, 90, rot=-.04, col=PAPER, paper=RED)
def c3(c, t, u, d):
    """Land, given and taken back."""
    night(c, 1350, 420, 850, .6); bust(c, 'blood', 1420, 390, 205, look=-.4, mouth='flat'); g = since('gift3', 'land'); k = ease((g + .3) / .4) if g > -.3 else 0; z = since('gift3', 'gone')
    if k <= 0: saylabel(c, 'gift3', 'irishman', 'IRISH', 470, 250, 90, rot=-.03); saylabel(c, 'gift3', 'fifty', 'PAST FIFTY', 560, 450, 90, rot=.02); saylabel(c, 'gift3', 'cromwells', "CROMWELL'S MAN", 520, 660, 84, rot=-.02, col=PAPER, paper=RED)
    if k > 0:
        x = 520; q = ease((z + .15) / .5) if z > -.15 else 0
        with At(c, x - 900 * q, 440 - 100 * q, k, -.04 - .4 * q): sheet(c, 0, 0, 760, 620); [line(c, [(-330, -120 + 110 * i + 20 * math.sin(i)), (-60, -150 + 100 * i), (330, -100 + 120 * i)], 7, INK, smooth=True) for i in range(4)]; [line(c, [(-160 + 160 * i, -190), (-190 + 180 * i, 260)], 7, INK) for i in range(3)]; [ink(c, [(a, b), (a - 26, b - 50), (a, b - 90), (a + 26, b - 50)], RED, d=None, lw=5) for a, b in ((-240, 0), (240, 40), (60, 210), (-60, 60), (-260, 220))]; put(c, 'LAND IN IRELAND', 0, -230, 60, INK, font='Anton')
        if q > 0: hand(c, x - 900 * q + 330, 460, 1.1, rot=1.45, pose='grip', sleeve=RED, cuff=PAPER) if q < 1 else None
def c3b(c, t, u, d):
    """The rank, pinned on by himself."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'cloth2', lambda X, Y: .5 * np.clip(np.hypot(X - 960, Y - 420) / 1100, 0, 1), INK, 17); k = on('gift3', 'colonel', d=.35); folk(c, 'blood', 960, 1650, 1500, look=.1, armR=(24, 128), armL=(8, 6))
    if k > 0: 
        with At(c, 1110, 850 - 140, k, .05): slab(c, -170, -46, 170, 46, GOLD, d=(-6, -6), lw=7); put(c, 'COLONEL', 0, 32, 84, INK, font='Anton')
    saylabel(c, 'gift3', 'nobody', 'SAYS WHO?', 420, 250, 100, rot=-.05)
def c4(c, t, u, d):
    """St James's, a winter night: the coach is stopped."""
    rect(c, 0, 0, W, H, INK); stars(c, 40); roofs(c, 640, 7, .25, h=(120, 300)); ground(c, 860); k = on('gift5', 'pulled', d=.5); carcass(c, 760, 930, 1.05, t, 1 - k); horse(c, 250, 930, .95, t, 1 - k, COAL, flip=True)
    folk(c, 'thief', 1290, 1020, 700, flip=True, armR=(80, 10), look=.6); folk(c, 'thief2', 1580, 1040, 720, flip=True, armR=(70, 30), look=.6)
    if k > 0: folk(c, 'duke', lerp(860, 1080, k), 1000, 620, lean=.35 * k, eyes='wide', mouth='o', armL=(120, 10), armR=(100, 20))
    saylabel(c, 'gift5', 'ormond', 'THE DUKE OF ORMOND', 960, 130, 66, rot=-.012)
def c5(c, t, u, d):
    """Tyburn: the empty beam against a red sky; he gets off the horse before they are there."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'tysky', lambda X, Y: .75 * np.clip(1 - Y / 760, 0, 1), INK); ground(c, 800); [line(c, [(1500 + q, 804), (1500 + q * .92, 250)], 30, INK) for q in (-190, 0, 200)]; line(c, [(1290, 262), (1710, 246)], 32, INK); line(c, [(1300, 262), (1500, 210), (1710, 246)], 26, INK)
    g = since('gift5', 'fought'); k = ease((g + .1) / .6) if g > -.1 else 0; horse(c, lerp(300, 820, u), 900, 1.15, t, 1, COAL, rider=saddle('thief', eyes='wide' if k else 'slit')); x = lerp(300, 820, u) - 150
    if k <= 0: folk(c, 'duke', x + 20, 860, 440, armL=(20, 100), armR=(20, 100), eyes='wide')
    else: folk(c, 'duke', x - 330 * k, 820 + 130 * k - 200 * math.sin(math.pi * k), 440, lean=-2.0 * k if k < 1 else -.2, eyes='slit', armL=(130, 10), armR=(130, 10))
    saylabel(c, 'gift5', 'tyburn', 'TYBURN', 1500, 130, 80, rot=.02)
def c6(c, t, u, d):
    night(c, 960, 450, 950, .8); k = ease(t / .25); paperslip(c, 960, 460, 800, 770, ['Reward', '!£1000', '/for the persons who', '/did assault the Duke', '/of ORMOND,', '/names not known'][:6], rot=lerp(.3, -.03, k), size=84)
def c7(c, t, u, d):
    """Both sides of one door."""
    rect(c, 0, 0, W, H, INK)
    def left(): stonewall(c); archdoor(c, 760, 900, 1.12, 0); folk(c, 'parson', 380, 1080, 900, look=.5, mouth='smile', armR=(16, 14)); label(c, '£1000', 380, 150, 100, rot=-.04, col=PAPER, paper=RED)
    def right(): rect(c, 0, 0, W, H, RED); halftone(c, 'wa', lambda X, Y: .5 * np.clip(np.hypot(X - 1430, Y - 420) / 800, 0, 1), INK, 17); bust(c, 'wife', 1430, 360, 180, eyes='shut', mouth='smile', tilt=.06 * math.sin(t * 2), armL=(20, 20), armR=(20, 20)); q = .05 * math.sin(t * 4); glove(c, 1220, 780, 1.15, rot=-.1 + q, pose='open'); glove(c, 1640, 780, 1.15, rot=.1 - q, pose='open', flip=True)
    panel(c, [(30, 30), (985, 30), (925, H - 30), (30, H - 30)], left); panel(c, [(1005, 30), (W - 30, 30), (W - 30, H - 30), (945, H - 30)], right)
# ---- rule 3 ----
def r3(c, t, u, d):
    def P(c): tablecloth(c, 1090, 1655, 640, 170, PAPER); plate(c, 1372, 640, 1.2, bird); [goblet(c, x, 650, 1.1) for x in (1180, 1570)]; [candle(c, x, 640, 1.1, t) for x in (1262, 1486)]; q = .06 * math.sin(t * 3); glove(c, 1336, 350, .82, rot=.12 + q, pose='pray'); glove(c, 1410, 350, .82, rot=-.12 - q, pose='pray', flip=True)
    book(c, t, 3, [('Be Good', 'be', 1), ('Company', 'company', 1)], P, 'grace1')
def d2(c, t, u, d):
    with Cam(c, 1.04, 1000, 420, dx=-20 * u): dinner(c, t, pray=True)
    n = since('grace2', 'food'); 
    if n > -.2:
        with At(c, 1170, 40, 1): pass
def d3(c, t, u, d):
    """The list goes on."""
    rect(c, 0, 0, W, H, INK); pool(c, 1300, 460, 850, top=.75); bust(c, 'parson', 420, 420, 220, eyes='shut', mouth='talk' if math.sin(t * 14) > 0 else 'flat', look=.4, armL=(26, 120), armR=(26, 120)); L_ = [('the King', since('grace2', 'king')), ('the Queen', since('grace2', 'queen')), ('all the Royal Family', since('grace2', 'whole')), ('every one of them', since('grace2', 'prays'))]; n = sum(1 for _, g in L_ if g > -.05); up = 70 * max(0, n - 2)
    with At(c, 1290, 470, 1, .02): sheet(c, 0, 0, 900, 1240); fell(c, 'God Bless', 0, -240, 120, sc=True); flower(c, 0, -180); [fell(c, s, 0, -60 + 116 * i, 92, RED if i == n - 1 else INK, it=True) for i, (s, g) in enumerate(L_) if g > -.05]
def parlour(c, t, guns=True):
    panels(c, 780); slab(c, 640, 90, 1280, 500, PAPER, d=(-12, -10), lw=9); slab(c, 672, 122, 1248, 468, RED, d=None, lw=6)
    if guns: pistol(c, 930, 260, 1.15, -.12); pistol(c, 990, 380, 1.15, .12, flip=True)
    else: [(c.save(), c.set_dash([16, 14]), line(c, p, 7, INK, dash=[16, 14]), c.restore()) for p in ([(790, 300), (1200, 220)], [(740, 330), (1190, 420)])]; [dot(c, x, y, 9, INK) for x, y in ((820, 200), (1100, 200), (820, 400), (1100, 400))]
def d4(c, t, u, d):
    g = since('grace3', 'edwards'); parlour(c, t); a = 60 + 6 * math.sin(t * 3); folk(c, 'parson', 380, 1130, 900, look=.7, armR=(100 if since('grace3', 'pistols') > -.3 else 20, 20), mouth='smile'); folk(c, 'keeper', 1520, 1130, 840, flip=True, look=.6, armR=(18, 60))
    if since('grace3', 'pistols') > -.3: ring(c, 960, 310, 290 + 10 * math.sin(t * 6), 10, GOLD)
def d5(c, t, u, d):
    """Sold."""
    parlour(c, t, False); folk(c, 'keeper', 1500, 1130, 840, flip=True, armR=(50, 70), look=.6); folk(c, 'parson', 420, 1130, 900, look=.7, armR=(34, 60)); pistol(c, 560, 690, .9, -.1); pistol(c, 600, 790, .9, .06); coin(c, 1250, 600, 40); coin(c, 1190, 640, 40); stamp(c, 'SOLD', 960, 310, 190, PAPER, k=clamp(t / .18), rot=-.08)
def d6(c, t, u, d):
    """An old man, a cupboard full of gold, and no pistols."""
    night(c, 1230, 430, 800, .5); niche(c, 1260, 400, 1.08); folk(c, 'keeper', 620, 1090, 820, look=.2, eyes='dot', mouth='flat' if u > .6 else 'smile'); saylabel(c, 'grace4', 'salary', 'NO SALARY', 330, 180, 64, rot=-.03); saylabel(c, 'grace4', 'gold', 'GOLD', 1260, 800, 76, col=INK, paper=GOLD); saylabel(c, 'grace4', 'pistols', 'NO PISTOLS', 330, 320, 64, rot=.03, col=PAPER, paper=RED)
def d7(c, t, u, d):
    """He goes home, with the guns."""
    day(c, (1560, 200)); fortress(c, 560, 700, .8, PAPER, lit=()); ground(c, 706, PAPER); x = lerp(900, 1420, u); hs = folk(c, 'parson', x, 1040, 720, back=False, walk=.7 * math.sin(t * 8), look=.8, armL=(60 + 10 * math.sin(t * 9), 100), armR=(24, 60), mouth='smile'); pistol(c, x + 120, 720, .7, .4); pistol(c, x + 90, 780, .7, .5)
    if since('grace4', 'thanked') > -.1: bubble(c, x - 480, 330, 620, 170, (x - 70, 470)); fell(c, 'Most obliged!', x - 480, 358, 90, it=True)
q = A
SHOTS_a = [(0, a1), (q('open1', 'under') - .1, a2), (S0('open2') - .08, a3), (q('open2', 'but') - .1, a4), (q('open2', 'invited') - .75, a5), (S0('open3') - .08, a6), (S0('open4') - .08, a7b), (q('open4', 'oddest') - .1, a7), (S0('open5') - .08, a8),
 (S0('wife1') - .55, r1), (S0('wife2') - .08, b2), (q('wife2', 'keeper') - .15, b3), (S0('wife3') - .08, b4), (q('wife3', 'so') - .1, b5), (S0('wife4') - .08, b6), (q('wife4', 'lady', 2) - .15, b7), (S0('wife5') - .08, b8), (q('wife5', 'and', 2) - .1, b9), (S0('wife6') - .08, b10),
 (S0('gift1') - .55, r2), (S0('gift2') - .08, c2), (S0('gift3') - .08, c3), (q('gift3', 'he', 2) - .1, c3b), (S0('gift5') - .08, c4), (q('gift5', 'take') - .15, c5), (q('gift5', 'there') - .1, c6), (S0('gift6') - .08, c7),
 (S0('grace1') - .55, r3), (S0('grace2') - .08, d2), (q('grace2', 'king') - .3, d3), (S0('grace3') - .08, d4), (q('grace3', 'mr', 2) - .15, d5), (S0('grace4') - .08, d6), (q('grace4', 'im') - .15, d7)]
TURNS_a = dict(a5='ink', a7b='left', a8='ink', b4='left', b6='down', b9='up', c3='left', c4='ink', c7='left', d4='right', d7='left')
BARE_a = ['c7']
