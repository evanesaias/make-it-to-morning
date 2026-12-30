"""Long 11, shots of night three: he goes first, she tells him where to; stone that is called after food; a million crystals with a little moon in each; and then his head goes out. From T_DARK on the narrator whispers."""
from L11_b import *
RIMB = (.42, .50, .92)      # the thin blue line that shows people in the dark
GYC = lambda x: float(np.interp(x, [380, 700, 980, 1300, 1650, 2000, 2400], [1070, 1000, 980, 900, 870, 760, 700]))      # the ground of the room 'climb'
def eyes11(c, x, y, r, t, **k): face11(c, x, y, r, t=t, **k)
def n3_card(c, t, u, d): card11(c, u, t, 3)
# ================ up ================
def c_first(c, t, u, d):
    k = ease(u / d); w = ease((t - A('c1', 5)) / 1.5); xy = lambda q: (lerp(1935, 2262, q), float(np.interp(lerp(1935, 2262, q), [1870, 1935, 2010, 2050, 2130, 2190, 2230, 2262], [756, 764, 768, 730, 662, 598, 558, 550]))); a, b = xy(clamp(w)), xy(clamp(w * 1.05 - .05) - .20); cam = (lerp(1640, 1846, k), lerp(720, 620, k), lerp(1.02, 1.28, k)); mv = 1.0 if 0 < w < 1 else 0
    map11(c, t, cam, lerp(.47, .56, k), 'storm', rain=.9, him=(*a, 62, mv), her=(*b, 62, mv), hph=ph11(t)); X, Y = at11(cam, 2262, 440); q = popt(t, A('c1', 9) - .08); arrow11(c, 1560 if False else X + 210, Y + 40 - 10 * math.sin(t * 6), 190, math.pi, 34, SUN) if q > .3 else None
def c_lead(c, t, u, d):
    k = u / d; x = lerp(560, 960, k); y = GYC(x); ph = ph11(t); cam = (lerp(700, 960, k), lerp(830, 780, k), 1.42); show11(c, 'climb', cam, [mlamp11(x + 40, y - 330, ph, .28, 1.9, 620)], amb=(.085, .085, .205)); xl = x - 250
    with In11(c, cam): lit11(c, (xl - 260, y - 500, xl + 260, y + 120), lambda c: lwalk11(c, xl, GYC(xl) + 4, 380, t, .9, 1, mood='calm' if t < A('c1', 19) - .1 else 'smug'), dk11(ph), None, 0, DKC); hwalk11(c, x, y + 4, 380, t, ph, .9, 1, mood='smug', look=(.4, -.2), arms=((-.16, .10), (.24, -.04)))
def c_low(c, t, u, d):
    q = BONKS[1]; hit = t >= q; v = t - q; k = clamp(u / (q - t + u)); ph = ph11(t); x = lerp(1010, 1255, k); y = GYC(x); w = ease(v / .26) if hit else 0; cam = (lerp(1180, 1240, ease(k)) + (14 * math.exp(-v * 7) * math.sin(v * 70) if hit else 0), 655, 1.42 + (.10 * math.exp(-v * 5) if hit else 0)); show11(c, 'climb', cam, [mlamp11(x + 30, y - 420, ph, .24, 2.3, 640)], amb=(.095, .092, .21))
    with In11(c, cam):
        lit11(c, (640, 380, 1080, 1100), lambda c: lucy11(c, 860, GYC(860) + 4, 440, t, mood='calm', talk=talk('l15', t), look=(.6, 0), stick=.42), dk11(ph), None, 0, DKC); him11(c, x - 34 * w, y + 4, 520, ph, t, 1, None, mood='woozy' if hit else 'smug', look=(0, 0) if hit else (.5, .1), tilt=-.24 * w, lean=-.10 * w, feet=None if hit else ((.12 * math.cos(t * 9), -.04 * max(0, math.sin(t * 9))), (-.12 * math.cos(t * 9), -.04 * max(0, -math.sin(t * 9)))))
        if hit: bang11(c, x + 26, y - 480, 150, v, .45); stars11(c, x - 52, y - 470, 105, v - .22, 9)
    if hit: boom11(c, 'BONK', 1450, 640, 200, v, SUN, .08, 1.1)
def c_step(c, t, u, d):
    """Down at their feet. Her stick finds the puddle, her boots go over it, and his do not."""
    ph = ph11(t); cam = (900, 900, 2.0); show11(c, 'climb', cam, [mlamp11(960, 760, ph, .30, 1.3, 420)], amb=(.12, .12, .27)); v = t - T_SPLASH; px, py = 1130, 838; g = cairo.LinearGradient(0, py - 60, 0, py + 70); g.add_color_stop_rgb(0, .20, .36, .60); g.add_color_stop_rgb(1, .08, .16, .34); oval(c, px, py, 330, 62); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); oval(c, px - 60, py - 14, 150, 16); fillc(c, (.7, .85, 1), .35)
    for k in (0, .16, .32): (oval(c, px, py, 330 * clamp((v - k) * 1.8), 62 * clamp((v - k) * 1.8)), c.set_source_rgba(.8, .92, 1, .7 * (1 - clamp((v - k) * 1.6))), c.set_line_width(7), c.stroke()) if v > k else None
    if v < 0: q = clamp((u + .1) / (T_SPLASH - t + u)); fx, fy = lerp(700, 1130, q), 838 - 170 * math.sin(math.pi * clamp(q * 1.02))
    else: fx, fy = 1130, 846
    def leg(x0, y0, x1, y1): kx, ky = (x0 + x1) / 2 + 40, (y0 + y1) / 2 + 10; line(c, [(x0, y0), (kx, ky), (x1, y1 - 34)], 118, INK); line(c, [(x0, y0), (kx, ky), (x1, y1 - 34)], 84, rgb('3A3F70')); rr(c, x1 - 74, y1 - 74, 190, 96, 40); fill_stroke(c, EMBER, 16); rr(c, x1 - 74, y1 + 2, 190, 26, 12); fill_stroke(c, PAPER, 12)
    leg(560, 60, 620, 850); leg(650, 60, fx, fy); splash11(c, 1160, 830, 210, v, (.75, .9, 1), 26)
    lit11(c, (1380, 0, 1920, 1080), lambda c: (stick11(c, 1420, 380, 452, .10, 15), [(line(c, [(1690 + dx, -20), (1690 + dx * 1.1, 800)], 112, INK), line(c, [(1690 + dx, -20), (1690 + dx * 1.1, 800)], 80, rgb(SUIT_D)), rr(c, 1618 + dx * 1.1, 772, 184, 94, 40), fill_stroke(c, rgb('FFD34E'), 16)) for dx in (110, -40)]), dk11(ph) * .8, None, 0, DKC); boom11(c, 'SPLASH', 1130, 420, 190, v, (.80, .92, 1.0), -.06, .85)
def c_clicks(c, t, u, d):
    ph = ph11(t); cam = (lerp(1180, 1330, u / d), 640, 1.5); mx, my = cam[0] + (640 - 960) / 1.5, cam[1] + (600 - 540) / 1.5; T_ = [a for a in TKSOFT + CLICKS[:2]]; last = since(t, T_); show11(c, 'climb', cam, [mlamp11(cam[0] - 560, 700, ph, .30, .7, 420)], [pulse11(mx + 60, my, a, PINK, .9 if a in CLICKS else .6, reach=1300) for a in T_], t, amb=(.060, .058, .15), lines=1.2)
    lit11(c, (120, 0, 1200, 1080), lambda c: lb11(c, 600, 480, 220, t, mood='calm', talk=.55 if last < .12 else 0, look=(.7, 0), tilt=.02), .26, None, 0, DKC, PINK, .75 * math.exp(-last * 3.5), 6); [tk11(c, 780, 610, t - a, 1, 1.35 if a in CLICKS else .95) for a in T_]
def c_nervous(c, t, u, d):
    p = .10 * math.sin(t * 9) if u > .35 else 0; pairb11(c, t, dict(mood='worry', look=(.8, -.1), sweat=1, tilt=.06, hands=((-1.0, 3.2), (2.05, -.42 + p)), shiver=.6), dict(mood='flat', look=(-.3, 0), tilt=.03 + .02 * math.sin(t * 9)), xh=690, xl=1240, y=520, r=195, cam=(1500, 560, 1.6), room='climb', order=0)
# ================ food ================
def hbroom11(c, t, room, cam, lx, ly, ph, **k): show11(c, room, cam, [mlamp11(lx, ly, ph, .26, k.get('p', 1.2), k.get('r', 760))], amb=k.get('amb', (.14, .13, .25)))
def c_food(c, t, u, d):
    """An empty thermos, and an empty stomach."""
    ph = ph11(t); q = A('c3', 4) - .1; k = ease((t - q) / .4); pairb11(c, t, dict(mood='sad' if t < q else 'shock' if u > 2.6 else 'worry', look=(.7, .4) if t < q else (-.6, -.7), hands=((-1.0, 3.2), (1.0, 3.2)) if t < q else ((-.35, 2.25), (.35, 2.35))), dict(mood='flat' if t < q else 'calm', look=(-.3, .3)), xh=660, xl=1330, y=480, r=185, cam=(1900, 560, 1.55), room='climb')
    if t < q + .5: a = 1 - ease((t - q - .2) / .3); c.push_group(); thermos11(c, 1000, 520, 190, math.pi, cup=False); v = (u - .55) % 1.1; (drop11(c, 1000, 660 + 640 * v * v, 13) if u > .55 and v < .8 else None); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a))
    v = t - A('c3', 10) + .1; boom11(c, 'GRRROWL', 640, 900 if False else 850, 120, v, SUN, .04 * math.sin(t * 40), .95)
def rockfood(c, t, u, room, word, lab, t0, mood, look, x, cam0, cam1, d, ph, hx=0.0, hands=None):
    k = ease(u / d); cam = tuple(lerp(a, b, k) for a, b in zip(cam0, cam1)); hbroom11(c, t, room, cam, 960 + (x - 960) * .5, 560, max(ph, .30), p=1.35, r=980, amb=(.20, .18, .34)); hb11(c, x, 760, 150, t, ph, 1.0, mood=mood, look=look, hands=hands); label11(c, word, lab[0], lab[1], 104, popt(t, t0, .16, 2.4), INK, SUN, lab[2], rim=False)
def c_popcorn(c, t, u, d): rockfood(c, t, u, 'popcorn', 'POPCORN', (1120, 300, -.03), A('c3', 14) - .08, 'happy', (.6, -.6), 420, (960, 540, 1.0), (980, 530, 1.06), d, ph11(t))
def c_bacon(c, t, u, d): rockfood(c, t, u, 'bacon', 'BACON', (820, 300, .03), A('c3', 16) - .08, 'laugh', (-.6, -.6), 1500, (960, 540, 1.0), (940, 530, 1.06), d, ph11(t))
def c_straws(c, t, u, d): rockfood(c, t, u, 'straws', 'SODA STRAWS', (1220, 700, -.03), A('c3', 19) - .08, 'shock' if t > A('c3', 19) else 'happy', (.3, -1.0), 520, (960, 560, 1.0), (980, 520, 1.08), d, ph11(t))
def popstone11(c, x, y, r):
    R = random.Random(5)
    for lw, col in ((r * .16, INK), (0, None)):
        for i in range(7): a = 2 * math.pi * i / 6; q = .52 if i < 6 else 0; disc(c, x + math.cos(a) * r * q, y + math.sin(a) * r * q, r * .46 + lw); fillc(c, col or rgb(('FFF3D8', 'FBE4BC')[i % 2]))
    [line(c, [(x - r * .3 + dx, y - r * .1 + dy), (x - r * .1 + dx, y + r * .04 + dy)], r * .06, rgb('C89A66')) for dx, dy in ((0, 0), (.4 * r, -.3 * r), (.3 * r, .4 * r))]
def c_rock(c, t, u, d):
    q = A('c3', 26) - .02; v = t - q; bite = clamp((t - q + .30) / .30); ph = ph11(t); hbroom11(c, t, 'popcorn', (1080, 560, 1.35), 900, 520, .34, p=1.2, r=820, amb=(.13, .12, .24)); hx, hy = lerp(.95, .30, ease(bite)), lerp(1.35, .66, ease(bite)); sh = 9 * math.exp(-v * 7) * math.sin(v * 90) if v > 0 else 0; hb11(c, 900 + sh, 490, 215, t, max(ph, .22), 1.0, mood='happy' if t < q - .3 else 'shock' if t < q else 'sad', look=(.7, .5) if t < q else (0, .2), talk=.8 if q - .30 < t < q else 0, hands=((-1.0, 3.2), (hx, hy)), bends=(1, 1), tilt=-.05 if v > 0 else 0); popstone11(c, 900 + 215 * hx + sh, 490 + 215 * hy - 26, 62)
    if v > 0: bang11(c, 965, 620, 150, v, .4); boom11(c, 'CLONK', 1400, 420, 190, v, PAPER, .06, 1.2); (lambda a, b: (c.save(), c.translate(a, b), c.rotate(v * 9), rr(c, -13, -15, 26, 30, 7), fill_stroke(c, PAPER, 7), c.restore()))(980 + 420 * v, 610 - 520 * v + 1500 * v * v) if v < 1.1 else None
    fact_tag(c, t, A('c3', 21) + .1, S0('c3') + 99, 'National Park Service', y=905)
def bagel11(c, x, y, s):
    oval(c, x, y, s, s * .62); fill_stroke(c, rgb('C98A4E'), s * .07); c.new_path(); n = 14; P = [(x + math.cos(i * math.pi / 7) * s * (.84 + .05 * math.sin(i * 2.4)), y - s * .07 + math.sin(i * math.pi / 7) * s * (.48 + .04 * math.cos(i * 3.1))) for i in range(n)]; m = [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*m[-1]); [c.curve_to(*P[i], *P[i], *m[i]) for i in range(n)]; c.close_path(); fill_stroke(c, rgb('FFFDF4'), s * .05); oval(c, x, y - s * .06, s * .24, s * .13); fill_stroke(c, rgb('8E5A30'), s * .06); [line(c, [(x - s * .5 + s * .1 * i, y - s * (.30 + .02 * i)), (x - s * .36 + s * .1 * i, y - s * (.33 + .02 * i))], s * .05, (1, 1, 1)) for i in range(2)]
def c_milk(c, t, u, d):
    k = ease(u / d); ph = ph11(t); cam = (lerp(800, 850, k), lerp(610, 640, k), lerp(1.42, 1.30, k)); hbroom11(c, t, 'milk', cam, 640, 720, .36, p=1.45, r=900, amb=(.17, .16, .32)); y = 1010
    with In11(c, cam): him11(c, 560, y, 330, ph, t, 1, None, mood='shock' if A('c4', 14) < t else 'happy', look=(.5, -.7) if t < Z('c4', 14) + .3 else (.0, 0), hands=((-.16, .17), (.24, -.10))); lit11(c, (120, 600, 480, 1080), lambda c: lucy11(c, 300, y + 6, 345, t, mood='calm', look=(.5, 0), stick=.2), dk11(ph) * .8, None, 0, DKC)
    q = popt(t, A('c4', 8) - .1) * (1 - ease((t - A('c4', 12) + .1) / .2))
    if q > .03: (lambda: (c.save(), c.translate(900, 560), c.scale(q, q), [(disc(c, dx, dy, r), fill_stroke(c, PAPER, 9)) for dx, dy, r in ((-250, 130, 16), (-205, 92, 26))], oval(c, 40, 0, 240, 150), fill_stroke(c, PAPER, 12), bagel11(c, 40, 14, 130), c.restore()))()
    label11(c, 'MOONMILK', 1240, 470, 128, popt(t, A('c4', 14) - .06, .2, 2.0), INK, PAPER, -.03, rim=False); fact_tag(c, t, A('c4', 12), S0('c4') + 99, 'National Park Service', y=905)
def c_wasnt(c, t, u, d):
    ph = ph11(t); q = A('c4', 18) - .1; w = math.sin(t * 9) if t > q else 0; hbroom11(c, t, 'milk', (1200, 420, 1.5), 1000, 560, .34, p=1.3, r=800, amb=(.14, .13, .28)); lit11(c, (900, 0, 1900, 1080), lambda c: lb11(c, 1340, 500, 190, t, mood='flat' if t < q + .7 else 'happy', look=(-.6, 0), tilt=-.06), dk11(ph) * .8, None, 0, DKC); hb11(c, 690, 520, 200, t, ph, 1.0, mood='worry', look=(.35 * w, 0), tilt=.05 * w, hands=((-1.45 + .08 * w, 1.25), (1.45 + .08 * w, 1.25)), bends=(-1, 1), sweat=1); [(oval(c, 690 + s_ * 128 + 9 * w, 604, 40, 24), fillc(c, 'FF6E8A', .55)) for s_ in (-1, 1)]
# ================ the pretty one ================
_spr = {}
def sprite11(kind, size=120):
    """A little moon, drawn once, for the hundreds of them."""
    if (kind, size) not in _spr:
        s, c = surface(size * 2, size * 2, True); m = size; g = cairo.RadialGradient(m, m, 0, m, m, m); g.add_color_stop_rgba(0, .80, .87, 1, .75); g.add_color_stop_rgba(.35, .72, .80, 1, .30); g.add_color_stop_rgba(1, .6, .7, 1, 0); c.set_source(g); c.paint()
        if kind == 'moon': disc(c, m, m, m * .34); c.set_source_rgba(.55, .62, .95, .20); c.fill(); c.save(); disc(c, m, m, m * .34); c.clip(); c.new_path(); c.arc(m, m, m * .36, math.pi / 2, 3 * math.pi / 2); c.save(); c.translate(m, m); c.scale(.38, 1); c.arc_negative(0, 0, m * .36, 3 * math.pi / 2, math.pi / 2); c.restore(); c.close_path(); c.set_source_rgb(1, 1, .98); c.fill(); c.restore()
        else: poly(c, [(m + math.cos(i * math.pi / 4) * m * (.62 if i % 2 == 0 else .10), m + math.sin(i * math.pi / 4) * m * (.62 if i % 2 == 0 else .10)) for i in range(8)]); c.set_source_rgba(1, 1, 1, .95); c.fill()
        s.flush(); _spr[(kind, size)] = s
    return _spr[(kind, size)]
def stamp11(c, kind, x, y, r, a=1.0):
    if a < .02 or r < .5: return
    s = sprite11(kind); k = r / 40.0; c.save(); c.translate(x, y); c.scale(k, k); c.set_source_surface(s, -120, -120); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(min(1, a)); c.restore()
def sparks11(c, cam, on, t, only=None, big=1.0):
    """A little moon in every crystal. on(x, y): how much of it is there."""
    S = room11('crystal').info['sparks']; R = random.Random(21)
    with In11(c, cam):
        for i, (x, y) in enumerate(S): a = on(x, y); q = R.uniform(7, 15) * big; tw_ = .82 + .18 * math.sin(t * 3.0 + i * 1.7); (stamp11(c, 'moon', x, y, q * (.6 + .4 * a), a * tw_) if a > .02 else None)
        for i in range(620):
            x, y = R.uniform(20, 2380), R.uniform(80, 1070); a = on(x, y); f = max(0, math.sin(t * R.uniform(1.2, 3.4) + i)); (stamp11(c, 'star', x, y, R.uniform(3, 8) * big, a * f * .8) if a * f > .05 else None)
def crylight11(ph, k, x=1200, y=780): return [mlamp11(x, y, max(ph, .02), .30, 1.3, 480)] + [lamp11(xx, yy, .40, (.62, .74, 1.0), .75 * k, 560) for xx, yy in ((420, 420), (900, 330), (1330, 380), (1800, 380), (2180, 520), (300, 900), (2000, 900))]
def crypair11(c, t, cam, ph, her={}, him={}, x=1200, s=330, dark=None, rim=0.0, hd_=0.0):
    with In11(c, cam): lit11(c, (x + 20, 1110 - s * 1.35, x + s * 1.2, 1200), lambda c: lucy11(c, x + s * .56, 1120, s * 1.04, t, **{'stick': .22, 'look': (-.3, -.4), **her}), dk11(ph) if dark is None else dark, None, 0, DKC, MOONL, rim, 4); lit11(c, (x - s * 1.3, 1110 - s * 1.35, x + s * .5, 1200), lambda c: him11(c, x - s * .42, 1118, s, ph, t, 1, None, **{'mood': 'calm', 'look': (.3, -.5), **him}), hd_, None, 0, DKC)
def c_pretty(c, t, u, d):
    k = ease(u / d); ph = ph11(t); cam = (1200, lerp(905, 880, k), lerp(1.75, 1.62, k)); show11(c, 'crystal', cam, [mlamp11(1080, 850, ph, .30, 1.4, 430)], amb=(.045, .045, .115)); sparks11(c, cam, lambda x, y: .45 * math.exp(-((x - 1080) ** 2 + (y - 800) ** 2) / 330 ** 2), t); crypair11(c, t, cam, ph, dict(mood='calm', talk=talk('l17', t), look=(-.5, 0), tilt=-.06 if t > A('l17', 8) else 0), dict(mood='worry', look=(.2, -.9) if t < A('l17', 8) else (.8, 0)), s=350)
def c_hold(c, t, u, d):
    """He holds up what is left of his head."""
    ph = ph11(t); k = ease((t - A('c5', 2) + .1) / .7); q = Z('c5', 9) + .25; show11(c, 'crystal', (1200, 560, 1.5), [mlamp11(1200, lerp(620, 540, k), ph, .34, 1.4, 420)], amb=(.040, .040, .105)); R = random.Random(4); n = int(clamp((t - q) / 1.0) * 9 + .4) if t > q else 0
    for i in range(9): x, y = ((330, 300), (1610, 250), (520, 150), (1480, 470), (250, 560), (1720, 610), (690, 330), (1270, 170), (1800, 130))[i]; stamp11(c, 'moon', x, y, 26, popt(t, q + .10 * i, .2) if i < n + 1 else 0)
    hb11(c, 960, lerp(600, 500, k), 190, t, ph, 1.4, mood='worry' if t < q else 'shock', look=(0, lerp(0, -1.0, k)) if t < q else (math.sin(t * 5) * .8, -.8), hands=((lerp(-1.0, -1.06, k), lerp(3.2, .62, k)), (lerp(1.0, 1.06, k), lerp(3.2, .62, k))), bends=(-1, 1), tilt=0)
def c_million(c, t, u, d):
    """And then the room answers."""
    k = ease(u / 1.5); ph = ph11(t); cam = (1200, lerp(800, 632, ease(u / d)), lerp(1.45, .885, ease(u / (d * .95)))); w = 2100 * out_cubic(clamp(u / 1.35)); on = lambda x, y: clamp((w - math.hypot(x - 1070, y - 800)) / 260); show11(c, 'crystal', cam, crylight11(ph, k), amb=mixt((.045, .045, .115), (.17, .18, .36), k)); sparks11(c, cam, on, t, big=1.25); crypair11(c, t, cam, ph, dict(mood='happy', look=(-.2, -.6)), dict(mood='shock', look=(.3, -1.0), hands=((-.27, -.06), (.27, -.06))), dark=.14)
CRYC = (('FFFFFF', 'CFE6FF', '8FB6F0'), ('FFF4FB', 'FFC8E6', 'E08ACB'), ('F4FFFF', 'B8F0F4', '6CC6DC'))
def bigcry11(c, x, y, L_, w, a, kind, l=1.0):
    """One big crystal, near. Returns the place in it where the moon sits."""
    ca, sa = math.cos(a), math.sin(a); P = lambda u, v: (x + ca * L_ * u - sa * w * v, y + sa * L_ * u + ca * w * v); hi, mid, lo = [mix((.05, .05, .15), rgb(q), l) for q in CRYC[kind]]
    poly(c, [P(0, -.42), P(.80, -.5), P(1.0, .02), P(.80, .5), P(0, .42)]); g = cairo.LinearGradient(*P(.4, -.5), *P(.4, .5)); g.add_color_stop_rgb(0, *hi); g.add_color_stop_rgb(.5, *mid); g.add_color_stop_rgb(1, *lo); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*mix((.05, .05, .15), rgb('4A4C8C'), l)); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    poly(c, [P(0, -.30), P(.80, -.34), P(1.0, .02), P(.80, -.02), P(0, -.02)]); c.set_source_rgba(1, 1, 1, .34 * l); c.fill(); line(c, [P(0, -.02), P(.80, -.02), P(1.0, .02)], 6, mix((.05, .05, .15), rgb('6A70B8'), l), .8); line(c, [P(.06, -.34), P(.70, -.40)], 9, (1, 1, 1), .8 * l); return P(.50, .10)
BIGC = ((250, -60, 760, 300, 1.45, 0), (640, -90, 620, 250, 1.70, 1), (1010, -80, 900, 340, 1.52, 2), (1420, -90, 650, 260, 1.40, 0), (1780, -60, 820, 320, 1.66, 1), (60, 1180, 560, 230, -1.15, 2), (520, 1190, 470, 200, -1.75, 0), (1500, 1190, 480, 210, -1.35, 1), (1890, 1180, 520, 230, -1.95, 2))
def c_moons(c, t, u, d):
    ph = max(.16, ph11(t)); vgrad(c, [(0, '1A1A4A'), (.6, '3A3A7E'), (1, '14143A')], 0, H); glow(c, 960, 620, 1000, (.70, .80, 1), .5); z = lerp(1.06, 1.0, ease(u / d))
    with Cam(c, z, 960, 540):
        for i, (x, y, L_, w, a, kd) in enumerate(BIGC): px, py = bigcry11(c, x, y, L_, w, a, kd); r = w * .27; q = popt(t, A('c5', 19) - .25 + .11 * i, .22, 1.8); (moonhead11(c, px, py, r * q, .30, .9, mood='happy' if (i + int(t * 1.3)) % 4 else 'calm', look=(.5 * math.sin(t + i), 0), tilt=.12 * math.sin(i * 2.1)) if q > .05 else None)
        R = random.Random(8); [stamp11(c, 'star', R.uniform(0, W), R.uniform(0, H), R.uniform(8, 20), max(0, math.sin(t * 3 + i)) * .8) for i in range(26)]
def flake11(c, x, y, r, rot, a=1.0, lw=.085, col=(1, 1, 1)):
    with At(c, x, y, r, rot):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a); c.set_line_width(lw)
        for i in range(6): an = i * math.pi / 3; ca, sa = math.cos(an), math.sin(an); c.move_to(0, 0); c.line_to(ca, sa); [(c.move_to(ca * q, sa * q), c.line_to(ca * q + .30 * math.cos(an + s_ * .85), sa * q + .30 * math.sin(an + s_ * .85))) for q in (.42, .68) for s_ in (-1, 1)]
        c.stroke()
def snowstop11(c, t, u, d, lit=0.0):
    """His bright picture of it: a snowstorm that somebody has stopped. Only the camera moves. lit: every flake turned on."""
    vgrad(c, [(0, '0E1A54'), (.55, '3C62B8'), (1, 'A8CCF6')], 0, H); k = u / d; R = random.Random(12); c.new_path(); c.move_to(-20, H + 20); [c.line_to(x, 905 - 34 * math.sin(x / 420 + .6) - 10 * math.sin(x / 130)) for x in range(-20, W + 40, 30)]; c.line_to(W + 20, H + 20); c.close_path(); fillc(c, 'F2F7FF')
    F_ = sorted([(R.uniform(.25, 1.7), R.uniform(-160, W + 260), R.uniform(-60, H * .92), R.uniform(0, 6)) for _ in range(150)])
    def fl(z0, z1): [flake11(c, x - 130 * (k - .5) * z, y + 26 * (k - .5) * z, 26 * z ** 1.5 + 6, ro, .55 + .4 * min(1, z), .10, mix((1, 1, 1), rgb('FFF3B8'), lit)) or (glow(c, x - 130 * (k - .5) * z, y + 26 * (k - .5) * z, 50 * z + 20, rgb('FFE9A8'), .5 * lit) if lit > .05 else None) for z, x, y, ro in F_ if z0 <= z < z1 and not (z >= .8 and 590 < x < 1330 and 380 < y < 900)]
    fl(0, 1.0); x0 = 960 - 60 * (k - .5); him11(c, x0 - 150, 930, 390, 1.0, t, 1, None, mood='happy', look=(.3, -.7), hands=((-.30, .0), (.30, .0)), glow_=.7); lucy11(c, x0 + 170, 934, 405, t, mood='happy', look=(-.2, -.7), hands=((-.30, .0), (.30, .0)), stick=None); fl(1.0, 9)
def c_snow(c, t, u, d): snowstop11(c, t, u, d)
def c_out(c, t, u, d):
    """The last of it goes, and with it a million little moons."""
    ph = ph11(t); v = t - T_DARK; cam = (1200, 640, .90); k = clamp(ph / .10); w = lerp(1500, 0, clamp((v + .10) / .26)); on = lambda x, y: (clamp((w - math.hypot(x - 1070, y - 800)) / 160) if v > -.10 else 1.0) * lerp(.30, 1.0, k); a = 0 if v > .12 else k
    if v < .20: show11(c, 'crystal', cam, crylight11(ph, a), amb=mixt((.012, .012, .035), (.15, .16, .33), a)); sparks11(c, cam, on, t, big=1.25); crypair11(c, t, cam, ph, dict(mood='happy', look=(-.2, -.5)), dict(mood='happy' if v < -.5 else 'shock', look=(.6, 0)), dark=lerp(.93, .20, a), hd_=lerp(.93, 0, a))
    else: c.set_source_rgb(*DARKB); c.paint()
    if v > .20: X, Y = at11(cam, 1200 - 330 * .42, 1118 - 330 * .80); r = lerp(60, 72, ease((v - .2) / 1.4)); eyes11(c, X, Y, r, t, mood='wide' if v > .75 else 'calm', look=(0, 0) if v < .75 else (.9 * math.sin((v - .75) * 5), 0), blink=1.0 if .42 < v < .54 or .62 < v < .74 else 0)
# ================ dark ================
def c_flakes(c, t, u, d):
    """He makes the end of the sentence up."""
    dusk11(c, t); k = ease(u / .5); duo11(c, t, xh=lerp(640, 700, k), xl=1200, y=500, r=195, him=dict(mood='worry', talk=talk('c7', t) * .8, look=(.9, 0), tilt=.10 * k, sweat=1, hands=((-1.0, 3.2), (1.05, .62)), bends=(1, 1)), her=dict(mood='happy', look=(-.4, -.5), tilt=-.05), dark=.70, rim=RIMB, ra=.30 * k, order=1)
def c_last(c, t, u, d): c.set_source_rgb(*DARKB); c.paint(); k = ease(u / d); eyes11(c, 960, 500, lerp(150, 84, k), t, mood='wide' if u < 1.0 else 'worry', look=(0, .3), blink=bl(t, .3))
def c_q(c, t, u, d): dusk11(c, t); lit11(c, (100, 0, 1820, 1080), lambda c: lb11(c, 1040, 500, 300, t, mood='happy', talk=talk('l18', t), look=(-.6, 0), tilt=-.05 + .02 * math.sin(t * 5)), .45, None, 0, DARKB, PINK, .50, 6); eyes11(c, 250, 600, 120, t, mood='wide', look=(1.0, -.1), sweat=1)
def c_hand(c, t, u, d):
    """His mitten in front of his eyes. One sees it only because it covers them."""
    dusk11(c, t); q = A('c9', 5) - .1; w = math.sin(t * 5.2); fx = 960; look = (.9 * w, 0) if t < q else (1.0, 0) if (t - q) < .8 else (.2, 0); eyes11(c, fx, 520, 230, t, mood='wide' if t < q else 'worry', look=look, blink=bl(t, .9))
    if t < q + .25: a = 1 - ease((t - q) / .25); x = fx + 250 * w; c.push_group(); mitt11(c, x, 590, 205, .10 * w, col=(.050, .046, .115), sl=(.050, .046, .115)); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgb(.050, .046, .115); c.paint(); g = c.pop_group(); [(c.save(), c.translate(3.5 * math.cos(i * math.pi / 4), 3.5 * math.sin(i * math.pi / 4)), c.set_source_rgba(*RIMB, .40 * a), c.mask(g), c.restore()) for i in range(8)]; c.set_source(g); c.paint_with_alpha(a)
def c_happy(c, t, u, d):
    dusk11(c, t); lit11(c, (300, 0, 1700, 1080), lambda c: lb11(c, 1000 + 14 * math.sin(t * 3.4), 480, 215, t, mood='happy', look=(.1, -.4), tilt=.09 * math.sin(t * 3.4)), .48, None, 0, DARKB, PINK, .72, 6)
    for i in range(3): v = (u * .75 + i / 3) % 1; x, y = 1290 + 300 * v, 420 - 170 * v + 30 * math.sin(v * 9); a = math.sin(math.pi * v); oval(c, x, y, 24, 17, -.4); fillc(c, 'FF9CC4', a); line(c, [(x + 21, y - 8), (x + 21, y - 92)], 9, rgb('FF9CC4'), a); line(c, [(x + 21, y - 92), (x + 58, y - 74)], 11, rgb('FF9CC4'), a)
def c_ever(c, t, u, d):
    """He says it again, and she writes something down."""
    dusk11(c, t); q = A('c9', 17) - .1; sp = q < t < S1('c9'); duo11(c, t, 620, 1270, 450, 185, dict(mood='worry' if t < q else 'grin', look=(.7, 0) if t < q else (.2, 0), sweat=1, blink=bl(t, .2), hands=((-1.75, .75), (1.0, 3.2)) if t > q else None, bends=(-1, -1) if t > q else (1, -1)), dict(mood='calm' if u < 1.6 else 'flat', look=(-.4, .5), tilt=.05, hands=((-1.1, 2.25), (.75, 1.85))), .56, RIMB, .34)
    n = min(8, int(max(0, t - q - .5) / .16)); lit11(c, (900, 640, 1400, 1000), lambda c: notes11(c, 1100, 850, 135, n, -.05), .30, None, 0, DARKB); w = 12 * abs(math.sin(t * 22)); line(c, [(1410, 790 - w), (1340, 838 - w)], 13, mix(PAPER, DARKB, .3)) if t > q + .4 else None; fade_out(c, u, d, .35)
SHOTS_C = [(CS[3], n3_card), (s_('c1') - .10, c_first), (A('c1', 11) - .12, c_lead), (s_('l15') - .12, c_low), (s_('l16') - .14, c_step), (s_('c2') - .12, c_clicks), (A('c2', 9) - .12, c_nervous),
           (s_('c3') - .12, c_food), (A('c3', 13) - .06, c_popcorn), (A('c3', 15) - .06, c_bacon), (A('c3', 17) - .06, c_straws), (A('c3', 21) - .12, c_rock), (s_('c4') - .12, c_milk), (A('c4', 15) - .12, c_wasnt),
           (s_('l17') - .14, c_pretty), (s_('c5') - .12, c_hold), (A('c5', 10) - .72, c_million), (A('c5', 18) - .12, c_moons), (s_('c6') - .12, c_snow), (A('c6', 13) - .10, c_out), (s_('c7') - .30, c_flakes), (s_('c8') - .12, c_last), (s_('l18') - .12, c_q), (s_('c9') - .12, c_hand), (A('c9', 9) - .12, c_happy), (A('c9', 14) - .12, c_ever)]
NOHUD = ('n3_card',)
