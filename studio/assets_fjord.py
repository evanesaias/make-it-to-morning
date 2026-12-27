"""Set pieces for Night 32 (the wave of Tracy Arm, Alaska): a fjord with steep walls, a glacier and thin waterfalls in four kinds of light, a mountainside that breaks off, water that runs up the other wall (as a dashed ghost before it happens, and for real), a camp cut open from the beach up into the woods with the sea at any height (`camp32(level)`),
spruces with roots, three sea kayaks, a tent, one long root under somebody's back, a sea chart with a wave on its way, a seal, a kayak in a tree, a yacht, a cruise ship, and a small tag that says MADE UP."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays, ripples
from assets_ski import cross_, tick_, shake
from assets_cave import soundword
from assets_tent import led30
from runstory import carrier, bow, heropack, RIB

def fd(a, b, k): return mix(rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b, clamp(k))
def col_(v): return rgb(v) if isinstance(v, str) else v
TOD32 = {
 'eve':   dict(sky=('14304E', '2A5A7A', '6FA0AC', 'F0CFA0', 'FFDDA6'), cl=('2C4A66', '4D7488', '9DB6B4'), far='5E8698', mid='3A6078', near='214158', rock=('6C8090', '4A6074', '2C4254'), ice=('D8F2F4', '8CCAD8', '4E92AC'), sea=('A9C6BE', '4E8494', '1E4A62', '0E2A40'), tree=('2A6A58', '1A4A44'), sand=('B9AC98', '8C8478'), soil=('5A4A4A', '3A3240'), lit=.86, rain=0.0, warm=.5),
 'night': dict(sky=('060A1C', '0B1530', '142648', '203A62', '2A4870'), cl=('0A1228', '14223E', '223858'), far='1C3150', mid='13233E', near='0B172C', rock=('3A4A68', '26344E', '162034'), ice=('4A6E90', '30507A', '1E3658'), sea=('2A4A6C', '14294A', '0B1932', '060E20'), tree=('17404A', '0E2A36'), sand=('5A6480', '3E4660'), soil=('342E44', '221E32'), lit=.55, rain=1.0, warm=1.0),
 'grey':  dict(sky=('66789E', '9C98BC', 'D8B4BC', 'FFD8B0', 'FFE8C4'), cl=('7E86A8', 'A8A2C0', 'E0C0C4'), far='A09EBE', mid='7A80A4', near='545E84', rock=('A09CB4', '787A98', '50587A'), ice=('EAF6FA', 'A8CCE2', '6E9CC0'), sea=('F0CFC0', 'A2A4BE', '5C6C92', '36486E'), tree=('4A8074', '335A5E'), sand=('D6C4B6', 'A89A9A'), soil=('7A6468', '54465A'), lit=.90, rain=.6, warm=.0),
 'clear': dict(sky=('3A86D0', '7CB8EC', 'C6E2F6', 'FFF0CE', 'FFF4DA'), cl=('FFFFFF', 'F2F4FA', 'D8E4F2'), far='A8C0DE', mid='7E9EC6', near='527CA2', rock=('C6C2CC', '9698AC', '646C8A'), ice=('FFFFFF', 'BCE4F4', '7CBCDC'), sea=('D6F0F0', '66B8C8', '2E86A2', '1A5C7E'), tree=('4FA072', '357858'), sand=('F0E0C4', 'C4B098'), soil=('9A7A66', '6A5458'), lit=1.0, rain=0.0, warm=.0),
}
def pal32(a, b, k):
    """Between two kinds of light."""
    if k <= 0 or not b: return TOD32[a]
    A, B = TOD32[a], TOD32[b]; m = lambda x, y: tuple(mix(col_(p), col_(q), clamp(k)) for p, q in zip(x, y)) if isinstance(x, tuple) else mix(col_(x), col_(y), clamp(k)) if isinstance(x, str) else lerp(x, y, clamp(k)); return {q: m(A[q], B[q]) for q in A}

# ---------------- weather and sky ----------------
_f32 = {}
def sky32(tod, w=1500, h=1700, hz=1000, seed=32):
    """The sky of one kind of light with long torn clouds. Cached; its horizon at hz."""
    if ('sky', tod) in _f32: return _f32['sky', tod]
    P = TOD32[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h)
    if tod == 'clear':
        for i in range(6): x, y, r = R.uniform(0, w), hz * R.uniform(.10, .55), R.uniform(40, 86); [(oval(c, x + r * a, y - r * b, r * q, r * q * .66), fillc(c, P['cl'][0], .95)) for a, b, q in ((-1.4, 0, .7), (-.5, .35, 1.0), (.5, .25, .95), (1.4, 0, .66), (0, -.05, 1.1))]
    else:
        for i in range(30):
            v = R.random(); y = hz * (.02 + .80 * v ** 1.2); L_ = R.uniform(260, 760); x = R.uniform(-200, w - 100); th = lerp(46, 14, v); k = clamp(v * 1.4)
            q = mix(col_(P['cl'][0]), col_(P['cl'][1]), k) if v < .62 else col_(P['cl'][2])
            for j in range(5): a = (j - 2) / 2; oval(c, x + L_ * (.5 + .22 * a * 2), y + R.uniform(-8, 8), L_ * R.uniform(.18, .34), th * R.uniform(.7, 1.15) * (1 - .35 * abs(a))); fillc(c, q, .50)
    if tod == 'night':
        for _ in range(26): c.new_path(); c.arc(R.uniform(0, w), R.uniform(6, hz * .35), R.uniform(1.2, 2.6), 0, 7); fillc(c, (1, 1, 1), R.uniform(.2, .7))
    _f32['sky', tod] = s; return s
def putsky32(c, tod, hz=900, tod2=None, k=0.0, dx=0.0):
    for q, a in ((tod, 1.0), (tod2, k)):
        if q and a > .01: c.set_source_surface(sky32(q), -210 + dx, hz - 1000); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint() if a > .99 else c.paint_with_alpha(clamp(a))
def rain32(c, t, a=1.0, n=130, seed=5, ang=.10, v=2100, col=(.80, .90, 1), box=None):
    R = random.Random(seed); x0, y0, x1, y1 = box or (-60, -60, W + 60, H + 60); hh = y1 - y0 + 200
    for i in range(n):
        z = R.uniform(.45, 1); L_ = 80 * z; y = y0 - 100 + (R.uniform(0, hh) + t * v * z) % hh; x = R.uniform(x0, x1 + hh * ang) - (y - y0) * ang
        if x0 < x < x1 and y < y1: line(c, [(x, y), (x - L_ * ang, min(y1, y + L_))], 2 + 3 * z, col, a * .40 * z)

# ---------------- trees ----------------
def spruce32(c, x, y, s, P, seed=0, lw=0.0, k=0.0, sway=0.0, bare=.16, near=True):
    """A tall narrow spruce. x, y: foot; s: height. lw: outline (0 none); k: how far it fades into the air."""
    R = random.Random(seed); ink = mink(P['lit']); a, b = (mix(col_(q), col_(P['mid']), k) for q in P['tree']); tr = mix(mt('6A4A40', P['lit']), col_(P['mid']), k); n = 7; tw_ = s * .030
    poly(c, [(x - tw_, y + s * .01), (x - tw_ * .5, y - s * .80), (x + tw_ * .5, y - s * .80), (x + tw_, y + s * .01)]); fillc(c, tr)
    if lw: c.set_source_rgb(*ink); c.set_line_width(lw * .8); poly(c, [(x - tw_, y + s * .01), (x - tw_ * .5, y - s * .80), (x + tw_ * .5, y - s * .80), (x + tw_, y + s * .01)]); c.stroke()
    for i in range(n):
        u = i / (n - 1); yb = y - s * lerp(bare, .84, u); w = s * lerp(.215, .055, u ** .9) * R.uniform(.92, 1.08); yt = yb - s * lerp(.235, .165, u); X = x + sway * s * .02 * (u ** 1.5); m = 5 if near else 3
        pts = [(X, yt)]; L_ = [(X + w * v, yb + s * .020 * (1 - abs(v)) + (s * .016 if j % 2 else -s * .010)) for j, v in enumerate([1 - 2 * q / (2 * m) for q in range(2 * m + 1)])]
        c.new_path(); c.move_to(X, yt); c.curve_to(X + w * .25, yt + (yb - yt) * .55, X + w * .70, yb - s * .020, X + w * 1.03, yb + s * .012); [c.line_to(*q) for q in L_[1:-1]]; c.line_to(X - w * 1.03, yb + s * .012); c.curve_to(X - w * .70, yb - s * .020, X - w * .25, yt + (yb - yt) * .55, X, yt); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND)
        lgrad(c, X - w, 0, X + w, 0, ((0, mix(a, (1, 1, 1), .06)), (.5, a), (1, b))); c.fill_preserve() if lw else c.fill()
        if lw: c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
def grove32(c, x0, x1, y, s0, s1, P, seed=3, n=14, k=.4, fy=None, lw=0.0):
    """A row of spruces from x0 to x1 on the line y (or fy(x))."""
    R = random.Random(seed); Q = sorted((R.uniform(x0, x1), R.uniform(s0, s1), i) for i in range(n))
    for x, s, i in sorted(Q, key=lambda q: -q[1]): spruce32(c, x, (fy(x) if fy else y) + 6, s, P, seed * 31 + i, lw, k, near=False)

# ---------------- the fjord, looking up it ----------------
HZ32 = 900
WALL_L = [(-120, 60), (20, 150), (96, 236), (150, 330), (236, 420), (262, 520), (330, 640), (372, 760), (430, 850), (452, 906)]
WALL_R = [(1200, 40), (1070, 120), (984, 190), (926, 300), (838, 390), (812, 520), (744, 630), (704, 752), (650, 850), (632, 906)]
SLAB = [(984, 190), (926, 300), (838, 390), (826, 470), (900, 560), (1000, 540), (1090, 420), (1120, 250), (1070, 120)]
def fjord32(c, t, P=None, tod='eve', tod2=None, k=0.0, hz=HZ32, scar=0.0, hide=False, falls=True, ice=True, water=True):
    """The fjord from the water: two walls, the glacier at its end. scar: how much of the slab on the right is gone. hide: without the slab (it is drawn falling)."""
    P = P or pal32(tod, tod2, k); ink = mink(P['lit']); putsky32(c, tod, hz, tod2, k); dy = hz - HZ32; c.save(); c.translate(0, dy)
    # far peaks with snow
    R = random.Random(4); F = [(250, 900), (330, 700), (400, 742), (470, 610), (540, 690), (604, 580), (668, 700), (730, 660), (840, 900)]; poly(c, F); fillc(c, P['far']); sn = mix(col_(P['far']), (1, 1, 1), .62 * P['lit'] ** 2)
    for a, b, d in (((400, 742), (470, 610), (540, 690)), ((540, 690), (604, 580), (668, 700))): poly(c, [(lerp(b[0], a[0], .55), lerp(b[1], a[1], .55)), b, (lerp(b[0], d[0], .55), lerp(b[1], d[1], .55)), (b[0] + 14, b[1] + 66), (b[0] - 6, b[1] + 44), (b[0] - 20, b[1] + 74)]); fillc(c, sn)
    if ice:      # the glacier: comes down between the peaks and ends as a cliff in the water
        path(c, ('M', 404, 906), ('C', 430, 850, 520, 838, 500, 790), ('C', 486, 752, 512, 716, 552, 690), ('L', 596, 694), ('C', 584, 730, 570, 752, 604, 790), ('C', 640, 830, 676, 860, 686, 906), 'Z'); lgrad(c, 0, 690, 0, 906, ((0, P['ice'][0]), (1, P['ice'][1]))); c.fill()
        for u in (.24, .5, .76): c.new_path(); c.move_to(lerp(556, 592, u), 700); c.curve_to(lerp(500, 588, u), 740, lerp(492, 596, u), 770, lerp(506, 610, u), 800); c.curve_to(lerp(500, 640, u), 836, lerp(446, 660, u), 850, lerp(424, 676, u), 880); c.set_source_rgba(*mix(col_(P['ice'][2]), col_(P['near']), .35), .55); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        poly(c, [(404, 908), (420, 858), (452, 846), (486, 854), (520, 842), (560, 852), (598, 842), (640, 856), (668, 848), (690, 908)]); lgrad(c, 0, 842, 0, 908, ((0, P['ice'][0]), (.4, P['ice'][1]), (1, P['ice'][2]))); c.fill()
        for i in range(12): x = 424 + 22 * i; line(c, [(x, 862 + 5 * math.sin(i * 1.7)), (x + 5 * math.sin(i * 3), 904)], 5, col_(P['ice'][2]), .55)
    for q, (W_, sg) in enumerate(((WALL_L, 1), (WALL_R, -1))):
        e = -300 if sg > 0 else W + 300; pts = list(W_) + [(e, 906), (e, W_[0][1])]
        if sg < 0 and (scar > .01 or hide):      # the slab is gone: a pale hollow instead of the ledge
            pts = [(1200, 40), (1070, 120), (1120, 250), (1090, 420), (1000, 540), (900, 560), (826, 470), (812, 520), (744, 630), (704, 752), (650, 850), (632, 906), (e, 906), (e, 40)]
        poly(c, pts); lgrad(c, 0, 80, 0, 906, ((0, P['mid']), (.55, mix(col_(P['mid']), col_(P['near']), .5)), (1, P['near']))); c.fill(); c.save(); poly(c, pts); c.clip(); R = random.Random(11 + q)
        for i in range(34):      # ledges and streaks that follow the slope
            v = R.random(); y = lerp(150, 880, v); xw = np.interp(y, [p[1] for p in W_], [p[0] for p in W_]); x = xw - sg * R.uniform(20, 420); L_ = R.uniform(26, 120); line(c, [(x, y), (x + sg * L_ * .34, y + L_)], R.uniform(4, 10), mix(col_(P['mid']), (1, 1, 1) if i % 3 else col_(P['near']), .14 if i % 3 else .6), .55)
        c.restore(); line(c, list(W_), 9, ink, .85 if P['lit'] > .6 else .5)
        for i in range(17): y = lerp(560, 898, R.random() ** .6); xw = float(np.interp(y, [p[1] for p in W_], [p[0] for p in W_])); x = xw - sg * R.uniform(16, 300); spruce32(c, x, y + 8, R.uniform(46, 92), P, i + 40 * q, 0, .35, near=False)
        spruce_ = [(xw_, yy) for xw_, yy in ()]
    if falls:
        for x, y0, y1, w in ((196, 392, 900, 8), (300, 610, 902, 5), (930, 330, 902, 7) if not (scar > .01 or hide) else (960, 560, 902, 6)):
            Q = [(x + (6 * math.sin(i * 1.7)) + (y0 - y1) * 0 + i * (3 if x < 540 else -4), lerp(y0, y1, i / 9)) for i in range(10)]; line(c, Q, w, (1, 1, 1), .50 * (.4 + .6 * P['lit'])); [line(c, [(Q[j][0], lerp(Q[j][1], Q[j + 1][1], u)), (lerp(Q[j][0], Q[j + 1][0], .3), lerp(Q[j][1], Q[j + 1][1], min(1, u + .3)))], w * .6, (1, 1, 1), .7) for j in range(9) for u in [((t * 1.9 + j * .37) % 1)]]
    c.restore()
    if water: sea32(c, t, P, hz)
    return P
def slab32(c, P, k=0.0, t=0.0, a=1.0):
    """The piece of the mountain that breaks off. k: 0 it still holds, 1 it is in the water."""
    ink = mink(P['lit']); X = [p[0] for p in SLAB]; cx, cy = sum(X) / len(X), sum(p[1] for p in SLAB) / len(SLAB); f = k * k; dx, dy, rot = -250 * f, 560 * f, -.62 * f; c.save(); c.translate(cx + dx, cy + dy); c.rotate(rot); c.translate(-cx, -cy)
    R = random.Random(8); br = ease(ramp(k, .10, .6)); parts = [[(984, 190), (926, 300), (838, 390), (826, 470), (930, 440), (1010, 330)], [(826, 470), (900, 560), (1000, 540), (1010, 440), (930, 440)], [(984, 190), (1010, 330), (930, 440), (1010, 440), (1000, 540), (1090, 420), (1120, 250), (1070, 120)]]
    for i, Q in enumerate(parts):
        gx, gy = sum(p[0] for p in Q) / len(Q) - cx, sum(p[1] for p in Q) / len(Q) - cy; c.save(); c.translate(gx * .55 * br, gy * .45 * br); c.translate(cx + gx, cy + gy); c.rotate((-.3, .4, .22)[i] * br); c.translate(-cx - gx, -cy - gy); poly(c, Q); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, 120, 0, 560, ((0, P['rock'][0]), (1, P['rock'][1]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(10); c.stroke(); c.restore()
    c.restore()
def sea32(c, t, P, hz=HZ32, y1=H + 60, x0=-300, x1=W + 300, gl=1.0):
    """The water in front of us, with bands of light on it."""
    c.rectangle(x0, hz, x1 - x0, y1 - hz); lgrad(c, 0, hz, 0, max(hz + 700, y1 - 200), ((0, P['sea'][0]), (.16, P['sea'][1]), (.55, P['sea'][2]), (1, P['sea'][3]))); c.fill(); R = random.Random(17)
    for i in range(46): v = R.random() ** 1.6; y = hz + 8 + (H - hz) * v; L_ = lerp(26, 190, v) * R.uniform(.5, 1.2); x = R.uniform(-80, W + 80) + 18 * math.sin(t * .8 + i); line(c, [(x - L_, y), (x + L_, y)], lerp(3, 9, v), mix(col_(P['sea'][0]), (1, 1, 1), .25), gl * (.30 + .20 * math.sin(t * 1.7 + i * 1.9)) * (1 - .55 * v))

# ---------------- the wave, before it is there and when it is ----------------
def ghost32(c, P_, t, w=11, col=(1, 1, 1), a=1.0, dash=(34, 24), fill=.0, close=False, speed=60):
    """A dashed line that runs along: something that is not there yet."""
    poly(c, P_, close); 
    if fill > 0: c.set_source_rgba(*col, fill * a); c.fill_preserve()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_dash(list(dash), -t * speed); c.set_source_rgba(*INK, .55 * a); c.set_line_width(w + 9); c.stroke_preserve(); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([])
def bez32(B, n=14):
    O = []
    for a, b, d, e in B: O += [tuple((1 - u) ** 3 * a[j] + 3 * (1 - u) ** 2 * u * b[j] + 3 * (1 - u) * u * u * d[j] + u ** 3 * e[j] for j in (0, 1)) for u in [i / n for i in range(n)]]
    return O + [B[-1][3]]
BACK = [((-.30, .0), (.02, .06), (.20, .52), (.36, .82)), ((.36, .82), (.46, 1.00), (.68, 1.05), (.84, .90)), ((.84, .90), (.94, .80), (.97, .66), (.90, .54))]
FACE = [((.90, .54), (.88, .66), (.78, .74), (.68, .69)), ((.68, .69), (.52, .60), (.50, .30), (.66, .12)), ((.66, .12), (.74, .04), (.90, .01), (1.10, .0))]
def curl32(x, y, w, h, n=14):
    """The outline of a very large wave that leans to the right, as points. x, y: its foot; w, h: how wide and how high."""
    return [(x + q[0] * w, y - q[1] * h) for q in bez32(BACK, n) + bez32(FACE, n)[1:]]
def inner32(w, h, x, y):
    """Lines that follow the water up its back, for the same wave."""
    return [[(x + q[0] * w, y - q[1] * h) for q in bez32([((a, .0), (a + .20, .10), (.34 + .10 * i, .46 + .02 * i), (.52 + .10 * i, .74 - .02 * i)), ((.52 + .10 * i, .74 - .02 * i), (.60 + .08 * i, .82), (.72 + .04 * i, .86 - .02 * i), (.82, .78 - .06 * i))], 10)] for i, a in enumerate((.02, .20, .36))]
def bigwave32(c, x, y, w, h, P, t, lw=14, a=1.0, foam=1.0):
    """The same wave for real: deep water at its foot, light shining through its lip, foam on the edge."""
    ink = mink(P['lit']); Q = curl32(x, y, w, h); wob = [(q[0] + 5 * math.sin(t * 5 + i * .5), q[1] + 4 * math.sin(t * 6 + i * .7)) for i, q in enumerate(Q)]; m = len(bez32(BACK))
    poly(c, wob); lgrad(c, 0, y - h, 0, y, ((0, mix(col_(P['sea'][0]), (1, 1, 1), .35)), (.35, mix(col_(P['sea'][1]), rgb('4FC0C0'), .22)), (1, P['sea'][2]))); c.set_line_join(cairo.LINE_JOIN_ROUND); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); c.save(); poly(c, wob); c.clip()
    for i, L_ in enumerate(inner32(w, h, x, y)): line(c, L_, lw * .9, mix(col_(P['sea'][0]), (1, 1, 1), .6), .55)
    for i in range(5): line(c, [(q[0] - w * (.03 + .035 * i), q[1] + h * (.03 + .02 * i)) for q in wob[m + 6:m + 26]], lw * .7, mix(col_(P['sea'][2]), col_(P['sea'][3]), .5), .5)
    c.restore()
    if foam > .01:
        R = random.Random(9); E = wob[int(m * .52):m + 3]
        for i, (X, Y) in enumerate(E): r = w * R.uniform(.030, .062) * foam * (.85 + .15 * math.sin(t * 9 + i)); c.new_path(); c.arc(X + R.uniform(-.01, .02) * w, Y - r * .2, r, 0, 7); fill_stroke(c, mix((1, 1, 1), col_(P['sea'][0]), .08), lw * .55, ink)
        for i, (X, Y) in enumerate(E): r = w * R.uniform(.026, .050) * foam; c.new_path(); c.arc(X, Y, r, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
        for i in range(12): v = (t * R.uniform(.8, 1.4) + R.random()) % 1; X, Y = E[R.randrange(len(E) // 2, len(E))]; q = w * R.uniform(.008, .020) * (1 - v * .5); c.new_path(); c.arc(X + w * .16 * v, Y + h * (.42 * v * v - .10 * v), q, 0, 7); c.set_source_rgba(1, 1, 1, 1 - v); c.fill()
TOWER = [(-.120, 0), (-.120, .20), (-.092, .20), (-.092, .56), (-.070, .56), (-.070, .72), (-.044, .72), (-.044, .800), (-.020, .845), (-.010, .860), (-.007, 1.0), (.007, 1.0), (.010, .860), (.020, .845), (.044, .800), (.044, .72), (.070, .72), (.070, .56), (.092, .56), (.092, .20), (.120, .20), (.120, 0)]
def tower32(c, x, y, h, t, a=1.0, col=SUN, lab=True, k=1.0):
    """A very tall building as a dashed outline. y: street, h: its height with the antenna."""
    P_ = [(x + q[0] * h, y - q[1] * h * k) for q in TOWER]; ghost32(c, P_, t, 9, col, a, (22, 15), .12, True, 40)
    if k > .9: [line(c, [(x + v * h, y - h * .06), (x + v * h, y - h * (.52 if abs(v) > .05 else .68))], 4, col, .35 * a) for v in (-.06, -.03, 0, .03, .06)]
def runup32(c, t, k, P, y0=1000, top=430, seed=6, a=1.0):
    """The water that runs up the left wall. k: how far up, 1 is 1,578 feet. y0: the sea, top: as high as it gets."""
    if k <= .005: return
    Y = lerp(y0, top, k); xw = lambda y: float(np.interp(y, [p[1] for p in WALL_L] + [1400], [p[0] for p in WALL_L] + [640])); R = random.Random(seed); n = 22; E = []
    for i in range(n + 1): u = i / n; E.append((lerp(-300, xw(Y) + 60, u), Y + 30 * math.sin(u * 15 + t * 7) + R.uniform(-26, 26) - 30 * u))
    for i in range(1, 15): u = i / 14; y = lerp(Y, y0 + 110, u ** .8); E.append((xw(y) + 60 + 210 * u * u * k + 22 * math.sin(y * .03 + t * 8), y))
    Q = E + [(760, y0 + 170), (700, y0 + 330), (-300, y0 + 380)]; poly(c, Q); zz = (y0 + 40 - Y) / (y0 + 165 - Y); lgrad(c, 0, Y, 0, y0 + 165, ((0, mix(col_(P['sea'][0]), (1, 1, 1), .55), a), (.30 * zz, mix(col_(P['sea'][1]), rgb('4FA8C0'), .40), a), (zz, mix(col_(P['sea'][2]), rgb('3A7FA0'), .35), a), (1, mix(col_(P['sea'][2]), rgb('3A7FA0'), .35), 0))); c.fill(); c.save(); poly(c, Q); c.clip()
    for i in range(52): x = R.uniform(-60, 780); y = lerp(Y, y0 + 120, R.random()) - (t * 520 * R.uniform(.5, 1)) % 220; L_ = R.uniform(60, 210); line(c, [(x, y + L_), (x + 10 * math.sin(i), y)], R.uniform(4, 13), (1, 1, 1), .30 * a)
    c.restore(); ink = mink(P['lit']); D = []; [D.extend([(lerp(p[0], q[0], j / 3), lerp(p[1], q[1], j / 3)) for j in range(3)]) for p, q in zip(E, E[1:])]
    for w_, col in ((9, ink), (0, (1, 1, 1))):
        R = random.Random(seed + 1)
        for i, (x, y) in enumerate(D): r = R.uniform(26, 62) * (.85 + .15 * math.sin(t * 11 + i)) * (1 if i < 3 * n + 12 else lerp(1, .5, (i - 3 * n - 12) / 32)); c.new_path(); c.arc(x + 6 * math.sin(t * 15 + i), y - r * .15 + R.uniform(-10, 16), max(2, r) + w_, 0, 7); c.set_source_rgba(*col, a); c.fill()
    for i in range(30): x, y = E[R.randrange(n + 5)]; v = (t * R.uniform(.9, 1.6) + R.random()) % 1; q = R.uniform(5, 17) * (1 - .5 * v); c.new_path(); c.arc(x + 200 * (R.random() - .25) * v, y - 260 * v * (1 - v) * 1.6 - 24, q, 0, 7); c.set_source_rgba(1, 1, 1, .95 * a * (1 - v)); c.fill()
def feet32(c, v, x=540, y=500, size=150, col=SUN, k=1.0, unit='FT', a=1.0):
    """A number of feet in big letters."""
    if k <= .02: return
    s = f'{int(round(v)):,}'; w1, w2 = tw(s, size), tw(unit, size * .5); c.save(); c.translate(x, y); c.scale(k, k); x0 = -(w1 + size * .12 + w2) / 2; c.push_group(); text(c, s, x0, 0, size, col, stroke=size * .11, align='l'); text(c, unit, x0 + w1 + size * .12, 0, size * .5, PAPER, stroke=size * .08, align='l'); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a); c.restore()

# ---------------- the camp, cut open from the sea up into the woods ----------------
TIDE, STOP = 1190, 872      # the water at high tide, and where the big one stopped
GROUND = [(-400, 1600), (-60, 1400), (60, 1300), (170, 1206), (236, 1172), (330, 1158), (452, 1146), (512, 1096), (572, 1020), (632, 936), (694, 884), (764, 860), (1030, 852), (1100, 812), (1210, 730), (1500, 590), (1800, 480)]
def gy32(x): return float(np.interp(x, [p[0] for p in GROUND], [p[1] for p in GROUND])) + 4 * math.sin(x * .05) + 3 * math.sin(x * .013 + 1)
def kayak32(c, x, y, s, col, rot=0.0, lit=1.0, gear=True, flip=1):
    """A sea kayak from the side. x, y: under its middle; s: its length."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * flip); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .016; q = mt(col, lit)
    path(c, ('M', -.53, -.150), ('C', -.44, -.110, -.34, -.098, -.20, -.100), ('L', .20, -.104), ('C', .34, -.104, .44, -.118, .54, -.168), ('C', .50, -.070, .40, .0, .22, .0), ('L', -.22, .0), ('C', -.40, .0, -.48, -.060, -.53, -.150), 'Z'); fill_stroke(c, q, lw, ink)
    c.save(); path(c, ('M', -.53, -.150), ('C', -.44, -.110, -.34, -.098, -.20, -.100), ('L', .20, -.104), ('C', .34, -.104, .44, -.118, .54, -.168), ('C', .50, -.070, .40, .0, .22, .0), ('L', -.22, .0), ('C', -.40, .0, -.48, -.060, -.53, -.150), 'Z'); c.clip(); c.rectangle(-.6, -.040, 1.2, .1); fillc(c, mt(PAPER, lit), .92); line(c, [(-.6, -.042), (.6, -.042)], .010, ink, .8); c.restore()
    rr(c, -.085, -.134, .19, .038, .018); fill_stroke(c, ink, lw * .8, ink); [(oval(c, k, -.110, .042, .014), fill_stroke(c, mt('3A3F70', lit), lw * .7, ink)) for k in (-.27, .28)]; line(c, [(-.44, -.120), (-.31, -.102)], .008, ink, .7); line(c, [(.33, -.108), (.47, -.132)], .008, ink, .7); c.restore()
KC = ('E8475F', 'FFC23D', '4FA3E8')
CT = 'FF8A5C'
def tent32(c, x, y, s, P, t=0.0, glow_=.0, open_=0.0, col=CT, a=1.0, who=None):
    """A low tunnel tent from the side, its door toward the sea (left). x, y: ground under its middle; s: its length."""
    lit = P['lit']; ink = mink(lit); C = mt(col, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .024
    if glow_ > .02: glow(c, .02, -.20, .95, rgb('FFC46A'), .55 * glow_ * a)
    B_ = (('M', -.56, .0), ('C', -.50, -.06, -.44, -.30, -.30, -.42), ('C', -.12, -.52, .16, -.50, .30, -.38), ('C', .42, -.28, .47, -.10, .50, .0), 'Z'); path(c, *B_); g = cairo.RadialGradient(.0, -.18, .02, .0, -.18, .62); g.add_color_stop_rgb(0, *mix(C, rgb('FFF0B4'), .85 * glow_)); g.add_color_stop_rgb(.6, *mix(C, rgb('FFC85A'), .30 * glow_)); g.add_color_stop_rgb(1, *mix(C, INK, .28 * (1 - .4 * glow_))); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    c.save(); path(c, *B_); c.clip(); path(c, ('M', -.30, .1), ('L', -.30, -.44), ('L', -.12, -.50), ('L', -.12, .1), 'Z'); fillc(c, mt(PAPER, lit), .55 + .2 * glow_)
    if who: who(c)
    c.restore()
    for k, h in ((-.30, .43), (.12, .49), (.36, .33)): c.new_path(); c.move_to(k + .05, 0); c.curve_to(k + .07, -h * .5, k + .04, -h * .9, k - .005, -h * .985); c.set_source_rgb(*ink); c.set_line_width(lw * .7); c.stroke()
    if open_ > .05: path(c, ('M', -.545, .0), ('C', -.49, -.06, -.44, -.29, -.31, -.40), ('L', -.27, .0), 'Z'); fill_stroke(c, mix(rgb('2A2348'), rgb('FFD27A'), .7 * glow_), lw * .7, ink)
    line(c, [(-.31, -.41), (-.70, .02)], .010, mt(PAPER, lit), .9); line(c, [(.31, -.37), (.66, .02)], .010, mt(PAPER, lit), .9); c.restore()
def roots32(c, x, y, P, s=1.0, seed=2, lw=9):
    """Roots that hold on to a bank, down from the foot of a tree."""
    ink = mink(P['lit']); q = mt('7A564A', P['lit'])
    for i, (dx, dy, w) in enumerate(((-150, 150, 26), (-90, 210, 20), (-26, 170, 17), (60, 120, 18), (110, 70, 22))): Q = [(x + dx * s * u + 14 * s * math.sin(u * 5 + i), y + dy * s * u ** 1.25) for u in [j / 8 for j in range(9)]]; [line(c, Q[j:j + 2], (w * s * (1 - .10 * j)) + lw, ink) for j in range(8)]; [line(c, Q[j:j + 2], w * s * (1 - .10 * j), q) for j in range(8)]
def bigtree32(c, x, y, s, P, seed=1, t=0.0, lw=11, sway=0.0): spruce32(c, x, y, s, P, seed, lw, 0, sway, .20)
def branch32(c, x, y, L_, P, t=0.0, bend=0.0, lw=9, face=-1):
    """A low branch with needles that sticks out over the bank. Returns its tip."""
    ink = mink(P['lit']); Q = [(x + face * L_ * u, y - L_ * .10 * math.sin(u * 2.4) + bend * L_ * u * u + 3 * math.sin(t * 2 + u * 3) * u) for u in [i / 9 for i in range(10)]]; line(c, Q, L_ * .085 + lw, ink); line(c, Q, L_ * .085, mt('7A564A', P['lit']))
    for i, (X, Y) in enumerate(Q[2:]):
        for d in (-1, 1): a = d * 1.1 + (0 if face > 0 else math.pi); l = L_ * (.20 - .012 * i); e = (X + math.cos(a) * l, Y + math.sin(a) * l * .8 + l * .22); line(c, [(X, Y), e], L_ * .055 + lw * .8, ink); line(c, [(X, Y), e], L_ * .055, col_(P['tree'][0]))
    return Q[-1]
def flood32(c, t, P, y, a=.93, rough=0.0, x1=None, foam=1.0, run=0.0):
    """The sea in front of the cut, up to the height y, as far as the ground lets it. rough: how wild it is; run: it streams to the right."""
    xs = [x for x in range(-300, 1700, 14) if gy32(x) > y - 2]; xe = x1 if x1 is not None else (max(xs) if xs else -300); amp = 5 + 26 * rough; T_ = [(x, y + amp * (.6 * math.sin(x * .021 - t * (2 + 5 * run)) + .4 * math.sin(x * .047 + t * 3.1)) * min(1, (xe - x) / 160 + .10)) for x in range(-300, int(xe) + 1, 14)] + [(xe, y)]
    B_ = [(x, gy32(x) + 3) for x in range(int(xe), -301, -14)]; poly(c, T_ + B_); lgrad(c, 0, y, 0, y + 520, ((0, mix(col_(P['sea'][0]), col_(P['sea'][1]), .55), a), (.30, P['sea'][1], a), (1, P['sea'][3], 1))); c.fill()
    c.save(); poly(c, T_ + B_); c.clip(); R = random.Random(5)
    for i in range(int(16 + 40 * rough)): X = -300 + (R.uniform(0, 1600) + t * (40 + 620 * run) * R.uniform(.6, 1.2)) % 1600; Y = y + R.uniform(18, 420); L_ = R.uniform(30, 120) * (1 + run); line(c, [(X, Y), (X + L_, Y + R.uniform(-6, 6))], R.uniform(4, 9), (1, 1, 1), .20 + .20 * rough)
    c.restore(); line(c, T_, 9 + 9 * rough, (1, 1, 1), .75 * foam)
    if rough > .15: [(c.new_path(), c.arc(X, Y - 2, R.uniform(8, 26) * rough * (.8 + .2 * math.sin(t * 10 + i)), 0, 7), c.set_source_rgba(1, 1, 1, .9), c.fill()) for i, (X, Y) in enumerate(T_[::3])]
    return T_, xe
def camp32(c, t, P=None, tod='eve', tod2=None, k=0.0, level=TIDE, rough=0.0, run=0.0, tent=1.0, glow_=.0, boats=1.0, tree=True, ribbon=0.0, back=None, front=None, open_=0.0, rain=None, far=True, wet=0.0, tenta=1.0, wind=.5, spot_=None):
    """The whole camp from the side: sea, beach with three boats, bank with roots, woods with the tent. level: where the sea stands. back(c, P): behind the ground, front(c, P): before the water. boats: how much of them is still there."""
    P = P or pal32(tod, tod2, k); ink = mink(P['lit']); putsky32(c, tod, 980, tod2, k)
    if far:
        for y, col, sd, am in ((900, P['far'], 3, 170), (980, P['mid'], 8, 150)): R = random.Random(sd); Q = [(-320, 1300)]; x = -320; [Q.append((x + 128 * i, y - am * (R.uniform(.35, 1) if i % 2 else R.uniform(0, .4)))) for i in range(18)]; poly(c, Q + [(1980, 1300)]); fillc(c, col)
        c.rectangle(-300, 1000, 2100, 400); lgrad(c, 0, 1000, 0, 1240, ((0, P['sea'][0]), (1, P['sea'][1]))); c.fill()
    grove32(c, 700, 1600, 0, 240, 430, P, 5, 19, .45, lambda x: gy32(x) + 4)
    for x, s, sd in ((985, 700, 21), (1120, 640, 23), (820, 560, 22), (1330, 700, 24)): spruce32(c, x, gy32(x) + 6, s, P, sd, 8, .10, .5 * math.sin(t * .9 + x), near=True)
    (back(c, P) if back else None)
    if tent > .02: tent32(c, 896, 860, 292 * tent, P, t, glow_, open_, a=tenta)
    rain32(c, t, P['rain'] if rain is None else rain)
    G = [(x, gy32(x)) for x in range(-300, 1701, 14)]; poly(c, G + [(1700, H + 80), (-300, H + 80)]); lgrad(c, 0, 850, 0, 1500, ((0, P['soil'][0]), (1, P['soil'][1]))); c.fill(); R = random.Random(12)
    for i in range(46): x = R.uniform(-60, 1200); y = gy32(x) + R.uniform(34, 700); oval(c, x, y, R.uniform(8, 30), R.uniform(6, 18), R.uniform(-.4, .4)); fillc(c, mix(col_(P['soil'][1]), (1, 1, 1), R.uniform(.05, .20)), .55)
    S_ = [p for p in G if p[0] <= 520]; poly(c, S_ + [(p[0], p[1] + 46 - 34 * max(0, (p[0] - 430) / 90)) for p in reversed(S_)]); lgrad(c, 0, 1000, 0, 1400, ((0, P['sand'][0]), (1, P['sand'][1]))); c.fill()
    for i in range(80): x = R.uniform(-200, 500); y = gy32(x) + R.uniform(4, 30); oval(c, x, y, R.uniform(5, 13), R.uniform(4, 8)); fillc(c, mix(col_(P['sand'][1]), (1, 1, 1) if i % 2 else INK, .16 if i % 2 else .22), .8)
    M_ = [p for p in G if p[0] >= 500]; line(c, [(p[0], p[1] + 4) for p in M_], 26, mix(col_(P['tree'][0]), rgb('8CB25A'), .30 * P['lit'])); line(c, G, 10, ink)
    for i in range(56): x = R.uniform(520, 1500); y = gy32(x); h = R.uniform(14, 34); line(c, [(x, y), (x + h * .3 * math.sin(t * 1.6 + i), y - h)], 6, col_(P['tree'][i % 2]), .95)
    if tree: roots32(c, 640, gy32(640) - 2, P, .80); spruce32(c, 640, gy32(640) + 6, 820, P, 7, 11, 0, .5 * math.sin(t * .9), .235); tip = branch32(c, 640, 834, 128, P, t); (bow(c, tip[0] + 6, tip[1] + 12, 58, t, wind, clamp(.5 + .5 * P['lit']), ink, 1.0) if ribbon > .5 else None)
    if boats > .02: [kayak32(c, 372 + 30 * j, gy32(372) + 8 - 30 * j, 262, KC[j], -.10 - .05 * j, P['lit']) for j in (2, 1, 0)]
    (spot_(c, P) if spot_ else None)
    if level < 1600: flood32(c, t, P, level, .93, rough, run=run)
    (front(c, P) if front else None); return P

# ---------------- in the tent ----------------
BAG32 = ('3E6FD0', '9A6FC0', '3FA06A')      # him, and his two friends
def lying32(c, Q, t, r, col, lit=1.0, lw=None):
    """A sleeping bag from the side along the points Q (from the neck to the feet). r: the size of the head that belongs to it."""
    ink = mink(lit); lw = lw or r * .115; W0 = r * 2.05; n = len(Q); w = lambda i: W0 * (1 - .30 * (i / (n - 1)) ** 1.6) * (1 + .010 * math.sin(t * 2.2)); C = mt(col, lit)
    for e, q in ((lw * 2, ink), (0, C)): [line(c, Q[i:i + 2], w(i) + e, q) for i in range(n - 1)]
    for i in range(2, n - 1, 2):
        (x0, y0), (x1, y1) = Q[i - 1], Q[min(n - 1, i + 1)]; a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2; h = w(i) * .47; X, Y = Q[i]; k = .10 * r; c.new_path(); c.move_to(X - math.cos(a) * h, Y - math.sin(a) * h); c.curve_to(X - math.cos(a) * h * .3 + k, Y - math.sin(a) * h * .3, X + math.cos(a) * h * .3 + k, Y + math.sin(a) * h * .3, X + math.cos(a) * h, Y + math.sin(a) * h); c.set_source_rgba(*mix(C, ink, .32), .9); c.set_line_width(lw * .62); c.stroke()
    [line(c, [(q[0], q[1] - w(i) * .34) for i, q in list(enumerate(Q))[1:-2]], lw * .5, mix(C, (1, 1, 1), .35), .6)]
def rootcut32(c, t, P, up=1.0, y=1120, lw=16, glad=0.0):
    """The ground under the tent, cut open, with one long root that comes up in the middle. up: how high it stands."""
    ink = mink(P['lit']); c.rectangle(-300, y, W + 600, H); lgrad(c, 0, y, 0, y + 620, ((0, P['soil'][0]), (1, P['soil'][1]))); c.fill(); R = random.Random(4)
    for i in range(34): X, Y = R.uniform(-40, W + 40), y + R.uniform(50, 760); oval(c, X, Y, R.uniform(10, 40), R.uniform(8, 24), R.uniform(-.5, .5)); fillc(c, mix(col_(P['soil'][1]), (1, 1, 1), R.uniform(.06, .20)), .6)
    Q = rootline32(y, up); q = mt('9A6A50', P['lit']); hi = mt('C08C68', P['lit']); n = len(Q); w = lambda i: 74 - 26 * abs(i / (n - 1) - .42) * 2
    for B in ([(250, y + 250), (180, y + 330), (90, y + 380), (-40, y + 396)], [(330, y + 150), (300, y + 260), (330, y + 380), (300, y + 470)], [(850, y + 210), (880, y + 320), (960, y + 380), (1010, y + 480)], [(760, y + 120), (900, y + 130), (1000, y + 210), (1130, y + 236)]): [line(c, B, z, k) for z, k in ((34 + lw, ink), (34, q))]
    for e, k in ((lw, ink), (0, q)): [line(c, Q[i:i + 2], w(i) + e, k) for i in range(n - 1)]
    line(c, [(p[0], p[1] - 18) for p in Q[7:-7]], 11, hi, .8); [line(c, [(p[0] - 8, p[1] + 2), (p[0] + 10, p[1] + 14)], 6, mix(q, ink, .45), .8) for p in Q[5:-5:4]]
def rootline32(y, up=1.0): return [(lerp(150, 960, u), y + 300 * (1 - math.sin(math.pi * u)) ** 1.35 + 20 - 96 * up * math.exp(-((u - .50) / .20) ** 2)) for u in [i / 30 for i in range(31)]]
def floor32(x, y, up=1.0): return y - 92 * up * math.exp(-((x - 556) / 165) ** 2)
def wall32(c, t, P, y=1120, glow_=0.0, lamp=(860, 520), sweep=None, shadow=0.0, col=CT):
    """The inside of the tent wall. glow_: a lamp that is on; sweep: (x, y, k) a light that goes by outside; shadow: the branch it throws on the cloth."""
    C = mt(col, P['lit']); dk = mix(col_(P['sky'][1]), INK, .35); base = mix(mix(C, dk, .55 if P['lit'] < .7 else .18), C, .5 * glow_); c.rectangle(-300, -300, W + 600, y + 320); g = cairo.RadialGradient(*lamp, 30, *lamp, 1150); g.add_color_stop_rgb(0, *mix(base, rgb('FFF0C0'), .75 * glow_)); g.add_color_stop_rgb(.5, *base); g.add_color_stop_rgb(1, *mix(base, INK, .42)); c.set_source(g); c.fill()
    if sweep and sweep[2] > .01: x, yy, k = sweep; soft(c, x, yy, 640, 560, rgb('FFD27A'), .72 * k); soft(c, x, yy, 240, 220, rgb('FFF3C9'), .85 * k)
    if shadow > .01:
        x = sweep[0] if sweep else 540
        for i in range(9): X = 760 - 62 * i - (x - 540) * .30; Y = 640 + 14 * math.sin(i * .6) - (x - 540) * .02; [line(c, [(X, Y), (X - 34, Y + d * 58)], 26, INK, .26 * shadow) for d in (-1, 1)]
        line(c, [(1000 - (x - 540) * .30, 600), (250 - (x - 540) * .30, 652)], 24, INK, .26 * shadow)
    for k in (-1, 1): c.new_path(); c.move_to(540 + k * 700, y + 30); c.curve_to(540 + k * 600, 700, 540 + k * 330, 330, 540 - k * 260, 120); c.set_source_rgba(*INK, .40); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgba(*mix(base, (1, 1, 1), .35), .8); c.set_line_width(9); c.stroke()
    for i, x in enumerate((120, 330, 760, 970)): c.new_path(); c.move_to(x, y); c.curve_to(x + (540 - x) * .12, 820, x + (540 - x) * .32, 520, x + (540 - x) * .6, 180); c.set_source_rgba(*INK, .12); c.set_line_width(7); c.stroke()
def zz32(c, x, y, t, s=1.0, a=1.0, ph=0.0, n=3, col=PAPER):
    for i in range(n): v = ((t * .55 + i / n + ph) % 1); text(c, 'Z', x + 46 * s * v + 12 * s * math.sin(v * 7 + i), y - 170 * s * v, (30 + 44 * v) * s, col, stroke=(4 + 5 * v) * s) if a * math.sin(math.pi * v) > .35 else None
def snorer32(c, x, y, r, t, seed, lit=1.0, side=1, ph=0.0, hair=True):
    """A friend who sleeps: a head on its side, mouth a little open."""
    from assets_poles import face26
    c.save(); c.translate(x, y); c.rotate(-side * 1.30 + .02 * math.sin(t * 2 + ph)); face26(c, 0, 0, r, seed, blink=1.0, talk=.28 + .22 * math.sin(t * 2.2 + ph), lit=lit, back=False); c.restore()

# ---------------- the chart ----------------
WAY32 = [(848, 520), (806, 588), (744, 632), (694, 694), (704, 770), (668, 838), (590, 872), (516, 902), (468, 966), (474, 1044), (430, 1108), (352, 1146), (276, 1160)]
def way32(u):
    """The point at u (0 at the glacier, 1 at the camp) of the way the wave takes, and its direction."""
    n = len(WAY32) - 1; v = clamp(u) * n; i = min(n - 1, int(v)); f = v - i; a, b = WAY32[i], WAY32[i + 1]; p0, p3 = WAY32[max(0, i - 1)], WAY32[min(n, i + 2)]; q = [((-f ** 3 + 2 * f * f - f) * p0[j] + (3 * f ** 3 - 5 * f * f + 2) * a[j] + (-3 * f ** 3 + 4 * f * f + f) * b[j] + (f ** 3 - f * f) * p3[j]) / 2 for j in (0, 1)]; return q[0], q[1], math.atan2(b[1] - a[1], b[0] - a[0])
def chart32(c, t, wave=-1.0, cross=1.0, pin=1.0, dash=1.0, words=True, date=1.0):
    """A sea chart of the fjord. wave: where the wave is (0 glacier, 1 camp, under 0 not yet)."""
    c.rectangle(-300, -300, W + 600, H + 600); fillc(c, 'E9D9B4'); R = random.Random(3)
    for i in range(26): X, Y = R.uniform(-100, W + 100), R.uniform(300, H); [oval(c, X, Y, 60 + 26 * j, 34 + 15 * j, .3 * math.sin(i)) or (c.set_source_rgba(*rgb('B99C6C'), .34), c.set_line_width(4), c.stroke()) for j in range(3)]
    Q = [way32(i / 60)[:2] for i in range(61)]
    for w, col in ((168, '8C7448'), (152, 'A9D6DA'), (96, '8CC4D0')): line(c, Q, w, rgb(col)); oval(c, 236, 1216, w * 1.55, w * 1.02); fillc(c, col); line(c, [(236, 1216), (-200, 1330)], w * 1.7, rgb(col))
    for x, y in ((742, 700), (560, 930), (500, 1060)): text(c, str(int(x) % 90 + 60), x, y, 26, rgb('5E8FA0'))
    oval(c, 266, 1176, 62, 40, .1); fill_stroke(c, rgb('C9BE86'), 8, rgb('8C7448')); [spruce32(c, 240 + 26 * i, 1184 + 6 * (i % 2), 58, TOD32['clear'], i, 5, near=False) for i in range(3)]
    poly(c, [(800, 470), (852, 428), (924, 440), (944, 500), (900, 552), (836, 556)]); fill_stroke(c, rgb('F4FBFF'), 8, rgb('7FA8BC')); [line(c, [(826 + 24 * i, 462 + 6 * i), (812 + 24 * i, 540)], 5, rgb('A9CCE0')) for i in range(4)]
    if words: c.save(); c.translate(610, 1290); c.restore(); text(c, 'TRACY ARM', 330, 560, 74, rgb('6A5330')); text(c, 'ALASKA', 330, 622, 46, rgb('8C7448')); (text(c, 'AUG 10, 2025', 330, 676, 40, rgb('C8462E')) if date > .5 else None)
    if dash > .01 and wave < 0: P_ = Q[:max(2, int(len(Q) * dash))]; c.new_path(); [c.line_to(*q) for q in P_]; c.set_dash([18, 16], -t * 40); c.set_source_rgba(*rgb('C8462E'), .9); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])
    if cross > .01: k = max(.02, out_back(clamp(cross), 2)); [line(c, [(884 - 40 * k, 500 - 40 * k * m), (884 + 40 * k, 500 + 40 * k * m)], w, col) for w, col in ((30, INK), (17, rgb('F0283C'))) for m in (1, -1)]
    if wave >= 0:
        for j in range(5):
            u = wave - .035 * j
            if u < 0: continue
            x, y, a = way32(u); c.save(); c.translate(x, y); c.rotate(a); c.new_path(); c.arc(-46, 0, 84, -.95, .95); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*INK, .85 if j == 0 else 0); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, 1 if j == 0 else .75 - .15 * j); c.set_line_width(20 if j == 0 else 12 - j * 1.5); c.stroke(); c.restore()
    if pin > .01:
        k = max(.02, out_back(clamp(pin), 2)); c.save(); c.translate(268, 1150); c.scale(k, k); path(c, ('M', 0, 0), ('C', -14, -40, -58, -70, -58, -122), ('C', -58, -164, -32, -186, 0, -186), ('C', 32, -186, 58, -164, 58, -122), ('C', 58, -70, 14, -40, 0, 0), 'Z'); fill_stroke(c, EMBER, 11); c.new_path(); c.arc(0, -124, 40, 0, 7); fill_stroke(c, PAPER, 8); c.save(); head(c, 0, -120, 27, halo=False, blink=1.0 if wave >= 0 else 0.0); c.restore(); c.restore()

# ---------------- who else is there ----------------
def seal32(c, x, y, s, t=0.0, look=0.0, lit=1.0, turn=0.0, blink=0.0):
    """A harbor seal on a piece of ice, resting like a banana. look: -1 left, 1 right; turn: 0 it looks at us, 1 back over its shoulder."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .022
    path(c, ('M', -.30, -.10), ('C', -.34, -.30, -.10, -.36, .10, -.28), ('C', .30, -.22, .42, -.20, .54, -.30), ('C', .60, -.36, .70, -.34, .66, -.24), ('C', .74, -.22, .72, -.12, .62, -.13), ('C', .50, -.02, .20, .02, -.10, .0), ('C', -.22, .0, -.28, -.02, -.30, -.10), 'Z'); fill_stroke(c, q('9AA4B4'), lw, ink); R = random.Random(2)
    for i in range(16): X = R.uniform(-.2, .46); oval(c, X, -.20 + R.uniform(-.06, .10) + .02 * X, R.uniform(.010, .024), R.uniform(.008, .016)); fillc(c, q('5E6880'), .8)
    path(c, ('M', -.04, -.06), ('C', -.02, .0, .06, .05, .12, .03), ('C', .14, -.02, .06, -.08, .02, -.10), 'Z'); fill_stroke(c, q('7E889C'), lw * .8, ink)
    c.save(); c.translate(-.27, -.30); c.rotate(-.06 + .03 * math.sin(t * 1.7) + turn * .10); lx = look * .03; oval(c, 0, 0, .165, .150); fill_stroke(c, q('A9B3C2'), lw, ink)
    for k in (-1, 1): X = lx + k * .062; Y = -.024; (oval(c, X, Y, .024, .030), fillc(c, ink), oval(c, X + .008 + look * .006, Y - .010, .008, .009), fillc(c, (1, 1, 1))) if blink < .5 else line(c, [(X - .02, Y), (X + .02, Y)], .010, ink)
    for k in (-1, 1): oval(c, lx * 1.4 + k * .030, .052, .046, .036); fill_stroke(c, q('CDD4DE'), lw * .55, ink); [line(c, [(lx * 1.4 + k * .05, .05 + .012 * j), (lx * 1.4 + k * .15, .034 + .028 * j)], .006, ink, .7) for j in range(3)]
    oval(c, lx * 1.5, .022, .026, .018); fillc(c, ink); c.restore(); c.restore()
def floe32(c, x, y, w, P, t=0.0):
    ink = mink(P['lit']); b = 5 * math.sin(t * 1.4); poly(c, [(x - w * .5, y + b), (x - w * .42, y - w * .05 + b), (x + w * .40, y - w * .06 + b), (x + w * .52, y + b), (x + w * .40, y + w * .10 + b), (x - w * .36, y + w * .11 + b)]); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, y - w * .06, 0, y + w * .11, ((0, P['ice'][0]), (.45, P['ice'][1]), (1, P['ice'][2]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(max(6, w * .018)); c.stroke(); return b
def radio32(c, x, y, s, rot=0.0, t=0.0, lit=1.0, on=1.0):
    """A small marine radio with its antenna."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(-.14, -.46), (-.14, -.92)], .10, ink); line(c, [(-.14, -.46), (-.14, -.90)], .045, mt('4A5070', lit)); rr(c, -.26, -.50, .52, 1.0, .10); fill_stroke(c, mt('FFC23D', lit), .06, ink); rr(c, -.18, -.38, .36, .26, .04); fill_stroke(c, mix(mt('27415A', lit), rgb('9DF5C0'), .8 * on), .04, ink); text(c, '16', 0, -.175, .20, INK); [line(c, [(-.13, .06 + .085 * i), (.13, .06 + .085 * i)], .035, ink) for i in range(4)]; c.new_path(); c.arc(.16, -.56, .055, 0, 7); fill_stroke(c, mt('E8475F', lit), .035, ink); c.restore()
    if on > .5: [(c.new_path(), c.arc(x, y - s * .55, s * (.42 + .24 * i + .24 * ((t * 1.6) % 1)), -2.4, -.75), c.set_source_rgba(*SUN, .9 * (1 - (i + (t * 1.6) % 1) / 3)), c.set_line_width(s * .055), c.stroke()) for i in range(3)]
def yacht32(c, x, y, s, t=0.0, lit=1.0, who=None):
    """A white motor yacht from the side. x, y: the water under its middle; s: its length. who(c): people on the aft deck, in units of its length."""
    ink = mink(lit); q = lambda v: mt(v, lit); b = .004 * math.sin(t * 1.5); c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, b); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .010
    rr(c, -.20, -.335, .40, .105, .03); fill_stroke(c, q('F6F4F0'), lw, ink); [(rr(c, -.165 + .072 * i, -.312, .052, .046, .010), fill_stroke(c, q('5E8FB8'), lw * .7, ink)) for i in range(5)]; path(c, ('M', -.02, -.335), ('L', .005, -.40), ('L', .045, -.40), ('L', .07, -.335), 'Z'); fill_stroke(c, q('E6E4EC'), lw, ink); oval(c, .025, -.415, .040, .018); fill_stroke(c, q('FFFFFF'), lw, ink); line(c, [(-.06, -.335), (-.075, -.43)], .005, ink)
    rr(c, -.30, -.235, .62, .12, .025); fill_stroke(c, q('FFFFFF'), lw, ink); [(rr(c, -.06 + .085 * i, -.205, .064, .056, .010), fill_stroke(c, q('5E8FB8'), lw * .7, ink)) for i in range(4)]
    if who: who(c)
    path(c, ('M', -.50, -.125), ('L', .36, -.125), ('C', .44, -.130, .50, -.150, .56, -.172), ('C', .52, -.080, .44, .0, .34, .035), ('L', -.44, .035), ('C', -.48, -.01, -.50, -.06, -.50, -.125), 'Z'); fill_stroke(c, q('FDFBF6'), lw, ink); line(c, [(-.49, -.062), (.475, -.070)], .014, q('E8475F')); [(c.new_path(), c.arc(-.30 + .12 * i, -.020, .015, 0, 7), fill_stroke(c, q('5E8FB8'), lw * .7, ink)) for i in range(5)]; [line(c, [(X, -.125), (X, -.175)], .006, ink) for X in (-.48, -.42, -.36)]; line(c, [(-.49, -.175), (-.33, -.175)], .007, ink); c.restore()
def liner32(c, x, y, s, t=0.0, lit=1.0, on=1.0, n=22, flip=1):
    """A very large cruise ship from the side. s: its length."""
    ink = mink(lit); q = lambda v: mt(v, lit); c.save(); c.translate(x, y); c.scale(s * flip, s); c.set_line_join(cairo.LINE_JOIN_ROUND); lw = .0055
    for i, (x0, x1) in enumerate(((-.40, .34), (-.38, .31), (-.36, .28), (-.33, .24), (-.29, .19))):
        yy = -.115 - .036 * i; rr(c, x0, yy - .038, x1 - x0, .040, .006); fill_stroke(c, q('FFFFFF' if i % 2 else 'F1F4FA'), lw, ink); m = int((x1 - x0) / .024); R = random.Random(i); [(rr(c, x0 + .012 + .024 * j, yy - .026, .014, .017, .003), fillc(c, mix(q('5E8FB8'), rgb('FFE9A8'), on * (R.random() < .35)))) for j in range(m)]
    for X in (-.16, -.04): path(c, ('M', X - .040, -.296), ('L', X - .052, -.372), ('L', X + .024, -.372), ('L', X + .040, -.296), 'Z'); fill_stroke(c, q('E8475F'), lw, ink); c.rectangle(X - .0495, -.352, .0785, .014); fillc(c, q(PAPER))
    path(c, ('M', -.50, -.118), ('L', .40, -.118), ('C', .46, -.122, .52, -.136, .565, -.150), ('C', .53, -.080, .48, .0, .40, .030), ('L', -.45, .030), ('C', -.49, -.02, -.50, -.07, -.50, -.118), 'Z'); fill_stroke(c, q('27407A'), lw, ink); line(c, [(-.485, -.092), (.50, -.098)], .008, q(PAPER)); [(c.new_path(), c.arc(-.42 + .040 * i, -.055, .0065, 0, 7), fillc(c, rgb('FFE9A8') if i % 3 else q('9CC8E8'))) for i in range(21)]; [(path(c, ('M', -.30 + .10 * i, -.106), ('L', -.23 + .10 * i, -.106), ('L', -.24 + .10 * i, -.122), ('L', -.29 + .10 * i, -.122), 'Z'), fill_stroke(c, q('FF8A3C'), lw * .8, ink)) for i in range(5)]; c.restore()
def weed32(c, x, y, s, t=0.0, lit=1.0, seed=1):
    """A wet heap of seaweed."""
    R = random.Random(seed); ink = mink(lit)
    for i in range(9): a = R.uniform(-2.7, -.4); L_ = s * R.uniform(.35, .75); Q = [(x + R.uniform(-.25, .25) * s * 0 + math.cos(a) * L_ * u + 5 * math.sin(u * 7 + i), y + math.sin(a) * L_ * u * .45 + s * .14 * u * u) for u in [j / 6 for j in range(7)]]; line(c, Q, s * .10 + 8, ink); line(c, Q, s * .10, mt(('5A7A3A', '7A8A3A', '3E6A44')[i % 3], lit)); [(oval(c, Q[j][0], Q[j][1], s * .045, s * .035), fillc(c, mt('9AAA5A', lit))) for j in (3, 5)]
def inches32(c, x0, x1, y, k, word='INCHES', size=58, col=SUN):
    """How little it was: a bracket with a word."""
    if k <= .02: return
    m, hw = (x0 + x1) / 2, (x1 - x0) / 2 * min(1, k); [line(c, P_, w, q) for w, q in ((22, INK), (11, col)) for P_ in ([(m - hw, y), (m + hw, y)], [(m - hw, y - 24), (m - hw, y + 24)], [(m + hw, y - 24), (m + hw, y + 24)])]; (text(c, word, m, y - 44, size, col, stroke=11) if k > .6 else None)
def notreal32(c, x, y, s, u, word='MADE UP', rot=-.08):
    """A small label that is stuck on what is not true."""
    k = out_back(u / .20, 2.2)
    if u <= 0 or k <= .03: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); w = tw(word, s) + s * .9; rr(c, -w / 2, -s * .72, w, s * 1.36, s * .22); fill_stroke(c, EMBER, s * .13); text(c, word, 0, s * .32, s, PAPER); c.restore()

# ---------------- the island from the water, and small things ----------------
def isle32(c, x, y, s, P, t=0.0, glow_=0.0, him=None, tentk=1.0, wash_=1.0):
    """The small wooded island at the mouth of the fjord. x, y: the water line under its middle; s: its width. him(c): somebody on the beach, in units of s."""
    ink = mink(P['lit']); c.save(); c.translate(x, y); c.scale(s, s); k = 1 / s
    if wash_ > .01: soft(c, 0, .035, .60, .040, col_(P['sea'][3]), .55 * wash_)
    for X, h, sd in ((-.30, .30, 1), (-.20, .40, 2), (.36, .30, 3), (.27, .42, 4), (.16, .36, 5), (-.09, .46, 6), (.05, .40, 7)): spruce32(c, X, -.10 + .10 * abs(X), h, P, sd, .010, .0, near=False)
    path(c, ('M', -.52, .02), ('C', -.44, -.03, -.40, -.09, -.28, -.115), ('C', -.10, -.16, .16, -.16, .30, -.110), ('C', .42, -.08, .46, -.02, .54, .02), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, -.14, 0, .02, ((0, mix(col_(P['tree'][0]), rgb('8CB25A'), .25 * P['lit'])), (.5, P['tree'][1]), (1, P['rock'][1]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.012); c.stroke()
    path(c, ('M', -.55, .03), ('C', -.40, -.040, -.20, -.045, .0, -.040), ('C', .22, -.046, .42, -.040, .57, .03), ('C', .30, .050, -.30, .050, -.55, .03), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); lgrad(c, 0, -.045, 0, .045, ((0, P['sand'][0]), (1, P['sand'][1]))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(.012); c.stroke()
    for j in (2, 1, 0): kayak32(c, .26 + .03 * j, .006 - .016 * j, .20, KC[j], -.03, P['lit'])
    if tentk > .02: tent32(c, .02, -.112, .235 * tentk, P, t, glow_)
    if him: him(c)
    c.restore(); [line(c, [(x + s * (a - .08), y + s * b), (x + s * (a + .08), y + s * b)], 5, mix(col_(P['sea'][0]), (1, 1, 1), .4), .5 * wash_ * (.6 + .4 * math.sin(t * 1.6 + i))) for i, (a, b) in enumerate(((-.42, .055), (.40, .058), (-.10, .066), (.15, .080)))]
def train32(c, x, y, s, t, a=1.0):
    """A dashed locomotive: something it only sounds like."""
    G_ = lambda P_, close=False, w=9: ghost32(c, [(x + p[0] * s, y + p[1] * s) for p in P_], t, w, PAPER, a, (24, 14), .10 if close else 0, close, 120)
    G_([(-.50, -.12), (-.50, -.62), (-.56, -.62), (-.56, -.70), (-.16, -.70), (-.16, -.62), (-.20, -.62), (-.20, -.46), (.34, -.46), (.42, -.40), (.44, -.12)], True); G_([(.20, -.46), (.17, -.66), (.12, -.74), (.36, -.74), (.31, -.66), (.28, -.46)], True); G_([(-.42, -.56), (-.28, -.56), (-.28, -.38), (-.42, -.38)], True, 7); G_([(.44, -.14), (.62, .0), (.36, .0)], True, 7)
    for X, r in ((-.36, .13), (-.06, .13), (.24, .09)): G_([(X + r * math.cos(q), -.09 + r * math.sin(q) * .95 - (.0 if r > .1 else -.02)) for q in [i * math.pi / 12 - t * 9 for i in range(25)]], False, 8); G_([(X, -.09), (X + r * math.cos(-t * 9), -.09 + r * math.sin(-t * 9))], False, 6)
    for i in range(4): v = (t * 1.3 + i / 4) % 1; oval(c, x + (.24 - .62 * v) * s, y - (.80 + .26 * v) * s, s * (.05 + .10 * v), s * (.045 + .08 * v)); c.set_dash([18, 12]); c.set_source_rgba(*PAPER, a * (1 - v)); c.set_line_width(7); c.stroke(); c.set_dash([])
def whirl32(c, x, y, r, t, P, a=1.0):
    for i in range(4): c.save(); c.translate(x, y); c.scale(1, .36); c.rotate(t * 3.2 + i * 1.57); c.new_path(); [c.line_to(r * (.18 + .82 * j / 24) * math.cos(j * .22), r * (.18 + .82 * j / 24) * math.sin(j * .22)) for j in range(25)]; c.restore(); c.set_source_rgba(*mix(col_(P['sea'][0]), (1, 1, 1), .6), .8 * a); c.set_line_width(max(4, r * .05)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def heart32(c, x, y, s, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); path(c, ('M', 0, .46), ('C', -.62, .02, -.50, -.46, -.22, -.44), ('C', -.08, -.44, .0, -.32, 0, -.22), ('C', .0, -.32, .08, -.44, .22, -.44), ('C', .50, -.46, .62, .02, 0, .46), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*RIB, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(.13); c.stroke(); c.restore()
def drift32(c, x, y, s, seed=1, rot=0.0, lit=1.0):
    """A log that the water has torn out."""
    ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .5, -s * .075, s, s * .15, s * .07); fill_stroke(c, mt('8A5E48', lit), s * .035, ink); oval(c, s * .46, 0, s * .040, s * .072); fill_stroke(c, mt('D9A878', lit), s * .025, ink); [line(c, [(-s * .3 + s * .22 * i, -s * .02), (-s * .16 + s * .22 * i, -s * .01)], s * .02, ink, .5) for i in range(3)]; line(c, [(-s * .20, -s * .07), (-s * .26, -s * .19)], s * .05, ink); c.restore()
