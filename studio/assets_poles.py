"""Set pieces for Night 26 (true story): a four-lane highway in real perspective, power poles that fall one after the other with their wires, a line of cars with people in them (from behind, from the front, from the side, from above), the same place in a storm, at dusk, at night and at sunrise,
a pencil that draws the two things we made up, a car window with a wire one inch away, a dashboard thermometer, a car with the current on it, a trooper with a good arm, a field with the light in it, a switch on a long stick, a bus full of people, a street where everybody is home.
World coordinates of the highway are metres: x right, y up, z away from us (View26)."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_flood import rain21, _sm
from runstory import carrier, bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
P26 = {
 'storm': dict(sky=('1A1F30', '2C3646', '6C7462', 'EBCB74'), cloud=('12172A', '26304A'), road=('5A6470', '2C3440'), g=('5E6E46', '26321F'), tree='28382C', lit=.86, line='F2C24E'),
 'late':  dict(sky=('3F5F94', '86A2C4', 'E9CBA6', 'FFE6B4'), cloud=('6E86AE', 'C8C0C4'), road=('7E8696', '464E62'), g=('8A9C60', '4E5E42'), tree='5E6E4E', lit=.96, line='F2C24E'),
 'dusk':  dict(sky=('2B2A5E', '7A4A86', 'E07A72', 'FFC27E'), cloud=('4A3A74', '9A5A8A'), road=('6A5C7C', '342E4E'), g=('5A5060', '2A2640'), tree='3A3052', lit=.80, line='F2C24E'),
 'night': dict(sky=('070A1E', '101638', '1C2656', '2E3A70'), cloud=('0C1130', '182046'), road=('2A3150', '12162E'), g=('1C2A3E', '0A1022'), tree='0C1228', lit=.52, line='B08A3C'),
 'dawn':  dict(sky=('4E6CC0', 'B48CC4', 'FFA97E', 'FFE7A6'), cloud=('8E7CBE', 'F2A898'), road=('B49AA8', '6E6288'), g=('A8B47C', '62705C'), tree='6A5A84', lit=1.0, line='FFD15C'),
}
# ---------------- sky ----------------
_c26 = {}
def sky26(tod, w=1500, h=1400, hz=900, seed=7):
    if ('sky', tod) in _c26: return _c26['sky', tod]
    P = P26[tod]; s, c = surface(w, h); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h); R = random.Random(seed)
    if tod == 'night':
        for _ in range(190): c.arc(R.uniform(0, w), R.uniform(9, hz - 60), R.uniform(1, 2.8), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, R.uniform(.15, .8)); c.fill()
    if tod in ('dusk', 'dawn'):
        for i in range(9):
            y = 180 + 66 * i + R.uniform(-20, 20); x = R.uniform(-100, w - 200); L = R.uniform(260, 620)
            for j in range(4): soft(c, x + L * j / 4, y + R.uniform(-8, 8), L * .32, 12 + 3 * i * .5, mix(rgb(P['cloud'][1]), (1, 1, 1), .10 + .04 * i), .42)
    _c26['sky', tod] = s; return s
def bsky26(c, tod, hz=700, dx=0.0): c.set_source_surface(sky26(tod), -210 + dx, hz - 900); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
def shelf26(c, t, y, k=1.0, light=0.0):
    """The front of the storm, "like somebody was pulling down a window shade". y: its lower edge; light: lightning in it."""
    for j, (dy, col, amp) in enumerate(((0, '4A5868', 18), (-96, '333F54', 22), (-210, '222B42', 26), (-340, '161C30', 26))):
        q = mix(rgb(col), (.80, .86, 1), .55 * light * (1 - j * .22)); P = [(x, y + dy + 60 * ((x - 540) / 760) ** 2 + amp * math.sin(x / 83 + j * 2.1 + t * .5) + amp * .6 * math.sin(x / 37 + j + t * .8)) for x in range(-220, 1320, 22)]
        poly(c, [(-220, -400)] + P + [(1320, -400)]); fillc(c, q, k)
        line(c, P, 5, mix(q, (1, 1, 1), .22), .55 * k)
        for i in range(12): x = -160 + i * 124 + 20 * math.sin(i * 2.3 + j); yy = y + dy - 46 + 60 * ((x - 540) / 760) ** 2; soft(c, x, yy, 120, 34, mix(q, (1, 1, 1), .16), .55 * k)
def srain26(c, t, a=1.0, ang=1.02, layers=(0, 1)):
    """Rain that comes from the side."""
    c.save(); c.translate(540, 960); c.rotate(ang); c.translate(-540, -960); c.translate(-900, -700); c.scale(1.6, 1.6); rain21(c, t, a, layers); c.restore()

# ---------------- a camera on a highway ----------------
class View26:
    """x, y, z: where the camera is, in metres; f: focal length; hx, hy: the vanishing point."""
    def __init__(s, x=1.2, y=2.7, z=0.0, f=760.0, hx=540, hy=760): s.x, s.y, s.z, s.f, s.hx, s.hy = x, y, z, f, hx, hy
    def p(s, X, Y, Z): d = max(.35, Z - s.z); return s.hx + s.f * (X - s.x) / d, s.hy - s.f * (Y - s.y) / d
    def m(s, Z): return s.f / max(.35, Z - s.z)
FAR = 420.0
def strip26(c, v, x0, x1, z0, z1, col, a=1.0, y=0.0):
    z0 = max(z0, v.z + .5)
    if z1 <= z0: return
    poly(c, [v.p(x0, y, z0), v.p(x0, y, z1), v.p(x1, y, z1), v.p(x1, y, z0)]); fillc(c, col, a)
def road26(c, v, tod, wet=0.0, trees=True):
    """Grass, trees along both sides, four lanes with a double yellow line."""
    P = P26[tod]; hy = v.hy; c.rectangle(-400, hy, W + 800, 2400); lgrad(c, 0, hy, 0, hy + 900, ((0, P['g'][0], 1), (.5, P['g'][1], 1), (1, P['g'][1], 1))); c.fill()
    if trees:
        R = random.Random(12)
        for i in range(44): x = -300 + i * 39 + R.uniform(-14, 14); q = R.uniform(26, 74) * (1 + .8 * abs(x - v.hx) / 700); oval(c, x, hy + 4 - q * .3, q * 1.05, q); fillc(c, mix(rgb(P['tree']), rgb(P['sky'][-1]), R.uniform(.02, .16)))
    poly(c, [v.p(-7.9, 0, v.z + 1), v.p(-7.9, 0, FAR), v.p(7.9, 0, FAR), v.p(7.9, 0, v.z + 1)]); lgrad(c, 0, hy, 0, hy + 760, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill()
    for x in (-7.4, 7.4): strip26(c, v, x - .08, x + .08, 0, FAR, 'E8EEF4', .55)
    for x in (-.17, .17): strip26(c, v, x - .07, x + .07, 0, FAR, P['line'], .9)
    z = math.floor(v.z / 9) * 9
    while z < 170: [strip26(c, v, x - .07, x + .07, z, z + 3.6, 'E8EEF4', .6) for x in (-3.7, 3.7)]; z += 9
    if wet > .02: [soft(c, v.p(x, 0, 14 + v.z)[0], hy + 260, 60, 300, rgb(P['sky'][-1]), .20 * wet) for x in (-5.4, -1.8, 1.8, 5.4)]
# ---------------- poles and wires ----------------
PX, PH = 8.9, 11.5      # where the poles stand, how tall they are
def tip26(z, a, h, o=0.0, x0=PX): return (x0 - h * math.sin(a) + o * math.cos(a), h * math.cos(a) + o * math.sin(a), z)
ARMS = ((-1.25, 10.7), (0.0, 11.4), (1.25, 10.7), (.15, 7.4))      # three wires on the cross arm, one thick cable lower down
def pole26(c, v, z, a, tod, x0=PX, lit=None, trafo=False):
    """A wooden pole with a cross arm. a: how far it has tipped over the road (0 to 1.4)."""
    if z - v.z < 1.2: return
    k = P26[tod]['lit'] if lit is None else lit; ink = mink(k); q = lambda col: mt(col, k); m = v.m(z); w = .36 * m; A, B = v.p(*tip26(z, a, 0, 0, x0)), v.p(*tip26(z, a, PH, 0, x0)); lw = max(2, .09 * m)
    line(c, [A, B], w + 2 * lw, ink); line(c, [A, B], w, q('8A6448')); line(c, [(lerp(A[0], B[0], .02) - w * .22, lerp(A[1], B[1], .02)), (B[0] - w * .22, B[1])], w * .18, q('B08A66'), .8)
    for h, o in ((10.35, 1.55),):
        C, D = v.p(*tip26(z, a, h, -o, x0)), v.p(*tip26(z, a, h, o, x0)); line(c, [C, D], .24 * m + 2 * lw, ink); line(c, [C, D], .24 * m, q('7A5640'))
    for o, h in ARMS[:3]: X = v.p(*tip26(z, a, h - .12, o, x0)); c.new_path(); c.arc(X[0], X[1], max(1.5, .17 * m), 0, 2 * math.pi); fill_stroke(c, q('C9D4E2'), lw * .8, ink)
    if trafo: X, Y = v.p(*tip26(z, a, 8.7, -.62, x0)), v.p(*tip26(z, a, 7.5, -.62, x0)); line(c, [X, Y], .78 * m + 2 * lw, ink); line(c, [X, Y], .78 * m, q('8C98A8'))
def wire26(c, v, za, aa, zb, ab, tod, sag=(1.1, 1.1, 1.1, 1.5), whip=0.0, t=0.0, x0=PX, col=None, a=1.0, roof=1.62):
    """The four wires between two poles. They lie down on whatever is under them."""
    k = P26[tod]['lit']; ink = col or mix(mink(k), (.10, .12, .2), .3)
    for i, (o, h) in enumerate(ARMS):
        A, B = tip26(za, aa, h, o, x0), tip26(zb, ab, h, o, x0); P = []
        for j in range(17):
            u = j / 16; X, Y, Z = (lerp(p, q, u) for p, q in zip(A, B)); s = 4 * u * (1 - u); Y -= sag[i] * s; X += whip * s * math.sin(t * 13 + i + za) * .7; Y += whip * s * math.cos(t * 17 + i * 2 + za) * .5; fl = roof + .12 * math.sin(Z * 1.7 + i) if abs(X) < 7.2 else .05
            if Z - v.z > .9: P.append((v.p(X, max(fl, Y), Z), v.m(Z)))
        for (p, m0), (q, m1) in zip(P, P[1:]): line(c, [p, q], max(1.6, (.055 if i < 3 else .10) * (m0 + m1) / 2), ink, a)
def spark26(c, x, y, s, seed, a=1.0):
    R = random.Random(seed); glow(c, x, y, s * 1.5, rgb('BFE8FF'), .8 * a)
    for i in range(9): q = R.uniform(0, 2 * math.pi); L = s * R.uniform(.4, 1.1); line(c, [(x + math.cos(q) * L * .3, y + math.sin(q) * L * .3), (x + math.cos(q) * L, y + math.sin(q) * L)], s * .07, (1, 1, .86), a)

# ---------------- cars, from behind and from the front ----------------
COLS = ('C8463E', '3E6FB4', 'E8E4EC', '2F8F7C', '7A7F92', 'D9A441', '5B4A8C', '35404F', 'B9C6D6', 'A85A7A')
KINDS = {'sedan': (.92, 1.46, .94), 'suv': (.96, 1.78, 1.04), 'van': (.98, 1.98, 1.06), 'pickup': (1.0, 1.86, 1.10), 'hatch': (.86, 1.52, .96)}
def back26(c, x, y, m, kind='sedan', col='C8463E', lit=.8, haz=0.0, brake=.6, front=False, who=None, dirt=0.0, plate='26', bulbs=0.0):
    """A car seen from behind (or from the front). x, y: ground under its middle; m: pixels for one metre; haz: the orange lights."""
    hw, top, belt = KINDS[kind]; ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(m, m); lw = .055; c.set_line_join(cairo.LINE_JOIN_ROUND)
    oval(c, 0, .02, hw * 1.12, .12); fillc(c, (0, 0, .03), .42)
    for k in (-1, 1): rr(c, k * hw * .74 - .13, -.36, .26, .40, .06); fillc(c, ink)
    path(c, ('M', -hw * .80, -belt + .02), ('C', -hw * .74, -top * .86, -hw * .70, -top, -hw * .58, -top), ('L', hw * .58, -top), ('C', hw * .70, -top, hw * .74, -top * .86, hw * .80, -belt + .02), 'Z'); fill_stroke(c, q(col), lw, ink)
    gl = [(-hw * .66, -belt - .05), (-hw * .56, -top + .12), (hw * .56, -top + .12), (hw * .66, -belt - .05)]; poly(c, gl); fill_stroke(c, mix(q('1B2740'), rgb('FFD98A'), .5 * bulbs), lw * .8, ink)
    c.save(); poly(c, gl); c.clip(); (who(c, hw, top, belt) if who else None); poly(c, [(-hw * .3, -top), (-hw * .05, -top), (-hw * .30, -belt), (-hw * .55, -belt)]); fillc(c, (1, 1, 1), .10); c.restore()
    rr(c, -hw, -belt, 2 * hw, belt - .22, .14); fill_stroke(c, q(col), lw, ink); c.save(); rr(c, -hw, -belt, 2 * hw, belt - .22, .14); c.clip(); c.rectangle(-hw, -.46, 2 * hw, .3); fillc(c, mix(q(col), ink, .28)); c.rectangle(-hw, -belt, 2 * hw, .09); fillc(c, (1, 1, 1), .16); c.restore()
    rrect_(c, -hw * 1.02, -.42, 2.04 * hw, .17, .06, q('5A6272'), lw * .8, ink)
    if kind == 'pickup' and not front: rrect_(c, -hw * .82, -belt + .07, 1.64 * hw, .30, .04, mix(q(col), ink, .14), lw * .6, ink)
    if front:
        rrect_(c, -hw * .42, -.70, hw * .84, .20, .05, q('2A3244'), lw * .7, ink)
        for k in (-1, 1): c.new_path(); c.arc(k * hw * .72, -.66, .145, 0, 2 * math.pi); fill_stroke(c, mix(q('8E97B4'), rgb('FFF4C8'), brake), lw * .7, ink)
        if brake > .02: [glow(c, k * hw * .72, -.66, .75, (1, .93, .72), .75 * brake) for k in (-1, 1)]
    else:
        rrect_(c, -.24, -.66, .48, .20, .03, q('F2F4F8'), lw * .55, ink)
        for k in (-1, 1): rrect_(c, k * hw * .80 - .13, -belt + .12, .26, .30, .05, mix(q('7E2338'), rgb('FF4438'), brake), lw * .7, ink)
        if brake > .02: [glow(c, k * hw * .80, -belt + .27, .62, rgb('FF3B30'), .70 * brake) for k in (-1, 1)]
    if haz > .02:
        for k in (-1, 1): X, Y = k * hw * (.93 if front else .80), (-.62 if front else -belt + .36); rr(c, X - .09, Y - .07, .18, .13, .03); fillc(c, 'FFB43A', haz); glow(c, X, Y, .95, rgb('FF9A2E'), .85 * haz)
    c.restore()

# ---------------- the highway with everybody on it ----------------
POLES = [13.0 + 11.5 * i for i in range(17)]
def _cars26():
    R = random.Random(26); out = []; K = ('sedan', 'suv', 'hatch', 'van', 'pickup', 'sedan', 'suv')
    for x, z0, gap, front in ((1.85, 9.6, 7.0, False), (5.5, 7.6, 7.4, False), (-1.85, 11.5, 8.2, True), (-5.5, 8.6, 9.0, True)):
        for j in range(12 if not front else 9): out.append((z0 + gap * j + R.uniform(-.6, .6), x + R.uniform(-.16, .16), K[R.randrange(7)], COLS[R.randrange(10)], front, R.random()))
    return out
CARS26 = _cars26()
def tilt26(t, t0, T=.52, full=1.33):
    """How far a pole has tipped t0 seconds after it broke. It bounces once."""
    u = t - t0
    if u <= 0: return .012 * math.sin(t * 5 + t0 * 3) * (u > -1.2)
    if u < T: return full * (u / T) ** 2.3
    return full - .10 * math.exp(-(u - T) * 6) * abs(math.sin((u - T) * 13))
def highway26(c, t, v, tod='storm', falls=None, haz=1.0, cars=True, own=None, wet=1.0, light=0.0, shelf=None, cabins=0.0, brake=.55, extra=None, per=.7, who=None, sun=0.0):
    """falls: when each pole breaks (None: all are down). own(c, v): his car, at its own distance. extra: more things, (z, draw)."""
    bsky26(c, tod, v.hy); (sun_(c, v.hx, v.hy - 34, 74, t, sun) if sun > .02 else None); (shelf26(c, t, shelf, 1, light) if shelf is not None else None); road26(c, v, tod, wet); lit = P26[tod]['lit'] + .25 * light; on = haz * (1 if (t / per) % 1 < .5 else .04); A = [1.33 if falls is None else tilt26(t, falls[i]) for i in range(len(POLES))]; it = []
    for i, z in enumerate(POLES):
        def g(i=i, z=z): pole26(c, v, z, A[i], tod, lit=lit, trafo=i % 4 == 1); (wire26(c, v, z, A[i], POLES[i + 1], A[i + 1], tod, whip=0 if falls is None else (1.0 if 0 < A[i + 1] - A[i] < 1.2 and t > falls[i + 1] else .15), t=t) if i + 1 < len(POLES) else None)
        it.append((z - .5, g))
    if cars:
        for n, (z, x, kind, col, front, r) in enumerate(CARS26):
            if z - v.z > 1.6: it.append((z, lambda z=z, x=x, kind=kind, col=col, front=front, n=n: back26(c, *v.p(x, 0, z), v.m(z), kind, col, lit, on, brake if not front else brake * .9, front, bulbs=cabins, who=(lambda c, hw, top, belt: who(c, n, hw, top, belt)) if who else None)))
    if own: it.append(own)
    for e in extra or (): it.append(e)
    for z, g in sorted(it, key=lambda q: -q[0]): g()
def ownback26(c, v, t, lit=.86, haz=0.0, x=1.5, z=4.35, brake=.7, look=(0, 0), hop=0.0):
    """Car number 35 from behind, with the back of his head in it."""
    def him(c, hw, top, belt): c.save(); c.translate(-.34, -belt - .16); head(c, 0, 0, .235, face=False, halo=True, lw=.030, tilt=.05 * math.sin(t * 2) + look[0]); c.restore()
    X, Y = v.p(x, 0, z); m = v.m(z); back26(c, X, Y - hop, m, 'hatch', 'F4C22E', lit, haz, brake, who=him); text(c, '35', X, Y - hop - .505 * m, .20 * m, INK)

# ---------------- from above ----------------
def top26(c, x, y, s, rot=0.0, col='C8463E', kind='sedan', lit=.85, haz=0.0, bulbs=0.0, brake=0.0, num=None):
    """A car from straight above, nose up. s: its length."""
    ink = mink(lit); q = lambda v: mt(v, lit); w = {'sedan': .21, 'suv': .225, 'van': .23, 'pickup': .225, 'hatch': .215}[kind]; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -w - .02, -.48, 2 * w + .07, 1.01, .09); fillc(c, (0, 0, .03), .35); gl = mix(q('1B2740'), rgb('FFD98A'), .75 * bulbs)
    [rrect_(c, k * (w + .028) - .03, -.30, .06, .07, .02, q(col), .012, ink) for k in (-1, 1)]; rr(c, -w, -.50, 2 * w, 1.0, .085); fill_stroke(c, q(col), .022, ink)
    if kind == 'pickup': rrect_(c, -w + .03, .10, 2 * w - .06, .36, .02, mix(q(col), ink, .45), .014, ink); rrect_(c, -w + .03, -.22, 2 * w - .06, .28, .05, mix(q(col), (1, 1, 1), .12), .014, ink); path(c, ('M', -w + .03, -.26), ('L', w - .03, -.26), ('L', w - .055, -.15), ('L', -w + .055, -.15), 'Z'); fill_stroke(c, gl, .013, ink)
    else:
        a, b = {'van': (-.34, .42), 'suv': (-.24, .40), 'hatch': (-.20, .38), 'sedan': (-.20, .28)}[kind]; path(c, ('M', -w + .025, a), ('L', w - .025, a), ('L', w - .055, a + .13), ('L', -w + .055, a + .13), 'Z'); fill_stroke(c, gl, .013, ink); rrect_(c, -w + .05, a + .14, 2 * w - .10, b - a - .24, .03, mix(q(col), (1, 1, 1), .14), .013, ink); path(c, ('M', -w + .055, b - .085), ('L', w - .055, b - .085), ('L', w - .03, b), ('L', -w + .03, b), 'Z'); fill_stroke(c, gl, .013, ink)
    if num: text(c, num, 0, .11, .22, INK, stroke=.012, stroke_col=PAPER)
    if brake > .02: [glow(c, k * w * .8, .50, .16, rgb('FF3B30'), .7 * brake) for k in (-1, 1)]
    if haz > .02: [(glow(c, k * w * .92, yy, .24, rgb('FF9A2E'), .9 * haz), c.new_path(), c.arc(k * w * .92, yy, .035, 0, 2 * math.pi), fillc(c, 'FFC04A', haz)) for k in (-1, 1) for yy in (-.48, .48)]
    c.restore()
LX26 = (-205, -70, 70, 205); GAP26 = (3, 4)      # lanes; lane and row of the free place
def slots26():
    """34 places in four lanes and nine rows, and the free one. The last row on the left is short."""
    out = []
    for r in range(9):
        for l in range(4):
            if (l, r) == GAP26 or (l, r) == (0, 8): continue
            out.append((l, r))
    return out
def slotxy26(l, r): R = random.Random(l * 31 + r * 7); return 540 + LX26[l] + R.uniform(-7, 7), 130 + 205 * r + (34 if l < 2 else 0) * (1 if l else .4) + R.uniform(-9, 9)
def above26(c, t, tod='storm', count=34, haz=0.0, poles=True, pop=None, bulbs=0.0, doors=0.0, order=None, wires=1.0, grass=True):
    """The road from above. count: how many cars are there already; pop: seconds since each one arrived (function of its number)."""
    P = P26[tod]; k = P['lit']; c.set_source_rgb(*rgb(P['g'][1])); c.paint(); c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, mix(rgb(P['g'][0]), rgb(P['g'][1]), .35), 1), (1, P['g'][1], 1))); c.fill(); R = random.Random(5)
    if grass:
        for i in range(60): x = R.choice((R.uniform(-60, 215), R.uniform(865, 1140))); y = R.uniform(-40, H + 40); q = R.uniform(24, 72); oval(c, x, y, q, q * .92); fillc(c, mix(rgb(P['tree']), rgb(P['g'][0]), R.uniform(0, .5)), .75)
    c.rectangle(244, -300, 592, H + 600); fillc(c, mix(rgb(P['road'][0]), rgb(P['road'][1]), .45)); [line(c, [(x, -300), (x, H + 300)], 5, rgb('E8EEF4'), .5) for x in (262, 818)]; [line(c, [(x, -300), (x, H + 300)], 5, rgb(P['line']), .95) for x in (534, 546)]; c.set_dash([50, 60]); [line(c, [(x, -300), (x, H + 300)], 5, rgb('E8EEF4'), .5) for x in (404, 676)]; c.set_dash([])
    S = slots26(); on = haz * (1 if (t / .7) % 1 < .5 else .05)
    for n in range(min(34, int(math.ceil(count)))):
        l, r = S[order[n] if order else n]; x, y = slotxy26(l, r); R = random.Random(n * 17 + 3); z = 1 if pop is None else out_back(clamp(pop(n) / .16), 2)
        if z > .03: top26(c, x, y, 186 * z, math.pi if l < 2 else 0, COLS[R.randrange(10)], ('sedan', 'suv', 'hatch', 'van', 'pickup')[R.randrange(5)], k, on, bulbs, .5 * (tod != 'dawn'))
    if poles:
        Q = []
        for i, y in enumerate((-60, 330, 720, 1110, 1500, 1890)): a = (.05, -.07, .09, -.04, .07, -.05)[i]; x0, x1 = 905, 905 - 560; y1 = y + math.tan(a) * 560; Q.append((x1 + 40, y1 - 2 * a * 20, a)); line(c, [(x0 + 5, y + 12), (x1 + 5, y1 + 12)], 30, (0, 0, .03), .35); line(c, [(x0, y), (x1, y1)], 34, mink(k)); line(c, [(x0, y), (x1, y1)], 22, mt('8A6448', k)); line(c, [(x0, y - 5), (x1, y1 - 5)], 5, mt('B08A66', k)); X = x1 + 44; Y = y1 + (44) * math.tan(-a); line(c, [(X - 6, Y - 74), (X + 6, Y + 74)], 24, mink(k)); line(c, [(X - 6, Y - 74), (X + 6, Y + 74)], 13, mt('7A5640', k))
        for (xa, ya, _), (xb, yb, _) in zip(Q, Q[1:]):
            for j, o in enumerate((-62, 0, 62)):
                pts = [(lerp(xa, xb, u) + (-34, 96, 236)[j] * 4 * u * (1 - u) + 8 * math.sin(u * 19 + j), lerp(ya + o, yb + o, u)) for u in [m / 18 for m in range(19)]]; line(c, [(p + 5, q + 8) for p, q in pts], 6, (0, 0, .03), .3 * wires); line(c, pts, 7, mix(mink(k), (.1, .12, .2), .3), wires)

# ---------------- a pencil, and what it draws ----------------
CHALK = rgb('FFF3C9')
def chalk26(c, P, w, col, t=0.0, a=1.0, amp=2.2, fps=8, seed=0):
    """A line that somebody has drawn by hand: it never lies quite still."""
    if len(P) < 2: return
    f = int(t * fps)
    for j, (ww, al) in enumerate(((w, .92), (w * .45, .55))): R = random.Random(seed * 131 + f * 7 + j); line(c, [(x + R.uniform(-1, 1) * amp, y + R.uniform(-1, 1) * amp) for x, y in P], ww, col, al * a)
def strokes26(c, S, k, w, col, t=0.0, a=1.0, seed=0, amp=2.0):
    """Draw the first part k (0 to 1) of a list of lines. Returns where the pencil is."""
    L_ = [sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(P, P[1:])) for P in S]; rest = k * sum(L_); tip = S[0][0]
    for i, (P, l) in enumerate(zip(S, L_)):
        if rest <= 0: break
        Q = [P[0]]; r = min(rest, l)
        for p, q in zip(P, P[1:]):
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            if r >= d: Q.append(q); r -= d
            else: Q.append((lerp(p[0], q[0], r / max(d, 1e-6)), lerp(p[1], q[1], r / max(d, 1e-6)))); break
        chalk26(c, Q, w, col, t, a, amp, seed=seed + i); tip = Q[-1]; rest -= l
    return tip
def rrpts26(x, y, w, h, r, n=5): return [(cx + r * math.cos(b), cy + r * math.sin(b)) for cx, cy, b0 in ((x + w - r, y + r, -math.pi / 2), (x + w - r, y + h - r, 0), (x + r, y + h - r, math.pi / 2), (x + r, y + r, math.pi)) for b in [b0 + math.pi / 2 * i / n for i in range(n + 1)]] + [(x + r, y)]
def pencil26(c, x, y, s, ang=-.75, shadow=True, flip=False):
    """A pencil with its tip (or, flipped, its eraser) at x, y. s: length."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if shadow: c.save(); c.translate(.035, .05); poly(c, [(0, 0), (.16, -.055), (1.0, -.055), (1.0, .055), (.16, .055)]); fillc(c, (0, 0, .04), .30); c.restore()
    if flip: c.translate(1.02, 0); c.scale(-1, 1)
    c.set_line_join(cairo.LINE_JOIN_ROUND); poly(c, [(0, 0), (.16, -.055), (.16, .055)]); fill_stroke(c, rgb('F3D3A2'), .016, INK); poly(c, [(0, 0), (.055, -.019), (.055, .019)]); fillc(c, rgb('3A3F52')); c.rectangle(.155, -.056, .67, .112); fill_stroke(c, rgb('FF8A3D'), .016, INK); c.rectangle(.163, -.018, .655, .036); fillc(c, rgb('FFB266')); c.rectangle(.163, .024, .655, .024); fillc(c, rgb('D9622A')); c.rectangle(.825, -.058, .085, .116); fill_stroke(c, rgb('C9D4E2'), .016, INK); [line(c, [(xx, -.05), (xx, .05)], .010, INK, .5) for xx in (.850, .884)]; rr(c, .905, -.054, .115, .108, .035); fill_stroke(c, rgb('F58AA0'), .016, INK); c.restore()

# ---------------- people ----------------
SKIN = ('F6CFAE', 'E3AE86', 'B97C56', '8A5638', 'FBDDC4', '6B422C')
HAIR = ('3A2A2A', '6B4226', 'C98A3C', '1E1A24', '9C9AA8', 'B4532E', 'E8D9A8')
SHIRT = ('E8674F', '3E8FC4', 'F2B63C', '5DAF7A', '9A6FC0', 'F4EFE6', '46526E', 'E58AA8')
def face26(c, x, y, r, seed=0, kid=False, mood='calm', look=(0, 0), lit=1.0, blink=0.0, talk=0.0, back=False, hat=None):
    """Somebody's head. seed chooses skin, hair and glasses."""
    R = random.Random(seed * 977 + 5); sn = R.randrange(6); sk = SKIN[sn]; hr = HAIR[(0, 3, 0, 1 if kid else 4)[R.randrange(4)] if sn in (2, 3, 5) else R.randrange(4 if kid else 7)]; style = R.randrange(6); ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .13; c.save(); c.translate(x, y); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .13
    if style in (1, 4): path(c, ('M', -1.0, -.1), ('C', -1.25, .5, -1.1, 1.1, -.8, 1.15), ('L', .8, 1.15), ('C', 1.1, 1.1, 1.25, .5, 1.0, -.1), 'Z'); fill_stroke(c, q(hr), lw, ink)      # long hair behind the head
    if style == 3 and not hat: c.new_path(); c.arc(0, -1.12, .36, 0, 2 * math.pi); fill_stroke(c, q(hr), lw, ink)
    for k in (-1, 1): c.new_path(); c.arc(k * .98, .10, .17, 0, 2 * math.pi); fill_stroke(c, q(sk), lw * .8, ink)
    c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); fill_stroke(c, q(sk), lw, ink)
    def hair():
        if back: c.new_path(); c.arc(0, 0, 1.02, 0, 2 * math.pi); fill_stroke(c, q(hr), lw, ink); return
        if style == 0: path(c, ('M', -1.02, .06), ('C', -1.16, -.75, -.66, -1.20, 0, -1.18), ('C', .66, -1.20, 1.16, -.75, 1.02, .06), ('C', .84, -.40, .40, -.52, .10, -.50), ('C', -.30, -.50, -.80, -.42, -1.02, .06), 'Z')
        elif style in (1, 4): path(c, ('M', -1.05, .30), ('C', -1.2, -.8, -.6, -1.24, 0, -1.2), ('C', .6, -1.24, 1.2, -.8, 1.05, .30), ('C', .80, -.20, .55, -.55, .28, -.62), ('C', -.2, -.35, -.75, -.25, -1.05, .30), 'Z')
        elif style == 2: c.new_path(); [(c.new_sub_path(), c.arc(.95 * math.cos(b), -.10 + .95 * math.sin(b), .34, 0, 2 * math.pi)) for b in [math.pi * (1.02 + .16 * i) for i in range(7)]]
        elif style == 3: path(c, ('M', -1.02, .0), ('C', -1.1, -.8, -.6, -1.14, 0, -1.12), ('C', .6, -1.14, 1.1, -.8, 1.02, 0), ('C', .7, -.62, -.7, -.62, -1.02, 0), 'Z')
        else: path(c, ('M', -1.02, .1), ('C', -1.1, -.3, -1.05, -.5, -.92, -.62), ('C', -.8, -.4, -.86, -.1, -.86, .1), 'Z') if not kid else path(c, ('M', -1.0, -.1), ('C', -1.0, -1.0, -.2, -1.34, .1, -1.05), ('C', .7, -1.3, 1.1, -.7, 1.0, -.1), ('C', .6, -.6, -.4, -.7, -1.0, -.1), 'Z')
        fill_stroke(c, q(hr), lw, ink)
    if not hat: hair()
    if back: c.restore(); return
    lx, ly = look[0] * .15, look[1] * .12; e = .17 if kid else .125
    for k in (-1, 1):
        px, py = k * .38 + lx, .08 + ly
        if blink > .5: line(c, [(px - .14, py), (px + .14, py)], .09, ink)
        elif mood == 'shock': c.new_path(); c.arc(px, py, .22, 0, 2 * math.pi); fill_stroke(c, q('FFFFFF'), .07, ink); c.new_path(); c.arc(px + lx * .5, py + ly * .5, .09, 0, 2 * math.pi); fillc(c, ink)
        else: oval(c, px, py, e, e * 1.35); fillc(c, ink); c.new_path(); c.arc(px + .04, py - .06, .045, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        if mood in ('worry', 'shock'): line(c, [(px - k * .17, py - .46), (px + k * .17, py - .34)], .08, ink) if mood == 'shock' else line(c, [(px - k * .16, py - .36), (px + k * .16, py - .25)], .08, ink)
        oval(c, k * .60 + lx * .6, .42, .15, .09); fillc(c, q('F0808A'), .35)
    if style == 5 or (style == 4 and not kid): [(c.new_path(), c.arc(k * .38 + lx, .08 + ly, .27, 0, 2 * math.pi), c.set_source_rgb(*ink), c.set_line_width(.07), c.stroke()) for k in (-1, 1)]; line(c, [(-.12 + lx, .06), (.12 + lx, .06)], .07, ink)
    if talk > .08: oval(c, lx, .56, .16, .05 + .15 * talk); fillc(c, mix(ink, EMBER, .25))
    elif mood == 'happy': c.new_path(); c.arc(lx, .40, .30, math.pi * .12, math.pi * .88); c.close_path(); fill_stroke(c, q('8E2F3A'), .07, ink)
    elif mood in ('worry', 'shock'): c.new_path(); c.arc(lx, .76, .20, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(*ink); c.set_line_width(.09); c.stroke()
    elif mood == 'bored': line(c, [(lx - .18, .58), (lx + .18, .56)], .09, ink)
    else: c.new_path(); c.arc(lx, .42, .24, math.pi * .2, math.pi * .8); c.set_source_rgb(*ink); c.set_line_width(.09); c.stroke()
    c.restore()
def folk26(c, x, y, s, seed=0, feet=None, hands=None, lean=0.0, facing=1, kid=False, shirt=None, pants='3A4468', lit=1.0, hat=None, vest=False, **face):
    """A whole person on the same bones as our hero. x, y: ground between the feet; s: height. Returns where the head is."""
    R = random.Random(seed * 31 + 7); ink = mink(lit); q = lambda v: mt(v, lit); col = q(shirt or SHIRT[R.randrange(8)]); skn = q(SKIN[random.Random(seed * 977 + 5).randrange(6)]); r = s * (.150 if kid else .118); w = s * .050; hip = (x - lean * s * .10, y - s * (.36 if kid else .44)); sh = (hip[0] + math.sin(lean) * s * .29, hip[1] - math.cos(lean) * s * (.24 if kid else .29)); hd = (sh[0] + math.sin(lean) * r, sh[1] - r * 1.22); feet = feet or ((-.07, 0), (.07, 0)); hands = hands or ((-.13, .25), (.13, .25)); L_ = s * (.174 if kid else .213)
    def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .04); e = joint(*a, *h, s * .15, s * .15, facing); line(c, [a, e, h], w * 1.75, ink); line(c, [a, e, h], w * .98, col); c.new_path(); c.arc(*h, w * .74, 0, 2 * math.pi); fill_stroke(c, skn, w * .40, ink)
    arm(hands[0])
    for fx, fy in feet: f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, L_, L_, -facing); line(c, [hip, k, f], w * 1.9, ink); line(c, [hip, k, f], w * 1.15, q(pants)); rr(c, f[0] - s * .03 + facing * s * .014, f[1] - s * .026, s * .085, s * .046, s * .02); fill_stroke(c, q('2A2F42'), w * .4, ink)
    A, B = (hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .05); line(c, [A, B], s * .185, ink); line(c, [A, B], s * .142, col)
    if vest: line(c, [A, B], s * .10, q('E4F04A')); line(c, [((A[0] + B[0]) / 2 - s * .06, (A[1] + B[1]) / 2), ((A[0] + B[0]) / 2 + s * .06, (A[1] + B[1]) / 2)], s * .028, q('F4F6F8'))
    arm(hands[1]); face26(c, hd[0], hd[1], r, seed, kid, lit=lit, hat=hat, **face); (hat(c, hd[0], hd[1], r, lit) if hat else None); return dict(head=hd, shoulder=sh, r=r)
def hathat26(c, x, y, r, lit=1.0, col='7A6A48'):
    """A trooper's hat with a wide brim."""
    ink = mink(lit); q = mt(col, lit); lw = r * .13; path(c, ('M', x - r * .78, y - r * .42), ('C', x - r * .92, y - r * 1.5, x - r * .50, y - r * 1.62, x, y - r * 1.40), ('C', x + r * .50, y - r * 1.62, x + r * .92, y - r * 1.5, x + r * .78, y - r * .42), 'Z'); fill_stroke(c, q, lw, ink); line(c, [(x - r * .78, y - r * .58), (x + r * .78, y - r * .58)], r * .20, mt('3A3026', lit)); oval(c, x, y - r * .42, r * 1.55, r * .24); fill_stroke(c, mix(q, INK, .10), lw, ink)
def hard26(c, x, y, r, lit=1.0, col='F4F6F8'):
    """A hard hat."""
    ink = mink(lit); path(c, ('M', x - r * 1.08, y - r * .28), ('C', x - r * 1.1, y - r * 1.2, x - r * .5, y - r * 1.46, x, y - r * 1.46), ('C', x + r * .5, y - r * 1.46, x + r * 1.1, y - r * 1.2, x + r * 1.08, y - r * .28), 'Z'); fill_stroke(c, mt(col, lit), r * .13, ink); rr(c, x - r * 1.22, y - r * .40, r * 2.44, r * .22, r * .1); fill_stroke(c, mix(mt(col, lit), INK, .14), r * .12, ink); line(c, [(x, y - r * 1.42), (x, y - r * .46)], r * .16, mix(mt(col, lit), INK, .16))
def dog26(c, x, y, r, t=0.0, lit=1.0, tongue=1.0, look=0.0, ears=1.0, col='C98A4A'):
    """The dog. Head and neck only."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .11; b = .04 * math.sin(t * 13) * tongue; c.save(); c.translate(x, y + b * r); c.scale(r, r); path(c, ('M', -.62, 1.6), ('C', -.7, .9, -.6, .4, -.5, .2), ('L', .5, .2), ('C', .6, .4, .7, .9, .62, 1.6), 'Z'); fill_stroke(c, q(col), lw, ink); line(c, [(-.60, .92), (.60, .92)], .20, q('E8475F')); c.new_path(); c.arc(0, 1.10, .13, 0, 2 * math.pi); fill_stroke(c, q('FFC93A'), .06, ink)
    c.new_path(); c.arc(0, 0, .82, 0, 2 * math.pi); fill_stroke(c, q(col), lw, ink)
    for k in (-1, 1): c.save(); c.translate(k * .70, -.46); c.rotate(k * (.30 + .10 * math.sin(t * 6 + k)) * ears); path(c, ('M', -.18, -.1), ('C', -.30, .3, -.26, .82, 0, .86), ('C', .26, .82, .30, .3, .18, -.1), 'Z'); fill_stroke(c, q('8A5530'), lw, ink); c.restore()
    oval(c, look * .12, .26, .46, .36); fill_stroke(c, q('F6E3C8'), lw * .8, ink)
    if tongue > .05: path(c, ('M', look * .12 - .13, .46), ('C', look * .12 - .15, .84 + b * 3, look * .12 + .15, .84 + b * 3, look * .12 + .13, .46), 'Z'); fill_stroke(c, q('F2788A'), .06, ink)
    oval(c, look * .15, .10, .16, .11); fillc(c, ink); line(c, [(look * .13, .2), (look * .13, .40)], .06, ink)
    for k in (-1, 1): oval(c, k * .32 + look * .14, -.16, .10, .14); fillc(c, ink); c.new_path(); c.arc(k * .32 + look * .14 + .03, -.21, .04, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    c.restore()

# ---------------- cars from the side ----------------
BODY26 = {   # outline and windows of one car, nose to the right, length 1, ground at 0
 'sedan': ((('M', .015, -.13), ('C', .01, -.25, .03, -.285, .07, -.29), ('L', .19, -.30), ('C', .25, -.42, .30, -.455, .37, -.46), ('L', .54, -.46), ('C', .61, -.455, .66, -.40, .73, -.305), ('L', .93, -.275), ('C', .985, -.26, .99, -.20, .985, -.13), 'Z'), ([(.235, -.305), (.305, -.425), (.44, -.43), (.44, -.305)], [(.465, -.305), (.465, -.43), (.545, -.43), (.655, -.305)])),
 'van': ((('M', .015, -.13), ('L', .02, -.50), ('C', .025, -.56, .05, -.58, .10, -.58), ('L', .60, -.58), ('C', .68, -.575, .73, -.50, .79, -.36), ('L', .94, -.31), ('C', .985, -.29, .99, -.22, .985, -.13), 'Z'), ([(.065, -.35), (.065, -.535), (.255, -.535), (.255, -.35)], [(.28, -.35), (.28, -.535), (.475, -.535), (.475, -.35)], [(.50, -.35), (.50, -.535), (.60, -.535), (.71, -.35)])),
 'suv': ((('M', .015, -.14), ('L', .025, -.46), ('C', .03, -.53, .06, -.545, .11, -.545), ('L', .54, -.545), ('C', .62, -.54, .66, -.46, .72, -.36), ('L', .93, -.33), ('C', .985, -.31, .99, -.24, .985, -.14), 'Z'), ([(.07, -.345), (.075, -.50), (.21, -.50), (.21, -.345)], [(.235, -.345), (.235, -.50), (.415, -.50), (.415, -.345)], [(.44, -.345), (.44, -.50), (.535, -.50), (.64, -.345)])),
 'pickup': ((('M', .015, -.14), ('L', .015, -.32), ('L', .42, -.32), ('L', .43, -.50), ('C', .435, -.53, .45, -.54, .48, -.54), ('L', .62, -.54), ('C', .67, -.54, .70, -.46, .74, -.345), ('L', .94, -.32), ('C', .985, -.30, .99, -.24, .985, -.14), 'Z'), ([(.455, -.335), (.465, -.50), (.545, -.50), (.545, -.335)], [(.565, -.335), (.565, -.50), (.615, -.50), (.69, -.335)])),
 'hatch': ((('M', .02, -.14), ('C', .015, -.30, .04, -.40, .10, -.47), ('C', .13, -.50, .18, -.51, .24, -.51), ('L', .50, -.51), ('C', .59, -.505, .66, -.42, .72, -.335), ('L', .92, -.30), ('C', .985, -.285, .99, -.22, .985, -.14), 'Z'), ([(.10, -.34), (.17, -.47), (.36, -.47), (.36, -.34)], [(.385, -.34), (.385, -.47), (.50, -.47), (.635, -.34)])),
}
def side26(c, x, y, s, kind='sedan', col='C8463E', lit=.8, haz=0.0, inside=0.0, who=None, door=0.0, sketch=0.0, t=0.0, skip=()):
    """A car from the side, nose to the right. x, y: ground under its middle; s: length; inside: light in it; who(c, i, box): who sits at window i."""
    ink = mink(lit); q = lambda v: mt(v, lit); B, WN = BODY26[kind]; c.save(); c.translate(x - s / 2, y); c.scale(s, s); lw = .0135; c.set_line_join(cairo.LINE_JOIN_ROUND); oval(c, .5, -.004, .53, .022); fillc(c, (0, 0, .03), .40)
    [(c.new_path(), c.arc(wx, -.082, .098, 0, 2 * math.pi), fillc(c, ink)) for wx in (.205, .795)]; path(c, *B); fill_stroke(c, q(col), lw, ink); c.save(); path(c, *B); c.clip(); c.rectangle(0, -.205, 1, .10); fillc(c, mix(q(col), ink, .30)); c.rectangle(0, -.70, 1, .165 if kind != 'sedan' else .26); fillc(c, (1, 1, 1), .10); c.restore()
    for i, W_ in enumerate(WN):
        poly(c, W_); fill_stroke(c, mix(q('182238'), rgb('FFCF7A'), .80 * inside), lw * .95, ink); xs, ys = [p[0] for p in W_], [p[1] for p in W_]; bx = (min(xs), min(ys), max(xs), max(ys)); c.save(); poly(c, W_); c.clip(); (who(c, i, bx) if who and i not in skip else None); poly(c, [(bx[0] + .02, bx[1]), (bx[0] + .05, bx[1]), (bx[0] + .01, bx[3]), (bx[0] - .02, bx[3])]); fillc(c, (1, 1, 1), .16); c.restore(); poly(c, W_); c.set_source_rgb(*ink); c.set_line_width(lw * .95); c.stroke()
    for i, W_ in enumerate(WN[1:]): xx = (WN[i][2][0] + W_[0][0]) / 2; line(c, [(xx, -.31), (xx, -.135)], .008, ink, .8); rr(c, xx + .03, -.285, .045, .014, .006); fillc(c, ink)
    for wx in (.205, .795): c.new_path(); c.arc(wx, -.082, .080, 0, 2 * math.pi); fill_stroke(c, q('2A2F3E'), lw, ink); c.new_path(); c.arc(wx, -.082, .038, 0, 2 * math.pi); fill_stroke(c, q('C2CBD8'), lw * .8, ink)
    rrect_(c, .945, -.262, .040, .056, .014, q('F6EFD0'), lw * .7, ink); rrect_(c, .018, -.262, .026, .066, .010, q('E0453E'), lw * .7, ink)
    if haz > .02: [(glow(c, xx, -.225, .16, rgb('FF9A2E'), .9 * haz), c.new_path(), c.arc(xx, -.225, .016, 0, 2 * math.pi), fillc(c, 'FFC04A', haz)) for xx in (.032, .965)]
    c.restore()

# ---------------- a row of cars, seen from the field ----------------
ROW26 = (('sedan', 'A85A7A', 'two'), ('van', '3E6FB4', 'kids'), ('pickup', '35404F', 'one'), ('hatch', 'F4C22E', 'him'), ('suv', '2F8F7C', 'dog'), ('sedan', 'C8463E', 'two2'), ('van', 'D9A441', 'kids2'), ('hatch', '7A7F92', 'one2'))
def riders26(kind, t, lit=1.0, him=None):
    """Who sits in which car. Kids are bored in different ways."""
    def g(c, i, b):
        x, y, w = (b[0] + b[2]) / 2, b[3], b[2] - b[0]; k = .5 + .5 * math.sin(t * 1.7 + i * 2)
        if kind == 'kids' or kind == 'kids2':
            o = 0 if kind == 'kids' else 10
            if i < 2: [face26(c, x + (j - .5) * w * .46, y - .040 + .012 * math.sin(t * 5 + j * 2 + i), .046, 40 + o + 2 * i + j, True, ('happy', 'bored', 'calm', 'happy')[2 * i + j], (math.sin(t * 1.3 + j), 0), lit) for j in (0, 1)]
            else: face26(c, x - .02, y - .045, .050, 21 + o, False, 'calm', (.6, 0), lit)
        elif kind == 'dog':
            if i == 0: dog26(c, x, y - .055, .062, t, lit, 1, .5)
            elif i == 1: face26(c, x, y - .045, .048, 33, True, 'happy', (-1, 0), lit)
            else: face26(c, x - .02, y - .045, .050, 12, False, 'calm', (.6, .2), lit)
        elif kind == 'him':
            if i == 1 and him: him(c, x - .012, y - .052, .062)
        else:
            sd = {'one': 36, 'two': 14, 'two2': 5, 'one2': 18}[kind]
            if i == 1 or kind.startswith('two'): face26(c, x - (.02 if i else 0), y - .045, .050, sd + i, False, 'worry' if kind == 'one' else 'bored', (.5, 0), lit, blink=1 if (t * .6 + i * .5) % 1 > .93 else 0)
    return g
def row26(c, t, cam, tod='dusk', inside=.8, haz=1.0, people=True, him=None, s=760, y=1130, gap=930, x0=0, only=None, poles=True, empty=False, wires=True):
    """The cars one behind the other, with poles and wires over them. cam: how far the camera has gone, in pixels."""
    P = P26[tod]; k = P['lit']; bsky26(c, tod, 860); R = random.Random(9); far = cam * .25
    for i in range(60): x = -200 + i * 62 - far % 62 + R.uniform(-10, 10); q = R.uniform(50, 104); oval(c, x, 896 - q * .2, q * 1.05, q); fillc(c, mix(rgb(P['tree']), rgb(P['sky'][-1]), R.uniform(.02, .2)))
    c.rectangle(-300, 890, W + 600, 300); lgrad(c, 0, 890, 0, 1150, ((0, P['g'][0], 1), (1, P['g'][1], 1))); c.fill(); c.rectangle(-300, y - 66, W + 600, 1300); lgrad(c, 0, y - 60, 0, y + 640, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill(); line(c, [(-300, y - 62), (W + 300, y - 62)], 8, rgb('E8EEF4'), .5); [line(c, [(x - cam % 260, y + 74), (x + 130 - cam % 260, y + 74)], 14, rgb(P['line']), .85) for x in range(-260, W + 520, 260)]
    if poles:
        for i in range(-1, 8):
            xx = 330 + i * gap * .92 - cam * .92; lean = (-.9, .7, -1.05, .85)[i % 4]
            if -900 < xx < W + 900: A = (xx, y - 70); B = (xx + math.sin(lean) * 760, y - 70 - math.cos(lean) * 760); line(c, [A, B], 36, mink(k)); line(c, [A, B], 23, mt('8A6448', k)); u = .90; X, Y = lerp(A[0], B[0], u), lerp(A[1], B[1], u); nx, ny = math.cos(lean), math.sin(lean); line(c, [(X - nx * 92, Y - ny * 92), (X + nx * 92, Y + ny * 92)], 25, mink(k)); line(c, [(X - nx * 92, Y - ny * 92), (X + nx * 92, Y + ny * 92)], 14, mt('7A5640', k)); [(c.new_path(), c.arc(X + nx * o, Y + ny * o, 11, 0, 2 * math.pi), fill_stroke(c, mt('C9D4E2', k), 5, mink(k))) for o in (-80, 80)]
    on = haz * (1 if (t / .7) % 1 < .5 else .05)
    for i in range(-1, 14):
        kind, col, wh = ROW26[i % 8]; x = 540 + x0 + i * gap - cam
        if -700 < x < W + 700 and (only is None or i in only):
            if inside > .05 and not empty: glow(c, x, y - .36 * s, s * .42, rgb('FFCF7A'), .16 * inside)
            side26(c, x, y, s, kind, col, k, on, inside, riders26(wh, t, max(k, .55 + .4 * inside), him) if people else None)
    for j, (amp, yy, w) in enumerate(((70, y - .60 * s, 9), (110, y - .53 * s, 7), (60, y - .66 * s, 7)) if wires else ()):
        pts = [(x, yy + amp * math.sin((x + cam) / 233 + j * 1.9) + 14 * math.sin((x + cam) / 61 + j)) for x in range(-60, W + 90, 24)]; line(c, pts, w, mix(mink(k), (.1, .12, .2), .3))

# ---------------- one inch ----------------
def loosewire26(c, x, y, t, sway=1.0, w=38, lit=.85, top=(760, -80), hot=0.0):
    """The broken end of a wire. x, y: where the end hangs. Copper sticks out of it, and nothing happens. Returns the end."""
    a = sway * math.sin(t * 2.0); x += 38 * a; y += 8 * abs(a); ink = mink(lit); P = [(lerp(top[0], x, u) + 60 * math.sin(math.pi * u) * (1 + .2 * a), lerp(top[1], y, u ** .9)) for u in [i / 22 for i in range(23)]]
    line(c, [(p + 34, q + 26) for p, q in P[8:]], w * .9, (0, 0, .04), .22); [line(c, [(x + d * 3, y - 6), (x + d * 9 + 3 * math.sin(t * 3 + d), y + 46 - 7 * abs(d))], 11, ink) for d in (-2, -1, 0, 1, 2)]; [line(c, [(x + d * 3, y - 6), (x + d * 9 + 3 * math.sin(t * 3 + d), y + 46 - 7 * abs(d))], 5.5, mt('F0935A', lit)) for d in (-2, -1, 0, 1, 2)]
    line(c, P, w + 11, ink); line(c, P, w, mt('56617E', lit)); line(c, [(p - w * .22, q) for p, q in P], w * .20, (1, 1, 1), .34)
    for i in range(4): u = (t * .22 + i * .27) % 1; j = int(u * 21); p = P[j]; c.new_path(); c.arc(p[0] - 2, p[1] + w * .55, 6, 0, 2 * math.pi); fillc(c, (.8, .93, 1), .85)
    return x, y + 40
def window26(c, t, him, tod='storm', lit=.86, rain=1.0, col='F4C22E'):
    """The side window of car 35, from outside. him(c) draws whoever is in it."""
    P = P26[tod]; ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q(col)); c.paint(); lgrad(c, 0, 0, 0, H, ((0, mix(q(col), (1, 1, 1), .12), 1), (.6, q(col), 1), (1, mix(q(col), ink, .32), 1))); c.paint(); c.rectangle(-300, -300, W + 600, 560); bsky26(c, tod, 700) if False else None
    c.save(); c.rectangle(-300, -300, W + 600, 545); c.clip(); bsky26(c, tod, 560); c.restore(); path(c, ('M', -300, 262), ('C', 100, 210, 900, 210, 1380, 262), ('L', 1380, 330), ('L', -300, 330), 'Z'); fillc(c, mix(q(col), (1, 1, 1), .15)); c.new_path(); c.move_to(-300, 262); c.curve_to(100, 210, 900, 210, 1380, 262); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke()
    def gl(): path(c, ('M', 80, 1080), ('C', 60, 800, 90, 520, 190, 396), ('C', 230, 348, 300, 336, 380, 334), ('L', 850, 334), ('C', 930, 336, 960, 372, 975, 440), ('L', 1016, 1080), 'Z')
    gl(); fill_stroke(c, q('1A2438'), 46, ink); gl(); c.save(); c.clip(); lgrad(c, 0, 330, 0, 1080, ((0, q('2C3A52'), 1), (1, q('141C2E'), 1))); c.paint(); rrect_(c, 130, 610, 250, 200, 70, q('5A4A5E'), 20, ink); path(c, ('M', 40, 1200), ('C', 60, 900, 120, 800, 250, 800), ('C', 380, 800, 420, 900, 440, 1200), 'Z'); fill_stroke(c, q('66546A'), 22, ink); him(c)
    poly(c, [(560, 330), (690, 330), (420, 1090), (290, 1090)]); fillc(c, (1, 1, 1), .07); poly(c, [(740, 330), (780, 330), (510, 1090), (470, 1090)]); fillc(c, (1, 1, 1), .06)
    if rain > .02:
        R = random.Random(8)
        for i in range(70): x, r = R.uniform(90, 1000), R.uniform(3, 9); y = 340 + (R.uniform(0, 740) + t * R.uniform(4, 60)) % 740; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(.8, .92, 1, .25 * rain); c.fill_preserve(); c.set_source_rgba(.92, .98, 1, .5 * rain); c.set_line_width(2); c.stroke()
    c.restore(); gl(); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke(); line(c, [(-300, 1150), (1380, 1150)], 12, ink, .55); rrect_(c, 96, 1172, 190, 42, 20, mix(q(col), ink, .16), 13, ink)
def inch26(c, x, y, k, t=0.0):
    """One inch, in chalk."""
    if k > .03: z = out_back(k, 1.6); chalk26(c, [(x - 70 * z, y), (x + 70 * z, y)], 12, SUN_L, t); [chalk26(c, [(x + d * 70 * z, y - 28), (x + d * 70 * z, y + 28)], 12, SUN_L, t, seed=3 + d) for d in (-1, 1)]; text(c, '1 INCH', x + 56, y + 104, 92 * z, SUN_L, stroke=13)
# ---------------- forty below ----------------
def dash26(c, t, u, flip, lit=.62):
    """The dashboard of a pickup in August. flip: the second at which the number changes."""
    ink = mink(lit); q = lambda v: mt(v, lit); bsky26(c, 'storm', 430); shelf26(c, t, 300); [(oval(c, -40 + 96 * i, 400, 70, 50 + 20 * (i % 3)), fillc(c, mix(rgb(P26['storm']['tree']), rgb('EBCB74'), .10))) for i in range(13)]; path(c, ('M', -300, 440), ('C', 200, 384, 880, 384, 1380, 440), ('L', 1380, 2300), ('L', -300, 2300), 'Z'); lgrad(c, 0, 390, 0, H, ((0, q('4A5468'), 1), (.25, q('2F3748'), 1), (1, q('12161F'), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke(); cold = clamp((u - flip) / .12); g = noise(t * 9) if 0 < u - flip < .5 else 0
    for x in (150, 930): rrect_(c, x - 110, 500, 220, 130, 26, q('1B202C'), 14, ink); [line(c, [(x - 88, 524 + 28 * i), (x + 88, 524 + 28 * i)], 9, q('4A5468')) for i in range(4)]
    glow(c, 540, 760, 620, mix(rgb('FFB04A'), rgb('8FD8FF'), cold), .34); rrect_(c, 170, 660, 740, 400, 44, rgb('0A0E18'), 24, ink); col = mix(rgb('FFB04A'), rgb('A8E6FF'), cold); c.save(); rr(c, 182, 672, 716, 376, 36); c.clip(); text(c, 'OUTSIDE', 540, 742, 54, mix(col, INK, .35)); s = '84°F' if u < flip else '-40°F'; j = 16 * g; text(c, s, 540 + j, 936, 250 if u < flip else 236 + 20 * (1 - clamp((u - flip) / .2)), col); text(c, 'AUG 7', 540, 1024, 62, mix(col, INK, .25)); [(c.rectangle(170, 672 + ((i * 61 + t * 900) % 380), 740, 7), fillc(c, col, .20)) for i in range(4) if 0 < u - flip < .4]; c.restore()
    for k in (-1, 1): c.new_path(); c.arc(540 + k * 300, 1150, 54, 0, 2 * math.pi); fill_stroke(c, q('1B202C'), 14, ink); line(c, [(540 + k * 300, 1150), (540 + k * 300 + 20, 1118)], 10, q('E8EEF4'))
def icepop26(c, x, y, s, t, lit=.8):
    """It is melting."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(-.12); c.scale(s, s); line(c, [(0, .1), (0, .62)], .16, ink); line(c, [(0, .1), (0, .62)], .09, mt('E8C89A', lit)); path(c, ('M', -.28, .24), ('L', -.28, -.42), ('C', -.28, -.80, .28, -.80, .28, -.42), ('L', .28, .24), ('C', .2, .34, -.2, .34, -.28, .24), 'Z'); fill_stroke(c, mt('FF6A8A', lit), .06, ink); c.rectangle(-.25, -.22, .5, .18); fillc(c, mt('FFE07A', lit)); line(c, [(-.12, -.46), (-.12, -.30)], .07, (1, 1, 1), .5); c.restore()
    for i in range(3): v = (t * .9 + i / 3) % 1; c.new_path(); c.arc(x - 14 + 16 * i, y + s * .30 + s * .9 * v * v, s * .05, 0, 2 * math.pi); fill_stroke(c, mt('FF6A8A', lit), 5, ink)
# ---------------- which way it wants to go ----------------
def current26(c, t, step, x=540, y=1085, s=900, tod='dusk', hot=1.0, door=1.0, stopat=1.0, mood='calm'):
    """His car with the current on its skin. step: 0 he sits inside, 1 his boot is almost on the road."""
    P = P26[tod]; bsky26(c, tod, 900); R = random.Random(4); [(oval(c, -60 + 90 * i, 900 - 10, 74, 60 + 26 * (i % 3)), fillc(c, mix(rgb(P['tree']), rgb(P['sky'][-1]), .12))) for i in range(14)]; c.rectangle(-300, 905, W + 600, 1500); lgrad(c, 0, 905, 0, 1500, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill(); GY = y
    wire = _sm([(-80, 300), (90, 500), (230, 600), (380, 626), (540, 624), (680, 650), (840, 600), (1000, 500), (1180, 330)]); k = P['lit']; B = BODY26['hatch'][0]
    def flow(P_, w, a): c.save(); c.set_dash([34, 40], -t * 620); line(c, P_, w, (1, .97, .62), a); c.restore()
    if hot > .02: glow(c, x, y - 260, 640, rgb('FFE46A'), .26 * hot)
    side26(c, x, y, s, 'hatch', 'F4C22E', max(k, .85), 0, .5)
    X, Y = lambda u: x - s / 2 + u * s, lambda v: y + v * s
    if door > .02:
        poly(c, [(X(.378), Y(-.145)), (X(.378), Y(-.478)), (X(.515), Y(-.478)), (X(.648), Y(-.335)), (X(.648), Y(-.145))]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('1A2238'), 14, INK); path(c, ('M', X(.655), Y(-.10)), ('L', X(.655), Y(-.335)), ('L', X(.705), Y(-.355)), ('L', X(.715), Y(-.07)), 'Z'); fill_stroke(c, mix(rgb('F4C22E'), INK, .22), 14, INK); rrect_(c, X(.40), Y(-.30), 60, 150, 20, rgb('66546A'), 10, INK)
    if hot > .02:
        c.save(); c.translate(X(0), y); c.scale(s, s); path(c, *B); c.restore(); c.set_source_rgba(1, .90, .36, .42 * hot); c.set_line_width(40); c.stroke(); c.save(); c.translate(X(0), y); c.scale(s, s); path(c, *B); c.restore(); c.save(); c.set_dash([40, 34], -t * 560); c.set_source_rgba(1, .98, .70, .95 * hot); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    line(c, wire, 25, INK); line(c, wire, 13, rgb('3A4256')); flow(wire, 9, .95 * hot) if hot > .02 else None
    if door > .02:
        q = ease(step); hx, hy = X(.49), lerp(Y(-.150), Y(-.105), q); fx, fy = lerp(.10, .26, q), lerp(-.02, (y - 20 - hy) / 380, q); r = hero(c, hx, hy, 380, feet=((-.10, 0), (fx, fy)), hands=((-.30, -.10), (.31, -.02)), lean=.10 * q, facing=1, mood=mood, look=(.6, .8 * q)); F = (hx + fx * 380 + 7, hy + fy * 380)
        if hot > .02 and step > .35:
            a = ramp(step, .35, .8) * hot; L_ = [(r['shoulder'][0] + 124, r['shoulder'][1] - 8), (r['shoulder'][0], r['shoulder'][1] + 20), r['hip'], joint(*r['hip'], *F, 66, 66, -1), F]; line(c, L_, 34, (1, .90, .36), .45 * a); flow(L_, 10, a); (spark26(c, F[0], y - 4, 78, int(t * 24), a) if step > .85 else None)
        return F

# ---------------- a good arm ----------------
def bottle26(c, x, y, s, rot=0.0, lit=1.0):
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', -.18, .5), ('L', -.18, -.12), ('C', -.18, -.28, -.08, -.28, -.08, -.40), ('L', .08, -.40), ('C', .08, -.28, .18, -.28, .18, -.12), ('L', .18, .5), 'Z'); fill_stroke(c, mt('9FDCF5', lit), .055, ink); c.rectangle(-.16, .02, .32, .20); fillc(c, mt('3E8FC4', lit)); rr(c, -.10, -.52, .20, .13, .03); fill_stroke(c, mt('F4F6F8', lit), .05, ink); line(c, [(-.09, -.05), (-.09, .42)], .04, (1, 1, 1), .7); c.restore()
def trooper26(c, x, y, s, k, t=0.0, lit=.9):
    """Winds up (k 0 to .5) and throws (.5 to 1). Returns the hand."""
    a = ease(clamp(k / .5)); b = out_cubic(clamp((k - .5) / .22)); hx, hy = lerp(lerp(.12, -.22, a), .34, b), lerp(lerp(.10, -.26, a), -.10 + .16 * clamp((k - .72) / .28), b); ft = ((-.07, 0), (lerp(.07, lerp(.16, .24, b), a), -.22 * a * (1 - b))); r = folk26(c, x, y, s, 27, feet=ft, hands=((.18 * (1 - b) + .02, .02 + .16 * b), (hx, hy)), lean=lerp(-.10 * a, .24, b), shirt='B9A878', pants='6A5C3E', lit=lit, hat=hathat26, look=(.8, -.2), mood='calm'); return r['shoulder'][0] + hx * s, r['shoulder'][1] + hy * s
def cone26(c, x, y, s, lit=.9): ink = mink(lit); poly(c, [(x - s * .22, y), (x - s * .06, y - s * .8), (x + s * .06, y - s * .8), (x + s * .22, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('FF7A2E', lit), s * .06, ink); poly(c, [(x - s * .155, y - s * .32), (x - s * .115, y - s * .52), (x + s * .115, y - s * .52), (x + s * .155, y - s * .32)]); fillc(c, mt('F4F6F8', lit)); rrect_(c, x - s * .34, y - s * .06, s * .68, s * .12, s * .04, mt('FF7A2E', lit), s * .06, ink)
# ---------------- the field at night, and the light ----------------
def fieldpost26(i, dx=0.0): return -120 + 190 * i + dx, 1086 + 10 * math.sin(i * 1.7)
def field26(c, t, snowy=0.0, dx=0.0, fence=True, wires=True, cars=1.0, stars=True):
    """Dark, flat, and nobody there. snowy: the same place as in Night 1."""
    bsky26(c, 'night', 880); q = lambda a, b: fd(a, b, snowy)
    if snowy > .02: wash(c, rgb('4650A6'), .30 * snowy)
    R = random.Random(31); [(oval(c, -160 + 58 * i + dx * .2 + R.uniform(-14, 14), 902 - 24 * R.random(), 60, 44 + 40 * R.random()), fillc(c, q('0E1830', '262C6B'))) for i in range(26)]; c.rectangle(-300, 900, W + 600, 1400); lgrad(c, 0, 900, 0, 1500, ((0, q('1D3046', '8E9AE0'), 1), (.4, q('13223A', '5663AE'), 1), (1, q('080F20', '272E6E'), 1))); c.fill()
    R = random.Random(13)
    for i in range(80): v = R.random() ** 1.5; y = 912 + 420 * v; x = R.uniform(-60, W + 60) + dx * (.3 + .7 * v); h = 9 + 30 * v; line(c, [(x, y), (x + R.uniform(-.4, .4) * h + 2 * math.sin(t * 2 + i), y - h)], 2 + 3 * v, q('2C4664', 'DDE4FF'), .7)
    if fence:
        for i in range(-1, 9): x, y = fieldpost26(i, dx); line(c, [(x, y), (x + 3, y - 124)], 24, (.02, .03, .08)); line(c, [(x, y - 4), (x + 3, y - 120)], 12, q('3A4460', '5B66A8'))
        for h in (100, 58): line(c, [(fieldpost26(i / 4, dx)[0], fieldpost26(i / 4, dx)[1] - h + 5 * abs(math.sin(i * math.pi / 4))) for i in range(-8, 38)], 4, q('4A5678', '7E8AD0'), .8)
def nearwires26(c, t, lit=1.0, y=1330, blink=1.0, per=.7):
    """What is in front of us: roofs of cars that blink, a pole that lies across them, wires."""
    on = blink * (1 if (t / per) % 1 < .5 else .06); ink = rgb('070B1C')
    line(c, [(-80, y - 40), (1160, y - 250)], 50, ink); line(c, [(-80, y - 46), (1160, y - 256)], 26, rgb('2C2A40')); line(c, [(880, y - 330), (940, y - 90)], 34, ink)
    for j, (a, b) in enumerate(((-300, -150), (-220, -60), (-130, -190))): line(c, [(x, y + lerp(a, b, x / W) + 70 * math.sin(math.pi * ((x + 200 * j) % 620) / 620)) for x in range(-40, W + 60, 24)], 8, rgb('0A1024'))
    for x, w in ((150, 520), (700, 560), (1180, 460)):
        path(c, ('M', x - w / 2, y + 700), ('L', x - w / 2, y + 170), ('C', x - w * .40, y + 40, x - w * .34, y - 10, x - w * .2, y - 14), ('L', x + w * .2, y - 14), ('C', x + w * .34, y - 10, x + w * .40, y + 40, x + w / 2, y + 170), ('L', x + w / 2, y + 700), 'Z'); fillc(c, ink); line(c, [(x - w * .33, y + 4), (x + w * .33, y + 4)], 6, mix(ink, rgb('FF9A2E'), .75 * on), .9)
        if on > .1: [(glow(c, x + k * w * .47, y + 210, 210, rgb('FF9A2E'), .75 * on), c.new_path(), c.arc(x + k * w * .47, y + 210, 17, 0, 2 * math.pi), fillc(c, 'FFC04A')) for k in (-1, 1)]
# ---------------- off ----------------
def switch26(c, t, u, T3, lit=.62):
    """Three switches at the top of a pole, a long stick, and three wires that go dark. T3: when each one opens."""
    bsky26(c, 'night', 1500); glow(c, 540, 1500, 900, rgb('8FB4FF'), .20); ink = mink(lit); q = lambda v: mt(v, lit); line(c, [(540, 420), (540, 2100)], 118, ink); line(c, [(540, 420), (540, 2100)], 84, q('8A6448')); line(c, [(516, 430), (516, 2100)], 14, q('B08A66')); line(c, [(60, 640), (1020, 640)], 78, ink); line(c, [(60, 640), (1020, 640)], 50, q('7A5640'))
    for i, x in enumerate((200, 540, 880)):
        o = out_back(clamp((u - T3[i]) / .18), 1.3); hot = 1 - clamp((u - T3[i]) / .05); col = mix(q('56617E'), rgb('FFD95A'), hot)
        P = _sm([(x, 560), (x + 30, 430), (x - 10, 300), (x + 120, 120), (x + 260, -60)]); (line(c, P, 44, (1, .85, .35), .35 * hot) if hot > .02 else None); line(c, P, 24, ink); line(c, P, 13, col)
        rrect_(c, x - 26, 664, 52, 74, 12, q('C9D4E2'), 11, ink); rrect_(c, x - 26, 912, 52, 60, 12, q('C9D4E2'), 11, ink); c.save(); c.translate(x, 930); c.rotate(-(.16 + 1.75 * o)); line(c, [(0, 0), (0, -226)], 46, ink); line(c, [(0, -4), (0, -222)], 26, mix(q('F0A24A'), rgb('FFE27A'), hot)); c.new_path(); c.arc(0, -238, 20, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(13); c.stroke(); c.restore(); P2 = [(x, 975), (x, 1130)]; line(c, P2, 22, ink); line(c, P2, 11, col)
        if 0 < u - T3[i] < .16: spark26(c, x, 700, 90, int(t * 30), 1)
    n = max([i for i in range(3) if u >= (T3[i - 1] + .22 if i else 0)] or [0]); x = (200, 540, 880)[n]; a = ease(ramp(u, T3[n - 1] + .22 if n else 0, T3[n] - .06)); px = lerp((-60, 60, 400)[n], x, a) + 5 * math.sin(t * 9) * (1 - a); down = ease(ramp(u, T3[n], T3[n] + .16)); ex, ey = px + 6 - 190 * down, lerp(1040 if n else 1500, 700, a) + 230 * down; line(c, [(ex, ey), (ex + 90, 2100)], 34, ink); line(c, [(ex, ey), (ex + 90, 2100)], 19, rgb('FFE04A')); line(c, [(ex, ey), (ex - 4, ey - 34), (ex + 26, ey - 34)], 16, ink)
# ---------------- the bus ----------------
def busload26(): return [7, 7, 7, 6, 6]      # 33 grown-ups in five windows, then 7 and 7 children, then one dog
def bus26(c, x, y, t, lit=.95, tod='night', sway=1.0):
    """A long bus, nose to the left. x: its front; y: the road. 33 grown-ups, 14 children and a dog sit in it, and one can count them."""
    ink = mink(lit); q = lambda v: mt(v, lit); by = 5 * math.sin(t * 6.3) * sway; L_ = 2880; c.save(); c.translate(0, by); glow(c, x + L_ / 2, y - 420, 1500, rgb('FFE2A0'), .16)
    for wx in (330, 1180, 2430): c.new_path(); c.arc(x + wx, y - 80 - by, 118, 0, 2 * math.pi); fillc(c, ink)
    path(c, ('M', x, y - 110), ('C', x - 14, y - 420, x + 10, y - 700, x + 70, y - 760), ('L', x + L_ - 50, y - 760), ('C', x + L_, y - 758, x + L_, y - 720, x + L_, y - 680), ('L', x + L_, y - 110), 'Z'); fill_stroke(c, q('F4F1EA'), 20, ink); c.rectangle(x + 8, y - 290, L_ - 18, 92); fillc(c, q('2BB5A8')); c.rectangle(x + 8, y - 186, L_ - 18, 24); fillc(c, q(SUN)); rrect_(c, x + 26, y - 700, 150, 330, 30, q('2A3A56'), 16, ink); rrect_(c, x + 200, y - 700, 130, 560, 20, q('2A3A56'), 16, ink); face26(c, x + 96, y - 470, 46, 6, mood='happy', look=(-.6, 0), lit=lit); glow(c, x + 10, y - 230, 330, (1, .95, .75), .8)
    n = 0; wx = x + 362
    for i in range(8):
        w = 292; rr(c, wx, y - 700, w, 336, 26); fill_stroke(c, mix(q('2A3A56'), rgb('FFDF9A'), .92), 16, ink); c.save(); rr(c, wx, y - 700, w, 336, 26); c.clip()
        if i < 5:
            m = busload26()[i]; P = [(j, 0) for j in range(4 if m == 7 else 3)] + [(j, 1) for j in range(3)]
            for j, row in P: xx = wx + (w / (4 if m == 7 else 3) * (j + .5) if row == 0 else w / 3 * (j + .5)); face26(c, xx, y - (596 if row == 0 else 462) + 4 * math.sin(t * 6 + n), 40, 60 + n, False, ('happy', 'calm', 'happy', 'happy')[n % 4], (.3 * math.sin(n), 0), 1, 1 if (t * .5 + n * .37) % 1 > .95 else 0); n += 1
        elif i < 7:
            for j in range(7): xx = wx + (w / 4 * (j + .5) if j < 4 else w / 3 * (j - 4 + .5)); face26(c, xx, y - (578 if j < 4 else 448) + 9 * abs(math.sin(t * 7 + n * 1.3)), 37, 60 + n, True, ('happy', 'happy', 'calm')[n % 3], (.4 * math.sin(n + t), 0), 1); n += 1
        else: dog26(c, wx + w / 2, y - 520, 92, t, 1, 1, -.6)
        c.restore(); wx += w + 22
    for wx in (330, 1180, 2430): c.new_path(); c.arc(x + wx, y - 80 - by, 94, 0, 2 * math.pi); fill_stroke(c, q('2A2F3E'), 18, ink); c.new_path(); c.arc(x + wx, y - 80 - by, 44, 0, 2 * math.pi); fill_stroke(c, q('C2CBD8'), 13, ink)
    c.restore()
# ---------------- home ----------------
def house26(c, x, y, s, col, roof, on, t=0.0, who=None, lit=1.0, seed=0):
    """A small house from the front. on: light in the window; who(c, x, y, r): somebody at it."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = s * .022; rrect_(c, x - s * .40, y - s * .62, s * .80, s * .62, 4, q(col), lw, ink); [line(c, [(x - s * .385, y - s * (.10 + .10 * i)), (x + s * .385, y - s * (.10 + .10 * i))], s * .008, ink, .16) for i in range(5)]; poly(c, [(x - s * .50, y - s * .58), (x, y - s * 1.06), (x + s * .50, y - s * .58)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(roof), lw, ink); rrect_(c, x + s * .22, y - s * 1.02, s * .12, s * .26, 3, q('A8604E'), lw * .9, ink); poly(c, [(x + s * .16, y - s * .90), (x + s * .42, y - s * .655), (x + s * .10, y - s * .66)]); fillc(c, q(roof))
    rrect_(c, x + s * .10, y - s * .36, s * .20, s * .36, 5, q('8A4E3A' if seed % 2 else '3E6FB4'), lw, ink); c.new_path(); c.arc(x + s * .265, y - s * .18, s * .014, 0, 2 * math.pi); fillc(c, q(SUN)); wx, wy, w, h = x - s * .32, y - s * .46, s * .32, s * .27; g = mix(q('3A4A6E'), rgb('FFE08A'), on); (glow(c, wx + w / 2, wy + h / 2, s * .5, rgb('FFD98A'), .5 * on) if on > .02 else None); rrect_(c, wx, wy, w, h, 5, g, lw, ink); c.save(); c.rectangle(wx, wy, w, h); c.clip()
    if who and on > .3: who(c, wx + w / 2, wy + h, s * .085)
    for k in (-1, 1): path(c, ('M', wx + w / 2 + k * w * .5, wy), ('L', wx + w / 2 + k * w * .26, wy), ('C', wx + w / 2 + k * w * .30, wy + h * .5, wx + w / 2 + k * w * .42, wy + h * .7, wx + w / 2 + k * w * .5, wy + h * .8), 'Z'); fillc(c, q('F4F1EA'), .92)
    c.restore(); rr(c, wx, wy, w, h, 5); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); oval(c, x, y - s * .74, s * .07, s * .07); fill_stroke(c, g, lw, ink)
def homes26(c, t, on, pole=0.0, dog=1.0, him=None, dx=0.0):
    """A street in the morning. on(i): light in house number i. pole: how far the pole in front leans."""
    bsky26(c, 'dawn', 940); sun_(c, 250, 880, 60, t, .9); P = P26['dawn']; R = random.Random(3); [(oval(c, -140 + 70 * i, 930, 70, 60 + 40 * R.random()), fillc(c, mix(rgb(P['tree']), rgb('FFE7A6'), .25))) for i in range(20)]; c.rectangle(-300, 930, W + 600, 1500); lgrad(c, 0, 930, 0, 1300, ((0, 'A8B47C', 1), (1, '7E8C62', 1))); c.fill()
    def dg(c, x, y, r): dog26(c, x, y - r * .7, r * .95, t, 1, 1, -.4)
    def pp(n, kid=False): return lambda c, x, y, r: (face26(c, x - r * .9, y - r * .75, r * .82, n, False, 'happy', (.4, 0)), face26(c, x + r * .9, y - r * .55, r * .70, n + 1, True, 'happy', (-.4, 0)) if kid else None)
    for i, (x, s, col, roof, w) in enumerate(((130, 330, 'F2D9C4', '8E5A78', pp(61, True)), (470, 380, 'CFE3EA', '5A6A9C', pp(75)), (840, 430, 'F6E7B4', 'A8604E', dg))): house26(c, x + dx, 1010 + 26 * i, s, col, roof, on(i), t, w, 1, i)
    path(c, ('M', -300, 1150), ('L', W + 300, 1150), ('L', W + 300, 2300), ('L', -300, 2300), 'Z'); lgrad(c, 0, 1150, 0, 1700, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill(); line(c, [(-300, 1150), (W + 300, 1150)], 12, rgb('F4E6DC')); [line(c, [(x, 1330), (x + 140, 1330)], 14, rgb(P['line']), .8) for x in range(-280, W + 300, 270)]
    if him: him(c)
    A = (1010, 1240); a = -pole; B = (A[0] + math.sin(a) * 1180, A[1] - math.cos(a) * 1180); nx, ny = math.cos(a), math.sin(a); sh_ = lambda o, u: (lerp(A[0], B[0], u) + nx * o, lerp(A[1], B[1], u) + ny * o)
    for o, sg in ((-120, 40), (0, 60), (120, 80)): p = sh_(o, .94); line(c, [(lerp(-60, p[0], u), lerp(60 + o * .1, p[1], u) + sg * 4 * u * (1 - u)) for u in [i / 16 for i in range(17)]], 7, mix(INK, rgb('B48CC4'), .15)); line(c, [p, (1200, p[1] - 40)], 7, mix(INK, rgb('B48CC4'), .15))
    line(c, [A, B], 58, INK); line(c, [A, B], 40, rgb('8A6448')); line(c, [(A[0] - 11, A[1]), (B[0] - 11, B[1])], 7, rgb('B08A66')); line(c, [sh_(-160, .92), sh_(160, .92)], 38, INK); line(c, [sh_(-160, .92), sh_(160, .92)], 23, rgb('7A5640')); [(c.new_path(), c.arc(*sh_(o, .94), 15, 0, 2 * math.pi), fill_stroke(c, rgb('C9D4E2'), 7, INK)) for o in (-120, 0, 120)]

def jump26(c, t, u):
    """A card like the one in an airplane: the only reason to leave, and how."""
    c.set_source_rgb(*rgb('24304E')); c.paint(); k = out_back(ramp(u, 0, .22), 1.3)
    with Cam(c, max(.05, k), 540, 800, rot=-.02):
        rr(c, 90, 388, 900, 800, 60); fill_stroke(c, PAPER, 18, INK); c.save(); rr(c, 100, 398, 880, 780, 52); c.clip(); c.rectangle(90, 1010, 900, 200); fillc(c, 'D9DEE8'); line(c, [(90, 1010), (990, 1010)], 9, INK); side26(c, 350, 1018, 560, 'hatch', 'F4C22E', 1)
        for i, (x, y, s) in enumerate(((230, 770, 1.0), (330, 730, 1.35), (440, 770, 1.05))):
            for q, col in ((1.0, 'FF6438'), (.58, 'FFC23D')): h = 170 * s * q * (1 + .12 * math.sin(t * 19 + i * 2)); path(c, ('M', x - 52 * s * q, y), ('C', x - 70 * s * q, y - h * .5, x - 10 * s * q, y - h * .6, x + 10 * math.sin(t * 14 + i), y - h), ('C', x + 24 * s * q, y - h * .6, x + 74 * s * q, y - h * .4, x + 52 * s * q, y), 'Z'); (fill_stroke(c, rgb(col), 10, INK) if q == 1 else fillc(c, col))
        v = (u * 1.5) % 1; hx, hy = lerp(610, 850, v), 990 - 150 * math.sin(math.pi * v); hero(c, hx, hy, 270, feet=((-.03, 0), (.03, 0)), hands=((-.10, .10), (.10, .10)), pack=False, mood='scared', look=(.6, 0)); [oval(c, 860 + 14 * d, 1016, 22, 9) or fillc(c, INK, .28) for d in (-1, 1)]; c.restore(); text(c, 'ONLY IF IT BURNS', 540, 482, 84, EMBER); text(c, 'JUMP. FEET TOGETHER.', 540, 1118, 70, INK)
def umbrella26(c, x, y, s, lit=1.0, col='8C6BD0'): ink = mink(lit); line(c, [(x, y), (x, y - s)], s * .05, ink); path(c, ('M', x - s * .62, y - s * .80), ('C', x - s * .5, y - s * 1.35, x + s * .5, y - s * 1.35, x + s * .62, y - s * .80), ('C', x + s * .42, y - s * .92, x + s * .30, y - s * .92, x + s * .21, y - s * .80), ('C', x + s * .1, y - s * .92, x - s * .1, y - s * .92, x - s * .21, y - s * .80), ('C', x - s * .30, y - s * .92, x - s * .42, y - s * .92, x - s * .62, y - s * .80), 'Z'); fill_stroke(c, mt(col, lit), s * .045, ink)
def stamp26(c, x, y, k, s=1.0, words='TRUE STORY'):
    """A red stamp comes down. k: seconds since it hit."""
    if k < -.10: return
    z = lerp(2.4, 1, ease((k + .10) / .10)) if k < 0 else 1 + .05 * math.exp(-k * 12) * math.cos(k * 40); a = clamp((k + .10) / .08)
    with Cam(c, z * s, x, y, rot=-.10): w = tw(words, 128) / 2 + 54; rr(c, x - w, y - 92, 2 * w, 184, 26); c.set_source_rgba(.93, .15, .22, .96 * a); c.set_line_width(17); c.stroke(); rr(c, x - w + 20, y - 72, 2 * w - 40, 144, 14); c.set_source_rgba(.93, .15, .22, .96 * a); c.set_line_width(6); c.stroke(); text(c, words, x, y + 46, 128, rgb('EE2A3A'))
def queue26(c, t, u, take):
    """10:30 PM: everybody walks to the bus. He is the last one, and there is something on the fence post. take: 0 to 1 he takes it along."""
    bsky26(c, 'night', 860); R = random.Random(6); [(oval(c, -100 + 64 * i, 880, 66, 52 + 40 * R.random()), fillc(c, '0E1830')) for i in range(20)]; c.rectangle(-300, 880, W + 600, 1500); lgrad(c, 0, 880, 0, 1500, ((0, '26364E', 1), (.35, '182439', 1), (1, '0A1022', 1))); c.fill(); bx = 660; glow(c, bx + 60, 940, 620, rgb('FFE2A0'), .42); c.save(); c.translate(bx, 1130); c.scale(.62, .62); c.translate(-0, -1190); bus26(c, 0, 1190, t, 1.0, sway=.4); rrect_(c, 200, 490, 130, 560, 20, rgb('FFE7B0'), 16, INK); c.restore(); soft(c, bx + 160, 1150, 330, 60, rgb('FFE2A0'), .5)
    for i in range(6):
        x = 310 + 84 * i + 120 * u; f = t * 8 + i * 1.9; a = 1 - ramp(x, 742, 768)
        if a > .05: folk26(c, x, 1150 + 8 * (i % 2), 250 if i % 3 else 180, 44 + i, kid=i % 3 == 0, feet=((-.10 * math.cos(f), -.04 * max(0, math.sin(f))), (.10 * math.cos(f), -.04 * max(0, -math.sin(f)))), hands=((-.10 - .06 * math.sin(f), .22), (.10 + .06 * math.sin(f), .22)), lit=.86, mood='happy')
    px, py = 130, 1200; line(c, [(px, py), (px + 4, py - 210)], 40, INK); line(c, [(px, py - 6), (px + 4, py - 204)], 24, rgb('5A4A4A')); line(c, [(-60, py - 170), (px, py - 176)], 6, rgb('4A5678')); line(c, [(-60, py - 90), (px, py - 96)], 6, rgb('4A5678')); g = ease(ramp(take, 0, .5)); h = ease(ramp(take, .5, 1)); bxy = (px + 4, py - 186) if take < .5 else (lerp(px + 4, 300, h), lerp(py - 186, 1050, h)); hero(c, 330, 1210, 330, facing=-1, mood='calm' if take < .9 else 'happy', look=(-1, .1), hands=(((bxy[0] + 22 - 330) / 330, (bxy[1] - 1210 + 330 * .56) / 330) if take > .02 else (-.15, .19), (.15, .19)), halo=True); bow(c, bxy[0], bxy[1], 62, t, .4, .95)

def domino26(c, t, T0, him=None, shelf=420, light=0.0, y=1120, haz=1.0, X=(-210, 120, 450, 780, 1110), Hh=700):
    """The same poles from the side, one knocks over the next. T0: when each of them breaks."""
    P = P26['storm']; k = P['lit'] + .2 * light; bsky26(c, 'storm', 860); shelf26(c, t, shelf, 1, light); [(oval(c, -200 + 62 * i, 884, 84, 60 + 30 * ((i * 7) % 4) / 3), fillc(c, mix(rgb(P['tree']), rgb(P['sky'][-1]), .04 + .03 * (i % 4)))) for i in range(24)]; c.rectangle(-300, 890, W + 600, 300); lgrad(c, 0, 890, 0, 1100, ((0, P['g'][0], 1), (1, P['g'][1], 1))); c.fill(); by = 1010
    A = []
    for x, t0 in zip(X, T0): u = t - t0; A.append(.03 * math.sin(t * 6 + x) * (u > -1) if u <= 0 else 1.20 * min(1, (u / .56)) ** 2.0 - (.07 * math.exp(-(u - .56) * 7) * abs(math.sin((u - .56) * 14)) if u > .56 else 0))
    tip = lambda x, a, h, o=0: (x + math.sin(a) * h + math.cos(a) * o, by - math.cos(a) * h + math.sin(a) * o); arms = (-74, 0, 74)
    for i in range(len(X) - 1):
        for j, o in enumerate(arms): p, q = tip(X[i], A[i], Hh * .935, o), tip(X[i + 1], A[i + 1], Hh * .935, o); wh = 26 * (A[i] > .03) * math.sin(t * 31 + j * 2 + i); line(c, [(lerp(p[0], q[0], v), lerp(p[1], q[1], v) + (54 + wh) * 4 * v * (1 - v)) for v in [m / 12 for m in range(13)]], 7, mix(mink(k), (.1, .12, .2), .3))
    for i in range(len(X) - 1, -1, -1):
        x, a = X[i], A[i]; B, Tp = tip(x, a, 0), tip(x, a, Hh); line(c, [B, Tp], 46, mink(k)); line(c, [B, Tp], 31, mt('8A6448', k)); b0, b1 = tip(x, a, 10, -8), tip(x, a, Hh - 6, -8); line(c, [b0, b1], 6, mt('B08A66', k)); p, q = tip(x, a, Hh * .90, -100), tip(x, a, Hh * .90, 100); line(c, [p, q], 33, mink(k)); line(c, [p, q], 20, mt('7A5640', k)); [(c.new_path(), c.arc(*tip(x, a, Hh * .925, o), 13, 0, 2 * math.pi), fill_stroke(c, mt('C9D4E2', k), 6, mink(k))) for o in arms]
        u = t - T0[i]
        if 0 < u - .33 < .15: spark26(c, *tip(x, a, Hh * .80), 110, int(t * 30) + i)
        if 0 < u < .4: R = random.Random(i); [(c.save(), c.translate(x + R.uniform(-1, 1) * 170 * u * 2.2, by - 20 - 260 * u * R.uniform(.5, 1.3) + 700 * u * u), c.rotate(u * 9 + m), rrect_(c, -13, -4, 26, 8, 2, mt('B08A66', k), 4, mink(k)), c.restore()) for m in range(7)]
    c.rectangle(-300, y - 66, W + 600, 1300); lgrad(c, 0, y - 60, 0, y + 640, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill(); line(c, [(-300, y - 62), (W + 300, y - 62)], 8, rgb('E8EEF4'), .5); [line(c, [(x, y + 78), (x + 130, y + 78)], 14, rgb(P['line']), .85) for x in range(-260, W + 520, 260)]; on = haz * (1 if (t / .7) % 1 < .5 else .05)
    for x, kind, col, wh in ((-40, 'suv', '2F8F7C', 'dog'), (640, 'hatch', 'F4C22E', 'him'), (1320, 'van', '3E6FB4', 'kids')): side26(c, x, y, 620, kind, col, k, on, .45, riders26(wh, t, .9, him))
