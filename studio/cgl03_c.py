"""CL03, last part: the King, the pay, the host, the thumb."""
from cgl03_base import *
from cgl03_a import *
from cgl03_b import oval, wharf
def r6(c, t, u, d):
    def P(c): folk(c, 'king', 1330, 830, 640, armR=(50, 60)); spaniel(c, 1560, 800, .8, t, True); crown(c, 1330, 262, .34)
    book(c, t, 6, [('In Trouble,', 'trouble', 1), ('Ask for', 'ask', 1), ('the Host', 'host', 1)], P, 'king1')
def cellroom(c):
    rect(c, 0, 0, W, H, INK); bricks(c, 0, 20, W, 800, k=.24); slab(c, 820, 90, 1100, 330, PAPER, d=None, lw=9); [line(c, [(x, 90), (x, 330)], 20, INK) for x in (890, 960, 1030)]; tint(c, [(820, 330), (1100, 330), (1500, 1080), (420, 1080)], PAPER, 'dots', .16, 13); ground(c, 840)
def i1(c, t, u, d):
    """Not a word."""
    cellroom(c); g = on('king2', 'only', d=.3); slab(c, 820, 760, 1100, 790, PAPER, d=(0, -8), lw=7); folk(c, 'blood', 960, 1090, 820, eyes='shut' if g <= 0 else 'slit', mouth='flat' if g <= 0 else 'smile', armL=(14, -60), armR=(14, -60)); folk(c, 'warder', 380, 1140, 860, look=.6, armR=(64, 30), mouth='talk' if math.sin(t * 15) > 0 and g <= 0 else 'flat'); folk(c, 'man2', 1560, 1140, 860, flip=True, look=.6, armR=(64, 30), mouth='flat')
    if g <= 0: [big(c, '?', x, y + 10 * math.sin(t * 4 + x), 190) for x, y in ((600, 280), (1330, 300))]
    else: bubble(c, 470, 170, 620, 150, (850, 330)); fell(c, 'The King, please.', 470, 194, 78, it=True)
def i2(c, t, u, d):
    """The Duke, who has met him."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'duk', lambda X, Y: .7 * np.clip(np.hypot(X - 700, Y - 430) / 1000, 0, 1), INK, 17); talk = since('q4') > -.05 and NOW[0] < S1('q4'); bust(c, 'duke', 640, 420, 230, look=.3, mouth='talk' if talk and math.sin(t * 16) > 0 else 'flat', eyes='slit' if u > .4 else 'dot'); label(c, 'THE DUKE OF ORMOND', 640, 840, 56, rot=-.015); (saylabel(c, 'king2', 'yes', 'THE KING SAID YES?', 1390, 400, 72, rot=.03) if since('q4') < -.1 else None)
    if since('q4') > -.1: k = popin('q4'); paperslip(c, 1400, 420, 800, 560, ['/no King would wish', '/to see a malefactor,', '!but with intention', '!to pardon him'], rot=.03, size=78, k=k)
def bow(c, name, x, y, s, k, **kw): folk(c, name, x, y, s, lean=.55 * k, **kw)
def i3(c, t, u, d):
    court(c, t, armL=(20, 30), armR=(20, 30)); k = .5 - .5 * math.cos(min(1, t / 1.6) * 2 * math.pi); bow(c, 'blood', 440, 1080, 860, k, look=.6, armR=(50, 40), mouth='smile'); spaniel(c, 1290, 1010, .85, t, True); g = since('king3', 'crown'); h = since('king3', 'duke')
    if g > -.1: crown(c, 1560, 300, .62 * popin('king3', 'crown'), flat_=1, lost=True)
    if h > -.1: 
        with At(c, 1650, 560, .8 * popin('king3', 'duke')): bust(c, 'duke', 0, 0, 90, eyes='slit')
def reeds(c, x0, x1, y, t, n=20, h=420, sd=2, col=INK):
    r = random.Random(sd)
    for i in range(n):
        x = lerp(x0, x1, (i + r.random()) / n); b = 14 * math.sin(t * 1.3 + i); hh = h * r.uniform(.7, 1.1) * (.42 if 210 < x < 470 else 1); line(c, [(x, y), (x + b * .4, y - hh * .5), (x + b, y - hh)], 13, col, smooth=True); (line(c, [(x + b, y - hh), (x + b * 1.05, y - hh - 60)], 26, RED if i % 5 == 0 else col) if i % 2 else None)
def swimmer(c, x, y, s, t, glow=0):
    if glow > 0: rays(c, x, y - 60 * s, 18, 60, 60 + 520 * glow, GOLD, k=.42, turn=t * .06)
    c.save(); c.rectangle(0, 0, W, y + 24 * s); c.clip(); bust(c, 'king', x, y - 90 * s, 86 * s, look=-.3, eyes='shut' if math.sin(t * 1.5) > .3 else 'dot'); crown(c, x, y - 196 * s, .36 * s); c.restore(); [line(c, [(x + k * 130 * s, y + 20 * s), (x + k * 60 * s, y + 34 * s), (x, y + 26 * s)], 9, INK, smooth=True) for k in (-1, 1)]; k = math.sin(t * 2.4); line(c, [(x + 90 * s, y + 20 * s), (x + 190 * s, y - (60 + 50 * k) * s), (x + 280 * s, y + 10 * s)], 40 * s, INK, smooth=True); line(c, [(x + 90 * s, y + 20 * s), (x + 190 * s, y - (60 + 50 * k) * s), (x + 280 * s, y + 10 * s)], 28 * s, PAPER, smooth=True)
def i4(c, t, u, d):
    """Battersea, he says."""
    day(c, (1580, 180)); river(c, 480, t, PAPER, 6); swimmer(c, 1240, 660, 1.0, t); bust(c, 'blood', 330, 640, 150, look=.8, eyes='slit', mouth='flat', armR=(8, 6)); hand(c, 500, 800, .8, rot=1.3, pose='grip', sleeve=INK); pistol(c, 650, 730, 1.1, -.08); reeds(c, -20, 760, 1000, t, 17, 560); label(c, 'SO HE SAID', 1000, 150, 70, rot=-.02)
def i5(c, t, u, d):
    day(c); river(c, 480, t, PAPER, 6); swimmer(c, 1240, 640, 1.25, t, ease(t / .6)); bust(c, 'blood', 330, 640, 150, look=.2, eyes='shut', mouth='o', armL=(10, 8), armR=(10, 8), tilt=-.14); reeds(c, -20, 640, 1000, t, 13, 520); saylabel(c, 'king4', 'majesty', 'SO MUCH MAJESTY', 1240, 130, 84, rot=-.02, col=INK, paper=GOLD)
def i6(c, t, u, d):
    """The same hands as at dinner."""
    rect(c, 0, 0, W, H, RED); rays(c, 960, 400, 22, 0, 1500, INK, turn=t * .04, k=.35); q = .05 * math.sin(t * 3); glove(c, 872, 540, 1.55, rot=.12 + q, pose='pray', cuff=INK); glove(c, 1048, 540, 1.55, rot=-.12 - q, pose='pray', flip=True, cuff=INK); saylabel(c, 'king5', 'grace', 'AMEN', 960, 120, 96)
def i7(c, t, u, d):
    """His friends."""
    rect(c, 0, 0, W, H, INK); halftone(c, 'fr', lambda X, Y: .5 * np.clip(1 - np.hypot(X - 960, Y - 380) / 900, 0, 1), RED); r = random.Random(4); n = int(8 + 34 * clamp(t / 1.6)); P_ = sorted([(r.uniform(0, W), r.uniform(330, 700)) for _ in range(42)], key=lambda p: p[1])
    for i, (x, y) in enumerate(P_[:n]):
        s = .5 + (y - 300) / 700
        with At(c, x, y, s): ink(c, [(-150, 420), (-130, 170), (-60, 110), (60, 110), (130, 170), (150, 420)], INK, d=(-12, -9), lw=6); disc(c, 0, 30, 84, INK, 96, lw=6); [flat(c, [(k * 34 - 20, 20 - k * 6), (k * 34 + 20, 20 + k * 6), (k * 34 + 15, 36), (k * 34 - 15, 36)], PAPER) for k in (-1, 1)]; brimhat(c, 92, INK, RED if i % 3 == 0 else PAPER)
    bust(c, 'blood', 960, 560, 170, eyes='shut' if math.sin(t * 2) > .9 else 'slit', mouth='smile')
def i8(c, t, u, d):
    """A compliment, and a threat."""
    rect(c, 0, 0, W, H, INK); rect(c, 960, 0, W, H, RED); g = since('king5', 'threat'); k = ease((since('king5', 'compliment') + .15) / .3)
    glove(c, 480, lerp(1300, 500, k), 1.9, rot=.12, pose='pinch'); 
    if k > .9: line(c, [(500, 330), (520, 470)], 10, GOLD); [disc(c, 498 + math.cos(a) * 46, 260 + math.sin(a) * 46, 30, PAPER, lw=5) for a in [i * math.pi / 3 + .1 * math.sin(t * 2) for i in range(6)]]; disc(c, 498, 260, 26, GOLD, lw=5)
    kk = ease((g + .15) / .25) if g > -.15 else 0; j = 7 * math.sin(t * 30) * (kk >= 1); (glove(c, 1440 + j, lerp(1300, 500, kk), 2.0, rot=-.05, pose='fist', flip=True, cuff=INK), label(c, 'A THREAT', 1440, 840, 76, rot=.02)) if kk > 0 else None; label(c, 'A COMPLIMENT', 480, 840, 76, rot=-.02) if k > .9 else None
def i9(c, t, u, d):
    g = since('q5'); talk = g > -.05 and NOW[0] < S1('q5'); rect(c, 0, 0, W, H, INK); halftone(c, 'kg', lambda X, Y: .55 * np.clip(1 - np.hypot(X - 960, Y - 400) / 900, 0, 1), GOLD); z = 1 + .12 * u
    with Cam(c, z, 960, 420): bust(c, 'king', 960, 520, 205, look=-.2 + .1 * math.sin(t), eyes='slit' if talk or g > 0 else 'dot', mouth='talk' if talk and math.sin(t * 15) > 0 else 'flat', armL=(8, 6), armR=(8, 6)); crown(c, 960, 292, .66)
def i10(c, t, u, d):
    g = since('q6'); talk = g > -.05 and NOW[0] < S1('q6'); rect(c, 0, 0, W, H, RED); halftone(c, 'bl', lambda X, Y: .6 * np.clip(np.hypot(X - 960, Y - 430) / 1050, 0, 1), INK, 17); k = ease((NOW[0] - S1('q6')) / .5); bust(c, 'blood', 960, 420 + 90 * k, 235, look=.1, eyes='shut' if k > .3 else 'slit', mouth='talk' if talk and math.sin(t * 15) > 0 else 'smile', tilt=.16 * k, armL=(8, 6), armR=(30, 118))
# ---- rule 7 ----
def r7(c, t, u, d):
    def P(c): archdoor(c, 1210, 800, .80, .8); folk(c, 'blood', 1470, 810, 540, look=.4, walk=.5 * math.sin(t * 6), armR=(18, 30), armL=(20, 30)); [purse(c, x, 760, .42, None) for x in (1390, 1570, 1640)]
    book(c, t, 7, [('Never Leave', 'never', 1), ('with Less', 'less', 1), ('than You', 'than', 1), ('Came With', 'came', 1)], P, 'pay1')
def j2(c, t, u, d):
    night(c, 960, 450, 950, .8); k = ease(t / .3); paperslip(c, 700, 440, 900, 800, ['Pardon', '/for all the', '!Treasons,', '!Murders,', '!Felonies,', '/by him alone or', '/together with others'], rot=lerp(.25, -.025, k), size=74, seal=True); g = on('pay2', 'land', d=.35); z = on('pay2', 'five', d=.35)
    if g > 0:
        with At(c, 1500, 270, g, .04): sheet(c, 0, 0, 560, 360); [line(c, [(-240, -60 + 80 * i + 16 * math.sin(i)), (0, -80 + 74 * i), (240, -50 + 84 * i)], 6, INK, smooth=True) for i in range(3)]; put(c, 'HIS LAND', 0, -100, 72, INK, font='Anton')
    if z > 0: purse(c, 1500, 690, 1.35 * out_back(z), '£500')
def j3(c, t, u, d):
    """A story people tell."""
    court(c, t, eyes='dot', look=-.5, armL=(70, 14), armR=(12, 10), mouth='o'); folk(c, 'blood', 400, 1080, 860, look=.6, eyes='wide'); [ink(c, [(960 + k * 95, 760), (960 + k * 175, 770), (960 + k * 160, 860), (960 + k * 110, 850)], PAPER, d=(-6, -4), lw=6) for k in (-1, 1)]; bubble(c, 520, 130, 560, 140, (850, 330)); fell(c, 'Steal my crown.', 520, 154, 76, it=True); g = since('pay3', 'evidence'); (stamp(c, 'NO EVIDENCE', 1130, 520, 200, RED if False else PAPER, k=clamp((g + .1) / .18), rot=-.1) if g > -.1 else None)
def manowar(c, x, y, s=1.0, t=0, flip=False, flag=RED):
    with At(c, x, y + 8 * math.sin(t * 1.4 + x), s, .02 * math.sin(t + x), -s if flip else s):
        [line(c, [(q, -100), (q, -560)], 13, PAPER) for q in (-150, 20, 180)]
        for q in (-150, 20, 180): [ink(c, [(q - w, y0), (q + w, y0), (q + w * .9 + 26, y0 + h * .5), (q + w, y0 + h), (q - w, y0 + h), (q - w * .8 + 20, y0 + h * .5)], PAPER, d=(-10, -8), lw=6) for y0, w, h in ((-530, 56, 110), (-405, 74, 130), (-262, 86, 130))]
        flat(c, [(20, -600), (120, -580), (20, -556)], flag); ink(c, [(-330, -130), (-260, -100), (240, -110), (330, -190), (320, -40), (240, 30), (-250, 30)], COAL, smooth=False, d=(-14, -10), lw=8); [slab(c, -220 + 72 * i, -66, -190 + 72 * i, -34, RED, d=None, lw=4) for i in range(7)]
def j4(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c, 40); halftone(c, 'war', lambda X, Y: .5 * np.clip(1 - np.abs(Y - 640) / 300, 0, 1), RED); manowar(c, 480, 740, .92, t); manowar(c, 1450, 740, .92, t, True, GOLD); river(c, 690, t); q = (t * 1.1) % 1; (rays(c, 870, 660, 9, 10, 130 * (1 - q), RED, k=.6), dot(c, 870, 660, 46 * (1 - q), PAPER)) if q < .5 else None; [disc(c, 900 + 110 * i + 60 * q, 610 - 60 * math.sin(q * 3) - 30 * i, 40 * (.5 + q), PAPER, lw=5) for i in range(2) if q > .3]; saylabel(c, 'pay4', 'dutch', 'ENGLAND V. THE DUTCH', 960, 110, 70, rot=-.01)
def j5(c, t, u, d):
    """The plotters round their candle; and he knows them all."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 600, 760, top=.8); P_ = [('man2', 380, 1080), ('thief', 700, 1040), ('blood', 1000, 1030), ('man1', 1290, 1040), ('man3', 1600, 1080)]; [folk(c, n, x, y, 800, eyes='slit', look=.7 if x < 960 else -.7, mouth='smile' if n == 'blood' else 'flat', armL=(20, 80), armR=(20, 80)) for n, x, y in P_]; ink(c, [(240, 800), (1680, 800), (1840, 1120), (80, 1120)], COAL, smooth=False, d=(0, -14), lw=9); candle(c, 960, 850, 1.5, t); g = on('pay4', 'knew', d=.3); (ring(c, 1000, 1030 - 838 * .8, 150, 14, GOLD) if g > 0 else None)
def j6(c, t, u, d):
    """Talking, all winter."""
    paperroom(c); window(c, 960, 100, 300, 380, lit=False); r = random.Random(3); c.save(); c.rectangle(810, 100, 300, 380); c.clip(); [dot(c, 810 + (r.uniform(0, 300) + 20 * math.sin(t + i)) % 300, 100 + (r.uniform(0, 380) + t * 60) % 380, 6, PAPER) for i in range(30)]; c.restore(); line(c, [(960, 100), (960, 480)], 9, PAPER); g = since('pay4', 'talking') > -.1
    folk(c, 'blood', 460, 1120, 880, look=.7, mouth='talk' if math.sin(t * 15) > -.2 else 'smile', armR=(60 + 14 * math.sin(t * 5), 40)); folk(c, 'clerk', 1500, 1120, 820, flip=True, look=.5, armR=(30, 70)); slab(c, 1030, 720, 1420, 760, COAL, d=(0, -8), lw=7); [slab(c, x, 760, x + 26, 1080, COAL, d=(-6, 0), lw=6) for x in (1060, 1360)]; q = math.sin(t * 16); n = int(3 + 13 * u); [box(c, 1160 + 10 * math.sin(i * 3), 716 - 15 * i, 210, 13, PAPER, .05 * math.sin(i * 2), d=None, lw=4) for i in range(n)]; y = 716 - 15 * n; line(c, [(1210 + 14 * q, y), (1290 + 14 * q, y - 130)], 10, INK); brush(c, [(1240 + 14 * q, y - 50), (1300 + 14 * q, y - 150), (1330 + 14 * q, y - 240)], 40, RED)
    if t > .5: [bubble(c, 700, 190, 330, 130, (560, 330)), fell(c, 'and then...', 700, 212, 66, it=True)]
def j7(c, t, u, d):
    """Some go in, some come home."""
    rect(c, 0, 0, W, H, INK)
    def left(): night(c, 480, 430, 700, .6); bricks(c, 30, 30, 940, 800, k=.2); folk(c, 'warder', 280, 1080, 820, look=.5, armR=(50, 40)); folk(c, 'man1', 660, 1080, 800, look=-.3, armL=(10, 60), armR=(10, 60), mouth='frown'); chain_(c, 560, 700, 760, 700, 8)
    def right(): day(c, (1650, 170)); river(c, 640, t, PAPER, 3); slab(c, 930, 780, W, H, PAPER, d=(0, -12), lw=8); [folk(c, n, x, 1050, 760, look=.4, mouth='smile', walk=.4 * math.sin(t * 7), armR=(120 + 14 * math.sin(t * 6), 20)) for n, x in (('man2', 1260), ('thief', 1600))]
    k = on('pay5', 'others', d=.3); panel(c, [(30, 30), (985, 30), (925, H - 30), (30, H - 30)], left); (panel(c, [(1005 + 900 * (1 - k), 30), (W - 30 + 900 * (1 - k), 30), (W - 30 + 900 * (1 - k), H - 30), (945 + 900 * (1 - k), H - 30)], right) if k > 0 else None)
def j8(c, t, u, d):
    """Forgiven? Hired."""
    rect(c, 0, 0, W, H, RED); rays(c, 960, 470, 24, 0, 1600, INK, turn=t * .04, k=.35); g = since('pay5', 'hired'); k = ease(t / .5); hand(c, lerp(200, 760, k), 610, 1.25, rot=1.35, pose='pinch', sleeve=COAL, cuff=PAPER); glove(c, lerp(1800, 1250, k), 620, 1.5, rot=-1.45, pose='open', flip=True, cuff=INK); purse(c, 960, 620, 1.1, '£500') if k > .9 else purse(c, lerp(400, 960, k), 620, 1.1, '£500'); stamp(c, 'HIRED', 960, 210, 200, PAPER, k=clamp((g + .1) / .18), rot=-.06) if g > -.1 else None
def j9(c, t, u, d):
    """Evelyn at dinner."""
    panels(c, 760); [folk(c, n, x, 1160, 860, look=l, armL=(30, 70), armR=(30, 70), eyes=e, mouth=m) for n, x, l, e, m in (('diarist', 420, .6, 'wide', 'o'), ('duke', 800, .3, 'dot', 'flat'), ('blood', 1180, -.2, 'slit', 'smile'), ('king', 1550, -.4, 'dot', 'smile') if False else ('man3', 1550, -.4, 'dot', 'smile'))]; tablecloth(c, 150, 1770, 690, 420); plate(c, 960, 702, 1.25, bird); [goblet(c, x, 706, 1.0) for x in (640, 1300, 1700, 250)]; [candle(c, x, 700, 1.25, t) for x in (780, 1160)]; g = since('pay6', 'blood'); (label(c, 'JOHN EVELYN', 420, 170, 60, rot=-.02), ring(c, 1180, 1160 - 838 * .86, 170, 12, GOLD) if g > 0 else None)
def j10(c, t, u, d):
    g = since('q7', 'villainous'); talk = since('q7') > -.05 and NOW[0] < S1('q7'); rect(c, 0, 0, W, H, INK)
    def left(): paperroom(c); bust(c, 'diarist', 480, 420, 205, look=.8, eyes='wide', mouth='talk' if talk and math.sin(t * 15) > 0 else 'flat')
    def right(): rect(c, 0, 0, W, H, RED if g > -.1 else COAL); (rays(c, 1430, 430, 20, 0, 1200, INK, k=.4, turn=t * .1) if g > -.1 else None); bust(c, 'blood', 1430, 420, 215 + (26 * ease((g + .1) / .2) if g > -.1 else 0), look=-.7, eyes='slit', mouth='smile')
    panel(c, [(30, 30), (985, 30), (925, H - 30), (30, H - 30)], left); panel(c, [(1005, 30), (W - 30, 30), (W - 30, H - 30), (945, H - 30)], right)
# ---- the host ----
def bandage(c, q): slab(c, -100 * q, -930 * q, 100 * q, -872 * q, PAPER, d=(-6 * q, -6 * q), lw=5 * q); jewel(c, 50 * q, -900 * q, 13 * q, RED, False)
def k1(c, t, u, d):
    paperroom(c); g = on('host1', 'reward', d=.35); a = since('host1', 'three'); slab(c, 500, 420, 820, 960, RED, d=(-14, -12), lw=9); folk(c, 'keeper', 660, 1060, 740, xtra=bandage, mouth='smile', armL=(20, 60), armR=(20, 60)); folk(c, 'miss', 330, 1090, 740, look=.6, armR=(60, 30)); folk(c, 'wife', 1000, 1090, 730, look=-.6, armL=(60, 30))
    if g > 0: paperslip(c, 1480, 420, 620, 620, ['A Promise', '/to pay', '!£200' if a < -.1 else '!£200? £300?', '/to Mr. Edwards'], rot=.03, size=84, k=out_back(g), seal=True)
def k2(c, t, u, d):
    """Waiting."""
    paperroom(c); v = t * 1.1; window(c, 960, 100, 340, 420, lit=int(v) % 2 == 0); slab(c, 820, 470, 1100, 960, RED, d=(-14, -12), lw=9); folk(c, 'keeper', 960, 1070, 720, mouth='flat', eyes='shut' if int(t * 1.7) % 3 == 0 else 'dot', look=.3 * math.sin(t), armL=(16, 60), armR=(16, 60)); web_(c, 1240, 520, 90 + 60 * u) if u > .4 else None
    for i in range(int(8 * u) + 1): box(c, 1560 + 16 * math.sin(i * 3), 840 - 24 * i, 260, 20, PAPER, .06 * math.sin(i * 2), d=None, lw=5)
    label(c, 'NOTHING YET', 400, 300, 76, rot=-.03)
def k3(c, t, u, d):
    """Sold, for half."""
    night(c, 960, 450, 950, .8); g = since('host2', 'half'); k = ease((g + .1) / .25) if g > -.1 else 0
    for s_ in (-1, 1):
        c.save(); c.translate(960 + s_ * 170 * k, 430 + 60 * k); c.rotate(s_ * .10 * k); z = [(8 * math.sin(i * 2.4), -330 + 66 * i) for i in range(11)]; ink(c, z + [(s_ * 420, 330), (s_ * 420, -330)], PAPER, smooth=False, d=(-10, -8) if k > 0 else None, lw=7); c.new_path(); poly(c, z + [(s_ * 420, 330), (s_ * 420, -330)]); c.clip(); fell(c, 'A Promise', 0, -190, 110, sc=True); fell(c, '£200', 0, 40, 210, RED, sc=True); fell(c, 'to Mr. Edwards', 0, 190, 88, it=True); c.restore()
    if k > .9: purse(c, 1640, 720, .8, '£100')
def k4(c, t, u, d):
    """The chapel."""
    rect(c, 0, 0, W, H, INK); [(ink(c, [(x - 110, 640), (x - 110, 250), (x - 60, 130), (x, 80), (x + 60, 130), (x + 110, 250), (x + 110, 640)], PAPER, smooth=False, d=None, lw=9), line(c, [(x, 90), (x, 640)], 12, INK), [line(c, [(x - 110, y), (x + 110, y)], 9, INK) for y in (260, 400, 540)]) for x in (420, 960, 1500)]; ground(c, 690); [tint(c, [(x - 110, 700), (x + 110, 700), (x + 330, 1080), (x + 40, 1080)], PAPER, 'dots', .14, 13) for x in (420, 960, 1500)]; ink(c, [(700, 740), (1200, 740), (1270, 900), (630, 900)], PAPER, smooth=False, d=(0, -10), lw=9); fell(c, 'Talbot Edwards', 950, 812, 64, sc=True); fell(c, '1674, aged 80', 950, 870, 50, it=True); candle(c, 540, 860, 1.3, t); candle(c, 1370, 860, 1.3, t)
def stone_(c, x, y, s=1.0, rot=0):
    with At(c, x, y, s, rot): slab(c, -230, -130, 230, 130, PAPER, d=(-16, -14), lw=9); border(c, -205, -105, 205, 105); fell(c, 'Talbot Edwards', 0, -14, 50, sc=True); fell(c, '1674', 0, 62, 62, it=True)
def k5(c, t, u, d):
    """Out with the rubbish."""
    day(c); ground(c, 860, PAPER); r = random.Random(5); g = since('host3', 'rubbish'); k = ease((since('host3', 'threw') + .1) / .8) if since('host3', 'threw') > -.1 else 0
    folk(c, 'man2', 330, 1060, 780, look=.6, armR=(90 + 40 * (0 < k < 1), 20), armL=(60, 60)); folk(c, 'boy', 640, 1070, 740, look=.6, armR=(100, 20), x_apron2=False)
    [box(c, 1400 + r.uniform(-330, 330), 900 - r.uniform(0, 1) ** 1.4 * 330 * 1, r.uniform(80, 210), r.uniform(50, 110), (COAL, PAPER, RED, PAPER)[i % 4], r.uniform(-.6, .6), d=(-8, -7), lw=6) for i in range(30)]; stone_(c, lerp(700, 1400, k), lerp(560, 560, k) - 260 * math.sin(math.pi * k), .9, lerp(0, 2 * math.pi - .22, k))
def k6(c, t, u, d):
    g = on('host3', 'wall', d=.5, lead=.4); rect(c, 0, 0, W, H, PAPER); [ink(c, [(x, y), (x + 270, y), (x + 270, y + 140), (x, y + 140)], PAPER, smooth=False, d=(-9, -8), lw=6) for j in range(8) for i in range(9) for x, y in [(-150 + 280 * i + 140 * (j % 2), -30 + 150 * j)]]; slab(c, 700, 250, 1220, 590, INK, d=None, lw=6); stone_(c, 960, lerp(700, 420, g), 1.08); folk(c, 'captain', lerp(380, 330, g), 1130, 860, look=.5, armR=(70, 30) if g < .9 else (150, 10)); glove(c, 1370, lerp(1300, 640, g), 1.0, rot=-.4, pose='point', flip=True)
WHOS = [('broom', 'woman', 'A PEARL'), ('boy', 'boy', 'A DIAMOND'), ('keeper', 'old', 'A CROWN')]
def k7(c, t, u, d):
    """Let us count."""
    night(c, 960, 420, 1100, .6)
    for i, (n, w, s) in enumerate(WHOS):
        k = popin('host4', w)
        if k > .01: oval(c, 380 + 580 * i, 400, .84 * k, lambda c, n=n: (rect(c, -300, -400, 300, 400, PAPER), bust(c, n, 0, -40, 105)))
        if k > .9: label(c, 'GAVE BACK' if i < 2 else 'SAVED', 380 + 580 * i, 760, 50); label(c, s, 380 + 580 * i, 850, 60, col=PAPER, paper=RED)
def k8(c, t, u, d):
    rect(c, 0, 0, W, H, RED); rays(c, 960, 430, 22, 0, 1500, INK, turn=t * .05, k=.35); oval(c, 700, 440, 1.05, lambda c: (rect(c, -300, -400, 300, 400, PAPER), bust(c, 'parson', 0, -40, 110, beard=False, mouth='smile')), 1); k = popin('host4', 'five'); (purse(c, 1360, 470, 1.8 * k, '£500'), label(c, 'EVERY YEAR', 1360, 790, 80, rot=-.03)) if k > .01 else None
def k9(c, t, u, d):
    """The bow, and what stands behind it."""
    rect(c, 0, 0, W, H, PAPER); halftone(c, 'bow', lambda X, Y: .36 * np.clip(Y / 1000, 0, 1), RED); k = .5 - .5 * math.cos(t * 1.4)
    c.push_group(); folk(c, 'blood', 1330, 1500, 1500, lean=-.04); g = c.pop_group(); c.set_source_rgb(*INK); c.mask(g); [flat(c, [(1330 + s * 62 - 34 + 40, 246 - s * 10), (1330 + s * 62 + 34 + 40, 246 + s * 10), (1330 + s * 62 + 26 + 40, 274), (1330 + s * 62 - 26 + 40, 274)], RED) for s in (-1, 1)]
    folk(c, 'blood', 560, 1090, 880, lean=.35 * k, eyes='shut', mouth='smile', armR=(40, 70)); saylabel(c, 'host5', 'fine', 'GOOD MANNERS', 520, 130, 76, rot=-.02); saylabel(c, 'host5', 'good', 'NOT GOOD', 1420, 700, 110, n=2, rot=.02, col=PAPER, paper=RED)
def k10(c, t, u, d):
    """The whole outlay."""
    rect(c, 0, 0, W, H, RED); halftone(c, 'cloth', lambda X, Y: .30 + .55 * np.clip(np.hypot((X - 960) / 1.5, Y - 460) / 640, 0, 1), INK, 17)
    for i in range(4):
        k = out_back(clamp((t - .15 * i) / .25)); 
        if k > 0: [glove(c, 330 + 420 * i + q * 72, 430 + 14 * math.sin(t * 2 + i), .92 * k, rot=q * .12, pose='open', flip=q > 0, cuff=INK) for q in (-1, 1)]
    saylabel(c, 'host5', 'cost', 'THE WHOLE COST', 960, 790, 84, rot=-.015)
# ---- the last rule ----
def r8(c, t, u, d):
    def P(c): archdoor(c, 1372, 800, 1.0, .55, inside=lambda c: rect(c, -200, -700, 200, 0, RED)); folk(c, 'blood', 1372, 815, 500, back=True); candle(c, 1130, 800, 1.6, t, 26)
    book(c, t, 8, [('Know When', 'knows', 1), ('It Is Time', 'its', 1), ('to Go', 'go', 1)], P, 'last1')
def l2(c, t, u, d):
    """Westminster, a window, a light."""
    rect(c, 0, 0, W, H, INK); stars(c); roofs(c, 700, 12, .10, h=(80, 220)); slab(c, 700, 200, 1220, 1100, COAL, d=(-18, -14), lw=9); ink(c, [(660, 210), (960, 40), (1260, 210)], RED, smooth=False, d=(-14, -10), lw=9); on_ = since('last2', 'died') < .1; window(c, 960, 320, 230, 260, lit=on_); (pool(c, 960, 450, 330, top=.5, a=.7) if on_ else None); window(c, 820, 660, 120, 170, lit=False); slab(c, 1000, 640, 1140, 1100, INK, d=None, lw=8, rim=True); ground(c, 880); k = on('last2', 'buried', d=.8, lead=.2); (slab(c, -20, 620, 460, 1100, COAL, d=(-14, -10), lw=8), ink(c, [(40, 630), (220, 200), (400, 630)], INK, smooth=False, d=(-12, -8), lw=8), line(c, [(220, 200), (220, 110)], 11, PAPER), line(c, [(186, 144), (254, 144)], 11, PAPER), ring(c, 220, 480, 44 + 8 * abs(math.sin(t * 4)), 9, GOLD)) if k > 0 else None
def l3(c, t, u, d):
    """London, not convinced."""
    day(c); F_ = [('man1', 300), ('wife', 640), ('man3', 960), ('maid', 1280), ('man2', 1620)]; [folk(c, n, x, 1120 + 20 * (i % 2), 860, eyes='slit', mouth='flat', look=.5 * math.sin(t * 1.4 + i), tilt=.09 * (-1) ** i, armL=(26, 116), armR=(26, 116)) for i, (n, x) in enumerate(F_)]; bubble(c, 960, 150, 460, 180, (960, 340)); big(c, 'HM.', 960, 200, 140, drop=None, edge=PAPER, col=INK)
def l4(c, t, u, d):
    """What he had been."""
    panels(c, 860); line(c, [(120, 190), (1800, 190)], 26, RED)
    for i, (w, x, s) in enumerate((('parson', 420, 'PARSON'), ('doctor', 960, 'DOCTOR'), ('nephew', 1500, 'UNCLE'))):
        k = popin('last3', w)
        if k > .01:
            with At(c, x, 190, 1, .06 * math.sin(t * 2.4 + i) * math.exp(-t * .1)):
                line(c, [(0, 0), (0, 50)], 9, PAPER); ink(c, [(-60, 60), (-170, 130), (-200, 400), (-140, 410), (-124, 260), (-170, 640), (170, 640), (124, 260), (140, 410), (200, 400), (170, 130), (60, 60)], (INK, PAPER, RED)[i], d=(-18, -14), lw=9)
                if i == 0: [slab(c, q * 28 - 22, 66, q * 28 + 22, 170, PAPER, d=None, lw=5) for q in (-1, 1)]
                if i == 1: [dot(c, 0, 150 + 80 * j, 12, INK) for j in range(6)]; slab(c, 120, 480, 260, 590, COAL, d=(-6, -6), lw=6)
                if i == 2: ink(c, [(-120, 120), (-70, 96), (130, 420), (90, 470)], GOLD, smooth=False, d=None, lw=5)
            label(c, s, x, 900 - 20, 60)
def l5(c, t, u, d):
    """A lantern behind the churchyard wall. That is all we see of it."""
    rect(c, 0, 0, W, H, INK); stars(c); moon(c, 1560, 190, 80); slab(c, 160, 220, 520, 700, COAL, d=(-14, -10), lw=8); ink(c, [(130, 230), (340, 10), (550, 230)], INK, smooth=False, d=(-12, -8), lw=8); pool(c, 1080, 610, 420, col=GOLD, top=.8, core=.1); q = abs(math.sin(t * 2.6)); 
    for x, ph in ((960, 0), (1260, 1.4)): q = abs(math.sin(t * 2.6 + ph)); line(c, [(x, 700), (x + 60, 420 - 60 * q)], 17, PAPER); ink(c, [(x + 38, 430 - 60 * q), (x + 100, 440 - 60 * q), (x + 110, 320 - 60 * q), (x + 78, 280 - 60 * q), (x + 40, 312 - 60 * q)], PAPER, d=(-8, -6), lw=7)
    slab(c, -20, 660, W + 20, 1100, PAPER, d=(0, -18), lw=9); bricks(c, 0, 700, W, 1080, INK, 7, .4)
def l6(c, t, u, d):
    """A coroner and a jury."""
    panels(c, 760); [folk(c, ('man1', 'man2', 'man3', 'clerk', 'thief', 'diarist')[i % 6], 150 + 182 * i - 90 * (i > 5) * 0 if i < 6 else 230 + 182 * (i - 6), (820 if i < 6 else 1000), 560, eyes='dot', look=.5, mouth='flat', beard=False) for i in range(12)]; slab(c, -20, 860, 1300, 1100, RED, d=(0, -14), lw=9); folk(c, 'duke', 1600, 1130, 860, flip=True, look=.5, x_sash=None, armR=(50, 60), mouth='flat'); label(c, 'THE JURY', 640, 100, 64, rot=-.015); label(c, 'THE CORONER', 1600, 100, 64, rot=.02)
def l7(c, t, u, d):
    """Wigs on their stands, and nobody in them."""
    rect(c, 0, 0, W, H, RED); rays(c, 960, 430, 20, 0, 1500, INK, turn=t * .03, k=.3); slab(c, 100, 760, 1820, 830, PAPER, d=(0, -14), lw=9)
    for i, x in enumerate((400, 960, 1520)):
        slab(c, x - 16, 560, x + 16, 760, PAPER, d=(-6, 0), lw=7); r = 150
        with At(c, x, 420): wigback(c, r, (INK, PAPER, COAL)[i], .9); disc(c, 0, 0, 120, PAPER, 146, lw=8); put(c, '?', 0, 66, 180, RED, font='Anton'); (earcap(c, r) if i == 0 else wigfront(c, r, (INK, PAPER, COAL)[i], .9)); (brimhat(c, r, INK, RED) if i == 2 else None)
def l8(c, t, u, d):
    """Figure 1."""
    rect(c, 0, 0, W, H, PAPER); border(c, 90, 50, 1830, 900); g = since('last5', 'thumbs'); k = ease((since('last5', 'twice') + .2) / .7) if since('last5', 'twice') > -.2 else 0
    glove(c, 640, 460, 1.42, rot=.02, pose='open', cuff=COAL); glove(c, 1260, 460, 1.42, rot=-.02, pose='open', flip=True, cuff=COAL, thumb=1 + k)
    fell(c, 'Fig. 1.', 640, 850, 60, it=True); fell(c, 'Fig. 2.', 1260, 850, 60, it=True)
    if k > 0: q = 1 + .03 * math.sin(t * 6); ring(c, 1440, 400, 150 * k * q, 13, RED); saylabel(c, 'last5', 'twice', 'TWICE THE SIZE', 1530, 170, 60, rot=.03, col=PAPER, paper=RED)
def l9(c, t, u, d):
    """The one thing that does not go into a costume."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 470, 800, top=.85, core=.25); q = .03 * math.sin(t * 5); glove(c, 960, 530, 1.72, rot=q, pose='open', flip=True, thumb=2.0, cuff=RED); [line(c, [(1290 + 34 * math.cos(a) * 1.4, 370 + 34 * math.sin(a) * 1.4), (1290 + 80 * math.cos(a) * 1.4, 370 + 80 * math.sin(a) * 1.4)], 11, RED) for a in (-1.4, -.8, -.2, .4)]
def l10(c, t, u, d):
    """Four pairs on a table, by candle. Seven hang as they should."""
    rect(c, 0, 0, W, H, INK); pool(c, 960, 470, 1050, top=.8, core=.2, a=1 - .85 * ease((t - d + 1.0) / .8)); g = since('last6', 'one'); z = ease((t - d + 1.0) / .8)
    line(c, [(60, 170), (1860, 170)], 9, PAPER)
    for i in range(4):
        for q in (-1, 1):
            x = 300 + 440 * i + q * 88; last = i == 3 and q > 0; w = .05 * math.sin(t * 1.8 + i + q); dy = 0
            if last and g > 0: w += .12 * math.sin(g * 7) * math.exp(-g * 1.2)
            with At(c, x, 170, 1, w): slab(c, -13, -26, 13, 40, RED, d=None, lw=5); glove(c, 0, 230, .92, rot=math.pi, pose='limp', flip=q < 0, thumb=1 + (ease((g + .1) / .5) if last and g > -.1 else 0))
    candle(c, 960, 880, 1.6, t, 60) if z < .5 else None
q = A
SHOTS_c = [(S0('king1') - .55, r6), (S0('king2') - .08, i1), (q('king2', 'and') - .1, i2), (S0('king3') - .08, i3), (S0('king4') - .08, i4), (q('king4', 'sight') - .2, i5), (S0('king5') - .08, i6), (q('king5', 'oh') - .1, i7), (q('king5', 'so') - .1, i8), (S0('king6') - .08, i9), (S0('q6') - .12, i10),
 (S0('pay1') - .55, r7), (S0('pay2') - .08, j2), (S0('pay3') - .08, j3), (S0('pay4') - .08, j4), (q('pay4', 'well') - .1, j5), (q('pay4', 'and', 3) - .1, j6), (S0('pay5') - .08, j7), (q('pay5', 'the') - .1, j8), (S0('pay6') - .08, j9), (S0('q7') - .1, j10),
 (S0('host1') - .3, k1), (S0('host2') - .08, k2), (q('host2', 'and', 2) - .1, k3), (S0('host3') - .08, k4), (q('host3', 'long') - .1, k5), (q('host3', 'an') - .1, k6), (S0('host4') - .08, k7), (q('host4', 'and', 1) - .1, k8), (S0('host5') - .08, k9), (q('host5', 'and') - .1, k10),
 (S0('last1') - .55, r8), (S0('last2') - .08, l2), (q('last2', 'and', 2) - .1, l3), (S0('last3') - .08, l4), (q('last3', 'so') - .1, l5), (S0('last4') - .08, l6), (q('last4', 'but') - .1, l7), (S0('last5') - .08, l8), (q('last5', 'and') - .1, l9), (S0('last6') - .15, l10)]
TURNS_c = dict(i3='ink', i6='left', i9='ink', j4='left', j9='ink', k1='ink', k4='down', k7='left', k10='up', l3='left', l7='up', l10='ink')
BARE_c = ['j7', 'j10']
