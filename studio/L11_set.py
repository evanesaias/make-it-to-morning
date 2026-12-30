"""What Long 11 needs besides the rooms: the mountain cut open (map11), the hill with the hole and its sign (out11), the gas station and the man who works there, the rescue team in folding chairs, the row of three lights (hud11), the night cards with the dots, wind, water, small people,
and the bright pictures that he paints for her in words (butter11, home11) or that explain something (moonfact11, bottle11, students11, weeks11)."""
from L11_base import *
from caverooms import *
from mountain import once, flick, pine as fpine
from longform import fact_tag
DARKB = (.030, .026, .070)
# ---------------- top of the picture ----------------
def torch11(c, x, y, s, on=1.0, rot=-.5):
    """A flashlight. (x, y): its middle."""
    with At(c, x, y, s, rot):
        if on > .02: g = cairo.LinearGradient(.5, 0, 2.6, 0); g.add_color_stop_rgba(0, 1, .93, .62, .75 * on); g.add_color_stop_rgba(1, 1, .93, .62, 0); c.set_source(g); poly(c, [(.55, -.26), (2.6, -.95), (2.6, .95), (.55, .26)]); c.fill()
        rr(c, -.95, -.20, 1.15, .40, .12); fill_stroke(c, rgb('E8485A'), .10); sv(c, 'M.16 -.22 L.52 -.36 L.62 -.36 L.62 .36 L.52 .36 L.16 .22 Z'); fill_stroke(c, rgb('B8344A'), .10); rr(c, .56, -.34, .12, .68, .05); fill_stroke(c, mix(rgb('5A6284'), rgb('FFF3B8'), on), .08); rr(c, -.42, -.28, .26, .12, .05); fill_stroke(c, rgb('FFE9D0'), .06)
def moonicon11(c, x, y, r, ph, lw=.14):
    if ph > .02: glow(c, x, y, r * 2.4, rgb('C9D6FF'), .55 * ph)
    disc(c, x, y, r); c.set_source_rgb(*MOON); c.fill(); [(disc(c, x + dx * r, y + dy * r, q * r), fillc(c, CRATER)) for dx, dy, q in ((-.35, -.3, .2), (.32, .1, .24), (-.1, .45, .16), (.2, -.55, .12))]; phase11(c, x, y, r, ph, dark=(.16, .17, .32), a=1.0); disc(c, x, y, r); c.set_source_rgb(*(PAPER if ph < .02 else INK)); c.set_line_width(r * lw); c.stroke()
def lights11(t):
    """(flashlight, lantern, head): 1 on, 0 out."""
    if t < CS[1]: return (0, 0, 0)
    return (0 if t > T_FLASH + .55 else 1, 0 if t > T_LANT else 1, ph11(t))
def hud11(c, t, a=1.0):
    """Which night and what time on the left, three lights on the right."""
    if a < .01: return
    c.push_group(); hm, ap = fmt(minute11(t)); lab = night11(t); w1, w2, w3 = tw(lab, 40), tw(hm, 40), tw(ap, 24); wd = 32 + w1 + 24 + 26 + w2 + 7 + w3 + 30; rr(c, 44, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); x = 44 + 32; text(c, lab, x, 82, 40, SUN, align='l'); x += w1 + 24; c.rectangle(x, 50, 4, 36); fillc(c, (1, 1, 1), .28); x += 26; text(c, hm, x, 82, 40, PAPER, align='l'); text(c, ap, x + w2 + 7, 82, 24, SUN, align='l')
    if t < S0('m8'):
        q = lights11(t); wd = 232; x0 = W - 44 - wd; rr(c, x0, 34, wd, 68, 34); c.set_source_rgba(*INK, .80); c.fill(); torch11(c, x0 + 44, 70, 24, q[0]); lantern(c, x0 + 116, 73, 46, q[1]); moonicon11(c, x0 + 186, 68, 21, q[2])
        for i, T_ in enumerate((T_FLASH + .55, T_LANT, T_DARK)):
            if q[i] < .01:
                xx = x0 + (44, 116, 186)[i]; k = popt(t, T_, .2, 2.2) if t < CS[1] - 1 or t > T_ else 1; k = 1 if t < CS[1] else k; [line(c, [(xx - 17 * k, 68 - 17 * k), (xx + 17 * k, 68 + 17 * k)], w, col) for w, col in ((13, INK), (7, EMBER))]; [line(c, [(xx + 17 * k, 68 - 17 * k), (xx - 17 * k, 68 + 17 * k)], w, col) for w, col in ((13, INK), (7, EMBER))]
    g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
# ---------------- the card of a night ----------------
CARDC = {1: ('0E1640', '223A8C', BLUE), 2: ('101A34', '3C567E', AIR), 3: ('240E30', '6A2458', PINK), 4: ('04030C', '0A0818', (.3, .3, .5)), 5: ('3A4668', 'C6D6EE', (1, 1, 1))}
CARDW = {1: 'she', 2: 'cant', 3: 'see', 4: 'you', 5: 'either'}      # the dots under the cards, one word a night
def card11(c, u, t, n):
    a, b, col = CARDC[n]; g = cairo.RadialGradient(960, 560, 0, 960, 560, 1150); g.add_color_stop_rgb(0, *rgb(b)); g.add_color_stop_rgb(1, *rgb(a)); c.set_source(g); c.paint()
    if n == 1:
        for i in range(3):
            v = u - .32 - KN * i; x = 420 + 540 * i
            if v > 0: [(disc(c, x, 610, 60 + 900 * w), c.set_source_rgba(*col, .8 * math.exp(-w * 2.6)), c.set_line_width(16 * math.exp(-w * 1.5)), c.stroke()) for w in (v, v - .10, v - .2) if w > 0]
        for i in range(3): v = u - .32 - KN * i; (boom11(c, 'KNOCK', 420 + 540 * i, 590 + (18, -14, 10)[i], 122, v, PAPER, (-.06, .03, -.03)[i], 9) if v > 0 else None)
    elif n == 2:
        for i in range(26): y = 120 + i * 36; ph = t * 1.1 + i * .37; line(c, [(x, y + 26 * math.sin(x / 260 + ph) + 10 * math.sin(x / 90 + ph * 1.7)) for x in range(-20, 1960, 60)], 3 + 3 * (i % 3), AIR, .10 + .10 * (i % 3))
        s = 'H' * 9; wd = [tw(q, 210) for q in s]; x = 960 - sum(wd) / 2 - 40
        for i, q in enumerate(s): v = clamp((u - .15 - .07 * i) / .3); (text(c, q, x + 40 * v, 640 + 26 * math.sin(i * .8 - t * 5), 210 * (.72 + .05 * i), mix(PAPER, rgb(b), i / 11), stroke=16 * (1 - i / 16), align='l') if v > .02 else None); x += wd[i] * (.78 + .05 * i)
    elif n == 3:
        for i, (x, v) in enumerate(((620, u - .35), (1300, u - .75))):
            if v > 0: [(c.new_path(), c.arc(x - 150, 620, 120 + 980 * w, -.62, .62), c.set_source_rgba(*PINK, .9 * math.exp(-w * 2.2)), c.set_line_width(18 * math.exp(-w)), c.stroke()) for w in (v, v - .09, v - .18) if w > 0]; boom11(c, 'TK', x, 590, 330, v, 'FF9CC4', (-.07, .05)[i], 9)
    elif n == 5:
        R = random.Random(int(t * 30)); [(c.rectangle(R.uniform(0, W), R.uniform(0, H), R.uniform(8, 70), R.uniform(2, 7)), c.set_source_rgba(1, 1, 1, R.uniform(.15, .75)), c.fill()) for _ in range(520)]
        s = 'SH' + 'H' * 8; wd = [tw(q, 230) for q in s]; x = 960 - sum(wd) * .5
        for i, q in enumerate(s): text(c, q, x + R.uniform(-7, 7), 650 + R.uniform(-9, 9), 230, 'FFFFFF' if False else (1, 1, 1), stroke=20, align='l'); x += wd[i]
    k = popt(u + 1, 1.02, .25); y = 270 if n != 4 else 470; c.push_group(); g = cairo.LinearGradient(0, y - 100, 0, y + 20); [g.add_color_stop_rgb(q, *rgb(w)) for q, w in ((0, 'FFE79A'), (1, 'FF9A3D'))]
    with Cam(c, max(.02, k), 960, y - 40): text(c, f'NIGHT {n}', 960, y, 150, source=g, stroke=20, track=6)
    gg = c.pop_group(); c.set_source(gg); c.paint_with_alpha(1.0 if n != 4 else .62)
    q = ease((u - .30) / .4); dots11(c, CARDW[n], 960, 900 if n != 4 else 640, 20, PAPER, .92 * q if n != 5 else q, ghost=.16, ink=INK, lw=(4 if n == 5 else 0)); vignette(c, .45); fade_in(c, u, .16)
# ---------------- wind, water, drops ----------------
def air11(c, t, way=1, a=.6, y0=150, y1=930, n=16, col=(.86, .94, 1.0), x0=-60, x1=1980, seed=1, speed=900):
    """Air that runs through the picture. way 1: to the right."""
    R = random.Random(seed)
    for i in range(n):
        y = R.uniform(y0, y1); L_ = R.uniform(260, 620); v = R.uniform(.7, 1.2) * speed; span = x1 - x0 + L_ * 2; q = ((t * v + R.uniform(0, span)) % span); xh = x0 - L_ + q if way > 0 else x1 + L_ - q; P = []
        for k in range(12): u = k / 11; x = xh - way * L_ * u; P.append((x, y + 16 * math.sin(x / 150 + i) + 9 * math.sin(x / 60 + t * 2)))
        for (p0, p1), k in zip(zip(P, P[1:]), range(11)): line(c, [p0, p1], 5 * (1 - k / 13), col, a * (1 - k / 11) * R.uniform(.5, 1) if False else a * (1 - k / 11))
def water11(c, cam, y, t, x0=-100, x1=3200, col=('2F6FA8', '12305C'), a=.86, amp=6.0, foam=0.0, bottom=2000, shine=.5, v=1.0):
    """Water in a room, its surface at y (room pixels)."""
    with In11(c, cam):
        P = [(x, y + amp * math.sin(x / 70 + t * 2.4 * v) + amp * .6 * math.sin(x / 31 - t * 3.3 * v)) for x in range(int(x0), int(x1), 26)]; c.new_path(); c.move_to(x0, bottom); [c.line_to(*q) for q in P]; c.line_to(x1, bottom); c.close_path(); g = cairo.LinearGradient(0, y, 0, y + 420); g.add_color_stop_rgba(0, *rgb(col[0]), a); g.add_color_stop_rgba(1, *rgb(col[1]), min(1, a + .1)); c.set_source(g); c.fill()
        line(c, P, 7, mix(rgb(col[0]), (1, 1, 1), .55), .5 + .4 * shine)
        R = random.Random(5)
        for i in range(46): x = R.uniform(x0, x1); yy = y + 22 + R.uniform(0, 1) ** 1.6 * 300; q = 30 + 60 * R.random() + (yy - y) * .2; dx = 26 * math.sin(t * (1 + R.random()) + i); line(c, [(x - q + dx, yy), (x + q + dx, yy + 2)], 4 + (yy - y) * .012, mix(rgb(col[0]), (1, 1, 1), .45), .34 * shine)
        if foam > .02:
            for i in range(int(150 * foam)): x = (R.uniform(0, x1 - x0) + t * R.uniform(200, 700) * v) % (x1 - x0) + x0; disc(c, x, y + R.uniform(-22, 20) * (.4 + foam), R.uniform(5, 24)); fillc(c, (.92, .97, 1), R.uniform(.35, .85))
def drop11(c, x, y, r, a=1.0): sv(c, f'M{x} {y - r * 2.1} C{x + r * .3} {y - r * 1.2} {x + r} {y - r * .5} {x + r} {y + r * .1} C{x + r} {y + r * .8} {x + r * .5} {y + r * 1.1} {x} {y + r * 1.1} C{x - r * .5} {y + r * 1.1} {x - r} {y + r * .8} {x - r} {y + r * .1} C{x - r} {y - r * .5} {x - r * .3} {y - r * 1.2} {x} {y - r * 2.1} Z'); c.set_source_rgba(.72, .88, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(r * .28); c.stroke(); disc(c, x - r * .34, y + r * .1, r * .22); c.set_source_rgba(1, 1, 1, a); c.fill()
def splash11(c, x, y, s, u, col=(.72, .88, 1.0), n=16, seed=1):
    if not 0 <= u < .8: return
    R = random.Random(seed)
    for i in range(n): a = R.uniform(-2.7, -.45); v = s * R.uniform(1.2, 3.0); px, py = x + math.cos(a) * v * u, y + math.sin(a) * v * u + s * 4.2 * u * u; disc(c, px, py, s * R.uniform(.05, .13) * (1 - u)); c.set_source_rgba(*col, 1 - u); c.fill()
    for k in (0, .12):
        w = u - k
        if w > 0: oval(c, x, y, s * (.4 + 2.2 * w), s * (.10 + .42 * w)); c.set_source_rgba(*col, .8 * (1 - w / .8)); c.set_line_width(s * .07); c.stroke()
def stars11(c, x, y, r, u, d=1.0):
    """What one sees when one has hit one's head."""
    if not 0 <= u < d: return
    a = 1 - ease((u - d + .25) / .25)
    for i in range(6): q = i / 6 * 2 * math.pi + u * 5; px, py = x + math.cos(q) * r * 1.25, y + math.sin(q) * r * .34; poly(c, [(px + math.cos(w * math.pi / 5 - 1.57 + u * 3) * r * (.24 if w % 2 == 0 else .10), py + math.sin(w * math.pi / 5 - 1.57 + u * 3) * r * (.24 if w % 2 == 0 else .10)) for w in range(10)]); c.set_source_rgba(*SUN, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(r * .05); c.stroke()
def bang11(c, x, y, r, u, d=.5, col=SUN):
    """The white star behind a bump."""
    if not 0 <= u < d: return
    k = out_cubic(u / .1) * (1 - .3 * u / d); a = 1 - ease((u - d + .18) / .18); n = 14; P = [(x + math.cos(i * math.pi / n) * r * k * (1 if i % 2 == 0 else .56), y + math.sin(i * math.pi / n) * r * k * (1 if i % 2 == 0 else .56)) for i in range(2 * n)]; poly(c, P); c.set_source_rgba(*PAPER, a); c.fill_preserve(); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); c.set_line_width(r * .10); c.set_line_join(cairo.LINE_JOIN_MITER); c.stroke()
def tk11(c, x, y, u, way=1, s=1.0, col=PINK, word=True):
    """A click of the tongue."""
    if not 0 <= u < .6: return
    a = 1 - ease((u - .3) / .3)
    for k in range(3):
        w = u - .05 * k
        if w > 0: c.new_path(); r = (30 + 300 * w) * s; (c.arc(x, y, r, -.6, .6) if way > 0 else c.arc(x, y, r, math.pi - .6, math.pi + .6)); c.set_source_rgba(*col, a * (1 - .25 * k)); c.set_line_width(11 * s * (1 - w)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if word: k = popt(u + 1, 1, .12, 2.4); (text(c, 'TK', x + way * (110 + 60 * u) * s, y - 60 * s, 74 * s * k, mix((1, 1, 1), col, .35), stroke=10 * s) if a > .5 and k > .05 else None)
# ---------------- small people ----------------
def mini11(c, who, x, y, s, t=0.0, ph=1.0, walk=0.0, face=1, sit_=False, arms=0.0, col=None, lampon=False):
    """Somebody a finger high. who: 'him', 'her', or 'kid' with a colour."""
    p = t * 9 * walk; hc, bc = {'him': ('E4E9FF', '2BB5A8'), 'her': (SKL, SUIT)}.get(who, ('E8B48C', col or '4A9AD8'))
    if not sit_: [line(c, [(x, y - s * .34), (x + k * s * (.10 + .10 * math.sin(p) * k * (walk > 0)), y)], s * .11, INK) for k in (-1, 1)]
    by = y if not sit_ else y + s * .22; line(c, [(x, by - s * .34), (x, by - s * .56)], s * .34, INK); line(c, [(x, by - s * .34), (x, by - s * .56)], s * .24, rgb(bc))
    if arms: [line(c, [(x, by - s * .54), (x + k * s * .26, by - s * (.54 + .34 * arms))], s * .10, INK) for k in (-1, 1)]
    hy = by - s * .84
    if who == 'him':
        if ph > .02: glow(c, x, hy, s * (.4 + .5 * ph), rgb('C9D6FF'), .6 * ph)
    disc(c, x, hy, s * .24); fill_stroke(c, rgb(hc), s * .05)
    if who == 'him': phase11(c, x, hy, s * .23, ph, dark=(.16, .17, .32)); c.new_path(); c.arc(x, hy - s * .04, s * .25, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, EMBER, s * .05); line(c, [(x, hy - s * .05), (x + face * s * .38, hy - s * .03)], s * .07, EMBER_D)
    elif who == 'her': c.new_path(); c.arc(x, hy - s * .02, s * .26, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, rgb(HELM), s * .05); rr(c, x - s * .18, hy - s * .02, s * .36, s * .12, s * .05); fill_stroke(c, rgb(MUD), s * .03)
    else: c.new_path(); c.arc(x, hy - s * .02, s * .25, math.pi, 2 * math.pi); c.close_path(); fill_stroke(c, rgb('F2C14E' if lampon else '5A4034'), s * .05); (glow(c, x + face * s * .2, hy - s * .1, s * .4, SUN_L, .7) if lampon else None)
    disc(c, x + face * s * .05 - s * .07, hy + s * .05, s * .025); fillc(c, INK if ph > .3 or who != 'him' else PAPER); disc(c, x + face * s * .05 + s * .07, hy + s * .05, s * .025); fillc(c, INK if ph > .3 or who != 'him' else PAPER)
# ---------------- the mountain, cut open ----------------
MW, MH = 2600, 1400
MAPAT = dict(mouth=(415, 505), low=(765, 905), loud=(1080, 800), hall=(1500, 878), ledge=(1945, 752), knock=(2040, 752), crystal=(2290, 530), roofhole=(1655, 262))
_TUBES = (([(395, 490), (500, 555), (590, 690), (680, 850), (765, 896), (860, 872), (950, 800), (1010, 770)], 78), ([(1160, 790), (1330, 830)], 92), ([(1575, 500), (1610, 400), (1660, 250)], 40), ([(1690, 830), (1790, 800), (1880, 730)], 88), ([(2050, 680), (2130, 620), (2190, 550), (2230, 500)], 84))
_BLOBS = ([(960, 700), (1060, 640), (1180, 670), (1215, 770), (1170, 850), (1040, 850), (965, 800)], [(1290, 600), (1400, 480), (1560, 455), (1690, 540), (1755, 690), (1730, 850), (1600, 900), (1400, 896), (1300, 800)], [(1840, 610), (1930, 550), (2060, 560), (2120, 650), (2090, 765), (1960, 786), (1850, 765)], [(2170, 440), (2240, 360), (2360, 350), (2440, 430), (2430, 540), (2320, 566), (2200, 560)])
def _hillpath(c, dy=0.0, k=1.0):
    P = [(-40, 900), (200, 740), (380, 520), (560, 400), (900, 300), (1300, 245), (1700, 235), (2100, 268), (2400, 340), (2640, 450)]; P = [(x, 700 - (700 - y) * k + dy) for x, y in P]; c.new_path(); c.move_to(-40, MH + 40); c.line_to(*P[0]); m = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(P, P[1:])]; c.line_to(*m[0]); [c.curve_to(lerp(m[i][0], P[i + 1][0], .66), lerp(m[i][1], P[i + 1][1], .66), lerp(m[i + 1][0], P[i + 1][0], .66), lerp(m[i + 1][1], P[i + 1][1], .66), *m[i + 1]) for i in range(len(m) - 1)]; c.line_to(*P[-1]); c.line_to(2640, MH + 40); c.close_path()
def _blobpath(c, E): n = len(E); m = [((E[i][0] + E[(i + 1) % n][0]) / 2, (E[i][1] + E[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*m[-1]); [c.curve_to(lerp(m[i - 1][0], E[i][0], .66), lerp(m[i - 1][1], E[i][1], .66), lerp(m[i][0], E[i][0], .66), lerp(m[i][1], E[i][1], .66), *m[i]) for i in range(n)]; c.close_path()
def _caveshape(c, col, grow=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col)
    for P, w in _TUBES: c.new_path(); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.set_line_width(w + 2 * grow); c.stroke()
    for E in _BLOBS: c.new_path(); _blobpath(c, E); (c.set_line_width(2 * grow), c.stroke_preserve()) if grow else None; c.fill()
def ywater11(lev): return lerp(965, 572, clamp(lev / .97))
_msky = dict(good=('4A9AE0', 'BFE6FA', 'FFF3D0'), eve=('2A2A6E', '8E4C94', 'FF9A6E'), storm=('1C2340', '3C4A6E', '64739A'), night=('060A24', '12205A', '2E4A8E'))
def _mapstill(c, tod, glowing):
    if glowing: c.set_source_rgb(.018, .016, .045); c.paint()
    else:
        vgrad(c, [(i / 2, q) for i, q in enumerate(_msky[tod])], 0, 900, MW, MH); R = random.Random(3); d = {'good': 0, 'eve': .25, 'storm': .5, 'night': .62}[tod]
        if tod == 'night': [(disc(c, R.uniform(0, MW), R.uniform(0, 420), R.uniform(1.2, 3)), fillc(c, (1, 1, 1), R.uniform(.3, .9))) for _ in range(150)]
        for i in range(46):
            x = 30 + i * 56 + R.uniform(-16, 16); y = float(np.interp(x, [-40, 200, 380, 560, 900, 1300, 1700, 2100, 2400, 2640], [900, 740, 540, 412, 304, 247, 237, 268, 340, 450])) + 12
            if abs(x - 400) < 70 or abs(x - 1660) < 60: continue
            fpine(c, x, y, R.uniform(80, 150), mix(rgb('2F6A4E'), INK, d), i)
        _hillpath(c); c.set_source_rgb(*mix(rgb('5AA05A'), INK, d)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.save(); _hillpath(c); c.clip()
        for i, col in enumerate(('B98A62', 'A67650', 'C2946A', '976A4C', '84593F', '6E4A38')): c.save(); c.translate(0, 34 + 170 * i + (0 if i else 0)); _hillpath(c, 0, 1 - .12 * i); c.set_source_rgb(*mix(rgb(col), INK, d * .7)); c.fill(); c.restore()
        for i in range(90): x, y = R.uniform(0, MW), R.uniform(420, MH); oval(c, x, y, R.uniform(8, 26), R.uniform(5, 14), R.uniform(-.5, .5)); fillc(c, INK, .13)
        c.restore(); _caveshape(c, INK, 13)
    if not glowing: _caveshape(c, mix(rgb('4A3456'), INK, d * .3)); c.save(); c.translate(0, 16); c.restore()
    if glowing:
        _hillpath(c); c.set_source_rgba(.40, .50, 1.0, .10); c.fill_preserve(); c.set_source_rgba(.62, .72, 1.0, .95); c.set_line_width(7); c.stroke(); _caveshape(c, (.72, .80, 1.0), 6); _caveshape(c, (.035, .03, .10))
def map11(c, t, cam=None, lev=0.0, tod='eve', glowing=False, rain=0.0, breath=0.0, flow=0.0, him=None, her=None, hph=1.0, a_flow=.9, light=None):
    """The mountain cut open. cam: (x, y, zoom). lev: how high the water stands. breath: -1..1, the hill gets thinner and fatter. flow: the air, 1 in, -1 out. him, her: where they are (map pixels)."""
    cam = cam or (1300, 680, .80); s = once(('map11', tod, glowing), MW, MH, lambda c: _mapstill(c, tod, glowing), False)
    if 'm' not in _maskc: m, k = surface(MW // 2, MH // 2, True); k.scale(.5, .5); _caveshape(k, (1, 1, 1)); m.flush(); _maskc['m'] = m
    c.set_source_rgb(*(DARKB if glowing else rgb(_msky[tod][0]))); c.paint()
    with In11(c, cam):
        if abs(breath) > .001: c.translate(1400, MH); c.scale(1 + .012 * breath, 1 + .045 * breath); c.translate(-1400, -MH)
        c.set_source_surface(s, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
        y = ywater11(lev); c.push_group(); P = [(x, y + 6 * math.sin(x / 34 + t * 3)) for x in range(0, MW + 40, 20)]; c.new_path(); c.move_to(0, MH); [c.line_to(*q) for q in P]; c.line_to(MW, MH); c.close_path(); g = cairo.LinearGradient(0, y, 0, y + 300); g.add_color_stop_rgb(0, *rgb('4FA8E8' if not glowing else '3E7CE0')); g.add_color_stop_rgb(1, *rgb('2A62B0' if not glowing else '22408E')); c.set_source(g); c.fill(); line(c, P, 9, (.82, .94, 1.0)); g = c.pop_group(); c.save(); c.set_source(g)
        c.save(); c.scale(2, 2); mp = cairo.SurfacePattern(_maskc['m']); mp.set_filter(cairo.FILTER_BILINEAR); c.restore(); mp.set_matrix(cairo.Matrix(.5, 0, 0, .5, 0, 0)); c.mask(mp); c.restore()
        if flow:
            for j, (P, w) in enumerate((_TUBES[0], _TUBES[2])):
                Q_ = P if j == 0 else P[::-1]; L_ = [0]; [L_.append(L_[-1] + math.dist(a, b)) for a, b in zip(Q_, Q_[1:])]
                for i in range(7 if j == 0 else 3):
                    q = ((t * 260 * flow + i * 110) % L_[-1]) if flow > 0 else L_[-1] - ((t * 260 * -flow + i * 110) % L_[-1]); k = max(0, min(len(Q_) - 2, sum(1 for v in L_[1:] if v < q))); u = (q - L_[k]) / max(1, L_[k + 1] - L_[k]); x, yy = lerp(Q_[k][0], Q_[k + 1][0], u), lerp(Q_[k][1], Q_[k + 1][1], u); an = math.atan2(Q_[k + 1][1] - Q_[k][1], Q_[k + 1][0] - Q_[k][0]) + (0 if flow > 0 else math.pi)
                    if yy < y - 10: poly(c, [(x + math.cos(an) * 26, yy + math.sin(an) * 26), (x + math.cos(an + 2.4) * 22, yy + math.sin(an + 2.4) * 22), (x + math.cos(an - 2.4) * 22, yy + math.sin(an - 2.4) * 22)]); c.set_source_rgba(.9, .97, 1, a_flow); c.fill()
        if light: glow(c, *light)
        if him: mini11(c, 'him', *him[:2], him[2] if len(him) > 2 else 62, t, hph, walk=him[3] if len(him) > 3 else 0, face=him[4] if len(him) > 4 else 1)
        if her: mini11(c, 'her', *her[:2], her[2] if len(her) > 2 else 62, t, walk=her[3] if len(her) > 3 else 0, face=her[4] if len(her) > 4 else 1)
        if rain > .02:
            R = random.Random(2)
            for i in range(int(300 * rain)): x = R.uniform(0, MW); y0 = float(np.interp(x, [-40, 200, 380, 560, 900, 1300, 1700, 2100, 2400, 2640], [900, 740, 540, 412, 304, 247, 237, 268, 340, 450])); q = (t * 1500 + R.uniform(0, 900)) % (y0 + 60); line(c, [(x - q * .10, q - 46), (x - q * .10 - 5, q)], 4, (.75, .86, 1), .55)
_maskc = {}
# ---------------- the hill, the hole, the sign ----------------
OW, OH = 2500, 1250
TODO = {'eve': dict(sky=('23286A', '6A4596', 'E8707E', 'FFB27A', 'FFE0A0'), hills=('7A5A98', '5A4688'), g=('6E9A5E', '3E6A54'), rock=('B08A8E', '6E566E'), pine='28485A', d=.12), 'rain': dict(sky=('1E2746', '34426A', '53658E', '7488AC', '8DA0C0'), hills=('4E5F86', '3C4C74'), g=('4C7468', '2A4A50'), rock=('7E86A0', '4A5274'), pine='1E3448', d=.30),
        'night': dict(sky=('050820', '0C1748', '1E3474', '35549A', '4F74B4'), hills=('28407C', '1C3068'), g=('2E5A66', '152E46'), rock=('5A6A94', '2E3C68'), pine='0E2038', d=.45), 'dark': dict(sky=('04050F', '080C22', '0E1638', '16224E', '20305E'), hills=('121C44', '0E1638'), g=('142A3A', '0A1626'), rock=('2A3354', '161E3C'), pine='080F22', d=.72),
        'dawn': dict(sky=('3A4A9E', '9C6CB0', 'F08C8E', 'FFBE7E', 'FFEBAA'), hills=('9A7AB0', '7A5E9E'), g=('9CC878', '4E8862'), rock=('DCB09E', '8A6A7E'), pine='3A6A64', d=.0)}
def _outstill(c, tod):
    P = TODO[tod]; vgrad(c, [(i / 4, q) for i, q in enumerate(P['sky'])], 0, 800, OW, OH); R = random.Random(5)
    if tod in ('night', 'dark'): [(disc(c, R.uniform(0, OW), R.uniform(14, 560), R.uniform(1.2, 3)), fillc(c, (1, 1, 1), R.uniform(.2, .85) * (1 if tod == 'night' else .5))) for _ in range(170)]
    for i, (base, amp) in enumerate(((700, 90), (760, 60))):
        c.new_path(); c.move_to(-20, OH); [c.line_to(x, base - amp * (.6 * math.sin(x / 330 + i * 2) + .4 * math.sin(x / 140 + i))) for x in range(-20, OW + 40, 20)]; c.line_to(OW + 20, OH); c.close_path(); fillc(c, P['hills'][i])
    for i in range(52): x = i * 50 + R.uniform(-18, 18); fpine(c, x, 800 + R.uniform(-8, 12), R.uniform(110, 230), mix(rgb(P['pine']), rgb(P['hills'][1]), R.uniform(.1, .45)), i)
    c.new_path(); c.move_to(-20, OH + 20); [c.line_to(x, 800 + 14 * math.sin(x / 240) - 60 * math.exp(-((x - 1650) / 560) ** 2)) for x in range(-20, OW + 40, 20)]; c.line_to(OW + 20, OH + 20); c.close_path(); g = cairo.LinearGradient(0, 740, 0, OH); g.add_color_stop_rgb(0, *rgb(P['g'][0])); g.add_color_stop_rgb(1, *rgb(P['g'][1])); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # a path that comes from the left
    c.new_path(); c.move_to(-20, 1080); c.curve_to(400, 1030, 900, 1060, 1300, 1000); c.curve_to(1450, 980, 1530, 960, 1560, 940); c.line_to(1760, 940); c.curve_to(1740, 1010, 1640, 1080, 1400, 1110); c.curve_to(1000, 1150, 420, 1130, -20, 1190); c.close_path(); fillc(c, mix(rgb('D8B48C'), INK, P['d']), .85)
    # the rock with the hole in it
    q = lambda v: mix(rgb(v), INK, 0); E = [(1230, 960), (1250, 800), (1330, 660), (1450, 560), (1600, 520), (1760, 540), (1900, 620), (2000, 760), (2060, 900), (2080, 960), (1660, 985)]
    c.new_path(); _blobpath(c, E); g = cairo.LinearGradient(1250, 520, 1900, 980); g.add_color_stop_rgb(0, *rgb(P['rock'][0])); g.add_color_stop_rgb(1, *rgb(P['rock'][1])); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    for L_ in ([(1360, 700), (1430, 660), (1440, 740)], [(1880, 700), (1930, 780), (1900, 860)], [(1560, 590), (1640, 575), (1700, 610)], [(1330, 850), (1380, 830)]): line(c, L_, 6, INK, .35)
    c.new_path(); c.move_to(1510, 968); c.curve_to(1490, 850, 1530, 740, 1650, 730); c.curve_to(1780, 726, 1822, 850, 1806, 968); c.close_path(); fill_stroke(c, rgb('120C22'), 11); c.save(); c.new_path(); c.move_to(1516, 966); c.curve_to(1496, 850, 1536, 746, 1650, 736); c.curve_to(1774, 732, 1816, 850, 1800, 966); c.close_path(); c.clip(); [(oval(c, 1655, 960, 120 - 26 * i, 190 - 44 * i), fillc(c, ('1E1532', '181028', '0E0918')[i])) for i in range(3)]; c.restore()
    for i in range(120):
        x, y = R.uniform(0, OW), R.uniform(830, OH)
        if 1480 < x < 1840 and y < 1000: continue
        k = 14 + (y - 800) * .05; line(c, [(x - k * .4, y - k), (x, y), (x + k * .35, y - k * 1.15)], 5, mix(rgb(P['g'][1]), INK, .25), .8)
def sign11(c, x, y, s, ivy=1.0, t=0.0, d=0.0):
    """KNOCKING CAVE. Under it stands something else, and as long as the ivy is there nobody reads it. (x, y): the ground under the post."""
    with At(c, x, y, s, -.03):
        q = lambda v: mix(rgb(v), INK, d); rr(c, -.05, -1.0, .10, 1.04, .02); fill_stroke(c, q('9A6A48'), .026); rr(c, -.62, -1.16, 1.24, .62, .05); fill_stroke(c, q('C99A68'), .030); [line(c, [(-.56, yy), (.56, yy + .01)], .012, INK, .18) for yy in (-.99, -.80, -.64)]; [(disc(c, k * .55, yy, .018), fillc(c, INK, .7)) for k in (-1, 1) for yy in (-1.09, -.61)]
        text(c, 'KNOCKING', 0, -.955, .200, q('FFF6E9')); text(c, 'CAVE', 0, -.775, .185, q('FFF6E9')); text(c, "IT'S JUST A DRIP.", 0, -.605, .102, q('5A2A2E'))
        if ivy > .02:
            R = random.Random(8)
            for i in range(58): px, py = -.62 + 1.24 * ((i * .618) % 1), R.uniform(-.675, -.555); r = R.uniform(.062, .092) * ivy; a = R.uniform(-.6, .6) + .06 * math.sin(t * 2 + i); (lambda: (c.save(), c.translate(px, py), c.rotate(a), sv(c, f'M0 {-r} C{r} {-r * .9} {r * 1.1} {r * .3} 0 {r * 1.2} C{-r * 1.1} {r * .3} {-r} {-r * .9} 0 {-r} Z'), fill_stroke(c, q(('3E8A54', '56A05E', '2F7248')[i % 3]), .014), c.restore()))()
def out11(c, t, tod='eve', cam=(1250, 640, .85), ivy=1.0, rain=0.0, knocks=(), sign=True, front=None):
    s = once(('out11', tod), OW, OH, lambda c: _outstill(c, tod), False); P = TODO[tod]
    with In11(c, cam):
        c.set_source_surface(s, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
        if sign: sign11(c, 1105, 975, 330, ivy, t, P['d'])
        for a in knocks:
            u = t - a
            if 0 <= u < 1.0: [(c.save(), c.new_path(), c.arc(1655, 850, 60 + 520 * w, 0, 2 * math.pi), c.set_source_rgba(*BLUE, .85 * (1 - w)), c.set_line_width(16 * (1 - w)), c.stroke(), c.restore()) for w in (u, u - .1) if 0 < w < 1]
        if front: front(c)
        if tod == 'eve':
            R = random.Random(4)
            for i in range(16): x, y = R.uniform(200, 2300) + 40 * math.sin(t * .7 + i), R.uniform(700, 1050) + 26 * math.sin(t * 1.1 + i * 2); f = max(0, math.sin(t * 1.6 + i * 1.9)); (glow(c, x, y, 34, rgb('E8FF9A'), .8 * f), disc(c, x, y, 4), fillc(c, 'F6FFC8', f)) if f > .05 else None
    if rain > .02:
        R = random.Random(2); [line(c, [(x, y), (x - 9, y + 58)], 3, (.78, .88, 1), .5) for x, y in ((R.uniform(-20, W + 60), (t * R.uniform(1500, 1900) + R.uniform(0, H + 100)) % (H + 100) - 80) for _ in range(int(230 * rain)))]
# ---------------- the man from the gas station ----------------
def hearl11(c, x, y, r, mood='calm', look=(0, 0), talk=0.0, blink=0.0, tilt=0.0, t=0.0, **_):
    with At(c, x, y, r, tilt):
        lw = .105; sk = 'E3A984'; ears10(c, sk, .24, 1.02, .12); oval(c, 0, .06, .96, 1.10); fs(c, sk, lw); sv(c, 'M-.92 .30 C-.88 .96 -.40 1.18 0 1.18 C.40 1.18 .88 .96 .92 .30 C.70 .52 .50 .44 .30 .40 L-.30 .40 C-.50 .44 -.70 .52 -.92 .30 Z'); fl8(c, 'B9A79E', .75); face10(c, mood, look, talk, blink, '8A7A74', lw, my=.72, by=-.24, nosebig=1.5)
        sv(c, 'M-1.0 -.34 C-1.06 -1.06 -.58 -1.34 0 -1.34 C.58 -1.34 1.06 -1.06 1.0 -.34 C.60 -.56 -.60 -.56 -1.0 -.34 Z'); fs(c, '3FA66E', lw); sv(c, 'M-1.06 -.34 C-.60 -.62 .60 -.62 1.06 -.34 C.90 -.12 .50 -.22 0 -.22 C-.50 -.22 -.90 -.12 -1.06 -.34 Z'); fs(c, '2B7A50', lw); rr(c, -.40, -1.10, .80, .42, .09); fs(c, 'FFF6E9', lw * .7); text(c, 'GAS', 0, -.78, .32, rgb('E8485A'))
def earl11(c, x, y, s, t=0.0, feet=None, hands=None, facing=1, **face):
    def vest(c, sh, hip, w): [(poly(c, [(sh[0] + k * w * .08, sh[1] + w * .30), (sh[0] + k * w * .54, sh[1] + w * .06), (hip[0] + k * w * .54, hip[1] + w * .28), (hip[0] + k * w * .04, hip[1] + w * .30)]), fs(c, 'E8743E', w * .06)) for k in (-1, 1)]
    return body9(c, x, y, s, lambda c, x, y, r: hearl11(c, x, y, r, t=t, **face), coat='F2E6D2', legs='4A5A80', boot='6A4A34', hand='E3A984', feet=feet, hands=hands, facing=facing, over=vest, wide=1.12, tall=1.06)
def gas11(c, t, call=0.0):
    """A gas station at dusk."""
    vgrad(c, [(0, '23286A'), (.45, '8E4C94'), (.75, 'FF9A6E'), (1, 'FFD79A')], 0, 800); c.new_path(); c.move_to(-10, H); [c.line_to(x, 720 - 40 * math.sin(x / 300) - 22 * math.sin(x / 120)) for x in range(-10, W + 40, 20)]; c.line_to(W + 10, H); c.close_path(); fillc(c, '4A3A74'); [fpine(c, 40 + i * 74 + 14 * math.sin(i * 3), 760, 120 + 40 * math.sin(i * 1.7) ** 2, mix(rgb('28405A'), rgb('4A3A74'), .3), i) for i in range(27)]; c.rectangle(0, 770, W, 400); fill_stroke(c, rgb('5E5878'), 8); [line(c, [(x, 900), (x + 150, 900)], 10, rgb('F2D27A'), .5) for x in range(40, W, 330)]
    rr(c, 1050, 330, 760, 450, 12); fill_stroke(c, rgb('F0DCC2'), 12); c.rectangle(1056, 640, 748, 60); fillc(c, 'E8485A'); rr(c, 1110, 420, 380, 200, 10); fill_stroke(c, rgb('FFE9A8'), 12); glow(c, 1300, 520, 420, SUN, .35); [line(c, [(1300, 420), (1300, 620)], 8, INK), line(c, [(1110, 520), (1490, 520)], 8, INK)]; rr(c, 1570, 410, 180, 370, 8); fill_stroke(c, rgb('8A5A4A'), 12); disc(c, 1726, 600, 9); fillc(c, SUN); rr(c, 1010, 280, 840, 74, 14); fill_stroke(c, rgb('3FA66E'), 12)
    f = 1 if math.sin(t * 23) > -.96 else .35; rr(c, 1310, 130, 340, 150, 26); fill_stroke(c, rgb('2A2348'), 12); glow(c, 1480, 205, 330, EMBER, .45 * f); text(c, 'GAS', 1480, 250, 120, mix(rgb('6A3A4A'), rgb('FFD28A'), f), stroke=6, stroke_col=rgb('E8485A'))
    rr(c, 640, 480, 170, 320, 18); fill_stroke(c, rgb('E8485A'), 12); rr(c, 666, 510, 118, 90, 10); fill_stroke(c, rgb('FFF6E9'), 9); text(c, '3.19', 725, 572, 42, INK); line(c, [(810, 560), (860, 600), (846, 720), (810, 700)], 12, INK); rr(c, 620, 790, 210, 30, 8); fill_stroke(c, rgb('8A8FB0'), 9)
# ---------------- the rescue team, asleep ----------------
def sleeper11(c, x, y, s, kind=0, t=0.0, earl=False):
    """Somebody in a folding chair who has not slept for five nights, until now."""
    col, hel, sk = (('E8743E', 'FFFFFF', 'C98A62'), ('3E7CC8', 'F2C14E', 'F2C7A2'), ('4AA86A', '5CC8E8', '8A5A42'), ('E8485A', 'FF9A3D', 'E8B48C'))[kind % 4]; b = .012 * math.sin(t * 1.7 + kind * 2)
    with At(c, x, y, s):
        [line(c, P, .045, inkk()) for P in ([(-.30, 0), (.20, -.42)], [(.30, 0), (-.20, -.42)], [(-.30, -.38), (-.36, -.86)], [(.30, -.38), (.36, -.86)])]; rr(c, -.36, -.92, .72, .54, .05); fs(c, '6A7AA8', .03); [line(c, [(k * .10, -.16), (k * .13, 0)], .13, inkk()) for k in (-1, 1)]; [(rr(c, k * .13 - .08, -.045, .17, .075, .03), fs(c, '4A3A40', .025)) for k in (-1, 1)]
        sv(c, f'M-.34 {-.62 - b} C-.30 {-.86 - b} .30 {-.86 - b} .34 {-.62 - b} L.38 -.18 C.20 -.10 -.20 -.10 -.38 -.18 Z'); fs(c, col, .032); [line(c, [(-.35, yy - b), (.35, yy - b)], .035, Q('FFF6E9'), .55) for yy in (-.52, -.34)]
        a = .34 * (1 if kind % 2 else -1)
        if earl: hearl11(c, .05, -1.02 - b, .185, 'sleep', tilt=a, talk=.5 + .5 * math.sin(t * 1.7), t=t)
        else:
            with At(c, .04 * (1 if kind % 2 else -1), -1.02 - b, .185, a): lw = .11; ears10(c, sk, .17); disc(c, 0, 0, 1); fs(c, sk, lw); face10(c, 'sleep', talk=.4 + .5 * math.sin(t * 1.7 + kind), brow='3A2A2E', lw=lw); sv(c, 'M-1.10 -.26 C-1.18 -.96 -.70 -1.40 0 -1.40 C.70 -1.40 1.18 -.96 1.10 -.26 C.60 -.50 -.60 -.50 -1.10 -.26 Z'); fs(c, hel, lw); rr(c, -.22, -1.04, .44, .36, .1); fs(c, '4A5276', lw * .8); disc(c, 0, -.86, .13); fs(c, 'FFF3B8', lw * .6)
    for i in range(3): v = (t * .45 + i / 3 + kind * .21) % 1; text(c, 'Z', x + s * (.28 + .22 * v), y - s * (1.20 + .55 * v), s * (.10 + .14 * v), mix(PAPER, rgb('8FA8FF'), .3), stroke=s * .016) if v < .85 else None
# ---------------- his bright pictures ----------------
def sunburst11(c, x, y, a='F2B45A', b='FFD489', n=18, t=0.0, r=1700):
    c.set_source_rgb(*rgb(b)); c.paint(); c.set_source_rgb(*rgb(a)); [(c.move_to(x, y), c.line_to(x + r * math.cos(q), y + r * math.sin(q)), c.line_to(x + r * math.cos(q + math.pi / n), y + r * math.sin(q + math.pi / n)), c.close_path(), c.fill()) for q in (2 * math.pi * i / n + t * .12 for i in range(n))]
def butter11(c, t, u, melt=0.0):
    """Yellow, like butter: a slice of toast as big as a bed."""
    sunburst11(c, 960, 560, 'F7B53E', 'FFD45E', 18, t)
    with At(c, 960, 590, 1 + .03 * math.sin(t * 2), -.05):
        sv(c, 'M-430 250 L-430 -90 C-540 -130 -520 -330 -330 -340 C-120 -380 120 -380 330 -340 C520 -330 540 -130 430 -90 L430 250 C430 300 400 320 360 320 L-360 320 C-400 320 -430 300 -430 250 Z'); fill_stroke(c, rgb('B8743E'), 18); sv(c, 'M-382 236 L-382 -112 C-470 -150 -450 -286 -318 -296 C-120 -330 120 -330 318 -296 C450 -286 470 -150 382 -112 L382 236 C382 262 366 276 340 276 L-340 276 C-366 276 -382 262 -382 236 Z'); fillc(c, 'F0C27A'); R = random.Random(3); [(oval(c, R.uniform(-340, 340), R.uniform(-270, 250), R.uniform(8, 22), R.uniform(5, 12), R.uniform(0, 3)), fillc(c, 'D9A05A', .7)) for _ in range(46)]
        k = ease(melt); sv(c, f'M{-150 - 110 * k} {20 + 40 * k} C{-190 - 120 * k} {-70 - 40 * k} {-60} {-120 - 60 * k} 40 {-104 - 50 * k} C{190 + 120 * k} {-90 - 40 * k} {210 + 130 * k} {40 + 50 * k} {130 + 90 * k} {90 + 80 * k} C{90 + 40 * k} {130 + 130 * k} {30} {100 + 60 * k} -20 {110 + 70 * k} C{-60 - 60 * k} {180 + 110 * k} {-110 - 80 * k} {120 + 60 * k} {-150 - 110 * k} {20 + 40 * k} Z'); fillc(c, 'FFE27A'); c.set_source_rgba(*rgb('E8A93A'), .8); sv(c, f'M{-150 - 110 * k} {20 + 40 * k} C{-190 - 120 * k} {-70 - 40 * k} {-60} {-120 - 60 * k} 40 {-104 - 50 * k} C{190 + 120 * k} {-90 - 40 * k} {210 + 130 * k} {40 + 50 * k} {130 + 90 * k} {90 + 80 * k} C{90 + 40 * k} {130 + 130 * k} {30} {100 + 60 * k} -20 {110 + 70 * k} C{-60 - 60 * k} {180 + 110 * k} {-110 - 80 * k} {120 + 60 * k} {-150 - 110 * k} {20 + 40 * k} Z'); c.set_line_width(8); c.stroke()
        poly(c, [(-120, -70), (70, -110), (150, -40), (-40, 6)]); fill_stroke(c, rgb('FFF0A0'), 12); poly(c, [(-120, -70), (-40, 6), (-40, 80 - 30 * k), (-120, 2 - 24 * k)]); fill_stroke(c, rgb('F2C23E'), 12); poly(c, [(-40, 6), (150, -40), (150, 34 - 30 * k), (-40, 80 - 30 * k)]); fill_stroke(c, rgb('FFD85A'), 12); line(c, [(-70, -66), (40, -90)], 12, (1, 1, 1), .8)
    [line(c, [(x + 24 * math.sin(yy / 60 + t * 3 + x), 330 - yy) for yy in range(0, 190, 20)], 12, (1, 1, 1), .45) for x in (800, 960, 1120)]
def home11(c, t, u, on=1.0, walk=True):
    """Somebody left one on for you: a dark street, and one window."""
    vgrad(c, [(0, '050820'), (.5, '101C50'), (1, '25397E')], 0, 800); R = random.Random(6); [(disc(c, R.uniform(0, W), R.uniform(14, 420), R.uniform(1.2, 3)), fillc(c, (1, 1, 1), R.uniform(.25, .9))) for _ in range(120)]
    for i in range(6):
        x = 60 + 330 * i; h = 300 + 50 * (i % 2); me = i == 3; col = mix(rgb(('5A4A8A', '4A5A94', '6A4A7E', '7A5A6E', '4E5290', '5E4A84')[i]), INK, .42 if not me else .10); rr(c, x - 125, 800 - h, 250, h + 10, 6); fill_stroke(c, col, 10); poly(c, [(x - 155, 800 - h + 8), (x, 800 - h - 130), (x + 155, 800 - h + 8)]); fill_stroke(c, mix(rgb('3A2E60'), INK, .3 if not me else .0), 10)
        for wx, wy in ((-62, 90), (62, 90), (62, 200)):
            lit = on if me and (wx, wy) == (62, 200) else 0; rr(c, x + wx - 36, 800 - h + wy - 34, 72, 74, 6); fill_stroke(c, mix(rgb('1A2050'), SUN_L, lit), 9)
            if lit > .02: glow(c, x + wx, 800 - h + wy, 420, SUN, .75 * lit); line(c, [(x + wx, 800 - h + wy - 34), (x + wx, 800 - h + wy + 40)], 7, INK); poly(c, [(x + wx - 30, 800 - h + wy + 44), (x + wx + 30, 800 - h + wy + 44), (x + wx + 170, 1000), (x + wx - 90, 1000)]); fillc(c, SUN_L, .16 * lit)
        rr(c, x - 92, 800 - 130, 66, 134, 6); fill_stroke(c, mix(rgb('8A4A4A'), INK, .5 if not me else .15), 9)
    c.rectangle(-10, 806, W + 20, 300); fill_stroke(c, rgb('1C2550'), 9); [line(c, [(x, 930), (x + 130, 930)], 9, rgb('6A7AB8'), .5) for x in range(20, W, 290)]
    if walk: x = lerp(300, 760, clamp(u / 3.4)); hwalk11(c, x, 942, 330, t, 1.0, .85, 1, mood='tired' if u < 1.6 else 'happy', look=(.5, -.2))
def moonfact11(c, t, u, dark=0.0):
    """The sun gives it, the moon gives it back. dark: a stone lid between them."""
    c.set_source_rgb(*rgb('0B0F30')); c.paint(); R = random.Random(9); [(disc(c, R.uniform(0, W), R.uniform(0, H), R.uniform(1, 3)), fillc(c, (1, 1, 1), R.uniform(.2, .8))) for _ in range(150)]
    glow(c, 210, 420, 620, SUN, .8); disc(c, 210, 420, 190 + 5 * math.sin(t * 3)); fill_stroke(c, SUN, 14); disc(c, 180, 390, 130); fillc(c, SUN_L, .8); L_ = 1 - dark
    for i in range(7):      # light on its way to him, and back
        q = ((t * .55 + i / 7) % 1); x = lerp(420, 1130, q); y = lerp(420 + (i - 3) * 34, 400 + (i - 3) * 22, q)
        if dark < .5 or x < 780: line(c, [(x, y), (x + 70, y)], 13, SUN_L, math.sin(math.pi * q) * (1 if dark < .5 else ease((790 - x) / 60)))
        if dark < .02: q2 = ((t * .55 + i * .39 + .4) % 1); an = lerp(.62, 2.52, i / 6); ra = lerp(240, 520, q2); line(c, [(1180 + math.cos(an) * ra, 470 + math.sin(an) * ra), (1180 + math.cos(an) * (ra + 66), 470 + math.sin(an) * (ra + 66))], 12, rgb('DDE6FF'), math.sin(math.pi * q2))
    if dark > .02: k = out_back(dark, 1.2); rr(c, 800, lerp(-900, 60, k), 90, 900, 30); fill_stroke(c, rgb('8E6A62'), 14); [line(c, [(816, lerp(-900, 60, k) + 90 + 120 * i), (874, lerp(-900, 60, k) + 110 + 120 * i)], 9, INK, .4) for i in range(7)]
def bottle11(c, t, x, y, s, fill, a=1.0, col=(.66, .80, 1.0), stream=True, inside=None):
    """A bottle under a tap, drawn as light. fill 0..1. (x, y): the middle of its bottom."""
    with At(c, x, y, s):
        d = 'M-.42 0 C-.46 0 -.48 -.04 -.48 -.08 L-.48 -1.30 C-.48 -1.60 -.17 -1.66 -.16 -1.90 L-.16 -2.16 L.16 -2.16 L.16 -1.90 C.17 -1.66 .48 -1.60 .48 -1.30 L.48 -.08 C.48 -.04 .46 0 .42 0 Z'; c.save(); sv(c, d); c.clip(); h = -.02 - 1.80 * fill; P = [(-.6 + .06 * i, h + .012 * math.sin(i * 1.1 + t * 9)) for i in range(21)]; c.new_path(); c.move_to(-.6, .1); [c.line_to(*q) for q in P]; c.line_to(.6, .1); c.close_path(); c.set_source_rgba(.25, .55, 1.0, .55 * a); c.fill(); line(c, P, .03, (.8, .93, 1), a)
        for i in range(9): q = (t * 1.3 + i / 9) % 1; disc(c, .10 * math.sin(i * 5) + .04 * math.sin(t * 5 + i), h + .5 * (1 - q) * (1 - h) * .3 + .05, .02 + .015 * (i % 3)); c.set_source_rgba(.85, .95, 1, .7 * a * q); c.fill()
        if inside: inside(c, h)
        c.restore()
        if stream: line(c, [(.0, -3.4), (.0, h - .02)], .10, (.55, .80, 1.0), .9 * a); line(c, [(-.02, -3.4), (-.02, h - .02)], .03, (1, 1, 1), .8 * a)
        sv(c, d); c.set_source_rgba(*col, a); c.set_line_width(.055); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); line(c, [(-.34, -1.22), (-.34, -.30)], .04, (1, 1, 1), .5 * a)
def students11(c, t, day=0.0, out=0.0):
    """1999: thirty-five of them, up on a ledge, and the water below. day 0..5, out: they walk into the sun."""
    vgrad(c, [(0, '3A2A4A'), (1, '6A4A52')], 0, H); R = random.Random(12); COLS = ('E8485A', 'F2C14E', '4A9AD8', '4AA86A', 'E8743E', 'B48CE4', 'FF9CC4', '5CC8C8')
    if out > .01: glow(c, 1840, 380, 900, rgb('FFE9A8'), .9 * out); disc(c, 1880, 420, 210); fillc(c, 'FFF6D8', out)
    c.new_path(); _blobpath(c, [(-60, -80), (W + 80, -80), (W + 80, 120), (1500, 210), (1000, 150), (500, 220), (-60, 160)]); fill_stroke(c, rgb('4A3448'), 12); c.new_path(); _blobpath(c, [(-80, 640), (500, 610), (1100, 626), (1500, 600), (W + 100, 590), (W + 100, 900), (1200, 860), (600, 900), (-80, 880)]); fill_stroke(c, rgb('C89470'), 12)
    lv = lerp(790, 960, ease(day / 5)) + 7 * math.sin(t * 2); P = [(x, lv + 9 * math.sin(x / 60 + t * 3)) for x in range(-20, W + 40, 24)]; c.new_path(); c.move_to(-20, H + 20); [c.line_to(*q) for q in P]; c.line_to(W + 20, H + 20); c.close_path(); fillc(c, '2F6FA8', .92); line(c, P, 8, (.8, .93, 1))
    N_ = 35
    for i in range(N_): row = i % 2; x0 = 120 + (i / N_) * 1420 + 14 * (i % 3); q = ease(clamp(out * 1.9 - i / N_ * .8)); x = lerp(x0, 1830 + 8 * (i % 7), q); y = 632 - 34 * row - 10 * math.sin(x / 260); mini11(c, 'kid', x, y - (abs(math.sin(t * 9 + i)) * 7 if q > 0 and q < 1 else 0), 112, t + i, walk=1.0 if 0 < q < 1 else 0, face=1, col=COLS[i % 8], lampon=(i % 4 == 0), arms=(.9 if out > .5 and i % 3 == 0 else 0)) if q < .985 else None
def weeks11(c, t, wk, board=1.0):
    """Ten weeks: people of all ages, some blind and some not, click at a board and listen. board: how much one sees of the row of weeks."""
    vgrad(c, [(0, '3E2A5E'), (1, '6A4A8E')], 0, H); c.rectangle(-30, 800, W + 60, 320); fill_stroke(c, rgb('8A6AA8'), 9)
    F_ = [('F2C7A2', 'E8D9A8', 'E8485A', 1, 0), ('8A5A42', '2A2030', '4AA86A', 0, 1), ('E8B48C', 'C8C4CC', '4A9AD8', 1, 0), ('C98A62', '3A2A2E', 'F2C14E', 0, 1), ('F6D8C0', '8A5A3A', 'E8743E', 1, 0)]
    for i, (sk, hr, co, shades, fold) in enumerate(F_):
        x = 250 + 355 * i; u = (t * 1.25 + i * .37) % 1.25; bx = x + 128; rr(c, bx, 360 + 14 * math.sin(i), 26, 300, 10); fill_stroke(c, rgb('FFE9C6'), 9)
        for k in (0, .07): w = u - k; (c.new_path(), c.arc(x + 40, 520, 20 + 190 * w, -.7, .7), c.set_source_rgba(*PINK, .9 * (1 - w / .42)), c.set_line_width(8), c.stroke()) if 0 < w < .42 else None; w2 = u - .44 - k; (c.new_path(), c.arc(bx, 520, 10 + 170 * w2, math.pi - .7, math.pi + .7), c.set_source_rgba(1, .8, .9, .8 * (1 - w2 / .42)), c.set_line_width(6), c.stroke()) if 0 < w2 < .42 else None
        c.new_path(); c.move_to(x - 92, 830); c.curve_to(x - 96, 680, x - 60, 610, x, 606); c.curve_to(x + 60, 610, x + 96, 680, x + 92, 830); c.close_path(); fill_stroke(c, rgb(co), 10)
        with At(c, x, 510, 80): lw = .115; ears10(c, sk, .18); disc(c, 0, 0, 1); fs(c, sk, lw); sv(c, 'M-1.02 -.10 C-1.12 -.90 -.60 -1.20 0 -1.18 C.60 -1.20 1.12 -.90 1.02 -.10 C.84 -.52 .50 -.62 0 -.60 C-.50 -.62 -.84 -.52 -1.02 -.10 Z'); fs(c, hr, lw); m = .5 if u < .12 else 0; oval(c, .10, .52, .10, .05 + .12 * m); fillc(c, INK)
        with At(c, x, 510, 80):
            if shades: line(c, [(-.95, -.02), (.95, -.02)], .09, INK); [(rr(c, s * .40 - .30, -.18, .60, .40, .16), fill_stroke(c, rgb('2A2348'), .09)) for s in (-1, 1)]
            else: line(c, [(-1.0, .02), (1.0, .02)], .42, INK); line(c, [(-1.0, .02), (1.0, .02)], .30, rgb('F6F2EA'))
        if shades: line(c, [(x - 96, 640), (x - 150, 830)], 18, INK); line(c, [(x - 96, 640), (x - 139, 790)], 9, rgb('F7F9FF')); line(c, [(x - 142, 800), (x - 150, 828)], 9, rgb('F0384A'))
    if board < .02: return
    c.push_group()
    for i in range(10): on = i < wk; x = 960 + (i - 4.5) * 92; k = popt(wk - i + 1, 1, .5, 1.8) if on else 1; rr(c, x - 38 * k, 200 - 38 * k, 76 * k, 76 * k, 14); fill_stroke(c, SUN if on else rgb('4A356E'), 7); text(c, str(i + 1), x, 217, 46, INK if on else rgb('8A76AE'))
    text(c, 'WEEK', 960, 130, 58, PAPER, stroke=9); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(min(1, board))
# ---------------- two people in the dark ----------------
def dusk11(c, t, amb=0.0): c.set_source_rgb(*DARKB); c.paint()
def duo11(c, t, xh=690, xl=1240, y=470, r=170, him={}, her={}, dark=.62, rim=None, ra=.0, ph=0.0, order=0, col=DARKB):
    """The two of them next to each other. dark: how much the dark has of them; rim: whose sound draws their outlines."""
    def a(): lit11(c, (xh - r * 2.6, y - r * 2.2, xh + r * 2.6, H), lambda c: hb11(c, xh, y, r, t, 1.0, 0.0, **{k: v for k, v in him.items() if k not in ('sweat',)}), dark, None, 0, col, rim, ra, 5); q = {k: v for k, v in him.items() if k in ('mood', 'look', 'tilt', 'blink', 'talk', 'sweat')}; disc(c, xh, y, r * .955); c.save(); c.clip(); c.set_source_rgba(.075, .080, .19, 1 - ph if ph < 1 else 0); c.paint(); c.restore(); face11(c, xh, y, r, t=t, **q); capdark11(c, xh, y, r, q.get('tilt', 0), .86); [lit11(c, (xh - r * 3, y - r * 3, xh + r * 3, H), lambda c: sleeve(c, (xh + (-1, 1)[i] * r * .82, y + r * 1.75), (xh + h[0] * r, y + h[1] * r), r, him.get('bends', (1, -1))[i]), dark, None, 0, col, rim, ra, 5) for i, h in enumerate(him.get('hands') or ()) if h and h[1] < 1.15 and abs(h[0]) < 1.25]
    def b(): lit11(c, (xl - r * 2.8, y - r * 2.4, xl + r * 2.8, H), lambda c: lb11(c, xl, y + r * .06, r * .98, t, **her), dark, None, 0, col, rim, ra, 5)
    (a(), b()) if order == 0 else (b(), a())
if __name__ == '__main__':
    import sys
    F = [lambda c, t: map11(c, t, lev=0, tod='eve', him=(765, 925, 62), light=(765, 890, 200, SUN, .5)), lambda c, t: map11(c, t, lev=.47, tod='storm', rain=1, him=(1950, 838), her=(2030, 838)), lambda c, t: map11(c, t, lev=.92, glowing=True, him=(2270, 545), her=(2340, 545), hph=0), lambda c, t: map11(c, t, lev=.05, tod='good', flow=1, breath=.6),
         lambda c, t: out11(c, t, 'eve', front=lambda c: hwalk11(c, 700, 1100, 300, t, lantern_=1)), lambda c, t: out11(c, t, 'rain', (1500, 760, 1.2), rain=1), lambda c, t: out11(c, t, 'dawn', ivy=0), lambda c, t: (gas11(c, t), earl11(c, 930, 1010, 420, t, mood='shock')),
         lambda c, t: butter11(c, t, 1, .5), lambda c, t: home11(c, t, 2), lambda c, t: moonfact11(c, t, 1), lambda c, t: students11(c, t, 3), lambda c, t: weeks11(c, t, 6), lambda c, t: (dusk11(c, t), duo11(c, t, him=dict(mood='grin', look=(.6, 0), sweat=1), her=dict(mood='happy', look=(-.6, 0)), rim=(.4, .5, .9), ra=.35)),
         lambda c, t: (dusk11(c, t), bottle11(c, t, 960, 900, 330, .5)), lambda c, t: (out11(c, t, 'dawn', (900, 760, 1.1), ivy=0), [sleeper11(c, 420 + 330 * i, 1000, 420, i, t, earl=i == 0) for i in range(4)]),
         lambda c, t: card11(c, 1.2, t, 1), lambda c, t: card11(c, 1.2, t, 2), lambda c, t: card11(c, 1.0, t, 3), lambda c, t: card11(c, 1.2, t, 4), lambda c, t: card11(c, 1.2, t, 5)]
    def draw(c, t): i = int(t); F[i](c, 40.0 + t); hud11(c, (30, 90, 5, 430, 30, 70, 510, 40, 130, 210, 185, 150, 445, 3, 316, 505, 23, 159, 224, 295, 424)[i])
    ids = [int(q) for q in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(F)); stills(draw, [i + .3 for i in ids], sys.argv[1], 4, .30)
