"""Long 9, part 1: the opening on the roof, and the town before the rain. Everything that saves them is in these pictures: eight roofs of one height, one ladder, a porch without a house, a game."""
from L9_base import *
from rhymesets import *

# ---------------- sets by day (used again at the end) ----------------
FRONTS = ('TOWN HALL', 'FEED', 'BANK', 'LIBRARY', 'BAKERY', 'FIRE DEPT')
def front9(c, x, i, y0=150, y1=790, w=600):
    """One of the eight, from the street."""
    ink = inkk(); col = ('A8563F', 'B5614C', 'B26A4A')[i % 3]; rr(c, x, y0, w, y1 - y0, 4); fs(c, col, 10); c.save(); rr(c, x, y0, w, y1 - y0, 4); c.clip(); R = random.Random(i)
    for r in range(int((y1 - y0) / 32)):
        line(c, [(x, y0 + 32 * r), (x + w, y0 + 32 * r)], 2.5, ink, .16)
        for q in range(12): line(c, [(x + q * 56 + (28 if r % 2 else 0), y0 + 32 * r), (x + q * 56 + (28 if r % 2 else 0), y0 + 32 * r + 32)], 2.5, ink, .12)
    c.restore(); rr(c, x - 12, y0 - 24, w + 24, 40, 8); fs(c, 'DCCFB8', 9)
    for r in range(2):
        for q in range(4): wx, wy = x + 58 + q * 134, y0 + 66 + r * 160; rr(c, wx, wy, 82, 110, 10); fs(c, '8FC4DC' if AMB[0] > .8 else '2A3566', 8); line(c, [(wx + 41, wy + 4), (wx + 41, wy + 106)], 6, ink); line(c, [(wx + 4, wy + 52), (wx + 78, wy + 52)], 6, ink); rr(c, wx - 10, wy + 106, 102, 18, 5); fs(c, 'DCCFB8', 7)
    n = FRONTS[i % 6]; tl = tw(n, 50) + 60; rr(c, x + w / 2 - tl / 2, y0 + 392, tl, 74, 10); fs(c, 'FFF6E0' if i else 'F2C14E', 8); text(c, n, x + w / 2, y0 + 447, 50, INK)
    if i == 5: rr(c, x + 150, y1 - 164, 300, 164, 6); fs(c, 'E0463A', 9); [line(c, [(x + 150, y1 - 164 + 41 * k), (x + 450, y1 - 164 + 41 * k)], 5, ink, .5) for k in (1, 2, 3)]
    else: rr(c, x + w / 2 - 62, y1 - 168, 124, 168, 8); fs(c, ('4C6A86', '8A6A4C', '4E9A5A', '7A4A5E', 'E58AA8')[i % 5], 9); line(c, [(x + w / 2, y1 - 164), (x + w / 2, y1)], 6, ink); [((rr(c, x + 60 + k * 340, y1 - 150, 140, 104, 8)), fs(c, 'BFE0EA' if AMB[0] > .8 else '3A4A7A', 8)) for k in (0, 1)]
def ladder9(c, x, y0, y1, w=74, rot=0.0, n=9):
    with At(c, x, y0, 1, rot): L_ = y1 - y0; [(line(c, [(k * w / 2, 0), (k * w / 2, L_)], 17, inkk()), line(c, [(k * w / 2, 0), (k * w / 2, L_)], 8, Q('D9A85A'))) for k in (-1, 1)]; [(line(c, [(-w / 2, L_ * (i + .5) / n), (w / 2, L_ * (i + .5) / n)], 15, inkk()), line(c, [(-w / 2, L_ * (i + .5) / n), (w / 2, L_ * (i + .5) / n)], 7, Q('D9A85A'))) for i in range(n)]
def street9(c, t, tod='day9', first=0, n=3, x0=-20, toad=None, court=None, spoon=False, wet=0.0, clouds=True):
    """The main street seen from across the road. The hopscotch lies on the ground in front."""
    sky3(c, tod, 560, t, ((120, 150, 380, 80, 2, 6), (1250, 110, 460, 90, 5, 4)) if clouds else ()); [front9(c, x0 + 660 * i, (first + i) % 6) for i in range(n)]
    c.rectangle(-60, 786, W + 120, 40); fs(c, 'D9CDBE', 8); g = cairo.LinearGradient(0, 826, 0, H); q = Q(OC[tod]['road']); g.add_color_stop_rgb(0, *mix(q, (1, 1, 1), .06)); g.add_color_stop_rgb(1, *mix(q, INK, .22)); c.set_source(g); c.rectangle(-60, 826, W + 120, 300); c.fill()
def flatcourt9(c, x, y, q=190, ky=.27, **k):
    """The hopscotch, lying on the street."""
    c.save(); c.translate(x, y); c.scale(1, ky); court9(c, 0, 0, q, **k); c.restore()
def spot9(col, y=0): return {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6.4}[col] + .5
def hopper9(p, both=(2, 4, 6)):
    """p: how many hops somebody has done, with parts. -> (column as a number, height 0..1, both feet?)"""
    i = int(math.floor(p)); f = p - i; a, b = max(0, min(6, i)), max(0, min(6, i + 1)); g = clamp((f - .18) / .74); return lerp(spot9(a), spot9(b), ease(g)) if b != a else spot9(a), 4 * g * (1 - g) if b != a else 0.0, (a if g < .5 else b) in both
def kidhop9(c, x0, y0, q, p, s, kid, t, dy=26, who=None, **k):
    """A child on its way through the hopscotch on the street."""
    cx, h, two_ = hopper9(p); x = x0 + cx * q; y = y0; oval(c, x, y + 4, s * .13 * (1 - .3 * h), s * .035); fillc(c, (0, 0, 0), .25); f = ((-.11, 0), (.11, 0)) if two_ else ((-.02, 0), (.02, -.17)); a = -.10 - .16 * h
    (who or mabel9)(c, x, y - h * s * .24, s, t, kid=kid, feet=f, hands=((-.24, a), (.24, a)), mood='laugh', **k) if who is None else who(c, x, y - h * s * .24, s, f, a)
def porch9(c, t, tod='day9', chair=True, night_=False, rock=None, lit=0.0, who='birdie', **bk):
    """Birdie's front porch. Her chair stands at (900, 800)."""
    sky3(c, tod, 620, t, ((1300, 200, 420, 80, 3, 5),) if tod in ('day9', 'fut9') else ()); ink = inkk(); P = OC[tod]; c.rectangle(-40, 640, W + 80, 500); fillc(c, P['floor']); [flat_house9(c, x, 650, s, i, tod) for x, s, i in ((1480, 190, 3), (1700, 220, 1), (1880, 180, 5))]; c.rectangle(-40, 640, W + 80, 14); fillc(c, mix(rgb(P['floor']), INK, .15))
    rr(c, 180, 60, 1160, 780, 6); fs(c, 'D7C6E2', 12); [line(c, [(186, 60 + 40 * i), (1334, 60 + 40 * i)], 3, ink, .16) for i in range(1, 19)]
    rr(c, 330, 330, 220, 480, 10); fs(c, '4C6A86', 11); rr(c, 366, 372, 148, 170, 10); fs(c, 'BFE0EA' if AMB[0] > .8 and not lit else 'FFD98A' if lit else '2A3566', 9); disc(c, 520, 590, 13); fs(c, 'F2C14E', 6)
    rr(c, 700, 240, 400, 270, 10); fs(c, 'FFFDF6', 11); rr(c, 722, 262, 356, 226, 6); fs(c, 'A8D4E4' if AMB[0] > .8 and not lit else 'FFD98A' if lit else '2A3566', 8); line(c, [(900, 262), (900, 488)], 8, ink); [(sv(c, f'M{900 + k * 178} 262 C{900 + k * 120} 330 {900 + k * 120} 420 {900 + k * 170} 488 L{900 + k * 178} 488 Z'), fs(c, 'F2A6B0', 7)) for k in (-1, 1)]
    c.rectangle(120, 806, 1300, 40); fs(c, 'B98A5C', 10); c.rectangle(120, 846, 1300, 90); fs(c, '8A5E40', 10); [line(c, [(160 + 60 * i, 850), (160 + 60 * i, 932)], 5, ink, .4) for i in range(21)]; [(rr(c, 1420, 846 + 40 * i, 150 + 44 * i, 44, 4), fs(c, 'B98A5C', 9)) for i in range(3)]
    c.rectangle(90, 20, 1360, 60); fs(c, '4C6A86', 11)
    a = rocker9(c, 900, 806, 430, t, .06 * math.sin(t * 1.9) if rock is None else rock, who=who, **bk) if chair else None
    [(rr(c, x, 80, 34, 730, 6), fs(c, 'FFFDF6', 9)) for x in (150, 1376)]; rr(c, 150, 640, 180, 20, 6); fs(c, 'FFFDF6', 8); rr(c, 1120, 640, 276, 20, 6); fs(c, 'FFFDF6', 8); [(rr(c, x, 656, 16, 152, 4), fs(c, 'FFFDF6', 7)) for x in (190, 240, 290, 1150, 1200, 1250, 1300, 1350)]
    for x in (1190, 1290): line(c, [(x, 640), (x + 4, 560)], 9, Q('4E9A56')); [(oval(c, x + 4 + 24 * math.cos(b), 540 + 24 * math.sin(b), 13, 10, b), fs(c, 'FFC83A', 4)) for b in [i * math.pi / 4 for i in range(8)]]; disc(c, x + 4, 540, 17); fs(c, '7A4A2A', 6)
    return a
def flat_house9(c, x, y, s, i, tod):
    poly(c, [(x - s * .42, y), (x - s * .42, y - s * .42), (x, y - s * .74), (x + s * .42, y - s * .42), (x + s * .42, y)]); fs(c, WALLS[i % 10], s * .03); line(c, [(x - s * .50, y - s * .37), (x, y - s * .76), (x + s * .50, y - s * .37)], s * .11, inkk()); line(c, [(x - s * .50, y - s * .37), (x, y - s * .76), (x + s * .50, y - s * .37)], s * .065, Q(ROOFS[i % 8])); rr(c, x - s * .10, y - s * .26, s * .20, s * .26, 4); fs(c, '6A4A3A', s * .025)
def ridgelegs9(s, dy, k):
    """How far each leg of cow9 (s high, her y is dy under the tip of the gable) must go up (or, below 0, down) so that every hoof stands on a roof this steep."""
    return tuple((dy + 10 + 39 * math.hypot(1, k) - k * s * abs(x)) / (.30 * s - k * s * b) for x, b in ((-.38, .18), (-.50, .18), (.20, .12), (.32, .12)))
def gable9(c, t, tod, wy=850, ax=960, ay=430, k=.62):
    """His house from the front: one gable, no window up there, and water up to the roof."""
    ink = inkk(); w = 620; yb = ay + w * k; poly(c, [(ax - w, 1100), (ax - w, yb), (ax, ay), (ax + w, yb), (ax + w, 1100)]); fs(c, 'F0D27E', 13); c.save(); poly(c, [(ax - w, 1100), (ax - w, yb), (ax, ay), (ax + w, yb), (ax + w, 1100)]); c.clip(); [line(c, [(ax - w, ay + 46 * i), (ax + w, ay + 46 * i)], 4, ink, .22) for i in range(1, 16)]; c.restore()
    P = [(ax - w - 100, yb + 100 * k), (ax, ay - 10), (ax + w + 100, yb + 100 * k)]; line(c, P, 78, ink); line(c, P, 54, Q('B4524A')); chimney9(c, ax + 330, ay + 330 * k - 10, 170, 104)

# ---------------- the opening ----------------
def o_cow(c, t, u, d):
    fl = flash9(t, FLASHES); z = eas(u, d, 1.0, 1.10)
    with light_('rain9', .58 + .35 * fl), Look(c, 960, 520, z, box=(0, 0, W, H)):
        farview9(c, t, 'rain9', level=14.5, lit=.12); wash(c, (.7, .85, 1), .25 * fl); roof9(c, t, 'rain9', flash=fl); chimney9(c, 560, RY9, 200); cow9(c, 1010, RY9 + 6, 500, t, look=(.0, .15), blink=bl(t)); hero(c, 420, RY9 + 6, 330, hands=((.12, .06), (.30, .02)), lean=-.12, mood='shock', look=(.9, -.1)); sea9(c, t, 'rain9', 880)
    storm9(c, t, .55, flash=.6 * fl); vignette(c, .5)
def o_kids(c, t, u, d):
    with light_('day9'), Look(c, 960, 560, 1.06, box=(0, 0, W, H)):
        street9(c, t, first=0, n=3, x0=-300); flatcourt9(c, 250, 884, 200); p = (t - S0('h1')) / .50
        for i, (k, o) in enumerate(((0, 0.4), (1, -1.6), (3, -3.4))): kidhop9(c, 250, 896, 200, max(-1, p + o + 3) % 8 - .0, 390, k, t) if p + o + 3 > 0 else None
def o_chalk(c, t, u, d):
    s = clamp(u / 2.0)
    with light_('day9'):
        asphalt9(c); dusty(c, lambda c: (c.translate(960, 560), c.scale(330, 330), ccow(c, t if s >= 1 else 0, s, .055))); hx, hy = chalkpos9(s); k = clamp((1.12 - s) * 9) if s >= 1 else 1; hx += (1 - k) * 700
        with At(c, 960 + 330 * hx, 560 + 330 * hy, 1, .22): line(c, [(0, 0), (54, 0)], 30, INK); line(c, [(4, 0), (54, 0)], 18, CHALK); line(c, [(96, 40), (2100, 1300)], 150, INK); line(c, [(96, 40), (2100, 1300)], 120, rgb('F6C93A')); disc(c, 78, 18, 58); fs(c, SKM, 13); [(rr(c, 20, -34 + 26 * i, 62, 30, 14), fs(c, SKM, 9)) for i in range(3)]
        vignette(c, .22)
def chalkpos9(s):
    """Where the chalk is while the cow is being drawn."""
    K = [(0, (-.72, .95)), (.06, (-.72, .30)), (.14, (.72, .30)), (.22, (.72, .95)), (.28, (-.6, .2)), (.33, (0, -.22)), (.40, (.95, .32)), (.48, (.1, .7)), (.55, (.45, .55)), (.62, (-.2, -.58)), (.72, (.3, -.3)), (.8, (.6, -.7)), (.9, (.5, -.65)), (1.0, (-.62, -.3))]
    for (a, p), (b, q) in zip(K, K[1:]):
        if s <= b: v = (s - a) / (b - a); return lerp(p[0], q[0], v), lerp(p[1], q[1], v)
    return K[-1][1]
def o_match(c, t, u, d):
    fl = flash9(t, FLASHES); a = ease((u - .22) / .30); q = A('h3', 7)      # "And there's a cow"
    if a < 1:
        with light_('day9', 1 - .5 * min(1, u / .3)): asphalt9(c, wet=.6); dusty(c, lambda c: (c.translate(960, 560), c.scale(330, 330), ccow(c, 0, 1, .055))); raindots9(c, t)
    if a > 0:
        c.push_group(); z = eas(u, d, 1.0, 1.07)
        with light_('rain9', .60 + .35 * fl), Look(c, 960, 500, z, box=(0, 0, W, H)):
            farview9(c, t, 'rain9', eye=(-190, -96, 24), to=(-260, 300, 20), level=14.5, lit=.12); wash(c, (.7, .85, 1), .25 * fl); gable9(c, t, 'rain9'); cow9(c, 960, 432, 330, t, look=(0, .2), blink=bl(t, 1), legs=ridgelegs9(330, 2, .62)); sea9(c, t, 'rain9', 838)
        storm9(c, t, .55, flash=.6 * fl); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
    vignette(c, .4)
def o_four(c, t, u, d):
    with light_('rain9', .82), Look(c, eas(u, d, 900, 1180), 540, 1.0):
        c.translate(-400, 0); asphalt9(c, wet=.8); c.translate(W, 0); asphalt9(c, wet=.8); c.translate(-W + 400, 0)
        for j, f in enumerate(DRAW9): x = 100 + 440 * j; dusty(c, lambda c: (c.translate(x, 450), c.scale(170, 170), f(c, t, 1, .055)), 1 if j else .4, 4); dusty(c, lambda c: chsign(c, str(j + 1), x, 790, 150, CYEL if j == 0 else CHALK), 1 if j else .4)
    c.save(); raindots9(c, t, 110); c.restore(); storm9(c, t, .35, .05); vignette(c, .5)
def o_title(c, t, u, d):
    fl = flash9(t, FLASHES)
    with light_('rain9', .55 + .3 * fl): cam = mixcam(((-420, -560, 78), (-150, -60, 26), 46), ((-390, -500, 70), (-150, -60, 26), 46), ease(u / d)); town9(c, cam, 14.5, 'rain9', t, lit=.10, extras=[(None, HOME9[0] + 4, HOME9[1], 17.5, lambda c, x, y, k: cow9(c, x, y + 2, 11 * k, t))])
    storm9(c, t, .5, flash=.6 * fl); wash(c, (.02, .03, .08), .34); g = cairo.LinearGradient(0, 360, 0, 560); [g.add_color_stop_rgb(p, *rgb(q)) for p, q in ((0, 'FFE79A'), (.45, 'FFC23D'), (1, 'FF6438'))]
    with Cam(c, max(.02, popt(u, .10, .26, 1.5)) * lin(u, d, 1, 1.03), 960, 440, rot=-.02 * (1 - ease(u / .3))): text(c, 'CAN YOU MAKE IT TO', 960, 360, 118, PAPER, stroke=17, track=2); text(c, 'MORNING?', 960, 565, 220, source=g, stroke=24, track=2)

# ---------------- the town, two weeks ago ----------------
def welcome9(c, x, y, pop='611', lake=True):
    """The sign at the edge of town."""
    [(line(c, [(x + k * 210, y - 60), (x + k * 210, y + 330)], 34, inkk()), line(c, [(x + k * 210, y - 60), (x + k * 210, y + 330)], 18, Q('8A5E40'))) for k in (-1, 1)]; rr(c, x - 320, y - 190, 640, 300, 34); fs(c, '2E8FB0', 13); rr(c, x - 296, y - 166, 592, 252, 24); c.set_source_rgb(*Q('FFFDF6')); c.set_line_width(7); c.stroke(); text(c, 'WELCOME TO', x, y - 104, 40, Q('FFF3D0')); text(c, 'LAKESIDE', x, y - 4, 112, Q((1, 1, 1))); text(c, f'POP. {pop}', x + 110, y + 62, 44, Q('FFE07A'))
    with At(c, x - 150, y + 44, 120): trout9(c, 0, 0, 1.3, 0, lid=0)
def a_lake(c, t, u, d):
    q = A('a1', 10) - .1; no = t >= q      # "There's no lake."
    with light_('day9'), Look(c, *((960, 540, eas(u, q - t + u, 1.0, 1.05)) if not no else (1140, 560, 1.18)), box=(0, 0, W, H)):
        sky3(c, 'day9', 640, t, ((200, 230, 480, 100, 2, 8), (1300, 160, 560, 100, 5, 6))); c.rectangle(-40, 640, W + 80, 500); fillc(c, OC['day9']['corn']); cornfield9(c, 700, t, 'day9', 3, 120); c.rectangle(-40, 730, W + 80, 420); fillc(c, 'CBB98A'); c.rectangle(-40, 800, W + 80, 180); fl8(c, '6E6A78'); [(c.rectangle(x, 884, 110, 12), fl8(c, 'FFE07A')) for x in range(-20, 1960, 220)]; welcome9(c, 620, 380); rr(c, 1500, 560, 260, 96, 10); fs(c, 'FFFDF6', 9); line(c, [(1630, 656), (1630, 760)], 18, inkk()); text(c, 'NO DIVING', 1630, 625, 46, Q('D9434A'))
        x = eas(u, 1.9, 300, 1120); w = u < 1.9; ph = u * 9; hero(c, x, 868, 420, feet=((.14 * math.cos(ph), -.05 * max(0, math.sin(ph))), (-.14 * math.cos(ph), -.05 * max(0, -math.sin(ph)))) if w else None, hands=((-.15, .19), (.13, -.17)) if no else None, mood='calm', look=(math.sin((t - q) * 3.4) if no else .6, 0), blink=bl(t)); sv(c, 'M0 0 Z')
        if no: tx = 1960 - 420 * (t - q); [(c.save(), c.translate(tx, 820 - 60 * abs(math.sin((t - q) * 5))), c.rotate(-(t - q) * 6), [line(c, ring_(0, 0, 18 + 12 * i, 40 - 6 * i, i, i + 5, 14), 5, rgb('9A7A4A')) for i in range(4)], c.restore())]
def a_brick(c, t, u, d):
    with light_('day9'): cam = mixcam(((-470, -470, 210), (120, 10, 0), 40), ((-150, -400, 128), (150, 0, 14), 42), ease(u / d)); town9(c, cam, 0, 'day9', t, extras=[(None, TOAD[0], TOAD[1], 0, lambda c, x, y, k: toad9(c, x, y, 13 * k, 0, t))], clouds=((200, 60, 420, 80, 3, 6), (1200, 90, 520, 90, 6, 5)))
    for i, (x, y, n) in enumerate(SQ):      # their names
        k = popt(u, .5 + .16 * i, .22); sx, sy, q = cam.pt(x + BR / 2, y + BR / 2, 46); label9(c, SIGNS9[i], sx, sy - 6, 30, k)
def label9(c, s, x, y, size=52, k=1.0, col=PAPER, bg=INK, rot=0.0, pad=26):
    if k < .02: return
    w = tw(s, size) + 2 * pad
    with At(c, x, y, k, rot): rr(c, -w / 2, -size * .72, w, size * 1.44, size * .5); fill_stroke(c, bg if isinstance(bg, tuple) else rgb(bg), 5, PAPER if bg == INK else INK); text(c, s, 0, size * .36, size, col)
def a_ladder(c, t, u, d):
    with light_('day9'), Look(c, eas(u, d, 900, 980), 520, eas(u, d, 1.08, 1.16), box=(0, 0, W, H)):
        street9(c, t, first=5, n=1, x0=-110); c.rectangle(500, 126, 30, 664); fs(c, '8A4638', 9); c.rectangle(530, 126, 640, 664); fs(c, 'B5614C', 10); [line(c, [(530, 158 + 32 * r), (1170, 158 + 32 * r)], 2.5, inkk(), .16) for r in range(20)]; rr(c, 500, 122, 690, 40, 8); fs(c, 'DCCFB8', 9); ladder9(c, 850, 250, 700); [(rr(c, 802, y_, 96, 16, 5), fs(c, '3A3F52', 6)) for y_ in (300, 610)]; cornfield9(c, 800, t, 'day9', 5, 170, x0=1210)
        hero(c, 1050, 880, 400, facing=-1, hands=((-.16, .20), (.10, -.10)), look=(-.8, -.7), mood='calm', blink=bl(t)); label9(c, 'ONLY LADDER', 850, 216, 42, popt(t, A('a2', len(L['a2'].words) - 2)))
def a_toad(c, t, u, d):
    q, r = A('a3', 4) - .1, A('a3', 6) - .1; z = 1.0 if t < q else 1.5 if t < r else 1.06; y = 540 if t < q else 505 if t < r else 560
    with light_('day9'), Look(c, 960, y, z + .03 * u, box=(0, -200, W, H)):
        c.save(); c.translate(0, -200); vgrad(c, [(0, OC['day9']['sky'][0]), (1, OC['day9']['sky'][0])], 0, 220, W, 220); c.restore(); street9(c, t, first=0, n=3, x0=-330); P = sagline((60, 120), (1860, 120), 60, 26); line(c, P, 5, INK); [(poly(c, [(a[0], a[1]), (b[0], b[1]), ((a[0] + b[0]) / 2, a[1] + 54)]), fs(c, ('F2C14E', '78B454', '4A78B8')[i % 3], 5)) for i, (a, b) in enumerate(zip(P, P[1:]))]
        toad9(c, 960, 850, 760, 0, t, plate=None); hero(c, 400, 930, 380, hands=((-.15, .19), (.15, .19)) if t < r else ((-.22, .02), (.22, .02)), look=(.8, -.9) if t < r else (.7, -.1), mood='calm' if t < r else 'smug', blink=bl(t)); zed(c, 1500, 930, 380, PEOPLE9[5], t, 0.0, look=(-.7, -.2), hands=((-.24, .02), (.24, .02)) if t >= r else None, face=-1); mabel9(c, 1290, 940, 270, t, kid=1, look=(-.7, -.8), facing=-1, mood='laugh')
def a_porch(c, t, u, d):
    with light_('gold9'): cam = mixcam(((250, -300, 26), (470, 0, 30), 50), ((420, -250, 34), (500, 0, 32), 50), ease(u / d)); town9(c, cam, 0, 'gold9', t, trees=False, extras=[(None, 600 - 9 * i, -4, PIERZ, lambda c, x, y, k, i=i: folk9(c, x, y, 6 * k, i + 3, t)) for i in range(5)])
    c.save(); cornfield9(c, 1090, t, 'gold9', 7, 330, step=64); c.restore()
def a_porch2(c, t, u, d):
    with light_('gold9'), Look(c, eas(u, d, 860, 1010), 540, 1.08, box=(-80, 0, 2000, H)):
        c.save(); c.translate(0, 0); sky3(c, 'gold9', 880, t, ((100, 300, 520, 70, 2, 5), (900, 200, 700, 70, 5, 4))); sun3(c, 1480, 700, 84); c.rectangle(-100, 860, W + 200, 300); fillc(c, OC['gold9']['corn2']); cornfield9(c, 940, t, 'gold9', 2, 120); pierside9(c, 470, t, 'gold9', x1=1560, foot=1060)
        for x, p in ((1500, None), (1250, 7), (1160, 12)):
            if p is None: seat9(c, 'him', x, 470, 330, 1, t=t, mood='calm', look=(.6, .1), blink=bl(t))
            else: zed(c, x, 470 + 330 * .40, 330, PEOPLE9[p], t, 0.0, feet=((.10, -.02), (.20, .02)), look=(.5, .1), mood='happy')
        cornfield9(c, 1080, t, 'gold9', 3, 190); c.restore()
def seat9(c, who, x, ytop, s=330, facing=1, cr=.25, **k):
    """Somebody on an edge, from the side: hip on it, legs hanging."""
    k.setdefault('t', 0); tt = k.pop('t'); y = ytop + s * (.32 - cr * .16) - s * .02; f = ((facing * .13, 0), (facing * .20, 0))
    if who == 'him': hero(c, x, y, s, feet=f, crouch=cr, facing=facing, **k)
    elif who == 'birdie': birdie9(c, x, y, s, tt, feet=f, crouch=cr, facing=facing, lean=.02, **k)
    else: mabel9(c, x, y, s, tt, kid=who, feet=f, crouch=cr, facing=facing, **k)
def a_hop(c, t, u, d):
    q = A('a5', 5) - .1      # "right where their grandmas hopped"
    with light_('day9'), Look(c, 960, 560, eas(u, d, 1.04, 1.12), box=(0, 0, W, H)):
        street9(c, t, first=0, n=3, x0=-300); flatcourt9(c, 250, 884, 200); p = u / .55 + 2.2
        if t > q:      # the ones who hopped here before
            a = .80 * math.sin(math.pi * clamp((t - q) / (S1('a5') - q + .3)))
            for i, o in enumerate((1.5, 4.0)): c.push_group(); kidhop9(c, 250, 880, 200, (p + o) % 8, 380, (3, 1)[i], t); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1, a * 1.25)); c.set_source_rgba(.93, .78, .55, a * .72); c.mask(g)
        [kidhop9(c, 250, 896, 200, (p + o) % 8, 390, k, t) for k, o in ((0, 0), (4, 5.0), (2, 2.6))]; hero(c, 1700, 900, 400, facing=-1, look=(-.8, .1), mood='happy', hands=((-.10, .06), (.10, .05)))
SONGT = S0('k2a') + SINGLEAD
def a_song(c, t, u, d):
    """The whole rhyme, one drawing for each line, and a pair of boots that never misses a beat."""
    b = (t - SONGT) / SB; q = 236; X = lambda b: 420 + q * b; cx = X(clamp(b, -.5, 17.4)) + 330; ln = [(j * 4 + 1.6) for j in range(5)]
    with light_('day9'):
        c.save(); c.translate(-(cx % W), 0); asphalt9(c); c.translate(W, 0); asphalt9(c); c.restore()
        with Look(c, cx, 540, 1.0):
            for j, f in enumerate(DRAW9):
                x = X(4 * j + 1.6)
                if abs(x - cx) > 1500: continue
                s = clamp((b - 4 * j + .7) / .95); bump = .10 * hopk(clamp((b - 4 * j - 1.0) / .5) * .999) if j < 4 else 0; dusty(c, lambda c: (c.translate(x, 330), c.scale(225 * (1 + bump), 225 * (1 + bump)), f(c, (t - SONGT) * 1.0 if s >= 1 else 0, s, .056)), 1, 4)
            def squares(c):
                for i in range(-1, 17):
                    x = X(i); two_ = i % 4 == 2
                    if abs(x - cx) > 1250: continue
                    for dy in ((-.5, .5) if two_ else (0,)): yy = 790 + dy * 190; cl(c, [(x - 108, yy - 88), (x + 108, yy - 88), (x + 108, yy + 88), (x - 108, yy + 88), (x - 108, yy - 88)], 9, CHALK)
                x = X(17.9); cl(c, [(x - 330, 600), (x - 330, 980)], 9, CHALK); cl(c, ring_(x - 330, 790, 420, 190, -math.pi / 2, math.pi / 2), 9, CHALK); chsign(c, 'HOME', x - 130, 830, 110, CYEL)
            dusty(c, squares, 1, 5)
            i = math.floor(b); f = b - i; k0, k1 = min(17, i), min(17, i + 1)
            if b >= 16: jump = clamp((b - 16) / 2); k0, k1, f = 16, 17.9, jump; up = 1.6 * 4 * f * (1 - f)
            else: f = clamp((f - .12) / .80); up = 4 * f * (1 - f)
            x = lerp(X(k0), X(k1), ease(f)); land = (i if f < .5 else i + 1); two_ = (land % 4 == 2) or b >= 16
            for s_ in ((-1, 1) if two_ else ((-1,) if land % 2 else (1,))): shoes9(c, x - (0 if b < 16 or f < .5 else 170 * ease(f * 2 - 1)), 790 + s_ * (62 if two_ else 14), 150, s_, '4E9A5A', up)
        vignette(c, .18)
def a_birdie(c, t, u, d):
    q = A('a6', 4)
    with light_('day9'), Look(c, eas(u, d, 930, 905), eas(u, d, 560, 520), eas(u, d, 1.05, 1.42), box=(0, 0, W, H)): porch9(c, t, mood='sing' if t < q + 1 else 'calm', talk=.5 + .5 * math.sin(t * 9) if t < q + 1 else 0, look=(.5, 0), blink=bl(t, .6), hands=((-.24, -.50), (.13 + .02 * math.sin(t * 5), -.58))); label9(c, '101', 1110, 300, 74, popt(t, A('a6', 11)), SUN)
def a_wrong(c, t, u, d, who='birdie', kid=0, line_='b1', cry='m1', word='TOAD!', tod='day9'):
    """Somebody very old sings, and somebody very young knows better. (This picture comes again a hundred years later.)"""
    q = S0(cry)
    with light_(tod), Look(c, *((880, 470, 1.62) if t < q else (1010, 500, 1.38)), box=(0, 0, W, H)):
        on = t < q; porch9(c, t, tod, who=who, mood='sing' if on else 'gasp', talk=talk(line_, t) if on else 0, look=(0, 0) if on else (.9, 0), blink=0, rock=.05 * math.sin(t * 2) if on else .0, hands=((-.24, -.50), (.20, -.62)) if on else None)
        if not on: k = out_back((t - q) / .22, 1.8); c.save(); c.rectangle(-50, -200, 2100, 1006); c.clip(); bust9(c, 1270, 780 - 230 * k, 96, kid if kid else 'mabel', t, hands=((-1.75, .95 - .28 * math.sin(t * 14)), (1.15, 2.7)), talk=talk(cry, t), mood='laugh' if t > S1(cry) else 'calm', look=(-.8, -.1)); c.restore(); rr(c, 1120, 640, 276, 20, 6); fs(c, 'FFFDF6', 8); [(rr(c, x, 656, 16, 152, 4), fs(c, 'FFFDF6', 7)) for x in (1150, 1200, 1250, 1300, 1350)]; bubble9(c, 1250, 260, tw(word, 84) + 90, 130, word, 84, PAPER, k=popt(t, A(cry, 2), .2, 2), tail=(40, 70), rot=.04)
def a_you(c, t, u, d):
    q = A('a7', 7) - .12      # the next day
    if t < q:
        with light_('day9'), Look(c, 960, 560, 1.10, box=(0, 0, W, H)):
            street9(c, t, first=0, n=3, x0=-300); flatcourt9(c, 250, 884, 200); p = u / .42 + .4; cx, h, two_ = hopper9(p % 7.6); x, y, s = 250 + cx * 200, 896, 440; oval(c, x, y + 4, 60, 15); fillc(c, (0, 0, 0), .25); hero(c, x, y - h * 100, s, feet=((-.11, 0), (.11, 0)) if two_ else ((-.02, 0), (.02, -.16)), hands=((-.24, -.12), (.24, -.12)), mood='happy', tilt=.06 * math.sin(t * 7)); mabel9(c, 1640, 900, 290, t, facing=-1, look=(-.8, 0), mood='laugh', hands=((-.08, -.02), (.08, -.02 + .10 * abs(math.sin(t * 7)))))
        return
    with light_('day9'), Look(c, 1010, 500, 1.38, box=(0, 0, W, H)):
        v = t - q; porch9(c, t, mood='worry', look=(.9, 0), blink=bl(t), rock=0); k = out_back((v - .1) / .22, 1.7); k2 = out_back((v - .55) / .22, 1.7); w = math.sin(t * 13)
        c.save(); c.rectangle(-50, -200, 2100, 1006); c.clip(); bust9(c, 1140, 830 - 230 * k, 80, 'mabel', t, hands=((-1.35, .5 + .22 * w), (1.0, 1.6)), talk=.6 * abs(math.sin(t * 9)) if v > .4 else 0, look=(-.8, -.1)); c.save(); c.translate(1285, 0); c.scale(-1, 1); bust(c, 0, 800 - 260 * k2, 84, t, hands=((-1.0, 1.9), (1.45, .3 + .22 * w)), look=(.8, -.1), mood='smug', talk=.5 * abs(math.sin(t * 8)) if v > .9 else 0); c.restore(); c.restore()
        rr(c, 1120, 640, 276, 20, 6); fs(c, 'FFFDF6', 8); [(rr(c, x, 656, 16, 152, 4), fs(c, 'FFFDF6', 7)) for x in (1150, 1200, 1250, 1300, 1350)]; rr(c, 1376, 80, 34, 730, 6); fs(c, 'FFFDF6', 9); bubble9(c, 1200, 230, 300, 120, 'TOAD!', 78, k=popt(v, .75, .2, 2), tail=(50, 90), rot=-.03)
def a_rain(c, t, u, d):
    fl = flash9(t, [S1('a8') + .35]); w = ease((u - .7) / 1.6)
    with light_('day9', 1 - .42 * w + .5 * fl): asphalt9(c, wet=w); dusty(c, lambda c: (c.translate(960, 500), c.scale(330, 330), ctoad(c, 0, 1, .058)), 1 - .45 * w)
    R = random.Random(2)
    for i in range(60):
        a = .25 + 2.4 * R.random() ** .7
        if u > a or i == 0 and u > .22: x, y = (985, 330) if i == 0 else (R.uniform(0, W), R.uniform(0, H)); v = clamp((u - (a if i else .22)) / .12); r = R.uniform(16, 34) * (1.5 if i == 0 else 1); oval(c, x, y, r * v * 1.2, r * v); fillc(c, '2A3048', .55); [line(c, [(x + r * 1.3 * math.cos(b), y + r * 1.3 * math.sin(b)), (x + r * (1.4 + .5 * v) * math.cos(b), y + r * (1.4 + .5 * v) * math.sin(b))], 5, rgb('CFE4FF'), .8 * (1 - clamp((u - (a if i else .22)) / .3))) for b in [k * math.pi / 4 for k in range(8)]]
    wash(c, (.85, .92, 1), .5 * fl); raindots9(c, t, int(70 * w)); vignette(c, .2 + .3 * w); fade_out(c, u, d, .3)

NOHUD = {'o_cow', 'o_kids', 'o_chalk', 'o_match', 'o_four', 'o_title', 'a_lake', 'a_brick', 'a_ladder', 'a_toad', 'a_porch', 'a_porch2', 'a_hop', 'a_song', 'a_birdie', 'a_wrong', 'a_you', 'a_rain'}
SHOTS_A = [(0, o_cow), (S0('h1') - .06, o_kids), (S0('h2') - .10, o_chalk), (S0('h3') - .12, o_match), (S0('h4') - .10, o_four), (S0('title') - .10, o_title),
           (S0('a1') - .14, a_lake), (S0('a2') - .12, a_brick), (A('a2', 17) - .12, a_ladder), (S0('a3') - .10, a_toad), (S0('a4') - .10, a_porch), (A('a4', 17) - .10, a_porch2), (S0('a5') - .08, a_hop), (SONGT - .16, a_song), (S0('a6') - .08, a_birdie), (S0('b1') + .12, a_wrong), (S0('a7') - .10, a_you), (S0('a8') - .10, a_rain)]
