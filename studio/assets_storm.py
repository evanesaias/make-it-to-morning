"""Set pieces for a tornado night (night 25): a storm that one only sees in the flashes, a moon that could be a face, funnels that turn, a white farmhouse from the front, from inside, cut open and from above, a warning siren on a pole, a window with marks on the glass,
a closet under the stairs with a slatted door, a bicycle helmet, a vacuum cleaner, a street at sunrise, winter wheat with circles in it, and somebody very tall."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake
from assets_sea import pill

def sm25(t, sp, ph=0.0): return math.sin(t * sp + ph)
_c25 = {}
def fade(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
def flash25(t, times):
    """How bright it is at the second t. times: (second, strength). A flash hits, dips, hits again and dies away."""
    v = 0.0
    for t0, s in times:
        u = t - t0
        if u >= 0: v = max(v, s * max(math.exp(-u * 9.0), (.85 * math.exp(-(u - .13) * 5.2) if u >= .13 else 0)))
    return min(1.0, v)

# ---------------- sky and cloud ----------------
HZ25 = 1010      # the flat horizon
def _lump(c, x, y, r, col, lo):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, lo); c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    c.new_path(); c.arc(x - r * .05, y - r * .13, r * .97, 0, 2 * math.pi); fillc(c, mix(lo, col, .55)); c.new_path(); c.arc(x - r * .09, y - r * .24, r * .92, 0, 2 * math.pi); fillc(c, col); c.new_path(); c.arc(x - r * .13, y - r * .44, r * .74, 0, 2 * math.pi); fillc(c, mix(col, (1, 1, 1), .07)); c.restore()
def _storm(kind, w=1500, h=2300, moon_=(750, 578), hole=176):
    """The whole ceiling of cloud, with one gap in it. kind: dark, lit. Blit at (-210, -190)."""
    if (kind, hole) in _c25: return _c25[kind, hole]
    s, c = surface(w, h); hz = HZ25 + 190; L_ = kind == 'lit'; R = random.Random(25)
    sk = ('1A1B4C', '4A479C', '9A92E6', 'E4DCFF', 'D8F5E6') if L_ else ('050818', '0A0F2A', '141B42', '1F2A58', '2A3E60'); vgrad(c, [(p, q) for p, q in zip((0, .30, .62, .88, 1), sk)], 0, hz, w, h)
    if not L_: [(c.new_path(), c.arc(moon_[0] + R.uniform(-150, 150), moon_[1] + R.uniform(-150, 150), R.uniform(1.2, 2.8), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.4, .9))) for _ in range(16)]
    B = []      # the base of the cloud hangs lower on the left and on the right of the middle, where the legs come out
    for row in range(9):
        y = 40 + row * 88
        for i in range(17): x = -60 + i * 101 + R.uniform(-40, 40) + (row % 2) * 48; r = R.uniform(84, 150); B.append((x, y + R.uniform(-26, 26), r))
    for x, y, r in B:
        d = math.hypot(x - moon_[0], y - moon_[1])
        if d < hole + r * .72: k = (hole + r * .72) / max(1, d); x, y = moon_[0] + (x - moon_[0]) * k, moon_[1] + (y - moon_[1]) * k
        base = 760 + 70 * math.exp(-((x - 545) / 130) ** 2) + 70 * math.exp(-((x - 955) / 130) ** 2) + 26 * math.sin(x / 90)
        if y + r > base + 50: y = base + 50 - r
        v = clamp(y / 900); near = clamp(1 - (math.hypot(x - moon_[0], y - moon_[1]) - hole) / 420)
        if L_: col, lo = mix(rgb('5753AE'), rgb('B9B2FA'), .20 + .62 * v + .10 * R.random()), mix(rgb('2C2B70'), rgb('7A74CC'), .15 + .55 * v)
        else: col, lo = mix(mix(rgb('0D1230'), rgb('222B5C'), .25 + .55 * v + .15 * R.random()), rgb('5C6AA6'), .50 * near), mix(rgb('070A1E'), rgb('151C42'), .2 + .5 * v)
        _lump(c, x, y, r, col, lo)
    _c25[kind, hole] = s; return s
def _hem(kind, w=1500, h=2300):
    """The lowest row of the cloud once more, on its own: the funnels hang behind it."""
    if ('hem', kind) in _c25: return _c25['hem', kind]
    s, c = surface(w, h, True); L_ = kind == 'lit'; R = random.Random(77)
    Q = [(-60 + i * 62 + R.uniform(-30, 30), R.uniform(44, 74) if i % 3 else R.uniform(84, 112)) for i in range(27)]; R.shuffle(Q)
    for x, r in Q:
        base = 786 + 30 * math.exp(-((x - 600) / 150) ** 2) + 30 * math.exp(-((x - 900) / 150) ** 2) + 16 * math.sin(x / 80) + R.uniform(-14, 14); v = R.random(); r = min(r, 66 + abs(x - 750) * .16)
        col, lo = (mix(rgb('A59DEC'), rgb('B9B2FA'), v), rgb('837CD2')) if L_ else (mix(rgb('1F2853'), rgb('26305F'), v), rgb('151D44')); _lump(c, x, base - r * .8, r, col, lo)
    _c25['hem', kind] = s; return s
def hem25(c, k, dx=-210, dy=-190):
    c.set_source_surface(_hem('dark'), dx, dy); c.paint()
    if k > .01: c.set_source_surface(_hem('lit'), dx, dy); c.paint_with_alpha(min(1, k))
def ceiling25(c, k, dx=-210, dy=-190, hole=176):
    c.set_source_surface(_storm('dark', hole=hole), dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    if k > .01: c.set_source_surface(_storm('lit', hole=hole), dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(min(1, k))
CR25 = ((-.36, .04, .150, .205), (.36, .04, .150, .205), (.02, .44, .20, .070), (-.62, -.42, .15, .14), (.30, -.62, .20, .17), (.70, .42, .10, .10), (-.66, .50, .11, .10), (-.10, -.46, .10, .09), (.62, -.24, .075, .07), (-.24, .78, .10, .08))
def moon25(c, x, y, r, t=0.0, turn=0.0, tilt=0.0, open_=0.0, look=(0, 0), blink=0.0, lit=1.0, gold=0.0, smile=0.0, halo=1.0, pale=0.0):
    """The moon over the house. Two of its craters are where eyes would be. turn: how far it has turned its face (-1 left, 1 right). open_: the craters open."""
    skin, sh, cr = mix(mix(rgb('F3F0FF'), rgb('BFE0F6'), pale * .5), rgb('FFEFC4'), gold), mix(mix(rgb('C6C9F2'), rgb('A9CDEB'), pale * .6), rgb('FFCF8C'), gold), mix(mix(rgb('B3B8E8'), rgb('9FC4E6'), pale * .6), rgb('F4BC78'), gold)
    if halo > .02: glow(c, x, y, r * 4.6, mix(rgb('AFC0FF'), SUN, gold), .34 * halo); glow(c, x, y, r * 2.1, mix(rgb('DCE2FF'), SUN_L, gold), .42 * halo)
    c.save(); c.translate(x, y); c.rotate(tilt); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fillc(c, skin); c.save(); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip(); c.new_path(); c.arc(-r * .22, -r * .16, r * 1.06, 0, 2 * math.pi); c.rectangle(r * 2, -r * 2, -r * 4, r * 4); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fillc(c, sh); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for i, (cx, cy, a, b) in enumerate(CR25):      # they sit on a ball: they slide and get narrow when it turns
        an = math.asin(max(-.99, min(.99, cx / math.sqrt(max(.05, 1 - cy * cy))))) + turn * .75; px = math.sin(an) * math.sqrt(1 - cy * cy); w = a * max(.12, math.cos(an))
        if math.cos(an) < .02: continue
        if i < 2 and open_ > .02:
            o = open_ * (1 - .92 * blink); oval(c, px * r, cy * r, w * r * 1.22, b * r * 1.22); fillc(c, cr, .75); oval(c, px * r, cy * r, w * r, b * r * max(.05, o)); fillc(c, INK); [(oval(c, (px + .045 + .05 * look[0]) * r, (cy - .07 + .05 * look[1]) * r, w * r * .32, b * r * .24 * o), fillc(c, (1, 1, 1))) if o > .4 else None]
        elif i == 2 and smile > .02: oval(c, px * r, cy * r, w * r, b * r); fillc(c, cr, .85 * (1 - smile)); c.new_path(); c.arc(px * r, (cy - .13) * r, .20 * r, math.pi * .16, math.pi * .84); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(.055 * r); c.set_source_rgba(*INK, smile); c.stroke()
        else: oval(c, px * r, cy * r, w * r, b * r); fillc(c, cr, .85); c.new_path(); c.save(); c.translate(px * r, cy * r); c.scale(w * r * .82, b * r * .82); c.arc(0, 0, 1, .15, 2.7); c.restore(); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(r * .022); c.stroke()
    if open_ > .3: [(oval(c, k * r * .60, r * .36, r * .13, r * .08), fillc(c, rgb('F29BC0'), .5 * open_)) for k in (-1, 1)]
    c.restore(); c.restore()

# ---------------- what comes out of it ----------------
def funnel25(c, x0, y0, w0, x1, y1, w1, t, k=1.0, bend=0.0, seed=1, dust=1.0, stuff=1.0, spin=1.0, tod='night', a=1.0, grow=1.0, knee=.5):
    """A tornado from the cloud (x0, y0, w0 half as wide) to the ground (x1, y1, w1). bend: how far the middle stands out. k: how much light is on it. grow: how far down it has come."""
    if tod == 'night': dk, md, hi, rim = fade('0C1130', '3B3A78', k), fade('161D46', '7772C4', k), fade('25305F', 'CFC8FF', k), fade('4E5E96', 'FFFFFF', k)
    else: dk, md, hi, rim = rgb('B98FB8'), rgb('E4BFD0'), rgb('FFE6D2'), rgb('FFF6E4')
    R = random.Random(seed); N = 34
    def cen(u): b = math.sin(math.pi * u) * bend * (1 + .35 * math.sin(2 * math.pi * u - .6)); w_ = 9 * math.sin(u * 7 - t * 2.2 * spin + seed) * u; return lerp(x0, x1, u) + b + w_, lerp(y0, y1, u)
    wm = lerp(w1, w0, .52)
    def wid(u): return (w1 + (wm - w1) * (1 - u) ** 1.15 + (w0 - wm) * max(0, 1 - u / .30) ** 2.2) * (1 + .045 * math.sin(u * 23 - t * 7 * spin + seed))
    G = clamp(grow); M = max(2, int(N * G)); c.push_group() if a < .99 else None
    for j in range(M):
        u, v = j / N, (j + 1.6) / N; (xa, ya), (xb, yb) = cen(u), cen(min(1, v)); wa, wb = wid(u), wid(min(1, v)); s_ = .5 + .5 * math.sin(u * 17 + t * 6.5 * spin + seed * 2); col = mix(dk, md, .25 + .6 * s_)
        c.new_path(); c.move_to(xa - wa, ya); c.curve_to(xa - wa * .6, ya + wa * .26, xa + wa * .6, ya + wa * .26, xa + wa, ya); c.line_to(xb + wb, yb); c.curve_to(xb + wb * .6, yb + wb * .30, xb - wb * .6, yb + wb * .30, xb - wb, yb); c.close_path(); fillc(c, col)
    for i in range(46):      # wisps that run round the front
        u = (R.random() - t * .16 * spin * R.uniform(.4, 1)) % 1; an = (R.uniform(0, 6.28) + t * spin * lerp(3.2, 8.0, u)) % (2 * math.pi)
        if not .10 < an < 2.5 or u > G - .03: continue
        (x, y), w = cen(u), wid(u); Q = [(x - math.cos(an + q * .14) * w * .97, y + math.sin(an + q * .14) * w * .26) for q in range(6)]; line(c, Q, 2.5 + 5.5 * (w / max(1, w0)) ** .5, hi, .20 + .55 * R.random())
    U = [i / 24 * G for i in range(25)]      # a light edge on the side of the moon
    for s_, al in ((-1, .55), (1, .85)): line(c, [(cen(u)[0] + s_ * wid(u) * .97, cen(u)[1]) for u in U], 5, rim, al * (.35 + .65 * k))
    if G > .97 and dust > .02:
        D = fade('1C2450', '8F88CC', k) if tod == 'night' else rgb('F0CDBE')
        for i in range(30): an = i * 2 * math.pi / 30 + t * 3.6 * spin; q = w1 * R.uniform(1.2, 3.1) * dust; px, py = x1 + math.cos(an) * q, y1 - 8 + math.sin(an) * q * .20 - R.uniform(0, 46) * dust; puff(c, px, py, R.uniform(14, 40) * dust, mix(D, hi, .25 * R.random()), .50)
        if stuff > .02:
            for i in range(9): an = i * .7 + t * (4.2 + .4 * (i % 3)) * spin; q = w1 * (1.8 + .5 * (i % 4)); px, py = x1 + math.cos(an) * q, y1 - 40 - 34 * i + 12 * math.sin(an * 2); (c.save(), c.translate(px, py), c.rotate(an * 2), rr(c, -13, -4, 26, 8, 2), fillc(c, fade('2A3364', '4A3F6A', k), .95), c.restore()) if stuff > i / 9 else None
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
    return cen, wid

# ---------------- flat land ----------------
def _land25(kind, w=1500, h=2300):
    """Fields to the horizon, a water tower, poles, a grain silo. Everything but the houses. Transparent above the horizon."""
    if ('land', kind) in _c25: return _c25['land', kind]
    s, c = surface(w, h, True); hz = HZ25 + 190; R = random.Random(9); P = {'dark': ('0E1534', '0B1129', '131C40', '0A0F26', '1B2650'), 'lit': ('57549E', '3B3A78', '6A66B4', '2E2C62', 'A49DE6'), 'dawn': ('A8799E', '7E5A8C', '9CC07A', '5F9A6A', 'E9E08A')}[kind]
    for i in range(34): x = i * w / 32 + R.uniform(-16, 16); q = R.uniform(16, 44); oval(c, x, hz - q * .35, q * 1.5, q * .8); fillc(c, P[0])
    wx = 1118; line(c, [(wx - 30, hz), (wx - 16, hz - 170)], 6, rgb(P[1])); line(c, [(wx + 30, hz), (wx + 16, hz - 170)], 6, rgb(P[1])); line(c, [(wx, hz), (wx, hz - 170)], 8, rgb(P[1])); line(c, [(wx - 26, hz - 60), (wx + 22, hz - 120)], 3, rgb(P[1])); oval(c, wx, hz - 206, 56, 44); fillc(c, P[1]); poly(c, [(wx - 50, hz - 226), (wx, hz - 268), (wx + 50, hz - 226)]); fillc(c, P[1])
    rr(c, 318, hz - 150, 58, 156, 26); fillc(c, P[1]); rr(c, 384, hz - 112, 46, 116, 21); fillc(c, P[1]); c.rectangle(430, hz - 70, 120, 74); fillc(c, P[1]); poly(c, [(422, hz - 70), (490, hz - 112), (558, hz - 70)]); fillc(c, P[1])
    c.rectangle(0, hz, w, h - hz); lgrad(c, 0, hz, 0, h, ((0, P[2]), (.5, P[3]), (1, P[3]))); c.fill()
    for i in range(26):      # rows that run to the vanishing point
        x = (i - 12.5) * 190; line(c, [(w / 2 + x * .05, hz + 6), (w / 2 + x * 2.2, h)], 5, rgb(P[4]), .16)
    for i in range(150): v = R.random() ** 1.3; y = hz + 10 + (h - hz) * v; x = R.uniform(0, w); q = 6 + 20 * v; line(c, [(x - q * .3, y - q), (x, y), (x + q * .3, y - q * 1.1)], 2 + 2.6 * v, rgb(P[4]), .34)
    _c25['land', kind] = s; return s
def ground25(c, k=0.0, tod='night', dx=-210, dy=-190):
    a = 'dawn' if tod == 'dawn' else 'dark'; c.set_source_surface(_land25(a), dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(-400, -400, W + 800, H + 800); c.fill()
    if tod != 'dawn' and k > .01: c.set_source_surface(_land25('lit'), dx, dy); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(min(1, k))

def wheat25(c, t, k=0.0, tod='night', y=1560, wind=1.0, n=30):
    """Ears of wheat right in front of the camera, bent by the wind."""
    R = random.Random(21)
    for i in range(n):
        x = -90 + i * 1230 / (n - 1) + R.uniform(-20, 20); top = y + R.uniform(-90, 90); q = R.random(); col = fade(fade('070B1E', '0D1330', q), fade('2A2960', '46458C', q), k) if tod == 'night' else mix(rgb('A8A04E'), rgb('EBD27E'), q); b = wind * (84 + 40 * math.sin(t * 5.2 + x * .008) + 14 * math.sin(t * 11 + i)); base = 1980; h = base - top
        P = [((1 - u) ** 3 * x + 3 * (1 - u) ** 2 * u * (x + b * .05) + 3 * (1 - u) * u * u * (x + b * .45) + u ** 3 * (x + b * 1.35), (1 - u) ** 3 * base + 3 * (1 - u) ** 2 * u * (base - h * .42) + 3 * (1 - u) * u * u * (base - h * .86) + u ** 3 * (top + abs(b) * .22)) for u in [j / 12 for j in range(13)]]; line(c, P, 8, col)
        (ax, ay), (hx, hy) = P[-3], P[-1]; a = math.atan2(hy - ay, hx - ax); L_ = 92
        for j in range(7): f = j / 6 * L_; px, py = hx - math.cos(a) * (L_ * .35 - f), hy - math.sin(a) * (L_ * .35 - f) + (f / L_) ** 2 * 14; r_ = 8 * (1 - .45 * j / 6); [oval(c, px - math.sin(a) * m * r_ * .8, py + math.cos(a) * m * r_ * .8, 15, r_ * .75, a + m * .45) or fillc(c, col) for m in (-1, 1)]; line(c, [(px, py), (px + math.cos(a - .25) * 30, py + math.sin(a - .25) * 30)], 2.4, col, .8)
def farmhouse25(c, x, y, s, t=0.0, lit=.6, win=1.0, wins=None, door=0.0, who=None, vane=0.0, shake_=0.0, porch=1.0, sil=None):
    """A white wooden house with a porch and a weather vane. x, y: the ground under its middle; s: width of the walls. win: light behind all windows; wins: a list of five instead (upper left, upper middle, upper right, lower left, lower right). who(c): drawn in the upper middle window, 0,0 its middle, one unit its height."""
    c.save(); c.translate(x, y); c.rotate(shake_); c.scale(s, s); lw = .014; ink = mink(lit); q = lambda col: mt(col, lit); fs = lambda col, m=1.0: fill_stroke(c, q(col), lw * m, ink); c.set_line_join(cairo.LINE_JOIN_ROUND); W_ = wins or [win] * 5
    rr(c, .24, -1.18, .10, .30, .01); fs('B4574A'); rr(c, .22, -1.20, .14, .05, .01); fs('8E3F3A')
    c.rectangle(-.50, -.80, 1.0, .80); fs('F4F1FA'); [line(c, [(-.49, -.80 + .057 * i), (.49, -.80 + .057 * i)], .005, q('B9BCDC'), .9) for i in range(1, 14)]
    poly(c, [(-.58, -.78), (-.36, -1.04), (.36, -1.04), (.58, -.78)]); fs('8E3B46'); [line(c, [(-.56 + .11 * i, -.785), (-.35 + .069 * i, -1.035)], .005, ink, .35) for i in range(1, 11)]
    poly(c, [(-.19, -.80), (0, -1.12), (.19, -.80)]); fs('F4F1FA'); poly(c, [(-.235, -.79), (0, -1.175), (.235, -.79), (.19, -.79), (0, -1.10), (-.19, -.79)]); fs('8E3B46', .8)
    def window(wx, wy, ww, wh, on, fn=None):
        rr(c, wx - ww / 2, wy - wh / 2, ww, wh, .006); fill_stroke(c, mix(q('28305E'), rgb('FFD98A'), .95 * on), lw, ink); (glow(c, wx, wy, ww * 1.6, rgb('FFD27A'), .45 * on) if on > .05 else None)
        if fn: c.save(); rr(c, wx - ww / 2, wy - wh / 2, ww, wh, .006); c.clip(); c.translate(wx, wy); c.scale(wh, wh); fn(c); c.restore()
        line(c, [(wx, wy - wh / 2), (wx, wy + wh / 2)], .009, ink); line(c, [(wx - ww / 2, wy), (wx + ww / 2, wy)], .009, ink); rr(c, wx - ww * .62, wy + wh / 2 - .004, ww * 1.24, .022, .005); fs('DADCF0', .7)
        for m in (-1, 1): rr(c, wx + m * ww * .74 - ww * .17, wy - wh / 2, ww * .34, wh, .006); fs('3E6E8E', .7)
    window(-.32, -.60, .125, .185, W_[0]); window(0, -.86, .125, .185, W_[1], who); window(.32, -.60, .125, .185, W_[2]); window(-.33, -.25, .125, .20, W_[3]); window(.33, -.25, .125, .20, W_[4])
    rr(c, -.085, -.37, .17, .37, .008); fill_stroke(c, q('23294F'), lw, ink)
    if door > .02: c.save(); rr(c, -.085, -.37, .17, .37, .008); c.clip(); lgrad(c, 0, -.37, 0, 0, ((0, 'FFD98A', .9 * win), (1, 'FFB85E', .9 * win))); c.paint() if win > .05 else None; c.restore()
    dw = .17 * (1 - .82 * door); rr(c, -.085, -.37, dw, .37, .008); fs('C93A48'); (c.new_path(), c.arc(-.085 + dw * .84, -.18, .012, 0, 2 * math.pi), fill_stroke(c, q('FFC93A'), lw * .6, ink))
    if porch:
        poly(c, [(-.54, -.40), (-.46, -.50), (.46, -.50), (.54, -.40)]); fs('8E3B46'); [(rr(c, a - .015, -.40, .030, .40, .004), fs('F4F1FA', .7)) for a in (-.50, -.17, .17, .50)]; rr(c, -.55, -.035, 1.10, .05, .006); fs('B9BCDC'); [(line(c, [(a, -.13), (b, -.13)], .022, ink), line(c, [(a, -.13), (b, -.13)], .010, q('F4F1FA')), [line(c, [(lerp(a, b, i / 6), -.13), (lerp(a, b, i / 6), -.03)], .009, ink) for i in range(1, 6)]) for a, b in ((-.50, -.17), (.17, .50))]
    c.save(); c.translate(-.24, -1.06); line(c, [(0, .02), (0, -.16)], .014, ink); c.translate(0, -.15); a = math.cos(vane); line(c, [(-.09 * a, 0), (.09 * a, 0)], .014, ink); poly(c, [(.13 * a, 0), (.08 * a, -.026), (.08 * a, .026)]); fillc(c, ink); path(c, ('M', -.05 * a, -.01), ('C', -.06 * a, -.08, .0, -.10, .02 * a, -.06), ('C', .05 * a, -.10, .08 * a, -.08, .06 * a, -.05), ('C', .05 * a, -.03, .02 * a, -.01, .02 * a, -.01), 'Z'); fillc(c, ink); c.restore()
    if sil is not None: pass
    c.restore()
def gnome25(c, x, y, s, lit=.7, t=0.0, look=0.0, up=0.0):
    """A garden gnome. s: height. up: it has put its head back and looks at the sky."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = .035; ink = mink(lit); q = lambda col: mt(col, lit); fs = lambda col, m=1.0: fill_stroke(c, q(col), lw * m, ink); c.set_line_join(cairo.LINE_JOIN_ROUND)
    [(rr(c, m * .13 - .11, -.07, .22, .09, .04), fs('5A3A2A', .8)) for m in (-1, 1)]; path(c, ('M', -.24, -.03), ('C', -.30, -.30, -.20, -.46, 0, -.46), ('C', .20, -.46, .30, -.30, .24, -.03), 'Z'); fs('2F8FE0'); rr(c, -.26, -.20, .52, .07, .02); fs('3A3F70', .8); rr(c, -.05, -.205, .10, .08, .02); fs('FFC93A', .6)
    [(c.new_path(), c.arc(m * .235, -.24, .055, 0, 2 * math.pi), fs('F3C6A5', .8)) for m in (-1, 1)]
    c.translate(0, -.42); c.rotate(-.62 * up); c.translate(0, .42); fx, fy = .05 * up, -.045 * up
    c.new_path(); c.arc(0, -.50, .165, 0, 2 * math.pi); fs('F3C6A5'); path(c, ('M', -.17 + fx, -.48 + fy), ('C', -.20 + fx, -.28 + .06 * up, -.08 + fx, -.16 + .04 * up, 0 + fx * 1.6, -.14 + .02 * up), ('C', .08 + fx, -.16 + .04 * up, .20 + fx, -.28 + .06 * up, .17 + fx * .4, -.48 + fy), ('C', .08 + fx, -.41 + fy, -.08 + fx, -.41 + fy, -.17 + fx, -.48 + fy), 'Z'); fs('F4F1FA', .8)
    (c.new_path(), c.arc(fx, -.455 + fy, .036, 0, 2 * math.pi), fs('E8A07E', .6)); path(c, ('M', -.205, -.56), ('C', -.12, -.63, .12, -.63, .205, -.56), ('L', .04, -1.0), 'Z'); fs('E23A44')
    for m in (-1, 1): oval(c, m * .068 + fx + .02 * look, -.520 + fy, .021, .027); fillc(c, ink); (oval(c, m * .068 + fx + .02 * look + .006, -.530 + fy, .008, .009), fillc(c, (1, 1, 1))) if lit > .5 else None
    c.restore()
def marker25(c, x, y, s, rot): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .16, -s, s * .32, s * .95, s * .06); fill_stroke(c, rgb('E23A44'), s * .07, INK); rr(c, -s * .10, -s * 1.22, s * .20, s * .26, s * .05); fill_stroke(c, PAPER, s * .06, INK); c.restore()
def eyes25(c, x, y, r, t, k, g=.5, dark=.0, wide=1.0, look=(0, 0)):
    """His eyes from close up. In the light of a flash there is one of them in each eye."""
    for m in (-1, 1):
        ex, ey, a, b = x + m * r * .37, y + r * .06, r * .235 * wide, r * .285 * wide; oval(c, ex, ey, a, b); fill_stroke(c, mix((1, 1, 1), rgb('8E98D8'), dark), r * .06, INK)
        c.save(); oval(c, ex, ey, a * .97, b * .97); c.clip()
        if k > .03:
            c.push_group(); lgrad(c, 0, ey - b, 0, ey + b, ((0, '6A64BE', 1), (.62, 'E4DCFF', 1), (.63, '57549E', 1), (1, '2E2C62', 1))); c.paint(); funnel25(c, ex, ey - b, a * .80, ex + m * a * .10, ey + b * .52, a * .17, t, .0, m * a * .12, 3 + m, dust=.7, stuff=0); c.pop_group_to_source(); c.paint_with_alpha(min(1, k * 1.6))
        if k < .97: oval(c, ex + look[0] * a * .3, ey + look[1] * b * .3, a * .40, a * .47); fillc(c, INK, 1 - min(1, k * 1.2))
        c.new_path(); c.arc(ex + a * .34, ey - b * .42, a * .13, 0, 2 * math.pi); fillc(c, (1, 1, 1), .95); c.restore(); oval(c, ex, ey, a, b); c.set_source_rgb(*INK); c.set_line_width(r * .055); c.stroke()
def lights25(c, t, x, k=0.0, hz=930, off=True):
    """A plain at night, with the lights of the farms and the town. x: something stands in front of them and one sees it only because they are gone; behind it they stay dark."""
    vgrad(c, [(0, fade('03050F', '5753AE', k)), (1, fade('070B1D', 'E4DCFF', k))], 0, hz, W + 600, H); R = random.Random(8); [(c.new_path(), c.arc(R.uniform(-60, 1140), R.uniform(300, 820), R.uniform(1.4, 3), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.25, .7))) for _ in range(46)]; c.rectangle(-300, hz, W + 600, H); fillc(c, fade('05070F', '3B3A78', k))
    for i in range(24):
        px = -20 + i * 48 + R.uniform(-14, 14); py = hz - R.uniform(4, 34); q = R.uniform(9, 17)
        if off and px < x: continue
        kind = R.random(); glow(c, px, py, q * 4.2, rgb('FFD27A' if kind > .3 else 'FF8A5A'), .55); rr(c, px - q * .55, py - q * .6, q * 1.1, q * 1.2, 2); fillc(c, 'FFE2A0' if kind > .3 else 'FFB08C')
        if kind > .75: line(c, [(px, py), (px, hz + 4)], 2.5, rgb('0C1020'))
    s_ = 1.0; b = fade('020309', '3A3676', k); m = lambda u: 34 + 128 * (1 - u) ** 1.7 + 6 * math.sin(u * 20 - t * 9); P = [(x - m(u / 20) + 40 * (1 - u / 20), lerp(-60, hz + 8, u / 20)) for u in range(21)] + [(x + m(u / 20) + 40 * (1 - u / 20), lerp(-60, hz + 8, u / 20)) for u in range(20, -1, -1)]; poly(c, P); fillc(c, b)
    for i in range(10): puff(c, x + 60 * math.sin(i * 2.1 + t * 5), hz - 6 - 9 * (i % 3), 30, b, .9)
def bolt25(c, x, y, h, seed=1, a=1.0, w=9):
    """A fork of lightning from (x, y), h long."""
    R = random.Random(seed); P = [(x, y)]
    for i in range(9): P.append((P[-1][0] + R.uniform(-.13, .13) * h, y + h * (i + 1) / 9))
    B = [P[4]]; [B.append((B[-1][0] + R.uniform(.03, .10) * h * (1 if seed % 2 else -1), B[-1][1] + h * .075)) for _ in range(4)]
    for Q, m in ((P, 1), (B, .55)): line(c, Q, w * m * 3.4, rgb('B9B2FF'), .30 * a); line(c, Q, w * m, (1, 1, 1), a)

# ---------------- the picture that the film begins with ----------------
GN25 = (338, 1202, 92)      # where the gnome stands
LEG = dict(l=(398, 566, 178, 176, 1180, 34, -40), r=(682, 566, 178, 904, 1180, 34, 40))
def master25(c, t, k, moon_=1.0, turn=0.0, legs=(1, 1), house=1.0, win=1.0, wins=None, tod='night', vane=0.0, bolts=0.0, who=None, s=300, stuff=1.0, open_=0.0, blink=0.0, look=(0, 0), spread=0.0, gn=True, my=388, mr=96, wheat=True):
    """Two tornadoes, a house, a moon. All of somebody is in this picture."""
    ceiling25(c, k); soft(c, 540, my, 330, 330, rgb('8FA2EE'), .20 * (1 - k)); moon25(c, 540, my, mr, t, turn, open_=open_, blink=blink, look=look, halo=1 - .35 * k)
    if bolts > .02: bolt25(c, 86, 640, 380, 3, bolts); bolt25(c, 1010, 610, 400, 6, bolts, 7)
    ground25(c, k)
    for side, g in zip('lr', legs):
        x0, y0, w0, x1, y1, w1, b = LEG[side]
        if g > .02: funnel25(c, x0, y0, w0, x1 + (-spread if side == 'l' else spread), y1, w1, t, k, b, 3 if side == 'l' else 8, grow=g, stuff=stuff)
    hem25(c, k)
    if house: farmhouse25(c, 540, 1190, s, t, .42 + .50 * k, win, wins, vane=vane, who=who)
    if gn: gnome25(c, *GN25, .42 + .5 * k)
    if wheat: wheat25(c, t, k)

# ---------------- the siren ----------------
def siren25(c, x, y, s, ang=0.0, lit=.7, wave=0.0, t=0.0, pole=True):
    """An ordinary warning siren: a horn that turns on top of a wooden pole. x, y: the pivot; s: length of the horn; ang: where the horn points (0 at us, pi/2 right). wave: how loud it is."""
    ink = mink(lit); q = lambda col: mt(col, lit); lw = s * .035; c.set_line_join(cairo.LINE_JOIN_ROUND)
    if pole:
        rr(c, x - s * .10, y + s * .16, s * .20, s * 9, s * .03); fill_stroke(c, q('7A5C48'), lw, ink); [line(c, [(x - s * .05 + s * .05 * (i % 2), y + s * (.5 + .55 * i)), (x - s * .05 + s * .05 * (i % 2), y + s * (.74 + .55 * i))], s * .012, ink, .5) for i in range(12)]
        rr(c, x + s * .08, y + s * 1.10, s * .34, s * .46, s * .03); fill_stroke(c, q('C9CFE4'), lw, ink); poly(c, [(x + s * .27, y + s * 1.18), (x + s * .19, y + s * 1.36), (x + s * .25, y + s * 1.36), (x + s * .22, y + s * 1.48), (x + s * .33, y + s * 1.29), (x + s * .27, y + s * 1.29)]); fillc(c, q('FFC93A'))
        [(rr(c, x - s * .24, y + s * (2.1 + .7 * i), s * .48, s * .05, s * .02), fill_stroke(c, q('B9BCDC'), lw * .7, ink)) for i in range(4)]
    rr(c, x - s * .17, y + s * .02, s * .34, s * .22, s * .05); fill_stroke(c, q('8E95B8'), lw, ink)
    sx, cz = math.sin(ang), math.cos(ang); Y = y - s * .30; bx, fx = x - sx * s * .52, x + sx * s * .62; r0, r1 = s * .17, s * .46
    def mouth(front):
        oval(c, fx, Y, max(.07, abs(cz)) * r1, r1); fill_stroke(c, q('E2B23C'), lw, ink)
        if front: oval(c, fx, Y, max(.05, abs(cz)) * r1 * .86, r1 * .86); fillc(c, mix(q('5A3A20'), INK, .35)); oval(c, fx - sx * s * .05, Y, max(.04, abs(cz)) * r1 * .44, r1 * .44); fillc(c, INK); [(oval(c, fx, Y, max(.05, abs(cz)) * r1 * .86 * f, r1 * .86 * f), c.set_source_rgba(*q('F6D27A'), .45), c.set_line_width(lw * .5), c.stroke()) for f in (.62, .82)]
    if cz < 0: mouth(False)
    poly(c, [(bx, Y - r0), (fx, Y - r1), (fx, Y + r1), (bx, Y + r0)]); fill_stroke(c, q('F2C24E'), lw, ink); line(c, [(bx, Y - r0 * .5), (fx, Y - r1 * .5)], s * .03, (1, 1, 1), .35 * lit) if abs(sx) > .25 else None
    oval(c, bx, Y, max(.10, abs(cz)) * r0 * 1.2, r0 * 1.25); fill_stroke(c, q('D59A2E'), lw, ink)
    if cz < 0: rr(c, bx - s * .13, Y - s * .13, s * .26, s * .26, s * .06); fill_stroke(c, q('8E95B8'), lw, ink)
    if cz >= 0: mouth(True)
    if wave > .02:
        for i in range(4):
            u = (t * 1.5 + i / 4) % 1; d = s * (.35 + 2.0 * u); px, py = fx + sx * d, Y; a = wave * (1 - u) * .85; c.save(); c.translate(px, py); c.scale(max(.25, abs(cz)) if abs(sx) > .3 else 1, 1); c.new_path()
            a0 = 0 if sx >= 0 else math.pi
            if abs(sx) > .3: c.arc(-sx * d * .55, 0, r1 * (.9 + 1.5 * u), a0 - .75, a0 + .75)
            else: c.arc(0, 0, r1 * (1.05 + 1.7 * u), 0, 2 * math.pi)
            c.restore(); c.set_source_rgba(1, .95, .80, a); c.set_line_width(s * .05 * (1 - .4 * u)); c.stroke()

# ---------------- by day, when one sees them coming ----------------
def day25(c, t, x=770, g=.0, hz=850, night=0.0):
    """The same field at noon, with a thin funnel far away that nobody could miss."""
    vgrad(c, [(0, '5FA8EC'), (.5, 'A9D8F8'), (1, 'FFF3D2')], -200, hz, W + 600, H); c.save(); c.translate(-300, 0); c.restore()
    glow(c, 230, 560, 900, rgb('FFF6D0'), .7); R = random.Random(12)
    for row, (yy, rr_, co, lo) in enumerate(((250, 120, 'F4F7FF', 'C3CDE8'), (330, 104, 'CBD5EE', '98A6CC'), (400, 84, '8E9CC6', '66739F'))):
        for i in range(11): px = 330 + i * 92 + R.uniform(-26, 26) + row * 12; _lump(c, px, yy + R.uniform(-22, 22) + 46 * (max(0, 1 - (px - 330) / 260)), rr_ * R.uniform(.75, 1.1), rgb(co), rgb(lo))
    funnel25(c, x, 380, 74, x - 60, hz + 6, 9, t, 1, 26, 5, dust=1.6, stuff=0, tod='night'); c.rectangle(-300, hz, W + 600, H); lgrad(c, 0, hz, 0, hz + 620, ((0, 'CDE08A'), (.3, '9CCB6A'), (1, '5FA456'))); c.fill()
    for i in range(20): px = (i - 9.5) * 150; line(c, [(540 + px * .08, hz + 4), (540 + px * 2.3, hz + 760)], 5, rgb('FFF6C8'), .28)
    for i in range(18): px = i * 72 - 60; oval(c, px, hz - 3, 40, 15 + 6 * math.sin(i * 1.7)); fillc(c, '6FAE68')

# ---------------- the window, from inside ----------------
def pane25(c, x, y, w, h, t, k, g, marks=0.0, rain=1.0, spots=True, land=True, tod='night', mk=(.29, .71), foot=None):
    """What one sees through the glass. g: 0 far away, 1 in front of the house. They stay at the same two places of the glass and only get bigger."""
    c.save(); rr(c, x, y, w, h, 10); c.clip(); hz = y + h * .64; L_ = k
    lgrad(c, 0, y, 0, hz, ((0, fade('060A1E', '4A479C', L_)), (.6, fade('0F1738', '9A92E6', L_)), (1, fade('22305A', 'E4DCFF', L_)))); c.paint()
    R = random.Random(5)
    for i in range(16): px = x - 40 + i * (w + 80) / 15; q = R.uniform(.13, .22) * w; col, lo = fade('1C254F', 'A59DEC', L_), fade('11183A', '6A64BE', L_); _lump(c, px, y - q * .2 + R.uniform(-.06, .07) * h, q, col, lo)
    c.rectangle(x, hz, w, h); lgrad(c, 0, hz, 0, y + h, ((0, fade('131C40', '6A66B4', L_)), (1, fade('0A0F26', '2E2C62', L_)))); c.fill(); [oval(c, x + i * w / 14, hz - 3, w * .05, h * .014 + 3 * math.sin(i * 1.9)) or fillc(c, fade('0E1534', '57549E', L_)) for i in range(15)]
    wx, wz = x + w * .50, fade('0B1129', '3B3A78', L_); [line(c, [(wx + m * w * .018, hz), (wx + m * w * .010, hz - h * .10)], 4, wz) for m in (-1, 1)]; oval(c, wx, hz - h * .125, w * .040, h * .034); fillc(c, wz); poly(c, [(wx - w * .036, hz - h * .140), (wx, hz - h * .172), (wx + w * .036, hz - h * .140)]); fillc(c, wz)      # the water tower stands still
    for m, sd in ((0, 3), (1, 8)):
        cx = x + w * mk[m]; hw = lerp(.040, .185, g) * w; fy = lerp(hz + 2, y + h * 1.16, g ** 1.3); s_ = -1 if m == 0 else 1; funnel25(c, cx - s_ * hw * .55, y + h * .04, hw * 1.7, cx, fy, hw * .42, t, L_, s_ * hw * .35, sd, dust=lerp(.8, 1.2, g), stuff=.6)
    if rain > .02:
        for i in range(34):
            px, v = R.random(), R.uniform(.5, 1.3); py = (R.random() + t * v * .22) % 1; X_, Y_ = x + px * w + 5 * math.sin(py * 9 + i), y + py * h; line(c, [(X_, Y_ - 26 * v), (X_, Y_)], 2.6, (.80, .88, 1), (.16 + .26 * L_) * rain); puff(c, X_, Y_, 4.4, (.88, .94, 1), (.35 + .4 * L_) * rain)
    c.restore()
    if marks > .01:
        for j, (m, s_) in enumerate(((0, -1), (0, 1), (1, -1), (1, 1))):
            q = clamp(marks * 4 - j)
            if q > 0: cx = x + w * (mk[m] + s_ * .062); y0, y1 = y + h * .22, y + h * .70; line(c, [(cx, y0), (cx + 3 * s_, lerp(y0, y1, q))], 15, rgb('7A1220')); line(c, [(cx, y0), (cx + 3 * s_, lerp(y0, y1, q))], 9, rgb('FF4A55'))
def window25(c, x, y, w, h, t, k, g, marks=0.0, room=None, curtains=1.0, sway=0.0, globe=True, rattle=0.0):
    """A bedroom window at night. k: how bright the flash is."""
    jx, jy = rattle * 6 * math.sin(t * 61), rattle * 4 * math.sin(t * 53 + 1); c.save(); c.translate(jx, jy); pane25(c, x, y, w, h, t, k, g, marks); fr, ed = fade('5A6296', 'F4F1FA', .25 + .75 * k), INK
    for bx, by, bw, bh in ((x - 34, y - 34, w + 68, 40), (x - 34, y - 34, 40, h + 68), (x + w - 6, y - 34, 40, h + 68)): rr(c, bx, by, bw, bh, 8); fill_stroke(c, fr, 7, ed)
    rr(c, x + w / 2 - 11, y, 22, h, 4); fill_stroke(c, fr, 6, ed); rr(c, x, y + h * .46, w, 20, 4); fill_stroke(c, fr, 6, ed); rr(c, x - 60, y + h - 4, w + 120, 50, 10); fill_stroke(c, fr, 8, ed)
    if globe:      # a little house in a snow globe: somebody looks in from above there, too
        gx, gy, q = x + w * .86, y + h - 6, w * .070; c.new_path(); c.arc(gx, gy - q * 1.25, q, 0, 2 * math.pi); fill_stroke(c, fade('33407A', 'CFE3FF', .2 + .8 * k), 6, ed); poly(c, [(gx - q * .42, gy - q * .72), (gx - q * .42, gy - q * 1.15), (gx, gy - q * 1.55), (gx + q * .42, gy - q * 1.15), (gx + q * .42, gy - q * .72)]); fillc(c, fade('8E4A66', 'E23A44', k)); rr(c, gx - q * .8, gy - q * .55, q * 1.6, q * .55, 5); fill_stroke(c, fade('6A4A3A', 'B98A5E', k), 6, ed)
    c.restore()
    if curtains > .01:
        for m in (-1, 1):
            X0 = x + w / 2 + m * (w / 2 + 120); X1 = x + w / 2 + m * (w / 2 - 40 * curtains + sway * 22 * math.sin(t * 2.4 + m)); cu = fade('4A2A50', 'D8506E', .25 + .6 * k); path(c, ('M', X0, y - 70), ('L', X1, y - 70), ('C', X1 + m * 8, y + h * .35, X1 - m * 26, y + h * .55, X1 + m * 62, y + h * .74), ('C', X1 + m * 20, y + h * .85, X1 - m * 10, y + h + 90, X1 - m * 6, y + h + 150), ('L', X0, y + h + 150), 'Z'); fill_stroke(c, cu, 8, ed); [line(c, [(lerp(X0, X1, f), y - 60), (lerp(X0, X1 + m * 50, f), y + h * .74), (lerp(X0, X1, f), y + h + 140)], 5, INK, .28) for f in (.25, .5, .75)]
    rr(c, x - 150, y - 104, w + 300, 26, 13); fill_stroke(c, fade('6A4A3A', 'C99A66', .3 + .7 * k), 7, ed); [(c.new_path(), c.arc(x + w / 2 + m * (w / 2 + 158), y - 91, 24, 0, 2 * math.pi), fill_stroke(c, fade('8A6A3A', 'F2C24E', .3 + .7 * k), 7, ed)) for m in (-1, 1)]
def wall25(c, k, col=('151B3E', '6E6AB0')):
    a, b = fade(col[0], col[1], k), fade('0C1130', '4A4790', k); vgrad(c, [(0, a), (1, b)], 0, H, W + 600, H); c.save()
    for i in range(16): c.rectangle(-150 + i * 92, -200, 40, H + 400); fillc(c, (1, 1, 1), .020 + .03 * k)
    c.restore()

# ---------------- from above, to see where it is going ----------------
def swirltop25(c, x, y, r, t, a=1.0, col='E4DCFF', dk='3B3A78'):
    """A tornado from above."""
    glow(c, x, y, r * 1.9, rgb('9A92E6'), .45 * a); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, rgb(dk), r * .06, INK)
    for i in range(5):
        P = [(x + math.cos(i * 1.2566 + t * 5 + u * 3.4) * r * (.12 + .84 * u), y + math.sin(i * 1.2566 + t * 5 + u * 3.4) * r * (.12 + .84 * u)) for u in [j / 14 for j in range(15)]]; line(c, P, r * .10, rgb(col), .9 * a)
    c.new_path(); c.arc(x, y, r * .15, 0, 2 * math.pi); fillc(c, INK)
def rooftop25(c, x, y, s, lit=.6, tod='night', rot=0.0):
    """The farmhouse from above. s: its width."""
    q = lambda col: mt(col, lit); ink = mink(lit); lw = s * .022; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); lw = .022
    rr(c, -.56, .22, 1.12, .20, .01); fill_stroke(c, q('B54A58'), lw, ink); poly(c, [(-.58, -.36), (.58, -.36), (.58, .28), (-.58, .28)]); fill_stroke(c, q('8E3B46'), lw, ink); poly(c, [(-.58, -.36), (.58, -.36), (.34, -.04), (-.34, -.04)]); fill_stroke(c, q('A84854'), lw * .8, ink); poly(c, [(-.58, .28), (.58, .28), (.34, -.04), (-.34, -.04)]); fill_stroke(c, q('8E3B46'), lw * .8, ink)
    [line(c, [(-.50 + .125 * i, .27), (-.30 + .075 * i, -.03)], .006, ink, .4) for i in range(9)]; poly(c, [(-.18, .30), (0, .02), (.18, .30)]); fill_stroke(c, q('C25A66'), lw * .8, ink); rr(c, .24, -.20, .13, .11, .01); fill_stroke(c, q('B4574A'), lw * .8, ink); rr(c, .27, -.175, .07, .06, .005); fillc(c, ink); c.restore()
def sight25(c, t, k, side=0.0):
    """Two lines from the house to them. What stays on its line and grows is on its way to you."""
    vgrad(c, [(0, '1B2250'), (1, '10163A')], 0, H, W, H); [line(c, [(x, -50), (x, H)], 4, rgb('3B4684'), .34) for x in range(30, W, 84)]; hx, hy = 540, 1040
    for m in (-1, 1):
        ax, ay = 540 + m * 290, 420; x, y = lerp(ax, hx + m * 96, k), lerp(ay, hy - 150, k); line(c, [(hx + m * 46, hy - 70), (ax + m * 8, ay - 40)], 9, rgb('FFC93A'), .9); [(poly(c, [(px - 18, py - 16), (px, py + 16), (px + 18, py - 16)], False), c.set_line_width(11), c.set_source_rgba(*rgb('FF5A5F'), .95), c.stroke()) for px, py in [(lerp(x, hx + m * 46, f), lerp(y, hy - 70, f)) for f in [((j / 3 + t * 1.3) % 1) for j in range(3)]] if py > y + 60 and py < hy - 90]; swirltop25(c, x, y, lerp(66, 128, k), t * m)
    rooftop25(c, hx, hy, 210, .95)

# ---------------- the house, cut open ----------------
def cut25(c, x, y, s, t, k=0.0, lamp=1.0, door=0.0, him=None, dots=0.0, wind=0.0, closetlit=0.0):
    """The farmhouse without its front wall: the bedroom with the window upstairs, the stairs, the closet under them. x, y: ground under its middle; s: width. him(c, X): X(px, py) turns house places into picture places."""
    ink = INK; lw = s * .012; q = lambda col, m=1.0: mt(col, .42 + .5 * k + .10 * lamp); X = lambda px, py: (x + px * s, y + py * s); B = lambda a, b, w, h, col, m=1.0, r=.004: (rr(c, x + a * s, y + b * s, w * s, h * s, r * s), fill_stroke(c, q(col), lw * m, ink))
    B(.24, -1.52, .10, .30, 'B4574A'); poly(c, [X(-.60, -1.02), X(-.34, -1.40), X(.34, -1.40), X(.60, -1.02)]); fill_stroke(c, q('8E3B46'), lw, ink)
    B(-.52, -1.04, 1.04, 1.04, '6E78B8'); B(-.50, -1.02, 1.0, .50, 'C98AA0', .6); B(-.50, -.50, 1.0, .50, 'E2B984', .6)      # the two floors
    [line(c, [X(-.50, -1.02 + .10 * i), X(.50, -1.02 + .10 * i)], s * .004, ink, .16) for i in range(1, 5)]
    B(.16, -.95, .24, .28, '28305E'); c.save(); rr(c, x + .16 * s, y - .95 * s, .24 * s, .28 * s, 3); c.clip(); c.set_source_rgba(*fade('10183C', 'D8D0FF', k)); c.paint(); [(poly(c, [X(a - .05, -.96), X(a + .05, -.96), X(a + .016, -.68), X(a - .016, -.68)]), fillc(c, fade('1C254F', '6A64BE', k))) for a in (.225, .335)]; c.restore(); line(c, [X(.28, -.95), X(.28, -.67)], s * .010, ink); line(c, [X(.16, -.81), X(.40, -.81)], s * .010, ink)
    B(-.44, -.66, .34, .13, 'F4F1FA'); B(-.46, -.79, .05, .26, '8A5A3C'); B(-.42, -.70, .10, .07, 'BFE0F6'); B(-.30, -.67, .20, .10, '4F8FD8')      # a bed
    B(-.52, -.52, .58, .035, '8A5A3C'); B(.34, -.52, .18, .035, '8A5A3C')
    poly(c, [X(.40, -.02), X(.40, -.50), X(-.08, -.02)]); fill_stroke(c, q('6A4632'), lw * .8, ink)      # under the stairs
    N_ = 9
    for i in range(N_): a, b = lerp(-.10, .40, i / N_), lerp(-.02, -.50, i / N_); B(a, b - .055, .075, .055, 'B98A5E', .6)
    line(c, [X(-.12, -.24), X(.34, -.68)], s * .016, ink); line(c, [X(-.12, -.24), X(.34, -.68)], s * .007, q('F4F1FA'))
    B(.17, -.235, .15, .215, 'F4F1FA', .8); [line(c, [X(.185, -.215 + .024 * i), X(.305, -.215 + .024 * i)], s * .007, q('9AA3C8')) for i in range(9)]; (c.new_path(), c.arc(*X(.300, -.12), s * .010, 0, 2 * math.pi), fill_stroke(c, q('FFC93A'), lw * .5, ink))
    if closetlit > .02: rr(c, x + .17 * s, y - .235 * s, .15 * s, .215 * s, 3); fillc(c, 'FFD27A', .5 * closetlit); glow(c, *X(.245, -.12), s * .24, rgb('FFD27A'), .5 * closetlit)
    B(-.46, -.17, .26, .10, '4FA08E'); B(-.48, -.25, .05, .18, '4FA08E'); B(-.22, -.21, .04, .14, '4FA08E'); B(-.46, -.24, .24, .08, '5FB4A2'); line(c, [X(-.40, -.50), X(-.40, -.44)], s * .008, ink); poly(c, [X(-.44, -.40), X(-.36, -.40), X(-.38, -.45), X(-.42, -.45)]); fill_stroke(c, mix(q('F2C24E'), rgb('FFF1B8'), lamp), lw * .6, ink)
    if lamp > .05: glow(c, *X(-.40, -.38), s * .34, rgb('FFD27A'), .40 * lamp)
    B(-.56, -.035, 1.12, .05, 'B9BCDC')
    if dots > .01:
        P = [(.28, -.62), (.40, -.60), (.36, -.56), (.10, -.28), (-.10, -.09), (-.02, -.055), (.10, -.055), (.235, -.055)]; D = [0]; [D.append(D[-1] + math.dist(P[i], P[i + 1])) for i in range(len(P) - 1)]
        for j in range(26):
            f = j / 25
            if f > dots: break
            d = f * D[-1]; i = max(n for n in range(len(D)) if D[n] <= d + 1e-9); i = min(i, len(P) - 2); v = (d - D[i]) / (D[i + 1] - D[i]); puff(c, *X(lerp(P[i][0], P[i + 1][0], v), lerp(P[i][1], P[i + 1][1], v)), s * .0105, rgb('FFE27A'), 1)
    if him: him(c, X)
    return X
def route25(f):
    """Where he is on his way down. f: 0 at the window, 1 in front of the closet."""
    P = [(.28, -.52), (.37, -.52), (.36, -.53), (-.06, -.09), (-.08, -.035), (.10, -.035), (.235, -.035)]; D = [0]; [D.append(D[-1] + math.dist(P[i], P[i + 1])) for i in range(len(P) - 1)]; d = clamp(f) * D[-1]; i = min(max(n for n in range(len(D)) if D[n] <= d + 1e-9), len(P) - 2); v = (d - D[i]) / max(1e-6, D[i + 1] - D[i]); return lerp(P[i][0], P[i + 1][0], v), lerp(P[i][1], P[i + 1][1], v), (1 if P[i + 1][0] >= P[i][0] else -1)

# ---------------- in the closet ----------------
def vac25(c, x, y, s, lit=.6, t=0.0, look=0.0, tip=0.0, sleepy=0.0):
    """A round old vacuum cleaner. Its two switches look like eyes. x, y: ground; s: height."""
    c.save(); c.translate(x, y); c.rotate(tip); c.scale(s, s); ink = mink(lit); q = lambda col: mt(col, lit); fs = lambda col, m=1.0: fill_stroke(c, q(col), .030 * m, ink)
    path(c, ('M', .36, -.70), ('C', .62, -1.10, .95, -.92, .86, -.52), ('C', .80, -.24, .72, -.14, .78, -.02)); c.set_line_width(.125); c.set_source_rgb(*ink); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_line_width(.078); c.set_source_rgb(*q('5A628E')); c.stroke(); rr(c, .62, -.06, .34, .07, .02); fs('3A3F70')
    [(c.new_path(), c.arc(a, -.05, .07, 0, 2 * math.pi), fs('3A3F70')) for a in (-.30, .30)]; path(c, ('M', -.44, -.10), ('C', -.50, -.62, -.34, -.92, 0, -.92), ('C', .34, -.92, .50, -.62, .44, -.10), 'Z'); fs('D8404E'); rr(c, -.47, -.18, .94, .11, .03); fs('3A3F70'); path(c, ('M', -.30, -.62), ('C', -.28, -.80, -.14, -.86, -.02, -.86)); c.set_line_width(.035); c.set_source_rgba(1, 1, 1, .5 * lit); c.stroke(); rr(c, -.16, -1.02, .32, .12, .05); fs('3A3F70')
    for m in (-1, 1): c.new_path(); c.arc(m * .15, -.50, .085, 0, 2 * math.pi); fs('F4F1FA', .8); c.new_path(); c.arc(m * .15 + .025 * look, -.50 + .02, .038, 0, 2 * math.pi); fillc(c, ink)
    if sleepy > .02: [(c.rectangle(m * .15 - .10, -.60, .20, .11 * sleepy), fillc(c, q('B4303E'))) for m in (-1, 1)]
    line(c, [(-.07, -.33), (.07, -.33)], .028, ink); c.restore()
def bikehelm25(c, x, y, r, tilt=0.0, lit=1.0, k=1.0, col='F4F1FA'):
    """A bicycle helmet over the cap. x, y, r: the head."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.translate(0, -(1 - k) * r * 1.9); c.scale(r, r); ink = mink(lit); q = lambda a: mt(a, lit); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if k > .9: line(c, [(-.95, -.40), (-.60, .60), (-.12, 1.0)], .10, ink); line(c, [(.95, -.40), (.60, .60), (-.12, 1.0)], .10, ink); line(c, [(-.95, -.40), (-.60, .60), (-.12, 1.0)], .05, q('4A5290')); line(c, [(.95, -.40), (.60, .60), (-.12, 1.0)], .05, q('4A5290')); rr(c, -.24, .94, .24, .13, .04); fill_stroke(c, q('3A3F70'), .05, ink)
    path(c, ('M', -1.20, -.46), ('C', -1.28, -1.30, -.66, -1.74, .02, -1.74), ('C', .74, -1.74, 1.30, -1.26, 1.20, -.46), ('C', .70, -.72, -.70, -.72, -1.20, -.46), 'Z'); fill_stroke(c, q(col), .115, ink)
    for a, b, d, e in ((-.60, -1.02, .155, .30), (0, -1.16, .165, .34), (.60, -1.02, .155, .30)): c.save(); c.translate(a, b); c.rotate(a * .42); rr(c, -d, -e, 2 * d, 2 * e * .86, d); fill_stroke(c, q('4A5290'), .07, ink); c.restore()
    line(c, [(-1.13, -.62), (-.4, -.80), (.4, -.80), (1.13, -.62)], .09, q('E23A44')); c.restore()
def slats25(c, x0, x1, y0, y1, n, k, col=(.86, .90, 1), off=0.0, th=.42, dark=.34, slope=0.0, a=1.0):
    """Light through a slatted door: bars across everything. Between the bars it is dark."""
    st = (y1 - y0) / n; c.save(); c.rectangle(-400, -400, W + 800, H + 800); c.clip()
    c.rectangle(-400, -400, W + 800, H + 800); c.set_source_rgba(.02, .03, .10, dark); c.fill(); c.set_operator(cairo.OPERATOR_ADD)
    for i in range(-1, n + 1):
        y = y0 + (i + off) * st
        if y0 - st * .5 < y < y1: poly(c, [(x0, y), (x1, y + slope), (x1, y + st * th + slope), (x0, y + st * th)]); c.set_source_rgba(*col, .42 * k * a); c.fill()
    c.restore()
def closet25(c, t, lit=.45, jolt=0.0, vac=True, look=0.0, coats=1.0, tip=0.0, vx=868, fall=0.0, sleepy=0.0):
    """Under the stairs: one sees the steps from below. jolt: everything jumps."""
    ink = mink(lit); q = lambda col: mt(col, lit); vgrad(c, [(0, q('6B5470')), (1, q('4A3A5C'))], 0, H, W + 600, H); [line(c, [(x, -200), (x, 1300)], 6, ink, .45) for x in range(-160, 1300, 132)]
    P = [(-200, -300), (1300, -300)]; n = 8
    for i in range(n): a, b = lerp(1190, -150, i / n), lerp(230, 1090, i / n); P += [(a, b), (a, b + 108)]
    P += [(-200, 1200)]; poly(c, P); fill_stroke(c, q('9A7050'), 12, ink)
    for i in range(n): a, b = lerp(1190, -150, i / n), lerp(230, 1090, i / n); line(c, [(a - 8, b + 104), (a - 160, b + 104)], 6, (1, 1, 1), .13)
    c.rectangle(-300, 1236, W + 600, 900); lgrad(c, 0, 1236, 0, 1700, ((0, q('6A4632')), (1, q('3A2636')))); c.fill(); line(c, [(-300, 1236), (W + 300, 1236)], 9, ink); [line(c, [(540 + (i - 5) * 150, 1240), (540 + (i - 5) * 300, 1920)], 5, ink, .4) for i in range(11)]
    j = abs(math.sin(t * 31)) * jolt
    line(c, [(620, 470), (1240, 470)], 20, ink); line(c, [(620, 470), (1240, 470)], 9, q('B9BCDC'))
    if coats > .02:
        for i, (a, col) in enumerate(((716, '3E6E8E'), (842, 'C08A3A'), (972, '6A4A8E'))): sw = .05 * math.sin(t * 2.2 + i) + .10 * j * (1 if i % 2 else -1); c.save(); c.translate(a, 474); c.rotate(sw); line(c, [(0, -16), (0, 24)], 8, ink); path(c, ('M', -14, 22), ('C', -70, 40, -82, 70, -80, 130), ('L', -86, 520), ('L', 86, 520), ('L', 80, 130), ('C', 82, 70, 70, 40, 14, 22), 'Z'); fill_stroke(c, q(col), 9, ink); line(c, [(0, 40), (0, 510)], 6, ink, .6); [(c.new_path(), c.arc(14, 130 + 100 * m, 7, 0, 2 * math.pi), fillc(c, ink)) for m in range(4)]; c.restore()
    line(c, [(980, 1240 - 14 * j), (1040, 640)], 24, ink); line(c, [(980, 1240 - 14 * j), (1040, 640)], 13, q('C99A66')); poly(c, [(930, 1246), (956, 1120), (1024, 1126), (1052, 1246)]); fill_stroke(c, q('E0B44C'), 8, ink)
    if vac: vac25(c, vx, 1262 - 26 * j, 250, lit + .18, t, look, tip, sleepy)

# ---------------- moonlight that looks for something ----------------
def beam25(c, x, y0, tx, ty, w, a=1.0, k=1.0):
    """A shaft of pale light from (x, y0) to a spot of half-width w at (tx, ty)."""
    c.save(); c.set_operator(cairo.OPERATOR_ADD); poly(c, [(x - w * .30, y0), (x + w * .30, y0), (tx + w, ty), (tx - w, ty)]); lgrad(c, 0, y0, 0, ty, ((0, (.62, .72, 1), .10 * a), (.7, (.72, .80, 1), .26 * a), (1, (.86, .92, 1), .36 * a))); c.fill()
    poly(c, [(x - w * .14, y0), (x + w * .14, y0), (tx + w * .62, ty), (tx - w * .62, ty)]); lgrad(c, 0, y0, 0, ty, ((0, (.62, .72, 1), .08 * a), (1, (.90, .95, 1), .22 * a))); c.fill(); c.restore(); soft(c, tx, ty, w * 1.35, w * 1.35 * k, (.90, .95, 1), .50 * a)

# ---------------- the morning ----------------
def dawnsky25(c, t, hz=900, sun=(210, 0), k=1.0):
    vgrad(c, [(0, '6E9BE0'), (.45, 'BFC6F0'), (.75, 'FFD9C0'), (1, 'FFE9AE')], -300, hz, W + 600, H); x, y = sun[0], hz + sun[1]; sun_(c, x, y, 92, t, k); rays(c, x, y, t, .07 * k, 16, rgb('FFF3C0'))
    for i, (cx, cy, q) in enumerate(((820, 420, 60), (930, 440, 44), (730, 446, 40), (180, 360, 40), (270, 372, 30), (980, 620, 34), (900, 628, 26))): X_ = cx + 8 * math.sin(t * .4 + i); oval(c, X_, cy, q * 2.1, q * .62); fillc(c, 'FFF3EA', .75)
HOUSES25 = (('F4F1FA', '8E3B46'), ('BFE0D8', '4A5290'), ('FFE2A8', '7A4C5E'), ('F6C4C0', '3E6E8E'), ('C9D4F4', '8A5A3C'), ('E8F0C0', '5E4A8E'))
def little25(c, x, y, s, i=1, lit=1.0, win=0.0, t=0.0):
    """A small house on the same street."""
    ink = mink(lit); q = lambda col: mt(col, lit); lw = s * .018; col, roof = HOUSES25[i % 6]; f = lambda co, m=1.0: fill_stroke(c, q(co), lw * m, ink); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rr(c, x + s * .20, y - s * 1.12, s * .11, s * .30, 3); f('B4574A'); c.rectangle(x - s * .42, y - s * .62, s * .84, s * .62); f(col); poly(c, [(x - s * .52, y - s * .60), (x, y - s * 1.08), (x + s * .52, y - s * .60)]); f(roof); (c.new_path(), c.arc(x, y - s * .76, s * .065, 0, 2 * math.pi), f('BFE0F6', .8))
    for m in (-.25, .25): rr(c, x + m * s - s * .085, y - s * .46, s * .17, s * .20, 3); fill_stroke(c, mix(q('BFE0F6'), rgb('FFD98A'), win), lw * .8, ink); line(c, [(x + m * s, y - s * .46), (x + m * s, y - s * .26)], lw * .5, ink); rr(c, x + m * s - s * .10, y - s * .25, s * .20, s * .06, 3); f('5FA456', .6); [(c.new_path(), c.arc(x + m * s - s * .07 + s * .035 * j, y - s * .265, s * .017, 0, 2 * math.pi), fillc(c, q(('FF5A5F', 'FFC93A', 'F29BC0')[j % 3]))) for j in range(5)]
    rr(c, x - s * .075, y - s * .34, s * .15, s * .34, 3); f(('C93A48', 'F2C24E', '3E6E8E', '5FA456', '8A5A3C', 'D8506E')[i % 6], .8)
def mailbox25(c, x, y, s, lit=1.0): ink = mink(lit); rr(c, x - s * .05, y - s * .62, s * .10, s * .62, 2); fill_stroke(c, mt('8A5A3C', lit), s * .04, ink); rr(c, x - s * .26, y - s * .95, s * .52, s * .34, s * .14); fill_stroke(c, mt('C9CFE4', lit), s * .045, ink); line(c, [(x + s * .18, y - s * .80), (x + s * .18, y - s * 1.12), (x + s * .30, y - s * 1.12)], s * .06, rgb('E23A44'))
def street25(c, t, pan=0.0, hz=880, sun=(150, -30), ticks=None):
    """The whole street in the morning, and nothing is missing. pan: how far the camera has gone to the right."""
    dawnsky25(c, t, hz, sun); [oval(c, i * 80 - 60, hz - 4, 62, 26 + 9 * math.sin(i * 2.3)) or fillc(c, '8FB487') for i in range(18)]; c.rectangle(-300, hz, W + 600, H); lgrad(c, 0, hz, 0, hz + 330, ((0, 'CFE08A'), (1, '8CC46A'))); c.fill(); c.save(); c.translate(-pan, 0)
    for i in range(8):
        x = 120 + i * 420; little25(c, x, 1050, 330, i + 1, 1, 0, t); poly(c, [(x - 24, 1050), (x + 24, 1050), (x + 52, 1200), (x - 40, 1200)]); fillc(c, 'E8DCC8'); [(line(c, [(x + 170 + 30 * j, 1112), (x + 170 + 30 * j, 1060)], 15, INK), line(c, [(x + 170 + 30 * j, 1112), (x + 170 + 30 * j, 1060)], 8, PAPER)) for j in range(3)]; mailbox25(c, x - 124, 1196, 96)
        if ticks: k = ticks - i * .22; tick_(c, x, 610 + 8 * math.sin(t * 3 + i), 54, k)
    c.rectangle(-200, 1200, 4200, 900); fillc(c, '8E88A8'); c.rectangle(-200, 1200, 4200, 20); fillc(c, 'D8D0DC'); [(rr(c, -150 + 190 * i, 1330, 100, 16, 5), fillc(c, 'FFF3D2', .9)) for i in range(20)]; c.restore()

def crop25(c, x, y, r, seed=1, k=1.0, sh=1.0, tod='dawn'):
    """A round place where the wheat lies flat, all of it turned the same way."""
    if k <= .01: return
    g, d, l_ = ('E9CF7C', 'A98A3E', 'FFF0B4') if tod == 'dawn' else ('4E5A96', '252E60', '8A94D0'); R = random.Random(seed); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, d, .9 * k); c.new_path(); c.arc(x + r * .03 * sh, y + r * .045 * sh, r * .95, 0, 2 * math.pi); fillc(c, g, k); c.save(); c.new_path(); c.arc(x + r * .03 * sh, y + r * .045 * sh, r * .95, 0, 2 * math.pi); c.clip()
    for i in range(int(64)):
        a0 = R.uniform(0, 6.28); q0 = r * math.sqrt(R.uniform(.01, .96)); P = [(x + math.cos(a0 + j * .13) * (q0 + j * r * .012), y + math.sin(a0 + j * .13) * (q0 + j * r * .012)) for j in range(8)]; line(c, P, r * R.uniform(.018, .040), rgb(l_ if i % 2 else d), (.75 if i % 2 else .42) * k)
    c.restore()
def _farm25(w=1500, h=2300):
    """His house and the field round it, from above, without the circles."""
    if 'farm' in _c25: return _c25['farm']
    s, c = surface(w, h); vgrad(c, [(0, 'D8BC62'), (1, 'C9A94E')], 0, h, w, h); R = random.Random(4)
    for i in range(80): x = i * 19.5; line(c, [(x, 0), (x + 3 * math.sin(i), h)], 6, rgb('F2DC92' if i % 2 else 'B4943E'), .55)
    for i in range(900): x, y = R.uniform(0, w), R.uniform(0, h); line(c, [(x, y), (x + 2, y - 11)], 3, rgb('FFF0B4' if R.random() < .5 else '9C7E34'), .6)
    c.rectangle(0, 1560, w, 250); fillc(c, '8E88A8'); c.rectangle(0, 1548, w, 14); fillc(c, 'E8DCC8'); [(rr(c, 20 + 150 * i, 1678, 84, 13, 5), fillc(c, 'FFF3D2')) for i in range(11)]; c.rectangle(0, 1810, w, 600); fillc(c, '8CC46A')
    rr(c, 540, 830, 420, 730, 30); fillc(c, '7DBB5E'); rr(c, 552, 842, 396, 718, 24); fillc(c, '94CC6E'); [(c.rectangle(552 + 66 * i, 842, 33, 718), fillc(c, (1, 1, 1), .07)) for i in range(6)]; poly(c, [(728, 1120), (772, 1120), (780, 1560), (720, 1560)]); fillc(c, 'E8DCC8')
    for i in range(14): x, y = (548, 850 + 52 * i) if i % 2 else (952, 850 + 52 * i); c.new_path(); c.arc(x, y, 24 + 5 * math.sin(i * 2), 0, 2 * math.pi); fillc(c, '4E8E4C'); c.new_path(); c.arc(x - 5, y - 6, 16, 0, 2 * math.pi); fillc(c, '6CB05A')
    _c25['farm'] = s; return s
def farm25(c, t, k=1.0, him=None, house=True, ring=True, night=0.0, r=150):
    """The house from above in the morning, with a circle on each side."""
    c.set_source_surface(_farm25(), -210, -190); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); [(oval(c, 540 + m * 372, 770, r * 1.0, r * 1.0), crop25(c, 540 + m * 372, 770, r, 3 + m, k)) for m in (-1, 1)]
    if house: poly(c, [(660, 660), (790, 700), (790, 930), (560, 930)]); fillc(c, (.30, .20, .30), .22); rooftop25(c, 540, 780, 236, 1)
    if ring: c.new_path(); c.arc(408, 958, 15, 0, 2 * math.pi); fillc(c, 'D8D08A'); c.new_path(); c.arc(408, 958, 15, 0, 2 * math.pi); c.set_source_rgba(*rgb('5E8E48'), .8); c.set_line_width(3.5); c.stroke()      # something stood here
    if him: him(c)

WALK25 = [(-330, -620), (-150, -500), (20, -420), (210, -395), (330, -290), (330, -150), (200, -60), (80, -20), (0, 0), (-60, 70), (-160, 190), (-190, 330), (-90, 460), (80, 520), (260, 560), (420, 660)]
def _along(P, d):
    D = [0]; [D.append(D[-1] + math.dist(P[i], P[i + 1])) for i in range(len(P) - 1)]
    if d >= D[-1]: return None
    i = max(n for n in range(len(D)) if D[n] <= d); i = min(i, len(P) - 2); v = (d - D[i]) / (D[i + 1] - D[i]); a = math.atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0]); return lerp(P[i][0], P[i + 1][0], v), lerp(P[i][1], P[i + 1][1], v), a
def _county25(w=2000, h=2600):
    """Fields, a road, a stream, a village: the whole neighbourhood from very high up. Middle: his house."""
    if 'county' in _c25: return _c25['county']
    s, c = surface(w, h); R = random.Random(31); cx, cy = w / 2, h / 2; c.set_source_rgb(*rgb('B9CF7A')); c.paint(); cols = ('E3C974', 'CDB45C', 'A9CC74', '8FBE6A', 'EFDC98', 'BBD586', '7DB062', 'D9BE6C')
    for j in range(15):
        for i in range(12):
            x, y = i * 172 - 20 + (j % 2) * 40, j * 178 - 30; co = cols[R.randrange(8)]; poly(c, [(x + 5, y + 5), (x + 168, y + 9), (x + 164, y + 172), (x + 8, y + 170)]); fillc(c, co); up = R.random() < .5; [line(c, [(x + 14 + 20 * q, y + 14), (x + 14 + 20 * q, y + 164)] if up else [(x + 14, y + 14 + 19 * q), (x + 160, y + 14 + 19 * q)], 3.5, (1, 1, 1), .20) for q in range(8)]
    P = [(cx - 1100, cy + 330), (cx - 600, cy + 250), (cx - 340, cy + 330), (cx - 60, cy + 300), (cx + 260, cy + 210), (cx + 560, cy + 260), (cx + 1100, cy + 120)]; line(c, P, 58, rgb('5E8E48'), .5); line(c, P, 42, rgb('6FB4E8')); line(c, P, 12, rgb('CDEBFF'), .8)
    for Q in ([(cx - 1100, cy + 96), (cx - 300, cy + 84), (cx + 300, cy + 90), (cx + 1100, cy + 60)], [(cx + 470, cy - 1400), (cx + 440, cy - 300), (cx + 480, cy + 1400)]): line(c, Q, 26, rgb('E8DCC8')); line(c, Q, 17, rgb('8E88A8'))
    for i in range(120):
        x, y = R.uniform(0, w), R.uniform(0, h)
        if abs(x - cx) < 90 and abs(y - cy) < 90: continue
        q = R.uniform(9, 18); c.new_path(); c.arc(x + 4, y + 5, q, 0, 2 * math.pi); fillc(c, '2E5E3A', .35); c.new_path(); c.arc(x, y, q, 0, 2 * math.pi); fillc(c, '4E8E4C'); c.new_path(); c.arc(x - q * .25, y - q * .3, q * .62, 0, 2 * math.pi); fillc(c, '74B45E')
    _c25['county'] = s; return s
def print25(c, x, y, r, seed, k=1.0):
    """One of its footprints from very high up."""
    if k <= .02: return
    r *= max(.05, out_back(k, 2)); c.new_path(); c.arc(x, y, r + 3.4, 0, 2 * math.pi); fillc(c, '6E4E22', .92); crop25(c, x, y, r, seed, 1)
ROOFS25 = [(-250, -585, 1), (-60, -560, 3), (110, -300, 2), (430, -390, 4), (225, -210, 1), (120, -150, 5), (420, -60, 2), (-150, 10, 3), (150, 34, 1), (-300, 130, 4), (-60, 210, 5), (-330, 260, 2), (-40, 380, 3), (-250, 470, 1), (60, 420, 2), (190, 640, 5), (330, 480, 4), (-400, -300, 5), (-230, -260, 2), (-410, -90, 1), (300, 300, 3), (420, 420, 1), (-420, 620, 4)]
def trail25(c, t, z, walk=1.0, cx=540, cy=770):
    """Very high up: a trail of round prints, left, right, left, right, between the houses and over the stream. The camera sees it z times as big as life."""
    c.save(); c.translate(cx, cy); c.scale(z, z); c.set_source_surface(_county25(), -1000, -1300); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
    D = 0; n = 0; side = 1
    while True:
        q = _along(WALK25, D)
        if q is None or n / 34 > walk: break
        x, y, a = q
        if math.hypot(x, y) > 52: print25(c, x - math.sin(a) * 25 * side, y + math.cos(a) * 25 * side, 23, n, clamp((walk * 34 - n) / 1.2))
        D += 50; n += 1; side = -side
    [print25(c, m * 42, -2, 23, 50 + m, 1) for m in (-1, 1)]
    for x, y, i in [(0, 0, 0)] + ROOFS25: poly(c, [(x + 12, y - 12), (x + 26, y - 4), (x + 26, y + 16), (x - 8, y + 16)]); fillc(c, (.25, .18, .30), .28); col = HOUSES25[i % 6][1]; rr(c, x - 15, y - 11, 30, 22, 2); fill_stroke(c, rgb(col), 2.2, INK); line(c, [(x - 15, y), (x + 15, y)], 1.6, INK); rr(c, x + 5, y - 8, 5, 5, 1); fillc(c, 'FFB98A')
    c.restore()

def gust25(c, pts, w, al=.8, col=(1, 1, 1)): [line(c, [(x + q * w, y + q * w * .8) for x, y in pts], w * .5 * (1 - .22 * q), rgb(col) if isinstance(col, str) else col, al * (1 - .3 * q)) for q in range(2)]
def body25(c, lumps, col=('FFF6EC', 'E9CFE4', 'C9AEDB'), sun=-1):
    """Cloud as somebody would wear it: light on the side of the sun."""
    for x, y, r in lumps: c.new_path(); c.arc(x, y, r + 7, 0, 2 * math.pi); fillc(c, 'A98CC6', .55)
    for x, y, r in lumps: _lump(c, x, y, r, rgb(col[0]), rgb(col[1]))
def _bez(P, n=40):
    out = []
    for i in range(n + 1):
        u = i / n; Q = list(P)
        while len(Q) > 1: Q = [(lerp(a[0], b[0], u), lerp(a[1], b[1], u)) for a, b in zip(Q, Q[1:])]
        out.append(Q[0])
    return out
def windarm25(c, P, w0, w1, t, seed=1, tod='dawn', spin=1.0, k=1.0):
    """An arm that is a thin whirlwind. P: control points from the shoulder to the hand."""
    dk, md, hi = (rgb('B98FC8'), rgb('E6C6E0'), rgb('FFF6EA')) if tod == 'dawn' else (fade('0C1130', '3B3A78', k), fade('161D46', '7772C4', k), fade('4E5E96', 'FFFFFF', k)); Q = _bez(P, 44); n = len(Q) - 1; w = lambda u: lerp(w0, w1, u ** .8) * (1 + .07 * math.sin(u * 26 - t * 8 * spin + seed))
    for i, (x, y) in enumerate(Q): c.new_path(); c.arc(x, y, w(i / n) + 5, 0, 2 * math.pi); fillc(c, dk, 1)
    for i, (x, y) in enumerate(Q): u = i / n; c.new_path(); c.arc(x, y, w(u), 0, 2 * math.pi); fillc(c, mix(dk, md, .35 + .6 * (.5 + .5 * math.sin(u * 24 + t * 7 * spin + seed))))
    for q in range(6):
        u = ((q / 6 + t * .22 * spin) % 1) * .90; i = int(u * n); (x, y), (x2, y2) = Q[i], Q[min(n, i + 2)]; a = math.atan2(y2 - y, x2 - x); ww = w(u); nx, ny = -math.sin(a), math.cos(a); line(c, [(x + nx * ww * f + math.cos(a) * ww * .45 * (1 - f * f), y + ny * ww * f + math.sin(a) * ww * .45 * (1 - f * f)) for f in (-.85, -.5, 0, .5, .85)], ww * .16, hi, .85)
def giant25(c, t, x=540, k=1.0, bow=0.0, wave=0.0, open_=1.0, look=(0, 1), blink=0.0, gnome=True, legs=1.0, smile=.8, arms=1.0, foot=1180, pet=0.0):
    """Somebody made of weather: two funnels to stand on, a cloud for a coat, two thin whirlwinds for arms, the moon for a head. bow: how far it bends down. foot: where the ground is."""
    hy = lerp(352, 500, bow); hr = lerp(96, 150, bow); yy = lerp(0, 40, bow); br = 1 + .012 * math.sin(t * 1.6)
    for m in (-1, 1): funnel25(c, x + m * 112, 650, 122, x + m * 356, foot, 36, t, 1, m * 34, 3 if m < 0 else 8, dust=.8, stuff=0, tod='dawn', spin=.6, grow=legs)
    def arm(m):
        if wave and m > 0: P, h = [(x + 130, 560 + yy), (x + 300, 660), (x + 380, 560), (x + 372 + 34 * math.sin(t * 7), 400)], (x + 372 + 34 * math.sin(t * 7), 380)
        elif pet and m > 0: h = (lerp(x + 262, x + 70, pet), lerp(850, 822 + 10 * math.sin(t * 6), pet)); P = [(x + 130, 540 + yy), (x + 400, 640), (x + 330, 800), h]
        else: P, h = [(x + m * 130, 540 + yy), (x + m * 380, 600), (x + m * 350, 760), (x + m * 262, 850)], (x + m * 262, 856)
        windarm25(c, P, 50, 22, t, 2 + m, spin=.8); [_lump(c, h[0] + dx, h[1] + dy, q, rgb('FFF6EC'), rgb('E3C8E4')) for dx, dy, q in ((-18 * m, 16, 22), (10 * m, 22, 24), (0, 0, 34))]
    if arms > .5: [arm(m) for m in (-1, 1) if not (pet and m > 0)]
    body25(c, [(x + dx * br, y + yy * (1 - (y - 480) / 260), r) for dx, y, r in ((-62, 470, 100), (62, 470, 100), (-176, 664, 70), (176, 664, 70), (-136, 590, 104), (136, 590, 104), (0, 560, 156), (-108, 676, 70), (108, 676, 70), (-36, 690, 74), (44, 688, 72))])
    if arms > .5 and pet: arm(1)
    moon25(c, x, hy + yy, hr, t, 0, .05 * math.sin(t * 1.3), open_, look, blink, pale=.4, halo=.55, smile=smile, gold=.25)
    if gnome: c.save(); c.translate(x + hr * .42, hy + yy - hr * .88); c.rotate(.42 + .05 * math.sin(t * 1.3)); gnome25(c, 0, 0, hr * .72, 1, t, 0); c.restore()
