"""Set pieces for Night 36: a sea cave at night and at sunrise, seen toward its mouth (`cave36`), toward its back wall with three ledges (`wall36`), cut open together with the beach (`cut36`) and from the sea (`cliff36`); a piece of ocean that glows where it moves and is not flat (`sea36`: it has a hill in it, at any place and as high as one likes),
the same piece of ocean on its way along a beach (`pup36`), the ocean's nose (`nose36`), three harbor seals with an opinion (`seal36` in the water, `lying36` on dry land), what grows on the rock and where it stops (`growth36`), a tide curve one can slide down (`curve36`), Earth with an ocean that runs after the moon (`earth36`), four times the same wave in four ages (`age36`), a wet line on a wall with a point in it (`mark36`), a house forty miles from the ocean (`house36`) and its bedroom (`bedroom36`)."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, splash, drops, bubble_
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_sea import pill
from assets_tide import fd, print29, boot29, him29, walk29, away29, foot29
from assets_poles import folk26, hathat26
from runstory import bow, heropack, carrier, RIB

TOD36 = {
 'night': dict(sky=('03061E', '0B1546', '21408C'), sea=('4C86C8', '1C3F7C', '0C1E4C'), rock=('6A63B4', '463F8C', '2A2563', '16133C', '0B0A24'), sand=('7C96D6', '46599E', '222F68', '101A44'), grass='1C2F66', star=1.0, lit=.80),
 'dawn':  dict(sky=('6A80DA', 'E59ABC', 'FFC48F', 'FFF3CC'), sea=('FFE2B0', 'E3A6BC', '8E86C4'), rock=('E2AEB4', 'B282A4', '7E5E90', '54447A', '3C3264'), sand=('FFEBC8', 'F7C8AC', 'CE9CB4', '9A7CA8'), grass='8FA67E', star=0.0, lit=1.0),
}
AQ = dict(edge=rgb('C6FFF6'), top=rgb('58E2DC'), mid=rgb('1C93B0'), low=rgb('0C4A86'), deep=rgb('071C4C'))
_c36 = {}
def once36(key, w, h, fn, alpha=False):
    if key not in _c36: s, c = surface(w, h, alpha); fn(c); _c36[key] = s
    return _c36[key]
def put36(c, s, x, y, a=1.0): c.save(); c.set_source_surface(s, x, y); c.get_source().set_extend(cairo.EXTEND_PAD); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()

# ---------------- sky ----------------
def sky36(c, P, w, y1, seed=36, y0=0, n=190):
    m = len(P['sky']); c.rectangle(0, y0, w, y1 - y0 + 2); lgrad(c, 0, y0, 0, y1, [(i / (m - 1), q) for i, q in enumerate(P['sky'])]); c.fill(); R = random.Random(seed)
    if P['star'] > .02:
        c.save(); c.translate(w * .5, (y0 + y1) * .42); c.rotate(-.62); soft(c, 0, 0, w * .85, 120, rgb('8FA6F2'), .20); soft(c, 60, 10, w * .6, 54, rgb('C9D4FF'), .16); c.restore()
        for i in range(n): x, y, r = R.uniform(0, w), y0 + 14 + (y1 - y0 - 40) * R.random() ** 1.15, 1.1 + 2.7 * R.random() ** 3; c.new_path(); c.arc(x, y, r, 0, 7); fillc(c, (1, 1, .97), R.uniform(.30, 1)); (glow(c, x, y, r * 6, rgb('BFD0FF'), .35) if r > 2.8 else None)

# ---------------- the ocean that is not flat ----------------
def hill36(x, hx, hh, hw): return hh * math.exp(-(abs(x - hx) / max(1, hw)) ** 1.45)
def surf36(x, t, y0, hx=540, hh=0.0, hw=300, amp=9, sp=1.0): return y0 - hill36(x, hx, hh, hw) + amp * (math.sin(x * .0105 - t * 1.9 * sp) * .6 + math.sin(x * .023 + t * 2.6 * sp + 1) * .32 + math.sin(x * .051 - t * 3.7 * sp + 2) * .12)
def sea36(c, t, y0, hx=540, hh=0.0, hw=300, amp=9, x0=-320, x1=W + 320, y1=H + 420, glow_=1.0, a=1.0, sp=1.0, seed=3, n=44, cont=7, light=None, day=0.0, edge=1.0):
    """The water from y0 down, with a hill in it: its top at hx, hh high, hw wide. Lines and sparks inside it run up the hill. light: where his head is (it shines into the water)."""
    X = [x0 + (x1 - x0) * i / 90 for i in range(91)]; Y = [surf36(x, t, y0, hx, hh, hw, amp, sp) for x in X]; q = lambda k: mix(AQ[k], dict(edge=rgb('FFFDF0'), top=rgb('FFD9B8'), mid=rgb('9FB4DC'), low=rgb('6E86C6'), deep=rgb('4E5FA8'))[k], day)
    def body(): c.new_path(); c.move_to(X[0], Y[0]); [c.line_to(*p) for p in zip(X[1:], Y[1:])]; c.line_to(x1, y1); c.line_to(x0, y1); c.close_path()
    body(); ty = y0 - hh; lgrad(c, 0, ty, 0, max(y0 + 620, ty + 700), ((0, q('top'), a), (.13, q('mid'), a), (.45, q('low'), a), (1, q('deep'), a))); c.fill(); c.save(); body(); c.clip()
    if hh > 4 or light: lx, ly = light or (hx, ty + 30); glow(c, lx, ly, 330 + hh * .7, rgb('A6FFF2'), .42 * glow_ * (1 - .6 * day))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(1, cont + 1):      # lines that follow the hill and run up to its top
        off = 30 * j + 5 * j * j; k = 1 - (j - 1) / (cont + 1)
        for sd in (-1, 1):
            c.new_path(); pts = [(hx + sd * (30 + i * 34), 0) for i in range(24)]; pts = [(x, surf36(x, t, y0, hx, hh * (1 - .07 * j), hw * (1 + .06 * j), amp * k, sp) + off) for x, _ in pts]; c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
            c.set_dash([90 + 24 * j, 70 + 14 * j], (t * 130 * sp + 57 * j)); c.set_source_rgba(*q('edge'), .30 * k * k * a); c.set_line_width(7 - .5 * j); c.stroke()
    c.set_dash([]); R = random.Random(seed)
    for i in range(n):      # sparks: they go where the hill is
        sd = 1 if i % 2 else -1; v = (t * R.uniform(.06, .15) * sp + R.random()) % 1; x = hx + sd * (1 - v) ** 1.2 * 760; dp = 16 + 330 * R.random() ** 1.8; y = surf36(x, t, y0, hx, hh * (1 - dp / 900), hw * (1 + dp / 700), amp, sp) + dp; r = R.uniform(2.2, 5.6); al = (.35 + .65 * max(0, math.sin(t * R.uniform(2, 5) + i))) * min(1, v * 6, (1 - v) * 9) * a * (1 - .5 * day); glow(c, x, y, r * 4, q('top'), .55 * al); c.new_path(); c.arc(x, y, r, 0, 7); fillc(c, q('edge'), al)
    c.restore(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, al in ((46, .10), (26, .18), (11, .95)) if edge > .01 else (): poly(c, list(zip(X, Y)), False); c.set_line_width(w); c.set_source_rgba(*(q('edge') if w < 20 else q('top')), al * a * edge); c.stroke()
    return lambda x: surf36(x, t, y0, hx, hh, hw, amp, sp)
def spray36(c, x, y, k, s=1.0, seed=5, n=26, up=1.0, col=None):
    """A wave that breaks: a white body with fingers, thrown up and falling back. k: seconds since."""
    if not 0 < k < 1.4: return
    R = random.Random(seed); e = math.sin(math.pi * min(1, (k / 1.05) ** .62)) if k < 1.05 else 0; hi = 360 * s * up * e; w = s * (150 + 210 * out_cubic(k / .8)); m = 9
    for q, wf, a, cc in ((1.0, 1.0, .45, AQ['top']), (.84, .92, .70, AQ['edge']), (.60, .78, .95, (1, 1, 1))):
        if e <= .02: break
        P_ = [(x - w * wf * 1.05, y + 300), (x - w * wf, y + 30)]
        for i in range(m):
            v = -1 + 2 * (i + .5) / m; lean_ = v * 46 * s * e; h_ = hi * q * (1 - .72 * abs(v) ** 1.7) * R.uniform(.70, 1.12); X = x + v * w * wf * (1 + .16 * e); g = w * wf / m * .62; P_ += [(X - g * 1.25, y - h_ * .50), (X - g * .55 + lean_, y - h_ * .92), (X + lean_ * 1.15, y - h_), (X + g * .55 + lean_, y - h_ * .92), (X + g * 1.25, y - h_ * .50)]
        P_ += [(x + w * wf, y + 30), (x + w * wf * 1.05, y + 300)]; poly(c, smooth36(P_, 4)); fillc(c, col or cc, a * min(1, (1.05 - k) * 4))
    for i in range(n): an = -math.pi / 2 + R.uniform(-.95, .95); v = R.uniform(320, 820) * s * up; px, py = x + math.cos(an) * v * k * 1.05, y + math.sin(an) * v * k * 1.2 + 800 * s * k * k; r = R.uniform(5, 17) * s ** .5; (oval(c, px, py, r, r * 1.25), fillc(c, col or AQ['edge'], .95 * (1 - k / 1.4) ** .5)) if py < y + 30 else None

# ---------------- rock ----------------
def crag36(c, pts, col, R, rough=12, ink=None, lw=0):
    """A rock outline: straight pieces broken into small ones."""
    P_ = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 74))
        for i in range(n): f = i / n; P_.append((lerp(a[0], b[0], f) + R.uniform(-1, 1) * rough * (i > 0), lerp(a[1], b[1], f) + R.uniform(-1, 1) * rough * (i > 0)))
    poly(c, P_); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if isinstance(col, tuple) and isinstance(col[0], tuple): lgrad(c, *col[0], col[1]); c.fill_preserve() if ink else c.fill()
    else: c.set_source_rgb(*(rgb(col) if isinstance(col, str) else col)); c.fill_preserve() if ink else c.fill()
    if ink: c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    return P_
def cracks36(c, R, box, n, col, a=.5, w=6, slope=-.18):
    """Layers in the rock."""
    x0, y0, x1, y1 = box
    for _ in range(n): x, y, L_ = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(70, 250); line(c, [(x, y), (x + L_ * .5, y + L_ * .5 * slope + R.uniform(-9, 9)), (x + L_, y + L_ * slope)], R.uniform(.4, 1) * w, col, a * R.uniform(.4, 1))
MOUTH = [(40, 1240), (18, 1060), (52, 880), (96, 700), (178, 560), (300, 466), (430, 448), (540, 500), (612, 600), (640, 740), (622, 900), (650, 1040), (640, 1240)]
def _cave(c, tod, dry=False):
    P = TOD36[tod]; R = random.Random(12); r_ = P['rock']; w, h = 1560, 2360; c.set_source_rgb(*rgb(r_[4])); c.paint(); c.translate(240, 220)
    c.save(); c.translate(-240, -220); sky36(c, P, w, 1200, 36); c.restore()
    c.rectangle(-240, 968, w, 420); lgrad(c, 0, 968, 0, 1300, ((0, P['sea'][0]), (.25, P['sea'][1]), (1, P['sea'][2]))); c.fill()
    for i in range(26): v = R.random() ** 1.6; y = 976 + 250 * v; x = R.uniform(-60, 700); line(c, [(x, y), (x + 30 + 90 * v, y)], 2.4 + 5 * v, rgb(P['sea'][0]) if tod == 'night' else (1, 1, .94), .35)
    if dry: c.rectangle(-240, 978, w, 1500); lgrad(c, 0, 978, 0, 1700, [(q_, v) for q_, v in zip((0, .16, .5, 1), P['sand'])]); c.fill(); [(oval(c, R.uniform(-60, 700), 990 + 700 * v, 30 + 130 * v, 2.5 + 11 * v), fillc(c, P['sky'][-1] if i % 3 else P['sand'][0], .30)) for i in range(40) for v in [R.random() ** 1.6]]
    for x, y, s in ((92, 980, .62), (556, 992, .82), (470, 978, .40)): crag36(c, [(x - 60 * s, y + 20), (x - 46 * s, y - 90 * s), (x - 10 * s, y - 170 * s), (x + 22 * s, y - 150 * s), (x + 50 * s, y - 60 * s), (x + 74 * s, y + 20)], mix(rgb(r_[2]), rgb(P['sky'][-1]), .22), R, 5)      # stacks far out
    c.save(); c.rectangle(-240, -220, w, h); [c.line_to(*p) for p in ()]; c.new_path(); c.rectangle(-240, -220, w, h)
    M = []
    for a, b in zip(MOUTH, MOUTH[1:]): M += [(lerp(a[0], b[0], f) + R.uniform(-8, 8), lerp(a[1], b[1], f) + R.uniform(-8, 8)) for f in (0, .34, .67)]
    M.append(MOUTH[-1]); M += [(640, 2200), (40, 2200)]; c.move_to(*M[0]); [c.line_to(*p) for p in M[1:]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); g = cairo.RadialGradient(760, 760, 60, 640, 860, 1250); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in zip((0, .22, .5, .8, 1), r_)]; c.set_source(g); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    c.save(); poly(c, M); c.set_source_rgba(*mix(rgb(r_[0]), rgb(P['sky'][-1]), .5), .75); c.set_line_width(13); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); poly(c, [(x + (16 if x > 330 else -16), y - 14) for x, y in M]); c.set_source_rgba(*rgb(r_[4]), .55); c.set_line_width(20); c.stroke(); c.restore()
    cracks36(c, R, (660, 300, 1240, 1240), 34, rgb(r_[0]), .42, 7); cracks36(c, R, (660, 300, 1240, 1500), 30, rgb(r_[4]), .55, 8); cracks36(c, R, (-230, 240, 700, 440), 22, rgb(r_[1]), .30, 6); cracks36(c, R, (-230, -200, 1240, 420), 26, rgb(r_[4]), .5, 9)
    for k in range(3): Y = 300 + 110 * k; path(c, ('M', 640, Y + 210), ('C', 800, Y + 120, 980, Y + 170, 1330, Y + 20)); c.set_source_rgba(*rgb(r_[1 + (k > 1)]), .35); c.set_line_width(26 - 5 * k); c.stroke()      # long layers
    for x, L_, w_ in ((-30, 260, 60), (96, 170, 44), (250, 120, 36), (420, 150, 40), (660, 230, 58), (820, 130, 40), (960, 250, 66), (1090, 330, 80)):      # what hangs from the roof
        poly(c, [(x - w_, 150 + L_ * .1), (x + w_, 150 + L_ * .1), (x + w_ * .22, 200 + L_), (x - w_ * .1, 212 + L_)]); fillc(c, r_[4])
    crag36(c, [(-260, -240), (1330, -240), (1330, 250), (1100, 210), (820, 262), (560, 214), (320, 258), (60, 236), (-40, 420), (-260, 560)], r_[4], R, 16)
def ledge36(c, x, y, w, P, seed=1, h=900, lit=1.0, x1=None):
    """A step of rock that comes out of the right wall: its edge at x, its top at y."""
    R = random.Random(seed); r_ = P['rock']; X1 = x1 or x + w; pts = [(x + 6, y), (X1, y - 12), (X1 + 60, y + h), (x + 74, y + h), (x + 30, y + 330), (x + 58, y + 190), (x - 6, y + 92)]; crag36(c, pts, ((0, y, 0, y + 520), ((0, r_[0]), (.16, r_[1]), (.6, r_[2]), (1, r_[3]))), R, 7, mink(P['lit']), 11); line(c, [(x + 14, y + 7), (X1, y - 4)], 12, mix(rgb(r_[0]), (1, 1, 1), .32), .85 * lit); cracks36(c, R, (x + 50, y + 60, X1 - 90, y + 420), 7, rgb(r_[3]), .7, 7); cracks36(c, R, (x + 60, y + 50, X1 - 90, y + 300), 4, rgb(r_[0]), .6, 5)
def growth36(c, x0, x1, y0, y1, seed=2, lit=.85, dens=1.0):
    """Mussels, barnacles, anemones and sea stars: everything that lives where the water comes. Above y0 nothing grows."""
    R = random.Random(seed); ink = mink(lit); q = lambda v: mt(v, lit)
    for i in range(int(46 * dens)):
        v = R.random(); x, y = R.uniform(x0, x1), lerp(y0, y1, v ** .8)
        if v < .30: c.new_path(); c.arc(x, y, R.uniform(7, 13), 0, 7); fill_stroke(c, q('E8E6F0'), 4, ink); c.new_path(); c.arc(x, y, 3.4, 0, 7); fillc(c, ink)
        else: an = R.uniform(-.7, .7); c.save(); c.translate(x, y); c.rotate(an); path(c, ('M', 0, -22), ('C', 17, -12, 15, 16, 0, 22), ('C', -15, 16, -17, -12, 0, -22), 'Z'); fill_stroke(c, q('3E4E96' if i % 3 else '5563B4'), 5, ink); line(c, [(-3, -10), (-5, 8)], 3.4, q('8FA2EA'), .8); c.restore()
def star36(c, x, y, r, col='FF8A4C', rot=0.0, lit=.9, wig=0.0, face=False):
    """A sea star."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.new_path()
    for i in range(5): a = -math.pi / 2 + i * 2 * math.pi / 5 + .10 * math.sin(wig + i); b = a + math.pi / 5; c.line_to(math.cos(a - .16) * r * .92, math.sin(a - .16) * r * .92); c.curve_to(math.cos(a) * r * 1.08, math.sin(a) * r * 1.08, math.cos(a) * r * 1.08, math.sin(a) * r * 1.08, math.cos(a + .16) * r * .92, math.sin(a + .16) * r * .92); c.line_to(math.cos(b) * r * .44, math.sin(b) * r * .44)
    c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt(col, lit), r * .13, ink)
    for i in range(5): a = -math.pi / 2 + i * 2 * math.pi / 5; [(c.new_path(), c.arc(math.cos(a) * r * v, math.sin(a) * r * v, r * .055, 0, 7), fillc(c, mix(mt(col, lit), (1, 1, 1), .5))) for v in (.25, .48, .70)]
    if face: [(c.new_path(), c.arc(k * r * .16, -r * .02, r * .06, 0, 7), fillc(c, ink)) for k in (-1, 1)]
    c.restore()
def cave36(c, t, tod='night', dx=0, dy=0, dry=False): put36(c, once36(('cave', tod, dry), 1560, 2360, lambda x: _cave(x, tod, dry)), -240 + dx, -220 + dy); return TOD36[tod]
def shine36(c, x, y, r=520, a=.55, col='AFC0FF'):
    """The light of his own head on the rock behind him."""
    glow(c, x, y, r, rgb(col), a)

# ---------------- seals ----------------
FURS = (('A7B3C9', '66728E', 'DCE4F0'), ('C8B49A', '8C745E', 'EFE2CE'), ('DDE5F0', 'A3AFC6', 'FFFFFF'))
def shead36(c, x, y, r, t=0.0, kind=0, look=(0, 0), lid=.30, blink=0.0, tilt=0.0, lit=.92, brow=0.0, open_=0.0):
    """A harbor seal looks at us. r: half the width of its head. lid: how tired it is of this; brow: -1 worried, 1 cross; open_: its mouth."""
    A, B, C_ = FURS[kind]; ink = mink(lit); q = lambda v: mt(v, lit); lw = .085; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lx, ly = look[0] * .16, look[1] * .10
    path(c, ('M', 0, -.86), ('C', .56, -.88, .96, -.50, .99, -.02), ('C', 1.02, .46, .66, .80, 0, .82), ('C', -.66, .80, -1.02, .46, -.99, -.02), ('C', -.96, -.50, -.56, -.88, 0, -.86), 'Z'); fill_stroke(c, q(A), lw, ink); R = random.Random(4 + kind)
    c.save(); path(c, ('M', 0, -.82), ('C', .54, -.84, .92, -.48, .95, -.02), ('C', .98, .44, .62, .78, 0, .78), ('C', -.62, .78, -.98, .44, -.95, -.02), ('C', -.92, -.48, -.54, -.84, 0, -.82), 'Z'); c.clip(); [(oval(c, R.uniform(-.8, .8), R.uniform(-.82, -.34), R.uniform(.04, .10), R.uniform(.03, .07)), fillc(c, q(B), .75)) for _ in range(15)]; oval(c, .30, -.62, .34, .12, .4); fillc(c, (1, 1, 1), .30 * lit); c.restore()
    for k in (-1, 1):
        px, py = k * .42 + lx, -.06 + ly
        if blink > .5: c.new_path(); c.arc(px, py - .02, .20, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke()
        else:
            oval(c, px, py, .235, .255); fillc(c, ink); oval(c, px + .07 + lx * .35, py - .09, .075, .085); fillc(c, (1, 1, 1)); oval(c, px - .08 + lx * .3, py + .10, .035, .035); fillc(c, (1, 1, 1), .75)
            if lid > .02: c.save(); oval(c, px, py, .262, .282); c.clip(); c.rectangle(px - .3, py - .32, .6, .60 * lid + .02); fillc(c, q(A)); c.restore(); line(c, [(px - .24, py - .30 + .60 * lid), (px + .24, py - .30 + .60 * lid)], .065, ink)
        if abs(brow) > .05: line(c, [(px - k * .20, py - .36 + .10 * brow), (px + k * .20, py - .36 - .10 * brow)], .075, ink)
    if open_ > .05: oval(c, lx * 1.3, .56 + .05 * open_, .17, .16 * open_ + .03); fill_stroke(c, q('7A2C44'), .05, ink)
    for k in (-1, 1): oval(c, lx * 1.4 + k * .185, .36 + ly * .8, .225, .185, k * .15); fill_stroke(c, q(C_), .055, ink); [(c.new_path(), c.arc(lx * 1.4 + k * (.16 + .07 * i), .35 + .05 * (i % 2) + ly * .8, .016, 0, 7), fillc(c, ink)) for i in range(3)]; [line(c, [(lx * 1.4 + k * .34, .34 + .07 * j + ly * .8), (lx * 1.4 + k * (.86 + .05 * math.sin(t * 2 + j)), .26 + .16 * j)], .026, mix(q(C_), ink, .35), .95) for j in range(3)]
    path(c, ('M', lx * 1.4 - .15, .15 + ly), ('C', lx * 1.4 - .10, .06 + ly, lx * 1.4 + .10, .06 + ly, lx * 1.4 + .15, .15 + ly), ('C', lx * 1.4 + .10, .25 + ly, lx * 1.4 + .04, .28 + ly, lx * 1.4, .30 + ly), ('C', lx * 1.4 - .04, .28 + ly, lx * 1.4 - .10, .25 + ly, lx * 1.4 - .15, .15 + ly), 'Z'); fillc(c, ink); c.restore()
def seal36(c, x, y, r, t=0.0, kind=0, up=1.0, **k):
    """A seal that stands in the water. y: the water line. up: how far it has come out."""
    b = 5 * math.sin(t * 1.7 + kind * 2); lit = k.get('lit', .92); ink = mink(lit); A = mt(FURS[kind][0], lit); cy = y - r * (1.02 * up) + b
    path(c, ('M', x - r * .74, cy + r * .30), ('C', x - r * .92, cy + r * .9, x - r * 1.05, y + r * .3, x - r * 1.10, y + r * .7), ('L', x + r * 1.10, y + r * .7), ('C', x + r * 1.05, y + r * .3, x + r * .92, cy + r * .9, x + r * .74, cy + r * .30), 'Z'); fill_stroke(c, mix(A, ink, .10), r * .085, ink); shead36(c, x, cy, r, t, kind, **k)
def whole36(c, x, y, r, t=0.0, kind=0, rot=0.0, **k):
    """A seal from head to tail, upright in the air. y: where its water line would be."""
    lit = k.get('lit', .92); ink = mink(lit); A = mt(FURS[kind][0], lit); B = mt(FURS[kind][1], lit); C_ = mt(FURS[kind][2], lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); fl = .25 * math.sin(t * 26 + kind)
    for j in (-1, 1): path(c, ('M', j * .10, 1.35), ('C', j * .20, 1.60, j * (.52 + fl * .3), 1.78, j * (.66 + fl * .3), 2.02), ('C', j * .40, 2.10, j * .14, 1.92, 0, 1.62), 'Z'); fill_stroke(c, B, .085, ink); path(c, ('M', j * .82, .10), ('C', j * 1.16, .05 - fl, j * 1.52, .02 - fl * 2, j * 1.62, .22 - fl * 2), ('C', j * 1.52, .50 - fl, j * 1.10, .56, j * .80, .52), 'Z'); fill_stroke(c, B, .085, ink)
    path(c, ('M', -.72, -.75), ('C', -1.02, -.10, -1.05, .60, -.62, 1.10), ('C', -.40, 1.34, -.22, 1.46, 0, 1.56), ('C', .22, 1.46, .40, 1.34, .62, 1.10), ('C', 1.05, .60, 1.02, -.10, .72, -.75), 'Z'); fill_stroke(c, A, .085, ink); path(c, ('M', 0, -.1), ('C', .52, .1, .52, .9, 0, 1.34), ('C', -.52, .9, -.52, .1, 0, -.1), 'Z'); fillc(c, C_, .8); c.restore(); shead36(c, x - math.sin(-rot) * r * -1.02, y - r * 1.02, r, t, kind, tilt=rot, **k)
def ring36(c, x, y, r, a=.8, t=0.0):
    """Where something stands in the water."""
    for i in range(2): v = (t * .6 + i * .5) % 1; oval(c, x, y, r * (1.15 + .7 * v), r * (.20 + .13 * v)); c.set_source_rgba(*AQ['edge'], a * (1 - v)); c.set_line_width(max(3, r * .07)); c.stroke()
def lying36(c, x, y, s, t=0.0, kind=0, face=1, lit=.92, hd=None, tail=1.0, **k):
    """A seal on dry land, like a banana. x, y: the ground under its middle; s: its length. hd: how high it holds its head."""
    A, B, C_ = FURS[kind]; ink = mink(lit); q = lambda v: mt(v, lit); hd = .30 if hd is None else hd; tl = .10 * tail * (1 + .25 * math.sin(t * 2.3 + kind)); c.save(); c.translate(x, y); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .024
    for a in (.35, -.15): path(c, ('M', -.44, -.08), ('C', -.52, -.12 - tl, -.60, -.16 - tl * 1.6 + a * .05, -.66, -.22 - tl * 1.2 + a * .10), ('C', -.64, -.08 - tl * .6, -.56, -.02, -.44, -.02), 'Z'); fill_stroke(c, q(B), lw, ink)      # hind flippers
    path(c, ('M', -.50, -.06), ('C', -.40, -.20, -.18, -.27, .06, -.27), ('C', .18, -.27, .24, -.26 - hd * .4, .30, -.10 - hd), ('L', .52, -.06 - hd), ('C', .54, -.16, .50, -.01, .36, .0), ('L', -.36, .0), ('C', -.46, .0, -.52, -.02, -.50, -.06), 'Z'); fill_stroke(c, q(A), lw, ink); R = random.Random(7 + kind)
    [(oval(c, R.uniform(-.36, .22), R.uniform(-.21, -.11), R.uniform(.012, .030), R.uniform(.010, .020)), fillc(c, q(B), .8)) for _ in range(17)]; path(c, ('M', -.34, -.015), ('C', -.1, -.075, .2, -.075, .38, -.015), 'Z'); fillc(c, q(C_), .85)
    path(c, ('M', .16, -.12), ('C', .14, -.04, .20, .03, .30, .03), ('C', .33, -.02, .28, -.10, .25, -.14), 'Z'); fill_stroke(c, q(B), lw * .9, ink); c.restore(); lk = k.pop('look', (0, 0)); shead36(c, x + face * s * .415, y - s * (.12 + hd), s * .150, t, kind, look=lk, lit=lit, **k)

# ---------------- the ocean gets up ----------------
def smooth36(P_, n=10):
    """A soft line through points (Catmull-Rom)."""
    Q = [P_[0]] + list(P_) + [P_[-1]]; out = []
    for a, b, d, e in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(n): u = i / n; out.append(tuple(.5 * (2 * b[j] + (d[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * u * u + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * u ** 3) for j in range(len(b))))
    return out + [tuple(P_[-1])]
def neck36(c, t, P_, a=1.0, seed=3, glow_=1.0, day=0.0, n=12, drip=True):
    """A piece of water that gets up and bends where it wants. P_: (x, y, radius) from its foot to its nose."""
    S = smooth36(P_, 9); L_, R_ = [], []; q = lambda k: mix(AQ[k], dict(edge=rgb('FFFDF0'), top=rgb('FFD9B8'), mid=rgb('9FB4DC'), low=rgb('6E86C6'))[k], day)
    for i, (x, y, r) in enumerate(S): b = S[min(len(S) - 1, i + 1)]; e = S[max(0, i - 1)]; an = math.atan2(b[1] - e[1], b[0] - e[0]); w = r * (1 + .035 * math.sin(i * .55 - t * 7)); L_.append((x - math.sin(an) * w, y + math.cos(an) * w)); R_.append((x + math.sin(an) * w, y - math.cos(an) * w))
    x, y, r = S[-1]; e = S[-3]; an = math.atan2(y - e[1], x - e[0]); cap_ = [(x + math.cos(an + v) * r * (1.10 if abs(v) < .8 else 1), y + math.sin(an + v) * r * (1.10 if abs(v) < .8 else 1)) for v in [math.pi / 2 - math.pi * i / 12 for i in range(1, 12)]]
    def body(): poly(c, L_ + cap_ + R_[::-1])
    ys = [p[1] for p in L_ + R_]; body(); lgrad(c, 0, min(ys), 0, max(ys), ((0, q('top'), a), (.35, q('mid'), a), (1, q('low'), a))); c.fill(); c.save(); body(); c.clip(); glow(c, x, y, r * 3.0, rgb('A6FFF2'), .5 * glow_ * a); R = random.Random(seed)
    for v, w, al in ((-.45, 9, .45), (.10, 7, .35), (.5, 6, .25)): line(c, [(p[0] + (l_[0] - p[0]) * v, p[1] + (l_[1] - p[1]) * v) for p, l_ in zip(S, L_)], w, q('edge'), al * a)
    for i in range(n * 2): v = (t * R.uniform(.25, .5) + R.random()) % 1; p = S[int(v * (len(S) - 1))]; dx = R.uniform(-.7, .7) * p[2]; c.new_path(); c.arc(p[0] + dx, p[1] + dx * .2, R.uniform(2.5, 6), 0, 7); fillc(c, q('edge'), .9 * a)
    c.restore(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, al in ((34, .12), (11, .96)): poly(c, L_ + cap_ + R_[::-1], False); c.set_line_width(w); c.set_source_rgba(*q('edge'), al * a); c.stroke()
    if drip: [(oval(c, x + math.cos(an + 1.9 + .5 * i) * r * 1.2, y + r * (.6 + 2.6 * v), r * .07, r * .11), fillc(c, q('edge'), (1 - v) * a)) for i in range(3) for v in [(t * 1.1 + i * .37) % 1]]
    return x, y, r
def pup36(c, x, y, s, t, face=1, ph=None, wag=1.0, up=0.0, bub=1.0, lit=1.0, trail=True):
    """The ocean on its way along the beach, like a young dog: a head of foam, a back, a tail that wags. x, y: the sand under its middle; s: its length. ph: where it is in its trot."""
    ph = t * 9 if ph is None else ph; b = .045 * abs(math.sin(ph)); w = .20 * math.sin(t * 17) * wag; c.save(); c.translate(x, y); c.scale(s * face, s); q = AQ
    if trail: oval(c, -.55, .012, 1.15, .035); fillc(c, q['edge'], .30); oval(c, 0, .0, .62, .05); fillc(c, (.02, .05, .16), .45)
    hx, hy = .43 + .02 * math.sin(ph), -.60 - b - up
    B = [('M', -.46, .0), ('C', -.60, -.06, -.58, -.20, -.50, -.27), ('C', -.60, -.34, -.66 + w * .4, -.46, -.62 + w, -.62), ('C', -.55 + w * .9, -.52, -.50 + w * .4, -.40, -.40, -.34 - b), ('C', -.24, -.44 - b, -.02, -.42 - b, .12, -.36 - b * .5), ('C', .16, -.50 - b, .20, hy - .16, hx - .06, hy - .20), ('C', hx + .10, hy - .24, hx + .22, hy - .12, hx + .235, hy), ('C', hx + .245, hy + .10, hx + .12, hy + .16, hx + .02, hy + .15), ('C', .44, -.30, .52, -.10, .47, .0), 'Z']
    B = [(p[0],) + tuple(v - (.09 if i_ % 2 else 0) for i_, v in enumerate(p[1:])) if p != 'Z' else p for p in B]      # it stands on four short legs
    for lx_, ph_, far in ((-.33, 0, 1), (.27, math.pi, 1), (-.42, math.pi, 0), (.36, 0, 0)):
        fx_, fy_ = lx_ + .085 * math.cos(ph + ph_), -.05 * max(0, math.sin(ph + ph_)); line(c, [(lx_, -.17), (fx_, fy_ - .045)], .155, q['edge'], .95 if not far else .55); line(c, [(lx_, -.17), (fx_, fy_ - .045)], .110, mix(q['mid'], q['low'], .55 if far else .15)); oval(c, fx_ + .02, fy_ - .028, .078, .042); fillc(c, q['edge'], 1 if not far else .7)
    path(c, *B); lgrad(c, 0, -.85, 0, .02, ((0, q['top']), (.5, q['mid']), (1, q['low']))); c.fill(); c.save(); path(c, *B); c.clip(); glow(c, hx, hy, .42, rgb('A6FFF2'), .55); R = random.Random(8)
    for i in range(4): c.new_path(); yy = -.30 + .085 * i - b; c.move_to(-.52, yy + .05); c.curve_to(-.2, yy - .10, .1, yy - .02, .5, yy - .06); c.set_dash([.12, .08], t * .5 + i * .1); c.set_source_rgba(*q['edge'], .45); c.set_line_width(.016); c.stroke()
    c.set_dash([]); [(c.new_path(), c.arc(R.uniform(-.5, .5), -.02 - .6 * ((t * R.uniform(.15, .4) + R.random()) % 1), R.uniform(.006, .014), 0, 7), fillc(c, q['edge'], .9)) for _ in range(20)]; c.restore()
    for w_, al in ((.075, .14), (.024, 1)): path(c, *B); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w_); c.set_source_rgba(*q['edge'], al); c.stroke()
    hy -= .09; fl = .5 * math.sin(ph + .6); c.save(); c.translate(hx - .06, hy - .14); c.rotate(.35 + .45 * fl); path(c, ('M', .02, -.05), ('C', -.12, -.10, -.22, .02, -.20, .16), ('C', -.10, .18, .02, .10, .05, .02), 'Z'); fillc(c, q['edge']); c.restore()      # an ear of foam
    if bub > .02: [(c.new_path(), c.arc(hx + dx, hy - .035, .036 * bub, 0, 7), fillc(c, rgb('0B2A5C'), .92), c.new_path(), c.arc(hx + dx + .012, hy - .048, .012, 0, 7), fillc(c, (1, 1, 1))) for dx in (.05, .165)]; c.new_path(); c.arc(hx + .215, hy + .055, .030, 0, 7); fillc(c, rgb('0B2A5C'), .92)
    [(c.new_path(), c.arc(-.62 + w + R.uniform(-.14, .10), -.71 - R.uniform(0, .16), R.uniform(.010, .022), 0, 7), fillc(c, q['edge'], .9)) for _ in range(5)]
    c.restore(); return lambda u: (x + face * s * u, y - s * (.49 + b + .03 * math.cos(u * 6)))      # where somebody can sit on its back (u -.3 to .1)

# ---------------- the cave and the beach, cut open ----------------
CAVE36 = [(436, 1192), (430, 1040), (452, 900), (520, 806), (640, 752), (790, 742), (900, 790), (968, 880), (992, 1010), (980, 1192)]
def _cut(c, tod):
    P = TOD36[tod]; R = random.Random(5); r_ = P['rock']; w, h = 1960, 2500; c.translate(600, 300); c.save(); c.translate(-600, -300); sky36(c, P, w, 1560, 44, n=260); c.restore()
    c.rectangle(-600, 1128, 760, 200); lgrad(c, 0, 1128, 0, 1240, ((0, P['sea'][0]), (1, P['sea'][1]))); c.fill()      # the ocean, far out
    poly(c, [(-600, 1262), (-120, 1240), (60, 1222), (300, 1200), (436, 1190), (1400, 1190), (1400, 2300), (-600, 2300)]); lgrad(c, 0, 1190, 0, 1900, [(p, q) for p, q in zip((0, .16, .5, 1), P['sand'])]); c.fill(); line(c, [(-600, 1262), (-120, 1240), (60, 1222), (300, 1200), (436, 1190)], 9, mix(rgb(P['sand'][0]), (1, 1, 1), .3), .7)
    for _ in range(46): x, y, L_ = R.uniform(-560, 460), R.uniform(1290, 1980), R.uniform(50, 150); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 10, x + L_ * .7, y + 8, x + L_, y - 2); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(P['sand'][0]), .22); c.stroke()
    top = [(404, 1192), (376, 1080), (398, 950), (360, 840), (392, 700), (366, 610), (420, 560), (560, 536), (760, 548), (980, 526), (1400, 540)]; crag36(c, top + [(1400, 2300), (404, 2300)], ((560, 540, 1100, 1500), ((0, r_[1]), (.35, r_[2]), (1, r_[3]))), R, 9, mink(P['lit']), 12)
    cracks36(c, R, (400, 600, 1200, 1500), 46, rgb(r_[0]), .40, 7); cracks36(c, R, (400, 600, 1200, 1700), 40, rgb(r_[4]), .55, 8); path(c, ('M', 372, 606), ('C', 420, 540, 620, 520, 780, 536), ('C', 1000, 510, 1200, 524, 1410, 528), ('L', 1410, 566), ('C', 1100, 560, 900, 580, 760, 572), ('C', 600, 566, 460, 580, 398, 640), 'Z'); fill_stroke(c, rgb(P['grass']), 9, mink(P['lit'])); [line(c, [(x, 540), (x + R.uniform(-8, 8), 540 - R.uniform(16, 38))], 5, mix(rgb(P['grass']), (1, 1, 1), .10)) for x in [R.uniform(420, 1300) for _ in range(60)]]
    pts = smooth36([(x, y) for x, y in CAVE36], 6); poly(c, pts); g = cairo.RadialGradient(850, 960, 20, 760, 980, 420); [g.add_color_stop_rgb(p, *mix(rgb(q), rgb('0A0A2A'), .25)) for p, q in zip((0, .5, 1), (r_[1], r_[2], r_[3]))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*mink(P['lit'])); c.set_line_width(13); c.stroke()
    poly(c, [(300, 1204), (430, 1190), (560, 1200), (520, 1236), (300, 1260)]); fillc(c, P['sand'][1]); line(c, [(360, 1194), (982, 1194)], 12, mink(P['lit'])); crag36(c, [(806, 1194), (812, 1112), (842, 1040), (866, 1006), (980, 1000), (996, 1194)], ((0, 1000, 0, 1200), ((0, r_[0]), (1, r_[2]))), R, 5, mink(P['lit']), 11); line(c, [(868, 1010), (978, 1005)], 9, mix(rgb(r_[0]), (1, 1, 1), .3), .9)
def cut36(c, t, tod='night'): put36(c, once36(('cut', tod), 1960, 2500, lambda x: _cut(x, tod)), -600, -300); return TOD36[tod]
def incave36(c, t, peak=1.0, x=860, top=1016):
    """The piece of ocean that has stayed in the cave: a hill with its top at his boots. Only inside the rock."""
    pts = smooth36(CAVE36, 6); c.save(); poly(c, pts); c.clip(); c.rectangle(420, 700, 600, 494); c.clip(); f = sea36(c, t, 1196, x, (1196 - top) * peak, 235, 3, 380, 1040, 1300, light=(x, 1010), cont=5, n=30); c.restore(); return f

# ---------------- from the sea ----------------
def _cliff(c, tod):
    P = TOD36[tod]; R = random.Random(21); r_ = P['rock']; w, h = 1560, 2360; sky36(c, P, w, 1300, 52, n=280); c.translate(240, 220)
    top = [(-260, 1010), (-60, 960), (90, 900), (240, 912), (400, 850), (640, 838), (830, 880), (960, 950), (1090, 940), (1340, 1000)]; crag36(c, top + [(1340, 1400), (-260, 1400)], ((0, 850, 0, 1400), ((0, r_[1]), (.4, r_[2]), (1, r_[3]))), R, 10, mink(P['lit']), 11); cracks36(c, R, (-240, 960, 1240, 1330), 50, rgb(r_[0]), .30, 6, -.05); cracks36(c, R, (-240, 940, 1240, 1330), 46, rgb(r_[4]), .5, 7, -.05)
    [line(c, [(x, lerp(1010, 850, max(0, 1 - abs(x - 560) / 700)) - 6), (x + R.uniform(-6, 6), lerp(1010, 850, max(0, 1 - abs(x - 560) / 700)) - R.uniform(20, 34))], 5, rgb(P['grass'])) for x in [R.uniform(-200, 1200) for _ in range(90)]]
    m = [(390, 1400), (376, 1260), (408, 1130), (480, 1060), (560, 1046), (640, 1078), (700, 1160), (712, 1280), (700, 1400)]; poly(c, smooth36(m, 6)); g = cairo.RadialGradient(610, 1190, 10, 560, 1230, 220); g.add_color_stop_rgb(0, *rgb('8F92E8')); g.add_color_stop_rgb(.35, *rgb(r_[1])); g.add_color_stop_rgb(1, *rgb(r_[4])); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*mink(P['lit'])); c.set_line_width(12); c.stroke()
def cliff36(c, t, tod='night'): put36(c, once36(('cliff', tod), 1560, 2360, lambda x: _cliff(x, tod)), -240, -220); return TOD36[tod]
def beach36(c, t, tod='night', hz=900, far=.0, dx=0.0):
    """The beach in front of the cave when the ocean is out: wet sand to the horizon. far: how far out the ocean still is."""
    P = TOD36[tod]
    def f(c):
        R = random.Random(9); sky36(c, P, 1960, hz + 200, 60, n=240); c.translate(400, 200); c.rectangle(-400, hz, 1960, 1500); lgrad(c, 0, hz, 0, 2000, [(p, q) for p, q in zip((0, .14, .45, 1), P['sand'])]); c.fill(); c.rectangle(-400, hz - 2, 1960, 26); lgrad(c, 0, hz, 0, hz + 26, ((0, P['sea'][0]), (1, P['sea'][1]))); c.fill()
        for i in range(120): v = R.random() ** 1.7; y = hz + 34 + 980 * v; x = R.uniform(-380, 1500); L_ = 40 + 260 * v; oval(c, x, y, L_ * .5, 3 + 13 * v); fillc(c, P['sky'][-1] if i % 3 else P['sand'][0], .22 if i % 3 else .30)
        for i in range(26): v = R.random() ** 1.5; y = hz + 50 + 900 * v; x = R.uniform(-380, 1500); a, b = (60 + 220 * v), (6 + 26 * v); oval(c, x, y, a, b); lgrad(c, 0, y - b, 0, y + b, ((0, P['sky'][-1], .85), (1, P['sky'][1], .85))); c.fill(); oval(c, x - a * .2, y - b * .35, a * .5, b * .16); fillc(c, (1, 1, 1), .35)
    put36(c, once36(('beach', tod, hz), 1960, 2360, f), -400 + dx, -200); return P
def head36(c, P, x0=-240, y=900, s=1.0, side=1, seed=6):
    """A headland at the side of the beach. x0: its foot."""
    R = random.Random(seed); r_ = P['rock']; f = lambda x, z: (x0 + side * x * s, y + z * s); crag36(c, [f(-700, 60), f(-700, -560), f(-260, -520), f(-60, -430), f(60, -300), f(120, -160), f(210, -60), f(250, 40)], ((x0, y - 500 * s, x0, y + 60 * s), ((0, r_[1]), (.5, r_[2]), (1, r_[3]))), R, 9, mink(P['lit']), 10); cracks36(c, R, (min(f(-600, 0)[0], f(60, 0)[0]), y - 420 * s, max(f(-600, 0)[0], f(60, 0)[0]), y - 20), 20, rgb(r_[0]), .35, 6, -.08 * side); c.new_path(); path(c, ('M', *f(-700, -540)), ('C', *f(-420, -580), *f(-200, -540), *f(-50, -428)), ('L', *f(-90, -400)), ('C', *f(-240, -490), *f(-420, -520), *f(-700, -500)), 'Z'); fill_stroke(c, rgb(P['grass']), 8, mink(P['lit']))

# ---------------- why ----------------
def curve36(c, t, k=1.0, x0=90, x1=990, y0=1020, amp=300, dark=1.0):
    """How it should go: up to 10:52 PM, down until 5:05 AM. Returns the curve. k: how much of it has been drawn."""
    f = lambda x: y0 - amp * math.cos((x - 330) / 560 * math.pi) * .5; X = [x0 + (x1 - x0) * i / 80 for i in range(81)]; X = X[:max(2, int(81 * k))]
    [line(c, [(x0 - 20, y), (x1 + 20, y)], 4, rgb('6E86D6'), .28) for y in (y0 - amp * .5, y0, y0 + amp * .5)]; poly(c, [(X[0], y0 + amp * .5 + 90)] + [(x, f(x)) for x in X] + [(X[-1], y0 + amp * .5 + 90)]); lgrad(c, 0, y0 - amp * .5, 0, y0 + amp * .5 + 90, ((0, AQ['top'], .85), (.5, AQ['mid'], .75), (1, AQ['low'], .55))); c.fill(); line(c, [(x, f(x)) for x in X], 30, INK); line(c, [(x, f(x)) for x in X], 15, AQ['edge']); return f
def earth36(c, t, x, y, r, ang, moon=True, d=2.05, mr=.34, lean=.30):
    """Earth, and an ocean that is a little longer on the side where the moon is. ang: where the moon stands."""
    from assets_storm import moon25
    glow(c, x, y, r * 2.1, rgb('6FC8FF'), .30); c.save(); c.translate(x, y); c.rotate(ang); path(c, *[('M', 1.0, -.30)], ('C', 1.12, -.20, 1.17 + lean, -.17, 1.17 + lean, 0), ('C', 1.17 + lean, .17, 1.12, .20, 1.0, .30)); c.restore()
    P_ = []
    for i in range(96): a = i / 96 * 2 * math.pi; dl = math.cos(a - ang); q = 1.07 + lean * max(0, dl) ** 7 + lean * .38 * max(0, -dl) ** 5 + .012 * math.sin(a * 9 + t * 5); P_.append((x + math.cos(a) * r * q, y + math.sin(a) * r * q))
    poly(c, P_); lgrad(c, 0, y - r, 0, y + r, ((0, AQ['top']), (.5, AQ['mid']), (1, AQ['low']))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*AQ['edge']); c.set_line_width(r * .055); c.stroke()
    c.save(); c.new_path(); c.arc(x, y, r * .93, 0, 7); c.clip(); c.new_path(); c.arc(x, y, r * .93, 0, 7); fillc(c, '2A6FC4'); R = random.Random(2)
    for bx, by, w_, h_ in ((-.45, -.35, .40, .34), (-.30, .28, .22, .42), (.42, -.42, .52, .30), (.46, .16, .30, .36), (.80, .55, .24, .16), (-.9, .1, .2, .2)):
        bx = (bx + t * .10 + 1.4) % 2.8 - 1.4; c.new_path(); [c.line_to(x + (bx + w_ * math.cos(j / 14 * 6.2832) * R.uniform(.72, 1.1)) * r, y + (by + h_ * math.sin(j / 14 * 6.2832) * R.uniform(.72, 1.1)) * r) for j in range(14)]; c.close_path(); fillc(c, '7ED07E')
    c.new_path(); c.arc(x - r * .30, y - r * .30, r * 1.12, 0, 7); c.rectangle(x + r * 2, y - r * 2, -r * 4, r * 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, (.03, .05, .2), .38); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore(); c.new_path(); c.arc(x, y, r * .93, 0, 7); c.set_source_rgb(*INK); c.set_line_width(r * .05); c.stroke()
    if moon: mx, my = x + math.cos(ang) * r * d, y + math.sin(ang) * r * d; moon25(c, mx, my, r * mr, t, halo=.8); return mx, my
def age36(c, t, i, u, mx=800, my=560):
    """The same wave under the same moon, four times. i: 0 the first ocean, 1 dinosaurs, 2 a sailing ship, 3 not so long ago."""
    from assets_storm import moon25
    A = (('2A0A24', '7E1F3A', 'E8603A'), ('0A2A3C', '1E6A6A', '8FD0A0'), ('1C1438', '5A3C78', 'E0A078'), ('04081F', '14245E', '3A62B0'))[i]; c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1100, ((0, A[0]), (.55, A[1]), (1, A[2]))); c.fill(); R = random.Random(30 + i); dk = mix(rgb(A[0]), rgb(A[1]), .35); [(c.new_path(), c.arc(R.uniform(0, W), R.uniform(0, 760), R.uniform(1.4, 3.6), 0, 7), fillc(c, (1, 1, .95), R.uniform(.3, .9))) for _ in range(60)]
    moon25(c, mx, my, 118, t, halo=.9)
    if i == 0: poly(c, [(-100, 1120), (110, 800), (190, 700), (290, 700), (380, 810), (620, 1120)]); fillc(c, dk); poly(c, [(196, 700), (286, 700), (262, 742), (270, 900), (240, 1000), (228, 880), (212, 760)]); fillc(c, 'FF9A3C'); [(c.new_path(), c.arc(240 + 130 * math.sin(j * 2.1) * v, 690 - 330 * v + 240 * v * v, 26 * (1 - v) + 8, 0, 7), fillc(c, 'FFC04A' if j % 2 else 'FF6A2E', 1 - v)) for j in range(12) for v in [(t * .9 + j / 12) % 1]]; [puff(c, 240 + 26 * math.sin(j * 1.7) + 60 * v, 660 - 300 * v, 40 + 90 * v, rgb('3A1830'), .5 * (1 - v)) for j in range(6) for v in [(t * .35 + j / 6) % 1]]
    if i == 1:
        for x, s, f in ((210, 1.0, 1), (60, .62, 1)): hd = 14 * math.sin(t * 2 + x); path(c, ('M', x - 210 * s, 1120), ('C', x - 190 * s, 930, x - 90 * s, 930, x - 10 * s, 940), ('C', x + 60 * s, 900, x + 80 * s, 760, x + 96 * s, 660 + hd), ('C', x + 110 * s, 620 + hd, x + 180 * s, 626 + hd, x + 186 * s, 660 + hd), ('C', x + 180 * s, 690 + hd, x + 140 * s, 690 + hd, x + 134 * s, 700 + hd), ('C', x + 130 * s, 850, x + 120 * s, 960, x + 90 * s, 1120), 'Z'); fillc(c, dk if s < 1 else mix(dk, INK, .35)); c.new_path(); c.arc(x + 146 * s, 652 + hd, 7 * s, 0, 7); fillc(c, 'FFF2B0')
        for x in (930, 1030): line(c, [(x, 1130), (x - 14, 860)], 24, mix(dk, INK, .3)); [(c.new_path(), c.move_to(x - 14, 860), c.curve_to(x - 14 + 70 * math.cos(a), 800 + 40 * math.sin(a), x - 14 + 120 * math.cos(a), 820 + 50 * math.sin(a), x - 14 + 150 * math.cos(a), 870 + 30 * math.sin(a)), c.set_source_rgb(*mix(dk, INK, .3)), c.set_line_width(20), c.stroke()) for a in (-.2, .6, 2.4, 3.3)]
    if i == 2:
        b = .05 * math.sin(t * 2.4); c.save(); c.translate(230, 1060); c.rotate(b); c.scale(1.25, 1.25); path(c, ('M', -170, -40), ('L', 160, -40), ('C', 150, 30, 110, 60, 60, 66), ('L', -110, 66), ('C', -150, 50, -168, 10, -170, -40), 'Z'); fillc(c, mix(dk, INK, .45)); [line(c, [(x, -40), (x, -h_)], 9, mix(dk, INK, .45)) for x, h_ in ((-90, 250), (20, 300), (110, 230))]; [(path(c, ('M', x - w_, -y1), ('C', x - w_ + 30, -(y1 + y2) / 2, x - w_ + 30, -(y1 + y2) / 2, x - w_, -y2), ('L', x + w_, -y2), ('C', x + w_ + 36, -(y1 + y2) / 2, x + w_ + 36, -(y1 + y2) / 2, x + w_, -y1), 'Z'), fillc(c, 'F4DDB8')) for x, w_, y1, y2 in ((-90, 42, 70, 150), (-90, 32, 160, 230), (20, 50, 70, 175), (20, 38, 185, 280), (110, 38, 70, 140), (110, 28, 150, 212))]; c.restore()
    if i == 3: x = 170; poly(c, [(x - 300, 1130), (x - 130, 990), (x + 120, 980), (x + 260, 1130)]); fillc(c, mix(dk, INK, .4)); poly(c, [(x - 52, 990), (x - 34, 720), (x + 34, 720), (x + 52, 990)]); fill_stroke(c, rgb('F4F0FF'), 9); [(poly(c, [(x - 50 + 5 * j, 960 - 90 * j), (x + 50 - 5 * j, 960 - 90 * j), (x + 46 - 5 * j, 915 - 90 * j), (x - 46 + 5 * j, 915 - 90 * j)]), fillc(c, 'E8475F')) for j in range(3)]; rr(c, x - 40, 660, 80, 62, 10); fill_stroke(c, SUN_L, 9); poly(c, [(x - 50, 664), (x, 610), (x + 50, 664)]); fill_stroke(c, rgb('E8475F'), 9); an = t * 1.3; poly(c, [(x, 690), (x + 900 * math.cos(an), 690 + 240 * math.sin(an) - 60), (x + 900 * math.cos(an + .16), 690 + 240 * math.sin(an + .16) + 40)]); fillc(c, SUN_L, .20)
    k = out_back(min(1, u / .34), 1.5); wv = 16 * math.sin(t * 7); neck36(c, t, [(560, 1330, 210), (566, 1130, 122), (596 + wv * .4, 1010 - 30 * k, 80), (664 + wv, 940 - 70 * k, 58), (726 + wv, 900 - 96 * k, 44)], seed=i); sea36(c, t + i * 3, 1130, 580, 92, 190, 12, light=(600, 1100)); vignette(c, .30)

# ---------------- proof ----------------
def mark36(c, t, px=660, py=760, base=1180, hw=170, wet=1.0, w=3200):
    """The wall of the cave at sunrise: dark where it is wet, light where it has stayed dry, and between them a line with a point in it. px, py: the point."""
    def f(c):
        P = TOD36['dawn']; R = random.Random(14); r_ = P['rock']; c.rectangle(0, 0, w, 2400); lgrad(c, 0, 0, 0, 2000, ((0, r_[2]), (.3, r_[1]), (.55, r_[0]), (1, r_[1]))); c.fill(); cracks36(c, R, (0, 60, w, 2200), 130, rgb(r_[2]), .5, 8, -.10); cracks36(c, R, (0, 60, w, 2200), 90, mix(rgb(r_[0]), (1, 1, 1), .4), .5, 7, -.10); [(crag36(c, [(x, y), (x + 150, y - 40), (x + 280, y + 10), (x + 230, y + 90), (x + 60, y + 100)], rgb(r_[1]), R, 8), None) for x, y in [(R.uniform(0, w - 200), R.uniform(300, 2000)) for _ in range(16)]]
    put36(c, once36(('mark',), w, 2400, f), -500, -240); g = lambda x: base + 7 * math.sin(x * .021) + 5 * math.sin(x * .053 + 1) - (base - py) * math.exp(-(abs(x - px) / hw) ** 1.15); X = list(range(-500, w - 500, 14)); poly(c, [(x, g(x)) for x in X] + [(X[-1], 2300), (X[0], 2300)]); lgrad(c, 0, py, 0, 1900, ((0, '4B3A72', .80 * wet), (.6, '3A2E62', .86 * wet), (1, '2A2350', .9 * wet))); c.fill(); line(c, [(x, g(x)) for x in X], 9, rgb('2A2048'), .8 * wet); line(c, [(x, g(x) + 13) for x in X], 5, rgb('BFD8F4'), .55 * wet); R = random.Random(3)
    [(line(c, [(x, y), (x + R.uniform(-4, 4), y + R.uniform(24, 90))], R.uniform(3, 6), rgb('D8ECFF'), .30)) for x, y in [(x, g(x) + R.uniform(30, 420)) for x in [R.uniform(-480, w - 520) for _ in range(120)]]]; return g

# ---------------- home ----------------
def cottage36(c, x, y, s, t=0.0, tod='night', on=1.0, him=None):
    """His house: one floor, a porch, a round light in the window. x, y: the ground under its middle; s: its width."""
    P = TOD36[tod]; lit = .86 if tod == 'night' else 1.0; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); lw = .014; c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, .20, -.80, .09, .22, .01); fill_stroke(c, q('9A5A62'), lw, ink); rr(c, -.40, -.46, .80, .40, .01); fill_stroke(c, q('F1D7A8'), lw, ink); [line(c, [(-.39, -.42 + .055 * i), (.39, -.42 + .055 * i)], .006, ink, .22) for i in range(7)]
    poly(c, [(-.50, -.43), (-.30, -.74), (.30, -.74), (.50, -.43)]); fill_stroke(c, q('C4516B'), lw * 1.2, ink); [line(c, [(-.44 + .02 * i, -.50 - .06 * i), (.44 - .02 * i, -.50 - .06 * i)], .007, ink, .30) for i in range(4)]
    rr(c, .06, -.36, .15, .30, .01); fill_stroke(c, q('3E8FA0'), lw, ink); c.new_path(); c.arc(.185, -.20, .010, 0, 7); fillc(c, SUN); rr(c, -.31, -.36, .25, .20, .01); fill_stroke(c, mix(q('27305E'), rgb('AEBBFF'), .55 * on), lw * 1.2, ink); c.save(); rr(c, -.305, -.355, .24, .19, .01); c.clip(); glow(c, -.17, -.24, .20, rgb('DDE4FF'), .9 * on); him(c) if him else None; c.restore(); line(c, [(-.185, -.36), (-.185, -.16)], .012, ink); line(c, [(-.31, -.26), (-.06, -.26)], .012, ink)
    rr(c, -.46, -.075, .92, .05, .008); fill_stroke(c, q('B98A66'), lw, ink); [(line(c, [(a, -.07), (a, -.42)], .026, ink), line(c, [(a, -.07), (a, -.42)], .013, q('FFF6E9'))) for a in (-.42, .30, .42)]; [(rr(c, .04 - .02 * i, -.03 + .03 * i, .19 + .04 * i, .032, .005), fill_stroke(c, q('B98A66'), lw * .8, ink)) for i in range(2)]; c.restore()
def inland36(c, t, k=0.0):
    """Forty miles from the ocean: hills, a road, trees."""
    P = TOD36['night']
    def f(c):
        R = random.Random(17); sky36(c, P, 1560, 1240, 77, n=220); c.translate(240, 220)
        for y, am, col, ph in ((900, 46, '20386E', 0), (960, 38, '1B3462', 2), (1040, 30, '1F4A62', 4)):
            c.new_path(); c.move_to(-260, 2200); [c.line_to(x, y - am * math.sin(x * .0052 + ph) - am * .4 * math.sin(x * .013 + ph)) for x in range(-260, 1341, 20)]; c.line_to(1340, 2200); c.close_path(); fillc(c, col)
            for _ in range(16 if y < 1000 else 7): x = R.uniform(-220, 1300); s = R.uniform(60, 110) * (1 + (y - 900) / 160); pine(c, x, y - am * math.sin(x * .0052 + ph) - am * .4 * math.sin(x * .013 + ph) + 8, s, mix(rgb(col), (.02, .04, .14), .45), R.randrange(99))
        path(c, ('M', -260, 1160), ('C', 200, 1090, 760, 1080, 1340, 1150), ('L', 1340, 2300), ('L', -260, 2300), 'Z'); lgrad(c, 0, 1090, 0, 1950, ((0, '2B6470'), (.4, '1E4A5E'), (1, '122E48'))); c.fill()
        path(c, ('M', 1340, 1330), ('C', 900, 1330, 500, 1400, 300, 1560), ('C', 180, 1680, 60, 1900, 20, 2160), ('L', 560, 2160), ('C', 600, 1860, 760, 1640, 960, 1540), ('C', 1100, 1480, 1240, 1460, 1340, 1460), 'Z'); fillc(c, '5B6AA8'); path(c, ('M', 1340, 1392), ('C', 960, 1400, 660, 1470, 520, 1640), ('C', 420, 1780, 330, 1960, 300, 2160)); c.set_dash([70, 50]); c.set_line_width(12); c.set_source_rgba(*rgb('E6EAFF'), .7); c.stroke(); c.set_dash([])
        for _ in range(150): x, y = R.uniform(-240, 1320), 1140 + 800 * R.random() ** 1.3; h_ = 10 + 34 * (y - 1130) / 800; line(c, [(x, y), (x + R.uniform(-8, 8), y - h_)], 3 + 4 * (y - 1130) / 800, rgb('3E8288'), .55)
    put36(c, once36(('inland',), 1560, 2360, f), -240, -220); return P
def roadsign36(c, x, y, s, lit=.95, k=1.0, tilt=0.0):
    """OCEAN 40 MILES."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); [(line(c, [(a, 0), (a, -.90)], .070, ink), line(c, [(a, 0), (a, -.90)], .034, mt('C9D2E6', lit))) for a in (-.30, .30)]; rr(c, -.72, -1.20, 1.44, .62, .07); fill_stroke(c, mt('2F9E6A', lit), .035, ink); rr(c, -.675, -1.155, 1.35, .53, .05); c.set_source_rgb(*mt('FFFFFF', lit)); c.set_line_width(.022); c.stroke(); text(c, 'OCEAN', -.17, -.90, .22, mt('FFFFFF', lit)); text(c, '40 MILES', -.12, -.69, .17, mt('FFFFFF', lit)); line(c, [(.36, -.90), (.58, -.90)], .055, mt('FFFFFF', lit)); poly(c, [(.50, -1.0), (.64, -.90), (.50, -.80)]); fillc(c, mt('FFFFFF', lit)); c.restore()
def _bedroom(c):
    P = TOD36['night']; w, h = 1560, 2360; c.translate(240, 220); c.rectangle(-240, -220, w, h); lgrad(c, -100, 0, 1200, 1200, ((0, '3A3478'), (.6, '5A54A6'), (1, '4A4390'))); c.fill(); R = random.Random(2)
    for j in range(9):
        for i in range(11): x, y = -220 + 150 * i + 75 * (j % 2), 300 + 118 * j; c.new_path(); c.arc(x, y, 15, 0, 7); fillc(c, '7F79CE', .55); c.new_path(); c.arc(x + 7, y - 5, 13, 0, 7); fillc(c, '4F489A')
    rr(c, 92, 470, 470, 1000, 235); c.save(); c.clip(); c.save(); c.translate(-240, -220); sky36(c, P, 1560, 1240, 36); c.restore(); c.rectangle(-240, 968, w, 500); lgrad(c, 0, 968, 0, 1300, ((0, P['sea'][0]), (.25, P['sea'][1]), (1, P['sea'][2]))); c.fill(); crag36(c, [(120, 990), (190, 930), (330, 910), (470, 940), (600, 990)], '16204E', R, 5); c.restore(); rr(c, 92, 470, 470, 1000, 235); c.set_source_rgb(*mink(.8)); c.set_line_width(56); c.stroke_preserve(); c.set_source_rgb(*mt('FFF6E9', .82)); c.set_line_width(34); c.stroke()
    c.rectangle(-240, 150, w, 64); fillc(c, '2A2560'); c.rectangle(-240, -220, w, 400); fillc(c, '14113A'); c.save(); c.translate(960, 560); c.rotate(.05); rrect_(c, -110, -90, 220, 180, 10, mt('EFC46A', .85), 11, mink(.85)); rr(c, -88, -68, 176, 136, 4); lgrad(c, 0, -68, 0, 68, ((0, 'F6B48A'), (.55, 'FFE0A0'), (.56, '4E9CC0'), (1, '2A6A9C'))); c.fill(); c.restore(); line(c, [(700, 214), (700, 330)], 10, mink(.8)); poly(c, [(668, 330), (732, 330), (780, 410), (620, 410)]); fill_stroke(c, mt('E8705A', .7), 11, mink(.8))
def bedroom36(c, t): put36(c, once36(('bed',), 1560, 2360, _bedroom), -240, -220); return TOD36['night']
def bed36(c, x, y, w, lit=.92):
    """His bed from the side: the top of the mattress at y, its left end at x."""
    ink = mink(lit); q = lambda v: mt(v, lit); [(rr(c, a, y - h_, 34, h_ + 420, 12), fill_stroke(c, q('B98A66'), 11, ink)) for a, h_ in ((x - 34, 40), (x + w, 250))]; rr(c, x + w - 260, y - 214, 262, 130, 20); fill_stroke(c, q('B98A66'), 11, ink); rr(c, x - 6, y, w + 12, 96, 30); fill_stroke(c, q('FFFFFF'), 11, ink); rr(c, x - 6, y + 52, w + 12, 240, 16); fill_stroke(c, q('E8705A'), 11, ink); [(rr(c, x + 30 + 118 * i, y + 78, 84, 84, 10), fillc(c, q(('FFC23D', 'F4E9DC', '6FC8C0')[i % 3]))) for i in range(int(w / 118))]; rr(c, x + w - 220, y - 62, 190, 74, 34); fill_stroke(c, q('F2F4FF'), 10, ink)

# ---------------- its face ----------------
def ohead36(c, x, y, r, t=0.0, face=-1, look=(0, 0), ear=0.0, blink=0.0, moon=0.0, back=0.0, tilt=0.0, happy=0.0, a=1.0):
    """The head of the piece of ocean, from near. face: where its nose points; ear: 0 hangs, 1 up; moon: how clearly one sees his face in its eyes; back: 1 from behind."""
    q = AQ; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r * face, r); c.set_line_join(cairo.LINE_JOIN_ROUND); wb = .02 * math.sin(t * 6)
    def skull(): path(c, ('M', -.62, .92), ('C', -.92, .50, -1.02, -.20, -.72, -.62), ('C', -.40, -1.04 + wb, .30, -1.06 - wb, .66, -.66), ('C', .84, -.44, .90, -.24, 1.06, -.06), ('C', 1.26, .12, 1.22, .44, .96, .54), ('C', .72, .64, .60, .62, .46, .92))
    skull(); lgrad(c, 0, -1.0, 0, .92, ((0, mix(q['top'], (1, 1, 1), .18), a), (.55, q['top'], a), (.80, mix(q['top'], q['mid'], .5), a), (1, q['mid'], 0))); c.fill(); c.save(); skull(); c.clip(); glow(c, .5, -.2, 1.1, rgb('CFFFF8'), .5); R = random.Random(6)
    for i in range(16): v = (t * R.uniform(.12, .3) + R.random()) % 1; c.new_path(); c.arc(R.uniform(-.8, .8), .9 - 1.8 * v, R.uniform(.018, .05), 0, 7); c.set_source_rgba(1, 1, 1, .55 * min(1, (1 - v) * 4)); c.fill()
    [(path(c, ('M', -.86 + .05 * i, .60 - .30 * i), ('C', -.4, .30 - .30 * i, .1, .48 - .30 * i, .7, .30 - .30 * i)), c.set_source_rgba(*q['edge'], .32), c.set_line_width(.035), c.stroke()) for i in range(3)]; c.restore()
    for w_, al in ((.16, .14), (.060, 1)): skull(); c.set_line_width(w_); c.set_source_rgba(*q['edge'], al * a); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if back < .5:
        for k, dx in ((0, .14), (1, .62)):
            ex, ey = dx + look[0] * .05 * face, -.16 + look[1] * .05
            if blink > .5 or happy > .5: c.new_path(); (c.arc(ex, ey + .06, .15, math.pi * 1.1, math.pi * 1.9) if happy > .5 else c.arc(ex, ey - .05, .15, math.pi * .15, math.pi * .85)); c.set_source_rgb(*rgb('0B2A5C')); c.set_line_width(.075); c.stroke(); continue
            oval(c, ex, ey, .155 - .02 * k, .205); fillc(c, '0B2A5C')
            if moon > .02: c.new_path(); c.arc(ex + .02 + .05 * look[0] * face, ey - .01, .095, 0, 7); fillc(c, 'F1F3FF', moon); [(c.new_path(), c.arc(ex + dx_, ey + dy_, .022, 0, 7), fillc(c, 'B7C1F1', moon)) for dx_, dy_ in ((-.02, -.04), (.05, .02))]
            else: c.new_path(); c.arc(ex + .05, ey - .08, .055, 0, 7); fillc(c, (1, 1, 1))
        oval(c, 1.06, .08, .13, .10, .3); fillc(c, '0B2A5C'); oval(c, 1.05, .045, .045, .022, .3); fillc(c, (1, 1, 1), .8); c.new_path(); c.arc(.78, .24, .22, .12 * math.pi, .62 * math.pi); c.set_source_rgb(*rgb('0B2A5C')); c.set_line_width(.05); c.stroke()
    for k in ((0,) if back < .5 else (-1, 1)):      # ears of foam
        c.save(); c.translate(-.34 if k == 0 else k * .48, -.70); c.rotate(((.95 - 1.55 * ear) + .10 * math.sin(t * 5)) * (1 if k <= 0 else -1)); path(c, ('M', .20, -.06), ('C', .06, -.30, -.40, -.40, -.62, -.18), ('C', -.84, .06, -.74, .40, -.50, .40), ('C', -.30, .40, -.26, .22, -.06, .20), ('C', .10, .18, .24, .10, .20, -.06), 'Z'); fillc(c, q['edge']); path(c, ('M', .20, -.06), ('C', .06, -.30, -.40, -.40, -.62, -.18), ('C', -.84, .06, -.74, .40, -.50, .40), ('C', -.30, .40, -.26, .22, -.06, .20), ('C', .10, .18, .24, .10, .20, -.06), 'Z'); c.set_source_rgba(*q['mid'], .55); c.set_line_width(.045); c.stroke(); [(c.new_path(), c.arc(-.36 + .16 * j, -.04 + .10 * (j % 2), .055, 0, 7), fillc(c, q['top'], .7)) for j in range(3)]; c.restore()
    c.restore()
def ocean36(c, t, foot, head, r, face=-1, bend=(0, 0), w0=2.0, seed=3, a=1.0, **k):
    """Neck and head: the ocean looks at something. foot: where it comes out of the water; head: the middle of its head; bend: pulls the neck to the side."""
    fx, fy = foot; hx, hy = head; m = (lerp(fx, hx, .45) + bend[0], lerp(fy, hy, .5) + bend[1]); neck36(c, t, [(fx, fy + r * .6, r * w0), (lerp(fx, m[0], .5), lerp(fy, m[1], .45), r * (w0 * .62 + .2)), (m[0], m[1], r * .98), (hx - face * r * .16, hy + r * .55, r * .74)], a, seed, drip=False); ohead36(c, hx, hy, r, t, face, a=a, **k)
def bucket36(c, x, y, s, rot=0.0, lit=.9, crush=0.0):
    """His red bucket."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * (1 - .45 * crush)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.arc(0, -.42, .46, math.pi * 1.08, math.pi * 1.92); c.set_source_rgb(*ink); c.set_line_width(.07); c.stroke(); path(c, ('M', -.46, -.46), ('L', .46, -.46), ('L', .34, .44), ('C', .2, .52, -.2, .52, -.34, .44), 'Z'); fill_stroke(c, q('F0463C'), .07, ink); oval(c, 0, -.46, .46, .13); fill_stroke(c, q('A82A34'), .07, ink); path(c, ('M', -.25, -.20), ('L', -.18, .32)); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(.07); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); star36(c, .08, .06, .17, 'FFD24A', .2, lit); c.restore()
def goggles36(c, x, y, r, k=1.0, face=1):
    """Swimming goggles, on his eyes (k 1) or pushed up on his cap (k 0)."""
    yy = y + lerp(-r * .98, r * .06, k); line(c, [(x - r * .98, yy - r * .02), (x + r * .98, yy - r * .02)], r * .17, INK); line(c, [(x - r * .96, yy - r * .02), (x + r * .96, yy - r * .02)], r * .08, rgb('FF7AA8'))
    for j in (-1, 1): oval(c, x + j * r * .38, yy, r * .34, r * .28); fill_stroke(c, rgb('9BE8F6'), r * .12); oval(c, x + j * r * .38 - r * .10, yy - r * .09, r * .11, r * .06, -.4); fillc(c, (1, 1, 1), .9)
