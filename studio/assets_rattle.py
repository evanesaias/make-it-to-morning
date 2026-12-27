"""Set pieces for Night 35 (a snakebite six miles from the road): badlands whose stripes run through every hill (`land35`), a prairie rattlesnake from the front, from the side, coiled and on her way (`sface35`, `shead35`, `coil35`, `snake35`),
his yellow pack so big that its zipper is a mouth with two eyes behind it (`pack35`), the same pack cut open (`inside35`), a mitten that becomes a balloon (`balloon35`), prairie dogs by day and burrowing owls by night in the same holes (`pdog35`, `owl35`),
a trail post, a very long stick with a red ribbon, a phone in the middle of a call, the people at 911, a doctor and a map with every rattlesnake in the country on it."""
import rig
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink, watch14
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_sea import pill, torch
from assets_cave import soundword
from assets_poles import folk26, face26, SKIN
from assets_tide import boot29, foot29, print29
from runstory import carrier, bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))

# ---------------- badlands ----------------
TD35 = {
 'sunset': dict(sky=('2A1A60', '7A2C84', 'E5545C', 'FF984E', 'FFE096'), band=('FFDDA6', 'F2A46E', 'D8694E', 'FBCB92', 'B9493F', 'FFE6BE', 'E07E56'), far=('C2587A', 'E98A6E'), sh='4A1C4E', ground=('CF8052', '7A3C42'), grass=('E0A848', '8E5A38'), ink='2A1238', lit=1.0, star=0),
 'dusk':   dict(sky=('131344', '3A2470', '8E3C86', 'E8707A', 'FFB98A'), band=('D9A8B4', 'B87A98', '8E4E7E', 'CB93A4', '74396C', 'E2BCBE', 'A3648C'), far=('6E3E84', 'A85E92'), sh='241246', ground=('8A5678', '452A58'), grass=('A8806A', '543A54'), ink='1A0E34', lit=.84, star=.5),
 'night':  dict(sky=('050818', '0D1645', '22327E', '4C5AAE'), band=('A4AEE4', '7D86CC', '5760A8', '929CDA', '464C92', 'B4BDEC', '6B74BC'), far=('26306E', '3A4690'), sh='10143E', ground=('5A639E', '262C60'), grass=('8490C6', '333B74'), ink='0A0C2A', lit=.74, star=1),
 'dawn':   dict(sky=('5C84D6', 'A6A4E2', 'FFB7A4', 'FFE2A2'), band=('FFF3D2', 'FBCFA6', 'EE9C84', 'FFE2B8', 'D97C74', 'FFF7E0', 'F4B092'), far=('A98CC4', 'D9A2B4'), sh='7A4478', ground=('F2C494', 'B07A78'), grass=('EBC264', 'B58A54'), ink='4A2A54', lit=1.0, star=0),
}
_c35 = {}
def fins35(c, P, x0, x1, y0, h, n, seed, lit=1.0, step=34, spread_=1.0, bandy=None, op=1.0):
    """A wall of clay fins. Its stripes lie at the same height everywhere, that is what makes the place. y0: its foot; h: how high."""
    R = random.Random(seed); pk = []
    for i in range(n): u = (i + R.uniform(.15, .85)) / n; pk.append((lerp(x0, x1, u), h * R.uniform(.42, 1.0) * (.72 + .28 * math.sin(math.pi * u)), (x1 - x0) / n * R.uniform(.95, 1.6) * spread_))
    def top(x):
        v = 0
        for a, b, w in pk: d = abs(x - a) / w; v = max(v, b * (max(0, 1 - d) ** .82) - (6 * math.sin(x * .07 + a)) * (d > .06))
        e = clamp(min(x - x0 + 40, x1 + 40 - x) / ((x1 - x0) * .22)); return v * e ** .8
    xs = list(range(int(x0 - 40), int(x1 + 41), 7)); rid = [(x, y0 - top(x) - 5 * math.sin(x * .19) * (top(x) > 30)) for x in xs]; c.save(); poly(c, rid + [(x1 + 40, y0 + 30), (x0 - 40, y0 + 30)]); c.clip(); y = (bandy or y0) - 1500; k = 0; RB = random.Random(77)
    while y < y0 + 40:
        hh = step * RB.uniform(.45, 1.5); col = P['band'][k % len(P['band'])]; Q = [(x, y + 5 * math.sin(x * .013 + k) + 3 * math.sin(x * .041 + k * 2)) for x in range(int(x0 - 60), int(x1 + 81), 24)]; poly(c, Q + [(x1 + 80, y + hh + 16), (x0 - 60, y + hh + 16)]); fillc(c, col); line(c, Q, 3, rgb(P['sh']), .22); y += hh; k += 1
    pk.sort()
    for i, (a, b, w) in enumerate(pk):      # every fin has a side in the shade, and gullies
        yt = y0 - top(a); r_ = [(x, y0 - top(x)) for x in range(int(a), int(a + w * .9), 8)]; e = r_[-1] if r_ else (a, yt)
        poly(c, [(a, yt - 4)] + r_ + [(e[0] + w * .10, y0 + 30), (a + w * .16, y0 + 30), (a + w * .04, lerp(yt, y0, .5))]); fillc(c, P['sh'], .40)
        for j in range(4):
            s_ = R.choice((-1, 1)) * R.uniform(.12, .62); gx = a + s_ * w; gy = y0 - top(gx) * R.uniform(.66, .92); G_ = [(gx + (10 * math.sin(v * 9 + j) + s_ * 26 * v), lerp(gy, y0 + 20, v)) for v in [q / 6 for q in range(7)]]; line(c, G_, 5, rgb(P['sh']), .38)
    c.restore(); line(c, rid, 6, rgb(P['ink']), .55 * op); [line(c, [(a - w * .30, y0 - top(a - w * .30)), (a - 3, y0 - top(a) + 3)], 5, (1, 1, .92), .35 * lit) for a, b, w in pk]
def _land35(tod, w=1640, h=2400, hz=1000, seed=35):
    key = (tod, hz, seed)
    if key in _c35: return _c35[key]
    P = TD35[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz - 30, w, h)
    if P['star']:
        for i in range(int(330 * P['star'])): x, y, r_ = R.uniform(0, w), 14 + hz * .92 * R.random() ** 1.25, R.random() ** 3; c.new_path(); c.arc(x, y, 1.2 + 3.4 * r_, 0, 7); fillc(c, (1, 1, .96), (.30 + .6 * R.random()) * (1 if tod == 'night' else .6))
        for i in range(70 if tod == 'night' else 0): u = R.random(); soft(c, 120 + 1400 * u, hz * (.10 + .55 * u) + R.uniform(-70, 70), R.uniform(120, 260), R.uniform(50, 110), rgb('9AA6F6'), .06, .5)
    if tod in ('sunset', 'dusk', 'dawn'):
        for i in range(13): y = hz * (.16 + .062 * i) + R.uniform(-12, 12); x = R.uniform(0, w); L_ = R.uniform(200, 560); col = fd(P['sky'][-1], P['sky'][min(n - 1, 2)], R.random() * .8); path(c, ('M', x - L_, y), ('C', x - L_ * .5, y - 26, x + L_ * .4, y - 30, x + L_, y - 4), ('C', x + L_ * .4, y + 16, x - L_ * .4, y + 20, x - L_, y), 'Z'); fillc(c, col, .55)
    for i, (dy, hh) in enumerate(((10, 170), (24, 110))):      # far away: only outlines
        RR = random.Random(seed + i); ph = [RR.uniform(0, 6) for _ in range(4)]; Q = [(x, hz + dy - hh * (.30 + .40 * abs(math.sin(x * .0061 + ph[0])) + .22 * abs(math.sin(x * .017 + ph[1])) + .10 * abs(math.sin(x * .05 + ph[2])))) for x in range(-10, w + 21, 9)]; poly(c, Q + [(w + 20, hz + 200), (-10, hz + 200)]); fillc(c, P['far'][i])
    fins35(c, P, 60, 700, hz + 62, 330, 7, seed + 4, P['lit'], 24, 1.1, hz + 62, .8); fins35(c, P, 800, w + 60, hz + 66, 370, 8, seed + 9, P['lit'], 24, 1.1, hz + 62, .8)
    fins35(c, P, -90, 420, hz + 130, 590, 5, seed + 21, P['lit'], 38, 1.1, hz + 130); fins35(c, P, 1230, w + 130, hz + 130, 660, 5, seed + 33, P['lit'], 38, 1.1, hz + 130)
    c.rectangle(0, hz + 112, w, h); lgrad(c, 0, hz + 112, 0, hz + 900, ((0, P['ground'][0]), (1, P['ground'][1]))); c.fill()
    for i in range(1500):      # grass
        v = R.random() ** 1.6; y = hz + 116 + 520 * v; x = R.uniform(-10, w + 10); q = 10 + 46 * v
        if 520 < x < 1120 and R.random() < .55 * (1 - .3 * v): continue
        a = R.uniform(-.42, .42); line(c, [(x, y), (x + q * a * .5, y - q * .6), (x + q * a * 1.3, y - q)], 2 + 3.4 * v, fd(P['grass'][0], P['grass'][1], R.random()), .85)
    for i in range(26): v = R.random(); y = hz + 170 + 900 * v; x = R.uniform(0, w); L_ = R.uniform(60, 170) * (1 + v); line(c, [(x, y), (x + L_ * .35, y + 8 * R.uniform(-1, 1)), (x + L_ * .6, y + 14 * R.uniform(-1, 1)), (x + L_, y + 10 * R.uniform(-1, 1))], 3 + 3 * v, rgb(P['sh']), .25)
    _c35[key] = s; return s
def land35(c, tod, dx=0.0, dy=0.0, hz=1000, tod2=None, k=0.0, seed=35):
    """The whole place, wider and higher than the picture. dx: moves it (from -240 to 240)."""
    for q, a in ((tod, 1.0), (tod2, k)):
        if q and a > .004: c.set_source_surface(_land35(q, hz=hz, seed=seed), -280 + dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(a)
def tufts35(c, t, y, P, x0=-60, x1=W + 60, n=40, s=60, seed=1, wind=1.0, a=1.0):
    """Grass in front, in a little wind."""
    R = random.Random(seed)
    for i in range(n): x = R.uniform(x0, x1); q = s * R.uniform(.5, 1.2); yy = y + R.uniform(0, s * .5); [line(c, [(x + 5 * j, yy), (x + 5 * j + q * b * .4, yy - q * .6), (x + 5 * j + q * b + 7 * wind * math.sin(t * 2.4 + x * .01), yy - q)], s * .075, fd(P['grass'][0], P['grass'][1], R.random()), a) for j, b in enumerate((-.42, -.12, .20, .46))]
def mound35(c, x, y, w, P, lit=1.0, part='all'):
    """The door of a prairie dog. part: 'back' the hole, 'front' the lip that hides whoever is in it."""
    if part in ('all', 'back'): path(c, ('M', x - w * .62, y + w * .10), ('C', x - w * .46, y - w * .12, x - w * .30, y - w * .20, x, y - w * .20), ('C', x + w * .30, y - w * .20, x + w * .46, y - w * .12, x + w * .62, y + w * .10), 'Z'); fillc(c, fd(P['ground'][0], P['sh'], .28)); oval(c, x, y - w * .10, w * .27, w * .085); fillc(c, (.06, .03, .10))
    if part in ('all', 'front'): path(c, ('M', x - w * .66, y + w * .12), ('C', x - w * .50, y - w * .02, x - w * .34, y - w * .09, x - w * .26, y - w * .09), ('C', x - w * .16, y - w * .02, x + w * .16, y - w * .02, x + w * .26, y - w * .09), ('C', x + w * .34, y - w * .09, x + w * .50, y - w * .02, x + w * .66, y + w * .12), 'Z'); fillc(c, fd(P['ground'][0], (1, 1, 1), .14)); line(c, [(x - w * .26, y - w * .09), (x - w * .12, y - w * .04), (x + w * .12, y - w * .04), (x + w * .26, y - w * .09)], w * .022, rgb(P['sh']), .5)

# ---------------- the snake ----------------
SK, SKD, SKL, BLO, BLE, EYE35 = 'DDB47C', '9A6A3C', 'F6E4B8', '7C4A2A', 'FBEBC4', 'FFCB2E'
def _pts(P, step=9):
    """Points at even distances along a line."""
    out = [P[0]]; rest = step
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        d = math.hypot(x1 - x0, y1 - y0); q = rest
        while q <= d: out.append((lerp(x0, x1, q / d), lerp(y0, y1, q / d))); q += step
        rest = q - d
    return out
def curve35(*q, n=16):
    """A line through bends: ((x, y), (x1, y1, x2, y2, x, y), ...)."""
    P = [q[0]]
    for b in q[1:]: x0, y0 = P[-1]; P += [((1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * b[0] + 3 * (1 - u) * u * u * b[2] + u ** 3 * b[4], (1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * b[1] + 3 * (1 - u) * u * u * b[3] + u ** 3 * b[5]) for u in [i / n for i in range(1, n + 1)]]
    return P
def snake35(c, P, w, lit=1.0, taper=.30, neck=.10, blot=1.0, shade=1.0, phase=0.0, rings=.16):
    """Her body along the points P, from the tail to the neck. w: how thick; taper: the part of it that gets thin toward the tail; rings: near the tail the blotches turn into rings."""
    P = _pts(P, max(4, w * .16)); n = len(P); ink = mink(lit); lw = w * .13; q = lambda v: mt(v, lit)
    W_ = [w * (lerp(.34, 1, ease(min(1, (i / n) / max(.001, taper)))) if taper else 1) * (lerp(1, .74, ease(ramp(i / n, 1 - neck, 1))) if neck else 1) for i in range(n)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); seg = [(i, min(n - 1, i + 3)) for i in range(0, n - 1, 3)]
    for i, j in seg: line(c, P[i:j + 1], W_[i] + lw * 2, ink)
    for i, j in seg: line(c, P[i:j + 1], W_[i], q(SK))
    if shade:
        for i, j in seg: line(c, [(x, y + W_[i] * .27) for x, y in P[i:j + 1]], W_[i] * .42, q(SKD), .30 * shade)
    d = 0; nx = w * .5 + phase * w * .9; k = 0
    for i in range(1, n - 1):
        d += math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])
        if d >= nx and blot:
            a = math.atan2(P[i + 1][1] - P[i - 1][1], P[i + 1][0] - P[i - 1][0]); r_ = W_[i]; nx += r_ * .92; k += 1; ring = i / n < rings; oval(c, *P[i], r_ * (.20 if ring else .34), r_ * (.52 if ring else .40), a); fillc(c, q(BLE), .9 if not ring else .5); oval(c, *P[i], r_ * (.13 if ring else .25), r_ * (.52 if ring else .31), a); fillc(c, q(BLO))
    for i, j in seg[2:-2]: line(c, [(x, y - W_[i] * .30) for x, y in P[i:j + 1]], W_[i] * .09, (1, 1, 1), .30 * lit)
    return P
def rattle35(c, x, y, s, rot=0.0, t=0.0, k=0.0, lit=1.0):
    """What everybody hears. x, y: where the tail ends; it points along rot (0: up). k: how fast it goes."""
    ink = mink(lit); q = lambda v: mt(v, lit); a = .30 * k * math.sin(t * 95)
    if k > .05:
        for g in (-1, 1): c.save(); c.translate(x, y); c.rotate(rot + g * .30 * k); path(c, ('M', -s * .15, 0), ('L', -s * .10, -s * .95), ('L', s * .10, -s * .95), ('L', s * .15, 0), 'Z'); fillc(c, q('F3DDB0'), .28 * k); c.restore()
    c.save(); c.translate(x, y); c.rotate(rot + a)
    for i in range(7): v = 1 - .085 * i; yy = -s * .135 * i; rr(c, -s * .19 * v, yy - s * .17, s * .38 * v, s * .19, s * .075); fill_stroke(c, q('EBCB92' if i % 2 else 'F8E4B4'), s * .042, ink)
    c.restore()
    if k > .05: [(c.save(), c.translate(x, y), c.rotate(rot), c.new_path(), c.arc(0, -s * .55, s * (.55 + .22 * j), g - .38, g + .38), c.set_source_rgba(*rgb('FFF3CF'), .75 * k * (.5 + .5 * math.sin(t * 40 + j))), c.set_line_width(s * .055), c.stroke(), c.restore()) for j in range(2) for g in (0, math.pi)]
def seye35(c, x, y, r, look=(0, 0), lid=.35, blink=0.0, lit=1.0, side=1, brow=0.0, glow_=0.0, rim=True):
    """One of her eyes: a slit, and an opinion. side: 1 the right one on the picture. brow: 1 angry, -1 surprised."""
    ink = mink(lit); (glow(c, x, y, r * 3.2, rgb(EYE35), .5 * glow_) if glow_ > .02 else None)
    if rim: oval(c, x, y, r * 1.18, r * 1.18); fillc(c, ink)
    c.save(); oval(c, x, y, r, r); c.clip(); c.rectangle(x - r * 2, y - r * 2, r * 4, r * 4); fillc(c, mt(EYE35, max(lit, .5 + .5 * glow_))); glow(c, x, y + r * .3, r * 1.1, rgb('FFF0A0'), .7); px, py = x + look[0] * r * .42, y + look[1] * r * .36; sl = lerp(.16, .34, clamp(-brow)); oval(c, px, py, r * sl, r * .78); fillc(c, (.05, .03, .08)); c.new_path(); c.arc(px + r * .26, py - r * .34, r * .15, 0, 7); fillc(c, (1, 1, 1), .95)
    if lid > .01 or blink > .5: v = 1.15 if blink > .5 else lid; b = side * (.30 * brow); c.save(); c.translate(x, y - r + 2 * r * v); c.rotate(b); c.rectangle(-r * 2, -r * 4, r * 4, r * 4); fillc(c, mt(SKD, lit)); line(c, [(-r * 2, 0), (r * 2, 0)], r * .20, ink); c.restore()
    c.restore()
def tongue35(c, x, y, s, k, t, lit=1.0, down=False):
    """k: how far it is out."""
    if k <= .03: return
    L_ = s * k; b = .10 * s * math.sin(t * 34); q = rgb('F0344A')
    if down: P = [(x, y), (x + b * .4, y + L_ * .6)]; F = [[P[1], (x + b - s * .16 * k, y + L_)], [P[1], (x + b + s * .16 * k, y + L_)]]
    else: P = [(x, y), (x + L_ * .6, y + b * .4)]; F = [[P[1], (x + L_, y + b - s * .13 * k)], [P[1], (x + L_, y + b + s * .13 * k)]]
    for w, col in ((s * .15, mink(lit)), (s * .075, q)): [line(c, S_, w, col) for S_ in [P] + F]
def sface35(c, x, y, s, t=0.0, look=(0, 0), lid=.42, blink=0.0, lit=1.0, brow=.5, tongue=0.0, tilt=0.0, mouth=0.0, sq=0.0):
    """Face to face. s: how wide her head is. mouth: 1 pleased, -1 not, 0 as always."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * (1 + .10 * sq), s * (1 - .16 * sq)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lw = .042
    tongue35(c, 0, .36, .40, tongue, t, lit, True)
    H_ = (('M', 0, -.40), ('C', .22, -.42, .36, -.34, .44, -.18), ('C', .56, .00, .60, .18, .46, .30), ('C', .36, .39, .26, .37, .17, .42), ('C', .10, .465, -.10, .465, -.17, .42), ('C', -.26, .37, -.36, .39, -.46, .30), ('C', -.60, .18, -.56, .00, -.44, -.18), ('C', -.36, -.34, -.22, -.42, 0, -.40), 'Z'); path(c, *H_); fill_stroke(c, q(SK), lw, ink); c.save(); path(c, *H_); c.clip()
    path(c, ('M', -.62, .30), ('C', -.3, .20, -.12, .16, 0, .16), ('C', .12, .16, .3, .20, .62, .30), ('L', .62, .6), ('L', -.62, .6), 'Z'); fillc(c, q(SKL), .85)
    for k in (-1, 1):
        path(c, ('M', k * .15, -.02), ('C', k * .30, .10, k * .44, .22, k * .62, .24), ('L', k * .62, .06), ('C', k * .46, .06, k * .34, -.02, k * .24, -.12), 'Z'); fillc(c, q(BLO), .85); [line(c, [(k * a, b), (k * e, f)], .022, q(BLE)) for a, b, e, f in ((.14, .02, .60, .285), (.27, -.13, .60, .045))]
        oval(c, k * .13, -.33, .10, .055, k * .5); fillc(c, q(BLO), .8)
    path(c, ('M', 0, -.46), ('C', .10, -.40, .08, -.22, 0, -.16), ('C', -.08, -.22, -.10, -.40, 0, -.46), 'Z'); fillc(c, q(BLO), .7); c.restore()
    for k in (-1, 1): seye35(c, k * .255, -.045, .112, look, lid, blink, lit, k, brow)
    for k in (-1, 1): a = .055 * brow; path(c, ('M', k * .07, -.115 + a), ('C', k * .18, -.20 + a * .4, k * .34, -.22 - a, k * .47, -.115 - a), ('C', k * .36, -.165 - a, k * .20, -.150 + a * .5, k * .07, -.085 + a), 'Z'); fill_stroke(c, q(SKD), .030, ink)
    [(oval(c, k * .062, .235, .020, .026, k * .4), fillc(c, ink)) for k in (-1, 1)]; [(oval(c, k * .165, .165, .024, .018, k * .5), fillc(c, ink)) for k in (-1, 1)]
    m = .05 * mouth; c.new_path(); c.move_to(-.36, .285 - m * 1.6); c.curve_to(-.22, .37 + m, -.10, .325 + m, 0, .335 + m); c.curve_to(.10, .325 + m, .22, .37 + m, .36, .285 - m * 1.6); c.set_source_rgb(*ink); c.set_line_width(.032); c.stroke(); c.restore()
def shead35(c, x, y, s, rot=0.0, face=1, t=0.0, open_=0.0, tongue=0.0, look=0.0, lid=.36, blink=0.0, brow=.5, lit=1.0, part='all'):
    """Her head from the side. x, y: where the neck comes in; s: its length; face: 1 looks to the right. part: 'low' only the lower jaw, 'top' only the rest, so that something can be between them."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); lw = .052; o = open_
    if o > .02 and part == 'all': ua, la = -.22 * o, .62 * o; U_ = (.90 * math.cos(ua) - .05 * math.sin(ua), .90 * math.sin(ua) + .05 * math.cos(ua)); L2 = (.20 + .62 * math.cos(la) - .02 * math.sin(la), .06 + .62 * math.sin(la) + .02 * math.cos(la)); poly(c, [(.12, .04), U_, (lerp(U_[0], L2[0], .5) - .10, lerp(U_[1], L2[1], .5)), L2, (.16, .12)]); fillc(c, q('B8404E'))
    if part != 'top': c.save(); c.translate(.20, .06); c.rotate(.62 * o); path(c, ('M', -.22, -.06), ('L', .66, -.01), ('C', .74, .03, .68, .115, .54, .125), ('C', .30, .16, .05, .17, -.12, .15), 'Z'); fill_stroke(c, q(SKL), lw, ink); c.restore()
    if part == 'low': c.restore(); return
    tongue35(c, .94, .06, .5, tongue, t, lit)
    c.save(); c.rotate(-.22 * o); [path(c, ('M', a - .040, .03), ('C', a - .035, .12, a - .06, .19, a - .085, .25 * o + .05), ('C', a + .0, .19, a + .035, .12, a + .040, .03), 'Z') or fill_stroke(c, q('FFFDF2'), .022, ink) for a in ((.80,) if o > .15 else ())]
    T_ = (('M', -.10, -.17), ('C', .04, -.34, .28, -.37, .46, -.335), ('C', .68, -.30, .88, -.20, .985, -.08), ('C', 1.03, .00, .99, .065, .91, .065), ('L', .30, .075), ('C', .16, .15, .02, .20, -.10, .15), ('C', -.19, .06, -.19, -.08, -.10, -.17), 'Z'); path(c, *T_); fill_stroke(c, q(SK), lw, ink); c.save(); path(c, *T_); c.clip()
    path(c, ('M', .62, -.10), ('C', .44, -.02, .20, .10, -.02, .20), ('L', -.12, .06), ('C', .08, -.04, .30, -.14, .50, -.20), 'Z'); fillc(c, q(BLO), .85); [line(c, [(a, b), (e, f)], .026, q(BLE)) for a, b, e, f in ((.64, -.075, .02, .215), (.48, -.215, -.10, .045))]; oval(c, .20, -.31, .13, .05, .1); fillc(c, q(BLO), .75); line(c, [(.92, .03), (.40, .045)], .03, q(SKL), .7); c.restore()
    seye35(c, .575, -.155, .088, (look, 0), lid, blink, lit, 1, 0); path(c, ('M', .42, -.265), ('C', .52, -.33, .66, -.30, .74, -.195 + .05 * brow), ('C', .64, -.25 + .05 * brow, .54, -.255, .44, -.225), 'Z'); fill_stroke(c, q(SKD), .032, ink); oval(c, .90, -.075, .020, .015, .5); fillc(c, ink); oval(c, .765, -.045, .022, .016, .4); fillc(c, ink); c.restore(); c.restore()
def ring35(c, x, y, a, b, w, lit=1.0, off=0.0, part='all'):
    """One turn of the coil."""
    ink = mink(lit); q = lambda v: mt(v, lit); g = (0, 2 * math.pi) if part == 'all' else (0, math.pi) if part == 'front' else (math.pi, 2 * math.pi)
    def go(dy=0): c.new_path(); c.save(); c.translate(x, y + dy); c.scale(a, b); c.arc(0, 0, 1, *g); c.restore()
    c.set_line_cap(cairo.LINE_CAP_BUTT if part != 'all' else cairo.LINE_CAP_ROUND); go(); c.set_source_rgb(*ink); c.set_line_width(w * 1.24); c.stroke(); go(); c.set_source_rgb(*q(SK)); c.set_line_width(w); c.stroke(); go(w * .25); c.set_source_rgba(*q(SKD), .34); c.set_line_width(w * .46); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    U = _pts([(x + a * math.cos(g[0] + (g[1] - g[0]) * i / 60), y + b * math.sin(g[0] + (g[1] - g[0]) * i / 60)) for i in range(61)], w * .95)
    for i, (px, py) in enumerate(U): an = math.atan2((py - y) / b, (px - x) / a) if b else 0; rot = math.atan2(b * math.cos(an), -a * math.sin(an)); oval(c, px, py + w * .02, w * .34, w * .36, rot); fillc(c, q(BLE), .9); oval(c, px, py + w * .02, w * .24, w * .27, rot); fillc(c, q(BLO))
    go(-w * .30); c.set_source_rgba(1, 1, 1, .26 * lit); c.set_line_width(w * .10); c.stroke()
def coil35(c, x, y, s, t=0.0, lit=1.0, rattle=0.0, up=1.0, face=1, headf=None, breathe=1.0, tail=True, tside=1):
    """Coiled up. x, y: the ground under her; s: how wide she lies there. headf(c, x, y): draws her head where the neck ends; up: how high she holds it."""
    w = s * .165; b_ = 1 + .012 * breathe * math.sin(t * 2.2); soft(c, x, y + w * .1, s * .60, w * .55, (.05, .02, .10), .5)
    if tail: tx, ty = x + tside * s * .47, y - s * .42; snake35(c, curve35((x + tside * s * .10, y - w * .4), (x + tside * s * .52, y - w * .2, x + tside * s * .60, y - s * .20, tx, ty)), w * .62, lit, taper=1.0, neck=0)[0];
    if tail: snake35(c, list(reversed(curve35((x + tside * s * .20, y - w * .5), (x + tside * s * .54, y - w * .5, x + tside * s * .55, y - s * .22, tx, ty)))), w * .60, lit, taper=.9, neck=0, rings=.45); rattle35(c, tx, ty, s * .20, tside * -.12, t, rattle, lit)
    ring35(c, x, y - w * .55, s * .385 * b_, s * .115, w, lit); ring35(c, x + s * .01, y - w * 1.30, s * .295 * b_, s * .088, w * .97, lit); ring35(c, x - s * .005, y - w * 2.0, s * .200 * b_, s * .060, w * .92, lit)
    nx, ny = x + face * s * .10, y - w * 2.5 - s * .30 * up; N_ = curve35((x - face * s * .12, y - w * 2.2), (x + face * s * .10, y - w * 2.3 - s * .02, x - face * s * .24, y - w * 2.5 - s * .20 * up, nx, ny)); snake35(c, N_, w * .82, lit, taper=0, neck=.35, rings=0); (headf(c, nx, ny) if headf else None); return nx, ny

# ---------------- the pack ----------------
PK, PKD, PKL = 'FFC23D', 'D98E1E', 'FFE08A'
def pack35(c, x, y, s, t=0.0, gap=0.0, eyes=1.0, look=(0, 0), lid=.40, blink=0.0, brow=.5, glow_=0.0, lit=1.0, tilt=0.0, sq=0.0, ribbon=1.0, bulge=1.0, inside=None, straps=True, ow=.80, pop=None):
    """His pack from the front. x, y: the ground under it; s: its height. gap: how far the zipper stands open (0 to 1): then it is a mouth with two eyes in it, and ow is how wide this mouth is (1: the whole zipper; it has two sliders, one at each corner). glow_: something in there gives light. inside(c): what is to be seen in the gap, in units of s about its middle; pop(c): what comes out of it, hidden only by its lower lip (in pixels, 0, 0 is the middle of the zipper). sq: squashed."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(1 + .10 * sq, 1 - .10 * sq); b = 1 + .05 * bulge; Z = -.63
    if straps: [(path(c, ('M', k * s * .30, -s * .90), ('C', k * s * .58, -s * .80, k * s * .56, -s * .24, k * s * .36, -s * .10)), c.set_source_rgb(*ink), c.set_line_width(s * .085), c.stroke_preserve(), c.set_source_rgb(*q(PKD)), c.set_line_width(s * .045), c.stroke()) for k in (-1, 1)]
    c.new_path(); c.arc(0, -s * .985, s * .085, math.pi, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(s * .062); c.stroke_preserve(); c.set_source_rgb(*q('E8674F')); c.set_line_width(s * .030); c.stroke()
    B_ = (('M', -s * .30, 0), ('C', -s * .41 * b, -s * .01, -s * .43 * b, -s * .12, -s * .43 * b, -s * .30), ('C', -s * .43 * b, -s * .55, -s * .42, -s * .66, -s * .38, -s * .78), ('C', -s * .33, -s * .96, -s * .16, -s * 1.0, 0, -s * 1.0), ('C', s * .16, -s * 1.0, s * .33, -s * .96, s * .38, -s * .78), ('C', s * .42, -s * .66, s * .43 * b, -s * .55, s * .43 * b, -s * .30), ('C', s * .43 * b, -s * .12, s * .41 * b, -s * .01, s * .30, 0), 'Z'); path(c, *B_); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(PK), lw, ink)
    c.save(); path(c, *B_); c.clip(); path(c, ('M', s * .16, -s * 1.02), ('C', s * .30, -s * .7, s * .30, -s * .3, s * .20, s * .02), ('L', s * .6, s * .02), ('L', s * .6, -s * 1.02), 'Z'); fillc(c, q(PKD), .42); oval(c, -s * .20, -s * .86, s * .13, s * .05, -.5); fillc(c, (1, 1, 1), .35 * lit); c.restore()
    P_ = (('M', -s * .30, -s * .40), ('L', s * .30, -s * .40), ('C', s * .34, -s * .30, s * .34, -s * .16, s * .29, -s * .07), ('L', -s * .29, -s * .07), ('C', -s * .34, -s * .16, -s * .34, -s * .30, -s * .30, -s * .40), 'Z'); path(c, *P_); fill_stroke(c, q(fd(PK, PKD, .30)), lw * .85, ink); line(c, [(-s * .26, -s * .355), (s * .26, -s * .355)], s * .016, ink, .8); [line(c, [(-s * .25 + s * .036 * i, -s * .37), (-s * .25 + s * .036 * i, -s * .34)], s * .008, ink, .7) for i in range(15)]
    c.new_path(); c.arc(0, -s * .165, s * .070, math.pi, 2 * math.pi); c.close_path(); fillc(c, q(EMBER)); [line(c, [(math.sin(a) * s * .092, -s * .165 - math.cos(a) * s * .092), (math.sin(a) * s * .120, -s * .165 - math.cos(a) * s * .120)], s * .018, q(EMBER)) for a in (-1.1, -.55, 0, .55, 1.1)]; line(c, [(-s * .12, -s * .145), (s * .12, -s * .145)], s * .018, q(EMBER))
    # the zipper: shut it is a line, open it is a mouth
    g = s * .150 * gap; zw = s * .355; ow = ow if gap > .02 else .03; ZY = lambda u: s * Z + s * .012 * math.sin(math.pi * (u + 1) / 2); lens = lambda u, k: g * k * (max(0, 1 - (u / ow) ** 2) ** .42)
    US = [ow * (-1 + i / 12) for i in range(25)]; Up = [(zw * u, ZY(u) - lens(u, 1.05)) for u in US]; Lo = [(zw * u, ZY(u) + lens(u, .82)) for u in US]
    if gap > .02:
        poly(c, Up + Lo[::-1]); fillc(c, (.05, .03, .09)); c.save(); poly(c, Up + Lo[::-1]); c.clip(); (soft(c, 0, s * Z + s * .10, s * .42, s * .20, rgb('8FE8FF'), .85 * glow_) if glow_ > .02 else None); c.translate(0, s * Z + s * .005); c.scale(s, s); (inside(c) if inside else None)
        if eyes > .02: oval(c, 0, .05, .34, .16); fillc(c, mix((.05, .03, .09), mt(SKD, lit), .34 + .25 * glow_)); [seye35(c, k * .118, .0, .072, look, lid, blink, max(lit, .8), k, brow, .5 * eyes) for k in (-1, 1)]; [line(c, [(k * .040, -.075 + .02 * brow), (k * .205, -.085 - .035 * brow)], .030, ink) for k in (-1, 1)]
        c.restore()
    if pop: c.save(); poly(c, Lo + [(zw * 2, ZY(1)), (zw * 2, -s * 4), (-zw * 2, -s * 4), (-zw * 2, ZY(-1))]); c.clip(); c.translate(0, s * Z); pop(c); c.restore()
    side_ = [[(zw * v, ZY(v)) for v in [k * lerp(ow, 1, j / 8) for j in range(9)]] for k in (-1, 1)]
    for E_ in side_ + (([Up] if not pop else []) + [Lo] if gap > .02 else []): line(c, E_, s * .036, ink); line(c, E_, s * .013, q('F4EEE2'), .95)
    if gap > .02: [line(c, [(a_, yy), (a_, yy + d * s * .018)], s * .010, q('F4EEE2')) for (a_, u0), (_, l0) in zip(Up[1:-1], Lo[1:-1]) for yy, d in ((u0, 1), (l0, -1))]
    [line(c, [(a_, yy - s * .012), (a_, yy + s * .012)], s * .009, ink, .9) for E_ in side_ for (a_, yy) in _pts(E_, s * .030)]
    for k in (-1, 1): zx, zy = k * zw * ow, ZY(k * ow); rr(c, zx - s * .023, zy - s * .030, s * .046, s * .060, s * .015); fill_stroke(c, q('C9D0EE'), s * .013, ink); c.save(); c.translate(zx, zy + s * .026); c.rotate(-k * .10 + .12 * math.sin(t * 3 + k)); rr(c, -s * .018, 0, s * .036, s * .100, s * .016); fill_stroke(c, q('E8674F'), s * .013, ink); c.restore()
    c.restore(); (bow(c, x + s * (.30 * math.cos(tilt) + .90 * math.sin(tilt)), y - s * (.90 * math.cos(tilt) - .30 * math.sin(tilt)), s * .22, t, .4, lit, ink) if ribbon > .5 else None)
def sidepack35(c, x, y, s, facing=1, lean=0.0, t=0.0, gap=.5, eyes=1.0, look=(0, 0), lid=.4, blink=0.0, glow_=0.0, lit=1.0, crouch=0.0, hop=0.0, rattle=0.0):
    """The same pack on his back, seen from the side: draw it before him (pack=False). x, y, s, lean, crouch: his."""
    hip = (x - lean * s * .10, y - s * (.32 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(sh[0] - facing * s * .165, sh[1] + s * .10 - hop * s); c.scale(facing, 1); c.rotate(lean + .05 * math.sin(t * 60) * rattle); c.scale(s, s); lw = .024
    path(c, ('M', .10, -.150), ('C', -.02, -.195, -.150, -.160, -.170, -.05), ('C', -.190, .06, -.175, .150, -.120, .165), ('L', .10, .165), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(PK), lw, ink); rr(c, -.200, .015, .095, .125, .03); fill_stroke(c, q(fd(PK, PKD, .4)), lw * .8, ink); c.new_path(); c.arc(-.02, -.178, .030, math.pi, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.020); c.stroke()
    if gap > .02:
        g = .078 * gap; M_ = (('M', -.178, -.030), ('C', -.15, -.030 - g * 1.7, -.02, -.045 - g * 1.7, .06, -.060), ('C', -.02, -.03 + g * 1.0, -.14, -.018 + g * 1.0, -.178, -.030), 'Z'); path(c, *M_); fill_stroke(c, (.05, .03, .09), .034, ink); path(c, *M_); c.set_source_rgb(*q('F4EEE2')); c.set_line_width(.010); c.stroke_preserve(); fillc(c, (.05, .03, .09)); (soft(c, -.07, -.030, .11, .06, rgb('8FE8FF'), .9 * glow_) if glow_ > .02 else None)
        if eyes > .02: c.save(); path(c, *M_); c.clip(); [seye35(c, a, -.040 - .005 * j, .040, (look[0] * facing, look[1]), lid, blink, max(lit, .8), 1, 0, .4) for j, a in enumerate((-.115, -.028))]; c.restore()
    c.restore(); bow(c, sh[0] - facing * s * .150, sh[1] - s * .082 - hop * s, s * .10, t, .6, lit, ink); return sh
def balloon35(c, x, y, r, k=1.0, rot=0.0, t=0.0, lit=1.0, holes=1.0, string=False, col=EMBER, thumb=1, wob=0.0, marks=0):
    """His mitten. k: 0 as always, 1 a balloon. x, y: where the wrist is; it points along rot (0: up)."""
    ink = mink(lit); q = lambda v: mt(v, lit); R_ = r * lerp(1.0, 2.55, k); c.save(); c.translate(x, y); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND); w_ = 1 + .05 * wob * math.sin(t * 6); lw = r * .20
    c.save(); c.translate(thumb * R_ * lerp(.66, .78, k), -R_ * lerp(.62, .72, k)); c.rotate(thumb * lerp(.62, .85, k)); oval(c, 0, -R_ * .16, R_ * lerp(.30, .34, k), R_ * lerp(.46, .42, k)); fill_stroke(c, q(col), lw, ink); c.restore()
    path(c, ('M', -r * .42, r * .05), ('C', -r * .60, -r * .3, -R_ * .98 * w_, -R_ * .35, -R_ * .96 * w_, -R_ * 1.05), ('C', -R_ * .96 * w_, -R_ * 1.72, -R_ * .55, -R_ * 2.02 / w_, 0, -R_ * 2.02 / w_), ('C', R_ * .55, -R_ * 2.02 / w_, R_ * .96 * w_, -R_ * 1.72, R_ * .96 * w_, -R_ * 1.05), ('C', R_ * .98 * w_, -R_ * .35, r * .60, -r * .3, r * .42, r * .05), 'Z'); lgrad(c, -R_, 0, R_, 0, ((0, q(mix(col, (1, 1, 1), .10 + .16 * k)), 1), (.6, q(col), 1), (1, q(mix(col, INK, .22)), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if k > .05: oval(c, -R_ * .44, -R_ * 1.42, R_ * .17, R_ * .34, .42); fillc(c, (1, 1, 1), .62 * k * (.4 + .6 * lit)); c.new_path(); c.arc(-R_ * .60, -R_ * .92, R_ * .055, 0, 7); fillc(c, (1, 1, 1), .6 * k)
    if holes: oval(c, R_ * .20, -R_ * .98, R_ * .36, R_ * .24, -.5); fillc(c, q('C8283A'), .40); [(oval(c, a * R_, -R_ * b, max(r * .12, R_ * .056), max(r * .14, R_ * .068)), fillc(c, mink(lit))) for a, b in ((.06, .88), (.33, 1.08))]
    rr(c, -r * .56, -r * .02, r * 1.12, r * .46, r * .16); fill_stroke(c, q(PAPER), lw * .9, ink); c.restore()
def arm35(c, a, h, r, bend=1, lit=1.0, k=0.0, rot=None, t=0.0, holes=1.0, L_=1.15, thumb=1, wob=0.0, e=None):
    """His right arm from the shoulder a to the wrist h, with the mitten that a snake was hanging on."""
    e = e or joint(*a, *h, r * L_, r * L_, bend); ink = mink(lit); [line(c, [a, e, h], w, q) for w, q in ((r * .60, ink), (r * .40, mt(TEAL, lit)))]; d = math.atan2(h[1] - e[1], h[0] - e[0]) + math.pi / 2 if rot is None else rot; balloon35(c, h[0], h[1], r * .27, k, d, t, lit, holes, thumb=thumb, wob=wob); return e

# ---------------- who lives there ----------------
def pdog35(c, x, y, s, t=0.0, up=1.0, look=(0, 0), lit=1.0, P=None, talk=0.0, blink=0.0, alarm=0.0, hole=True, back=False):
    """A prairie dog in his door. x, y: the middle of the hole; s: how tall he stands; up: how far he is out; alarm: arms up and head back."""
    P = P or TD35['sunset']; ink = mink(lit); q = lambda v: mt(v, lit); (mound35(c, x, y + s * .10, s * 1.05, P, lit, 'back') if hole else None)
    if up > .02:
        c.save(); (c.rectangle(x - s * 2, y - s * 3, s * 4, s * 3.0 + s * .04), c.clip()) if hole else None; c.translate(x, y + s * .06 + s * 1.05 * (1 - up)); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .040
        path(c, ('M', -.24, .06), ('C', -.32, -.18, -.24, -.46, -.15, -.60), ('L', .15, -.60), ('C', .24, -.46, .32, -.18, .24, .06), 'Z'); fill_stroke(c, q('DDA466'), lw, ink); path(c, ('M', -.13, .06), ('C', -.18, -.16, -.13, -.40, 0, -.44), ('C', .13, -.40, .18, -.16, .13, .06), 'Z'); fillc(c, q('F8E2B8'))
        a_ = ease(alarm); c.save(); c.translate(0, -.70 - .03 * a_); c.rotate(look[0] * .10 - .0 * a_)
        for k in (-1, 1): oval(c, k * .165, -.120, .055, .070, k * .3); fill_stroke(c, q('C48A52'), lw * .8, ink)
        path(c, ('M', -.205, .02), ('C', -.225, -.17, -.12, -.245, 0, -.245), ('C', .12, -.245, .225, -.17, .205, .02), ('C', .20, .14, .10, .19, 0, .19), ('C', -.10, .19, -.20, .14, -.205, .02), 'Z'); fill_stroke(c, q('DDA466'), lw, ink); lx, ly = look[0] * .045, look[1] * .035 - .05 * a_
        if not back:
            oval(c, lx * 1.3, .075 + ly, .115, .088); fillc(c, q('F8E2B8')); [((line(c, [(k * .098 + lx - .035, -.035 + ly), (k * .098 + lx + .035, -.035 + ly)], .026, ink)) if blink > .5 else (oval(c, k * .098 + lx, -.040 + ly, .038, .048), fillc(c, ink), c.new_path(), c.arc(k * .098 + lx + .012, -.058 + ly, .013, 0, 7), fillc(c, (1, 1, 1)))) for k in (-1, 1)]; oval(c, lx * 1.5, .035 + ly, .034, .024); fillc(c, ink)
            if talk > .08: oval(c, lx * 1.4, .115 + ly, .040, .022 + .045 * talk); fillc(c, q('8E2F3A')); c.rectangle(lx * 1.4 - .020, .090 + ly, .040, .032); fillc(c, q('FFFDF2'))
            else: line(c, [(lx * 1.4 - .03, .095 + ly), (lx * 1.4, .105 + ly), (lx * 1.4 + .03, .095 + ly)], .015, ink); c.rectangle(lx * 1.4 - .017, .103 + ly, .034, .030); fill_stroke(c, q('FFFDF2'), .008, ink)
        c.restore()
        for k in (-1, 1): h = (k * lerp(.075, .25, a_), lerp(-.33, -.72, a_)); e = (k * .25, lerp(-.38, -.50, a_)); line(c, [(k * .19, -.50), e, h], .095, ink); line(c, [(k * .19, -.50), e, h], .055, q('C48A52'))
        c.restore()
    (mound35(c, x, y + s * .10, s * 1.05, P, lit, 'front') if hole else None)
def owl35(c, x, y, s, t=0.0, turn=0.0, lit=.8, blink=0.0, P=None, up=1.0, look=(0, 0), hole=True, wide=0.0, bob=0.0):
    """A burrowing owl: by night the same doors have other tenants. turn: -1 to 1, where the head points."""
    P = P or TD35['night']; ink = mink(lit); q = lambda v: mt(v, lit); (mound35(c, x, y + s * .06, s * 1.1, P, lit, 'back') if hole else None); y0 = y - s * .02; c.save(); c.translate(x, y0 + s * .9 * (1 - up)); c.scale(s, s); c.translate(0, -.04 * bob); lw = .038; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if up < .98 and hole: pass
    for k in (-1, 1): line(c, [(k * .075, -.30), (k * .080, .02 + .04 * bob)], .060, ink); line(c, [(k * .075, -.30), (k * .080, .02 + .04 * bob)], .026, q('E8D8B0'))
    path(c, ('M', -.20, -.62), ('C', -.30, -.44, -.24, -.24, 0, -.20), ('C', .24, -.24, .30, -.44, .20, -.62), 'Z'); fill_stroke(c, q('A87C54'), lw, ink); [(oval(c, a, b, .048, .024), fillc(c, q('F4E6C8'), .9)) for a, b in ((-.09, -.49), (.02, -.50), (.12, -.47), (-.05, -.41), (.07, -.40), (0, -.32), (-.12, -.36), (.13, -.34))]
    c.save(); c.translate(0, -.72); hx = turn * .085; path(c, ('M', -.225, .06), ('C', -.245, -.12, -.15, -.205, 0, -.205), ('C', .15, -.205, .245, -.12, .225, .06), ('C', .19, .17, .09, .185, 0, .185), ('C', -.09, .185, -.19, .17, -.225, .06), 'Z'); fill_stroke(c, q('A87C54'), lw, ink); [(oval(c, a, -.145, .020, .014), fillc(c, q('F4E6C8'), .9)) for a in (-.09, -.03, .04, .10)]
    sq = 1 - .30 * abs(turn); oval(c, hx, .045, .175 * sq, .115); fillc(c, q('F4E6C8'), .95)
    for k in (-1, 1):
        ex = hx + k * .088 * sq; r_ = .064 * (1 + .18 * wide)
        if blink > .5: line(c, [(ex - .05, .015), (ex + .05, .015)], .026, ink)
        else: oval(c, ex, .012, r_ * (1 - .12 * abs(turn)), r_); fill_stroke(c, rgb('FFD93A'), .022, ink); c.new_path(); c.arc(ex + look[0] * .018 + turn * .012, .012 + look[1] * .016, .030, 0, 7); fillc(c, INK); c.new_path(); c.arc(ex + .014, .0, .010, 0, 7); fillc(c, (1, 1, 1))
        line(c, [(hx + k * .025 * sq, -.040 + .012 * wide), (hx + k * .165 * sq, -.075 - .02 * wide)], .034, q('F4E6C8'))
    poly(c, [(hx - .026, .055), (hx + .026, .055), (hx + turn * .01, .112)]); fill_stroke(c, q('D9B36A'), .014, ink); c.restore(); c.restore(); (mound35(c, x, y + s * .06, s * 1.1, P, lit, 'front') if hole else None)

# ---------------- things ----------------
def bubble35(c, x, y, w, h, tail=(0, 0), k=1.0, inside=None, edge=PAPER, bad=0.0):
    """A thought: a cloud with a picture in it. tail: the head that thinks it. inside(c) is drawn about (x, y)."""
    if k <= .02: return
    N = 15; B_ = [(x + w * .5 * math.cos(b) * .92, y + h * .5 * math.sin(b) * .90) for b in [2 * math.pi * i / N for i in range(N)]]; rad = [h * (.155 + .035 * ((i * 7) % 3)) for i in range(N)]
    with Cam(c, k, x, y):
        [(c.new_path(), c.arc(lerp(tail[0], x + (tail[0] - x) * .35, v), lerp(tail[1], y + h * .46, v), 14 + 24 * v, 0, 7), fill_stroke(c, edge, 10)) for v in (.12, .42, .74)]
        for g, col in ((11, INK), (0, edge)): [(c.new_path(), c.arc(*p, r_ + g, 0, 7), c.set_source_rgb(*col), c.fill()) for p, r_ in zip(B_, rad)]; oval(c, x, y, w * .47, h * .46); fillc(c, col)
        c.save(); c.new_path(); [(c.new_sub_path(), c.arc(*p, r_ - 17, 0, 7)) for p, r_ in zip(B_, rad)]; c.new_sub_path(); c.save(); c.translate(x, y); c.scale(w * .47, h * .46); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.clip(); (inside(c) if inside else None); (c.rectangle(x - w, y - h, 2 * w, 2 * h), fillc(c, (.10, .08, .22), .55 * bad)) if bad > .01 else None; c.restore()
def post35(c, x, y, s, lit=1.0, words=('ROAD', '6 MILES'), k=1.0, face=1):
    """A trail post."""
    ink = mink(lit); q = lambda v: mt(v, lit); rr(c, x - s * .055, y - s, s * .11, s * 1.02, s * .02); fill_stroke(c, q('9A6A44'), s * .020, ink); [line(c, [(x - s * .025 + s * .025 * i, y - s * .95), (x - s * .02 + s * .022 * i, y - s * .05)], s * .008, ink, .35) for i in range(3)]
    w, h = s * .74, s * .30; c.save(); c.translate(x, y - s * .76); c.scale(k, k); f = face; P = [(-f * w * .46, -h * .5), (f * w * .40, -h * .5), (f * w * .60, 0), (f * w * .40, h * .5), (-f * w * .46, h * .5)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('D9A066'), s * .022, ink); [line(c, [(-f * w * .42, h * v), (f * w * .42, h * v)], s * .006, q('8A5A34'), .5) for v in (-.30, .02, .33)]
    text(c, words[0], -f * w * .02, -h * .05, h * .42, ink); text(c, words[1], -f * w * .02, h * .36, h * .40, ink); c.restore()
def stick35(c, x, y, L_, rot=0.0, lit=1.0, t=0.0, ribbon=1.0, w=26, wind=.7, hook=True):
    """The long stick. x, y: its foot; rot 0: straight up. The ribbon is where it forks."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); P = [(0, 0), (w * .22, -L_ * .22), (-w * .20, -L_ * .48), (w * .16, -L_ * .74), (0, -L_ * .93)]; F = [[P[-1], (-w * .55, -L_ * .97), (-w * .95, -L_ * 1.0 - w * .6)], [P[-1], (w * .50, -L_ * .965), (w * 1.15, -L_ * .985), (w * 1.35, -L_ * .955)] if hook else [P[-1], (w * .6, -L_ - w * .3)]]
    for ww, col in ((w * 1.45, ink), (w * .88, mt('B98658', lit))): line(c, P, ww, col); [line(c, f, ww * .72, col) for f in F]
    line(c, [(a - w * .20, b) for a, b in P[:-1]], w * .16, mt('E4B988', lit), .7); [(oval(c, a, -L_ * v, w * .20, w * .30), fillc(c, mt('7A5236', lit))) for a, v in ((w * .10, .30), (-w * .05, .60), (w * .1, .83))]
    c.restore()
    if ribbon > .5: X, Y = x + L_ * .90 * math.sin(rot), y - L_ * .90 * math.cos(rot); bow(c, X, Y, w * 4.2, t, wind, clamp(lit + .15), ink)
def call35(secs, amp=0.0, t=0.0, lab='911', sub='EMERGENCY CALL'):
    """The screen of a phone in the middle of a call (for phone() in assets.py)."""
    def f(c):
        c.rectangle(-300, -560, 600, 1120); lgrad(c, 0, -560, 0, 560, ((0, '1C2A6E'), (1, '0C1238'))); c.fill(); text(c, lab, 0, -230, 220, PAPER); text(c, sub, 0, -150, 50, rgb('9CC8FF')); h, m, s_ = int(secs // 3600), int(secs // 60) % 60, int(secs) % 60; text(c, f'{h}:{m:02d}:{s_:02d}', 0, -40, 104, SUN)
        for i in range(13): a = (.12 + .88 * abs(math.sin(i * 1.7 + t * 21)) * amp) * 74; line(c, [(-216 + 36 * i, 92 - a), (-216 + 36 * i, 92 + a)], 15, rgb('6FE7D8'))
        for dx, col, k in ((-150, 'F4F6FF', 0), (150, '3A4690', 1)): c.new_path(); c.arc(dx, 262, 56, 0, 7); fillc(c, col); ink = INK if k == 0 else PAPER; (poly(c, [(dx - 30, 248), (dx - 12, 248), (dx + 8, 230), (dx + 8, 294), (dx - 12, 276), (dx - 30, 276)]), fillc(c, ink), [(c.new_path(), c.arc(dx + 6, 262, 18 + 13 * j, -.7, .7), c.set_source_rgb(*ink), c.set_line_width(6), c.stroke()) for j in (0, 1)]) if k == 0 else [(c.new_path(), c.arc(dx - 18 + 18 * (j % 3), 244 + 18 * (j // 3), 5.5, 0, 7), fillc(c, ink)) for j in range(9)]
        c.new_path(); c.arc(0, 410, 74, 0, 7); fillc(c, 'F0283C'); c.save(); c.translate(0, 418); c.rotate(2.36); path(c, ('M', -40, -8), ('C', -20, 18, 20, 18, 40, -8), ('L', 26, -22), ('C', 14, -10, -14, -10, -26, -22), 'Z'); c.restore(); line(c, [(-34, 414), (-20, 398), (20, 398), (34, 414)], 20, PAPER)
    return f
def flatphone35(c, x, y, s, t=0.0, on=1.0, lab='', lit=1.0, tilt=0.0, digits=''):
    """The phone, lying on its back at the bottom of the pack. s: its length."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(tilt); rr(c, -s * .5, -s * .055, s, s * .235, s * .07); fill_stroke(c, rgb('1B1E44'), s * .022, ink); c.save(); c.scale(1, .42); rr(c, -s * .5, -s * .26, s, s * .52, s * .10); fill_stroke(c, rgb('2B2F5C'), s * .030, ink); rr(c, -s * .45, -s * .205, s * .90, s * .41, s * .06); fillc(c, mix(rgb('0B0C22'), rgb('CFF4FF'), on)); [(rr(c, s * a_ - s * .032, s * b_ - s * .042, s * .064, s * .084, s * .018), fillc(c, mix(rgb('0B0C22'), rgb(col), on))) for a_, b_, col in ((-.395, -.12, 'FF6438'), (-.395, 0, '39C46D'), (-.395, .12, 'FFC23D'), (-.305, .12, '4DA3E8'), (.395, -.12, '9A6BE0'), (.395, 0, 'F0283C'), (.395, .12, '2BB5A8'), (.305, .12, 'FF6438'), (-.305, 0, 'F2578A'), (.305, 0, '4DA3E8'))]; c.restore()
    if on > .05 and lab: c.save(); c.scale(1, .50); text(c, lab, 0, s * .125, s * .33, mix(rgb('0B0C22'), rgb('D92A3C'), on)); c.restore()
    c.restore()
def bottle35(c, x, y, s, lit=1.0): ink = mink(lit); q = lambda v: mt(v, lit); rr(c, x - s * .17, y - s * .80, s * .34, s * .80, s * .09); fill_stroke(c, q('6FC6E8'), s * .040, ink); c.save(); rr(c, x - s * .17, y - s * .80, s * .34, s * .80, s * .09); c.clip(); c.rectangle(x - s, y - s * .55, 2 * s, s); fillc(c, q('3E9ED6')); c.restore(); rr(c, x - s * .17, y - s * .50, s * .34, s * .16, 0); fill_stroke(c, q(PAPER), s * .025, ink); rr(c, x - s * .11, y - s * .98, s * .22, s * .18, s * .04); fill_stroke(c, q(EMBER), s * .040, ink)
def headlamp35(c, x, y, s, lit=1.0, rot=0.0): ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.save(); c.scale(1, .55); c.arc(0, 0, s * .5, 0, 7); c.restore(); c.set_source_rgb(*ink); c.set_line_width(s * .18); c.stroke_preserve(); c.set_source_rgb(*q('E8674F')); c.set_line_width(s * .10); c.stroke(); rr(c, -s * .22, s * .10, s * .44, s * .34, s * .08); fill_stroke(c, q('C9D0EE'), s * .06, ink); c.new_path(); c.arc(0, s * .27, s * .11, 0, 7); fill_stroke(c, q('FFF3B8'), s * .05, ink); c.restore()
def cutpack35(c, x, y, s, lit=1.0):
    """The pack from the front, cut open: only its rim. Returns nothing; draw what is in it with clip35 around it."""
    ink = mink(lit); c.set_line_join(cairo.LINE_JOIN_ROUND); [line_ for line_ in ()]
    for w, col in ((s * .150, ink), (s * .105, mt(PK, lit)), (s * .030, mt(PKL, lit))): packpath35(c, x, y, s); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def packpath35(c, x, y, s): b = 1.05; path(c, ('M', x - s * .30, y), ('C', x - s * .41 * b, y - s * .01, x - s * .43 * b, y - s * .12, x - s * .43 * b, y - s * .30), ('C', x - s * .43 * b, y - s * .55, x - s * .42, y - s * .66, x - s * .38, y - s * .78), ('C', x - s * .33, y - s * .96, x - s * .16, y - s * 1.0, x, y - s), ('C', x + s * .16, y - s, x + s * .33, y - s * .96, x + s * .38, y - s * .78), ('C', x + s * .42, y - s * .66, x + s * .43 * b, y - s * .55, x + s * .43 * b, y - s * .30), ('C', x + s * .43 * b, y - s * .12, x + s * .41 * b, y - s * .01, x + s * .30, y), 'Z')
def inside35(c, t, x=540, y=1330, s=1010, on=1.0, lab='', look=(0, 0), lid=.40, brow=.5, blink=0.0, rattle=0.0, jolt=0.0, tongue=0.0, mouth=0.0, up=1.0, fs=.30, lamp=1.0, snake=True, over=None):
    """What is in the pack: she, and under her everything that he needs. on: how bright the phone is. over(c): drawn last, still inside."""
    c.save(); packpath35(c, x, y, s); c.clip(); c.rectangle(x - s, y - s * 1.1, 2 * s, s * 1.2); lgrad(c, 0, y - s, 0, y, ((0, '2A2048'), (.55, '3E2C56'), (1, '5A3A5C'))); c.fill(); [line(c, [(x + s * .5 * math.cos(b), y - s * .5 + s * .52 * math.sin(b)), (x + s * .36 * math.cos(b), y - s * .5 + s * .38 * math.sin(b))], 4, (0, 0, 0), .20) for b in [i * math.pi / 14 for i in range(28)]]
    soft(c, x, y - s * .13, s * .62, s * .50, rgb('8FE8FF'), .80 * on); c.rectangle(x - s, y - s * .235, 2 * s, s); fillc(c, '35264A'); line(c, [(x - s, y - s * .235), (x + s, y - s * .235)], 6, INK, .5)
    bottle35(c, x - s * .30, y - s * .20, s * .33, .94); headlamp35(c, x + s * .285, y - s * .40, s * .20, .94, .25); c.save(); c.translate(x + s * .30, y - s * .20); c.rotate(.16); rr(c, -s * .055, -s * .19, s * .11, s * .20, s * .03); fill_stroke(c, rgb('EFE2C0'), s * .012, INK); line(c, [(-s * .055, -s * .09), (s * .055, -s * .09)], s * .022, rgb('E8674F')); c.restore()
    flatphone35(c, x, y - s * .165, s * .66, t, on, ''); dy = -jolt * 16 * abs(math.sin(t * 30)); c.save(); c.translate(0, dy)
    if snake: coil35(c, x, y - s * .185, s * .42, t, .97, rattle, up, 1, lambda c_, a, b: sface35(c_, a - s * .02, b - s * .05, s * fs, t, look, lid, blink, .98, brow, tongue, mouth=mouth), tside=1)
    c.restore()
    if lab: c.save(); c.translate(x, y - s * .125); c.scale(1, .62); text(c, lab, 0, s * .04, s * .125, mix(rgb('0B0C22'), rgb('D92A3C'), on)); c.restore()
    if on > .1: c.set_operator(cairo.OPERATOR_SCREEN); soft(c, x, y - s * .15, s * .50, s * .30, rgb('4AA8C8'), .35 * on * lamp); c.set_operator(cairo.OPERATOR_OVER)
    if over: over(c)
    c.restore(); cutpack35(c, x, y, s)
def vial35(c, x, y, s, lit=1.0, lab=('ANTI-', 'VENOM'), glow_=0.0):
    """The medicine. s: height."""
    ink = mink(lit); q = lambda v: mt(v, lit); (glow(c, x, y - s * .45, s * 1.25, SUN_L, .75 * glow_) if glow_ > .02 else None); rr(c, x - s * .27, y - s * .72, s * .54, s * .72, s * .10); fill_stroke(c, q('DDF1FA'), s * .034, ink); c.save(); rr(c, x - s * .27, y - s * .72, s * .54, s * .72, s * .10); c.clip(); c.rectangle(x - s, y - s * .60, 2 * s, s); fillc(c, q('BFE4F2')); c.restore(); rr(c, x - s * .15, y - s * .85, s * .30, s * .15, s * .03); fill_stroke(c, q('DDF1FA'), s * .030, ink); rr(c, x - s * .19, y - s * 1.0, s * .38, s * .17, s * .035); fill_stroke(c, q('E8674F'), s * .034, ink)
    c.rectangle(x - s * .27, y - s * .54, s * .54, s * .38); fill_stroke(c, q(PAPER), s * .022, ink); [text(c, w_, x, y - s * .375 + i * s * .150, s * .150, ink) for i, w_ in enumerate(lab)]; rr(c, x - s * .20, y - s * .67, s * .05, s * .60, s * .02); fillc(c, (1, 1, 1), .5)
def knife35(c, x, y, s, rot=0.0, lit=1.0): ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', -s * .06, 0), ('L', -s * .06, -s * .62), ('C', -s * .05, -s * .78, s * .04, -s * .88, s * .10, -s * .92), ('L', s * .10, 0), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('DDE4F4'), s * .040, ink); line(c, [(s * .045, -s * .05), (s * .045, -s * .72)], s * .020, q('9AA6C8')); rr(c, -s * .12, -s * .04, s * .26, s * .62, s * .10); fill_stroke(c, q('E8463C'), s * .045, ink); [(c.new_path(), c.arc(s * .01, s * v, s * .028, 0, 7), fillc(c, ink)) for v in (.08, .44)]; c.restore()
def ice35(c, x, y, s, rot=0.0, lit=1.0, t=0.0):
    """A bag of ice."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', -s * .12, -s * .52), ('C', -s * .16, -s * .40, -s * .52, -s * .30, -s * .48, s * .12), ('C', -s * .46, s * .50, -s * .30, s * .52, 0, s * .52), ('C', s * .30, s * .52, s * .46, s * .50, s * .48, s * .12), ('C', s * .52, -s * .30, s * .16, -s * .40, s * .12, -s * .52), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('BFE8F8'), s * .045, ink)
    for a, b, r_ in ((-.22, .22, .3), (.10, .28, -.2), (.28, .02, .5), (-.06, .0, .1), (-.30, -.06, -.3)): c.save(); c.translate(a * s, b * s); c.rotate(r_); rr(c, -s * .115, -s * .115, s * .23, s * .23, s * .04); fill_stroke(c, q('F2FCFF'), s * .026, q('5AA6CC')); c.restore()
    path(c, ('M', -s * .12, -s * .52), ('L', -s * .24, -s * .74), ('L', -s * .06, -s * .68), ('L', 0, -s * .80), ('L', s * .08, -s * .68), ('L', s * .24, -s * .72), ('L', s * .12, -s * .52), 'Z'); fill_stroke(c, q('BFE8F8'), s * .040, ink); line(c, [(-s * .13, -s * .52), (s * .13, -s * .52)], s * .085, ink); line(c, [(-s * .12, -s * .52), (s * .12, -s * .52)], s * .040, q('E8463C')); c.restore()
def keys35(c, x, y, s, rot=0.0, lit=1.0):
    """Any rings? It is the only one he has."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.arc(0, 0, s * .30, 0, 7); c.set_source_rgb(*ink); c.set_line_width(s * .15); c.stroke_preserve(); c.set_source_rgb(*q('D9DFF2')); c.set_line_width(s * .07); c.stroke()
    for a, col in ((-.55, 'F4C84A'), (.05, 'C9D0EE'), (.62, 'E8A05A')): c.save(); c.rotate(a); c.translate(0, s * .30); c.new_path(); c.arc(0, s * .10, s * .14, 0, 7); fill_stroke(c, q(col), s * .05, ink); rr(c, -s * .05, s * .20, s * .10, s * .50, s * .02); fill_stroke(c, q(col), s * .05, ink); [(rr(c, s * .03, s * v, s * .12, s * .08, s * .01), fill_stroke(c, q(col), s * .04, ink)) for v in (.46, .60)]; c.new_path(); c.arc(0, s * .08, s * .045, 0, 7); fillc(c, ink); c.restore()
    c.restore()
def feet35(c, x0, x1, y, k=1.0, lab='6 FEET', size=66, lit=1.0):
    """How far away: a line with a word."""
    if k <= .02: return
    m = (x0 + x1) / 2; a, b = lerp(m, x0, k), lerp(m, x1, k); [(line(c, [(a, y), (b, y)], w, col), [line(c, [(q, y - 34), (q, y + 34)], w, col) for q in (a, b)]) for w, col in ((24, INK), (11, SUN))]; (pill(c, lab, m, y, size, out_back(ramp(k, .6, 1), 1.7), INK, SUN) if k > .6 else None)
STATES35 = [(-124.7, 48.4), (-123.0, 48.3), (-122.8, 49.0), (-95.2, 49.0), (-94.6, 48.7), (-91.4, 48.1), (-89.6, 48.0), (-92.0, 46.7), (-90.5, 46.6), (-88.0, 47.4), (-87.4, 46.5), (-84.6, 46.4), (-84.7, 45.8), (-83.4, 45.2), (-83.3, 44.3), (-83.9, 43.8), (-82.6, 43.9), (-82.5, 42.8), (-83.2, 42.0), (-81.3, 41.7), (-79.0, 42.7), (-79.0, 43.3), (-76.5, 43.5), (-76.2, 44.1), (-74.9, 45.0), (-71.5, 45.0), (-70.0, 46.7), (-69.2, 47.4), (-67.8, 47.1), (-67.8, 45.7), (-67.0, 44.8), (-69.0, 44.0), (-70.7, 43.1), (-70.8, 42.3), (-70.0, 41.8), (-71.4, 41.4), (-73.6, 41.0), (-73.9, 40.5), (-74.2, 39.5), (-75.4, 39.3), (-75.2, 38.3), (-76.0, 37.0), (-75.5, 35.2), (-76.9, 34.6), (-78.0, 33.9), (-79.3, 33.1), (-81.0, 32.0), (-81.4, 30.7), (-80.5, 28.3), (-80.0, 26.8), (-80.4, 25.2), (-81.2, 25.2), (-81.8, 26.2), (-82.7, 27.8), (-82.8, 29.0), (-84.0, 30.1), (-85.3, 29.7), (-86.5, 30.4), (-89.4, 30.3), (-89.2, 29.1), (-90.5, 29.1), (-92.0, 29.6), (-93.8, 29.7), (-95.0, 29.2), (-97.0, 27.8), (-97.2, 26.0), (-99.1, 26.4), (-100.3, 28.3), (-101.4, 29.8), (-102.7, 29.7), (-103.2, 29.0), (-104.5, 29.6), (-106.5, 31.8), (-108.2, 31.8), (-108.2, 31.3), (-111.1, 31.3), (-114.8, 32.5), (-117.1, 32.5), (-118.4, 33.8), (-120.6, 34.5), (-121.9, 36.6), (-122.5, 37.8), (-123.8, 39.3), (-124.4, 40.4), (-124.1, 41.8), (-124.5, 42.8), (-124.0, 44.7), (-124.0, 46.3)]
def at35(x, y, w, lon, lat): k = w / (57.7 * .79); return x + (lon + 95.85) * .79 * k, y - (lat - 37.2) * k
def country35(c, x, y, w, col='F2D9A0', edge=INK, tall=1.0):
    """The country, w wide. at35(x, y, w, lon, lat): where a place is on it."""
    P = [at35(x, y, w, *q) for q in STATES35]; P = [(a, y + (b - y) * tall) for a, b in P]; c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(a + 10, b + 20) for a, b in P]); fillc(c, (0, 0, 0), .25); poly(c, P); fill_stroke(c, rgb(col), 13, edge); return P
KINDS35 = [('E8C68C', 'A87C48', 'FBEFC8', '8A6236', 'FFF6D8'), ('C9A07C', '8A5E46', 'F0DCC0', '5A3428', 'F4DFC2'), ('E09A6A', 'A65E3C', 'F8DCBC', 'B0442E', 'FFE6CC'), ('9CA88C', '66745C', 'E2E8CE', '46553E', 'EEF2DA'), ('D8B4B0', '98706E', 'F6E4DC', '8E4E56', 'FBECE6'), ('B8A06C', '7C683C', 'EFE4BE', '3E3420', 'F6ECC8'), ('E6D08A', 'AA9148', 'FCF4CC', '6E5A26', 'FFF8DA'), ('A89C94', '6E6460', 'E8E0DA', '38302E', 'F2ECE6')]
def kind35(i, fn):
    """Another rattlesnake: the same one in the colours of number i."""
    g = globals(); keep = [g[k] for k in ('SK', 'SKD', 'SKL', 'BLO', 'BLE')]; g.update(zip(('SK', 'SKD', 'SKL', 'BLO', 'BLE'), KINDS35[i % len(KINDS35)]))
    try: return fn()
    finally: g.update(zip(('SK', 'SKD', 'SKL', 'BLO', 'BLE'), keep))

# ---------------- people ----------------
def headset35(c, x, y, r, lit=1.0, side=-1):
    ink = mink(lit); c.new_path(); c.arc(x, y, r * 1.16, math.pi * 1.04, math.pi * 1.96); c.set_source_rgb(*ink); c.set_line_width(r * .24); c.stroke_preserve(); c.set_source_rgb(*mt('6FE7D8', lit)); c.set_line_width(r * .10); c.stroke(); [(oval(c, x + k * r * 1.10, y + r * .06, r * .20, r * .30), fill_stroke(c, mt('2B3A7A', lit), r * .09, ink)) for k in (-1, 1)]; P = [(x + side * r * 1.10, y + r * .30), (x + side * r * .98, y + r * .78), (x + side * r * .40, y + r * .86)]; line(c, P, r * .13, ink); line(c, P, r * .05, mt('C9D0EE', lit)); c.new_path(); c.arc(*P[-1], r * .11, 0, 7); fillc(c, ink)
def coat35(c, x, y, s, seed, lit=1.0, coat='F4F7FC', scrubs='5AB8C4', **k):
    """A doctor, on the same bones as everybody else."""
    r = folk26(c, x, y, s, seed, shirt=coat, pants='4A5A8A', lit=lit, **k); sx, sy = r['shoulder']; ink = mink(lit); poly(c, [(sx - s * .038, sy + s * .005), (sx + s * .038, sy + s * .005), (sx, sy + s * .11)]); fill_stroke(c, mt(scrubs, lit), s * .010, ink); [line(c, [(sx + g * s * .046, sy + s * .004), (sx + g * s * .008, sy + s * .13)], s * .012, ink) for g in (-1, 1)]; line(c, [(sx, sy + s * .13), (sx, sy + s * .30)], s * .008, ink, .7)
    P = [(sx - s * .050, sy + s * .0), (sx - s * .052, sy + s * .10), (sx - s * .02, sy + s * .16)]; line(c, P, s * .016, ink); line(c, [(sx + s * .050, sy + s * .0), (sx + s * .054, sy + s * .12)], s * .016, ink); c.new_path(); c.arc(sx + s * .054, sy + s * .135, s * .018, 0, 7); fill_stroke(c, mt('C9D0EE', lit), s * .009, ink); return r

# ---------------- places seen from close ----------------
def slab35(c, x, y, w, h, P, seed=1, lit=1.0):
    """A flat stone. x, y: the middle of its upper side; w: how wide, h: how high."""
    ink = rgb(P['ink']); R = random.Random(seed); T_ = [(x - w * .5, y + h * .10), (x - w * .38, y - h * .16), (x - w * .05, y - h * .24), (x + w * .30, y - h * .20), (x + w * .5, y + h * .06), (x + w * .34, y + h * .22), (x - w * .20, y + h * .28)]; B_ = [T_[0], T_[6], T_[5], T_[4], (x + w * .53, y + h * .72), (x + w * .40, y + h), (x - w * .36, y + h), (x - w * .54, y + h * .70)]; soft(c, x, y + h, w * .66, h * .22, (.05, .02, .10), .5); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.save(); poly(c, B_); c.clip(); c.rectangle(x - w, y - h, 2 * w, 3 * h); fillc(c, P['band'][1]); [(poly(c, [(x - w, y + h * v), (x, y + h * (v + .05)), (x + w, y + h * v), (x + w, y + h * (v + .13)), (x, y + h * (v + .19)), (x - w, y + h * (v + .13))]), fillc(c, P['band'][j])) for v, j in ((.34, 2), (.56, 4), (.80, 6))]; poly(c, [(x + w * .2, y - h), (x + w, y - h), (x + w, y + h * 2), (x + w * .1, y + h * 2)]); fillc(c, P['sh'], .28); c.restore(); poly(c, B_); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); poly(c, T_); fill_stroke(c, fd(P['band'][0], (1, 1, 1), .12), 11, ink); [line(c, [(x + w * a, y + h * b), (x + w * (a + .10), y + h * (b + .03))], 4, rgb(P['sh']), .35) for a, b in ((-.25, .06), (.05, -.08), (.20, .08))]
def rim35(c, t, y, P, holes=True):
    """We lie on top of the ledge: its edge at y, the rest of it comes toward us."""
    R = random.Random(8); E = [(xx, y + 9 * math.sin(xx * .012) + 6 * math.sin(xx * .047 + 1)) for xx in range(-140, W + 161, 20)]; poly(c, E + [(W + 200, H + 300), (-200, H + 300)]); lgrad(c, 0, y, 0, H, ((0, fd(P['band'][0], (1, 1, 1), .10)), (.25, P['band'][1]), (1, P['band'][4]))); c.fill()
    c.save(); poly(c, E + [(W + 200, H + 300), (-200, H + 300)]); c.clip(); [line(c, [(R.uniform(-100, W), yy), (R.uniform(200, W), yy + R.uniform(-20, 30)), (R.uniform(500, W + 100), yy + R.uniform(-10, 60))], R.uniform(4, 9), rgb(P['sh']), .28) for yy in [y + 60 + 74 * i for i in range(14)]]; [(oval(c, a, b, q * 1.5, q), fillc(c, P['band'][4], .6), oval(c, a - q * .2, b - q * .3, q, q * .5), fillc(c, P['band'][5], .6)) for a, b, q in [(R.uniform(0, W), R.uniform(y + 90, H), R.uniform(7, 22)) for _ in range(22)]]; c.restore(); line(c, E, 13, rgb(P['ink'])); line(c, [(a, b + 13) for a, b in E], 8, (1, 1, .9), .45)
def table35(c, P, z=1.0):
    """A flat stone from above, as big as the picture."""
    R = random.Random(4); c.rectangle(-400, -400, W + 800, H + 800); lgrad(c, 0, 0, W, H, ((0, fd(P['band'][0], (1, 1, 1), .12)), (.6, P['band'][1]), (1, P['band'][2]))); c.fill()
    for i in range(20): x0, y0 = R.uniform(-200, W), R.uniform(-100, H + 100); Q = [(x0, y0)]; [Q.append((Q[-1][0] + R.uniform(50, 170), Q[-1][1] + R.uniform(-70, 70))) for _ in range(4)]; line(c, Q, R.uniform(4, 9), rgb(P['sh']), .26)
    for i in range(70): q = R.uniform(5, 18); a, b = R.uniform(-100, W + 100), R.uniform(-100, H + 100); oval(c, a, b, q * 1.3, q); fillc(c, P['band'][4 if i % 2 else 5], .45)
def room35(c, t, sun=1.0, wall=('BFE3EA', '8FC4D2')):
    """A room in the hospital, with a window to the east. The window is empty: win35 draws what one sees in it."""
    c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, wall[0]), (1, wall[1]))); c.fill(); c.rectangle(-300, 1180, W + 600, 34); fillc(c, 'FFFFFF', .55); c.rectangle(-300, 1214, W + 600, 1200); fillc(c, '6FA9BC', .55); c.rectangle(-300, 1560, W + 600, 900); fillc(c, 'D9D4DE'); line(c, [(-300, 1560), (W + 300, 1560)], 10, INK, .5)
def win35(c, t, x, y, w, h, k=1.0, z=.62):
    """The sun comes up over the same hills. k: how far."""
    c.save(); rr(c, x, y, w, h, 26); c.clip(); c.save(); c.translate(x + w / 2, y + h * .62); c.scale(z, z); c.translate(-540, -1000); land35(c, 'dawn'); c.restore(); sy = y + h * lerp(.72, .34, k); glow(c, x + w * .60, sy, h * 1.1, rgb('FFE9A8'), .95 * k); c.new_path(); c.arc(x + w * .60, sy, h * .085, 0, 7); fillc(c, 'FFF9E2'); c.save(); c.translate(x + w / 2, y + h * .62); c.scale(z, z); c.translate(-540, -1000); c.rectangle(-900, 1085, 3000, 2000); c.clip(); land35(c, 'dawn'); c.restore(); c.restore(); rr(c, x, y, w, h, 26); c.set_source_rgb(*INK); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(20); c.stroke(); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 24, INK); line(c, [(x + w / 2, y), (x + w / 2, y + h)], 10, PAPER)
def drip35(c, x, y, h, t, lit=1.0):
    """The stand with the drip."""
    line(c, [(x, y), (x, y - h)], 24, INK); line(c, [(x, y), (x, y - h)], 11, rgb('C9D0EE')); line(c, [(x - 70, y - h), (x + 70, y - h)], 24, INK); line(c, [(x - 70, y - h), (x + 70, y - h)], 11, rgb('C9D0EE')); rr(c, x + 14, y - h + 26, 104, 168, 26); fill_stroke(c, rgb('E6F6FB'), 11, INK); c.save(); rr(c, x + 14, y - h + 26, 104, 168, 26); c.clip(); c.rectangle(x, y - h + 74, 200, 200); fillc(c, 'F6D56A'); c.restore(); rr(c, x + 14, y - h + 26, 104, 168, 26); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()

def fore35(c, t, y, P, seed=1, s=120, a=.42):
    """Dark grass right in front of us. It hides where a bust ends."""
    q = dict(P); g = [fd(v, P['ink'], a) for v in P['ground']]; R = random.Random(seed); E = [(x, y + 16 * math.sin(x * .008 + seed) + 7 * math.sin(x * .031)) for x in range(-160, W + 181, 20)]; poly(c, E + [(W + 200, H + 300), (-200, H + 300)]); lgrad(c, 0, y, 0, y + 420, ((0, g[0]), (1, g[1]))); c.fill(); G = dict(P, grass=[fd(v, P['ink'], a * .55) for v in P['grass']]); tufts35(c, t, y + 34, G, -80, W + 80, 34, s, seed); tufts35(c, t, y + 130, G, -80, W + 80, 22, s * 1.2, seed + 5)
def record35(amp=0.0, t=0.0, lab='9:12', sub='911 RECORDING'):
    """What they kept of it."""
    def f(c):
        c.rectangle(-300, -560, 600, 1120); lgrad(c, 0, -560, 0, 560, ((0, '1C2A6E'), (1, '0C1238'))); c.fill(); c.new_path(); c.arc(-214, -330, 20, 0, 7); fillc(c, 'F0283C', .4 + .6 * (math.sin(t * 7) > 0)); text(c, sub, 26, -312, 58, rgb('9CC8FF')); text(c, lab, -44, -120, 196, PAPER); text(c, 'PM', 204, -120, 70, SUN)
        for i in range(13): a = (.10 + .90 * abs(math.sin(i * .9 + 1)) * amp) * 100; line(c, [(-216 + 36 * i, 70 - a), (-216 + 36 * i, 70 + a)], 17, rgb('6FE7D8'))
        c.new_path(); c.arc(0, 330, 92, 0, 7); fillc(c, 'F4F6FF'); [line(c, [(g * 26, 292), (g * 26, 368)], 26, INK) for g in (-1, 1)]
    return f
