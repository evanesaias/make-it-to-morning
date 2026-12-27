"""The desert of Long 5 in widescreen: sky, far mountains, mesas, sand with bushes and Joshua trees, in fifteen kinds of light, with parallax. Use after `import widescreen`.
desert5(c, t, 'night5', hz=640) paints the whole frame. Everything that stands in it is coloured with Q() inside light_('night5')."""
from raftkit import *
from runstory import *
import assets_wolf as WO

# sky from top to horizon; far = mountains in the haze; me = mesas (sunny side, shady side, cap); g = ground from the horizon to our feet; rip = light on the sand, bush = plants, k = daylight on things, tint = colour of the dark, st = stars
def _tod(sky, far, me, g, rip, bush, k, tint, st=0.0, crest='FFF3D0', own=None): return dict(sky=sky, far=far, me=me, g=g, rip=rip, bush=bush, k=k, tint=tint, st=st, crest=crest, sea=(g[0], g[1], g[2], g[2]))
OC.update({
 'open5':  _tod(('040722', '0B1A56', '2A4AA2', '7C9ADC'), '2C4690', ('3A56A0', '22376F', '4C6AB4'), ('5E78BE', '33488C', '141E50'), 'A9C0F4', '0C1540', .66, '0B1648', 1.0, 'C6D8FF'),
 'three5': _tod(('5FA6DE', 'A6D6EE', 'EAE8CC', 'FFE2A6'), 'C0A6B4', ('E89A62', 'B0644E', 'F6BC80'), ('F2C688', 'E0A060', 'B26A42'), 'FFEBBE', '6E7A3E', 1.0, '5A3A4E', 0, 'FFF6DC'),
 'late5':  _tod(('3C6AC0', '9A9CD4', 'F6BE96', 'FFD98C'), 'B08AA6', ('E8865A', '9A5054', 'F8AC74'), ('F2B074', 'D0824E', '8C4C3E'), 'FFDFA6', '5A5A3C', .97, '4A2E52', 0, 'FFEEC6'),
 'dusk5':  _tod(('1E1C5C', '6E3A92', 'EC6A72', 'FFC27A'), '8E4E86', ('B4566E', '5E3064', 'E07A72'), ('D07C72', '864A6C', '3A2450'), 'FFC496', '2A1E46', .84, '2C1A54', .30, 'FFD9A6'),
 'night5': _tod(('060824', '141F62', '3A4CA0', '8088CC'), '323E88', ('465098', '2A3270', '5E68B0'), ('6A70B0', '3C4486', '181C4E'), 'B4BCF0', '10143E', .66, '0F1448', 1.0, 'D0D6FF'),
 'noon5':  _tod(('3FA0DA', '8FD0E8', 'EDF0CE', 'FFF3BE'), 'D8B69A', ('F0A468', 'C27650', 'FAC890'), ('FBDC9C', 'F2B96E', 'D98E4E'), 'FFF6D2', '7E8642', 1.0, '6A3E3A', 0, 'FFFBE6'),
 'heat5':  _tod(('F09A3C', 'FFC462', 'FFE59A', 'FFF7D4'), 'E8AE78', ('E88A4C', 'B85C42', 'F8B070'), ('FFDF98', 'F6AE5C', 'D07A3E'), 'FFF8D8', '86803C', 1.0, '6A302E', 0, 'FFFCEA'),
 'cloud5': _tod(('020309', '070B16', '0F1626', '1B2536'), '121A2A', ('1A2436', '0E1522', '222E42'), ('222E40', '131B2A', '070A12'), '4A5C76', '04060C', .40, '060A16', 0, '7E90AC'),
 'found5': _tod(('04050F', '0A0E20', '181C38', '2A2A4C'), '1C2040', ('2A2A4C', '161832', '38365C'), ('3A3454', '1E1E38', '0B0B1A'), '8A7C96', '07081A', .52, '0C0C24', .10, 'E8D2A8'),
 'plane5': _tod(('2E8AD0', '7CC2EC', 'D2ECEC', 'FFF0CE'), 'AEB8C4', ('E2A070', 'A8705E', 'F2C094'), ('F0CE98', 'DEAA6E', 'B07850'), 'FFF0C8', '64743E', 1.0, '4A3E56', 0, 'FFF8E4'),
 'glow5':  _tod(('0A0626', '231252', '5A2C80', 'A25CA0'), '4A2870', ('5E3480', '341C58', '7A4A98'), ('7A4A90', '46286A', '1C1038'), 'C8A0E4', '160A34', .64, '1A0C40', .9, 'F0CCF4'),
 'burn5':  _tod(('D8482E', 'F6843C', 'FFC05E', 'FFF0B0'), 'E07A4A', ('D8623A', '8E3A3A', 'F08C54'), ('FFC876', 'E88A44', 'A84C32'), 'FFF2BE', '6E4A2E', .97, '5A1E2A', 0, 'FFF6D0'),
 'last5':  _tod(('050A20', '0E2A4E', '1E5E84', '5AA0AC'), '1C4C70', ('28607E', '143A56', '3C7C96'), ('3E7890', '1E4A66', '0A1E34'), '9ADCE4', '081A2E', .66, '082038', 1.0, 'CFF4F4'),
 'cold5':  _tod(('03081C', '0A1E44', '1C467C', '5C8CB8'), '1C3E70', ('2C5484', '16325A', '4470A2'), ('5478A6', '2A4A7A', '0E1E40'), 'BCDCF8', '0A1634', .64, '091C40', 1.0, 'DCEEFF'),
 'pre5':   _tod(('121646', '46387E', 'B45C88', 'FFA070'), '6A4482', ('7E4A80', '44305E', 'A8648C'), ('9A6484', '5E4072', '2A1E4A'), 'FFC0A0', '221A44', .78, '221A52', .35, 'FFD2B0'),
 'rise5':  _tod(('5488DA', 'BFA4CE', 'FFBC86', 'FFF0B4'), 'C48CA4', ('F0966A', 'A05E66', 'FFC48E'), ('FFDCA0', 'EEA876', 'A86E68'), 'FFF6D0', '6A5440', 1.0, '5A3A66', 0, 'FFFBE4'),
 'day5':   _tod(('3C94E0', '8ECAF2', 'DCEEF0', 'FFF2D4'), 'AAB6CC', ('EAA674', 'B27462', 'F8CA9C'), ('F6D49E', 'E4B074', 'B87E54'), 'FFF4D0', '66803E', 1.0, '3E4A66', 0, 'FFFAEA'),
 'plan5':  _tod(('142A5E', '1C3A78', '24488C', '2C549C'), '2C549C', ('2C549C', '24488C', '3464AC'), ('24488C', '1C3A78', '142A5E'), '8FB4EC', '1C3A78', 1.0, '14285A', 0, 'BFD6FF'),
})
LW5 = 3200      # the painted land is wider than the picture, so the camera can move past it

def _butte(c, x, y, w, h, P, seed=0, steps=2, sun=1):
    """A flat topped rock with a skirt of rubble. x, y: middle of its foot; sun: 1 light from the right, -1 from the left."""
    R = random.Random(seed); lit, sh, cap_ = (rgb(q) for q in P['me']); hz = rgb(P['sky'][3]); f = lambda q, k=.16: mix(q, hz, k)
    sk = w * R.uniform(.16, .26); top = y - h; m = h * R.uniform(.38, .5); L = [(x - w / 2 - sk, y), (x - w / 2, y - m)]; T = []
    n = R.choice((3, 4, 5)); xx = x - w / 2 + w * .02
    for i in range(n + 1): q = xx + (w * .96) * i / n; j = R.uniform(-.05, .05) * h; T += [(q, top + j), (q + w * .02, top + j + R.uniform(-.02, .03) * h)]
    Rr = [(x + w / 2, y - m), (x + w / 2 + sk, y)]
    poly(c, L + T + Rr); fillc(c, f(sh))
    split = x + sun * w * R.uniform(-.10, .10); side = [p for p in L + T + Rr if (p[0] - split) * sun >= 0]
    c.save(); poly(c, L + T + Rr); c.clip(); c.rectangle(split if sun > 0 else x - w * 2, top - h, w * 2 if sun > 0 else split - x + w * 2, h * 3); fillc(c, f(lit))
    for i in range(int(3 + w / 60)): q = R.uniform(x - w / 2, x + w / 2); line(c, [(q, top + h * .04), (q + R.uniform(-4, 4), y - m * R.uniform(.75, 1.05))], max(1.5, w * .008), f(sh, .05), .38)
    for i in range(2): yy = top + h * (.14 + .20 * i) * R.uniform(.8, 1.2); line(c, [(x - w, yy), (x + w, yy + R.uniform(-3, 3))], max(2, h * .035), f(cap_), .55)
    lgr = cairo.LinearGradient(0, y - m, 0, y); lgr.add_color_stop_rgba(0, *f(lit, .3), 0); lgr.add_color_stop_rgba(1, *f(rgb(P['g'][0]), .1), .75); c.set_source(lgr); c.rectangle(x - w * 2, y - m, w * 4, m); c.fill(); c.restore()
    line(c, T, max(2, h * .03), f(cap_, .05), .9)
def _far(tod, hz):
    P = OC[tod]
    def draw(c):
        R = random.Random(11); base = hz
        for lay, (amp, k, sd) in enumerate(((118, .62, 3), (74, .30, 8))):
            RR = random.Random(sd); ph = [RR.uniform(0, 6.3) for _ in range(5)]; c.new_path(); c.move_to(-10, base + 40)
            for x in range(-10, LW5 + 30, 14): u = x / LW5; v = .40 + .30 * math.sin(u * 9 + ph[0]) + .18 * math.sin(u * 23 + ph[1]) + .10 * math.sin(u * 51 + ph[2]) + .05 * math.sin(u * 113 + ph[3]); c.line_to(x, base - amp * max(.05, v))
            c.line_to(LW5 + 20, base + 40); c.close_path(); fillc(c, mix(rgb(P['far']), rgb(P['sky'][3]), k))
    return once(('far5', tod, hz), LW5, H, draw)
def _mesas(tod, hz, seed=1):
    P = OC[tod]
    def draw(c):
        L = {1: [(150, 260, 96, 20), (640, 330, 176, 21), (1190, 150, 120, 22), (1610, 250, 78, 25), (2330, 420, 196, 23), (2900, 200, 130, 24)], 2: [(420, 300, 150, 31), (960, 190, 92, 34), (1960, 380, 210, 32), (2430, 140, 124, 33), (2860, 300, 104, 35)], 3: [(240, 420, 230, 41), (1010, 170, 84, 42), (1420, 120, 60, 43), (2240, 220, 108, 44), (2820, 430, 220, 45)]}[seed]
        for x, w, h, i in sorted(L, key=lambda q: -q[2] * .2 + q[3] % 3): _butte(c, x, hz + 8, w, h, P, seed * 50 + i)
        c.rectangle(0, hz + 7, LW5, 60); fillc(c, P['g'][0])
    return once(('mesa5', tod, hz, seed), LW5, H, draw)
def bush5(c, x, y, s, P, seed=0, lit=None):
    """A dry desert bush: a fan of thin twigs with a few pale tips."""
    R = random.Random(seed); b = rgb(P['bush']); hi = mix(b, rgb(P['rip']), .42)
    oval(c, x, y, s * .62, s * .10); fillc(c, mix(rgb(P['g'][2]), rgb(P['tint']), .4), .42)
    for i in range(int(13 + s / 9)):
        a = -math.pi / 2 + R.gauss(0, .52); q = s * R.uniform(.45, 1.0); x1, y1 = x + math.cos(a) * q * 1.05, y + math.sin(a) * q * .82; xm, ym = lerp(x, x1, .5) + R.uniform(-.06, .06) * s, lerp(y, y1, .5); line(c, [(x + R.uniform(-.08, .08) * s, y), (xm, ym), (x1, y1)], max(1.4, s * .028), b if i % 3 else hi, .95)
        if i % 2 == 0: c.arc(x1, y1, max(1.6, s * .035), 0, 2 * math.pi); fillc(c, hi if i % 4 else b, .9)
def joshua5(c, x, y, s, P, seed=0, lean=0.0, dark=0.0):
    """A Joshua tree, the crooked one of the Mojave: a shaggy trunk, arms, and a ball of spikes at every end. s: height."""
    R = random.Random(seed); b = mix(rgb(P['bush']), rgb(P['tint']), .25 + .5 * dark); hi = mix(b, rgb(P['rip']), .34 * (1 - dark)); tips = []
    oval(c, x, y, s * .26, s * .035); fillc(c, mix(rgb(P['g'][2]), rgb(P['tint']), .45), .45)
    def arm(x0, y0, a, L_, w, d):
        x1, y1 = x0 + math.cos(a) * L_, y0 + math.sin(a) * L_; xm, ym = (x0 + x1) / 2 + math.cos(a + 1.57) * L_ * R.uniform(-.12, .12), (y0 + y1) / 2 + math.sin(a + 1.57) * L_ * .06; line(c, [(x0, y0), (xm, ym), (x1, y1)], w, b); line(c, [(x0 + w * .18, y0), (xm + w * .18, ym), (x1 + w * .15, y1)], w * .22, hi, .55)
        if d <= 0 or L_ < s * .07: tips.append((x1, y1, a)); return
        for k in ((-1, 1) if R.random() < .82 else (-1, 0, 1)): arm(x1, y1, a + k * R.uniform(.42, .80) + R.uniform(-.1, .1) - .10 * math.cos(a), L_ * R.uniform(.58, .82), w * .80, d - 1)
    arm(x, y, -math.pi / 2 + lean, s * .36, s * .070, 2 + (R.random() < .55))
    for x1, y1, a in tips:
        r = s * R.uniform(.075, .105)
        for i in range(17): q = a + (i / 16 - .5) * 4.6; line(c, [(x1, y1), (x1 + math.cos(q) * r, y1 + math.sin(q) * r)], max(1.5, s * .011), b if i % 3 else hi)
def rock5(c, x, y, s, P, seed=0):
    R = random.Random(seed); n = 7; pts = [(x + math.cos(math.pi + math.pi * i / (n - 1)) * s * .5 * R.uniform(.85, 1.12), y + math.sin(math.pi + math.pi * i / (n - 1)) * s * .42 * R.uniform(.75, 1.15)) for i in range(n)]; oval(c, x, y, s * .60, s * .08); fillc(c, mix(rgb(P['g'][2]), rgb(P['tint']), .4), .45); poly(c, pts); fillc(c, mix(rgb(P['me'][1]), rgb(P['g'][2]), .35)); c.save(); poly(c, pts); c.clip(); poly(c, [(x - s * .05, y + 4), (x + s * .08, y - s * .5), (x + s, y - s), (x + s, y + 4)]); fillc(c, mix(rgb(P['me'][0]), rgb(P['g'][1]), .35)); c.restore()
def _ground(tod, hz, free=None, seed=5, plants=1.0):
    """The sand: gradient, long soft ripples, stones, bushes that get bigger toward us. free: (x0, x1) stays empty in front, for whatever stands there."""
    P = OC[tod]
    def draw(c):
        R = random.Random(seed); g = cairo.LinearGradient(0, hz, 0, H)
        for p, q in ((0, P['g'][0]), (.34, P['g'][1]), (1, P['g'][2])): g.add_color_stop_rgb(p, *rgb(q))
        c.set_source(g); c.rectangle(0, hz, LW5, H - hz + 2); c.fill(); d = H - hz; rip = rgb(P['rip']); dk = mix(rgb(P['g'][2]), rgb(P['tint']), .35)
        for i in range(150):
            v = R.random() ** 1.5; y = hz + 5 + d * v; L_ = (60 + 520 * v) * R.uniform(.5, 1.3); x = R.uniform(-100, LW5); a = R.uniform(.05, .20) * (.7 + .6 * v); q = 3 + 17 * v; c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - q, x + L_ * .7, y - q, x + L_, y); c.curve_to(x + L_ * .7, y - q * .35, x + L_ * .3, y - q * .35, x, y); c.close_path(); fillc(c, rip if i % 3 else dk, a)
        for i in range(260): v = R.random() ** 1.2; y = hz + 6 + d * v; x = R.uniform(0, LW5); r = (1 + 6.5 * v) * R.uniform(.5, 1.2); oval(c, x, y, r * 1.5, r * .7); fillc(c, dk, .5); oval(c, x + r * .2, y - r * .25, r * 1.1, r * .45); fillc(c, rip, .28)
        L = []
        for i in range(int(96 * plants)): v = R.random() ** 1.55; L.append((hz + 7 + d * .82 * v, R.uniform(0, LW5), (13 + 120 * v) * R.uniform(.6, 1.2), i, R.random()))
        for y, x, s, i, q in sorted(L):
            if free and free[0] - s < x < free[1] + s and y > hz + d * .10: continue
            (rock5(c, x, y, s * .8, P, i) if q > .84 else bush5(c, x, y, s, P, i))
        c.rectangle(0, H - 2, LW5, 3); c.set_source_rgb(*rgb(P['g'][2])); c.fill()      # the camera may look below the picture: there the last line repeats, so nothing may lie on it
    return once(('ground5', tod, hz, free, seed, plants), LW5, H, draw)
def _put(c, s, x, y=0): c.set_source_surface(s, x, y); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
def stream5(c, t, col, a=.5, y0=700, n=12, seed=1, v=520):
    """Sand that runs with the wind, close to the ground."""
    R = random.Random(seed)
    for i in range(n): L_ = R.uniform(220, 520); x = (R.uniform(0, 2600) + v * R.uniform(.7, 1.3) * t) % (W + 1100) - 600; y = y0 + (H - y0) * R.random() ** 1.3 + 8 * math.sin(t * 2 + i); k = a * R.uniform(.4, 1); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 9, x + L_ * .6, y + 7, x + L_, y - 3); g = cairo.LinearGradient(x, 0, x + L_, 0); [g.add_color_stop_rgba(p, *col, q) for p, q in ((0, 0), (.6, k), (1, 0))]; c.set_source(g); c.set_line_width(R.uniform(3, 9)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def haze5(c, t, hz, col, a=.35):
    """Hot air over the ground: the horizon swims."""
    for i in range(7): y = hz - 8 + i * 9 + 3 * math.sin(t * 2.6 + i); c.new_path(); c.move_to(-40, y); [c.line_to(x, y + 5 * math.sin(x * .021 + t * (3.2 + .5 * i) + i * 1.7)) for x in range(-40, W + 60, 24)]; c.set_source_rgba(*col, a * (1 - i / 8)); c.set_line_width(5); c.stroke()
def desert5(c, t, tod='night5', hz=640, px=0.0, dy=0.0, moon=None, sun=None, clouds=(), mesa=1, free=None, trees=(), seed=5, tw=1.0, wind=.0, shimmer_=0.0, plants=1.0, z=1.0, zx=CX, zy=None):
    """The whole desert. px: how far the camera has moved to the right (near things pass faster); dy: everything up or down; moon: (x, y, r, phase); sun: (x, y, r);
    trees: [(x, y, size, seed)] Joshua trees in picture coordinates; free: (x0, x1) without plants in front. z: closer, about (zx, zy)."""
    P = OC[tod]; zy = hz if zy is None else zy; c.save()
    if z != 1.0: c.translate(zx, zy); c.scale(z, z); c.translate(-zx, -zy)
    c.translate(0, dy); c.set_source_surface(sky_base(tod, hz), -340 - px * .02, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if P['st'] > .3 and tw: twinkle(c, t, hz, a=tw * P['st'])
    if moon: moon3(c, *moon)
    if sun: sun3(c, *sun)
    for x, y, w, h, sd, v in clouds: cc = mix(rgb(P['sky'][2]), rgb(P['crest']), .45); cloudbank(c, x + v * t, y, w, h, mix(cc, rgb(P['sky'][1]), .30), 1, sd); cloudbank(c, x + v * t + h * .12, y + h * .02, w * .92, h * .74, mix(cc, (1, 1, 1), .10), 1, sd)
    _put(c, _far(tod, hz), -600 - px * .06); _put(c, _mesas(tod, hz, mesa), -600 - px * .16); gx = -640 - px; _put(c, _ground(tod, hz, (free[0] - gx, free[1] - gx) if free else None, seed, plants), gx)
    if shimmer_ > .01: haze5(c, t, hz, rgb(P['sky'][3]), .5 * shimmer_)
    for x, y, s, sd in sorted(trees, key=lambda q: q[1]): joshua5(c, x, y, s, P, sd)
    if wind > .01: stream5(c, t, rgb(P['rip']), .5 * wind, hz + 40)
    c.restore()

if __name__ == '__main__':
    pass
