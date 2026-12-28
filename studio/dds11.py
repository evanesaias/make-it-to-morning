"""Dusty Disasters DS11: the balloon riot of Leicester, 1864. The whole film is about one circle: the ring of empty grass that Coxwell asks for. The hats of the crowd are the edge of the picture, and they come closer.
python3 dds11.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .24), ('ring', G, .18), ('early', G, .18), ('small', G, .20), ('basket', G, .22), ('threat', G, .30), ('shreds', G, .26), ('town', G, .24), ('end', G, .95)]
L, TOTAL = timeline('dds11', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, ring, early, small, basket, threat, shreds, town, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
GRASS, GRASS2, GRASS3, SKYB, SKY2, RED, RED2, PLUM, PLUM2, TEAL, STRAW, STRAW2, WOOD, WOOD2, COAL, GREY, GREY2, DUSK, DUSK2, PINK, EMBER, GOLD, BLUE, STONE, STONE2, OCHRE = [rgb(x) for x in ('8DA85A', '6E8A48', 'A9BE72', 'BFDDE0', 'E9E2C2', 'C63D3A', '8E2A2E', '5A3150', '3A2038', '3B7F7A', 'E3BF6A', 'B98F42', 'A5713F', '6E4727', '26242B', '9A9790', '605F66', '6B5A86', 'E59A72', 'E9A6A0', 'F08A2C', 'F7C948', '3C5C9A', 'DDD0B0', 'B8A887', 'C98A2F')]
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
def dot(c, *a, **k): c.new_path(); K.dot(c, *a, **k)
def tag(c, s, x, y, size, k=1, paper=CREAM, col=NAVY, rot=0): label(c, s, x, y, size * k, paper, col, rot, 26, 1.4) if k else None
# ---------- the crowd ----------
HATC = (COAL, WOOD2, PLUM2, GREY2, NAVY, BROWN, STRAW, RED2)
def back(c, x, y, s, k, t=0, bob=1):
    """Somebody from behind. y: the bottom of the shoulders, s: the width of the head is about 90."""
    r = random.Random(k * 7 + 1); hat = ('top', 'bowler', 'bonnet', 'flat', 'top', 'straw', 'bowler', 'bonnet')[k % 8]; col = HATC[(k * 5) % 6]; coat = (PLUM, TEAL, WOOD, BLUE, RED2, GREY2, GRASS2, OCHRE)[(k * 3 + 1) % 8]
    c.save(); c.translate(x, y - bob * 7 * abs(math.sin(t * 5 + k * 1.7)) * s); c.rotate(.05 * math.sin(t * 2.2 + k)); c.scale(s, s)
    cut(c, [(-112, 190), (-104, 22), (-52, -14), (52, -14), (104, 22), (112, 190)], coat, sh=.9, sd=k); disc(c, 0, -52, 46, SKINS[(0, 1, 4, 0, 2)[k % 5]], 13, sh=.4, sd=k + 1); hc = (BROWN, COAL, STRAW2, WOOD2, GREY)[k % 5]
    cut(c, [(-49, -86), (49, -86), (50, -40), (28, -16), (-28, -16), (-50, -40)], hc, sh=.2, sd=k + 2)
    if hat == 'top': slab(c, -76, -92, 76, -74, col, sh=.6, sd=3); cut(c, [(-50, -86), (-55, -196), (55, -196), (50, -86)], col, sh=.7, sd=4); slab(c, -51, -112, 51, -92, shade(col, .4), sh=0, sd=5)
    if hat == 'bowler': slab(c, -74, -92, 74, -74, col, sh=.6, sd=3); cut(c, [(-48, -86), (-46, -130), (-20, -152), (20, -152), (46, -130), (48, -86)], col, sh=.6, sd=4)
    if hat == 'bonnet': cut(c, [(-60, -40), (-66, -96), (-36, -136), (36, -136), (66, -96), (60, -40), (30, -26), (-30, -26)], (PINK, CREAM, STRAW)[k % 3], sh=.6, sd=3); cut(c, [(-30, -26), (30, -26), (44, 20), (0, 4), (-44, 20)], RED if k % 2 else TEAL, sh=.4, sd=4)
    if hat == 'flat': cut(c, [(-60, -74), (-56, -108), (0, -122), (56, -108), (60, -74)], col, sh=.6, sd=3)
    if hat == 'straw': slab(c, -82, -92, 82, -74, STRAW, sh=.6, sd=3); slab(c, -46, -130, 46, -86, STRAW, sh=.5, sd=4); slab(c, -47, -106, 47, -90, RED, sh=0, sd=5)
    c.restore()
def mob(c, t, k, seed=0, low=0):
    """The hats at the edge of the picture. k: 0 far back, 1 so close that only a slit is left."""
    P = []
    for side in (-1, 1):
        for i in range(5): P.append((540 + side * (lerp(700, 420, k) - 26 * (i % 2)), lerp(1080, 780, k) + 130 * i, lerp(1.0, 1.35, k) + .07 * i))
    for i in range(6): P.append((40 + 200 * i, lerp(1790, 1600, k) + 26 * (i % 2) + low, 1.5 + .1 * (i % 2)))
    for i in range(5): P.append((130 + 205 * i, lerp(2000, 1830, k) + low, 1.8))
    for i, (x, y, s) in enumerate(sorted(P, key=lambda p: p[1])): back(c, x, y, s, i + seed, t)
def rows(c, y0, n, t, s=.42, seed=0, dy=54, x0=-20, gap=94):
    """The crowd in the distance."""
    for j in range(n):
        for i in range(int(1140 / gap) + 1): back(c, x0 + gap * i + (gap / 2 if j % 2 else 0), y0 + dy * j, s, i * 3 + j * 5 + seed, t + j)
def top(c, x, y, s, k):
    """A hat from above."""
    col = HATC[k % 8]; disc(c, x, y, 40 * s, col, 14, sh=.6, sd=k); disc(c, x, y, 24 * s, shade(col, -.14), 12, sh=.4, sd=k + 1); 
    if k % 8 > 5: c.new_path(); c.arc(x, y, 25 * s, 0, 7); c.set_source_rgb(*RED); c.set_line_width(5 * s); c.stroke()
_tops = [(x + (37 if j % 2 else 0) + random.Random(i * 31 + j).uniform(-9, 9), y + random.Random(i * 17 + j * 3).uniform(-9, 9), random.Random(i * 101 + j * 7).randrange(8)) for j, y in enumerate(range(20, 1960, 66)) for i, x in enumerate(range(0, 1100, 74))]
def above(c, R, t, want=0, balloon_=1):
    """The race-course from the sky: hats, and a ring of grass with the radius R. want: how much of the wished-for ring is drawn."""
    sheet(c, GRASS, 'salt'); cx, cy = 540, 760; [top(c, cx + (x - cx) * 1 + 3 * math.sin(t * 6 + k), y + 3 * math.cos(t * 5 + k), 1.0, k) for x, y, k in _tops if math.hypot(x - cx, y - cy) > R + 34]
    if balloon_: n = 12; disc(c, cx, cy, 128, RED, 24, sh=1.6, sd=4); [cut(c, [(cx, cy), (cx + 126 * math.cos(6.2832 * i / n), cy + 126 * math.sin(6.2832 * i / n)), (cx + 126 * math.cos(6.2832 * (i + 1) / n), cy + 126 * math.sin(6.2832 * (i + 1) / n))], CREAM, sh=0, edge=0, jit=.5, sd=i) for i in range(0, n, 2)]; disc(c, cx, cy, 22, GOLD, 12, sh=.4)
    if want:
        n = 30; [strip(c, cx + 340 * math.cos(a), cy + 340 * math.sin(a), cx + 340 * math.cos(a + .12), cy + 340 * math.sin(a + .12), 20, WHITE, sh=.8, sd=i) for i in range(int(n * want + .01)) for a in (6.2832 * i / n - 1.57,)]
# ---------- the balloon ----------
def _w(v): return math.sin(math.pi * min(1, v * 1.18) ** .82) ** .72 * (1 if v < .6 else 1) if v < .55 else lerp(math.sin(math.pi * (.55 * 1.18) ** .82) ** .72, .12, ((v - .55) / .45) ** 1.15)
def balloon(c, x, y, s, t=0, air=1.0, car=True, ropes=0, lean=0, holes=0):
    """x, y: the middle of the hoop, s: 1 makes a bag of about 700 by 800. air: 1 full, 0 flat on the grass."""
    c.save(); c.translate(x, y); c.rotate(lean + .015 * math.sin(t * 1.6)); c.scale(s, s); H_ = 800 * lerp(.22, 1, air); R_ = 345 * lerp(1.35, 1, air); n = 10; m = 9; wob = (1 - air) * 60
    def P(u, v): return (R_ * _w(v) * math.sin(u) + wob * math.sin(v * 9 + t * 5 + u) * (1 - v), -H_ * (1 - v) - 60 - wob * .7 * math.sin(u * 5 + t * 4) * math.sin(math.pi * v))
    U = [-math.pi / 2 + math.pi * i / 7 for i in range(8)]
    full = [P(-math.pi / 2, j / n) for j in range(n + 1)] + [P(math.pi / 2, j / n) for j in range(n, -1, -1)]; cut(c, full, RED, sh=1.6, jit=0, sd=1)
    for i in range(7): cut(c, [P(U[i], j / n) for j in range(n + 1)] + [P(U[i + 1], j / n) for j in range(n, -1, -1)], (RED, CREAM)[i % 2], sh=0, jit=0, edge=.6, sd=i)
    a = [P(q, .40) for q in U]; b = [P(q, .52) for q in U]; cut(c, a + b[::-1], NAVY, sh=.2, jit=0, sd=2)
    if air > .8: ink(c, 'BRITANNIA', 0, -H_ * .54 - 60 + 32, 96, GOLD)
    [line(c, [P(q, v) for v in (.5, .65, .8, 1)] + [(math.sin(q) * 84, 0)], 3, WOOD2, .6) for q in U]
    for i in range(holes): hx, hy = ((-150, -470), (110, -640), (60, -300), (-60, -700), (190, -430))[i]; cut(c, [(hx, hy - 70), (hx + 34, hy - 10), (hx + 14, hy + 80), (hx - 30, hy + 12)], COAL, sh=0, sd=i)
    hoop(c, 0, 0, 84, 15, 11)
    if car: [line(c, [(q, 4), (q * .92, 92)], 4, WOOD2) for q in (-80, -30, 30, 80)]; wicker(c, 0, 92, 1)
    c.restore()
def hoop(c, x, y, r, ry, w, col=OCHRE):
    for dx, dy, cl, a in ((4, 8, (0, 0, 0), .22), (0, 0, shade(col, .35), 1), (-1, -3, col, 1)):
        c.save(); c.translate(x + dx, y + dy); c.scale(1, ry / r); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); c.set_source_rgba(*cl, a); c.set_line_width(w); c.stroke()
def wicker(c, x, y, s):
    """The car. x, y: the middle of its rim."""
    c.save(); c.translate(x, y); c.scale(s, s); cut(c, [(-92, 0), (92, 0), (78, 112), (-78, 112)], STRAW2, sh=1, sd=3); [slab(c, -88 + 3 * j, 16 + 24 * j, 88 - 3 * j, 27 + 24 * j, WOOD, sh=0, edge=0, sd=j) for j in range(4)]; [line(c, [(q, 6), (q * .86, 108)], 4, STRAW) for q in range(-75, 76, 25)]; slab(c, -100, -12, 100, 12, WOOD, sh=.6, sd=4); c.restore()
# ---------- people ----------
def cox(c, x, y, s, cap=True, **f):
    """Mr. Coxwell: a neat beard, a braided cap, a blue coat."""
    f.setdefault('mouth', 'flat'); return doll(c, x, y, s, skin=SKINS[0], coat=BLUE, legs=GREY2, shirt=WHITE, tie=COAL, hair='short', haircol=BROWN, beard=True, hat='cap' if cap else None, hatcol=NAVY, **f)
def gent(c, x, y, s, k=0, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(4, 0, 1)[k % 3]], coat=(PLUM, WOOD2, TEAL)[k % 3], legs=GREY2, shirt=WHITE, tie=(GOLD, RED, PLUM)[k % 3], hair='side', haircol=(GREY, COAL, WOOD)[k % 3], tash=True, **f); q = 1.18 * s / 1000; fy = y - 790 * s / 1000; lean = f.get('lean', 0); c.save(); c.translate(x, y); c.rotate(lean); c.translate(-x, -y); slab(c, x - 142 * q, fy - 104 * q, x + 142 * q, fy - 76 * q, COAL, sh=.7, sd=2); cut(c, [(x - 90 * q, fy - 92 * q), (x - 100 * q, fy - 280 * q), (x + 100 * q, fy - 280 * q), (x + 90 * q, fy - 92 * q)], COAL, sh=.8, sd=3); slab(c, x - 92 * q, fy - 134 * q, x + 92 * q, fy - 104 * q, (RED, GOLD, GREY)[k % 3], sh=0, sd=4); c.restore(); return h
def bobby(c, x, y, s, k=0, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(0, 4, 1, 0)[k % 4]], coat=NAVY, legs=NAVY, hair='rim', haircol=(BROWN, STRAW2, COAL, GREY)[k % 4], tash=k % 2 == 0, **f); q = s / 1000; [dot(c, x, y - (600 - 62 * i) * q, 10 * q, GOLD) for i in range(4)]; slab(c, x - 122 * q, y - 372 * q, x + 122 * q, y - 336 * q, COAL, sh=.2, sd=2); q *= 1.18; fy = y - 790 * s / 1000; slab(c, x - 118 * q, fy - 96 * q, x + 118 * q, fy - 72 * q, COAL, sh=.6, sd=3); cut(c, [(x - 86 * q, fy - 84 * q), (x - 78 * q, fy - 214 * q), (x + 78 * q, fy - 214 * q), (x + 86 * q, fy - 84 * q)], COAL, sh=.6, sd=4); return h
def fist(c, x, y, s, k, up=1, rag=None, t=0):
    """An arm from below, with a rag of balloon in it if there is one."""
    col = (PLUM, TEAL, WOOD, BLUE, RED2, GREY2)[k % 6]; a = .12 * math.sin(t * 9 + k * 2); hx, hy = x + 300 * s * math.sin(a + (k % 3 - 1) * .22), y - 330 * s
    if rag is not None:
        n = 6; f = lambda i: 16 * math.sin(t * 13 + i * 1.1 + k) * i / 3; w = 62 * s; d = 1 if k % 2 else -1; up_ = [(hx + d * i * 48 * s, hy - w + f(i) - 9 * i * s) for i in range(n)]; cut(c, up_ + [(px, py + w * 1.7 - 7 * (i % 2) * 3) for i, (px, py) in list(enumerate(up_))[::-1]], rag, sh=.9, sd=k)
    strip(c, x, y, hx, hy, 92 * s, col, 70 * s, sh=.9, sd=k); disc(c, hx, hy - 14 * s, 48 * s, SKINS[k % 4], 11, sh=.6, sd=k)
def sky(c, col=SKYB, sun=True, t=0): sheet(c, col, 'dots'); (disc(c, 860, 330, 88, GOLD, 22, sh=.8) if sun else None); cloud(c, 210 + 10 * t, 380, .8)
def ground(c, y, col=GRASS, sd=3): ridge(c, y, col, 7, 520, 1, sd=sd, tex='salt')
def flame(c, x, y, s, t, k=0):
    for i, (col, w) in enumerate(((RED, 1), (EMBER, .72), (GOLD, .42))): h = 260 * w * s * (1 + .13 * math.sin(t * 17 + k + i)); q = 78 * w * s; sw = 22 * s * math.sin(t * 11 + k * 2 + i); cut(c, [(x - q, y - 8), (x - q * 1.1, y - h * .34), (x - q * .5, y - h * .55), (x + sw, y - h), (x + q * .45, y - h * .60), (x + q * .8, y - h * .72), (x + q * 1.1, y - h * .3), (x + q, y - 8)], col, sh=.5, jit=2, sd=k * 5 + i)
# ---------- the frame ----------
_stage = K.stage
def rounds(c, **k):
    """A plain dark edge with brass rings sewn on it, like a sail."""
    _stage(c, **k)
    for x, y in [(74 + 133 * i, q) for i in range(8) for q in (23, H - 23)] + [(q, 150 + 135 * i) for i in range(13) for q in (23, W - 23)]: c.new_path(); c.arc(x, y + 2, 12, 0, 7); c.set_source_rgb(*shade(OCHRE, .3)); c.set_line_width(8); c.stroke(); c.new_path(); c.arc(x, y, 12, 0, 7); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke()
K.stage = rounds
# ---------- the shots ----------
def s_wait(c, t, u, d):
    """Fifty thousand people, one balloon, no room."""
    sky(c, t=t); ground(c, 1080); balloon(c, 540, 1000, 1.0 + .02 * u, t); [doll(c, x, y + 6 * math.sin(t * 6 + i), 330, skin=SKINS[i], coat=cc, legs=GREY2, hair='short', haircol=COAL, hat='flat' if i % 2 else 'bowler', hatcol=(COAL, WOOD)[i % 2], mouth='grin', walk=.8 * math.sin(t * 8 + i * 2), armL=(165, 8), armR=(165, 8), lean=ln + .06 * math.sin(t * 5 + i)) for i, (x, y, cc, ln) in enumerate(((235, 640, TEAL, .10), (845, 690, PLUM, -.10), (400, 900, BLUE, .06), (660, 930, OCHRE, -.05)))]; rows(c, 1130, 3, t, .55, 2, 80, gap=120); mob(c, t, .28, 3); tag(c, '50,000 PEOPLE', 540, 1290, 116, popk(t, A(hook, 'fifty') + .1))
def s_stuck(c, t, u, d):
    """It would like to go. It has a lot of company."""
    sky(c, t=t); ground(c, 1190); y = 930 + 12 * math.sin(t * 7); balloon(c, 540, y - 60, .92, t, lean=.05 * math.sin(t * 5)); [line(c, [(540 + a * 70, y + 140), (540 + a * 330, 1230)], 9, WOOD2) for a in (-1, 1)]; [doll(c, 540 + a * 330, 1400, 620, skin=SKINS[k], coat=(TEAL, PLUM)[k % 2], legs=GREY2, hair='short', haircol=COAL, hat='flat', hatcol=WOOD, mouth='smile', look=(-a * .6, -.6), armL=(110 if a > 0 else 20, 10), armR=(110 if a < 0 else 20, 10)) for a, k in ((-1, 0), (1, 1))]; h = doll(c, 540, y + 420, 560, skin=SKINS[4], coat=RED2, legs=COAL, hair='curls', haircol=BROWN, mouth='grin', armL=(168, 0), armR=(168, 0)); mob(c, t, .5, 9)
def s_tore(c, t, u, d):
    sky(c, SKY2, False, t); r = random.Random(3)
    for i in range(16): x, y0, v = r.uniform(90, 990), r.uniform(200, 900), r.uniform(60, 190); q = t * v; a = r.uniform(0, 6) + t * r.uniform(-3, 3); c.save(); c.translate(x + 30 * math.sin(t * 4 + i), y0 + q); c.rotate(a); cut(c, [(-60, -30), (50, -44), (72, 14), (10, 40), (-50, 26)], (RED, CREAM, NAVY)[i % 3], sh=1, sd=i); c.restore()
    [fist(c, 130 + 165 * i, 1330 - 50 * (i % 2) - 40 * out_back(clamp(t / .3)), 1.25, i, rag=(RED, CREAM, None, NAVY, CREAM, RED)[i], t=t) for i in range(6)]; mob(c, t, .42, 14)
def s_place(c, t, u, d):
    """The race-course, with flags."""
    sky(c, t=t); [slab(c, 90 + 0 * i, 800 + 76 * i, 600, 860 + 76 * i, (STONE, STONE2)[i % 2], sh=.6, sd=i) for i in range(4)]; cut(c, [(60, 800), (110, 700), (580, 700), (630, 800)], RED2, sh=1.2, sd=6, tex='lines'); [strip(c, x, 790, x, 1110, 16, CREAM, sh=.4) for x in (100, 345, 590)]; [(strip(c, x, 700, x, 600, 8, WOOD2, sh=.3), cut(c, [(x, 600), (x + 70 + 8 * math.sin(t * 9 + x), 622), (x, 646)], col, sh=.5, sd=4)) for x, col in ((120, GOLD), (345, TEAL), (570, RED))]; ground(c, 1100); balloon(c, 830, 1010, .52, t); rows(c, 1190, 3, t, .44, 1, 62); tag(c, 'LEICESTER', 540, 430, 170, 1, CREAM, RED2, -.03); mob(c, t, 0, 5, 60)
def s_cox(c, t, u, d):
    """The man who has to get it up there."""
    sky(c, t=t); ground(c, 1130); balloon(c, 760, 760, 1.25, t, car=False); [line(c, [(760 + a * 98, 766), (760 + a * 150, 1010)], 7, WOOD2) for a in (-1, -.3, .3, 1)]; wicker(c, 760, 1010, 1.75); cox(c, 350, 1640, 1130, look=(.5, -.2), mouth='smile', armR=(70, -30), armL=(16, 20)); tag(c, 'MR. COXWELL', 400, 400, 116, popk(t, .25), CREAM, NAVY, -.03)
def s_ring(c, t, u, d):
    """All he wants."""
    tt = t + T('s_ring'); above(c, 330, t, ease(clamp((tt - A(ring, 'ring') + .1) / .8))); tag(c, 'ONE RING, PLEASE', 540, 300, 112, popk(tt, A(ring, 'empty')), CREAM, NAVY, -.02)
def s_eight(c, t, u, d):
    """Count them."""
    tt = t + T('s_eight'); sheet(c, SKY2, 'dots'); rows(c, 560, 8, t, .56, 4, 86, gap=112); ground(c, 1230, GRASS); a = T('s_eight') + .35; dt = (A(ring, 'eight') + .1 - a) / 8; tag(c, '50,000', 540, 400, 150, 1, CREAM, RED2, .02)
    for i in range(8): x = 140 + 114 * i; k = popk(tt, a + dt * i, .16); (bobby(c, x, 1390, 560, i, look=(0, -.2), mouth='frown', brow=-1, armL=(8, 4), armR=(8, 4)), letters(c, str(i + 1), x, 792, 92 * k, GOLD)) if k else None
def s_poster(c, t, u, d):
    """What was printed."""
    sheet(c, TEAL, 'grid'); c.save(); c.translate(540, 800); c.rotate(-.02 + .02 * math.sin(t * 2)); slab(c, -350, -470, 350, 470, CREAM, sh=1.8, sd=2); [pin(c, a * 320, b * 440, 13) for a in (-1, 1) for b in (-1, 1)]; balloon(c, 0, -30, .40, t); ink(c, 'TAKE-OFF', 0, 240, 128, RED2); ink(c, 'HALF PAST FIVE', 0, 370, 100, NAVY); c.restore()
def s_break(c, t, u, d):
    """Three and a half hours early."""
    tt = t + T('s_break'); b = A(early, 'break') - .02; q = clamp((tt - b) / .5); sky(c, t=t); ground(c, 1010); rows(c, 1010, 2, t, .8, 6, 90, gap=160); sx = [130, 540, 950]
    for i, x in enumerate(sx): a = (.0 if q <= 0 else (-1.15, 1.2, -1.0)[i] * out_cubic(q)); c.save(); c.translate(x, 1330); c.rotate(a); strip(c, 0, 0, 0, -330, 44, WOOD, sh=1, sd=i); c.restore()
    if q <= 0: [strip(c, 60, y, 1020, y + 6 * math.sin(t * 20), 30, WOOD, sh=1, sd=5) for y in (1070, 1190)]
    else: r = random.Random(4); [strip(c, x + v * out_cubic(q), 1100 - 260 * q + 420 * q * q, x + v * out_cubic(q) + 130 * math.cos(q * 5 + i), 1100 - 260 * q + 420 * q * q + 130 * math.sin(q * 5 + i), 28, WOOD, sh=1, sd=i) for i, (x, v) in enumerate(((200, -190), (400, 60), (640, -80), (820, 200), (500, 260)))]
    mob(c, t, .1 + .5 * out_cubic(q), 11); tag(c, 'JUST AFTER TWO', 540, 420, 122, popk(tt, A(early, 'soon')), CREAM, RED2, -.02)
def s_gent(c, t, u, d):
    """An expert."""
    sheet(c, GRASS3, 'dots'); rows(c, 760, 2, t, .8, 3, 100, gap=170); gent(c, 400, 1650, 1140, 0, look=(.3, -.2), brow=-1, mouth='talk' if int(t * 9) % 2 else 'o', armR=(140, 30), armL=(30, 60)); bubble(c, 800, 470, 190, 110, 'AHEM', popk(t, .30)); mob(c, t, .22, 8, 40)
def bubble(c, x, y, w, h, s, k=1, col=WHITE, inkc=NAVY, side=-1):
    if not k: return
    c.save(); c.translate(x, y); c.scale(k, k); cut(c, [(-w * .9, -h * .5), (-w * .6, -h), (w * .6, -h), (w * .9, -h * .5), (w * .9, h * .4), (w * .6, h * .9), (side * -.05 * w, h * .9), (side * w * .55, h * 1.7), (side * w * .45, h * .9), (-w * .6, h * .9), (-w * .9, h * .4)] if side < 0 else [(-w * .9, -h * .5), (-w * .6, -h), (w * .6, -h), (w * .9, -h * .5), (w * .9, h * .4), (w * .6, h * .9), (w * .45, h * .9), (w * .55, h * 1.7), (w * .05, h * .9), (-w * .6, h * .9), (-w * .9, h * .4)], col, sh=1.2, sd=int(w)); ink(c, s, 0, h * .32, h * .95, inkc); c.restore()
def s_pinch(c, t, u, d):
    """How big it is, according to him."""
    sheet(c, PLUM, 'dots'); tt = t + T('s_pinch'); k = popk(tt, A(small, 'small') - .1); y = 760; [strip(c, 1130, y + 330, 760, y + 170, 170, WOOD2, 150, sh=1.4), slab(c, 730, y + 90, 800, y + 270, WHITE, sh=.6, sd=2) if False else None]; disc(c, 740, y + 160, 130, SKINS[4], 14, sh=1.1); strip(c, 700, y + 250, 560, y + 232, 74, SKINS[4], 60, sh=1); strip(c, 690, y + 70, 560, y - 214, 74, SKINS[4], 60, sh=1); [strip(c, 740, y + 160 + 44 * i, 640, y + 190 + 40 * i, 66, SKINS[4], 58, sh=.8) for i in (0, 1, 2)]; balloon(c, 540, y + 120, .33, t); tag(c, 'A SMALL ONE', 540, 400, 140, k, CREAM, NAVY, -.03)
def s_ninety(c, t, u, d):
    """Ninety feet is fifteen gentlemen."""
    tt = t + T('s_ninety'); sky(c, t=t); ground(c, 1330); balloon(c, 350, 1180, 1.02, t); n = 15; a = A(small, 'billed') - .1
    for i in range(n):
        k = popk(tt, a + .045 * i, .14)
        if k: x, y = 850 + 5 * math.sin(i * 2.1 + t * 3), 1330 - 64 * i; s = 84; doll(c, x, y, s, skin=SKINS[i % 4], coat=(PLUM, TEAL, RED2, BLUE)[i % 4], legs=COAL, hair='short', haircol=BROWN, hat='bowler', hatcol=COAL, armL=(20, 20), armR=(20, 20), mouth='smile') if i == n - 1 else doll(c, x, y, s, skin=SKINS[i % 4], coat=(PLUM, TEAL, RED2, BLUE)[i % 4], legs=COAL, hair='short', haircol=BROWN, armL=(120, 60), armR=(120, 60))
    tag(c, 'NEW', 330, 330, 110, popk(tt, A(small, 'new', 1) - .05), GOLD, NAVY, -.05); tag(c, '90 FEET', 800, 290, 116, popk(tt, A(small, 'ninety')), CREAM, RED2, .03)
def s_poke(c, t, u, d):
    """Checking."""
    sheet(c, RED, 'dots'); [cut(c, [(x, -60), (x + 210, -60), (x + 180, H + 60), (x + 30, H + 60)], CREAM, sh=0, jit=0, sd=i) for i, x in enumerate((-60, 390, 840))]; [line(c, [(a, -20), (a + 700, 1900)], 6, WOOD2, .5) for a in range(-600, 1080, 220)]; [line(c, [(a, -20), (a - 700, 1900)], 6, WOOD2, .5) for a in range(200, 1900, 220)]
    for i, (x, y, a, k) in enumerate(((330, 520, .3, 0), (800, 600, math.pi - .4, 1), (300, 900, -.2, 2), (760, 980, math.pi + .3, 3), (540, 1200, -1.5, 4))):
        q = 34 * math.sin(t * 9 + i * 1.9); hx, hy = x + q * math.cos(a), y + q * math.sin(a); dx, dy = math.cos(a), math.sin(a); disc(c, hx, hy, 62, shade((RED, CREAM)[i % 2], .22), 16, sh=0, edge=0); strip(c, hx - dx * 800, hy - dy * 800, hx - dx * 190, hy - dy * 190, 130, (TEAL, PLUM, WOOD, BLUE, GREY2)[k], 112, sh=1.2, sd=i); disc(c, hx - dx * 150, hy - dy * 150, 66, SKINS[k % 4], 12, sh=.9); strip(c, hx - dx * 130, hy - dy * 130, hx, hy, 42, SKINS[k % 4], 34, sh=.8, sd=i)
def s_notes(c, t, u, d):
    """Twelve times."""
    sheet(c, OCHRE, 'lines'); a = basket.t0 + .15; dt = (A(basket, 'times') - .05 - a) / 11
    for i in range(12): tt = t + T('s_notes'); k = popk(tt, a + dt * i, .14); x, y = 260 + 280 * (i % 3), 420 + 250 * (i // 3); (c.save(), c.translate(x, y), c.rotate(((i * 37) % 11 - 5) * .025), c.scale(k, k), slab(c, -118, -92, 118, 92, CREAM, sh=1.1, sd=i), ink(c, 'HELP!', 0, 26 if i < 11 else 26, 84 if i < 11 else 92, NAVY if i < 11 else RED), ink(c, 'H. COXWELL', 0, 72, 30, GREY2), c.restore()) if k else None
def s_nobody(c, t, u, d):
    """The committee is somewhere else."""
    sheet(c, SKY2, 'dots'); ground(c, 1240); cut(c, [(120, 1260), (180, 640), (540, 380), (900, 640), (960, 1260)], CREAM, sh=1.6, sd=3); [cut(c, [(540, 382), (540 + a, 640), (540 + a * 1.17, 1260), (540 + b * 1.17, 1260), (540 + b, 640)], TEAL, sh=0, jit=0, sd=4) for a, b in ((-360, -240), (240, 360))]; cut(c, [(350, 1256), (420, 760), (540, 660), (660, 760), (730, 1256)], PLUM2, sh=.2, sd=5); slab(c, 410, 1060, 670, 1092, WOOD, sh=1, sd=6); [strip(c, x, 1090, x, 1250, 18, WOOD2, sh=.4) for x in (430, 650)]; hourglass(c, 590, 980, .56, .45 + .1 * u, sand=GOLD); box(c, 480, 1040, 70, 40, CREAM, -.1, sh=.6); label(c, 'COMMITTEE', 540, 590, 92, CREAM, NAVY, 0); tumble = 200 + 420 * t; disc(c, tumble, 1330 - 20 * abs(math.sin(t * 7)), 40, STRAW, 9, sh=.8, jit=7, rot=t * 6)
def s_jump(c, t, u, d):
    """Nobody is supposed to be in there yet."""
    tt = t + T('s_jump'); sky(c, t=t); ground(c, 1240); balloon(c, 540, 700, 1.3, t, car=False, lean=.03 * math.sin(t * 9)); [line(c, [(540 + a * 100, 706), (540 + a * 190, 990)], 8, WOOD2) for a in (-1, -.3, .3, 1)]; b = A(basket, 'jump') - .15
    for i, (x, col, a) in enumerate(((410, PLUM, -.25), (540, TEAL, .05), (680, RED2, .3))):
        q = clamp((tt - b - .22 * i) / .35)
        if q <= 0: continue
        y = lerp(500, 1000, q * q); w = .25 * math.sin(t * 12 + i * 2) * (q >= 1); c.save(); c.translate(x, y); c.rotate(a); cut(c, [(-70, 60), (-60, -90), (60, -90), (70, 60)], col, sh=.8, sd=i); [(strip(c, z * 34, -80, z * 44 + 60 * w * z, -270, 60, GREY2 if i != 1 else CREAM, 48, sh=.6), cut(c, [(z * 44 + 60 * w * z - 34, -262), (z * 44 + 60 * w * z + 34, -262), (z * 44 + 60 * w * z + 40, -310), (z * 44 + 60 * w * z - 26, -330)], COAL, sh=.6, sd=3)) for z in (-1, 1)]; c.restore()
    wicker(c, 540, 1000, 2.35); mob(c, t, .5, 4); k = popk(tt, A(basket, 'everything')); tag(c, 'STOP', 540, 470, 210, k, RED, CREAM, -.05)
def s_threat(c, t, u, d):
    """The cord goes up to the valve."""
    sheet(c, SKYB, 'dots'); cut(c, [(-60, -60), (W + 60, -60), (W + 60, 240), (720, 420), (360, 420), (-60, 240)], RED, sh=1.4, sd=2); [cut(c, [(x, -60), (x + 150, -60), (540 + (x + 150 - 540) * .32, 410), (540 + (x - 540) * .32, 410)], CREAM, sh=0, jit=0, sd=i) for i, x in enumerate((100, 420, 760))]; h = cox(c, 500, 1660, 1150, look=(.2, .2), brow=1, mouth='talk' if int(t * 9) % 2 else 'flat', armR=(158, 8), armL=(60, 70)); hx, hy = h[1]; line(c, [(620, 400), (hx, hy), (hx + 16, hy + 190)], 12, STRAW2); disc(c, hx, hy, 50, SKINS[0], 11, sh=.7); mob(c, t, .55, 2, 60)
def s_want(c, t, u, d):
    """The ring he means, and the ring there is."""
    tt = t + T('s_want'); above(c, 128, t, 1); k = popk(tt, A(threat, 'ring') + .05); tag(c, 'THIS ONE', 540, 300, 140, k, CREAM, NAVY, -.03); arrow(c, 540, 400, 90, 60, CREAM, math.pi / 2) if k else None
def s_abuse(c, t, u, d):
    sheet(c, SKY2, 'dots'); P = ((280, 420, 210, 105, '#@!', -1), (790, 520, 200, 100, '?!#', 1), (330, 760, 190, 95, '!!!', -1), (770, 860, 220, 110, '%&#!', 1)); [bubble(c, x, y + 8 * math.sin(t * 9 + i), w, h, s, popk(t, .08 + .16 * i), WHITE if i % 2 else CREAM, RED if i % 2 else NAVY, side) for i, (x, y, w, h, s, side) in enumerate(P)]; rows(c, 1190, 3, t, .72, 7, 90, gap=150); mob(c, t, .45, 6)
def s_inside(c, t, u, d):
    """He paid for his seat."""
    sheet(c, SKYB, 'dots'); [line(c, [(x, 200), (x + (540 - x) * -.1, 1090)], 12, WOOD2) for x in (200, 880)]; gent(c, 430, 1690, 1080, 1, look=(.9, .1), brow=1, mouth='talk' if int(t * 10) % 2 else 'gasp', armR=(118 + 12 * math.sin(t * 12), 30), armL=(20, 60)); cox(c, 860, 1700, 980, look=(-.8, 0), brow=-1, mouth='frown', armL=(12, 10), armR=(12, 10)); wicker(c, 430, 1210, 3.7); tag(c, 'PASSENGER', 380, 420, 104, popk(t, .3), CREAM, NAVY, -.03)
def s_gas(c, t, u, d):
    """Pffff."""
    tt = t + T('s_gas'); q = ease(clamp((tt - A(threat, 'lets') - .05) / 1.25)); sky(c, SKY2, False, t); ground(c, 1190); balloon(c, 540, 1100, 1.08, t * (1 + 2 * q), air=1 - .93 * q, car=False, lean=.10 * math.sin(q * 5)); r = random.Random(2)
    if 0 < q: [disc(c, 540 + 60 * math.sin(i) + 220 * math.sin(i * 2.3) * z, lerp(300, 1000, q) - 420 * z, 26 + 60 * z, WHITE, 11, sh=.4 * (1 - z), sd=i) for i in range(9) for z in (((tt * 1.3 + i * .37) % 1),) if z < .85]
    rows(c, 1290, 2, 0, .7, 3, 90, gap=150); mob(c, t * .3, .4, 12)
def s_rip(c, t, u, d):
    """Everybody pulls."""
    sheet(c, GRASS, 'salt'); a = 10 * math.sin(t * 16); q = clamp(t / d); [cut(c, [(540 + s * (30 + 170 * q), 480), (540 + s * (460 + a), 420 + 30 * s), (540 + s * (470 + a), 960), (540 + s * (60 + 190 * q), 1010), (540 + s * (20 + 150 * q), 850), (540 + s * (90 + 170 * q), 740), (540 + s * (24 + 150 * q), 610)], col, sh=1.5, sd=2) for s, col in ((-1, RED), (1, CREAM))]
    for i, (x, y, g) in enumerate(((70, 520, 0), (60, 860, .3), (1010, 520, math.pi), (1020, 860, math.pi - .3))): hx = x + (130 if x < 540 else -130) + (a if x < 540 else -a) * (-1 if x < 540 else -1); strip(c, x + (-140 if x < 540 else 140), y + 130, hx, y + 10, 110, (TEAL, WOOD, PLUM, BLUE)[i], 90, sh=1.2, sd=i); disc(c, hx, y, 62, SKINS[i], 12, sh=.9)
    [fist(c, 330 + 420 * i, 1350, 1.05, i + 1, rag=(NAVY, RED)[i], t=t) for i in range(2)]; mob(c, t, .3, 10)
def s_sell(c, t, u, d):
    """Souvenirs."""
    sheet(c, TEAL, 'dots'); [strip(c, 170 + 0 * i, 330, 170, 1300, 24, WOOD2, sh=.8) for i in (0,)]; strip(c, 910, 330, 910, 1300, 24, WOOD2, sh=.8); cut(c, [(100, 420), (150, 290), (930, 290), (980, 420)], RED2, sh=1.4, sd=2, tex='lines'); label(c, 'BITS OF BALLOON', 540, 366, 92, CREAM, NAVY, 0); line(c, [(170, 530), (540, 566), (910, 530)], 7, WOOD2); [(cut(c, [(x - 62, y), (x + 60, y - 6), (x + 50 + 6 * math.sin(t * 5 + i), y + 130), (x - 4, y + 160), (x - 58, y + 116)], col, sh=1, sd=i), tagp(c, x + 26, y + 150, i)) for i, (x, y, col) in enumerate(((270, 545, RED), (450, 560, CREAM), (630, 560, NAVY), (810, 545, RED)))]; gent(c, 540, 1680, 960, 2, look=(0, .1), mouth='grin', armL=(60, 30), armR=(60, 30)); slab(c, 90, 1230, 990, 1330, WOOD, sh=1.4, sd=5, tex='lines')
def tagp(c, x, y, i): c.save(); c.translate(x, y); c.rotate((-.2, .15, -.1, .2)[i % 4]); cut(c, [(-38, 0), (-20, -24), (44, -24), (44, 24), (-20, 24)], GOLD, sh=.8, sd=i); ink(c, 'BIT', 14, 14, 36, NAVY); c.restore()
def s_burn(c, t, u, d):
    sheet(c, DUSK, 'dots'); ground(c, 1190, GRASS2); [flame(c, 330 + 140 * i, 1130, 1.9, t, i + 7) for i in range(4)]; wicker(c, 540, 900, 2.5); [flame(c, 300 + 120 * i, 1225, .85 + .25 * (i % 2), t, i) for i in range(5)]; hoop(c, 540, 850, 215, 40, 22); r = random.Random(1); [dot(c, 540 + 300 * math.sin(i * 1.7) + 20 * math.sin(t * 6 + i), 1000 - ((t * 260 + i * 97) % 700), 7, GOLD) for i in range(14)]; mob(c, t, .16, 1)
def s_hurt(c, t, u, d):
    """Nothing to laugh about here: an empty field."""
    sheet(c, DUSK, 'dots'); disc(c, 540, 1010, 150, DUSK2, 26, sh=.2); ridge(c, 1000, shade(GRASS2, .35), 10, 600, 2, sd=4); slab(c, -60, 1090, W + 60, H + 60, shade(GRASS2, .22), sh=.3, sd=5, tex='salt'); [strip(c, *p, 30, shade(WOOD, .25), sh=.6, sd=i) for i, p in enumerate(((160, 1290, 420, 1240), (700, 1190, 930, 1250), (560, 1340, 800, 1330)))]; [strip(c, x, 1190, x + a, 1010, 30, shade(WOOD, .3), sh=.5) for x, a in ((250, 60), (830, -30))]; cut(c, [(470, 1220), (560, 1190), (620, 1230), (540, 1262)], shade(RED, .3), sh=.5, sd=7)
def s_cap(c, t, u, d):
    """Out, with an escort."""
    tt = t + T('s_cap'); x = 60 * t; sheet(c, DUSK2, 'dots'); slab(c, 560, 520, 1100, 1190, STONE, sh=1.2, sd=2); [slab(c, a, 620, a + 90, 800, GOLD, sh=.2, sd=3) for a in (620, 780, 940)]; slab(c, 760, 900, 900, 1190, WOOD2, sh=.5, sd=4); ground(c, 1185, GRASS2); w = math.sin(t * 9); cox(c, 600 + x, 1400, 740, False, look=(-.7, .1), mouth='frown', brow=-1, walk=w, armL=(20, 10), armR=(20, 10)); bobby(c, 370 + x, 1410, 780, 0, look=(.6, 0), mouth='flat', walk=-w, armR=(74, 6), armL=(20, 10)); k = A(shreds, 'cap') - .5; c.save(); c.translate(190, 1350); c.rotate(-.12); cut(c, [(-80, 0), (-72, -46), (-20, -74), (40, -70), (78, -44), (80, 0)], NAVY, sh=1, sd=6); cut(c, [(40, -10), (140, 4), (134, 22), (30, 12)], shade(NAVY, .3), sh=.6, sd=7); slab(c, -80, -16, 80, 0, GOLD, sh=0, sd=8); c.restore(); mob(c, t, 0, 7, 90)
def s_hall(c, t, u, d):
    """The town talks it over."""
    sheet(c, PLUM, 'lines'); [cut(c, [(x - 90, 860), (x - 90, 470), (x, 370), (x + 90, 470), (x + 90, 860)], SKYB, sh=.3, sd=2) for x in (220, 860)]; [line(c, [(x, 380), (x, 860)], 9, PLUM2) for x in (220, 860)]; slab(c, 300, 1000, 780, 1240, WOOD, sh=1.2, sd=3); gent(c, 540, 1500, 900, 1, look=(.2, 0), mouth='talk' if int(t * 9) % 2 else 'flat', armR=(120, 30), armL=(30, 50)); slab(c, 300, 1060, 780, 1330, WOOD, sh=1.2, sd=4, tex='lines'); label(c, 'TOWN HALL', 540, 1180, 100, CREAM, NAVY, 0); [back(c, 100 + 175 * i, 1640 + 20 * (i % 2), 1.35, i + 2, 0) for i in range(6)]
def s_fools(c, t, u, d):
    """Two hats to choose from."""
    tt = t + T('s_fools'); sheet(c, STRAW, 'dots'); a, b = popk(tt, A(town, 'felons') - .1), popk(tt, A(town, 'fools') - .1); slab(c, -60, 1130, W + 60, H + 60, WOOD, sh=1, sd=3, tex='lines'); [(strip(c, x, 1130, x, 860, 30, WOOD2, sh=.7), disc(c, x, 850, 66, WOOD, 14, sh=.7)) for x in (300, 780)]
    [ink(c, '?', x, 760 + 8 * math.sin(t * 6 + x), 170, WOOD2) for x, q in ((300, a), (780, b)) if not q]
    if a: cut(c, [(180, 850), (186, 740), (240, 690), (360, 690), (414, 740), (420, 850)], CREAM, sh=1.1, sd=4); [slab(c, 184, y, 416, y + 26, GREY2, sh=0, sd=5) for y in (726, 780, 830)]; tag(c, 'FELONS', 300, 560, 120, a, CREAM, NAVY, -.03)
    if b: cut(c, [(664, 850), (650, 760), (560, 740 + 8 * math.sin(t * 8)), (590, 640), (700, 640), (780, 720), (860, 640), (970, 640), (1000, 740 - 8 * math.sin(t * 8)), (910, 760), (896, 850)], RED, sh=1.1, sd=6); cut(c, [(780, 720), (860, 640), (970, 640), (1000, 740 - 8 * math.sin(t * 8)), (910, 760), (896, 850), (780, 850)], GOLD, sh=.1, sd=7); [disc(c, x, y, 24, GOLD, 11, sh=.7) for x, y in ((562, 748 + 8 * math.sin(t * 8)), (1000, 748 - 8 * math.sin(t * 8)))]; tag(c, 'FOOLS', 780, 530, 120, b, CREAM, RED, .03)
    if a and tt > A(town, 'fools') + .25: k = popk(tt, A(town, 'fools') + .25); c.save(); c.translate(300, 1210); c.scale(k, k); line(c, [(-50, 0), (-10, 40), (70, -60)], 26, CREAM); c.restore()
def s_collect(c, t, u, d):
    """The hats are good for something after all."""
    sheet(c, GRASS3, 'dots'); rows(c, 620, 2, t, .8, 5, 110, gap=170); slab(c, -60, 800, W + 60, H + 60, GRASS2, sh=.6, sd=2)
    for i in range(9): z = (t * 1.1 + i * .23) % 1; x = 540 + 200 * math.sin(i * 2.4); disc(c, lerp(x * 1.2 - 108, x, z), lerp(420, 930, z * z), 36, GOLD, 13, ry=36 * abs(math.cos(t * 9 + i)) + 6, sh=.8, sd=i) if t > .1 else None
    slab(c, 210, 880, 870, 946, COAL, sh=1.4, sd=3); disc(c, 540, 912, 250, shade(COAL, .5), 24, ry=26, sh=0); cut(c, [(290, 930), (790, 930), (760, 1310), (320, 1310)], COAL, sh=1.6, sd=4); slab(c, 292, 950, 788, 1020, RED2, sh=0, sd=5); label(c, 'FOR COXWELL', 540, 1120, 74, CREAM, NAVY, -.03); [strip(c, 540 + a * 560, 1440, 540 + a * 262, 1290, 130, (TEAL, PLUM)[a > 0], 110, sh=1.2) for a in (-1, 1)]; [disc(c, 540 + a * 246, 1280, 66, SKINS[1 if a < 0 else 0], 12, sh=.9) for a in (-1, 1)]
def s_where(c, t, u, d): above(c, 128, t, 1); tag(c, '?', 540, 800, 330, popk(t, .12), CREAM, NAVY, .05 * math.sin(t * 5))
def s_hoop(c, t, u, d):
    """The one thing that would not burn."""
    sheet(c, PLUM2, 'dots'); slab(c, -60, 1130, W + 60, H + 60, shade(GRASS2, .4), sh=.5, sd=2); [disc(c, 540 + 330 * math.sin(i * 1.9), 1180 + 24 * math.cos(i * 2.7), 46, (COAL, GREY2)[i % 2], 10, ry=30, sh=.5, sd=i) for i in range(15)]; [flame(c, 330 + 210 * i, 1190, .75, t, i) for i in range(3)]; c.save(); c.translate(540, 820); c.rotate(.04 * math.sin(t * 3)); hoop(c, 0, 0, 270, 270, 46); [box(c, 292 * math.cos(a) * .92, 292 * math.sin(a) * .92, 34, 62, WOOD2, a, sh=.4) for a in (.4, 1.97, 3.54, 5.11)]; c.restore(); [line(c, [(540 + 330 * math.cos(a), 820 + 330 * math.sin(a)), (540 + 390 * math.cos(a), 820 + 390 * math.sin(a))], 12, GOLD) for i in range(12) for a in (i * .524 + .2 * math.floor(t * 3),)]
def s_parade(c, t, u, d):
    """At last: a ring, and all the room in the world."""
    tt = t + T('s_parade'); sky(c, SKYB, True, t)
    for i, (x, w, h, col) in enumerate(((60, 260, 640, RED2), (1020, 260, 700, TEAL), (270, 200, 520, STONE), (815, 210, 560, OCHRE))): slab(c, x - w / 2, 1000 - h, x + w / 2, 1010, col, sh=1, sd=i); cut(c, [(x - w / 2 - 14, 1004 - h), (x, 900 - h), (x + w / 2 + 14, 1004 - h)], shade(col, .35), sh=.8, sd=i + 4); [slab(c, x + a - 24, 1070 - h + 130 * j, x + a + 24, 1140 - h + 130 * j, CREAM, sh=.2, sd=6) for a in (-w * .24, w * .24) for j in range(3)]
    slab(c, -60, 1000, W + 60, H + 60, STONE2, sh=.6, sd=9); k = ease(clamp(u * 1.4)); b = 10 * abs(math.sin(t * 7)); w = math.sin(t * 7); r = ease(clamp((tt - A(end, 'expect') + .1) / .7)); s = lerp(.86, 1.0, k); H_ = [doll(c, 540 + a * 290 * s, 1400 - b, 640 * s, skin=SKINS[kk], coat=cc, legs=GREY2, hair='short', haircol=COAL, hat='flat', hatcol=WOOD2, mouth='grin', look=(-.5 * a, -.6), walk=w * a, armL=(150, 14) if a > 0 else (24, 20), armR=(150, 14) if a < 0 else (24, 20)) for a, kk, cc in ((-1, 0, PLUM), (1, 2, BLUE))]; (x0, y0), (x1, y1) = H_[0][1], H_[1][0]; rr = 235 * s; hoop(c, 540, y0 - math.sqrt(max(0, rr * rr - (540 - x0) ** 2)) * .95, rr, rr, 40); [disc(c, x, y, 32, SKINS[kk], 10, sh=.7) for x, y, kk in ((x0, y0, 0), (x1, y1, 2))]
    for i, (dx, y, z) in enumerate(((420, 1130, .8), (480, 1240, 1.0), (440, 1370, 1.15), (490, 1500, 1.3))): [back(c, 540 + a * (dx + 40 + 130 * r), y + 60, z, i * 2 + (a > 0) + 3, t) for a in (-1, 1)]
    [back(c, x + (-1 if x < 540 else 1) * 160 * r, 1800 + 130 * r, 1.7, i, t) for i, x in enumerate((40, 240, 440, 640, 840, 1040))]
SHOTS = [(0, s_wait), (A(hook, 'it') - .10, s_stuck), (A(hook, 'so') - .10, s_tore), (ring.t0 - .06, s_place), (A(ring, 'henry') - .08, s_cox), (A(ring, 'a') - .10, s_ring), (A(ring, 'to') - .10, s_eight), (early.t0 - .06, s_poster), (A(early, 'the') - .10, s_break), (small.t0 - .06, s_gent), (A(small, "it's") - .10, s_pinch), (A(small, 'in') - .10, s_ninety), (A(small, 'but') - .10, s_poke),
         (basket.t0 - .06, s_notes), (A(basket, 'nobody') - .08, s_nobody), (A(basket, 'passengers') - .10, s_jump), (threat.t0 - .06, s_threat), (A(threat, 'give') - .10, s_want), (A(threat, 'he', 1) - .10, s_abuse), (A(threat, 'some') - .08, s_inside), (A(threat, 'he', 2) - .12, s_gas), (shreds.t0 - .06, s_rip), (A(shreds, 'sell') - .08, s_sell), (A(shreds, 'and') - .08, s_burn), (A(shreds, 'people') - .10, s_hurt), (A(shreds, 'coxwell') - .10, s_cap),
         (town.t0 - .06, s_hall), (A(town, 'leicester') - .08, s_fools), (A(town, 'they') - .10, s_collect), (end.t0 - .06, s_where), (A(end, 'the', 1) - .12, s_hoop), (A(end, 'so') - .12, s_parade)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_place=(1, 0), s_poster=(-1, 0), s_gent=(1, 0), s_nobody=(-1, 0), s_threat=(0, -1), s_sell=(1, 0), s_hall=(1, 0), s_where=(0, -1)), frame=dict(col=PLUM2, inner=CREAM, kind='cut', w=44))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd11.jpg', 8 if len(ids) * len(w) > 8 else 4, .24 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
