"""Set pieces for Night 29: a sea that goes out to the horizon and comes back from behind. Tidal flats at sunset, at dusk, by night and at sunrise, seen toward the beach, toward the sea, from above as a map and cut open; a row of poles, a white box on four legs with a ladder of twelve steps, mud with somebody in it,
him sitting back in the mud, bare feet and their prints, a river that was not there before, his orange boots and an older pair with a red ribbon for a lace, the wall inside the box."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, ripples, splash, drops, bubbles, bubble_
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from runstory import bow, heropack, carrier, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
TOD29 = {
 'sunset': dict(sky=('2B2C72', '8C4F9E', 'F07F6E', 'FFD9A2'), sand=('FFCB9C', 'D88CA0', '8A64A0', '564C88', '3A3868'), sea=('FFD09A', 'D98498', '7C5A9C', '3E3F80'), dune='5A4582', grass='3E3168', dark='2E2C5C', foam='FFF3E2', star=.10, lit=.95),
 'dusk':   dict(sky=('121850', '3B3D8A', '9A5C92', 'EBA48E'), sand=('D69AA0', '8E6E9E', '57548E', '363A70', '222650'), sea=('C4A2BE', '6E82C6', '3868BC', '1E3E8E'), dune='3C3570', grass='2A2858', dark='1C1E48', foam='E6E2FF', star=.55, lit=.80),
 'night':  dict(sky=('050A26', '101C4C', '26458A'), sand=('6A86BE', '3E5C98', '27427C', '182C5C', '0E1C42'), sea=('5078B8', '2E5698', '1A3870', '0C1E48'), dune='1A2C60', grass='122250', dark='0A1636', foam='CADEFF', star=1, lit=.66),
 'deep':   dict(sky=('030718', '09153A', '173A72'), sand=('4A6CA8', '2C4C88', '1A3468', '10224A', '081430'), sea=('3E68A8', '204684', '102C5E', '071638'), dune='122450', grass='0C1A3E', dark='060E26', foam='BCD6FF', star=1, lit=.60),
 'dawn':   dict(sky=('5360B8', 'D884AC', 'FFBC8E', 'FFF0C8'), sand=('FFE6BE', 'F6C0AC', 'CE9CBC', '9A82B4', '7468A0'), sea=('FFE9B8', 'FFC49A', 'D694AE', '8A78B8'), dune='B27CA4', grass='8A6498', dark='5A5090', foam='FFFDF4', star=0, lit=1.0),
}
for _q in TOD29.values(): _q['foam'] = rgb(_q['foam'])
HZ29 = 640
_t29 = {}
def sky29(tod, hz=HZ29, w=1500, h=2300, seed=29):
    if (tod, hz) in _t29: return _t29[tod, hz]
    P = TOD29[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); H_ = hz + 190; vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, H_ + 6, w, h)
    if P['star'] > .05:
        for _ in range(230): c.new_path(); c.arc(R.uniform(0, w), R.uniform(8, H_ - 60), R.uniform(1, 3.0), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, P['star'] * R.uniform(.2, .95)); c.fill()
    for i in range(11):      # long clouds that point at the sun
        x, y, L_ = R.uniform(0, w), H_ - R.uniform(70, 470), R.uniform(260, 620); q = fd(P['sky'][-1], (1, 1, 1), .30) if tod in ('sunset', 'dawn', 'dusk') else rgb(P['sky'][-1])
        for k in range(3): rr(c, x - L_ / 2 + 60 * k, y + 13 * k, L_ - 110 * k, 10, 5); fillc(c, q, .22 if tod not in ('night', 'deep') else .10)
    _t29[tod, hz] = s; return s
def putsky29(c, tod, hz=HZ29, tod2=None, k=0.0, dx=0.0):
    c.set_source_surface(sky29(tod, hz), -210 + dx, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if tod2 and k > .01: c.set_source_surface(sky29(tod2, hz), -210 + dx, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(k)
def sand29(tod, hz=HZ29, w=1500, h=2300, seed=5):
    """The bottom of the sea, dry for six hours: wet sand with ripples and pools that hold the sky. On nothing above the horizon."""
    if ('s', tod, hz) in _t29: return _t29['s', tod, hz]
    P = TOD29[tod]; s, c = surface(w, h, True); R = random.Random(seed); y0 = hz + 190; c.rectangle(0, y0, w, h); lgrad(c, 0, y0, 0, 2110, [(p, q) for p, q in zip((0, .09, .30, .60, 1), P['sand'])]); c.fill()
    for i in range(34):
        v = ((i + .5) / 34) ** 2.0; y = y0 + (2110 - y0) * v; z = .05 + 1.0 * v ** .75; n = int(26 - 17 * v)
        for j in range(n):
            x = (j + R.uniform(.1, .9)) * w / n; L_ = R.uniform(90, 200) * z; a = 13 * z; lit_ = R.random() < .55; c.new_path(); c.move_to(x - L_ / 2, y); c.curve_to(x - L_ * .2, y - a, x + L_ * .2, y - a * .7, x + L_ / 2, y + a * .4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(2 + 10 * z); c.set_source_rgba(*(fd(P['sand'][0], (1, 1, 1), .25) if lit_ else rgb(P['dark'])), (.30 if lit_ else .16) * (.45 + .55 * v)); c.stroke()
    for i in range(20):
        v = R.random() ** 1.5; y = y0 + 10 + (1960 - y0) * v; z = .05 + .95 * v ** .8; x = R.uniform(0, w); a, b = R.uniform(120, 330) * z, R.uniform(16, 34) * z; oval(c, x, y + b * .18, a * 1.03, b * 1.06); fillc(c, P['dark'], .28); oval(c, x, y, a, b); lgrad(c, 0, y - b, 0, y + b, ((0, P['sky'][-1]), (1, P['sky'][-2]))); c.fill(); oval(c, x - a * .25, y - b * .30, a * .45, b * .14); fillc(c, (1, 1, 1), .35)
    _t29['s', tod, hz] = s; return s
def putsand29(c, tod, hz=HZ29, tod2=None, k=0.0, dx=0.0):
    c.set_source_surface(sand29(tod, hz), -210 + dx, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.save(); c.rectangle(-400, hz, W + 800, H + 600); c.clip(); c.paint(); c.restore()
    if tod2 and k > .01: c.set_source_surface(sand29(tod2, hz), -210 + dx, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.save(); c.rectangle(-400, hz, W + 800, H + 600); c.clip(); c.paint_with_alpha(k); c.restore()
def glitter29(c, t, P, hz=HZ29, x=540, n=40, a=.7, y1=1700, w=1.0):
    """The low sun, lying on everything that is wet."""
    R = random.Random(9)
    for i in range(n): v = R.random() ** 1.4; y = hz + 5 + (y1 - hz) * v; L_ = (24 + 130 * v) * R.uniform(.4, 1.2); q = max(0, math.sin(t * R.uniform(1.2, 3.2) + R.uniform(0, 6.28))); X = x + R.uniform(-1, 1) * (26 + 170 * v) * w; line(c, [(X - L_ / 2, y), (X + L_ / 2, y)], 3 + 8 * v, fd(P['sky'][-1], (1, 1, 1), .35), a * q * (1 - .55 * v))
def cottage29(c, x, y, s, P, i=0, on=1.0):
    ink = mink(P['lit']); col = ('E8E2F4', 'C9D6EE', 'F2DCC8', 'D8C8E8')[i % 4]; rr(c, x - s * .5, y - s * .55, s, s * .56, 2); fill_stroke(c, mt(col, P['lit'] * .8), s * .06, ink); poly(c, [(x - s * .62, y - s * .52), (x, y - s * 1.02), (x + s * .62, y - s * .52)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(('6A4A6E', '4A5A8A', '8A4A5A')[i % 3], P['lit'] * .8), s * .06, ink)
    for k in (-1, 1):
        rr(c, x + k * s * .24 - s * .10, y - s * .40, s * .20, s * .22, 1); fill_stroke(c, fd(mt('2A2F5A', P['lit']), 'FFD66B', on), s * .04, ink)
        if on > .3: glow(c, x + k * s * .24, y - s * .29, s * .7, SUN, .45 * on)
def beach29(c, t, P, hz=HZ29, x=520, s=1.0, on=1.0, w=2.2):
    """Home: dunes, four little houses with their lights on, very far away. s: how near."""
    base = hz + 14 * s; c.new_path(); c.move_to(-420, base); [c.line_to(q, base - s * (16 + 24 * math.exp(-((q - x) / (330 * s * w)) ** 2) + 9 * math.sin(q * .016 / s) + 5 * math.sin(q * .037 / s))) for q in range(-420, W + 440, 12)]; c.line_to(W + 440, base); c.close_path(); fillc(c, P['dune'])
    R = random.Random(3); [line(c, [(q, base - s * 26), (q + s * R.uniform(-3, 3), base - s * R.uniform(34, 46))], max(1, 2.2 * s), rgb(P['grass'])) for q in [x + R.uniform(-420, 420) * s for _ in range(44)]]
    for i, (dx, h) in enumerate(((-150, 40), (-62, 46), (40, 42), (132, 38))): cottage29(c, x + dx * s, base - s * (30 + 6 * math.sin(i * 2)), h * s, P, i, on)
def pole29(c, x, y, h, P, refl=1.0, tilt=0.0, band=True, lean=None):
    """One of the poles that mark the way."""
    ink = mink(P['lit']); w = h * .062; tx = x + h * tilt
    if refl > .02: line(c, [(x, y), (x - h * tilt * .8, y + h * .62)], w * 1.5, rgb(P['dark']), .30 * refl)
    oval(c, x, y, w * 1.9, w * .6); fillc(c, P['dark'], .5); line(c, [(x, y), (tx, y - h)], w * 1.75, ink); line(c, [(x, y), (tx, y - h)], w * 1.1, mt('8E6A58', P['lit']))
    if band: a, b = .80, .93; line(c, [(lerp(x, tx, a), y - h * a), (lerp(x, tx, b), y - h * b)], w * 1.1, mt('FFF6E9', P['lit']))
WAYB = [(1000, 1640), (1030, 1400), (1012, 1220), (962, 1082), (892, 976), (812, 894), (738, 832), (676, 785), (626, 748), (588, 720), (560, 698), (542, 682), (532, 670)]      # the long way: the poles, from near to far
def hpole(y, hz=HZ29): return 8 + .60 * (y - hz)
def poles29(c, t, P, a=1.0, skip=(), n=99):
    for i, (x, y) in reversed(list(enumerate(WAYB))):
        if i not in skip and i < n: pole29(c, x, y, hpole(y), P, a, .03 * math.sin(i * 2.4))
def way29(c, pts, k, col, w0=26, w1=5, dash=.055, hz=HZ29, y1=1640, a=1.0):
    """A dashed way on the ground, thinner toward the horizon. k: how much of it has been drawn."""
    L_ = [0]; [L_.append(L_[-1] + math.hypot(b[0] - q[0], (b[1] - q[1]) * 1.0)) for q, b in zip(pts, pts[1:])]
    def at(u):
        d = u * L_[-1]; j = max(0, min(len(pts) - 2, next((i for i in range(len(pts) - 1) if L_[i + 1] >= d), len(pts) - 2))); f = (d - L_[j]) / max(1e-6, L_[j + 1] - L_[j]); return lerp(pts[j][0], pts[j + 1][0], f), lerp(pts[j][1], pts[j + 1][1], f)
    u = 0.0
    while u < k:
        p, y = at(u), at(u)[1]; z = clamp((y - hz) / (y1 - hz)); st = dash * (.22 + .78 * z); q = at(min(k, u + st * .60)); wd = lerp(w1, w0, z ** .8); line(c, [p, q], wd + 9 * z + 3, INK, a); line(c, [p, q], wd, col, a); u += st
# ---------------- low ground, and what happens to it ----------------
LOW29 = [(-120, 846), (60, 826), (250, 838), (430, 812), (600, 822), (720, 800), (770, 822), (700, 872), (560, 900), (420, 940), (240, 950), (80, 990), (-120, 1010)]
def low29(c, t, P, k=0.0, shiny=1.0):
    """The low ground between him and the beach. k: how much water is in it. It comes in from the left, and nobody looks there."""
    from assets_gator import smooth20
    Q = smooth20(LOW29 + LOW29[:1], 8); c.save(); poly(c, Q); c.clip(); lgrad(c, 0, 800, 0, 1010, ((0, P['sky'][-1], .55 * shiny), (1, P['sand'][3], .75 * shiny))); c.paint()
    if k > .01:
        X = lerp(-140, 860, k); poly(c, [(-200, 760)] + [(X + 34 * math.sin(y * .05 + t * 3) - abs(y - 870) * .6, y) for y in range(760, 1040, 14)] + [(-200, 1040)]); lgrad(c, 0, 790, 0, 1010, ((0, fd(P['sea'][1], '6FB4FF', .35)), (.5, fd(P['sea'][2], '3E8CF0', .40)), (1, fd(P['sea'][3], '2F6AD0', .40)))); c.fill(); R = random.Random(6)
        for i in range(30): u = (R.random() + t * R.uniform(.25, .4)) % 1; x = -150 + (X + 140) * u; y = R.uniform(815, 990); line(c, [(x, y), (x + 60, y - 3)], 6, P['foam'], .6 * math.sin(math.pi * u))
        line(c, [(X + 34 * math.sin(y * .05 + t * 3) - abs(y - 870) * .6, y) for y in range(790, 1030, 14)], 22, P['foam'], .98)
    c.restore()
    line(c, Q, 5, P['foam'], .30); (line(c, Q, 10, P['foam'], .9 * ramp(k, .55, .9)) if k > .55 else None)
# ---------------- the box ----------------
def box29(c, x, y, s, P, t=0.0, who=None, lamp=0.0, level=None, sign_=True, steps=12, ring=True, legs=True, foot=0.0):
    """A white room on four legs, with a ladder. x, y: the ground under it; s: its height without the roof. level: how many steps are under water. who(c, X, Y, u): drawn in the door; X, Y: the sill, u: a unit (s / 10)."""
    lit = P['lit']; ink = mink(lit); q = lambda v: mt(v, lit); u = s / 10; yp = y - 6.0 * u; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if legs:
        for k in (-1, 1):
            for dz, a in ((-.55, .75), (0, 1.0)): line(c, [(x + k * u * (2.15 + dz * .5), yp), (x + k * u * (2.45 + dz * .5), y + dz * u * .5)], u * .46, ink); line(c, [(x + k * u * (2.15 + dz * .5), yp), (x + k * u * (2.45 + dz * .5), y + dz * u * .5)], u * .27, fd(q('8E6A58'), ink, .35 * (1 - a) * 2))
        for a, b in ((-1, 1), (1, -1)): line(c, [(x + a * u * 2.38, y - u * 1.2), (x + b * u * 2.2, y - u * 4.9)], u * .26, ink); line(c, [(x + a * u * 2.38, y - u * 1.2), (x + b * u * 2.2, y - u * 4.9)], u * .12, q('7A5A4C'))
    rr(c, x - u * 2.35, yp - u * 3.9, u * 4.7, u * 3.95, u * .10); fill_stroke(c, q('F6F0E6'), u * .20, ink); c.save(); rr(c, x - u * 2.35, yp - u * 3.9, u * 4.7, u * 3.95, u * .10); c.clip(); [line(c, [(x - u * 3, yp - u * (3.3 - .62 * i)), (x + u * 3, yp - u * (3.3 - .62 * i))], u * .05, ink, .35) for i in range(6)]; c.rectangle(x + u * 1.2, yp - u * 4, u * 1.3, u * 4.2); fillc(c, ink, .12); c.restore()
    poly(c, [(x - u * 2.75, yp - u * 3.75), (x - u * 2.2, yp - u * 5.0), (x + u * 2.2, yp - u * 5.0), (x + u * 2.75, yp - u * 3.75)]); fill_stroke(c, q('C2474E'), u * .20, ink); [line(c, [(x + u * j * .95, yp - u * 4.9), (x + u * j * 1.18, yp - u * 3.8)], u * .06, ink, .5) for j in (-2, -1, 0, 1, 2)]
    rr(c, x - u * .98, yp - u * 3.05, u * 1.96, u * 3.05, u * .06); fill_stroke(c, fd(mix(ink, q('3A2E4A'), .6), 'FFC45A', lamp * .85), u * .16, ink)
    if lamp > .03: glow(c, x, yp - u * 1.6, u * 4.6, SUN, .50 * lamp)
    if ring: c.new_path(); c.arc(x + u * 1.62, yp - u * 1.5, u * .46, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(u * .42); c.stroke_preserve(); c.set_source_rgb(*q('FF6A3A')); c.set_line_width(u * .26); c.stroke(); [line(c, [(x + u * 1.62 + u * .36 * math.cos(a), yp - u * 1.5 + u * .36 * math.sin(a)), (x + u * 1.62 + u * .56 * math.cos(a), yp - u * 1.5 + u * .56 * math.sin(a))], u * .13, q('FFF6E9')) for a in (.8, 2.37, 3.94, 5.5)]
    if sign_: rr(c, x - u * 2.22, yp - u * 2.70, u * 1.12, u * 1.74, u * .05); fill_stroke(c, q('2B7FD0'), u * .10, ink); [text(c, w_, x - u * 1.66, yp - u * (2.24 - .38 * i), u * .32, q('FFF6E9')) for i, w_ in enumerate(('CUT', 'OFF?', 'CLIMB', 'UP'))]
    for k in (-1, 1): line(c, [(x + k * u * .62, yp + u * .1), (x + k * u * .78, y)], u * .24, ink); line(c, [(x + k * u * .62, yp + u * .1), (x + k * u * .78, y)], u * .12, q('E8DCC8'))
    for i in range(steps): v = (i + .7) / steps; line(c, [(x - u * lerp(.62, .78, v), lerp(yp, y, v)), (x + u * lerp(.62, .78, v), lerp(yp, y, v))], u * .20, ink); line(c, [(x - u * lerp(.62, .78, v), lerp(yp, y, v)), (x + u * lerp(.62, .78, v), lerp(yp, y, v))], u * .10, q('E8DCC8'))
    rr(c, x - u * 2.6, yp - u * .02, u * 5.2, u * .30, u * .06); fill_stroke(c, q('A87C62'), u * .14, ink)
    if who: who(c, x, yp, u)
    return x, yp, u
def seawater29(c, t, P, y0, y1=H + 60, n=20, a=1.0, glow_=None, still=0.0):
    """Calm water by night, from y0 (its horizon) down. glow_: (x, how strong): a light that stands over it."""
    c.rectangle(-300, y0, W + 600, H + 400); lgrad(c, 0, y0, 0, y1, [(p, q) for p, q in zip((0, .20, .55, 1), P['sea'])]); c.fill() if a > .99 else (c.save(), c.clip(), c.paint_with_alpha(a), c.restore()); R = random.Random(12)
    for i in range(n * 4): v = R.random() ** 1.7; y = y0 + 4 + (y1 - y0) * v; L_ = (26 + 190 * v) * R.uniform(.5, 1.2); x = (R.uniform(-200, W + 200) + t * 22 * (1 - still) * (1 if i % 2 else -1)) % (W + 400) - 200; line(c, [(x - L_ / 2, y), (x, y - 3 - 6 * v), (x + L_ / 2, y)], 2 + 6 * v, P['foam'], (.12 + .26 * R.random()) * (.55 + .45 * math.sin(t * 1.4 + i)))
    if glow_:
        for i in range(34): v = ((i + .5) / 34) ** 1.3; y = y0 + 6 + (min(y1, H) - y0) * v; L_ = (22 + 150 * v) * (.6 + .5 * math.sin(i * 2.7 + t * 2.2)); X = glow_[0] + 16 * math.sin(i * 1.7 + t * 1.8) * (1 + 2 * v); line(c, [(X - L_ / 2, y), (X + L_ / 2, y)], 3 + 7 * v, rgb('F4F6FF'), glow_[1] * .75 * (1 - .8 * v))
def under29(c, t, P, y, x0, x1, a=.80): c.rectangle(x0, y, x1 - x0, H); lgrad(c, 0, y, 0, y + 500, ((0, P['sea'][1], a * .72), (1, P['sea'][3], a))); c.fill(); line(c, [(x, y + 5 * math.sin(x * .03 + t * 3)) for x in range(int(x0), int(x1) + 1, 12)], 8, P['foam'], .85)
def legs29(c, x, y, r, t=0.0, lit=1.0, swing=1.0, wet=0.0):
    """Two legs that hang down, with bare feet. x, y: the edge he sits on; r: his head."""
    ink = mink(lit)
    for i, k in enumerate((-1, 1)): a = .16 * math.sin(t * 1.9 + i * 2.2) * swing; P_ = [(x + k * r * .52, y - r * .1), (x + k * r * .58 + r * 1.0 * a, y + r * 1.35), (x + k * r * .60 + r * 2.1 * a, y + r * 2.25)]; line(c, P_, r * .66, ink); line(c, P_, r * .44, mt('3A3F70', lit)); foot29(c, P_[2][0], P_[2][1] + r * .40, r * .56, 0, lit, k, front=True, wig=wet)
def foot29(c, x, y, r, rot=0.0, lit=1.0, k=1, front=False, col=None, wig=0.0):
    """A bare foot. front: toes toward us; otherwise from the side, ankle at x, y, toes to the right (k -1: to the left)."""
    ink = mink(lit); q = mt(col or mix(MOON, GOLD, SUNNY[0]), lit); sh_ = mt(mix(MOON_S, GOLD_S, SUNNY[0]), lit); c.save(); c.translate(x, y); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if front:
        c.scale(r, r); path(c, ('M', -.44, -.80), ('C', -.62, -.30, -.66, .10, -.60, .40), ('C', -.52, .74, .52, .74, .60, .40), ('C', .66, .10, .62, -.30, .44, -.80), 'Z'); fill_stroke(c, q, .13, ink); oval(c, -k * .20, -.05, .20, .34); fillc(c, sh_, .35)
        for i in (4, 3, 2, 1, 0): X = k * (-.44 + .235 * i + (.03 if i else -.04)); R_ = (.225, .165, .150, .135, .120)[i]; Y = .56 + .06 * math.sin(math.pi * (i + 1) / 6) - .055 * max(0, i - 2) - .07 * max(0, math.sin(wig * 7 + i * 1.3)) * (wig > 0); oval(c, X, Y, R_, R_ * 1.12); fill_stroke(c, q, .10, ink)
    else:
        c.rotate(rot); c.scale(r * k, r); path(c, ('M', -.40, -.86), ('C', -.46, -.36, -.64, .02, -.58, .22), ('C', -.52, .42, -.20, .40, .20, .38), ('L', 1.28, .38), ('C', 1.72, .38, 1.76, -.02, 1.38, -.08), ('C', .96, -.14, .52, -.26, .36, -.86), 'Z'); fill_stroke(c, q, .14, ink)
        for i in range(3): X = 1.40 - .20 * i; w_ = .05 * math.sin(wig * 7 + i * 1.4) * (wig > 0); line(c, [(X, -.05 - .015 * i + w_), (X + .05, .11 + w_)], .075, ink)
    c.restore()
def print29(c, x, y, s, rot=0.0, side=1, P=None, a=1.0, boot=False):
    """A footprint in wet sand, from above. rot 0: toes up the screen; s: its length."""
    col = rgb((P or TOD29['dawn'])['dark']); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s)
    if boot: rr(c, -.17, -.5, .34, .62, .16); fillc(c, col, .50 * a); rr(c, -.14, .18, .28, .30, .10); fillc(c, col, .50 * a)
    else:
        path(c, ('M', -.05, .50), ('C', -.20, .50, -.19, .24, -.12, .06), ('C', -.08, -.06, -.20, -.14, -.19, -.26), ('C', -.17, -.40, .16, -.40, .19, -.24), ('C', .22, -.06, .10, .02, .12, .22), ('C', .14, .42, .08, .50, -.05, .50), 'Z'); fillc(c, col, .50 * a)
        for i, (dx, dy, r_) in enumerate(((-.15, -.47, .072), (-.03, -.51, .055), (.06, -.49, .050), (.135, -.45, .046), (.195, -.38, .042))): oval(c, dx, dy, r_, r_ * 1.15); fillc(c, col, .52 * a)
        oval(c, -.03, .36, .07, .08); fillc(c, (1, 1, 1), .10 * a)
    c.restore()
# ---------------- boots ----------------
def boot29(c, x, y, s, lit=1.0, old=0.0, side=1, rot=0.0, lace='yellow', open_=1.0, t=0.0):
    """One of his orange boots from the side, sole at y. s: its height. old: how far it has walked."""
    ink = mink(lit); col = mt(fd(EMBER, 'C88462', .55 * old), lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * side, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .052
    B_ = (('M', -.36, -.94), ('C', -.38, -.62, -.42, -.36, -.42, -.12), ('L', .60, -.12), ('C', .66, -.36, .46, -.50, .22, -.52), ('C', .12, -.60, .12, -.80, .14, -.94), 'Z'); path(c, *B_); fill_stroke(c, col, lw, ink); c.save(); path(c, *B_); c.clip(); oval(c, -.38, -.4, .20, .7); fillc(c, ink, .16); oval(c, .30, -.36, .16, .05, .2); fillc(c, (1, 1, 1), .30 * (1 - .7 * old))
    if old > .02: [line(c, P_, .026, ink, .55 * old) for P_ in ([(.30, -.30), (.42, -.24)], [(.36, -.36), (.50, -.29)], [(-.30, -.55), (-.20, -.48)], [(-.28, -.30), (-.12, -.33), (.0, -.28)])]; rr(c, -.34, -.80, .22, .20, .02); fill_stroke(c, mt('B8705A', lit), .024, ink); [line(c, [(-.34 + .06 * i, -.80), (-.34 + .06 * i, -.76)], .014, mt('FFF6E9', lit)) for i in range(4)]
    c.restore(); path(c, *B_); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); rr(c, -.47, -.14, 1.12, .15, .05); fill_stroke(c, mt(fd('3A3358', '6A5A5E', .5 * old), lit), lw, ink); [line(c, [(-.34 + .16 * i, -.02), (-.28 + .16 * i, -.10)], .022, ink, .8) for i in range(6)]
    rr(c, -.42, -1.06, .62, .17, .06); fill_stroke(c, mt(fd(PAPER, 'C9B8A8', .7 * old), lit), lw, ink)
    if open_ > .02: oval(c, -.11, -1.055, .27, .055 * open_); fillc(c, mix(ink, mt('5A3040', lit), .3))
    for i in range(3): yy = -.80 + .13 * i; line(c, [(.02, yy), (.17 + .05 * (i == 2), yy + .035)], .042, ink); line(c, [(.02, yy), (.17 + .05 * (i == 2), yy + .035)], .024, rgb('F0283C') if lace == 'ribbon' else mt('FFD24A', lit))
    c.restore()
    if lace == 'ribbon': a, b = .13 * side, -.86; X = x + s * (a * math.cos(rot) - b * math.sin(rot)); Y = y + s * (a * math.sin(rot) + b * math.cos(rot)); bow(c, X, Y, s * .30, t, .35, clamp(lit + .2), ink)
def pair29(c, x, y, s, lit=1.0, old=0.0, t=0.0, sink=0.0, P=None):
    """Two boots, side by side."""
    if sink > .01: c.save(); c.rectangle(x - 3 * s, y - 3 * s, 6 * s, 3 * s); c.clip()
    boot29(c, x - s * .34, y + sink * s, s, lit, old, 1, .0, 'ribbon' if old > .5 else 'yellow', 1, t); boot29(c, x + s * .58, y + sink * s + s * .03, s, lit, old, 1, .02, 'yellow' if old < .5 else 'none', 1, t)
    if sink > .01: c.restore()
# ---------------- mud ----------------
def mud29(c, t, P, y, a=1.0, x0=-80, x1=W + 80, alpha=1.0, seed=3, tex=1.0):
    """Mud from its surface y down. alpha under 1: one can see what is stuck in it."""
    W_ = [(x, y + 5 * math.sin(x * .013 + 1) + 3 * math.sin(x * .041)) for x in range(x0, x1 + 21, 20)]; poly(c, W_ + [(x1 + 20, H + 300), (x0, H + 300)]); lgrad(c, 0, y, 0, y + 760, ((0, fd('B58E8E', P['sand'][2], .30), alpha), (.12, fd('94707A', P['sand'][3], .26), alpha), (1, fd('4A3650', P['dark'], .3), alpha))); c.fill(); R = random.Random(seed)
    if tex > .02:
        for i in range(46): v = R.random(); yy = y + 26 + 760 * v; x = R.uniform(x0, x1); L_ = R.uniform(50, 170); c.new_path(); c.move_to(x, yy); c.curve_to(x + L_ * .3, yy - 9, x + L_ * .7, yy + 9, x + L_, yy); c.set_source_rgba(*fd('C49AA0', P['sand'][1], .4), .20 * tex * (1 - .6 * v)); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        for i in range(16): yy = y + 60 + 640 * R.random(); x = R.uniform(x0, x1); oval(c, x, yy, R.uniform(8, 22), R.uniform(6, 14)); fillc(c, fd('2A2036', P['dark'], .4), .5 * tex)
    line(c, W_, 15, fd('F0CDB6', P['sky'][-1], .5), .85); line(c, [(x, y_ + 13) for x, y_ in W_], 7, INK, .30)
def stucker29(c, t, x, y, s, up=(0.0, 0.0), sink=.20, lit=.9, lean=0.0, hands=None, **face):
    """Him upright in the mud. y: its surface; up: how far each foot has been pulled (-1 to 1); sink: how deep, in heights."""
    g = y + s * sink; return heropack(c, x, g, s, t, feet=((-.115, -.10 * up[0]), (.115, -.10 * up[1])), hands=hands or ((-.26, .02), (.26, .02)), lean=lean, lit=lit, **face)
def sitback29(c, x, y, s, t=0.0, k=1.0, out=0.0, lit=.9, wig=0.0, spread=1.0, **face):
    """He sits back, as on a chair, arms wide. x, y: the mud under his seat; s: his standing height; k: 0 upright, 1 back; out: 0 both feet are stuck, 1 they are free, and bare."""
    ink = mink(lit); w = s * .050; r = s * .185; J = mt(TEAL, lit); hip = (x, y - s * lerp(.30, .075, k)); an = lerp(0, -.62, k); sh = (hip[0] + math.sin(an) * s * .25, hip[1] - math.cos(an) * s * .25); hd = (sh[0] + math.sin(an) * r * .75, sh[1] - r * .95); face.setdefault('halo', False); face.setdefault('tilt', -.20 * k)
    def leg_(i): dx = (.02, .09)[i] * s; kn = (x + s * lerp(.05, .23, k) + dx, y - s * lerp(.12, .20 + .03 * out, k)); an_ = (x + s * lerp(.06, .33, k) + dx + s * .06 * out, y + s * lerp(.12, -.10, out)); line(c, [hip, kn, an_], w * 1.9, ink); line(c, [hip, kn, an_], w * 1.2, mt('3A3F70', lit)); (foot29(c, an_[0] + s * .010, an_[1] - s * .012, s * .078, -.98 + .14 * math.sin(t * 9 + i * 2) * (wig > 0), lit, wig=wig * t) if out > .25 else None)
    def arm_(i): far = i == 0; a = (sh[0], sh[1] + s * .04); h = (x - s * lerp(.12, (.36, .30)[i], k * spread), y - s * lerp(.36, (.045, .02)[i], k)); e = joint(*a, *h, s * .15, s * .15, 1); line(c, [a, e, h], w * 1.75, ink); line(c, [a, e, h], w * .98, J); c.new_path(); c.arc(*h, w * .92, 0, 2 * math.pi); fill_stroke(c, mt(EMBER, lit), w * .42, ink)
    leg_(0); arm_(0); c.save(); c.translate(sh[0] - s * .085, sh[1] + s * .11); c.rotate(an * .9); rr(c, -s * .085, -s * .095, s * .17, s * .23, s * .05); fill_stroke(c, mt(SUN, lit), w * .5, ink); c.restore(); bow(c, sh[0] - s * .15, sh[1] + s * .04, s * .10, t, .5, clamp(lit + .2), ink)
    P_ = [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)]; line(c, P_, s * .190, ink); line(c, P_, s * .144, J); head(c, hd[0], hd[1], r, **face); leg_(1); h2 = (x + s * lerp(.16, -.02, k) , y - s * lerp(.30, .03, k)); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h2, s * .15, s * .15, -1); line(c, [a, e, h2], w * 1.75, ink); line(c, [a, e, h2], w * .98, J); c.new_path(); c.arc(*h2, w * .92, 0, 2 * math.pi); fill_stroke(c, mt(EMBER, lit), w * .42, ink); return hd, r

# ---------------- toward the sea ----------------
WAYS = [(1010, 1700), (905, 1400), (812, 1190), (735, 1050), (676, 950), (634, 875), (606, 818), (588, 775), (576, 740), (568, 712), (562, 690)]      # the poles seen from the beach, out to the box
def scal(x, t, A, z=1.0): return A * (math.sin(x * .0085 / z + t * .9) * .6 + math.sin(x * .021 / z - t * 1.6 + 1) * .4)
def edge29(k): return lerp(HZ29 + 9, 1486, (1 - clamp(k)) ** 1.7)
def seaview29(c, t, tod, k=1.0, sun=None, tod2=None, q=0.0, box=1.0, poles=1.0, skip=(0,), hz=HZ29, gl=.7, boat=None, still=0.0, lamp=0.0):
    """From the beach out to the sea. k: 0 the water is here, 1 it has gone to the horizon. sun: (x, y, r)."""
    P = TOD29[tod]; putsky29(c, tod, hz, tod2, q); P2 = TOD29[tod2] if tod2 else P
    if sun: sx, sy, sr = sun; glow(c, sx, sy, sr * 6, SUN_L, .62); c.save(); c.rectangle(-300, -300, W + 600, hz + 300); c.clip(); oval(c, sx, sy, sr, sr); fillc(c, 'FFF6D2'); c.restore()
    putsand29(c, tod, hz, tod2, q); (glitter29(c, t, P, hz, sun[0], 46, gl, 1750) if sun else None); ye = edge29(k); z = clamp((ye - hz) / 900) ; A = 3 + 34 * z
    if box > .02: box29(c, 556, 694, 62, P, t, legs=True, ring=False, sign_=False, lamp=lamp)
    if poles > .02: [pole29(c, x, y, hpole(y), P, 1, .03 * math.sin(i * 2.4)) for i, (x, y) in reversed(list(enumerate(WAYS))) if i not in skip and y >= ye - 4]
    E = [(x, ye + scal(x, t * (1 - still), A, .5 + z)) for x in range(-320, W + 341, 20)]; poly(c, [(-320, hz)] + E + [(W + 340, hz)]); S1, S2 = P['sea'], P2['sea']; lgrad(c, 0, hz, 0, max(ye + A, hz + 30), [(p, fd(a, b, q)) for p, a, b in zip((0, .25, .62, 1), S1, S2)]); c.fill(); R = random.Random(4)
    if z > .02:
        c.save(); poly(c, [(-320, hz)] + E + [(W + 340, hz)]); c.clip(); (glitter29(c, t, P, hz, sun[0], 60, 1.0, ye, 1.3) if sun else None)
        for i in range(60): v = R.random() ** 1.5; y = hz + 6 + (ye - hz) * v; L_ = (24 + 170 * v * z) * R.uniform(.5, 1.2); x = R.uniform(-100, W + 100) + 16 * math.sin(t + i); c.new_path(); c.move_to(x - L_ / 2, y); c.curve_to(x - L_ * .2, y - 9 * v, x + L_ * .2, y - 9 * v, x + L_ / 2, y); c.set_source_rgba(*P['foam'], .34 * (.5 + .5 * math.sin(t * 1.7 + i))); c.set_line_width(2 + 5 * v); c.stroke()
        (box29(c, 556, 694, 62, P, t, ring=False, sign_=False, lamp=lamp) if box > .02 else None); c.restore()
        for i, (x, y) in reversed(list(enumerate(WAYS))):
            if poles > .02 and i not in skip and y < ye - 4: h = hpole(y); c.save(); c.rectangle(x - h, y - 2 * h, 2 * h, 2 * h - h * .20); c.clip(); pole29(c, x, y, h, P, 0, .03 * math.sin(i * 2.4)); c.restore(); line(c, [(x - h * .09, y - h * .20), (x + h * .09, y - h * .20)], 3 + 7 * z, P['foam'], .9); line(c, [(x, y - h * .16), (x + 3 * math.sin(t * 3 + i), y + h * .30)], h * .07, rgb(P['dark']), .30)
    line(c, [(x, y + 5 + 16 * z) for x, y in E], 5 + 26 * z, rgb(P['dark']), .22); line(c, E, 5 + 20 * z, P['foam'], .98); line(c, [(x, y - 14 * z - 4) for x, y in E], 2 + 7 * z, P['foam'], .55); return P
def dinghy29(c, x, y, s, rot=0.0, lit=1.0, col='E8475F'):
    """A small rowboat, from the side. It floats while there is something to float on."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', -.52, -.30), ('C', -.44, -.02, -.34, .02, -.20, .02), ('L', .26, .02), ('C', .40, .0, .50, -.14, .56, -.36), ('C', .30, -.24, -.20, -.22, -.52, -.30), 'Z'); fill_stroke(c, mt(col, lit), .045, ink); path(c, ('M', -.52, -.30), ('C', -.20, -.22, .30, -.24, .56, -.36), ('L', .54, -.28), ('C', .28, -.16, -.20, -.14, -.49, -.22), 'Z'); fillc(c, mt('FFF6E9', lit)); path(c, ('M', -.52, -.30), ('C', -.20, -.22, .30, -.24, .56, -.36)); c.set_source_rgb(*ink); c.set_line_width(.045); c.stroke(); line(c, [(-.02, -.40), (.44, .06)], .06, ink); line(c, [(-.02, -.40), (.44, .06)], .026, mt('D9A066', lit)); c.restore()
def bigpole29(c, x, y, w, P, top=300):
    """The first pole, close to us."""
    ink = mink(P['lit']); oval(c, x, y, w * 1.25, w * .36); fillc(c, P['dark'], .55); rr(c, x - w / 2, top, w, y - top, w * .30); lgrad(c, x - w / 2, 0, x + w / 2, 0, ((0, mt('A67E66', P['lit'])), (.5, mt('8E6A58', P['lit'])), (1, mt('644A48', P['lit'])))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(15); c.stroke(); c.save(); rr(c, x - w / 2, top, w, y - top, w * .30); c.clip(); c.rectangle(x - w, top + w * .9, 2 * w, w * 1.1); fillc(c, mt('FFF6E9', P['lit'])); [line(c, [(x - w, top + w * q), (x + w, top + w * q)], 9, ink) for q in (.9, 2.0)]; R = random.Random(8); [line(c, [(x + w * R.uniform(-.4, .4), yy), (x + w * R.uniform(-.4, .4), yy + R.uniform(30, 90))], 5, ink, .35) for yy in range(int(top + w * 2.3), int(y - 90), 74)]
    for i in range(26): a, b = R.uniform(-.5, .5), R.random(); oval(c, x + a * w, y - 16 - 190 * b * b, 11, 9); fillc(c, fd('E6D9D2', P['dark'], .25)); c.new_path(); c.arc(x + a * w, y - 16 - 190 * b * b, 4, 0, 7); fillc(c, ink)
    c.restore(); rr(c, x - w / 2, top, w, y - top, w * .30); c.set_source_rgb(*ink); c.set_line_width(15); c.stroke()
def outsign29(c, x, y, s, words=('GONE OUT', 'BACK AT', '12:19 AM'), rot=0.0, lit=1.0):
    """A shop sign on a string. The sea has hung it up. x, y: the nail; s: its width."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); [line(c, [(0, 0), (k * .34, .30)], .034, ink) for k in (-1, 1)]; [line(c, [(0, 0), (k * .34, .30)], .014, mt('F2E2C4', lit)) for k in (-1, 1)]; rr(c, -.50, .29, 1.0, .74, .07); c.set_source_rgba(0, 0, 0, .22); c.save(); c.translate(.02, .03); c.fill(); c.restore(); rr(c, -.50, .29, 1.0, .74, .07); fill_stroke(c, mt('FFF6E9', lit), .042, ink); rr(c, -.455, .335, .91, .65, .05); c.set_source_rgb(*mt('2B7FD0', lit)); c.set_line_width(.018); c.stroke()
    text(c, words[0], 0, .525, .168, mt('2B7FD0', lit)); text(c, words[1], 0, .675, .118, ink); text(c, words[2], 0, .895, .212, mt('E8475F', lit)); c.new_path(); c.arc(0, 0, .035, 0, 7); fill_stroke(c, mt('C9D2E8', lit), .02, ink); c.restore()
def him29(c, x, y, s, t=0.0, boots='new', facing=1, feet=None, lit=1.0, fr=(0, 0), **k):
    """Him from the side, with what he has on his feet: new (his own), bare, old (the pair from the last pole) or none. fr: how far each foot is turned."""
    feet = feet or ((-.09, 0), (.09, 0)); r = heropack(c, x, y, s, t, feet=feet, facing=facing, lit=lit, **k)
    for i, (fx, fy) in enumerate(feet):
        X, Y = x + fx * s, y + fy * s
        if boots == 'bare': foot29(c, X - facing * s * .012, Y - s * .022, s * .062, fr[i], lit, facing)
        elif boots in ('new', 'old'): boot29(c, X - facing * s * .004, Y + s * .012, s * .150, lit, float(boots == 'old'), facing, fr[i], ('ribbon' if i else 'yellow') if boots == 'old' else 'yellow', 0, t)
    return r
def walk29(ph, a=.13, h=.06): return ((a * math.sin(ph), -h * max(0, math.cos(ph))), (-a * math.sin(ph), -h * max(0, -math.cos(ph))))
def conch29(c, x, y, s, rot=0.0, lit=1.0):
    """A shell to listen to."""
    ink = mink(lit); q, d, p_ = mt('FFD9BC', lit), mt('E0A287', lit), mt('FF9A94', lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, (dx, dy, w, h) in enumerate(((-.60, -.42, .10, .09), (-.49, -.34, .17, .14), (-.34, -.24, .25, .20))): oval(c, dx, dy, w, h, .65); fill_stroke(c, q if i % 2 else d, .055, ink)
    path(c, ('M', -.40, .06), ('C', -.44, -.36, .02, -.46, .26, -.22), ('C', .44, -.02, .50, .28, .62, .52), ('C', .36, .46, -.06, .52, -.24, .36), ('C', -.34, .28, -.39, .18, -.40, .06), 'Z'); fill_stroke(c, q, .06, ink); path(c, ('M', -.12, .10), ('C', -.04, -.10, .20, -.08, .28, .08), ('C', .36, .24, .42, .36, .50, .46), ('C', .26, .42, -.18, .40, -.12, .10), 'Z'); fill_stroke(c, p_, .045, ink); [line(c, [(-.30 + .12 * i, -.04 - .08 * i), (-.18 + .14 * i, -.22 - .02 * i)], .04, d) for i in range(3)]; c.restore()
def disc29(c, ch, x, y, r, col, k=1.0, sink=0.0, pole=1.0, tilt=0.0):
    """A or B, on a stake in the sand. sink: how much of it the mud has had already."""
    if k < .03: return
    c.save(); c.rectangle(x - 3 * r, y - 6 * r, 6 * r, 6 * r + 6); c.clip(); c.translate(x, y + sink * r * 3.4); c.rotate(tilt); c.scale(k, k); (line(c, [(0, 0), (0, -r * 1.6)], r * .30, INK), line(c, [(0, 0), (0, -r * 1.6)], r * .15, rgb('C99A6A'))) if pole > .5 else None; c.new_path(); c.arc(0, -r * 2.2, r, 0, 7); fill_stroke(c, rgb(col) if isinstance(col, str) else col, r * .17); c.new_path(); c.arc(0, -r * 2.2, r * .80, 0, 7); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(r * .05); c.stroke(); text(c, ch, 0, -r * 1.76, r * 1.30, PAPER, stroke=r * .16); c.restore()
# ---------------- from above ----------------
CHAN = [(60, 1760), (70, 1600), (120, 1440), (96, 1270), (150, 1110), (120, 950), (210, 820), (380, 752), (560, 742), (740, 770), (900, 720), (1010, 610), (1180, 560)]
BRAN = [([(120, 1440), (230, 1400), (300, 1330)], 1.4), ([(150, 1110), (270, 1080), (330, 1000)], 2.6), ([(210, 820), (300, 880), (400, 890)], 4.4), ([(560, 742), (570, 660), (640, 600)], 6.4), ([(740, 770), (800, 880), (900, 930)], 7.6), ([(900, 720), (980, 800), (1100, 830)], 8.6)]
def top29(c, x, y, rot=0.0, t=0.0, z=1.0, sw=0.0):
    """Him from straight above. rot 0: he looks down the picture."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z)
    for k_ in (-1, 1): P_ = [(0, 6), (k_ * 66, 22 + 30 * sw * k_)]; line(c, P_, 40, INK); line(c, P_, 22, TEAL)
    rr(c, -34, -62, 68, 44, 14); fill_stroke(c, SUN, 11); bow(c, 6, -52, 40, t, .4, 1); c.new_path(); c.arc(0, 0, 50, 0, 7); fill_stroke(c, EMBER, 12); path(c, ('M', -42, 28), ('C', -40, 92, 40, 92, 42, 28), ('C', 20, 46, -20, 46, -42, 28), 'Z'); fill_stroke(c, mix(EMBER, INK, .12), 11); c.new_path(); c.arc(0, -4, 8, 0, 7); fill_stroke(c, mix(EMBER, INK, .2), 6); c.restore()
LONG = [(300, 1470), (470, 1400), (700, 1330), (880, 1200), (900, 1030), (800, 890), (650, 790), (570, 670), (548, 560), (540, 470)]
def topboot29(c, x, y, rot, z): c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); rr(c, -.24, -.5, .48, 1.0, .22); fill_stroke(c, EMBER, .10); oval(c, 0, .20, .15, .19); fill_stroke(c, mix(INK, rgb('5A3040'), .5), .08); [line(c, [(-.11, -.10 - .11 * i), (.11, -.10 - .11 * i)], .05, SUN) for i in range(2)]; c.restore()
def long29(c, t, k=1.0):
    """Both ways from above, in the first sun: one is straight and has his boots in it, the other one has his footprints."""
    from assets_gator import smooth20
    P = TOD29['dawn']; c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 300, 0, 1900, ((0, 'FFE9C4'), (.45, 'F7C8B0'), (1, 'CFA0C0'))); c.fill(); R = random.Random(23)
    for i in range(150): x, y, L_ = R.uniform(-60, W + 60), R.uniform(470, 1660), R.uniform(50, 120); c.new_path(); c.move_to(x - L_ / 2, y); c.curve_to(x - L_ * .2, y - 11, x + L_ * .2, y + 11, x + L_ / 2, y); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(6); c.set_source_rgba(*(rgb('FFFBE8') if i % 2 else rgb('A87CA8')), .30); c.stroke()
    for x, y, a, b in ((180, 760, 120, 40), (940, 700, 90, 30), (620, 1080, 130, 44), (930, 1420, 150, 46), (120, 1240, 90, 34)): oval(c, x, y, a, b); lgrad(c, 0, y - b, 0, y + b, ((0, 'FFF3CF'), (1, 'FFCB9C'))); c.fill()
    E = [(x, 1668 + scal(x, t, 24, 1)) for x in range(-320, W + 341, 20)]; poly(c, E + [(W + 340, H + 500), (-320, H + 500)]); fillc(c, 'E9A8B0'); line(c, E, 26, P['foam']); line(c, [(x, y + 40) for x, y in E], 9, P['foam'], .6)
    poly(c, [(-400, -400), (W + 400, -400)] + [(x, 440 + scal(x, 0, 24, 1.2)) for x in range(W + 400, -401, -20)]); lgrad(c, 0, 100, 0, 460, ((0, 'E8A86A'), (1, 'FFE2A8'))); c.fill(); [line(c, [(x, y), (x + R.uniform(-14, 14), y - R.uniform(14, 34))], 6, rgb('8A6A5A')) for x, y in [(R.uniform(0, W), R.uniform(290, 420)) for _ in range(60)]]
    for i, (x, y, r_) in enumerate(((330, 366, .04), (480, 346, -.05), (640, 360, .03), (790, 346, -.03))): c.save(); c.translate(x, y); c.rotate(r_); rr(c, -46, -20, 104, 72, 4); fillc(c, INK, .22); rr(c, -52, -36, 104, 72, 4); fill_stroke(c, rgb(('9A6A8E', '6A7ABA', 'BA6A7A')[i % 3]), 9); line(c, [(-52, 0), (52, 0)], 7, INK); c.restore()
    A = [(236, 1400), (330, 460)]; way29(c, [A[0], (lerp(A[0][0], A[1][0], .5), 930), A[1]], 1, EMBER, 17, 17, .058, hz=-9e4, y1=9e4, a=.55); mx, my = 285, 950; oval(c, mx, my, 122, 92); fillc(c, 'A07C84'); oval(c, mx, my, 92, 66); fillc(c, '7E5C6E'); topboot29(c, mx - 30, my + 6, -.18, 84); topboot29(c, mx + 34, my - 4, .22, 84)
    Q = smooth20(LONG, 12); n = len(Q)
    for i in range(6, n, 11): x, y = Q[i]; g = Q[min(n - 1, i + 1)]; a = math.atan2(g[1] - y, g[0] - x); X, Y = x - 74 * math.sin(a) * -1, y + 74 * math.cos(a); line(c, [(X, Y), (X + 14, Y + 96)], 22, rgb('8A6A9A'), .42); c.new_path(); c.arc(X, Y, 20, 0, 7); fill_stroke(c, rgb('FFF6E9'), 9); c.new_path(); c.arc(X, Y, 7, 0, 7); fillc(c, '8E6A58')
    c.save(); c.translate(250, 1500); rr(c, -62, -40, 150, 130, 6); fillc(c, INK, .20); rr(c, -78, -62, 156, 124, 6); fill_stroke(c, rgb('A87C62'), 11); rr(c, -64, -50, 128, 100, 6); fill_stroke(c, rgb('D85A60'), 11); line(c, [(-64, 0), (64, 0)], 8, INK); c.restore(); m = k * (n - 1); st = 3.1; j = 0
    while j * st < m - 3: i = int(j * st); x, y = Q[i]; g = Q[min(n - 1, i + 1)]; a = math.atan2(g[1] - y, g[0] - x); s_ = (-1) ** j; print29(c, x - 15 * s_ * math.sin(a), y + 15 * s_ * math.cos(a), 46, a + math.pi / 2, s_, dict(P, dark='5A3E7E'), 1.5); j += 1
    i = min(n - 2, int(m)); x, y = lerp(Q[i][0], Q[i + 1][0], m - i), lerp(Q[i][1], Q[i + 1][1], m - i); a = math.atan2(Q[i + 1][1] - Q[i][1], Q[i + 1][0] - Q[i][0]); top29(c, x, y, a - math.pi / 2, t, .92, math.sin(t * 11))
def map29(c, t, k=0.0, tod='dusk', him=(570, 1090), look=1.0, you=True, sea=0.0, mood='calm'):
    """The same place from straight above: the beach is up, the sea is down. k: how far the water has come round him. look: the part of the world he is watching."""
    from assets_gator import smooth20
    P = TOD29[tod]; c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 300, 0, 1900, ((0, 'E8B8A0'), (.35, 'C796A4'), (.75, '9A7CA6'), (1, '7C6CA6'))); c.fill(); R = random.Random(17)
    for i in range(150): x, y, L_ = R.uniform(-60, W + 60), R.uniform(470, 1620), R.uniform(50, 120); c.new_path(); c.move_to(x - L_ / 2, y); c.curve_to(x - L_ * .2, y - 11, x + L_ * .2, y + 11, x + L_ / 2, y); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(6); c.set_source_rgba(*(rgb('FFE2CC') if i % 2 else rgb(P['dark'])), .20); c.stroke()
    Q = smooth20(CHAN, 14, False) if smooth20.__code__.co_argcount > 2 else smooth20(CHAN, 14); n = len(Q); wd = lambda i: 88 + 20 * math.sin(i * .21) + 26 * math.exp(-((i / n - .62) / .16) ** 2)
    B_ = [((smooth20(b, 10, False) if smooth20.__code__.co_argcount > 2 else smooth20(b, 10)), k0) for b, k0 in BRAN]
    for grow, col, a in ((20, 'FFE2CC', .35), (0, fd('8A6E98', P['dark'], .25), 1)):
        for i in range(0, n - 1): line(c, [Q[i], Q[i + 1]], wd(i) + grow, col if not isinstance(col, str) else rgb(col), a if grow == 0 else 1)
        for b, _ in B_: [line(c, [b[i], b[i + 1]], (46 - 26 * i / len(b)) + grow * .7, col if not isinstance(col, str) else rgb(col), 1) for i in range(len(b) - 1)]
    m = k * (n - 1); W1, W2 = fd(P['sea'][2], '3E86E0', .45), fd(P['sea'][1], 'BFE6FF', .55)
    if k > .005:
        for j in range(int(m)): line(c, [Q[j], Q[j + 1]], wd(j) - 6, W1)
        for b, k0 in B_:
            e = clamp((m / (n - 1) * 12 - k0) / 1.8); [line(c, [b[i], b[i + 1]], 40 - 26 * i / len(b), W1) for i in range(int(e * (len(b) - 1)))]
        for j in range(4, int(m) - 3, 9): u = (t * 1.6 + j * .37) % 1; p, q = Q[j], Q[min(n - 1, j + 5)]; line(c, [(lerp(p[0], q[0], u), lerp(p[1], q[1], u) + 18 * math.sin(j)), (lerp(p[0], q[0], u + .5), lerp(p[1], q[1], u + .5) + 18 * math.sin(j))], 7, W2, .8 * math.sin(math.pi * u))
        h = Q[min(n - 1, int(m))]; g = Q[max(0, int(m) - 3)]; a = math.atan2(h[1] - g[1], h[0] - g[0]); w_ = wd(int(m)) * .5; [(oval(c, h[0] - math.sin(a) * w_ * v + 12 * math.cos(a) * math.cos(v * 1.5), h[1] + math.cos(a) * w_ * v, 26, 22), fillc(c, P['foam'])) for v in (-.8, -.4, 0, .4, .8)]
    ys = lerp(1700, 1650, sea); E = [(x, ys + scal(x, t, 26, 1)) for x in range(-320, W + 341, 20)]; poly(c, E + [(W + 340, H + 500), (-320, H + 500)]); fillc(c, W1); line(c, E, 26, P['foam']); line(c, [(x, y + 40) for x, y in E], 9, P['foam'], .5)
    poly(c, [(-400, -400), (W + 400, -400)] + [(x, 470 + scal(x, 0, 24, 1.2)) for x in range(W + 400, -401, -20)]); lgrad(c, 0, 200, 0, 490, ((0, '5E4A86'), (1, 'D8A08E'))); c.fill(); [line(c, [(x, y), (x + R.uniform(-14, 14), y - R.uniform(14, 34))], 6, rgb('3E3168')) for x, y in [(R.uniform(0, W), R.uniform(290, 440)) for _ in range(60)]]
    for i, (x, y, r_) in enumerate(((330, 372, .04), (480, 350, -.05), (640, 366, .03), (790, 352, -.03))): glow(c, x, y + 20, 130, SUN, .40); c.save(); c.translate(x, y); c.rotate(r_); rr(c, -52, -36, 104, 72, 4); fill_stroke(c, rgb(('6A4A6E', '4A5A8A', '8A4A5A')[i % 3]), 9); line(c, [(-52, 0), (52, 0)], 7, INK); rr(c, 20, -26, 16, 16, 2); fill_stroke(c, rgb('E0A08A'), 6); c.restore()
    x, y = him
    if look > .02: c.new_path(); c.move_to(x, y); [c.line_to(x + 640 * math.sin(a), y + 640 * math.cos(a)) for a in [(-.62 + 1.24 * i / 12) for i in range(13)]]; c.close_path(); g = cairo.RadialGradient(x, y, 40, x, y, 640); g.add_color_stop_rgba(0, *SUN_L, .62 * look); g.add_color_stop_rgba(1, *SUN_L, 0); c.set_source(g); c.fill()
    for i in range(7): print29(c, x + 16 * (-1) ** i + 30 * math.sin(i * .7), y - 92 - 46 * i, 40, .1 * math.sin(i), (-1) ** i, P, .8 - .09 * i)
    top29(c, x, y, 0, t)
    if you: text(c, 'YOU', x + 140, y + 22, 58, PAPER, stroke=12)
# ---------------- the wall inside ----------------
def tally29(c, x, y, s, n, col, k=1.0, seed=0):
    R = random.Random(seed)
    for i in range(n):
        g, j = divmod(i, 5); X = x + g * s * 1.42 + (j * s * .24 if j < 4 else 0); a, b = ((X, y - s * .48 + R.uniform(-5, 5)), (X + R.uniform(-6, 6), y + s * .48 + R.uniform(-5, 5))) if j < 4 else ((X - s * .16, y + s * .30), (X + s * .90, y - s * .30)); e = k if i == n - 1 else 1
        if e > .02: line(c, [a, (lerp(a[0], b[0], e), lerp(a[1], b[1], e))], s * .105, col)
    return X, y
def wall29(c, t, k=0.0, lit=.9):
    """The inside of the box: white boards, and everybody who has been here. k: his own line."""
    c.set_source_rgb(*mt('D9CFC6', lit * .86)); c.paint()
    for i in range(-3, 14): y = 100 + 176 * i; c.rectangle(-300, y, W + 600, 172); lgrad(c, 0, y, 0, y + 172, ((0, mt('EFE6DC', lit)), (1, mt('CFC2BC', lit)))); c.fill(); line(c, [(-300, y - 2), (W + 300, y - 2)], 10, mt('6A5A72', lit), .85); R = random.Random(i + 20); [line(c, [(x, y + R.uniform(40, 130)), (x + R.uniform(60, 180), y + R.uniform(40, 130))], 4, mt('A8988E', lit), .45) for x in [R.uniform(-100, W) for _ in range(4)]]
    col = mt('3A3F70', lit); text(c, 'I TOOK A.', 540, 470, 150, mt('E8475F', lit)); [tally29(c, 166, y, 122, n, col, k if n < 20 else 1, 3 + i) for i, (y, n) in enumerate(((690, 20), (850, 20), (1010, 13)))]
    for w_, x, y, z, a, q in (('IT WAS SHORTER.', 610, 572, 66, -.02, '2B7FD0'), ('ME TOO', 260, 1170, 60, .06, '3A7A5A'), ('TWICE.', 872, 1020, 58, -.08, '8A4A9A')): c.save(); c.translate(x, y); c.rotate(a); text(c, w_, 0, 0, z, mt(q, lit)); c.restore()
def away29(c, x, y, s, ph=0.0, t=0.0, boots='new', lit=1.0, ribbon=True, climb=False):
    """Him from behind, walking away, or going up a ladder. x, y: the ground; s: his height; ph: where he is in his step."""
    ink = mink(lit); q = lambda v: mt(v, lit); b_ = .012 * s * abs(math.sin(ph)); hip, sh, r = (x, y - s * .30 - b_), (x, y - s * .55 - b_), s * .185
    for j in (-1, 1):
        h = max(0, j * math.sin(ph)); fx, fy = x + j * s * .070, y - h * s * (.16 if climb else .055); line(c, [(x + j * s * .055, hip[1]), (fx, fy - s * .05)], s * .100, ink); line(c, [(x + j * s * .055, hip[1]), (fx, fy - s * .05)], s * .052, q('3A3F70'))
        if boots == 'bare': oval(c, fx, fy - s * .022, s * .044, s * .032); fill_stroke(c, q(mix(MOON, GOLD, SUNNY[0])), s * .020, ink)
        else: rr(c, fx - s * .052, fy - s * .105, s * .104, s * .105, s * .026); fill_stroke(c, q(EMBER if boots == 'new' else 'C88462'), s * .020, ink); line(c, [(fx - s * .044, fy - s * .010), (fx + s * .044, fy - s * .010)], s * .022, ink)
        a = j * math.sin(ph) * .05 * s; P_ = [(x + j * s * .085, sh[1] + s * .05), (x + j * s * .150, sh[1] + s * .150), (x + j * s * .135, sh[1] + s * .245 + a)] if not climb else [(x + j * s * .085, sh[1] + s * .05), (x + j * s * .235, sh[1] - s * .10), (x + j * s * .150, sh[1] - s * (.37 - .10 * max(0, -j * math.sin(ph))))]; line(c, P_, s * .088, ink); line(c, P_, s * .050, q(TEAL)); c.new_path(); c.arc(P_[2][0], P_[2][1], s * .040, 0, 7); fill_stroke(c, q(EMBER), s * .020, ink)
    line(c, [(x, hip[1] - s * .01), (x, sh[1] + s * .055)], s * .235, ink); line(c, [(x, hip[1] - s * .01), (x, sh[1] + s * .055)], s * .190, q(TEAL)); rr(c, x - s * .108, sh[1] + s * .012, s * .216, s * .250, s * .055); fill_stroke(c, q(SUN), s * .024, ink); rr(c, x - s * .072, sh[1] + s * .150, s * .144, s * .085, s * .024); fill_stroke(c, q(mix(SUN, INK, .15)), s * .018, ink); (bow(c, x, sh[1] + s * .075, s * .105, t, .5, lit) if ribbon else None); c.save(); head(c, x, y - s * .745 - b_, r, face=False, halo=False, tilt=.05 * math.sin(ph)); c.restore()
def crabin29(c, x, y, s, t=0.0, up=1.0):
    """The one who lives in the boot now: eyes and claws over the rim. x, y: the rim."""
    col = rgb('FF5F4E'); c.save(); c.translate(x, y + s * .75 * (1 - up)); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): a = k * (.44 + .06 * math.sin(t * 9 + k)); yy = -.62 - .10 * math.sin(t * 9 + k * 1.2); line(c, [(k * .26, .02), (k * .50, -.26), (a, yy + .10)], .17, INK); line(c, [(k * .26, .02), (k * .50, -.26), (a, yy + .10)], .085, col); c.new_path(); c.arc(a, yy, .22, -math.pi * .32, math.pi * 1.32); c.line_to(a, yy + .02); c.close_path(); fill_stroke(c, col, .075); line(c, [(k * .13, -.10), (k * .15, -.38)], .10, INK); c.new_path(); c.arc(k * .15, -.42, .115, 0, 7); fill_stroke(c, (1, 1, 1), .055); c.new_path(); c.arc(k * .15 + .02, -.41, .05, 0, 7); fillc(c, INK)
    oval(c, 0, .06, .40, .27); fill_stroke(c, col, .075); c.new_path(); c.arc(0, -.02, .15, .2 * math.pi, .8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.05); c.stroke(); c.restore()
