"""Long 12, shots of night three (water under the house, HELLO) and night four (the O, the storm)."""
from L12_set import *
from L12_a import writing12, out12, glass12
from pagekit import _hand, hw
FACTS = []; NOHUD = set()
def clouds_by(c, t, v=60, a=.85, n=6, seed=3, y0=120, y1=860, s=1.0):
    """White clouds that go past close to us, when we are up in the air."""
    R = random.Random(seed)
    for i in range(n): w = R.uniform(360, 700) * s; x = (R.uniform(0, 2900) - t * v * R.uniform(.8, 1.4)) % 2900 - 600; cloudbank(c, x, R.uniform(y0, y1), w, w * .26, (1, 1, 1), a * R.uniform(.6, 1), i + seed)
# ================ night three ================
def n3_card(c, t, u, d): card12(c, u, t, 3)
def sitting12(c, x, y, s, t, awake=0.0, **k):
    """He sits in the sand with his legs out, and sleeps."""
    if awake < .5: disc(c, x - .10 * s, y - .70 * s, 1); c.new_path()
    him12(c, x, y, s, t, crouch=1.55, lean=-.20, feet=((.30, .0), (.40, .015)), hands=k.pop('hands', ((-.24, .20), (.10, .17))), mood='tired' if awake < .5 else 'calm', blink=1 if awake < .5 else bl(t), look=(0, .3) if awake < .5 else (.8, .6), tilt=.16 * (1 - awake), **k)
def c_bottle(c, t, u, d):
    T = 1.30; v = clamp(u / T); aw = ease((u - T - .10) / .25); x = lerp(1720, 1016, out_cubic(v)) + 26 * math.sin(max(0, u - T) * 9) * math.exp(-max(0, u - T) * 5)
    def front(c, e):
        c.save(); c.translate(470, 1010); palm12(c, 0, 0, 1500, .10, 2, t, face=-1); c.restore(); sitting12(c, 640, 960, 700, t, aw); bottle12(c, x, 884 - 8 * abs(math.sin(u * 9)) * (1 - v), 250, 1.45 + .10 * math.sin(u * 11) * (1 - v))
        if aw < .5: [text(c, 'Z', 830 + 44 * k + 10 * math.sin(t * 2 + k), 430 - 62 * k, 60 + 22 * k, PAPER, stroke=9) for k in range(3) if u * 2.4 % 4 > k]
        boom12(c, 'TOK', 1010, 720, 110, u - T, PAPER, -.08, .7)
    sea_side(c, t, 'morn12', (960, 590, 1.10), front=front, y0=745, palm=False, seed=6)
def c_ans(c, t, u, d): k = u / d; letter12(c, 'w2', 'sand', lerp(1.05, 1.13, k), 960, 515, -.012, rub=1.0, hot=hot12('g2', kept12('w2'), t))
def c_good(c, t, u, d):
    k1 = popt(t, S0('c2') - .04, .3); inkpaper12(c, 4); g = 610; ink12(c, [(520, g), (760, g - 6), (1010, g + 4), (1280, g - 4), (1500, g + 2), (1800, g)], 9, t, seed=1)
    wash12(c, [(900, 650), (1660, 650), (1660, 880), (900, 880)], .34 * k1, t, 2); ink12(c, [(900, 650), (1660, 650), (1660, 880), (900, 880)], 9, t, k1, seed=3, close=True); [ink12(c, [(920 + 30 * i, 700 + 60 * q + 9 * math.sin(i * 1.1 + t * 3 + q)) for i in range(25)], 6, t, (.8 - .2 * q) * k1, seed=5 + q) for q in range(3)]
    for i, (x, y, f) in enumerate(((1120 + 40 * math.sin(t), 800, 1), (1440 - 50 * math.sin(t * .8), 830, -1))): ink12(c, [(x - 40 * f, y), (x - 6 * f, y - 22), (x + 34 * f, y), (x - 6 * f, y + 22), (x - 40 * f, y), (x - 66 * f, y - 20), (x - 66 * f, y + 20), (x - 40 * f, y)], 7, t, k1, seed=9 + i)      # fish in it
    inkisle12(c, 1190, 606 + 78, 660, t, beam=0, tower=False) if False else None; H_ = [(1060, 606), (1060, 380), (1500, 380), (1500, 606)]; wash12(c, H_, .14, t, 6); ink12(c, H_, 9, t, seed=7); ink12(c, [(1000, 392), (1280, 190), (1560, 392), (1000, 392)], 10, t, seed=8); wash12(c, [(1000, 392), (1280, 190), (1560, 392)], .22, t, 9); ink12(c, [(1150, 606), (1150, 470), (1250, 470), (1250, 606)], 8, t, seed=10); ink12(c, [(1340, 460), (1430, 460), (1430, 540), (1340, 540)], 8, t, seed=11, close=True)
    neigh12(c, 700, 612, 520, t, 'wave', 'happy'); r = popt(t, A('c2', 6) - .12, .3)
    if r > .02: x, y = 330, 1190 - 560 * min(1.04, r); bust(c, x, y, 190, t, mood='happy', look=(.9, -.4), hands=((-1.0, 3.2), (1.62, 1.05)), bends=(1, 1), pack=False); mitten12(c, x + 1.62 * 190, y + .98 * 190, 118, .06, thumb=1, cuff=False)
def c_look(c, t, u, d):
    q = ease((t - A('c2', 10) + .05) / .55); s2 = t > Z('c2', 13) + .22
    shore12(c, t, 'morn12', (lerp(900, 960, ease(u / d)), 560, 1.34), win=0, beam=False, front=lambda c: him12(c, 560, 1000, 620, t, mood='happy' if q < .4 else 'calm' if not s2 else 'shock', look=(lerp(-.3, .95, q), lerp(0, -.35, q)), hands=((-.15, .19), (.15, .19)), blink=bl(t, .9), facing=1))
    boom12(c, 'PLOP', 1130, 610, 84, t - Z('c2', 13) - .16, rgb('9FEFFF'), .06, .7)
def c_rug(c, t, u, d):
    k = ease((t - A('c3', 4) + .12) / .40); y = 905
    home12(c, t, 'morn12', (900, 720, lerp(1.35, 1.48, u / d)), rug=k, actors=lambda c: him12(c, lerp(900, 640, k), 1010, 520, t, mood='calm' if k < .9 else 'shock', look=(.3, .9) if k > .9 else (-.2, .8), facing=-1, lean=-.25 * math.sin(math.pi * k), hands=((-.24, .25), (-.14, .28)) if k < .95 else ((-.17, .16), (.16, .16))))
def c_well(c, t, u, d):
    def who(c): him12(c, 960, 604, 200, t, mood='calm', look=(.2, -.8 if t > A('c3', 13) else 0))
    cutaway12(c, t, rain=0, fill=.10, cam=(lerp(960, 930, u / d), lerp(545, 505, ease(u / d)), 1.08), who=who, flow=0, lab=.24 if t > A('c3', 15) - .05 and False else 0)
    k = popt(t, A('c3', 11) - .12, .25); x, y = 300, 520; q = popt(t, A('c3', 11) + .22, .2, 2.2)
    if k > .02:
        with At(c, x, y, k): rr(c, -90, -20, 180, 120, 14); fs(c, '8E98B4', 9); [line(c, [(-90, 20 + 40 * i), (90, 20 + 40 * i)], 4, INK, .5) for i in (0, 1)]; [line(c, [(w, -20), (w, -150)], 14, Q('8A5A3C')) for w in (-76, 76)]; poly(c, [(-120, -140), (0, -220), (120, -140)]); fs(c, ROOF, 9); line(c, [(0, -140), (0, -70)], 5, INK); rr(c, -26, -70, 52, 44, 8); fs(c, 'B98A5A', 7)
    if q > .03: [(line(c, [(x - 130 * q * s, y - 180 * q), (x + 130 * q * s, y + 100 * q)], 50, INK), line(c, [(x - 130 * q * s, y - 180 * q), (x + 130 * q * s, y + 100 * q)], 30, EMBER)) for s in (-1, 1)]
    r = popt(t, A('c3', 15) - .08, .25)
    if r > .02: line(c, [(1500, 300), (1330, 330)], 8, INK, min(1, r)); label12(c, 'ROOF', 1600, 290, 74, r)
def c_rain(c, t, u, d):
    f = float(np.interp(t, [A('c3', 21), A('c3', 28)], [.16, .92])); lab = float(np.interp(t, [A('c3', 21) - .1, A('c3', 21) + .15, A('c3', 24), A('c3', 24) + .2, A('c3', 27) - .1, A('c3', 27) + .15], [0, .24, .24, .49, .49, .95]))
    cutaway12(c, t, rain=1.0, fill=f, cam=(960, lerp(500, 590, ease(u / (d * .7))), lerp(1.0, 1.04, u / d)), who=lambda c: him12(c, 960, 604, 200, t, mood='happy' if t > A('c3', 27) else 'calm', look=(0, -.8 if t < A('c3', 24) else .9)), lab=lab)
    fact_tag(c, t, A('c3', 24), S1('c3') + 1, 'NATIONAL PARK SERVICE', y=850)
def ring12(c, x, y, s, front, col='FF6A5A'):
    """A swim ring, its back half or its front half."""
    for i in range(8):
        a0, a1 = i * math.pi / 4, (i + 1) * math.pi / 4; am = (a0 + a1) / 2
        if (math.sin(am) > 0) != front: continue
        c.save(); c.translate(x, y); c.scale(1, .34); c.new_path(); c.arc(0, 0, s, a0, a1); c.restore(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*inkk()); c.set_line_width(s * .56); c.stroke_preserve(); c.set_source_rgb(*Q(col if i % 2 else 'FFF6E6')); c.set_line_width(s * .40); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND)
def c_boil(c, t, u, d):
    k = ease((t - A('c4', 6) - .10) / .7); up = popt(t, A('c4', 9) + .05, .4, 1.4); b = ease((u - .2) / .7)
    def act(c):
        him12(c, 1420, 1000, 520, t, mood='calm' if k < .5 else 'shock', look=(.9, -.3) if k < .5 else (-.9, .5), facing=1 if k < .5 else -1, hands=((-.15, .17), (.22, .02 + .01 * math.sin(t * 7))) if k < .5 else ((-.18, .12), (.16, .14)))
        if up > .02: c.save(); c.rectangle(500, 500, 560, 1012 - 500); c.clip(); y = 1090 - 130 * min(1.1, up); ring12(c, 780, y - 40, 92, False); crab12(c, 780, y, 190, t, 1, 1, (.8, -.5), home='shell', claw=.5 + .5 * math.sin(t * 7)); ring12(c, 780, y - 40, 92, True); c.restore()
    home12(c, t, 'morn12', (lerp(1500, 1130, k), lerp(640, 720, k), lerp(1.36, 1.26, k)), rug=1, door=1, glowhole=.7, fire=1, pot=1, boil=b, actors=act, table_=False)
    r = popt(t, A('c4', 3) - .10, .25); m = clamp((t - A('c4', 3)) / 2.0)
    if r > .02 and k < .95: x = lerp(560, 1500, k); label12(c, f'0:{int(60 * m):02d}' if m < 1 else '1:00', x, 300, 130, r * (1 - k), INK, SUN, rim=False)
    fact_tag(c, t, A('c4', 1), A('c4', 14), 'CDC', y=850)
def c_drink(c, t, u, d):
    sky12(c, 'noon12', 620, t, 5, 8); Sea12('noon12', 620).draw(c, t); q = u / d; x, y, r = 960, 560, 235; glug = math.sin(t * 9); bust(c, x, y, r, t, mood='happy', blink=1, look=(0, -.6), tilt=-.10, pack=False, hands=(None, None))
    py = y + r * (.86 - .10 * q) + 7 * glug      # the pot, tipped toward us, in front of his mouth
    [(line(c, [(x + s * r * .80, py), (x + s * r * 1.10, py - r * .02)], r * .30, INK), line(c, [(x + s * r * .80, py), (x + s * r * 1.10, py - r * .02)], r * .17, rgb('F28A78'))) for s in (-1, 1)]
    rr(c, x - r * .88, py - r * .50, r * 1.76, r * 1.02, r * .30); fs(c, 'E8503E', 13); oval(c, x, py + r * .10, r * .70, r * .36); fs(c, 'C93E30', 9); oval(c, x - r * .30, py - r * .02, r * .16, r * .07, -.3); fillc(c, (1, 1, 1), .45); line(c, [(x - r * .80, py - r * .44), (x + r * .80, py - r * .44)], 9, rgb('F28A78'))
    [sleeve(c, (x + s * r * .95, y + r * 2.2), (x + s * r * 1.12, py), r, (-1, 1)[s > 0]) for s in (-1, 1)]
    for i in range(3): v = (t * 1.1 + i / 3) % 1; dx = (-.92, .90, -.80)[i] * r; oval(c, x + dx, py + r * (.35 + 1.1 * v), 9, 14); c.set_source_rgba(*rgb('9CE4FF'), 1 - v); c.fill()
    [boom12(c, 'GLUG', xx, yy, 110, t - (S0('c4') + 4.35 + .52 * i), rgb('BDF4FF'), ro, .6) for i, (xx, yy, ro) in enumerate(((430, 330, -.12), (1500, 460, .10), (420, 610, .08), (1520, 300, -.08)))]
    a = 2 * math.pi * clamp(u / (d - .3)); disc(c, 1640, 720, 118); fill_stroke(c, PAPER, 13); [line(c, [(1640 + 92 * math.sin(k), 720 - 92 * math.cos(k)), (1640 + 104 * math.sin(k), 720 - 104 * math.cos(k))], 7, INK) for k in (i * math.pi / 6 for i in range(12))]; line(c, [(1640, 720), (1640 + 78 * math.sin(a), 720 - 78 * math.cos(a))], 13, EMBER); h = 9 / 12 * 2 * math.pi + a / 12; line(c, [(1640, 720), (1640 + 50 * math.sin(h), 720 - 50 * math.cos(h))], 13, INK); disc(c, 1640, 720, 10); fillc(c, INK)
def frondup12(c, x, y, L_, rot, t=0.0, col='46B45C'):
    """A palm leaf as somebody carries it: its stalk at (x, y), lit from the side."""
    with At(c, x, y, L_, rot): B_ = lambda v: (v, -.16 * math.sin(v * 1.9)); [(lambda p, q, w: (poly(c, [p, (p[0] + .06, p[1] + w * .5), (p[0] + .13, p[1] + w), (p[0] + .10, p[1] + w * .4), q]), fs(c, mix(rgb(col), INK, .08 * (i % 2)), .012)))(B_(.16 + .070 * i), B_(.22 + .070 * i), s * (.05 + .17 * math.sin(math.pi * min(1, .12 + i / 13)))) for s in (-1, 1) for i in range(12)]; P = [B_(v / 14) for v in range(15)]; line(c, P, .038, inkk()); line(c, P, .020, Q('8A6A3C'))
def c_drag(c, t, u, d):
    x = lerp(420, 1130, u / d)
    def front(c, e):
        frondup12(c, x + 60, 720, 780, math.pi - .34 + .03 * math.sin(t * 8), t); him12(c, x, 985, 580, t, mood='happy', look=(.7, 0), **{**walkk(t, 1.35), 'hands': ((-.10, .10), (.10, .06))}); crab12(c, x - 640, 940, 150, t, 6, 1, (.8, -.4), walk=1.0); frondup12(c, x - 600, 868, 190, math.pi - .5, t)
    sea_side(c, t, 'morn12', (960, 560, 1.06), front=front, y0=690, seed=8)
LX12 = lambda j: -640 + 270 * j
def beach12(c, t, tod, cam, word='HELLO', k=None, y=80, h=300, extra=None, top=None, wave=.25, **q):
    """The word on the beach, from straight above. k(j): how much of letter j lies there."""
    top12(c, t, tod, cam, wave=wave + .10 * math.sin(t * 1.1), front=lambda c, z: ([leafletter12(c, ch, LX12(j), y, h, 1 if k is None else k(j), j) for j, ch in enumerate(word)] + [extra(c)] if extra else [leafletter12(c, ch, LX12(j), y, h, 1 if k is None else k(j), j) for j, ch in enumerate(word)]) if z == 'sand' else (top(c) if top else None), **q)
def c_hello(c, t, u, d):
    a0 = A('c5', 11) - .1; kk = lambda j: clamp((t - a0 + .55) / .26 - j * 1.05); n = clamp((t - a0 + .55) / .26 / 1.05, 0, 4.99); x = LX12(n) + 90; m = popt(t, A('c5', 14) - .10, .3)
    def ex(c):
        topman12(c, x + 150, 440 + 20 * math.sin(t * 9), 105, .3 * math.sin(t * 5), (.4, .4)); topman12(c, 0, 0, .01) if False else None
        if m > .02: line(c, [(-722, 80), (-722, 80 + 300 * min(1, m))], 26, INK); [(line(c, [(-756, q), (-688, q)], 26, INK), line(c, [(-756, q), (-688, q)], 13, EMBER)) for q in (80, 80 + 300 * min(1, m))]; line(c, [(-722, 80), (-722, 80 + 300 * min(1, m))], 13, EMBER)
    beach12(c, t, 'noon12', (lerp(-60, -110, u / d), 165, 1.02), k=kk, extra=ex); label12(c, '18 FEET', 480, 866, 88, m, INK, SUN, -.03, rim=False) if m > .02 else None
    fact_tag(c, t, A('c5', 15), S1('c5') + 2, 'FAA', y=850)
def window12(c, t, draw, z=1.0):
    """What one sees through the round window of a small plane."""
    draw(c); c.push_group(); c.rectangle(-10, -10, W + 20, H + 20); c.set_source_rgb(*rgb('E4E9F4')); c.fill(); c.set_operator(cairo.OPERATOR_DEST_OUT); rr(c, 330, 90, 1260, 800, 330); c.set_source_rgba(0, 0, 0, 1); c.fill(); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint(); rr(c, 330, 90, 1260, 800, 330); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke(); rr(c, 286, 46, 1348, 888, 372); c.set_source_rgb(*rgb('B9C2DA')); c.set_line_width(10); c.stroke(); [(disc(c, x, y, 11), fill_stroke(c, rgb('B9C2DA'), 5)) for x, y in ((150, 150), (150, 830), (1770, 150), (1770, 830), (150, 490), (1770, 490))]; vignette(c, .25)
def c_up(c, t, u, d):
    k = ease(u / (d * .8)); z = lerp(.86, .43, k)
    def ex(c):
        q = popt(t, A('c5', 18) + .05, .3); c.save(); c.translate(560, 420); [leafletter12(c, ch, -90 + 40 * j, 0, 42, 1, j) for j, ch in enumerate('HELLO')] if q > .5 else None; c.restore(); topman12(c, 730, 300, 90, -.4, (1, 1))
    def inner(c): beach12(c, t, 'noon12', (lerp(-40, 0, k), lerp(170, 60, k), z), extra=ex); (clouds_by(c, t, 130, .8, 3, 4, 200, 330, .7), clouds_by(c, t, 170, .8, 2, 9, 820, 900, .8)) if k > .3 else None
    window12(c, t, inner)
    q = popt(t, A('c5', 19) - .05, .25)
    if q > .02 : px, py = 960 + (560 - lerp(-40, 0, k)) * z, 540 + (436 - lerp(170, 60, k)) * z; label12(c, '???', px + 150, py + 104, 60, q, PAPER, rgb('E8503E'))
def c_plane(c, t, u, d):
    v = ease(u / d); j = abs(math.sin(u * 7.4)) if u > .5 else 0
    def front(c, e): plane12(c, lerp(2050, 1240, v), lerp(150, 262, v), lerp(420, 620, v), t, .06 * math.sin(t * 2), -1); him12(c, 520, 1000 - 80 * j, 560, t, mood='shock' if u < .6 else 'laugh', talk=.6, look=(.7, -.9), hands=((-.24, -.27 + .05 * math.sin(t * 15)), (.25, -.29 + .05 * math.cos(t * 16))) if u > .45 else ((-.15, .18), (.17, .05)))
    sea_side(c, t, 'noon12', (960, 540, 1.02), front=front, y0=720, seed=5, palm=False)
def c_wing(c, t, u, d):
    e = t - T_WING; ro = .62 * math.sin(e * 9.0) * min(1, e / .15) * math.exp(-max(0, e - 1.2) * 2) if e > 0 else 0; vgrad(c, [(0, '2F9FE4'), (1, 'BDEBFA')]); clouds_by(c, t, 420, .9, 7, 5, 90, 980, 1.0); plane12(c, 930, 520 + 10 * math.sin(t * 2), 1500, t, ro, 1)
    for s in (-1, 1):
        if 0 < e < 1.5: x = 930 + (240 if s > 0 else -640); [curve(c, f'M{x + 120 * k} {200 if s > 0 else 830} C{x + 120 * k + 30} {(200 if s > 0 else 830) - 26 * s} {x + 120 * k + 60} {(200 if s > 0 else 830) - 26 * s} {x + 120 * k + 90} {200 if s > 0 else 830}', 11, (1, 1, 1), .8 * abs(math.sin(e * 9))) for k in (0, 1)]
def c_home(c, t, u, d):
    k = ease(u / d); s = ease((t - A('c6', 18)) / .9)
    def front(c, e): w = math.sin(t * 13); him12(c, 640, 1000, 600, t, mood='laugh' if s < .15 else 'calm' if s < .8 else 'sad', look=(.8, lerp(-.5, -.2, k)), hands=((-.15, .19), (lerp(.24 + .05 * w * (1 - s), .15, s), lerp(-.27, .19, s))), blink=bl(t, .4))
    sea_side(c, t, 'noon12', (960, 540, 1.02), front=front, y0=720, seed=5, far=lambda c: plane12(c, lerp(1020, 1560, k), lerp(300, 386, k), lerp(330, 46, k ** .7), t, 0, 1), palm=False)
def c_write1(c, t, u, d): writing12(c, t, 'w3', 'w3', 'eve', z=1.10, y=520); vignette(c, .3)
def c_write2(c, t, u, d):
    def act(c): him12(c, 1240, 900, 420, t, mood='happy', look=(.1, .6), hands=((-.15, .10), (.12 + .012 * math.sin(t * 23), .06)), crouch=.35); table12(c, 1020, 700, 430); pad12(c, 1230, 668, 200, pen=False); bottle12(c, 1090, 600, 170, 0, letter=0, cork=0); pen12(c, 1256 + 5 * math.sin(t * 23), 640, 130, -.9); [crab12(c, x, y, s, t, i, f, (.7, l_), blink=bl(t, i * .8)) for i, (x, y, s, f, l_) in enumerate(((1390, 676, 120, -1, -.1), (760, 900, 170, 1, -.6), (900, 960, 180, 1, -.7), (1560, 930, 170, -1, -.7), (1700, 986, 190, -1, -.7), (1050, 1010, 170, 1, -.9)))]
    home12(c, t, 'eve12', (1210, 640, lerp(1.34, 1.42, u / d)), lamp_=1, dark=.25, table_=False, actors=act); vignette(c, .35)
def c_hi(c, t, u, d):
    sky12(c, 'eve12', 430, t, 4, 9); Sea12('eve12', 430).draw(c, t); c.rectangle(0, 560, W, 600); fillc(c, rgb('F6C79C')); line(c, [(0, 560), (W, 560)], 9, INK, .5)
    with light12('eve12'):
        n = 0
        for r, (y, s, m) in enumerate(((640, 150, 7), (780, 190, 6), (930, 230, 6))): [crab12(c, 960 + (i - (m - 1) / 2) * s * 1.62, y - 16 * abs(math.sin(t * 8 + i + r)), s, t + i, i + 3 * r, 1 if i % 2 else -1, (0, -.2), claw=.5 + .5 * math.sin(t * 11 + i * 1.3 + r)) for i in range(m)]
    k = popt(t, wd('w3', 'hi') - .08, .22); (text(c, 'HI!', 960, 330, 250 * k, PAPER, stroke=30 * k) if k > .03 else None)
def c_tide(c, t, u, d):
    k = ease(u / (d * .98)) * .30 + .02; P = upto12(tidepath12(), k); x, y = P[-1]; map12(c, t, (lerp(880, 1010, ease(u / d)), 500, 1.30), tide=k, over=lambda c: bottle12(c, x, y - 40, 110, .5 + .2 * math.sin(t * 5))); vignette(c, .25)
# ================ night four ================
def n4_card(c, t, u, d): card12(c, u, t, 4)
def d_tide(c, t, u, d):
    g = clamp((t - T_O + .35) / 1.7); w = .30 + .72 * math.sin(math.pi * clamp((t - T_O + 1.1) / 2.4)) ** 1.2 if t > T_O - 1.1 else .30
    def front(c, z):
        if z != 'sand': return
        [leafletter12(c, ch, LX12(j), 80, 300, 1, j) for j, ch in enumerate('HELL')]; leafletter12(c, 'O', LX12(4), 80, 300, 1, 4, gone=g, drift=(560, 520), turn=1.0)
    top12(c, t, 'night12', (lerp(-40, 60, ease(u / d)), lerp(170, 220, ease(u / d)), lerp(.94, 1.02, u / d)), wave=w, on=1.0, sun_=0, front=front); vignette(c, .4)
def d_hell(c, t, u, d):
    x = 556
    beach12(c, t, 'morn12', (40, 190, .94), 'HELL', extra=lambda c: topman12(c, x, 210, 110, -1.35, (0, 0), look=.10 * math.sin(t * 1.3)), top=None)
def d_face(c, t, u, d):
    sky12(c, 'morn12', 640, t, 4, 7); Sea12('morn12', 640).draw(c, t); bust(c, 960, 520, 250, t, mood='tired', look=(0, .3), pack=False, tilt=.05 * math.sin(clamp(u / .8) * math.pi * 2) * 0, blink=1 if .25 < u < .38 else 0, hands=((-1.0, 3.0), (1.0, 3.0))); crab12(c, 1560, 900, 300, t, 8, -1, (-.7, -.5), blink=bl(t, .7), home='shoe')
def d_bottle(c, t, u, d):
    k = out_cubic(u / .55); beach12(c, t, 'morn12', (lerp(150, 330, ease(u / d)), 200, lerp(1.02, 1.24, ease(u / d))), 'HELL', extra=lambda c: (bottle12(c, LX12(4) + 100, lerp(700, 240, k), 330, .10 + .6 * (1 - k)), topman12(c, 830, 260, 110, -1.35, (0, .6 * ease((u - .6) / .4)))), wave=.25 + .7 * (1 - k))
def d_ans(c, t, u, d): k = u / d; letter12(c, 'w3', 'sand', lerp(1.08, 1.20, k), 960, 530, .010, rub=1.0, hot=hot12('g3', kept12('w3'), t))
def d_know(c, t, u, d):
    c.set_source_rgb(*rgb('FFC23D')); c.paint(); [(poly(c, [(960, 600), (960 + 1700 * math.cos(a), 600 + 1700 * math.sin(a)), (960 + 1700 * math.cos(a + .13), 600 + 1700 * math.sin(a + .13))]), fillc(c, 'FFD97A')) for a in (i * math.pi / 12 + u * .12 for i in range(24))]; k = popk(u + .05, .3); bust(c, 960, 1060 - 520 * min(1.02, k), 270, t, mood='cross' if t > A('d3', 4) - .1 else 'shock', look=(.1, 0), pack=False, hands=((-1.35, 1.55), (1.35, 1.55)) if t > A('d3', 4) - .1 else ((-1.0, 3), (1.0, 3)))
def d_never(c, t, u, d):
    q = t > A('d3', 14) - .1; k = popt(t, A('d3', 14) - .12, .3); inkpaper12(c, 5)
    if k > .02: inkisle12(c, 1330, 850, 480 * min(1.05, k), t, beam=.5 + .5 * math.sin(t * 6), house=False); neigh12(c, 1290, 800, 430 * min(1.04, k), t, 'help', 'sad', look=-.6)
    with light12('morn12'): bust(c, 520, 560, 215, t, mood='calm' if not q else 'soft' if False else 'sad', look=(0, .6) if not q else (.95, .1), pack=False, hands=((-.9, 3.0), (.10, 1.9)) if q else ((-1.0, 3.0), (1.0, 3.0)), blink=bl(t))
    if not q:
        r = popt(u, .06, .25); bubble12(c, 1230, 330, 760, 250, (800, 500), r); (_hand(c, 'I need help.', 1230 - hw('I need help.', 118) / 2, 366, INKW, min(1, r), 118) if r > .5 else None); x2 = popt(t, A('d3', 9) - .08, .2, 2.2); (line(c, [(900, 340), (900 + 660 * min(1, x2), 330)], 30, EMBER) if x2 > .03 else None)
def d_leaves(c, t, u, d):
    a, b = T_LEAF; mv = ease((t - a + .45) / .55); k2, k3 = popt(t, a + .25, .25), popt(t, b - .25, .25)
    def ex(c):
        x, y, h = LX12(3), 80, 300; leafletter12(c, 'L', x, y, h, 1, 3, only=(0,))
        if mv < .98: c.save(); q = mv; c.translate(0, -150 * q); leafletter12(c, 'L', x, y, h, 1, 3, only=(1,)); c.restore()
        else: leafletter12(c, 'P', x, y, h, 1, 3, only=(3,))
        for i, kk in ((1, k2), (2, k3)):
            if kk > .02: leafletter12(c, 'P', x, y, h, 1, 3, only=(i,), col='7BD968' if kk < 1 else '46B45C')
        topman12(c, x + 330 - 60 * k3, 150 + 90 * mv, 110, -1.2 + .3 * math.sin(t * 6) * (1 if mv < 1 or k3 < 1 else 0), (.6, .6) if k3 < 1 else (1, 1)); [crab12(c, x + 420 + 96 * i, 40 - 70 * i, 90, t, i + 4, -1, (-.6, 0), walk=1.0) for i in range(2)]
    z = ease((t - b - .1) / .8); beach12(c, t, 'morn12', (lerp(60, -90, z), lerp(200, 180, z), lerp(1.16, .98, z)), 'HEL', extra=ex)
# ---------------- it is true ----------------
def dude12(c, x, y, s, t, col, skin, hair, wave=1.0, ph=0.0):
    """One of the three, from straight above."""
    with At(c, x, y, s): c.save(); c.translate(.14, .18); oval(c, 0, 0, .46, .32); fillc(c, (.30, .22, .20), .28); c.restore(); [(line(c, [(k * .30, 0), (k * .50, -.62 + .10 * math.sin(t * 11 + ph + k))], .20, INK), line(c, [(k * .30, 0), (k * .50, -.62 + .10 * math.sin(t * 11 + ph + k))], .11, rgb(skin)), disc(c, k * .50, -.66 + .10 * math.sin(t * 11 + ph + k), .10), fill_stroke(c, rgb(skin), .04)) for k in (-1, 1)]; oval(c, 0, .03, .38, .22); fill_stroke(c, rgb(col), .05); disc(c, 0, -.02, .22); fill_stroke(c, rgb(hair), .05)
def pikelot12(c, t, cam, plane=None):
    P = OC['noon12']; deep, mid, shal = rgb(P['sea'][3]), rgb(P['sea'][2]), rgb(P['sea'][1]); c.set_source_rgb(*deep); c.paint()
    def blob(k, sx=1.0, sy=1.0):
        A_ = [(760 * k * sx * (1 + .07 * math.sin(2 * a + .4) + .05 * math.sin(3 * a)) * math.cos(a), 330 * k * sy * (1 + .07 * math.sin(2 * a + .4) + .05 * math.sin(3 * a)) * math.sin(a)) for a in (i / 40 * 2 * math.pi for i in range(40))]; poly(c, A_)
    with light12('noon12'), Look(c, *cam):
        R = random.Random(5); [line(c, [(x - q, y), (x, y - 7), (x + q, y)], 6, mix(deep, rgb(P['crest']), .35), .4) for x, y, q in ((R.uniform(-2500, 2500), R.uniform(-1500, 1500), R.uniform(20, 70)) for _ in range(90))]
        for k, col in ((1.5, mix(deep, mid, .6)), (1.3, mid), (1.14, shal), (1.0, rgb(P['sand'][0]))): blob(k); fillc(c, col)
        blob(1.02); c.set_source_rgba(1, 1, 1, .85); c.set_line_width(11); c.stroke(); blob(.62, .92, .62); fillc(c, mix(rgb(P['leaf']), INK, .12)); R = random.Random(8); [oval(c, R.uniform(-400, 380), R.uniform(-90, 80), R.uniform(40, 90), R.uniform(30, 60)) or fillc(c, mix(rgb(P['leaf']), (1, 1, .5) if i % 2 else INK, R.uniform(.05, .22))) for i in range(26)]; [frond12(c, 520 * math.cos(a), -20 + 40 * math.sin(a * 3), 150, a, seed=i) for i, a in enumerate((.2, 2.9))]
        [leafletter12(c, ch, -190 + 104 * j, 176, 110, 1, 20 + j, col='8FBF55') for j, ch in enumerate('HELP')]; [dude12(c, 330 + 74 * i, 226 + 14 * (i % 2), 74, t, col, sk, h, ph=i * 1.4) for i, (col, sk, h) in enumerate((('4C8AE8', '9A6A4A', '2A2230'), ('E8503E', 'A87450', '2A2230'), ('F2C14E', '8A5C40', '3A3040')))]
        if plane: planetop12(c, plane[0] + 60, plane[1] + 150, plane[2], plane[3], True, .28); planetop12(c, *plane)
def d_true1(c, t, u, d):
    v = clamp((u - .2) / (d + .1)); pikelot12(c, t, (lerp(-10, 30, v), lerp(90, 130, v), lerp(1.12, 1.32, ease(u / d))), plane=(lerp(-1500, 1250, v), lerp(-330, -120, v), 620, .10)); label12(c, '2024', 1500, 230, 120, popt(t, A('d3b', 6) - .10, .25), INK, SUN, .03, rim=False); fact_tag(c, t, S0('d3b') + .3, S1('d3b') + .4, 'U.S. COAST GUARD', y=850)
def man12(c, x, y, r, t, shirt, skin, hair, beard=False, wave=0.0, ph=0.0):
    """One of the three, happy, from the waist up."""
    lw = r * .115; sv(c, f'M{x - r * 1.15} {y + r * 5} C{x - r * 1.2} {y + r * 1.7} {x - r * .9} {y + r * 1.1} {x} {y + r * 1.0} C{x + r * .9} {y + r * 1.1} {x + r * 1.2} {y + r * 1.7} {x + r * 1.15} {y + r * 5} Z'); fs(c, shirt, lw); disc(c, x, y, r); fs(c, skin, lw); c.save(); disc(c, x, y, r); c.clip(); (oval(c, x, y + r * .85, r * .95, r * .52), fillc(c, Q(hair))) if beard else None; oval(c, x, y - r * .92, r * 1.2, r * .55); fillc(c, Q(hair)); c.restore(); disc(c, x, y, r); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke()
    [(c.new_path(), c.arc(x + k * r * .36, y + r * .08, r * .15, math.pi * 1.1, math.pi * 1.9), c.set_source_rgb(*inkk()), c.set_line_width(lw * .8), c.stroke()) for k in (-1, 1)]; c.new_path(); c.arc(x, y + r * .30, r * .34, .15, math.pi - .15); c.close_path(); fs(c, 'FFF6E6', lw * .7)
    if wave: hx, hy = x + r * 1.5, y - r * (.55 + .12 * math.sin(t * 12 + ph)); arm10(c, (x + r * .9, y + r * 1.75), (hx, hy), r, -1, skin, skin, .40)
def d_true2(c, t, u, d):
    k = ease(u / d); sky12(c, 'eve12', 560, t, 5, 5); w = Sea12('eve12', 560)
    def boat(c):
        with light12('eve12'):
            x, y = lerp(860, 1000, k), 730 + 8 * math.sin(t * 1.6); c.save(); c.rectangle(-100, -200, W + 200, y + 200); c.clip(); [man12(c, x - 230 + 220 * i, y - 210 - 14 * (i % 2), 86, t, col, sk, h, b, i == 2, i) for i, (col, sk, h, b) in enumerate((('4C8AE8', '9A6A4A', '2A2230', True), ('E8503E', 'A87450', '2A2230', False), ('F2C14E', '8A5C40', '3A3040', True)))]; c.restore()
            sv(c, f'M{x - 620} {y - 70} L{x + 640} {y - 110} C{x + 590} {y + 40} {x + 500} {y + 130} {x + 380} {y + 140} L{x - 520} {y + 140} C{x - 590} {y + 90} {x - 620} {y + 10} {x - 620} {y - 70} Z'); fs(c, 'F9FBFF', 14); poly(c, [(x + 330, y - 98), (x + 430, y - 101), (x + 350, y + 139), (x + 250, y + 139)]); fl8(c, 'FF6A2E'); poly(c, [(x + 446, y - 102), (x + 476, y - 103), (x + 396, y + 139), (x + 366, y + 139)]); fl8(c, '2F62C4'); line(c, [(x - 615, y - 60), (x + 636, y - 98)], 22, inkk()); line(c, [(x - 615, y - 60), (x + 636, y - 98)], 10, Q('B9C2DA'))
    w.draw(c, t, ins=((6, boat),)); label12(c, '2 DAYS LATER', 470, 250, 84, popt(t, A('d3b', 12) - .10, .25), INK, SUN, -.03, rim=False); label12(c, 'HOME', 1420, 250, 104, popt(t, A('d3b', 17) - .10, .25), PAPER, rgb('1F9A6E'), .03); fact_tag(c, t, S0('d3b') + .3, S1('d3b') + .4, 'U.S. COAST GUARD', y=850)
# ---------------- the storm ----------------
def d_noplane(c, t, u, d):
    k = ease((t - A('d4', 3)) / .8); f = flash12(t)
    def far(c): [cloudbank(c, lerp(2000, 300, k) + 330 * i, 210 + 60 * (i % 2), 460, 210, rgb('2A3450'), .96, i) for i in range(5)] if k > .01 else None
    sea_side(c, t, 'gray12', (960, 540, 1.02), y0=735, seed=5, palm=False, storm=.35 * k, far=far, front=lambda c, e: him12(c, 640, 1000, 600, t, mood='calm' if k < .3 else 'shock', look=(.5, -1), hands=((-.15, .19), (.10, -.20)) if k < .4 else ((-.20, .10), (.20, .10)), lean=-.10 * k, blink=bl(t, 1)))
    wind12(c, t, .7 * k); rain12(c, t, .45 * ease((k - .5) * 2)); bolt12(c, 1390, 170, 620, t - BOLTS[0], 2); wash(c, (.02, .03, .10), .30 * k); (wash(c, (1, 1, 1), .55 * f) if f > .02 else None)
def d_waves(c, t, u, d):
    f = flash12(t); sky12(c, 'storm12', 560, t, 0, 4); [cloudbank(c, -120 + 330 * i + 30 * math.sin(t * .6 + i), 130 + 60 * (i % 2), 430, 190, rgb('141E30'), .96, i) for i in range(8)]; bolt12(c, 420, 110, 560, t - BOLTS[1], 5); w = Sea12('storm12', 560, amp=1.7, sharp=1.0, foam=.95); v = clamp((t - A('d4', 9) + .05) / 1.6)
    w.draw(c, t, ins=((3, lambda c: isle12(c, 960, 760, .98, t, 'storm12', 1, th12(t, 2.6), 1, wind=3.2, a=.6)),))
    if 0 < v < 1:      # one of them goes all the way over
        x = lerp(-900, 2300, v); hgt = 330 * math.sin(math.pi * v) ** .6; sv(c, f'M{x - 1100} 1100 C{x - 700} {820 - hgt * .5} {x - 300} {760 - hgt} {x + 40} {770 - hgt} C{x + 220} {780 - hgt} {x + 250} {840 - hgt * .7} {x + 150} {860 - hgt * .5} C{x + 330} {900 - hgt * .2} {x + 420} 1000 {x + 520} 1100 Z'); g = cairo.LinearGradient(0, 760 - hgt, 0, 1050); g.add_color_stop_rgba(0, *rgb('3E7E94'), .94); g.add_color_stop_rgba(1, *rgb('12384E'), .96); c.set_source(g); c.fill(); [curve(c, f'M{x - 640 + 150 * q} {900 - hgt * (.42 - .10 * q)} C{x - 380 + 120 * q} {850 - hgt * (.80 - .16 * q)} {x - 160 + 70 * q} {850 - hgt * (.86 - .16 * q)} {x + 70 + 20 * q} {900 - hgt * (.62 - .14 * q)}', 9 - 2 * q, rgb('8FC6D2'), .55 - .1 * q) for q in range(3)]; curve(c, f'M{x - 700} {830 - hgt * .5} C{x - 480} {790 - hgt * .8} {x - 260} {760 - hgt} {x + 40} {770 - hgt} C{x + 220} {780 - hgt} {x + 250} {840 - hgt * .7} {x + 150} {860 - hgt * .5}', 26, (1, 1, 1), .92); R = random.Random(6); [(disc(c, x + R.uniform(-160, 330), 800 - hgt + R.uniform(-130, 130), R.uniform(6, 24)), fillc(c, (1, 1, 1), .8)) for _ in range(26)]
    rain12(c, t, .55); vignette(c, .4); (wash(c, (1, 1, 1), .5 * f) if f > .02 else None)
def d_in(c, t, u, d):
    f = flash12(t); n = 19; v = u / d; T1 = A('d4', 20) - .10; m = max(1, min(19, int(1 + 19 * clamp((u + .25) / (T1 + .55 - (S0('d4') + 0) - (A('d4', 16) - .10 - S0('d4')))))))
    def back(c): pass
    def act(c):
        for i in range(19):      # from the door on the left, around the table and up the stairs
            q = u * .62 - i * .085
            if q < 0: continue
            P = [(-160, 960), (520, 985), (1180, 985), (1500, 900)] + [(1575 + 170 * math.cos(-.9 + j * .62), 862 - 108 * j) for j in range(9)]; dist = [0]; [dist.append(dist[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(P, P[1:])]; w = q * 1150
            if w > dist[-1]: continue
            j = max(k for k in range(len(dist) - 1) if dist[k] <= w); g = (w - dist[j]) / (dist[j + 1] - dist[j]); crab12(c, lerp(P[j][0], P[j + 1][0], g), lerp(P[j][1], P[j + 1][1], g), 128, t + i * .3, i, 1, (.6, -.3), walk=1.0, mood='calm')
        him12(c, 300, 1000, 560, t, mood='shock', look=(.8, .8), hands=((-.17, .14), (.17, .14)))
    watch12(c, t, (960, 610, 1.03), tod='storm12', letters=('w1', 'w2'), amb=.62, actors=act, storm=1); k = popt(t, T1, .25, 2.0); (text(c, '19', 1060, 420, 260 * k, SUN, stroke=30 * k) if k > .03 else None); wash(c, (.75, .85, 1), .35 * f); vignette(c, .35)
def d_write1(c, t, u, d): f = flash12(t); writing12(c, t, 'w4', 'w4', 'night', z=1.10, y=520, dark=.10); vignette(c, .45); wash(c, (.80, .88, 1), .45 * f)
def d_write2(c, t, u, d): f = flash12(t); writing12(c, t, 'w4', 'w4', 'night', z=1.05, y=490, dark=.10); vignette(c, .45); wash(c, (.80, .88, 1), .45 * f)
def d_hat(c, t, u, d):
    f = flash12(t); a = wd('w4', 'took') - .05; v = clamp((t - a) / 1.0); hx, hy = lerp(1080, 1290, v), lerp(384, 700, v) - 320 * math.sin(math.pi * min(1, v * 1.02)) * .8; s = 470; r = s * .185; land = v >= 1
    def act(c):
        kw = dict(mood='happy' if t > a + .4 else 'shock', look=(.8, 0), lean=-.10, hands=((-.20, .10), (.30, .06)) if t > a else ((-.16, .16), (.17, .16)))
        if v > 0:
            with nohat12(): him12(c, 1000, 742, s, t, **kw)
        else: him12(c, 1000, 742, s, t, **kw)
        crab12(c, 1300, 742, 150, t, 5, -1, (-.6, -.7), home='shell', claw=1 if land else .4)
        if v > 0: cap12(c, hx if not land else 1300 + 4 * math.sin(t * 9), hy if not land else 664, r * (1 if not land else .80), 7.0 * v if not land else .05)
    gallery12(c, t, 'storm12', (1030, 520, 1.18), 1, th12(t, 1.2), act, storm=1); wind12(c, t, .75, 8, 6, 1); rain12(c, t, .6, slant=.30); (wash(c, (1, 1, 1), .5 * f) if f > .02 else None); vignette(c, .35)
def d_throw(c, t, u, d):
    f = flash12(t); v = clamp((t - A('d5', 1) - .15) / .9); w = clamp((t - A('d5', 1) + .25) / .30); s = 470
    def act(c):
        him12(c, 1130, 742, s, t, mood='cross', look=(.9, -.3), lean=lerp(-.22, .24, w), hands=((-.18, .12), (lerp(-.16, .30, w), lerp(-.24, -.10, w)))); (bottle12(c, 1130 - 110, 742 - s * .86, 120, -.5) if w < .55 else None)
        if v > 0: x, y = lerp(1300, 2060, v), lerp(330, 470, v) - 260 * math.sin(math.pi * v * .9); bottle12(c, x, y, lerp(120, 46, v), 12 * v)
    gallery12(c, t, 'storm12', (lerp(1060, 1160, ease(u / d)), 500, 1.12), 1, th12(t, .1), act, storm=1); wind12(c, t, .7, 8, 6, 1); rain12(c, t, .6, slant=.30); bolt12(c, 1560, 130, 560, t - BOLTS[5], 8); (wash(c, (1, 1, 1), .5 * f) if f > .02 else None); vignette(c, .35)
def d_mail(c, t, u, d):
    f = flash12(t); sky12(c, 'storm12', 400, t, 0, 4); [cloudbank(c, -120 + 330 * i + 30 * math.sin(t * .6 + i), 120 + 50 * (i % 2), 430, 190, rgb('141E30'), .96, i) for i in range(8)]; bolt12(c, 1480, 100, 460, t - BOLTS[6], 11); w = Sea12('storm12', 400, amp=2.0, sharp=1.0, foam=.95)
    def b(c): x = lerp(700, 1080, u / d); y = w.at(6, x, t); s = 300; bottle12(c, x, y - 90 - 40 * math.sin(t * 2.2), s, .45 + .55 * math.sin(t * 2.6))
    w.draw(c, t, ins=((6, b),)); rain12(c, t, .6); q = max(0, math.sin(t * 1.1)); screen(c, 960, 300, 1200, rgb('FFF0C0'), .16 * q); vignette(c, .5); (wash(c, (1, 1, 1), .5 * f) if f > .02 else None)
SHOTS_B = [(CS[3], n3_card), (S0('c1') - .10, c_bottle), (S0('g2') - .12, c_ans), (S0('c2') - .12, c_good), (A('c2', 9) - .10, c_look), (S0('c3') - .10, c_rug), (A('c3', 6) - .10, c_well), (A('c3', 16) - .10, c_rain), (S0('c4') - .10, c_boil), (A('c4', 14) - .10, c_drink), (S0('c5') - .12, c_drag), (A('c5', 11) - .10, c_hello), (A('c5', 17) - .10, c_up), (S0('c6') - .12, c_plane), (T_WING - .16, c_wing), (A('c6', 9) - .10, c_home), (S0('w3') - .12, c_write1), (A('w3', 16) - .08, c_write2), (A('w3', 25) - .08, c_hi), (S0('c8') - .12, c_tide),
           (CS[4], n4_card), (S0('d1') - .10, d_tide), (A('d1', 12) - .10, d_hell), (A('d1', 19) - .12, d_face), (S0('d2') - .12, d_bottle), (S0('g3') - .12, d_ans), (S0('d3') - .12, d_know), (A('d3', 8) - .10, d_never), (A('d3', 20) - .10, d_leaves), (S0('d3b') - .12, d_true1), (A('d3b', 11) - .10, d_true2), (S0('d4') - .12, d_noplane), (A('d4', 7) - .10, d_waves), (A('d4', 16) - .10, d_in), (S0('w4') - .12, d_write1), (A('w4', 19) - .08, d_hat), (A('w4', 28) - .08, d_write2), (S0('d5') - .12, d_throw), (A('d5', 8) - .10, d_mail)]
