"""Set pieces for Long 10, part 3: February 31 and after, where nothing ever happened. `voidset10`: paper for a ground, rails, and only what a lamp shows; `edge` is where the page ends. `cabrails10`: the same from the driver's seat.
`hole10`: the hole for the nail, which is not the moon. `pencilsky10`: Gus writes across the sky. `drop10`. Inside the train: `lounge10`, `diner10`, `cab10`. `peel10` turns a whole picture like a page. `morning10`: the other end, with the big page that the trains come through."""
from leapland import *

# ---------------- nothing ----------------
def cloth10(P, hw=0): return P
def ground10(c, edge=None, x0=-3000, x1=6000, y=868):
    """Blank paper: a ground without anything on it. edge: x where it ends."""
    x1 = edge if edge is not None else x1; R = random.Random(4); P = [(x0, y)] + [(x1, y)]
    if edge is not None: P += [(x1 + 14 * math.sin(i * 2.3) + R.uniform(-9, 9), y + 26 * i) for i in range(1, 12)]
    P += [(P[-1][0], y + 900), (x0, y + 900)]; poly(c, P); fl8(c, 'E9DFC9'); c.save(); poly(c, P); c.clip(); [line(c, [(x, y), (x - 260, y + 320)], 4, Q('C9BBA6'), .7) for x in range(int(x0), int(x1) + 600, 420)]; line(c, [(x0, y + 120), (x1 + 40, y + 120)], 4, Q('C9BBA6'), .7); c.restore(); line(c, [(x0, y), (x1, y)], 8, inkk())
    if edge is not None: line(c, P[1:12], 9, inkk()); sv(c, f'M{x1 - 4} {y + 3} C{x1 + 26} {y - 6} {x1 + 40} {y + 14} {x1 + 26} {y + 34}'); c.set_source_rgb(*Q('FFFAEE')); c.set_line_width(7); c.stroke()
def voidset10(c, t, things, holes, edge=None, dark=.935, off=0.0, tod='lamp10', glows=(), before=None):
    """things(c): who and what stands there (the rail lies at y 838). holes: (x, y, radius, soft, strength): what the lamps show. edge: where the paper ends (the rails go on a little)."""
    c.save(); c.set_source_rgb(*rgb('04050E')); c.paint(); c.restore()
    if before: before(c)
    with light_(tod):
        ground10(c, edge); x1 = edge + 150 if edge is not None else 5000; track10(c, 838, t, off, 'A88A6E', 'C9CDE0', -2600, x1)
        if edge is not None: rr(c, x1 - 26, 830, 40, 20, 4); fs(c, 'C9CDE0', 6)
        things(c)
    night(c, dark, holes, (.012, .016, .045))
    for x, y, r, a in glows: screen(c, x, y, r, 'FFD890', a)
def lanternhand10(c, h, s, t, lit=1.0, red=False):
    """The lantern that hangs from a hand at h."""
    glow(c, h[0], h[1] + s * .62, s * 2.3, SUN, .42 * lit * flick(t)); lantern(c, h[0], h[1] + s * .62, s, lit); glow(c, h[0], h[1] + s * .66, s * 1.0, SUN_L, .80 * lit)
def backglow10(c, x, y, s, t, a=1.0): glow(c, x, y, s * 7.5, SUN, .40 * a * flick(t)); glow(c, x, y, s * 3.4, SUN, .50 * a * flick(t))      # the light of a lantern on what is behind it: draw it before the one who holds it
def cabrails10(c, t, off=0.0, hz=470, cx=960, bright=1.0, far=14.0, edge=None, y1=1080):
    """The track from the driver's seat, by the light of the engine. off: how far one has come (in ties)."""
    c.rectangle(-60, -60, W + 120, H + 120); fillc(c, '03040C'); K = 640.0; pr = lambda x, z: (cx + x * K / z, hz + 1.05 * K / z); fr = off % 1.0; n = int(far) + 2
    f = lambda z: bright * clamp(1.0 - (z - 1.0) / far) ** 1.5
    for i in range(40, 0, -1):      # the paper, in stripes that get darker with distance
        z0, z1 = 1.0 + (far - 1) * (i - 1) / 40, 1.0 + (far - 1) * i / 40
        a, b = pr(-3.2, z0), pr(3.2, z0); d, e = pr(3.2, z1), pr(-3.2, z1); poly(c, [a, b, d, e]); fillc(c, mix(rgb('03040C'), rgb('B9AE98'), .55 * f(z1)))
    for i in range(n, -1, -1):
        z = 1.02 + i - fr
        if z < .62: continue
        a, b = pr(-1.15, z), pr(1.15, z); d, e = pr(1.15, z + .30), pr(-1.15, z + .30); k = f(z); poly(c, [a, b, d, e]); fillc(c, mix(rgb('03040C'), rgb('A07E5E'), k)); poly(c, [a, b, d, e]); c.set_source_rgba(*mix(rgb('03040C'), INK, .8), k); c.set_line_width(max(1.5, 9 / z)); c.stroke()
    for m in (-1, 1):
        for i in range(30, 0, -1): z0, z1 = .62 + (far - .62) * ((i - 1) / 30) ** 1.6, .62 + (far - .62) * (i / 30) ** 1.6; P = [pr(m * .72 - .055, z0), pr(m * .72 + .055, z0), pr(m * .72 + .055, z1), pr(m * .72 - .055, z1)]; poly(c, P); fillc(c, mix(rgb('03040C'), rgb('E8ECFF'), f(z1)))
def hole10(c, x, y, r, t=0.0, warm=0.0, see=0.0, halo=1.0, torn=1.0):
    """A round hole in the paper of the sky. Everybody thinks it is the moon. warm: 0 lamp light, 1 the sun comes up behind it. see: how much one can make out of the room behind."""
    col = mix(rgb('FFF4D6'), rgb('FFC86A'), warm); glow(c, x, y, r * (3.4 + .1 * math.sin(t)) * halo, col, .42 + .2 * warm); disc(c, x, y, r); g = cairo.RadialGradient(x, y - r * .1, r * .1, x, y, r); g.add_color_stop_rgb(0, *mix(col, (1, 1, 1), .5)); g.add_color_stop_rgb(1, *col); c.set_source(g); c.fill()
    if see > .02:
        c.save(); disc(c, x, y, r * .97); c.clip(); c.push_group(); c.set_source_rgb(*mix(col, rgb('E9B56A'), .35)); c.paint(); glow(c, x - r * .42, y - r * .30, r * .75, (1, 1, .9), .95); sv(c, f'M{x - r * .66} {y - r * .28} L{x - r * .18} {y - r * .28} L{x - r * .28} {y - r * .62} L{x - r * .56} {y - r * .62} Z'); fillc(c, 'E8503A', .75); line(c, [(x - r * .42, y - r * .26), (x - r * .42, y + r * .5)], r * .06, rgb('8A5A4A'), .7)
        clockx, a = x + r * .50, .5 * math.sin(t * math.pi); disc(c, clockx, y - r * .38, r * .25); fillc(c, 'FFF6DC', .95); disc(c, clockx, y - r * .38, r * .25); c.set_source_rgba(*rgb('8A5A4A'), .8); c.set_line_width(r * .05); c.stroke(); line(c, [(clockx, y - r * .38), (clockx + r * .10, y - r * .50)], r * .04, rgb('3A3558'), .8); line(c, [(clockx, y - r * .1), (clockx + r * .46 * math.sin(a), y - r * .1 + r * .46 * math.cos(a))], r * .035, rgb('8A5A4A'), .8); disc(c, clockx + r * .46 * math.sin(a), y - r * .1 + r * .46 * math.cos(a), r * .075); fillc(c, 'F2C14E', .95)
        rr(c, x - r * .30, y + r * .34, r * .34, r * .34, r * .05); fillc(c, '5A7AA8', .85); [line(c, [(x - r * .22 + r * .1 * i + r * .03 * math.sin(q * .9 + t * 2 + i), y + r * .30 - q * r * .07) for q in range(8)], r * .035, (1, 1, 1), .6) for i in range(3)]; line(c, [(x - r, y + r * .70), (x + r, y + r * .70)], r * .06, rgb('8A5A4A'), .8); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(see); c.restore()
    if torn < .05: return
    P = [(x + (r + 3 + 3.5 * math.sin(q * 5.1) + 2.5 * math.sin(q * 11.3 + 1)) * math.cos(q), y + (r + 3 + 3.5 * math.sin(q * 5.1) + 2.5 * math.sin(q * 11.3 + 1)) * math.sin(q)) for q in [i * 2 * math.pi / 60 for i in range(61)]]; line(c, P, max(3, r * .055), rgb('D9CDB8'), .85 * torn); line(c, [(a + 2, b + 3) for a, b in P[4:28]], max(1.5, r * .022), rgb('6E6450'), .7 * torn)
def pencilsky10(c, words, show, t, x=960, y=300, size=190, shake=1.0, pencil=True, a=1.0, col='C6CCEC', hl=0.0, seed=7, lift=0.0, trem=1.0, rows=None, gap=1.12):
    """Gus writes in the sky. words: a line, or several (rows). show: how many letters are there. Returns the place of the point."""
    L_ = rows or [words]; tip = None; n = 0; c.push_group()
    for i, w in enumerate(L_):
        k = show - n; n += len(w)
        if k <= 0: break
        q = gustext10(c, w, x, y + i * size * gap, size, rgb(col), 'c', seed + i, shake, k, t, 1.0, .062, hl=hl); tip = q or tip
    g = c.pop_group(); c.save(); c.translate(0, 0); c.set_source_rgba(.75, .80, 1, .16 * a); [(c.save(), c.translate(6 * math.cos(q), 6 * math.sin(q)), c.mask(g), c.restore()) for q in (0, 1.57, 3.14, 4.71)]; c.restore(); c.set_source(g); c.paint_with_alpha(a)
    if pencil and tip: jx, jy = 5 * trem * math.sin(t * 31) + 4 * trem * math.sin(t * 47 + 1), 4 * trem * math.sin(t * 37 + 2); pencil10(c, tip[0] + jx, tip[1] + jy - lift, size * 6.4, .52 + .012 * math.sin(t * 29))
    return tip
def drop10(c, x, y, s, a=1.0, col=('BFE4FF', '6FB4F0')):
    """One drop."""
    sv(c, f'M{x} {y - s} C{x + s * .20} {y - s * .45} {x + s * .52} {y - s * .15} {x + s * .52} {y + s * .16} C{x + s * .52} {y + s * .46} {x + s * .28} {y + s * .66} {x} {y + s * .66} C{x - s * .28} {y + s * .66} {x - s * .52} {y + s * .46} {x - s * .52} {y + s * .16} C{x - s * .52} {y - s * .15} {x - s * .20} {y - s * .45} {x} {y - s} Z'); g = cairo.LinearGradient(x - s, y - s, x + s, y + s); g.add_color_stop_rgba(0, *rgb(col[0]), a); g.add_color_stop_rgba(1, *rgb(col[1]), a); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(3, s * .07)); c.stroke(); oval(c, x - s * .20, y + s * .12, s * .09, s * .19, .3); fillc(c, (1, 1, 1), .85 * a)
def wet10(c, x, y, r, u, t=0.0):
    """Where the drop fell the paper goes thin, and the light comes through."""
    k = out_cubic(min(1, u / .7)); oval(c, x, y, r * k, r * .26 * k); g = cairo.RadialGradient(x, y, 0, x, y, r * k); g.add_color_stop_rgba(0, 1, .90, .62, .85); g.add_color_stop_rgba(.7, 1, .80, .48, .55); g.add_color_stop_rgba(1, .8, .62, .40, .25); c.save(); c.translate(0, y); c.scale(1, .26); c.translate(0, -y); c.set_source(g); c.arc(x, y, r * k, 0, 2 * math.pi); c.fill(); c.restore(); oval(c, x, y, r * k, r * .26 * k); c.set_source_rgba(*Q('8A7A62'), .8); c.set_line_width(5); c.stroke(); glow(c, x, y - 20, r * 1.5 * k, rgb('FFD98A'), .30)
    if u < .8: [(oval(c, x, y, r * (.6 + 1.6 * u + .3 * i), r * .26 * (.6 + 1.6 * u + .3 * i)), c.set_source_rgba(.75, .88, 1, .7 * (1 - u / .8)), c.set_line_width(6), c.stroke()) for i in range(2)]; [drop10(c, x + r * 1.5 * u * math.cos(q) * 1.2, y - 150 * math.sin(math.pi * min(1, u / .7)) * (.6 + .4 * abs(math.sin(q * 3))), 15, 1 - u / .8) for q in (0.4, 1.2, 2.0, 2.8)]

# ---------------- inside ----------------
LW10 = 640
def lounge10(c, t, view=None, lit=1.0, n=5, sway=0.0, cal=None, frost=0.0, rackstuff=True, x0=0, curtains=False):
    """The car they all sit in, seen from the aisle: windows, lamps, a rack, a long sofa. n windows, 640 apart; window i has its middle at x = 320 + 640 i, y 390. view(c, i): what one sees outside (painted 460 x 300, origin in the middle)."""
    w = n * LW10; c.rectangle(x0 - 40, -40, w + 80, 700); fl8(c, 'EBD9B4'); c.rectangle(x0 - 40, -40, w + 80, 132); fl8(c, 'F7EED8'); c.rectangle(x0 - 40, 86, w + 80, 12); fl8(c, 'FFC23D'); c.rectangle(x0 - 40, 560, w + 80, 420); fl8(c, 'A8583E'); [line(c, [(x, 570), (x, 960)], 4, inkk(), .28) for x in range(int(x0), int(x0 + w), 80)]
    rr(c, x0 - 40, 150, w + 80, 16, 8); fs(c, 'D9A441', 7)
    if rackstuff: R = random.Random(8); [(rr(c, x0 + 60 + 330 * i + R.uniform(0, 70), 150 - h, wd, h, 9), fs(c, col, 8), line(c, [(x0 + 60 + 330 * i + 60, 150 - h - 6), (x0 + 60 + 330 * i + 110, 150 - h - 6)], 9, inkk())) for i, (h, wd, col) in enumerate([(R.uniform(44, 70), R.uniform(110, 170), R.choice(('8A5A3C', '4F7A8A', 'B8344A', '6A5AA8', 'C98A3C'))) for _ in range(int(w / 330))])]
    for i in range(n):
        x = x0 + LW10 * i + 320; rr(c, x - 244, 226, 488, 328, 34); fs(c, 'C98A4E', 12); rr(c, x - 222, 246, 444, 288, 24); c.set_source_rgb(*rgb('0A1038')); c.fill(); c.save(); rr(c, x - 222, 246, 444, 288, 24); c.clip(); c.translate(x, 390); (view(c, i) if view else None); c.translate(-x, -390)
        if frost > .02: g = cairo.RadialGradient(x, 390, 260 * (1 - .75 * frost), x, 390, 300); g.add_color_stop_rgba(0, .85, .93, 1, 0); g.add_color_stop_rgba(1, .85, .93, 1, .92 * min(1, frost * 1.5)); c.set_source(g); c.paint()
        line(c, [(x - 180, 440), (x - 90, 262)], 16, (1, 1, 1), .10); line(c, [(x - 140, 470), (x - 34, 262)], 8, (1, 1, 1), .10); c.restore(); rr(c, x - 222, 246, 444, 288, 24); c.set_source_rgb(*inkk()); c.set_line_width(11); c.stroke()
        if curtains: [(sv(c, f'M{x + k * 252} 214 L{x + k * 150} 214 C{x + k * 146} 330 {x + k * 176} 440 {x + k * 214} 566 L{x + k * 262} 566 Z'), fs(c, '9A3A56', 10)) for k in (-1, 1)]
    for i in range(n + 1):
        x = x0 + LW10 * i; rr(c, x - 15, 300, 30, 60, 8); fs(c, 'D9A441', 8); sv(c, f'M{x - 44} 304 L{x + 44} 304 L{x + 27} 236 L{x - 27} 236 Z'); fs(c, 'FFE9A8' if lit > .3 else '8A84A0', 9); (glow(c, x, 280, 190, rgb('FFE0A0'), .60 * lit) if lit > .02 else None)
    if cal: cal(c)
    rr(c, x0 - 80, 612, w + 160, 250, 60); fs(c, '3E7A8C', 13); [line(c, [(x0 + 213 * i, 630), (x0 + 213 * i, 846)], 6, inkk(), .45) for i in range(int(w / 213) + 1)]; [(disc(c, x0 + 106 + 213 * i, 726, 9), fl8(c, '2A5A6A')) for i in range(int(w / 213) + 1)]
    rr(c, x0 - 80, 822, w + 160, 110, 40); fs(c, '4A8C9E', 13); c.rectangle(x0 - 60, 940, w + 120, 260); fl8(c, '7A3A4E'); line(c, [(x0 - 60, 944), (x0 + w + 60, 944)], 10, inkk()); c.rectangle(x0 - 60, 984, w + 120, 20); fl8(c, 'D9A441', .8)
def viewland10(tod='dep10', v=420.0, t=0.0, kind='night'):
    """What goes by outside a window."""
    def f(c, i):
        if kind == 'night':
            vgrad(c, ((0, '0A1038'), (1, '3E3A7E')), -160, 160, 0, 0) if False else None; g = cairo.LinearGradient(0, -150, 0, 150); g.add_color_stop_rgb(0, *rgb('0A1038')); g.add_color_stop_rgb(1, *rgb('4A3E82')); c.set_source(g); c.paint(); R = random.Random(3); [(disc(c, R.uniform(-230, 230), R.uniform(-150, 10), R.choice((1.5, 2.2))), fillc(c, (1, 1, 1), .8)) for _ in range(16)]; c.rectangle(-240, 60, 480, 120); fillc(c, '141A44')
            for j in range(4): x = ((j * 330 + i * 640 - t * v) % 1320) - 500; c.rectangle(x, 22, 60, 50); fillc(c, '1E2456'); c.rectangle(x + 14, 36, 14, 14); fillc(c, 'FFD98A'); line(c, [(x + 170, 80), (x + 170, -20)], 6, rgb('0A0E30'))
        elif kind == 'void': c.set_source_rgb(*rgb('03040C')); c.paint()
        elif kind == 'shut':
            g = cairo.LinearGradient(0, -150, 0, 150); g.add_color_stop_rgb(0, *rgb('4E5A78')); g.add_color_stop_rgb(1, *rgb('98A2B8')); c.set_source(g); c.paint(); c.rectangle(-240, 60, 480, 120); fillc(c, 'B4BACC'); [sheet10(c, ((j * 300 + i * 640 - t * v) % 1200) - 480, 96, 120, 140, ('tree', 'house', 'tower', 'tree')[j], j, t, 'D9DDE8', 6) for j in range(4)]
        elif kind == 'gold': c.set_source_rgb(*rgb('FFE7A8')); c.paint(); glow(c, 0, 0, 340, (1, 1, .9), .9)
    return f
def diner10(c, t, view=None, lit=1.0, sway=0.0):
    """The dining car: one big window, a long table with a white cloth in front (its edge at y 760)."""
    lounge10(c, t, view, lit, 4, rackstuff=False, curtains=True)
def cloth(c, y=760, x0=-60, x1=2700, col='FFFAF0'): c.rectangle(x0, y, x1 - x0, 420); fs(c, col, 12); [line(c, [(x, y + 34), (x - 14, y + 420)], 5, Q('C9BFD0'), .8) for x in range(int(x0) + 70, int(x1), 150)]; line(c, [(x0, y + 26), (x1, y + 26)], 4, Q('C9BFD0'), .8)
def cake10(c, x, y, s, t=0.0, candles=2, lit=1.0, cut=0.0, blow=0.0):
    """Wren's cake."""
    with At(c, x, y, s):
        oval(c, 0, .02, .62, .10); fs(c, 'D8DCEC', .024); rr(c, -.50, -.36, 1.0, .38, .06); fs(c, 'F7B8CC', .030); sv(c, 'M-.50 -.30 C-.44 -.16 -.36 -.16 -.32 -.28 C-.26 -.12 -.16 -.12 -.12 -.27 C-.06 -.14 .04 -.14 .08 -.27 C.14 -.12 .24 -.12 .28 -.27 C.34 -.15 .44 -.16 .50 -.30 L.50 -.38 L-.50 -.38 Z'); fs(c, 'FFFAF0', .024); rr(c, -.34, -.62, .68, .27, .05); fs(c, 'F7B8CC', .030); sv(c, 'M-.34 -.56 C-.28 -.46 -.20 -.46 -.16 -.55 C-.10 -.45 0 -.45 .04 -.55 C.10 -.46 .18 -.46 .22 -.55 C.26 -.47 .32 -.48 .34 -.56 L.34 -.63 L-.34 -.63 Z'); fs(c, 'FFFAF0', .024); text(c, '29', 0, -.06, .24, Q('E8503A')); [(disc(c, -.42 + .21 * i, -.40, .038), fs(c, 'E8354A', .014)) for i in range(5)]
        for i in range(candles):
            a = (-.13 + .26 * i) if candles == 2 else 0; rr(c, a - .026, -.86, .052, .24, .012); fs(c, ('4FC0D8', 'FFC23D')[i % 2], .018)
            if lit > .05: glow(c, a, -.95, .42, SUN, .6 * lit * flick(t, i)); c.save(); c.translate(a, -.855); c.rotate(-blow * .9); flame(c, 0, 0, .19 * lit * (1 - .4 * blow), t, seed=i); c.restore()
            elif blow > 0: line(c, [(a + .03 * math.sin(q * .8 + t * 5), -.88 - q * .045) for q in range(7)], .018, (1, 1, 1), .5 * blow)
def cab10(c, t, lit=.5):
    """The frame of the windshield, the desk with its dials. Paint what is outside first."""
    ink = rgb('0A0C1E'); c.rectangle(-60, -60, W + 120, 150); fillc(c, '1A1838'); [(poly(c, P), fillc(c, '1A1838'), poly(c, P), c.set_source_rgb(*ink), c.set_line_width(12), c.stroke()) for P in ([(-60, -60), (150, -60), (60, 800), (-60, 800)], [(W + 60, -60), (W - 150, -60), (W - 60, 800), (W + 60, 800)], [(928, 60), (992, 60), (1000, 800), (920, 800)])]; line(c, [(60, 92), (W - 60, 92)], 14, ink); sv(c, f'M-60 790 C500 730 1420 730 {W + 60} 790 L{W + 60} 1200 L-60 1200 Z'); fillc(c, '2A2650'); sv(c, f'M-60 790 C500 730 1420 730 {W + 60} 790'); c.set_source_rgb(*ink); c.set_line_width(14); c.stroke()
    for i, (x, q) in enumerate(((430, .7), (610, .3), (1310, .5), (1490, .8))): disc(c, x, 868, 62); fillc(c, 'FFE9B0', .30 + .5 * lit); disc(c, x, 868, 62); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); a = -2.2 + 4.4 * (q + .02 * math.sin(t * 7 + i)); line(c, [(x, 868), (x + 44 * math.sin(a), 868 - 44 * math.cos(a))], 8, rgb('E8503A'))
def backs10(c, t, lit=.7, y=1000):
    """He and the conductor from behind, in front of the windshield."""
    with light_('lamp10', lit):
        x, r = 1220, 150; sv(c, f'M{x - r * 1.5} {y + 300} C{x - r * 1.5} {y - r * .1} {x - r * .8} {y - r * .55} {x} {y - r * .55} C{x + r * .8} {y - r * .55} {x + r * 1.5} {y - r * .1} {x + r * 1.5} {y + 300} Z'); fs(c, '3A4FA0', 16); [(disc(c, x + s * r * a, y - r * 1.5 + r * b, r * q), fs(c, '3A3040', 13)) for s in (-1, 1) for a, b, q in ((.92, -.1, .32), (.98, .32, .30), (.80, .62, .28))]; disc(c, x, y - r * 1.5, r); fs(c, '3A3040', 15)
        sv(c, f'M{x - r * 1.10} {y - r * 1.62} C{x - r * 1.25} {y - r * 2.7} {x + r * 1.25} {y - r * 2.7} {x + r * 1.10} {y - r * 1.62} C{x + r * .6} {y - r * 1.80} {x - r * .6} {y - r * 1.80} {x - r * 1.10} {y - r * 1.62} Z'); fs(c, '2F3F86', 15); sv(c, f'M{x - r * 1.10} {y - r * 1.62} C{x - r * .6} {y - r * 1.80} {x + r * .6} {y - r * 1.80} {x + r * 1.10} {y - r * 1.62} L{x + r * 1.10} {y - r * 1.86} C{x + r * .6} {y - r * 2.04} {x - r * .6} {y - r * 2.04} {x - r * 1.10} {y - r * 1.86} Z'); fs(c, 'C93A4E', 12)
        x = 700; sv(c, f'M{x - r * 1.3} {y + 300} C{x - r * 1.3} {y} {x - r * .8} {y - r * .45} {x} {y - r * .45} C{x + r * .8} {y - r * .45} {x + r * 1.3} {y} {x + r * 1.3} {y + 300} Z'); fs(c, '2BB5A8', 16); rr(c, x - r * .74, y - r * .1, r * 1.48, 400, 40); fs(c, 'FFC23D', 14)
    head(c, 700, y - 150 * 1.42, 150, face=False, tilt=.03 * math.sin(t))

# ---------------- turning the page ----------------
def _half(P, m, n, keep):
    """The part of a polygon on one side of a line (through m, normal n)."""
    out = []; f = lambda q: ((q[0] - m[0]) * n[0] + (q[1] - m[1]) * n[1]) * keep
    for a, b in zip(P, P[1:] + P[:1]):
        fa, fb = f(a), f(b)
        if fa >= 0: out.append(a)
        if fa * fb < 0: u = fa / (fa - fb); out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
    return out
def peel10(c, front, back, p0, p1, page=((0, 0), (W, 0), (W, H), (0, H)), paper='F6ECD6', shade=1.0, lines=True, rays=0.0):
    """front(c) is a page that is turned at its corner p0, which has been pulled to p1; back(c) is what lies behind it."""
    d = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if d < 3: front(c); return
    n = ((p1[0] - p0[0]) / d, (p1[1] - p0[1]) / d); m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); page = list(page); flat = _half(page, m, n, 1); up = _half(page, m, n, -1); back(c)
    if len(up) > 2:      # the shadow of the page on what lies behind it
        c.save(); poly(c, up); c.clip(); g = cairo.LinearGradient(m[0], m[1], m[0] - n[0] * 190, m[1] - n[1] * 190); g.add_color_stop_rgba(0, .05, .03, .12, .50 * shade); g.add_color_stop_rgba(1, .05, .03, .12, 0); c.set_source(g); c.paint(); c.restore()
    if len(flat) > 2: c.save(); poly(c, flat); c.clip(); front(c); c.restore()
    if len(up) > 2:
        F = [(a - 2 * ((a - m[0]) * n[0] + (b - m[1]) * n[1]) * n[0], b - 2 * ((a - m[0]) * n[0] + (b - m[1]) * n[1]) * n[1]) for a, b in up]; c.save(); [(c.save(), c.translate(n[0] * q + 6, n[1] * q + 8), poly(c, F), fillc(c, (.01, .01, .05), .10 * shade), c.restore()) for q in (8, 20, 36)]
        poly(c, F); fillc(c, paper); c.save(); poly(c, F); c.clip()
        if lines: c.save(); q = (-n[1], n[0]); [line(c, [(m[0] + n[0] * a - q[0] * 3000, m[1] + n[1] * a - q[1] * 3000), (m[0] + n[0] * a + q[0] * 3000, m[1] + n[1] * a + q[1] * 3000)], 5, rgb('D9CBB0'), .8) for a in range(60, int(d) + 200, 330)]; c.restore()
        g = cairo.LinearGradient(m[0], m[1], m[0] + n[0] * min(520, d * .62 + 60), m[1] + n[1] * min(520, d * .62 + 60)); [g.add_color_stop_rgba(a, *b) for a, b in ((0, (.20, .13, .24, .72 * shade)), (.10, (.30, .20, .30, .34 * shade)), (.26, (1, 1, 1, .60)), (.46, (1, 1, 1, 0)), (1, (.40, .28, .34, .22 * shade)))]; c.set_source(g); c.paint(); c.restore(); poly(c, F); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()

# ---------------- MORNING ----------------
def bakery10(c, x, y, s=1.0, t=0.0, lit=1.0, rolls=6):
    with At(c, x, y, s):
        rr(c, 0, -330, 360, 330, 8); fs(c, 'F2C9B0', 11); rr(c, -14, -360, 388, 46, 10); fs(c, 'B8344A', 11); text(c, 'BAKERY', 180, -252, 66, Q('B8344A')); rr(c, 26, -168, 200, 130, 8); fs(c, 'FFE2A0' if lit > .4 else '3A4478', 9); [roll10(c, 62 + 66 * (i % 3), -92 + 48 * (i // 3), 56, t, steam=0) for i in range(rolls)]; rr(c, 252, -190, 84, 190, 8); fs(c, '3E8A7E', 9); disc(c, 268, -92, 7); fs(c, 'FFC23D', 4)
        [(sv(c, f'M{4 + 44 * i} -226 L{48 + 44 * i} -226 L{48 + 44 * i} -190 C{42 + 44 * i} -172 {10 + 44 * i} -172 {4 + 44 * i} -190 Z'), fs(c, ('E8503A', 'FFF6E9')[i % 2], 7)) for i in range(5)]; rr(c, 280, -420, 44, 70, 5); fs(c, '8A5A4A', 8); [(disc(c, 302 + 16 * math.sin(i * .9 + t * 1.2), -444 - i * 30 - (t * 26) % 30, 13 + 5 * i), fillc(c, (1, 1, 1), .42 * (1 - i / 5))) for i in range(5)]
def depot10(c, x, y, s=1.0, minute=372, lit=1.0):
    """The station house of MORNING."""
    with At(c, x, y, s): rr(c, 0, -250, 420, 250, 6); fs(c, 'EFE3C8', 11); poly(c, [(-34, -240), (210, -380), (454, -240)]); fs(c, '3E5A9A', 11); clockface10(c, 210, -286, 38, minute); rr(c, 160, -150, 100, 150, 8); fs(c, 'B8344A', 9); [(rr(c, 34 + 250 * k, -170, 92, 92, 8), fs(c, 'FFE2A0' if lit > .4 else '3A4478', 9), line(c, [(80 + 250 * k, -168), (80 + 250 * k, -80)], 6, inkk())) for k in (0, 1)]; sign10(c, 'MORNING', 210, -200, 50, 'E8503A')
def sunrise10(c, t, sx=1180, sy=640, sr=150, up=1.0, tod='dawn10'):
    P = OC[tod]['sky']; vgrad(c, tuple(zip((0, .4, .75, 1), P)), 0, 760); [(poly(c, [(sx, sy), (sx + 2400 * math.cos(a), sy + 2400 * math.sin(a)), (sx + 2400 * math.cos(a + .09), sy + 2400 * math.sin(a + .09))]), fillc(c, 'FFF3C4', .16 * up)) for a in [math.pi + i * .1745 + .03 * t for i in range(-3, 21)]]; glow(c, sx, sy, sr * 4.4, rgb('FFE08A'), .9 * up); disc(c, sx, sy, sr); fillc(c, 'FFF6D0', up); [cloudbank(c, x, y, w, h, rgb('FFF3DC'), .85, i) for i, (x, y, w, h) in enumerate(((140, 210, 420, 70), (1380, 150, 460, 80)))]
def bigpage10(c, t, x=70, y=150, w=860, month='FEBRUARY', first=1, n=28, rows=5, light=None, dark=0.0, xs=27, extra=None, hand=None, red=False):
    """The page at the end of the platform, as big as a barn door: the trains come through it. light: (x, y in boxes from the middle of a box, day, strength): the tiny light in an empty box."""
    q = w / 7; h = pageh10(w, rows); [(line(c, [(k, 60), (k, 880)], 40, inkk()), line(c, [(k, 60), (k, 880)], 24, Q('8A5E40'))) for k in (x - 26, x + w + 26)]; line(c, [(x - 60, 84), (x + w + 60, 84)], 46, inkk()); line(c, [(x - 60, 84), (x + w + 60, 84)], 29, Q('A8744C')); disc(c, x + w / 2, 100, 14); fs(c, '9A98B8', 7); [line(c, [(x + w / 2, 104), (x + w * m, y + 6)], 6, inkk()) for m in (.12, .88)]
    def ex(c, q):
        if light: bx, by = box10(light[2], first, w); px, py = bx + light[0] * q, by + light[1] * q; glow(c, px, py, q * .52, rgb('FFE9A8'), .85 * light[3]); disc(c, px, py, q * .045); fillc(c, (1, 1, .92), light[3])
        if extra: extra(c, q)
    page10(c, x, y, w, t, month, '2027', first, n, rows, xs, dark, extra=ex, hand=hand, red=red)
def vigil10(c, x, y, s=1.0, t=0.0, who=True, lamp=1.0, pencil=True, roll=1.0, pot=1.0, **face):
    """Where Gus waits: a chair, a small table with a lamp, a coffee pot, the roll. (x, y): the floor in the middle."""
    with At(c, x, y, s):
        rr(c, 60, -196, 210, 22, 8); fs(c, 'A8744C', 9); [(line(c, [(q, -176), (q, 0)], 18, inkk()), line(c, [(q, -176), (q, 0)], 9, Q('8A5E40'))) for q in (84, 246)]; line(c, [(112, -196), (112, -300)], 13, inkk()); line(c, [(112, -196), (112, -300)], 6, Q('D9A441')); sv(c, 'M66 -290 L158 -290 L138 -356 L86 -356 Z'); fs(c, 'FFE9A8' if lamp > .3 else 'C9A890', 9); (screen(c, 112, -300, 420, 'FFD890', .60 * lamp), glow(c, 112, -300, 130, rgb('FFF0C0'), .6 * lamp)) if lamp > .02 else None
        if pot: rr(c, 196, -258, 50, 62, 10); fs(c, '4F7AB8', 8); line(c, [(246, -240), (266, -254)], 11, inkk()); [line(c, [(210 + 12 * i + 4 * math.sin(q + t * 2.2 + i), -270 - q * 8) for q in range(7)], 5, (1, 1, 1), .5) for i in range(2)]
        if roll > .02: roll10(c, 164, -196, 74, t, candle=roll, steam=0)
