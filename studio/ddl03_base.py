"""Dusty Disasters DL03: the Tacoma Narrows Bridge, told by wind speed. Timeline, helpers and set pieces: a bridge that can gallop and twist, the view along its road, a slice of it, a wind gauge, a strip of paper."""
import sys, re
import widescreen
from dd_kit import *
import dd_kit as K
import script_ddl03 as SCR
G = .10
HOLD = dict(open1=.55, open2=.55, open3=.45, open4=.50, open5=2.0, one1=.45, one2=.45, one3=.50, one4=.60, one5=.45, one6=.95, two1=.45, two2=.40, two3=.50, two4=.60, two5=.65, two6=.25, brd1=.45, two8=1.0,
 thr1=.45, thr2=.50, thr3=.50, thr4=.60, thr5=.55, thr6=1.1, fou1=.45, fou2=.45, far1=.60, fou4=.45, fou5=.50, fou6=1.1, fiv1=.40, fiv2=.25, bro1=.50, fiv4=.60, fiv5=.70, coa1=.45, fiv7=.55, fiv8=.70, fiv9=.70, fiv10=.70, fiv11=1.0, fiv12=1.3,
 six1=.50, six2=.60, six3=.55, six4=.50, six5=.60, six6=.55, six7=1.0, sev1=.45, sev2=.50, sev3=.75, sev4=.55, sev5=.95, sev6=.15, moi1=.60, sev8=1.0, end1=.60, end2=.65, end3=.55, end4=.60, end5=.95, end6=.75, tol1=2.6)
GAP = dict(open1=.25, one1=.50, two1=.50, thr1=.55, fou1=.55, fiv1=.60, six1=.60, sev1=.55, end1=.55, brd1=.15, far1=.15, bro1=.15, coa1=.20, moi1=.15, tol1=.45, fiv12=.40)
PLAN = [(k, GAP.get(k, G), HOLD[k]) for k, _, _ in SCR.LINES]
L, TOTAL = timeline('ddl03', PLAN, .06); TOTAL = round(TOTAL * 12) / 12
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word, [w for w, _, _ in L[key].words]); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.30, n=1, lead=.08): return max(0.001, out_back((since(key, word, n) + lead) / d, 2)) if since(key, word, n) + lead > 0 else 0

class At:
    def __init__(s, c, x, y, z=1.0, rot=0, sx=None): z = max(.01, z); s.a = (c, x, y, z, rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx if sx else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Fade:
    def __init__(s, c, a): s.c, s.a = c, a
    def __enter__(s): s.c.push_group()
    def __exit__(s, *q): s.c.pop_group_to_source(); s.c.paint_with_alpha(clamp(s.a))
def light(c, x, y, r, col=rgb('FFE9A8'), a=.6): g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def dim(c, a, col=(.08, .10, .15)): c.set_source_rgba(*col, a); c.rectangle(0, 0, W, H); c.fill()
def flat(c, pts, col, a=1): c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*col, a); c.fill()
sin, cos, pi = math.sin, math.cos, math.pi

# ---------- colours ----------
FOG, FOG2, SLATE, DEEP, INDIGO = rgb('D3DCE0'), rgb('AFC0CB'), rgb('6F8397'), rgb('3D4F66'), rgb('27344A'); SEA, SEA2, SEA3 = rgb('3F8490'), rgb('2F6A78'), rgb('214F5E')
BR, BR2, BR3, ROAD, ROAD2 = rgb('9CBFA6'), rgb('6E9A84'), rgb('46705F'), rgb('7C7683'), rgb('5B5664'); LEMON, CORAL, RED, STEEL, IRON = rgb('F7DA45'), rgb('EB6F4E'), rgb('C93F33'), rgb('8E9BA8'), rgb('3A414D')
PINE, PINE2, WOOD, WOOD2, LAMP, BLUEP, CHALK = rgb('4C7264'), rgb('365649'), rgb('B07F4F'), rgb('7C5230'), rgb('FFE7A0'), rgb('2F5FA8'), rgb('EAF2F8'); ROSE, TWEED, GRASS, ORANGE = rgb('E8A79A'), rgb('9A7B52'), rgb('93A869'), rgb('D8583A')

# ---------- wind ----------
def gust(c, t, y0=80, y1=900, n=9, v=900, a=.75, col=WHITE, seed=1, w=8, curl=True):
    """Wind as long cut strokes with a curl at the front; v is how fast they cross."""
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(y0, y1); l = r.uniform(240, 560); q = r.uniform(.75, 1.25); x = (r.uniform(0, 2900) + t * v * q) % 2900 - 500; P = [(x - l + l * k / 10, y + 9 * sin(k * .9 + t * 3 + i)) for k in range(11)]
        if curl: R = 26 * q; P += [(x + R * sin(b), y + 9 * sin(9 + t * 3 + i) - R + R * cos(b)) for b in [j * .55 for j in range(1, 9)]]
        line(c, [(p[0] + 4, p[1] + 6) for p in P], w * q, INKY, a * .16); line(c, P, w * q, col, a)
def leaves(c, t, n=14, v=700, seed=3, col=(CORAL, LEMON, TWEED)):
    r = random.Random(seed)
    for i in range(n):
        x = (r.uniform(0, 2300) + t * v * r.uniform(.7, 1.3)) % 2300 - 200; y = r.uniform(120, 860) + 50 * sin(t * 3 + i * 2)
        with At(c, x, y, r.uniform(.6, 1.2), t * 5 + i): cut(c, [(-26, 0), (-6, -13), (22, -4), (30, 2), (4, 13)], col[i % len(col)], sh=.7, sd=i)
def gauge(c, x, y, r, v, big=True, rot=0, shake=0.0, t=0, k=1.0):
    """The wind gauge. v: miles an hour, 0 to 120."""
    ang = lambda q: math.radians(150 + 240 * clamp(q, -4, 128) / 120)
    with At(c, x, y, r / 200 * min(1.08, k), rot):
        disc(c, 0, 0, 226, IRON, 30, sh=1.6, jit=1.2); disc(c, 0, 0, 200, CREAM, 30, sh=0, edge=0, jit=.6)
        for a, b, q in ((0, 40, BR), (40, 80, LEMON), (80, 120, CORAL)): c.new_path(); c.arc(0, 0, 170, ang(a), ang(b)); c.set_source_rgb(*q); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
        for i in range(13): a = ang(i * 10); q = 150 if i % 2 else 138; line(c, [(q * cos(a), q * sin(a)), (182 * cos(a), 182 * sin(a))], 5 if i % 2 else 8, NAVY)
        for i in range(0, 121, 40): a = ang(i); ink(c, str(i), 106 * cos(a), 106 * sin(a) + 14, 40, NAVY)
        ink(c, 'MILES AN HOUR', 0, 172 - 42, 25, BROWN)
        if big: ink(c, str(int(round(max(0, v)))), 0, 98, 66, RED)
        a = ang(v + shake * (2.2 * sin(t * 21) + 1.6 * sin(t * 33))); cut(c, [(-26 * cos(a) - 9 * sin(a), -26 * sin(a) + 9 * cos(a)), (150 * cos(a), 150 * sin(a)), (-26 * cos(a) + 9 * sin(a), -26 * sin(a) - 9 * cos(a))], RED, sh=.6, jit=0); disc(c, 0, 0, 19, IRON, 12, sh=.4)
def chapter(c, t, v, s, v0=0, face_=None):
    """The gauge swings in from the left, the needle finds the speed of the chapter; next to it, its name on a strip."""
    k = out_back(ramp(t, .10, .50), 1.2) - ease(ramp(t, 3.5, 3.85)) * 1.3
    if .05 < t < 3.9 and k > -.2:
        x = 250 - 620 * (1 - k); w = width(s, 62) + 110; slab(c, x + 100, 190, x + 170 + w, 296, CREAM, sh=1.1, sd=8); ink(c, s, x + 205, 266, 62, NAVY, 'l')
        gauge(c, x, 240, 150, lerp(v0, v, out_back(ramp(t, .45, 1.05), 2.2)), shake=.5, t=t) if v is not None else fan(c, x, 250, .62, t)
def fan(c, x, y, s, t, on_=1.0, turn=1.0):
    """The machine that makes the wind: a big propeller in a ring."""
    with At(c, x, y, s): 
        disc(c, 0, 0, 236, IRON, 28, sh=1.6); disc(c, 0, 0, 206, INDIGO, 28, sh=0, edge=0)
        with At(c, 0, 0, 1, t * 9 * on_): [cut(c, [(14 * cos(a) - 10 * sin(a), 14 * sin(a) + 10 * cos(a)), (190 * cos(a - .10), 190 * sin(a - .10)), (192 * cos(a + .30), 192 * sin(a + .30)), (20 * cos(a + .9), 20 * sin(a + .9))], WOOD, sh=.5, sd=i) for i, a in enumerate([pi / 2 * j for j in range(4)])]
        [line(c, [(206 * cos(a), 206 * sin(a)), (-206 * cos(a), -206 * sin(a))], 6, STEEL) for a in (.4, 1.4, 2.5)]; disc(c, 0, 0, 34, LEMON, 14, sh=.5)

# ---------- places ----------
def sky(c, mood='fog', t=0, clouds=True):
    a, b, q = dict(fog=(FOG, FOG2, WHITE), sun=(rgb('F6E3B4'), rgb('EBCB95'), WHITE), storm=(SLATE, DEEP, rgb('97A7B6')), night=(INDIGO, rgb('1E293C'), DEEP), dusk=(rgb('E9B59C'), rgb('C98E92'), rgb('F4D9C4')))[mood]
    sheet(c, a, 'dots' if mood in ('sun', 'dusk') else None); ridge(c, 250 if mood in ('storm', 'night') else 470, a if mood == 'sun' else mix(a, b, .5), 26, 900, 1, sd=11, sh=0)
    if mood in ('storm', 'night'): [ridge_top(c, y, col, 34, 520, i * 2 + t * .25, sd=i) for i, (y, col) in enumerate(((330, mix(a, b, .35)), (215, mix(a, b, .7)), (110, b)))]
    elif clouds: [cloud(c, x + 14 * sin(t * .5 + x), y, s, q) for x, y, s in ((330, 210, .9), (1180, 150, .7), (1660, 260, 1.05))]
def ridge_top(c, y, col, amp=34, lam=500, ph=0, sd=1):
    """A bank of cloud that hangs from the top."""
    n = 40; cut(c, [(-60 + (W + 120) * i / n, y + amp * (sin(i * 1.05 + ph) * .7 + sin(i * .47 + ph * .6 + sd) * .6)) for i in range(n + 1)] + [(W + 60, -80), (-60, -80)], col, jit=0, sd=sd, sh=1.0)
def shore(c, y, col=PINE, col2=PINE2, seed=2, trees=True, gap=(500, 1420)):
    """Two wooded shores with water between them."""
    cut(c, [(-60, y + 60), (-60, y - 190), (120, y - 170), (300, y - 90), (gap[0], y + 20), (gap[0] + 40, y + 60)], col, sh=1, sd=1); cut(c, [(W + 60, y + 60), (W + 60, y - 170), (1760, y - 180), (1600, y - 80), (gap[1], y + 20), (gap[1] - 40, y + 60)], col, sh=1, sd=2)
    if trees: r = random.Random(seed); [tree(c, x, y - q, r.uniform(.5, .85), col2, WOOD2, 1) for x, q in ((40, 170), (130, 150), (215, 120), (300, 80), (1640, 88), (1725, 150), (1810, 160), (1890, 158))]
def sea(c, y, t, amp=14, v=1.0, cols=(SEA, SEA2, SEA3), lam=170):
    for i, q in enumerate(cols): ridge(c, y + 62 * i + 5 * sin(t * 2 + i), q, amp * (1 + .35 * i), lam + 40 * i, 0, sd=i + 2, sharp=False, x0=-120 - (t * 40 * v * (1 + .3 * i)) % 60)
def grounds(c, y, col=GRASS): ridge(c, y, col, 12, 700, 1, sd=4)

# ---------- the bridge from the side ----------
def wave(u, t, amp=0, nodes=5, hz=.45): return amp * sin(nodes * pi * u) * sin(2 * pi * hz * t)
def bridge(c, x0, x1, y, t, amp=0, nodes=5, tw=0, ph=None, hz=.45, col=BR, dark=0.0, hang=1.0, deep=16, gone=0.0, tower=300, foot=170, cable=True, sd=1, truss=False, sway=0, wire=True, scale=1.0, per=5.0):
    """The whole bridge. amp: how high it gallops, tw: how far one edge is over the other when it twists (one half this way, the other half that way, back in `per` seconds), gone: how much of the middle has fallen."""
    m = lambda q: mix(q, INDIGO, dark); S = x1 - x0; side = .40 * S; n = 44; s2 = 2 * pi * (t / per if ph is None else ph); wx = 13 * scale
    gx = lambda u: x0 + S * u
    def dy(u): return wave(u, t, amp, nodes, hz) if 0 <= u <= 1 else .4 * amp * sin(2.2 * pi * (u if u < 0 else u - 1) / .4) * sin(2 * pi * hz * t)
    def rl(u): return tw * sin(2 * pi * u) * sin(s2) if 0 <= u <= 1 else 0
    near = lambda u: y + dy(u) + rl(u) / 2 + 5 * scale; far = lambda u: y + dy(u) - rl(u) / 2 - 8 * scale; top = lambda u, e: (y - tower + 14) + (tower - 42 * scale) * (1 - (2 * u - 1) ** 2) + dy(u) * .7 + e * rl(u) * .30 if 0 <= u <= 1 else lerp(y - tower + 14, y - 4, clamp((-u if u < 0 else u - 1) / .4) ** .85)
    has = lambda u: not (gone > 0 and 0 < u < 1 and abs(u - .5) < .5 * gone)
    U = [-.4 + 1.8 * i / (n * 1.8) for i in range(int(n * 1.8) + 1)]; W_ = lambda u: (0, -9 * scale)[0]
    def cab(e, w, q):
        P = [(gx(u) + e * wx, top(u, -1 if e > 0 else 1)) for u in U]; line(c, [(a + 3, b + 5) for a, b in P], w, INKY, .22); line(c, P, w, m(q))
    def hangers(e, q, a=1):
        c.new_path()
        for i, u in enumerate(U):
            if i % 2 == 0 and has(u) and 0 < u < 1 or (i % 2 == 0 and not 0 <= u <= 1): X = gx(u) + e * wx; c.move_to(X, top(u, -1 if e > 0 else 1)); c.line_to(X, far(u) if e > 0 else near(u))
        c.set_source_rgba(*m(q), a); c.set_line_width(2.6 * scale); c.stroke()
    for X in (x0, x1): strip(c, X + wx, y + foot, X + wx, y - tower, 20 * scale, m(shade(col, .35)), 14 * scale, sh=.5)
    if cable: cab(1, 5 * scale, shade(col, .42)); (hangers(1, shade(col, .42), .8) if wire else None)
    for a, b in zip(U, U[1:]):
        if not (has(a) and has(b)): continue
        xa, xb = gx(a), gx(b) + 1.2; r = (rl(a) + rl(b)) / 2; q = ROAD if r > -10 * scale else shade(col, .42); flat(c, [(xa + wx, far(a)), (xb + wx, far(b)), (xb - wx, near(b)), (xa - wx, near(a))], m(mix(q, WHITE, clamp(r / 420, 0, .22))))
    runs, cur = [], []
    for u in U:
        if has(u): cur.append(u)
        elif cur: runs.append(cur); cur = []
    if cur: runs.append(cur)
    for q in runs:
        d_ = deep * (2.1 if truss else 1) * scale; P = [(gx(u) - wx, near(u)) for u in q] + [(gx(u) - wx, near(u) + d_) for u in q[::-1]]; cut(c, P, m(col), sh=.8, jit=0, sd=sd)
        if truss: [flat(c, [(gx(a) - wx + 4, near(a) + d_ - 6), (gx((a + b) / 2) - wx, near(a) + 7), (gx(b) - wx - 4, near(b) + d_ - 6)], m(shade(col, .42))) for a, b in zip(q, q[1:])]
        line(c, [(gx(u) + wx, far(u)) for u in q], 3 * scale, m(shade(col, .3)))
    if cable: (hangers(-1, col, .95) if wire else None); cab(-1, 8 * scale, shade(col, .1))
    for X in (x0, x1):
        strip(c, X - wx, y + foot, X - wx, y - tower - 10 * scale, 26 * scale, m(col), 18 * scale, sh=.9); [strip(c, X - wx, y - tower * q, X + wx, y - tower * q - 6 * scale, 14 * scale, m(shade(col, .15)), sh=.3) for q in (.95, .62, .28)]; cut(c, [(X - 46 * scale, y + foot + 40 * scale), (X - 40 * scale, y + foot - 14 * scale), (X + 44 * scale, y + foot - 14 * scale), (X + 52 * scale, y + foot + 40 * scale)], m(FOG2), sh=.7, sd=3)
    return lambda u: (gx(u), (near(u) + far(u)) / 2, math.atan2(dy(u + .02) - dy(u - .02), .04 * S))

# ---------- the view along the road ----------
class Road:
    """Standing on the bridge and looking along it. gal: height of the waves, tw: how far it tilts (radians) near us; the far half tilts the other way."""
    def __init__(s, t, gal=0, tw=0, hor=430, z1=26, half=1180, drop=1000, ph=None, hz=.45, lamx=.62, vx=960, node=9.5, per=5.0):
        s.t, s.gal, s.tw, s.hor, s.z1, s.half, s.drop, s.hz, s.lamx, s.vx, s.node = t, gal, tw, hor, z1, half, drop, hz, lamx, vx, node; s.q = sin(2 * pi * (t / per if ph is None else ph))
    def th(s, z): return s.tw * s.q * (sin(pi * min(z, s.node) / s.node / 2 + pi / 2) if z < s.node else -sin(pi / 2 * min(1, (z - s.node) / s.node)))
    def g(s, z): return s.gal * sin(z * s.lamx - 2 * pi * s.hz * s.t) * min(1, z / 2.2)
    def __call__(s, z, x=0.0, up=0.0):
        """z: how far away, x: -1 left edge, 1 right edge, up: height above the road. Gives x, y, scale."""
        h = s.half / z; a = s.th(z); px, py = x * h, -up * h; return s.vx + px * cos(a) - py * sin(a), s.hor + s.drop / z - s.g(z) / z + px * sin(a) + py * cos(a), h
    def draw(s, c, dark=0.0, rail=True, lamps=True, towers=True, paint_=True, cracks=0.0, cut_=None, col=BR):
        m = lambda q: mix(q, INDIGO, dark); Z = [1.0 * 1.085 ** i for i in range(60)]; Z = [z for z in Z if z <= s.z1]
        if towers:
            for zt in (s.z1 * .93,):
                (ax, ay, h), (bx, by, _) = s(zt, -1.12), s(zt, 1.12); 
                for x_, y_ in ((ax, ay), (bx, by)): strip(c, x_, y_ + 26, x_, y_ - h * 5.6, h * .22, m(shade(col, .12)), h * .17, sh=.6)
                [box(c, (ax + bx) / 2, (ay + by) / 2 - h * q, (bx - ax), h * .22, m(shade(col, .12)), sh=.4) for q in (5.4, 3.7, 2.1)]
        cab = [[s(z, e * 1.08, 1.0 + 4.3 * (z / s.z1 - .30) ** 2 * 1.5) for z in Z] for e in (-1, 1)]
        for P in cab: line(c, [(p[0], p[1]) for p in P], 8, m(shade(col, .25)))
        for i in range(len(Z) - 2, -1, -1):
            a, b = Z[i], Z[i + 1]
            if cut_ and not cut_(a): continue
            (ax, ay, _), (bx, by, _), (cx, cy, _), (dx, dy_, _) = s(a, -1), s(a, 1), s(b, 1), s(b, -1); flat(c, [(ax, ay + 1), (bx, by + 1), (cx, cy - 1), (dx, dy_ - 1)], m(ROAD if (i // 2) % 2 else mix(ROAD, WHITE, .07)))
            if rail:
                for e in (-1, 1):
                    p, q, r_, u_ = s(a, e), s(b, e), s(b, e, .19), s(a, e, .19); lo = p; lq = q; flat(c, [(lo[0], lo[1]), (lq[0], lq[1]), (r_[0], r_[1]), (u_[0], u_[1])], m(mix(col, WHITE, .10 if i % 2 else 0) if e < 0 else mix(col, INKY, .08 if i % 2 else .02)))
                    if i % 3 == 0: v = s(a, e * 1.08, 1.0 + 4.3 * (a / s.z1 - .30) ** 2 * 1.5); line(c, [(u_[0], u_[1]), (v[0], v[1])], max(2, 15 / a), m(shade(col, .2)))
            if paint_ and i % 3 == 0: p, q = s(a, 0), s(b, 0); flat(c, [(p[0] - 14 / a * 1.4, p[1]), (p[0] + 14 / a * 1.4, p[1]), (q[0] + 14 / b * 1.4, q[1]), (q[0] - 14 / b * 1.4, q[1])], m(LEMON))
            if cracks > 0 and i % 4 == 1 and (i * 7 % 10) / 10 < cracks: r = random.Random(i); X = r.uniform(-.7, .7); line(c, [s(a * (1 + .0), X - .5 + .2 * j, 0)[:2] if j % 2 else (lambda q_: (q_[0], q_[1] - 26 / a))(s(a, X - .5 + .2 * j, 0)) for j in range(6)], max(2, 11 / a), INKY, .8)
            if lamps and i % 8 == 4:
                for e in (-1, 1): p, q = s(a, e * .98, .1), s(a, e * .98, 1.05); r_ = s(a, e * .80, 1.05); line(c, [(p[0], p[1]), (q[0], q[1]), (r_[0], r_[1])], max(2, 20 / a), m(IRON)); dot(c, r_[0], r_[1] + 8 / a, max(2, 30 / a), LAMP)
    def put(s, z, x=0.0): X, Y, h = s(z, x); return X, Y, h, s.th(z)

# ---------- a slice of the bridge, and what hangs under the road ----------
def section(c, x, y, s, rot=0, kind='walls', k=1.0, col=BR, lane=True):
    """The bridge cut through: a road between two solid walls. kind: 'walls', 'truss' (deep and open) or 'shield' (k: how far the curved shields have come)."""
    with At(c, x, y, s, rot):
        if kind == 'truss':
            slab(c, -400, 0, 400, 30, ROAD2, sh=.8, sd=1); [strip(c, a, 20, b, 320, 20, shade(col, .16), sh=.4) for a, b in ((-380, -190), (0, -190), (0, 190), (380, 190))]; slab(c, -400, 312, 400, 340, col, sh=.8, sd=2); [slab(c, a - 18, -40, a + 18, 350, col, sh=.9, sd=3) for a in (-390, 390)]
        else:
            slab(c, -400, -14, 400, 22, ROAD2, sh=.8, sd=1); [strip(c, a, 22, a, 60, 16, shade(col, .2), sh=.3) for a in (-240, -80, 80, 240)]; slab(c, -390, 52, 390, 70, shade(col, .12), sh=.5, sd=5); [slab(c, a - 17, -84, a + 17, 92, col, sh=1, sd=3) for a in (-396, 396)]; [box(c, a, b, 74, 16, shade(col, .1), sh=.4) for a in (-396, 396) for b in (-84, 92)]
            if kind == 'shield' and k > .01:
                for e in (-1, 1):
                    o = 170 * (1 - k); cut(c, [(e * (416 + o), -88)] + [(e * (416 + o + 104 * cos(a)), 4 + 92 * sin(a)) for a in [-pi / 2 + pi * i / 10 for i in range(11)]] + [(e * (416 + o), 96)], LEMON, sh=1, sd=6)
        if lane: [box(c, a, -20, 44, 8, LEMON, sh=0, edge=0) for a in (0,)]
def eddies(c, x, y, s, t, rot=0, k=1.0, side=1):
    """Curls of wind that come off the walls."""
    with At(c, x, y, s, rot):
        for i in range(4):
            q = (t * .55 + i * .25) % 1; e = 1 if i % 2 else -1; X, Y = lerp(-330, 620, q), e * lerp(130, 190, q); R = lerp(30, 92, q) * k; P = [(X + R * (1 - j / 26) * cos(e * (j * .42 + t * 5)), Y + R * (1 - j / 26) * sin(e * (j * .42 + t * 5))) for j in range(24)]; line(c, P, 11, WHITE, .9 * sin(pi * q) * k)
def wall(c, x0, x1, y, h, holes=0.0, shield=0.0, col=BR, sd=1):
    """A piece of the solid steel wall, seen from the sea."""
    slab(c, x0, y, x1, y + h, col, sh=1.1, sd=sd); n = max(2, int((x1 - x0) / 170)); [slab(c, lerp(x0, x1, (i + .5) / n) - 9, y + 10, lerp(x0, x1, (i + .5) / n) + 9, y + h - 10, shade(col, .13), sh=.3, sd=i) for i in range(n)]; [slab(c, x0 - 8, a, x1 + 8, a + 18, shade(col, .1), sh=.5, sd=4) for a in (y - 4, y + h - 14)]
    [dot(c, lerp(x0, x1, (i + .5) / (n * 4)), y + q, 4, shade(col, .3)) for i in range(n * 4) for q in (26, h - 26)]
    if holes > 0: [disc(c, lerp(x0, x1, i / n), y + h / 2, h * .28 * min(1.06, clamp(holes * n - i, 0, 1.06)), SEA3, 18, sh=-.4, edge=0) for i in range(1, n) if holes * n > i]
    if shield > 0: 
        X = lerp(x0, x1 + 8, clamp(shield)); [slab(c, x0 - 8, y - 12 + (h + 24) * i / 7, X, y - 12 + (h + 24) * (i + 1) / 7 + 1, mix(LEMON, WHITE if i < 3 else BROWN, (.45, .25, .08, 0, .10, .22, .36)[i]), sh=(1.2 if i == 6 else 0), edge=0, jit=.3, sd=9) for i in range(7)]
def trussel(c, x0, x1, y, h, col=BR, k=1.0, sd=1, back=None):
    """A deep open frame."""
    n = max(2, int((x1 - x0) / (h * .95))); X = lambda i: lerp(x0, x1, i / n)
    for i in range(n):
        if i / n < k: strip(c, X(i), y + h - 10, X(i + .5), y + 14, 22, shade(col, .1), sh=.6, sd=i); strip(c, X(i + .5), y + 14, X(i + 1), y + h - 10, 22, shade(col, .1), sh=.6, sd=i + 7)
    [slab(c, x0 - 8, a, lerp(x0, x1 + 8, clamp(k)), a + 26, col, sh=1, sd=sd) for a in (y, y + h - 22)]; [strip(c, X(i), y, X(i), y + h, 18, col, sh=.6) for i in range(n + 1) if i / n <= k + .01]

# ---------- paper and faces ----------
def ribbon(c, x, y, l, t, amp=70, w=46, col=CREAM, k=1.9, v=11, rise=0.0, droop=0.0, sh=1.0):
    """A strip of paper held at its left end. Two edges, so that one sees it turn."""
    n = 22; f = lambda q, d: y + droop * q * q - rise * q + amp * q ** 1.15 * sin(k * pi * q * 1.6 - v * t + d); up = [(x + l * i / n * (1 - .10 * clamp(amp / 160)), f(i / n, 0) - w / 2) for i in range(n + 1)]; lo = [(p[0] - 10 * i / n, f(i / n, -.55) + w / 2) for i, p in enumerate(up)]
    cut(c, up + lo[::-1], col, sh=sh, jit=0, sd=3); [flat(c, [up[i], up[i + 1], lo[i + 1], lo[i]], shade(col, .20), clamp((up[i + 1][1] - up[i][1]) / 26, 0, .8)) for i in range(n)]
def profile(c, x, y, s, skin=SKINS[0], hair=BROWN, blow=1.0, coat=CORAL, blink=False):
    """Somebody from the side, who blows."""
    with At(c, x, y, s):
        cut(c, [(-330, 520), (-300, 300), (-170, 210), (40, 210), (130, 330), (160, 520)], coat, sh=1.2, sd=1); slab(c, -130, 90, 10, 270, shade(skin, .10), sh=0, sd=2); cut(c, [(-190, -150), (-120, -240), (40, -250), (116, -170), (124, -96), (134, -70), (188, -12), (150, 14), (140, 34), (160 + 16 * blow, 52), (150, 74), (158 + 16 * blow, 92), (134, 112), (128, 160), (70, 196), (-60, 170), (-150, 90)], skin, sh=1, sd=3)
        cut(c, [(-214, -60), (-220, -190), (-120, -290), (50, -296), (124, -210), (100, -170), (10, -186), (-50, -110), (-80, 20), (-150, 60)], hair, sh=.8, sd=4); disc(c, -56, 0, 34, shade(skin, .10), 12, sh=.3); (line(c, [(70, -58), (102, -58)], 9, INKY) if blink else dot(c, 88, -58, 13, INKY)); line(c, [(62, -108), (112, -112)], 11, hair); dot(c, 62, 60, 34 + 9 * blow, mix(skin, rgb('E0604A'), .40)); cut(c, [(160 + 16 * blow, 50), (184 + 12 * blow, 70), (160 + 16 * blow, 92), (138, 74)], mix(skin, RED, .55), sh=.3, sd=5)
def fist(c, x, y, s, skin=SKINS[0], sleeve=CORAL, rot=0):
    with At(c, x, y, s, rot): strip(c, 0, 90, 0, 420, 130, sleeve, 170, sh=1); cut(c, [(-62, 100), (-74, 10), (-50, -46), (40, -56), (70, -10), (66, 100)], skin, sh=.9, sd=2); [strip(c, -58 + 30 * i, -34, -54 + 30 * i, 30, 27, shade(skin, .05 * (i % 2)), sh=.35) for i in range(4)]; strip(c, 66, 30, 8, -50, 34, skin, 28, sh=.6)
WHO = dict(prof=dict(coat=TWEED, legs=BROWN, stripe='grid', shirt=WHITE, tie=PINE, hair='side', haircol=rgb('6A4B33'), glasses=True, skin=SKINS[0]), eld=dict(coat=rgb('5B6D86'), legs=IRON, shirt=WHITE, tie=CORAL, hair='short', haircol=rgb('8B7A68'), skin=SKINS[4]), mois=dict(coat=INDIGO, legs=INDIGO, shirt=WHITE, tie=RED, hair='rim', haircol=rgb('D8D4CB'), tash=True, glasses=True, skin=SKINS[0]),
 coat=dict(coat=rgb('8A6F8E'), legs=IRON, shirt=WHITE, tie=NAVY, hair='rim', haircol=BROWN, glasses=True, hat='bowler', hatcol=rgb('6B5A4A'), skin=SKINS[0]), brown=dict(coat=LEMON, legs=rgb('5A6A88'), shirt=WHITE, hair='curls', haircol=rgb('8A4B24'), skin=SKINS[1]), agent=dict(coat=PINE, legs=IRON, stripe='lines', shirt=WHITE, tie=LEMON, hair='side', haircol=INKY, tash=True, skin=SKINS[0]),
 boss=dict(coat=NAVY, legs=NAVY, shirt=WHITE, tie=CORAL, hair='short', haircol=rgb('9A9286'), skin=SKINS[4]), toll=dict(coat=SLATE, legs=IRON, shirt=WHITE, tie=NAVY, hair='short', haircol=rgb('B7B0A4'), hat='cap', hatcol=NAVY, tash=True, skin=SKINS[1]), work=dict(coat=rgb('5E7FA6'), legs=rgb('5E7FA6'), hair='short', haircol=BROWN, hat='hard', hatcol=CORAL, skin=SKINS[1]), work2=dict(coat=CORAL, legs=rgb('5A6A88'), hair='short', haircol=INKY, hat='flat', hatcol=TWEED, skin=SKINS[3]),
 photo=dict(coat=ROSE, legs=IRON, shirt=WHITE, tie=BROWN, hair='short', haircol=BROWN, hat='flat', hatcol=rgb('7A6A55'), skin=SKINS[0]), lady=dict(coat=CORAL, legs=CORAL, hair='curls', haircol=rgb('8A4B24'), skin=SKINS[0]), gent=dict(coat=rgb('B9A98A'), legs=BROWN, shirt=WHITE, tie=PINE, hair='short', haircol=BROWN, hat='bowler', hatcol=BROWN, skin=SKINS[1]))
def who(c, name, x, y, s, **k): o = dict(WHO[name]); o.update(k); return doll(c, x, y, s, **o)
def talkm(t, a='flat', on_=True): return a if not on_ or int(t * 8) % 3 == 0 else 'talk'

# ---------- things ----------
def car(c, x, y, s, col=RED, rot=0, t=0, who_=None, dog=False, load=False, flip=False):
    """A saloon of about 1938, from the side; x, y is the road under its middle."""
    with At(c, x, y, s, rot, -s if flip else s):
        if load: box(c, -40, -226, 170, 26, TWEED, .02, sh=.6); strip(c, -120, -250, 90, -244, 15, LEMON, sh=.5); disc(c, -70, -262, 26, CORAL, 12, sh=.5)
        cut(c, [(-240, -46), (-236, -110), (-170, -136), (-124, -206), (56, -210), (106, -134), (206, -122), (244, -84), (244, -46)], col, sh=1.3, sd=1); cut(c, [(-150, -134), (-114, -190), (-34, -192), (-34, -134)], FOG, sh=0, sd=2, edge=0); cut(c, [(-18, -134), (-18, -192), (44, -194), (84, -134)], FOG, sh=0, sd=3, edge=0)
        if dog: spaniel(c, -92, -138, .30)
        if who_: q = dict(WHO[who_]); [q.pop(k, None) for k in ('coat', 'legs', 'shirt', 'tie', 'stripe')]; sk = q.pop('skin', SKINS[0]); face(c, 22, -150, 25, sk, **{**q, 'hat': None})
        slab(c, -34, -196, -18, -60, shade(col, .12), sh=0, edge=0, sd=4); line(c, [(-200, -98), (220, -92)], 5, shade(col, -.3)); disc(c, 232, -96, 17, LAMP, 10, sh=.3); box(c, 0, -46, 500, 18, STEEL, sh=.4); 
        for a in (-150, 150): cut(c, [(a - 82, -44), (a - 62, -100), (a, -122), (a + 62, -100), (a + 82, -44)], shade(col, .16), sh=.5, sd=5); disc(c, a, -40, 46, IRON, 16, sh=.5); disc(c, a, -40, 21, STEEL, 10, sh=.2); line(c, [(a, -40), (a + 17 * cos(t * 9), -40 + 17 * sin(t * 9))], 5, IRON)
def carback(c, x, y, s, col=RED, rot=0, dog=False, face_=False):
    with At(c, x, y, s, rot):
        [slab(c, a - 34, -70, a + 34, 0, IRON, sh=.5, sd=1) for a in (-128, 128)]; cut(c, [(-180, -30), (-186, -120), (-150, -160), (150, -160), (186, -120), (180, -30)], col, sh=1, sd=2); cut(c, [(-140, -154), (-112, -262), (-70, -290), (70, -290), (112, -262), (140, -154)], shade(col, .06), sh=.6, sd=3); cut(c, [(-86, -180), (-70, -248), (70, -248), (86, -180)], FOG, sh=0, edge=0, sd=4)
        if dog: spaniel(c, 0, -190, .46)
        if face_: [disc(c, a, -200, 24, BROWN, 11, sh=0) for a in (-34, 34)]
        box(c, 0, -44, 390, 24, STEEL, sh=.6); [disc(c, a, -96, 18, CORAL if col != CORAL else RED, 10, sh=.4) for a in (-150, 150)]; box(c, 0, -84, 84, 34, CREAM, sh=.3); ink(c, 'WASH', 0, -73, 26, NAVY)
def van(c, x, y, s, rot=0, col=PINE):
    with At(c, x, y, s, rot):
        cut(c, [(-270, -50), (-270, -280), (90, -280), (100, -190), (190, -170), (232, -110), (232, -50)], col, sh=1.3, sd=1); slab(c, -240, -250, 60, -120, CREAM, sh=.3, sd=2); ink(c, 'DELIVERY', -90, -165, 74, PINE); cut(c, [(110, -186), (166, -168), (186, -122), (110, -122)], FOG, sh=0, edge=0, sd=3); box(c, -20, -50, 510, 18, STEEL, sh=.4); [(disc(c, a, -40, 48, IRON, 16, sh=.5), disc(c, a, -40, 20, STEEL, 10, sh=.2)) for a in (-160, 140)]
def spaniel(c, x, y, s, look=(0, 0), t=0, sad=0.0, pant=False, col=rgb('2B2730')):
    """Tubby's head: a black cocker spaniel with long ears."""
    g = shade(col, -.16)
    with At(c, x, y, s):
        cut(c, [(-70, 130), (-60, 40), (60, 40), (70, 130), (40, 160), (-40, 160)], col, sh=.4, sd=1); cut(c, [(-86, -34), (-50, -96), (50, -96), (86, -34), (66, 60), (0, 92), (-66, 60)], col, sh=.7, sd=2)
        cut(c, [(-46, 6), (0, -14), (46, 6), (50, 62), (0, 96), (-50, 62)], g, sh=.3, sd=3); disc(c, 0, 22, 23, INKY, 12, sh=.3, ry=16); dot(c, -7, 16, 5, WHITE, .8); line(c, [(0, 38), (0, 58), (-20, 68)], 5, INKY); line(c, [(0, 58), (20, 68)], 5, INKY)
        if pant: cut(c, [(-13, 64), (13, 64), (10, 98 + 5 * sin(t * 14)), (-10, 98 + 5 * sin(t * 14))], ROSE, sh=.3, sd=4)
        for e in (-1, 1): dot(c, e * 36, -24, 14, rgb('7A4A25')); dot(c, e * 36 + look[0] * 4, -24 + look[1] * 4, 9, INKY); dot(c, e * 36 - 4, -29, 4, WHITE); line(c, [(e * 20, -48 - 9 * sad), (e * 52, -48 + 9 * sad)], 7, g)
        for e in (-1, 1): sw = 5 * sin(t * 3); cut(c, [(e * 62, -78), (e * 104, -50), (e * 134 + sw, 40), (e * 122 + sw, 116), (e * 88 + sw, 122), (e * 70, 40)], shade(col, .25), sh=.7, sd=5 + e); [line(c, [(e * (92 + 9 * i), 20 + 30 * i), (e * (98 + 7 * i) + sw, 60 + 22 * i)], 4, g) for i in range(2)]
        cut(c, [(-40, -92), (-20, -122), (0, -100), (18, -124), (42, -90), (0, -78)], g, sh=.3, sd=8)
def booth(c, x, y, s, lab='TOLL', man=True, t=0, **k):
    with At(c, x, y, s):
        slab(c, -150, -400, 150, 0, CREAM, sh=1.3, sd=1); slab(c, -112, -330, 112, -150, DEEP, sh=-.4, sd=2, edge=0)
        if man: c.save(); c.rectangle(-112, -330, 224, 180); c.clip(); who(c, 'toll', 0, 130, 420, legless=True, **k); c.restore()
        slab(c, -170, -152, 170, -120, WOOD, sh=.7, sd=3); [slab(c, -150 + 60 * i, -112, -120 + 60 * i, 0, BR, sh=0, edge=0, sd=4) for i in range(5)]; cut(c, [(-196, -396), (-150, -470), (150, -470), (196, -396)], CORAL, sh=1, sd=5); label(c, lab, 0, -372, 50, LEMON, NAVY, sh=.6)
def billboard(c, x, y, s, k=0.0, rot=0):
    """The bank's sign. k: how much of it is under white paper."""
    with At(c, x, y, s, rot):
        [strip(c, a, 330, a, -180, 30, WOOD2, sh=.7) for a in (-420, 0, 420)]; slab(c, -620, -260, 620, 170, WOOD, sh=1.6, sd=1); slab(c, -590, -232, 590, 142, rgb('F4E7BE'), sh=0, edge=0, sd=2); slab(c, -590, -232, 590, -136, PINE, sh=0, edge=0, jit=0, sd=3); ink(c, 'YOUR MONEY IS', 0, -158, 66, CREAM)
        ink(c, 'AS SECURE AS', 0, -26, 104, NAVY); ink(c, 'THE NARROWS BRIDGE', 0, 100, 104, RED)
        for i in range(5):
            if k * 5 > i: q = min(1, k * 5 - i); slab(c, -600 + 240 * i, -244, -600 + 240 * i + 250, lerp(-244, 156, out_cubic(q)), shade(WHITE, .03 * (i % 2)), sh=1, sd=i + 11)
def splash(c, x, y, w, h, s, sd=1):
    """Water that jumps: a crown of paper spikes. s: 0 to 1, up and down again."""
    if not 0 < s < 1: return
    r = random.Random(sd); up = sin(pi * s ** .7)
    for q, col, k in ((1, WHITE, 1.0), (.72, rgb('BFE0E2'), .72)):
        n = 9; P = [(x - w * q * (1 + .3 * s), y + 20)]
        for i in range(n): e = (i + .5) / n * 2 - 1; P += [(x + w * q * (1 + .5 * s) * (e + .06 * e), y - h * k * up * (1 - .62 * abs(e) ** 1.4) * r.uniform(.72, 1.08)), (x + w * q * (1 + .3 * s) * (e + 1 / n), y - h * k * up * .34 * (1 - abs(e) * .5))]
        cut(c, P + [(x + w * q * (1 + .3 * s), y + 20)], col, sh=.9, jit=1, sd=sd)
    for i in range(7): e = r.uniform(-1, 1); disc(c, x + e * w * (1 + s), y - h * (1.1 - .5 * abs(e)) * sin(pi * s ** .8) - 14, 9 + 8 * r.random(), WHITE, 9, sh=.4, sd=i)
def desk(c, y=800, col=WOOD): slab(c, -60, y, W + 60, H + 60, col, sh=1.3, sd=2, tex='lines'); slab(c, -60, y, W + 60, y + 26, shade(col, .18), sh=0, edge=0, sd=3)
def sheetp(c, x, y, w, h, rot=0, col=CREAM, sh=1.0, sd=1, lines=0): 
    with At(c, x, y, 1, rot): slab(c, -w / 2, -h / 2, w / 2, h / 2, col, sh=sh, sd=sd); [line(c, [(-w * .4, -h * .32 + h * .11 * i), (w * (.4 - .12 * (i % 3 == 2)), -h * .32 + h * .11 * i)], 5, BROWN, .35) for i in range(lines)]
def blueprint(c, x, y, w, h, rot=0, sh=1.2):
    c.save(); c.translate(x, y); c.rotate(rot); slab(c, -w / 2, -h / 2, w / 2, h / 2, BLUEP, sh=sh, sd=5, tex='grid'); line(c, [(-w / 2 + 24, -h / 2 + 24), (w / 2 - 24, -h / 2 + 24), (w / 2 - 24, h / 2 - 24), (-w / 2 + 24, h / 2 - 24), (-w / 2 + 24, -h / 2 + 24)], 4, CHALK, .7); return c
def tag(c, s, x, y, size, col=LEMON, ink_=NAVY, rot=0, k=1.0):
    if k > .02:
        with At(c, x, y, min(1.1, k), rot): w = width(s, size) / 2 + size * .5; h = size * .74; cut(c, [(-w - h, 0), (-w, -h), (w, -h), (w, h), (-w, h)], col, sh=1.1, sd=4); disc(c, -w - h * .25, 0, size * .11, shade(col, .5), 9, sh=0, edge=0); ink(c, s, size * .05, size * .38, size, ink_)
def clock(c, x, y, r, h, m, k=1.0):
    with At(c, x, y, r / 100 * min(1.08, k)): disc(c, 0, 0, 112, WOOD2, 24, sh=1.4); disc(c, 0, 0, 96, CREAM, 24, sh=0, edge=0); [line(c, [(78 * sin(i * pi / 6), -78 * cos(i * pi / 6)), (90 * sin(i * pi / 6), -90 * cos(i * pi / 6))], 6 if i % 3 == 0 else 3, NAVY) for i in range(12)]; a, b = (h % 12 + m / 60) * pi / 6, m * pi / 30; line(c, [(0, 0), (50 * sin(a), -50 * cos(a))], 11, NAVY); line(c, [(0, 0), (78 * sin(b), -78 * cos(b))], 7, NAVY); dot(c, 0, 0, 8, RED)
def camera(c, x, y, s, t=0, run=True, rot=0):
    """A film camera on three legs."""
    with At(c, x, y, s, rot): [strip(c, 0, -10, a, 330, 16, WOOD2, 10, sh=.5) for a in (-110, 0, 110)]; [(disc(c, a, -150, 54, IRON, 18, sh=.8), [line(c, [(a, -150), (a + 40 * cos(t * 5 * run + b), -150 + 40 * sin(t * 5 * run + b))], 6, STEEL) for b in (0, 2.1, 4.2)]) for a in (-52, 48)]; slab(c, -92, -110, 82, 10, IRON, sh=1, sd=1); slab(c, 82, -84, 150, -20, STEEL, sh=.7, sd=2); disc(c, 152, -52, 24, FOG, 12, sh=.3, ry=36)
def lab(c, t, col=rgb('D9D2BC')): sheet(c, col, 'grid'); slab(c, -60, 830, W + 60, H + 60, rgb('8D7A62'), sh=1, sd=3)
def model(c, x0, x1, y, t, amp=0, tw=0, per=2.6): 
    slab(c, x0 - 150, y + 116, x1 + 150, y + 150, WOOD, sh=1.2, sd=3); [strip(c, a, y + 150, a, 960, 30, WOOD2, sh=.6) for a in (x0 - 90, (x0 + x1) / 2, x1 + 90)]; return bridge(c, x0, x1, y, t, amp=amp, nodes=5, tw=tw, hz=.8, tower=170, foot=80, deep=13, per=per, scale=.8)

# ---------- the front of the box: the edge hangs like the cables ----------
def cable_frame(col=SEA3, inner=LEMON, w=30):
    s, x = surface(W, H, True)
    def ring(m, amp, colr, sh, k):
        P = []; f = lambda q, n_: amp * 4 * ((q * n_) % 1) * (1 - (q * n_) % 1)
        for i in range(97): P.append((m + (W - 2 * m) * i / 96, m + f(i / 96, 6)))
        for i in range(1, 49): P.append((W - m - f(i / 48, 3) * .6, m + (H - 2 * m) * i / 48))
        for i in range(1, 97): P.append((W - m - (W - 2 * m) * i / 96, H - m - 2))
        for i in range(1, 48): P.append((m + f(i / 48, 3) * .6, H - m - (H - 2 * m) * i / 48))
        def path(): x.new_path(); x.rectangle(-60, -60, W + 120, H + 120); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path()
        x.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        for a, q in SHADOW + [(.08, 2.3)]: x.save(); x.translate(8 * sh * q, 12 * sh * q); path(); x.set_source_rgba(.06, .06, .08, a); x.fill(); x.restore()
        path(); x.set_source_rgb(*colr); x.fill(); x.set_line_width(3); x.new_path(); x.move_to(*P[0]); [x.line_to(*p) for p in P[1:]]; x.close_path(); x.set_source_rgba(1, 1, 1, .25); x.stroke()
    ring(w + 16, 24, inner, 1.5, 1); ring(w, 24, col, 1.2, 0); K._frames[(col, inner, 'cable', w)] = s
FRAME = dict(col=SEA3, inner=LEMON, kind='cable', w=30); cable_frame()
