"""Long 11, shots of night five: he closes his eyes, and her clicks draw the cave; then the waterfall, where nobody can hear a thing, and a hole in the roof with a moon in it."""
from L11_d import *
UP5 = dict(goggles=0.0)
GOLDL = (1.0, .82, .42)
def lpair11(c, t, cam, xl, yl, sl, xh, yh, sh, her={}, him={}, ph=0.0, dark=.50, rim=RIMB, ra=.34, order=0, hwalk=0.0, lwalk=0.0, face=1, amb_=DARKB):
    """The two of them from head to toe, wherever they are. hwalk, lwalk: how fast they walk."""
    def a():
        dr = lambda c: (hwalk11(c, xh, yh, sh, t, 1.0, hwalk, face, glow_=0.0, **{q: v for q, v in him.items() if q != 'sweat'}) if hwalk else him11(c, xh, yh, sh, 1.0, t, face, None, glow_=0.0, **{q: v for q, v in him.items() if q != 'sweat'}))
        r = lit11(c, (xh - sh * .9, yh - sh * 1.35, xh + sh * .9, yh + sh * .2), dr, dark, None, 0, amb_, rim, ra, 4); hd, q = r['head'], r['r']
        if ph < .995: disc(c, hd[0], hd[1], q * .955); fillc(c, (.075, .080, .19), 1 - ph if ph > .02 else 1); f = {k: v for k, v in him.items() if k in ('mood', 'look', 'blink', 'talk', 'sweat')}; face11(c, hd[0], hd[1], q, t=t, **f); capdark11(c, hd[0], hd[1], q, 0, .86 * (1 - ph))
        return r
    def b(): lit11(c, (xl - sl * .95, yl - sl * 1.35, xl + sl * .95, yl + sl * .25), lambda c: (lwalk11(c, xl, yl, sl, t, lwalk, face, **{**UP5, **her}) if lwalk else lucy11(c, xl, yl, sl, t, facing=face, **{**UP5, 'stick': .25 * face, **her})), dark, None, 0, amb_, PINK if talks(t) > 0 or since(t, CLICKS, 9) < .35 else rim, .75 if talks(t) > 0 or since(t, CLICKS, 9) < .35 else ra, 4)
    with In11(c, cam): (a(), b()) if order == 0 else (b(), a())
# ================ down again ================
def n5_card(c, t, u, d): card11(c, u, t, 5)
def e_in(c, t, u, d):
    """It breathes in, the water goes down, and the low part is open."""
    q = A('e1', 10) - .1; k = ease((t - q + .2) / 1.4); lv = lerp(.93, .03, ease((u - .3) / (d * .62))); cam = (lerp(1330, 960, k), lerp(660, 800, k), lerp(.80, 1.12, k)); map11(c, t, cam, lv, 'night', breath=1.0 * ease(u / 2.5), flow=1.2, him=(2262, 552, 66), her=(2330, 552, 66), hph=0)
    X, Y = at11(cam, 765, 896); w = popt(t, A('e1', 13) - .1, .22, 1.8); label11(c, 'OPEN', X + 30, Y - 190, 92, w, INK, rgb('7BE0A0'), -.04, rim=False)
    v = t - A('e1', 15) + .1
    if v > 0: xx = lerp(-420, 230, ease(v / 1.0)); cloud11(c, xx, 215, 220, '3A4468'); cloud11(c, xx - 250, 150, 170, '4A5478'); (bolt11(c, xx + 30, 292, 120) if (v * 2.1) % 1 < .25 and v > .5 else None)
def e_first(c, t, u, d):
    """She walks past him. Her stick draws the first bit of the way."""
    k = u / d; cam = (lerp(1380, 1500, k), 760, 1.55); T_ = [S0('l37') - .02 + .45 * i for i in range(4)]; xl = lerp(1180, 1560, ease(k)); show11(c, 'crystal', cam, (), [pulse11(lerp(1180, 1560, ease((a - S0('l37') + .12) / d)) + 130, 1096, a, (.86, .90, 1.0), .75, reach=620) for a in T_], t, amb=(.020, .019, .050), lines=1.2); lpair11(c, t, cam, xl, 1118, 400, 1300, 1118, 385, dict(mood='happy', talk=talk('l37', t)), dict(mood='wide', look=(lerp(-.6, .8, ease(k)), 0)), lwalk=.9, order=0)
def e_close(c, t, u, d):
    q = S0('e2') - .1; c.set_source_rgb(*DARKB); c.paint(); dhim11(c, t, 680, 490, 198, .58, 0, .34, mood='calm' if t < q else 'wide', look=(.8, 0) if t < q else ((-.5, -.3) if (t * 1.3) % 1 < .5 else (.5, -.3)), blink=bl(t, .4), hands=((-1.0, 3.2), (1.0, 3.2)) if t < q else ((-1.5, 1.35), (1.5, 1.35)), bends=(1, -1) if t < q else (-1, 1)); dher11(c, t, 1290, 498, 194, goggles=0.0, mood='calm', talk=talk('l37', t), look=(-.6, 0), tilt=-.05)
def e_shut(c, t, u, d):
    """He closes them. Now there is really nothing."""
    c.set_source_rgb(*DARKB); c.paint(); q = A('l38', 2) + .05; k = 1 - ease((t - q - .5) / .7); eyes11(c, 960, 500, 215, t, mood='tired' if S0('l38') + .3 < t < q else 'calm', look=(0, 0), blink=1.0 if t > q else 0, a=k) if k > .01 else None
# ================ her clicks draw it ================
def e_tk(c, t, u, d):
    K = CLICKS[2:5]; k = ease((t - K[0] + .1) / (K[2] - K[0] + .9)); cam = (lerp(1430, 1500, k), lerp(985, 750, k), lerp(1.35, .725, k)); x, y = 1490, 1040; show11(c, 'hall', cam, (), [pulse11(x + 30, y, a, PINK, (.9, 1.2, 1.7)[i], reach=(700, 1300, 3000)[i], z=.32, v=(1500, 1500, 2300)[i]) for i, a in enumerate(K)], t, amb=(.016, .013, .040), lines=1.5)
    lpair11(c, t, cam, 1478, 1200, 215, 1372, 1200, 205, dict(mood='calm', talk=.6 if since(t, K) < .12 else 0, look=(.5, 0)), dict(mood='calm' if t < K[1] else 'shock' if t < K[2] else 'happy', blink=1.0)); X, Y = at11(cam, 1526, 1042); [tk11(c, X, Y, t - a, 1, 1.0 * cam[2] / .9) for a in K]
def back11(c, x, y, u, way=-1, s=1.0, word=True, col=(.86, .92, 1.0)):
    """What comes back of a click: thinner, and from the other side."""
    if not 0 <= u < .7: return
    a = 1 - ease((u - .35) / .35); [(c.new_path(), c.arc(x, y, (30 + 330 * w) * s, *((math.pi - .5, math.pi + .5) if way < 0 else (-.5, .5))), c.set_source_rgba(*col, .8 * a), c.set_line_width(7 * s), c.stroke()) for w in (u, u - .07) if w > 0]; (text(c, 'TK', x + way * 120 * s, y - 60 * s, 50 * s, mix((1, 1, 1), col, .5), stroke=8) if word and a > .5 else None)
def e_wall(c, t, u, d):
    a = CLICKS[5]; cam = (lerp(790, 760, u / d), 580, 1.16); show11(c, 'echo', cam, (), [pulse11(900, 690, a, PINK, 1.3, reach=1500, z=.30)], t, amb=(.018, .015, .045), lines=1.5); lpair11(c, t, cam, 960, 950, 400, 1190, 950, 385, dict(mood='calm', talk=.6 if 0 < t - a < .12 else 0, look=(-.7, 0)), dict(mood='calm', blink=1.0, look=(-.6, 0)), face=-1, order=0); X, Y = at11(cam, 860, 650); tk11(c, X, Y, t - a, -1, 1.2); X2, Y2 = at11(cam, 330, 560); back11(c, X2, Y2, t - a - .26, 1, 1.3); label11(c, 'WALL', X2 - 20, Y2 - 210, 72, popt(t, A('e3', 1) - .1), INK, PAPER, -.03, rim=False)
def e_hole(c, t, u, d):
    a = CLICKS[6]; cam = (lerp(2090, 2130, u / d), 580, 1.16); show11(c, 'echo', cam, (), [pulse11(1800, 690, a, PINK, 1.5, reach=2600, z=.30, v=1150)], t, amb=(.018, .015, .045), lines=1.6); lpair11(c, t, cam, 1720, 952, 400, 1500, 952, 385, dict(mood='calm', talk=.6 if 0 < t - a < .12 else 0, look=(.7, 0)), dict(mood='calm', blink=1.0, look=(.6, 0)), order=0); X, Y = at11(cam, 1820, 650); tk11(c, X, Y, t - a, 1, 1.2); X2, Y2 = at11(cam, 2290, 600); back11(c, X2, Y2, t - a - 1.15, -1, 1.1); label11(c, 'HOLE', X2, Y2 - 330, 72, popt(t, A('e3', 6) - .1), INK, PAPER, .03, rim=False)
def e_magic(c, t, u, d):
    q = A('e3', 21) - .15; wk = 0 if t < q else clamp((t - q) / (A('e3', 26) + .1 - q)) * 10; k = ease((t - q) / .6); z = lerp(lerp(1.42, 1.34, u / 3.5), 1.0, k)
    with Look(c, 960, lerp(600, 540, k), z): weeks11(c, t, wk, clamp((k - .45) / .4))
    label11(c, 'BLIND', 500, 220, 74, popt(t, A('e3', 18) - .08) * (1 - k), INK, PAPER, -.04, rim=False); label11(c, 'OR NOT', 1380, 220, 74, popt(t, A('e3', 19) - .05) * (1 - k), INK, PAPER, .04, rim=False); fact_tag(c, t, A('e3', 23), S0('e3') + 99, 'PLOS ONE, 2021', y=925)
def e_twenty(c, t, u, d):
    c.set_source_rgb(*DARKB); c.paint(); q = A('e3', 30) - .1; dhim11(c, t, 700, 510, 205, .50, 0, .40, mood='calm' if t < q else 'wide', look=(0, 0), blink=1.0 if t < q else 0, sweat=1 if t > q else 0); k = popt(t, A('e3', 28), .22, 1.7)
    if k > .03:
        with At(c, 1390, 470, k): disc(c, 0, 0, 205); fill_stroke(c, PAPER, 17); c.new_path(); c.move_to(0, 0); c.arc(0, 0, 168, -math.pi / 2, -math.pi / 2 + 2 * math.pi / 3 * (1 - .12 * ease((t - q) / 1.2))); c.close_path(); c.set_source_rgb(*rgb('FF8A5C')); c.fill(); [line(c, [(150 * math.cos(a), 150 * math.sin(a)), (172 * math.cos(a), 172 * math.sin(a))], 9, INK) for a in (i * math.pi / 6 for i in range(12))]; text(c, '20', 0, 48, 150, INK); text(c, 'MIN', 0, 108, 54, INK); rr(c, -26, -252, 52, 44, 8); fill_stroke(c, rgb('8A8FB0'), 11)
# ================ low one, you say ================
def e_low(c, t, u, d):
    """His own two clicks, and then he ducks all by himself."""
    K = CLICKS[7:9]; q = A('e4', 0) - .1; g = eas(t - K[0] + .16, q + .62 - K[0] + .16, 1180, 1590) if t < q + .62 else lerp(1590, 1800, clamp((t - q - .62) / 1.1)); du = ease((t - q) / .35) * (1 - ease((t - q - 1.35) / .3)); cam = (lerp(1520, 1690, ease(u / d)), 660, 1.40); y = 930
    show11(c, 'low2', cam, (), [pulse11(g if False else 1290, 560, a, GOLDL, 1.25, reach=1300, z=.30) for a in K], t, amb=(.024, .020, .050), lines=1.5); hd = (g + 40, y - 505 * (.80 - .30 * du))
    with In11(c, cam):
        lit11(c, (1880, 380, 2300, 1000), lambda c: lucy11(c, 2070, y, 440, t, mood='calm' if t < q + .5 else 'happy', facing=-1, look=(-.6, 0), stick=-.2, **UP5), .52, None, 0, DARKB, RIMB, .4, 4); wk = t < K[0] - .05 or t > q + .1; p = t * 7; dr = lambda c: him11(c, g, y, 505, 1.0, t, 1, None, glow_=0.0, mood='calm', look=(.4, 0), blink=1.0, talk=.7 if since(t, K) < .12 else 0, crouch=.92 * du, lean=.30 * du, feet=((.12 * math.cos(p), -.04 * max(0, math.sin(p))), (-.12 * math.cos(p), -.04 * max(0, -math.sin(p)))) if wk else None); r = lit11(c, (g - 420, 250, g + 460, 1010), dr, .52, None, 0, DARKB, GOLDL if since(t, K) < .5 else RIMB, .7 if since(t, K) < .5 else .4, 4); h, q_ = r['head'], r['r']; disc(c, h[0], h[1], q_ * .955); fillc(c, (.075, .080, .19)); face11(c, h[0], h[1], q_, t=t, mood='calm' if t < q + .5 else 'happy', look=(.4, 0), blink=1.0 if t < q + .5 else 0, talk=.7 if since(t, K) < .12 else 0); capdark11(c, h[0], h[1], q_, 0, .86)
    [tk11(c, *at11(cam, 1340, 590), t - a, 1, 1.15, GOLDL) for a in K]
def e_look(c, t, u, d): c.set_source_rgb(*DARKB); c.paint(); dhim11(c, t, 700, 500, 196, .48, 0, .40, mood='happy', look=(.4, 0), tilt=.05 * math.sin(t * 4)); dher11(c, t, 1280, 506, 194, goggles=0.0, mood='happy', talk=talk('l40', t), look=(-.6, 0), tilt=-.07, dark=.34)
# ================ the loud part ================
def falls11(c, t, x0, x1, y0, y1, ph=0.0, lx=1200, ly=560, a=1.0, seed=7, n=150):
    """The stream, now a waterfall. (lx, ly), ph: the light behind it."""
    R = random.Random(seed); g = cairo.LinearGradient(x0, 0, x1, 0); [g.add_color_stop_rgba(q, *col, al * a * (.55 + .45 * ph)) for q, col, al in ((0, (.14, .22, .44), .0), (.06, (.20, .32, .60), .72), (.5, (.30, .46, .78), .60), (.94, (.20, .32, .60), .72), (1, (.14, .22, .44), .0))]; c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    if ph > .02: c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); glow(c, lx, ly, 520, (.78, .88, 1.0), .75 * ph * a); c.restore()
    for i in range(n):
        x = R.uniform(x0 + 8, x1 - 8); L_ = R.uniform(120, 420); v = R.uniform(1500, 2500); y = (t * v + R.uniform(0, 4000)) % (y1 - y0 + L_) + y0 - L_; w = R.uniform(3, 11); b = math.exp(-((x - lx) ** 2 + (y + L_ / 2 - ly) ** 2) / 420 ** 2) * ph; al = (.13 + .20 * R.random() + .70 * b) * a; line(c, [(x, max(y0, y)), (x + R.uniform(-6, 6), min(y1, y + L_))], w, mix((.52, .68, .96), (1, 1, 1), .35 + .65 * b), min(1, al))
    for i in range(46): x = R.uniform(x0 - 60, x1 + 60); q = (t * R.uniform(.8, 1.7) + R.random()) % 1; disc(c, x + 40 * (q - .5), y1 - 90 * q * R.random(), R.uniform(14, 52) * (.5 + q)); fillc(c, (.80, .90, 1.0), .30 * (1 - q) * a * (.5 + .5 * ph))
def static11(c, t, a=.5, n=260):
    """Noise, as one sees it when one's eyes are shut."""
    R = random.Random(int(t * 30)); [(c.rectangle(R.uniform(0, W), R.uniform(0, H), R.uniform(6, 60), R.uniform(2, 5)), c.set_source_rgba(.86, .92, 1, R.uniform(.08, .5) * a), c.fill()) for _ in range(n)]
def fallroom11(c, t, cam, ph=0.0, lx=1200, ly=560, lamps=(), pulses=(), amb=(.022, .026, .060), noise=.16, beam=0.0): show11(c, 'falls', cam, list(lamps), pulses, t, amb=amb, lines=1.2, hum=((.70, .82, 1.0), noise * (.8 + .4 * random.Random(int(t * 30)).random())))
FX0, FX1 = 850, 1560      # where the water falls
def beam11(c, t, a=1.0, x0=300, y0=30, x1=560, y1=770, w0=46, w1=150):
    """The light of the moon, slanting down through the hole in the roof (room 'falls')."""
    if a < .01: return
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, .86, .92, 1, .62 * a); g.add_color_stop_rgba(1, .80, .88, 1, .22 * a); poly(c, [(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1), (x1 - w1, y1)]); c.set_source(g); c.fill(); oval(c, x1, y1, w1, 26); c.set_source_rgba(.86, .92, 1, .42 * a); c.fill(); R = random.Random(6)
    for i in range(34): q = (R.random() + t * .04 * R.uniform(.5, 1.5)) % 1; x = lerp(x0, x1, q) + R.uniform(-1, 1) * lerp(w0, w1, q) * .8; y = lerp(y0, y1, q); disc(c, x + 5 * math.sin(t + i), y, R.uniform(1.5, 4.5)); fillc(c, (1, 1, 1), a * (.4 + .5 * math.sin(t * 2 + i)) if math.sin(t * 2 + i) > -.6 else 0)
    oval(c, x0, y0 + 2, w0 * 1.5, 15); fillc(c, (.90, .95, 1), .9 * a)
def e_fall(c, t, u, d):
    """The little stream is not little, and it is in the way."""
    q = A('e5', 6) - .1; k = ease((t - q) / .9); cam = (lerp(740, 1080, k), lerp(700, 600, k), lerp(1.55, .92, k)); a = lerp(.35, 1.0, k); fallroom11(c, t, cam, noise=lerp(.10, .30, k)); x = 560
    lpair11(c, t, cam, x + 60, 790, 300, x - 130, 790, 288, dict(mood='calm' if t < q else 'flat', look=(.6, 0)), dict(mood='calm' if t < q else 'shock', blink=1.0 if t < q + .3 else 1.0))
    with In11(c, cam): falls11(c, t, FX0, FX1, -60, 1230, 0, a=a)
    static11(c, t, .55 * k); windword11(c, 'SHHHHHHH', 760, 330, 150, t, t - q - .05, (1, 1, 1), .02, -4, .86, 9, .05, 15) if t < q + 2.2 else None
def e_nothing(c, t, u, d):
    """She clicks, and the noise eats it."""
    K = CLICKS[9:11]; q = A('e5', 12) - .1; cam = (lerp(760, 800, u / d), 610, 1.45); fallroom11(c, t, cam, noise=.26); lpair11(c, t, cam, 590, 792, 400, 330, 792, 380, dict(mood='calm' if t < q - .4 else 'worry', talk=.6 if since(t, K) < .12 else 0, look=(.6, 0) if t < q else (.2 * math.sin(t * 5), -.2)), dict(mood='worry', blink=1.0 if t < q + .5 else 0, look=(.7, 0)))
    with In11(c, cam): falls11(c, t, FX0, FX1, -60, 1230, 0, a=1.0)
    static11(c, t, .7); X, Y = at11(cam, 650, 500); R = random.Random(int(t * 30))
    for a in K:
        v = t - a
        if 0 < v < .5:
            for i in range(26):      # the arc falls to pieces
                an = -.62 + 1.24 * i / 25; r = 40 + 420 * v; (disc(c, X + r * math.cos(an) + R.uniform(-60, 60) * v * 2, Y + r * math.sin(an) + R.uniform(-60, 60) * v * 2, 6 * (1 - v)), fillc(c, PINK, 1 - v * 2)) if R.random() > v * 1.6 else None
            text(c, 'TK', X + 150, Y - 70, 66 * (1 - v), mix((1, 1, 1), PINK, .4), stroke=9)
def e_cant(c, t, u, d): c.set_source_rgb(.03, .04, .09); c.paint(); static11(c, t, 1.0, 420); dher11(c, t, 640, 540, 210, goggles=0.0, mood='worry', talk=talk('l41', t) * 1.2, look=(.3, 0), tilt=.03 * math.sin(t * 22), hands=((-1.12, .18), (1.12, .18)), bends=(-1, 1), dark=.36); k = popt(t, S0('l41'), .14, 2.2); (text(c, "I CAN'T HEAR", 1370, 420, 128 * k, mix(rgb('FF9CC4'), (1, 1, 1), .2), stroke=17), text(c, 'A THING!', 1370, 560, 150 * k, mix(rgb('FF9CC4'), (1, 1, 1), .2), stroke=19)) if k > .03 else None
def e_me(c, t, u, d): c.set_source_rgb(.03, .04, .09); c.paint(); static11(c, t, 1.0, 420); sp = t < Z('e6', 1) + .1; dhim11(c, t, 1260, 540, 210, .42, 0, .45, mood='calm', blink=1.0, talk=(.4 + .6 * abs(math.sin(t * 13))) if sp else 0, look=(-.4, 0)); k = popt(t, S0('e6'), .14, 2.2); text(c, 'ME NEITHER!', 560, 470, 140 * k, SUN, stroke=18) if k > .03 else None
def e_see(c, t, u, d):
    """He opens his eyes. There is something in them."""
    c.set_source_rgb(.03, .04, .09); c.paint(); static11(c, t, .8 * (1 - ease((u - .4) / 1.2)), 300); q = A('e6', 6) - .12; op = t > q; k = ease((t - q) / .5); r = lerp(330, 370, ease(u / d)); x, y = 960, 470; glow(c, 1700, -80, 1200, MOONL, .34 * k); eyes11(c, x, y, r, t, mood='wide' if op else 'calm', look=(.55 * k, -.8 * k), blink=0 if op else 1.0)
    if op: lx, ly = .55 * k * .13, -.8 * k * .10; [(disc(c, x + r * (s_ * .36 + lx * 1.75), y + r * (.06 + ly * 1.9), r * .062 * out_back(k, 2)), fillc(c, (.90, .95, 1))) for s_ in (-1, 1)]
def e_roof(c, t, u, d):
    """A hole in the roof, and what comes in through it."""
    k = ease(u / d); cam = (lerp(620, 860, k), lerp(400, 600, k), lerp(1.75, .92, k)); a = ease((u + .1) / .5); fallroom11(c, t, cam, lamps=[lamp11(500, 660, .34, MOONL, .75 * a, 460), lamp11(320, 90, .40, MOONL, .55 * a, 300)], noise=.12)
    with In11(c, cam): beam11(c, t, a)
    lpair11(c, t, cam, 780, 792, 300, 700 - 40, 792, 288, dict(mood='flat', look=(-.3, 0)), dict(mood='shock', look=(-.8, -.9)), face=1, dark=.42)
    with In11(c, cam): falls11(c, t, FX0, FX1, -60, 1230, .10, 860, 500, a=.9)
def e_moon(c, t, u, d):
    """It looks in."""
    k = ease((u - .15) / 1.1); vgrad(c, [(0, '0B1650'), (1, '2A4C9C')], 0, H); R = random.Random(3); [(disc(c, R.uniform(360, 1560), R.uniform(60, 1000), R.uniform(1.5, 4)), fillc(c, (1, 1, 1), .35 + .5 * abs(math.sin(t * 1.4 + i)))) for i in range(70)]
    x, y = lerp(1330, 990, k), lerp(330, 480, k); glow(c, x, y, 640, (.86, .92, 1), .65); disc(c, x, y, 215); fill_stroke(c, MOON, 0); [(disc(c, x + dx * 215, y + dy * 215, q * 215), fillc(c, CRATER)) for dx, dy, q in ((-.55, -.42, .18), (.58, -.30, .14), (-.62, .40, .15), (.52, .52, .17), (.05, -.72, .12), (.0, .80, .10))]; bk = 1 if 1.35 < u < 1.47 else 0
    for s_ in (-1, 1): ex, ey = x + s_ * 74 - 10, y - 4; (line(c, [(ex - 24, ey), (ex + 24, ey)], 13, rgb('4A5488')) if bk else (oval(c, ex, ey, 19, 27), fillc(c, '3A4478'), disc(c, ex + 6, ey - 9, 6), fillc(c, (1, 1, 1))))
    c.new_path(); c.arc(x - 10, y + 44, 44, math.pi * .2, math.pi * .8); c.set_source_rgb(*rgb('3A4478')); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.rectangle(-20, -20, W + 40, H + 40); n = 26; P = [(960 + (560 + 46 * math.sin(i * 2.3) + 30 * math.sin(i * 4.1)) * math.cos(i * 2 * math.pi / n), 520 + (420 + 38 * math.sin(i * 3.1 + 1)) * math.sin(i * 2 * math.pi / n)) for i in range(n)][::-1]; m = [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*m[-1]); [c.curve_to(lerp(m[i - 1][0], P[i][0], .6), lerp(m[i - 1][1], P[i][1], .6), lerp(m[i][0], P[i][0], .6), lerp(m[i][1], P[i][1], .6), *m[i]) for i in range(n)]; c.close_path(); g = cairo.RadialGradient(960, 520, 420, 960, 520, 1000); g.add_color_stop_rgb(0, *rgb('39406E')); g.add_color_stop_rgb(.35, *rgb('151836')); g.add_color_stop_rgb(1, *DARKB); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for i, (x0, L_, bnd) in enumerate(((520, 190, 30), (640, 120, -20), (1330, 160, -30), (1430, 230, 24), (900, 80, 10))): sw = 10 * math.sin(t * 1.3 + i); y0 = 520 - 420 * math.sqrt(max(0, 1 - ((x0 - 960) / 590) ** 2)) - 20; line(c, [(x0, y0), (x0 + bnd * .5 + sw * .4, y0 + L_ * .5), (x0 + bnd + sw, y0 + L_)], 8, rgb('1C3A3A')); [leaf11(c, x0 + bnd * q + sw * q + s_ * 16, y0 + L_ * q, 17, .8 * s_ + .4, '2F6A54') for q in (.35, .6, .85) for s_ in (-1, 1)]
def e_get(c, t, u, d):
    """So he goes and gets some."""
    q = A('e7', 22) - .15; k = ease((t - q) / 1.5); x = lerp(330, 556, k); cam = (lerp(560, 600, ease(u / d)), 560, lerp(1.28, 1.42, ease(u / d))); ph = 0; fallroom11(c, t, cam, lamps=[lamp11(520, 660, .34, MOONL, .85, 480), lamp11(320, 90, .40, MOONL, .55, 300)], noise=.09); wk = 1.0 if 0 < k < 1 else 0
    lit_ = ease((x - 400) / 130); lpair11(c, t, cam, 860, 792, 390, x, 792, 380, dict(mood='flat', look=(-.6, 0)), dict(mood='calm' if t < q else 'happy' if k > .9 else 'calm', look=(.6, -.9) if k < .9 else (-.2, -1.0)), dark=lerp(.50, .28, lit_), hwalk=wk * .9)
    with In11(c, cam): beam11(c, t, 1.0); falls11(c, t, FX0 + 60, FX1, -60, 1230, .08, 900, 500, a=.8)
def e_fill(c, t, u, d):
    """It fills him up."""
    ph = ph11(t); v = t - T_FULL; z = lerp(1.0, 1.12, ease(u / 2.4)) if v < 0 else 1.12 - .06 * ease(v / .5); cam = (620, 600, 1.9); fallroom11(c, t, cam, lamps=[lamp11(520, 560, .30, MOONL, .5 + 1.1 * ph, 460 + 420 * ph), lamp11(620, 520, .30, (.86, .92, 1.0), 1.2 * ph, 800)], amb=mixt((.022, .026, .060), (.12, .14, .28), ph), noise=.07 * (1 - ph)); x, y = 900, 560
    g = cairo.LinearGradient(300, -60, x, y + 500); g.add_color_stop_rgba(0, .88, .94, 1, .60); g.add_color_stop_rgba(1, .84, .91, 1, .16); poly(c, [(420, -40), (760, -40), (1330, H + 40), (520, H + 40)]); c.set_source(g); c.fill()
    lit11(c, (1000, 0, 1920, 1080), lambda c: lb11(c, 1500, 560, 165, t, goggles=0, mood='calm' if ph < .75 else 'happy', look=(-.7, -.1), tilt=-.04), lerp(.66, .04, ph), None, 0, DARKB, (.8, .9, 1), .35 * ph, 4)
    if v > 0: [(poly(c, [(x + math.cos(a) * 250, y + math.sin(a) * 250), (x + math.cos(a - .05) * 1500, y + math.sin(a - .05) * 1500), (x + math.cos(a + .05) * 1500, y + math.sin(a + .05) * 1500)]), c.set_source_rgba(.9, .95, 1, .14 * min(1, v * 4)), c.fill()) for a in (i * 2 * math.pi / 14 + t * .25 for i in range(14))]
    with Cam(c, z, x, y):
        hb11(c, x, y, 215, t, ph, 1.5, mood='calm' if ph < .5 else 'happy', look=(-.3, -.9), tilt=-.06, hands=((-1.7, 1.3), (1.7, 1.3)) if ph > .4 else None, bends=(-1, 1) if ph > .4 else (1, -1)) if ph > .02 else dhim11(c, t, x, y, 215, .36, 0, .5, mood='calm', look=(-.3, -.9), tilt=-.06)
    R = random.Random(5); [(lambda q, an: stamp11(c, 'star', x + math.cos(an) * (lerp(620, 150, q)), y + math.sin(an) * lerp(620, 150, q), 10 + 14 * q, math.sin(math.pi * q) * clamp((t - T_FILL) * 3) * (1 if v < .1 else 0)))((t * R.uniform(.6, 1.1) + R.random()) % 1, R.uniform(-2.8, -.9)) for _ in range(46)]
    if v > 0: wash(c, (1, 1, 1), .75 * (1 - ease(v / .35))) if v < .35 else None
# ================ and now he really goes first ================
def e_hand(c, t, u, d):
    """An orange mitten and a hand without a glove."""
    cam = (900, 640, 2.0); fallroom11(c, t, cam, lamps=[lamp11(760, 420, .30, (.86, .92, 1.0), 1.4, 760)], amb=(.12, .14, .28), noise=0); glow(c, 420, 120, 900, MOONL, .45); k = ease(u / .42); q = clamp((u - .42) / .15); xm, xh = lerp(520, 900, k), lerp(1500, 1090, k); y = 560 + 8 * math.sin(t * 6) * (q > .9)
    def arm(c, x0, x1, col, cuff): line(c, [(x0, y + 150), (x1, y)], 236, INK); line(c, [(x0, y + 150), (x1, y)], 194, col); line(c, [(x1 + (30 if x0 < x1 else -30) * 0 - 6, y - 104), (x1 + 6, y + 104)], 66, INK); line(c, [(x1 - 6, y - 102), (x1 + 6, y + 102)], 38, cuff)
    arm(c, W + 200, xh + 150, rgb(SUIT), rgb(SUIT_D)); oval(c, xh, y, 128, 104, -.1); fill_stroke(c, rgb(SKL), 17); [line(c, [(xh - 40 - 6 * i, y - 66 + 44 * i), (xh - 150, y - 72 + 46 * i)], 50, INK) for i in range(4)]; [line(c, [(xh - 40 - 6 * i, y - 66 + 44 * i), (xh - 150, y - 72 + 46 * i)], 32, rgb(SKL)) for i in range(4)]
    arm(c, -200, xm - 190, TEAL, PAPER); rr(c, xm - 170, y - 118, 300, 236, 110); fill_stroke(c, EMBER, 18); oval(c, xm + 30, y - 122, 96, 48, .25); fill_stroke(c, EMBER, 18)
    [line(c, [(990 + 190 * math.cos(a), 545 + 190 * math.sin(a)), (990 + 250 * math.cos(a), 545 + 250 * math.sin(a))], 13, (1, 1, 1), 1 - ease((u - .45) / .5)) for a in (-2.4, -1.9, -1.4, -.9, -.5)] if .42 < u < 1 else None
def _cross11(t): return clamp((t - (A('e8', 4) - .10)) / (S1('e9') + .45 - A('e8', 4) + .10))      # how far they are on the ledge behind the water, 0..1
def e_go(c, t, u, d):
    """Behind the waterfall is a dry ledge, and he is the light in it."""
    ph = ph11(t); w = _cross11(t); x = lerp(700, 1760, w); cam = (lerp(1090, 1260, ease(u / d)), 590, lerp(.94, 1.06, ease(u / d))); fallroom11(c, t, cam, lamps=[lamp11(x + 10, 540, .24, (.84, .91, 1.0), 1.55 * ph, 640)], amb=(.055, .068, .16), noise=.05); pair5(c, t, cam, x, ph)
    with In11(c, cam): beam11(c, t, .55); falls11(c, t, FX0, FX1, -60, 1230, ph, x, 540, a=.80)
def pair5(c, t, cam, x, ph, wk=.95, s=330):
    y = 792; rim = (.86, .92, 1.0); xl = x - 210
    with In11(c, cam):
        lit11(c, (xl - 320, 400, xl + 330, 860), lambda c: lucy11(c, xl, y + 2, s * 1.02, t, feet=((.12 * math.cos(t * 7 * wk), -.05 * max(0, math.sin(t * 7 * wk))), (-.12 * math.cos(t * 7 * wk), -.05 * max(0, -math.sin(t * 7 * wk)))) if wk else None, hands=((-.16, .17), (.30, .03)), mood='happy' if ph > .3 else 'calm', look=(.5, 0), stick=None, sway=1, **UP5), lerp(.55, .06, ph), None, 0, DARKB, rim, .3 * ph + .2, 4)
        r = hwalk11(c, x, y, s, t, ph, wk, 1, mood='happy' if ph > .5 else 'calm', look=(.6, 0), arms=((-.32, .05), (.24, .02)), glow_=1.3) if wk else him11(c, x, y, s, ph, t, 1, None, mood='happy', look=(.4, 0), hands=((-.32, .05), (.17, .13)))
def e_minute(c, t, u, d):
    """It only has to last as far as the other side."""
    ph = ph11(t); w = _cross11(t); x = lerp(700, 1760, w); cam = (lerp(1470, 1620, ease(u / d)), 600, lerp(1.10, 1.36, ease(u / d))); fallroom11(c, t, cam, lamps=[lamp11(x + 10, 540, .24, (.84, .91, 1.0), 1.55 * ph ** .8, 640)], amb=mixt((.020, .024, .056), (.055, .068, .16), ph), noise=lerp(.12, .05, ph)); pair5(c, t, cam, x, ph)
    with In11(c, cam): falls11(c, t, FX0, FX1, -60, 1230, ph, x, 540, a=.80)
def e_turn(c, t, u, d):
    """Dark again. Two clicks, and there is the way out."""
    K = CLICKS[11:13]; k = ease(u / d); cam = (lerp(1980, 2080, k), 590, lerp(1.30, 1.18, k)); show11(c, 'echo', cam, (), [pulse11(1820, 690, a, PINK, (1.1, 1.6)[i], reach=2600, z=.30, v=1300) for i, a in enumerate(K)], t, amb=(.016, .014, .040), lines=1.6); q = t > S0('l42') - .1; lpair11(c, t, cam, lerp(1720, 1830, ease((t - S0('l42') + .1) / 1.4)), 952, 400, lerp(1470, 1500, k), 952, 385, dict(mood='happy' if q else 'calm', talk=.6 if since(t, K) < .12 else talk('l42', t), look=(-.5, 0) if q and t < S1('l42') + .1 else (.6, 0)), dict(mood='happy' if q else 'calm', look=(.6, 0), blink=1.0), lwalk=.8 if q and t > S1('l42') else 0, order=0); X, Y = at11(cam, 1830, 650); [tk11(c, X, Y, t - a, 1, 1.2) for a in K]; fade_out(c, u, d, .4)
SHOTS_E = [(CS[5], n5_card), (s_('e1') - .10, e_in), (s_('l37') - .14, e_first), (A('l37', 5) - .14, e_close), (s_('l38') - .14, e_shut), (CLICKS[2] - .12, e_tk), (CLICKS[5] - .10, e_wall), (CLICKS[6] - .10, e_hole), (A('e3', 11) - .14, e_magic), (A('e3', 28) - .14, e_twenty),
           (CLICKS[7] - .16, e_low), (s_('l40') - .14, e_look), (s_('e5') - .12, e_fall), (A('e5', 10) - .14, e_nothing), (s_('l41') - .14, e_cant), (s_('e6') - .10, e_me), (A('e6', 4) - .50, e_see), (s_('e7') - .16, e_roof), (A('e7', 6) - .14, e_moon), (A('e7', 13) - .16, e_get), (T_FILL - .06, e_fill),
           (s_('e8') - .12, e_hand), (A('e8', 4) - .10, e_go), (s_('e9') - .12, e_minute), (CLICKS[11] - .14, e_turn)]
NOHUD = ('n5_card',)
