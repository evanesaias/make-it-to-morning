"""Set pieces for Night 21: rain, a country road that runs into water (from the driver's seat, from the side, from above and cut open), a windshield whose wipers really wipe the drops away, an old yellow car with a line of dried mud on its doors,
the car from inside (from the hood, the dashboard with the seat belt light and a radio but no GPS, the empty seat next to him with a belt that can go around somebody), a hilltop, the flooded valley by night and at sunrise, a used-car lot."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, ripples
from assets_ski import cross_, tick_, shake

CARC, CARL, CARD, MUD21, RUST = 'E0B44C', 'F6D27A', 'A87B2C', '7A5A3C', 'A8512E'
WAT, WATD, WATL = '123244', '071722', '2F6E84'
LAMPR = rgb('FF3B2E')
P21 = {
 'night': dict(sky=('040A14', '0A1C2A', '16384A', '23505C'), far='0C222E', mid='081822', road=('33424E', '141E28'), g=('16342F', '08161A'), line='E8B84A', w=('23505C', '0E2A38', '050F18')),
 'dawn': dict(sky=('5C7CC4', 'B492C8', 'FFB08C', 'FFE4AE'), far='8A7EAC', mid='5E5A88', road=('A8A0B4', '7E7690'), g=('9CC08A', '5E8C70'), line='F2C24E', w=('FFD9A8', 'D8A4AC', '7C86B8')),
}
_f21 = {}
# ---------------- rain ----------------
class Rain21:
    def __init__(s):
        s.sheets = []
        for seed, n, w, L_, al in ((1, 260, 2.2, 52, .34), (2, 110, 3.4, 96, .42), (3, 26, 6.5, 190, .30)):
            R = random.Random(seed); S = 1200; sf, c = surface(S, S, True); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for _ in range(n):
                x, y, q = R.uniform(0, S), R.uniform(0, S), L_ * R.uniform(.6, 1.3); c.set_source_rgba(.78, .92, 1, al * R.uniform(.5, 1)); c.set_line_width(w)
                for ox in (-S, 0, S):
                    for oy in (-S, 0, S): c.move_to(x + ox, y + oy); c.line_to(x + ox + q * .20, y + oy - q); c.stroke()
            p = cairo.SurfacePattern(sf); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); s.sheets.append(p)
    def draw(s, c, t, a=1.0, layers=(0, 1, 2), scale=1.0, v=1.0):
        for i in layers: q = (1500, 2300, 3400)[i] * v * t; P = 1200 * scale; c.save(); c.translate(-(q * .20) % P, q % P); c.scale(scale, scale); c.set_source(s.sheets[i]); c.paint_with_alpha(a); c.restore()
_R21 = None
def rain21(*a, **k):
    global _R21
    _R21 = _R21 or Rain21(); _R21.draw(*a, **k)
def lightning21(c, a): wash(c, (.80, .92, 1), a) if a > .01 else None
def drip21(c, x, y, r, a=.8): c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(.75, .90, 1, .20 * a); c.fill_preserve(); c.set_source_rgba(.88, .97, 1, .55 * a); c.set_line_width(max(1.2, r * .22)); c.stroke(); c.new_path(); c.arc(x - r * .3, y - r * .35, r * .22, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .9 * a); c.fill()

# ---------------- trees and signs ----------------
def bare21(c, x, y, s, col, seed=0, w=None):
    """A tree without leaves, as a shape. x, y: foot; s: height."""
    R = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def br(x0, y0, a, L_, w, n):
        x1, y1 = x0 + math.cos(a) * L_, y0 + math.sin(a) * L_; mx, my = (x0 + x1) / 2 + R.uniform(-1, 1) * L_ * .08, (y0 + y1) / 2; c.new_path(); c.move_to(x0, y0); c.curve_to(mx, my, mx, my, x1, y1); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        if n: [br(lerp(x0, x1, u), lerp(y0, y1, u), a + d * R.uniform(.35, .75), L_ * R.uniform(.52, .74), w * .60, n - 1) for u, d in ((1, -1), (1, 1), (.62, R.choice((-1, 1))))]
    br(x, y, -math.pi / 2 + R.uniform(-.06, .06), s * .40, w or s * .060, 4)
def speed21(c, x, y, s, lit=1.0, words=('SPEED', 'LIMIT', '45'), post=1.3, tilt=0.0):
    """A white road sign on its post. x, y: the middle of the board; s: width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); line(c, [(0, .5), (0, .62 + post)], .13, ink); line(c, [(0, .5), (0, .62 + post)], .07, q('9AA6B4')); rrect_(c, -.5, -.62, 1.0, 1.24, .07, q('F4F6F8'), .05, ink); rr(c, -.43, -.55, .86, 1.10, .05); c.set_source_rgb(*ink); c.set_line_width(.025); c.stroke(); text(c, words[0], 0, -.31, .225, ink); text(c, words[1], 0, -.08, .225, ink); text(c, words[2], 0, .42, .56, ink); c.restore()
def tadd21(c, x, y, s, lit=1.0, tilt=0.0, post=1.1, mud=0.0):
    """The real slogan: turn around, don't drown. x, y: the middle of the board; s: width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); [(line(c, [(d, .3), (d, .42 + post)], .070, ink), line(c, [(d, .3), (d, .42 + post)], .036, q('9AA6B4'))) for d in (-.30, .30)]; rrect_(c, -.54, -.40, 1.08, .80, .07, q('FFC93C'), .035, ink); rr(c, -.495, -.355, .99, .71, .05); c.set_source_rgb(*ink); c.set_line_width(.016); c.stroke(); text(c, 'TURN AROUND', 0, -.10, .146, ink); text(c, "DON'T DROWN", 0, .075, .146, ink); [(c.new_path(), c.move_to(-.36, .20 + .055 * j), [c.curve_to(-.36 + .12 * i + .03, .16 + .055 * j, -.36 + .12 * i + .09, .24 + .055 * j, -.36 + .12 * (i + 1), .20 + .055 * j) for i in range(6)], c.set_source_rgb(*ink), c.set_line_width(.018), c.stroke()) for j in (0, 1)]
    if mud > .02: c.save(); rr(c, -.54, -.40, 1.08, .80, .07); c.clip(); path(c, ('M', -.6, .42), ('L', -.6, .10), ('C', -.3, .02, .1, .22, .6, .02), ('L', .6, .42), 'Z'); fillc(c, q(MUD21), .75 * mud); c.restore()
    c.restore()

# ---------------- the road, from the driver's seat ----------------
VX21, VY21 = 540, 700
def hw21(y): return 14 + max(0, y - VY21) * .90
def road21(tod='night', w=1500, h=2300, seed=21, trees=True):
    """Sky, trees on both sides, a two-lane road to the horizon. Blit at (-210, -190): the vanishing point is then at (540, 700)."""
    key = ('road', tod, trees)
    if key in _f21: return _f21[key]
    P = P21[tod]; s, c = surface(w, h); R = random.Random(seed); hz = VY21 + 190; n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 10, w, h)
    for i in range(16): cy = R.uniform(120, hz - 200); cx = R.uniform(0, w); [soft(c, cx + 90 * j, cy + R.uniform(-16, 16), R.uniform(150, 260), R.uniform(36, 66), mix(rgb(P['sky'][0]), rgb(P['sky'][2]), R.uniform(.1, .7)), .35) for j in range(-2, 3)]
    for i in range(34): x = i * w / 33 + R.uniform(-20, 20); q = R.uniform(36, 90); oval(c, x, hz - q * .2, q * 1.1, q); fillc(c, mix(rgb(P['far']), rgb(P['sky'][-1]), R.uniform(.05, .30)))
    c.rectangle(0, hz, w, h); lgrad(c, 0, hz, 0, h, ((0, P['g'][0], 1), (.6, P['g'][1], 1), (1, P['g'][1], 1))); c.fill(); cx = VX21 + 210
    poly(c, [(cx - 14, hz), (cx + 14, hz), (cx + hw21(h - 190), h), (cx - hw21(h - 190), h)]); lgrad(c, 0, hz, 0, hz + 700, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill()
    for k in (-1, 1): poly(c, [(cx + k * 13, hz), (cx + k * 12, hz), (cx + k * hw21(h - 190) * .93, h), (cx + k * hw21(h - 190) * .955, h)]); fillc(c, 'E8EEF4', .55)
    for d0, d1 in ((-.030, -.010), (.010, .030)): poly(c, [(cx + d0 * 14, hz), (cx + d1 * 14, hz), (cx + d1 * hw21(h - 190), h), (cx + d0 * hw21(h - 190), h)]); fillc(c, P['line'], .85)
    if trees:
        for i in range(11):
            v = (i / 10) ** 1.7; y = hz + 6 + 240 * v; z = 200 + 720 * v
            for k in (-1, 1): bare21(c, cx + k * (70 + 640 * v + R.uniform(-20, 40)), y, z * R.uniform(.85, 1.15), mix(rgb(P['far']), rgb(P['mid']), .3 + .7 * v), seed + i * 7 + k, z * .045)
    _f21[key] = s; return s
def rings21(c, t, y0, y1, n=26, a=.5, x0=-60, x1=1140, seed=4, col=(.80, .94, 1)):
    """Where the rain hits water."""
    for i in range(n):
        per = .55 + .35 * ((i * .37) % 1); k = math.floor(t / per + i * .61); u = (t / per + i * .61) % 1; R = random.Random(seed * 1000 + i * 77 + k); v = R.random() ** 1.3; y = lerp(y0, y1, v); x = R.uniform(x0, x1); r = (10 + 46 * v) * (.25 + .75 * u); oval(c, x, y, r, r * .24); c.set_source_rgba(*col, a * (1 - u)); c.set_line_width(1.5 + 2.5 * v); c.stroke()
def headlight21(c, t, y=1010, a=1.0, w=420):
    """Two pools of light in front of the car."""
    f = a * (.94 + .06 * noise(t * 1.3)); [soft(c, VX21 + k * w * .42, y, w * .74, 250, (1, .90, .62), .42 * f) for k in (-1, 1)]; soft(c, VX21, y - 120, w * .8, 150, (1, .94, .74), .30 * f)
def flooded21(c, t, shore=930, tod='night', lights=1.0, a=1.0, ring=1.0):
    """Water over everything between the shore line and the horizon. The headlights lie on it."""
    P = P21[tod]; y0 = VY21 + 4; P_ = [(x, shore + 10 * math.sin(x / 90 + t * 1.1) + 7 * math.sin(x / 37 - t * 1.7)) for x in range(-220, W + 241, 20)]; c.save(); poly(c, [(-220, y0)] + P_ + [(W + 240, y0)]); c.clip(); lgrad(c, 0, y0, 0, shore, ((0, P['w'][0], a), (.35, P['w'][1], a), (1, P['w'][2], a))); c.paint()
    if lights > .02: [[soft(c, VX21 + k * 128 + 10 * math.sin(t * 3 + j * 1.4), y0 + 18 + (shore - y0) * j / 9, 70 + 16 * j, 7 + 1.5 * j, (1, .92, .66), .34 * lights * (1 - j / 14)) for j in range(9)] for k in (-1, 1)]
    for i in range(18): v = ((i * .618) % 1); y = lerp(y0 + 8, shore - 6, v); x = VX21 + math.sin(i * 2.4) * (240 + 520 * v); q = 30 + 90 * v; line(c, [(x - q + 12 * math.sin(t * 1.3 + i), y), (x + q + 12 * math.sin(t * 1.3 + i), y)], 2 + 3 * v, mix(rgb(P['w'][0]), (1, 1, 1), .35), .28)
    if ring > .02: rings21(c, t, y0 + 10, shore - 6, 30, .55 * ring)
    c.restore(); line(c, P_, 7, mix(rgb(P['w'][0]), (1, 1, 1), .55), .55 * a); line(c, [(x, y + 9) for x, y in P_], 4, (1, 1, 1), .16 * a)
def bgroad21(c, tod='night', dx=0, dy=0, trees=True): c.set_source_surface(road21(tod, trees=trees), -210 + dx, -190 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()

# ---------------- the windshield ----------------
PER21 = 1.10      # one wipe there and back
WPIV = ((250, 1190, 640), (742, 1190, 640))      # where the two wipers turn, and how long they are
TH0, TH1 = 2.96, 1.24                             # lying to the left; almost upright, a little to the right
def theta21(t): return lerp(TH0, TH1, .5 - .5 * math.cos(2 * math.pi * t / PER21))
_dr = None
def _drops():
    global _dr
    if _dr is None:
        R = random.Random(9); D = []
        for _ in range(430):
            x, y, r = R.uniform(-20, 1100), R.uniform(300, 1190), 2.5 + 7.5 * R.random() ** 2.4; best = None
            for px, py, L_ in WPIV:
                d = math.hypot(x - px, y - py); a = math.atan2(py - y, x - px)
                if 60 < d < L_ and TH1 < a < TH0: ph = math.acos(1 - 2 * (a - TH0) / (TH1 - TH0)) / (2 * math.pi) * PER21; best = (best or []) + [ph, PER21 - ph]
            D.append((x, y, r, best))
        _dr = D
    return _dr
def drops21(c, t, a=1.0, wipe=True, amount=1.0):
    """Drops on the glass. The wipers take away the ones they reach, and new ones come."""
    for i, (x, y, r, w) in enumerate(_drops()):
        if i > 430 * amount: break
        k = 1.0
        if w and wipe: age = min((t - p) % PER21 for p in w); k = clamp((age - .10 - .22 * ((i * .37) % 1)) / .30)
        if k > .05: drip21(c, x, y + (0 if w and wipe else (14 * t * r) % 60), r * k, a)
def wipers21(c, t, lit=.5, on=True):
    th = theta21(t) if on else TH0
    for px, py, L_ in WPIV: ex, ey = px + math.cos(th) * L_, py - math.sin(th) * L_; line(c, [(px, py), (lerp(px, ex, .55), lerp(py, ey, .55))], 21, mink(lit)); line(c, [(lerp(px, ex, .10), lerp(py, ey, .10)), (ex, ey)], 13, mix(mink(lit), (1, 1, 1), .10)); c.new_path(); c.arc(px, py, 20, 0, 2 * math.pi); fillc(c, mink(lit))
def hood21(c, lit=.55): path(c, ('M', -60, 1200), ('C', 120, 1118, 330, 1084, 560, 1082), ('C', 800, 1084, 1000, 1120, 1140, 1190), ('L', 1140, 1300), ('L', -60, 1300), 'Z'); fill_stroke(c, mt(CARC, lit), 14, mink(lit)); line(c, [(560, 1090), (560, 1200)], 9, mink(lit), .5); soft(c, 420, 1120, 260, 22, (1, 1, .9), .16)
def cockpit21(c, t, lamp=0.0, lit=.5, hands=True, turn=0.0, mirror=None, fog=0.0, eyes=(0, 0), mood='scared'):
    """The inside of the car from behind the wheel: roof, pillars, mirror (with him in it), dashboard, wheel. Draw the world, the rain and the drops first. lamp: the little red light."""
    ink = mink(lit); q = lambda v: mt(v, lit); inn = q('22303E'); c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-300, -300, W + 600, H + 600)
    def glass(): c.move_to(96, 330); c.line_to(1000, 330); c.curve_to(1050, 332, 1064, 380, 1074, 430); c.line_to(1140, 1180); c.curve_to(900, 1140, 240, 1140, -60, 1190); c.line_to(18, 430); c.curve_to(26, 370, 40, 332, 96, 330); c.close_path()
    glass(); fillc(c, inn); c.restore(); c.new_path(); glass(); c.set_source_rgb(*ink); c.set_line_width(22); c.stroke()
    if fog > .02: soft(c, 940, 760, 170, 210, (.86, .94, 1), .42 * fog)
    path(c, ('M', -60, 1196), ('C', 240, 1146, 900, 1146, 1140, 1186), ('L', 1140, H + 40), ('L', -60, H + 40), 'Z'); fill_stroke(c, q('1B2733'), 18, ink); path(c, ('M', 80, 1290), ('C', 170, 1200, 640, 1200, 730, 1290), ('L', 760, H + 40), ('L', 40, H + 40), 'Z'); fill_stroke(c, q('243444'), 14, ink)
    lamp21(c, 900, 1262, 74, lamp, lit)
    line(c, [(640, 318), (640, 356)], 34, ink); rrect_(c, 452, 344, 376, 138, 52, q('2A3846'), 18, ink); c.save(); rr(c, 470, 362, 340, 102, 38); c.clip(); c.set_source_rgb(*mt('3A5666', lit)); c.paint(); head(c, 640, 436, 104, mood=mood, look=eyes, halo=False); wash(c, (.03, .08, .14), .22); (wash(c, LAMPR, .20 * lamp) if lamp > .02 else None); poly(c, [(500, 350), (560, 350), (520, 480), (460, 480)]); fillc(c, (1, 1, 1), .14); c.restore()
    c.save(); c.translate(396, 1600); c.rotate(turn); [(c.new_path(), c.arc(0, 0, 318, 0, 2 * math.pi), c.set_source_rgb(*col), c.set_line_width(w), c.stroke()) for w, col in ((84, ink), (54, q('3A4C5C')))]; [(line(c, [(0, 0), (d * 300, 40)], 74, ink), line(c, [(0, 0), (d * 300, 40)], 46, q('33444F'))) for d in (-1, 1)]; c.new_path(); c.arc(0, 0, 92, 0, 2 * math.pi); fill_stroke(c, q('33444F'), 16, ink)
    c.restore()
    if hands:
        for k in (-1, 1): a = k * .80 + turn; hx, hy = 396 + math.sin(a) * 318, 1600 - math.cos(a) * 318; sleeve(c, (hx + k * 230, 2060), (hx, hy), 235, k, q(TEAL), q(EMBER))
def lamp21(c, x, y, s, on=1.0, lit=.5, word=True):
    """The seat belt light: somebody in a seat, with a belt. s: height of the lens."""
    ink = mink(lit); (glow(c, x, y, s * 2.6, LAMPR, .75 * on) if on > .02 else None); rrect_(c, x - s * .56, y - s * .56, s * 1.12, s * 1.12, s * .22, mix(mt('3A1A20', lit), mix(LAMPR, (0, 0, 0), .35), on), s * .10, ink); col = mix(mt('6A3038', lit), (1, .93, .86), on); c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(-.02, -.27, .115, 0, 2 * math.pi); fillc(c, col); line(c, [(-.02, -.06), (.02, .20)], .23, col); line(c, [(.02, .22), (.26, .24), (.30, .40)], .10, col); line(c, [(-.17, -.12), (.17, .16)], .055, mix(mt('3A1A20', lit), LAMPR, on)); c.restore()

# ---------------- the car from the hood: him, and a seat with nobody in it ----------------
def belt21(c, P, w, lit=.6, col='C9D2DC'): P = _sm(P); line(c, P, w * 1.42, mink(lit)); line(c, P, w, mt(col, lit)); line(c, P, w * .12, mink(lit), .35)
def _sm(P, n=9):
    if len(P) < 3: return list(P)
    Q = [P[0]] + list(P) + [P[-1]]; out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1:i + 3]
        for j in range(n): u = j / n; out.append(tuple(.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u * u + (3 * b - a - 3 * d + e) * u ** 3) for a, b, d, e in zip(p0, p1, p2, p3)))
    return out + [P[-1]]
def cabin21(c, t, him, lit=.62, lamp=0.0, belt=0.0, fog=0.0, tod='night', wipe=True, rainy=1.0, behind=None, wheel=True, him_xy=(768, 838, 150), wet=0.0):
    """Through the windshield from the hood. The empty seat is on the left, he is on the right. him(c, x, y, r) draws him. belt: 0 hangs at the pillar, 1 goes around somebody; fog: on the window of the empty seat."""
    P = P21[tod]; ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*mt('10212C', .5 if tod == 'night' else 1)); c.paint(); c.rectangle(-300, -300, W + 600, 1300); lgrad(c, 0, 200, 0, 900, ((0, P['sky'][0], 1), (1, P['sky'][-1], 1))); c.fill()
    # roof and body around the glass
    def glass(): c.move_to(150, 372); c.line_to(930, 372); c.curve_to(976, 374, 990, 420, 1000, 460); c.line_to(1090, 1150); c.curve_to(860, 1196, 220, 1196, -10, 1150); c.line_to(80, 460); c.curve_to(90, 420, 104, 374, 150, 372); c.close_path()
    path(c, ('M', 40, 330), ('C', 200, 300, 880, 300, 1040, 330), ('C', 1080, 420, 1130, 800, 1190, 1180), ('L', -110, 1180), ('C', -50, 800, 0, 420, 40, 330), 'Z'); fill_stroke(c, q(CARC), 22, ink); c.new_path(); glass(); c.save(); c.clip(); c.set_source_rgb(*q('16242F')); c.paint()
    # the back window and the two at the sides
    rrect_(c, 300, 430, 480, 190, 60, mix(rgb(P['sky'][-1]), rgb(P['sky'][1]), .4), 16, ink); (behind(c) if behind else None)
    for k, x0 in ((-1, 0), (1, W)):
        W_ = [(x0 + k * 40 if k > 0 else -40, 470), (x0 - k * -1 * 0 + (150 if k < 0 else -150), 470), (x0 + (128 if k < 0 else -128), 860), (x0 + (-60 if k < 0 else 60), 900)]; poly(c, W_); c.save(); c.clip_preserve(); lgrad(c, 0, 440, 0, 900, ((0, P['sky'][1], 1), (1, P['sky'][-1], 1))); c.paint()
        if k < 0 and fog > .02: soft(c, 80, 690, 130, 170, (.90, .97, 1), .75 * fog)
        c.restore(); poly(c, W_); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke()
    def seat(x):
        rrect_(c, x - 58, 640, 26, 90, 8, q('5C6B78'), 9, ink); rrect_(c, x + 32, 640, 26, 90, 8, q('5C6B78'), 9, ink); rrect_(c, x - 104, 540, 208, 132, 50, q('6E4A3E'), 18, ink); path(c, ('M', x - 150, 1200), ('C', x - 176, 960, x - 168, 780, x - 126, 712), ('C', x - 60, 690, x + 60, 690, x + 126, 712), ('C', x + 168, 780, x + 176, 960, x + 150, 1200), 'Z'); fill_stroke(c, q('7A5244'), 20, ink); [line(c, [(x + d, 730), (x + d * 1.2, 1180)], 8, ink, .35) for d in (-64, 0, 64)]
    seat(290); seat(768)
    if wet > .02: soft(c, 290, 1010, 150, 210, (.05, .10, .16), .5 * wet)
    if belt < .5: belt21(c, [(120, 620), (112, 800), (118, 980), (122, 1180)], 26, lit); rrect_(c, 96, 770, 40, 74, 8, q('DCE3EE'), 9, ink)
    else:
        g = [(126, 640), (196, 742), (268, 850), (352, 970), (424, 1096)]; [soft(c, x + 26, y + 34, 52, 40, (0, 0, 0), .30) for x, y in _sm(g, 4)]; belt21(c, g, 30, lit); belt21(c, [(136, 1150), (210, 1082), (320, 1070), (428, 1104)], 30, lit); rrect_(c, 404, 1076, 60, 84, 12, q('D8343C'), 10, ink)
    x, y, r = him_xy; him(c, x, y, r)
    if wheel: c.save(); c.translate(x, 1236); c.scale(1, .62); [(c.new_path(), c.arc(0, 0, 196, math.pi, 2 * math.pi), c.set_source_rgb(*col), c.set_line_width(w), c.stroke()) for w, col in ((62, ink), (36, q('3A4C5C')))]; c.restore(); [(c.new_path(), c.arc(x + k * 150, 1128, 44, 0, 2 * math.pi), fill_stroke(c, q(EMBER), 15, ink)) for k in (-1, 1)]
    path(c, ('M', -40, 1170), ('C', 240, 1118, 840, 1118, 1120, 1170), ('L', 1120, 1240), ('L', -40, 1240), 'Z'); fill_stroke(c, q('1B2733'), 14, ink)
    if lamp > .02: soft(c, 540, 1130, 430, 330, LAMPR, .22 * lamp); soft(c, 350, 900, 260, 300, LAMPR, .10 * lamp)
    if tod == 'night': wash(c, (.01, .04, .08), .10)
    c.restore(); glass(); c.set_source_rgb(*ink); c.set_line_width(24); c.stroke(); glass(); c.set_source_rgba(1, 1, 1, .10); c.set_line_width(8); c.stroke()
    # the glass itself, the wipers, the hood
    c.save(); glass(); c.clip(); poly(c, [(300, 340), (470, 340), (250, 1200), (60, 1200)]); fillc(c, (1, 1, 1), .055); poly(c, [(520, 340), (560, 340), (350, 1200), (310, 1200)]); fillc(c, (1, 1, 1), .05)
    if rainy > .02: c.save(); c.translate(W, 0); c.scale(-1, 1); drops21(c, t, .9 * rainy, wipe, rainy); c.restore()
    c.restore(); th = theta21(t) if wipe else TH0
    for px in (330, 836): ex, ey = px - math.cos(th) * 590, 1196 - math.sin(th) * 590; line(c, [(px, 1196), (lerp(px, ex, .5), lerp(1196, ey, .5))], 21, ink); line(c, [(px, 1196), (ex, ey)], 12, mix(ink, (1, 1, 1), .12))
    path(c, ('M', -160, 1190), ('C', 200, 1150, 880, 1150, 1240, 1190), ('L', 1300, H + 60), ('L', -220, H + 60), 'Z'); lgrad(c, 0, 1160, 0, H, ((0, mt(CARL, lit), 1), (.18, mt(CARC, lit), 1), (1, mt(CARD, lit), 1))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(22); c.stroke(); [line(c, [(540 + k * 300, 1190), (540 + k * 380, H + 40)], 12, ink, .45) for k in (-1, 1)]
def radio21(c, x, y, s, lit=.6, on=0.0):
    """An old radio with a cassette in it. It is off. x, y: middle; s: width."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); rrect_(c, -.5, -.20, 1.0, .40, .03, q('2A3642'), .020, ink); rrect_(c, -.25, -.145, .50, .105, .015, mix(q('14222B'), rgb('FFB84A'), .8 * on), .013, ink); [line(c, [(-.22 + .055 * i, -.115), (-.22 + .055 * i, -.085 - .018 * (i % 2 == 0))], .006, mix(q('3E525E'), INK, on)) for i in range(9)]; rrect_(c, -.25, .0, .50, .145, .015, q('0C151C'), .013, ink); rrect_(c, -.21, .028, .42, .10, .012, q('E8DCC4'), .010, ink); [(c.new_path(), c.arc(k * .09, .078, .026, 0, 2 * math.pi), fill_stroke(c, q('FFFFFF'), .010, ink)) for k in (-1, 1)]
    [(c.new_path(), c.arc(k * .375, .0, .085, 0, 2 * math.pi), fill_stroke(c, q('3E4C5A'), .018, ink), line(c, [(k * .375, 0), (k * .375 + .045 * math.cos(a), .045 * math.sin(a))], .018, q('DCE3EE'))) for k, a in ((-1, -2.2), (1, -.8))]; c.restore()
def dash21(c, t, lamp=0.0, lit=.62, k=1.0, empty=0.0):
    """The middle of the dashboard: gauge, the light, the radio. There is no other screen anywhere."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('1E2C38')); c.paint(); lgrad(c, 0, 200, 0, H, ((0, q('33475A'), 1), (.2, q('22323F'), 1), (1, q('0E1820'), 1))); c.paint(); c.rectangle(-500, -500, W + 1000, 840); fillc(c, q('0C1620')); line(c, [(-500, 346), (W + 500, 346)], 18, ink)
    x, y, r = 250, 700, 230; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, q('F2EBDC'), 26, ink); [line(c, [(x + math.cos(a) * r * .82, y + math.sin(a) * r * .82), (x + math.cos(a) * r * .66, y + math.sin(a) * r * .66)], 10, ink) for a in [2.36 + .2945 * i for i in range(17)]]; [text(c, str(20 * i), x + math.cos(2.36 + .785 * i) * r * .48, y + math.sin(2.36 + .785 * i) * r * .48 + 15, 42, ink) for i in range(7)]; line(c, [(x, y), (x + math.cos(2.36) * r * .7, y + math.sin(2.36) * r * .7)], 16, q('E8475F')); c.new_path(); c.arc(x, y, 26, 0, 2 * math.pi); fillc(c, ink)
    lamp21(c, 742, 660, 300, lamp, lit); text(c, 'PASSENGER', 742, 896, 62, mix(q('5A6A78'), rgb('FFB0A4'), lamp)); radio21(c, 640, 1130, 720, lit)
    if lamp > .02: soft(c, 742, 660, 700, 620, LAMPR, .14 * lamp)

# ---------------- the seat next to him ----------------
def seat21(c, t, lit=.66, belt=1.0, body=1.0, fog=0.0, tod='night', wet=0.0, breathe=1.0, rainy=1.0, light=0.0, drip=0.0, slot=True):
    """What he sees when he turns his head: the passenger's seat from the side, its window behind it. belt: 0 hangs at the pillar, 1 fastened. body: 1 it goes around somebody, 0 it has gone slack."""
    P = P21[tod]; ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('2A3A46')); c.paint(); lgrad(c, 0, 0, 0, H, ((0, q('3A4E5C'), 1), (.55, q('24343F'), 1), (1, q('101A22'), 1))); c.paint(); br = breathe * math.sin(t * 1.7)
    # the window
    def pane(): path(c, ('M', -60, 420), ('C', 120, 330, 420, 318, 760, 318), ('C', 820, 318, 836, 350, 836, 400), ('L', 836, 900), ('C', 836, 940, 810, 950, 770, 950), ('L', -60, 950), 'Z')
    pane(); c.save(); c.clip(); lgrad(c, 0, 300, 0, 950, ((0, P['sky'][0], 1), (.5, P['sky'][1], 1), (1, P['sky'][-1], 1))); c.paint(); [bare21(c, x, 990, h, mix(rgb(P['far']), rgb(P['mid']), .5), i + 3) for i, (x, h) in enumerate(((40, 520), (270, 420), (520, 560), (760, 470)))]
    if tod == 'dawn': soft(c, 250, 700, 620, 420, (1, .90, .62), .75 * max(.4, light)); c.new_path(); c.arc(250, 700, 62, 0, 2 * math.pi); fillc(c, 'FFF9E2')
    if rainy > .02:
        rain21(c, t, .7 * rainy, (0, 1)); R = random.Random(6); [drip21(c, R.uniform(-20, 830), 320 + (R.uniform(0, 640) + t * R.uniform(6, 60)) % 640, R.uniform(3, 9), rainy) for _ in range(120)]
    elif tod == 'dawn': R = random.Random(6); [drip21(c, R.uniform(-20, 830), R.uniform(330, 940), R.uniform(3, 9), .55) for _ in range(70)]
    if fog > .02: soft(c, 380, 640, 250, 220, (.90, .97, 1), .92 * fog); soft(c, 340, 620, 150, 120, (1, 1, 1), .55 * fog)
    c.restore(); pane(); c.set_source_rgb(*ink); c.set_line_width(34); c.stroke(); pane(); c.set_source_rgb(*q('566A7A')); c.set_line_width(12); c.stroke()
    c.rectangle(-60, 968, W + 120, 1000); lgrad(c, 0, 968, 0, H, ((0, q('4A3A38'), 1), (.4, q('382C30'), 1), (1, q('141A20'), 1))); c.fill(); line(c, [(-60, 968), (840, 968)], 16, ink); rrect_(c, 70, 1040, 250, 60, 28, q('2A3A46'), 13, ink)
    # the back of the seat, the head rest, the cushion
    rrect_(c, 850, 470, 40, 130, 12, q('8A98A4'), 12, ink); path(c, ('M', 742, 330), ('C', 800, 300, 900, 306, 940, 346), ('C', 972, 390, 960, 480, 930, 516), ('C', 880, 540, 790, 536, 752, 500), ('C', 716, 460, 712, 366, 742, 330), 'Z'); fill_stroke(c, q('8A5C4C'), 22, ink)
    path(c, ('M', 740, 1420), ('C', 690, 1160, 700, 820, 742, 600), ('C', 790, 540, 940, 540, 1010, 600), ('C', 1090, 860, 1120, 1200, 1140, 1460), 'Z'); fill_stroke(c, q('7A5244'), 24, ink); [line(c, [(x0, 640), (x0 - 20, 1000), (x0 + 6, 1330)], 10, ink, .30) for x0 in (840, 930)]
    path(c, ('M', 70, 1330), ('C', 60, 1230, 130, 1196, 240, 1200), ('C', 480, 1210, 660, 1240, 800, 1290), ('L', 1140, 1380), ('L', 1140, 1640), ('L', 150, 1640), ('C', 80, 1620, 78, 1440, 70, 1330), 'Z'); fill_stroke(c, q('7A5244'), 24, ink); [line(c, [(x0, 1224), (x0 - 30, 1420), (x0 - 20, 1620)], 10, ink, .28) for x0 in (330, 520)]
    if wet > .02: soft(c, 520, 1270, 420, 110, (.04, .09, .15), .62 * wet); soft(c, 800, 960, 120, 330, (.04, .09, .15), .50 * wet); [(c.new_path(), c.move_to(x, y - 13 * k), c.curve_to(x + 11 * k, y + 3, x + 9 * k, y + 14 * k, x, y + 14 * k), c.curve_to(x - 9 * k, y + 14 * k, x - 11 * k, y + 3, x, y - 13 * k), c.set_source_rgba(.70, .92, 1, .9 * wet), c.fill()) for x, y, k in [(lerp(120, 330, i / 3), 1352 + ((t * 260 + i * 170) % 420) * drip, 1.0) for i in range(4)] if drip > 0]
    if body > .02 and belt > .5: soft(c, 640, 1262, 250, 50, (.02, .04, .08), .40 * body); soft(c, 770, 900, 70, 260, (.02, .04, .08), .28 * body)      # a dent where somebody sits
    if light > .02: poly(c, [(-60, 420), (760, 330), (1140, 1200), (300, 1640)]); lgrad(c, 0, 400, 700, 1400, ((0, rgb('FFE9B0'), .30 * light), (1, rgb('FFE9B0'), .02))); c.fill()
    # the belt
    if belt < .5: belt21(c, [(1010, 420), (1022, 700), (1016, 1000), (1024, 1400)], 40, lit); rrect_(c, 990, 830, 64, 112, 12, q('DCE3EE'), 13, ink); (rrect_(c, 560, 1168, 92, 128, 18, q('D8343C'), 15, ink), rrect_(c, 584, 1196, 44, 22, 8, q('5A1C22'), 6, ink)) if slot else None
    else:
        k = body; A = [(1004, 430), (lerp(930, 850, k), lerp(610, 590, k)), (lerp(800, 640 - 10 * br, k), lerp(860, 742, k)), (lerp(742, 540 - 16 * br, k), lerp(1080, 930, k)), (lerp(690, 560 - 8 * br, k), lerp(1210, 1080, k)), (606, 1206)]; sag = 26 * (1 - k)
        G = [(1090, 1330), (lerp(900, 850, k), lerp(1316, 1230, k)), (lerp(740, 700 - 4 * br, k), lerp(1290 + sag, 1128, k)), (606, 1214)]; belt21(c, G, 42, lit); belt21(c, A, 42, lit); rrect_(c, 560, 1176, 94, 134, 18, q('D8343C'), 15, ink); rrect_(c, 582, 1160, 50, 40, 8, q('DCE3EE'), 9, ink)
    if tod == 'night': wash(c, (.01, .04, .08), .12)
def buckle21(c, t, k=0.0, press=0.0, lit=.72):
    """Close. k: how far the tongue has gone in (1: click)."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('7A5244')); c.paint(); lgrad(c, 0, 0, 0, H, ((0, q('8A6050'), 1), (1, q('4A3230'), 1))); c.paint(); [line(c, [(x, -20), (x + 60, H + 20)], 14, ink, .22) for x in (120, 420, 760, 1040)]; y = lerp(-250, 0, k); belt21(c, [(980, 160 + y), (760, 330 + y), (560, 520 + y)], 150, lit); c.save(); c.translate(520, 610 + y); c.rotate(.12); rrect_(c, -150, -120, 300, 130, 26, q('DCE3EE'), 24, ink); rrect_(c, -104, -92, 208, 36, 14, q('5C6B78'), 12, ink); rrect_(c, -78, -8, 156, 190, 16, q('DCE3EE'), 22, ink); rrect_(c, -40, 70, 80, 50, 12, q('5C6B78'), 12, ink); c.restore(); rrect_(c, 330, 790, 400, 620, 60, q('2A3642'), 28, ink); rrect_(c, 372, 832, 316, 330, 40, q('E8343E' if press < .5 else 'B8242E'), 22, ink); text(c, 'PRESS', 530, 1026, 104, q('FFE4DC')); rrect_(c, 396, 776, 268, 34, 12, q('0C141A'), 12, ink)

# ---------------- the car from outside ----------------
def car21(c, x, y, s, t=0.0, lit=.7, lights=1.0, face=1, driver=None, tilt=0.0, mud=1.0, beam=1.0, brake=0.0, who=None, price=None, roll=0.0, inside_=0.0):
    """An old sedan, square and yellow, with a line of mud all around it at the height of the door handles. x, y: ground under the middle; s: length. driver: the face of the driver as a dict; who(c, x, y, r): somebody on the other seat."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(tilt); k = s / 1000; c.scale(k, k); c.translate(-500, 0); lw = 15; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if beam * lights > .02: g = cairo.LinearGradient(985, 0, 1900, 0); g.add_color_stop_rgba(0, 1, .93, .66, .60 * lights * beam); g.add_color_stop_rgba(1, 1, .9, .6, 0); c.set_source(g); c.move_to(985, -262); c.line_to(1950, -400); c.line_to(1950, 90); c.line_to(985, -196); c.close_path(); c.fill()
    [(c.new_path(), c.arc(wx, -88, 104, 0, 2 * math.pi), fillc(c, ink)) for wx in (214, 792)]
    def body(): path(c, ('M', 14, -118), ('L', 14, -292), ('C', 14, -312, 30, -322, 60, -324), ('L', 176, -330), ('L', 262, -478), ('C', 272, -494, 286, -500, 306, -500), ('L', 604, -500), ('C', 624, -500, 638, -492, 652, -476), ('L', 742, -332), ('L', 958, -312), ('C', 984, -308, 992, -296, 992, -274), ('L', 992, -118), 'Z')
    body(); fill_stroke(c, q(CARC), lw, ink); c.save(); body(); c.clip(); c.rectangle(0, -508, 1000, 40); fillc(c, q(CARL), .8); c.rectangle(0, -330, 1000, 16); fillc(c, q(CARL), .6)
    if mud > .02: P = [(xx, -214 + 7 * math.sin(xx / 33) + 5 * math.sin(xx / 13)) for xx in range(0, 1001, 10)]; poly(c, P + [(1000, 0), (0, 0)]); fillc(c, q(MUD21), .62 * mud); line(c, P, 7, q('5A3F28'), .75 * mud); R = random.Random(3); [(oval(c, R.uniform(20, 980), R.uniform(-205, -130), R.uniform(5, 16), R.uniform(3, 8)), fillc(c, q('5A3F28'), .4 * mud)) for _ in range(26)]
    [(oval(c, a, b, r1, r2), fillc(c, q(RUST), .75)) for a, b, r1, r2 in ((60, -300, 26, 9), (690, -318, 30, 7), (948, -150, 22, 14))]; c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    glassc = mix(q('1C3040'), rgb('FFD98A'), .75 * inside_)
    for pts in (((206, -338), (278, -462), (436, -462), (436, -338)), ((466, -338), (466, -462), (606, -462), (690, -338))):
        poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, glassc, lw * .9, ink)
    if driver is not None: c.save(); poly(c, ((466, -338), (466, -462), (606, -462), (690, -338))); c.clip(); (who(c, 610, -384, 40) if who else None); head(c, 540, -376, 46, lw=7, **driver); c.restore()
    line(c, [(451, -332), (451, -126)], 9, ink); line(c, [(716, -326), (716, -170)], 9, ink); [rrect_(c, hx, -300, 62, 17, 8, q('DCE3EE'), 6, ink) for hx in (366, 624)]; rrect_(c, -22, -166, 74, 40, 14, q('B9C4D0'), 10, ink); rrect_(c, 954, -166, 74, 40, 14, q('B9C4D0'), 10, ink)
    for wx in (214, 792): c.new_path(); c.arc(wx, -88, 84, 0, 2 * math.pi); fill_stroke(c, q('2A2F3A'), 13, ink); c.new_path(); c.arc(wx, -88, 42, 0, 2 * math.pi); fill_stroke(c, q('C9D2DC'), 10, ink); [line(c, [(wx + 12 * math.cos(roll + a), -88 + 12 * math.sin(roll + a)), (wx + 32 * math.cos(roll + a), -88 + 32 * math.sin(roll + a))], 8, ink) for a in (0, 1.257, 2.513, 3.77, 5.027)]
    rrect_(c, 950, -286, 40, 64, 10, mix(q('9AA6B4'), rgb('FFF3C4'), lights), 10, ink); (glow(c, 984, -254, 180, (1, .95, .75), .85 * lights) if lights > .02 else None); rrect_(c, 16, -288, 30, 66, 8, mix(q('7E2338'), rgb('FF4A4A'), max(.5 * lights, brake)), 10, ink); (glow(c, 26, -254, 190, rgb('FF3B30'), .75 * max(.4 * lights, brake)) if lights > .02 or brake > .02 else None)
    if price: c.save(); c.translate(560, -560); c.rotate(-.04); rrect_(c, -150, -66, 300, 118, 14, rgb('FFFDF0'), 13, INK); text(c, price, 0, 28, 104, rgb('E8343E')); c.restore()
    c.restore()
def cartop21(c, x, y, s, rot=0.0, lit=.75, lights=1.0, brake=0.0):
    """From straight above, driving up the picture. s: length."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if lights > .02:
        for k in (-1, 1): g = cairo.LinearGradient(0, -.48, 0, -1.7); g.add_color_stop_rgba(0, 1, .94, .70, .55 * lights); g.add_color_stop_rgba(1, 1, .92, .66, 0); c.set_source(g); c.move_to(k * .14, -.48); c.line_to(k * .14 - .34, -1.7); c.line_to(k * .14 + .34, -1.7); c.close_path(); c.fill()
    [rrect_(c, kx * .235 - .035, ky, .07, .17, .02, q('20242E'), .012, ink) for kx in (-1, 1) for ky in (-.36, .20)]; rr(c, -.235, -.50, .47, 1.0, .09); fill_stroke(c, q(CARC), .020, ink); path(c, ('M', -.19, -.20), ('C', -.12, -.25, .12, -.25, .19, -.20), ('L', .165, -.08), ('L', -.165, -.08), 'Z'); fill_stroke(c, q('1C3040'), .014, ink); rrect_(c, -.165, -.07, .33, .30, .04, q(CARL), .014, ink); path(c, ('M', -.165, .245), ('L', .165, .245), ('L', .18, .33), ('L', -.18, .33), 'Z'); fill_stroke(c, q('1C3040'), .014, ink); [rrect_(c, k * .15 - .055, -.505, .11, .035, .012, mix(q('9AA6B4'), rgb('FFF3C4'), lights), .010, ink) for k in (-1, 1)]; [rrect_(c, k * .16 - .05, .475, .10, .03, .010, mix(q('7E2338'), rgb('FF4A4A'), max(.6 * lights, brake)), .010, ink) for k in (-1, 1)]; [glow(c, k * .16, .50, .16, rgb('FF3B30'), .6 * max(.5 * lights, brake)) for k in (-1, 1)]; c.restore()

# ---------------- the same country, seen across the road ----------------
def across21(tod='night', w=1900, h=2300, seed=12, gy=1190):
    """Sky, a line of trees, a field. Blit at (-210, -190): the ground is then at gy - 190 = 1000."""
    key = ('across', tod)
    if key in _f21: return _f21[key]
    P = P21[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, gy, w, h)
    for i in range(16): cy = R.uniform(120, gy - 460); cx = R.uniform(0, w); [soft(c, cx + 90 * j, cy + R.uniform(-16, 16), R.uniform(150, 260), R.uniform(36, 66), mix(rgb(P['sky'][0]), rgb(P['sky'][2]), R.uniform(.1, .7)), .35) for j in range(-2, 3)]
    for i in range(40): x = i * w / 39 + R.uniform(-20, 20); q = R.uniform(50, 120); oval(c, x, gy - 30 - q * .2, q * 1.1, q); fillc(c, mix(rgb(P['far']), rgb(P['sky'][-1]), R.uniform(.05, .30)))
    for i in range(13): bare21(c, 40 + i * 150 + R.uniform(-40, 40), gy + 10, R.uniform(420, 760), mix(rgb(P['far']), rgb(P['mid']), R.uniform(.4, 1)), seed + i, 26)
    c.rectangle(0, gy, w, h); lgrad(c, 0, gy, 0, h, ((0, P['g'][0], 1), (.5, P['g'][1], 1), (1, P['g'][1], 1))); c.fill(); _f21[key] = s; return s
def bacross21(c, tod='night', dx=0, dy=0): c.set_source_surface(across21(tod), -210 + dx, -190 + dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
def shoreside21(c, t, x0=640, y=1172, tod='night', lights=1.0, road=1150):
    """The road from the left, and where it stops being one."""
    P = P21[tod]; c.rectangle(-300, road, W + 600, 1400); lgrad(c, 0, road, 0, road + 700, ((0, P['road'][0], 1), (1, P['road'][1], 1))); c.fill(); line(c, [(-300, road + 4), (W + 300, road + 4)], 9, rgb('E8EEF4'), .55); [line(c, [(x, road + 92), (x + 110, road + 92)], 15, rgb(P['line']), .9) for x in range(-280, W + 300, 200)]
    P_ = [(x0 + 16 * math.sin(v * 9 + t * 1.3) + 70 * v + 60 * v * v, y + 330 * v) for v in [i / 12 for i in range(40)]]; poly(c, [(W + 320, y - 8)] + [(x0 - 10, y - 8)] + P_ + [(W + 320, y + 1100)]); lgrad(c, 0, y, 0, y + 700, ((0, P['w'][0], 1), (.4, P['w'][1], 1), (1, P['w'][2], 1))); c.fill(); line(c, [(x0 - 10, y - 8)] + P_, 8, mix(rgb(P['w'][0]), (1, 1, 1), .55), .6)
    if lights > .02: [soft(c, x0 + 190 + 60 * j, y + 30 + 8 * j, 150, 10, (1, .92, .66), .34 * lights * (1 - j / 8)) for j in range(6)]
    c.save(); c.rectangle(x0 + 30, y - 4, W, 330); c.clip(); rings21(c, t, y + 8, y + 320, 24, .55, x0, W + 60); c.restore()

# ---------------- cut open ----------------
def cutroad21(c, t, kind='dip', wl=1010, lit=.8, tod='night', ask=0.0, sign=True, fish=True):
    """The road from the side, with the ground cut away. dip: it goes down under the water; hole: under the puddle there is nothing. Look down with a Cam."""
    P = P21[tod]; bacross21(c, tod, 0, 0); q = lambda v: mt(v, lit); ink = mink(lit); earth = lambda: lgrad(c, 0, 1000, 0, 2300, ((0, q('6A4A38'), 1), (.4, q('4A3230'), 1), (1, q('1E1820'), 1)))
    if kind == 'dip': G = [(-300, 1000), (330, 1000), (430, 1012), (560, 1130), (700, 1330), (840, 1440), (1000, 1480), (1500, 1490)]
    else: G = [(-300, 1000), (350, 1000)]
    if kind == 'dip':
        S_ = _sm(G, 12); poly(c, S_ + [(1500, 3200), (-300, 3200)]); earth(); c.fill(); poly(c, [(390, wl)] + [p for p in S_ if p[0] > 390 and p[1] > wl] + [(1500, wl)]); lgrad(c, 0, wl, 0, 1500, ((0, WATL, .80), (.35, WAT, .90), (1, WATD, .96))); c.fill(); line(c, S_, 40, ink); line(c, S_, 24, q('3A4656')); line(c, S_, 4, q('E8B84A'), .8)
    else:
        poly(c, [(-300, 1000), (W + 500, 1000), (W + 500, 3200), (-300, 3200)]); earth(); c.fill()
        H_ = _sm([(372, 1040), (300, 1180), (330, 1420), (250, 1660), (420, 1900), (660, 1960), (880, 1880), (960, 1640), (870, 1420), (930, 1190), (842, 1040)], 10); poly(c, H_); lgrad(c, 0, 1000, 0, 1960, ((0, WATL, 1), (.3, WAT, 1), (1, '030A10', 1))); c.fill(); poly(c, [(372, 1006), (842, 1006), (842, 1060), (372, 1060)]); fillc(c, WATL); poly(c, H_, False); c.set_source_rgb(*ink); c.set_line_width(16); c.stroke()
        for x0, x1 in ((-300, 366), (850, W + 500)): rrect_(c, x0, 984, x1 - x0, 62, 8, q('3A4656'), 15, ink); line(c, [(x0 + 10, 992), (x1 - 10, 992)], 5, q('E8B84A'), .8)
        for sx, sy, sa, sw_ in ((470, 1560, .5, 150), (720, 1720, -.7, 190), (560, 1840, .15, 130)): c.save(); c.translate(sx, sy); c.rotate(sa); rrect_(c, -sw_ / 2, -26, sw_, 52, 6, q('3A4656'), 13, ink); line(c, [(-sw_ / 2 + 12, -18), (sw_ / 2 - 12, -18)], 5, q('E8B84A'), .7); c.restore()
        [(c.new_path(), c.arc(bx + 8 * math.sin(t * 2 + i), 1900 - ((t * 90 + i * 137) % 860), 6 + 4 * (i % 3), 0, 2 * math.pi), c.set_source_rgba(.75, .95, 1, .5), c.set_line_width(3.5), c.stroke()) for i, bx in enumerate((430, 520, 610, 700, 780, 480, 660))]
        poly(c, [(352, 990 + 0), (420, 984), (800, 984), (862, 990), (842, 1012), (372, 1012)]); fillc(c, mix(rgb(WATL), (1, 1, 1), .22)); rings21(c, t, 986, 1002, 6, .6, 400, 820)
    if kind == 'dip':
        line(c, [(x, wl + 3 * math.sin(x / 40 + t * 2)) for x in range(400, 1500, 20)], 8, mix(rgb(WATL), (1, 1, 1), .6), .9); rings21(c, t, wl - 2, wl + 6, 9, .5, 430, 1140)
        if sign: speed21(c, 868, wl - 8, 150, lit, post=2.35)
        if sign: c.save(); poly(c, [(390, wl)] + [p for p in _sm(G, 12) if p[0] > 390 and p[1] > wl] + [(1500, wl)]); c.clip(); wash(c, rgb(WAT), .45); c.restore()
        if fish: x = 1000 + 50 * math.sin(t * .8); f = 1 if math.cos(t * .8) > 0 else -1; c.save(); c.translate(x, 1236); c.scale(f, 1); path(c, ('M', 40, 0), ('C', 16, -30, -26, -26, -46, 0), ('C', -26, 26, 16, 30, 40, 0), 'Z'); fill_stroke(c, q('8FB4C0'), 8, ink); poly(c, [(-40, 0), (-72, -24), (-72, 24)]); fill_stroke(c, q('8FB4C0'), 8, ink); c.new_path(); c.arc(20, -7, 5, 0, 2 * math.pi); fillc(c, ink); c.restore()
def depth21(c, x, y0, y1, n=7, k=1.0, lit=1.0):
    """Feet, counted downwards."""
    yy = lerp(y0, y1, k); line(c, [(x, y0), (x, yy)], 30, INK); line(c, [(x, y0), (x, yy)], 14, PAPER)
    for i in range(1, n + 1):
        y = lerp(y0, y1, i / n)
        if y <= yy + 2: a = out_back(clamp((yy - y) / 26 + .2), 1.6); line(c, [(x - 34 * a, y), (x + 34 * a, y)], 26, INK); line(c, [(x - 34 * a, y), (x + 34 * a, y)], 11, PAPER); text(c, f'{i} FT', x + 58, y + 22, 58 * a, SUN_L if i < n else EMBER, stroke=9, align='l')

# ---------------- driver's education ----------------
def poster21(c, t, u, rise=0.0, go=0.0, lab=0.0):
    """A page from an old driving manual: what one foot of water does. rise: the water; go: how far the car has gone."""
    c.set_source_rgb(*rgb('F2E4C4')); c.paint(); R = random.Random(8); [(oval(c, R.uniform(0, W), R.uniform(0, H), R.uniform(30, 160), R.uniform(20, 90)), fillc(c, 'E2CFA4', .25)) for _ in range(16)]; rr(c, 46, 300, 988, 900, 22); c.set_source_rgb(*rgb('2A4A5C')); c.set_line_width(12); c.stroke(); rr(c, 66, 320, 948, 860, 14); c.set_source_rgb(*rgb('2A4A5C')); c.set_line_width(4); c.stroke()
    c.save(); rr(c, 70, 324, 940, 852, 12); c.clip(); c.rectangle(0, 300, W, 800); lgrad(c, 0, 324, 0, 1040, ((0, 'F6EBD0', 1), (1, 'CFE0D8', 1))); c.fill(); [line(c, [(120 + 190 * i, 1040), (120 + 190 * i, 830 - 40 * (i % 2))], 12, rgb('7FA0A0')) for i in range(6)]; [(oval(c, 120 + 190 * i, 800 - 40 * (i % 2), 66, 84), fillc(c, '9FBDB4')) for i in range(6)]; c.rectangle(0, 1040, W, 200); fillc(c, '6A7480'); line(c, [(0, 1046), (W, 1046)], 8, rgb('2A3A48')); [line(c, [(x, 1110), (x + 90, 1110)], 14, rgb('F2C24E')) for x in range(-40, W, 170)]
    wl = lerp(1060, 966, rise); x = 580 + 760 * go ** 1.6; b = 9 * math.sin(t * 6) * (rise > .8); car21(c, x, 1056 - 34 * rise * (.4 + .6 * clamp(go * 6)) + b, 560, t, 1.0, 0, 1, dict(mood='calm' if rise < .7 else 'shock', look=(0, .6) if rise < .7 else (.6, 0), halo=False), tilt=-.05 * clamp(go * 5) + .035 * math.sin(t * 5) * (go > 0), mud=0)
    c.rectangle(0, wl, W, 300); fillc(c, '4B9FC4', .62); P = [(xx, wl + 7 * math.sin(xx / 42 - t * 9)) for xx in range(-10, W + 20, 14)]; line(c, P, 10, rgb('EAF8FC')); [line(c, [(xx, 1010 + 34 * j), (xx + 120, 1010 + 34 * j)], 7, rgb('EAF8FC'), .6) for j in range(3) for xx in [((t * 420 + 300 * j + 170 * i) % 1400) - 200 for i in range(3)]] if rise > .5 else None
    if lab > .03:
        with Cam(c, lab, 190, 720): line(c, [(190, 740), (190, 1052)], 24, INK); line(c, [(190, 740), (190, 1052)], 10, rgb('E8343E')); [line(c, [(156, y), (224, y)], 24, INK) or line(c, [(156, y), (224, y)], 10, rgb('E8343E')) for y in (964, 1052)]; rrect_(c, 96, 604, 250, 136, 26, rgb('E8343E'), 14, INK); text(c, '1 FOOT', 221, 698, 74, PAPER)
    c.restore(); text(c, 'LESSON 4', 540, 272, 0.1, INK) if False else None

# ---------------- from above ----------------
def crossing21(c, t, dy=0.0, tod='night'):
    """The road from straight above, and the water over the far end of it."""
    P = P21[tod]; c.set_source_rgb(*rgb('12302C')); c.paint(); R = random.Random(14); [(oval(c, R.uniform(-60, 1140), R.uniform(-100, 2000) + dy, R.uniform(50, 130), R.uniform(40, 110)), fillc(c, mix(rgb('0C2420'), rgb('1E4840'), R.random()), .8)) for _ in range(46)]
    c.rectangle(300, -300, 480, 2700); fillc(c, '2E3A46'); [line(c, [(x, -300), (x, 2400)], 8, rgb('E8EEF4'), .55) for x in (318, 762)]; [line(c, [(x, -300), (x, 2400)], 8, rgb('E8B84A')) for x in (531, 549)]
    y = 560 + dy; P_ = [(x, y + 26 * math.sin(x / 120 + t * .9) + 14 * math.sin(x / 51 - t * 1.4)) for x in range(-60, W + 80, 20)]; poly(c, [(-60, -400)] + P_ + [(W + 60, -400)]); lgrad(c, 0, y - 700, 0, y, ((0, WATD, 1), (.6, WAT, 1), (1, WATL, 1))); c.fill(); line(c, P_, 9, mix(rgb(WATL), (1, 1, 1), .6), .7); [line(c, [(xx, y - 80 - 90 * j), (xx + 150, y - 80 - 90 * j)], 6, rgb('8FC4D4'), .35) for j in range(6) for xx in [((t * 260 + 330 * j + 520 * i) % 1500) - 220 for i in range(3)]]

# ---------------- high ground ----------------
def hill21(c, t, tod='night', flash=0.0, car=1.0, driver=None, lights=.0, inside_=1.0, zoom=1.0, level=0.0):
    """A hill with one car on it, and water all around. level: how far the water has gone down."""
    P = P21[tod]; bacross21(c, tod, 100, -120); wy = 1010 + 110 * level; c.rectangle(-300, 890, W + 600, 1500); lgrad(c, 0, 890, 0, 1500, ((0, P['w'][0], 1), (.35, P['w'][1], 1), (1, P['w'][2], 1))); c.fill()
    [line(c, [(x - 60, y), (x + 60, y)], 4, mix(rgb(P['w'][0]), (1, 1, 1), .4), .35) for x, y in (((i * 211 + t * 18) % 1300 - 100, 910 + (i * 67) % 380) for i in range(20))]
    [bare21(c, x, y, h, mix(rgb(P['far']), rgb(P['mid']), .8), i + 40, 14) for i, (x, y, h) in enumerate(((60, 960, 190), (190, 1010, 230), (960, 950, 200), (1040, 1020, 250)))]; speed21(c, 962, 1010, 58, .7 if tod == 'night' else 1, post=.2)
    H_ = _sm([(-60, 1500), (60, 1330), (190, 1130), (330, 930), (470, 830), (610, 826), (760, 930), (900, 1130), (1030, 1330), (1160, 1500)], 10); poly(c, H_ + [(1160, 2300), (-60, 2300)]); lgrad(c, 0, 800, 0, 1600, ((0, mix(rgb(P['g'][0]), (1, 1, 1), .10), 1), (.4, P['g'][0], 1), (1, P['g'][1], 1))); c.fill(); line(c, H_, 12, mink(.6 if tod == 'night' else 1)); [line(c, [(x - 8, y), (x, y + 18), (x + 8, y - 2)], 5, mix(rgb(P['g'][0]), (1, 1, 1), .25), .5) for x, y in ((300, 1040), (420, 960), (560, 930), (700, 1010), (800, 1130), (240, 1210), (520, 1090), (640, 1170), (380, 1180))]
    if inside_ > .02: glow(c, 548, 756, 150, rgb('FFD98A'), .45 * inside_)
    car21(c, 540, 838, 270, t, .8 if tod == 'night' else 1, lights, 1, driver or dict(mood='calm', halo=False), inside_=inside_, beam=.5) if car else None
    if flash > .01: lightning21(c, .5 * flash)
def bolt21(c, x, y, s, seed=1, a=1.0):
    R = random.Random(seed); P = [(x, y)]
    for i in range(7): P.append((P[-1][0] + R.uniform(-.13, .13) * s, y + s * (i + 1) / 7))
    line(c, P, s * .045, (.70, .85, 1), .5 * a); line(c, P, s * .016, (1, 1, 1), a); Q = [P[3], (P[3][0] + s * .16, P[3][1] + s * .12), (P[3][0] + s * .20, P[3][1] + s * .28)]; line(c, Q, s * .011, (1, 1, 1), a)

# ---------------- yesterday, in the sun ----------------
def lot21(c, t, price=0, k=1.0, him=None):
    """A used-car lot. price: which of the three is the last one (0 to 2)."""
    vgrad(c, [(0, '3E9AE8'), (.6, 'A6DCF8'), (1, 'E4F6FC')], 0, 1000); c.new_path(); c.arc(880, 420, 70, 0, 2 * math.pi); glow(c, 880, 420, 330, (1, .97, .8), .9); c.new_path(); c.arc(880, 420, 70, 0, 2 * math.pi); fillc(c, 'FFFBE0'); [(oval(c, x + 16 * math.sin(t * .3 + i), y, a, a * .34), fillc(c, (1, 1, 1), .85)) for i, (x, y, a) in enumerate(((180, 560, 110), (260, 536, 80), (640, 640, 120), (720, 616, 76)))]
    c.rectangle(-60, 960, W + 120, 1400); lgrad(c, 0, 960, 0, H, ((0, 'B9C0C8', 1), (1, '8A929E', 1))); c.fill(); [line(c, [(x, 975), (x * 1.5 - 270, H)], 9, (1, 1, 1), .55) for x in (-60, 180, 420, 660, 900, 1140)]
    for x, col in ((70, '6FA8DC'), (1010, 'E07A7A')): c.save(); c.translate(x, 1010); c.scale(.36, .36); path(c, ('M', -470, -100), ('L', -470, -300), ('L', -300, -320), ('L', -200, -470), ('L', 130, -470), ('L', 260, -320), ('L', 470, -290), ('L', 470, -100), 'Z'); fill_stroke(c, rgb(col), 26, INK); [(c.new_path(), c.arc(w, -96, 86, 0, 2 * math.pi), fill_stroke(c, rgb('2A2F3A'), 24, INK)) for w in (-270, 270)]; c.restore()
    line(c, [(540, 700), (540, 960)], 34, INK); line(c, [(540, 700), (540, 960)], 16, rgb('B9C0C8')); rrect_(c, 200, 470, 680, 222, 30, rgb('E8343E'), 18, INK); text(c, 'USED CARS', 540, 590, 118, PAPER); text(c, 'NO QUESTIONS, PLEASE', 540, 660, 54, SUN_L)
    for y0, sg, sd in ((290, 70, 0), (330, 100, 3)):
        P = [(x, y0 + sg * (1 - ((x - 540) / 640) ** 2) + 5 * math.sin(t * 3 + x / 120)) for x in range(-80, W + 100, 40)]; line(c, P, 6, INK); [(poly(c, [(P[i][0] - 16, P[i][1]), (P[i][0] + 24, P[i][1]), (P[i][0] + 4 + 6 * math.sin(t * 6 + i), P[i][1] + 52)]), fill_stroke(c, rgb(('FFC23D', 'E8475F', '3BC4C8', 'FFF6E9')[(i + sd) % 4]), 6)) for i in range(1, len(P) - 1, 2)]
    car21(c, 540, 1210, 860, t, 1.0, 0, 1, None)
    n = min(2, int(price)); f = price - n; w = ('$4,000', '$2,000', '$900')[n]; sq = 1 if n == 0 or f > .5 else abs(math.cos(math.pi * (.5 + f))) if f < .5 else 1; z = k * (1 + (.30 if n == 2 else .10) * (1 - ease(clamp(f * 2.2))) * (n > 0)); c.save(); c.translate(540, 812); c.rotate(-.04); c.scale(z * .92, z * .92 * max(.06, sq)); big = n == 2; ww = 250 if not big else 230; line(c, [(-90, 60), (-90, 130)], 16, INK); line(c, [(90, 60), (90, 130)], 16, INK); rrect_(c, -ww, -92, 2 * ww, 184, 26, rgb('FFFDF0' if not big else 'FFE04A'), 17, INK); text(c, w, 0, 46 if not big else 52, 130 if not big else 150, INK if not big else rgb('E8343E')); c.restore()
    if him: him(c)
def frog21(c, x, y, s, t=0.0, blink=0.0, puff_=0.0, lit=1.0):
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); [(oval(c, k * .52, .06, .30, .20, k * .5), fill_stroke(c, q('4E9A5A'), .07, ink)) for k in (-1, 1)]; oval(c, 0, -.10, .56, .42); fill_stroke(c, q('6FC06A'), .07, ink); oval(c, 0, .10, .40 + .10 * puff_, .22 + .12 * puff_); fillc(c, q('D8F0B8')); [(c.new_path(), c.arc(k * .30, -.48, .19, 0, 2 * math.pi), fill_stroke(c, q('6FC06A'), .07, ink), (c.new_path(), c.arc(k * .30, -.50, .125, 0, 2 * math.pi), fillc(c, (1, 1, .9)), c.new_path(), c.arc(k * .30, -.50, .065, 0, 2 * math.pi), fillc(c, ink)) if blink < .5 else line(c, [(k * .30 - .12, -.48), (k * .30 + .12, -.48)], .06, ink)) for k in (-1, 1)]; c.new_path(); c.arc(0, -.26, .26, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*ink); c.set_line_width(.055); c.stroke(); [(oval(c, k * .26, .26, .15, .07), fill_stroke(c, q('4E9A5A'), .055, ink)) for k in (-1, 1)]; c.restore()
def glove21(c, t, op=1.0, lit=.8):
    """The glove compartment. There is a lake in it. op: how far the lid is open."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.set_source_rgb(*q('243440')); c.paint(); lgrad(c, 0, 0, 0, H, ((0, q('3A4E5C'), 1), (.3, q('283844'), 1), (1, q('0E1820'), 1))); c.paint(); c.rectangle(-60, -60, W + 120, 400); fillc(c, q('0C1620')); line(c, [(-60, 346), (W + 60, 346)], 18, ink); rrect_(c, 130, 560, 820, 440, 40, q('0A1218'), 24, ink); c.save(); rr(c, 142, 572, 796, 416, 34); c.clip(); c.rectangle(100, 760, 900, 300); lgrad(c, 0, 760, 0, 990, ((0, q(WATL), 1), (1, q(WATD), 1))); c.fill(); line(c, [(x, 760 + 5 * math.sin(x / 40 + t * 4)) for x in range(120, 970, 16)], 8, q('A8DCE8')); [(path(c, ('M', x, 990), ('C', x - 20, 850, x + 26, 740, x + dx, h)), c.set_source_rgb(*q('5A9A5E')), c.set_line_width(16), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for x, dx, h in ((230, 20, 620), (290, -16, 670), (860, 14, 640))]; oval(c, 540, 800, 190, 30); fill_stroke(c, q('4E9A5A'), 13, ink); poly(c, [(540, 800), (700, 776), (712, 806)]); fillc(c, q(WAT)); frog21(c, 530, 756, 150, t, 1 if (t * .8) % 1 > .92 else 0, .5 + .5 * math.sin(t * 7), lit); c.restore()
    h = lerp(-440, 220, op); path(c, ('M', 130, 1000), ('L', 950, 1000), ('L', 950 + 40 * op, 1000 + h), ('L', 130 - 40 * op, 1000 + h), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('33444F'), 24, ink)
    if op > .5: [(line(c, [(x, 990), (x + 6 * math.sin(t * 3 + x), 1000 + h + 200 + ((t * 700 + x * 3) % 500))], w, q('6FC0D8'), .8)) for x, w in ((300, 16), (420, 10), (700, 18), (806, 9))]
def tapex21(c, x, y, s, lit=.7): [(c.save(), c.translate(x, y), c.rotate(a), rrect_(c, -s * .8, -s * .17, s * 1.6, s * .34, 6, mt('D9C48A', lit), s * .03, mink(lit)), c.restore()) for a in (.72, -.68)]
def eyesoff21(c, t, k, cols=5, rows=2, sink=6):
    """Ten pairs of headlights over black water. k: 0 to 1, more than half of them go under, one after the other."""
    c.set_source_rgb(*rgb('050C12')); c.paint(); lgrad(c, 0, 0, 0, H, ((0, '0A1A24', 1), (.45, '0E2C3A', 1), (1, '03080C', 1))); c.paint(); order = (6, 1, 8, 3, 0, 9)
    for r in range(rows):
        y0 = 700 + 300 * r; line(c, [(x, y0 + 64 + 6 * math.sin(x / 60 + t * 2 + r)) for x in range(-20, W + 40, 20)], 6, rgb('5FA8BC'), .5)
        for i in range(cols):
            n = r * cols + i; x = 130 + 205 * i; u = clamp((k * 1.0 * sink - order.index(n)) / 1.6) if n in order else 0; y = y0 + 210 * ease(u); a = 1 - .93 * ease(u); c.save(); c.rectangle(x - 102, y0 - 260, 204, 260 + 66); c.clip() if u > 0 else c.new_path(); path(c, ('M', x - 84, y + 50), ('L', x - 84, y - 8), ('L', x - 56, y - 18), ('L', x - 42, y - 70), ('L', x + 42, y - 70), ('L', x + 56, y - 18), ('L', x + 84, y - 8), ('L', x + 84, y + 50), 'Z'); fillc(c, mix(rgb('26424F'), rgb('08141C'), u)); c.restore()
            for d in (-52, 52): glow(c, x + d, y + 12, 84, (1, .93, .70), .85 * a); c.new_path(); c.arc(x + d, y + 12, 15, 0, 2 * math.pi); fillc(c, (1, .98, .86), max(.10, a))
            if 0 < u < 1: [(c.new_path(), c.arc(x + 26 * math.sin(j * 2.1), y0 + 60 - 70 * ((t * 1.6 + j * .31) % 1), 7 + 3 * (j % 2), 0, 2 * math.pi), c.set_source_rgba(.75, .95, 1, .6), c.set_line_width(3), c.stroke()) for j in range(4)]

def drowned21(c, t, x=866, y=806, s=118, wl=842, lit=.75, tod='night'):
    """The speed sign, up to its middle in the water. wl: where the water is on it."""
    c.save(); c.rectangle(x - s * 2, y - s * 2, s * 4, wl - y + s * 2 + 3 * math.sin(t * 3)); c.clip(); speed21(c, x, y, s, lit, post=.3); c.restore(); w = mix(rgb(P21[tod]['w'][1]), (1, 1, 1), .10); [soft(c, x + 5 * math.sin(t * 3 + j), wl + 6 + 9 * j, s * (.56 - .05 * j), 5, mix(mt('F4F6F8', lit), w, .35), .34 * (1 - j / 6)) for j in range(6)]; line(c, [(x - s * .62, wl + 3 * math.sin(t * 3)), (x + s * .62, wl + 3 * math.sin(t * 3))], 5, mix(w, (1, 1, 1), .5), .7)
def puddle21(c, t, y=905, tod='night'):
    """A puddle on the road, as seen from the driver's seat. That is what it looks like."""
    P = P21[tod]; hw = hw21(y) * .86; Q = [(VX21 + hw * (1 + .10 * math.sin(a * 3 + 1) + .06 * math.sin(a * 5)) * math.cos(a), y + 26 * (1 + .16 * math.sin(a * 4)) * math.sin(a) * (1.25 if math.sin(a) > 0 else .8)) for a in [i * .1047 for i in range(60)]]
    poly(c, Q); c.save(); c.clip_preserve(); lgrad(c, 0, y - 24, 0, y + 34, ((0, mix(rgb(P['w'][0]), (1, 1, 1), .12), 1), (.5, P['w'][1], 1), (1, P['w'][2], 1))); c.paint(); [soft(c, VX21 + k * 78 + 5 * math.sin(t * 4), y - 6 + 9 * j, 44, 5, (1, .92, .66), .62) for k in (-1, 1) for j in range(4)]; rings21(c, t, y - 16, y + 26, 9, .7, VX21 - hw * .8, VX21 + hw * .8); c.restore(); poly(c, Q); c.set_source_rgba(.62, .86, .92, .35); c.set_line_width(4); c.stroke()
