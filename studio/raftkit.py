"""Widescreen set pieces for the open ocean (Long 3): rolling swells in seventeen kinds of light, a life raft from outside, from inside, from above and from below,
Penelope (a small sailing boat) from the side, from the front, on deck and in her cabin, whole and in rags, Dinner the fish, the card with seven steps, a ship's beacon,
fog, storm waves, numbers made of light on the water. Use after `import widescreen`."""
from lookout import *
from assets_ice import lgrad, soft
from assets_sea import nt, bustv, sitv, herov, shake

# ---------------- light: every scene has one, and everything in it is coloured through it ----------------
# sky from top to horizon; water from the horizon to the front; crest = light on the waves; k = how much daylight is on things, tint = what the dark looks like; st = stars
OC = {
 'gold':  dict(sky=('3B3F96', '9A5AA6', 'F4806E', 'FFD58C'), sea=('FFC58C', 'D9788C', '7C4A8E', '33296A'), crest='FFE9BE', k=.96, tint='4A2A5E', st=0),
 'gale':  dict(sky=('141A3C', '2A3560', '56648C', '98A0B4'), sea=('6E7C9C', '3C4C76', '1E2950', '0E1430'), crest='C6D2E8', k=.66, tint='141A3C', st=0),
 'black': dict(sky=('04061A', '0B1130', '1A2448', '2E3A60'), sea=('2C3A62', '17214A', '0B1130', '05081C'), crest='8FA6D4', k=.50, tint='0A0F2C', st=0),
 'star':  dict(sky=('040722', '0A1650', '2242A0', '5E8AD6'), sea=('4E78C8', '234A9C', '10266A', '070F36'), crest='A9CCFF', k=.70, tint='0C1A50', st=1),
 'morn':  dict(sky=('4FA6E6', '94D3F2', 'D6F0EE', 'FFF0D2'), sea=('B8E8E4', '4CBAC6', '1C84A8', '0C4C80'), crest='F2FFFF', k=1.0, tint='1C4C7A', st=0),
 'dusk':  dict(sky=('1C1D5A', '6A3E96', 'E4708C', 'FFC38C'), sea=('F0A08E', '96589A', '4A387E', '1E1B52'), crest='FFD9B4', k=.82, tint='2A1E5A', st=.35),
 'two':   dict(sky=('050720', '10164A', '2A3078', '4C509E'), sea=('40468E', '232A68', '121644', '070924'), crest='8E9CE0', k=.56, tint='0B0E34', st=.85),
 'red':   dict(sky=('0C0312', '36081F', '8C1A32', 'E2523F'), sea=('E85A48', 'A02238', '4A0C24', '16040F'), crest='FFB08A', k=.50, tint='2A0616', st=.25),
 'noon':  dict(sky=('F2A02E', 'FFC95C', 'FFE79C', 'FFF8D8'), sea=('FFF0B4', '6CCFC0', '1F9AAE', '0B5E86'), crest='FFFFF0', k=1.0, tint='7A4A2A', st=0),
 'glow':  dict(sky=('02060F', '051830', '0B3A58', '166A7E'), sea=('136478', '0A4456', '052838', '021420'), crest='66F2F0', k=.52, tint='04202E', st=.9),
 'fog':   dict(sky=('2A3A48', '465C6A', '6E8790', '93A9AC'), sea=('8CA2A6', '5F7982', '3A535F', '1C303C'), crest='C4D6D6', k=.62, tint='3A4E5C', st=0),
 'pink':  dict(sky=('6C82C0', 'C99CB8', 'FFC4A0', 'FFECC8'), sea=('FFE0BC', 'D49CA6', '8A6C9E', '454684'), crest='FFF6E2', k=.96, tint='4A3A6E', st=0),
 'rain':  dict(sky=('16212E', '2F4456', '5A7280', '8EA2A4'), sea=('768E92', '3E5C66', '1E3844', '0D1E2A'), crest='CFE2E2', k=.70, tint='142430', st=0),
 'storm': dict(sky=('050910', '0C1C26', '1A3840', '34585A'), sea=('3E6866', '1C4448', '0C262E', '040E14'), crest='D2F0E8', k=.58, tint='081820', st=0),
 'six':   dict(sky=('05051C', '151248', '3A2C80', '7650A4'), sea=('6C50A4', '392E7C', '1A174E', '090826'), crest='BCA8F0', k=.62, tint='120E3C', st=.9),
 'sun':   dict(sky=('4A7ACC', 'E08CAC', 'FFB07C', 'FFEBAC'), sea=('FFE6A8', 'F59E90', 'A0689E', '4C4490'), crest='FFF9DC', k=1.0, tint='5A3A6E', st=0),
 'blue':  dict(sky=('2A86E4', '6CB8F4', 'B4DEFA', 'DCF1FC'), sea=('8FCBF2', '3E97DE', '1B66BC', '0D3F88'), crest='EAF7FF', k=1.0, tint='1C4C7A', st=0),
 'home':  dict(sky=('030720', '0A1C5C', '2B54AE', '86AEE6'), sea=('5C8CD2', '2656A8', '113078', '071440'), crest='B4DCFF', k=.74, tint='0C1C54', st=1),
}
AMB = [1.0, rgb('4A2A5E'), .16]                              # what the light is right now: daylight, colour of the dark, how much of its own colour a thing keeps in it
class light_:
    """with light_('star'): everything drawn inside takes on the colours of that hour. k: another amount of daylight."""
    def __init__(s, tod, k=None, own=.16): s.new = [OC[tod]['k'] if k is None else k, rgb(OC[tod]['tint']), own]
    def __enter__(s): s.old = AMB[:]; AMB[:] = s.new
    def __exit__(s, *a): AMB[:] = s.old
def Q(col, k=None):
    """A colour under the light of the scene."""
    q = rgb(col) if isinstance(col, str) else col; k = AMB[0] if k is None else k; return mix(mix(AMB[1], q, AMB[2]), q, k)
def inkk(): return mix((.02, .02, .07), INK, .3 + .7 * AMB[0])
def fsq(c, col, w): c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(col), w, inkk())
def bez(P, n=16):
    """Points along cubic curves: P = start, then (c1, c2, end), ..."""
    out = [P[0]]; a = P[0]
    for b, d, e in P[1:]:
        for i in range(1, n + 1): v = i / n; w = 1 - v; out.append(tuple(w ** 3 * a[j] + 3 * w * w * v * b[j] + 3 * w * v * v * d[j] + v ** 3 * e[j] for j in (0, 1)))
        a = e
    return out
def curved(c, P, close=True):
    c.new_path(); c.move_to(*P[0]); [c.curve_to(*b, *d, *e) for b, d, e in P[1:]]
    if close: c.close_path()

# ---------------- sky ----------------
def cloudbank(c, x, y, w, h, col, a=1.0, seed=0, flat=.35):
    """A paper cloud: a flat foot and round tops."""
    R = random.Random(seed); n = max(4, int(w / (h * .62))); c.push_group(); c.new_path()
    for i in range(n): v = (i + .5) / n; r = h * (.30 + .42 * math.sin(math.pi * v) ** .8) * R.uniform(.82, 1.12); c.new_sub_path(); c.arc(x + w * v, y - r * .55, r, 0, 2 * math.pi)
    c.set_source_rgb(*col); c.fill(); c.rectangle(x - h, y, w + 2 * h, h * 2); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def sky_base(tod, hz, w=2600, h=1080):
    """Gradient, stars and the Milky Way. 2600 wide, blit at x = -340."""
    P = OC[tod]
    def draw(c):
        n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h); st = P['st']; R = random.Random(8)
        if st > .5:
            for i in range(90): u = R.random(); soft(c, 420 + 1900 * u + R.uniform(-80, 80), hz * (1.0 - 1.05 * u) + R.uniform(-60, 60), R.uniform(120, 300), R.uniform(40, 110), mix(rgb(P['sky'][3]), (1, 1, 1), .35), .050 * st, -.42)
            for i in range(900): u = R.random(); c.arc(420 + 1900 * u + R.gauss(0, 90), hz * (1.0 - 1.05 * u) + R.gauss(0, 62), R.uniform(.7, 1.8), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.12, .65) * st)
        if st > 0:
            for i in range(int(330 * st)): c.arc(R.uniform(0, w), hz * R.random() ** .9, R.choice((1.1, 1.4, 1.9, 2.6)), 0, 2 * math.pi); fillc(c, (1, 1, .96), R.uniform(.25, .95) * (.6 + .4 * st))
        soft(c, w / 2, hz, w * .62, hz * .20, rgb(P['crest']), .30)
    return once(('sky', tod, hz), w, h, draw, False)
def twinkle(c, t, hz, n=16, seed=4, a=1.0):
    R = random.Random(seed)
    for i in range(n):
        x, y = R.uniform(40, W - 40), hz * R.uniform(.12, .80); k = max(0, math.sin(t * R.uniform(.8, 1.7) + R.uniform(0, 6.3))) ** 3 * a
        if k > .05: r = 9 * k; c.new_path(); [c.line_to(x + math.sin(j * math.pi / 4) * (r if j % 2 == 0 else r * .22), y - math.cos(j * math.pi / 4) * (r if j % 2 == 0 else r * .22)) for j in range(8)]; c.close_path(); fillc(c, (1, 1, .95), .9 * k)
def sky3(c, tod, hz, t=0.0, clouds=(), tw=1.0):
    """clouds: (x, y, width, height, seed, speed)."""
    c.set_source_surface(sky_base(tod, hz), -340, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); P = OC[tod]
    if P['st'] > .3 and tw: twinkle(c, t, hz, a=tw * P['st'])
    for x, y, w, h, seed, v in clouds: cc = mix(rgb(P['sky'][2]), rgb(P['crest']), .45); cloudbank(c, x + v * t, y, w, h, mix(cc, rgb(P['sky'][1]), .25), 1, seed); cloudbank(c, x + v * t + h * .12, y + h * .02, w * .92, h * .74, mix(cc, (1, 1, 1), .10), 1, seed)
def moon3(c, x, y, r, phase=1.0, col='F3F4FF', halo=.42):
    """phase: 1 full, .5 half, .15 a thin sickle."""
    glow(c, x, y, r * 4.2, rgb('C3CEFF'), halo); c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    if phase < .98:
        c.new_path(); c.arc(x, y, r, -math.pi / 2, math.pi / 2); k = 1 - 2 * phase; c.save(); c.translate(x, y); c.scale(max(.001, abs(k)), 1); (c.arc_negative if k > 0 else c.arc)(0, 0, r, math.pi / 2, -math.pi / 2 if k > 0 else 1.5 * math.pi); c.restore(); c.close_path(); fillc(c, col); c.clip_preserve() if False else None
    else: c.arc(x, y, r, 0, 2 * math.pi); fillc(c, col)
    if phase > .3:
        for dx, dy, q in ((.30, -.2, .17), (.52, .26, .20), (.16, .44, .11), (.62, -.40, .10)) + (((-.36, .10, .2), (-.16, -.46, .13)) if phase > .9 else ()): c.arc(x + dx * r, y + dy * r, q * r, 0, 2 * math.pi); fillc(c, 'CDD3F4', .9)
    c.restore()
def sun3(c, x, y, r, col='FFF3C4', halo='FFC25A', a=1.0): glow(c, x, y, r * 7, rgb(halo), .55 * a); glow(c, x, y, r * 2.6, rgb(col), .75 * a); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, col, a)

# ---------------- water: rows of paper waves, from the horizon to your feet ----------------
class Water:
    """w = Water('star', hz=520); w.draw(c, t, ins=[(6, fn), ...]) draws the rows and puts fn(c) in behind row 7. w.at(i, x, t) is the height of row i there, w.tilt(i, x, t) its slope.
    amp: height of the waves; sharp: 0 soft swell, 1 pointed storm waves; foam: white tops."""
    def __init__(s, tod, hz=520, amp=1.0, sharp=0.0, speed=1.0, rows=11, bottom=H, foam=0.0, seed=0, x0=-260, x1=W + 260, crest=1.0, curve=1.75, long_=1.0):
        s.tod, s.hz, s.amp, s.sharp, s.speed, s.n, s.bottom, s.foam, s.seed, s.x0, s.x1, s.crest, s.P = tod, hz, amp, sharp, speed, rows, bottom, foam, seed, x0, x1, crest, OC[tod]; s.R = []
        for i in range(rows):
            v = i / (rows - 1); s.R.append(dict(v=v, y=hz + 5 + (bottom + 70 - hz) * v ** curve, a=amp * (1.6 + 44 * v ** 1.05), k=2 * math.pi / ((170 + 1250 * v) * long_), w=(1.75 - .85 * v) * speed * (1 if i % 2 else -.8), ph=i * 2.399 + seed * 1.7))
    def rise(s, i, x, t):
        r = s.R[i]; q = r['k'] * x + r['w'] * t + r['ph']; a = math.sin(q)
        if s.sharp > .01: a = lerp(a, 1.15 - 2.2 * abs(math.sin(q / 2 + .785)) ** 1.15, s.sharp)
        return r['a'] * (a + .32 * math.sin(2.13 * r['k'] * x - 1.27 * r['w'] * t + r['ph'] * 1.7))
    def at(s, i, x, t): return s.R[i]['y'] - s.rise(i, x, t)
    def tilt(s, i, x, t, d=60): return math.atan2(s.at(i, x + d, t) - s.at(i, x - d, t), 2 * d)
    def colour(s, v):
        q = s.P['sea']; v = clamp(v) * (len(q) - 1); j = min(len(q) - 2, int(v)); return mix(rgb(q[j]), rgb(q[j + 1]), v - j)
    def row(s, c, i, t):
        r = s.R[i]; v = r['v']; step = 26 + 14 * v; n = int((s.x1 - s.x0) / step) + 2; P = [(s.x0 + j * step, s.at(i, s.x0 + j * step, t)) for j in range(n)]; top = r['y'] - r['a'] * 1.3; nx = s.R[i + 1]['y'] if i + 1 < s.n else s.bottom + 60; col = s.colour(v); cr = rgb(s.P['crest'])
        c.new_path(); c.move_to(s.x0, s.bottom + 80); [c.line_to(*p) for p in P]; c.line_to(s.x1 + step, s.bottom + 80); c.close_path()
        g = cairo.LinearGradient(0, top, 0, max(top + 20, nx + r['a'])); g.add_color_stop_rgb(0, *mix(col, cr, .30 * s.crest)); g.add_color_stop_rgb(.30, *col); g.add_color_stop_rgb(1, *mix(col, s.colour(min(1, v + .16)), .9)); c.set_source(g); c.fill()
        line(c, P, 1.4 + 3.4 * v, cr, (.26 + .20 * v) * s.crest)
        if s.foam > .01 and i > 1:
            for j in range(1, n - 1):
                h = (r['y'] - P[j][1]) / (r['a'] * 1.25)
                if h > .55: k = (h - .55) / .45; oval(c, P[j][0], P[j][1] + (3 + 7 * v), (14 + 30 * v) * (.7 + .5 * k), (3 + 12 * v) * k); fillc(c, mix(cr, (1, 1, 1), .45), .75 * s.foam)
    def glints(s, c, i, t, a=.5):
        """Short strokes of light that ride on the row."""
        r = s.R[i]; R = random.Random(i * 7 + s.seed); v = r['v']
        for j in range(5):
            x = (R.uniform(0, 1) * (s.x1 - s.x0) - r['w'] / r['k'] * t * .8) % (s.x1 - s.x0) + s.x0; L_ = (18 + 190 * v) * R.uniform(.5, 1.1); y = s.at(i, x, t) + (7 + 44 * v) * R.uniform(.7, 1.6); k = .5 + .5 * math.sin(t * R.uniform(.7, 1.6) + j)
            c.new_path(); c.move_to(x - L_ / 2, y); c.curve_to(x - L_ * .2, y - 2 - 6 * v, x + L_ * .2, y - 2 - 6 * v, x + L_ / 2, y); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(s.P['crest']), a * k * s.crest * .6); c.set_line_width(1.6 + 4.6 * v); c.stroke()
    def draw(s, c, t, ins=(), upto=99, start=0, over=None):
        for i in range(start, min(s.n, upto)):
            s.row(c, i, t); s.glints(c, i, t)
            if over: over(c, i)
            for j, fn in ins:
                if j == i: fn(c)
def path_of_light(c, w, x, t, spread=.5, a=.8, col=None, n=70, seed=2, y1=None):
    """The glitter under a sun or a moon: short bright strokes, wider and further apart toward us."""
    R = random.Random(seed); y1 = y1 or w.bottom; col = rgb(col) if isinstance(col, str) else (col or mix(rgb(w.P['crest']), (1, 1, 1), .5))
    for i in range(n):
        v = R.random() ** 1.25; y = w.hz + 6 + (y1 - w.hz) * v; q = (12 + 330 * v ** 1.1) * spread; xx = x + R.gauss(0, .5) * q; L_ = (14 + 120 * v) * R.uniform(.5, 1.3); k = max(0, math.sin(t * R.uniform(1.4, 3.4) + R.uniform(0, 6.3))) * a
        if k > .04: oval(c, xx, y, L_ / 2, 1.6 + 5.5 * v); fillc(c, col, k)
def fogs(c, t, a=.8, y0=0, y1=H, n=9, col='B9CBCC', seed=1, speed=26):
    """Banks of fog that pass."""
    R = random.Random(seed)
    for i in range(n): w_ = R.uniform(700, 1500); x = (R.uniform(0, 1) * 3600 + t * speed * R.uniform(.5, 1.4) * (1 if i % 2 else -1)) % 3600 - 840; y = lerp(y0, y1, (i + .5) / n); soft(c, x, y, w_, R.uniform(70, 170), rgb(col), a * R.uniform(.35, .75))
def rainy(c, t, a=.6, slant=.22, n=130, col=(.82, .92, 1), speed=2500, L_=80, w=3.0, seed=5):
    R = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): z = R.uniform(.45, 1); y = (R.uniform(0, H + 300) + t * speed * z) % (H + 300) - 150; x = (R.uniform(0, W + 700) - y * slant) % (W + 700) - 200; line(c, [(x, y), (x - L_ * z * slant, y + L_ * z)], w * z, col, a * z)

# ---------------- ropes and small things ----------------
ROPE = 'FF7F3A'
def rope(c, P, w=12, col=ROPE, cut=False):
    """A twisted rope along points. cut: the last end is cut clean and comes a little undone."""
    line(c, P, w * 1.62, inkk()); line(c, P, w, Q(col)); D = [0]; [D.append(D[-1] + math.dist(p, q)) for p, q in zip(P, P[1:])]; L_ = D[-1]; step = w * 1.5; n = int(L_ / step)
    def pt(d):
        for j in range(1, len(P)):
            if d <= D[j]: v = (d - D[j - 1]) / max(1e-6, D[j] - D[j - 1]); a, b = P[j - 1], P[j]; return lerp(a[0], b[0], v), lerp(a[1], b[1], v), math.atan2(b[1] - a[1], b[0] - a[0])
        return (*P[-1], math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0]))
    for i in range(n): x, y, an = pt((i + .5) * step); q = an + .9; r = w * .52; line(c, [(x - math.cos(q) * r, y - math.sin(q) * r), (x + math.cos(q) * r, y + math.sin(q) * r)], w * .20, Q(mix(rgb(col), INK, .45)))
    if cut:
        x, y, an = pt(L_)
        for d in (-.55, -.18, .2, .6): q = an + d; line(c, [(x, y), (x + math.cos(q) * w * 1.5, y + math.sin(q) * w * 1.5)], w * .62, inkk()); line(c, [(x, y), (x + math.cos(q) * w * 1.45, y + math.sin(q) * w * 1.45)], w * .30, Q(mix(rgb(col), (1, 1, 1), .35)))
def sagline(a, b, sag, n=18): return [(lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n) + sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
def arctext(c, s, cx, cy, r, a0, a1, size, col=PAPER, stroke=0.0, flat=1.0, mirror=False, ink=None):
    """Letters along an arc (angles in radians, 0 is up). mirror: read from behind."""
    n = len(s)
    for i, ch in enumerate(s):
        an = lerp(a0, a1, (i + .5) / n); c.save(); c.translate(cx + math.sin(an) * r, cy - math.cos(an) * r * flat); c.rotate(math.atan2(math.sin(an) * flat, math.cos(an))); c.scale(-1 if mirror else 1, 1); text(c, ch, 0, 0, size, col, stroke=stroke, stroke_col=ink or INK); c.restore()

# ---------------- the raft ----------------
RUB, RUB_D, TENT, TENT_D, TENT_L = '4A56A0', '333C78', 'FF7A34', 'DB5420', 'FFA04E'
def raft3(c, x, y, s, t=0.0, tilt=0.0, who=None, door=1.0, lamp=0.0, name=True, painter=True, anchor=True, flat=0.0, sag=0.0, glowin=0.0, wet=0.0, front=None):
    """The life raft from the side. x, y: middle of its water line; s: its width. who(c) draws him in the door, in raft units (the door is at about (.02, -.30)); front(c): arms that hang over the ring.
    flat: 0..1 the lower ring has lost its air; sag: 0..1 the tent hangs; glowin: light inside."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .0125; ink = inkk(); fs = lambda col, k=1.0: fsq(c, col, lw * k); dy = .055 * flat; ap = -.665 + .15 * sag
    if anchor: line(c, [(-.47, -.08), (-.62, .06), (-.80, .30)], .012, Q('F6E3B0'))
    c.translate(0, dy)
    # tent
    TP = [(-.455, -.17), ((-.45, -.47), (-.24 - .05 * sag, ap), (-.02 - .10 * sag, ap)), ((.22, ap), (.44, -.47 + .10 * sag), (.455, -.17))]
    curved(c, TP); fs(TENT); c.save(); curved(c, TP); c.clip()
    c.new_path(); c.move_to(-.5, -.1); c.curve_to(-.42, -.36, -.30, -.52, -.24, ap + .03); c.curve_to(-.33, -.40, -.34, -.28, -.33, -.1); c.close_path(); c.set_source_rgba(*Q(TENT_D), .75); c.fill(); c.new_path(); c.move_to(.5, -.1); c.curve_to(.44, -.40, .30, -.55, .20, ap + .03); c.curve_to(.33, -.42, .36, -.30, .365, -.1); c.close_path(); c.set_source_rgba(*Q(TENT_D), .55); c.fill()
    soft(c, -.12, ap + .11, .20, .055, Q(TENT_L), .8, -.12); c.restore()
    curved(c, TP, False); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    # lamp on top
    c.arc(-.02 - .10 * sag, ap - .010, .020, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, mix(Q('F3EBD0'), rgb('FFF2B0'), lamp), lw * .8, ink)
    if lamp > .02: glow(c, -.02 - .10 * sag, ap - .02, .20, rgb('FFE9A0'), .85 * lamp)
    # door
    DP = [(-.215, -.165), ((-.225, -.40 + .06 * sag), (-.13, -.515 + .12 * sag), (.02, -.515 + .12 * sag)), ((.17, -.515 + .12 * sag), (.255, -.40 + .06 * sag), (.255, -.165))]
    if door > .03:
        curved(c, DP); c.save(); c.clip(); c.set_source_rgb(*mix(Q('5A2A3A'), rgb('FFC860'), glowin * .75)); c.paint(); grad(c, 0, -.52, 0, -.15, ((0, Q('2E1630'), .9), (1, Q('6E3440'), .2))); c.paint()
        if glowin > .02: glow(c, .02, -.28, .34, rgb('FFD97A'), .7 * glowin)
        if who: who(c)
        if door < .97: c.rectangle(-.3, -.6 + .46 * 0, .6, .46 * (1 - door)); c.set_source_rgb(*Q(TENT_L)); c.fill(); line(c, [(-.3, -.6 + .46 * (1 - door)), (.3, -.6 + .46 * (1 - door))], lw, ink)
        c.restore(); curved(c, DP); c.set_source_rgb(*ink); c.set_line_width(lw * 3.0); c.stroke_preserve(); c.set_source_rgb(*Q(TENT_L)); c.set_line_width(lw * 1.35); c.stroke()
        # rolled flap, tied to one side
        for k in (0, 1): rr(c, .262 + .004 * k, -.40 + k * .001, .040, .235, .02)
        fs(TENT_L, .9); [line(c, [(.262, yy), (.302, yy + .006)], lw * .7, ink) for yy in (-.345, -.235)]
    else:
        curved(c, DP); c.set_source_rgb(*ink); c.set_line_width(lw * 1.4); c.stroke(); line(c, [(.02, -.51 + .12 * sag), (.02, -.17)], lw * 2.0, ink); line(c, [(.02, -.51 + .12 * sag), (.02, -.17)], lw * .7, Q('FFE6A8')); rr(c, .008, -.205, .024, .044, .01); fs(SUN, .7)
        if glowin > .02: c.save(); curved(c, TP); c.clip(); glow(c, .02, -.30, .40, rgb('FFD97A'), .55 * glowin); c.restore()
    if name: arctext(c, 'PENELOPE', .02, -.165, .405 - .10 * sag, -.96, .96, .068, Q(PAPER, max(.6, AMB[0])), .0085, 1.0, ink=ink)
    # rings of air
    h = .125; f = 1 - .52 * flat
    rr(c, -.497, -.085 + (1 - f) * .04, .994, h * f, h * f / 2); fs(RUB_D); rr(c, -.478, -.080 - h + .012 + (1 - f) * .02, .956, h, h / 2); fs(RUB); c.save(); rr(c, -.478, -.080 - h + .012 + (1 - f) * .02, .956, h, h / 2); c.clip(); line(c, [(-.44, -.163), (.44, -.163)], .016, Q('9FAAE6'), .75); c.restore()
    for xx in (-.36, .31): rr(c, xx, -.158, .085, .030, .008); c.set_source_rgb(*Q('F2F4FF')); c.fill()
    # grab line in loops
    for i in range(6): a = -.42 + i * .14; c.new_path(); c.move_to(a, -.120); c.curve_to(a + .025, -.058, a + .115, -.058, a + .14, -.120); c.set_source_rgb(*ink); c.set_line_width(.017); c.stroke_preserve(); c.set_source_rgb(*Q('F6E3B0')); c.set_line_width(.008); c.stroke()
    for i in range(7): c.arc(-.42 + i * .14, -.122, .0125, 0, 2 * math.pi); fs('F6E3B0', .6)
    text(c, '6 PERSONS', .02, -.016, .038, Q('C6CEF6'), track=.002) if flat < .3 else None
    if painter: sw = .012 * math.sin(t * 1.7); rope(c, [(.455, -.12), (.505, -.10), (.535 + sw * .5, -.03), (.545 + sw, .045)], .016, cut=True)
    if front: front(c)
    if wet > .01:
        for i in range(12): v = (t * 1.3 + i * .37) % 1; a = -1.2 + 2.4 * ((i * .618) % 1); xx = .47 * math.sin(a); yy = -.17 - .47 * math.cos(a) * (1 - .1 * abs(a)); oval(c, xx, yy + .10 * v, .005, .010); c.set_source_rgba(*Q('DFF4FF'), .8 * wet * (1 - v)); c.fill()
    c.restore()
def him_in(t, look=(0, 0), mood='calm', dx=0.0, dy=0.0, r=.082, arms=True, **k):
    """Him in the door of raft3: returns (who, front). dy: how far he ducks."""
    def who(c): bustv(c, .02 + dx, -.325 + dy, r, t, hands=((-1.5, 2.2), (1.5, 2.2)), lit=max(.55, AMB[0]), mood=mood, look=look, **k)
    def front(c):
        for s in (-1, 1): c.arc(.02 + dx + s * r * 1.35, -.183, r * .30, 0, 2 * math.pi); fsq(c, EMBER, r * .10)
    return who, (front if arms else None)
def float_(w, i, x, t): return w.at(i, x, t), w.tilt(i, x, t) * .8

# ---------------- Penelope ----------------
HULLC, HULL2, STRIPE, WOODC, SAILC, MINT = 'FFF0D8', 'E6CFC0', 'E8445A', 'B9784A', 'FFF6E4', '7FD6C2'
def sunbadge(c, x, y, r, col, a=1.0):
    """The sunrise from his cap."""
    c.save(); c.translate(x, y); c.new_path(); c.arc(0, 0, r, math.pi, 2 * math.pi); c.close_path(); fillc(c, col, a)
    for an in (-1.05, -.52, 0, .52, 1.05): line(c, [(math.sin(an) * r * 1.36, -math.cos(an) * r * 1.36), (math.sin(an) * r * 1.85, -math.cos(an) * r * 1.85)], r * .30, col, a)
    line(c, [(-r * 1.6, r * .26), (r * 1.6, r * .26)], r * .30, col, a); c.restore()
def bell3(c, x, y, s, rot=0.0, clap=0.0, bracket=True):
    """A brass bell. x, y: where it hangs; s: its height."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .075
    if bracket: line(c, [(-.02, -.10), (-.02, .06)], .13, inkk()); line(c, [(-.02, -.10), (-.02, .06)], .05, Q(WOODC))
    c.rotate(rot); line(c, [(0, .55), (.55 * math.sin(clap), .55 + .52 * math.cos(clap))], .11, inkk()); c.arc(.55 * math.sin(clap), .56 + .52 * math.cos(clap), .095, 0, 2 * math.pi); fsq(c, 'C98A2E', lw * .7)
    c.new_path(); c.move_to(-.46, .92); c.curve_to(-.34, .78, -.36, .30, -.24, .14); c.curve_to(-.14, .02, .14, .02, .24, .14); c.curve_to(.36, .30, .34, .78, .46, .92); c.close_path(); fsq(c, 'F2B63C', lw); c.save(); c.new_path(); c.move_to(-.46, .92); c.curve_to(-.34, .78, -.36, .30, -.24, .14); c.curve_to(-.14, .02, .14, .02, .24, .14); c.curve_to(.36, .30, .34, .78, .46, .92); c.close_path(); c.clip(); line(c, [(-.17, .22), (-.24, .80)], .09, Q('FFE9A8'), .9); line(c, [(-.5, .74), (.5, .74)], .05, Q('B87A22')); c.restore(); c.arc(0, .03, .075, 0, 2 * math.pi); fsq(c, 'C98A2E', lw * .8); c.restore()
def lifering(c, x, y, r, name=True, rot=0.0, shine=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.new_sub_path(); c.arc_negative(0, 0, r * .50, 2 * math.pi, 0); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(*mix(Q('FFFAF0'), rgb('FFF1C0'), shine)); c.fill_preserve(); c.save(); c.clip()
    for i in range(4): c.new_path(); c.move_to(0, 0); a = i * math.pi / 2 + math.pi / 4; c.arc(0, 0, r * 1.2, a - .30, a + .30); c.close_path(); c.set_source_rgb(*mix(Q(EMBER), rgb('FF8A4A'), shine)); c.fill()
    c.restore(); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.new_sub_path(); c.arc_negative(0, 0, r * .50, 2 * math.pi, 0); c.set_source_rgb(*inkk()); c.set_line_width(r * .10); c.stroke(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    if name: arctext(c, 'PENELOPE', 0, 0, r * .655, -1.02, 1.02, r * .25, inkk())
    c.restore()
def beacon3(c, x, y, s, on=0.0, t=0.0, holder=True, lit=None):
    """The emergency beacon: a yellow float with a lamp and an aerial, in its holder. on: it calls."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .055; line(c, [(.13, -.36), (.13, -1.05)], .060, inkk()); line(c, [(.13, -.36), (.13, -1.02)], .022, Q('F4F4F8'))
    rr(c, -.24, -.34, .48, .84, .10); fsq(c, 'FFD21F', lw); c.rectangle(-.235, .10, .47, .13); c.set_source_rgb(*Q('F05A2C')); c.fill(); rr(c, -.24, -.34, .48, .84, .10); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); c.new_path(); c.arc(-.05, -.34, .13, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, mix(Q('E8F4FF'), (1, 1, 1), on), lw * .8, inkk()); text(c, 'SOS', 0, -.02, .19, inkk())
    if on > .02: glow(c, -.05, -.40, 1.1, (1, 1, 1), .8 * on); glow(c, -.05, -.40, 2.4, rgb('FF6A4A'), .35 * on)
    if holder:
        rr(c, -.32, .02, .64, .62, .08); c.set_source_rgba(*Q('8E9AC8'), .55); c.fill_preserve(); c.set_source_rgb(*inkk()); c.set_line_width(lw); c.stroke(); rr(c, -.38, .14, .76, .16, .05); fsq(c, '5B66A8', lw * .8); c.arc(.0, .22, .045, 0, 2 * math.pi); fsq(c, PAPER, lw * .5)
    c.restore()
def wheel3(c, x, y, r, rot=0.0, flat=1.0, col=WOODC, n=8):
    """A ship's wheel."""
    c.save(); c.translate(x, y); c.scale(flat, 1); c.rotate(rot); lw = r * .055
    for i in range(n): a = i * 2 * math.pi / n; line(c, [(math.cos(a) * r * .12, math.sin(a) * r * .12), (math.cos(a) * r * 1.26, math.sin(a) * r * 1.26)], r * .20, inkk()); line(c, [(math.cos(a) * r * .12, math.sin(a) * r * .12), (math.cos(a) * r * 1.24, math.sin(a) * r * 1.24)], r * .10, Q(col))
    for w, q in ((r * .30, inkk()), (r * .19, Q(col))): c.new_path(); c.arc(0, 0, r * .84, 0, 2 * math.pi); c.set_source_rgb(*q); c.set_line_width(w); c.stroke()
    c.new_path(); c.arc(0, 0, r * .84, -2.4, -.9); c.set_source_rgba(*Q('F0B884'), .8); c.set_line_width(r * .05); c.stroke()
    for i in range(n): a = i * 2 * math.pi / n; c.arc(math.cos(a) * r * 1.27, math.sin(a) * r * 1.27, r * .095, 0, 2 * math.pi); fsq(c, col, lw)
    c.new_path(); c.arc(0, 0, r * .20, 0, 2 * math.pi); fsq(c, 'F2B63C', lw * 1.1); line(c, [(0, -r * .84 - r * .09), (0, -r * .84 + r * .09)], r * .09, Q('F2B63C')); c.restore()
def ragged(P, seed=0, amp=.05, n=9):
    """The edge from P[0] to P[1] torn into points."""
    R = random.Random(seed); (x0, y0), (x1, y1) = P; L_ = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L_, (x1 - x0) / L_; out = [(x0, y0)]
    for i in range(1, 2 * n): v = i / (2 * n) + R.uniform(-.012, .012); d = amp * (R.uniform(.35, 1) if i % 2 else -R.uniform(.1, .5)); out.append((lerp(x0, x1, v) + nx * d, lerp(y0, y1, v) + ny * d))
    return out + [(x1, y1)]
def penelope(c, x, y, s, t=0.0, tilt=0.0, rag=0.0, win=0.0, winc='FFD66A', sails=1.0, wind=1.0, who=None, name=True, rope_=False, bell=0.0, wrot=0.0, bulbs=0.0, beacon=True, lampon=0.0, ring=True, rx=.335):
    """Penelope from the side, bow to the right. x, y: middle of her water line; s: her length. rag: 0 whole sails, 1 in rags; win: light in the first window (the fridge); who(c): somebody at the wheel, in boat units.
    bulbs: string lights; rope_: the cut end of the raft's rope hangs from her rail."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .0085; ink = inkk(); fs = lambda col, k=1.0: fsq(c, col, lw * k); sw = .010 * math.sin(t * 2.1) * wind; mx = .045
    # rigging behind the sails
    for a, b in (((mx, -1.17), (-.47, -.20)), ((mx, -1.17), (.505, -.20))): line(c, [a, b], .0045, ink)
    # jib
    if sails > .02:
        bl = .055 * wind
        if rag < .5: c.new_path(); c.move_to(.065, -1.08); c.curve_to(.20, -.80, .34, -.48, .485, -.215); c.curve_to(.36, -.23 + bl, .22, -.24 + bl, .10, -.285); c.curve_to(.125 + bl, -.55, .11 + bl, -.82, .065, -1.08); c.close_path(); fs(SAILC); c.new_path(); c.move_to(.068, -1.05); c.curve_to(.20, -.80, .34, -.48, .47, -.222); c.curve_to(.33, -.36, .20, -.62, .068, -1.05); c.close_path(); c.set_source_rgba(*Q('F0D2B8'), .7); c.fill()
        else:
            for k, (a, b, w) in enumerate(((.10, .28, .05), (.36, .58, .07), (.66, .80, .045))):
                p = lambda v: (lerp(.065, .485, v), lerp(-1.08, -.215, v)); q = [p(a), p(b)]; e = ragged([(q[1][0] - .03 - .10 * w * 10 * .3 + sw * 2, q[1][1] + .10 + w), (q[0][0] - .05 + sw * 3, q[0][1] + .12)], k + 3, .02, 3); c.new_path(); c.move_to(*q[0]); c.line_to(*q[1]); [c.line_to(*z) for z in e]; c.close_path(); fs(SAILC, .8)
    # main sail
    if sails > .02:
        bl = .045 * wind
        MS = lambda: (c.new_path(), c.move_to(.030, -1.135), c.curve_to(.022 - bl * .3, -.85, .026, -.60, .030, -.365), c.curve_to(-.12, -.345, -.28, -.335, -.425, -.340), c.curve_to(-.36 - bl, -.56, -.16 - bl, -.92, .030, -1.135), c.close_path())
        if rag < .5:
            MS(); fs(SAILC); c.save(); MS(); c.clip(); c.new_path(); c.move_to(.04, -1.2); c.line_to(-.08, -.3); c.line_to(.04, -.3); c.close_path(); c.set_source_rgba(*Q('F0D2B8'), .55); c.fill(); [line(c, [(-.5, yy), (.05, yy - .04)], .004, Q('D9BFA8')) for yy in (-.50, -.68, -.86)]; sunbadge(c, -.135, -.475, .066, Q(EMBER)); c.restore(); MS(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        else:      # what the storm has left: a torn piece on the mast, two strips on the boom, half a sun on it
            c.new_path(); c.move_to(.030, -1.135); c.line_to(.030, -.70); E = ragged([(-.02 + sw, -.70), (-.205 + sw * 2, -.795)], 5, .035, 3) + ragged([(-.205 + sw * 2, -.795), (.030, -1.135)], 8, .012, 5)[1:]; [c.line_to(*z) for z in E]; c.close_path(); fs(SAILC, .9)
            c.new_path(); c.move_to(.030, -.60); c.line_to(.030, -.362); c.line_to(-.425, -.337); E = ragged([(-.415 + sw, -.40), (-.30 + sw * 2, -.565)], 11, .02, 3) + ragged([(-.30 + sw * 2, -.565), (-.175 + sw * 2, -.455)], 13, .03, 3)[1:] + ragged([(-.175 + sw * 2, -.455), (-.09 + sw, -.64)], 17, .025, 3)[1:] + ragged([(-.09 + sw, -.64), (.030, -.60)], 19, .02, 2)[1:]; [c.line_to(*z) for z in E]; c.close_path(); fs(SAILC, .9)
            c.save(); c.new_path(); c.move_to(.030, -.60); c.line_to(.030, -.362); c.line_to(-.425, -.337); [c.line_to(*z) for z in E]; c.close_path(); c.clip(); sunbadge(c, -.135, -.475, .066, Q(EMBER)); c.restore()
            for k, (xx, L_) in enumerate(((-.36, .10), (-.22, .13), (-.05, .09))): a = .5 * math.sin(t * 2.4 + k) * wind; line(c, [(xx, -.335), (xx - .02 * a - .012, -.335 + L_ * .5), (xx - .05 * a, -.335 + L_)], .018, ink); line(c, [(xx, -.335), (xx - .02 * a - .012, -.335 + L_ * .5), (xx - .05 * a, -.335 + L_)], .010, Q(SAILC))
    # mast and boom
    line(c, [(mx, -1.19), (mx, -.22)], .026, ink); line(c, [(mx, -1.18), (mx, -.22)], .012, Q(WOODC)); line(c, [(mx, -.350), (-.44, -.325)], .024, ink); line(c, [(mx, -.350), (-.435, -.325)], .011, Q(WOODC)); c.arc(mx, -1.20, .013, 0, 2 * math.pi); fill_stroke(c, mix(Q('F3EBD0'), (1, 1, .85), lampon), lw * .7, ink); (glow(c, mx, -1.20, .16, (1, 1, .9), .8 * lampon) if lampon > .02 else None)
    # cabin
    rr(c, -.165, -.262, .372, .13, .035); fs(HULLC); c.rectangle(-.150, -.262 + .006, .342, .022); c.set_source_rgb(*Q(MINT)); c.fill(); c.save(); c.translate(.13, -.262); c.rotate(-.05); rr(c, -.055, -.012, .13, .018, .004); fs('2B4A9A', .8); c.restore()
    for i, xx in enumerate((-.095, .020, .135)):
        v = win if i == 0 else 0; c.arc(xx, -.195, .034, 0, 2 * math.pi); fill_stroke(c, Q('F2B63C'), lw, ink); c.arc(xx, -.195, .023, 0, 2 * math.pi); c.set_source_rgb(*mix(mix(Q('2C3E7A'), Q('8FC4E8'), clamp(AMB[0] * 1.6 - .8)), rgb(winc), v)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
        if v < .5: line(c, [(xx - .010, -.203), (xx - .002, -.211)], .005, (1, 1, 1), .5 * AMB[0])
        if v > .02: glow(c, xx, -.195, .30, rgb(winc), .75 * v); glow(c, xx, -.195, .08, (1, 1, .85), .8 * v)
    # wheel, helmsman, bell, rail
    if who: who(c)
    line(c, [(-.335, -.13), (-.335, -.225)], .030, ink); line(c, [(-.335, -.13), (-.335, -.225)], .016, Q(WOODC)); wheel3(c, -.335, -.232, .046, wrot, .55)
    bell3(c, -.195, -.300, .052, .30 * bell, -.9 * bell, False); line(c, [(-.195, -.33), (-.195, -.296)], .007, ink)
    for a, b in (((-.462, -.225), (-.25, -.222)), ((.27, -.232), (.500, -.255))): line(c, [a, b], .0060, ink)
    for xx, y0, y1 in ((-.458, -.13, -.226), (-.40, -.13, -.226), (-.255, -.13, -.224), (.275, -.15, -.233), (.39, -.165, -.244), (.497, -.18, -.256)): line(c, [(xx, y0), (xx, y1)], .0060, ink)
    if beacon: beacon3(c, -.402, -.262, .050)
    # hull
    HP = [(-.478, -.145), ((-.30, -.125), (.18, -.125), (.515, -.205)), ((.500, -.13), (.43, -.02), (.330, .035)), ((.10, .062), (-.28, .062), (-.445, .035)), ((-.462, -.02), (-.474, -.08), (-.478, -.145))]
    curved(c, HP); fs(HULLC, 1.15); c.save(); curved(c, HP); c.clip(); c.new_path(); c.move_to(-.6, -.040); c.curve_to(-.2, -.018, .2, -.022, .6, -.070); c.line_to(.6, .2); c.line_to(-.6, .2); c.close_path(); c.set_source_rgb(*Q(STRIPE)); c.fill(); c.new_path(); c.move_to(-.6, .012); c.curve_to(-.2, .026, .2, .024, .6, -.010); c.line_to(.6, .2); c.line_to(-.6, .2); c.close_path(); c.set_source_rgb(*Q('7A2A48')); c.fill()
    grad(c, -.5, 0, .5, 0, ((0, INK, .22), (.22, INK, 0), (.8, INK, 0), (1, INK, .18))); c.paint(); c.restore(); line(c, bez([(-.478, -.145), ((-.30, -.125), (.18, -.125), (.515, -.205))]), .022, ink); line(c, bez([(-.474, -.146), ((-.30, -.126), (.18, -.126), (.508, -.204))]), .010, Q(WOODC)); curved(c, HP); c.set_source_rgb(*ink); c.set_line_width(lw * 1.15); c.stroke()
    if name: c.save(); c.translate(-.285, -.062); c.rotate(.02); text(c, 'PENELOPE', 0, 0, .052, Q('3C4480'), track=.003); c.restore()
    if ring: lifering(c, -.300, -.190, .044, True)
    if rope_: line(c, [(rx - .012, -.232), (rx + .012, -.232)], .020, ink); rope(c, [(rx, -.236), (rx + .003, -.15), (rx - .006 + sw, -.08), (rx + sw * 1.6, -.010)], .0125, cut=True)
    if bulbs > .02:
        for (a, b), sg in ((((-.462, -.225), (mx, -1.17)), .10), (((mx, -1.17), (.500, -.255)), .09)):
            P = sagline(a, b, sg, 14); line(c, P, .004, ink)
            for i, p in enumerate(P[1:-1]): col = rgb(('FFD66A', 'FF8A7A', '8DF0C0', 'FFE9B0')[i % 4]); k = bulbs * (.8 + .2 * math.sin(t * 2 + i)); glow(c, p[0], p[1] + .010, .055, col, .7 * k); c.arc(p[0], p[1] + .010, .0088, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .4), k)
    c.restore()
def penfront(c, x, y, s, t=0.0, tilt=0.0, win=(0.0, 0.0), rag=1.0, smile=0.0, foam=0.0, winc='FFD66A'):
    """Penelope from the front, seen from the water. x, y: where her bow meets the water; s: height of her mast. The two windows look at you."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .0068; ink = inkk(); fs = lambda col, k=1.0: fsq(c, col, lw * k); sw = .012 * math.sin(t * 1.9)
    for a, b in (((0, -.98), (-.185, -.305)), ((0, -.98), (.185, -.305)), ((0, -.98), (0, -.335))): line(c, [a, b], .0035, ink)
    # rags of sail, blown to one side
    E = ragged([(.055 + sw, -.80), (.215 + sw * 2, -.60)], 4, .025, 4) + ragged([(.215 + sw * 2, -.60), (.115 + sw * 2, -.52)], 6, .02, 2)[1:] + ragged([(.115 + sw * 2, -.52), (.004, -.60)], 7, .02, 2)[1:]; c.new_path(); c.move_to(.004, -.965); [c.line_to(*z) for z in E]; c.close_path(); fs(SAILC, .9)
    E = ragged([(.010, -.505), (.10 + sw, -.46)], 9, .012, 2) + ragged([(.10 + sw, -.46), (.255 + sw, -.41)], 12, .035, 4)[1:]; c.new_path(); c.move_to(.004, -.385); [c.line_to(*z) for z in E]; c.line_to(.262, -.372); c.close_path(); fs(SAILC, .9)
    line(c, [(0, -1.0), (0, -.38)], .021, ink); line(c, [(0, -.995), (0, -.38)], .010, Q(WOODC)); line(c, [(0, -.384), (.27, -.370)], .017, ink); line(c, [(0, -.384), (.268, -.370)], .008, Q(WOODC)); c.arc(0, -1.005, .011, 0, 2 * math.pi); fs('C8C4B8', .7)
    # cabin with its two round windows
    rr(c, -.128, -.415, .256, .12, .045); fs(HULLC); c.rectangle(-.118, -.409, .236, .016); c.set_source_rgb(*Q(MINT)); c.fill()
    for k in (0, 1):
        xx = (-.062, .062)[k]; v = win[k]; c.arc(xx, -.352, .036, 0, 2 * math.pi); fill_stroke(c, Q('F2B63C'), lw, ink); c.arc(xx, -.352, .025, 0, 2 * math.pi); c.set_source_rgb(*mix(mix(Q('1A2250'), Q('8FC4E8'), clamp(AMB[0] * 1.6 - .8)), rgb(winc), v)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
        if v > .02: glow(c, xx, -.352, .34, rgb(winc), .75 * v); glow(c, xx, -.352, .09, (1, 1, .85), .85 * v)
    # hull
    HP = [(-.205, -.312), ((-.150, -.292), (-.05, -.318), (0, -.352)), ((.05, -.318), (.150, -.292), (.205, -.312)), ((.202, -.17), (.105, -.045), (.018, .030)), ((.008, .036), (-.008, .036), (-.018, .030)), ((-.105, -.045), (-.202, -.17), (-.205, -.312))]
    curved(c, HP); fs(HULLC, 1.2); c.save(); curved(c, HP); c.clip(); c.new_path(); c.move_to(-.3, -.115); c.curve_to(-.12, -.055, -.05, -.05, 0, -.085); c.curve_to(.05, -.05, .12, -.055, .3, -.115); c.line_to(.3, .1); c.line_to(-.3, .1); c.close_path(); c.set_source_rgb(*Q(STRIPE)); c.fill(); c.rectangle(0, -.4, .3, .5); c.set_source_rgba(*ink, .16); c.fill(); c.restore()
    line(c, bez([(-.205, -.312), ((-.150, -.292), (-.05, -.318), (0, -.352)), ((.05, -.318), (.150, -.292), (.205, -.312))]), .020, ink); line(c, bez([(-.200, -.312), ((-.150, -.293), (-.05, -.318), (0, -.352)), ((.05, -.318), (.150, -.293), (.200, -.312))]), .0095, Q(WOODC)); line(c, [(0, -.350), (0, .030)], .011, ink); curved(c, HP); c.set_source_rgb(*ink); c.set_line_width(lw * 1.2); c.stroke()
    for k in (-1, 1): line(c, [(k * .197, -.31), (k * .190, -.375), (k * .02, -.415)], .005, ink)
    # the anchor on her bow: a mouth that is hard to read in the dark, and a smile in the morning
    if smile > .02:
        c.push_group(); line(c, [(0, -.330), (0, -.205)], .022, ink); line(c, [(0, -.328), (0, -.207)], .010, Q('9AA6CF')); c.new_path(); c.arc(0, -.258, .052, .35, math.pi - .35); c.set_source_rgb(*ink); c.set_line_width(.024); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*Q('9AA6CF')); c.set_line_width(.011); c.stroke(); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(smile)
    c.restore()
    if foam > .01:
        for k in (-1, 1):
            for i in range(7): v = i / 6; r = s * (.030 - .016 * v) * (1 + .15 * math.sin(t * 5 + i)); puff(c, x + k * s * (.02 + .20 * v), y + s * (.020 + .014 * math.sin(i * 2 + t * 3)), r, mix(rgb('FFFFFF'), AMB[1], .25), .75 * foam * (1 - .5 * v))

# ---------------- Dinner ----------------
def dinner(c, x, y, s, t=0.0, face=1, mood='calm', look=(0, 0), blink=0.0, tilt=0.0, glow_=0.0, swim=1.0, out=0.0):
    """A small fish with a high forehead and an opinion. x, y: his middle; s: his length; face: 1 looks right. mood: calm, worried, happy, flat, shock. glow_: the sea lights him up."""
    wag = math.sin(t * 7 * max(.3, swim)) * .5 * swim; q = lambda col: mix(Q(col, max(.45, AMB[0])), rgb('B8FFF6'), .62 * glow_); ink = mix(inkk(), rgb('0A5A6A'), .7 * glow_); lw = .026
    if glow_ > .02:
        glow(c, x, y, s * 1.15, rgb('4CF0F0'), .55 * glow_)
        for i in range(14): v = i / 13; puff(c, x - face * s * (.35 + 1.9 * v), y + s * .10 * math.sin(t * 7 - v * 7) * v + s * .04 * math.sin(i * 2.4), s * (.13 * (1 - v) + .02), rgb('7DF8F2'), .50 * glow_ * (1 - v))
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k, ink)
    # tail, back fin
    c.save(); c.translate(-.34, .01); c.rotate(wag * .45); c.new_path(); c.move_to(.05, -.045); c.curve_to(-.04, -.06, -.10, -.16, -.24, -.235); c.curve_to(-.16, -.10, -.145, -.05, -.115, 0); c.curve_to(-.145, .05, -.16, .10, -.24, .235); c.curve_to(-.10, .16, -.04, .06, .05, .045); c.close_path(); fs('2F7FE0'); c.restore()
    c.new_path(); c.move_to(.285, -.215); c.curve_to(.20, -.36, .06, -.335, -.02, -.305); c.curve_to(-.05, -.325, -.10, -.30, -.12, -.265); c.curve_to(-.16, -.27, -.20, -.23, -.215, -.195); c.curve_to(-.26, -.19, -.30, -.13, -.335, -.075); c.line_to(-.30, -.02); c.line_to(.2, -.1); c.close_path(); fs('2F7FE0')
    c.new_path(); c.move_to(.10, .15); c.curve_to(.04, .25, -.06, .27, -.12, .25); c.curve_to(-.09, .20, -.06, .16, -.05, .11); c.close_path(); fs('2F7FE0', .9)
    def body(): c.new_path(); c.move_to(-.355, -.040); c.curve_to(-.20, -.145, -.02, -.235, .16, -.248); c.curve_to(.33, -.255, .425, -.155, .432, -.010); c.curve_to(.436, .06, .415, .115, .355, .150); c.curve_to(.20, .215, -.10, .150, -.355, .050); c.close_path()
    body(); fs('C6E94A'); c.save(); body(); c.clip(); g = cairo.LinearGradient(0, -.25, 0, .2)
    for v, col in ((0, '28A7D8'), (.30, '4FC8A8'), (.52, 'C6E94A'), (1, 'FFE868')): g.add_color_stop_rgb(v, *q(col))
    c.set_source(g); c.paint(); [(c.arc(a, b, .017, 0, 2 * math.pi), fillc(c, q('2F7FE0'), .85)) for a, b in ((.02, -.10), (-.08, -.05), (.06, -.02), (-.16, .0), (-.04, .04), (.10, .06), (-.24, -.01), (-.12, .07))]; c.new_path(); c.arc(.43, -.05, .30, 2.5, 3.9); c.set_source_rgba(*ink, .28); c.set_line_width(.018); c.stroke(); c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    c.save(); c.translate(.075, .045); c.rotate(.35 + .35 * math.sin(t * 5) * swim); c.new_path(); c.move_to(.02, -.03); c.curve_to(-.07, -.035, -.13, .01, -.155, .075); c.curve_to(-.09, .085, -.02, .07, .03, .03); c.close_path(); fs('FFD23F', .85); c.restore()
    # eye, brow, mouth
    ex, ey, er = .265, -.075, .092 * (1.16 if mood == 'shock' else 1); c.arc(ex, ey, er, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw * .9, ink)
    if blink > .5: c.arc(ex, ey, er, 0, 2 * math.pi); fill_stroke(c, q('4FC8A8'), lw * .9, ink); line(c, [(ex - er * .8, ey + .01), (ex + er * .8, ey + .01)], lw * .8, ink)
    else:
        pr = er * (.34 if mood == 'shock' else .55); c.arc(ex + look[0] * er * .38, ey + look[1] * er * .36, pr, 0, 2 * math.pi); fillc(c, INK); c.arc(ex + look[0] * er * .38 + pr * .35, ey + look[1] * er * .36 - pr * .4, pr * .30, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        if mood == 'flat': c.save(); c.arc(ex, ey, er, 0, 2 * math.pi); c.clip(); c.rectangle(ex - er * 1.2, ey - er * 1.2, er * 2.4, er * 1.16); fillc(c, q('4FC8A8')); c.restore(); line(c, [(ex - er, ey - er * .06), (ex + er, ey - er * .06)], lw, ink); c.arc(ex, ey, er, 0, 2 * math.pi); c.set_source_rgb(*ink); c.set_line_width(lw * .9); c.stroke()
    if mood == 'worried': line(c, [(ex - .075, ey - .118), (ex + .075, ey - .165)], lw * 1.1, ink)
    if mood == 'shock': line(c, [(ex - .07, ey - .165), (ex + .07, ey - .165)], lw, ink)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(lw * 1.05); c.new_path()
    if mood == 'happy': c.arc(.375, .035, .052, .15, math.pi * .85); c.stroke()
    elif mood == 'worried': c.move_to(.425, .075); [c.line_to(.425 - .026 * i, .075 + (.016 if i % 2 else -.004)) for i in range(1, 5)]; c.stroke()
    elif mood == 'shock': oval(c, .392, .075, .022, .034); fillc(c, ink)
    else: c.move_to(.432, .062); c.curve_to(.40, .050, .36, .050, .325, .066); c.stroke(); c.move_to(.415, .088); c.curve_to(.40, .098, .375, .098, .36, .092); c.set_line_width(lw * .7); c.stroke()
    c.restore()

# ---------------- under water ----------------
UW = {'blue': ('6CBCF0', '1F78CC', '0B3C80'), 'red': ('8E2038', '3E0C22', '12040E'), 'fog': ('5F7982', '2C434E', '10202A'), 'rain': ('4C6A74', '1C3640', '08161E'), 'pink': ('D8A4A8', '7E6A9C', '2E2F66'), 'star': ('2B5CC0', '123078', '050B2E'), 'morn': ('7FE0DC', '1E94B4', '0A3C70'), 'noon': ('8CE8D0', '1C98AC', '0A4A78'), 'glow': ('0E4E62', '06293C', '010B14'), 'two': ('2C3590', '151A56', '05061E'), 'storm': ('2A5A58', '0E2C32', '02090D'), 'six': ('4A3C90', '1E1858', '06051C'), 'gold': ('E08A8E', '7A4A8E', '2A2060'), 'dusk': ('9A5C9C', '4A387E', '161444'), 'home': ('3C72C6', '153A8C', '050E34'), 'sun': ('F0A898', '9A6CA0', '3C3478')}
def deep(c, t, tod, y0=0.0, y1=H, rays=.5, amp=0.0, motes=40, hz=None, slant=.35, box=(-300, W + 300)):
    """Water seen from inside or cut open: from y0 down. rays: light from above; amp: the surface moves; motes: little things that drift."""
    U = UW[tod]; sy = lambda x: y0 + amp * (math.sin(x / 210 + t * 1.5) + .4 * math.sin(x / 90 - t * 2.1))
    c.save(); c.new_path(); c.move_to(box[0], y1 + 60); [c.line_to(x, sy(x)) for x in range(int(box[0]), int(box[1]) + 31, 30)]; c.line_to(box[1] + 30, y1 + 60); c.close_path(); c.clip()
    grad(c, 0, y0, 0, y1, ((0, U[0]), (.42, U[1]), (1, U[2]))); c.paint()
    if rays > .01:
        R = random.Random(3)
        for i in range(9): x = R.uniform(box[0], box[1]); w_ = R.uniform(40, 170); k = (.5 + .5 * math.sin(t * R.uniform(.5, 1.1) + i * 2)) * rays; g = cairo.LinearGradient(0, y0, 0, y0 + (y1 - y0) * .85); g.add_color_stop_rgba(0, 1, 1, .92, .20 * k); g.add_color_stop_rgba(1, 1, 1, 1, 0); L_ = y1 - y0; poly(c, [(x, y0 - 20), (x + w_, y0 - 20), (x + w_ * 1.9 + L_ * slant, y1), (x - w_ * .4 + L_ * slant, y1)]); c.set_source(g); c.fill()
    R = random.Random(11)
    for i in range(motes): x = (R.uniform(0, 1) * (box[1] - box[0]) + t * R.uniform(-14, 14)) % (box[1] - box[0]) + box[0]; y = lerp(y0, y1, R.random()) + 8 * math.sin(t * R.uniform(.5, 1.2) + i); c.arc(x, y, R.uniform(1.2, 3.6), 0, 2 * math.pi); fillc(c, (1, 1, 1), R.uniform(.08, .32))
    c.restore()
    if amp > .01: line(c, [(x, sy(x)) for x in range(int(box[0]), int(box[1]) + 31, 30)], 7, mix(rgb(OC[tod]['crest']), (1, 1, 1), .3), .85); line(c, [(x, sy(x) + 13) for x in range(int(box[0]), int(box[1]) + 31, 30)], 3, rgb(OC[tod]['crest']), .35)
    return sy
def belly(c, x, y, s, t=0.0, tilt=0.0, flat=0.0):
    """What hangs under the raft: its floor and three bags of water. y: water line."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .0125; c.new_path(); c.move_to(-.44, .035); c.curve_to(-.3, .10, .3, .10, .44, .035); c.close_path(); fsq(c, '2A3166', lw)
    for i, xx in enumerate((-.29, 0, .29)): w = .010 * math.sin(t * 2 + i); c.new_path(); c.move_to(xx - .085, .055); c.line_to(xx - .070 + w, .200); c.curve_to(xx - .03 + w, .222, xx + .03 + w, .222, xx + .070 + w, .200); c.line_to(xx + .085, .055); c.close_path(); fsq(c, '39427E', lw); [(c.arc(xx + d + w * .5, .095, .010, 0, 2 * math.pi), fillc(c, inkk())) for d in (-.04, 0, .04)]
    c.restore()
def chute(c, x, y, s, t=0.0, open_=1.0, to=None, col='FFC93A', face=-1):
    """The sea anchor: a parachute that stands in the water. x, y: where its lines meet; s: its size; to: where the rope goes; face: -1 it opens to the left... the lines are on the other side."""
    if to: P = sagline((x, y), to, s * .10); line(c, P, s * .050, inkk()); line(c, P, s * .024, Q('F6E3B0'))
    c.save(); c.translate(x, y); c.scale(s * -face, s); o = lerp(.12, 1, open_); b = .02 * math.sin(t * 2.3)
    pts = [(-.62, -.40 * o), (-.66, -.20 * o), (-.67, 0), (-.66, .20 * o), (-.62, .40 * o)]
    for p in pts: line(c, [(0, 0), p], .020, inkk())
    c.new_path(); c.move_to(-.62, -.42 * o); c.curve_to(-.86, -.46 * o + b, -1.16, -.24 * o, -1.18, 0); c.curve_to(-1.16, .24 * o, -.86, .46 * o + b, -.62, .42 * o); c.curve_to(-.70, .20 * o, -.70, -.20 * o, -.62, -.42 * o); c.close_path(); fsq(c, col, .034)
    for k in (-.5, 0, .5): c.new_path(); c.move_to(-.665 + abs(k) * .05, k * .80 * o * .5); c.curve_to(-.90, k * .62 * o, -1.08, k * .30 * o, -1.17, 0); c.set_source_rgb(*inkk()); c.set_line_width(.018); c.stroke()
    c.new_path(); c.move_to(-.62, -.42 * o); c.curve_to(-.86, -.46 * o + b, -1.10, -.30 * o, -1.15, -.10 * o); c.curve_to(-1.02, -.28 * o, -.84, -.34 * o, -.655, -.28 * o); c.close_path(); fillc(c, Q('F0762E'), .85); c.restore()
def chutefloor(c, x, y, s, t=0.0):
    """The same thing lying on the floor, where it is no use."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .030
    for i, (a, b, d) in enumerate((((.20, .02), (.55, -.16), (.86, .06)), ((.20, .05), (.50, .12), (.80, .10)), ((.18, .08), (.44, .20), (.90, .16)))): c.new_path(); c.move_to(*a); c.curve_to(b[0] - .1, b[1], b[0] + .1, b[1], *d); c.set_source_rgb(*inkk()); c.set_line_width(.035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*Q('F6E3B0')); c.set_line_width(.015); c.stroke()
    c.new_path(); c.move_to(-.78, .10); c.curve_to(-.80, -.10, -.58, -.12, -.52, -.24); c.curve_to(-.44, -.36, -.26, -.22, -.18, -.28); c.curve_to(-.04, -.38, .10, -.24, .14, -.12); c.curve_to(.30, -.06, .34, .06, .22, .12); c.curve_to(-.1, .20, -.5, .20, -.78, .10); c.close_path(); fsq(c, 'FFC93A', lw)
    for P in (((-.52, -.22), (-.46, -.04), (-.56, .10)), ((-.18, -.27), (-.20, -.06), (-.10, .14)), ((.13, -.11), (.02, .0), (.10, .12))): c.new_path(); c.move_to(*P[0]); c.curve_to(*P[1], *P[1], *P[2]); c.set_source_rgba(*inkk(), .8); c.set_line_width(.018); c.stroke()
    c.new_path(); c.move_to(-.44, -.05); c.curve_to(-.36, -.20, -.26, -.18, -.20, -.10); c.curve_to(-.24, .04, -.38, .08, -.44, -.05); c.close_path(); fillc(c, Q('F0762E'), .85); c.restore()

# ---------------- the card ----------------
STEPS = ('RECOGNITION', 'INVENTORY', 'SHELTER', 'SIGNALS', 'WATER', 'FOOD', 'PLAY'); STEPC = ('E8445A', 'F07A2E', 'F2B21F', '3FBF7A', '2F9ED8', '5B66D8', 'B05AC8')
def stepicon(c, n, x, y, s, col=INK):
    c.save(); c.translate(x, y); c.scale(s, s); L_ = lambda P, w=.13: line(c, P, w, col)
    if n == 1: poly(c, [(0, -.5), (.52, .42), (-.52, .42)]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.set_line_width(.13); c.stroke(); L_([(0, -.14), (0, .10)]); c.arc(0, .27, .075, 0, 2 * math.pi); fillc(c, col)
    if n == 2: rr(c, -.40, -.24, .80, .66, .12); c.set_source_rgb(*col); c.set_line_width(.13); c.stroke(); c.new_path(); c.arc(0, -.24, .18, math.pi, 2 * math.pi); c.stroke(); L_([(-.40, .04), (.40, .04)], .10)
    if n == 3: c.new_path(); c.move_to(-.52, .10); c.line_to(.52, .10); c.curve_to(.46, .34, .30, .44, .10, .44); c.line_to(-.26, .44); c.curve_to(-.42, .44, -.50, .30, -.52, .10); c.close_path(); fillc(c, col); L_([(-.02, .05), (-.02, -.50)], .10); poly(c, [(.06, -.46), (.06, -.04), (.42, -.04)]); fillc(c, col)
    if n == 4: rr(c, -.10, -.10, .20, .56, .06); fillc(c, col); [L_([(math.sin(a) * .26, -.16 - math.cos(a) * .16), (math.sin(a) * .46, -.16 - math.cos(a) * .36)], .10) for a in (-1.1, -.55, 0, .55, 1.1)]
    if n == 5: c.new_path(); c.move_to(0, -.52); c.curve_to(.12, -.24, .36, .0, .36, .18); c.curve_to(.36, .38, .20, .48, 0, .48); c.curve_to(-.20, .48, -.36, .38, -.36, .18); c.curve_to(-.36, 0, -.12, -.24, 0, -.52); c.close_path(); fillc(c, col)
    if n == 6: oval(c, .06, 0, .36, .22); fillc(c, col); poly(c, [(-.22, 0), (-.52, -.24), (-.52, .24)]); fillc(c, col); c.arc(.24, -.05, .05, 0, 2 * math.pi); fillc(c, PAPER)
    if n == 7: c.arc(0, 0, .44, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(.11); c.stroke(); [(c.arc(k * .15, -.10, .065, 0, 2 * math.pi), fillc(c, col)) for k in (-1, 1)]; c.new_path(); c.arc(0, .02, .22, .35, math.pi - .35); c.set_source_rgb(*col); c.set_line_width(.10); c.stroke()
    c.restore()
def tick(c, x, y, s, k=1.0, col='1FA85A'):
    """A check mark, drawn by hand. k: how much of it is there."""
    if k <= 0: return
    A, B, D = (-.42, .02), (-.10, .36), (.52, -.44); c.save(); c.translate(x, y); c.scale(s, s); P = [A, tuple(lerp(a, b, clamp(k / .35)) for a, b in zip(A, B))] + ([tuple(lerp(a, b, clamp((k - .35) / .65)) for a, b in zip(B, D))] if k > .35 else []); line(c, P, .34, PAPER); line(c, P, .22, rgb(col)); c.restore()
def card7(c, x, y, w, t=0.0, done=(0,) * 7, rot=0.0, hi=0, pulse=0.0, wet=0.0):
    """The Coast Guard's seven steps, laminated. done: 0..1 for every step (its check mark); hi: this row lights up."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(w, w); h = 1.36; rr(c, -.5 + .02, -h / 2 + .03, 1, h, .06); c.set_source_rgba(0, 0, 0, .30); c.fill(); rr(c, -.5, -h / 2, 1, h, .06); fill_stroke(c, Q('FFFBF0', max(.62, AMB[0])), .020, INK); c.save(); rr(c, -.5, -h / 2, 1, h, .06); c.clip(); c.rectangle(-.5, -h / 2, 1, .235); fillc(c, Q('27356F', max(.62, AMB[0]))); text(c, '7 STEPS', 0, -h / 2 + .118, .115, PAPER, track=.008); text(c, 'TO STAY ALIVE AT SEA', 0, -h / 2 + .195, .056, SUN, track=.002)
    for i in range(7):
        yy = -h / 2 + .235 + .155 * (i + .5); lit = hi == i + 1
        if lit: c.rectangle(-.5, yy - .0775, 1, .155); fillc(c, SUN_L, .75 + .25 * math.sin(t * 6) * pulse)
        elif i % 2: c.rectangle(-.5, yy - .0775, 1, .155); fillc(c, INK, .045)
        c.arc(-.385, yy, .052, 0, 2 * math.pi); fillc(c, Q(STEPC[i], max(.62, AMB[0]))); text(c, str(i + 1), -.385, yy + .026, .076, PAPER); stepicon(c, i + 1, -.265, yy, .085, INK); text(c, STEPS[i], -.195, yy + .025, .072, INK, align='l')
        rr(c, .345, yy - .044, .088, .088, .018); c.set_source_rgba(*INK, .75); c.set_line_width(.011); c.stroke(); tick(c, .392, yy - .004, .125, done[i])
    c.save(); c.rotate(-.5); c.rectangle(-.9, -.36, 1.8, .10); fillc(c, (1, 1, 1), .16); c.rectangle(-.9, -.22, 1.8, .035); fillc(c, (1, 1, 1), .13); c.restore(); c.restore(); c.arc(0, -h / 2 + .030, .016, 0, 2 * math.pi); fillc(c, INK); c.restore()

# ---------------- inside the tent ----------------
def waterbag(c, x, y, s, rot=0.0, full=1.0, burst=0.0, lit=None):
    """A bag of drinking water."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * lerp(.35, 1, full)); lw = .045; c.new_path(); c.move_to(-.32, -.46); c.line_to(.32, -.46); c.curve_to(.38, -.1, .40, .2, .36, .48); c.curve_to(.1, .54, -.1, .54, -.36, .48); c.curve_to(-.40, .2, -.38, -.1, -.32, -.46); c.close_path(); fsq(c, 'BFE9FF', lw); c.save(); c.clip() if False else None; c.restore()
    c.new_path(); c.move_to(-.345, -.14); c.curve_to(-.15, -.19, .15, -.09, .35, -.14); c.curve_to(.385, .1, .385, .3, .345, .455); c.curve_to(.1, .505, -.1, .505, -.345, .455); c.curve_to(-.385, .3, -.385, .1, -.345, -.14); c.close_path(); fillc(c, Q('4DB4F0')); rr(c, -.24, .02, .48, .27, .05); fillc(c, Q(PAPER, max(.6, AMB[0]))); text(c, 'WATER', 0, .20, .135, INK); line(c, [(-.24, -.36), (-.27, -.04)], .05, (1, 1, 1), .6); rr(c, -.36, -.56, .72, .12, .04); fsq(c, '2F6FD8', lw * .8); c.restore()
def tent3(c, t, tod, view=None, x=960, y=540, z=1.0, rot=0.0, actors=None, front=None, card=(0,) * 7, hi=0, letters=.35, bags=0, chute_=False, boots=0, flood=0.0, dark=0.0, holes=(), door=1.0, eye=0.0, sag=0.0, pocket=True, lampin=0.0, cardon=True, sway=1.0, glowin=0.0, hot=0.0):
    """Inside the raft, looking out of its door. view(c) paints what is outside (1920x1080, horizon where it likes). letters: how well one can read the roof from behind; eye: yellow light from a window outside;
    flood: water on the floor; dark and holes: night() over everything; door: 1 open, 0 shut."""
    sg = .010 * math.sin(t * 1.25) * sway
    with Look(c, x, y, z, rot + sg * .6):
        base = Q('FF8138'); c.set_source_rgb(*base); c.paint(); c.rectangle(-900, -700, 3720, 2500); c.fill(); AX, AY = 960, -190 + 120 * sag; F = [(-700, 900), (-120, 820), (330, 800), (610, 800), (1310, 800), (1590, 800), (2040, 820), (2620, 900)]
        for i in range(len(F) - 1):
            if i % 2 == 0: poly(c, [(AX, AY), F[i], F[i + 1]]); fillc(c, Q('E05F22'), .55)
        for p in F: line(c, [(AX, AY), p], 9, inkk(), .55); line(c, [(AX - 6, AY), (p[0] - 8, p[1])], 3, Q('FFB473'), .6)
        glow(c, 960, 480, 1000, Q('FFC37A'), .38 * AMB[0] * door + .10)
        if hot > .01: glow(c, 960, 60, 1300, rgb('FFE08A'), .45 * hot)
        if eye > .01: glow(c, 960, 460, 900, rgb('FFD66A'), .42 * eye)
        # what is printed on the roof, from behind
        if letters > .01: arctext(c, 'EPOLENEP', 960, 860 + 60 * sag, 726, -.80, .80, 138, mix(Q('B8401A'), INK, .45 * letters), 0, 1.0, mirror=True) if letters < .99 else arctext(c, 'EPOLENEP', 960, 860 + 60 * sag, 726, -.80, .80, 138, mix(Q('5A1A20'), INK, .5), 0, 1.0, mirror=True)
        # the door
        DP = [(575, 810), ((560, 420), (720, 235 + 90 * sag), (960, 235 + 90 * sag)), ((1200, 235 + 90 * sag), (1360, 420), (1345, 810))]
        c.save(); curved(c, DP); c.clip()
        if door > .02 and view: c.save(); view(c); c.restore()
        else: c.set_source_rgb(*Q('E9742E')); c.paint()
        if door < .98:
            for k in (-1, 1): e = 960 + k * 395 * door; poly(c, [(960 + k * 420, 200), (e, 200), (e + 14 * math.sin(t * 2), 500), (e, 830), (960 + k * 420, 830)]); fillc(c, Q('F07A34')); line(c, [(e, 200), (e + 14 * math.sin(t * 2), 500), (e, 830)], 10, inkk())
            if door < .05: line(c, [(960, 240), (960, 820)], 24, inkk()); line(c, [(960, 240), (960, 820)], 9, Q('FFE6A8')); [line(c, [(948, yy), (972, yy)], 4, inkk()) for yy in range(260, 800, 26)]; rr(c, 944, 742, 32, 60, 10); fsq(c, SUN, 9)
        c.restore()
        for w_, col in ((74, inkk()), (50, Q(RUB)),): curved(c, DP, False); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
        curved(c, [(566, 810), ((551, 414), (714, 226 + 90 * sag), (956, 226 + 90 * sag))], False); c.set_source_rgba(*Q('9FAAE6'), .8); c.set_line_width(9); c.stroke()
        # rings and floor
        f_ = 34 * sag; rr(c, -500, 792 + f_, 2920, 120, 60); fsq(c, RUB, 16); line(c, [(-460, 822 + f_), (2380, 822 + f_)], 14, Q('9FAAE6'), .7); rr(c, -500, 896 + f_, 2920, 110 - f_, 50); fsq(c, RUB_D, 16); c.rectangle(-900, 985, 3720, 900); grad(c, 0, 985, 0, 1200, ((0, Q('6C7AB8')), (1, Q('3C4784')))); c.fill(); line(c, [(-900, 985), (2820, 985)], 14, inkk())
        for i in range(8): line(c, [(-500 + i * 420, 1010), (-560 + i * 440, 1240)], 5, inkk(), .25)
        if pocket:
            rr(c, 60, 420, 330, 250, 26); fsq(c, 'D9581F', 13); torch3(c, 128, 430, 120, -.1); [flare_stick(c, 214 + i * 46, 470, 150, .06 * (i - 1)) for i in range(3)]; whistle3(c, 352, 412, 52); rr(c, 60, 520, 330, 150, 22); fsq(c, 'F08A3E', 13); line(c, [(80, 545), (370, 545)], 5, inkk(), .4)
        if cardon: line(c, [(1640, 215), (1640, 300)], 7, inkk()); card7(c, 1640, 520, 340, t, card, .02 + sg * 1.5, hi)
        if lampin > .01: glow(c, 960, 60, 620, rgb('FFE3A0'), .5 * lampin)
        for i in range(bags): waterbag(c, 118 + (i % 3) * 112, 1010 - (i // 3) * 92, 104, (.08, -.05, .06)[i % 3])
        if chute_: chutefloor(c, 1380, 1000, 330)
        if boots: [boot3(c, 1130 + i * 130, 1006, 120, .06 * (1 - 2 * i)) for i in range(boots)]
        if actors: actors(c)
        if flood > .01:
            y0 = lerp(1080, 915, flood); c.new_path(); c.move_to(-900, 1500); [c.line_to(x_, y0 + 7 * math.sin(x_ / 110 + t * 2.2) + 4 * math.sin(x_ / 47 - t * 3)) for x_ in range(-900, 2821, 30)]; c.line_to(2820, 1500); c.close_path(); c.set_source_rgba(*Q('3E86C8'), .80); c.fill_preserve(); c.set_source_rgba(*Q('CFEFFF'), .9); c.set_line_width(6); c.stroke()
        if front: front(c)
        if dark > .01: night(c, dark, holes, mix((.02, .02, .08), AMB[1], .25))
def flare_stick(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.11, -.5, .22, 1.0, .05); fsq(c, 'E8283C', .055); rr(c, -.11, .10, .22, .40, .05); fsq(c, '3C4480', .055); rr(c, -.125, -.58, .25, .14, .04); fsq(c, PAPER, .05); c.restore()
def whistle3(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.arc(-.18, .06, .32, 0, 2 * math.pi); fsq(c, 'FF5A5F', .10); rr(c, -.18, -.27, .76, .26, .05); fsq(c, 'FF5A5F', .10); c.arc(-.18, .06, .12, 0, 2 * math.pi); fillc(c, inkk()); rr(c, .10, -.22, .12, .12, .02); fillc(c, inkk()); c.restore()
def boot3(c, x, y, s, rot=0.0, water=0.0, col='FFC23D', who=None):
    """A rubber boot, standing at x, y. water: how full it is; who(c): somebody who looks out of it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .055
    if who: who(c)
    c.new_path(); c.move_to(-.30, -.98); c.line_to(.16, -.98); c.curve_to(.16, -.70, .16, -.50, .18, -.36); c.curve_to(.34, -.32, .60, -.26, .62, -.04); c.line_to(-.32, -.04); c.curve_to(-.34, -.4, -.32, -.7, -.30, -.98); c.close_path(); fsq(c, col, lw); rr(c, -.36, -.09, 1.02, .11, .04); fsq(c, 'B5653A', lw); rr(c, -.345, -1.03, .55, .13, .05); fsq(c, 'FFE08A', lw); line(c, [(-.20, -.80), (-.21, -.35)], .06, (1, 1, 1), .45 * AMB[0])
    if water > .02: oval(c, -.07, -.985, .23, .055); fsq(c, '4DB4F0', lw * .7)
    c.restore()

# ---------------- in her cabin ----------------
def melon3(c, x, y, r, rot=0.0, face=0.0, crack=0.0):
    """A very big watermelon."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r, r * .84); c.arc(0, 0, 1, 0, 2 * math.pi); fsq(c, '3FA05A', .085); c.save(); c.arc(0, 0, 1, 0, 2 * math.pi); c.clip()
    for k in (-.78, -.40, 0, .40, .78): c.new_path(); P = [(-1.05, k * .35)] + [(-1.05 + 2.1 * i / 9, k * (.35 + .95 * math.sin(math.pi * i / 9)) + (.055 if i % 2 else -.055)) for i in range(1, 9)] + [(1.05, k * .35)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*Q('1F6A3E')); c.set_line_width(.15); c.stroke()
    oval(c, -.30, -.55, .42, .16, -.25); fillc(c, (1, 1, 1), .28 * AMB[0]); c.restore(); c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(.085); c.stroke(); line(c, [(.98, .02), (1.13, -.05)], .10, inkk()); line(c, [(.98, .02), (1.12, -.05)], .05, Q('A8C060')); c.restore()
def slice3(c, x, y, s, rot=0.0, bite=0.0):
    """A slice of it. bite: 0..1 how much is eaten."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); W3_ = lambda r: (c.new_path(), c.arc(0, -.2, r, .12, math.pi - .12), c.close_path())
    W3_(.62); fsq(c, '3FA05A', .055); W3_(.53); fillc(c, Q('F2FFE0')); W3_(.47); fillc(c, Q('FF4F63')); [(oval(c, a, b, .022, .038, a * .8), fillc(c, INK)) for a, b in ((-.24, -.05), (-.08, .02), (.10, .0), (.26, -.06), (-.14, .13), (.05, .15), (.17, .10))]
    if bite > .02:
        for i in range(3): c.arc(-.20 + i * .19, -.17, .13 * bite + .02, 0, 2 * math.pi); c.set_operator(cairo.OPERATOR_OVER); fillc(c, Q('7FB6E8') if False else (0, 0, 0), 0)
    c.restore()
def fridge3(c, x, y, s, open_=0.0, t=0.0, note=True, lit=1.0):
    """The little fridge under the counter. x, y: middle of its foot; s: its height; open_: 0..1 how far the door is open (hinge on the left); its lamp is on when the door is open."""
    w, h = .74, 1.0; on = clamp(open_ * 5) * lit; c.save(); c.translate(x, y); c.scale(s, s); lw = .032
    rr(c, -w / 2, -h, w, h, .07); fsq(c, 'DDE7F2', lw); rr(c, -w / 2 + .055, -h + .055, w - .11, h - .11, .05); fill_stroke(c, mix(Q('31406E'), rgb('FFF3B8'), on), lw * .7, inkk())
    if on > .02:
        c.save(); rr(c, -w / 2 + .055, -h + .055, w - .11, h - .11, .05); c.clip(); glow(c, 0, -h + .16, .8, rgb('FFE27A'), .8 * on)
        for yy in (-.66, -.36): c.rectangle(-w / 2, yy, w, .022); fillc(c, 'B8C8DC')
        for xx, col, hh in ((-.21, 'FFFFFF', .15), (-.09, 'FF9FB8', .12), (.03, 'FFFFFF', .15), (.16, 'FFD23F', .20)): rr(c, xx - .045, -.66 - hh, .09, hh, .02); fill_stroke(c, rgb(col), .014)
        rr(c, -.24, -.36 - .13, .24, .13, .03); fill_stroke(c, rgb('F0C38A'), .014); rr(c, -.24, -.36 - .085, .24, .035, .01); fillc(c, '7CCB5A'); c.arc(.14, -.43, .062, 0, 2 * math.pi); fill_stroke(c, rgb('E8445A'), .014); rr(c, -.22, -.30, .15, .22, .03); fill_stroke(c, rgb('FFF6C8'), .014); text(c, 'MILK', -.145, -.17, .05, INK); rr(c, .0, -.24, .22, .16, .03); fill_stroke(c, rgb('9FD8F0'), .014); c.restore()
    k = lerp(1, -.42, ease(open_)); ww = w * k     # the door swings toward us
    if open_ < .98 or True:
        x0 = -w / 2; sk = .10 * math.sin(open_ * math.pi * .8); poly(c, [(x0, -h), (x0 + ww, -h - sk), (x0 + ww, sk), (x0, 0)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fsq(c, 'F4F8FF' if k > 0 else 'C8D4E6', lw)
        if k > .25: rr(c, x0 + ww * .86, -h * .62, max(.01, .055 * k), .26, .02); fsq(c, '9AA6CF', lw * .7); (rr(c, x0 + ww * .20, -h * .74, .30 * k, .20, .01), fsq(c, 'FFE27A', lw * .5), text(c, 'SHUT!', x0 + ww * .20 + .15 * k, -h * .74 + .13, .10 * k, inkk())) if note else None
        elif k < 0: [line(c, [(x0 + ww * .1, yy), (x0 + ww * .9, yy)], .02, inkk(), .4) for yy in (-.7, -.4)]
    c.restore()
    if on > .02: glow(c, x + s * .05, y - s * .62, s * 1.9, rgb('FFE07A'), .50 * on)
def radio3(c, x, y, s, t=0.0, on=1.0, talk=0.0, mic=True, ch='16'):
    """The ship's radio on the wall, with a hand microphone on a curly cord."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .030; rr(c, -.62, -.32, 1.24, .64, .07); fsq(c, '39427E', lw); rr(c, -.54, -.23, .50, .33, .04); fill_stroke(c, mix(Q('1A2250'), rgb('8DF0C0'), on), lw * .8, inkk()); text(c, ch, -.29, .035, .28, mix(Q('39427E'), INK, on)) if on > .3 else None
    [line(c, [(.06, -.20 + i * .07), (.30, -.20 + i * .07)], .026, inkk()) for i in range(5)]; [(c.arc(xx, yy, .062, 0, 2 * math.pi), fsq(c, '9AA6CF', lw * .8)) for xx, yy in ((.47, -.13), (.47, .10))]; [(rr(c, -.52 + i * .15, .155, .11, .075, .02), fsq(c, ('E8445A', 'DDE7F2', 'DDE7F2', 'DDE7F2')[i], lw * .6)) for i in range(4)]
    if on > .02: glow(c, -.29, -.06, .62, rgb('8DF0C0'), .45 * on)
    if mic: P = [(-.50, .32)] + [(-.62 - .05 * math.sin(i * 1.7) - .16 * i / 9, .36 + .055 * i) for i in range(1, 10)] + [(-.80, .72)]; line(c, P, .050, inkk()); line(c, P, .022, Q('5B66A8')); mic3(c, -.86, .10, .40, .1)
    c.restore()
    if talk > .02: [(c.new_path(), c.arc(x + s * .18, y - s * .05, s * (.75 + .30 * i + .05 * math.sin(t * 12)), -.55, .55), c.set_source_rgba(*rgb('9FF0D8'), .75 * talk * (1 - i * .28)), c.set_line_width(s * .035), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i in range(3)]
def mic3(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .07; c.new_path(); c.move_to(-.30, -.48); c.curve_to(-.1, -.58, .1, -.58, .30, -.48); c.curve_to(.36, -.1, .28, .2, .20, .52); c.curve_to(.08, .60, -.08, .60, -.20, .52); c.curve_to(-.28, .2, -.36, -.1, -.30, -.48); c.close_path(); fsq(c, '2A3166', lw); [line(c, [(-.16, -.36 + i * .11), (.16, -.36 + i * .11)], .05, Q('8E9AC8')) for i in range(4)]; rr(c, -.42, -.16, .13, .34, .04); fsq(c, 'E8445A', lw * .7); c.restore()
CABV = 2300
def cabin3(c, t, x=1100, y=540, z=1.0, rot=0.0, lamp_=1.0, flood=0.0, melon='shelf', fr=0.0, broken=0.0, radio_=1.0, talk=0.0, dark=0.0, holes=(), actors=None, front=None, sway=1.0, sky='gold', book=True, spray=0.0, melonpos=None, stairs=None, tod=None):
    """Penelope from inside, 2300 wide: steps up to the deck on the left, the kitchen in the middle, the radio and a bunk on the right. melon: 'shelf', 'floor' or None; fr: how far the fridge is open; flood: water on the floor; broken: the pipe."""
    sg = .018 * math.sin(t * 1.05) * sway
    with Look(c, x, y, z, rot + sg):
        c.set_source_rgb(*Q('F2DDBE')); c.rectangle(-500, -400, 3300, 2100); c.fill(); [line(c, [(xx, 60), (xx, 940)], 5, Q('CFA98A'), .8) for xx in range(-460, 2800, 92)]
        c.rectangle(-500, -400, 3300, 480); c.set_source_rgb(*Q('8A5238')); c.fill(); line(c, [(-500, 82), (2800, 82)], 16, inkk()); [(c.rectangle(xx, -400, 96, 470), fsq(c, 'A9683F', 11)) for xx in range(-250, 2800, 420)]
        glow(c, 1130, 300, 900, rgb('FFD98A'), .40 * lamp_)
        # floor
        c.rectangle(-500, 936, 3300, 800); c.set_source_rgb(*Q('9A5E3E')); c.fill(); line(c, [(-500, 936), (2800, 936)], 14, inkk()); [line(c, [(xx, 940), (xx * 1.25 - 280, 1300)], 5, inkk(), .4) for xx in range(-400, 2800, 170)]
        # the way up
        rr(c, 120, -760, 380, 1460, 30); fsq(c, 'A9683F', 16); c.save(); rr(c, 156, -780, 308, 1260, 20); c.clip(); (stairs(c) if stairs else (grad(c, 0, -80, 0, 480, [(i / 3, q) for i, q in enumerate(OC[sky]['sky'])]), c.paint())); c.restore(); rr(c, 156, -780, 308, 1260, 20); c.set_source_rgb(*inkk()); c.set_line_width(13); c.stroke()
        for i in range(4): yy = 520 + i * 118; rr(c, 100 - i * 6, yy, 420 + i * 12, 44, 10); fsq(c, 'C98A5A', 13); (c.rectangle(130, yy + 44, 360, 74), fillc(c, Q('5E3426'))) if i < 3 else None
        # kitchen: shelf, window, counter, tap
        for i in range(11): xx = 640 + (i % 6) * 62 + (31 if i > 5 else 0); yy = 330 - (72 if i > 5 else 0); rr(c, xx, yy - 72, 54, 70, 8); fsq(c, ('E8445A', '3FBF7A', '2F9ED8')[i % 3], 8); rr(c, xx + 6, yy - 50, 42, 28, 4); fillc(c, Q(PAPER)); text(c, 'BEANS', xx + 27, yy - 30, 14, INK)
        if melon == 'shelf': melon3(c, *(melonpos or (1130, 262))[:2], 82, .08 * math.sin(t * 1.6) * sway + (melonpos[2] if melonpos and len(melonpos) > 2 else 0))
        rr(c, 612, 330, 640, 24, 8); fsq(c, 'B9784A', 12); [line(c, [(xx, 330), (xx, 300)], 9, inkk()) for xx in (620, 1004, 1244)]; line(c, [(620, 318), (1004, 318)], 8, inkk())
        c.arc(1440, 268, 92, 0, 2 * math.pi); fsq(c, 'F2B63C', 14); c.save(); c.arc(1440, 268, 66, 0, 2 * math.pi); c.clip(); grad(c, 0, 150, 0, 330, [(i / 3, q) for i, q in enumerate(OC[sky]['sky'])]); c.paint(); c.rectangle(1300, 296, 300, 100); fillc(c, OC[sky]['sea'][1]); c.restore(); c.arc(1440, 268, 66, 0, 2 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(12); c.stroke()
        # the water pipe: from the tank behind the steps along the wall to the tap
        P1, P2 = [(560, 470), (1010, 470)], [(1070, 470), (1196, 470), (1196, 560)]; pc = 'D98A4A'
        for P in ((P1, P2) if broken > .02 else (P1 + P2[1:],)): line(c, P, 34, inkk()); line(c, P, 19, Q(pc)); line(c, [(p[0], p[1] - 4) for p in P], 5, Q('FFC896'), .8)
        if broken > .02:
            for i in range(9): v = (t * 2.1 + i / 9) % 1; oval(c, 1018 + (20 + 60 * (i % 3)) * v, 474 + 440 * v * v, 9 + 7 * v, 14 + 12 * v); fillc(c, Q('8FD4FF'), .9 * spray)
            if spray > .02: c.new_path(); c.move_to(1008, 462); c.curve_to(1060, 480, 1078, 640, 1082, 930); c.line_to(1036, 930); c.curve_to(1040, 660, 1030, 500, 1008, 482); c.close_path(); c.set_source_rgba(*Q('8FD4FF'), .75 * spray); c.fill()
            poly(c, [(1000, 452), (1022, 462), (1012, 472), (1026, 488), (1000, 490)]); fsq(c, 'B0602E', 7); poly(c, [(1080, 452), (1060, 460), (1070, 470), (1054, 486), (1080, 488)]); fsq(c, 'B0602E', 7)
        rr(c, 560, 588, 760, 46, 12); fsq(c, 'E0B07A', 14); c.rectangle(580, 634, 720, 300); fsq(c, 'B9784A', 14); [(rr(c, xx, 664, 190, 240, 14), fsq(c, 'CB8A58', 11), c.arc(xx + 160, 780, 12, 0, 2 * math.pi), fsq(c, 'F2B63C', 7)) for xx in (600,)]; rr(c, 1086, 664, 190, 240, 14); fsq(c, 'CB8A58', 11); c.arc(1112, 780, 12, 0, 2 * math.pi); fsq(c, 'F2B63C', 7)
        line(c, [(1196, 548), (1196, 520), (1150, 520), (1150, 548)], 30, inkk()); line(c, [(1196, 580), (1196, 520), (1150, 520), (1150, 546)], 16, Q('C8D4E6')); rr(c, 1064, 584, 190, 20, 8); fsq(c, '8E9AC8', 10); rr(c, 690, 530, 100, 58, 14); fsq(c, 'E8445A', 11); c.new_path(); c.arc(740, 530, 34, math.pi, 2 * math.pi); c.set_source_rgb(*inkk()); c.set_line_width(12); c.stroke()
        fridge3(c, 935, 926, 292, fr, t)
        # radio, bunk
        radio3(c, 1760, 300, 200, t, radio_, talk); rr(c, 1500, 700, 900, 300, 40); fsq(c, 'B9784A', 14); rr(c, 1530, 640, 900, 110, 50); fsq(c, 'FFF3E0', 13); rr(c, 1690, 622, 760, 150, 50); fsq(c, '4C7BD8', 13); [line(c, [(xx, 640), (xx - 14, 760)], 10, Q('FFD66A'), .9) for xx in range(1800, 2440, 130)]; rr(c, 1540, 596, 150, 90, 40); fsq(c, 'FFFFFF', 12)
        # lamp
        sw_ = .20 * math.sin(t * 1.6) * sway; c.save(); c.translate(1330, 84); c.rotate(sw_); line(c, [(0, 0), (0, 96)], 8, inkk()); poly(c, [(-54, 168), (54, 168), (26, 96), (-26, 96)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fsq(c, 'E8445A', 12); c.arc(0, 172, 26, 0, math.pi); c.close_path(); fill_stroke(c, mix(Q('8E8A98'), rgb('FFF3B0'), lamp_), 9, inkk()); (glow(c, 0, 186, 420, rgb('FFE08A'), .55 * lamp_) if lamp_ > .02 else None); c.restore()
        if melon == 'floor' and flood < .05: melon3(c, *(melonpos or (1330, 880))[:2], 82, melonpos[2] if melonpos and len(melonpos) > 2 else .3)
        if actors: actors(c)
        if flood > .01:
            y0 = lerp(990, 820, flood); fy = lambda x_: y0 + 9 * math.sin(x_ / 130 + t * 1.7) + 5 * math.sin(x_ / 53 - t * 2.3)
            mx_ = melonpos[0] if melonpos else 1330
            if melon == 'floor': melon3(c, mx_ + 14 * math.sin(t * .8), fy(mx_) + 6, 82, .3 + .12 * math.sin(t * 1.1))
            c.new_path(); c.move_to(-500, 1600); [c.line_to(x_, fy(x_)) for x_ in range(-500, 2821, 30)]; c.line_to(2820, 1600); c.close_path(); c.set_source_rgba(*Q('4FA8E0'), .72); c.fill_preserve(); c.set_source_rgba(*Q('DFF6FF'), .9); c.set_line_width(7); c.stroke()
            if book: c.save(); c.translate(720 + 10 * math.sin(t * .7), fy(720)); c.rotate(.10 * math.sin(t * 1.3)); poly(c, [(-70, 0), (0, 12), (70, 0), (70, -22), (0, -10), (-70, -22)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fsq(c, 'FFF6E4', 9); c.restore(); c.save(); bx_ = 566 if melonpos else 1560; c.translate(bx_, fy(bx_) + 4); c.rotate(1.2 + .1 * math.sin(t)); rr(c, -27, -35, 54, 70, 8); fsq(c, '3FBF7A', 8); c.restore()
        if front: front(c)
        if dark > .01: night(c, dark, holes, mix((.02, .02, .08), AMB[1], .2))

# ---------------- paper: a sea chart, a builder's drawing ----------------
class Chart:
    """with Chart(c, t, x, y, z): a sea chart; what you draw inside moves with it."""
    def __init__(s, c, t=0.0, x=960, y=540, z=1.0, rot=0.0, **k): s.c, s.x, s.y, s.z, s.rot, s.k = c, x, y, z, rot, k
    def __enter__(s): c = s.c; c.set_source_rgb(*rgb('CDE6EC')); c.paint(); c.save(); c.translate(960, 540); c.rotate(s.rot); c.scale(s.z, s.z); c.translate(-s.x, -s.y); chartpaper(c, **s.k); return c
    def __exit__(s, *a): s.c.restore()
def chartpaper(c, grid=True, land_=True):
    if grid: [line(c, [(xx, -400), (xx, 1500)], 2.5, rgb('8FB8C8'), .7) for xx in range(-480, 2500, 160)]; [line(c, [(-500, yy), (2500, yy)], 2.5, rgb('8FB8C8'), .7) for yy in range(-320, 1500, 160)]
    R = random.Random(4); [text(c, str(R.randint(900, 3400)), R.uniform(-300, 2300), R.uniform(-200, 1300), 26, rgb('7FA6B8'), font='Patrick Hand') for _ in range(46)]
    if land_: P = [(2500, -400), (1830, -400), (1790, -120), (1850, 40), (1780, 190), (1840, 330), (1760, 480), (1830, 640), (1790, 800), (1880, 960), (1840, 1200), (1900, 1500), (2500, 1500)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*rgb('A8D4E0')); c.set_line_width(70); c.stroke_preserve(); fill_stroke(c, rgb('F4E2B4'), 9, rgb('8A6A4A')); text(c, 'LAND', 1925, 560, 54, rgb('8A6A4A'))
def dotted(c, P, w=9, col='E8445A', k=1.0, dash=(26, 20)):
    """A dotted track along points; k: how much of it is drawn."""
    D = [0]; [D.append(D[-1] + math.dist(p, q)) for p, q in zip(P, P[1:])]; want = D[-1] * clamp(k); out = [P[0]]
    for i in range(1, len(P)):
        if D[i] <= want: out.append(P[i])
        else: v = (want - D[i - 1]) / max(1e-6, D[i] - D[i - 1]); out.append((lerp(P[i - 1][0], P[i][0], v), lerp(P[i - 1][1], P[i][1], v))); break
    if len(out) > 1: c.new_path(); c.move_to(*out[0]); [c.line_to(*p) for p in out[1:]]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_dash(dash); c.set_line_width(w); c.set_source_rgb(*(rgb(col) if isinstance(col, str) else col)); c.stroke(); c.set_dash([])
    return out[-1]
def crossmark(c, x, y, s, k=1.0, col='E8445A'): [line(c, [(x - s * k * a, y - s * k), (x + s * k * a, y + s * k)], w, q) for w, q in ((s * .62, INK), (s * .36, rgb(col))) for a in (1, -1)] if k > .02 else None
def sketch(c, t=0.0):
    """Paper of a builder's drawing: dark blue with a pale grid."""
    vgrad(c, [(0, '1C4A9C'), (1, '143670')]); [line(c, [(xx, 0), (xx, H)], 2 if xx % 240 else 4, (1, 1, 1), .10) for xx in range(0, W + 1, 60)]; [line(c, [(0, yy), (W, yy)], 2 if yy % 240 else 4, (1, 1, 1), .10) for yy in range(0, H + 1, 60)]
def plainboat(c, x, y, s, tilt=0.0, col=(1, 1, 1), a=1.0, fill=None):
    """Any boat, as a line drawing."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); curved(c, [(-.46, -.13), ((-.2, -.11), (.2, -.11), (.50, -.18)), ((.46, -.02), (.36, .06), (.26, .07)), ((.05, .09), (-.25, .09), (-.40, .06)), ((-.44, 0), (-.46, -.08), (-.46, -.13))]); (c.set_source_rgba(*(rgb(fill) if fill else (0, 0, 0)), a if fill else 0), c.fill_preserve()); c.set_source_rgba(*col, a); c.set_line_width(.018); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); rr(c, -.18, -.23, .34, .11, .03); c.stroke(); line(c, [(.04, -.23), (.04, -.95)], .018, col, a); poly(c, [(.01, -.92), (.01, -.30), (-.36, -.30)]); c.set_source_rgba(*col, a); c.set_line_width(.016); c.stroke(); c.restore()

# ---------------- chapter numbers: the light of the moon on the water ----------------
_glyph = {}
def glyphrows(s, size, step=15):
    """The spans of every row of a number, read from its letter shape."""
    key = (s, size, step)
    if key not in _glyph:
        sf, x = surface(size * 1.4, size * 1.4, True); text(x, s, size * .7, size * 1.08, size, (1, 1, 1)); sf.flush(); a = np.frombuffer(sf.get_data(), np.uint8).reshape(sf.get_height(), -1, 4)[:, :, 3] > 90; rows = []; ys = np.nonzero(a.any(1))[0]
        for yy in range(int(ys[0]), int(ys[-1]) + 1, step):
            q = np.nonzero(np.diff(np.concatenate([[0], a[yy].astype(int), [0]])))[0]; rows += [(yy - ys[0], (p - size * .7), (z - size * .7)) for p, z in zip(q[::2], q[1::2])]
        _glyph[key] = (rows, int(ys[-1] - ys[0]))
    return _glyph[key]
def waternumber(c, n, x, y, size, t, k=1.0, col=(1, 1, .92), wob=1.0, soft_=None):
    """The number n written in glitter, its top at y. k: how far it has come."""
    rows, hh = glyphrows(str(n), size); R = random.Random(n)
    if soft_: glow(c, x, y + hh * .5, size * .85, soft_, .38 * k)
    for i, (yy, a, b) in enumerate(rows):
        v = yy / hh; kk = clamp(k * 1.7 - v * .7)
        if kk <= 0: continue
        off = wob * (4 + 13 * v) * math.sin(t * 2.3 + yy * .055) + R.uniform(-5, 5); e = (9 + 15 * v) * math.sin(t * R.uniform(2, 4) + i); m = (a + b) / 2 + off; h_ = (b - a) / 2 * kk + e; al = .72 + .28 * math.sin(t * R.uniform(2.5, 5) + i * 1.7); oval(c, x + m, y + yy, max(6, h_), 5.6 + 1.6 * v); fillc(c, col, al)
        if i % 3 == 0: oval(c, x + (b if i % 2 else a) + off + (34 if i % 2 else -34) * (1 + v), y + yy + 4, 12 + 12 * v, 3); fillc(c, col, .5 * al * kk)

# ---------------- top of the picture: how far away is it? ----------------
def miniraft(c, x, y, s, a=1.0): c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, 0, .42, math.pi, 2 * math.pi); c.close_path(); fillc(c, TENT, a); rr(c, -.55, -.02, 1.1, .26, .13); fillc(c, '8E9AE6', a); c.restore()
def miniship(c, x, y, s, col=(1, 1, 1), a=1.0, eye=0.0, rag=True):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-.56, .0); c.line_to(.62, -.06); c.curve_to(.54, .18, .40, .28, .24, .28); c.line_to(-.36, .28); c.curve_to(-.48, .24, -.54, .14, -.56, 0); c.close_path(); fillc(c, col, a); line(c, [(.04, 0), (.04, -1.0)], .09, col, a)
    poly(c, [(-.02, -.95), (-.02, -.12), (-.46, -.12), (-.30, -.36), (-.38, -.44), (-.16, -.58), (-.22, -.68)] if rag else [(-.02, -.95), (-.02, -.12), (-.48, -.12)]); fillc(c, col, a); (c.arc(-.18, .10, .08, 0, 2 * math.pi), fillc(c, SUN, eye)) if eye > .02 else None; c.restore()
def tracker(c, x1, d, label, t=0.0, a=1.0, known=1.0, gold=0.0, bump=0.0, eye=0.0):
    """The strip at the top right. d: 1 far away, 0 alongside. x1: right end."""
    if a <= .01: return
    w = 560; x0 = x1 - w; c.push_group() if a < .999 else None; rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); xr = x1 - 52; xl = x0 + 60; xs = lerp(xr - 66, xl, d); lab = tw(label, 34) if label else 0
    c.set_dash([2, 13]); line(c, [(xs + 34, 74), (xr - 34, 74)], 5, (1, 1, 1), .55) if xr - xs > 90 else None; c.set_dash([]); miniraft(c, xr, 76, 42); miniship(c, xs, 78 - 5 * bump, 36 * (1 + .35 * bump), mix(rgb('E6EAFF'), SUN, gold), .55 + .45 * known, eye, gold < .5)
    if label:      # the words go where there is more room: between the two, or behind the ship
        L_, R_ = (x0 + 26, xs - 30), (xs + 34, xr - 34); q = R_ if R_[1] - R_[0] > L_[1] - L_[0] else L_; sz = min(34, 34 * (q[1] - q[0] - 8) / max(1, lab)); text(c, label, (q[0] + q[1]) / 2, 66 if q is R_ else 80, min(32, sz) if q is R_ else sz, SUN)
    if a < .999: g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)

# ---------------- things in the bag, and tools ----------------
def pump3(c, x, y, s, press=0.0, hose=None):
    """A foot pump like a small accordion. press: 0 up, 1 down."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .035; h = lerp(.62, .30, press); rr(c, -.50, -.10, 1.0, .12, .04); fsq(c, '39427E', lw)
    for i in range(4): yy = -.10 - h * (i + 1) / 4; rr(c, -.40 + .03 * (i % 2), yy, .80 - .06 * (i % 2), h / 4 + .01, .05); fsq(c, 'FFC93A', lw * .8)
    rr(c, -.46, -.10 - h - .10, .92, .12, .04); fsq(c, 'E8445A', lw); P = [(.48, -.06), (.70, -.04), (.82, -.20), (1.02, -.18)]; line(c, P, .11, inkk()); line(c, P, .06, Q('5B66A8')); c.restore()
def pills3(c, x, y, s, rot=0.0, gone=0):
    """A strip of pills against seasickness."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.52, -.34, 1.04, .68, .07); fsq(c, 'C8D4E6', .035)
    for i in range(8): xx, yy = -.36 + (i % 4) * .24, -.15 + (i // 4) * .30; c.arc(xx, yy, .085, 0, 2 * math.pi); (fsq(c, 'FFFFFF' if i >= gone else '8E9AC8', .028)); (line(c, [(xx - .05, yy), (xx + .05, yy)], .022, Q('B8C4D8')) if i >= gone else None)
    c.restore()
def knife3(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(0, -.13); c.line_to(.78, -.13); c.curve_to(.98, -.11, 1.02, .06, .92, .13); c.line_to(0, .13); c.close_path(); fsq(c, 'E6ECF8', .045); line(c, [(.05, .07), (.88, .07)], .035, Q('A8B4D0')); rr(c, -.72, -.17, .76, .34, .10); fsq(c, 'FF7A34', .045); [(c.arc(xx, 0, .035, 0, 2 * math.pi), fillc(c, inkk())) for xx in (-.52, -.18)]; c.restore()
def canister3(c, x, y, s, rot=0.0):
    """The raft before it is a raft."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -.55, -.30, 1.10, .60, .28); fsq(c, 'F6F2E6', .035); [line(c, [(xx, -.29), (xx, .29)], .05, Q('E8445A')) for xx in (-.24, .24)]; text(c, 'RAFT', 0, .075, .20, inkk()); c.restore()
def hatchdown(c, t, water=0.0, z=1.0, lit=0.0, who=None):
    """Looking straight down the steps into her cabin. water: how high it stands on the floor."""
    with Look(c, 960, 520, z, .012 * math.sin(t * 1.3)):
        c.set_source_rgb(*Q('8A5238')); c.rectangle(-300, -300, 2520, 1800); c.fill(); [line(c, [(-300, yy), (2220, yy)], 7, inkk(), .5) for yy in range(-240, 1500, 120)]; rr(c, 330, 90, 1260, 900, 40); fsq(c, 'C98A5A', 22); rr(c, 400, 150, 1120, 790, 26); c.save(); c.clip(); c.set_source_rgb(*Q('1A1230')); c.paint()
        poly(c, [(560, 260), (1360, 260), (1240, 760), (680, 760)]); fillc(c, Q('5A3426'))
        # floor far down, and what stands on it
        c.save(); poly(c, [(640, 330), (1280, 330), (1220, 700), (700, 700)]); c.clip(); c.set_source_rgb(*Q('9A5E3E')); c.paint(); [line(c, [(xx, 300), (960 + (xx - 960) * .85, 720)], 5, inkk(), .5) for xx in range(640, 1300, 80)]
        if water > .01:
            c.set_source_rgba(*Q('3F8FD8'), .86 * water); c.paint(); glow(c, 960, 380, 420, Q('BFE8FF'), .5 * water)
            for i in range(9): yy = 350 + i * 42; w_ = 60 + 40 * math.sin(i * 2.1); xx = 960 + 190 * math.sin(i * 1.7 + t * .9); c.new_path(); c.move_to(xx - w_, yy); c.curve_to(xx - w_ * .3, yy - 12, xx + w_ * .3, yy + 10, xx + w_, yy); c.set_source_rgba(1, 1, 1, .55 * water); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            for i, (bx, by, r_) in enumerate(((820 + 30 * math.sin(t * .8), 560 + 12 * math.sin(t * 1.2), .3 + .2 * math.sin(t * .6)), (1090 + 24 * math.sin(t * .7 + 2), 430 + 10 * math.sin(t * 1.1), -.5 + .2 * math.sin(t * .5)))):
                c.save(); c.translate(bx, by); c.rotate(r_); (rr(c, -62, -46, 124, 92, 8), fsq(c, 'FFF6E4', 9), line(c, [(0, -44), (0, 44)], 6, inkk()), [line(c, [(sx * 12, yy), (sx * 50, yy)], 4, inkk(), .5) for sx in (-1, 1) for yy in (-24, -4, 16)]) if i == 0 else (rr(c, -30, -46, 60, 92, 10), fsq(c, '3FBF7A', 8), rr(c, -28, -20, 56, 40, 4), fillc(c, Q(PAPER))); c.restore()
        c.restore(); poly(c, [(640, 330), (1280, 330), (1220, 700), (700, 700)]); c.set_source_rgb(*inkk()); c.set_line_width(12); c.stroke()
        # the steps, nearer and nearer
        for i, (y0, h_, w_) in enumerate(((620, 40, 300), (700, 56, 372), (800, 78, 460), (925, 110, 560))): rr(c, 960 - w_, y0, 2 * w_, h_, 12); fsq(c, ('8A5238', 'A9683F', 'BE7E50', 'D29262')[i], 13); line(c, [(960 - w_ + 26, y0 + 12), (960 + w_ - 26, y0 + 12)], 6, Q('F0C090'), .5)
        grad(c, 0, 150, 0, 620, ((0, (.02, .02, .08), .55), (1, (.02, .02, .08), 0))); c.paint(); c.restore(); rr(c, 400, 150, 1120, 790, 26); c.set_source_rgb(*inkk()); c.set_line_width(16); c.stroke()
        if who: who(c)
def gush(c, x, y, s, u, n=16, col='DFF6FF', seed=1, up=1.0, grav=1.6):
    """Water that flies up and falls back: u seconds after the splash."""
    if not 0 <= u < 1.6: return
    R = random.Random(seed)
    for i in range(n): a = R.uniform(-1.25, 1.25); v = R.uniform(.55, 1.25) * up; px = x + math.sin(a) * v * s * u * 1.1; py = y - math.cos(a) * v * s * u * 1.6 + grav * s * u * u; r = s * R.uniform(.030, .085) * (1 - u / 1.7); an = math.atan2(-math.cos(a) * v * 1.6 + 2 * grav * u, math.sin(a) * v * 1.1); oval(c, px, py, r * 1.9, r * .72, an); fillc(c, Q(col, max(.86, AMB[0])), .92 * (1 - u / 1.6))

def backv(c, x, y, r, t=0.0, lit=None, shiver=0.0, tilt=0.0):
    """Him from behind, waist up, in his life vest."""
    x += shiver * r * .022 * math.sin(t * 58); lit = max(.6, AMB[0]) if lit is None else lit; lw = r * .115; jac = nt(TEAL, lit)
    c.new_path(); c.move_to(x - r * 1.62, y + r * 9); c.curve_to(x - r * 1.70, y + r * 2.1, x - r * 1.34, y + r * 1.18, x, y + r * 1.02); c.curve_to(x + r * 1.34, y + r * 1.18, x + r * 1.70, y + r * 2.1, x + r * 1.62, y + r * 9); c.close_path(); fill_stroke(c, jac, lw); [line(c, [(x + k * r * 1.14, y + r * 2.2), (x + k * r * 1.16, y + r * 9)], lw * .8, INK, .8) for k in (-1, 1)]
    c.new_path(); c.move_to(x - r * .46, y + r * 1.08); c.curve_to(x - r * .84, y + r * 1.16, x - r * .92, y + r * 1.5, x - r * .92, y + r * 2.0); c.line_to(x - r * .96, y + r * 9); c.line_to(x + r * .96, y + r * 9); c.line_to(x + r * .92, y + r * 2.0); c.curve_to(x + r * .92, y + r * 1.5, x + r * .84, y + r * 1.16, x + r * .46, y + r * 1.08); c.close_path(); fill_stroke(c, nt('FFD23F', lit), lw)
    for yy in (2.15, 3.4): rr(c, x - r * 1.0, y + r * yy, r * 2.0, r * .22, r * .04); fill_stroke(c, nt('3C4480', lit), r * .07)
    c.new_path(); c.arc(x, y + r * 1.42, r * .20, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(r * .10); c.stroke()
    rr(c, x - r * .62, y + r * .86, r * 1.24, r * .42, r * .2); fill_stroke(c, mix(jac, INK, .22), lw * .9); head(c, x, y, r, face=False, halo=False, tilt=tilt)
def foot(c, a=.62, y0=830, col=(.05, .04, .12)):
    """A soft dark foot under the captions, for pictures with writing in them."""
    grad(c, 0, y0, 0, H, ((0, col, 0), (.55, col, a * .9), (1, col, a))); c.rectangle(0, y0, W, H - y0); c.fill()

# ---------------- the sea from straight above ----------------
def seatop(c, t, tod, z=1.0, cx=960, cy=540, seed=2):
    """Water from the sky: long crests that wander. Paints everything; returns nothing."""
    q = OC[tod]['sea']; c.set_source_rgb(*rgb(q[2])); c.paint(); glow(c, 960, 480, 1200, rgb(q[1]), .75); R = random.Random(seed); cr = rgb(OC[tod]['crest']); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-cx, -cy); hw, hh = 1000 / z, 580 / z
    for i in range(150):
        x, y = cx + R.uniform(-1, 1) * hw * 1.15, cy + R.uniform(-1, 1) * hh * 1.15; L_ = R.uniform(60, 210) / z ** .72; k = .5 + .5 * math.sin(t * R.uniform(.5, 1.3) + i); dx = 14 / z * math.sin(t * .6 + i); c.new_path(); c.move_to(x - L_ / 2 + dx, y); c.curve_to(x - L_ * .2 + dx, y - L_ * .10, x + L_ * .1 + dx, y + L_ * .08, x + L_ / 2 + dx, y - L_ * .02); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*cr, .12 + .34 * k); c.set_line_width(L_ * .035); c.stroke()
    c.restore()
def rafttop(c, x, y, s, t=0.0, rot=0.0, flat=0.0):
    """The raft from above: a ring, a tent with its seams."""
    c.save(); c.translate(x, y); c.rotate(rot + .04 * math.sin(t)); c.scale(s, s); oval(c, .03, .05, .54, .54); c.set_source_rgba(.02, .05, .2, .28); c.fill(); c.arc(0, 0, .5, 0, 2 * math.pi); fsq(c, RUB_D, .02); c.arc(0, 0, .46, 0, 2 * math.pi); fsq(c, RUB, .016); c.arc(0, 0, .375, 0, 2 * math.pi); fsq(c, TENT, .018)
    for i in range(8): a = i * math.pi / 4; line(c, [(0, 0), (.365 * math.cos(a), .365 * math.sin(a))], .010, Q(TENT_D))
    c.arc(-.08, -.10, .15, 0, 2 * math.pi); fillc(c, Q(TENT_L), .5); c.arc(0, 0, .035, 0, 2 * math.pi); fsq(c, 'F3EBD0', .012); c.restore()
def penelopetop(c, x, y, s, t=0.0, rot=0.0, win=0.0):
    """Penelope from above, bow to the right."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .009; P = [(-.47, -.115), ((-.2, -.165), (.18, -.165), (.50, 0)), ((.18, .165), (-.2, .165), (-.47, .115)), ((-.485, .06), (-.485, -.06), (-.47, -.115))]; c.save(); c.translate(.02, .03); curved(c, P); c.set_source_rgba(.02, .05, .15, .3); c.fill(); c.restore(); curved(c, P); fsq(c, HULLC, lw * 1.4); c.save(); c.scale(.90, .84); curved(c, P); fsq(c, 'D9A36E', lw); c.restore(); rr(c, -.165, -.085, .37, .17, .03); fsq(c, HULLC, lw); rr(c, -.145, -.065, .33, .13, .02); fillc(c, Q(MINT)); rr(c, .06, -.045, .10, .09, .01); fsq(c, '2B4A9A', lw * .8); rr(c, -.42, -.075, .23, .15, .03); fsq(c, 'B9784A', lw); line(c, [(-.335, -.045), (-.335, .045)], .018, inkk()); c.arc(.045, 0, .014, 0, 2 * math.pi); fsq(c, WOODC, lw); line(c, [(.045, 0), (-.42, .07)], .020, inkk()); line(c, [(.045, 0), (-.42, .07)], .010, Q(SAILC))
    if win > .02: glow(c, -.10, -.10, .22, rgb('FFD66A'), .7 * win)
    c.restore()

# ---------------- storm ----------------
def billow(c, t, tod, cx, top, w, base, curl=0.0, seed=1, foam=1.0):
    """One very large wave. cx, top: its crest; base: the level it stands on; curl: how far it breaks to the left."""
    q = OC[tod]['sea']; cr = rgb(OC[tod]['crest']); L_ = [(cx - w * 1.25, base + 200), ((cx - w * .75, base - 10), (cx - w * .42, lerp(base, top, .30)), (cx - w * (.16 + .20 * curl), top + 30 + 60 * curl)), ((cx - w * .10, top - 34), (cx + w * .10, top - 26), (cx + w * .22, top + 40)), ((cx + w * .52, lerp(top, base, .45)), (cx + w * .85, base), (cx + w * 1.5, base + 200))]; curved(c, L_)
    g = cairo.LinearGradient(0, top, 0, base + 160); g.add_color_stop_rgb(0, *mix(rgb(q[0]), cr, .30)); g.add_color_stop_rgb(.25, *rgb(q[1])); g.add_color_stop_rgb(1, *rgb(q[2])); c.set_source(g); c.fill_preserve(); c.save(); c.clip(); R = random.Random(seed)
    for i in range(15): v = (i + ((t * .30) % 1)) / 15; x0 = cx - w * lerp(1.2, .1, v ** .8); c.new_path(); c.move_to(x0, base + 220); c.curve_to(x0 + w * .36, base - 40, x0 + w * .60, lerp(base, top, .5), cx - w * .05 + i * 9, top - 10); c.set_source_rgba(*cr, .20 * math.sin(math.pi * v)); c.set_line_width(5 + 7 * v); c.stroke()
    for i in range(9): x = cx + w * R.uniform(.0, 1.0); y = lerp(top, base, R.uniform(.35, 1)); line(c, [(x, y), (x + R.uniform(60, 180), y + R.uniform(20, 70))], 6, cr, .18)
    c.restore(); P = bez(L_[0:1] + L_[1:3], 22)[12:]; 
    for i, (x, y) in enumerate(P): k = i / len(P); r = (16 + 30 * math.sin(math.pi * k)) * (1 + .18 * math.sin(t * 6 + i * 1.7)) * foam; puff(c, x, y + 4, r, mix(cr, (1, 1, 1), .5), .95)
    for i in range(16): v = (t * 1.1 + i / 16) % 1; puff(c, cx - w * (.20 + .25 * curl) - 240 * v + 40 * math.sin(i * 2.7), top + 30 + 260 * v * v + 30 * math.cos(i), 10 * (1 - v) + 3, (1, 1, 1), .8 * (1 - v) * foam)
def breaker(c, x, y, s, u, seed=1, col='EAFBF6'):
    """A wave that bursts against something at x: u seconds after it hits."""
    if not 0 <= u < 1.5: return
    R = random.Random(seed)
    for i in range(34): a = R.uniform(-1.15, .5); v = R.uniform(.5, 1.25); px = x + math.sin(a) * v * s * u * .95; py = y - math.cos(a) * v * s * u * 1.75 + 1.5 * s * u * u; r = s * R.uniform(.03, .10) * (1 - u / 1.55); puff(c, px, py, r, Q(col, .9), .85 * (1 - u / 1.5))
def raftback(c, x, y, s, t=0.0, tilt=0.0, strap=1.0):
    """The raft on its head: floor, three bags of water that hang the wrong way, the gas bottle, a strap to pull."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); lw = .0125; rr(c, -.478, -.045, .956, .125, .0625); fsq(c, RUB, lw); rr(c, -.497, -.160, .994, .125, .0625); fsq(c, RUB_D, lw); c.new_path(); c.move_to(-.44, -.155); c.curve_to(-.3, -.205, .3, -.205, .44, -.155); c.close_path(); fsq(c, '2A3166', lw)
    for i, xx in enumerate((-.27, .02, .28)): w = .03 * math.sin(t * 3 + i); c.new_path(); c.move_to(xx - .08, -.175); c.curve_to(xx - .09, -.24, xx - .02 + w, -.27, xx + .05 + w, -.255); c.curve_to(xx + .10 + w, -.24, xx + .09, -.20, xx + .08, -.175); c.close_path(); fsq(c, '39427E', lw)
    rr(c, .30, -.235, .17, .055, .027); fsq(c, 'C8D4E6', lw); c.restore()

# ---------------- people who come for him ----------------
def officer3(c, x, y, r, t=0.0, talk=0.0, look=(0, 0), mood='smile', blink=0.0, tilt=0.0, mic=False):
    """The Coast Guard, waist up: the voice from the radio."""
    def deco(c):
        for k in (-1, 1): c.new_path(); c.move_to(x + k * r * .10, y + r * 1.3); c.line_to(x + k * r * .60, y + r * 1.02); c.curve_to(x + k * r * 1.05, y + r * 1.2, x + k * r * 1.1, y + r * 1.6, x + k * r * 1.1, y + r * 2.2); c.line_to(x + k * r * 1.16, y + r * 9); c.line_to(x + k * r * .10, y + r * 9); c.close_path(); fsq(c, 'FF7A34', r * .11)
        for yy in (2.3, 3.6): c.rectangle(x - r * 1.2, y + r * yy, r * 2.4, r * .20); fillc(c, Q('F2F4FF'))
    torso(c, x, y, r, '27356F', 1.40, deco=deco, skin='B97A56')
    def capx(c):
        c.new_path(); c.move_to(-1.05, -.34); c.curve_to(-1.12, -1.06, -.62, -1.36, 0, -1.36); c.curve_to(.62, -1.36, 1.12, -1.06, 1.05, -.34); c.curve_to(.55, -.56, -.55, -.56, -1.05, -.34); c.close_path(); fill_stroke(c, rgb('27356F'), .10); c.new_path(); c.move_to(-.70, -.50); c.curve_to(-.40, -.66, .40, -.66, .70, -.50); c.curve_to(.86, -.34, .78, -.20, .62, -.24); c.curve_to(.30, -.36, -.30, -.36, -.62, -.24); c.curve_to(-.78, -.20, -.86, -.34, -.70, -.50); c.close_path(); fill_stroke(c, rgb('1C2650'), .09); text(c, 'COAST', 0, -.90, .27, PAPER); text(c, 'GUARD', 0, -.68, .25, PAPER)
    c.arc(x + r * .98, y + r * .30, r * .36, 0, 2 * math.pi); fill_stroke(c, rgb('3A2430'), r * .10); folk(c, x, y, r, 'B97A56', '3A2430', 'neat', look=look, mood=mood, talk=talk, blink=blink, tilt=tilt, extra=capx)
def rescue3(c, x, y, s, t=0.0, face=-1, light=0.0, who=None, tilt=0.0):
    """Their boat: orange and white, bow to the right with face=1. x, y: water line; s: length."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s); lw = .0095; fs = lambda col, k=1.0: fsq(c, col, lw * k)
    line(c, [(-.12, -.34), (-.12, -.56)], .020, inkk()); line(c, [(-.12, -.34), (-.12, -.555)], .009, Q('E6ECF8')); c.arc(-.12, -.565, .018, 0, 2 * math.pi); fill_stroke(c, mix(Q('8E9AC8'), rgb('8FD0FF'), light), lw * .8, inkk()); (glow(c, -.12, -.565, .26, rgb('8FD0FF'), .7 * light) if light > .02 else None)
    rr(c, -.30, -.345, .42, .22, .03); fs('FFF6E9'); rr(c, -.32, -.375, .46, .045, .02); fs('E6ECF8')
    for xx, ww in ((-.27, .11), (-.135, .11), (.0, .09)): rr(c, xx, -.31, ww, .095, .015); fill_stroke(c, mix(Q('8FC4E8'), rgb('FFE9A0'), light * .7), lw * .8, inkk())
    if who: who(c)
    HP = [(-.50, -.13), ((-.2, -.115), (.2, -.115), (.50, -.185)), ((.47, -.08), (.40, .01), (.30, .04)), ((.1, .055), (-.2, .055), (-.44, .035)), ((-.48, -.02), (-.49, -.08), (-.50, -.13))]; curved(c, HP); fs('E6ECF8', 1.1); c.save(); curved(c, HP); c.clip(); c.rectangle(-.6, -.005, 1.2, .1); fillc(c, Q('5B66A8')); c.restore(); curved(c, HP); c.set_source_rgb(*inkk()); c.set_line_width(lw * 1.1); c.stroke()
    P = bez([(-.50, -.135), ((-.2, -.12), (.2, -.12), (.505, -.19))]); line(c, P, .085, inkk()); line(c, P, .066, Q('FF6A2E')); line(c, [(p[0], p[1] - .014) for p in P], .010, Q('FFB07A'), .8)
    c.save(); c.scale(face, 1); text(c, 'COAST GUARD', -.02 * face, -.040, .062, Q('27356F'), track=.003); c.restore(); c.restore()
def harborman(c, x, y, r, t=0.0, talk=0.0, look=(0, 0), mood='smile'):
    torso(c, x, y, r, '2E6B62', 1.42, skin='E9B08E')
    def hat(c): c.new_path(); c.move_to(-1.02, -.42); c.curve_to(-1.14, -1.1, -.6, -1.30, 0, -1.30); c.curve_to(.6, -1.30, 1.14, -1.1, 1.02, -.42); c.close_path(); fill_stroke(c, rgb('E8445A'), .10); rr(c, -1.10, -.64, 2.2, .30, .12); fill_stroke(c, rgb('FFF6E9'), .10); c.arc(0, -1.36, .16, 0, 2 * math.pi); fill_stroke(c, rgb('FFF6E9'), .09)
    folk(c, x, y, r, 'E9B08E', 'D9DCE8', 'short', beard='big', look=look, mood=mood, talk=talk, extra=hat)
def knot3(c, x, y, s, k=1.0, col=ROPE):
    """The two cut ends, tied together. k: how tight."""
    g = lerp(1.7, 1.0, ease(k)); w = s * .135; o = lerp(.55, 0, ease(k))
    A_ = bez([(-3.9 * s, .10 * s), ((-2.3 * s, .10 * s), (-1.5 * s, -.30 * s * g), (-.35 * s, -.40 * s * g)), ((.70 * s * g, -.48 * s * g), (.98 * s * g, .10 * s), (.52 * s * g, .30 * s * g)), ((.10 * s, .48 * s * g), (-.55 * s, .30 * s), (-1.25 * s, .86 * s))], 22)
    B_ = bez([(3.9 * s, -.10 * s), ((2.3 * s, -.10 * s), (1.5 * s, .30 * s * g), (.35 * s, .40 * s * g)), ((-.70 * s * g, .48 * s * g), (-.98 * s * g, -.10 * s), (-.52 * s * g, -.30 * s * g)), ((-.10 * s, -.48 * s * g), (.55 * s, -.30 * s), (1.25 * s, -.86 * s))], 22)
    c.save(); c.translate(x, y); c.rotate(-.03); c.save(); c.translate(-o * s, 0); rope(c, A_, w, col, cut=True); c.restore(); c.save(); c.translate(o * s, 0); rope(c, B_, w, col, cut=True); c.restore()
    c.restore()
def sunicon(c, x, y, r, k=1.0, t=0.0):
    """A small sun with a dark outline: one night is done."""
    if k < .02: return
    c.save(); c.translate(x, y); c.scale(k, k); [line(c, [(r * 1.38 * math.cos(a), r * 1.38 * math.sin(a)), (r * 1.80 * math.cos(a), r * 1.80 * math.sin(a))], w, q) for w, q in ((r * .52, INK), (r * .24, SUN)) for a in [i * math.pi / 4 + .15 * math.sin(t) for i in range(8)]]; c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, SUN, r * .26); c.arc(-r * .3, -r * .3, r * .28, 0, 2 * math.pi); fillc(c, (1, 1, 1), .6); c.restore()
