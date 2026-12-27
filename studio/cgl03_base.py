"""Crooked Getaway CL03: Thomas Blood and the Crown Jewels, 1671. Timeline, helpers and set pieces.
A little book of good manners gives the chapters; an empty pair of white gloves turns its pages and does the pointing. Everybody wears a wig."""
import re
import widescreen
from cg_kit import *
from cg_kit import _now
G = .10
PLAN = [('open1', .15, .40), ('open2', G, .45), ('open3', G, .45), ('open4', G, .45), ('open5', G, .60),
 ('wife1', .60, .60), ('wife2', G, .40), ('wife3', G, .55), ('wife4', G, .40), ('wife5', G, .50), ('wife6', G, .75),
 ('gift1', .60, .45), ('gift2', G, .50), ('gift3', G, .45), ('gift5', G, .50), ('gift6', G, .80),
 ('grace1', .60, .45), ('grace2', G, .50), ('grace3', G, .50), ('grace4', G, .80),
 ('kids1', .60, .45), ('kids2', G, .30), ('kids3', G, .55), ('kids4', G, .75),
 ('early1', .60, .45), ('early2', G, .50), ('early3', G, .55), ('early4', .15, .40), ('early5', G, .50), ('early6', G, 1.3),
 ('port1', .35, .50), ('port2', G, .55), ('port3', G, .55), ('port4', G, .50), ('port5', G, .50), ('port6', G, .30), ('q1', .10, .35), ('port7', G, .15), ('q2', .10, .40),
 ('run1', G, .40), ('run2', G, .40), ('run3', G, .50), ('run4', G, .30), ('q3', .15, .60), ('run5', G, .50), ('run6', G, .40), ('run7', G, .90),
 ('king1', .60, .45), ('king2', G, .25), ('q4', .12, .60), ('king3', G, .45), ('king4', G, .50), ('king5', G, .55), ('king6', G, .35), ('q5', .15, .75), ('q6', .20, .90),
 ('pay1', .60, .45), ('pay2', G, .55), ('pay3', G, .50), ('pay4', G, .45), ('pay5', G, .65), ('pay6', G, .25), ('q7', .12, .80),
 ('host1', .45, .45), ('host2', G, .55), ('host3', G, .60), ('host4', G, .60), ('host5', G, .90),
 ('last1', .60, .55), ('last2', G, .55), ('last3', G, .50), ('last4', G, .60), ('last5', G, .60), ('last6', .25, 3.0)]
L, TOTAL = timeline('cgl03', PLAN, .06); TOTAL = round(TOTAL * 30) / 30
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
    if q > .01: big(c, s, x, y, size, k=q, **k)
def saylabel(c, key, word, s, x, y, size=54, n=1, rot=0, **k):
    q = popin(key, word, n=n)
    if q > .01:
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

# ---------- the book of manners ----------
FELL, FELLI, FELLSC = 'IM FELL English', 'IM FELL English Italic', 'IM FELL Double Pica SC'
def fell(c, s, x, y, size, col=INK, align='c', it=False, sc=False, a=1):
    c.select_font_face('IM FELL Double Pica SC' if sc else 'IM FELL English', cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL); c.set_font_size(size); w = c.text_extents(s)[4]; c.move_to(x - (w / 2 if align == 'c' else w if align == 'r' else 0), y); c.set_source_rgba(*col, a); c.show_text(s); return w
def flower(c, x, y, s=1.0, col=INK):
    """A printer's flower."""
    with At(c, x, y, s):
        for k in (-1, 1): line(c, [(0, 0), (k * 40, -14), (k * 84, 0), (k * 110, -16), (k * 96, -30), (k * 84, -18)], 5, col, smooth=True); flat(c, [(k * 30, -8), (k * 52, -34), (k * 62, -8)], col, True); flat(c, [(k * 40, 0), (k * 62, 22), (k * 74, 0)], col, True)
        flat(c, [(0, -34), (16, 0), (0, 24), (-16, 0)], RED if col is INK else col)
def border(c, x0, y0, x1, y1, col=INK):
    for m, w in ((0, 7), (16, 2.5)): c.new_path(); c.rectangle(x0 + m, y0 + m, x1 - x0 - 2 * m, y1 - y0 - 2 * m); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def leaf(c, x0, y0, x1, y1, side=1):
    """One page of the open book, a little curved toward the fold. side: 1 the right page, -1 the left one."""
    f = x0 if side > 0 else x1; o = x1 if side > 0 else x0; m = (f + o) / 2
    p = [(f, y0 + 26), (f + side * 90, y0 - 4), (m, y0 - 8), (o, y0), (o, y1), (m, y1 - 8), (f + side * 90, y1 - 4), (f, y1 + 26)]
    flat(c, [(a + 14, b + 18) for a, b in p], INK); ink(c, p, PAPER, smooth=False, d=None, lw=6, j=0)
    for i in range(1, 5): line(c, [(o + side * 7 * i, y0 + 7 * i), (o + side * 7 * i, y1 + 5 * i), (f + side * 90, y1 + 5 * i)], 3, INK if i % 2 else PAPER)
    for i in range(6): line(c, [(f + side * (10 + 13 * i), y0 + 22 - 4 * i), (f + side * (10 + 13 * i), y1 + 22 - 4 * i)], 5 - .7 * i, INK, a=.55 - .08 * i)
ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']
def book(c, t, n, lines, plate, key, u=1.0, red=False):
    """The open book on a dark table: the rule on the left page, its engraving on the right. The page is turned by a glove during the first half second; the rule is printed as it is spoken."""
    rect(c, 0, 0, W, H, INK); rect(c, 0, 0, W, H, RED); halftone(c, 'cloth', lambda X, Y: .30 + .55 * np.clip(np.hypot((X - 960) / 1.5, Y - 460) / 640, 0, 1), INK, 17)
    leaf(c, 170, 50, 950, 890, -1); leaf(c, 970, 50, 1750, 890, 1); flat(c, [(944, 60), (976, 60), (976, 900), (944, 900)], INK)
    border(c, 215, 96, 880, 846); border(c, 1040, 96, 1705, 846)
    fell(c, f'Rule the {("", "First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Last")[n]}', 548, 200, 62, it=True); flower(c, 548, 256, 1.0)
    y = 420 if len(lines) < 4 else 370; sz = 108
    for s, w, k in lines:
        q = since(key, w, k)
        if q > -.05: fell(c, s, 548, y, sz, RED if s is lines[-1][0] and red else INK, sc=True)
        y += 112
    flower(c, 548, 790, .8); fell(c, str(2 * n + 5), 250, 880 - 50, 30, align='l'); fell(c, str(2 * n + 6), 1670, 830, 30, align='r')
    with Clip(c, box4(1062, 118, 1683, 824)): rect(c, 1062, 118, 1683, 824, PAPER); plate(c)
    k = clamp((t - .02) / .46)
    if k < 1:                                                       # the leaf that is being turned
        a = math.cos(math.pi * ease(k)); xe = 960 + 790 * a; lift = 90 * math.sin(math.pi * k); p = [(960, 60), (xe, 50 - lift), (xe, 890 - lift * .5), (960, 900)]
        flat(c, p, PAPER); tint(c, p, INK, 'hatch', .16, 13); line(c, p + [p[0]], 8, INK); glove(c, xe + 10, 560 - lift, .92, rot=-.5 * a - .3, pose='pinch')
def gloveskey(c, x, y, s=1.0, t=0, pose='open', col=PAPER, gap=170, rot=.0, bow=0):
    """The pair as a character: two gloves side by side, that can bow."""
    for k in (-1, 1): glove(c, x + k * gap * s, y + 12 * math.sin(t * 2 + k), s, rot=k * (.10 + rot) + bow * .7 * k, pose=pose, flip=k > 0, col=col)

# ---------- the gloves ----------
F0 = [(-52, -58, 108), (-18, -76, 128), (18, -74, 122), (50, -54, 96)]
POSE = dict(open=([(-.20, 1), (-.06, 1), (.08, 1), (.24, 1)], (-.95, 1)), point=([(-.03, 1.12), (.10, .30), (.14, .28), (.2, .26)], (-.35, .62)), pinch=([(-.42, .86), (.12, .50), (.16, .46), (.22, .42)], (-.02, 1.15)), walk=([(-.22, 1.05), (.22, 1.05), (.12, .28), (.2, .26)], (-.4, .55)),
            fist=([(0, .28), (.02, .30), (.04, .28), (.06, .26)], (.5, .75)), pray=([(.0, 1), (.0, 1), (.0, 1), (.03, 1)], (-.25, .95)), limp=([(-.05, .95), (.03, 1), (.10, .95), (.2, .9)], (-.42, .95)), wave=([(-.28, 1), (-.09, 1), (.10, 1), (.30, 1)], (-1.1, 1)))
def glove(c, x, y, s=1.0, rot=0, pose='open', flip=False, col=PAPER, step=0, thumb=1.0, cuff=RED, bend=0):
    """A white glove with nobody in it. x, y: the middle of the palm; the fingers point up. step: swings the two walking fingers. thumb: 1 as it should be, 2 twice that."""
    f, (ta, tl) = POSE[pose]; o = PAPER if dark(col) else INK
    with At(c, x, y, s, rot, -s if flip else s):
        def arms(w, cc):
            for i, ((bx, by, l), (a, k)) in enumerate(zip(F0, f)):
                a = a + (step * (.42 if i == 0 else -.42) if pose == 'walk' and i < 2 else 0) + bend * (i - 1.5) * .05; m = (bx + math.sin(a) * l * k * .55, by - math.cos(a) * l * k * .55); a2 = a + bend; e = (m[0] + math.sin(a2) * l * k * .45, m[1] - math.cos(a2) * l * k * .45); line(c, [(bx * .92, by + 34), (bx, by), m, e], 36 + w, cc, smooth=True)
            T_ = thumb; a = ta; l = 92 * tl * (1 + .28 * (T_ - 1)); line(c, [(-40, 46), (-58, 12), (-58 + math.sin(a) * l, 12 - math.cos(a) * l)], 38 * T_ ** .82 + w, cc, smooth=True)
        P_ = [(-70, -50), (-72, 30), (-54, 96), (54, 96), (72, 20), (68, -56), (20, -82), (-30, -82)]
        ink(c, [(-56, 84), (56, 84), (96, 206), (0, 222), (-96, 206)], col, smooth=False, d=(-12, 0), lw=7); line(c, [(-86, 184), (0, 198), (86, 184)], 10, cuff)
        arms(14, o); c.new_path(); curve(c, P_); c.set_source_rgb(*o); c.set_line_width(14); c.stroke(); arms(0, col); flat(c, P_, col, True)
        with Clip(c, P_, True): tint(c, [(30, -90), (90, -90), (90, 110), (6, 110), (44, 20)], o, 'dots', .42, 9)
        [line(c, [(q, -44), (q * .8, 26)], 5, o) for q in (-30, 0, 30)]; line(c, [(-50, 82), (0, 90), (50, 82)], 5, o, smooth=True)

# ---------- people of 1671 ----------
def fluff(c, pts, col, amp=16, step=34, sd=1, lw=5):
    """A piece of a wig: an outline of curls."""
    p = pts + [pts[0]]; T = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])); n = max(6, int(T / step)); q = along(p, n)[:-1]; cx, cy = sum(a for a, _ in q) / n, sum(b for _, b in q) / n; rr = random.Random(sd)
    for i, (x, y) in enumerate(q): dot(c, x, y, amp + lw + rr.uniform(-2, 3), PAPER if dark(col) else INK)
    flat(c, q, PAPER if dark(col) else INK); rr = random.Random(sd)
    for i, (x, y) in enumerate(q): dot(c, x, y, amp + rr.uniform(-2, 3), col)
    flat(c, q, col); o = PAPER if dark(col) else INK
    for i, (x, y) in enumerate(q):
        if i % 2 == 0: c.new_path(); c.arc(x + (cx - x) * .12, y + (cy - y) * .12, amp * .62, i, i + 3.6); c.set_source_rgb(*o); c.set_line_width(3); c.stroke()
def wigback(c, r, col, long_=1.0): q = r / 100; fluff(c, [(-92 * q, -100 * q), (0, -138 * q), (92 * q, -100 * q), (128 * q, 0), (150 * q, 150 * long_ * q), (60 * q, 190 * long_ * q), (-60 * q, 190 * long_ * q), (-150 * q, 150 * long_ * q), (-128 * q, 0)], col, 20 * q, 38 * q)
def wigfront(c, r, col, long_=1.0, part=True):
    q = r / 100; fluff(c, [(-70 * q, -92 * q), (0, -122 * q), (70 * q, -92 * q), (60 * q, -64 * q), (0, -84 * q), (-60 * q, -64 * q)], col, 14 * q, 30 * q, 2, 4 * q)
    for k in (-1, 1): fluff(c, [(k * 80 * q, -70 * q), (k * 104 * q, 0), (k * 128 * q, 120 * long_ * q), (k * 96 * q, 176 * long_ * q), (k * 74 * q, 100 * q), (k * 78 * q, 20 * q)], col, 15 * q, 32 * q, 3 + k, 4 * q)
def brimhat(c, r, col=INK, band=RED, feather=None, y=-66):
    q = r / 100; ink(c, [(-66 * q, y * q), (-60 * q, (y - 74) * q), (0, (y - 88) * q), (60 * q, (y - 74) * q), (66 * q, y * q)], col, d=(-12 * q, -8 * q), lw=5 * q); slab(c, -66 * q, (y - 22) * q, 66 * q, y * q, band, d=None, lw=2 * q)
    ink(c, [(-168 * q, (y - 6) * q), (-80 * q, (y - 16) * q), (80 * q, (y - 16) * q), (168 * q, (y - 6) * q), (110 * q, (y + 26) * q), (0, (y + 34) * q), (-110 * q, (y + 26) * q)], col, d=(-12 * q, -8 * q), lw=5 * q)
    if feather: brush(c, [(50 * q, (y - 30) * q), (130 * q, (y - 80) * q), (210 * q, (y - 40) * q)], 40 * q, feather, ends=(.4, .2))
def coif(c, r, col=PAPER, frill=True):
    q = r / 100; o = INK if not dark(col) else PAPER; ink(c, [(-92 * q, 30 * q), (-104 * q, -50 * q), (-70 * q, -122 * q), (0, -142 * q), (70 * q, -122 * q), (104 * q, -50 * q), (92 * q, 30 * q), (72 * q, -30 * q), (40 * q, -68 * q), (-40 * q, -68 * q), (-72 * q, -30 * q)], col, d=(-10 * q, -8 * q), lw=5 * q)
    if frill: [line(c, [(math.cos(a) * 80 * q, -20 * q + math.sin(a) * 62 * q), (math.cos(a) * 98 * q, -26 * q + math.sin(a) * 82 * q)], 4 * q, o) for a in [math.pi + i * math.pi / 9 for i in range(1, 9)]]
def earcap(c, r):
    """The parson's black cap with ears."""
    q = r / 100; ink(c, [(-90 * q, 40 * q), (-98 * q, -40 * q), (-74 * q, -116 * q), (0, -140 * q), (74 * q, -116 * q), (98 * q, -40 * q), (90 * q, 40 * q), (70 * q, 30 * q), (72 * q, -30 * q), (40 * q, -58 * q), (-40 * q, -58 * q), (-72 * q, -30 * q), (-70 * q, 30 * q)], INK, d=(-10 * q, -8 * q), lw=5 * q)
def bands(c, q, col=PAPER): [slab(c, k * 26 * q - 20 * q, -735 * q, k * 26 * q + 20 * q, -640 * q, col, d=None, lw=4 * q) for k in (-1, 1)]
def lace(c, q, col=PAPER, w=1.0): ink(c, [(-92 * w * q, -730 * q), (92 * w * q, -730 * q), (124 * w * q, -664 * q), (60 * w * q, -640 * q), (0, -662 * q), (-60 * w * q, -640 * q), (-124 * w * q, -664 * q)], col, smooth=False, d=(-6 * q, -6 * q), lw=4 * q)
def cloak(c, q, col=INK, lining=RED, open_=1.0):
    """A long cloak behind the body, with a red lining."""
    ink(c, [(-70 * q, -735 * q), (-190 * q, -650 * q), (-220 * open_ * q, -330 * q), (-245 * open_ * q, -20 * q), (245 * open_ * q, -20 * q), (220 * open_ * q, -330 * q), (190 * q, -650 * q), (70 * q, -735 * q)], col, d=(-14 * q, -10 * q), lw=6 * q); flat(c, [(-120 * q, -640 * q), (-190 * open_ * q, -40 * q), (190 * open_ * q, -40 * q), (120 * q, -640 * q)], lining)
FOLK = dict(
 parson=dict(coat=INK, legs=INK, long_=True, belt=False, collar=False, eyes='slit', beard=True, hair=INK, x_head='earcap', x_bands=True, x_cloak=True),
 blood=dict(coat=INK, legs=INK, belt=False, collar=False, eyes='slit', x_wig=INK, x_lace=True, x_cloak=True, mouth='smile'),
 lady=dict(coat=RED, dress=True, collar=False, belt=False, eyes='dot', x_head='coif', x_lace=True, mouth='smile'),
 keeper=dict(coat=COAL, legs=COAL, belt=True, collar=False, eyes='dot', x_wig=PAPER, x_lace=True, tash=True, hair=PAPER, mouth='smile', x_keys=True),
 wife=dict(coat=COAL, dress=True, collar=False, belt=False, eyes='dot', x_head='coif', x_lace=True, x_apron=True, mouth='smile'),
 miss=dict(coat=PAPER, dress=True, collar=False, belt=False, eyes='dot', x_wig=INK, x_long=.55, x_lace=False, mouth='smile'),
 maid=dict(coat=INK, dress=True, collar=False, belt=False, eyes='dot', x_head='coif', x_apron=True, mouth='smile'),
 lookout=dict(coat=PAPER, legs=INK, belt=False, collar=False, eyes='dot', x_wig=INK, x_long=.8, x_lace=True, x_sash=RED, mouth='smile'),
 thief=dict(coat=COAL, legs=INK, belt=True, collar=False, eyes='slit', x_head='hat', x_lace=False, beard=True),
 thief2=dict(coat=PAPER, legs=COAL, belt=True, collar=False, eyes='slit', x_head='hat', x_wig=INK, x_long=.6, tash=True),
 son=dict(coat=PAPER, legs=COAL, belt=True, collar=False, eyes='dot', x_wig=INK, x_long=.5, x_lace=True, x_sash=INK),
 captain=dict(coat=RED, legs=COAL, belt=True, collar=False, eyes='dot', x_head='feather', x_wig=INK, x_long=.6, x_lace=True, tash=True, buttons=True),
 warder=dict(coat=RED, legs=INK, belt=True, collar=False, eyes='dot', x_head='hat', beard=True, hair=INK),
 duke=dict(coat=INK, legs=PAPER, belt=False, collar=False, eyes='dot', x_wig=PAPER, x_lace=True, x_sash=RED),
 king=dict(coat=RED, legs=INK, belt=False, collar=False, eyes='dot', x_wig=INK, x_long=1.25, x_lace=True, x_sash=PAPER, tash=True, mouth='smile'),
 diarist=dict(coat=COAL, legs=INK, belt=False, collar=False, eyes='dot', x_wig=COAL, x_lace=True, mouth='flat'),
 clerk=dict(coat=PAPER, legs=INK, belt=False, collar=False, eyes='dot', x_wig=INK, x_long=.7, x_lace=True, specs=True),
 broom=dict(coat=COAL, dress=True, collar=False, belt=False, eyes='dot', x_head='coif', x_apron=True, mouth='smile'),
 boy=dict(coat=PAPER, legs=COAL, belt=True, collar=False, eyes='dot', hair_='x', hair=INK, x_apron2=True, mouth='smile'),
 man1=dict(coat=COAL, legs=INK, belt=True, collar=False, eyes='slit', x_head='hat'), man2=dict(coat=PAPER, legs=COAL, belt=True, collar=False, eyes='slit', x_head='hat', beard=True), man3=dict(coat=RED, legs=INK, belt=True, collar=False, eyes='slit', x_wig=INK, x_long=.5))
def folk(c, name, x, y, s, flip=False, lean=0, xtra=None, **k):
    """One of the people above. x, y: the ground between the feet, s: height. xtra(c, q): drawn in the figure's own space, on top. Gives back both hands."""
    o = dict(FOLK[name]); o.update(k); X = {a: o.pop(a) for a in list(o) if a.startswith('x_')}; q = s / 1000; r = 96 * q; back = o.get('back', False); tilt = o.get('tilt', 0)
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(-1 if flip else 1, 1)
    if X.get('x_cloak'): cloak(c, q)
    lw_ = X.get('x_long', 1.0); H_ = lambda fn: (c.save(), c.translate(0, -838 * q), c.rotate(tilt), fn(), c.restore())
    if X.get('x_wig') and not back: H_(lambda: wigback(c, r, X['x_wig'], lw_))
    o.setdefault('hat', None if o.get('hair_') else 'none'); hands = person(c, 0, 0, s, **o)
    if not back:
        if X.get('x_apron'): ink(c, [(-60 * q, -500 * q), (60 * q, -500 * q), (104 * q, -60 * q), (-104 * q, -60 * q)], PAPER if dark(o['coat']) or o['coat'] is RED else INK, smooth=False, d=(-10 * q, -6 * q), lw=5 * q)
        if X.get('x_apron2'): ink(c, [(-90 * q, -640 * q), (90 * q, -640 * q), (110 * q, -270 * q), (-110 * q, -270 * q)], RED, smooth=False, d=(-10 * q, -6 * q), lw=5 * q)
        if X.get('x_sash'): ink(c, [(-128 * q, -690 * q), (-70 * q, -712 * q), (124 * q, -470 * q), (100 * q, -420 * q)], X['x_sash'], smooth=False, d=None, lw=4 * q, rim=True)
        if X.get('x_bands'): bands(c, q)
        if X.get('x_lace'): lace(c, q)
        if X.get('x_keys'): ring(c, -70 * q, -400 * q, 24 * q, 6 * q, GOLD); [line(c, [(-70 * q + d_ * q, -378 * q), (-70 * q + 2 * d_ * q, -310 * q)], 9 * q, GOLD) for d_ in (-14, 2, 16)]
    if X.get('x_wig'): H_(lambda: wigfront(c, r, X['x_wig'], lw_)) if not back else H_(lambda: wigback(c, r, X['x_wig'], lw_))
    h = X.get('x_head')
    if h == 'earcap': H_(lambda: earcap(c, r))
    if h == 'coif': H_(lambda: coif(c, r))
    if h == 'hat': H_(lambda: brimhat(c, r))
    if h == 'feather': H_(lambda: brimhat(c, r, INK, RED, PAPER))
    if xtra: xtra(c, q)
    m = c.get_matrix(); c.restore(); inv = c.get_matrix(); inv.invert(); return [inv.transform_point(*m.transform_point(*p)) for p in hands]
def bust(c, name, x, y, r, **k): return folk(c, name, x, y + r / .096 * .838, r / .096, **k)
def bubble(c, x, y, w, h, tip, col=PAPER):
    slab(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, col, d=None, lw=8); m = clamp(tip[0], x - w / 2 + 60, x + w / 2 - 60); s = 1 if tip[1] > y else -1; flat(c, [(m - 34, y + s * (h / 2 - 5)), (m + 34, y + s * (h / 2 - 5)), tip], col); line(c, [(m - 34, y + s * h / 2), tip, (m + 34, y + s * h / 2)], 8, INK)

# ---------- the loot ----------
def jewel(c, x, y, r, col=RED, shine=True): ink(c, [(x - r, y), (x, y - r * 1.15), (x + r, y), (x, y + r * 1.15)], col, smooth=False, d=(-r * .3, -r * .25), lw=max(2.5, r * .16), rim=False); (line(c, [(x - r * .4, y - r * .1), (x, y - r * .6)], max(1.5, r * .14), PAPER if col is not PAPER else INK) if shine else None)
def crown(c, x, y, s=1.0, rot=0, flat_=0.0, lost=False, t=0):
    """The King's crown, 400 wide. x, y: the middle of its rim. flat_: 0 as the jeweller made it, 1 after the mallet."""
    f = flat_; j = lambda i: 14 * f * math.sin(i * 2.3 + 1)
    with At(c, x, y, s, rot):
        ink(c, [(-150, -40), (-120, -190 * (1 - .75 * f)), (0, -230 * (1 - .78 * f)), (120, -190 * (1 - .75 * f)), (150, -40)], RED, d=(-24, -16), lw=7)
        for k in (-1, 1): h = 1 - .80 * f; P_ = [(k * 178, -50), (k * (196 + 20 * f), -150 * h + j(1)), (k * 130, -262 * h + j(2)), (k * 40, -250 * h + j(3) + 30 * f), (0, -224 * h)]; line(c, P_, 42, INK, smooth=True); line(c, P_, 29, GOLD, smooth=True); [dot(c, a, b, 8, PAPER) for a, b in along(P_, 7)[1:-1]]
        with At(c, 14 * f, -262 * (1 - .76 * f), 1, .5 * f): disc(c, 0, -10, 30, GOLD, lw=6); slab(c, -8, -84, 8, -34, GOLD, d=None, lw=5); slab(c, -26, -72, 26, -56, GOLD, d=None, lw=5)
        for i, bx in enumerate((-180, -92, 0, 92, 180)):
            with At(c, bx, -36, 1, (.35 * f * (1 if i % 2 else -1) + bx / 900)):
                if i % 2 == 0: ink(c, [(-14, 0), (-10, -34), (-38, -30), (-38, -64), (-10, -60), (-16, -92), (16, -92), (10, -60), (38, -64), (38, -30), (10, -34), (14, 0)], GOLD, smooth=False, d=(-6, -5), lw=5)
                else: ink(c, [(-16, 0), (-30, -40), (-14, -46), (0, -84), (14, -46), (30, -40), (16, 0)], GOLD, d=(-6, -5), lw=5)
        ink(c, [(-206, -44), (-100, -24), (0, -18), (100, -24), (206, -44), (198, 26), (100, 48), (0, 54), (-100, 48), (-198, 26)], GOLD, d=(-18, -10), lw=7)
        for i, bx in enumerate((-150, -76, 0, 76, 150)):
            by = 14 - abs(bx) * .10
            if lost and i in (2, 3): disc(c, bx, by, 17, INK, lw=4, d=None, rim=False)
            elif i % 2 == 0: jewel(c, bx, by, 24, RED)
            else: disc(c, bx, by, 17, PAPER, lw=4)
def orb(c, x, y, s=1.0, rot=0):
    with At(c, x, y, s, rot): disc(c, 0, 0, 120, GOLD, lw=8); ink(c, [(-119, -16), (0, 6), (119, -16), (119, 14), (0, 38), (-119, 14)], GOLD, d=None, lw=5); [jewel(c, q, 12 - abs(q) * .16, 15, RED if i % 2 else PAPER) for i, q in enumerate((-84, -42, 0, 42, 84))]; line(c, [(0, -118), (0, 2)], 22, INK); line(c, [(0, -118), (0, 0)], 13, GOLD); slab(c, -13, -224, 13, -112, GOLD, d=(-5, 0), lw=5); slab(c, -48, -194, 48, -168, GOLD, d=(0, -5), lw=5); jewel(c, 0, -181, 13, RED)
def sceptre(c, x, y, s=1.0, rot=0, cut=0.0):
    """The long gold rod, 900 long, lying down; its head on the left. cut: how deep the file has gone in the middle."""
    with At(c, x, y, s, rot): slab(c, -330, -17, 450, 17, GOLD, d=(0, -8), lw=6); [slab(c, q, -26, q + 26, 26, GOLD, d=(0, -8), lw=5) for q in (-330, -60, 200, 424)]; ink(c, [(-330, -30), (-380, -52), (-430, -30), (-430, 30), (-380, 52), (-330, 30)], GOLD, d=(-6, -8), lw=6); jewel(c, -382, 0, 26, RED); slab(c, -530, -13, -428, 13, GOLD, d=None, lw=5); slab(c, -492, -48, -466, 48, GOLD, d=None, lw=5); (flat(c, [(104, -22), (124, -22), (114, -20 + 38 * cut)], INK) if cut > 0 else None)
def mallet(c, x, y, s=1.0, rot=0):
    with At(c, x, y, s, rot): slab(c, -17, 0, 17, 330, PAPER, d=(-7, 0), lw=7); ink(c, [(-130, -80), (130, -80), (140, 0), (130, 80), (-130, 80), (-140, 0)], PAPER, smooth=False, d=(-18, -16), lw=9); [line(c, [(-110 + 30 * i, -50 + 9 * (i % 3)), (-90 + 30 * i, 40 - 7 * (i % 2))], 4, INK, a=.7) for i in range(7)]
def file_(c, x, y, s=1.0, rot=0): 
    with At(c, x, y, s, rot): slab(c, -200, -16, 160, 16, PAPER, d=(0, -5), lw=6); [line(c, [(-190 + 18 * i, -14), (-178 + 18 * i, 14)], 3, INK) for i in range(19)]; ink(c, [(160, -22), (300, -28), (320, 0), (300, 28), (160, 22)], RED, d=(0, -8), lw=6)
def pistol(c, x, y, s=1.0, rot=0, flip=False, fire=0):
    """A long flintlock."""
    with At(c, x, y, s, rot, -s if flip else s):
        if fire > 0: rays(c, 296, -22, 9, 20, 20 + 170 * fire, RED, k=.6, turn=.2); dot(c, 300, -22, 40 * fire, PAPER)
        ink(c, [(-130, -34), (-176, 40), (-196, 120), (-150, 132), (-110, 50), (-60, 14)], RED, d=(-10, -8), lw=7); slab(c, -130, -38, 120, 6, RED, d=(0, -10), lw=7); slab(c, -60, -46, 280, -10, PAPER, d=(0, -9), lw=7); slab(c, 266, -52, 286, -4, PAPER, d=None, lw=6); ink(c, [(-70, -46), (-92, -92), (-64, -96), (-40, -50)], PAPER, smooth=False, d=None, lw=6); line(c, [(-60, 10), (-46, 46), (-20, 40), (-14, 8)], 9, INK, smooth=True)

# ---------- places ----------
def turret(c, x, y, w, h, col=COAL):
    slab(c, x - w / 2, y - h, x + w / 2, y, col, d=(-9, -7), lw=6); ink(c, [(x - w * .6, y - h), (x - w * .35, y - h - w * .62), (x, y - h - w * 1.05), (x + w * .35, y - h - w * .62), (x + w * .6, y - h)], RED, d=(-7, -6), lw=6); line(c, [(x, y - h - w * 1.0), (x, y - h - w * 1.6)], 5, PAPER); flat(c, [(x, y - h - w * 1.6), (x + w * .42, y - h - w * 1.46), (x, y - h - w * 1.32)], RED)
def merlons(c, x0, x1, y, col=COAL, w=34, h=30): [slab(c, x, y - h, x + w, y + 4, col, d=(-5, -5), lw=5) for x in [x0 + i * (x1 - x0 - w) / max(1, round((x1 - x0) / (w * 1.9)) - 1) for i in range(max(1, round((x1 - x0) / (w * 1.9))))]]
def fortress(c, x, y, s=1.0, col=COAL, lit=(0,), t=0):
    """The Tower of London from the river side: the White Tower with four turrets, the wall, and a round tower at the corner (the one with the crown). About 1300 wide. y: the foot of the wall."""
    with At(c, x, y, s):
        for q in (-236, -84, 84, 236): turret(c, q, -330, 74, 190 if abs(q) > 100 else 150, col)
        slab(c, -260, -400, 260, -60, col, d=(-18, -12), lw=8); merlons(c, -260, 260, -400, col); [slab(c, -190 + 92 * i, -330 + 110 * j, -158 + 92 * i, -270 + 110 * j, INK, d=None, lw=4, rim=True) for i in range(5) for j in range(2)]; [slab(c, q - 11, -396, q + 11, -60, col, d=(-5, 0), lw=4) for q in (-130, 0, 130)]
        slab(c, -640, -150, 640, 10, col, d=(-16, -12), lw=8); merlons(c, -640, 640, -150, col); bricks(c, -620, -130, 620, 0, k=.18)
        for q, k in ((-600, 0), (600, 1)): slab(c, q - 92, -262, q + 92, 14, col, d=(-22, -10), lw=8); merlons(c, q - 98, q + 98, -262, col, 32, 30); [slab(c, q - 17 + z, -206, q + 17 + z, -146, PAPER if k in lit else INK, d=None, lw=5, rim=True) for z in (-40, 40)]
        ink(c, [(-56, 12), (-56, -74), (0, -112), (56, -74), (56, 12)], INK, smooth=False, d=None, lw=7, rim=True); [line(c, [(q, 10), (q, -84)], 5, PAPER) for q in (-28, 0, 28)]
def river(c, y, t, col=INK, rows=5):
    rect(c, 0, y, W, H, col); o = PAPER if dark(col) else INK; r = random.Random(4); line(c, [(x, y + 7 * math.sin(x * .013 + t * 1.7)) for x in range(-20, W + 60, 40)], 6, o, smooth=True)
    for j in range(rows):
        for i in range(9): x = (r.uniform(0, W + 300) + t * (22 + 14 * j) * (1 if j % 2 else -1)) % (W + 300) - 150; yy = y + 40 + (H - y) * (j / rows) ** 1.1; l = 60 + 24 * j; line(c, [(x - l, yy), (x - l * .3, yy - 7), (x + l * .3, yy + 4), (x + l, yy - 4)], 4 + j * .5, o, smooth=True)
def ground(c, y, col=INK): rect(c, 0, y, W, H, col); rect(c, 0, y, W, y + 9, PAPER if dark(col) else INK)
def panels(c, y=760, col=COAL, top=40):
    """A panelled room."""
    rect(c, 0, 0, W, H, INK); slab(c, -20, top, W + 20, y, col, d=None, lw=6)
    for i in range(7): x = 40 + 270 * i; slab(c, x, top + 60, x + 220, y - 190, col, d=(-8, -8), lw=5); slab(c, x, y - 150, x + 220, y - 40, col, d=(-8, -8), lw=5)
    slab(c, -20, y - 6, W + 20, y + 22, PAPER, d=None, lw=5); boards(c, y + 22, n=11)
def paperroom(c, y=760):
    """The same room by daylight."""
    rect(c, 0, 0, W, H, PAPER); [(line(c, box4(40 + 270 * i, 90, 260 + 270 * i, y - 190) + [(40 + 270 * i, 90)], 5, INK), line(c, box4(40 + 270 * i, y - 150, 260 + 270 * i, y - 40) + [(40 + 270 * i, y - 150)], 5, INK), tint(c, box4(232 + 270 * i, 96, 256 + 270 * i, y - 194), INK, 'dots', .4, 11)) for i in range(8)]; rect(c, 0, y - 8, W, y + 18, INK); boards(c, y + 18, INK, 11)
def window(c, x, y, w, h, lit=True, rain=False):
    slab(c, x - w / 2, y, x + w / 2, y + h, PAPER if lit else INK, d=None, lw=9, rim=True); o = INK if lit else PAPER
    with Clip(c, box4(x - w / 2, y, x + w / 2, y + h)): [line(c, [(x - w / 2 + (i - 6) * w / 5, y + h), (x - w / 2 + (i - 6) * w / 5 + h * .8, y)], 4, o) for i in range(14)]; [line(c, [(x + w / 2 - (i - 6) * w / 5, y + h), (x + w / 2 - (i - 6) * w / 5 - h * .8, y)], 4, o) for i in range(14)]
    line(c, [(x, y), (x, y + h)], 9, o)
def candle(c, x, y, s=1.0, t=0, h=90):
    with At(c, x, y, s): slab(c, -12, -h, 12, 0, PAPER, d=(-5, 0), lw=5); ink(c, [(-46, 0), (46, 0), (30, 16), (-30, 16)], GOLD, smooth=False, d=None, lw=5); w = 4 * math.sin(t * 9 + x); ink(c, [(w, -h - 62), (15, -h - 24), (0, -h - 6), (-15, -h - 24)], RED, d=None, lw=4); flat(c, [(w * .5, -h - 40), (7, -h - 20), (0, -h - 10), (-7, -h - 20)], PAPER, True)
def tablecloth(c, x0, x1, y, h=230, col=PAPER):
    ink(c, [(x0, y), (x1, y), (x1 + 26, y + h)] + [(x1 + 26 - (i + 1) * (x1 - x0 + 52) / 14, y + h - (18 if i % 2 == 0 else 0)) for i in range(13)] + [(x0 - 26, y + h)], col, smooth=False, d=(0, -12), lw=8); [line(c, [(q, y + 26), (q + (8 if i % 2 else -8), y + h - 20)], 4, INK if not dark(col) else PAPER) for i, q in enumerate(np.linspace(x0 + 60, x1 - 60, 9))]
def plate(c, x, y, s=1.0, food=None):
    with At(c, x, y, s): disc(c, 0, 0, 92, PAPER, 22, lw=6, d=(0, -7)); (food(c) if food else None)
def bird(c): ink(c, [(-60, -8), (-64, -50), (-20, -84), (40, -76), (66, -40), (56, -8)], RED, d=(-10, -10), lw=6); [ink(c, [(40, -30 + 14 * k), (104, -52 + 20 * k), (112, -38 + 20 * k), (50, -12 + 10 * k)], RED, d=None, lw=5) for k in (0, 1)]
def pie(c): ink(c, [(-80, -6), (-70, -44), (70, -44), (80, -6)], PAPER, smooth=False, d=(-10, -8), lw=6); ink(c, [(-78, -44), (0, -78), (78, -44)], PAPER, d=(-8, -8), lw=6); [line(c, [(q, -52), (q + 10, -64)], 5, INK) for q in (-30, 0, 24)]
def goblet(c, x, y, s=1.0, col=GOLD):
    with At(c, x, y, s): slab(c, -6, -50, 6, 0, col, d=None, lw=4); ink(c, [(-34, 0), (34, 0), (20, -12), (-20, -12)], col, d=None, lw=4); ink(c, [(-34, -124), (34, -124), (24, -58), (0, -46), (-24, -58)], col, d=(-8, -6), lw=5)
def niche(c, x, y, s=1.0, crown_=True, orb_=True, sc=True, shut=False, dim=False):
    """The recess in the wall, with bars in front, where the regalia stood. x, y: its middle; 620 x 560."""
    with At(c, x, y, s):
        slab(c, -340, -300, 340, 300, PAPER, d=(-14, -12), lw=9); ink(c, [(-280, 260), (-280, -120), (-150, -248), (150, -248), (280, -120), (280, 260)], INK, smooth=False, d=None, lw=8, rim=False)
        with Clip(c, [(-280, 260), (-280, -120), (-150, -248), (150, -248), (280, -120), (280, 260)]):
            if not dim: rays(c, 0, 60, 14, 0, 420, GOLD, k=.36, turn=.1)
            slab(c, -300, 150, 300, 280, RED, d=(0, -12), lw=6)
            if sc: sceptre(c, 20, 190, .50, -.03)
            if crown_: crown(c, -70, 100, .62)
            if orb_: orb(c, 170, 86, .52)
        if shut: [line(c, [(q, -240 + abs(q) * .35), (q, 260)], 15, INK) for q in range(-240, 260, 80)]; [line(c, [(q, -240 + abs(q) * .35), (q, 260)], 8, PAPER) for q in range(-240, 260, 80)]; [(line(c, [(-280, q), (280, q)], 15, INK), line(c, [(-280, q), (280, q)], 8, PAPER)) for q in (-60, 80)]
def archdoor(c, x, y, s=1.0, open_=0.0, col=RED, inside=None):
    """A front door in a stone wall. x, y: the middle of its foot; 330 x 620. open_: 0..1."""
    P_ = [(-165, 0), (-165, -470), (-100, -590), (0, -625), (100, -590), (165, -470), (165, 0)]
    with At(c, x, y, s):
        ink(c, [(-215, 0), (-215, -480), (-130, -640), (0, -690), (130, -640), (215, -480), (215, 0)], PAPER, smooth=False, d=(-12, -10), lw=8); [line(c, [(math.cos(a) * 172, -455 + math.sin(a) * 178), (math.cos(a) * 214, -455 + math.sin(a) * 226)], 5, INK) for a in [math.pi + i * math.pi / 8 for i in range(1, 8)]]; [line(c, [(k * 166, -90 * i), (k * 214, -90 * i)], 5, INK) for i in range(1, 6) for k in (-1, 1)]
        flat(c, P_, INK)
        if inside:
            with Clip(c, P_): inside(c)
        w = 1 - .86 * open_
        with At(c, -165, 0, 1, 0): 
            c.save(); c.scale(w, 1); q = [(a + 165, b) for a, b in P_]; ink(c, q, col, smooth=False, d=(-10, -8), lw=8, rim=False); [line(c, [(66 * i, -8), (66 * i, -500)], 5, INK) for i in range(1, 5)]; [line(c, [(0, h), (330, h)], 14, INK) for h in (-120, -430)]; ring(c, 262, -290, 28, 11, GOLD); c.restore()
def bed(c, x, y, s=1.0):
    """A four-poster from the side; head end on the left. 900 wide."""
    with At(c, x, y, s): [slab(c, q - 18, -720, q + 18, 0, PAPER, d=(-7, 0), lw=7) for q in (-430, 430)]; ink(c, [(-470, -720), (470, -720), (470, -650)] + [(470 - 94 * (i + 1), -650 + (34 if i % 2 == 0 else 0)) for i in range(9)] + [(-470, -650)], RED, smooth=False, d=(-10, -10), lw=8); ink(c, [(-412, -650), (-300, -650), (-330, -400), (-372, -200), (-412, -180)], RED, d=(-12, 0), lw=7); slab(c, -430, -210, 430, -60, COAL, d=(-10, -10), lw=8); ink(c, [(-412, -210), (-420, -262), (420, -262), (430, -210)], PAPER, smooth=False, d=(-8, -8), lw=7); ink(c, [(-400, -262), (-412, -330), (-330, -372), (-210, -346), (-190, -262)], PAPER, d=(-10, -8), lw=7)
def carcass(c, x, y, s=1.0, t=0, go=1.0):
    """A coach of the time, 620 wide, wheels turning."""
    with At(c, x, y + 4 * math.sin(t * 13) * go, s):
        line(c, [(-300, -150), (0, -96), (300, -150)], 14, PAPER, smooth=True); ink(c, [(-220, -170), (-250, -400), (-200, -440), (200, -440), (250, -400), (220, -170), (120, -130), (-120, -130)], COAL, d=(-18, -14), lw=9); ink(c, [(-226, -436), (-150, -486), (150, -486), (226, -436)], RED, d=(-12, -8), lw=7); slab(c, -92, -400, 92, -180, INK, d=(-8, -8), lw=6); slab(c, -70, -380, 70, -290, PAPER, d=None, lw=6); [disc(c, k * 160, -340, 40, PAPER, 46, lw=6) for k in (-1, 1)]; jewel(c, 0, -232, 26, GOLD)
    for wx, r in ((-250, 118), (260, 92)):
        with At(c, x + wx * s, y - r * s, s, t * 5 * go): ring(c, 0, 0, r, 26, INK); ring(c, 0, 0, r, 14, PAPER); [line(c, [(0, 0), (math.cos(a) * r, math.sin(a) * r)], 8, PAPER) for a in [i * math.pi / 5 for i in range(10)]]; dot(c, 0, 0, 20, RED)
def horse(c, x, y, s=1.0, t=0, go=1.0, col=COAL, flip=False, rider=None):
    """A horse from the side, 420 wide. y: the ground. rider(c): drawn on its back, at the saddle."""
    with At(c, x, y - 7 * abs(math.sin(t * 7)) * go * s, s, 0, -s if flip else s):
        for i, bx in enumerate((-128, -96, 92, 122)):
            ph = t * 7 + (0, math.pi, math.pi * .5, math.pi * 1.5)[i]; sw = math.sin(ph) * 34 * go; kx = bx + sw * .6; ky = -92 - max(0, math.cos(ph)) * 16 * go; fx = bx + sw * 1.1 - max(0, math.cos(ph)) * 20 * go
            ink(c, [(bx - 24, -190), (bx + 24, -190), (kx + 15, ky), (fx + 13, -12), (fx - 13, -12), (kx - 15, ky)], INK if i % 2 else col, smooth=False, d=(-7, 0), lw=5); ink(c, [(fx - 15, 0), (fx - 13, -20), (fx + 13, -20), (fx + 24, 0)], INK, smooth=False, d=None, lw=4)
        q = math.sin(t * 2.2 + 1) * 10; line(c, [(-176, -250), (-226, -210 + q), (-214, -110 + q)], 30, PAPER, smooth=True); line(c, [(-176, -250), (-226, -210 + q), (-214, -110 + q)], 20, INK, smooth=True)
        ink(c, [(-180, -250), (-120, -286), (0, -268), (100, -288), (160, -250), (150, -180), (60, -160), (-90, -164), (-168, -190)], col, d=(-16, -14), lw=7)
        n = math.sin(t * 7) * 6 * go; ink(c, [(96, -276), (176, -372 + n), (206, -424 + n), (222, -390 + n), (290, -340 + n), (300, -306 + n), (262, -300 + n), (212, -322 + n), (172, -210)], col, d=(-14, -10), lw=7); dot(c, 226, -368 + n, 6, PAPER); line(c, [(108, -290), (168, -384 + n), (200, -418 + n)], 16, INK, smooth=True); line(c, [(276, -320 + n), (150, -300), (60, -330)], 5, RED)
        if rider: rider(c)
def saddle(name, **k):
    """A rider for horse(): one of the folk, cut off at the hip, with a leg over the side."""
    def fn(c):
        with Clip(c, box4(-400, -900, 400, -262)): folk(c, name, 0, -20, 620, armR=(48, 40), armL=(48, 40), **k)
        ink(c, [(-46, -268), (40, -268), (64, -180), (74, -110), (30, -104), (6, -190)], INK, d=(-8, -6), lw=6)
    return fn
def spaniel(c, x, y, s=1.0, t=0, flip=False, sit=False, look=0):
    """One of the King's dogs. 230 wide."""
    with At(c, x, y, s, 0, -s if flip else s):
        w = 12 * math.sin(t * 11); line(c, [(-92, -84), (-128, -120 + w), (-116, -150 + w)], 24, INK, smooth=True); line(c, [(-92, -84), (-128, -120 + w), (-116, -150 + w)], 15, PAPER, smooth=True); [slab(c, q - 13, -56, q + 13, 0, PAPER, d=(-4, 0), lw=5) for q in (-74, -44, 40, 66)]
        ink(c, [(-100, -70), (-92, -116), (0, -122), (78, -112), (88, -62), (0, -44)], PAPER, d=(-9, -8), lw=6); flat(c, [(-70, -112), (-10, -120), (-6, -80), (-54, -76)], RED, True)
        with At(c, 96, -148, 1, .08 * math.sin(t * 3) + look): disc(c, 0, 0, 48, PAPER, 44, lw=6); ink(c, [(24, -4), (66, 4), (66, 26), (26, 30)], PAPER, d=(-4, -4), lw=5); disc(c, 66, 8, 10, INK, d=None); dot(c, 18, -10, 7, INK); ink(c, [(-34, -34), (4, -36), (-4, 24), (-30, 56), (-52, 30)], RED, d=(-6, -6), lw=5)
def chain_(c, x0, y0, x1, y1, n=9): [ring(c, lerp(x0, x1, (i + .5) / n), lerp(y0, y1, (i + .5) / n) + 40 * math.sin(math.pi * (i + .5) / n), 14, 7, PAPER) for i in range(n)]
def purse(c, x, y, s=1.0, tx='500', col=GOLD):
    with At(c, x, y, s): ink(c, [(-50, -150), (50, -150), (36, -110), (120, -20), (130, 80), (70, 130), (-70, 130), (-130, 80), (-120, -20), (-36, -110)], col, d=(-16, -14), lw=8); line(c, [(-46, -112), (46, -112)], 13, RED); (put(c, tx, 0, 74, 100, INK, font='Anton') if tx else None)
def paperslip(c, x, y, w, h, lines, rot=0, size=56, k=1.0, seal=False, torn=False):
    """A sheet in old print."""
    with At(c, x, y, k, rot):
        sheet(c, 0, 0, w, h)
        yy = -h / 2 + size * 1.5
        for s in lines:
            it = s.startswith('/'); r_ = s.startswith('!'); fell(c, s.lstrip('/!'), 0, yy, size, RED if r_ else INK, it=it); yy += size * 1.22
        if seal: disc(c, w * .32, h * .34, 52, RED, lw=6); star5(c, w * .32, h * .34, 26)
def star5(c, x, y, r, col=PAPER): flat(c, [(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5)) for i in range(10)], col)

# ---------- the plan of the Tower ----------
WAYOUT = [(1330, 250), (1210, 360), (1010, 430), (930, 560), (900, 668), (640, 676), (420, 690), (330, 760), (420, 838), (800, 846), (1200, 842), (1500, 838), (1640, 820), (1730, 740)]
def plan(c, t=0, names=True):
    """The fortress from above: two walls, the moat, the wharf and the river. North is up."""
    rect(c, 0, 0, W, H, INK); rect(c, 0, 878, W, H, INK); [line(c, [(x + (t * 24) % 120 - 60, 914 + 30 * j), (x + 60 + (t * 24) % 120 - 60, 914 + 30 * j)], 5, PAPER) for j in range(5) for x in range(-60 + 50 * (j % 2), W + 60, 170)]
    ink(c, [(250, 70), (1500, 60), (1600, 780), (230, 786)], PAPER, smooth=False, d=None, lw=6); tint(c, [(250, 70), (1500, 60), (1600, 780), (230, 786)], INK, 'hatch', .22, 15)          # the moat
    ink(c, [(380, 150), (1390, 130), (1470, 716), (370, 720)], COAL, smooth=False, d=(-12, -12), lw=9, rim=True); slab(c, 200, 800, 1580, 876, COAL, d=(0, -8), lw=6)
    ink(c, [(520, 236), (1300, 220), (1360, 622), (500, 630)], INK, smooth=False, d=None, lw=9, rim=True)
    for x, y in ((520, 236), (900, 228), (1360, 622), (500, 630), (930, 626), (510, 430), (1336, 420)): disc(c, x, y, 38, COAL, lw=6)
    disc(c, 1306, 224, 54, RED, lw=8); slab(c, 800, 330, 1040, 510, PAPER, d=(-10, -10), lw=8); [disc(c, x, y, 24, PAPER, lw=5) for x in (800, 1040) for y in (330, 510)]
    slab(c, 280, 716, 380, 804, PAPER, d=None, lw=6); [line(c, [(286, 730 + 14 * i), (374, 730 + 14 * i)], 4, INK) for i in range(6)]
    [slab(c, x, y, x + 60, y + 46, PAPER, d=(-7, -7), lw=5) for x, y in ((1690, 640), (1780, 690), (1700, 560), (1800, 590))]; slab(c, 1584, 786, 1606, 890, RED, d=None, lw=5)
    if names: put(c, 'WHITE TOWER', 920, 430, 34, INK); label(c, 'THE CROWN', 1500, 200, 38, col=PAPER, paper=RED); label(c, 'DRAWBRIDGE', 150, 752, 32); label(c, 'WHARF', 760, 842, 32); label(c, 'IRON GATE', 1560, 740, 30); label(c, "ST KATHARINE'S", 1770, 500, 32); put(c, 'RIVER THAMES', 420, 960, 40, PAPER)
