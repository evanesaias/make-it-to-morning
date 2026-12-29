"""Set pieces for Night 46 (a wildfire crosses the only road out, told by a gopher tortoise). A pine flatwoods in Florida in five kinds of light (`wild46`: blaze, embers, dawn, green, and before), a wall of flames that can stand anywhere (`flames46`, `tongues46`), sparks, smoke, long-leaf pines, palmettos and wiregrass; the tortoise from the front, from the side, from behind and from above, with a stem in his mouth and a head that he can pull in (`tface46`, `tside46`, `tback46`, `ttop46`); his hole from outside with a sign (`door46`), from inside toward the door (`in46`) and as a cut through the sand with everybody in it (`cut46`); the guests: rabbit, burrowing owl, mouse, indigo snake, frog, skunk, armadillo, from the front (`guest46`) and running (`run46`); a yellow car as a shell, with an open door, a window that shuts, a vent, and cut open with him on the floor (`car46`, `vent46`, `cutcar46`); somebody with a light who is the door (`sitter46`)."""
import rig
from assets import *
from assets_moose import path, flip_x, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_
from assets_cave import soundword
from assets_sea import pill
from assets_poles import side26, BODY26
from assets_roof import view
from assets_white import barefoot41
from assets_tide import fd, boot29, foot29
from runstory import bow, heropack, RIB

def q46(v): return rgb(v) if isinstance(v, str) else v
def fs46(c, col, lw, ink=INK): rig.fill_stroke(c, q46(col), lw, q46(ink))
def stroke_(c, col, lw, a=1.0): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*q46(col), a); c.set_line_width(lw); c.stroke()
_c46 = {}
def once46(key, w, h, fn, alpha=True):
    if key not in _c46: s, c = surface(w, h, alpha); fn(c); _c46[key] = s
    return _c46[key]
def put46(c, s, x, y, k=1.0, a=1.0, kx=1.0): c.save(); c.translate(x, y); c.scale(k * kx, k); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint() if a > .998 else c.paint_with_alpha(a); c.restore()
TOD46 = {
 'blaze':  dict(sky=('130B30', '3E1846', 'A23A34', 'FF8E3A'), smoke=('1E1032', '4A1C3E', 'B4482E'), far='4A1C34', pine='28102C', hi='FF9244', sand=('F4AC66', 'B8623E', '6C2E46', '35183A'), tuft='4E2234', tufth='FF9A4A', leaf='3A2A38', lit=.88, glow='FF8A34', star=0),
 'embers': dict(sky=('060922', '10163F', '2A234E', '5A3046'), smoke=('0C1030', '1C1A3E', '4A2A3E'), far='15152F', pine='0B0C22', hi='7E86C8', sand=('56507A', '3A3660', '221F45', '131130'), tuft='16142E', tufth='5A5488', leaf='1A1836', lit=.62, glow='FF7A3A', star=.9),
 'dawn':   dict(sky=('5C6CC2', 'B98CC0', 'FFB08C', 'FFE4B4'), smoke=('B9A6C8', 'D8BCC4', 'FFE0C0'), far='7A6A92', pine='2B2440', hi='FFD9A0', sand=('57506A', '3B3550', '262137', '1A1629'), tuft='1D182C', tufth='8A7E98', leaf='2E2840', lit=1.0, glow='FFD890', star=0),
 'green':  dict(sky=('3E9BE6', '8ACBF6', 'D2F0F4', 'FFF6DC'), smoke=('FFFFFF', 'F2FAFF', 'FFFFFF'), far='86C08E', pine='4A3A3E', hi='FFF0C0', sand=('A6DC62', '74C24E', '45994A', '2C7446'), tuft='3E9448', tufth='C6F07A', leaf='57B054', lit=1.0, glow='FFF4C0', star=0),
 'before': dict(sky=('23205E', '6E4A92', 'E88A78', 'FFD49A'), smoke=('4A3A78', '8A5A8E', 'F0A088'), far='4E3E70', pine='2E2650', hi='FFC98A', sand=('F2C88E', 'C08A72', '7A5478', '40305E'), tuft='6A6A3E', tufth='D8D07A', leaf='3E6A4A', lit=.92, glow='FFC98A', star=.2),
}
def P46(tod): return TOD46[tod] if isinstance(tod, str) else tod
# ---------------- fire ----------------
def tongue46(c, x, y, w, h, bend):
    """One flame: fat at the bottom, an S on the way up, a tip that leans."""
    tx = x + bend; c.move_to(x - w * .50, y); c.curve_to(x - w * .78, y - h * .26, x - w * .40, y - h * .44, x - w * .10 + bend * .25, y - h * .60); c.curve_to(x + w * .06 + bend * .45, y - h * .72, tx - w * .03, y - h * .86, tx, y - h)
    c.curve_to(tx + w * .10, y - h * .80, x + w * .42 + bend * .55, y - h * .66, x + w * .40 + bend * .25, y - h * .46); c.curve_to(x + w * .66, y - h * .34, x + w * .72, y - h * .14, x + w * .50, y); c.close_path()
LAYERS46 = ((1.0, 1.0, ('A3222A', 'E23C1C', 'F8651C')), (.74, .92, ('E8491A', 'FF7D1C', 'FF9C2C')), (.50, .84, ('FF9322', 'FFBA38', 'FFD25E')), (.28, .78, ('FFD85E', 'FFEEA6', 'FFFBE6')))
def flames46(c, x0, x1, y, h, t, seed=1, n=None, lean=.10, v=1.0, env=None, layers=4, a=1.0, licks=True):
    """A wall of fire that stands on the line y from x0 to x1. env(x): 0 to 1, how high it is there."""
    n = n or max(3, int((x1 - x0) / (h * .24)))
    if a < .998: c.push_group()
    for j, (k, kw, cols) in enumerate(LAYERS46[:layers]):
        R = random.Random(seed * 31 + j); w0 = (x1 - x0) / n; c.new_path(); c.rectangle(x0, y - h * k * .10, x1 - x0, h * k * .10 + 2)
        for i in range(n):
            q, b, f, g, z = R.uniform(.45, 1.0), R.uniform(0, 7), R.uniform(2.6, 5.0) * v, R.uniform(-.35, .35), R.uniform(1.1, 1.9); X = x0 + w0 * (i + .5 + g); e = env(X) if env else 1.0; hh = h * k * e * q * (.80 + .16 * math.sin(t * f + b) + .10 * math.sin(t * f * 2.3 + b * 1.7))
            if hh > 6: tongue46(c, X, y, w0 * z * kw * (.6 + .4 * e), hh, lean * hh * 1.3 + .16 * hh * math.sin(t * f * .7 + b * 2))
        c.set_fill_rule(cairo.FILL_RULE_WINDING); lgrad(c, 0, y - h * k, 0, y, ((0, cols[0]), (.5, cols[1]), (1, cols[2]))); c.fill()
    if licks:
        R = random.Random(seed + 50)
        for i in range(int(n * .8)):
            u = (t * R.uniform(.7, 1.2) * v + R.random()) % 1; X = lerp(x0, x1, R.random()); e = env(X) if env else 1.0; s = h * .080 * R.uniform(.6, 1.2) * (1 - u) * e; yy = y - h * e * (.60 + .60 * u); X += lean * h * (.6 + .6 * u) + 10 * math.sin(t * 5 + i)
            if s > 3: c.new_path(); tongue46(c, X, yy, s * 1.1, s * 2.6, s * .5 * math.sin(t * 6 + i)); fillc(c, 'F8651C' if i % 3 else 'FFAE34', .95)
    if a < .998: c.pop_group_to_source(); c.paint_with_alpha(a)
def sparks46(c, t, x0=-60, x1=1140, y0=260, y1=1250, n=46, seed=3, a=1.0, wind=90.0, v=1.0, s=1.0):
    """What a fire sends ahead."""
    R = random.Random(seed)
    for i in range(n): u = (t * R.uniform(.22, .55) * v + R.random()) % 1; X = lerp(x0, x1, R.random()) + wind * u * R.uniform(.4, 2.4) + 22 * math.sin(t * R.uniform(2, 5) + i); Y = lerp(y1, y0, u ** .9); r = s * R.uniform(2.2, 6.5) * (1 - .55 * u); al = a * clamp(u * 8) * clamp((1 - u) * 2.4) * (.65 + .35 * math.sin(t * 17 + i * 2)); glow(c, X, Y, r * 4.5, rgb('FF8A2E'), .5 * al); oval(c, X, Y, r, r * .72, i); fillc(c, 'FFE29A' if i % 3 else 'FFB04A', al)
def _smoke46(c, P, seed, w=1500, rows=5, y0=40, dy=118, thin=0.0):
    """A ceiling of smoke in rows of lumps, each one lit from below by what burns. w wide, and its two ends fit."""
    S_ = P['smoke']
    for j in range(rows - 1, -1, -1):
        R = random.Random(seed * 10 + j); k = j / max(1, rows - 1); y = y0 + dy * j; c.new_path(); c.rectangle(0, -400, w, 400 + y); n = 9 + j
        for i in range(n):
            X, r, yy = w * (i + R.uniform(.2, .8)) / n, R.uniform(60, 128) * (1 - .3 * k), y + R.uniform(-26, 34)
            for o in (-w, 0, w): c.new_sub_path(); c.arc(X + o, yy, r, 0, 7)
        col = mix(rgb(S_[0]), rgb(S_[1]), k); c.set_fill_rule(cairo.FILL_RULE_WINDING); lgrad(c, 0, y - 90, 0, y + 150, ((0, col), (.45, mix(col, rgb(S_[2]), .10 + .16 * k)), (1, mix(col, rgb(S_[2]), .45 + .5 * k)))); c.fill()
def smoke46(c, t, tod, a=1.0, v=14.0, dy=0.0, rows=5):
    s = once46(('smoke', tod, rows), 1500, 1000, lambda q: _smoke46(q, P46(tod), 5, rows=rows)); dx = (t * v) % 1500; [put46(c, s, X, dy, 1, a) for X in (dx - 1500 - 210, dx - 210, dx + 1500 - 210) if -1500 < X < 1100]
def wisp46(c, x, y, s, t, seed=1, a=.5, col='C9BFD6'):
    """What still smokes in the morning: one thread, then a curl."""
    P_ = []
    for i in range(22): u = i / 21; P_.append((x + s * .16 * u ** 1.3 * math.sin(u * 7 - t * 1.4 + seed) + s * .10 * u, y - s * u))
    for i in range(21): u = i / 21; line(c, P_[i:i + 2], s * (.022 + .075 * u), q46(col), a * (1 - u) * min(1, u * 6 + .2))
def cloud46(c, x, y, s, a=1.0, col='FFFFFF'):
    c.new_path(); [(c.new_sub_path(), c.arc(x + dx * s, y + dy * s, r * s, 0, 7)) for dx, dy, r in ((-.5, 0, .24), (-.18, -.14, .34), (.20, -.06, .28), (.50, .04, .20), (0, .06, .30))]; fillc(c, col, a)
# ---------------- plants ----------------
def _tuftof(c, x, y, r, col, hi, R, n=26):
    for i in range(n): a = math.pi * 2 * i / n + R.uniform(-.1, .1); L_ = r * R.uniform(.75, 1.08); dx, dy = math.cos(a) * L_, math.sin(a) * L_ * .74; c.new_path(); c.move_to(x, y); c.curve_to(x + dx * .4, y + dy * .4 - r * .12, x + dx * .8, y + dy * .8 - r * .10, x + dx, y + dy + r * .10); stroke_(c, hi if dy > r * .10 and i % 2 else col, r * .085)
def _pine46(c, P, seed, burnt=0.0, green=0.0, h=1700):
    """Drawn once, 700 wide: trunk from y = h up, crown at the top."""
    R = random.Random(seed); x = 350; col, hi = rgb(P['pine']), rgb(P['hi']); b = R.uniform(-26, 26); ink = mix(col, INK, .4); X = lambda u: x + b * math.sin(u * 2.4) * (1 - u) * 1.6
    pts = [(X(1 - i / 14), h - (h - 210) * i / 14) for i in range(15)]; W_ = lambda i: lerp(40, 13, i / 14)
    L_, R_ = [(p[0] - W_(i), p[1]) for i, p in enumerate(pts)], [(p[0] + W_(i), p[1]) for i, p in enumerate(pts)]; poly(c, L_ + R_[::-1]); lgrad(c, x - 40, 0, x + 40, 0, ((0, mix(col, hi, .10)), (.45, col), (.78, mix(col, hi, .22)), (1, mix(col, hi, .62)))); c.fill(); [line(c, [(lerp(L_[i][0], R_[i][0], u), L_[i][1] + R.uniform(-20, 20)), (lerp(L_[i][0], R_[i][0], u + .12), L_[i][1] + R.uniform(24, 60))], 5, ink, .6) for i in range(1, 13) for u in (R.uniform(.1, .3), R.uniform(.45, .7))]
    if burnt > 0: poly(c, L_[:8] + R_[:8][::-1]); lgrad(c, 0, h, 0, pts[7][1], ((0, (.05, .04, .08), .95 * burnt), (.7, (.05, .04, .08), .7 * burnt), (1, (.05, .04, .08), 0))); c.fill()
    for i, (dx, dy, r) in enumerate(((0, 170, 118), (-120, 250, 104), (112, 232, 108), (-64, 330, 84), (150, 352, 86), (-168, 372, 78), (34, 296, 90))):
        dx += R.uniform(-18, 18); dy += R.uniform(-18, 18); base = pts[-1 - min(3, i // 2)]; line(c, [base, (x + dx, dy)], 11, col); _tuftof(c, x + dx, dy, r, mix(col, rgb('6B8F4A'), green * .9), mix(hi, rgb('B6DC6A'), green) if green else mix(col, hi, .55), R)
def pine46(c, x, y, h, tod, seed=1, dx=0.0, sway=0.0):
    """A longleaf pine: x, y: its foot, h: how tall."""
    s = once46(('pine', tod, seed), 700, 1720, lambda q: _pine46(q, P46(tod), seed, 1.0 if tod in ('dawn', 'green') else 0, .9 if tod == 'green' else 0)); k = h / 1500; c.save(); c.translate(x, y); c.transform(cairo.Matrix(1, 0, sway * .02, 1, 0, 0)); put46(c, s, -350 * k, -1700 * k, k); c.restore()
def palmetto46(c, x, y, s, P, seed=1, t=0.0, lit=None, k=1.0):
    """Saw palmetto: fans on stems."""
    R = random.Random(seed); col, hi = rgb(P['leaf']), rgb(P['tufth'])
    for i in range(5):
        a = lerp(-1.15, 1.15, i / 4) + R.uniform(-.12, .12) + .03 * math.sin(t * 1.7 + i + seed); L_ = s * R.uniform(.62, .95) * k; fx, fy = x + math.sin(a) * L_, y - math.cos(a) * L_ * .82; c.new_path(); c.move_to(x, y); c.curve_to(x + math.sin(a) * L_ * .2, y - L_ * .5, fx, fy + L_ * .2, fx, fy); stroke_(c, mix(col, INK, .35), s * .035)
        for j in range(11): b = a + lerp(-1.5, 1.5, j / 10); q = s * .40 * k * (1 - .18 * abs(j - 5) / 5); tx, ty = fx + math.sin(b) * q, fy - math.cos(b) * q; poly(c, [(fx - math.cos(b) * s * .012, fy - math.sin(b) * s * .012), (fx + math.sin(b) * q * .5 + math.cos(b) * s * .026, fy - math.cos(b) * q * .5 + math.sin(b) * s * .026), (tx, ty), (fx + math.sin(b) * q * .5 - math.cos(b) * s * .026, fy - math.cos(b) * q * .5 - math.sin(b) * s * .026)]); fillc(c, mix(col, hi, .10 + .06 * (j % 3) + .22 * (j > 6)))
def tuft46(c, x, y, s, P, seed=1, t=0.0, n=9, wind=1.0, hi=.5):
    """Wiregrass."""
    R = random.Random(seed)
    for i in range(n): a = lerp(-.95, .95, i / (n - 1)) + R.uniform(-.12, .12); L_ = s * R.uniform(.7, 1.05); w = .07 * wind * math.sin(t * 2.6 + x * .01 + i * .4); tx, ty = x + math.sin(a) * L_ * .85 + w * L_, y - math.cos(a) * L_; c.new_path(); c.move_to(x + (i - n / 2) * s * .02, y); c.curve_to(x + math.sin(a) * L_ * .16, y - L_ * .55, tx - math.sin(a) * L_ * .18, ty + L_ * .05, tx, ty + abs(math.sin(a)) * L_ * .16); stroke_(c, mix(rgb(P['tuft']), rgb(P['tufth']), hi * R.uniform(0, 1)), s * .045)
def tufts46(c, t, P, y, x0=-60, x1=1140, n=26, s=70, seed=1, wind=1.0, keep=None, hi=.5):
    R = random.Random(seed)
    for i in range(n):
        x = lerp(x0, x1, (i + R.uniform(-.3, .3)) / (n - 1)); yy = y + R.uniform(-10, 14)
        if not keep or not (keep[0] < x < keep[1]): tuft46(c, x, yy, s * R.uniform(.7, 1.2), P, seed * 50 + i, t, wind=wind, hi=hi)
# ---------------- the place ----------------
def sky46(c, t, tod, hz=900, smoke=1.0, glow_=1.0, dx=0.0):
    P = P46(tod); c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 0, 0, hz, [(i / 3, q) for i, q in enumerate(P['sky'])]); c.fill()
    if P['star'] > .05: R = random.Random(4); [(c.new_path(), c.arc(R.uniform(-60, 1140), R.uniform(20, hz * .72), R.choice((1.6, 2.2, 3.2)), 0, 7), c.set_source_rgba(1, 1, 1, P['star'] * R.uniform(.3, 1)), c.fill()) for _ in range(120)]
    if glow_ > .02: soft(c, 540 + dx, hz, 900, 420, rgb(P['glow']), .55 * glow_)
    if smoke > .02:
        if tod in ('blaze', 'embers'): smoke46(c, t, tod, smoke)
        elif tod == 'green': [cloud46(c, x + 26 * math.sin(t * .2 + i), y, q, .92) for i, (x, y, q) in enumerate(((180, 470, 210), (820, 380, 260), (1010, 640, 150)))]
        else: [cloud46(c, x + t * 5, y, q, .5, P['smoke'][1]) for x, y, q in ((120, 520, 230), (760, 430, 250), (430, 640, 170))]
def far46(c, P, hz, seed=3, h=150, x0=-300, x1=1400, dx=0.0):
    """The edge of the woods, far away: thin trunks with a clump on top."""
    R = random.Random(seed); col = rgb(P['far']); c.rectangle(x0, hz - h * .16, x1 - x0, h * .16 + 6); fillc(c, col)
    for i in range(int((x1 - x0) / 17)):
        X = x0 + 17 * i + R.uniform(-8, 8) + dx; q = h * R.uniform(.45, 1.15); line(c, [(X, hz), (X + R.uniform(-3, 3), hz - q)], 5, col); [(oval(c, X + R.uniform(-14, 14), hz - q + 15 * j + R.uniform(-5, 5), R.uniform(13, 22), R.uniform(7, 11)), fillc(c, col)) for j in range(3)]
def ground46(c, t, P, hz=900, seed=2, road=None, streak=1.0):
    """Sand (or what is left on it) from the horizon down. road: (x at the horizon, half width there, x below, half width below)."""
    S_ = P['sand']; c.rectangle(-400, hz, W + 800, H + 500); lgrad(c, 0, hz, 0, hz + 760, ((0, S_[0]), (.30, S_[1]), (.72, S_[2]), (1, S_[3]))); c.fill()
    if road: xa, wa, xb, wb = road; poly(c, [(xa - wa, hz), (xa + wa, hz), (xb + wb, H + 60), (xb - wb, H + 60)]); lgrad(c, 0, hz, 0, hz + 900, ((0, mix(rgb(S_[0]), (1, 1, 1), .30)), (.4, mix(rgb(S_[1]), rgb('FFE0B0'), .32)), (1, mix(rgb(S_[2]), rgb('FFD0A0'), .16)))); c.fill(); [line(c, [(xa + wa * m, hz + 2), (xb + wb * m, H + 40)], 7, rgb(S_[2]), .35) for m in (-.46, .46)]
    R = random.Random(seed)
    for i in range(int(46 * streak)): u = R.random() ** 1.6; y = hz + 14 + u * 900; x = R.uniform(-300, 1380); w = R.uniform(30, 120) * (.4 + 1.3 * u); line(c, [(x, y), (x + w * .5, y - 4), (x + w, y)], 3 + 5 * u, mix(rgb(S_[0]), rgb(S_[2]), .2 + .8 * R.random()), .30)
PINES46 = ((-30, 930, 1180, 1), (150, 905, 900, 2), (965, 910, 960, 3), (1120, 940, 1240, 4), (820, 896, 760, 5), (300, 896, 740, 6))
def wild46(c, t, tod='blaze', hz=900, fire=1.0, fh=470, fx=(-120, 1200), road=(540, 60, 540, 470), pines=PINES46, smoke=1.0, env=None, seed=1, behind=None, mid=None, tuft=True, sway=1.0):
    """The whole place. fire: 0 to 1, how high it burns along the horizon. behind(c): before the fire is drawn; mid(c): between fire and pines."""
    P = P46(tod); sky46(c, t, tod, hz, smoke, fire if tod == 'blaze' else 1.0); far46(c, P, hz, dx=0); (behind(c) if behind else None)
    if fire > .02: flames46(c, fx[0], fx[1], hz + 10, fh * fire, t, seed, env=env); soft(c, 540, hz + 30, 900, 170, rgb('FFB050'), .5 * fire)
    ground46(c, t, P, hz, road=road); (mid(c) if mid else None); [pine46(c, x, y, h, tod, sd, sway=sway * math.sin(t * 1.1 + sd)) for x, y, h, sd in pines]
    if tuft: tufts46(c, t, P, hz + 26, -60, 1140, 24, 60, 2, keep=(road[0] - road[1] - 20, road[0] + road[1] + 20) if road else None)
    return P
# ---------------- the tortoise ----------------
SHELL, SHELLD, SHELLH, SKINT, SKIND, SKINL = 'B08A52', '7A5A3A', 'E2BC78', 'A9A878', '7C7C58', 'CDCB98'
def stem46(c, x, y, s, a, t=0.0, lit=1.0, bite=0.0, col='F6D24A'):
    """A stalk with a small yellow flower. x, y: where he holds it; a: where it points (0 right, up is negative); bite: how much of it is gone."""
    L_ = s * (1 - .62 * bite); ex, ey = x + math.cos(a) * L_, y + math.sin(a) * L_; mx, my = (x + ex) / 2 - math.sin(a) * s * .10, (y + ey) / 2 + math.cos(a) * s * .14
    for w, q in ((.13, mink(lit)), (.065, mt('7FB24A', lit))): c.new_path(); c.move_to(x, y); c.curve_to(mx, my, mx, my, ex, ey); stroke_(c, q, s * w)
    if bite < .95: [(oval(c, ex + math.cos(b) * s * .13, ey + math.sin(b) * s * .13, s * .105, s * .075, b), fs46(c, mt(col, lit), s * .034, mink(lit))) for b in [a + i * 1.2566 for i in range(5)]]; c.new_path(); c.arc(ex, ey, s * .075, 0, 7); fs46(c, mt('E8853A', lit), s * .03, mink(lit))
def scutes46(c, lit, ink, lw, front=True):
    """The plates on his back, in units of the shell: x from -1 to 1, y from -1 to 0."""
    if front:
        for q in ((('M', -.27, -.93), ('L', .27, -.93), ('L', .40, -.66), ('L', .24, -.46), ('L', -.24, -.46), ('L', -.40, -.66), 'Z'), (('M', -.40, -.66), ('L', -.24, -.46), ('L', -.34, -.20), ('L', -.72, -.22), ('L', -.80, -.46), 'Z'), (('M', .40, -.66), ('L', .24, -.46), ('L', .34, -.20), ('L', .72, -.22), ('L', .80, -.46), 'Z')): path(c, *q); stroke_(c, ink, lw * .8, .75)
        for x, y, k in ((0, -.69, 1.0), (-.52, -.41, .8), (.52, -.41, .8)):
            for i, z in enumerate((.17, .10)): c.new_path(); [c.line_to(x + math.cos(a) * z * k * 1.25, y + math.sin(a) * z * k) for a in [math.pi / 6 + math.pi / 3 * j for j in range(6)]]; c.close_path(); (fillc(c, mt(SHELLH, lit), .55) if i else stroke_(c, mt(SHELLH, lit), lw * .6, .75))
def dome46(q=1.0): return (('M', -.96, -.12), ('C', -1.02, -.50, -.66, -1.02, 0, -1.02), ('C', .66, -1.02, 1.02, -.50, .96, -.12), ('C', .60, -.02, -.60, -.02, -.96, -.12), 'Z')
def leg46(c, k, lit, lw, x=.62, up=0.0, turn=0.0):
    """A front leg: a shovel with four nails. k: -1 left, 1 right."""
    ink = mink(lit); c.save(); c.translate(k * x, -.20); c.scale(k, 1); c.rotate(-turn); Q = (('M', -.20, -.06), ('C', -.06, -.20, .20, -.16, .25, .0), ('C', .30, .10, .24, .16 - up, .19, .19 - up), ('L', -.17, .20 - up), ('C', -.25, .13, -.27, .03, -.20, -.06), 'Z'); path(c, *Q); fs46(c, mt(SKIND, lit), lw, ink); c.save(); path(c, *Q); c.clip(); [(oval(c, -.13 + .105 * i + .05 * (j % 2), -.07 + .085 * j, .045, .036), fillc(c, mt(SKINL if (i + j) % 3 == 0 else SKINT, lit), .85)) for i in range(4) for j in range(3)]; c.restore()
    for i in range(4): path(c, ('M', -.165 + .098 * i, .165 - up), ('C', -.17 + .098 * i, .24 - up, -.13 + .098 * i, .285 - up, -.112 + .098 * i, .285 - up), ('C', -.09 + .098 * i, .28 - up, -.075 + .098 * i, .22 - up, -.080 + .098 * i, .165 - up), 'Z'); fs46(c, mt('F1E6C8', lit), lw * .62, ink)
    c.restore()
def thead46(c, x, y, r, t=0.0, look=(0, 0), lid=.46, blink=0.0, talk=0.0, tilt=0.0, stem=1.0, bite=0.0, chew=0.0, lit=1.0, brow=0.0, dark=0.0, wide=0.0, mood='calm', stemto=None, sweat=0.0):
    """His head from the front. x, y: its middle; r: half its width. lid: how far his eyes are shut out of habit; brow: 1 stern, -1 surprised; wide: how far they open after all; chew: he chews."""
    ink = mink(lit); q = lambda v: mix(mt(v, lit), (.05, .04, .12), dark); lw = .085; ch = chew * math.sin(t * 9.5); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); c.set_line_join(cairo.LINE_JOIN_ROUND)
    jaw = .06 * abs(ch) + .20 * talk; jx = .05 * ch
    path(c, ('M', -.62 + jx, .34), ('C', -.60 + jx, .72 + jaw, -.30 + jx, .88 + jaw, 0 + jx, .88 + jaw), ('C', .30 + jx, .88 + jaw, .60 + jx, .72 + jaw, .62 + jx, .34), 'Z'); fs46(c, q(SKIND), lw, ink)      # the lower jaw
    if talk > .05 or abs(ch) > .3: oval(c, jx, .50, .42, .05 + jaw * .9); fillc(c, q('7A3440'))
    path(c, ('M', -.94, .06), ('C', -1.06, -.50, -.66, -.92, 0, -.92), ('C', .66, -.92, 1.06, -.50, .94, .06), ('C', .90, .40, .62, .56, .40, .56), ('C', .24, .56, .12, .60, .0, .70), ('C', -.12, .60, -.24, .56, -.40, .56), ('C', -.62, .56, -.90, .40, -.94, .06), 'Z'); fs46(c, q(SKINT), lw, ink)      # with the small hook of his beak in the middle
    c.save(); path(c, ('M', -.94, .06), ('C', -1.06, -.50, -.66, -.92, 0, -.92), ('C', .66, -.92, 1.06, -.50, .94, .06), ('L', .9, -.2), 'Z'); c.clip(); [(oval(c, dx, dy, a, b), fillc(c, q(SKINL), .55)) for dx, dy, a, b in ((0, -.72, .17, .10), (-.30, -.66, .11, .08), (.30, -.66, .11, .08), (-.14, -.50, .09, .07), (.15, -.51, .09, .07), (-.50, -.52, .08, .06), (.50, -.52, .08, .06))]; c.restore()
    path(c, ('M', -.40, .56), ('C', -.24, .56, -.12, .60, .0, .70), ('C', .12, .60, .24, .56, .40, .56)); stroke_(c, ink, lw * .9); [(oval(c, k * .10, .28, .035, .050, k * .4), fillc(c, ink)) for k in (-1, 1)]
    for k in (-1, 1):
        ex, ey, R_ = k * .50, -.06, .30 + .05 * wide; L_ = clamp(lid * (1 - wide) + blink, 0, 1); c.new_path(); c.arc(ex, ey, R_, 0, 7); c.set_source_rgb(*mix(mt('F6F0DC', lit), (.05, .04, .12), dark * .22)); c.fill(); c.save(); c.new_path(); c.arc(ex, ey, R_, 0, 7); c.clip(); px, py = ex + look[0] * .10, ey + .02 + look[1] * .10; oval(c, px, py, .155 - .03 * wide, .175 - .03 * wide); fillc(c, q('4A3A22')); oval(c, px, py, .095 - .03 * wide, .115 - .03 * wide); fillc(c, (.03, .03, .08)); oval(c, px + .05, py - .07, .038, .042); fillc(c, (1, 1, 1))
        c.save(); c.translate(ex, ey); c.rotate(k * .24 * brow); c.rectangle(-.5, -.5, 1.0, .5 - R_ + 2 * R_ * L_); fillc(c, q(SKIND)); line(c, [(-.5, -R_ + 2 * R_ * L_), (.5, -R_ + 2 * R_ * L_)], lw * .85, ink); c.restore(); c.restore(); c.new_path(); c.arc(ex, ey, R_, 0, 7); stroke_(c, ink, lw * .9); path(c, ('M', ex - .22, ey + R_ + .06), ('C', ex - .10, ey + R_ + .14, ex + .10, ey + R_ + .14, ex + .22, ey + R_ + .06)); stroke_(c, ink, lw * .5, .55)
    if sweat > .02: path(c, ('M', .86, -.62), ('C', .98, -.44, 1.02, -.30, .90, -.26), ('C', .78, -.28, .78, -.44, .86, -.62), 'Z'); c.save(); fs46(c, 'BFE8FF', .05, ink); c.restore()
    if stem > .02: a = -.42 + .16 * math.sin(t * 2.1) + .30 * talk + .22 * ch; stem46(c, .34, .56 + jaw * .3, .92 * stem, a, t, lit, bite)
    c.restore()
def tface46(c, x, y, s, t=0.0, pull=0.0, lit=1.0, rim=0.0, head_=True, bob=0.0, legs=True, shadow=1.0, rimcol='FF9A3C', hy=0.0, **face):
    """From the front. x, y: the ground between his front feet; s: how high his shell is. pull: how far he has drawn everything in (0 to 1). rim: light from behind."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .034; c.save(); c.translate(x, y); (oval(c, 0, s * .02, s * 1.04, s * .11), fillc(c, (0, 0, .04), .34 * shadow)) if shadow else None; c.scale(s, s); c.translate(0, -.10 * (1 - pull)); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if legs and pull < .55: [leg46(c, k, lit, lw, .80, 0, -.30) for k in (-1, 1)]
    path(c, *dome46()); fs46(c, q(SHELL), lw, ink); c.save(); path(c, *dome46()); c.clip(); lgrad(c, 0, -1.0, 0, 0, ((0, q(SHELLH), .55), (.5, q(SHELL), 0), (1, q(SHELLD), .85))); c.paint(); scutes46(c, lit, ink, lw)
    if rim > .02: [(path(c, *dome46()), c.save(), c.translate(0, 0), stroke_(c, rimcol, w, a * rim), c.restore()) for w, a in ((.20, .28), (.11, .45), (.055, .9))]
    c.restore(); path(c, *dome46()); stroke_(c, ink, lw)
    [(path(c, ('M', -.93 + .207 * i, -.20 + .075 * abs(math.sin((i - 4) * .30)) * 0 + .085 * (1 - ((i - 4.5) / 4.5) ** 2)), ('L', -.93 + .207 * i + .02 * (4.5 - i) / 4.5, -.06 + .055 * (1 - ((i - 4.5) / 4.5) ** 2))), stroke_(c, ink, lw * .7, .7)) for i in range(1, 9)]
    path(c, ('M', -.95, -.17), ('C', -.55, -.09, .55, -.09, .95, -.17)); stroke_(c, ink, lw * .8, .8)
    oval(c, 0, -.27, .50, .26); fs46(c, mix((.06, .04, .10), q('3A2A2A'), .5), lw, ink)      # the dark door of his own
    if head_:
        k = lerp(1.0, .60, pull); hy_ = lerp(-.52, -.285, pull) + bob + hy; c.save()
        if pull > .30: oval(c, 0, -.27, .50, .26); c.clip()
        if pull < .8: path(c, ('M', -.21, -.16), ('C', -.22, -.28, -.20, hy_ + .1, -.17, hy_), ('L', .17, hy_), ('C', .20, hy_ + .1, .22, -.28, .21, -.16), 'Z'); fs46(c, q(SKIND), lw, ink); [(path(c, ('M', -.19, -.19 - .06 * i), ('C', -.08, -.155 - .06 * i, .08, -.155 - .06 * i, .19, -.19 - .06 * i)), stroke_(c, ink, lw * .5, .5)) for i in range(3)]
        thead46(c, 0, hy_, .37 * k, t, lit=lit, dark=.80 * ramp(pull, .45, 1), **face); c.restore()
    if legs and pull >= .55: [leg46(c, k, lit, lw, lerp(.80, .47, ramp(pull, .55, 1)), 0, lerp(-.3, .42, ramp(pull, .55, 1))) for k in (-1, 1)]
    c.restore()
def tside46(c, x, y, s, t=0.0, ph=0.0, face=1, lit=1.0, pull=0.0, look=0.0, lid=.46, blink=0.0, talk=0.0, stem=1.0, bite=0.0, rim=0.0, neck=0.0, sketch=None, shadow=1.0, step_=.12, lift=0.0, chew=0.0):
    """From the side, on his way to the right (face 1). x, y: the ground under his middle; s: how high his shell is; ph: where he is in his step; neck: how far he stretches it up. sketch: only lines, in this colour."""
    ink = mink(lit) if sketch is None else q46(sketch); q = lambda v: mt(v, lit); lw = .036; c.save(); c.translate(x, y); (oval(c, 0, s * .02, s * 1.1, s * .10), fillc(c, (0, 0, .04), .34 * shadow)) if shadow and sketch is None else None; c.scale(s * face, s); c.translate(0, -lift - .025 * abs(math.sin(ph)) * (1 - pull)); c.set_line_join(cairo.LINE_JOIN_ROUND); fs = (lambda col, w: fs46(c, q(col), w, ink)) if sketch is None else (lambda col, w: stroke_(c, ink, w))
    a, b = step_ * math.sin(ph), step_ * math.sin(ph + math.pi); up = lambda v: .07 * max(0, math.cos(v)); g = 1 - pull
    def foot(X, off, u, back): w = .15 if back else .13; path(c, ('M', X - w * .8, -.30), ('C', X - w + off * .3, -.18, X - w * .9 + off, -.08 - u, X - w * .85 + off, .0 - u), ('L', X + w * 1.0 + off, .0 - u), ('C', X + w * 1.1 + off, -.10 - u, X + w * .9 + off * .3, -.20, X + w * .9, -.32), 'Z'); fs(SKIND, lw); [(path(c, ('M', X + off + w * (.15 + .32 * i), .0 - u), ('L', X + off + w * (.30 + .32 * i), -.055 - u)), stroke_(c, ink, lw * .7)) for i in range(3)] if sketch is None else None
    if g > .3: foot(.44, b, up(ph + math.pi), False); foot(-.46, a, up(ph), True)
    path(c, ('M', -.90, -.24), ('C', -1.02, -.20, -1.08, -.10, -1.10 + .04 * pull, -.05), ('C', -1.0, -.08, -.92, -.12, -.84, -.16), 'Z'); fs(SKIND, lw * .8) if g > .3 else None
    hx, hy = lerp(.60, 1.16, g), lerp(-.32, -.52 - .30 * neck, g)
    if g > .15:
        path(c, ('M', .62, -.16), ('C', .82, -.14, hx - .12, hy + .26, hx - .02, hy + .16), ('L', hx - .16, hy - .14), ('C', hx - .32, hy + .02, .80, -.40, .60, -.42), 'Z'); fs(SKIND, lw)
        jaw = .10 * talk + .03 * chew * (1 + math.sin(t * 9.5)); path(c, ('M', hx - .10, hy + .06), ('C', hx - .06, hy + .20 + jaw, hx + .14, hy + .17 + jaw, hx + .25, hy + .09 + jaw), ('L', hx + .20, hy + .03), 'Z'); fs(SKIND, lw * .8)
        path(c, ('M', hx - .20, hy - .02), ('C', hx - .22, hy - .24, hx + .02, hy - .28, hx + .14, hy - .22), ('C', hx + .30, hy - .16, hx + .36, hy - .02, hx + .32, hy + .12), ('C', hx + .22, hy + .06, hx + .08, hy + .10, hx - .08, hy + .12), ('C', hx - .16, hy + .12, hx - .20, hy + .06, hx - .20, hy - .02), 'Z'); fs(SKINT, lw)
        if sketch is None:
            ex, ey, R_ = hx + .05, hy - .08, .088; L_ = clamp(lid + blink); c.new_path(); c.arc(ex, ey, R_, 0, 7); fillc(c, q('F6F0DC')); c.save(); c.new_path(); c.arc(ex, ey, R_, 0, 7); c.clip(); oval(c, ex + .025 + .03 * look, ey + .01, .045, .052); fillc(c, (.05, .04, .08)); c.rectangle(ex - .1, ey - .1, .2, .1 - R_ + 2 * R_ * L_); fillc(c, q(SKIND)); line(c, [(ex - .1, ey - R_ + 2 * R_ * L_), (ex + .1, ey - R_ + 2 * R_ * L_)], lw * .7, ink); c.restore(); c.new_path(); c.arc(ex, ey, R_, 0, 7); stroke_(c, ink, lw * .8); oval(c, hx + .285, hy - .055, .014, .020); fillc(c, ink)
            if stem > .02: stem46(c, hx + .26, hy + .10, .34 * stem, -.35 + .14 * math.sin(t * 2.1) + .12 * chew * math.sin(t * 9.5), t, lit, bite)
    D = (('M', -.98, -.22), ('C', -.98, -.62, -.56, -1.02, .04, -1.0), ('C', .52, -.98, .86, -.62, .84, -.26), ('C', .60, -.13, -.70, -.10, -.98, -.22), 'Z'); path(c, ('M', -.86, -.20), ('C', -.60, -.06, .50, -.06, .74, -.22), 'Z'); fs('D8C48A', lw); path(c, *D); fs(SHELL, lw)
    if sketch is None:
        c.save(); path(c, *D); c.clip(); lgrad(c, 0, -1.0, 0, 0, ((0, q(SHELLH), .55), (.5, q(SHELL), 0), (1, q(SHELLD), .85))); c.paint()
        for Q in (((-.62, -.80), (-.30, -.58), (-.36, -.30), (-.80, -.26)), ((-.30, -.58), (.10, -.60), (.16, -.30), (-.36, -.30)), ((.10, -.60), (.48, -.72), (.66, -.34), (.16, -.30)), ((-.62, -.80), (-.24, -.98), (-.30, -.58)), ((-.24, -.98), (.20, -1.0), (.10, -.60), (-.30, -.58)), ((.20, -1.0), (.48, -.72), (.10, -.60))): poly(c, Q); stroke_(c, ink, lw * .8, .75)
        for X, Y, k in ((-.52, -.48, 1), (-.10, -.44, 1), (.36, -.48, 1), (-.04, -.80, .9)): [(c.new_path(), [c.line_to(X + math.cos(v) * z * k * 1.2, Y + math.sin(v) * z * k) for v in [math.pi / 6 + math.pi / 3 * j for j in range(6)]], c.close_path(), (fillc(c, q(SHELLH), .55) if i else stroke_(c, q(SHELLH), lw * .6, .75))) for i, z in enumerate((.125, .07))]
        path(c, ('M', -1.0, -.32), ('C', -.60, -.20, .50, -.22, .90, -.36)); stroke_(c, ink, lw * .8, .8); [line(c, [(-.86 + .19 * i, -.30 + .06 * math.sin(math.pi * (i + 1) / 10) - .02 * (i > 6)), (-.86 + .19 * i, -.14)], lw * .6, ink, .7) for i in range(9)]
        if rim > .02: [(path(c, *D), stroke_(c, 'FF9A3C', w, al * rim)) for w, al in ((.20, .28), (.11, .45), (.055, .9))]
        c.restore(); path(c, *D); stroke_(c, ink, lw)
    if g > .3: foot(.46, a, up(ph), False); foot(-.42, b, up(ph + math.pi), True)
    c.restore()

# ---------------- his house ----------------
def half46(c, x, y, a, b): path(c, ('M', x - a, y), ('C', x - a * 1.04, y - b * 1.30, x + a * 1.04, y - b * 1.30, x + a, y), ('C', x + a * .62, y + b * .15, x - a * .62, y + b * .15, x - a, y), 'Z')
def sign46(c, x, y, s, word='OPEN', rot=0.0, lit=1.0, ribbon=0.0, t=0.0, flip=1.0, burnt=0.0):
    """A stick with a board on it. x, y: its foot; s: its height."""
    ink = mink(lit); q = lambda v: mix(mt(v, lit), (.08, .06, .10), .62 * burnt); c.save(); c.translate(x, y); c.rotate(rot); line(c, [(0, 4), (0, -s)], s * .115, ink); line(c, [(0, 2), (0, -s)], s * .055, q('8A6246')); c.translate(0, -s * .74); c.scale(max(.03, abs(flip)), 1)
    poly(c, [(-s * .52, -s * .21), (s * .50, -s * .25), (s * .54, s * .15), (-s * .49, s * .19)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs46(c, q('D9A868'), s * .050, ink); [line(c, [(-s * .44, -s * .12 + s * .14 * i), (s * .2 + s * .1 * i, -s * .13 + s * .14 * i)], s * .014, ink, .35) for i in range(3)]; c.save(); c.rotate(-.03); text(c, word, 0, s * .105, s * (.34 if len(word) < 5 else .225), mix(rgb('3A2430'), ink, .3)); c.restore(); c.restore()
    if ribbon > .02: bow(c, x + math.sin(rot) * s * 1.02, y - s * 1.0 * math.cos(rot), s * .34 * ribbon, t, .6, clamp(lit + .15), ink)
def door46(c, x, y, a, tod='blaze', t=0.0, inside=None, glow_=0.0, word=None, mound=True, seed=1, fill=None, burnt=0.0, sign=None, grass=True, front=True):
    """The hole from outside: half a moon, flat at the bottom, with a yard of bare sand. x, y: the middle of its sill; a: half its width. inside(c): who is in it."""
    P = P46(tod); S_ = P['sand']; b = a * .86; lit = P['lit']; ink = mink(lit)
    if mound: path(c, ('M', x - a * 3.3, y + a * .34), ('C', x - a * 2.2, y - a * .2, x - a * 1.6, y - a * 1.72, x, y - a * 1.72), ('C', x + a * 1.6, y - a * 1.72, x + a * 2.2, y - a * .2, x + a * 3.3, y + a * .34), 'Z'); lgrad(c, 0, y - a * 1.7, 0, y + a * .4, ((0, mix(rgb(S_[0]), rgb(P['hi']), .3)), (.5, S_[1]), (1, mix(rgb(S_[1]), rgb(S_[2]), .4)))); c.fill()
    if grass and mound: [tuft46(c, x + a * u, y - a * (1.70 - .62 * u * u), a * .62, P, seed * 9 + i, t, hi=.7) for i, u in enumerate((-1.25, -.85, -.42, .0, .42, .85, 1.25))]
    if front: path(c, ('M', x - a * 1.05, y), ('C', x - a * 1.6, y + a * .5, x - a * 2.5, y + a * .9, x - a * 2.6, y + a * 1.1), ('L', x + a * 2.6, y + a * 1.1), ('C', x + a * 2.5, y + a * .9, x + a * 1.6, y + a * .5, x + a * 1.05, y), 'Z'); lgrad(c, 0, y, 0, y + a * 1.1, ((0, mix(rgb(S_[0]), (1, 1, 1), .22), .95), (1, S_[1], 0))); c.fill()
    half46(c, x, y, a, b); lgrad(c, 0, y - b, 0, y + b * .1, ((0, fill or (.05, .03, .09)), (1, fill or (.13, .08, .15)))); c.fill()
    c.save(); half46(c, x, y, a, b); c.clip()
    if glow_ > .02: soft(c, x, y - b * .3, a * 1.3, b * 1.2, rgb('FFC66A'), glow_)
    if inside: inside(c)
    c.restore(); half46(c, x, y, a, b); stroke_(c, ink, a * .075)
def roots46(c, x0, x1, y, h, seed, col, a=.7, n=9, t=0.0):
    R = random.Random(seed)
    for i in range(n): x = lerp(x0, x1, R.random()); L_ = h * R.uniform(.3, 1); c.new_path(); c.move_to(x, y); c.curve_to(x + R.uniform(-20, 20), y + L_ * .4, x + R.uniform(-30, 30), y + L_ * .7, x + R.uniform(-26, 26) + 4 * math.sin(t + i), y + L_); stroke_(c, col, R.uniform(3, 7), a)
def in46(c, t, out=None, ex=540, ey=690, ea=190, light='FF8A34', k=1.0, warm=0.0, base=('150C22', '6A4238', 'E8A868'), sway=0.0, roots=True):
    """From the end of the hole toward its door. out(c): what one sees through the door (it is clipped); light, k: the colour and the strength of what comes in; warm: a lamp in the hole."""
    col0, col1, col2 = [rgb(q) for q in base]; L_ = rgb(light); vy = ey - .386 * ea; N = 12; flo = mix(mix(col0, col1, .20), rgb('8A5A34'), .62 * warm); c.set_source_rgb(*flo); c.paint()
    for i in range(N):
        u = i / (N - 1); A = math.exp(lerp(math.log(1560), math.log(ea), u)); X = lerp(540, ex, u ** .5); Y = vy + .386 * A; col = mix(mix(col0, col1, ramp(u, .05, .72)), col2, ramp(u, .52, 1.0) * (.25 + .75 * k)); col = mix(col, mul46(col, L_), .55 * k); col = mix(col, rgb('E0A05A'), .60 * warm * (.35 + .65 * u)); half46(c, X, Y, A, A * .92); lgrad(c, 0, Y - A * .9, 0, Y + A * .1, ((0, mix(col, INK, .30)), (.75, col), (1, mix(col, (1, .85, .6), .10 + .16 * u * k)))); c.fill()
        half46(c, X, Y, A, A * .92); stroke_(c, mix(col, (1, .8, .55), .10 + .30 * u * max(k, warm)), 6 * (1.5 - u), .55)
        if roots and i in (2, 4, 6): [(c.new_path(), c.move_to(X + A * m, Y - A * .90 * (1 - m * m * 1.05) ** .5), c.curve_to(X + A * m + 14, Y - A * .90 * (1 - m * m) ** .5 + A * .08, X + A * m - 18, Y - A * .90 * (1 - m * m) ** .5 + A * .14, X + A * m + 8 * math.sin(t * .8 + m * 9), Y - A * .90 * (1 - m * m) ** .5 + A * lerp(.14, .24, abs(math.sin(m * 37)))), stroke_(c, mix(col, INK, .45), 9 * (1.2 - u), .8)) for m in (-.62, -.34, -.10, .22, .50, .70)]
    c.save(); half46(c, ex, ey, ea, ea * .92); c.clip(); (out(c) if out else c.paint()); c.restore()
    if k > .02: soft(c, ex, ey - ea * .2, ea * 2.6, ea * 2.1, L_, .34 * k); path(c, ('M', ex - ea * .94, ey + 6), ('L', ex + ea * .94, ey + 6), ('L', ex + ea * 2.7, 1500), ('L', ex - ea * 2.7, 1500), 'Z'); lgrad(c, 0, ey, 0, 1420, ((0, L_, .42 * k), (1, L_, 0))); c.fill()
def mul46(a, b): return tuple(x * y for x, y in zip(a, b))

# ---------------- the guests ----------------
def geye46(c, x, y, r, look=(0, 0), blink=0.0, lit=1.0, lw=.03, wide=0.0, lid=0.0, col=None):
    ink = mink(lit)
    if blink > .6: line(c, [(x - r, y), (x + r, y)], lw * 1.1, ink); return
    if wide > .02 or col: c.new_path(); c.arc(x, y, r * (1.25 + .35 * wide), 0, 7); fs46(c, mt(col or 'FFFFFF', lit), lw * .8, ink); oval(c, x + look[0] * r * .45, y + look[1] * r * .45, r * (.62 - .16 * wide), r * (.72 - .16 * wide)); fillc(c, (.04, .03, .09))
    else: oval(c, x + look[0] * r * .30, y + look[1] * r * .25, r, r * 1.18); fillc(c, (.04, .03, .09))
    oval(c, x + look[0] * r * .4 + r * .30, y + look[1] * r * .3 - r * .42, r * .32, r * .34); fillc(c, (1, 1, 1), .95)
    if lid > .02: c.save(); c.rectangle(x - r * 1.7, y - r * 1.8, r * 3.4, r * 3.6 * lid); c.clip(); c.new_path(); c.arc(x, y, r * 1.35, 0, 7); fs46(c, mt('8A6A4A', lit), lw * .8, ink); c.restore()
def guest46(c, kind, x, y, s, t=0.0, lit=1.0, look=(0, 0), blink=0.0, wide=0.0, mood=0.0, hands=None, tilt=0.0, rim=0.0, zz=False, face=1, **k):
    """Somebody who needs a hole tonight, sitting, from the front. x, y: the ground; s: how tall. wide: big eyes; mood: 1 happy, -1 worried. kinds: rabbit, mouse, frog, skunk, dillo, coon."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .030; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); br = .010 * math.sin(t * 2.2 + x)
    B = {'rabbit': ('B58F68', 'F2E2C8'), 'mouse': ('9C8C92', 'F4ECEA'), 'frog': ('8E9A62', 'E8E6B8'), 'skunk': ('343048', 'FBFAFF'), 'dillo': ('A98E86', 'E6CDBE'), 'coon': ('8C8896', 'E8E4EC')}[kind]; col, bel = B
    smile = lambda X, Y, w: (path(c, ('M', X - w, Y - w * .3 * mood), ('C', X - w * .4, Y + w * .8 * mood, X + w * .4, Y + w * .8 * mood, X + w, Y - w * .3 * mood)), stroke_(c, ink, lw * .8))
    if kind == 'rabbit':
        for m in (-1, 1): e = .10 * m + .05 * math.sin(t * 1.4 + m) - .10 * mood * m * 0; c.save(); c.translate(m * .10, -.80); c.rotate(m * .16 + .06 * math.sin(t * 1.7 + m * 2) + (m * .5 if mood < -.4 else 0)); oval(c, 0, -.20, .068, .22); fs46(c, q(col), lw, ink); oval(c, 0, -.18, .032, .15); fillc(c, q('F0B0A8')); c.restore()
        path(c, ('M', -.24, 0), ('C', -.34, -.30, -.18, -.52, 0, -.52), ('C', .18, -.52, .34, -.30, .24, 0), 'Z'); fs46(c, q(col), lw, ink); oval(c, 0, -.20, .13, .19 + br); fillc(c, q(bel)); [(oval(c, m * .17, -.035, .13, .052), fs46(c, q(mix(rgb(col), (1, 1, 1), .12)), lw, ink)) for m in (-1, 1)]
        oval(c, 0, -.66 + br, .225, .205); fs46(c, q(col), lw, ink); [(oval(c, m * .055, -.585 + br, .070, .056), fillc(c, q(bel))) for m in (-1, 1)]; [geye46(c, m * .105, -.69 + br, .036, look, blink, lit, lw, wide) for m in (-1, 1)]; oval(c, 0, -.625 + br, .026, .018); fillc(c, q('F08A94')); line(c, [(0, -.61 + br), (0, -.585 + br)], lw * .6, ink); rr(c, -.022, -.575 + br, .044, .040, .008); fs46(c, (1, 1, 1), lw * .4, ink); [line(c, [(m * .10, -.60 + .03 * j + br), (m * .25, -.63 + .05 * j + br)], lw * .35, ink, .6) for m in (-1, 1) for j in (0, 1)]
        H_ = hands or ((-.09, -.34), (.09, -.34)); [(line(c, [(m * .16, -.42), H_[i]], .10, ink), line(c, [(m * .16, -.42), H_[i]], .056, q(col))) for i, m in enumerate((-1, 1))]
    elif kind == 'mouse':
        c.new_path(); c.move_to(.24, -.06); c.curve_to(.62, .02, .66, -.40, .52 + .04 * math.sin(t * 2), -.52); stroke_(c, ink, .062); c.new_path(); c.move_to(.24, -.06); c.curve_to(.62, .02, .66, -.40, .52 + .04 * math.sin(t * 2), -.52); stroke_(c, q('E8A6A6'), .030)
        path(c, ('M', -.26, 0), ('C', -.36, -.30, -.18, -.50, 0, -.50), ('C', .18, -.50, .36, -.30, .26, 0), 'Z'); fs46(c, q(col), lw, ink); oval(c, 0, -.18, .15, .18 + br); fillc(c, q(bel)); [(oval(c, m * .13, -.02, .10, .038), fs46(c, q('F2B4B0'), lw * .8, ink)) for m in (-1, 1)]
        [(c.new_path(), c.arc(m * .235, -.86 + br, .175, 0, 7), fs46(c, q(col), lw, ink), c.new_path(), c.arc(m * .235, -.85 + br, .115, 0, 7), fillc(c, q('F2B4B0'))) for m in (-1, 1)]; path(c, ('M', -.27, -.66 + br), ('C', -.28, -.86 + br, .28, -.86 + br, .27, -.66 + br), ('C', .26, -.50 + br, .10, -.43 + br, 0, -.43 + br), ('C', -.10, -.43 + br, -.26, -.50 + br, -.27, -.66 + br), 'Z'); fs46(c, q(col), lw, ink); oval(c, 0, -.50 + br, .11, .062); fillc(c, q(bel)); [geye46(c, m * .115, -.655 + br, .046, look, blink, lit, lw, wide) for m in (-1, 1)]; oval(c, 0, -.545 + br, .036, .027); fillc(c, q('F0708A')); smile(0, -.485 + br, .040); [line(c, [(m * .09, -.52 + .025 * j + br), (m * .30, -.55 + .05 * j + br)], lw * .3, ink, .6) for m in (-1, 1) for j in (0, 1, 2)]
        H_ = hands or ((-.055, -.30), (.055, -.30)); [(line(c, [(m * .17, -.37), H_[i]], .078, ink), line(c, [(m * .17, -.37), H_[i]], .042, q(col)), c.new_path(), c.arc(*H_[i], .030, 0, 7), fs46(c, q('F2B4B0'), lw * .6, ink)) for i, m in enumerate((-1, 1))]
    elif kind == 'frog':
        [(path(c, ('M', m * .20, -.05), ('C', m * .52, -.40, m * .62, -.10, m * .50, 0), ('L', m * .16, 0), 'Z'), fs46(c, q(col), lw, ink)) for m in (-1, 1)]; path(c, ('M', -.34, 0), ('C', -.42, -.40, -.30, -.60, 0, -.60), ('C', .30, -.60, .42, -.40, .34, 0), 'Z'); fs46(c, q(col), lw, ink); oval(c, 0, -.16, .23, .17 + br * 2); fillc(c, q(bel)); [(oval(c, X, Y, .050, .036), fillc(c, q('5E6A42'), .8)) for X, Y in ((-.26, -.40), (.25, -.42), (-.12, -.52), (.10, -.535), (.30, -.27), (-.31, -.25))]
        [(c.new_path(), c.arc(m * .18, -.62, .125, 0, 7), fs46(c, q(col), lw, ink), geye46(c, m * .18, -.63, .062, look, blink, lit, lw, max(.05, wide), 0, 'F6D87A')) for m in (-1, 1)]; path(c, ('M', -.25, -.38 + .03 * mood), ('C', -.12, -.33 + .07 * mood, .12, -.33 + .07 * mood, .25, -.38 + .03 * mood)); stroke_(c, ink, lw)
        [(line(c, [(m * .22, -.22), (m * .17, -.02)], .10, ink), line(c, [(m * .22, -.22), (m * .17, -.02)], .056, q(col)), [line(c, [(m * .17, -.02), (m * .17 + d, .015)], .030, ink) for d in (-.06, 0, .06)]) for m in (-1, 1)]
    elif kind == 'skunk':
        path(c, ('M', .16, -.05), ('C', .62, .02, .74, -.40, .56, -.82), ('C', .46, -1.12, .10, -1.10, .14, -.86), ('C', .20, -.70, .34, -.50, .16, -.30), 'Z'); fs46(c, q(col), lw, ink); path(c, ('M', .42, -.16), ('C', .56, -.36, .52, -.66, .40, -.90)); stroke_(c, q(bel), .12)
        path(c, ('M', -.24, 0), ('C', -.33, -.30, -.18, -.50, 0, -.50), ('C', .18, -.50, .33, -.30, .24, 0), 'Z'); fs46(c, q(col), lw, ink); oval(c, 0, -.16, .11, .15); fillc(c, q('5A5470')); [(oval(c, m * .15, -.025, .11, .045), fs46(c, q(col), lw, ink)) for m in (-1, 1)]; [(c.new_path(), c.arc(m * .19, -.80 + br, .075, 0, 7), fs46(c, q(col), lw, ink)) for m in (-1, 1)]
        path(c, ('M', -.26, -.62 + br), ('C', -.28, -.86 + br, .28, -.86 + br, .26, -.62 + br), ('C', .24, -.48 + br, .10, -.42 + br, 0, -.42 + br), ('C', -.10, -.42 + br, -.24, -.48 + br, -.26, -.62 + br), 'Z'); fs46(c, q(col), lw, ink); path(c, ('M', -.055, -.80 + br), ('C', -.03, -.70 + br, -.02, -.62 + br, 0, -.56 + br), ('C', .02, -.62 + br, .03, -.70 + br, .055, -.80 + br), 'Z'); fillc(c, q(bel)); [(c.new_path(), c.arc(m * .115, -.63 + br, .062, 0, 7), fillc(c, q('F4F2FA')), geye46(c, m * .115, -.63 + br, .038, look, blink, lit, lw, 0)) for m in (-1, 1)]; oval(c, 0, -.50 + br, .040, .030); fillc(c, q('F08A9A')); smile(0, -.455 + br, .036)
    elif kind == 'dillo':
        path(c, ('M', -.34, 0), ('C', -.44, -.44, -.26, -.72, 0, -.72), ('C', .26, -.72, .44, -.44, .34, 0), 'Z'); fs46(c, q(col), lw, ink); c.save(); path(c, ('M', -.34, 0), ('C', -.44, -.44, -.26, -.72, 0, -.72), ('C', .26, -.72, .44, -.44, .34, 0), 'Z'); c.clip(); [(path(c, ('M', -.5, -.12 - .11 * j), ('C', -.2, -.26 - .11 * j, .2, -.26 - .11 * j, .5, -.12 - .11 * j)), stroke_(c, q('7C655F'), lw * 1.1)) for j in range(6)]; c.restore(); [(oval(c, m * .15, -.02, .10, .042), fs46(c, q(bel), lw, ink)) for m in (-1, 1)]
        [(c.save(), c.translate(m * .11, -.66 + br), c.rotate(m * .28), oval(c, 0, -.12, .058, .15), fs46(c, q(bel), lw, ink), c.restore()) for m in (-1, 1)]; path(c, ('M', -.18, -.56 + br), ('C', -.20, -.74 + br, .20, -.74 + br, .18, -.56 + br), ('C', .15, -.42 + br, .06, -.26 + br, 0, -.25 + br), ('C', -.06, -.26 + br, -.15, -.42 + br, -.18, -.56 + br), 'Z'); fs46(c, q('C4A79C'), lw, ink); [geye46(c, m * .10, -.56 + br, .034, look, blink, lit, lw, wide) for m in (-1, 1)]; oval(c, 0, -.285 + br, .032, .024); fillc(c, q('E88A94'))
    elif kind == 'coon':
        [(path(c, ('M', m * .10, -.78 + br), ('L', m * .26, -.96 + br), ('L', m * .30, -.70 + br), 'Z'), fs46(c, q(col), lw, ink)) for m in (-1, 1)]; path(c, ('M', -.26, 0), ('C', -.36, -.30, -.18, -.50, 0, -.50), ('C', .18, -.50, .36, -.30, .26, 0), 'Z'); fs46(c, q(col), lw, ink); oval(c, 0, -.18, .14, .17); fillc(c, q(bel)); [(oval(c, m * .15, -.03, .11, .045), fs46(c, q('4A4458'), lw, ink)) for m in (-1, 1)]
        path(c, ('M', -.30, -.62 + br), ('C', -.30, -.88 + br, .30, -.88 + br, .30, -.62 + br), ('C', .26, -.48 + br, .10, -.42 + br, 0, -.42 + br), ('C', -.10, -.42 + br, -.26, -.48 + br, -.30, -.62 + br), 'Z'); fs46(c, q(col), lw, ink); [(oval(c, m * .14, -.64 + br, .115, .080, m * .35), fillc(c, q('3A3448')), geye46(c, m * .13, -.64 + br, .034, look, blink, lit, lw, .3 + wide)) for m in (-1, 1)]; oval(c, 0, -.52 + br, .10, .075); fillc(c, q(bel)); oval(c, 0, -.555 + br, .036, .026); fillc(c, ink); smile(0, -.485 + br, .036)
    if zz: pass
    c.restore()
def snake46(c, x, y, s, t=0.0, lit=1.0, look=(0, 0), blink=0.0, tongue=0.0, mood=1.0, up=1.0, tilt=0.0, face=1, coils=True, lid=0.0):
    """An indigo snake: long, black like polish, a red chin, and very polite. x, y: the ground; s: how high she holds her head."""
    ink = mink(lit); q = lambda v: mt(v, lit); W_ = s * .15; B, H_ = '2C2A52', '8E8CD8'
    def tube(P_, w):
        for ww, col, a, o in ((w + s * .050, None, 1, 0), (w, B, 1, 0), (w * .22, H_, .8, -w * .20)): Q = [(p[0] + o * face, p[1] + o) for p in P_]; c.new_path(); c.move_to(*Q[0]); [c.line_to(*p) for p in Q[1:]]; stroke_(c, ink if col is None else q(col), ww, a)
    if coils: [tube([(x + math.cos(a) * r, y - h + math.sin(a) * r * .30) for a in [math.pi * 2 * i / 30 for i in range(31)]], W_) for r, h in ((s * .46, s * .06), (s * .36, s * .17), (s * .25, s * .28))]
    sw = .05 * math.sin(t * 1.6); hx, hy = x + s * (.10 * face + sw + math.sin(tilt) * .5), y - s * (.40 + .60 * up); P_ = [(x + s * .16 * math.sin(math.pi * u * 1.35) * face * (1 - u * .4) + (hx - x) * u, lerp(y - s * .30, hy, u)) for u in [i / 16 for i in range(17)]]; tube(P_, W_)
    c.save(); c.translate(hx, hy); c.rotate(tilt * .5); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .026
    if tongue > .02: k = tongue; line(c, [(0, .10), (.01, .10 + .13 * k)], .020, q('F0506A')); [line(c, [(.01, .10 + .13 * k), (.01 + m * .035, .10 + .19 * k)], .014, q('F0506A')) for m in (-1, 1)]
    path(c, ('M', -.17, -.02), ('C', -.20, -.18, -.08, -.22, 0, -.22), ('C', .08, -.22, .20, -.18, .17, -.02), ('C', .15, .10, .06, .15, 0, .15), ('C', -.06, .15, -.15, .10, -.17, -.02), 'Z'); fs46(c, q(B), lw, ink); path(c, ('M', -.12, .06), ('C', -.06, .15, .06, .15, .12, .06), ('C', .04, .10, -.04, .10, -.12, .06), 'Z'); fillc(c, q('E0584E')); oval(c, -.05, -.16, .07, .025, -.3); fillc(c, q(H_), .7)
    path(c, ('M', -.12, .045), ('C', -.05, .045 + .055 * mood, .05, .045 + .055 * mood, .12, .045)); stroke_(c, ink, lw * .8); [geye46(c, m * .092, -.055, .042, look, blink, lit, lw * .9, .15, lid, 'F6E08A') for m in (-1, 1)]; c.restore(); return hx, hy
# ---------------- everybody runs ----------------
def run46(c, kind, x, y, s, ph, t=0.0, lit=1.0, face=1, rim=0.0, look=.3, shadow=1.0):
    """The same animals from the side, as fast as they can. x, y: the ground under the middle; s: nose to rump; ph: where they are in a leap."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .032; up = .15 * abs(math.sin(ph)) * (.4 if kind in ('dillo', 'skunk') else 1); st = math.sin(ph); (oval(c, x, y, s * .46, s * .045), fillc(c, (0, 0, .04), .30 * shadow)) if shadow else None; c.save(); c.translate(x, y - up * s); c.scale(s * face, s); c.rotate(-.10 * math.cos(ph)); c.set_line_join(cairo.LINE_JOIN_ROUND)
    C = {'rabbit': ('B58F68', 'F2E2C8'), 'mouse': ('9C8C92', 'F4ECEA'), 'skunk': ('343048', 'FBFAFF'), 'dillo': ('A98E86', 'E6CDBE'), 'coon': ('8C8896', 'E8E4EC')}[kind]; col, bel = C; L_ = {'rabbit': .36, 'mouse': .22, 'skunk': .22, 'dillo': .20, 'coon': .30}[kind]; by = -L_ - .14
    def leg(X, a, w=.085, k=1.0): f = (X + math.sin(a) * L_ * 1.15 * k, by + .10 + math.cos(a) * L_ * k); kn = joint(X, by + .04, *f, L_ * .62, L_ * .62, -1); line(c, [(X, by + .04), kn, f, (f[0] + .07, f[1] + .01)], w + lw * 1.7, ink); line(c, [(X, by + .04), kn, f, (f[0] + .07, f[1] + .01)], w, q(mix(rgb(col), INK, .12)))
    a, b = 1.05 * st, -1.05 * math.sin(ph + .7); leg(-.26, b * .9, .10); leg(.24, a * .9, .075)
    if kind == 'skunk': path(c, ('M', -.36, by), ('C', -.70, by - .02, -.86, by - .30, -.74, by - .56), ('C', -.66, by - .72, -.42, by - .62, -.46, by - .44), ('C', -.48, by - .30, -.40, by - .22, -.26, by - .16), 'Z'); fs46(c, q(col), lw, ink); path(c, ('M', -.44, by - .06), ('C', -.62, by - .14, -.68, by - .34, -.60, by - .52)); stroke_(c, q(bel), .085)
    if kind == 'coon': P_ = [(-.36 - .42 * u, by - .02 - .16 * math.sin(u * 2.4 + ph)) for u in [i / 10 for i in range(11)]]; line(c, P_, .20, ink); line(c, P_, .15, q(col)); [line(c, P_[i:i + 2], .15, q('4A4458')) for i in (1, 4, 7)]; line(c, P_[-2:], .13, q('4A4458'))
    if kind == 'mouse': P_ = [(-.36 - .5 * u, by + .05 - .12 * math.sin(u * 4 + ph)) for u in [i / 10 for i in range(11)]]; line(c, P_, .060, ink); line(c, P_, .030, q('E8A6A6'))
    if kind == 'dillo': P_ = [(-.38, by + .06), (-.60, by + .10), (-.80, by + .04)]; line(c, P_, .085, ink); line(c, P_, .045, q(bel))
    if kind == 'dillo':
        D = (('M', -.44, by + .16), ('C', -.50, by - .22, -.14, by - .32, .06, by - .28), ('C', .26, by - .24, .36, by - .06, .34, by + .16), 'Z'); path(c, *D); fs46(c, q(col), lw, ink); c.save(); path(c, *D); c.clip(); [(path(c, ('M', -.34 + .11 * i, by - .4), ('C', -.40 + .11 * i, by - .1, -.38 + .11 * i, by, -.32 + .11 * i, by + .2)), stroke_(c, q('7C655F'), lw)) for i in range(6)]; c.restore()
    else: oval(c, -.02, by, .40 + .03 * st, .185); fs46(c, q(col), lw, ink); oval(c, .02, by + .09, .26, .07); fillc(c, q(bel), .8 if kind != 'skunk' else 0)
    if kind == 'skunk': path(c, ('M', -.38, by - .08), ('C', -.2, by - .20, .1, by - .20, .30, by - .12)); stroke_(c, q(bel), .065)
    leg(-.18, b, .10); leg(.30, a, .075)
    if kind == 'rabbit': c.new_path(); c.arc(-.42, by - .04, .085, 0, 7); fs46(c, q('FFFFFF'), lw, ink)
    hx, hy = .46, by - (.20 if kind != 'dillo' else .10); c.save(); c.translate(hx, hy); c.rotate(.06 * st)
    if kind == 'rabbit': [(c.save(), c.translate(-.06 + .05 * i, -.10), c.rotate(-1.15 + .16 * i + .10 * math.sin(ph + i)), oval(c, 0, -.20, .052, .20), fs46(c, q(col), lw, ink), oval(c, .004, -.18, .024, .13), fillc(c, q('F0B0A8')), c.restore()) for i in (0, 1)]
    if kind == 'mouse': [(c.new_path(), c.arc(-.08 + .12 * i, -.15, .12, 0, 7), fs46(c, q(col), lw, ink), c.new_path(), c.arc(-.08 + .12 * i, -.145, .075, 0, 7), fillc(c, q('F2B4B0'))) for i in (0, 1)]
    if kind in ('skunk', 'coon'): [(c.new_path(), c.arc(-.07 + .13 * i, -.14, .060, 0, 7), fs46(c, q(col), lw, ink)) for i in (0, 1)]
    if kind == 'dillo': [(c.save(), c.translate(-.06 + .06 * i, -.08), c.rotate(-.6 + .3 * i), oval(c, 0, -.10, .045, .12), fs46(c, q(bel), lw, ink), c.restore()) for i in (0, 1)]; path(c, ('M', -.14, -.10), ('C', .02, -.16, .16, -.06, .30, .07), ('C', .30, .12, .24, .13, .10, .12), ('C', -.04, .12, -.16, .06, -.14, -.10), 'Z'); fs46(c, q('C4A79C'), lw, ink); c.new_path(); c.arc(.30, .08, .026, 0, 7); fillc(c, q('E88A94'))
    else: path(c, ('M', -.17, -.02), ('C', -.18, -.18, .04, -.20, .12, -.13), ('C', .20, -.07, .25, .0, .25, .05), ('C', .22, .13, .06, .16, -.04, .14), ('C', -.13, .12, -.17, .06, -.17, -.02), 'Z'); fs46(c, q(col), lw, ink); (path(c, ('M', -.15, -.10), ('C', -.02, -.15, .10, -.10, .22, .01)), stroke_(c, q(bel), .045)) if kind == 'skunk' else None; (oval(c, .05, -.02, .085, .052, .3), fillc(c, q('3A3448'))) if kind == 'coon' else None; c.new_path(); c.arc(.25, .035, .028, 0, 7); fillc(c, q('F0708A') if kind != 'coon' else ink)
    ex, ey = (.04, -.03); c.new_path(); c.arc(ex, ey, .058, 0, 7); fs46(c, q('FFFFFF'), lw * .7, ink); c.new_path(); c.arc(ex + .022 * look, ey, .028, 0, 7); fillc(c, (.04, .03, .09)); c.restore()
    if rim > .02: path(c, ('M', -.38, by - .08), ('C', -.2, by - .24, .1, by - .24, .34, by - .10)); stroke_(c, 'FFB050', .030, .8 * rim)
    c.restore()
def slither46(c, x, y, s, t, lit=1.0, face=1, v=9.0):
    """The snake is in a hurry, too."""
    ink = mink(lit); q = lambda k: mt(k, lit); P_ = [(x + face * s * (u - .5), y - s * .035 + s * .075 * math.sin(u * 15 - t * v) * (1 - .35 * u) - s * .10 * max(0, u - .86) / .14) for u in [i / 40 for i in range(41)]]; W_ = lambda i: s * .062 * min(1, .3 + i / 9)
    for w0, col, dy in ((1.45, None, 0), (1.0, '2C2A52', 0), (.25, '8E8CD8', -.2)): [line(c, [(a[0], a[1] + dy * W_(i)), (b[0], b[1] + dy * W_(i))], W_(i) * w0, ink if col is None else q(col)) for i, (a, b) in enumerate(zip(P_, P_[1:]))]
    hx, hy = P_[-1]; oval(c, hx + face * s * .035, hy, s * .060, s * .042, -.1 * face); fs46(c, q('2C2A52'), s * .012, ink); c.new_path(); c.arc(hx + face * s * .045, hy - s * .016, s * .015, 0, 7); fs46(c, 'F6E08A', s * .006, ink); path(c, ('M', hx + face * s * .03, hy + s * .02), ('L', hx + face * s * .09, hy + s * .012)); stroke_(c, q('E0584E'), s * .010)
def owlfly46(c, x, y, s, t, lit=1.0, face=1, v=13.0):
    """The burrowing owl, who could fly anywhere and would rather have a hole."""
    ink = mink(lit); q = lambda k: mt(k, lit); f = math.sin(t * v); lw = .045; c.save(); c.translate(x, y + s * .06 * f); c.scale(s * face, s); c.rotate(-.10); c.set_line_join(cairo.LINE_JOIN_ROUND)
    wing = lambda k: (c.save(), c.translate(0, -.06), path(c, ('M', -.12, .04), ('C', -.40, -.30 * f - .10, -.74, -.62 * f - .08, -1.0, -.56 * f), ('C', -.84, -.30 * f + .16, -.52, .10, -.10, .22), 'Z') if k < 0 else path(c, ('M', .12, .04), ('C', .30, -.36 * f - .10, .50, -.70 * f - .08, .72, -.70 * f), ('C', .62, -.36 * f + .16, .40, .08, .10, .22), 'Z'), fs46(c, q('8A6A4C'), lw, ink), c.restore())
    wing(1); path(c, ('M', -.30, .34), ('L', -.52, .52), ('L', -.18, .44), 'Z'); fs46(c, q('8A6A4C'), lw, ink); oval(c, 0, .12, .24, .32, .35); fs46(c, q('A8845E'), lw, ink); [(oval(c, dx, dy, .045, .025), fillc(c, q('F2E6CE'))) for dx, dy in ((-.06, .10), (.06, .16), (-.02, .24), (.08, .02))]; wing(-1); c.new_path(); c.arc(.14, -.22, .23, 0, 7); fs46(c, q('A8845E'), lw, ink)
    [(c.new_path(), c.arc(.08 + .19 * i, -.23, .082, 0, 7), fs46(c, q('F6D84A'), lw * .8, ink), c.new_path(), c.arc(.10 + .19 * i, -.23, .036, 0, 7), fillc(c, (.04, .03, .09))) for i in (0, 1)]; path(c, ('M', -.04, -.35), ('L', .16, -.29), ('L', .36, -.35)); stroke_(c, q('F2E6CE'), .045); poly(c, [(.14, -.17), (.21, -.17), (.175, -.09)]); fs46(c, q('E8C46A'), lw * .6, ink); c.restore()
def dust46(c, x, y, s, t, P, n=6, seed=1, face=1, a=.55):
    """What they leave behind."""
    R = random.Random(seed)
    for i in range(n): u = (t * R.uniform(1.6, 2.6) + R.random()) % 1; oval(c, x - face * s * (.4 + 1.1 * u), y - s * (.05 + .30 * u * R.random()), s * (.06 + .17 * u), s * (.05 + .13 * u)); fillc(c, mix(rgb(P['sand'][0]), (1, 1, 1), .15), a * (1 - u))
# ---------------- under the ground ----------------
CH46 = (322, 1088, 262, 118)      # the room at the end: middle and half its size
TUN46 = ((596, 742), (548, 800), (486, 858), (420, 916), (372, 980), (340, 1050))      # the way down to it
def cut46(c, t, tod='blaze', fire=1.0, front=None, fh=520, y=742, lamp=0.0, crowd=None, label=0.0, car=None, sitter=None, inside=None, door=None, pines=True, over=None, cool=1.0, dark=0.0, sign='FULL', signrib=0.0):
    """The sand cut open: above it whatever happens tonight, below it the hole and its room. fire: 0 to 1; front(x): how high it burns there; crowd(c): who is in the room; label: how much of the tape measure is out; car(c): drawn on the sand on the right; over(c): last."""
    P = P46(tod); lit = P['lit']; ink = mink(lit); sky46(c, t, tod, y, 1, fire); far46(c, P, y + 4, h=130)
    if fire > .02: flames46(c, -140, 1220, y + 12, fh * fire, t, 2, env=front)
    if pines: [pine46(c, x, y + 8, h, tod, sd, sway=math.sin(t * 1.1 + sd)) for x, h, sd in ((70, 980, 1), (1050, 900, 3), (300, 720, 5))]
    G_ = lambda x: y + 6 * math.sin(x * .013) - 34 * math.exp(-((x - 640) / 90) ** 2); X = list(range(-60, 1161, 20)); D = (('8E7090', '6E5A88', '544A7C', '3E3A68', '2A2850') if tod in ('blaze', 'embers') else ('8A7888', '6E6080', '564C72', '403A60', '2C2848') if tod == 'dawn' else ('C9A070', 'B0825E', '8E6650', '6C4C48', '4A3440'))
    poly(c, [(x, G_(x)) for x in X] + [(1160, 2000), (-60, 2000)]); fillc(c, D[0]); [(poly(c, [(x, y + h + 14 * math.sin(x * .008 + i * 2) + 5 * math.sin(x * .03 + i)) for x in X] + [(1160, 2000), (-60, 2000)]), fillc(c, D[i + 1])) for i, h in enumerate((120, 262, 430, 640))]
    line(c, [(x, G_(x)) for x in X], 34, rgb(P['sand'][0])); line(c, [(x, G_(x) + 17) for x in X], 5, rgb(P['sand'][2]), .6)
    R = random.Random(6); [(oval(c, R.uniform(0, 1080), R.uniform(y + 60, 1900), R.uniform(3, 9), R.uniform(2, 6)), fillc(c, mix(rgb(D[1]), (1, 1, 1), .22), .5)) for _ in range(70)]; roots46(c, -20, 480, y + 14, 130, 3, mix(rgb(D[2]), INK, .2), .8, 8, t); roots46(c, 700, 1100, y + 14, 170, 4, mix(rgb(D[2]), INK, .2), .8, 8, t)
    c.save(); c.translate(860, 1090); c.rotate(.4); [(path(c, ('M', 0, 40), ('C', -14 * k, 0, -26 * k, -30, -30 * k, -46)), stroke_(c, mix(rgb(D[1]), (1, 1, 1), .35), 6, .7)) for k in (-1, -.5, 0, .5, 1)]; c.new_path(); c.arc(0, -6, 48, math.pi * 1.0, 2 * math.pi); stroke_(c, mix(rgb(D[1]), (1, 1, 1), .35), 7, .7); c.restore()      # an old shell: all this was a beach
    T = TUN46; cx, cy, rx, ry = CH46; wall = mix(rgb('1C2348'), rgb('A8703C'), .60 * lamp); deep = mix(rgb('26305E'), rgb('F0B868'), .62 * lamp)
    def hole(g): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(*T[0]); [c.line_to(*p) for p in T[1:]]; c.set_line_width(118 + g); c.stroke(); oval(c, cx, cy, rx + g / 2, ry + g / 2); c.fill()
    c.save(); poly(c, [(x, G_(x) - 3) for x in X] + [(1160, 2000), (-60, 2000)]); c.clip(); c.set_source_rgb(*ink); hole(26); c.set_source_rgb(*wall); hole(0); c.restore(); c.save(); oval(c, cx, cy, rx, ry); c.clip(); lgrad(c, 0, cy - ry, 0, cy + ry, ((0, wall), (1, deep))); c.paint(); (soft(c, T[-1][0] + 20, cy - ry * .8, rx * .9, ry * 1.6, rgb('FFC66A'), .5 * lamp) if lamp > .02 else None); c.restore(); path(c, ('M', cx - rx * .86, cy + ry * .55), ('C', cx - rx * .5, cy + ry * .98, cx + rx * .5, cy + ry * .98, cx + rx * .86, cy + ry * .55)); stroke_(c, mix(deep, (1, 1, 1), .16), 6, .6)
    if fire > .02 and lamp < .5: [(soft(c, T[0][0] - 8, T[0][1] + 26, 74, 64, rgb('FF8A34'), .75 * fire * (1 - lamp)))]
    if crowd: crowd(c)
    if inside: inside(c)
    if door: door(c)
    if sign: sign46(c, 452, y + 4, 112, sign, -.05, lit, signrib, t)
    if car: car(c)
    if label > .02: Q = [(p[0] + 112, p[1] + 46) for p in T[:5]]; n = len(Q) - 1; m = label * n; i = min(n - 1, int(m)); A = Q[:i + 1] + [(lerp(Q[i][0], Q[i + 1][0], m - i), lerp(Q[i][1], Q[i + 1][1], m - i))]; [line(c, A, w, col) for w, col in ((21, INK), (10, PAPER))]; [(line(c, [(p[0] - 20, p[1] - 14), (p[0] + 20, p[1] + 14)], w, col)) for p in (A[0], A[-1]) for w, col in ((21, INK), (10, PAPER))]
    if dark > .02: wash(c, (.02, .02, .08), dark)
    if over: over(c)
def seat46(i): return ((118, 1118, 104), (188, 1150, 92), (258, 1112, 108), (334, 1160, 100), (404, 1116, 106), (474, 1148, 92), (530, 1106, 84))[i]
def crowd46(c, t, lit=.8, mood=0.0, look=(0, -.6), wide=0.0, blink=0.0, who=('rabbit', 'mouse', 'coon', 'tort', 'skunk', 'frog', 'snake'), sleepy=False):
    """Everybody in the room, small. sleepy: they lean on each other."""
    for k in (0, 2, 4, 6, 1, 3, 5):
        kind = who[k]; X, Y, S_ = seat46(k); tl = (.10 * math.sin(k * 2.1) + .02 * math.sin(t + k)) if sleepy else 0
        if kind == 'tort': tface46(c, X, Y + 6, 74, t, lit=lit, look=look, blink=blink, shadow=0, pull=.0 if not sleepy else .4)
        elif kind == 'snake': snake46(c, X, Y + 4, S_ * 1.05, t, lit, look, blink, 0, max(.3, mood), .8)
        else: guest46(c, kind, X, Y, S_ * (1.12 if kind == 'rabbit' else .72 if kind == 'mouse' else 1), t + k, lit, look, blink, wide, mood, tilt=tl)

# ---------------- the other shell ----------------
CARY = 'F4C22E'
def car46(c, x, y, s, t=0.0, lit=.9, haz=0.0, him=None, inside=.35, door=0.0, ht=0.0, legs=0.0, blanket=0.0, flip=1, tucked=False):
    """His car from the side. him: his face behind the front window (a dict), sink in it: how far his head has gone down. door: 0 to 1, open toward us. legs: 0 to 1, it is a tortoise now, drawn with chalk."""
    him = dict(him) if him is not None else None; sink = him.pop('sink', 0) if him else 0
    def who(g, i, bx):
        if i == 1 and him is not None: head(g, .492, -.392 + .17 * sink, .060, lw=.0085, halo=False, **him)
        if i == 1 and blanket > .02: path(g, ('M', .36, -.30), ('C', .40, -.30 - .10 * blanket, .56, -.31 - .12 * blanket, .66, -.30), 'Z'); fs46(g, mt('C8443E', lit), .010, mink(lit))
    c.save(); c.translate(x, y); c.scale(flip, 1); side26(c, 0, 0, s, 'hatch', CARY, lit, haz=haz, inside=inside, who=who)
    if door > .02:
        ink = mink(lit); lw = s * .0135; X = lambda u: (u - .5) * s; Y = lambda v: v * s; poly(c, [(X(.378), Y(-.478)), (X(.50), Y(-.478)), (X(.645), Y(-.338)), (X(.655), Y(-.142)), (X(.378), Y(-.142))]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs46(c, mix(mt('2A2444', lit), rgb('FFCF7A'), .30 * inside), lw, ink); rr(c, X(.40), Y(-.36), s * .10, s * .20, s * .03); fs46(c, mt('5A4A7E', lit), lw * .8, ink); rr(c, X(.40), Y(-.21), s * .20, s * .062, s * .02); fs46(c, mt('6A5A90', lit), lw * .8, ink)
        if ht: ht(c, X, Y)
        k = door; hx = .655; W_ = .20 * k; P_ = [(X(hx), Y(-.338)), (X(hx + W_), Y(-.338 + .055 * k)), (X(hx + W_), Y(-.142 + .075 * k)), (X(hx), Y(-.142))]; poly(c, [(X(hx - .005), Y(-.338)), (X(hx - .02), Y(-.40)), (X(hx + W_ * .7), Y(-.455 + .05 * k)), (X(hx + W_), Y(-.338 + .055 * k))]); fs46(c, mt('9FC4E8', lit), lw, ink); poly(c, P_); fs46(c, mt(mix(rgb(CARY), INK, .16), lit), lw, ink); line(c, [(X(hx + W_ * .25), Y(-.255 + .02 * k)), (X(hx + W_ * .75), Y(-.24 + .045 * k))], s * .014, ink)
    if legs > .02:
        wob = lambda u, v: ((u - .5) * s + 2.2 * math.sin(v * 21 + int(t * 7) * 1.7), v * s + 2.2 * math.cos(u * 19 + int(t * 7) * 2.3)); m = clamp(legs)
        def chalk(P_, w=.017): n = max(2, int(len(P_) * m)); Q = [wob(*p) for p in P_[:n]]; line(c, Q, s * w * 2.0, INK); line(c, Q, s * w, PAPER)
        cu = lambda *q: [(sum(math.comb(3, i) * (1 - w) ** (3 - i) * w ** i * p[0] for i, p in enumerate(q)), sum(math.comb(3, i) * (1 - w) ** (3 - i) * w ** i * p[1] for i, p in enumerate(q))) for w in [j / 12 for j in range(13)]]
        chalk(cu((-.05, -.10), (-.04, -.66), (.44, -.76), (.78, -.50)) + cu((.78, -.50), (.94, -.38), (1.04, -.26), (1.05, -.10)))
        if not tucked: chalk(cu((1.02, -.26), (1.10, -.30), (1.10, -.44), (1.11, -.50)) + cu((1.11, -.50), (1.13, -.64), (1.34, -.64), (1.39, -.50)) + cu((1.39, -.50), (1.42, -.42), (1.36, -.36), (1.28, -.37)) + cu((1.28, -.37), (1.22, -.36), (1.20, -.22), (1.04, -.13))); chalk([(1.26, -.52), (1.262, -.518)], .034) if m > .9 else None; chalk(cu((1.39, -.44), (1.35, -.41), (1.32, -.42), (1.29, -.43)), .013); chalk(cu((-.05, -.13), (-.11, -.12), (-.16, -.06), (-.20, -.02)))
        [chalk(cu((u - .12, -.10), (u - .13, -.04), (u - .14, .02), (u - .145, .055)) + [(u + .135, .055)] + cu((u + .135, .055), (u + .13, .0), (u + .12, -.05), (u + .115, -.10))) for u in (.205, .795)] if not tucked else [chalk(cu((u - .14, -.02), (u - .06, .06), (u + .06, .06), (u + .14, -.02))) for u in (.205, .795)]
    c.restore()
def win46(c, t, k, him=None, lit=.9, fire=1.0, hx=540, hy=860, r=176, press=0.0):
    """His window from near: the pane comes up. k: 0 open, 1 shut. him(c): drawn behind the glass."""
    ink = mink(lit); body = mt(CARY, lit); c.set_source_rgb(*body); c.paint(); lgrad(c, 0, 300, 0, 1600, ((0, (1, 1, 1), .14), (.5, (1, 1, 1), 0), (1, (0, 0, 0), .20))); c.paint(); W_ = (('M', 120, 1170), ('L', 120, 520), ('C', 120, 440, 170, 400, 250, 400), ('L', 610, 400), ('C', 720, 400, 780, 440, 830, 520), ('L', 1010, 1080), ('C', 1030, 1140, 1010, 1170, 960, 1170), 'Z')
    path(c, *W_); fs46(c, mt('231C42', lit), 46, ink); c.save(); path(c, *W_); c.clip(); rr(c, 250, 620, 420, 900, 120); fs46(c, mt('4A3C70', lit), 14, ink); (him(c) if him else None); Y = lerp(1190, 380, k)
    if k > .01: c.rectangle(80, Y, 1000, 900); fillc(c, 'BFE0FF', .16); (c.save(), c.rectangle(80, Y, 1000, 900), c.clip(), flames46(c, 60, 1080, 1190, 330 * fire, t, 9, a=.34, licks=False), [ (poly(c, [(x, 380), (x + w, 380), (x + w - 260, 1190), (x - 260, 1190)]), fillc(c, (1, 1, 1), .13)) for x, w in ((420, 70), (540, 26), (900, 90))], c.restore()); line(c, [(80, Y), (1060, Y)], 13, rgb('F2FBFF'), .95)
    c.restore(); path(c, *W_); stroke_(c, ink, 22); rr(c, 150, 1470, 230, 64, 30); fs46(c, ink, 4, ink); line(c, [(186, 1494), (340, 1494)], 10, (1, 1, 1), .25); line(c, [(60, 1700), (60, 1210), (0, 1210)], 8, ink, .6); (lgrad(c, 0, 300, 0, 1300, ((0, 'FF8A34', .30), (1, 'FF8A34', 0))), c.paint()) if fire > .1 else None
def vent46(c, t, k, lit=.9, hand=True, smoke=1.0):
    """The vent in the dashboard. k: 0 open, 1 shut. Smoke would like to come in."""
    ink = mink(lit); c.set_source_rgb(*mt('4A3C70', lit)); c.paint(); lgrad(c, 0, 0, 0, H, ((0, 'FF8A34', .34), (.5, 'FF8A34', .04), (1, (0, 0, 0), .34))); c.paint(); rr(c, 60, 420, 960, 800, 70); fs46(c, mt('6A5A94', lit), 16, ink); rr(c, 150, 520, 780, 520, 60); fs46(c, (.05, .04, .10), 18, ink)
    c.save(); rr(c, 150, 520, 780, 520, 60); c.clip(); (soft(c, 540, 780, 420, 260, rgb('FF7A2E'), .55 * (1 - k)) if k < .98 else None)
    for i in range(6): h = lerp(16, 94, ease(k)); y = 562 + 88 * i; rr(c, 130, y - h / 2, 820, h, 10); fs46(c, mt(mix(rgb('8A7AB8'), (1, 1, 1), .10 * k), lit), 10, ink); line(c, [(160, y - h * .30), (920, y - h * .30)], 6, (1, 1, 1), .25)
    c.restore(); rr(c, 150, 520, 780, 520, 60); stroke_(c, ink, 18)
    if smoke > .02 and k < .95:
        for i in range(9): u = (t * .9 + i / 9) % 1; oval(c, 300 + 60 * i + 60 * math.sin(i * 3 + t * 2) * u, 760 - 10 * math.sin(i) - 160 * u, 40 + 90 * u, 34 + 70 * u); fillc(c, 'B9A6C0', .34 * smoke * (1 - k) * (1 - u) * min(1, u * 6))
    y = lerp(960, 610, ease(k)); rr(c, 962, 560, 34, 440, 16); fs46(c, (.05, .04, .10), 8, ink); rr(c, 940, y - 40, 78, 80, 22); fs46(c, mt('F2EEFA', lit), 12, ink)
    if hand: arm3(c, (1240, 1660), (1190, 1230), (968, y + 34), 210)
def cutcar46(c, t, x=540, y=1150, s=980, lit=.92, k=1.0, phone_=1.0, haz=0.0, fire=1.0, peek=0.0, him=None):
    """His car cut open: he lies on the floor in front of the seats, under a blanket. k: how far it is over him; peek: he looks out."""
    ink = mink(lit); B, WN = BODY26['hatch']; c.save(); c.translate(x - s / 2, y); c.scale(s, s); lw = .0135; c.set_line_join(cairo.LINE_JOIN_ROUND); [(c.new_path(), c.arc(wx, -.082, .098, 0, 7), fillc(c, ink)) for wx in (.205, .795)]; path(c, *B); fs46(c, mt(CARY, lit), lw * 2.6, ink); path(c, *B); stroke_(c, mt(CARY, lit), lw * 1.2)
    I = (('M', .055, -.17), ('C', .05, -.30, .07, -.38, .12, -.445), ('C', .15, -.475, .19, -.48, .24, -.48), ('L', .50, -.48), ('C', .575, -.475, .64, -.40, .70, -.31), ('L', .70, -.17), 'Z'); path(c, *I); fs46(c, mt('2C2450', lit), lw * .8, ink); c.save(); path(c, *I); c.clip()
    for W_ in WN: poly(c, W_); fillc(c, 'C8542E'); c.save(); poly(c, W_); c.clip(); flames46(c, .0, .75, -.33, .22 * fire, t, 4, 7, licks=False); c.restore(); poly(c, W_); stroke_(c, ink, lw * .8)
    c.rectangle(0, -.200, 1, .1); fillc(c, mt('3E3468', lit)); line(c, [(0, -.200), (1, -.200)], lw * .7, ink)
    for sx in (.135, .335): rr(c, sx, -.425, .070, .235, .030); fs46(c, mt('6A5A94', lit), lw * .8, ink); rr(c, sx + .010, -.265, .150 if sx < .2 else .130, .060, .024); fs46(c, mt('7A6AA6', lit), lw * .8, ink); rr(c, sx + .012, -.478, .046, .060, .018); fs46(c, mt('6A5A94', lit), lw * .7, ink)
    path(c, ('M', .70, -.33), ('L', .605, -.318), ('C', .590, -.30, .600, -.275, .62, -.27), ('L', .70, -.26), 'Z'); fs46(c, mt('4A3C70', lit), lw * .8, ink); line(c, [(.585, -.345), (.545, -.265)], .020, ink); line(c, [(.61, -.29), (.565, -.305)], .012, ink)
    bx, by = .565, -.200; br = .006 * math.sin(t * 2.4); r = .056
    if him is not None and k < .999 or peek > .01: head(c, .535, by - .105 + .06 * k * (1 - peek) + br, r, lw=.0075, halo=True, **(him or dict(mood='scared', look=(-.2, -.6))))
    if phone_ > .02: glow(c, .640, by - .040, .09, rgb('BFE8FF'), .7 * phone_); c.save(); c.translate(.640, by - .040); c.rotate(.35); rr(c, -.020, -.034, .040, .068, .008); fs46(c, 'DFF4FF', .006, ink); text(c, '911', 0, .008, .021, rgb('D8323C')); c.restore()
    if k > .02:
        Q = (('M', .470, by + .004), ('C', .455, by - .10 * k - br, .500, by - .155 * k - br, .545, by - .150 * k - br + .03 * peek), ('C', .610, by - .140 * k - br, .650, by - .070 * k, .672, by + .004), 'Z'); path(c, *Q); fs46(c, mt('C8443E', lit), lw * .9, ink); c.save(); path(c, *Q); c.clip(); [line(c, [(.46 + .030 * i, by - .2), (.45 + .030 * i, by + .02)], .007, mt('F6D06A', lit), .9) for i in range(8)]; [line(c, [(.44, by - .035 - .036 * i), (.70, by - .035 - .036 * i)], .007, mt('2E4A8A', lit), .9) for i in range(4)]; c.restore(); path(c, *Q); stroke_(c, ink, lw * .9)
    c.restore(); path(c, *I); stroke_(c, ink, lw * .8)
    for wx in (.205, .795): c.new_path(); c.arc(wx, -.082, .080, 0, 7); fs46(c, mt('2A2F3E', lit), lw, ink); c.new_path(); c.arc(wx, -.082, .038, 0, 7); fs46(c, mt('C2CBD8', lit), lw * .8, ink)
    [(rr(c, a, -.262, .036, .056, .012), fs46(c, mt(q, lit), lw * .7, ink)) for a, q in ((.945, 'F6EFD0'), (.018, 'E0453E'))]; [(glow(c, xx, -.23, .20, rgb('FF9A2E'), .95 * haz), c.new_path(), c.arc(xx, -.23, .020, 0, 7), fillc(c, 'FFD070', haz)) for xx in (.032, .965)] if haz > .02 else None
    c.restore()
# ---------------- the door ----------------
def lamp46(c, x, y, s, t=0.0, a=1.0):
    """The old lantern. x, y: the ground under it; s: its height."""
    K = (.05, .05, .12); f = .92 + .08 * noise(t * 1.7); glow(c, x, y - s * .45, s * 2.6, SUN, .50 * f * a); glow(c, x, y - s * .45, s * 1.3, SUN_L, .85 * f * a); c.new_path(); c.arc(x, y - s * .92, s * .20, math.pi, 2 * math.pi); stroke_(c, K, s * .07); rr(c, x - s * .30, y - s * .84, s * .60, s * .74, s * .12); c.set_source_rgb(1, .95, .72); c.fill_preserve(); c.set_source_rgb(*K); c.set_line_width(s * .10); c.stroke(); c.save(); c.translate(x, y - s * .42); c.scale(.7, 1); c.new_path(); c.arc(0, 0, s * .20, 0, 7); c.restore(); c.set_source_rgb(1, 1, .96); c.fill(); rr(c, x - s * .36, y - s * .15, s * .72, s * .15, s * .05); fillc(c, K); rr(c, x - s * .27, y - s * .93, s * .54, s * .13, s * .05); fillc(c, K)
def sitter46(c, ex, ey, ea, t, k, turn=0.0, lamp=0.0, rimc='FFB050'):
    """Somebody sits down where the door would be, with his back to us. Drawn inside the opening of in46. k: 0 he comes, .4 he stands there (one sees his legs and the hem of his coat), 1 he sits and nothing is open any more."""
    K = (.035, .04, .10); G = rgb(rimc); x = ex + lerp(ea * 1.6, 0, ease(k / .35)); b = ea * .92; st = 1 - ease((k - .45) / .55)
    if st > .02:
        for m in (-1, 1): X = x + m * ea * .15 + (ea * .10 * math.sin(k * 40 + m) if k < .35 else 0); [line(c, [(X, ey - b * 1.2), (X, ey - b * .10)], w, col) for w, col in ((ea * .19, G), (ea * .15, K))]; oval(c, X, ey - b * .03, ea * .13, ea * .055); fillc(c, G); oval(c, X, ey - b * .025, ea * .11, ea * .045); fillc(c, K)
    top = lerp(ey - b * 1.75, ey - b * .92, ease((k - .45) / .55)); hem = lerp(ey - b * .62, ey + b * .20, ease((k - .45) / .55)); w = lerp(ea * .46, ea * 1.06, ease((k - .45) / .55))
    Q = (('M', x - w, hem), ('C', x - w * 1.02, lerp(hem, top, .55), x - w * .74, top + b * .10, x - w * .20, top), ('L', x + w * .20, top), ('C', x + w * .74, top + b * .10, x + w * 1.02, lerp(hem, top, .55), x + w, hem), ('C', x + w * .5, hem + b * .06, x - w * .5, hem + b * .06, x - w, hem), 'Z'); path(c, *Q); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .95); c.set_line_width(ea * .030); c.stroke()
    [(path(c, ('M', x + m * w * .42, top + b * .30), ('C', x + m * w * .50, top + b * .55, x + m * w * .44, top + b * .8, x + m * w * .50, hem)), stroke_(c, mix(K, G, .25), ea * .014, .7)) for m in (-1, 0, 1)]
def shoots46(c, t, k, y0=905, y1=1720, n=230, seed=5, x0=-40, x1=1120, s=1.0, hi='B6EE6A', lo='3FA24A', keep=None):
    """What comes out of the black ground. k: 0 to 1 (two weeks)."""
    R = random.Random(seed); P_ = sorted((R.random() ** 1.35, R.random(), R.random(), R.random()) for _ in range(n))
    for v, u, a, b in P_:
        q = clamp((k * 1.7 - a * .7)); y = lerp(y0, y1, v); x = lerp(x0, x1, u); h = s * (16 + 92 * v) * q ** 1.15 * (.6 + .5 * b)
        if q > .02 and not (keep and keep[0] < x < keep[1] and keep[2] < y < keep[3]): [(c.new_path(), c.move_to(x + d * h * .1, y), c.curve_to(x + d * h * .1, y - h * .5, x + d * h * .25, y - h * .8, x + d * h * .55 + 3 * math.sin(t * 2 + x), y - h), stroke_(c, mix(rgb(lo), rgb(hi), .25 + .6 * ((b * 7 + d) % 1)), max(3, h * .11))) for d in (-1, -.3, .4, 1)]
def bowl46(c, x, y, s, t, lit=1.0, eaten=0.0):
    """A wooden bowl of salad, and a fork in it."""
    ink = mink(lit); q = lambda v: mt(v, lit); R = random.Random(2); [(c.save(), c.translate(x + s * u, y - s * .30 - s * .10 * (1 - u * u * 4)), c.rotate(R.uniform(-1, 1)), oval(c, 0, 0, s * .17, s * .10), fs46(c, q(('8BD450', '5DB545', 'B6E86A')[i % 3]), s * .022, ink), c.restore()) for i, u in enumerate((-.36, -.18, .02, .22, .38, -.28, -.05, .14, .30))]; [(c.new_path(), c.arc(x + s * u, y - s * .42, s * .060, 0, 7), fs46(c, q('F05A48'), s * .020, ink)) for u in (-.20, .16)]; path(c, ('M', x - s * .56, y - s * .32), ('C', x - s * .50, y + s * .06, x + s * .50, y + s * .06, x + s * .56, y - s * .32), ('C', x + s * .3, y - s * .22, x - s * .3, y - s * .22, x - s * .56, y - s * .32), 'Z'); fs46(c, q('B87A48'), s * .045, ink); path(c, ('M', x - s * .40, y - s * .16), ('C', x - s * .2, y - s * .10, x + s * .2, y - s * .10, x + s * .40, y - s * .16)); stroke_(c, q('E0A868'), s * .035, .8)

# ---------------- a few more ----------------
def tback46(c, x, y, s, t=0.0, ph=0.0, lit=1.0, rim=0.0, headup=0.0, rimcol='FF9A3C', tail=1.0, shadow=1.0, turn=0.0, legs=True):
    """From behind: a hill with a tail. headup: how far one sees the top of his head over it."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = .034; c.save(); c.translate(x, y); (oval(c, 0, s * .02, s * 1.04, s * .11), fillc(c, (0, 0, .04), .34 * shadow)) if shadow else None; c.scale(s, s); c.rotate(.035 * math.sin(ph)); c.translate(0, -.07); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if headup > .02: c.save(); c.translate(turn * .10, -1.02 - .30 * headup + .30); path(c, ('M', -.30, .3), ('C', -.34, -.12, -.20, -.30, 0, -.30), ('C', .20, -.30, .34, -.12, .30, .3), 'Z'); fs46(c, q(SKIND), lw, ink); [(oval(c, X, Y, .06, .045), fillc(c, q(SKINT), .8)) for X, Y in ((-.12, -.14), (.05, -.19), (.15, -.08), (-.02, -.05))]; c.restore()
    if legs: [(c.save(), c.translate(k * .66, -.10 - .05 * max(0, k * math.sin(ph))), path(c, ('M', -.17, -.10), ('C', -.20, .02, -.20, .10, -.19, .16), ('L', .19, .16), ('C', .20, .10, .20, .02, .17, -.10), 'Z'), fs46(c, q(SKIND), lw, ink), [(oval(c, -.12 + .08 * i, .150, .034, .030), fs46(c, q('F1E6C8'), lw * .5, ink)) for i in range(4)], c.restore()) for k in (-1, 1)]
    path(c, *dome46()); fs46(c, q(SHELL), lw, ink); c.save(); path(c, *dome46()); c.clip(); lgrad(c, 0, -1.0, 0, 0, ((0, q(SHELLH), .55), (.5, q(SHELL), 0), (1, q(SHELLD), .85))); c.paint(); scutes46(c, lit, ink, lw); [(path(c, *dome46()), stroke_(c, rimcol, w, a * rim)) for w, a in ((.20, .28), (.11, .45), (.055, .9))] if rim > .02 else None; c.restore(); path(c, *dome46()); stroke_(c, ink, lw); path(c, ('M', -.95, -.17), ('C', -.55, -.09, .55, -.09, .95, -.17)); stroke_(c, ink, lw * .8, .8)
    if tail: path(c, ('M', -.085, -.10), ('C', -.07, .02, -.03, .12 + .02 * math.sin(ph), .0, .13), ('C', .03, .12, .07, .02, .085, -.10), 'Z'); fs46(c, q(SKIND), lw, ink)
    c.restore()
def carback46(c, x, y, s, t, lit=.85, brake=1.0, mood_tilt=0.0):
    """His car from behind, and his cap in the rear window. x, y: the ground; s: how wide."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); lw = .022; c.set_line_join(cairo.LINE_JOIN_ROUND); oval(c, 0, 0, .56, .05); fillc(c, (0, 0, .04), .4); [(rr(c, m * .36 - .08, -.17, .16, .19, .04), fs46(c, q('2A2F3E'), lw, ink)) for m in (-1, 1)]
    path(c, ('M', -.50, -.12), ('C', -.52, -.34, -.50, -.42, -.44, -.48), ('L', -.36, -.78), ('C', -.34, -.84, -.30, -.86, -.24, -.86), ('L', .24, -.86), ('C', .30, -.86, .34, -.84, .36, -.78), ('L', .44, -.48), ('C', .50, -.42, .52, -.34, .50, -.12), 'Z'); fs46(c, q(CARY), lw, ink); path(c, ('M', -.34, -.50), ('L', -.28, -.76), ('L', .28, -.76), ('L', .34, -.50), 'Z'); fs46(c, q('231C42'), lw, ink)
    c.save(); path(c, ('M', -.34, -.50), ('L', -.28, -.76), ('L', .28, -.76), ('L', .34, -.50), 'Z'); c.clip(); head(c, -.12, -.56, .105, face=False, lw=.013, halo=False, tilt=mood_tilt); rr(c, .06, -.64, .13, .3, .03); fs46(c, q('4A3C70'), lw * .7, ink); c.restore()
    rr(c, -.52, -.22, 1.04, .085, .03); fs46(c, q('C9C4D8'), lw, ink); rr(c, -.15, -.36, .30, .115, .02); fs46(c, q('F6F2E2'), lw * .8, ink); text(c, 'NIGHT 46', 0, -.275, .062, rgb('2A3A6A'))
    for m in (-1, 1): rr(c, m * .405 - .055, -.43, .11, .13, .03); fs46(c, mix(q('8A2A34'), rgb('FF4A3A'), brake), lw * .9, ink); glow(c, m * .405, -.365, .30, rgb('FF3A2A'), .75 * brake) if brake > .05 else None
    c.restore()
def imp46(c, x, y, s, t, look=(0, 0), sad=0.0, k=1.0, foot=0.0):
    """One small flame that thinks it can go everywhere. k: how big it still is."""
    if k <= .03: return
    z = s * k; w = 1 + .06 * math.sin(t * 9); glow(c, x, y - z * .4, z * 1.5, rgb('FF9A2E'), .5 * k)
    for m, (sc, col) in enumerate(((1.0, 'F8651C'), (.74, 'FF9C2C'), (.48, 'FFD25E'))): c.new_path(); tongue46(c, x, y, z * .74 * sc * w, z * 1.25 * sc, z * (.20 * math.sin(t * 6.3 + m) + foot * .2)); fillc(c, col); (c.new_path(), tongue46(c, x, y, z * .74 * w, z * 1.25, z * (.20 * math.sin(t * 6.3) + foot * .2)), stroke_(c, INK, z * .035)) if m == 0 else None
    for m in (-1, 1): X, Y = x + m * z * .13 + look[0] * z * .03, y - z * .34; oval(c, X, Y, z * .080, z * .105); fs46(c, (1, 1, 1), z * .022); oval(c, X + look[0] * z * .03, Y + look[1] * z * .035, z * .038, z * .05); fillc(c, INK); line(c, [(X - m * z * .07, Y - z * (.15 + .05 * sad)), (X + m * z * .07, Y - z * (.15 - .06 * sad) - z * .02)], z * .028, INK)
    if sad > .4: c.new_path(); c.arc(x, y - z * .13, z * .05, math.pi * 1.15, math.pi * 1.85); stroke_(c, INK, z * .026)
    else: c.new_path(); c.arc(x, y - z * .20, z * .06, math.pi * .1, math.pi * .9); stroke_(c, INK, z * .026)
def hole_view46(c, t, a=700, x=540, y=1215, wob=0.0, col=(.045, .03, .085), rimc='FF9A4A', rim=.9, tall=1.34):
    """We look out of the hole: everything around the half moon is dark."""
    b = a * tall; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-200, -200, W + 400, H + 400); X, Y = x, y + wob; c.move_to(X - a, Y); c.curve_to(X - a * 1.04, Y - b * 1.30, X + a * 1.04, Y - b * 1.30, X + a, Y); c.curve_to(X + a * .62, Y + b * .10, X - a * .62, Y + b * .10, X - a, Y); c.close_path(); c.set_source_rgb(*col); c.fill(); c.restore()
    path(c, ('M', X - a, Y), ('C', X - a * 1.04, Y - b * 1.30, X + a * 1.04, Y - b * 1.30, X + a, Y), ('C', X + a * .62, Y + b * .10, X - a * .62, Y + b * .10, X - a, Y), 'Z'); stroke_(c, rimc, 26, .22 * rim); path(c, ('M', X - a, Y), ('C', X - a * 1.04, Y - b * 1.30, X + a * 1.04, Y - b * 1.30, X + a, Y), ('C', X + a * .62, Y + b * .10, X - a * .62, Y + b * .10, X - a, Y), 'Z'); stroke_(c, rimc, 8, .8 * rim)
    [(c.new_path(), c.move_to(X + a * u, Y - b * .975 * (1 - u * u) ** .5 - 30), c.curve_to(X + a * u + 14, Y - b * .975 * (1 - u * u) ** .5 + 30, X + a * u - 16, Y - b * .975 * (1 - u * u) ** .5 + 60, X + a * u + 10 * math.sin(t + u * 9), Y - b * .975 * (1 - u * u) ** .5 + 60 + 50 * abs(math.sin(u * 31))), stroke_(c, mix(col, (1, .8, .6), .10), 9)) for u in (-.62, -.38, -.12, .20, .44, .66)]
def yard46(c, t, carx=0.0, tick=-1.0, ring=0.0, fire=1.0):
    """The same place from straight above: grass that burns, and in the middle a yard of bare sand. carx: 0 to 1, how far he has rolled."""
    c.set_source_rgb(*rgb('4A3A34')); c.paint(); R = random.Random(8)
    for i in range(300):
        a, d = R.uniform(0, 6.283), R.uniform(330, 1150); x, y = 540 + math.cos(a) * d, 860 + math.sin(a) * d * 1.05; s = R.uniform(24, 62); [line(c, [(x, y), (x + math.cos(b) * s, y + math.sin(b) * s)], 7, mix(rgb('6A5A34'), rgb('D8A04A'), R.random() * .8)) for b in [a + 6.283 * j / 7 for j in range(7)]]
    pts = [(540 + math.cos(a) * (400 + 26 * math.sin(a * 5) + 16 * math.sin(a * 11)), 860 + math.sin(a) * (390 + 24 * math.sin(a * 4 + 1) + 14 * math.cos(a * 9))) for a in [6.283 * i / 72 for i in range(72)]]; poly(c, pts); fs46(c, 'F0C084', 14, rgb('B4844E')); [line(c, [(x, y), (x + 34, y + 3)], 6, rgb('D8A468'), .7) for x, y in [(540 + math.cos(a) * d, 860 + math.sin(a) * d) for a, d in [(R.uniform(0, 6.28), R.uniform(30, 330)) for _ in range(34)]]]
    c.save(); c.translate(330, 700); c.rotate(-.5); oval(c, 0, 30, 120, 74); fillc(c, 'FFE0B0'); half46(c, 0, 0, 70, 58); c.set_source_rgb(.10, .06, .12); c.fill(); half46(c, 0, 0, 70, 58); stroke_(c, INK, 8); c.restore()
    if ring > .02: c.set_dash([34, 26], -t * 40); c.new_path(); c.arc(560, 900, 400 * out_back(ring, 1.2), 0, 7); c.set_source_rgb(*PAPER); c.set_line_width(11); c.stroke(); c.set_dash([])
    y = lerp(1750, 960, out_cubic(carx)); [line(c, [(590 + m * 46, 1900), (590 + m * 46, y + 90)], 17, rgb('C89058'), .7) for m in (-1, 1)]; c.save(); c.translate(10, 14); rr(c, 590 - 68, y - 130, 136, 260, 34); fillc(c, (0, 0, .04), .28); c.restore(); from assets_bees import cartop42; cartop42(c, 590, y, 262, 0, 1.0)
    if fire > .02:
        for i in range(26): a = 6.283 * i / 26 + .1; d = 560 + 60 * math.sin(i * 7.1); x, y_ = 540 + math.cos(a) * d * .92, 870 + math.sin(a) * d * 1.22; s = 190 * fire * (.8 + .3 * math.sin(i * 3.3)); glow(c, x, y_ - s * .3, s * 1.3, rgb('FF8A2E'), .5); [(c.new_path(), tongue46(c, x, y_ + 30, s * .8 * z, s * 1.25 * z, s * .2 * math.sin(t * 5 + i)), fillc(c, col)) for z, col in ((1, 'F8651C'), (.7, 'FF9C2C'), (.42, 'FFD25E'))]
    if tick > 0: tick_(c, 850, 640, 88, tick)
def keeper46(c, x, y, s, t, turn=0.0, nod=0.0, rim=1.0, glow_=1.0):
    """Him from the front, from outside: he sits in the hole, knees up, and is only a dark shape with an edge of light, and the lamp stands behind him. turn: -1 to 1, where he looks. x, y: the ground; s: how high he sits."""
    K, G = (.035, .04, .10), rgb('FFD890'); w = .018 * s; (soft(c, x, y - s * .45, s * .95, s * .85, rgb('FFC04A'), .75 * glow_), soft(c, x, y - s * .45, s * .55, s * .5, rgb('FFE8A8'), .75 * glow_)) if glow_ > .02 else None
    def sh(*q): path(c, *q); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .92 * rim); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    sh(('M', x - s * .40, y), ('C', x - s * .37, y - s * .26, x - s * .27, y - s * .55, x - s * .10, y - s * .62), ('L', x + s * .10, y - s * .62), ('C', x + s * .27, y - s * .55, x + s * .37, y - s * .26, x + s * .40, y), 'Z')      # the coat, as wide as a tent
    for m in (-1, 1): sh(('M', x + m * s * .035, y - s * .03), ('C', x + m * s * .045, y - s * .20, x + m * s * .055, y - s * .34, x + m * s * .115, y - s * .375), ('C', x + m * s * .185, y - s * .35, x + m * s * .185, y - s * .20, x + m * s * .175, y - s * .03), 'Z')      # knees and shins
    for m in (-1, 1): X = x + m * s * .115; sh(('M', X - s * .075, y - s * .035), ('C', X - s * .085, y + s * .015, X - s * .06, y + s * .045, X, y + s * .045), ('C', X + s * .06, y + s * .045, X + s * .085, y + s * .015, X + s * .075, y - s * .035), 'Z'); [(c.new_path(), c.arc(X + s * (-.054 + .036 * i), y + s * .040, s * .017, 0, 7), c.set_source_rgb(*K), c.fill_preserve(), c.set_source_rgba(*G, .85 * rim), c.set_line_width(w * .6), c.stroke()) for i in range(4)]
    P_ = [(x - s * .255, y - s * .40), (x - s * .20, y - s * .235), (x, y - s * .215), (x + s * .20, y - s * .235), (x + s * .255, y - s * .40)]; line(c, P_, s * .070 + w * 1.6, G, .9 * rim); line(c, P_, s * .070, K); c.new_path(); c.arc(x, y - s * .215, s * .048, 0, 7); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .85 * rim); c.set_line_width(w * .8); c.stroke()
    hx, hy = x + turn * s * .040, y - s * .80 + nod * s * .035; c.new_path(); c.arc(hx, hy, s * .165, 0, 7); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .92 * rim); c.set_line_width(w); c.stroke()
    if abs(turn) > .1: m = 1 if turn > 0 else -1; c.new_path(); c.arc(hx, hy, s * .150, -math.pi * .5 + (0 if m > 0 else math.pi), math.pi * .5 + (0 if m > 0 else math.pi)); stroke_(c, 'FF8A3A', s * .022, .85 * rim * min(1, abs(turn)))
    sh(('M', x - s * .185, y - s * .575), ('C', x - s * .17, y - s * .70, x - s * .06, y - s * .69, x, y - s * .66), ('C', x + s * .06, y - s * .69, x + s * .17, y - s * .70, x + s * .185, y - s * .575), ('C', x + s * .08, y - s * .53, x - s * .08, y - s * .53, x - s * .185, y - s * .575), 'Z')      # a collar of fur
