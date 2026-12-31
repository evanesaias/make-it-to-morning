"""Long 13, shots of the cold open and of night one: a big new hotel, all his, and nothing in it notices him."""
from L13_set import *
FACTS = []; NOHUD = {'o_title'}
SCARED = dict(mood='scared'); NP = dict(halo=False)
def dawdle(t, a=.02): return a * math.sin(t * 1.7)
# ================ the cold open: night three, two in the morning ================
def o_hotel(c, t, u, d): k = ease(u / d); front13(c, t, 'storm13', (960, lerp(560, 500, k), lerp(1.0, 1.16, k)), ft=13.2); vignette(c, .40); fade_in(c, u, .12)
def o_door(c, t, u, d): k = ease(u / d); lob(c, t, 'dark13', (2180, lerp(700, 560, k), 1.18), lamp=0, light=.5); vignette(c, .45)
def o_alone(c, t, u, d): lob(c, t, 'dark13', (lerp(1660, 1640, u / d), 560, .84), lamp=0, actors=lambda c: seat13(c, 1700, 980, 340, t, mood='calm', look=(.9, -.1), blink=bl(t))); vignette(c, .45)
def o_count(c, t, u, d): k = ease(u / d); lob(c, t, 'dark13', (BOARDX, lerp(BOARDY, BOARDY + 40, k), lerp(2.0, 2.5, k)), lamp=0, k=.62); vignette(c, .35)
def o_you(c, t, u, d):
    lob(c, t, 'dark13', (1560, 470, 1.35), lamp=0, desk=True); glow(c, 960, 860, 900, SUN, .22); bust(c, 960, 470, 190, t, hands=((-1.15, 3.0), (.42, lerp(3.2, 1.75, ease(u / .28)))), mood='calm', look=(-.2, .1), pack=False, blink=bl(t, 1.1)); vignette(c, .35)
def _flipshot(c, t, u, d, z0=3.2, z1=3.6, hot=None):
    k = ease(u / d); lob(c, t, 'dark13', (BOARDX + 60, BOARDY + 104, lerp(z0, z1, k)), lamp=0, k=.66, hot=hot); vignette(c, .40)
def o_two(c, t, u, d): _flipshot(c, t, u, d)
def o_eyes(c, t, u, d):
    c.set_source_rgb(*rgb('0B1032')); c.paint(); lob(c, t, 'dark13', (1560, 430, 1.7), lamp=0, k=.34); k = ease((u - .10) / .35); head(c, 960, 520, 330, 'shock', look=(lerp(-.1, 1.0, k) if u < .62 else lerp(1.0, -1.0, ease((u - .62) / .2)), -.1), halo=True); vignette(c, .45)
def o_three(c, t, u, d):
    k = ease(u / d); lob(c, t, 'dark13', (BOARDX + 40, 470, lerp(1.62, 1.78, k)), lamp=0, k=.58); c.save(); c.translate(0, 0); r = 150; x, y = 960, 860; c.new_path(); c.move_to(x - r * 1.9, H + 40); c.curve_to(x - r * 1.9, y + r * .9, x - r * 1.1, y + r * .95, x, y + r * .92); c.curve_to(x + r * 1.1, y + r * .95, x + r * 1.9, y + r * .9, x + r * 1.9, H + 40); c.close_path(); fill_stroke(c, mix(TEAL, INK, .30), 16); head(c, x, y, r, face=False, halo=True, tilt=.03 * math.sin(t * 3)); c.restore(); vignette(c, .45)
def o_title(c, t, u, d):
    k = ease(u / d); lob(c, t, 'dark13', (1640, 560, lerp(.84, .90, k)), lamp=0, k=.34, actors=lambda c: seat13(c, 1700, 980, 340, t, mood='scared', look=(-.9, -.3))); wash(c, (.02, .02, .10), .30); title13(c, u, 330); fade_out(c, u, d, .22)
# ================ night one ================
def n1_card(c, t, u, d): card13(c, u, t, 1)
LITALL = lambda f, q: 1.0
def a_bus(c, t, u, d):
    k = ease(clamp((u - .5) / (d - .3))); front13(c, t, 'dusk13', (960, 640, 1.10), ft=1.0, lit=lambda f, q: 1.0 if (f * 5 + q * 3) % 7 < 5 else 0, snowfall=.35, wind=.4, over=None, front=lambda c, b: (him13(c, 985, 952, 122, pack=True, badge=False, facing=1, hands=((-.15, .19), (.20, -.10 + .05 * math.sin(t * 9))), look=(.6, 0)), bus13(c, lerp(1120, 2360, k ** 1.6), 1062, 780, t, barb=lambda c, x, y, r: bbarb13(c, x, y, r, t, mood='calm', look=(-.6, 0)), spin=k)))
def a_you(c, t, u, d):
    k = ease(u / d); front13(c, t, 'dusk13', (960, 830, lerp(2.5, 2.7, k)), ft=1.2, lit=LITALL, snowfall=.5, wind=.4, front=lambda c, b: him13(c, 1000, 958, 150, pack=True, badge=u > 1.35, facing=1, mood='calm', look=(.7, .1), blink=bl(t))); 
    if u > 1.35: q = popk(u - 1.35, .25, 1.6); w = tw('NIGHT SHIFT', 80) + 90; c.save(); c.translate(560, 330); c.scale(q, q); c.rotate(-.05); rr(c, -w / 2, -70, w, 130, 20); fill_stroke(c, PAPER, 13); c.rectangle(-w / 2 + 8, -62, w - 16, 26); fillc(c, EMBER); text(c, 'NIGHT SHIFT', 0, 34, 76, INK); c.restore()
def a_barb(c, t, u, d):
    x = -u * 700
    with light13('dusk13'):
        sky13(c, 'dusk13', 760, t, 3); [pine13(c, 200 + 420 * i + (x % 420), 900, 420 + 60 * (i % 3), 'dusk13', i % 5, 1) for i in range(-1, 6)]; drift13(c, 860, 'dusk13', 20); c.rectangle(-20, 250, 1960, 900); fs(c, 'FFC23D', 14); c.rectangle(-20, 860, 1960, 70); fl8(c, 'E8503E'); rr(c, 480, 330, 960, 470, 40); fill_stroke(c, mix(rgb('26315E'), rgb('FFD98A'), .6), 18, inkk())
        [(rr(c, a, 330, 420, 470, 40), fill_stroke(c, mix(rgb('26315E'), rgb('FFD98A'), .6), 18, inkk())) for a in (-60, 1560)]
        c.save(); c.rectangle(0, 0, W, 806); c.clip(); b = 5 * math.sin(t * 19); bbarb13(c, 960, 430 + b, 150, t, mood='cross', talk=talk('b1', t), look=(.2, .1), hands=((-1.5, 2.4), (1.75, .75 + .12 * math.sin(t * 15)) if t < A('b1', 4) - .1 else (1.55, 1.1 + .10 * math.sin(t * 15))), bends=(1, 1)); c.restore()
        if t < A('b1', 4) - .1: line(c, [(960 + 1.75 * 150, 430 + .75 * 150 + b), (960 + 1.78 * 150, 430 + .20 * 150 + b)], 44, inkk()); line(c, [(960 + 1.75 * 150, 430 + .75 * 150 + b), (960 + 1.78 * 150, 430 + .20 * 150 + b)], 24, rgb('2E8C7E'))
    fall13(c, t, .5, 2.2, .5)
def a_sign(c, t, u, d):
    n = sum(1 for ch in 'DOWNHILLFROMHERE'); q = (t - S0('n1b') + .02) / max(.1, S1('n1b') - 2.05 - S0('n1b')); front13(c, t, 'dusk13', (960, lerp(178, 214, ease(u / d)), lerp(1.86, 1.62, ease(u / d))), ft=1.3, up=n * 1.05 * clamp(q), lit=LITALL, snowfall=.5, wind=.4)
def a_comp(c, t, u, d):
    k = ease(u / d); lob(c, t, 'warm13', (1440, 560, lerp(2.3, 2.7, k)), ft=1.4, voice=ease(u / .5), actors=None); q = popk(u - .5, .25, 1.6)
    if q > .02:
        with At(c, 560, 250, q, -.12): c.new_path(); [c.line_to(math.cos(a) * (150 if i % 2 else 116), math.sin(a) * (150 if i % 2 else 116)) for i, a in enumerate(np.linspace(0, 2 * math.pi, 25)[:-1])]; c.close_path(); fill_stroke(c, EMBER, 13); text(c, 'NEW!', 0, 28, 84, PAPER)
PAWNS = [(2, 5, .0), (1, 1, .55), (3, 3, 1.1), (0, 6, 1.6), (2, 0, 2.1)]
def a_heat(c, t, u, d):      # one room is warm all the time, down in the corner, and nobody says so
    def temp(f, q):
        if (f, q) == (-1, 0): return 1.0
        return max([ease((u - s - .35) / .4) for a, b, s in PAWNS if (a, b) == (f, q)] or [0.0])
    def pawns(c):
        for i, (f, q, s) in enumerate(PAWNS):
            x, y = room_xy(f, q); k = clamp((u - s) / .35); 
            if k <= 0: continue
            px = x + lerp(-40, 64, ease(k)); py = y + 108 - 6 * abs(math.sin(t * 9)) * (k < 1); col = ('FFC23D', '2E8C7E', 'F2578A', '9A6FD0', 'FFFFFF')[i]; sv(c, f'M{px - 19} {py} C{px - 16} {py - 34} {px - 8} {py - 38} {px} {py - 38} C{px + 8} {py - 38} {px + 16} {py - 34} {px + 19} {py} Z'); fill_stroke(c, rgb(col), 6, INK); disc(c, px, py - 50, 16); fill_stroke(c, rgb(col), 6, INK)
    cut13(c, t, 'dusk13', (960, lerp(640, 660, u / d), 1.02), ft=1.4, temp=temp, front=pawns, snowfall=.4, sign=True)
def _outside13(t, who):
    """What one sees through the closed door on night one: dusk, a little snow, and he."""
    def face(c):
        c.save(); c.rectangle(DOORX, DOORY, DOORW, DOORH); c.clip(); c.translate(DOORX - 700, 0); sky13(c, 'dusk13', 760, t, 3); [pine13(c, x, 800, h, 'dusk13', i, 1) for i, (x, h) in enumerate(((760, 260), (900, 200), (1130, 300), (1240, 220)))]; drift13(c, 780, 'dusk13', 12); drift13(c, 820, 'dusk13', 8); c.restore(); c.save(); c.rectangle(DOORX, DOORY, DOORW, DOORH); c.clip(); who(c); R = random.Random(2); [(disc(c, DOORX + (R.uniform(0, DOORW) - t * 60) % DOORW, DOORY + (R.uniform(0, DOORH) + t * 120 * R.uniform(.6, 1.2)) % DOORH, R.uniform(3, 7)), fillc(c, (1, 1, 1), .9)) for _ in range(34)]; c.restore()
    return face
def a_one(c, t, u, d):
    k = ease(u / d); lob(c, t, 'warm13', (1690, 540, lerp(.84, .88, k)), ft=1.4, face_=None) if False else None
    lobface(c, t, 'warm13', (1690, 540, lerp(.84, .88, k)), lambda c: him13(c, DOORX + DOORW / 2, 846, 380, pack=True, mood='calm' if t < S0('n1d') else 'shock', look=(-.9, -.1), hands=((-.17, -.06), (.17, -.06)), blink=bl(t)))
def lobface(c, t, tod, cam, who, **k):
    """The lobby with somebody behind the glass."""
    import inninside as I; old = I.gdoor13
    def g(c, x, y, w, h, t, ft=13.0, op=0.0, lit=0.0, red=1.0, sky='storm13', hole=0.0, light=.5, face=None, sign=True, wall=1.0): old(c, x, y, w, h, t, ft, op, lit, red, sky, hole, light, face=_outside13(t, who), sign=sign, wall=wall)
    I.gdoor13 = g
    try: lob(c, t, tod, cam, **k)
    finally: I.gdoor13 = old
def a_wait(c, t, u, d):
    z = t - Z('n1e', 4); cx = DOORX + DOORW / 2      # seconds since "itself"
    if z < .35: pose = dict(hands=((-.15, .19), (.15, .19)), mood='calm', look=(0, 0))
    elif z < 1.0: pose = dict(hands=((-.15, .19), (.30, -.18 + .10 * math.sin(t * 16))), mood='calm', look=(0, -.5))
    elif z < 1.75: j = abs(math.sin((z - 1.0) * 8.4)); pose = dict(hands=((-.28, -.10 - .1 * j), (.28, -.10 - .1 * j)), mood='shock', up=.26 * j, look=(0, -.8))
    else: pose = dict(hands=((-.15, .19), (.15, .19)), mood='tired', look=(0, .1))
    lobface(c, t, 'warm13', (cx, 560, 1.36), lambda c: him13(c, cx, 850, 420, pack=True, blink=bl(t, .7), **pose), ft=1.5)
def a_squeeze(c, t, u, d):
    q = ease((u - .15) / .6); cx = DOORX + DOORW / 2; w = .02 * math.sin(t * 24) * (1 if u < 1.4 else 0)
    def who(c): c.save(); c.translate(cx, 0); c.scale(lerp(1, .58, ease((u - .5) / .5)), 1); him13(c, 0, 850, 420, pack=True, mood='cross' if u < 1.5 else 'smug', hands=((-.26, .02), (.26, .02)), look=(-.4, 0)); c.restore()
    lobface(c, t, 'warm13', (cx - 60, 560, 1.28), who, ft=1.5, op=.24 * q + w * q)
def a_king(c, t, u, d): k = ease(u / d); lob(c, t, 'warm13', (1500, 560, lerp(1.35, .80, k)), ft=1.8, sway=.02 * math.sin(t * 2), actors=lambda c: him13(c, 1640, 960, 400, mood='laugh', talk=.7, hands=((-.28, -.10 + .02 * math.sin(t * 8)), (.28, -.10 - .02 * math.sin(t * 8)))))
def a_bell(c, t, u, d):
    p = clamp((t - T_BELL + .06) / .06) * (1 - clamp((t - T_BELL - .02) / .12)); r = t - T_BELL
    with light13('warm13'): c.set_source_rgb(*Q(WALLU)); c.paint(); c.rectangle(0, 700, W, 400); fs(c, 'C98A56', 14); bell13(c, 960, 706, 560, p)
    x, y = 960, 706 - 560 * (.80 - .09 * p); arm3(c, (1700, 1180), (1560, 420), (1000, y - 72 - 30 * (1 - p)), 230)
    [line(c, [(960 + math.cos(a) * q, 400 + math.sin(a) * q * .8), (960 + math.cos(a) * (q + 90), 400 + math.sin(a) * (q + 90) * .8)], 14, SUN) for a in (-2.75, -2.35, -.75, -.38) for q in (390 + 160 * r,)] if 0 < r < .5 else None; boom13(c, 'DING!', 480, 250, 170, r, SUN, -.10, 1.2)
def a_tray(c, t, u, d): tray13(c, t, u, d); boom13(c, 'WHEEE!', 1420, 260, 150, u - .15, 'FFC23D', .10, 1.6)
def a_beds(c, t, u, d): beds13(c, t, u)
def a_cakes(c, t, u, d):
    n = int(lerp(16, 40, ease(u / (d * .7)))); fy = 150 + 340 * (2 * ((u * 1.15) % 1) - 1) ** 2; kitchen13(c, t, stack=n, flour=ease(u / .8), puff_=max(0, 1 - u / 1.3), actors=lambda c: (him13(c, 1010, 870, 560, mood='laugh', talk=.6, hands=((-.20, .06), (.30, -.02 - .04 * math.sin(t * 9))), look=(.3, -.7)), line(c, [(1160, 600), (1300, 566)], 30, INK), oval(c, 1370, 556, 92, 24), fs(c, '3A3F5E', 12), oval(c, 1370, fy, 80, 17 + 14 * abs(math.sin(u * 14))), fs(c, 'E0A050', 8)))
def a_faucet(c, t, u, d): faucet13(c, t, u, wave=1.0 if u > .5 else 0.0)
def a_tub(c, t, u, d): tub13(c, t, clamp((t - T_DARKTUB) / .05))
def a_cold(c, t, u, d): k = ease(u / d); room(c, t, 'pale13', (lerp(900, 800, k), 560, lerp(1.10, 1.22, k)), k=.72, lamp=.4, cold=lerp(.7, 1.0, k), actors=lambda c: (him13(c, 1330, 890, 440, mood='cold', shiver=1, hands=((.10, .13), (-.10, .13)), look=(-.2, 0)), breath(c, 1330, 560, 80, t, 1.3, .8)))
def a_panel(c, t, u, d): k = ease(u / d); room(c, t, 'pale13', (1420, 520, lerp(1.35, 1.5, k)), k=.74, lamp=.4, cold=.6, actors=lambda c: him13(c, 1270, 900, 470, mood='shock' if t > A('c5', 4) else 'calm', look=(.9, -.5), hands=((-.15, .19), (.15, .17)), blink=bl(t)))
def a_tell(c, t, u, d):
    w = math.sin(t * 13); wave_ = t > S1('n1h') - .05; room(c, t, 'pale13', (1420, 520, 1.5), k=.74, lamp=.4, cold=.6, actors=lambda c: him13(c, 1270, 900 - (28 * abs(w) if wave_ else 0), 470, mood='cross' if not wave_ else 'shock', look=(.9, -.5), hands=((-.05, .10), (.06, .10)) if not wave_ else ((-.26, -.16 + .06 * w), (.28, -.16 - .06 * w)), facing=1))
def a_panel2(c, t, u, d):
    with light13('pale13', k=.74): c.set_source_rgb(*Q('C9DDD0')); c.paint(); [line(c, [(x, 0), (x, H)], 26, Q('AFC8BC'), .8) for x in range(60, 1980, 220)]; panel13(c, 960, 500, 560, 'EMPTY', t)
    head(c, 300, 760 + 20 * ease(u / .5), 150, 'tired', look=(.9, -.4), tilt=.08, halo=False)
def a_pillows(c, t, u, d):
    n = max(1, int(lerp(3, 40, ease(clamp(u / (d - .5)))))); carry = u < d - .7; x = 1290 + 60 * math.sin(t * 6)
    room(c, t, 'dim13', (900, 560, 1.06), k=.80, n=n, actors=(lambda c: (him13(c, x, 900, 430, mood='cross', hands=((-.16, -.02), (.16, -.02)), look=(-.6, 0), **{}), [pillow13(c, x - 14, 640 - 74 * i, 190, .06 * (-1) ** i) for i in range(3)])) if carry else (lambda c: him13(c, 1330, 900, 430, mood='smug', look=(-.6, -.2)))); q = popk(t - A('n1i', 8) + .12, .25, 1.6)
    if q > .02:
        with At(c, 1560, 300, q, .06): rr(c, -170, -120, 340, 220, 30); fill_stroke(c, PAPER, 14); text(c, '40', 0, 44, 170, INK)
def _bedhead(t, mood='tired', look=(0, 0), **k): return lambda c: head(c, 706, 452, 78, mood, look=look, halo=False, **k)
def a_sleep(c, t, u, d): k = ease(u / d); room(c, t, 'dark13', (lerp(760, 730, k), lerp(500, 480, k), lerp(1.55, 1.75, k)), k=.52, lamp=0, n=40, who=_bedhead(t, 'tired', (.3 * math.sin(t * 1.3), -.3), blink=bl(t)), at=33, cold=.5)
def a_old(c, t, u, d):
    k = ease(u / d); q = t - B1; cut13(c, t, 'storm13', (lerp(980, 700, k), lerp(520, 1010, k), lerp(1.0, 1.42, k)), ft=2.6, him=None, snowfall=.7, inside=lambda c: (hero(c, room_xy(1, 3)[0] + 64, room_xy(1, 3)[1] + 100, 66, halo=False, pack=False, mood='tired'), [(oval(c, room_xy(-1, 0)[0] + 64, room_xy(-1, 0)[1] + 74, 40 + 420 * (q - .14 * i), 30 + 330 * (q - .14 * i)), c.set_source_rgba(1, .80, .4, clamp(1 - (q - .14 * i) / .9) * .9), c.set_line_width(10), c.stroke()) for i in range(3) if 0 < q - .14 * i < .9]))
def a_glass(c, t, u, d):      # nothing but a glass of water
    q = beat13(t); room(c, t, 'dark13', (1260, 548, 4.6), k=.60, lamp=.7); boom13(c, 'THUMP', 560, 300, 150, t - B1, 'FFE08A', -.06, 1.0, a0=.95)
def a_boiler(c, t, u, d): room(c, t, 'dark13', (760, 500, 1.35), k=.52, lamp=0, n=40, who=_bedhead(t, 'calm', (.8, -.6)), at=33); cloudbubble13(c, 1390, 400, 560, 430, (960, 520), popk(u, .3, 1.3), lambda c: boilerface13(c, 1390, 600, 330, t), t)
def a_count(c, t, u, d):
    z = t - B1; n = int(z); thump = t - (B1 + PER); room(c, t, 'dark13', (760, 500, 1.60), k=.52, lamp=0, n=40, who=_bedhead(t, 'calm' if thump < 0 else 'smug', (.5 * math.sin(n * 2.1), -.4), blink=bl(t)), at=33)
    for i in range(2, 8):
        a = B1 + i
        if a - .02 <= t < a + .98 and t < B1 + PER: k = popk(t - a + .02, .16, 2.0); text(c, str(i), 1420, 420 + 60, 300 * max(.02, k), SUN, stroke=30)
    if thump > -.02: k = popk(thump + .02, .14, 2.4); s = 230 * max(.02, k); text(c, '7½', 1420, 480, s, EMBER, stroke=28); boom13(c, 'THUMP', 480, 230, 130, thump, 'FFE08A', -.06, 1.3)
def _cut(w, dt=-.10): return w + dt
SHOTS_A = [(0.0, o_hotel), (_cut(A('h1', 3)), o_door), (_cut(A('h1', 13)), o_alone), (_cut(A('h1', 18)), o_count), (S0('h2') - .10, o_you), (S0('c2') - .80, o_two), (S1('c2') + .12, o_eyes), (S0('c3') - .80, o_three), (S0('title') - .20, o_title),
           (CS[1], n1_card), (S0('n1a') - .10, a_bus), (_cut(A('n1a', 14)), a_you), (S0('b1') - .10, a_barb), (S0('n1b') - .12, a_sign), (S0('n1c') - .12, a_comp), (_cut(A('n1c', 7)), a_heat), (S0('c4') - .55, a_one), (S0('n1e') - .14, a_wait), (_cut(A('n1e', 5)), a_squeeze), (S0('n1f') - .10, a_king), (_cut(A('n1f', 9), -.12), a_bell), (_cut(A('n1f', 13), -.12), a_tray), (_cut(A('n1f', 18), -.12), a_beds), (_cut(A('n1f', 23), -.06), a_cakes),
           (S0('n1g') - .12, a_faucet), (_cut(A('n1g', 5)), a_tub), (_cut(A('n1g', 15)), a_cold), (S0('c5') - .10, a_panel), (S0('n1h') - .10, a_tell), (S0('c6') - .12, a_panel2), (S0('n1i') - .12, a_pillows), (_cut(A('n1i', 11)), a_sleep), (_cut(A('n1i', 17)), a_old), (B1 - .28, a_glass), (S0('n1k') - .12, a_boiler), (_cut(A('n1k', 3)), a_count)]
