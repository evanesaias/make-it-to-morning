"""Places and things of Long 9, everything that is not the town as a whole (lakeside.py) and not a person (rhymefolk.py): the hopscotch in chalk with the five drawings, his own roof in the flood, the roof of the town hall with its window, the ballroom under water,
the church and its bell, the porch in the corn that is a pier, the place where the valley ends, a bathtub with a town in it, a house cut open, a cattle tank, a front porch, a sign. Use after `import widescreen`."""
from lakeside import *
from rhymefolk import *
from picklefolk import grain
CHALK = rgb('F6F3EA'); CPINK, CYEL, CBLU, CGRN = rgb('FF9FB4'), rgb('FFE07A'), rgb('8FD0FF'), rgb('A9E89A')

# ---------------- chalk ----------------
def dusty(c, fn, a=1.0, seed=2, scale=1.5, soft_=.22):
    """Whatever fn draws comes out as chalk."""
    c.push_group(); fn(c); g = c.pop_group(); p = cairo.SurfacePattern(grain(seed)); p.set_extend(cairo.EXTEND_REPEAT); p.set_matrix(cairo.Matrix(xx=1 / scale, yy=1 / scale))
    c.push_group(); c.set_source(g); c.mask(p); h = c.pop_group(); c.set_source(h); c.paint_with_alpha(a); c.set_source(g); c.paint_with_alpha(soft_ * a)
def cl(c, P, w=.05, col=CHALK, show=1.0):
    """A chalk line; show: how much of it has been drawn."""
    if show <= .01: return
    if show < .999:
        d = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])]; L_ = sum(d) * show; out = [P[0]]
        for (a, b), q in zip(zip(P, P[1:]), d):
            if L_ >= q: out.append(b); L_ -= q
            else: out.append((lerp(a[0], b[0], L_ / max(q, 1e-6)), lerp(a[1], b[1], L_ / max(q, 1e-6)))); break
        P = out
    line(c, P, w, col)
def ring_(x, y, rx, ry=None, a0=0.0, a1=2 * math.pi, n=22): ry = ry or rx; return [(x + rx * math.cos(a0 + (a1 - a0) * i / n), y + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def ccow(c, t=0.0, show=1.0, w=.05):
    """A cow on top of a house, by a child. Every drawing is about 2 wide and 2 high round (0, 0)."""
    s = lambda a, b: clamp((show - a) / (b - a)); cl(c, [(-.72, .95), (-.72, .30), (.72, .30), (.72, .95), (-.72, .95)], w, CHALK, s(0, .25)); cl(c, [(-.95, .32), (0, -.22), (.95, .32)], w, CPINK, s(.2, .4)); cl(c, [(-.14, .95), (-.14, .60), (.14, .60), (.14, .95)], w, CYEL, s(.35, .5)); cl(c, [(.34, .48), (.56, .48), (.56, .68), (.34, .68), (.34, .48)], w * .8, CYEL, s(.4, .55)); b = .02 * math.sin(t * 6)
    with At(c, 0, -.40 + b, 1): cl(c, [(-.46, .18), (-.46, -.18), (.34, -.18), (.34, .18)], w, CHALK, s(.5, .7)); cl(c, [(-.46, .06), (.34, .06)], w, CHALK, s(.6, .72)); [cl(c, [(x, .06), (x, .22)], w, CHALK, s(.68, .78)) for x in (-.34, .22)]; cl(c, ring_(.52, -.30, .20, .17), w, CHALK, s(.72, .85)); cl(c, [(.38, -.44), (.32, -.60)], w, CHALK, s(.8, .88)); cl(c, [(.64, -.44), (.72, -.60)], w, CHALK, s(.8, .88)); cl(c, [(.44, -.24), (.60, -.24)], w, CPINK, s(.85, .95)); (([disc(c, .46, -.34, .028), fillc(c, CHALK), disc(c, .60, -.34, .028), fillc(c, CHALK)]) if show > .9 else None); (([oval(c, -.22, -.08, .10, .07), fillc(c, CHALK, .8), oval(c, .10, -.10, .08, .06), fillc(c, CHALK, .8)]) if show > .9 else None); q = .06 * math.sin(t * 5); cl(c, [(-.46, -.14), (-.66, .02 + q), (-.64, .16 + q)], w, CHALK, s(.85, .95))
def ctrout(c, t=0.0, show=1.0, w=.05):
    s = lambda a, b: clamp((show - a) / (b - a)); cl(c, [(-.95, .85), (-.95, -.20), (0, -.80), (.95, -.20), (.95, .85), (-.95, .85)], w, CHALK, s(0, .35)); [cl(c, [(x, .85), (x, -.02)], w * .8, CYEL, s(.25, .45)) for x in (-.72, .72)]; x = .05 * math.sin(t * 3); k = .05 * math.sin(t * 9)
    with At(c, x, .32, 1): cl(c, [(-.40, 0)] + bez([(-.40, 0), ((-.2, -.30), (.25, -.28), (.42, 0)), ((.25, .28), (-.2, .30), (-.40, 0))], 10), w, CBLU, s(.4, .75)); cl(c, [(-.40, 0), (-.60, -.18 + k), (-.60, .18 + k), (-.40, 0)], w, CBLU, s(.7, .85)); (([disc(c, .24, -.05, .035), fillc(c, CBLU)]) if show > .85 else None); cl(c, [(.05, -.12), (.10, 0), (.05, .12)], w * .8, CBLU, s(.85, .95))
    [cl(c, ring_(.62 + .04 * math.sin(t * 2 + i), .05 - .16 * i, .04), w * .6, CBLU, s(.9, 1)) for i in range(2)]
def cbell(c, t=0.0, show=1.0, w=.05, swing=None):
    s = lambda a, b: clamp((show - a) / (b - a)); r = .22 * math.sin(t * 5) if swing is None else swing; cl(c, [(-.70, .92), (-.70, -.35), (0, -.98), (.70, -.35), (.70, .92)], w, CHALK, s(0, .35)); cl(c, [(-.40, -.42), (.40, -.42)], w, CHALK, s(.3, .45))
    with At(c, 0, -.42, 1, r): cl(c, [(-.36, .74)] + bez([(-.36, .74), ((-.22, .50), (-.26, .16), (0, .14)), ((.26, .16), (.22, .50), (.36, .74))], 10) + [(-.36, .74)], w, CYEL, s(.45, .8)); cl(c, ring_(0, .82, .07), w, CYEL, s(.8, .9))
    [cl(c, ring_(0, .15, .86 + .16 * i, .86 + .16 * i, -.5, .5, 8), w * .8, CYEL, s(.88, 1)) or cl(c, ring_(0, .15, .86 + .16 * i, .86 + .16 * i, math.pi - .5, math.pi + .5, 8), w * .8, CYEL, s(.88, 1)) for i in range(2)]
def ctoad(c, t=0.0, show=1.0, w=.05):
    s = lambda a, b: clamp((show - a) / (b - a)); cl(c, ring_(0, -.38, .62, .40), w, CGRN, s(0, .3)); [cl(c, ring_(k * .34, -.78, .17), w, CGRN, s(.25, .4)) for k in (-1, 1)]; [((disc(c, k * .34, -.78, .055), fillc(c, CHALK)) if show > .4 else None) for k in (-1, 1)]; cl(c, ring_(0, -.44, .40, .24, .25, math.pi - .25, 10), w, CGRN, s(.4, .5))
    cl(c, [(-.40, .0), (-.50, .72), (-.10, .72), (0, .46), (.10, .72), (.50, .72), (.40, .0)], w, CBLU, s(.5, .75)); cl(c, [(-.24, .06), (-.24, .36), (.24, .36), (.24, .06), (-.24, .06)], w, CBLU, s(.7, .82)); [cl(c, [(k * .24, .06), (k * .34, -.06)], w, CBLU, s(.8, .86)) for k in (-1, 1)]; q = .12 * math.sin(t * 7); cl(c, [(.44, .14), (.74, -.02), (.86 + q, -.34)], w, CGRN, s(.84, .92)); cl(c, [(-.44, .14), (-.72, .34)], w, CGRN, s(.84, .92)); [cl(c, [(k * .30, .74), (k * .30, .86), (k * .52, .86)], w, CGRN, s(.9, 1)) for k in (-1, 1)]
def chome(c, t=0.0, show=1.0, w=.05):
    s = lambda a, b: clamp((show - a) / (b - a)); cl(c, [(-.62, .85), (-.62, .10), (.62, .10), (.62, .85), (-.62, .85)], w, CHALK, s(0, .35)); cl(c, [(-.84, .14), (0, -.46), (.84, .14)], w, CPINK, s(.3, .5)); cl(c, [(-.14, .85), (-.14, .45), (.14, .45), (.14, .85)], w, CYEL, s(.45, .6)); cl(c, ring_(.62, -.66, .19), w, CYEL, s(.55, .75)); [cl(c, [(.62 + .27 * math.cos(a), -.66 + .27 * math.sin(a)), (.62 + .38 * math.cos(a), -.66 + .38 * math.sin(a))], w, CYEL, s(.72, .95)) for a in [i * math.pi / 4 + t * .5 for i in range(8)]]
def cpier(c, t=0.0, show=1.0, w=.05):
    s = lambda a, b: clamp((show - a) / (b - a)); cl(c, [(-.95, -.05), (.80, -.05)], w * 1.3, CYEL, s(0, .35)); [cl(c, [(-.80 + .38 * i, -.05), (-.80 + .38 * i, .62)], w, CYEL, s(.25 + .1 * i, .4 + .1 * i)) for i in range(5)]; cl(c, [(-.95 + .1 * i, .46 + .06 * math.sin(i * 1.6 + t * 3)) for i in range(20)], w, CBLU, s(.7, 1))
def cmoon(c, t=0.0, show=1.0, w=.05):
    """Him: a moon with a cap, and somebody small by the hand."""
    s = lambda a, b: clamp((show - a) / (b - a)); b = .03 * abs(math.sin(t * 6)); cl(c, ring_(-.28, -.42 - b, .34), w * 1.1, CYEL, s(0, .3)); cl(c, [(-.62, -.52 - b)] + bez([(-.62, -.52 - b), ((-.60, -.92 - b), (.04, -.92 - b), (.06, -.52 - b))], 10) + [(.34, -.50 - b)], w, rgb('FF9A62'), s(.25, .45)); [((disc(c, -.28 + k * .13, -.40 - b, .035), fillc(c, CYEL)) if show > .45 else None) for k in (-1, 1)]; cl(c, ring_(-.28, -.36 - b, .14, .10, .3, math.pi - .3, 8), w * .8, CYEL, s(.45, .55)); cl(c, [(-.28, -.08 - b), (-.28, .42)], w, CBLU, s(.5, .65)); cl(c, [(-.28, .42), (-.48, .84)], w, CBLU, s(.62, .72)); cl(c, [(-.28, .42), (-.08, .84)], w, CBLU, s(.62, .72)); cl(c, [(-.28, .08), (.10, .26), (.42, .30)], w, CBLU, s(.7, .8)); cl(c, [(-.28, .08), (-.58, .30)], w, CBLU, s(.7, .8)); cl(c, ring_(.52, .10, .13), w, CPINK, s(.78, .88)); cl(c, [(.52, .23), (.52, .58)], w, CPINK, s(.84, .92)); cl(c, [(.42, .30), (.64, .42)], w, CPINK, s(.86, .94)); [cl(c, [(.52, .58), (.52 + k * .11, .84)], w, CPINK, s(.9, 1)) for k in (-1, 1)]
def cspoon(c, t=0.0, show=1.0, w=.05):
    s = lambda a, b: clamp((show - a) / (b - a)); q = [(-.35, .15), (.0, .15), (.35, .15), (-.175, .455), (.175, .455), (-.175, -.155), (.175, -.155)]; [cl(c, [(x + .20 * math.cos(math.pi / 6 + i * math.pi / 3), y + .20 * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(7)], w, rgb('FFB648'), s(.08 * j, .08 * j + .2)) for j, (x, y) in enumerate(q)]
    with At(c, .10, -.10, 1, .42 + .05 * math.sin(t * 6)): cl(c, [(0, .20), (0, -.42)], w * 1.4, CHALK, s(.6, .8)); cl(c, ring_(0, -.66, .17, .25), w, CHALK, s(.75, 1))
DRAW9 = [ccow, ctrout, cbell, ctoad, chome]
def chsign(c, s, x, y, size, col=CHALK, show=99, align='c'):
    """Words in chalk."""
    c.select_font_face('Schoolbell'); c.set_font_size(size); adv = [c.text_extents(q)[4] + size * .015 for q in s]; x0 = x - (sum(adv) / 2 if align == 'c' else 0); R = random.Random(len(s))
    for i, (q, a) in enumerate(zip(s, adv)):
        if i < show: c.save(); c.translate(x0, y + R.gauss(0, size * .015)); c.rotate(R.gauss(0, .03)); c.new_path(); c.move_to(0, 0); c.text_path(q); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(size * .035); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()
        x0 += a
    return sum(adv)
# ---------------- the hopscotch ----------------
CQ = [(0, 0, '1'), (1, 0, '2'), (2, -.52, '3'), (2, .52, '4'), (3, 0, '5'), (4, -.52, '6'), (4, .52, '7'), (5, 0, '8')]      # column, row, number: the same pattern as the brick buildings (SQ in lakeside.py)
def court9(c, x0, y0, q=170, lit=(), home=0.0, a=1.0, wash_=0.0, show=1.0, nums=True):
    """The hopscotch from above, left to right. x0: the left edge of square 1, y0: the middle line. lit: {column: 0..1} glows."""
    lit = dict(lit)
    def draw(c):
        w = q * .045
        for i, (cx, cy, n) in enumerate(CQ):
            k = clamp(show * 9 - i)
            if k <= .01: continue
            x, y = x0 + cx * q, y0 + cy * q - q / 2 if abs(cy) < .1 else y0 + cy * q - q / 2; b = lit.get(cx, 0)
            if b > .02: c.rectangle(x, y, q, q); fillc(c, CYEL, .55 * b)
            cl(c, [(x + w, y + w), (x + q - w, y + w), (x + q - w, y + q - w), (x + w, y + q - w), (x + w, y + w)], w, CHALK, k); chsign(c, n, x + q / 2, y + q * .70, q * .55, CHALK) if nums and k > .7 else None
        k = clamp(show * 9 - 8)
        if k > .01:
            x = x0 + 6 * q
            if home > .02: c.new_path(); c.arc(x, y0, q * .78, -math.pi / 2, math.pi / 2); c.close_path(); fillc(c, CYEL, .55 * home)
            cl(c, [(x + w, y0 - q * .78), (x + w, y0 + q * .78)], w, CHALK, k); cl(c, ring_(x, y0, q * .78, None, -math.pi / 2, math.pi / 2), w, CHALK, k); chsign(c, 'HOME', x + q * .38, y0 + q * .08, q * .23, CHALK) if k > .7 else None
    dusty(c, draw, a * (1 - .75 * wash_), 3, q / 110)
def asphalt9(c, tod='day9', key='a', wet=0.0, tar=False):
    """The street (or the roof, tar=True) from straight above."""
    base = Q('6E6A78' if not tar else '5E5664'); c.set_source_rgb(*mix(base, Q('2A3048'), .55 * wet)); c.paint()
    def draw(c):
        R = random.Random(7 if not tar else 9)
        for _ in range(2200): disc(c, R.uniform(0, W), R.uniform(0, H), R.uniform(.8, 2.6)); fillc(c, (1, 1, 1) if R.random() < .5 else (0, 0, 0), R.uniform(.03, .10))
        if not tar: [line(c, [(R.uniform(0, W), R.uniform(0, H))] + [(0, 0)] * 0 + [(R.uniform(0, W), R.uniform(0, H))], 2, (0, 0, 0), .05) for _ in range(4)]
        else: [line(c, [(0, y), (W, y + 6)], 5, (0, 0, 0), .16) for y in (190, 520, 850)]
    c.set_source_surface(once(('asph', tar), W, H, draw)); c.paint()
def shoes9(c, x, y, s, side, col, up=0.0, rot=0.0):
    """One boot from above, toes to the right."""
    k = 1 + .30 * up; oval(c, x + 6 * up, y + s * .16 + 26 * up, s * .46 * (1 - .2 * up), s * .20); fillc(c, (0, 0, 0), .26 * (1 - .5 * up))
    with At(c, x, y, s * k, rot): sv(c, 'M-.46 -.15 C-.46 -.22 -.10 -.22 .10 -.20 C.36 -.22 .48 -.12 .48 0 C.48 .12 .36 .22 .10 .20 C-.10 .22 -.46 .22 -.46 .15 Z'); fs(c, col, .055); oval(c, -.20, 0, .20, .13); fs(c, mix(rgb(col) if isinstance(col, str) else col, INK, .35), .04)
def raindots9(c, t, n=90, seed=4, a=.5, box=(0, 0, W, H)):
    """Drops that hit something flat, from above."""
    R = random.Random(seed)
    for i in range(n):
        p = R.uniform(.5, 1.0); u = ((t + R.uniform(0, 5)) % p) / p; j = int((t + i) / p); q = random.Random(i * 977 + j); x, y = q.uniform(box[0], box[2]), q.uniform(box[1], box[3])
        if u < .45: v = u / .45; oval(c, x, y, 4 + 20 * v, 3 + 13 * v); c.set_source_rgba(.85, .93, 1, a * (1 - v)); c.set_line_width(2.4); c.stroke()
        if u < .10: disc(c, x, y, 3.5); fillc(c, (.9, .96, 1), a)

# ---------------- his own roof, from the side ----------------
RY9 = 640                                    # where the ridge is in the picture
def roof9(c, t, tod, wy=880, flash=0.0, cx=960, wide=760, dark=0.0):
    """The top of his house in the water: the ridge runs across the picture. wy: the waterline."""
    ink = inkk(); y0 = RY9; x0, x1 = cx - wide, cx + wide; col = Q('B4524A'); e = 60; dn = 330
    poly(c, [(x0, y0), (x1, y0), (x1 + e, y0 + dn), (x0 - e, y0 + dn)]); g = cairo.LinearGradient(0, y0, 0, y0 + dn); g.add_color_stop_rgb(0, *mix(col, (1, 1, 1), .08 + .3 * flash)); g.add_color_stop_rgb(1, *mix(col, ink, .30)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.save(); poly(c, [(x0, y0), (x1, y0), (x1 + e, y0 + dn), (x0 - e, y0 + dn)]); c.clip()
    for r in range(1, 8):
        y = y0 + 14 + 40 * r; line(c, [(x0 - 80, y), (x1 + 80, y)], 4, mix(col, ink, .55), .8)
        for i in range(-1, 26): x = x0 + i * 64 + (32 if r % 2 else 0); line(c, [(x, y - 40), (x - 1, y)], 4, mix(col, ink, .55), .7)
    c.restore(); rr(c, x0 - 10, y0 - 16, 2 * wide + 20, 26, 10); fs(c, mix(rgb('B4524A'), INK, .22), 8)
def chimney9(c, x, y, h=190, w=130, t=0.0):
    rr(c, x - w / 2, y - h, w, h + 40, 6); fs(c, 'A65A4A', 10); [line(c, [(x - w / 2 + 6, y - h + 34 * i), (x + w / 2 - 6, y - h + 34 * i)], 4, inkk(), .35) for i in range(1, int(h / 34) + 1)]; [line(c, [(x - w / 2 + 6 + (44 if r % 2 else 22) + 44 * i, y - h + 34 * r), (x - w / 2 + 6 + (44 if r % 2 else 22) + 44 * i, y - h + 34 * (r + 1))], 4, inkk(), .35) for r in range(int(h / 34)) for i in range(2)]; rr(c, x - w / 2 - 14, y - h - 22, w + 28, 32, 6); fs(c, '8A4638', 9)
def sea9(c, t, tod, y0=880, amp=9.0, x0=-20, x1=W + 20, a=1.0, foam=True):
    """The flood in front: one flat body of water with a moving edge, over whatever stands in it."""
    P = OC[tod]; pts = [(x, y0 + amp * math.sin(x / 130 + t * 1.6) + amp * .5 * math.sin(x / 47 - t * 2.3)) for x in range(int(x0), int(x1) + 31, 30)]; c.new_path(); c.move_to(x0, H + 40); [c.line_to(*p) for p in pts]; c.line_to(x1 + 30, H + 40); c.close_path(); g = cairo.LinearGradient(0, y0 - 10, 0, H); q = P['sea']; g.add_color_stop_rgba(0, *mix(rgb(q[1]), rgb(P['crest']), .18), .93 * a); g.add_color_stop_rgba(.3, *rgb(q[1]), .97 * a); g.add_color_stop_rgba(1, *rgb(q[3]), a); c.set_source(g); c.fill(); line(c, pts, 5, rgb(P['crest']), .55 if foam else .3); R = random.Random(3)
    for i in range(26): x, y = R.uniform(-50, W + 50), lerp(y0 + 24, H + 10, R.random() ** .8); w = R.uniform(30, 170) * (.5 + .8 * (y - y0) / max(1, H - y0)); v = .5 + .5 * math.sin(t * R.uniform(.8, 1.8) + i); line(c, [(x - w / 2 + 14 * math.sin(t * .6 + i), y), (x + w / 2 + 14 * math.sin(t * .6 + i), y)], 3 + 3 * (y - y0) / max(1, H - y0), rgb(P['crest']), .06 + .20 * v)
def farview9(c, t, tod, eye=(-190, -230, 30), to=(40, 60, 20), fov=52, level=14.0, church=True, lit=0.0, dim=.0, hz=None, **k):
    """The town behind everything that happens on a roof."""
    cam = Cam3(eye, to, fov, dy=(hz - 540 if hz is not None else 0)); town9(c, cam, level, tod, t, church=church, lit=lit, hide=('home',), **k); wash(c, rgb(OC[tod]['tint']), dim); return cam
def storm9(c, t, a=.55, slant=.20, flash=0.0): rainy(c, t, a, slant, 120, (.80, .92, 1), 2300, 84, 3.0); wash(c, (.86, .93, 1), .55 * flash)
def lamp9(c, x, y, s, t, on=1.0):
    """His old lantern."""
    f = flick(t) * on; screen(c, x, y, s * 6.0, 'FF9A3C', .42 * f); screen(c, x, y, s * 2.6, 'FFD27A', .40 * f); lantern(c, x, y, s, on)
def cone9(c, x, y, ang, L_, spread=.16, a=.30, col='FFF1B8'):
    """The beam of a flashlight."""
    c.save(); c.set_operator(cairo.OPERATOR_SCREEN); x1, y1, x2, y2 = x + L_ * math.cos(ang - spread), y + L_ * math.sin(ang - spread), x + L_ * math.cos(ang + spread), y + L_ * math.sin(ang + spread); g = cairo.RadialGradient(x, y, 4, x, y, L_); g.add_color_stop_rgba(0, *rgb(col), a); g.add_color_stop_rgba(1, *rgb(col), 0); c.set_source(g); c.new_path(); c.move_to(x, y); c.line_to(x1, y1); c.line_to(x2, y2); c.close_path(); c.fill(); c.restore()

# ---------------- a cattle tank ----------------
def tank9(c, x, y, s, t=0.0, tilt=0.0, inside=None, back=False, label=False, wy=None):
    """A round steel tank for cattle to drink from, s wide. inside(c): who sits in it, in units of s from the middle of its rim (drawn behind the front wall)."""
    with At(c, x, y, s, tilt):
        oval(c, 0, -.02, .50, .085); fs(c, '4A5468', .014); (inside(c) if inside else None)
        sv(c, 'M-.50 -.02 C-.48 .08 .48 .08 .50 -.02 L.47 .28 C.44 .36 -.44 .36 -.47 .28 Z'); g = cairo.LinearGradient(-.5, 0, .5, 0); [g.add_color_stop_rgb(p, *Q(q)) for p, q in ((0, '8794A8'), (.25, 'D3DCE8'), (.5, 'A9B4C6'), (.75, 'C6D0DE'), (1, '76839A'))]; c.set_source(g); c.fill_preserve(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*inkk()); c.set_line_width(.016); c.stroke()
        for y_ in (.09, .17, .25): curve(c, f'M{-.485 + .03 * (y_ - .02):.3f} {y_ - .02:.3f} C-.3 {y_ + .06:.3f} .3 {y_ + .06:.3f} {.485 - .03 * (y_ - .02):.3f} {y_ - .02:.3f}', .012, '6A778E')
        curve(c, 'M-.50 -.02 C-.48 .08 .48 .08 .50 -.02', .020, 'EEF3FA')
        if label: q = .10 if label is True else label; h = .13 if label is True else .105; w = 1.31 * h; rr(c, -w, q, 2 * w, h, .02); fs(c, 'FFF6E0', .010); text(c, 'MOO', 0, q + .73 * h, .73 * h, INK)      # label: True, or how far under the rim the sign hangs
def paddle9(c, x, y, s, rot=0.0):
    """A shovel."""
    with At(c, x, y, s, rot): line(c, [(0, -.62), (0, .30)], .055, inkk()); line(c, [(0, -.62), (0, .30)], .030, Q('B98A5C')); rr(c, -.075, -.68, .15, .07, .03); fs(c, 'B98A5C', .018); sv(c, 'M-.11 .28 L.11 .28 L.10 .56 C.06 .64 -.06 .64 -.10 .56 Z'); fs(c, 'A9B4C6', .020)

# ---------------- the roof of the town hall ----------------
FLR9 = 800
def hallroof9(c, t, tod, wy=1000, win=0.0, far=None, x0=-40, x1=1960, sky=None, z=FLR9, curb=True):
    """A flat roof from the side: tar, a stone edge in front, water behind and below. win: the light in the window of the roof. far(c): what is behind."""
    if far: far(c)
    ink = inkk(); poly(c, [(x0, z - 26), (x1, z - 26), (x1 + 160, z + 190), (x0 - 160, z + 190)]); g = cairo.LinearGradient(0, z - 26, 0, z + 190); g.add_color_stop_rgb(0, *mix(Q('5E5664'), Q('2A2A44'), .15)); g.add_color_stop_rgb(1, *Q('6E6674')); c.set_source(g); c.fill(); line(c, [(x0, z - 26), (x1, z - 26)], 16, ink); line(c, [(x0, z - 28), (x1, z - 28)], 8, Q('DCCFB8')); R = random.Random(6); [oval(c, R.uniform(x0, x1), R.uniform(z, z + 170), R.uniform(20, 90), 4) or fillc(c, (0, 0, 0), .07) for _ in range(18)]
    if curb: rr(c, x0 - 200, z + 176, x1 - x0 + 400, 40, 8); fs(c, 'DCCFB8', 9); c.rectangle(x0 - 200, z + 216, x1 - x0 + 400, 200); fl8(c, 'B5614C'); [line(c, [(x0 - 200, z + 236 + 26 * i), (x1 + 200, z + 236 + 26 * i)], 3, ink, .3) for i in range(5)]
def skylight9(c, x, y, w, h, t, glow_=1.0, green=True):
    """The window in the roof, from the side: a low glass box that shines."""
    q = 'A8F0D0' if green else 'FFE8A8'; screen(c, x, y - 20, w * 1.1, q, .34 * glow_); poly(c, [(x - w / 2, y), (x - w * .40, y - h), (x + w * .40, y - h), (x + w / 2, y)]); fill_stroke(c, mix(Q('3A6A7A'), rgb(q), .62 * glow_), 9, inkk()); [line(c, [(x + w * k * .5, y), (x + w * k * .40, y - h)], 6, inkk()) for k in (-.5, 0, .5)]; rr(c, x - w / 2 - 12, y - 6, w + 24, 22, 6); fs(c, 'DCCFB8', 8)

# ---------------- the ballroom ----------------
def ballroom9(c, t, trout=None, level=1.0, lights=1.0, camx=0.0):
    """The big hall of the town hall, full of water, with the emergency lights still on."""
    def base(c):
        grad(c, 0, 0, 0, H, [(0, '2A8A86'), (.45, '12525E'), (1, '062430')]); c.paint()
        for i in range(-1, 9):      # panels and pillars
            x = 130 + 250 * i; rr(c, x - 84, 250, 168, 560, 84); fill_stroke(c, rgb('16606A'), 8, rgb('0A3844')); rr(c, x - 60, 276, 120, 510, 60); fillc(c, '0E4A56', .8)
            rr(c, x + 100, 170, 50, 760, 10); fill_stroke(c, rgb('1E7078'), 8, rgb('0A3844')); rr(c, x + 88, 160, 74, 34, 8); fill_stroke(c, rgb('2A8A8A'), 8, rgb('0A3844')); rr(c, x + 88, 900, 74, 34, 8); fill_stroke(c, rgb('1A626C'), 8, rgb('0A3844'))
        c.rectangle(-300, 930, W + 600, 200); fillc(c, '0C3C46'); [poly(c, [(960 + (i - 9) * 130, 930), (960 + (i - 8) * 130, 930), (960 + (i - 8) * 190, 1090), (960 + (i - 9) * 190, 1090)]) or fillc(c, '124E58' if i % 2 else '0A343E') for i in range(18)]; line(c, [(-300, 930), (W + 300, 930)], 8, rgb('06262E')); c.rectangle(-300, 120, W + 600, 46); fill_stroke(c, rgb('2E9490'), 8, rgb('0A3844')); c.rectangle(-300, -10, W + 600, 134); fillc(c, '1C7274')
    c.save(); c.translate(-camx, 0); c.set_source_surface(once('ball9', W + 600, H + 40, lambda c: (c.translate(300, 0), base(c)), False), -300, 0); c.paint()
    with light_('glow', .74):
        fr = [('M', 690, 430)]; rr(c, 600, 380, 190, 240, 10); fill_stroke(c, rgb('C9A24E'), 10, rgb('0A3844')); rr(c, 622, 402, 146, 196, 6); fillc(c, '2E6A78'); thead9(c, 695, 500, 52, 'calm', hat='mayor', t=0); rr(c, 636, 628, 118, 30, 6); fill_stroke(c, rgb('C9A24E'), 6, rgb('0A3844')); text(c, 'TODD', 695, 651, 24, INK)
        for x, on in ((170, 1), (1560, 1)):
            f = lights * (.85 + .15 * math.sin(t * 2.2 + x)) * (1 if math.sin(t * 7.3 + x) > -.96 else .35); screen(c, x, 330, 520, '7CFFC2', .40 * f); rr(c, x - 74, 290, 148, 62, 10); fill_stroke(c, mix(rgb('1E6A50'), rgb('B8FFD8'), f), 7, rgb('0A3844')); text(c, 'EXIT', x, 338, 48, rgb('0A5A40'))
        # the piano lies on the ceiling
        with At(c, 1240, 178 + 10 * math.sin(t * .8), 250, math.pi + .05 * math.sin(t * .7)): sv(c, 'M-.70 0 L-.70 -.34 C-.70 -.50 -.40 -.56 -.10 -.52 C.30 -.48 .40 -.30 .72 -.26 L.72 0 Z'); fs(c, '3A2A4A', .030); rr(c, -.72, -.02, 1.46, .10, .03); fs(c, 'F6F1E8', .024); [(c.rectangle(-.66 + .10 * i, -.02, .045, .055), fillc(c, '1A1830')) for i in range(14) if i % 7 not in (2, 6)]; [line(c, [(x_, .08), (x_, .50)], .060, inkk()) for x_ in (-.60, .62)]
        # the chandelier hangs up, because things that are light float
        cx = 960; sw = .05 * math.sin(t * .9)
        with At(c, cx, 150, 1, sw): line(c, [(0, 0), (0, 252)], 16, rgb('0A3844')); line(c, [(0, 0), (0, 252)], 7, rgb('E8C25A')); curve(c, 'M-190 210 C-120 270 120 270 190 210', 22, '0A3844', k=1); curve(c, 'M-190 210 C-120 270 120 270 190 210', 11, 'E8C25A', k=1); [((rr(c, k * 63 - 13, 168 + 8 * abs(k) * -1 + (46 if k == 0 else 34 if abs(k) == 1 else 18 if abs(k) == 2 else 0), 26, 44, 8), fill_stroke(c, rgb('EAFBF2'), 6, rgb('0A3844')))) for k in range(-3, 4)]; disc(c, 0, 268, 20); fill_stroke(c, rgb('E8C25A'), 7, rgb('0A3844'))
        R = random.Random(12)
        for i in range(8):      # chairs that dance
            x = R.uniform(60, 1860); y = R.uniform(430, 820); r = .5 * math.sin(t * R.uniform(.3, .7) + i * 1.3) + R.uniform(-.8, .8); x += 40 * math.sin(t * .4 + i * 2); y += 26 * math.sin(t * .55 + i)
            with At(c, x, y, 118 * R.uniform(.8, 1.15), r, 1 if i % 2 else -1): [line(c, P, .13, rgb('0A3844')) or line(c, P, .070, Q('E8A33C' if i % 3 else 'D9606A')) for P in ([(-.30, -1.0), (-.30, 0), (-.34, .62)], [(-.30, 0), (.36, 0), (.40, .62)], [(-.30, -.62), (-.30, -.62)])]; rr(c, -.42, -1.06, .16, .62, .05); fs(c, 'E8A33C' if i % 3 else 'D9606A', .055); rr(c, -.36, -.10, .80, .17, .05); fs(c, 'E8A33C' if i % 3 else 'D9606A', .055)
        if trout: trout(c)
    for i in range(26): x = R.uniform(0, W); v = (t * R.uniform(.06, .12) + R.random()) % 1; disc(c, x + 12 * math.sin(t * 2 + i), H - v * (H - 90), R.uniform(3, 9)); c.set_source_rgba(.8, 1, .95, .55); c.set_line_width(2.4); c.stroke()
    c.restore(); [(c.save(), c.set_operator(cairo.OPERATOR_SCREEN), poly(c, [(960 - 190 + 90 * k, 0), (960 - 110 + 90 * k, 0), (960 - 60 + 210 * (k - 1) + 30 * math.sin(t * .5 + k), H), (960 - 260 + 210 * (k - 1) + 30 * math.sin(t * .5 + k), H)]), c.set_source_rgba(.55, .9, .85, .05), c.fill(), c.restore()) for k in range(4)]

# ---------------- the church ----------------
def bellfry9(c, t, rot, tod='star9', wy=None, z=1.0):
    """The bell in its tower, from near, with nobody there."""
    ink = inkk(); wood = Q('F2EEE4'); rr(c, 470, -60, 980, 120, 10); fs(c, 'DAD6CC', 14); [(rr(c, x, -20, 120, 1200, 8), fs(c, 'F7F3EA', 14), [line(c, [(x + 40 * q, 40), (x + 40 * q, 1080)], 4, ink, .22) for q in (1, 2)]) for x in (440, 1360)]; rr(c, 400, 930, 1120, 90, 10); fs(c, 'DAD6CC', 14); rr(c, 500, 86, 920, 54, 12); fs(c, 'A9703C', 12)
    with At(c, 960, 130, 1, rot):
        rr(c, -70, -26, 140, 70, 14); fs(c, 'A9703C', 11); sv(c, 'M-60 40 C-150 90 -160 260 -190 420 C-205 480 -250 510 -262 548 L262 548 C250 510 205 480 190 420 C160 260 150 90 60 40 Z'); g = cairo.LinearGradient(-260, 0, 260, 0); [g.add_color_stop_rgb(p, *Q(q)) for p, q in ((0, '9A6A2A'), (.28, 'FFE08A'), (.5, 'D9A03C'), (.8, 'B47A2E'), (1, '7E5420'))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(14); c.stroke(); curve(c, 'M-196 432 C-80 462 80 462 196 432', 9, '7E5420'); curve(c, 'M-130 170 C-60 190 60 190 130 170', 8, '7E5420')
    with At(c, 960, 130, 1, rot * -.45): line(c, [(0, 520), (0, 600)], 18, ink); disc(c, 0, 612, 40); fs(c, '6E4A2A', 11)
def church9(c, x, y, s, t=0.0, tilt=0.0, bell=0.0, wy=None, lit=0.0, bow_=0.0):
    """The white church from the front left. (x, y): where the ground is under it, s: how high the tower is with its tip. bow_: it takes a bow."""
    with At(c, x, y, s, tilt):
        c.transform(cairo.Matrix(1, 0, -.35 * bow_, 1, 0, 0)); ink = inkk(); lw = .011
        poly(c, [(.02, 0), (.02, -.245), (.30, -.420), (.62, -.245), (.62, 0)]); fs(c, 'E4E0D6', lw); poly(c, [(-.02, -.225), (.27, -.430), (.66, -.225), (.70, -.250), (.30, -.460), (-.02, -.250)]); fs(c, '55606E', lw); [(sv(c, f'M{x_} -.04 L{x_} -.13 C{x_} -.18 {x_ + .07} -.18 {x_ + .07} -.13 L{x_ + .07} -.04 Z'), fill_stroke(c, mix(Q('2A3566'), SUN_L, lit), lw, ink)) for x_ in (.24, .40)]
        [line(c, [(.03, -.05 * i), (.61, -.05 * i)], .003, ink, .25) for i in range(1, 5)]
        c.rectangle(-.13, -.62, .22, .62); fs(c, 'F7F3EA', lw); [line(c, [(-.125, -.05 * i), (.085, -.05 * i)], .003, ink, .25) for i in range(1, 8)]; sv(c, 'M-.075 0 L-.075 -.10 C-.075 -.16 .035 -.16 .035 -.10 L.035 0 Z'); fs(c, '8A4638', lw); rr(c, -.145, -.415, .25, .022, .006); fs(c, 'DAD6CC', lw)
        c.save(); sv(c, 'M-.095 -.42 L-.095 -.54 C-.095 -.62 .055 -.62 .055 -.54 L.055 -.42 Z'); fill_stroke(c, Q('16204A'), lw, ink); sv(c, 'M-.095 -.42 L-.095 -.54 C-.095 -.62 .055 -.62 .055 -.54 L.055 -.42 Z'); c.clip()
        with At(c, -.02, -.575, 1, bell): sv(c, 'M-.010 0 C-.035 .02 -.035 .06 -.052 .10 L.052 .10 C.035 .06 .035 .02 .010 0 Z'); fs(c, 'E8B84A', lw * .8); disc(c, 0, .108, .010); fs(c, '6E4A2A', lw * .6)
        c.restore(); poly(c, [(-.155, -.61), (.115, -.61), (-.02, -1.0)]); fs(c, '4C6A86', lw); line(c, [(-.02, -1.0), (-.02, -1.075)], .014, ink); line(c, [(-.02, -1.0), (-.02, -1.075)], .006, Q('F2C14E')); line(c, [(-.045, -1.05), (.005, -1.05)], .014, ink); line(c, [(-.045, -1.05), (.005, -1.05)], .006, Q('F2C14E'))

# ---------------- where the valley ends ----------------
def gap9(c, t, tod, slide=0.0, lake=0.0, over=0.0, toad=None, extra=None, drain=0.0):
    """The narrow place where the river leaves the valley, seen from inside. slide: the hill comes down; lake: how full the valley is (0..1); over: water runs over the edge."""
    P = OC[tod]; sky3(c, tod, 560, t, ((200, 330, 520, 90, 2, 5), (1300, 280, 640, 100, 5, 4)) if P['st'] < .5 else ()); col = [rgb(q) for q in P['hill']]; ink = inkk()
    poly(c, [(-20, 470), (300, 380), (620, 470), (900, 560), (1200, 500), (1520, 390), (1940, 470), (1940, 800), (-20, 800)]); fillc(c, mix(col[0], rgb(P['sky'][3]), .35))
    if lake < .5: c.new_path(); c.move_to(880, 640); c.curve_to(930, 700, 830, 760, 780, 850); c.curve_to(730, 940, 640, 1010, 560, 1100); c.line_to(1420, 1100); c.curve_to(1330, 980, 1240, 900, 1160, 830); c.curve_to(1090, 760, 1050, 700, 1020, 640); c.close_path(); fillc(c, rgb(P['sea'][1]))
    c.new_path(); c.move_to(-40, 1100); c.line_to(-40, 330); c.curve_to(160, 250, 380, 260, 560, 400); c.curve_to(700, 500, 800, 600, 900, 660); c.curve_to(860, 800, 760, 950, 620, 1100); c.close_path(); fill_stroke(c, mix(col[1], (1, 1, 1), .03), 10, ink)
    sl = ease(slide)
    if sl < .999: c.new_path(); c.move_to(1980, 1100); c.line_to(1980, 250); c.curve_to(1780, 190, 1560, 210, 1400, 360); c.curve_to(1250, 480, 1130, 590, 1010, 660); c.curve_to(1080, 800, 1220, 960, 1380, 1100); c.close_path(); fill_stroke(c, mix(col[1], (1, 1, 1), .06), 10, ink)
    else: c.new_path(); c.move_to(1980, 1100); c.line_to(1980, 250); c.curve_to(1840, 210, 1740, 220, 1640, 330); c.curve_to(1560, 460, 1500, 600, 1400, 700); c.line_to(1400, 1100); c.close_path(); fill_stroke(c, mix(col[1], (1, 1, 1), .06), 10, ink)
    if slide > .01:      # half a hill
        c.new_path(); c.move_to(1660, 300); c.curve_to(1560, 460, 1500, 600, 1390, 710); c.line_to(1480, 760); c.line_to(1700, 420); c.close_path(); fillc(c, mix(rgb('8A5A3C'), rgb(P['tint']), .45)); dx, dy = -470 * sl, 330 * sl
        with At(c, dx, dy, 1, -.10 * sl): c.new_path(); c.move_to(1690, 270); c.curve_to(1560, 260, 1420, 330, 1300, 440); c.curve_to(1230, 520, 1180, 560, 1170, 610); c.curve_to(1260, 700, 1420, 730, 1560, 640); c.curve_to(1660, 560, 1720, 420, 1690, 270); c.close_path(); fill_stroke(c, mix(rgb('7A5038'), rgb(P['tint']), .40), 10, ink); c.new_path(); c.move_to(1690, 270); c.curve_to(1560, 260, 1420, 330, 1300, 440); c.curve_to(1400, 420, 1560, 380, 1690, 270); c.close_path(); fillc(c, mix(col[1], (1, 1, 1), .10)); [flat_tree9(c, 1330 + 74 * i, 425 - 34 * i + (6 * (i % 2)), 92, .5 * sl * (-1 if i % 2 else 1) + .25 * sl * i, col[2]) for i in range(5)]
        R = random.Random(3); [(disc(c, 1150 + dx * .2 + R.uniform(-260, 260), 720 + 90 * R.random() - 150 * math.sin(min(1, sl * 1.6) * math.pi) * R.random(), R.uniform(10, 34)), fillc(c, mix(rgb('8A6A50'), rgb(P['tint']), .5), .5 * math.sin(math.pi * min(1, sl)))) for _ in range(40)] if sl < .999 else None
    if drain > .01: pass
    if lake > .02:
        y = lerp(1000, 640, lake); c.save(); c.rectangle(-20, y, W + 40, H); c.clip(); c.new_path(); c.move_to(-40, y); c.line_to(1980, y); c.line_to(1980, 1100); c.line_to(-40, 1100); c.close_path(); g = cairo.LinearGradient(0, y, 0, H); q = P['sea']; [g.add_color_stop_rgb(p, *rgb(v)) for p, v in ((0, q[0]), (.3, q[1]), (1, q[3]))]; c.set_source(g); c.fill(); R = random.Random(9)
        for i in range(60): v = R.random() ** 1.3; yy = y + 6 + (H - y) * v; sp = (.35 + v) * 260; xx = (R.uniform(0, W + 400) + 0 * t) - 200; tow = clamp((yy - y) / 200); xc = 950; d = ((t * sp * .5 + R.uniform(0, 500)) % 500) / 500; xx = lerp(xx, xc, d * .75 * over); yy = lerp(yy, y + 6, d * .8 * over); line(c, [(xx - 30 - 90 * v, yy), (xx + 30 + 90 * v, yy)], 2.5 + 4 * v, rgb(P['crest']), .28 * (1 - d * .5) * (.5 + .5 * math.sin(t * 2 + i)))
        c.restore()
        if over > .01:      # the edge
            w = 330 * over; c.new_path(); c.move_to(950 - w, y - 3); c.curve_to(950 - w * .5, y - 12, 950 + w * .5, y - 12, 950 + w, y - 3); c.line_to(950 + w * .9, y + 10); c.line_to(950 - w * .9, y + 10); c.close_path(); fillc(c, mix(rgb(P['crest']), (1, 1, 1), .5), .9); [(disc(c, 950 + (R.random() - .5) * 2.1 * w, y - 14 - 150 * ((t * R.uniform(.5, .9) + R.random()) % 1) * R.random(), R.uniform(20, 70)), fillc(c, mix(rgb(P['crest']), (1, 1, 1), .4), .045)) for _ in range(60)]; soft(c, 950, y - 60, 420 * over, 110, mix(rgb(P['crest']), (1, 1, 1), .4), .35 * over)
            [line(c, [(950 - w * .8 + 1.6 * w * i / 15 + 5 * math.sin(t * 3 + i), y - 6), (950 - w * .72 + 1.44 * w * i / 15, y + 5)], 4, (1, 1, 1), .8) for i in range(16)]
    if extra: extra(c)
def flat_tree9(c, x, y, s, rot, col):
    with At(c, x, y, s, rot): line(c, [(0, .1), (0, -.3)], .10, inkk()); [(poly(c, [(-.34 + .08 * i, -.18 - .26 * i), (0, -.72 - .24 * i), (.34 - .08 * i, -.18 - .26 * i)]), fill_stroke(c, col, .05, inkk())) for i in range(3)]

# ---------------- the bathtub ----------------
def tub9(c, t, level=0.0, plug=0.0, tap=1.0, over=0.0, town=1.0, x=960, y=760, s=1160, bg=('5B3F86', '2A1F52'), duck=False):
    """A bathtub with a small town in it. level 0..1 (1: at the little hole). plug: it has dropped in. over: water runs into the hole."""
    grad(c, 0, 0, 0, H, [(0, bg[0]), (1, bg[1])]); c.paint(); [(c.rectangle(i * 160 - 20, 0, 6, H), fillc(c, (1, 1, 1), .045)) for i in range(13)]; [(c.rectangle(0, j * 160 + 40, W, 6), fillc(c, (1, 1, 1), .045)) for j in range(7)]; oval(c, x, y + s * .245, s * .56, 34); fillc(c, (0, 0, 0), .28)
    with At(c, x, y, s):
        lw = .010; [(sv(c, f'M{k * .36} .16 C{k * .42} .20 {k * .40} .24 {k * .34} .24 L{k * .30} .20 Z'), fill_stroke(c, SUN, lw, INK)) for k in (-1, 1)]
        T_ = 'M-.52 -.22 C-.50 .02 -.46 .18 -.32 .19 L.32 .19 C.46 .18 .50 .02 .52 -.22 Z'; sv(c, T_); fillc(c, 'DDE6F2'); c.save(); sv(c, T_); c.clip(); c.rectangle(-.6, -.25, 1.2, .5); fillc(c, 'EAF1FA'); yl = lerp(.17, -.135, level)
        if town > .01:
            sv(c, 'M-.5 .20 C-.30 .12 .30 .12 .5 .20 L.5 .3 L-.5 .3 Z'); fillc(c, '8FC46A'); R = random.Random(8)
            for i in range(13): hx = -.36 + .056 * i + R.uniform(-.008, .008); h = R.uniform(.030, .052); poly(c, [(hx - .019, .155), (hx - .019, .155 - h), (hx, .155 - h - .022), (hx + .019, .155 - h), (hx + .019, .155)]); fill_stroke(c, rgb(WALLS[i % 10]), .006, INK); poly(c, [(hx - .025, .155 - h + .002), (hx, .155 - h - .028), (hx + .025, .155 - h + .002)]); fill_stroke(c, rgb(ROOFS[i % 8]), .006, INK)
            with At(c, -.02, .155, .19): church9(c, 0, 0, 1)
        if tap > .02 and level < .999: rr(c, .395, -.36, .022 * tap, max(.01, yl + .36), .01); fillc(c, '7CC4F0', .95)
        elif tap > .02: rr(c, .395, -.36, .022 * tap, max(.01, yl + .36), .01); fillc(c, '7CC4F0', .95)
        if level > .01: P = [(-.56 + .02 * i, yl + .004 * math.sin(i * .9 + t * 3)) for i in range(58)]; c.new_path(); c.move_to(-.6, .4); [c.line_to(*p) for p in P]; c.line_to(.6, .4); c.close_path(); fillc(c, '4AA3E0', .62); line(c, P, .008, rgb('D8F0FF'), .9)
        if plug < .999: disc(c, -.30, .185, .020); fillc(c, INK); q = (1 - level * 6) if level < .16 else 0; (line(c, [(-.30, .185), (-.30, .26)], .014, rgb('7CC4F0'), .9) if plug < .01 else None)
        c.restore(); disc(c, -.462, -.140, .019); fill_stroke(c, INK, .008, rgb('9AA6BC')); [disc(c, -.462 + dx, -.140 + dy, .004) or fillc(c, 'DDE6F2') for dx, dy in ((-.007, -.006), (.007, -.006), (0, .007))]
        if over > .02: line(c, [(-.445, -.137), (-.462, -.139)], .016 * over, rgb('7CC4F0')); line(c, [(-.478, -.13), (-.500, -.05), (-.505, .20)], .012 * over, rgb('7CC4F0'), .9)
        sv(c, T_); c.set_source_rgb(*INK); c.set_line_width(lw * 1.4); c.stroke(); rr(c, -.56, -.255, 1.12, .045, .022); fill_stroke(c, rgb('FFFFFF'), lw * 1.2, INK); sv(c, 'M.44 -.24 L.44 -.40 C.44 -.44 .40 -.44 .385 -.42 L.385 -.36 L.425 -.36 L.425 -.24 Z'); fill_stroke(c, rgb('C9D4E4'), lw, INK); [disc(c, .47, -.36 + .05 * i, .016) or fill_stroke(c, rgb(('E8524A', '4A9AE8')[i]), lw * .8, INK) for i in (0, 1)]
    if plug > .01: k = out_cubic(plug); px, py = x - .30 * s, lerp(y - 520, y + .172 * s, k); line(c, [(px, py - 20), (px - 60 * (1 - k) + 30, py - 170), (px + 80, py - 260 - 200 * (1 - k))], 5, rgb('C9D4E4'), 1); rr(c, px - 34, py - 16, 68, 30, 8); fill_stroke(c, rgb('E8524A'), 9, INK); disc(c, px, py - 20, 9); fill_stroke(c, rgb('C9D4E4'), 5, INK)
# ---------------- his house, cut open ----------------
def cuthouse9(c, t, tod, water=0.0, attic=0.0, trap=0.0, who=(), lamp=1.0, wind=True):
    """The front wall is gone: kitchen, stairs, bedroom under the slope, attic above. water: height in pixels above the kitchen floor (0..700). who: [(fn(c), order)]. trap: the attic shows what would happen."""
    ink = inkk(); x0, x1 = 470, 1450; yk, yb, ya, yr = 960, 640, 330, 70
    poly(c, [(x0, yk), (x0, ya + 20), (960, yr), (x1, ya + 20), (x1, yk)]); fs(c, 'E8D6B4', 14); c.save(); poly(c, [(x0, yk), (x0, ya + 20), (960, yr), (x1, ya + 20), (x1, yk)]); c.clip()
    c.rectangle(x0, yb, x1 - x0, yk - yb); fl8(c, 'CFE0DA'); c.rectangle(x0, ya, x1 - x0, yb - ya); fl8(c, 'E9C9A8'); c.rectangle(x0, 0, x1 - x0, ya); fl8(c, '6E5648'); [line(c, [(960, yr), (960 + k * 700, yr + 310 * (abs(k)) * 1.12)], 5, ink, .3) for k in (-1, 1)]
    if lamp > .02: screen(c, 760, 700, 420, 'FFC46A', .40 * lamp); screen(c, 1180, 400, 420, 'FFC46A', .40 * lamp)
    rr(c, 520, 700, 150, 260, 10); fs(c, 'F6F1E8', 9); line(c, [(520, 790), (670, 790)], 7, ink); [line(c, [(650, y_), (650, y_ + 40)], 8, ink) for y_ in (735, 815)]; rr(c, 690, 830, 190, 130, 6); fs(c, '8FB2C4', 9); rr(c, 680, 812, 210, 26, 6); fs(c, 'F6F1E8', 8); rr(c, 700, 660, 170, 90, 6); fs(c, 'B9835A', 8); line(c, [(785, 660), (785, 750)], 6, ink)
    for i in range(9): sx, sy = 960 + 40 * i, yk - 36 * i; c.rectangle(sx, sy - 36, 400, 36); fs(c, 'B9835A', 7)      # stairs up to the right
    c.rectangle(x0, yb - 14, 520, 26); fs(c, '8A5A3C', 8); c.rectangle(x0, ya - 12, x1 - x0, 24); fs(c, '8A5A3C', 8); rr(c, 520, 540, 300, 56, 10); fs(c, '6E9ACB', 9); rr(c, 505, 500, 26, 132, 6); fs(c, 'B9835A', 8); rr(c, 530, 516, 90, 40, 14); fs(c, 'FFFDF6', 8)
    c.restore()
    for f in who: f(c)
    if water > 2:
        c.save(); poly(c, [(x0 + 4, yk), (x0 + 4, ya + 24), (960, yr + 6), (x1 - 4, ya + 24), (x1 - 4, yk)]); c.clip(); y = yk - water; pts = [(x, y + 6 * math.sin(x / 60 + t * 3)) for x in range(x0 - 10, x1 + 30, 20)]; c.new_path(); c.move_to(x0 - 10, H); [c.line_to(*p) for p in pts]; c.line_to(x1 + 30, H); c.close_path(); fillc(c, Q('2E6A8A', .8), .80); line(c, pts, 6, rgb('BFE6F0'), .8); c.restore()
    poly(c, [(x0, yk), (x0, ya + 20), (960, yr), (x1, ya + 20), (x1, yk)]); c.set_source_rgb(*ink); c.set_line_width(16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    P = [(x0 - 70, ya + 62), (960, yr - 22), (x1 + 70, ya + 62)]; line(c, P, 52, ink); line(c, P, 32, Q('B4524A'))
# ---------------- the porch in the corn, from the side ----------------
def cornfield9(c, y0, t, tod, seed=1, h=150, a=1.0, x0=-40, x1=W + 40, step=46):
    """A row of corn."""
    P = OC[tod]; R = random.Random(seed); G_, Y_ = mix(rgb('6FA048'), rgb(P['corn2']), .45), rgb(P['corn'])
    for x in range(x0, x1, step):
        xx = x + R.uniform(-12, 12); hh = h * R.uniform(.85, 1.15); b = 7 * math.sin(t * 1.5 + x * .012 + seed); line(c, [(xx, y0 + 40), (xx + b * .4, y0 - hh * .5), (xx + b, y0 - hh)], 8, mix(G_, INK, .30)); [(c.new_path(), c.move_to(xx + b * .4 * q, y0 - hh * q), c.curve_to(xx + k * 26 + b, y0 - hh * q - 30, xx + k * 50 + b, y0 - hh * q - 16, xx + k * 60 + b, y0 - hh * q + 14), c.curve_to(xx + k * 40 + b, y0 - hh * q - 2, xx + k * 20 + b, y0 - hh * q - 2, xx + b * .4 * q, y0 - hh * q + 8), c.close_path(), fill_stroke(c, G_, 3.5, mix(G_, INK, .5))) for q, k in ((.30, 1), (.45, -1), (.62, 1), (.76, -1))]; oval(c, xx + b + 9, y0 - hh * .58, 9, 24, .2); fill_stroke(c, Y_, 3.5, mix(G_, INK, .5)); [line(c, [(xx + b, y0 - hh), (xx + b + q * 12, y0 - hh - 26)], 4, mix(Y_, INK, .1)) for q in (-1, 0, 1)]
def pierside9(c, y, t, tod, x0=-60, x1=1500, foot=1000, bench=True, wy=None, gap=150, step=150):
    """The long porch from the side: deck at y, legs down to foot."""
    ink = inkk(); wood = Q('B98A5C'); dark = Q('7E5840')
    for i in range(int((x1 - x0) / step) + 1):
        x = x1 - 26 - i * step
        if x < x0: break
        line(c, [(x, y + 20), (x, foot)], 34, ink); line(c, [(x, y + 20), (x, foot)], 20, dark)
        if i: line(c, [(x + 8, y + 50), (x + step - 8, min(foot, y + 230))], 16, ink); line(c, [(x + 8, y + 50), (x + step - 8, min(foot, y + 230))], 8, dark); line(c, [(x + step - 8, y + 50), (x + 8, min(foot, y + 230))], 16, ink); line(c, [(x + step - 8, y + 50), (x + 8, min(foot, y + 230))], 8, dark)
    rr(c, x0 - 20, y, x1 - x0 + 20, 34, 6); fs(c, 'B98A5C', 9); [line(c, [(x, y + 4), (x, y + 30)], 4, ink, .45) for x in range(int(x0), int(x1), 44)]
    if bench: rr(c, x1 - 300, y - 66, 170, 18, 6); fs(c, 'A9703C', 7); [line(c, [(q, y - 50), (q, y)], 14, ink) or line(c, [(q, y - 50), (q, y)], 6, dark) for q in (x1 - 280, x1 - 150)]
# ---------------- small things ----------------
def drop9(c, x, y, s, a=1.0): sv(c, f'M{x} {y - s} C{x + s * .5} {y - s * .2} {x + s * .6} {y + s * .2} {x} {y + s * .5} C{x - s * .6} {y + s * .2} {x - s * .5} {y - s * .2} {x} {y - s} Z'); fill_stroke(c, rgb('8FD0FF'), s * .12, INK)
def bubble9(c, x, y, w, h, s, size=60, col=PAPER, ink=INK, k=1.0, tail=(-60, 90), rot=0.0):
    """What somebody shouts."""
    if k < .02: return
    with At(c, x, y, k, rot): rr(c, -w / 2, -h / 2, w, h, h * .42); c.set_source_rgb(*ink); c.set_line_width(20); c.stroke(); poly(c, [(tail[0] * .3 - 22, h * .36), (tail[0], h / 2 + tail[1]), (tail[0] * .3 + 26, h * .36)]); fill_stroke(c, col, 10, ink); rr(c, -w / 2, -h / 2, w, h, h * .42); fillc(c, col); text(c, s, 0, size * .36, size, ink)
def moo9(c, x, y, k, rot=-.08, size=120): 
    if k > .02:
        with At(c, x, y, k, rot): text(c, 'MOO', 0, 0, size, PAPER, stroke=18, track=6)
def housechip9(c, x, y, s, col=PAPER): poly(c, [(x - .42 * s, y + .40 * s), (x - .42 * s, y - .02 * s), (x, y - .40 * s), (x + .42 * s, y - .02 * s), (x + .42 * s, y + .40 * s)]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.set_line_width(s * .12); c.stroke_preserve(); c.fill()
if __name__ == '__main__':
    import sys
    def draw(c, i):
        i = int(i); t = 2.3 + i
        if i == 0:
            with light_('day9'): asphalt9(c); court9(c, 300, 640, 190, {2: 1}, 0); [dusty(c, lambda c, f=f, j=j: (c.translate(330 + 310 * j, 230), c.scale(130, 130), f(c, t)), 1, 4) for j, f in enumerate(DRAW9)]; shoes9(c, 560, 640, 90, 1, '4E9A5A', .4)
        if i == 1:
            with light_('rain9'): farview9(c, t, 'rain9', level=14); roof9(c, t, 'rain9'); chimney9(c, 1480, RY9); cow9(c, 900, RY9 + 6, 420, t); birdie = rocker9(c, 1230, RY9 + 4, 330, t, .04); hero(c, 420, RY9 + 6, 330, mood='shock', look=(.8, 0)); sea9(c, t, 'rain9', 890)
            storm9(c, t)
        if i == 2: ballroom9(c, t, lambda c: trout9(c, 980, 560, 420, t))
        if i == 3:
            with light_('star9'): sky3(c, 'star9', 700, t); bellfry9(c, t, .3)
        if i == 4:
            with light_('black9'): gap9(c, t, 'black9', 1, 1, 1, extra=lambda c: toad9(c, 1000, 760, 260, -.3, t, base=False))
        if i == 5: tub9(c, t, .55, 1.0)
        if i == 6:
            with light_('rain9', .75): sky3(c, 'rain9', 800, t); cuthouse9(c, t, 'rain9', 180, who=[lambda c: hero(c, 1180, 740, 250, mood='scared')])
        if i == 7:
            with light_('gold9'): sky3(c, 'gold9', 860, t); sun3(c, 1500, 720, 90); cornfield9(c, 960, t, 'gold9', 2, 130); pierside9(c, 520, t, 'gold9'); cornfield9(c, 1060, t, 'gold9', 3, 190)
        if i == 8:
            with light_('wet9'): farview9(c, t, 'wet9', level=21); sea9(c, t, 'wet9', 700); tank9(c, 900, 700, 700, t, .02, lambda c: (todd9(c, -.24, .20, .62, t, hands=((-.2, .1), (.25, .05))), cow9(c, .12, .24, .46, t, vests=4))); paddle9(c, 640, 640, 420, .3)
        if i == 9:
            with light_('star9'): sky3(c, 'star9', 640, t); church9(c, 900, 900, 780, t, .06, .3); hallroof9(c, t, 'star9'); skylight9(c, 1500, 860, 420, 70, t)
        if i == 10:
            with light_('day9'): gap9(c, t, 'rain9', .5)
        if i == 11:
            with light_('day9'): asphalt9(c); [dusty(c, lambda c, f=f, j=j: (c.translate(400 + 560 * j, 540), c.scale(240, 240), f(c, t)), 1, 4) for j, f in enumerate((cpier, cmoon, cspoon))]
    import time; t0 = time.time(); stills(draw, range(12), sys.argv[1], 3, .33); print(round((time.time() - t0) / 12, 2), 's each')
