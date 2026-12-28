"""Views for Long 8 that are not rooms: the globe with one hut at each end, the trip straight down through the planet, the curve on which the sun goes under and comes back (big, and small in the corner of the picture), the chapter card that cannot get past 1,
shadow puppets on a wall, papers and photos."""
from poleroom import *
import datetime
# ---------------- days ----------------
D0 = datetime.date(2027, 3, 22)                       # day 0: the sun goes down at the South Pole; day 183: it comes up
def date8(d): return D0 + datetime.timedelta(days=int(math.floor(d)))
MON = ('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC')
def dlabel(d): q = date8(d); return MON[q.month - 1], str(q.day)
def depth8(d): return -math.sin(2 * math.pi * (d - 0.0) / 366.0)      # -1 deepest night at the South Pole, 0 on the horizon

# ---------------- the globe ----------------
LAND8 = (  # rough shapes, longitude and latitude, enough to read as Earth
 ((-168, 66), (-140, 70), (-95, 72), (-80, 63), (-65, 60), (-55, 50), (-70, 43), (-80, 30), (-97, 26), (-105, 20), (-88, 15), (-78, 8), (-95, 17), (-115, 30), (-125, 45), (-135, 58), (-160, 58)),
 ((-78, 8), (-60, 10), (-35, -6), (-40, -22), (-58, -36), (-68, -54), (-74, -45), (-71, -20), (-81, -5)),
 ((-10, 36), (10, 37), (32, 31), (43, 12), (51, 11), (40, -5), (35, -22), (20, -35), (12, -18), (9, 4), (-8, 5), (-17, 15)),
 ((-9, 37), (-2, 48), (8, 55), (22, 70), (60, 70), (100, 77), (140, 72), (178, 67), (160, 60), (140, 52), (122, 38), (120, 24), (106, 10), (98, 16), (80, 8), (72, 20), (56, 26), (36, 36), (22, 38), (14, 44)),
 ((114, -22), (130, -12), (142, -11), (153, -27), (146, -39), (130, -32), (115, -34)),
 ((-52, 60), (-20, 70), (-20, 82), (-50, 82), (-70, 77)))
def globe8(c, x, y, r, t=0.0, spin=0.0, sun=0.0, lat=0.0, day=1.0, rot=0.0, huts=1.0, who=(1, 1), lit=(1, 0), extra=None, lw=.018, cap=1.0):
    """The Earth from the side, North Pole on top. sun: angle the light comes from (0 right, pi/2 above in screen terms is -pi/2); lat: how far the light leans to the north (+) or south (-), in parts of the radius; huts: size of the two huts."""
    with At(c, x, y, r, rot):
        glow(c, 0, 0, 1.34, rgb('8FD0FF'), .42); disc(c, 0, 0, 1); c.set_source_rgb(*rgb('2F8FD0')); c.fill(); c.save(); disc(c, 0, 0, 1); c.clip(); disc(c, -.25, -.25, 1.0); fillc(c, '4CB0E6', .55)
        for P in LAND8:
            pts = []
            for (a0, b0), (a1, b1) in zip(P, P[1:] + P[:1]):
                for i in range(5): v = i / 5; lo, la = math.radians(lerp(a0, a1, v) + spin), math.radians(lerp(b0, b1, v)); z = math.cos(la) * math.cos(lo); X, Y = math.cos(la) * math.sin(lo), -math.sin(la); pts.append((X, Y, z))
            if sum(q[2] for q in pts) / len(pts) < -.25: continue
            pts = [(X, Y) if z > 0 else (X / max(.05, math.hypot(X, Y)) * 1.02, Y / max(.05, math.hypot(X, Y)) * 1.02) for X, Y, z in pts]; poly(c, pts); fillc(c, '7CC46A'); poly(c, pts); c.set_source_rgba(*rgb('3E8A4A'), .55); c.set_line_width(.016); c.stroke()
        oval(c, 0, -1.02, .40 * cap, .17 * cap); fillc(c, 'F4FAFF'); sv(c, 'M-.62 1.1 C-.62 .90 -.40 .80 0 .79 C.40 .80 .62 .90 .62 1.1 Z'); fillc(c, 'FFFFFF')
        # night
        if day < .999 or True:
            s_ = 1 if math.cos(sun) > 0 else -1; c.save(); c.rotate(-s_ * math.atan2(lat, 1)); [(c.rectangle(-2 if s_ > 0 else off, -2, 2 - off if s_ > 0 else 2, 4), c.set_source_rgba(.02, .03, .14, al), c.fill()) for off, al in ((-.05, .30), (.05, .34), (.13, .34))]; c.restore()
        c.restore(); disc(c, 0, 0, 1); c.set_source_rgb(*INK); c.set_line_width(lw * 1.6); c.stroke()
        if huts > .02:
            with light_('day8'):
                if who[0]: hut_out(c, 0, -.985, .30 * huts, 'june', t, win=1 - lit[0], snow_=0, smoke_=0, lw=.032)
                if who[1]: c.save(); c.rotate(math.pi); hut_out(c, 0, -.985, .30 * huts, 'him', t, win=1 - lit[1], snow_=0, smoke_=0, lw=.032); c.restore()
        if extra: extra(c)
def space8(c, t, turn=0.0, col=('04061A', '0A1038', '141C58')):
    c.set_source_rgb(*rgb(col[0])); c.paint(); glow(c, 960, 560, 1200, rgb(col[2]), .9); c.save(); c.translate(960, 540); c.rotate(turn); c.set_source_surface(starfield(5), -1500, -1500); c.paint_with_alpha(.9); c.restore()

# ---------------- straight down ----------------
ROCK, HOT = ('6A5A78', '564866', '453A58'), ('8A2E3A', 'C8402E', 'F0702A', 'FFB03A', 'FFF0A8')
def trip8(c, t, p, him=None, her=None):
    """Straight down from his floor to hers. p 0..1. The middle of the Earth is at p = .5: there the picture turns over, because from there on it is up."""
    L_ = 9000.0; y0 = p * L_; rot = math.pi * ease((p - .455) / .09); half = L_ / 2
    # depth (in pixels from his floor) of each layer, the same from both sides except the top: ice and rock here, ocean and thin ice there
    A_ = [(0, 'E9F4FF'), (150, 'BFE0F8'), (520, '8CC0EA'), (900, '5C96D0'), (1080, ROCK[0]), (1500, ROCK[1]), (1950, ROCK[2]), (2350, HOT[0]), (2850, HOT[1]), (3400, HOT[2]), (3950, HOT[3]), (4350, HOT[4])]
    B_ = [(L_, 'E9F4FF'), (L_ - 130, '7CD0E0'), (L_ - 500, '3AA0C4'), (L_ - 1050, '1F6E9C'), (L_ - 1650, '12406E'), (L_ - 1900, ROCK[2]), (L_ - 2250, ROCK[1]), (L_ - 2450, HOT[0]), (L_ - 2850, HOT[1]), (L_ - 3400, HOT[2]), (L_ - 3950, HOT[3]), (L_ - 4350, HOT[4])]
    c.save(); c.translate(960, 540); c.rotate(rot); c.translate(-960, -y0)
    c.rectangle(-900, -900, 3800, 900); c.set_source_rgb(*rgb('0A1236')); c.fill()
    for lst, sg in ((A_, 1), (B_, -1)):
        for i, (y, col) in enumerate(lst):
            if abs(y - y0) > 6000: continue
            yy = y; c.save(); c.rectangle(-1000, 0 if sg > 0 else half, 4000, half); c.clip(); c.new_path(); c.move_to(-900, yy); [c.line_to(x, yy + (0 if i == 0 else 16 * math.sin(x / 130 + i * 2.1) + 7 * math.sin(x / 47 + i))) for x in range(-900, 2900, 40)]; c.line_to(2900, yy + sg * 6000); c.line_to(-900, yy + sg * 6000); c.close_path(); fillc(c, col); c.restore()
    R = random.Random(7)
    def vis(y): return abs(y - y0) < 1250
    for i in range(46):      # air bubbles and old snow in the ice
        y = R.uniform(60, 1040); x = R.uniform(-300, 2300)
        if vis(y): disc(c, x, y, R.uniform(4, 17)); fillc(c, (1, 1, 1), .5)
    for i in range(70):      # stones, some with a fossil
        k = R.random(); y = R.uniform(1110, 2300) if i < 48 else L_ - R.uniform(1940, 2380); x = R.uniform(-300, 2300); s = R.uniform(18, 62)
        if vis(y): oval(c, x, y, s, s * R.uniform(.5, .8), R.uniform(-.6, .6)); fillc(c, ROCK[i % 3] if y < 1500 or y > half else '332A46', .9)
    if vis(1360): bone8(c, 1430, 1360, 210)
    if vis(1720): ammon8(c, 430, 1720, 120)
    for i in range(60):      # sparks in the hot part
        y = half + R.uniform(-2100, 2100); x = R.uniform(-300, 2300) + 30 * math.sin(t * 2 + i); s = R.uniform(8, 34)
        if vis(y): disc(c, x, y + 22 * math.sin(t * 3 + i * 2), s); fillc(c, HOT[3 + i % 2] if abs(y - half) < 1500 else HOT[2], .55)
    if vis(half):
        glow(c, 960, half, 1500, rgb('FFFFFF'), .95); 
        with At(c, 960, half, 1.0, -rot): rr(c, -330, -110, 660, 200, 26); fill_stroke(c, rgb('3AA56C'), 14); text(c, 'CENTER OF THE EARTH', 0, -26, 62, PAPER); text(c, 'POPULATION 0', 0, 50, 58, SUN)
    for i in range(16):      # the sea on her side
        y = L_ - R.uniform(260, 1500); x = R.uniform(-200, 2100) + (t * R.choice((-60, 60, 90))) % 400; s = R.uniform(34, 70)
        if vis(y):
            with At(c, x, y, 1, math.pi, R.choice((1, -1))): fish_(c, 0, 0, s, rgb(R.choice(('FFC83A', 'FF8A6A', '9FE0E6', 'F2A0C0'))))
    if vis(L_ - 950):
        with At(c, 1180 - 60 * math.sin(t * .5), L_ - 950, 1, math.pi): whale8(c, 0, 0, 620, t)
    for i in range(60):
        y = L_ - R.uniform(150, 1600); x = R.uniform(-300, 2300)
        if vis(y): disc(c, x, y + (t * 40 * R.uniform(.5, 1)) % 60, R.uniform(3, 11)); fillc(c, (1, 1, 1), .35)
    c.restore()
    if p < .2 and him: c.save(); c.translate(960, 540); c.translate(-960, -y0); c.rectangle(-900, -3000, 3800, 3000); c.clip(); him(c); c.restore()      # his floor is y = 0 here
    if p > .8 and her: c.save(); c.translate(0, 540 - (L_ - y0)); c.rectangle(-900, -3000, 3800, 3000); c.clip(); her(c); c.restore()      # upright: her floor comes from above
def bone8(c, x, y, s):
    with At(c, x, y, s): [curve(c, f'M{-.5 + i * .13:.2f} -.05 C{-.52 + i * .13:.2f} .10 {-.46 + i * .13:.2f} .26 {-.36 + i * .13:.2f} .30', .035, 'F0E2C4') for i in range(6)]; curve(c, 'M-.62 0 C-.2 -.12 .2 -.10 .42 .02', .055, 'F0E2C4'); sv(c, 'M.38 -.08 C.52 -.24 .84 -.18 .92 0 L.60 .10 C.48 .12 .38 .06 .38 -.08 Z'); fillc(c, 'F0E2C4'); disc(c, .58, -.05, .04); fillc(c, ROCK[1]); [sv(c, f'M{.64 + i * .07:.2f} .08 L{.67 + i * .07:.2f} .14 L{.70 + i * .07:.2f} .06 Z') or fillc(c, 'F0E2C4') for i in range(4)]
def ammon8(c, x, y, s):
    with At(c, x, y, s): P = [(.05 * a * math.cos(a), .05 * a * math.sin(a)) for a in [i * .3 for i in range(66)]]; line(c, P, .13, rgb('F0E2C4')); line(c, P, .03, rgb(ROCK[1]))
def whale8(c, x, y, s, t=0.0):
    with At(c, x, y, s, .03 * math.sin(t)):
        w = .05 * math.sin(t * 2.2); sv(c, f'M.50 -.02 C.44 -.22 .10 -.26 -.14 -.18 C-.30 -.13 -.40 -.06 -.48 {-.02 + w:.3f} L-.62 {-.13 + w:.3f} L-.60 {.0 + w:.3f} L-.62 {.10 + w:.3f} L-.48 {.03 + w:.3f} C-.30 .14 .20 .22 .42 .10 C.48 .06 .51 .02 .50 -.02 Z'); fill_stroke(c, rgb('5C86C8'), .016); sv(c, 'M.49 .03 C.30 .06 0 .10 -.20 .08 C0 .20 .30 .20 .44 .09 Z'); fillc(c, 'E6F0FA'); disc(c, .34, -.03, .016); fillc(c, INK); curve(c, 'M.49 .03 C.40 .05 .34 .06 .26 .05', .010, INK); sv(c, 'M.10 .10 C.06 .22 -.04 .26 -.12 .25 C-.06 .20 -.02 .14 .0 .10 Z'); fill_stroke(c, rgb('4A70B0'), .014)

# ---------------- the curve of the sun ----------------
def ucurve(x, y, w, h, n=90): return [(x - w / 2 + w * i / n, y + h * math.sin(math.pi * i / n)) for i in range(n + 1)]
def under8(c, t, d, k=1.0, x=960, y=430, w=1300, h=430, names=1.0, both=0.0, a=1.0):
    """The big one: a horizon, the hut on it, and the sun on its way underneath. d: day (0 sunset .. 183 sunrise); names 0..1: how many months are written."""
    P = ucurve(x, y, w, h); m = int(clamp(d / 183) * 90)
    c.rectangle(0, y, W, H - y); g = cairo.LinearGradient(0, y, 0, H); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, '2A3C7E'), (.5, '182456'), (1, '0C1236'))]; c.set_source(g); c.fill(); line(c, [(0, y), (W, y)], 12, INK); line(c, [(0, y - 3), (W, y - 3)], 6, rgb('DCEBFF'))
    c.set_dash([4, 22]); line(c, P, 8, (1, 1, 1), .34); c.set_dash([])
    if m > 0: line(c, P[:m + 1], 13, rgb('FF9A3E'), .95)
    for i, nm in enumerate(('MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER')):
        k_ = popk(names * 7.6 - i, .7)
        if k_ > .02: px, py = P[int(90 * i / 6)]; dx = (-118, -112, -84, 0, 84, 124, 118)[i]; dy = (-52, 34, 62, 74, 62, 34, -52)[i]; text(c, nm, px + dx, py + dy + 16, 52 * k_, SUN if i in (0, 6) else rgb('B9C6F2'), stroke=9)
    px, py = P[min(90, max(0, int(clamp(d / 183) * 90)))]; v = clamp(d / 183) * 90; j = min(89, int(v)); px, py = lerp(P[j][0], P[j + 1][0], v - j), lerp(P[j][1], P[j + 1][1], v - j); glow(c, px, py, 150, rgb('FFC25A'), .8); disc(c, px, py, 44); fill_stroke(c, rgb('FFE9A0'), 8); return px, py
def gauge8(c, d, x=1716, y=66, a=1.0, sun2=False):
    """The small one, top right: how far the sun is under the floor of his world."""
    if a < .01: return
    c.push_group(); w, h = 236, 40; rr(c, x - w / 2 - 34, y - 32, w + 68, 92, 34); c.set_source_rgba(*INK, .84); c.fill(); P = ucurve(x, y - 6, w, h, 40); line(c, [(x - w / 2 - 16, y - 6), (x + w / 2 + 16, y - 6)], 4, rgb('DCEBFF')); c.set_dash([2, 9]); line(c, P, 4, (1, 1, 1), .45); c.set_dash([])
    v = clamp(d / 183, -.06, 1.06); 
    if v < 0: px, py = x - w / 2 + v * w * .6, y - 6 + v * 260
    elif v > 1: px, py = x + w / 2 + (v - 1) * w * .6, y - 6 - (v - 1) * 260
    else: q = v * 40; j = min(39, int(q)); px, py = lerp(P[j][0], P[j + 1][0], q - j), lerp(P[j][1], P[j + 1][1], q - j); line(c, P[:j + 1] + [(px, py)], 5, rgb('FF9A3E'), .9)
    glow(c, px, py, 32, rgb('FFC25A'), .8); disc(c, px, py, 11); fill_stroke(c, rgb('FFE9A0'), 4); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def hud8(c, lab, d, a=1.0, col=SUN):
    """NIGHT 1 | JUN 21 on the left."""
    if a < .01: return
    c.push_group(); m, n = dlabel(d); w1, w2, w3 = tw(lab, 40), tw(m, 40), tw('88', 40); wd = 34 + w1 + 54 + w2 + 12 + w3 + 32; rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .84); c.fill(); x = 76; text(c, lab, x, 82, 40, col, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, m, x, 82, 40, PAPER, align='l'); text(c, n, x + w2 + 12, 82, 40, PAPER, align='l'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)

# ---------------- NIGHT 1, again ----------------
def digit8(c, n, x, y, size, a=1.0):
    g = cairo.LinearGradient(0, y - size * .78, 0, y + size * .05); [g.add_color_stop_rgb(q, *rgb(col)) for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]; text(c, n, x, y, size, source=g, stroke=size * .075)
def card8(c, t, u, d, bg, kind='plain', month='', n0='1', n1='2', x=960, y=470):
    """NIGHT over a number in a round counter, like the one that counts miles in an old car. kind: plain; try (it starts to turn to 2 and drops back); frost; snow; tired; turn (at last)."""
    bg(c); k = popk(u, .30, 1.3); sh = 0
    with Cam(c, max(.02, k), x, y, dy=-6):
        text(c, 'NIGHT', x, y - 150, 170, PAPER, stroke=24, track=8); W_, H_ = 330, 360; x0, y0 = x - W_ / 2, y - 100
        rr(c, x0 - 22, y0 - 22, W_ + 44, H_ + 44, 56); fill_stroke(c, rgb('3C4468'), 14); rr(c, x0, y0, W_, H_, 38); fill_stroke(c, rgb('1C2246'), 10); c.save(); rr(c, x0 + 5, y0 + 5, W_ - 10, H_ - 10, 34); c.clip()
        v = 0.0
        if kind == 'try': v = .62 * ease((u - .34) / .34) if u < .74 else .62 * (1 - out_cubic((u - .74) / .13)) if u < .87 else -.05 * math.exp(-(u - .87) * 12) * math.cos((u - .87) * 44)
        if kind == 'turn': v = .55 * ease((u - .30) / .30) if u < .62 else .55 - .12 * math.sin((u - .62) / .26 * math.pi) if u < .88 else lerp(.55, 1, out_back((u - .88) / .30, 1.8))
        if kind == 'tired': v = .10 * math.sin(max(0, u - .4) * 7) * math.exp(-max(0, u - .4) * 1.4)
        yy = y0 + H_ * .84; digit8(c, n0, x, yy - v * H_, 330); digit8(c, n1, x, yy + (1 - v) * H_, 330); g = cairo.LinearGradient(0, y0, 0, y0 + H_); [g.add_color_stop_rgba(p, .02, .03, .12, q) for p, q in ((0, .62), (.22, 0), (.78, 0), (1, .62))]; c.set_source(g); c.paint(); c.restore(); rr(c, x0, y0, W_, H_, 38); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
        if month: text(c, month, x, y + (400 if kind == 'frost' else 356), 62, rgb('C9D6FF'), stroke=12, track=4)
        if kind == 'frost': frostcard8(c, x0 - 22, y0 - 22, W_ + 44, H_ + 44)
        if kind == 'snow': sv(c, 'M0 0'); snowcap8(c, x0 - 34, y0 - 26, W_ + 68, 74); snowcap8(c, x - 330, y - 290, 660, 40, 5)
def frostcard8(c, x, y, w, h):
    R = random.Random(8)
    for i in range(30):
        e = R.randrange(4); px, py = [(x + w * R.random(), y), (x + w * R.random(), y + h), (x, y + h * R.random()), (x + w, y + h * R.random())][e]; a = math.atan2(y + h / 2 - py, x + w / 2 - px) + R.uniform(-.6, .6); L_ = R.uniform(50, 150); qx, qy = px + L_ * math.cos(a), py + L_ * math.sin(a); line(c, [(px, py), (qx, qy)], 5, (.90, .97, 1), .92); [line(c, [(lerp(px, qx, v), lerp(py, qy, v)), (lerp(px, qx, v) + L_ * .24 * math.cos(a + s * .8), lerp(py, qy, v) + L_ * .24 * math.sin(a + s * .8))], 4, (.90, .97, 1), .85) for v in (.4, .68) for s in (-1, 1)]
    for i in range(13): px = x + 14 + (w - 28) * i / 12; L_ = 26 + 44 * R.random(); sv(c, f'M{px - 9:.1f} {y + h:.1f} L{px + 9:.1f} {y + h:.1f} L{px:.1f} {y + h + L_:.1f} Z'); fill_stroke(c, rgb('DFF1FF'), 4)
def snowcap8(c, x, y, w, h, seed=3):
    R = random.Random(seed); n = 7; c.new_path(); c.move_to(x, y + h * .35); c.curve_to(x + w * .1, y - h * .6, x + w * .9, y - h * .7, x + w, y + h * .35)
    for i in range(n, 0, -1): a, b = x + w * i / n, x + w * (i - 1) / n; dp = h * R.uniform(.45, 1.1); c.curve_to(a - w / n * .2, y + dp, b + w / n * .2, y + dp, b, y + h * .30)
    c.close_path(); fill_stroke(c, rgb('F6FAFF'), 9)

# ---------------- papers and photos ----------------
def contract8(c, x, y, s, rot=0.0, sign=0.0, t=0.0):
    """The contract. sign 0..1: his name is being written."""
    with At(c, x, y, s, rot):
        rr(c, -.47, -.62, .98, 1.28, .02); fillc(c, INK, .28); rr(c, -.5, -.65, 1.0, 1.3, .02); fill_stroke(c, rgb('FFFBF0'), .016); text(c, 'JOB', 0, -.44, .17, INK); text(c, 'SOUTH POLE', 0, -.285, .115, rgb('2F6FD0')); line(c, [(-.38, -.22), (.38, -.22)], .010, INK)
        text(c, 'ONE NIGHT.', 0, -.06, .150, rgb('E23B3B')); text(c, 'SUNSET', 0, .085, .098, INK); text(c, 'TO SUNRISE.', 0, .190, .098, INK); line(c, [(-.38, .47), (.38, .47)], .008, INK); text(c, 'SIGN HERE', -.375, .53, .042, rgb('8A8FA8'), align='l')
        P = bez([(-.30, .40), ((-.26, .22), (-.18, .20), (-.20, .38)), ((-.21, .46), (-.12, .42), (-.10, .34)), ((-.08, .28), (-.04, .30), (-.05, .40)), ((-.05, .45), (.02, .42), (.05, .36)), ((.08, .30), (.13, .30), (.12, .38)), ((.12, .46), (.20, .42), (.26, .30)), ((.30, .22), (.32, .36), (.36, .40))], 10); m = int(len(P) * clamp(sign)); 
        if m > 1: line(c, P[:m], .020, rgb('1C3A9A'))
        return P[max(0, m - 1)]
def photo8(c, x, y, w, h, rot, draw, cap='', k=1.0, pin=True):
    """A photo with a white edge; draw(c) paints in a box centred on (0, 0), w x h."""
    if k < .02: return
    with At(c, x, y, k, rot): rr(c, -w / 2 - 24 + 8, -h / 2 - 24 + 10, w + 48, h + 48 + (70 if cap else 0), 8); fillc(c, INK, .30); rr(c, -w / 2 - 24, -h / 2 - 24, w + 48, h + 48 + (70 if cap else 0), 8); fill_stroke(c, PAPER, 9); c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip(); draw(c); c.restore(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); text(c, cap, 0, h / 2 + 66, 52, INK) if cap else None; (disc(c, 0, -h / 2 - 20, 15), fill_stroke(c, EMBER, 6)) if pin else None

# ---------------- shadow puppets ----------------
def wallcircle8(c, t, x=960, y=470, r=430, wob=1.0):
    """The lantern's light on the wall."""
    c.set_source_rgb(*rgb('1A1026')); c.paint(); f = 1 + .010 * math.sin(t * 9) * wob + .006 * math.sin(t * 23) * wob
    for q, col in ((1.30, '3A1F36'), (1.13, '7A3A3A'), (1.0, 'F2A552'), (.80, 'FFC56C'), (.52, 'FFDD96')): disc(c, x, y, r * q * f); fillc(c, col)
PUP = '1A1026'
def pup_light8(c, x, y, s, t, step=0.0):
    """The lighthouse that walks, as a shadow."""
    q = rgb(PUP)
    with At(c, x, y + s * .03 * abs(math.sin(step)), s, .05 * math.sin(step)):
        for k in (0, math.pi): a = math.sin(step + k); kn = (.10 * a + .05, .16); ft = (.22 * a, .34 - .07 * max(0, math.cos(step + k))); line(c, [(.0, .0), kn, ft], .055, q); line(c, [ft, (ft[0] + .09, ft[1])], .055, q)
        sv(c, 'M-.13 .02 L-.085 -.62 L.085 -.62 L.13 .02 Z'); fillc(c, q); c.rectangle(-.12, -.66, .24, .05); fillc(c, q); rr(c, -.065, -.80, .13, .15, .02); fillc(c, q); sv(c, 'M-.09 -.79 C-.07 -.90 .07 -.90 .09 -.79 Z'); fillc(c, q); disc(c, 0, -.90, .018); fillc(c, q)
        for a, b in ((-.10, -.03), (-.095, -.30)): line(c, [(a, b), (-a * .97, b - .06)], .035, rgb('F2A552'))
        c.save(); c.set_operator(cairo.OPERATOR_SCREEN); [(poly(c, [(k * .05, -.74), (k * .95, -.98), (k * .95, -.60)]), fillc(c, 'FFF6D0', .5)) for k in (-1, 1)]; c.restore(); rr(c, -.045, -.78, .09, .10, .015); fillc(c, 'FFF6D0')
def pup_booth8(c, x, y, s, t, ring=0.0):
    """The phone in the desert: booth, cactus, somebody with a cap at the phone, and it rings."""
    q = rgb(PUP); sh = .012 * math.sin(t * 60) * ring
    with At(c, x, y, s):
        line(c, [(-1.0, .34), (1.0, .34)], .10, q); line(c, [(-.62, .3), (-.62, -.24)], .10, q); line(c, [(-.62, .02), (-.80, .02), (-.80, -.14)], .075, q); line(c, [(-.62, .12), (-.46, .12), (-.46, -.06)], .075, q)
        c.save(); c.translate(sh, 0); rr(c, .16, -.52, .42, .86, .03); c.set_source_rgb(*q); c.set_line_width(.055); c.stroke(); rr(c, .12, -.60, .50, .11, .02); fillc(c, q); rr(c, .44, -.22, .10, .20, .02); fillc(c, q); text(c, 'PHONE', .37, -.515, .085, rgb('FFC56C')); c.restore()
        hx, hy = -.12, -.10; disc(c, hx, hy, .125); fillc(c, q); sv(c, f'M{hx - .13} {hy - .04} C{hx - .13} {hy - .20} {hx + .12} {hy - .20} {hx + .13} {hy - .05} L{hx + .26} {hy - .03} L{hx + .12} {hy + .0} Z'); fillc(c, q); line(c, [(hx, .02), (hx, .18)], .14, q); line(c, [(hx - .02, .16), (hx - .06, .33)], .06, q); line(c, [(hx + .02, .16), (hx + .07, .33)], .06, q); line(c, [(hx + .02, .05), (hx + .18, -.02), (hx + .28, -.10)], .05, q)
        if ring > .1: [line(c, [(.37 + r0 * math.cos(a), -.66 + r0 * math.sin(a)), (.37 + (r0 + .10) * math.cos(a), -.66 + (r0 + .10) * math.sin(a))], .035, q) for r0 in (.10,) for a in [math.pi * (1.15 + .175 * i) for i in range(5)]]
def pup_zed8(c, x, y, s, t, seed=0):
    q = rgb(PUP); w = .05 * math.sin(t * 3 + seed)
    with At(c, x, y, s, w): disc(c, 0, -.52, .13); fillc(c, q); line(c, [(0, -.34), (0, -.02)], .19, q); line(c, [(-.02, 0), (-.07 + w, .33)], .075, q); line(c, [(.03, 0), (.09 - w, .33)], .075, q); line(c, [(0, -.28), (.20, -.30 + w), (.36, -.27 + w)], .06, q); line(c, [(0, -.22), (.20, -.20 - w), (.34, -.19 - w)], .06, q)
def hands8(c, x, y, s, t, k=1.0):
    """His two mittens in front of the lantern, big and dark."""
    q = rgb(PUP)
    for d in (-1, 1):
        with At(c, x + d * s * .52, y, s, d * (-.25 + .06 * math.sin(t * 5 + d))): rr(c, -.17, -.05, .34, 1.2, .12); fillc(c, q); disc(c, 0, -.06, .235); fillc(c, q); disc(c, -d * .20, .0, .10); fillc(c, q)
