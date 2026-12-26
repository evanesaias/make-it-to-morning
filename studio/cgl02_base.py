"""Crooked Getaway CL02: Alcatraz, June 1962. Timeline, helpers and set pieces. The Water is a guard with a cap and a timetable; a map of the bay breathes out (red) and in (white)."""
import re
import widescreen
from cg_kit import *
from cg_kit import _now
G = .10
PLAN = [('open1', .15, .30), ('q1', .10, .12), ('q2', .05, .75), ('open2', G, .45), ('open3', G, .45), ('open4', G, .40), ('open5', G, .85),
 ('rock1', .45, .35), ('rock2', G, .45), ('rock3', G, .60), ('rock4', G, .60), ('rock5', G, .80),
 ('men1', .45, .45), ('men2', G, .35), ('men3', G, .50), ('men4', G, .30), ('men5', G, 4.4), ('men6', G, .80),
 ('coat1', .45, .40), ('coat2', G, .45), ('coat3', G, .60), ('coat4', G, .45), ('coat5', G, .50), ('coat6', G, .85),
 ('night1', .55, .55), ('night2', G, .30), ('night3', G, .50), ('night4', G, .85), ('night5', G, .45), ('night6', G, .40), ('night7', G, .55), ('night8', G, .90),
 ('morn1', .45, .55), ('morn2', G, .40), ('morn3', G, .55), ('morn4', G, .75),
 ('bay1', .45, .40), ('bay2', G, .40), ('bay3', G, .15), ('b1', .10, .45), ('bay4', G, .45), ('bay5', G, .50), ('bay6', G, .70), ('bay7', G, .55), ('bay8', G, .85),
 ('tide1', .45, .40), ('tide2', G, .60), ('tide3', G, .85), ('tide4', G, .60), ('tide5', G, .55), ('tide6', G, .60), ('tide7', G, .85),
 ('half1', .45, .45), ('half2', G, .55), ('half2b', G, .55), ('half3', G, .45), ('half4', G, .50), ('half5', G, .15), ('d1', .10, .50), ('half6', G, .90),
 ('end1', .45, .45), ('end2', G, .45), ('end3', G, .70), ('end4', G, .45), ('end5', G, .60), ('end6', .2, 3.4)]
L, TOTAL = timeline('cgl02', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def A(key, word, n=1):
    """When the n-th `word` of a line is spoken."""
    q = [a for w, a, _ in L[key].words if norm(w) == norm(word)]; assert len(q) >= n, (key, word, [w for w, _, _ in L[key].words]); return q[n - 1]
S0 = lambda k: L[k].t0
S1 = lambda k: L[k].t1
NOW = [0.0]
def since(key, word=None, n=1): return NOW[0] - (A(key, word, n) if word else S0(key))
def on(key, word=None, d=.30, n=1, lead=.08): return ease((since(key, word, n) + lead) / d)
def popin(key, word=None, d=.28, n=1, lead=.08): s = since(key, word, n) + lead; return max(.001, out_back(s / d, 2)) if s > 0 else 0
def saybig(c, key, word, s, x, y, size, n=1, **k):
    q = popin(key, word, n=n)
    if q: big(c, s, x, y, size, k=q, **k)
def saylabel(c, key, word, s, x, y, size=54, n=1, rot=0, **k):
    q = popin(key, word, n=n)
    if q:
        with At(c, x, y, q): label(c, s, 0, 0, size, rot=rot, **k)

class At:
    def __init__(s, c, x, y, z=1.0, rot=0, sx=None): z = max(.01, z); s.a = (c, x, y, z, rot, sx)
    def __enter__(s): c, x, y, z, r, sx = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx if sx else z, z); return c
    def __exit__(s, *a): s.a[0].restore()
class Clip:
    def __init__(s, c, pts, smooth=False): s.c, s.p, s.s = c, pts, smooth
    def __enter__(s): s.c.save(); s.c.new_path(); (curve if s.s else poly)(s.c, s.p); s.c.clip(); return s.c
    def __exit__(s, *a): s.c.restore()
def box4(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def night(c, x=960, y=420, r=900, top=.6, core=.1): rect(c, 0, 0, W, H, INK); pool(c, x, y, r, core=core, top=top)
def day(c, sun=None):
    rect(c, 0, 0, W, H, PAPER); halftone(c, 'daytop', lambda X, Y: .42 * np.clip(1 - Y / 480, 0, 1), INK)
    if sun: dot(c, *sun, 84, RED)
def stars(c, n=70, y1=420, sd=5):
    r = random.Random(sd)
    for i in range(n): dot(c, r.uniform(0, W), r.uniform(0, y1), r.uniform(1.4, 3.4) * (1 + .3 * math.sin(NOW[0] * 3 + i)), PAPER)
def chapter(c, t, n, s):
    """The name of a chapter: a strip torn from a tide table, with waves for its lower edge. It comes down from above."""
    k = out_back(ramp(t, .15, .50), 1.5) - ease(ramp(t, 3.2, 3.55)) * 1.4
    if t < 3.6 and k > -.35:
        w = width(s, 62, 'Anton') + 190; x = 90; y = lerp(-190, 60, k)
        pts = [(x, y - 60), (x + w, y - 60)] + [(x + w - i * w / 16, y + 128 + (12 if i % 2 else -6)) for i in range(17)]
        flat(c, [(a + 10, b + 12) for a, b in pts], INK); ink(c, pts, PAPER, smooth=False, d=None, lw=6, j=0); rect(c, x + 20, y + 16, x + 118, y + 104, RED); put(c, str(n), x + 69, y + 92, 84, PAPER, font='Anton'); put(c, s, x + 146, y + 88, 62, INK, 'l', 'Anton')

# ---------- water ----------
def sea(c, y, t=0, col=INK, a=1, rows=7, amp=1.0, sd=2, to=None):
    """Water from the side: rows of short brush lines that slide. Paper on ink or the other way round."""
    to = to or H; rect(c, 0, y, W, to, col); o = PAPER if dark(col) else INK; r = random.Random(sd); wavy(c, y, t, o, 7, 9 * amp)
    for j in range(rows):
        yy = y + 34 + (to - y) * (j / rows) ** 1.15; l = 60 + 60 * j / 2; n = 13 - j
        for i in range(max(4, n)):
            x = (r.uniform(0, W + 300) + t * (18 + 14 * j) * (1 if j % 2 else -1)) % (W + 300) - 150; h = (5 + 2.2 * j) * amp; line(c, [(x - l, yy), (x - l * .4, yy - h), (x + l * .2, yy + h * .3), (x + l, yy - h * .4)], 3 + j * .7, o, smooth=True, a=a)
def wavy(c, y, t, col, w=6, amp=9, x0=-20, x1=None): x1 = x1 or W + 20; line(c, [(x, y + amp * math.sin(x * .013 + t * 1.7) + amp * .5 * math.sin(x * .031 - t * 1.1)) for x in range(int(x0), int(x1) + 41, 40)], w, col, smooth=True)
def cap_(c, x, y, s, rot=0, band=RED):
    """An officer's cap with a badge. x, y: the middle of its lower edge; 200 wide at s = 1."""
    with At(c, x, y, s, rot): ink(c, [(-92, -40), (-126, -104), (-70, -150), (70, -150), (126, -104), (92, -40)], INK, d=(-12, -10), lw=6); slab(c, -92, -58, 92, -8, band, d=None, lw=4); ink(c, [(-96, -14), (96, -14), (120, 20), (0, 38), (-120, 20)], INK, d=(-6, -8), lw=5); disc(c, 0, -92, 22, GOLD, d=(-4, -4), lw=4)
def water(c, x, y, s=1.0, t=0, look=0, eyes='open', cap=True, arm=None, mouth=None, capdy=0, col=INK, rise=1.0):
    """The guard that never sleeps: a wave with a cap. x, y: where it stands in the sea, about 620 wide and 700 high at s = 1. arm: fn(c, hx, hy) draws what it holds up."""
    b = 8 * math.sin(t * 1.6)
    with At(c, x, y + (1 - rise) * 760 * s, s):
        if arm:
            q = [(190, -260), (300, -330 + b), (330, -470 + b)]; line(c, q, 104, PAPER, smooth=True); line(c, q, 90, col, smooth=True); [line(c, [(318 + dx, -470 + b), (318 + dx * 1.5, -524 + b)], 26, PAPER) for dx in (-30, 0, 30)]; [line(c, [(318 + dx, -470 + b), (318 + dx * 1.5, -520 + b)], 14, col) for dx in (-30, 0, 30)]
        ink(c, [(-470, 40), (-340, -90), (-262, -300), (-236, -470 + b), (-150, -590 + b), (0, -626 + b), (150, -590 + b), (236, -470 + b), (262, -300), (340, -90), (470, 40)], col, d=(-26, -16), lw=9)
        for i in range(5): yy = -330 + 78 * i; w = 170 + 40 * i; line(c, [(k * w / 4, yy + 14 * math.sin(k * 1.3 + t * 2.2 + i)) for k in range(-4, 5)], 7, PAPER, smooth=True)
        for k in (-1, 1): ink(c, [(k * 300, -190), (k * 360, -240 + b), (k * 420, -210), (k * 400, -150), (k * 350, -130)], PAPER, d=None, lw=6)     # spray
        ey = -468 + b
        for k in (-1, 1):
            ex = k * 82 + look * 26
            if eyes == 'open': ink(c, [(ex - 66, ey - 12 + k * 9), (ex + 66, ey - 12 - k * 9), (ex + 54, ey + 42), (ex - 54, ey + 42)], PAPER, smooth=False, d=None, lw=5); dot(c, ex + look * 24, ey + 15, 20, INK)
            elif eyes == 'shut': line(c, [(ex - 44, ey + 6), (ex, ey + 20), (ex + 44, ey + 6)], 11, PAPER, smooth=True)
            elif eyes == 'wide': dot(c, ex, ey + 4, 44, PAPER); dot(c, ex + look * 14, ey + 6, 17, INK)
        if mouth == 'smile': line(c, [(-52 + look * 30, -386 + b), (look * 30, -366 + b), (62 + look * 30, -400 + b)], 10, PAPER, smooth=True)
        if mouth == 'flat': line(c, [(-46 + look * 30, -382 + b), (46 + look * 30, -382 + b)], 10, PAPER)
        if cap: cap_(c, 0, -566 + b - capdy, 1.5, .03 * math.sin(t))
        if arm: arm(c, 318, -540 + b)
def eyes_(c, x, y, s=1.0, look=0, k=1.0):
    """Only its eyes, in the dark."""
    for q in (-1, 1): ex = x + q * 92 * s; h = 34 * s * k; flat(c, [(ex - 56 * s, y - (8 - q * 6) * s * k), (ex + 56 * s, y - (8 + q * 6) * s * k), (ex + 44 * s, y + h), (ex - 44 * s, y + h)], PAPER); (dot(c, ex + look * 20 * s, y + 13 * s, 15 * s * min(1, k + .1), INK) if k > .4 else None)
ROWS = [('9:30', None), ('10:00', 'OUT'), ('11:30', 'TURNS'), ('1:00', 'IN')]
QROWS = [(a, '?') for a, _ in ROWS]
def table(c, x, y, s=1.0, rows=ROWS, hi=None, rot=0, title='TIDES', hide=(), k=None):
    """The timetable of the water. hi: the row under a red bar. x, y: its middle."""
    n = len(rows); h = 150 + 92 * n
    with At(c, x, y, s, rot):
        sheet(c, 0, 0, 460, h); put(c, title, 0, -h / 2 + 88, 84, RED, font='Anton'); rect(c, -200, -h / 2 + 108, 200, -h / 2 + 115, INK)
        for i, (a, b) in enumerate(rows):
            yy = -h / 2 + 186 + 92 * i
            if hi == i: rect(c, -214, yy - 58, 214, yy + 22, RED)
            col = PAPER if hi == i else INK
            if i in hide: rect(c, -200, yy - 48, 200, yy + 10, INK); continue
            put(c, a, -190, yy, 58, col, 'l'); put(c, b or '', 196, yy, 58, col, 'r', 'Anton')

# ---------- the island ----------
def island(c, x, y, s=1.0, t=0, lit=1.0, col=INK, light=True, sd=4):
    """Alcatraz from the water: cliff, the long cell house, the lighthouse, the water tower. y: the waterline; about 1100 wide at s = 1."""
    with At(c, x, y, s):
        if light: a = -math.pi / 2 + 1.9 * math.sin(t * .8); [flat(c, [(262, -560), (262 + math.cos(a - w) * 1500, -560 + math.sin(a - w) * 700), (262 + math.cos(a + w) * 1500, -560 + math.sin(a + w) * 700)], PAPER, a=.16) for w in (.13, .07)]
        slab(c, 246, -540, 278, -260, col, d=(-7, 0), lw=5); slab(c, 236, -584, 288, -540, PAPER, d=None, lw=5); ink(c, [(232, -584), (262, -620), (292, -584)], RED, smooth=False, d=None, lw=5)
        [line(c, [(-420 + 50 * k, -190), (-404 + 20 * k, -390)], 7, PAPER) for k in (-1, 1)]; ink(c, [(-470, -390), (-466, -480), (-410, -510), (-352, -480), (-348, -390)], col, d=(-9, -6), lw=5)
        ink(c, [(-560, 12), (-530, -70), (-470, -120), (-440, -190), (-300, -216), (330, -216), (430, -170), (480, -90), (560, -40), (580, 12)], col, smooth=False, d=(-16, -14), lw=7); r = random.Random(sd); [line(c, [(q := r.uniform(-480, 480), -r.uniform(20, 110)), (q + r.uniform(-14, 30), -r.uniform(0, 50))], 4, PAPER, a=.8) for _ in range(26)]
        slab(c, -290, -420, 220, -205, col, d=(-14, -12), lw=7); slab(c, -304, -440, 234, -416, col, d=(-6, -6), lw=5); slab(c, -60, -470, 10, -440, col, d=(-6, -6), lw=5)
        for i in range(12):
            for j in range(3):
                xx, yy = -268 + 41 * i, -396 + 62 * j; k = (i * 7 + j * 5) % 12 / 12; rect(c, xx, yy, xx + 20, yy + 40, PAPER if k < lit else COAL)
def bars(c, x0, y0, x1, y1, n=7, w=16, col=PAPER, cross=(.5,)):
    for i in range(n): x = lerp(x0, x1, (i + .5) / n); line(c, [(x, y0), (x, y1)], w + 9, INK); line(c, [(x, y0), (x, y1)], w, col); line(c, [(x + w * .28, y0), (x + w * .28, y1)], w * .3, INK, a=.8)
    for q in cross: y = lerp(y0, y1, q); rect(c, x0, y - w * .8, x1, y + w * .8, INK); rect(c, x0, y - w * .45, x1, y + w * .45, col)
def fake(c, x, y, r, rot=0, seam=True, crack=0, sd=1, eyes='shut', hair=INK):
    """One of the three heads: painted, with hair from the barber, and a flat cut where the neck ends. x, y: the middle of the face."""
    with At(c, x, y, r / 100, rot):
        ink(c, [(-46, 80), (46, 80), (58, 138), (-58, 138)], PAPER, smooth=False, d=(-10, 0), lw=6)
        f = [(-80, -46), (-84, 12), (-64, 68), (-24, 102), (24, 102), (64, 68), (84, 12), (80, -46), (44, -98), (-44, -98)]; ink(c, f, PAPER, d=(-20, -4), lw=6)
        h = random.Random(sd); flat(c, [(-90, 0), (-94, -60), (-56, -116), (0, -126), (56, -118), (92, -62), (88, -6), (70, -40), (30, -66), (-20, -58), (-66, -40)], hair, True); [line(c, [(q, -112 + abs(q) * .4), (q + h.uniform(-16, 16), -140 + abs(q) * .4)], 5, hair) for q in range(-70, 71, 14)]
        for k in (-1, 1):
            if eyes == 'shut': line(c, [(k * 36 - 18, -4), (k * 36, 4), (k * 36 + 18, -4)], 7, INK, smooth=True)
            else: dot(c, k * 36, -4, 12, INK)
            line(c, [(k * 36 - 20, -30), (k * 36 + 18, -32)], 8, hair); [dot(c, k * 52, 34 + 8 * j, 2.6, RED) for j in range(2)]
        line(c, [(0, 0), (12, 34), (-6, 40)], 5, INK); line(c, [(-20, 66), (0, 62), (22, 66)], 9, RED, smooth=True)
        if seam: line(c, [(-84, 20), (-70, 26), (-78, 40)], 4, INK); line(c, [(60, -70), (50, -52), (62, -40)], 4, INK)
        if crack > 0: line(c, [(20, -100), (8, -60), (30, -30), (14, 6), (34, 40)][:2 + int(3 * crack)], 7, INK)
def cot(c, x, y, s=1.0, who=True, t=0, breathe=False, r=78):
    """A bunk from the side, its head end on the left: pillow, head, blanket over a bundle. x, y: the floor under its middle; 900 wide at s = 1."""
    with At(c, x, y, s):
        [slab(c, k * 400 - 14, -190, k * 400 + 14, 0, COAL, d=(-5, 0), lw=5) for k in (-1, 1)]; slab(c, -440, -224, 440, -176, COAL, d=(-6, -8), lw=6); slab(c, -430, -286, 430, -222, PAPER, d=(-6, -8), lw=6); ink(c, [(-426, -286), (-436, -330), (-380, -356), (-230, -352), (-180, -322), (-190, -286)], PAPER, d=(-8, -8), lw=6)
        b = 5 * math.sin(t * 2) if breathe else 0; ink(c, [(-150, -262), (-140, -372 - b), (-40, -416 - b), (120, -392 - b), (300, -372), (420, -340), (446, -262), (440, -214), (-150, -220)], RED, d=(-14, -14), lw=7); [line(c, [(-100 + 130 * i, -384 - 10 * math.sin(i * 2) - b), (-120 + 136 * i, -240)], 5, INK, a=.7) for i in range(4)]
        if who: fake(c, -290, -400, r, -1.15)
def cell(c, x, y, w, h, who=True, vent_=True, hole=0, dim=False):
    """A cell from the front, without bars: back wall with vent, bunk, shelf. x, y: its lower left corner."""
    slab(c, x, y - h, x + w, y, INK, d=None, lw=6); slab(c, x + w * .10, y - h * .90, x + w * .90, y - h * .16, COAL, d=(-7, -7), lw=5); [line(c, a, 4, PAPER) for a in ([(x, y - h), (x + w * .1, y - h * .9)], [(x + w, y - h), (x + w * .9, y - h * .9)], [(x, y), (x + w * .1, y - h * .16)], [(x + w, y), (x + w * .9, y - h * .16)])]
    if vent_: grille(c, x + w * .74, y - h * .30, w * .16, open_=hole)
    if who is not None: cot(c, x + w * .44, y - h * .06, w / 1150, who)
def grille(c, x, y, w, open_=0, rot=0, card=False, h=.62):
    """The air vent. open_: 0 shut, 1 a hole behind it."""
    hh = w * h
    if open_: r = random.Random(3); ink(c, [(x + math.cos(a) * w * .82 * r.uniform(.9, 1.1), y + math.sin(a) * hh * 1.02 * r.uniform(.9, 1.1)) for a in [2 * math.pi * i / 13 for i in range(13)]], INK, smooth=False, d=None, lw=max(3, w * .025), rim=True)
    if open_ < 1:
        with At(c, x, y, 1, rot):
            slab(c, -w / 2, -hh / 2, w / 2, hh / 2, PAPER, d=None if card else (-w * .03, -w * .03), lw=max(3, w * .025))
            for i in range(6):
                for jn in range(3): a, b = lerp(-w * .38, w * .38, i / 5), lerp(-hh * .28, hh * .28, jn / 2); rect(c, a - w * .045, b - hh * .09, a + w * .045, b + hh * .09, INK)
def spoon(c, x, y, s=1.0, rot=0, col=PAPER, bent=0):
    """A mess hall spoon, its bowl at (x, y), the handle upward."""
    with At(c, x, y, s, rot): ink(c, [(-13, -60), (13, -60), (17 + bent, -250), (24 + bent, -420), (-10 + bent, -430), (-17 + bent * .6, -250)], col, d=(-6, 0), lw=6); disc(c, 0, 0, 52, col, 78, lw=7, d=(-12, -12)); ink(c, [(-26, -40), (6, -52), (26, -20), (20, 34), (-10, 46), (-30, 10)], INK if not dark(col) else COAL, d=None, lw=2, rim=False)
def accordion(c, x, y, s=1.0, q=.5, t=0, col=RED):
    """An accordion, front view. q: how far it is pulled open (0..1)."""
    w = lerp(110, 300, q)
    with At(c, x, y, s):
        n = 9; [ink(c, [(lerp(-w, w, i / n), -120 + (12 if i % 2 else 0)), (lerp(-w, w, (i + 1) / n), -120 + (0 if i % 2 else 12)), (lerp(-w, w, (i + 1) / n), 120 - (0 if i % 2 else 12)), (lerp(-w, w, i / n), 120 - (12 if i % 2 else 0))], PAPER if i % 2 else COAL, smooth=False, d=None, lw=5, rim=True) for i in range(n)]
        for k in (-1, 1): ink(c, [(k * w, -142), (k * (w + 104), -132), (k * (w + 104), 132), (k * w, 142)], col, smooth=False, d=(-10, -8), lw=7)
        [slab(c, w + 26, -112 + 32 * i, w + 86, -88 + 32 * i, PAPER, d=None, lw=3) for i in range(7)]; [dot(c, -w - 34 - 34 * (i % 2), -90 + 36 * (i // 2), 9, PAPER) for i in range(12)]
def note(c, x, y, s=1.0, col=PAPER, k=0):
    with At(c, x, y, s, .1 * math.sin(k)): c.save(); c.rotate(-.35); disc(c, 0, 0, 26, col, 18, d=None, lw=4, rim=False); c.restore(); line(c, [(22, -8), (22, -96)], 8, col); line(c, [(22, -96), (56, -70), (50, -44)], 8, col, smooth=True)
def raincoat(c, x, y, s=1.0, rot=0, col=COAL, sleeves=1):
    """A prison raincoat on a hook. x, y: the hook."""
    with At(c, x, y, s, rot): line(c, [(0, 0), (0, 34)], 7, PAPER); ink(c, [(-46, 34), (-120, 70), (-170, 270), (-120, 286), (-92, 170), (-110, 440), (0, 456), (110, 440), (92, 170), (120, 286), (170, 270), (120, 70), (46, 34), (0, 60)], col, d=(-14, -10), lw=6); line(c, [(0, 64), (4, 448)], 5, PAPER if dark(col) else INK); [dot(c, 24, 130 + 76 * i, 8, PAPER if dark(col) else INK) for i in range(4)]
def vest(c, x, y, s=1.0, rot=0, col=COAL):
    """A home-made life vest."""
    with At(c, x, y, s, rot): ink(c, [(-150, -190), (-60, -210), (-44, -90), (0, -60), (44, -90), (60, -210), (150, -190), (176, 60), (150, 210), (24, 216), (0, 160), (-24, 216), (-150, 210), (-176, 60)], col, d=(-16, -14), lw=8); [line(c, [(k * 100, -180), (k * 118, 190)], 5, PAPER if dark(col) else INK, dash=[16, 14]) for k in (-1, 1)]; [line(c, [(-170, q), (-40, q + 12), (40, q + 12), (170, q)], 12, RED, smooth=True) for q in (20, 120)]
def paddle(c, x, y, s=1.0, rot=0):
    with At(c, x, y, s, rot): slab(c, -250, -13, 130, 13, PAPER, d=(0, -5), lw=6); ink(c, [(110, -46), (300, -58), (320, 0), (296, 56), (110, 44)], PAPER, smooth=False, d=(-8, -10), lw=7); [dot(c, q, a, 6, INK) for q in (140, 180) for a in (-22, 22)]
def raft(c, x, y, s=1.0, t=0, men=3, puff=1.0, rot=0, row=True, col=COAL, heads=True):
    """The raft from the side with three shapes in it, 620 wide. y: the waterline."""
    with At(c, x, y + 4 * math.sin(t * 2), s, rot + .02 * math.sin(t * 1.5)):
        h = 74 * puff
        for i in range(men):
            px = -150 + 150 * i; a = math.sin(t * 3.0 + i * .3) * (1 if row else 0)
            ink(c, [(px - 58, -20), (px - 66, -130), (px - 34, -196), (px + 34, -196), (px + 62, -130), (px + 54, -20)], INK, d=(-10, -8), lw=6)
            if heads: disc(c, px + 6, -238, 44, INK, 50, d=(-9, -8), lw=6)
            if row and i != 1: line(c, [(px + 10 + 40 * a, -210), (px + 90 + 60 * a, 46)], 20, INK); line(c, [(px + 10 + 40 * a, -210), (px + 90 + 60 * a, 46)], 11, PAPER); line(c, [(px - 10, -150), (px + 28 + 44 * a, -146)], 32, PAPER); line(c, [(px - 10, -150), (px + 28 + 44 * a, -146)], 22, INK)
        ink(c, [(-310, -h * .8), (-330, -h * .3), (-300, 16), (300, 16), (330, -h * .3), (310, -h * .8), (150, -h * .62 - 8), (-150, -h * .62 - 8)], col, d=(-8, -14), lw=8); [line(c, [(-250 + 100 * i, -h * .66), (-250 + 100 * i, 8)], 5, PAPER, dash=[12, 10]) for i in range(6)]
def tinyraft(c, x, y, s=1.0, col=RED, rot=0):
    with At(c, x, y, s, rot): line(c, [(-26, 0), (26, 0)], 26, INK); line(c, [(-26, 0), (26, 0)], 16, col); [dot(c, -18 + 18 * i, -14, 8, PAPER) for i in range(3)]

# ---------- people ----------
OFF = dict(hat='cap', hatcol=INK, coat=COAL, buttons=True, belt=True, collar=False, eyes='dot', long_=False)
CON = dict(hat=None, hair_='x', coat=PAPER, legs=COAL, belt=False, collar=True, eyes='dot', long_=False)
WHO = dict(officer=OFF, lieut=dict(OFF, tash=True, coat=INK), agent=dict(hat='fedora', band=RED, coat=INK, tie=RED, belt=False), morris=dict(CON), john=dict(CON, coat=COAL), clar_=dict(CON, coat=RED), west=dict(CON, tash=True),
 bennett=dict(hat=None, hair_='x', coat=INK, tie=RED, belt=False, specs=True, eyes='dot'), deputy=dict(hat=None, hair_='x', coat=COAL, tie=PAPER, belt=False, eyes='dot'), cop=dict(OFF, coat=INK), prof=dict(hat=None, hair_='x', coat=PAPER, tie=RED, belt=False, specs=True, eyes='dot'))
def who(c, name, x, y, s, **k): o = dict(WHO[name]); o.update(k); return person(c, x, y, s, **o)
def bust(c, name, x, y, r, **k): return who(c, name, x, y + r / .096 * .838, r / .096, **k)
def shade(c, x, y, s, **k):
    """A man as a shape in the dark, with a rim of light."""
    k.setdefault('hat', None); return person(c, x, y, s, coat=INK, legs=INK, skin=INK, belt=False, collar=False, long_=False, eyes='none', mouth='none', **k)
def bubble(c, x, y, w, h, tip, col=PAPER):
    slab(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, d=None, lw=8); m = clamp(tip[0], x - w / 2 + 60, x + w / 2 - 60); s = 1 if tip[1] > y else -1; flat(c, [(m - 34, y + s * (h / 2 - 5)), (m + 34, y + s * (h / 2 - 5)), tip], col); line(c, [(m - 34, y + s * h / 2), tip, (m + 34, y + s * h / 2)], 8, INK)
def ship(c, x, y, s=1.0, col=INK):
    with At(c, x, y, s): ink(c, [(-300, -80), (320, -80), (260, 10), (-250, 10)], col, smooth=False, d=(-9, -10), lw=7); slab(c, -250, -190, -90, -80, PAPER, d=(-8, -8), lw=6); slab(c, -196, -270, -140, -190, RED, d=(-7, 0), lw=6); [line(c, [(q, -80), (q, -240)], 9, PAPER) for q in (40, 200)]; [rect(c, -236 + 36 * i, -160, -218 + 36 * i, -136, INK) for i in range(4)]
def launch(c, x, y, s=1.0, ang=-.3, on_=True):
    """A search boat with a lamp."""
    with At(c, x, y, s):
        if on_: beam(c, 60, -120, ang, .20, 1300, PAPER, .9)
        ink(c, [(-170, -50), (190, -58), (140, 12), (-140, 12)], INK, smooth=False, d=(-8, -8), lw=7); slab(c, -90, -120, 30, -50, PAPER, d=(-8, -8), lw=6); rect(c, -66, -104, -30, -72, INK); disc(c, 60, -120, 20, GOLD, lw=5)
def bridge(c, x, y, s=1.0, col=RED, far=False):
    """The Golden Gate Bridge from the side. y: the water; the towers 1000 apart."""
    with At(c, x, y, s):
        [line(c, [(k * 500 + (q - .5) * 1000 if False else lerp(-500, 500, q), -430 + 300 * (1 - (2 * q - 1) ** 2)) for q in [i / 14 for i in range(15)]], 9, col, smooth=True) for k in (0,)]
        for k in (-1, 1): line(c, [(k * 500, -430), (k * 760, -250), (k * 1100, -130)], 9, col, smooth=True)
        [line(c, [(q := -1100 + 50 * i, -124), (q, -124 - max(0, (306 * (abs(q) / 500) ** 2) if abs(q) <= 500 else 306 * (1 - (abs(q) - 500) / 620) ** 1.5))], 3, col) for i in range(45)]
        slab(c, -1150, -136, 1150, -112, col, d=None, lw=4)
        for k in (-1, 1): [slab(c, k * 500 + q - 9, -450, k * 500 + q + 9, 8, col, d=(-5, 0), lw=4) for q in (-26, 26)]; [slab(c, k * 500 - 30, q, k * 500 + 30, q + 18, col, d=None, lw=4) for q in (-430, -340, -250)]

# ---------- the map of the bay ----------
def P(lon, lat): return 1180 + (lon + 122.423) * 6600, 520 - (lat - 37.827) * 8350
SFO = [P(*p) for p in ((-122.520, 37.72), (-122.514, 37.781), (-122.505, 37.788), (-122.491, 37.789), (-122.484, 37.792), (-122.4835, 37.803), (-122.4775, 37.8105), (-122.465, 37.805), (-122.445, 37.8075), (-122.425, 37.8085), (-122.41, 37.809), (-122.400, 37.803), (-122.39, 37.79), (-122.387, 37.775), (-122.385, 37.72))]
MARIN = [P(*p) for p in ((-122.66, 37.90), (-122.60, 37.868), (-122.575, 37.852), (-122.545, 37.832), (-122.53, 37.8165), (-122.505, 37.8235), (-122.4985, 37.826), (-122.4795, 37.8265), (-122.4745, 37.834), (-122.478, 37.845), (-122.484, 37.857), (-122.497, 37.871), (-122.482, 37.874), (-122.466, 37.871), (-122.452, 37.875), (-122.444, 37.888), (-122.45, 37.92), (-122.66, 37.95))]
EAST = [P(*p) for p in ((-122.29, 37.94), (-122.318, 37.90), (-122.312, 37.868), (-122.305, 37.835), (-122.332, 37.808), (-122.315, 37.795), (-122.29, 37.77), (-122.20, 37.72), (-122.20, 37.94))]
ALC, ANG, GATE, HOOK, CRON, FORT = P(-122.423, 37.827), P(-122.431, 37.861), P(-122.478, 37.8185), P(-122.4755, 37.8335), P(-122.541, 37.831), P(-122.4775, 37.8105)
ANGEL = [(ANG[0] + 104 * math.cos(a) * (1 + .16 * math.sin(3 * a)), ANG[1] + 80 * math.sin(a) * (1 + .12 * math.cos(4 * a))) for a in [2 * math.pi * i / 16 for i in range(16)]]
TREAS = [P(*p) for p in ((-122.378, 37.832), (-122.366, 37.829), (-122.363, 37.808), (-122.370, 37.807), (-122.374, 37.819))]
FLOW = [[(1900, 860), (1560, 760), (1330, 640), (1080, 610), (900, 592), (817, 588), (640, 610), (400, 640), (-60, 700)], [(1760, 380), (1480, 440), (1270, 440), (1040, 520), (890, 562), (817, 578), (660, 588), (420, 580), (-60, 560)],
        [(1290, 60), (1300, 220), (1260, 340), (1080, 450), (920, 540), (817, 572), (680, 585), (560, 622), (470, 650), (330, 560), (160, 450), (-60, 380)], [(1700, 1000), (1600, 860), (1440, 720), (1150, 660), (930, 626), (817, 600), (640, 640), (440, 720), (200, 860), (60, 1040)], [(1880, 560), (1600, 560), (1340, 540), (1190, 580), (1000, 590), (817, 594), (600, 625), (300, 680), (-60, 800)]]
def bay(c, t=0, flow=0, names=True, br=True, zoom=None, spd=.10, dens=9):
    """The map. flow: 1 the bay breathes out (red arrows to the ocean), -1 in (white arrows), 0 still."""
    rect(c, 0, 0, W, H, INK); [line(c, [(0, y), (W, y)], 2, PAPER, a=.11) for y in range(0, H, 72)]; [line(c, [(x, 0), (x, H)], 2, PAPER, a=.11) for x in range(0, W, 72)]
    if flow:
        col = RED if flow > 0 else PAPER; m = abs(flow)
        for i, f in enumerate(FLOW):
            q = f if flow > 0 else f[::-1]; pts = along(q, 80)
            for k in range(dens):
                u = ((k + .5 * (i % 2)) / dens + t * spd) % 1; j = int(u * 78) + 1; a, b = pts[j - 1], pts[j + 1]; an = math.atan2(b[1] - a[1], b[0] - a[0])
                with At(c, *pts[j], .9 * m, an): line(c, [(-34, 0), (14, 0)], 9, col); flat(c, [(10, -17), (40, 0), (10, 17)], col)
    for p in (SFO, MARIN, EAST): ink(c, p, COAL, smooth=False, d=(-10, -10), lw=7, tone=False)
    ink(c, ANGEL, COAL, d=(-8, -8), lw=6, tone=False); ink(c, TREAS, COAL, smooth=False, d=(-5, -5), lw=5, tone=False)
    if br: line(c, [P(-122.4795, 37.8265), P(-122.4775, 37.8105)], 17, INK); line(c, [P(-122.4795, 37.8265), P(-122.4775, 37.8105)], 9, RED); [dot(c, *P(a, b), 11, RED) for a, b in ((-122.4791, 37.8240), (-122.4780, 37.8142))]
    ink(c, [(ALC[0] - 26, ALC[1] + 6), (ALC[0] - 14, ALC[1] - 12), (ALC[0] + 16, ALC[1] - 10), (ALC[0] + 28, ALC[1] + 8), (ALC[0], ALC[1] + 16)], GOLD, smooth=False, d=None, lw=5)
    if names: put(c, 'SAN FRANCISCO', 1010, 800, 44, PAPER); put(c, 'MARIN COUNTY', 520, 330, 40, PAPER); put(c, 'ANGEL', ANG[0], ANG[1] - 6, 32, PAPER); put(c, 'ISLAND', ANG[0], ANG[1] + 28, 32, PAPER); label(c, 'ALCATRAZ', ALC[0] + 170, ALC[1] - 8, 36); label(c, 'PACIFIC OCEAN', 230, 850, 40)
PATH = dict(out=[ALC, (1090, 560), (980, 585), (817, 588), (640, 608), (470, 650), (300, 664), (-60, 700)], back=[ALC, (1270, 560), (1400, 640), (1530, 740), (1640, 850), (1690, 930)], home=[ALC, (1080, 555), (970, 580), (880, 575), (842, 545), (836, 505), (838, 474)], drift=[(846, 500), (900, 500), (990, 430), (1000, 380), (985, 316)], plan=[ALC, (1160, 420), (1140, 320)], bent=[ALC, (1140, 470), (1070, 500), (960, 560), (817, 588), (640, 608), (470, 650), (300, 664), (-40, 690)])
def boats(c, path, u, n=50, spread=60, sd=1, col=PAPER, late=.35, conv=None):
    """n little boats along a path; they never quite agree. u: 0..1."""
    r = random.Random(sd); pts = along(PATH[path], 100)
    for i in range(n):
        a, b, g = r.gauss(0, 1), r.gauss(0, 1), r.random() * late; k = clamp(u * (1 + late) - g); x, y = pts[int(k * 100)]; w = spread * (min(1, k * 3)) * (1 if conv is None else lerp(1, conv, k)); near = 1 - .72 * math.exp(-((x - 817) / 120) ** 2); x += a * w * .45 * near; y += b * w * .45 * near
        flat(c, [(x - 13, y - 5), (x + 13, y - 5), (x + 8, y + 7), (x - 8, y + 7)], INK); flat(c, [(x - 10, y - 3), (x + 10, y - 3), (x + 6, y + 5), (x - 6, y + 5)], col); line(c, [(x, y - 4), (x, y - 15)], 3, col)
def chip(c, s, x=1610, y=120, size=86, col=RED, k=1):
    """The time, typed on a red tab."""
    if k > 0:
        w = width(s, size, 'Special Elite') + 70
        with At(c, x, y, k): rect(c, -w / 2 + 10, -66 + 12, w / 2 + 10, 66 + 12, INK); slab(c, -w / 2, -66, w / 2, 66, col, d=None, lw=6); put(c, s, 0, size * .34, size, PAPER)
