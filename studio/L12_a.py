"""Long 12, shots of the cold open, night one and night two."""
from L12_set import *
from pagekit import _hand, hw
FACTS = []; NOHUD = {'o_title', 'o_throw', 'o_back'}      # these two show what has already happened, and in the second one the sun shines
# ================ the cold open ================
def o_isle(c, t, u, d):
    k = ease(u / d); sky12(c, 'night12', 600, t, 4, 2); w = Sea12('night12', 600); s = lerp(.36, .50, k); w.draw(c, t, ins=((3, lambda c: isle12(c, 960, 690 + 10 * k, s, t, 'night12', 1, th12(t, 3.2), 0, him=lambda c: him12(c, -330, -26, 74, t, mood='sad'))),)); vignette(c, .45); fade_in(c, u, .12)
def o_door(c, t, u, d):      # nobody has lived here for forty years
    with light12('night12', k=.66), Cam(c, lerp(1.0, 1.06, u / d), 1000, 560):
        c.rectangle(-60, -60, 2040, 1200); fl8(c, CREAM); [line(c, [(-60, y), (1980, y)], 4, inkk(), .12) for y in range(40, 900, 92)]; c.rectangle(-60, 900, 2040, 300); fl8(c, 'F2CB92'); line(c, [(-60, 900), (1980, 900)], 10, inkk()); rr(c, 760, 210, 440, 700, 16); fs(c, '1E7E7C', 14); [(rr(c, 810, y, 340, 260, 10), fs(c, '2FA7A2', 9)) for y in (260, 590)]; disc(c, 1130, 570, 24); fs(c, 'FFD34E', 8); rr(c, 720, 176, 520, 44, 10); fs(c, WOODD, 9)
        with At(c, 980, 420, 1, -.05 + .02 * math.sin(t * 1.6)): line(c, [(-90, -150), (0, -96), (90, -150)], 6, inkk()); rr(c, -170, -100, 340, 190, 10); fs(c, 'FFF6E0', 9); text(c, 'BACK SOON', 0, -14, 58, INK); text(c, '1986', 0, 56, 52, rgb('E8404A'))
        for i in range(7): a = i * .262; line(c, [(1200, 220), (1200 - 230 * math.cos(a) * -1 * -1, 220 + 230 * math.sin(a))], 3, (1, 1, 1), .75)      # a cobweb in the corner
        for r in (60, 110, 165, 215): c.new_path(); c.arc(1200, 220, r, math.pi / 2, math.pi); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(3); c.stroke()
        him12(c, 440, 990, 560, t, mood='sad', look=(.8, 0), blink=bl(t))
    q = math.sin(th12(t)); screen(c, 960 + 900 * math.cos(th12(t)), 300, 900, rgb('FFF0C0'), .22 * max(0, q)); vignette(c, .5)
def o_throw(c, t, u, d):
    v = clamp((u - .55) / 1.1)
    def front(c, e):
        him12(c, 520, 1010, 540, t, mood='calm', look=(.7, -.4), facing=1, hands=((-.16, .10), (.20, -.30) if .30 < u < .75 else (.12, .02) if u <= .30 else (.26, .04)), lean=-.08 if u < .45 else .14)
        if u < .55: bottle12(c, 690, 590 if u > .3 else 730, 190, .5)
    def mid(c):
        if v > 0: x, y = lerp(700, 1250, v), lerp(560, 640, v) - 420 * v * (1 - v) * 1.6; (bottle12(c, x, y, lerp(180, 74, v), 9 * v) if v < 1 else (bottle12(c, 1250 + 20 * (u - 1.6), 640 + 6 * math.sin(t * 3), 74, .5), [(oval(c, 1250, 655, 30 + 130 * (u - 1.65) + 30 * k, 7 + 20 * (u - 1.65)), c.set_source_rgba(1, 1, 1, max(0, .7 - (u - 1.65))), c.set_line_width(4), c.stroke()) for k in (0, 1)]))
    sea_side(c, t, 'night12', (960, 540, 1.04), front=front, beam=1, th=th12(t, 1.0), over=None) if False else sea_side(c, t, 'night12', (960, 540, 1.04), front=lambda c, e: (mid(c), front(c, e)), beam=1, th=th12(t, 1.0))
def o_back(c, t, u, d):
    k = out_cubic(u / .7)
    def front(c, e): x = lerp(760, 960, k); bottle12(c, x, 800, 330, 1.45 + .25 * (1 - k) + .03 * math.sin(t * 3)); [(disc(c, x - 150 + 60 * i, 880 + 10 * math.sin(i * 2 + t * 3), 12 + 5 * (i % 3)), fillc(c, (1, 1, 1), .8)) for i in range(6)]
    sea_side(c, t, 'morn12', (960, 600, 1.12), front=front, y0=760, palm=False, seed=4); k2 = popt(t, A('h2', 12) - .15, .3); bust(c, 1490, 1130 - 560 * min(1.05, k2), 205, t, mood='shock', look=(-.9, .7), pack=False, hands=((-1.7, 1.9), (1.0, 3.2)))
def o_knows(c, t, u, d):      # all four pieces above the caption, and they light up in the order in which one reads them
    k = u / d; W_ = kept12('w2'); T = dict(zip(W_, (.20, .55, .95, 1.10, 1.50))); desk12(c, 'night'); page12(c, 'w2', 789, 424, lerp(1.28, 1.36, k), -.03, rub=1.0, dark=.26, hot=lambda i: ease((u - T[i]) / .12) * (1 - .55 * ease((u - T[i] - .5) / .5)) if i in T else 0.0); vignette(c, .6)
def o_tonight(c, t, u, d):
    watch12(c, t, (900, 640, lerp(1.25, 1.38, u / d)), letters=('w4',), amb=.46, front=None, actors=lambda c: None, back=lambda c: him12(c, 900, 905, 520, t, mood='scared', look=(0, .7), glow_=1.0, hands=((-.18, .12), (.18, .12)))); vignette(c, .6)
def o_please(c, t, u, d):
    k = u / d; letter12(c, 'w4', 'dark', lerp(1.10, 1.17, k), 960, 520, .012, rub=1.0, dark=.16, hot=hot12('g0', kept12('w4'), t)); vignette(c, .7); q = clamp((t - Z('g0', 4) - .10) / .5); wash(c, (.02, .02, .06), .35 * q)
def o_title(c, t, u, d):
    k = ease(u / d); sky12(c, 'night12', 760, t, 4, 2); w = Sea12('night12', 760); w.draw(c, t, ins=((3, lambda c: isle12(c, 960, 880, lerp(.52, .55, k), t, 'night12', 1, th12(t, 2.0), 1, him=lambda c: him12(c, -330, -30, 100, t, mood='sad', look=(.5, -1)), a=.42)),)); wash(c, (.02, .03, .10), .24); vignette(c, .4); title12(c, t - S0('title') + .05, 300, .92)
# ================ night one ================
def n1_card(c, t, u, d): card12(c, u, t, 1)
def fog12(c, t, y, a, n=9, seed=1, col=(.92, .82, .90)):
    R = random.Random(seed); [soft(c, (R.uniform(-300, 2200) + t * R.uniform(8, 30)) % 2500 - 290, y + R.uniform(-60, 60), R.uniform(260, 620), R.uniform(24, 60), col, a * R.uniform(.5, 1)) for _ in range(n)]
def rower12(c, t, mood='calm', look=(0, 0), chart=False, wave=False, row=True):
    """He in the boat, in units of the boat."""
    a = math.sin(t * 2.4) if row else 0; hands = ((-.24, .10 + .03 * a), (.18 - .05 * a, .12)) if not wave else ((-.20, .12), (.22, -.24 + .06 * math.sin(t * 13)))
    if chart: hands = ((-.22, .05), (.22, .05))
    with At(c, 0, .20, .01): v12(c, 0, 0, 74, crouch=.75, feet=((-.10, 0), (.16, 0)), hands=hands, mood=mood, look=look, blink=bl(t))
    if chart:
        with At(c, .0, -.235, 1, .05 * math.sin(t * 2)): rr(c, -.20, -.115, .40, .23, .01); fs(c, 'FFF6E0', .012); c.save(); c.rotate(math.pi); text(c, 'MAP', 0, .035, .10, INK); c.restore(); curve(c, 'M-.16 .07 C-.08 .03 -.02 .09 .15 .06', .010, 'E8503E')
def a_boat(c, t, u, d):
    sky12(c, 'dusk12', 540, t, 5, 7); w = Sea12('dusk12', 540, amp=.7); fog12(c, t, 560, .30, 7, 3)
    def f(c): x = lerp(760, 940, u / d); y = w.at(5, x, t); dinghy12(c, x, y - 10, 640, t, w.tilt(5, x, t) * .7, lambda c: rower12(c, t, 'sad' if u > 2.6 else 'calm', (.9 * math.sin(t * 1.6), -.1), chart=True, row=False), oars=0)
    w.draw(c, t, ins=((5, f),)); fog12(c, t, 760, .20, 6, 5); vignette(c, .35)
def a_light(c, t, u, d):      # a light on the horizon
    sky12(c, 'dusk12', 560, t, 4, 7); w = Sea12('dusk12', 560, amp=.7); th = math.pi / 2 + (u - .55) * 1.6; far12(c, 1010, 562, 1.25, t, 1, th, 'dusk12', .85); w.draw(c, t)
    with light12('dusk12', k=.8): x, y, r = 560, 760 + 8 * math.sin(t * 1.7), 200; bust(c, x, y, r, t, face=False, pack=False, hands=((-1.4, 2.6), (1.5, 2.4)))
    glow(c, 1026, 505, 260 * clamp(u / .3), rgb('FFF3C6'), .55); vignette(c, .35)
def a_home(c, t, u, d):
    sky12(c, 'dusk12', 620, t, 4, 9); Sea12('dusk12', 620, amp=.7).draw(c, t); q = max(0, math.sin(u * 2.4 + .4)); screen(c, 1300, 300, 1400, rgb('FFF0C0'), .45 * q)
    with light12('dusk12', k=lerp(.82, 1, q)): bv12(c, 960, 500 + 7 * math.sin(t * 1.7), 235, t, mood='happy' if u > .35 else 'calm', look=(.4, -.2), tilt=.04 * math.sin(t * 3))
    vignette(c, .3)
def a_ask(c, t, u, d):
    k = ease(u / d); sky12(c, 'dusk12', 520, t, 4, 8); w = Sea12('dusk12', 520, amp=.6); isle12(c, 1440, 566, .62, t, 'dusk12', 1, th12(t, 1.1), 0, a=.5)
    def f(c): x = lerp(300, 790, k); y = w.at(5, x, t); dinghy12(c, x, y - 8, 520, t, w.tilt(5, x, t) * .6, lambda c: rower12(c, t, 'happy', (.8, 0), wave=True, row=False), oars=0); bubble12(c, x + 40, y - 440, 330, 120, (x + 20, y - 300), popt(t, S0('a1') + 7.9 - .0, .22)); (text(c, 'HELLO?', x + 40, y - 418, 66, INK) if t > S0('a1') + 8.0 else None)
    w.draw(c, t, ins=((5, f),))
    for i, (x, h) in enumerate(((1180, 74), (1300, 112), (1420, 66), (1530, 92))): y = 742 + 10 * (i % 2); sv(c, f'M{x - 56} {y + 22} L{x - 26} {y - h * .45} L{x - 4} {y - h} L{x + 24} {y - h * .35} L{x + 56} {y + 22} Z'); fs(c, '4A4674', 9); poly(c, [(x - 26, y - h * .45), (x - 4, y - h), (x + 2, y - h * .3), (x - 12, y + 8)]); fillc(c, '7B74A8'); oval(c, x, y + 22, 78 + 6 * math.sin(t * 3 + i), 12); fillc(c, rgb('F6D9DC'), .85)      # what he does not see
    vignette(c, .3)
def a_crunch(c, t, u, d):
    c.set_source_rgb(*rgb('FF7A5A')); c.paint(); [(poly(c, [(1000, 640), (1000 + 1600 * math.cos(a), 640 + 1600 * math.sin(a)), (1000 + 1600 * math.cos(a + .13), 640 + 1600 * math.sin(a + .13))]), fillc(c, 'FFB06A')) for a in (i * math.pi / 12 + .1 for i in range(24))]; sh = 14 * math.exp(-u * 7) * math.sin(u * 90)
    with Cam(c, 1.02 + .05 * math.exp(-u * 6), 960, 600, sh, sh * .6):
        [(sv(c, f'M{x - 120} 1100 L{x - 60} {y + 60} L{x} {y} L{x + 56} {y + 90} L{x + 130} 1100 Z'), fs(c, '5A5E7C', 12)) for x, y in ((760, 800), (1040, 705), (1330, 840))]; dinghy12(c, 980, 690, 900, t, -.20 - .03 * math.sin(u * 30) * math.exp(-u * 4), lambda c: rower12(c, t, 'shock', (.2, .4), row=False), broken=1, oars=0); R = random.Random(3)
        for i in range(11): a = R.uniform(-2.9, -.2); v = R.uniform(500, 1200); x, y = 1000 + math.cos(a) * v * u, 720 + math.sin(a) * v * u + 700 * u * u; c.save(); c.translate(x, y); c.rotate(u * R.uniform(-9, 9)); rr(c, -46, -12, 92, 24, 5); fs(c, ('4FB6C4', 'F6E2B8')[i % 2], 7); c.restore()
        c.rectangle(-100, 960, 2200, 300); fillc(c, '3E4A8E'); [(oval(c, 200 + 190 * i, 962, 120, 22), fillc(c, (1, 1, 1), .85)) for i in range(10)]
    boom12(c, 'CRUNCH!', 960, 178, 210, u, PAPER, -.05, 1.6)
def _lhsay(c, x, w1, w2, t, k, col, on=1.0):
    """A lighthouse that says something."""
    if k < .02: return
    with Cam(c, k, x, 760): tower12(c, x, 900, 470, t, on, beam=False, num=None); beam12(c, x, 430, .32 if x < 960 else math.pi - .32, 520, .55 * on, .16, flash=0); bubble12(c, x, 218, 560, 190, (x, 380), 1); text(c, w1, x, 206, 72, INK); text(c, w2, x, 280, 72, rgb(col))
def a_two(c, t, u, d):
    vgrad(c, [(0, '1A2A66'), (.7, '3A5AA8'), (1, '2A3E80')]); c.rectangle(0, 900, W, 200); fillc(c, '1C2656'); a, b = A('a2', 7), A('a2', 11); k1, k2 = ease((t - a + .34) / .34), ease((t - b + .34) / .34)
    for x, k, q, w1, w2, col, th in ((lerp(960, 1400, k2), k2, popt(t, b - .08), 'STAY', 'AWAY!', 'E8404A', math.pi - .32), (lerp(960, 520, k1), k1, popt(t, a - .08), 'COME', 'THIS WAY!', '1F9A6E', .32)):
        tower12(c, x, 900, 470, t, 1, beam=False, num=None); beam12(c, x, 430, th if k > .5 else th12(t, 1.0), 520, .55, .16, flash=0)
        if q > .02:
            with Cam(c, q, x, 380): bubble12(c, x, 218, 560, 190, (x, 380), 1); text(c, w1, x, 206, 72, INK); text(c, w2, x, 280, 72, rgb(col))
    r = popt(t, A('a2', 4) - .1, .25) * (1 - ease((t - a + .34) / .15))
    if r > .02:
        with Cam(c, r, 960, 380): bubble12(c, 960, 218, 560, 170, (960, 380), 1); text(c, '2 THINGS', 960, 252, 104, INK)
    fact_tag(c, t, a + .2, S0('a2') + d + 9, 'NOAA', y=850)
def a_same(c, t, u, d):
    k = ease(u / .45); vgrad(c, [(0, '1A2A66'), (.7, '3A5AA8'), (1, '2A3E80')]); c.rectangle(0, 900, W, 200); fillc(c, '1C2656'); q = t > A('a2', 17) - .06; x0 = lerp(520, 960, k); x1 = lerp(1400, 960, k); tower12(c, x0, 900, 470, t, 1, beam=False, num=None); tower12(c, x1, 900, 470, t, 1, beam=False, num=None); beam12(c, 960, 430, .3 + u * 1.1, 1300, .5 * k, .12, flash=.6)
    for x, w1, w2, col, dead in ((lerp(520, 420, k), 'COME', 'THIS WAY!', '1F9A6E', 1), (lerp(1400, 1500, k), 'STAY', 'AWAY!', 'E8404A', 0)):
        z = 1 + (.16 * popt(t, A('a2', 17), .2, 2.4) if q and not dead else 0); c.push_group(); bubble12(c, x, 218, 560 * z, 190 * z, (960 + (-60 if x < 960 else 60), 420), 1); text(c, w1, x, 206, 72 * z, INK); text(c, w2, x, 218 + 62 * z, 72 * z, rgb(col)); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.35 if q and dead else 1)
    if q: r = popt(t, A('a2', 17), .25); y = 1130 - 210 * min(1, r); dinghy12(c, 480, y, 420, t, -.22, lambda c: rower12(c, t, 'tired', (.3, -.6), row=False), broken=1, oars=0); c.rectangle(0, 990, W, 100); fillc(c, '2A4A98'); line(c, [(x, 990 + 6 * math.sin(x / 50 + t * 4)) for x in range(0, W + 40, 30)], 8, (1, 1, 1), .7)
    fact_tag(c, t, S0('a2'), A('a2', 17) - .1, 'NOAA', y=850)
def a_sink(c, t, u, d):
    sky12(c, 'dusk12', 480, t, 4, 8); w = Sea12('dusk12', 480, amp=.6); isle12(c, 1500, 520, .50, t, 'dusk12', 1, th12(t, 1.3), 0, a=.45); v = clamp((t - S0('a3')) / (T_DOWN - S0('a3') + .15)); up = popt(t, A('a3', 5) - .10, .35, 2.0)
    def f(c):
        y0 = w.at(5, 900, t); c.save(); c.rectangle(0, 0, W, y0 + 14); c.clip()
        if v < 1: dinghy12(c, 900, y0 + 20 + 380 * v ** 1.3, 640, t, -.25 - .95 * v, None, broken=1, oars=0)
        c.restore()
        if up > .01: c.save(); c.rectangle(0, 0, W, y0 + 34 + 10); c.clip(); yy = y0 + 360 - 415 * min(1.06, up) + 8 * math.sin(t * 2.2); bv12(c, 900, yy - 150, 118, t, mood='tired', look=(0, 0), blink=bl(t, 1), hands=((-1.7, 1.75), (1.7, 1.75))); c.restore(); [(oval(c, 900 + k * 6, y0 + 40, 230 + 26 * k + 14 * math.sin(t * 2), 24 + 5 * k), c.set_source_rgba(1, 1, 1, .5 - .2 * k), c.set_line_width(5), c.stroke()) for k in (0, 1)]
    w.draw(c, t, ins=((6, f),)); R = random.Random(4); [(disc(c, 900 + R.uniform(-120, 120), 780 - 60 * ((u * .9 + i / 14) % 1), R.uniform(5, 15)), c.set_source_rgba(1, 1, 1, .7 * (1 - (u * .9 + i / 14) % 1)), c.set_line_width(4), c.stroke()) for i in range(14) if u > .5]; vignette(c, .3)
def a_isle(c, t, u, d):
    k = u / d; sky12(c, 'dusk12', 600, t, 5, 6); w = Sea12('dusk12', 600); s = lerp(1.0, 1.06, k); y0 = 740; n = int(clamp((t - A('a4', 11) + .1) / .9) * 19 + .001) if t > A('a4', 11) - .1 else 0
    w.draw(c, t, ins=((3, lambda c: isle12(c, 960, y0, s, t, 'dusk12', 1, th12(t, .2), 0, a=.42, him=lambda c: him12(c, -690, 20, 150, t, vest=True, mood='tired' if u < 2 else 'calm', look=(.7, 0)))),)); 
    with light12('dusk12', k=.95): [crab12(c, 380 + 62 * i, 850 + 10 * math.sin(i * 2.1), 96 * popt(u, .0 + 0, .1) * min(1.0, popt(t, A('a4', 11) - .1 + .045 * i, .18, 2.2)), t + i * .4, i, 1, (.2, -.3), blink=bl(t, i * .7)) for i in range(19) if t > A('a4', 11) - .1 + .045 * i]
    for w_, q, x, y in (('3', A('a4', 8), 430, 250), ('19', A('a4', 12), 1560, 770)): r = popt(t, q - .08, .22, 2.0); (text(c, w_, x, y + 50, 150 * r, SUN, stroke=20 * r) if r > .03 else None)
    vignette(c, .25)
def a_knock(c, t, u, d):
    s = since(t, KN12, 9); hit = math.exp(-s * 14) if s < 1 else 0
    with light12('dusk12', k=.82):
        c.set_source_rgb(*Q(CREAM)); c.paint(); [line(c, [(0, y), (W, y)], 4, inkk(), .12) for y in range(40, 900, 92)]; c.rectangle(0, 900, W, 300); fl8(c, 'F2CB92'); line(c, [(0, 900), (W, 900)], 10, inkk()); jx = 5 * hit; rr(c, 1080 + jx, 190, 460, 720, 16); fs(c, '1E7E7C', 14); [(rr(c, 1132 + jx, y, 356, 268, 10), fs(c, '2FA7A2', 9)) for y in (242, 580)]; disc(c, 1460 + jx, 560, 25); fs(c, 'FFD34E', 8); rr(c, 1040, 156, 540, 44, 10); fs(c, WOODD, 9)
        with At(c, 1310 + jx, 400, .9, -.05 + .05 * hit): line(c, [(-90, -150), (0, -96), (90, -150)], 6, inkk()); rr(c, -170, -100, 340, 190, 10); fs(c, 'FFF6E0', 9); text(c, 'BACK SOON', 0, -14, 58, INK); text(c, '1986', 0, 56, 52, rgb('E8404A'))
        kk = t < KN12[2] + .16 and t > KN12[0] - .25; him12(c, 800, 985, 640, t, vest=True, mood='calm' if kk else 'happy' if t < KN12[2] + .8 else 'calm', look=(.8, 0), hands=((-.15, .19), (.33 + .05 * hit, -.06) if kk else (.17, .19)), blink=bl(t, .3)); [(disc(c, 760 + 60 * i, 985 + 26 * ((u * .8 + i * .3) % 1), 7), fillc(c, rgb('9CC8FF'), .8)) for i in range(3)]
    for i, a in enumerate(KN12): boom12(c, 'KNOCK', (1180, 1370, 1240)[i], (150, 290, 440)[i], 104, t - a, PAPER, (-.07, .05, -.03)[i], .62)
    vignette(c, .3)
def a_nobody(c, t, u, d):      # a crab opens
    k = ease(u / .5)
    with light12('dusk12', k=.82):
        c.set_source_rgb(*Q(CREAM)); c.paint(); [line(c, [(0, y), (W, y)], 4, inkk(), .12) for y in range(40, 900, 92)]; rr(c, 700, 90, 560, 830, 16); fs(c, '14182E', 14); c.rectangle(0, 900, W, 300); fl8(c, 'F2CB92'); line(c, [(0, 900), (W, 900)], 10, inkk()); q = lerp(1, .22, k); poly(c, [(1258, 96), (1258 - 552 * q, 96 - 30 * (1 - q)), (1258 - 552 * q, 914 + 34 * (1 - q)), (1258, 914)]); fs(c, '1E7E7C', 14); crab12(c, 930, 960, 270 * min(1, .4 + k), t, 2, -1, (-.3, -.8), blink=bl(t, .1)); him12(c, 330, 1010, 640, t, vest=True, mood='shock', look=(.8, .9))
    vignette(c, .3)
def a_auto(c, t, u, d):
    k = ease(u / d)
    def over(c):
        rr(c, 700, 838, 520, 128, 14); fill_stroke(c, rgb('FFF6E0'), 9); text(c, 'AUTOMATIC', 960, 896, 58, INK); text(c, 'SINCE 1986', 960, 946, 44, rgb('E8404A'))
    lamp12(c, t, 'dusk12', (960, lerp(690, 660, k), lerp(1.02, .96, k)), over=over)
def a_room(c, t, u, d):
    k = ease(clamp((u - .7) / 1.0)); home12(c, t, 'dusk12', (lerp(560, 470, k), lerp(620, 420, k), lerp(1.15, 1.5, k)), lamp_=1, actors=lambda c: him12(c, 800, 1010, 460, t, vest=True, mood='calm', look=(-.8, -.2 - .6 * k), facing=-1)); vignette(c, .35)
def a_map(c, t, u, d):
    k = ease(clamp((t - A('a5', 10)) / 1.2)); map12(c, t, (lerp(860, 1090, k), lerp(560, 530, k), lerp(1.32, 1.42, k)), you=popt(t, A('a5', 8) - .10, .3), nqhot=.9 * ease((t - A('a5', 18)) / .3)); vignette(c, .25)
def a_pen(c, t, u, d):      # everybody can read what it says
    k = ease(u / .9); desk12(c, 'eve'); page12(c, 'w5', 760, 690, .92, -.07, ink=lambda i: 0.0); pen12(c, 1040 - 60 * (1 - k), 560, 640, .34 - 2.6 * (1 - k) ** 2 * .3); mitten12(c, 1560, 1010 - 60 * ease((u - 1.2) / .6), 210, -.55, thumb=-1); vignette(c, .35)
def a_switch(c, t, u, d):
    k = ease(clamp(u / 1.8)); r = clamp((t - A('a6', 8)) / .5) * (1 - ease((t - A('a6', 14)) / .35)); z = ease((t - A('a6', 18) + .5) / .8)
    lamp12(c, t, 'night12', (lerp(1060, 1500, k), lerp(560, 520, k), lerp(1.0, 1.36, k) + .35 * z), actors=lambda c: him12(c, 1230, 1120, 560, t, mood='calm' if t < A('a6', 14) else 'shock', look=(.9, -.4), hands=((-.15, .19), (lerp(.16, .34, r), lerp(.19, -.20, r))), blink=bl(t))); vignette(c, .35)
def a_ship(c, t, u, d):
    j = abs(math.sin(u * 7.2)) if t > A('a7', 4) - .1 else 0; w = [0]
    sea_side(c, t, 'night12', (960, 540, 1.02), beam=1, th=th12(t, 4.4), mid=None, far=lambda c: None, front=lambda c, e: (ship12(c, lerp(1180, 1080, u / d), 520, 360, t, -1), him12(c, 560, 1015 - 90 * j, 520, t, mood='shock' if u < 1.0 else 'laugh', talk=.6 + .4 * math.sin(t * 20), look=(.8, -.2), hands=((-.24, -.26 + .06 * math.sin(t * 17)), (.26, -.28 + .06 * math.cos(t * 16))) if t > A('a7', 4) - .1 else ((-.16, .16), (.28, .02))), boom12(c, 'HEY!', 860, 420, 130, t - A('a7', 7), PAPER, -.08, .8)))
def a_under(c, t, u, d):
    k = ease(clamp((u - .5) / (d - .7))); shore12(c, t, 'night12', (lerp(900, 1200, k), lerp(560, 20, k), lerp(1.12, .92, k)), on=1, th=th12(t, 2.4), win=1, a=.62, front=lambda c: him12(c, 430, 960, 400, t, mood='shock', look=(.5, .4), hands=((-.26, -.24 + .05 * math.sin(t * 15)), (.26, -.24 + .05 * math.cos(t * 15)))))
def bridge12(c, t, wheel=0.0, mood='calm', look=(0, 0), lx=960, th=None, blink=0.0, hold=False, on=1.0):
    """The bridge of the freighter: the captain behind the wheel, the light far away in the window."""
    sky12(c, 'night12', 470, t, 3, 5); Sea12('night12', 470, amp=.5, bottom=800).draw(c, t); far12(c, lx, 472, 1.0, t, on, th, 'night12', .8)
    with light12('night12', k=.72):
        [(line(c, [(x, -20), (x, 640)], 40, inkk()), line(c, [(x, -20), (x, 640)], 20, Q('E9EDF6'))) for x in (330, 1590)]; c.rectangle(-20, -40, W + 40, 130); fs(c, 'E9EDF6', 12); c.rectangle(-20, 640, W + 40, 500); fs(c, '4A5684', 12); [(rr(c, x, 690, 220, 130, 14), fill_stroke(c, mix(Q('1E2A48'), q, .6), 9, inkk())) for x, q in ((70, rgb('5AF0A0')), (330, rgb('5AC8F0')), (1370, rgb('FFC23D')), (1630, rgb('5AF0A0')))]; captain12(c, 960, 470, 165, t, mood, look, hands=None, blink=blink)
        with At(c, 960, 860, 210, wheel): [(line(c, [(0, 0), (1.22 * math.cos(a), 1.22 * math.sin(a))], .15, inkk()), line(c, [(0, 0), (1.22 * math.cos(a), 1.22 * math.sin(a))], .08, Q('B4743E'))) for a in (i * math.pi / 4 for i in range(8))]; disc(c, 0, 0, .92); c.set_source_rgb(*inkk()); c.set_line_width(.24); c.stroke_preserve(); c.set_source_rgb(*Q('C98A4E')); c.set_line_width(.15); c.stroke(); disc(c, 0, 0, .22); fs(c, 'FFC93A', .05)
        [(disc(c, 960 + s * 178, 800 + s * 54 * math.sin(wheel * 1.7), 46), fs(c, 'E9B994', 12)) for s in (-1, 1)]
def a_turn(c, t, u, d):
    v = u - (A('a7', 21) - A('a7', 18)); k = ease(clamp(v / ((d - .95) * .9))); q = math.pi / 2 + (u - .5) * 1.6; bridge12(c, t, 5.2 * k, 'calm', (.35 - .6 * k, -.4 * (1 - k)), lerp(1290, 330, k), q if v < 0 else math.pi / 2 + .72 + v, blink=1.0 if 1.85 < u < 2.0 else 0); screen(c, 1300, 430, 900, rgb('FFF0C0'), .5 * max(0, math.cos((u - .5) * 1.6)) ** 6 if u < 1.4 else 0); vignette(c, .4)
def a_away(c, t, u, d):
    s = ease(u / .9); sea_side(c, t, 'night12', (960, 540, 1.02), beam=1, th=th12(t, 1.6), front=lambda c, e: (ship12(c, 1120 + 130 * u, 516, lerp(330, 210, clamp(u / d)), t, 1), him12(c, 560, 1015, 520, t, mood='sad', look=(.8, -.1), hands=((-.24 + .08 * s, -.26 + .45 * s), (.26 - .09 * s, -.28 + .47 * s)))))
def a_lemon(c, t, u, d):
    q = t < A('a8', 5); f = clamp(1 - (u - .3) / 1.3)
    def act(c):
        him12(c, 1240, 900, 420, t, mood='calm' if not q else 'happy', look=(0, -.4 if q else .5), hands=((-.15, .10), (.10, -.14) if q else (.12, .06)), crouch=.35)
        table12(c, 1020, 700, 430); pad12(c, 1230, 668, 200, pen=q)
        if q: bottle12(c, 1300, 520, 170, -.9 - .5 * clamp(u / .6), letter=0, cork=0, full=.8 * f)
        else: bottle12(c, 1090, 600, 170, 0, letter=0, cork=0); pen12(c, 1262, 640, 130, -.9)
    home12(c, t, 'night12', (1230, 640, lerp(1.5, 1.62, u / d)), lamp_=1, dark=.4, table_=False, actors=act, beam=1); vignette(c, .45)
def writing12(c, t, key, line_, kind='night', z=1.08, x=960, y=510, rot=.0, **k):
    ink, (px, py) = inkby(key, line_)(t); desk12(c, kind); page12(c, key, x, y, z, rot, ink=ink, **k); done = t > S1(line_) + .15; q = ease((t - S1(line_) - .10) / .4); a, b = onpage12(x, y, z, rot, px, py); hand12(c, a + 60 * q, b + 300 * q, 175 * z, t, wob=0 if done else 1); return a, b
def a_write1(c, t, u, d): writing12(c, t, 'w1', 'w1', z=1.10, y=530); vignette(c, .35)
def a_write2(c, t, u, d):
    def act(c): him12(c, 1240, 900, 420, t, mood='calm', look=(.2, .6), hands=((-.15, .10), (.12 + .012 * math.sin(t * 23), .06)), crouch=.35); table12(c, 1020, 700, 430); pad12(c, 1230, 668, 200, pen=False); bottle12(c, 1090, 600, 170, 0, letter=0, cork=0); pen12(c, 1256 + 5 * math.sin(t * 23), 640, 130, -.9)
    home12(c, t, 'night12', (1260, 560, 1.55), lamp_=1, dark=.4, table_=False, actors=act, beam=1); q = max(0, math.sin((u - .3) * 2.2)) if u > .3 else 0; screen(c, 1300, 300, 1100, rgb('FFF0C0'), .35 * q); vignette(c, .45)
def a_write3(c, t, u, d): writing12(c, t, 'w1', 'w1', z=1.06, y=500); vignette(c, .35)
def out12(c, t, u, d, tod='night12', ph=0.0, storm=0.0, seed=2, fat=0.0):
    """The tide takes it out: the bottle on its way through the light."""
    sky12(c, tod, 430, t, 4, seed); w = Sea12(tod, 430, amp=.7 + 1.0 * storm, sharp=.8 * storm, foam=.7 * storm); th = th12(t, ph); k = u / d; x = lerp(820, 1080, k); s = lerp(400, 250, k); outbeam12(c, t, 430, .8, th, 900)
    w.draw(c, t, ins=((6, lambda c: (seabeam12(c, t, 430, .8, th, 900), bottle12(c, x, w.at(6, x, t) - s * .20 - 34 * k, s, .55 + .16 * math.sin(t * 2.1), fat=fat))),)); vignette(c, .4)
def a_tide(c, t, u, d): out12(c, t, u, d, ph=.6)
# ================ night two ================
def n2_card(c, t, u, d): card12(c, u, t, 2)
def b_bottle(c, t, u, d):
    k = ease(clamp((u - .9) / 1.2))
    def front(c, e): x = 930; [(oval(c, x, 868, 190 - 40 * i, 18 - 4 * i), fillc(c, (1, 1, 1), .35)) for i in (0, 1)]; bottle12(c, x, 800, 300, 1.42 + .03 * math.sin(t * 2.6)); crab12(c, 1230, 868, 170, t, 2, -1, (-.7, .2), blink=bl(t, 1.2), claw=.5 + .5 * math.sin(t * 5) if u > 1.6 else 0); him12(c, lerp(-140, 430, k), 1010, 560, t, mood='calm' if k < .95 else 'shock', look=(.9, .4), **(walkk(t, 1.1) if k < .98 else dict(hands=((-.16, .16), (.22, .06)))))
    sea_side(c, t, 'morn12', (980, 580, 1.08), front=front, y0=760, seed=5)
def b_lemon(c, t, u, d):
    sky12(c, 'morn12', 700, t, 5, 5); Sea12('morn12', 700).draw(c, t); r = 215; bust(c, 700, 500, r, t, mood='calm' if t < A('b1', 11) else 'happy', look=(.95, .35), pack=False, blink=bl(t), hands=((-1.0, 3.0), (1.9, 1.5))); bottle12(c, 1240, 560, 620, .16 + .03 * math.sin(t * 2)); mitten12(c, 1160, 640, 150, 1.2, cuff=True)
def b_page(c, t, u, d): k = ease(u / d); letter12(c, 'w1', 'sand', lerp(1.02, 1.10, k), 960, 510, .02 - .02 * k, rub=1.0)
def b_ans(c, t, u, d): k = u / d; letter12(c, 'w1', 'sand', lerp(1.10, 1.16, k), 960, lerp(510, 500, k), 0, rub=1.0, hot=hot12('g1', kept12('w1'), t))
def b_doodle(c, t, u, d):
    k1, k2 = popt(t, S0('b3') - .02, .3), popt(t, A('b3', 5) - .12, .3); inkpaper12(c, 1); inkisle12(c, 1200, 830, 620, t, beam=.5 + .5 * math.sin(t * 5) if k2 > .5 else 0, tower=k2 > .3); neigh12(c, 400, 1000 + 500 * (1 - min(1, k1)), 720, t, 'wave', 'happy')
def b_hand(c, t, u, d):
    inkpaper12(c, 2); q = t > A('b3', 15) - .1
    for i, (w, x) in enumerate((('YOURS', 520), ('HIS', 1400))):
        k = popt(u, .05 + .22 * i, .25)
        if k > .02:
            with At(c, x, 430, k, (-.03, .03)[i]): rr(c, -330, -210, 660, 420, 26); fill_stroke(c, PAPR, 11); (smear12(c, -300, -160, 60, 1, 4, 1, 100), smear12(c, 190, 300, 60, 1, 6, 1, 100)) if i else None; _hand(c, 'hello.', -hw('hello.', 170) / 2, 60, INKW, 1, 170); label12(c, w, 0, -210, 54, 1, PAPER, INK if not i else rgb('3F6FC0'))
    r = popt(t, A('b3', 15) - .15, .3); bust(c, 960, 1330 - 520 * min(1.03, r), 170, t, mood='happy', look=(.0, -.4), hands=((-1.9, 1.5), (1.9, 1.5)), pack=False)
def b_map(c, t, u, d):
    k = ease(clamp((t - S0('b4')) / .8)); map12(c, t, (920, 560, 1.12), you=1.0, over=lambda c: ((disc(c, FE12[0] + 30, FE12[1] - 70, 150 * min(1.05, popt(t, A('b4', 2) - .1, .3))), c.set_source_rgb(*rgb('E8404A')), c.set_line_width(15), c.stroke()) if t > A('b4', 2) - .1 else None))
    shrug = t > A('b4', 7) - .15; bust(c, 1640, 720, 190, t, mood='calm' if not shrug else 'happy', look=(-.9, -.2), pack=False, hands=((-1.9, 1.35), (1.7, 1.45)) if shrug else ((-1.4, .75), (1.0, 3.2)), blink=bl(t))
def b_dry(c, t, u, d):
    q = t > A('b5', 7) - .1; sky12(c, 'noon12', 640, t, 3, 5); sun3(c, 1560, 190, 96, 'FFF6D0', 'FFD25E'); [line(c, [(1560 + 130 * math.cos(a), 190 + 130 * math.sin(a)), (1560 + (190 + 16 * math.sin(t * 5 + a * 3)) * math.cos(a), 190 + (190 + 16 * math.sin(t * 5 + a * 3)) * math.sin(a))], 14, rgb('FFE08A')) for a in (i * math.pi / 6 + t * .3 for i in range(12))]; Sea12('noon12', 640).draw(c, t)
    x, y, r = 800, 520, 235; bust(c, x, y, r, t, mood='happy' if not q else 'woozy', look=(.2, 0), pack=False, talk=0 if q else .4 + .4 * math.sin(t * 17), tilt=0 if not q else .06 * math.sin(t * 1.4), shiver=0)
    if q: [(lambda v, xx: (sv(c, f'M{xx} {y - r * .5 + 230 * v} C{xx + 13} {y - r * .5 + 230 * v + 22} {xx + 11} {y - r * .5 + 230 * v + 36} {xx} {y - r * .5 + 230 * v + 36} C{xx - 11} {y - r * .5 + 230 * v + 36} {xx - 13} {y - r * .5 + 230 * v + 22} {xx} {y - r * .5 + 230 * v} Z'), c.set_source_rgba(*rgb('9CD8FF'), 1 - v), c.fill()))((t * .8 + i * .37) % 1, x + (-1, 1, -.7)[i] * r * (1.05, .98, .8)[i]) for i in range(3)]
    k = popt(t, A('b5', 7) - .1, .25)
    if k > .02: label12(c, '24 HOURS', 1420, 540, 86, k, INK, SUN, .03, rim=False); label12(c, 'NO WATER', 1420, 690, 86, popt(t, A('b5', 11) - .1, .25), PAPER, rgb('E8503E'), -.02)
def glass12(c, x, y, s, fill, col='7FE0EE'):
    with At(c, x, y, s): sv(c, 'M-.42 -.60 L.42 -.60 L.32 .52 L-.32 .52 Z'); c.set_source_rgba(1, 1, 1, .35); c.fill(); c.save(); sv(c, 'M-.42 -.60 L.42 -.60 L.32 .52 L-.32 .52 Z'); c.clip(); c.rectangle(-.5, .52 - 1.06 * fill, 1, 1.2); fillc(c, col); c.restore(); sv(c, 'M-.42 -.60 L.42 -.60 L.32 .52 L-.32 .52 Z'); c.set_source_rgb(*INK); c.set_line_width(.05); c.stroke(); line(c, [(-.30, -.44), (-.24, .30)], .05, (1, 1, 1), .8)
def b_sea(c, t, u, d):
    vgrad(c, [(0, '2FB4C4'), (1, '0D6A98')]); k0, k1, k2 = popt(t, A('b5', 15) - .05, .25), popt(t, A('b5', 21) - .1, .25), popt(t, A('b5', 26) - .1, .25)
    if k0 > .02 and t < A('b5', 21) - .15: glass12(c, 960, 470, 430 * k0, .85, '3FA8C8'); [line(c, P, w, col) for k in (popt(t, A('b5', 17) - .05, .2, 2.2),) if k > .03 for w, col in ((58, INK), (34, EMBER)) for P in ([(960 - 170 * k, 470 - 170 * k), (960 + 170 * k, 470 + 170 * k)], [(960 + 170 * k, 470 - 170 * k), (960 - 170 * k, 470 + 170 * k)])]
    if k1 > .02:
        for i, (w, x, k, n) in enumerate((('IN', 560, k2, 1), ('OUT', 1340, k1, 1.45))):
            if k < .03: continue
            if i == 0: glass12(c, x, 520, 330 * k, .80)
            else: [glass12(c, x - 150 + 300 * j, 520, 330 * k, (.80, .55)[j]) for j in (0, 1)]
            label12(c, w, x, 800, 76, k, PAPER, INK)
        if k2 > .3: text(c, '<', 930, 590, 230, SUN, stroke=22)
    fact_tag(c, t, A('b5', 19), S1('b5') + 1, 'NOAA', y=850)
def b_write1(c, t, u, d): writing12(c, t, 'w2', 'w2', 'eve', z=1.10, y=520); vignette(c, .3)
def b_look(c, t, u, d):
    q = t > A('w2', 20) - .08
    if not q:      # under the stairs
        with light12('eve12', k=.9): c.set_source_rgb(*Q('CDBB9C')); c.paint(); [line(c, [(0, y), (W, y)], 4, inkk(), .14) for y in range(30, H, 90)]; c.rectangle(0, 900, W, 200); fl8(c, '9A6E4C'); [(poly(c, [(500 + 170 * i, 760 - 116 * i), (720 + 170 * i, 760 - 116 * i), (720 + 170 * i, 792 - 116 * i), (500 + 170 * i, 792 - 116 * i)]), fs(c, '6A749A', 10)) for i in range(8)]; line(c, [(500, 800), (1780, -70)], 26, inkk()); line(c, [(500, 800), (1780, -70)], 13, Q('5A6488')); him12(c, 1130, 1000, 520, t, mood='calm', look=(.6, .5), crouch=.7, lean=.35, hands=((-.1, .2), (.30, .10)))
    else:
        sky12(c, 'eve12', 560, t, 4, 6); Sea12('eve12', 560).draw(c, t); c.rectangle(0, 700, W, 400); fillc(c, rgb('F6C79C')); line(c, [(0, 700), (W, 700)], 9, INK, .5); k = ease((t - A('w2', 20)) / .35)
        with light12('eve12'): row_of_crabs(c, t, 180, 700, 900, 180, 3, (.6, -.4), start=4); row_of_crabs(c, t, 1450, 1800, 900, 180, 2, (-.6, -.4), face=-1, start=8); him12(c, 860, 980, 640, t, mood='calm', look=(.8, .7), lean=.10, hands=((-.14, .19), (.30, .06 - .10 * k))); crab12(c, 1150, 890 - 190 * k, 210, t, 1, 1, (-.9, -.2), walk=1.0 if k > .5 else 0); (text(c, '?', 1150, 900, 120, PAPER, stroke=14) if k > .9 else None)
    vignette(c, .25)
def b_write2(c, t, u, d): writing12(c, t, 'w2', 'w2', 'eve', z=1.05, y=500); vignette(c, .3)
def b_tide(c, t, u, d): out12(c, t, u, d, ph=3.4, seed=4)
SHOTS_A = [(0, o_isle), (A('h1', 6) - .10, o_door), (S0('h2') - .08, o_throw), (A('h2', 8) - .12, o_back), (S0('h3') - .10, o_knows), (S0('h4') - .10, o_tonight), (S0('g0') - .12, o_please), (S0('title') - .12, o_title),
           (CS[1], n1_card), (S0('a1') - .10, a_boat), (A('a1', 13) - .10, a_light), (A('a1', 18) - .12, a_home), (A('a1', 21) - .10, a_ask), (T_CRUNCH - .02, a_crunch), (S0('a2') - .10, a_two), (A('a2', 13) - .10, a_same), (S0('a3') - .10, a_sink), (S0('a4') - .10, a_isle), (A('a4', 14) - .10, a_knock), (A('a4', 16) - .12, a_nobody), (A('a4', 19) - .10, a_auto),
           (S0('a5') - .10, a_room), (A('a5', 6) - .08, a_map), (A('a5', 20) - .08, a_pen), (S0('a6') - .10, a_switch), (S0('a7') - .12, a_ship), (A('a7', 8) - .08, a_under), (A('a7', 18) - .10, a_turn), (wd('a7', 'they', 2) - .10, a_away), (S0('a8') - .10, a_lemon), (S0('w1') - .12, a_write1), (A('w1', 16) - .08, a_write2), (A('w1', 24) - .08, a_write3), (S0('a9') - .12, a_tide),
           (CS[2], n2_card), (S0('b1') - .10, b_bottle), (A('b1', 9) - .10, b_lemon), (S0('b2') - .10, b_page), (S0('g1') - .10, b_ans), (S0('b3') - .12, b_doodle), (A('b3', 10) - .10, b_hand), (S0('b4') - .12, b_map), (S0('b5') - .12, b_dry), (A('b5', 15) - .10, b_sea), (S0('w2') - .12, b_write1), (A('w2', 15) - .08, b_look), (A('w2', 25) - .08, b_write2), (S0('b6') - .12, b_tide)]
