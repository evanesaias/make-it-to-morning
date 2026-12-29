"""Evan's "Good thinking, genius" stories (GG132 to GG140): his own text on the screen (TEXT in the script: a yellow sticker at the top), the open car, and props that come back (cup, can, wing, pizza, milk). Captions are not starred."""
import gg_base as GB
from gg_money import *
STICK = []
def begin(name, SC, gap=None, hot=()):
    """Like gg_money.start, plus the stickers from SC.TEXT."""
    hot = set(hot) | {q for s, _ in SC.TEXT.values() for q in s.split() if q not in ('THE', 'HIM', 'A', 'TO', 'FROM', 'AT')}; L, TOT, w = start(name, SC, SC.HOLD, gap or {}, hot | {q + p for q in hot for p in '.,!'}); keys = list(SC.TEXT)
    ts = [max(L[k].t0, w(k, SC.TEXT[k][1]) - .6) for k in keys]
    for i, k in enumerate(keys): STICK.append((ts[i], min(max(ts[i] + 1.35, L[k].t1 + L[k].hold - .02), (ts[i + 1] if i + 1 < len(ts) else L['z'].t0) - .10), SC.TEXT[k][0]))
    STICK.append((L['z'].t0 - .03, 1e9, 'GOOD THINKING, GENIUS')); return L, TOT, w
_cap = GB.captions
def sticker(a, t):
    a = _cap(a, t); c = next((q for q in STICK if q[0] <= t < q[1]), None)
    if not c: return a
    h, y0 = 330, 150; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, h); x = cairo.Context(s); x.select_font_face(FONT); x.set_font_size(92); q = c[2].split(); rows = [q]
    if x.text_extents(c[2])[2] > 840 and len(q) > 1: m = min(range(1, len(q)), key=lambda i: abs(len(' '.join(q[:i])) - len(' '.join(q[i:])))); rows = [q[:m], q[m:]]
    rows = [' '.join(r) for r in rows]; ww = max(x.text_extents(r)[2] for r in rows); hh = 104 * len(rows); u = t - c[0]; k = min(1, 900 / ww) * back(ramp(u, 0, .16)); x.translate(W / 2, h / 2); x.rotate(-.025 + .05 * math.exp(-u * 7) * math.sin(u * 30)); x.scale(max(.02, k), max(.02, k)); r = 26; X0, Y0 = -ww / 2 - 38, -hh / 2 - 22; WW, HH = ww + 76, hh + 44
    for d, col in ((10, INK), (0, rgb('FFD23F'))):
        x.new_path(); [x.arc(cx, cy, r, b, b + math.pi / 2) for cx, cy, b in ((X0 + WW - r + d, Y0 + r + d, -math.pi / 2), (X0 + WW - r + d, Y0 + HH - r + d, 0), (X0 + r + d, Y0 + HH - r + d, math.pi / 2), (X0 + r + d, Y0 + r + d, math.pi))]; x.close_path(); x.set_source_rgb(*col); x.fill()
    for j, w_ in enumerate(rows): e = x.text_extents(w_); x.move_to(-e[2] / 2 - e[0], (j - (len(rows) - 1) / 2) * 104 + 33); x.set_source_rgb(*INK); x.show_text(w_)
    s.flush(); q = np.frombuffer(s.get_data(), np.uint8).reshape(h, W, 4); al = cv2.cvtColor(255 - q[:, :, 3], cv2.COLOR_GRAY2RGB); a = a.copy(); a[y0:y0 + h] = cv2.add(cv2.multiply(a[y0:y0 + h], al, scale=1 / 255), cv2.cvtColor(q, cv2.COLOR_BGRA2RGB)); return a
import cv2
GB.captions = sticker
# ---------- light ----------
HOME = dict(sun=(.35, .70, .85), sunc=(.52, .46, .38), ambs=(.66, .62, .62), ambg=(.46, .40, .40), fogd=0); NIGHT = dict(sun=(-.35, .70, .75), sunc=(.36, .38, .54), ambs=(.34, .38, .60), ambg=(.24, .24, .38), low=rgb('33427E'), high=rgb('10163C'), fogd=.004); WARM = dict(sun=(.25, .70, .85), sunc=(.50, .38, .28), ambs=(.58, .50, .54), ambg=(.42, .34, .38), fogd=0); DUSK = dict(sun=(-.6, .45, .6), sunc=(.70, .42, .26), ambs=(.52, .42, .54), ambg=(.36, .28, .36), low=rgb('FFB070'), high=rgb('7A5AA8'), fogd=.004)
DISCO = lambda t: dict(sun=(.30, .70, .85), sunc=(.44, .40, .44), ambs=(.56 + .10 * math.sin(t * 5), .50, .62 + .10 * math.sin(t * 5 + 2)), ambg=(.40, .34, .46), fogd=0)
def lamp(L_, p, c=(.9, .7, .4), r=4.5): return dict(L_, lampp=p, lampc=c, lampr=r)
HIGH = dict(eye=.42, brow=.2, mouth='smile')
def say(t, a='yell', b='open', r=17): return a if math.sin(t * r) > -.2 else b
# ---------- things ----------
def fit(c, rows, w, h, ink, top=0.0):
    n = len(rows); c.select_font_face(FONT)
    for i, r in enumerate(rows): c.set_font_size(100); e = c.text_extents(r); z = min(h * (1 - top) / n * .86, 100 * w * .90 / max(1, e[2])); ctext(c, r, w / 2, h * top + h * (1 - top) * (i + .5) / n + z * .36, z, ink)
def board(M, rows, w, h, bg='FBF7EE', ink='1D1B2A', e=.15, d=.04): rows = (rows,) if isinstance(rows, str) else tuple(rows); put('soft', M @ S(w, h, d), rgb(bg), e * .6); K.pic(('bd', rows, w, h, bg, ink), lambda c: fit(c, rows, 700, round(700 * h / w), rgb(ink)), M @ T(0, 0, d / 2 + .006) @ S(w * .95, h * .95, 1), 700, round(700 * h / w), e)
def cupr(M, s=1.0): M = M @ S(s); put('taper', M @ RX(math.pi) @ S(.115, .16, .115), RED); put('cyl20', M @ T(0, .080, 0) @ S(.060, .012, .060), WHITE); put('cyl20', M @ T(0, .084, 0) @ S(.050, .010, .050), rgb('F2B93A'))
def can(M, s=1.0, col='4F9BE8'): M = M @ S(s); put('cyl20', M @ S(.048, .17, .048), rgb(col)); put('cyl20', M @ T(0, .088, 0) @ S(.042, .012, .042), METAL); put('cyl20', M @ S(.0495, .05, .0495), WHITE)
def wing(M, s=1.0): M = M @ S(s); c = rgb('C9702E'); put('ball', M @ T(0, .05, 0) @ S(.075, .09, .065), c); put('ball', M @ T(.02, -.03, 0) @ S(.05, .07, .045), mix(c, INK, .08)); put('cyl', M @ T(.03, -.12, 0) @ RZ(.15) @ S(.016, .12, .016), WHITE); [put('ball', M @ T(.03 + x, -.18, 0) @ S(.022), WHITE) for x in (-.015, .022)]
def sandw(M, s=1.0): M = M @ S(s); b = rgb('E0A04A'); put('ball2', M @ T(0, .055, 0) @ S(.13, .07, .13), b); put('cyl20', M @ T(0, .030, 0) @ S(.135, .02, .135), rgb('6BC84F')); put('soft', M @ T(0, .005, 0) @ RY(.4) @ S(.25, .045, .23), rgb('C9702E')); put('cyl20', M @ T(0, -.035, 0) @ S(.125, .045, .125), b); [put('ball', M @ T(.06 * math.cos(i * 2.4), .118, .06 * math.sin(i * 2.4)) @ S(.010), WHITE) for i in range(5)]
def milk(M, s=1.0, face=None): M = M @ S(s); put('box', M @ T(0, .16, 0) @ S(.20, .32, .20), WHITE); put('roof', M @ T(0, .32, 0) @ S(.20, .10, .20), WHITE); put('box', M @ T(0, .435, 0) @ S(.20, .05, .02), rgb('4F9BE8')); K.pic(('mlk', face is None), face or (lambda c: (c.set_source_rgb(*rgb('4F9BE8')), c.rectangle(0, 250, 300, 230), c.fill(), ctext(c, 'MILK', 150, 170, 120, rgb('2F6FC0')))), M @ T(0, .16, .102) @ S(.19, .31, 1), 300, 480, .15)
def slice_(M, s=1.0): M = M @ S(s); put('cone', M @ T(0, -.09, 0) @ RX(math.pi) @ S(.125, .25, .020), rgb('FFC94A')); put('soft', M @ T(0, .045, 0) @ S(.25, .05, .05), rgb('C98A45')); [put('cyl20', M @ T(x, y, .016) @ RX(math.pi / 2) @ S(.026, .014, .026), RED) for x, y in ((.04, -.03), (-.04, -.05), (.0, -.13))]
def pizza(M, left=8, lid=True):
    """A box that lies flat, open to the back; left: slices that are still in it."""
    c = rgb('D9A86A'); put('box', M @ T(0, .02, 0) @ S(.62, .04, .62), c); [put('box', M @ T(x, .05, z) @ S(a, .06, b), mix(c, INK, .08)) for x, z, a, b in ((.31, 0, .02, .62), (-.31, 0, .02, .62), (0, .31, .62, .02))]; lid and put('box', M @ T(0, .33, -.36) @ RX(-.22) @ S(.62, .60, .02), c); lid and K.pic('pzl', lambda c: ctext(c, 'PIZZA', 256, 300, 150, RED), M @ T(0, .33, -.345) @ RX(-.22) @ S(.55, .55, 1), 512, 512)
    for i in range(left): Q = M @ T(0, .055, 0) @ RY(i * math.pi / 4); put('cone', Q @ T(0, 0, .14) @ RX(-math.pi / 2) @ S(.105, .26, .016), rgb('FFC94A')); put('soft', Q @ T(0, .005, .265) @ S(.20, .035, .045), rgb('C98A45')); put('cyl20', Q @ T(0, .018, .19) @ S(.030, .012, .030), RED)
def plate(M, food=None): put('cyl20', M @ S(.18, .018, .18), WHITE); put('cyl20', M @ T(0, .012, 0) @ S(.12, .008, .12), rgb('DDE4F6')); food == 'wings' and [wing(M @ T(.08 * math.cos(i * 1.3), .06 + .03 * (i % 2), .07 * math.sin(i * 1.3)) @ RZ(1.2 + i), .75) for i in range(6)]
def chat(M, rows, s=1.0, key=None):
    """A phone with messages. rows: (text, mine)."""
    rows = tuple(rows)
    def d(c):
        c.set_source_rgb(*rgb('F4F2EC')); c.paint(); y = 90
        for q, mine in rows:
            c.select_font_face(FONT); c.set_font_size(58); e = c.text_extents(q)[2]; x = 480 - e - 40 if mine else 32; c.set_source_rgb(*rgb('4F9BE8' if mine else 'D9D6CE')); c.rectangle(x - 8, y, e + 56, 92); c.fill(); c.set_source_rgb(*(WHITE if mine else INK)); c.move_to(x + 20, y + 66); c.show_text(q); y += 128
    put('soft', M @ S(.62 * s, 1.14 * s, .06), INK); K.pic(('chat', rows), d, M @ T(0, 0, .034) @ S(.56 * s, 1.04 * s, 1), 512, 950, .9)
def sofa(M, col='7A5AB0'): c = rgb(col); put('soft', M @ T(0, .25, 0) @ S(1.9, .38, .85), c); put('soft', M @ T(0, .66, -.36) @ S(1.9, .72, .24), mix(c, INK, .1)); [put('soft', M @ T(s_ * .98, .42, 0) @ S(.22, .60, .88), mix(c, WHITE, .1)) for s_ in (1, -1)]
def seat(M, who, t=0, y=.50, k=None, **a): return who(M, t, **{**dict(hip=y, feet=((.12, 0, .40), (-.12, 0, .40))), **a})
def speaker(M, t=0, s=1.0): M = M @ S(s); b = .03 * abs(math.sin(t * 12)); put('soft', M @ T(0, .55, 0) @ S(.60, 1.10, .45), rgb('2A2A38')); [(put('cyl20', M @ T(0, y, .23) @ RX(math.pi / 2) @ S(r * 1.15, .02, r * 1.15), METAL), put('cyl20', M @ T(0, y, .24 + b) @ RX(math.pi / 2) @ S(r, .03, r), INK), put('ball', M @ T(0, y, .25 + b) @ S(r * .35, r * .35, .03), METAL)) for y, r in ((.36, .20), (.80, .13))]
NOTEC = ('FF5AA0', 'FFD23F', '7FE0BE', '4F9BE8')
def notes(x, y, z, t, n=6, s=1.0): [K.pic(('nt', i % 4), lambda c, i=i: (c.set_source_rgb(*rgb(NOTEC[i % 4])), c.save(), c.translate(84, 200), c.scale(1.3, 1), c.arc(0, 0, 38, 0, 7), c.fill(), c.restore(), c.rectangle(116, 50, 16, 150), c.fill(), c.move_to(132, 50), c.line_to(200, 90), c.line_to(200, 128), c.line_to(132, 92), c.fill()), T(x + s * (.6 * math.sin(i * 2.1) + .15 * math.sin(t * 3 + i)), y + s * .9 * ((t * .6 + i / n) % 1), z) @ S(.22 * s), 256, 256, .9) for i in range(n)]
def ride(M, col='EE3B3B', t=0.0, plate_=None, inside=None, shake=0.0):
    """An open car, the front looks to +z. inside(M): who sits in it (stand them at y -.10, the body hides the legs)."""
    c = rgb(col); M = M @ T(0, shake * abs(math.sin(t * 23)), 0); put('soft', M @ T(0, .55, 0) @ S(1.56, .44, 3.5), c); put('soft', M @ T(0, .80, 1.05) @ S(1.46, .14, 1.35), mix(c, WHITE, .08)); put('soft', M @ T(0, .82, -1.30) @ S(1.46, .18, .85), mix(c, WHITE, .08)); [put('soft', M @ T(s_ * .72, .84, -.25) @ S(.10, .22, 1.35), c) for s_ in (1, -1)]
    [put('cyl', M @ along((s_ * .64, .86, .42), (s_ * .57, 1.17, .22), .022), INK) for s_ in (1, -1)]; put('cyl', M @ along((-.57, 1.17, .22), (.57, 1.17, .22), .020), INK); put('soft', M @ T(0, .95, -.78) @ S(1.25, .50, .16), rgb('4A3A2E')); ring(M @ T(.0, 1.02, .16) @ RX(-.5), .15, .022, INK)
    [(put('cyl20', M @ T(s_ * .70, .32, z) @ RZ(math.pi / 2) @ S(.32, .22, .32), INK), put('cyl', M @ T(s_ * .82, .32, z) @ RZ(math.pi / 2) @ S(.16, .03, .16), METAL)) for s_ in (1, -1) for z in (1.12, -1.12)]; [put('ball', M @ T(s_ * .52, .62, 1.75) @ S(.13, .12, .05), rgb('FFF3B0'), .85) for s_ in (1, -1)]; put('soft', M @ T(0, .40, 1.78) @ S(1.5, .14, .10), METAL)
    if plate_: board(M @ T(0, .60, 1.80), plate_, .62, .20, 'FBF7EE', 'D8362F')
    inside and inside(M @ T(0, 0, -.35))
def street(night=False, seed=0, blocks=('B5605A', '8A6A5A', 'C98A5A'), lit=.8):
    """A street that runs along z, brick houses on both sides and at the end."""
    put('box', T(0, -.05, 0) @ S(80, .1, 80), rgb('5A6072')); [put('box', T(0, .004, -14 + 2.2 * i) @ S(.12, .02, 1.1), rgb('F2D9A8')) for i in range(9)]; [put('box', T(s_ * 3.0, .04, -6) @ S(1.6, .16, 30), rgb('C8C4BA')) for s_ in (1, -1)]
    [building(T(s_ * 5.4, 0, -3.2 - 4.4 * i) @ RY(-s_ * math.pi / 2), 4.0, 5.5 + 1.3 * ((i + (s_ > 0) + seed) % 3), rgb(blocks[(i + (s_ > 0)) % 3]), i + seed, lit=lit if night else 0) for s_ in (1, -1) for i in range(4)]; building(T(0, 0, -21), 9, 8, rgb(blocks[1]), 5, lit=lit if night else 0); [(put('cyl', T(s_ * 2.4, 1.6, z) @ S(.035, 3.2, .035), INK), put('ball', T(s_ * 2.4, 3.25, z) @ S(.13), rgb('FFE9A8'), 1 if night else .3)) for s_ in (1, -1) for z in (-2.5, -8)]
    if night: stars(50, seed + 3)
    else: cloud(-6, 12, -36); cloud(6, 15, -40, 1.3)
def road(t, v=14.0, night=False, stuff=None):
    """Out of town; everything that stands there comes past."""
    put('box', T(0, -.05, 0) @ S(200, .1, 120), rgb('E0B070') if not night else rgb('4A4E7A')); put('box', T(0, .0, 0) @ S(4.6, .03, 120), rgb('4A4E62')); [put('box', T(0, .012, -40 + (i * 3.0 + (-t * v) % 3.0)) @ S(.13, .02, 1.5), WHITE) for i in range(16)]; [stuff(T(s_ * (3.6 + (i * 7 % 3)), 0, -44 + ((i * 7.3 - t * v) % 46)), i) for i in range(12) for s_ in ((1, -1)[i % 2],)] if stuff else None
def porch(t, open_=0.0, night=True, wall='E8C9A0', door='4F8FE8', light_=1.0):
    """A front door from outside. The door swings in (open_ 0..1)."""
    put('box', T(0, -.05, 0) @ S(40, .1, 40), rgb('3A5A48') if night else GRASS); put('box', T(0, .03, .1) @ S(3.6, .14, 2.4), rgb('B08A60')); w_ = rgb(wall); z = -1.0
    [put('box', T(s_ * 1.72, 2.0, z) @ S(2.3, 4.2, .16), w_) for s_ in (1, -1)]; put('box', T(0, 3.25, z) @ S(1.3, 1.9, .16), w_); [put('box', T(0, .32 + .30 * i, z + .085) @ S(5.6, .015, .01), mix(w_, INK, .18)) for i in range(14) if .32 + .30 * i > 2.4]; [put('box', T(s_ * 1.72, .32 + .30 * i, z + .085) @ S(2.3, .015, .01), mix(w_, INK, .18)) for i in range(7) for s_ in (1, -1)]
    [put('box', T(s_ * .60, 1.18, z + .06) @ S(.10, 2.3, .20), WHITE) for s_ in (1, -1)]; put('box', T(0, 2.34, z + .06) @ S(1.3, .10, .20), WHITE); put('box', T(0, 1.2, z - 1.6) @ S(4, 3.4, .1), rgb('F2C98A'), .35); put('box', T(0, .04, z - .8) @ S(1.4, .12, 1.7), rgb('A87848'))
    D_ = T(-.55, 1.18, z + .02) @ RY(open_ * 1.75) @ T(.55, 0, 0); put('soft', D_ @ S(1.10, 2.24, .07), rgb(door)); [put('soft', D_ @ T(0, y, .04) @ S(.78, .80, .02), mix(rgb(door), WHITE, .15)) for y in (.50, -.52)]; put('ball', D_ @ T(.43, -.05, .07) @ S(.045), GOLD); put('soft', T(.92, 1.95, z + .16) @ S(.16, .24, .14), INK); put('ball', T(.92, 1.92, z + .20) @ S(.10), rgb('FFE9A8'), light_)
    if night: stars(40, 5)
PORCHL = lambda: lamp(NIGHT, (.9, 1.9, -.2), (1.0, .78, .48), 5.0)
BOUNCER = dict(skin='6E4530', hair='15100E', top='23212E', legs='23212E', style='bald', wide=1.30); BOUNCE2 = dict(skin='F0B48A', hair='D9B45A', top='23212E', legs='23212E', style='short', wide=1.32, stache=True)
def guard(M, t=0, i=0, **k): H_ = person(M @ S(1.10), t, **{**(BOUNCER, BOUNCE2)[i], **dict(eye=.7, brow=-.6), **k}); specs_dark(H_); return H_
def specs_dark(H_): [put('soft', H_ @ T(s_ * .085, .015, .215) @ S(.14, .085, .03), INK) for s_ in (1, -1)]; put('box', H_ @ T(0, .03, .22) @ S(.06, .015, .015), INK)
def toss(M, t, u, **k):
    """Greg flies out of a door: lying in the air."""
    return you(M @ RX(-1.35) @ T(0, -.9, 0), t, **{**dict(mouth='yell', eye=1.28, brow=.9, by=10, breath=False, hands=((.50, 1.45, .10), (-.50, 1.40, .10)), feet=((.24, .06, .10), (-.20, .02, -.10))), **k})
def splash_(M, u, n=16, col='F2B93A', s=1.0, seed=2): r = np.random.default_rng(seed); [put('ball', M @ T(s * u * 1.6 * math.cos(a) * v, s * (u * 2.6 * v - 3.4 * u * u), s * u * 1.2 * math.sin(a) * v) @ S(.035 * s * max(.2, 1 - u)), rgb(col), .3) for a, v in zip(r.uniform(0, 6.28, n), r.uniform(.4, 1.1, n))]
def wide_(names, k=1.35): WIDE.update({n: k for n in names.split()})
def shots_(name, rows, TOT):
    """rows: (time, function)."""
    run(name, rows, TOT)
