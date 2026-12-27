"""CL03, second part: the nephew, the ninth of May, the crown, the chase."""
from cgl03_base import *
from cgl03_a import stonewall, coin, head_r, giftbox
from cgl03_a import *
def oval(c, x, y, s, fn, w=1.0):
    """A portrait in an oval gold frame."""
    with At(c, x, y, s): p = [(math.cos(i * math.pi / 12) * 300 * w, math.sin(i * math.pi / 12) * 370) for i in range(24)]; ink(c, p, GOLD, d=(-22, -18), lw=11); q = [(a * .82, b * .84) for a, b in p]; flat(c, q, PAPER, True); (c.save(), c.new_path(), curve(c, q), c.clip(), fn(c), c.restore()); c.new_path(); curve(c, q); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); [dot(c, a * .91, b * .92, 9, INK) for a, b in p]
def nephew(c, k=1.0):
    """k: 1 the man, 0 only his outline."""
    rect(c, -300, -400, 300, 400, PAPER)
    if k > .5: rays(c, 0, 40, 16, 0, 520, RED, k=.35); bust(c, 'lookout', 0, -30, 110, look=.2)
    else: line(c, [(-250, 380), (-190, 200), (-90, 130), (-60, 80), (-110, -20), (-80, -130), (0, -170), (80, -130), (110, -20), (60, 80), (90, 130), (190, 200), (250, 380)], 9, INK, dash=[20, 18], smooth=True); put(c, '?', 0, 60, 200, RED, font='Anton')
def r4(c, t, u, d):
    def P(c): folk(c, 'miss', 1220, 800, 520, look=.4, armR=(40, 80)); oval(c, 1520, 400, .55, lambda c: nephew(c, 0)); [dot(c, 1360 + 26 * i, 330 - 12 * (i % 2), 6, RED) for i in range(3)]
    book(c, t, 4, [('Take an', 'take', 1), ('Interest', 'interest', 1), ('in the', 'in', 1), ('Children', 'children', 1)], P, 'kids1')
def e2(c, t, u, d):
    paperroom(c); g = on('kids2', 'nephew', d=.4, lead=.3); folk(c, 'keeper', 260, 1070, 720, look=.6, armR=(24, 90)); folk(c, 'wife', 560, 1070, 700, look=.6, armR=(24, 100)); folk(c, 'miss', 860, 1080, 720, look=.7, eyes='wide' if g > 0 else 'dot', armR=(30, 100), armL=(30, 100)); folk(c, 'parson', 1660, 1120, 880, flip=True, look=.6, armR=(70, 60), mouth='smile')
    if g > 0: oval(c, 1290, 460, .80 * out_back(g), nephew)
    saylabel(c, 'kids2', 'two', '£200 OR £300 A YEAR', 1290, 830, 60, rot=-.02, col=PAPER, paper=RED)
def e3(c, t, u, d):
    rect(c, 0, 0, W, H, INK); g = since('kids3', 'exist'); pool(c, 960, 430, 800, top=.8); oval(c, 960, 440, .98, lambda c: nephew(c, 1 if g < -.02 else 0)); 
    if g < 0: saylabel(c, 'kids3', 'everything', 'HAIR', 420, 260, 80, rot=-.05); saylabel(c, 'kids3', 'everything', 'LAND', 1500, 330, 80, rot=.04); saylabel(c, 'kids3', 'nephew', 'TEETH', 440, 610, 80, rot=.04)
    else: big(c, 'POOF', 1540, 330, 190, k=out_back(min(1, (g + .02) / .25)), rot=.06)
def e4(c, t, u, d):
    """The day, in cross-stitch."""
    paperroom(c); window(c, 1650, 110, 260, 380); family(c, 1080, 740, t, (260, 560, 830)); k = on('kids4', 'day', d=.4)
    if k > 0:
        with At(c, 1300, 430, .95 * out_back(k), .02):
            slab(c, -330, -300, 330, 300, RED, d=(-14, -12), lw=9); slab(c, -290, -260, 290, 260, PAPER, d=None, lw=6); f = popin('kids4', 'ninth')
            for x in range(-260, 270, 40): [line(c, a, 5, RED) for y in (-230, 230) for a in ([(x - 11, y - 11), (x + 11, y + 11)], [(x - 11, y + 11), (x + 11, y - 11)])]
            (fell(c, 'The', 0, -120, 80, it=True), fell(c, '9th', 0, 60, 200 * max(.05, min(1.1, f)), RED, sc=True), fell(c, 'of May', 0, 170, 100, sc=True)) if f > .01 else (fell(c, 'Save', 0, -60, 120, sc=True), fell(c, 'the', 0, 40, 80, it=True), fell(c, 'Date', 0, 160, 120, sc=True))
def e5(c, t, u, d):
    """Who else will come."""
    g = since('kids4', 'crown'); stonewall(c); rect(c, 0, 0, W, 880, INK); [folk(c, n, x, 1060, s, look=0, eyes='slit', **({'mouth': 'smile'})) for n, x, s in (('thief', 420, 780), ('parson', 760, 860), ('lookout', 1100, 780), ('thief2', 1450, 780))]
    if g > -.1: k = popin('kids4', 'crown'); (rect(c, 0, 0, W, 0, INK), rays(c, 960, 150, 14, 0, 235, GOLD, k=.4, a=min(1, k)), crown(c, 960, 190, .46 * k, .04 * math.sin(t * 3)))
    saylabel(c, 'kids4', 'nephew', 'NEPHEW', 1100, 830, 46, rot=.02); saylabel(c, 'kids4', 'friends', 'FRIEND', 420, 830, 46, rot=-.02); saylabel(c, 'kids4', 'friends', 'FRIEND', 1450, 830, 46, rot=.02)
# ---- rule 5: the ninth of May ----
def cock(c, x, y, s=1.0, crow=0):
    with At(c, x, y, s): [ink(c, [(-60, -90), (-150 - 24 * i, -190 - 34 * i), (-210 - 16 * i, -120 - 50 * i), (-170, -60 - 26 * i), (-80, -50)], (INK, RED, COAL)[i], d=(-8, -6), lw=6) for i in range(3)]; [line(c, [(q, -40), (q, 40), (q + 26, 46)], 10, INK) for q in (-20, 24)]; ink(c, [(-90, -80), (-60, -20), (30, -10), (90, -70), (96, -180), (110, -240 - 20 * crow), (60, -250 - 20 * crow), (30, -160), (-30, -120)], PAPER, d=(-14, -12), lw=8); ink(c, [(56, -246 - 20 * crow), (50, -300 - 20 * crow), (76, -276 - 20 * crow), (90, -312 - 20 * crow), (106, -276 - 20 * crow), (126, -290 - 20 * crow), (114, -240 - 20 * crow)], RED, smooth=False, d=None, lw=6); ink(c, [(108, -236 - 20 * crow), (164, -226 - 44 * crow), (112, -208 - 20 * crow)], GOLD, smooth=False, d=None, lw=5); (ink(c, [(108, -210 - 20 * crow), (156, -186 - 10 * crow), (108, -196 - 20 * crow)], GOLD, smooth=False, d=None, lw=5) if crow > .1 else None); dot(c, 88, -226 - 20 * crow, 7, INK); ink(c, [(100, -200 - 20 * crow), (114, -170 - 20 * crow), (92, -164 - 20 * crow)], RED, d=None, lw=5)
def r5(c, t, u, d):
    def P(c): k = max(0, math.sin((t - 1.0) * 5)) if t > 1.0 else 0; dot(c, 1372, 610, 170, RED); rect(c, 1062, 640, 1683, 830, PAPER); line(c, [(1062, 640), (1683, 640)], 8, INK); [line(c, [(1372 + math.cos(a) * 200, 610 + math.sin(a) * 200), (1372 + math.cos(a) * 260, 610 + math.sin(a) * 260)], 9, INK) for a in [math.pi + i * math.pi / 8 for i in range(1, 8)]]; cock(c, 1360, 720, 1.25, k)
    book(c, t, 5, [('Never', 'never', 1), ('Come', 'come', 1), ('Too Early', 'too', 1)], P, 'early1')
def f2(c, t, u, d):
    """One clock, three witnesses."""
    day(c); hs = [('six', 6, 'A NEWSLETTER'), ('seven', 7, 'A KEEPER'), ('eight', 8, 'A HISTORY')]; h = 5.2
    for w, v, _ in hs: h = lerp(h, v, on('early2', w, d=.3))
    x, y, r = 960, 420, 330; disc(c, x, y, r + 36, INK, lw=9, d=None); disc(c, x, y, r, PAPER, lw=9, d=(-20, -16))
    for i in range(1, 13): a = i * math.pi / 6 - math.pi / 2; fell(c, ('I II III IV V VI VII VIII IX X XI XII'.split())[i - 1], x + math.cos(a) * r * .80, y + math.sin(a) * r * .80 + 20, 62, RED if any(v == i and since('early2', w) > -.05 for w, v, _ in hs) else INK, sc=True)
    a = h * math.pi / 6 - math.pi / 2 + .03 * math.sin(t * 9); line(c, [(x, y), (x + math.cos(a) * 200, y + math.sin(a) * 200)], 26, INK); flat(c, [(x + math.cos(a - .14) * 190, y + math.sin(a - .14) * 190), (x + math.cos(a) * 262, y + math.sin(a) * 262), (x + math.cos(a + .14) * 190, y + math.sin(a + .14) * 190)], INK); dot(c, x, y, 26, RED)
    for i, (w, v, nm) in enumerate(hs): saylabel(c, 'early2', w, f'{v} A.M.', (330, 1590, 330)[i], (640, 520, 300)[i], 92, rot=(-.04, .04, .03)[i])
def f3(c, t, u, d):
    """Upstairs."""
    paperroom(c); window(c, 330, 120, 260, 380); g = on('early3', 'maid', d=.4, lead=.3); slab(c, 700, 150, 940, 560, GOLD, d=(-12, -10), lw=8); slab(c, 726, 176, 914, 534, INK, d=None, lw=5); [line(c, [(740 + 40 * i, 500), (800 + 40 * i, 220)], 7, PAPER, a=.6) for i in range(3)]; folk(c, 'miss', 1130, 1080, 860, flip=True, look=.6, armR=(150, 20) if g <= 0 else (70, 20), armL=(20, 100), eyes='dot')
    x = lerp(1500, 1720, ease((since('early3', 'see')) / 1.0)); folk(c, 'maid', x, 1090, 760, look=-.5 if since('early3', 'see') < 0 else .6, walk=.6 * math.sin(t * 10) if since('early3', 'see') > 0 else 0, armL=(16, 60), armR=(16, 60))
def f4(c, t, u, d):
    """What the maid sees."""
    rect(c, 0, 0, W, H, PAPER); rays(c, 1240, 470, 18, 120, 1500, RED, turn=t * .06, k=.35); folk(c, 'lookout', 1240, 1120, 960, look=-.3, armL=(50, 100), armR=(10, 8), eyes='dot'); r = random.Random(3)
    for i in range(7): a = r.uniform(0, 6.3); q = 330 + 90 * math.sin(i * 2.1); s_ = .5 + .5 * math.sin(t * 5 + i); x, y = 1240 + math.cos(a) * q, 400 + math.sin(a) * q * .8; flat(c, [(x + (30 * s_ if j % 2 == 0 else 6) * math.cos(j * math.pi / 4), y + (30 * s_ if j % 2 == 0 else 6) * math.sin(j * math.pi / 4)) for j in range(8)], INK)
    slab(c, -20, -20, 420, 1100, COAL, d=(-24, 0), lw=10); bust(c, 'maid', 470, 440, 130, look=.8, eyes='wide', mouth='o'); slab(c, -20, -20, 400, 1100, COAL, d=(-24, 0), lw=10); saylabel(c, 'early3', 'best', 'THAT ONE', 760, 180, 96, rot=-.05, col=PAPER, paper=RED)
def f5(c, t, u, d):
    rect(c, 0, 0, W, H, INK); g = since('early3', 'lookout'); pool(c, 960, 430, 800, top=.7); bust(c, 'lookout', 960, 400, 220, look=.9 * math.sin(t * 2.6), eyes='slit' if g > -.1 else 'dot', mouth='flat' if g > -.1 else 'smile'); saybig(c, 'early3', 'lookout', 'LOOKOUT', 960, 860, 230, rot=-.02, col=RED, drop=PAPER)
def f6(c, t, u, d):
    """A cloak, thrown."""
    rect(c, 0, 0, W, H, RED); g = since('early4', 'cloak'); k = ease((g + .1) / .4) if g > -.1 else 0; rays(c, 960, 460, 18, 0, 1500, INK, k=.35); folk(c, 'keeper', 960, 1240, 1050, eyes='wide' if k > 0 else 'dot', look=.4, mouth='smile' if k <= 0 else 'o')
    if k > 0: y = lerp(-600, 330, k); w = lerp(700, 330, k); ink(c, [(960 - w, y + 60), (960 - w * .7, y - 190), (960, y - 270), (960 + w * .7, y - 190), (960 + w, y + 60), (960 + w * .9, y + 520 + 20 * math.sin(t * 9)), (960 + 120, y + 460), (960 - 90, y + 540), (960 - w * .9, y + 470)], INK, d=(-26, -20), lw=11)
def gag(c, q): slab(c, -92 * q, -800 * q, 92 * q, -748 * q, RED, d=(-4 * q, -4 * q), lw=5 * q); ink(c, [(88 * q, -790 * q), (140 * q, -830 * q), (150 * q, -770 * q), (92 * q, -765 * q)], RED, d=None, lw=5 * q)
def f7(c, t, u, d):
    rect(c, 0, 0, W, H, INK); halftone(c, 'low', lambda X, Y: .6 * np.clip(1 - np.hypot(X - 960, Y - 480) / 640, 0, 1), RED); folk(c, 'keeper', 960, 1130, 840, eyes='wide', look=.5 * math.sin(t * 6), armL=(14, -20), armR=(14, -20), xtra=gag, mouth='flat'); [folk(c, n, x, 1180, 1010, flip=f, look=.7, armR=(60, 20), eyes='slit') for n, x, f in (('thief', 430, False), ('thief2', 1500, True))]
    if since('early5', 'told') > -.1: bubble(c, 430, 160, 620, 170, (470, 330)); fell(c, 'Be quiet, and live.', 430, 184, 76, it=True)
def f8(c, t, u, d):
    """And he is not quiet."""
    g = since('early5', 'fought'); rect(c, 0, 0, W, H, RED if g > -.1 else INK); (rays(c, 960, 430, 24, 0, 1500, INK, turn=t * .5, k=.4) if g > -.1 else pool(c, 960, 430, 700, top=.7)); j = 10 * math.sin(t * 34) if g > -.1 else 0; bust(c, 'keeper', 960 + j, 420, 215, eyes='dot' if g < -.1 else 'wide', look=.2, xtra=gag, armL=(60, 90) if g > -.1 else (10, 10), armR=(60, 90) if g > -.1 else (10, 10))
    if g < -.1: saylabel(c, 'early5', 'eighty', 'NEARLY 80', 360, 260, 74, rot=-.04); saylabel(c, 'early5', 'outnumbered', 'OUTNUMBERED', 1540, 330, 74, rot=.03); saylabel(c, 'early5', 'pistols', 'NO PISTOLS', 380, 600, 74, rot=.03, col=PAPER, paper=RED)
def f9(c, t, u, d):
    """No picture of it. The gloves lie on the floor."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 640, 620, squash=.4, top=.7, core=.1, a=1 - .5 * u); glove(c, 800, 640, 1.2, rot=-1.9, pose='limp'); glove(c, 1130, 690, 1.2, rot=2.2, pose='limp', flip=True)
def f10(c, t, u, d):
    """A page with nothing on it."""
    rect(c, 0, 0, W, H, INK); leaf(c, 170, 50, 950, 890, -1); leaf(c, 970, 50, 1750, 890, 1); flat(c, [(944, 60), (976, 60), (976, 900), (944, 900)], INK); border(c, 215, 96, 880, 846); border(c, 1040, 96, 1705, 846)
# ---- the crown is hard to carry ----
def g1(c, t, u, d):
    """Does it fit under a cloak? It does not."""
    night(c, 960, 420, 900, .7); g = since('port1', 'wouldnt'); j = 6 * math.sin(t * 30) if -.1 < g < .8 else 0; folk(c, 'parson', 960 + j, 1220, 1050, eyes='dot', mouth='flat', armL=(30, 80), armR=(30, 80)); ink(c, [(700, 500), (820, 420), (960, 450), (1100, 420), (1220, 500), (1290, 1100), (640, 1100)], INK, d=(-22, -16), lw=10) if g > -.3 else None
    crown(c, 960, 760, 1.15 if g <= -.3 else .9, 0) if g <= -.3 else [line(c, p, 9, PAPER, smooth=True) for p in ([(790, 760), (800, 610), (890, 540), (960, 500), (1030, 540), (1120, 610), (1130, 760)], [(930, 500), (960, 450), (990, 500)])]
    saylabel(c, 'port1', 'arches', 'ARCHES', 1450, 560, 70, rot=.03) if g <= -.3 else None
def g2(c, t, u, d):
    """Three blows."""
    rect(c, 0, 0, W, H, INK); g = since('port1', 'beat'); n = clamp((t - .15) / max(.3, d - .5)) * 3; f = min(1, int(n + .35) / 3); q = (n + .35) % 1; hit = q < .25 and n < 3; rays(c, 960, 560, 20, 0, 1500, RED, k=.35, turn=.1 * int(n + .35)); slab(c, 380, 800, 1540, 880, PAPER, d=(0, -18), lw=9); crown(c, 960, 750 + (8 if hit else 0), 1.75, flat_=f); y = lerp(330 + 190 * f, 60 + 150 * f, 0 if hit else ease((q - .25) / .4)); 
    if n < 3.2: mallet(c, 960, y, 1.5, rot=0) if False else (slab(c, 1090, y - 24, 1700, y + 24, PAPER, d=(0, -8), lw=9), ink(c, [(830, y - 150), (1090, y - 150), (1104, y), (1090, y + 150), (830, y + 150), (816, y)], PAPER, smooth=False, d=(-20, -16), lw=11), hand(c, 1560, y, .9, rot=-1.57, pose='grip', sleeve=INK))
    if hit: big(c, ('BANG', 'BANG', 'BANG')[min(2, int(n))], (420, 1500, 420)[min(2, int(n))], (330, 260, 420)[min(2, int(n))], 170, rot=-.08)
def g3(c, t, u, d):
    """Where the orb went."""
    g = since('port2', 'breeches'); 
    if g < -.1: rect(c, 0, 0, W, H, INK); rays(c, 960, 470, 20, 0, 1200, GOLD, k=.3, turn=t * .06); orb(c, 960, 520, 1.7, .06 * math.sin(t * 2)); return
    paperroom(c); lk = .7 * math.sin(t * 1.6); folk(c, 'thief2', 960, 1080, 980, eyes='dot', look=lk, armL=(8, 6), armR=(8, 6), mouth='flat', long_=False)
    k = out_back(clamp((g + .1) / .3)); ink(c, [(1010 + math.cos(a) * 118 * k, 760 + math.sin(a) * 118 * k) for a in [i * math.pi / 8 for i in range(16)]], COAL, d=(-18, -16), lw=8); line(c, [(950, 640), (1090, 660)], 8, PAPER); ink(c, [(1010 - 20, 650), (1000, 600), (1020, 600), (1034, 650)], COAL, d=None, lw=6) if k > .9 else None
    if since('port2', 'nothing') > -.1: label(c, 'NO COMMENT', 1500, 300, 84, rot=.04)
def g4(c, t, u, d):
    night(c, 960, 520, 950, .75); q = 60 * math.sin(t * 11); cut = clamp(u * .7); slab(c, 200, 700, 1720, 770, PAPER, d=(0, -16), lw=9); sceptre(c, 900, 600, 1.35, 0, cut); file_(c, 1040 + q, 560 - 6, 1.0, -.5); hand(c, 1330 + q, 420, .8, rot=-2.05, pose='grip', sleeve=PAPER); r = random.Random(int(t * 12)); [dot(c, 1050 + r.uniform(-60, 60), 640 + r.uniform(0, 60), r.uniform(3, 7), GOLD) for _ in range(12)]
    n = int(t * 1.9) % 4; big(c, 'SCRAPE' + ' .' * n, 560, 330, 150, rot=-.03); saylabel(c, 'port3', 'takes', 'A WHILE', 1480, 240, 90, rot=.04, col=PAPER, paper=RED)
def lady_card(c):
    with Clip(c, box4(-174, -264, 174, 150)): bust(c, 'lady', 0, -90, 88)
def g5(c, t, u, d):
    """Everything they had thought of, laid out."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'cloth', lambda X, Y: .30 + .55 * np.clip(np.hypot((X - 960) / 1.5, Y - 460) / 640, 0, 1), INK, 17); it = [('wife', 330), ('gloves', 750), ('pistols', 1180), ('file', 1600)]
    for i, (w, x) in enumerate(it):
        k = popin('port4', w)
        if k > .01:
            with At(c, x, 420, k): slab(c, -180, -270, 180, 250, PAPER, d=(-12, -10), lw=8, rim=False); [lambda: lady_card(c), lambda: glove(c, 0, -40, .86, rot=.1), lambda: pistol(c, -40, -20, .70, -.5), lambda: file_(c, -10, 0, .58, -.6)][i](); put(c, w.upper(), 0, 220, 72, INK, font='Anton')
def g6(c, t, u, d):
    """A man with a bag, home after ten years."""
    day(c, (1500, 210)); fortress(c, 1250, 700, .8, PAPER, lit=()); river(c, 720, t, PAPER); slab(c, -20, 706, 1000, 1120, INK, d=(-10, -8), lw=8); [line(c, [(0, y), (990, y)], 4, PAPER, dash=[90, 26]) for y in (780, 860, 940)]; x = lerp(120, 560, u); line(c, [(x - 250, 390), (x - 60, 480)], 12, INK); folk(c, 'son', x, 1000, 760, walk=.7 * math.sin(t * 8), look=.6, armL=(40, 95), armR=(12, 20)); ink(c, [(x - 330, 400), (x - 250, 370), (x - 190, 420), (x - 200, 540), (x - 280, 590), (x - 360, 540)], RED, d=(-12, -10), lw=8)
    saylabel(c, 'port4', 'ten', '10 YEARS', 700, 160, 100, rot=-.03, col=PAPER, paper=RED); saylabel(c, 'port4', 'home', 'HOME!', 1250, 330, 120, rot=.03)
def g7(c, t, u, d):
    """Past the lookout."""
    stonewall(c); archdoor(c, 1330, 900, 1.12, .9); k = u; folk(c, 'lookout', 900, 1080, 820, look=lerp(-.8, .8, k), eyes='wide', mouth='flat', armL=(8, 6), armR=(8, 6)); x = lerp(120, 1330, ease(clamp(u * 1.15))); s = lerp(880, 640, u); (folk(c, 'son', x, lerp(1090, 930, u), s, walk=.7 * math.sin(t * 9), look=.6, armR=(100, 60) if .2 < u < .55 else (12, 20)) if u < .87 else None)
    if .16 < u < .6: bubble(c, x + 60, 170, 380, 130, (x + 40, 260)); fell(c, 'Morning!', x + 60, 196, 80, it=True)
def g8(c, t, u, d):
    """The alarm."""
    g = since('port6', 'dropped'); panels(c, 780); slab(c, 830, 100, 1090, 800, INK, d=None, lw=8, rim=True) if g < -.1 else niche(c, 960, 380, 1.0, crown_=False, orb_=False, sc=False)
    if g < -.1: j = 8 * math.sin(t * 30); folk(c, 'lookout', 960 + j, 1040, 820, eyes='wide', mouth='o', armL=(130, 20), armR=(130, 20)); big(c, 'SOMEBODY', 420, 360, 150, k=out_back(t / .2), rot=-.05, col=RED, drop=PAPER); big(c, 'IS HERE!', 1510, 400, 150, k=out_back(t / .2), rot=-.02, col=RED, drop=PAPER)
    else:
        k = ease((g + .1) / .8); [folk(c, n, x + 1300 * k * k, 1080, 860, walk=.9 * math.sin(t * 14 + i), look=.8, lean=.12, eyes='wide', armL=(60, 60), armR=(60, 60)) for i, (n, x) in enumerate((('thief', 500), ('parson', 800), ('thief2', 1120)))]; sceptre(c, 640, 960, .85, .06, .6); file_(c, 1260, 900 - 200 * max(0, .5 - g), .7, .3 + 4 * max(0, .5 - g))
def g9(c, t, u, d):
    """On the floor, an eye opens."""
    g = since('port6', 'gag'); rect(c, 0, 0, W, H, INK); pool(c, 960, 640, 900, squash=.5, top=.75); slab(c, -20, 780, W + 20, H + 20, COAL, d=(0, -8), lw=6); ink(c, [(1130, 780), (1160, 600), (1400, 560), (1800, 610), (1990, 780)], COAL, d=(-16, -14), lw=9); ey = 'shut' if since('port6', 'dead') < .1 else 'wide'
    head_r(c, 'keeper', 890, 620, 200, -1.25, ey, mouth='o' if g > .1 else 'flat'); k = ease((g + .15) / .5) if g > -.15 else 0
    with At(c, 890 + 95 * 1.9 * .5 - 60 * k, 620 - 0 - 260 * k * k, 1.9, -1.25): slab(c, -92, 34 - 150 * k, 92, 92 - 150 * k, RED, d=(-5, -5), lw=6)
    if k > 0: hand(c, 830 - 60 * k, 600 - 330 * k, .8, rot=2.4, pose='pinch', sleeve=COAL, cuff=PAPER)
def g10(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 420, 560, 26, 0, 2300, INK, turn=t * .3, k=.42); j = 8 * math.sin(t * 40); bust(c, 'keeper', 420 + j, 440, 230, eyes='wide', mouth='talk', look=.4, tilt=-.1); saybig(c, 'q1', 'treason', 'TREASON!', 1240, 380, 300, rot=-.05); saybig(c, 'q1', 'murder', 'MURDER!', 1290, 740, 300, rot=-.03, drop=PAPER, col=INK, edge=PAPER)
def g11(c, t, u, d):
    """The daughter, on the parade ground."""
    day(c, (330, 200)); fortress(c, 700, 560, .8, PAPER, lit=()); ground(c, 566, PAPER); boards(c, 576, INK, 11, 1150); g = since('q2'); x = lerp(1000, 1180, ease(t / 1.2)); folk(c, 'miss', x, 1090, 860, eyes='wide', mouth='talk' if g > -.05 else 'o', armL=(130, 20), armR=(130, 20), lean=.03 * math.sin(t * 12))
    if g > -.05: bubble(c, 480, 280, 820, 330, (x - 130, 400)); fell(c, 'Treason!', 480, 250, 130, RED, sc=True); fell(c, 'The Crown is stolen!', 480, 370, 86, it=True)
# ---- the chase ----
def h1(c, t, u, d):
    """The warder on the drawbridge."""
    day(c); bricks(c, 0, 20, W, 600, INK, 8, .2); river(c, 760, t, PAPER); slab(c, 300, 690, 1700, 760, RED, d=(0, -14), lw=9); [line(c, [(300, 700), (180, -20)], 14, INK), line(c, [(1700, 700), (1820, -20)], 14, INK)]; g = since('run1', 'fired'); f = since('run1', 'fell'); k = ease((f + .1) / .4) if f > -.1 else 0; z = since('run1', 'ran'); 
    if k < 1: folk(c, 'warder', 1370 - 60 * k, 720, 500, lean=1.35 * k * k, eyes='wide' if g > 0 else 'dot', armL=(80, 20), armR=(80, 20), mouth='o' if g > 0 else 'flat')
    else: c.save(); c.translate(1300, 706); c.rotate(1.45); folk(c, 'warder', 0, 0, 470, eyes='shut', armL=(20, 10), armR=(20, 10)); c.restore()
    kk = ease((z + .2) / 1.0) if z > -.2 else 0; a = folk(c, 'parson', lerp(560, 2200, kk), 720, 640, look=.8, armR=(82, 8), walk=.8 * math.sin(t * 13) * (kk > 0), eyes='slit', lean=.06); pistol(c, a[1][0] + 92, a[1][1] - 34, .62, 0, fire=max(0, 1 - g / .25) if g > 0 else 0); folk(c, 'thief2', lerp(300, 1950, kk), 720, 600, look=.8, walk=.8 * math.sin(t * 13 + 1) * (kk > 0), armR=(30, 60), eyes='wide')
    if 0 < g < .7: big(c, 'BANG!', 900, 230, 200, rot=-.05, k=out_back(min(1, g / .15)))
    saylabel(c, 'run1', 'missed', 'MISSED', 1500, 170, 90, rot=.04)
def h2(c, t, u, d):
    plan(c, t); trace(c, WAYOUT, clamp(.12 + .80 * u), 16, dash=None)
def runner(c, name, x, y, s, t, **k): folk(c, name, x, y - 26 * abs(math.sin(t * 9)), s, walk=1.0 * math.sin(t * 13), lean=k.pop('lean', .12), armL=(50 + 26 * math.sin(t * 13), 70), armR=(50 - 26 * math.sin(t * 13), 70), look=.8, **k)
def wharf(c, t, v=0):
    day(c); [slab(c, x, 300 - 40 * (i % 3), x + 210, 640, PAPER, d=(-14, -10), lw=7) or [rect(c, x + 40 + 70 * q, 380, x + 74 + 70 * q, 440, INK) for q in range(2)] for i in range(12) for x in [((i * 236 - v) % 2832) - 400]]; river(c, 840, t, PAPER); slab(c, -20, 640, W + 20, 850, PAPER, d=(0, -14), lw=9); [line(c, [(((i * 170 - v) % 2210) - 120, 650), (((i * 170 - v) % 2210) - 160, 846)], 5, INK) for i in range(13)]; [slab(c, x - 26, 780, x + 26, 900, RED, d=(-9, -7), lw=7) for i in range(4) for x in [((i * 640 - v) % 2560) - 200]]
def h3(c, t, u, d):
    v = t * 700; wharf(c, t, v); runner(c, 'captain', 980 + 60 * u, 830, 680, t, eyes='dot'); runner(c, 'son', 470, 830, 640, t + .1, eyes='dot'); saylabel(c, 'run3', 'beckman', 'CAPTAIN BECKMAN', 1500, 130, 64, rot=.015); [line(c, [(x, y), (x - 200, y)], 7, INK) for x, y in ((420, 300), (300, 420), (720, 380))]
def h4(c, t, u, d):
    """It took a moment to go off."""
    g = since('run3', 'go'); k = since('run3', 'ducked'); q = ease((k + .12) / .16) if k > -.12 else 0; rect(c, 0, 0, W, H, RED); halftone(c, 'daytop2', lambda X, Y: .6 * np.clip(np.hypot(X - 960, Y - 460) / 1150, 0, 1), INK, 17); f = max(0, 1 - max(0, k) / .3) if k > 0 else 0
    if f > 0: line(c, [(1010, 372), (W + 50, 372)], 14, PAPER)
    bust(c, 'captain', 1420 + 90 * q, 400 + 360 * q, 180, look=-.6, eyes='wide', tilt=.35 * q, mouth='o'); bust(c, 'parson', 300, 420, 190, look=.7, eyes='slit', beard=False, armR=(6, 4), armL=(8, 4)); pistol(c, 760, 400, 1.15, 0, fire=f); hand(c, 610, 480, .8, rot=1.3, pose='grip', sleeve=INK)
    if g > -.1 and k < -.12: [dot(c, 760 + 34 * i, 210, 13, PAPER) for i in range(1 + int((t * 4) % 4))]; put(c, 'CLICK', 620, 240, 90, PAPER, font='Anton')
def h5(c, t, u, d):
    """A captain, a clergyman, a crown."""
    wharf(c, t); j = math.sin(t * 9); folk(c, 'parson', 700 + 30 * j, 850, 720, lean=.12 + .05 * j, look=.7, armR=(86, 10), armL=(20, 40), beard=False, eyes='slit', mouth='flat', walk=.4); folk(c, 'captain', 1240 + 30 * j, 850, 720, flip=True, lean=-.12 + .05 * j, look=.7, armR=(86, 10), armL=(20, 40), eyes='slit', walk=.4); crown(c, 970 + 34 * j, 420, .9, .16 * j, flat_=1, lost=u > .35)
    r = random.Random(6)
    for i in range(9): q = ((t * .8 + i / 9) % 1); x = 970 + (i - 4) * 90 * q * 1.4; y = 430 - 190 * q + 620 * q * q; (jewel if i % 2 else lambda c, x, y, r, col: disc(c, x, y, r, col, lw=4))(c, x, y, 17, (PAPER, RED)[i % 2])
def h6(c, t, u, d):
    rect(c, 0, 0, W, H, INK); pool(c, 960, 430, 1000, top=.75); g = since('q3', 'crown'); folk(c, 'warder', 430, 1160, 930, look=.5, armR=(60, 30)); folk(c, 'captain', 1500, 1160, 930, flip=True, look=.5, armR=(60, 30)); bust(c, 'blood', 960, 450, 165, mouth='talk' if math.sin(t * 15) > 0 and since('q3') > 0 and NOW[0] < S1('q3') else 'smile', eyes='slit', tilt=.05, armL=(8, -20), armR=(8, -20)); saybig(c, 'q3', 'gallant', 'A GALLANT ATTEMPT', 960, 190, 120, rot=-.015)
    if g > -.1: crown(c, 960, 830, .72 * popin('q3', 'crown'), flat_=1, lost=True)
def h7(c, t, u, d):
    """Found."""
    paperroom(c); folk(c, 'thief2', 800, 1100, 980, eyes='shut', mouth='flat', armL=(120, 40), armR=(120, 40), long_=False, look=0); k = ease((t - .3) / .5); x, y = lerp(850, 1330, k), lerp(780, 420, k); orb(c, x, y, lerp(.9, 1.2, k), .3 * (1 - k)); hand(c, x + 90, y + 110, 1.0, rot=-.7, pose='pinch', sleeve=RED); label(c, 'FOUND', 1500, 760, 90, rot=.04, col=PAPER, paper=RED) if k > .9 else None
def h8(c, t, u, d):
    """The pole of a cart."""
    day(c); ground(c, 840, PAPER); boards(c, 850, INK, 11); g = since('run5', 'knocked'); k = ease((g + .1) / .6) if g > -.1 else 0; hx = lerp(-100, 760, clamp(t / max(.5, A('run5', 'knocked') - a0_('h8')))) + 900 * k * k
    with At(c, 1500, 900, 1): line(c, [(-520, -330), (60, -230)], 30, INK); line(c, [(-520, -330), (60, -230)], 18, PAPER); slab(c, 0, -330, 420, -190, RED, d=(-12, -12), lw=9); ring(c, 220, -110, 110, 26, INK); ring(c, 220, -110, 110, 13, PAPER); [line(c, [(220, -110), (220 + math.cos(a) * 105, -110 + math.sin(a) * 105)], 9, INK) for a in [i * math.pi / 4 for i in range(8)]]; [disc(c, 90 + 90 * i, -370, 60, PAPER, 44, lw=7) for i in range(4)]
    horse(c, hx, 920, 1.0, t, 1, COAL, rider=saddle('lookout', eyes='wide') if k <= 0 else None)
    if k > 0: folk(c, 'lookout', 1000 - 240 * k, 760 + 190 * k - 260 * math.sin(math.pi * k), 520, lean=-1.5 * k, eyes='wide', mouth='o', armL=(130, 20), armR=(130, 20)); (big(c, 'OOF', 480, 260, 230, rot=-.07, k=out_back(min(1, max(.01, g / .2)))) if g > 0 else None)
def a0_(n): return next(a for a, f in SHOTS_b if f.__name__ == n)
def h9(c, t, u, d):
    """What fell off."""
    rect(c, 0, 0, W, H, PAPER); r = random.Random(9); [ink(c, [(x, y), (x + 170, y - 12), (x + 190, y + 80), (x + 10, y + 92)], PAPER, d=(-8, -8), lw=5) for j in range(11) for i in range(11) for x, y in [(-120 + 196 * i + 90 * (j % 2), 10 + 100 * j)]]; pts = along([(-60, 860), (420, 660), (900, 640), (1300, 420), (1990, 240)], 15)
    for i, (x, y) in enumerate(pts):
        if i / 15 < u * 1.7: (jewel(c, x, y + 30 * math.sin(i * 2), 26 + 8 * (i % 3), RED) if i % 3 else disc(c, x, y, 26, GOLD if i % 2 else PAPER, lw=6))
    x = lerp(-300, 2100, u); flat(c, [(x + a, 300 + b) for a, b in ((-200, 0), (-60, -110), (140, -90), (260, 40), (300, 700), (-260, 760))], INK, True) if False else tint(c, [(x + a, 300 + b) for a, b in ((-200, 0), (-60, -110), (140, -90), (260, 40), (300, 700), (-260, 760))], INK, 'dots', .34, 12, True)
def h10(c, t, u, d):
    """The woman with the broom."""
    day(c); bricks(c, 0, 20, W, 700, INK, 4, .18); ground(c, 800, PAPER); boards(c, 810, INK, 11); g = on('run7', 'pearl', d=.6, lead=-.3); q = 24 * math.sin(t * 5) * (1 - g); a = folk(c, 'broom', 760, 1040, 860, look=.5, armR=(34, 46), armL=(26, 60), eyes='wide' if g > .3 else 'dot', mouth='o' if g > .3 else 'smile')
    with At(c, 960 + q, 560, 1, -.35 + q * .004): slab(c, -13, -330, 13, 270, PAPER, d=(-5, 0), lw=7); ink(c, [(-44, 260), (44, 260), (110, 460), (-110, 460)], GOLD, smooth=False, d=(-12, 0), lw=7); [line(c, [(-70 + 28 * i, 450), (-30 + 12 * i, 270)], 4, INK) for i in range(6)]
    k = ease(g); rays(c, 1420, 520, 13, 60, 60 + 230 * k, RED, k=.4, turn=t * .1) if k > 0 else None; disc(c, 1420, lerp(960, 520, k), 40 + 50 * k, PAPER, lw=8, d=(-10 - 14 * k, -9 - 13 * k)); saylabel(c, 'run7', 'pearl', 'THE GREAT PEARL', 1420, 200, 70, rot=.02)
def h11(c, t, u, d):
    """The barber's boy."""
    day(c); ground(c, 800, PAPER); slab(c, 160, 100, 620, 800, INK, d=(-14, -12), lw=9); window(c, 390, 170, 330, 330); c.save(); c.translate(760, 90); [slab(c, -26, 60 * i, 26, 60 * i + 60, (RED, PAPER)[i % 2], d=(-7, 0), lw=6) for i in range(9)]; dot(c, 0, -14, 32, GOLD); c.restore(); put(c, 'BARBER', 390, 610, 90, PAPER, font='Anton'); folk(c, 'boy', 1050, 1040, 760, look=.5, armR=(70, 60), eyes='wide', mouth='o'); rays(c, 1440, 430, 14, 80, 250, RED, k=.4, turn=t * .12); jewel(c, 1440, 430, 92, PAPER); saylabel(c, 'run7', 'diamond', 'A GREAT DIAMOND', 1440, 170, 70, rot=-.02)
def h12(c, t, u, d):
    """Two hands, and a cushion."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 520, 900, top=.8); k = ease((t - .2) / .7); ink(c, [(560, 760), (500, 660), (600, 610), (960, 640), (1320, 610), (1420, 660), (1360, 760), (1400, 850), (960, 830), (520, 850)], RED, d=(-20, -18), lw=10); [ink(c, [(x, 660), (x - 26 * s_, 740), (x + 4 * s_, 790), (x + 30 * s_, 740)], GOLD, d=None, lw=6) for x, s_ in ((500, 1), (1420, -1))]; y = lerp(200, 596, k); disc(c, 800, y, 74, PAPER, lw=8, d=(-22, -20)); jewel(c, 1120, y, 80, PAPER); q = lerp(0, 90, k); hand(c, 800 - 40 - q * 2, y - 90 - q, .85, rot=2.6, pose='pinch', sleeve=COAL); hand(c, 1120 + 40 + q * 2, y - 90 - q, .85, rot=-2.6, pose='pinch', sleeve=PAPER, flip=True); saybig(c, 'run7', 'back', 'GIVEN BACK', 960, 250, 170, rot=-.02) if k > .95 else None
q = A
SHOTS_b = [(S0('kids1') - .55, r4), (S0('kids2') - .08, e2), (S0('kids3') - .08, e3), (S0('kids4') - .08, e4), (q('kids4', 'parson') - .15, e5), (S0('early1') - .55, r5), (S0('early2') - .08, f2), (S0('early3') - .08, f3), (q('early3', 'and', 1) - .1, f4), (q('early3', 'it') - .12, f5), (S0('early4') - .12, f6),
 (S0('early5') - .08, f7), (q('early5', 'he', 2) - .1, f8), (S0('early6') - .1, f9), (q('early6', 'theres') - .1, f10),
 (S0('port1') - .3, g1), (q('port1', 'so', 2) - .1, g2), (S0('port2') - .08, g3), (S0('port3') - .08, g4), (S0('port4') - .08, g5), (q('port4', 'but') - .1, g6), (S0('port5') - .08, g7), (S0('port6') - .08, g8), (q('port6', 'and', 2) - .1, g9), (S0('q1') - .1, g10), (S0('port7') - .08, g11),
 (S0('run1') - .1, h1), (S0('run2') - .08, h2), (S0('run3') - .08, h3), (q('run3', 'so') - .1, h4), (S0('run4') - .08, h5), (q('run4', 'and', 3) - .1, h6), (S0('run5') - .08, h7), (q('run5', 'and') - .1, h8), (S0('run6') - .08, h9), (S0('run7') - .08, h10), (q('run7', 'a', 2) - .1, h11), (q('run7', 'it') - .1, h12)]
TURNS_b = dict(e3='ink', e5='left', f2='left', f6='left', g1='ink', g3='up', g5='down', h1='ink', h2='down', h4='left', h7='left', h9='up')
BARE_b = []
