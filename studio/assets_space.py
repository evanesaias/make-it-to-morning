"""Set pieces for Night 38 (a true story: water in a space helmet, a night that lasts half an hour): the limb of the Earth by day, at sunset, at night with its cities and at sunrise (`limb38`), the whole Earth with a night side and an orbit (`globe38`), a space station from far away at any size (`iss38`), its outside from very near with handrails (`hull38`) and its airlock with a white flap (`hatch38`), him in a spacesuit from the chest up (`suit38`, from behind and cut open `nape38`) and as a whole, turned any way (`astro38`), water in a helmet that has no down (`wet38`: 1 ears, 2 eyes, 3 nose; or a pool at the bottom, as on Earth), a hand with fingers (`hand38`), mission control, a map with two ways home, a reel with a steel line, a little dog made of stars, the inside of an airlock, a cabin, six cups, a round window, a snorkel.
Light: 'day', 'set', 'night', 'dawn'."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, bubble_
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_poles import folk26, face26, stamp26
from runstory import bow, carrier, RIB

_c38 = {}
def once38(key, w, h, fn, alpha=False):
    if key not in _c38: s, c = surface(w, h, alpha); fn(c); _c38[key] = s
    return _c38[key]
def put38(c, s, x, y, a=1.0, ext=False): c.save(); c.set_source_surface(s, x, y); (c.get_source().set_extend(cairo.EXTEND_PAD) if ext else None); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
WATER = rgb('62CDF6'); WATER_L = rgb('D6F6FF'); WATER_D = rgb('2C86D8')
L38 = {
 'day':   dict(k=1.0, suit='F5F7FD', suit2='B9C4E2', hull=('FFFFFF', 'DDE4F2', '9FACD0', '5A6798'), seam='8794BE', rail='F2B93C', ink=1.0, rim=(1, 1, 1)),
 'set':   dict(k=.86, suit='F3D9CF', suit2='A78FB8', hull=('FFD0A4', 'C993A4', '6C5C98', '2F2C64'), seam='6A5890', rail='F2A53C', ink=.95, rim=(1, .72, .42)),
 'night': dict(k=.52, suit='8C9ACB', suit2='4A5892', hull=('6D7DBA', '46559A', '27326E', '141A48'), seam='2C3876', rail='A8853C', ink=.62, rim=(.55, .68, 1)),
 'dawn':  dict(k=1.0, suit='FFF3E2', suit2='D3B6CC', hull=('FFF6E4', 'F4D2C4', 'B08FBE', '5F5794'), seam='B490B4', rail='F6BE45', ink=1.0, rim=(1, .92, .7)),
}
def q38(col, lit): return mt(col, L38[lit]['k'])

# ---------------- sky and Earth ----------------
def _stars(c, w=1500, h=2400, n=330, seed=11):
    c.rectangle(0, 0, w, h); lgrad(c, 0, 0, 0, h, ((0, '02030E'), (.55, '060B28'), (1, '0A1238'))); c.fill(); R = random.Random(seed); c.save(); c.translate(w * .55, h * .36); c.rotate(-.9); soft(c, 0, 0, w * .95, 150, rgb('6C7FE0'), .20); soft(c, 40, 30, w * .6, 60, rgb('D3C8FF'), .13); c.restore()
    for i in range(n): x, y, r = R.uniform(0, w), R.uniform(20, h), 1.1 + 3.0 * R.random() ** 3.2; c.new_path(); c.arc(x, y, r, 0, 7); fillc(c, (1, 1, .97), R.uniform(.35, 1)); (glow(c, x, y, r * 6, rgb('BFD0FF'), .4) if r > 2.9 else None)
def stars38(c, dx=0.0, dy=0.0, rot=0.0):
    c.save(); c.translate(CX, H / 2); c.rotate(rot); c.translate(-CX, -H / 2); put38(c, once38('stars', 1500, 2400, _stars), -210 + dx, -240 + dy, ext=True); c.restore()
E38 = {'day': ('5CC2F6', '2E86E0', '1C5CC4', '123E98'), 'set': ('2A4C9E', '16296C', '0C1646', '070C2C'), 'night': ('14265E', '0D1A48', '081034', '050A24'), 'dawn': ('4C78CC', '2C4A9C', '182A6C', '0C1644')}
CR38, CW38, CH38 = 1500, 2700, 1500      # radius of the big Earth, size of its picture; the top of the ball is at (CW38 / 2, 100)
def _limb(c, mode):
    R, x0, y0 = CR38, CW38 / 2, 100 + CR38; E = E38[mode]; g = cairo.RadialGradient(x0, y0, R - 1000, x0, y0, R)
    for p, col in ((0, E[3]), (.45, E[2]), (.80, E[1]), (1, E[0])): g.add_color_stop_rgb(p, *rgb(col))
    c.new_path(); c.arc(x0, y0, R, 0, 7); c.set_source(g); c.fill(); c.save(); c.new_path(); c.arc(x0, y0, R, 0, 7); c.clip(); r_ = random.Random(5); day = mode in ('day', 'dawn')
    def at(th, dep, fn): c.save(); c.translate(x0, y0); c.rotate(th); c.translate(0, -(R - dep)); c.scale(1, clamp(.16 + dep / 620)); fn(); c.restore()      # th: along the horizon, dep: how far in from the edge
    LAND = ((-.60, 300, 1.2), (-.34, 520, 1.5), (-.06, 250, .9), (.20, 560, 1.7), (.40, 260, 1.1), (.66, 460, 1.4), (-.82, 620, 1.5), (.02, 900, 1.8))
    for i, (th, dep, z) in enumerate(LAND):
        Rr = random.Random(20 + i); P = [(z * Rr.uniform(120, 230) * math.cos(a), z * Rr.uniform(70, 150) * math.sin(a)) for a in [j * 2 * math.pi / 13 for j in range(13)]]
        def f(): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(26); col = rgb({'day': '6FBF7C', 'dawn': '6A8F9C'}.get(mode, '182450')); c.set_source_rgba(*col, .92 if day else .8); c.fill_preserve(); c.stroke(); c.new_path(); [c.line_to(p[0] * .6 + 14, p[1] * .55 - 8) for p in P]; c.close_path(); c.set_source_rgba(*mix(col, rgb('E8D79A'), .45 if day else .0), .8); c.fill()
        at(th, dep, f)
        if not day:
            for _ in range(46): a, b = Rr.gauss(0, z * 90), Rr.gauss(0, z * 62); s_ = Rr.uniform(2.0, 5.2); at(th, dep, lambda: (glow(c, a, b, s_ * 4.2, rgb('FFB84A'), .55), oval(c, a, b, s_, s_), fillc(c, 'FFE9A8', .95)))
            C = [(Rr.gauss(0, z * 90), Rr.gauss(0, z * 60)) for _ in range(5)]; [at(th, dep, lambda: line(c, [p, q], 2.4, rgb('FFB84A'), .45)) for p, q in zip(C, C[1:])]
    for i in range(46 if day else 26):
        th, dep = r_.uniform(-.95, .95), 20 + 980 * r_.random() ** 1.5; a = r_.uniform(120, 330); al = (.62 if day else .13) * r_.uniform(.5, 1); at(th, dep, lambda: [soft(c, dx * a, dy, a * z, 26 * z + 8, (1, 1, 1) if day else rgb('8FA4E6'), al) for dx, dy, z in ((0, 0, 1), (-.5, 16, .7), (.55, -14, .75), (.2, 26, .5))])
    if day:
        for th, dep, z in ((-.20, 430, 1.0), (.50, 760, 1.4)): at(th, dep, lambda: [soft(c, z * (16 + 9.5 * j) * math.cos(.52 * j + b), z * (16 + 9.5 * j) * math.sin(.52 * j + b), z * (34 + 3 * j), z * (17 + 1.2 * j), (1, 1, 1), .62 - .018 * j, .52 * j + b + 1.4) for j in range(19) for b in (0, math.pi)])
    c.restore()
def limb38(c, t, y, mode='day', cx=540, turn=0.0, speed=.010, sun=None, a=1.0, z=1.0, up=False):
    """The edge of the Earth, its top at (cx, y). sun: angle along the edge where the sun stands (0 is the top). up: it hangs over us."""
    c.save(); c.translate(cx, y); (c.scale(1, -1) if up else None); c.scale(z, z); R = CR38; day = mode in ('day', 'dawn')
    air = {'day': ('9FE4FF', .85, 120), 'dawn': ('BFE6FF', .9, 120), 'set': ('5FA8FF', .55, 90), 'night': ('49E0B0', .34, 60)}[mode]; g = cairo.RadialGradient(0, R, R - 6, 0, R, R + air[2]); g.add_color_stop_rgba(0, *rgb(air[0]), air[1]); g.add_color_stop_rgba(.22, *rgb(air[0]), air[1] * .42); g.add_color_stop_rgba(1, *rgb(air[0]), 0); c.new_path(); c.arc(0, R, R + air[2], 0, 7); c.set_source(g); c.fill()
    if sun is not None:
        sx, sy = (R + 4) * math.sin(sun), R - (R + 4) * math.cos(sun)
        for rr_, col, al in ((760, 'FF7A3C', .50), (420, 'FFB45A', .75), (170, 'FFF0C0', .95)): c.save(); c.translate(sx, sy); c.rotate(sun); c.scale(1, .42 if rr_ > 200 else .8); glow(c, 0, 0, rr_, rgb(col), al); c.restore()
    c.save(); c.translate(0, R); c.rotate(turn + t * speed); c.translate(0, -R); put38(c, once38(('limb', mode), CW38, CH38, lambda c_: _limb(c_, mode), True), -CW38 / 2, -100, a); c.restore()
    c.new_path(); c.arc(0, R, R - 1, 0, 7); c.set_source_rgba(*rgb('E8FBFF' if day else '8FE8D0' if mode == 'night' else 'A8CCFF'), .85 if day else .55); c.set_line_width(5); c.stroke()
    if sun is not None: c.new_path(); c.arc(0, R, R + 2, sun - math.pi / 2 - .34, sun - math.pi / 2 + .34); g = cairo.LinearGradient(sx - 500, 0, sx + 500, 0); [g.add_color_stop_rgba(p, *rgb(q), w) for p, q, w in ((0, 'FF6A3C', 0), (.3, 'FF8A4C', .9), (.5, 'FFF6D8', 1), (.7, 'FF8A4C', .9), (1, 'FF6A3C', 0))]; c.set_source(g); c.set_line_width(13); c.stroke()
    c.restore()
def globe38(c, t, x, y, r, ang=.6, spin=0.0):
    """The whole Earth. Its night side is on the right; ang turns the border."""
    glow(c, x, y, r * 1.35, rgb('7CC8FF'), .55, .70); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); lgrad(c, x - r, y - r, x + r, y + r, ((0, '6FD0FA'), (.6, '2A7FDC'), (1, '1A52B4'))); c.paint(); R = random.Random(4)
    for i, (a, b, z) in enumerate(((-.45, -.35, .42), (.25, .30, .46), (-.10, .75, .30), (.55, -.55, .36), (-.75, .35, .26))): Rr = random.Random(60 + i); c.new_path(); [c.line_to(x + r * (a + z * Rr.uniform(.6, 1.05) * math.cos(q)), y + r * (b + z * .8 * Rr.uniform(.6, 1.05) * math.sin(q))) for q in [j * 2 * math.pi / 11 for j in range(11)]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(r * .06); c.set_source_rgb(*rgb('70C07E')); c.fill_preserve(); c.stroke()
    [soft(c, x + r * R.uniform(-.9, .9), y + r * R.uniform(-.9, .9), r * R.uniform(.2, .5), r * .07, (1, 1, 1), .75) for _ in range(12)]
    c.save(); c.translate(x, y); c.rotate(ang); c.rectangle(0, -r * 1.1, r * 1.2, r * 2.2); c.set_source_rgba(.02, .04, .16, .84); c.fill(); lgrad(c, -r * .16, 0, r * .02, 0, ((0, (.02, .04, .16), 0), (1, (.02, .04, .16), .84))); c.rectangle(-r * .16, -r * 1.1, r * .17, r * 2.2); c.fill(); [(glow(c, a_, b_, r * .05, rgb('FFB84A'), .8), oval(c, a_, b_, r * .012, r * .012), fillc(c, 'FFE9A8')) for a_, b_ in [(r * R.uniform(.12, .85), r * R.uniform(-.75, .75)) for _ in range(26)]]; c.restore(); c.restore(); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*INK); c.set_line_width(max(3, r * .045)); c.stroke()

# ---------------- the station ----------------
def _iss(c, lit):
    P = L38[lit]; ink = mink(P['ink']); q = lambda v: q38(v, lit); lw = .0075; c.translate(700, 420); c.scale(1300, 1300); c.set_line_join(cairo.LINE_JOIN_ROUND); fs = lambda col, k=1.0: fill_stroke(c, col, lw * k, ink)
    for k in (-1, 1):
        for x in (.475, .345):
            for sd in (-1, 1):
                X = k * x; line(c, [(X, sd * .02), (X, sd * .30)], .008, ink); rr(c, X - .052, sd * .038 if sd > 0 else -.298, .104, .26, .006); c.set_source_rgb(*q('E9A23A')); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
                y0 = .038 if sd > 0 else -.298; [line(c, [(X - .048, y0 + .26 * i / 9), (X + .048, y0 + .26 * i / 9)], .0026, q('9C5F22'), .9) for i in range(1, 9)]; line(c, [(X, y0 + .004), (X, y0 + .256)], .006, q('FFD98A'), .9); poly(c, [(X - .048, y0 + .02), (X - .010, y0 + .004), (X - .048, y0 + .10)]); fillc(c, (1, 1, 1), .16)
    for k in (-1, 1):
        for i in range(3): rr(c, k * (.115 + .036 * i) - .015, .024, .030, .155, .004); fs(q('EFF3FA'), .8)
    rr(c, -.545, -.020, 1.09, .040, .008); fs(q('C9D2E6')); [line(c, [(-.53 + .0385 * i, -.015), (-.51 + .0385 * i, .015), (-.4915 + .0385 * i, -.015)], .0036, q('7C88B0')) for i in range(28)]
    def cyl(x, y, w, h, col='F0F3FA', vert=True):
        rr(c, x - w / 2, y - h / 2, w, h, min(w, h) * .28); fs(q(col)); c.save(); rr(c, x - w / 2, y - h / 2, w, h, min(w, h) * .28); c.clip()
        if vert: c.rectangle(x + w * .16, y - h, w, h * 2)
        else: c.rectangle(x - w, y + h * .16, w * 2, h)
        c.set_source_rgba(*q('5E6A9A'), .45); c.fill(); [line(c, [(x - w, y - h / 2 + h * i / 4), (x + w, y - h / 2 + h * i / 4)] if vert else [(x - w / 2 + w * i / 4, y - h), (x - w / 2 + w * i / 4, y + h)], .003, q('8794BE'), .8) for i in (1, 2, 3)]; c.restore()
    cyl(-.095, .112, .10, .052, vert=False); cyl(.095, .112, .12, .056, vert=False); cyl(0, .070, .064, .090); cyl(0, .165, .064, .090); cyl(-.075, .205, .092, .050, vert=False); cyl(.085, .205, .11, .054, 'E4E9F4', False); cyl(0, .255, .056, .080); cyl(0, .325, .050, .066, 'D4DCEE')
    for k in (-1, 1): rr(c, k * .085 - .055, .300, .110, .046, .005); fs(q('3E63C8')); [line(c, [(k * .085 - .055 + .022 * i, .302), (k * .085 - .055 + .022 * i, .344)], .0026, q('A9C0F2'), .8) for i in range(1, 5)]
    [(oval(c, x, y, .0065, .0065), fillc(c, 'FFE08A' if lit in ('night', 'set') else '27356F')) for x, y in ((.095, .105), (.125, .105), (0, .165), (.085, .200), (-.095, .105))]
HATCH38 = (-.128, .205)      # where the airlock is, in lengths of the station
def iss38(c, x, y, s, lit='day', rot=0.0, a=1.0):
    """The whole station, s: from one end to the other. Gives back a function that says where a point of it is on the screen."""
    c.save(); c.translate(x, y); c.rotate(rot); k = s / (1300 * 1.09); c.scale(k, k); put38(c, once38(('iss', lit), 1400, 900, lambda c_: _iss(c_, lit), True), -700, -420, a); c.restore(); co, si = math.cos(rot), math.sin(rot); L_ = s / 1.09; return lambda u, v: (x + L_ * (u * co - v * si), y + L_ * (u * si + v * co))
def _hull(c, lit):
    P = L38[lit]; h0, h1, h2, h3 = P['hull']; ink = mink(P['ink']); W_, Y = 2600, 60; c.rectangle(0, Y, W_, 1500); lgrad(c, 0, Y, 0, Y + 900, ((0, h1), (.05, h0), (.24, h1), (.62, h2), (1, h3))); c.fill(); R = random.Random(8); sm = rgb(P['seam']); YS = (Y + 70, Y + 210, Y + 420, Y + 700)
    X = [-120, 250, 700, 1010, 1460, 1840, 2210, W_ + 40]
    for i, (xa, xb) in enumerate(zip(X, X[1:])):
        for j, (a, b) in enumerate(zip((Y,) + YS, YS + (Y + 1300,))):
            rr(c, xa + 8, a + 8, xb - xa - 16, b - a - 16, 20); c.set_source_rgba(1, 1, 1, (.05, .16, .10, .20, .08)[(i * 2 + j) % 5]); c.fill_preserve(); c.set_source_rgba(*sm, .55); c.set_line_width(4.5); c.stroke()
            if b - a > 120: [(oval(c, xx, yy, 5, 5), fillc(c, sm, .8)) for xx in (xa + 32, xb - 32) for yy in (a + 34, b - 34)]
            if (i + 2 * j) % 5 == 1 and b - a > 120: [line(c, [(xa + 60, a + 60 + 22 * m), (xb - 60, a + 60 + 22 * m)], 7, sm, .55) for m in range(4)]
    for y0, amp, col in ((Y + 172, 9, 'E8674F'), (Y + 190, 9, '3E63C8')): line(c, [(x, y0 + amp * math.sin(x / 90)) for x in range(-20, W_ + 20, 24)], 15, ink, .85); line(c, [(x, y0 + amp * math.sin(x / 90)) for x in range(-20, W_ + 20, 24)], 7, q38(col, lit))
    line(c, [(-10, Y), (W_ + 10, Y)], 15, ink)
    for x, y, s_ in ((330, Y + 560, 74), (1650, Y + 560, 74)): oval(c, x, y, s_, s_); fill_stroke(c, q38('C9D2E6', lit), 13, ink); oval(c, x, y, s_ * .62, s_ * .62); fill_stroke(c, rgb('FFCF7A') if lit in ('night', 'set') else rgb('2A3C82'), 10, ink); line(c, [(x - 20, y - 14), (x + 6, y - 26)], 7, (1, 1, 1), .7)
    for x, y, w in ((760, Y + 330, 300), (2050, Y + 330, 300)): rr(c, x, y, w, 64, 12); fill_stroke(c, q38('F0F3FA', lit), 9, ink); text(c, 'SPACE STATION', x + w / 2, y + 46, 38, mix(ink, q38('3E63C8', lit), .6))
def hull38(c, t, lit='day', y=1010, dx=0.0, rails=True, x0=-500):
    """The outside of a module, very near. Its upper edge is at y."""
    put38(c, once38(('hull', lit), 2600, 1600, lambda c_: _hull(c_, lit), True), x0 + dx, y - 60)
    if rails: [rail38(c, x0 + dx + x, y + 6, 250, lit) for x in (170, 640, 1110, 1580, 2050)]
def rail38(c, x, y, w, lit='day', h=52, col=None):
    """A handrail with two feet. x, y: its left foot on the hull."""
    P = L38[lit]; ink = mink(P['ink']); q = rgb(P['rail']) if col is None else col
    for wd, cl in ((34, ink), (18, q)): line(c, [(x + 24, y), (x + 24, y - h), (x + w - 24, y - h), (x + w - 24, y)], wd, cl)
    line(c, [(x + 34, y - h - 4), (x + w - 34, y - h - 4)], 5, (1, 1, 1), .55 * P['k'])
def cable38(c, P_, lit='day', w=7, slack=0.0):
    """The steel line. P_: points; slack lets it hang in a wave that no gravity straightens."""
    ink = mink(L38[lit]['ink']); [line(c, P_, wd, cl) for wd, cl in ((w * 2.1, ink), (w, q38('DCE4F6', lit)))]

# ---------------- water without a down ----------------
def _level(k, u):
    """Where the water ends, below the middle of the head, in head radii. u: across."""
    mid = np.interp(k, (0, .6, 1, 2, 3), (-2.3, -1.45, -.62, .27, .41)); side = np.interp(k, (0, .6, 1, 2, 3), (-2.3, -.70, .42, .62, .78)); v = clamp((abs(u) - .45) / .62); return mid + (side - mid) * v * v * (3 - 2 * v)
def wet38(c, hx, hy, Rh, x, y, r, t, k, redraw=None, slosh=0.0, floor=None):
    """Water in the helmet (middle hx, hy, radius Rh) around a head at x, y with radius r. k: how far it has come. redraw(c): draws the head again, for what water does to a face. floor: 0..1, a pool at the bottom, as on Earth."""
    if k <= .02 and not floor: return
    U = [-2.1 + 4.2 * i / 40 for i in range(41)]; wv = lambda u: .050 * math.sin(u * 3.1 + t * 4.2) + .030 * math.sin(u * 7.3 - t * 6.1) + slosh * .16 * math.sin(u * 1.5 + t * 9)
    E = [(x + u * r, y + r * (_level(k, u) + wv(u))) for u in U] if not floor else [(x + u * r, y + r * (lerp(2.0, .92, floor) + .6 * wv(u))) for u in U]; far = -4 if not floor else 4
    def region(): c.new_path(); c.move_to(x - 2.4 * r, y + far * r); [c.line_to(*p) for p in E]; c.line_to(x + 2.4 * r, y + far * r); c.close_path()
    c.save(); c.new_path(); c.arc(hx, hy, Rh, 0, 7); c.clip(); c.save(); region(); c.clip()
    if redraw: c.save(); c.translate(x + .03 * r * math.sin(t * 2.3), y - .02 * r + .03 * r * math.sin(t * 3.1)); c.scale(1.13, 1.13 + .03 * math.sin(t * 2.7)); c.translate(-x, -y); redraw(c); c.restore()
    c.new_path(); c.rectangle(hx - Rh, hy - Rh, 2 * Rh, 2 * Rh); g = cairo.LinearGradient(0, hy - Rh, 0, hy + Rh); g.add_color_stop_rgba(0, *WATER_D, .58); g.add_color_stop_rgba(1, *WATER, .34); c.set_source(g); c.fill(); R = random.Random(6)
    for i in range(9): sp = R.uniform(.10, .22); v = (t * sp + R.random()) % 1; bubble_(c, hx + Rh * R.uniform(-.85, .85) + r * .06 * math.sin(t * 3 + i), hy + Rh * (1 - 2 * v) * .95, r * R.uniform(.035, .09), .85)
    c.restore(); poly(c, E, False); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*WATER_D, .9); c.set_line_width(r * .15); c.stroke_preserve(); c.set_source_rgba(*WATER_L, 1); c.set_line_width(r * .075); c.stroke(); c.restore()
def blob38(c, x, y, r, t, seed=0, a=1.0, wob=.10):
    """A piece of water that floats."""
    if r < 1: return
    P = [(x + r * math.cos(q) * (1 + wob * math.sin(2 * q + t * 3.1 + seed) + wob * .5 * math.sin(3 * q - t * 4.3 + seed * 2)), y + r * math.sin(q) * (1 + wob * math.sin(2 * q + t * 3.1 + seed + 1.6) + wob * .5 * math.sin(3 * q - t * 4.3 + seed * 2))) for q in [i * 2 * math.pi / 28 for i in range(28)]]
    poly(c, P); c.set_source_rgba(*WATER, .62 * a); c.fill_preserve(); c.set_source_rgba(*INK, .9 * a); c.set_line_width(max(2, r * .10)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); poly(c, [(x + (px - x) * .86, y + (py - y) * .86) for px, py in P]); c.set_source_rgba(*WATER_L, .8 * a); c.set_line_width(max(1, r * .06)); c.stroke(); oval(c, x - r * .34, y - r * .38, r * .24, r * .15, -.6); fillc(c, (1, 1, 1), .95 * a)

# ---------------- him in a spacesuit ----------------
def arm38(c, a, h, r, bend=1, lit='day', glove=EMBER, stripe=TEAL, l=(1.35, 1.30), w=.74):
    """A white sleeve with a glove. a: shoulder, h: hand."""
    P = L38[lit]; ink = mink(P['ink']); e = joint(*a, *h, r * l[0], r * l[1], bend); line(c, [a, e, h], r * w, ink); line(c, [a, e, h], r * (w - .20), rgb(P['suit'])); u = .42; m = (lerp(a[0], e[0], u), lerp(a[1], e[1], u)); d = math.atan2(e[1] - a[1], e[0] - a[0]); c.save(); c.translate(*m); c.rotate(d); rr(c, -r * .12, -r * (w - .20) / 2, r * .24, r * (w - .20), 2); fillc(c, q38(stripe, lit)); c.restore()
    d = math.atan2(h[1] - e[1], h[0] - e[0]); c.save(); c.translate(*h); c.rotate(d); rr(c, -r * .40, -r * .36, r * .26, r * .72, r * .10); fill_stroke(c, q38('9DA9CC', lit), r * .09, ink); c.new_path(); c.arc(r * .16, -bend * r * .26, r * .16, 0, 7); fill_stroke(c, q38(glove, lit), r * .09, ink); c.save(); c.scale(1.15, 1); c.new_path(); c.arc(r * .12, 0, r * .32, 0, 7); c.restore(); fill_stroke(c, q38(glove, lit), r * .10, ink); c.restore()
HEL = 1.80      # radius of the glass, in head radii
def suit38(c, x, y, r, t, lit='day', w=0.0, hands=None, bends=(1, -1), lamps=0.0, slosh=0.0, floor=None, pack=True, helmet=True, visor=True, valve=0.0, snork=0.0, inside=None, over=None, ribbon=True, stripe=TEAL, pal=None, badge='38', tone='1B2C74', al=(1.75, 1.65), **face):
    """Him from the chest up in a spacesuit, facing us; x, y: his head, r: its radius. w: how far the water has come (wet38). hands: from the head, in r. valve: the red one by his left ear lights up. inside(c): something else in the helmet. pal(c, x, y, r): another head than his."""
    P = L38[lit]; ink = mink(P['ink']); su, s2 = rgb(P['suit']), rgb(P['suit2']); lw = r * .115; hx, hy, Rh = x + .06 * r, y - .16 * r, HEL * r; face.setdefault('halo', False); H_ = [(x + h[0] * r, y + h[1] * r) if h else None for h in (hands or (None, None))]
    if pack:
        rr(c, x - 2.05 * r, y - 1.95 * r, 4.2 * r, 6.4 * r, .55 * r); fill_stroke(c, q38(SUN, lit), lw, ink); rr(c, x - 1.75 * r, y - 1.70 * r, 3.6 * r, .5 * r, .2 * r); fillc(c, mix(q38(SUN, lit), (1, 1, 1), .28)); (bow(c, x - 1.80 * r, y - 1.80 * r, r * 1.05, t, .3, P['k'], ink) if ribbon else None)
    path(c, ('M', x - 2.25 * r, y + 16 * r), ('C', x - 2.45 * r, y + 3.2 * r, x - 2.15 * r, y + 1.95 * r, x - .95 * r, y + 1.66 * r), ('L', x + 1.05 * r, y + 1.66 * r), ('C', x + 2.25 * r, y + 1.95 * r, x + 2.5 * r, y + 3.2 * r, x + 2.3 * r, y + 16 * r), 'Z'); c.set_source_rgb(*su); c.fill_preserve(); c.save(); c.clip_preserve(); c.new_path(); c.rectangle(x + 1.05 * r, y, 3 * r, 12 * r); c.set_source_rgba(*s2, .55); c.fill(); [line(c, [(x + k * 1.42 * r, y + 1.9 * r), (x + k * 1.66 * r, y + 16 * r)], r * .26, q38(stripe, lit)) for k in (-1, 1)]; c.restore(); path(c, ('M', x - 2.25 * r, y + 16 * r), ('C', x - 2.45 * r, y + 3.2 * r, x - 2.15 * r, y + 1.95 * r, x - .95 * r, y + 1.66 * r), ('L', x + 1.05 * r, y + 1.66 * r), ('C', x + 2.25 * r, y + 1.95 * r, x + 2.5 * r, y + 3.2 * r, x + 2.3 * r, y + 16 * r)); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    rr(c, x - .82 * r, y + 2.75 * r, 1.72 * r, 1.45 * r, .16 * r); fill_stroke(c, mix(su, s2, .45), lw * .9, ink); rr(c, x - .62 * r, y + 2.95 * r, .74 * r, .40 * r, .07 * r); fill_stroke(c, q38('24387E', lit), lw * .6, ink); text(c, badge, x - .25 * r, y + 3.27 * r, r * .34, q38('8DFCEB', lit)); [(oval(c, x + (.36 + .28 * i) * r, y + 3.15 * r, .10 * r, .10 * r), fill_stroke(c, q38(col, lit), lw * .5, ink)) for i, col in enumerate((EMBER, SUN))]; [(rr(c, x + (-.60 + .36 * i) * r, y + 3.62 * r, .22 * r, .36 * r, .06 * r), fill_stroke(c, q38('9DA9CC', lit), lw * .5, ink)) for i in range(4)]
    if helmet:
        rr(c, x - 1.30 * r, y + 1.42 * r, 2.72 * r, .46 * r, .2 * r); fill_stroke(c, q38('9DA9CC', lit), lw * .9, ink)
        for k in (-1, 1):      # lamps
            lx, ly = hx + k * 2.06 * r, hy - .92 * r; c.save(); c.translate(lx, ly); c.rotate(k * .30); rr(c, -.24 * r, -.34 * r, .48 * r, .62 * r, .12 * r); fill_stroke(c, mix(su, s2, .5), lw * .8, ink); oval(c, 0, .02 * r, .15 * r, .17 * r); fill_stroke(c, mix(q38('9DA9CC', lit), rgb('FFFBE0'), lamps), lw * .5, ink); c.restore(); (glow(c, lx, ly, r * 1.5, rgb('FFF6D0'), .7 * lamps) if lamps > .02 else None)
        c.new_path(); c.arc(hx, hy, 2.02 * r, 0, 7); fill_stroke(c, su, lw, ink); c.save(); c.new_path(); c.arc(hx, hy, 2.0 * r, 0, 7); c.clip(); c.new_path(); c.arc(hx + .5 * r, hy + .45 * r, 2.0 * r, 0, 7); c.rectangle(hx + 3 * r, hy - 3 * r, -6 * r, 6 * r); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(1, 1, 1, .0); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
        c.new_path(); c.arc(hx, hy, Rh, 0, 7); lgrad(c, hx, hy - Rh, hx, hy + Rh, ((0, mix(rgb(tone), (0, 0, .1), .45)), (1, mix(rgb(tone), rgb('5C8CF0'), .30)))); c.fill()
    c.save(); (c.new_path(), c.arc(hx, hy, Rh, 0, 7), c.clip()) if helmet else None; draw_ = (lambda c_: head(c_, x, y, r, **face)) if pal is None else (lambda c_: pal(c_, x, y, r)); (glow(c, x, y, r * 1.7, rgb('A9B6FF'), .35) if pal is None else None); draw_(c); (inside(c) if inside else None)
    if snork > .02: snorkel38(c, x, y, r, snork, lit)
    c.restore(); wet38(c, hx, hy, Rh, x, y, r, t, w, draw_, slosh, floor)
    if helmet:
        c.save(); c.new_path(); c.arc(hx, hy, Rh, 0, 7); c.clip()
        if visor: path(c, ('M', hx - Rh, hy - Rh * 1.1), ('L', hx - Rh, hy - Rh * .62), ('C', hx - Rh * .5, hy - Rh * .86, hx + Rh * .5, hy - Rh * .86, hx + Rh, hy - Rh * .62), ('L', hx + Rh, hy - Rh * 1.1), 'Z'); fill_stroke(c, q38('F4B53C', lit), lw * .7, ink); line(c, [(hx - Rh * .30, hy - Rh * .93), (hx + Rh * .1, hy - Rh * .95)], r * .07, (1, 1, 1), .6)
        c.new_path(); c.arc(hx, hy, Rh * .88, math.pi * .93, math.pi * 1.20); c.set_source_rgba(1, 1, 1, .50); c.set_line_width(r * .15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.new_path(); c.arc(hx, hy, Rh * .88, math.pi * 1.25, math.pi * 1.29); c.stroke(); c.new_path(); c.arc(hx, hy, Rh * .90, math.pi * .10, math.pi * .34); c.set_source_rgba(*P['rim'], .28); c.set_line_width(r * .10); c.stroke(); c.restore()
        c.new_path(); c.arc(hx, hy, Rh, 0, 7); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        vx, vy = hx + 1.98 * r, hy + .42 * r; (glow(c, vx, vy, r * 1.1, rgb('FF5A4A'), .8 * valve) if valve > .02 else None); c.save(); c.translate(vx, vy); rr(c, -.10 * r, -.17 * r, .34 * r, .34 * r, .08 * r); fill_stroke(c, q38('9DA9CC', lit), lw * .6, ink); rr(c, .16 * r, -.24 * r, .22 * r, .48 * r, .08 * r); fill_stroke(c, q38('F0283C', lit), lw * .7, ink); c.restore()
    (over(c) if over else None)
    for i, k in ((0, -1), (1, 1)):
        if H_[i]: arm38(c, (x + k * 1.98 * r, y + 2.72 * r), H_[i], r, bends[i], lit, stripe=stripe, l=al, w=.84)
def snorkel38(c, x, y, r, k, lit='day'):
    """The tube: from his mouth down into the suit, where there is still air."""
    ink = mink(L38[lit]['ink']); P_ = [(x + .02 * r, y + .54 * r), (x + .42 * r, y + .78 * r), (x + .62 * r, y + 1.20 * r), (x + .56 * r, y + 2.2 * r)]; n = max(2, int(2 + 26 * k)); S = [tuple((1 - u) ** 3 * P_[0][i] + 3 * (1 - u) ** 2 * u * P_[1][i] + 3 * (1 - u) * u * u * P_[2][i] + u ** 3 * P_[3][i] for i in (0, 1)) for u in [j / 28 for j in range(n)]]; line(c, S, r * .30, ink); line(c, S, r * .17, rgb('3FA9F5')); line(c, [(p[0] - r * .03, p[1] - r * .02) for p in S], r * .045, (1, 1, 1), .7); rr(c, x - .16 * r, y + .42 * r, .36 * r, .22 * r, .09 * r); fill_stroke(c, SUN, r * .07, ink)
def astro38(c, x, y, s, t=0.0, rot=0.0, lit='day', feet=((-.10, .40), (.12, .42)), hands=((-.27, .02), (.27, .02)), facing=1, w=0.0, lamps=0.0, stripe=TEAL, glove=EMBER, ribbon=True, pal=None, pack=SUN, bends=(1, -1), kn=1, **face):
    """The whole of him, floating. x, y: his middle; s: his height; everything else from there, in s. rot: which way is up for him."""
    P = L38[lit]; ink = mink(P['ink']); su, s2 = rgb(P['suit']), rgb(P['suit2']); face.setdefault('halo', False); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .020
    def arm(i): a = ((-.105, -.115), (.105, -.115))[i]; h = hands[i]; e = joint(*a, *h, .145, .145, bends[i]); line(c, [a, e, h], .105, ink); line(c, [a, e, h], .070, su); line(c, [(lerp(a[0], e[0], .45), lerp(a[1], e[1], .45)), (lerp(a[0], e[0], .70), lerp(a[1], e[1], .70))], .070, q38(stripe, lit)); c.new_path(); c.arc(*h, .047, 0, 7); fill_stroke(c, q38(glove, lit), lw, ink)
    rr(c, -.165 - .045 * facing, -.255, .33, .40, .045); fill_stroke(c, q38(pack, lit), lw, ink); ((c.save(), c.scale(1 / s, 1 / s), bow(c, (-.165 * facing - .02) * s, -.245 * s, .13 * s, t, .4, P['k'], ink), c.restore()) if ribbon else None); arm(0 if facing > 0 else 1)
    for i, f in enumerate(feet): h = ((-.055, .10), (.055, .10))[i]; k = joint(*h, *f, .165, .165, (-1, 1)[i] * kn); line(c, [h, k, f], .125, ink); line(c, [h, k, f], .088, su); d = math.atan2(f[1] - k[1], f[0] - k[0]) - math.pi / 2; c.save(); c.translate(*f); c.rotate(d); rr(c, -.060, -.030, .125, .070, .028); fill_stroke(c, q38(glove, lit), lw, ink); c.restore()
    line(c, [(0, .085), (0, -.105)], .265, ink); line(c, [(0, .085), (0, -.105)], .228, su); rr(c, -.070, -.045, .14, .095, .015); fill_stroke(c, mix(su, s2, .5), lw * .7, ink); [(oval(c, -.035 + .035 * i, .0, .011, .011), fillc(c, q38(col, lit))) for i, col in enumerate((TEAL, EMBER, SUN))]; hy, R_ = -.335, .185
    for k in (-1, 1): rr(c, k * .182 - .024, hy - .115, .048, .070, .012); fill_stroke(c, mix(su, s2, .5), lw * .7, ink); (glow(c, k * .182, hy - .08, .16, rgb('FFF6D0'), .8 * lamps) if lamps > .02 else None)
    c.new_path(); c.arc(0, hy, R_, 0, 7); fill_stroke(c, su, lw, ink); G = R_ * .86; c.new_path(); c.arc(0, hy, G, 0, 7); lgrad(c, 0, hy - G, 0, hy + G, ((0, '0A1238'), (1, '30509C'))); c.fill(); c.save(); c.new_path(); c.arc(0, hy, G, 0, 7); c.clip(); r_ = .100; hh = hy + .020; draw_ = (lambda c_: head(c_, 0, hh, r_, lw=.012, **face)) if pal is None else (lambda c_: pal(c_, 0, hh, r_)); draw_(c); c.restore(); c.save(); c.scale(1 / s, 1 / s); wet38(c, 0, hy * s, G * s, 0, hh * s, r_ * s, t, w, lambda c_: (c_.save(), c_.scale(s, s), draw_(c_), c_.restore())); c.restore(); c.save(); c.new_path(); c.arc(0, hy, G, 0, 7); c.clip(); path(c, ('M', -G, hy - G), ('L', -G, hy - G * .62), ('C', -G * .5, hy - G * .86, G * .5, hy - G * .86, G, hy - G * .62), ('L', G, hy - G), 'Z'); fill_stroke(c, q38('F4B53C', lit), lw * .6, ink); c.new_path(); c.arc(0, hy, G * .84, math.pi * .93, math.pi * 1.2); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(.014); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore(); c.new_path(); c.arc(0, hy, G, 0, 7); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); arm(1 if facing > 0 else 0); c.restore()
    co, si = math.cos(rot), math.sin(rot); return lambda u, v: (x + s * (u * co - v * si), y + s * (u * si + v * co))
def partner38(c, x, y, r, mood='calm', look=(0, 0), blink=0.0): face26(c, x, y, r, 4, mood=mood, look=look, blink=blink)

# ---------------- from behind, cut open ----------------
def nape38(c, x, y, r, t, lit='day', k=0.0, shiver=0.0, look=0.0):
    """Him from behind, the helmet cut open: where it starts. k: 0 a drop at the vent, 1 as big as a fist."""
    P = L38[lit]; ink = mink(P['ink']); lw = r * .115; x += shiver * r * .03 * math.sin(t * 60); hx, hy, Rh = x, y - .16 * r, HEL * r
    path(c, ('M', x - 2.3 * r, y + 16 * r), ('C', x - 2.5 * r, y + 3.2 * r, x - 2.2 * r, y + 1.95 * r, x - 1.0 * r, y + 1.66 * r), ('L', x + 1.0 * r, y + 1.66 * r), ('C', x + 2.2 * r, y + 1.95 * r, x + 2.5 * r, y + 3.2 * r, x + 2.3 * r, y + 16 * r), 'Z'); fill_stroke(c, rgb(P['suit']), lw, ink); c.new_path(); c.arc(hx, hy, 2.02 * r, 0, 7); fill_stroke(c, rgb(P['suit']), lw, ink); c.new_path(); c.arc(hx, hy, Rh, 0, 7); lgrad(c, hx, hy - Rh, hx, hy + Rh, ((0, '0B1440'), (1, '2C4C9C'))); c.fill(); c.save(); c.new_path(); c.arc(hx, hy, Rh, 0, 7); c.clip(); glow(c, x, y, r * 1.7, rgb('A9B6FF'), .35); head(c, x, y, r, face=False, halo=False, tilt=look)
    rr(c, x - .42 * r, y + 1.26 * r, .84 * r, .6 * r, .1 * r); fill_stroke(c, q38('9DA9CC', lit), lw * .8, ink); [line(c, [(x - .24 * r + .16 * r * i, y + 1.36 * r), (x - .24 * r + .16 * r * i, y + 1.54 * r)], r * .06, ink) for i in range(4)]
    b = r * lerp(.10, .62, ease(k)); blob38(c, x + .10 * r * math.sin(t * 1.3), y + lerp(1.18, .84, ease(k)) * r, b, t, 2, wob=.08); [blob38(c, x + (.52 * q_ - .1) * r, y + (1.0 - .22 * i) * r, r * (.07 + .03 * i) * k, t, 5 + i) for i, q_ in enumerate((-1.1, 1.4))]; c.new_path(); c.arc(hx, hy, Rh * .88, math.pi * .93, math.pi * 1.2); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(r * .15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore(); c.new_path(); c.arc(hx, hy, Rh, 0, 7); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    rr(c, x - 1.55 * r, y + 1.86 * r, 3.1 * r, 15 * r, .45 * r); fill_stroke(c, q38(SUN, lit), lw, ink); rr(c, x - 1.25 * r, y + 2.12 * r, 2.5 * r, .42 * r, .2 * r); fillc(c, mix(q38(SUN, lit), (1, 1, 1), .3)); rr(c, x - 1.0 * r, y + 3.1 * r, 2.0 * r, 1.3 * r, .18 * r); fill_stroke(c, mix(q38(SUN, lit), INK, .12), lw * .7, ink); bow(c, x + 1.32 * r, y + 2.05 * r, r * .95, t, .3, P['k'], ink)

# ---------------- a hand with fingers ----------------
def hand38(c, x, y, s, kind='ok', rot=0.0, col=EMBER, lit='day', flip=1, k=1.0, cuff=TEAL):
    """A glove from near. x, y: the middle of its palm; the arm comes from below. kind: ok, flat, grip. k: how far the fingers are there."""
    ink = mink(L38[lit]['ink']); q = q38(col, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .07; line(c, [(0, .60), (.02, 9)], .92, ink); line(c, [(0, .60), (.02, 9)], .76, rgb(L38[lit]['suit'])); c.new_path(); c.rectangle(-.375, 1.25, .76, .28); fillc(c, q38(cuff, lit)); c.new_path(); rr(c, -.46, .38, .92, .24, .10); fill_stroke(c, q38('9DA9CC', lit), lw, ink)
    if kind == 'ok': F = [[(.02, -.10), (.20, -.62 - .22 * k)], [(.16, -.06), (.46, -.52 - .20 * k)], [(.28, .04), (.70, -.32 - .16 * k)]]
    elif kind == 'flat': F = [[(-.26, -.1), (-.40, -.80)], [(-.08, -.16), (-.12, -.95)], [(.12, -.16), (.16, -.92)], [(.28, -.08), (.42, -.72)]]
    else: F = []
    for wd, cl in ((.30, ink), (.18, q)): [line(c, f, wd, cl) for f in F]
    rr(c, -.36, -.26, .74, .72, .26); fill_stroke(c, q, lw, ink)
    if kind == 'ok':
        a = lerp(.6, 0, k); S = [(-.24 + .27 * math.cos(p), -.36 + .27 * math.sin(p)) for p in [lerp(.35, 2 * math.pi + .35 - a * 2.4, i / 26) for i in range(27)]]
        for wd, cl in ((.30, ink), (.17, q)): line(c, S, wd, cl)
        oval(c, -.10, .04, .20, .17); fillc(c, q)
    elif kind == 'flat':
        for wd, cl in ((.30, ink), (.18, q)): line(c, [(-.30, .12), (-.66, -.20)], wd, cl)
    else:
        for i in range(4): rr(c, -.37 + .185 * i, -.40, .19, .46, .09); fill_stroke(c, q, lw * .8, ink)
    c.restore()

# ---------------- the reel, the dog, the way home ----------------
def reel38(c, x, y, s, t, ang, lit='day', out=(1, 0), to=None):
    """The safety line's reel: it winds itself up. to: where the line goes."""
    ink = mink(L38[lit]['ink']); lw = s * .07
    if to: a = math.atan2(to[1] - y, to[0] - x); cable38(c, [(x + s * .60 * math.sin(a), y - s * .60 * math.cos(a)), to], lit, s * .055)
    rr(c, x - s * 1.02, y - s * 1.02, s * 2.04, s * 2.04, s * .55); fill_stroke(c, rgb(L38[lit]['suit']), lw, ink); c.new_path(); c.arc(x, y, s * .80, 0, 7); fill_stroke(c, q38('3A4680', lit), lw * .8, ink)
    for i in range(5): c.new_path(); c.arc(x, y, s * (.70 - .075 * i), 0, 7); c.set_source_rgb(*q38('DCE4F6', lit)); c.set_line_width(s * .052); c.stroke_preserve(); c.set_source_rgba(*ink, .5); c.set_line_width(s * .012); c.stroke()
    c.new_path(); c.arc(x, y, s * .34, 0, 7); fill_stroke(c, q38(EMBER, lit), lw * .8, ink); c.save(); c.translate(x, y); c.rotate(ang); [(c.save(), c.rotate(i * 2 * math.pi / 3), rr(c, -s * .045, -s * .27, s * .09, s * .20, s * .04), fillc(c, ink), c.restore()) for i in range(3)]; c.restore(); [(oval(c, x + s * .84 * a, y + s * .84 * b, s * .06, s * .06), fill_stroke(c, q38('9DA9CC', lit), lw * .4, ink)) for a in (-1, 1) for b in (-1, 1)]
DOG38 = dict(nose=(-1.02, -.60), top=(-.72, -.86), ear=(-.50, -1.06), neck=(-.50, -.58), chest=(-.44, -.30), back=(.10, -.52), rump=(.52, -.50), tail=(.90, -.88), f1=(-.60, .12), f2=(-.18, .14), h1=(.34, .14), h2=(.78, .10), hip=(.50, -.24))
def stardog38(c, t, x, y, s, k=1.0, run=1.0):
    """The Little Dog, on a leash. Gives back where his collar is."""
    P = dict(DOG38); w = math.sin(t * 13) * run; b = .035 * math.sin(t * 26) * run; mv = lambda q, dx, dy: (P[q][0] + dx, P[q][1] + dy); P['f1'] = mv('f1', .20 * w, -.10 * max(0, w)); P['f2'] = mv('f2', -.20 * w, -.10 * max(0, -w)); P['h1'] = mv('h1', .20 * w, -.10 * max(0, w)); P['h2'] = mv('h2', -.20 * w, -.10 * max(0, -w)); P['tail'] = mv('tail', .06 * math.sin(t * 21), .10 * math.sin(t * 21)); at = lambda q: (x + s * P[q][0], y + s * (P[q][1] + b)); LN = (('nose', 'top'), ('top', 'ear'), ('ear', 'neck'), ('nose', 'neck'), ('neck', 'chest'), ('neck', 'back'), ('back', 'rump'), ('rump', 'tail'), ('chest', 'f1'), ('chest', 'f2'), ('rump', 'hip'), ('chest', 'hip'), ('hip', 'h1'), ('hip', 'h2'))
    for i, (a, b_) in enumerate(LN):
        q = clamp(k * 1.6 - i * .045)
        if q > .01: A, B = at(a), at(b_); line(c, [A, (lerp(A[0], B[0], q), lerp(A[1], B[1], q))], s * .030, rgb('9FC4FF'), .85)
    for i, n in enumerate(P): q = clamp(k * 2.2 - i * .06); r_ = s * (.052 if n in ('nose', 'top', 'rump', 'neck') else .036); (glow(c, *at(n), r_ * 6, rgb('BFD6FF'), .8 * q), oval(c, *at(n), r_ * q, r_ * q), fillc(c, (1, 1, .96))) if q > .02 else None
    return at('neck')
def grid38(c, t):
    c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '0E2468'), (.6, '173A8C'), (1, '0F2A70'))); c.fill(); [line(c, [(x, -300), (x, H + 300)], 3, rgb('8FB4FF'), .13) for x in range(-280, W + 300, 90)]; [line(c, [(-300, y), (W + 300, y)], 3, rgb('8FB4FF'), .13) for y in range(-280, H + 300, 90)]
def way38(c, P_, k, col, t=0.0, w=15):
    """A dotted way that draws itself. Gives back its end."""
    L_ = [0]; [L_.append(L_[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(P_, P_[1:])]; D = L_[-1] * clamp(k); at = lambda d: next(((lerp(a[0], b[0], (d - u) / max(1e-6, v - u)), lerp(a[1], b[1], (d - u) / max(1e-6, v - u))) for a, b, u, v in zip(P_, P_[1:], L_, L_[1:]) if d <= v + 1e-6), P_[-1]); [((oval(c, *at(d), w * .5 + 3, w * .5 + 3), fillc(c, INK)), (oval(c, *at(d), w * .5, w * .5), fillc(c, col))) for d in np.arange(0, D + .1, w * 2.1)]; return at(D)
def face38(c, x, y, r, t=0, pal=None, stripe=TEAL, **face):
    """A helmet with somebody in it, for maps."""
    face.setdefault('halo', False); c.new_path(); c.arc(x, y, r * 1.62, 0, 7); fill_stroke(c, rgb('F5F7FD'), r * .16); c.new_path(); c.arc(x, y, r * 1.40, 0, 7); fill_stroke(c, rgb('24387E'), r * .10); c.save(); c.new_path(); c.arc(x, y, r * 1.38, 0, 7); c.clip(); (partner38(c, x, y + r * .15, r * .9) if pal else head(c, x - .05 * r, y + r * .22, r * .86, **face)); c.restore()

# ---------------- mission control ----------------
def pouch38(c, x, y, s, rot=0.0, q=None, k=1.0):
    """The drink bag from his suit."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .05; line(c, [(.10, -.60), (.10, -.98), (.42, -1.16)], .17, INK); line(c, [(.10, -.60), (.10, -.98), (.42, -1.16)], .085, rgb('F2788A')); path(c, ('M', -.46, -.60), ('C', -.20, -.66, .20, -.66, .46, -.60), ('C', .60, -.2, .64, .5, .52, .84), ('C', .2, .92, -.2, .92, -.52, .84), ('C', -.64, .5, -.60, -.2, -.46, -.60), 'Z'); fill_stroke(c, rgb('D3DCF0'), lw); path(c, ('M', -.40, .02), ('C', -.2, -.06, .1, .10, .44, .0), ('C', .56, .3, .54, .6, .46, .76), ('C', .2, .82, -.2, .82, -.46, .76), ('C', -.54, .5, -.52, .2, -.40, .02), 'Z'); fillc(c, WATER, .9); rr(c, -.36, .10, .72, .38, .06); fill_stroke(c, PAPER, lw * .7); text(c, 'DRINK', 0, .38, .22, INK); path(c, ('M', -.36, -.45), ('C', -.44, -.2, -.46, 0, -.46, .2)); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(.06); c.stroke(); c.restore()
def control38(c, t, screen=None, seed=0):
    """Houston from the last row. screen(c): on the wall, 0,0 is its middle, 800 x 480."""
    c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, 0, H, ((0, '0A1236'), (.45, '16225C'), (1, '0A0F30'))); c.fill(); rr(c, 100, 400, 880, 500, 26); fill_stroke(c, rgb('0A1238'), 16); c.save(); rr(c, 116, 416, 848, 468, 16); c.clip(); lgrad(c, 0, 410, 0, 890, ((0, '1D4AA8'), (1, '0E2A74'))); c.paint(); c.translate(540, 650); (screen(c) if screen else None); c.restore(); rr(c, 116, 416, 848, 468, 16); c.set_source_rgba(.6, .8, 1, .5); c.set_line_width(5); c.stroke(); glow(c, 540, 700, 760, rgb('4C8CFF'), .22)
    for i, x in enumerate((150, 930)): rr(c, x - 90, 930, 180, 90, 10); fill_stroke(c, rgb('0F2A74'), 9); [line(c, [(x - 70 + 20 * j, 990), (x - 60 + 20 * j, 990 - 30 * abs(math.sin(j * 1.7 + t * 2 + i)))], 8, rgb('8DFCEB'), .9) for j in range(7)]
    for i, (x, sd, sh) in enumerate(((196, 1, '3E8FC4'), (884, 5, 'F2B63C'), (540, 9, 'F4EFE6'))):
        y = 1130 + (0 if i < 2 else 50); r = 96 if i < 2 else 112; path(c, ('M', x - r * 1.9, y + r * 9), ('C', x - r * 1.9, y + r * 1.9, x - r * 1.2, y + r * 1.15, x, y + r * 1.05), ('C', x + r * 1.2, y + r * 1.15, x + r * 1.9, y + r * 1.9, x + r * 1.9, y + r * 9), 'Z'); fill_stroke(c, mt(sh, .72), r * .12); face26(c, x, y, r, sd, lit=.74, back=True); c.new_path(); c.arc(x, y - r * .05, r * 1.10, math.pi * 1.02, math.pi * 1.98); c.set_source_rgb(*INK); c.set_line_width(r * .26); c.stroke_preserve(); c.set_source_rgb(*rgb('9DA9CC')); c.set_line_width(r * .12); c.stroke(); [(oval(c, x + k * r * 1.05, y + r * .10, r * .20, r * .32), fill_stroke(c, rgb('3A4680'), r * .10)) for k in (-1, 1)]

# ---------------- the airlock ----------------
def hatch38(c, x, y, s, t, lit='night', flap=1.0, warm=1.0):
    """The way in: a round door in the hull, a lamp behind it, and a white flap that is held up (flap 1)."""
    ink = mink(L38[lit]['ink']); lw = s * .07; glow(c, x, y, s * 2.3, SUN, .42 * warm); c.new_path(); c.arc(x, y, s * 1.16, 0, 7); fill_stroke(c, q38('C9D2E6', lit), lw, ink); [(oval(c, x + s * 1.06 * math.cos(q), y + s * 1.06 * math.sin(q), s * .035, s * .035), fillc(c, ink)) for q in [i * math.pi / 8 for i in range(16)]]; c.new_path(); c.arc(x, y, s * .95, 0, 7); g = cairo.RadialGradient(x, y - s * .1, s * .1, x, y, s); [g.add_color_stop_rgb(p, *mix(rgb('1A2050'), rgb(q), warm)) for p, q in ((0, 'FFF3C8'), (.5, 'FFC45E'), (1, 'B0602E'))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke(); c.save(); c.new_path(); c.arc(x, y, s * .92, 0, 7); c.clip(); [line(c, [(x + k * s * .58, y - s), (x + k * s * .42, y + s)], s * .10, mix(ink, rgb('8A4A2A'), .5)) for k in (-1, 1)]; c.restore()
    f = ease(flap); w = .05 * math.sin(t * 2.2); top = y - s * 1.06; P_ = [('M', x - s * .86, top), ('C', x - s * .4, top - s * .10, x + s * .4, top - s * .10, x + s * .86, top)]; yb = lerp(y + s * .95, y - s * 1.98, f); d_ = lerp(0, s * .34, f)
    path(c, *P_, ('C', x + s * (.98 + w), lerp(top, yb, .35), x + s * (.80 - w) + d_, lerp(top, yb, .7), x + s * .84 + d_, yb + s * .06), ('C', x + s * .5 + d_, yb - s * (.12 + w), x + s * .1 + d_, yb + s * .16, x - s * .30 + d_, yb), ('C', x - s * .5 + d_, yb - s * .06, x - s * .7 + d_, yb + s * .08, x - s * .78 + d_, yb - s * .02), ('C', x - s * (.72 + w) + d_ * .6, lerp(top, yb, .7), x - s * (.96 - w), lerp(top, yb, .35), x - s * .86, top), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb(L38[lit]['suit']), (1, 1, 1), .30), lw, ink)
    for i in range(1, 5): v = i / 5; yy = lerp(top, yb, v); [(oval(c, x + s * k * .36 + d_ * v, yy + s * .03 * math.sin(k * 2 + i), s * .035, s * .035), fillc(c, q38('8794BE', lit), .8)) for k in (-1.7, -.6, .5, 1.6)]
def lock38(c, t, air=0.0):
    """Inside the airlock."""
    c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, W, 0, ((0, '3E4A82'), (.25, 'A9B6DA'), (.55, 'D3DCF0'), (.85, '8C9AC8'), (1, '3A4478'))); c.fill()
    for i in range(9): y = 330 + 190 * i; c.save(); c.translate(540, y); c.scale(1, .16); c.new_path(); c.arc(0, 0, 760, 0, math.pi); c.restore(); c.set_source_rgba(*rgb('5A6798'), .55); c.set_line_width(9); c.stroke()
    for x, y, w, h, col in ((96, 470, 150, 230, 'E9EDF7'), (846, 520, 170, 190, 'F2B93C'), (70, 830, 160, 250, '9FD0E8'), (880, 850, 150, 230, 'E9EDF7')): rr(c, x, y, w, h, 26); fill_stroke(c, mt(col, .9), 11); line(c, [(x + 10, y + h * .3), (x + w - 10, y + h * .3)], 8, INK, .5)
    [rail38(c, x, 1190, 210, 'day') for x in (60, 800)]; wash(c, (.03, .05, .2), .25 * (1 - air))
def gauge38(c, x, y, k, t=0.0, w=640):
    """How much air there is: 0 nothing, 1 enough to take the helmet off."""
    rr(c, x - w / 2 - 20, y - 62, w + 40, 124, 40); c.set_source_rgba(*INK, .88); c.fill(); text(c, 'AIR', x - w / 2 + 14, y + 26, 72, rgb('8DFCEB'), align='l'); x0, x1 = x - w / 2 + 170, x + w / 2 - 14; rr(c, x0, y - 24, x1 - x0, 48, 24); c.set_source_rgba(1, 1, 1, .18); c.fill(); ww = max(48, (x1 - x0) * clamp(k)); rr(c, x0, y - 24, ww, 48, 24); lgrad(c, x0, 0, x1, 0, ((0, 'FF6438'), (.5, 'FFC23D'), (1, '5BE08A'))); c.fill()

# ---------------- inside ----------------
def cabin38(c, t, warm=0.0):
    """Inside the station: a tunnel with things on every side, because nothing is up."""
    c.rectangle(-200, -200, W + 400, H + 400); c.set_source_rgb(*mix(rgb('C6D2EC'), rgb('FFE4C4'), warm)); c.fill(); X, Y, a, b = 540, 760, 230, 300; ink = INK
    for P_, col in (([(-200, -200), (1280, -200), (X + a, Y - b), (X - a, Y - b)], 'DDE6F7'), ([(-200, 2120), (1280, 2120), (X + a, Y + b), (X - a, Y + b)], '9FB0D6'), ([(-200, -200), (X - a, Y - b), (X - a, Y + b), (-200, 2120)], 'B9C7E6'), ([(1280, -200), (X + a, Y - b), (X + a, Y + b), (1280, 2120)], 'AEBDE0')): poly(c, P_); fillc(c, mix(rgb(col), rgb('FFD9B0'), warm * .6)); poly(c, P_); c.set_source_rgba(*INK, .8); c.set_line_width(9); c.stroke()
    rr(c, X - a, Y - b, 2 * a, 2 * b, 40); fill_stroke(c, rgb('3A4A8C'), 12); c.new_path(); c.arc(X, Y, 150, 0, 7); fill_stroke(c, rgb('24346E'), 10)
    for k in (-1, 1):
        for i in range(3):
            u, v = .16 + .28 * i, .38 + .28 * i; xa, xb = lerp(540 + k * 740, X + k * a, u), lerp(540 + k * 740, X + k * a, v)
            for j in range(3): p0, p1 = -.86 + .6 * j, -.36 + .6 * j; ya0, ya1 = lerp(960, Y, u) + p0 * lerp(1160, b, u), lerp(960, Y, u) + p1 * lerp(1160, b, u); yb0, yb1 = lerp(960, Y, v) + p0 * lerp(1160, b, v), lerp(960, Y, v) + p1 * lerp(1160, b, v); poly(c, [(xa, ya0), (xb, yb0), (xb, yb1), (xa, ya1)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(('E9EDF7', 'F2B93C', 'F4F6FC', '9FD0E8', 'E9EDF7', 'E58AA8', 'DDE4F2')[(i * 3 + j * 2 + (k > 0)) % 7]), 8)
def cup38(c, x, y, s, n, k, t, fish=False):
    """One cup, 8 ounces, and its water, which does not care about the cup."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(max(.02, k), max(.02, k)); lw = s * .07; c.new_path(); c.arc(s * .66, -s * .02, s * .26, -math.pi * .5, math.pi * .5); c.set_source_rgb(*INK); c.set_line_width(s * .24); c.stroke(); c.new_path(); c.arc(s * .66, -s * .02, s * .26, -math.pi * .5, math.pi * .5); c.set_source_rgb(*rgb('E6F0FF')); c.set_line_width(s * .11); c.stroke(); path(c, ('M', -s * .66, -s * .62), ('L', -s * .52, s * .60), ('C', -s * .5, s * .70, s * .5, s * .70, s * .52, s * .60), ('L', s * .66, -s * .62)); c.set_source_rgba(.88, .95, 1, .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); [line(c, [(-s * .5, s * (.42 - .24 * i)), (-s * .28, s * (.42 - .24 * i))], s * .05, rgb('E8475F')) for i in range(4)]; blob38(c, 0, -s * .44 + s * .06 * math.sin(t * 2 + n), s * .54, t, n, wob=.07); c.new_path(); c.arc(-s * .56, s * .60, s * .30, 0, 7); fill_stroke(c, EMBER, lw); text(c, str(n), -s * .56, s * .75, s * .42, PAPER); c.restore()
def port38(c, t, k, mode='dawn', x=540, y=800, R=390, sun=0.0, yl=880):
    """A round window with the edge of the Earth in it. k: how far the sun is up."""
    c.save(); c.new_path(); c.arc(x, y, R, 0, 7); c.clip(); stars38(c); limb38(c, t, yl, mode, x, sun=sun if k > .02 else None, z=.7); (sun_(c, x, yl - 60 * k, 40, t, k) if k > .02 else None); (rays(c, x, yl - 60 * k, t, .10 * k, 16, SUN_L, 900) if k > .02 else None); c.restore(); c.new_path(); c.arc(x, y, R + 26, 0, 7); c.set_source_rgb(*INK); c.set_line_width(76); c.stroke_preserve(); c.set_source_rgb(*rgb('C9D2E6')); c.set_line_width(54); c.stroke(); [(oval(c, x + (R + 26) * math.cos(q), y + (R + 26) * math.sin(q), 10, 10), fillc(c, '5A6798')) for q in [i * math.pi / 8 + .1 for i in range(16)]]
def towel38(c, x, y, r, t=0.0, col='FFD24A'):
    """Around his neck."""
    q = rgb(col); lw = r * .10; c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, L_ in ((-1, 3.0), (1, 3.35)):
        path(c, ('M', x + k * r * .44, y + r * 1.20), ('C', x + k * r * .92, y + r * 1.16, x + k * r * 1.02, y + r * 1.5, x + k * r * .98, y + r * 1.9), ('C', x + k * r * .92, y + r * 2.3, x + k * r * .96, y + r * 2.7, x + k * r * .94, y + r * L_), ('L', x + k * r * .44, y + r * L_), ('C', x + k * r * .44, y + r * 2.6, x + k * r * .40, y + r * 2.2, x + k * r * .30, y + r * 1.72), 'Z'); fill_stroke(c, q, lw)
        for i in (0, 1): line(c, [(x + k * r * .50, y + r * (L_ - .34 - .18 * i)), (x + k * r * .89, y + r * (L_ - .34 - .18 * i))], r * .08, (1, 1, 1))
        [line(c, [(x + k * r * (.50 + .10 * i), y + r * (L_ + .04)), (x + k * r * (.50 + .10 * i), y + r * (L_ + .15))], r * .05, INK) for i in range(5)]
    path(c, ('M', x - r * .78, y + r * 1.16), ('C', x - r * .4, y + r * 1.40, x + r * .4, y + r * 1.40, x + r * .78, y + r * 1.16), ('C', x + r * .84, y + r * 1.5, x + r * .6, y + r * 1.78, x, y + r * 1.80), ('C', x - r * .6, y + r * 1.78, x - r * .84, y + r * 1.5, x - r * .78, y + r * 1.16), 'Z'); fill_stroke(c, mix(q, (1, 1, 1), .18), lw)
def blurred38(c, fn, k=6, sg=5.0):
    """What one sees with water over the eyes. fn(c) draws the sharp picture; it is drawn small, blurred and stretched."""
    w, h = int(W / k) + 8, int(H / k) + 8; s, q = surface(w, h); q.scale(1 / k, 1 / k); q.translate(4 * k, 4 * k); fn(q); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4); a[:, :w] = cv2.GaussianBlur(a[:, :w].copy(), (0, 0), max(.3, sg)); s.mark_dirty(); c.save(); c.translate(-4 * k, -4 * k); c.scale(k, k); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()

# ---------------- small things ----------------
def say38(c, x, y, words, k, size=88, tail=(-60, 150), col=PAPER, tcol=INK, rot=0.0):
    """What somebody says, in a bubble. x, y: its middle; tail: where it points, from there."""
    if k <= .02: return
    w = max(tw(q, size) for q in words) + size * .95; h = size * (1.02 * len(words) + .62); c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(.02, k), max(.02, k)); a = math.atan2(tail[1], tail[0]); nx, ny = -math.sin(a) * size * .30, math.cos(a) * size * .30
    for m in (0, 1):
        for sh in (lambda: rr(c, -w / 2, -h / 2, w, h, min(h / 2, size * .7)), lambda: poly(c, [(nx, ny), tail, (-nx, -ny)])):
            c.new_path(); sh(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*(INK if m == 0 else col)); c.set_line_width(size * .24); c.stroke_preserve() if m == 0 else None; c.fill()
    [text(c, q, 0, (i - (len(words) - 1) / 2) * size * 1.02 + size * .35, size, tcol) for i, q in enumerate(words)]; c.restore()
def fish38(c, x, y, s, t, k=1, mood='calm', rot=0.0):
    """A goldfish. On Earth he knows where the bottom is."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s); lw = .07; w = .18 * math.sin(t * 11); path(c, ('M', -.55, 0), ('C', -.8, -.1 + w, -1.0, -.46 + w, -1.16, -.42 + w), ('C', -1.06, -.1 + w, -1.06, .1 + w, -1.16, .42 + w), ('C', -1.0, .46 + w, -.8, .1 + w, -.55, 0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('FF7A3C'), lw); path(c, ('M', -.1, -.40), ('C', .0, -.78, .3, -.70, .34, -.32), 'Z'); fill_stroke(c, rgb('FF7A3C'), lw); oval(c, 0, 0, .66, .44); fill_stroke(c, rgb('FFA03C'), lw); oval(c, -.05, .12, .34, .20); fillc(c, 'FFD27A', .9); e = .17 if mood == 'shock' else .125; oval(c, .36, -.10, e, e); fill_stroke(c, (1, 1, 1), .05); oval(c, .39, -.08, .065, .07); fillc(c, INK); (oval(c, .60, .12, .07, .10), fill_stroke(c, rgb('5A1C2C'), .04)) if mood == 'shock' else line(c, [(.50, .16), (.62, .10)], .05, INK); c.restore()
def sign38(c, x, y, s, a, word='DOWN', al=1.0):
    """An arrow that ought to know."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.push_group(); poly(c, [(-1.15, -.36), (.62, -.36), (.62, -.66), (1.25, 0), (.62, .66), (.62, .36), (-1.15, .36)]); fill_stroke(c, SUN, .13); c.save(); (c.rotate(math.pi) if math.cos(a) < 0 else None); text(c, word, .16 if math.cos(a) < 0 else -.16, .17, .50, INK); c.restore(); oval(c, -.98, 0, .06, .06); fillc(c, INK); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(al); c.restore()
def wrench38(c, x, y, s, rot, lit='day'):
    ink = mink(L38[lit]['ink']); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, .15), (0, .95)], .30, ink); line(c, [(0, .15), (0, .95)], .17, q38('C9D2E6', lit)); c.new_path(); c.arc(0, -.05, .30, -math.pi * .28, math.pi * 1.28); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*ink); c.set_line_width(.30); c.stroke_preserve(); c.set_source_rgb(*q38('C9D2E6', lit)); c.set_line_width(.17); c.stroke(); c.restore()
def meadow38(c, t):
    """Down there."""
    c.rectangle(-200, -200, W + 400, H + 400); lgrad(c, 0, 0, 0, 1200, ((0, '4FA8EC'), (.7, 'BFE6FB'), (1, 'EAF8FF'))); c.fill(); sun_(c, 880, 470, 56, t, .8)
    for x, y, z in ((180, 560, 1.0), (790, 690, .8), (420, 440, .6)): [(oval(c, x + z * dx + 8 * math.sin(t * .4 + x), y + z * dy, z * a, z * b), fillc(c, (1, 1, 1), .92)) for dx, dy, a, b in ((0, 0, 120, 44), (-60, -26, 62, 50), (34, -40, 74, 62), (90, -10, 60, 40))]
    for y, amp, col in ((1010, 60, '8CCB7E'), (1130, 40, '62B26E'), (1290, 26, '419A5E')): c.new_path(); c.move_to(-200, 2200); [c.line_to(x, y - amp * math.sin(x / 210 + y)) for x in range(-200, W + 240, 40)]; c.line_to(W + 200, 2200); c.close_path(); fillc(c, col)
    for x, y in ((90, 1040), (965, 1020), (1010, 1050)): rr(c, x - 9, y, 18, 60, 5); fillc(c, '7A4E36'); oval(c, x, y - 34, 50, 62); fillc(c, '3E8F58')
def log38(c, x, y, s, rot, t, k):
    """One page of the flight log. k: seconds since the stamp fell."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -1.0, -1.18, 2.0, 2.36, .06); c.save(); c.translate(.05, .07); rr(c, -1.0, -1.18, 2.0, 2.36, .06); fillc(c, (0, 0, .05), .35); c.restore(); rr(c, -1.0, -1.18, 2.0, 2.36, .06); fill_stroke(c, PAPER, .055); rr(c, -.86, -1.02, 1.72, .36, .05); fillc(c, '24387E'); text(c, 'SPACEWALK 23', 0, -.77, .235, PAPER); text(c, 'July 16, 2013', -.80, -.42, .20, INK, 'Special Elite', align='l'); text(c, 'Start: 11:57 AM', -.80, -.14, .17, INK, 'Special Elite', align='l'); text(c, 'Back:  early', -.80, .10, .17, INK, 'Special Elite', align='l'); [line(c, [(-.80, .30 + .16 * i), (.80 - .3 * (i % 2), .30 + .16 * i)], .018, INK, .35) for i in range(5)]; line(c, [(.62, -1.30), (.62, -1.04), (.74, -1.04), (.74, -1.24), (.68, -1.24), (.68, -1.10)], .03, rgb('8794BE')); c.restore()
    if k > 0: stamp26(c, x + s * .08, y + s * .42, k, s / 330, 'TRUE STORY')
