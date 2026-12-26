"""Widescreen set pieces for mountain stories: peaks, pines, log cabin outside and inside, kitchen, guest book, mountain pass with a slide,
snowblower, Ruth from the road crew, a fox who steals food. Use after `import widescreen`."""
from assets import *
from assets import pine as flat_pine

class Look:
    """with Look(c, x, y, zoom, rot): the world point (x, y) sits in the middle of the picture. box: the painted part of the world
    (x0, y0, x1, y1); the camera stops at its edge, so no shot shows the frame before. ROOM_BOX, KITCHEN_BOX, PASS_BOX are ready to use."""
    def __init__(s, c, x=CX, y=H / 2, z=1.0, rot=0.0, dx=0, dy=0, box=None):
        if box: hw, hh = W / 2 / z + 2, (H / 2 + abs(dy)) / z + 2; x = min(max(x, box[0] + hw), box[2] - hw); y = min(max(y, box[1] + hh), box[3] - hh)
        s.c, s.x, s.y, s.z, s.rot, s.dx, s.dy = c, x, y, z, rot, dx, dy
    def __enter__(s): c = s.c; c.save(); c.translate(W / 2 + s.dx, H / 2 + s.dy); c.rotate(s.rot); c.scale(s.z, s.z); c.translate(-s.x, -s.y); return c
    def __exit__(s, *a): s.c.restore()
ROOM_BOX, KITCHEN_BOX, PASS_BOX = (-400, 0, 3000, 1080), (0, 0, 1920, 1080), (0, 0, 2400, 1240)
def lines(c, segs, w, col, a=1.0): [line(c, q, w, col, a) for q in segs]
def grad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, col, *a in stops: g.add_color_stop_rgba(p, *(rgb(col) if isinstance(col, str) else col), a[0] if a else 1)
    c.set_source(g)
_cache = {}; KEEP = 800e6      # bytes of still pictures one process may hold; without a limit L4 grew to 2.4 GB, and two processes draw at the same time
def once(key, w, h, draw, alpha=True):
    """Draw a still picture one time and keep it (the ones not used for the longest time go first when there are too many)."""
    if key in _cache: s = _cache.pop(key); _cache[key] = s; return s
    s, c = surface(w, h, alpha); draw(c); _cache[key] = s
    while len(_cache) > 1 and sum(q.get_stride() * q.get_height() for q in _cache.values()) > KEEP: del _cache[next(iter(_cache))]
    return s

# ---------------- light and weather ----------------
def night(c, a, holes=(), col=(.02, .025, .10)):
    """Darkness over the picture with soft round holes: (x, y, radius, softness)."""
    if a < .01: return
    if not holes: c.set_source_rgba(*col, a); c.paint(); return
    c.push_group(); c.set_source_rgba(*col, a); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r, soft, *k in holes:
        g = cairo.RadialGradient(x, y, r * (1 - soft), x, y, r); q = k[0] if k else 1; g.add_color_stop_rgba(0, 0, 0, 0, q); g.add_color_stop_rgba(.5, 0, 0, 0, .55 * q); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); m = c.pop_group(); c.set_source(m); c.paint()
def flick(t, s=0.0): return .90 + .07 * math.sin(t * 9.1 + s) + .05 * math.sin(t * 17.3 + 2 * s) + .03 * math.sin(t * 31.7 + s)
def flame(c, x, y, s, t, a=1.0, seed=0):
    """A lick of fire. x,y: its foot; s: height."""
    for k, col in ((1, EMBER), (.66, SUN), (.34, rgb('FFF3C4'))):
        c.save(); c.translate(x, y); c.scale(k, k); w = s * .34; j = [s * .10 * math.sin(t * (7 + i) + i * 2 + seed) for i in range(4)]
        c.new_path(); c.move_to(-w, -s * .16); c.curve_to(-w * 1.15, -s * .45, -w * .45 + j[0], -s * .52, -w * .35 + j[1], -s * .80); c.curve_to(-w * .05, -s * .66, w * .02, -s * .75, w * .10 + j[2], -s * (1.02 + .06 * math.sin(t * 11 + seed)))
        c.curve_to(w * .38, -s * .72, w * .55 + j[3], -s * .66, w * .60, -s * .48); c.curve_to(w * .72, -s * .54, w * .80, -s * .56, w * .84, -s * .60); c.curve_to(w * 1.10, -s * .34, w * 1.05, -s * .14, w * .8, 0); c.curve_to(w * .4, s * .05, -w * .6, s * .05, -w, -s * .16); c.close_path(); fillc(c, col, a); c.restore()
def smoke(c, x, y, s, t, a=.8, wind=1.0, col=(.80, .84, .95), n=9):
    for i in range(n):
        v = (t * .32 + i / n) % 1; px = x + wind * s * (.2 + 2.6 * v * v) + s * .10 * math.sin(t * 1.3 + i * 2.1); c.arc(px, y - s * 2.3 * v, s * (.13 + .42 * v), 0, 2 * math.pi); c.set_source_rgba(*col, a * (1 - v) * min(1, v * 8)); c.fill()
def stars(c, w, h, n=220, seed=2, a=1.0):
    R = random.Random(seed)
    for _ in range(n): r = R.choice((1.1, 1.5, 2.0, 2.9)); c.arc(R.uniform(0, w), R.uniform(0, h) ** 1.05, r, 0, 2 * math.pi); c.set_source_rgba(1, .98, .92, a * R.uniform(.25, .95)); c.fill()

TOP = {   # time of day: sky, peaks (lit, shaded, rock), hills, pines, ground
 'dusk':  dict(sky=('1D1E55', '5A3188', 'D9668F', 'FFB98A'), lit='F2B9C4', sha='8E63A6', rock='5C4488', hill='4B377C', pine='231D50', ps='A98BC2', g=('C7A3CC', '58458F')),
 'storm': dict(sky=('10163A', '222F66', '43568F'), lit='7288BF', sha='46598F', rock='2F3F78', hill='26336A', pine='141C46', ps='7F93C9', g=('8295CE', '35447F')),
 'deep':  dict(sky=('070B24', '141D4A', '2C3B72'), lit='52669F', sha='334478', rock='212E5F', hill='1A2452', pine='0D1334', ps='5D70A8', g=('6275B2', '253265')),
 'clear': dict(sky=('050A26', '0E2058', '2F5BA8'), lit='BCD6F7', sha='4A6DAE', rock='2A4A8A', hill='1B3872', pine='0B1C44', ps='8FB2E6', g=('A9C8F2', '3A5CA4')),
 'dawn':  dict(sky=('3A3F90', 'B95C98', 'FF9A68', 'FFE3A0'), lit='FFD9B4', sha='B0699A', rock='7E4C8A', hill='7A4A86', pine='3B2457', ps='F3B7B0', g=('FFDCC6', 'B07FB4')),
 'grey':  dict(sky=('7487B4', 'A3B4D6', 'CFDAEE'), lit='DCE5F6', sha='9FB1D6', rock='8294C0', hill='7F92BF', pine='3C5084', ps='D5E0F5', g=('EEF3FD', 'A9BCE0')),
 'sun':   dict(sky=('2F78D0', '83BDF2', 'E3F3FF'), lit='FFFFFF', sha='9DBEEA', rock='6E95CE', hill='6C93CB', pine='1E4676', ps='EAF4FF', g=('FFFFFF', 'BBD3F2')),
}
def peak(c, ax, ay, wl, wr, by, P, seed=0, snowy=1.0):
    """One mountain: a lit side, a shaded side, rock showing through."""
    R = random.Random(seed); n = 9; mid = [(ax, ay)]
    for i in range(1, n): v = i / (n - 1); mid.append((ax + (wr - wl) * .10 * v + (1 if i % 2 else -1) * (18 + 46 * v) * (wl + wr) / 900, lerp(ay, by, v)))
    def side(sg, w):
        P_ = [(ax, ay)]
        for i in range(1, 8): v = i / 7; P_.append((ax + sg * w * (v ** .92) + R.uniform(-1, 1) * w * .035, lerp(ay, by, v) + (R.uniform(-.03, .03) * (by - ay) if i < 7 else 0)))
        return P_
    l, r = side(-1, wl), side(1, wr); poly(c, r + mid[::-1]); fillc(c, P['sha']); poly(c, l + mid[::-1]); fillc(c, P['lit'])
    for sg, w, col, a in ((-1, wl, P['sha'], .75), (1, wr, P['rock'], .60)):   # ribs of rock
        for i in range(9):
            v = R.uniform(.22, .93); x = ax + sg * w * v * R.uniform(.12, .86); y = lerp(ay, by, v); q = (by - ay) * R.uniform(.05, .13); poly(c, [(x, y - q), (x + sg * q * .42, y + q * .5), (x + sg * q * .12, y + q * .25), (x - sg * q * .10, y + q * .9)]); fillc(c, col, a)
def snow_pine(c, x, y, s, P, seed=0, load=1.0):
    """Pine with snow on its shoulders. x,y: foot; s: height."""
    R = random.Random(seed); col = mix(rgb(P['pine']), rgb(P['hill']), R.uniform(0, .25)); wh = mix(rgb(P['ps']), rgb(P['pine']), R.uniform(0, .18)); c.rectangle(x - s * .022, y - s * .12, s * .044, s * .14); fillc(c, mix(col, INK, .4)); n = 5
    for i in range(n):
        yb = y - s * (.08 + .165 * i); w = s * (.245 - .040 * i) * R.uniform(.92, 1.08); h_ = s * (.30 - .012 * i); tp = yb - h_; lean = R.uniform(-.01, .01) * s
        c.new_path(); c.move_to(x + lean, tp); c.line_to(x + w, yb)
        for j in range(4): a, b = x + w - 2 * w * j / 4, x + w - 2 * w * (j + 1) / 4; c.curve_to(lerp(a, b, .3), yb + s * .030, lerp(a, b, .7), yb + s * .030, b, yb - (s * .004 if j < 3 else 0))
        c.close_path(); fillc(c, col)
        if load > 0:
            c.new_path(); c.move_to(x + lean, tp); c.curve_to(x + w * .35, tp + h_ * .52, x + w * .62, yb - h_ * .20, x + w * .93, yb - s * .012); c.curve_to(x + w * .55, yb - h_ * .16, x + w * .30, tp + h_ * (.50 + .2 * load), x + w * .05, tp + h_ * .62); c.curve_to(x - w * .18, tp + h_ * .80, x - w * .5, yb - h_ * .10, x - w * .93, yb - s * .012); c.curve_to(x - w * .60, yb - h_ * .30, x - w * .30, tp + h_ * .5, x + lean, tp); c.close_path(); fillc(c, wh)
PW, PH = 2300, 1240
def peaks(tod, hz=690, seed=1, kind='range'):
    """Sky, mountains, pine line and an empty snowfield below hz. Blit at (-190, -80) for a picture with room to move."""
    def draw(c):
        P = TOP[tod]; n = len(P['sky']); R = random.Random(seed); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz + 60, PW, PH)
        if tod in ('clear', 'dusk'): stars(c, PW, hz - 120, 300 if tod == 'clear' else 70, a=1 if tod == 'clear' else .5)
        fade = lambda k: {q: '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(P[q]), rgb(P['sky'][-1]), k)) for q in ('lit', 'sha', 'rock')}
        F = fade(.52)
        for i in range(7): x = i * 370 + R.uniform(-90, 90); h_ = R.uniform(190, 330); peak(c, x, hz - h_, h_ * 1.25, h_ * 1.35, hz + 40, F, i + 40 * seed)
        F = fade(.16)
        for i, (fx, fh) in enumerate(((.10, 430), (.36, 300), (.62, 520), (.90, 390))): h_ = fh * R.uniform(.92, 1.06); peak(c, fx * PW + R.uniform(-40, 40), hz - h_, h_ * 1.05, h_ * 1.15, hz + 50, F, i + 90 * seed)
        c.move_to(-10, PH); ph = [R.uniform(0, 6) for _ in range(3)]
        for x in range(-10, PW + 31, 20): u = x / PW; c.line_to(x, hz - 40 - 34 * math.sin(u * 6 + ph[0]) - 18 * math.sin(u * 15 + ph[1]))
        c.line_to(PW + 20, PH); c.close_path(); fillc(c, mix(rgb(P['hill']), rgb(P['sky'][-1]), .18))
        for i in range(74): x = i * PW / 72 + R.uniform(-13, 13); flat_pine(c, x, hz + 16, R.uniform(80, 170), mix(rgb(P['hill']), rgb(P['pine']), R.uniform(.25, .75)), i)
        c.move_to(-10, PH + 10)
        for x in range(-10, PW + 31, 20): c.line_to(x, hz + 8 + 9 * math.sin(x / 190) + 5 * math.sin(x / 71))
        c.line_to(PW + 20, PH + 10); c.close_path(); grad(c, 0, hz, 0, PH, ((0, P['g'][0]), (1, P['g'][1]))); c.fill()
        for i in range(10):
            y = hz + 34 + i * i * 7; c.set_line_cap(cairo.LINE_CAP_ROUND)
            for _ in range(5): x = R.uniform(-100, PW); q = R.uniform(110, 260) * (1 + i * .22); c.move_to(x, y); c.curve_to(x + q * .3, y - 10 - i * 1.6, x + q * .7, y - 8, x + q, y + 4); c.set_source_rgba(1, 1, 1, .10 if tod not in ('grey', 'sun') else .45); c.set_line_width(4 + i * 1.9); c.stroke()
    return once(('peaks', tod, hz, seed), PW, PH, draw, False)
def flakes(c, t, amt=1.0, wind=1.0, near=True, a=1.0):
    """Falling snow in widescreen: calmer than the Shorts blizzard, so it also survives YouTube's compression."""
    if amt <= .01: return
    snow(c, t, wind * .55, .62, .80 * amt * a, (0, 1) if near else (0,), .9)
    if near and amt > .6: snow(c, t, wind * .62, .7, .50 * amt * a, (2,), .9)

# ---------------- the cabin from outside ----------------
def cabin_out(c, x, y, s, t=0.0, lit=1.0, depth=.15, roof=.35, smk=1.0, tod='storm', ice=.5, fire=0.0, door=0.0, wind=1.0, pipe=True, slab=0.0, inside=None, drift=True):
    """Log cabin from the front. x,y: ground under the middle; s: width of the roof. depth: drift height; roof: snow on the roof;
    lit: electric light in the windows; fire: stove glow instead; door: 0 shut .. 1 open; slab: 0..1 how far the roof snow has slid off the right side."""
    P = TOP[tod]; k = s / 1000; dayish = tod in ('grey', 'sun', 'dawn'); dim = .10 if dayish else .42; amb = rgb(P['sky'][1]); q = lambda col, m=1.0: mix(rgb(col) if isinstance(col, str) else col, amb, dim * m); wh = mix((1, 1, 1), rgb(P['g'][0]), .55 if not dayish else .10); ws = mix(rgb(P['g'][1]), wh, .35); lw = 13
    c.save(); c.translate(x, y); c.scale(k, k)
    if pipe:   # stovepipe, its smoke behind the roof snow
        if smk > .02: smoke(c, 238, -850, 120, t, .75 * smk, wind, mix((.86, .88, .96), rgb(P['sky'][-1]), .35))
        rr(c, 212, -830, 56, 360, 6); fill_stroke(c, q('59608A'), lw * .8); rr(c, 198, -862, 84, 34, 12); fill_stroke(c, q('7B83AE'), lw * .8); c.rectangle(222, -826, 12, 330); fillc(c, (1, 1, 1), .18)
    # log walls
    for i in range(6):
        yy = -56 * (i + 1); rr(c, -384, yy, 768, 58, 20); fill_stroke(c, q(('8D5A42', '9A6448', '86543E')[i % 3]), lw * .7); c.rectangle(-360, yy + 9, 720, 8); fillc(c, (1, 1, 1), .10)
    for sx in (-1, 1):
        for i in range(6): c.arc(sx * 384, -56 * i - 28, 29, 0, 2 * math.pi); fill_stroke(c, q('C08A5E'), lw * .7); c.arc(sx * 384, -56 * i - 28, 13, 0, 2 * math.pi); c.set_source_rgb(*q('8D5A42')); c.set_line_width(5); c.stroke()
    # gable
    poly(c, [(-430, -330), (430, -330), (0, -704)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('7B4C3A'), lw * .8)
    for i in range(-7, 8): xx = i * 56; line(c, [(xx, -334), (xx, -704 + abs(xx) * .87 + 14)], 5, q('553128'), .8)
    glass = mix(mix(rgb('26346E'), amb, .3), mix(SUN, rgb('FFE9B0'), .25), max(lit, .0)); glass = mix(glass, EMBER, .55 * fire * (1 - lit)); g_ = max(lit, .62 * fire)
    if g_ > .03: glow(c, 172, -188, 330, SUN if lit > .3 else EMBER, .55 * g_); glow(c, 0, -470, 210, SUN, .45 * lit)
    c.arc(0, -470, 56, 0, 2 * math.pi); fill_stroke(c, mix(rgb('26346E'), SUN, lit), lw); lines(c, [[(-54, -470), (54, -470)], [(0, -524), (0, -416)]], 10, INK)
    # window
    rr(c, 62, -278, 220, 172, 12); fill_stroke(c, q('5E382E'), lw); c.rectangle(80, -260, 184, 136); c.set_source_rgb(*glass); c.fill()
    if inside: c.save(); c.rectangle(80, -260, 184, 136); c.clip(); inside(c); c.restore()
    for sx in (0, 1): c.new_path(); x0 = 80 if sx == 0 else 264; d = 1 if sx == 0 else -1; c.move_to(x0, -260); c.line_to(x0 + d * 52, -260); c.curve_to(x0 + d * 46, -210, x0 + d * 20, -180, x0, -160); c.close_path(); fillc(c, q('C9463C', .8), .95)
    lines(c, [[(172, -260), (172, -124)], [(80, -194), (264, -194)]], 11, INK); c.rectangle(80, -260, 184, 136); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); rr(c, 50, -112, 244, 26, 8); fill_stroke(c, wh, lw * .7)
    # door
    rr(c, -262, -300, 176, 300, 10); fill_stroke(c, q('4A2B2A'), lw)
    if door > .02:
        c.rectangle(-248, -286, 148, 286); c.set_source_rgb(*mix(rgb('1A1840'), mix(SUN, EMBER, .5), max(.25, g_))); c.fill(); glow(c, -174, -140, 260, SUN, .5 * max(g_, .2))
    w = 148 * (1 - .82 * door); c.rectangle(-248, -286, w, 286); fill_stroke(c, q('B5573C'), lw * .7)
    for i in range(1, 4): line(c, [(-248 + w * i / 4, -280), (-248 + w * i / 4, -6)], 5, q('7E3526'), .9)
    if door < .3: rr(c, -204, -250, 60, 60, 8); fill_stroke(c, glass, 8); c.arc(-118, -140, 9, 0, 2 * math.pi); fill_stroke(c, q('F0C05A'), 5)
    rr(c, -276, -14, 206, 26, 6); fill_stroke(c, q('7B4C3A'), lw * .7)
    # roof boards, then the snow on them
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    poly(c, [(0, -748), (512, -302), (512, -250), (0, -694), (-512, -250), (-512, -302)]); fill_stroke(c, q('5B3530'), lw)
    if roof > .01:
        h_ = 26 + 150 * roof; R = random.Random(3)
        def slope(sg, h_, x0=0.0, x1=1.0):   # snow lying on one side of the roof
            n = 12; top = []; bot = []
            for i in range(n + 1): v = lerp(x0, x1, i / n); bx = sg * 520 * v; by = -752 + 452 * v; top.append((bx + sg * 6 * (v > .95), by - h_ * (.88 + .16 * math.sin(v * 9 + sg)) * (1 if v < .93 else .72))); bot.append((bx, by + 9 + 12 * math.sin(v * 21 + sg)))
            return top, bot
        lt, lb = slope(-1, h_); rt, rb = slope(1, h_); g = lambda: grad(c, 0, -900, 0, -250, ((0, wh), (1, mix(wh, ws, .55))))
        if slab < .01:
            pts = lt[::-1] + rt[1:] + rb[::-1] + lb[1:]; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); g(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        else:
            pts = lt[::-1] + [(26, -752 - h_ * .8), (30, -742)] + lb; poly(c, pts); g(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); rt, rb = slope(1, 24); poly(c, rt + rb[::-1]); g(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
            if slab < 1: d = slab ** 2 * 900; rt, rb = slope(1, h_); c.save(); c.translate(d * .75, d * .66 + 300 * max(0, slab - .5)); poly(c, rt + rb[::-1]); g(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()
    if ice > .02:
        R = random.Random(9)
        for sg in (-1, 1):
            if sg > 0 and slab > .05: continue
            for i in range(9): v = .42 + .055 * i; bx = sg * 512 * v / .90 if v < .90 else sg * 512; by = -742 + 446 * v / .90 + 46; q_ = R.uniform(24, 74) * ice; poly(c, [(bx - 8, by), (bx + 8, by), (bx, by + q_)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('D9F0FF'), amb, dim * .5), 4)
    if drift and depth > .005: drifts(c, depth, wh, ws, lw)
    c.restore()
def drifts(c, depth, wh, ws, lw=13, clear=False):
    """Snow against the front wall, in cabin units. The door stays the lowest point."""
    h_ = 26 + 380 * depth; pts = [(-640, 30), (-600, -h_ * .20), (-500, -h_ * .62), (-410, -h_ * .92), (-330, -h_ * .72), (-262, -h_ * .40), (-174, -h_ * .30), (-96, -h_ * .46), (-10, -h_ * .82), (110, -h_ * 1.0), (250, -h_ * 1.04), (370, -h_ * .96), (470, -h_ * .62), (580, -h_ * .22), (660, 30)]
    c.new_path(); c.move_to(*pts[0])
    for (ax, ay), (bx, by) in zip(pts, pts[1:]): c.curve_to(lerp(ax, bx, .5), ay, lerp(ax, bx, .5), by, bx, by)
    c.curve_to(640, 90, 400, 120, 0, 124); c.curve_to(-400, 120, -640, 90, -640, 30); c.close_path(); grad(c, 0, -h_, 0, 118, ((0, wh), (h_ / (h_ + 118) * .92, mix(wh, ws, .8)), (1, ws, 0))); c.fill()
    c.new_path(); c.move_to(*pts[1])
    for (ax, ay), (bx, by) in zip(pts[1:-1], pts[2:-1]): c.curve_to(lerp(ax, bx, .5), ay, lerp(ax, bx, .5), by, bx, by)
    c.set_source_rgba(*INK, .55); c.set_line_width(lw * .55); c.stroke()

# ---------------- the fox ----------------
FOX, FOX_D, FOX_W = rgb('FF7F3A'), rgb('C9511F'), rgb('FFF3E2')
def fox(c, x, y, s, t=0.0, face=1, look=(0, 0), sausage=0.0, sit=1.0, blink=0.0, smug=0.0, ears=0.0, dim=0.0, tail=1.0, sad=0.0):
    """Sitting fox, a little pleased with itself. x,y: ground; s: height; sausage: how many links hang out of its mouth."""
    q = lambda col: mix(col, rgb('1C2A60'), dim); lw = .036; fs = lambda col, k=1.0: fill_stroke(c, q(col), lw * k)
    c.save(); c.translate(x, y); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); w = .05 * math.sin(t * 2.4) * tail
    c.new_path(); c.move_to(-.16, -.06); c.curve_to(-.50, .02, -.74, -.16, -.70 + w, -.44); c.curve_to(-.68 + w, -.62, -.54 + w, -.70, -.46 + w, -.66); c.curve_to(-.52, -.50, -.40, -.34, -.16, -.30); c.close_path(); fs(FOX)
    c.new_path(); c.move_to(-.703 + w, -.42); c.curve_to(-.68 + w, -.62, -.54 + w, -.70, -.46 + w, -.66); c.curve_to(-.50 + w, -.56, -.50 + w, -.50, -.47 + w, -.44); c.curve_to(-.54 + w, -.47, -.62 + w, -.46, -.703 + w, -.42); c.close_path(); fs(FOX_W, .8)
    c.new_path(); c.move_to(-.22, 0); c.curve_to(-.30, -.20, -.20, -.44, 0, -.54); c.curve_to(.16, -.46, .20, -.24, .17, 0); c.close_path(); fs(FOX); c.new_path(); c.move_to(.02, -.48); c.curve_to(.16, -.40, .17, -.20, .12, -.08); c.curve_to(.04, -.12, -.02, -.28, .02, -.48); c.close_path(); fillc(c, q(FOX_W))
    for lx in (.01, .13): line(c, [(lx, -.20), (lx + .01, -.035)], .115, INK); line(c, [(lx, -.20), (lx + .01, -.035)], .070, q(mix(FOX_D, INK, .55))); oval(c, lx + .03, -.02, .065, .036); fs(mix(FOX_D, INK, .6), .7)
    hx, hy = .06 + look[0] * .02, -.70 + look[1] * .02
    c.save(); c.translate(hx, hy); c.rotate(.04 * math.sin(t * 1.3))
    for k in (-1, 1): e = .06 * ears; poly(c, [(k * .22, -.02), (k * (.255 + e), -.33 + e * 1.4), (k * .05, -.17)]); fs(FOX); poly(c, [(k * .19, -.08), (k * (.225 + e), -.25 + e), (k * .10, -.15)]); fillc(c, q(mix(FOX_D, INK, .45)))
    c.new_path(); c.move_to(0, -.20); c.curve_to(.20, -.20, .29, -.06, .27, .05); c.curve_to(.18, .10, .09, .15, .055, .22); c.curve_to(.03, .26, -.03, .26, -.055, .22); c.curve_to(-.09, .15, -.18, .10, -.27, .05); c.curve_to(-.29, -.06, -.20, -.20, 0, -.20); c.close_path(); fs(FOX)
    for k in (-1, 1): c.new_path(); c.move_to(k * .265, .045); c.curve_to(k * .18, .01, k * .08, .05, k * .012, .10); c.line_to(k * .012, .235); c.curve_to(k * .06, .22, k * .08, .15, k * .265, .045); c.close_path(); fillc(c, q(FOX_W))
    oval(c, 0, .205, .044, .032); fillc(c, INK)
    for k in (-1, 1):
        ex, ey = k * .118 + look[0] * .014, .005 + look[1] * .012
        if blink > .5: c.arc(ex, ey - .01, .04, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
        else:
            oval(c, ex, ey, .034, .046); fillc(c, INK); c.arc(ex + .012, ey - .018, .013, 0, 2 * math.pi); fillc(c, (1, 1, 1))
            if smug > .1: c.rectangle(ex - .055, ey - .06, .11, .045 * smug + .012); fillc(c, q(FOX)); line(c, [(ex - .05, ey - .012 * k - .008), (ex + .05, ey + .012 * k - .008)], lw * .6, INK)
    if sad > .02: [line(c, [(k * .175, -.045 + .012 * (1 - sad)), (k * .075, -.045 - .055 * sad)], lw * .9, INK) for k in (-1, 1)]
    if sausage > 0:
        n = int(math.ceil(sausage)); px, py = .02, .235
        for i in range(n): a = .55 + .35 * math.sin(i * 1.4 + t * 1.8); nx, ny = px + .15 * math.cos(a) * (1 if i % 2 == 0 else -.4), py + .13; sausage_link(c, (px + nx) / 2, (py + ny) / 2, .17, math.atan2(ny - py, nx - px), .024, dim); px, py = nx, ny
    c.restore(); c.restore()
def sausage_link(c, x, y, L_, rot=0.0, lw=5, dim=0.0, cook=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); col = mix(mix(rgb('E0705C'), rgb('A8472E'), cook), rgb('1C2A60'), dim); rr(c, -L_ / 2, -L_ * .19, L_, L_ * .38, L_ * .19); fill_stroke(c, col, lw); rr(c, -L_ * .32, -L_ * .12, L_ * .5, L_ * .08, L_ * .04); c.set_source_rgba(1, 1, 1, .45); c.fill()
    for k in (-1, 1): c.arc(k * L_ * .52, 0, L_ * .055, 0, 2 * math.pi); fillc(c, INK)
    c.restore()

# ---------------- the cabin inside: one long room, 3000 x 1080 with 400 more on the left. Door 270, window 960, stove 1440, shelf 1920, bedroom door 2290 ----------------
RW, FL = 3000, 800     # room width, floor line
LOG = ('9B6246', 'A76C4C', '925A40')
def logwall(c, w, y0, y1, step=78, cols=LOG, seed=1):
    R = random.Random(seed); n = int((y1 - y0) / step) + 1
    for i in range(n):
        y = y1 - (i + 1) * step; c.rectangle(-420, y, w + 440, step); fillc(c, cols[i % len(cols)]); c.rectangle(-420, y, w + 440, 13); fillc(c, (1, 1, 1), .09); c.rectangle(-420, y + step - 17, w + 440, 17); fillc(c, '4A2630', .34); line(c, [(-420, y + step), (w + 20, y + step)], 6, rgb('3A1D2E'), .95)
        for _ in range(int(w / 330)): x = R.uniform(0, w); q = R.uniform(60, 190); yy = y + R.uniform(20, step - 26); line(c, [(x, yy), (x + q, yy + R.uniform(-3, 3))], 3, rgb('5E3530'), .42)
        for _ in range(int(w / 900)): x = R.uniform(0, w); oval(c, x, y + step * .5, 13, 9); fillc(c, '6B3C33', .75); oval(c, x, y + step * .5, 6, 4); fillc(c, '4A2630', .8)
def planks(c, w, y0, y1, col='7B4B42', vx=None, seed=3):
    grad(c, 0, y0, 0, y1, ((0, mix(rgb(col), INK, .30)), (1, rgb(col)))); c.rectangle(-420, y0, w + 440, y1 - y0); c.fill(); n = int(w / 150); vx = w / 2 if vx is None else vx
    for i in range(-n, 2 * n): x = i * 150; line(c, [(x, y0), (vx + (x - vx) * 1.55, y1)], 5, rgb('3A1D2E'), .6)
    R = random.Random(seed)
    for i in range(int(w / 60)): x = R.uniform(0, w); y = lerp(y0, y1, R.random() ** 1.5); line(c, [(x, y), (vx + (x - vx) * 1.02 + 4, y + 9)], 4, rgb('3A1D2E'), .35)
    line(c, [(-420, y0), (w + 20, y0)], 12, INK)
def bundle(c, x, y, s, wob=0.0, col=0.0, tag=True):
    """Four split logs tied with red string. x,y: middle of its foot; s: width."""
    c.save(); c.translate(x, y); c.rotate(wob); c.scale(s / 200, s / 200); lw = 9
    for dx, dy, r in ((-48, -38, 45), (48, -38, 45), (-46, -112, 42), (47, -112, 42), (0, -80, 34)): c.arc(dx, dy, r, 0, 2 * math.pi); fill_stroke(c, mix(rgb('E9B77F'), INK, col), lw); c.arc(dx, dy, r * .58, 0, 2 * math.pi); c.set_source_rgb(*mix(rgb('B5794E'), INK, col)); c.set_line_width(5); c.stroke(); c.arc(dx, dy, r * .20, 0, 2 * math.pi); fillc(c, mix(rgb('B5794E'), INK, col)); c.arc(dx, dy, r - 3, 0, 2 * math.pi); c.set_source_rgb(*mix(rgb('7A4A34'), INK, col)); c.set_line_width(8); c.stroke()
    for w, q in ((22, INK), (11, mix(rgb('E8354A'), INK, col))): c.new_path(); c.move_to(-94, -70); c.curve_to(-50, -96, 50, -58, 95, -84); c.set_line_width(w); c.set_source_rgb(*q); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if tag:
        for k in (-1, 1): c.new_path(); c.move_to(0, -77); c.curve_to(k * 18, -112, k * 46, -104, k * 38, -84); c.curve_to(k * 30, -70, k * 12, -72, 0, -77); c.close_path(); fill_stroke(c, mix(rgb('E8354A'), INK, col), 6)
    c.restore()
def curtain(c, x0, x1, y0, y1, side, col='C9463C'):
    c.new_path(); c.move_to(x0, y0); c.line_to(x1, y0); a, b = (x0, x1) if side < 0 else (x1, x0); c.new_path(); c.move_to(a, y0); c.line_to(b, y0); c.curve_to(b, lerp(y0, y1, .5), lerp(a, b, .55), lerp(y0, y1, .62), lerp(a, b, .40), lerp(y0, y1, .70)); c.curve_to(lerp(a, b, .62), lerp(y0, y1, .82), lerp(a, b, .66), y1, lerp(a, b, .70), y1); c.line_to(a, y1); c.close_path(); fill_stroke(c, rgb(col), 9)
    for q in (.2, .42, .62): line(c, [(lerp(a, b, q), y0 + 8), (lerp(a, b, q * .7), lerp(y0, y1, .60))], 5, mix(rgb(col), INK, .4), .8)
    rr(c, min(a, lerp(a, b, .46)) - 4, lerp(y0, y1, .68), abs(b - a) * .46 + 8, 15, 6); fill_stroke(c, SUN, 5)
def stove_body(c, x, y, s, fire=1.0, t=0.0, door=0.0, logs=1.0, ember=0.0):
    """Black iron stove. x,y: floor under the middle; s: width in px of the box. door: 0 shut .. 1 open."""
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); lw = 11; iron, dk = rgb('474C74'), rgb('2B2E52')
    for lx in (-112, 112): poly(c, [(lx - 20, -70), (lx + 20, -70), (lx + 12 + (6 if lx > 0 else -6), 0), (lx - 12 + (6 if lx > 0 else -6), 0)]); fill_stroke(c, dk, lw * .8)
    rr(c, -150, -330, 300, 275, 26); fill_stroke(c, iron, lw); rr(c, -172, -352, 344, 38, 14); fill_stroke(c, mix(iron, (1, 1, 1), .12), lw); rr(c, -160, -78, 320, 30, 10); fill_stroke(c, mix(iron, (1, 1, 1), .06), lw)
    # the fire box
    c.save(); rr(c, -104, -288, 208, 168, 20); c.clip(); grad(c, 0, -290, 0, -120, ((0, mix(rgb('120F24'), rgb('5A1E1E'), fire)), (1, mix(rgb('1A1430'), rgb('B4431E'), fire)))); c.paint()
    if ember > .02: glow(c, 0, -128, 130, EMBER, .7 * ember * flick(t))
    if logs > .02:
        for lx, r in ((-46, -.12), (44, .10), (0, .02)): c.save(); c.translate(lx, -140 - (26 if lx == 0 else 0)); c.rotate(r); rr(c, -52, -15, 104, 30, 14); fill_stroke(c, mix(rgb('7A4A34'), rgb('2A1A24'), .3), 6); c.restore()
    if fire > .03:
        glow(c, 0, -170, 190, SUN, .8 * fire)
        for i, (fx, h_) in enumerate(((-54, 92), (50, 100), (0, 132), (-24, 74), (28, 80))): flame(c, fx, -134, h_ * (.35 + .65 * fire) * (.92 + .1 * math.sin(t * 6 + i * 2)), t + i * .37, 1, i)
    if ember > .02 or (fire > 0 and fire < .35):
        R = random.Random(4)
        for i in range(16): c.arc(R.uniform(-80, 80), R.uniform(-140, -126), R.uniform(3, 9), 0, 2 * math.pi); fillc(c, mix(EMBER, SUN, .5 + .5 * math.sin(t * 3 + i)), .9 * max(ember, fire * 2))
    c.restore()
    if door < .5:
        rr(c, -104, -288, 208, 168, 20); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*mix(iron, (1, 1, 1), .18)); c.set_line_width(9); c.stroke(); lines(c, [[(-34, -284), (-34, -124)], [(34, -284), (34, -124)]], 9, INK)
        c.arc(126, -204, 13, 0, 2 * math.pi); fill_stroke(c, rgb('C9D0EE'), 6); poly(c, [(-94, -276), (-60, -276), (-90, -190)]); fillc(c, (1, 1, 1), .16)
    else:
        rr(c, -104, -288, 208, 168, 20); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); poly(c, [(-106, -290), (-176, -312), (-176, -100), (-106, -118)]); fill_stroke(c, mix(iron, (1, 1, 1), .10), lw * .9)
    if fire > .05: glow(c, 0, -200, 330, SUN, .34 * fire * flick(t))
    c.restore()
def fridge(c, x, y, s, open_=0.0, on=1.0, t=0.0, wob=0.0):
    """Round old fridge, freezer on top. x,y: floor; s: height."""
    c.save(); c.translate(x, y); c.rotate(wob); c.scale(s / 600, s / 600); lw = 12; M_ = rgb('8FD6C4'); rr(c, -150, -600, 300, 590, 54); fill_stroke(c, M_, lw); rr(c, -128, -20, 40, 24, 6); fill_stroke(c, INK, 4); rr(c, 88, -20, 40, 24, 6); fill_stroke(c, INK, 4)
    c.save(); rr(c, -150, -600, 300, 590, 54); c.clip(); c.rectangle(84, -600, 70, 590); fillc(c, mix(M_, INK, .22), .9); c.rectangle(-140, -600, 22, 590); fillc(c, (1, 1, 1), .4); c.restore(); line(c, [(-146, -418), (146, -418)], 12, INK)
    for yy, h_ in ((-560, 100), (-380, 150)): rr(c, 92, yy, 24, h_, 12); fill_stroke(c, rgb('F2F5FF'), 8)
    rr(c, -106, -540, 96, 40, 8); fill_stroke(c, mix(rgb('59608A'), rgb('FFE08A'), on), 6); text(c, 'KOLD', -58, -510, 28, INK)
    c.restore()
def lamp(c, x, y, s, on=1.0, sw=0.0):
    """Hanging lamp; y is the ceiling."""
    c.save(); c.translate(x, y); c.rotate(sw); c.scale(s, s); line(c, [(0, 0), (0, 120)], 9, INK)
    if on > .02: glow(c, 0, 190, 330, SUN_L, .55 * on)
    c.new_path(); c.move_to(-92, 190); c.curve_to(-80, 130, -34, 116, 0, 114); c.curve_to(34, 116, 80, 130, 92, 190); c.close_path(); fill_stroke(c, rgb('C9463C'), 11); c.arc(0, 196, 28, 0, math.pi); c.close_path(); fill_stroke(c, mix(rgb('6A6F9A'), rgb('FFF6D0'), on), 8); c.restore()
def radio(c, x, y, s, on=1.0, t=0.0, big=False):
    """Little battery radio. x,y: foot; s: width."""
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); line(c, [(96, -186), (150, -330)], 11, INK); line(c, [(97, -190), (149, -328)], 4, rgb('C9D0EE')); c.arc(150, -332, 9, 0, 2 * math.pi); fillc(c, INK)
    c.new_path(); c.arc(0, -190, 62, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); rr(c, -150, -190, 300, 190, 26); fill_stroke(c, rgb('E8553F'), 12); rr(c, -128, -168, 126, 146, 16); fill_stroke(c, rgb('5A2436'), 8)
    for i in range(5): line(c, [(-110, -146 + i * 26), (-20, -146 + i * 26)], 9, rgb('E9A08F'), .9)
    rr(c, 18, -168, 112, 54, 10); fill_stroke(c, mix(rgb('3A3F62'), rgb('FFE9A8'), on), 8)
    if on > .02: glow(c, 74, -141, 130, SUN_L, .55 * on)
    nx = 74 + 34 * math.sin(t * .9); line(c, [(nx, -160), (nx, -122)], 7, rgb('D4202F'))
    for kx in (46, 104): c.arc(kx, -62, 27, 0, 2 * math.pi); fill_stroke(c, PAPER, 9); line(c, [(kx, -62), (kx + 14, -78)], 7, INK)
    if on > .3:
        for i in range(3): v = (t * .9 + i / 3) % 1; c.new_path(); c.arc(-66, -95, 60 + 130 * v, math.pi * .80, math.pi * 1.20); c.set_source_rgba(1, .95, .75, .7 * (1 - v)); c.set_line_width(9); c.stroke()
    c.restore()
def book(c, x, y, s, rot=0.0):
    """The guest book, shut, standing or lying. x,y: middle; s: height."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 300, s / 300); rr(c, -104, -146, 222, 292, 14); fill_stroke(c, PAPER, 9); [line(c, [(110, -130 + i * 24), (110, -118 + i * 24)], 5, rgb('C9B79A')) for i in range(11)]; rr(c, -118, -150, 216, 300, 18); fill_stroke(c, rgb('2F7F78'), 12); c.rectangle(-98, -146, 24, 292); fillc(c, INK, .28)
    rr(c, -58, -100, 134, 78, 10); fill_stroke(c, SUN_L, 7); text(c, 'GUEST', 9, -66, 34, INK); text(c, 'BOOK', 9, -34, 34, INK); c.save(); c.translate(10, 78); c.arc(0, 0, 26, math.pi, 2 * math.pi); c.close_path(); fillc(c, SUN); [line(c, [(math.sin(a) * 36, -math.cos(a) * 36), (math.sin(a) * 50, -math.cos(a) * 50)], 7, SUN) for a in (-1.1, -.55, 0, .55, 1.1)]; line(c, [(-52, 8), (52, 8)], 7, SUN); c.restore(); c.restore()
def table(c, x, y, s, dark=0.0):
    """The painted table. x,y: floor under the middle; s: width."""
    c.save(); c.translate(x, y); c.scale(s / 400, s / 400); col = mix(rgb('4C8BE8'), INK, dark)
    for lx in (-160, 160): rr(c, lx - 17, -190, 34, 190, 8); fill_stroke(c, mix(col, INK, .18), 11)
    rr(c, -205, -226, 410, 44, 14); fill_stroke(c, col, 12); rr(c, -170, -184, 340, 34, 6); fill_stroke(c, mix(col, INK, .12), 9)
    for i in range(7): xx = -150 + i * 50; c.save(); c.translate(xx, -167); [(oval(c, 9 * math.cos(a), 6 * math.sin(a), 5, 4), fillc(c, SUN_L)) for a in (0, 1.6, 3.1, 4.7)]; c.arc(0, 0, 4, 0, 2 * math.pi); fillc(c, EMBER); c.restore()
    c.restore()
def chair(c, x, y, s, col='4C8BE8', face=1):
    c.save(); c.translate(x, y); c.scale(face * s / 300, s / 300); q = rgb(col)
    for lx in (-62, 62): rr(c, lx - 13, -130, 26, 130, 7); fill_stroke(c, mix(q, INK, .2), 10)
    rr(c, -72, -300, 26, 190, 9); fill_stroke(c, q, 10); [(rr(c, -60, -286 + i * 50, 16, 26, 6), fill_stroke(c, mix(q, (1, 1, 1), .1), 7)) for i in range(0)]; rr(c, -84, -150, 168, 32, 11); fill_stroke(c, q, 11); c.restore()
def wall_door(c, x, y, w, h, col='B5573C', towel=False, planks_=4, knob=1):
    rr(c, x - 26, y - h - 26, w + 52, h + 26, 10); fill_stroke(c, rgb('6B3C33'), 13); c.rectangle(x, y - h, w, h); fill_stroke(c, rgb(col), 12)
    for i in range(1, planks_): line(c, [(x + w * i / planks_, y - h + 8), (x + w * i / planks_, y - 8)], 6, mix(rgb(col), INK, .45), .9)
    for yy in (.18, .80): rr(c, x - 6 if knob > 0 else x + w - w * .42, y - h * (1 - yy) - 13, w * .44, 26, 9); fill_stroke(c, rgb('3A3F62'), 7)
    kx = x + w * (.86 if knob > 0 else .14); c.arc(kx, y - h * .47, 15, 0, 2 * math.pi); fill_stroke(c, rgb('F0C05A'), 8)
    if towel: c.new_path(); c.move_to(x - 40, y + 14); c.curve_to(x - 46, y - 40, x + 30, y - 46, x + w * .3, y - 34); c.curve_to(x + w * .5, y - 54, x + w * .7, y - 30, x + w + 20, y - 40); c.curve_to(x + w + 56, y - 34, x + w + 50, y + 12, x + w + 30, y + 14); c.close_path(); fill_stroke(c, rgb('F2B8C6'), 11); lines(c, [[(x + w * q, y - 30), (x + w * q + 14, y + 6)] for q in (.12, .34, .56, .78, .95)], 9, rgb('E8354A'), .9)
def room_base(c, lamp_=1, blanket=0, towels=0, tbl=1, coats=3, bk=1, rad=1, table_items=1):
    logwall(c, RW, -80, FL, 88); planks(c, RW, FL, 1080, vx=1440)
    for x in (-60, 610, 1700, 2090, 2560): rr(c, x - 25, -40, 50, FL + 40, 8); fill_stroke(c, rgb('7A4838'), 11); c.rectangle(x - 17, 0, 10, FL); fillc(c, (1, 1, 1), .13)     # posts
    wall_door(c, 140, FL, 262, 540, 'B5573C'); rr(c, 215, FL - 480, 110, 110, 12); fill_stroke(c, rgb('26346E'), 11); lines(c, [[(270, FL - 478), (270, FL - 372)], [(217, FL - 425), (323, FL - 425)]], 8, INK)
    rr(c, 440, 372, 150, 26, 8); fill_stroke(c, rgb('5E382E'), 9)     # coat pegs
    for i, col in enumerate(('E8354A', '39A96B', 'F0A53A')[:coats]): x = 462 + i * 52; c.new_path(); c.move_to(x - 8, 388); c.curve_to(x - 40, 420, x - 44, 520, x - 38, 600); c.line_to(x + 38, 600); c.curve_to(x + 44, 520, x + 40, 420, x + 8, 388); c.close_path(); fill_stroke(c, rgb(col), 9); line(c, [(x, 420), (x, 592)], 5, INK, .6)
    # stone wall behind the stove, pipe
    R = random.Random(8); rr(c, 1232, 250, 416, FL - 250, 18); fill_stroke(c, rgb('6E759F'), 13); c.save(); rr(c, 1238, 256, 404, FL - 262, 14); c.clip()
    for j in range(8):
        x = 1225 - (j % 2) * 50
        while x < 1660: w = R.uniform(80, 130); rr(c, x + 4, 254 + j * 70, w - 8, 62, 16); fillc(c, mix(rgb('7C84B0'), rgb('5C628F'), R.random())); x += w
    c.restore(); rr(c, 1200, FL - 26, 480, 48, 12); fill_stroke(c, rgb('838BB8'), 12)
    rr(c, 1412, -60, 56, 560, 6); fill_stroke(c, rgb('3F4469'), 11); c.rectangle(1424, -40, 11, 520); fillc(c, (1, 1, 1), .22); rr(c, 1398, 330, 84, 24, 8); fill_stroke(c, rgb('5A608C'), 9)
    # shelf: radio, book, mugs, fish on the wall
    c.save(); c.translate(1905, 210); c.new_path(); c.move_to(-110, 0); c.curve_to(-60, -56, 50, -50, 96, -6); c.line_to(140, -40); c.line_to(132, 44); c.line_to(96, 8); c.curve_to(50, 50, -60, 52, -110, 0); c.close_path(); fill_stroke(c, rgb('6FC3D8'), 10); c.arc(-68, -8, 9, 0, 2 * math.pi); fillc(c, INK); c.arc(-108, 6, 26, -.6, .4); c.set_line_width(6); c.set_source_rgb(*INK); c.stroke(); rr(c, -62, 62, 130, 30, 6); fill_stroke(c, SUN_L, 7); text(c, 'BIG BOB', 3, 86, 24, INK); c.restore()
    for yy in (430, 600, 770): rr(c, 1745, yy, 320, 24, 6); fill_stroke(c, rgb('5E382E'), 10)
    for sx in (1745, 2041): rr(c, sx, 330, 24, 462, 6); fill_stroke(c, rgb('6B3F32'), 10)
    x = 1782
    for i, (w, h_, col) in enumerate(((26, 116, 'E8354A'), (34, 100, 'F0C05A'), (24, 122, '4C8BE8'), (30, 108, '39A96B'), (22, 92, 'E9E2F5'), (36, 118, 'C25BB4'))): c.rectangle(x, 600 - h_ - 2, w, h_); fill_stroke(c, rgb(col), 8); x += w + 3
    for i, col in enumerate(('E8354A', 'FFF6E9', '4C8BE8')): mx = 1800 + i * 62; rr(c, mx - 20, 722, 40, 44, 8); fill_stroke(c, rgb(col), 7); c.arc(mx + 22, 744, 11, -1.4, 1.4); c.set_line_width(7); c.set_source_rgb(*INK); c.stroke()
    lantern(c, 2004, 742, 74, 0)
    if rad: radio(c, 1846, 428, 136, 0)
    if bk: book(c, 1982, 372, 108)
    wall_door(c, 2190, FL, 230, 520, '8E6A9E', towels, 3, -1)
    # window: a hole, the frame round it
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(812, 268, 300, 300); c.fill(); c.restore(); c.rectangle(812, 268, 300, 300); c.set_source_rgb(*INK); c.set_line_width(46); c.stroke_preserve(); c.set_source_rgb(*rgb('6B3C33')); c.set_line_width(24); c.stroke(); lines(c, [[(962, 268), (962, 568)], [(812, 418), (1112, 418)]], 20, INK); lines(c, [[(962, 268), (962, 568)], [(812, 418), (1112, 418)]], 8, rgb('6B3C33'))
    rr(c, 772, 584, 380, 34, 8); fill_stroke(c, rgb('7A4838'), 11); line(c, [(752, 236), (1172, 236)], 15, INK); line(c, [(752, 236), (1172, 236)], 6, rgb('C08A5E'))
    if blanket: c.new_path(); c.move_to(768, 230); c.line_to(1158, 230); c.curve_to(1166, 380, 1152, 540, 1162, 640); c.curve_to(1080, 622, 1020, 650, 960, 634); c.curve_to(900, 622, 840, 648, 762, 634); c.curve_to(772, 500, 760, 360, 768, 230); c.close_path(); fill_stroke(c, rgb('3E5FB8'), 13); [line(c, [(772, 300 + i * 76), (1156, 300 + i * 76)], 15, (SUN, EMBER, PAPER, SUN, EMBER)[i], .95) for i in range(5)]; [line(c, [(840 + i * 78, 240), (838 + i * 78, 626)], 5, INK, .28) for i in range(4)]
    else: curtain(c, 792, 890, 244, 590, -1); curtain(c, 1034, 1132, 244, 590, 1)
    # ceiling beams
    c.rectangle(-420, -80, RW + 440, 150); fillc(c, '5A3231'); line(c, [(-420, 70), (RW + 20, 70)], 12, INK)
    for x in (-300, 330, 1190, 1960, 2680): rr(c, x - 44, -60, 88, 152, 10); fill_stroke(c, rgb('8D5A42'), 12)
    oval(c, 1440, 912, 420, 74); fill_stroke(c, rgb('B23A4C'), 11); oval(c, 1440, 912, 330, 54); c.set_source_rgb(*SUN_L); c.set_line_width(11); c.stroke(); oval(c, 1440, 912, 210, 33); c.set_source_rgb(*rgb('F2B8C6')); c.set_line_width(9); c.stroke()
    if tbl: chair(c, 790, 905, 290); table(c, 990, 930, 430)
def room(c, t, tod='storm', lamp_=1.0, fire=1.0, bundles=4, blanket=False, towels=False, tbl=True, coats=3, bk=True, dark=None, logs=1.0, ember=0.0, burying=0.0, snowing=1.0, actors=None, front=None, sdoor=0.0, crate=True, stove_t=None, holes=()):
    """The main room at time t. actors(c) are drawn in front of the stove but under the darkness; front(c) on top of everything. dark: 0..1, worked out from the lamp and the fire if None; holes: more light, as for night()."""
    blit(c, peaks(tod, 690), 380, -300); P = TOP[tod]
    [snow_pine(c, x, 600, s, P, i) for i, (x, s) in enumerate(((840, 260), (1090, 330)))]
    if snowing > .02: c.save(); c.rectangle(812, 268, 300, 300); c.clip(); snow(c, t, .5, .6, .8 * snowing, (0, 1), .7); c.restore()
    if burying > .01: c.rectangle(812, 568 - 300 * burying, 300, 300 * burying); fillc(c, mix(rgb(P['g'][0]), (1, 1, 1), .25)); line(c, [(812, 568 - 300 * burying), (1112, 566 - 300 * burying)], 7, INK, .5)
    glow(c, 960, 420, 10, (1, 1, 1), 0)
    blit(c, once(('room', blanket, towels, tbl, coats, bk), RW + 400, 1080, lambda q: (q.translate(400, 0), room_base(q, 1, blanket, towels, tbl, coats, bk))), -400, 0)
    if crate:     # the rack by the door
        rr(c, 432, FL - 34, 250, 44, 8); fill_stroke(c, rgb('6B3C33'), 11); [(rr(c, x, FL - 190, 24, 196, 7), fill_stroke(c, rgb('7A4838'), 10)) for x in (428, 662)]
        for i in range(bundles): bundle(c, 500 + (i % 2) * 113, FL - 34 - (i // 2) * 74, 106, 0, 0, True)
    stove_body(c, 1440, FL - 22, 270, fire, t if stove_t is None else stove_t, sdoor, logs, ember); lamp(c, 1190, 70, .95, lamp_, .015 * math.sin(t * 1.1))
    if actors: actors(c)
    d = (1 - lamp_) * .80 if dark is None else dark; f = fire * flick(t)
    if d > .01: night(c, d, ([(1440, 700, 620 + 260 * f, .85, min(1, f * 1.05)), (1440, 690, 300, .8, .5 * max(f, ember))] if max(fire, ember) > .02 else []) + list(holes), (.015, .02, .09))
    if fire > .02: glow(c, 1440, 700, 1000, rgb('FF8A3A'), .30 * f * (.35 + .65 * min(1, d * 1.3)), .02)
    if front: front(c)

# ---------------- kitchen ----------------
def kitchen_base(c, bars=True):
    logwall(c, W, -80, FL, 88, seed=5); planks(c, W, FL, H, seed=9); c.rectangle(-20, -80, W + 40, 140); fillc(c, '5A3231'); line(c, [(-20, 60), (W + 20, 60)], 12, INK)
    for x in (760, 1560): rr(c, x, 120, 300, 230, 12); fill_stroke(c, rgb('4C9C94'), 12); line(c, [(x + 150, 128), (x + 150, 342)], 7, INK); [(c.arc(x + 150 + k * 26, 300, 10, 0, 2 * math.pi), fill_stroke(c, rgb('F0C05A'), 6)) for k in (-1, 1)]
    rr(c, 740, 540, 1240, 270, 10); fill_stroke(c, rgb('4C9C94'), 13); rr(c, 716, 506, 1300, 50, 12); fill_stroke(c, rgb('E9D3B4'), 13)
    for i in range(5): x = 760 + i * 232; rr(c, x, 580, 200, 200, 10); fill_stroke(c, rgb('5FB0A7'), 9); c.arc(x + 172, 680, 10, 0, 2 * math.pi); fill_stroke(c, rgb('F0C05A'), 6)
    rr(c, 1120, 486, 330, 32, 10); fill_stroke(c, rgb('C9D0EE'), 10); c.rectangle(1140, 516, 290, 26); fillc(c, '8E97C4'); line(c, [(1140, 520), (1430, 520)], 6, INK)
    c.save(); c.translate(664, 270); c.rotate(-.03); rr(c, -74, -110, 148, 220, 8); fill_stroke(c, PAPER, 9); c.rectangle(-70, -106, 140, 52); fillc(c, 'E8354A'); text(c, 'DEC', 0, -68, 40, PAPER)
    for j in range(4):
        for i in range(5): rr(c, -58 + i * 24, -36 + j * 34, 17, 22, 3); fillc(c, 'C9B8C4')
    c.restore()
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(1130, 130, 310, 270); c.fill(); c.restore(); c.rectangle(1130, 130, 310, 270); c.set_source_rgb(*INK); c.set_line_width(42); c.stroke_preserve(); c.set_source_rgb(*rgb('6B3C33')); c.set_line_width(22); c.stroke()
    if bars: lines(c, [[(1285, 130), (1285, 400)], [(1130, 265), (1440, 265)]], 18, INK); lines(c, [[(1285, 130), (1285, 400)], [(1130, 265), (1440, 265)]], 7, rgb('6B3C33'))
def tap(c, x, y, s, t=0.0, turn=0.0, drip=0.0, ice=0.0, cough=0.0):
    """Kitchen tap. x,y: foot on the counter; s: size. ice: 0..1 icicle on the spout; cough: 0..1 a puff of air."""
    c.save(); c.translate(x + cough * 7 * math.sin(t * 60), y); c.scale(s, s); q, h_ = rgb('C9D0EE'), rgb('9BA5CF')
    for w, col in ((58, INK), (36, q)): c.new_path(); c.move_to(0, 0); c.line_to(0, -170); c.curve_to(0, -268, 150, -268, 150, -176); c.line_to(150, -150); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.stroke()
    c.new_path(); c.move_to(-9, -8); c.line_to(-9, -170); c.curve_to(-6, -246, 80, -262, 124, -226); c.set_line_width(7); c.set_source_rgba(1, 1, 1, .7); c.stroke(); rr(c, 118, -160, 64, 24, 8); fill_stroke(c, h_, 10); rr(c, -52, -22, 104, 30, 10); fill_stroke(c, h_, 11)
    c.save(); c.translate(-62, -78); c.rotate(-.35 + turn * 2.2); rr(c, -12, -12, 70, 24, 10); fill_stroke(c, h_, 9)
    for a in range(4): c.save(); c.rotate(a * math.pi / 2); rr(c, -13, -54, 26, 54, 12); fill_stroke(c, rgb('4C8BE8'), 9); c.restore()
    c.arc(0, 0, 17, 0, 2 * math.pi); fill_stroke(c, PAPER, 8); c.restore()
    if drip > .02: v = drip; oval(c, 150, -122 + 170 * v * v, 9, 13 + 6 * v); fill_stroke(c, rgb('6FC3F2'), 6)
    if cough > .02:
        for i in range(6): puff(c, 150 + 30 * math.sin(i * 2.2 + t * 9), -110 + 60 * ((t * 3 + i / 6) % 1), 13 + 9 * (i % 3), (.92, .95, 1), .7 * cough)
    if ice > .02: L_ = 175 * ice; poly(c, [(126, -138), (174, -138), (158, -138 + L_ * .55), (150, -138 + L_)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('BFE6FF'), 9); line(c, [(140, -128), (146, -138 + L_ * .6)], 6, (1, 1, 1), .85); [oval(c, -30 + i * 26, -6, 20, 9) or fillc(c, rgb('D9F0FF'), .9 * ice) for i in range(3)]
    c.restore()
def kitchen(c, t, lamp_=1.0, fridge_open=0.0, wob=0.0, tod='storm', actors=None, dark=None, snowing=1.0, torch=None):
    blit(c, peaks(tod), -190, -300); c.save(); c.rectangle(1130, 130, 310, 270); c.clip(); snow(c, t, .5, .6, .8 * snowing, (0, 1), .7); c.restore(); blit(c, once(('kitchen',), W, H, kitchen_base)); tap(c, 1250, 506, .52, t); fridge(c, 420, FL + 12, 600, 0, lamp_, t, wob); lamp(c, 960, 60, .8, lamp_)
    if actors: actors(c)
    d = (1 - lamp_) * .78 if dark is None else dark
    if d > .01: night(c, d, torch or ())

# ---------------- the guest book, open ----------------
PENCIL = rgb('3A3F6B')
def jit(R, a): return R.uniform(-a, a)
def scrawl(c, s, x, y, size, col=PENCIL, seed=0, show=99, wild=1.0):
    """The other hand: every letter leans its own way. x: left edge, y: baseline."""
    R = random.Random(seed); c.select_font_face('Patrick Hand', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    for i, ch in enumerate(s):
        k = size * R.uniform(.86, 1.22); rot = jit(R, .20 * wild); dy = jit(R, size * .10 * wild); c.set_font_size(k); w = c.text_extents(ch)[4]
        if i < show and ch != ' ':
            c.save(); c.translate(x + w / 2, y + dy); c.rotate(rot); c.new_path(); c.move_to(-w / 2, 0); c.text_path(ch); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.set_line_width(size * .060); c.stroke_preserve(); c.fill(); c.restore()
        x += w * R.uniform(1.0, 1.16) + size * .02
    return x
def written(c, o, t, x, y, size, width, lead=1.22, col=PENCIL, skip=0, breaks=(), done=False):
    """The words of a voice line appear on the page as they are spoken. breaks: word numbers that start a new row. Returns the pencil's place."""
    c.select_font_face('Patrick Hand', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); sp = c.text_extents(' ')[4] * 1.25; xx, yy = x, y; tip = None
    for i, (w, a, b) in enumerate(o.words):
        if i < skip: continue
        c.set_font_size(size); ww = c.text_extents(w)[4]
        if (xx + ww > x + width and xx > x) or i in breaks: xx = x; yy += size * lead
        k = 1.0 if done else clamp((t - a + .05) / max(.12, (b - a) * .9))
        if k > 0:
            c.save(); c.rectangle(xx - 6, yy - size, (ww + 14) * k, size * 1.5); c.clip(); c.new_path(); c.move_to(xx, yy + 1.5 * math.sin(i * 1.7)); c.text_path(w); c.set_source_rgb(*col); c.set_line_width(size * .035); c.stroke_preserve(); c.fill(); c.restore()
            tip = (xx + ww * k, yy - size * .1)
        xx += ww + sp
    return tip
def pencil(c, x, y, s, rot=-.9):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); poly(c, [(0, 0), (44, -17), (44, 17)]); fill_stroke(c, rgb('F3D2A8'), 7); poly(c, [(0, 0), (16, -6), (16, 6)]); fillc(c, INK); c.rectangle(44, -17, 250, 34); fill_stroke(c, SUN, 7); c.rectangle(294, -17, 26, 34); fill_stroke(c, rgb('C9D0EE'), 6); rr(c, 318, -17, 36, 34, 12); fill_stroke(c, rgb('F2B8C6'), 7); c.restore()
def spread(c, t, left=None, right=None, cx=CX, cy=520, z=1.0, rot=-.02, hands=True, light=1.0, bg=('2A1B3E', '150F2B'), flip=None):
    """The book lying open. left(c), right(c) draw in page space: 0..720 across, 0..880 down. flip: 0..1 turns a page from right to left."""
    vgrad(c, [(0, bg[0]), (1, bg[1])]); glow(c, cx, cy, 1300, rgb('FF9A4A'), .42 * light * flick(t))
    with Look(c, 0, 0, z, rot, cx - W / 2, cy - H / 2):
        rr(c, -800, -478, 1600, 966, 26); c.set_source_rgba(0, 0, 0, .35); c.fill(); rr(c, -790, -492, 1580, 966, 26); fill_stroke(c, rgb('2F7F78'), 15)
        for sg in (-1, 1):
            for j in (3, 2, 1, 0): c.new_path(); c.move_to(0, -452); c.curve_to(sg * 160, -486 + j * 5, sg * 560, -470 + j * 5, sg * (742 + j * 9), -456 + j * 6); c.line_to(sg * (742 + j * 9), 436 + j * 6); c.curve_to(sg * 560, 424 + j * 6, sg * 160, 412 + j * 6, 0, 444); c.close_path(); fill_stroke(c, mix(PAPER, rgb('D9C3A0'), .16 * j), 8 if j in (0, 3) else 4)
            grad(c, 0, 0, sg * 120, 0, ((0, INK, .32), (1, INK, 0))); c.rectangle(min(0, sg * 120), -450, 120, 890); c.fill()
            for i in range(10): line(c, [(sg * 60, -330 + i * 78), (sg * 700, -336 + i * 78)], 3, rgb('9DB4DC'), .45)
        for f, ox in ((left, -730), (right, 16)):
            if f: c.save(); c.translate(ox, -440); f(c); c.restore()
        if flip is not None and 0 < flip < 1:
            a = math.cos(math.pi * flip); x1 = 742 * a; b = 60 * math.sin(math.pi * flip); c.new_path(); c.move_to(0, -452); c.curve_to(x1 * .3, -470 - b, x1 * .8, -470 - b * 1.3, x1, -456 - b); c.line_to(x1, 436 - b * .4); c.curve_to(x1 * .8, 424 - b * .4, x1 * .3, 424, 0, 444); c.close_path(); fill_stroke(c, mix(PAPER, INK, .10 + .16 * math.sin(math.pi * flip)), 8)
        if hands:
            for sg in (-1, 1):
                c.save(); c.translate(sg * 800, 330); c.rotate(-sg * .55); rr(c, -78, 40, 156, 520, 60); fill_stroke(c, TEAL, 18); rr(c, -92, 30, 184, 74, 30); fill_stroke(c, PAPER, 16); c.save(); c.scale(.86, 1); c.arc(0, -40, 106, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 18); c.save(); c.translate(-sg * 78, -84); c.rotate(-sg * .7); rr(c, -34, -66, 68, 120, 34); fill_stroke(c, EMBER, 16); c.restore(); c.restore()
def heart_(c, x, y, s, col, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(0, .38); c.curve_to(-.62, -.05, -.42, -.56, 0, -.24); c.curve_to(.42, -.56, .62, -.05, 0, .38); c.close_path(); fill_stroke(c, col, .07, PENCIL); c.restore()
def fish_(c, x, y, s, col, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(-.5, 0); c.curve_to(-.25, -.32, .22, -.26, .38, -.02); c.line_to(.62, -.20); c.line_to(.60, .22); c.line_to(.38, .02); c.curve_to(.22, .28, -.25, .30, -.5, 0); c.close_path(); fill_stroke(c, col, .05, PENCIL); c.arc(-.28, -.05, .035, 0, 2 * math.pi); fillc(c, PENCIL); c.restore()
def note(c, s, x, y, size, rot=0.0, col=PENCIL): c.save(); c.translate(x, y); c.rotate(rot); text(c, s, 0, 0, size, col, font='Patrick Hand', align='l'); c.restore()

# ---------------- the pass: slope, road, valley. 2400 x 1240 ----------------
def pass_base(c, tod, town=1.0, slid=0):
    P = TOP[tod]; R = random.Random(4); n = len(P['sky']); w, h = 2400, 1240; vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, 720, w, h)
    if tod == 'clear': stars(c, w, 560, 330)
    far = {q: '%02X%02X%02X' % tuple(int(255 * v) for v in mix(rgb(P[q]), rgb(P['sky'][-1]), .5)) for q in ('lit', 'sha', 'rock')}
    for i in range(7): x = -60 + i * 380 + R.uniform(-60, 60); h_ = R.uniform(170, 300); peak(c, x, 640 - h_, h_ * 1.4, h_ * 1.4, 690, far, i + 7)
    c.rectangle(0, 660, w, h); grad(c, 0, 660, 0, h, ((0, mix(rgb(P['hill']), rgb(P['sky'][-1]), .35)), (1, rgb(P['hill'])))); c.fill()     # the valley, far below on the left
    for i in range(60): x = i * 16 + R.uniform(-9, 9); flat_pine(c, x, 726 + R.uniform(0, 60), R.uniform(30, 58), mix(rgb(P['hill']), rgb(P['pine']), R.uniform(.3, .8)), i)
    if town > 0:
        for i in range(74):
            a = R.gauss(0, 1); b = R.gauss(0, 1); x, y = 330 + a * 104, 792 + b * 20 + abs(a) * 5; r = R.uniform(1.8, 4.2); col = R.choice((SUN, SUN_L, rgb('FFF3D0'), rgb('FF9A5A'))); glow(c, x, y, r * 7, col, .5 * town); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, col, town)
        glow(c, 330, 790, 320, SUN, .30 * town)
    # our mountain: lit face and shaded face
    ridge = [(1240, -40), (1130, 90), (1010, 190), (930, 330), (800, 440), (720, 590), (590, 720), (470, 850), (330, 1010), (200, 1240)]
    poly(c, [(1240, -40), (1400, 60), (1560, 230), (1730, 330), (1900, 480), (2140, 560), (2400, 600), (2400, 1240), (200, 1240)] ); fillc(c, P['sha']); poly(c, ridge + [(1500, 1240), (1640, 900), (1560, 700), (1610, 520), (1450, 380), (1410, 200)]); fillc(c, P['lit'])
    for i in range(26): x, y = R.uniform(700, 1500), R.uniform(150, 700); q = R.uniform(30, 90); poly(c, [(x, y - q), (x + q * .4, y + q * .4), (x - q * .1, y + q * .8), (x - q * .2, y + q * .1)]); fillc(c, P['sha'], .28)
    for i in range(20): x = R.uniform(1500, 2150); y = 300 + (x - 1500) * .42 + R.uniform(20, 260); q = R.uniform(30, 80); poly(c, [(x, y - q), (x + q * .5, y + q * .5), (x - q * .1, y + q * .7)]); fillc(c, P['rock'], .5)
    if not slid:    # the load: days of snow, fat and smooth, with a lip hanging over the top
        wh = mix(rgb(P['lit']), (1, 1, 1), .62); sh = mix(rgb(P['sha']), rgb(P['lit']), .35)
        c.new_path(); c.move_to(1238, -6); c.curve_to(1150, 40, 1060, 150, 990, 270); c.curve_to(930, 380, 850, 450, 800, 545); c.curve_to(770, 610, 800, 690, 880, 672); c.curve_to(950, 650, 990, 716, 1070, 700); c.curve_to(1140, 684, 1170, 730, 1250, 706); c.curve_to(1330, 684, 1400, 700, 1450, 640); c.curve_to(1490, 560, 1440, 470, 1424, 380); c.curve_to(1404, 270, 1392, 150, 1340, 60); c.curve_to(1310, 14, 1270, -16, 1238, -6); c.close_path()
        c.save(); c.translate(0, 26); c.restore(); grad(c, 1000, 0, 1180, 720, ((0, wh), (.55, mix(wh, rgb(P['lit']), .45)), (1, wh))); c.fill()
        for a, b, d in (((800, 545), (880, 700), (1070, 700)), ((1070, 700), (1160, 742), (1250, 706)), ((1250, 706), (1370, 712), (1450, 640))): c.new_path(); c.move_to(*a); c.curve_to(lerp(a[0], b[0], .5), b[1] + 14, lerp(b[0], d[0], .5), b[1] + 14, *d); c.set_source_rgba(*sh, .8); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()     # the fat edge at the bottom
        for q in ([(1196, 170), (1150, 290), (1090, 380), (1010, 470)], [(1290, 190), (1300, 300), (1270, 420), (1290, 540)], [(1000, 560), (1080, 600), (1140, 590), (1210, 620)]): c.new_path(); c.move_to(*q[0]); c.curve_to(*q[1], *q[2], *q[3]); c.set_source_rgba(*sh, .16); c.set_line_width(16); c.stroke()
        c.new_path(); c.move_to(1130, 84); c.curve_to(1160, 20, 1220, -30, 1262, -24); c.curve_to(1330, -14, 1370, 50, 1382, 116); c.curve_to(1340, 74, 1300, 60, 1256, 66); c.curve_to(1210, 70, 1160, 60, 1130, 84); c.close_path(); fillc(c, wh); c.new_path(); c.move_to(1130, 84); c.curve_to(1160, 60, 1210, 70, 1256, 66); c.curve_to(1300, 60, 1340, 74, 1382, 116); c.set_source_rgba(*sh, 1); c.set_line_width(12); c.stroke()
    else:           # the scar and the crown
        c.new_path(); c.move_to(1150, 96); [c.line_to(*p) for p in ((1080, 130), (1000, 244), (930, 360), (860, 480), (806, 640), (640, 860), (560, 1240), (1330, 1240), (1330, 860), (1396, 600), (1400, 430), (1366, 250), (1330, 120), (1270, 84), (1210, 110))]; c.close_path(); fillc(c, mix(rgb(P['sha']), rgb(P['lit']), .22)); line(c, [(1080, 130), (1150, 96), (1210, 110), (1270, 84), (1330, 120)], 13, rgb(P['rock'])); line(c, [(1080, 122), (1150, 88), (1210, 102), (1270, 76), (1330, 112)], 9, mix(rgb(P['lit']), (1, 1, 1), .5))
        for i in range(34): x0 = R.uniform(-.8, .8); y = R.uniform(170, 760); x = lerp(1200, 1000, y / 800) + x0 * (110 + y * .34); line(c, [(x, y), (x - 26 + x0 * 20, y + R.uniform(50, 130))], R.uniform(3, 8), rgb(P['rock']), .28)
    for i, (x, y, s) in enumerate(((1660, 640, 190), (1760, 700, 230), (1590, 560, 150), (1980, 610, 170), (2240, 690, 260), (2330, 650, 210))): snow_pine(c, x, y, s, P, 20 + i)
    # the road: a shelf across the mountain, then down to the valley
    road_ = lambda q: (c.new_path(), c.move_to(2420, 742 + q), c.curve_to(2100, 760 + q, 1800, 800 + q, 1560, 812 + q), c.curve_to(1260, 826 + q, 1000, 830 + q, 760, 850 + q), c.curve_to(560, 866 + q, 470, 930 + q, 300, 940 + q), c.curve_to(150, 948 + q, 60, 900 + q, -20, 880 + q))
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for q, wd, col in ((30, 96, P['rock']), (0, 80, mix(rgb(P['lit']), rgb(P['sha']), .30)), (-2, 60, mix(rgb(P['lit']), (1, 1, 1), .35))): road_(q); c.set_source_rgb(*(rgb(col) if isinstance(col, str) else col)); c.set_line_width(wd); c.stroke()
    for i in range(15): x = 640 + i * 118; y = 850 - (x - 700) * .062 - 34 + (30 if x < 760 else 0); line(c, [(x, y + 10), (x, y - 50)], 9, INK); line(c, [(x, y + 8), (x, y - 48)], 4, EMBER)
    c.new_path(); c.move_to(-20, 1000); c.curve_to(300, 1010, 520, 960, 760, 910); c.curve_to(1000, 880, 1500, 880, 1800, 850); c.curve_to(2050, 826, 2300, 800, 2420, 790); c.line_to(2420, 1260); c.line_to(-20, 1260); c.close_path(); grad(c, 0, 850, 0, h, ((0, P['g'][0]), (1, P['g'][1]))); c.fill()
    if slid:        # the heap: a wide fan of broken blocks right over the road
        R = random.Random(12); wh = mix(rgb(P['lit']), (1, 1, 1), .5); sh = mix(rgb(P['sha']), rgb(P['lit']), .3); edge = [(560, 1000), (590, 930), (650, 900), (690, 830), (760, 810), (810, 752), (890, 760), (950, 716), (1040, 728), (1110, 700), (1190, 734), (1270, 726), (1320, 790), (1400, 800), (1440, 870), (1510, 900), (1530, 980), (1580, 1040)]
        c.new_path(); c.move_to(500, 1120); [c.line_to(*q) for q in edge]; c.line_to(1640, 1140); c.curve_to(1400, 1230, 700, 1230, 500, 1120); c.close_path(); grad(c, 0, 700, 0, 1190, ((0, wh), (.7, mix(wh, sh, .5)), (1, mix(wh, rgb(P['g'][1]), .75), .0))); c.fill()
        for i in range(210):
            v = R.random() ** .8; y = 750 + 400 * v; x = 1060 + R.uniform(-1, 1) * (250 + 260 * v); q = R.uniform(10, 40) * (.6 + .9 * v); rot = R.uniform(0, 3); pts = [(x + math.cos(a + rot) * q * R.uniform(.8, 1.15), y + math.sin(a + rot) * q * .70) for a in (0, 1.25, 2.4, 3.6, 4.9)]; poly(c, [(px + 4, py + q * .34) for px, py in pts]); fillc(c, sh, .8); poly(c, pts); fillc(c, mix(wh, sh, R.uniform(0, .30)))
        for x, y, a, s in ((820, 850, .9, 150), (1230, 800, -1.0, 170), (1010, 950, 1.35, 190), (1360, 940, -.7, 150)): c.save(); c.translate(x, y); c.rotate(a); snow_pine(c, 0, 0, s, P, 3, 0); c.restore()
    for i, (x, y, s) in enumerate(((90, 1130, 330), (260, 1190, 390), (1660, 1130, 360), (1830, 1190, 420), (2080, 1110, 330), (2290, 1180, 420), (1500, 1220, 300))): snow_pine(c, x, y, s, P, 40 + i)
def pass_view(c, t, tod='clear', slide=0.0, town=1.0, cab=True, lit=0.0, fire=.7, depth=.8, seed=0):
    """The pass in its own 2400 x 1240 space; put a Look round it. slide: 0 nothing yet .. 1 settled."""
    slid = slide > .55; blit(c, once(('pass', tod, town > 0, slid), 2400, 1240, lambda q: pass_base(q, tod, town, slid), False))
    if cab: cabin_out(c, 1960, 760, 300, t, lit, depth, .15, 0 if fire < .1 else .6, tod, .6, fire, slab=1 if depth > .7 else 0)
    P = TOP[tod]
    if 0 < slide < 1:
        k = slide; R = random.Random(seed + 2); wh = mix(rgb(P['lit']), (1, 1, 1), .6)
        if k < .30:     # the crack runs, then blocks let go
            v = clamp(k / .10); pts = [(1080, 130), (1118, 104), (1150, 120), (1184, 92), (1210, 112), (1244, 84), (1270, 100), (1300, 90), (1330, 124)]; m = max(2, int(len(pts) * v)); line(c, pts[:m], 12, INK, .85)
        if k > .08:
            v = clamp((k - .08) / .5); fy = lerp(150, 1230, v ** 1.35); fx = lerp(1200, 1010, v)
            for i in range(26 if k < .60 else 0):   # broken slabs riding in front
                a = R.uniform(-1, 1); yy = fy - R.uniform(0, 260) * (.3 + v); xx = lerp(1200, 1010, clamp((yy - 100) / 1100)) + a * (90 + yy * .30); q = R.uniform(16, 46) * (.6 + v); c.save(); c.translate(xx, yy); c.rotate(k * 14 * a + i); poly(c, [(-q, -q * .5), (q * .8, -q * .7), (q, q * .5), (-q * .7, q * .6)]); fill_stroke(c, wh, 5, rgb(P['sha'])); c.restore()
            fade = 1 - ease(ramp(k, .62, 1)); rise = ease(ramp(k, .5, 1))
            for i in range(86):   # the powder cloud: big round billows, brighter on top
                u = R.random(); a = R.uniform(-1, 1); yy = lerp(150, fy + 40, u ** .55); xx = lerp(1200, 1010, clamp((yy - 100) / 1100)) + a * (70 + (yy - 60) * .40) * (1 + .5 * rise); q = (34 + 150 * u * (.35 + v)) * R.uniform(.7, 1.2) * (1 + .5 * rise); s = t * 1.6 + i
                yy -= 150 * rise * R.random() + 30 * v * R.random(); xx += 16 * math.sin(s); al = fade * (.98 if u > .25 else .75); g = cairo.RadialGradient(xx - q * .34, yy - q * .40, q * .08, xx, yy, q); lo = mix(rgb(P['sha']), wh, .22 + .45 * R.random()); g.add_color_stop_rgba(0, *wh, al); g.add_color_stop_rgba(.55, *mix(wh, lo, .30), al); g.add_color_stop_rgba(.93, *lo, al); g.add_color_stop_rgba(1, *lo, 0); c.set_source(g); c.arc(xx, yy, q, 0, 2 * math.pi); c.fill()

# ---------------- road crew ----------------
def gate(c, x, y, s, t, down=1.0, plate='7 NIGHTS', flash=True):
    """Barrier across the road. x,y: foot of the left post; s: length of the arm. down: 0 up .. 1 shut."""
    c.save(); c.translate(x, y); c.scale(s / 1000, s / 1000); lw = 12; rr(c, -46, -330, 92, 330, 10); fill_stroke(c, SUN, lw); [(poly(c, [(-40, -300 + i * 92), (40, -340 + i * 92), (40, -296 + i * 92), (-40, -256 + i * 92)]), fillc(c, INK)) for i in range(1, 4)]
    b = flash and math.sin(t * 7) > 0; rr(c, -34, -392, 68, 62, 24); fill_stroke(c, mix(rgb('8A4A12'), rgb('FFB02E'), 1.0 if b else .15), lw * .8)
    if b: glow(c, 0, -360, 260, rgb('FFA02E'), .85)
    rr(c, 990, -250, 60, 250, 8); fill_stroke(c, SUN, lw)
    c.save(); c.translate(0, -236); c.rotate(-1.35 * (1 - down)); rr(c, -120, -34, 1180, 68, 16); fill_stroke(c, PAPER, lw); c.save(); rr(c, -114, -28, 1168, 56, 12); c.clip()
    for i in range(12): poly(c, [(-90 + i * 104, 40), (-40 + i * 104, 40), (2 + i * 104, -40), (-48 + i * 104, -40)]); fillc(c, 'E8354A')
    c.restore(); rr(c, 300, -96, 420, 240, 20); fill_stroke(c, PAPER, lw); rr(c, 314, -82, 392, 104, 12); fillc(c, 'E8354A'); text(c, 'ROAD CLOSED', 510, -12, 62, PAPER); text(c, plate, 510, 104, 78, INK); c.restore(); c.restore()
def person(c, x, y, s, headf, coat, legs='2B2F5C', mitt='C98A4B', feet=None, hands=None, lean=0.0, crouch=0.0, facing=1, stripe=None, boot='4A2B2A'):
    """Full body like the hero, for anybody else. headf(c, x, y, r) draws the head."""
    r = s * .150; w = s * .050; coat = rgb(coat); legs = rgb(legs); hip = (x - lean * s * .10, y - s * (.34 - crouch * .16)); sh = (hip[0] + math.sin(lean) * s * .27, hip[1] - math.cos(lean) * s * .27); hd = (sh[0] + math.sin(lean) * r * 1.1, sh[1] - r * 1.05); feet = feet or ((-.08, 0), (.08, 0)); hands = hands or ((-.17, .23), (.17, .23))
    def arm(h):
        h = (sh[0] + h[0] * s, sh[1] + h[1] * s); a = (sh[0], sh[1] + s * .045); e = joint(*a, *h, s * .15, s * .15, facing); limb(c, [a, e, h], w * 2.0); limb(c, [a, e, h], w * 1.2, coat); c.arc(*h, w * .85, 0, 2 * math.pi); fill_stroke(c, rgb(mitt), w * .42)
    arm(hands[0])
    for fx, fy in feet: f = (x + fx * s, y + fy * s - s * .02); k = joint(*hip, *f, s * .175, s * .175, -facing); limb(c, [hip, k, f], w * 2.0); limb(c, [hip, k, f], w * 1.2, legs); c.save(); c.translate(f[0] + facing * s * .02, f[1]); rr(c, -s * .055, -s * .040, s * .12, s * .065, s * .024); fill_stroke(c, rgb(boot), w * .42); c.restore()
    limb(c, [(hip[0], hip[1] + s * .01), (sh[0], sh[1] + s * .055)], s * .235); limb(c, [(hip[0], hip[1] + s * .01), (sh[0], sh[1] + s * .055)], s * .19, coat)
    if stripe: q = lerp(hip[1], sh[1], .30); limb(c, [(lerp(hip[0], sh[0], .30) - s * .075, q), (lerp(hip[0], sh[0], .30) + s * .075, q)], w * .62, rgb(stripe))
    arm(hands[1]); headf(c, hd[0], hd[1], r); return dict(head=hd, shoulder=sh, hip=hip, r=r)
SKIN, SKIN_D, HAIR = rgb('D79A72'), rgb('B9744F'), rgb('DDE1EE')
def ruth_head(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, hat=True, young=False, braid=True):
    lw = r * .115; hair = rgb('6B3A2E') if young else HAIR; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(r, r); lw = .115; fs = lambda col, k=1.0: fill_stroke(c, col, lw * k)
    if braid:
        for i in range(5): oval(c, .86 + .05 * math.sin(i), .55 + i * .34, .23 - .02 * i, .22, .4 if i % 2 else -.4); fs(hair, .8)
        rr(c, .74, 2.02, .24, .13, .05); fs(EMBER, .7)
    c.new_path(); c.move_to(-1.02, .55); c.curve_to(-1.25, -.4, -.8, -1.12, 0, -1.12); c.curve_to(.8, -1.12, 1.25, -.4, 1.04, .62); c.close_path(); fs(hair)
    for k in (-1, 1): c.arc(k * .98, .12, .17, 0, 2 * math.pi); fs(SKIN, .8)
    c.new_path(); c.move_to(-.93, -.25); c.curve_to(-.98, .52, -.56, 1.0, 0, 1.0); c.curve_to(.56, 1.0, .98, .52, .93, -.25); c.curve_to(.6, -.72, -.6, -.72, -.93, -.25); c.close_path(); fs(SKIN)
    lx, ly = look[0] * .11, look[1] * .09
    for k in (-1, 1):
        px, py = k * .37 + lx, .04 + ly; c.set_source_rgb(*INK); c.set_line_cap(cairo.LINE_CAP_ROUND); oval(c, k * .60 + lx * .5, .40, .15, .10); fillc(c, 'F08A72', .55)
        if blink > .5 or mood == 'grin': c.new_path(); c.arc(px, py + .07, .14, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
        else: oval(c, px, py, .095, .125); fillc(c, INK); c.arc(px + .035, py - .045, .035, 0, 2 * math.pi); fillc(c, (1, 1, 1))
        dy = {'soft': -.04, 'sad': -.08}.get(mood, 0); line(c, [(px - k * .15, py - .25 + (dy if mood == 'sad' else 0)), (px + k * .17, py - .25 - (dy if mood == 'sad' else .04))], lw * .75, mix(hair, INK, .35))
        if not young: [line(c, [(k * .66 + lx, .02 + j * .09), (k * .80 + lx, -.02 + j * .13)], .035, SKIN_D) for j in (0, 1)]
    c.new_path(); c.move_to(lx * 1.3 - .04, .10 + ly); c.curve_to(lx * 1.3 + .16, .28, lx * 1.3 + .12, .40, lx * 1.3 - .06, .37); c.set_source_rgb(*SKIN_D); c.set_line_width(lw * .8); c.stroke(); my = .62 + ly
    if talk > .08: oval(c, lx, my, .17, .04 + .13 * min(1, talk)); fillc(c, mix(INK, EMBER, .3)); c.set_source_rgb(*INK); c.set_line_width(lw * .5); c.stroke()
    else: c.new_path(); w = .30 if mood == 'grin' else .22; c.arc(lx, my - .16, w, math.pi * .18, math.pi * .82); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
    if not young: [(c.new_path(), c.arc(k * .30 + lx, my - .06, .12, *((-.5, .7) if k > 0 else (math.pi - .7, math.pi + .5))), c.set_source_rgb(*SKIN_D), c.set_line_width(.035), c.stroke()) for k in (-1, 1)]
    if hat:   # hard hat and goggles
        c.new_path(); c.move_to(-1.06, -.36); c.curve_to(-1.08, -1.20, -.58, -1.50, 0, -1.50); c.curve_to(.58, -1.50, 1.08, -1.20, 1.06, -.36); c.close_path(); fs(SUN); c.new_path(); c.move_to(-.22, -1.46); c.curve_to(-.26, -1.1, -.25, -.7, -.24, -.40); c.line_to(.24, -.40); c.curve_to(.25, -.7, .26, -1.1, .22, -1.46); c.close_path(); fs(mix(SUN, (1, 1, 1), .3), .7)
        rr(c, -1.24, -.46, 2.48, .20, .10); fs(mix(SUN, INK, .12)); rr(c, -.86, -.90, 1.72, .40, .18); fs(INK, .6); rr(c, -.76, -.83, .70, .26, .12); fillc(c, '6FC3F2'); rr(c, .06, -.83, .70, .26, .12); fillc(c, '6FC3F2'); poly(c, [(-.66, -.80), (-.44, -.80), (-.60, -.60)]); fillc(c, (1, 1, 1), .6); poly(c, [(.18, -.80), (.40, -.80), (.24, -.60)]); fillc(c, (1, 1, 1), .6)
    c.restore()
WORK = rgb('E0A05A')
def glove(c, x, y, s, rot=0.0, flat=0.0, face=1, sleeve_=True, spread_=1.0):
    """Work glove, fingers up. flat: 0..1, how empty the last two fingers are."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * face, s); lw = .085
    if sleeve_: rr(c, -.40, .78, .80, 2.6, .2); fill_stroke(c, rgb('FF7A2E'), lw * 1.2); c.rectangle(-.37, 1.35, .74, .24); fillc(c, 'E9F26A'); rr(c, -.46, .60, .92, .36, .14); fill_stroke(c, mix(WORK, INK, .25), lw)
    for i, (fx, L_, a) in enumerate(((-.36, .72, -.16), (-.12, .84, -.05), (.13, .80, .06), (.36, .64, .18))):
        q = flat if i >= 2 else 0; c.save(); c.translate(fx * (1 + .1 * spread_), -.30); c.rotate(a * spread_ + q * (.10 if i == 2 else .22)); w = lerp(.225, .15, q); L_ = L_ * (1 - .12 * q)
        if q > .3:     # an empty finger: it stands up a little, then flops over
            f = .86 * q; tip = (math.sin(f * 2.3) * L_ * .62 + .10, -L_ * .42 - math.cos(f * 2.3) * L_ * .52); mid = (.05, -L_ * .52)
            for ww, col in ((.205 + lw, INK), (.205 - lw * .1, mix(WORK, INK, .10))): c.new_path(); c.move_to(0, .12); c.curve_to(0, -L_ * .30, mid[0] - .04, mid[1] - .10, lerp(mid[0], tip[0], .5) + .02, min(mid[1], tip[1]) - .06); c.curve_to(tip[0], tip[1] - .16, tip[0] + .02, tip[1], tip[0] + .01, tip[1] + .10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(ww); c.set_source_rgb(*col); c.stroke()
            lines(c, [[(-.07, -L_ * .22), (.08, -L_ * .27)], [(-.05, -L_ * .40), (.10, -L_ * .38)], [(lerp(mid[0], tip[0], .4), mid[1] - .10), (lerp(mid[0], tip[0], .55), mid[1] + .06)]], .035, INK, .65)
        else: rr(c, -w / 2, -L_, w, L_ + .2, w / 2); fill_stroke(c, WORK, lw); line(c, [(-w * .28, -L_ * .52), (w * .28, -L_ * .52)], .03, INK, .5)
        c.restore()
    c.save(); c.translate(-.50, .30); c.rotate(-.85); rr(c, -.13, -.60, .26, .70, .13); fill_stroke(c, WORK, lw); c.restore(); rr(c, -.52, -.42, 1.04, 1.16, .34); fill_stroke(c, WORK, lw); c.save(); rr(c, -.47, -.37, .94, 1.06, .30); c.clip(); c.rectangle(-.5, .30, 1, .5); fillc(c, INK, .12); c.restore(); line(c, [(-.30, .10), (.28, .16)], .035, INK, .45); c.restore()
def ruth(c, x, y, r, t=0.0, left=None, right=None, **k):
    """Ruth, waist up. left/right: hand places from the head in units of r (picture left and right)."""
    lw = r * .115; coat = rgb('FF7A2E')
    c.new_path(); c.move_to(x - r * 1.36, y + r * 9); c.curve_to(x - r * 1.42, y + r * 1.9, x - r * 1.1, y + r * 1.22, x, y + r * 1.06); c.curve_to(x + r * 1.1, y + r * 1.22, x + r * 1.42, y + r * 1.9, x + r * 1.36, y + r * 9); c.close_path(); fill_stroke(c, coat, lw)
    c.save(); c.new_path(); c.move_to(x - r * 1.36, y + r * 9); c.curve_to(x - r * 1.42, y + r * 1.9, x - r * 1.1, y + r * 1.22, x, y + r * 1.06); c.curve_to(x + r * 1.1, y + r * 1.22, x + r * 1.42, y + r * 1.9, x + r * 1.36, y + r * 9); c.close_path(); c.clip()
    c.rectangle(x - r * 2, y + r * 2.75, r * 4, r * .34); fillc(c, 'E9F26A'); [c.rectangle(x + k_ * r * .86 - r * .13, y + r, r * .26, r * 8) or fillc(c, 'E9F26A') for k_ in (-1, 1)]; c.restore(); line(c, [(x, y + r * 1.4), (x, y + r * 9)], lw * .7, INK)
    rr(c, x - r * .74, y + r * 2.02, r * .62, r * .40, r * .08); fill_stroke(c, PAPER, lw * .6); text(c, 'RUTH', x - r * .43, y + r * 2.31, r * .24, INK); rr(c, x - r * .66, y + r * .92, r * 1.32, r * .44, r * .2); fill_stroke(c, mix(coat, INK, .22), lw * .9); ruth_head(c, x, y, r, **k)
    for sg, h in ((-1, left), (1, right)):
        if h: a = (x + sg * r * 1.0, y + r * 1.9); hh = (x + h[0] * r, y + h[1] * r); e = joint(*a, *hh, r * 1.3, r * 1.25, -sg if len(h) < 3 else h[2]); [line(c, [a, e, hh], w, q) for w, q in ((r * .66, INK), (r * .46, coat))]; c.arc(*hh, r * .34, 0, 2 * math.pi); fill_stroke(c, WORK, lw)
def plume_(c, puffs, a=1.0):
    """Thrown snow: a blue rim behind every white puff, so it reads against a bright sky. puffs: (x, y, r, fade)"""
    for x, y, r, f in puffs: c.arc(x, y + r * .10, r * 1.13, 0, 2 * math.pi); fillc(c, '9DBCE8', a * f)
    for x, y, r, f in puffs: c.arc(x, y, r, 0, 2 * math.pi); fillc(c, (1, 1, 1), a * f)
def blower(c, x, y, s, t=0.0, plume=1.0, light=1.0, spin=1.0, driver=True, body='FF7A2E'):
    """Rotary snowplow from the side, facing right. x,y: ground under the middle; s: length."""
    c.save(); c.translate(x, y); c.scale(s / 1000, s / 1000); lw = 13; col = rgb(body)
    if plume > .02:      # the arc of thrown snow, behind the machine
        R = random.Random(5); P_ = []
        for i in range(120): v = (t * .62 + i / 120) % 1; a = R.uniform(-.16, .16); vx, vy = -760 * (1 + a), -1500 * (1 + a * .6); P_.append((300 + vx * v * 1.5 + 20 * math.sin(i), -470 + vy * v + 1500 * v * v, (16 + 95 * v) * R.uniform(.6, 1.25), .9 * (1 - v ** 2.2)))
        plume_(c, P_, plume)
    for wx, r in ((-300, 118), (60, 118)):
        c.arc(wx, -r, r, 0, 2 * math.pi); fill_stroke(c, rgb('2A2C52'), lw); c.arc(wx, -r, r * .48, 0, 2 * math.pi); fill_stroke(c, rgb('C9D0EE'), lw * .8)
        for i in range(10): a = i * math.pi / 5 + t * 1.6; line(c, [(wx + math.cos(a) * r * .62, -r + math.sin(a) * r * .62), (wx + math.cos(a) * r * 1.02, -r + math.sin(a) * r * 1.02)], 9, rgb('8E97C4'))
    rr(c, -450, -330, 610, 190, 24); fill_stroke(c, col, lw); rr(c, -440, -470, 270, 160, 20); fill_stroke(c, mix(col, INK, .12), lw); [line(c, [(-410 + i * 40, -440), (-410 + i * 40, -350)], 9, INK, .7) for i in range(5)]
    poly(c, [(-180, -320), (-180, -600), (-150, -640), (90, -640), (150, -480), (160, -320)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, col, lw); poly(c, [(-140, -430), (-140, -590), (70, -590), (116, -470), (116, -430)]); fill_stroke(c, rgb('BFE1FA'), lw * .8)
    if driver: c.save(); poly(c, [(-140, -430), (-140, -590), (70, -590), (116, -470), (116, -430)]); c.clip(); ruth_head(c, 6, -476, 52, look=(.8, 0), braid=False); c.restore()
    poly(c, [(-120, -584), (-80, -584), (-126, -470), (-136, -470)]); fillc(c, (1, 1, 1), .5); text(c, 'ROAD CREW', -20, -350, 58, PAPER, stroke=6); b = .5 + .5 * math.sin(t * 11); glow(c, -40, -676, 250, rgb('FFB02E'), .25 + .6 * b); rr(c, -78, -696, 76, 58, 20); fill_stroke(c, mix(rgb('C96A00'), rgb('FFD45A'), b), lw * .8)
    # chute, then the drum
    c.new_path(); c.move_to(250, -300); c.curve_to(250, -430, 330, -470, 300, -560); c.line_to(220, -540); c.curve_to(210, -470, 160, -420, 170, -300); c.close_path(); fill_stroke(c, SUN, lw)
    rr(c, 160, -330, 300, 330, 30); fill_stroke(c, SUN, lw); c.save(); rr(c, 200, -290, 270, 262, 20); c.clip(); c.rectangle(190, -300, 300, 300); fillc(c, '3A2A20')
    for i in range(-3, 6): yy = -300 + ((i * 74 + t * 260 * spin) % 444) - 40; line(c, [(190, yy), (490, yy + 70)], 30, INK); line(c, [(190, yy), (490, yy + 70)], 15, EMBER)
    c.restore(); rr(c, 200, -290, 270, 262, 20); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if light > .02: glow(c, 140, -420, 300, SUN_L, .8 * light); c.arc(140, -420, 26, 0, 2 * math.pi); fill_stroke(c, rgb('FFF7D0'), lw * .7)
    c.restore()

# ---------------- props ----------------
def pot(c, x, y, s, t=0.0, snowy=1.0, water=0.0, boil=0.0, steam=0.0):
    """Cooking pot, x,y: middle of its bottom; s: width. snowy: heap of snow; water: 0..1 how full; boil: bubbles."""
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); lw = 12
    if snowy > .02: h_ = 150 * snowy; c.new_path(); c.move_to(-128, -186); c.curve_to(-120, -200 - h_ * .8, -50, -196 - h_ * 1.2, 0, -192 - h_); c.curve_to(56, -196 - h_ * 1.25, 122, -200 - h_ * .7, 128, -186); c.close_path(); fill_stroke(c, rgb('F4F8FF'), lw * .8)
    if boil > .02: [(c.arc(-96 + i * 32 + 6 * math.sin(t * 9 + i), -196 - 16 * abs(math.sin(t * 7 + i * 1.9)) * boil, 13 + 4 * (i % 3), 0, 2 * math.pi), fill_stroke(c, rgb('BFE6FF'), 6)) for i in range(7)]
    rr(c, -142, -200, 284, 200, 34); fill_stroke(c, rgb('E8553F'), lw); rr(c, -158, -214, 316, 34, 12); fill_stroke(c, rgb('F47A5E'), lw)
    if water > .02 and snowy < .3: oval(c, 0, -200, 128, 9); fillc(c, '58B4FF')
    c.rectangle(-118, -160, 18, 120); fillc(c, (1, 1, 1), .35)
    for k in (-1, 1): c.new_path(); c.arc(k * 158, -130, 30, -math.pi / 2 if k > 0 else math.pi / 2, math.pi / 2 if k > 0 else 1.5 * math.pi); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
    if steam > .02: smoke(c, -20, -230, 130, t, .55 * steam, .25, (.92, .95, 1), 8)
    c.restore()
def cup(c, x, y, s, fill=0.0, rot=0.0, col='FFF6E9', steam=0.0, t=0.0, sad=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s / 100, s / 100); c.new_path(); c.arc(50, -48, 24, -1.5, 1.5); c.set_source_rgb(*INK); c.set_line_width(19); c.stroke(); c.new_path(); c.arc(50, -48, 24, -1.5, 1.5); c.set_source_rgb(*rgb(col)); c.set_line_width(8); c.stroke(); rr(c, -48, -100, 98, 100, 16); fill_stroke(c, rgb(col), 8)
    if fill > 0: c.save(); rr(c, -44, -96, 90, 92, 12); c.clip(); c.rectangle(-50, -92 * fill, 110, 100); fillc(c, '58B4FF'); c.restore()
    if sad: [(c.arc(k * 17, -58, 5, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]; c.new_path(); c.arc(0, -24, 14, 1.2 * math.pi, 1.8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if steam > .02: smoke(c, 0, -108, 46, t, .7 * steam, .25, (.95, .97, 1), 6)
    c.restore()
def dial(c, x, y, r, v=0.0, t=0.0, marks=((1, '1'), (3, '3')), top=4.0, ring=0.0):
    """Kitchen timer. v: minutes shown; marks: which numbers are printed big."""
    j = ring * 10 * math.sin(t * 70); c.save(); c.translate(x + j, y); c.scale(r / 100, r / 100); [(c.arc(k * 66, -86, 26, 0, 2 * math.pi), fill_stroke(c, rgb('C9D0EE'), 8)) for k in (-1, 1)]; c.arc(0, 0, 104, 0, 2 * math.pi); fill_stroke(c, rgb('E8354A'), 10); c.arc(0, 0, 82, 0, 2 * math.pi); fill_stroke(c, PAPER, 7); an = lambda m: -math.pi * .75 + m / top * math.pi * 1.5
    c.new_path(); c.move_to(0, 0); c.arc(0, 0, 76, an(0) - math.pi / 2, an(v) - math.pi / 2); c.close_path(); fillc(c, SUN, .85)
    for i in range(int(top) * 4 + 1): a = an(i / 4); q = 62 if i % 4 else 56; line(c, [(math.sin(a) * q, -math.cos(a) * q), (math.sin(a) * 73, -math.cos(a) * 73)], 3 if i % 4 else 5, INK)
    for m, s_ in marks: a = an(m); text(c, s_, math.sin(a) * 38, -math.cos(a) * 38 + 13, 38, INK)
    a = an(v); line(c, [(0, 0), (math.sin(a) * 60, -math.cos(a) * 60)], 13, INK); line(c, [(0, 0), (math.sin(a) * 60, -math.cos(a) * 60)], 5, EMBER); c.arc(0, 0, 13, 0, 2 * math.pi); fill_stroke(c, SUN, 6); c.restore()
def thermo(c, x, y, h, v, lab=None, col0='2F7BFF', col1='FF6438'):
    """Thermometer, x,y: bulb; h: height; v: 0 cold .. 1 warm."""
    r = h * .11; rr(c, x - r * .62, y - h, r * 1.24, h, r * .62); fill_stroke(c, PAPER, h * .022); c.arc(x, y, r * 1.12, 0, 2 * math.pi); fill_stroke(c, PAPER, h * .022); col = mix(rgb(col0), rgb(col1), v); c.arc(x, y, r * .78, 0, 2 * math.pi); fillc(c, col); lv = lerp(y - h * .16, y - h * .92, v); rr(c, x - r * .27, lv, r * .54, y - lv, r * .27); fillc(c, col)
    for i in range(7): yy = lerp(y - h * .18, y - h * .92, i / 6); line(c, [(x + r * .24, yy), (x + r * .56, yy)], h * .010, INK)
    if lab: text(c, lab, x + r * 1.7, lv + h * .035, h * .13, PAPER, stroke=h * .022, align='l')
def grill(c, x, y, s, lid=0.0, lit=0.0, t=0.0):
    """Charcoal kettle grill. x,y: ground; s: height."""
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); [line(c, [(k * 34, -120), (k * 78, 0)], 17, INK) for k in (-1, 1)]; line(c, [(-58, -52), (58, -52)], 11, INK); [(c.arc(k * 80, -10, 17, 0, 2 * math.pi), fill_stroke(c, rgb('59608A'), 8)) for k in (-1, 1)]
    c.new_path(); c.arc(0, -196, 106, 0, math.pi); c.close_path(); fill_stroke(c, rgb('3A3F62'), 12); rr(c, -120, -212, 240, 26, 10); fill_stroke(c, rgb('C9D0EE'), 9)
    if lit > .02: glow(c, 0, -214, 170, EMBER, .7 * lit * flick(t))
    c.save(); c.translate(0, -212); c.rotate(-.5 * lid); c.translate(60 * lid, -70 * lid); c.new_path(); c.arc(0, 0, 108, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, rgb('E8354A'), 12); rr(c, -26, -132, 52, 22, 8); fill_stroke(c, INK, 6); poly(c, [(-70, -40), (-40, -76), (-28, -68), (-54, -30)]); fillc(c, (1, 1, 1), .5); c.restore(); c.restore()
def bunk(c, x, y, s, slats=6, sad=0.0, lad=True):
    """Bare pine bunk bed from the front. x,y: floor under the middle; s: width. slats: how many boards are left on the front."""
    c.save(); c.translate(x, y); c.scale(s / 600, s / 600); P_, D_ = rgb('EBC088'), rgb('C99255'); lw = 12
    for yy in (-470, -190):
        rr(c, -270, yy - 44, 540, 62, 18); fill_stroke(c, rgb('F4F0FF') if slats > 3 else mix(P_, INK, .5), lw * .8)
        if slats > 3: rr(c, -250, yy - 74, 150, 46, 20); fill_stroke(c, rgb('BFE1FA'), lw * .7)
    for sx in (-300, 262): rr(c, sx, -640, 38, 640, 8); fill_stroke(c, P_, lw); line(c, [(sx + 12, -620), (sx + 12, -20)], 4, D_, .8)
    for i in range(6):
        if i >= slats: continue
        yy = (-150, -430, -112, -392, -72, -352)[i]; rr(c, -282, yy, 564, 32, 7); fill_stroke(c, P_, lw * .8); line(c, [(-250, yy + 12), (120, yy + 14)], 4, D_, .8); oval(c, 180, yy + 16, 12, 7); fillc(c, D_)
    if lad and slats > 1:
        for sx in (120, 210): rr(c, sx, -480, 24, 480, 6); fill_stroke(c, P_, lw * .8)
        for i in range(5): rr(c, 126, -430 + i * 88, 100, 22, 6); fill_stroke(c, P_, lw * .7)
    if sad > .02: [(oval(c, -120 + k * 34, -412, 9, 13), fillc(c, INK, sad)) for k in (-1, 1)]; c.new_path(); c.arc(-120, -360, 24, 1.2 * math.pi, 1.8 * math.pi); c.set_source_rgba(*INK, sad); c.set_line_width(9); c.stroke()
    c.restore()
def plank(c, x, y, L_, w=34, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -L_ / 2, -w / 2, L_, w, 7); fill_stroke(c, rgb('EBC088'), w * .24); line(c, [(-L_ * .4, -w * .08), (L_ * .2, 0)], w * .12, rgb('C99255'), .9); c.restore()
def saw(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(0, -34); c.line_to(330, -14); c.line_to(330, 14); [c.line_to(330 - i * 15, 30 if i % 2 else 12 + i * .4) for i in range(1, 22)]; c.line_to(0, 36); c.close_path(); fill_stroke(c, rgb('DCE2F5'), 8); rr(c, -112, -50, 124, 96, 34); fill_stroke(c, rgb('C9463C'), 11); rr(c, -78, -20, 56, 38, 16); fill_stroke(c, rgb('1F2450'), 8); c.restore()
def raker(c, x, y, L_, rot, s=1.0):
    """A broom taped to a mop: the roof rake of the poor. x,y: hand end."""
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, 0, -9 * s, L_ * .56, 18 * s, 6); fill_stroke(c, rgb('F0C98A'), 8 * s); rr(c, L_ * .46, -9 * s, L_ * .52, 18 * s, 6); fill_stroke(c, rgb('6FA8E8'), 8 * s); rr(c, L_ * .455, -17 * s, L_ * .11, 34 * s, 8); fill_stroke(c, rgb('C9D0EE'), 7 * s); [line(c, [(L_ * (.475 + i * .024), -16 * s), (L_ * (.475 + i * .024), 16 * s)], 4 * s, INK, .5) for i in range(4)]
    c.save(); c.translate(L_, 0); rr(c, -16 * s, -66 * s, 34 * s, 132 * s, 10); fill_stroke(c, rgb('C9463C'), 8 * s); [line(c, [(18 * s, -58 * s + i * 13 * s), (62 * s, -66 * s + i * 14.7 * s)], 9 * s, INK) for i in range(10)]; [line(c, [(18 * s, -58 * s + i * 13 * s), (60 * s, -66 * s + i * 14.7 * s)], 4 * s, rgb('F0D9A0')) for i in range(10)]; c.restore(); c.restore()
def boot(c, x, y, s, t=0.0, lace=1.0, col='E0673A'):
    """Winter boot from the side, toe to the right. x,y: ground at the heel; s: length."""
    c.save(); c.translate(x, y); c.scale(s / 400, s / 400); lw = 15; c.new_path(); c.move_to(0, -40); c.line_to(6, -330); c.line_to(176, -330); c.curve_to(176, -240, 190, -200, 260, -178); c.curve_to(350, -156, 396, -120, 396, -40); c.close_path(); fill_stroke(c, rgb(col), lw); rr(c, -16, -372, 210, 66, 30); fill_stroke(c, PAPER, lw); rr(c, -12, -48, 424, 52, 18); fill_stroke(c, rgb('3A3F62'), lw)
    for i in range(5): xx, yy = 166 + i * 21 + i * i * 2, -294 + i * 32; c.arc(xx, yy, 9, 0, 2 * math.pi); fill_stroke(c, SUN, 5); u = clamp(lace * 5 - i); line(c, [(xx, yy), (lerp(xx, xx - 66, u), lerp(yy, yy + 22, u))], 12, INK); line(c, [(xx, yy), (lerp(xx, xx - 66, u), lerp(yy, yy + 22, u))], 5, PAPER)
    c.restore()
def coatball(c, x, y, s, t=0.0, **face):
    """The hero wearing every coat in the cabin. x,y: floor; s: height."""
    r = s * .25; j = s * .004 * math.sin(t * 3)
    for k in (-1, 1): rr(c, x + k * s * .17 - s * .09, y - s * .07, s * .18, s * .085, s * .035); fill_stroke(c, EMBER, s * .022)
    for i, (dy, w, h_, col) in enumerate(((.20, .38, .18, '4C8BE8'), (.32, .425, .17, 'F0A53A'), (.44, .40, .16, '39A96B'), (.545, .33, .14, 'E8354A'))): oval(c, x, y - s * dy + j * i, s * w, s * h_); fill_stroke(c, rgb(col), s * .022); line(c, [(x, y - s * dy - s * h_ * .75), (x, y - s * dy + s * h_ * .8)], s * .012, INK, .6)
    for k in (-1, 1): line(c, [(x + k * s * .33, y - s * .43), (x + k * s * .50, y - s * .38 + j * 3 * k)], s * .15, INK); line(c, [(x + k * s * .33, y - s * .43), (x + k * s * .50, y - s * .38 + j * 3 * k)], s * .115, rgb('E8354A')); c.arc(x + k * s * .53, y - s * .375 + j * 3 * k, s * .055, 0, 2 * math.pi); fill_stroke(c, EMBER, s * .020)
    face.setdefault('halo', False); head(c, x, y - s * .74 + j * 4, r * .80, **face); rr(c, x - r * .78, y - s * .615 + j * 3, r * 1.56, r * .46, r * .22); fill_stroke(c, rgb('F2B8C6'), s * .020)
def fort(c, x, y, s, t=0.0, back=False):
    """Blanket tent. x,y: floor under the middle; s: width. back: the inside, to be drawn behind whoever sits in it."""
    c.save(); c.translate(x, y); c.scale(s / 800, s / 800); lw = 13; sw = 5 * math.sin(t * 1.1)
    if back: poly(c, [(-330, 0), (-250, -400), (250, -400), (330, 0)]); fillc(c, '3A2340'); rr(c, -350, -52, 700, 74, 30); fill_stroke(c, rgb('F4F0FF'), lw); rr(c, -320, -92, 150, 56, 24); fill_stroke(c, rgb('BFE1FA'), lw * .8); [line(c, [(-300 + i * 84, -46), (-300 + i * 84, 16)], 5, rgb('9DB4DC')) for i in range(8)]
    else:
        for k in (-1, 1): line(c, [(k * 262, 10), (k * 262, -452)], 24, INK); line(c, [(k * 262, 10), (k * 262, -452)], 11, rgb('C99255'))
        c.new_path(); c.move_to(-300, -420); c.curve_to(-150, -376, 150, -376, 300, -420); c.line_to(420, 16); c.curve_to(390, 26, 350, 10, 320, 18); c.curve_to(300, -120, 262, -250, 214, -318); c.curve_to(120, -300, -120, -300, -214, -318); c.curve_to(-262, -250, -300, -120, -320, 18); c.curve_to(-350, 10, -390, 26, -420, 16); c.close_path(); fill_stroke(c, rgb('3E5FB8'), lw)
        for k in (-1, 1):
            for q, col in ((.30, SUN), (.58, EMBER), (.84, PAPER)): line(c, [(k * lerp(258, 352, q), lerp(-350, 10, q)), (k * lerp(314, 410, q), lerp(-372, 6, q))], 17, col)
        c.new_path(); c.move_to(-306, -432); c.curve_to(-150, -384, 150, -384, 306, -432); c.line_to(286, -330 + sw); [c.curve_to(286 - i * 95.3 - 20, -298 + sw * (-1) ** i, 286 - i * 95.3 - 74, -298, 286 - (i + 1) * 95.3, -330 + sw * (-1) ** (i + 1)) for i in range(6)]; c.close_path(); fill_stroke(c, rgb('E8354A'), lw); [(c.arc(-230 + i * 92, -364 + abs(i - 2.5) * -7, 12, 0, 2 * math.pi), fillc(c, SUN_L)) for i in range(6)]
    c.restore()
def cutaway(c, x, y, s, t=0.0, warm=(1, 0, 0, 0), snow_=.0, fire=1.0, tod='storm', who=None, doors=0.0, bend=0.0, roof=.4):
    """The cabin sliced open. x,y: ground under the middle; s: width. warm: main room, bedroom, kitchen, attic, 0 cold .. 1 warm; doors: 0..1 inner doors shut; bend: roof sagging."""
    P = TOP[tod]; c.save(); c.translate(x, y); c.scale(s / 1000, s / 1000); lw = 14; T_ = lambda v: mix(mix(rgb('2A4FA8'), rgb('3E6BC9'), .5), rgb('FF9A48'), v); wh = mix(rgb(P['g'][0]), (1, 1, 1), .55); B_ = 90 * bend
    if snow_ > .01:
        h_ = 330 * snow_
        for k in (-1, 1): c.new_path(); c.move_to(k * 420, 40); c.line_to(k * 420, -h_); c.curve_to(k * 520, -h_ * 1.05, k * 610, -h_ * .8, k * 700, -h_ * .34); c.curve_to(k * 760, -h_ * .1, k * 800, 0, k * 860, 40); c.close_path(); grad(c, 0, -h_, 0, 40, ((0, wh), (.8, mix(wh, rgb(P['g'][1]), .5)), (1, rgb(P['g'][1]), 0))); c.fill(); c.new_path(); c.move_to(k * 420, -h_); c.curve_to(k * 520, -h_ * 1.05, k * 610, -h_ * .8, k * 700, -h_ * .34); c.curve_to(k * 760, -h_ * .1, k * 800, 0, k * 840, 20); c.set_source_rgba(*INK, .55); c.set_line_width(8); c.stroke()
    rooms = [((-420, -310, 250, 310), warm[1]), ((-170, -310, 350, 310), warm[0]), ((180, -310, 240, 310), warm[2])]
    for (rx, ry, rw, rh), v in rooms: c.rectangle(rx, ry, rw, rh); fillc(c, T_(v)); [line(c, [(rx, ry + 52 * j), (rx + rw, ry + 52 * j)], 4, INK, .16) for j in range(1, 6)]
    c.new_path(); c.move_to(-440, -310); c.line_to(0, -640); c.line_to(440, -310); c.close_path(); fillc(c, T_(warm[3]))
    # things in the rooms
    rr(c, -400, -70, 190, 50, 10); fill_stroke(c, rgb('BFE1FA'), 9); rr(c, -400, -96, 56, 34, 12); fill_stroke(c, PAPER, 8); rr(c, 330, -190, 66, 186, 14); fill_stroke(c, rgb('8FD6C4'), 9); rr(c, 196, -84, 116, 80, 6); fill_stroke(c, rgb('4C9C94'), 9)
    rr(c, 74, -310, 26, 190, 4); fill_stroke(c, rgb('3F4469'), 8); stove_body(c, 88, -2, 116, fire, t)
    if who: who(c)
    # walls, floors, roof
    for wx in (-430, 416): rr(c, wx, -320, 24, 330, 5); fill_stroke(c, rgb('8D5A42'), lw * .8)
    for wx in (-180, 172): rr(c, wx, -312, 18, 200 - 0, 3); fill_stroke(c, rgb('8D5A42'), lw * .7); d = doors; c.rectangle(wx + 3, -112, 12, 108); fillc(c, mix(T_(.5), rgb('8E6A9E'), d) if d > .1 else INK, .25 + .75 * d); (c.rectangle(wx + 2, -112, 14, 108), c.set_source_rgb(*INK), c.set_line_width(8), c.stroke()) if d > .4 else None
    rr(c, -446, -322, 892, 22, 5); fill_stroke(c, rgb('8D5A42'), lw * .8); rr(c, -470, -8, 940, 30, 6); fill_stroke(c, rgb('6B3C33'), lw)
    q = lambda sg, u, off: (sg * 500 * u, -662 + 390 * u + off + B_ * math.sin(math.pi * min(1, u * 1.1)) * 1.1)
    for sg in (-1, 1): pts = [q(sg, i / 8, 0) for i in range(9)] + [q(sg, i / 8, 34) for i in range(8, -1, -1)]; poly(c, pts); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('5B3530'), lw * .9)
    if roof > .02: h_ = 30 + 170 * roof; pts = [q(-1, 1 - i / 8, -h_ * (.8 if i == 0 else 1)) for i in range(9)] + [q(1, i / 8, -h_ * (.8 if i == 8 else 1)) for i in range(1, 9)] + [q(1, 1 - i / 8, 0) for i in range(9)] + [q(-1, i / 8, 0) for i in range(1, 9)]; poly(c, pts); fill_stroke(c, wh, lw * .9)
    rr(c, 72, -790, 30, 220 - 0, 4); fill_stroke(c, rgb('59608A'), 9); c.restore()
