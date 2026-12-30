"""Set pieces for Night 49 (a walk home of twelve minutes at forty below). One straight street in North Dakota with twelve streetlights, seen like a tunnel (`Street49`: a camera that can stand anywhere in it), and above every light a tall pillar of light, because ice crystals hang in the air (that is real, and it only happens when it is this cold): blue ones over the streetlights, golden ones over the porches. The same street straight down from the sky (`map49`). A bus that leaves, a stop with a display. His nose (`nose49`), and what people put on him: a scarf that is nine feet long, headphones, two oven mitts that are crocodiles (`cold49` from near, `ball49` as a whole, `back49` from behind). Three doors with three neighbors (`bear49`, `drum49`, `baker49`) and their three rooms. A morning with three suns (sun dogs, real as well)."""
import rig
from assets import *
from assets_moose import path, flip_x, mt, mink
from assets_ice import lgrad, soft, rays, sun_
from assets_ski import cross_, tick_
from assets_cave import soundword
from assets_sea import pill
from assets_roof import view
from assets_tide import foot29, print29
from assets_shell import lamp46
from assets_bat import fs48, st48, q48, once48, put48, armdark48, barefeet48
from runstory import bow, carrier, heropack, RIB

COLD, PORCH = rgb('CFE4FF'), rgb('FFC35A')      # what a streetlight and what a porch look like
NOSE = rgb('F0283C')
def tex49(key, w, h, fn): return once48('49' + key, w, h, fn)
def stamp49(c, s, x, y, w, h, a=1.0, add=True):
    """Lay a small soft picture over a box x, y, w, h (add: as light)."""
    if a <= .004 or w < .5 or h < .5: return
    c.save(); c.translate(x, y); c.scale(w / s.get_width(), h / s.get_height()); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); (c.set_operator(cairo.OPERATOR_ADD) if add else None); c.rectangle(0, 0, s.get_width(), s.get_height()); c.clip(); c.paint_with_alpha(min(1, a)); c.restore()
def _soft(kind):
    """Soft light, once as a round spot, once as a pillar that gets thinner toward the top."""
    S = 128; a = np.zeros((S * (4 if kind == 'pillar' else 1), S)); h, w = a.shape; yy, xx = np.mgrid[0:h, 0:w]; u = (xx + .5) / w * 2 - 1
    if kind == 'pillar': v = 1 - (yy + .5) / h; wd = .30 + .16 * (1 - v); a = (np.exp(-(u / wd) ** 2 * 2.2) * .62 + np.exp(-(u / (wd * .36)) ** 2 * 2.2) * .38) * np.clip(1 - v, 0, 1) ** 1.15 * np.clip((1 - np.abs(u)) * 5, 0, 1) * np.clip((1 - v) * 0 + v * 40 + .35, 0, 1)
    else: d = np.hypot(u, (yy + .5) / h * 2 - 1); a = np.clip(1 - d, 0, 1) ** 1.7
    return a
def light49(kind, col):
    """The same spot or pillar in one colour, made once."""
    key = f'49{kind}{col}'
    if key not in rig.__dict__.setdefault('_l49', {}):
        a = _soft(kind); h, w = a.shape; q = np.zeros((h, w, 4), np.uint8); q[..., 3] = (a * 255).astype(np.uint8)
        for i, v in enumerate(reversed(col)): q[..., i] = (a * v * 255).astype(np.uint8)
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); buf = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data()); buf[:, :w] = q; s.mark_dirty(); rig._l49[key] = s
    return rig._l49[key]
def spot49(c, x, y, rx, ry, col=COLD, a=1.0): stamp49(c, light49('spot', col), x - rx, y - ry, rx * 2, ry * 2, a)
def pillar49(c, x, y, w, h, col=COLD, a=1.0, t=0.0, seed=0):
    """A column of light that stands on a lamp: ice crystals in the air. x, y: the lamp; w, h: how wide and tall."""
    f = 1 + .05 * math.sin(t * 1.7 + seed * 2.1) + .03 * math.sin(t * 4.1 + seed); stamp49(c, light49('pillar', col), x - w / 2, y - h * f, w, h * f, a * (.94 + .06 * math.sin(t * 2.3 + seed)))
def glitter49(c, t, n=60, a=1.0, y0=0, y1=1500, col=(1, 1, 1), seed=3):
    """Diamond dust: tiny crystals that flash up for a moment and sink."""
    R = random.Random(seed); c.save()
    for i in range(n):
        x, y, v, p, r = R.uniform(-20, 1100), R.uniform(y0, y1), R.uniform(16, 46), R.uniform(0, 7), R.uniform(2.0, 4.6); yy = y0 + (y - y0 + t * v) % (y1 - y0); xx = x + 16 * math.sin(t * .7 + p); k = max(0, math.sin(t * R.uniform(2.2, 4.2) + p)) ** 6
        if k * a > .05: c.set_source_rgba(*col, k * a); c.new_path(); c.move_to(xx - r * 2.4 * k, yy); c.line_to(xx, yy - r * .4); c.line_to(xx + r * 2.4 * k, yy); c.line_to(xx, yy + r * .4); c.close_path(); c.move_to(xx, yy - r * 2.4 * k); c.line_to(xx + r * .4, yy); c.line_to(xx, yy + r * 2.4 * k); c.line_to(xx - r * .4, yy); c.close_path(); c.fill()
    c.restore()
def drift49(c, t, y0, y1, a=.5, n=26, seed=8, v=900, col=(.86, .92, 1)):
    """Snow that the wind drives low over the ground."""
    R = random.Random(seed)
    for i in range(n): y, L_, p, w = R.uniform(y0, y1), R.uniform(90, 300), R.uniform(0, 1800), R.uniform(2.5, 7); x = (p + t * v * R.uniform(.7, 1.3)) % 1900 - 400; yy = y + 10 * math.sin(x * .008 + p); line(c, [(x, yy), (x + L_ * .5, yy - 5), (x + L_, yy + 2)], w, col, a * R.uniform(.3, 1))
# ---------------- the street ----------------
LAMPS = [(i + 1, 1 if i % 2 else -1, 26.0 + 11.0 * i) for i in range(12)]      # number, side (1 right, -1 left), how far down the street
HOME_Z = 166.0
LIT_ALL = (1.0,) * 10 + (0.0, 0.0)
class Street49:
    """A camera in the street. x, y, z in meters (y: how high), f: how long the lens is, hx, hy: where the end of the street lies in the picture."""
    def __init__(s, x=0.0, y=3.5, z=0.0, f=1700.0, hx=540.0, hy=735.0): s.x, s.y, s.z, s.f, s.hx, s.hy = x, y, z, f, hx, hy
    def k(s, Z): return s.f / max(.6, Z - s.z)
    def P(s, X, Y, Z): k = s.k(Z); return (s.hx + (X - s.x) * k, s.hy - (Y - s.y) * k)
SKY49 = {'night': (('060A26', 0), ('0C1440', .42), ('1D2A6C', .78), ('3A4A9A', 1)), 'day': (('4F86CE', 0), ('8FBBE8', .45), ('E9D7C6', .80), ('FFE7B0', 1)), 'eve': (('0A0C2C', 0), ('17174C', .42), ('33286E', .78), ('6B4A8E', 1))}
HOUSE49 = ('4A5A8E', '6A4A72', '3F6A7A', '7A5A4A', '54648A', '6E5272', '40707A', '70604E', '4E5C92', '644C74', '3E6672', '5A5E8A')
def sky49(c, tod, hy, stars=True):
    def d(g):
        G = cairo.LinearGradient(0, 0, 0, 1200); [G.add_color_stop_rgb(p, *rgb(q)) for q, p in SKY49[tod]]; g.set_source(G); g.paint(); R = random.Random(12)
        if tod != 'day' and stars:
            for _ in range(150): x, y, r = R.uniform(0, 1400), 1100 * R.random() ** 1.6, R.uniform(1.0, 3.2); g.new_path(); g.arc(x, y, r, 0, 7); g.set_source_rgba(1, 1, 1, R.uniform(.25, .95) * (1 - y / 1250)); g.fill()
    s = tex49('sky' + tod, 1400, 1210, d); c.set_source_surface(s, -160, hy - 1150); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
def col49(v, tod, k=.0):
    """A colour in the light of the hour; k: how much of the porch light falls on it."""
    q = q48(v); return mix(q, (1, .96, .86), .10) if tod == 'day' else mix(mix(mul49(q, (.42, .46, .78)), (.05, .07, .20), .22), rgb('E8A65A'), k)
def mul49(a, b): return tuple(x * y for x, y in zip(a, b))
def quad49(c, P_, col, lw=0, ink=None):
    poly(c, P_); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if lw: fill_stroke(c, col, lw, ink or INK)
    else: fillc(c, col)
def house49(c, v, n, m, z0, tod='night', porch=0.0, awake=0.0, t=0.0, smoke=True, col=None, who=None):
    """A house beside the street. m: which side; z0: where it begins; porch: its light; awake: the windows. Its porch looks at the street."""
    if z0 - v.z < 6: return
    P = v.P; k = v.k(z0); X0, X1, Zb = 10.4, 19.5, z0 + 8.0; q = col49(col or HOUSE49[(n * 5) % 12], tod); ink = INK if tod == 'day' else (.05, .06, .18); lw = max(1.1, .125 * k); sn = rgb('F8FAFF') if tod == 'day' else mix(rgb('93A6EA'), PORCH, .22 * porch); sd = mix(q, ink, .34); H_ = 3.7; R_ = 7.2; xm = (X0 + X1) / 2
    quad49(c, [P(m * X0, 0, z0), P(m * X0, H_, z0), P(m * X0, H_, Zb), P(m * X0, 0, Zb)], mix(sd, PORCH, .45 * porch), lw, ink)      # the side at the street
    quad49(c, [P(m * (X0 - .8), H_ - .4, z0 - .5), P(m * xm, R_, z0 - .5), P(m * xm, R_, Zb), P(m * (X0 - .8), H_ - .4, Zb)], mix(sn, ink, .16), lw, ink)      # the roof, full of snow
    quad49(c, [P(m * X0, 0, z0), P(m * X0, H_, z0), P(m * xm, R_ - .3, z0), P(m * X1, H_, z0), P(m * X1, 0, z0)], q, lw, ink)      # the side that looks at us
    path(c, ('M', *P(m * (X0 - .9), H_ - .55, z0 - .5)), ('L', *P(m * (X0 - .8), H_ + .35, z0 - .5)), ('L', *P(m * (xm - .5), R_ + .75, z0 - .5)), ('C', *P(m * (xm - .2), R_ + .95, z0 - .5), *P(m * (xm + .2), R_ + .95, z0 - .5), *P(m * (xm + .5), R_ + .75, z0 - .5)), ('L', *P(m * (X1 + .8), H_ + .35, z0 - .5)), ('L', *P(m * (X1 + .9), H_ - .55, z0 - .5)), ('L', *P(m * xm, R_ - .35, z0 - .5)), 'Z'); fill_stroke(c, sn, lw, ink)
    w = mix(rgb('26306A') if tod != 'day' else rgb('7FA6D8'), rgb('FFCB6A'), awake); a, b = P(m * (xm - 1.3), 2.9, z0), P(m * (xm + 1.3), 1.1, z0); rr(c, min(a[0], b[0]), a[1], abs(b[0] - a[0]), b[1] - a[1], .12 * k); fill_stroke(c, w, lw * .9, ink); line(c, [P(m * xm, 2.9, z0), P(m * xm, 1.1, z0)], lw * .6, ink); line(c, [P(m * (xm - 1.6), 1.05, z0), P(m * (xm + 1.6), 1.05, z0)], .30 * k, sn)
    if awake > .1 and tod != 'day': spot49(c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 3.0 * k, 2.4 * k, PORCH, .40 * awake)
    if who: who(c, *P(m * xm, 1.1, z0), k)
    za, zb = z0 + 1.2, z0 + 6.4; quad49(c, [P(m * X0, .1, za + 1.4), P(m * X0, 2.6, za + 1.4), P(m * X0, 2.6, zb - 1.4), P(m * X0, .1, zb - 1.4)], mix(rgb('FFB04A') if porch > .3 else mix(q, ink, .1), sd, .1 if porch > .3 else .5), lw * .8, ink)      # the door
    for z in (zb, za): line(c, [P(m * 8.2, 0, z), P(m * 8.2, 2.9, z)], max(1.2, .17 * k), ink)
    quad49(c, [P(m * 7.9, 2.8, za - .2), P(m * 7.9, 3.3, za - .2), P(m * 7.9, 3.3, zb + .2), P(m * 7.9, 2.8, zb + .2)], mix(sn, ink, .12), lw, ink); quad49(c, [P(m * 7.9, 2.8, za - .2), P(m * 7.9, 3.35, za - .2), P(m * X0, 3.9, za - .2), P(m * X0, 2.8, za - .2)], sn, lw, ink)      # its small roof
    if smoke: x, y = P(m * (xm + 1.9), R_ - .6, z0 + 3); kk = v.k(z0 + 3); quad49(c, [(x - .5 * kk, y + 1.2 * kk), (x - .5 * kk, y - 1.0 * kk), (x + .5 * kk, y - 1.0 * kk), (x + .5 * kk, y + 1.2 * kk)], mix(rgb('7A5058'), ink, .4 if tod != 'day' else 0), lw * .9, ink); rr(c, x - .65 * kk, y - 1.3 * kk, 1.3 * kk, .45 * kk, .2 * kk); fill_stroke(c, sn, lw * .8, ink)
def fir49(c, v, X, Z, h=5.0, tod='night', seed=0):
    """A fir with snow on it, between two houses."""
    if Z - v.z < 5: return
    x, y = v.P(X, 0, Z); k = v.k(Z); s = h * k; ink = INK if tod == 'day' else (.05, .06, .18); g = col49('3E7A6A', tod); sn = rgb('FFFFFF') if tod == 'day' else rgb('A3B4F0'); lw = max(1.0, .11 * k); line(c, [(x, y), (x, y - s * .2)], s * .09, ink)
    for i, (a, b, w) in enumerate(((.12, .58, .34), (.36, .82, .26), (.62, 1.06, .18))): poly(c, [(x - s * w, y - s * a), (x, y - s * b), (x + s * w, y - s * a)]); fill_stroke(c, mix(g, ink, .10 * (2 - i)), lw, ink); path(c, ('M', x - s * w * .62, y - s * lerp(a, b, .38)), ('L', x, y - s * b), ('L', x + s * w * .62, y - s * lerp(a, b, .38)), ('C', x + s * w * .36, y - s * lerp(a, b, .22), x + s * w * .16, y - s * lerp(a, b, .52), x, y - s * lerp(a, b, .30)), ('C', x - s * w * .16, y - s * lerp(a, b, .52), x - s * w * .36, y - s * lerp(a, b, .22), x - s * w * .62, y - s * lerp(a, b, .38)), 'Z'); fillc(c, sn)
def porchlight49(c, v, m, z0, on, t=0.0, seed=0, tod='night'):
    """What comes out of a porch when its light goes on: a glow, a warm patch on the snow and a golden pillar."""
    if on <= .01 or z0 - v.z < 4 or tod == 'day': return
    z = z0 + 3.4; x, y = v.P(m * 7.5, 2.35, z); k = v.k(z); gx, gy = v.P(m * 6.6, 0, z); G = rgb('FF9A2E'); spot49(c, gx, gy, 5.6 * k, 1.5 * k, G, .85 * on); pillar49(c, x, y - .4 * k, 3.6 * k, 24.0 * k * min(1.1, .3 + .7 * on), G, min(1, .95 * on), t, seed + 30); pillar49(c, x, y - .4 * k, 1.6 * k, 20.0 * k * min(1.1, .3 + .7 * on), PORCH, .8 * min(1, on), t, seed + 31); spot49(c, x, y, 4.6 * k, 4.6 * k, G, .80 * on); c.new_path(); c.arc(x, y, max(2.0, .30 * k), 0, 7); fillc(c, 'FFF0C0', min(1, on))
def post49(c, v, n, m, Z, on=1.0, t=0.0, tod='night', broken=False, plate=True, ice=0.0, ribbon=0.0, front=True):
    """Streetlight number n: a post with a round lamp, like a small moon on a stick, with a cap of snow and a number."""
    if Z - v.z < 3.0: return
    P = v.P; k = v.k(Z); x, y0 = P(m * 5.4, 0, Z); ink = INK if tod == 'day' else (.04, .05, .16); lw = max(1.1, .10 * k); y1 = P(0, 6.0, Z)[1]; r = .62 * k; pc = col49('5A6890', tod); pc = mix(pc, COLD, .16 * on)
    line(c, [(x, y0), (x, y1 + r)], .34 * k, ink); line(c, [(x, y0), (x, y1 + r)], .16 * k, pc); rr(c, x - .42 * k, y0 - .75 * k, .84 * k, .75 * k, .12 * k); fill_stroke(c, pc, lw, ink); oval(c, x, y0, 1.15 * k, .26 * k); fillc(c, mix(rgb('F4F8FF'), rgb('6E80CC'), .0 if tod == 'day' else .45 * (1 - .6 * on)))
    rr(c, x - .30 * k, y1 + r * .82, .60 * k, .34 * k, .08 * k); fill_stroke(c, pc, lw, ink); cy = y1
    if broken:
        c.new_path(); c.arc(x, cy, r, 0, 7); fill_stroke(c, col49('3A4470', tod) if tod != 'day' else rgb('B9C6DC'), lw, ink); poly(c, [(x - r * .5, cy - r * .55), (x - r * .05, cy - r * .30), (x + r * .42, cy - r * .70), (x + r * .30, cy - r * .05), (x + r * .62, cy + r * .28), (x + r * .02, cy + r * .20), (x - r * .30, cy + r * .58), (x - r * .24, cy + r * .02)]); fillc(c, (.02, .03, .10))
    else: c.new_path(); c.arc(x, cy, r, 0, 7); fill_stroke(c, mix(rgb('55649C') if tod != 'day' else rgb('E6EEFA'), rgb('F2F8FF'), on), lw, ink)
    path(c, ('M', x - r * .92, cy - r * .42), ('C', x - r * .8, cy - r * 1.5, x + r * .8, cy - r * 1.5, x + r * .92, cy - r * .42), ('C', x + r * .5, cy - r * .62, x - r * .5, cy - r * .62, x - r * .92, cy - r * .42), 'Z'); fill_stroke(c, rgb('FFFFFF') if tod == 'day' else mix(rgb('9FB2F0'), (1, 1, 1), .6 * on), lw * .8, ink)
    if ice > .02:
        R = random.Random(n); rr(c, x - .30 * k, lerp(y0, y1, ice), .60 * k, y0 - lerp(y0, y1, ice), .2 * k); fillc(c, 'BFE8FF', .55); [line(c, [(x + a * r, cy + r * .5), (x + a * r, cy + r * (.5 + b * ice))], max(1, .13 * k), rgb('D8F4FF'), .95) for a, b in ((-.7, .9), (-.25, 1.5), (.25, 1.1), (.7, 1.6))]
    if plate and k > 6: w, h = .98 * k, 1.05 * k; yy = P(0, 3.0, Z)[1]; rr(c, x - w / 2, yy - h / 2, w, h, .16 * k); fill_stroke(c, mix(col49('F4F6FF', tod), (1, 1, 1), .22 + .62 * on) if tod != 'day' else rgb('FFFFFF'), lw, ink); text(c, str(n), x, yy + .33 * k, .92 * k, (.07, .09, .26))
    if ribbon: bow(c, x, P(0, 4.3, Z)[1], .95 * k * ribbon, t, .8, .95)
def lamplight49(c, v, n, m, Z, on, t=0.0, col=COLD, tod='night'):
    """The light of a streetlight: a patch on the snow, a glow, and the pillar above it."""
    if on <= .01 or Z - v.z < 3.0 or tod == 'day': return
    k = v.k(Z); x, y = v.P(m * 5.4, 6.0, Z); gx, gy = v.P(m * 4.4, 0, Z); spot49(c, gx, gy, 5.2 * k, 1.3 * k, col, .50 * on); pillar49(c, x, y - .5 * k, 2.1 * k, 20 * k * (.35 + .65 * min(1, on)), col, .66 * min(1, on), t, n); spot49(c, x, y, 3.0 * k, 3.0 * k, col, .52 * on); c.new_path(); c.arc(x, y, .60 * k, 0, 7); c.set_source_rgba(.97, .99, 1, min(1, on)); c.fill()
def ground49(c, v, tod='night', tracks=True):
    """The street and the snow on both sides of it."""
    P = v.P; hy = v.hy; F, N_ = 400.0, v.z + min(4.2, max(.7, .92 * v.y * v.f / (1920 - v.hy))); nt = tod != 'day'; g = cairo.LinearGradient(0, hy, 0, 1920); a, b = (('56659F', '232F6E') if tod == 'night' else ('66589C', '2A2A66')) if nt else ('F6EBDD', 'D6E4F8'); g.add_color_stop_rgb(0, *rgb(a)); g.add_color_stop_rgb(1, *rgb(b)); c.rectangle(-300, hy - 1, 1700, 1500); c.set_source(g); c.fill()
    g = cairo.LinearGradient(0, hy, 0, 1700); a, b = (('4A5690', '1A2358') if tod == 'night' else ('5A4C8C', '20204E')) if nt else ('D9DCE8', 'B4C4DE'); g.add_color_stop_rgb(0, *rgb(a)); g.add_color_stop_rgb(1, *rgb(b)); poly(c, [P(-4.0, 0, F), P(4.0, 0, F), P(4.0, 0, N_), P(-4.0, 0, N_)]); c.set_source(g); c.fill()
    for m in (-1, 1): quad49(c, [P(m * 4.0, 0, F), P(m * 4.0, .55, F), P(m * 4.0, .55, N_), P(m * 4.0, 0, N_)], (rgb('2C3A7C') if nt else rgb('B9C9E6'))); quad49(c, [P(m * 4.0, .55, F), P(m * 5.0, .75, F), P(m * 5.0, .75, N_), P(m * 4.0, .55, N_)], (rgb('7486C8') if nt else rgb('FFFFFF')))
    if tracks: [quad49(c, [P(x, 0, F), P(x + .28, 0, F), P(x + .28, 0, N_), P(x, 0, N_)], (rgb('151C4A') if nt else rgb('9CB0D2'))) for x in (-2.5, -1.2, .92, 2.2)]
def far49(c, v, tod='night', porch=0.0, awake=0.0, t=0.0, z=HOME_Z):
    """His own house, across the end of the street. Number 12."""
    P = v.P; k = v.k(z); q = col49('4E96C8', tod, .10 * porch); ink = INK if tod == 'day' else (.04, .05, .16); lw = max(1.2, .20 * k); sn = rgb('FFFFFF') if tod == 'day' else rgb('A3B4F0'); x0, x1 = -6.6, 6.6
    quad49(c, [P(x0, 0, z), P(x0, 6.0, z), P(x1, 6.0, z), P(x1, 0, z)], q, lw, ink); path(c, ('M', *P(x0 - 1.3, 5.4, z)), ('L', *P(0, 13.0, z)), ('L', *P(x1 + 1.3, 5.4, z)), ('L', *P(x1 + 1.3, 6.8, z)), ('C', *P(4.0, 9.6, z), *P(2.0, 12.8, z), *P(0, 14.2, z)), ('C', *P(-2.0, 12.8, z), *P(-4.0, 9.6, z), *P(x0 - 1.3, 6.8, z)), 'Z'); quad49(c, [P(x0, 5.8, z), P(0, 13.0, z), P(x1, 5.8, z)], q, lw, ink)
    path(c, ('M', *P(x0 - 1.4, 5.2, z)), ('L', *P(x0 - 1.3, 6.6, z)), ('L', *P(-.5, 14.2, z)), ('L', *P(.5, 14.2, z)), ('L', *P(x1 + 1.3, 6.6, z)), ('L', *P(x1 + 1.4, 5.2, z)), ('L', *P(0, 12.6, z)), 'Z'); fill_stroke(c, sn, lw, ink); w = mix(rgb('26306A') if tod != 'day' else rgb('7FA6D8'), rgb('FFCB6A'), awake)
    for X, Y, r in ((-3.9, 3.4, 1.35), (3.9, 3.4, 1.35), (0, 8.4, 1.2)): a = P(X - r, Y + r, z); rr(c, a[0], a[1], 2 * r * k, 2 * r * k, .2 * k); fill_stroke(c, w, lw * .9, ink)
    a, b = P(-1.35, 4.4, z), P(1.35, 0, z); rr(c, a[0], a[1], b[0] - a[0], b[1] - a[1], .2 * k); fill_stroke(c, mix(col49('F2B63C', tod), rgb('FFC35A'), porch), lw, ink)
    if porch > .01 and tod != 'day': G = rgb('FF9A2E'); x, y = P(0, 5.2, z); gx, gy = P(0, 0, z - 6); spot49(c, gx, gy, 12 * k, 2.4 * k, G, .9 * porch); pillar49(c, x, y - .4 * k, 5.6 * k, 40 * k, G, .95 * porch, t, 77); pillar49(c, x, y - .4 * k, 2.4 * k, 34 * k, PORCH, .8 * porch, t, 78); spot49(c, x, y, 8 * k, 8 * k, G, .85 * porch); c.new_path(); c.arc(x, y, .7 * k, 0, 7); fillc(c, 'FFF0C0')
def three_suns49(c, x, y, r, a=1.0):
    """A cold sunrise with sun dogs: the sun, a ring around it, and two more suns on the ring."""
    glow(c, x, y, r * 9, rgb('FFE7A0'), .75 * a); c.set_line_width(r * .34)
    for q, w, al in ((rgb('FFD9A0'), .34, .55), (rgb('FFF6DC'), .16, .8)): c.new_path(); c.arc(x, y, r * 4.9, math.pi * 1.0, math.pi * 2.0); c.set_source_rgba(*q, al * a); c.set_line_width(r * w); c.stroke()
    for m in (-1, 1): glow(c, x + m * r * 4.9, y, r * 2.4, rgb('FFDF9A'), .95 * a); oval(c, x + m * r * 4.9, y, r * .34, r * .62); fillc(c, 'FFF6D6', a); oval(c, x + m * r * 4.62, y, r * .12, r * .55); fillc(c, 'FF9A6A', .75 * a)
    pillar49(c, x, y, r * 2.6, r * 9, rgb('FFE2A0'), .9 * a); c.new_path(); c.arc(x, y, r, 0, 7); fillc(c, 'FFF9E2', a)
def street49(c, t, v=None, tod='night', lamps=LIT_ALL, porch=(), awake=(), home=(0, 0), ribbon=0.0, plates=True, people=None, first=1, suns=1.0, ice=(), carlight=0.0, between=None, houses=True, back=False):
    """The whole street. lamps: how bright each of the twelve is; porch: {house: light}; awake: {house: windows}; home: (porch, windows) of his own house; people: a function (c, v, number) that draws whoever stands in front of house number n; between: a function (c, v, Z) called from far to near."""
    v = v or Street49(); porch = dict(porch); awake = dict(awake); ice = dict(ice); sky49(c, tod, v.hy)
    if tod == 'day': three_suns49(c, v.hx, v.hy - 40 * v.f / 1700, 56 * v.f / 1700, suns)
    c.save(); c.rectangle(-300, v.hy - 1, 1700, 2200); c.clip(); ground49(c, v, tod); c.restore()
    [quad49(c, [(v.hx - w, v.hy + 2), (v.hx - w, v.hy - h), (v.hx - w * .3, v.hy - h * 1.25), (v.hx + w * .4, v.hy - h * .9), (v.hx + w, v.hy - h * 1.1), (v.hx + w, v.hy + 2)], q) for w, h, q in ((900, 34 * v.f / 1700, col49('4A5C8E', tod)),)]
    if not back: far49(c, v, tod, home[0], home[1], t)
    for n, m, Z in (reversed(LAMPS) if not back else [(q, -w, 26.0 + 11.0 * (12 - q)) for q, w, _ in LAMPS]):
        on = lamps[n - 1]
        if houses and n < 11: fir49(c, v, -m * 11.5, Z + 7, 6.2 + (n * 7 % 3) * .5, tod); fir49(c, v, -m * 8.4, Z + 9, 3.4, tod); house49(c, v, n, m, Z + .8, tod, porch.get(n, 0), awake.get(n, 0), t); porchlight49(c, v, m, Z + .8, porch.get(n, 0), t, n, tod); people(c, v, n, m, Z + .8) if people else None
        post49(c, v, n, m, Z, on, t, tod, broken=(n > 10 and on < .02), plate=plates, ice=ice.get(n, 0), ribbon=ribbon if n == 11 else 0); lamplight49(c, v, n, m, Z, on, t, tod=tod)
        if between: between(c, v, Z)

# ---------------- his nose, and what people put on him ----------------
SC49 = tuple(rgb(q) for q in ('F48FB4', 'FFF3DC', '7E4A9E', 'FFD166'))      # the scarf: pink, cream, plum, yellow. Nothing here is red: red is the nose, and the ribbon
def nose49(c, x, y, r, k=1.0, white=0.0, t=0.0, skin=None):
    """A round nose. He only has one when he is cold. r: his head; k: how red; white: it has gone too far."""
    if k <= .02: return
    q = mix(mix(skin or MOON, NOSE, min(1, k)), rgb('F2F5F0'), white); a = r * .165 * (.55 + .45 * min(1.15, k)) * (1 + .05 * math.sin(t * 7) * (1 - white)); (glow(c, x, y, a * 3.4, rgb('FF5A5A'), .50 * min(1, k) * (1 - white)) if k > .5 else None)
    c.new_path(); c.arc(x, y, a, 0, 7); fs48(c, q, r * .075); oval(c, x - a * .34, y - a * .38, a * .30, a * .20, -.5); fillc(c, (1, 1, 1), .85)
    if white > .3: R = random.Random(2); [line(c, [(x + a * .75 * math.cos(b), y + a * .75 * math.sin(b)), (x + a * 1.35 * math.cos(b), y + a * 1.35 * math.sin(b))], r * .035, rgb('DDF3FF'), white) for b in [i * math.pi / 5 + R.uniform(-.1, .1) for i in range(10)]]
def dense49(P, n=10):
    """More points between the points (Catmull-Rom), so that a band can bend."""
    Q = []; P = [P[0]] + list(P) + [P[-1]]
    for i in range(1, len(P) - 2):
        a, b, d, e = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n): u = j / n; Q.append(tuple(.5 * (2 * b[q] + (d[q] - a[q]) * u + (2 * a[q] - 5 * b[q] + 4 * d[q] - e[q]) * u * u + (3 * b[q] - a[q] - 3 * d[q] + e[q]) * u ** 3) for q in (0, 1)))
    return Q + [P[-2]]
def band49(c, P, w, lw, off=0.0, fringe=(False, False), lit=1.0, knit=True, step=.62, cols=SC49, ink=INK):
    """A striped, knitted band along the points P."""
    q = [mt(v, lit) if lit < .99 else v for v in cols]
    for i, e in enumerate(fringe):
        if e: a, b = (P[0], P[min(3, len(P) - 1)]) if i == 0 else (P[-1], P[-min(4, len(P))]); d = math.atan2(a[1] - b[1], a[0] - b[0]); nx, ny = -math.sin(d), math.cos(d); [line(c, [(a[0] + nx * w * z, a[1] + ny * w * z), (a[0] + nx * w * z * 1.15 + math.cos(d) * w * .55, a[1] + ny * w * z * 1.15 + math.sin(d) * w * .55)], ww, col) for ww, col in ((w * .20 + lw, ink), (w * .13, q[0])) for z in (-.36, -.12, .12, .36)]
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_BUTT); c.new_path(); c.move_to(*P[0]); [c.line_to(*a) for a in P[1:]]; c.set_source_rgb(*ink); c.set_line_width(w + lw * 2); c.stroke()
    acc = off * w; k = None; run = [P[0]]
    def put(run, k): c.new_path(); c.move_to(*run[0]); [c.line_to(*a) for a in run[1:]]; c.set_source_rgb(*q[k % len(q)]); c.set_line_width(w); c.stroke()
    for a, b in zip(P, P[1:]):
        L_ = math.hypot(b[0] - a[0], b[1] - a[1]); kk = int(acc // (w * step))
        if k is not None and kk != k: put(run, k); run = [a]
        k = kk; run.append(b); acc += L_
    put(run, k)
    if knit and w > 26:
        acc = 0
        for a, b in zip(P, P[1:]):
            L_ = math.hypot(b[0] - a[0], b[1] - a[1]); acc += L_
            if acc > w * .30: acc = 0; d = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(d), math.cos(d); [line(c, [(b[0] + nx * w * z - math.cos(d) * w * .07, b[1] + ny * w * z - math.sin(d) * w * .07), (b[0] + nx * w * (z + .10), b[1] + ny * w * (z + .10)), (b[0] + nx * w * (z + .20) - math.cos(d) * w * .07, b[1] + ny * w * (z + .20) - math.sin(d) * w * .07)], max(1.4, w * .035), ink, .20) for z in (-.42, -.10, .22)]
def scarf49(c, x, y, r, t=0.0, up=1.0, wraps=3, tail=1.0, k=1.0, lit=1.0, wind=0.0, side=-1):
    """The scarf around his neck, seen from the front. up: 1 it covers his mouth and his nose, 0 somebody has pulled it down. k: 0 to 1, how far it is wound."""
    lw = r * .055; w = r * .46
    if tail > .02:
        s_ = 6 * math.sin(t * 2.2) + 40 * wind * math.sin(t * 6); P = dense49([(x + side * r * .55, y + r * 1.25), (x + side * r * .66, y + r * 1.9), (x + side * r * .60 + s_ * .4, y + r * lerp(2.0, 2.8, tail)), (x + side * r * .66 + s_, y + r * lerp(2.1, 3.9, tail))]); band49(c, P, w * .92, lw, .3, (False, True), lit)
    for j in range(wraps):
        kk = clamp(k * wraps - j)
        if kk <= .01: continue
        yy = y + r * (1.36 - .30 * j) - r * .34 * up * (j == wraps - 1) - r * .16 * up * (j == wraps - 2); wd = r * (1.16 - .03 * j); P = []
        for i in range(25): u = -1 + 2 * i / 24 * kk; P.append((x + wd * u * side * -1, yy + r * .26 * (1 - u * u) - r * .10))
        band49(c, P, w, lw, .4 * j, (False, False), lit)
def phones49(c, x, y, r, t=0.0, lit=1.0, col='B6E84A', beat=0.0):
    """Big headphones over his cap. They are still warm from somebody else, and a little too loud."""
    ink = mink(lit) if lit < .99 else INK; q = mt(col, lit) if lit < .99 else rgb(col); a0, a1 = math.pi * 1.06, math.pi * 1.94; R_ = r * 1.36; cy = y - r * .02
    for w, col_ in ((r * .30, ink), (r * .17, mix(q, ink, .72))): c.new_path(); c.arc(x, cy, R_, a0, a1); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col_); c.set_line_width(w); c.stroke()
    c.new_path(); c.arc(x, cy, R_, math.pi * 1.28, math.pi * 1.72); c.set_source_rgb(*q); c.set_line_width(r * .17); c.stroke()
    for m in (-1, 1):
        b = 1 + .05 * beat; rr(c, x + m * r * 1.02 - r * .15 - (r * .20 if m < 0 else 0), y - r * .36, r * .50, r * .92, r * .20); fs48(c, mix(q, ink, .80), r * .09, ink); X = x + m * r * 1.30; rr(c, X - r * .20 * b, y - r * .44 * b, r * .40 * b, r * 1.08 * b, r * .19); fs48(c, q, r * .10, ink); line(c, [(X, y - r * .18), (X, y + r * .30)], r * .06, mix(q, ink, .5))
        if beat > .1: [(c.new_path(), c.arc(X + m * r * .08, y + r * .1, r * (.52 + .24 * i) * (1 + .1 * beat), -.6 if m > 0 else math.pi - .6, .6 if m > 0 else math.pi + .6), st48(c, SUN_L, r * .07, beat * (1 - .35 * i))) for i in (0, 1)]
def croc49(c, x, y, r, rot=0.0, open_=.5, m=1, look=(0, 0), lit=1.0, cuff=True, blink=0.0):
    """An oven mitt that is a crocodile. It looks along rot; m: -1 turns it upside down (so that its eye stays on top when it looks to the left)."""
    if r < 1: return
    ink = mink(lit) if lit < .99 else INK; q = lambda v: mt(v, lit) if lit < .99 else rgb(v); c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r * m); lw = .085; g, g2 = q('62BE5C'), q('3E944C')
    if cuff: rr(c, -1.42, -.50, .52, 1.0, .12); fs48(c, q('FFF3DC'), lw, ink); [line(c, [(-1.34 + .12 * i, -.40), (-1.34 + .12 * i, .40)], .035, q('F2A85A'), .9) for i in range(4)]
    def jaw(up, a):
        c.save(); c.translate(-.55, .05); c.rotate(a); c.translate(.55, -.05)
        if up: path(c, ('M', -1.0, .10), ('C', -1.06, -.55, -.66, -.62, -.30, -.52), ('C', .10, -.42, .60, -.40, .92, -.36), ('C', 1.22, -.32, 1.24, .02, 1.0, .08), ('L', -.4, .12), 'Z')
        else: path(c, ('M', -1.0, .02), ('C', -1.04, .50, -.70, .56, -.36, .48), ('C', .10, .40, .55, .38, .82, .32), ('C', 1.02, .28, 1.02, .08, .86, .06), ('L', -.4, .04), 'Z')
        fs48(c, g if up else g2, lw, ink); T = [(-.15 + .21 * i, .07 if up else .06) for i in range(6 if up else 5)]
        for a_, b_ in T: poly(c, [(a_ - .085, b_), (a_ + .085, b_), (a_, b_ + (.20 if up else -.18))]); fs48(c, q('FFFFFF'), .045, ink)
        if up: [(oval(c, X, Y, .05, .035), fillc(c, ink)) for X, Y in ((1.02, -.22),)]; [(c.new_path(), c.arc(X, -.56, .10, math.pi, 0), fs48(c, g2, .06, ink)) for X in (-.02, .26, .54)]
        c.restore()
    if open_ > .05: path(c, ('M', -.5, .06), ('L', .80, -.02 - .62 * open_), ('L', .72, .10 + .50 * open_), 'Z'); fillc(c, q('7E2E48'))
    jaw(False, .50 * open_); jaw(True, -.62 * open_); c.save(); c.translate(-.55, .05); c.rotate(-.62 * open_); c.translate(.55, -.05); c.new_path(); c.arc(-.42, -.60, .25, 0, 7); fs48(c, q('FFFDF0'), lw, ink)
    if blink > .5: line(c, [(-.60, -.60), (-.24, -.60)], .08, ink)
    else: c.new_path(); c.arc(-.38 + .09 * look[0], -.58 + .08 * look[1], .115, 0, 7); fillc(c, ink); c.new_path(); c.arc(-.34 + .09 * look[0], -.63 + .08 * look[1], .04, 0, 7); fillc(c, (1, 1, 1))
    c.restore(); c.restore()
def fringe_snow49(c, x, y, r, a=1.0, seed=4):
    """Frost on the edge of the cap and on the cheeks."""
    R = random.Random(seed); [(poly(c, [(x + r * (u - .035), y - r * .42 - r * .05 * (1 - u * u)), (x + r * (u + .035), y - r * .42 - r * .05 * (1 - u * u)), (x + r * u, y - r * .42 + r * q - r * .05 * (1 - u * u))]), fillc(c, 'DDF2FF', a)) for u, q in [(-.90 + .125 * i, R.uniform(.05, .17)) for i in range(9)]]
def cold49(c, x, y, r, t=0.0, nose=1.0, white=0.0, scarf=0.0, up=1.0, phones=0.0, mitts=0.0, hands=(None, None), frost=0.0, beat=0.0, shiver=0.0, bends=(1, -1), tail=1.0, crocs=((0, .5), (0, .5)), wind=0.0, pack=True, nx=0.0, **face):
    """Our hero from the waist up, with everything that people have put on him so far. hands: like bust, in units of r from the middle of his head."""
    x += shiver * r * .020 * math.sin(t * 58); y += shiver * r * .010 * math.sin(t * 47 + 1); look = face.get('look', (0, 0)); bust(c, x, y, r, t, hands=(None, None), pack=pack, **face); tl = face.get('tilt', 0.0); (fringe_snow49(c, x, y, r, frost) if frost > .02 else None)
    nxy = (x + look[0] * r * .15 - math.sin(tl) * r * .27 + nx * r, y + r * .27 + look[1] * r * .10); nose49(c, *nxy, r, nose, white, t)
    if scarf > .01: scarf49(c, x, y, r, t, up, tail=tail * ramp(scarf, .7, 1), k=scarf, wind=wind)
    if phones > .01: phones49(c, x, y - r * 1.6 * (1 - ease(phones)), r, t, beat=beat)
    for i, m in ((0, -1), (1, 1)):
        if hands[i]:
            a = (x + m * r * .82, y + r * 1.75); h = (x + hands[i][0] * r, y + hands[i][1] * r); sleeve(c, a, h, r, bends[i])
            if mitts > .01: e = joint(*a, *h, r * 1.15, r * 1.1, bends[i]); rot, op = crocs[i]; d = math.atan2(h[1] - e[1], h[0] - e[0]) + rot; croc49(c, h[0] + math.cos(d) * r * .45, h[1] + math.sin(d) * r * .45, r * .62 * out_back(mitts, 1.6), d, op, 1 if math.cos(d) >= 0 else -1, (.6, 0))
    return nxy
def ball49(c, x, y, s, t=0.0, nose=1.0, scarf=0.0, up=1.0, phones=0.0, mitts=0.0, beat=0.0, wind=0.0, crocs=((0, .4), (0, .4)), **k):
    """The same from head to foot. x, y: the ground between his feet, s: how tall."""
    H_ = k.get('hands') or ((-0.15, 0.19), (0.15, 0.19)); r = heropack(c, x, y, s, t, **k); hx, hy = r['head']; R_ = r['r']; look = k.get('look', (0, 0)); nose49(c, hx + look[0] * R_ * .15, hy + R_ * .27 + look[1] * R_ * .1, R_, nose, 0, t)
    if scarf: scarf49(c, hx, hy, R_, t, up, tail=.55, wind=wind, side=-k.get('facing', 1))
    if phones: phones49(c, hx, hy, R_, t, beat=beat)
    if mitts: [croc49(c, r['shoulder'][0] + h[0] * s, r['shoulder'][1] + h[1] * s, R_ * .55, q[0] if h[0] >= 0 else math.pi + q[0], q[1], 1 if h[0] >= 0 else -1) for h, q in zip(H_, crocs)]
    return r
def back49(c, x, y, s, t=0.0, walk=0.0, scarf=0.0, phones=0.0, mitts=0.0, arms=((-.16, .20), (.16, .20)), extra=0.0, tilt=0.0, sun=None, lit=1.0, ribbon=1.0, wave=None, wind=1.0, sway=1.0):
    """Our hero from behind, from head to foot. walk: how fast he goes; extra: 1 he carries new things home (a hat, a drum, two loaves of bread)."""
    p = t * 7.0 * walk; r = s * .185; w = s * .050; bob = s * .012 * abs(math.sin(p)) * (walk > 0); x += sway * s * .010 * math.sin(p) * (walk > 0); hip = (x, y - s * .32 - bob); sh = (x, hip[1] - s * .24); hd = (x, sh[1] - r); q = lambda v: mt(v, lit) if lit < .99 else q48(v); ink = mink(lit) if lit < .99 else INK
    for m in (-1, 1): up_ = max(0, math.sin(p + (0 if m > 0 else math.pi))) * s * .055 * (walk > 0); f = (x + m * s * .075, y - s * .02 - up_); line(c, [hip, (x + m * s * .078, (hip[1] + f[1]) / 2), f], w * 1.15, ink); rr(c, f[0] - s * .042, f[1] - s * .034, s * .084, s * .058, s * .024); fs48(c, q(EMBER), w * .42, ink)
    arms = list(arms); arms = [wave if wave and i == 1 else a for i, a in enumerate(arms)]
    for i, h in enumerate(arms):
        m = (-1, 1)[i]; sw = s * .035 * math.sin(p + (0 if m > 0 else math.pi)) * (walk > 0); h = (sh[0] + h[0] * s, sh[1] + h[1] * s + sw); a = (sh[0] + m * s * .05, sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, -m if h[1] > sh[1] else m); line(c, [a, e, h], w * 1.75, ink); line(c, [a, e, h], w * .98, q(TEAL)); c.new_path(); c.arc(*h, w * .80, 0, 7); fs48(c, q(EMBER), w * .42, ink)
        if mitts: croc49(c, h[0], h[1] + s * .02, r * .52, math.pi / 2 if h[1] > sh[1] else -math.pi / 2, .3 + .2 * math.sin(t * 5 + i), m, lit=lit)
    line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .185, ink); line(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .142, q(TEAL))
    if scarf: P = dense49([(x + s * .05, sh[1] + s * .02), (x + s * .13, sh[1] + s * .12), (x + s * .15 + 8 * wind * math.sin(t * 5), sh[1] + s * .28), (x + s * .19 + 16 * wind * math.sin(t * 5 + .8), sh[1] + s * .44)]); band49(c, P, s * .075, w * .22, .2, (False, True), lit)
    if extra:
        for k, (a, L_) in enumerate(((-.30, .34), (.12, .30))): bx, by = x + s * a * .30, sh[1] + s * .06; P = [(bx, by), (bx + math.sin(a) * L_ * s, by - math.cos(a) * L_ * s)]; line(c, P, s * .075, ink); line(c, P, s * .052, q('E8AE62')); [line(c, [(lerp(P[0][0], P[1][0], u) - s * .014, lerp(P[0][1], P[1][1], u) - s * .008), (lerp(P[0][0], P[1][0], u) + s * .014, lerp(P[0][1], P[1][1], u) + s * .012)], s * .008, q('A86A2E')) for u in (.55, .75, .93)]
    rr(c, x - s * .115, sh[1] + s * .005, s * .23, s * .265, s * .06); fs48(c, q(SUN), w * .5, ink); rr(c, x - s * .078, sh[1] + s * .135, s * .156, s * .10, s * .025); fs48(c, q(mix(SUN, INK, .12)), w * .36, ink); line(c, [(x - s * .05, sh[1] + s * .06), (x + s * .05, sh[1] + s * .06)], w * .30, ink, .6)
    if extra: X, Y = x - s * .185, sh[1] + s * .20; rr(c, X - s * .085, Y - s * .055, s * .17, s * .12, s * .02); fs48(c, q('9A6FD0'), w * .42, ink); [line(c, [(X - s * .08 + s * .04 * i, Y - s * .05), (X - s * .06 + s * .04 * i, Y + s * .06)], w * .16, q('FFF3DC')) for i in range(4)]; oval(c, X, Y - s * .055, s * .085, s * .026); fs48(c, q('FFFFFF'), w * .40, ink)
    head(c, hd[0], hd[1], r, face=False, tilt=tilt, halo=False, sun=sun)
    if scarf: band49(c, [(x + r * 1.0 * u, sh[1] - s * .010 - r * .16 * u * u) for u in [-1 + .1 * i for i in range(21)]], s * .078, w * .24, 0, (False, False), lit)
    if ribbon: bow(c, x, sh[1] + s * .045, s * .115 * ribbon, t, .7 * wind, lit)
    if extra: cy = hd[1] - r * .50; path(c, ('M', x - r * 1.12, cy + r * .20), ('C', x - r * 1.2, cy - r * 1.1, x - r * .6, cy - r * 1.35, x, cy - r * 1.35), ('C', x + r * .6, cy - r * 1.35, x + r * 1.2, cy - r * 1.1, x + r * 1.12, cy + r * .20), 'Z'); fs48(c, q(SC49[2]), w * .5, ink); band49(c, [(x + r * 1.12 * u, cy + r * .12) for u in [-1 + .1 * i for i in range(21)]], r * .42, w * .24, 0, (False, False), lit); c.new_path(); c.arc(x, cy - r * 1.52, r * .40, 0, 7); fs48(c, q(SC49[0]), w * .5, ink)
    if phones: phones49(c, hd[0], hd[1], r, t, lit)
    return dict(head=hd, shoulder=sh, r=r)

# ---------------- straight down from the sky ----------------
def top49(c, x, y, s, t=0.0, walk=1.0, ice=0.0, rot=0.0):
    """Our hero from straight above: a cap, two shoulders, a yellow pack. s: how wide his shoulders are. He walks up the picture."""
    p = t * 13 * walk; ink = INK; lw = s * .055; c.save(); c.translate(x, y); c.rotate(rot + .05 * math.sin(p) * (walk > 0))
    for m in (-1, 1): q = math.sin(p + (0 if m > 0 else math.pi)) * (walk > 0); oval(c, m * s * .17, -s * .34 * q, s * .11, s * .17); fs48(c, EMBER, lw, ink)
    for m in (-1, 1): q = math.sin(p + (math.pi if m > 0 else 0)) * (walk > 0); h = (m * s * .56, -s * .26 * q - s * .04); line(c, [(m * s * .36, 0), h], s * .25, ink); line(c, [(m * s * .36, 0), h], s * .15, TEAL); c.new_path(); c.arc(*h, s * .12, 0, 7); fs48(c, EMBER, lw, ink)
    oval(c, 0, 0, s * .48, s * .27); fs48(c, TEAL, lw, ink); rr(c, -s * .27, s * .10, s * .54, s * .36, s * .12); fs48(c, SUN, lw, ink); bow(c, 0, s * .22, s * .24, t, .5)
    path(c, ('M', -s * .24, -s * .24), ('C', -s * .30, -s * .62, s * .30, -s * .62, s * .24, -s * .24), 'Z'); fs48(c, mix(EMBER, INK, .12), lw, ink); c.new_path(); c.arc(0, -s * .06, s * .32, 0, 7); fs48(c, EMBER, lw, ink); [(c.new_path(), c.move_to(0, -s * .06), c.curve_to(m * s * .10, -s * .22, m * s * .14, -s * .28, m * s * .20, -s * .31), st48(c, mix(EMBER, INK, .3), lw * .6)) for m in (-1, 1)]; line(c, [(0, -s * .06), (0, s * .26)], lw * .6, mix(EMBER, INK, .3)); c.new_path(); c.arc(0, -s * .06, s * .05, 0, 7); fs48(c, mix(EMBER, INK, .2), lw * .6, ink)
    if ice > .01:
        z = out_back(ice, 1.5); a = s * .92 * z; rr(c, -a, -a, 2 * a, 2 * a, s * .16); g = cairo.LinearGradient(-a, -a, a, a); g.add_color_stop_rgba(0, .90, .98, 1, .86); g.add_color_stop_rgba(.5, .62, .86, 1, .52); g.add_color_stop_rgba(1, .80, .94, 1, .80); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*rgb('E9F9FF')); c.set_line_width(lw * 1.5); c.stroke()
        [line(c, P, lw * w, (1, 1, 1), .85) for P, w in (([(-a * .72, -a * .20), (-a * .20, -a * .72)], 1.5), ([(-a * .72, a * .12), (a * .02, -a * .72)], .8), ([(a * .30, a * .74), (a * .74, a * .34)], 1.2))]
    c.restore()
def roof49(c, x, y, w, h, col, m, tod='night', porch=0.0, t=0.0):
    """A house from above. m: which side of the street."""
    ink = (.05, .06, .18); sn = rgb('AEBDF4'); sh = mix(sn, ink, .24); rr(c, x - w / 2 + 14, y - h / 2 + 16, w, h, 8); c.set_source_rgba(.03, .04, .16, .45); c.fill()
    quad49(c, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y), (x - w / 2, y)], sn, 6, ink); quad49(c, [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], sh, 6, ink); rr(c, x + m * w * .22 - 16, y - h * .30, 32, 32, 5); fs48(c, '7A5058', 5, ink); X = x - m * (w / 2 + 20); rr(c, X - 24, y - 34, 48, 68, 5); fs48(c, mix(sn, ink, .12), 5, ink)
    if porch > .02: spot49(c, X - m * 30, y, 170, 150, rgb('FF9A2E'), .85 * porch); spot49(c, X - m * 24, y, 60, 60, PORCH, porch)
def map49(c, t, cam=0.0, lamps=LIT_ALL, me=None, step=172, base=1040, ice=0.0, walk=1.0, arrow=None, porch=(), cones=0.0, frost_to=0.0, size=92, numbers=True, wide=False):
    """The street from straight above. Lamp n stands at y = base - n * step + cam. me: where he is, in lamps (3.5 is halfway between 3 and 4); arrow: function; frost_to: how far the frost has come up the street."""
    Y = lambda n: base - n * step + cam; porch = dict(porch); lo, hi = (-2600, 3600) if wide else (-300, H + 300); vgrad(c, ((0, '2A3A86'), (1, '3C4E9C')), 0, H); ink = (.05, .06, .18); R = random.Random(5)
    if wide: c.rectangle(-2000, lo, 5000, hi - lo); fillc(c, '33459A')
    for i in range(46): x, y = R.uniform(-20, 1100), (R.uniform(0, 2600) + cam) % 2600 - 300; oval(c, x, y, R.uniform(30, 90), R.uniform(8, 20)); fillc(c, '56689F', .35)
    T_, B_ = (Y(12) - 160, hi) if wide else (-10, H + 10); c.rectangle(385, T_, 310, B_ - T_); c.set_source_rgb(*rgb('27336F')); c.fill(); [(c.rectangle(x, T_, w, B_ - T_), c.set_source_rgb(*rgb(q)), c.fill()) for x, w, q in ((352, 36, '8496D8'), (692, 36, '8496D8'), (446, 20, '1A2356'), (508, 20, '1A2356'), (552, 20, '1A2356'), (614, 20, '1A2356'))]
    for n in range(13, -1, -1):
        y = Y(n); m = 1 if n % 2 == 0 else -1
        if not lo < y < hi: continue
        if 1 <= n <= 10: roof49(c, 540 + m * 400, y - 6, 250, 150, None, m, porch=porch.get(n, 0), t=t); [(c.new_path(), c.arc(540 - m * q, y + dy, rad, 0, 7), fs48(c, '2F5E66', 5, ink), c.new_path(), c.arc(540 - m * q - 6, y + dy - 6, rad * .55, 0, 7), fillc(c, 'AEBDF4')) for q, dy, rad in ((320, 20, 40), (420, -24, 52)) + (((640, 10, 46), (760, -40, 58), (900, 20, 44)) if wide else ())]; [(c.new_path(), c.arc(540 + m * q, y + dy, rad, 0, 7), fs48(c, '2F5E66', 5, ink), c.new_path(), c.arc(540 + m * q - 6, y + dy - 6, rad * .55, 0, 7), fillc(c, 'AEBDF4')) for q, dy, rad in (((660, 30, 50), (820, -10, 42), (980, 24, 54)) if wide else ())]
        if n == 12: quad49(c, [(330, y - 330), (750, y - 330), (750, y - 235), (330, y - 235)], rgb('AEBDF4'), 7, ink); quad49(c, [(330, y - 235), (750, y - 235), (750, y - 140), (330, y - 140)], mix(rgb('AEBDF4'), ink, .24), 7, ink); rr(c, 500, y - 140, 80, 46, 5); fs48(c, mix(rgb('AEBDF4'), ink, .1), 6, ink)
    if frost_to > 0:
        yf = Y(frost_to); g = cairo.LinearGradient(0, yf - 70, 0, yf + 60); g.add_color_stop_rgba(0, .75, .92, 1, 0); g.add_color_stop_rgba(.5, .78, .94, 1, .62); g.add_color_stop_rgba(1, .70, .88, 1, .34); c.set_source(g); c.rectangle(0, yf - 70, W, H - yf + 90); c.fill(); R = random.Random(9)
        for i in range(24): x = R.uniform(0, 1080); L_ = R.uniform(40, 120) * (.7 + .3 * math.sin(t * 9 + i)); [line(c, [(x, yf + 20), (x + a * L_ * .5, yf + 20 - L_ * b)], 5, rgb('EAF8FF'), .75) for a, b in ((-.5, .7), (0, 1), (.5, .7))]
    for n in range(12, 0, -1):
        y = Y(n); m = 1 if n % 2 == 0 else -1
        if not lo < y < hi: continue
        x = 540 + m * 196; on = lamps[n - 1]; spot49(c, x - m * 40, y, 200, 170, COLD, .62 * on); c.new_path(); c.arc(x, y, 42, 0, 7); fs48(c, mix(rgb('4A5890'), rgb('F6FAFF'), on), 7, ink); (text(c, str(n), x, y + 19, 54, (.07, .09, .26) if on > .4 else rgb('AEBDF4')) if numbers else None)
    if me is not None: top49(c, 540, Y(me), size, t, walk, ice)
    return Y
# ---------------- the last bus ----------------
def bus49(c, x, y, s, t=0.0, lights=1.0, on=1.0):
    """The back of the last bus. x, y: the ground in the middle, s: how wide."""
    ink = (.04, .05, .15); lw = s * .022; h = s * 1.12; body = rgb('3C64C8'); [(rr(c, x + m * s * .33 - s * .10, y - s * .14, s * .20, s * .18, s * .04), fs48(c, '14162E', lw * .6, ink)) for m in (-1, 1)]
    rr(c, x - s * .5, y - h - s * .06, s, h, s * .10); fs48(c, body, lw, ink); rr(c, x - s * .5, y - s * .44, s, s * .20, s * .02); fs48(c, 'F4F6FF', lw * .6, ink); rr(c, x - s * .40, y - h + s * .20, s * .80, s * .40, s * .06); fs48(c, mix(rgb('1B2154'), rgb('FFDF94'), on), lw * .9, ink)
    for m in (-1, 0, 1): line(c, [(x + m * s * .24, y - h + s * .20), (x + m * s * .24, y - h + s * .60)], lw * .35, ink, .5)
    rr(c, x - s * .34, y - h + s * .02, s * .68, s * .15, s * .03); fs48(c, '10122A', lw * .6, ink); text(c, 'LAST BUS', x, y - h + s * .135, s * .125, rgb('FFB52E')); rr(c, x - s * .52, y - s * .12, s * 1.04, s * .10, s * .03); fs48(c, '5A6890', lw * .7, ink)
    for m in (-1, 1): X = x + m * s * .41; (glow(c, X, y - s * .20, s * .55, rgb('FF8A3A'), .85 * lights) if lights else None); rr(c, X - s * .055, y - s * .28, s * .11, s * .16, s * .03); fs48(c, mix(rgb('7A3A2A'), rgb('FF9A4A'), lights), lw * .7, ink)
    path(c, ('M', x - s * .48, y - h + s * .01), ('C', x - s * .5, y - h - s * .14, x + s * .5, y - h - s * .14, x + s * .48, y - h + s * .01), ('C', x + s * .2, y - h - s * .03, x - s * .2, y - h - s * .03, x - s * .48, y - h + s * .01), 'Z'); fs48(c, 'DCE6FF', lw * .7, ink)
def puffs49(c, x, y, r, t, n=7, vx=-60, a=.5, col=(.80, .86, 1)):
    for i in range(n): u = (t * .7 + i / n) % 1; puff(c, x + vx * u + 26 * math.sin(i * 2.1 + t), y - r * 1.2 * u, r * (.35 + .9 * u), col, a * (1 - u) * min(1, u * 5))
def stop49(c, x, y, s, t=0.0, u=9.0, frozen=0.0, wobble=0.0):
    """The stop: a pole and a display that knows how cold it is. x, y: the ground, s: how tall. u: seconds since its lines began to come."""
    ink = (.04, .05, .15); w, h = s * .58, s * .52; Y = y - s; c.save(); c.translate(x, y); c.rotate(wobble); c.translate(-x, -y); line(c, [(x, y), (x, Y + h)], s * .060, ink); line(c, [(x, y), (x, Y + h)], s * .032, rgb('6C7AAE')); oval(c, x, y, s * .16, s * .03); fillc(c, '93A6EA')
    rr(c, x - w / 2, Y, w, h, s * .04); fs48(c, '2E3E86', s * .016, ink); rr(c, x - w / 2 + s * .025, Y + s * .025, w - s * .05, h - s * .05, s * .02); fs48(c, '0B0D22', s * .008, ink); A = rgb('FFB52E'); B = rgb('9CE4FF')
    for i, (q, sz, col) in enumerate((('-15°F', .105, A), ('WIND 17 MPH', .066, A), ('FEELS LIKE', .066, B), ('-40°', .185, B))):
        if u > i * .16: text(c, q, x + (s * .01 * math.sin(t * 40) if i == 3 and u < 1.0 else 0), Y + (.120, .195, .275, .440)[i] * s, sz * s * (1 + .18 * max(0, 1 - (u - i * .16) * 6)), col)
    path(c, ('M', x - w * .53, Y + s * .012), ('C', x - w * .5, Y - s * .09, x + w * .5, Y - s * .075, x + w * .53, Y + s * .012), ('C', x + w * .2, Y - s * .01, x - w * .2, Y - s * .012, x - w * .53, Y + s * .012), 'Z'); fs48(c, 'E8EFFF', s * .012, ink); R = random.Random(3)
    for i in range(11): X = x - w * .46 + w * .092 * i; L_ = s * R.uniform(.03, .11) * (.6 + .4 * frozen); poly(c, [(X - s * .012, Y + h - s * .004), (X + s * .012, Y + h - s * .004), (X, Y + h + L_)]); fs48(c, 'D6F0FF', s * .006, ink)
    c.restore()
# ---------------- walking past, seen from the side ----------------
def side49(c, t, x0=0.0, n0=1, tod='night', gap=900, gy=1180, lamps=None, porch=(), post=True, homes=True):
    """The sidewalk from the side. x0: how far the camera has gone; lamp n stands at x = 540 + (n - n0) * gap - x0."""
    sky49(c, tod, 900); ink = (.04, .05, .16) if tod != 'day' else INK; porch = dict(porch); g = cairo.LinearGradient(0, 900, 0, 1500); a, b = ('5C6CB4', '2C3A84') if tod != 'day' else ('F6EFE6', 'C9D8F0'); g.add_color_stop_rgb(0, *rgb(a)); g.add_color_stop_rgb(1, *rgb(b))
    for i in range(-1, 12):      # the houses on the other side of the street
        x = 540 + (i - n0 + .5) * gap * .62 - x0 * .62
        if homes and -420 < x < 1500: q = col49(HOUSE49[i * 5 % 12], tod); sn = rgb('93A6EA') if tod != 'day' else rgb('FFFFFF'); quad49(c, [(x - 190, 950), (x - 190, 720), (x + 190, 720), (x + 190, 950)], q, 8, ink); quad49(c, [(x - 235, 735), (x - 120, 575), (x + 120, 575), (x + 235, 735)], sn, 8, ink); [(rr(c, x + d - 42, 778, 84, 90, 8), fs48(c, '26306A' if tod != 'day' else '7FA6D8', 7, ink)) for d in (-105, 105)]; rr(c, x - 38, 800, 76, 150, 6); fs48(c, mix(q, ink, .3), 7, ink); fx = x + gap * .31; [(poly(c, [(fx - w, yy), (fx, yy - 130), (fx + w, yy)]), fs48(c, mix(col49('3E7A6A', tod), ink, .1), 7, ink), poly(c, [(fx - w * .5, yy - 66), (fx, yy - 130), (fx + w * .5, yy - 66), (fx + w * .2, yy - 80), (fx, yy - 58), (fx - w * .2, yy - 80)]), fillc(c, sn)) for w, yy in ((100, 950), (78, 870), (56, 795))]
    c.rectangle(-20, 938, 1120, 1000); c.set_source(g); c.fill(); path(c, ('M', -20, 985), ('C', 200, 958, 380, 1000, 560, 975), ('C', 760, 950, 900, 1000, 1100, 970), ('L', 1100, 1060), ('L', -20, 1060), 'Z'); fillc(c, '8094DC' if tod != 'day' else 'FFFFFF'); c.rectangle(-20, 1050, 1120, 60); fillc(c, '2A377C' if tod != 'day' else 'C2D0E8')
    c.rectangle(-20, 1105, 1120, 900); g2 = cairo.LinearGradient(0, 1105, 0, 1700); a, b = ('7286D0', '3A4A96') if tod != 'day' else ('FFFFFF', 'CFDDF4'); g2.add_color_stop_rgb(0, *rgb(a)); g2.add_color_stop_rgb(1, *rgb(b)); c.set_source(g2); c.fill()
    if post:
        for n in range(1, 13):
            x = 540 + (n - n0) * gap - x0; on = (lamps or LIT_ALL)[n - 1]
            if -500 < x < 1600: bigpost49(c, x, gy, n, on, t, tod)
def bigpost49(c, x, y, n, on=1.0, t=0.0, tod='night', s=1.0, top=470, broken=None, ice=0.0, ribbon=0.0):
    """One streetlight from near: as tall as the picture."""
    ink = (.04, .05, .16) if tod != 'day' else INK; r = 74 * s; pc = mix(col49('5A6890', tod), COLD, .18 * on); broken = n > 10 and on < .5 if broken is None else broken
    if on > .02 and tod != 'day': spot49(c, x, y + 10, 480 * s, 100 * s, COLD, .70 * on); pillar49(c, x, top - 40 * s, 300 * s, 1000 * s, COLD, .72 * on, t, n)
    line(c, [(x, y), (x, top + r)], 40 * s, ink); line(c, [(x, y), (x, top + r)], 22 * s, pc); rr(c, x - 46 * s, y - 90 * s, 92 * s, 94 * s, 12 * s); fs48(c, pc, 9 * s, ink); oval(c, x, y + 4, 120 * s, 22 * s); fillc(c, '9FB2F0' if tod != 'day' else 'FFFFFF'); rr(c, x - 38 * s, top + r * .78, 76 * s, 40 * s, 8 * s); fs48(c, pc, 9 * s, ink); c.new_path(); c.arc(x, top, r, 0, 7)
    if broken: fs48(c, '3A4678' if tod != 'day' else 'B9C6DC', 9 * s, ink); poly(c, [(x - r * .5, top - r * .55), (x - r * .05, top - r * .30), (x + r * .42, top - r * .70), (x + r * .30, top - r * .05), (x + r * .62, top + r * .28), (x + r * .02, top + r * .20), (x - r * .30, top + r * .58), (x - r * .24, top + r * .02)]); fillc(c, (.02, .03, .10))
    else: fs48(c, mix(rgb('55649C'), rgb('F6FAFF'), on) if tod != 'day' else 'EEF4FF', 9 * s, ink)
    path(c, ('M', x - r * .92, top - r * .42), ('C', x - r * .8, top - r * 1.5, x + r * .8, top - r * 1.5, x + r * .92, top - r * .42), ('C', x + r * .5, top - r * .62, x - r * .5, top - r * .62, x - r * .92, top - r * .42), 'Z'); fs48(c, mix(rgb('9FB2F0'), (1, 1, 1), .6 * on) if tod != 'day' else 'FFFFFF', 8 * s, ink)
    if on > .02 and tod != 'day': spot49(c, x, top, 330 * s, 330 * s, COLD, .62 * on)
    w = 132 * s; yy = (top + y) / 2 + 26 * s; rr(c, x - w / 2, yy - w * .55, w, w * 1.1, 18 * s); fs48(c, mix(rgb('8A9AD8'), (1, 1, 1), .25 + .75 * on) if tod != 'day' else 'FFFFFF', 10 * s, ink); text(c, str(n), x, yy + 42 * s, 118 * s if n < 10 else 96 * s, (.07, .09, .26))
    if ribbon: bow(c, x, yy - w * .95, 120 * s * ribbon, t, .8, .95)

# ---------------- three neighbors ----------------
def eye49(c, x, y, r, look=(0, 0), lid=0.0, blink=0.0, big=1.0, ink=INK):
    """A round eye with a lid. lid: 0 open, .5 half closed."""
    if blink > .5: line(c, [(x - r, y), (x + r, y)], r * .34, ink); return
    c.new_path(); c.arc(x, y, r, 0, 7); fs48(c, (1, 1, 1), r * .22, ink); c.save(); c.new_path(); c.arc(x, y, r * .96, 0, 7); c.clip(); c.new_path(); c.arc(x + look[0] * r * .42, y + look[1] * r * .42, r * .46 * big, 0, 7); fillc(c, ink); c.new_path(); c.arc(x + look[0] * r * .42 + r * .16, y + look[1] * r * .42 - r * .18, r * .15, 0, 7); fillc(c, (1, 1, 1)); c.restore()
def lids49(c, x, y, r, lid, skin, ink=INK):
    if lid > .02: c.save(); c.new_path(); c.arc(x, y, r * 1.10, 0, 7); c.clip(); c.rectangle(x - r * 1.3, y - r * 1.3, r * 2.6, r * (.2 + 2.2 * lid)); fillc(c, skin); c.restore(); q = y - r * 1.1 + r * 2.2 * lid; w = r * math.sqrt(max(0, 1.2 - ((q - y) / r) ** 2)); line(c, [(x - w, q), (x + w, q)], r * .24, ink)
def even49(P, d):
    """Points along a soft line, all the same distance apart."""
    Q = dense49(P, 24); out = [Q[0]]; acc = 0
    for a, b in zip(Q, Q[1:]):
        acc += math.hypot(b[0] - a[0], b[1] - a[1])
        if acc >= d: out.append(b); acc = 0
    return out
def fluff49(c, P, r, col, lw, ink=INK, seed=1):
    """A soft outline made of tufts along the closed line P."""
    R = random.Random(seed); D = []; acc = 0
    for a, b in zip(P, P[1:] + P[:1]):
        L_ = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, int(L_ / (r * 1.25)))
        D += [(lerp(a[0], b[0], j / n), lerp(a[1], b[1], j / n), r * R.uniform(.86, 1.14)) for j in range(n)]
    for o, q in ((lw, ink), (0, col)): poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fillc(c, q); [(c.new_path(), c.arc(x, y, a + o, 0, 7), fillc(c, q)) for x, y, a in D]
def heart49(c, x, y, s, col, rot=0.0, a=1.0):
    if s < .5: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', 0, .9), ('C', -1.5, -.1, -.9, -1.1, 0, -.4), ('C', .9, -1.1, 1.5, -.1, 0, .9), 'Z'); fillc(c, col, a); c.restore()
PINKR, PINKL = 'F7A6C4', 'FFD3E2'
def robearm49(c, a, e, h, r, lit=1.0, tattoo=False, point=False, hold=False):
    """The bear's arm: a fluffy sleeve, a forearm with a tattoo, a very large hand."""
    q = lambda v: mt(v, lit) if lit < .99 else q48(v); ink = mink(lit) if lit < .99 else INK; lw = r * .07; sk = q('E9B48E'); w = (lerp(e[0], h[0], .42), lerp(e[1], h[1], .42)); line(c, [e, h], r * .50 + lw * 2, ink); line(c, [e, h], r * .50, sk); d = math.atan2(h[1] - e[1], h[0] - e[0])
    if tattoo: X, Y = lerp(e[0], h[0], .66), lerp(e[1], h[1], .66); c.save(); c.translate(X, Y); c.rotate(d); c.new_path(); c.arc(0, 0, r * .13, 0, 7); st48(c, '3E5A9A', r * .035); [line(c, [(-r * .11, r * k), (r * .11, r * (k + .06))], r * .022, rgb('3E5A9A')) for k in (-.05, 0, .05)]; [line(c, [(-r * .22, m * r * .16), (r * .22, -m * r * .16)], r * .028, rgb('3E5A9A')) for m in (-1, 1)]; c.restore()
    L1 = [a, e, w]
    for o, col in ((lw, ink), (0, q(PINKR))): line(c, L1, r * .86 + 2 * o, col); [(c.new_path(), c.arc(w[0] + math.cos(d + math.pi / 2) * r * k, w[1] + math.sin(d + math.pi / 2) * r * k, r * .20 + o, 0, 7), fillc(c, col if o else q(PINKL))) for k in (-.34, -.12, .12, .34)]
    c.save(); c.translate(*h); c.rotate(d); oval(c, r * .12, 0, r * .40, r * .34); fs48(c, sk, lw, ink)
    if point: line(c, [(r * .30, -r * .10), (r * .92, -r * .10)], r * .24 + 2 * lw, ink); line(c, [(r * .30, -r * .10), (r * .92, -r * .10)], r * .24, sk)
    [line(c, [(r * .26, r * k), (r * (.50 if point else .56), r * k)], r * .17 + 2 * lw * .8, ink) for k in ((.08, .24) if point else (-.24, -.08, .08, .24))]; [line(c, [(r * .22, r * k), (r * (.50 if point else .56), r * k)], r * .17, sk) for k in ((.08, .24) if point else (-.24, -.08, .08, .24))]; c.restore()
def bear49(c, x, y, r, t=0.0, look=(0, 0), brow=0.0, lid=.18, talk=0.0, smile=0.0, blink=0.0, tilt=0.0, hands=(None, None), lit=1.0, needles=False, body=True, soft_=0.0):
    """Number 4. Very large, very bald, a great many tattoos, a beard with two braids, and a pink bathrobe with hearts. He knits. x, y: the middle of his head; brow: -1 worried to 1 angry."""
    q = lambda v: mt(v, lit) if lit < .99 else q48(v); ink = mink(lit) if lit < .99 else INK; lw = r * .062; sk = q('E9B48E'); sd = q('D2936C'); br = q('5A3222')
    if body:
        B = [(x - r * 1.95, y + r * 9), (x - r * 2.0, y + r * 2.2), (x - r * 1.72, y + r * 1.15), (x - r * .9, y + r * .62), (x + r * .9, y + r * .62), (x + r * 1.72, y + r * 1.15), (x + r * 2.0, y + r * 2.2), (x + r * 1.95, y + r * 9)]; fluff49(c, B, r * .20, q(PINKR), lw, ink, 3); R = random.Random(8); [heart49(c, x + r * u, y + r * v, r * .15, q('E06A9A'), R.uniform(-.4, .4), .9) for u, v in ((-1.45, 1.6), (-1.25, 2.6), (-1.62, 3.4), (1.45, 1.75), (1.2, 2.7), (1.6, 3.5), (-1.15, 4.2), (1.15, 4.4), (-1.6, 5.2), (1.6, 5.4))]
        path(c, ('M', x - r * .62, y + r * .7), ('L', x, y + r * 2.9), ('L', x + r * .62, y + r * .7), 'Z'); fs48(c, sk, lw, ink); c.new_path(); c.arc(x, y + r * 1.50, r * .20, 0, 7); st48(c, '3E5A9A', r * .035); [line(c, [(x - r * .32, y + r * (1.5 + m * .22)), (x + r * .32, y + r * (1.5 - m * .22))], r * .03, rgb('3E5A9A')) for m in (-1, 1)]
        P = even49([(x - r * .84, y + r * .62), (x - r * .62, y + r * 1.6), (x, y + r * 3.0), (x + r * .02, y + r * 9)], r * .24) + even49([(x + r * .84, y + r * .62), (x + r * .62, y + r * 1.6), (x, y + r * 3.0)], r * .24)
        for o, col in ((lw, ink), (0, q(PINKL))): [(c.new_path(), c.arc(a, b, r * .21 + o, 0, 7), fillc(c, col)) for a, b in P]
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); L_ = .062
    for m in (-1, 1): c.new_path(); c.arc(m * 1.06, .06, .20, 0, 7); fs48(c, sk, L_, ink); c.new_path(); c.arc(m * 1.12, .30, .10, 0, 7); st48(c, q('FFD166'), .05)
    path(c, ('M', -1.04, .10), ('C', -1.10, -.75, -.72, -1.16, 0, -1.16), ('C', .72, -1.16, 1.10, -.75, 1.04, .10), ('C', 1.04, .85, .6, 1.08, 0, 1.08), ('C', -.6, 1.08, -1.04, .85, -1.04, .10), 'Z'); fs48(c, sk, L_, ink); oval(c, -.40, -.80, .30, .14, -.4); fillc(c, (1, 1, 1), .35)
    [(oval(c, k * .66, .22, .17, .10), fillc(c, q('F08A8A'), .5)) for k in (-1, 1)]; line(c, [(.52, -.92), (.66, -.62)], .045, sd); [line(c, [(.52 + .07 * i, -.80 + .07 * i), (.62 + .05 * i, -.86 + .07 * i)], .03, sd) for i in (0, 1)]
    P = [(-1.02, .18), (-.86, .42), (-.44, .34), (0, .44), (.44, .34), (.86, .42), (1.02, .18), (1.06, .80), (.74, 1.38), (.30, 1.62), (0, 1.52), (-.30, 1.62), (-.74, 1.38), (-1.06, .80)]; fluff49(c, P, .13, br, L_, ink, 5)      # the beard
    for m in (-1, 1): [(oval(c, m * (.34 + .02 * i), 1.66 + .19 * i, .15 - .015 * i, .12), fs48(c, br, L_ * .8, ink)) for i in range(3)]; c.new_path(); c.arc(m * .40, 2.24, .09, 0, 7); fs48(c, q('8CE0D0'), L_ * .7, ink)
    if talk > .06: oval(c, 0, .80, .20 + .05 * talk, .05 + .16 * talk); fs48(c, '4A1420', .05, ink)
    elif smile > .1: c.new_path(); c.arc(0, .62, .30, math.pi * .12, math.pi * .88); st48(c, ink, .075); [line(c, [(.0, 0), (0, 0)], .01, ink)]
    else: line(c, [(-.20, .80), (.20, .80)], .075, ink)
    for m in (-1, 1): X, Y = m * .40, -.12; eye49(c, X, Y, .175, look, 0, blink, 1, ink); (lids49(c, X, Y, .175, lid, sk, ink) if blink < .5 else None)
    for m in (-1, 1): a, b = (m * .16, -.42 + .13 * brow), (m * .70, -.46 - .12 * brow); line(c, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .05), b], .19, br)
    oval(c, look[0] * .05, .22, .24, .20); fs48(c, q('E09A78'), L_, ink); [(oval(c, k * .10, .33, .045, .03), fillc(c, ink)) for k in (-1, 1)]; c.restore()
    for i, m in ((0, -1), (1, 1)):
        if hands[i]: k = dict(hands[i]) if isinstance(hands[i], dict) else dict(h=hands[i]); h = k.pop('h'); e = k.pop('e', None); a = (x + m * r * 1.55, y + r * 1.45); e = (x + e[0] * r, y + e[1] * r) if e else (x + m * r * 2.0, y + r * 2.6); robearm49(c, a, e, (x + h[0] * r, y + h[1] * r), r * .95, lit, **k)
def drum49(c, x, y, r, t=0.0, look=(0, 0), brow=0.0, talk=0.0, mouth='grin', blink=0.0, tilt=0.0, hands=(None, None), lit=1.0, phones=1.0, gum=0.0, sticks=True):
    """Number 7. Fourteen, two clouds of hair with a drumstick through them, and headphones around her neck. hands: where they are, each may hold a stick: ((x, y), angle or None)."""
    q = lambda v: mt(v, lit) if lit < .99 else q48(v); ink = mink(lit) if lit < .99 else INK; lw = r * .075; sk = q('9A6040'); hr = q('2E2230')
    path(c, ('M', x - r * 1.30, y + r * 9), ('C', x - r * 1.34, y + r * 2.2, x - r * 1.16, y + r * 1.42, x - r * .30, y + r * 1.12), ('L', x + r * .30, y + r * 1.12), ('C', x + r * 1.16, y + r * 1.42, x + r * 1.34, y + r * 2.2, x + r * 1.30, y + r * 9), 'Z'); fs48(c, q('2A2D52'), lw, ink); poly(c, [(x + r * a, y + r * b) for a, b in ((.12, 1.9), (-.42, 2.75), (-.04, 2.75), (-.22, 3.4), (.46, 2.45), (.08, 2.45), (.36, 1.9))]); fs48(c, q('FFD166'), lw * .7, ink)
    line(c, [(x, y + r * .8), (x, y + r * 1.2)], r * .62 + 2 * lw, ink); line(c, [(x, y + r * .8), (x, y + r * 1.2)], r * .62, mix(sk, ink, .15))
    if phones:
        for w, col in ((r * .28, ink), (r * .15, q('3E4A3A'))): c.new_path(); c.arc(x, y + r * 1.02, r * .84, .1, math.pi - .1); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        [(rr(c, x + m * r * .82 - r * .22, y + r * .92, r * .44, r * .66, r * .16), fs48(c, q('B6E84A'), lw, ink)) for m in (-1, 1)]
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); L_ = .075
    if sticks: line(c, [(-1.55, -1.42), (-.35, -.62)], .17, ink); line(c, [(-1.55, -1.42), (-.35, -.62)], .10, q('F2C88A')); oval(c, -1.58, -1.44, .13, .09, .6); fs48(c, q('F2C88A'), .05, ink)
    for m in (-1, 1): R = random.Random(3 + m); [(c.new_path(), c.arc(m * .98 + a * .34, -.86 + b * .34, .27 + o, 0, 7), fillc(c, col)) for o, col in ((L_, ink), (0, hr)) for a, b in [(math.cos(i * .898), math.sin(i * .898)) for i in range(7)] + [(0, 0)]]; oval(c, m * .72, -.60, .13, .09, m * .7); fs48(c, q('FFD166'), .05, ink)
    for m in (-1, 1): c.new_path(); c.arc(m * 1.0, .10, .17, 0, 7); fs48(c, sk, L_, ink)
    c.new_path(); c.arc(0, 0, 1, 0, 7); fs48(c, sk, L_, ink); path(c, ('M', -1.0, -.02), ('C', -1.02, -.70, -.60, -1.04, 0, -1.04), ('C', .60, -1.04, 1.02, -.70, 1.0, -.02), ('C', .82, -.46, .40, -.62, 0, -.62), ('C', -.40, -.62, -.82, -.46, -1.0, -.02), 'Z'); fs48(c, hr, L_ * .8, ink)
    lx, ly = look[0] * .10, look[1] * .08; [(oval(c, k * .60 + lx * .5, .40, .16, .10), fillc(c, q('E0705A'), .45)) for k in (-1, 1)]; [(c.new_path(), c.arc(k * (.50 + .10 * i) + lx * .6, .28 + .05 * (i % 2), .025, 0, 7), fillc(c, q('5E3424'))) for k in (-1, 1) for i in range(3)]
    for m in (-1, 1): eye49(c, m * .38 + lx, .04 + ly, .20, look, 0, blink, 1.1, ink); line(c, [(m * .20 + lx, -.30 + .08 * brow + ly), (m * .40 + lx, -.36 + ly), (m * .58 + lx, -.28 - .08 * brow + ly)], .085, hr)
    oval(c, lx, .30 + ly, .09, .06); fillc(c, mix(sk, ink, .35))
    if gum > .02: c.new_path(); c.arc(lx, .60 + ly, .10 + .34 * gum, 0, 7); fs48(c, q('FF9AC4'), .05, ink); oval(c, lx - .10 * gum, .60 - .14 * gum + ly, .07 * gum + .01, .05 * gum + .01, -.5); fillc(c, (1, 1, 1), .8)
    elif talk > .06: oval(c, lx, .58 + ly, .17, .06 + .15 * talk); fs48(c, '4A1420', .05, ink)
    elif mouth == 'grin': path(c, ('M', -.36 + lx, .46 + ly), ('C', -.24 + lx, .86 + ly, .24 + lx, .86 + ly, .36 + lx, .46 + ly), 'Z'); fs48(c, 'FFFFFF', .055, ink); line(c, [(lx, .50 + ly), (lx, .72 + ly)], .07, ink)
    elif mouth == 'o': oval(c, lx, .60 + ly, .11, .13); fs48(c, '4A1420', .05, ink)
    elif mouth == 'wince': line(c, [(-.24 + lx, .62), (-.12 + lx, .54), (0 + lx, .62), (.12 + lx, .54), (.24 + lx, .62)], .07, ink)
    else: line(c, [(-.18 + lx, .60 + ly), (.18 + lx, .58 + ly)], .08, ink)
    c.restore()
    for i, m in ((0, -1), (1, 1)):
        if hands[i]:
            hd, an = hands[i]; a = (x + m * r * .98, y + r * 1.80); h = (x + hd[0] * r, y + hd[1] * r); e = joint(*a, *h, r * 1.2, r * 1.15, -m if h[1] > y + r * 2.2 else m); line(c, [a, e], r * .60, ink); line(c, [a, e], r * .42, q('2A2D52')); line(c, [lerp2(a, e, .8), e, h], r * .40, ink); line(c, [lerp2(a, e, .8), e, h], r * .25, sk)
            if an is not None: p0, p1 = (h[0] - math.cos(an) * r * .45, h[1] - math.sin(an) * r * .45), (h[0] + math.cos(an) * r * 1.75, h[1] + math.sin(an) * r * 1.75); line(c, [p0, p1], r * .19, ink); line(c, [p0, p1], r * .10, q('F2C88A')); oval(c, *p1, r * .14, r * .10, an); fs48(c, q('F2C88A'), r * .05, ink)
            c.new_path(); c.arc(*h, r * .24, 0, 7); fs48(c, sk, lw, ink)
def lerp2(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
def baker49(c, x, y, r, t=0.0, look=(0, 0), brow=0.0, talk=0.0, smile=0.0, blink=0.0, tilt=0.0, hands=(None, None), lit=1.0, mitts=False, lens=None, wide=0.0, stache=0.0):
    """Number 10. Seventy-nine, a moustache like the handlebars of a bicycle, a bow tie under the apron, and flour. stache: it lifts at the ends."""
    q = lambda v: mt(v, lit) if lit < .99 else q48(v); ink = mink(lit) if lit < .99 else INK; lw = r * .075; sk = q('7A4E36'); wh = q('F6F4EE')
    path(c, ('M', x - r * 1.22, y + r * 9), ('C', x - r * 1.26, y + r * 2.4, x - r * 1.12, y + r * 1.62, x - r * .30, y + r * 1.30), ('L', x + r * .30, y + r * 1.30), ('C', x + r * 1.12, y + r * 1.62, x + r * 1.26, y + r * 2.4, x + r * 1.22, y + r * 9), 'Z'); fs48(c, q('8FB4E8'), lw, ink); line(c, [(x, y + r * .9), (x, y + r * 1.4)], r * .56 + 2 * lw, ink); line(c, [(x, y + r * .9), (x, y + r * 1.4)], r * .56, mix(sk, ink, .14))
    path(c, ('M', x - r * .66, y + r * 1.95), ('L', x + r * .66, y + r * 1.95), ('L', x + r * .98, y + r * 3.0), ('L', x + r * 1.02, y + r * 9), ('L', x - r * 1.02, y + r * 9), ('L', x - r * .98, y + r * 3.0), 'Z'); fs48(c, wh, lw, ink); [line(c, [(x + m * r * .62, y + r * 1.98), (x + m * r * .42, y + r * 1.36)], r * .15, ink) or line(c, [(x + m * r * .62, y + r * 1.98), (x + m * r * .42, y + r * 1.36)], r * .07, wh) for m in (-1, 1)]; R = random.Random(6); [(oval(c, x + r * R.uniform(-.8, .8), y + r * R.uniform(2.3, 4.4), r * R.uniform(.05, .13), r * R.uniform(.03, .08), R.uniform(0, 3)), fillc(c, q('D8D2C4'), .8)) for _ in range(9)]
    for m in (-1, 1): path(c, ('M', x, y + r * 1.52), ('L', x + m * r * .42, y + r * 1.30), ('L', x + m * r * .42, y + r * 1.76), 'Z'); fs48(c, q('F2A03C'), lw * .8, ink)
    c.new_path(); c.arc(x, y + r * 1.53, r * .11, 0, 7); fs48(c, q('F2A03C'), lw * .8, ink)
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); L_ = .075; lx, ly = look[0] * .10, look[1] * .08
    for m in (-1, 1): c.new_path(); c.arc(m * .98, .16, .19, 0, 7); fs48(c, sk, L_, ink); [(c.new_path(), c.arc(m * (.92 + a), b, .22, 0, 7), fs48(c, wh, L_, ink)) for a, b in ((.06, -.16), (.02, -.42))]
    path(c, ('M', -.96, .05), ('C', -1.0, -.80, -.62, -1.30, 0, -1.30), ('C', .62, -1.30, 1.0, -.80, .96, .05), ('C', .98, .75, .56, 1.12, 0, 1.12), ('C', -.56, 1.12, -.98, .75, -.96, .05), 'Z'); fs48(c, sk, L_, ink); oval(c, -.34, -.94, .26, .12, -.4); fillc(c, (1, 1, 1), .28); [line(c, [(-.34, y_), (0, y_ - .04), (.34, y_)], .035, mix(sk, ink, .35)) for y_ in (-.74, -.62)]
    [(oval(c, k * .60, .34, .15, .09), fillc(c, q('C8644A'), .45)) for k in (-1, 1)]
    for m in (-1, 1): eye49(c, m * .36 + lx, -.04 + ly, .20 + .05 * wide, look, 0, blink, 1, ink); line(c, [(m * .16 + lx, -.40 + .10 * brow + ly - .08 * wide), (m * .62 + lx, -.42 - .10 * brow + ly - .08 * wide)], .15, wh); c.new_path(); c.arc(m * .36 + lx, -.04 + ly, .29, 0, 7); st48(c, q('E8C05A'), .055)
    line(c, [(-.08 + lx, -.04 + ly), (.08 + lx, -.04 + ly)], .055, q('E8C05A')); oval(c, lx, .26 + ly, .17, .14); fs48(c, mix(sk, rgb('C8644A'), .25), L_ * .9, ink)
    if talk > .06: oval(c, lx * .6, .78, .15, .05 + .15 * talk); fs48(c, '4A1420', .05, ink)
    elif smile > .1: c.new_path(); c.arc(lx * .6, .58, .24, math.pi * .15, math.pi * .85); st48(c, ink, .07)
    for m in (-1, 1): z = -.24 * stache; path(c, ('M', 0, .44), ('C', m * .20, .34, m * .56, .42, m * .74, .60 + z * .3), ('C', m * .92, .74 + z, m * 1.20, .62 + z, m * 1.10, .38 + z), ('C', m * 1.34, .62 + z, m * 1.16, .98 + z, m * .82, .92 + z * .5), ('C', m * .48, .90, m * .20, .76, 0, .62), 'Z'); fs48(c, wh, L_ * .8, ink)
    c.restore()
    for i, m in ((0, -1), (1, 1)):
        if hands[i]:
            h = (x + hands[i][0] * r, y + hands[i][1] * r); a = (x + m * r * .92, y + r * 2.0); e = joint(*a, *h, r * 1.25, r * 1.2, -m if h[1] > y + r * 2.2 else m); line(c, [a, e, h], r * .62, ink); line(c, [a, e, h], r * .44, q('8FB4E8'))
            if mitts: d = math.atan2(h[1] - e[1], h[0] - e[0]); croc49(c, h[0] + math.cos(d) * r * .3, h[1] + math.sin(d) * r * .3, r * .62, d, .25 + .2 * math.sin(t * 3 + i), 1 if math.cos(d) >= 0 else -1, lit=lit)
            else: c.new_path(); c.arc(*h, r * .26, 0, 7); fs48(c, sk, lw, ink)

# ---------------- three front doors ----------------
DOOR49 = {4: ('3A4066', '1C1E34'), 7: ('2F7A8A', 'E8864A'), 10: ('C98A5A', '3E8A5A')}
def boards49(c, x, y, w, h, col, tod='night', step=74, lit=0.0):
    """A wall of boards. lit: how much of a warm lamp lies on it."""
    q = col49(col, tod); c.rectangle(x, y, w, h); c.set_source_rgb(*q); c.fill(); ink = mix(q, INK, .5)
    for i in range(int(h / step) + 1): yy = y + i * step; c.rectangle(x, yy, w, 7); c.set_source_rgb(*ink); c.fill(); c.rectangle(x, yy + 7, w, 9); c.set_source_rgb(*mix(q, (1, 1, 1), .10)); c.fill()
def knock49(c, x, y, s, k=0.0):
    """His knocker: a skull with two crossed knitting needles."""
    for m in (-1, 1): line(c, [(x - m * s * .95, y - s * .62), (x + m * s * .95, y + s * .80)], s * .20, INK); line(c, [(x - m * s * .95, y - s * .62), (x + m * s * .95, y + s * .80)], s * .10, rgb('FFD166')); c.new_path(); c.arc(x - m * s * .98, y - s * .65, s * .15, 0, 7); fs48(c, 'F48FB4', s * .07)
    c.save(); c.translate(x, y); c.rotate(.12 * k); path(c, ('M', -s * .56, -s * .02), ('C', -s * .60, -s * .86, s * .60, -s * .86, s * .56, -s * .02), ('C', s * .54, s * .28, s * .32, s * .30, s * .30, s * .56), ('L', -s * .30, s * .56), ('C', -s * .32, s * .30, -s * .54, s * .28, -s * .56, -s * .02), 'Z'); fs48(c, 'E6E8F4', s * .09); [(oval(c, m * s * .23, -s * .10, s * .15, s * .17), fillc(c, INK)) for m in (-1, 1)]; poly(c, [(0, s * .10), (-s * .07, s * .24), (s * .07, s * .24)]); fillc(c, INK); [line(c, [(m * s * .12, s * .38), (m * s * .12, s * .54)], s * .06, INK) for m in (-1, 0, 1)]; c.restore()
def moto49(c, x, y, s, t=0.0, cozy=True, snow_=0.0, tod='night'):
    """A very large motorcycle, seen from the side. cozy: somebody has knitted something for every part of it."""
    ink = INK; lw = s * .016; st = [q48(v) for v in SC49]
    for wx in (-.34, .36): c.new_path(); c.arc(x + wx * s, y - s * .17, s * .165, 0, 7); fs48(c, '2A2C48', lw, ink); c.new_path(); c.arc(x + wx * s, y - s * .17, s * .095, 0, 7); fs48(c, 'B9C0DC', lw * .8, ink); [line(c, [(x + wx * s, y - s * .17), (x + wx * s + s * .09 * math.cos(b), y - s * .17 + s * .09 * math.sin(b))], lw * .5, ink) for b in [i * .785 for i in range(8)]]
    line(c, [(x + .36 * s, y - s * .17), (x + .22 * s, y - s * .52)], s * .055, ink); line(c, [(x + .36 * s, y - s * .17), (x + .22 * s, y - s * .52)], s * .03, rgb('C9D0EE')); rr(c, x - s * .16, y - s * .30, s * .30, s * .20, s * .03); fs48(c, '8E97C4', lw, ink); [line(c, [(x - s * .14, y - s * (.27 - .035 * i)), (x + s * .12, y - s * (.27 - .035 * i))], lw * .7, ink) for i in range(5)]; line(c, [(x - s * .02, y - s * .10), (x - s * .50, y - s * .08)], s * .050, ink); line(c, [(x - s * .02, y - s * .10), (x - s * .50, y - s * .08)], s * .028, rgb('C9D0EE'))
    def tank(): path(c, ('M', x - s * .06, y - s * .36), ('C', x - s * .04, y - s * .52, x + s * .16, y - s * .54, x + s * .24, y - s * .42), ('L', x + s * .20, y - s * .33), 'Z')
    def seat(): path(c, ('M', x - s * .50, y - s * .42), ('C', x - s * .40, y - s * .36, x - s * .20, y - s * .44, x - s * .04, y - s * .36), ('L', x - s * .08, y - s * .29), ('C', x - s * .2, y - s * .30, x - s * .4, y - s * .28, x - s * .52, y - s * .36), 'Z')
    for f in (seat, tank):
        f(); fs48(c, '1C1E34' if not cozy else SC49[0], lw, ink)
        if cozy: c.save(); f(); c.clip(); [(c.rectangle(x - s * .6 + i * s * .045, y - s * .6, s * .024, s * .4), c.set_source_rgb(*st[(i // 1) % 3 + 1]), c.fill()) for i in range(0, 22)]; c.restore(); f(); st48(c, ink, lw)
    line(c, [(x + s * .22, y - s * .52), (x + s * .12, y - s * .64), (x + s * .02, y - s * .62)], s * .050, ink); line(c, [(x + s * .22, y - s * .52), (x + s * .12, y - s * .64), (x + s * .02, y - s * .62)], s * .028, st[2] if cozy else rgb('C9D0EE')); c.new_path(); c.arc(x + s * .30, y - s * .48, s * .065, 0, 7); fs48(c, 'FFE7A0', lw, ink)
    if cozy: c.new_path(); c.arc(x + s * .02, y - s * .62, s * .040, 0, 7); fs48(c, SC49[3], lw * .8, ink)
    if snow_: path(c, ('M', x - s * .56, y - s * .36), ('C', x - s * .50, y - s * .52, x - s * .2, y - s * .50, x - s * .06, y - s * .44), ('C', x + s * .02, y - s * .66, x + s * .22, y - s * .72, x + s * .30, y - s * .54), ('C', x + s * .42, y - s * .50, x + s * .54, y - s * .34, x + s * .50, y - s * .30), ('C', x + s * .3, y - s * .40, x + s * .1, y - s * .42, x - s * .1, y - s * .36), ('C', x - s * .3, y - s * .40, x - s * .5, y - s * .32, x - s * .56, y - s * .36), 'Z'); fs48(c, 'A9B8F2' if tod != 'day' else 'FFFFFF', lw, ink)
def porch49(c, t, n, open_=0.0, lamp=1.0, tod='night', inside=None, bang=0.0, snow_=1.0, plate=True, dx=0.0, roof=True):
    """A front door, straight on. inside: what one sees behind it when it is open (a function that draws the whole picture; the door cuts it out)."""
    wall, dcol = DOOR49[n]; ink = INK; nt = tod != 'day'; boards49(c, -300, -100, 1700, 1500, wall, tod); sn = rgb('A9B8F2') if nt else rgb('FFFFFF'); X0, X1, Y0, Y1 = 340, 740, 470, 1240
    if lamp and nt: soft(c, 840, 640, 760, 760, rgb('FFB24A'), .60 * lamp)
    rr(c, X0 - 34, Y0 - 34, X1 - X0 + 68, Y1 - Y0 + 60, 12); fs48(c, col49('F4EFE6', tod, .35 * lamp * nt), 12, ink); c.save(); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0 + 20); c.clip()
    if inside: inside(c)
    else: c.set_source_rgb(*rgb('FFC861')); c.paint()
    c.restore(); c.rectangle(X0, Y0, X1 - X0, Y1 - Y0 + 20); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); w = (X1 - X0) * (1 - .86 * open_); sk = 60 * open_; q = col49(dcol, tod, .22 * lamp * nt)
    path(c, ('M', X0, Y0), ('L', X0 + w, Y0 - sk), ('L', X0 + w, Y1 + 20 + sk * .4), ('L', X0, Y1 + 20), 'Z'); fs48(c, q, 12, ink)
    if open_ < .5:
        cx = X0 + w / 2
        if n == 4: knock49(c, cx, Y0 + 250, 84, bang); [(c.new_path(), c.arc(a, b, 11, 0, 7), fs48(c, 'B9C0DC', 5, ink)) for a in (X0 + 34, X0 + w - 34) for b in (Y0 + 40, Y0 + 180, Y0 + 420, Y0 + 560, Y0 + 700)]
        elif n == 7:
            rr(c, cx - 120, Y0 + 70, 240, 300, 8); fs48(c, '2A2D52', 8, ink); text(c, 'THE', cx, Y0 + 130, 46, SUN_L); text(c, 'SNOW', cx, Y0 + 206, 74, PAPER); text(c, 'PLOWS', cx, Y0 + 278, 68, PAPER); poly(c, [(cx + 6, Y0 + 296), (cx - 26, Y0 + 336), (cx - 2, Y0 + 336), (cx - 12, Y0 + 362), (cx + 30, Y0 + 320), (cx + 6, Y0 + 320)]); fs48(c, 'FFD166', 5, ink); c.new_path(); c.arc(X0 + 78, Y0 + 470, 44, 0, 7); fs48(c, 'B6E84A', 7, ink); text(c, 'LOUD', X0 + 78, Y0 + 481, 32, INK); rr(c, cx + 6, Y0 + 430, 130, 62, 8); fs48(c, 'F48FB4', 7, ink); text(c, 'KNOCK', cx + 71, Y0 + 458, 26, INK); text(c, 'LOUDER', cx + 71, Y0 + 484, 26, INK)
        else:
            R = 96; [(c.new_path(), c.arc(cx, Y0 + 230, R, 0, 7), c.set_source_rgb(*q48(col)), c.set_line_width(ww), c.stroke()) for ww, col in ((76, ink), (54, 'E0A050'))]; [line(c, [(cx + (R - 20) * math.cos(b), Y0 + 230 + (R - 20) * math.sin(b)), (cx + (R + 20) * math.cos(b + .25), Y0 + 230 + (R + 20) * math.sin(b + .25))], 8, rgb('A86A2E')) for b in [i * .628 for i in range(10)]]; line(c, [(cx, Y0 + 130), (cx, Y0 + 60)], 10, ink); [(poly(c, [(cx, Y0 + 336), (cx + m * 52, Y0 + 312), (cx + m * 52, Y0 + 362)]), fs48(c, 'FFF3DC', 6, ink)) for m in (-1, 1)]
    kx = X0 + w - 46 * (1 - open_) - 6; (c.new_path(), c.arc(kx, (Y0 + Y1) / 2 + 90, 20, 0, 7), fs48(c, 'FFD166', 8, ink)) if open_ < .8 else None
    rr(c, 812, 560, 64, 104, 14); fs48(c, mix(rgb('55649C'), rgb('FFF0B8'), lamp) if nt else rgb('E8EEFA'), 9, ink); poly(c, [(796, 564), (844, 520), (892, 564)]); fs48(c, '2A2D52', 9, ink); (glow(c, 844, 612, 260, rgb('FFC35A'), .8 * lamp) if nt and lamp else None)
    if plate: rr(c, 776, 730, 136, 126, 16); fs48(c, mix(rgb('FFFFFF'), rgb('FFE2A0'), .35) if nt else 'FFFFFF', 10, ink); text(c, str(n), 844, 838, 112 if n < 10 else 98, (.07, .09, .26))
    if n == 4:
        moto49(c, 90, 1240, 640, t, False, snow_, tod); rr(c, 44, 560, 236, 150, 10); fs48(c, col49('FFD166', tod, .3), 9, ink); text(c, 'BEWARE', 162, 624, 58, INK); text(c, 'OF THE YARN', 162, 680, 37, INK)
        if snow_: path(c, ('M', 36, 640), ('C', 70, 628, 110, 650, 160, 638), ('C', 210, 628, 250, 650, 290, 636), ('L', 292, 724), ('C', 220, 736, 90, 732, 34, 722), 'Z'); fs48(c, sn, 8, ink)
    if n == 10: rr(c, 30, 560, 220, 270, 10); fs48(c, mix(rgb('26306A'), rgb('FFCB6A'), .9 if nt else .4), 11, ink); [(oval(c, 78 + 62 * i, 770, 36, 26), fs48(c, 'D9964A', 7, ink)) for i in range(3)]; line(c, [(20, 800), (260, 800)], 16, ink); line(c, [(140, 560), (140, 830)], 8, ink)
    if n == 7: [(c.new_path(), c.arc(60 + 62 * i, 560 + 22 * math.sin(i * 1.4), 15, 0, 7), fs48(c, ('FFD166', 'F48FB4', 'B6E84A', '9CE4FF')[i % 4], 6, ink)) for i in range(4)]; rr(c, 60, 930, 170, 330, 22); fs48(c, '9A6FD0', 11, ink); oval(c, 145, 930, 85, 26); fs48(c, 'FFFFFF', 10, ink); path(c, ('M', 58, 928), ('C', 70, 870, 220, 870, 232, 928), ('C', 200, 942, 90, 942, 58, 928), 'Z'); fs48(c, sn, 8, ink)
    if roof:
        rr(c, -60, 262, 1200, 66, 8); fs48(c, col49('F4EFE6', tod, .25 * lamp * nt), 11, ink); path(c, ('M', -60, 272), ('C', 100, 180, 300, 214, 540, 196), ('C', 760, 178, 960, 214, 1140, 272), ('L', 1140, 276), ('L', -60, 276), 'Z'); fs48(c, sn, 11, ink); R = random.Random(n); [(poly(c, [(x - 13, 326), (x + 13, 326), (x, 326 + L_)]), fs48(c, 'D2ECFF' if nt else 'F2FAFF', 6, ink)) for x, L_ in [(R.uniform(-20, 1100), R.uniform(30, 96)) for _ in range(15)]]
    path(c, ('M', -300, 1262), ('C', -100, 1230, 160, 1262, 330, 1256), ('L', 750, 1256), ('C', 900, 1262, 1080, 1226, 1400, 1262), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); g = cairo.LinearGradient(0, 1240, 0, 1920); a, b = ('8C9EE4', '3A4A96') if nt else ('FFFFFF', 'CFDDF4'); g.add_color_stop_rgb(0, *rgb(a)); g.add_color_stop_rgb(1, *rgb(b)); c.set_source(g); c.fill(); (spot49(c, 700, 1300, 640, 130, rgb('FF9A2E'), .55 * lamp) if nt and lamp else None)
    if open_ > .1 and nt: spot49(c, 540, 1310, 520 * open_, 150, rgb('FFB24A'), .8 * open_)
# ---------------- three rooms ----------------
def yarn49(c, x, y, r, col, tail=None):
    c.new_path(); c.arc(x, y, r, 0, 7); fs48(c, col, max(4, r * .13)); q = mix(q48(col), INK, .28); [(c.new_path(), c.arc(x + a * r, y + b * r, r * k, s_, e_), st48(c, q, max(2, r * .07))) for a, b, k, s_, e_ in ((-.6, .3, 1.0, -1.0, .1), (-.75, .35, 1.0, -1.0, .0), (.5, .7, 1.0, 3.6, 4.9), (.5, .95, 1.05, 3.7, 4.8))]
    if tail: st = [(x + r * .6, y + r * .8)] + tail; P = dense49(st); line(c, P, r * .22, INK); line(c, P, r * .11, q48(col))
def warmwall49(c, a, b, y=1200, floor='9A5A3A', pattern=None):
    vgrad(c, ((0, a), (1, b)), 0, y); (pattern(c) if pattern else None); c.rectangle(-300, y, 1700, 1200); fillc(c, floor); c.rectangle(-300, y - 26, 1700, 30); fs48(c, mix(rgb(floor), INK, .35), 8)
def knit49(c, t=0.0, moto=True, cat=True):
    """Number 4 from inside: everything here wears something that he has knitted."""
    def d(g):
        warmwall49(g, 'F0B08A', 'D9806A', 1230, '8A4A44', lambda k: [(k.new_path(), k.arc(60 + 120 * (i % 9) + 60 * (j % 2), 90 + 110 * j, 11, 0, 7), fillc(k, 'FFE0B8', .55)) for i in range(9) for j in range(10)])
        [(line(g, [(x, 0), (x, y - r)], 6, INK), g.new_path(), g.arc(x, y, r, 0, 7), fs48(g, q, 8)) for x, y, r, q in ((70, 470, 40, SC49[0]), (190, 420, 34, SC49[3]), (900, 430, 36, SC49[2]), (1010, 480, 42, SC49[1]))]
        rr(g, 660, 520, 230, 250, 12); fs48(g, SC49[3], 11); band49(g, [(676, 536 + 6 * 0), (874, 536)], 26, 3); band49(g, [(676, 754), (874, 754)], 26, 3); rr(g, 694, 556, 162, 180, 6); fs48(g, 'FFF6E9', 6); face26_(g, 775, 640, 50); text(g, 'MOM', 775, 728, 40, INK)
        rr(g, 40, 700, 300, 26, 8); fs48(g, '7A4A34', 9); [yarn49(g, 84 + 74 * i, 664, 36, q) for i, q in enumerate((SC49[0], '8CE0D0', SC49[3], SC49[2]))]
    put48(c, tex49('knit', 1080, 1920, d))
    if moto: moto49(c, 560, 1330, 900, t)
    if cat: catknit49(c, 910, 1190, 150, t)
def face26_(c, x, y, r):
    """His mother. The same eyebrows, and the same beard, nearly."""
    c.new_path(); c.arc(x, y, r, 0, 7); fs48(c, 'E9B48E', 6); path(c, ('M', x - r, y), ('C', x - r * 1.2, y - r * 1.3, x + r * 1.2, y - r * 1.3, x + r, y), ('C', x + r * .5, y - r * .7, x - r * .5, y - r * .7, x - r, y), 'Z'); fs48(c, 'D8D8E8', 6); c.new_path(); c.arc(x, y - r * 1.12, r * .36, 0, 7); fs48(c, 'D8D8E8', 6)
    for m in (-1, 1): oval(c, x + m * r * .36, y + r * .10, r * .10, r * .15); fillc(c, INK); line(c, [(x + m * r * .14, y - r * .12), (x + m * r * .62, y - r * .26)], r * .17, rgb('5A3222'))
    c.new_path(); c.arc(x, y + r * .38, r * .28, .4, math.pi - .4); st48(c, INK, r * .09)
def catknit49(c, x, y, s, t=0.0):
    """A cat in a turtleneck."""
    lw = s * .05; path(c, ('M', x - s * .42, y), ('C', x - s * .5, y - s * .7, x - s * .2, y - s * .95, x, y - s * .95), ('C', x + s * .2, y - s * .95, x + s * .5, y - s * .7, x + s * .42, y), 'Z'); fs48(c, SC49[2], lw); [line(c, [(x - s * .36, y - s * k), (x + s * .36, y - s * k)], s * .07, q48(SC49[1])) for k in (.22, .46)]; w = .12 * math.sin(t * 2); P = dense49([(x + s * .38, y - s * .05), (x + s * .70, y - s * .05), (x + s * (.86 + w), y - s * .35), (x + s * (.78 + w), y - s * .65)]); line(c, P, s * .15, INK); line(c, P, s * .08, rgb('4A4660'))
    for m in (-1, 1): poly(c, [(x + m * s * .12, y - s * 1.50), (x + m * s * .42, y - s * 1.78), (x + m * s * .44, y - s * 1.30)]); fs48(c, '4A4660', lw)
    oval(c, x, y - s * 1.20, s * .46, s * .38); fs48(c, '4A4660', lw); b = 1 if (t % 3.1) < .12 else 0
    for m in (-1, 1): (line(c, [(x + m * s * .18 - s * .08, y - s * 1.24), (x + m * s * .18 + s * .08, y - s * 1.24)], s * .04, INK) if b else (oval(c, x + m * s * .18, y - s * 1.24, s * .10, s * .12), fs48(c, 'FFE07A', lw * .6), oval(c, x + m * s * .18, y - s * 1.24, s * .03, s * .09), fillc(c, INK)))
    poly(c, [(x - s * .05, y - s * 1.08), (x + s * .05, y - s * 1.08), (x, y - s * 1.02)]); fillc(c, 'F48FB4'); rr(c, x - s * .32, y - s * .98, s * .64, s * .18, s * .08); fs48(c, SC49[0], lw)
def note49(c, x, y, w, words, rot=0.0, pin='B6E84A', col='FFF6E9'):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2, -w * .5, w, w, w * .03); fs48(c, col, w * .035); [text(c, q, 0, -w * .24 + w * (.20 if len(words) > 3 else .24) * i, w * sz, INK if i < len(words) - 1 else rgb('3E5A9A')) for i, (q, sz) in enumerate(words)]; c.new_path(); c.arc(0, -w * .46, w * .065, 0, 7); fs48(c, pin, w * .025); c.restore()
NOTES49 = [(('PLEASE.', .20), ("IT'S 10 PM.", .165), ('- NO. 12', .15)), (('PLEASE!', .20), ("IT'S 11 PM.", .165), ('- NO. 12', .15)), (('WHY?', .27), ('- NO. 12', .15)), (('STILL?', .24), ('- NO. 12', .15)), (('I CAN HEAR', .15), ('YOU FROM', .15), ('NO. 12.', .15), ('- NO. 12', .13)), (('PLEASE.', .20), ('- NO. 12', .15))]
def drumkit49(c, x, y, s, t=0.0, hit=(0, 0, 0)):
    """Her drums. hit: how hard the two cymbals and the big drum have just been hit (0 to 1)."""
    lw = s * .014; [(line(c, [(x + m * s * .46, y), (x + m * s * .42, y - s * .74)], s * .022, INK), c.save(), c.translate(x + m * s * .42, y - s * .74), c.rotate(m * .16 + hit[i] * .22 * math.sin(t * 34)), oval(c, 0, 0, s * .22, s * .035), fs48(c, 'FFD166', lw), c.restore()) for i, m in enumerate((-1, 1))]
    for m in (-1, 1): X = x + m * s * .22; rr(c, X - s * .14, y - s * .70, s * .28, s * .20, s * .03); fs48(c, '9A6FD0', lw); oval(c, X, y - s * .70, s * .14, s * .035); fs48(c, 'FFFFFF', lw)
    r = s * .29 * (1 + .04 * hit[2]); c.new_path(); c.arc(x, y - s * .28, r, 0, 7); fs48(c, '9A6FD0', lw * 1.2); c.new_path(); c.arc(x, y - s * .28, r * .86, 0, 7); fs48(c, 'FFF6E9', lw); text(c, 'THE', x, y - s * .385, s * .07, INK); text(c, 'SNOW', x, y - s * .285, s * .12, rgb('3E5A9A')); text(c, 'PLOWS', x, y - s * .185, s * .105, rgb('3E5A9A'))
    for m in (-1, 1): X = x + m * s * .44; rr(c, X - s * .13, y - s * .36, s * .26, s * .30, s * .03); fs48(c, '9A6FD0', lw); oval(c, X, y - s * .36, s * .13, s * .035); fs48(c, 'FFFFFF', lw)
def drumroom49(c, t=0.0, hit=(0, 0, 0), notes=True, kit=True):
    """Number 7 from inside. He has written to her six times."""
    def d(g):
        warmwall49(g, '6A4A9A', '8A5A9A', 1230, '4A3A6A'); rr(g, 40, 420, 230, 320, 6); fs48(g, 'F2A03C', 9); text(g, 'WORLD', 155, 500, 58, INK); text(g, 'TOUR', 155, 562, 66, INK); text(g, 'NO. 7', 155, 640, 50, PAPER); text(g, '(GARAGE)', 155, 700, 40, INK)
        P = [(-20 + 110 * i, 390 + 34 * math.sin(i * 1.3)) for i in range(12)]; line(g, dense49(P), 6, INK)
        if notes: [note49(g, 412 + 222 * (i % 3) + (0, 6, 2)[i % 3], 530 + 232 * (i // 3), 192, NOTES49[i], (-.07, .05, -.03, .08, -.05, .06)[i], ('B6E84A', 'F48FB4', 'FFD166')[i % 3]) for i in range(6)]
    put48(c, tex49('drum' + str(int(notes)), 1080, 1920, d)); [(glow(c, -20 + 110 * i, 408 + 34 * math.sin(i * 1.3), 60, q48(('FFD166', 'F48FB4', '9CE4FF')[i % 3]), .7 if (int(t * 3) + i) % 3 else .25), c.new_path(), c.arc(-20 + 110 * i, 408 + 34 * math.sin(i * 1.3), 14, 0, 7), fs48(c, ('FFD166', 'F48FB4', '9CE4FF')[i % 3], 5)) for i in range(12)]
    if kit: drumkit49(c, 540, 1400, 760, t, hit)
def ladder49(c, a, b, w, n=7, lw=9, col='F2B63C', a_=1.0, ink=INK, fat=.17):
    """A ladder from point a to point b. ink None: only its shape, as a pale place on a wall."""
    d = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(d) * w / 2, math.cos(d) * w / 2; q = q48(col); L_ = [([(a[0] + m * nx, a[1] + m * ny), (b[0] + m * nx, b[1] + m * ny)]) for m in (-1, 1)]; G = [[(lerp(a[0], b[0], (i + .6) / n) - nx, lerp(a[1], b[1], (i + .6) / n) - ny), (lerp(a[0], b[0], (i + .6) / n) + nx, lerp(a[1], b[1], (i + .6) / n) + ny)] for i in range(n)]
    for o, k in ((lw * 2, ink), (0, q)):
        if k is not None: [line(c, P, w * fat * .85 + o, k, a_) for P in G]; [line(c, P, w * fat + o, k, a_) for P in L_]
def loaf49(c, x, y, s, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); oval(c, 0, 0, s, s * .46); fs48(c, 'E0A050', s * .09); [line(c, [(s * k, -s * .24), (s * (k + .20), s * .12)], s * .10, rgb('B8742E')) for k in (-.55, -.18, .18)]; c.restore()
def bakery49(c, t=0.0, gap=1.0, back=0.0):
    """Number 10 from inside: an oven, bread, and a pale place on the wall where a ladder used to hang. back: the ladder is on its hooks again."""
    def d(g):
        warmwall49(g, 'FFE2A8', 'F2B878', 1230, 'B07A4A', lambda k: [line(k, [(x, 0), (x, 1230)], 26, rgb('FFD694'), .6) for x in range(20, 1100, 90)])
        for j, y in enumerate((560, 760)): rr(g, 30, y, 420, 24, 6); fs48(g, '8A5A34', 9)
        [loaf49(g, 100 + 118 * i, 528, 54, -.1 + .1 * i) for i in range(3)]; rr(g, 60, 640, 190, 118, 8); fs48(g, 'E8D8B0', 9); text(g, 'BULBS', 155, 696, 50, INK); text(g, '11 + 12', 155, 742, 44, rgb('3E5A9A')); [(rr(g, 290 + 74 * i, 680, 56, 78, 10), fs48(g, q, 8)) for i, q in enumerate(('8FB4E8', 'F48FB4'))]
        rr(g, 40, 860, 400, 400, 20); fs48(g, '5A6890', 12); rr(g, 84, 940, 312, 230, 14); fs48(g, 'FF9A3C', 11); oval(g, 240, 1110, 96, 44); fs48(g, 'C98440', 8); [(g.new_path(), g.arc(100 + 70 * i, 900, 17, 0, 7), fs48(g, 'E8EEFA', 6)) for i in range(5)]
    put48(c, tex49('bake', 1080, 1920, d)); glow(c, 240, 1050, 300, rgb('FF9A2E'), .35 + .08 * noise(t))
    if gap: ladder49(c, (790, 1130), (790, 440), 200, 7, 0, 'FFF6DC', .95, None, .20); [(line(c, [(m, 452), (m, 500), (m + 26, 500)], 16, INK), line(c, [(m, 452), (m, 500), (m + 26, 500)], 7, rgb('C9D0EE'))) for m in (672, 892)]; rr(c, 676, 352, 228, 66, 8); fs48(c, 'FFF6E9', 8); text(c, 'LADDER', 790, 402, 48, INK)
    if back > .01: ladder49(c, (790, 1130 - 60 * (1 - back)), (790, 440 - 60 * (1 - back)), 200, 7, 9)

# ---------------- small people, and what is left ----------------
def mini49(c, x, y, h, kind, t=0.0, wave=1.0, lit=1.0, face=True):
    """A neighbor from far away, waving. h: how tall in the picture."""
    q = lambda v: mt(v, lit) if lit < .99 else q48(v); ink = mink(lit) if lit < .99 else INK; lw = max(1.2, h * .030); col, sk, w = {'bear': (PINKR, 'E9B48E', .52), 'drum': ('2A2D52', '9A6040', .30), 'baker': ('F6F4EE', '7A4E36', .32)}.get(kind, (HOUSE49[kind % 12] if isinstance(kind, int) else '8FB4E8', ('F6CFAE', 'B97C56', '8A5638', 'E3AE86')[kind % 4 if isinstance(kind, int) else 0], .32)); w *= h; top = y - h * .70; r = h * .155
    rr(c, x - w / 2, top, w, h * .66, w * .42); fs48(c, q(col), lw, ink); a = 1.1 + .5 * math.sin(t * 9 + h); sx, sy = x + w * .40, top + h * .14; P = [(sx, sy), (sx + h * .13, sy - h * .10 * wave), (sx + h * .13 + h * .10 * math.cos(a), sy - h * (.10 + .24 * math.sin(a)) * wave)]; line(c, P, h * .11 + lw, ink); line(c, P, h * .11 - lw * .6, q(col)); c.new_path(); c.arc(*P[-1], h * .060, 0, 7); fs48(c, q(sk), lw, ink); line(c, [(x - w * .40, sy), (x - w * .5 - h * .04, sy + h * .22)], h * .11 + lw, ink); line(c, [(x - w * .40, sy), (x - w * .5 - h * .04, sy + h * .22)], h * .11 - lw * .6, q(col))
    if kind == 'drum': [(c.new_path(), c.arc(x + m * r * .95, top - r * 1.5, r * .55, 0, 7), fs48(c, q('2E2230'), lw, ink)) for m in (-1, 1)]
    c.new_path(); c.arc(x, top - r * .75, r, 0, 7); fs48(c, q(sk), lw, ink)
    if kind == 'bear': c.new_path(); c.arc(x, top - r * .45, r * 1.02, .15, math.pi - .15); c.close_path(); fs48(c, q('5A3222'), lw, ink)
    if kind == 'baker': [(c.new_path(), c.arc(x + m * r * .95, top - r * .85, r * .34, 0, 7), fs48(c, q('F6F4EE'), lw, ink)) for m in (-1, 1)]; line(c, [(x - r * .8, top - r * .42), (x, top - r * .55), (x + r * .8, top - r * .42)], r * .34, q('F6F4EE'))
    if kind == 'drum': c.new_path(); c.arc(x, top - r * .75, r, math.pi, 0); fs48(c, q('2E2230'), lw, ink)
    if face and h > 60: [(oval(c, x + m * r * .36, top - r * .80, r * .10, r * .14), fillc(c, ink)) for m in (-1, 1)]
def bird49(c, x, y, s, t=0.0):
    """A chickadee."""
    lw = s * .07; b = s * .03 * math.sin(t * 16); path(c, ('M', x + s * .55, y - s * .55 + b), ('L', x + s * 1.05, y - s * .86 + b), ('L', x + s * .66, y - s * .28 + b), 'Z'); fs48(c, '4A5078', lw); oval(c, x, y - s * .42 + b, s * .62, s * .42, -.18); fs48(c, 'F4F2EA', lw); path(c, ('M', x + s * .1, y - s * .62 + b), ('C', x + s * .5, y - s * .70 + b, x + s * .7, y - s * .5 + b, x + s * .62, y - s * .34 + b), ('C', x + s * .4, y - s * .26 + b, x + s * .1, y - s * .34 + b, x + s * .1, y - s * .62 + b), 'Z'); fs48(c, '6A74A0', lw * .8); c.new_path(); c.arc(x - s * .40, y - s * .86 + b, s * .34, 0, 7); fs48(c, 'F4F2EA', lw); c.save(); c.new_path(); c.arc(x - s * .40, y - s * .86 + b, s * .33, 0, 7); c.clip(); c.rectangle(x - s, y - s * 1.3 + b, s * 1.2, s * .40); fillc(c, '23253E'); c.rectangle(x - s, y - s * .70 + b, s * .62, s * .3); fillc(c, '23253E'); c.restore()
    c.new_path(); c.arc(x - s * .50, y - s * .86 + b, s * .055, 0, 7); fillc(c, (1, 1, 1)); poly(c, [(x - s * .72, y - s * .90 + b), (x - s * .92, y - s * .80 + b), (x - s * .70, y - s * .76 + b)]); fs48(c, '3A3C58', lw * .6); [line(c, [(x + s * d, y - s * .08 + b), (x + s * d, y)], s * .06, INK) for d in (-.12, .14)]
YEAR49 = (('9CC8F0', 'FFFFFF', 'C9D6E8', 0), ('BFE3F5', '9BD48A', 'F2B9D0', 1), ('6CC2F2', '6FC46A', '4FA85A', 2), ('F5C99A', 'D9A25A', 'E8743A', 3), ('AFC2E0', 'F6FAFF', 'B9C9E6', 0), ('8AD0F0', '86D07A', '5DB35A', 2))
def years49(c, t, i, k=0.0):
    """The same house in the last six years, and he walks past it. The man on the porch waves every time."""
    sky, gr, tr, kind = YEAR49[i]; vgrad(c, ((0, sky), (1, mix(rgb(sky), (1, 1, 1), .5))), 0, 900); ink = INK; c.rectangle(-10, 860, 1100, 1100); fillc(c, gr); c.rectangle(-10, 1150, 1100, 800); fillc(c, 'E8EDF6' if kind == 0 else 'A9B4C8'); line(c, [(-10, 1150), (1090, 1150)], 12, ink)
    for x, s in ((90, 1.0), (1000, .9)):
        line(c, [(x, 900), (x, 640)], 34 * s, ink); line(c, [(x, 900), (x, 640)], 18 * s, rgb('7A5A44')); [(c.new_path(), c.arc(x + a * 110 * s, 560 + b * 110 * s, 92 * s, 0, 7), fs48(c, tr, 11)) for a, b in ((-.7, .3), (.7, .3), (0, -.5))]; [(c.new_path(), c.arc(x + a * 110 * s, 560 + b * 110 * s, 84 * s, 0, 7), fillc(c, tr)) for a, b in ((-.7, .3), (.7, .3), (0, -.5), (0, .2))]
    q = rgb('5A6290'); quad49(c, [(250, 900), (250, 560), (830, 560), (830, 900)], q, 12, ink); quad49(c, [(190, 580), (540, 340), (890, 580)], rgb('FFFFFF') if kind == 0 else rgb('8A4A4A'), 12, ink); rr(c, 440, 620, 200, 280, 8); fs48(c, '1C1E34', 11); knock49(c, 540, 700, 34); rr(c, 672, 640, 74, 78, 10); fs48(c, 'FFFFFF', 9); text(c, '4', 709, 704, 68, (.07, .09, .26)); rr(c, 290, 640, 110, 120, 8); fs48(c, '7FA6D8', 10); c.rectangle(220, 896, 640, 28); fs48(c, 'C9A27A', 10)
    mini49(c, 540, 905, 330, 'bear', t * 1.0 + i, 1.0)
def hall49(c, t=0.0, open_=1.0):
    """His own hall, from inside, with the door."""
    warmwall49(c, 'B9C8EE', '8FA0D8', 1230, '6A5A8E'); rr(c, 250, 420, 580, 830, 12); fs48(c, 'F4EFE6', 14); c.save(); c.rectangle(290, 462, 500, 790); c.clip(); vgrad(c, ((0, '0C1440'), (.62, '2A3A86'), (.63, '7486C8'), (1, '5A6CB4')), 462, 1252); drift49(c, t, 500, 1240, .7, 18, 5, 1200); c.restore(); c.rectangle(290, 462, 500, 790); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); path(c, ('M', 290, 462), ('L', 190, 400), ('L', 190, 1330), ('L', 290, 1252), 'Z'); fs48(c, 'F2B63C', 12); c.new_path(); c.arc(214, 880, 17, 0, 7); fs48(c, 'C9D0EE', 8)
    rr(c, 868, 760, 170, 210, 10); fs48(c, 'FFF6E9', 9); text(c, '12', 953, 900, 116, (.07, .09, .26))
def coat49(c, x, y, s, t=0.0, bend=0.0):
    """The one with the light, close: a long coat, and where his face should be there is only the lantern. x, y: his collar; s: how wide his shoulders are."""
    K, G = (.05, .07, .19), rgb('FFE2A0'); c.save(); c.translate(x, y + s * 2.2); c.rotate(bend); c.translate(-x, -y - s * 2.2); path(c, ('M', x - s * .26, y), ('C', x - s * .56, y + s * .08, x - s * .60, y + s * .5, x - s * .72, y + s * 5), ('L', x + s * .72, y + s * 5), ('C', x + s * .60, y + s * .5, x + s * .56, y + s * .08, x + s * .26, y), 'Z'); fs48(c, K, s * .026, G); [line(c, [(x + m * s * .10, y + s * .02), (x + m * s * .34, y + s * .42), (x + m * s * .06, y + s * .62)], s * .02, G, .55) for m in (-1, 1)]; line(c, [(x, y + s * .55), (x, y + s * 5)], s * .02, G, .5); [(c.new_path(), c.arc(x - s * .08, y + s * (.86 + .40 * i), s * .034, 0, 7), fillc(c, G, .8)) for i in range(5)]
    path(c, ('M', x - s * .30, y + s * .04), ('C', x - s * .32, y - s * .16, x + s * .32, y - s * .16, x + s * .30, y + s * .04), ('C', x + s * .1, y + s * .14, x - s * .1, y + s * .14, x - s * .30, y + s * .04), 'Z'); fs48(c, mix(K, G, .10), s * .026, G); c.restore()
