"""Set pieces for Night 17: a railroad crossing in the prairie, looking along the track and across it, by night and at sunrise; a freight train from the front, from the side and from above, wheels that brake,
a car that comes apart and together again, an oak with a car in it, a deputy who writes everything down, her notebook with a choice drawn in it, a foil blanket, the blue sign, the sign, eighteen football fields, a board where trains are told to stop, a pizza with its seat belt on."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake

LOCO, LOCO_D, CREAM17, STEEL17, YEL17 = 'D8353B', 'A3202E', 'FFF1D6', '8E97B8', 'FFC23D'

# ---------------- the prairie ----------------
P17 = {
 'night': dict(sky=('030718', '0A1638', '1B3767', '2F6288'), g=('2A4468', '16264A', '0A1230'), far='122548', star=1.0, bed='3C4668', bedd='232C4C', road='2A3252', pole='0A1430', stub='3A5A80'),
 'dawn':  dict(sky=('4656B0', 'B9659F', 'FF8F5C', 'FFDB8E'), g=('F0B56A', 'B87446', '6E4250'), far='8A5078', star=0.0, bed='A8808A', bedd='7A5668', road='8A6A7C', pole='4A2E50', stub='FFD48A'),
}
_p17 = {}
def prairie17(tod='night', w=1500, h=2300, hz=950, seed=17, sky=True):
    """Two layers: sky, and a flat field with a grain elevator far away. Blit at (-210, -190): the horizon is then at 760."""
    key = (tod, w, h, hz)
    if key in _p17: return _p17[key]
    P = P17[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 20, w, h)
    if P['star']:
        for _ in range(150): c.new_path(); c.arc(R.uniform(0, w), R.uniform(0, hz - 60) ** 1.0, R.uniform(1.1, 3.0), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95))
        for i in range(26): soft(c, 200 + 46 * i + R.uniform(-30, 30), 640 - 21 * i + R.uniform(-40, 40), 150, 60, rgb('7FA0E8'), .07, -.42)      # the milky way
    else:
        for i in range(9): y = hz - 520 + 50 * i; x = R.uniform(0, w); [(oval(c, x + dx, y + dy, a, b), fillc(c, mix(rgb('FFB98A'), rgb('FF7F8A'), i / 9), .20)) for dx, dy, a, b in ((-120, 6, 190, 15), (60, -6, 230, 19), (230, 8, 150, 12))]
    f, c = surface(w, h, True)
    for x, a, b in ((170, 90, 190), (250, 60, 250), (322, 74, 160), (1210, 60, 120), (1268, 40, 170)): c.rectangle(x, hz - b, a, b + 30); fillc(c, P['far']); path(c, ('M', x - 6, hz - b), ('L', x + a / 2, hz - b - a * .42), ('L', x + a + 6, hz - b), 'Z'); fillc(c, P['far'])      # a grain elevator
    for i in range(34): x = R.uniform(0, w); q = R.uniform(14, 44); oval(c, x, hz + 4, q * 1.4, q); fillc(c, mix(rgb(P['far']), rgb(P['g'][0]), R.uniform(0, .35)))
    g = cairo.LinearGradient(0, hz, 0, h); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in zip((0, .28, 1), P['g'])]; c.rectangle(0, hz + 6, w, h); c.set_source(g); c.fill()
    for i in range(24):      # rows of stubble
        y = hz + 16 + 2.2 * i * i; ln = 7 + i * 2.6; n = int(w / (16 + i * 6)); c.set_source_rgba(*rgb(P['stub']), .30 + .012 * i); c.set_line_width(2.0 + i * .34); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(n): x = (j + .5 * (i % 2) + R.uniform(-.2, .2)) * w / n; c.new_path(); c.move_to(x, y); c.line_to(x + R.uniform(-3, 3), y - ln); c.stroke()
    _p17[key] = (s, f); return _p17[key]
def field17(c, tod='night', t=0.0, dx=-210, dy=-190, sun=None):
    """Painted past its own edges. sun: (x, y, r, k)."""
    for i in (0, 1):
        c.set_source_surface(prairie17(tod)[i], dx, dy); q = c.get_source(); q.set_extend(cairo.EXTEND_PAD); c.paint()
        if i == 0 and sun: x, y, r, k = sun; rays(c, x, y, t * .5, .26 * k, 18); sun_(c, x, y, r, t, k)
def oak17(c, x, y, s, lit=1.0, seed=5):
    """A big bare tree. x, y: ground; s: height."""
    key = ('oak', s, seed, lit)
    if key not in _p17:
        q, k = surface(int(s * 1.5), int(s * 1.1), True); R = random.Random(seed); col = mt('5A3A3E', lit); ink = mink(lit); B = []
        def br(x0, y0, a, L_, w_, d):
            x1, y1 = x0 + math.cos(a) * L_, y0 + math.sin(a) * L_; B.append((x0, y0, x1, y1, w_, d))
            if d: [br(x1, y1, a + b + R.uniform(-.16, .16), L_ * R.uniform(.68, .82), w_ * .66, d - 1) for b in ((-.50, .46) if d % 2 else (-.58, .05, .55))]
        br(s * .75, s * 1.06, -math.pi / 2, s * .30, s * .070, 5)
        for grow, cc in ((s * .016, ink), (0, col)): [line(k, [(a, b), (d_, e)], w_ + grow * (1 if w_ > s * .012 else .5), cc) for a, b, d_, e, w_, d in B]
        _p17[key] = q
    c.set_source_surface(_p17[key], x - s * .75, y - s * 1.06); c.paint()

# ---------------- looking along the track ----------------
VX17, VY17 = 540, 760
def tx17(y, side): return VX17 + side * (y - VY17) * .30      # a rail at height y
def track17(c, t=0.0, tod='night', glow_=0.0, road=True, signs=True, dx=-210, sun=None, blue=1.0, plates=None):
    """The camera stands between the rails. glow_: how much light comes down the track; plates(c): drawn on the road before the car."""
    P = P17[tod]; field17(c, tod, t, dx, sun=sun); lit = 1.0 if tod == 'dawn' else .82
    if glow_ > .01: glow(c, VX17, VY17 - 10, 900, rgb('FFF0C0'), .70 * glow_)
    for i in range(7): z = 1.18 ** (i * 3.2); yy = VY17 + 520 / z; x = VX17 - 640 / z; h = 620 / z; line(c, [(x, yy - 60 / z), (x, yy - h)], max(3, 24 / z), rgb(P['pole'])); line(c, [(x - 60 / z, yy - h * .92), (x + 60 / z, yy - h * .92)], max(2, 13 / z), rgb(P['pole']))      # telegraph poles
    poly(c, [(VX17 - 10, VY17), (VX17 + 10, VY17), (VX17 + 640, 1960), (VX17 - 640, 1960)]); lgrad(c, 0, VY17, 0, H, ((0, P['bedd'], 1), (.3, P['bed'], 1), (1, P['bed'], 1))); c.fill(); R = random.Random(3)
    for _ in range(170): v = R.random() ** .55; y = VY17 + 1180 * v; x = VX17 + R.uniform(-.53, .53) * (y - VY17); r = 1.5 + 8 * v; oval(c, x, y, r * 1.3, r * .8); fillc(c, mix(rgb(P['bed']), (1, 1, 1) if R.random() < .4 else (0, 0, .1), .22))
    y = 1980.0; ys = []
    while y > VY17 + 12: ys.append(y); y = VY17 + (y - VY17) * .885
    for y in ys[::-1]: k = (y - VY17) / 1160; x = (y - VY17) * .40; rr(c, VX17 - x, y - 26 * k, 2 * x, 46 * k + 1, 8 * k); fill_stroke(c, mix(rgb('6E4A3E') if tod == 'dawn' else rgb('3A3450'), rgb(P['bedd']), .25), max(1, 9 * k), mink(lit))
    for sd in (-1, 1):
        for w0, w1, col in ((1.5, 34, INK), (1, 22, rgb('5A6488') if tod == 'night' else rgb('B98C92')), (.6, 7, rgb('DCE6FF') if tod == 'night' else rgb('FFF1D6'))): poly(c, [(VX17 + sd * 1 - w0 / 2, VY17), (VX17 + sd * 1 + w0 / 2, VY17), (tx17(1980, sd) + w1 / 2, 1980), (tx17(1980, sd) - w1 / 2, 1980)]); fillc(c, col, 1 if col == INK else .95)
    if glow_ > .01: [(poly(c, [(VX17 - 1, VY17), (VX17 + 1, VY17), (tx17(1980, sd) + 9, 1980), (tx17(1980, sd) - 9, 1980)]), lgrad(c, 0, VY17, 0, 1700, ((0, rgb('FFF6D8'), glow_), (1, rgb('FFF6D8'), 0))), c.fill()) for sd in (-1, 1)]
    if road:      # the road goes straight across
        y0, y1 = 1112, 1322; c.rectangle(-300, y0, W + 600, y1 - y0); fillc(c, P['road']); c.rectangle(-300, y0 - 12, W + 600, 14); fillc(c, mix(rgb(P['road']), (1, 1, 1), .22)); c.rectangle(-300, y1 - 2, W + 600, 14); fillc(c, mix(rgb(P['road']), INK, .45))
        for i in range(6): a, b = tx17(y0, -1), tx17(y0, 1); a1, b1 = tx17(y1, -1), tx17(y1, 1); u0, u1 = i / 6 + .012, (i + 1) / 6 - .012; poly(c, [(lerp(a, b, u0), y0 + 4), (lerp(a, b, u1), y0 + 4), (lerp(a1, b1, u1), y1 - 4), (lerp(a1, b1, u0), y1 - 4)]); fillc(c, mix(rgb('8A5E48') if tod == 'dawn' else rgb('4A4058'), rgb(P['road']), .12 + .12 * (i % 2)))      # planks between the rails
        for sd in (-1, 1):
            poly(c, [(tx17(y0, sd) - 7, y0), (tx17(y0, sd) + 7, y0), (tx17(y1, sd) + 11, y1), (tx17(y1, sd) - 11, y1)]); fillc(c, rgb('AEB8DA') if tod == 'night' else rgb('FFE9CC')); X = VX17 + sd * 420; poly(c, [(X - 12, y0 + 6), (X + 12, y0 + 6), (X + sd * 60 + 16, y1 - 6), (X + sd * 60 - 16, y1 - 6)]); fillc(c, 'F4F1FF', .75 * lit)      # the line where one waits
    if plates: plates(c)
    if signs: crossbuck17(c, 178, 1120, 520, lit, blue)
def crossbuck17(c, x, y, s, lit=1.0, blue=1.0):
    """RAILROAD CROSSING, and a small blue sign on the same post. x, y: ground; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); line(c, [(x, y), (x, y - s)], s * .042, ink); line(c, [(x, y), (x, y - s * .99)], s * .022, q('C9D0EE'))
    for a, w in ((.62, 'CROSSING'), (-.62, 'RAILROAD')): c.save(); c.translate(x, y - s * .84); c.rotate(a); rrect_(c, -s * .33, -s * .062, s * .66, s * .124, s * .012, q('F6F6FF'), s * .018, ink); text(c, w, 0, s * .030, s * .092, ink, track=s * .006); c.restore()
    if blue > .02: rrect_(c, x - s * .105, y - s * .52, s * .21, s * .15, s * .012, q('2E62D9'), s * .014, ink); [(c.rectangle(x - s * .075, y - s * .495 + i * s * .032, s * (.15 if i != 1 else .11), s * .014), fillc(c, q('FFFFFF'), .95)) for i in range(3)]

# ---------------- the train ----------------
def loco17(c, x, y, s, t=0.0, lit=1.0, beam=1.0, face=0.0, sway=0.0, rot=0.0):
    """Head on. x, y: between the rails; s: width. face: how shocked the engineer looks (0: nobody at the window)."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = .022; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.save(); c.translate(x + sway * s * .012 * math.sin(t * 31), y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1): rrect_(c, k * .30 - .035, -.10, .07, .14, .01, q('3A4060'), lw * .8, ink)
    path(c, ('M', -.44, -.36), ('L', -.44, -1.18), ('C', -.42, -1.34, -.30, -1.40, 0, -1.41), ('C', .30, -1.40, .42, -1.34, .44, -1.18), ('L', .44, -.36), 'Z'); fs(LOCO); path(c, ('M', -.44, -1.17), ('C', -.42, -1.34, -.30, -1.40, 0, -1.41), ('C', .30, -1.40, .42, -1.34, .44, -1.17), 'Z'); fs(LOCO_D)
    for k in (-1, 1):
        rrect_(c, k * .20 - .155, -1.16, .31, .23, .035, q('12183E'), lw, ink); poly(c, [(k * .20 - .10, -1.15), (k * .20 - .03, -1.15), (k * .20 - .09, -.94), (k * .20 - .15, -.94)]); fillc(c, (1, 1, 1), .16)
        rrect_(c, k * .245 - .115, -1.292, .23, .085, .02, q('FFF8E0'), lw * .7, ink); text(c, '1240', k * .245, -1.222, .078, ink)
    if face > .02: c.save(); rr(c, .055, -1.155, .29, .22, .03); c.clip(); c.new_path(); c.arc(.20, -.985, .088, 0, 2 * math.pi); fill_stroke(c, q('C98A62'), .014, ink); path(c, ('M', .10, -1.03), ('C', .10, -1.12, .30, -1.12, .30, -1.03), 'Z'); fill_stroke(c, q('4B5FA8'), .014, ink); [(oval(c, .20 + e * .034, -.995, .022, .028 + .010 * face), fill_stroke(c, q('FFFFFF'), .008, ink), c.new_path(), c.arc(.20 + e * .034, -.992, .009, 0, 2 * math.pi), fillc(c, ink)) for e in (-1, 1)]; oval(c, .20, -.935, .016, .012 + .020 * face); fillc(c, q('5A1C2C')); c.restore()
    path(c, ('M', -.235, -.36), ('L', -.235, -.80), ('C', -.22, -.87, .22, -.87, .235, -.80), ('L', .235, -.36), 'Z'); fs(LOCO); poly(c, [(-.225, -.62), (.225, -.62), (.225, -.52), (-.225, -.52)]); fillc(c, q(CREAM17)); text(c, 'NIGHT FREIGHT', 0, -.545, .062, q(LOCO_D)); rr(c, -.07, -.80, .14, .13, .03); c.set_source_rgb(*ink); c.set_line_width(lw * .6); c.stroke(); c.new_path(); c.arc(0, -.735, .030, 0, 2 * math.pi); fillc(c, q('EEF0FF'))      # a small moon on the nose
    for k in (-1, 1): [line(c, [(k * dx, -.37), (k * dx, -.70)], .024, ink) or line(c, [(k * dx, -.37), (k * dx, -.70)], .012, q('F4F1FF')) for dx in (.30, .42)]; line(c, [(k * .30, -.70), (k * .42, -.70)], .024, ink); line(c, [(k * .30, -.70), (k * .42, -.70)], .012, q('F4F1FF'))
    rrect_(c, -.50, -.40, 1.0, .075, .02, q('2A2E4E'), lw * .8, ink); P = [('M', -.53, -.31), ('L', .53, -.31), ('L', .47, -.02), ('C', .3, .05, -.3, .05, -.47, -.02), 'Z']; path(c, *P); fs('23274A'); c.save(); path(c, *P); c.clip(); [(poly(c, [(i * .13, .1), (i * .13 + .065, .1), (i * .13 + (.17 if i >= 0 else -.04), -.4), (i * .13 + (.105 if i >= 0 else -.105), -.4)]), fillc(c, q(YEL17))) for i in range(-5, 5)]; c.restore(); path(c, *P); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); rrect_(c, -.075, -.27, .15, .15, .03, q('5A6284'), lw * .8, ink); rrect_(c, -.035, -.235, .07, .09, .02, q('23274A'), lw * .6, ink)
    L_ = ((-.045, -1.325, .036), (.045, -1.325, .036), (-.345, -.455, .046), (.345, -.455, .046))
    for lx, ly, r in L_: c.new_path(); c.arc(lx, ly, r, 0, 2 * math.pi); fill_stroke(c, mix(q('8E97B8'), rgb('FFFBE6'), min(1, beam)), lw * .7, ink)
    if beam > .02: [(glow(c, lx, ly, r * 13, rgb('FFF0B8'), .55 * min(1, beam)), glow(c, lx, ly, r * 3.4, (1, 1, .95), min(1, beam))) for lx, ly, r in L_]
    c.restore()
def dots17(c, x, y, s, k=1.0):
    """The same train when it is still far away: three lights."""
    for dx, dy, r in ((0, -1.3, 1.0), (-.34, -.45, .85), (.34, -.45, .85)): X, Y = x + dx * s, y + dy * s; glow(c, X, Y, max(26, s * .50) * r, rgb('FFF0B8'), .75 * k); glow(c, X, Y, max(9, s * .13) * r, (1, 1, .95), k); c.new_path(); c.arc(X, Y, max(3, s * .04) * r, 0, 2 * math.pi); fillc(c, (1, 1, .96), k)
def wheels17(c, xs, y, r, roll, lit=1.0):
    for x in xs: c.new_path(); c.arc(x, y - r, r, 0, 2 * math.pi); fill_stroke(c, mt('4A5070', lit), r * .22, mink(lit)); c.new_path(); c.arc(x, y - r, r * .55, 0, 2 * math.pi); fill_stroke(c, mt('8E97B8', lit), r * .14, mink(lit)); [line(c, [(x + math.cos(roll + a) * r * .15, y - r + math.sin(roll + a) * r * .15), (x + math.cos(roll + a) * r * .5, y - r + math.sin(roll + a) * r * .5)], r * .12, mink(lit)) for a in (0, 2.094, 4.189)]
def side17(c, x, y, s, t=0.0, v=1.0, n=8, lit=1.0, beam=1.0, sparks=0.0, seed=2):
    """The whole train from the side, running to the right. x: its nose, y: rail; s: length of the locomotive. v: how fast its wheels turn."""
    q = lambda col: mt(col, lit); ink = mink(lit); lw = s * .012; roll = x / (s * .034) if v else 0; r = s * .036; c.save(); c.translate(x, y); c.set_line_join(cairo.LINE_JOIN_ROUND)
    COL = ('4B8FE0', 'C97A3A', '5FA56A', '7A5AB0', 'D9A62E', '9A3F4E', '3F8F9A'); px = -s * 1.04
    for i in range(n):
        L_ = s * (.86, .70, .92, .74)[i % 4]; x0 = px - L_; kind = i % 4
        if x + x0 < W + 400 and x + px > -400:
            line(c, [(px - s * .01, -s * .075), (px + s * .05, -s * .075)], lw * 1.6, ink)
            if kind == 1: path(c, ('M', x0 + s * .05, -s * .30), ('C', x0 + s * .0, -s * .30, x0 + s * .0, -s * .10, x0 + s * .05, -s * .10), ('L', px - s * .05, -s * .10), ('C', px, -s * .10, px, -s * .30, px - s * .05, -s * .30), 'Z'); fill_stroke(c, q('2C3254'), lw, ink); rrect_(c, x0 + L_ * .44, -s * .345, L_ * .12, s * .05, s * .01, q('4A5070'), lw * .8, ink); line(c, [(x0 + s * .08, -s * .255), (px - s * .08, -s * .255)], lw * .8, (1, 1, 1), .25)
            elif kind == 3: poly(c, [(x0 + s * .02, -s * .30), (px - s * .02, -s * .30), (px - s * .08, -s * .09), (x0 + s * .08, -s * .09)]); fill_stroke(c, q(COL[(i + seed) % 7]), lw, ink); [line(c, [(x0 + L_ * u, -s * .29), (x0 + L_ * (u * .92 + .04), -s * .10)], lw * .6, ink, .55) for u in (.2, .35, .5, .65, .8)]; path(c, ('M', x0 + s * .04, -s * .30), ('C', x0 + L_ * .3, -s * .37, x0 + L_ * .7, -s * .35, px - s * .04, -s * .30), 'Z'); fill_stroke(c, q('E9C46A'), lw * .8, ink)      # corn
            else: rrect_(c, x0 + s * .01, -s * .345, L_ - s * .02, s * .255, s * .012, q(COL[(i * 2 + seed) % 7]), lw, ink); rrect_(c, x0 + L_ * .40, -s * .325, L_ * .20, s * .215, s * .008, q(mix(rgb(COL[(i * 2 + seed) % 7]), INK, .16)), lw * .7, ink); [line(c, [(x0 + L_ * u, -s * .33), (x0 + L_ * u, -s * .10)], lw * .5, ink, .4) for u in (.1, .2, .3, .7, .8, .9)]
            line(c, [(x0 + s * .02, -s * .085), (px - s * .02, -s * .085)], lw * 2.2, ink); wheels17(c, (x0 + s * .09, x0 + s * .17, px - s * .17, px - s * .09), 0, r, roll, lit)
        px = x0 - s * .05
    # the locomotive
    rrect_(c, -s * .98, -s * .40, s * .66, s * .27, s * .015, q(LOCO), lw, ink); [rrect_(c, -s * .93 + s * .085 * i, -s * .37, s * .055, s * .10, s * .006, q(LOCO_D), lw * .6, ink) for i in range(6)]; rrect_(c, -s * .98, -s * .245, s * .66, s * .035, 0, q(CREAM17), lw * .5, ink)
    path(c, ('M', -s * .33, -s * .13), ('L', -s * .33, -s * .43), ('C', -s * .32, -s * .46, -s * .15, -s * .46, -s * .135, -s * .43), ('L', -s * .115, -s * .30), ('L', -s * .01, -s * .27), ('L', 0, -s * .13), 'Z'); fill_stroke(c, q(LOCO), lw, ink); path(c, ('M', -s * .325, -s * .245), ('L', -s * .105, -s * .245), ('L', -s * .005, -s * .225), ('L', -s * .003, -s * .19), ('L', -s * .325, -s * .21), 'Z'); fillc(c, q(CREAM17)); rrect_(c, -s * .29, -s * .40, s * .11, s * .085, s * .012, q('12183E'), lw * .8, ink); rrect_(c, -s * .165, -s * .395, s * .035, s * .08, s * .008, q('12183E'), lw * .7, ink)
    line(c, [(-s * 1.0, -s * .115), (s * .01, -s * .115)], s * .030, ink); line(c, [(-s * 1.0, -s * .115), (s * .01, -s * .115)], s * .014, q(YEL17)); path(c, ('M', -s * .06, -s * .10), ('L', s * .03, -s * .10), ('L', s * .05, -s * .01), ('L', -s * .04, -s * .01), 'Z'); fill_stroke(c, q('23274A'), lw * .8, ink); rrect_(c, -s * .68, -s * .10, s * .28, s * .06, s * .02, q('23274A'), lw * .8, ink); wheels17(c, (-s * .90, -s * .82, -s * .74, -s * .32, -s * .24, -s * .16), 0, r * 1.1, roll, lit)
    if beam > .02: bx, by = -s * .13, -s * .445; lgrad(c, bx, 0, bx + s * 1.5, 0, ((0, rgb('FFF3C4'), .55 * beam), (1, rgb('FFF3C4'), 0))); poly(c, [(bx, by - s * .01), (bx + s * 1.5, by - s * .16), (bx + s * 1.5, s * .02), (bx, by + s * .02)]); c.fill(); glow(c, bx + s * .01, by, s * .16, (1, 1, .9), .95 * beam); glow(c, -s * .005, -s * .15, s * .14, (1, 1, .9), .85 * beam)
    if sparks > .02:
        R = random.Random(int(t * 30))
        for wx in (-.90, -.74, -.32, -.16): [line(c, [(wx * s - a, -b), (wx * s - a - R.uniform(10, 40), -b - R.uniform(-4, 18))], R.uniform(3, 6), rgb(('FFF3B0', 'FFC23D', 'FF8A3D')[j % 3]), sparks) for j in range(6) for a, b in [(R.uniform(0, 70), R.uniform(0, 26))]]
    c.restore()
def brake17(c, x, y, r, t=0.0, lit=1.0, k=1.0):
    """One steel wheel and a brake shoe, very close. k: how hard."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = r * .055; rot = t * lerp(9, 2.5, k); rrect_(c, -80, y + r * .02, W + 160, r * .22, 0, q('AEB8DA'), lw, ink); rrect_(c, -80, y + r * .20, W + 160, r * .16, 0, q('5A6488'), lw, ink); c.new_path(); c.arc(x, y - r, r * 1.09, 0, 2 * math.pi); fill_stroke(c, q('5A6284'), lw, ink); c.new_path(); c.arc(x, y - r, r, 0, 2 * math.pi); fill_stroke(c, q('8E97B8'), lw * .8, ink); c.new_path(); c.arc(x, y - r, r * .74, 0, 2 * math.pi); fill_stroke(c, q('5A6284'), lw * .8, ink)
    for i in range(6): a = rot + i * math.pi / 3; line(c, [(x + math.cos(a) * r * .22, y - r + math.sin(a) * r * .22), (x + math.cos(a) * r * .66, y - r + math.sin(a) * r * .66)], r * .10, ink)
    c.new_path(); c.arc(x, y - r, r * .24, 0, 2 * math.pi); fill_stroke(c, q('C9D0EE'), lw, ink); c.save(); c.translate(x + r * 1.16 + r * .12 * (1 - k), y - r); path(c, ('M', -r * .02, -r * .46), ('C', r * .10, -r * .20, r * .10, r * .20, -r * .02, r * .46), ('L', r * .20, r * .46), ('L', r * .26, 0), ('L', r * .20, -r * .46), 'Z'); fill_stroke(c, q('D8353B'), lw, ink); rrect_(c, r * .22, -r * .10, r * .9, r * .20, r * .03, q('4A5070'), lw, ink); c.restore()
    R = random.Random(int(t * 30))
    for px, py, a0 in ((x + r * 1.05, y - r * .74, 1.9), (x + r * .1, y, -2.7)): glow(c, px, py, r * .7, rgb('FFB347'), .7 * k); [line(c, [(px + math.cos(a) * d, py + math.sin(a) * d), (px + math.cos(a) * (d + l), py + math.sin(a) * (d + l))], R.uniform(5, 11), rgb(('FFF7DA', 'FFC23D', 'FF8A3D')[j % 3]), k) for j in range(20) for a, d, l in [(a0 + R.uniform(-.55, .55), R.uniform(10, r * .9), R.uniform(24, 90))]]
def top17(c, x, y, w, n=5, lit=1.0, beam=1.0, down=True):
    """The train from straight above, running down the screen. x, y: its nose; w: its width."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = w * .07; COL = ('4B8FE0', 'C97A3A', '5FA56A', '7A5AB0', 'D9A62E', '9A3F4E'); yy = y - w * 5.0
    for i in range(n): h = w * (4.4, 3.6, 4.8)[i % 3]; rrect_(c, x - w * .46, yy - h - w * .2, w * .92, h, w * .08, q(COL[i % 6]), lw, ink); [line(c, [(x - w * .46, yy - w * .2 - h * u), (x + w * .46, yy - w * .2 - h * u)], lw * .5, ink, .5) for u in (.2, .4, .6, .8)]; yy -= h + w * .3
    if beam > .02: lgrad(c, 0, y, 0, y + w * 5, ((0, rgb('FFF3C4'), .6 * beam), (1, rgb('FFF3C4'), 0))); poly(c, [(x - w * .4, y - w * .2), (x + w * .4, y - w * .2), (x + w * 1.6, y + w * 5), (x - w * 1.6, y + w * 5)]); c.fill()
    path(c, ('M', x - w * .5, y - w * 5), ('L', x + w * .5, y - w * 5), ('L', x + w * .5, y - w * .35), ('C', x + w * .4, y - w * .02, x - w * .4, y - w * .02, x - w * .5, y - w * .35), 'Z'); fill_stroke(c, q(LOCO), lw, ink); rrect_(c, x - w * .40, y - w * 1.9, w * .80, w * .8, w * .08, q(LOCO_D), lw * .7, ink); rrect_(c, x - w * .30, y - w * 1.28, w * .60, w * .2, w * .04, q('12183E'), lw * .6, ink); [(c.new_path(), c.arc(x, y - w * v, w * .20, 0, 2 * math.pi), fill_stroke(c, q('5A6284'), lw * .6, ink)) for v in (2.6, 3.3, 4.0)]; [(c.new_path(), c.arc(x + k * w * .28, y - w * .22, w * .09, 0, 2 * math.pi), fillc(c, 'FFFBE6')) for k in (-1, 1)]

# ---------------- the car, in one piece and in many ----------------
def tire17(c, x, y, r, rot=0.0, lit=1.0): c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, mt('2A2C52', lit), r * .16, mink(lit)); c.new_path(); c.arc(x, y, r * .50, 0, 2 * math.pi); fill_stroke(c, mt('C9D0EE', lit), r * .13, mink(lit)); [line(c, [(x + math.cos(rot + a) * r * .10, y + math.sin(rot + a) * r * .10), (x + math.cos(rot + a) * r * .42, y + math.sin(rot + a) * r * .42)], r * .09, mink(lit)) for a in (0, 1.257, 2.513, 3.77, 5.027)]
def slice17(c, x, y, s, rot=0.0, lit=1.0):
    """Pepperoni."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', -.42, -.40), ('C', -.2, -.52, .2, -.52, .42, -.40), ('L', .04, .58), ('C', .02, .64, -.02, .64, -.04, .58), 'Z'); fill_stroke(c, q('FFD25A'), .07, ink); path(c, ('M', -.45, -.36), ('C', -.52, -.52, -.36, -.60, -.26, -.55), ('C', -.1, -.62, .1, -.62, .26, -.55), ('C', .36, -.60, .52, -.52, .45, -.36), ('C', .2, -.46, -.2, -.46, -.45, -.36), 'Z'); fill_stroke(c, q('D9924A'), .07, ink); [(c.new_path(), c.arc(dx, dy, r, 0, 2 * math.pi), fill_stroke(c, q('D8353B'), .045, ink)) for dx, dy, r in ((-.16, -.20, .11), (.17, -.12, .11), (.01, .16, .10))]; path(c, ('M', .10, .34), ('L', .11, .52), ('C', .13, .58, .18, .56, .17, .50), ('L', .16, .22), 'Z'); fillc(c, q('FFD25A')); c.restore()
def piece17(c, kind, x, y, s, rot=0.0, lit=1.0):
    """One part of his car. s: about its size."""
    q = lambda v: mt(v, lit); ink = mink(lit)
    if kind == 'tire': return tire17(c, x, y, s * .5, rot, lit)
    if kind == 'slice': return slice17(c, x, y, s, rot, lit)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .06
    if kind == 'door': path(c, ('M', -.42, .46), ('L', -.46, -.08), ('L', -.20, -.50), ('L', .40, -.50), ('L', .44, .46), 'Z'); fill_stroke(c, q(TEAL), lw, ink); path(c, ('M', -.34, -.08), ('L', -.14, -.40), ('L', .32, -.40), ('L', .33, -.08), 'Z'); fill_stroke(c, q('1B2154'), lw * .8, ink); rr(c, .10, .04, .22, .07, .03); fillc(c, ink)
    elif kind == 'hood': path(c, ('M', -.55, .10), ('C', -.3, -.22, .3, -.22, .55, .10), ('L', .44, .24), ('C', .2, .0, -.2, .0, -.44, .24), 'Z'); fill_stroke(c, q(TEAL), lw, ink)
    elif kind == 'wheel': c.new_path(); c.arc(0, 0, .42, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.20); c.stroke_preserve(); c.set_source_rgb(*q('5A53B0')); c.set_line_width(.10); c.stroke(); [line(c, [(0, 0), (.38 * math.cos(a), .38 * math.sin(a))], .15, ink) for a in (0, math.pi, math.pi / 2)]; [line(c, [(0, 0), (.38 * math.cos(a), .38 * math.sin(a))], .07, q('5A53B0')) for a in (0, math.pi, math.pi / 2)]; c.new_path(); c.arc(0, 0, .13, 0, 2 * math.pi); fill_stroke(c, q('453E90'), .05, ink)
    elif kind == 'bumper': rrect_(c, -.6, -.09, 1.2, .18, .08, q('C9D0EE'), lw, ink)
    elif kind == 'plate': rrect_(c, -.42, -.22, .84, .44, .05, q('FFF6E9'), lw, ink); text(c, 'MOON 1', 0, .10, .22, q('D8353B'))
    elif kind == 'pipe': path(c, ('M', -.5, .05), ('C', -.3, .05, -.3, -.12, -.1, -.12), ('L', .3, -.12), ('C', .46, -.12, .46, .12, .3, .12), ('L', -.1, .12), 'Z'); fill_stroke(c, q('8E97B8'), lw, ink)
    elif kind == 'light': c.new_path(); c.arc(0, 0, .26, 0, 2 * math.pi); fill_stroke(c, q('FFF3B8'), lw, ink)
    elif kind == 'seat': rrect_(c, -.26, -.52, .50, .72, .14, q('544CA6'), lw, ink); rrect_(c, -.30, .08, .66, .28, .10, q('4A4396'), lw, ink)
    elif kind == 'bear': bear17(c, 0, 0, 1.0, lit)
    elif kind == 'pack': rrect_(c, -.36, -.42, .72, .88, .20, q(SUN), lw, ink); rrect_(c, -.25, .02, .50, .30, .08, q(mix(SUN, INK, .15)), lw * .8, ink); rrect_(c, -.12, -.54, .24, .14, .06, q(mix(SUN, INK, .15)), lw * .7, ink)
    elif kind == 'box': rrect_(c, -.46, -.46, .92, .92, .06, q('E9C79A'), lw, ink); c.new_path(); c.arc(0, 0, .30, 0, 2 * math.pi); fill_stroke(c, q('D8353B'), .04, ink); text(c, 'PIZZA', 0, .065, .19, q(PAPER))
    c.restore()
PARTS17 = [('tire', -.36, -.08, .20, -1.15, -.30, -5), ('tire', .32, -.08, .20, 1.10, -.62, 6), ('door', -.05, -.24, .26, -.62, -.95, 3), ('door', .10, -.24, .26, .66, -1.05, -4), ('hood', .38, -.30, .30, 1.02, -.12, 5), ('wheel', .05, -.36, .20, .20, -1.22, 7), ('bumper', .48, -.14, .34, .92, .26, 4), ('bumper', -.48, -.14, .34, -.98, .22, -4), ('seat', -.12, -.32, .24, -.36, -1.20, -3), ('plate', -.49, -.20, .17, -.95, -.72, 6), ('pipe', -.44, -.08, .22, -.70, .40, -6), ('light', .47, -.22, .11, 1.18, -.46, 3), ('box', .02, -.30, .22, .02, -.62, 2), ('slice', .02, -.32, .15, -.28, -.70, -8), ('slice', .02, -.30, .15, .42, -.62, 7), ('slice', .04, -.30, .15, -.90, -1.10, 9), ('slice', .0, -.30, .15, .84, -.86, -7)]
PARTS17 += [('bear', -.20, -.34, .25, -.62, -.30, -3), ('pack', .20, -.30, .26, -.42, -1.35, 4)]
def bear17(c, x, y, s, lit=1.0, sit=False):
    """His bear. x, y: the middle of its head. sit: with a body and two feet."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.scale(s, s)
    if sit: oval(c, 0, .62, .34, .40); fill_stroke(c, q('B07A48'), .075, ink); oval(c, 0, .66, .18, .22); fillc(c, q('E2B98A')); [(oval(c, k * .30, .94, .16, .12), fill_stroke(c, q('B07A48'), .07, ink), oval(c, k * .40, .52, .12, .22, k * -.5), fill_stroke(c, q('B07A48'), .07, ink)) for k in (-1, 1)]
    [(c.new_path(), c.arc(k * .31, -.30, .155, 0, 2 * math.pi), fill_stroke(c, q('B07A48'), .07, ink), c.new_path(), c.arc(k * .31, -.30, .07, 0, 2 * math.pi), fillc(c, q('E2B98A'))) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, .42, 0, 2 * math.pi); fill_stroke(c, q('B07A48'), .075, ink); oval(c, 0, .13, .20, .155); fillc(c, q('E2B98A')); [(c.new_path(), c.arc(k * .16, -.06, .052, 0, 2 * math.pi), fillc(c, ink)) for k in (-1, 1)]; oval(c, 0, .07, .065, .045); fillc(c, ink); c.new_path(); c.move_to(-.07, .19); c.curve_to(-.03, .23, .03, .23, .07, .19); c.set_source_rgb(*ink); c.set_line_width(.032); c.stroke(); c.restore()
def burst17(c, x, y, s, u, lit=1.0, toward=1.0, t=0.0):
    """The car comes apart towards us. x, y: ground under it; s: its length; u: seconds since (may run backwards)."""
    k = 1 - math.exp(-max(0, u) * 2.6)
    for kind, px, py, sz, vx, vy, w in PARTS17: g = .42 * max(0, u) ** 2 * .6; piece17(c, kind, x + (px + vx * 1.35 * k) * s, y + (py + vy * 1.15 * k + g) * s, sz * s * (1 + 1.15 * toward * k), w * k * 1.2 + .05, lit)
def spray17(c, x, y, s, u, lit=1.0, way=1, wide=1.0):
    """The car comes apart sideways, in the direction the train runs. Same parts. wide: how far apart they are."""
    for i, (kind, px, py, sz, vx, vy, w) in enumerate(PARTS17): vx_ = wide * way * (.75 + 1.5 * abs(math.sin(i * 1.9 + 1))); vy_ = -wide * (.25 + 1.05 * abs(math.sin(i * 2.7 + .4))); q = max(0, u); fl = min(q, (-vy_ + math.sqrt(vy_ ** 2 + 4 * 1.05 * .28)) / (2 * 1.05)); piece17(c, kind, x + (px * .4 + vx_ * (fl + .25 * (q - fl) * math.exp(-(q - fl) * 3))) * s, y + min(-.05, py + vy_ * fl + 1.05 * fl * fl) * s, sz * s, w * fl * way, lit)
def flash17(c, x, y, r, u):
    """Impact."""
    if not 0 <= u < .35: return
    k = u / .35; glow(c, x, y, r * (1.2 + 1.4 * k), rgb('FFE08A'), 1 - k); n = 14; P = []
    for i in range(n * 2): a = i * math.pi / n + .2; q = r * ((.95 if i % 2 == 0 else .52) + .10 * math.sin(i * 3)) * (.55 + .7 * out_cubic(k * 1.5)); P.append((x + math.cos(a) * q, y + math.sin(a) * q))
    if k < .75: poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, r * .05); poly(c, [(x + (a - x) * .62, y + (b - y) * .62) for a, b in P]); fillc(c, 'FFFBE6')
def back17(c, x, y, s, lit=1.0, tail=1.0):
    """His car from behind. x, y: ground; s: width."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .035; [rrect_(c, x + k * s * .34 - s * .09, y - s * .20, s * .18, s * .20, s * .05, q('2A2C52'), lw, ink) for k in (-1, 1)]; path(c, ('M', x - s * .36, y - s * .52), ('C', x - s * .30, y - s * .84, x - s * .26, y - s * .88, x, y - s * .88), ('C', x + s * .26, y - s * .88, x + s * .30, y - s * .84, x + s * .36, y - s * .52), 'Z'); fill_stroke(c, q(TEAL), lw, ink); path(c, ('M', x - s * .28, y - s * .54), ('C', x - s * .24, y - s * .76, x - s * .22, y - s * .79, x, y - s * .79), ('C', x + s * .22, y - s * .79, x + s * .24, y - s * .76, x + s * .28, y - s * .54), 'Z'); fill_stroke(c, q('1B2154'), lw * .8, ink); rrect_(c, x - s * .46, y - s * .56, s * .92, s * .40, s * .09, q(TEAL), lw, ink); rrect_(c, x - s * .48, y - s * .24, s * .96, s * .09, s * .04, q('C9D0EE'), lw * .8, ink); rrect_(c, x - s * .13, y - s * .42, s * .26, s * .12, s * .02, q('FFF6E9'), lw * .6, ink); text(c, 'MOON 1', x, y - s * .33, s * .07, q('D8353B'))
    for k in (-1, 1): rrect_(c, x + k * s * .36 - s * .07, y - s * .47, s * .14, s * .13, s * .03, mix(q('7E2338'), rgb('FF4A4A'), tail), lw * .7, ink); glow(c, x + k * s * .36, y - s * .41, s * .24, rgb('FF4A4A'), .7 * tail)
def wreck17(c, x, y, s, rot=0.0, t=0.0, lit=1.0, blink_=1.0):
    """What is left of it. x, y: its middle; s: length."""
    c.save(); c.translate(x, y); c.rotate(rot); f = blink_ * (1 if (t * 1.7) % 1 < .55 else .1); car(c, 0, s * .22, s, lights=f, beam=False, cover=0, t=0, antenna=False); k = s / 1000; c.scale(k, k); c.translate(-500, 220)
    path(c, ('M', 960, -300), ('L', 880, -330), ('L', 846, -392), ('L', 792, -352), ('L', 744, -420), ('L', 690, -336), ('L', 700, -250), ('L', 960, -230), 'Z'); fill_stroke(c, mix(TEAL, INK, .16), 14)      # the hood
    for P in (((410, -330), (452, -372), (440, -400), (500, -430)), ((452, -372), (520, -352), (560, -390)), ((170, -330), (220, -372), (250, -350), (300, -430))): line(c, P, 8, (1, 1, 1), .85)
    c.new_path(); c.arc(212, -84, 108, 0, 2 * math.pi); fill_stroke(c, rgb('1B1D3E'), 12); [line(c, [(212 + 34 * math.cos(a), -84 + 34 * math.sin(a)), (212 + 20 * math.cos(a), -84 + 20 * math.sin(a))], 12, rgb('8E97B8')) for a in (0, 1.57, 3.14, 4.71)]; line(c, [(560, -300), (610, -262), (590, -210), (650, -170)], 11, INK, .8); line(c, [(120, -260), (190, -240), (180, -190)], 10, INK, .7); c.restore()

# ---------------- people ----------------
SKD, HAIRD, COATD, FURD, SHIRTD = 'DFA27C', 'D5D9E8', '6B4638', 'E8D3AE', 'F0DDB4'
def deputy_head(c, x, y, r, look=(0, 0), talk=0.0, blink=0.0, lids=.42, brow=0.0, tilt=0.0, t=0.0, pencil=True, over=0.0):
    """She has heard everything before. lids: how far her eyelids hang; brow: one eyebrow goes up; over: she looks over her glasses."""
    fs = lambda col, k=1.0: fill_stroke(c, rgb(col) if isinstance(col, str) else col, .110 * k); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .13, look[1] * .10
    if pencil: c.save(); c.translate(.34, -1.42); c.rotate(-.42); rrect_(c, -.62, -.055, 1.10, .11, .01, rgb('FFC23D'), .06); poly(c, [(.48, -.055), (.64, 0), (.48, .055)]); fill_stroke(c, rgb('F4C49C'), .05); rrect_(c, -.72, -.055, .12, .11, .02, rgb('FF8FA3'), .05); c.restore()
    c.new_path(); c.arc(0, -1.30, .50, 0, 2 * math.pi); fs(HAIRD); [(c.new_path(), c.arc(0, -1.30, q, .9 + i, 3.4 + i), c.set_source_rgba(*INK, .28), c.set_line_width(.045), c.stroke()) for i, q in enumerate((.34, .20))]
    [(oval(c, k * .90, -.12, .26, .44, k * .12), fs(HAIRD)) for k in (-1, 1)]; [(oval(c, k * .93, .20, .13, .18), fs(SKD), c.new_path(), c.arc(k * .95, .40, .060, 0, 2 * math.pi), fill_stroke(c, SUN, .035)) for k in (-1, 1)]
    F = [('M', 0, -.96), ('C', .58, -.96, .90, -.60, .90, -.02), ('C', .90, .50, .66, .98, 0, .98), ('C', -.66, .98, -.90, .50, -.90, -.02), ('C', -.90, -.60, -.58, -.96, 0, -.96), 'Z']; path(c, *F); fs(SKD); [(oval(c, k * .54 + lx * .5, .38, .17, .11), fillc(c, 'F0785A', .40)) for k in (-1, 1)]
    path(c, ('M', -.92, -.18), ('C', -.96, -.84, -.52, -1.10, 0, -1.10), ('C', .52, -1.10, .96, -.84, .92, -.18), ('C', .74, -.52, .42, -.68, .02, -.66), ('C', -.40, -.68, -.74, -.52, -.92, -.18), 'Z'); fs(HAIRD); [(c.new_path(), c.move_to(k * .10, -1.05), c.curve_to(k * .40, -.96, k * .66, -.76, k * .78, -.44), c.set_source_rgba(*INK, .22), c.set_line_width(.04), c.stroke()) for k in (-1, 1)]
    gy = .02 + ly * .6 + .26 * over
    for k in (-1, 1):
        ex, ey = k * .36 + lx, -.06 + ly
        if blink > .5: line(c, [(ex - .15, ey + .04), (ex + .15, ey + .04)], .085, INK)
        else:
            oval(c, ex, ey, .175, .195); fill_stroke(c, (1, 1, 1), .055); c.save(); oval(c, ex, ey, .165, .185); c.clip(); c.new_path(); c.arc(ex + lx * .7, ey + ly * .8 + .035, .088, 0, 2 * math.pi); fillc(c, INK); c.new_path(); c.arc(ex + lx * .7 + .03, ey + ly * .8, .028, 0, 2 * math.pi); fillc(c, (1, 1, 1)); L_ = clamp(lids - (.24 * brow if k > 0 else 0)); c.rectangle(ex - .3, ey - .3, .6, .105 + .39 * L_); fillc(c, SKD); c.restore(); line(c, [(ex - .18, ey - .195 + .39 * L_), (ex + .18, ey - .195 + .39 * L_)], .065, INK)
        up = .13 * brow if k > 0 else 0; line(c, [(ex - .18, ey - .31 - up * .7), (ex + .17, ey - .31 - up - .02 * k)], .075, rgb('8E93AC'))
        c.new_path(); c.arc(k * .36 + lx * .6, gy + .10, .245, 0, 2 * math.pi); c.set_source_rgba(.75, .92, 1, .18); c.fill_preserve(); c.set_source_rgb(*rgb('E8475F')); c.set_line_width(.062); c.stroke(); line(c, [(k * .60 + lx * .6, gy + .08), (k * .92, gy - .04)], .05, rgb('E8475F'))
    line(c, [(-.115 + lx * .6, gy + .08), (.115 + lx * .6, gy + .08)], .055, rgb('E8475F')); oval(c, lx * 1.3, .34 + ly, .105, .09); fillc(c, 'C97F5C'); my = .64 + ly
    if talk > .08: oval(c, lx, my, .15, .04 + .11 * min(1, talk)); fs('5A1C2C', .55)
    else: line(c, [(lx - .19, my + .01), (lx + .19, my + .01)], .080, INK); line(c, [(lx - .20, my - .02), (lx - .23, my + .05)], .05, INK, .6); line(c, [(lx + .20, my - .02), (lx + .23, my + .05)], .05, INK, .6)
    c.restore()
def arm17(c, a, h, r, bend=1, col=COATD, skin=SKD): e = joint(*a, *h, r * 1.2, r * 1.15, bend); line(c, [a, e, h], r * .62, INK); line(c, [a, e, h], r * .42, rgb(col)); d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rrect_(c, -r * .32, -r * .30, r * .20, r * .60, r * .08, rgb(FURD), r * .08); c.new_path(); c.arc(r * .12, 0, r * .26, 0, 2 * math.pi); fill_stroke(c, rgb(skin), r * .09); c.restore()
def deputy17(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), pad_=None, **f):
    """Deputy Doris, waist up. hands: from the head, in r. pad_: (x, y, how far it is turned) her notebook."""
    lw = r * .110; H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or ((-1.1, 3.3), (1.1, 3.3)))]; a = ((x - r * .98, y + r * 1.80), (x + r * .98, y + r * 1.80)); [arm17(c, a[i], H_[i], r, bends[i]) for i in (0, 1) if H_[i] and not front[i]]
    path(c, ('M', x - r * 1.36, y + r * 9), ('C', x - r * 1.42, y + r * 2.0, x - r * 1.16, y + r * 1.20, x, y + r * 1.04), ('C', x + r * 1.16, y + r * 1.20, x + r * 1.42, y + r * 2.0, x + r * 1.36, y + r * 9), 'Z'); fill_stroke(c, rgb(COATD), lw); poly(c, [(x - r * .44, y + r * 1.1), (x + r * .44, y + r * 1.1), (x + r * .02, y + r * 2.5)]); fill_stroke(c, rgb(SHIRTD), lw * .7); path(c, ('M', x - r * .10, y + r * 1.24), ('L', x + r * .10, y + r * 1.24), ('L', x + r * .07, y + r * 1.42), ('L', x + r * .12, y + r * 2.1), ('L', x, y + r * 2.36), ('L', x - r * .12, y + r * 2.1), ('L', x - r * .07, y + r * 1.42), 'Z'); fill_stroke(c, rgb('3A2A34'), lw * .6)
    line(c, [(x, y + r * 2.5), (x, y + r * 9)], lw * .8, INK)
    for k in (-1, 1): F = [('M', .30, .92), ('C', .62, .86, 1.02, .98, 1.16, 1.26), ('C', 1.22, 1.44, 1.10, 1.58, .98, 1.66), ('C', .80, 1.80, .56, 2.10, .30, 2.62), ('C', .20, 2.72, .06, 2.66, .04, 2.52), ('C', .10, 2.10, .26, 1.60, .52, 1.32), ('C', .44, 1.20, .30, 1.10, .30, .92), 'Z']; path(c, *[(q if q == 'Z' else (q[0],) + tuple((x + k * r * v if i % 2 == 0 else y + r * v) for i, v in enumerate(q[1:]))) for q in F]); fill_stroke(c, rgb(FURD), lw * .9); [line(c, [(x + k * r * u, y + r * v), (x + k * r * (u - .06), y + r * (v + .10))], lw * .34, rgb('B99A6E')) for u, v in ((.98, 1.20), (.82, 1.34), (.66, 1.54), (.50, 1.80), (.34, 2.10), (.22, 2.36))]
    c.save(); c.translate(x + r * .74, y + r * 2.66); c.new_path(); [c.line_to(math.cos(-math.pi / 2 + i * math.pi / 5) * r * (.30 if i % 2 == 0 else .13), math.sin(-math.pi / 2 + i * math.pi / 5) * r * (.30 if i % 2 == 0 else .13)) for i in range(10)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, lw * .7); c.restore(); rrect_(c, x - r * 1.06, y + r * 2.52, r * .72, r * .27, r * .05, rgb('23284E'), lw * .6); text(c, 'DORIS', x - r * .70, y + r * 2.72, r * .20, PAPER)
    deputy_head(c, x, y, r, t=t, **f)
    if pad_: px, py, pr = pad_; pad17(c, px, py, r * 1.30, pr)
    [arm17(c, a[i], H_[i], r, bends[i]) for i in (0, 1) if H_[i] and front[i]]
def pad17(c, x, y, s, rot=0.0):
    """Her notebook from behind."""
    c.save(); c.translate(x, y); c.rotate(rot); rrect_(c, -s * .36, -s * .46, s * .72, s * .92, s * .05, rgb('E8475F'), s * .06); rrect_(c, -s * .20, -s * .16, s * .40, s * .24, s * .03, PAPER, s * .035); text(c, 'NOTES', 0, s * .01, s * .105, INK); [line(c, [(-s * .28 + s * .112 * i, -s * .52), (-s * .28 + s * .112 * i, -s * .40)], s * .04, rgb('8E97B8')) for i in range(6)]; c.restore()
def foil17(c, x, y, r, t=0.0, k=1.0):
    """The blanket they give people. Over his shoulders; draw his head again afterwards. x, y: his head."""
    P = [('M', x - r * 1.62, y + r * 9), ('C', x - r * 1.80, y + r * 3.2, x - r * 1.66, y + r * 1.4, x - r * .62, y + r * .92), ('C', x - r * .30, y + r * 1.30, x + r * .30, y + r * 1.30, x + r * .62, y + r * .92), ('C', x + r * 1.66, y + r * 1.4, x + r * 1.80, y + r * 3.2, x + r * 1.62, y + r * 9), 'Z']; path(c, *P); fill_stroke(c, rgb('F0C65A'), r * .115); c.save(); path(c, *P); c.clip(); lgrad(c, x - r * 1.7, 0, x + r * 1.7, 0, ((0, 'FFF0B0', 1), (.22, 'E9A93F', 1), (.42, 'FFF3C4', 1), (.60, 'E3A03A', 1), (.80, 'FFE9A0', 1), (1, 'C97F34', 1))); c.paint(); R = random.Random(8)
    for i in range(26): u, v = x + r * R.uniform(-1.6, 1.6), y + r * R.uniform(1.1, 6.5); a = R.uniform(.6, 2.2); L_ = r * R.uniform(.3, .95); w = .5 + .5 * math.sin(t * 5 + i * 1.7); poly(c, [(u, v), (u + math.cos(a) * L_, v + math.sin(a) * L_), (u + math.cos(a + .35) * L_ * .8, v + math.sin(a + .35) * L_ * .8)]); fillc(c, (1, 1, 1) if i % 3 else rgb('A8602A'), (.20 + .34 * w) if i % 3 else .22)
    c.restore(); path(c, *P); c.set_source_rgb(*INK); c.set_line_width(r * .115); c.stroke(); line(c, [(x + r * .05, y + r * 1.24), (x - r * .10, y + r * 3.2), (x + r * .12, y + r * 9)], r * .075, INK, .75)
def cup17(c, x, y, s, t=0.0, steam=1.0):
    """Paper cup. x, y: its foot; s: height."""
    path(c, ('M', x - s * .38, y - s), ('L', x + s * .38, y - s), ('L', x + s * .28, y), ('L', x - s * .28, y), 'Z'); fill_stroke(c, PAPER, s * .09); path(c, ('M', x - s * .35, y - s * .70), ('L', x + s * .35, y - s * .70), ('L', x + s * .305, y - s * .26), ('L', x - s * .305, y - s * .26), 'Z'); fillc(c, rgb('B9764A')); oval(c, x, y - s, s * .38, s * .09); fill_stroke(c, rgb('5A3A2E'), s * .07)
    [(c.new_path(), c.move_to(x + dx * s, y - s * 1.1), c.curve_to(x + (dx + .16) * s, y - s * 1.35, x + (dx - .16) * s, y - s * 1.55, x + (dx + .05 * math.sin(t * 3 + dx * 9)) * s, y - s * 1.85), c.set_source_rgba(1, 1, 1, .55 * steam), c.set_line_width(s * .07), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for dx in (-.16, .12)]

# ---------------- her notebook ----------------
def sketch17(c, t, a=1.0, b=1.0, ans=None, title=1.0):
    """What she has drawn. Seen by us. a, b: how far the two arrows are in; ans: seconds since the answer or None. Both arrows leave the track at 45 degrees. Returns where on the picture he stands and where B is."""
    ink = rgb('2A3F8A'); wob = lambda P, sd=0: [(x + 2.6 * math.sin(i * 2.3 + sd), y + 2.6 * math.cos(i * 1.7 + sd)) for i, (x, y) in enumerate(P)]; L_ = lambda P, w=9, col=ink, al=1.0, sd=0: line(c, wob(P, sd), w, col, al); T = -120      # the middle of the track
    c.save(); c.translate(540, 800); c.rotate(-.018); rr(c, -462, -466, 940, 1010, 30); fillc(c, (0, 0, 0), .35); rrect_(c, -472, -486, 944, 1012, 30, rgb('FFFBEF'), 17); [line(c, [(-440, -330 + 74 * i), (440, -330 + 74 * i)], 3, rgb('9CC0F0'), .55) for i in range(11)]; line(c, [(-372, -470), (-372, 508)], 3, rgb('FF8FA3'), .7); [(c.new_path(), c.arc(-410 + 91 * i, -486, 19, 0, 2 * math.pi), fillc(c, INK), line(c, [(-410 + 91 * i, -486), (-410 + 91 * i, -532)], 15, INK), line(c, [(-410 + 91 * i, -486), (-410 + 91 * i, -530)], 7, rgb('C9D0EE'))) for i in range(10)]
    if title > .02: text(c, 'WHICH WAY?', 40, -372, 92 * max(.02, title), ink, font='Patrick Hand', bold=True)
    c.save(); c.translate(T, 0); [L_([(k * 62, -318 + 70 * i) for i in range(12)], 10, sd=k) for k in (-1, 1)]; [L_([(-92, -288 + 62 * i), (92, -290 + 62 * i)], 8, sd=i) for i in range(13)]
    rr(c, -76, -326, 152, 214, 24); fillc(c, 'FFFBEF'); L_([(-76, -320), (-76, -140), (-40, -112), (40, -112), (76, -140), (76, -320)], 11); L_([(-44, -196), (44, -196)], 8); [(c.new_path(), c.arc(k * 38, -140, 13, 0, 2 * math.pi), fillc(c, 'FFC23D'), c.new_path(), c.arc(k * 38, -140, 13, 0, 2 * math.pi), c.set_source_rgb(*ink), c.set_line_width(5), c.stroke()) for k in (-1, 1)]; text(c, 'TRAIN', 0, -240, 52, ink, font='Patrick Hand', bold=True); [L_([(k * 60, -92), (k * 74, -52 + 8 * math.sin(t * 9))], 6) for k in (-1, 0, 1)]
    c.translate(0, 96); rr(c, -112, -50, 224, 100, 26); fillc(c, 'FFFBEF'); L_([(-108, 30), (-104, -14), (-62, -22), (-34, -52), (34, -52), (64, -20), (106, -10), (108, 30), (-108, 30)], 10); [(c.new_path(), c.arc(k * 58, 34, 20, 0, 2 * math.pi), fillc(c, 'FFFBEF'), c.new_path(), c.arc(k * 58, 34, 20, 0, 2 * math.pi), c.set_source_rgb(*ink), c.set_line_width(9), c.stroke()) for k in (-1, 1)]; text(c, 'CAR', 0, 10, 40, ink, font='Patrick Hand', bold=True); c.restore()
    mx, my = T + 178, 84; good = ease(ramp(ans, 0, .24)) if ans is not None else 0
    if good < .5: c.save(); c.translate(mx, my); c.new_path(); c.arc(0, -46, 22, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(8); c.stroke(); L_([(0, -22), (0, 26)], 8); L_([(-26, -2), (26, -8)], 8); L_([(-20, 60), (0, 26), (22, 60)], 8); L_([(-24, -62), (30, -58)], 9); c.restore()
    for k, sy, col, lab in ((a, 1, EMBER, 'A'), (b, -1, TEAL, 'B')):      # A with the train, B towards it
        if k > .02:
            n = clamp(k); p0, pe = (mx + 48, my + (76 if sy > 0 else -62)), (mx + 236, my + (264 if sy > 0 else -250)); p1 = (lerp(p0[0], pe[0], n), lerp(p0[1], pe[1], n)); al = 1 - .6 * good if sy > 0 else 1; line(c, wob([p0, ((p0[0] + p1[0]) / 2 + 5, (p0[1] + p1[1]) / 2), p1], 3), 28 if sy < 0 and good > .5 else 20, col, al); an = math.atan2(pe[1] - p0[1], pe[0] - p0[0]); [line(c, [p1, (p1[0] - 52 * math.cos(an + e), p1[1] - 52 * math.sin(an + e))], 20, col, al) for e in (-.55, .55)]
            z = max(.02, out_back(clamp(k * 1.2), 1.8)) * (1 + (.14 * good if sy < 0 else -.12 * good)); bx, by = mx + 290, my + (318 if sy > 0 else -304); c.new_path(); c.arc(bx, by, 60 * z, 0, 2 * math.pi); fill_stroke(c, mix(col, rgb('A8A8B8'), .6 * good * (sy > 0)), 13); text(c, lab, bx, by + 27 * z, 76 * z, PAPER)
    if ans is not None:
        cross_(c, mx + 142, my + 170, 88, ans); tick_(c, mx + 344, my - 246, 46, ans - .06); g = ease(ramp(ans, .75, 1.05))
        if g > .02: [line(c, [(mx + 48, my - 62 - 34 * i), (mx + 48, my - 62 - 34 * i - 18)], 7, ink) for i in range(int(7 * g))]; c.new_path(); c.arc(mx + 48, my - 62, 128, -math.pi / 2, -math.pi / 2 + math.pi / 4 * g); c.set_source_rgb(*ink); c.set_line_width(8); c.stroke(); text(c, '45\u00b0', mx + 116, my - 212, 66 * g, ink, font='Patrick Hand', bold=True)
    c.restore(); cs, sn = math.cos(-.018), math.sin(-.018); R_ = lambda X, Y: (540 + X * cs - Y * sn, 800 + X * sn + Y * cs); return R_(mx, my), R_(mx + 206, my - 220)
def tape17(c, x, y, s, way=1, a=1.0):
    """Two little triangles: the story runs back (-1) or forward (1)."""
    if a <= .02: return
    for i in (-1, 0): u = i * s * .72 + s * .36; P = [(x + way * (u - s * .36), y - s * .46), (x + way * (u + s * .36), y), (x + way * (u - s * .36), y + s * .46)]; c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, P); c.set_source_rgba(*INK, .9 * a); c.set_line_width(s * .26); c.stroke()
    for i in (-1, 0): u = i * s * .72 + s * .36; poly(c, [(x + way * (u - s * .36), y - s * .46), (x + way * (u + s * .36), y), (x + way * (u - s * .36), y + s * .46)]); fillc(c, PAPER, a)
def topcar17(c, x, y, s, lit=1.0):
    """His car from straight above, pointing right."""
    q = lambda v: mt(v, lit); ink = mink(lit); lgrad(c, x + s * .45, 0, x + s * 1.6, 0, ((0, rgb('FFF3C4'), .5), (1, rgb('FFF3C4'), 0))); poly(c, [(x + s * .46, y - s * .16), (x + s * 1.6, y - s * .40), (x + s * 1.6, y + s * .40), (x + s * .46, y + s * .16)]); c.fill(); rrect_(c, x - s * .5, y - s * .24, s, s * .48, s * .12, q(TEAL), s * .055, ink); rrect_(c, x - s * .28, y - s * .19, s * .46, s * .38, s * .07, q('1B2154'), s * .04, ink); rrect_(c, x - s * .20, y - s * .17, s * .27, s * .34, s * .05, q(mix(TEAL, INK, .16)), s * .03, ink)

# ---------------- signs ----------------
def ens17(c, x, y, s, lit=1.0):
    """The blue sign. x, y: its middle; s: width."""
    q = lambda v: mt(v, lit); ink = mink(lit); h = s * .74; rrect_(c, x - s / 2, y - h / 2, s, h, s * .035, q('2E62D9'), s * .022, ink); rr(c, x - s * .475, y - h * .465, s * .95, h * .93, s * .025); c.set_source_rgb(*q('FFFFFF')); c.set_line_width(s * .012); c.stroke(); text(c, 'REPORT EMERGENCY', x, y - s * .245, s * .092, q('FFFFFF')); text(c, 'OR PROBLEM', x, y - s * .145, s * .092, q('FFFFFF')); text(c, '1-800-555-0199', x, y + s * .010, s * .118, q('FFE08A')); c.rectangle(x - s * .42, y + s * .062, s * .84, s * .010); fillc(c, q('FFFFFF'), .8); rrect_(c, x - s * .39, y + s * .125, s * .78, s * .165, s * .02, q('FFFFFF'), s * .012, ink); text(c, 'CROSSING 555 017 M', x, y + s * .233, s * .074, ink)
def stopsign17(c, x, y, s, lit=1.0, post=True, small=1.0, glow_=0.0):
    """The sign. x, y: ground; s: width of the board. Under it there is a second, much smaller one."""
    q = lambda v: mt(v, lit); ink = mink(lit); h = s * 1.26; top = y - s * 2.62
    if post: line(c, [(x, y), (x, top + 10)], s * .085, ink); line(c, [(x, y), (x, top + 10)], s * .048, q('8E97B8'))
    if glow_ > .02: glow(c, x, top + h / 2, s * 1.5, rgb('FFF6D8'), .5 * glow_)
    rrect_(c, x - s / 2, top, s, h, s * .05, q('FFFFFF'), s * .035, ink); rr(c, x - s * .455, top + s * .045, s * .91, h - s * .09, s * .03); c.set_source_rgb(*ink); c.set_line_width(s * .016); c.stroke(); [text(c, w, x, top + s * (.325 + .275 * i), s * z, ink) for i, (w, z) in enumerate((('DO NOT', .245), ('STOP', .275), ('ON', .245), ('TRACKS', .245)))]
    if small > .02: w, hh = s * .56, s * .20; yy = top + h + s * .10; rrect_(c, x - w / 2, yy, w, hh, s * .02, q('FFFFFF'), s * .022, ink); text(c, 'NOT EVEN TO', x, yy + hh * .43, s * .074, ink); text(c, 'READ THIS', x, yy + hh * .84, s * .074, ink)
    return x, top + h + s * .20      # the middle of the small one

# ---------------- one mile ----------------
def fields17(c, v, n, t=0.0, lit=1.0):
    """Football fields from above, one after the other. v: how many have gone by (0..18), n: number to show."""
    c.set_source_rgb(*mt('2F6B4A', lit)); c.paint(); FH = 620; off = (v % 1) * FH; i0 = int(v)
    for j in range(-2, 4):
        i = i0 + j; y = 1040 + j * FH - off
        if i < 0 or i >= 18: c.rectangle(300, y, 760, FH); fillc(c, mt('3E7A52' if i % 2 else '376E4B', lit)); continue
        c.rectangle(316, y + 10, 728, FH - 20); fillc(c, mt('4FA868' if i % 2 else '469A5E', lit)); [(c.rectangle(316, y + 60 + 50 * m, 728, 50), fillc(c, (1, 1, 1), .05)) for m in range(0, 10, 2)]; [(c.rectangle(316, y + 60 + 50 * m - 3, 728, 6), fillc(c, (1, 1, 1), .62 * lit)) for m in range(11)]; [(c.rectangle(x_, y + 60 + 10 * m, 22, 4), fillc(c, (1, 1, 1), .5 * lit)) for x_ in (520, 818) for m in range(50)]
        for yy in (y + 10, y + FH - 60): c.rectangle(316, yy, 728, 50); fillc(c, mt('D8353B' if i % 3 == 0 else '3F62D8' if i % 3 == 1 else 'D9A62E', lit))
        c.rectangle(316, y + 10, 728, FH - 20); c.set_source_rgba(1, 1, 1, .85 * lit); c.set_line_width(9); c.stroke(); c.save(); c.translate(680, y + FH / 2); text(c, str(i + 1), 0, 62, 178, PAPER, stroke=0) if False else None; c.restore()
    c.rectangle(-10, -10, 290, H + 20); fillc(c, mt('8A7480', lit)); R = random.Random(4); [(oval(c, R.uniform(0, 280), (R.uniform(0, 2300) - v * FH) % 2300 - 100, 6, 5), fillc(c, mt('5E4C5E', lit))) for _ in range(130)]
    y0 = -(v * FH) % 74; [rrect_(c, 44, y0 - 80 + 74 * j, 200, 32, 6, mt('6E4A3E', lit), 6, mink(lit)) for j in range(29)]
    for x in (88, 200): line(c, [(x, -20), (x, H + 20)], 19, mink(lit)); line(c, [(x, -20), (x, H + 20)], 11, mt('C9D0EE', lit))
def tile18(c, u, t=0.0, lit=1.0):
    """All eighteen of them at once, with the train beside. u: 0..1 how many are in."""
    n = int(18 * clamp(u) + .001)
    for i in range(18):
        x, y = 210 + 236 * (i % 3), 330 + 146 * (i // 3); k = out_back(clamp(u * 18 - i), 1.6)
        if k > .02:
            with Cam(c, max(.02, k), x + 100, y + 62): rrect_(c, x, y, 214, 128, 8, mt('4FA868', lit), 8, mink(lit)); [(c.rectangle(x + 24 + 18.5 * m, y + 5, 3, 118), fillc(c, (1, 1, 1), .7)) for m in range(10)]; [(c.rectangle(xx, y + 5, 19, 118), fillc(c, mt(col, lit))) for xx, col in ((x + 4, 'D8353B'), (x + 190, '3F62D8'))]
    return n

# ---------------- somebody tells the trains ----------------
def board17(c, t, a, d=.75, late=0.0, k=1.0):
    """A wall with every train on the line. From a on, within d seconds, they stop one after the other; late: how far the one is that is too close."""
    c.set_source_rgb(*rgb('0B1230')); c.paint(); soft(c, 540, 700, 800, 700, rgb('2A4FB0'), .35); c.save(); c.translate(540, 316); c.scale(k, k); c.translate(-540, -330); rrect_(c, 40, 330, 1000, 860, 30, rgb('101A44'), 16); text(c, 'TRAIN CONTROL', 540, 420, 62, rgb('9CC8FF'), track=6)
    for i in range(5):
        y = 520 + 136 * i; line(c, [(90, y), (990, y)], 12, rgb('2C3E7E')); [(c.new_path(), c.arc(90 + 112.5 * j, y, 9, 0, 2 * math.pi), fillc(c, '4B62B0')) for j in range(9)]; hot = i == 2; stop = a + d * (i if i < 2 else i - 1) / 3; red = t >= stop and not hot
        q = .52 + .20 * late if hot else (min(t, stop) * (.10 + .03 * i) + .23 * i) % 1; x = 130 + 800 * q; col = 'FF4A4A' if red else ('FFC23D' if (t * 4) % 1 < .6 else 'FF8A3D') if hot else '5CE08A'; pop = 1 + .35 * math.exp(-(t - stop) * 9) if red else 1
        glow(c, x, y, 90 * pop, rgb(col), .6); c.save(); c.translate(x, y); c.scale(pop, pop); rrect_(c, -60, -25, 120, 50, 12, rgb(col), 8); text(c, 'STOP' if red else ('117', '902', '1240', '45', '3301')[i], 0, 15, 40, INK); c.restore()
        if hot: X = 905; line(c, [(X - 34, y - 34), (X + 34, y + 34)], 16, PAPER); line(c, [(X + 34, y - 34), (X - 34, y + 34)], 16, PAPER)
    c.restore()

# ---------------- pizza ----------------
def seat17(c, t, belt=1.0, light=0.0, lit=.9):
    """The passenger seat. Somebody has fastened the pizza."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.set_source_rgb(*q('1C1946')); c.paint(); rrect_(c, -60, 330, 1200, 760, 120, q('2C2766'), 26, ink); rrect_(c, 60, 390, 960, 420, 90, q('0F1A44'), 22, ink); R = random.Random(2); [(c.new_path(), c.arc(R.uniform(90, 990), R.uniform(420, 700), R.uniform(2, 4), 0, 2 * math.pi), fillc(c, (1, 1, 1), .7)) for _ in range(26)]
    rrect_(c, 210, 640, 660, 900, 130, q('544CA6'), 26, ink); rrect_(c, 340, 470, 400, 220, 90, q('5E56B4'), 26, ink); rrect_(c, 130, 1290, 820, 700, 120, q('4A4396'), 26, ink); line(c, [(300, 760), (300, 1290)], 8, ink, .35); line(c, [(780, 760), (780, 1290)], 8, ink, .35)
    if light > .02: lgrad(c, 0, 200, 0, 1300, ((0, rgb('FFF0B8'), .75 * light), (1, rgb('FFF0B8'), .05 * light))); poly(c, [(420, 140), (660, 140), (960, 1330), (120, 1330)]); c.fill()
    c.save(); c.translate(540, 1010); c.rotate(-.02); piece17(c, 'box', 0, 0, 560, 0, 1.0); c.restore()
    if belt > .02:
        for w, col in ((74, ink), (50, q('C9D0EE'))): line(c, [(60, 200), (lerp(60, 900, belt), lerp(200, 1186, belt))], w, col); line(c, [(180, 1236), (900, 1196)], w, col)
        rrect_(c, 838, 1132, 130, 118, 20, q('E8475F'), 16, ink); rrect_(c, 872, 1160, 62, 40, 10, q('FF8FA3'), 9, ink)

# ---------------- small things and other sides ----------------
def pencil17(c, x, y, s, rot=0.0):
    """x, y: its point; it lies along rot."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rrect_(c, .16, -.055, .72, .11, .01, rgb('FFC23D'), .05); poly(c, [(.17, -.055), (0, 0), (.17, .055)]); fill_stroke(c, rgb('F4C49C'), .04); poly(c, [(.05, -.017), (0, 0), (.05, .017)]); fillc(c, INK); rrect_(c, .86, -.055, .13, .11, .02, rgb('FF8FA3'), .045); c.restore()
def deputy_back17(c, x, y, r, tilt=0.0):
    """Doris from behind: mostly bun."""
    lw = r * .110; path(c, ('M', x - r * 1.36, y + r * 9), ('C', x - r * 1.42, y + r * 2.0, x - r * 1.16, y + r * 1.20, x, y + r * 1.04), ('C', x + r * 1.16, y + r * 1.20, x + r * 1.42, y + r * 2.0, x + r * 1.36, y + r * 9), 'Z'); fill_stroke(c, rgb(COATD), lw); path(c, ('M', x - r * 1.18, y + r * 1.30), ('C', x - r * .7, y + r * .78, x + r * .7, y + r * .78, x + r * 1.18, y + r * 1.30), ('C', x + r * .8, y + r * 1.86, x - r * .8, y + r * 1.86, x - r * 1.18, y + r * 1.30), 'Z'); fill_stroke(c, rgb(FURD), lw * .9)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.save(); c.translate(.34, -1.42); c.rotate(-.42); rrect_(c, -.62, -.055, 1.10, .11, .01, rgb('FFC23D'), .06); c.restore(); [(oval(c, k * .93, .10, .12, .18), fill_stroke(c, rgb(SKD), .10)) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, .95, 0, 2 * math.pi); fill_stroke(c, rgb(HAIRD), .110); [(c.new_path(), c.move_to(k * .12, .88), c.curve_to(k * .62, .5, k * .60, -.3, k * .20, -.78), c.set_source_rgba(*INK, .25), c.set_line_width(.045), c.stroke()) for k in (-1, 1)]; c.new_path(); c.arc(0, -1.12, .52, 0, 2 * math.pi); fill_stroke(c, rgb(HAIRD), .110); [(c.new_path(), c.arc(0, -1.12, q, .9 + i, 3.6 + i), c.set_source_rgba(*INK, .28), c.set_line_width(.045), c.stroke()) for i, q in enumerate((.36, .20))]; c.restore()
def notes17(c, t, lines, write=1.0, last=None, y0=0):
    """A page of her notes. lines: what is already there; last: the line she is writing; write: how far she is."""
    ink = rgb('2A3F8A'); c.save(); c.translate(540, 790 + y0); c.rotate(-.022); rr(c, -462, -466, 940, 1010, 30); fillc(c, (0, 0, 0), .35); rrect_(c, -472, -486, 944, 1012, 30, rgb('FFFBEF'), 17); [line(c, [(-440, -330 + 88 * i), (440, -330 + 88 * i)], 3, rgb('9CC0F0'), .55) for i in range(10)]; line(c, [(-372, -470), (-372, 508)], 3, rgb('FF8FA3'), .7); [(c.new_path(), c.arc(-410 + 91 * i, -486, 19, 0, 2 * math.pi), fillc(c, INK), line(c, [(-410 + 91 * i, -486), (-410 + 91 * i, -532)], 15, INK), line(c, [(-410 + 91 * i, -486), (-410 + 91 * i, -530)], 7, rgb('C9D0EE'))) for i in range(10)]
    for i, (w, col) in enumerate(lines): text(c, w, -344, -342 + 88 * i, 74, rgb(col), font='Patrick Hand', align='l', bold=True)
    n = len(lines); x, y = -344, -342 + 88 * n
    if last: m = int(len(last) * clamp(write) + .001); w = text(c, last[:m], x, y, 74, ink, font='Patrick Hand', align='l', bold=True) if m else 0; x += w
    c.restore(); return 540 + x + 8, 790 + y0 + y - 12      # where the pencil is
def arrowhead17(c, x, y, s, rot, col): c.save(); c.translate(x, y); c.rotate(rot); poly(c, [(0, 0), (-s, -s * .62), (-s * .72, 0), (-s, s * .62)]); fillc(c, col); c.restore()
def milepost17(c, x, y, s, lab, lit=1.0, big=False): line(c, [(x, y), (x, y - s)], s * .060, mink(lit)); line(c, [(x, y), (x, y - s)], s * .034, mt('F4F1FF', lit)); w = s * (.62 if big else .42); rrect_(c, x - w / 2, y - s * 1.18, w, s * .36, s * .03, mt('39A96B' if not big else 'E8384F', lit), s * .030, mink(lit)); text(c, lab, x, y - s * .925, s * (.215 if len(lab) < 4 else .185), PAPER)
def dust17(c, x, y, u, s=1.0, col='E0A070', seed=4, n=16):
    """Something heavy has landed in a dry field."""
    if not 0 <= u < 1.6: return
    R = random.Random(seed)
    for i in range(n): a = math.pi * (1 + i / (n - 1)); k = out_cubic(u / .7); puff(c, x + math.cos(a) * 260 * s * k * R.uniform(.7, 1.2), y + math.sin(a) * 90 * s * k * R.uniform(.5, 1.2) - 40 * u, (30 + 62 * k) * s * R.uniform(.7, 1.2), rgb(col), .75 * (1 - ramp(u, .35, 1.5)))
def title17(c, u, y=480):
    """The words of the channel, but this time it has already happened."""
    k = out_back(u / .24, 1.7); g = cairo.LinearGradient(0, y - 20, 0, y + 180)
    for q, col in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438')): g.add_color_stop_rgb(q, *rgb(col))
    with Cam(c, max(.02, k), CX, y, rot=-.03 * (1 - ease(u / .3))): text(c, 'YOU', CX, y - 220, 104, PAPER, stroke=15); text(c, 'MADE IT TO', CX, y - 60, 158, PAPER, stroke=20, track=2); text(c, 'MORNING!', CX, y + 125, 188, source=g, stroke=21, track=1)
