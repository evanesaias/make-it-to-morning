"""Set pieces for Night 19: a bedroom at night with a fire behind the door (the door shut, open, and the line of light under it), a layer of smoke that comes down from the top of the picture and swallows the clock, a hot knob,
the floor seen from the floor, a hallway in flames cut open next to the room, a plan of the room with two ways out, a ladder that lives under the bed, a wooden house by night and at sunrise, a mailbox, a fire engine from the side,
and the bedroom door on the lawn: one side as good as new, the other burned black except for two hands."""
from assets import *
from assets_moose import path, flip_x, rrect_, mt, mink
from assets_ice import lgrad, soft, sun_, rays
from assets_ski import cross_, tick_, shake

WALL19, WALL19D, FLOOR19, TRIM19 = '2E3C78', '1C2656', '4A3550', '7C8CC8'
FIRE19 = ('FF4A2A', 'FF8A2E', 'FFC23D', 'FFF0B0')
_f19 = {}
def flick19(t, s=0.0): return .86 + .08 * math.sin(t * 9.7 + s) + .05 * math.sin(t * 17.9 + 2 * s) + .04 * math.sin(t * 33.1 + s)

# ---------------- fire and smoke ----------------
def flames19(c, x0, x1, y, h, t, n=9, seed=1, a=1.0, lean=0.0, cols=FIRE19, gap=None):
    """A row of flames that stands on y. h: their height. gap(x): 0..1, how much of the height is left at x."""
    for j, col in enumerate(cols[:4]):
        k = (1.0, .78, .54, .30)[j]; P = [(x0 - 40, y + 60)]; m = n * 6
        for i in range(m + 1):
            u = i / m; x = lerp(x0, x1, u); w = u * n; f = w % 1; b = int(w); R = random.Random(seed * 31 + b * 7 + j); hh = h * k * (.62 + .38 * R.random()) * (1 + .16 * math.sin(t * (7 + 3 * R.random()) + b * 1.9 + j)) * (gap(x) if gap else 1); tip = .5 + .16 * math.sin(t * 6 + b * 2.3 + j); q = (f / tip if f < tip else (1 - f) / (1 - tip)); P.append((x + lean * hh * q + 10 * math.sin(t * 8 + i), y - hh * (.16 + .84 * q ** 1.35)))
        P.append((x1 + 40, y + 60)); c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fillc(c, col, a)
def sparks19(c, t, x0, x1, y0, y1, n=26, seed=3, a=1.0):
    R = random.Random(seed)
    for i in range(n): v = (t * R.uniform(.25, .7) + R.random()) % 1; x = lerp(x0, x1, R.random()) + 40 * math.sin(t * 2 + i); y = lerp(y0, y1, v); r = R.uniform(3, 8) * (1 - .5 * v); glow(c, x, y, r * 4, rgb('FF8A2E'), .6 * a * (1 - v)); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fillc(c, 'FFE08A', a * (1 - v))
def smoke19(c, t, y, warm=0.0, wx=200, seed=4, hi='6A5A70', lo='1C1526', a=1.0):
    """Smoke fills a room from the top. Everything over y is gone, the clock too. warm: fire light on its belly, near x = wx."""
    if y < -150: return
    R = random.Random(seed); lgrad(c, 0, y - 700, 0, y + 20, ((0, '0D0914', a), (.6, lo, a), (1, '372C40', a))); c.rectangle(-80, -400, W + 160, y + 400); c.fill()
    for row, (dy, r0, r1, sp, q) in enumerate(((-96, 110, 170, 34, .34), (-44, 90, 140, -46, .62), (0, 62, 112, 58, 1.0))):
        B = []
        for i in range(13): r = R.uniform(r0, r1); x = ((i * 106 + R.uniform(-30, 30) + t * sp) % 1380) - 150; yy = y + dy + 16 * math.sin(t * 1.7 + i * 1.3 + row) - r * .55; B.append((x, yy, r * (1 + .06 * math.sin(t * 2.3 + i))))
        c.new_path(); [(c.new_sub_path(), c.arc(x, yy, r + 8, 0, 2 * math.pi)) for x, yy, r in B]; c.set_source_rgba(*rgb('0E0916'), .85 * a); c.fill()
        for x, yy, r in B: base = mix(rgb(lo), rgb(hi), .30 + .45 * q); top = mix(base, rgb(lo), .55); lit = mix(base, rgb('FF8A3D'), .62 * warm * math.exp(-((x - wx) / 330) ** 2) * q); g = cairo.LinearGradient(0, yy - r, 0, yy + r); g.add_color_stop_rgba(0, *rgb(lo), a); g.add_color_stop_rgba(.45, *top, a); g.add_color_stop_rgba(1, *lit, a); c.set_source(g); c.new_path(); c.arc(x, yy, r, 0, 2 * math.pi); c.fill()
    for i in range(6): x = ((i * 217 + t * 70) % 1300) - 100; puff(c, x, y + 34 + 14 * math.sin(t * 2 + i), 30 + 10 * (i % 3), rgb('5A4C60'), .30 * a)
def wisps19(c, x, y, t, n=7, s=1.0, a=.6, seed=2, up=1.0, col='7A6A80'):
    """Smoke that finds its way through a crack."""
    R = random.Random(seed)
    for i in range(n): v = (t * .32 + i / n) % 1; puff(c, x + (R.uniform(-30, 30) + 70 * math.sin(v * 4 + i)) * s * v, y - 330 * v * s * up, (16 + 58 * v) * s, rgb(col), a * (1 - v) * min(1, v * 6))
def underlight19(c, x0, x1, y, t, h=17, feet=True, reach=420, a=1.0, fx=(.36, .66), fw=.12, spread=.9):
    """The line of light under a shut door, and what it throws across the floor. feet: two places where there is no light."""
    k = flick19(t) * a; cx = (x0 + x1) / 2; F = [(lerp(x0, x1, q - fw / 2), lerp(x0, x1, q + fw / 2)) for q in fx] if feet else []; X = [x0] + [v for f in F for v in f] + [x1]; seg = [(X[i], X[i + 1]) for i in range(0, len(X), 2)]
    glow(c, cx, y, (x1 - x0) * .95, rgb('FF7A2E'), .55 * k)
    for a0, a1 in seg:
        S = lambda x: cx + (x - cx) * (1 + spread); lgrad(c, 0, y, 0, y + reach, ((0, rgb('FF9A3D'), .85 * k), (.35, rgb('FF7A2E'), .42 * k), (1, rgb('FF6A2E'), 0))); poly(c, [(a0, y), (a1, y), (S(a1), y + reach), (S(a0), y + reach)]); c.fill()
    c.rectangle(x0, y - h, x1 - x0, h); fillc(c, '120A14'); [(c.rectangle(a0, y - h, a1 - a0, h), fillc(c, mix(rgb('FF8A2E'), rgb('FFF0B0'), .55 * k), a)) for a0, a1 in seg]

# ---------------- the door ----------------
def sign19(c, x, y, s, rot=0.0, lit=1.0):
    """GOOD NIGHT, in felt letters. x, y: its middle; s: width."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(-.30, -.20), (0, -.40), (.30, -.20)], .028, ink); c.new_path(); c.arc(0, -.40, .03, 0, 2 * math.pi); fillc(c, ink); rrect_(c, -.5, -.22, 1.0, .50, .07, q('5B4FB0'), .035, ink); text(c, 'GOOD', -.10, .015, .20, q(PAPER)); text(c, 'NIGHT', .02, .205, .20, q('FFE08A')); c.new_path(); c.arc(.33, -.075, .085, 0, 2 * math.pi); fillc(c, q('FFE08A')); c.new_path(); c.arc(.365, -.10, .075, 0, 2 * math.pi); fillc(c, q('5B4FB0')); c.restore()
STARS19 = ((.18, .10, .040, .2), (.80, .16, .052, -.3), (.62, .075, .030, .6), (.86, .40, .034, .1), (.13, .36, .036, -.2), (.30, .55, .028, .5), (.74, .66, .036, 0), (.18, .82, .044, .3), (.60, .90, .030, -.4), (.86, .84, .036, .2))
def star19(c, x, y, r, rot=0.0, col='C8FFB0', a=1.0): c.new_path(); [c.line_to(x + math.cos(rot - math.pi / 2 + i * math.pi / 5) * r * (1 if i % 2 == 0 else .46), y + math.sin(rot - math.pi / 2 + i * math.pi / 5) * r * (1 if i % 2 == 0 else .46)) for i in range(10)]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fillc(c, col, a)
def doorface19(c, w, h, lit=1.0, sign=True, knob=1, stars=1.0, hot=0.0):
    """His side of the door, drawn from 0,0 (top left) to w, h: white, two panels, stars that glow in the dark, and the sign. knob: 1 on the right, -1 on the left."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = w * .032; rrect_(c, 0, 0, w, h, w * .012, q('F4EEE2'), lw, ink)
    for y0, y1 in ((.07, .44), (.56, .93)): rrect_(c, w * .13, h * y0, w * .74, h * (y1 - y0), w * .02, q('E4DACB'), lw * .55, mix(ink, q('F4EEE2'), .35)); rrect_(c, w * .19, h * y0 + w * .06, w * .62, h * (y1 - y0) - w * .12, w * .015, q('F4EEE2'), lw * .42, mix(ink, q('F4EEE2'), .5))
    [star19(c, w * a, h * b, w * r, z, mix(q('D8F0A8'), rgb('C8FFB0'), stars)) for a, b, r, z in STARS19]
    if sign: sign19(c, w * .50, h * .275, w * .56, -.02, lit)
    kx = w * (.90 if knob > 0 else .10); knob19(c, kx, h * .53, w * .060, lit, hot)
def knob19(c, x, y, r, lit=1.0, hot=0.0, t=0.0):
    """Round brass knob on its plate. hot: how much it glows."""
    q = lambda v: mt(v, lit); ink = mink(lit); G = mix(q('E9B44C'), rgb('FF5A2A'), .75 * hot); rrect_(c, x - r * .78, y - r * 1.9, r * 1.56, r * 3.9, r * .5, mix(q('C98F3A'), rgb('FF6A3A'), .45 * hot), r * .22, ink)
    if hot > .02: glow(c, x, y, r * 5.2, rgb('FF6A2A'), .75 * hot); glow(c, x, y, r * 2.2, rgb('FFB04A'), .6 * hot)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, G, r * .24, ink); c.new_path(); c.arc(x, y, r * .62, 0, 2 * math.pi); c.set_source_rgba(*ink, .35); c.set_line_width(r * .10); c.stroke(); oval(c, x - r * .34, y - r * .36, r * .26, r * .17, -.7); fillc(c, (1, 1, 1), .75)
def frame19(c, x, y, w, h, lit=1.0):
    """The wooden frame around it. x, y: top left of the door."""
    q = lambda v: mt(v, lit); ink = mink(lit); b = w * .13; path(c, ('M', x - b, y + h), ('L', x - b, y - b), ('L', x + w + b, y - b), ('L', x + w + b, y + h), ('L', x + w, y + h), ('L', x + w, y), ('L', x, y), ('L', x, y + h), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('B9C2E8'), w * .030, ink)
def shutdoor19(c, x, y, w, h, t, lit=.55, fire=1.0, feet=True, hot=0.0, reach=430, smoke_=1.0, crack=1.0):
    """The door in the wall, shut, with a fire on the other side: light in every crack. x, y: top left; the floor is at y + h."""
    k = flick19(t) * fire; frame19(c, x, y, w, h, lit); c.save(); c.translate(x, y); doorface19(c, w, h, lit, hot=hot); c.restore()
    if fire > .02:
        for P, z in (([(x + 4, y + 6), (x + w - 4, y + 6)], 9), ([(x + 5, y), (x + 5, y + h)], 6), ([(x + w - 5, y), (x + w - 5, y + h)], 10)): line(c, P, z * 3.4, rgb('FF7A2E'), .30 * k * crack); line(c, P, z, rgb('FFB04A'), .95 * k * crack)
        glow(c, x + w - 5, y + h * .53, w * .5, rgb('FF7A2E'), .35 * k)
        if smoke_ > .02: [wisps19(c, x + w * u, y - 4, t + i * .7, 5, .8, .55 * smoke_, i + 2) for i, u in enumerate((.12, .5, .88))]
        underlight19(c, x + 6, x + w - 6, y + h, t, w * .050, feet, reach, fire)

# ---------------- the room ----------------
def room19(c, t=0.0, lit=.5, dx=0.0, door='shut', fire=1.0, bed=True, him=None, win=True, feet=True, alarm=0.0, hot=0.0, floor=1180, things=True, wind=0.0, reach=430):
    """The whole bedroom, 1900 wide: the door on the left, the bed, the window on the right. dx: how far the camera has gone to the right. him(c): drawn in the bed, under the blanket."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(-dx, 0); c.rectangle(-300, -300, 2600, floor + 300); lgrad(c, 0, 0, 0, floor, ((0, q(WALL19D), 1), (1, q(WALL19), 1))); c.fill()
    for i in range(24): X = -260 + i * 104; c.rectangle(X, -300, 40, floor + 300); fillc(c, q('3A4A8C'), .40)
    c.rectangle(-300, floor, 2600, 1200); lgrad(c, 0, floor, 0, H, ((0, q('6E4C5C'), 1), (.4, q(FLOOR19), 1), (1, q('241A34'), 1))); c.fill(); [line(c, [(950 + (X - 950) * .8, floor), (950 + (X - 950) * 2.3, H + 60)], 6, ink, .35) for X in range(-1500, 3400, 190)]
    rrect_(c, -320, floor - 40, 2640, 44, 4, q('B9C2E8'), 10, ink)
    X, Y, w, h = 130, 520, 350, floor - 520
    if door == 'shut': shutdoor19(c, X, Y, w, h, t, lit + .12, fire, feet, hot, reach)
    elif door == 'open':
        c.rectangle(X, Y, w, h); lgrad(c, 0, Y, 0, Y + h, ((0, q('101430'), 1), (1, q('1E2450'), 1))); c.fill(); rrect_(c, X + w * .34, Y + h * .22, w * .30, h * .26, 6, q('3A4A8C'), 8, ink); line(c, [(X, Y + h - 24), (X + w, Y + h - 24)], 8, ink, .5); frame19(c, X, Y, w, h, lit + .12); c.save(); c.translate(X, Y); c.transform(cairo.Matrix(-.46, -.075, 0, 1, 0, 0)); doorface19(c, w, h, lit + .12, knob=1); c.restore()
    if win:      # the window, with the night in it
        wx, wy, ww, wh = 1330, 480, 400, 460; rrect_(c, wx - 26, wy - 26, ww + 52, wh + 52, 14, q('B9C2E8'), 13, ink); c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); lgrad(c, 0, wy, 0, wy + wh, ((0, '0A1440', 1), (1, '2E57A8', 1))); c.paint(); R = random.Random(5); [(c.new_path(), c.arc(R.uniform(wx, wx + ww), R.uniform(wy, wy + wh * .7), R.uniform(1.6, 4), 0, 2 * math.pi), fillc(c, (1, 1, 1), .85)) for _ in range(26)]; [line(c, P, z, rgb('0C1230')) for P, z in (([(wx + ww + 20, wy + 330), (wx + 270, wy + 250), (wx + 120, wy + 170)], 20), ([(wx + 270, wy + 250), (wx + 200, wy + 330)], 12), ([(wx + 200, wy + 212), (wx + 170, wy + 110)], 10))]; c.restore(); c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*ink); c.set_line_width(12); c.stroke(); line(c, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], 20, ink); line(c, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], 9, q('B9C2E8')); rrect_(c, wx - 50, wy + wh + 14, ww + 100, 34, 8, q('B9C2E8'), 12, ink)
        for k in (-1, 1): x0 = wx + ww / 2 + k * (ww / 2 + 56); path(c, ('M', x0, wy - 66), ('L', x0 - k * 150, wy - 66), ('C', x0 - k * 130, wy + 150, x0 - k * (90 + 30 * wind), wy + 320, x0 - k * (20 + 60 * wind), wy + wh + 60), ('L', x0 + k * 14, wy + wh + 60), 'Z'); fill_stroke(c, q('C2476A'), 13, ink)
        line(c, [(wx - 90, wy - 66), (wx + ww + 90, wy - 66)], 26, ink); line(c, [(wx - 90, wy - 66), (wx + ww + 90, wy - 66)], 13, q('E9B44C'))
    if things:      # a poster, a desk with a laptop, a night table with a lamp and a clock
        rrect_(c, 610, 560, 210, 280, 8, q('F4EEE2'), 11, ink); c.save(); c.rectangle(622, 572, 186, 256); c.clip(); lgrad(c, 0, 572, 0, 828, ((0, q('FF9A5A'), 1), (1, q('FFE08A'), 1))); c.paint(); c.new_path(); c.arc(715, 742, 62, 0, 2 * math.pi); fillc(c, q('FFF6D0')); poly(c, [(600, 840), (690, 730), (760, 800), (800, 750), (860, 840)]); fillc(c, q('7A4C94')); c.restore()
    if bed: bed19(c, 1010, floor + 60, 560, lit + .08, t, him)
    if alarm: alarm19(c, 760, 372, 74, t, alarm)
    c.restore()
def bed19(c, x, y, s, lit=.6, t=0.0, him=None, box=True, up=0.0):
    """His bed from the foot end. x, y: the middle of its foot on the floor; s: width."""
    q = lambda v: mt(v, lit); ink = mink(lit); lw = s * .024
    if box: c.rectangle(x - s * .5, y - s * .20, s, s * .19); fillc(c, q('140E22')); rrect_(c, x - s * .26, y - s * .135, s * .52, s * .125, s * .012, q('D8353B'), lw * .8, ink); text(c, 'LADDER', x, y - s * .046, s * .078, q(PAPER), track=2)
    rrect_(c, x - s * .54, y - s * .98, s * 1.08, s * .62, s * .10, q('9A5E48'), lw, ink); rrect_(c, x - s * .30, y - s * .80, s * .60, s * .24, s * .09, q('F4EEE2'), lw, ink)
    if him: him(c)
    path(c, ('M', x - s * .53, y - s * .20), ('L', x - s * .51, y - s * .50), ('C', x - s * .46, y - s * .62, x - s * .2, y - s * .60, x, y - s * .60), ('C', x + s * .2, y - s * .60, x + s * .46, y - s * .62, x + s * .51, y - s * .50), ('L', x + s * .53, y - s * .20), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, q('4B6FD8'), lw, ink); c.save(); c.clip() if False else None; [line(c, [(x + s * (-.50 + .2 * i), y - s * .57), (x + s * (-.52 + .208 * i), y - s * .21)], s * .030, q('6C8DEB'), .75) for i in range(6)]; c.restore(); line(c, [(x - s * .50, y - s * .50), (x + s * .50, y - s * .50)], s * .055, ink); line(c, [(x - s * .50, y - s * .50), (x + s * .50, y - s * .50)], s * .032, q('F4EEE2'))
    rrect_(c, x - s * .56, y - s * .30, s * 1.12, s * .12, s * .03, q('9A5E48'), lw, ink); [rrect_(c, x + k * s * .50 - s * .04, y - s * .20, s * .08, s * .20, s * .01, q('7C4938'), lw * .8, ink) for k in (-1, 1)]
def alarm19(c, x, y, r, t, on=1.0):
    """The smoke alarm. It is right."""
    b = 1 if beep19(t) else 0; glow(c, x, y, r * (4.6 if b else 2.0), rgb('FF3B3B'), (.75 if b else .18) * on); oval(c, x, y + r * .12, r * 1.04, r * .52); fillc(c, INK); oval(c, x, y, r, r * .48); fill_stroke(c, rgb('EFEAF2'), r * .10); oval(c, x, y + r * .02, r * .62, r * .27); c.set_source_rgba(*INK, .30); c.set_line_width(r * .06); c.stroke(); c.new_path(); c.arc(x + r * .36, y + r * .18, r * .11, 0, 2 * math.pi); fillc(c, mix(rgb('8E1626'), rgb('FF6A5A'), b))
    if b: [(c.new_path(), c.arc(x, y, r * (1.35 + .42 * i), a0 - .42, a0 + .42), c.set_source_rgba(1, .42, .38, .85 - .25 * i), c.set_line_width(r * .12), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for i in range(3) for a0 in (.35, math.pi - .35)]
PER19, ON19 = 2.12, (0, .46, .92)
def beep19(t, t0=0.0):
    """Three beeps and a pause, the way real ones do it, a little faster. The sound uses the same two numbers."""
    v = (t - t0) % PER19; return any(q <= v < q + .26 for q in ON19)

# ---------------- him, in his pyjamas ----------------
def pj19(c, x, y, r, t=0.0, hands=None, bends=(1, -1), front=(True, True), soot=0.0, lit=1.0, **face):
    """Waist up. Teal, with small moons on it."""
    face.setdefault('halo', False); H_ = hands or ((-1.0, 3.2), (1.0, 3.2)); bust(c, x, y, r, t, hands=tuple(h if h and not front[i] else None for i, h in enumerate(H_)), bends=bends, front=(False, False), pack=False, **face)
    for i, (dx, dy) in enumerate(((-.62, 1.72), (.60, 1.95), (-.38, 2.45), (.78, 2.80), (-.80, 3.10), (.36, 3.35), (-.42, 3.9), (.74, 4.2), (-.82, 4.7), (.34, 4.9))): X, Y = x + dx * r, y + dy * r; c.new_path(); c.arc(X, Y, r * .105, 0, 2 * math.pi); fillc(c, 'FFE08A'); c.new_path(); c.arc(X + r * .055, Y - r * .03, r * .085, 0, 2 * math.pi); fillc(c, TEAL)
    for k in (-1, 1): path(c, ('M', x, y + r * 1.34), ('L', x + k * r * .60, y + r * 1.02), ('L', x + k * r * .66, y + r * 1.44), ('L', x + k * r * .20, y + r * 1.66), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(TEAL, (1, 1, 1), .22), r * .085)
    head(c, x, y, r, **face)
    if soot > .02: [soft(c, x + dx * r, y + dy * r, a * r, a * r * .7, (.10, .08, .12), .55 * soot) for dx, dy, a in ((-.52, .46, .34), (.40, -.28, .30), (.60, .60, .26))]
    a = ((x - r * .82, y + r * 1.75), (x + r * .82, y + r * 1.75)); [sleeve(c, a[i], (x + h[0] * r, y + h[1] * r), r, bends[i]) for i, h in enumerate(H_) if h and front[i]]
def backhand19(c, x, y, s, rot=0.0):
    """The back of his mitten, close. x, y: where the knuckles are."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(0, .62), (.10, 2.6)], .86, INK); line(c, [(0, .62), (.10, 2.6)], .66, TEAL); rrect_(c, -.46, .50, .92, .30, .10, PAPER, .075); rr(c, -.44, -.42, .88, 1.0, .40); fill_stroke(c, EMBER, .085); rr(c, .26, .02, .40, .30, .15); fill_stroke(c, EMBER, .080); c.rectangle(.22, .06, .16, .22); fillc(c, EMBER); [line(c, [(-.22 + .22 * i, -.24), (-.22 + .22 * i, .02)], .045, mix(EMBER, INK, .45)) for i in range(3)]; c.restore()

# ---------------- the house ----------------
P19 = {
 'night': dict(sky=('050A26', '0E1C52', '27468E', '4A6CB4'), g=('2F5A6A', '16344C', '0B1C34'), far='15285C', star=1.0, wall='7E8CC4', wd='55629C', roof='2B2F5C', trim='C9D2F0', path='6A7CB0', bush='1E4A52'),
 'dawn':  dict(sky=('5063BC', 'CB7DB2', 'FFA07A', 'FFE6A8'), g=('A8C878', '6FA06C', '4A6E62'), far='9A6AA0', star=0.0, wall='F6E3CE', wd='D9B9A8', roof='7A5A84', trim='FFF8EE', path='E9C8B4', bush='6E9A62'),
}
def lawn19(tod='night', w=1500, h=2300, hz=1150, seed=19):
    """Sky, the trees of the neighbours, a lawn with a path. Blit at (-210, -190): the horizon is then at 960."""
    if tod in _f19: return _f19[tod]
    P = P19[tod]; s, c = surface(w, h); R = random.Random(seed); n = len(P['sky']); vgrad(c, [(i / (n - 1), q) for i, q in enumerate(P['sky'])], 0, hz, w, h); [(c.new_path(), c.arc(R.uniform(0, w), R.uniform(0, hz - 300), R.uniform(1.2, 3.2), 0, 2 * math.pi), fillc(c, (1, 1, 1), R.uniform(.3, 1))) for _ in range(int(150 * P['star']))]
    for i in range(26): x = i * w / 25 + R.uniform(-20, 20); q = R.uniform(70, 170); oval(c, x, hz - q * .3, q * .9, q); fillc(c, mix(rgb(P['far']), rgb(P['sky'][-1]), R.uniform(.05, .3)))
    c.rectangle(0, hz, w, h); lgrad(c, 0, hz, 0, h, ((0, P['g'][0], 1), (.35, P['g'][1], 1), (1, P['g'][2], 1))); c.fill()
    for i in range(210): v = R.random() ** 1.3; y = hz + 14 + (h - hz) * v; x = R.uniform(0, w); q = 8 + 24 * v; line(c, [(x - q * .3, y - q), (x, y), (x + q * .3, y - q * .9)], 2 + 3 * v, mix(rgb(P['g'][0]), (1, 1, .8), .12), .55)
    _f19[tod] = s; return s
def ground19(c, tod='night', dx=-210, dy=-190, t=0.0, sun=None):
    c.set_source_surface(lawn19(tod), dx, dy); p = c.get_source(); p.set_extend(cairo.EXTEND_PAD); c.paint()
    if sun: x, y, r, k = sun; c.save(); c.rectangle(-300, -300, W + 600, 960 + 300 + dy + 190); c.clip(); rays(c, x, y, t * .5, .28 * k, 18); sun_(c, x, y, r, t, k); c.restore()
def house19(c, x, y, s, t=0.0, tod='night', fire=1.0, burnt=0.0, ladder=0.0, light=0.0, who=None, smoke_=1.0, shape=0.0, door=True):
    """Two floors: the hallway window is upstairs on the left, his window upstairs on the right. x, y: the ground under the front door; s: width. fire: how much there is behind the left one. who(c, x, y): somebody at his window. shape: something stands in the light."""
    P = P19[tod]; k = s / 1000; c.save(); c.translate(x, y); c.scale(k, k); lw = 14; q = rgb; c.set_line_join(cairo.LINE_JOIN_ROUND); f = flick19(t) * fire
    if smoke_ > .02: [puff(c, -230 + 50 * math.sin(v * 5 + i) - 60 * v, -1010 - 620 * v, 60 + 190 * v, q('2A2238') if tod == 'night' else q('B9A4B4'), .55 * smoke_ * (1 - v) * min(1, v * 7)) for i in range(9) for v in [(t * .16 + i / 9) % 1]]
    rrect_(c, 210, -1130, 110, 260, 8, q('A84C52') if tod == 'dawn' else q('5A3A5E'), lw); path(c, ('M', -470, -800), ('L', -380, -1040), ('L', 380, -1040), ('L', 470, -800), 'Z'); fill_stroke(c, q(P['roof']), lw); [line(c, [(-440 + 14 * i, -830 - 42 * i), (440 - 14 * i, -830 - 42 * i)], 5, INK, .30) for i in range(5)]
    rrect_(c, -420, -800, 840, 800, 6, q(P['wall']), lw); [line(c, [(-412, -770 + 46 * i), (412, -770 + 46 * i)], 5, q(P['wd']), .8) for i in range(17)]; rrect_(c, -440, -424, 880, 26, 4, q(P['trim']), lw * .7)
    if burnt > .02: [soft(c, -205 + dx, -700 + dy, a, b, (.08, .05, .09), .85 * burnt) for dx, dy, a, b in ((0, -60, 170, 190), (20, -230, 130, 190), (-70, -160, 100, 160), (60, 60, 120, 90))]
    def window(wx, wy, ww, wh, glass, lite=0.0):
        rrect_(c, wx - ww / 2 - 16, wy - 16, ww + 32, wh + 32, 6, q(P['trim']), lw * .85); c.rectangle(wx - ww / 2, wy, ww, wh); fillc(c, glass)
        if lite > .02: glow(c, wx, wy + wh / 2, ww * 1.9, q('FF7A2E'), .7 * lite)
    dark = q('16204E') if tod == 'night' else q('5A6496')
    window(-205, -720, 190, 230, mix(dark, q('FF7A2E'), .95 * f) if burnt < .5 else q('171020'), f)
    if fire > .05: c.save(); c.rectangle(-300, -720, 190, 230); c.clip(); flames19(c, -310, -100, -480, 210, t, 4, 3); (path(c, ('M', -232, -480), ('L', -228, -600), ('C', -244, -668, -166, -668, -182, -600), ('L', -178, -480), 'Z'), fillc(c, '1A0E16', .82 * shape)) if shape > .02 else None; c.restore()
    if burnt < .5: line(c, [(-205, -720), (-205, -490)], 11, INK); line(c, [(-300, -605), (-110, -605)], 11, INK)
    c.rectangle(-300, -720, 190, 230); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
    window(205, -720, 190, 230, mix(dark, q('FFD98A'), light))
    if who: c.save(); c.rectangle(110, -720, 190, 230); c.clip(); who(c, 205, -600); c.restore()
    if ladder < .5: line(c, [(205, -720), (205, -490)], 11, INK)
    line(c, [(110, -605), (300, -605)], 11, INK); c.rectangle(110, -720, 190, 230); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
    for wx in (-250, 250): window(wx, -330, 170, 180, dark); line(c, [(wx, -330), (wx, -150)], 10, INK); line(c, [(wx - 85, -240), (wx + 85, -240)], 10, INK); c.rectangle(wx - 85, -330, 170, 180); c.set_source_rgb(*INK); c.set_line_width(lw * .8); c.stroke()
    rrect_(c, -88, -300, 176, 300, 8, q(P['trim']), lw * .85); rrect_(c, -66, -278, 132, 278, 6, q('C2476A') if tod == 'dawn' else q('7A3A66'), lw * .8); c.new_path(); c.arc(44, -140, 9, 0, 2 * math.pi); fill_stroke(c, SUN, 6); path(c, ('M', -170, -300), ('L', 0, -390), ('L', 170, -300), 'Z'); fill_stroke(c, q(P['roof']), lw); rrect_(c, -130, -16, 260, 34, 8, q(P['path']), lw * .8)
    if ladder > .02: ladder19(c, 262, -484, 470 * ladder, 62, t, .02 * math.sin(t * 3))
    for bx, b in ((-360, 92), (-300, 70), (360, 96), (420, 70)): oval(c, bx, -b * .4, b, b * .85); fill_stroke(c, q(P['bush']), lw * .8)
    c.restore()
def ladder19(c, x, y, L_, w, t=0.0, sw=0.0, lit=1.0):
    """The kind that hangs from a window sill. x, y: the top; L_: how far it has come down."""
    q = lambda v: mt(v, lit); n = max(1, int(L_ / (w * .72))); X = lambda v, k: x + k * w / 2 + sw * v
    for k in (-1, 1): line(c, [(X(0, k), y), (X(L_, k), y + L_)], w * .20, INK); line(c, [(X(0, k), y), (X(L_, k), y + L_)], w * .09, q('F4EEE2'))
    for i in range(n + 1): v = L_ * (i + .4) / (n + .8); line(c, [(X(v, -1.1), y + v), (X(v, 1.1), y + v)], w * .26, INK); line(c, [(X(v, -1.1), y + v), (X(v, 1.1), y + v)], w * .13, q('E8475F'))
def mailbox19(c, x, y, s, lit=1.0, tod='night', flag=1.0):
    """Where everybody meets. x, y: the ground; s: height."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.scale(s, s); line(c, [(0, 0), (0, -.66)], .12, ink); line(c, [(0, 0), (0, -.66)], .065, q('9A5E48')); path(c, ('M', -.34, -.62), ('L', -.34, -.86), ('C', -.34, -1.06, -.06, -1.06, -.06, -.86), ('L', -.06, -.62), 'Z'); path(c, ('M', -.32, -.62), ('L', -.32, -.84), ('C', -.32, -1.04, -.16, -1.04, -.10, -1.04), ('L', .26, -1.04), ('C', .38, -1.04, .40, -.94, .40, -.84), ('L', .40, -.62), 'Z'); fill_stroke(c, q('4B6FD8'), .040, ink); path(c, ('M', -.32, -.62), ('L', -.32, -.84), ('C', -.32, -1.08, .02, -1.08, .02, -.84), ('L', .02, -.62), 'Z'); fill_stroke(c, q('6C8DEB'), .036, ink); line(c, [(-.19, -.80), (-.11, -.80)], .04, ink); line(c, [(.20, -.84), (.20, -1.16)], .055, ink); line(c, [(.20, -.84), (.20, -1.16)], .028, q('D8353B')); rrect_(c, .18, -1.24, .17, .11, .02, q('E8475F'), .028, ink); text(c, '19', .22, -.70, .15, q(PAPER)); c.restore()
def truck19(c, x, y, s, t=0.0, lit=1.0, on=1.0, face=1):
    """Fire engine from the side. x, y: the ground under its middle; s: length."""
    q = lambda v: mt(v, lit); ink = mink(lit); c.save(); c.translate(x, y); c.scale(face * s, s); lw = .014; b = math.sin(t * 14) > 0; c.set_line_join(cairo.LINE_JOIN_ROUND); [glow(c, .36 + k * .04, -.40, .26, rgb('FF3B3B') if (b == (k > 0)) else rgb('6FB4FF'), (.75 if b == (k > 0) else .35) * on) for k in (-1, 1)]
    path(c, ('M', -.50, -.07), ('L', -.50, -.30), ('L', .22, -.30), ('L', .22, -.36), ('L', .42, -.36), ('C', .47, -.36, .49, -.28, .50, -.20), ('L', .50, -.07), 'Z'); fill_stroke(c, q('D8323F'), lw, ink); c.rectangle(-.49, -.175, .98, .030); fillc(c, q('F4EEE2')); path(c, ('M', .30, -.325), ('L', .41, -.325), ('C', .44, -.325, .455, -.27, .46, -.215), ('L', .30, -.215), 'Z'); fill_stroke(c, q('9CC8F0'), lw * .8, ink); rrect_(c, .225, -.325, .06, .11, .008, q('9CC8F0'), lw * .8, ink)
    [rrect_(c, -.46 + .165 * i, -.275, .14, .085, .008, q('C9D0EE'), lw * .7, ink) for i in range(4)]; line(c, [(-.49, -.355), (.16, -.355)], .040, ink); line(c, [(-.49, -.355), (.16, -.355)], .022, q('F4EEE2')); [line(c, [(-.46 + .07 * i, -.375), (-.46 + .07 * i, -.335)], .012, ink) for i in range(9)]; rrect_(c, .30, -.395, .12, .035, .010, mix(q('8E2338'), rgb('FF6A5A'), .9 if b else .2), lw * .7, ink)
    [(c.new_path(), c.arc(wx, -.07, .072, 0, 2 * math.pi), fill_stroke(c, q('23264A'), lw, ink), c.new_path(), c.arc(wx, -.07, .032, 0, 2 * math.pi), fill_stroke(c, q('C9D0EE'), lw * .7, ink)) for wx in (-.34, -.18, .34)]; c.restore()

# ---------------- the other side of the door ----------------
def char19(w=700, h=1500, seed=6):
    """Wood that has burned: black, cracked into scales along the grain like the back of an alligator, with ash on the edges."""
    key = ('char', w, h)
    if key in _f19: return _f19[key]
    s, c = surface(w, h); R = random.Random(seed); c.set_source_rgb(*rgb('07050A')); c.paint(); x = -14.0; c.set_line_join(cairo.LINE_JOIN_ROUND)
    while x < w + 20:
        ww = R.uniform(34, 66); y = -R.uniform(0, 110)
        while y < h + 40:
            hh = R.uniform(48, 150) * (1 if R.random() < .75 else .5); j = lambda a: R.uniform(-a, a); sk = R.uniform(-13, 13); g = R.random(); m = 4.5
            Q = [(x + m + j(3), y + m + sk), (x + ww * .5 + j(5), y + m + sk * .3 + j(7)), (x + ww - m + j(3), y + m - sk), (x + ww - m + j(4), y + hh * .5), (x + ww - m + j(3), y + hh - m + j(7)), (x + ww * .5, y + hh - m + j(9)), (x + m + j(3), y + hh - m + j(7)), (x + m + j(4), y + hh * .5)]
            poly(c, Q); col = mix(rgb('1E171F'), rgb('3B313C'), g ** 1.4); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(7); c.stroke(); line(c, [Q[7], Q[0], Q[1]], 3.4, rgb('8C7F8E'), .20 + .42 * g); poly(c, [Q[3], Q[4], Q[5], Q[6], (x + ww * .5, y + hh * .72)]); fillc(c, '0E0A12', .55); [line(c, [(x + ww * u, y + hh * .22), (x + ww * u + j(3), y + hh * .70)], 2, rgb('5A4E5C'), .35) for u in (.36, .66)]; y += hh
        x += ww
    for _ in range(330): c.new_path(); c.arc(R.uniform(0, w), R.uniform(0, h), R.uniform(1, 3.2), 0, 2 * math.pi); fillc(c, 'B9ACB8', R.uniform(.10, .45))
    _f19[key] = s; return s
FINGERS19 = ((-.150, -.13, -.222, -.560, .049, .037), (-.050, -.17, -.076, -.690, .052, .039), (.052, -.17, .068, -.660, .051, .038), (.146, -.12, .200, -.500, .045, .033))
def handpath19(c, flip=1, grow=0.0):
    """A hand laid flat on something, thumb on the right (flip=-1: on the left). About 1.15 high, the middle of the palm at 0,0. grow: a little bigger all round."""
    g = grow; c.new_path(); X = lambda v: v; c.save(); c.scale(flip, 1)      # the mirror turns the whole path round, so that every piece still runs the same way
    def cap_(x0, y0, x1, y1, r0, r1):
        x0, x1 = X(x0), X(x1); a = math.atan2(y1 - y0, x1 - x0); c.new_sub_path(); c.arc(x0, y0, r0 + g, a + math.pi / 2, a + 1.5 * math.pi); c.arc(x1, y1, r1 + g, a - math.pi / 2, a + math.pi / 2); c.close_path()
    [cap_(*f) for f in FINGERS19]; cap_(.10, .16, .335, -.070, .070, .046); c.new_sub_path(); P = [(-.205, -.13), (-.10, -.20), (.10, -.20), (.195, -.12), (.200, .10), (.150, .30), (.02, .345), (-.12, .32), (-.195, .14)]; n = len(P); P = [(X(x * (1 + g * 4)), y * (1 + g * 3)) for x, y in P]
    c.move_to((P[-1][0] + P[0][0]) / 2, (P[-1][1] + P[0][1]) / 2)
    for i in range(n): a, b = P[i], P[(i + 1) % n]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q = c.get_current_point(); c.curve_to(q[0] + (a[0] - q[0]) * .67, q[1] + (a[1] - q[1]) * .67, m[0] + (a[0] - m[0]) * .67, m[1] + (a[1] - m[1]) * .67, *m)
    c.close_path(); c.restore(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
def print19(c, x, y, s, flip=1, rot=0.0, a=1.0, col='EFE6D6', lit=1.0):
    """Where a hand lay, the paint is still white, except in the hollow of the palm and at the joints, where it did not quite touch. x, y: the palm; s: height."""
    key = ('print', int(s), flip, col)
    if key not in _f19:
        z = int(s * 1.5); q, k = surface(z, z, True); k.translate(z / 2, z * .56); k.scale(s / 1.15, s / 1.15); R = random.Random(3 + flip)
        for g, cc, al in ((.036, '4A3228', .40), (.022, '7A5440', .60), (.010, 'B08A6C', .85)): handpath19(k, flip, g); fillc(k, cc, al)
        handpath19(k, flip); fillc(k, col); k.save(); handpath19(k, flip); k.clip(); soft(k, flip * .015, .055, .135, .115, rgb('4A3A3A'), .80); soft(k, flip * -.02, .02, .10, .16, rgb('5A4640'), .40)
        for x0, y0, x1, y1, r0, r1 in FINGERS19:
            for u in (.10, .44, .74): px, py = lerp(x0, x1, u), lerp(y0, y1, u); d = math.atan2(y1 - y0, flip * (x1 - x0)); soft(k, flip * px, py, .062, .017, rgb('5A4640'), .85, d + math.pi / 2)
        soft(k, flip * .225, .04, .055, .018, rgb('5A4640'), .8, flip * .8); soft(k, 0, .36, .22, .06, rgb('5A4640'), .55); [(oval(k, R.uniform(-.34, .34), R.uniform(-.72, .36), R.uniform(.004, .014), R.uniform(.004, .012)), fillc(k, '3A2E32', R.uniform(.2, .6))) for _ in range(46)]; k.restore()
        for _ in range(34):      # here and there the fire got a little under the edge
            f = FINGERS19[R.randrange(4)]; u = R.random(); sd = R.choice((-1, 1)); px, py, r = lerp(f[0], f[2], u), lerp(f[1], f[3], u), lerp(f[4], f[5], u); z_ = R.uniform(.010, .026); soft(k, flip * (px + sd * (r + z_ * .5)), py, z_, z_ * 1.5, rgb('2A1E22'), .85)
        _f19[key] = q
    q = _f19[key]; z = q.get_width(); c.save(); c.translate(x, y); c.rotate(rot); c.set_source_surface(q, -z / 2, -z * .56); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()
def burntface19(c, w, h, t=0.0, hands=1.0, ember=.4, lit=1.0, knob=-1):
    """The hallway side, drawn from 0,0 to w, h. hands: how clear they are. The prints are high up: whoever it was stood very straight."""
    lw = w * .032; ink = INK; rr(c, 0, 0, w, h, w * .012); c.save(); c.clip(); s = char19(); c.save(); c.scale(w / 700, h / 1500); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    for y0, y1 in ((.07, .44), (.56, .93)): rr(c, w * .13, h * y0, w * .74, h * (y1 - y0), w * .02); c.set_source_rgba(0, 0, 0, .55); c.set_line_width(w * .030); c.stroke()
    if ember > .02:
        R = random.Random(8)
        for i in range(16): x, y = R.uniform(0, w), R.uniform(h * .45, h); L_ = R.uniform(.03, .10) * w; a = ember * (.4 + .6 * abs(math.sin(t * 1.6 + i))); line(c, [(x, y), (x + L_, y + R.uniform(-8, 8))], w * .008, rgb('FF7A2E'), a); glow(c, x + L_ / 2, y, w * .05, rgb('FF6A2A'), .5 * a)
    if hands > .02: [print19(c, w * (.5 + k * .225), h * .330, w * .56, -k, k * .07, hands) for k in (-1, 1)]
    c.restore(); rr(c, 0, 0, w, h, w * .012); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke(); kx = w * (.90 if knob > 0 else .10); knob19(c, kx, h * .53, w * .060, .34, 0)
def standdoor19(c, x, y, w, h, turn=0.0, t=0.0, lit=1.0, hands=1.0, ember=.3, shadow=True):
    """The door, standing on the lawn. x, y: the middle of its foot. turn: 0 his side, 1 the other side, with the edge in between."""
    a = turn * math.pi; cs = math.cos(a); th = w * .07
    if shadow: soft(c, x + 20, y + 8, w * .75, h * .035, (.08, .10, .16), .55)
    ex = th * math.sin(a); c.save(); c.translate(x, y - h)
    if abs(cs) > .03:
        c.save(); c.scale(abs(cs), 1); c.translate(-w / 2, 0); (doorface19(c, w, h, lit, stars=0) if cs > 0 else burntface19(c, w, h, t, hands, ember, lit)); c.restore()
    if ex > 2: hx = w * abs(cs) / 2; rrect_(c, hx - 2, 4, ex, h - 8, 4, rgb('D9CDBB'), w * .022, INK); z = ex * (.34 + .3 * turn); c.rectangle(hx - 2 + ex - z, 4 + w * .011, z - w * .011, h - 8 - w * .022); fillc(c, '1E1720')      # half of its edge is gone
    c.restore()
def hot19(c, x, y, s, t, a=1.0):
    """Air that shimmers over something very hot."""
    for i in range(4): X = x + (i - 1.5) * s * .42; c.new_path(); [c.line_to(X + s * .10 * math.sin(j * .7 - t * 6 + i), y - j * s * .11) for j in range(12)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .72, .36, a * .8); c.set_line_width(s * .055); c.stroke()

# ---------------- plans ----------------
def cutopen19(c, t, k=1.0, x=540, shape=.35):
    """The hallway and his room, with the shut door between them, seen from the side. k: how far the thermometers have got."""
    c.rectangle(-60, -60, W + 120, 1180 + 60); fillc(c, '1C2656'); c.rectangle(-60, -60, x + 60, 1240); lgrad(c, 0, 200, 0, 1180, ((0, '4A1A22', 1), (1, 'A83A24', 1))); c.fill(); glow(c, 220, 900, 700, rgb('FF7A2E'), .55 * flick19(t)); gap = lambda X: 1 - .72 * math.exp(-((X - (x - 120)) / 62) ** 2) * shape * 1.4 if shape else 1
    flames19(c, -60, x - 26, 1200, 640, t, 5, 6, .95, .0, gap=lambda X: max(.12, gap(X))); sparks19(c, t, 0, x - 60, 1100, 420, 22)
    if shape: path(c, ('M', x - 176, 1200), ('C', x - 176, 980, x - 190, 900, x - 160, 830), ('C', x - 150, 740, x - 84, 740, x - 80, 826), ('L', x - 74, 850), ('L', x - 18, 836), ('L', x - 18, 872), ('L', x - 76, 910), ('C', x - 76, 1000, x - 84, 1100, x - 84, 1200), 'Z'); fillc(c, '2A1018', .30 * shape)      # nothing burns right behind the door
    c.rectangle(x + 20, -60, W, 1256); lgrad(c, 0, 200, 0, 1180, ((0, WALL19D, 1), (1, WALL19, 1))); c.fill(); [(c.rectangle(x + 50 + i * 104, -60, 40, 1240), fillc(c, '3A4A8C', .40)) for i in range(6)]; c.rectangle(-60, 1190, W + 120, 900); lgrad(c, 0, 1190, 0, 1700, ((0, '6E4C5C', 1), (1, '1C1430', 1))); c.fill(); line(c, [(-60, 1190), (W + 60, 1190)], 18, INK)
    rrect_(c, x - 17, 420, 34, 770, 4, rgb('F4EEE2'), 11); c.rectangle(x - 11, 426, 9, 758); fillc(c, '1E1720'); [(c.new_path(), c.arc(x + d * 30, 830, 15, 0, 2 * math.pi), fill_stroke(c, rgb('E9B44C'), 8)) for d in (-1, 1)]; rrect_(c, x - 40, -60, 80, 482, 4, rgb('B9C2E8'), 13)
def thermo19(c, x, y, h, v, lab, col='FF4A2A', t=0.0, k=1.0):
    """A thermometer with its number. v: 0..1 how full."""
    w = h * .16; rrect_(c, x - w / 2, y - h, w, h, w / 2, PAPER, 13); c.new_path(); c.arc(x, y + w * .10, w * .95, 0, 2 * math.pi); fill_stroke(c, rgb(col), 13); rr(c, x - w * .20, y - h * .90 * v - w * .2, w * .40, h * .90 * v + w * .4, w * .2); fillc(c, col); [line(c, [(x + w * .5, y - h * (.12 + .15 * i)), (x + w * .78, y - h * (.12 + .15 * i))], 7, INK) for i in range(6)]
    if k > .04:
        with Cam(c, k, x, y - h - 74): text(c, lab, x, y - h - 40, 104, PAPER, stroke=15)
def plan19(c, t, a=0.0, b=0.0, ans=None):
    """His room from above, drawn on blue paper. a, b: how far the two arrows are; ans: seconds since the answer."""
    c.set_source_rgb(*rgb('1E3F8F')); c.paint(); [line(c, [(x, -20), (x, H + 20)], 2, (1, 1, 1), .10) for x in range(0, W + 1, 60)]; [line(c, [(-20, y), (W + 20, y)], 2, (1, 1, 1), .10) for y in range(0, H + 1, 60)]; w = rgb('E8F0FF'); L_ = lambda P, z=16, q=w, al=1.0: line(c, P, z, q, al)
    L_([(190, 440), (190, 760)]); L_([(190, 940), (190, 1160), (890, 1160), (890, 900)]); L_([(890, 680), (890, 440), (190, 440)]); L_([(876, 680), (876, 900)], 6); L_([(904, 680), (904, 900)], 6); L_([(190, 940), (190, 760)], 8, w, .35)
    rrect_(c, 330, 468, 270, 330, 20, rgb('2B55B4'), 9, w); rrect_(c, 365, 488, 200, 90, 24, rgb('1E3F8F'), 8, w); text(c, 'BED', 465, 710, 70, w, font='Patrick Hand', bold=True); text(c, 'DOOR', 300, 1118, 66, w, font='Patrick Hand', bold=True); text(c, 'WINDOW', 752, 640, 66, w, font='Patrick Hand', bold=True)
    for k, P, col in ((a, ((560, 985), (96, 850)), EMBER), (b, ((640, 985), (1000, 800)), rgb('39C46D'))):
        if k > .03: p0, p1 = P; q = (lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)); L_([p0, q], 40, INK); L_([p0, q], 25, col); an = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); [(L_([q, (q[0] - 74 * math.cos(an + e), q[1] - 74 * math.sin(an + e))], 40, INK), L_([q, (q[0] - 74 * math.cos(an + e), q[1] - 74 * math.sin(an + e))], 25, col)) for e in (-.6, .6)]; L_([p0, q], 25, col)
    from assets_ice import topdown; topdown(c, 600, 1000, 190, -.35 + .10 * math.sin(t * 4), t, .5, 1.0)
