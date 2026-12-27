"""Rooms and special views of Long 5: inside the booth, the dashboard, under the hood, the desert from straight above (his path, the search, the letters in the sand), Linda's office at night,
the emergency center, the true story as a page of old photos, the big buttons between the nights, the number in line. Use after `import widescreen`."""
from boothkit import *
from longform import *

# ---------------- close to him, in the booth ----------------
def back5(c, t, tod='open5', lamp=0.0, px=0.0, hz=600, z=1.35, moon=None, rail=700, posts=(160, 1010, 1790), crack=True, dim=0.0, sun=None, clouds=()):
    """What is behind him when we stand in the door of the booth: glass, frame, and the desert outside."""
    desert5(c, t, tod, hz=hz, px=px, z=z, zx=960, zy=hz, moon=moon, sun=sun, clouds=clouds); wash(c, (.02, .02, .08), dim)
    with light_(tod):
        al, ad, ink = Q(STEEL), Q(STEEL_D), inkk(); wash(c, mix(Q('8FC4EA'), al, .3), .10)
        if lamp > .01: g = cairo.RadialGradient(960, -120, 60, 960, 300, 1250); [g.add_color_stop_rgba(p, *col, a * lamp) for p, col, a in ((0, (1, .95, .76), .95), (.40, (1, .82, .50), .52), (1, (1, .62, .30), .16))]; c.set_source(g); c.paint()
        for k, a in ((-200, .05), (500, .09), (1250, .05)): poly(c, [(k, H), (k + 180, H), (k + 640, 0), (k + 460, 0)]); fillc(c, (1, 1, 1), a)
        AMB[0] = max(AMB[0], .9 * lamp)
        if crack: crack5(c, 1500, 210, 150, 4, a=.6); crack5(c, 330, 880, 90, 9, a=.45, hole=False)
        for x in posts: c.rectangle(x - 26, -20, 52, H + 40); fill_stroke(c, mix(Q(STEEL_D), Q(STEEL), .35), 13, ink); line(c, [(x + 9, -20), (x + 9, H + 20)], 7, mix(Q(STEEL_D), ink, .35))
        c.rectangle(-20, rail, W + 40, 42); fill_stroke(c, mix(Q(STEEL_D), Q(STEEL), .35), 13, ink); c.rectangle(-20, rail + 330, W + 40, 90); fillc(c, Q(BELL_D))
def booth_in(c, t, tod='open5', lamp=0.0, him=None, phone=True, x=1080, y=430, r=200, z=1.0, rot=0.0, dx=0, dy=0, hand='off', eyes=0.0, px=0.0, shelf='bd', ring=0.0, ribbon=None, moon=None, front=None, ph=(450, 420, 700), cord=True, dim=0.0, sun=None, press=None, lit=None, duckface=1, hz=600, clouds=()):
    """The usual close picture: the phone on the left, he on the right with the receiver. him: a dict for talker5 (or a function). z, rot, dx, dy: the camera."""
    with Look(c, 960 + dx, 540 + dy, z, rot):
        with Look(c, 960, 540, 1.06): back5(c, t, tod, lamp, px, moon=moon, dim=dim, sun=sun, hz=hz, clouds=clouds)
        with light_(tod):
            AMB[0] = max(AMB[0], .92 * lamp); sx, sy = ph[0], ph[1] + ph[2] * .5 + 70
            if phone: phone5(c, ph[0], ph[1], ph[2], t, hand, eyes=eyes, ring=ring, ribbon=ribbon, press=press, lit=lit, detail=2)
            if shelf is not None:
                rr(c, sx - 330, sy, 640, 34, 8); fill_stroke(c, Q(STEEL), 13, inkk())
                if 'b' in shelf: book5(c, sx - 110, sy, 330, t)
                if 'd' in shelf: duck5(c, sx + 190, sy, 150, t, duckface)
                if 'p' in shelf: peach5(c, sx + 60, sy, 140)
                if 'w' in shelf: water5(c, sx + 250, sy, 260)
            k = dict(him) if isinstance(him, dict) else {}
            if isinstance(him, dict): talker5(c, x, y, r, t, k.pop('side', -1), cord=(ph[0] - ph[2] * .16, ph[1] + ph[2] * .205) if cord and phone else k.pop('cordto', None), ribbon=ribbon, **k)
            elif him: him(c)
            if front: front(c)
        if lamp < .5: wash(c, OC_tint(tod), .16 * (1 - lamp))
def OC_tint(tod): return rgb(OC[tod]['tint'])

# ---------------- car ----------------
def road5(c, t, x, tod, k, y=760, h=130):
    """The road from the side while he drives: k = 0 asphalt, 1 dirt, 2 sand. x: how far he has come."""
    P = OC[tod]; cols = (rgb('5A5F78'), rgb('B98A5C'), rgb(P['g'][1])); i = min(1, int(k)); q = mix(cols[i], cols[i + 1], k - i); c.rectangle(-20, y, W + 40, h); fillc(c, q)
    a = clamp(1 - k * 1.6)
    if a > .01: [(c.rectangle(((j * 260 - x * 1.0) % (W + 520)) - 260, y + h * .46, 130, 12), fillc(c, 'FFF3C8', a)) for j in range(9)]; line(c, [(-20, y + 6), (W + 20, y + 6)], 5, rgb('FFFFFF'), .7 * a)
    b = clamp(1 - abs(k - 1)) + .3 * clamp(k - 1); R = random.Random(3)
    for j in range(26): xx = ((R.uniform(0, 2600) - x) % 2600) - 200; yy = y + R.uniform(.12, .9) * h; oval(c, xx, yy, R.uniform(8, 26), R.uniform(4, 9)); fillc(c, mix(q, INK, .35), .5 * b)
def dust5(c, x, y, s, t, a=.7, col='E8C89A', n=9): R = random.Random(2); [(c.new_path(), c.arc(x - s * 2.4 * ((t * .9 + j / n) % 1) + R.uniform(-.1, .1) * s, y - s * .55 * ((t * .9 + j / n) % 1) * R.uniform(.4, 1.2), s * (.10 + .36 * ((t * .9 + j / n) % 1)), 0, 2 * math.pi), fillc(c, col, a * (1 - ((t * .9 + j / n) % 1)))) for j in range(n)]
def gauge5(c, x, y, r, v, lit=0.0, fuel=True):
    """The fuel gauge (v: 0 empty, 1 full) or the speedometer."""
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, rgb('20243F'), r * .10); [line(c, [(x + math.cos(a) * r * .66, y + math.sin(a) * r * .66), (x + math.cos(a) * r * .82, y + math.sin(a) * r * .82)], r * .05, rgb('FF5A4A') if i < 1 else PAPER) for i, a in enumerate([math.pi * (1.12 + .19 * i) for i in range(5)])]; (text(c, 'E', x - r * .52, y + r * .36, r * .34, rgb('FF5A4A')), text(c, 'F', x + r * .52, y + r * .36, r * .34, PAPER)) if fuel else text(c, 'MPH', x, y + r * .62, r * .30, PAPER); a = math.pi * (1.12 + .76 * v); line(c, [(x, y), (x + math.cos(a) * r * .74, y + math.sin(a) * r * .74)], r * .07, rgb('FF7A4A')); c.new_path(); c.arc(x, y, r * .12, 0, 2 * math.pi); fillc(c, 'FF7A4A'); (c.new_path(), c.arc(x, y + r * .56, r * .15, 0, 2 * math.pi), fillc(c, mix(rgb('4A3A3A'), rgb('FFB02E'), lit)), (glow(c, x, y + r * .56, r * .5, rgb('FFB02E'), .8 * lit) if lit > .01 else None)) if fuel else None
def dash5(c, t, tod='three5', k=0.0, screen=None, gas=.10, warn=0.0, shake_=0.0, off=0.0, z=1.0, x=960, y=540):
    """The view from the driver's seat: road, wheel, gauges, and the phone that knows a shortcut. k: 0 asphalt, 1 dirt, 2 sand."""
    P = OC[tod]; jx, jy = 5 * shake_ * noise(t * 3), 6 * shake_ * noise(t * 3.7, 2)
    with Look(c, x, y, z):
        c.save(); c.translate(jx, jy); hz = 330; desert5(c, t, tod, hz=hz, plants=.7, z=1.05, zx=960, zy=hz); cols = (rgb('5A5F78'), rgb('B98A5C'), rgb(P['g'][1])); i = min(1, int(k)); q = mix(cols[i], cols[i + 1], k - i); poly(c, [(930, hz + 4), (990, hz + 4), (1750, 860), (170, 860)]); fillc(c, q)
        for j in range(8): v = ((t * .9 + j / 8) % 1) ** 2.2; yy = hz + 6 + 520 * v; w = 5 + 26 * v; poly(c, [(960 - w * .5, yy), (960 + w * .5, yy), (960 + w * .8, yy + 10 + 70 * v), (960 - w * .8, yy + 10 + 70 * v)]); fillc(c, 'FFF3C8', clamp(1 - k * 1.5))
        R = random.Random(4); [(oval(c, 960 + (R.uniform(-1, 1)) * (30 + 780 * v), hz + 8 + 520 * v, 4 + 22 * v, 2 + 9 * v), fillc(c, mix(q, INK, .4), .55 * clamp(k))) for v in [((t * .8 + j / 14) % 1) ** 2 for j in range(14)]]
        c.restore(); ink = INK; c.new_path(); c.move_to(-40, 640); c.curve_to(300, 560, 1500, 560, 1960, 640); c.line_to(1960, 1120); c.line_to(-40, 1120); c.close_path(); fill_stroke(c, rgb('6A4A3E'), 15); c.new_path(); c.move_to(-40, 690); c.curve_to(300, 612, 1500, 612, 1960, 690); c.set_source_rgba(1, 1, 1, .16); c.set_line_width(9); c.stroke()
        rr(c, 170, 596, 660, 270, 100); fill_stroke(c, rgb('3A2A34'), 13); gauge5(c, 318, 716, 96, .62 + .02 * math.sin(t * 9), fuel=False); gauge5(c, 682, 716, 96, gas, warn)
        c.save(); c.translate(500, 1170); c.rotate(.05 * math.sin(t * 1.7) + .03 * shake_ * noise(t * 3)); [(c.new_path(), c.arc(0, 0, 330, 0, 2 * math.pi), c.set_source_rgb(*q_), c.set_line_width(w), c.stroke()) for q_, w in ((ink, 74), (rgb('2B2F55'), 48))]; line(c, [(-320, 0), (320, 0)], 78, ink); line(c, [(-320, 0), (320, 0)], 52, rgb('2B2F55')); c.new_path(); c.arc(0, 0, 80, 0, 2 * math.pi); fill_stroke(c, rgb('3A4070'), 13)
        for a in (-2.35, -.80): c.save(); c.rotate(a); c.translate(330, 0); c.rotate(-a); c.new_path(); c.arc(0, 0, 62, 0, 2 * math.pi); fill_stroke(c, EMBER, 15); c.restore()
        c.restore()
        if screen: line(c, [(1290, 760), (1290, 640)], 34, ink); line(c, [(1290, 760), (1290, 640)], 16, rgb('8E98B8')); phone(c, 1290, 450, .50, -.03, screen, 1 - off)
def map_screen(c, t, saves=1.0, line_=1.0, lost=0.0):
    """The map on his phone: the long blue way, the short dotted one, and SAVES 11 MIN."""
    c.rectangle(-276, -526, 552, 1052); fillc(c, 'E9EFDC'); [line(c, P, 16, rgb('FFFFFF')) for P in ([(-276, -300), (276, -380)], [(-276, 120), (276, 40)], [(-120, -526), (-60, 526)])]; line(c, bezl([(-150, 420), (-90, 120), (-250, -60), (-200, -290), (60, -330), (120, -400)]), 24, rgb('8FB4EA')); P = bezl([(-150, 420), (40, 230), (100, -40), (60, -200), (120, -400)]); n = max(2, int(len(P) * line_)); c.save(); c.set_dash([4, 40]); line(c, P[:n], 24, rgb('2F6BFF')); c.restore(); c.set_dash([]); c.new_path(); c.arc(-150, 420, 28, 0, 2 * math.pi); fill_stroke(c, rgb('2F6BFF'), 10, (1, 1, 1)); c.new_path(); c.arc(120, -420, 34, 0, 2 * math.pi); fill_stroke(c, EMBER, 10)
    if saves > .02:
        with Cam(c, saves, 0, 60): rr(c, -240, -40, 480, 190, 40); fill_stroke(c, rgb('2FB36A'), 14); text(c, 'SHORTCUT', 0, 32, 66, PAPER); text(c, 'SAVES 11 MIN', 0, 116, 72, rgb('FFF3B8'))
    if lost > .02:
        with Cam(c, lost, 0, 60): rr(c, -240, -90, 480, 250, 40); fill_stroke(c, rgb('E8354A'), 14); text(c, 'NO', 0, 20, 96, PAPER); text(c, 'SIGNAL', 0, 120, 100, PAPER)
def engine5(c, t, look=(0, .8), mood='calm', blink=0.0, tod='late5', nod=0.0):
    """Under the hood, seen from the front. He bends over it and has no idea."""
    desert5(c, t, tod, hz=420, z=1.1, zx=960, zy=420, plants=.6); ink = INK; rr(c, 330, -260, 1260, 640, 60); fill_stroke(c, rgb('D9A51E'), 18); rr(c, 400, -200, 1120, 520, 40); fill_stroke(c, rgb('B98812'), 11); line(c, [(500, -200), (500, 320)], 8, INK, .35); line(c, [(1420, -200), (1420, 320)], 8, INK, .35)
    bust(c, 960, 330 + 14 * nod, 170, t, hands=((-2.2, 1.95), (2.2, 1.95)), mood=mood, look=look, blink=blink)
    rr(c, 120, 640, 1680, 620, 70); fill_stroke(c, rgb(CARY), 20); rr(c, 220, 690, 1480, 420, 40); fill_stroke(c, rgb('23263F'), 16); R = random.Random(2)
    rr(c, 700, 760, 520, 330, 36); fill_stroke(c, rgb('7E88A8'), 14); [(rr(c, 740 + 118 * i, 730, 84, 120, 18), fill_stroke(c, rgb('C95A3E'), 12), line(c, [(782 + 118 * i, 730), (782 + 118 * i, 668), (900 + 60 * (i - 1.5), 640)], 14, INK)) for i in range(4)]; text(c, 'ENGINE', 960, 912, 70, rgb('3A4468')); rr(c, 280, 800, 300, 230, 24); fill_stroke(c, rgb('3A6FB0'), 14); text(c, '+  -', 430, 900, 90, PAPER); c.new_path(); c.arc(1450, 890, 120, 0, 2 * math.pi); fill_stroke(c, rgb('9AA6C4'), 14); [line(c, [(1450, 890), (1450 + 100 * math.cos(a + .2 * math.sin(t)), 890 + 100 * math.sin(a + .2 * math.sin(t)))], 16, INK) for a in (0, 1.57, 3.14, 4.71)]; line(c, bezl([(580, 860), (650, 780), (700, 860)]), 26, INK); line(c, bezl([(1220, 900), (1290, 980), (1340, 920)]), 30, INK)
    for k in (-1, 1): sx = 960 + k * 374; c.new_path(); c.arc(sx, 648, 50, 0, 2 * math.pi); fill_stroke(c, EMBER, 14)

# ---------------- from straight above ----------------
def sandtop5(c, t, tod='plane5', x=0.0, y=0.0, z=1.0, seed=4, dark=0.0, plants=1.0):
    """The desert from a plane: a tile of sand, ripples, bushes with their shadows. x, y: what lies in the middle of the picture; z: how close."""
    P = OC[tod]; S = 1800
    def tile(d):
        d.set_source_rgb(*mix(rgb(P['g'][0]), rgb(P['g'][1]), .55)); d.paint(); R = random.Random(seed)
        for i in range(70): a, b, r1, r2 = R.uniform(0, S), R.uniform(0, S), R.uniform(90, 330), R.uniform(30, 90); [soft(d, a + ox, b + oy, r1, r2, rgb(P['g'][2] if i % 2 else P['rip']), .22, .2) for ox in (-S, 0, S) for oy in (-S, 0, S)]
        for i in range(120): a, b, L_ = R.uniform(0, S), R.uniform(0, S), R.uniform(60, 220); [line(d, [(a + ox, b + oy), (a + ox + L_ * .5, b + oy - 12), (a + ox + L_, b + oy)], 3, rgb(P['rip']), .35) for ox in (-S, 0) for oy in (0,)]
        for i in range(int(90 * plants)):
            a, b, r = R.uniform(30, S - 30), R.uniform(30, S - 30), R.uniform(8, 24); oval(d, a + r * .8, b + r * .6, r * 1.4, r * .7, .4); fillc(d, mix(rgb(P['g'][2]), rgb(P['tint']), .4), .5)
            for j in range(9): q = j * .7 + R.random(); line(d, [(a, b), (a + math.cos(q) * r, b + math.sin(q) * r)], 4.5, rgb(P['bush']) if j % 3 else mix(rgb(P['bush']), rgb(P['rip']), .4))
    s = once(('top5', tod, seed, plants), S, S, tile, False); p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-x, -y); c.set_source(p); c.paint(); c.restore(); wash(c, (.01, .02, .06), dark)
class Top:
    """with Top(c, x, y, z): the same camera as sandtop5, for the things on the sand."""
    def __init__(s, c, x=0, y=0, z=1.0): s.c, s.x, s.y, s.z = c, x, y, z
    def __enter__(s): c = s.c; c.save(); c.translate(W / 2, H / 2); c.scale(s.z, s.z); c.translate(-s.x, -s.y); return c
    def __exit__(s, *a): s.c.restore()
def himtop5(c, x, y, s, rot=0.0, walk=0.0, t=0.0, glow_=0.0, arms=None):
    """Him from straight above, looking towards rot: cap with its brim, shoulders, yellow pack with the ribbon. s: the width of his shoulders."""
    ink = inkk(); (glow(c, x, y, s * 2.6, rgb('BFD0FF'), glow_) if glow_ > .01 else None); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); oval(c, -.05, .10, .62, .52); fillc(c, (.05, .03, .1), .28); q = math.sin(walk * 6)
    for k in (-1, 1): line(c, [(.05, k * .20), (.05 + .34 * q * k, k * .22)], .22, ink); oval(c, .10 + .36 * q * k, k * .22, .16, .11); fill_stroke(c, Q('FF6438'), .05, ink)
    for k in (-1, 1): h = arms[0 if k < 0 else 1] if arms else (.10 - .28 * q * k, k * .54); line(c, [(0, k * .36), h], .22, ink); line(c, [(0, k * .36), h], .13, Q('2BB5A8')); c.new_path(); c.arc(*h, .11, 0, 2 * math.pi); fill_stroke(c, Q('FF6438'), .045, ink)
    oval(c, 0, 0, .24, .44); fill_stroke(c, Q('2BB5A8'), .055, ink); rr(c, -.42, -.24, .28, .48, .10); fill_stroke(c, Q('FFC23D'), .05, ink); c.save(); c.translate(-.44, .02); c.rotate(1.57); bow5(c, 0, 0, .26, t, .3); c.restore(); c.new_path(); c.arc(.06, 0, .31, 0, 2 * math.pi); fill_stroke(c, Q('FF6438'), .055, ink); c.new_path(); c.move_to(.22, -.24); c.curve_to(.52, -.24, .62, -.10, .62, 0); c.curve_to(.62, .10, .52, .24, .22, .24); c.curve_to(.30, .10, .30, -.10, .22, -.24); c.close_path(); fill_stroke(c, mix(Q('FF6438'), ink, .16), .05, ink); [line(c, [(.06, 0), (.06 + .29 * math.cos(a), .29 * math.sin(a))], .02, ink, .35) for a in (.9, 2.1, 3.14, 4.2, 5.4)]; c.new_path(); c.arc(.06, 0, .045, 0, 2 * math.pi); fillc(c, mix(Q('FF6438'), ink, .4)); c.restore()
def track5(c, P, k=1.0, w=9, col=PAPER, dash=(20, 18), a=.95, ink=True):
    """A dotted way. P: points; k: how far."""
    n = max(2, int(len(P) * clamp(k))); c.save(); c.set_dash(dash)
    if ink: line(c, P[:n], w * 2.0, INK, .55 * a)
    line(c, P[:n], w, col, a); c.restore(); c.set_dash([]); return P[n - 1], P[max(0, n - 3)]
def circles5(n=420, seed=3, r0=300, turns=4.2):
    """The way of somebody who thinks he walks straight on: from the booth at (0, 0), in circles that never close."""
    out = []; x = y = 0.0; a = -.5; step = 2 * math.pi * r0 * turns / n
    for i in range(n): v = i / n; k = .0 if v < .10 else 1 / (r0 * (1.0 + .38 * math.sin(v * 13 + seed))) ; a += step * k; x += math.cos(a) * step; y += math.sin(a) * step; out.append((x, y))
    return out
def helpsand5(c, x, y, s, k=1.0, col=None):
    """HELP, drawn into the sand with a heel. s: the height of the letters."""
    L_ = {'H': [[(0, 0), (0, 1)], [(.6, 0), (.6, 1)], [(0, .5), (.6, .5)]], 'E': [[(.6, 0), (0, 0), (0, 1), (.6, 1)], [(0, .5), (.5, .5)]], 'L': [[(0, 0), (0, 1), (.6, 1)]], 'P': [[(0, 1), (0, 0), (.42, 0), (.6, .14), (.6, .38), (.42, .52), (0, .52)]]}; S_ = []
    for i, ch in enumerate('HELP'):
        for P in L_[ch]: S_.append([(x + (i * .92 - 1.68 + a) * s, y + (b - .5) * s) for a, b in P])
    n = len(S_); done = k * n; dk = mix(Q('8A5A3A'), inkk(), .15)
    for i, P in enumerate(S_):
        q = clamp(done - i)
        if q <= 0: continue
        T_ = sum(math.dist(p, w) for p, w in zip(P, P[1:])) * q; out = [P[0]]
        for p, w in zip(P, P[1:]):
            d = math.dist(p, w)
            if T_ >= d: out.append(w); T_ -= d
            else: out.append((lerp(p[0], w[0], T_ / d), lerp(p[1], w[1], T_ / d))); break
        o = [(a - s * .025, b - s * .025) for a, b in out]; line(c, o, s * .17, Q('FFF0CC'), .8); line(c, out, s * .125, dk, .9); line(c, [(a + s * .014, b + s * .016) for a, b in out], s * .07, mix(dk, inkk(), .25), .7)

# ---------------- between the nights: one big button ----------------
CARD5 = {1: ('16193F', '2C2F78', 'FFC93A'), 2: ('B8481E', 'F08A3C', 'FFE7B0'), 3: ('2B0F4A', '6A2C8E', '6CF2D8'), 4: ('06223E', '15607E', 'FF9A5A')}
def card5(c, t, u, n, T=.9, eyes=None):
    """The robot says: for night two, press two. A finger does. n: which night; T: when the finger lands. The 1 is missing, and somebody looks out."""
    a, b, hi = (rgb(q) for q in CARD5[n]); g = cairo.RadialGradient(960, 520, 60, 960, 540, 1150); g.add_color_stop_rgb(0, *b); g.add_color_stop_rgb(1, *a); c.set_source(g); c.paint(); [(c.new_path(), c.arc(960, 540, 260 + 170 * i + 90 * ((u * .8) % 1), 0, 2 * math.pi), c.set_source_rgba(*hi, .09 * (1 - i / 6)), c.set_line_width(16), c.stroke()) for i in range(6)]
    k = out_back(u / .30, 1.5); down = ease((u - T) / .06) * (1 - ease((u - T - .22) / .14)); lit = ease((u - T) / .05) * (1 - .5 * ease((u - T - .3) / .4)); s = 430
    with light_('day5'), Cam(c, max(.02, k), 960, 500):
        rr(c, 960 - 330, 500 - 300, 660, 600, 60); gr = cairo.LinearGradient(630, 200, 1290, 800); q = rgb('9AA7C6'); [gr.add_color_stop_rgb(p, *mix(q, (1, 1, 1) if v > 0 else INK, abs(v))) for p, v in ((0, .35), (.5, 0), (1, -.28))]; c.set_source(gr); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); [(c.new_path(), c.arc(960 + i * 285, 500 + j * 255, 20, 0, 2 * math.pi), fill_stroke(c, rgb('D7DEEE'), 7), line(c, [(960 + i * 285 - 11, 500 + j * 255 - 6), (960 + i * 285 + 11, 500 + j * 255 + 6)], 6, INK)) for i in (-1, 1) for j in (-1, 1)]
        if n == 1: hole5(c, 960, 500, s, t, 1.0 if eyes is None else eyes, (.6 * math.sin(u * 5), .5), 3, 1 if .30 < (u % 1.3) < .38 else 0)
        else: key5(c, 960, 500, s, str(n), down, lit, hi)
        if lit > .02 and n > 1: glow(c, 960, 500, 620, hi, .55 * lit)
    text(c, 'NIGHT', 960, 158, 120, PAPER, stroke=16, track=10) if k > .5 else None
    fx = ease((u - T + .38) / .36); back = ease((u - T - .30) / .30) if n > 1 else ease((u - T - .10) / .16) * .32; fy = lerp(1500, 610, fx) + 520 * back; fingr5(c, 1010, fy, 250, -.16)
def fingr5(c, x, y, s, rot=0.0, col=EMBER):
    """His hand in the orange mitten, one finger up. x, y: the finger tip."""
    c.save(); c.translate(x, y); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND); rr(c, -s * .42, s * 1.42, s * .98, s * 2.6, s * .20); fill_stroke(c, TEAL, s * .075); rr(c, -s * .52, s * 1.16, s * 1.18, s * .40, s * .16); fill_stroke(c, PAPER, s * .075); c.new_path(); c.move_to(-s * .17, s * .15); c.curve_to(-s * .17, -s * .06, s * .17, -s * .06, s * .17, s * .15); c.line_to(s * .19, s * .50); c.curve_to(s * .52, s * .46, s * .66, s * .66, s * .60, s * .92); c.curve_to(s * .58, s * 1.20, s * .40, s * 1.30, s * .08, s * 1.30); c.curve_to(-s * .30, s * 1.30, -s * .46, s * 1.14, -s * .44, s * .88); c.curve_to(-s * .62, s * .74, -s * .58, s * .50, -s * .38, s * .56); c.line_to(-s * .18, s * .66); c.close_path(); fill_stroke(c, col, s * .075); [line(c, [(s * (.24 + .16 * i), s * .60), (s * (.24 + .16 * i), s * .80)], s * .035, mix(col, INK, .55)) for i in (0, 1)]; c.new_path(); c.arc(-s * .05, s * .12, s * .045, 0, 2 * math.pi); fillc(c, (1, 1, 1), .4); c.restore()

# ---------------- rooms ----------------
def monitor5(c, x, y, w, screen, lit=1.0):
    h = w * .60; rr(c, x - w * .10, y + h * .48, w * .20, h * .22, 8); fill_stroke(c, rgb('4A5270'), 11); rr(c, x - w * .24, y + h * .66, w * .48, h * .07, 10); fill_stroke(c, rgb('5A6484'), 11); rr(c, x - w / 2, y - h / 2, w, h, 20); fill_stroke(c, rgb('2B3150'), 14); c.save(); rr(c, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 8); c.clip(); c.translate(x - w / 2 + 16, y - h / 2 + 16); c.scale((w - 32) / 1000, (w - 32) / 1000); screen(c); c.restore(); (glow(c, x, y, w * 1.1, rgb('7FC8E8'), .20 * lit) if lit > .01 else None)
def list5(c, t, hi=0.0, heart=0.0, scroll=0.0):
    """The list of numbers Linda has to call. One of them has a small heart."""
    c.rectangle(0, 0, 1000, 640); fillc(c, '0F2238'); c.rectangle(0, 0, 1000, 86); fillc(c, '1D4A6E'); text(c, 'CALL LIST', 36, 62, 52, rgb('BFE6F6'), align='l'); R = random.Random(6); S_ = ('HUNG UP', 'HUNG UP', 'YELLED', 'HUNG UP', 'HUNG UP', 'DUCK NOISES', 'HUNG UP')
    for i in range(9):
        y = 150 + 74 * i - scroll; sp = i == 4
        if y < 90 or y > 700: continue
        if sp and hi > .01: rr(c, 20, y - 54, 960, 70, 14); c.set_source_rgba(*SUN, .30 * hi); c.fill()
        text(c, '555 0142' if sp else f'555 01{R.randint(10, 99)}', 60, y, 50, PAPER if sp else rgb('8FB4CC'), align='l'); text(c, 'NO ANSWER, 9 YEARS' if sp else S_[i % 7], 940, y, 44, SUN if sp else rgb('E07A72'), align='r')
        if sp and heart > .02: heart5(c, 390, y - 18, 30 * heart)
def heart5(c, x, y, s, col='F0506E', ink=True): c.new_path(); c.move_to(x, y + s * .9); c.curve_to(x - s * 1.5, y - s * .1, x - s * .75, y - s * 1.1, x, y - s * .30); c.curve_to(x + s * .75, y - s * 1.1, x + s * 1.5, y - s * .1, x, y + s * .9); c.close_path(); (fill_stroke(c, rgb(col), s * .22) if ink else fillc(c, col))
def office5(c, t, him=None, z=1.0, x=960, y=540, dawn=0.0, screen=None, front=None, lamp=1.0, desk=True, plant=True):
    """Where Linda works: a big dark room with empty desks, blinds, one lamp that is still on. dawn: 0 night, 1 the sun comes through the blinds."""
    with Look(c, x, y, z, box=(-300, -200, 2220, 1280)):
        grad(c, 0, -200, 0, 900, ((0, mix(rgb('0B1530'), rgb('4A3A66'), dawn)), (1, mix(rgb('1A2A4E'), rgb('A86A72'), dawn)))); c.rectangle(-320, -220, 2560, 1520); c.fill()
        for i in range(3):      # windows with blinds
            wx = 40 + i * 660; c.rectangle(wx, 60, 520, 400); g = cairo.LinearGradient(0, 60, 0, 460); a_, b_ = mix(rgb('0A1440'), rgb('F08A72'), dawn), mix(rgb('22386E'), rgb('FFDC9A'), dawn); g.add_color_stop_rgb(0, *a_); g.add_color_stop_rgb(1, *b_); c.set_source(g); c.fill(); [(c.arc(wx + 60 + 97 * j, 120 + 60 * ((j * 7) % 4), 3, 0, 2 * math.pi), fillc(c, (1, 1, 1), .7 * (1 - dawn))) for j in range(5)]; [(c.rectangle(wx, 60 + 27 * j, 520, 13), fillc(c, mix(rgb('1C2A50'), rgb('8A5A6E'), dawn))) for j in range(15)]; c.rectangle(wx, 60, 520, 400); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke()
        if dawn > .02: [(poly(c, [(40 + i * 660, 460), (560 + i * 660, 460), (260 + i * 660, 1300), (-360 + i * 660, 1300)]), fillc(c, 'FFD08A', .10 * dawn)) for i in range(3)]
        for row, (dy, k) in enumerate(((560, .55), (640, .8))):       # empty desks
            for i in range(5 - row):
                dx = 20 + i * (430 + 90 * row) + 160 * row; q = mix(rgb('223056'), rgb('6A4A66'), dawn * .8); c.rectangle(dx, dy, 300 * (1 + k * .3), 26); fill_stroke(c, mix(q, (1, 1, 1), .10), 9); rr(c, dx + 90, dy - 96 * (1 + k * .2), 150 * (1 + k * .2), 90 * (1 + k * .2), 8); fill_stroke(c, mix(q, INK, .35), 9); c.rectangle(dx + 12, dy + 26, 20, 200); fillc(c, mix(q, INK, .4)); c.rectangle(dx + 300 * (1 + k * .3) - 32, dy + 26, 20, 200); fillc(c, mix(q, INK, .4))
        wash_ = rgb('0A1024'); c.rectangle(-320, 700, 2560, 600); fillc(c, wash_, .35 * (1 - dawn))
        if lamp > .01: glow(c, 1500, 700, 900, rgb('FFC46A'), .42 * lamp)
        if him: him(c)
        if desk:
            c.rectangle(-320, 900, 2560, 420); fill_stroke(c, mix(rgb('5A4460'), rgb('8A5E62'), dawn), 16); c.rectangle(-320, 900, 2560, 20); fillc(c, (1, 1, 1), .12)
            if screen: monitor5(c, 470, 660, 560, screen)
            if plant: rr(c, 1660, 800, 110, 108, 14); fill_stroke(c, rgb('C9603E'), 12); [(c.new_path(), c.move_to(1715, 804), c.curve_to(1715 + 60 * math.cos(a), 700, 1715 + 130 * math.cos(a), 640 + 30 * math.sin(a * 3), 1715 + 150 * math.cos(a), 640 + 90 * abs(math.cos(a))), c.set_source_rgb(*INK), c.set_line_width(24), c.stroke_preserve(), c.set_source_rgb(*rgb('4E9A6A')), c.set_line_width(11), c.stroke()) for a in (.35, .9, 1.57, 2.2, 2.8)]
            c.save(); c.translate(1420, 905); rr(c, -52, -110, 104, 112, 14); fill_stroke(c, PAPER, 12); c.new_path(); c.arc(62, -58, 32, -1.4, 1.4); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(8); c.stroke(); text(c, 'LINDA', 0, -44, 27, rgb('7A5AA8')); c.restore()
        if front: front(c)
def center5(c, t, him=None, z=1.0, x=960, y=540, front=None):
    """The emergency center: a warm blue room, big maps, screens."""
    with Look(c, x, y, z, box=(-200, -120, 2120, 1200)):
        grad(c, 0, 0, 0, 900, ((0, '123A5E'), (1, '2A6A8E'))); c.rectangle(-220, -140, 2360, 1360); c.fill(); rr(c, 170, 50, 760, 420, 16); fill_stroke(c, rgb('0E2A44'), 14); rr(c, 990, 50, 760, 420, 16); fill_stroke(c, rgb('0E2A44'), 14); R = random.Random(5)
        for i in range(7): line(c, [(190, 100 + 58 * i), (910, 80 + 60 * i + R.uniform(-20, 20))], 4, rgb('3E8AB0'), .7); line(c, [(230 + 105 * i, 66), (210 + 112 * i, 456)], 4, rgb('3E8AB0'), .7)
        for i in range(6): a, b = R.uniform(230, 880), R.uniform(100, 420); k = .5 + .5 * math.sin(t * 3 + i * 1.3); c.new_path(); c.arc(a, b, 9 + 10 * k, 0, 2 * math.pi); fillc(c, 'FFC93A', .35); c.new_path(); c.arc(a, b, 8, 0, 2 * math.pi); fillc(c, 'FFC93A')
        [(rr(c, 1020, 84 + 74 * i, 700, 52, 10), fillc(c, '1D4A6E'), c.new_path(), c.arc(1052, 110 + 74 * i, 12, 0, 2 * math.pi), fillc(c, ('5CE08A', 'FFC93A', '5CE08A', '5CE08A', 'FFC93A')[i]), rr(c, 1086, 100 + 74 * i, (420, 520, 360, 480, 400)[i], 20, 8), fillc(c, '7FB8D8', .8)) for i in range(5)]; glow(c, 960, 760, 900, rgb('FFD98A'), .22)
        if him: him(c)
        c.rectangle(-220, 890, 2360, 420); fill_stroke(c, rgb('3A5A86'), 16); c.rectangle(-220, 890, 2360, 20); fillc(c, (1, 1, 1), .16)
        if front: front(c)
def photo5(c, x, y, w, h, draw, rot=0.0, cap=None, k=1.0, tint=.30):
    """An old photo with a white border. draw(c): in a box of w x h around 0, 0."""
    if k <= .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); b = w * .045; c.rectangle(-w / 2 - b + 10, -h / 2 - b + 14, w + 2 * b, h + b * (3.4 if cap else 2)); fillc(c, (0, 0, 0), .28); c.rectangle(-w / 2 - b, -h / 2 - b, w + 2 * b, h + b * (3.4 if cap else 2)); fill_stroke(c, rgb('FBF4E2'), 7); c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip(); draw(c); c.set_source_rgba(.95, .72, .42, tint); c.paint(); c.restore(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*rgb('6A4A3A')); c.set_line_width(4); c.stroke(); (text(c, cap, 0, h / 2 + b * 1.75, b * 1.55, rgb('4A3A3A'), 'Schoolbell', stroke=1.2, stroke_col=rgb('4A3A3A')) if cap else None); c.restore()
def paperbg5(c, col='C9A878', seed=1):
    def draw(d):
        d.set_source_rgb(*rgb(col)); d.paint(); R = random.Random(seed)
        for i in range(500): a, b = R.uniform(0, W), R.uniform(0, H); line(d, [(a, b), (a + R.uniform(-26, 26), b + R.uniform(-14, 14))], R.uniform(1, 2.4), rgb('A8845A') if i % 2 else rgb('E2C89C'), .35)
    blit(c, once(('paper5', col, seed), W, H, draw, False))
def chip5(c, x1, val, t, kind='temp', a=1.0, bump=0.0):
    """Right corner: how hot it is, or the number in line. Returns its left edge."""
    if a <= .01: return x1
    c.push_group()
    if kind == 'temp':
        v = int(round(val)); s = f'{v}'; hot = clamp((v - 40) / 60); col = mix(rgb('7FC8FF'), rgb('FF7A3C'), hot); w1 = tw(s, 40); w = 74 + w1 + 40; x0 = x1 - w; rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill(); cx, cy = x0 + 40, 80; rr(c, cx - 8, 44, 16, 36, 8); c.set_source_rgb(*PAPER); c.set_line_width(4); c.stroke_preserve(); fillc(c, INK); c.new_path(); c.arc(cx, cy + 4, 11, 0, 2 * math.pi); fillc(c, col); h = lerp(6, 30, hot); rr(c, cx - 4.5, cy + 2 - h, 9, h, 4); fillc(c, col); text(c, s, x0 + 66, 82, 40, PAPER, align='l'); c.new_path(); c.arc(x0 + 72 + w1 + 6, 58, 5, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(4); c.stroke()
    else:
        s = f'{int(val)}'; lab = 'IN LINE'; w0, w1 = tw(lab, 34), tw(s, 44); w = 34 + w0 + 18 + w1 + 34; x0 = x1 - w; rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*INK, .82); c.fill()
        if bump > .01: rr(c, x0, 34, w, 68, 34); c.set_source_rgba(*SUN, .55 * bump); c.fill()
        text(c, lab, x0 + 34, 80, 34, PAPER, align='l'); text(c, s, x0 + 34 + w0 + 18, 84, 44, SUN, align='l')
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a); return x0
def ringword5(c, x, y, size, u, dur=1.1, n=5, col=PAPER, cut=None, rot=-.05, amp=1.0, a=1.0):
    """RIIING, as big as it sounds. cut: only so many letters, then it breaks off."""
    w = 'R' + 'I' * n + 'NG'; fade = 1 - ease(ramp(u, dur - .22, dur)); xs = [tw(ch, size) * .95 for ch in w]; tot = sum(xs); m = len(w) if cut is None else cut; xx = x - tot / 2
    if u < 0 or fade <= .01: return
    c.push_group()
    for i, ch in enumerate(w[:m]):
        k = out_back((u - i * .035) / .12, 2.2)
        if k > .02: c.save(); c.translate(xx + xs[i] / 2, y + amp * size * .07 * math.sin(u * 90 + i * 1.9)); c.rotate(rot + .03 * math.sin(u * 77 + i)); c.scale(k, k); text(c, ch, 0, size * .35, size, col, stroke=size * .12); c.restore()
        xx += xs[i]
    if cut is not None and u > .28: line(c, [(xx + 8, y - size * .62), (xx - 10, y - size * .1), (xx + 14, y + size * .1), (xx - 6, y + size * .62)], size * .10, rgb('FF5A4A'))
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(clamp(a * fade))
def rings5(c, x, y, t, times, v=700, life=1.0, col=PAPER, w=8, r0=30, a=.8, n=3, flat=1.0):
    """Rings around a phone that rings. times: when each ring starts (or (start, end))."""
    for q in times:
        t0, t1 = q if isinstance(q, tuple) else (q, q + 1.05)
        for j in range(int((t1 - t0) / .16)):
            u = t - t0 - j * .16
            if 0 <= u < life: c.save(); c.translate(x, y); c.scale(1, flat); c.new_path(); c.arc(0, 0, r0 + v * u, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*col, a * (1 - u / life) ** 1.6 * .7); c.set_line_width(w * (1 - .5 * u / life)); c.stroke()
