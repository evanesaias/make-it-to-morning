"""Widescreen set pieces for Long 8 (Only One Night), part 1: light, sky, ground and things. Everything at the poles goes round, so everything here is round: skies made of rings,
two round huts on legs (his is red, hers is yellow), a horizon that bends a little. South Pole in fourteen kinds of light, North Pole in six; the hut from outside, one room that is the same in every shot (`room8`, his and hers),
radio with ONE knob, soup can, freezer, heater, bed on wheels, lamp, toaster; barber pole with a mirror ball, flags, mast, signpost, ski plane, parachute. People and flower: polefolk.py. Globe, trip through the planet, both ends at once: poleviews.py."""
from raftkit import *
from runstory import bow, RIB
import functools

# ---------------- light ----------------
S8 = {
 'high8':  dict(sky=('3C79C4', '6FA6DC', 'A9CBE8', 'E3DDD6', 'FFE2AE', 'FFF0C8'), snow=('FFF4E0', 'E6DCE8', 'B9BFE0', '8E9BD0'), k=1.0, tint='3A4A86', st=0),
 'set8':   dict(sky=('28296C', '5A3C90', 'A64C94', 'EA6A76', 'FF9A5E', 'FFCB74'), snow=('FFCFA8', 'DB9BB4', '9076B8', '535298'), k=.95, tint='352A66', st=0),
 'last8':  dict(sky=('0F1440', '272463', '54307C', '963F80', 'DC5C62', 'FF9A52'), snow=('D8889A', '8E5C9C', '4F4488', '262A62'), k=.80, tint='1E1C50', st=.3),
 'dusk8':  dict(sky=('070B2A', '10174A', '1E286C', '3A3A88', '74508E', 'D9785E'), snow=('6C70B4', '474E98', '2A3372', '151C4A'), k=.64, tint='10143E', st=.8),
 'night8': dict(sky=('02040F', '050A24', '0A163E', '11275C', '1C407C', '2F639C'), snow=('4470AC', '2C4F8A', '193264', '0B1A3E'), k=.52, tint='0A1236', st=1),
 'aur8':   dict(sky=('01060E', '03101E', '062032', '0B3546', '14525A', '237670'), snow=('3E8A84', '255F6A', '153E50', '0A2234'), k=.54, tint='08222E', st=1),
 'white8': dict(sky=('5C6E8E', '6A7D9C', '7A8EAC', '8A9DBA', '9AADC8', 'A9BBD4'), snow=('B4C5DC', '9FB2CE', '8094B6', '62779C'), k=.70, tint='42587E', st=0),
 'glow8':  dict(sky=('030717', '081230', '112250', '23356E', '5A4478', 'E8743E'), snow=('6272AE', '3E4F8E', '233264', '101B40'), k=.60, tint='0E1638', st=.9),
 'pre8':   dict(sky=('14205A', '2F3C88', '6A56A2', 'BE6A98', 'FF8E68', 'FFC878'), snow=('E8A8AC', 'A982B4', '6E68A8', '3A4080'), k=.84, tint='262C68', st=.25),
 'sun8':   dict(sky=('3F62B8', '7E84CC', 'C894BC', 'FF9F86', 'FFC36E', 'FFE99A'), snow=('FFEBC0', 'F4BFA8', 'B993BE', '7A78B8'), k=1.0, tint='4A4688', st=0),
 'day8':   dict(sky=('1E72CC', '3F92E2', '6FB6F0', 'A4D6F8', 'D2EDFC', 'F2FBFF'), snow=('FFFFFF', 'EAF4FD', 'CBE1F6', 'A2C6EA'), k=1.0, tint='2A5CA0', st=0),
 'nday8':  dict(sky=('3FB2D8', '6CCBE2', '9FE0E6', 'D0F0DE', 'F6F4C2', 'FFE98E'), snow=('FFFFFF', 'EEF9F8', 'CDEBEE', '98D2E0'), k=1.0, tint='2A7A98', st=0),
 'nnoon8': dict(sky=('6CCDEA', '9ADFEC', 'C9EFE6', 'F2F7CE', 'FFF1A2', 'FFE069'), snow=('FFFFFF', 'FBFCF0', 'E2F2EA', 'B4DFE2'), k=1.0, tint='4A8A98', st=0),
 'neve8':  dict(sky=('3C4CA0', '7A5CAC', 'CE6C9C', 'FF8C7A', 'FFB86A', 'FFE08C'), snow=('FFDDB2', 'E6A2B4', '9C7EBC', '5C5CA2'), k=.95, tint='3A2F70', st=0),
 'nlast8': dict(sky=('0E0C34', '26205E', '53347E', '964684', 'DC6464', 'FFA45C'), snow=('C88AA6', '84609E', '4A4484', '24265A'), k=.78, tint='1E1A4C', st=.4),
 'nnight8': dict(sky=('030210', '0A0722', '150F3C', '241A5A', '3A2A7A', '5A429A'), snow=('6C5CAE', '463C86', '2A245C', '141034'), k=.50, tint='110C34', st=1),
}
for q in S8.values(): q.update(sea=q['snow'], crest='FFFFFF')
OC.update(S8)

class At:
    """with At(c, x, y, k, rot): a place of its own; fx=-1 mirrors it."""
    def __init__(s, c, x=0, y=0, k=1.0, rot=0.0, fx=1, ky=None): s.c, s.a = c, (x, y, k, rot, fx, k if ky is None else ky)
    def __enter__(s): x, y, k, r, fx, ky = s.a; s.c.save(); s.c.translate(x, y); s.c.rotate(r); s.c.scale(k * fx, ky); return s.c
    def __exit__(s, *a): s.c.restore()
@functools.lru_cache(20000)      # a path that moves is a new text in every frame
def _svg(d):
    import re; out = []; toks = re.findall(r'[MLCQZ]|-?\d*\.?\d+(?:e[-+]?\d+)?', d); i = 0; cmd = None
    while i < len(toks):
        if toks[i] in 'MLCQZ': cmd = toks[i]; i += 1
        if cmd == 'Z': out.append(('Z',)); continue
        n = {'M': 2, 'L': 2, 'C': 6, 'Q': 4}[cmd]; out.append((cmd,) + tuple(float(v) for v in toks[i:i + n])); i += n
    return tuple(out)
def sv(c, d, new=True):
    """A path written the short way: 'M0 0 L1 1 C... Z' (absolute numbers only)."""
    if new: c.new_path()
    for q in _svg(d):
        if q[0] == 'M': c.move_to(*q[1:])
        elif q[0] == 'L': c.line_to(*q[1:])
        elif q[0] == 'C': c.curve_to(*q[1:])
        elif q[0] == 'Q': x0, y0 = c.get_current_point(); x1, y1, x2, y2 = q[1:]; c.curve_to(x0 + 2 / 3 * (x1 - x0), y0 + 2 / 3 * (y1 - y0), x2 + 2 / 3 * (x1 - x2), y2 + 2 / 3 * (y1 - y2), x2, y2)
        else: c.close_path()
def fs(c, col, w, k=None): c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(col, k), w, inkk())
def fl8(c, col, a=1.0, k=None): fillc(c, Q(col, k), a)
def ln(c, P, w, col, a=1.0, k=None): line(c, P, w, Q(col, k), a)
def disc(c, x, y, r): c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
def curve(c, d, w, col, a=1.0, k=None): sv(c, d); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w); c.set_source_rgba(*Q(col, k), a); c.stroke()
def screen(c, x, y, r, col, a=1.0, inner=0.0):
    """Light that falls on everything around it."""
    if a < .004: return
    q = rgb(col) if isinstance(col, str) else col; c.save(); c.set_operator(cairo.OPERATOR_SCREEN); g = cairo.RadialGradient(x, y, r * inner, x, y, r); g.add_color_stop_rgba(0, *q, a); g.add_color_stop_rgba(.4, *q, a * .42); g.add_color_stop_rgba(1, *q, 0); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill(); c.restore()
def popk(u, d=.25, k=1.6): return max(0.0, out_back(u / d, k)) if u > 0 else 0.0

# ---------------- sky: rings ----------------
BEND = 5200.0      # radius of the small bend of the horizon
def hzy(x, hz, b=1.0): return hz + b * (x - 960) ** 2 / (2 * BEND)
def _stars8(c, w, h, seed, n, st):
    R = random.Random(seed)
    for _ in range(int(n * st)):
        x, y, r = R.uniform(0, w), R.uniform(0, h), R.choice((1.2, 1.2, 1.6, 1.6, 2.2, 3.1)); disc(c, x, y, r); fillc(c, R.choice(((1, 1, 1), (.82, .90, 1), (1, .93, .80))), R.uniform(.35, 1.0))
def starfield(seed=3):
    """A round sheet of stars, 3000 wide, with a band of the Milky Way across it. It is turned around its middle."""
    def draw(c):
        R = random.Random(seed)
        for i in range(60): u = R.uniform(-1, 1); soft(c, 1500 + 1500 * u, 1500 + 420 * math.sin(u * 1.4) + R.uniform(-90, 90), R.uniform(140, 320), R.uniform(60, 150), R.choice((rgb('6A7CE0'), rgb('8A6AD0'), rgb('4A9CD8'))), .050, .3)
        for i in range(1500): u = R.uniform(-1, 1); disc(c, 1500 + 1500 * u, 1500 + 420 * math.sin(u * 1.4) + R.gauss(0, 95), R.uniform(.7, 1.7)); fillc(c, (1, 1, 1), R.uniform(.12, .6))
        _stars8(c, 3000, 3000, seed + 1, 1500, 1)
    return once(('stars8', seed), 3000, 3000, draw)
def sky8(c, tod, hz=640, t=0.0, sun=None, turn=0.0, a=1.0, trails=0.0, piv=(960, -260), aur=0.0, moonlit=0.0, big=1.0):
    """Rings of flat colour. sun: (x, y, r): the rings are round it. No sun: one big dome of rings. turn: angle of the stars, which go round `piv`; trails 0..1: their paths."""
    P = OC[tod]; S = [rgb(q) for q in P['sky']]; n = len(S); c.set_source_rgb(*S[0]); c.paint()
    if sun:
        x, y, r = sun; R_ = 1500 * big
        for i in range(1, n): disc(c, x, y, R_ * (1 - (i - .35) / (n - .35)) ** 1.25 + r * 1.6); fillc(c, mix(S[i - 1], S[i], .5)); disc(c, x, y, R_ * (1 - i / (n - .35)) ** 1.25 + r * 1.5); fillc(c, S[i])
    else:
        yc = hz + 1500
        for i in range(1, n):
            v = (i / n) ** .80; rr_ = 1500 + (hz + 60) * (1 - v); disc(c, 960, yc, rr_ + 13); fillc(c, mix(S[i - 1], S[i], .45)); disc(c, 960, yc, rr_); fillc(c, S[i])
    st = P['st']
    if st > .02:
        c.save(); c.rectangle(-900, -900, 4000, 900 + hz + 40); c.clip()
        if trails < .98: c.save(); c.translate(*piv); c.rotate(turn); c.set_source_surface(starfield(), -1500, -1500); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(st * a * (1 - .8 * trails)); c.restore()
        if trails > .02:
            R = random.Random(12)
            for i in range(190): q = 330 + 1150 * R.random() ** .75; an = R.uniform(0, 6.28) + turn; L_ = (.10 + .55 * trails) * R.uniform(.6, 1.2); c.new_path(); c.arc(*piv, q, an - L_, an); c.set_line_width(R.choice((1.4, 2, 2.8))); c.set_source_rgba(*R.choice(((1, 1, 1), (.74, .86, 1), (1, .88, .68))), trails * R.uniform(.25, .85)); c.stroke()
        c.restore()
    if aur > .01: aurora8(c, t, hz, aur)
def aurora8(c, t, hz=640, a=1.0, seed=0):
    """Green and violet curtains, drawn as folded ribbons of light."""
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN)
    for j, (y0, amp, h, col, col2, sp, ph) in enumerate(((hz * .30, 70, hz * .46, '2EF0A0', '6A3CE8', .30, 0), (hz * .52, 54, hz * .34, '28D8C0', '3A6CF0', -.22, 2.1), (hz * .16, 60, hz * .36, '7CF08A', 'B040E0', .18, 4.0))):
        n = 46; P = []
        for i in range(n + 1): u = i / n; x = -160 + 2240 * u; P.append((x + 42 * math.sin(u * 19 + t * sp * 2 + ph), y0 + amp * math.sin(u * 7 + t * sp + ph) + amp * .5 * math.sin(u * 15 - t * sp * 1.7 + ph)))
        for i in range(n):
            (x0, ya), (x1, yb) = P[i], P[i + 1]; k = .5 + .5 * math.sin(i * .55 + t * sp * 3 + ph); hh = h * (.62 + .38 * math.sin(i * .37 + ph)); y = (ya + yb) / 2; g = cairo.LinearGradient(0, y, 0, y - hh); g.add_color_stop_rgba(0, *rgb(col), 0); g.add_color_stop_rgba(.06, *rgb(col), .62 * a * (.35 + .65 * k)); g.add_color_stop_rgba(.40, *rgb(col), .26 * a * (.35 + .65 * k)); g.add_color_stop_rgba(1, *rgb(col2), 0)
            c.new_path(); c.move_to(x0, ya); c.line_to(x1 + 1, yb); c.line_to(x1 + 1, yb - hh); c.line_to(x0, ya - hh); c.close_path(); c.set_source(g); c.fill()
    c.restore()
def sun8(c, x, y, r, a=1.0, col='FFF6CF', halo='FFC25A'): glow(c, x, y, r * 5.2, rgb(halo), .55 * a); disc(c, x, y, r); fillc(c, col, a)
def moon8(c, x, y, r, a=1.0): glow(c, x, y, r * 4, rgb('C3CEFF'), .35 * a); disc(c, x, y, r); fillc(c, 'EEF1FF', a); [(disc(c, x + dx * r, y + dy * r, q * r), fillc(c, 'CDD3F4', a)) for dx, dy, q in ((-.32, -.2, .2), (.27, .24, .27), (.2, -.46, .12), (-.3, .43, .13))]

# ---------------- ground ----------------
def _ground(tod, hz, kind, seed):
    P = OC[tod]; S = [rgb(q) for q in P['snow']]; w, h = 2800, 1500 - int(hz) + 80
    def draw(c):
        R = random.Random(seed); c.new_path(); c.move_to(0, h)
        [c.line_to(x, 40 + (x - 1400) ** 2 / (2 * BEND)) for x in range(0, w + 20, 20)]; c.line_to(w, h); c.close_path(); c.save(); c.clip()
        g = cairo.LinearGradient(0, 40, 0, min(h, 1080 - hz + 60)); [g.add_color_stop_rgb(p, *q) for p, q in zip((0, .16, .55, 1), S)]; c.set_source(g); c.paint()
        if kind == 'n':      # sea ice: plates, melt water, ridges of broken blocks far away
            for i in range(26):
                v = R.random() ** 1.5; y = 62 + (h - 100) * v * .75; x = R.uniform(0, w); a, b = (30 + 260 * v) * R.uniform(.6, 1.3), (5 + 40 * v) * R.uniform(.6, 1.1)
                if tod in ('nday8', 'nnoon8'): oval(c, x, y + b * .16, a * 1.03, b * 1.10); fillc(c, mix(S[2], rgb('3AA6C8'), .45)); oval(c, x, y, a, b); fillc(c, '5CCBDD' if tod == 'nnoon8' else '66C8DC'); oval(c, x - a * .2, y - b * .3, a * .5, b * .22); fillc(c, (1, 1, 1), .55)
            for i in range(34):
                x = R.uniform(0, w); y = 40 + (x - 1400) ** 2 / (2 * BEND); s = R.uniform(8, 30); c.new_path(); c.move_to(x - s, y + 4); c.line_to(x - s * .5, y - s * R.uniform(.5, 1.0)); c.line_to(x + s * .3, y - s * R.uniform(.4, 1.1)); c.line_to(x + s, y + 4); c.close_path(); fillc(c, mix(S[0], S[1], R.random())); c.new_path(); c.move_to(x + s * .1, y + 4); c.line_to(x + s * .3, y - s * .5); c.line_to(x + s, y + 4); c.close_path(); fillc(c, S[2])
            for i in range(9):
                v = R.random() ** 1.3; y = 70 + (h - 100) * v * .7; x = R.uniform(-200, w); P_ = [(x, y)]; [P_.append((P_[-1][0] + (40 + 120 * v) * R.uniform(.6, 1.3), P_[-1][1] + (4 + 26 * v) * R.uniform(-1, 1))) for _ in range(9)]; line(c, P_, 1.5 + 5 * v, mix(S[3], rgb('3A9CC0'), .4), .55)
        for i in range(64):   # wind has carved the snow
            v = R.random() ** 1.4; y = 58 + (h - 90) * v * .8; x = R.uniform(-100, w); L_ = (40 + 330 * v) * R.uniform(.5, 1.2); b = 2 + 9 * v
            c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .25, y - b, x + L_ * .7, y - b * .8, x + L_, y + b * .2); c.curve_to(x + L_ * .7, y + b * .5, x + L_ * .3, y + b * .5, x, y); c.close_path(); fillc(c, mix(S[0], (1, 1, 1), .4), .16 + .26 * (1 - v)); line(c, [(x + L_ * .08, y + b * .55), (x + L_ * .85, y + b * .75)], 1.4 + 3 * v, S[3], .20)
        c.restore()
    return once(('ground8', tod, int(hz), kind, seed), w, h, draw)
def ground8(c, tod, hz=640, dx=0.0, kind='s', seed=4): c.set_source_surface(_ground(tod, hz, kind, seed), -440 + dx, hz - 40); q = c.get_source(); q.set_extend(cairo.EXTEND_PAD); q.set_filter(cairo.FILTER_BILINEAR); c.save(); c.rectangle(-3000, hz - 120, 8000, 6000); c.clip(); c.paint(); c.restore()
def plain8(c, tod, hz=640, t=0.0, sun=None, dx=0.0, kind='s', seed=4, **k):
    """Sky and ground of one hour. sun: (x, how far its middle is above the horizon in its own radii, r)."""
    P = OC[tod]; S = None
    if sun: x, up, r = sun; y = hzy(x, hz) - up * r; S = (x, y, r)
    sky8(c, tod, hz, t, S, **k)
    if sun: sun8(c, *S)
    ground8(c, tod, hz, dx, kind, seed)
    if sun:      # its light lies on the snow under it
        x, y, r = S; a = clamp(sun[1] * .5 + .9) * (.75 if P['k'] > .75 else .5); c.save(); c.translate(x, hzy(x, hz)); c.scale(1, .26); glow(c, 0, 0, r * 9, rgb(P['sky'][-1]), .85 * a); c.restore()
def shadow8(c, x, y, L_, w, ang, a=.35, col=None, tod='set8'):
    """A long shadow on the ground from a thing at (x, y). ang: where it points, 0 is right, pi/2 toward us."""
    dx, dy = math.cos(ang) * L_, math.sin(ang) * L_ * .30; nx, ny = -math.sin(ang) * w, math.cos(ang) * w * .30; c.new_path(); c.move_to(x - nx, y - ny); c.line_to(x + dx - nx * .8, y + dy - ny * .8); c.curve_to(x + dx * 1.08 - nx * .4, y + dy * 1.08 - ny * .4, x + dx * 1.08 + nx * .4, y + dy * 1.08 + ny * .4, x + dx + nx * .8, y + dy + ny * .8); c.line_to(x + nx, y + ny); c.close_path(); g = cairo.LinearGradient(x, y, x + dx, y + dy); q = rgb(col or OC[tod]['tint']); g.add_color_stop_rgba(0, *q, a); g.add_color_stop_rgba(1, *q, a * .15); c.set_source(g); c.fill()
def drift8(c, t, a=1.0, wind=1.0, layers=(0, 1), scale=.9): snow(c, t, wind, .35, a, layers, scale)      # snow that blows along the ground
def white8(c, a, col='A9B9D0'): wash(c, rgb(col), a)
def gust8(c, t, a=1.0, n=26, seed=5, col=(1, 1, 1)):
    """Long white strokes of wind."""
    R = random.Random(seed)
    for i in range(n): sp = R.uniform(1500, 2900); L_ = R.uniform(180, 620); x = W + 500 - ((t * sp + R.uniform(0, 5000)) % (W + 1400)); y = R.uniform(-20, H + 20) + 14 * math.sin(t * 2 + i); c.new_path(); c.move_to(x, y); c.curve_to(x + L_ * .3, y - 14, x + L_ * .7, y + 12, x + L_, y - 6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(R.uniform(2, 8)); c.set_source_rgba(*col, a * R.uniform(.12, .42)); c.stroke()

# ---------------- the hut from outside ----------------
SHELL = {'him': ('E23B3B', 'B5242E', 'FFF1DC'), 'june': ('FFC83A', 'E39A1E', 'FFFFFF')}
def hut_out(c, x, y, s, who='him', t=0.0, win=1.0, door=0.0, snow_=.5, smoke_=1.0, wincol='FFD27A', inwin=None, face=1, dooropen=None, ladder=True, legs=True, lw=.020, num=None):
    """The round hut. x, y: ground under its middle; s: its width. win: light in the window; door 0..1: open, with light behind; inwin(c): somebody in the window (circle of radius 1). The window looks left, the door right (face=-1 turns it)."""
    A, B, C = SHELL[who]
    with At(c, x, y, s, 0, face):
        ink = inkk()
        if legs:
            for lx in (-.30, -.10, .12, .31): ln(c, [(lx * .86, -.16), (lx, .0)], .050, ink, 1, 1); ln(c, [(lx * .86, -.16), (lx, .0)], .026, '6A7396'); rr(c, lx - .055, -.018, .11, .030, .010); fs(c, '5A6284', lw * .7)
        ln(c, [(.10, -.86), (.10, -1.02)], .055, ink, 1, 1); ln(c, [(.10, -.86), (.10, -1.015)], .030, '8C94B4'); rr(c, .055, -1.050, .09, .035, .012); fs(c, '6A7396', lw * .7)
        if smoke_ > .01:
            for i in range(7): v = (t * .22 + i / 7) % 1; puff(c, .10 + .42 * v * v + .02 * math.sin(i * 2 + t), -1.06 - .34 * v, .022 + .075 * v, mix(Q('E8EEFA'), (1, 1, 1), .2), .55 * smoke_ * (1 - v))
        def body(): sv(c, 'M-.50 -.44 C-.50 -.74 -.28 -.92 0 -.92 C.28 -.92 .50 -.74 .50 -.44 C.50 -.28 .42 -.165 .34 -.145 L-.34 -.145 C-.42 -.165 -.50 -.28 -.50 -.44 Z')
        body(); fs(c, A, lw); c.save(); body(); c.clip(); sv(c, 'M.02 -.96 C.34 -.90 .44 -.60 .30 -.10 L.7 -.10 L.7 -1 Z'); fl8(c, B, .55); c.rectangle(-.6, -.355, 1.2, .070); fl8(c, C); c.rectangle(-.6, -.358, 1.2, .010); fillc(c, ink, .8); c.rectangle(-.6, -.290, 1.2, .010); fillc(c, ink, .8)
        for d in ('M-.20 -.16 C-.26 -.40 -.22 -.76 -.04 -.93', 'M.21 -.16 C.27 -.40 .24 -.76 .05 -.93'): curve(c, d, .008, INK, .35)
        sv(c, 'M-.44 -.52 C-.42 -.70 -.30 -.82 -.16 -.87 C-.28 -.78 -.36 -.66 -.38 -.50 Z'); fillc(c, (1, 1, 1), .30 * (.3 + .7 * AMB[0])); c.restore()
        if snow_ > .01: sv(c, 'M-.335 -.77 C-.24 -.90 -.12 -.965 0 -.965 C.13 -.965 .25 -.90 .335 -.77 C.27 -.80 .24 -.74 .18 -.79 C.12 -.83 .08 -.77 .01 -.81 C-.06 -.85 -.10 -.77 -.17 -.80 C-.24 -.83 -.28 -.76 -.335 -.77 Z'); c.save(); c.translate(0, (1 - snow_) * .02); fs(c, 'F4F8FF', lw * .8); c.restore()
        # window
        disc(c, -.215, -.545, .130); fs(c, C, lw); disc(c, -.215, -.545, .098); fillc(c, mix(Q('24305E'), rgb(wincol), win)); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        if inwin: c.save(); disc(c, -.215, -.545, .096); c.clip(); c.translate(-.215, -.545); c.scale(.098, .098); inwin(c); c.restore(); disc(c, -.215, -.545, .098); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke()
        elif win < .5: ln(c, [(-.25, -.58), (-.22, -.61)], .012, (1, 1, 1), .5)
        # door and steps
        rr(c, .125, -.62, .225, .475, .10); fs(c, C, lw); rr(c, .150, -.595, .175, .445, .078)
        if door > .02:
            fillc(c, mix(Q('24305E'), rgb(wincol), max(win, .9))); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); dw = .175 * (1 - .75 * door); rr(c, .325, -.595, dw * .9, .445, .05); fs(c, B, lw * .9)
        else: fs(c, B, lw * .8); disc(c, .238, -.47, .038); fs(c, mix(rgb('24305E'), rgb(wincol), win), lw * .7, 1 if win > .5 else None); disc(c, .295, -.35, .014); fs(c, 'FFD97A', lw * .5)
        if ladder: [ln(c, [(.150 + .012 * i, -.120 + .040 * i), (.325 + .012 * i, -.120 + .040 * i)], .026, ink, 1, 1) or ln(c, [(.150 + .012 * i, -.120 + .040 * i), (.325 + .012 * i, -.120 + .040 * i)], .010, 'C9D0EE') for i in range(3)]
        if num: text(c, num, -.02, -.30, .058, Q(A))
    if win > .05: wx, wy = x - face * .215 * s, y - .545 * s; glow(c, wx, wy, s * .55, rgb(wincol), .55 * win); c.save(); c.translate(x - face * .30 * s, y + .02 * s); c.scale(1, .22); glow(c, 0, 0, s * .55, rgb(wincol), .45 * win); c.restore()
def pole8(c, x, y, s, t=0.0, ball=1.0, refl=None, lw=.045, broom=False):
    """The striped pole with a mirror ball that marks the spot. June's is a broom with a Christmas ball."""
    with At(c, x, y, s):
        ink = inkk()
        if broom: ln(c, [(0, 0), (0, -1.0)], .085, ink, 1, 1); ln(c, [(0, 0), (0, -1.0)], .045, 'D9A066'); sv(c, 'M-.16 .02 L-.10 -.24 L.10 -.24 L.16 .02 Z'); fs(c, 'F2C24A', lw * .8); disc(c, 0, -1.10, .13); fs(c, 'FF5C8A', lw); disc(c, -.045, -1.145, .032); fillc(c, (1, 1, 1), .8); return
        rr(c, -.055, -1.0, .11, 1.02, .02); fs(c, 'FFFFFF', lw); c.save(); rr(c, -.055, -1.0, .11, 1.02, .02); c.clip(); [(sv(c, f'M-.1 {-.04 - i * .2:.3f} L.1 {-.14 - i * .2:.3f} L.1 {-.24 - i * .2:.3f} L-.1 {-.14 - i * .2:.3f} Z'), fl8(c, 'E23B3B')) for i in range(6)]; c.restore(); rr(c, -.055, -1.0, .11, 1.02, .02); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        if ball > .02:
            r = .165 * ball; disc(c, 0, -1.0 - r * .85, r); g = cairo.LinearGradient(0, -1.0 - 1.85 * r, 0, -1.0 + .15 * r); g.add_color_stop_rgb(0, *Q('8FA6D6')); g.add_color_stop_rgb(.52, *Q('E9F1FF')); g.add_color_stop_rgb(.56, *Q('7C88B4')); g.add_color_stop_rgb(1, *Q('C9D6F0')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); disc(c, -r * .35, -1.0 - r * 1.25, r * .20); fillc(c, (1, 1, 1), .85)
def flag8(c, x, y, s, t=0.0, wind=1.0, col='FF5A2E', lean=0.0, a=1.0, seed=0):
    """A flag on a bamboo stick: this way is safe. wind 0 hangs, 1 stands straight out to the right."""
    if a < .01: return
    c.push_group()
    with At(c, x, y, s, lean):
        ln(c, [(0, 0), (0, -1.0)], .050, inkk(), 1, 1); ln(c, [(0, 0), (0, -1.0)], .026, 'E9C98E'); n = 9; top, bot = [], []
        for i in range(n + 1): u = i / n; w = math.sin(u * 6 - t * (6 + 8 * wind) + seed) * .055 * u * (.4 + wind); px = .60 * u * (.35 + .65 * wind); py = -.97 + .42 * u * (1 - wind) + w; top.append((px, py)); bot.append((px * .98, py + .30 - .06 * u))
        c.new_path(); c.move_to(*top[0]); [c.line_to(*p) for p in top[1:]]; [c.line_to(*p) for p in bot[::-1]]; c.close_path(); fs(c, col, .034, max(.55, AMB[0]))
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def mast8(c, x, y, s, t=0.0, lamp=0.0, ice=1.0, lw=.012, who=None):
    """The antenna: a lattice mast with rungs, guy wires and a wire antenna on top. s: its height."""
    with At(c, x, y, s):
        ink = inkk()
        for k in (-1, 1): ln(c, [(0, -.90), (k * .42, 0)], .0045, ink, .8, 1); ln(c, [(0, -.55), (k * .30, 0)], .0040, ink, .8, 1)
        for k in (-1, 1): ln(c, [(k * .055, 0), (k * .020, -.95)], .022, ink, 1, 1)
        for i in range(17): v = i / 17; w = lerp(.055, .020, v); y0 = -.95 * v; y1 = -.95 * (i + 1) / 17; w1 = lerp(.055, .020, (i + 1) / 17); ln(c, [(-w, y0), (w1, y1)], .0085, ink, 1, 1); ln(c, [(w, y0), (-w, y0)], .011, ink, 1, 1)
        for k in (-1, 1): ln(c, [(k * .055, 0), (k * .020, -.95)], .010, 'C9D3EC')
        if who: who(c)
        ln(c, [(0, -.95), (0, -1.06)], .014, ink, 1, 1); [ln(c, [(-.13 + .03 * i, -.985 - .026 * i), (.13 - .03 * i, -.985 - .026 * i)], .013, ink, 1, 1) for i in range(3)]
        if ice > .02: [(sv(c, f'M{px - .008:.3f} {py:.3f} L{px + .008:.3f} {py:.3f} L{px:.3f} {py + .035:.3f} Z'), fl8(c, 'E9F6FF', ice)) for px, py in ((-.10, -.978), (-.05, -.978), (.06, -.978), (.11, -.978), (-.06, -.952), (.05, -.952))]
        if lamp > .02: disc(c, 0, -1.07, .014); fillc(c, rgb('FF4A3A')); glow(c, 0, -1.07, .16, rgb('FF4A3A'), .8 * lamp)
def sign8(c, x, y, s, t=0.0, n=9, words='NORTH', k=9.0, lw=.012, wob=0.0):
    """The signpost with every direction on it. k: how many boards are up."""
    R = random.Random(5); COL = ('FF6438', '2BB5A8', 'FFC23D', 'E8506A', '4F8FE0', '8C6BD0', '6FC48A', 'FF8A5C', 'F2EADA')
    with At(c, x, y, s):
        ink = inkk(); rr(c, -.030, -1.12, .06, 1.13, .012); fs(c, 'C98A5B', lw)
        for i in range(n):
            u = popk(k - i, .8, 2.0)
            if u < .03: continue
            d = 1 if i % 2 == 0 else -1; yy = -1.04 + i * .098; w = .36 + .10 * R.random(); rot = R.uniform(-.12, .12) + wob * .05 * math.sin(t * 9 + i * 2)
            with At(c, d * .01, yy, u, rot, d): sv(c, f'M-.09 -.044 L{w:.3f} -.044 L{w + .065:.3f} 0 L{w:.3f} .044 L-.09 .044 Z'); fs(c, COL[i % 9], lw)
            with At(c, d * .01, yy, u, rot): text(c, words, d * (w / 2 - .03), .026, .070, INK if i % 9 in (2, 8) else PAPER)
def thermo8(c, x, y, s, f, t=0.0, lo=-120, hi=60, label=True, lw=.030):
    """Thermometer on a post, in Fahrenheit."""
    with At(c, x, y, s):
        rr(c, -.24, -1.0, .48, 1.0, .08); fs(c, 'FFF6E4', lw); v = clamp((f - lo) / (hi - lo)); rr(c, -.045, -.90, .09, .70, .045); fs(c, 'DCE6F2', lw * .7); disc(c, 0, -.16, .095); q = mix(rgb('2F7BFF'), rgb('FF4A3A'), clamp((f + 20) / 90)); fs(c, q, lw * .8, 1); h = .70 * v; c.rectangle(-.026, -.20 - h, .052, h + .04); fillc(c, q)
        for i in range(10): yy = -.22 - .70 * i / 9; ln(c, [(.075, yy), (.12 + .03 * (i % 3 == 0), yy)], .012, INK)
        if label: text(c, f'{f:.0f}°' if f > -.5 else f'-{abs(f):.0f}°', 0, .20, .26, PAPER, stroke=.045)
def plane8(c, x, y, s, t=0.0, rot=0.0, spin=1.0, face=1, ice=0.0, who=None, door=0.0, lw=.010):
    """The ski plane, nose to the right. x, y: under its middle, skis on the snow; s: length."""
    with At(c, x, y, s, rot, face):
        ink = inkk()
        for a, b in (((.02, -.16), (.0, -.045)), ((.30, -.15), (.32, -.045))): ln(c, [a, b], .026, ink, 1, 1); ln(c, [a, b], .012, '8C94B4')
        for sx, w in ((-.10, .24), (.24, .17)): sv(c, f'M{sx} -.035 L{sx + w} -.035 C{sx + w + .03} -.04 {sx + w + .045} -.06 {sx + w + .05} -.07 C{sx + w + .05} -.03 {sx + w + .02} -.005 {sx + w - .01} -.005 L{sx} -.005 Z'); fs(c, 'F0483C', lw)
        sv(c, 'M-.36 -.27 L-.47 -.52 L-.385 -.52 L-.25 -.30 Z'); fs(c, 'F0483C', lw); sv(c, 'M-.48 -.30 C-.49 -.33 -.47 -.35 -.44 -.35 L-.27 -.30 L-.30 -.27 Z'); fs(c, 'D9DEEA', lw)
        def body(): sv(c, 'M-.47 -.29 C-.30 -.36 -.05 -.375 .16 -.375 C.28 -.375 .36 -.34 .43 -.27 C.47 -.23 .47 -.18 .42 -.155 C.30 -.12 -.05 -.115 -.18 -.14 C-.30 -.165 -.44 -.24 -.47 -.29 Z')
        body(); fs(c, 'F7F4EC', lw); c.save(); body(); c.clip(); c.rectangle(-.6, -.235, 1.2, .032); fl8(c, 'F0483C'); c.rectangle(-.6, -.195, 1.2, .20); fl8(c, 'C9D0E0', .7); c.restore(); body(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
        for i in range(5): rr(c, -.20 + .075 * i, -.325, .044, .050, .014); fs(c, '2C3E7A', lw * .7)
        sv(c, 'M.215 -.345 L.315 -.325 L.385 -.262 L.225 -.262 Z'); fs(c, '8FC4E8', lw * .8)
        if who: c.save(); sv(c, 'M.215 -.345 L.315 -.325 L.385 -.262 L.225 -.262 Z'); c.clip(); who(c); c.restore()
        sv(c, 'M-.10 -.395 L.20 -.395 C.23 -.395 .23 -.36 .20 -.36 L-.10 -.36 C-.13 -.36 -.13 -.395 -.10 -.395 Z'); fs(c, 'D9DEEA', lw); rr(c, .02, -.43, .22, .075, .034); fs(c, 'F0483C', lw); disc(c, .250, -.392, .020); fs(c, '3C4468', lw * .7)
        if spin > .05: c.save(); c.translate(.262, -.392); c.scale(.16, 1); disc(c, 0, 0, .165); c.restore(); fillc(c, (1, 1, 1), .34); [ln(c, [(.262, -.392), (.262 + .014 * math.cos(t * 40 * spin + a), -.392 + .16 * math.sin(t * 40 * spin + a))], .010, ink, .55, 1) for a in (0, 2.09, 4.19)]
        else: [ln(c, [(.262, -.392), (.262 + .02 * dx, -.392 + dy)], .020, ink, 1, 1) for dx, dy in ((0, -.16), (.5, .10), (-.5, .11))]
        if ice > .02: [(sv(c, f'M{px - .012:.3f} {py:.3f} L{px + .012:.3f} {py:.3f} L{px:.3f} {py + L_ * ice:.3f} Z'), fl8(c, 'DFF1FF')) for px, py, L_ in ((-.06, -.365, .07), (.0, -.365, .10), (.06, -.355, .06), (.12, -.355, .11), (.19, -.36, .07), (-.40, -.27, .06), (-.33, -.25, .08), (.30, -.13, .06), (.262, -.24, .05))]
def chute8(c, x, y, s, t=0.0, open_=1.0, sway=0.0, lw=.018):
    """A striped parachute; x, y: where the lines meet."""
    with At(c, x, y, s, sway):
        o = open_; ink = inkk(); w = .55 * o + .05
        for i in range(7): u = i / 6; ln(c, [(0, 0), (lerp(-w, w, u), -.80 - .06 * math.sin(math.pi * u))], .006, ink, .9, 1)
        def dome(): sv(c, f'M{-w:.3f} -.80 C{-w * 1.02:.3f} -1.20 {-w * .5:.3f} -1.38 0 -1.38 C{w * .5:.3f} -1.38 {w * 1.02:.3f} -1.20 {w:.3f} -.80 C{w * .8:.3f} -.86 {w * .75:.3f} -.86 {w * .6:.3f} -.80 C{w * .4:.3f} -.88 {w * .3:.3f} -.88 {w * .2:.3f} -.80 C{w * .05:.3f} -.88 {-w * .05:.3f} -.88 {-w * .2:.3f} -.80 C{-w * .3:.3f} -.88 {-w * .4:.3f} -.88 {-w * .6:.3f} -.80 C{-w * .75:.3f} -.86 {-w * .8:.3f} -.86 {-w:.3f} -.80 Z')
        dome(); fs(c, 'FF6438', lw); c.save(); dome(); c.clip()
        for a, b in ((-.6, -.2), (.2, .6)): sv(c, f'M{w * a:.3f} -.78 C{w * a * .9:.3f} -1.1 {w * a * .5:.3f} -1.36 0 -1.40 C{w * b * .5:.3f} -1.36 {w * b * .9:.3f} -1.1 {w * b:.3f} -.78 Z'); fl8(c, 'FFF1DC')
        c.restore(); dome(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
