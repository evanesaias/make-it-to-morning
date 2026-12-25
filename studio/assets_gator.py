"""Set pieces for Night 20: a canal in Florida at dusk, by night, late at night and at sunrise (houses with pool cages on the far bank, palms, a path), an alligator from the side, from the front (mouth shut or wide open), from above and as two red eyes in the water,
a red leash that can have any length and its two ends (the clip and the handle), Kevin (a small pig with a collar), the puppy that Kevin is not, a neon sign, a menu, the hotline sign, a fishing rod with a bell, a lawn chair, little flags with times on them, one flip-flop."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, ripples
from assets_ski import cross_, tick_, shake

LEASH, LEASH_D = 'FF2E4C', 'C4173A'
GA, GAD, GAL, GAB = '5E9A4C', '3C6E3E', '8DC460', 'F1E7AE'      # the skin, the shadow side, the light on it, the belly

# ---------------- the canal ----------------
P20 = {
 'dusk': dict(sky=('3A2A86', '9A3C92', 'F0628A', 'FFB27A'), w=('E8788E', '7A4A96', '2A3A78', '141F4C'), g=('3E8A78', '256260', '123A48'), path=('A79AC8', '6A6AA6'), far='5A2E6E', house='4A3478', star=.0, lit=1.0, palm='2A1A4E'),
 'night': dict(sky=('0A0A30', '27145C', '7A237A', 'EE4C92'), w=('B03C8C', '3A2C78', '123A60', '071630'), g=('2C7470', '17505A', '0A2A3E'), path=('7C7CBE', '45488A'), far='2A1650', house='2C2562', star=1.0, lit=1.0, palm='120E36'),
 'late': dict(sky=('050722', '120F46', '3A1B68', '96337E'), w=('6A2E78', '252462', '0C2C50', '050F26'), g=('215C66', '123F50', '081F33'), path=('5E62A4', '343874'), far='1D1244', house='201C52', star=1.0, lit=.35, palm='0C0A2A'),
 'dawn': dict(sky=('5B74D8', 'C980C4', 'FF9A86', 'FFE2A2'), w=('FFCB9C', 'F29AA6', '9A86C8', '4C62A8'), g=('8FD48C', '58B084', '2F7E78'), path=('FFE6D2', 'D9ACBC'), far='9A6AA0', house='F3C9C0', star=.0, lit=.0, palm='4E3A76'),
}
HZ20 = 700      # the far bank; the water runs down to WB20, then grass
WB20 = 960
_c20 = {}
def palm20(c, x, y, h, col, lean=0.0, seed=1, n=9, lw=None):
    """A palm as a shape against the sky. x, y: its foot."""
    R = random.Random(seed); tx, ty = x + lean * h, y - h; w = h * .035; c.new_path(); c.move_to(x - w, y); c.curve_to(x - w * .8, y - h * .4, tx - w * .9, y - h * .7, tx - w * .5, ty); c.line_to(tx + w * .5, ty); c.curve_to(tx + w * .5, y - h * .7, x + w * .9, y - h * .4, x + w, y); c.close_path(); fillc(c, col)
    for i in range(n):
        a = -math.pi * (.02 + .96 * i / (n - 1)) + R.uniform(-.08, .08); L_ = h * R.uniform(.34, .44); ex, ey = tx + math.cos(a) * L_, ty + math.sin(a) * L_ * .62 + h * .13; mx, my = tx + math.cos(a) * L_ * .55, ty + math.sin(a) * L_ * .78 - h * .02
        c.new_path(); c.move_to(tx, ty); c.curve_to(lerp(tx, mx, .5), lerp(ty, my, .7), mx, my, ex, ey); c.curve_to(mx + (ex - mx) * .1, my + h * .055, lerp(tx, mx, .6), lerp(ty, my, .5) + h * .06, tx, ty + h * .02); c.close_path(); fillc(c, col)
        for j in range(5): u = .35 + .13 * j; px, py = lerp(lerp(tx, mx, u), lerp(mx, ex, u), u), lerp(lerp(ty, my, u), lerp(my, ey, u), u); poly(c, [(px - w * .5, py), (px + w * .5, py), (px + math.cos(a) * h * .02, py + h * .085)]); fillc(c, col)
def fhouse20(c, x, y, w, h, P, seed):
    """Somebody else's back yard: a low house, lit windows, a screened pool."""
    R = random.Random(seed); wall = rgb(P['house']); roof = mix(wall, rgb(P['far']), .6); c.rectangle(x, y - h, w, h); fillc(c, wall); poly(c, [(x - w * .06, y - h), (x + w * .14, y - h * 1.55), (x + w * .86, y - h * 1.55), (x + w * 1.06, y - h)]); fillc(c, roof)
    for i in range(3):
        on = P['lit'] > R.random() * .8 + .12; wx = x + w * (.10 + .29 * i); c.rectangle(wx, y - h * .78, w * .20, h * .46); fillc(c, mix(rgb('FFC66E'), (1, 1, .9), .2 * R.random()) if on else mix(wall, rgb(P['sky'][0]), .5)); (glow(c, wx + w * .10, y - h * .55, w * .30, rgb('FFB45A'), .45) if on else None); c.rectangle(wx + w * .092, y - h * .78, w * .016, h * .46); fillc(c, wall)
    cx = x + w * 1.04; cw = w * .62; c.set_line_width(2.4); c.set_source_rgba(*mix(wall, (1, 1, 1), .35), .8); [(c.move_to(cx + cw * i / 5, y), c.line_to(cx + cw * i / 5, y - h * (1.05 if 0 < i < 5 else .9)), c.stroke()) for i in range(6)]; [(c.move_to(cx, y - h * v), c.line_to(cx + cw, y - h * v), c.stroke()) for v in (.45, .9)]; c.move_to(cx, y - h * .9); c.line_to(cx + cw * .2, y - h * 1.05); c.line_to(cx + cw * .8, y - h * 1.05); c.line_to(cx + cw, y - h * .9); c.stroke()
    if P['lit'] > .5: glow(c, cx + cw * .5, y - h * .1, cw * .6, rgb('4AE0E8'), .55)
def canal20(tod='night', w=1500, h=2300, seed=20):
    """Sky, far bank, water and near bank. Blit at (-210, -190): the far bank is then at HZ20."""
    if (tod, w) in _c20: return _c20[tod, w]
    P = P20[tod]; s, c = surface(w, h); R = random.Random(seed); hz = HZ20 + 190; wb = WB20 + 190; n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(0, hz - 330), R.uniform(1.2, 3.2), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.3, 1))) for _ in range(int(150 * P['star']))]
    for i in range(7): cy = R.uniform(260, hz - 160); cx = R.uniform(0, w); [soft(c, cx + 70 * j, cy + R.uniform(-10, 10), R.uniform(90, 170), R.uniform(14, 28), mix(rgb(P['sky'][-1]), (1, 1, 1), .25), .22) for j in range(-2, 3)]
    if tod == 'dawn': sx, sy = 760 + 210, hz - 172; c.save(); c.rectangle(0, 0, w, hz); c.clip(); rays(c, sx, sy, .4, .34, 18); sun_(c, sx, sy, 78, .4, 1); c.restore()
    for i in range(24 * w // 1500): x = i * w / (24 * w // 1500 - 1) + R.uniform(-20, 20); q = R.uniform(40, 86); oval(c, x, hz - q * .25, q * 1.1, q); fillc(c, mix(rgb(P['far']), rgb(P['sky'][-1]), R.uniform(.02, .22)))
    for i in range(6 * w // 1500): palm20(c, 60 + i * 262 + R.uniform(-60, 60), hz + 4, R.uniform(210, 370), mix(rgb(P['palm']), rgb(P['far']), .5), R.uniform(-.16, .16), i + 3)
    for i, (x, q) in enumerate([(x + 1500 * j, q) for j in range(w // 1500) for x, q in ((40, 220), (470, 250), (930, 230), (1330, 220))]): fhouse20(c, x, hz + 2, q, q * .40, P, i + 5)
    c.rectangle(0, hz, w, 13); fillc(c, mix(rgb(P['far']), (0, 0, .05), .4))
    c.rectangle(0, hz + 12, w, wb - hz + 40); lgrad(c, 0, hz + 12, 0, wb + 30, ((0, P['w'][0], 1), (.25, P['w'][1], 1), (.65, P['w'][2], 1), (1, P['w'][3], 1))); c.fill()
    for i in range(30):      # lights that run down the water
        x = R.uniform(0, w); col = rgb(('FFC66E', '4AE0E8', 'FF6FB0', 'FFE9B0')[i % 4]) if tod != 'dawn' else (1, .97, .85); L_ = R.uniform(40, 200); [soft(c, x + R.uniform(-9, 9), hz + 24 + L_ * j / 7, R.uniform(10, 32), 4, col, .55 * (1 - j / 8) * (P['lit'] * .8 + .2)) for j in range(8)]
    for i in range(46): v = R.random(); y = hz + 26 + (wb - hz - 40) * v; x = R.uniform(0, w); q = 20 + 70 * v; line(c, [(x - q, y), (x + q, y)], 2 + 3 * v, mix(rgb(P['w'][0]), (1, 1, 1), .3), .10 + .14 * R.random())
    # the near bank: a rounded edge, grass, a path
    c.new_path(); c.move_to(-10, h + 10); [c.line_to(x, wb + 9 * math.sin(x / 140) + 5 * math.sin(x / 47)) for x in range(-10, w + 21, 14)]; c.line_to(w + 20, h + 10); c.close_path(); lgrad(c, 0, wb, 0, h, ((0, P['g'][0], 1), (.35, P['g'][1], 1), (1, P['g'][2], 1))); c.fill()
    c.new_path(); [c.line_to(x, wb + 5 + 9 * math.sin(x / 140) + 5 * math.sin(x / 47)) for x in range(-10, w + 21, 14)]; c.set_source_rgba(*mix(rgb(P['g'][0]), (1, 1, 1), .35), .8); c.set_line_width(7); c.stroke()
    c.new_path(); c.move_to(-20, wb + 560); c.curve_to(400, wb + 470, 900, wb + 500, w + 20, wb + 420); c.line_to(w + 20, wb + 640); c.curve_to(900, wb + 730, 400, wb + 730, -20, wb + 850); c.close_path(); lgrad(c, 0, wb + 430, 0, wb + 830, ((0, P['path'][0], 1), (1, P['path'][1], 1))); c.fill()
    for i in range(190 * w // 1500):
        v = R.random() ** 1.2; y = wb + 26 + (h - wb) * v; x = R.uniform(0, w); q = 9 + 24 * v
        if 470 - 60 * x / w - 30 < y - wb < 860 - 190 * x / w: continue
        line(c, [(x - q * .4, y - q), (x, y), (x + q * .35, y - q * 1.1)], 2.4 + 3.4 * v, mix(rgb(P['g'][0]), (1, 1, .85), .14), .6)
    _c20[tod, w] = s; return s
def bg20(c, tod='night', t=0.0, tod2=None, k=0.0, dx=-210, dy=-190, sun=None):
    c.set_source_surface(canal20(tod), dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if tod2 and k > .002: c.set_source_surface(canal20(tod2), dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(k)
    if sun: x, y, r, a = sun; c.save(); c.rectangle(-400, -400, W + 800, HZ20 + 400 + dy + 190); c.clip(); rays(c, x, y, t * .5, .30 * a, 18); sun_(c, x, y, r, t, a); c.restore()
def bush20(c, x, y, s, t=0.0, lit=1.0, seed=2, rustle=0.0, eyes=0.0, blink=0.0, look=(0, 0), flowers=True):
    """Sea grape with pink flowers. eyes: somebody small is in there."""
    R = random.Random(seed); ink = mink(lit); sh = rustle * s * .03 * math.sin(t * 40); c.save(); c.translate(x + sh, y); c.scale(s, s)
    B = [(R.uniform(-.62, .62), -R.uniform(.08, .70), R.uniform(.20, .30)) for _ in range(13)]
    for w, f in ((.05, lambda i: ink), (0, lambda i: mt(mix(rgb('2F8F6E'), rgb('1C5F5A'), (i * .37) % 1), lit))):
        for i, (bx, by, q) in enumerate(B): bx *= 1 - .35 * -by; c.new_path(); c.arc(bx, by, q + w, 0, 2 * math.pi); fillc(c, f(i))
    rr(c, -.66, -.30, 1.32, .33, .15); fillc(c, mt('1C5F5A', lit))
    for i in range(26): bx, by = R.uniform(-.62, .62), -R.uniform(.06, .78); bx *= 1 + .3 * by; a = R.uniform(-.9, .9); oval(c, bx, by, .085, .060, a); fillc(c, mt(('4DB884', '3BA078', '6FCF8E')[i % 3], lit), .9)
    if eyes > .02:
        oval(c, .10, -.33, .23, .16); fillc(c, (.02, .05, .08), .85)
        for k in (-1, 1): oval(c, .10 + k * .075, -.34, .050, .060 * (1 - blink) + .006); fillc(c, (1, 1, .95), eyes); (oval(c, .10 + k * .075 + .016 * look[0], -.335 + .016 * look[1], .024, .030), fillc(c, ink)) if blink < .5 else None
        oval(c, .10 + .01 * look[0], -.245, .052, .036); fillc(c, mt('F58CA6', lit)); [(oval(c, .10 + k * .018, -.245, .008, .014), fillc(c, '8E2F4C')) for k in (-1, 1)]
    if flowers: [(c.save(), c.translate(fx, fy), [(oval(c, .045 * math.cos(a), .045 * math.sin(a), .036, .036), fillc(c, mt('FF5FA2', lit))) for a in (0, 1.257, 2.513, 3.77, 5.027)], c.new_path(), c.arc(0, 0, .022, 0, 2 * math.pi), fillc(c, mt(SUN_L, lit)), c.restore()) for fx, fy in ((-.42, -.36), (.44, -.52), (-.10, -.72), (.50, -.14))]
    c.restore()

# ---------------- the leash ----------------
def smooth20(P, n=10):
    """Points on a soft curve through P."""
    if len(P) < 3: return list(P)
    Q = [P[0]] + list(P) + [P[-1]]; out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1:i + 3]
        for j in range(n): u = j / n; out.append(tuple(.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u * u + (3 * b - a - 3 * d + e) * u ** 3) for a, b, d, e in zip(p0, p1, p2, p3)))
    return out + [P[-1]]
def along20(P, L_):
    """The first L_ pixels of a line of points, and the direction in which it ends."""
    out = [P[0]]; left = L_; a = 0
    for p, q in zip(P, P[1:]):
        d = math.hypot(q[0] - p[0], q[1] - p[1]); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d > 0 else a
        if d >= left: u = left / max(d, 1e-6); return out + [(lerp(p[0], q[0], u), lerp(p[1], q[1], u))], a
        out.append(q); left -= d
    return out, a
def strap20(c, P, w=30, lit=1.0, col=LEASH, soft_=True):
    """The leash along these points, w wide."""
    P = smooth20(P) if soft_ else P; line(c, P, w * 1.62, mink(lit)); line(c, P, w, mt(col, lit)); c.save(); c.set_dash([w * .55, w * .50]); line(c, P, w * .13, mt('FFD3D8', lit), .9); c.restore()
def clip20(c, x, y, s, rot=0.0, lit=1.0, gleam=0.0, open_=0.0):
    """The metal snap at the pet's end. x, y: where the strap ends; s: its length; it points along rot (0 = down)."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect_(c, -.17, -.06, .34, .17, .05, q('A9B4D8'), .055, ink); rrect_(c, -.085, .08, .17, .15, .04, q('8792BC'), .05, ink)
    for w, col in ((.235, ink), (.130, q('DCE3F7'))): c.new_path(); c.move_to(-.15, .28); c.line_to(-.15, .62); c.curve_to(-.15, .98, .27, .98, .27, .66); c.line_to(.27, .56); c.set_line_width(w); c.set_source_rgb(*col); c.stroke(); line(c, [(-.15, .28), (.13, .28)], w, col)
    line(c, [(.17 - .10 * open_, .30), (.25 - .16 * open_, .52)], .17, ink); line(c, [(.17 - .10 * open_, .30), (.25 - .16 * open_, .52)], .075, q('F6F8FF')); c.new_path(); c.arc(.31, .37, .055, 0, 2 * math.pi); fill_stroke(c, q('C2CBEA'), .045, ink); line(c, [(-.175, .34), (-.175, .60)], .035, (1, 1, 1), .9)
    if gleam > .02: g = gleam; c.save(); c.translate(-.08, .30); [(c.save(), c.rotate(a), poly(c, [(0, -.05 * g), (.42 * g, 0), (0, .05 * g)]), fillc(c, (1, 1, 1), min(1, g)), c.restore()) for a in (0, 1.571, 3.142, 4.712)]; glow(c, 0, 0, .5 * g, (1, 1, 1), .8); c.restore()
    c.restore()
def handle20(c, x, y, s, rot=0.0, lit=1.0, a=1.0):
    """The loop at the other end, for a hand. x, y: where the strap meets it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); P = [(0, 0), (-.30, .28), (-.34, .70), (0, .98), (.34, .70), (.30, .28), (0, 0)]; P = smooth20(P); line(c, P, .30, mink(lit)); line(c, P, .185, mt(LEASH, lit)); c.save(); c.set_dash([.10, .09]); line(c, P, .025, mt('FFD3D8', lit), .9); c.restore(); rrect_(c, -.13, -.12, .26, .24, .05, mt(LEASH_D, lit), .055, mink(lit)); c.restore()

# ---------------- the alligator ----------------
def geye20(c, x, y, r, look=(0, 0), lid=.42, slit=.30, lit=1.0, red=0.0, side=1, blink=0.0, tilt=0.0):
    """One eye on its bump: yellow, with a slit, and a lid that is never quite awake. lid: 0 wide open, 1 shut."""
    ink = mink(lit); l = 1.0 if blink > .5 else lid; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.new_path(); c.arc(0, 0, 1.0, 0, 2 * math.pi); fill_stroke(c, mt(GA, lit), .20, ink); c.save(); c.new_path(); c.arc(0, .10, .70, 0, 2 * math.pi); c.clip_preserve(); fillc(c, mix(mt('F6D84A', max(lit, .55)), rgb('FF3B30'), red)); soft(c, 0, .55, .7, .4, rgb('FF9A2E'), .6)
    px, py = look[0] * .30, .10 + look[1] * .26; oval(c, px, py, lerp(.10, .46, slit), .56); fillc(c, ink); c.new_path(); c.arc(px + .20, py - .24, .12, 0, 2 * math.pi); fillc(c, (1, 1, 1), .95)
    c.rectangle(-1, -1.1, 2, .42 + 1.42 * l); fillc(c, mt(GA, lit)); c.restore(); c.new_path(); c.arc(0, .10, .70, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.15); c.stroke(); yy = -.68 + 1.42 * l; hw = math.sqrt(max(0, .49 - (yy - .10) ** 2)); line(c, [(-hw - .05, yy), (hw + .05, yy)], .17, ink); c.restore()
def tooth20(c, x, y, w, h, lit=1.0, up=False, lw=.03):
    k = -1 if up else 1; path(c, ('M', x - w / 2, y), ('C', x - w * .4, y + k * h * .6, x - w * .1, y + k * h, x, y + k * h), ('C', x + w * .1, y + k * h, x + w * .4, y + k * h * .6, x + w / 2, y), 'Z'); fill_stroke(c, mt('FFFBEA', lit), lw, mink(lit))
def gface20(c, x, y, r, t=0.0, look=(0, 0), lid=.42, mouth=0.0, lit=1.0, tilt=0.0, slit=.30, red=0.0, blink=0.0, smile=.5, throat=None, tongue=1.0, jawdrop=.95, sweat=0.0, puff_=0.0, brow=0.0, leash=None, neck=True):
    """Face to face. mouth: 0 shut, 1 as wide as it gets. throat(c): drawn in the dark of the open mouth, in units of the head (0, 0 is between the nostrils and the lip). Returns where the lip is, for a leash."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .075; m = clamp(mouth, 0, 1.2); up_, dn = -.26 * m, jawdrop * m
    def enter(): c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def _lip(): ly = (.38 + up_) * r; return x - math.sin(tilt) * ly, y + math.cos(tilt) * ly
    enter()
    # neck and cheeks
    if neck: path(c, ('M', -1.02, .10), ('C', -1.42, .46, -1.44, 1.10, -1.24, 1.60), ('L', 1.24, 1.60), ('C', 1.44, 1.10, 1.42, .46, 1.02, .10), 'Z'); fill_stroke(c, q(GAD), lw, ink)
    # lower jaw
    path(c, ('M', -.98, .32 + dn * .16), ('C', -1.06, .60 + dn * .8, -.74, .86 + dn, 0, .88 + dn), ('C', .74, .86 + dn, 1.06, .60 + dn * .8, .98, .32 + dn * .16), 'Z'); fill_stroke(c, q(GAB), lw, ink)
    if m > .03:
        def gape(): path(c, ('M', -.93, .34 + up_), ('C', -.98, .50 + dn * .74, -.66, .70 + dn, 0, .72 + dn), ('C', .66, .70 + dn, .98, .50 + dn * .74, .93, .34 + up_), ('C', .5, .26 + up_, -.5, .26 + up_, -.93, .34 + up_), 'Z')
        gape(); fill_stroke(c, q('E8637A'), lw * .9, ink); c.save(); gape(); c.clip(); soft(c, 0, .34 + dn * .30, .62, .30 + dn * .36, rgb('4A0E26'), 1.0); path(c, ('M', -.46, .34 + dn * .34), ('C', -.44, .20 + dn * .02, -.16, .16 + dn * .02, 0, .26 + dn * .12), ('C', .16, .16 + dn * .02, .44, .20 + dn * .02, .46, .34 + dn * .34), ('C', .44, .48 + dn * .62, -.44, .48 + dn * .62, -.46, .34 + dn * .34), 'Z'); fillc(c, '1C0512'); oval(c, 0, .82 + dn * .92, .54, .18 + dn * .14); fillc(c, q('F58CA0'), tongue); line(c, [(0, .70 + dn * .72), (0, .92 + dn)], .035, q('C9526E'), tongue)
        if throat: throat(c)
        c.restore()
        for i, tx in enumerate((-.66, -.42, -.18, .18, .42, .66)): ty = .72 + dn - .42 * abs(tx) ** 2.0 * (1 + .55 * dn); tooth20(c, tx, ty, .13, .17 + .05 * (i % 2), lit, True, .045)
    if leash: c.restore(); leash(c, _lip()); enter()
    # the top of the head comes over it
    path(c, ('M', -.98, .36 + up_), ('C', -1.16, .16 + up_, -1.10, -.18 + up_, -.86, -.42 + up_), ('C', -.70, -.62 + up_, -.40, -.52 + up_, 0, -.52 + up_), ('C', .40, -.52 + up_, .70, -.62 + up_, .86, -.42 + up_), ('C', 1.10, -.18 + up_, 1.16, .16 + up_, .98, .36 + up_),
         ('C', .74, .47 + up_ + .04 * smile, .52, .33 + up_, .30, .41 + up_), ('C', .14, .45 + up_, -.14, .45 + up_, -.30, .41 + up_), ('C', -.52, .33 + up_, -.74, .47 + up_ + .04 * smile, -.98, .36 + up_), 'Z'); fill_stroke(c, q(GA), lw, ink)
    c.save(); path(c, ('M', -.98, .36 + up_), ('C', -1.16, .16 + up_, -1.10, -.18 + up_, -.86, -.42 + up_), ('C', -.70, -.62 + up_, .70, -.62 + up_, .86, -.42 + up_), ('C', 1.10, -.18 + up_, 1.16, .16 + up_, .98, .36 + up_), 'Z'); c.clip(); soft(c, 0, -.16 + up_, .62, .36, rgb(GAL), .55 * lit); [(oval(c, bx, by + up_, br, br * .7), fillc(c, q(GAD), .45)) for bx, by, br in ((-.74, -.10, .07), (-.62, .10, .05), (.72, -.14, .06), (.80, .08, .07), (-.40, -.30, .05), (.36, -.32, .06), (-.86, .20, .04), (.60, .16, .04))]; c.restore()
    # a snout with two nostrils
    path(c, ('M', -.46, .10 + up_), ('C', -.50, -.16 + up_, -.26, -.27 + up_, 0, -.25 + up_), ('C', .26, -.27 + up_, .50, -.16 + up_, .46, .10 + up_)); c.set_source_rgba(*ink, .55); c.set_line_width(lw * .7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for k in (-1, 1): oval(c, k * .20, -.06 + up_ - .015 * puff_, .085 + .02 * puff_, .055 + .02 * puff_, k * .35); fillc(c, ink)
    for i, tx in enumerate((-.84, -.64, -.43, -.23, .23, .43, .64, .84)): ty = .385 + up_ + (.03 if abs(tx) > .5 else -.005); tooth20(c, tx, ty, .115, .15 + .055 * (i % 2 == (i < 4)), lit, False, .045)
    for k in (-1, 1): geye20(c, k * .47, -.60 + up_, .275, look, lid, slit, lit, red, k, blink); (line(c, [(k * .72, -.90 + up_ - .02), (k * .26, -.80 + up_ + .10 * brow)], .10, ink) if brow > .02 else None)
    if sweat > .02: oval(c, .96, -.52 + .12 * ((t * .9) % 1), .055, .08); fill_stroke(c, rgb('9FE4FF'), .03, ink)
    c.restore(); return _lip()
def _snout20(c, shut=True):
    """The upper outline of the head from the side, looking left, in units of r: eye at (0, -.42). shut=False: open at the neck, for the line."""
    path(c, *[p for p in _SN20 if shut or p != 'Z'])
_SN20 = ( ('M', 1.35, -.40), ('C', 1.0, -.46, .62, -.50, .42, -.52), ('C', .36, -.80, .20, -.92, 0, -.92), ('C', -.22, -.92, -.36, -.80, -.44, -.54), ('C', -.80, -.40, -1.10, -.20, -1.45, -.18), ('C', -1.55, -.34, -1.86, -.36, -1.96, -.16), ('C', -2.06, .02, -2.02, .22, -1.88, .27),
         ('C', -1.72, .33, -1.58, .20, -1.40, .24), ('C', -1.18, .30, -1.04, .40, -.82, .34), ('C', -.56, .26, -.40, .30, -.16, .42), ('C', .10, .54, .34, .50, .58, .34), ('C', .82, .30, 1.1, .40, 1.35, .40), 'Z')
def ghead20(c, x, y, r, t=0.0, look=(0, 0), lid=.40, mouth=0.0, lit=1.0, tilt=0.0, slit=.30, red=0.0, blink=0.0, throat=None, face=-1, neck=True, brow=0.0, teeth=1.0, leash=None):
    """The head from the side. x, y: just under the eye. mouth: how far the lower jaw hangs down (0 to 1). face -1 looks left. Returns the point at the front of the lip where a leash hangs out. leash(c, lip): draws it, so that the lip lies over its end."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .070; jaw = -.62 * mouth
    def enter(): c.save(); c.translate(x, y); c.scale(-face, 1); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def _lip(): px, py = -1.44 * r, .24 * r; ca, sa = math.cos(tilt), math.sin(tilt); px, py = px * ca - py * sa, px * sa + py * ca; return x + px * -face, y + py
    enter()
    if neck: path(c, ('M', .62, -.50), ('C', 1.2, -.62, 1.7, -.56, 2.3, -.60), ('L', 2.3, 1.05), ('C', 1.6, 1.05, .9, 1.0, .30, .70), 'Z'); fill_stroke(c, q(GA), lw, ink); c.save(); path(c, ('M', .62, .62), ('C', 1.1, .72, 1.7, .74, 2.3, .74), ('L', 2.3, 1.2), ('L', .3, 1.1), 'Z'); c.clip(); path(c, ('M', .62, -.50), ('C', 1.2, -.62, 1.7, -.56, 2.3, -.60), ('L', 2.3, 1.01), ('C', 1.6, 1.01, .9, .96, .30, .66), 'Z'); fillc(c, q(GAB)); c.restore(); [(path(c, ('M', .86 + .38 * i, -.56), ('L', 1.02 + .38 * i, -.80), ('L', 1.20 + .38 * i, -.57), 'Z'), fill_stroke(c, q(GAD), lw * .9, ink)) for i in range(4)]
    # the lower jaw turns at the corner of the mouth
    c.save(); c.translate(.60, .36); c.rotate(jaw); c.translate(-.60, -.36)
    if mouth > .03: path(c, ('M', .60, .30), ('C', .1, .30, -1.2, .10, -1.70, .22), ('L', -1.62, .40), ('L', .60, .60), 'Z'); fill_stroke(c, q('E8637A'), lw * .8, ink); [tooth20(c, tx, .27 + .02 * math.sin(tx * 5), .13, .17, lit, True, .04) for tx in (-1.55, -1.28, -1.0, -.72, -.44, -.16)]
    path(c, ('M', .70, .34), ('C', .40, .50, .10, .54, -.16, .44), ('C', -.40, .32, -.56, .28, -.82, .36), ('C', -1.04, .42, -1.18, .32, -1.40, .26), ('C', -1.58, .22, -1.66, .28, -1.78, .30), ('C', -1.80, .46, -1.62, .56, -1.40, .58), ('C', -.80, .64, -.20, .74, .34, .86), ('C', .62, .84, .80, .60, .70, .34), 'Z'); fill_stroke(c, q(GAB), lw, ink); c.restore()
    if mouth > .03: path(c, ('M', .62, .34), ('C', .3, .20, -.5, .20, -1.80, .20), ('L', -1.4, .34), ('L', .5, .52), 'Z'); fillc(c, q('8E2F4C'))
    if throat: throat(c)
    if leash: c.restore(); leash(c, _lip()); enter()
    _snout20(c); fillc(c, q(GA)); _snout20(c, neck); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.save(); _snout20(c); c.clip(); soft(c, -.72, -.30, .95, .24, rgb(GAL), .75 * lit); [(oval(c, bx, by, br, br * .75), fillc(c, q(GAD), .42)) for bx, by, br in ((-.62, .02, .09), (-1.02, .10, .07), (-.30, .10, .07), (.30, .02, .10), (.62, -.16, .11), (-1.36, .02, .06), (.95, .10, .10), (.05, .24, .06), (1.15, -.22, .08))]; c.restore()
    for i, tx in enumerate((-1.80, -1.56, -1.30, -1.05, -.80, -.55, -.28, -.02, .24)): ty = (.27, .235, .27, .33, .335, .29, .37, .46, .485)[i]; tooth20(c, tx, ty, .135, (.24, .15, .17, .26, .16, .15, .20, .22, .13)[i] * teeth, lit, False, .042)
    oval(c, -1.78, -.20, .10, .055, -.35); fillc(c, ink); geye20(c, .0, -.52, .36, (look[0] * -face * -1 if face > 0 else look[0], look[1]), lid, slit, lit, red, 1, blink); (line(c, [(-.36, -.84 + .16 * brow), (.30, -.96)], .11, ink) if brow > .02 else None)
    c.new_path(); c.arc(.60, .36, .13, -1.2, 1.4); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); c.restore()
    return _lip()
def gator20(c, x, y, s, t=0.0, lit=1.0, face=-1, fat=1.0, up=0.0, ph=0.0, tail=0.0, look=(0, 0), lid=.42, mouth=0.0, tilt=0.0, blink=0.0, red=0.0, slit=.30, shadow=True, breathe=1.0, inside=None, throat=None, brow=0.0, bump=0.0, leash=None):
    """All of it from the side, lying or walking (up: 0 to 1, ph: the step). x, y: the ground under its middle; s: nose to tail. fat: how much it has had. inside(c): drawn in the belly, in units of s, 0, 0 is the middle of the belly. Returns the leash point."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .0135; br = breathe * .008 * math.sin(t * 1.9); h = .050 * up; c.save(); c.translate(x, y); (soft(c, 0, 0, s * .52, s * .050, (0, 0, .04), .5) if shadow else None); c.scale(-face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def leg(hx, hy, p, far, k):
        a = ph + p; fx = hx + (.045 * math.cos(a) if up > .1 else .05 * k); fy = -.012 - (.030 * max(0, math.sin(a)) if up > .1 else 0); col = q(GAD if far else GA); kn = (hx + (.040 if up < .1 else .020) * k, (hy - h) * (.42 if up < .1 else .55)); P_ = smooth20([(hx, hy - h), kn, (fx, fy)], 8); line(c, P_, .074, ink); line(c, P_, .050, col); rrect_(c, fx - .062, fy - .020, .085, .034, .015, col, lw, ink); [line(c, [(fx - .058 + .022 * i, fy + .010), (fx - .066 + .022 * i, fy + .016)], .011, q('FFFBEA')) for i in range(3)]
    leg(-.075, -.085, math.pi, True, 1); leg(.215, -.080, 0, True, -1)
    sw = .020 * math.sin(t * 2.2 + 1) + tail; b = .040 * fat
    def body():
        path(c, ('M', -.200, -.150 - h), ('C', -.120, -.205 - h - br, -.010, -.225 - h - b - br, .080, -.215 - h - b - br), ('C', .200, -.200 - h - b * .5, .260, -.150 - h, .340, -.105 - h * .6), ('C', .420, -.066, .480, -.055, .560, -.075 - sw), ('C', .600, -.086 - sw, .630, -.112 - sw * 1.4, .655, -.150 - sw * 1.6), ('C', .668, -.090 - sw, .640, -.030 - sw * .5, .560, -.012), ('C', .460, .004, .360, -.008, .280, -.012 - h), ('C', .200, .012 - h * .8 + b * .1, .020, .016 - h * .8 + b * .1, -.090, -.010 - h), ('C', -.150, -.022 - h, -.190, -.050 - h, -.205, -.080 - h), 'Z')
    for i in range(15):      # the ridge
        u = i / 14; bx = lerp(-.165, .585, u); by = (-.170 - h - b * math.sin(math.pi * clamp(u * 1.7)) - .045 * math.sin(math.pi * clamp(u * 1.5)) if u < .5 else lerp(-.190 - h - b * .3, -.078 - sw, ease((u - .42) / .58))); by = min(by, -.075); w = .024 - .008 * u; poly(c, [(bx - w, by + .034), (bx + w * .5, by - .020), (bx + w * 1.1, by + .034)]); fill_stroke(c, q(GAD), lw * .8, ink)
    body(); fill_stroke(c, q(GA), lw * 1.15, ink); c.save(); body(); c.clip(); soft(c, .05, -.175 - h - b, .26, .055, rgb(GAL), .65 * lit)
    path(c, ('M', -.22, -.060 - h), ('C', -.10, -.050 - h, .02, -.066 - h - b * .4, .10, -.066 - h - b * .4), ('C', .20, -.060 - h, .30, -.050 - h, .42, -.032), ('C', .50, -.024, .56, -.018, .64, -.012), ('L', .64, .06), ('L', -.22, .06), 'Z'); fillc(c, q(GAB)); [line(c, [(-.13 + .058 * i, -.066 - h - b * .3), (-.125 + .058 * i, .02)], .0060, ink, .30) for i in range(9)]; [(oval(c, bx, by - h, .017, .012), fillc(c, q(GAD), .42)) for bx, by in ((-.10, -.125), (-.02, -.150), (.05, -.120), (.13, -.155), (.21, -.120), (.30, -.085), (.40, -.052), (-.06, -.100), (.17, -.105), (.48, -.045))]
    if bump > .01: soft(c, .045, -.060 - h, .075, .045, (1, 1, 1), .35 * bump)
    c.restore()
    if inside: c.save(); c.translate(.050, -.105 - h - b * .4); inside(c); c.restore()
    leg(-.110, -.075, 0, False, 1); leg(.255, -.075, math.pi, False, -1); c.restore()
    r = s * .098; hx, hy = x + face * s * .270, y - s * (.118 + h) + s * br; return ghead20(c, hx, hy, r, t, look, lid, mouth, lit, tilt, slit, red, blink, throat, face, False, brow, 1.0, leash)
def gtop20(c, x, y, s, rot=0.0, t=0.0, lit=1.0, wag=1.0, mouth=0.0, tongue=0.0):
    """From straight above, nose up. x, y: its middle; s: length."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .018; a = wag * math.sin(t * 9); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        for hy, p in ((-.12, 0), (.11, math.pi)): d = .035 * math.sin(t * 9 + p + (k > 0) * math.pi) * wag; line(c, [(k * .07, hy), (k * .155, hy - .02 + d), (k * .175, hy - .07 + d)], .066, ink); line(c, [(k * .07, hy), (k * .155, hy - .02 + d), (k * .175, hy - .07 + d)], .040, q(GAD))
    P = [(.0, .10), (.030 * a, .24), (-.050 * a, .38), (.075 * a, .52)]; Q = smooth20(P, 8); L_, R_ = [], []
    for i, (px, py) in enumerate(Q): w = .085 * (1 - i / (len(Q) - 1)) ** .8 + .004; L_.append((px - w, py)); R_.append((px + w, py))
    poly(c, L_ + R_[::-1]); fill_stroke(c, q(GA), lw, ink); path(c, ('M', 0, -.24), ('C', .10, -.22, .135, -.10, .130, .0), ('C', .125, .12, .08, .17, 0, .17), ('C', -.08, .17, -.125, .12, -.130, .0), ('C', -.135, -.10, -.10, -.22, 0, -.24), 'Z'); fill_stroke(c, q(GA), lw, ink)
    path(c, ('M', -.080, -.20), ('C', -.100, -.28, -.066, -.33, -.056, -.38), ('C', -.060, -.44, -.056, -.50, 0, -.50), ('C', .056, -.50, .060, -.44, .056, -.38), ('C', .066, -.33, .100, -.28, .080, -.20), ('C', .05, -.17, -.05, -.17, -.080, -.20), 'Z'); fill_stroke(c, q(GAL), lw, ink)
    for k in (-1, 1): c.new_path(); c.arc(k * .046, -.285, .024, 0, 2 * math.pi); fill_stroke(c, q('F6D84A'), .012, ink); oval(c, k * .046, -.289, .007, .015); fillc(c, ink); c.new_path(); c.arc(k * .018, -.472, .008, 0, 2 * math.pi); fillc(c, ink)
    for i in range(9):
        for k in (-1, 0, 1): v = i / 8; bx = k * .052 * (1 - .55 * v) + (0 if v < .5 else lerp(0, .02 * a, v)); by = -.14 + .46 * v; oval(c, bx, by, .017 * (1 - .4 * v), .012); fillc(c, q(GAD), .85)
    c.restore()
def geyes20(c, x, y, s, t=0.0, lid=0.0, a=1.0, look=0.0, up=1.0, red=1.0, lit=.6):
    """Two red eyes just above the water, with what they throw onto it. up: how far they have come out."""
    if a < .02 or up < .02: return
    c.save(); c.rectangle(x - s * 3, y - s * 3, s * 6, s * 3 + 1); c.clip(); yy = y + s * .75 * (1 - up)
    path(c, ('M', x - s * 1.25, yy + s * .1), ('C', x - s * 1.2, yy - s * .62, x - s * .35, yy - s * .72, x - s * .22, yy - s * .16), ('L', x + s * .22, yy - s * .16), ('C', x + s * .35, yy - s * .72, x + s * 1.2, yy - s * .62, x + s * 1.25, yy + s * .1), 'Z'); fill_stroke(c, mix((.03, .05, .12), rgb(GAD), .30), s * .10, mink(.6))
    for k in (-1, 1): ex, ey = x + k * s * .68, yy - s * .27; glow(c, ex, ey, s * .85, rgb('FF3B30'), .85 * red * a); oval(c, ex, ey, s * .20, s * .20 * (1 - lid) + s * .015); fillc(c, mix(rgb('FF5A3C'), (1, .9, .7), .35), a); oval(c, ex + look * s * .07, ey, s * .045, s * .17 * (1 - lid)); fillc(c, '3A0410')
    c.restore()
    for k in (-1, 1): [soft(c, x + k * s * .68 + s * .05 * math.sin(t * 3 + j), y + s * (.20 + .26 * j), s * .24, s * .05, rgb('FF3B30'), .50 * red * a * up * (1 - j / 5)) for j in range(5)]
    ripples(c, x, y + s * .04, t, s * 2.1, 2, .16, .5 * up * a, 2.4, rgb('FFB0C8'))

def gfront20(c, x, y, r, t=0.0, lit=1.0, **k):
    """It lies in the grass and looks at us, chin on the ground. x, y: the ground under the chin; r as in gface20."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .075; br = r * .03 * math.sin(t * 1.9); soft(c, x, y + r * .02, r * 1.9, r * .22, (0, 0, .04), .55)
    path(c, ('M', x - r * 1.25, y + r * .02), ('C', x - r * 1.46, y - r * .9, x - r * 1.05, y - r * 1.62 - br, x, y - r * 1.70 - br), ('C', x + r * 1.05, y - r * 1.62 - br, x + r * 1.46, y - r * .9, x + r * 1.25, y + r * .02), 'Z'); fill_stroke(c, q(GAD), lw, ink)
    for i, (dx, h) in enumerate(((-.62, .20), (-.32, .26), (0, .30), (.32, .26), (.62, .20))): yy = y - r * (1.70 - .30 * abs(dx) ** 1.6 * 2) - br; poly(c, [(x + (dx - .13) * r, yy + r * .10), (x + dx * r, yy - h * r), (x + (dx + .13) * r, yy + r * .10)]); fill_stroke(c, q(GAD), lw * .8, ink)
    for s_ in (-1, 1):
        a, b, d = (x + s_ * r * 1.18, y - r * .62), (x + s_ * r * 1.66, y - r * .34), (x + s_ * r * 1.44, y - r * .04); line(c, [a, b, d], r * .50, ink); line(c, [a, b, d], r * .35, q(GA)); rrect_(c, d[0] - r * .34, d[1] - r * .14, r * .68, r * .26, r * .12, q(GA), lw * .9, ink); [(path(c, ('M', d[0] + (j - 1.5) * r * .165 - r * .05, d[1] + r * .05), ('L', d[0] + (j - 1.5) * r * .165, d[1] + r * .20), ('L', d[0] + (j - 1.5) * r * .165 + r * .05, d[1] + r * .05), 'Z'), fill_stroke(c, q('FFFBEA'), lw * .5, ink)) for j in range(4)]
    return gface20(c, x, y - r * .90 + br * .4, r, t, lit=lit, neck=False, **k)

# ---------------- Kevin, and who he is not ----------------
PIGC, PIGD, PIGL = 'FFB3C4', 'F2879F', 'FFD3DC'
def collar20(c, x, y, w, s, lit=1.0, name='KEVIN', sw=0.0, ring=True):
    """Blue, with a ring that something used to be hooked on to, and a tag."""
    ink = mink(lit); line(c, [(x - w / 2, y - s * .03), (x, y + s * .05), (x + w / 2, y - s * .03)], s * .30, ink); line(c, [(x - w / 2, y - s * .03), (x, y + s * .05), (x + w / 2, y - s * .03)], s * .185, mt('3E7BF0', lit)); [(c.new_path(), c.arc(x + d * w, y + s * (.05 - .20 * abs(d)), s * .035, 0, 2 * math.pi), fillc(c, mt('FFE08A', lit))) for d in (-.36, -.18, .18, .36)]
    if ring: c.new_path(); c.arc(x, y + s * .27, s * .125, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(s * .13); c.stroke(); c.new_path(); c.arc(x, y + s * .27, s * .125, 0, 2 * math.pi); c.set_source_rgb(*mt('DCE3F7', lit)); c.set_line_width(s * .065); c.stroke()
    if name: c.save(); c.translate(x, y + s * .36); c.rotate(sw); rrect_(c, -s * .44, s * .02, s * .88, s * .46, s * .12, mt('FFD24A', lit), s * .07, ink); text(c, name, 0, s * .37, s * .30, ink); c.restore()
def kevinhead20(c, x, y, r, t=0.0, look=(0, 0), blink=0.0, mouth=0.0, tilt=0.0, lit=1.0, ears=0.0, leaf=1.0, smile=1.0):
    """The face. ears: 0 hanging, 1 straight up."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .080; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1): c.save(); c.translate(k * .56, -.66); c.rotate(k * lerp(.95, .10, ears)); path(c, ('M', -.30, .18), ('C', -.36, -.30, -.16, -.62, .02, -.70), ('C', .22, -.58, .36, -.26, .30, .18), 'Z'); fill_stroke(c, q(PIGD), lw, ink); path(c, ('M', -.15, .10), ('C', -.18, -.20, -.08, -.40, .02, -.46), ('C', .12, -.38, .18, -.18, .15, .10), 'Z'); fillc(c, q('E0708C')); c.restore()
    path(c, ('M', 0, -.96), ('C', .66, -.98, 1.06, -.52, 1.04, .06), ('C', 1.02, .66, .60, .96, 0, .96), ('C', -.60, .96, -1.02, .66, -1.04, .06), ('C', -1.06, -.52, -.66, -.98, 0, -.96), 'Z'); fill_stroke(c, q(PIGC), lw, ink); soft(c, -.30, -.52, .44, .26, rgb('FFFFFF'), .40 * lit); lx, ly = look[0] * .10, look[1] * .08
    for k in (-1, 1): oval(c, k * .68 + lx * .5, .36, .19, .12); fillc(c, rgb('FF6F92'), .55)
    for k in (-1, 1):
        ex, ey = k * .42 + lx, -.14 + ly
        if blink > .5: c.new_path(); c.arc(ex, ey - .03, .14, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.075); c.stroke()
        else: oval(c, ex, ey, .135, .165); fillc(c, ink); c.new_path(); c.arc(ex + .045, ey - .055, .052, 0, 2 * math.pi); fillc(c, (1, 1, 1)); c.new_path(); c.arc(ex - .045, ey + .060, .025, 0, 2 * math.pi); fillc(c, (1, 1, 1), .8)
    nx, ny = lx * 1.5, .32 + ly; oval(c, nx, ny, .37, .265); fill_stroke(c, q(PIGD), lw, ink); [(oval(c, nx + k * .135, ny, .058, .098, k * .12), fillc(c, '8E2F4C')) for k in (-1, 1)]; soft(c, nx - .08, ny - .16, .18, .05, (1, 1, 1), .5 * lit)
    if mouth > .05: path(c, ('M', nx - .20, .66 + ly), ('C', nx - .16, .72 + .26 * mouth + ly, nx + .16, .72 + .26 * mouth + ly, nx + .20, .66 + ly), 'Z'); fill_stroke(c, q('7A2038'), lw * .7, ink)
    else: c.new_path(); c.arc(nx, .52 + ly, .24, .22 * math.pi, .78 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
    if leaf: c.save(); c.translate(.16, -.94); c.rotate(.5); path(c, ('M', 0, 0), ('C', .06, -.26, .30, -.30, .44, -.18), ('C', .34, .00, .14, .06, 0, 0), 'Z'); fill_stroke(c, q('4DB884'), lw * .7, ink); c.restore()
    c.restore()
def kevinsit20(c, x, y, s, t=0.0, lit=1.0, name='KEVIN', sw=0.0, wag=1.0, ring=True, **f):
    """He sits and looks at us. x, y: ground; s: how tall he is."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .030; r = s * .290; hy = y - s * .66; soft(c, x, y, s * .44, s * .06, (0, 0, .04), .5)
    path(c, ('M', x - s * .30, y - s * .02), ('C', x - s * .42, y - s * .26, x - s * .30, y - s * .52, x, y - s * .54), ('C', x + s * .30, y - s * .52, x + s * .42, y - s * .26, x + s * .30, y - s * .02), 'Z'); fill_stroke(c, q(PIGC), lw, ink); soft(c, x, y - s * .16, s * .20, s * .14, rgb(PIGL), .9)
    for k in (-1, 1): oval(c, x + k * s * .25, y - s * .055, s * .115, s * .065); fill_stroke(c, q(PIGC), lw, ink); line(c, [(x + k * s * .285, y - s * .060), (x + k * s * .285, y - s * .014)], lw * .7, ink)
    for k in (-1, 1): line(c, [(x + k * s * .105, y - s * .26), (x + k * s * .095, y - s * .055)], s * .135, ink); line(c, [(x + k * s * .105, y - s * .26), (x + k * s * .095, y - s * .055)], s * .080, q(PIGC)); line(c, [(x + k * s * .095, y - s * .035), (x + k * s * .095, y - s * .02)], s * .10, q('8E4A62'))
    kevinhead20(c, x, hy, r, t, lit=lit, **f); collar20(c, x, hy + r * 1.05, s * .36, s * .17, lit, name, sw, ring)
def kevinwalk20(c, x, y, s, ph=0.0, t=0.0, face=-1, lit=1.0, name='KEVIN', **f):
    """He trots along. x, y: ground under him; s: how long he is."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .028; b = s * .025 * abs(math.sin(ph)); soft(c, x, y, s * .46, s * .055, (0, 0, .04), .5); c.save(); c.translate(x, y - b); c.scale(-face, 1)
    P = smooth20([(s * .36, -s * .42), (s * .44, -s * .47), (s * .49, -s * .42), (s * .45, -s * .37), (s * .42, -s * .43), (s * .50, -s * .51)], 8); line(c, P, s * .060, ink); line(c, P, s * .030, q(PIGD))
    def leg(dx, p, far): a = ph + p; fx = dx + s * .055 * math.cos(a); fy = b - s * .015 - s * .045 * max(0, math.sin(a)); col = q(PIGD if far else PIGC); line(c, [(dx, -s * .20), (fx, fy)], s * .125, ink); line(c, [(dx, -s * .20), (fx, fy)], s * .075, col); line(c, [(fx, fy - s * .010), (fx, fy)], s * .090, q('8E4A62'))
    leg(-s * .14, math.pi, True); leg(s * .24, 0, True)
    path(c, ('M', -s * .28, -s * .30), ('C', -s * .28, -s * .52, -s * .06, -s * .58, s * .10, -s * .56), ('C', s * .32, -s * .54, s * .42, -s * .42, s * .40, -s * .28), ('C', s * .38, -s * .14, s * .24, -s * .11, s * .06, -s * .11), ('C', -s * .14, -s * .11, -s * .27, -s * .14, -s * .28, -s * .30), 'Z'); fill_stroke(c, q(PIGC), lw, ink); soft(c, s * .06, -s * .46, s * .24, s * .07, (1, 1, 1), .35 * lit)
    leg(-s * .19, 0, False); leg(s * .19, math.pi, False); c.restore(); hx, hy = x + face * s * .30, y - b - s * .44; kevinhead20(c, hx, hy, s * .235, t, lit=lit, look=f.pop('look', (face * .9, .1)), **f); collar20(c, hx - face * s * .02, hy + s * .235, s * .27, s * .13, lit, name, .06 * math.sin(ph))
def pup20(c, x, y, s, t=0.0, sad=0.0, a=1.0, halo_=0.0, wag=1.0, bow=False):
    """The dog that he imagines: very good, very small. x, y: ground; s: height."""
    c.save(); c.push_group() if a < .99 else None; c.translate(x, y); c.scale(s, s); lw = .035; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); F, D = rgb('E9A55C'), rgb('B9713A'); w = wag * (.25 * math.sin(t * 14)) * (1 - sad)
    P = [(.20, -.12), (.36, -.20 + .10 * sad), (.42 + .10 * w, -.36 + .28 * sad)]; line(c, smooth20(P), .11, INK); line(c, smooth20(P), .06, F)
    path(c, ('M', -.24, 0), ('C', -.34, -.22, -.22, -.46, 0, -.46), ('C', .22, -.46, .34, -.22, .24, 0), 'Z'); fill_stroke(c, F, lw); oval(c, 0, -.16, .13, .15); fillc(c, rgb('FFE9C8')); [(oval(c, k * .13, -.02, .085, .05), fill_stroke(c, rgb('FFE9C8'), lw)) for k in (-1, 1)]
    c.translate(0, .03 * sad); path(c, ('M', 0, -.98), ('C', .28, -.98, .37, -.78, .34, -.62), ('C', .32, -.44, .16, -.36, 0, -.36), ('C', -.16, -.36, -.32, -.44, -.34, -.62), ('C', -.37, -.78, -.28, -.98, 0, -.98), 'Z'); fill_stroke(c, F, lw)
    for k in (-1, 1): path(c, ('M', k * .20, -.94), ('C', k * .42, -1.00, k * .52, -.76, k * .44, -.52), ('C', k * .36, -.50, k * .28, -.66, k * .20, -.94), 'Z'); fill_stroke(c, D, lw)
    oval(c, 0, -.52, .17, .125); fillc(c, rgb('FFE9C8')); oval(c, 0, -.59, .062, .046); fillc(c, INK)
    for k in (-1, 1): oval(c, k * .145, -.71, .052 + .012 * sad, .062 + .016 * sad); fillc(c, INK); c.new_path(); c.arc(k * .145 + .018, -.735, .022, 0, 2 * math.pi); fillc(c, (1, 1, 1)); (line(c, [(k * .10, -.84), (k * .21, -.80)], .026, INK) if sad > .3 else None)
    if sad < .5: c.new_path(); c.arc(0, -.54, .085, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.026); c.stroke(); path(c, ('M', -.045, -.455), ('C', -.05, -.36, .05, -.36, .045, -.455), 'Z'); fill_stroke(c, rgb('FF7A94'), .022)
    else: c.new_path(); c.arc(0, -.40, .075, 1.2 * math.pi, 1.8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.026); c.stroke()
    line(c, [(-.18, -.385), (0, -.355), (.18, -.385)], .085, INK); line(c, [(-.18, -.385), (0, -.355), (.18, -.385)], .050, rgb(LEASH))
    if halo_ > .02: oval(c, 0, -1.14 + .02 * math.sin(t * 3), .24, .07); c.set_source_rgba(*SUN, halo_); c.set_line_width(.05); c.stroke()
    c.restore() if a >= .99 else None
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

# ---------------- things on the bank ----------------
def neon20(c, s, x, y, size, col, on=1.0, t=0.0, seed=0, tube=.075):
    """Glass letters. on: 0 off, 1 lit; it flickers a little by itself."""
    c.select_font_face('Lilita One'); c.set_font_size(size); w = c.text_extents(s)[4]; f = on * (.90 + .10 * math.sin(t * 31 + seed)) if on > .02 else 0; col = rgb(col) if isinstance(col, str) else col
    c.new_path(); c.move_to(x - w / 2, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); P = c.copy_path()
    if f > .02: [(c.new_path(), c.append_path(P), c.set_source_rgba(*col, a * f), c.set_line_width(size * lw), c.stroke()) for lw, a in ((.60, .10), (.40, .16), (.24, .30))]
    c.new_path(); c.append_path(P); c.set_source_rgb(*mix(mix(col, INK, .72), col, f)); c.set_line_width(size * tube * 1.5); c.stroke(); c.new_path(); c.append_path(P); c.set_source_rgba(*mix(mix(col, INK, .5), (1, 1, 1), .8 * f), 1); c.set_line_width(size * tube * .55); c.stroke()
def neonsign20(c, x, y, k1, k2, t=0.0, posts=600):
    """OPEN, and the hours. Two posts stand in the water."""
    [(line(c, [(x + d, y + 120), (x + d, y + posts)], 34, INK), line(c, [(x + d, y + 120), (x + d, y + posts)], 16, rgb('4A3A7A'))) for d in (-240, 240)]; rrect_(c, x - 400, y - 200, 800, 380, 44, rgb('1A1240'), 18); rrect_(c, x - 372, y - 172, 744, 324, 30, rgb('241A58'), 6, rgb('4A3A8A')); (soft(c, x, y - 40, 420, 220, rgb('FF4FA0'), .28 * k1) if k1 > .02 else None); neon20(c, 'OPEN', x, y + 20, 190, 'FF4FA0', k1, t); neon20(c, 'DUSK TO DAWN', x, y + 118, 82, '4AF0E8', k2, t, 2)
def sign20(c, x, y, s, lit=1.0, tilt=0.0, posts=.75):
    """The number is the real one: 866-FWC-GATOR. x, y: middle of the board; s: its width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); [(line(c, [(d, .30), (d, .36 + posts)], .066, ink), line(c, [(d, .30), (d, .36 + posts)], .036, q('B08A64'))) for d in (-.32, .32)]; rrect_(c, -.50, -.40, 1.0, .82, .07, q('FFF6E9'), .026, ink); rrect_(c, -.462, -.362, .924, .744, .05, q('F6C93A'), .010, ink); text(c, 'SEE A GATOR?', 0, -.215, .128, ink)
    c.save(); c.translate(-.035, .085); gator20(c, 0, 0, .66, 0, 1.0 * lit, -1, 1.0, shadow=False, breathe=0); c.restore(); rrect_(c, -.42, .155, .84, .185, .045, ink, 0); text(c, '866-FWC-GATOR', 0, .284, .098, q('FFF6E9')); c.restore()
def menu20(c, x, y, s, t=0.0, mark=0.0, lit=1.0, pops=(1, 1, 1, 1)):
    """What is on tonight. mark: the ring around number four. x, y: the middle; s: width."""
    ink = INK; c.save(); c.translate(x, y); c.rotate(-.02); c.scale(s, s); rrect_(c, -.50, -.62, 1.0, 1.24, .05, rgb('FFF6E9'), .026, ink); rrect_(c, -.455, -.575, .91, 1.15, .035, rgb('FFF6E9'), .009, rgb('D8353B')); text(c, 'TONIGHT', 0, -.425, .150, rgb('D8353B')); line(c, [(-.34, -.375), (.34, -.375)], .010, ink)
    for i, (w, k) in enumerate(zip(('FISH', 'TURTLE', 'BIRD', 'DOG'), pops)):
        if k < .03: continue
        yy = -.245 + .205 * i; c.save(); c.translate(-.27, yy); c.scale(k, k)
        if i == 0: oval(c, -.01, 0, .095, .052); fill_stroke(c, rgb('5FB8F0'), .016); poly(c, [(.07, 0), (.14, -.055), (.14, .055)]); fill_stroke(c, rgb('5FB8F0'), .016); c.new_path(); c.arc(-.055, -.012, .012, 0, 2 * math.pi); fillc(c, ink)
        elif i == 1: [(oval(c, d, .045, .026, .020), fill_stroke(c, rgb('8DC460'), .014)) for d in (-.065, .055)]; oval(c, -.115, .008, .036, .030); fill_stroke(c, rgb('8DC460'), .014); path(c, ('M', -.095, .035), ('C', -.09, -.075, .085, -.075, .095, .035), 'Z'); fill_stroke(c, rgb('3BA078'), .016); c.new_path(); c.arc(-.125, .002, .009, 0, 2 * math.pi); fillc(c, ink)
        elif i == 2: line(c, [(-.01, .04), (-.01, .085)], .012, ink); line(c, [(.025, .04), (.025, .085)], .012, ink); path(c, ('M', -.095, -.02), ('C', -.08, -.085, -.02, -.075, .0, -.03), ('C', .04, -.045, .085, -.055, .13, -.07), ('C', .11, .025, .04, .055, .0, .05), ('C', -.05, .045, -.085, .02, -.095, -.02), 'Z'); fill_stroke(c, rgb('FF8FC0'), .016); poly(c, [(-.09, -.035), (-.145, -.022), (-.09, -.005)]); fill_stroke(c, SUN, .012); c.new_path(); c.arc(-.062, -.034, .010, 0, 2 * math.pi); fillc(c, ink)
        else: c.save(); c.translate(0, .095); pup20(c, 0, 0, .19, t); c.restore()
        c.restore(); text(c, w, -.10, yy + .048, .135, ink, align='l')
    if mark > .02: P = [(.03 + .455 * math.cos(-2.6 + 6.75 * v) * (1 + .03 * math.sin(v * 9)), .372 + .118 * math.sin(-2.6 + 6.75 * v)) for v in [j / 40 * mark for j in range(41)]]; line(c, P, .030, rgb('FF2E4C'))
    c.restore()
def claws20(c, x, y, s, flip=1, lit=1.0):
    """A paw that holds the edge of something. x, y: the middle of the paw."""
    ink = mink(lit); c.save(); c.translate(x, y); c.scale(flip * s, s); [(path(c, ('M', .30 , -.34 + .23 * i), ('C', .46, -.36 + .23 * i, .60, -.32 + .23 * i, .66, -.25 + .23 * i), ('C', .58, -.20 + .23 * i, .44, -.18 + .23 * i, .30, -.18 + .23 * i), 'Z'), fill_stroke(c, mt('FFFBEA', lit), .05, ink)) for i in range(4)]; [(rr(c, -.50, -.42 + .23 * i, .92, .22, .11), fill_stroke(c, mt(GA, lit), .07, ink)) for i in range(4)]; c.restore()
def himtop20(c, x, y, s, rot=0.0, t=0.0, lit=1.0, run=1.0):
    """Him from straight above, running up the picture. s: across the shoulders."""
    ink = mink(lit); q = lambda v: mt(v, lit); w = t * 17; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for k in (-1, 1):
        a = math.sin(w + (k > 0) * math.pi) * run; line(c, [(k * .16, .10), (k * .17, .10 - .42 * a)], .24, ink); line(c, [(k * .16, .10), (k * .17, .10 - .42 * a)], .13, q('3A3F70')); rr(c, k * .17 - .10, .02 - .42 * a - .17, .20, .28, .09); fill_stroke(c, q(EMBER), .055, ink)
        line(c, [(k * .40, .0), (k * .52, .36 * a)], .26, ink); line(c, [(k * .40, .0), (k * .52, .36 * a)], .15, q(TEAL)); c.new_path(); c.arc(k * .52, .40 * a, .10, 0, 2 * math.pi); fill_stroke(c, q(EMBER), .055, ink)
    rr(c, -.50, -.17, 1.0, .36, .17); fill_stroke(c, q(TEAL), .07, ink); rr(c, -.25, .05, .50, .30, .10); fill_stroke(c, q(SUN), .06, ink); path(c, ('M', -.30, -.22), ('C', -.28, -.52, .28, -.52, .30, -.22), 'Z'); fill_stroke(c, mix(q(EMBER), ink, .16), .06, ink); c.new_path(); c.arc(0, -.02, .34, 0, 2 * math.pi); fill_stroke(c, q(EMBER), .07, ink); [(c.new_path(), c.move_to(0, -.02), c.line_to(.34 * math.cos(a), -.02 + .34 * math.sin(a)), c.set_source_rgba(*ink, .35), c.set_line_width(.025), c.stroke()) for a in (.5, 1.57, 2.64, 3.67, 5.76)]; c.new_path(); c.arc(0, -.02, .05, 0, 2 * math.pi); fillc(c, mix(q(EMBER), ink, .3)); c.restore()
def cup20(c, x, y, s, rot=0.0, lit=1.0):
    """A paper cup, for talking on a string. x, y: its bottom, where the string goes in; it opens along rot (0 = to the left)."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', 0, -.30), ('L', -.95, -.46), ('L', -.95, .46), ('L', 0, .30), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('FFF6E9', lit), .09, ink); path(c, ('M', -.28, -.345), ('L', -.62, -.40), ('L', -.62, .40), ('L', -.28, .345), 'Z'); fillc(c, mt('FF7AB0', lit)); oval(c, -.95, 0, .13, .46); fill_stroke(c, mt('D9CDE6', lit), .08, ink); c.restore()
def stake20(c, x, y, s, turn=0.0, lit=1.0, words=('DO NOT', 'PULL')):
    """A sign that he has written himself. turn: 0 front, 1 the other side. x, y: its foot; s: width of the board."""
    ink = mink(lit); k = math.cos(math.pi * clamp(turn)); line(c, [(x, y), (x, y - s * 1.05)], s * .13, ink); line(c, [(x, y), (x, y - s * 1.05)], s * .07, mt('B08A64', lit)); c.save(); c.translate(x, y - s * 1.10); c.scale(max(.03, abs(k)), 1); rrect_(c, -s * .5, -s * .33, s, s * .66, s * .06, mt('E9C08C' if k >= 0 else 'D9AE7A', lit), s * .045, ink)
    if k > .04: [text(c, w, 0, -s * .055 + s * .235 * i, s * .235, mt('D8353B', lit) if i else ink) for i, w in enumerate(words)]
    elif k < -.04: [(c.new_path(), c.arc(d * s * .12, -s * .07, s * .032, 0, 2 * math.pi), fillc(c, ink)) for d in (-1, 1)]; c.new_path(); c.arc(0, 0, s * .15, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(s * .04); c.stroke()
    c.restore()
def drawing20(c, x, y, s, rot=0.0, t=0.0, k=1.0):
    """What he has drawn, in crayon: himself, the dog, and a name. x, y: middle; s: width."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * k, s * k); rrect_(c, -.5, -.60, 1.0, 1.20, .03, rgb('FFFDF4'), .022, INK); cr = lambda P, col, w=.022: line(c, P, w, rgb(col)); cr([(-.44, .30), (-.2, .285), (.1, .305), (.44, .29)], '3BA078', .03); [cr([(-.4 + .1 * i, .30), (-.38 + .1 * i, .25)], '3BA078', .016) for i in range(9)]
    cr([(.40 * math.cos(a) * .22 + .36, .40 * math.sin(a) * .22 - .48) for a in [i * .4 for i in range(17)]], 'FFC23D', .02); [cr([(.36 + .115 * math.cos(a), -.48 + .115 * math.sin(a)), (.36 + .155 * math.cos(a), -.48 + .155 * math.sin(a))], 'FFC23D', .016) for a in [i * .785 for i in range(8)]]
    cr([(-.24 + .12 * math.cos(a), -.16 + .12 * math.sin(a)) for a in [i * .35 for i in range(19)]], '7C8BFF'); cr([(-.36, -.20), (-.31, -.30), (-.17, -.30), (-.12, -.20), (-.02, -.19)], 'FF6438', .034); [cr([(-.28 + d, -.17), (-.28 + d, -.155)], '161832', .02) for d in (0, .08)]; cr([(-.29, -.11), (-.24, -.09), (-.19, -.11)], '161832', .014); cr([(-.24, -.04), (-.24, .14)], '2BB5A8', .07); cr([(-.24, .14), (-.29, .29)], '3A3F70', .026); cr([(-.24, .14), (-.18, .29)], '3A3F70', .026); cr([(-.24, .02), (-.36, .10)], '2BB5A8', .026); cr([(-.24, .02), (-.08, .07)], '2BB5A8', .026)
    cr([(-.08, .07), (.02, .13), (.12, .10)], 'FF2E4C', .02); cr([(.10, .15), (.32, .15)], 'B9713A', .10); cr([(.10, .05), (.10, .06)], 'E9A55C', .15); cr([(.04, .0), (.03, .10)], 'B9713A', .04); cr([(.165, .0), (.175, .10)], 'B9713A', .04); [cr([(.10 + d, .18), (.10 + d, .29)], 'B9713A', .03) for d in (0, .07, .15, .22)]; cr([(.34, .13), (.40, .03)], 'B9713A', .03); [cr([(.075 + d, .035), (.075 + d, .045)], '161832', .018) for d in (0, .05)]; cr([(.10, .07), (.10, .075)], '161832', .026)
    path(c, ('M', .02, -.13), ('C', -.06, -.21, -.03, -.29, .02, -.25), ('C', .07, -.29, .10, -.21, .02, -.13), 'Z'); fillc(c, rgb('FF5FA2')); text(c, 'BISCUIT', 0, .475, .20, rgb('D8353B')); c.restore()
def rod20(c, x, y, L_, ang=-.9, bend=0.0, lit=1.0, bell=0.0, t=0.0, face=-1):
    """A fishing rod with a brass bell on it. x, y: where he holds it; ang: up and away from him; bend: 0 to 1. Returns its tip."""
    ink = mink(lit); q = lambda v: mt(v, lit); P = []
    for i in range(13): u = i / 12; a = ang + bend * 1.55 * u ** 2.0; P.append((a, L_ / 12))
    pts = [(x, y)]
    for a, d in P: pts.append((pts[-1][0] + face * math.cos(a) * d, pts[-1][1] + math.sin(a) * d))
    bx, by = x - face * math.cos(ang) * L_ * .16, y - math.sin(ang) * L_ * .16; line(c, [(bx, by), pts[1]], L_ * .040, ink); line(c, [(bx, by), pts[1]], L_ * .022, q('C98A4A'))
    for i in range(1, 13): w = L_ * lerp(.030, .013, i / 12); line(c, [pts[i - 1], pts[i]], w + L_ * .013, ink)
    for i in range(1, 13): w = L_ * lerp(.030, .013, i / 12); line(c, [pts[i - 1], pts[i]], w * .66, q('F2F4FF' if i % 4 else 'E8475F'))
    rx, ry = x + L_ * .010, y + L_ * .055; c.new_path(); c.arc(rx, ry, L_ * .042, 0, 2 * math.pi); fill_stroke(c, q('8E97C4'), L_ * .012, ink); c.new_path(); c.arc(rx, ry, L_ * .018, 0, 2 * math.pi); fillc(c, q('E8475F')); tx, ty = pts[-1]; b = pts[10]; sw = bell * .7 * math.sin(t * 46); bell20(c, b[0], b[1] + L_ * .012, L_ * .105, sw, lit); return tx, ty
def bell20(c, x, y, s, sw=0.0, lit=1.0):
    """Hangs from x, y."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(sw); c.scale(s, s); c.new_path(); c.arc(.10 * math.sin(sw * 3), .98, .16, 0, 2 * math.pi); fill_stroke(c, mt('C98A2A', lit), .09, ink); path(c, ('M', -.60, .92), ('C', -.44, .78, -.46, .56, -.40, .40), ('C', -.32, .16, -.14, .08, 0, .08), ('C', .14, .08, .32, .16, .40, .40), ('C', .46, .56, .44, .78, .60, .92), 'Z'); fill_stroke(c, mt('FFD24A', lit), .12, ink); line(c, [(-.24, .42), (-.28, .72)], .08, (1, 1, 1), .8); c.restore()
def chair20(c, x, y, s, lit=1.0, back=True):
    """A folding lawn chair from the front. back: what is behind him; False: the arms in front. x, y: ground; s: height."""
    ink = mink(lit); q = lambda v: mt(v, lit); tube = lambda P: (line(c, P, s * .062, ink), line(c, P, s * .034, q('DCE3F7')))
    if back:
        tube([(x - s * .34, y - s * .02), (x - s * .30, y - s * .98), (x + s * .30, y - s * .98), (x + s * .34, y - s * .02)]); c.save(); path(c, ('M', x - s * .28, y - s * .94), ('L', x + s * .28, y - s * .94), ('L', x + s * .30, y - s * .36), ('L', x - s * .30, y - s * .36), 'Z'); fill_stroke(c, q('FFF6E9'), s * .02, ink); c.clip(); [(c.rectangle(x - s * .29 + s * .122 * i, y - s, s * .062, s), fillc(c, q(('3BC4C8', 'FF7AB0')[i % 2]))) for i in range(5)]; [line(c, [(x - s * .4, y - s * (.86 - .13 * j)), (x + s * .4, y - s * (.86 - .13 * j))], s * .042, q('FFF6E9'), .75) for j in range(5)]; c.restore()
    else: [tube([(x + k * s * .42, y - s * .01), (x + k * s * .42, y - s * .46)]) for k in (-1, 1)]; [rrect_(c, x + k * s * .42 - s * .075, y - s * .52, s * .15, s * .075, s * .035, q('FFF6E9'), s * .022, ink) for k in (-1, 1)]
def inchair20(c, x, y, s, t=0.0, lit=1.0, hands=None, front=(True, True), bends=(1, -1), **face):
    """He sits in it, waist up in front of the seat, knees towards us. x, y: ground; s: height of the chair."""
    chair20(c, x, y, s, lit, True); r = s * .235; hy = y - s * .98; ink = mink(lit); jac = mt(TEAL, lit); face.setdefault('halo', False)
    path(c, ('M', x - r * 1.12, y - s * .28), ('C', x - r * 1.20, y - s * .56, x - r * .95, hy + r * 1.16, x, hy + r * 1.02), ('C', x + r * .95, hy + r * 1.16, x + r * 1.20, y - s * .56, x + r * 1.12, y - s * .28), 'Z'); fill_stroke(c, jac, r * .115, ink); [(line(c, [(x + k * r * .50, hy + r * 1.22), (x + k * r * .56, y - s * .30)], r * .28, ink), line(c, [(x + k * r * .50, hy + r * 1.22), (x + k * r * .56, y - s * .30)], r * .14, mt(SUN, lit))) for k in (-1, 1)]
    for k in (-1, 1): a, b, d = (x + k * r * .55, y - s * .30), (x + k * r * .92, y - s * .33), (x + k * r * .95, y - s * .03); line(c, [a, b, d], r * .62, ink); line(c, [a, b, d], r * .42, mt('3A3F70', lit)); rrect_(c, d[0] - r * .40, d[1] - r * .16, r * .80, r * .36, r * .16, mt(EMBER, lit), r * .10, ink)
    chair20(c, x, y, s, lit, False); H_ = hands or ((-1.55, 2.30), (1.55, 2.30)); a = ((x - r * .84, hy + r * 1.72), (x + r * .84, hy + r * 1.72)); [sleeve(c, a[i], (x + H_[i][0] * r, hy + H_[i][1] * r), r, bends[i], jac, mt(EMBER, lit)) for i in (0, 1) if H_[i] and not front[i]]
    rr(c, x - r * .62, hy + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(jac, ink, .22), r * .10, ink); head(c, x, hy, r, **face); [sleeve(c, a[i], (x + H_[i][0] * r, hy + H_[i][1] * r), r, bends[i], jac, mt(EMBER, lit)) for i in (0, 1) if H_[i] and front[i]]; return x, hy, r
def flag20(c, x, y, s, lab, t=0.0, lit=1.0, col='FFD24A', k=1.0, ph=0.0):
    """A little flag in the grass with a time on it. x, y: its foot; s: height."""
    if k < .03: return
    ink = mink(lit); c.save(); c.translate(x, y); c.scale(k, k); line(c, [(0, 0), (0, -s)], s * .085, ink); line(c, [(0, 0), (0, -s)], s * .038, mt('FFF6E9', lit)); w = s * (.30 + .185 * len(lab)); b = s * .035 * math.sin(t * 5 + ph); path(c, ('M', 0, -s), ('C', w * .3, -s - b * 2, w * .6, -s + b * 2, w, -s + b), ('L', w, -s * .52 + b), ('C', w * .6, -s * .52 + b * 2, w * .3, -s * .52 - b * 2, 0, -s * .52), 'Z'); fill_stroke(c, mt(col, lit), s * .042, ink); text(c, lab, w * .50, -s * .635, s * .34, ink); c.restore()
def flop20(c, x, y, s, rot=0.0, lit=1.0):
    """One flip-flop."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * .55); path(c, ('M', -.5, .0), ('C', -.52, -.24, -.24, -.24, .0, -.17), ('C', .26, -.24, .52, -.22, .5, .02), ('C', .48, .24, .24, .22, .0, .16), ('C', -.26, .24, -.48, .22, -.5, .0), 'Z'); fill_stroke(c, mt('FF6FB0', lit), .09, ink); line(c, [(.30, -.0), (.06, -.17)], .13, ink); line(c, [(.30, -.0), (.06, .15)], .13, ink); line(c, [(.30, -.0), (.06, -.17)], .06, mt(SUN_L, lit)); line(c, [(.30, -.0), (.06, .15)], .06, mt(SUN_L, lit)); c.restore()
def tape20(c, x0, x1, y, k=1.0, lit=1.0, lab='15 FT'):
    """A yellow measuring tape along the ground."""
    x = lerp(x0, x1, k); ink = mink(lit); line(c, [(x0, y), (x, y)], 40, ink); line(c, [(x0, y), (x, y)], 24, mt(SUN, lit)); n = int(abs(x - x0) / 44); d = 1 if x1 > x0 else -1; [line(c, [(x0 + d * 44 * i, y - 12), (x0 + d * 44 * i, y - 12 + (14 if i % 5 == 0 else 8))], 5, ink) for i in range(1, n + 1)]
    if k > .97: w = tw(lab, 84) + 60; mx = (x0 + x1) / 2; rrect_(c, mx - w / 2, y - 150, w, 108, 30, mt(PAPER, lit), 13, ink); text(c, lab, mx, y - 66, 84, ink)
def tug20(c, x, y, s, t=0.0, a=1.0, col=EMBER):
    """Lines that say: something moved."""
    [line(c, [(x + k * s * (.5 + .1 * math.sin(t * 40)), y - s * .3 + s * .3 * j), (x + k * s * .85, y - s * .4 + s * .4 * j)], s * .09, col, a) for k in (-1, 1) for j in range(3)]

def fist20(c, x, y, s, lit=.6, rot=0.0):
    """A hand that has not let go. x, y: the middle of the fist; the arm goes away to the right."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.push_group(); path(c, ('M', .30, -.30), ('C', .9, -.34, 1.6, -.40, 3.2, -.50), ('L', 3.2, .80), ('C', 1.6, .52, .9, .38, .30, .34), 'Z'); fill_stroke(c, q('E8A982'), .09, ink); m = cairo.LinearGradient(.9, 0, 2.3, 0); m.add_color_stop_rgba(0, 0, 0, 0, 1); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.pop_group_to_source(); c.mask(m); rrect_(c, .66, -.42, .24, .86, .10, q('FF6FB0'), .08, ink); [(c.new_path(), c.arc(.78, -.28 + .19 * i, .05, 0, 2 * math.pi), fillc(c, q('FFE08A'))) for i in range(4)]
    rr(c, -.46, -.46, .92, .96, .30); fill_stroke(c, q('F0B48E'), .09, ink); [(rr(c, -.62, -.47 + .235 * i, .62, .23, .11), fill_stroke(c, q('F0B48E'), .075, ink), rr(c, -.60, -.43 + .235 * i, .15, .15, .06), fillc(c, q('FF6FB0'))) for i in range(4)]; rr(c, -.34, -.66, .62, .27, .13); fill_stroke(c, q('F0B48E'), .08, ink); c.restore()
