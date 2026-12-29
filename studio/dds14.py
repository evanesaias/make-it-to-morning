"""Dusty Disasters DS14: the "Battle of Los Angeles", 1942, from the side of the balloon. The city, the guns and the officers are down there; the balloon goes on with its job. The frame is a wind chart: little arrows that show which way the wind blows, whatever happens.
python3 dds14.py sheet all | sheet 3,4 .2,.6 | render out.mp4 [t0 t1] | info"""
import sys
import dd_kit as K
from dd_kit import *
G = .06
PLAN = [('hook', 0, .24), ('job', G, .20), ('fear', G, .22), ('fire', G, .20), ('count', G, .22), ('call', G, .30), ('down', G, .34), ('end', G, .80)]
L, TOTAL = timeline('dds14', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
hook, job, fear, fire, count, call, down, end = [L[k] for k, _, _ in PLAN]
def A(o, w, n=0): return [a for q, a, _ in o.words if q.lower().strip('.,!?') == w.lower()][n]
SKY, SKY2, SKY3, BEAM, SILV, SILV2, SILV3, FLAME, FLAME2, GLASS, SMOKE, SMOKE2, SMOKE3, SEA, SEA2, LAND, LAND2, BLOCK, BLOCK2, OLIVE, OLIVE2, OLIVE3, COAL, RED, RED2, TEAL, TEAL2, SAND_, PEACH, ROSE, WOOD, WOOD2, STONE, BLUE = [rgb(x) for x in ('4B3A6B', '3A2C57', '66528C', 'F6E7A6', 'E9EDF1', 'BFC7D0', '98A2AF', 'FFB53A', 'FFE79A', 'D8ECEA', 'D9CFC8', 'B8ABA8', '94868A', '2D5E73', '3E788C', '7C6A72', '655561', '574A63', '8A7683', '7D8250', '5C6139', '9AA06B', '25222E', 'D1432F', '962C22', '3F8C86', '2A625F', 'E9C98B', 'F4B183', 'D9848A', 'A9713F', '744A28', 'E8DCC4', '35609B')]
def popk(t, a, d=.22, k=1.8): return max(.06, out_back(clamp((t - a) / d), k)) if t >= a else 0
def dot(c, *a, **k): c.new_path(); K.dot(c, *a, **k)
def tag(c, s, x, y, size, k=1, paper=CREAM, col=NAVY, rot=0, **o):
    if k: c.save(); c.translate(x, y); c.scale(k, k); label(c, s, 0, 0, size, paper, col, rot, **o); c.restore()
def shake(c, t, hits, g=12):
    z = sum(math.exp(-(t - h) * 7) for h in hits if t >= h); c.translate(g * z * math.sin(t * 61), g * z * math.cos(t * 47))
# ---------- the frame: which way the wind blows ----------
_stage = K.stage
def stage_wind(c, **k):
    _stage(c, **k); t = K._now[0] / STEP
    P = [(70 + 94 * i, 23) for i in range(11)] + [(W - 23, 130 + 104 * i) for i in range(17)] + [(W - 70 - 94 * i, H - 23) for i in range(11)] + [(23, H - 130 - 104 * i) for i in range(17)]
    for i, (x, y) in enumerate(P): c.save(); c.translate(x, y); c.rotate(-.42 + .16 * math.sin(t * 1.7 + (x + y) * .004)); cut(c, [(-20, -3), (4, -3), (4, -10), (21, 0), (4, 10), (4, 3), (-20, 3)], BEAM, sh=.4, jit=.4, sd=i % 5); c.restore()
K.stage = stage_wind
# ---------- the balloon ----------
def balloon(c, x, y, s, t=0, sway=1.0, lit=1, glow=1):
    """Four feet of silver, a string, and a candle in a highball glass."""
    a = .10 * math.sin(t * 1.9) * sway; c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    cut(c, [(120 * math.sin(q) * (1 - .10 * max(0, -math.cos(q))), -128 * math.cos(q)) for q in [i * 2 * math.pi / 22 for i in range(22)]], SILV, sh=1.5, sd=3, jit=1.5); cut(c, [(-20, 122), (20, 122), (30, 152), (-30, 152)], SILV2, sh=.4, sd=4)
    cut(c, [(18, -118), (70, -92), (106, -30), (106, 26), (76, 80), (22, 116), (56, 60), (70, 0), (56, -66)], SILV2, sh=0, sd=5, edge=0, jit=1); cut(c, [(-66, -72), (-38, -92), (-30, -78), (-56, -44)], WHITE, sh=0, sd=6, edge=0, jit=1)
    c.save(); c.translate(0, 150); c.rotate(-a * 1.8 + .05 * math.sin(t * 2.7)); line(c, [(0, 0), (0, 120)], 4, CREAM); line(c, [(0, 120), (-34, 158)], 4, CREAM); line(c, [(0, 120), (34, 158)], 4, CREAM)
    f = .10 * math.sin(t * 21)
    for r_, al in ((104, .16), (72, .22)) if lit and glow else (): c.new_path(); [c.line_to(math.cos(q * .3491) * r_ * (1 + .05 * (q % 2)), 200 + math.sin(q * .3491) * r_ * (1 + .05 * (q % 2))) for q in range(18)]; c.close_path(); c.set_source_rgba(*FLAME, al); c.fill()
    cut(c, [(-40, 156), (40, 156), (33, 262), (-33, 262)], GLASS, sh=.7, sd=7, jit=1); slab(c, -14, 208, 14, 258, WHITE, sh=.2, sd=8)
    if lit: cut(c, [(-13, 206), (0 + 60 * f, 166), (13, 206), (0, 214)], FLAME, sh=0, sd=9, jit=.5); cut(c, [(-6, 206), (0 + 40 * f, 184), (6, 206)], FLAME2, sh=0, sd=10, jit=.3)
    c.restore(); c.restore()
def burst(c, x, y, s, t, seed=0):
    """A shell goes off: a star of paper, then smoke that stays."""
    if t < 0: return
    if t < .26: k = out_cubic(t / .2); cut(c, [(x + math.cos(i * math.pi / 9) * s * k * (150 if i % 2 == 0 else 66), y + math.sin(i * math.pi / 9) * s * k * (150 if i % 2 == 0 else 66)) for i in range(18)], FLAME, sh=.8, sd=seed); cut(c, [(x + math.cos(i * math.pi / 7 + .2) * s * k * (84 if i % 2 == 0 else 36), y + math.sin(i * math.pi / 7 + .2) * s * k * (84 if i % 2 == 0 else 36)) for i in range(14)], FLAME2, sh=0, sd=seed + 1)
    if t > .12: q = ease((t - .12) / .5); w = 26 * t; puff(c, x + w, y - w * .4, s * (.42 + .32 * q), (SMOKE, SMOKE2)[seed % 2], seed)
def puff(c, x, y, s, col, sd=0): cut(c, [(x + math.cos(i * .571) * s * 150 * (1 + .16 * math.sin(i * 2.4 + sd)), y + math.sin(i * .571) * s * 104 * (1 + .16 * math.cos(i * 1.9 + sd))) for i in range(11)], col, sh=.9, smooth=True, sd=sd)
def shell(c, x, y, s, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-17, 60), (-17, -20), (-10, -48), (0, -66), (10, -48), (17, -20), (17, 60)], rgb('C98A1F'), sh=.6, sd=2, jit=.6); slab(c, -18, 26, 18, 36, RED2, sh=0, sd=3); c.restore()
# ---------- far below ----------
def city(c, y0=1000, t=0, dark=True, sd=3, drift=0):
    """Los Angeles from the air: blocks without a light, and the coast."""
    r = random.Random(sd); slab(c, -60, y0, W + 60, H + 60, LAND2 if dark else LAND, sh=1, sd=2)
    for j in range(8):
        v = (j / 8) ** 1.5; y = y0 + 20 + v * (H - y0); h = 26 + 92 * v
        for i in range(-1, 9): x = (i - 3.5) * (120 + 130 * v) + 540 - drift * (40 + 90 * v) * t + (40 if j % 2 else 0); w = (84 + 96 * v) * r.uniform(.7, 1); q = h * r.uniform(.5, 1); slab(c, x, y - q * .5, x + w, y + q * .8, (BLOCK, BLOCK2, SKY2, LAND)[r.randrange(4)], sh=.4, sd=i + j * 9)
def beams(c, spots, x, y, a=.34):
    """Searchlights. They all meet in x, y."""
    for i, (bx, by) in enumerate(spots): q = math.atan2(y - by, x - bx); n = (-math.sin(q), math.cos(q)); e = (x + math.cos(q) * 420, y + math.sin(q) * 420); c.new_path(); c.move_to(bx - n[0] * 12, by - n[1] * 12); c.line_to(e[0] - n[0] * 100, e[1] - n[1] * 100); c.line_to(e[0] + n[0] * 100, e[1] + n[1] * 100); c.line_to(bx + n[0] * 12, by + n[1] * 12); c.close_path(); c.set_source_rgba(*BEAM, a); c.fill()
def stars(c, t, n=16, seed=3, y1=900):
    r = random.Random(seed)
    for i in range(n): x, y, s = r.uniform(70, W - 70), r.uniform(80, y1), r.uniform(5, 10) * (1 + .25 * math.sin(t * 3 + i)); cut(c, [(x - s, y), (x, y - s), (x + s, y), (x, y + s)], CREAM, sh=.3, jit=.3, sd=i)
def night(c, t, seed=3, y1=900, tex=None): sheet(c, SKY, tex); stars(c, t, 16, seed, y1)
def helmet(c, x, y, q, col=OLIVE): cut(c, [(x - 112 * q, y - 54 * q), (x - 92 * q, y - 104 * q), (x - 44 * q, y - 134 * q), (x + 44 * q, y - 134 * q), (x + 92 * q, y - 104 * q), (x + 112 * q, y - 54 * q)], col, sh=.7, sd=3); slab(c, x - 124 * q, y - 64 * q, x + 124 * q, y - 46 * q, shade(col, .14), sh=.4, sd=4)
def soldier(c, x, y, s, k=0, tin=True, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(0, 1, 4, 3)[k % 4]], coat=OLIVE, legs=OLIVE2, shirt=OLIVE3, hair='short', haircol=(BROWN, COAL, rgb('B9763A'), COAL)[k % 4], **f); helmet(c, x, y - 790 * s / 1000, 1.18 * s / 1000) if tin else None; return h
def officer(c, x, y, s, col=OLIVE, k=0, cap=None, **f):
    f.setdefault('mouth', 'flat'); h = doll(c, x, y, s, skin=SKINS[(0, 4)[k % 2]], coat=col, legs=shade(col, .25), tie=shade(col, .4), shirt=CREAM, hair='rim', haircol=(rgb('9A9A98'), BROWN)[k % 2], **f); q = 1.18 * s / 1000; fy = y - 790 * s / 1000; cap = cap or col; cut(c, [(x - 118 * q, fy - 110 * q), (x - 60 * q, fy - 160 * q), (x + 60 * q, fy - 160 * q), (x + 118 * q, fy - 110 * q), (x + 84 * q, fy - 66 * q), (x - 84 * q, fy - 66 * q)], cap, sh=.7, sd=3); cut(c, [(x - 86 * q, fy - 74 * q), (x + 86 * q, fy - 74 * q), (x + 60 * q, fy - 44 * q), (x - 60 * q, fy - 44 * q)], COAL, sh=.4, sd=4); disc(c, x, fy - 112 * q, 16 * q, MUST, 9, sh=.2); return h
def gun(c, x, y, s, ang=-1.1, kick=0):
    """A three-inch gun. ang: where it points."""
    c.save(); c.translate(x, y); c.scale(s, s); [strip(c, 0, -60, a, 0, 34, OLIVE2, sh=.7) for a in (-190, 190)]; strip(c, 0, 0, 0, -170, 70, OLIVE, 54, sh=.8); ca, sa = math.cos(ang), math.sin(ang); b = -34 * kick; strip(c, -90 * ca + b * ca, -190 - 90 * sa + b * sa, 420 * ca + b * ca, -190 + 420 * sa + b * sa, 58, OLIVE3, 34, sh=1); strip(c, -60 * ca, -176 - 60 * sa, 170 * ca, -176 + 170 * sa, 82, OLIVE, 72, sh=.8); disc(c, 0, -176, 44, OLIVE2, 14, sh=.6); pin(c, 0, -176, 13); c.restore(); return x + s * 430 * ca, y + s * (-190 + 430 * sa)
def theo(c, x, y, s, ang=-.7):
    """The little telescope that follows the balloon."""
    c.save(); c.translate(x, y); c.scale(s, s); [strip(c, 0, -330, a, 0, 22, WOOD, sh=.6) for a in (-110, 0, 110)]; slab(c, -44, -372, 44, -326, COAL, sh=.6, sd=2); c.translate(0, -400); c.rotate(ang); slab(c, -90, -30, 110, 30, GLASS if False else SILV3, sh=.9, sd=3); slab(c, 104, -40, 140, 40, COAL, sh=.5, sd=4); slab(c, -116, -18, -84, 18, COAL, sh=.4, sd=5); c.restore()
def plane(c, x, y, s, rot=0, col=SMOKE):
    """A plane from below, torn out of smoke."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); cut(c, [(-130, -14), (20, -20), (60, -150), (100, -150), (92, -18), (140, -8), (158, 0), (140, 8), (92, 18), (100, 150), (60, 150), (20, 20), (-90, 14), (-112, 56), (-138, 56), (-134, 0), (-138, -56), (-112, -56)], col, sh=1, sd=4, jit=3); c.restore()
def house(c, x, y, s, col=STONE, roof=RED2): c.save(); c.translate(x, y); c.scale(s, s); slab(c, -260, -240, 260, 0, col, sh=1.2, sd=2); cut(c, [(-310, -230), (-220, -350), (220, -350), (310, -230)], roof, sh=1, sd=3, tex='lines'); slab(c, -40, -170, 40, 0, TEAL2, sh=.3, sd=4); [slab(c, a - 50, -180, a + 50, -90, SKY2, sh=.2, sd=5) for a in (-150, 150)]; c.restore()
def palm(c, x, y, s, t=0): strip(c, x, y, x + 20 * s, y - 330 * s, 26 * s, WOOD2, 18 * s, sh=.6); [cut(c, [(x + 20 * s, y - 330 * s), (x + 20 * s + math.cos(a) * 80 * s, y - 330 * s + math.sin(a) * 60 * s - 40 * s), (x + 20 * s + math.cos(a) * 170 * s, y - 330 * s + math.sin(a) * 100 * s + 20 * s + 6 * math.sin(t * 3 + a))], TEAL2, sh=.5, sd=i) for i, a in enumerate((-.1, -.8, -1.6, -2.4, -3.1, 2.7, .4))]
HITS = [round((.95 + .34 * i + .10 * math.sin(i * 5)) * 12) / 12 for i in range(60)]
SPOTS = [(360, 560), (760, 480), (300, 930), (820, 900), (590, 290), (200, 730), (900, 690), (450, 1090), (690, 1130), (240, 380), (850, 330)]
def flak(c, t, t0, n, s=1.0, seed=0, keep=2.2, every=.30, avoid=None):
    """n bursts, one after the other, round about the middle and never on it."""
    for i in range(n):
        a = t0 + every * i; x, y = SPOTS[(i * 4 + seed) % len(SPOTS)]
        if avoid and math.hypot(x - avoid[0], y - avoid[1]) < 330: continue
        if a <= t < a + keep: burst(c, x, y, s * (.8 + .3 * ((i * 7) % 3) / 2), t - a, i + seed)
# ---------- the shots ----------
def s_open(c, t, u, d):
    """The odd thing first: a candle under fire."""
    night(c, t, 3); city(c, 1190, t); c.save(); shake(c, t, [.2 + .3 * i for i in range(14)], 7); beams(c, ((-40, 1300), (300, 1900), (800, 1900), (1130, 1350)), 540 + 40 * math.sin(t * 2.1), 640); flak(c, t, -.9, 16, .95, 0); balloon(c, 540, 600 + 14 * math.sin(t * 1.4), 1.35, t); c.restore()
def s_candle(c, t, u, d):
    """The glass, close."""
    night(c, t, 4, 1300); c.save(); shake(c, t, [.15, .5, .85, 1.2], 8); flak(c, t, -1.2, 9, 1.0, 5); a = .05 * math.sin(t * 2.4); c.translate(540, -200); c.rotate(a); c.translate(-540, 200); balloon(c, 540, -330, 3.6, t, 0); c.restore()
def s_own(c, t, u, d):
    """On the glass it says whose."""
    tt = t + T('s_own'); night(c, t, 5); balloon(c, 540, 400, 2.1, t, .5); k = popk(tt, A(hook, 'own') - .06); tag(c, 'PROPERTY OF U.S. ARMY', 540, 430, 84, k, CREAM, OLIVE2, -.03, sh=1.3)
def s_crew(c, t, u, d):
    """Up it goes, six times... four times a day."""
    night(c, t, 7, 700); ridge(c, 1190, LAND2, 12, 600, 1, sd=3); palm(c, 120, 1240, 1.3, t); palm(c, 1000, 1230, 1.1, t); q = ease(clamp((t - .5) / (d - .3))); h = soldier(c, 330, 1640, 940, 0, look=(.5, -1), armR=(150, 10), mouth='smile'); balloon(c, 560 + 60 * q, lerp(640, 300, q), .95, t); soldier(c, 850, 1640, 900, 2, look=(-.5, -1), armL=(96, 60), mouth='flat')
def s_six(c, t, u, d):
    """One every six hours."""
    tt = t + T('s_six'); sheet(c, STONE, 'grid'); r = 300; disc(c, 540, 760, r * 1.12, OLIVE2, 28, sh=1.6); disc(c, 540, 760, r, CREAM, 28, sh=.2); [line(c, [(540 + r * .84 * math.sin(a), 760 - r * .84 * math.cos(a)), (540 + r * .94 * math.sin(a), 760 - r * .94 * math.cos(a))], 12, NAVY) for i in range(12) for a in (i * math.pi / 6,)]; k = clamp(t / (d * .85)); a = 4 * math.pi * k; strip(c, 540, 760, 540 + r * .55 * math.sin(a), 760 - r * .55 * math.cos(a), 30, NAVY, 18, sh=.6); b = a * 12; strip(c, 540, 760, 540 + r * .8 * math.sin(b), 760 - r * .8 * math.cos(b), 18, RED, 10, sh=.6); pin(c, 540, 760, 20)
    for i, (x, y) in enumerate(((230, 330), (850, 330), (230, 1190), (850, 1190))):
        q = clamp((k - .25 * i) / .2); (balloon(c, x, y - 60 - 20 * math.sin(t * 2 + i), .50 * max(.1, out_back(q)), t + i, glow=0) if q > 0 else None)
def s_wind(c, t, u, d):
    """The wind, and somebody who writes it down."""
    night(c, t, 9); [arrow(c, ((x + 420 * t) % 1500) - 200, y, 250, 80, (SILV2, SKY3, SILV3)[i % 3], -.16, sh=.8) for i, (x, y) in enumerate(((100, 330), (700, 500), (300, 720), (1000, 860), (560, 1040), (1250, 260)))]; ridge(c, 1230, LAND2, 12, 600, 1, sd=3); theo(c, 760, 1420, 1.35, -.95 + .05 * math.sin(t * 2)); soldier(c, 420, 1640, 960, 2, look=(.8, -.4), armR=(76, 34)); balloon(c, 850 + 30 * u, 300, .52, t)
def s_aim(c, t, u, d):
    """What it is all for."""
    tt = t + T('s_aim'); night(c, t, 11, 700); ridge(c, 1170, LAND2, 12, 600, 1, sd=3); gun(c, 400, 1360, 1.15, -.98); soldier(c, 800, 1600, 900, 0, look=(-.4, -.8), armL=(120, 20)); [line(c, [(690 + 60 * i, 640 - 90 * i), (716 + 60 * i, 602 - 90 * i)], 12, BEAM) for i in range(5)]; k = popk(tt, A(job, 'miss') - .12); c.save(); c.translate(870, 330); [disc(c, 0, 0, r, cc, 22, sh=.5) for r, cc in ((130, RED), (92, CREAM), (54, RED), (20, CREAM))]; c.restore(); (line(c, [(810, 330), (855, 385), (950, 250)], 26, TEAL) if k else None)
def s_window(c, t, u, d):
    """Nobody is asleep."""
    sheet(c, BLOCK, 'lines'); cur = 18 * math.sin(t * 7)
    for i in range(6):
        x, y = 300 + 480 * (i % 2), 330 + 400 * (i // 2); slab(c, x - 180, y - 150, x + 180, y + 170, STONE, sh=1, sd=i); slab(c, x - 150, y - 124, x + 150, y + 146, SKY2, sh=0, sd=i + 5); p = 12 * math.sin(t * 5 + i * 2); face(c, x + p, y + 46, 82, SKINS[(0, 4, 1, 2, 0, 3)[i]], hair=('short', 'bun', 'curls', 'long', 'rim', 'short')[i], haircol=(BROWN, rgb('9A9A98'), COAL, COAL, rgb('9A9A98'), COAL)[i], mouth=('flat', 'frown', 'o')[i % 3], brow=-1, look=(math.sin(t * 5 + i), -.8)); [slab(c, x + a * 150 - 34, y - 124, x + a * 150 + 34, y + 146, (RED, TEAL, ROSE)[i % 3], sh=.6, sd=i + 9) for a in (-1, 1)]; slab(c, x - 190, y + 146, x + 190, y + 178, STONE, sh=.8, sd=i + 12)
def s_sub(c, t, u, d):
    """Up the coast, two nights before."""
    tt = t + T('s_sub'); sheet(c, SKY3, 'dots'); ridge(c, 760, LAND, 40, 400, 1, sd=3); [(slab(c, x - 70, 690, x + 70, 790, SILV3, sh=.8, sd=i), disc(c, x, 690, 70, SILV2, 14, ry=18, sh=.2)) for i, x in enumerate((640, 820, 980))]; [(strip(c, x - 44, 790, x, 580, 14, WOOD2), strip(c, x + 44, 790, x, 580, 14, WOOD2), strip(c, x - 26, 700, x + 26, 700, 10, WOOD2)) for x in (380, 500)]; slab(c, -60, 800, W + 60, H + 60, SEA, sh=.8, sd=4); b = 8 * math.sin(t * 2.4)
    cut(c, [(-40, 1140 + b), (60, 1076 + b), (680, 1070 + b), (800, 1130 + b), (820, 1220), (-40, 1220)], COAL, sh=1.4, sd=5); slab(c, 220, 930 + b, 420, 1080 + b, COAL, sh=1, sd=6); strip(c, 300, 930 + b, 300, 830 + b, 16, COAL, sh=.4); strip(c, 520, 1070 + b, 520, 1020 + b, 40, SMOKE3, sh=.5); strip(c, 500, 1022 + b, 660, 960 + b, 24, SMOKE3, 18, sh=.6); ridge(c, 1160, SEA2, 16, 260, t * 2, sd=7); ridge(c, 1290, shade(SEA, .2), 18, 340, -t * 2, sd=8); a = A(fear, 'shelled')
    if a <= tt: q = clamp((tt - a) / .45); (shell(c, lerp(660, 900, q), lerp(950, 560, q) - 220 * math.sin(q * math.pi) * .4 + 200 * q * q, .7, 1.0 + q) if q < 1 else burst(c, 900, 700, .8, tt - a - .45, 2)); (cut(c, [(660 + 90 * math.cos(z), 958 + b + 90 * math.sin(z)) if i % 2 else (660 + 40 * math.cos(z), 958 + b + 40 * math.sin(z)) for i in range(12) for z in (i * .5236,)], FLAME, sh=.5, sd=9) if tt - a < .2 else None)
def s_light(c, t, u, d):
    """Very small, very high."""
    tt = t + T('s_light'); night(c, t, 13, 760); balloon(c, 640, 330, .36, t); X0 = ((250, 1, 0), (560, 0, 1), (860, 2, 2))
    slab(c, -60, 1180, W + 60, H + 60, LAND2, sh=.8, sd=3)
    for i, (x, sk, k) in enumerate(X0): p = clamp((t - .15 * i) / .25); doll(c, x, 1560 + 20 * (i % 2), (860, 800, 880)[i], skin=SKINS[sk], coat=(ROSE, TEAL, BLUE)[i], legs=(BLUE, STONE, BROWN)[i], hair=('rim', 'long', 'short')[i], haircol=(rgb('9A9A98'), COAL, COAL)[i], stripe='lines', mouth='gasp', look=((640 - x) / 400, -1), armR=(lerp(12, 156, p), 8) if i < 2 else (12, 20), armL=(lerp(12, 156, p), 8) if i == 2 else (12, 20))
def s_guns(c, t, u, d):
    """Everything goes up."""
    tt = t + T('s_guns'); night(c, t, 15, 500); ridge(c, 1180, LAND2, 12, 600, 1, sd=3); hits = [.05 + .27 * i for i in range(20)]
    for i, (x, s, a) in enumerate(((210, .95, -1.35), (560, 1.1, -1.5), (890, .95, -1.75))):
        k = max([0] + [1 - (t - h) / .16 for j, h in enumerate(hits) if j % 3 == i and 0 <= t - h < .16]); mx, my = gun(c, x, 1360, s, a, k); (cut(c, [(mx + (74 if j % 2 else 30) * math.cos(z), my - 20 + (100 if j % 2 else 40) * math.sin(z)) for j in range(14) for z in (j * .4488,)], FLAME, sh=.5, sd=i) if k > 0 else None)
    for j, h in enumerate(hits):
        q = (t - h) / .8
        if 0 < q < 1: i = j % 3; shell(c, (270, 590, 830)[i] + (60, 10, -40)[i] * q, 880 - 900 * q, .8, (.12, .02, -.1)[i])
    n = int(1440 * clamp((tt - T('s_guns')) / 1.7)); tag(c, f'{n:,}', 540, 330, 260, 1, CREAM, RED, -.02, sh=1.6)
def s_up(c, t, u, d):
    """The same, seen from the balloon: they come up from the dark."""
    city(c, -40, t, drift=.3); [slab(c, a, -40, a + 14, H, LAND2, sh=0, sd=2) for a in ()]; hits = [.0 + .22 * i for i in range(20)]
    for j, h in enumerate(hits):
        q = (t - h + .5) / .7; a = j * 2.4
        if 0 < q < 1: shell(c, 540 + math.cos(a) * 600 * q ** 1.6, 760 + math.sin(a) * 760 * q ** 1.6, .5 + 2.2 * q * q, a + math.pi / 2)
    c.save(); c.translate(540, 740); c.scale(1.25, 1.25); disc(c, 26, 30, 88, FLAME, 16, sh=0); disc(c, 0, 0, 150, SILV, 26, sh=2.4); disc(c, -36, -44, 54, WHITE, 14, sh=0, edge=0); c.restore()
def s_smoke(c, t, u, d):
    """Look at a cloud for long enough."""
    tt = t + T('s_smoke'); night(c, t, 17); city(c, 1240, t); m = ease(clamp((tt - A(fire, 'looked') - .02) / .5)); beams(c, ((-40, 1500), (420, 1900), (1130, 1400)), 560 + 110 * math.sin(t * 1.6), 640, .30)
    for i, (x, y, s) in enumerate(((330, 420, 1.1), (730, 520, 1.3), (430, 760, 1.4), (800, 850, 1.05), (260, 1000, .95))):
        xx = x - 60 + 60 * t; k = clamp(m * 1.6 - .12 * i)
        if k < .5: puff(c, xx, y, s * (1.05 - .5 * k), (SMOKE, SMOKE2)[i % 2], i)
        else: plane(c, xx, y, s * (.45 + .85 * (k - .5) * 1.1), -.16, (SMOKE, SMOKE2)[i % 2])
def s_more(c, t, u, d):
    """Business is good."""
    tt = t + T('s_more'); night(c, t, 19); c.save(); shake(c, t, [.1 + .26 * i for i in range(9)], 10); [plane(c, x + 50 * t, y, s, -.16, SMOKE2) for x, y, s in ((300, 460, .9), (720, 700, 1.05), (330, 960, .85))]; flak(c, t, .0, 9, 1.05, 3, every=.24, avoid=(850, 400)); c.restore(); balloon(c, 850, 300, .50, t); city(c, 1260, t)
def board(c, who, n, t, a, x, col, uni, k, **f):
    sheet(c, col, 'grid'); slab(c, -60, 1300, W + 60, H + 60, shade(col, .3), sh=1, sd=3); officer(c, 540, 1560, 1000, uni, k, **f); label(c, who, 540, 190, 92, NAVY, CREAM, 0); tag(c, n, 540, 395, 190, popk(t, a), CREAM, RED, -.03, sh=1.5)
def s_col(c, t, u, d): tt = t + T('s_col'); board(c, 'A COLONEL', '25 PLANES', tt, A(count, 'twenty') - .05, 540, OLIVE3, OLIVE, 0, mouth='talk' if int(t * 8) % 2 else 'o', look=(.3, -1), armR=(150, -120), armL=(12, 20))
def s_army(c, t, u, d): tt = t + T('s_army'); board(c, 'THE ARMY', '1 TO 5', tt, A(count, 'one') - .05, 540, SAND_, OLIVE2, 1, mouth='flat', look=(math.sin(t * 5), 0), armR=(70, 96), armL=(70, 96))
def s_navy(c, t, u, d): tt = t + T('s_navy'); board(c, 'THE NAVY', '0', tt, A(count, 'none') - .05, 540, ROSE, NAVY, 0, cap=WHITE, mouth='smile', look=(0, 0), armR=(44, -96), armL=(44, -96))
def s_scope(c, t, u, d):
    """Through the little telescope: their own balloon, dancing."""
    sheet(c, COAL, 'dots'); c.save(); c.new_path(); c.arc(540, 740, 420, 0, 7); c.clip(); sheet(c, SKY); stars(c, t, 14, 21, 1100); flak(c, t, -.5, 16, .8, 2, every=.27); balloon(c, 540 + 50 * math.sin(t * 5.1), 640 + 40 * math.sin(t * 7.3), .98, t * 2.6, 2.0); c.restore(); c.new_path(); c.arc(540, 740, 424, 0, 7); c.set_source_rgb(*SILV3); c.set_line_width(30); c.stroke(); [line(c, p, 4, CREAM) for p in ([(130, 740), (950, 740)], [(540, 330), (540, 1150)])]; [line(c, [(540 + 70 * i, 724), (540 + 70 * i, 756)], 4, CREAM) for i in range(-5, 6)]
def phone(c, x, y, s, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); slab(c, -26, -110, 26, 110, COAL, sh=.8, sd=2); [slab(c, -54, a - 34, 30, a + 34, COAL, sh=.6, sd=3) for a in (-100, 100)]; c.restore()
def s_phone(c, t, u, d):
    """That is ours."""
    tt = t + T('s_phone'); night(c, t, 23, 760); ridge(c, 1180, LAND2, 12, 600, 1, sd=3); theo(c, 860, 1420, 1.2, -.9); [burst(c, x, y, .5, t - a, i) for i, (x, y, a) in enumerate(((800, 300, .1), (960, 420, .6), (700, 460, 1.1), (900, 250, 1.6)))]; balloon(c, 850, 340, .34, t * 2, 1.6); h = soldier(c, 400, 1640, 1060, 2, look=(.6, -.6), mouth='talk' if int(t * 9) % 2 else 'o', armL=(38, 128), armR=(118 if tt > A(call, "that's") - .1 else 20, 16), brow=-1); phone(c, 268, 838, .8, .15); k = popk(tt, A(call, "that's") - .05); tag(c, "THAT'S OUR BALLOON", 450, 480, 86, k, CREAM, NAVY, -.03, sh=1.2)
def s_order(c, t, u, d):
    """The answer from headquarters."""
    tt = t + T('s_order'); sheet(c, OLIVE2, 'lines'); slab(c, 90, 200, 990, 1180, OLIVE, sh=1.2, sd=2); disc(c, 540, 1010, 260, COAL, 26, sh=1.4); [disc(c, 540 + 90 * i, 1010 + 78 * j, 17, OLIVE2, 9, sh=0) for i in range(-2, 3) for j in range(-2, 3) if abs(i) + abs(j) < 4]; k = popk(tt, A(call, 'shoot') - .05); q = 10 * math.sin(t * 40) * (tt > A(call, 'the', 2) - .1) * (1 if k < .9 else .4); [line(c, [(540 + a * (300 + 50 * i), 1010 - 80 - 24 * i), (540 + a * (330 + 50 * i) + q * .4, 1010), (540 + a * (300 + 50 * i), 1010 + 80 + 24 * i)], 12, BEAM) for a in (-1, 1) for i in range(2)]; label(c, 'HEADQUARTERS', 540, 215, 84, CREAM, OLIVE2, 0)
    if k: c.save(); c.translate(540 + q * .5, 540); c.scale(k, k); label(c, 'SHOOT IT', 0, -110, 160, RED, CREAM, -.03, sh=1.4); label(c, 'DOWN', 0, 110, 160, RED, CREAM, .02, sh=1.4); c.restore()
def s_none(c, t, u, d):
    """What did not fall."""
    tt = t + T('s_none'); night(c, t, 25, 800); [house(c, x, 1240, s, cc, rr) for x, s, cc, rr in ((260, .75, STONE, RED2), (820, .85, SAND_, TEAL2))]; palm(c, 540, 1250, 1.2, t); slab(c, -60, 1235, W + 60, H + 60, LAND2, sh=.8, sd=3); tag(c, 'BOMBS: 0', 540, 480, 200, popk(tt, A(down, 'no') + .1), CREAM, NAVY, -.02, sh=1.5)
def s_rain(c, t, u, d):
    """What goes up."""
    night(c, t, 27, 800); r = random.Random(5)
    for i in range(20): z = (t * .95 + r.random()) % 1; x = r.uniform(60, 1020); y = lerp(-120, 1180, z); a = r.uniform(0, 6) + t * 7 * (1 if i % 2 else -1); c.save(); c.translate(x, y); c.rotate(a); q = r.uniform(26, 52); cut(c, [(-q, -q * .3), (-q * .2, -q * .7), (q, -q * .1), (q * .5, q * .6), (-q * .6, q * .4)], (rgb('C98A1F'), SMOKE3, COAL)[i % 3], sh=.7, sd=i); c.restore()
    [house(c, x, 1240, s, cc, rr) for x, s, cc, rr in ((260, .75, STONE, RED2), (820, .85, SAND_, TEAL2))]; palm(c, 540, 1250, 1.2, t); slab(c, -60, 1235, W + 60, H + 60, LAND2, sh=.8, sd=3)
def s_drive(c, t, u, d):
    """In the driveway, in the morning light."""
    tt = t + T('s_drive'); sheet(c, PEACH, 'dots'); house(c, 420, 1050, 1.25, STONE, RED2); palm(c, 960, 1080, 1.4, t); slab(c, -60, 1040, W + 60, H + 60, rgb('93A05E'), sh=.8, sd=3); cut(c, [(330, 1042), (640, 1042), (960, H + 60), (60, H + 60)], SILV2, sh=.3, sd=4); disc(c, 510, 1250, 150, LAND, 15, ry=62, sh=.5, sd=5); disc(c, 510, 1256, 104, LAND2, 14, ry=38, sh=0, sd=6); [strip(c, 510 + 130 * math.cos(a), 1250 + 54 * math.sin(a), 510 + 215 * math.cos(a), 1250 + 92 * math.sin(a), 8, SMOKE3, sh=0) for a in (.3, 1.2, 2.2, 3.0, 4.0, 5.2, 5.9)]; shell(c, 510, 1200, 1.7, .22 + math.pi)
def s_bed(c, t, u, d):
    """The bed was empty by then."""
    sheet(c, ROSE, 'dots'); slab(c, -60, 1220, W + 60, H + 60, WOOD, sh=.8, sd=3, tex='lines'); slab(c, 640, 250, 930, 620, STONE, sh=1, sd=4); slab(c, 670, 280, 900, 590, PEACH, sh=0, sd=5); cut(c, [(740, 330), (800, 390), (870, 370), (840, 440), (860, 520), (780, 480), (720, 510), (740, 430), (700, 380)], SKY2, sh=0, sd=6); slab(c, 110, 700, 180, 1290, WOOD2, sh=1, sd=7); slab(c, 900, 900, 960, 1290, WOOD2, sh=1, sd=8); slab(c, 170, 960, 910, 1200, STONE, sh=1, sd=9); cut(c, [(330, 930), (920, 940), (930, 1210), (340, 1220)], TEAL, sh=1, sd=10, tex='grid'); cut(c, [(180, 880), (350, 870), (360, 970), (186, 976)], WHITE, sh=.9, sd=11); cut(c, [(590, 1010), (630, 1050), (690, 1030), (660, 1085), (690, 1130), (630, 1110), (580, 1140), (590, 1080), (550, 1040)], COAL, sh=0, sd=12); cut(c, [(610, 1050), (640, 1040), (660, 1080), (630, 1100), (604, 1086)], rgb('C98A1F'), sh=.6, sd=13)
def s_five(c, t, u, d):
    """No joke here."""
    sheet(c, SKY2); stars(c, t, 14, 29, 700); ridge(c, 900, SKY, 40, 520, 2, sd=3); ridge(c, 1120, LAND2, 16, 700, 1, sd=4); cut(c, [(500, 1124), (580, 1124), (900, H + 60), (180, H + 60)], BLOCK, sh=.3, sd=5, jit=0)
    for i in range(5 if t > .8 else int(t / .16) + 1): x = 220 + 160 * i; f = math.sin(t * 9 + i * 2) * 5; slab(c, x - 20, 1040, x + 20, 1150, CREAM, sh=.8, sd=i); cut(c, [(x - 15, 1034), (x + f, 972), (x + 15, 1034), (x, 1046)], FLAME, sh=0, sd=7, jit=.5); cut(c, [(x - 7, 1034), (x + f * .6, 1000), (x + 7, 1034)], FLAME2, sh=0, sd=8, jit=.3)
def s_and(c, t, u, d):
    """Smoke, and then not only smoke."""
    night(c, t, 31); q = ease(clamp(t / (d * .7))); balloon(c, 540, lerp(900, 620, q), 1.1, t); [puff(c, x + a * 420 * q, y - 30 * q, s, cc, i) for i, (x, y, s, cc, a) in enumerate(((330, 560, 1.7, SMOKE2, -1), (720, 700, 1.8, SMOKE, 1), (420, 900, 1.6, SMOKE, -1), (760, 1010, 1.7, SMOKE2, 1), (520, 420, 1.3, SMOKE3, 1)))]; city(c, 1240, t)
def s_board(c, t, u, d):
    """He asked about sixty people, and remembered this."""
    tt = t + T('s_board'); sheet(c, STONE, 'grid'); slab(c, 160, 250, 920, 800, SKY, sh=1.2, sd=2); balloon(c, 540, 400, .62, t); officer(c, 540, 1660, 960, OLIVE, 1, look=(0, -.8), mouth='flat', armL=(30, 60), armR=(60, 100)); slab(c, -60, 1290, W + 60, H + 60, WOOD, sh=1.2, sd=3, tex='lines'); [(c.save(), c.translate(x, 1250), c.rotate(r), slab(c, -120, -76, 120, 76, CREAM, sh=.9, sd=i), [line(c, [(-90, -40 + 26 * j), (70 - 20 * (j % 2), -40 + 26 * j)], 6, SILV3) for j in range(4)], c.restore()) for i, (x, r) in enumerate(((210, -.06),))]; hourglass(c, 880, 1160, .92, lerp(.3, .6, u))
def s_float(c, t, u, d):
    """Majestically. Safely."""
    tt = t + T('s_float'); sheet(c, PEACH, 'dots'); [cloud(c, x + 24 * t, y, s, CREAM) for x, y, s in ((250, 480, .9), (880, 760, 1.0))]; slab(c, -60, 1100, W + 60, H + 60, SEA2, sh=.6, sd=3); ridge(c, 1170, SEA, 12, 300, t * 1.5, sd=4); balloon(c, lerp(400, 640, u), lerp(720, 520, u), 1.2, t, glow=0)
def s_job(c, t, u, d):
    """Higher than all of it, with the wind."""
    tt = t + T('s_job'); sheet(c, PEACH, 'dots'); [arrow(c, ((x + 300 * t) % 1500) - 200, y, 230, 74, cc, -.16, sh=.8) for x, y, cc in ((60, 300, CREAM), (640, 1090, SAND_), (980, 420, SAND_), (300, 880, CREAM), (1300, 700, CREAM))]; city(c, 1230, t, False); balloon(c, 540 + 20 * math.sin(t), 520 - 20 * u, 1.35, t, glow=0); k = popk(tt, A(end, 'job') - .08); 0
    if k: c.save(); c.translate(800, 760); c.scale(k, k); disc(c, 0, 0, 104, TEAL, 22, sh=1.2); line(c, [(-48, 4), (-12, 42), (54, -40)], 24, CREAM); c.restore()
SHOTS = [(0, s_open), (A(hook, 'with') - .10, s_candle), (A(hook, 'it') - .12, s_own), (job.t0 - .06, s_crew), (A(job, 'every') - .10, s_six), (A(job, 'to', 1) - .10, s_wind), (A(job, 'so') - .10, s_aim), (fear.t0 - .06, s_window), (A(fear, 'that') - .10, s_sub), (A(fear, 'and') - .10, s_light), (fire.t0 - .06, s_guns), (A(fire, 'went') + .02, s_up), (A(fire, 'their') - .10, s_smoke), (A(fire, 'so') - .10, s_more), (count.t0 - .06, s_col), (A(count, 'the') - .10, s_army), (A(count, 'the', 1) - .10, s_navy),
         (call.t0 - .06, s_scope), (A(call, 'so') - .10, s_phone), (A(call, 'the', 2) - .12, s_order), (down.t0 - .06, s_none), (A(down, 'what') - .10, s_rain), (A(down, 'into') - .10, s_drive), (A(down, 'and') - .10, s_bed), (A(down, 'and', 1) - .12, s_five), (end.t0 - .08, s_and), (A(end, 'an') - .10, s_board), (A(end, 'it') - .10, s_float), (A(end, 'it', 1) - .12, s_job)]
_T = {f.__name__: round(a * STEP) / STEP for a, f in SHOTS}
def T(n): return _T[n]
CH = captions(L)
SHOW = Show(SHOTS, TOTAL, CH, slides=dict(s_crew=(0, 1), s_window=(1, 0), s_sub=(-1, 0), s_col=(1, 0), s_army=(1, 0), s_navy=(1, 0), s_none=(0, -1), s_board=(0, 1)), frame=dict(col=TEAL2, inner=SAND_, kind='scallop', w=44))
STARTS, SHOTS, draw = SHOW.STARTS, SHOW.SHOTS, SHOW.draw
if __name__ == '__main__':
    import os; os.makedirs('/tmp/s', exist_ok=True); m = sys.argv[1]
    if m == 'info': print('TOTAL', TOTAL); [print(f'{i:2d} {a:6.2f} {b - a:5.2f} {f.__name__}') for i, ((a, f), b) in enumerate(zip(SHOTS, STARTS[1:]))]
    if m == 'sheet': w = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [.75]; ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(SHOTS)); stills(draw, [STARTS[i] + (STARTS[i + 1] - STARTS[i]) * q for i in ids for q in w], '/tmp/s/dd14.jpg', 7 if len(ids) * len(w) > 8 else 4, .26 if len(ids) * len(w) > 8 else .42)
    if m == 'render': render(draw, TOTAL, sys.argv[2], *(float(x) for x in sys.argv[3:5]))
