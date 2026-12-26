"""CL02, last part: the count, lost property, the little boats, half an hour, the report."""
from cgl02_base import *
from cgl02_a import sea_front, roofs_, bigcell, c2b
from cgl02_b import plan_
# ---- 5 get up for count ----
def f1(c, t, u, d):
    rect(c, 0, 0, W, H, INK)
    for i, (n, w) in enumerate((('MORRIS', 'morris'), ('ANGLIN', 'anglin'), ('ANGLIN', 'other'))):
        x = 60 + 620 * i; on_ = since('morn1', w) > -.15; slab(c, x, 200, x + 560, 860, COAL, d=(-9, -9), lw=7); (pool(c, x + 200, 560, 330, top=.95) if on_ else None); cot(c, x + 286, 830, .56, True, t); bars(c, x, 200, x + 560, 860, 6, 12); put(c, n, x + 280, 176, 56, PAPER)
        if on_: k = popin('morn1', w); label(c, 'ASLEEP', x + 280, 300, 66 * k, rot=-.05, col=PAPER, paper=RED)
    chapter(c, t, 5, 'GET UP FOR COUNT')
def f1b(c, t, u, d):
    """Model prisoners."""
    night(c, 960, 430, 950, .9)
    for i in range(3): x = 480 + 480 * i; fake(c, x, 380, 150, .04 * math.sin(t * 2 + i), sd=i + 1); disc(c, x, 700, 96, GOLD, lw=9); put(c, 'NO. 1', x, 720, 62, INK, font='Anton'); [flat(c, [(x + q * 20, 600), (x + q * 74, 560), (x + q * 50, 640)], RED) for q in (-1, 1)]
    label(c, 'MODEL PRISONERS', 960, 868, 70)
def f2(c, t, u, d):
    rect(c, 0, 0, W, H, INK); on_ = int(t * 5) % 2; rays(c, 960, 380, 14, 180, 1500, RED, turn=t * 2.2, k=.5); 
    with At(c, 960, 380, 1 + .04 * math.sin(t * 40)): slab(c, -120, 90, 120, 300, COAL, d=(-12, -10), lw=8); ink(c, [(-110, 90), (-96, -40), (0, -110), (96, -40), (110, 90)], RED if on_ else PAPER, d=(-14, -12), lw=9)
    chip(c, '7:15 A.M.', 960, 780, 100)
def dog(c, x, y, s, t):
    with At(c, x, y - 8 * abs(math.sin(t * 9)) * s, s):
        for i, bx in enumerate((-150, -110, 90, 130)): q = 30 * math.sin(t * 10 + i * 1.6); line(c, [(bx, -120), (bx + q * .5, -60), (bx + q, 0)], 40, PAPER); line(c, [(bx, -120), (bx + q * .5, -60), (bx + q, 0)], 28, INK if i % 2 else COAL)
        ink(c, [(-190, -200), (-60, -226), (120, -220), (180, -170), (150, -100), (-40, -110), (-180, -110)], COAL, d=(-14, -12), lw=7); line(c, [(-186, -190), (-250, -260), (-262, -330 + 16 * math.sin(t * 12))], 18, PAPER, smooth=True)
        ink(c, [(130, -210), (160, -270), (230, -272), (290, -170), (330, -110), (300, -84), (230, -120), (170, -140)], COAL, d=(-12, -10), lw=7); ink(c, [(176, -264), (210, -250), (206, -130), (160, -110), (146, -180)], INK, d=(-6, -6), lw=6); dot(c, 244, -206, 8, PAPER); dot(c, 322, -104, 14, RED); line(c, [(140, -190), (60, -330), (-120, -420)], 7, RED)
def f3(c, t, u, d):
    """Dogs on the rock, boats on the bay."""
    rect(c, 0, 0, W, H, INK); s = since('morn2', 'they', 2); halftone(c, 'dawn', lambda X, Y: .5 * np.clip((Y - 120) / 520, 0, 1) * (Y < 640), PAPER)
    if s < -.1: island(c, 1500, 640, .6, t, light=False); ink(c, [(-60, H), (-60, 760), (500, 720), (1300, 760), (W + 60, 730), (W + 60, H)], COAL, d=(0, -14), lw=9); x = lerp(300, 900, clamp(t / 2.6)); dog(c, x + 420, 890, 1.0, t); dog(c, x + 40, 900, .8, t + .4); who(c, 'officer', x - 230, 1060, 760, look=1, walk=math.sin(t * 9), armR=(60, 20))
    else: island(c, 960, 620, .62, t, light=False); sea(c, 620, t); B = [(x + 40 * math.sin(t * .8 + x), y, k, a + .2 * math.sin(t * 1.5 + x)) for x, y, k, a in ((330, 760, .9, -.1), (1500, 700, .7, 2.9), (1180, 880, 1.0, 3.2))]; [beam(c, x + 60 * k, y - 120 * k, a, .16, 900, PAPER, .32) for x, y, k, a in B]; [launch(c, x, y, k, on_=False) or disc(c, x + 60 * k, y - 120 * k, 20 * k, GOLD, lw=5) for x, y, k, a in B]
def f4(c, t, u, d):
    """Off they go, on their necks."""
    g = since('morn3', 'start'); day(c); rect(c, 0, 830, W, 838, INK); [line(c, [(x, 838), (x - 90, H)], 5, INK) for x in range(160, W + 100, 220)]
    for i in range(3): x = lerp(200 + 90 * i, 780 + 420 * i, ease(clamp((g + .6) / .9))); fake(c, x, 680 - 40 * abs(math.sin(t * 7 + i)), 130, .1 * math.sin(t * 7 + i), sd=i + 1)
    slab(c, 90, 330, 112, 838, INK, d=None); slab(c, 90, 330, 420, 470, RED, d=(-8, -8), lw=7); put(c, 'START', 255, 440, 100, PAPER, font='Anton')
    if g > -.1: big(c, 'A HEAD START', 1130, 330, 230, k=popin('morn3', 'start'), rot=-.03, edge=INK)
def f4b(c, t, u, d):
    night(c, 960, 430, 950, .8); n = ease(t / 1.0) * 10; saybig(c, 'morn3', 'nearly', 'NEARLY 10 HOURS', 960, 330, 210, rot=-.02); [(slab(c, 270 + 140 * i, 480, 390 + 140 * i, 700, RED if i < n else INK, d=(-8, -8), lw=7), put(c, str(i + 1), 330 + 140 * i, 630, 100, PAPER, font='Anton')) for i in range(10)]
def f5(c, t, u, d):
    """The plan, as West told it."""
    bay(c, t); a = on('morn4', 'angel', d=.9, lead=.3); b = on('morn4', 'across', d=.9, lead=.3); trace(c, [ALC, (1170, 430), (1150, 330)], a, 14, dash=[24, 20], head=a < 1 or b <= 0)
    if b > 0: trace(c, [(1024, 205), (960, 180), (880, 170), (790, 175)], b, 14, dash=[24, 20])
    with At(c, 1640, 250, 1, .03): pass
    label(c, 'THE PLAN', 1560, 170, 80, rot=.03, col=PAPER, paper=RED)
# ---- 6 lost property ----
def counter(c, t, thing=None, look=0, sm='flat'):
    rect(c, 0, 0, W, H, INK); pool(c, 960, 360, 1000, top=.45); water(c, 960, 960, .98, t, look=look, mouth=sm); slab(c, -20, 740, W + 20, 800, COAL, d=(0, -14), lw=9); rect(c, 0, 800, W, H, INK); [line(c, [(x, 800), (x, H)], 5, PAPER) for x in range(120, W, 240)]
def g1(c, t, u, d):
    counter(c, t, look=.5 * math.sin(t)); chapter(c, t, 6, 'LOST PROPERTY')
    k = on('bay1', 'hand', d=.5, lead=.2)
    if k > 0: paddle(c, 420, lerp(1200, 700, k), .8, .05); (vest(c, 1500, lerp(1200, 600, k), .62, .06)); box(c, 1230, lerp(1200, 690, k), 170, 96, RED, -.08)
def g2(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c, 40, 300); ink(c, [(980, 600), (1100, 470), (1300, 330), (1480, 300), (1660, 380), (1860, 500), (W + 60, 600)], COAL, d=(-20, -14), lw=9); r = random.Random(3); [ink(c, [(x, y), (x + 20, y - 60), (x + 40, y)], INK, smooth=False, d=(-4, -3), lw=4) for x, y in ((1180, 470), (1300, 400), (1430, 370), (1560, 390), (1680, 450))]; sea(c, 600, t); paddle(c, 560, 770 + 12 * math.sin(t * 2), 1.5, .08 * math.sin(t * 1.3)); label(c, 'ANGEL ISLAND', 1450, 520, 54); saylabel(c, 'bay2', 'yards', '200 YARDS', 960, 520, 60, rot=-.03, col=PAPER, paper=RED)
def g3(c, t, u, d):
    night(c, 960, 470, 950, .85); k = on('bay3', 'inside', d=.5, lead=.2)
    with At(c, 640, 470, 1.25, -.06): ink(c, [(-230, -140), (230, -140), (244, 150), (-240, 150)], RED, smooth=False, d=(-18, -14), lw=10); [line(c, [(-236, y), (238, y)], 16, INK) for y in (-50, 70)]; [line(c, [(x, -146), (x, 156)], 16, INK) for x in (-90, 100)]
    if k > 0:
        with At(c, lerp(640, 1330, k), 440, 1, .06 * k): sheet(c, 0, 0, 620, 690); put(c, 'NAMES', 0, -260, 76, RED, font='Anton'); [rect(c, -260, -200 + 92 * i, -260 + (150, 190, 130, 170, 210, 160)[i], -174 + 92 * i, INK) for i in range(6)]; typed_lines(c, 0, -196, 270, 6, 92, 18)
def g4(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rays(c, 560, 440, 16, 0, 1700, COAL, turn=.1); bust(c, 'bennett', 560, 440, 190, look=.5, mouth='talk' if int(t * 7) % 2 and u < .92 else 'flat', armR=(40, 90)); label(c, 'JAMES V. BENNETT', 560, 860, 56)
    with At(c, 1380, 400, 1, .02): sheet(c, 0, 0, 760, 460); put(c, 'NAMES THEY', 0, -90, 100, INK, font='Anton'); put(c, 'WOULD NOT', 0, 30, 100, INK, font='Anton'); put(c, 'ABANDON', 0, 160, 120, RED, font='Anton')
def g5(c, t, u, d):
    """The other way to lose it."""
    rect(c, 0, 0, W, H, INK); stars(c, 50); sea(c, 620, t); raft(c, 1050 + 60 * u, 740, 1.35, t * 1.5, men=3); s = since('bay4', 'lose') + .3; k = max(0, s)
    with At(c, 560 - 130 * k, 640 + min(150, 260 * k * k) + 8 * math.sin(t * 2), .62, -.2 - .4 * k): ink(c, [(-150, -90), (150, -90), (160, 96), (-156, 96)], RED, smooth=False, d=(-14, -12), lw=9); line(c, [(-150, 0), (154, 0)], 12, INK); line(c, [(0, -92), (0, 98)], 12, INK)
    saylabel(c, 'bay4', 'proof', 'NOT PROOF', 960, 240, 90, rot=-.03)
def g6(c, t, u, d):
    s = since('bay5', 'and')
    if s < -.1:
        day(c, (330, 230)); sea(c, 480, t, PAPER, to=720); ink(c, [(1300, 500), (1420, 380), (1600, 300), (W + 60, 220), (W + 60, 520)], COAL, smooth=False, d=(-16, -14), lw=8); flat(c, [(0, 700), (500, 730), (1100, 690), (W, 730), (W, H), (0, H)], PAPER); line(c, [(0, 700), (500, 730), (1100, 690), (W, 730)], 8, INK, smooth=True); r = random.Random(3); [dot(c, r.uniform(0, W), r.uniform(740, H), r.uniform(2, 5), INK) for _ in range(120)]; vest(c, 960, 800, .74, 1.2); label(c, 'JUNE 21', 1540, 640, 70, rot=.03, col=PAPER, paper=RED)
    else:
        bay(c, t, names=False); k = popin('bay5', 'and'); vest(c, CRON[0] - 40, CRON[1] - 80, .34 * k, .1); dot(c, *CRON, 16, RED); label(c, 'CRONKHITE BEACH', 330, 690, 48); label(c, 'GOLDEN GATE', 830, 720, 48); saylabel(c, 'bay5', 'ocean', 'OCEAN SIDE', 320, 820, 70, rot=-.03, col=PAPER, paper=RED)
def g7(c, t, u, d):
    """A ship, and a lot of sea."""
    rect(c, 0, 0, W, H, INK); stars(c, 60); ship(c, lerp(1300, 1150, u), 500, .62); sea(c, 500, t, amp=.8); s = since('bay6', 'months'); 
    if s > -.6: label(c, 'REPORTED MONTHS LATER', 700, 190, 66)
    if since('bay6', 'nobody') > -.1: label(c, 'NAME: UNKNOWN', 700, 300, 66)
def g8(c, t, u, d):
    """A policeman, his car, and two times."""
    rect(c, 0, 0, W, H, INK); stars(c, 50, 300); s = since('bay7', 'at', 1); island(c, 1420, 520, .42, t); sea(c, 520, t, to=760); 
    with At(c, 1080 + 10 * t, 580, .8): ink(c, [(-130, -30), (150, -36), (100, 14), (-100, 14)], PAPER, smooth=False, d=(-7, -7), lw=6); slab(c, -50, -76, 40, -32, COAL, d=(-5, -5), lw=5)
    slab(c, -20, 760, W + 20, H + 20, COAL, d=(0, -12), lw=8)
    with At(c, 430, 900, 1.15): ink(c, [(-330, -20), (-330, -130), (-220, -160), (-150, -262), (90, -262), (180, -160), (320, -130), (330, -20)], INK, d=(-14, -12), lw=9); ink(c, [(-130, -240), (70, -240), (140, -160), (-180, -160)], PAPER, smooth=False, d=None, lw=5); head(c, 20, -186, 44, 'cap', INK, RED, look=.8, eyes='dot'); [disc(c, x, -20, 58, COAL, lw=8) or dot(c, x, -20, 20, PAPER) for x in (-200, 200)]; ink(c, [(-60, -262), (-50, -300), (-6, -300), (4, -262)], RED, d=(-5, -5), lw=6)
    if s > -.1: k = popin('bay7', 'one'); chip(c, '1:00 A.M.', 500, 170, 84 , k=k) if k else None; (label(c, 'THE PAPER, 1962', 500, 290, 48) if k else None)
    k = popin('bay7', 'midnight')
    if k: chip(c, 'BEFORE MIDNIGHT', 1400, 170, 84, k=k); label(c, 'THE POLICEMAN, YEARS LATER', 1400, 290, 48)
def g9(c, t, u, d):
    """Seventeen years, one folder."""
    night(c, 960, 460, 950, .8); s = since('bay8', '1979'); slab(c, 420, 220, 1500, 800, COAL, d=(-16, -14), lw=10); ink(c, [(420, 220), (460, 150), (800, 150), (840, 220)], COAL, smooth=False, d=(-12, -10), lw=8)
    with At(c, 960, 500, 1, -.01): sheet(c, 0, 0, 920, 480); put(c, 'ALCATRAZ ESCAPE', 0, -120, 110, INK, font='Anton'); [put(c, a, -420, -30 + 70 * i, 48, INK, 'l') for i, a in enumerate(('STOLEN CAR:', 'WITNESSES:', 'MEN:'))]
    for i, w in enumerate(('car', 'nobody')):
        if since('bay8', w) > -.1: put(c, 'NONE PROVEN', 1380, 472 + 70 * i, 48, RED, 'r')
    if since('bay8', 'nobody') > .8: put(c, 'MISSING', 1380, 612, 48, RED, 'r')
    chip(c, f'YEAR {min(17, 1 + int(17 * ease(t / 2.2)))}', 300, 130, 70); stamp(c, 'CLOSED 1979', 960, 745, 150, rot=-.08, k=ramp(s, .0, .16)) if s > 0 else None
# ---- 7 fifty little boats ----
def h1(c, t, u, d):
    """A screen with a bay in it."""
    night(c, 960, 460, 1000, .6); slab(c, 330, 90, 1330, 770, COAL, d=(-16, -14), lw=10); slab(c, 760, 770, 900, 850, COAL, d=(-8, 0), lw=7); slab(c, 640, 846, 1020, 880, COAL, d=(-6, -6), lw=7)
    with Clip(c, box4(370, 130, 1290, 730)): c.save(); c.translate(370, 130); c.scale(.48, .56); bay(c, t, 1 if (t % 4) < 2 else -1, names=False); c.restore()
    line(c, box4(370, 130, 1290, 730) + [(370, 130)], 8, PAPER); [who(c, 'prof', x, y, s, look=-1, coat=co, armL=(20 + a, 60)) for x, y, s, co, a in ((1440, 1010, 640, PAPER, 20), (1610, 1040, 700, RED, 4), (1790, 1030, 660, COAL, 0))]; chapter(c, t, 7, 'FIFTY LITTLE BOATS'); saylabel(c, 'tide1', '2014', '2014', 1610, 190, 90, rot=.03) if t > 0 else None
    if since('tide1', 'one', 1) > -.05: label(c, 'JUNE 11, 1962', 830, 600, 80, rot=-.02, col=PAPER, paper=RED)
TIMES = ['8:00 P.M.', '8:30 P.M.', '9:00 P.M.', '9:30 P.M.', '10:00 P.M.', '10:30 P.M.', '11:00 P.M.', '11:30 P.M.', 'MIDNIGHT', '12:30 A.M.', '1:00 A.M.', '1:30 A.M.', '2:00 A.M.', '2:30 A.M.', '3:00 A.M.', '3:30 A.M.', '4:00 A.M.']
def h2(c, t, u, d):
    """Every half hour, fifty more."""
    bay(c, t, 0, names=t > 0); s = since('tide2', 'every') ; n = clamp(s / (d - 2.6)) * 17
    for i in range(17):
        k = n - i
        if k > 0: p = 'out' if i < 7 else 'home' if i < 9 else 'back'; boats(c, p, clamp(k / 5), n=50 if i in (4, 7, 10) else 22, sd=i, col=RED if p == 'out' else GOLD if p == 'home' else PAPER, conv=.3 if p == 'home' else None)
    chip(c, TIMES[min(16, int(max(0, n)))], 1600, 130, 80); saylabel(c, 'tide2', 'fifty', '50 AT A TIME', 1600, 270, 56, rot=.02)
def h3(c, t, u, d):
    f = clamp(since('tide3', 'and') + .6); bay(c, t, f); boats(c, 'out', clamp((t - .5) / (d - .9)), sd=5, col=PAPER); chip(c, '10:00 P.M.'); saybig(c, 'tide3', 'keep', 'OUT TO SEA', 560, 960 if False else 250, 170, rot=-.03, drop=INK, col=RED, edge=PAPER)
def h4(c, t, u, d):
    bay(c, t, -1); boats(c, 'back', clamp((t - .5) / (d - .9)), sd=6, col=GOLD); chip(c, 'AFTER 1:00 A.M.', 1520, 130, 76); saybig(c, 'tide4', 'too', 'TOO COLD, TOO LONG', 560, 250, 130, rot=-.03)
def h5(c, t, u, d):
    """Out, slower, still, and round."""
    a, b, e = since('tide5', 'slows'), since('tide5', 'stops'), since('tide5', 'turns'); f = 1 if a < 0 else max(0, 1 - a / max(.2, a - b + .05) if b < 0 else 0) if e < -.05 else -ease((e + .05) / .4); go = NOW[0] - 0; bay(c, t if a < 0 else (t if e > 0 else t - .5 * a), f); u2 = clamp((t - .4) / (d - 1.8)); boats(c, 'home', .60 * ease(u2), sd=7, spread=50, col=GOLD, conv=.4); chip(c, '11:30 P.M.')
    for w, s in (('stops', 'STOPS'), ('turns', 'TURNS')): 
        if since('tide5', w) > -.08 and (w == 'turns' or e < -.08): big(c, s, 560, 250, 210, k=popin('tide5', w), rot=-.03)
def h6(c, t, u, d):
    """The foot of the bridge."""
    rect(c, 0, 0, W, H, INK); stars(c); bridge(c, 760, 640, .82); ink(c, [(1160, 660), (1240, 520), (1420, 420), (1640, 300), (W + 60, 260), (W + 60, H), (1500, H), (1330, 800)], COAL, smooth=False, d=(-18, -16), lw=9); sea(c, 640, t, to=H) if False else None; rect(c, 0, 640, 1200, H, INK)
    with Clip(c, [(0, 600), (1150, 600), (1200, 700), (1330, 800), (1500, H), (0, H)]): sea(c, 640, t)
    raft(c, lerp(360, 1010, u), 800, 1.0, t * 1.9, men=3); saylabel(c, 'tide6', 'land', 'LAND', 1580, 560, 110, rot=.03, col=PAPER, paper=RED)
def h7(c, t, u, d):
    bay(c, t, -.9); k = clamp((t - .2) / 2.4); q = along(PATH['drift'], 100); s = since('tide6', 'thats')
    for i, dl in enumerate((0, .10, .2)): x, y = q[int(100 * clamp(k * 1.25 - dl))]; (paddle(c, x, y, .26, .3 + t * .4) if i == 0 else vest(c, x + 26, y + 20 * i, .15, t * .5) if i == 1 else box(c, x - 30, y + 26, 34, 24, RED, t * .4))
    tinyraft(c, HOOK[0], HOOK[1], 1.2)
    if s > -.1: ring(c, q[-1][0], q[-1][1], 66 + 5 * math.sin(t * 7), 12, RED); label(c, 'THE PADDLE', 1040, 424, 56, col=PAPER, paper=RED)
def h8(c, t, u, d):
    """Straight for Angel Island."""
    bay(c, t, 1); s = since('tide7', 'very'); trace(c, [ALC, (1170, 430), (1150, 330)], ease(t / 1.2), 10, col=PAPER, dash=[20, 18], head=False); k = clamp((t - .6) / (d - 2.2)); q = along(PATH['bent'], 100); x, y = q[int(100 * k)]; trace(c, q[:max(2, int(100 * k))], 1, 9, head=False); tinyraft(c, x, y, 1.4)
    label(c, 'THE PLAN', 1370, 380, 50); saybig(c, 'tide7', 'plan', 'WRONG PLAN', 560, 250, 170, n=2, rot=-.03)
# ---- 8 half an hour ----
def i1(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); a = since('half1', 'ten') > -.1; island(c, 560, 700, .7, t); sea(c, 700, t); x = lerp(1000, 2300, clamp((since('half1', 'bay') + .3) / 3)); raft(c, x, 800, .6, t); table(c, 1470, 370, 1.05, hi=1 if a else None, rot=.02) ; chapter(c, t, 8, 'HALF AN HOUR')
    if a: label(c, 'ASSUMED', 1090, 400, 64, rot=-.06, col=PAPER, paper=RED)
def i2(c, t, u, d):
    """The whole night as one strip; the middle of it belongs to somebody."""
    rect(c, 0, 0, W, H, INK); stars(c, 40, 250); a, b, e = since('half2', 'half') > -.1, since('half2', 'quarter') > -.1, since('half2', 'everything'); y0, y1 = 330, 700
    slab(c, 90, y0, 1830, y1, COAL, d=(-10, -10), lw=9); rect(c, 330, y0 + 6, 1590, y1 - 6, INK)
    if e > -.1:
        with Clip(c, box4(330, y0 + 6, 1590, y1 - 6)): sea(c, y0 + 190, t, to=y1); eyes_(c, 960, y0 + 100, 1.15, look=math.sin(t * 1.1), k=ease((e + .1) / .4))
    else: put(c, '?', 960, y1 - 100, 240, PAPER, font='Anton')
    if a: rect(c, 96, y0 + 6, 330, y1 - 6, RED); put(c, '9:30', 212, 500, 78, PAPER); put(c, 'LIGHTS', 212, 580, 50, PAPER); put(c, 'OUT', 212, 636, 50, PAPER)
    if b: rect(c, 1590, y0 + 6, 1824, y1 - 6, PAPER); fake(c, 1707, 450, 58, .6); put(c, '7:15', 1707, 640, 78, INK)
def i3(c, t, u, d):
    """One man, and the bridge."""
    rect(c, 0, 0, W, H, INK); stars(c); bridge(c, 1180, 560, .72); sea(c, 560, t, amp=1.5); x = lerp(150, 620, u); y = 740 + 14 * math.sin(t * 2.4); a = t * 4; disc(c, x, y - 20, 48, PAPER, d=(-9, -9), lw=7); flat(c, [(x - 52, y - 20), (x - 44, y - 66), (x, y - 76), (x + 44, y - 64), (x + 50, y - 24), (x + 10, y - 40)], INK, True); line(c, [(x + 40, y + 24), (x + 80 + 50 * math.cos(a), y - 40 + 60 * math.sin(a)), (x + 150 + 60 * math.cos(a), y - 10 + 60 * math.sin(a))], 24, PAPER, smooth=True); rect(c, 0, y + 34, 900, y + 40, INK, 0); wavy(c, y + 40, t, PAPER, 8, 10, x - 200, x + 260)
    saylabel(c, 'half2b', 'john', 'JOHN PAUL SCOTT', 420, 250, 60, rot=-.02); saylabel(c, 'half2b', 'december', 'DECEMBER 1962', 420, 360, 60, rot=.01, col=PAPER, paper=RED)
def i3b(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c, 40, 260); bridge(c, 1500, 560, 1.0); sea(c, 560, t, to=720); ink(c, [(-60, H), (-60, 740), (400, 700), (1000, 730), (1500, 700), (W + 60, 740), (W + 60, H)], COAL, d=(0, -16), lw=9); [person(c, x, 960, 600, hat=None, hair_='x', coat=co, legs=INK, belt=False, long_=False, eyes='wide', look=1, armR=(60, 10)) for x, co in ((330, RED), (520, PAPER))]; beam(c, 700, 640, .28, .34, 620, PAPER, .9)
    c.save(); ink(c, [(960, 880), (980, 790), (1060, 750), (1180, 770), (1240, 850), (1220, 890)], INK, d=(-12, -10), lw=8); disc(c, 1070, 730, 46, PAPER, d=(-8, -8), lw=6); flat(c, [(1022, 726), (1030, 688), (1070, 676), (1110, 690), (1118, 726), (1076, 706)], INK, True); c.restore(); saylabel(c, 'half2b', 'alive', 'ALIVE', 1380, 640, 100, rot=.04, col=PAPER, paper=RED)
def i4(c, t, u, d):
    """What they thought of."""
    night(c, 960, 440, 1000, .75)
    for i, (w, n, s) in enumerate((('hair', 1, 'THE HAIR'), ('pillow', 1, 'THE PILLOW'), ('tide', 2, 'THE TIDE'))):
        x = 360 + 600 * i; k = popin('half3', w) if i == 2 else popin('half3', w, n=n)
        if not k: disc(c, x, 420, 230, COAL, 230, 20, d=(-20, -18), lw=10); put(c, '?', x, 500, 200, PAPER, font='Anton'); continue
        with At(c, x, 420, k): disc(c, 0, 0, 230, PAPER, 230, 20, d=(-20, -18), lw=10); (fake(c, 0, 10, 130) if i == 0 else ink(c, [(-150, 60), (-164, -40), (-60, -76), (80, -70), (160, -30), (150, 66), (0, 84)], PAPER, d=(-16, -14), lw=9) if i == 1 else [line(c, [(-160 + 40 * q, y + 24 * math.sin(q * 1.2 + t * 3)) for q in range(9)], 16, INK, smooth=True) for y in (-60, 20, 100)])
        label(c, s, x, 730, 62); (line(c, [(x + 70, 560), (x + 120, 620), (x + 230, 470)], 32, RED) if i < 2 else big(c, '?', x + 150, 640, 260, rot=.1))
def i5(c, t, u, d):
    night(c, 960, 460, 950, .75); s = since('half4', 'inconclusive')
    with At(c, 700, 440, 1, -.04): sheet(c, 0, 0, 760, 740); [line(c, [(-310 + 62 * q, -270 + 74 * i + 9 * math.sin(q * 2.1 + i * 3)) for q in range(int(9 + 2 * (i % 2)))], 7, INK, smooth=True) for i in range(6)]; put(c, 'John Anglin', 80, 270, 78, INK, font='Special Elite'); line(c, [(-160, 296), (330, 290)], 5, RED)
    with At(c, 1430, 330, 1, .06): sheet(c, 0, 0, 560, 340); slab(c, 150, -140, 250, -20, RED, d=None, lw=6); put(c, '2013', 200, -64, 40, PAPER); put(c, 'POLICE', -230, 20, 60, INK, 'l'); put(c, 'SAN FRANCISCO', -230, 90, 46, INK, 'l')
    if s > -.05: stamp(c, 'INCONCLUSIVE', 1060, 690, 170, rot=-.08, k=ramp(s, -.05, .12))
def i6(c, t, u, d):
    night(c, 900, 420, 900, .8); [slab(c, 1300 + 0 * i, 760 - 84 * i, 1780 - 20 * (i % 2), 836 - 84 * i, (COAL, PAPER, RED)[i % 3], d=(-9, -9), lw=7) for i in range(8)]; who(c, 'deputy', 760, 1130, 900, look=.4, armR=(34, 70), armL=(34, 70)); slab(c, 240, 790, 1240, 840, COAL, d=(0, -12), lw=8); rect(c, 0, 842, W, H, INK); label(c, 'STILL OPEN', 1540, 890, 56, rot=.02, col=PAPER, paper=RED)
def i7(c, t, u, d):
    rect(c, 0, 0, W, H, INK); rays(c, 960, 460, 18, 0, 1600, RED, turn=t * .06); g = since('d1', 'because') > 0; bust(c, 'deputy', 960, 430, 230, look=0, mouth='smile' if g else 'talk' if int(t * 7) % 2 else 'flat', armL=(10, 6), armR=(10, 6)); label(c, 'DEPUTY U.S. MARSHAL, 2009', 960, 880, 54)
def i8(c, t, u, d):
    night(c, 960, 460, 950, .7); s = since('half6', 'frank')
    with At(c, 700, 440, 1, -.02):
        sheet(c, 0, 0, 900, 680); put(c, 'KEEP LOOKING UNTIL', 0, -230, 84, RED, font='Anton')
        for i, (w, a) in enumerate((('arrested', 'ARRESTED'), ('dead', 'PROVEN DEAD'), ('ninetynine', '99 YEARS OLD'))):
            y = -80 + 130 * i; slab(c, -390, y - 62, -310, y + 18, PAPER, d=None, lw=8); (put(c, a, -270, y, 70, INK, 'l') if since('half6', w) > -.1 else None)
        if s > 1.0: k = clamp((s - 1.0) / .25); line(c, [(-376, 150), (-350, 180), (-350 + 70 * k, 180 - 90 * k)], 18, RED)
    if s <= -.1: [shade(c, 1310 + 210 * i, 1000 + 20 * (i % 2), 700) for i in range(3)]
    if s > -.1:
        fake(c, 1490, 330, 150, 0, hair=PAPER if False else INK) if False else bust(c, 'morris', 1500, 330, 120, look=-.4, hair=PAPER, eyes='dot'); label(c, 'BORN 1926', 1500, 640, 60); saybig(c, 'half6', 'hundred', '100', 1500, 860, 220)
# ---- the report ----
def j1(c, t, u, d):
    rect(c, 0, 0, W, H, INK); stars(c); s = since('end1', 'it', 1); island(c, 960, 690, 1.0, t, lit=1 - ease((t - .8) / 1.5) * 1.01, light=t < 2.4); sea(c, 690, t); saylabel(c, 'end1', 'closed', 'CLOSED MARCH 21, 1963', 960, 860, 70, rot=-.01, col=PAPER, paper=RED)
def j2(c, t, u, d):
    night(c, 960, 430, 950, .8); s = since('end1', 'it', 3) if False else since('end1', 'wasnt'); [spoon(c, 540 + 420 * i, 640, 1.3, -.08 + .08 * i, bent=0) for i in range(3)]
    if s > -.1: k = ease((s + .1) / .15); [line(c, [(960 - 620 * k, 440 - q * 260 * k), (960 + 620 * k, 440 + q * 260 * k)], 46, INK) or line(c, [(960 - 620 * k, 440 - q * 260 * k), (960 + 620 * k, 440 + q * 260 * k)], 30, RED) for q in (1, -1)]
    else: big(c, '3 MEN WITH SPOONS', 960, 860, 130, k=out_back(t / .25))
def j3(c, t, u, d):
    """What did it."""
    rect(c, 0, 0, W, H, INK); water(c, 960, 960, 1.0, t, mouth='smile', eyes='open'); k = ease((since('end2', 'salt') + .1) / .3)
    if k > 0: c.save(); c.translate(-1000 * (1 - k), 0); slab(c, 90, 140, 560, 820, PAPER, d=(-16, -14), lw=9); r = random.Random(4); [dot(c, r.uniform(110, 540), r.uniform(160, 800), r.uniform(2, 8), INK) for _ in range(110)]; [line(c, along([(x, 150), (x + 50, 300), (x - 20, 470), (x + 60, 640), (x + 10, 800)], 9), 9, INK, smooth=True) for x in (180, 330, 450)]; c.restore(); label(c, 'SALT', 325, 860, 66)
    q = ease((since('end2', 'millions') + .1) / .3)
    if q > 0: c.save(); c.translate(1000 * (1 - q), 0); sheet(c, 1570, 430, 480, 560, .03); put(c, 'REPAIRS', 1570, 270, 84, INK, font='Anton'); put(c, '$3 TO 5', 1570, 430, 100, RED, font='Anton'); put(c, 'MILLION', 1570, 550, 100, RED, font='Anton'); c.restore()
    sea_front(c, 880, t) if False else None
def j4(c, t, u, d):
    """The bill per man and day."""
    night(c, 960, 430, 1000, .65); s = since('end2', 'man', 1); a = popin('end2', 'alcatraz'); b = popin('end2', 'atlanta')
    for i, (k, n, v, h) in enumerate(((a, 'ALCATRAZ', '$10.10', 440), (b, 'ATLANTA', '$3.00', 131))):
        x = 620 + 680 * i
        if k: slab(c, x - 170, 760 - h * min(1, k), x + 170, 760, RED if i == 0 else PAPER, d=(-16, -14), lw=9); big(c, v, x, 760 - h * min(1, k) - 34, 110); label(c, n, x, 820, 62)
    line(c, [(260, 762), (1660, 762)], 9, PAPER); label(c, 'PER MAN, PER DAY, 1959', 1300, 130, 54)
def j5(c, t, u, d):
    """The guard takes off its cap."""
    rect(c, 0, 0, W, H, INK); stars(c); s = since('end3', 'afford'); k = ease((since('end3', 'couldnt') + .1) / .6); water(c, 960, 930, 1.02, t, look=0, mouth='flat' if k > .3 else 'smile', eyes='wide' if k > .3 else 'open', cap=k < .02); (cap_(c, 960 + 430 * k, 930 - 1.02 * 566 + 150 * math.sin(k * math.pi) * -1 + 260 * k, 1.53, .5 * k) if k >= .02 else None); sea_front(c, 800, t)
def j6(c, t, u, d):
    """Everything that can be fooled."""
    night(c, 960, 430, 1000, .7)
    for i, (w, s) in enumerate((('guards', 'THE GUARDS'), ('count', 'THE COUNT'), ('pillow', 'THE PILLOW'))):
        x = 360 + 600 * i; k = popin('end4', w)
        with At(c, x, 430): disc(c, 0, 0, 230, PAPER, 230, 20, d=(-20, -18), lw=10)
        if i == 0: head(c, x, 460, 105, 'cap', INK, RED, eyes='dot')
        if i == 1: [line(c, [(x - 110 + 50 * q, 330), (x - 110 + 50 * q, 520)], 15, INK) for q in range(4)]; line(c, [(x - 150, 500), (x + 90, 350)], 15, INK)
        if i == 2: ink(c, [(x - 150, 500), (x - 164, 400), (x - 60, 364), (x + 80, 370), (x + 160, 410), (x + 150, 506), (x, 524)], PAPER, d=(-16, -14), lw=9)
        if k: label(c, 'FOOLED', x, 700, 90 * k, rot=-.06, col=PAPER, paper=RED)
def j7(c, t, u, d):
    """One raft, two nights."""
    a = clamp((t - .6) / 4.2); bay(c, t, lerp(.95, 0, ease(a * 1.15)) if since('end5', 'or') < -.1 else -.9, names=False); s = since('end5', 'or'); k = clamp((s + .2) / 2.4)
    if s < -.1: q = along(PATH['home'], 100); trace(c, q[:max(2, int(100 * a))], 1, 10, col=GOLD, head=False); tinyraft(c, *q[int(100 * a)], 1.6); saylabel(c, 'end5', 'time', 'ON TIME', 560, 250, 100, n=2, rot=-.03)
    else: q = along(PATH['back'], 100); trace(c, along(PATH['home'], 40), 1, 7, col=GOLD, head=False); trace(c, q[:max(2, int(100 * k))], 1, 10, head=False); tinyraft(c, *q[int(100 * k)], 1.6); label(c, 'HALF AN HOUR', 560, 250, 100, rot=-.03, col=PAPER, paper=RED)
def j8(c, t, u, d):
    """It saw them go."""
    rect(c, 0, 0, W, H, INK); stars(c, 90); island(c, 330, 640, .40, t); s = since('end6', 'it'); sh = since('end6', 'report') - 1.5; k = 1 - ease(sh / .8) if sh > 0 else ease((t - .3) / .6); eyes_(c, 1180, 330, 1.8, look=lerp(-.6, .8, clamp(t / 5)), k=max(.03, k)) if k > .04 else None; sea(c, 640, t); z = lerp(1.0, .16, ease(clamp(t / (d - .6)))); raft(c, lerp(760, 1230, ease(clamp(t / (d - .6)))), lerp(860, 662, ease(clamp(t / (d - .6)))), z, t, men=3)
q = A
SHOTS_c = [(S0('morn1') - .4, f1), (q('morn1', 'model') - .12, f1b), (S0('morn2') - .08, f2), (q('morn2', 'they', 1) - .1, f3), (S0('morn3') - .08, f4), (q('morn3', 'of') - .12, f4b), (S0('morn4') - .08, f5),
 (S0('bay1') - .4, g1), (S0('bay2') - .08, g2), (S0('bay3') - .08, g3), (S0('b1') - .08, g4), (S0('bay4') - .08, g5), (S0('bay5') - .08, g6), (S0('bay6') - .08, g7), (S0('bay7') - .08, g8), (S0('bay8') - .08, g9),
 (S0('tide1') - .4, h1), (S0('tide2') - .08, h2), (S0('tide3') - .08, h3), (S0('tide4') - .08, h4), (S0('tide5') - .08, h5), (S0('tide6') - .08, h6), (q('tide6', 'and', 2) - .1, h7), (S0('tide7') - .08, h8),
 (S0('half1') - .4, i1), (S0('half2') - .08, i2), (S0('half2b') - .08, i3), (q('half2b', 'teenagers') - .1, i3b), (S0('half3') - .08, i4), (S0('half4') - .08, i5), (S0('half5') - .08, i6), (S0('d1') - .06, i7), (S0('half6') - .08, i8),
 (S0('end1') - .4, j1), (q('end1', 'people') - .1, j2), (S0('end2') - .08, j3), (q('end2', 'a', 1) - .1, j4), (S0('end3') - .08, j5), (S0('end4') - .08, j6), (S0('end5') - .08, j7), (S0('end6') - .15, j8)]
TURNS_c = dict(f1='ink', f2='ink', f4='left', f5='up', g1='ink', g3='left', g4='right', g6='left', g8='left', g9='down', h1='ink', h6='up', h7='down', i1='ink', i3='left', i4='up', i5='left', i7='ink', i8='right', j1='ink', j3='up', j5='ink', j6='left')
