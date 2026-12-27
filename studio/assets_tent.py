"""Set pieces for Night 30: a blizzard with a tent under it. The snow cut open from the surface down to the tent (any depth, any number of tents), a dome tent from outside, cut open and from inside, a roof that is cloth and shows what lies on it (`cloth30`),
him in his sleeping bag, a stove, a vent, a handbook with ticks, a ski pole with the ribbon, a shaft dug straight up with a ruler, a floor with a zipper, and everybody who has camped on top of him: Doug, a lady who knits, two brothers, a man and his goat, a yeti, two friends with cards.
The snow is blue and every tent is a lamp of its own colour, so one always knows whose it is."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_camp import BAG, BAG_D, BAG_L
from runstory import bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
def col_(v): return rgb(v) if isinstance(v, str) else v
YEL, GRN, PNK, SKY, LIM, RED_, VIO = 'F4B93A', '3FB27F', 'EE7FA6', '4FA6E8', 'B7CC45', 'E4574B', '9A78E0'      # the tents, from the bottom up
FT = 210                    # one foot of snow, in pixels, for the ruler

# ---------------- the snow, cut open ----------------
def snowcol30(d, dawn=0.0):
    """Colour of the snow at depth d (pixels below the surface)."""
    K = [(0, 'C4D2FC'), (120, '94A9EE'), (420, '6478CC'), (1100, '43549E'), (2600, '2C3A7C'), (9000, '1E2A64')]; D = [(0, 'FFF1E2'), (120, 'FBD3CF'), (420, 'D2A9D6'), (1100, '9A8ED2'), (2600, '5F68B4'), (9000, '2C3A7C')]
    def at(T):
        for (a, x), (b, y) in zip(T, T[1:]):
            if d <= b: return mix(rgb(x), rgb(y), clamp((d - a) / (b - a)))
        return rgb(T[-1][1])
    return mix(at(K), at(D), dawn)
def surf30(x, seed=0.0, amp=1.0): return amp * (16 * math.sin(x / 190 + seed) + 9 * math.sin(x / 71 + 2 + seed * 2) + 26 * math.sin(x / 520 + 1 + seed))
def snowcut30(c, top, y0=-300, y1=H + 300, dawn=0.0, x0=-300, x1=W + 300, dust=1.0, rim=True):
    """The body of the snow. top: where the surface is on the picture; everything below is painted, colour by depth, with old layers and things that glitter."""
    a = max(y0, top - 60); c.save(); c.new_path(); c.move_to(x0, y1); c.line_to(x0, top + surf30(x0)); [c.line_to(x, top + surf30(x)) for x in range(int(x0), int(x1) + 21, 20)]; c.line_to(x1, y1); c.close_path(); c.clip()
    g = cairo.LinearGradient(0, a, 0, y1); n = 10; [g.add_color_stop_rgb(i / n, *snowcol30(lerp(a, y1, i / n) - top, dawn)) for i in range(n + 1)]; c.set_source(g); c.rectangle(x0, a, x1 - x0, y1 - a); c.fill()
    B = 260
    for b in range(int((a - top) // B), int((y1 - top) // B) + 1):      # one band of 260 pixels at a time, always the same for the same depth
        if b < 0: continue
        R = random.Random(b * 71 + 5); yb = top + b * B; base = snowcol30(b * B + 130, dawn)
        for i in range(2): y = yb + R.uniform(20, 240); s_, ph = R.uniform(260, 420), R.uniform(0, 6); line(c, [(x, y + 11 * math.sin(x / s_ * 2 + ph) + 5 * math.sin(x / 90 + ph)) for x in range(int(x0), int(x1) + 41, 40)], R.uniform(5, 13), mix(base, (1, 1, 1), .22), .34); line(c, [(x, y + 15 + 11 * math.sin(x / s_ * 2 + ph) + 5 * math.sin(x / 90 + ph)) for x in range(int(x0), int(x1) + 41, 40)], R.uniform(5, 10), mix(base, INK, .30), .30)
        for i in range(int(30 * dust)): x, y, q = R.uniform(x0, x1), yb + R.uniform(0, B), R.uniform(1.6, 5.2); c.new_path(); c.arc(x, y, q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, R.uniform(.14, .55)); c.fill()
        for i in range(3): x, y, q = R.uniform(x0, x1), yb + R.uniform(0, B), R.uniform(12, 30); oval(c, x, y, q * 1.5, q, R.uniform(-.4, .4)); fillc(c, mix(base, (1, 1, 1), .16), .5)
    c.restore()
    if rim: P = [(x, top + surf30(x)) for x in range(int(x0), int(x1) + 21, 20)]; line(c, [(x, y + 12) for x, y in P], 20, mix(rgb('EAF0FF'), rgb('FFF8EC'), dawn), .95); line(c, P, 9, INK)
STORM30 = [('070B26', 0), ('141C48', .35), ('2C3B7A', .75), ('4A5CA2', 1)]
def stormsky30(c, t, y1=H, gale=1.0, a=1.0, lit=0.0, layers=(0, 1, 2)):
    """The blizzard itself: a dark sky and snow that flies sideways."""
    c.rectangle(-400, -400, W + 800, y1 + 420); g = cairo.LinearGradient(0, -100, 0, y1); [g.add_color_stop_rgb(p, *mix(rgb(q), (1, 1, 1), .10 * lit)) for q, p in STORM30]; c.set_source(g); c.fill(); streaks30(c, t, 0, y1, gale, a); c.save(); c.rectangle(-400, -400, W + 800, y1 + 400); c.clip(); snow(c, t, 1.25 * gale, .55, .85 * a, layers); c.restore()
def streaks30(c, t, y0, y1, gale=1.0, a=1.0, n=26, seed=3, col=(.86, .91, 1)):
    R = random.Random(seed)
    for i in range(n): y = R.uniform(y0, y1); L_ = R.uniform(240, 620); v = R.uniform(1500, 2600) * gale; x = W + 400 - (R.uniform(0, 2400) + t * v) % 2400; b = R.uniform(-16, 16); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 20 + b, x + L_ * .7, y + 24 + b, x + L_, y + 4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(R.uniform(3, 9)); c.set_source_rgba(*col, a * R.uniform(.07, .24)); c.stroke()

# ---------------- a dome tent, cut open ----------------
def roofpts30(w, h, press=0.0, sag=0.0, wob=0.0, n=44):
    """The skin of a dome from the left foot over the top to the right foot. press: how flat it is; sag: how far the middle hangs down."""
    P = []; e = lerp(.86, .52, press)
    for i in range(n + 1): a = math.pi * (1 - i / n); X = w / 2 * math.copysign(abs(math.cos(a)) ** lerp(.80, .62, press), math.cos(a)); Y = -h * math.sin(a) ** e; k = math.exp(-(X / (w * .30)) ** 2); P.append((X, Y + sag * h * k + wob * 6 * math.sin(X / 60)))
    return P
def dome30(c, x, y, w, h, col, t=0.0, press=0.0, sag=0.0, lit=1.0, who=None, lamp=(0, -.62), glow_=1.0, floor=True, poles=True, over=None):
    """A dome tent with its front wall taken off. x, y: middle of the floor. who(c): draws what is inside, with 0,0 in the middle of the floor. over(c): on top of everything, not clipped."""
    C = col_(col); P = roofpts30(w, h, press, sag); c.save(); c.translate(x, y)
    if glow_ > .02: soft(c, 0, -h * .45, w * .92, h * 1.15, mix(C, SUN_L, .45), .62 * glow_ * lit)
    poly(c, P); lx, ly = lamp[0] * w, lamp[1] * h; g = cairo.RadialGradient(lx, ly, 20, lx, ly, w * .72); hi, md, lo = mix(mix(C, (1, 1, .86), .62), INK, .85 * (1 - lit)), mix(C, INK, .10 + .70 * (1 - lit)), mix(C, INK, .46 + .42 * (1 - lit)); g.add_color_stop_rgb(0, *hi); g.add_color_stop_rgb(.45, *md); g.add_color_stop_rgb(1, *lo); c.set_source(g); c.fill()
    c.save(); poly(c, P); c.clip()
    if poles:
        for k in (-1, 1): c.new_path(); c.move_to(k * w * .47, 0); c.curve_to(k * w * .42, -h * .75, k * w * .10, -h * (1.02 - sag), -k * w * .22, -h * (.98 - sag * .8)); c.set_source_rgba(*INK, .30); c.set_line_width(w * .013); c.stroke()
    if floor: c.rectangle(-w, -h * .075, 2 * w, h); fillc(c, mix(C, INK, .62)); line(c, [(-w / 2, -h * .075), (w / 2, -h * .075)], w * .008, INK, .8)
    if who: who(c)
    c.restore(); poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(w * .036); c.stroke_preserve(); c.set_source_rgb(*mix(mix(C, (1, 1, 1), .22), INK, .5 * (1 - lit))); c.set_line_width(w * .014); c.stroke()
    if over: over(c)
    c.restore()
def led30(c, x, y, s, lit=1.0):
    """A lantern that runs on batteries, and one sees that it does: light bars instead of a flame, and a battery on its foot. (Nothing that burns fuel belongs in a tent, says the CDC, and this film says it too.)"""
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path(); c.arc(0, -.50, .24, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.09); c.stroke(); rr(c, -.27, -.42, .54, .62, .10); fill_stroke(c, mix(rgb('55608F'), rgb('FFFBE6'), lit), .085)
    for k in (-1, 0, 1): rr(c, k * .155 - .045, -.33, .09, .42, .045); c.set_source_rgb(*mix(rgb('6A76A6'), rgb('FFD45A'), lit)); c.fill()
    rr(c, -.25, -.53, .50, .15, .06); fill_stroke(c, TEAL, .08); rr(c, -.34, .16, .68, .30, .07); fill_stroke(c, TEAL, .085); rr(c, -.17, .235, .30, .15, .03); fill_stroke(c, PAPER, .035); rr(c, .13, .275, .05, .07, .01); c.set_source_rgb(*INK); c.fill(); rr(c, -.145, .26, .17, .10, .015); c.set_source_rgb(*rgb('39C46D')); c.fill(); c.restore()
def lamp30(c, x, y, s, t=0.0, lit=1.0, cord=300):
    """The lantern on its string."""
    a = .07 * math.sin(t * 1.7); c.save(); c.translate(x, y); c.rotate(a); line(c, [(0, -s * .72), (0, -s * .72 - cord)], s * .05, INK); (glow(c, 0, 0, s * 3.6, SUN, .55 * lit), glow(c, 0, 0, s * 1.4, SUN_L, .8 * lit)) if lit > .02 else None; c.restore(); c.save(); c.translate(x, y); c.rotate(a); led30(c, 0, 0, s, lit); c.restore()

# ---------------- the tent from outside ----------------
def tentout30(c, x, y, s, t=0.0, col=YEL, lit=.7, glow_=.6, bury=0.0, flap=0.0, tod='night', open_=0.0):
    """A dome tent, door to us. x, y: ground under the middle; s: width. bury: 0 stands free, 1 only the top still shows."""
    C = mt(col, lit); ink = mink(lit); h = s * .62; sn = rgb('AFC0F6') if tod == 'night' else rgb('FFF0E4'); sd = rgb('6C80D2') if tod == 'night' else rgb('E2B4D0'); c.save(); c.translate(x, y); fl = [(X + flap * s * .012 * math.sin(t * 23 + X * .02), Y + flap * s * .010 * math.sin(t * 29 + X * .03)) for X, Y in roofpts30(s, h, .08, .02)]
    if glow_ > .02: glow(c, 0, -h * .45, s * .95, SUN, .50 * glow_)
    poly(c, fl); g = cairo.RadialGradient(0, -h * .34, s * .04, 0, -h * .34, s * .62); g.add_color_stop_rgb(0, *mix(C, rgb('FFF0B4'), .78 * glow_)); g.add_color_stop_rgb(.55, *mix(C, rgb('FFC85A'), .30 * glow_)); g.add_color_stop_rgb(1, *mix(C, INK, .30)); c.set_source(g); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(s * .022); c.stroke()
    for k in (-1, 1): c.new_path(); c.move_to(k * s * .40, 0); c.curve_to(k * s * .36, -h * .62, k * s * .12, -h * 1.0, -k * s * .16, -h * .95); c.set_source_rgb(*ink); c.set_line_width(s * .017); c.stroke()
    def door(): c.new_path(); c.move_to(-s * .17, -s * .004); c.curve_to(-s * .18, -h * .40, -s * .10, -h * .66, 0, -h * .67); c.curve_to(s * .10, -h * .66, s * .18, -h * .40, s * .17, -s * .004); c.close_path()
    door(); c.set_source_rgba(*mix(rgb('2A2348'), rgb('FFD27A'), .72 * glow_), 1 if open_ > .1 else .30); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(s * .014); c.stroke()
    if bury > .01:
        b = h * bury; Q = [(X, -b * (.55 + .45 * math.cos(X / (s * .62) * 1.35)) - s * .03 * math.sin(X / (s * .11) + 1) - s * .02) for X in [s * (-.78 + 1.56 * i / 30) for i in range(31)]]; e = .16 * s; poly(c, Q + [(s * .78, e), (-s * .78, e)]); g = cairo.LinearGradient(0, -b, 0, e); [g.add_color_stop_rgba(p_, *q_, a_) for p_, q_, a_ in ((0, sn, 1), (clamp(b / (b + e)), mix(sn, sd, .55), 1), (1, sd, 0))]; c.set_source(g); c.fill(); line(c, Q[3:-3], s * .016, ink)
    c.restore()
def cap30(c, x, y, s, lit=.8, tod='night'):
    """Snow on the top of a tent."""
    sn = rgb('CBD7FF') if tod == 'night' else rgb('FFF6EC'); path(c, ('M', x - s * .30, y + s * .05), ('C', x - s * .24, y - s * .10, x - s * .10, y - s * .13, x, y - s * .12), ('C', x + s * .12, y - s * .13, x + s * .24, y - s * .09, x + s * .30, y + s * .05), ('C', x + s * .22, y + s * .10, x + s * .16, y + s * .02, x + s * .08, y + s * .06), ('C', x, y + s * .10, x - s * .08, y + s * .02, x - s * .16, y + s * .07), ('C', x - s * .22, y + s * .11, x - s * .27, y + s * .08, x - s * .30, y + s * .05), 'Z'); fill_stroke(c, sn, s * .020, mink(lit))

# ---------------- the roof from below ----------------
def cloth30(bumps=(), base=430, sag=0.0, tight=.55, sm=30, x0=-120, x1=W + 120, st=12, mid=540, wide=430):
    """A cloth with things lying on it, seen from below, as (x, y) points. bumps: (x, y, r) balls that press down. tight: 0 it hugs them, 1 it is stretched from one to the next. Returns points; the bigger y, the lower it hangs."""
    xs = np.arange(x0, x1 + 1, st, dtype=float); raw = base + sag * np.exp(-((xs - mid) / wide) ** 2)
    for bx, by, br in bumps: d = br * br - (xs - bx) ** 2; raw = np.maximum(raw, np.where(d > 0, by + np.sqrt(np.maximum(d, 0)), -1e9))
    hull = []                                                # the cloth pulled tight from wall to wall over everything (upper hull, y grows downward)
    for p in zip(xs, raw):
        while len(hull) > 1 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= 0: hull.pop()
        hull.append(p)
    tgt = np.interp(xs, [q[0] for q in hull], [q[1] for q in hull]); y = raw + (tgt - raw) * tight; k = np.exp(-.5 * (np.arange(-4 * sm // st, 4 * sm // st + 1) * st / sm) ** 2); k /= k.sum(); m = len(k) // 2; y = np.convolve(np.pad(y, m, 'edge'), k, 'valid'); return list(zip(xs.tolist(), y.tolist()))
def yat30(roof, x):
    """How low the roof hangs at x."""
    return float(np.interp(x, [q[0] for q in roof], [q[1] for q in roof]))
def _put30(c, rgba, x, y, z):
    """Paint an array (height, width, 4: r g b a, 0..1) at x, y, each of its cells z pixels wide."""
    a = np.clip(rgba[..., 3:4], 0, 1); A = np.zeros(rgba.shape, np.uint8); A[..., 0:3] = (np.clip(rgba[..., 2::-1], 0, 1) * a * 255).astype(np.uint8); A[..., 3] = (a[..., 0] * 255).astype(np.uint8); A = np.ascontiguousarray(A); s = cairo.ImageSurface.create_for_data(memoryview(A.reshape(-1)), cairo.FORMAT_ARGB32, A.shape[1], A.shape[0], A.shape[1] * 4)
    c.save(); c.translate(x, y); c.scale(z, z); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(0, 0, A.shape[1], A.shape[0]); c.fill(); c.restore()
def relief30(c, caps, box=(-60, 100, 1140, 1000), light=(.55, .55, .62), k=1.0, z=5, blur=9.0, steep=1.0, warm=(1, .90, .62), dark=(.05, .06, .20), line_=.55):
    """Things that press through a cloth, as light and shade. caps: (x1, y1, r1, x2, y2, r2, height) in picture coordinates, as thick lines with round ends. light: where the light comes from (x right, y down, out of the cloth). line_: a soft ink line round everything."""
    x0, y0, x1, y1 = box; X, Y = np.meshgrid(np.arange(x0, x1, z, dtype=np.float32), np.arange(y0, y1, z, dtype=np.float32)); Z = np.zeros_like(X)
    for ax, ay, ar, bx, by, br, h in caps:
        dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy + 1e-6; u = np.clip(((X - ax) * dx + (Y - ay) * dy) / L2, 0, 1); d = np.hypot(X - ax - u * dx, Y - ay - u * dy); r = ar + (br - ar) * u; v = h * r * np.sqrt(np.clip(1 - (d / r) ** 2, 0, 1)); Z = np.maximum(Z, v) + np.minimum(Z, v) * .10
    Z = cv2.GaussianBlur(Z, (0, 0), blur / z); gy, gx = np.gradient(Z, z); gx, gy = gx * steep, gy * steep; n = np.sqrt(gx * gx + gy * gy + 1); L_ = np.array(light, float); L_ = L_ / np.linalg.norm(L_); sh = (-gx * L_[0] - gy * L_[1] + L_[2]) / n - L_[2]; out = np.zeros(Z.shape + (4,), np.float32); hi, lo = np.clip(sh, 0, 1), np.clip(-sh, 0, 1); sl = np.clip((1 - 1 / n) * 1.5, 0, 1); a = np.clip(hi * 2.25 + lo * 1.30, 0, .97) * k; w = (hi / (hi + lo + 1e-6))[..., None]; out[..., :3] = np.array(warm) * w + np.array(dark) * (1 - w); out[..., 3] = a
    if line_ > 0: m = np.clip((sl - .30) * 1.8, 0, 1) * line_ * (lo > hi * .25); out[..., :3] = out[..., :3] * (1 - m[..., None]) + np.array(INK) * m[..., None]; out[..., 3] = np.maximum(out[..., 3], m * k)
    _put30(c, out, x0, y0, z)
def lie30(x, y, s, pose=0.0, br=0.0, rot=0.0, h=.50):
    """Somebody who lies on the roof, seen from below, for relief30: a big head with a night cap, a round belly, short legs. x, y: his belly; s: his length; pose: 0 on his back with his arms up, 1 on his side with his knees drawn up, 2 on his belly with one leg out; br: 0..1 his breath."""
    A = dict(hd=(0, -.33), c1=(-.06, -.46), c2=(.20, -.50), sl=(-.13, -.12), sr=(.13, -.12), el=(-.29, -.16), er=(.29, -.15), hl=(-.31, -.33), hr=(.32, -.32), bl=(0, .03), kl=(-.11, .25), kr=(.11, .25), fl=(-.15, .43), fr=(.15, .43))
    B = dict(hd=(.05, -.33), c1=(.02, -.47), c2=(-.20, -.42), sl=(.02, -.12), sr=(.10, -.10), el=(.24, -.05), er=(.28, .00), hl=(.36, -.17), hr=(.37, -.09), bl=(.02, .04), kl=(.23, .14), kr=(.25, .22), fl=(.10, .33), fr=(.13, .41))
    D = dict(hd=(-.03, -.33), c1=(.03, -.47), c2=(-.24, -.52), sl=(-.13, -.11), sr=(.12, -.12), el=(-.29, -.05), er=(.28, -.20), hl=(-.36, -.20), hr=(.20, -.36), bl=(0, .04), kl=(-.26, .16), kr=(.09, .27), fl=(-.23, .36), fr=(.12, .46))
    P, Q, k = (A, B, pose) if pose <= 1 else (B, D, pose - 1); co, si = math.cos(rot), math.sin(rot)
    def at(n): u, v = lerp(P[n][0], Q[n][0], k), lerp(P[n][1], Q[n][1], k); return x + s * (u * co - v * si), y + s * (u * si + v * co)
    b = 1 + .10 * br; cap = lambda m, n, r1, r2, z_: (*at(m), r1 * s, *at(n), r2 * s, z_)
    return [cap('hd', 'hd', .150, .150, h), cap('hd', 'c1', .135, .085, h * .9), cap('c1', 'c2', .080, .036, h), cap('c2', 'c2', .052, .052, h * 1.2), cap('bl', 'bl', .190 * b, .190 * b, h * (.80 + .30 * br)), cap('sl', 'sr', .080, .080, h * .8), cap('sl', 'el', .062, .056, h), cap('el', 'hl', .054, .064, h), cap('sr', 'er', .062, .056, h), cap('er', 'hr', .054, .064, h), cap('bl', 'kl', .092, .076, h), cap('kl', 'fl', .072, .070, h), cap('bl', 'kr', .092, .076, h), cap('kr', 'fr', .072, .070, h)]
def foot30(x, y, s, t=0.0, wig=1.0, h=.50, rot=0.0):
    """The sole of a foot for relief30, toes down. x, y: the ball of the foot; s: its length."""
    co, si = math.cos(rot), math.sin(rot); at = lambda u, v: (x + s * (u * co - v * si), y + s * (u * si + v * co)); cap = lambda a, b, r1, r2, z: (*at(*a), r1 * s, *at(*b), r2 * s, z); T = []
    for i, (u, v, r, l) in enumerate(((-.185, .225, .088, .070), (-.045, .262, .058, .058), (.062, .246, .052, .050), (.155, .208, .047, .042), (.236, .152, .043, .032))): z = wig * math.sin(t * 10 - i * .9); T.append(cap((u, v), (u + .006 * z, v + l + .024 * z), r, r * (1 + .10 * z), h * (1.15 + .30 * z)))
    return [cap((.03, -.62), (.03, -.52), .185, .190, h), cap((.04, -.44), (.045, -.08), .186, .200, h * .92), cap((-.09, .015), (.125, -.010), .185, .168, h)] + T
def inside30(c, t, roof, lit=1.0, col=YEL, lampx=820, dark='1A2250', floor=1560, door=True, shake_=0.0, lampon=True, wall=True, cold=0.0, things=None, relief=None, glare=1.0, cord=128):
    """Inside a dome tent: the far wall, the poles, the lantern, and the roof over us with whatever lies on it. roof: points from cloth30; relief: a function(c) that paints on the roof; things(c): what stands on the floor behind him."""
    C = col_(col); L_ = clamp(lit); lx, ly = lampx, yat30(roof, lampx) + cord; jx = shake_ * 9 * math.sin(t * 41); jy = shake_ * 7 * math.sin(t * 37 + 1); c.save(); c.translate(jx, jy)
    c.rectangle(-400, -400, W + 800, H + 800); g = cairo.RadialGradient(lx, ly, 40, lx, ly, 1250); g.add_color_stop_rgb(0, *mix(mix(C, (1, 1, .84), .50), rgb(dark), .80 * (1 - L_))); g.add_color_stop_rgb(.38, *mix(mix(C, rgb('B06A2A'), .22), rgb(dark), .10 + .75 * (1 - L_))); g.add_color_stop_rgb(1, *mix(mix(C, rgb(dark), .62), rgb(dark), .8 * (1 - L_))); c.set_source(g); c.fill()
    if wall:
        for k in (-1, 1): c.new_path(); c.move_to(540 + k * 640, floor + 40); c.curve_to(540 + k * 560, 900, 540 + k * 330, 420, 540 - k * 200, 180); c.set_source_rgba(*INK, .42); c.set_line_width(22); c.stroke_preserve(); c.set_source_rgba(*mix(rgb('C9D0EE'), rgb(dark), .3 + .4 * (1 - L_)), .8); c.set_line_width(9); c.stroke()
        for i, x in enumerate((90, 300, 780, 990)): c.new_path(); c.move_to(x, floor); c.curve_to(x + (540 - x) * .10, 1100, x + (540 - x) * .3, 700, x + (540 - x) * .6, 300); c.set_source_rgba(*INK, .13); c.set_line_width(7); c.stroke()
    if door:
        D = lambda: (c.new_path(), c.move_to(250, floor), c.curve_to(262, 1160, 380, 900, 540, 890), c.curve_to(700, 900, 818, 1160, 830, floor)); D(); c.set_source_rgba(*INK, .55); c.set_line_width(15); c.stroke(); D(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_dash([9, 9]); c.set_source_rgba(*mix(PAPER, rgb(dark), .35 + .4 * (1 - L_)), .8); c.set_line_width(6); c.stroke(); c.set_dash([])
    c.restore(); c.rectangle(-300, floor, W + 600, H); lgrad(c, 0, floor, 0, H, ((0, mix(mix(C, INK, .60), rgb(dark), .5 * (1 - L_))), (1, mix(mix(C, INK, .80), rgb(dark), .5)))); c.fill(); line(c, [(-300, floor), (W + 300, floor)], 14, INK, .85)
    if things: things(c)
    lamp30(c, lx + jx * 2, ly + jy, 150, t * (1 + 3 * shake_), L_ * glare if lampon else 0.0, 900); roofskin30(c, roof, L_, C, dark, (lx, ly), jx, jy, relief)
    if cold > .01: frost(c, 0, 0, W, H, cold)
def roofskin30(c, roof, L_, C, dark, lamp, jx=0.0, jy=0.0, relief=None, z=6):
    """The cloth over us: dark where the snow lies on it, lit from below along its edge, brighter where it is turned to the lantern."""
    R = [(x + jx, y + jy) for x, y in roof]; hi = max(y for _, y in R); x0, y0 = -60, -60; xs = np.arange(x0, W + 60, z, dtype=np.float32); ys = np.arange(y0, hi + 2 * z, z, dtype=np.float32); ry = np.interp(xs, [p[0] for p in R], [p[1] for p in R]); sl = np.gradient(ry, z); d = ry[None, :] - ys[:, None]
    lx, ly = lamp; dx, dy = lx - xs, np.maximum(40, ly + 60 - ry); q = np.sqrt(dx * dx + dy * dy); n = np.sqrt(sl * sl + 1); turn = np.clip((-sl * dx + dy) / (q * n), 0, 1) * np.clip(1.25 - q / 1500, .3, 1); warm = np.array(mix(C, (1, 1, .86), .30)); mid = np.array(mix(rgb(dark), C, .46)); deep = np.array(rgb('141B48')); e = np.exp(-np.maximum(d, 0) / 74) * (.35 + .75 * turn)[None, :] * L_; m = np.exp(-(np.maximum(d, 0) / 560) ** 1.6) * L_; out = np.zeros(d.shape + (4,), np.float32); base = deep + (mid - deep) * m[..., None]; out[..., :3] = base + (warm - base) * np.clip(e, 0, 1)[..., None]; out[..., 3] = 1
    c.save(); poly(c, [(-400, -400)] + R + [(W + 400, -400)]); c.clip(); c.rectangle(-400, -400, W + 800, 800); fillc(c, '10163C'); _put30(c, out, x0, y0, z)
    if relief: relief(c)
    c.restore(); line(c, R, 17, INK); line(c, [(x, y - 7) for x, y in R], 5, mix(mix(C, (1, 1, .86), .40), (1, 1, 1), .35), .75 * L_)

# ---------------- him in his sleeping bag ----------------
def bagfront30(c, x, y, r, k=1.0, wide=1.0, floor=2300, col=None):
    """The bag from the front, its edge at y + 1.9 r."""
    q = lambda v: mix(rgb('0E1026'), v, .30 + .70 * k); B, BD, BL = (BAG, BAG_D, BAG_L) if col is None else (col_(col), mix(col_(col), INK, .30), mix(col_(col), (1, 1, 1), .28)); a, b = r * 1.62 * wide, r * 2.05 * wide; ty = y + r * 1.98; path(c, ('M', x - b, floor), ('C', x - b * 1.03, ty + r * 3.0, x - a * 1.08, ty + r * 1.0, x - a, ty), ('L', x + a, ty), ('C', x + a * 1.08, ty + r * 1.0, x + b * 1.03, ty + r * 3.0, x + b, floor), 'Z'); fill_stroke(c, q(B), r * .12)
    for i in range(6): yy = ty + r * (.78 + .82 * i + .05 * i * i); w_ = lerp(a, b, clamp(i / 4)) * .97; c.new_path(); c.move_to(x - w_, yy + r * .06); c.curve_to(x - w_ * .4, yy + r * .24, x + w_ * .4, yy + r * .24, x + w_, yy + r * .06); c.set_source_rgba(*q(BD), .95); c.set_line_width(r * .085); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
    rr(c, x - a - r * .10, ty - r * .20, 2 * a + r * .20, r * .42, r * .2); fill_stroke(c, q(BL), r * .11)
def bagman30(c, x, y, r, t=0.0, hands=((-.80, 1.92), (.80, 1.92)), bends=(1, -1), k=1.0, wide=1.0, col=None, **face):
    """Him sitting up in his sleeping bag. hands: from the middle of his head, in units of r."""
    face.setdefault('halo', False); bust(c, x, y, r, t, hands=(None, None), pack=False, **face); bagfront30(c, x, y, r, k, wide, col=col)
    for i in (0, 1):
        if hands[i]: sleeve(c, (x + (-1, 1)[i] * r * .84, y + r * 1.72), (x + hands[i][0] * r, y + hands[i][1] * r), r, bends[i], TEAL)
def snowcap30(c, x, y, r, k=1.0, tilt=0.0):
    """Snow on his cap. x, y, r: his head."""
    if k < .03: return
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r * k, r * k); c.translate(0, (1 - k) * -.9); path(c, ('M', -1.02, -.66), ('C', -1.16, -.98, -.98, -1.34, -.70, -1.44), ('C', -.52, -1.70, -.10, -1.78, .16, -1.68), ('C', .50, -1.74, .82, -1.52, .90, -1.26), ('C', 1.12, -1.10, 1.12, -.86, 1.02, -.68), ('C', .94, -.60, .84, -.74, .74, -.86), ('C', .60, -.98, .48, -.94, .34, -1.00), ('C', .16, -1.08, -.10, -1.06, -.26, -.98), ('C', -.44, -.90, -.58, -.98, -.72, -.84), ('C', -.84, -.70, -.94, -.56, -1.02, -.66), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('EAF0FF'), .10); c.new_path(); c.move_to(-.74, -1.20); c.curve_to(-.5, -1.48, -.1, -1.56, .2, -1.50); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(.08); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def flakes30(c, t, n, x0, x1, y0, y1, seed=1, v=60, a=.8, r=6):
    """A few loose flakes that come down slowly."""
    R = random.Random(seed)
    for i in range(n): p = (R.random() + t * v / (y1 - y0) * R.uniform(.7, 1.3)) % 1; x = R.uniform(x0, x1) + 18 * math.sin(t * 1.3 + i); c.new_path(); c.arc(x, lerp(y0, y1, p), r * R.uniform(.5, 1.2), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a * math.sin(math.pi * p) ** .5); c.fill()

# ---------------- things of his ----------------
def vent30(c, x, y, r, k=1.0, plug=1.0, lit=1.0, mesh=True):
    """The round vent in the roof, from below, with snow behind the net. plug: how much of it is shut."""
    ink = mink(lit); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, '0A1030'); c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); R = random.Random(4); g = snowcol30(60)
    if plug > .95: c.rectangle(x - r, y - r, 2 * r, 2 * r); fillc(c, mix(g, (1, 1, 1), .15))
    if plug > .01: [(c.new_path(), c.arc(x + r * R.uniform(-1, 1), y + r * lerp(-1.6, R.uniform(-1, 1), plug), r * R.uniform(.30, .52), 0, 2 * math.pi), fillc(c, mix(g, (1, 1, 1), R.uniform(.05, .6)))) for _ in range(30)]
    if mesh: [(line(c, [(x - r, y - r + i * r * .22), (x + r, y - r + i * r * .22)], r * .022, INK, .55), line(c, [(x - r + i * r * .22, y - r), (x - r + i * r * .22, y + r)], r * .022, INK, .55)) for i in range(10)]
    c.restore(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(r * .30); c.stroke_preserve(); c.set_source_rgb(*mt('FFD98A', lit)); c.set_line_width(r * .14); c.stroke()
def stove30(c, x, y, s, t=0.0, on=0.0, lit=1.0):
    """A little camping stove with a pot. x, y: ground under it; s: height of all of it."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); lw = .035
    if on > .02:
        for i in range(5): h = (.13 + .05 * math.sin(t * 23 + i * 2)) * on; X = -.16 + .08 * i; path(c, ('M', X - .045, -.44), ('C', X - .06, -.44 - h * .5, X, -.44 - h * .7, X, -.44 - h), ('C', X + .02, -.44 - h * .7, X + .06, -.44 - h * .4, X + .045, -.44), 'Z'); fillc(c, '7FC4FF', .95)
        glow(c, 0, -.46, .5, rgb('6FB4FF'), .6 * on)
    rr(c, -.20, -.30, .40, .30, .05); fill_stroke(c, q('E4574B'), lw, ink); rr(c, -.07, -.42, .14, .12, .02); fill_stroke(c, q('C9D0EE'), lw, ink); [line(c, [(k * .06, -.38), (k * .27, -.44), (k * .27, -.54)], .035, ink) for k in (-1, 1)]; text(c, 'GAS', 0, -.10, .15, q(PAPER))
    path(c, ('M', -.30, -.88), ('L', .30, -.88), ('L', .27, -.60), ('C', .26, -.55, .22, -.54, .18, -.54), ('L', -.18, -.54), ('C', -.22, -.54, -.26, -.55, -.27, -.60), 'Z'); fill_stroke(c, q('9AA6CC'), lw, ink); rr(c, -.33, -.95, .66, .10, .04); fill_stroke(c, q('C9D0EE'), lw, ink); c.new_path(); c.arc(0, -.99, .045, 0, 2 * math.pi); fill_stroke(c, q('E4574B'), lw * .8, ink); line(c, [(.30, -.76), (.62, -.80)], .085, ink); line(c, [(.30, -.76), (.62, -.80)], .040, q('3A3F70')); c.restore()
def co30(c, x, y, r, t, a=1.0, word=True, seed=1):
    """A cloud of the gas that nobody can smell. It has a face, and it is very polite."""
    if a < .02: return
    R = random.Random(seed); c.push_group()
    for i in range(9): b = i / 9 * 2 * math.pi; q = r * (.50 + .10 * math.sin(t * 2 + i)); c.new_path(); c.arc(x + r * .66 * math.cos(b), y + r * .50 * math.sin(b), q, 0, 2 * math.pi); fillc(c, '8E7BC8')
    oval(c, x, y, r * .95, r * .72); fillc(c, 'A08EDA')
    if word: text(c, 'CO', x, y + r * .26, r * .74, PAPER, stroke=r * .07, stroke_col=rgb('4A3A86'))
    c.pop_group_to_source(); c.paint_with_alpha(.92 * a)
def pole30(c, x, y, L_, t=0.0, rot=0.0, lit=1.0, ribbon=1.0, wind=.8, size=.30, tails=1.0, face=1):
    """His ski pole, stuck in the snow, with the red ribbon on it. x, y: where it goes into the snow; L_: how much of it stands out."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); w = L_ * .030; line(c, [(0, 0), (0, -L_)], w * 1.9, ink); line(c, [(0, 0), (0, -L_)], w * .95, q('C9D0EE')); line(c, [(0, -L_ * .80), (0, -L_ * .99)], w * 3.0, ink); line(c, [(0, -L_ * .80), (0, -L_ * .99)], w * 1.9, q('2F9E93')); path(c, ('M', 0, -L_ * .97), ('C', face * L_ * .14, -L_ * .96, face * L_ * .13, -L_ * .74, w * .5, -L_ * .82)); c.set_source_rgb(*ink); c.set_line_width(w * .8); c.stroke()
    if ribbon > .02:
        s_ = L_ * size * ribbon; bow(c, 0, -L_ * .74, s_, t, wind, lit, ink)
        for j, (l, ph) in enumerate(((1.7, 0), (1.35, 1.4))): ribbon_wave(c, 0, -L_ * .74 + s_ * .05 + j * s_ * .12, s_ * l * tails * (.5 + .5 * min(1, wind)), s_ * .16, t, wind * .55, mt(RIB, lit), .30 + .5 * (1 - min(1, wind)), ph, 14) if wind > .15 and tails > .05 else None
    c.restore()
def book30(c, x, y, w, ticks=(1, 1, 1, 1), rot=0.0, t=0.0, lit=1.0, title=('WINTER', 'CAMPING'), rows=('STOVE OFF', 'VENTS CLEAR', 'DIG IT OUT', 'MARK IT')):
    """His handbook, open at the right page. ticks: 0..1 for each row."""
    h = w * 1.22; ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2 + w * .03, -h / 2 + w * .04, w, h, w * .05); fillc(c, (0, 0, .04), .35); rr(c, -w / 2 - w * .04, -h / 2 - w * .03, w * 1.08, h + w * .06, w * .06); fill_stroke(c, mt('2F9E93', lit), w * .028, ink); rr(c, -w / 2, -h / 2, w, h, w * .03); fill_stroke(c, mt('FFF8E4', lit), w * .022, ink)
    text(c, title[0], 0, -h * .335, w * .150, mt('E4574B', lit)); text(c, title[1], 0, -h * .215, w * .150, mt('E4574B', lit)); line(c, [(-w * .38, -h * .165), (w * .38, -h * .165)], w * .012, ink, .6)
    for i, (r_, k) in enumerate(zip(rows, ticks)):
        yy = -h * .075 + i * h * .140; rr(c, -w * .42, yy - w * .055, w * .11, w * .11, w * .02); fill_stroke(c, (1, 1, 1), w * .016, ink); text(c, r_, -w * .26, yy + w * .036, w * .098, ink, align='l')
        if k > .02: z = out_back(clamp(k), 2.0); c.save(); c.translate(-w * .355, yy); c.scale(z, z); line(c, [(-w * .045, -w * .005), (-w * .008, w * .038), (w * .085, -w * .085)], w * .050, ink); line(c, [(-w * .045, -w * .005), (-w * .008, w * .038), (w * .085, -w * .085)], w * .028, rgb('39C46D')); c.restore()
    c.restore()
def shovel30(c, x, y, L_, rot=0.0, lit=1.0, load=0.0):
    """His shovel. x, y: middle of the shaft; the blade points down when rot is 0."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(L_, L_); line(c, [(0, -.46), (0, .32)], .085, ink); line(c, [(0, -.46), (0, .32)], .042, q('B9773F')); line(c, [(-.11, -.47), (.11, -.47)], .115, ink); line(c, [(-.11, -.47), (.11, -.47)], .060, q('2B2F5C')); path(c, ('M', -.18, .28), ('L', .18, .28), ('L', .20, .58), ('C', .16, .72, -.16, .72, -.20, .58), 'Z'); fill_stroke(c, q('4FA6E8'), .042, ink); line(c, [(-.07, .36), (-.08, .58)], .022, ink, .5); line(c, [(.07, .36), (.08, .58)], .022, ink, .5)
    if load > .02: path(c, ('M', -.26 * load, .54), ('C', -.30 * load, .30, -.16 * load, .16, 0, .15), ('C', .18 * load, .15, .32 * load, .32, .26 * load, .54), ('C', .16 * load, .64, -.16 * load, .64, -.26 * load, .54), 'Z'); fill_stroke(c, rgb('DCE5FF'), .036, ink)
    c.restore()
def clods30(c, t0, t, x, y, n=9, seed=1, s=1.0, up=900, side=420, col='DCE5FF', lw=5):
    """Snow that is thrown."""
    u = t - t0
    if not 0 < u < 1.3: return
    R = random.Random(seed)
    for _ in range(n): vx, vy, q, d = R.uniform(-1, 1) * side, -R.uniform(.45, 1) * up, R.uniform(9, 30) * s, R.uniform(0, .08); v = max(0, u - d); X, Y = x + vx * v, y + vy * v + 1500 * v * v; oval(c, X, Y, q * (1 - .35 * v), q * .8 * (1 - .35 * v), R.uniform(0, 3)); fill_stroke(c, col_(col), lw)
def zip30(c, P, k, w=26, lit=1.0, pull=True):
    """A zipper along the points P; k: how far the pull has gone."""
    ink = mink(lit); line(c, P, w * 1.5, ink); c.set_dash([w * .42, w * .42]); c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*mt('E8ECF8', lit)); c.set_line_width(w * .85); c.stroke(); c.set_dash([])
    if pull: i = clamp(k) * (len(P) - 1); a = int(min(i, len(P) - 2)); X, Y = (lerp(P[a][j], P[a + 1][j], i - a) for j in (0, 1)); rr(c, X - w * .75, Y - w * .75, w * 1.5, w * 1.5, w * .35); fill_stroke(c, mt('C9D0EE', lit), w * .34, ink); rr(c, X - w * .38, Y + w * .8, w * .76, w * 2.5, w * .36); fill_stroke(c, mt(SUN, lit), w * .34, ink); return X, Y

# ---------------- everybody who came after him ----------------
def hush30(c, x, y, r, skin, k=1.0, side=1, col='3FB27F', lit=1.0):
    """A finger on the lips. x, y: the mouth; r: the size of the head."""
    if k < .02: return
    ink = mink(lit); q = mt(skin, lit); hx, hy = x + side * r * .10, y + r * lerp(1.6, .46, k); e = (x + side * r * 1.05, y + r * 1.35); line(c, [(x + side * r * .85, y + r * 2.2), e, (hx + side * r * .10, hy + r * .10)], r * .50, ink); line(c, [(x + side * r * .85, y + r * 2.2), e, (hx + side * r * .10, hy + r * .10)], r * .30, mt(col, lit)); line(c, [(hx, hy), (x + side * r * .01, hy - r * .60)], r * .30, ink); line(c, [(hx, hy), (x + side * r * .01, hy - r * .60)], r * .165, q); c.new_path(); c.arc(hx, hy, r * .27, 0, 2 * math.pi); fill_stroke(c, q, r * .085, ink); [line(c, [(hx - r * .15 + r * .11 * i, hy + r * .02), (hx - r * .15 + r * .11 * i, hy + r * .17)], r * .035, ink, .5) for i in range(3)]
def eyes30(c, r, look, blink=0.0, wide=0.0, gap=.36, y=.02, ink=INK):
    """Two eyes on a head of size r, drawn about 0,0."""
    for k in (-1, 1):
        px, py = (k * gap + look[0] * .13) * r, (y + look[1] * .12) * r
        if blink > .5: line(c, [(px - r * .13, py), (px + r * .13, py)], r * .085, ink)
        elif wide > .3: oval(c, px, py, r * .20, r * .24); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(r * .065); c.stroke(); oval(c, px + look[0] * r * .08, py + look[1] * r * .11, r * .085, r * .10); fillc(c, ink)
        else: oval(c, px, py, r * .105, r * .15); fillc(c, ink); c.new_path(); c.arc(px + r * .035, py - r * .06, r * .038, 0, 2 * math.pi); fillc(c, (1, 1, 1))
def torso30(c, x, y, r, col, lit=1.0, collar=None):
    ink = mink(lit); path(c, ('M', x - r * 1.30, y + r * 9), ('C', x - r * 1.34, y + r * 1.9, x - r * 1.10, y + r * 1.12, x, y + r * .98), ('C', x + r * 1.10, y + r * 1.12, x + r * 1.34, y + r * 1.9, x + r * 1.30, y + r * 9), 'Z'); fill_stroke(c, mt(col, lit), r * .115, ink)
    if collar: rr(c, x - r * .58, y + r * .82, r * 1.16, r * .36, r * .18); fill_stroke(c, mt(collar, lit), r * .09, ink)
def doug30(c, x, y, r, t=0.0, look=(0, 0), hush=0.0, talk=0.0, blink=0.0, lit=1.0, wide=0.0, tilt=0.0, hat=True, point=None, body='2E7D63', mug=None):
    """Doug: a big red beard and a striped night cap."""
    ink = mink(lit); q = lambda v: mt(v, lit); torso30(c, x, y, r, body, lit, 'F4EFE6'); [line(c, [(x - r * .02, y + r * (1.5 + .55 * i)), (x + r * .02, y + r * (1.5 + .55 * i))], r * .16, q('F4EFE6')) for i in range(4)]
    c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND); [(c.new_path(), c.arc(k * r * .99, r * .06, r * .19, 0, 2 * math.pi), fill_stroke(c, q('EDB088'), r * .10, ink)) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, q('F2BC95'), r * .115, ink)
    path(c, ('M', -r * 1.02, r * .10), ('C', -r * 1.12, r * .95, -r * .80, r * 1.55, -r * .10, r * 1.62), ('C', r * .02, r * 1.72, r * .10, r * 1.64, r * .16, r * 1.60), ('C', r * .84, r * 1.50, r * 1.12, r * .95, r * 1.02, r * .10), ('C', r * .84, r * .44, r * .52, r * .34, r * .30, r * .34), ('L', -r * .30, r * .34), ('C', -r * .52, r * .34, -r * .84, r * .44, -r * 1.02, r * .10), 'Z'); fill_stroke(c, q('C8572E'), r * .11, ink); [(c.new_path(), c.move_to(k * r * .34, r * .98), c.curve_to(k * r * .40, r * 1.12, k * r * .34, r * 1.26, k * r * .24, r * 1.36), c.set_source_rgba(*ink, .45), c.set_line_width(r * .05), c.stroke()) for k in (-1, 1)]
    if talk > .06: oval(c, look[0] * r * .1, r * .72, r * .17, r * (.05 + .16 * talk)); fill_stroke(c, q('6A1F28'), r * .06, ink)
    else: line(c, [(-r * .13, r * .74), (r * .13, r * .74)], r * .07, ink)
    path(c, ('M', 0, r * .40), ('C', -r * .22, r * .30, -r * .60, r * .34, -r * .66, r * .62), ('C', -r * .40, r * .66, -r * .12, r * .66, 0, r * .52), ('C', r * .12, r * .66, r * .40, r * .66, r * .66, r * .62), ('C', r * .60, r * .34, r * .22, r * .30, 0, r * .40), 'Z'); fill_stroke(c, q('DE6E3C'), r * .085, ink); oval(c, look[0] * r * .16, r * .30 + look[1] * r * .08, r * .19, r * .16); fill_stroke(c, q('E89A78'), r * .08, ink); eyes30(c, r, look, blink, wide, .36, .02, ink); [line(c, [(k * r * .20 + look[0] * r * .1, -r * (.27 + .06 * wide)), (k * r * .54 + look[0] * r * .1, -r * (.23 + .10 * wide))], r * .13, q('B24A26')) for k in (-1, 1)]
    if hat:
        sw = .06 * math.sin(t * 2.0); path(c, ('M', -r * 1.0, -r * .42), ('C', -r * 1.02, -r * 1.10, -r * .30, -r * 1.55, r * .40, -r * 1.42), ('C', r * 1.05, -r * 1.32, r * 1.50, -r * .82, r * (1.52 + sw), -r * .12), ('C', r * 1.24, -r * .52, r * 1.10, -r * .70, r * 1.0, -r * .42), 'Z'); fill_stroke(c, q('F4EFE6'), r * .11, ink); c.save(); path(c, ('M', -r * 1.0, -r * .42), ('C', -r * 1.02, -r * 1.10, -r * .30, -r * 1.55, r * .40, -r * 1.42), ('C', r * 1.05, -r * 1.32, r * 1.50, -r * .82, r * (1.52 + sw), -r * .12), ('C', r * 1.24, -r * .52, r * 1.10, -r * .70, r * 1.0, -r * .42), 'Z'); c.clip(); [line(c, [(-r * .9 + r * .52 * i, -r * 1.7), (-r * .62 + r * .52 * i, r * .1)], r * .20, q('4F7FD8')) for i in range(6)]; c.restore(); rr(c, -r * 1.06, -r * .74, r * 2.12, r * .34, r * .16); fill_stroke(c, q('4F7FD8'), r * .10, ink); c.new_path(); c.arc(r * (1.52 + sw), r * .02, r * .20, 0, 2 * math.pi); fill_stroke(c, q('F4EFE6'), r * .10, ink)
    c.restore(); hush30(c, x, y + r * .74, r, 'F2BC95', hush, 1, body, lit)
    if point: sleeve(c, (x + r * .95, y + r * 1.75), (x + point[0] * r, y + point[1] * r), r, -1, mt(body, lit), q('F2BC95'))
    if mug: mug30(c, x + mug[0] * r, y + mug[1] * r, r * .75, t, lit, 'E4574B'); sleeve(c, (x - r * .95, y + r * 1.75), (x + (mug[0] + .30) * r, y + (mug[1] + .02) * r), r, 1, mt(body, lit), q('F2BC95'))
def mug30(c, x, y, s, t=0.0, lit=1.0, col='4FA6E8', steam=1.0):
    """A tin mug, hot. x, y: its middle."""
    ink = mink(lit); c.new_path(); c.arc(x + s * .42, y, s * .22, -1.3, 1.3); c.set_source_rgb(*ink); c.set_line_width(s * .20); c.stroke(); c.new_path(); c.arc(x + s * .42, y, s * .22, -1.3, 1.3); c.set_source_rgb(*mt(col, lit)); c.set_line_width(s * .08); c.stroke(); rr(c, x - s * .40, y - s * .42, s * .80, s * .86, s * .10); fill_stroke(c, mt(col, lit), s * .10, ink); oval(c, x, y - s * .40, s * .40, s * .11); fill_stroke(c, mt('F4F1FF', lit), s * .08, ink)
    for i in range(3 if steam > .1 else 0): u = (t * .7 + i / 3) % 1; X = x + s * (.16 * (i - 1)); c.new_path(); c.move_to(X, y - s * (.55 + .7 * u)); c.curve_to(X + s * .16 * math.sin(t * 3 + i), y - s * (.70 + .7 * u), X - s * .16, y - s * (.85 + .7 * u), X + s * .05, y - s * (1.0 + .7 * u)); c.set_source_rgba(1, 1, 1, .65 * steam * math.sin(math.pi * u)); c.set_line_width(s * .10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def gran30(c, x, y, r, t=0.0, look=(0, 0), hush=0.0, blink=0.0, lit=1.0, knit=True, tilt=0.0, wide=0.0, mug=None):
    """The lady who knits, in curlers."""
    ink = mink(lit); q = lambda v: mt(v, lit); torso30(c, x, y, r, 'B05A8E', lit, 'F2D3E4')
    if knit:
        sy = y + r * 2.25; c.save(); c.translate(x - r * .62, sy); path(c, ('M', -r * .55, 0), ('L', r * .55, 0), ('L', r * .62, r * 2.4), ('L', -r * .66, r * 2.4), 'Z'); fill_stroke(c, q('FFC23D'), r * .10, ink); [line(c, [(-r * .58, r * (.32 + .42 * i)), (r * .58, r * (.32 + .42 * i))], r * .17, q('E4574B' if i % 2 else '4FA6E8')) for i in range(5)]; [line(c, [(k * r * .2, -r * .05), (k * r * 1.15, -r * .85)], r * .13, ink) or line(c, [(k * r * .2, -r * .05), (k * r * 1.15, -r * .85)], r * .06, q('F4EFE6')) for k in (-1, 1)]; c.restore()
    c.save(); c.translate(x, y); c.rotate(tilt); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, q('F7D3BC'), r * .115, ink)
    for i in range(5): a = math.pi * (1.10 + .20 * i); c.save(); c.translate(r * 1.02 * math.cos(a), r * 1.02 * math.sin(a)); c.rotate(a + math.pi / 2); rr(c, -r * .30, -r * .22, r * .60, r * .44, r * .20); fill_stroke(c, q('E8E6F2'), r * .09, ink); rr(c, -r * .30, -r * .10, r * .60, r * .20, r * .10); fill_stroke(c, q('EE7FA6'), r * .07, ink); c.restore()
    eyes30(c, r, look, blink, wide, .37, .04, ink); [(c.new_path(), c.arc((k * .37 + look[0] * .06) * r, r * .06, r * .30, 0, 2 * math.pi), c.set_source_rgb(*q('E4574B')), c.set_line_width(r * .085), c.stroke()) for k in (-1, 1)]; line(c, [(-r * .08, r * .05), (r * .08, r * .05)], r * .08, q('E4574B')); [oval(c, k * r * .60, r * .44, r * .16, r * .10) or fillc(c, q('F0808A'), .45) for k in (-1, 1)]; c.new_path(); c.arc(0, r * .46, r * .18, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(r * .08); c.stroke(); c.restore(); hush30(c, x, y + r * .58, r, 'F7D3BC', hush, 1, 'B05A8E', lit)
    if mug: mug30(c, x + mug[0] * r, y + mug[1] * r, r * .75, t, lit, 'FFC23D')
def twin30(c, x, y, r, t=0.0, look=(0, 0), hush=0.0, blink=0.0, lit=1.0, side=1, wide=0.0, mug=None):
    """One of two brothers. The other one is the same."""
    ink = mink(lit); q = lambda v: mt(v, lit); torso30(c, x, y, r, '3E6FD0', lit, 'FFC23D'); [line(c, [(x - r * 1.1, y + r * (1.75 + .6 * i)), (x + r * 1.1, y + r * (1.75 + .6 * i))], r * .20, q('F4EFE6')) for i in range(3)]; c.save(); c.translate(x, y); [(c.new_path(), c.arc(k * r * .99, r * .08, r * .19, 0, 2 * math.pi), fill_stroke(c, q('B97C56'), r * .10, ink)) for k in (-1, 1)]; c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, q('C98A62'), r * .115, ink); path(c, ('M', -r * 1.0, -r * .10), ('C', -r * 1.06, -r * .95, -r * .45, -r * 1.22, 0, -r * 1.16), ('C', r * .45, -r * 1.22, r * 1.06, -r * .95, r * 1.0, -r * .10), ('C', r * .72, -r * .62, r * .10, -r * .50, 0, -r * .74), ('C', -r * .10, -r * .50, -r * .72, -r * .62, -r * 1.0, -r * .10), 'Z'); fill_stroke(c, q('2A1E28'), r * .10, ink); eyes30(c, r, look, blink, wide, .36, .02, ink); [(c.new_path(), c.move_to(0, r * .40), c.curve_to(k * r * .20, r * .28, k * r * .52, r * .40, k * r * .64, r * .24), c.curve_to(k * r * .74, r * .50, k * r * .40, r * .64, 0, r * .52), c.close_path(), fill_stroke(c, q('2A1E28'), r * .06, ink)) for k in (-1, 1)]; oval(c, look[0] * r * .12, r * .26, r * .12, r * .10); fill_stroke(c, q('B06A4A'), r * .06, ink); c.restore(); hush30(c, x, y + r * .66, r, 'C98A62', hush, side, '3E6FD0', lit)
    if mug: mug30(c, x + mug[0] * r, y + mug[1] * r, r * .75, t, lit, 'EE7FA6')
def goat30(c, x, y, r, t=0.0, look=(0, 0), chew=1.0, blink=0.0, lit=1.0, body=True, eat=None, scarf='E4574B', tilt=0.0):
    """The goat. r: the size of its head. eat(c): something that hangs out of its mouth, drawn with 0,0 at the mouth."""
    ink = mink(lit); q = lambda v: mt(v, lit); j = r * .07 * math.sin(t * 11) * chew
    if body: path(c, ('M', x - r * 1.15, y + r * 9), ('C', x - r * 1.25, y + r * 2.4, x - r * .75, y + r * 1.2, x - r * .45, y + r * .7), ('L', x + r * .45, y + r * .7), ('C', x + r * .75, y + r * 1.2, x + r * 1.25, y + r * 2.4, x + r * 1.15, y + r * 9), 'Z'); fill_stroke(c, q('F4EFE6'), r * .115, ink); oval(c, x + r * .55, y + r * 3.2, r * .42, r * .55, .3); fillc(c, q('B98A5E')); (rr(c, x - r * .80, y + r * 1.42, r * 1.60, r * .44, r * .2), fill_stroke(c, q(scarf), r * .10, ink)) if scarf else None
    c.save(); c.translate(x, y); c.rotate(tilt); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1): path(c, ('M', k * r * .16, -r * .78), ('C', k * r * .20, -r * 1.40, k * r * .55, -r * 1.72, k * r * .98, -r * 1.66), ('C', k * r * .72, -r * 1.50, k * r * .52, -r * 1.20, k * r * .52, -r * .74), 'Z'); fill_stroke(c, q('8C7A66'), r * .09, ink); [line(c, [(k * r * (.24 + .07 * i), -r * (1.02 + .17 * i)), (k * r * (.50 + .06 * i), -r * (.96 + .19 * i))], r * .05, ink, .5) for i in range(3)]
    for k in (-1, 1): c.save(); c.translate(k * r * .62, -r * .42); c.rotate(k * (.40 + .08 * math.sin(t * 3 + k))); path(c, ('M', 0, -r * .16), ('C', k * r * .50, -r * .26, k * r * .86, -r * .02, k * r * .92, r * .14), ('C', k * r * .60, r * .26, k * r * .2, r * .20, 0, r * .16), 'Z'); fill_stroke(c, q('B98A5E'), r * .09, ink); c.restore()
    path(c, ('M', 0, -r * .92), ('C', r * .56, -r * .92, r * .74, -r * .50, r * .62, -r * .05), ('C', r * .52, r * .40, r * .46, r * .70, r * .36, r * .92), ('C', r * .20, r * 1.12, -r * .20, r * 1.12, -r * .36, r * .92), ('C', -r * .46, r * .70, -r * .52, r * .40, -r * .62, -r * .05), ('C', -r * .74, -r * .50, -r * .56, -r * .92, 0, -r * .92), 'Z'); fill_stroke(c, q('F8F3EA'), r * .115, ink); path(c, ('M', r * .06, -r * .86), ('C', r * .50, -r * .84, r * .62, -r * .5, r * .54, -r * .08), ('C', r * .36, r * .10, r * .16, -r * .10, r * .06, -r * .86), 'Z'); fillc(c, q('B98A5E'))
    path(c, ('M', -r * .17 + j, r * 1.10), ('C', -r * .16 + j, r * 1.50, r * .02 + j, r * 1.72, r * .04 + j, r * 1.76), ('C', r * .10 + j, r * 1.55, r * .19 + j, r * 1.40, r * .17 + j, r * 1.10), 'Z'); fill_stroke(c, q('EDE4D4'), r * .08, ink); oval(c, j * .8, r * .92, r * .34, r * .19); fill_stroke(c, q('F2C4B4'), r * .08, ink); line(c, [(-r * .20 + j, r * .96), (j, r * 1.01), (r * .20 + j, r * .96)], r * .055, ink); [oval(c, k * r * .13, r * .70, r * .05, r * .035) or fillc(c, ink) for k in (-1, 1)]
    for k in (-1, 1):
        px, py = (k * .34 + look[0] * .05) * r, (-.26 + look[1] * .05) * r
        if blink > .5: line(c, [(px - r * .15, py), (px + r * .15, py)], r * .08, ink)
        else: oval(c, px, py, r * .19, r * .17); fill_stroke(c, q('FFD766'), r * .065, ink); rr(c, px - r * .11 + look[0] * r * .05, py - r * .035 + look[1] * r * .06, r * .22, r * .07, r * .03); fillc(c, ink)
    if eat: c.save(); c.translate(j, r * .98); eat(c); c.restore()
    c.restore()
def goatman30(c, x, y, r, t=0.0, look=(0, 0), hush=0.0, blink=0.0, lit=1.0, wide=0.0, mug=None):
    """The man who came with the goat. One sees the likeness."""
    ink = mink(lit); q = lambda v: mt(v, lit); torso30(c, x, y, r, '7A8F3A', lit, 'E9DCA8'); c.save(); c.translate(x, y); c.set_line_join(cairo.LINE_JOIN_ROUND); path(c, ('M', 0, -r * .98), ('C', r * .62, -r * .98, r * .84, -r * .55, r * .76, 0), ('C', r * .72, r * .55, r * .48, r * 1.02, 0, r * 1.06), ('C', -r * .48, r * 1.02, -r * .72, r * .55, -r * .76, 0), ('C', -r * .84, -r * .55, -r * .62, -r * .98, 0, -r * .98), 'Z'); fill_stroke(c, q('F4C9A4'), r * .115, ink); path(c, ('M', -r * .20, r * .90), ('C', -r * .18, r * 1.40, r * .02, r * 1.66, r * .04, r * 1.70), ('C', r * .12, r * 1.50, r * .22, r * 1.30, r * .20, r * .90), 'Z'); fill_stroke(c, q('EDE4D4'), r * .085, ink)
    for k in (-1, 1): path(c, ('M', k * r * .50, -r * .72), ('C', k * r * 1.0, -r * .95, k * r * 1.30, -r * .50, k * r * 1.14, -r * .16), ('C', k * r * .96, -r * .10, k * r * .84, -r * .24, k * r * .74, -r * .30), 'Z'); fill_stroke(c, q('EDE4D4'), r * .09, ink)
    eyes30(c, r, look, blink, wide, .30, -.02, ink); path(c, ('M', -r * .08, r * .08), ('C', -r * .16, r * .34, -r * .20, r * .46, 0, r * .48), ('C', r * .20, r * .46, r * .16, r * .34, r * .08, r * .08)); c.set_source_rgb(*ink); c.set_line_width(r * .07); c.stroke(); line(c, [(-r * .16, r * .70), (r * .16, r * .70)], r * .075, ink); c.restore(); hush30(c, x, y + r * .70, r, 'F4C9A4', hush, -1, '7A8F3A', lit)
    if mug: mug30(c, x + mug[0] * r, y + mug[1] * r, r * .75, t, lit, '3FB27F')
def tufts30(R, rx, ry, n, out=.20, a0=0.0, a1=2 * math.pi, lean=.35):
    """Fur as an outline: n tufts of different length round an oval, each one bent to the side."""
    P = []; step = (a1 - a0) / n
    for i in range(n):
        a = a0 + i * step; l = out * R.uniform(.55, 1.25); d = 1 if math.cos(a + step / 2) > 0 else -1; P.append(((rx * math.cos(a), ry * math.sin(a)), (rx * (1 + l * .75) * math.cos(a + step * .25), ry * (1 + l * .75) * math.sin(a + step * .25)), (rx * (1 + l) * math.cos(a + step * (.5 + lean * d)), ry * (1 + l) * math.sin(a + step * (.5 + lean * d)) + ry * .05)))
    return P
def furpath30(c, P, close=True):
    c.new_path(); c.move_to(*P[0][0])
    for i, (a, m, tip) in enumerate(P): b = P[(i + 1) % len(P)][0] if close or i + 1 < len(P) else None; c.curve_to(*m, *m, *tip); (c.curve_to(lerp(tip[0], b[0], .5), lerp(tip[1], b[1], .35), b[0], b[1], b[0], b[1]) if b else None)
    if close: c.close_path()
def yeti30(c, x, y, r, t=0.0, look=(0, 0), hush=0.0, blink=0.0, lit=1.0, glasses=True, book=False, mug=None, wide=0.0):
    """Nobody says anything about him. r: half the width of his face."""
    ink = mink(lit); q = lambda v: mt(v, lit); fur, fd_ = q('F6F8FF'), q('B9C8F0'); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.save(); c.translate(x, y + r * 4.6); furpath30(c, tufts30(random.Random(5), r * 1.62, r * 3.7, 30, .13)); fill_stroke(c, fur, r * .10, ink); c.restore()
    [line(c, [(x + r * a, y + r * b), (x + r * (a + .07), y + r * (b + .26))], r * .065, fd_) for a, b in ((-.9, 1.9), (.8, 2.1), (-.3, 2.6), (.3, 1.8), (-1.1, 3.0), (1.05, 3.2), (.0, 3.4), (.5, 2.8), (-.7, 3.7))]
    c.save(); c.translate(x, y); furpath30(c, tufts30(random.Random(9), r * 1.13, r * 1.10, 21, .26, lean=.42)); fill_stroke(c, fur, r * .10, ink); [line(c, [(r * a, r * b), (r * (a + d), r * (b - .20))], r * .06, fd_) for a, b, d in ((-.50, -.86, -.06), (-.16, -.92, .0), (.22, -.92, .04), (.56, -.82, .08))]
    path(c, ('M', 0, -r * .46), ('C', r * .30, -r * .74, r * .86, -r * .58, r * .82, -r * .02), ('C', r * .80, r * .56, r * .40, r * .80, 0, r * .80), ('C', -r * .40, r * .80, -r * .80, r * .56, -r * .82, -r * .02), ('C', -r * .86, -r * .58, -r * .30, -r * .74, 0, -r * .46), 'Z'); fill_stroke(c, q('7FA3D8'), r * .085, ink); eyes30(c, r, look, blink, wide, .32, -.06, ink)
    if glasses: [(c.new_path(), c.arc(k * r * .32 + look[0] * r * .04, -r * .02, r * .235, 0, 2 * math.pi), c.set_source_rgb(*q('FFC23D')), c.set_line_width(r * .07), c.stroke()) for k in (-1, 1)]; line(c, [(-r * .09, -r * .04), (r * .09, -r * .04)], r * .065, q('FFC23D'))
    oval(c, look[0] * r * .06, r * .24, r * .15, r * .10); fillc(c, ink); c.new_path(); c.move_to(-r * .34, r * .46); c.curve_to(-r * .12, r * .60, r * .12, r * .60, r * .34, r * .46); c.set_source_rgb(*ink); c.set_line_width(r * .075); c.stroke(); [poly(c, [(k * r * .22 - r * .055, r * .51), (k * r * .22 + r * .055, r * .51), (k * r * .22, r * .38)]) or fill_stroke(c, q('FFFFFF'), r * .035, ink) for k in (-1, 1)]; c.restore()
    if book:
        c.save(); c.translate(x - r * .10, y + r * 2.15); c.rotate(-.05); rr(c, -r * 1.10, -r * .62, r * 2.2, r * 1.30, r * .08); fill_stroke(c, q('E4574B'), r * .09, ink); text(c, 'PEOPLE', 0, -r * .08, r * .48, q(PAPER)); text(c, 'REAL OR NOT?', 0, r * .36, r * .235, q(SUN_L)); c.restore(); [oval(c, x + a * r, y + r * 2.55, r * .28, r * .24) or fill_stroke(c, fur, r * .09, ink) for a in (-1.22, .98)]
    if hush > .02: hx, hy = x + r * .10, y + r * lerp(1.7, .88, hush); line(c, [(x + r * 1.2, y + r * 2.3), (x + r * 1.0, y + r * 1.5), (hx + r * .12, hy + r * .10)], r * .62, ink); line(c, [(x + r * 1.2, y + r * 2.3), (x + r * 1.0, y + r * 1.5), (hx + r * .12, hy + r * .10)], r * .40, fur); line(c, [(hx, hy), (x + r * .02, hy - r * .58)], r * .36, ink); line(c, [(hx, hy), (x + r * .02, hy - r * .58)], r * .20, q('7FA3D8')); c.new_path(); c.arc(hx, hy, r * .32, 0, 2 * math.pi); fill_stroke(c, fur, r * .09, ink)
    if mug: mug30(c, x + mug[0] * r, y + mug[1] * r, r * .70, t, lit, '9A78E0'); oval(c, x + (mug[0] - .34) * r, y + (mug[1] + .10) * r, r * .26, r * .22); fill_stroke(c, fur, r * .09, ink)
def pal30(c, x, y, r, t=0.0, kind=0, look=(0, 0), hush=0.0, blink=0.0, lit=1.0, cards=True, wide=0.0, mug=None):
    """Two friends who play cards. kind 0: she with the braid, 1: he with the headphones."""
    ink = mink(lit); q = lambda v: mt(v, lit); cl, sk = (('F08A34', 'F6CFAE'), ('2F9E93', '8A5638'))[kind]; torso30(c, x, y, r, cl, lit, PAPER); c.save(); c.translate(x, y)
    if kind == 0: [oval(c, r * (.92 + .05 * i), r * (.55 + .36 * i), r * .22, r * .22) or fill_stroke(c, q('E9B84A'), r * .09, ink) for i in range(4)]
    c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, q(sk), r * .115, ink)
    if kind == 0: path(c, ('M', -r * 1.02, r * .16), ('C', -r * 1.14, -r * .85, -r * .50, -r * 1.22, 0, -r * 1.18), ('C', r * .55, -r * 1.22, r * 1.14, -r * .85, r * 1.02, r * .16), ('C', r * .80, -r * .30, r * .40, -r * .62, r * .10, -r * .66), ('C', -r * .2, -r * .5, -r * .78, -r * .34, -r * 1.02, r * .16), 'Z'); fill_stroke(c, q('E9B84A'), r * .10, ink)
    else: path(c, ('M', -r * .98, -r * .14), ('C', -r * 1.05, -r * .90, -r * .5, -r * 1.24, 0, -r * 1.22), ('C', r * .5, -r * 1.24, r * 1.05, -r * .90, r * .98, -r * .14), ('C', r * .6, -r * .52, -r * .6, -r * .52, -r * .98, -r * .14), 'Z'); fill_stroke(c, q('2A1E28'), r * .10, ink); c.new_path(); c.arc(0, -r * .06, r * 1.20, math.pi * 1.03, math.pi * 1.97); c.set_source_rgb(*ink); c.set_line_width(r * .24); c.stroke(); c.new_path(); c.arc(0, -r * .06, r * 1.20, math.pi * 1.03, math.pi * 1.97); c.set_source_rgb(*q('E4574B')); c.set_line_width(r * .10); c.stroke(); [rr(c, k * r * 1.14 - r * .17, -r * .22, r * .34, r * .58, r * .14) or fill_stroke(c, q('E4574B'), r * .09, ink) for k in (-1, 1)]
    eyes30(c, r, look, blink, wide, .36, .04, ink); c.new_path(); c.arc(look[0] * r * .1, r * .44, r * .17, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(r * .08); c.stroke(); c.restore()
    if cards:
        X, Y = x + (-.55 if kind == 0 else .55) * r, y + r * 1.75
        for i in range(4): c.save(); c.translate(X, Y + r * .5); c.rotate(-.42 + .28 * i); rr(c, -r * .24, -r * .95, r * .48, r * .74, r * .06); fill_stroke(c, q(PAPER), r * .065, ink); c.new_path(); c.arc(0, -r * .58, r * .10, 0, 2 * math.pi); fillc(c, q('E4574B' if i % 2 else '2A2F5A')); c.restore()
        c.new_path(); c.arc(X, Y + r * .22, r * .27, 0, 2 * math.pi); fill_stroke(c, q(sk), r * .09, ink)
    hush30(c, x, y + r * .58, r, sk, hush, 1 if kind == 0 else -1, cl, lit)
    if mug: mug30(c, x + mug[0] * r, y + mug[1] * r, r * .75, t, lit, 'F4EFE6')

# ---------------- the morning after ----------------
_d30 = {}
def dawnsky30(w=1500, h=2300, hz=1000):
    """Sunrise over a sea of clouds, with two far peaks. Cached; blit it at -210, -190."""
    if 'sky' in _d30: return _d30['sky']
    s, c = surface(w, h); R = random.Random(30); vgrad(c, [(0, '4B63C4'), (.34, '9C86D6'), (.62, 'F29CB0'), (.84, 'FFBE8C'), (1, 'FFE6AC')], 0, hz + 60, w, h)
    for i in range(10): x, y, L_ = R.uniform(-50, w), R.uniform(330, hz - 230), R.uniform(240, 560); [(rr(c, x - L_ / 2 + 70 * k, y + 14 * k, L_ - 120 * k, 11, 5.5), fillc(c, 'FFE9D8', .30)) for k in range(3)]
    for px, py, pw, q in ((1120, 640, 560, .40), (560, 770, 360, .25)):
        A = [(px - pw, hz + 40), (px - pw * .56, py + pw * .46), (px - pw * .30, py + pw * .24), (px - pw * .10, py + pw * .04), (px, py), (px + pw * .16, py + pw * .05), (px + pw * .36, py + pw * .28), (px + pw * .66, py + pw * .50), (px + pw, hz + 40)]; poly(c, A); fillc(c, mix(rgb('7E6CB8'), rgb('F2A6A8'), q)); poly(c, [A[1], A[2], A[3], A[4], (px - pw * .06, py + pw * .22), (px - pw * .20, py + pw * .30), (px - pw * .24, py + pw * .46), (px - pw * .42, py + pw * .52)]); fillc(c, 'FFE3CC', .92); poly(c, [A[4], A[5], (px + pw * .14, py + pw * .18), (px + pw * .04, py + pw * .30), (px - pw * .06, py + pw * .22)]); fillc(c, 'D9B4DC', .9)
    for row, (y, n, r0, col, lo) in enumerate(((hz - 60, 16, 70, 'F7C3C0', 'D49AC8'), (hz - 6, 13, 92, 'FFDCC6', 'E3AECB'), (hz + 62, 11, 116, 'FFF0DC', 'EDC2D0'))):
        B = [(w * (i + R.uniform(.1, .9)) / n, y + R.uniform(-14, 14), r0 * R.uniform(.7, 1.15)) for i in range(n)]; c.rectangle(0, y, w, h); fillc(c, lo); [(c.new_path(), c.arc(x, yy + 12, r, 0, 7), fillc(c, lo)) for x, yy, r in B]; [(oval(c, x - r * .10, yy - r * .10, r * .90, r * .80), fillc(c, col)) for x, yy, r in B]
    _d30['sky'] = s; return s
def dawn30(c, t, sun=(250, 700), k=1.0, dx=0.0, dy=0.0, hz=1000):
    """hz: where the sea of clouds begins on the picture."""
    c.set_source_surface(dawnsky30(), -210 + dx, hz - 1000 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); sx, sy = sun
    if k > .02: rays(c, sx + dx, sy + dy, t, .11 * k, 16, SUN_L, 1700); sun_(c, sx + dx, sy + dy, 62, t, k)
def snowfield30(c, t, y=1000, y1=H + 300, seed=2, x0=-300, x1=W + 300, amp=1.0, tod='dawn', slope=0.0):
    """Fresh snow in the first sun, with blue shadows in it."""
    hi, md, lo, sh_ = (('FFF8EE', 'F7D9DE', 'C7B4E6', '8E8ED6') if tod == 'dawn' else ('9FB2F0', '6E84D2', '42539E', '2A3878')); S = lambda x: y + slope * (x - 540) + amp * (14 * math.sin(x / 170 + seed) + 8 * math.sin(x / 63 + 2)); poly(c, [(x, S(x)) for x in range(int(x0), int(x1) + 21, 20)] + [(x1, y1), (x0, y1)]); lgrad(c, 0, y - 20, 0, y1, ((0, hi), (.22, md), (.65, lo), (1, sh_))); c.fill(); R = random.Random(seed * 13 + 1)
    for i in range(26): v = R.random() ** 1.3; yy = y + 50 + (y1 - y - 60) * v; x = R.uniform(x0, x1); L_ = R.uniform(120, 340) * (.5 + v); c.new_path(); c.move_to(x - L_ / 2, yy); c.curve_to(x - L_ * .2, yy - 24 * (.4 + v), x + L_ * .2, yy - 18 * (.4 + v), x + L_ / 2, yy + 5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(5 + 9 * v); c.set_source_rgba(*(rgb(hi) if i % 2 else rgb(sh_)), .42 if i % 2 else .22); c.stroke()
    for i in range(60): c.new_path(); c.arc(R.uniform(x0, x1), y + 30 + (y1 - y) * R.random(), R.uniform(1.5, 4.5), 0, 7); c.set_source_rgba(1, 1, 1, .5 + .45 * math.sin(t * R.uniform(2, 5) + i)); c.fill()
    line(c, [(x, S(x)) for x in range(int(x0), int(x1) + 21, 20)], 8, INK if tod != 'dawn' else mix(INK, rgb('8E8ED6'), .35))
def popup30(c, x, y, r, fn, k, seed=1, deep=1.62, tod='dawn', wide=1.0):
    """Somebody comes up out of the snow. x, y: the middle of the hole; fn(c, x, y, r) draws him with the middle of his head at x, y; k: 0 below, 1 out to the chest."""
    a, b = r * 1.62 * wide, r * .46; sn, sd = (rgb('FFFDF6'), rgb('B6A6E2')) if tod == 'dawn' else (rgb('B9C8F8'), rgb('5265B4')); oval(c, x, y + b * .10, a * 1.10, b * 1.20); fill_stroke(c, sn, r * .09, mix(INK, rgb('8E8ED6'), .2)); oval(c, x, y, a * .92, b * .86); fillc(c, '4A4E9A' if tod == 'dawn' else '1A2560')
    if k > .01: c.save(); c.rectangle(x - 6 * r, y - 9 * r, 12 * r, 9 * r); c.new_sub_path(); c.save(); c.translate(x, y); c.scale(a * .90, b * .84); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.close_path(); c.clip(); fn(c, x, y - r * deep * k + r * 1.5 * (1 - k), r); c.restore()
    R = random.Random(seed); P = [(x + a * 1.12 * math.cos(q), y + b * 1.16 * math.sin(q) + R.uniform(-.05, .05) * r) for q in [math.pi * i / 9 for i in range(10)]]; Q = [(x + a * .90 * math.cos(q), y + b * .84 * math.sin(q)) for q in [math.pi * i / 9 for i in range(9, -1, -1)]]; poly(c, P + Q); lgrad(c, 0, y, 0, y + b * 1.2, ((0, sn), (1, sd))); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*mix(INK, rgb('8E8ED6'), .2)); c.set_line_width(r * .09); c.stroke()
    for i in range(5): q = R.uniform(.1, 3.0); X, Y = x + a * 1.22 * math.cos(q), y + b * 1.35 * math.sin(q); oval(c, X, Y, r * R.uniform(.10, .20), r * R.uniform(.08, .14), R.uniform(-.4, .4)); fill_stroke(c, sn, r * .06, mix(INK, rgb('8E8ED6'), .2))
def badge30(c, x, y, r, n, k=1.0, col=EMBER):
    if k < .03: return
    c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, 0, r, 0, 7); fill_stroke(c, col, r * .20); text(c, str(n), 0, r * .42, r * 1.25, PAPER); c.restore()
def hiker30(c, x, y, s, i=0, t=0.0, lit=1.0, face=1, wave=0.0, ph=None):
    """One more who has seen the ribbon, with a tent on his back."""
    from assets_poles import folk26, face26
    ph = t * 6 + i * 1.7 if ph is None else ph; cols = ('4FA6E8', 'E4574B', 'B7CC45', 'EE7FA6', '9A78E0', 'F4B93A', '3FB27F', 'F08A34'); q = cols[i % 8]; ink = mink(lit); X = x - face * s * .15; Y = y - s * .66 - s * .012 * abs(math.sin(ph)); rr(c, X - s * .115, Y - s * .16, s * .23, s * .40, s * .06); fill_stroke(c, mt(cols[(i + 3) % 8], lit), s * .026, ink); rr(c, X - s * .15, Y - s * .27, s * .30, s * .12, s * .06); fill_stroke(c, mt(cols[(i + 5) % 8], lit), s * .026, ink); [line(c, [(X + d * s, Y - s * .27), (X + d * s, Y - s * .15)], s * .016, ink) for d in (-.07, .07)]
    folk26(c, x, y - s * .012 * abs(math.sin(ph)), s, seed=(3, 8, 11, 17, 21, 26, 30, 34)[i % 8], facing=face, shirt=q, lean=.10 * face, lit=lit, feet=((.12 * math.sin(ph), -.05 * max(0, -math.cos(ph))), (-.12 * math.sin(ph), -.05 * max(0, math.cos(ph)))), hands=((-.10 * face - .06 * math.sin(ph), .22), (face * lerp(.16, .17, wave), lerp(.18, -.30 + .05 * math.sin(t * 12), wave))), mood='happy', look=(.4 * face, 0))
