"""Set pieces for a night on a flat, calm sea (night 10): the sea by starlight, flare light and at dawn, a small motor boat that can lie on its head, him in a life vest (waist up, sitting, standing),
a heron (standing, asleep on one leg, close up), a flashlight with a beam, a hand flare, a ship far off, the coast with its lights, the sea from straight above, and something very big underneath."""
from assets import *
from assets_ice import lgrad, soft, bubble_, bubbles, splash, ripples, fish, drops

SPARK = rgb('74F4FF')                                   # the sea glows where something moves
CREAM, BLUE, CORAL = rgb('F3EFFF'), rgb('4A7FE0'), rgb('FF5A5F')
VEST, VEST_D, PANT = rgb('FFD23F'), rgb('DE9F1F'), rgb('3A3F70')
SEA = {
 'night': dict(sky=('050720', '0D1244', '23287A', '5750B2'), sea=('413FA0', '1E2272', '0D1147', '060825'), haze='7A72D6'),
 'late':  dict(sky=('040518', '090D36', '1A1F63', '3F418F'), sea=('30327F', '171B5C', '0A0E3B', '05071F'), haze='5A58B0'),
 'red':   dict(sky=('12051F', '460C36', 'A02244', 'F2604F'), sea=('F0564C', '9A1E3D', '430D31', '19071F'), haze='FF9A7A'),
 'dawn':  dict(sky=('3F52B2', 'B56CB2', 'FF9B78', 'FFE3A0'), sea=('FFD59B', 'EA9597', '8564AC', '383D86'), haze='FFF0C4'),
}
_sea = {}
def shake(t, t0, a=14, d=7, f=48): return a * math.exp(-(t - t0) * d) * math.cos((t - t0) * f) if t >= t0 else 0.0
def nt(col, k, tint=(.05, .06, .22)):
    """A colour by night: k 1 is full daylight."""
    q = rgb(col) if isinstance(col, str) else col; return mix(mix(tint, q, .20), q, k)

# ---------- the sea ----------
def sea(tod='night', hz=800, w=1500, h=H, seed=5):
    """Sky with the Milky Way and a sea like a mirror. Blit it at x = -210. Cached."""
    key = (tod, hz, w)
    if key in _sea: return _sea[key]
    P = SEA[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h); dark = tod in ('night', 'late')
    if dark:
        for i in range(70): u = R.random(); soft(c, 120 + 1250 * u + R.uniform(-60, 60), hz * (.02 + .92 * (1 - u)) + R.uniform(-60, 60), R.uniform(120, 260), R.uniform(50, 120), rgb('8C86F0'), .055, -.6)
        for i in range(26): u = R.random(); soft(c, 120 + 1250 * u, hz * (.04 + .92 * (1 - u)) + R.uniform(-26, 26), R.uniform(50, 150), R.uniform(16, 40), rgb('FFC9F0'), .06, -.6)
        for i in range(760): u = R.random(); c.arc(120 + 1250 * u + R.gauss(0, 70), hz * (.02 + .94 * (1 - u)) + R.gauss(0, 70), R.uniform(.7, 1.9), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.15, .7))
    if tod != 'dawn':
        for i in range(200 if dark else 60): c.arc(R.uniform(0, w), R.uniform(0, hz - 30), R.uniform(1.1, 3.0), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.25, .95) * (1 if dark else .6))
    else:
        for i in range(9): y = R.uniform(320, hz - 90); L = R.uniform(260, 620); x = R.uniform(0, w); soft(c, x, y, L, R.uniform(9, 22), rgb('FFE6C6'), .42); soft(c, x, y + 12, L * .9, R.uniform(7, 14), rgb('B0609E'), .22)
    c.rectangle(0, hz, w, h - hz); lgrad(c, 0, hz, 0, h, tuple((p, q) for p, q in zip((0, .16, .52, 1), P['sea']))); c.fill(); soft(c, w / 2, hz, w * .75, 74, rgb(P['haze']), .60)
    if dark:      # every star has its long reflection
        for i in range(190): v = R.random() ** 1.5; x, y = R.uniform(0, w), hz + 14 + (h - hz) * v; line(c, [(x, y), (x, y + 6 + 46 * v)], 1.6 + 3.2 * v, (1, 1, 1), R.uniform(.06, .30))
    for i in range(64):
        v = R.random() ** 1.7; y = hz + 10 + (h - hz) * v; L = (60 + 420 * v) * R.uniform(.5, 1.2); x = R.uniform(-60, w); a = R.uniform(.05, .15); c.new_path(); c.move_to(x, y); c.curve_to(x + L * .3, y - 2 - 5 * v, x + L * .7, y - 2 - 4 * v, x + L, y); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*mix(rgb(P['haze']), (1, 1, 1), .3), a); c.set_line_width(2 + 7 * v); c.stroke()
    _sea[key] = s; return s
def bg(c, tod='night', hz=800, dx=-210, dy=0):
    """The sea, painted past its own edges so a moving camera never leaves a gap."""
    c.set_source_surface(sea(tod, hz), dx, dy); q = c.get_source(); q.set_filter(cairo.FILTER_BILINEAR); q.set_extend(cairo.EXTEND_PAD); c.paint()
def glints(c, t, hz=800, n=34, col=rgb('AEB4FF'), a=.34, seed=3, y1=H):
    """Flat light that comes and goes on the water."""
    R = random.Random(seed)
    for i in range(n): v = R.random() ** 1.5; y = hz + 14 + (y1 - hz) * v; x = R.uniform(-60, W + 60) + t * R.uniform(-9, 9); L = (16 + 150 * v) * R.uniform(.5, 1.2); k = max(0, math.sin(t * R.uniform(.7, 1.9) + R.uniform(0, 6.28))); line(c, [(x - L / 2, y), (x + L / 2, y)], 2 + 5 * v, col, a * k) if k > .05 else None
def mirror(c, yw, fn, a=.42, deep=420, top=1.0):
    """What stands on the water, upside down in it. fn(c) draws it once more."""
    c.push_group(); c.save(); c.translate(0, 2 * yw); c.scale(1, -1); fn(c); c.restore(); g = c.pop_group(); c.save(); c.rectangle(-400, yw, W + 800, H); c.clip(); m = cairo.LinearGradient(0, yw, 0, yw + deep); m.add_color_stop_rgba(0, 0, 0, 0, a * top); m.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.mask(m); c.restore()
def sparkle(c, x, y, t, r=200, n=22, a=1.0, seed=2, flat=.26):
    """Sea sparkle: cyan points where the water is stirred."""
    R = random.Random(seed); soft(c, x, y, r * 1.05, r * flat * 1.2, SPARK, .22 * a)
    for i in range(n): an = R.uniform(0, 6.28); q = r * R.uniform(.25, 1.05); k = max(0, math.sin(t * R.uniform(2, 5) + R.uniform(0, 6.28))) * a; c.arc(x + q * math.cos(an), y + q * flat * math.sin(an), R.uniform(2.2, 5.5), 0, 2 * math.pi); fillc(c, mix(SPARK, (1, 1, 1), .4), .95 * k)
def rings(c, x, y, t, r=130, n=3, a=.8, per=2.2, flat=.22, col=SPARK): ripples(c, x, y, t, r, n, flat, a, per, col)

# ---------- the boat ----------
HULL_TOP = .150      # the keel is this much of the boat's length above the water when it lies on its head
def skiff(c, x, y, s, rot=0.0, lit=1.0, deck=True, name="GONE FISHIN'"):
    """Small motor boat from the side, bow to the right. x, y: middle of the water line; s: length; rot: pi is on its head."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .017; ink = mix((.02, .02, .09), INK, lit); q = lambda col: nt(col, lit); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # outboard motor
    rr(c, -.545, -.06, .052, .20, .015); fs('5B6394'); c.new_path(); c.move_to(-.585, .115); c.curve_to(-.55, .10, -.49, .10, -.455, .125); c.curve_to(-.47, .150, -.50, .158, -.52, .158); c.line_to(-.50, .205); c.line_to(-.535, .205); c.line_to(-.552, .158); c.curve_to(-.57, .155, -.59, .14, -.585, .115); c.close_path(); fs('5B6394')
    for a in (-1, 1): oval(c, -.608, .131 + a * .040, .015, .036, a * .28); fs(SUN, .8)
    rr(c, -.605, -.300, .150, .180, .045); fs('2F3870'); rr(c, -.605, -.225, .150, .035, .006); c.set_source_rgb(*q(CORAL)); c.fill()
    if deck:
        c.new_path(); c.move_to(.02, -.15); c.line_to(.10, -.285); c.line_to(.125, -.285); c.line_to(.135, -.15); c.close_path(); fs(rgb('A9D8FF'), .9); rr(c, -.10, -.245, .115, .10, .02); fs(CREAM); c.arc(-.115, -.235, .030, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.012); c.stroke()
    def body(): c.new_path(); c.move_to(-.47, -.140); c.line_to(.10, -.152); c.curve_to(.30, -.160, .42, -.190, .535, -.235); c.curve_to(.500, -.13, .40, .025, .22, .058); c.line_to(-.40, .066); c.curve_to(-.460, .064, -.478, .02, -.482, -.03); c.close_path()
    body(); fs(CREAM); c.save(); body(); c.clip(); c.rectangle(-.6, -.30, 1.3, .285); c.set_source_rgb(*q(BLUE)); c.fill(); c.rectangle(-.6, -.030, 1.3, .034); c.set_source_rgb(*q(CORAL)); c.fill()
    c.new_path(); c.move_to(-.5, .075); c.line_to(.24, .062); c.curve_to(.38, .03, .47, -.08, .52, -.18); c.line_to(.6, .1); c.close_path(); c.set_source_rgba(*ink, .16); c.fill(); line(c, [(-.44, .034), (.24, .030), (.36, -.012)], .010, ink, .42)
    c.new_path(); c.move_to(-.47, -.140); c.line_to(.10, -.152); c.curve_to(.30, -.160, .42, -.190, .535, -.235); c.set_source_rgba(1, 1, 1, .55 * (.3 + .7 * lit)); c.set_line_width(.022); c.stroke(); c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if name: text(c, name, -.14, -.062, .070, nt(PAPER, lit), track=.002)
    c.restore()
def hull(c, x, yw, s, t=0, lit=1.0, rock=0.0, sub=.30, bob=1.0):
    """The same boat lying on its head. x, yw: where it meets the water. Stand on y = yw - HULL_TOP * s."""
    b = 3.0 * math.sin(t * 1.3) * bob; r = math.pi + rock + .010 * math.sin(t * .9) * bob
    def it(c): skiff(c, x, yw - .088 * s + b, s, r, lit, deck=False)
    c.push_group(); it(c); g = c.pop_group(); c.save(); c.rectangle(-600, -400, W + 1200, yw + 400); c.clip(); c.set_source(g); c.paint(); c.restore()
    if sub > .01: c.save(); c.rectangle(-600, yw, W + 1200, H); c.clip(); c.set_source(g); c.paint_with_alpha(sub); c.restore()
    line(c, [(x - s * .50 + i * s * .062, yw + 2.5 * math.sin(i * 1.4 + t * 3)) for i in range(17)], 7, mix(SPARK, (1, 1, 1), .4), .80)

# ---------- him in a life vest ----------
def vest_big(c, x, y, r, lit=1.0):
    """On a waist-up figure: x, y is the head, r its radius."""
    for k in (-1, 1): c.new_path(); c.move_to(x + k * r * .10, y + r * 1.36); c.line_to(x + k * r * .52, y + r * 1.06); c.curve_to(x + k * r * .86, y + r * 1.12, x + k * r * .98, y + r * 1.40, x + k * r * .98, y + r * 1.9); c.line_to(x + k * r * 1.10, y + r * 3.75); c.line_to(x + k * r * 1.12, y + r * 9.2); c.line_to(x + k * r * .10, y + r * 9.2); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, nt(VEST, lit), r * .115)
    for yy in (2.05, 3.30, 4.75): rr(c, x - r * 1.10, y + r * yy, r * 2.20, r * .24, r * .04); fill_stroke(c, nt('3C4480', lit), r * .07); rr(c, x - r * .20, y + r * (yy - .06), r * .40, r * .36, r * .08); fill_stroke(c, nt(PAPER, lit), r * .07)
    line(c, [(x + r * .56, y + r * 1.5), (x + r * .60, y + r * 2.7)], r * .05, INK); rr(c, x + r * .46, y + r * 2.66, r * .32, r * .20, r * .08); fill_stroke(c, nt(CORAL, lit), r * .06)
def bustv(c, x, y, r, t=0, hands=None, shiver=0.0, bends=(1, -1), front=(True, True), wet=0.0, lit=1.0, blue=0.0, **face):
    """Waist-up hero with a life vest. hands: from the head, in r."""
    x += shiver * r * .022 * math.sin(t * 58); y += shiver * r * .012 * math.sin(t * 47 + 1); lw = r * .115; jac = nt(mix(TEAL, rgb('3E6FD0'), blue * .7), lit); a = ((x - r * .86, y + r * 1.75), (x + r * .86, y + r * 1.75)); hands = hands or ((-1.0, 3.2), (1.0, 3.2)); H_ = [(x + hx * r, y + hy * r) for hx, hy in hands]; mit = nt(EMBER, lit)
    for i in (0, 1):
        if not front[i]: sleeve(c, a[i], H_[i], r, bends[i], jac, mit)
    c.new_path(); c.move_to(x - r * 1.20, y + r * 9); c.curve_to(x - r * 1.24, y + r * 1.9, x - r * 1.04, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.04, y + r * 1.16, x + r * 1.24, y + r * 1.9, x + r * 1.20, y + r * 9); c.close_path(); fill_stroke(c, jac, lw); vest_big(c, x, y, r, lit)
    rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(jac, INK, .22), lw * .9); face.setdefault('halo', False); head(c, x, y, r, **face)
    if blue > .01: c.save(); c.arc(x, y, r * .95, 0, 2 * math.pi); c.clip(); c.rectangle(x - r, y - r * .06, 2 * r, r * 1.1); c.set_source_rgba(.35, .6, 1, .42 * blue); c.fill(); c.restore()
    for i in (0, 1):
        if front[i]: sleeve(c, a[i], H_[i], r, bends[i], jac, mit)
    if wet > .01: drops(c, x, y + r * 1.25, r, t, 6)
def herov(c, x, y, s, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, lit=1.0, **face):
    """Full body with a life vest, x, y is the ground between the feet, s is his height. Like hero() in rig.py."""
    r = s * .185; w = s * .050; face.setdefault('halo', False); hip = (x - lean * s * .10, y - s * (.32 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .24, hip[1] - math.cos(lean) * s * .24); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r); feet = feet or ((-.08, 0), (.08, 0)); hands = hands or ((-.15, .19), (.15, .19))
    def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .13, s * .13, facing); limb(c, [a, e, h], w * 1.75); limb(c, [a, e, h], w * .98, nt(TEAL, lit)); c.arc(*h, w * .80, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, lit), w * .42)
    arm(hands[0])
    for fx, fy in feet:
        f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .165, s * .165, -facing); limb(c, [hip, k, f], w * 1.15); limb(c, [hip, k, f], w * .55, PANT); c.save(); c.translate(f[0] + facing * s * .018, f[1]); rr(c, -s * .045, -s * .032, s * .10, s * .055, s * .024); fill_stroke(c, nt(EMBER, lit), w * .42); c.restore()
    P = [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)]; limb(c, P, s * .195); limb(c, P, s * .150, nt(TEAL, lit)); Q = [(lerp(P[0][0], P[1][0], .22), lerp(P[0][1], P[1][1], .22)), (P[1][0], P[1][1] - s * .004)]; limb(c, Q, s * .195); limb(c, Q, s * .152, nt(VEST, lit))
    n = (math.cos(lean), math.sin(lean)); m = (lerp(P[0][0], P[1][0], .42), lerp(P[0][1], P[1][1], .42)); limb(c, [(m[0] - n[0] * s * .070, m[1] - n[1] * s * .070), (m[0] + n[0] * s * .070, m[1] + n[1] * s * .070)], s * .022, nt('3C4480', lit))
    arm(hands[1]); head(c, hd[0], hd[1], r, **face); return dict(head=hd, shoulder=sh, hip=hip, r=r)
def sitv(c, x, y, s, t=0, hands=None, front=(True, True), lit=1.0, knees=1.0, tilt_=0.0, **face):
    """Him sitting on something, facing us, knees up, with a life vest. x, y: under him; s: sitting height; hands: from the head, in r (None: arms round his knees)."""
    r = s * .27; lw = r * .115; hy = y - s + r * 1.34; top = hy + r; jac = nt(TEAL, lit); face.setdefault('halo', False); c.save(); c.translate(x, y); c.rotate(tilt_); c.translate(-x, -y)
    c.new_path(); c.move_to(x - s * .23, y - s * .02); c.curve_to(x - s * .30, y - s * .22, x - s * .27, top + r * .1, x, top - r * .02); c.curve_to(x + s * .27, top + r * .1, x + s * .30, y - s * .22, x + s * .23, y - s * .02); c.close_path(); fill_stroke(c, jac, lw)
    for k in (-1, 1): c.new_path(); c.move_to(x + k * r * .08, top + r * .34); c.line_to(x + k * r * .50, top + r * .06); c.curve_to(x + k * r * .84, top + r * .16, x + k * r * .92, top + r * .6, x + k * r * .94, y - s * .10); c.line_to(x + k * r * .08, y - s * .10); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, nt(VEST, lit), lw)
    A = [(x + k * s * .225, top + r * .60) for k in (-1, 1)]; H_ = [(x + h[0] * r, hy + h[1] * r) if h else None for h in (hands or (None, None))]
    for i in (0, 1):
        if H_[i] and not front[i]: sleeve(c, A[i], H_[i], r * .82, (1, -1)[i], jac, nt(EMBER, lit))
    for k in (-1, 1):
        a, b, d = (x + k * s * .13, y - s * .06), (x + k * s * .20, y - s * .31 * knees), (x + k * s * .25, y - s * .02); line(c, [a, b, d], s * .15, INK); line(c, [a, b, d], s * .105, nt(PANT, max(.5, lit))); c.save(); c.translate(d[0] + k * s * .02, d[1]); rr(c, -s * .095, -s * .05, s * .19, s * .10, s * .04); fill_stroke(c, nt(EMBER, lit), lw * .8); c.restore()
    for i, k in ((0, -1), (1, 1)):
        if not H_[i]: arm3(c, A[i], (x + k * s * .335, y - s * .235), (x + k * s * .10, y - s * .215), r * .80, jac, nt(EMBER, lit))
    rr(c, x - r * .62, hy + r * .84, r * 1.24, r * .40, r * .2); fill_stroke(c, mix(jac, INK, .22), lw * .9); head(c, x, hy, r, lw=lw, **face)
    for i in (0, 1):
        if H_[i] and front[i]: sleeve(c, A[i], H_[i], r * .82, (1, -1)[i], jac, nt(EMBER, lit))
    c.restore(); return dict(head=(x, hy), r=r)

# ---------- the bird ----------
HB, HD, HL, HN, BILL, BILL_D, EYE = '93A7CF', '5F75A6', 'EEF3FF', '272C4E', 'FFB53C', 'D9852A', 'FFE24A'
def heron_head(c, x, y, r, face=1, look=(0, 0), blink=0.0, lit=1.0, tilt=0.0, open_=0.0, eye=0.0, pupil=.42, plume=1.0, sway=0.0):
    """The head in profile, bill to the right (face -1: left). r: half of the skull; eye: how much the eye glows."""
    c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(tilt); c.scale(r, r); lw = .15; ink = mix((.02, .02, .09), INK, lit); q = lambda col: nt(col, lit); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.save(); c.translate(.70, .16); c.rotate(.30 * open_); c.new_path(); c.move_to(0, -.04); c.curve_to(1.0, .02, 2.4, .02, 3.55, -.02); c.curve_to(2.5, .20, 1.0, .40, -.10, .34); c.close_path(); fs(BILL_D); c.restore()      # lower bill
    c.new_path(); c.move_to(.62, -.46); c.curve_to(1.5, -.44, 3.1, -.12, 4.36, .12); c.curve_to(3.0, .20, 1.7, .20, .72, .20); c.close_path(); fs(BILL); line(c, [(1.05, -.16), (1.55, -.08)], .055, ink)
    oval(c, 0, 0, 1.16, .84); fs(HL)
    p = plume; c.new_path(); c.move_to(.70, -.62); c.curve_to(.25, -.98, -.50, -.98, -1.05, -.50); c.curve_to(-1.5, -.18, -2.2, .10 + sway, -3.0 * p, .06 + sway * 2); c.curve_to(-2.3, .30 + sway, -1.4, .26, -.90, -.06); c.curve_to(-.45, -.36, .12, -.46, .70, -.62); c.close_path(); fs(HN, .7); c.new_path(); c.move_to(-1.0, -.10); c.curve_to(-1.5, .16, -2.0, .38 + sway, -2.6 * p, .52 + sway * 2); c.set_source_rgb(*q(HN)); c.set_line_width(.13); c.stroke()
    ex, ey = .44, -.14; c.new_path(); c.move_to(ex + .10, ey - .40); c.line_to(1.10, -.12); c.line_to(ex + .10, ey + .36); c.close_path(); c.set_source_rgb(*q('F7D98A')); c.fill()
    if eye > .02: glow(c, ex, ey, 1.9, rgb(EYE), .75 * eye)
    if blink > .5: c.arc(ex, ey, .37, 0, 2 * math.pi); fs('C6D2EC', .8); c.new_path(); c.move_to(ex - .32, ey + .04); c.curve_to(ex - .15, ey + .20, ex + .15, ey + .20, ex + .32, ey + .04); c.set_source_rgb(*ink); c.set_line_width(.11); c.stroke()
    else: c.arc(ex, ey, .37, 0, 2 * math.pi); fill_stroke(c, mix(q(EYE), rgb(EYE), max(.35, eye)), lw * .85, ink); c.arc(ex + .10 * look[0], ey + .10 * look[1], .37 * pupil, 0, 2 * math.pi); fillc(c, ink); c.arc(ex + .10 * look[0] + .07, ey + .10 * look[1] - .09, .055, 0, 2 * math.pi); fillc(c, (1, 1, 1))
    c.restore()
def _bez(P, n=9):
    out = []
    for i in range(0, len(P) - 1, 3):
        a, b, d, e = P[i:i + 4]
        for j in range(n + (i + 3 >= len(P) - 1)): u = j / n; v = 1 - u; out.append((v ** 3 * a[0] + 3 * v * v * u * b[0] + 3 * v * u * u * d[0] + u ** 3 * e[0], v ** 3 * a[1] + 3 * v * v * u * b[1] + 3 * v * u * u * d[1] + u ** 3 * e[1]))
    return out
NECK_UP = ((.085, -.585), (.235, -.665), (.215, -.775), (.115, -.805), (.030, -.835), (.020, -.905), (.080, -.940)); NECK_IN = ((.075, -.585), (.205, -.620), (.215, -.700), (.110, -.705), (.030, -.705), (.000, -.735), (.050, -.760))
def heron(c, x, y, s, t=0, face=1, lit=1.0, tuck=0.0, one=0.0, look=(0, 0), blink=0.0, tilt=0.0, eye=0.0, pupil=.42, halo=0.0, open_=0.0, turn=1, long_=0.0):
    """A great blue heron standing in the water. x, y: the water between its legs; s: height with the neck up; tuck: neck pulled in; one: a leg drawn up; turn -1: it looks back over its shoulder; long_: how far the legs go on under y."""
    ink = mix((.02, .02, .09), INK, lit); q = lambda col: nt(col, lit); lw = .0175; k = tuck; br = .004 * math.sin(t * 1.7); fs = lambda col, m=1.0: fill_stroke(c, q(col), lw * m, ink)
    if halo > .01: soft(c, x, y - s * .55, s * .62, s * .74, rgb('CFE0FF'), .42 * halo)
    c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def leg(hx, fx, up):
        P = [(hx, -.40), (hx - .030, -.20), (fx, long_)] if up < .5 else [(hx, -.40), (hx - .055, -.295), (hx + .045, -.330)]
        line(c, P, .030, ink); line(c, P, .0145, q('C79A5B')); c.arc(P[1][0], P[1][1], .013, 0, 2 * math.pi); fs('C79A5B', .5)
    leg(.045, .050, one); leg(-.010, .005, 0)
    c.new_path(); c.move_to(-.03, -.43); c.line_to(.075, -.43); c.line_to(.050, -.335); c.line_to(-.012, -.335); c.close_path(); fs('A8695A', .9)      # rusty thighs
    def torso(): c.new_path(); c.move_to(.040, -.660 + br); c.curve_to(.130, -.675 + br, .195, -.605, .178, -.515); c.curve_to(.160, -.425, .080, -.372, -.020, -.365); c.curve_to(-.120, -.355, -.235, -.325, -.330, -.285); c.curve_to(-.305, -.40, -.225, -.555, -.105, -.622 + br); c.curve_to(-.050, -.650 + br, .0, -.655 + br, .040, -.660 + br); c.close_path()
    torso(); fs(HB); c.save(); torso(); c.clip(); oval(c, .165, -.52, .060, .13, .2); fillc(c, q(HL), .9); c.restore()
    c.new_path(); c.move_to(.082, -.612 + br); c.curve_to(.0, -.622 + br, -.110, -.570, -.175, -.480); c.curve_to(-.232, -.405, -.290, -.335, -.352, -.268); c.curve_to(-.245, -.292, -.110, -.340, -.005, -.405); c.curve_to(.065, -.450, .112, -.545, .082, -.612 + br); c.close_path(); fs(HD)
    for a, b, d in (((-.02, -.565), (-.09, -.50), (-.155, -.425)), ((.028, -.525), (-.05, -.455), (-.13, -.385)), ((.050, -.47), (-.03, -.405), (-.10, -.360))): c.new_path(); c.move_to(*a); c.curve_to(*b, *b, *d); c.set_source_rgb(*ink); c.set_line_width(lw * .55); c.stroke()
    oval(c, .078, -.598 + br, .034, .022, .5); fillc(c, q(HN))
    N = [(lerp(a[0], b[0], k), lerp(a[1], b[1], k) + br) for a, b in zip(NECK_UP, NECK_IN)]; P = _bez(N); m = len(P) - 1; L_, R_ = [], []
    for i, (px, py) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(m, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; w = lerp(.050, .026, (i / m) ** .6); L_.append((px - dy / d * w, py + dx / d * w)); R_.append((px + dy / d * w, py - dx / d * w))
    poly(c, L_ + R_[::-1]); fs(HL); [line(c, [(lerp(P[i][0], R_[i][0], -.35), P[i][1]), (lerp(P[i + 1][0], R_[i + 1][0], -.35), P[i + 1][1])], .007, ink, .75) for i in range(3, m - 3, 2)]      # dark dashes down the throat
    for i in range(4): line(c, [(.150 - .018 * i, -.560 + .020 * i), (.150 - .030 * i, -.440 + .022 * i)], .008, q(HL))
    hx, hy = P[-1]; c.restore(); heron_head(c, x + face * s * (hx + .018 * turn), y + s * (hy - .006), s * .0455, face * turn, look, blink, lit, tilt + (.10 if tuck > .5 else 0), open_, eye, pupil, .92, .05 * math.sin(t * 1.3))

# ---------- things he has ----------
def torch(c, x, y, s, rot=0.0, on=1.0, beam=0.0, spread=.20, lit=1.0, col='FFF3C0', fade=1.0):
    """Flashlight, lens to the right. x, y: its middle; s: length; beam: length of the cone of light."""
    c.save(); c.translate(x, y); c.rotate(rot); lw = s * .075
    if on * beam > 1:
        for k, a in ((1.0, .34), (.62, .30)): w = s * .24; g = cairo.LinearGradient(s * .5, 0, s * .5 + beam, 0); g.add_color_stop_rgba(0, *rgb(col), a * on * fade); g.add_color_stop_rgba(.5, *rgb(col), a * .55 * on * fade); g.add_color_stop_rgba(1, *rgb(col), 0); c.set_source(g); c.new_path(); c.move_to(s * .5, -w * k); c.line_to(s * .5 + beam, -(w + beam * spread) * k); c.line_to(s * .5 + beam, (w + beam * spread) * k); c.line_to(s * .5, w * k); c.close_path(); c.fill()
    c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -s * .50, -s * .13, s * .68, s * .26, s * .07); fill_stroke(c, nt('E8475F', lit), lw)
    for i in range(3): line(c, [(-s * .36 + i * s * .10, -s * .07), (-s * .36 + i * s * .10, s * .07)], s * .030, INK)
    rr(c, -s * .06, -s * .19, s * .13, s * .08, s * .03); fill_stroke(c, nt(PAPER, lit), lw * .7); c.new_path(); c.move_to(s * .14, -s * .13); c.line_to(s * .36, -s * .23); c.line_to(s * .46, -s * .23); c.line_to(s * .46, s * .23); c.line_to(s * .36, s * .23); c.line_to(s * .14, s * .13); c.close_path(); fill_stroke(c, nt('B8323F', lit), lw)
    oval(c, s * .47, 0, s * .055, s * .20); fill_stroke(c, mix(rgb('8088A8'), rgb('FFF7D6'), on), lw * .8)
    if on > .02: glow(c, s * .50, 0, s * .75, rgb('FFF3C0'), .85 * on)
    c.restore()
def flare(c, x, y, s, rot=0.0, on=0.0, t=0.0):
    """Hand flare, burning end up. x, y: where he holds it."""
    c.save(); c.translate(x, y); c.rotate(rot); lw = s * .055; rr(c, -s * .075, -s * .50, s * .15, s * .74, s * .03); fill_stroke(c, rgb('E8283C'), lw); rr(c, -s * .075, -s * .02, s * .15, s * .26, s * .03); fill_stroke(c, rgb('3C4480'), lw); rr(c, -s * .085, -s * .57, s * .17, s * .10, s * .03); fill_stroke(c, PAPER, lw)
    c.save(); c.rotate(-math.pi / 2); text(c, 'SOS', s * .26, s * .040, s * .11, PAPER); c.restore()
    if on > .01:
        yy = -s * .58; f = .88 + .12 * noise(t * 3)
        for i in range(9): v = (t * .7 + i / 9) % 1; puff(c, 36 * math.sin(i * 2 + v * 4) - s * .9 * v * v, yy - s * (.15 + 1.9 * v), s * (.10 + .42 * v), rgb('FF9FA8'), .34 * (1 - v) * on)
        glow(c, 0, yy, s * 3.6 * f, rgb('FF2E3E'), .75 * on); glow(c, 0, yy, s * 1.5 * f, rgb('FF7A6A'), .95 * on); glow(c, 0, yy, s * .52 * f, (1, 1, 1), on); R = random.Random(int(t * 30))
        for i in range(16): an = R.uniform(-2.9, -.25); d = s * R.uniform(.35, 1.25); line(c, [(math.cos(an) * d * .35, yy + math.sin(an) * d * .35), (math.cos(an) * d, yy + math.sin(an) * d)], s * .022, rgb('FFE3B0'), .9 * on)
        oval(c, 0, yy - s * .05, s * .075, s * .15 * f); fillc(c, (1, 1, 1), on)
    c.restore()
def ship(c, x, y, s, t=0, near=0.0, lit=0.0, beam=0.0):
    """A big ship far away. x, y: its water line; s: length side-on. near: 0 side-on, 1 it has turned its bow to us; lit: 1 in daylight; beam: its searchlight."""
    q = lambda col: nt(col, lit); w = lerp(1, .42, near); c.save(); c.translate(x, y); c.scale(s * w, s); hullc = q('D9483E'); wall = q(CREAM); lw = .008; ink = mix((.03, .03, .10), INK, lit)
    c.new_path(); c.move_to(-.48, -.10); c.line_to(.50, -.13); c.curve_to(.47, -.05, .43, -.01, .40, 0); c.line_to(-.45, 0); c.curve_to(-.48, -.03, -.49, -.06, -.48, -.10); c.close_path(); fill_stroke(c, hullc, lw, ink); c.rectangle(-.46, -.045, .86, .014); c.set_source_rgb(*wall); c.fill()
    for bx, by, bw, bh in ((-.38, -.20, .46, .10), (-.33, -.27, .33, .075), (-.27, -.33, .20, .065)): rr(c, bx, by, bw, bh, .008); fill_stroke(c, wall, lw, ink)
    rr(c, -.12, -.42, .07, .14, .008); fill_stroke(c, hullc, lw, ink); line(c, [(.02, -.20), (.02, -.44)], .010, ink); line(c, [(.30, -.12), (.30, -.26)], .010, ink)
    for i in range(9): c.arc(-.345 + i * .050, -.155, .011, 0, 2 * math.pi); fillc(c, rgb('FFE08A'), 1 if (i * 7) % 5 else .5)
    for i in range(6): c.arc(-.305 + i * .050, -.235, .010, 0, 2 * math.pi); fillc(c, rgb('FFE08A'), 1 if (i * 5) % 4 else .55)
    c.restore(); g = 1 - .75 * lit
    for lx, ly, col, a in ((.02, -.45, (1, 1, 1), 1), (.30, -.27, (1, 1, 1), .9), (-.20, -.15, SUN, .8)): glow(c, x + lx * s * w, y + ly * s, s * .15, col, .9 * a * g); c.arc(x + lx * s * w, y + ly * s, max(1.6, s * .010), 0, 2 * math.pi); fillc(c, (1, 1, 1), a)
    if beam > .01: glow(c, x + .02 * s * w, y - .36 * s, s * 1.5, rgb('FFF6D2'), beam); glow(c, x + .02 * s * w, y - .36 * s, s * .45, (1, 1, 1), beam)
def coast(c, y, t=0, x0=-60, x1=1140, s=1.0, a=1.0, seed=4, hz=None):
    """The shore far away: low hills and the lights of a small town, with their reflections. y: the horizon."""
    R = random.Random(seed); ph = [R.uniform(0, 6) for _ in range(3)]; c.new_path(); c.move_to(x0, y + 3)
    for i in range(49): u = i / 48; c.line_to(lerp(x0, x1, u), y - s * (30 + 34 * math.sin(u * 5 + ph[0]) + 16 * math.sin(u * 12 + ph[1])) * math.sin(math.pi * u) ** .5)
    c.line_to(x1, y + 3); c.close_path(); fillc(c, '0B0E36', a); m = (x0 + x1) / 2; w = (x1 - x0) * .36
    for i in range(34):
        x = m + R.gauss(0, .40) * w; yy = y - s * R.uniform(2, 26) * (1 - min(1, abs(x - m) / w) * .6); col = (SUN_L, SUN, rgb('FFB08A'), rgb('CFE2FF'))[i % 4]; k = a * (.70 + .30 * math.sin(t * R.uniform(2, 6) + i)); glow(c, x, yy, 20 * s, col, .8 * k); c.arc(x, yy, 3.0 * s, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .5), k)
        L = R.uniform(40, 150) * s; lgrad(c, 0, y + 4, 0, y + 4 + L, ((0, col, .42 * k), (1, col, 0))); c.rectangle(x - 2.6 * s, y + 4, 5.2 * s, L); c.fill()
def ruler(c, x, y0, y1, lab, k=1.0, col=SUN, size=76, side=1):
    """A measure between two heights, with its label beside it."""
    if k <= .02: return
    m, h = (y0 + y1) / 2, (y1 - y0) / 2 * k; [line(c, P, w, cc) for w, cc in ((30, INK), (13, col)) for P in ([(x, m - h), (x, m + h)], [(x - 28, m - h), (x + 28, m - h)], [(x - 28, m + h), (x + 28, m + h)])]; text(c, lab, x + side * 62, m + size * .36, size * min(1, k), PAPER, stroke=13, align='l' if side > 0 else 'r')
def cross_(c, x, y, s, k, w=1.0):
    if k > 0: q = max(.02, out_back(k / .2, 2)); [line(c, [(x - s * q, y - s * q * m), (x + s * q, y + s * q * m)], ww * s * w, col) for ww, col in ((.50, INK), (.28, rgb('F0283C'))) for m in (1, -1)]
def tick_(c, x, y, s, k):
    if k <= 0: return
    q = max(.02, out_back(k / .24, 2.2)); c.arc(x, y, s * q, 0, 2 * math.pi); fill_stroke(c, rgb('39C46D'), s * .18); line(c, [(x - s * .45 * q, y + s * .02), (x - s * .10 * q, y + s * .36 * q), (x + s * .48 * q, y - s * .36 * q)], s * .26 * q, PAPER)

# ---------- from straight above ----------
def topsea(c, t, z=1.0, rot=0.0, cx=CX, cy=1130, face_=0.0, boat=True, bird=True, lit=1.0, him=True, bs=300):
    """The dark sea from high up, the boat in the middle. face_: how much one can see of what is under it."""
    if 'top' not in _sea:
        S = 2700; s, q = surface(S, S); g = cairo.RadialGradient(S / 2, S / 2, 40, S / 2, S / 2, S * .62)
        for p_, col in ((0, '2A2F8C'), (.22, '1B2070'), (.55, '0E1249'), (1, '060826')): g.add_color_stop_rgb(p_, *rgb(col))
        q.set_source(g); q.paint(); R = random.Random(8)
        for i in range(520): x, y, L = R.uniform(0, S), R.uniform(0, S), R.uniform(30, 150); a = R.uniform(-.25, .25); q.new_path(); q.move_to(x, y); q.curve_to(x + L * .3, y - 12, x + L * .7, y - 12 + 30 * a, x + L, y + 40 * a); q.set_line_cap(cairo.LINE_CAP_ROUND); q.set_source_rgba(*rgb('8F92F0'), R.uniform(.05, .20)); q.set_line_width(R.uniform(2, 6)); q.stroke()
        for i in range(260): q.arc(R.uniform(0, S), R.uniform(0, S), R.uniform(1, 3.4), 0, 2 * math.pi); fillc(q, (1, 1, 1), R.uniform(.10, .5))
        _sea['top'] = s
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(z, z); c.set_source_surface(_sea['top'], -1350, -1350); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if face_ > .003:      # two far-apart eyes and a very wide mouth, under everything
        soft(c, 0, 90, 700, 620, (.01, .01, .07), min(1, 2.6 * face_)); [soft(c, k * 270, -120, 92, 74, rgb(EYE), face_) for k in (-1, 1)]
        c.new_path(); c.move_to(-430, 170); c.curve_to(-260, 330, 260, 330, 430, 170); c.set_source_rgba(*rgb('9AA4FF'), face_ * .55); c.set_line_width(16); c.stroke()
        for i in range(13): u = i / 12; x = lerp(-400, 400, u); y = 182 + 112 * math.sin(math.pi * u); poly(c, [(x - 20, y), (x + 20, y), (x, y + 70)]); fillc(c, rgb('C9D0FF'), face_ * .55)
    if boat: rings(c, 0, 0, t, 330, 3, .55, 2.6, .8); tophull(c, 0, 0, bs, .12, lit, him, t)
    if bird: topbird(c, -bs * .62, bs * .20, bs * .20, -.5, lit, t)
    c.restore()
def tophull(c, x, y, s, rot=0.0, lit=1.0, him=True, t=0.0):
    """The turned-over boat from above, bow to the right."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .022; c.new_path(); c.move_to(-.48, -.19); c.line_to(.12, -.20); c.curve_to(.34, -.18, .48, -.08, .54, 0); c.curve_to(.48, .08, .34, .18, .12, .20); c.line_to(-.48, .19); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, nt(CREAM, lit), lw); line(c, [(-.46, 0), (.50, 0)], .022, nt('A9A6CF', lit)); [line(c, [(-.46, k * .10), (.22, k * .10), (.40, k * .05)], .010, nt('A9A6CF', lit)) for k in (-1, 1)]; rr(c, -.60, -.045, .13, .09, .03); fill_stroke(c, nt('5B6394', lit), lw)
    if him:      # cap, shoulders, two mittens
        for k in (-1, 1): line(c, [(-.02, k * .09), (.07, k * .13)], .070, INK); line(c, [(-.02, k * .09), (.07, k * .13)], .044, nt(TEAL, lit)); c.arc(.085, k * .13, .030, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, lit), .012)
        oval(c, -.02, 0, .085, .150); fill_stroke(c, nt(VEST, lit), .016); c.new_path(); c.move_to(.02, -.07); c.curve_to(.12, -.08, .17, -.05, .17, 0); c.curve_to(.17, .05, .12, .08, .02, .07); c.close_path(); fill_stroke(c, nt(mix(EMBER, INK, .14), lit), .013); c.arc(0, 0, .083, 0, 2 * math.pi); fill_stroke(c, nt(EMBER, lit), .013); c.arc(0, 0, .013, 0, 2 * math.pi); fillc(c, nt('B8401F', lit))
    c.restore()
def topbird(c, x, y, s, rot=0.0, lit=1.0, t=0.0):
    """The heron from above: a grey drop with a long bill."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .055; c.new_path(); c.move_to(-.75, 0); c.curve_to(-.45, -.30, .10, -.34, .28, -.06); c.line_to(.28, .06); c.curve_to(.10, .34, -.45, .30, -.75, 0); c.close_path(); fill_stroke(c, nt(HB, lit), lw); line(c, [(-.6, 0), (.05, 0)], .05, nt(HD, lit)); poly(c, [(.46, -.07), (1.05, 0), (.46, .07)]); fill_stroke(c, nt(BILL, lit), lw * .8); oval(c, .38, 0, .17, .12); fill_stroke(c, nt(HL, lit), lw); [line(c, [(.30, k * .06), (.02, k * .11)], .05, nt(HN, lit)) for k in (-1, 1)]; c.restore()

# ---------- under water ----------
UW = {'dawn': ('FFCFA0', '6FA6B8', '2C4E86', '161A4E', '080824'), 'black': ('1B1F62', '10134A', '0A0B33', '060620', '030312')}
def under_(c, t, yl, tod='dawn', rays_=1.0, lx=620, y1=H):
    """Water from the surface line yl down."""
    P = UW[tod]; lgrad(c, 0, yl, 0, y1 + 200, tuple(zip((0, .10, .30, .62, 1), P))); c.rectangle(-400, yl, W + 800, H - yl + 600); c.fill()
    if rays_ > .02:
        for i in range(8): a = -.55 + i * .15 + .03 * math.sin(t * .6 + i * 1.7); x0 = lx + (i - 4) * 90; L_ = 900 + 150 * math.sin(i * 1.3); wd = 60 + 26 * math.sin(i * 2.3); al = rays_ * (.13 + .06 * math.sin(t * .8 + i * 2)); lgrad(c, 0, yl, 0, yl + L_, ((0, 'FFF0CC', al), (1, 'BFE0FF', 0))); poly(c, [(x0 - 30, yl), (x0 + 30, yl), (x0 + math.sin(a) * L_ + wd, yl + L_), (x0 + math.sin(a) * L_ - wd, yl + L_)]); c.fill()
def plankton(c, t, n=60, v=0.0, a=.7, seed=6, streak=0.0, box_=(0, 0, W, H)):
    """Points of light in the water. v: how fast the camera falls past them; streak: how long they are drawn out by that."""
    R = random.Random(seed); x0, y0, x1, y1 = box_
    for i in range(n): d = R.uniform(.35, 1.3); x = x0 + (R.uniform(0, x1 - x0) + t * R.uniform(-14, 14)) % (x1 - x0); y = y0 + (R.uniform(0, y1 - y0) - t * v * d) % (y1 - y0); r = 1.6 + 3.2 * d; col = mix(SPARK, (1, 1, 1), R.uniform(0, .6)); (line(c, [(x, y), (x, y + streak * d)], r * 1.4, col, a * R.uniform(.25, .8)) if streak > 2 else (c.arc(x, y, r, 0, 2 * math.pi), fillc(c, col, a * R.uniform(.25, 1))))
def stalk(c, P, w, lit=1.0, own=0.0):
    """The thing its legs really are: a rod of flesh along the points P, from thin to thick. own: how far its lower end has the colour of the one it belongs to."""
    n = len(P) - 1; A = (INK, nt('5E3C5A', lit), nt('A9785A', lit), nt('E9B98A', lit)); B = (rgb('8F7BFF'), rgb('2B1C55'), rgb('4A3486'), rgb('8F7BFF'))
    for j, k in enumerate((1.5, 1.0, .62, .18)):
        for i in range(n): u = own * ease(ramp(i / n, .45, .95)); ww = lerp(w[0], w[1], i / n) * (k if j else lerp(1.5, 1.28, u)); q = ww * .25 if j == 3 else 0; line(c, [(P[i][0] - q, P[i][1]), (P[i + 1][0] - q, P[i + 1][1])], ww, mix(A[j], B[j], u), 1 if j < 3 else .7)
def depth_hud(c, ft, t, y=214, a=1.0):
    """In place of the night clock: how far down we are."""
    rr(c, 84, y - 62, 912, 124, 62); c.set_source_rgba(*INK, .86 * a); c.fill(); s = f'{int(ft):,}'; text(c, s, 122, y + 25, 74, PAPER, align='l'); text(c, 'FEET', 134 + tw(s, 74), y + 25, 36, SUN, align='l'); x0, x1 = 470, 938; p = clamp(ft / 2000); c.set_line_cap(cairo.LINE_CAP_ROUND); line(c, [(x0, y), (x1, y)], 16, (1, 1, 1), .16); lgrad(c, x0, 0, x1, 0, ((0, '6FF3FF'), (.5, '4B50D8'), (1, '1A0B3A'))); c.set_line_width(16); c.move_to(x0, y); c.line_to(max(x0 + .1, lerp(x0, x1, p)), y); c.stroke(); torch(c, lerp(x0, x1, p), y, 70, math.pi / 2 * .9 + .2 * math.sin(t * 5), 1.0)
def monster(c, x, y, s, t=0, mouth=.3, look=(0, 0), blink=0.0, inner=0.0, knob=False):
    """A deep-sea angler, face to face, much wider than the frame. x, y: between the eyes; s: half the width of the face; mouth: 0 shut, 1 wide open; inner: light from something it has swallowed."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .022; rimc = rgb('8F7BFF'); body_, dk, lt = rgb('2B1C55'), rgb('170E36'), rgb('4A3486'); br = .010 * math.sin(t * 1.4); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); R = random.Random(12); m = mouth; my = .42; gape = .10 + .56 * m
    # fins, far back
    for k in (-1, 1):
        c.new_path(); c.move_to(k * .95, .10); c.curve_to(k * 1.35, -.05, k * 1.55, .20 + br * 3, k * 1.50, .42); c.curve_to(k * 1.35, .50, k * 1.15, .55, k * .98, .50); c.close_path(); fill_stroke(c, dk, lw, rimc)
    def skin(): c.new_path(); c.move_to(0, -.46 + br); c.curve_to(.36, -.48 + br, .80, -.34, 1.00, .02); c.curve_to(1.16, .34, 1.18, .70 + gape * .5, 1.02, 1.02 + gape * .7); c.curve_to(.80, 1.44 + gape * .7, .40, 1.62 + gape * .7, 0, 1.62 + gape * .7); c.curve_to(-.40, 1.62 + gape * .7, -.80, 1.44 + gape * .7, -1.02, 1.02 + gape * .7); c.curve_to(-1.18, .70 + gape * .5, -1.16, .34, -1.00, .02); c.curve_to(-.80, -.34, -.36, -.48 + br, 0, -.46 + br); c.close_path()
    glow(c, 0, .5, 1.9, rgb('5A3FD0'), .22); skin(); g = cairo.LinearGradient(0, -.5, 0, 1.9); g.add_color_stop_rgb(0, *lt); g.add_color_stop_rgb(.28, *body_); g.add_color_stop_rgb(1, *dk); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*rimc); c.set_line_width(lw * 1.2); c.stroke()
    c.save(); skin(); c.clip()
    for i in range(60): px, py = R.uniform(-1.1, 1.1), R.uniform(-.42, 1.9); q = R.uniform(.012, .042); c.arc(px, py, q, 0, 2 * math.pi); fillc(c, mix(body_, rimc, R.uniform(.12, .4)), .55); c.arc(px - q * .3, py - q * .3, q * .35, 0, 2 * math.pi); fillc(c, (1, 1, 1), .18)
    c.restore()
    if knob: c.new_path(); c.move_to(-.17, -.30 + br); c.curve_to(-.10, -.38, -.09, -.47, 0, -.47 + br); c.curve_to(.09, -.47, .10, -.38, .17, -.30 + br); c.set_source_rgb(*lt); c.fill_preserve(); c.set_source_rgb(*rimc); c.set_line_width(lw); c.stroke()
    # the mouth
    def lips(d=0): c.new_path(); c.move_to(-.95, my - .06); c.curve_to(-.60, my - .20 - .04 * m, .60, my - .20 - .04 * m, .95, my - .06); c.curve_to(.98, my + .06 + gape * .8, .55, my + .16 + gape * 1.30, 0, my + .16 + gape * 1.30); c.curve_to(-.55, my + .16 + gape * 1.30, -.98, my + .06 + gape * .8, -.95, my - .06); c.close_path()
    lips(); c.set_source_rgb(*rgb('07030F')); c.fill_preserve(); c.set_source_rgb(*rimc); c.set_line_width(lw * 3.4); c.stroke_preserve(); c.set_source_rgb(*mix(body_, (0, 0, 0), .35)); c.set_line_width(lw * 2.0); c.stroke(); c.save(); lips(); c.clip()
    if inner > .01: soft(c, .10, my + .10 + gape * .9, .75, .42, rgb('FFE9A0'), .85 * inner); soft(c, .10, my + .10 + gape * .9, .26, .16, (1, 1, .9), .9 * inner)
    lower = lambda u: my + .16 + gape * 1.30 - (abs(u) / .95) ** 2.4 * (.22 + gape * .95); upper = lambda u: my - .165 - .03 * m + (abs(u) / .95) ** 2.4 * .10
    for i in range(15): u = -.88 + i * 1.76 / 14 + R.uniform(-.018, .018); L_ = R.uniform(.20, .34) * (1 - .35 * abs(u)) * (.55 + .45 * min(1, m * 2)); w = R.uniform(.030, .046); yy = lower(u) + .06; c.new_path(); c.move_to(u - w, yy); c.curve_to(u - w * .7, yy - L_ * .5, u - w * .2 + .02 * u, yy - L_ * .9, u + .05 * u, yy - L_ - .03); c.curve_to(u + w * .5, yy - L_ * .8, u + w * .9, yy - L_ * .4, u + w, yy); c.line_to(u + w * 1.1, yy + .35); c.line_to(u - w * 1.1, yy + .35); c.close_path(); fill_stroke(c, mix(rgb('E9ECFF'), rgb('FFF0B8'), .7 * inner), lw * .7)
    for i in range(14): u = -.84 + i * 1.68 / 13 + R.uniform(-.018, .018); L_ = R.uniform(.14, .27) * (1 - .30 * abs(u)) * (.55 + .45 * min(1, m * 2)); w = R.uniform(.026, .040); yy = upper(u) - .05; c.new_path(); c.move_to(u - w, yy); c.curve_to(u - w * .7, yy + L_ * .5, u - w * .2, yy + L_ * .9, u + .03 * u, yy + L_ + .05); c.curve_to(u + w * .5, yy + L_ * .8, u + w * .9, yy + L_ * .4, u + w, yy); c.line_to(u + w, yy - .20); c.line_to(u - w, yy - .20); c.close_path(); fill_stroke(c, mix(rgb('F4F5FF'), rgb('FFF0B8'), .5 * inner), lw * .7)
    c.restore()
    # the eyes: the same yellow as the bird's
    for k in (-1, 1):
        ex, ey = k * .50, -.02 + br; glow(c, ex, ey, .62, rgb(EYE), .55 * (1 - blink)); c.arc(ex, ey, .200, 0, 2 * math.pi); fill_stroke(c, dk, lw * 1.6, rimc)
        if blink < .5: c.arc(ex, ey, .158, 0, 2 * math.pi); fill_stroke(c, rgb(EYE), lw, INK); c.arc(ex + .055 * look[0], ey + .055 * look[1], .062, 0, 2 * math.pi); fillc(c, INK); c.arc(ex + .055 * look[0] + .030, ey + .055 * look[1] - .034, .020, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        else: c.new_path(); c.move_to(ex - .15, ey); c.curve_to(ex - .07, ey + .07, ex + .07, ey + .07, ex + .15, ey); c.set_source_rgb(*rimc); c.set_line_width(lw * 1.6); c.stroke()
        c.new_path(); c.move_to(ex - k * .25, ey - .10); c.curve_to(ex - k * .10, ey - .26, ex + k * .12, ey - .25, ex + k * .25, ey - .12); c.line_to(ex + k * .22, ey - .20); c.curve_to(ex + k * .10, ey - .33, ex - k * .12, ey - .33, ex - k * .25, ey - .10); c.close_path(); fill_stroke(c, lt, lw, rimc)
    c.restore()

# ---------- more views of him, and signs ----------
def backv(c, x, y, r, t=0, hands=None, bends=(1, -1), lit=1.0, tilt=0.0):
    """Him from behind, waist up, in his life vest."""
    lw = r * .115; jac = nt(TEAL, lit); a = ((x - r * .86, y + r * 1.75), (x + r * .86, y + r * 1.75)); hands = hands or ((-1.0, 3.2), (1.0, 3.2))
    c.new_path(); c.move_to(x - r * 1.20, y + r * 9); c.curve_to(x - r * 1.24, y + r * 1.9, x - r * 1.04, y + r * 1.16, x, y + r * 1.02); c.curve_to(x + r * 1.04, y + r * 1.16, x + r * 1.24, y + r * 1.9, x + r * 1.20, y + r * 9); c.close_path(); fill_stroke(c, jac, lw)
    c.new_path(); c.move_to(x - r * .52, y + r * 1.06); c.line_to(x + r * .52, y + r * 1.06); c.curve_to(x + r * .90, y + r * 1.14, x + r * .98, y + r * 1.4, x + r * .98, y + r * 1.9); c.line_to(x + r * 1.12, y + r * 9.2); c.line_to(x - r * 1.12, y + r * 9.2); c.line_to(x - r * .98, y + r * 1.9); c.curve_to(x - r * .98, y + r * 1.4, x - r * .90, y + r * 1.14, x - r * .52, y + r * 1.06); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, nt(VEST, lit), lw)
    for yy in (2.05, 3.30, 4.75): rr(c, x - r * 1.10, y + r * yy, r * 2.20, r * .24, r * .04); fill_stroke(c, nt('3C4480', lit), r * .07)
    rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(jac, INK, .22), lw * .9); head(c, x, y, r, face=False, halo=False, tilt=tilt)
    for i in (0, 1): sleeve(c, a[i], (x + hands[i][0] * r, y + hands[i][1] * r), r, bends[i], jac, nt(EMBER, lit)) if hands[i] else None
def pill(c, s, x, y, size=62, k=1.0, col=INK, ink=PAPER, icon=None, a=.88):
    """A rounded label that pops in. icon(c, x, y): something small in front of the words."""
    if k <= .02: return
    w = tw(s, size) + size * (1.1 + (1.15 if icon else 0)); h = size * 1.55
    with Cam(c, max(.02, k), x, y): rr(c, x - w / 2, y - h / 2, w, h, h / 2); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(size * .09); c.stroke(); text(c, s, x + (size * .55 if icon else 0), y + size * .36, size, ink); icon(c, x - w / 2 + size * .95, y) if icon else None
def under_boat_shape(c, x, y, s, a, t=0, look=0):
    """What a careful eye can see in the water: two dim lights and something dark, much wider than the boat."""
    if a <= .003: return
    soft(c, x, y, s, s * .34, (.02, .0, .06), min(1, 2.2 * a)); [soft(c, x + k * s * .42, y - s * .03, s * .12, s * .055, rgb(EYE), a) for k in (-1, 1)]
def trails(c, cx, cy, t, k=1.0, a=1.0, n=150, seed=9, hz=800):
    """Hours of stars in one picture: arcs round the pole at cx, cy. k: how far they have turned."""
    R = random.Random(seed); c.save(); c.rectangle(-300, -300, W + 600, hz + 300); c.clip(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): r = 24 + 1250 * R.random() ** .75; a0 = R.uniform(0, 6.28); L = k * R.uniform(.55, 1.0); col = ((1, 1, 1), rgb('BFD0FF'), rgb('FFE3C0'))[i % 3]; c.new_path(); c.arc(cx, cy, r, a0, a0 + max(.004, L)); c.set_source_rgba(*col, a * R.uniform(.25, .9)); c.set_line_width(R.uniform(1.6, 4.2)); c.stroke()
    c.restore()
def starfish(c, x, y, s, rot=0.0, col='FF8A5C'):
    c.save(); c.translate(x, y); c.rotate(rot); c.new_path()
    for i in range(10): a = -math.pi / 2 + i * math.pi / 5; q = s * (1 if i % 2 == 0 else .46); c.line_to(math.cos(a) * q, math.sin(a) * q)
    c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb(col), s * .16); [(c.arc(math.cos(-math.pi / 2 + i * 1.2566) * s * .45, math.sin(-math.pi / 2 + i * 1.2566) * s * .45, s * .07, 0, 2 * math.pi), fillc(c, (1, 1, 1), .6)) for i in range(5)]; c.restore()
def crab(c, x, y, s, t=0, up=0.0):
    c.save(); c.translate(x + 4 * math.sin(t * 9), y); c.scale(s, s); lw = .07; col = rgb('FF5F4E'); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1):
        for i in range(3): line(c, [(k * .35, -.18), (k * (.68 + .08 * i), -.26 + .10 * i), (k * (.74 + .10 * i), .06)], .09, INK); line(c, [(k * .35, -.18), (k * (.68 + .08 * i), -.26 + .10 * i), (k * (.74 + .10 * i), .06)], .045, col)
        a = k * (.62 + .1 * math.sin(t * 6)); line(c, [(k * .38, -.36), (a, -.62 - .3 * up)], .12, INK); line(c, [(k * .38, -.36), (a, -.62 - .3 * up)], .06, col); c.arc(a, -.76 - .3 * up, .17, -math.pi * .30, math.pi * 1.30); c.line_to(a, -.76 - .3 * up); c.close_path(); fill_stroke(c, col, lw)
        line(c, [(k * .14, -.42), (k * .16, -.62)], .07, INK); c.arc(k * .16, -.66, .085, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw * .7); c.arc(k * .16 + .02, -.65, .035, 0, 2 * math.pi); fillc(c, INK)
    oval(c, 0, -.24, .46, .27); fill_stroke(c, col, lw); c.new_path(); c.arc(0, -.24, .16, .2 * math.pi, .8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.05); c.stroke(); c.restore()
