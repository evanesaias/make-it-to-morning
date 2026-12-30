"""Long 11, shots of night four: nothing to see. The narrator whispers. What one sees is what one hears: the cave hums higher and higher and its lines glow with it (humglow11), her voice draws her in pink, hearts draw whose they are.
At T_HSTOP the note is gone, and with it all the lines. Nobody notices until d18."""
from L11_c import *
from lucykit import _fm
SKIN11 = rgb(SKL)
def humglow11(t, k=1.0):
    """How the lines of the room shine with the hum of the cave: (colour, strength), or None when it is quiet."""
    h = hum11(t)
    if h is None: return None
    u = h / 17; return (mix(BLUE, (.80, .92, 1.0), .8 * u), k * min(1, (t - T_HUM) / .7) * (.20 + .42 * u) * (.88 + .12 * math.sin(t * 12)))
def hu11(t): h = hum11(t); return 0.0 if h is None else h / 17
def dark11(c, t, cam=(1200, 560, 1.35), k=1.0, pulses=(), room='crystal', amb=(.013, .012, .036)): show11(c, room, cam, (), pulses, t, amb=amb, hum=humglow11(t, k))
def rimh11(t): u = hu11(t); return mix(RIMB, (.80, .92, 1.0), .5 * u), .30 + .28 * u
def dhim11(c, t, x, y, r, dark=.60, ph=0.0, ra=None, **k):
    """Him in the dark, from the waist up."""
    rim, a = rimh11(t); a = a if ra is None else ra; lit11(c, (x - r * 2.8, y - r * 2.2, x + r * 3.0, H), lambda c: hb11(c, x, y, r, t, 1.0, 0.0, **{q: v for q, v in k.items() if q != 'sweat'}), dark, None, 0, DARKB, rim, a, 5); q = {w: v for w, v in k.items() if w in ('mood', 'look', 'tilt', 'blink', 'talk', 'sweat')}; disc(c, x, y, r * .955); fillc(c, (.075, .080, .19)); face11(c, x, y, r, t=t, **q); capdark11(c, x, y, r, q.get('tilt', 0), .86)
    for i, h in enumerate(k.get('hands') or ()):      # a hand in front of his face stays in front of it
        if h and h[1] < 1.15 and abs(h[0]) < 1.25: lit11(c, (x - r * 3, y - r * 3, x + r * 3, H), lambda c: sleeve(c, (x + (-1, 1)[i] * r * .82, y + r * 1.75), (x + h[0] * r, y + h[1] * r), r, k.get('bends', (1, -1))[i]), dark, None, 0, DARKB, rim, a, 5)
def dher11(c, t, x, y, r, dark=.56, ra=None, **k):
    """Her in the dark. When she speaks, her own voice draws her."""
    tk = max(0.0, 1 - since(t, [o.t0 for w, o in L.items() if o.who == 'lucy' and o.t0 <= t], 99) * 0) if any(o.who == 'lucy' and o.t0 - .05 <= t <= o.t1 + .25 for o in L.values()) else 0.0; rim, a = rimh11(t); (rim, a) = (PINK, .72) if tk else (rim, a); a = a if ra is None else ra; lit11(c, (x - r * 3.0, y - r * 2.6, x + r * 3.0, H), lambda c: lb11(c, x, y, r, t, **k), dark if not tk else dark * .82, None, 0, DARKB, rim, a, 6 if tk else 5)
def dduo11(c, t, him={}, her={}, xh=690, xl=1260, y=480, r=182, cam=(1200, 560, 1.35), order=0, k=.75, up=True):
    dark11(c, t, cam, k); her = {**({'goggles': 0.0} if up else {}), **her}; (dhim11(c, t, xh, y, r, **him), dher11(c, t, xl, y + r * .05, r * .98, **her)) if order == 0 else (dher11(c, t, xl, y + r * .05, r * .98, **her), dhim11(c, t, xh, y, r, **him))
def dsit11(c, t, cam, him={}, her={}, k=1.0, s=330, x=1200, up=False, dark=.52, room='crystal', y=1116, pulses=()):
    """The two of them, small, in the big dark room that hums."""
    dark11(c, t, cam, k, pulses, room); rim, a = rimh11(t); sp = any(o.who == 'lucy' and o.t0 - .05 <= t <= o.t1 + .25 for o in L.values())
    with In11(c, cam):
        lit11(c, (x - 20, y - s * 1.5, x + s * 1.6, y + 90), lambda c: lsit11(c, x + s * .68, y, s, t, **{'stick': 1.5, 'goggles': 0.0 if up else 1.0, **her}), dark, None, 0, DARKB, PINK if sp else rim, .7 if sp else a, 4); q = {**{'mood': 'worry', 'look': (.6, 0)}, **him}; hd = []
        lit11(c, (x - s * 1.6, y - s * 1.5, x + 20, y + 90), lambda c: hd.append(sit(c, x - s * .68, y, s, t, hug=.7, **_fm({k_: v for k_, v in q.items() if k_ != 'sweat'}))), dark, None, 0, DARKB, rim, a, 4); hx, hy = hd[0]['head']; r = hd[0]['r']; disc(c, hx, hy, r * .955); fillc(c, (.075, .080, .19)); face11(c, hx, hy, r, t=t, **q); capdark11(c, hx, hy, r, q.get('tilt', 0), .86)
# ================ nothing ================
def n4_card(c, t, u, d): card11(c, u, t, 4)
def d_eyes(c, t, u, d):
    """Eyes open, eyes shut: the same picture twice."""
    q = A('d1', 9) - .12
    if t < q: c.set_source_rgb(*DARKB); c.paint(); a, b = A('d1', 5), A('d1', 8) - .05; shut = a - .25 < t < b; eyes11(c, 960, 500, 175, t, mood='wide', look=(0, 0), blink=1.0 if shut else bl(t, 2.6)); return
    c.set_source_rgb(*rgb('1B1A3C')); c.paint()
    for i, w in enumerate(('EYES OPEN', 'EYES SHUT')):
        k = popt(t, q + .16 * i, .2, 1.6); x = 510 + 900 * i
        if k > .03:
            with Cam(c, k, x, 460): rr(c, x - 390, 200, 780, 500, 26); fill_stroke(c, DARKB, 16); rr(c, x - 390, 200, 780, 500, 26); c.set_source_rgb(*PAPER); c.set_line_width(9); c.stroke(); text(c, w, x, 800, 76, SUN if i == 0 else PAPER, stroke=12)
BEAT = (.52, 1.14)      # how far apart the beats of his heart and of hers are
def beat11(t, k, t0=None): u = (t - (S0('d2') if t0 is None else t0)) % BEAT[k]; return math.exp(-u * 7) + .55 * math.exp(-max(0, u - .17) * 8) * (u > .17)
def heart11(c, x, y, s, col, a): sv(c, f'M{x} {y + s * .9} C{x - s * 1.5} {y - s * .1} {x - s * .9} {y - s * 1.1} {x} {y - s * .35} C{x + s * .9} {y - s * 1.1} {x + s * 1.5} {y - s * .1} {x} {y + s * .9} Z'); c.set_source_rgba(*col, a); c.fill()
def hearts11(c, t, xh, xl, y, r, him={}, her={}):
    for k, x, col in ((0, xh, GOLDS), (1, xl, PINK)):
        b = beat11(t, k); u = (t - S0('d2')) % BEAT[k]; yy = y + r * 2.05
        for j in (0, .17): w = u - j; (oval(c, x, yy, 40 + 560 * w, 40 + 560 * w), c.set_source_rgba(*col, .55 * math.exp(-w * 3.4)), c.set_line_width(12 * math.exp(-w * 2)), c.stroke()) if 0 < w < 1.1 else None
    lit11(c, (xl - r * 3, 0, xl + r * 3, H), lambda c: lb11(c, xl, y, r, t, **{'mood': 'calm', 'look': (0, 0), **her}), .74, None, 0, DARKB, PINK, .12 + .80 * min(1, beat11(t, 1)), 6); dhim11(c, t, xh, y, r, .76, 0, .12 + .80 * min(1, beat11(t, 0)), **{'mood': 'worry', 'look': (.3, .5), **him}) if False else (lit11(c, (xh - r * 3, 0, xh + r * 3, H), lambda c: hb11(c, xh, y, r, t, 1.0, 0.0), .76, None, 0, DARKB, GOLDS, .12 + .80 * min(1, beat11(t, 0)), 6), disc(c, xh, y, r * .955), fillc(c, (.075, .080, .19)), face11(c, xh, y, r, t=t, **{'mood': 'worry', 'look': (.3, .5), 'blink': bl(t, .4), **him}), capdark11(c, xh, y, r, 0, .86))
    for k, x, col in ((0, xh, GOLDS), (1, xl, PINK)): b = beat11(t, k); heart11(c, x, y + r * 2.05, r * (.26 + .11 * b), col, .55 + .45 * min(1, b))
def d_heart(c, t, u, d): c.set_source_rgb(*DARKB); c.paint(); q = ease((t - A('d2', 9) + .1) / .4); c.save(); c.translate(lerp(270, 0, q), 0); hearts11(c, t, 690, lerp(2100, 1260, q), 430, 180); c.restore()
def d_slow(c, t, u, d):
    """The two beats next to each other, as one sees them on a strip of paper."""
    c.set_source_rgb(*DARKB); c.paint()
    for k, y, col, who in ((0, 330, GOLDS, 'him'), (1, 660, PINK, 'her')):
        P = []
        for x in range(330, 1790, 5): tt = t - (1790 - x) / 330.0; w = (tt - S0('d2')) % BEAT[k]; v = -150 * math.exp(-((w - .06) / .020) ** 2) + 70 * math.exp(-((w - .11) / .022) ** 2) - 44 * math.exp(-((w - .25) / .05) ** 2); P.append((x, y + v))
        line(c, P, 20, col, .16); line(c, P, 9, col, 1); disc(c, *P[-1], 15); fillc(c, (1, 1, 1)); (moonhead11(c, 190, y, 78, 0, 0, mood='worry', look=(.5, 0)) if k == 0 else hlucy11(c, 190, y, 74, t=t, look=(.4, 0))) if True else None
# ================ it hums ================
def climb_m(c, t, u, x0, y0, x1, y1, n=9, size=100):
    """MMMMM that goes up."""
    for i in range(n):
        k = clamp((u - .30 * i) / .2)
        if k > .02: q = i / (n - 1); text(c, 'M' if i else 'H', lerp(x0, x1, q), lerp(y0, y1, q ** 1.25) + 7 * math.sin(t * 13 + i), size * lerp(.80, 1.25, q) * k, mix(BLUE, (.85, .95, 1), q), stroke=13)
def d_hum(c, t, u, d):
    k = ease(u / d); q = t > T_HUM; dsit11(c, t, (1200, lerp(930, 800, k), lerp(1.75, 1.28, k)), dict(mood='worry' if not q else 'wide', look=(.2, 0) if not q else (.4, -.9), blink=bl(t, 1.7)), dict(mood='calm' if not q else 'flat', look=(0, 0) if not q else (.2, -.6), tilt=.0 if not q else .08), 1.5, s=300); climb_m(c, t, t - T_HUM - .15, 190, 470, 1700, 190)
def d_fill(c, t, u, d):
    dark11(c, t, (1200, 560, 1.35), .8); dher11(c, t, 620, 470, 200, mood='happy' if talk('l19', t) else 'calm', talk=talk('l19', t), look=(.5, 0), tilt=.05); q = popt(t, A('l19', 4) - .2, .3); (lambda: (c.save(), c.translate(1380, 860), c.scale(q, q), bottle11(c, t, 0, 0, 330, lerp(.08, .30, ease((t - A('l19', 4)) / 1.6)), .95), c.restore()))() if q > .03 else None
def tone11(c, x, y0, y1, w, t, u, a=1.0):
    """The air that is left in the bottle, and how fast it goes to and fro."""
    n = 46; f = lerp(2.2, 9.0, u); P = [(x + w * math.sin(math.pi * i / n) ** .3 * math.sin(2 * math.pi * (f * i / n) - t * 26), lerp(y0, y1, i / n)) for i in range(n + 1)]; line(c, P, 9, mix(BLUE, (1, 1, 1), .3 + .6 * u), a)
def d_bottle(c, t, u, d):
    k = clamp(u / (d - .2)); f = lerp(.18, .90, k ** 1.15); c.set_source_rgb(*DARKB); c.paint(); glow(c, 960, 600, 800, BLUE, .10 + .22 * k); s = 430; yb = 1010; yt = yb - 1.98 * s; h = yb - s * (.02 + 1.80 * f)
    with Cam(c, lerp(.94, 1.0, ease(u / .4)), 960, 540): bottle11(c, t, 960, yb, s, f, 1.0); tone11(c, 960, yt + 26, h - 16, lerp(52, 26, k), t, k); [line(c, [(1240, yy), (1300, yy)], 9, PAPER) for yy in (yt, h)]; line(c, [(1270, yt), (1270, h)], 9, PAPER); text(c, 'ROOM', 1330, (yt + h) / 2 + 26, lerp(100, 52, k), SUN, stroke=13, align='l'); climb_m(c, t, u + .2, 170, 900, 640, 220, 9, 76)
def d_inside(c, t, u, d):
    q = A('l20', 1) - .15; k = ease((t - q) / 1.0); z = lerp(1.0, 1.9, k); c.set_source_rgb(*DARKB); c.paint(); glow(c, 960, 560, 800, BLUE, .24); p = popt(t, q, .25, 1.6)
    def ins(c, h): pass
    with Look(c, 960, lerp(560, 350, k), z): bottle11(c, t, 960, 1010, 430, .74, 1.0, inside=ins); yw = 1010 - 430 * (.02 + 1.80 * .74); (mini11(c, 'him', 884, yw + 6, 92 * p, t, 0, arms=.7), mini11(c, 'her', 1036, yw + 6, 92 * p, t)) if p > .05 else None; line(c, [(890 + 7 * i, yw + 9 + 3 * math.sin(i + t * 6)) for i in range(21)], 9, (.8, .93, 1))
    dher11(c, t, 330, 560, 150, mood='flat' if t < q else 'calm', talk=talk('l20', t), look=(.6, 0)) if t < q + .1 else None
def d_boots(c, t, u, d):
    """At their boots."""
    dark11(c, t, (1200, 1010, 2.3), 1.0); k = ease(u / d); yw = lerp(905, 842, k)
    def legs(c, x, col, boot): [(line(c, [(x + dx, -20), (x + dx, 790)], 122, inkk()), line(c, [(x + dx, -20), (x + dx, 790)], 88, rgb(col)), rr(c, x + dx - 78, 752, 206, 104, 42), fill_stroke(c, rgb(boot), 16)) for dx in (-104, 104)]
    rim, a = rimh11(t); lit11(c, (300, 0, 960, 1080), lambda c: legs(c, 600, '3A3F70', 'FF6438'), .50, None, 0, DARKB, rim, a, 5); lit11(c, (960, 0, 1700, 1080), lambda c: legs(c, 1290, SUIT_D, 'FFD34E'), .50, None, 0, DARKB, rim, a, 5); P = [(x, yw + 9 * math.sin(x / 70 + t * 2.4) + 5 * math.sin(x / 31 - t * 3)) for x in range(-20, W + 40, 22)]; c.new_path(); c.move_to(-20, H + 20); [c.line_to(*q) for q in P]; c.line_to(W + 20, H + 20); c.close_path(); g = cairo.LinearGradient(0, yw, 0, H); g.add_color_stop_rgba(0, .16, .34, .72, .80); g.add_color_stop_rgba(1, .05, .10, .30, .95); c.set_source(g); c.fill(); line(c, P, 9, (.74, .90, 1.0))
    for i, x in enumerate((496, 704, 1186, 1394)): v = (t * .9 + i * .3) % 1; oval(c, x + 24, yw + 10, 90 + 130 * v, 16 + 26 * v); c.set_source_rgba(.8, .93, 1, .6 * (1 - v)); c.set_line_width(6); c.stroke()
def d_noup(c, t, u, d):
    k = ease(u / d); map11(c, t, (lerp(2040, 1655, k), lerp(560, 640, k), lerp(1.75, 1.02, k)), lev=lev11(t), glowing=True, him=(2262, 556, 66), her=(2330, 556, 66), hph=0)
# ================ he tells her ================
def d_tellme(c, t, u, d): dduo11(c, t, dict(mood='wide' if t > A('l21', 8) else 'worry', look=(.9, 0), blink=bl(t, .8), sweat=1), dict(mood='calm', talk=talk('l21', t), look=(-.6, 0), tilt=-.06), xh=560, xl=1210, y=490, r=195, up=False)
def d_tell(c, t, u, d):
    """One slow way in, from far away, while he says it."""
    k = ease(u / d); w = t; m = 'worry' if t < A('d6', 11) else 'sad'; dsit11(c, t, (1200, lerp(700, 960, k), lerp(.88, 2.05, k)), dict(mood=m, look=(.0, .8) if t < A('d6', 4) - .1 else (.8, 0) if t < A('d6', 11) - .1 else (-.2, .7), blink=bl(t, .2)), dict(mood='calm', look=(-.5, 0)), 1.0, s=330)
def d_cant(c, t, u, d): dark11(c, t, (900, 420, 1.8), .5); k = ease(u / d); eyes11(c, 960, 480, lerp(300, 330, k), t, mood='worry', look=(.35, .1), blink=bl(t, 2.2), talk=talk('d6', t) * .7 if t < A('d6', 23) else 0)
def d_me(c, t, u, d): dark11(c, t, (1500, 520, 1.6), .7); dher11(c, t, 960, 490, 240, mood='calm', talk=talk('l22', t), look=(-.3, 0))
def d_no(c, t, u, d):
    w = math.sin(t * 10); q = t > A('d7', 1) - .1; dduo11(c, t, dict(mood='shock' if q else 'wide', look=(.8, 0), sweat=1, hands=((-1.35, .5 + .12 * w), (1.38, .5 - .12 * w)) if q else None, bends=(-1, 1) if q else (1, -1)), dict(mood='calm', look=(-.5, 0)), xh=700, xl=1330, y=480, r=190, up=False)
def d_yep(c, t, u, d):
    """She pushes her goggles up. Her eyes are shut, and quite calm."""
    a = S0('l23'); k = ease((t - a + .10) / .28); w = ease((t - a - .40) / .30); dn = ease((t - a - 1.15) / .4); up = t > a + .52; z = lerp(1.0, 1.10, ease(u / d)); hx, hy = lerp(1.1, .86, k), lerp(lerp(3.2, -.02, k), -.98, w); hx, hy = lerp(hx, 1.1, dn), lerp(hy, 3.2, dn); dark11(c, t, (1500, 520, 1.6), .8); glow(c, 960, 480, 900, PINK, .10 + .12 * w)
    with Cam(c, z, 960, 480): dher11(c, t, 960, 510, 240, dark=lerp(.50, .30, w), ra=.75, mood='calm' if t < a + .5 else 'happy', talk=talk('l23', t), look=(0, 0), goggles=0.0 if up else 1.0, hands=((-hx, hy), (hx, hy)), bends=(-1, 1))
def d_clues(c, t, u, d):
    """Three things that were there all the time."""
    a, b, e = S0('d8') - .06, A('d8', 2) - .06, A('d8', 4) - .06; i = 0 if t < b else 1 if t < e else 2; v = t - (a, b, e)[i]; c.save(); z = 1 + .05 * v; c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
    if i == 0: a_mud(c, A('a12', 15) + .10 + v, 1.0 + v, 3)
    elif i == 1: a_lamp(c, A('a12', 6) + .15 + v, 1.0 + v, 3)
    else:
        cam = (1100, 612, 1.48); show11(c, 'ledge', cam, [lan11(880, 720, t, .34, 1.15, 900)], amb=WARMA)
        with In11(c, cam): lwalk11(c, 1040 + 24 * v, 842, 520, t, .95, 1, mood='calm', goggles=1.0)
    c.restore(); wash(c, (1, 1, 1), .85 * (1 - ease(v / .22))) if v < .22 else None; vignette(c, .5)
def d_born(c, t, u, d):
    q = A('l24', 8) - .1; k = ease((t - q) / .3); dduo11(c, t, dict(mood='shock' if t < q + .3 else 'wide', look=(.9, -.2 if t > q else 0), blink=bl(t, .5)), dict(mood='happy', talk=talk('l24', t), look=(-.5, 0), tilt=-.05, hands=((-1.1, 3.2), (lerp(1.1, 1.72, k), lerp(3.2, 1.02, k))), bends=(1, 1)), xh=610, xl=1200, y=500, r=190)
    if k > .05: x, y = 1200 + .98 * 190 * lerp(1.1, 1.72, k), 509 + .98 * 190 * lerp(3.2, 1.02, k); lit11(c, (900, -200, 1920, 1400), lambda c: stick11(c, x, y, 420, math.pi + .10 + .05 * math.sin(t * 5), 17), .22, None, 0, DARKB, PINK, .5, 5); lit11(c, (x - 80, y - 80, x + 80, y + 80), lambda c: (disc(c, x, y, 46), fill_stroke(c, rgb(GLOVE), 14)), .30, None, 0, DARKB)
# ================ what can your elbow see ================
def d_ask(c, t, u, d): dduo11(c, t, dict(mood='worry', look=(.8, 0), blink=bl(t, 1.1), tilt=.06), dict(mood='calm', look=(-.4, 0), tilt=.04 * math.sin(t * 2)), xh=730, xl=1290, y=500, r=200)
def d_elbow(c, t, u, d):
    """The elbow. It has no eyes. Nobody ever found that dark."""
    q = S0('d10') - .06; dark11(c, t, (900, 520, 1.5), .6); rim, a = rimh11(t); g = t < q; w = 7 * math.sin(t * 2.4); r = 200; x, y = 560, 500; dhim11(c, t, x, y, r, mood='wide' if g else 'worry', look=(1.0, .35), tilt=.05, blink=1.0 if q + .35 < t < q + .47 else 0, hands=((-1.0, 3.2), None)); S_, E_, M_ = (x + r * .82, y + r * 1.72), (1390, 640 + w), (1060, 330 + w)
    def arm(c):
        for wd, col in ((r * .86, inkk()), (r * .64, TEAL)): line(c, [S_, E_, M_], wd, col)
        [line(c, [(E_[0] - 118 + 26 * i, E_[1] + 40 - 6 * i), (E_[0] - 60 + 26 * i, E_[1] - 34 + 2 * i)], 11, mix(TEAL, INK, .4)) for i in range(2)]; dx, dy = M_[0] - E_[0], M_[1] - E_[1]; n = math.hypot(dx, dy); ux, uy = dx / n, dy / n; line(c, [(M_[0] - uy * 74, M_[1] + ux * 74), (M_[0] + uy * 74, M_[1] - ux * 74)], 74, INK); line(c, [(M_[0] - uy * 72, M_[1] + ux * 72), (M_[0] + uy * 72, M_[1] - ux * 72)], 48, PAPER); disc(c, M_[0] + ux * 92, M_[1] + uy * 92, 86); fill_stroke(c, EMBER, 22)
    lit11(c, (500, 60, 1700, 1080), arm, .42, None, 0, DARKB, rim, a, 6); k = popt(t, A('l25', 3) - .1, .2) * (1 - ease((t - q) / .18))
    if k > .02:
        for s_ in (-1, 1): c.save(); c.translate(E_[0] + 6 + s_ * 46, E_[1] + 2); c.set_dash([13, 11]); oval(c, 0, 0, 34 * k, 42 * k); c.set_source_rgba(1, 1, 1, .95); c.set_line_width(7); c.stroke(); c.restore(); c.set_dash([])
        text(c, '?', E_[0] + 150, E_[1] - 110, 150 * k, PAPER, stroke=16)
def d_isit(c, t, u, d):
    """No. It is not dark there. It is only nothing."""
    q = S0('d11') - .05; k = ease((t - q) / 1.1); dark11(c, t, (1200, 560, 1.35), .75); glow(c, 960, 470, 1250, (.52, .47, .74), .30 * k); n = ease((t - S0('l27') + .1) / .15) * (1 - ease((t - S0('l27') - .2) / .25)); dhim11(c, t, 700 - 12 * n, 490, 192, lerp(.60, .40, k), mood='worry' if t < q - .3 else 'wide' if t < q + .5 else 'calm', look=(.7, 0) if t < q - .4 else (.1, -.5) if t < q + .7 else (.7, 0), blink=bl(t, .3), tilt=-.05 * n); dher11(c, t, 1260 - 46 * n, 498, 188, lerp(.56, .34, k), goggles=0.0, mood='happy' if t > S0('l27') - .1 else 'calm', talk=max(talk('l26', t), talk('l27', t)), look=(-.6, 0), tilt=-.05 - .05 * n)
# ================ the rescue ================
def d_who(c, t, u, d): k = ease(u / d); dsit11(c, t, (1200, lerp(800, 760, k), lerp(1.20, 1.08, k)), dict(mood='worry', look=(.7 * math.sin(t * 3.0), -.9)), dict(mood='smug', look=(-.4, 0)), 1.1, s=320, up=True)
def d_rescue(c, t, u, d):
    """She turns round. It has been on her back all the time."""
    q = A('l28', 2) - .16; dark11(c, t, (1500, 520, 1.6), .7)
    if t < q: dher11(c, t, 960, 480, 225, goggles=0.0, mood='happy', talk=talk('l28', t), look=(0, 0), tilt=.04, dark=.40); return
    k = ease((t - q) / .55); glow(c, 960, 700, 800, PINK, .22 * k); sw = lerp(.25, 1.0, ease((t - q) / .16)); c.save(); c.translate(960, 0); c.scale(sw, 1); c.translate(-960, 0); lit11(c, (200, 0, 1720, 1080), lambda c: lb11(c, 960, 285, 222, t, back=True, clean=k, front=(False, False)), lerp(.45, .12, k), None, 0, DARKB, PINK, .8, 6); c.restore()
def d_monday(c, t, u, d):
    v = u; a_rescue(c, S0('l2') - .02 + v, 1.0 + v, 3); wash(c, (1, 1, 1), .85 * (1 - ease(v / .22))) if v < .22 else None; label11(c, 'MONDAY', 420, 250, 76, popt(t, A('l28', 8) - .06, .18, 2.0), INK, SUN, -.05, rim=False); vignette(c, .5)
def d_but(c, t, u, d):
    dduo11(c, t, dict(mood='wide', look=(.7, 0) if t < A('d13', 4) else (-.2, -.7), tilt=.05), dict(mood='flat' if t > A('d13', 5) else 'calm', look=(-.5, 0), tilt=.10 * math.sin(t * 8) if t > A('d13', 6) else 0), xh=650, xl=1250, y=520, r=185); [text(c, 'KNOCK', 330 + 230 * i, 250 - 34 * i, 66 * popt(t, A('d13', 7) - .1 + .12 * i, .16, 2.0), BLUE, stroke=11) if t > A('d13', 7) - .08 + .12 * i else None for i in range(3)]
def d_drip(c, t, u, d):
    """What it was."""
    K = KNOCKS[6:9]; k = ease(u / d); q = A('l29', 3) - .1; cam = (lerp(1500, 1590, k), lerp(520, 600, k), lerp(1.05, 1.42, k)); show11(c, 'knock', cam, (), [pulse11(1690, 668, a, BLUE, 1.25, z=.28, reach=1700) for a in K], t, amb=(.030, .030, .075), lines=1.35, hum=humglow11(t, .55))
    with In11(c, cam):
        for a in K:
            v = t - a + .34
            if 0 < v < .34: yy = 430 + 238 * (v / .34) ** 2; glow(c, 1690, yy, 60, BLUE, .8); drop11(c, 1690, yy, 13)
            splash11(c, 1690, 662, 60, t - a, (.75, .9, 1), 14)
        v = (t - K[0] + .9) % .30; drop11(c, 1690, 432 + 6 * math.sin(t * 5), 8 + 3 * math.sin(t * 5)) if t < K[0] - .34 else None
    for i, a in enumerate(K): X, Y = at11(cam, (1440, 1500, 1930)[i], (560, 430, 520)[i]); boom11(c, 'KNOCK', X, Y, 104, t - a, PAPER, (-.06, .04, -.03)[i], .8)
    if t > q: n = int(9000 * ease((t - A('l29', 5)) / (Z('l29', 10) - A('l29', 5)))); text(c, f'{n:,}', 560, 460, 190, SUN, stroke=22); text(c, 'YEARS', 560, 570, 96, PAPER, stroke=15)
def d_save(c, t, u, d):
    """The first one who went in to save it."""
    cam = (1580, 660, 1.42); show11(c, 'knock', cam, [lan11(1380, 760, t, .30, 1.25, 900), mlamp11(1430, 560, 1.0, .30, .8, 700)], amb=WARMA); w = math.sin(t * 7)
    with In11(c, cam):
        c.new_path(); c.move_to(1540, 940); c.curve_to(1560, 820, 1590, 736, 1640, 716); c.curve_to(1680, 706, 1720, 708, 1750, 720); c.curve_to(1800, 748, 1830, 830, 1846, 940); c.curve_to(1750, 962, 1640, 962, 1540, 940); c.close_path(); fill_stroke(c, rgb('E8485A'), 10); [line(c, [(1562 + 12 * i, 880 - 80 * i), (1690, 902 - 84 * i), (1826 - 12 * i, 880 - 80 * i)], 11, PAPER, .9) for i in range(2)]; plaster(c, 1700, 690, 36, -.3); him11(c, 1450, 958, 420, 1.0, t, 1, None, mood='happy', look=(.8, .1), hands=((-.16, .17), (.40, .0 + .02 * w))); lantern(c, 1330, 952, 90, 1); drop11(c, 1690, 440 + 200 * ((t * .9) % 1) ** 2, 11)
        mitt11(c, 1628, 712 + 4 * w, 34, 1.45)
    q = popt(t, A('l29', 14), .2, 2.0); (bubble11(c, 560, 250, 620, 170, (640, 400), q), text(c, "IT'S OKAY. I'M HERE.", 560, 272, 62, INK)) if q > .3 else None; vignette(c, .35)
LIES = (('IT\'S GREAT!', 430, 210, -.06), ('NICE AND BRIGHT!', 1440, 240, .05), ('NEVER BETTER!', 380, 470, .04), ('AS BRIGHT AS EVER!', 1530, 590, -.04))
def d_shining(c, t, u, d):
    """The way she heard it: a voice in a cave that goes on and on about how it shines."""
    c.set_source_rgb(*DARKB); c.paint(); dher11(c, t, 960, 600, 190, goggles=0.0, mood='worry' if t > A('l30', 5) else 'calm', talk=talk('l30', t), look=(.5 * math.sin(t * 2.6), -.2), tilt=.05 * math.sin(t * 2.6), dark=.40)
    for i, (w, x, y, r) in enumerate(LIES): k = popt(t, A('l30', 1) + .02 + .36 * i, .2, 1.9); label11(c, w, x + 8 * math.sin(t * 2 + i), y + 10 * math.sin(t * 1.7 + i * 2), 66, k, INK, SUN, r, rim=False)
def hand11(c, x, y, s, rot=0.0, point=False, mir=1, rim=None):
    """Her bare hand, from the back. (x, y): the middle of the palm. point: only the first finger is out."""
    with At(c, x, y, s, rot, mir):
        rr(c, -.42, .30, .84, 11, .20); fill_stroke(c, rgb(SUIT), .10); rr(c, -.48, .28, .96, .30, .12); fill_stroke(c, rgb(SUIT_D), .09)
        for i, (fx, L_) in enumerate(((-.32, .74), (-.10, .92), (.13, .88), (.34, .66))): q = L_ if not point or i == 0 else .28; a = (-.16, -.05, .06, .18)[i]; line(c, [(fx, -.10), (fx + a * q, -.25 - q * .62)], .27, INK); line(c, [(fx, -.10), (fx + a * q, -.25 - q * .62)], .185, rgb(SKL))
        line(c, [(.36, .20), (.70, -.14)], .28, INK); rr(c, -.44, -.34, .90, .80, .30); fill_stroke(c, rgb(SKL), .09); line(c, [(.34, .16), (.70, -.14)], .19, rgb(SKL)); [line(c, [(fx, -.12), (fx + a * .5, -.40)], .185, rgb(SKL)) for fx, a in ((-.32, -.16), (-.10, -.05), (.13, .06), (.34, .18))]
def d_conf(c, t, u, d):
    """Her card. The dots say what she wrote down on the first night."""
    dark11(c, t, (900, 520, 1.6), .45); q = A('l30', 12) - .12; k = ease(u / .3)
    with At(c, 960, 500, lerp(.92, 1.0, k), -.03):
        rr(c, -760, -210, 1520, 420, 40); c.set_source_rgb(*mix(rgb('FFF6E9'), DARKB, .16)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); S = 62; n = int(clamp((t - q) / .75) * 8.99) if t > q else 0; x0 = -((7) * 2.5 * S + S) / 2
        for i, ch in enumerate('confused'):
            on = i < n; [(disc(c, x0 + i * 2.5 * S + (j // 3) * S, -58 + (j % 3 - 1) * S * .84 + 40, S * (.30 if str(j + 1) in BRAILLE[ch] else .07)), fillc(c, 'E8485A' if on and str(j + 1) in BRAILLE[ch] else INK)) for j in range(6)]; (text(c, ch.upper(), x0 + i * 2.5 * S + S / 2, 172, 92, rgb('E8485A')) if on else None)
        fx = lerp(-820, 960, clamp((t - q + .25) / 1.10)); hand11(c, fx, 150, 120, .10, True)
def d_look(c, t, u, d):
    """She takes his cap off."""
    q = A('l30', 16) - .05; k = ease((t - q) / .45); g = ease((t - A('l30', 13) + .05) / .45); r = 190; xh, y = 690, 540; xl, yl = 1270, 510; dark11(c, t, (1200, 560, 1.35), .7); capy = lerp(0, -190, k); rim, a = rimh11(t)
    if k < .02: dhim11(c, t, xh, y, r, mood='wide', look=(.3, -.9), blink=bl(t, .1))
    else: bare11(c, t, xh, y, r, 0, mood='wide', look=(.2, -.9)); lit11(c, (xh - 500, -200, xh + 700, 800), lambda c: (c.save(), c.translate(xh, y + capy), c.rotate(.10 * k), cap(c, r, r * .115), c.restore()), .42, None, 0, DARKB, rim, a, 5)
    hx, hy = (xh + 165 - xl) / 186, (y - 130 + capy - yl) / 186; dher11(c, t, xl, yl, 186, goggles=0.0, mood='calm', talk=talk('l30', t), look=(-.7, 0), tilt=-.08, hands=((lerp(-1.1, hx, g), lerp(3.2, hy, g)), (1.1, 3.2)), bends=(1, -1), glove=False)
BUMPS = ((-.36, -.62, .17), (.08, -.80, .13), (.48, -.58, .18), (-.80, -.22, .14), (.84, -.14, .13), (-.70, .42, .14), (.72, .42, .13), (-.04, -.40, .11), (.34, .82, .12))
def bare11(c, t, x, y, r, n=0, hot=-1, blank=False, **k):
    """His head without the cap. n: how many of the nine bumps she has found."""
    rim, a = rimh11(t); lit11(c, (x - r * 3, y - r * 2.2, x + r * 3, H + 400), lambda c: (rr(c, x - r * 1.24, y + r * 1.16, r * 2.48, r * 6, r * .95), fill_stroke(c, TEAL, r * .115), [line(c, [(x + s_ * r * .52, y + r * 1.2), (x + s_ * r * .52, y + r * 6)], r * .2, SUN) for s_ in (-1, 1)], rr(c, x - r * .62, y + r * .86, r * 1.24, r * .40, r * .2), fill_stroke(c, mix(TEAL, INK, .22), r * .1)), .62, None, 0, DARKB, rim, a, 5)
    for i in range(12): an = math.pi * i / 6; disc(c, x + 5 * math.cos(an), y + 5 * math.sin(an), r * 1.05); c.set_source_rgba(*rim, a * .5); c.fill()
    disc(c, x, y, r * 1.05); fillc(c, INK); disc(c, x, y, r * .97); fillc(c, (.095, .10, .23))
    for i, (dx, dy, q) in enumerate(BUMPS):
        on = i < n; h = i == hot; disc(c, x + dx * r, y + dy * r, q * r); c.set_source_rgba(*(PINK if on else (.16, .17, .34)), .30 if on else 1); c.fill_preserve(); c.set_source_rgba(*(mix(PINK, (1, 1, 1), .35) if on else (.26, .28, .50)), 1); c.set_line_width(r * (.045 if on else .025)); c.stroke()
        if on: text(c, str(i + 1), x + dx * r, y + dy * r + q * r * .42, q * r * 1.25, (1, 1, 1))
        if h: glow(c, x + dx * r, y + dy * r, r * .5, PINK, .6)
    if not blank: face11(c, x, y, r, t=t, **k)
def d_hands(c, t, u, d):
    """Two hands without gloves, very careful."""
    dark11(c, t, (1200, 560, 1.5), .6); w = ease(u / .6); bare11(c, t, 960, 520, 300, 0, mood='wide', look=(.5 * math.sin(t * 2), -.9), blink=bl(t, .7)); rim = PINK
    for s_ in (-1, 1): x, y = 960 + s_ * lerp(760, 330, w) + 12 * math.sin(t * 2.4 + s_), lerp(760, 380, w) + 14 * math.cos(t * 2.1 + s_); lit11(c, (x - 560, y - 500, x + 560, H + 100), lambda c: hand11(c, x, y, 150, s_ * -.62, False, -s_), .20, None, 0, DARKB, rim, .6, 5)
def d_bumps(c, t, u, d):
    a, b = S0('l31') + .15, A('l32', 2) + .10; n = int(clamp((t - a) / (b - a)) * 9.001); dark11(c, t, (1200, 560, 1.5), .6); m = 'worry' if S0('d15') - .1 < t < S0('l32') else 'wide' if t < S0('d16') - .1 else 'sad' if t < S0('d16') + .8 else 'tired'; r = 330; x, y = 960, 500; bare11(c, t, x, y, r, n, n - 1 if n < 9 else -1, mood=m, look=(.2, -.8) if t < S0('d16') - .1 else (.6, 0), blink=bl(t, .7))
    i = min(8, n); dx, dy, q = BUMPS[i]; v = clamp((t - a) / (b - a)) * 9 % 1 if n < 9 else 1; px, py = (BUMPS[i - 1][:2] if i else (.9, -.6)); k = ease(v * 1.5); fx, fy = x + r * lerp(px, dx, k), y + r * lerp(py, dy, k); aw = ease((t - b - .15) / .4); s_ = 1; fx, fy = lerp(fx, 1700, aw), lerp(fy, 1300, aw); lit11(c, (0, 0, W, H + 100), lambda c: hand11(c, fx + 62, fy + 118, 128, .16, True), .16, None, 0, DARKB, PINK, .65, 5); (lambda k: (disc(c, 1640, 300, 118 * k), fill_stroke(c, INK, 0), disc(c, 1640, 300, 118 * k), c.set_source_rgb(*PAPER), c.set_line_width(9), c.stroke(), text(c, str(n), 1640, 300 + 58 * k, 160 * k, SUN)))(1 + .16 * math.exp(-(v % 1) * 9) if n < 9 else 1.08) if n else None
def d_oh(c, t, u, d):
    q = A('l33', 1) - .08; dark11(c, t, (1500, 520, 1.6), .75); k = ease((t - q) / .3); glow(c, 960, 480, 900, SUN, .20 * k)
    with Cam(c, lerp(1.0, 1.12, ease(u / d)), 960, 480): dher11(c, t, 960, 500, 240, goggles=0.0, mood='flat' if t < S0('l33') else 'shock' if t < S1('l33') and (t < A('l33', 1) - .3 or t > q) else 'calm', talk=talk('l33', t), look=(-.2, -.1), tilt=-.04, dark=lerp(.45, .26, k), ra=.8, glove=False)
_rel = {}
def relief11(x, y):
    """How high his face stands out at this place of his head (unit circle): what fingers read."""
    v = 0.0
    for dx, dy, q in BUMPS: d_ = math.hypot(x - dx, y - dy) / q; v = max(v, math.exp(-((d_ - 1) / .30) ** 2))
    for s_ in (-1, 1): d_ = math.hypot((x - s_ * .36) / .18, (y - .06) / .23); v = max(v, 1.15 * math.exp(-max(0, d_ - .75) ** 2 * 9))
    if abs(x) < .30: yy = .50 + .12 * (1 - (x / .24) ** 2); v = max(v, 1.1 * math.exp(-((y - yy) / .055) ** 2))
    return max(v, math.exp(-((math.hypot(x, y) - 1) / .05) ** 2))
def d_moon(c, t, u, d):
    """What it looks like to her: a moon in raised dots."""
    c.set_source_rgb(*DARKB); c.paint(); a = A('l33', 2) - .12; v = t - a; R_ = 400; st = 30; x0, y0 = 960, 490; glow(c, x0, y0, 900, PINK, .20 * ease(v / .8)); w = v * 2.2
    if 'd' not in _rel: _rel['d'] = [(i * st, j * st, relief11(i * st / R_, j * st / R_)) for i in range(-14, 15) for j in range(-14, 15) if math.hypot(i, j) * st <= R_ * 1.03]
    for px, py, h in _rel['d']:
        q = math.hypot(px, py) / R_; k = clamp((w - q) / .35)
        if k < .02: continue
        z = 1 + .10 * math.sin(t * 2.2 - q * 5); r = (2.8 + 10.2 * h) * out_back(k, 2.2) * z; col = mix(mix(DARKB, PINK, .55), rgb('FFF1D8'), min(1, h * 1.05)); X, Y = x0 + px, y0 + py; disc(c, X + 3 * h, Y + 4 * h, r); c.set_source_rgba(.45, .10, .30, .8 * h); c.fill(); disc(c, X, Y, max(.5, r)); c.set_source_rgb(*col); c.fill()
    for s_ in (-1, 1): m = ease((t - S0('l34') + .2) / .8); x, y = x0 + s_ * lerp(520, 640, m), lerp(640, 760, m); lit11(c, (x - 560, y - 500, x + 560, H + 100), lambda c: hand11(c, x, y, 150, s_ * -.62, False, -s_), .20, None, 0, DARKB, PINK, .6, 5)
# ================ you started whispering ================
def d_went(c, t, u, d): q = A('l34', 12) - .1; dduo11(c, t, dict(mood='worry' if t < q else 'wide', look=(.7, 0) if t < A('l34', 16) else (0, 0), blink=bl(t, .3), sweat=1 if t > q else 0), dict(mood='calm' if t < q else 'smug', talk=talk('l34', t), look=(-.6, 0), tilt=-.07), xh=640, xl=1240, y=490, r=196)
def d_every(c, t, u, d):
    """She says it to us, too."""
    q = A('l35', 7) - .12; k = ease((t - q) / .3); dark11(c, t, (1500, 520, lerp(1.6, 1.75, ease(u / d))), .8)
    with Cam(c, lerp(1.0, 1.10, k), 960, 480): dher11(c, t, 960, 500, 232, goggles=0.0, mood='calm' if t < q else 'smug', talk=talk('l35', t), look=(-.6, 0) if t < q else (0, 0), tilt=-.07 if t < q else .05, dark=.34, glove=False)
def d_sorry(c, t, u, d):
    """The note has stopped, and all the lines with it. He says it out loud."""
    c.set_source_rgb(*DARKB); c.paint(); a = S0('d17'); sp = t >= a - .02; k = popt(t, a - .02, .16, 2.4); dhim11(c, t, 960, 580, 220, .50, 0, .34, mood='wide' if not sp else 'worry', talk=talk('d17', t) * 1.1, look=(0, 0), sweat=1); (text(c, 'SORRY.', 960, 232, 170 * k, SUN, stroke=22) if k > .03 else None)
def d_talk(c, t, u, d): c.set_source_rgb(*DARKB); c.paint(); (lambda: (dhim11(c, t, 640, 500, 190, .60, 0, .32, mood='calm', look=(.8, 0), blink=bl(t, .1)), dher11(c, t, 1240, 508, 188, goggles=0.0, mood='calm', talk=talk('l36', t), look=(-.6, 0), tilt=-.05)))()
def roundpic11(c, x, y, r, draw, k=1.0, z=None, fx=960, fy=540, col=PAPER):
    """One of his pictures, small and round."""
    if k < .03: return
    z = z or r / 520
    with Cam(c, k, x, y): glow(c, x, y, r * 2.0, SUN, .30); disc(c, x, y, r + 9); fillc(c, col); c.save(); disc(c, x, y, r); c.clip(); c.translate(x, y); c.scale(z, z); c.translate(-fx, -fy); draw(c); c.restore()
def d_nobody(c, t, u, d):
    """Butter, a window, a snowstorm that stands still: what she has of the light now."""
    c.set_source_rgb(*DARKB); c.paint(); q = A('l36', 16) - .1; w = ease((t - A('l36', 10)) / 1.5); glow(c, 960, 420, 1000, SUN, .12 + .10 * w); dher11(c, t, 960, 560, 215, goggles=0.0, mood='calm' if t < A('l36', 20) - .1 else 'happy', talk=talk('l36', t), look=(0, -.4 * w), tilt=.05 * math.sin(t * 1.3), dark=.30, ra=.6)
    for i, (x, y, r, fn) in enumerate(((330, 330, 170, lambda c: butter11(c, t, 1, .6)), (1590, 300, 176, lambda c: home11(c, t, 3.0, 1.0)), (1500, 700, 150, lambda c: snowstop11(c, t, 1.0, 4.0)))): roundpic11(c, x, y + 12 * math.sin(t * 1.4 + i * 2), r, fn, popt(t, A('l36', 11) + .45 * i, .3, 1.5), fx=(960, 1110, 960)[i], fy=(560, 640, 640)[i], z=(r / 430, r / 330, r / 420)[i])
def d_stop(c, t, u, d):
    """They both hear that there is nothing to hear."""
    q = A('d18', 6) - .1; k = ease(u / d); up = t > A('d18', 2); lv = lev11(t); dsit11(c, t, (1200, lerp(905, 860, k), lerp(1.60, 1.35, k)), dict(mood='wide' if t < q + .6 else 'happy', look=(.1, -.9) if up else (.7, 0), blink=bl(t, .6)), dict(mood='flat' if t < q + .3 else 'happy', look=(-.1, -.6) if up else (-.5, 0), tilt=.08 if up else 0), 1.0, s=320, up=True); yy = lerp(958, 1000, ease((t - q) / 1.2)); a = ease(u / .5)
    P = [(x, yy + (6 - 4 * k) * math.sin(x / 70 + t * 1.6)) for x in range(-20, W + 40, 22)]; c.new_path(); c.move_to(-20, H + 20); [c.line_to(*p) for p in P]; c.line_to(W + 20, H + 20); c.close_path(); g = cairo.LinearGradient(0, yy, 0, H); g.add_color_stop_rgba(0, .14, .30, .66, .85 * a); g.add_color_stop_rgba(1, .05, .10, .30, .95 * a); c.set_source(g); c.fill(); line(c, P, 8, (.70, .88, 1.0), .9 * a); fade_out(c, u, d, .4)
SHOTS_D = [(CS[4], n4_card), (s_('d1') - .12, d_eyes), (s_('d2') - .12, d_heart), (A('d2', 14) - .12, d_slow), (s_('d3') - .12, d_hum), (s_('l19') - .12, d_fill), (s_('d4') - .12, d_bottle), (s_('l20') - .14, d_inside), (s_('d5') - .14, d_boots), (A('d5', 5) - .12, d_noup),
           (s_('l21') - .14, d_tellme), (s_('d6') - .14, d_tell), (A('d6', 18) - .12, d_cant), (s_('l22') - .12, d_me), (s_('d7') - .12, d_no), (s_('l23') - .12, d_yep), (s_('d8') - .06, d_clues), (s_('l24') - .14, d_born), (s_('d9') - .12, d_ask), (s_('l25') - .12, d_elbow), (s_('l26') - .12, d_isit),
           (s_('d12') - .14, d_who), (s_('l28') - .12, d_rescue), (A('l28', 5) - .12, d_monday), (s_('d13') - .12, d_but), (s_('l29') - .12, d_drip), (A('l29', 11) - .12, d_save), (s_('l30') - .12, d_shining), (A('l30', 9) - .12, d_conf), (A('l30', 13) - .14, d_look), (s_('d14') - .12, d_hands), (s_('l31') - .12, d_bumps),
           (s_('l33') - .16, d_oh), (A('l33', 2) - .12, d_moon), (A('l34', 6) - .10, d_went), (s_('l35') - .12, d_every), (T_HSTOP, d_sorry), (s_('l36') - .14, d_talk), (A('l36', 10) - .12, d_nobody), (s_('d18') - .14, d_stop)]
NOHUD = ('n4_card',)
