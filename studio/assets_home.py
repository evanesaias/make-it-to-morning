"""Set pieces for nights at home in winter: living room, fireplace, front of the house, alarm, fire crew, Christmas props."""
from assets import *

BULB = [rgb(q) for q in ('FF4D5E', 'FFC23D', '4DB8FF', '5CF08A', 'FF7AD0')]
GAS = (.66, .86, .32)
WALL_, WALL_2, WOOD_, WOOD_D, CREAM, BRICK, BRICK_D, RED_ = rgb('5A3A6E'), rgb('4C3064'), rgb('9C5A48'), rgb('6E3B3E'), rgb('F4E2C6'), rgb('A84C52'), rgb('7E3447'), rgb('D8364A')

def box(c, x, y, w, h, r, col, lw=14, ink=INK): rr(c, x, y, w, h, r); fill_stroke(c, col, lw, ink)
def bulbs(c, pts, t, r=11, on=1.0, seed=0, wire=True, chase=2.2, halo=1.0):
    """String of Christmas lights along pts, twinkling."""
    if wire: line(c, pts, r * .42, INK)
    d = [0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): d.append(d[-1] + math.hypot(x1 - x0, y1 - y0))
    n = max(2, int(d[-1] / (r * 5.2))); k = 0
    for i in range(n + 1):
        q = d[-1] * i / n
        while k < len(d) - 2 and d[k + 1] < q: k += 1
        u = (q - d[k]) / max(1e-6, d[k + 1] - d[k]); x, y = lerp(pts[k][0], pts[k + 1][0], u), lerp(pts[k][1], pts[k + 1][1], u) + r * .8
        col = BULB[(i + seed) % 5]; b = on * (.55 + .45 * (math.sin(t * chase * 2 + i * 1.9 + seed) > -.2))
        if b > .05 and halo > 0: glow(c, x, y, r * 4.6 * halo, col, .62 * b)
        c.save(); c.translate(x, y); c.scale(.82, 1.12); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_stroke(c, mix(mix(col, INK, .6), mix(col, (1, 1, 1), .18), b), r * .30)
def swag(x0, x1, y, n, sag, k=9):
    """Points of n equal swags between x0 and x1."""
    P = []
    for i in range(n):
        a, b = lerp(x0, x1, i / n), lerp(x0, x1, (i + 1) / n); P += [(lerp(a, b, j / k), y + sag * 4 * (j / k) * (1 - j / k)) for j in range(k if i < n - 1 else k + 1)]
    return P

def wreath(c, x, y, r, t=0, on=1.0, bow=True, seed=1):
    R = random.Random(seed)
    for w, col in ((r * .62, INK), (r * .46, rgb('2F8F63'))): c.new_path(); c.arc(x, y, r * .74, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    for i in range(22): a = i * 2 * math.pi / 22; q = r * (.74 + .13 * (-1) ** i); line(c, [(x + math.cos(a) * q, y + math.sin(a) * q), (x + math.cos(a + .22) * (q + r * .07), y + math.sin(a + .22) * (q + r * .07))], r * .07, rgb('1C5A4C'))
    for i in range(9): a = i * 2 * math.pi / 9 + .2; q = r * (.74 + R.uniform(-.1, .1)); c.arc(x + math.cos(a) * q, y + math.sin(a) * q, r * .085, 0, 2 * math.pi); fill_stroke(c, (rgb('FF4D5E'), SUN)[i % 2], r * .035)
    if bow: bow_(c, x, y + r * .74, r * .55)
def bow_(c, x, y, s, col=RED_):
    for k in (-1, 1): poly(c, [(x, y), (x + k * s * .34, y + s * .95), (x + k * s * .62, y + s * .72)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(col, INK, .18), s * .10)
    for k in (-1, 1): c.new_path(); c.move_to(x, y); c.curve_to(x + k * s * .3, y - s * .75, x + k * s * 1.05, y - s * .62, x + k * s * .92, y); c.curve_to(x + k * s * 1.05, y + s * .5, x + k * s * .3, y + s * .5, x, y); c.close_path(); fill_stroke(c, col, s * .10)
    c.arc(x, y, s * .20, 0, 2 * math.pi); fill_stroke(c, mix(col, (1, 1, 1), .15), s * .10)
def stocking(c, x, y, s, col=RED_, swing=0.0, flip=1):
    """Hangs from x,y."""
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(flip * s, s); line(c, [(0, 0), (0, .10)], .035, INK); c.new_path(); c.move_to(-.20, .16); c.line_to(.20, .16); c.line_to(.20, .62); c.curve_to(.22, .74, .50, .74, .52, .90); c.curve_to(.52, 1.06, .10, 1.08, -.06, 1.02); c.curve_to(-.22, .96, -.20, .80, -.20, .62); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, .060)
    c.save(); c.new_path(); c.move_to(.30, .74); c.curve_to(.50, .74, .54, .90, .50, .98); c.curve_to(.40, 1.08, .28, 1.04, .30, .74); c.close_path(); fillc(c, (1, 1, 1), .75); c.restore(); rr(c, -.27, .06, .54, .22, .08); fill_stroke(c, PAPER, .055); c.restore()

def bricks(c, x, y, w, h, bh, col, col2, seed=3, a=1.0):
    R = random.Random(seed); c.save(); c.rectangle(x, y, w, h); c.clip(); c.set_source_rgb(*mix(col2, INK, .25)); c.paint(); j = 0; yy = y
    while yy < y + h:
        xx = x - (bh * 1.05 if j % 2 else 0)
        while xx < x + w: rr(c, xx + 3, yy + 3, bh * 2.1 - 6, bh - 6, 6); fillc(c, mix(col, col2, R.random() * .7)); xx += bh * 2.1
        yy += bh; j += 1
    c.restore()

# ---------- the living room: one long wall, the camera walks along it ----------
FY = 1190; DOOR_X, TABLE_X, SOFA_X, FIRE_X, TREE_X, ROOM_W = 400, 1010, 1720, 2700, 3480, 4100
_room = {}
def room_wall():
    if 'r' in _room: return _room['r']
    s, c = surface(ROOM_W, H); g = cairo.LinearGradient(0, 0, 0, FY); g.add_color_stop_rgb(0, *mix(WALL_2, INK, .35)); g.add_color_stop_rgb(1, *WALL_); c.set_source(g); c.paint()
    for i in range(0, ROOM_W, 92): c.rectangle(i, 0, 46, FY); fillc(c, (1, 1, 1), .025)
    for i in range(48):
        for j in range(9):
            x, y = 40 + i * 92, 60 + j * 104 + (i % 2) * 52
            for a in range(3): q = a * math.pi / 3; line(c, [(x - 9 * math.cos(q), y - 9 * math.sin(q)), (x + 9 * math.cos(q), y + 9 * math.sin(q))], 3, (1, 1, 1), .09)
    c.rectangle(0, FY - 190, ROOM_W, 190); fillc(c, mix(CREAM, WALL_, .55)); line(c, [(0, FY - 190), (ROOM_W, FY - 190)], 26, INK); line(c, [(0, FY - 192), (ROOM_W, FY - 192)], 12, mix(CREAM, WALL_, .35))
    for i in range(0, ROOM_W, 150): rr(c, i + 22, FY - 156, 106, 118, 10); c.set_source_rgba(*INK, .22); c.set_line_width(8); c.stroke()
    g = cairo.LinearGradient(0, FY, 0, H); g.add_color_stop_rgb(0, *rgb('7A4650')); g.add_color_stop_rgb(1, *rgb('3A2340')); c.rectangle(0, FY, ROOM_W, H - FY); c.set_source(g); c.fill(); line(c, [(0, FY), (ROOM_W, FY)], 16, INK)
    for j in range(7): y = FY + 40 + j * j * 13 + j * 26; line(c, [(0, y), (ROOM_W, y)], 5, INK, .28)
    R = random.Random(5)
    for i in range(80): x = R.uniform(0, ROOM_W); j = R.randrange(6); y0, y1 = FY + 40 + j * j * 13 + j * 26, FY + 40 + (j + 1) ** 2 * 13 + (j + 1) * 26; line(c, [(x, y0), (x + (x - ROOM_W / 2) * .004, y1)], 4, INK, .24)
    # front door
    x = DOOR_X; box(c, x - 250, FY - 800, 500, 800, 10, CREAM, 16); box(c, x - 205, FY - 756, 410, 756, 8, rgb('B23A48'), 14)
    for a in (0, 1): box(c, x - 160, FY - 330 + a * 165, 320, 130, 10, rgb('9C2F40'), 9)
    c.arc(x + 165, FY - 380, 22, 0, 2 * math.pi); fill_stroke(c, SUN, 9)
    # small table
    x = TABLE_X; box(c, x - 26, FY - 250, 52, 250, 10, WOOD_, 13); box(c, x - 120, FY - 26, 240, 34, 14, WOOD_, 13); box(c, x - 230, FY - 292, 460, 52, 22, mix(WOOD_, (1, 1, 1), .12), 14)
    # couch
    x = SOFA_X; col = rgb('4E6FB4'); dk = rgb('3C5796'); box(c, x - 400, FY - 420, 800, 330, 80, dk, 17)
    for k in (-1, 1): box(c, x + k * 185 - 178, FY - 400, 356, 250, 54, col, 13)
    box(c, x - 380, FY - 200, 760, 130, 40, mix(col, (1, 1, 1), .10), 15); line(c, [(x, FY - 196), (x, FY - 80)], 10, INK); box(c, x - 440, FY - 300, 120, 270, 56, col, 16); box(c, x + 320, FY - 300, 120, 270, 56, col, 16); box(c, x - 330, FY - 78, 660, 52, 10, dk, 13)
    for k in (-1, 1): box(c, x + k * 330 - 20, FY - 34, 40, 46, 8, WOOD_D, 11)
    # picture over the couch: a sunrise
    box(c, x - 180, 430, 360, 230, 12, SUN, 15); c.save(); c.rectangle(x - 152, 458, 304, 174); c.clip(); vgrad(c, [(0, '7A4C94'), (.6, 'FF9660'), (1, 'FFD88A')], 458, 632, ROOM_W, H); c.arc(x, 632, 62, math.pi, 2 * math.pi); fillc(c, 'FFF3CC'); c.restore(); c.rectangle(x - 152, 458, 304, 174); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    # fireplace and chimney breast
    x = FIRE_X; bricks(c, x - 330, -10, 660, FY + 10, 46, BRICK, BRICK_D); c.rectangle(x - 330, -10, 660, FY + 10); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    c.new_path(); c.move_to(x - 232, FY + 4); c.line_to(x - 232, 890); c.curve_to(x - 220, 760, x + 220, 760, x + 232, 890); c.line_to(x + 232, FY + 4); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(52); c.stroke_preserve(); c.set_source_rgb(*rgb('CDB49C')); c.set_line_width(28); c.stroke_preserve(); g = cairo.LinearGradient(0, 780, 0, FY); g.add_color_stop_rgb(0, *rgb('06040C')); g.add_color_stop_rgb(.6, *rgb('1A0C18')); g.add_color_stop_rgb(1, *rgb('43182A')); c.set_source(g); c.fill()
    box(c, x - 450, 668, 900, 66, 14, mix(WOOD_, (1, 1, 1), .22), 16); box(c, x - 410, 730, 820, 30, 8, WOOD_, 12); box(c, x - 420, FY - 14, 840, 52, 12, rgb('B7A6B8'), 15)
    # rug
    oval(c, x - 40, FY + 250, 560, 120); fill_stroke(c, rgb('B23A48'), 15); oval(c, x - 40, FY + 250, 470, 92); fill_stroke(c, rgb('F0D9B8'), 8); oval(c, x - 40, FY + 250, 390, 70); fillc(c, rgb('2F7F68'))
    _room['r'] = s; return s

def embers(c, x, y, t, a=1.0, s=1.0):
    """A fire that has burned down. x,y: middle of the hearth floor."""
    f = .82 + .18 * noise(t * 1.3); glow(c, x, y - 40 * s, 300 * s, EMBER, .75 * a * f)
    for dx, dy, L, r in ((-70, -26, 170, .10), (64, -24, 168, -.12), (-6, -70, 190, .05)):
        c.save(); c.translate(x + dx * s, y + dy * s); c.rotate(r); c.scale(s, s); rr(c, -L / 2, -24, L, 48, 22); fill_stroke(c, rgb('3A1A26'), 10); R = random.Random(int(L))
        for _ in range(9): q = R.uniform(-L * .42, L * .42); oval(c, q, R.uniform(-12, 14), R.uniform(8, 20), 6); fillc(c, mix(EMBER, SUN, R.random()), a * (.55 + .45 * math.sin(t * R.uniform(2, 5) + q)))
        c.restore()
    for i in range(5): v = (t * .45 + i * .21) % 1; c.arc(x + 90 * s * math.sin(i * 2.4 + v * 3), y - 60 * s - 170 * s * v, 5 * s * (1 - v), 0, 2 * math.pi); fillc(c, SUN, a * (1 - v))

def cookies(c, x, y, s, bitten=False, n=3, milk=1.0):
    """Plate of cookies and a glass of milk. x,y: table top."""
    c.save(); c.translate(x, y); c.scale(s, s); oval(c, -40, -8, 150, 26); fill_stroke(c, PAPER, 10)
    for i, (dx, dy) in enumerate(((-92, -34), (4, -34), (-44, -66))[:n]):
        oval(c, dx, dy, 56, 34); fill_stroke(c, rgb('D9954E'), 10); [(oval(c, dx + q, dy + w, 8, 6), fillc(c, rgb('5A2C2A'))) for q, w in ((-26, -4), (6, 10), (22, -8), (-6, -14))]
        if bitten and i == 2: [(c.arc(dx + 44 + (8 if j == 1 else 0), dy - 22 + j * 20, 17, 0, 2 * math.pi), fillc(c, WALL_2)) for j in range(3)]
    poly(c, [(130, -150), (232, -150), (220, -2), (142, -2)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('9FC4E8'), (1, 1, 1), .3), 10)
    if milk > .02: h = 128 * milk; poly(c, [(140 + 8 * (1 - milk) * .5 - 1, -8 - h + 8), (222 + 1 - 4 * (1 - milk), -h), (214, -10), (148, -10)]); fillc(c, PAPER)
    c.restore()

def gas(c, t, a=1.0, src=None, box_=(0, 0, W, H), n=16, seed=4, curl=True, scale=1.0):
    """The invisible gas, drawn so the viewer can see it: soft green banks and a few storybook curls."""
    if a <= .01: return
    x0, y0, x1, y1 = box_; R = random.Random(seed)
    for i in range(n):
        sp = R.uniform(.04, .10); u = (R.random() + t * sp) % 1; v = R.random(); x = lerp(x0 - 160, x1 + 160, u); y = lerp(y0, y1, v) + 34 * math.sin(t * .9 + i * 1.7); r = R.uniform(170, 330) * scale; e = math.sin(math.pi * u); glow(c, x, y, r, GAS, .34 * a * e)
    if curl:
        for i in range(5):
            u = ((t * .11 + i / 5) % 1); x = lerp(x0 - 60, x1 + 60, u); y = lerp(y0 + 80, y1 - 60, (i * .37 + .15) % 1) + 26 * math.sin(t * 1.1 + i * 2); q = (58 + 22 * (i % 3)) * scale; e = math.sin(math.pi * u) * a
            c.new_path()
            for j in range(30): th = j * .30; rr_ = q * (1 - j / 34); c.line_to(x + rr_ * math.cos(th + i) * 1.2, y + rr_ * math.sin(th + i) * .8)
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*mix(GAS, (1, 1, 1), .30), .60 * e); c.set_line_width(13 * scale); c.stroke()

# ---------- alarm, tag, torn paper ----------
def co_alarm(c, x, y, r, t=0, on=1.0, tilt=0.0, big=True, text_=True):
    """Round white carbon monoxide alarm. on: how brightly the red light burns now."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    if on > .02: glow(c, 0, 0, r * 2.5, rgb('FF3B3B'), .55 * on)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, rgb('F4F3FA'), r * .075); c.arc(0, 0, r * .80, 0, 2 * math.pi); c.set_source_rgb(*rgb('C9CCE2')); c.set_line_width(r * .045); c.stroke()
    for i in range(20):
        a = i * 2 * math.pi / 20
        if -.42 < math.cos(a) * math.copysign(1, 1) and abs(math.sin(a)) > .30 or abs(math.cos(a)) > .5: line(c, [(math.cos(a) * r * .86, math.sin(a) * r * .86), (math.cos(a) * r * .94, math.sin(a) * r * .94)], r * .035, rgb('8D92B8'))
    rr(c, -r * .52, -r * .40, r * 1.04, r * .52, r * .10); fill_stroke(c, mix(rgb('2A3150'), rgb('FF5A4A'), .75 * on), r * .055); text(c, 'CO', 0, r * .02, r * .46, mix(rgb('8890B8'), PAPER, max(.35, on)))
    c.arc(-r * .28, r * .40, r * .115, 0, 2 * math.pi); fill_stroke(c, mix(rgb('7E2338'), rgb('FF3B3B'), on), r * .045); rr(c, -r * .02, r * .30, r * .42, r * .20, r * .10); fill_stroke(c, rgb('DADDF0'), r * .045); text(c, 'TEST', r * .19, r * .445, r * .13, INK)
    if on > .02: glow(c, -r * .28, r * .40, r * .55, rgb('FF5A4A'), .9 * on)
    if text_: text(c, 'CARBON MONOXIDE', 0, -r * .52, r * .155, INK); text(c, 'ALARM', 0, r * .74, r * .15, INK)
    c.restore()
def beeps(c, x, y, r, t, on, col=rgb('FF5A4A'), n=3, span=1.0):
    """Sound arcs to the left and right of something that beeps."""
    for k in (-1, 1):
        for i in range(n):
            q = r * (1.24 + .26 * i) * span; c.new_path(); m = 0 if k > 0 else math.pi; c.arc(x, y, q, m - .42, m + .42); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(r * .085); c.set_source_rgba(*col, on * (1 - .22 * i)); c.stroke()
def beep4(t, per=1.55, p=.17, duty=.6, t0=0.0):
    """The real pattern of these alarms: four quick beeps, then a pause. Returns 0..1."""
    u = (t - t0) % per; i = int(u / p); return 1.0 if i < 4 and (u - i * p) < p * duty else 0.0
KRAFT = rgb('E6C08A')
def tag(c, x, y, s, rot=0.0, flip=1.0, front=None, back=None, string=True):
    """Gift tag hanging from its hole at x,y. flip: 1 front, -1 back, in between it is turning."""
    c.save(); c.translate(x, y); c.rotate(rot); f = flip if abs(flip) > .04 else .04
    if string:
        for w, col in ((s * .040, INK), (s * .022, PAPER)): c.new_path(); c.move_to(0, s * .09); c.curve_to(-s * .16, -s * .12, s * .10, -s * .22, -s * .04, -s * .46); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.scale(abs(f), 1); w, h = s * .62, s * 1.18; c.new_path(); c.move_to(-w * .24, 0); c.line_to(w * .24, 0); c.line_to(w * .5, h * .17); c.line_to(w * .5, h); c.line_to(-w * .5, h); c.line_to(-w * .5, h * .17); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, KRAFT if f > 0 else mix(KRAFT, (1, 1, 1), .25), s * .040)
    rr(c, -w * .43, h * .20, w * .86, h * .755, s * .02); c.set_source_rgba(*rgb('A8743C'), .55); c.set_line_width(s * .012); c.set_dash([s * .035, s * .028]); c.stroke(); c.set_dash([]); c.arc(0, h * .095, s * .050, 0, 2 * math.pi); fill_stroke(c, rgb('3A2A44'), s * .028)
    side = front if f > 0 else back
    if side: side(c, s, w, h)
    c.restore()
def shard(c, x, y, s, rot, col, col2, seed=0):
    R = random.Random(seed); c.save(); c.translate(x, y); c.rotate(rot); P = [(math.cos(a * math.pi / 3 + R.uniform(-.3, .3)) * s * R.uniform(.55, 1.1), math.sin(a * math.pi / 3 + R.uniform(-.3, .3)) * s * R.uniform(.55, 1.1)) for a in range(6)]; poly(c, P); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, max(5, s * .09)); c.save(); poly(c, P); c.clip()
    for i in range(-3, 4): line(c, [(i * s * .42 - s, -s * 1.2), (i * s * .42 + s * .4, s * 1.2)], s * .11, col2)
    c.restore(); c.restore()

# ---------- outside ----------
def house(c, x, y, s, t=0, on=1.0, win=1.0, squash=0.0, chimney=True, tree=True, door=0.0, dark=.30, snowload=1.0, col=rgb('B8434C'), wire=True, hat=None):
    """The house from the front, all lit up. x,y: ground under the door; s: width of the roof. squash: how hard something just landed on it. hat(c): drawn on the chimney."""
    k = s / 1000; q = lambda v: mix(v, rgb('141A46'), dark); c.save(); c.translate(x, y); c.scale(k * (1 + .035 * squash), k * (1 - .045 * squash)); lw = 15
    if chimney:
        bricks(c, 196, -985, 150, 420, 34, q(BRICK), q(BRICK_D), 8); c.rectangle(196, -985, 150, 420); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); box(c, 176, -1020, 190, 52, 10, q(rgb('C9A79A')), lw)
        if snowload > .05: c.new_path(); c.move_to(172, -1014); c.curve_to(180, -1064, 240, -1074, 272, -1062); c.curve_to(320, -1074, 372, -1056, 370, -1014); c.close_path(); fill_stroke(c, rgb('EEF2FF'), 11)
        if hat: hat(c)
    c.new_path(); c.move_to(-360, 0); c.line_to(-360, -450); c.line_to(0, -800); c.line_to(360, -450); c.line_to(360, 0); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q(col), lw)
    c.save(); c.rectangle(-352, -450, 704, 444); c.clip(); [line(c, [(-360, -420 + i * 46), (360, -420 + i * 46)], 5, INK, .20) for i in range(10)]; c.restore()
    W_ = mix(q(rgb('3A3F70')), rgb('FFD27A'), win)
    c.arc(0, -560, 62, 0, 2 * math.pi); fill_stroke(c, W_, lw); line(c, [(-60, -560), (60, -560)], 9, INK); line(c, [(0, -620), (0, -500)], 9, INK)
    for sx in (-1, 1):
        a = sx * 226
        if win > .02: glow(c, a, -300, 260, SUN, .40 * win)
        box(c, a - 88, -390, 176, 190, 10, q(CREAM), lw); c.rectangle(a - 68, -370, 136, 150); fillc(c, W_)
        if sx > 0 and tree: c.save(); c.rectangle(a - 68, -370, 136, 150); c.clip(); xtree(c, a, -212, 150, on, t); c.restore()
        line(c, [(a, -370), (a, -220)], 9, INK); line(c, [(a - 68, -295), (a + 68, -295)], 9, INK); c.rectangle(a - 68, -370, 136, 150); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.new_path(); c.move_to(a - 104, -196); c.curve_to(a - 96, -232, a + 96, -232, a + 104, -196); c.close_path(); fill_stroke(c, rgb('EEF2FF'), 10)
    # door
    if win > .02: glow(c, 0, -150, 300, SUN, .45 * max(win * .7, door))
    box(c, -98, -262, 196, 262, 8, q(CREAM), lw)
    if door > .05: c.rectangle(-74, -238, 148, 238); fillc(c, 'FFE0A0'); poly(c, [(-74, -238), (-74 - 62 * door, -258), (-74 - 62 * door, 14), (-74, 0)]); fill_stroke(c, q(rgb('2F7F68')), lw * .8)
    else: c.rectangle(-74, -238, 148, 238); fill_stroke(c, q(rgb('2F7F68')), 10); wreath(c, 0, -148, 50, t, on); c.arc(54, -108, 8, 0, 2 * math.pi); fill_stroke(c, SUN, 5)
    # roof edge and snow
    for w, cc in ((66, INK), (38, q(CREAM))): line(c, [(-430, -404), (0, -822), (430, -404)], w, cc)
    if snowload > .02:
        h = 74 * snowload; c.new_path(); c.move_to(-452, -392); c.line_to(0, -832); c.line_to(452, -392); c.curve_to(470, -430 - h * .2, 452, -450 - h * .4, 430, -462 - h * .3); c.line_to(60, -838 - h); c.curve_to(30, -872 - h, -30, -872 - h, -60, -838 - h); c.line_to(-430, -462 - h * .3); c.curve_to(-452, -450 - h * .4, -470, -430 - h * .2, -452, -392); c.close_path(); g = cairo.LinearGradient(0, -900, 0, -390); g.add_color_stop_rgb(0, *rgb('F6F8FF')); g.add_color_stop_rgb(1, *rgb('B9C6F0')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    if wire: bulbs(c, [(-436, -372), (-218, -584), (0, -792), (218, -584), (436, -372)], t, 13, on); bulbs(c, swag(-352, 352, -436, 5, 26), t, 10, on, 2)
    # step
    box(c, -150, -20, 300, 40, 14, rgb('E3E9FF'), 11); c.restore()

def yard(tod='night', w=1300, h=H, hz=1120, seed=9, tall=1.0):
    """Snowy street at night: sky, far pines, ground. Cached."""
    key = ('yard', tod, hz, seed)
    if key in _room: return _room[key]
    P = dict(night=(['070A26', '141C58', '3B4AA2'], ['A9B8F0', '4A58A8'], '1D2766'), dawn=(['2C2C74', 'B4508F', 'FF9660', 'FFD88A'], ['FFE3D2', 'C79ACB'], '7A4C94'))[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P[0]); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P[0])], 0, hz, w, h)
    if tod == 'night': [(c.arc(R.uniform(0, w), R.uniform(0, hz - 260), R.uniform(1.2, 3), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.3, .9))) for _ in range(120)]
    for i in range(26): pine(c, i * w / 25 + R.uniform(-20, 20), hz + 16, R.uniform(150, 330) * tall, mix(rgb(P[2]), rgb(P[0][-1]), R.uniform(.05, .35)), i)
    g = cairo.LinearGradient(0, hz - 20, 0, h); g.add_color_stop_rgb(0, *rgb(P[1][0])); g.add_color_stop_rgb(1, *rgb(P[1][1])); c.new_path(); c.move_to(-10, h + 10); [c.line_to(x, hz + 10 * math.sin(x / 150) - 8) for x in range(-10, w + 31, 20)]; c.line_to(w + 20, h + 10); c.close_path(); c.set_source(g); c.fill()
    for i in range(8):
        y = hz + 50 + i * i * 12
        for _ in range(3): x = R.uniform(-100, w); L_ = R.uniform(120, 320) * (1 + i * .2); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 14, x + L_ * .7, y - 10, x + L_, y + 5); c.set_source_rgba(1, 1, 1, .16); c.set_line_width(6 + i * 2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    _room[key] = s; return s

def candycane(c, x, y, s, flip=1):
    c.save(); c.translate(x, y); c.scale(flip * s, s)
    def path(): c.new_path(); c.move_to(0, 0); c.line_to(0, -.72); c.curve_to(0, -1.08, .42, -1.08, .42, -.72)
    c.set_line_cap(cairo.LINE_CAP_ROUND); path(); c.set_source_rgb(*INK); c.set_line_width(.24); c.stroke(); path(); c.set_source_rgb(*PAPER); c.set_line_width(.155); c.stroke(); path(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*RED_); c.set_line_width(.155); c.set_dash([.11, .13]); c.stroke(); c.set_dash([]); c.restore()
def snowman(c, x, y, s, t=0, look=0.0, scarf=RED_, hat=True, mood=0):
    """x,y: ground; s: height."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .024; S_ = rgb('F1F5FF'); D = rgb('C3CEF4')
    for cy, r in ((-.20, .235), (-.50, .175), (-.755, .135)): c.arc(0, cy, r, 0, 2 * math.pi); fill_stroke(c, S_, lw); c.save(); c.arc(0, cy, r - lw / 2, 0, 2 * math.pi); c.clip(); c.arc(-r * .24, cy - r * .2, r * 1.04, 0, 2 * math.pi); c.rectangle(1, -2, -2, 3); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, D); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    for k in (-1, 1): line(c, [(k * .15, -.54), (k * .34, -.66), (k * .43, -.63 - .02 * math.sin(t * 2))], .026, rgb('5A3A3E')); line(c, [(k * .34, -.66), (k * .39, -.75)], .020, rgb('5A3A3E'))
    [(c.arc(0, -.56 + .09 * i, .017, 0, 2 * math.pi), fillc(c, INK)) for i in range(3)]; ex = look * .035
    for k in (-1, 1): c.arc(k * .046 + ex, -.785, .017, 0, 2 * math.pi); fillc(c, INK)
    poly(c, [(ex, -.765), (ex + .13 * (1 if look >= 0 else -1), -.738), (ex, -.725)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, EMBER, .014)
    if mood == 0: [(c.arc(ex + .055 * math.cos(a), -.715 + .045 * math.sin(a), .008, 0, 2 * math.pi), fillc(c, INK)) for a in (.35, .85, 1.35, 1.85, 2.35, 2.8)]
    else: c.arc(ex, -.685, .022, 0, 2 * math.pi); fillc(c, INK)
    if scarf: rr(c, -.135, -.655, .27, .062, .03); fill_stroke(c, scarf, lw); rr(c, .045, -.62, .062, .19, .02); fill_stroke(c, mix(scarf, INK, .14), lw)
    if hat: rr(c, -.155, -.885, .31, .034, .015); fill_stroke(c, rgb('2B2F5C'), lw); rr(c, -.095, -1.03, .19, .155, .02); fill_stroke(c, rgb('2B2F5C'), lw); c.rectangle(-.092, -.925, .184, .036); fillc(c, RED_)
    c.restore()

# ---------- fire crew ----------
COAT, STRIPE, HELM, SKIN = rgb('3A3550'), rgb('E9F25A'), rgb('F6C23A'), rgb('A9694A')
def helmet(c, r, lw, col=HELM, label='CAPT', sprig=True):
    c.new_path(); c.move_to(-r * 1.02, -r * .30); c.curve_to(-r * 1.02, -r * 1.10, -r * .5, -r * 1.42, 0, -r * 1.42); c.curve_to(r * .5, -r * 1.42, r * 1.02, -r * 1.10, r * 1.02, -r * .30); c.close_path(); fill_stroke(c, col, lw)
    for k in (-.5, 0, .5): c.new_path(); c.move_to(k * r * .5, -r * 1.36); c.curve_to(k * r * 1.1, -r * 1.05, k * r * 1.3, -r * .7, k * r * 1.35, -r * .40); c.set_source_rgb(*mix(col, INK, .30)); c.set_line_width(lw * .55); c.stroke()
    c.new_path(); c.move_to(-r * 1.36, -r * .26); c.curve_to(-r * .7, -r * .56, r * .7, -r * .56, r * 1.36, -r * .26); c.curve_to(r * .8, -r * .10, -r * .8, -r * .10, -r * 1.36, -r * .26); c.close_path(); fill_stroke(c, mix(col, INK, .12), lw)
    c.new_path(); c.move_to(-r * .30, -r * 1.14); c.line_to(r * .30, -r * 1.14); c.line_to(r * .30, -r * .72); c.curve_to(r * .28, -r * .52, r * .1, -r * .46, 0, -r * .42); c.curve_to(-r * .1, -r * .46, -r * .28, -r * .52, -r * .30, -r * .72); c.close_path(); fill_stroke(c, rgb('C9313F'), lw * .75); text(c, label, 0, -r * .74, r * .20 if len(label) > 2 else r * .3, PAPER)
    if sprig: [(c.save(), c.translate(r * .74, -r * .74), c.rotate(a), oval(c, r * .17, 0, r * .19, r * .085), fill_stroke(c, rgb('2F8F63'), lw * .5), c.restore()) for a in (-.7, .25, 1.2)]; [(c.arc(r * .74 + dx * r, -r * .74 + dy * r, r * .065, 0, 2 * math.pi), fill_stroke(c, RED_, lw * .4)) for dx, dy in ((-.05, .03), (.05, -.05), (.05, .07))]
def captain(c, x, y, r, t=0, talk=0.0, blink=0.0, look=(0, 0), mood='calm', arm=None, arml=None, tilt=0.0):
    """Fire captain, waist up. arm / arml: hand offsets from the head centre, in r."""
    lw = r * .115; a = ((x - r * .98, y + r * 1.85), (x + r * .98, y + r * 1.85))
    c.new_path(); c.move_to(x - r * 1.36, y + r * 9); c.curve_to(x - r * 1.42, y + r * 1.9, x - r * 1.12, y + r * 1.2, x, y + r * 1.04); c.curve_to(x + r * 1.12, y + r * 1.2, x + r * 1.42, y + r * 1.9, x + r * 1.36, y + r * 9); c.close_path(); fill_stroke(c, COAT, lw)
    c.save(); c.new_path(); c.move_to(x - r * 1.36, y + r * 9); c.curve_to(x - r * 1.42, y + r * 1.9, x - r * 1.12, y + r * 1.2, x, y + r * 1.04); c.curve_to(x + r * 1.12, y + r * 1.2, x + r * 1.42, y + r * 1.9, x + r * 1.36, y + r * 9); c.close_path(); c.clip()
    for yy in (2.62, 4.2): c.rectangle(x - r * 2, y + r * yy, r * 4, r * .42); fillc(c, STRIPE); c.rectangle(x - r * 2, y + r * (yy + .14), r * 4, r * .14); fillc(c, rgb('E8ECF5'))
    c.restore(); line(c, [(x, y + r * 1.3), (x, y + r * 9)], lw * .7, INK); [box(c, x - r * .14, y + r * (1.85 + 1.15 * i), r * .28, r * .16, r * .05, rgb('C9D0EE'), lw * .5) for i in range(4)]
    rr(c, x - r * .66, y + r * .86, r * 1.32, r * .44, r * .2); fill_stroke(c, mix(COAT, INK, .3), lw * .9)
    c.save(); c.translate(x, y); c.rotate(tilt); HAIR = rgb('3A2030')
    for k in (-1, 1): oval(c, k * r * .92, r * .18, r * .20, r * .46); fill_stroke(c, HAIR, lw)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, SKIN, lw); lx, ly = look[0] * r * .13, look[1] * r * .10
    for k in (-1, 1): oval(c, k * r * .56 + lx * .6, r * .42, r * .15, r * .10); fillc(c, rgb('D9705A'), .55)
    for k in (-1, 1):
        px, py = k * r * .36 + lx, r * .10 + ly; c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if blink > .6: line(c, [(px - r * .12, py), (px + r * .12, py)], lw * .8, INK)
        else: oval(c, px, py, r * .115, r * .165); fillc(c, INK); oval(c, px + r * .035, py - r * .07, r * .04, r * .045); fillc(c, (1, 1, 1))
        br = .10 * (1 if mood == 'ask' and k > 0 else 0); c.new_path(); c.move_to(px - r * .17, py - r * (.26 + br) + (r * .05 if k < 0 else 0)); c.curve_to(px - r * .06, py - r * (.36 + br), px + r * .06, py - r * (.36 + br), px + r * .17, py - r * (.26 + br) + (r * .05 if k > 0 else 0)); c.set_source_rgb(*HAIR); c.set_line_width(lw * .72); c.stroke(); line(c, [(px + k * r * .11, py - r * .05), (px + k * r * .20, py - r * .08)], lw * .42, INK)
    line(c, [(lx * 1.3 - r * .03, r * .30 + ly), (lx * 1.3 + r * .06, r * .33 + ly)], lw * .5, mix(SKIN, INK, .5)); my = r * .60 + ly; c.set_source_rgb(*INK); c.set_line_width(lw * .75)
    if talk > .08: oval(c, lx, my, r * .17, r * (.05 + .13 * min(1, talk))); fill_stroke(c, rgb('8A2F3E'), lw * .5)
    elif mood == 'ask': c.new_path(); c.move_to(lx - r * .16, my + r * .03); c.curve_to(lx, my + r * .02, lx + r * .1, my - r * .02, lx + r * .18, my - r * .07); c.stroke()
    else: c.new_path(); c.arc(lx, my - r * .12, r * .20, math.pi * .2, math.pi * .8); c.stroke()
    helmet(c, r, lw); c.restore()
    for i, h in ((1, arm), (0, arml)):
        if h: sleeve(c, a[i], (x + h[0] * r, y + h[1] * r), r, -1 if i else 1, COAT, rgb('C98A3C'))
def crew(c, x, y, s, feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, label='', look=(0, 0), mood='calm'):
    """Small whole firefighter. x,y: ground; s: height."""
    r = s * .150; w = s * .050; hip = (x - lean * s * .10, y - s * (.36 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .27, hip[1] - math.cos(lean) * s * .27); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r * 1.05); feet = feet or ((-.09, 0), (.09, 0)); hands = hands or ((-.17, .22), (.17, .22))
    def arm(h): h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .15, s * .15, facing); limb(c, [a, e, h], w * 1.95); limb(c, [a, e, h], w * 1.15, COAT); limb(c, [lerp_pt(e, h, .55), lerp_pt(e, h, .72)], w * 1.15, STRIPE); c.arc(*h, w * .84, 0, 2 * math.pi); fill_stroke(c, rgb('C98A3C'), w * .42)
    arm(hands[0])
    for fx, fy in feet: f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .185, s * .185, -facing); limb(c, [hip, k, f], w * 1.9); limb(c, [hip, k, f], w * 1.15, COAT); limb(c, [lerp_pt(k, f, .45), lerp_pt(k, f, .62)], w * 1.15, STRIPE); c.save(); c.translate(f[0] + facing * s * .018, f[1]); rr(c, -s * .055, -s * .036, s * .12, s * .062, s * .024); fill_stroke(c, rgb('2A2540'), w * .42); c.restore()
    limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .215); limb(c, [(hip[0], hip[1] - s * .01), (sh[0], sh[1] + s * .055)], s * .168, COAT); m = lerp_pt(hip, sh, .42); limb(c, [(m[0] - s * .062, m[1]), (m[0] + s * .062, m[1])], s * .045, STRIPE)
    c.save(); c.translate(*hd); c.rotate(lean * .4); lw = r * .13; c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, SKIN, lw)
    for k in (-1, 1): oval(c, k * r * .34 + look[0] * r * .13, r * .10 + look[1] * r * .1, r * .11, r * .15); fillc(c, INK)
    c.new_path(); lx = look[0] * r * .13
    if mood == 'strain': line(c, [(lx - r * .2, r * .55), (lx - r * .07, r * .50), (lx + r * .07, r * .57), (lx + r * .2, r * .50)], lw * .75, INK)
    else: c.arc(lx, r * .42, r * .20, math.pi * .2, math.pi * .8); c.set_source_rgb(*INK); c.set_line_width(lw * .75); c.stroke()
    helmet(c, r, lw, HELM, label, False); c.restore(); arm(hands[1]); return dict(head=hd, shoulder=sh)
def lerp_pt(a, b, u): return lerp(a[0], b[0], u), lerp(a[1], b[1], u)

def engine_front(c, x, y, s, t, light=1.0):
    """Fire engine head on, with a wreath on the grille. s: width."""
    k = s / 1000; c.save(); c.translate(x, y); c.scale(k, k); lw = 17; b = math.sin(t * 15) > 0
    for i, sx in enumerate((-1, 1)): glow(c, sx * 210, -985, 460, rgb('FF3B3B') if (b if i else not b) else rgb('FFE9D0'), (.85 if (b if i else not b) else .35) * light)
    for sx in (-1, 1): rr(c, sx * 350 - 85, -170, 170, 170, 40); fill_stroke(c, rgb('23264A'), lw)
    rr(c, -440, -900, 880, 800, 70); fill_stroke(c, rgb('D8323F'), lw); rr(c, -385, -840, 770, 330, 46); fill_stroke(c, rgb('22306E'), lw); line(c, [(0, -835), (0, -515)], 16, INK)
    for sx in (-1, 1): c.new_path(); c.move_to(sx * 190 - 90, -530); c.line_to(sx * 190 + 10, -820); c.line_to(sx * 190 + 70, -820); c.line_to(sx * 190 - 30, -530); c.close_path(); fillc(c, (1, 1, 1), .16)
    rr(c, -360, -985, 720, 86, 34); fill_stroke(c, rgb('C9D0EE'), lw)
    for i, sx in enumerate((-1, 1)): on = (b if i else not b); rr(c, sx * 210 - 130, -968, 260, 52, 22); fill_stroke(c, mix(rgb('7E2338'), rgb('FF5A4A'), .95 if on else .15), 10)
    rr(c, -440, -480, 880, 60, 10); fill_stroke(c, PAPER, 12); text(c, 'FIRE', 0, -432, 56, rgb('C9313F'))
    rr(c, -210, -400, 420, 230, 30); fill_stroke(c, rgb('C9D0EE'), lw); [line(c, [(-180, -360 + i * 38), (180, -360 + i * 38)], 12, INK, .55) for i in range(5)]; wreath(c, 0, -290, 118, t)
    for sx in (-1, 1): c.arc(sx * 322, -290, 72, 0, 2 * math.pi); fill_stroke(c, rgb('FFF7D0'), lw); c.arc(sx * 322, -290, 40, 0, 2 * math.pi); c.set_source_rgb(*rgb('E3C978')); c.set_line_width(9); c.stroke()
    rr(c, -480, -150, 960, 100, 26); fill_stroke(c, rgb('C9D0EE'), lw); c.save(); rr(c, -472, -142, 944, 84, 20); c.clip(); [(poly(c, [(i * 92, -140), (i * 92 + 46, -140), (i * 92 + 16, -56), (i * 92 - 30, -56)]), fillc(c, rgb('D8323F'))) for i in range(-6, 7)]; c.restore()
    bulbs(c, swag(-430, 430, -905, 4, 34), t, 14, 1.0)
    for sx in (-1, 1): glow(c, sx * 322, -290, 560, rgb('FFF1B0'), .85 * light); glow(c, sx * 322, -290, 170, (1, 1, 1), .9 * light)
    c.restore()

def big_boot(c, x, y, s, rot=0.0, soot=1.0, lit=1.0):
    """One giant black boot with a fur cuff, toe to the right. x,y: heel on the ground; s: height."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .034; B = mix(rgb('2A2A3C'), rgb('4A4A62'), .35 * lit)
    c.new_path(); c.move_to(-.17, -.74); c.line_to(.19, -.74); c.curve_to(.18, -.52, .17, -.36, .24, -.29); c.curve_to(.36, -.23, .56, -.24, .63, -.12); c.curve_to(.67, -.02, .62, 0, .56, 0); c.line_to(-.16, 0); c.curve_to(-.24, -.02, -.22, -.18, -.19, -.30); c.curve_to(-.17, -.45, -.18, -.60, -.17, -.74); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, B, lw)
    c.new_path(); c.move_to(.24, -.215); c.curve_to(.36, -.19, .48, -.19, .55, -.12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, .42 * lit); c.set_line_width(.034); c.stroke(); c.new_path(); c.move_to(-.10, -.64); c.curve_to(-.11, -.52, -.10, -.44, -.12, -.34); c.set_source_rgba(1, 1, 1, .24 * lit); c.set_line_width(.030); c.stroke()
    rr(c, -.215, -.055, .87, .085, .03); fill_stroke(c, rgb('1B1A28'), lw * .9)
    c.save(); c.new_path(); c.move_to(-.20, -.42); c.line_to(.20, -.36); c.line_to(.21, -.27); c.line_to(-.205, -.32); c.close_path(); fill_stroke(c, rgb('6B3A2E'), lw * .8); rr(c, -.035, -.425, .15, .135, .02); fill_stroke(c, SUN, lw * .85); rr(c, .005, -.390, .07, .065, .01); fill_stroke(c, rgb('6B3A2E'), lw * .55); c.restore()
    R = random.Random(2); c.new_path(); n = 9
    P = [(-.27 + .56 * i / n, -.90 + (.022 if i % 2 else -.012)) for i in range(n + 1)] + [(.315, -.80)] + [(.29 - .56 * i / n, -.70 + (.022 if i % 2 else -.010)) for i in range(n + 1)] + [(-.305, -.80)]
    c.move_to(*P[0])
    for i in range(1, len(P) + 1): a, b = P[i - 1], P[i % len(P)]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); dx, dy = b[0] - a[0], b[1] - a[1]; c.curve_to(a[0] + dx * .2 + dy * .5, a[1] + dy * .2 - dx * .5, b[0] - dx * .2 + dy * .5, b[1] - dy * .2 - dx * .5, *b)
    c.close_path(); fill_stroke(c, mix(rgb('FFFFFF'), rgb('B9B4C6'), .25 * soot), lw)
    if soot > .02: [(oval(c, R.uniform(-.24, .26), R.uniform(-.88, -.72), R.uniform(.008, .024), R.uniform(.006, .016)), fillc(c, rgb('3A3444'), .50 * soot)) for _ in range(12)]
    c.restore()
