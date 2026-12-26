"""Lower Pickle, population 240 (Long 4): the street with three houses that everything turns on, Maple Street that scrolls for a chase and a parade, library, flagpole, pond, slide, park, bandstand, river with the old bridge, football field.
Everything takes the light of OC (see picklefolk.py) through `with light_('two')`."""
from picklefolk import *
LEAF = ('E8632E', 'F2A83C', 'C9403A', 'F6C445', 'D9772E')
def shadow4(c, x, y, w, a=.34): oval(c, x, y, w, w * .13); fillc(c, (.02, .02, .08), a * (.55 + .45 * AMB[0]))

# ---------------- small things in front of houses ----------------
def win4(c, x, y, w, h, lit=0.0, cur='F4EFE6', bars=True, sill=True, warm='FFD27A', shut=None):
    """A window; x, y: its middle. lit 1: somebody is home."""
    ink = inkk(); lw = max(3, w * .055)
    if lit > .05: glow(c, x, y, w * 1.7, rgb(warm), .42 * lit)
    if shut: [(c.rectangle(x + k * w * .72 - w * .17, y - h * .53, w * .34, h * 1.06), fill_stroke(c, Q(shut), lw, ink), [line(c, [(x + k * w * .72 - w * .09, y - h * .38 + j * h * .15), (x + k * w * .72 + w * .09, y - h * .38 + j * h * .15)], lw * .5, ink, .5) for j in range(6)]) for k in (-1, 1)]
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*mix(mix(Q('2A3A6A'), Q('8FB8E8'), .35 * AMB[0]), rgb(warm), lit)); c.fill()
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    if lit < .5: poly(c, [(x - w * .5, y + h * .1), (x + w * .1, y - h * .5), (x + w * .34, y - h * .5), (x - w * .5, y + h * .42)]); fillc(c, (1, 1, 1), .10 + .10 * AMB[0])
    for k in (-1, 1): c.new_path(); c.move_to(x + k * w * .5, y - h * .5); c.line_to(x + k * w * .14, y - h * .5); c.curve_to(x + k * w * .20, y - h * .1, x + k * w * .34, y + h * .2, x + k * w * .5, y + h * .28); c.close_path(); fillc(c, mix(Q(cur), rgb('FFE9B8'), .5 * lit), .95)
    c.restore()
    if bars: line(c, [(x, y - h / 2), (x, y + h / 2)], lw * .8, Q('F6F2E8')); line(c, [(x - w / 2, y), (x + w / 2, y)], lw * .8, Q('F6F2E8'))
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*ink); c.set_line_width(lw * 1.9); c.stroke_preserve(); c.set_source_rgb(*Q('F6F2E8')); c.set_line_width(lw * .8); c.stroke()
    if sill: rr(c, x - w * .60, y + h * .5, w * 1.2, h * .10, 3); fill_stroke(c, Q('F6F2E8'), lw * .8, ink)
def door4(c, x, y, w, h, col='E2572E', lit=0.0, open_=0.0, knob=1, num=None):
    """x, y: bottom middle."""
    ink = inkk(); lw = w * .07; c.rectangle(x - w / 2, y - h, w, h); fill_stroke(c, mix(Q('1A1C3A'), rgb('FFD27A'), lit), lw * 1.6, ink)
    q = 1 - .82 * open_; poly(c, [(x - w / 2, y - h), (x - w / 2 + w * q, y - h + h * .06 * open_), (x - w / 2 + w * q, y - h * .04 * open_), (x - w / 2, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(col), lw, ink)
    if q > .5: [(rr(c, x - w * .32, y - h * a, w * .64 * q, h * .30, 4), c.set_source_rgba(*ink, .30), c.set_line_width(lw * .7), c.stroke()) for a in (.46,)]; rr(c, x - w * .26, y - h * .88, w * .52 * q, h * .26, 5); fill_stroke(c, mix(Q('8FB8E8'), rgb('FFD27A'), lit), lw * .7, ink)
    c.new_path(); c.arc(x - w / 2 + w * q * .86, y - h * .46, w * .055, 0, 2 * math.pi); fill_stroke(c, Q('F6C445'), lw * .5, ink)
    if num: rr(c, x + w * .66, y - h * .80, w * .42, w * .42, 4); fill_stroke(c, Q('F6F2E8'), lw * .6, ink); text(c, num, x + w * .87, y - h * .80 + w * .34, w * .36, ink)
def siding(c, x0, y0, x1, y1, step=16, a=.20): [line(c, [(x0, y0 + i * step), (x1, y0 + i * step)], 2.2, inkk(), a) for i in range(1, int((y1 - y0) / step))]
def shingles(c, P, col, step=22, a=.22):
    """Rows on a roof, clipped to its outline."""
    c.save(); poly(c, P); c.clip(); ys = [p[1] for p in P]; xs = [p[0] for p in P]; y = min(ys) + step
    while y < max(ys): line(c, [(min(xs), y), (max(xs), y)], 2.4, inkk(), a); [line(c, [(x + (step * .5 if int(y / step) % 2 else 0), y), (x + (step * .5 if int(y / step) % 2 else 0), y + step * .7)], 2.0, inkk(), a * .7) for x in np.arange(min(xs), max(xs), step * 1.3)]; y += step
    c.restore()
def house4(c, x, y, w, kind='gable', col='E9C46A', roof='7A4B5A', door='E2572E', lit=0.0, cur='F4EFE6', num=None, shut=None, seed=0, trim='F6F2E8'):
    """x, y: ground under its middle; w: width. kinds: gable, wide, ranch, tall, bung."""
    ink = inkk(); lw = 9; T = lambda P: [(x + a * w, y + b * w) for a, b in P]; fs = lambda col, k=1.0: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q(col), lw * k, ink)); lv = lambda i: lit if not isinstance(lit, (tuple, list)) else lit[i % len(lit)]
    def chim(a, b, h=.20): c.rectangle(x + a * w, y + b * w - h * w, .085 * w, h * w + .1 * w); fs('B5654A'); rr(c, x + (a - .012) * w, y + b * w - h * w, .109 * w, .035 * w, 3); fs('8A4A3C', .8)
    if kind == 'gable':
        chim(.17, -.78); c.rectangle(x - .36 * w, y - .60 * w, .72 * w, .60 * w); fs(col); siding(c, x - .36 * w, y - .60 * w, x + .36 * w, y); poly(c, T([(-.36, -.60), (0, -.98), (.36, -.60)])); fs(col); c.save(); poly(c, T([(-.36, -.60), (0, -.98), (.36, -.60)])); c.clip(); siding(c, x - .36 * w, y - 1.0 * w, x + .36 * w, y - .60 * w); c.restore()
        R_ = T([(-.45, -.53), (0, -1.02), (.45, -.53), (.40, -.485), (0, -.915), (-.40, -.485)]); poly(c, R_); fs(roof); win4(c, x, y - .735 * w, .13 * w, .13 * w, lv(0), cur); [win4(c, x + k * .19 * w, y - .47 * w, .15 * w, .16 * w, lv(1 + (k > 0)), cur, shut=shut) for k in (-1, 1)]
        door4(c, x, y - .035 * w, .15 * w, .27 * w, door, num=num); [win4(c, x + k * .235 * w, y - .175 * w, .15 * w, .15 * w, lv(2 + (k > 0)), cur) for k in (-1, 1)]
        P = T([(-.46, -.325), (-.40, -.385), (.40, -.385), (.46, -.325)]); poly(c, P); fs(roof); shingles(c, P, roof, 13); [(c.rectangle(x + a * w - .015 * w, y - .325 * w, .03 * w, .29 * w), fs(trim, .8)) for a in (-.42, -.12, .12, .42)]; rr(c, x - .46 * w, y - .045 * w, .92 * w, .05 * w, 3); fs('C9B49A'); rr(c, x - .13 * w, y - .012 * w, .26 * w, .03 * w, 3); fs('B8A48C', .8)
    elif kind == 'wide':
        chim(-.40, -.72, .16); chim(.32, -.72, .16); c.rectangle(x - .48 * w, y - .56 * w, .96 * w, .56 * w); fs(col); siding(c, x - .48 * w, y - .56 * w, x + .48 * w, y); P = T([(-.54, -.55), (-.42, -.78), (.42, -.78), (.54, -.55)]); poly(c, P); fs(roof); shingles(c, P, roof, 19)
        [win4(c, x + a * w, y - .435 * w, .11 * w, .14 * w, lv(i), cur, shut=shut) for i, a in enumerate((-.36, -.18, 0, .18, .36))]; [win4(c, x + a * w, y - .165 * w, .12 * w, .16 * w, lv(i + 2), cur, shut=shut) for i, a in enumerate((-.34, -.17, .17, .34))]; door4(c, x, y, .125 * w, .25 * w, door, num=num); poly(c, T([(-.10, -.27), (0, -.335), (.10, -.27)])); fs(trim, .9); rr(c, x - .11 * w, y - .275 * w, .22 * w, .028 * w, 3); fs(trim, .8)
    elif kind == 'ranch':
        chim(-.26, -.46, .14); c.rectangle(x - .56 * w, y - .34 * w, 1.12 * w, .34 * w); fs(col); siding(c, x - .56 * w, y - .34 * w, x + .56 * w, y); P = T([(-.63, -.325), (-.44, -.53), (.44, -.53), (.63, -.325)]); poly(c, P); fs(roof); shingles(c, P, roof, 17); win4(c, x - .34 * w, y - .18 * w, .24 * w, .17 * w, lv(0), cur); win4(c, x + .06 * w, y - .20 * w, .11 * w, .13 * w, lv(1), cur); door4(c, x - .10 * w, y, .11 * w, .25 * w, door, num=num); rr(c, x + .20 * w, y - .245 * w, .29 * w, .245 * w, 4); fs(trim); [line(c, [(x + .20 * w, y - .245 * w + j * .061 * w), (x + .49 * w, y - .245 * w + j * .061 * w)], 3, ink, .5) for j in (1, 2, 3)]
    elif kind == 'tall':
        chim(.20, -.98, .18); c.rectangle(x - .34 * w, y - .84 * w, .68 * w, .84 * w); fs(col); siding(c, x - .34 * w, y - .84 * w, x + .34 * w, y); P = T([(-.40, -.82), (-.10, -1.14), (.40, -.82)]); poly(c, P); fs(roof); shingles(c, P, roof, 19); c.rectangle(x - .44 * w, y - .94 * w, .26 * w, .94 * w); fs(col); siding(c, x - .44 * w, y - .94 * w, x - .18 * w, y); poly(c, T([(-.48, -.93), (-.31, -1.32), (-.14, -.93)])); fs(roof); line(c, [(x - .31 * w, y - 1.32 * w), (x - .31 * w, y - 1.42 * w)], 6, ink)
        [win4(c, x - .31 * w, y - b * w, .11 * w, .16 * w, lv(i), cur) for i, b in enumerate((.76, .46, .17))]; [win4(c, x + a * w, y - .60 * w, .12 * w, .17 * w, lv(i + 1), cur, shut=None) for i, a in enumerate((-.04, .18))]; win4(c, x + .20 * w, y - .19 * w, .14 * w, .17 * w, lv(3), cur); door4(c, x - .02 * w, y, .13 * w, .27 * w, door, num=num); P = T([(-.16, -.32), (-.10, -.38), (.36, -.38), (.42, -.32)]); poly(c, P); fs(roof); [(c.rectangle(x + a * w - .012 * w, y - .32 * w, .024 * w, .32 * w), fs(trim, .7)) for a in (.08, .39)]
    elif kind == 'bung':
        chim(.26, -.62, .15); c.rectangle(x - .44 * w, y - .33 * w, .88 * w, .33 * w); fs(col); siding(c, x - .44 * w, y - .33 * w, x + .44 * w, y); P = T([(-.54, -.31), (-.22, -.68), (.22, -.68), (.54, -.31)]); poly(c, P); fs(roof); shingles(c, P, roof, 18); c.rectangle(x - .16 * w, y - .60 * w, .32 * w, .20 * w); fs(col); poly(c, T([(-.21, -.58), (0, -.74), (.21, -.58)])); fs(roof); win4(c, x, y - .49 * w, .15 * w, .12 * w, lv(0), cur); door4(c, x - .02 * w, y, .13 * w, .26 * w, door, num=num); [win4(c, x + a * w, y - .165 * w, .17 * w, .15 * w, lv(i + 1), cur, shut=shut) for i, a in enumerate((-.27, .24))]
def shop4(c, x, y, w, col='D9674A', aw=('E8354A', 'FFF6E9'), name='BAKERY', win=None, lit=0.0, h=.86, icon=None):
    """A shop on Main Street with an awning."""
    ink = inkk(); lw = 9; fs = lambda q, k=1.0: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q(q), lw * k, ink)); c.rectangle(x - w / 2, y - h * w, w, h * w); fs(col)
    for j in range(int(h * w / 24)): [line(c, [(x - w / 2 + i * 52 + (26 if j % 2 else 0), y - h * w + j * 24), (x - w / 2 + i * 52 + (26 if j % 2 else 0), y - h * w + j * 24 + 24)], 2, ink, .16) for i in range(int(w / 52) + 1)]; line(c, [(x - w / 2, y - h * w + j * 24), (x + w / 2, y - h * w + j * 24)], 2, ink, .16)
    rr(c, x - w * .54, y - h * w - 20, w * 1.08, 40, 8); fs('F6F2E8'); [win4(c, x + a * w, y - (h - .19) * w, .16 * w, .17 * w, lit, cur='CFE0F0') for a in (-.28, 0, .28)]
    c.rectangle(x - .44 * w, y - .34 * w, .56 * w, .30 * w); c.set_source_rgb(*mix(mix(Q('2A3A6A'), Q('8FB8E8'), .3), rgb('FFD98A'), lit)); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    if win: c.save(); c.rectangle(x - .44 * w, y - .34 * w, .56 * w, .30 * w); c.clip(); win(c, x - .16 * w, y - .05 * w, w); c.restore()
    door4(c, x + .29 * w, y, .17 * w, .34 * w, '2F6B5A'); n = 9; aw_h = .16 * w
    for i in range(n): x0 = x - .5 * w + i * w / n; poly(c, [(x0 + w / n * .10 * (n / 2 - i) / n * 2, y - .56 * w), (x0 + w / n + w / n * .10 * (n / 2 - i - 1) / n * 2, y - .56 * w), (x0 + w / n, y - .56 * w + aw_h), (x0, y - .56 * w + aw_h)]); fs(aw[i % 2], .6); c.new_path(); c.arc(x0 + w / n / 2, y - .56 * w + aw_h, w / n / 2, 0, math.pi); c.close_path(); fs(aw[i % 2], .6)
    rr(c, x - .36 * w, y - .665 * w, .72 * w, .11 * w, 10); fs('2A2F52'); text(c, name, x, y - .665 * w + .083 * w, .078 * w, Q('FFE9A8', max(.8, AMB[0])))
def tree4(c, x, y, s, col='E8632E', seed=0, t=0.0, bare=0.0):
    """A maple in October. x, y: foot; s: height."""
    R = random.Random(seed); ink = inkk(); C = Q(col); sw = .012 * math.sin(t * .9 + seed) * s; br = Q('6B4636'); line(c, [(x, y), (x + sw * .3, y - s * .46)], s * .100, ink); line(c, [(x, y), (x + sw * .3, y - s * .46)], s * .066, br)
    for a, b in ((-.16, -.60), (.17, -.62)): line(c, [(x, y - s * .34), (x + a * s + sw * .5, y + b * s)], s * .062, ink); line(c, [(x, y - s * .34), (x + a * s + sw * .5, y + b * s)], s * .034, br)
    B = [(R.uniform(-.24, .24), -.66 + R.uniform(-.20, .16), R.uniform(.13, .19)) for _ in range(9)] + [(-.26, -.56, .15), (.26, -.57, .15), (0, -.84, .15), (-.15, -.75, .16), (.16, -.76, .16), (0, -.58, .18)]
    for g, q in ((.022, ink), (0, C)): c.new_path(); [(c.new_sub_path(), c.arc(x + a * s + sw * (-b), y + b * s, (r + g) * s, 0, 2 * math.pi)) for a, b, r in B]; c.set_source_rgb(*q); c.fill()
    [(c.new_path(), c.arc(x + a * s - r * s * .25 + sw * (-b), y + b * s - r * s * .28, r * s * .55, 0, 2 * math.pi), fillc(c, mix(C, Q('FFE08A'), .38), .55)) for a, b, r in B[:9]]; [(c.new_path(), c.arc(x + a * s + r * s * .3, y + b * s + r * s * .38, r * s * .42, 0, 2 * math.pi), fillc(c, mix(C, ink, .35), .35)) for a, b, r in B[3:12]]
    for i in range(26): a = R.uniform(0, 6.28); q = R.random() ** .5; leaf4(c, x + math.cos(a) * q * .33 * s + sw * .6, y - .66 * s + math.sin(a) * q * .25 * s, s * .020, a, R.choice(LEAF), 0)
def hedge4(c, x0, x1, y, h, eaten=0.0, t=0.0, seed=3, shake=0.0):
    """The hedge between his house and Gary's. eaten 0: nobody has touched it; 1: only stumps are left."""
    R = random.Random(seed); ink = inkk(); n = int((x1 - x0) / 26); top = []; sh = shake * 7 * math.sin(t * 31)
    for i in range(n + 1): v = i / n; e = clamp(eaten * 1.9 - (1 - v) * .95 + .10 * math.sin(i * 2.1)); q = 1 - .84 * ease(e) - .10 * abs(math.sin(i * 1.7)) * (e > .05); top.append((lerp(x0, x1, v) + sh * (.5 + .5 * v), y - h * q + R.uniform(-4, 4)))
    if eaten > .2: [(line(c, [(lerp(x0, x1, (i + .5) / 9), y), (lerp(x0, x1, (i + .5) / 9) + R.uniform(-8, 8), y - h * R.uniform(.25, .52))], 11, ink), line(c, [(lerp(x0, x1, (i + .5) / 9), y), (lerp(x0, x1, (i + .5) / 9) + R.uniform(-8, 8), y - h * R.uniform(.25, .48))], 5, Q('7A5A40'))) for i in range(9)]
    G = Q('3F8A4C'); c.new_path(); c.move_to(x0 - 12, y); c.line_to(x0 - 12, top[0][1])
    for (a, b), (d, e) in zip(top, top[1:]): c.curve_to(a + 4, b - 16, d - 4, e - 16, d, e)
    c.line_to(x1 + 12, y); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, G, 10, ink); c.save(); c.new_path(); c.move_to(x0 - 8, y); [c.line_to(a, b - 4) for a, b in top]; c.line_to(x1 + 8, y); c.close_path(); c.clip()
    for i in range(int((x1 - x0) * h / 900)): a, b = R.uniform(x0, x1), y - R.uniform(0, h); r = R.uniform(9, 17); c.new_path(); c.arc(a + sh * .6, b, r, math.pi * .9, math.pi * 1.9); c.set_source_rgba(*mix(G, Q('CFEA7A') if R.random() < .5 else ink, .45), .62); c.set_line_width(4.5); c.stroke()
    c.restore()
def fence4(c, x0, x1, y, h=76, col='F6F2E8'):
    ink = inkk(); [(line(c, [(x0, y - h * q), (x1, y - h * q)], 14, ink), line(c, [(x0, y - h * q), (x1, y - h * q)], 7, Q(col))) for q in (.30, .68)]
    for i in range(int((x1 - x0) / 34) + 1): x = x0 + i * 34; poly(c, [(x - 10, y), (x - 10, y - h * .88), (x, y - h * 1.06), (x + 10, y - h * .88), (x + 10, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(col), 5, ink)
def mbox4(c, x, y, s, name='MILLER', col='C93A46', flag=1.0, sun=False, post='8A6A4A', open_=0.0):
    """A mailbox on a post. x, y: foot of the post; s: height."""
    ink = inkk(); lw = s * .035; line(c, [(x, y), (x, y - s * .60)], s * .115, ink); line(c, [(x, y), (x, y - s * .60)], s * .065, Q(post)); c.new_path(); w, h = s * .72, s * .36; x0, y0 = x - w * .5, y - s * .58; c.move_to(x0, y0); c.line_to(x0, y0 - h * .5); c.curve_to(x0, y0 - h * 1.12, x0 + w * .02, y0 - h, x0 + w * .22, y0 - h); c.line_to(x0 + w * .80, y0 - h); c.curve_to(x0 + w * .98, y0 - h, x0 + w, y0 - h * .8, x0 + w, y0 - h * .5); c.line_to(x0 + w, y0); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(col), lw, ink)
    line(c, [(x0 + w * .84, y0 - h * .92), (x0 + w * .84, y0)], lw * .7, ink, .6); f = y0 - h * .62; line(c, [(x0 + w * .66, f), (x0 + w * .66, f - h * .85 * flag)], lw * 1.8, ink); line(c, [(x0 + w * .66, f), (x0 + w * .66, f - h * .85 * flag)], lw * .8, Q('F6C445')); (c.rectangle(x0 + w * .66, f - h * .85 * flag, w * .17, h * .30), fill_stroke(c, Q('F6C445'), lw * .8, ink)) if flag > .3 else None
    if sun: sunbadge(c, x0 + w * .36, y0 - h * .34, s * .15, Q('FFF6E9'))
    elif name: text(c, name, x0 + w * .40, y0 - h * .30, h * (.42 if len(name) < 6 else .34), Q('FFF6E9'))
def solar4(c, x, y, s=1.0, t=0.0): line(c, [(x, y), (x, y - 40 * s)], 8 * s, inkk()); rr(c, x - 9 * s, y - 58 * s, 18 * s, 20 * s, 5 * s); fill_stroke(c, rgb('FFE9A8'), 5 * s, inkk()); glow(c, x, y - 48 * s, 70 * s, rgb('FFD27A'), .50 + .05 * math.sin(t * 2 + x)); oval(c, x, y, 62 * s, 12 * s); fillc(c, rgb('FFD27A'), .16)
def leaves4(c, t, n=16, wind=1.0, seed=2, y1=960, a=1.0, s=1.0):
    """Leaves on the wind."""
    R = random.Random(seed)
    for i in range(n): v = R.uniform(50, 95); sp = R.uniform(120, 260) * wind; ph = R.uniform(0, 9); y = (R.uniform(0, y1) + v * t) % (y1 + 80) - 40; x = (R.uniform(0, W + 200) + sp * t + 60 * math.sin(t * 1.3 + ph)) % (W + 200) - 100; c.save(); c.translate(x, y); c.rotate(t * 1.6 + ph); c.scale(1, .35 + .65 * abs(math.cos(t * 2.2 + ph))); leaf4(c, 0, 0, R.uniform(9, 17) * s, 0, R.choice(LEAF), .14); c.restore()
def leafpile(c, x, y, w, seed=1):
    R = random.Random(seed); oval(c, x, y - w * .10, w * .54, w * .19); fill_stroke(c, Q('B5532E'), 7, inkk()); [leaf4(c, x + R.gauss(0, w * .21), y - w * .10 - abs(R.gauss(0, w * .08)), w * R.uniform(.05, .09), R.uniform(0, 6), R.choice(LEAF), .12) for _ in range(34)]
def ground4(c, x0, x1, tod, y=800, seed=5, walk=True, h=1100):
    """Lawn, sidewalk, street."""
    R = random.Random(seed); grad(c, 0, y - 20, 0, y + 100, ((0, Q('8FBF5A')), (1, Q('5E9A48')))); c.rectangle(x0, y, x1 - x0, h - y); c.fill(); [line(c, [(q, w), (q + R.uniform(-5, 5), w - R.uniform(8, 16))], 3.2, mix(Q('3F7A3C'), Q('CFE08A'), R.random() * .5), .8) for q, w in ((R.uniform(x0, x1), R.uniform(y + 12, y + 92)) for _ in range(int((x1 - x0) / 16)))]; [leaf4(c, R.uniform(x0, x1), R.uniform(y + 14, y + 92), R.uniform(7, 13), R.uniform(0, 6), R.choice(LEAF), .13) for _ in range(int((x1 - x0) / 46))]
    if walk: c.rectangle(x0, y + 98, x1 - x0, 52); fillc(c, Q('C9C2C8')); line(c, [(x0, y + 98), (x1, y + 98)], 6, inkk()); [line(c, [(q, y + 98), (q - 14, y + 150)], 4, inkk(), .5) for q in range(int(x0 / 150) * 150, int(x1) + 150, 150)]; c.rectangle(x0, y + 150, x1 - x0, 14); fillc(c, Q('9A94A4')); line(c, [(x0, y + 150), (x1, y + 150)], 5, inkk()); line(c, [(x0, y + 164), (x1, y + 164)], 5, inkk()); c.rectangle(x0, y + 166, x1 - x0, h - y - 166); fillc(c, Q('5A5C78')); [(rr(c, q, y + 236, 110, 12, 5), fillc(c, Q('E8D9A8'), .8)) for q in range(int(x0 / 230) * 230, int(x1), 230)]

# ---------------- far away: hills, roofs and the water tower ----------------
def tower4(c, x, y, s, col):
    """The water tower is a pickle jar."""
    [line(c, [(x + k * s * .16, y - s * .5), (x + k * s * .24, y)], s * .03, col) for k in (-1, 0, 1)]; line(c, [(x - s * .2, y - s * .22), (x + s * .2, y - s * .22)], s * .02, col); rr(c, x - s * .23, y - s * .94, s * .46, s * .46, s * .10); fillc(c, col); rr(c, x - s * .19, y - s * 1.02, s * .38, s * .10, s * .03); fillc(c, col)
def far4(tod, w=3000, h=560):
    """Blit so that its lower edge stands on the horizon."""
    P = OC[tod]; a, b = rgb(P['sky'][3]), rgb(P['tint'])
    def draw(c):
        R = random.Random(12)
        for base, amp, k, st in ((h - 190, 70, .30, 1.0), (h - 120, 46, .52, 2.3)):
            c.new_path(); c.move_to(0, h); [c.line_to(x, base - amp * (.6 * math.sin(x * .0021 * st + st) + .4 * math.sin(x * .0052 + 2 * st)) - (7 * abs(math.sin(x * .09)) + 6 * abs(math.sin(x * .173))) * (1 if st > 2 else .5)) for x in range(0, w + 12, 12)]; c.line_to(w, h); c.close_path(); fillc(c, mix(a, b, k))
        col = mix(a, b, .66); tower4(c, 700, h - 50, 330, mix(a, b, .58)); tower4(c, 2560, h - 40, 200, mix(a, b, .50)); c.rectangle(1650, h - 150, 70, 150); fillc(c, col); poly(c, [(1642, h - 150), (1685, h - 300), (1728, h - 150)]); fillc(c, col)
        for i in range(34): x = R.uniform(0, w); hh = R.uniform(50, 104); ww = R.uniform(70, 130); (c.rectangle(x, h - hh, ww, hh), fillc(c, col), poly(c, [(x - 10, h - hh), (x + ww / 2, h - hh - ww * .42), (x + ww + 10, h - hh)]), fillc(c, col)) if i % 3 else (c.new_path(), [(c.new_sub_path(), c.arc(x + q * 26, h - hh * .8 - (22 if q == 1 else 0), 34, 0, 2 * math.pi)) for q in range(3)], fillc(c, mix(a, b, .74)), c.rectangle(x + 20, h - hh * .8, 12, hh), fillc(c, mix(a, b, .74)))
        g = cairo.LinearGradient(0, h - 150, 0, h); g.add_color_stop_rgba(0, *a, 0); g.add_color_stop_rgba(1, *a, .42); c.set_source(g); c.rectangle(0, h - 150, w, 150); c.fill()
    return once(('far4', tod), w, h, draw)
def back4(c, t, tod, hz=800, px=0.0, clouds=(), mo=None, sun=None, tw=1.0):
    """Sky, moon or sun, hills and roofs behind everything. px: how far the camera has moved (they follow slowly)."""
    sky3(c, tod, hz, t, clouds, tw)
    if mo: moon3(c, *mo)
    if sun: sun3(c, *sun)
    s = far4(tod); x = -((px * .22) % 3000); blit(c, s, x - 340, hz - 560); blit(c, s, x + 2660, hz - 560)
def haze4(c, t, y=760, h=150, col='CFE0E0', a=.35, seed=1, n=8):
    """Ground fog in soft patches."""
    R = random.Random(seed); [soft(c, (R.uniform(-300, W + 300) + t * R.uniform(8, 26)) % (W + 700) - 350, y + R.uniform(-.3, .7) * h, R.uniform(300, 620), h * R.uniform(.35, .7), rgb(col), a * R.uniform(.5, 1)) for _ in range(n)]

# ---------------- the three houses: the Millers, him, Gary ----------------
YX = dict(miller=190, him=1060, gary=2130, box=604, hisbox=752, h0=1452, h1=1770)      # where things stand; the ground is at YG
YG = 800; YBOX = (-760, -140, 3000, 1080)
def yard_still(tod, eaten=0.0, w=3760):
    """Houses, lawn, street: x from -760 to 3000."""
    def draw(c):
        c.translate(760, 0)
        with light_(tod):
            for x, s, q, sd in ((-560, 640, 0, 1), (1500, 560, 1, 5), (2700, 700, 2, 9)): tree4(c, x, YG + 6, s, LEAF[q], sd)
            house4(c, YX['miller'], YG, 700, 'wide', '7FA8D8', '5A4A6E', '2F6B8A', cur='F2C4C4', shut='3E5A8A'); house4(c, YX['gary'], YG, 640, 'bung', 'A8C98A', '5A6A4A', '7A4A8A', cur='E8F0C8', num='9'); ground4(c, -760, 3000, tod, YG)
            for x, col, z in ((1840, 'E86A9A', 1), (1900, 'F2C445', .8), (2395, 'B98AE0', 1), (2470, 'E86A9A', .9), (2540, 'F2C445', .8)): plant4(c, x, YG + 24, 110 * z, col, int(x))
            poly(c, [(YX['gary'] - 60, YG + 4), (YX['gary'] + 34, YG + 4), (YX['gary'] + 70, YG + 98), (YX['gary'] - 96, YG + 98)]); fsq(c, 'C9B49A', 6); poly(c, [(YX['miller'] - 46, YG + 4), (YX['miller'] + 46, YG + 4), (YX['miller'] + 84, YG + 98), (YX['miller'] - 84, YG + 98)]); fsq(c, 'C9B49A', 6); leafpile(c, -150, YG + 70, 240, 4)
    return once(('yard4', tod, w), w, 1100, draw)
def plant4(c, x, y, s, col='E86A9A', seed=0, pot=True):
    """A flower in a pot. Gary has many."""
    ink = inkk(); R = random.Random(seed)
    for i in range(5): a = -1.1 + .55 * i + R.uniform(-.1, .1); h = s * R.uniform(.45, .72); e = (x + math.sin(a) * h * .75, y - s * .30 - math.cos(a) * h); line(c, [(x, y - s * .3), (x + (e[0] - x) * .4, y - s * .3 - h * .5), e], 9, ink); line(c, [(x, y - s * .3), (x + (e[0] - x) * .4, y - s * .3 - h * .5), e], 5, Q('4E9A5A')); c.new_path(); [(c.new_sub_path(), c.arc(e[0] + math.cos(b) * s * .075, e[1] + math.sin(b) * s * .075, s * .066 + 3, 0, 2 * math.pi)) for b in (0, 1.26, 2.5, 3.8, 5.0)]; fillc(c, ink); c.new_path(); [(c.new_sub_path(), c.arc(e[0] + math.cos(b) * s * .075, e[1] + math.sin(b) * s * .075, s * .066, 0, 2 * math.pi)) for b in (0, 1.26, 2.5, 3.8, 5.0)]; fillc(c, Q(col)); c.new_path(); c.arc(e[0], e[1], s * .05, 0, 2 * math.pi); fillc(c, Q('FFE08A'))
    if pot: poly(c, [(x - s * .22, y - s * .34), (x + s * .22, y - s * .34), (x + s * .15, y), (x - s * .15, y)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('C9663E'), 6, ink); rr(c, x - s * .25, y - s * .38, s * .50, s * .10, 4); fill_stroke(c, Q('D97A4E'), 6, ink)
def hishouse(c, t, tod, lit=1.0, him=None, door=0.0, x=None, y=YG, w=590):
    """His own small house: yellow, with an orange door and one very large front window. him(c): drawn in the window (its middle is at 0, 0, one unit is its height)."""
    x = YX['him'] if x is None else x; ink = inkk(); T = lambda P: [(x + a * w, y + b * w) for a, b in P]; fs = lambda col, k=1.0: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q(col), 9 * k, ink))
    c.rectangle(x + .20 * w, y - .92 * w, .085 * w, .3 * w); fs('B5654A'); rr(c, x + .188 * w, y - .93 * w, .109 * w, .035 * w, 3); fs('8A4A3C', .8); c.rectangle(x - .42 * w, y - .50 * w, .84 * w, .50 * w); fs('F2CE74'); siding(c, x - .42 * w, y - .50 * w, x + .42 * w, y); G = T([(-.42, -.50), (0, -.92), (.42, -.50)]); poly(c, G); fs('F2CE74'); c.save(); poly(c, G); c.clip(); siding(c, x - .42 * w, y - .95 * w, x + .42 * w, y - .5 * w); c.restore(); poly(c, T([(-.52, -.42), (0, -.97), (.52, -.42), (.465, -.375), (0, -.86), (-.465, -.375)])); fs('E2572E')
    c.save(); c.translate(x, y - .66 * w); r = .062 * w; (glow(c, 0, 0, r * 4, rgb('FFD27A'), .4 * lit) if lit > .05 else None); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fill_stroke(c, mix(Q('2A3A6A'), rgb('FFD27A'), lit), 9, ink); sunbadge(c, 0, r * .42, r * .85, mix(Q('F6F2E8'), rgb('E2572E'), lit)); c.restore()
    ww, wh = .40 * w, .27 * w; wx, wy = x - .155 * w, y - .245 * w
    if lit > .05: glow(c, wx, wy, w * .55, rgb('FFC96A'), .42 * lit)
    c.rectangle(wx - ww / 2, wy - wh / 2, ww, wh); c.set_source_rgb(*mix(Q('2A3A6A'), rgb('FFCF78'), lit)); c.fill(); c.save(); c.rectangle(wx - ww / 2, wy - wh / 2, ww, wh); c.clip()
    if him: c.save(); c.translate(wx, wy); c.scale(wh, wh); him(c); c.restore()
    for k in (-1, 1): c.new_path(); c.move_to(wx + k * ww * .5, wy - wh * .5); c.line_to(wx + k * ww * .24, wy - wh * .5); c.curve_to(wx + k * ww * .28, wy, wx + k * ww * .36, wy + wh * .3, wx + k * ww * .42, wy + wh * .5); c.line_to(wx + k * ww * .5, wy + wh * .5); c.close_path(); fill_stroke(c, mix(Q('2BB5A8'), rgb('7ADCC8'), .5 * lit), 5, ink)
    c.restore(); c.rectangle(wx - ww / 2, wy - wh / 2, ww, wh); c.set_source_rgb(*ink); c.set_line_width(19); c.stroke_preserve(); c.set_source_rgb(*Q('F6F2E8')); c.set_line_width(8); c.stroke(); rr(c, wx - ww * .56, wy + wh * .5, ww * 1.12, 18, 4); fs('F6F2E8', .8)
    door4(c, x + .245 * w, y - .02 * w, .16 * w, .32 * w, 'E2572E', lit=.0 if door < .05 else lit, open_=door); poly(c, T([(.11, -.36), (.145, -.41), (.345, -.41), (.38, -.36)])); fs('E2572E', .9); rr(c, x + .13 * w, y - .03 * w, .23 * w, .04 * w, 3); fs('C9B49A', .9); return (wx, wy, wh)
def yard(c, t, tod, x=1060, y=540, z=1.0, rot=0.0, lit=1.0, him=None, eaten=0.0, door=0.0, mid=None, front=None, mo=(1540, 190, 74, .8), sun=None, clouds=(), fog=.0, fogc='CFE0E0', leaves=10, shake_=0.0, dx=0, dy=0, wind=1.0, garyin=None, flags=(1.0, 0.0), solar=True):
    """The street with the three houses. mid(c): on the lawn, behind the mailboxes; garyin(c): behind the hedge; front(c): on the sidewalk."""
    back4(c, t, tod, YG - (y - 540) * .25 + (0 if z > .8 else 40), (x - 960) * 1.0, clouds, mo, sun)
    with Look(c, x, y, z, rot, dx, dy, box=YBOX):
        blit(c, yard_still(tod), -760, 0)
        with light_(tod):
            hishouse(c, t, tod, lit, him, door)
            if solar: [solar4(c, q, YG + 60, .8, t) for q in (1160, 1250)]
            if garyin: garyin(c)
            hedge4(c, YX['h0'], YX['h1'], YG + 46, 168, eaten, t, shake=shake_)
            if mid: mid(c)
            mbox4(c, YX['box'], YG + 92, 172, 'MILLER', 'C93A46', flags[0]); mbox4(c, YX['hisbox'], YG + 92, 160, None, '2BB5A8', flags[1], sun=True)
            if front: front(c)
    if fog: haze4(c, t, 760, 170, fogc, fog)
    if leaves: 
        with light_(tod): leaves4(c, t, leaves, wind)

# ---------------- Maple Street and Main Street: they scroll ----------------
LOTS = (('gable', 'E9A08A', '6A4A5A', '2F6B8A', 'E8632E'), ('ranch', 'BFD8C0', '7A5A4A', 'C93A46', 'F2A83C'), ('tall', 'C9B0E0', '5A4A7A', 'E2872E', 'C9403A'), ('bung', 'F0D9A0', '8A4A3C', '3F8A4C', 'F6C445'), ('wide', 'E8E0D0', '4A5A7A', 'C93A46', 'E8632E'), ('gable', 'A0C8D8', '5A6A5A', 'E8B03C', 'D9772E'), ('ranch', 'F2C0B0', '5A4A5A', '2BB5A8', 'C9403A'), ('tall', 'B8D8A8', '7A4A4A', '7A4A8A', 'F2A83C'))
SHOPS = (('D9674A', ('E8354A', 'FFF6E9'), 'BAKERY'), ('6A8AB8', ('2F6B8A', 'FFF6E9'), 'BOOKS'), ('E0B060', ('3F8A4C', 'FFF6E9'), 'PICKLES'), ('A878B0', ('F07AA8', 'FFF6E9'), 'FLOWERS'), ('5FA08A', ('E8B03C', 'FFF6E9'), 'BOWLING'), ('C98A6A', ('2A2F52', 'F6C445'), 'BARBER'))
LOTW = 640
def lot4(i, tod, main=False):
    """One piece of street, 640 wide, with 280 on each side for the crowns of the trees."""
    def draw(c):
        with light_(tod):
            c.translate(280, 0)
            if main:
                col, aw, name = SHOPS[i % len(SHOPS)]; ground4(c, 0, LOTW + 1, tod, YG, 40 + i, h=1600); c.rectangle(0, YG + 20, LOTW + 1, 128); fillc(c, Q('C9C2C8')); [line(c, [(q, YG + 60), (q - 12, YG + 148)], 4, inkk(), .4) for q in range(20, LOTW, 160)]; line(c, [(0, YG + 100), (LOTW, YG + 100)], 3, inkk(), .3); shop4(c, 320, YG + 60, 560, col, aw, name, win=lambda c, x, y, w: shopwin(c, name, x, y, w)); line(c, [(0, YG + 60), (LOTW, YG + 60)], 6, inkk())
            else:
                k, col, roof, door, leaf = LOTS[i % len(LOTS)]; tree4(c, 585, YG + 8, 520 + 40 * (i % 3), leaf, 20 + i); house4(c, 290, YG, dict(gable=500, ranch=430, tall=430, bung=500, wide=520)[k], k, col, roof, door, num=str(11 + 2 * i), seed=i); ground4(c, 0, LOTW + 1, tod, YG, 30 + i, h=1600); poly(c, [(268, YG + 6), (322, YG + 6), (346, YG + 98), (244, YG + 98)]); fsq(c, 'C9B49A', 6); mbox4(c, 60, YG + 92, 130, None, ('C93A46', '3E6FB4', '3F8A4C', 'E8B03C')[i % 4], i % 2)
                if i % 3 == 1: leafpile(c, 470, YG + 74, 170, i)
                if i % 4 == 2: fence4(c, 410, 560, YG + 60, 70)
            c.rectangle(0, YG + 330, LOTW + 1, 20); fillc(c, Q('9A94A4')); line(c, [(0, YG + 330), (LOTW, YG + 330)], 5, inkk()); line(c, [(0, YG + 350), (LOTW, YG + 350)], 5, inkk()); c.rectangle(0, YG + 352, LOTW + 1, 500); fillc(c, Q('5E9A48'))
    return once(('lot4', i % 24, tod, main), LOTW + 560, 1600, draw)
def shopwin(c, name, x, y, w):
    """What stands in the shop window."""
    if name == 'BAKERY': [(rr(c, x - .20 * w + j * .14 * w, y - .10 * w, .12 * w, .07 * w, 20), fill_stroke(c, Q('E0A050'), 5, inkk())) for j in range(3)]; [(c.new_path(), c.arc(x - .13 * w + j * .13 * w, y - .20 * w, .045 * w, 0, 2 * math.pi), fill_stroke(c, Q('F07AA8' if j % 2 else 'C98A5A'), 5, inkk()), c.new_path(), c.arc(x - .13 * w + j * .13 * w, y - .20 * w, .015 * w, 0, 2 * math.pi), fillc(c, inkk())) for j in range(3)]
    elif name == 'BOOKS': [(c.rectangle(x - .22 * w + j * .05 * w, y - (.15 + .03 * (j % 3)) * w, .042 * w, .15 * w + .03 * (j % 3) * w), fill_stroke(c, Q(('C93A46', '3E8FC4', 'F2B63C', '5DAF7A')[j % 4]), 4, inkk())) for j in range(9)]
    elif name == 'PICKLES': [jar4(c, x - .15 * w + j * .15 * w, y, .17 * w) for j in range(3)]
    elif name == 'FLOWERS': [plant4(c, x - .15 * w + j * .15 * w, y, .24 * w, ('E86A9A', 'F2C445', 'B98AE0')[j], j) for j in range(3)]
    elif name == 'BOWLING': [pin4(c, x - .17 * w + j * .11 * w, y, .19 * w) for j in range(4)]
    else: c.rectangle(x - .03 * w, y - .26 * w, .06 * w, .24 * w); fill_stroke(c, Q('FFF6E9'), 5, inkk()); [line(c, [(x - .03 * w, y - .06 * w - j * .06 * w), (x + .03 * w, y - .10 * w - j * .06 * w)], 8, Q('E8354A' if j % 2 else '3E6FB4')) for j in range(3)]
def pin4(c, x, y, s): c.new_path(); c.move_to(x - s * .10, y); c.curve_to(x - s * .30, y - s * .35, x - s * .08, y - s * .55, x - s * .09, y - s * .72); c.curve_to(x - s * .16, y - s * .98, x + s * .16, y - s * .98, x + s * .09, y - s * .72); c.curve_to(x + s * .08, y - s * .55, x + s * .30, y - s * .35, x + s * .10, y); c.close_path(); fill_stroke(c, Q('FFFDF6'), max(3, s * .05), inkk()); line(c, [(x - s * .08, y - s * .66), (x + s * .08, y - s * .66)], s * .05, Q('E8354A'))
def jar4(c, x, y, s): rr(c, x - s * .32, y - s * .82, s * .64, s * .82, s * .14); fill_stroke(c, mix(Q('CFE8B0'), Q('8FBF5A'), .5), s * .06, inkk()); [(c.save(), c.translate(x + a * s, y - b * s), c.rotate(d), oval(c, 0, 0, s * .075, s * .24), c.restore(), fill_stroke(c, Q('4E8A3A'), s * .04, inkk())) for a, b, d in ((-.14, .36, .15), (.05, .40, -.1), (.18, .34, .2))]; rr(c, x - s * .34, y - s * .98, s * .68, s * .18, s * .05); fill_stroke(c, Q('E8B03C'), s * .06, inkk())
def street4(c, t, tod, cx=960, z=1.0, y=560, rot=0.0, main=(), mid=None, front=None, mo=(1540, 190, 74, .8), sun=None, clouds=(), fog=0.0, fogc='CFE0E0', leaves=12, wind=1.0, dx=0, dy=0, seed0=0, solar=3):
    """The street that goes on for ever. cx: the point of the street in the middle of the picture; main: numbers of the pieces that are shops. mid(c), front(c) draw in street coordinates (sidewalk at YG + 100 to 150)."""
    back4(c, t, tod, YG - (y - 540) * .25 + (0 if z > .8 else 40), cx * .8, clouds, mo, sun)
    with Look(c, cx, y, z, rot, dx, dy):
        hw = W / 2 / z + 70; i0, i1 = math.floor((cx - hw) / LOTW), math.floor((cx + hw) / LOTW)
        for i in range(i0 - 1, i1 + 2): blit(c, lot4(i % 24, tod, i in main), i * LOTW - 280, 0)
        with light_(tod):
            if solar: [solar4(c, i * LOTW + q, YG + 66, .8, t) for i in range(i0, i1 + 1) if i not in main for q in (232, 360)]
            if mid: mid(c)
            if front: front(c)
    if fog: haze4(c, t, 780, 170, fogc, fog)
    if leaves:
        with light_(tod): leaves4(c, t, leaves, wind)

# ---------------- what one sees from INSIDE a house ----------------
NEAR = YG + 474      # where people stand who are on this side of the street, at the end of the lawn; they are one and a half times as big as the ones in yard()
def near4(tod, w=1280, h=760):
    """This side of the street from the inside: sidewalk, then lawn. A strip that repeats every 1280, to blit at YG + 330."""
    def draw(c):
        R = random.Random(77)
        with light_(tod):
            ink = inkk(); c.rectangle(0, 0, w, 24); fillc(c, Q('9A94A4')); c.rectangle(0, 24, w, 78); fillc(c, Q('C9C2C8')); [line(c, [(q, 26), (q + 20, 102)], 5, ink, .5) for q in range(100, w, 213)]; [line(c, [(0, y), (w, y)], q, ink) for y, q in ((2, 6), (24, 6), (102, 7))]
            grad(c, 0, 100, 0, h, ((0, Q('7DB552')), (.5, Q('5E9A48')), (1, Q('4A8240')))); c.rectangle(0, 105, w, h - 105); c.fill()
            for _ in range(150): x, y = R.uniform(8, w - 8), R.uniform(122, h); line(c, [(x, y), (x + R.uniform(-8, 8), y - R.uniform(13, 27))], 5, mix(Q('3F7A3C'), Q('CFE08A'), R.random() * .5), .8)
            [leaf4(c, R.uniform(20, w - 20), R.uniform(126, h), R.uniform(12, 21), R.uniform(0, 6), R.choice(LEAF), .13) for _ in range(30)]
    return once(('near4', tod), w, h, draw)
def fromhouse4(c, t, tod, cx=960, z=.95, y=810, road=None, folk=None, boxes=(), gary=None, mo=(1540, 190, 74, .8), sun=None, clouds=(), fog=0.0, fogc='CFE0E0', leaves=8, wind=1.0, solar=2):
    """What somebody sees who stands INSIDE one of the three houses and looks out: the houses across the street, the road, the sidewalk on this side, and the end of the lawn with the mailboxes. Never yard() for that: nobody sees his own house through his own window.
    road(c): people on the road (YG + 170 to 320, size about 380) or on the sidewalk (YG + 420, 450); folk(c): on the lawn (NEAR, 510). boxes: (x, name, color); name None is his own with the sun. gary: how much of the hedge is eaten, then it stands on the left with Gary in it."""
    def mid(c):
        hw = W / 2 / z + 90
        if road: road(c, 0)
        [blit(c, near4(tod), i * 1280, YG + 330) for i in range(math.floor((cx - hw) / 1280), math.floor((cx + hw) / 1280) + 1)]
        if road: road(c, 1)
        if gary is not None: zed(c, cx - 640, NEAR + 96, 590, FAM['gary'], t, 1, look=(.9, .1), seed=2, hands=((-.13, .20), (.13, .20))); hedge4(c, cx - 1300, cx - 470, NEAR + 110, 262, gary, t)
        [mbox4(c, x, NEAR - 6, 262, n, col, 0.0 if n is None else 1.0, sun=n is None) for x, n, col in boxes]
        if folk: folk(c)
    street4(c, t, tod, cx, z, y, mid=mid, mo=mo, sun=sun, clouds=clouds, fog=fog, fogc=fogc, leaves=leaves, wind=wind, solar=solar)

# ---------------- places all over town ----------------
def lawn4(c, t, tod, hz=700, mo=(1500, 200, 76, .8), sun=None, clouds=(), px=0, trees=((-40, 700, 0, 3), (1960, 760, 2, 4)), leaves=10, path=False, y1=1080):
    """A piece of park: the ground for everything that is not a street."""
    back4(c, t, tod, hz, px, clouds, mo, sun)
    with light_(tod):
        for x, s, q, sd in trees: tree4(c, x, hz + 40, s, LEAF[q], sd, t)
        s = once(('lawn4', tod, hz), W + 200, H + 100, lambda c: lawnstill(c, tod, hz)); blit(c, s, -100, 0)
        if path: c.new_path(); c.move_to(820, hz); c.curve_to(900, hz + 120, 700, hz + 240, 520, H + 20); c.line_to(1400, H + 20); c.curve_to(1220, hz + 240, 1040, hz + 120, 1100, hz); c.close_path(); fillc(c, Q('C9B49A')); c.set_source_rgb(*inkk()); c.set_line_width(7); c.stroke()
        if leaves: leaves4(c, t, leaves)
def lawnstill(c, tod, hz):
    with light_(tod): R = random.Random(9); grad(c, 0, hz, 0, H, ((0, Q('8FBF5A')), (.5, Q('62A04A')), (1, Q('3F7A3C')))); c.rectangle(0, hz, W + 200, H + 100 - hz); c.fill(); [(lambda x, v: line(c, [(x, hz + 14 + v * (H - hz)), (x + R.uniform(-6, 6), hz + 14 + v * (H - hz) - (8 + 22 * v))], 2.5 + 3 * v, mix(Q('3F7A3C'), Q('CFE08A'), R.random() * .6), .75))(R.uniform(0, W + 200), R.random()) for _ in range(230)]; [(lambda x, v: leaf4(c, x, hz + 18 + v * (H - hz), 6 + 14 * v, R.uniform(0, 6), R.choice(LEAF), .13))(R.uniform(0, W + 200), R.random()) for _ in range(60)]
def library4(c, x, y, w):
    """Eight steps, four columns, one word. x, y: foot of the steps."""
    ink = inkk(); fs = lambda q, k=9: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q(q), k, ink)); b = y - .17 * w; c.rectangle(x - .46 * w, b - .46 * w, .92 * w, .46 * w); fs('D8C8B0')
    [(win4(c, x + a * w, b - .24 * w, .09 * w, .20 * w, 0, cur='CFD8E8')) for a in (-.36, .36)]; door4(c, x, b, .17 * w, .32 * w, '7A4A3A'); [(c.rectangle(x + a * w - .030 * w, b - .42 * w, .060 * w, .42 * w), fs('F2EADC'), [line(c, [(x + a * w + q * .015 * w, b - .40 * w), (x + a * w + q * .015 * w, b - .02 * w)], 3, ink, .35) for q in (-1, 0, 1)], rr(c, x + a * w - .042 * w, b - .445 * w, .084 * w, .03 * w, 3), fs('F2EADC', 6), rr(c, x + a * w - .042 * w, b - .022 * w, .084 * w, .024 * w, 3), fs('F2EADC', 6)) for a in (-.25, -.115, .115, .25)]
    c.rectangle(x - .32 * w, b - .53 * w, .64 * w, .09 * w); fs('F2EADC'); poly(c, [(x - .37 * w, b - .53 * w), (x, b - .70 * w), (x + .37 * w, b - .53 * w)]); fs('F2EADC'); text(c, 'LIBRARY', x, b - .463 * w, .062 * w, Q('5A4A6E'), track=6); c.new_path(); c.arc(x, b - .59 * w, .036 * w, 0, 2 * math.pi); fs('8FB8E8', 6)
    for i in range(6): q = i / 5; rr(c, x - (.30 + .10 * q) * w, b + (.17 / 6) * i * w, (.60 + .20 * q) * w, .17 / 6 * w + 3, 2); fs(('E6DCCB', 'D8CCBA')[i % 2], 5)
    return b
def flagpole4(c, x, y, h, t=0.0, wind=.35):
    ink = inkk(); [(rr(c, x - w / 2, y - 24 - i * 24, w, 28, 5), fill_stroke(c, Q('C9C2C8'), 7, ink)) for i, w in enumerate((230, 160))]; line(c, [(x, y - 44), (x, y - h)], 20, ink); line(c, [(x, y - 44), (x, y - h)], 10, Q('E6ECF8')); c.new_path(); c.arc(x, y - h - 8, 13, 0, 2 * math.pi); fill_stroke(c, Q('F6C445'), 7, ink); L_, d = h * .40, h * .24
    P = [(x + 8 + L_ * i / 12 * (.55 + .45 * wind), y - h * .97 + (1 - wind) * L_ * .5 * (i / 12) ** 1.4 + 10 * math.sin(t * 2.4 - i * .7) * (i / 12)) for i in range(13)]; poly(c, P + [(a - (1 - wind) * 14 * (i / 12), b + d) for i, (a, b) in reversed(list(enumerate(P)))]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q('3F9A5A'), 8, ink); m = P[6]; picklelogo(c, m[0], m[1] + d * .52, d * .40, hat=False)
def pickle4(c, x, y, s, rot=.35, face=True, col='7AC04A', hat=False, lit=None, wave=0.0):
    """The town's mascot: a pickle. Ours, and nobody else's."""
    ink = inkk(); q = (lambda v: Q(v)) if lit is None else (lambda v: Q(v, lit)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.move_to(-.30, -.62); c.curve_to(-.18, -1.04, .22, -1.04, .32, -.60); c.curve_to(.44, -.1, .40, .40, .24, .72); c.curve_to(.10, 1.02, -.22, .98, -.30, .66); c.curve_to(-.44, .2, -.42, -.2, -.30, -.62); c.close_path(); fill_stroke(c, q(col), .10, ink)
    [(c.new_path(), c.arc(a, b, .042, 0, 2 * math.pi), fillc(c, mix(q(col), ink, .35))) for a, b in ((-.18, -.52), (.20, -.62), (.27, -.12), (-.27, .02), (-.20, .52), (.18, .48), (.02, .74), (-.02, -.82))]; line(c, [(-.17, -.62), (-.24, -.30)], .07, mix(q(col), (1, 1, 1), .45))
    if face: [(oval(c, k * .13, -.16, .045, .075), fillc(c, ink)) for k in (-1, 1)]; c.new_path(); c.arc(0, -.04, .17, math.pi * .12, math.pi * .88); c.set_source_rgb(*ink); c.set_line_width(.055); c.stroke()
    if hat: c.save(); c.translate(0, -.36); c.scale(.40, .40); hat4(c, BAND[0]); c.restore()
    c.restore()
def picklelogo(c, x, y, s, hat=True, rot=.30): pickle4(c, x, y, s, rot, hat=hat)
def pond4(c, t, tod, y=790, x0=220, x1=1700, h=190):
    ink = inkk(); oval(c, (x0 + x1) / 2, y + h * .42, (x1 - x0) / 2, h * .55); grad(c, 0, y - 20, 0, y + h, ((0, Q('8FC4D8')), (1, Q('2E6A8A')))); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(9); c.stroke(); [line(c, [(q + 20 * math.sin(t * .8 + q), y + h * v), (q + w + 20 * math.sin(t * .8 + q), y + h * v)], 5, mix(Q('8FC4D8'), (1, 1, 1), .45), .55) for q, v, w in ((460, .30, 120), (900, .22, 90), (1180, .55, 160), (640, .72, 200), (1330, .34, 80))]
    [(line(c, [(q, y + 60), (q + a, y - 60 - 40 * (i % 2))], 11, ink), line(c, [(q, y + 60), (q + a, y - 60 - 40 * (i % 2))], 5, Q('7A9A4A')), rr(c, q + a - 8, y - 104 - 40 * (i % 2), 17, 52, 8), fill_stroke(c, Q('7A4A34'), 5, ink)) for i, (q, a) in enumerate(((190, -10), (226, 14), (262, 4), (1690, 8), (1730, -12), (1764, 10)))]
def slide4(c, x, y, s, k=0.0):
    """The big slide on the playground. x, y: foot of the ladder; the slide goes down to the right."""
    ink = inkk(); top = (x + s * .12, y - s * .86); P = [(x + s * .30, y - s * .84), (x + s * .52, y - s * .74), (x + s * .84, y - s * .34), (x + s * 1.06, y - s * .12), (x + s * 1.32, y - s * .10)]
    [(line(c, [(x + a * s, y), (x + b * s, y - s * .84)], 24, ink), line(c, [(x + a * s, y), (x + b * s, y - s * .84)], 12, Q('3E8FC4'))) for a, b in ((-.06, .06), (.14, .20))]; [(line(c, [(x + (-.045 + .12 * q / 6) * s, y - s * .12 * q), (x + (.15 + .05 * q / 6) * s, y - s * .12 * q)], 17, ink), line(c, [(x + (-.045 + .12 * q / 6) * s, y - s * .12 * q), (x + (.15 + .05 * q / 6) * s, y - s * .12 * q)], 8, Q('F6C445'))) for q in range(1, 7)]
    line(c, [(x + s * .86, y - s * .30), (x + s * .86, y)], 22, ink); line(c, [(x + s * .86, y - s * .30), (x + s * .86, y)], 11, Q('3E8FC4')); line(c, bez([P[0], ((x + s * .5, y - s * .84), (x + s * .62, y - s * .60), P[2]), ((x + s * .96, y - s * .20), (x + s * 1.0, y - s * .10), P[4])]), s * .115, ink); line(c, bez([P[0], ((x + s * .5, y - s * .84), (x + s * .62, y - s * .60), P[2]), ((x + s * .96, y - s * .20), (x + s * 1.0, y - s * .10), P[4])]), s * .080, Q('E8354A')); rr(c, x + s * .02, y - s * .88, s * .30, s * .055, 5); fill_stroke(c, Q('F6C445'), 9, ink); [(line(c, [(x + a * s, y - s * .86), (x + a * s, y - s * 1.12)], 17, ink), line(c, [(x + a * s, y - s * .86), (x + a * s, y - s * 1.12)], 8, Q('3E8FC4'))) for a in (.04, .30)]
    B = bez([(x + s * .17, y - s * .905), ((x + s * .42, y - s * .92), (x + s * .62, y - s * .66), (x + s * .86, y - s * .40)), ((x + s * .97, y - s * .26), (x + s * 1.02, y - s * .17), (x + s * 1.28, y - s * .16))], 24); q = clamp(k) * (len(B) - 1); i = min(len(B) - 2, int(q)); return lerp(B[i][0], B[i + 1][0], q - i), lerp(B[i][1], B[i + 1][1], q - i)
def bench4(c, x, y, w, front=True):
    ink = inkk(); [(line(c, [(x + k * w * .42, y), (x + k * w * .42, y - w * .46)], 22, ink), line(c, [(x + k * w * .42, y), (x + k * w * .42, y - w * .46)], 11, Q('4A5A7A'))) for k in (-1, 1)]; [(rr(c, x - w * .5, y - w * h - w * .075, w, w * .075, 6), fill_stroke(c, Q('B5794E'), 7, ink)) for h in (.38, .28, .16)]
def cat4(c, x, y, s, t=0.0, look=(0, 0), blink=0.0, col='8E93A8', sit=True, z=0.0, purr=0.0):
    """Walter. He is not amused."""
    ink = inkk(); G = Q(col); D = mix(G, ink, .35); lw = s * .035; x += purr * 1.6 * math.sin(t * 60); c.new_path(); c.move_to(x + s * .34, y - s * .06); c.curve_to(x + s * .80, y - s * .02, x + s * (.86 + .04 * math.sin(t * 2)), y - s * .42, x + s * .62, y - s * (.52 + .05 * math.sin(t * 2.3))); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*ink); c.set_line_width(s * .17); c.stroke_preserve(); c.set_source_rgb(*G); c.set_line_width(s * .10); c.stroke()
    c.new_path(); c.move_to(x - s * .30, y); c.curve_to(x - s * .52, y - s * .34, x - s * .30, y - s * .62, x, y - s * .62); c.curve_to(x + s * .30, y - s * .62, x + s * .56, y - s * .34, x + s * .40, y); c.close_path(); fill_stroke(c, G, lw, ink); oval(c, x, y - s * .18, s * .20, s * .18); fillc(c, mix(G, (1, 1, 1), .45)); hx, hy = x - s * .02, y - s * .72
    for k in (-1, 1): poly(c, [(hx + k * s * .30, hy - s * .08), (hx + k * s * .31, hy - s * .44), (hx + k * s * .06, hy - s * .26)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, G, lw, ink)
    oval(c, hx, hy, s * .36, s * .29); fill_stroke(c, G, lw, ink); [line(c, [(hx + q * s * .09, hy - s * .28), (hx + q * s * .08, hy - s * .17)], s * .045, D) for q in (-1, 0, 1)]
    for k in (-1, 1):
        px, py = hx + k * s * .14 + look[0] * s * .03, hy - s * .01
        if blink > .5: line(c, [(px - s * .07, py), (px + s * .07, py)], lw, ink)
        else: oval(c, px, py, s * .085, s * .075); fill_stroke(c, Q('F2D25A', max(.75, AMB[0])), lw * .8, ink); oval(c, px + look[0] * s * .02, py + look[1] * s * .02, s * .022, s * .055); fillc(c, ink); line(c, [(px - s * .10, py - s * .055), (px + s * .10, py - s * .055)], s * .06, G); line(c, [(px - s * .095, py - s * .045 - k * s * .012), (px + s * .095, py - s * .045 + k * s * .012)], lw, ink)
        [line(c, [(hx + k * s * .17, hy + s * (.12 + .04 * j)), (hx + k * s * .46, hy + s * (.08 + .07 * j))], lw * .5, ink, .8) for j in (0, 1)]
    poly(c, [(hx - s * .035, hy + s * .08), (hx + s * .035, hy + s * .08), (hx, hy + s * .12)]); fillc(c, Q('F07AA8')); c.new_path(); c.arc(hx, hy + s * .23, s * .07, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*ink); c.set_line_width(lw * .8); c.stroke(); [(oval(c, x + k * s * .16, y - s * .02, s * .13, s * .075), fill_stroke(c, G, lw, ink)) for k in (-1, 1)]
def stand4(c, x, y, w, t=0.0, bulbs=1.0, back=True, front=True):
    """The bandstand in the park. Draw it with back, then the band, then with front."""
    ink = inkk(); fs = lambda q, k=9: (c.set_line_join(cairo.LINE_JOIN_ROUND), fill_stroke(c, Q(q), k, ink)); fl = y - .10 * w; tp = y - .56 * w
    if back: rr(c, x - .50 * w, fl, w, .10 * w, 8); fs('D8C8B0'); [line(c, [(x - .47 * w + i * w * .0785, fl + 8), (x - .47 * w + i * w * .0785, y - 6)], 4, ink, .35) for i in range(13)]; [(c.rectangle(x + a * w - .011 * w, tp, .022 * w, fl - tp), fs('F6F2E8', 7)) for a in (-.24, .24)]; line(c, [(x - .46 * w, fl - .10 * w), (x + .46 * w, fl - .10 * w)], 15, ink); line(c, [(x - .46 * w, fl - .10 * w), (x + .46 * w, fl - .10 * w)], 7, Q('F6F2E8')); rr(c, x - .13 * w, fl + .03 * w, .26 * w, .075 * w, 3); fs('E6DCCB', 6); line(c, [(x - .13 * w, fl + .065 * w), (x + .13 * w, fl + .065 * w)], 5, ink)
    if front:
        [(c.rectangle(x + a * w - .014 * w, tp, .028 * w, fl - tp + 4), fs('F6F2E8', 8)) for a in (-.46, .46)]; poly(c, [(x - .56 * w, tp + .01 * w), (x - .13 * w, tp - .24 * w), (x + .13 * w, tp - .24 * w), (x + .56 * w, tp + .01 * w)]); fs('3F9A5A'); [line(c, [(x + a * w, tp - .235 * w), (x + b * w, tp + .005 * w)], 5, ink, .5) for a, b in ((-.07, -.30), (0, 0), (.07, .30))]; rr(c, x - .57 * w, tp - .005 * w, 1.14 * w, .038 * w, 8); fs('F6F2E8'); poly(c, [(x - .10 * w, tp - .235 * w), (x - .07 * w, tp - .32 * w), (x + .07 * w, tp - .32 * w), (x + .10 * w, tp - .235 * w)]); fs('F6F2E8'); poly(c, [(x - .10 * w, tp - .315 * w), (x, tp - .40 * w), (x + .10 * w, tp - .315 * w)]); fs('3F9A5A'); picklelogo(c, x, tp - .115 * w, .075 * w)
        for i in range(15):
            v = i / 14; bx = lerp(x - .53 * w, x + .53 * w, v); by = tp + .045 * w + .035 * w * math.sin(math.pi * ((v * 4) % 1)); on = bulbs * (.75 + .25 * math.sin(t * 2.4 + i * 1.9)); glow(c, bx, by, 60, rgb('FFD27A'), .6 * on); c.new_path(); c.arc(bx, by, 9, 0, 2 * math.pi); fill_stroke(c, mix(Q('8A8AA0'), rgb(('FFE08A', 'FF9A7A', '9BE8C0')[i % 3]), on), 4, ink)
    return fl
