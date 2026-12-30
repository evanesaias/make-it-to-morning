"""Long 11, shots of the cold open (night four, whispered) and of night one."""
from L11_set import *
LAN = (1.0, .80, .46); MOONL = (.76, .86, 1.0)
def lan11(x, y, t, z=.30, p=1.0, r=760): return lamp11(x, y, z, LAN, 1.1 * p * flick(t), r)
def mlamp11(x, y, ph, z=.30, p=1.0, r=820): return lamp11(x, y, z, MOONL, 1.05 * p * ph ** .7, r) if ph > .01 else lamp11(x, y, z, MOONL, 0, r)
WARMA, COOLA, DARKA = (.17, .12, .25), (.10, .10, .24), (.05, .045, .11)
def crawl11(c, x, y, s, t, ph=1.0, face=1, move=1.0, who='him', **k):
    """On hands and knees. (x, y): the ground under the middle."""
    p = t * 6 * move; a, b = math.sin(p), math.cos(p)
    with At(c, x, y, s, 0, face):
        if who == 'him':
            for i, q in ((1, -a), (0, a)): line(c, [(-.24, -.24), (-.20 + .06 * q, -.05), (-.40 + .06 * q, -.03)], .13, INK); rr(c, -.52 + .06 * q, -.10, .13, .10, .03); fill_stroke(c, EMBER, .022)
            line(c, [(-.24, -.27), (.16, -.31)], .26, INK); line(c, [(-.24, -.27), (.16, -.31)], .205, TEAL); rr(c, -.24, -.56, .28, .20, .05); fill_stroke(c, SUN, .026)
            for q in (-a, a): line(c, [(.18, -.28), (.24 + .06 * q, -.12), (.28 + .08 * q, -.03)], .105, INK); line(c, [(.18, -.28), (.24 + .06 * q, -.12), (.28 + .08 * q, -.04)], .060, TEAL); disc(c, .29 + .08 * q, -.035, .045); fill_stroke(c, EMBER, .022)
        else:
            for q in (-a, a): line(c, [(-.24, -.24), (-.20 + .06 * q, -.05), (-.40 + .06 * q, -.03)], .13, inkk()); line(c, [(-.24, -.24), (-.20 + .06 * q, -.05), (-.36 + .06 * q, -.03)], .075, Q(SUIT_D)); rr(c, -.52 + .06 * q, -.10, .13, .10, .03); fs(c, 'FFD34E', .022)
            line(c, [(-.24, -.27), (.16, -.31)], .26, inkk()); line(c, [(-.24, -.27), (.16, -.31)], .205, Q(SUIT)); _rope11(c, .10, -.42, -.10, -.18, .05)
            for q in (-a, a): line(c, [(.18, -.28), (.24 + .06 * q, -.12), (.28 + .08 * q, -.03)], .105, inkk()); line(c, [(.18, -.28), (.24 + .06 * q, -.12), (.28 + .08 * q, -.04)], .060, Q(SUIT)); disc(c, .29 + .08 * q, -.035, .045); fs(c, GLOVE, .022)
    hx, hy = x + face * s * .34, y - s * .43
    if who == 'him': moonhead11(c, hx, hy, s * .185, ph, 1.0, **k)
    else: hlucy11(c, hx, hy, s * .185, t=t, **k)
    return hx, hy
# ================ the cold open: night four, and he whispers ================
def o_dont(c, t, u, d):
    dusk11(c, t); q = A('h1', 3) - .06; k = ease((t - q) / .55); lk = .95 * ease((t - q) / .10); blink = 1.0 if u < .16 or .30 < u < .38 else bl(t, 1.0)
    with Look(c, lerp(840, 1010, k), 500, lerp(1.34, 1.10, k), box=(-400, -200, 2400, 1300)):
        lit11(c, (1160, 40, 2100, 1300), lambda c: lb11(c, 1500, 520, 170, t, mood='calm', look=(-.3, 0), tilt=.03 * math.sin(t * 1.1)), .80, None, 0, DARKB, (.42, .50, .92), .10 + .26 * k, 5)
        duo11(c, t, xh=840, xl=9000, y=480, r=205, him=dict(mood='wide' if t < q else 'worry', look=(lk, 0), blink=blink, hands=((-1.0, 3.2), (.0, .84)), bends=(1, -1), sweat=1), dark=.70, rim=(.42, .50, .92), ra=.30)
def o_cave(c, t, u, d):
    k = ease(u / (d * .92)); map11(c, t, (lerp(2175, 1300, k), lerp(530, 690, k), lerp(2.3, .80, k)), lev=.95, glowing=True, him=(2262, 556, 66), her=(2330, 556, 66), hph=0); q = popt(t, A('h2', 7) - .05)
    if q > .02:
        with At(c, 520, 250, q): text(c, '4 NIGHTS', 0, 0, 116, SUN, stroke=16)
        for i in range(4): w = ease((t - A('h2', 7) - .10 * i) / .12); line(c, [(395 + 60 * i, 300), (395 + 60 * i - 8, 300 + 84 * w)], 13, PAPER) if w > .02 else None
def o_three(c, t, u, d):
    c.set_source_rgb(*DARKB); c.paint(); q0, q1 = A('h2', 9) + .10, A('h2', 13); off = [q1 + .05, q1 + .42, A('h2', 16) + .1]; on = [popt(t, q0 + .13 * i, .22) for i in range(3)]; f = [on[i] * (1 - ease((t - off[i]) / (.08 if i < 2 else .75))) for i in range(3)]
    for i, x in enumerate((440, 960, 1480)):
        if f[i] > .01: glow(c, x, 470, 520, (SUN_L, SUN, rgb('C9D6FF'))[i], .62 * f[i])
        if on[i] < .03: continue
        with Cam(c, min(1.15, on[i]), x, 480):
            if i == 0: torch11(c, 410, 500, 150, f[0], -.42)
            elif i == 1: lantern(c, 960, 500, 330, f[1])
            else: moonhead11(c, 1480, 500, 148, f[2], f[2], mood='happy' if f[2] > .9 else 'worry', look=(0, .2))
        text(c, str(i + 1), x, 800, 96, mix(rgb('4A4E7A'), SUN, f[i]), stroke=12)
def o_told(c, t, u, d): dusk11(c, t); (lambda: None)(); c.save(); z = lerp(1.0, 1.05, u / d); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); duo11(c, t, 690, 1260, 470, 178, dict(mood='worry', look=(lerp(0, .95, ease((u - .3) / .2)), 0), blink=bl(t), sweat=1), dict(mood='calm', look=(.1, 0), tilt=.02 * math.sin(t * 1.3)), .62, (.42, .50, .92), .32); c.restore()
def o_so(c, t, u, d):
    dusk11(c, t); lit11(c, (300, 0, 1900, 1080), lambda c: lb11(c, 1090, 470, 225, t, talk=talk('l1', t), mood='happy', look=(-.75, 0), tilt=-.05 + .03 * math.sin(t * 6) * (talk('l1', t) > 0)), .38, None, 0, DARKB, PINK, .55, 6); face11(c, 300, 560, 170, 'wide', (.95, -.2), sweat=1, t=t)
def o_last(c, t, u, d):
    dusk11(c, t); duo11(c, t, xh=960, xl=9000, y=520, r=215, him=dict(mood='worry', look=(0, -.6 if t > A('h4', 5) - .1 else 0), blink=bl(t, .4), sweat=1), dark=.60, rim=(.42, .50, .92), ra=.34)
    for i, (x, fn) in enumerate(((330, lambda: torch11(c, 320, 300, 62, 0, -.42)), (330, lambda: lantern(c, 330, 520, 150, 0)))): k = popt(t, S0('h4') + .06 * i, .2); (c.save(), c.translate(x, 0), fn() if False else None, c.restore()); c.push_group(); fn(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1, k) * .8); y = (300, 520)[i]; [line(c, P, 16, EMBER, min(1, k)) for P in ([(270, y - 60), (390, y + 60)], [(390, y - 60), (270, y + 60)])]
    q = popt(t, A('h4', 5) - .05)
    if q > .02: line(c, [(1500, 260), (1360, 330), (1230, 400)], 17, SUN); poly(c, [(1190, 424), (1262, 408), (1226, 354)]); fillc(c, SUN); label11(c, 'LIGHT NO. 3', 1520, 230, 56, q, SUN, rot=.03)
def o_ever(c, t, u, d):
    dusk11(c, t); duo11(c, t, 560, 9000, 540, 190, dict(mood='grin', look=(.8, 0), blink=bl(t, .2), sweat=1, hands=((-1.2, 3.0), (1.55, 1.2))), {}, .60, (.42, .50, .92), .34); k = popt(t, A('h4', 10) - .15, .3)
    if k > .02:      # what he says about it
        with Cam(c, k, 1240, 400): poly(c, [(860, 480), (770, 560), (930, 560)]); fillc(c, PAPER); oval(c, 1260, 380, 430, 300); fill_stroke(c, PAPER, 12); oval(c, 1260, 380, 420, 290); c.save(); c.clip(); c.set_source_rgb(*rgb('FFE9A8')); c.paint(); [(poly(c, [(1260, 390), (1260 + 700 * math.cos(a), 390 + 700 * math.sin(a)), (1260 + 700 * math.cos(a + .17), 390 + 700 * math.sin(a + .17))]), fillc(c, 'FFD25E')) for a in (i * 2 * math.pi / 18 + t * .4 for i in range(18))]; moonhead11(c, 1260, 430, 128, 1.0, 1.0, mood='happy'); c.restore()
def o_title(c, t, u, d):
    k = ease(u / .35); g = cairo.RadialGradient(960, 330, 0, 960, 330, 1200); g.add_color_stop_rgb(0, .22 * k + .03, .13 * k + .026, .20 * k + .07); g.add_color_stop_rgb(1, *DARKB); c.set_source(g); c.paint(); lit11(c, (300, 560, 1700, 1080), lambda c: (hsit11(c, 760, 1040, 400, t, 0, mood='worry', look=(.2, -1.0)), lsit11(c, 1180, 1040, 400, t, look=(0, -.4), stick=1.5)), .48 - .20 * k, SUN, .10 * k, DARKB, (1, .72, .32), .55 * k, 4); title11(c, t - S0('title') + .05)
# ================ night one: it knocks ================
def n1_card(c, t, u, d): card11(c, u, t, 1)
def a_walk(c, t, u, d):
    k = u / d; out11(c, t, 'eve', (lerp(966, 1180, ease(k)), 720, lerp(1.0, .92, k)), front=lambda c: (backlan(c, lerp(300, 830, k) + 48, 1000, 52, t), hwalk11(c, lerp(300, 830, k), 1115, 330, t, 1.0, 1.0, 1, lantern_=1.0, mood='happy', look=(.4, 0))))
def backlan(c, x, y, s, t): glow(c, x, y, s * 5.5, SUN, .42 * flick(t))
def a_hole(c, t, u, d):
    kn = three(S1('a1') + .22); hear_ = t > kn[0]; out11(c, t, 'eve', (lerp(1440, 1520, u / d), 800, lerp(1.28, 1.42, u / d)), knocks=kn, front=lambda c: (backlan(c, 1330, 960, 52, t), him11(c, 1270, 1070, 340, 1.0, t, 1, 1.0, mood='shock' if hear_ else 'calm', look=(.9, 0), hands=((-.16, .19), (.17, .14)))))
    for i, a in enumerate(kn): boom11(c, 'KNOCK', (1360, 1500, 1330)[i], (330, 470, 600)[i], 118, t - a, PAPER, (-.07, .05, -.03)[i], .95)
def a_three(c, t, u, d):
    vgrad(c, [(0, '1E2A66'), (1, '3A4C9C')]); cues = (A('a2', 5), A('a2', 7), A('a2', 9)); text(c, '3 = HELP', 960, 190, 150, SUN, stroke=20) if t > S0('a2') + .1 else None
    for i, q in enumerate(cues):
        k = popt(t, q - .12, .25); x = 370 + 590 * i
        if k < .03: continue
        with Cam(c, k, x, 560):
            rr(c, x - 250, 290, 500, 540, 46); fill_stroke(c, (rgb('F2B45A'), rgb('E8707E'), rgb('5AA8B8'))[i], 13)
            for j in range(3):
                v = t - q - .10 * j - .05; yy = 370 + 70 * j
                if v > 0: r = 26 * popt(v + 1, 1, .15, 2.4); disc(c, x - 80 + 80 * j, 760, max(1, r)); fill_stroke(c, SUN, 9)
            if i == 0:
                disc(c, x + 34, 540, 84); fill_stroke(c, rgb('C9D0EE'), 13); rr(c, x - 150, 470, 190, 74, 14); fill_stroke(c, rgb('C9D0EE'), 13); disc(c, x + 34, 540, 34); fill_stroke(c, rgb('E8485A'), 9); c.rectangle(x - 40, 462, 36, 16); fillc(c, INK); [line(c, [(x - 20 + 30 * j, 430 - 50 * ((t * 2 + j * .3) % 1)), (x - 20 + 30 * j, 400 - 50 * ((t * 2 + j * .3) % 1))], 11, PAPER) for j in (-1, 0, 1)]
            elif i == 1: moonhead11(c, x - 40, 540, 104, 1, 0, mood='laugh', talk=.6 + .4 * math.sin(t * 16), look=(.6, 0)); [(c.new_path(), c.arc(x + 20, 575, 120 + 46 * j, -.5, .5), c.set_source_rgb(*PAPER), c.set_line_width(13), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for j in range(3)]
            else: w = .5 + .5 * math.sin((t - q) * 21); rr(c, x + 60, 400, 120, 290, 12); fill_stroke(c, rgb('B87A4E'), 13); mitt11(c, x - 30 + 46 * w, 545, 118, 1.35)
    if t > S0('a2') + .6: fact_tag(c, t, S0('a2') + .6, S1('a2') + .3, 'National Park Service', y=905)
def mitt11(c, x, y, s, rot=0.0, col=EMBER, sl=TEAL, thumb=1):
    with At(c, x, y, s, rot): rr(c, -.32, .40, .64, 2.6, .2); fill_stroke(c, sl, .085); rr(c, -.40, .30, .80, .30, .12); fill_stroke(c, PAPER, .075); oval(c, thumb * .40, .02, .15, .26, thumb * .55); fill_stroke(c, col, .075); rr(c, -.36, -.52, .72, .92, .34); fill_stroke(c, col, .085)
def a_gas(c, t, u, d):
    gas11(c, t); q = A('a3', 9) - .1; x = lerp(-200, 560, ease(u / 1.35)); run = u < 1.35; earl11(c, 980, 930, 420, t, mood='shock' if t > q else 'calm', look=(-.7, 0), hands=((-.17, .19), (.12, -.10 if t > A('a3', 13) - .2 else .19)), facing=-1)
    if t > A('a3', 13) - .2: rr(c, 1021, 568, 26, 76, 9); fill_stroke(c, rgb('2A2348'), 7)
    p = t * 13; hero(c, x, 935, 370, feet=((.17 * math.cos(p), -.07 * max(0, math.sin(p))), (-.17 * math.cos(p), -.07 * max(0, -math.sin(p)))) if run else None, hands=((-.20, .06 + .05 * math.sin(p)), (.24, -.02 + .06 * math.sin(p))) if run else ((-.24, -.16 + .05 * math.sin(t * 17)), (.30, -.12 + .05 * math.cos(t * 15))), lean=.16 if run else 0, mood='shock', look=(.7, 0), talk=.5 + .5 * math.sin(t * 15) if t > q else 0); k = popt(t, A('a3', 14) - .1)
    if k > .02: bubble11(c, 700, 230, 620, 210, (925, 500), k); text(c, '911', 560, 272, 130, EMBER) if k > .5 else None; text(c, "IT'S A", 800, 216, 62, INK) if k > .5 else None; text(c, 'CAVE!', 800, 286, 70, INK) if k > .5 else None
    fact_tag(c, t, A('a3', 14) + .1, A('a3', 15), 'MIT, Environment and Safety', y=876)
def bubble11(c, x, y, w, h, tail, k=1.0, col=PAPER):
    if k < .02: return
    with At(c, x, y, k): a = math.atan2(tail[1] - y, tail[0] - x); T_ = [(26 * math.cos(a + 1.57), 26 * math.sin(a + 1.57)), (tail[0] - x, tail[1] - y), (26 * math.cos(a - 1.57), 26 * math.sin(a - 1.57))]; poly(c, T_); c.set_source_rgb(*INK); c.fill_preserve(); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); rr(c, -w / 2, -h / 2, w, h, min(w, h) * .32); fill_stroke(c, col, 10); poly(c, T_); fillc(c, col)
def stump11(c, x, y, s): rr(c, x - s * .5, y - s * .55, s, s * .6, s * .08); fill_stroke(c, rgb('9A6A48'), s * .05); oval(c, x, y - s * .55, s * .5, s * .15); fill_stroke(c, rgb('E0B486'), s * .05); oval(c, x, y - s * .55, s * .26, s * .07); c.set_source_rgba(*INK, .35); c.set_line_width(s * .03); c.stroke()
def waiting11(c, x, y, s, t, **k):
    """He sits on the stump."""
    stump11(c, x, y, s * .52); r = hero(c, x, y - s * .02, s, crouch=.62, feet=((.10, 0), (.22, 0)), hands=k.pop('hands', ((-.02, .22), (.12, .22))), **k); return r
def a_wait(c, t, u, d):
    out11(c, t, 'eve', (1330, 790, 1.12), front=lambda c: (waiting11(c, 1360, 1085, 330, t, mood='happy' if u < 2.2 else 'calm', look=(-.3, -.4)), backlan(c, 1235, 1060, 40, t), lantern(c, 1235, 1072, 74, 1.0))); k = popt(t, A('a3', 18) - .1)
    label11(c, 'WAIT OUTSIDE', 960, 210, 76, k, INK, SUN, -.02, rim=False)
    if k > .5: tick11(c, 1290, 200, 70, popt(t, A('a3', 25) - .1, .2, 2.2))
    fact_tag(c, t, A('a3', 20), A('a3', 26) - .1, 'National Park Service', y=905)
def tick11(c, x, y, s, k):
    if k < .02: return
    with At(c, x, y, k): disc(c, 0, 0, s); fill_stroke(c, rgb('39C46D'), s * .17); poly(c, [(-s * .45, .02 * s), (-s * .12, s * .36), (s * .48, -s * .36)], False); c.set_source_rgb(*PAPER); c.set_line_width(s * .26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def cross11(c, x, y, s, k, w=.34):
    if k < .02: return
    with At(c, x, y, k): [line(c, P, s * w * f, col) for f, col in ((1.7, INK), (1, EMBER)) for P in ([(-s, -s), (s, s)], [(s, -s), (-s, s)])]
def a_notgood(c, t, u, d):
    w = u / d; pose = 0 if w < .26 else 1 if w < .50 else 2 if w < .70 else 3
    def f(c):
        if pose < 3: waiting11(c, 1360, 1085, 330, t, **(dict(mood='tired', look=(.9, 0)), dict(mood='cross', look=(.9, 0), hands=((.16, .02), (.20, .04))), dict(mood='shock', look=(.9, .1), hands=((-.2, -.05), (.22, -.05))))[pose])
        else:
            stump11(c, 1360, 1085, 172); q = (w - .70) * d; [(disc(c, 1420 + 90 * i * (.5 + q), 1060 - 30 * math.sin(i + q * 5), 34 * (1 - q * 1.1)), fillc(c, (1, 1, 1), max(0, .8 - q))) for i in range(4)] if q < .85 else None; x = 1640 + 40 * min(1, q * 2)
            if q < .5: c.save(); c.new_path(); c.rectangle(1300, 700, 390, 400); c.clip(); hwalk11(c, lerp(1470, 1790, q * 2), 1000, 300, t * 1.6, lantern_=1.0); c.restore()
        backlan(c, 1235, 1060, 40, t) if pose < 3 else None; lantern(c, 1235, 1072, 74, 1.0) if pose < 3 else None
    out11(c, t, 'eve', (1330 + 6 * math.sin(t * 60) * (pose == 3 and w < .76), 790, 1.12 + .06 * pose), front=f)
RULES = (("DON'T GO ALONE", 0), ('WEAR A HELMET', 1), ('BRING 3 LIGHTS', 2))
def rules11(c, t, cues, marks=None, at=(960, 505, .93)):
    """Three rules on a board."""
    c.set_source_rgb(*rgb('27406A')); c.paint(); R = random.Random(2); [(disc(c, R.uniform(0, W), R.uniform(0, H), R.uniform(1, 3)), fillc(c, (1, 1, 1), .10)) for _ in range(160)]
    with At(c, *at, -.012):
        rr(c, -640, -400, 1280, 790, 26); fill_stroke(c, rgb('FFF1D8'), 14); [line(c, [(-600, yy), (600, yy)], 5, rgb('E2CFAE')) for yy in (-130, 130)]
        for i, (s, _) in enumerate(RULES):
            k = popt(t, cues[i] - .08, .2); y = -262 + 262 * i
            if k < .03: continue
            text(c, s, -300, y + 30, 92, INK, align='l'); c.save(); c.translate(-470, y); c.scale(k, k)
            if i == 0: [mini11(c, 'kid', -78 + 52 * j, 66, 128, t, col=('E8485A', 'F2C14E', '4A9AD8', '4AA86A')[j]) for j in range(4)]
            elif i == 1: helmet_him11(c, 0, 58, 78, .0, 'E8485A', dots='')
            else: torch11(c, -74, 8, 46, 1, -.6); lantern(c, 10, 10, 96, 1); moonicon11(c, 88, 6, 38, 1)
            c.restore()
            if marks: (cross11(c, 560, y, 44, popt(t, marks[i], .16, 2.4)) if i < 2 else tick11(c, 560, y, 62, popt(t, marks[i], .16, 2.4)))
def a_rules(c, t, u, d): rules11(c, t, (A('a4', 8), A('a4', 11), A('a4', 14))); fact_tag(c, t, A('a4', 11), S0('a4') + 99, 'National Speleological Society', y=905) if t < A('a4', 18) - .15 else None
def a_count(c, t, u, d):
    q = [A('a4', 21) - .1, A('a4', 25) - .1, A('a4', 30) - .12]; k = [popt(t, a, .22, 2.0) for a in q]; b = sum(min(1, v) for v in k) / 3; g = cairo.RadialGradient(960, 520, 0, 960, 520, 1200); g.add_color_stop_rgb(0, *mix(rgb('1C1A3E'), rgb('6A5A8E'), b)); g.add_color_stop_rgb(1, *rgb('12102A')); c.set_source(g); c.paint()
    if k[0] > .02: glow(c, 430, 480, 500, SUN_L, .45); (lambda: (c.save(), c.translate(430, 510), c.scale(k[0], k[0]), torch11(c, -30, 0, 160, 1, -.42), c.restore()))(); text(c, '1', 430, 850, 110, SUN, stroke=14)
    if k[1] > .02: glow(c, 960, 480, 560, SUN, .5 * flick(t)); (lambda: (c.save(), c.translate(960, 510), c.scale(k[1], k[1]), lantern(c, 0, 0, 360, 1), c.restore()))(); text(c, '2', 960, 850, 110, SUN, stroke=14)
    if k[2] > .02: (lambda: (c.save(), c.translate(1490, 520), c.scale(k[2], k[2]), moonhead11(c, 0, 0, 165, 1, 1, mood='smug', look=(-.4, 0)), c.restore()))(); text(c, '3', 1490, 850, 110, SUN, stroke=14)
def a_one(c, t, u, d):
    q = S0('a4') - 9; rules11(c, t, (q, q, q), (A('a4', 31) - .02, A('a4', 32) + .02, A('a4', 35) - .10), (700, 505, .93)); k = popt(t, A('a4', 35) + .12, .2, 2.0); hb11(c, 1640, 640, 150, t, 1, .8, mood='smug' if k < .1 else 'happy', look=(-.6, -.2)); label11(c, '1 OUT OF 3', 1620, 290, 70, k, INK, SUN, .05, rim=False)
def a_low(c, t, u, d):
    x = lerp(560, 1330, clamp(u / d)); y = float(np.interp(x, [380, 760, 1100, 1460, 1820], [735, 800, 822, 800, 735])) - 2; cam = (lerp(900, 1180, u / d), 640, 1.18); show11(c, 'door', cam, [lan11(x + 150, y - 60, t, .34, 1.05, 560)], amb=WARMA)
    with In11(c, cam): backlan(c, x + 118, y - 34, 44, t); crawl11(c, x, y + 22, 300, t, 1.0, 1, 1.4, mood='calm', look=(.7, .1)); lantern(c, x + 150, y - 22, 70, 1.0)
def a_stream(c, t, u, d):
    x = lerp(520, 1250, u / d); hop = abs(math.sin(u * 5.2)); cam = (lerp(860, 1130, u / d), 600, 1.05); show11(c, 'stream', cam, [lan11(x + 70, 800, t, .30, 1.05, 700)], amb=(.13, .12, .25)); water11(c, cam, 872, t, -100, 2400, ('5A9AC8', '2A5A8C'), .82, 4, bottom=928, v=.8)
    with In11(c, cam): [boulder_(c, xx, 896, 120) for xx in (560, 800, 1040, 1280, 1520)]; backlan(c, x + 62, 758 - 44 * hop, 50, t); him11(c, x, 874 - 44 * hop, 330, 1.0, t, 1, 1.0, mood='happy', look=(.5, .3), feet=((-.10, -.02 * hop), (.12, .02 * hop)), hands=((-.24, .02 - .06 * hop), (.17, .12)))
def boulder_(c, x, y, w, col='8E7A88'): oval(c, x, y, w * .5, w * .20); fill_stroke(c, rgb(col), 8); oval(c, x - w * .1, y - w * .06, w * .26, w * .06); fillc(c, (1, 1, 1), .25)
def a_big(c, t, u, d):
    k = u / d; x = lerp(1040, 1330, k); y = 1190; cam = (lerp(1330, 1480, k), lerp(930, 770, ease(k * 1.1)), lerp(1.05, .73, ease(k * 1.1))); show11(c, 'hall', cam, [lan11(x + 34, y - 100, t, .30, 1.10, 430)], amb=(.035, .030, .075))
    with In11(c, cam): backlan(c, x + 36, y - 90, 34, t); hwalk11(c, x, y + 4, 200, t, 1.0, .9, 1, lantern_=1.0, mood='shock' if k > .45 else 'calm', look=(.5, -.8 if k > .45 else 0), arms=((-.13, .18), (.17, -.12 if k > .5 else .12)))
def a_rain(c, t, u, d):
    cam = (lerp(760, 830, u / d), 640, 1.16); x = 700; q = A('a6', 6) - .1; dry = t > q; show11(c, 'knock', cam, [lan11(x + 80, 830, t, .34, 1.05, 620)], amb=(.15, .11, .24))
    with In11(c, cam): backlan(c, x + 58, 838, 50, t); him11(c, x, 958, 340, 1.0, t, 1, 1.0, mood='calm' if not dry else 'smug', look=(.1, -.9 if dry else 0), hands=((-.30, -.02 if dry else .16), (.17, .12)))
def a_outside(c, t, u, d):
    def trick(c):
        for x0, s_, n in ((1180, 1, 7), (2090, -1, 5), (1330, 1, 4)):
            P = [(x0 + s_ * 62 * i, 1010 - 9 * i + 13 * math.sin(i * 1.9 + x0) + 3 * math.sin(t * 8 + i)) for i in range(n + 1)]; m = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(P, P[1:])]
            for w, q, a in ((30, 0, .9), (13, .45, .9)): c.new_path(); c.move_to(*P[0]); [c.curve_to(*P[j + 1], *P[j + 1], *m[j + 1]) for j in range(len(m) - 1)]; c.line_to(*P[-1]); c.set_source_rgba(*mix(rgb('6FA0CC'), (1, 1, 1), q), a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
            for j in range(5): q = (t * .9 + j / 5) % 1; k = q * (len(P) - 1.001); i = int(k); disc(c, lerp(P[i][0], P[i + 1][0], k - i), lerp(P[i][1], P[i + 1][1], k - i), 5); fillc(c, (1, 1, 1), .8)
    out11(c, t, 'rain', (lerp(1500, 1580, u / d), 800, lerp(1.0, 1.10, u / d)), rain=1.0, front=trick); k = popt(t, A('a6', 12) - .05); (with_bubble(c, 1610, 330, k, t) if k > .02 else None)
def with_bubble(c, x, y, k, t):
    """He, down there, dry and happy, in a small round picture."""
    with Cam(c, k, x, y): disc(c, x, y, 176); fill_stroke(c, PAPER, 12); c.save(); disc(c, x, y, 160); c.clip(); c.set_source_rgb(*rgb('8E5A4C')); c.paint(); glow(c, x + 60, y + 40, 260, SUN, .8); hb11(c, x, y + 10, 78, t, 1, .3, mood='happy'); c.restore()
def a_later(c, t, u, d):
    cam = (820 + 5 * math.sin(t * 50) * ease((u - d + .5) / .5), 640 + 4 * math.sin(t * 61) * ease((u - d + .5) / .5), 1.30); x = 760; q = A('a6', 18); show11(c, 'knock', cam, [lan11(x + 80, 820, t, .34, 1.05, 620)], amb=(.13, .09, .22))
    with In11(c, cam): backlan(c, x + 58, 838, 50, t); him11(c, x, 958, 360, 1.0, t, 1, 1.0, mood='calm' if t < q else 'wide' if False else 'shock', look=(-.9 if t > q else .3, 0), hands=((-.15, .19), (.17, .12)))
    R = random.Random(3); v = t - q - .1; [(disc(c, R.uniform(300, 1700), 120 + 900 * (v * 1.2 - R.random() * .3) ** 2, R.uniform(4, 11)), fillc(c, 'D8A07A', .9)) for _ in range(26)] if v > .3 else None
def a_roar(c, t, u, d):
    k = u / 1.9; sh = 9 * (1 - clamp(u / 2.2)); cam = (1100 + sh * math.sin(t * 70), 590 + sh * math.cos(t * 63), .98); show11(c, 'stream', cam, [lamp11(1500, 760, .4, LAN, .9, 900)], amb=(.15, .15, .30)); y = lerp(900, 640, ease(k)); water11(c, cam, y, t, -100, 2400, ('6A8CB0', '24406E'), .95, 22, foam=.9, bottom=1200, v=2.2)
    with In11(c, cam):      # the front of it
        x = lerp(-200, 2700, ease(u / 1.0)); R = random.Random(int(t * 24)); [(disc(c, x + R.uniform(-190, 60), R.uniform(520, 960), R.uniform(24, 90)), c.set_source_rgba(*mix(rgb('8FB0D0'), (1, 1, 1), R.uniform(.2, .9)), .95), c.fill()) for _ in range(90)] if u < 1.05 else None
    boom11(c, 'ROOOAR', 960, 330, 230, u - .12, PAPER, -.05, 1.5)
def a_little(c, t, u, d):
    cam = (1100, 590, 1.0); show11(c, 'stream', cam, [lan11(1650, 560, t, .30, 1.0, 800)], amb=(.13, .13, .28)); water11(c, cam, 640, t, -100, 2400, ('5A80A8', '22406E'), .95, 15, foam=.55, bottom=1200, v=1.7)
    with In11(c, cam): boulder_(c, 1650, 610, 260, '9A7A72'); backlan(c, 1716, 470, 50, t); him11(c, 1660, 598, 310, 1.0, t, -1, None, mood='shock', look=(-.6, .8), hands=((.2, .02), (-.22, .02))); lantern(c, 1735, 480, 60, 1)
def a_door(c, t, u, d):
    k = ease(u / 2.6); y = lerp(800, 560, k); cam = (1210, 600, 1.02); show11(c, 'door', cam, [lan11(1840, 600, t, .30, 1.05, 760)], amb=(.13, .11, .24)); q = A('a7', 18) - .1; yb = 742 - 44 * k; sx, sy = 1800, yb - 320 * .56
    with In11(c, cam): backlan(c, sx + 84, sy - 6, 50, t); r = him11(c, sx, yb, 320, 1.0, t, -1, None, mood='scared' if t > q else 'shock', look=(-.8, .3), hands=((.26, -.02), (-.26, -.02)), feet=((-.08, 0), (.08, 0))); sh = r['shoulder']; torch11(c, sh[0] - .26 * 320 - 16, sh[1] - .02 * 320, 44, 1, math.pi - .1); lantern(c, sh[0] + .26 * 320, sh[1] - .02 * 320 + 24, 60, 1)
    water11(c, cam, y, t, -100, 2400, ('4A7AA8', '1C3866'), .84, 9, foam=.35 * (1 - k), bottom=1200, v=1.3)
    k2 = popt(t, q); label11(c, 'WAY OUT', 560, 250, 74, k2, INK, PAPER, -.03, rim=False); cross11(c, 560, 250, 88, popt(t, A('a7', 20), .16, 2.2))
def a_flash(c, t, u, d):
    q = t - T_FLASH; f = 0 if q > .55 else (1 if q < .3 else (1 if int(q * 26) % 2 else .25)); vgrad(c, [(0, '1E4A7A'), (.5, '102E58'), (1, '081634')], 0, H); y = lerp(-140, 760, clamp((q + .15) / 1.6) ** .8); x = 960 + 60 * math.sin(q * 3); a = q * 2.2 + .6
    for i in range(5): c.save(); c.translate(200 + 380 * i + 30 * math.sin(t + i), -20); c.rotate(.12); g = cairo.LinearGradient(0, 0, 0, 760); g.add_color_stop_rgba(0, .7, .9, 1, .10); g.add_color_stop_rgba(1, .7, .9, 1, 0); c.set_source(g); c.rectangle(-50, 0, 100, 760); c.fill(); c.restore()
    torch11(c, x, y, 120, f, a); R = random.Random(4); [(disc(c, x + R.uniform(-90, 90) + 14 * math.sin(t * 5 + i), y - 60 - ((t * R.uniform(160, 320) + R.uniform(0, 500)) % 700), R.uniform(5, 17)), c.set_source_rgba(.8, .93, 1, .6), c.set_line_width(4), c.stroke()) for i in range(16)] if q > 0 else None
    c.rectangle(0, 0, W, 40 + 10 * math.sin(t * 3)); fillc(c, '6FA8D8', .5); splash11(c, 960, 60, 90, q + .02, (.85, .95, 1), 18); [(oval(c, 200 + 300 * i, 1070, 210, 60), fillc(c, '0A1C3C')) for i in range(7)]
def tickrings11(c, x, y, t, T_=None, col=(.95, .97, 1.0), s=1.0):
    for a in (T_ or TICKS):
        for k in (0, .07):
            u = t - a - k
            if 0 < u < .55: oval(c, x, y, (20 + 520 * u) * s, (6 + 150 * u) * s); c.set_source_rgba(*col, .85 * (1 - u / .55)); c.set_line_width(9 * s * (1 - u)); c.stroke()
def a_tick(c, t, u, d):
    n = sum(t >= a for a in TICKS[:3]); cam = (lerp(900, 1000, u / d), 640, 1.12); show11(c, 'ledge', cam, [lan11(560, 700, t, .34, .95, 560)], [pulse11(1700 - 130 * i, 835, a, (.95, .97, 1.0), .75, reach=620) for i, a in enumerate(TICKS[:3])], t, amb=(.045, .04, .10), lines=1.0)
    with In11(c, cam): tickrings11(c, 1700 - 130 * max(0, n - 1), 838, t, TICKS[:3]); backlan(c, 530, 720, 50, t); him11(c, 470, 838, 340, 1.0, t, 1, 1.0, mood='scared' if n else 'shock', look=(1.0, 0), hands=((-.15, .16), (.20, .02)))
    for i, a in enumerate(TICKS[:3]): X, Y = at11(cam, 1700 - 130 * i, 600); boom11(c, 'TICK', X, Y, 88, t - a, PAPER, (.05, -.04, .03)[i], .5)
def a_rescue(c, t, u, d):
    cam = (1020, 620, 1.12); show11(c, 'ledge', cam, [lan11(560, 700, t, .34, .95, 640)], amb=(.075, .065, .15)); k = clamp(u / 1.6)
    with In11(c, cam): lit11(c, (1180, 330, 1760, 900), lambda c: lwalk11(c, lerp(1530, 1440, k), 840, 400, t, .8, -1, talk=talk('l2', t), mood='happy'), .52, None, 0, (.05, .04, .11), (1, .80, .5), .35, 5); backlan(c, 530, 720, 50, t); him11(c, 470, 838, 340, 1.0, t, 1, 1.0, mood='shock', look=(1.0, 0), hands=((-.15, .16), (.20, .02)))
    q = popt(t, A('l2', 0) - .04, .16, 2.2); X, Y = at11(cam, 1420, 330); (bubble11(c, X - 20, Y - 50, 470, 150, (X, Y + 90), q), text(c, 'RESCUE!', X - 20, Y - 18, 100 * min(1, q), EMBER)) if q > .05 else None
def a_dont(c, t, u, d):
    c.set_source_rgb(*rgb('5A3444')); c.paint(); glow(c, 760, 560, 1100, SUN, .5); sp = t > A('a8', 8) - .05; hb11(c, 760, 500, 215, t, 1, .6, mood='laugh' if sp else 'calm', talk=(.4 + .6 * abs(math.sin(t * 13))) if sp and t < S1('a8') else 0, look=(.8, 0), hands=((-1.55, .35), (2.1, .65)), bends=(1, -1)); k = popt(t, A('a8', 8) - .05, .16, 2.0); (bubble11(c, 1470, 330, 560, 230, (1080, 520), k), text(c, "DON'T MOVE!", 1470, 320, 84 * min(1, k), INK), text(c, "I'M COMING!", 1470, 410, 84, EMBER) if t > A('a8', 10) - .05 else None) if k > .05 else None
def a_you(c, t, u, d):
    c.set_source_rgb(*rgb('3E2440')); c.paint(); glow(c, 500, 700, 1000, SUN, .22); lit11(c, (500, 0, 1900, 1080), lambda c: lb11(c, 1160, 480, 205, t, mood='laugh' if talk('l3', t) else 'calm', talk=talk('l3', t), look=(-.8, 0), hands=((-2.1, .65), (1.55, .35))), .16, None, 0, (.05, .04, .11), SUN, .25, 5); k = popt(t, S0('l3'), .16, 2.0); (bubble11(c, 430, 330, 680, 230, (850, 520), k), text(c, "YOU DON'T MOVE!", 430, 316, 70 * min(1, k), INK), text(c, "I'M COMING TO YOU!", 430, 402, 60, rgb('D94C86')) if t > A('l3', 4) - .05 else None) if k > .05 else None
def a_no(c, t, u, d):
    q = BONKS[0]; k = clamp((t - S0('a9') + .08) / (q - S0('a9') + .08)); hit = t >= q; x = lerp(560, 872, k); v = t - q; cam = (lerp(830, 930, ease(k)) + (14 * math.exp(-v * 7) * math.sin(v * 70) if hit else 0), 640, 1.22 + (.10 * math.exp(-v * 5) if hit else 0)); show11(c, 'knock', cam, [lan11(x + 60, 850, t, .34, 1.1, 620)], amb=WARMA)
    with In11(c, cam):
        backlan(c, x + 58, 846, 50, t); w = ease(v / .28) if hit else 0; him11(c, x - 40 * w, 958 + 6 * w, 505, 1.0, t, 1, 1.0, mood='woozy' if hit else 'calm', talk=0 if hit else .3 + .6 * abs(math.sin(t * 12)), look=(0 if hit else 1.0, 0), tilt=-.24 * w, lean=-.10 * w, feet=None if hit else ((.12 * math.cos(t * 9), -.04 * max(0, math.sin(t * 9))), (-.12 * math.cos(t * 9), -.04 * max(0, -math.sin(t * 9)))), hands=((-.15, .19), (.17, .12)))
        if hit: bang11(c, x + 20, 500, 150, v, .45); stars11(c, x - 60, 520, 105, v - .25, 9)
    if hit: boom11(c, 'BONK', 1240, 330, 210, v, SUN, .08, 1.1)
def a_ooh(c, t, u, d):
    cam = (900, 700, 1.5); show11(c, 'knock', cam, [lan11(700, 900, t, .34, 1.1, 640)], amb=WARMA); hb11(c, 560, 640, 175, t, 1, .7, mood='woozy', tilt=-.20, look=(.5, -.3)); stars11(c, 540, 470, 165, t - BONKS[0], 99); lb11(c, 1300, 420, 185, t, mood='worry' if t < A('l4', 1) - .1 else 'calm', talk=talk('l4', t), look=(-.8, .35), tilt=-.10, hands=((-1.9, 1.5), (1.1, 3.2)))
def a_shine(c, t, u, d):
    k = ease(u / .4); sunburst11(c, 960, 480, '3E4C9A', '4C5CB4', 16, t); glow(c, 960, 480, 900, rgb('DDE6FF'), .55 * k); hb11(c, 960, 500, 215, t, 1, 1.4, mood='happy' if t > A('a10', 4) else 'calm', look=(0, 0), hands=((-1.6, 1.6), (1.6, 1.6)), tilt=.05 * math.sin(t * 3)); disc(c, 1062, 352, 34); fillc(c, 'FF9A8E', .85); [line(c, P, 9, (1, 1, 1), .9) for P in ([(1100, 300), (1130, 270)], [(1112, 340), (1150, 332)])]
    for i, (w, a, x, y, r) in enumerate((('GREAT!', A('a10', 4), 420, 300, -.08), ('NICE AND BRIGHT!', A('a10', 6), 1490, 260, .05), ('GOOD FOR DAYS!', A('a10', 9), 430, 640, .04))): label11(c, w, x, y, 62, popt(t, a - .06, .18, 2.0), INK, SUN, r, rim=False)
def notes11(c, x, y, s, n=9, rot=-.08):
    """What she writes down: a card with dots. They say "confused"."""
    with At(c, x, y, s, rot): rr(c, -1.45, -.62, 2.9, 1.24, .10); fill_stroke(c, rgb('FFF6E9'), .05); dots11(c, 'confused'[:n], -1.22, .0, .125, INK, .9, align='l')
def a_okay(c, t, u, d): c.set_source_rgb(*rgb('4A2C44')); c.paint(); glow(c, 400, 700, 1100, SUN, .40); lb11(c, 1000, 430, 215, t, mood='flat' if t > S1('l5') else 'calm', talk=talk('l5', t), look=(-.5, .5), tilt=.06, hands=((-1.25, 2.05), (.75, 1.75))); notes11(c, 760, 860, 160, min(8, int(max(0, u - .75) / .10)), -.06); line(c, [(1145, 800 - 14 * abs(math.sin(t * 22))), (1070, 850 - 14 * abs(math.sin(t * 22)))], 14, INK) if u > .7 else None
# ================ Lucy ================
def thermos11(c, x, y, s, rot=0.0, dots=True, cup=True):
    with At(c, x, y, s, rot): rr(c, -.26, -.62, .52, 1.24, .10); fill_stroke(c, rgb('4AA8A0'), .055); rr(c, -.26, -.40, .52, .72, .02); fill_stroke(c, rgb('FFF6E9'), .045); (rr(c, -.22, -.86, .44, .30, .06), fill_stroke(c, rgb('E8485A'), .055)) if cup else None; (dots11(c, 'soup', 0, -.03, .046, INK, .9) if dots else None); rr(c, .24, -.36, .16, .56, .08); c.set_source_rgb(*INK); c.set_line_width(.06); c.stroke()
def a_lucy(c, t, u, d):
    sunburst11(c, 960, 620, '7A3E6A', '8E4A7A', 20, t * .5); lucy11(c, 960, 1010, 760, t, mood='happy' if t > A('a11', 2) else 'calm', look=(.1, 0), stick=.30, hands=((-.17, .17), (.17, .10)), tilt=.03 * math.sin(t * 2)); k = popt(t, A('a11', 2) - .1); label11(c, 'LUCY', 960, 130, 110, k, SUN, INK)
    k = popt(t, A('a11', 10) - .1, .2); (lambda: (c.save(), c.translate(560, 700), c.scale(k, k), rr(c, -150, -70, 300, 150, 30), fill_stroke(c, rgb('E8485A'), 12), [line(c, [(-150, yy), (150, yy)], 12, rgb('FFF6E9')) for yy in (-26, 30)], rr(c, -150, -70, 300, 150, 30), c.set_source_rgb(*INK), c.set_line_width(12), c.stroke(), c.restore()))() if k > .03 else None; k = popt(t, A('a11', 13) - .1, .2); (lambda: (c.save(), c.translate(1420, 640), c.scale(k, k), thermos11(c, 0, 0, 250, .08), c.restore()))() if k > .03 else None
    for w, i, x, y, tx, ty in (('HELMET', 6, 520, 260, 800, 300), ('ROPE', 8, 1430, 330, 1010, 690), ('BLANKET', 10, 560, 850, 0, 0), ('THERMOS', 13, 1430, 900, 0, 0)):
        k = popt(t, A('a11', i) - .1, .2, 2.0)
        if k > .03: (line(c, [(x + (130 if x < 960 else -110), y), (tx, ty)], 9, PAPER) if tx else None); label11(c, w, x, y, 58, k, INK, PAPER, rim=False)
def a_prepared(c, t, u, d):
    cam = (960, 620, 1.0); show11(c, 'ledge', cam, [lan11(620, 700, t, .34, 1.1, 780)], amb=WARMA)
    with In11(c, cam):
        for i, (x, y, w, h, col) in enumerate(((1330, 838, 170, 110, 'E8485A'), (1490, 838, 130, 150, '6A7AA8'), (1390, 728, 150, 70, 'F2C14E'))): rr(c, x - w / 2, y - h, w, h, 14); fill_stroke(c, rgb(col), 10)
        rr(c, 1312, 752, 36, 62, 4); fillc(c, PAPER); rr(c, 1299, 765, 62, 36, 4); fillc(c, PAPER); [(oval(c, 1490, 760 + 14 * i, 54, 15), c.set_source_rgb(*rgb('FFE9A8')), c.set_line_width(12), c.stroke()) for i in range(4)]; thermos11(c, 1420, 640, 90, .05); lucy11(c, 1090, 838, 400, t, mood='calm', look=(.5, .1), hands=((-.16, .18), (.24, .06)), stick=None); backlan(c, 640, 716, 50, t); him11(c, 560, 838, 360, 1.0, t, 1, 1.0, mood='calm', look=(1.0, .1), blink=bl(t), hands=((-.02, -.10), (.17, .12)))
def a_lamp(c, t, u, d):
    c.set_source_rgb(*rgb('4A2C44')); c.paint(); glow(c, 200, 800, 1300, SUN, .42); z = lerp(1.0, 1.08, u / d)
    with Cam(c, z, 960, 500): hlucy11(c, 960, 760, 430, t=t, mood='calm', look=(0, 0)); q = popt(t, A('a12', 6) - .1); mitt11(c, 1500 - 40 * math.sin(max(0, (u - .7)) * 9), 420, 130, -1.35, thumb=-1); label11(c, 'OFF', 1330, 250, 84, q, PAPER, EMBER, .07, rim=False)
def a_mud(c, t, u, d):
    c.set_source_rgb(*rgb('4A2C44')); c.paint(); glow(c, 200, 800, 1300, SUN, .42); q = A('a12', 15) - .2; hlucy11(c, 960, 520, 520, t=t, mood='calm', look=(0, 0)); w = math.sin((t - q) * 11) if t > q else 0; (mitt11(c, 960 + 330 * w, 560, 190, .12 * w, thumb=-1 if w > 0 else 1) if t > q else None)
def a_say(c, t, u, d):
    cam = (820, 660, 1.36); show11(c, 'ledge', cam, [lan11(700, 760, t, .34, 1.1, 720)], amb=WARMA)
    with In11(c, cam): lsit11(c, 1080, 846, 270, t, mood='happy', look=(.3, .2), hands=((-1.0, 1.7), (1.1, 1.6)), stick=1.5); thermos11(c, 1176, 760, 74, 1.2 + .1 * math.sin(t), cup=False); rr(c, 1010, 742, 46, 40, 8); fill_stroke(c, rgb('E8485A'), 7); line(c, [(1138, 748), (1040, 752)], 9, rgb('E8A04A')) if 1.0 < u < 2.2 else None; hsit11(c, 660, 846, 270, t, 1.0, mood='sad', look=(.9, 0), hug=.4); backlan(c, 860, 820, 46, t); lantern(c, 860, 822, 72, 1)
def a_upto(c, t, u, d):
    k = ease((t - A('a13', 6) + .2) / .4); sunburst11(c, 960, 560, 'C8763E', 'E0924A', 18, t * .6); glow(c, 1180, 300, 900 * k + 200, SUN_L, .8); him11(c, 860, 1010, 700, 1.0, t, 1, 1.0, mood='smug' if k > .5 else 'calm', look=(.4, 0), hands=((-.15, .16), (.26, lerp(.12, -.16, k))), glow_=1.2); lucy11(c, 1330, 1020, 520, t, mood='calm', look=(-.5, 0), stick=.25, facing=-1); q = popt(t, A('a13', 9) - .06, .2, 2.0); label11(c, 'STAY CLOSE!', 480, 240, 80, q, INK, PAPER, -.05, rim=False)
def ledgepair11(c, t, cam, ph=1.0, lan=1.0, her={}, him={}, amb=WARMA, blanket=False, pulses=(), extra=None, lampk=1.0, hum=None):
    """The two of them on their ledge."""
    L_ = [lan11(845, 770, t, .34, 1.05 * lan, 760)] if lan > .02 else []; L_ += [mlamp11(660, 640, ph, .34, lampk, 700)] if ph > .02 else []; show11(c, 'ledge', cam, L_, pulses, t, amb=amb, hum=hum)
    dk = .10 if lan > .5 else lerp(.55, .22, ph ** .5)
    with In11(c, cam):
        if extra: extra(c, 0)
        lit11(c, (720, 420, 1440, 940), lambda c: lsit11(c, 1070, 846, 320, t, **{'stick': 1.5, **her}), dk, None, 0, (.05, .045, .13)); hsit11(c, 640, 846, 320, t, ph, **{'hug': .6, **him})
        if lan > -.5: (backlan(c, 850, 806, 56 * lan, t) if lan > .02 else None); lantern(c, 850, 812, 90, lan)
        if blanket: c.new_path(); c.move_to(440, 850); c.curve_to(460, 730, 540, 722, 640, 734); c.curve_to(760, 772, 960, 772, 1070, 736); c.curve_to(1170, 722, 1260, 734, 1280, 850); c.close_path(); fill_stroke(c, mix(rgb('E8485A'), (.05, .045, .13), dk), 10); [line(c, [(462 + 16 * i, 812 - 36 * i), (860, 830 - 30 * i), (1258 - 16 * i, 812 - 36 * i)], 10, mix(PAPER, (.05, .045, .13), dk), .8) for i in range(2)]
        if extra: extra(c, 1)
def a_look(c, t, u, d):
    q = S0('a14') - .05; ledgepair11(c, t, (lerp(850, 880, u / d), 650, 1.38), her=dict(mood='calm', talk=talk('l6', t), look=(-.7, 0), tilt=-.10), him=dict(mood='calm' if t < q + .4 else 'tired', look=(.8, 0) if t < q else (0, -.9), blink=bl(t, .7)))
def a_butter(c, t, u, d): butter11(c, t, u, clamp(u / 2.6))
def a_like(c, t, u, d): c.set_source_rgb(*rgb('8E5A34')); c.paint(); glow(c, 960, 500, 1200, rgb('FFD45E'), .75); lb11(c, 960, 450, 225, t, mood='happy' if t > A('l7', 1) - .1 else 'calm', talk=talk('l7', t), look=(-.2, -.2), tilt=.06 * math.sin(t * 2.2))
def picto11(c, i, x, y, s, t, k):
    if k < .03: return
    with At(c, x, y, s * k):
        rr(c, -1, -1, 2, 2, .3); fill_stroke(c, (rgb('5AA8E8'), rgb('F2A04E'), rgb('8A6AD0'))[i], .08)
        if i == 0: line(c, [(0, .55), (0, -.35)], .26, PAPER); poly(c, [(-.52, -.10), (0, -.72), (.52, -.10)]); fillc(c, PAPER); line(c, [(-.7 + .14 * j, .78 + .05 * math.sin(j * 1.6 + t * 5)) for j in range(11)], .10, PAPER)
        elif i == 1: mini11(c, 'kid', -.24, .56, 1.0, t, col='E8485A', sit_=False); mini11(c, 'kid', .24, .56, 1.0, t, col='4A9AD8'); c.new_path(); c.move_to(-.66, .62); c.curve_to(-.66, -.02, -.36, -.12, 0, -.06); c.curve_to(.36, -.12, .66, -.02, .66, .62); c.close_path(); fill_stroke(c, rgb('E8485A'), .06)
        else: disc(c, 0, 0, .62); fill_stroke(c, PAPER, .08); a = t * 1.6; line(c, [(0, 0), (.42 * math.sin(a), -.42 * math.cos(a))], .10, INK); line(c, [(0, 0), (.26 * math.sin(a / 5), -.26 * math.cos(a / 5))], .12, INK)
def a_up(c, t, u, d):
    k = ease((t - A('a15', 4) + .1) / 1.1); w = ease((t - A('a15', 9)) / .9); xy = lambda dx: (lerp(1700 + dx, 1935 + dx, w), lerp(872, 762, w)); map11(c, t, (1560, 700, 1.05), lerp(.10, .47, k), 'storm', rain=.8, him=(*xy(0), 66, 1.0 if 0 < w < 1 else 0), her=(*xy(66), 66, 1.0 if 0 < w < 1 else 0))
    for i, (a, s) in enumerate(((9, 'UP'), (13, 'WARM'), (17, 'WAIT'))): k = popt(t, A('a15', a) - .08, .2, 2.0); picto11(c, i, 420, 300 + 230 * i, 92, t, k); (text(c, s, 550, 326 + 230 * i, 84, PAPER, stroke=13, align='l') if k > .4 else None)
    fact_tag(c, t, A('a15', 9), S0('a15') + 99, 'National Speleological Society', x=1130, y=876) if t < A('a15', 18) - .2 else None
def a_rulesl(c, t, u, d): ledgepair11(c, t, (860, 650, 1.32), her=dict(mood='calm', look=(.2, 0), blink=0), him=dict(mood='tired' if u < 1.6 else 'calm', look=(.95, 0), blink=bl(t, .9), tilt=.06), blanket=True)
def a_mexico(c, t, u, d):
    c.save(); z = lerp(1.0, 1.05, u / d); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640); students11(c, t, 0.0); c.restore()
    if t > A('a16', 8) - .1: label11(c, 'MEXICO, 1999', 960, 236, 66, popt(t, A('a16', 8) - .1), SUN, INK)
    label11(c, '35 STUDENTS', 960, 350, 66, popt(t, A('a16', 9) - .05, .2, 2.0), PAPER, INK); fact_tag(c, t, A('a16', 10) + .3, S0('a16') + 99, 'National Speleological Society', y=872)
def a_days(c, t, u, d):
    """The same thirty-five, nearer, and the days go by."""
    q = A('a16', 21) - .1; dy = clamp((t - q) / (A('a16', 25) + .30 - q)) * 5; c.save(); c.translate(960, 640); c.scale(1.42, 1.42); c.translate(-lerp(700, 760, u / d), -694); students11(c, t, dy); c.restore(); w = (dy * .5) % 1 if 0 < dy < 5 else 0; c.set_source_rgba(.05, .04, .16, .34 * math.sin(math.pi * w) ** 2 if 0 < dy < 5 else 0); c.paint()
    for i in range(5): on = dy > i + .5; k = popt(t, q + (i + .5) * (A('a16', 25) + .30 - q) / 5, .16, 2.4) if on else 1; (lambda x: (rr(c, x - 62 * k, 250 - 62 * k, 124 * k, 124 * k, 18), fill_stroke(c, SUN if on else rgb('5A4460'), 9), text(c, str(i + 1), x, 276, 76, INK if on else rgb('8A7490'))))(960 + 150 * (i - 2))
def a_all(c, t, u, d): students11(c, t, 5, clamp(u / 1.9)); label11(c, 'ALL 35', 560, 300, 84, popt(t, A('a16', 28) - .05, .2, 2.2), INK, SUN, -.04, rim=False)
def a_nights(c, t, u, d):
    q = A('l8', 2) - .1; ledgepair11(c, t, (870, 640, lerp(1.45, 1.55, u / d)), her=dict(mood='smug' if t > q else 'calm', talk=talk('l8', t), look=(-.6, 0)), him=dict(mood='scared' if t < q + .5 else 'calm' if t < S1('l8') + .15 else 'smug', look=(.6, 0) if t < S1('l8') + .15 else (0, 0), blink=1.0 if S1('l8') + .5 < t < S1('l8') + .62 else 0), blanket=True); fade_out(c, u, d, .3)
s_ = S0; e_ = S1
SHOTS_A = [(0, o_dont), (s_('h2') - .12, o_cave), (A('h2', 9) - .15, o_three), (s_('h3') - .12, o_told), (s_('l1') - .16, o_so), (s_('h4') - .14, o_last), (A('h4', 7) - .12, o_ever), (s_('title') - .16, o_title),
           (CS[1], n1_card), (s_('a1') - .10, a_walk), (A('a1', 4) - .08, a_hole), (s_('a2') - .10, a_three), (s_('a3') - .12, a_gas), (A('a3', 15) - .10, a_wait), (A('a3', 26) - .15, a_notgood), (s_('a4') - .12, a_rules), (A('a4', 18) - .15, a_count), (A('a4', 31) - .15, a_one),
           (s_('a5') - .12, a_low), (A('a5', 11) - .10, a_stream), (A('a5', 16) - .10, a_big), (s_('a6') - .12, a_rain), (A('a6', 9) - .14, a_outside), (A('a6', 15) - .16, a_later), (T_ROAR, a_roar), (s_('a7') - .05, a_little), (A('a7', 6) - .10, a_door), (T_FLASH - .32, a_flash),
           (TICKS[0] - .30, a_tick), (s_('l2') - .12, a_rescue), (A('a8', 4) - .10, a_dont), (s_('l3') - .08, a_you), (s_('a9') - .08, a_no), (s_('l4') - .10, a_ooh), (s_('a10') - .10, a_shine), (s_('l5') - .12, a_okay),
           (s_('a11') - .10, a_lucy), (A('a11', 14) - .14, a_prepared), (s_('a12') - .12, a_lamp), (A('a12', 7) - .10, a_mud), (A('a12', 20) - .18, a_say), (s_('a13') - .12, a_upto), (s_('l6') - .12, a_look), (A('a14', 5) - .10, a_butter), (s_('l7') - .10, a_like), (s_('a15') - .12, a_up), (A('a15', 18) - .15, a_rulesl), (s_('a16') - .12, a_mexico), (A('a16', 17) - .10, a_days), (A('a16', 26) - .14, a_all), (s_('l8') - .12, a_nights)]
NOHUD = ('n1_card',)
