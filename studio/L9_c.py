"""Long 9, part 3: night three. The rain stops and the water does not. The church, the bell, and what the rhyme really is."""
from L9_b import *

# ---------------- helpers ----------------
def milky9(c, t, hz=700, a=1.0, x0=300, x1=1750, seed=8):
    """The Milky Way: a bright band that stands over the valley."""
    def draw(c):
        R = random.Random(seed); P = lambda k: (lerp(x0, x1, k) + 60 * math.sin(k * 5), lerp(820, -160, k) + 70 * math.sin(k * 7 + 1))
        for i in range(70): k = i / 69; x, y = P(k); soft(c, x + R.uniform(-40, 40), y + R.uniform(-30, 30), 150 + 60 * math.sin(k * 9), 110, rgb(('7FA8F0', 'A98CE0', 'E6B8D8')[i % 3]), .045)
        for i in range(70): k = i / 69; x, y = P(k); soft(c, x + R.uniform(-20, 20), y + R.uniform(-20, 20), 60, 44, rgb('F2EAFF'), .05)
        for _ in range(1500): k = R.random(); x, y = P(k); d = R.gauss(0, 78); disc(c, x + d * .8, y + d * .55 + R.gauss(0, 26), R.uniform(.7, 2.3)); fillc(c, (1, 1, 1), R.uniform(.25, .95))
        for _ in range(26): k = R.random(); x, y = P(k); soft(c, x + R.gauss(0, 24), y + R.gauss(0, 20), R.uniform(24, 60), R.uniform(10, 26), rgb('0A1040'), .10)
    s = once(('milky', seed, x0, x1), W, 900, draw); c.save(); c.translate(0, hz - 760); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source_surface(s); c.paint_with_alpha(a * (.92 + .08 * math.sin(t * 1.3))); c.restore()
def rings9(c, x, y, t, a0=1.0, r=520, col='FFE79A', times=None, w=9):
    """What one hears of a bell, as rings."""
    for a, g in times or BELLS:
        for j in range(3):
            v = (t - a - .16 * j) / 1.15
            if 0 < v < 1: c.new_path(); c.arc(x, y, 60 + r * out_cubic(v), 0, 2 * math.pi); c.set_source_rgba(*rgb(col), a0 * g * .75 * (1 - v) ** 1.4); c.set_line_width(w * (1 - .6 * v)); c.stroke()
def beam9(c, x, y, tx, ty, a=.35, spread=.09, L_=None): cone9(c, x, y, math.atan2(ty - y, tx - x), L_ or 1.15 * math.hypot(tx - x, ty - y), spread, a)

# ---------------- night three ----------------
def card3(c, t, u, d): card9(c, 3, t, u, d, 'star9', S0('n3a') + .75)
def d_stars(c, t, u, d):
    """No rain. More stars than anybody has seen here. And the lake is full of them, too."""
    with light_('star9', .60):
        cam = Cam3((-34 + 1.2 * u, -160, 45), (96, 60, 62 + 1.0 * u), 58); sky9(c, cam, 'star9', t); milky9(c, t, cam.hz, 1.0); town9(c, cam, lev9(t), 'star9', t, sky=False, stars_=.95, ripple=.7, extras=[(0, 8 + 7 * i, -18 - (i % 2) * 2, TOPB, lambda c, x, y, k, i=i: (hero(c, x, y, 7.2 * k, pack=True, look=(.3, -.9), mood='calm') if i == 2 else mabel9(c, x, y, 5 * k, t, look=(.3, -.9), mood='wide') if i == 3 else rocker9(c, x, y, 7 * k, t, .04, look=(.3, -.9)) if i == 1 else cow9(c, x, y, 9 * k, t, look=(.2, -.8)) if i == 4 else todd9(c, x, y, 8.4 * k, t, hat=None, look=(.3, -.9)))) for i in range(5)])
    for a, x, y in ((.7, 1240, 150), (2.4, 620, 90)):      # a shooting star
        v = (u - a) / .5
        if 0 < v < 1: xx, yy = x - 520 * v, y + 190 * v; g = cairo.LinearGradient(xx, yy, xx + 230, yy - 84); g.add_color_stop_rgba(0, 1, 1, 1, .95 * (1 - v)); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(xx, yy); c.line_to(xx + 230, yy - 84); c.stroke()
    vignette(c, .35)
def page9(c, x, y, s, day, t, rot=0.0, wet=.5):
    """A page of last week, off somebody's kitchen wall."""
    with At(c, x, y, s, rot): rr(c, -.5, -.56, 1.0, 1.12, .05); fs(c, 'FBF7EC', .035); c.rectangle(-.5, -.56, 1.0, .30); fl8(c, 'D9434A'); rr(c, -.5, -.56, 1.0, 1.12, .05); c.set_source_rgb(*inkk()); c.set_line_width(.035); c.stroke(); text(c, 'LAST', 0, -.345, .17, PAPER); text(c, day, 0, .10, .40, INK); [line(c, [(-.28 + .18 * i, .24), (-.33 + .18 * i, .42)], .040, Q('4A9AE8')) for i in range(4)]
def d_week(c, t, u, d):
    """The river still brings what fell a week ago: it climbs the wall, line by line."""
    wy = lerp(700, 560, clamp(u / max(d, 1))); X = lambda a, sp: 2100 - sp * (u - a)
    with light_('star9', .78):
        c.save(); c.translate(-140, -180); front9(c, -80, 0, y0=60, y1=1500, w=2300); c.restore() if False else c.restore(); col = Q('A8563F'); c.set_source_rgb(*mix(col, INK, .22)); c.paint(); R = random.Random(2)
        for r in range(30):
            line(c, [(0, 40 * r), (W, 40 * r)], 4, inkk(), .30); [line(c, [(q * 90 + (45 if r % 2 else 0), 40 * r), (q * 90 + (45 if r % 2 else 0), 40 * r + 40)], 4, inkk(), .24) for q in range(23)]
        [(c.rectangle(R.randrange(22) * 90 + 3, 40 * R.randrange(26) + 3, 84, 34), fillc(c, (1, 1, 1) if i % 2 else (0, 0, 0), .05)) for i in range(60)]
        for i, (n, y) in enumerate((('TODAY', 330), ('YESTERDAY', 610), ('NIGHT 1', 890))): dusty(c, lambda c: (cl(c, [(150, y), (560, y + 4)], 10, CHALK), chsign(c, n, 160, y - 22, 88, CHALK if i else CYEL, align='l')), 1, 4 + i)
        for i, (dn, a, sp, dy) in enumerate((('MON', -.9, 330, 6), ('TUE', .4, 350, -4), ('WED', 1.55, 340, 8), ('THU', 2.6, 350, 0))): page9(c, X(a, sp), wy - 62 + dy + 10 * math.sin(t * 2 + i), 250, dn, t, .14 * math.sin(t * 1.4 + i * 2) + (-.1 if i % 2 else .12))
        sea9(c, t, 'star9', wy, 9)
        k = popt(u, .15, .25); [line(c, P, w_, q_) for w_, q_ in ((44, INK), (22, SUN)) for P in ([(700, wy + 120), (700, wy - 20 - 40 * k)], [(640, wy + 10 - 0 * k), (700, wy - 24 - 46 * k), (760, wy + 10 - 0 * k)])] if k > .1 else None
    vignette(c, .4)
def d_church(c, t, u, d):
    q8, q1, qt = A('n3b', 5) - .05, A('n3b', 10) - .05, A('n3b', 17) - .1; k = ease((t - q1 + .3) / 1.0)
    with light_('star9', .72):
        cam = mixcam(((-330, -420, 190), (70, 6, 26), 40), ((-330, -190, 72), (-96, 100, 48), 40), k); town9(c, cam, lev9(t), 'star9', t, church=True, clouds=())
        for i, (x, y, n) in enumerate(SQ): sx, sy, q = cam.pt(x + BR / 2, y + BR / 2, 40); kk = popt(t, q8 + .085 * i, .2, 2) * (1 - ease((t - q1 + .1) / .25)); (disc(c, sx, sy - 34, 40 * kk + .01), fill_stroke(c, SUN, 7, INK), text(c, n, sx, sy - 14, 56 * kk + .01, INK)) if kk > .03 else None
        x0, y0 = CHURCH[0], CHURCH[1] - 38; sx, sy, q = cam.pt(x0, y0, 90); kk = popt(t, q1 + .55, .22, 2)
        if kk > .03: disc(c, sx, sy - 50, 50 * kk); fill_stroke(c, SUN, 8, INK); text(c, '9', sx, sy - 26, 70 * kk + .01, INK)
        if t > qt: a = cam.pt(x0 + 26, y0, 86); b = cam.pt(x0 + 26, y0, 36); v = ease((t - qt) / .3); line(c, [(a[0], b[1]), (a[0], lerp(b[1], a[1], v))], 22, INK); line(c, [(a[0], b[1]), (a[0], lerp(b[1], a[1], v))], 9, SUN); [line(c, [(a[0] - 28, yy), (a[0] + 28, yy)], 18, INK) or line(c, [(a[0] - 28, yy), (a[0] + 28, yy)], 7, SUN) for yy in (b[1], lerp(b[1], a[1], v))]; label9(c, 'TALLEST', a[0] + 200, (a[1] + b[1]) / 2, 64, popt(t, qt + .2, .22), SUN)
    vignette(c, .35)
def bell3(c, cam, t):
    """The bell in the tower of the 3D town, seen through its window (from the south)."""
    x, y = CHURCH[0], CHURCH[1] - 46.2
    if cam.path(c, [(x - 4.4, y, 40), (x + 4.4, y, 40), (x + 4.4, y, 51), (x - 4.4, y, 51)]):
        fill_stroke(c, Q('10183A'), max(1.5, .5 * cam.pt(x, y, 45)[2]), inkk()); c.save(); cam.path(c, [(x - 4.2, y, 40.2), (x + 4.2, y, 40.2), (x + 4.2, y, 50.8), (x - 4.2, y, 50.8)]); c.clip(); sx, sy, k = cam.pt(x, y, 50.2)
        with At(c, sx, sy, 62 * k, 1.5 * bellrot(t)): sv(c, 'M-.010 0 C-.035 .02 -.035 .06 -.052 .10 L.052 .10 C.035 .06 .035 .02 .010 0 Z'); fs(c, 'F2C14E', .010); disc(c, 0, .110, .011); fs(c, '6E4A2A', .006)
        c.restore()
def nightroof9(c, t, far=True, eye=(20, -24, 42), to=(-200, 260, 26), hz=470, lev=None, church=True, tod='star9', **k):
    def f(c): cam = farview9(c, t, tod, eye=eye, to=to, level=lev or lev9(t), hz=hz, church=church); (bell3(c, cam, t) if church else None)
    hallroof9(c, t, tod, far=f if far else None, **k)
def d_mayor(c, t, u, d):
    qh = A('n3b', 23) - .05; q = S0('t2'); up = t > q - .1; h = max(0.0, 5.2 * (1 - out_cubic((t - qh) / .28))) if t > qh else None; sq = 1 - .10 * math.sin(math.pi * clamp((t - qh - .26) / .2))
    with light_('star9', .74), Look(c, eas(u, d, 1000, 960), 560, eas(u, d, 1.10, 1.2), box=(0, 0, W, H)):
        nightroof9(c, t); crowdline9(c, t, (120, 250, 1580, 1700, 1820), 800, 320, 12, 'star9', mood=(lambda i: 'happy' if i % 2 else None) if up else None)
        c.save(); c.translate(1080, 930); c.scale(1, sq); todd9(c, 0, 0, 640, t, hat='mayor' if h is not None else None, hatup=h or 0, mood='happy' if up else 'calm', talk=talk('t2', t), look=(-.7, 0) if up else (0, -.8 if h is None and t > qh - .5 else 0), hands=((-.30, -.10 - .02 * math.sin(t * 9)), (.16, .10)) if up else ((-.15, .16), (.15, .16)), blink=bl(t)); c.restore()
        hero(c, 700, 930, 420, look=(.8, -.3), mood='calm' if not up else 'happy', blink=bl(t, 1)); mabel9(c, 1420, 940, 280, t, facing=-1, look=(-.8, -.5), mood='laugh' if up else 'calm')
        bubble9(c, 590, 330, 800, 124, 'EVERYBODY INTO THE TOWER!', 56, k=popt(t, q, .2, 1.8), tail=(330, 70), rot=-.02)
    vignette(c, .4)
def d_load(c, t, u, d):
    """The tanks are loaded. The little ones sit in front."""
    q = A('n3c', 5) - .1; ph = t * 7; y0 = 560
    with light_('star9', .76), Look(c, eas(u, d, 930, 1010), 560, eas(u, d, 1.03, 1.14), box=(0, 0, W, H)):
        nightroof9(c, t, hz=330, z=y0); crowdline9(c, t, (150, 280, 1500, 1640, 1780), y0 - 4, 260, 20, 'star9')
        w = lerp(560, 900, clamp(u / d)); [folk9(c, w - 170 * i, y0 + 92, 300, 27 + i, t, 'star9', vest=True, hop=.04 * abs(math.sin(ph + i))) for i in range(4)]
        hero(c, 1190, y0 + 120, 330, lean=.35, look=(.5, .7), mood='happy', hands=((.16, .22), (.24, .18))); sea9(c, t, 'star9', 830, 8); y = 850 + 8 * math.sin(t * 1.7)
        def front(c):      # the little ones
            for i, (x, kid, a) in enumerate(((-.30, 1, 0), (-.10, 3, .12), (.12, 4, .24), (.32, 2, .5))): kk = popt(t, q - .35 + a, .3, 1.6); (mabel9(c, x, .27 - .30 * (1 - min(1, kk)) * (i == 3), .40, t, kid=kid, vest=True, mood='laugh', look=(math.sin(t * 2 + i), -.2), hands=((-.2, -.18 - .05 * math.sin(t * 8 + i)), (.2, -.18)) if i % 2 else None) if kk > .05 else None)
        tank9(c, 1330, y, 700, t, .012 * math.sin(t * 1.4), front, label=True); tank9(c, 470, y + 36, 640, t, .012 * math.sin(t * 1.2 + 1), lambda c: (todd9(c, -.24, .24, .60, t, hat='mayor', mood='happy'), birdie9(c, .06, .26, .42, t, vest=True, mood='calm', look=(.4, -.3)), folk9(c, .32, .30, .62, 33, t, 'star9', vest=True)))
        sea9(c, t + 3, 'star9', 1006, 9)
    vignette(c, .4)
def d_bell(c, t, u, d):
    """The bell, from inside the tower. There is nobody here. They are all over there."""
    b = BELLS[0][0]; sh = sum(12 * g * math.exp(-(t - a) / .14) * math.sin((t - a) * 60) for a, g in BELLS if t > a)
    with light_('star9', .74), Look(c, 960 + sh, 560, eas(u, d, 1.10, 1.02), box=(-60, 0, W + 60, H)):
        cam = farview9(c, t, 'star9', eye=(-120, 72, 58), to=(20, -10, 40), fov=46, level=lev9(t), church=False, hz=600, extras=[(0, 4 + 5 * (i % 9), -20 + 9 * (i // 9), TOPB, lambda c, x, y, k, i=i: folk9(c, x, y, 7 * k, i, t, 'star9')) for i in range(36)]); wash(c, (.02, .03, .12), .12); bellfry9(c, t, bellrot(t))
    rings9(c, 960, 520, t, .8, 900, times=BELLS[:2]); vignette(c, .45)
def d_count(c, t, u, d):
    """He counts. Everybody is here. So who is ringing?"""
    q = Z('n3d', 2); q2 = A('n3d', 3) - .1; n = int(lerp(537, 612, ease((u - .1) / (q2 - (t - u) - .1)))); done = t > q2; r = ease((t - BELLS[3][0] + .1) / .3)
    with light_('star9', .74), Look(c, eas(u, d, 960, 940), 560, eas(u, d, 1.04, 1.16), box=(0, 0, W, H)):
        nightroof9(c, t); xs = [150 + 118 * i for i in range(15)]; [zed(c, x, 800 + 8 * (i % 3), 300, PEOPLE9[(i * 5 + 2) % 48], t, 0.0, look=(lerp(.0, -.9 if x > 420 else .5, r), -.2 * r), mood='shock' if r > .5 else None, seed=i) for i, x in enumerate(xs) if not 380 < x < 520]
        x = lerp(620, 1080, ease(u / (q2 - (t - u)))); f = (t * 7) % 2 < 1; hero(c, x, 930, 420, look=(.6 - 1.5 * r, -.1), mood='calm' if not done else 'shock', hands=((-.15, .19), (.20, -.06 if f and not done else .0)) if not done else None, talk=.4 * abs(math.sin(t * 9)) if not done else 0)
        birdie9(c, 1380, 930, 330, t, look=(-.7, 0), mood='worry' if done else 'calm'); cow9(c, 1760, 950, 380, t, face=-1, look=(-.6, 0)); todd9(c, 330, 930, 470, t, hat='mayor', mood='uhoh' if r > .4 else 'calm', look=(-.4 if r > .4 else .6, -.2))
        cx, cy = 0, 0
    k = popt(u, .1, .22) if not done else 1 + .18 * hopk(clamp((t - q2) / .35) * .999); label9(c, f'{n} / 612', 960, 190, 88, k, SUN if done else PAPER)
    vignette(c, .42)
def facelit9(c, t, a=1.0, x=960, y=1150, r=1000): g = cairo.RadialGradient(x, y, 20, x, y, r); g.add_color_stop_rgba(0, 1, .88, .55, .62 * a); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
def d_kids(c, t, u, d):
    """The third line, whispered, over a flashlight."""
    m = talk('k3', t); m = .75 * abs(math.sin(t * 7.2)) if m > .02 else 0
    grad(c, 0, 0, 0, H, [(0, '060818'), (1, '1C1A34')]); c.paint(); twinkle(c, t, 520, 14, a=.7)
    with light_('star9', .80), Look(c, 960, 560, eas(u, d, 1.0, 1.14)):
        [head4(c, x, 300 + 18 * (i % 2), 74, PEOPLE9[(i * 7 + 4) % 48], 0.0, look=((960 - x) / 900, .8), mood='shock', t=t, seed=i) for i, x in enumerate((210, 420, 1500, 1710))]; wash(c, (.03, .04, .12), .52)
        bust9(c, 560, 600, 150, 3, t, mood='wide', look=(.6, .3), talk=m, hands=((-1.0, 3.2), (.9, 2.4))); bust9(c, 1360, 600, 150, 1, t, mood='wide', look=(-.6, .3), talk=m, hands=((-.9, 2.4), (1.0, 3.2))); bust9(c, 960, 560, 176, 'mabel', t, mood='calm', look=(0, .1), talk=m, hands=((-.55, 2.25), (.55, 2.25)))
        with At(c, 960, 960, 1, 0): rr(c, -44, -30, 88, 190, 14); fs(c, '3A4468', 12); sv(c, 'M-70 -96 L70 -96 L46 -26 L-46 -26 Z'); fs(c, 'D9434A', 12); oval(c, 0, -98, 68, 18); fill_stroke(c, SUN_L, 8, INK)
    facelit9(c, t, .85 + .06 * math.sin(t * 11), 960, 900, 900); vignette(c, .65)

# ---------------- what it is ----------------
def streak9(c, t, y0, y1, n=40, sp=520, seed=3, a=.5, x0=-100, x1=2020, way=1):
    """The current, from right to left (way=1)."""
    R = random.Random(seed); P = OC['star9']
    for i in range(n): v = R.random(); y = lerp(y0, y1, v); L_ = R.uniform(70, 240) * (.5 + .8 * v); s = sp * (.55 + .7 * v) * R.uniform(.8, 1.2); x = (R.uniform(0, x1 - x0) - way * s * t) % (x1 - x0) + x0; line(c, [(x, y), (x + L_, y - 2)], 3 + 5 * v, rgb(P['crest']), a * (.35 + .5 * R.random()))
def d_river(c, t, u, d):
    """The river leans on the church."""
    q = A('n3e', 4) - .1; k = ease((t - q) / .7); tl = -.02 - .035 * k * (1 + .5 * math.sin(t * 2.2)); wy = 800
    with light_('star9', .74), Look(c, 960, 560, eas(u, d, 1.12, 1.03), box=(0, 0, W, H)):
        sky3(c, 'star9', 640, t); milky9(c, t, 700, .7, 100, 1300); [flat_house9(c, x, 660, 60, i, 'star9') for i, x in enumerate((80, 1840))]; c.rectangle(-40, 640, W + 80, 500); fillc(c, OC['star9']['sea'][1]); streak9(c, t, 650, 790, 22, 260, 5, .35); church9(c, 900, wy + 330, 900, t, tl, bellrot(t))
        sea9(c, t * 1.6, 'star9', wy, 10); streak9(c, t, wy + 30, 1070, 40, 640 + 200 * k, 3, .5)
        c.new_path(); c.move_to(980, wy + 24); h = 60 + 84 * k + 10 * math.sin(t * 5); c.curve_to(1000, wy - h * .3, 1030, wy - h, 1100, wy - h * .94); c.curve_to(1210, wy - h * .8, 1330, wy - 10, 1600, wy + 14); c.line_to(1600, wy + 50); c.line_to(980, wy + 50); c.close_path(); g = cairo.LinearGradient(0, wy - h, 0, wy + 40); g.add_color_stop_rgb(0, *rgb('8FB8EC')); g.add_color_stop_rgb(1, *rgb('2A56A0')); c.set_source(g); c.fill(); curve(c, f'M1000 {wy - h * .2:.1f} C1012 {wy - h * .6:.1f} 1040 {wy - h:.1f} 1100 {wy - h * .94:.1f} C1210 {wy - h * .8:.1f} 1330 {wy - 10} 1600 {wy + 14}', 9, 'E8F4FF', .9, k=1)
        R = random.Random(int(t * 12)); [(disc(c, 1010 + R.uniform(-20, 90), wy - h + R.uniform(-70, 30), R.uniform(4, 12)), fillc(c, 'E8F4FF', .8)) for _ in range(12)]
        kk = popt(t, A('n3e', 6) - .05, .24); label9(c, 'THE RIVER', 1500, 610, 76, kk, rgb('8FD0FF'))
        if kk > .1: [line(c, P, w_, q_) for w_, q_ in ((36, INK), (17, rgb('8FD0FF'))) for P in ([(1500 - 30 * math.sin(t * 5), 705), (1300 - 30 * math.sin(t * 5), 705)], [(1350 - 30 * math.sin(t * 5), 660), (1296 - 30 * math.sin(t * 5), 705), (1350 - 30 * math.sin(t * 5), 750)])]
    vignette(c, .42)
def d_wood(c, t, u, d):
    """Under water: a church is a wooden box that stands on some stones."""
    q = A('n3e', 22) - .1; k = out_back((t - q) / .55, 1.2) if t > q else 0; up = 96 * k + 7 * math.sin(t * 3) * k; sh = 7 * noise(t * 4) * (1 - k) * clamp(u / 1.5)
    grad(c, 0, 0, 0, H, [(0, '2E62AE'), (.35, '14408A'), (1, '061238')]); c.paint()
    with light_('star9', .84), Look(c, 960, 560, eas(u, d, 1.03, 1.10), box=(0, 0, W, H)):
        [(c.save(), c.set_operator(cairo.OPERATOR_SCREEN), poly(c, [(300 + 420 * i, 0), (400 + 420 * i, 0), (260 + 420 * i + 50 * math.sin(t * .6 + i), H), (40 + 420 * i + 50 * math.sin(t * .6 + i), H)]), c.set_source_rgba(.6, .8, 1, .07), c.fill(), c.restore()) for i in range(5)]
        c.new_path(); c.move_to(-40, 900); c.curve_to(400, 860, 1500, 860, 1980, 900); c.line_to(1980, 1120); c.line_to(-40, 1120); c.close_path(); fs(c, '2E5A4A', 10); R = random.Random(4); [curve(c, f'M{x} 890 C{x + 6 + 14 * math.sin(t * 2 + x):.1f} 850 {x - 10 + 20 * math.sin(t * 2 + x):.1f} 820 {x + 26 * math.sin(t * 2 + x):.1f} {790 - 20 * (i % 3)}', 9, '3E7A5A') for i, x in enumerate([60, 130, 240, 1690, 1780, 1880])]
        [(rr(c, 420 + 154 * i + R.uniform(-4, 4), 792 + 52 * j, 148, 50, 14), fs(c, mix(rgb('8A8FA0'), rgb('5E6478'), R.random()), 9)) for j in range(2) for i in range(7)]
        with At(c, 960 + sh, 786 - up, 1, (-.012 if k <= 0 else .010 * math.sin(t * 2)) * 1):
            c.rectangle(-560, -900, 1120, 900); fs(c, 'EFEBE0', 14); [line(c, [(-552, -60 * i), (552, -60 * i)], 6, inkk(), .45) for i in range(1, 14)]; [(sv(c, f'M{x} -250 L{x} -480 C{x} -590 {x + 150} -590 {x + 150} -480 L{x + 150} -250 Z'), fs(c, '1A2A5C', 11), line(c, [(x + 75, -556), (x + 75, -252)], 8, inkk()), line(c, [(x + 4, -400), (x + 146, -400)], 8, inkk())) for x in (-470, -250, 330)]; sv(c, 'M-20 0 L-20 -270 C-20 -360 190 -360 190 -270 L190 0 Z'); fs(c, '8A4638', 12); line(c, [(85, -330), (85, 0)], 8, inkk()); rr(c, -580, -34, 1160, 40, 6); fs(c, 'A9703C', 12)
        if k > .02:
            [(disc(c, 420 + R.uniform(0, 1080), 790 - up * R.random() - 190 * ((t * R.uniform(.5, 1.1) + R.random()) % 1), R.uniform(5, 17)), c.set_source_rgba(.85, .95, 1, .75), c.set_line_width(3.5), c.stroke()) for _ in range(40)]
            [soft(c, 420 + 130 * i, 800, 120, 40, rgb('8AA0B8'), .30 * math.exp(-(t - q) / .8)) for i in range(9)]
        trout9(c, lerp(1880, 1500, ease(u / 2.2)), 640 + 16 * math.sin(t * 1.7), 260, t, face=-1, look=-1, tilt=.02)
        kk = popt(t, A('n3e', 21) - .05, .22) * (1 - ease((t - q + .1) / .15)); label9(c, 'WOOD', 960, 300, 110, kk, SUN); label9(c, 'FLOATS', 960, 300 - .4 * up, 110, popt(t, q + .15, .22), rgb('8FD0FF'))
    vignette(c, .5)
class Mir:
    """with Mir(c): the picture the other way round (the river runs to the left in every shot)."""
    def __init__(s, c): s.c = c
    def __enter__(s): s.c.save(); s.c.translate(W, 0); s.c.scale(-1, 1); return s.c
    def __exit__(s, *a): s.c.restore()
def d_leave(c, t, u, d):
    """It takes a bow. Then it goes."""
    with Mir(c): _leave9(c, t, u, d)
def _leave9(c, t, u, d):
    qb = A('n3f', 3); bow_ = math.sin(math.pi * clamp((t - qb) / 1.05)); g_ = ease((t - T_CHURCH + .12) / .6); go = max(0, t - A('n3f', 8) + .05); x = 1330 + 34 * go ** 1.9; y = 1010 - 60 * g_ + 7 * math.sin(t * 2.4) * g_
    with light_('star9', .74), Look(c, eas(u, d, 940, 1010), 560, 1.05, box=(0, 0, W, H)):
        sky3(c, 'star9', 620, t); milky9(c, t, 700, .75, 500, 1900); c.rectangle(-40, 620, W + 80, 500); fillc(c, OC['star9']['sea'][1]); streak9(c, t, 640, 760, 18, 160, 6, .3, way=-1); church9(c, x, y + 260, 800, t, .035 * math.sin(t * 1.9) * g_, .10 * math.sin(t * 3) * g_, bow_=1.25 * bow_)
        sea9(c, t, 'star9', 860, 8); [curve(c, f'M{x - 200 - 60 * i - 30 * go:.1f} {890 + 24 * i} C{x - 100:.1f} {874 + 24 * i} {x + 240:.1f} {874 + 24 * i} {x + 360 + 50 * i:.1f} {892 + 24 * i}', 6, 'DDEBFF', .5 * g_ * (1 - .25 * i), k=1) for i in range(3)]
        z = 880; poly(c, [(-60, z - 20), (640, z - 20), (760, 1100), (-60, 1100)]); fs(c, '5E5664', 10); line(c, [(-60, z - 20), (640, z - 20)], 9, Q('DCCFB8')); mo = 'shock' if bow_ > .2 or g_ > 0 else None
        [zed(c, 60 + 96 * i, z + 8 * (i % 2), 300, PEOPLE9[(i * 7 + 1) % 48], t, 0.0, look=(.9, -.1), mood=mo, seed=i) for i in range(5)]; birdie9(c, 330, z + 104, 330, t, look=(.9, -.2), mood='gasp' if mo else 'calm'); hero(c, 130, z + 110, 400, look=(.9, -.2), mood='shock'); todd9(c, 520, z + 106, 480, t, hat='mayor', hatup=1.1 * ease((t - qb - .2) / .3) * (1 - ease((t - qb - 1.6) / .3)), hands=((-.15, .16), (.17, -.28 if 0 < t - qb - .2 < 1.7 else .16)), look=(.9, -.2), mood='uhoh')
    vignette(c, .42)
def d_gone(c, t, u, d):
    """Far away, small, and still ringing."""
    with Mir(c): _gone9(c, t, u, d)
def _gone9(c, t, u, d):
    k = clamp(u / d); hz = 600; s = lerp(330, 118, ease(k) ** .8); x = lerp(860, 1230, k); y = hz + lerp(56, 8, k); r = bellrot(t, .5)
    with light_('star9', .70):
        sky3(c, 'star9', hz, t); milky9(c, t, 720, .9, 150, 1500); c.new_path(); c.move_to(-20, hz + 4); [c.line_to(X_, hz - 60 - 46 * math.sin(X_ / 210 + 1) - 30 * math.sin(X_ / 90)) for X_ in range(-20, 1960, 30)]; c.line_to(1960, hz + 4); c.close_path(); fillc(c, OC['star9']['hill'][1])
        g = cairo.LinearGradient(0, hz, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in zip((0, .3, .65, 1), OC['star9']['sea'])]; c.set_source(g); c.rectangle(-10, hz, W + 20, H); c.fill(); R = random.Random(5); [(disc(c, R.uniform(0, W), hz + 20 + (H - hz) * R.random() ** 1.4, R.uniform(1, 2.6)), fillc(c, (1, 1, 1), .25 + .4 * abs(math.sin(t * R.uniform(.6, 2) + i)))) for i in range(110)]
        c.save(); c.rectangle(-10, hz + 2, W + 20, H); c.clip(); c.push_group(); c.save(); c.translate(0, 2 * y); c.scale(1, -1); church9(c, x, y + s * .30, s, t, -.05 * math.sin(t * 1.4), r, lit=.5); c.restore(); gr = c.pop_group(); c.set_source(gr); c.paint_with_alpha(.30); c.restore()
        c.save(); c.rectangle(-10, -10, W + 20, y + 12); c.clip(); church9(c, x, y + s * .30, s, t, .05 * math.sin(t * 1.4), r, lit=.6); c.restore(); [curve(c, f'M{x - s * (.5 + .2 * i):.1f} {y + 6 + 7 * i:.1f} C{x - s * .2:.1f} {y + 7 * i:.1f} {x + s * .3:.1f} {y + 7 * i:.1f} {x + s * (.6 + .2 * i):.1f} {y + 7 + 7 * i:.1f}', 4, 'DDEBFF', .5 - .13 * i, k=1) for i in range(3)]
        rings9(c, x - s * .02, y - s * .22, t, .9, 420 * s / 200, times=BELLS[4:], w=6)
    vignette(c, .55)
def d_elsewhere(c, t, u, d):
    """The little ones were already sitting in the tank."""
    q = A('n3i', 13) - .1; y0 = 560
    with light_('star9', .76), Look(c, eas(u, d, 1010, 940), 560, eas(u, d, 1.16, 1.06), box=(0, 0, W, H)):
        nightroof9(c, t, hz=330, z=y0, church=False); crowdline9(c, t, (120, 240, 360, 480, 1530, 1650, 1780), y0 - 4, 260, 20, 'star9', mood=lambda i: 'shock' if i % 2 else 'sorry'); birdie9(c, 690, y0 + 110, 290, t, look=(.3, .1), mood='worry'); cow9(c, 1200, y0 + 100, 330, t, look=(-.3, .4), chew=0 if t < q else 1); hero(c, 900, y0 + 126, 350, mood='shock', look=(.3, .6), hands=((-.05, .02), (.05, .02)))
        sea9(c, t, 'star9', 830, 8); y = 850 + 8 * math.sin(t * 1.7); tank9(c, 1330, y, 700, t, .012 * math.sin(t * 1.4), lambda c: [mabel9(c, x, .27, .40, t, kid=k, vest=True, mood='wide', look=(-.9, -.2)) for x, k in ((-.30, 1), (-.10, 3), (.12, 4), (.32, 2))], label=True); sea9(c, t + 3, 'star9', 1006, 9)
        k = popt(t, q, .24, 1.7)
        if k > .02: label9(c, 'SOMEWHERE ELSE', 900, 196, 76, k, SUN); b = 7 * math.sin(t * 6); [line(c, P, w_, q_) for w_, q_ in ((34, INK), (16, SUN)) for P in ([(900, 268), (900, 310 + b)], [(862, 278 + b), (900, 316 + b), (938, 278 + b)])]
    vignette(c, .42)
def d_instr(c, t, u, d):
    """Chalk on the roof: one word goes, another one comes."""
    q0, q1 = A('n3j', 3) - .05, A('n3j', 5) - .05; s = clamp((t - q0) / .3); n = int(max(0, (t - q1) / .055))
    with light_('star9', .84), Look(c, 960, 540, eas(u, d, 1.0, 1.08)):
        asphalt9(c, tar=True); dusty(c, lambda c: (chsign(c, 'RHYME', 960, 430, 300, CHALK), cl(c, [(520, 350), (980, 330), (1420, 344)], 24, CPINK, s), cl(c, [(530, 400), (960, 384), (1400, 392)], 20, CPINK, clamp((t - q0 - .22) / .25))), 1, 4); dusty(c, lambda c: chsign(c, 'INSTRUCTIONS', 960, 780, 250, CYEL, show=n), 1, 6) if n > 0 else None
        if 0 < n < 14: x = 330 + 104 * min(12, n); line(c, [(x + 30, 760), (x + 74, 800)], 34, INK); line(c, [(x + 32, 762), (x + 74, 800)], 20, CYEL); disc(c, x + 104, 830, 62); fs(c, SKM, 13); line(c, [(x + 140, 870), (x + 520, 1240)], 150, INK); line(c, [(x + 140, 870), (x + 520, 1240)], 120, Q('F6C93A'))
    vignette(c, .5)
def sepia9(c, a=1.0): c.save(); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.62, .44, .24, a); c.paint(); c.restore(); wash(c, (.55, .38, .20), .16 * a)
def oldphoto9(c, t, x, y, w, h, rot, draw):
    """An old photograph: brown, with a white edge."""
    with At(c, x, y, 1, rot): rr(c, -w / 2 - 34, -h / 2 - 34, w + 68, h + 68, 6); fillc(c, (0, 0, 0), .35); rr(c, -w / 2 - 44, -h / 2 - 44, w + 88, h + 88, 6); fill_stroke(c, rgb('F0E4C8'), 8, INK); c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip(); c.translate(-w / 2, -h / 2); draw(c); c.restore()
OLDFOLK = [(('birdie', 4), .0)]
def nine9(c, t, w, h, up=0.0):
    """Nine people on a roof, a hundred years ago. The girl in front is four."""
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *rgb('E8D6B0')); g.add_color_stop_rgb(1, *rgb('C8A878')); c.set_source(g); c.paint(); [flat_house9(c, x, h * .50, 70, i, 'day9') for i, x in enumerate((90, 210, w - 110))]; c.rectangle(0, h * .47, w, h); fillc(c, 'B49468'); [line(c, [(R_ * 97 % w, h * .50 + (R_ * 37) % (h * .2)), (R_ * 97 % w + 80, h * .50 + (R_ * 37) % (h * .2))], 4, rgb('E8D6B0'), .7) for R_ in range(1, 16)]; z = h * .80; c.rectangle(-10, z - 30, w + 20, h); fs(c, '8A6A4C', 8); line(c, [(-10, z - 32), (w + 10, z - 32)], 10, Q('DCC8A0'))
    with light_('day9', .95):
        for i, (x, p) in enumerate(((.07, 6), (.18, 13), (.29, 20), (.62, 27), (.73, 35), (.84, 41), (.94, 44))): zed(c, w * x, z + 6 * (i % 2), h * .50, PEOPLE9[p], 0, 0.0, mood=None, seed=i, hands=((-.13, .25), (.13, .25)))
        cow9(c, w * .50, z - 6, h * .44, 0, look=(0, .1)); zed(c, w * .40, z + 14, h * .56, PEOPLE9[21], 0, 0.0, seed=9); mabel9(c, w * .52, z + 34, h * .30, 0, kid=3, mood='calm')
def d_before(c, t, u, d):
    c.set_source_rgb(*rgb('2A2016')); c.paint(); k = out_back(u / .3, 1.2)
    with Look(c, 960, 540, eas(u, d, 1.0, 1.10)): oldphoto9(c, t, 960, 560 + 900 * (1 - k), 1240, 700, -.025, lambda c: nine9(c, t, 1240, 700))
    sepia9(c, .85); vignette(c, .6)

# ---------------- the instructions ----------------
PW, PH = 1500, 1000                          # one square of the card
def noentry9(c, x, y, r, k=1.0):
    if k > .02: disc(c, x, y, r * k); c.set_source_rgb(*rgb('D9434A')); c.set_line_width(r * .20); c.stroke(); a = math.pi / 4; line(c, [(x - r * k * math.cos(a), y - r * k * math.sin(a)), (x + r * k * math.cos(a), y + r * k * math.sin(a))], r * .20, rgb('D9434A'))
def tick9(c, x, y, s, k=1.0): line(c, [(x - s * .5, y), (x - s * .12, y + s * .38 * k), (x + s * .55 * k, y - s * .45 * k)], s * .24, rgb('3DAE5E')) if k > .02 else None
def arrow9(c, x, y0, y1, w=60, col='2E6FC4', k=1.0): y = lerp(y0, y1, k); line(c, [(x, y0), (x, y)], w * .55, rgb(col)); line(c, [(x - w, y + math.copysign(w, y0 - y1)), (x, y), (x + w, y + math.copysign(w, y0 - y1))], w * .55, rgb(col))
def safety9(c, t):
    """In case of lake: the folded card from the seat pocket, in four squares."""
    q1, q2, q3, q4 = [A('n3k', i) for i in (0, 9, 22, 29)]; e = len(L['n3k'].words) - 2; qo = A('n3k', e)
    c.set_source_rgb(*rgb('F7F4EA')); c.paint()
    for i in range(4):
        x, y = (i % 2) * PW, 130 + (i // 2) * PH; c.save(); c.translate(x, y); rr(c, 40, 40, PW - 80, PH - 80, 40); fill_stroke(c, rgb(('E4F1FA', 'E6F6EF', 'FBF0DC', 'EAF5DE')[i]), 14, INK); c.save(); rr(c, 47, 47, PW - 94, PH - 94, 34); c.clip()
        if i == 0:
            c.rectangle(0, 760, PW, 400); fillc(c, '7CC4F0'); k1, k2 = ease((t - A('n3k', 5) + .25) / .45), ease((t - A('n3k', 8) + .25) / .45)
            poly(c, [(300, 960), (300, 600), (700, 380), (1100, 600), (1100, 960)]); fill_stroke(c, PAPER, 14, INK); line(c, [(230, 640), (700, 380), (1170, 640)], 70, INK); line(c, [(230, 640), (700, 380), (1170, 640)], 44, rgb('B4524A')); c.rectangle(0, 800, PW, 300); fillc(c, '7CC4F0', .85); cow9(c, 700, lerp(900, 392, k1), 360, t); hero(c, lerp(1290, 960, k2), lerp(860, 540, k2), 330, hands=((-.2, -.2), (.2, -.2)) if k2 > .1 else None, mood='happy' if k2 > .5 else 'calm', look=(-.6, -.4)); arrow9(c, 190, 700, 300, 64, k=.2 + .8 * k1); arrow9(c, 1330, 660, 260, 64, 'FF7A2E', .2 + .8 * k2) if k2 > .02 else None
        if i == 1:
            k = popt(t, A('n3k', 18) - .1, .25); poly(c, [(250, 900), (250, 420), (750, 180), (1250, 420), (1250, 900)]); fill_stroke(c, rgb('9CDCF2'), 16, INK); line(c, [(180, 455), (750, 180), (1320, 455)], 56, INK); line(c, [(180, 455), (750, 180), (1320, 455)], 32, rgb('55606E')); text(c, 'HALL', 750, 400, 110, INK); [c.rectangle(x, 470, 46, 430) or fill_stroke(c, PAPER, 10, INK) for x in (320, 1134)]; trout9(c, 750 + 40 * math.sin(t * 1.4), 640, 620, t); [(disc(c, 1010 + 14 * math.sin(t * 2 + j), 560 - 60 * j, 16 - 3 * j), c.set_source_rgb(*rgb('2E6FC4')), c.set_line_width(7), c.stroke()) for j in range(3)]
            if k > .02: line(c, [(560, 372), (560 + 380 * min(1, k), 350)], 26, rgb('D9434A'))
        if i == 2:
            k = popt(t, A('n3k', 24) - .1, .25, 2); church9(c, 820, 900, 830, t, .04 * math.sin(t * 2), .4 * math.sin(t * 4)); c.rectangle(0, 780, PW, 300); fillc(c, '7CC4F0', .85); hero(c, 290, 800, 330, face=1, mood='calm', look=(.8, 0), facing=1, hands=((-.15, .19), (.2, -.05)) if k < .1 else ((-.15, .19), (.15, .19))); noentry9(c, 880, 480, 330, k)
        if i == 3:
            a = popt(t, A('n3k', e - 1) - .1, .3, 1.5); (toad9(c, 750, 900, 800, .02 * math.sin(t * 2), t, base=False, wave=.2 * math.sin(t * 5)) if a > .05 else None); text(c, '?', 750, 700, 560, INK) if a <= .05 and t > q4 else None
            if t > qo - .1: b = popt(t, qo - .05, .22, 2); label9(c, 'OVERALLS', 1180, 760, 76, b, SUN); line(c, [(1010, 730), (880, 690)], 12, INK) if b > .3 else None
        c.restore(); rr(c, 40, 40, PW - 80, PH - 80, 40); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); disc(c, 160, 160, 84); fill_stroke(c, rgb('2E6FC4'), 12, INK); text(c, str(i + 1), 160, 205, 130, PAPER)
        kt = (S1('n3k') if i == 9 else (A('n3k', 8) + .35, A('n3k', 21) + .3, A('n3k', 27) + .35, 1e9)[i]); tick9(c, PW - 190, 190, 150, popt(t, kt, .22, 2)); (text(c, '?', PW - 190, 240, 190, rgb('D9434A')) if i == 3 and t > qo + .5 else None); c.restore()
    c.rectangle(0, 0, 2 * PW, 130); fillc(c, '2E6FC4'); text(c, 'IN CASE OF LAKE', PW, 104, 110, PAPER, track=6)
def d_list(c, t, u, d):
    """The camera goes from square to square."""
    q = [t - u + .0, A('n3k', 9) - .22, A('n3k', 22) - .22, A('n3k', 28) - .15]; C = [(PW * .5, 130 + PH * .5), (PW * 1.5, 130 + PH * .5), (PW * .5, 130 + PH * 1.5), (PW * 1.5, 130 + PH * 1.5)]; i = max(j for j in range(4) if t >= q[j]); k = ease((t - q[i]) / .34) if i else 1; a = C[max(0, i - 1)]; b = C[i]; x, y = lerp(a[0], b[0], k), lerp(a[1], b[1], k); v = t - q[i]; o = ease(u / .7) if i == 0 else 1; z = lerp(.50, 1.10, o) if i == 0 else 1.10 - .10 * math.sin(math.pi * k); z += .012 * v * (k >= 1)
    c.set_source_rgb(*rgb('3A3448')); c.paint()
    with Look(c, lerp(PW, x, o), lerp(130 + PH, y - 20, o), z): c.save(); c.rectangle(0, 0, 2 * PW, 130 + 2 * PH); c.clip(); safety9(c, t); c.restore(); line(c, [(PW, 130), (PW, 130 + 2 * PH)], 5, (0, 0, 0), .16); line(c, [(0, 130 + PH), (2 * PW, 130 + PH)], 5, (0, 0, 0), .16)
    vignette(c, .22)

# ---------------- four is a toad in overalls ----------------
def d_turn(c, t, u, d):
    """The whole town turns round, one head after the other. He turns round, too, to see who it is."""
    qt = A('n3l', 6) - .5; qm = A('n3l', 9) - .1
    with light_('star9', .76), Look(c, eas(u, d, 900, 1020), 560, eas(u, d, 1.04, 1.18), box=(0, 0, W, H)):
        nightroof9(c, t, church=False); r = lambda x: ease((t - qt - .0007 * x) / .55); F = [(x, 806, 320, (j * 5 + 3) % 48) for j, x in enumerate((60, 185, 310, 440, 700, 830, 960, 1090))]
        [zed(c, x, y, s, PEOPLE9[p], t, 0.0, look=(lerp(-.9, .9, r(x)), 0), face=-1 if r(x) < .5 else 1, seed=p) for x, y, s, p in F]; birdie9(c, 250, 930, 320, t, look=(lerp(-.8, .9, r(250)), 0), facing=-1 if r(250) < .5 else 1); mabel9(c, 470, 950, 270, t, look=(lerp(-.8, .9, r(470)), 0), facing=-1 if r(470) < .5 else 1); hero(c, 690, 930, 410, look=(lerp(-.8, .9, r(690)), 0), facing=-1 if r(690) < .5 else 1, mood='calm'); cow9(c, 1110, 950, 360, t, look=(lerp(-.6, .8, r(1010)), 0), face=-1 if r(1010) < .5 else 1)
        v = ease((t - qm) / .4) - ease((t - qm - .95) / .35); todd9(c, 1500, 930, 560, t, hat='mayor', look=(lerp(-.6, 1.0, v), 0), facing=-1 if v < .5 else 1, mood='calm' if v > .05 or t < qm else 'uhoh', hands=((-.15, .16), (.15, .16)))
    vignette(c, .42)
def d_todd(c, t, u, d):
    """From his face down to what he is wearing. Eight flashlights help."""
    q = A('n3l', 16) - .1; k = ease((t - q) / .9); y = lerp(330, 720, k)
    with light_('star9', .62):
        farview9(c, t, 'star9', eye=(20, -24, 42), to=(-200, 260, 26), level=lev9(t), church=False, hz=470, dim=.35)
        with Look(c, 960, y + 160 - 40 * k, lerp(1.08, 1.32, k)):
            todd9(c, 960, 1240, 1120, t, hat='mayor', mood='uhoh', look=(-.2 + .5 * math.sin(t * 1.4), .0 + .9 * k), hands=((-.16, .17), (.16, .17))) if False else None
            bust9(c, 960, 420, 150, 'todd', t, hat='mayor', mood='uhoh' if u > 1.2 else 'calm', look=(.5 * math.sin(t * 1.6) * (1 - k), .9 * k), hands=((-1.9, 3.1), (1.9, 3.1)), blink=bl(t))
    for i, (x, s_) in enumerate(((-60, 0), (330, .2), (1590, .3), (1980, .1))): a = popt(u, .35 + s_, .15); ty = lerp(430, 640, k); beam9(c, x, 1130, 960, ty, .42 * min(1, a), .11, 1400) if a > .02 else None
    label9(c, 'TODD', 1440, 300, 92, popt(t, A('n3l', 15) - .05, .22) * (1 - ease((t - q) / .3)), PAPER); vignette(c, .5)
def d_ohno(c, t, u, d):
    with light_('star9', .84):
        farview9(c, t, 'star9', eye=(20, -24, 42), to=(-200, 260, 26), level=lev9(t), church=False, hz=470, dim=.45)
        with Look(c, 960, 540, eas(u, d, 1.0, 1.10)): bust9(c, 960, 560, 270, 'todd', t, hat='mayor', mood='uhoh', talk=talk('t3', t), look=(0, .1), hands=((-1.9, 3.4), (1.9, 3.4)))
    [beam9(c, x, 1130, 960, 560, .34, .16, 1300) for x in (-60, 1980)]; vignette(c, .5); fade_out(c, u, d, .3)

NOHUD = {'card3', 'd_before', 'd_list'}
FACTS = [(A('n3a', 18), S1('n3a') + .3, 'National Weather Service')]
SHOTS_C = [(CS[3], card3), (A('n3a', 5) - .10, d_stars), (A('n3a', 18) - .12, d_week), (S0('n3b') - .10, d_church), (A('n3b', 18) - .12, d_mayor), (S0('n3c') - .10, d_load), (A('n3c', 11) - .12, d_bell), (S0('n3d') - .10, d_count), (S0('k3') - .02, d_kids), (S0('n3e') - .05, d_river), (A('n3e', 15) - .10, d_wood), (S0('n3f') - .12, d_leave), (S0('n3g') - .12, d_gone), (S0('n3i') - .12, d_elsewhere), (S0('n3j') - .12, d_instr), (A('n3j', 6) - .12, d_before), (S0('n3k') - .14, d_list), (S0('n3l') - .12, d_turn), (A('n3l', 13) - .14, d_todd), (S0('t3') - .16, d_ohno)]
