"""Long 11, shots of night two: something is breathing, the lantern runs dry, and there is a little less of him every hour."""
from L11_a import *
CO11, DKC = (.085, .090, .22), (.05, .05, .15)      # the colour of the dark when only his head is on
def dk11(ph): return lerp(.62, .20, clamp(ph) ** .5)      # how much the dark has of her when his head is the only light
# ---------------- air one can see ----------------
def leaf11(c, x, y, r, a, col='E8A04A'):
    with At(c, x, y, r, a): sv(c, 'M-1 0 C-.6 -.62 .3 -.62 1 0 C.3 .62 -.6 .62 -1 0 Z'); fill_stroke(c, rgb(col), .20); line(c, [(-.8, 0), (.7, 0)], .12, INK, .5)
def leaves11(c, t, way, cx, cy, n=26, r0=40, r1=1100, speed=.5, size=20, a0=0.0, a1=2 * math.pi, seed=4):
    """Leaves that are drawn into a hole (way 1) or blown out of it (way -1)."""
    R = random.Random(seed); C_ = ('E8A04A', 'D9704A', 'C8B04A', '8AA84A')
    for i in range(n):
        an = R.uniform(a0, a1); v = (t * speed * R.uniform(.7, 1.25) + R.random()) % 1; q = 1 - v if way > 0 else v; ra = lerp(r0, r1, q ** 1.4); sw = .5 * math.sin(q * 5 + i); x, y = cx + math.cos(an + sw * .3) * ra * 1.15, cy + math.sin(an + sw * .3) * ra * .8; s = size * lerp(.35, 1.3, q); a = min(1, q * 5, (1 - q) * 6)
        if a > .05: c.push_group(); leaf11(c, x, y, s, t * 6 * (1 if i % 2 else -1) + i, C_[i % 4]); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def suck11(c, t, cx, cy, way=1, n=40, a=.55, r0=170, r1=1150, seed=3, col=AIR, speed=.55):
    """Air that runs into the middle (way 1) or comes out of it."""
    R = random.Random(seed)
    for i in range(n):
        an = R.uniform(0, 2 * math.pi); v = (t * speed * R.uniform(.7, 1.3) + R.random()) % 1; q = 1 - v if way > 0 else v; ra = lerp(r0, r1, q ** 1.5); L_ = lerp(16, 250, q); P = [(cx + math.cos(an + .05 * k) * (ra + L_ * k / 4) * 1.25, cy + math.sin(an + .05 * k) * (ra + L_ * k / 4) * .85) for k in range(5)]; line(c, P, lerp(2, 9, q), col, a * math.sin(math.pi * clamp(q * 1.05)))
def windword11(c, s, x, y, size, t, u, col=PAPER, grow=.05, rise=0.0, gap=.86, amp=16, rate=.07, stroke=14):
    """HEEEEE: a word that is blown through the picture, letter by letter."""
    for i, q in enumerate(s):
        k = clamp((u - rate * i) / .16); sz = size * (1 + grow * i); w = tw(q, sz) * gap
        if k > .02: text(c, q, x + w / 2 + 30 * (1 - k), y - rise * i + amp * math.sin(t * 7 - i * .9), sz * (.6 + .4 * out_back(k, 1.6)), col, stroke=stroke * (1 + grow * i))
        x += w
def cloud11(c, x, y, s, col='5A6484'):
    for lw, cl in ((s * .10, INK), (0, rgb(col))): [(disc(c, x + dx * s, y + dy * s, r * s + lw), fillc(c, cl)) for dx, dy, r in ((-.62, .10, .34), (-.22, -.14, .46), (.30, -.06, .42), (.70, .12, .30), (0, .18, .40))]
def bolt11(c, x, y, s, a=1.0): poly(c, [(x, y), (x - .28 * s, y + .62 * s), (x - .02 * s, y + .60 * s), (x - .22 * s, y + 1.25 * s), (x + .36 * s, y + .44 * s), (x + .08 * s, y + .46 * s), (x + .30 * s, y)]); c.set_source_rgba(*SUN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(s * .09); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def arrow11(c, x, y, L_, rot, w, col=AIR, a=1.0):
    """A fat arrow. (x, y): its tip."""
    with At(c, x, y, 1, rot):
        for lw, cl in ((w * .5, INK), (0, col)): poly(c, [(0, 0), (-w * 1.5, -w * 1.7), (-w * .55, -w * 1.7), (-w * .55, -L_), (w * .55, -L_), (w * .55, -w * 1.7), (w * 1.5, -w * 1.7)]); c.set_source_rgba(*cl, a); (c.fill_preserve(), c.set_line_width(lw), c.set_line_join(cairo.LINE_JOIN_ROUND), c.stroke()) if lw else c.fill()
# ---------------- the two of them, near ----------------
def pairb11(c, t, him={}, her={}, xh=700, xl=1290, y=500, r=185, cam=(1000, 610, 1.7), ph=None, lan=0.0, amb=CO11, order=0, room='ledge', dark=None, sw=0.0):
    """Both of them from the waist up in front of their cave, in the light of his head."""
    ph = ph11(t) if ph is None else ph; hx, hy = cam[0] + (xh - 960) / cam[2], cam[1] + (y - 540) / cam[2]; L_ = [mlamp11(hx, hy, ph, .34, 1.1, 620)] if ph > .02 else []; L_ += [lan11(cam[0], cam[1] + 200, t, .34, 1.0 * lan, 700)] if lan > .02 else []; show11(c, room, cam, L_, amb=amb); dk = dark if dark is not None else dk11(ph) if lan < .3 else .08
    a = lambda: hb11(c, xh, y, r, t, ph, 1.0, **him); b = lambda: lit11(c, (xl - r * 2.9, y - r * 2.6, xl + r * 2.9, H), lambda c: lb11(c, xl, y + r * .05, r * .98, t, sway=sw, **her), dk, None, 0, DKC)
    (b(), a()) if order == 0 else (a(), b())
def her11(c, t, x=960, y=470, r=215, cam=(1300, 600, 1.8), ph=None, side=-1, dark=None, amb=CO11, room='ledge', **k):
    """Only her, his light on one side."""
    ph = ph11(t) if ph is None else ph; show11(c, room, cam, [mlamp11(cam[0] + side * 520, cam[1] + 60, ph, .34, 1.2, 700)] if ph > .02 else [], amb=amb); dk = dk11(ph) if dark is None else dark; glow(c, x + side * 900, y + 200, 900, MOONL, .20 * ph ** .5); lit11(c, (x - r * 3.2, 0, x + r * 3.2, H), lambda c: lb11(c, x, y, r, t, **k), dk, None, 0, DKC)
def poolwater11(c, cam, yw, t, a=.88, col=('4A7AB0', '1C3A70')):
    """The pool next to their ledge, risen to yw."""
    c.save(); P = [at11(cam, *q) for q in ((1424, 640), (1430, 818), (1500, 862), (1560, 942), (1680, 968), (2300, 980), (2300, 640))]; poly(c, P); c.clip(); water11(c, cam, yw, t, 1400, 2400, col, a, 7, foam=.10, bottom=1200, v=1.1); c.restore()
# ================ something is breathing ================
def n2_card(c, t, u, d): card11(c, u, t, 2)
def b_breath(c, t, u, d):
    cam = (lerp(1180, 1290, u / d), 570, 1.55); show11(c, 'ledge', cam, [lan11(930, 720, t, .34, .95, 560)], amb=(.055, .05, .13)); air11(c, t, 1, .5, 150, 960, 24, speed=1250); q = A('b1', 1) - .1
    hb11(c, 620, 540, 215, t, 1.0, .7, mood='tired' if t < q - .15 else 'shock', look=(1.0 if t > q - .15 else .2, 0), blink=1.0 if t < q - .35 else 0, tilt=.05 if t > q else -.04); leaves11(c, t, 1, 2050, 560, 12, 60, 2300, .42, 24, 2.7, 3.6)
def b_big(c, t, u, d):
    k = ease(u / d); z = 1.0 + .16 * k; cam = (960, 540, z); show11(c, 'throat', cam, [lan11(540, 830, t, .26, 1.25, 520), lamp11(960, 1040, .20, LAN, .45, 900)], amb=(.050, .042, .105)); suck11(c, t, 960, 540, 1, 44, .55); leaves11(c, t, 1, 960, 540, 22, 60, 1000, .40, 20)
    y0 = 915; backlan(c, 552, y0 - 66, 60, t); him11(c, 490, y0, 262, 1.0, t, 1, 1.0, mood='shock', look=(1.0, -.6), hands=((-.30, .04 + .02 * math.sin(t * 9)), (.20, .10)), lean=.10)
    if t > A('b2', 9) - .3: q = clamp((t - A('b2', 9) + .3) / .5); wash(c, (.02, .01, .05), .22 * q)
def b_cave(c, t, u, d):
    k = ease((t - S0('l9') + .25) / .22); her11(c, t, 900, 470, 220, ph=1.0, dark=.10, amb=(.12, .09, .20), side=-1, mood='calm' if t < S0('l9') + .5 else 'happy', talk=talk('l9', t), look=(-.45, 0), tilt=-.05, sway=1.6, hands=((-1.1, 3.2), (lerp(.55, 1.62, k), lerp(.98, 1.05, k))), bends=(1, 1)); x, y = 900 + 220 * lerp(.55, 1.62, k), 470 + 220 * lerp(.98, 1.05, k) + 34; rr(c, x - 62, y - 108, 124, 104, 18); fill_stroke(c, rgb('E8485A'), 11); [line(c, [(x - 24 + 44 * j + 9 * math.sin(yy / 24 + t * 4 + j), y - 122 - yy) for yy in range(0, 90, 15)], 8, (1, 1, 1), .4) for j in range(2)]; air11(c, t, 1, .34, 120, 930, 14, speed=1250)
def _duo_map(t): return dict(him=(1935, 762, 66), her=(2001, 762, 66))
def b_in(c, t, u, d):
    k = ease(u / d); cam = (lerp(1395, 1420, k), 650, lerp(.80, .84, k)); X, Y = at11(cam, *MAPAT['roofhole']); q = popt(t, A('b3', 6) - .1); map11(c, t, cam, .47, 'good', breath=1.1 * ease((t - A('b3', 0)) / 2.6), flow=1.2, **_duo_map(t)); glow(c, 640, 20, 420, SUN, .7); disc(c, 640, 14, 96 + 3 * math.sin(t * 3)); fill_stroke(c, SUN, 11); [line(c, [(640 + math.cos(a) * 124, 14 + math.sin(a) * 124), (640 + math.cos(a) * 158, 14 + math.sin(a) * 158)], 11, SUN) for a in (i * math.pi / 5 + t * .3 for i in range(10))]
    if q > .02: yy = Y - 24 + 14 * math.sin(t * 7); arrow11(c, X, yy, 175, 0, 34, AIR); label11(c, 'IN', X + 190, 150, 92, q, INK, AIR, .04, rim=False)
    fact_tag(c, t, A('b3', 2), S0('b3') + 99, 'National Park Service', y=915)
def b_out(c, t, u, d):
    k = ease(u / d); cam = (lerp(1420, 1395, k), 650, lerp(.84, .80, k)); X, Y = at11(cam, *MAPAT['roofhole']); q = popt(t, A('b3', 14) - .1); map11(c, t, cam, .47, 'storm', breath=lerp(1.1, -1.3, ease(u / 1.9)), flow=-1.2, rain=0, **_duo_map(t)); xx = lerp(-200, 430, ease(u / 1.4)); cloud11(c, xx, 190, 230, '4A5474'); cloud11(c, xx - 330, 120, 190, '5C6888'); (bolt11(c, xx + 40, 262, 120) if (t * 1.9) % 1 < .22 and u > .5 else None)
    if q > .02: yy = Y - 205 - 14 * math.sin(t * 7); arrow11(c, X, yy, 175, math.pi, 34, AIR); label11(c, 'OUT', X + 215, 150, 92, q, INK, AIR, -.04, rim=False)
    fact_tag(c, t, u * 0 + S0('b3') - 5, S0('b3') + 99, 'National Park Service', y=915)
def b_high(c, t, u, d):
    cam = (1500, 790, lerp(1.10, 1.16, u / d)); out11(c, t, 'dawn', cam, sign=False, front=lambda c: leaves11(c, t, 1, 1655, 870, 24, 30, 1050, .75, 20, math.pi * .98, math.pi * 2.02)); windword11(c, 'HEEEEEE', 250, 300, 120, t, t - T_IN, AIR, -.055, 16, .84, 9, .05, 13); label11(c, 'IN', 330, 480, 80, popt(t, A('b3', 17) - .02), INK, AIR, -.03, rim=False)
def b_low(c, t, u, d):
    cam = (1500, 790, lerp(1.16, 1.10, u / d)); out11(c, t, 'rain', cam, rain=.6, sign=False, front=lambda c: leaves11(c, t, -1, 1655, 870, 24, 30, 1250, .5, 22, math.pi * .98, math.pi * 2.02)); windword11(c, 'HOOOOO', 210, 300, 190, t, t - T_OUT, AIR, .045, -6, .80, 20, .10, 19); label11(c, 'OUT', 350, 560, 80, popt(t, A('b3', 20) + .15), INK, AIR, .03, rim=False)
# ================ the lantern, and what a moon is ================
def b_lantern(c, t, u, d):
    k = 1 - .60 * ramp(t, S0('b4') + .1, T_LANT - .35); st = 1.0 if t < T_LANT - .60 else (.22, .75, .45, .12)[int(t * 17) % 4]; lan = 0.0 if t > T_LANT else k * st; out = t > T_LANT
    def smoke(c, q):
        if q and out: v = t - T_LANT; line(c, [(850 + 10 * math.sin(yy / 26 + t * 3), 730 - yy) for yy in range(0, int(120 * min(1, v / .7)) + 1, 10)], 7, (.8, .85, 1), .55 * (1 - clamp((v - .6) / .9)))
    ledgepair11(c, t, (870, 660, lerp(1.45, 1.60, ease(u / d))), ph11(t), lan, dict(mood='calm', look=(-.5, 0)), dict(mood='shock' if out else 'worry', look=(.85, .5)), amb=mixt(CO11, WARMA, lan), extra=smoke, lampk=1.0)
def mixt(a, b, k): return tuple(lerp(p, q, clamp(k)) for p, q in zip(a, b))
def b_fine(c, t, u, d):
    q = A('b4', 8) - .1; k = ease((t - q) / .2); show11(c, 'ledge', (940, 600, 1.6), [mlamp11(940, 560, 1.0, .34, 1.2, 760)], amb=CO11); hb11(c, 960, 510, 215, t, 1.0, 1.5, mood='worry' if t < q - .2 else 'grin', look=(0, 0), hands=((lerp(-1.0, -1.52, k), lerp(3.2, -.10, k)), (lerp(1.0, 1.52, k), lerp(3.2, -.10, k))), bends=(1, -1), tilt=.05 * math.sin(t * 5) * k); [line(c, [(960 + 330 * math.cos(a), 480 + 330 * math.sin(a)), (960 + 400 * math.cos(a), 480 + 400 * math.sin(a))], 13, MOONL, .8 * k) for a in (math.pi + math.pi * i / 6 for i in range(7))]
def b_moon(c, t, u, d):
    T_ = A('b5', 16) + .05; dk = clamp((t - T_) / .28); v = t - T_ - .26; c.save(); (c.translate(16 * math.exp(-v * 8) * math.sin(v * 80), 11 * math.exp(-v * 8) * math.cos(v * 66)) if v > 0 else None); moonfact11(c, t, u, dk); ph = lerp(1.0, .82, ease(v / 1.2)) if v > 0 else 1.0; moonhead11(c, 1180, 470, 185, ph, 1.0, mood='happy' if v < 0 else 'shock' if v < .8 else 'worry', look=(-.7, 0)); c.restore(); fact_tag(c, t, S0('b5') + .35, T_ + .6, 'NASA', y=915)
def b_less(c, t, u, d):
    show11(c, 'ledge', (1000, 560, 1.15), [], amb=(.075, .075, .19)); n = 5; T0 = S0('b5') + A('b5', 22) - S0('b5') - .05
    for i in range(n):
        k = popt(t, T0 + .34 * i, .22, 2.0); x = 270 + 345 * i; ph = lerp(.97, .52, i / (n - 1))
        if k > .02:
            with Cam(c, k, x, 480): moonhead11(c, x, 480, 128, ph if i else 1.0, 1.0, mood=('happy', 'calm', 'calm', 'worry', 'worry')[i], look=(.3, 0) if i < 4 else (0, .3)); text(c, ('1', '3', '5', '6', '7')[i] + ' PM', x, 735, 66, mix(rgb('6A74A8'), SUN, ph), stroke=11)
# ================ the pool ================
def b_ask(c, t, u, d): her11(c, t, 960, 480, 225, cam=(1080, 600, 1.8), mood='calm' if t > S1('l10') else 'happy', talk=talk('l10', t), look=(-.5, 0), tilt=-.09)
def wavy11(c, draw, box, t, amp=9.0, band=16):
    """What one sees in water that is not quite still."""
    x0, y0, x1, y1 = box; c.push_group(); draw(c); g = c.pop_group()
    for y in range(int(y0), int(y1), band): c.save(); c.rectangle(x0 - 40, y, x1 - x0 + 80, band + .6); c.clip(); c.translate(amp * math.sin(y / 52 + t * 3.1) + amp * .4 * math.sin(y / 23 - t * 4.3), 0); c.set_source(g); c.paint(); c.restore()
def b_pool(c, t, u, d):
    """Straight down into the pool: his own face, about half of it."""
    show11(c, 'ledge', (700, 960, 2.3), [mlamp11(700, 900, .6, .30, 1.0, 500)], amb=(.10, .10, .24)); ph = ph11(t); q = A('b6', 7) - .30; v = t - q; c.save(); oval(c, 960, 520, 800, 455); c.set_source_rgb(*rgb('1A1430')); c.set_line_width(46); c.stroke(); oval(c, 960, 520, 800, 455); c.clip(); g = cairo.RadialGradient(960, 520, 40, 960, 520, 820); g.add_color_stop_rgb(0, .10, .20, .42); g.add_color_stop_rgb(1, .035, .060, .16); c.set_source(g); c.paint(); a = 4.5 + (13 * math.exp(-v * 2.2) if v > 0 else 0); glow(c, 960, 520, 700, rgb('C9D6FF'), .34)
    wavy11(c, lambda c: moonhead11(c, 960, 520, 265, ph, 0, mood='worry' if t > q + .4 else 'calm', look=(0, .1), blink=bl(t, .6)), (520, 60, 1500, 980), t, a, 5)
    for k in range(4):
        w = v - .16 * k
        if 0 < w < 1.9: oval(c, 960, 640, 30 + 460 * w, 16 + 260 * w); c.set_source_rgba(.75, .88, 1, .65 * (1 - w / 1.9)); c.set_line_width(10 * (1 - w / 2.2)); c.stroke()
    [line(c, [(300 + 90 * i, 250 + 30 * math.sin(i * 2.1)), (300 + 90 * i + 60, 252 + 30 * math.sin(i * 2.1))], 6, (.7, .85, 1), .20) for i in range(14)]; c.restore()
    if -.35 < v < 0: drop11(c, 960, lerp(-60, 620, (v + .35) / .35), 24)
def b_never(c, t, u, d):
    q = A('b6', 13) - .05; pairb11(c, t, dict(mood='worry' if t < q - .25 else 'grin', look=(.8, 0) if t < q else (.5, 0), sweat=1, hands=((-1.62, .36), (1.0, 3.2)) if t > q - .1 else None, bends=(-1, -1) if t > q - .1 else (1, -1)), dict(mood='calm', look=(-.6, 0), tilt=.05), xh=720, xl=1310, y=510, r=200); label11(c, 'NEVER BETTER!', 640, 170, 76, popt(t, q, .18, 2.0), INK, SUN, -.04, rim=False)
def fish11(c, x, y, s, t, face=1, mood=0.0):
    """A cave fish: pale, no eyes, quite content."""
    w = math.sin(t * 6.5)
    with At(c, x, y, s, .05 * math.sin(t * 2), face):
        sv(c, f'M-.62 0 C-.86 {-.10 + .10 * w} -1.10 {-.36 + .20 * w} -1.24 {-.30 + .24 * w} C-1.10 {-.08 + .2 * w} -1.10 {.10 + .2 * w} -1.24 {.32 + .24 * w} C-1.08 {.36 + .20 * w} -.86 {.12 + .10 * w} -.62 0 Z'); fill_stroke(c, rgb('F6C6CC'), .055); sv(c, f'M-.10 -.34 C-.06 -.62 .22 -.66 .36 -.58 C.26 -.50 .24 -.40 .26 -.32 Z'); fill_stroke(c, rgb('F6C6CC'), .055)
        sv(c, 'M-.72 .02 C-.50 -.34 -.05 -.44 .38 -.38 C.76 -.32 .98 -.14 1.0 .04 C.98 .24 .70 .40 .34 .41 C-.08 .42 -.50 .32 -.72 .02 Z'); fill_stroke(c, rgb('FFE4E2'), .06); oval(c, .30, -.18, .42, .11, .06); fillc(c, (1, 1, 1), .7); c.new_path(); c.arc(.42, .02, .26, math.pi * .62, math.pi * 1.38); c.set_source_rgba(*rgb('E08A98'), .9); c.set_line_width(.05); c.stroke()
        sv(c, f'M.10 .10 C-.10 {.18 + .10 * w} -.20 {.36 + .12 * w} -.14 {.46 + .10 * w} C.04 {.42 + .08 * w} .18 .30 .22 .16 Z'); fill_stroke(c, rgb('F6C6CC'), .05); c.new_path(); c.arc(.80, .06, .13, math.pi * .12, math.pi * .72); c.set_source_rgb(*INK); c.set_line_width(.055); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); disc(c, .66, .12, .07); fillc(c, 'F2847C', .6)
def under11(c, t, ys, ph, x=1300):
    """The pool cut open: above its surface the cave, below it blue. ys: the surface."""
    show11(c, 'ledge', (1500, 700 + (540 - ys) / 1.5, 1.5), [mlamp11(1500 + (x - 960) / 1.5, 640, ph, .34, 1.0, 520)], amb=CO11); g = cairo.LinearGradient(0, ys, 0, H); g.add_color_stop_rgb(0, .16, .34, .58); g.add_color_stop_rgb(.4, .08, .20, .42); g.add_color_stop_rgb(1, .03, .07, .20); P = [(xx, ys + 5 * math.sin(xx / 60 + t * 2.2)) for xx in range(-20, W + 40, 24)]; c.new_path(); c.move_to(-20, H + 20); [c.line_to(*q) for q in P]; c.line_to(W + 20, H + 20); c.close_path(); c.set_source(g); c.fill(); glow(c, x, ys + 40, 620, MOONL, .30 * ph ** .5); line(c, P, 8, (.78, .92, 1.0), .9)
    for bx, w, h in ((120, 420, 210), (560, 260, 110), (1480, 360, 160), (1850, 300, 260)): c.new_path(); c.move_to(bx - w / 2, H + 10); c.curve_to(bx - w * .46, H - h * 1.0, bx + w * .30, H - h * 1.2, bx + w / 2, H + 10); c.close_path(); fill_stroke(c, rgb('1C2C54'), 9)
def b_fish(c, t, u, d):
    k = ease(u / d); ph = ph11(t); ys = 430; q = A('b7', 11) - .1; under11(c, t, ys, ph, 1330); x = lerp(300, 880, k) + 40 * math.sin(t); c.save(); c.rectangle(0, 0, W, ys + 2); c.clip(); hb11(c, 1330, 215, 150, t, ph, .9, mood='calm' if t < A('b7', 5) else 'shock' if t < q else 'sad', look=(-.7, .9), tilt=-.16); c.restore(); c.new_path(); c.move_to(1070, 455); c.curve_to(1100, 372, 1240, 360, 1400, 366); c.curve_to(1600, 372, 1800, 350, W + 30, 356); c.line_to(W + 30, H + 20); c.line_to(1680, H + 20); c.curve_to(1560, 900, 1500, 760, 1380, 690); c.curve_to(1260, 620, 1090, 560, 1070, 455); c.close_path(); g = cairo.LinearGradient(0, 360, 0, 900); g.add_color_stop_rgb(0, *rgb('5E5470')); g.add_color_stop_rgb(.25, *rgb('2E3C68')); g.add_color_stop_rgb(1, *rgb('14224A')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); fish11(c, x, 740 + 26 * math.sin(t * 1.6), 190, t, 1); [(disc(c, x + 190 + 12 * math.sin(t * 3 + i), 700 - ((t * 110 + i * 90) % 250), 7 + 3 * (i % 2)), c.set_source_rgba(.8, .93, 1, .7), c.set_line_width(4), c.stroke()) for i in range(3)]
    fact_tag(c, t, A('b7', 5) + .1, S0('b7') + 99, 'National Park Service', y=905)
def b_why(c, t, u, d):
    """The fish swims round everything. He is the one with the bump."""
    ph = ph11(t); cm = (1210, 742, 1.5); q = A('l11', 7) - .12; show11(c, 'ledge', cm, [mlamp11(1010, 560, ph, .34, 1.1, 620)], amb=CO11)
    with In11(c, cm): lit11(c, (1250, 400, 1720, 900), lambda c: lsit11(c, 1440, 822, 300, t, mood='smug' if t > A('l11', 1) else 'calm', talk=talk('l11', t), look=(-.6, 0), tilt=-.05), dk11(ph), None, 0, DKC); r = hsit11(c, 1000, 832, 300, t, ph, 1.0 if t < q else .0, mood='sad' if t < A('l11', 1) else 'shock' if t < q + .1 else 'tired', look=(.7, 0) if t < q else (-.2, -.8)); hd = r['head']
    X, Y = at11(cm, hd[0] + 36, hd[1] - 72); k = popt(t, q, .18, 2.6); (disc(c, X, Y, 24 * k), fillc(c, 'FF7A6E', .95), [line(c, [(X + math.cos(a) * 36, Y + math.sin(a) * 36), (X + math.cos(a) * 62, Y + math.sin(a) * 62)], 10, SUN) for a in (-2.3, -1.6, -.9, -.2)]) if k > .02 else None
    g = cairo.LinearGradient(0, 700, 0, H); g.add_color_stop_rgb(0, .15, .33, .57); g.add_color_stop_rgb(1, .05, .12, .30); P = [(x, 700 + 5 * math.sin(x / 60 + t * 2.2)) for x in range(-20, W + 40, 24)]; c.new_path(); c.move_to(-20, H + 20); [c.line_to(*p) for p in P]; c.line_to(W + 20, H + 20); c.close_path(); c.set_source(g); c.fill(); line(c, P, 8, (.78, .92, 1.0), .9); v = u / d; fx = lerp(180, 1500, v); st = 960; c.new_path(); c.move_to(st - 130, H + 10); c.curve_to(st - 90, 960, st - 60, 850, st, 838); c.curve_to(st + 60, 850, st + 90, 960, st + 130, H + 10); c.close_path(); fill_stroke(c, rgb('24386A'), 9); fish11(c, fx, 852 - 74 * math.exp(-((fx - st) / 230) ** 2), 118, t, 1)
# ================ what is it like today ================
def b_today(c, t, u, d): ledgepair11(c, t, (890, 655, lerp(1.50, 1.58, u / d)), ph11(t), 0.0, dict(mood='happy' if t > A('l12', 1) - .1 else 'calm', talk=talk('l12', t), look=(-.7, 0), tilt=-.06), dict(mood='calm', look=(.7, 0), blink=bl(t, .5)), amb=CO11)
def b_home(c, t, u, d): home11(c, t, u, ease((t - A('b8', 11) + .05) / .14))
def b_goon(c, t, u, d): her11(c, t, 960, 500, 235, cam=(1080, 600, 1.8), dark=.18, mood='happy', talk=talk('l13', t), look=(-.2, -.2), tilt=.08, hands=((-.62, 1.02), (.62, 1.02)), bends=(-1, 1)); glow(c, 960, 300, 900, SUN, .16)
def b_stops(c, t, u, d):
    k = 1 - ease((t - T_STOPWH) / .35); s_ = t > T_STOPWH + .15; T_ = min(t, T_STOPWH + .25); ledgepair11(c, t, (890, 640, lerp(1.30, 1.50, ease(u / d))), ph11(t), 0.0, dict(mood='flat' if s_ else 'calm', look=(.5, -.5) if s_ else (-.5, 0), tilt=.10 if s_ else 0, hands=((-1.34, 2.30), (2.0, .45)) if s_ else None, sway=0 if s_ else 1.4), dict(mood='shock' if s_ else 'calm', look=(-.6, -.4) if s_ and (t * .8) % 1 < .5 else (.6, -.3)), amb=CO11); air11(c, T_, 1, .46 * k, 150, 930, 18, speed=1250)
    if s_: R = random.Random(9); [(disc(c, R.uniform(60, 1860), R.uniform(130, 880) + 12 * (t - T_STOPWH), R.uniform(2, 5)), fillc(c, (.85, .93, 1), .40)) for _ in range(46)]
def b_low2(c, t, u, d):
    k = ease(u / d); z = 1.16 - .14 * k; out = t > T_LOWWH - .05; v = max(0, t - T_LOWWH); show11(c, 'throat', (960 + (6 * math.sin(t * 40) * math.exp(-v * 2) if out else 0), 540, z), [mlamp11(560, 880, .5, .26, 1.25, 560), lamp11(960, 1040, .20, MOONL, .30, 900)], amb=(.050, .050, .125)); (suck11(c, t, 960, 540, -1, 44, .6 * ease(v / .3), speed=.42), leaves11(c, t, -1, 960, 540, 16, 60, 1100, .34, 22) if v > .3 else None) if out else None
    ph = ph11(t); him11(c, 560, 1030, 250, ph, t, 1, None, mood='shock', look=(1.0, -.6), hands=((-.30, .04), (.12, -.24)) if out else ((-.15, .19), (.15, .19)), lean=-.14 if out else 0); lit11(c, (180, 700, 520, 1080), lambda c: lucy11(c, 370, 1034, 255, t, mood='flat', look=(.6, -.2), stick=.25, sway=2 if out else 0, lean=-.05 if out else 0), dk11(ph), None, 0, DKC); windword11(c, 'HOOOO', 950, 300, 190, t, t - T_LOWWH - .05, AIR, .05, -8, .80, 22, .11, 19) if out else None
def b_up(c, t, u, d):
    ph = ph11(t); k = ease(u / d); cam = (1130, 620, lerp(1.22, 1.30, k)); q = A('l14', 1) - .1; up = t > q; show11(c, 'ledge', cam, [mlamp11(760, 560, ph, .34, 1.2, 720)], amb=CO11); yw = lerp(945, 846, k)
    with In11(c, cam): him11(c, 760, 842, 400, ph, t, 1, None, mood='worry' if u < 1.6 else 'calm', look=(.8, 0)); lit11(c, (930, 330, 1600, 920), lambda c: lucy11(c, 1190, 842, 430, t, mood='flat' if not up else 'calm', talk=talk('l14', t), look=(-.4, 0) if not up else (.5, -.7), hands=((-.16, .18), (.22, -.24 if up else .10)), stick=None, facing=1), dk11(ph), None, 0, DKC); h = (1190 + .22 * 430, 842 - 430 * .56 - (.24 * 430 if up else -.10 * 430)); (stick11(c, h[0], h[1], 210, math.pi - .5, 9) if up else stick11(c, h[0], h[1], 285, -.12, 9))
    poolwater11(c, cam, yw, t); fade_out(c, u, d, .35)
SHOTS_B = [(CS[2], n2_card), (s_('b1') - .10, b_breath), (s_('b2') - .12, b_big), (s_('l9') - .16, b_cave), (s_('b3') - .14, b_in), (A('b3', 9) - .10, b_out), (A('b3', 17) - .14, b_high), (A('b3', 20) - .14, b_low), (s_('b4') - .12, b_lantern), (A('b4', 6) - .10, b_fine),
           (s_('b5') - .12, b_moon), (A('b5', 22) - .14, b_less), (s_('l10') - .12, b_ask), (s_('b6') - .12, b_pool), (A('b6', 10) - .12, b_never), (s_('b7') - .12, b_fish), (s_('l11') - .12, b_why), (s_('l12') - .14, b_today), (s_('b8') - .10, b_home), (s_('l13') - .10, b_goon), (s_('b9') - .12, b_stops), (A('b9', 5) - .16, b_low2), (s_('l14') - .14, b_up)]
NOHUD = ('n2_card',)
