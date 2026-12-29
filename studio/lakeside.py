"""Lakeside (Long 9), the whole town as one small world: 212 roofs, eight brick buildings in a row, a church, a toad, a porch in the corn, and a valley that fills up like a bathtub.
Everything stands at one place in feet (x east, y north, z up), so any camera sees the same town: `Cam3(eye, to, fov)`, then `town9(c, cam, level, tod, t)`. level is how high the water stands (feet); every roof lower than that is gone, and `roofs9(level)` counts the rest:
212 below 13, 61 at 21 (night two), 9 at 31 (night three), 8 without the church. The brick roofs are 36 feet high, the porch 40, the water stops at 37.
From straight above the brick roofs are a hopscotch: one, one, two, one, two, one, and the porch is home. Use after `import widescreen`."""
from polekit import *
import numpy as np

OC.update({
 'day9':   dict(sky=('3E9BE0', '86C8F0', 'CDEBF2', 'FFF3D6'), sea=('CDEBE4', '6CC3CC', '2E8FB0', '17608C'), crest='FFFFFF', k=1.0, tint='2A5A80', st=0, floor='A9C766', corn='D9B94A', corn2='B7A03A', hill=('8FB85E', '5F8F56', '4C7A5E'), road='6E6A78'),
 'gold9':  dict(sky=('4B4FA8', 'B8659E', 'FF9A62', 'FFE092'), sea=('FFD29A', 'E98C7C', 'A0608E', '4C3A78'), crest='FFF0C4', k=.97, tint='5A2E5E', st=0, floor='C9A650', corn='F2B544', corn2='C98434', hill=('B98A56', '8A5E66', '6A4A6E'), road='7A5E6A'),
 'rain9':  dict(sky=('050B1C', '0C1D38', '1C3A56', '35607A'), sea=('2F5870', '163650', '0B2036', '050F1E'), crest='BFE6F0', k=.58, tint='081A30', st=0, floor='1C3A3C', corn='4A5238', corn2='343E30', hill=('17323E', '102636', '0A1A2A'), road='1E2C40'),
 'wet9':   dict(sky=('0A0C26', '191A48', '35346E', '5E5C94'), sea=('4E4E86', '282A5C', '14173C', '080A20'), crest='D6D2FF', k=.60, tint='12123A', st=0, floor='2A2C50', corn='4A4660', corn2='38365A', hill=('262A58', '1A1D46', '101232'), road='262848'),
 'star9':  dict(sky=('03061E', '08144A', '173A86', '3E74BC'), sea=('2E5CA0', '123274', '081C4C', '040E2A'), crest='CDE4FF', k=.66, tint='0A1848', st=1, floor='1A3466', corn='3A4E70', corn2='2C3E62', hill=('16306A', '0E2252', '08163A'), road='1A2A58'),
 'black9': dict(sky=('0C0820', '1C1236', '34204E', '5A3A62'), sea=('4C3458', '2A1C40', '170F2A', '0B0716'), crest='FFC68A', k=.54, tint='1A1030', st=0, floor='1E1426', corn='3A2A34', corn2='2C2030', hill=('33224A', '241738', '170E26'), road='2A1C38'),
 'pre9':   dict(sky=('1A1C54', '54408C', 'C46C92', 'FFB07C'), sea=('F0A48C', '9A6294', '4C3E7C', '221E50'), crest='FFDDB8', k=.84, tint='2A2058', st=.2, floor='6A5A7E', corn='A07A6A', corn2='7E5E66', hill=('5A4C80', '43376C', '2C2656'), road='4A3E68'),
 'sun9':   dict(sky=('5C9AE0', 'B9BEE0', 'FFC890', 'FFF0B0'), sea=('FFEDB2', 'FFB98A', 'C98AA6', '5E62A8'), crest='FFFDE8', k=1.0, tint='5A4080', st=0, floor='C2B86A', corn='F0C858', corn2='CFA044', hill=('A8A070', '8A7C78', '6E6684'), road='8A7480'),
 'fut9':   dict(sky=('27346E', '7E5C9C', 'F2917A', 'FFD59A'), sea=('FFD29A', 'E98C7C', 'A0608E', '4C3A78'), crest='FFF0C4', k=.93, tint='3A2A5E', st=.15, floor='B4A04E', corn='E8AE48', corn2='B87E3C', hill=('8E7A5A', '6A5866', '4E4468'), road='6A586A'),
})
SUN9 = {'gold9': (-.75, -.35, .45), 'sun9': (.8, -.3, .4), 'fut9': (-.7, -.4, .4), 'pre9': (.8, -.2, .3)}      # where the light comes from (default: front left, above)
BR, TOPB, PIERZ, BELLZ = 46.0, 36.0, 40.0, 46.0
SQ = [(0, -23, '1'), (52, -23, '2'), (104, -49, '3'), (104, 3, '4'), (156, -23, '5'), (208, -49, '6'), (208, 3, '7'), (260, -23, '8')]      # the brick buildings: lower left corner; each is 46 by 46
SIGNS9 = ('TOWN HALL', 'FEED', 'BANK', 'POST OFFICE', 'LIBRARY', 'BARBER', 'BAKERY', 'FIRE DEPT')
PIER0, PIER1, PIERW = 318.0, 620.0, 9.0      # twelve feet from the last roof to the first board
CHURCH, HOME9, NEXT9, TOAD = (-120, 118), (-190, -150), (-128, -150), (-44, 0)
MAXLVL = 37.0

class Cam3:
    """A camera in the town. pt(x, y, z) -> (screen x, screen y, pixels per foot there)."""
    def __init__(s, eye, to, fov=40.0, roll=0.0, dy=0.0, up=(0, 0, 1)):
        s.e = np.array(eye, float); f = np.array(to, float) - s.e; f /= np.linalg.norm(f); up = np.array(up if abs(f[2]) < .995 else (0, 1, 0), float); r = np.cross(f, up); r /= np.linalg.norm(r); u = np.cross(r, f); cr, sr = math.cos(roll), math.sin(roll); s.R = np.stack([r * cr + u * sr, u * cr - r * sr, f]); s.F = W / 2 / math.tan(math.radians(fov) / 2); s.dy = dy; s.f = f
        h = np.array([f[0], f[1], 0]); n = np.linalg.norm(h); q = s.R @ (h / n) if n > .02 else None; s.hz = H / 2 - q[1] / q[2] * s.F + dy if q is not None and q[2] > .02 else -9999
    def cam(s, P): return (np.asarray(P, float) - s.e) @ s.R.T
    def pt(s, x, y, z): q = s.cam((x, y, z)); d = max(.5, q[2]); return W / 2 + q[0] / d * s.F, H / 2 - q[1] / d * s.F + s.dy, s.F / d if q[2] > .5 else 0.0
    def scr(s, Q_): z = Q_[:, 2]; return np.stack([W / 2 + Q_[:, 0] / z * s.F, H / 2 - Q_[:, 1] / z * s.F + s.dy], 1)
    def path(s, c, P):
        """A flat shape in the world as a path; what is behind the camera is cut off. False if nothing is left."""
        q = s.cam(P)
        if q[:, 2].min() < 2.0:
            out = []; n = len(q)
            for i in range(n):
                a, b = q[i], q[(i + 1) % n]
                if a[2] >= 2: out.append(a)
                if (a[2] >= 2) != (b[2] >= 2): k = (2 - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * k)
            if len(out) < 3: return False
            q = np.array(out)
        p = s.scr(q); c.new_path(); c.move_to(*p[0]); [c.line_to(x, y) for x, y in p[1:]]; c.close_path(); return True
    def ln(s, c, P, w, col, a=1.0):
        """A line in the world, w feet wide."""
        q = s.cam(P); q = q[q[:, 2] > 2]
        if len(q) < 2: return
        p = s.scr(q); k = s.F / np.median(q[:, 2]); line(c, [tuple(v) for v in p], max(.6, w * k), col, a)
def mixcam(a, b, k, **kw):
    """Between two cameras (eye, to, fov)."""
    L_ = lambda p, q: tuple(lerp(x, y, k) for x, y in zip(p, q)); return Cam3(L_(a[0], b[0]), L_(a[1], b[1]), lerp(a[2], b[2], k), **kw)

# ---------------- what stands in the town ----------------
def _box(x0, y0, x1, y1, z0, z1): return [((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)), ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)), ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)), ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1))]
WALLS = ('F2E3CC', 'E9C9A8', 'CFE0DA', 'F0D27E', 'D7C6E2', 'F2BFA8', 'BFD6E8', 'E6E2D2', 'E2A6A0', 'B9CFA6'); ROOFS = ('B4524A', '7A4A5E', '4C6A86', '8A6A4C', '55606E', 'A8693C', '6A7A54', '5E4A6E')
def _house(x, y, w, d, eave, ridge, wall, roof, along, chim, seed):
    """One gabled house round (x, y). along: the ridge runs east-west."""
    P = []; x0, x1, y0, y1 = x - w / 2, x + w / 2, y - d / 2, y + d / 2; o = 1.6; q = (ridge - eave) / ((d if along else w) / 2) * o
    if along:
        P += [(b, wall, 'w') for b in (_box(x0, y0, x1, y1, 0, eave)[0], _box(x0, y0, x1, y1, 0, eave)[2])]; P += [(((x1, y0, 0), (x1, y1, 0), (x1, y1, eave), (x1, y, ridge), (x1, y0, eave)), wall, 'g'), (((x0, y1, 0), (x0, y0, 0), (x0, y0, eave), (x0, y, ridge), (x0, y1, eave)), wall, 'g')]
        P += [(((x0 - o, y0 - o, eave - q), (x1 + o, y0 - o, eave - q), (x1 + o, y, ridge), (x0 - o, y, ridge)), roof, 'r'), (((x1 + o, y1 + o, eave - q), (x0 - o, y1 + o, eave - q), (x0 - o, y, ridge), (x1 + o, y, ridge)), roof, 'r')]
    else:
        P += [(b, wall, 'w') for b in (_box(x0, y0, x1, y1, 0, eave)[1], _box(x0, y0, x1, y1, 0, eave)[3])]; P += [(((x0, y0, 0), (x1, y0, 0), (x1, y0, eave), (x, y0, ridge), (x0, y0, eave)), wall, 'g'), (((x1, y1, 0), (x0, y1, 0), (x0, y1, eave), (x, y1, ridge), (x1, y1, eave)), wall, 'g')]
        P += [(((x1 + o, y0 - o, eave - q), (x1 + o, y1 + o, eave - q), (x, y1 + o, ridge), (x, y0 - o, ridge)), roof, 'r'), (((x0 - o, y1 + o, eave - q), (x0 - o, y0 - o, eave - q), (x, y0 - o, ridge), (x, y1 + o, ridge)), roof, 'r')]
    if chim: cx, cy = (x + w * .22, y + 2.2) if along else (x + 2.2, y + d * .2); P += [(b, 'A65A4A', 'c') for b in _box(cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5, ridge - 5, ridge + 3.2)] + [(((cx - 1.5, cy - 1.5, ridge + 3.2), (cx + 1.5, cy - 1.5, ridge + 3.2), (cx + 1.5, cy + 1.5, ridge + 3.2), (cx - 1.5, cy + 1.5, ridge + 3.2)), '5A3038', 'c')]
    return dict(kind='house', at=(x, y), top=ridge, P=P, seed=seed, eave=eave, size=(w, d), along=along)
def _town():
    R = random.Random(29); spots = []
    for row in (-150, -205, -300, -355, -450, -505, 150, 205, 300, 355, 450, 505, 600):
        for i in range(19): spots.append((-740 + 62 * i + R.uniform(-5, 5), row + R.uniform(-4, 4)))
    for i in range(9): spots += [(-740 + 62 * i, -62 + R.uniform(-3, 3)), (-740 + 62 * i, 62 + R.uniform(-3, 3))]
    keep = [q for q in spots if math.hypot(q[0] - CHURCH[0], q[1] - CHURCH[1]) > 82 and math.hypot(q[0] - HOME9[0], q[1] - HOME9[1]) > 40 and math.hypot(q[0] - NEXT9[0], q[1] - NEXT9[1]) > 40 and not (q[0] > 250 and abs(q[1]) < 260)]; R.shuffle(keep); keep = keep[:201]; assert len(keep) == 201; O_ = []
    for i, (x, y) in enumerate(keep):
        tall = i < 52; ridge = R.uniform(24, 30) if tall else R.uniform(14.2, 18.4); eave = ridge - R.uniform(6.5, 9); O_.append(_house(x, y, R.uniform(26, 36), R.uniform(22, 28), eave, ridge, R.choice(WALLS), R.choice(ROOFS), R.random() < .6, R.random() < .6, i))
    O_.append(dict(_house(*HOME9, 34, 26, 10, 17.5, 'F0D27E', 'B4524A', True, True, 900), kind='home')); O_.append(dict(_house(*NEXT9, 30, 24, 9.5, 16.5, 'D7C6E2', '4C6A86', True, False, 901), kind='birdie'))
    for i, (x, y, n) in enumerate(SQ):
        P = [(b, 'B5614C' if i % 3 else 'A8563F', 'b') for b in _box(x, y, x + BR, y + BR, 0, TOPB)] + [(((x, y, TOPB), (x + BR, y, TOPB), (x + BR, y + BR, TOPB), (x, y + BR, TOPB)), '5E5664', 'f')]; O_.append(dict(kind='brick', at=(x + BR / 2, y + BR / 2), top=TOPB, P=P, seed=i, n=i))
    return O_
OBJ9 = _town(); BRICKS = [o for o in OBJ9 if o['kind'] == 'brick']
def _church():
    x, y = CHURCH; h = _house(x, y, 34, 64, 20, 35.5, 'F7F3EA', '55606E', False, False, 950); P = h['P']; tx0, tx1, ty0, ty1 = x - 8, x + 8, y - 46, y - 30
    P += [(b, 'F7F3EA', 't') for b in _box(tx0, ty0, tx1, ty1, 0, 54)]; ap = (x, y - 38, 86); C = [(tx0 - 1.5, ty0 - 1.5, 54), (tx1 + 1.5, ty0 - 1.5, 54), (tx1 + 1.5, ty1 + 1.5, 54), (tx0 - 1.5, ty1 + 1.5, 54)]; P += [((C[i], C[(i + 1) % 4], ap), '4C6A86', 's') for i in range(4)]
    return dict(kind='church', at=(x, y - 20), top=35.5, P=P, seed=950)
CHURCH_ = _church()
def roofs9(level, church=True): return sum(o['top'] > level + (.03 if o['kind'] == 'brick' else .3) for o in OBJ9) + (1 if church else 0)
assert (roofs9(5), roofs9(21), roofs9(31), roofs9(34, False)) == (212, 61, 9, 8), (roofs9(5), roofs9(21), roofs9(31), roofs9(34, False))
_tr = random.Random(41); TREES9 = [(_tr.uniform(-800, 300), _tr.choice((-1, 1)) * _tr.choice((_tr.uniform(98, 130), _tr.uniform(240, 275), _tr.uniform(390, 425), _tr.uniform(540, 700))), _tr.uniform(17, 27), _tr.uniform(7, 12), _tr.random()) for _ in range(120)]

def _clip(P, z):
    out = []; n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        if a[2] >= z: out.append(a)
        if (a[2] >= z) != (b[2] >= z): k = (z - a[2]) / (b[2] - a[2]); out.append(tuple(a[j] + (b[j] - a[j]) * k for j in range(3)))
    return out
@functools.lru_cache(64)
def _mesh(level, church):
    """Everything above the water: all corners in one table, and for each face where its corners are."""
    V, F, O_ = [], [], []
    for oi, o in enumerate(OBJ9 + ([CHURCH_] if church else [])):
        fs_ = []
        for P, col, tag in o['P']:
            q = _clip(P, level) if level > 0 else list(P)
            if len(q) < 3: continue
            a, b, d = np.array(P[0], float), np.array(P[1], float), np.array(P[2], float); n = np.cross(b - a, d - a); n /= np.linalg.norm(n) + 1e-9; fs_.append((len(V), len(q), n, col, tag, P)); V += q
        if fs_: O_.append((oi, o, fs_))
    return np.array(V, float) if V else np.zeros((1, 3)), O_
def _sun(tod): v = np.array(SUN9.get(tod, (-.45, -.70, .75)), float); return v / np.linalg.norm(v)
_shade = {}
def shade9(col, n, tod):
    k = (col, round(float(n[0]), 2), round(float(n[1]), 2), round(float(n[2]), 2), tod, round(AMB[0], 2))
    if k not in _shade: s = _sun(tod); d = float(np.dot(n, s)); q = Q(col); _shade[k] = mix(q, Q('FFF4DA' if d > 0 else '1A1840'), .16 * max(0, d) if d > 0 else .34 * min(1, -d + .25))
    return _shade[k]

# ---------------- the valley ----------------
def edge9(h, n=72, wild=0.0):
    """The rim of the valley at height h: (x, y, h). wild: how much the height goes up and down along it."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; r = 1 + .10 * math.sin(3 * a + .6) + .06 * math.sin(5 * a + 2) + .03 * math.sin(9 * a); k = 1 + h / 210 + (h / 330) ** 1.5; out.append((-150 + 1500 * r * k * math.cos(a), 60 + 1750 * r * k * math.sin(a), h * (1 + wild * (.5 * math.sin(4 * a + h) + .33 * math.sin(7 * a + 1.7 * h) + .2 * math.sin(13 * a + h)))))
    return out
def sky9(c, cam, tod, t=0.0, clouds=(), y=None):
    """The sky down to the horizon of this camera."""
    hz = cam.hz if y is None else y
    if hz < -40: return
    c.save(); c.translate(0, hz - 700); c.set_source_surface(sky_base(tod, 700), -340, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(-10, 700 - hz - 20, W + 20, hz + 60); c.fill(); c.restore(); P = OC[tod]
    if P['st'] > .3: c.save(); c.translate(0, hz - 700); twinkle(c, t, 700, 14, a=P['st']); c.restore()
    for x, yy, w, h, seed, v in clouds: cc = mix(rgb(P['sky'][2]), rgb(P['crest']), .45); cloudbank(c, x + v * t, hz - yy, w, h, mix(cc, rgb(P['sky'][1]), .30), 1, seed); cloudbank(c, x + v * t + h * .12, hz - yy + h * .02, w * .92, h * .74, mix(cc, (1, 1, 1), .10), 1, seed)
def hills9(c, cam, tod, level):
    P = OC[tod]; hs = (330, 235, 160, 100, 55, 24); col = [rgb(q) for q in P['hill']]
    for i, h in enumerate(hs):
        k = i / (len(hs) - 1) * 2; j = min(1, int(k)); q = mix(mix(col[2 - j], col[1 - j], k - j), rgb(P['sky'][-1]), .34 * (1 - i / len(hs))); E_ = edge9(max(h, level + .5), wild=(.42, .40, .34, .20, 0, 0)[i])
        if h > cam.e[2] + 4 and cam.hz > -400:      # higher than the camera: everything below its line
            a = cam.cam(E_); a = a[a[:, 2] > 40]
            if len(a) < 3: continue
            a = a[np.argsort(np.arctan2(a[:, 0], a[:, 2]))]; p = cam.scr(a); c.new_path(); c.move_to(p[0][0], H + 60); [c.line_to(x, y) for x, y in p]; c.line_to(p[-1][0], H + 60); c.close_path(); fillc(c, q)
        elif cam.path(c, E_): fillc(c, q)
def ground9(c, cam, tod):
    """The floor of the valley without water: river, corn, streets."""
    P = OC[tod]; cam.path(c, edge9(0)) and fillc(c, P['floor']); R = random.Random(5)
    for x0, y0, x1, y1 in ((330, -640, 1250, -30), (330, 30, 1250, 660), (300, -26, 1250, 26), (-1300, -760, -840, -120), (-1300, -60, -840, 620), (-760, 700, 300, 1050), (-760, -1080, 300, -620)):
        cam.path(c, [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]) and fillc(c, P['corn']); n = int((y1 - y0) / 22)
        for i in range(1, n): cam.ln(c, [(x0, y0 + 22 * i, 0), (x0 + (x1 - x0) * .25, y0 + 22 * i, 0), (x0 + (x1 - x0) * .5, y0 + 22 * i, 0), (x1, y0 + 22 * i, 0)], 5, rgb(P['corn2']), .8)
    riv = [(-1050 + 90 * math.sin(i * .55), 2300 - 230 * i, 0) for i in range(21)]; cam.ln(c, riv, 74, rgb(P['floor']), 1) if 0 else None
    for w, q in ((92, mix(rgb(P['floor']), rgb(P['hill'][1]), .5)), (70, rgb(P['sea'][1]))):
        for a, b in zip(riv, riv[1:]): d = (b[0] - a[0], b[1] - a[1]); L_ = math.hypot(*d); nx, ny = -d[1] / L_ * w / 2, d[0] / L_ * w / 2; cam.path(c, [(a[0] + nx, a[1] + ny, 0), (b[0] + nx, b[1] + ny - 8, 0), (b[0] - nx, b[1] - ny - 8, 0), (a[0] - nx, a[1] - ny, 0)]) and fillc(c, q)
    rd = rgb(P['road'])
    for x0, y0, x1, y1 in ((-840, -112, 310, -84), (-840, 84, 310, 112), (-840, -258, 310, -240), (-840, 240, 310, 258), (-840, -408, 310, -390), (-840, 390, 310, 408), (-840, -560, 310, -545), (-840, 545, 310, 560), (-66, -84, 0, 84), (300, -112, 316, 112), (-430, -560, -414, 560), (-850, -560, -832, 560)): cam.path(c, [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]) and fillc(c, rd)
def water9(c, cam, tod, level, t, near=True, stars_=0.0):
    """The lake at this level, darker toward us, with strokes of light on it."""
    P = OC[tod]
    if not cam.path(c, edge9(level)): return
    y0 = max(-200, min(H, cam.hz)); g = cairo.LinearGradient(0, y0, 0, max(y0 + 60, H)); n = len(P['sea']); [g.add_color_stop_rgb(i / (n - 1), *rgb(q)) for i, q in enumerate(P['sea'])]; c.save(); c.clip(); c.set_source(g); c.paint()
    if stars_ > .02 and cam.hz > 40: c.save(); c.translate(0, 2 * cam.hz); c.scale(1, -1); c.translate(0, cam.hz - 700); c.set_source_surface(sky_base(tod, 700), -340, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(stars_); c.restore()
    c.restore()
def ripples9(c, cam, tod, level, t, n=170, a=.5, seed=3, reach=1100, box=None):
    """Short strokes that lie on the water."""
    P = OC[tod]; R = np.random.default_rng(seed); f = np.array([cam.f[0], cam.f[1]]); L_ = np.linalg.norm(f); f = f / L_ if L_ > .05 else np.array([0, 1.0]); s = np.array([f[1], -f[0]]); u = R.random(n); d = 30 + reach * u ** 1.9; b = R.uniform(-.75, .75, n) * (d + 60); top = L_ < .3
    if top: X = cam.e[0] + R.uniform(-1, 1, n) * reach * .8; Y = cam.e[1] + R.uniform(-1, 1, n) * reach * .5
    else: X = cam.e[0] + f[0] * d + s[0] * b; Y = cam.e[1] + f[1] * d + s[1] * b
    X = X + 5 * np.sin(t * .7 + u * 40); q = cam.cam(np.stack([X, Y, np.full(n, level)], 1)); col = rgb(P['crest']); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        if q[i, 2] < 6: continue
        k = cam.F / q[i, 2]; x = W / 2 + q[i, 0] * k; y = H / 2 - q[i, 1] * k + cam.dy
        if not (-80 < x < W + 80 and -20 < y < H + 40): continue
        v = .5 + .5 * math.sin(t * (.8 + 1.4 * u[i]) + i * 1.7); w = min(230, (4 + 9 * ((i * 37) % 10) / 10) * k) * (.7 + .3 * v); c.set_source_rgba(*col, a * (.15 + .65 * v)); c.set_line_width(max(.8, min(6, .42 * k))); c.move_to(x - w / 2, y); c.curve_to(x - w * .2, y - .10 * w * .3, x + w * .2, y - .10 * w * .3, x + w / 2, y); c.stroke()

# ---------------- drawing the town ----------------
def _windows(c, cam, P, o, tag, col, lit, t, lw, lvl):
    """Windows and doors on one wall, when it is near enough to see them."""
    a, b = np.array(P[0], float), np.array(P[1], float); L_ = np.linalg.norm(b - a); u = (b - a) / L_; R = random.Random(o['seed'] * 7 + int(a[0] * 3 + a[1]))
    if tag == 'b': rows, cols, w, h, z0, dz = 3, 4, 5.2, 6.6, 3.4, 11.4
    elif tag == 't': rows, cols, w, h, z0, dz = 1, 1, 7, 10, 40, 1
    else: rows, cols, w, h, z0, dz = (2 if o.get('eave', 10) > 15 else 1), max(2, int(L_ / 11)), 4.4, 5.0, 3.6, 9.4
    for r in range(rows):
        for i in range(cols):
            x = L_ * (i + .5) / cols; z = z0 + dz * r; hh = h
            if tag == 'b' and r == 0 and i in (1, 2): z, hh = 0, 9.4
            if z + hh < lvl + .4: continue
            zz = max(z, lvl); p0 = a + u * (x - w / 2); p1 = a + u * (x + w / 2); on = tag != 't' and R.random() < lit; q = SUN_L if on else Q('2A3566' if tag != 't' else '1A2040')
            if cam.path(c, [(p0[0], p0[1], zz), (p1[0], p1[1], zz), (p1[0], p1[1], z + hh), (p0[0], p0[1], z + hh)]): (fill_stroke(c, q, lw * .8, inkk()) if lw > 1.3 else fillc(c, q))
def draw_obj9(c, cam, o, fs_, S_, vis, tod, lvl, t, lit, outline=True):
    k = cam.F / max(4, np.linalg.norm(np.array([*o['at'], 20.0]) - cam.e)); lw = min(7.5, max(.7, .62 * k)); ink = inkk()
    for (i0, m, n, col, tag, P), on in zip(fs_, vis):
        if not on: continue
        q = S_[i0:i0 + m]
        if (q[:, 2] < 2).any():
            if not cam.path(c, [tuple(v) for v in _VCUR[0][i0:i0 + m]]): continue
        else: p = cam.scr(q); c.new_path(); c.move_to(*p[0]); [c.line_to(x, y) for x, y in p[1:]]; c.close_path()
        colr = shade9(col, n, tod); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if tag == 'f': fill_stroke(c, colr, max(1.6, 2.6 * lw), shade9('EFE6D2', n, tod)); p = cam.path(c, P); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
        elif outline: fill_stroke(c, colr, lw, ink)
        else: fillc(c, colr)
        if k > 2.0 and tag in ('w', 'g', 'b', 't'): _windows(c, cam, P, o, tag, col, lit, t, lw, lvl)
        if k > 3.2 and tag == 'r':
            a, b, d, e = [np.array(v, float) for v in P]
            for j in range(1, 6): v = j / 6; A_, B_ = a + (e - a) * v, b + (d - b) * v; (cam.ln(c, [tuple(A_), tuple(B_)], .22, mix(colr, ink, .5), .75) if min(A_[2], B_[2]) > lvl else None)
_VCUR = [None]
def town9(c, cam, level=0.0, tod='day9', t=0.0, church=True, lit=0.0, trees=True, extras=(), refl=True, sky=True, clouds=(), pier=True, ripple=.5, stars_=None, toad=None, hide=(), rain=0.0, chl=None):
    """The whole picture. extras: (index of the brick roof or None, x, y, z, fn(c, sx, sy, pixels per foot)) people and things that stand somewhere; they are drawn right after the roof they stand on."""
    lvl = round(level * 20) / 20; P = OC[tod]; st = P['st'] * .8 if stars_ is None else stars_
    with light_(tod):
        if sky: sky9(c, cam, tod, t, clouds)
        hills9(c, cam, tod, lvl if lvl > .3 else 0)
        if lvl <= .3: ground9(c, cam, tod)
        else: water9(c, cam, tod, lvl, t, stars_=st)
        V, O_ = _mesh(lvl if lvl > .3 else 0, church); _VCUR[0] = V; S_ = cam.cam(V); e = cam.e; order = []
        for oi, o, fs_ in O_:
            if o['kind'] in hide: continue
            q = cam.cam((*o['at'], 15.0)); lim = (abs(q[0]) - 70) * cam.F > q[2] * (W / 2 + 40)
            if q[2] < -40 or lim: continue
            order.append((np.hypot(o['at'][0] - e[0], o['at'][1] - e[1]), 0, o, fs_))
        if lvl > .3 and refl and cam.hz > -200:
            c.save(); cam.path(c, edge9(lvl)) and c.clip(); M_ = V.copy(); M_[:, 2] = 2 * lvl - M_[:, 2]; Sm = cam.cam(M_); wc = rgb(P['sea'][1])
            for d, _, o, fs_ in sorted(order, key=lambda q: -q[0]):
                if d > 900: continue
                for i0, m, n, col, tag, PP in fs_:
                    q = Sm[i0:i0 + m]
                    if tag == 'f' or (q[:, 2] < 3).any() or np.dot(np.array([n[0], n[1], 0]), e - np.array(PP[0], float)) < 0: continue
                    p = cam.scr(q); c.new_path(); c.move_to(*p[0]); [c.line_to(x, y) for x, y in p[1:]]; c.close_path(); fillc(c, mix(wc, shade9(col, n, tod), .42), .75)
            c.restore()
        if lvl > .3 and ripple: ripples9(c, cam, tod, lvl, t, a=ripple)
        items = [(d, 0, lambda o=o, f=f: (draw_obj9(c, cam, o, f, S_, [np.dot(q[2], np.array(q[5][0], float) - e) < 0 for q in f], tod, lvl, t, lit), [fn(c, *cam.pt(x, y, z)) for _, x, y, z, fn in sorted([q for q in extras if o['kind'] == 'brick' and q[0] == o['n']], key=lambda q: -np.linalg.norm(np.array(q[1:4]) - e))])) for d, _, o, f in order]
        if trees:
            for x, y, h, r, u in TREES9:
                if h + r * .8 < lvl + 1: continue
                items.append((math.hypot(x - e[0], y - e[1]), 1, lambda x=x, y=y, h=h, r=r, u=u: tree9(c, cam, x, y, h, r, u, lvl)))
        for on, x, y, z, fn in extras:
            if on is None: items.append((math.hypot(x - e[0], y - e[1]), 2, lambda x=x, y=y, z=z, fn=fn: fn(c, *cam.pt(x, y, z))))
        if pier: items.append((math.hypot(max(PIER0, min(PIER1, e[0])) - e[0], e[1]) + (.5 if e[0] < PIER0 else 0), 3, lambda: pier3(c, cam, lvl, tod)))
        for d, _, f in sorted(items, key=lambda q: -q[0]): f()
def tree9(c, cam, x, y, h, r, u, lvl):
    sx, sy, k = cam.pt(x, y, h)
    if k <= 0 or not (-90 < sx < W + 90) or k * r < 1.2: return
    col = Q(mix(rgb('4E9A56'), rgb('8AB04C'), u)); lw = max(.7, min(6, .55 * k)); wy = cam.pt(x, y, lvl)[1] if lvl > .3 else 1e9
    if lvl < h - r: by = cam.pt(x, y, max(0, lvl)); line(c, [(sx, sy), (by[0], by[1])], max(1, 2.4 * k), inkk()); line(c, [(sx, sy), (by[0], by[1])], max(.6, 1.4 * k), Q('6A4A3A'))
    c.save(); c.rectangle(-50, -50, W + 100, max(1, min(wy, 3000) + 50)); c.clip(); c.new_path(); [(c.new_sub_path(), c.arc(sx + dx * r * k, sy + dy * r * k, q * r * k, 0, 2 * math.pi)) for dx, dy, q in ((-.45, .15, .66), (.45, .18, .62), (0, -.28, .78))]; c.set_source_rgb(*inkk()); c.set_line_width(lw * 2); c.stroke_preserve(); fillc(c, col); oval(c, sx - .2 * r * k, sy - .45 * r * k, .34 * r * k, .22 * r * k); fillc(c, (1, 1, 1), .13); c.restore()
def pier3(c, cam, lvl, tod, x0=PIER0, x1=PIER1):
    """The porch in the corn. From near one sees every board."""
    e = cam.e; ink = inkk(); w = PIERW; k = cam.F / max(6, math.hypot(max(x0, min(x1, e[0])) - e[0], e[1], PIERZ - e[2])); lw = min(7, max(.8, .5 * k)); wood, dark = Q('B98A5C'), Q('6E4A3A'); n = 16; order = sorted(range(n + 1), key=lambda i: -abs(x0 + (x1 - x0) * i / n - e[0])); below = e[2] < PIERZ
    def posts(side):
        for i in order:
            x = x0 + 3 + (x1 - x0 - 6) * i / n; y = side * (w - 1.2); a, b = cam.pt(x, y, PIERZ - 1), cam.pt(x, y, max(0, lvl))
            if a[2] <= 0 or b[2] <= 0 or a[1] > b[1]: continue
            q = max(1.0, 1.9 * a[2]); line(c, [a[:2], b[:2]], q + lw * 1.3, ink); line(c, [a[:2], b[:2]], q, dark)
    posts(1 if e[1] < 0 else -1)
    for i in range(n): xa, xb = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; s = 1 if i % 2 else -1; (cam.ln(c, [(xa, 0, PIERZ - 3), (xb, 0, max(lvl, PIERZ - 18))], .9, dark, .8) if lvl < PIERZ - 18 else None)
    posts(-1 if e[1] < 0 else 1); y = -w if e[1] < 0 else w
    if cam.path(c, [(x0, y, PIERZ), (x1, y, PIERZ), (x1, y, PIERZ - 2.2), (x0, y, PIERZ - 2.2)]): fill_stroke(c, mix(wood, ink, .38), lw, ink)
    if e[0] < x0 or e[0] > x1:
        xx = x0 if e[0] < x0 else x1
        if cam.path(c, [(xx, -w, PIERZ), (xx, w, PIERZ), (xx, w, PIERZ - 2.2), (xx, -w, PIERZ - 2.2)]): fill_stroke(c, mix(wood, ink, .30), lw, ink)
    if not below and cam.path(c, [(x0, -w, PIERZ), (x1, -w, PIERZ), (x1, w, PIERZ), (x0, w, PIERZ)]):
        fill_stroke(c, wood, lw, ink)
        if k > 1.6:
            m = 100
            for i in range(1, m): x = x0 + (x1 - x0) * i / m; cam.ln(c, [(x, -w, PIERZ), (x, w, PIERZ)], .16 if k > 4 else .3, mix(wood, ink, .55), .7)
if __name__ == '__main__':
    import sys
    V_ = [((-420, -560, 260), (120, 0, 10), 44, 0, 'day9'), ((150, -30, 700), (150, 0, 0), 46, 0, 'day9'), ((-330, -330, 60), (0, 0, 24), 46, 11, 'rain9'), ((-700, -900, 640), (0, 0, 0), 40, 21, 'wet9'), ((-560, -420, 90), (40, 0, 30), 46, 31, 'star9'), ((-30, -120, 62), (330, 0, 36), 50, 35, 'black9')]
    def draw(c, t): i = int(t); a, b, f, l, q = V_[i]; town9(c, Cam3(a, b, f), l, q, 1.0, church=i < 5, lit=.3 if l < 12 else 0)
    import time; t0 = time.time(); stills(draw, range(len(V_)), sys.argv[1], 2, .42); print(round((time.time() - t0) / len(V_), 2), 's each')
