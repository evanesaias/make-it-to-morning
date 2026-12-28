"""Long 7, shots of night five, the morning, night six and the hooks."""
from L7_base import *
from L7_a import card5, office7, harborview, pearlnight, quilt7, bed7, hand7
import rig
from assets_eye import bare34, bald34
from L7_b import arrow7, check7, cross7, FLEET7, pulse4, inkbase as inkbase7, ship_ as ship7ink
DAYL = lambda: AMB.__setitem__(slice(None), [1.0, rgb('4A2A5E'), .16])

# ---------------- night five: for once, everything goes right ----------------
def star4(c, x, y, r, a=1.0): c.new_path(); [c.line_to(x + math.sin(j * math.pi / 4) * (r if j % 2 == 0 else r * .26), y - math.cos(j * math.pi / 4) * (r if j % 2 == 0 else r * .26)) for j in range(8)]; c.close_path(); fillc(c, 'FFFBEA', a)
def five_(c, t, hz=590, amp=.8, sharp=.15, moon=(1580, 180, 62), ins=(), clouds=(), **k):
    """A clear night with a thin moon, and the road of light it lays on the water."""
    sky7(c, 'five', hz, t, clouds); w = Sea7('five', hz, amp, sharp, **k); moon7(c, *moon) if moon else None; w.draw(c, t, upto=2); shine7(c, w, moon[0], t, rgb('DDF6FF'), .40, .20, 34, 6) if moon else None; w.draw(c, t, ins, start=2); return w
def s_right(c, t, u, d):
    """The storm is over. He stretches, the bird dries his wings, and a star falls on time."""
    v = (u - .55) / .7
    with Cam(c, lin(u, d, 1.0, 1.05), 900, 600):
        five_(c, t, 600, ins=[boat_on(5, 860, 980, t, him=dict(x=-.20, s=.37, mood='happy', look=(0, -.4), hands=((-.20, -.13 + .02 * math.sin(t * 5)), (.20, -.13 + .02 * math.sin(t * 5 + 1)))), dy=-10, bird=None, front=lambda c: corm7(c, .20, -.535, .27, t, mood='happy', spread_=ease(u / .5), blink=1.0 if t % 2.4 > 2.2 else 0))])
        if 0 < v < 1: x, y = lerp(520, 1120, v), lerp(80, 300, v); line(c, [(x - 150 * (1 - v * .4), y - 55 * (1 - v * .4)), (x, y)], 6, (1, 1, .92), .85 * math.sin(math.pi * v)); star4(c, x, y, 24, math.sin(math.pi * v))
def pennant(c, x, y, L_, way, t, col=EMBER):
    """A little flag in the wind. way: -1 to the left, 1 to the right."""
    n = 14; P = [(x + way * L_ * i / n, y + 26 * abs(1 - abs(way)) * i / n * 3 + (6 + 14 * i / n) * math.sin(t * 11 - i * .55) * (i / n)) for i in range(n + 1)]; hw = lambda i: 46 * (1 - i / n) + 2; poly(c, [(p[0], p[1] - hw(i)) for i, p in enumerate(P)] + [(p[0], p[1] + hw(i)) for i, p in reversed(list(enumerate(P)))]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, Q(col), 10, inkk())
def s_wind(c, t, u, d):
    """The flag on the mast turns round, and so does everything else."""
    turn = lerp(-1, 1, ease((t - A('n5a', 13) + .10) / .55)); w = five_(c, t, 640, moon=(300, 170, 56))
    with light_('five'):
        line(c, [(930, -20), (930, 900)], 34, inkk()); line(c, [(930, -20), (930, 900)], 18, Q('C9B28A')); pennant(c, 940 if turn > 0 else 920, 200, 330, turn if abs(turn) > .12 else .12, t); bustv(c, 560, 560, 170, t, mood='happy', look=(.8, -1), blink=bl(t)); corm7(c, 1250, 884, 330, t, face=1 if turn > 0 else -1, mood='happy' if turn > .5 else 'shock', look=0); rail7(c, t, 900, coil=False)
    k1, k2 = pop(t, A('n5a', 14) - .05, .22), pop(t, A('n5a', 17) - .05, .22)
    if k1 > .02: arrow7(c, 1420, 330, 1740, 330, min(1, k1)); label7(c, 'WIND', 1560, 236, 52, k1, INK, PAPER)
    if k2 > .02: arrow7(c, 1420, 610, 1740, 610, min(1, k2), rgb('7FD0F0')); label7(c, 'TIDE', 1560, 516, 52, k2, INK, PAPER)
def s_bigger(c, t, u, d):
    """Every blink of the beam, it stands a little nearer."""
    g = ease((t - A('n5a', 24) - .1) / 2.0); hz = 610; ls = lerp(120, 430, g); lx = lerp(1130, 1200, g); an = beam(t, 358.6)
    sky7(c, 'five', hz, t); w = Sea7('five', hz, .8, .15); w.draw(c, t, upto=1)
    with light_('five'): light7(c, lx, hz + 8 + 26 * g, ls, t, 1.0)
    beam7(c, *lamp_of(lx, hz + 8 + 26 * g, ls), an, 2100, .12, .50); w.draw(c, t, start=1); shine7(c, w, lx, t, rgb('FFF0C0'), .5 + .3 * g, .20, 30, 4)
    with light_('five'): backv(c, 480, 560, 190, t, lit=.85, tilt=.05 * math.sin(t)); corm7(c, 800, 884, 330, t, face=1, mood='calm'); rail7(c, t, 900, coil=False)
def boatpin(c, P, k, s=150):
    q = path7(P, k); a, b = q[-2] if len(q) > 1 else P[0], q[-1]; top7(c, b[0], b[1], s, math.atan2(b[0] - a[0], -(b[1] - a[1]) + 1e-6), 0)
def s_drift5(c, t, u, d):
    k = .06 + .92 * ease((t - S0('n5b') - .15) / 3.1); e = ease(u / (d - .3))
    def over(c): drawn7(c, BACK7, k, 14, INKR, [30, 22]); boatpin(c, BACK7, max(.02, k)); pin7(c, HARB[0] + 20, HARB[1] - 14, 120, pop(t, A('n5b', 12) - .05), 'FFC23D', word='HOME', size=.72)
    chart7(c, t, lerp(1720, 960, e), lerp(420, 720, e), lerp(.92, 1.10, e), over=over, buoy=0)
def s_window(c, t, u, d):
    """The town at night, and in one window the light is his."""
    z = lerp(1.0, 2.0, ease((u - .2) / 1.4)); hx, hy = 330 + 1230 * .92, 700 - 300 * .92
    with Cam(c, z, lerp(960, hx - 80, ease((u - .2) / 1.4)) if False else hx - 60, hy + 60, dx=lerp(0, 960 - (hx - 60), ease((u - .2) / 1.4)), dy=lerp(0, 500 - (hy + 60), ease((u - .2) / 1.4))):
        sky7(c, 'harbor', 700, t); w = Sea7('harbor', 700, .5, .15)
        with light_('harbor', .72): harbor7(c, 330, 700, .92, t, .75, mine=1.0, boats=2)
        w.draw(c, t); [shine7(c, w, 420 + 230 * i, t, rgb('FFD27A'), .35, .16, 12, i) for i in range(6)]
        k = pop(t, A('n5b', 17) - .05, .22)
        if k > .02: hx2, hy2 = hx + 6, hy - 128; c.save(); c.translate(hx2, hy2); c.scale(k * .62, k * .62); w_ = tw('YOURS', 60) + 60; rr(c, -w_ / 2, -52, w_, 84, 26); fill_stroke(c, PAPER, 9); poly(c, [(-18, 28), (18, 28), (0, 62)]); fill_stroke(c, PAPER, 8); c.rectangle(-22, 16, 44, 14); fillc(c, PAPER); text(c, 'YOURS', 0, 12, 60, INK); c.restore()
    label7(c, 'HALF AN HOUR', 960, 800, 74, pop(t, A('n5b', 19) - .05), INK, SUN)
def toast7(c, x, y, s, rot=0.0, butter=1.0, t=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); T_ = lambda k=1.0: (c.new_path(), c.move_to(-.42 * k, .48 * k), c.line_to(-.42 * k, -.14 * k), c.curve_to(-.66 * k, -.30 * k, -.46 * k, -.56 * k, 0, -.54 * k), c.curve_to(.46 * k, -.56 * k, .66 * k, -.30 * k, .42 * k, -.14 * k), c.line_to(.42 * k, .48 * k), c.close_path()); T_(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('C07A34'), .07); T_(.84); fillc(c, 'F2C27A')
    if butter: rr(c, -.17, -.14, .32, .28, .05); fill_stroke(c, rgb('FFE98A'), .05); c.new_path(); c.move_to(-.05, .14); c.curve_to(-.06, .30, .06, .30, .05, .14); c.close_path(); fillc(c, 'FFE98A')
    c.restore()
def toaster7(c, x, y, s, t, up=0.0, face=False):
    c.save(); c.translate(x, y); c.scale(s, s); [toast7(c, k * .17, -.42 - .55 * up * (1 - .10 * (k > 0)), .40, k * .06, 0) for k in (-1, 1)]; rr(c, -.50, -.42, 1.0, .52, .14); fill_stroke(c, rgb('E8445A'), .055); rr(c, -.42, -.36, .84, .06, .03); fillc(c, INK); rr(c, .50, -.26 + .12 * (1 - up), .12, .07, .03); fill_stroke(c, INK, .02); line(c, [(-.36, -.20), (-.36, -.02)], .05, rgb('FF9AA6')); [(rr(c, k * .36 - .07, .08, .14, .07, .02), fillc(c, INK)) for k in (-1, 1)]
    if face: [(c.arc(k * .13, -.14, .035, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]; c.new_path(); c.arc(0, -.10, .08, .3, math.pi - .3); c.set_source_rgb(*INK); c.set_line_width(.03); c.stroke()
    c.restore()
def s_toast(c, t, u, d):
    """He closes his eyes, and there it is."""
    five_(c, t, 620, moon=None); up = out_back((t - A('n5b', 25)) / .22, 2.2) if t > A('n5b', 25) else 0
    with light_('five'): bustv(c, 520, 560, 190, t, mood='happy', look=(.6, -.6), tilt=.06 * math.sin(t * 2)); corm7(c, 880, 892, 300, t, mood='calm' if up < .5 else 'shock', look=0); rail7(c, t, 906, coil=False)
    k = pop(u, .02, .24)
    if k > .02:
        c.save(); c.translate(1390, 390); c.scale(k, k); [(c.arc(q, w, r_, 0, 2 * math.pi), fill_stroke(c, PAPER, 13)) for q, w, r_ in ((-535, 74, 20), (-452, 36, 34), (-210, 40, 150), (-60, -110, 170), (130, -110, 170), (240, 40, 150), (110, 130, 160), (-90, 130, 160))]; [(c.arc(q, w, r_, 0, 2 * math.pi), fillc(c, PAPER)) for q, w, r_ in ((-210, 40, 143), (-60, -110, 163), (130, -110, 163), (240, 40, 143), (110, 130, 153), (-90, 130, 153))]; glow(c, 20, 0, 260, rgb('FFD98A'), .8); toaster7(c, 20, 90, 300, t, up); [puff(c, 20 + (z - 1) * 70 + 16 * math.sin(t * 2 + z), -170 - 90 * v, 13 + 20 * v, (1, .93, .80), .8 * (1 - v)) for z in range(3) for v in (((t * .5 + z / 3) % 1),)]; c.restore()
def s_lights(c, t, u, d):
    """Eleven lights, one after the other, out of the harbor."""
    hz = 610; sky7(c, 'harbor', hz, t); w = Sea7('harbor', hz, .6, .15)
    with light_('harbor', .70): harbor7(c, -330, hz + 4, .52, t, .8, mine=1.0, boats=0, office=True)
    w.draw(c, t, upto=2); a0 = A('n5c', 4) - .3
    for i in range(11):
        x = 470 + (t - a0) * 262 - 92 * i; k = clamp((x - 470) / 60)
        if k > 0: y = 634 + 5 * i * 0 + 3 * math.sin(i * 2); s = 62 + 22 * clamp((x - 500) / 900); dot7(c, x, y + 26 * clamp((x - 500) / 1000), s, t, i, k)
    w.draw(c, t, start=3); lift = ease((t - A('n5c', 5)) / .3)
    with light_('harbor', .85): backv(c, 1500, 600, 190, t, lit=.85, tilt=-.05); corm7(c, 1190, 892, 300, t, face=-1, mood='shock' if lift > .5 else 'calm'); rail7(c, t, 906, coil=False)
def fleetrow(c, w, t, row, xs, s, ids, tod='five', k=None, face=1, look=(.8, 0), mood='smile', lamps=1.0, win=.9, sink=.05, tk=None, dy=0, blink=None):
    for x, i in zip(xs, ids):
        y, a = float7(w, row, x, t, .5)
        with light_(tod, k): fish7(c, x, y + s * sink + dy, s, t, i if i < 10 else 0, face, a, win=win, lamps=lamps, mood=mood, look=look, pearl=(i == 10), talk=(tk(i) if tk else 0), blink=blink(i) if blink else 0.0)
def s_eleven(c, t, u, d):
    """Everybody. Good Enough, Sorry Mom, Not A Yacht, and so on."""
    hz = 400; dx = -90 * u; sky7(c, 'five', hz, t); w = Sea7('five', hz, .9, .2)
    w.draw(c, t, [(3, lambda c, w: fleetrow(c, w, t, 3, [150 + 400 * j + dx * .6 for j in range(5)], 380, [0, 1, 2, 3, 4], dy=-34)), (6, lambda c, w: fleetrow(c, w, t, 6, [40 + 380 * j + dx for j in range(6)], 430, [5, 6, 7, 8, 9, 10], dy=-104))])
    num_pop(c, 11, 960, 170, 220, t - A('n5c', 16) + .05, SUN, 1.5)
def s_getyou(c, t, u, d):
    """The yellow one in front. She has brought a blanket."""
    hz = 470; sky7(c, 'five', hz, t, ((400, 150, 600, 60, 3, -20),)); w = Sea7('five', hz, 1.0, .25, 1.2); X = lin(u, d, 800, 900)
    def me(c, w):
        y, a = float7(w, 5, X, t, .5)
        with light_('five', .92):
            fish7(c, X, y + 40, 1150, t, 0, 1, a, win=1.0, lamps=1.0, mood='stern', look=(.9, 0), pearl=True, blink=bl(t)); [(rr(c, X - 440, y - 218 - 34 * j, 190, 40, 14), fsq(c, q, 9)) for j, q in enumerate(('4F8FD0', 'E8743C'))]; c.save(); c.translate(X - 205, y - 206); rr(c, -26, -92, 52, 92, 12); fsq(c, '2F8F6B', 8); rr(c, -22, -116, 44, 32, 8); fsq(c, 'E6ECF8', 8); c.restore()
        [oval(c, X + 560 + 40 * math.sin(t * 7 + i), y + 40 + 10 * i, 60 + 26 * i, 12) or fillc(c, 'F4FCFF', .75 - .15 * i) for i in range(4)]
    w.draw(c, t, [(3, lambda c, w: fleetrow(c, w, t, 3, [150 + 60 * u, 560 + 60 * u, 1500 + 60 * u, 1850 + 60 * u], 330, [0, 4, 5, 8])), (5, me)])
def s_yell(c, t, u, d):
    """On the roof, with everything he has."""
    five_(c, t, 640, moon=(240, 170, 56)); q = math.sin(t * 15); y0 = 520 - 26 * abs(math.sin(t * 7.5))
    with light_('five', .92):
        rr(c, 380, 880, 1160, 60, 20); fsq(c, NAVY, 13); c.rectangle(430, 938, 1060, 300); fsq(c, CREAM, 13); bustv(c, 900, y0, 180, t, hands=((-1.55 + .2 * q, -1.45), (1.55 + .2 * q, -1.45)), bends=(1, -1), mood='laugh', talk=.9, look=(.7, 0)); corm7(c, 1330, 884, 330, t, face=1, mood='cross', talk=abs(math.sin(t * 11)), spread_=.6 + .4 * abs(math.sin(t * 9)))
    k = pop(t, A('n5d', 1) - .05, .18); (text_(c, 'HEY!', 1430, 300, 190, k, -.08) if k > .02 else None); k = pop(t, A('n5d', 3) - .05, .18); (text_(c, 'OVER HERE!', 480, 250, 120, k, .06) if k > .02 else None)
def text_(c, s, x, y, size, k, rot=0.0, col=SUN):
    with Cam(c, max(.02, k), x, y, rot=rot): text(c, s, x, y + size * .35, size, col, stroke=size * .12)
def s_nobody(c, t, u, d):
    """What one sees from the boats: nothing. What one could see: a very small red dot that jumps."""
    hz = 430; sky7(c, 'five', hz, t); w = Sea7('five', hz, .9, .2); dx = 70 * u; j = abs(math.sin(t * 7.5))
    def tiny(c, w): y, a = float7(w, 1, 470, t, .4); light_('five', .75).__enter__(); stay7(c, 470, y + 6, 150, t, a, who=lambda c: herov(c, .19, -.55 - .05 * j, .40, hands=((-.20, -.17), (.20, -.17)), lit=.9)); DAYL()
    w.draw(c, t, [(1, tiny), (6, lambda c, w: fleetrow(c, w, t, 6, [720 + dx, 1560 + dx], 760, [8, 5], look=(.95, .1), mood='smile', dy=-112))]); k = pop(u, .15, .2) * (1 if u < 1.9 else 0)
    text(c, 'hey!', 372, 330 - 12 * j, 38, PAPER, stroke=8) if k > .02 else None
def s_know(c, t, u, d):
    """The page in her wheelhouse."""
    c.set_source_rgb(*rgb('4A3040')); c.paint(); [line(c, [(0, q), (W, q + 6)], 8, rgb('3A2434')) for q in range(60, H, 150)]; glow(c, 1500, 150, 1100, rgb('FFD27A'), .55); z = lin(u, d, 1.0, 1.08)
    with Cam(c, z, 960, 520, rot=-.03):
        rr(c, 430, 110, 1060, 720, 14); fill_stroke(c, rgb('FFF6DC'), 13); [line(c, [(470, 250 + 92 * j), (1450, 250 + 92 * j)], 4, rgb('9CC4DC')) for j in range(6)]; line(c, [(560, 120), (560, 820)], 4, rgb('E89AA0')); f = 'Patrick Hand'
        text(c, 'STAY PUT', 1000, 235, 104, INKB, font=f, bold=True); text(c, 'engine: dead', 620, 336, 84, INKB, font=f, align='l'); text(c, 'where:', 620, 430, 84, INKB, font=f, align='l'); text(c, 'BUOY 6, THE MOLARS', 600, 540, 94, INKR, font=f, align='l', bold=True); line(c, [(604, 566), (1420, 556)], 8, INKR); line(c, [(614, 584), (1410, 574)], 8, INKR); text(c, 'told him: stay put', 620, 706, 84, INKB, font=f, align='l')
        c.save(); c.translate(1330, 700); c.rotate(-.9); rr(c, -18, -150, 36, 210, 8); fill_stroke(c, SUN, 10); poly(c, [(-18, 60), (18, 60), (0, 104)]); fill_stroke(c, rgb('F4D7B0'), 8); c.restore()
# ---------------- what every child in Button Harbor learns: two pictures in crayon ----------------
def crayon(c, P, w=16, col='E8354A', seed=0, a=.80, rough=1.0):
    """A line in wax crayon: a few shaky strokes on top of each other, with holes where the paper is rough."""
    q = rgb(col) if isinstance(col, str) else col; R = random.Random(seed)
    for j in range(4): d = w * .24 * rough; c.set_dash([w * R.uniform(3.0, 7.0), w * R.uniform(.05, .22)], R.uniform(0, 50)); line(c, [(x + R.uniform(-d, d), y + R.uniform(-d, d)) for x, y in P], w * (.72 if j else .95), q, a * (.62 if j else .80))
    c.set_dash([])
def scribble(c, x, y, a, b, col, seed=0, w=17, n=11, rot=-.7):
    """An area filled by a child: a zigzag that does not quite stay inside."""
    R = random.Random(seed); P = []
    for i in range(n * 2 + 1): v = -1 + i / n; h = math.sqrt(max(0, 1 - v * v)); k = 1 if i % 2 else -1; P.append((x + a * (v + R.uniform(-.04, .04)), y + b * h * k * R.uniform(.86, 1.10)))
    crayon(c, P, w, col, seed, .85)
def kidsea(c, t, y0=560, seed=0):
    for i in range(6): crayon(c, [(x, y0 + 74 * i + 15 * math.sin(x / 62 + i * 2 + int(t * 5) % 3 * .3)) for x in range(70, W - 60, 42)], 15, ('4F8FD0', '3E70C0')[i % 2], seed + i, .75)
def kidpaper(c, t, title, by=None):
    c.set_source_rgb(*rgb('9A6A44')); c.paint(); [line(c, [(q, 0), (q, H)], 6, rgb('84563A')) for q in range(40, W, 150)]
    rr(c, 46, 34, W - 92, 980, 8); fillc(c, (0, 0, 0), .25); rr(c, 40, 24, W - 80, 980, 8); fillc(c, 'FBF7EA'); [(rr(c, q, 8, 130, 40, 4), fillc(c, 'F2E2A0', .85)) for q in (110, W - 240)]
    text(c, title, 110, 150, 84, rgb('3A4468'), font='Patrick Hand', align='l', bold=True); (text(c, by, W - 110, 150, 60, rgb('8A5AA8'), font='Patrick Hand', align='r') if by else None)
def kidboat(c, x, y, s, rot=0.0, col='FFB020', face=1, seed=3, smile=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(face, 1); poly(c, [(-s * .5, -s * .20), (s * .55, -s * .24), (s * .34, s * .12), (-s * .36, s * .12)]); fillc(c, 'FBF7EA'); scribble(c, 0, -s * .06, s * .42, s * .14, col, seed, s * .06, 9); crayon(c, [(-s * .5, -s * .20), (s * .55, -s * .24), (s * .34, s * .12), (-s * .36, s * .12), (-s * .5, -s * .20)], s * .045, '3A2A3A', seed); crayon(c, [(-s * .12, -s * .22), (-s * .12, -s * .52), (s * .18, -s * .52), (s * .18, -s * .22)], s * .042, '3A2A3A', seed + 1); c.arc(s * .03, -s * .38, s * .085, 0, 2 * math.pi); fillc(c, 'F6C9A0'); crayon(c, [(s * .03 + s * .085 * math.cos(q), -s * .38 + s * .085 * math.sin(q)) for q in [math.pi * z / 6 for z in range(13)]], s * .02, '3A2A3A', seed); [(c.arc(s * (.03 + k * .03), -s * .395, s * .012, 0, 2 * math.pi), fillc(c, INK)) for k in (-1, 1)]; line(c, [(s * .0, -s * .355), (s * .03, -s * .34), (s * .06, -s * .355)] if smile else [(s * .0, -s * .345), (s * .06, -s * .345)], s * .014, INK); c.restore()
def kidrocks(c, x, y, s, seed=0):
    for i in range(3): X = x + (i - 1) * s * .62; q = s * (.62, .80, .56)[i]; P = [(X - q * .42, y + q * .2), (X - q * .40, y - q * .5), (X - q * .20, y - q * .72), (X, y - q * .50), (X + q * .20, y - q * .72), (X + q * .40, y - q * .5), (X + q * .42, y + q * .2)]; poly(c, P); fillc(c, 'FBF7EA'); scribble(c, X, y - q * .2, q * .36, q * .40, '4A4658', seed + i, 15, 8); crayon(c, P, 15, '2A2438', seed + i)
def kidlight(c, x, y, s, on, t):
    crayon(c, [(x - s * .22, y), (x - s * .10, y - s * .62), (x + s * .10, y - s * .62), (x + s * .22, y), (x - s * .22, y)], 15, 'C0303C', 5); c.arc(x, y - s * .74, s * .13, 0, 2 * math.pi); fillc(c, 'FBF7EA'); scribble(c, x, y - s * .74, s * .13, s * .13, 'F03040', 6, 14, 5)
    for i in range(9): a = -math.pi * (.02 + i * .12); r0, r1 = s * .24, s * (.40 + .10 * (i % 2) + .10 * on); crayon(c, [(x + math.cos(a) * r0, y - s * .74 + math.sin(a) * r0), (x + math.cos(a) * r1, y - s * .74 + math.sin(a) * r1)], 13, 'F03040', 10 + i, .35 + .55 * on)
KIDS7 = [dict(skin='E0A67E', hair='8A4B2A', style='short'), dict(skin='8A5636', hair='2A1E1C', style='curls'), dict(skin='D99C78', hair='6B4A3A', style='bob', glasses=1.15), dict(skin='F2C6A4', hair='E07A2E', style='messy', freckles=True), dict(skin='F2C6A4', hair='E07A2E', style='messy', freckles=True), dict(skin='6E4630', hair='201A1E', style='tuft')]
def s_kid(c, t, u, d):
    """A long time ago, in a classroom with a view of the sea."""
    c.set_source_rgb(*rgb('E9D9A8')); c.paint(); c.rectangle(0, 640, W, 500); fillc(c, 'C99A5E'); rr(c, 330, 60, 1260, 430, 14); fill_stroke(c, rgb('2F5E52'), 26, rgb('8A5A34')); crayon(c, [(420, 400), (1500, 392)], 8, 'DCE8E0', 1, .7); text(c, 'RED LIGHT = ROCKS', 960, 210, 100, rgb('F4F8F0'), font='Patrick Hand', bold=True); [crayon(c, [(q, 400), (q + 14, 300), (q + 44, 280), (q + 60, 316), (q + 78, 280), (q + 108, 300), (q + 122, 400)], 8, 'F4F8F0', q, .8) for q in (900, 1050, 1200)]; crayon(c, [(700 + 26 * math.cos(q), 330 + 26 * math.sin(q)) for q in [math.pi * z / 6 for z in range(13)]], 9, 'FF7A7A', 3, .9); [crayon(c, [(700 + 44 * math.cos(q), 330 + 44 * math.sin(q)), (700 + 70 * math.cos(q), 330 + 70 * math.sin(q))], 8, 'FF7A7A', 4, .9) for q in [math.pi * z / 4 for z in range(8)]]
    text(c, 'A LONG TIME AGO', 1700, 120, 1, PAPER) if False else None
    for i, q in enumerate(KIDS7):
        x = 215 + 298 * i; y = 730 + 8 * math.sin(t * 5 + i * 1.3) + (10 if i % 2 else 0); r = 92; up = i in (2, 5); coat = ('3E6FC4', 'E8743C', '2F4A86', 'FFC93A', 'FFC93A', '5AA88C')[i]; torso(c, x, y, r, coat, 1.05, skin=q['skin'])
        if up: hy = y - 190 - 16 * abs(math.sin(t * 9 + i)); line(c, [(x + 74, y + 170), (x + 112, hy + 60)], 62, INK); line(c, [(x + 74, y + 170), (x + 112, hy + 60)], 40, rgb(coat)); palm7(c, x + 116, hy + 10, 78, rgb(q['skin']))
        folk(c, x, y, r, **q, mood='smile' if i in (2, 4) else 'happy', look=(0, -.8), talk=.5 + .5 * math.sin(t * 13 + i) if u > .5 else 0, extra=pencil7 if i == 2 else None)
        rr(c, x - 138, 900, 276, 200, 10); fill_stroke(c, rgb('B9784A'), 11); rr(c, x - 146, 884, 292, 40, 10); fill_stroke(c, rgb('D39A5C'), 11)
def s_see5(c, t, u, d):
    """See it: turn."""
    kidpaper(c, t, 'IF YOU SEE THE RED LIGHT', 'Pearl, age 7'); kidsea(c, t, 590); kidrocks(c, 1330, 690, 230); on = fl_kid(t); kidlight(c, 1330, 560, 250, on, t); a, b = A('n5e', 15) - .1, A('n5e', 20) + .15; k = ease((t - S0('n5e') - 2.0) / 1.7) * .52 + .48 * ease((t - b + .25) / .9); P = smooth7([(170, 760), (480, 770), (790, 760), (900, 700), (830, 600), (560, 560), (300, 575)], 10); q = path7(P, k); e = q[-1]; f = q[-2] if len(q) > 1 else P[0]; flip = e[0] < f[0]; crayon(c, q, 13, '39A85A', 8, .8) if len(q) > 2 else None; kidboat(c, e[0], e[1] - 30, 230, .04 * math.sin(t * 6), face=-1 if flip else 1); w_ = pop(t, A('n5e', 20) - .02); (text_k(c, 'TURN!', 560, 330, 150, w_, '39A85A') if w_ > .02 else None)
def fl_kid(t): return .5 + .5 * math.cos((t % 1.0) * 2 * math.pi)
def text_k(c, s, x, y, size, k, col):
    with Cam(c, max(.02, k), x, y, rot=-.05): text(c, s, x, y + size * .35, size, rgb(col), font='Patrick Hand', bold=True)
def s_nosee5(c, t, u, d):
    """Do not see it: go on."""
    kidpaper(c, t, 'IF YOU DO NOT SEE IT', 'Pearl, age 7'); kidsea(c, t, 590); k = ease((t - A('n5e', 27) + .25) / 1.5); x = lerp(300, 1130, k); (crayon(c, [(200, 790), (x - 120, 780)], 13, '39A85A', 8, .8) if x > 340 else None); kidboat(c, x, 740, 230, .04 * math.sin(t * 6)); q = pop(t, A('n5e', 23) - .05); (text_k(c, '?', 1390, 470, 330, q, 'A0A6B8') if q > .02 else None); w_ = pop(t, A('n5e', 28) - .02); (text_k(c, 'KEEP GOING!', 640, 380, 140, w_, '39A85A') if w_ > .02 else None)
def s_under(c, t, u, d):
    """Eleven boats above, six teeth below, and two feet of water between them."""
    top = 420; under7(c, t, 'ledge', top, .35, 40); P = surf7(c, t, top, 'five', hz=top - 8, amp=7)
    with light_('five', .74): floor7(c, t, 820, '3A4A5E', 3, .8); [tooth7(c, 850 + 232 * i, 852, (206, 232, 214, 236, 210, 214)[i], (372, 392, 366, 396, 378, 366)[i], t=t, seed=i + 1, kelp=.6, sway=.6) for i in range(6)]
    X = lin(u, d, 60, 300)
    for j, (dx, i) in enumerate(((330, 10), (-60, 0), (-430, 1))): y = top + 10 + 5 * math.sin(t * 1.3 + j * 2); light_('five', .92).__enter__(); fish7(c, X + dx, y, 340, t, i % 10, 1, .02 * math.sin(t * 1.4 + j), win=.95, pearl=(i == 10), look=(.9, 0), mood='smile' if i != 10 else 'stern'); DAYL()
    line(c, P, 8, rgb('E8FBFF'), .9); k = pop(t, A('n5f', 4) - .08)
    if k > .02:
        x = 1314; [line(c, [(x - 46, yy), (x + 46, yy)], w_, q) for yy in (top + 2, top + 38) for w_, q in ((15, INK), (7, SUN))]; line(c, [(x, top + 2), (x, top + 38)], 7, SUN); label7(c, '2 FEET', x, top - 86, 74, k, INK, SUN)
def hugs(c, x, y, r, t, dy=0.0, **face):
    """Him with the anchor in his arms, in front of his chest."""
    ax, ay, s_ = x, y + r * 1.02 + dy, r * 1.62; q = [(ax + k * s_ * .25, ay + s_ * .24) for k in (-1, 1)]; bustv(c, x, y, r, t, hands=((-.50, 3.7), (.50, 3.7)), front=(False, False), **face)
    anchor7(c, ax, ay, s_, 0)
    for (a, b), k in zip(q, (-1, 1)):
        sh, el = (x + k * r * .98, y + r * 1.72), (x + k * r * 1.16, y + r * 2.42)
        for w_, col in ((.60, inkk()), (.40, nt(TEAL, .92))): line(c, [sh, el, (a + k * r * .16, b + r * .10)], r * w_, col)
        c.arc(a, b, r * .25, 0, 2 * math.pi); fsq(c, EMBER, r * .11)
def s_anch(c, t, u, d):
    """The one thing on board that is heavier than he is."""
    five_(c, t, 620, moon=(1600, 170, 60)); h = 5 * math.sin(t * 30) * (1 - ease(u / 1.2))
    with light_('five', .92): hugs(c, 960 + h, 400, 185, t, mood='cross' if u < .9 else 'calm', look=(0, .7)); corm7(c, 1430, 884, 330, t, face=-1, mood='shock'); rail7(c, t, 900, coil=True)
def ropeseg(c, a, b, n, k, w=17):
    """A rope in n pieces of two colours, counted while it runs out."""
    for i in range(n):
        v0, v1 = i / n, min(k, (i + 1) / n)
        if v1 > v0: line(c, [(lerp(a[0], b[0], v0), lerp(a[1], b[1], v0)), (lerp(a[0], b[0], v1), lerp(a[1], b[1], v1))], w * 1.7, INK); line(c, [(lerp(a[0], b[0], v0), lerp(a[1], b[1], v0)), (lerp(a[0], b[0], v1), lerp(a[1], b[1], v1))], w, rgb('F2C27A' if i % 2 == 0 else 'E8743C'))
def s_seven(c, t, u, d):
    """Seven times as long as the water is deep: a lazy rope holds, a steep one does not."""
    top, bot = 420, 620; bad = t > A('n5g', 21) - .12; under7(c, t, 'day', top, .5, 40); c.save(); c.rectangle(0, 0, W, top); c.clip(); sky7(c, 'bright', top + 6, t, ((400, 130, 420, 60, 3, 6), (1500, 200, 520, 66, 4, 5))); c.restore(); P = [(x, top + 6 * math.sin(x / 190 + t)) for x in range(-20, W + 40, 24)]
    floor7(c, t, bot + 14, 'C9A868', 4, .35); line(c, P, 9, (1, 1, 1), .9)
    if not bad:
        k = clamp((t - A('n5g', 6)) / (A('n5g', 13) - A('n5g', 6) + .25)); stay7(c, 300, top + 6, 330, t, .02 * math.sin(t)); a = bp7(300, top + 6, 330, 0, 1, *CLEAT_B); b = (a[0] + 1290, bot); e = (lerp(a[0], b[0], k), lerp(a[1], b[1], k)); ropeseg(c, a, b, 7, k); anchor7(c, b[0] + 8, b[1] - 18, 96, -1.25) if k >= 1 else None
        for i in range(7): q = pop(k * 1.0, (i + .55) / 7, .06); x, y = lerp(a[0], b[0], (i + .5) / 7), lerp(a[1], b[1], (i + .5) / 7) - 56; (text(c, str(i + 1), x, y + 10, 62 * min(1.2, q), PAPER, stroke=11) if q > .02 else None)
        kd = pop(t, A('n5g', 17) - .1); [line(c, P_, w_, q) for w_, q in ((26, INK), (12, SUN)) for P_ in ([(80, top + 10), (80, bot)], [(56, top + 10), (104, top + 10)], [(56, bot), (104, bot)])] if kd > .02 else None; label7(c, '1 x DEEP', 210, bot + 96, 54, kd, INK, SUN); label7(c, '7 x LONG', 1080, bot + 96, 66, pop(t, A('n5g', 12) - .05), INK, SUN); check7(c, 1700, 300, 80 * pop(t, A('n5g', 20)))
    else:
        v = t - A('n5g', 21) + .12; dr = 150 * v + 18 * math.sin(v * 14); X = 1160 - dr; stay7(c, X, top + 6, 330, t, .10 * math.sin(v * 7)); a = bp7(X, top + 6, 330, 0, 1, *CLEAT_B); b = (a[0] + 130, bot - 8 + 14 * math.sin(v * 15)); ropeseg(c, a, b, 1, 1); anchor7(c, b[0], b[1] - 60, 96, .35 + .2 * math.sin(v * 15)); [puff(c, b[0] + 40 + 60 * z, bot + 6 - 12 * math.sin(z), 16 + 11 * z, rgb('E8D098'), .7 - .15 * z) for z in range(4)]; cross7(c, 1560, 300, 80 * pop(v, .25)); arrow7(c, X - 230, 250, X - 420, 250, pop(v, .1), RED)
def s_twenty(c, t, u, d):
    """Every number on the chart is a depth, and nearly all of them are too much."""
    x = lin(u, d, 2150, 1960); y = lin(u, d, 760, 700); k1, k2, k3 = pop(t, A('n5g', 27) - .1), pop(t, A('n5g', 32) - .1), pop(t, A('n5g', 36) - .1)
    chart7(c, t, x, y, 1.15, buoy=0, dim_=.10)
    if k1 > .02: label7(c, '150 FEET OF ROPE', 960, 300, 92, k1, INK, rgb('F2C27A'))
    if k2 > .02: text(c, '÷ 7', 960, 504, 130 * min(1.1, k2), PAPER, stroke=20)
    if k3 > .02: label7(c, 'ABOUT 20 FEET DEEP', 960, 660, 100, k3, INK, SUN)
def s_one7(c, t, u, d):
    e = ease(u / .9); k = clamp((t - A('n5g', 41) + .1) / .55)
    def over(c):
        for i, (dx, dy) in enumerate(((-190, 40), (-118, 112), (128, 104), (206, 30), (-96, -104))): x, y = MOL[0] + dx, MOL[1] + dy; q = pop(u, .35 + .08 * i, .2); (c.arc(x, y, 40 * q, 0, 2 * math.pi), fillc(c, SUN, .55), text(c, '20', x, y + 14, 44, INKR, font='Patrick Hand', bold=True)) if q > .02 else None
        text(c, 'THE MOLARS', MOL[0], MOL[1] + 172, 54, INKB, font='Lilita One')
        if k > .01: c.save(); c.translate(MOL[0], MOL[1] + 10); c.scale(1.5, 1); c.new_path(); c.arc(0, 0, 205, -2.2, -2.2 + 2 * math.pi * k); c.restore(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*rgb('E8354A')); c.set_line_width(20); c.stroke()
        boatpin(c, BACK7, .455 + .012 * u, 110)
    chart7(c, t, lerp(1900, 1180, e), lerp(700, 600, e), lerp(1.15, 1.75, e), over=over, buoy=0)
def s_choice(c, t, u, d):
    """Home on one side. Eleven lights that sail into the dark on the other. In his arms, an anchor."""
    hz = 600; sky7(c, 'five', hz, t); g = cairo.RadialGradient(120, 560, 0, 120, 560, 1100); g.add_color_stop_rgba(0, 1, .80, .45, .55); g.add_color_stop_rgba(1, 1, .7, .4, 0); c.set_source(g); c.paint(); w = Sea7('five', hz, .7, .15)
    with light_('harbor', .80): harbor7(c, -470, hz + 6, .50, t, .9, mine=1.0)
    w.draw(c, t, upto=2); [dot7(c, 1240 + 62 * i + 14 * u, 634 + 4 * math.sin(i * 2), 50, t, i) for i in range(11)]; w.draw(c, t, start=2); shine7(c, w, 200, t, rgb('FFD27A'), .7, .3, 24, 4)
    lk = -1 if u < 1.35 else .95 if u < 2.5 else 0; ly = -.1 if u < 2.5 else .8
    with light_('five', .92): hugs(c, 900, 430, 185, t, mood='sad' if u < 1.35 or u > 2.5 else 'scared', look=(lk, ly), tilt=.05 * lk, blink=1.0 if 1.28 < u < 1.40 or 2.44 < u < 2.56 else 0); corm7(c, 1290, 884, 320, t, face=-1, mood='calm', look=1 if u > 2.3 else 0); rail7(c, t, 900, coil=True)
# ---------------- the anchor, twenty feet of water, and the rocks behind him ----------------
def gun_(c, y0, tod='five'): pass
def ledge_(c, t, top, dy=0.0, lit=.62, floor=900):
    """The water at the Molars from the side: sand, and the first teeth at the left edge."""
    under7(c, t, 'ledge', top, .4, 40)
    with light_('five', lit): floor7(c, t, floor, '46586A', 5, .7)
def s_letgo5(c, t, u, d):
    """He opens his hands."""
    a = A('n5i', 1) - .05; v = max(0, t - a); hz = 560; five_(c, t, hz, moon=None); X, Y = 430, 850
    with light_('five', .92):
        stay7(c, X, Y + 6 * math.sin(t * 1.2), 1080, t, .012 * math.sin(t * 1.3)); b = bp7(X, Y, 1080, 0, 1, *CLEAT_B); hx, hy = X + 425, b[1] + 18; hold_ = v <= 0; ax = hx + 168; ay = hy - 330 if hold_ else hy - 330 + 1500 * v * v + 120 * v
        if not hold_ or True: rope(c, [(ax, min(ay, 1000)), (ax - 30, min(ay + 60, 1010)), (b[0] + 40, b[1] + 60), (b[0] - 10, b[1])] if not hold_ else [(ax, ay), (ax - 40, ay + 150), (b[0] + 10, b[1])], 11, 'F2C27A')
        anchor7(c, ax, ay, 190, .1 * math.sin(v * 5)) if ay < 950 else None; herov(c, hx, hy, 380, hands=((.30, .02), (.36, .05)) if hold_ else ((.33, -.10), (.36, .0)), lean=.06, mood='cross' if hold_ else 'calm', look=(1, .5 if hold_ else 1.0), facing=1)
    w = Sea7('five', hz, .8, .15); w.draw(c, t, start=6); splash(c, 1060, 905, clamp((v - .62) / 1.1) if v > .62 else 0, .95) if .62 < v < 1.72 else None; ripples(c, 1060, 905, t, 230, 3, .22, .8 * ramp(v, .62, .9), 1.5, rgb('E8FBFF')) if v > .62 else None
def dust7(c, x, y, k, s=1.0, seed=0, col='B8C8CC'):
    """Sand that is thrown up under water. k: 0..1."""
    if not 0 < k < 1: return
    R = random.Random(seed)
    for i in range(12): a = R.uniform(math.pi, 2 * math.pi); r = 150 * s * (1 - (1 - k) ** 2) * R.uniform(.4, 1.0); puff(c, x + math.cos(a) * r * 1.3, y + math.sin(a) * r * .55, (16 + 34 * k) * s * R.uniform(.6, 1.1), rgb(col), .55 * (1 - k))
def s_falls(c, t, u, d):
    """It falls. It bounces. It drags."""
    fl_, f0, f1, f2 = 840, A('n5j', 1) - .12, A('n5j', 3) - .10, A('n5j', 5) - .08; top = 150; ledge_(c, t, top, floor=fl_); P = surf7(c, t, top, 'five', hz=top - 6, amp=6)
    drag = 0 if t < f2 else 300 * ease((t - f2) / 1.5) + 16 * math.sin((t - f2) * 26) * math.exp(-(t - f2) * .8); X = 1360 - drag; bw = 0 if t < f2 - .5 else 470 * ease((t - f2 + .5) / 2.2)
    with light_('five', .80):
        [tooth7(c, (-20, 170)[i], fl_ + 34, (240, 260)[i], (560, 600)[i], t=t, seed=i + 7, kelp=.8, lw=11) for i in (0, 1)]
        bx = 1360 - 300 - bw; stay7(c, bx, top + 10, 620, t, .02 * math.sin(t * 1.2)); b = bp7(bx, top + 10, 620, 0, 1, *CLEAT_B)
        if t < f1: y = lerp(top - 60, fl_ - 196, clamp((t - f0) / (f1 - f0 - .02)) ** 1.35) if t > f0 else top - 60; r = .10 * math.sin(t * 7)
        elif t < f2: v = (t - f1) / (f2 - f1); y = fl_ - 196 - 210 * 4 * v * (1 - v) if v < .74 else fl_ - 196 - 60 * 4 * ((v - .74) / .26) * (1 - (v - .74) / .26) - 0; y = fl_ - 196 - (230 * 4 * (v / .74) * (1 - v / .74) if v < .74 else 56 * 4 * ((v - .74) / .26) * (1 - (v - .74) / .26)); r = .55 * math.sin(math.pi * v) + .5 * ease((v - .6) / .4)
        else: y = fl_ - 190 + 10 * abs(math.sin((t - f2) * 21)); r = .50 + .10 * math.sin((t - f2) * 19)
        rope(c, sagline(b, (X, y), 40 if t < f2 else 0), 11, 'F2C27A'); anchor7(c, X, y, 210, r)
        if t > f2: [line(c, [(X + 60 + 90 * i, fl_ + 26 + 5 * (i % 2)), (X + 130 + 90 * i, fl_ + 27)], 9, Q('2A3A4A'), .8) for i in range(int(drag / 90))]
    dust7(c, 1360, fl_ + 10, (t - f1) / .9, 1.2, 1); dust7(c, 1360, fl_ + 10, (t - f1 - .74 * (f2 - f1)) / .7, .8, 2); [dust7(c, X + 50, fl_ + 8, ((t - f2) * 1.9 + i * .33) % 1, .55, i + 3) for i in range(3)] if t > f2 else None
    if t > f2: R = random.Random(int(t * 24)); [line(c, [(X + 40, fl_ - 8), (X + 40 + R.uniform(30, 150), fl_ - 8 - R.uniform(-6, 90))], 5, SUN, .9) for _ in range(5)] if int(t * 12) % 3 else None
    line(c, P, 8, rgb('E8FBFF'), .9)
def rocksnear(c, w, t, xs, a=1.0, tod='five'):
    """Rocks one cannot see: dark spots, and white water over them."""
    for i, (x, y, wd) in enumerate(xs):
        with light_(tod): oval(c, x, y + 14, wd * .62, wd * .15); fillc(c, Q('0A1626'), .55 * a); foam7(c, x, y, wd, t + i * .4, a, i, 1.0)
def s_behind5(c, t, u, d):
    """Backwards, toward the white water."""
    hz = 470; j = A('n5j', 13) - .06; dr = 150 * ease(u / 1.8) + 120 * ease((t - j) / .9); X = 1180 - dr; sh = shake(t, j, 14, 4, 40); c.save(); c.translate(sh, sh * .4); sky7(c, 'five', hz, t); w = Sea7('five', hz, 1.0, .25)
    def bo(c, w): y, a = float7(w, 4, X, t, .6); light_('five', .92).__enter__(); stay7(c, X, y + 26, 760, t, a + .03 * math.sin((t - j) * 9) * math.exp(-max(0, t - j) * 2) * (t > j), who=lambda c: herov(c, -.24, -.105, .38, facing=-1, mood='shock', look=(-1, .1), hands=((-.10, -.02), (-.16, .02)), lean=-.05)); b = bp7(X, y + 26, 760, a, 1, *CLEAT_B); rope(c, sagline(b, (1980, 900), 20), 10, 'F2C27A'); DAYL()
    w.draw(c, t, [(3, lambda c, w: rocksnear(c, w, t, ((120, w.at(3, 120, t) + 8, 250), (420, w.at(3, 420, t) + 12, 210)))), (4, bo), (5, lambda c, w: rocksnear(c, w, t, ((60, w.at(5, 60, t) + 6, 340), (450, w.at(5, 450, t) + 10, 260))))]); c.restore()
def s_ask(c, t, u, d):
    """He leans over the side and talks to her name."""
    hz = 330; a1, a2 = A('n5j', 19), A('n5j', 20); hug = ease((t - A('n5j', 16)) / .5); jt = 5 * math.sin(t * 24) * (1 - ease((t - a2) / .5)); sky7(c, 'five', hz, t); w = Sea7('five', hz, .7, .15); X, Y = 1010 + jt, 900; hx, hy = X - 420, lerp(395, 440, hug)
    def fn(c, w):
        with light_('five', .94): stay7(c, X, Y, 1980, t, .012 * math.sin(t * 1.3), name='', traps=False, who=lambda c: bustv(c, (hx - X) / 1980, (hy - Y) / 1980, 132 / 1980, t, hands=((-.9, 3.2), (.9, 3.2)), mood='sad' if t < a1 - .1 else 'happy' if t > a2 + .3 else 'calm', blink=1.0 if t > a1 - .15 else 0, look=(.3, 1), tilt=.16 * hug))
    w.draw(c, t, [(4, fn)])
    with light_('five', .94):
        for word, x, a in (('STAY', X - 330, a1), ('PUT', X + 215, a2)): q = math.exp(-max(0, t - a) * 3.0) if t > a else 0; c.save(); c.translate(x, Y - 95); c.scale(1 + .12 * q, 1 + .12 * q); glow(c, 0, -70, 330, SUN, .75 * q) if q > .03 else None; text(c, word, 0, 0, 240, mix(Q(CREAM, .94), SUN, q), stroke=15, stroke_col=INK, track=8); c.restore()
        px, py = hx + 330, 655 + 10 * abs(math.sin(t * 5)) * hug; P = [(hx + 118, 598), (hx + 235, 560), (px, py)]
        for w_, col in ((80, inkk()), (54, Q(TEAL))): line(c, P, w_, col)
        c.arc(px, py + 6, 35, 0, 2 * math.pi); fsq(c, EMBER, 14)
def s_does(c, t, u, d):
    """And she does. The anchor has found a tooth to hold on to."""
    top = 430; fl_ = 900; a = A('n5k', 2) - .05; ledge_(c, t, top, floor=fl_); P = surf7(c, t, top, 'five', hz=top - 8, amp=6); v = t - a; dr = 70 * ease((u) / .7) if v < 0 else 70 + 16 * math.exp(-v * 2.2) * math.sin(v * 9); X = 960 - dr; tl = -.02 + (.055 * math.exp(-v * 1.6) * math.cos(v * 7) if v > 0 else .03 * math.sin(t * 20))
    with light_('five', .80):
        [tooth7(c, (60, 330)[i], fl_ + 30, (270, 250)[i], (478, 470)[i], t=t, seed=i + 7, kelp=.8, lw=11) for i in (0, 1)]; ax, ay = 1560, fl_ - 58
        stay7(c, X, top + 12, 640, t, tl); b = bp7(X, top + 12, 640, tl, 1, *CLEAT_B); vib = 9 * math.exp(-v * 5) * math.sin(v * 70) if v > 0 else 0; rope(c, sagline(b, (ax, ay), 46 * (1 - ease((t - a + .30) / .3)) + vib), 11, 'F2C27A'); anchor7(c, ax, ay, 200, -1.28); tooth7(c, 1838, fl_ + 34, 230, 300, t=t, seed=3, kelp=.5, lw=11)
    foam7(c, 60, top + 4, 250, t, .9, 1, .8); foam7(c, 330, top + 4, 220, t + 1, .9, 2, .8); line(c, P, 8, rgb('E8FBFF'), .9); dust7(c, ax + 170, fl_ - 10, v / 1.1, 1.3, 4)
    if 0 < v < .9: [line(c, [(ax + 175 + math.cos(q) * (80 + 150 * v), ay + 30 + math.sin(q) * (80 + 150 * v)), (ax + 175 + math.cos(q) * (130 + 190 * v), ay + 30 + math.sin(q) * (130 + 190 * v))], 9, SUN, 1 - v / .9) for q in [math.pi * (1 + z / 6) for z in range(7)]]

# ---------------- now you need a light ----------------
def s_dark5(c, t, u, d):
    """The switch goes click, click, and that is all it does."""
    hz = 640; five_(c, t, hz, moon=(1650, 170, 56)); [dot7(c, 90 + 74 * i + 10 * u, 668 + 4 * math.sin(i * 2), 58, t, i) for i in range(11)]; k = .5 + .5 * math.sin(t * 18)
    def who(c): herov(c, .27, -.93, .50, facing=-1, mood='cross', look=(-1, .1), hands=((-.20, .02), (-.27, .07 + .03 * k)), lean=-.04)
    with light_('five', .92): front7(c, 1240, 985, 640, t, .012 * math.sin(t * 1.2), lamp=0, who=who)
    for i, q in enumerate((.42, .95)):
        v = u - q
        if 0 < v < .5: text_(c, 'click', 1010 - 130 * i, 290 + 70 * i - 40 * v, 70, min(1, v / .1), -.1, PAPER)
MR = (640, 500, 330)      # the big searchlight, close: its middle and radius
def biglamp(c, t, on=0.0, col=None, face=None, lit=.92):
    x, y, r = MR
    with light_('five', lit):
        rr(c, x - 70, y + r - 10, 140, 300, 20); fsq(c, '5B6688', 14); rr(c, x - 250, y + r + 210, 500, 300, 20); fsq(c, NAVY, 14); c.arc(x, y, r * 1.22, 0, 2 * math.pi); fsq(c, '8D99BE', 17); [(c.arc(x + math.cos(q) * r * 1.11, y + math.sin(q) * r * 1.11, 13, 0, 2 * math.pi), fsq(c, '5B6688', 7)) for q in [math.pi * z / 5 + .2 for z in range(10)]]
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); L_ = rgb(col or 'FFF0C0'); [g.add_color_stop_rgb(q, *mix(rgb(v), mix(L_, (1, 1, 1), .55 * (1 - q)), on)) for q, v in ((0, '9FC4DC'), (.6, '5E8CB4'), (1, '35608C'))]; c.set_source(g); c.paint(); (face(c) if face else None); [(c.new_path(), c.arc(x, y, r * q, 3.4, 4.6), c.set_source_rgba(1, 1, 1, .45), c.set_line_width(13), c.stroke()) for q in (.86,)]; c.restore(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    if on > .02: glow(c, x, y, r * 3.4, L_, .55 * on); glow(c, x, y, r * 1.5, mix(L_, (1, 1, 1), .4), .55 * on)
def lant7(c, x, y, s, t, on=1.0, col=None, tied=0.0, bowtop=1.0):
    """His old lantern. col: the colour of its light once the ribbon is around the glass."""
    q = (rgb(col) if isinstance(col, str) else col) if col else rgb('FFD98A'); glow(c, x, y, s * 1.5, q, .60 * on); lantern(c, x, y, s, lit=on)
    if tied > .01: c.save(); rr(c, x - s * .27, y - s * .36, s * .54, s * .62 * tied, s * .08); c.set_source_rgba(*rgb('F0283C'), .92); c.fill(); [line(c, [(x - s * .27, y - s * (.30 - .12 * j)), (x + s * .27, y - s * (.26 - .12 * j))], s * .02, rgb('A81428'), .8) for j in range(int(5 * tied))]; c.save(); c.translate(x, y + s * .03); c.scale(.7, 1); c.arc(0, 0, s * .17, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*rgb('FF9A7A'), .9 * on * tied); c.fill(); rr(c, x - s * .27, y - s * .42, s * .54, s * .76, s * .12); c.set_source_rgb(*INK); c.set_line_width(s * .09); c.stroke(); c.restore()
    if bowtop > .5: bow(c, x, y - s * .56, s * .22, t, .3)
def s_mirror(c, t, u, d):
    """Dead, but one can see oneself in it. Then the lantern goes in front."""
    k = ease((t - A('n5l', 14) + .1) / .8); on = ease((t - A('n5l', 22) + .15) / .35); x, y, r = MR; five_(c, t, 700, moon=None); spark = clamp((t - A('n5l', 10)) / .5)
    def face(c):
        with light_('five', .9): c.save(); c.translate(x + 40, y + 60); c.scale(-1.35, 1.12); head(c, 0, 0, 170, mood='calm' if t > A('n5l', 10) else 'cross', look=(.7, 0), halo=False, blink=bl(t)); c.restore()
        c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source_rgba(*rgb('6EA0C4'), .30); c.fill()
        if 0 < spark < 1: xx = lerp(x - r * 1.4, x + r * 1.4, spark); poly(c, [(xx - 60, y + r), (xx + 40, y + r), (xx + 200, y - r), (xx + 100, y - r)]); fillc(c, (1, 1, 1), .5)
    biglamp(c, t, on, 'FFE6A0', face if on < .95 else None)
    lx, ly = lerp(1500, x + 20, k), lerp(760, y + 30, k)
    with light_('five', .94):
        hands = ((-1.35, 1.2), (.9, 2.4)) if k < .02 else (((lx + 90 - 1420) / 190, (ly + 40 - 470) / 190), (.9, 2.4)); bustv(c, 1420, 470, 190, t, hands=hands, bends=(1, -1), mood='smug' if on > .5 else 'calm', look=(-1, .1), front=(False, True)); lant7(c, lx, ly, 330, t, 1.0) if k > .01 else None
        if k > .01: c.arc(lx + 92, ly + 60, 50, 0, 2 * math.pi); fsq(c, EMBER, 17)
    if on > .02: glow(c, lx, ly, 900, rgb('FFE6A0'), .35 * on)
def s_ribbon(c, t, u, d):
    """The one that was on the handle. It goes round the glass, and the light turns red."""
    a = A('n5l', 29) - .1; b = A('n5l', 34) - .15; tie_ = ease((t - b) / .75); five_(c, t, 720, moon=None); col = mix(rgb('FFD98A'), RIB, tie_); x, y = 960, 470; glow(c, x, y, 1200, col, .50); lant7(c, x, y, 560, t, 1.0, col, tie_, 1.0 if t < a + .05 or tie_ > .92 else 0.0)
    v = ease((t - a) / .5); H_ = []
    for k in (-1, 1):
        q0, q1, q2 = (x + k * 400, 800), (x + k * 360, 380), (x + k * 205, 560); q = (lerp(q0[0], q1[0], v), lerp(q0[1], q1[1], v)); H_.append((lerp(q[0], q2[0], tie_), lerp(q[1], q2[1], tie_)))
    if t > a and tie_ < .92: (x0, y0), (x1, y1) = H_; am = 34 * (1 - tie_); P = [(lerp(x0, x1, i / 24), lerp(y0, y1, i / 24) + (70 * v * (1 - tie_) - 40 * tie_) * 4 * (i / 24) * (1 - i / 24) + am * math.sin(i * .55 + t * 5) * math.sin(math.pi * i / 24)) for i in range(25)]; line(c, P, 62, INK); line(c, P, 42, rgb('F0283C')); line(c, [(p[0], p[1] - 10) for p in P], 8, rgb('FF7A86'), .8)
    with light_('five', .96): [sleeve(c, (x + k * 860, 1130), H_[i], 330, k * -1, Q(TEAL), Q(EMBER)) for i, k in enumerate((-1, 1))]
    redlight(c, x, y, .8 * tie_, 1500, .10)
# ---------------- the right one: a flash every four seconds ----------------
def greencan(c, x, y, s, on):
    c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-.30, -.34, .60, .44); fsq(c, '3AA86A', .035); [line(c, [(k * .22, -.34), (k * .10, -.86)], .07, INK) for k in (-1, 1)]; [line(c, [(k * .22, -.34), (k * .10, -.86)], .035, rgb('3AA86A')) for k in (-1, 1)]; rr(c, -.20, -.74, .40, .26, .03); fsq(c, 'F4FFF4', .03); text(c, '9', 0, -.54, .22, rgb('2A7A4E')); c.arc(0, -.94, .09, 0, 2 * math.pi); fill_stroke(c, mix(rgb('2A6A4A'), rgb('B8FFD0'), on), .035); (glow(c, 0, -.94, .55, rgb('4AE88A'), .9 * on) if on > .02 else None); c.restore()
def s_rhythm(c, t, u, d):
    """Three lights, and each of them blinks in its own time."""
    c.set_source_surface(once(('paper7', 1), W, H, lambda c: paper7(c, W, H, 1), False), 0, 0); c.paint(); g_ = 1.0 if (t % 1.0) < .40 else 0.0; w_ = 1.0 if (t % 8.0) < 1.6 else 0.0; r_ = 1.0 if (t % 4.0) < .60 else 0.0; pick = ease((t - A('n5m', 17)) / .35)
    x0, x1, now = 520, 1330, 1180; px = 96.0
    for i, (y, per, on, col, word) in enumerate(((195, 1.0, .40, '2FA864', 'Q G'), (445, 8.0, 1.6, 'E8A020', 'Fl W 8s'), (700, 4.0, .60, 'E8354A', 'Fl R 4s'))):
        k = pop(u, .05 + .16 * i, .25)
        if k < .02: continue
        dim_ = 1 - .72 * pick * (i < 2)
        c.push_group()
        with Cam(c, k, 960, y):
            (greencan(c, 300, y + 92, 205, g_) if i == 0 else light7(c, 300, y + 104, 215, t, w_, house=False, rock=False) if i == 1 else buoy7(c, 300, y + 78, 200, 0, 0, r_))
            rr(c, x0 - 20, y - 62, x1 - x0 + 40, 124, 24); c.set_source_rgba(*INKB, .12); c.fill_preserve(); c.set_source_rgb(*INKB); c.set_line_width(6); c.stroke(); c.save(); rr(c, x0 - 16, y - 58, x1 - x0 + 32, 116, 20); c.clip(); line(c, [(x0 - 30, y + 34), (x1 + 30, y + 34)], 6, INKB, .8); n = math.floor(t / per)
            for z in range(n + 3, n - 14, -1):
                a = z * per; q = now + (a - t) * px
                if q > x1 + 20: continue
                c.rectangle(q, y - 40, on * px, 74); fillc(c, col, 1.0 if a <= t else .30)
            line(c, [(now, y - 58), (now, y + 58)], 7, INKB, .7); c.restore(); text(c, word, 1395, y + 28, 92, rgb(col) if i != 1 else rgb('B07A10'), font='Patrick Hand', align='l', bold=True)
        g = c.pop_group(); c.set_source(g); c.paint_with_alpha(dim_)
    if pick > .02: c.save(); rr(c, 130, 566, 1660, 262, 40); c.set_source_rgba(*RED, pick); c.set_line_width(13); c.stroke(); c.restore()
def caphat(c, x, y, r, rot=0.0):
    """His hat, alone. x, y: where the middle of his head would be."""
    c.save(); c.translate(x, y); c.rotate(rot); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); rig.cap(c, r, r * .115, True); c.restore()
def nohat(c, x, y, r, t, **k):
    """bustv without the hat: one can see why he wears it."""
    face = {q: v for q, v in k.items() if q in ('mood', 'look', 'tilt', 'blink', 'talk', 'spark')}; bare34(lambda: bustv(c, x, y, r, t, **k)); bald34(c, x, y, r, halo=False, **face)
def redroom(c, t, a, hz=640): five_(c, t, hz, moon=None); redlight(c, 960, 700, a, 1700, .12)
def s_heart(c, t, u, d):
    """Four nights of it. He could do it in his sleep."""
    five_(c, t, 640, moon=(300, 170, 56)); b = .5 + .5 * math.sin(u * 5.2 - 1.2)
    with light_('five', .92): lant7(c, 1330, 640, 300, t, 1.0, RIB, 1.0); bustv(c, 800, 480, 200, t, hands=((-1.0, 3.2), (.05, 1.70)), bends=(1, -1), mood='calm', blink=1.0 if u > .35 else 0, look=(0, .2), tilt=.05 * math.sin(u * 3)); corm7(c, 1620, 884, 300, t, face=-1, mood='calm', blink=1 if u > .6 else 0); rail7(c, t, 900, coil=False)
    [(c.new_path(), c.arc(812, 822, 70 + 260 * v, 0, 2 * math.pi), c.set_source_rgba(*RIB, .75 * (1 - v)), c.set_line_width(12 * (1 - v) + 2), c.stroke()) for z in (0, 1) for v in (((u * .9 + z * .5) % 1),)]; redlight(c, 1330, 640, .55, 1200, .06)
def s_hat(c, t, u, d):
    """The bird has never seen him without it."""
    a = A('n5m', 31) - .10; v = ease((t - a) / .55); five_(c, t, 640, moon=(300, 170, 56)); x, y, r = 840, 480, 215
    with light_('five', .94):
        lant7(c, 1330, 640, 300, t, 1.0, RIB, 1.0)
        hx, hy = lerp(x + 40, 400, v), lerp(y - 5, 560, v) - 150 * math.sin(math.pi * v); hand = ((-.72, -.78) if v < .01 else ((hx + 60 - x) / r, (hy - 60 - y) / r))
        kw = dict(hands=(hand, (1.0, 3.2)), bends=(-1, -1), front=(True, True), mood='calm', look=(.9 if v > .9 else 0, .1), blink=bl(t))
        if v < .01: bustv(c, x, y, r, t, **kw)
        else: nohat(c, x, y, r, t, **kw); caphat(c, hx, hy, r * .98, -.75 * v); c.arc(hx + 56, hy - 66, 52, 0, 2 * math.pi); fsq(c, EMBER, 20)
        corm7(c, 1620, 884, 310, t, face=-1, mood='calm' if v < .6 else 'shock', look=0 if v < .75 else 1, blink=1.0 if .9 < u - (a - t + u) < 1.0 else 0); rail7(c, t, 900, coil=False)
    if v > .8: [star4(c, x + 90 - 150 * z, y - 210 + 46 * z, 26 * abs(math.sin(u * 3 + z)), .9) for z in (0, 1)]
    redlight(c, 1330, 640, .55, 1200, .06)
def shutter(c, t, up=0.0, on=0.0, back=None, bird=True, blink=1.0, talk_=0.0, mood='calm', look=(0, 0), tilt=0.0, hatk=1.0):
    """Him behind the big light, from the front; the hat is the shutter. up: 0 it covers the light, 1 he holds it high; on: how bright it is."""
    x, y, r = 960, 610, 235; back(c) if back else five_(c, t, 700, moon=None)
    with light_('five', .80 + .1 * on):
        corm7(c, 420, 940, 330, t, face=1, mood='calm' if blink > .5 else 'happy', blink=blink, talk=talk_ * .6) if bird else None; nohat(c, x, 250, 165, t, hands=((-.5, 3.7), (.5, 3.7)), front=(False, False), mood=mood, blink=blink, talk=talk_, tilt=tilt, look=look)
        c.arc(x, y, r * 1.22, 0, 2 * math.pi); fsq(c, '8D99BE', 17); c.arc(x, y, r, 0, 2 * math.pi); fsq(c, '35608C', 13)
    leak = lerp(.42 + .10 * math.sin(t * 5), 0, on); glow(c, x, y + 40, r * 1.75, RIB, leak); c.save(); c.arc(x, y, r * .96, 0, 2 * math.pi); c.clip(); glow(c, x, y + 60, r * 1.3, rgb('FF6A60'), .8 * leak); c.restore()
    if on > .02: c.arc(x, y, r, 0, 2 * math.pi); fillc(c, mix(RIB, (1, 1, 1), .62), on); lant7(c, x, y + 20, 250, t, 1.0, RIB, 1.0) if on > .5 else None; glow(c, x, y, r * 3.6, RIB, .75 * on); rays7(c, x, y, 1150, on, t, 18); glow(c, x, y, r * 1.35, rgb('FFE4DC'), .75 * on)
    with light_('five', .86):
        rr(c, 300, 905, 1320, 60, 20); fsq(c, NAVY, 13); c.rectangle(340, 960, 1240, 300); fsq(c, CREAM, 13); q = ease(up); hx, hy, hr = lerp(x, x + 470, q), lerp(y + 150, 250, q), lerp(285, 175, q)
        def arms():
            for k in (-1, 1):
                e = (x + k * 262, y + 62) if q < .02 or k < 0 else (lerp(x + 262, hx - 30, q), lerp(y + 62, hy + 30, q)); m = (x + k * 405, 545) if q < .02 or k < 0 else (lerp(x + 405, x + 390, q), lerp(545, 520, q)); P = [(x + k * 215, 425), m, e]
                for w_, col in ((112, inkk()), (78, Q(TEAL))): line(c, P, w_, col)
                c.arc(e[0] - k * 12, e[1] + 8, 50, 0, 2 * math.pi); fsq(c, EMBER, 20)
        caphat(c, hx, hy, hr, -.45 * q); arms()
def s_count5(c, t, u, d):
    """The hat is the shutter. Under it, the light waits."""
    tk = max(talk(k, t) for k in ('e1', 'e2', 'e3', 'e4')); shutter(c, t, 0, 0, talk_=tk, tilt=.02 * math.sin(t * 2))
    for i, k in enumerate(('e1', 'e2', 'e3', 'e4')):
        v = t - A(k, 0) + .03
        if 0 <= v < .85: num_pop(c, i + 1, (300, 1640, 300, 1640)[i], 330, 330, v, SUN, .85)
# ---------------- his own light ----------------
T_TURN = [A('n5p', 1), A('n5q', 3), A('n5q', 7)] + [A('n5q', 7) + .40 * (j + 1) for j in range(8)]      # when each of the eleven turns; the sound reads the same list
def red5(c, t, v, hz=560, amp=.9, sharp=.2, ins=(), moon=None, seed=0, foam=0.0, dark=0.0, star=1.0, upto=99):
    """The clear night, and the same night while the red light is on (v). ins: (row, fn(c, w, tod))."""
    w = None
    for tod, a in (('five', 1.0), ('flash', v)):
        if a < .01: continue
        c.push_group(); sky7(c, tod, hz, t); w = Sea7(tod, hz, amp, sharp, foam=foam, seed=seed); (moon7(c, *moon) if moon and tod == 'five' else None); w.draw(c, t, [(i, (lambda c, w, fn=fn: fn(c, w, tod))) for i, fn in ins], upto=upto); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a * (1 if tod == 'five' else .92))
        if tod == 'five' and dark > .01: wash(c, (.01, .02, .08), dark * (1 - v))
    return w
def hatup(t):
    """How far he has lifted the hat: a moment before the flash it goes up, a second later it comes down again."""
    q = (t + .11) % G; return ease(q / .17) if q < .17 else 1.0 if q < 1.10 else 1 - ease((q - 1.10) / .38)
def lit5(tod, dk=None): return light_(tod, dk if dk is not None else (.80 if tod == 'five' else .84))
def rays7(c, x, y, r, a, t, n=16, col=RIB):
    """The burst of a flash, seen from the front."""
    if a < .02: return
    for i in range(n): q = 2 * math.pi * i / n + .06 * math.sin(t); L_ = r * (1.0 if i % 2 else .66); poly(c, [(x + math.cos(q - .035) * r * .16, y + math.sin(q - .035) * r * .16), (x + math.cos(q) * L_, y + math.sin(q) * L_), (x + math.cos(q + .035) * r * .16, y + math.sin(q + .035) * r * .16)]); fillc(c, mix(col, (1, 1, 1), .55), .55 * a)
def s_flash1(c, t, u, d):
    """From the first boat: nothing but night in front of them, and then this."""
    v = pulse4(t) if t >= T_OWN else 0; hz = 560; X = 1370
    def far(c, w, tod): y = w.at(2, X, t); light_(tod, .30 if tod == 'five' else .9).__enter__(); front7(c, X, y + 16, 210, t, .02 * math.sin(t), lamp=v); DAYL(); [foam7(c, X + dx, y + 40 + dy, wd, t + dx, .3 + .6 * v, 3) for dx, dy, wd in ((-250, 18, 150), (-120, 40, 130), (170, 30, 150), (330, 14, 130))]
    def near(c, w, tod):
        y, a = float7(w, 6, 330, t, .5)
        with lit5(tod, .62 if tod == 'five' else .95): fish7(c, 330, y - 40, 900, t, 0, 1, a, win=.9, pearl=True, mood='stern' if u < .35 else 'shy', look=(.9, 0))
    red5(c, t, v, hz, ins=[(2, far), (6, near)], dark=.30); redlight(c, X, 340, v, 1900, .20); rays7(c, X, 350, 760 * (.8 + .2 * v), v, t); glow(c, X, 350, 260, rgb('FFD8CC'), .9 * v)
def lampback(c, t, v, hx=None, hold_=0.0):
    """Him and the big light from behind; the hat is over it (hold_ 0) or up (1)."""
    x, y = 1020, 760; q = ease(hold_)
    with light_('five', .80): bare34(lambda: backv(c, 540, 560, 185, t, lit=.85)); c.save(); c.translate(x, y); rr(c, -34, 90, 68, 200, 12); fsq(c, '5B6688', 13); c.new_path(); c.arc(0, 0, 170, 0, 2 * math.pi); fsq(c, '8D99BE', 16); c.new_path(); c.arc(0, 0, 112, 0, 2 * math.pi); fsq(c, '7A86AC', 12); c.restore()
    if v > .02: [(c.new_path(), c.arc(x, y, 178, 0, 2 * math.pi), c.set_source_rgba(*rgb('FF8A7A'), .9 * v), c.set_line_width(14), c.stroke())]
    hy = lerp(y - 60, 300, q); hx = lerp(x, 850, q)
    with light_('five', .88): c.save(); c.translate(hx, hy); c.rotate(-.5 * q); c.set_line_cap(cairo.LINE_CAP_ROUND); rig.cap(c, 150, 17, False); c.restore(); P = [(685, 860), (lerp(820, 790, q), lerp(850, 560, q)), (lerp(900, 790, q), lerp(700, 330, q))]; [line(c, P, w_, col) for w_, col in ((96, inkk()), (66, Q(TEAL)))]; c.arc(*P[-1], 44, 0, 2 * math.pi); fsq(c, EMBER, 17)
def bowboat(c, x, y, s, t, i=10, win=1.0, tilt=0.0):
    """One of the others from the front, coming at us, with her red and her green light."""
    front7(c, x, y, s, t, tilt, name=False, col='FFC93A' if i == 10 else CREW[i]['hull'], win=win)
    for k, q in ((-1, '4AE88A'), (1, 'FF4A4A')): c.arc(x + k * s * .47, y - s * .43, s * .022, 0, 2 * math.pi); fillc(c, q); glow(c, x + k * s * .47, y - s * .43, s * .20, rgb(q), .8)
    glow(c, x, y - s * 1.42, s * .30, rgb('FFFBE4'), .9); c.arc(x, y - s * 1.42, s * .022, 0, 2 * math.pi); fillc(c, 'FFFBE4')
def s_first(c, t, u, d):
    """She comes straight at him. Between them, white water."""
    v = pulse4(t); hz = 470; k = u / d; X = 1450
    def her(c, w, tod):
        y = w.at(2, X, t)
        with lit5(tod): bowboat(c, X, y + 26, lerp(170, 290, k), t, 10, 1.0, .03 * math.sin(t * 1.6))
    def rk(c, w, tod): rocksnear(c, w, t, [(x_, w.at(4, x_, t) + dy, wd) for x_, dy, wd in ((1130, 6, 220), (1370, 30, 240), (1610, 12, 230), (1840, 34, 240))], .8 + .2 * v, tod)
    red5(c, t, v, hz, ins=[(0, lambda c, w, tod: [dot7(c, 110 + i * 172, hz + 16 + 3 * (i % 2), 42, t, i) for i in range(11) if i not in (2, 8)]), (2, her), (4, rk)], dark=.12); lampback(c, t, v, hold_=hatup(t)); redlight(c, 1020, 700, v, 1500, .10)
def cabin_(c, t, v, u, who, x=700, z=1.0, view=None):
    """In one of their wheelhouses: wood, a window to the front (right), the light of a small lamp."""
    c.set_source_rgb(*rgb('5A3A3A')); c.paint(); [line(c, [(0, q), (W, q)], 7, rgb('4A2E30')) for q in range(60, H, 130)]; glow(c, 260, 120, 900, rgb('FFC870'), .50); rr(c, 1130, 90, 900, 640, 34); c.save(); c.clip(); (view(c) if view else None); c.restore(); rr(c, 1130, 90, 900, 640, 34); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgb(*rgb('C98A54')); c.set_line_width(24); c.stroke(); c.rectangle(1050, 742, 900, 60); fill_stroke(c, rgb('C98A54'), 11); who(c)
def s_first2(c, t, u, d):
    """It keeps coming. She looks where buoy six should be, and then she sees it."""
    v = pulse4(t); see = t >= 464.0; hz = 470
    def view(c): red5(c, t, v, hz, ins=[(2, lambda c, w, tod: (light_(tod, .4 if tod == 'five' else .9).__enter__(), front7(c, 1590, w.at(2, 1590, t) + 14, 130, t, 0, lamp=v), DAYL()))], dark=.35); rays7(c, 1590, 345, 520, v, t); glow(c, 1590, 345, 170, rgb('FFD8CC'), .9 * v)
    x, y, r = 640, 500, 215; lk = (1, -.1) if see else (.25 + .15 * math.sin(u * 2), .05)
    def who(c):
        pearl7(c, x, y, r, t, True, 'shy' if see else 'stern', lk, talk=.32 if see else 0, blink=1.0 if 463.0 < t < 463.12 else 0)
        if v > .05: [(c.save(), rr(c, x + (k * .37 + lk[0] * .11 - .22) * r, y + (.02 - .18) * r, .44 * r, .36 * r, .15 * r), c.clip(), glow(c, x + (k * .37 + .14) * r, y, r * .42, RIB, .95 * v), c.arc(x + (k * .37 + .18) * r, y - .02 * r, r * .07, 0, 2 * math.pi), fillc(c, 'FFE0D8', v), c.restore()) for k in (-1, 1)]
    with Cam(c, lin(u, d, 1.0, 1.06), 900, 520): cabin_(c, t, v, u, who, view=view); wheel3(c, 700, 1130, 300, .5 * ease((t - 464.5) / .6), 1.0, 'B9784A')
    redlight(c, 1590, 345, v, 1500, .12)
def tooth_top(c, x, y, s, seed=0, a=1.0, tide=0.0):
    """A molar from above, under two feet of water: a dark cushion with four bumps."""
    R = random.Random(seed); c.save(); c.translate(x, y); c.rotate(R.uniform(-.5, .5)); c.scale(s, s); q = Q(mix(rgb('16283E'), rgb('4A4658'), tide)); rr(c, -.52, -.40, 1.04, .80, .30); fillc(c, q, a); [(c.arc(k * .24, j * .17, .19, 0, 2 * math.pi), fillc(c, mix(q, (1, 1, 1), .10), a)) for k in (-1, 1) for j in (-1, 1)]; c.restore()
TT7 = [(-300, -120, 170), (-330, 90, 190), (-170, 240, 170), (60, 290, 190), (270, 190, 170), (310, -30, 180), (180, -220, 170), (-60, -270, 185)]      # the rocks around him, from above
def top5(c, t, v, x, y, z, boat=True, teeth=1.0, foam=1.0, rot=.55, hat=False):
    """The Molars from above, with him in the middle. v: his light."""
    seatop7(c, t, 'five', z * 1.2 + .2, drift=(5, 2))
    if v > .02: c.push_group(); seatop7(c, t, 'flash', z * 1.2 + .2, drift=(5, 2)); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(.62 * v)
    with light_('five', .80):
        for i, (dx, dy, s) in enumerate(TT7): tooth_top(c, x + dx * z, y + dy * z, s * z, i, .85 * teeth); R = random.Random(i); [(c.new_path(), c.save(), c.translate(x + dx * z, y + dy * z), c.scale(1.25, 1), c.arc(0, 0, s * z * (.50 + .07 * q) + 5 * math.sin(t * 2 + i + q), a0 + .3 * t, a0 + .3 * t + R.uniform(.9, 1.9)), c.restore(), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_source_rgba(*mix(rgb('F4FCFF'), rgb('FFC8C0'), v), .8 * foam), c.set_line_width(11 * z + 2), c.stroke()) for q in range(3) for a0 in (R.uniform(0, 6.3),)]
        if boat: a = rot + .05 * math.sin(t * .9); bx, by = x + 14 * math.sin(t * .6) * z, y + 9 * math.cos(t * .7) * z; tip = (bx + math.sin(a) * 118 * z, by - math.cos(a) * 118 * z); rope(c, [tip, (bx + math.sin(a) * 330 * z, by - math.cos(a) * 330 * z)], max(4, 9 * z), 'F2C27A'); top7(c, bx, by, 230 * z, a, t, lamp=v)
def wakeline(c, P, a=.75, w=9):
    if len(P) > 2: line(c, P, w * 2.4, (1, 1, 1), .16 * a); line(c, P, w, rgb('F4FCFF'), .7 * a)
def onpath(P, D, s):
    """The point after s pixels along P, and where it points (0: up)."""
    s = min(max(s, 0), D[-1] - 1e-3); j = max(1, next((j for j in range(1, len(D)) if D[j] >= s), len(D) - 1)); v = (s - D[j - 1]) / max(1e-6, D[j] - D[j - 1]); a, b = P[j - 1], P[j]; return lerp(a[0], b[0], v), lerp(a[1], b[1], v), math.atan2(b[0] - a[0], -(b[1] - a[1]))
def dists(P): D = [0]; [D.append(D[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]; return D
def s_turns(c, t, u, d):
    """Hard over, right before the first tooth."""
    v = pulse4(t); x, y, z = 1390, 600, 1.25; top5(c, t, v, x, y, z); P = smooth7([(-420, 640), (120, 632), (480, 628), (690, 560), (740, 380), (720, 150), (700, -160)], 12); D = dists(P); s = 760 + 560 * (t - T_TURN[0]) * (1 - .15 * u); q = onpath(P, D, s); wakeline(c, path7(P, (s - 90) / D[-1]), 1.0, 13)
    with light_('five', .92): top7(c, q[0], q[1], 330, q[2], t, him=False, col='FFC93A'); [(c.arc(q[0] + math.sin(q[2] + k * 1.0) * 90, q[1] - math.cos(q[2] + k * 1.0) * 90, 9, 0, 2 * math.pi), fillc(c, col), glow(c, q[0] + math.sin(q[2] + k * 1.0) * 90, q[1] - math.cos(q[2] + k * 1.0) * 90, 70, rgb(col), .8)) for k, col in ((-1, 'FF4A4A'), (1, '4AE88A'))]
    redlight(c, x, y, v, 1300, .06); [(c.arc(q[0] + R.uniform(-60, 60) - 60 * math.sin(q[2]), q[1] + R.uniform(-60, 60) + 60, R.uniform(5, 13), 0, 2 * math.pi), fillc(c, (1, 1, 1), .7)) for R in (random.Random(int(t * 15)),) for _ in range(9)]
WAYU, WAYD = smooth7([(-900, 560), (-300, 556), (250, 552), (560, 548), (670, 470), (690, 330), (800, 170), (1040, 90), (1300, 110), (1500, 240)], 12), smooth7([(-900, 560), (-300, 556), (250, 552), (560, 556), (670, 640), (690, 770), (800, 910), (1040, 985), (1300, 960), (1500, 830)], 12)
def fleet5(c, t, T=T_TURN, V=250.0, size=118, stop=None):
    """The eleven from above. Each one turns at its own moment, the odd ones up, the even ones down, and they close the ring."""
    for j, a in enumerate(T):
        P = WAYU if j % 2 == 0 else WAYD; D = dists(P); s0 = 1430; s = s0 + V * (t - a); end = D[-1] - 175 * (j // 2); s = min(s, end) if s < end - 60 else end - 60 * math.exp(-(s - end + 60) / 60); q = onpath(P, D, s)
        if s < 40: continue
        wakeline(c, path7(P, max(0, s - 40) / D[-1])[-14:], .8 * clamp((end - s) / 60), 6); i = 10 if j == 0 else j - 1
        with light_('five', .92): top7(c, q[0], q[1], size, q[2], t, him=False, col='FFC93A' if i == 10 else CREW[i]['hull'])
        glow(c, q[0], q[1], size * .95, rgb('FFE6A8'), .55); c.arc(q[0], q[1], size * .05, 0, 2 * math.pi); fillc(c, 'FFFBE4')
def s_next(c, t, u, d):
    """The next one, and the next one, and the next one."""
    v = pulse4(t); top5(c, t, v, 1080, 540, .82); fleet5(c, t); redlight(c, 1080, 540, v, 1100, .05); n = sum(t >= a for a in T_TURN); a = T_TURN[max(0, n - 1)]; k = 1 + .35 * math.exp(-(t - a) * 9); label7(c, f'{n}', 250, 250, 150 * k, 1, INK, SUN)
def s_job(c, t, u, d):
    """The same picture twice, sixty years apart."""
    v = pulse4(t); k = ease((t - 475.95) / .9); X, s, Y = 960, 760, 706; hz = 640
    if k < .999:
        def me(c, w, tod):
            y, a = float7(w, 2, X, t, .4)
            with lit5(tod, .86 if tod == 'five' else .95): stay7(c, X, Y + 9 * math.sin(t * 1.4), s, t, .02 * math.sin(t * 1.1), win=0, lamp=v, lampc=mix(RIB, (1, 1, 1), .4), who=None); lx, ly = bp7(X, Y + 9 * math.sin(t * 1.4), s, 0, 1, *LAMP7); bare34(lambda: herov(c, lx - 100, ly + 72, 250, mood='calm', look=(1, 0), hands=((.12, -.02), (lerp(.36, .20, hatup(t)), lerp(-.02, -.34, hatup(t)))))); caphat(c, lerp(lx + 34, lx - 40, hatup(t)), lerp(ly - 6, ly - 208, hatup(t)), 46, -.4 * hatup(t)); corm7(c, lx - 190, ly + 40, 150, t, mood='calm')
        red5(c, t, v, hz, amp=.7, ins=[(2, me)], moon=(330, 180, 58)); lx, ly = bp7(X, Y, s, 0, 1, *LAMP7); rays7(c, lx + 30, ly, 430, v, t); redlight(c, lx + 30, ly, v, 1300, .08); glow(c, lx + 30, ly, 120, rgb('FFD8CC'), .9 * v)
    if k > .001: c.push_group(); inkbase7(c, t); ship7ink(c, t, light=.25 + .75 * v, crew=10, wave=ease((t - 477.7) / .4)); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(k)
# ---------------- a big circle ----------------
def ring7(c, t, x, y, rx, ry, size, v=0.0, day=0.0, tied=0.0, spin=0.0):
    """The eleven around the rocks, noses to the middle."""
    P = [(x + rx * math.cos(a), y + ry * math.sin(a), a) for j in range(11) for a in (-math.pi / 2 + .28 + j * 2 * math.pi / 11 + spin,)]
    if tied > .02: [rope(c, sagline(P[j][:2], P[(j + 1) % 11][:2], 0), 5, 'F2C27A') for j in range(11)]
    for j, (px, py, a) in enumerate(P):
        i = 10 if j == 0 else j - 1; px += 5 * math.sin(t * .9 + j); py += 4 * math.cos(t * .8 + j * 2); top7(c, px, py, size, math.atan2(x - px, -(y - py)) + .05 * math.sin(t * .8 + j), t, him=False, col='FFC93A' if i == 10 else CREW[i]['hull'])
        if day < .9: glow(c, px, py, size * (.95 + 1.1 * v), rgb('FFE6A8'), (.55 + .4 * v) * (1 - day)); c.arc(px, py, size * (.05 + .06 * v), 0, 2 * math.pi); fillc(c, 'FFFBE4', 1 - day)
    return P
def s_wait(c, t, u, d):
    """Nobody can get in. Nobody goes away."""
    v = pulse4(t); z = lin(u, d, .92, .80); k = 1 + .35 * (1 - ease((t - S0('m1') + .1) / 4.6)); hot = math.exp(-((t - A('m1', 11)) / .55) ** 2); top5(c, t, v, 960, 540, z, foam=1 + .5 * hot)
    if hot > .05:
        for dx, dy, s in TT7: c.new_path(); c.arc(960 + dx * z, 540 + dy * z, s * z * .74, 0, 2 * math.pi); c.set_source_rgba(*SUN, hot); c.set_line_width(9); c.stroke()
    with light_('five', .92): ring7(c, t, 960, 540, 690 * k * z / .80 * .93, 425 * k * z / .80 * .97, 118 * z / .8, 0)
    redlight(c, 960, 540, v, 1150, .05)
def s_keep(c, t, u, d):
    """The moon goes over, and he is still at it."""
    v = pulse4(t); hz = 600; m = u / d; X, Y, s = 1010, 880, 900; mx, my = lerp(1780, 300, m), 330 - 210 * math.sin(math.pi * lerp(.12, .88, m))
    def me(c, w, tod):
        y = Y + 8 * math.sin(t * 1.3)
        with lit5(tod, .86 if tod == 'five' else .95): stay7(c, X, y, s, t, .015 * math.sin(t * 1.1), lamp=v, lampc=mix(RIB, (1, 1, 1), .4)); lx, ly = bp7(X, y, s, 0, 1, *LAMP7); bare34(lambda: herov(c, lx - 118, ly + 85, 296, mood='tired', look=(1, 0), hands=((.10, .02), (lerp(.36, .20, hatup(t)), lerp(-.02, -.34, hatup(t)))))); caphat(c, lerp(lx + 41, lx - 47, hatup(t)), lerp(ly - 7, ly - 246, hatup(t)), 55, -.4 * hatup(t)); corm7(c, lx - 226, ly + 49, 172, t, mood='tired', blink=1.0 if t % 3 > 1.2 else 0, tilt=.08 * math.sin(t * 1.2))
    red5(c, t, v, hz, amp=.8, ins=[(5, me)], moon=(mx, my, 58)); lx, ly = bp7(X, Y, s, 0, 1, *LAMP7); rays7(c, lx + 40, ly, 560, v, t); redlight(c, lx + 40, ly, v, 1500, .08); glow(c, lx + 40, ly, 150, rgb('FFD8CC'), .9 * v)
    k = pop(t, A('m1', 26) - .06); (label7(c, '900 TIMES', 330, 290, 84, k, INK, SUN, -.03), label7(c, 'AN HOUR', 330, 430, 84, k, INK, SUN, -.03)) if k > .02 else None
def s_along(c, t, u, d):
    """Not the only one counting."""
    W4 = W / 4; t0 = 488.0
    for j, i in enumerate((5, 4, 2, 10)):
        a = t0 + (1.0, 1.9, 2.75, 3.5)[j]; on = 1.0 if a - .05 <= t < a + .42 else 0.0; tk = on * (.55 + .4 * math.sin((t - a) * 9)); hull = rgb('FFC93A' if i == 10 else CREW[i]['hull']); c.save(); c.rectangle(j * W4, 0, W4 + 1, H); c.clip(); c.set_source_rgb(*mix(rgb('0B1C44'), hull, .20 + .18 * on)); c.paint(); glow(c, (j + .5) * W4, 420, 520, rgb('FFD27A'), .30 + .30 * on); x = (j + .5) * W4; y = 560 - 14 * on
        if i == 4: crew7(c, 4, x - 92, y + 30, 104, t, talk=tk, look=(.3, -.1), blink=bl(t, 1)); crew7(c, 4, x + 98, y - 8, 104, t, talk=tk, look=(-.1, -.1), blink=bl(t, 2))
        elif i == 10: pearl7(c, x, y, 138, t, True, 'stern', (-.4, 0), talk=tk, blink=bl(t, 1.4))
        else: crew7(c, i, x, y, 138, t, talk=tk, look=(.4, 0), blink=bl(t, i))
        c.restore()
        if j: line(c, [(j * W4, 0), (j * W4, H)], 17, INK)
    for j in range(4):
        a = t0 + (1.0, 1.9, 2.75, 3.5)[j]
        if t >= a - .05: num_pop(c, j + 1, (j + .5) * W4, 230, 230, t - a + .05, SUN, 9)
def horizonring(c, w, t, v, tod='five'):
    for j in range(11):
        q = abs(j - 5) / 5; x = 90 + 174 * j; s = 62 + 62 * q ** 1.4; y = w.hz + 22 + 70 * q ** 1.6
        if 5 == j: continue
        dot7(c, x, y, s, t, j, 1.0, port=1 if j % 2 else -1, flash=.35 * v)
def s_twelve(c, t, u, d):
    """At the count of four, everybody turns on what he has."""
    v = pulse4(t); hz = 470; early = u < 2.2; lk = (0, 0) if u < 1.25 else (-1, .1) if u < 2.2 else (1, .1) if u < 3.2 else (0, .2)
    def back(c):
        w = red5(c, t, v, hz, ins=[(1, lambda c, w, tod: horizonring(c, w, t, v, tod))])
        if v > .05: [(glow(c, 90 + 174 * j, 466 + 50 * (abs(j - 5) / 5) ** 1.6, 84, rgb('FFF0C0'), .8 * v), rays7(c, 90 + 174 * j, 466 + 50 * (abs(j - 5) / 5) ** 1.6, 130, v, t + j, 8, rgb('FFE9A0'))) for j in range(11) if j != 5]
    shutter(c, t, hatup(t), v, back, blink=1.0 if t < 492.35 else bl(t), mood='calm' if t < 492.5 else 'shock' if u < 1.9 else 'happy' if u > 3.4 else 'calm', look=lk)

# ---------------- morning ----------------
RISE = [(230, 300, 330, 3, 1), (560, 250, 300, 3, 2), (1390, 260, 310, 3, 3), (1720, 300, 350, 3, 4), (60, 380, 360, 6, 5), (1870, 380, 380, 6, 6), (1130, 180, 150, 3, 7), (760, 170, 130, 3, 8)]      # the Molars from his boat: x, width, height, row, seed
def molars_(c, w, row, k, t, tod, wet=1.0):
    for x, wd, h, r, sd in RISE:
        if r == row and k > .01:
            y = w.at(row, x, t); up = h * k
            with light_(tod): tooth7(c, x, y + 26 + h * (1 - k) + 30, wd, h + 40, wet=wet, kelp=.7, t=t, seed=sd, sway=.25, lw=10); foam7(c, x, y + 14, wd * 1.05, t + sd, .9, sd, .7)
def dawnscene(c, t, day, k, X=960, s=560, hatup=0.0, boats=True, v=0.0, z=1.0, sun=0.0, him=None, wet=1.0, lampon=0.0, fleet=1.0, me_=True, extra=()):
    """The Molars with him in the middle. day 0..1: from the clear night to the sun; k: how far the tide is out."""
    hz = 520
    for tod, a in (('five', 1.0), ('sun', day)):
        if a < .01 or (tod == 'five' and day > .99): continue
        c.push_group(); sky7(c, tod, hz, t, ((420, 150, 620, 66, 3, 3), (1500, 230, 500, 56, 5, 4)) if tod == 'sun' else ()); sun3(c, 1270, hz + 70 - 150 * sun, 74) if tod == 'sun' else None; w = Sea7(tod, hz, .8, .15)
        def fl_(c, w, tod=tod):
            for j, (x, i, s_) in enumerate(((180, 0, 170), (420, 5, 150), (690, 2, 140), (1180, 4, 140), (1480, 10, 175), (1740, 7, 165))):
                with light_(tod): fish7(c, x, w.at(1, x, t) + 12, s_, t, i % 10, 1 if x < 900 else -1, .02 * math.sin(t + j), win=.9 * (1 - day), lamps=1 - day, pearl=i == 10, name=False, smoke_=.8)
        def me(c, w, tod=tod): y, a_t = float7(w, 4, X, t, .4); light_(tod).__enter__(); (him(c, X, y + 30, s) if him else stay7(c, X, y + 30, s, t, a_t, lamp=lampon, lampc=mix(RIB, (1, 1, 1), .4), who=None)); DAYL()
        w.draw(c, t, [(1, fl_)] * bool(boats) + [(3, lambda c, w, tod=tod: molars_(c, w, 3, k, t, tod, wet))] + [(4, me)] * bool(me_) + [(i_, (lambda c, w, tod=tod, f_=f_: f_(c, w, tod))) for i_, f_ in extra] + [ (6, lambda c, w, tod=tod: molars_(c, w, 6, k, t, tod, wet))]); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def roofhim(c, t, X, y, s, bald=False, up=0.0, tilt=0.0, look=(1, 0), mood='calm', bird=True, hat=True):
    lx, ly = bp7(X, y, s, tilt, 1, *LAMP7); q = s / 760; f = lambda: herov(c, lx - 100 * q, ly + 72 * q, 250 * q, mood=mood, look=look, hands=((.12, -.02), (lerp(.36, .20, up), lerp(-.02, -.34, up)))); (bare34(f) if bald else f())
    if bald and hat: caphat(c, lerp(lx + 34 * q, lx - 40 * q, up), lerp(ly - 6 * q, ly - 208 * q, up), 46 * q, -.4 * up)
    if bird: corm7(c, lx - 200 * q, ly + 40 * q, 150 * q, t, mood='calm')
def s_sunup(c, t, u, d):
    """The sun comes up, the tide goes out, and what he has been lighting all night comes out of the sea."""
    day = ease((t - 496.7) / 1.7); k = .10 * ease((t - A('m2', 8)) / 1.2) + .90 * ease((t - A('m2', 9) - .3) / 2.6); v = pulse4(t) if t < 498 else 0; z = lerp(1.16, 1.0, ease(u / d))
    def him(c, X, y, s): stay7(c, X, y, s, t, .012 * math.sin(t * 1.1), lamp=v, lampc=mix(RIB, (1, 1, 1), .4)); roofhim(c, t, X, y, s, bald=t < 498.6, up=hatup(t) if t < 498 else 0, look=(1, 0) if t < 500.6 else (.2, .9), mood='tired' if t < 498.4 else 'shock' if t > 500.7 else 'calm')
    with Cam(c, z, 960, 560): dawnscene(c, t, day, k, 960, 580, sun=ease((t - 496.7) / 3.2), him=him)
    if v > .02: lx, ly = bp7(960, 640, 580 * z, 0, 1, *LAMP7); redlight(c, lx, ly - 20, v * (1 - day), 900, .04)
def s_faces(c, t, u, d):
    """Nobody says anything."""
    hz = 380; z = lin(u, d, 1.0, 1.07)
    with Cam(c, z, 960, 520):
        sky7(c, 'sun', hz, t, ((500, 130, 560, 60, 3, 3),)); w = Sea7('sun', hz, .6, .15)
        def bs(c, w):
            for j, (x, i) in enumerate(((300, 5), (960, 4), (1620, 8))):
                y, a = float7(w, 5, x, t, .4)
                with light_('sun'): fish7(c, x, y - 10, 700, t, i, 1, a, win=0, lamps=0, smoke_=.8, mood='stern', look=(.15, .25), blink=1.0 if (t + .7 * j) % 1.9 < .12 else 0)
            with light_('sun'): corm7(c, 1080, w.at(5, 960, t) - 395, 150, t, face=1, mood='shock', look=1, blink=1.0 if 1.2 < u < 1.32 else 0)
        w.draw(c, t, [(5, bs)])
def morningview(c, t, hz=560, teeth=((250, 260, 330, 3), (1700, 280, 360, 4)), clouds=((900, 160, 620, 66, 3, 3),), sun=(1240, 90)):
    sky7(c, 'sun', hz, t, clouds); (sun3(c, sun[0], hz - sun[1], 74) if sun else None); w = Sea7('sun', hz, .6, .15); w.draw(c, t, [(3, lambda c, w: [(light_('sun').__enter__(), tooth7(c, x, w.at(3, x, t) + 50, wd, h, wet=.6, kelp=.6, t=t, seed=sd, sway=.2, lw=10), foam7(c, x, w.at(3, x, t) + 14, wd, t, .8, sd, .6), DAYL()) for x, wd, h, sd in teeth])]); return w
def s_d4(c, t, u, d):
    morningview(c, t, 540, ((330, 300, 380, 3), (1620, 260, 300, 4)), sun=(1500, 60))
    with light_('sun'): pearl7(c, 960, 470, 190, t, True, 'stern', (.35, 0), talk=talk('d4', t), blink=bl(t, .6), tilt=.02 * math.sin(t)); rail7(c, t, 900, coil=False, col='FFC93A')
def lid6(c, x, y, r, rot=0.0):
    """The lid of the cookie tin, and what he has painted on it."""
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -r, -r * .82, 2 * r, r * 1.64, r * .22); fill_stroke(c, rgb('4F8FD0'), r * .10); rr(c, -r * .84, -r * .66, r * 1.68, r * 1.32, r * .16); fill_stroke(c, PAPER, r * .06); text(c, '6', 0, r * .50, r * 1.40, RED); [line(c, [(q * r, r * .50), (q * r, r * (.50 + w))], r * .05, RED) for q, w in ((-.16, .14), (.12, .08), (.24, .18))]; c.restore()
def s_no(c, t, u, d):
    """No. But she is now."""
    morningview(c, t, 560, ((170, 260, 340, 5), (1800, 240, 300, 6)), sun=(420, 60)); no = S0('m4') - .05 <= t < Z('m4', 0) + .35; sh = math.sin((t - S0('m4')) * 17) if no else 0; k = pop(t, A('m4', 2) - .15, .28); x, y, r = 760, 470, 185
    with light_('sun'):
        lant7(c, 330, 640, 270, t, .5, RIB, 1.0); hands = ((-1.0, 3.2), (1.0, 3.2)) if k < .02 else ((-1.0, 3.2), (lerp(1.0, 1.75, min(1, k)), lerp(3.0, 1.15, min(1, k)))); bustv(c, x, y, r, t, hands=hands, bends=(1, -1), mood='calm' if t < A('m4', 1) else 'happy', look=(sh, 0), tilt=.05 * sh, front=(True, False)); corm7(c, 1580, 884, 320, t, face=-1, mood='calm' if k < .5 else 'happy', look=0)
        if k > .02: lx, ly = x + lerp(1.0, 2.35, min(1, k)) * r, y + lerp(3.4, .55, min(1, k)) * r; lid6(c, lx, ly, 175, .06 + .03 * math.sin(t * 5)); c.arc(lx - 140, ly + 96, 46, 0, 2 * math.pi); fsq(c, EMBER, 18)
        rail7(c, t, 900, coil=False)
def reach7(c, a, h, r, sk='D99C78', coat='FFC93A'):
    """A yellow sleeve and an open hand, held out to somebody."""
    q = math.atan2(h[1] - a[1], h[0] - a[0]); e = joint(*a, *h, r * 1.15, r * 1.10, 1); c.save(); c.translate(*h); c.rotate(q + math.pi / 2 + .12); palm7(c, 0, -r * .10, r * 1.0, rgb(sk)); c.restore()
    for w_, col in ((r * .66, INK), (r * .45, rgb(coat))): line(c, [a, e, (h[0] - math.cos(q) * r * .18, h[1] - math.sin(q) * r * .18)], w_, col)
def s_d5(c, t, u, d):
    """Her hand, over the water between the two boats."""
    morningview(c, t, 540, ((960, 210, 240, 7),), sun=(1500, 60)); k = ease((t - A('d5', 2) + .5) / .5)
    with light_('sun'):
        pearl7(c, 470, 460, 165, t, True, 'smile' if u > .8 else 'stern', (1, .1), talk=talk('d5', t), blink=bl(t, .9)); reach7(c, (640, 760), (lerp(660, 985, k), lerp(900, 690, k)), 165); bustv(c, 1480, 480, 165, t, mood='calm', look=(-1, .4 if k > .5 else 0), blink=bl(t, .2)); corm7(c, 1790, 884, 260, t, face=-1, mood='calm')
        c.save(); c.rectangle(-20, 0, 860, H); c.clip(); rail7(c, t, 900, coil=False, col='FFC93A'); c.restore(); c.save(); c.rectangle(1130, 0, 900, H); c.clip(); rail7(c, t + 1, 900, coil=False); c.restore(); [(line(c, [(q, 868), (q, H + 20)], 14, INK)) for q in (840, 1130)]
# ---------------- he stays put ----------------
def cloudthink(c, x, y, k, dots, draw):
    if k < .02: return
    c.save(); c.translate(x, y); c.scale(k, k); B = ((-210, 40, 150), (-60, -110, 170), (130, -110, 170), (240, 40, 150), (110, 130, 160), (-90, 130, 160)); [(c.arc(q, w, r_, 0, 2 * math.pi), fill_stroke(c, PAPER, 13)) for q, w, r_ in tuple(dots) + B]; [(c.arc(q, w, r_ - 7, 0, 2 * math.pi), fillc(c, PAPER)) for q, w, r_ in B]; draw(c); c.restore()
def s_wanted(c, t, u, d):
    """All he has wanted, for five nights, and it is right over there."""
    hz = 560; sky7(c, 'sun', hz, t, ((1300, 150, 560, 60, 3, 3),)); w = Sea7('sun', hz, .55, .15)
    with light_('sun'): harbor7(c, -300, hz + 6, .66, t, 0, mine=1.0, boats=0)
    w.draw(c, t); up = out_back((t - A('m5', 5)) / .22, 2.2) if t > A('m5', 5) else 0
    with light_('sun'): backv(c, 1130, 600, 180, t, lit=1.0, tilt=-.05); corm7(c, 820, 892, 290, t, face=-1, mood='calm'); rail7(c, t, 906, coil=False)
    cloudthink(c, 1570, 300, pop(u, .25, .24) * .72, ((-330, 190, 26), (-420, 260, 16)), lambda c: (glow(c, 20, 0, 260, rgb('FFD98A'), .8), toaster7(c, 20, 90, 300, t, up)))
def s_tide(c, t, u, d):
    """What happens tonight if nobody is here: the rocks go under, the light goes out, and somebody comes."""
    k = 1 - ease((t - A('m5', 11) + .1) / 1.5); day = 1 - ease((t - A('m5', 17) + .1) / 1.3); go = clamp((t - 520.9) / 2.6)
    def ship(c, w, tod): x = lerp(-150, 560, go); dot7(c, x, w.at(2, x, t) + 14, 120, t, 3, 1.0)
    dawnscene(c, t, day, k, boats=False, me_=False, sun=1.0 - .9 * ease((t - 518.6) / 1.4), extra=[(2, ship)] if go > 0 else ())
    if day < .3 and k < .05: [foam7(c, x, y, w_, t + i, .5 * (1 - day), i, .7) for i, (x, y, w_) in enumerate(((820, 720, 260), (1160, 700, 240), (1480, 726, 260), (1020, 830, 300)))]
    q = pop(t, A('m5', 24) - .05); (text(c, '?', 1150, 520, 300 * min(1.1, q), rgb('C9D6F4'), stroke=26) if q > .02 else None)
def s_tell5(c, t, u, d):
    """He points at the side of his boat, as if that explained it. It does."""
    morningview(c, t, 520, ((260, 260, 320, 5), (1690, 250, 300, 6)), sun=(1420, 50)); a1, a2 = A('m5', 34), A('m5', 35)
    with light_('sun'):
        bustv(c, 960, 340, 158, t, hands=((-1.35, 1.9), (1.35, 1.9)), bends=(1, -1), mood='happy' if t > a1 - .1 else 'calm', look=(-.6, .1), blink=bl(t)); corm7(c, 1420, 640, 270, t, face=-1, mood='calm'); y = 660 + 4 * math.sin(t * 1.1); c.rectangle(-20, y + 34, W + 40, 600); fsq(c, RED, 14); c.rectangle(-20, y - 26, W + 40, 64); fsq(c, CREAM, 14)
        for word, x, a in (('STAY', 720, a1), ('PUT', 1230, a2)): q = math.exp(-max(0, t - a) * 2.6) if t > a else 0; c.save(); c.translate(x, y + 212); c.scale(1 + .14 * q, 1 + .14 * q); glow(c, 0, -50, 280, SUN, .8 * q) if q > .03 else None; text(c, word, 0, 0, 200, mix(rgb('FFF3DC'), SUN, q), stroke=14, track=8); c.restore()
def s_long(c, t, u, d):
    """For a long time."""
    hz = 500; z = lin(u, d, 1.0, 1.10)
    with Cam(c, z, 960, 520):
        sky7(c, 'sun', hz, t, ((400, 150, 620, 66, 3, 6),)); Sea7('sun', hz, .6, .15).draw(c, t)
        with light_('sun'): pearl7(c, 960, 520, 285, t, True, 'stern' if u < 1.75 else 'smile', (-.3 if u < 1.2 else -.05, .02), blink=1.0 if .85 < u < .97 or 1.68 < u < 1.80 else 0)
T_KEY = Z('m6', 12) + .05      # her engine goes off; the sound reads these, too
T_OFF = [A('m7', 4) + .10, A('m7', 8) + .10, 533.95, 534.35, 534.70, 535.00, 535.28, 535.55, 535.85, 536.20]
def s_key(c, t, u, d):
    """OFF."""
    c.set_source_rgb(*rgb('A9713F')); c.paint(); [line(c, [(0, q), (W, q + 5)], 7, rgb('8E5C34')) for q in range(70, H, 150)]; glow(c, 1500, 100, 1100, rgb('FFE2A8'), .5); on = 1 - ease((t - T_KEY) / .10); j = 3.2 * on; c.save(); c.translate(j * math.sin(t * 71), j * math.sin(t * 63)); z = lin(u, d, 1.0, 1.07)
    with Cam(c, z, 900, 480):
        rr(c, 330, 150, 1260, 640, 40); fill_stroke(c, rgb('2F4A86'), 15); [(c.arc(q, w, 13, 0, 2 * math.pi), fill_stroke(c, rgb('8D99BE'), 7)) for q in (380, 1540) for w in (200, 740)]; text(c, 'ENGINE', 760, 270, 78, PAPER)
        c.arc(1280, 440, 170, 0, 2 * math.pi); fill_stroke(c, PAPER, 14); [line(c, [(1280 + math.cos(q) * 128, 440 + math.sin(q) * 128), (1280 + math.cos(q) * 152, 440 + math.sin(q) * 152)], 9, INK) for q in [math.pi * (.8 + .2 * i) for i in range(8)]]; q = math.pi * (.80 + 1.0 * on + .02 * on * math.sin(t * 40)); line(c, [(1280, 440), (1280 + math.cos(q) * 122, 440 + math.sin(q) * 122)], 14, RED); c.arc(1280, 440, 18, 0, 2 * math.pi); fillc(c, INK)
        c.arc(1280, 700, 30, 0, 2 * math.pi); fill_stroke(c, mix(rgb('2A5A3E'), rgb('6AF0A0'), on), 9); (glow(c, 1280, 700, 130, rgb('6AF0A0'), .8 * on) if on > .02 else None)
        text(c, 'ON', 900, 420, 62, mix(rgb('8FA2D4'), SUN, on)); text(c, 'OFF', 560, 420, 62, mix(SUN, rgb('8FA2D4'), on)); a = lerp(-.62, .62, on); c.arc(740, 560, 104, 0, 2 * math.pi); fill_stroke(c, rgb('8D99BE'), 13); c.save(); c.translate(740, 560); c.rotate(a); rr(c, -13, -84, 26, 120, 8); fillc(c, INK); rr(c, -20, -190, 40, 130, 14); fill_stroke(c, SUN, 11); c.arc(0, -232, 62, 0, 2 * math.pi); fill_stroke(c, SUN, 13); c.arc(0, -232, 24, 0, 2 * math.pi); fill_stroke(c, rgb('2F4A86'), 10); c.restore()
        hx, hy = 740 + math.sin(a) * 232, 560 - math.cos(a) * 232; c.save(); c.translate(hx + 26, hy + 40); c.rotate(.55 + .35 * a); [line(c, [(0, 60), (40, 900)], w_, col) for w_, col in ((250, INK), (208, rgb('FFC93A')))]; line(c, [(-100, 170), (112, 158)], 52, INK); line(c, [(-96, 170), (108, 158)], 30, rgb('E0A81E')); oval(c, 0, 40, 92, 100); fill_stroke(c, rgb('D99C78'), 16); [(line(c, [(q, 10), (q * .9 - 8, -78)], 54, INK), line(c, [(q, 10), (q * .9 - 8, -76)], 30, rgb('D99C78'))) for q in (-56, -8, 40)]; c.restore()
    c.restore()
def s_off(c, t, u, d):
    """One after the other, until one hears only the water."""
    hz = 400; z = lin(u, d, 1.08, 1.0)
    with Cam(c, z, 960, 560):
        sky7(c, 'sun', hz, t, ((500, 130, 560, 60, 3, 3),)); w = Sea7('sun', hz, .7, .15); O = [4, 2, 0, 6, 8, 5, 9, 1, 7, 3]; pos = [(5, 470, 440), (5, 960, 450), (5, 1450, 440), (3, 180, 300), (3, 1740, 300), (3, 560, 290), (3, 1370, 290), (5, 20, 440), (5, 1900, 440), (3, 965, 290)]
        def row(r):
            def f(c, w):
                for j, (rw, x, s_) in enumerate(pos):
                    if rw != r: continue
                    off = ease((t - T_OFF[j]) / .12); sh = (1 - off) * 1.6 * math.sin(t * 58 + j); y, a = float7(w, r, x, t, .45); k = clamp((t - T_OFF[j]) / .9); i = O[j]
                    with light_('sun'): fish7(c, x + sh, y + s_ * .05 - (60 if r == 5 else 10), s_, t, i, 1 if x < 960 else -1, a + .03 * math.exp(-max(0, t - T_OFF[j]) * 3) * math.sin((t - T_OFF[j]) * 12) * (t > T_OFF[j]), win=0, lamps=0, smoke_=1 - off, mood='stern' if off < .5 else 'smile', look=(.2, 0))
                    if 0 < k < 1: v0 = i % 3; mx = (.06, -.12, -.34)[v0] * s_ * (1 if x < 960 else -1); c.new_path(); c.save(); c.translate(x + mx, y - s_ * .80 - 70 * k); c.scale(1.5, 1); c.arc(0, 0, 12 + 30 * k, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, .85 * (1 - k)); c.set_line_width(11 * (1 - k) + 2); c.stroke()
            return f
        w.draw(c, t, [(3, row(3)), (5, row(5))])
def s_worst(c, t, u, d):
    """The same pin as on the third day. This time it is true."""
    def over(c):
        for j in range(11): a = j * 2 * math.pi / 11 + .2; x, y = MOL[0] + 330 * math.cos(a), MOL[1] + 20 + 215 * math.sin(a); i = 10 if j == 0 else j - 1; top7(c, x, y, 86, math.atan2(MOL[0] - x, -(MOL[1] + 20 - y)), t, him=False, col='FFC93A' if i == 10 else CREW[i]['hull'])
        pin7(c, MOL[0], MOL[1] + 6, 118, pop(t, A('m8', 3) - .05, .28), 'E8354A', word='YOU ARE HERE', size=.60)
    chart7(c, t, MOL[0] + 40, MOL[1] - 10, lin(u, d, 1.45, 1.62), over=over, buoy=0)
def s_dead5(c, t, u, d):
    """The engine has found a use."""
    c.set_source_rgb(*rgb('4A3A4A')); c.paint(); [line(c, [(q, 0), (q, H)], 8, rgb('3C2E3E')) for q in range(40, W, 170)]; glow(c, 1500, 60, 1000, rgb('FFD9A0'), .55); c.rectangle(-20, 850, W + 40, 300); fill_stroke(c, rgb('7A5638'), 13); engine7(c, 940, 690, 560, t, 0, on=0, needle=0); corm7(c, 900, 412, 290, t, face=1, mood='tired', blink=1.0, tilt=.06 * math.sin(t * 1.4)); [text(c, 'Z', 1080 + 70 * v + 14 * math.sin(v * 7 + z), 250 - 120 * v, 40 + 46 * v, rgb('DDE4FF'), stroke=8) for z in range(3) for v in (((t * .55 + z / 3) % 1),) if v < .92]
def s_safe2(c, t, u, d):
    """The same blanket, the same mug, and the same words as on the first night."""
    z = lerp(1.95, 1.0, ease(u / (d - .5))); hz = 540
    with Cam(c, z, 760, 640):
        sky7(c, 'sun', hz, t, ((420, 150, 620, 66, 3, 3), (1500, 230, 500, 56, 5, 4))); sun3(c, 1430, hz - 90, 74); w = Sea7('sun', hz, .55, .15); X, S_ = 960, 720
        def who(c): c.save(); c.translate(-.22, -.10); c.scale(.0026, .0026); quilt7(c, t, 'happy', (0, .2), 1.0); c.restore()
        def far(c, w):
            for j, (x, i, s_) in enumerate(((120, 0, 230), (400, 5, 210), (1330, 4, 210), (1580, 10, 240), (1830, 7, 230))):
                with light_('sun'): fish7(c, x, w.at(2, x, t) + 14, s_, t, i % 10, 1 if x < 900 else -1, .02 * math.sin(t + j), win=0, lamps=0, pearl=i == 10, name=False, smoke_=0, mood='happy')
        def me(c, w): y, a = float7(w, 5, X, t, .4); light_('sun').__enter__(); stay7(c, X, y - 96, S_, t, a, who=who, lamp=0, lampc=RIB, front=lambda c: corm7(c, .16, -.535, .24, t, mood='happy', blink=1)); DAYL()
        w.draw(c, t, [(2, far), (3, lambda c, w: molars_(c, w, 3, 1.0, t, 'sun', .2)), (5, me)])
        if u > .6: [text(c, 'Z', 830 + 60 * v, 470 - 110 * v, 26 + 30 * v, PAPER, stroke=6) for q in range(3) for v in (((t * .5 + q / 3) % 1),) if v < .92]
# ---------------- night six: twelve lights ----------------
T_LIT = [547.60 + .085 * j for j in range(12)]      # when each of the twelve goes on
def garland7(c, a, b, t, on=1.0, n=9, sag=60, seed=0):
    P = sagline(a, b, sag, 24); line(c, P, 5, INK); COLS = ('FF6A5A', 'FFC93A', '6AD0FF', '8AE08A')
    for i in range(1, n): q = P[int(24 * i / n)]; g = .65 + .35 * math.sin(t * 3 + i * 1.7 + seed); c.arc(q[0], q[1] + 12, 9, 0, 2 * math.pi); fillc(c, mix(rgb('4A4A6A'), rgb(COLS[(i + seed) % 4]), on)); glow(c, q[0], q[1] + 12, 40, rgb(COLS[(i + seed) % 4]), .75 * g * on) if on > .02 else None
def redlant(c, x, y, s, t, on): lant7(c, x, y, s, t, on, RIB, 1.0, 0)
def six_(c, t, hz=540, amp=.6): sky7(c, 'six', hz, t); moon7(c, 1600, 170, 60); return Sea7('six', hz, amp, .15)
def s_six(c, t, u, d):
    """Every one of them has tied something red around a lamp."""
    z = lerp(1.25, 1.0, ease(u / 2.6)); hz = 540
    with Cam(c, z, 960, 560):
        w = six_(c, t, hz); v = max(pulse4(t), 0); B = ((150, 0, 250, 2), (450, 5, 235, 2), (730, 2, 220, 1), (1240, 4, 225, 1), (1480, 10, 250, 2), (1790, 7, 245, 2), (250, 8, 400, 5), (1690, 9, 400, 5), (300, 1, 150, 0), (590, 3, 150, 0), (1370, 6, 150, 0))
        def boats(rw):
            def f(c, w):
                for j, (x, i, s_, r) in enumerate(B):
                    if r != rw: continue
                    on = ease((t - T_LIT[1 + j]) / .10); y, a = float7(w, r, x, t, .4)
                    with light_('six', .84): fish7(c, x, y + s_ * .05 - (40 if r == 5 else 0), s_, t, i % 10, 1 if x < 960 else -1, a, win=.9, lamps=0, pearl=i == 10, name=r == 5, smoke_=0, mood='happy')
                    fc = 1 if x < 960 else -1; lx, ly = x + fc * s_ * (-.27 if i % 3 == 0 and i != 10 else .33), y - s_ * .40 - (40 if r == 5 else 0); redlant(c, lx, ly, s_ * .20, t, .15 + .85 * on); glow(c, lx, ly, s_ * .62, RIB, .8 * on); shine7(c, w, x, t, mix(RIB, (1, .6, .5), .4), .55 * on, .16, 10, j, y0=y + 10, y1=y + 130)
            return f
        def me(c, w):
            y, a = float7(w, 4, 960, t, .4); on = 1.0
            with light_('six', .90): stay7(c, 960, y + 26, 560, t, a, win=.9, lamp=max(.55, v), lampc=mix(RIB, (1, 1, 1), .35), who=lambda c: (herov(c, -.13, -.10, .36, mood='happy', look=(1, 0), hands=((-.15, .19), (.22, -.02))), herov(c, -.34, -.10, .30, mood='happy') if False else None)); corm7(c, 960 + 30, y + 26 - 300, 130, t, mood='happy')
            lx, ly = bp7(960, y + 26, 560, a, 1, *LAMP7); glow(c, lx + 16, ly, 300, RIB, .85); rays7(c, lx + 16, ly, 260 + 160 * v, .35 + .65 * v, t); shine7(c, w, 1100, t, mix(RIB, (1, .6, .5), .4), .8, .2, 16, 3, y0=y + 40)
        w.draw(c, t, [(0, boats(0)), (1, boats(1)), (2, boats(2)), (4, me), (5, boats(5))])
        for k, (a, b) in enumerate((((150, 372), (450, 380)), ((450, 380), (730, 392)), ((1200, 392), (1480, 372)), ((1480, 372), (1790, 372)))): garland7(c, a, b, t, 1.0, 8, 44, k)
    num_pop(c, 12, 960, 190, 240, t - A('m9', 11) + .03, SUN, 9)
def s_sub(c, t, u, d):
    """Supper on the worst spot of the coast."""
    hz = 470; w = six_(c, t, hz); w.draw(c, t, [(1, lambda c, w: [(dot7(c, x, w.at(1, x, t) + 10, 66, t, i, 1.0), glow(c, x, w.at(1, x, t) - 30, 90, RIB, .8)) for i, x in enumerate((90, 330, 560, 800, 1040, 1290, 1530, 1790))])]); up = out_back((t - A('m10', 8)) / .22, 2.4) if t > A('m10', 8) else 0; hop = -10 * abs(math.sin(t * 5)); wave_ = math.sin(t * 7)
    [garland7(c, (q, 60), (q + 640, 60), t, 1.0, 10, 90, j) for j, q in enumerate((-20, 620, 1260))]
    with light_('six', .94):
        bustv(c, 1060, 500 + .3 * hop, 165, t, hands=((-1.60, -.55 + .05 * math.sin(t * 2)), (.9, 3.0)) if u < 2.3 else ((-1.0, 3.2), (1.75 + .15 * wave_, -.5)), bends=(1, -1), mood='happy', look=(0, 0)); (redlant(c, 1060 - 1.60 * 165, 500 - .55 * 165 + 150, 210, t, 1.0), c.arc(1060 - 1.60 * 165, 500 - .55 * 165 + 8, 42, 0, 2 * math.pi), fsq(c, EMBER, 18)) if u < 2.3 else redlant(c, 640, 812, 170, t, 1.0); pearl7(c, 1680, 510, 150, t, True, 'smile', (-.6, .1), blink=bl(t)); corm7(c, 1395, 884, 270, t, face=1 if u < 2.6 else -1, mood='happy' if t > A('m10', 8) else 'calm'); rail7(c, t, 900, coil=False); toaster7(c, 805, 870, 190, t, up)
    glow(c, 800, 200, 900, rgb('FFB070'), .10)

# ---------------- on Tuesday ----------------
def tender7(c, x, y, s, t, hang=None, drop=0.0):
    """The Coast Guard's buoy tender: a black hull, a white house, a crane. hang(c): what the crane holds, at its hook."""
    c.save(); c.translate(x, y); c.scale(s, s); f7 = lambda q, k=1.0: fsq(c, q, .0075 * k)
    c.rectangle(-.34, -.36, .30, .22); f7('FFFFFF'); c.rectangle(-.30, -.47, .22, .11); f7('FFFFFF'); [(c.rectangle(-.285 + .052 * i, -.445, .036, .045), fsq(c, '2C4A7A', .005)) for i in range(4)]; [(c.arc(-.30 + .06 * i, -.25, .014, 0, 2 * math.pi), fsq(c, '2C4A7A', .005)) for i in range(5)]; c.rectangle(-.40, -.44, .055, .20); f7('E8B45C'); line(c, [(-.19, -.47), (-.19, -.66)], .014, INK); line(c, [(-.25, -.60), (-.13, -.60)], .008, INK)
    HU = lambda: (c.new_path(), c.move_to(-.50, -.15), c.line_to(.30, -.15), c.curve_to(.40, -.16, .47, -.20, .53, -.25), c.curve_to(.51, -.14, .47, -.02, .42, .08), c.line_to(-.46, .08), c.curve_to(-.49, .02, -.50, -.08, -.50, -.15), c.close_path()); HU(); f7('22283E'); c.save(); HU(); c.clip(); c.rectangle(-.6, .02, 1.3, .1); fillc(c, 'A8323C'); line(c, [(-.6, .018), (.7, .018)], .008, PAPER); c.restore(); text(c, 'COAST GUARD', -.10, -.045, .070, PAPER, track=.004); c.new_path(); c.move_to(-.50, -.155); c.line_to(.30, -.155); c.curve_to(.40, -.165, .47, -.205, .53, -.255); c.set_source_rgb(*INK); c.set_line_width(.022); c.stroke()
    a, b, e = (.06, -.16), (.06, -.42), (.62, -.70)      # the crane
    for w_, q in ((.050, INK), (.034, rgb('F0C870'))): line(c, [a, b], w_, q); line(c, [b, e], w_, q)
    line(c, [(.06, -.42), (.02, -.56), e], .006, INK); line(c, [e, (.62, -.60 + drop)], .007, INK); c.arc(.62, -.70, .018, 0, 2 * math.pi); f7('8D99BE', .8); c.restore()
    if hang: hang(c, x + .62 * s, y + (-.60 + drop) * s)
def block7(c, x, y, s, rot=0.0):
    """Six tons of concrete."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.rectangle(-.5, 0, 1.0, .62); fsq(c, 'A8AAB4', .045); c.rectangle(.24, .02, .24, .58); fillc(c, Q('8A8C98')); c.new_path(); c.arc(0, 0, .12, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.10); c.stroke(); text(c, '6 TONS', -.04, .42, .26, INK); [(c.arc(q, w, .02, 0, 2 * math.pi), fillc(c, Q('8A8C98'))) for q, w in ((-.4, .12), (-.3, .52), (.1, .10), (-.12, .54))]; c.restore()
def s_tender(c, t, u, d):
    """Chained to six tons of concrete, and this time somebody has looked."""
    hz = 560; j = A('m11', 14) + .05; v = t - j; sky7(c, 'bright', hz, t, ((420, 150, 520, 70, 3, 6), (1500, 230, 460, 60, 5, 5))); w = Sea7('bright', hz, .7, .2); X, Y, s = 700, 800, 1010; bob = 6 * math.sin(t * .9); hx, hy = X + .62 * s, Y + bob - .60 * s; low = 30 * ease((t - A('m11', 9)) / 1.2)
    q = ease(1 + v / .5) if v < 0 else 1; bx = X + .30 * s + 80 * q + (250 * v if v > 0 else 0); by = Y + bob - .195 * s - 93 - 14 * math.sin(math.pi * clamp(1 + v / .5)) + (1050 * v * v if v > 0 else 0)
    def ship(c, w):
        with light_('bright'): tender7(c, X, Y + bob, s, t); buoy7(c, hx, hy + 372 + low, 330, t, .03 * math.sin(t * 1.4), 0, rust=0, sub=1.0, broken=False, chainlen=.02); line(c, [(hx, hy), (hx, hy + 60 + low)], 9, INK)
        b0 = (hx + 4, hy + 372 + low + 330 * .46); (chain7(c, sagline(b0, (bx + 5, by - 8), 70 if v < 0 else 20), 10, False) if by < 1000 else None)
        with light_('bright'): block7(c, bx, by, 150, .05 * q + (1.0 * v if v > 0 else 0)) if by < 900 else None
    w.draw(c, t, [(4, ship)]); splash(c, X + .30 * s + 250, 850, clamp((v - .50) / 1.1), 1.35) if .50 < v < 1.6 else None
    k = pop(t, A('m11', 11) - .08, .22); (label7(c, 'THE BOTTOM OF THE CHAIN', 470, 180, 1, 0) if False else None)
def s_checked(c, t, u, d):
    """He pulls. The buoy stays where it is, and the boat does not."""
    hz = 560; T_ = (A('m11', 19) - .06, A('m11', 20) - .06); q = sum(math.exp(-((t - a - .12) / .16) ** 2) for a in T_); kick = sum((1 - math.exp(-max(0, t - a) * 5)) * 60 for a in T_); sky7(c, 'bright', hz, t, ((420, 150, 520, 70, 3, 6), (1500, 230, 460, 60, 5, 5))); w = Sea7('bright', hz, .6, .2); X = 480 + kick; bx = 1390
    def me(c, w):
        y, a = float7(w, 4, X, t, .4); light_('bright').__enter__(); stay7(c, X, y + 40, 900, t, a - .03 * q); hx, hy = X + 372, y - 268; herov(c, hx, hy, 330, hands=((.24, .02), (.30, .05)), lean=-.10 - .34 * q, mood='cross' if q > .2 else 'smug' if t > T_[1] + .5 else 'calm', look=(1, 0), feet=((-.06, 0), (.14, 0))); sh = (hx + 100 - 120 * q, hy - 178 + 20 * q); by = w.at(4, bx, t); tie(c, sh, (bx - 100, by - 150), 90 * (1 - q) + 4, 12); DAYL()
    w.draw(c, t, [buoy_on(4, bx, 620, t, 0.0, 'bright', bird=None, lean=-.035 * q, refl=False, rust=0, broken=False), (4, me)])
    for i, a in enumerate(T_): k = pop(t, a, .2); check7(c, 1560 + 150 * i, 250, 70 * k) if k > .02 else None
def s_moved(c, t, u, d):
    """Moved in, with everything one needs."""
    hz = 640; sky7(c, 'bright', hz, t, ((420, 170, 520, 70, 3, 6), (1560, 260, 460, 60, 5, 5))); w = Sea7('bright', hz, .7, .2); w.draw(c, t, upto=5); a = .010 * math.sin(t * 1.1); k = ease(u / .4)
    with light_('bright'):
        c.save(); c.translate(960, 1500); c.rotate(a); buoy7(c, 0, 0, 1080, t, 0, fl(t), rust=0, broken=False); y0 = -1080 * .935
        [(line(c, [(k_ * 80, y0 + 150), (k_ * 300, y0 + 22)], w_, q_)) for k_ in (-1, 1) for w_, q_ in ((34, INK), (16, Q('8D99BE')))]; rr(c, -370, y0 + 2, 740, 38, 10); fsq(c, 'B9784A', 12); [line(c, [(q_, y0 + 8), (q_, y0 + 34)], 6, Q('8A5230')) for q_ in range(-300, 340, 90)]; rr(c, -120, y0 - 12, 260, 18, 8); fsq(c, '5AA88C', 9)
        corm7(c, -10, y0 - 10, 420, t, face=1, mood='rent', look=1 if u > .5 else 0, blink=1.0 if 1.5 < u < 1.62 else 0); c.save(); c.translate(255, y0 + 6); c.scale(84, 84); case7b(c); c.restore()
        c.save(); c.translate(-275, y0 + 4); rr(c, -36, -58, 72, 60, 10); fsq(c, 'C9683A', 9); [(line(c, [(0, -58), (q * 34, -120 + 14 * abs(q))], 12, INK), line(c, [(0, -58), (q * 34, -120 + 14 * abs(q))], 6, rgb('4E9A4E'))) for q in (-1, 0, 1)]; [(c.arc(q * 34, -126 + 14 * abs(q), 17, 0, 2 * math.pi), fsq(c, col, 7)) for q, col in ((-1, 'FFC93A'), (0, 'E8506A'), (1, 'FFF3DC'))]; c.restore()
        c.restore()
def case7b(c):
    rr(c, -1.0, -1.25, 2.0, 1.25, .2); fsq(c, '8A5230', .12); c.new_path(); c.arc(0, -1.25, .32, math.pi, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(.16); c.stroke(); rr(c, -.18, -.80, .36, .28, .06); fsq(c, SUN, .08); [line(c, [(q, -1.2), (q, -.05)], .07, Q('6A3E24')) for q in (-.66, .66)]

# ---------------- in, out, and yours ----------------
def s_hooks(c, t, u, d):
    """The board, one evening later. The last seconds belong to the light outside."""
    c.set_source_rgb(*rgb('7FA8A2')); c.paint(); [line(c, [(q, 0), (q, H)], 5, rgb('6A938E')) for q in range(30, W, 104)]; g = cairo.LinearGradient(W, 0, 700, 900); g.add_color_stop_rgba(0, 1, .70, .42, .60); g.add_color_stop_rgba(1, 1, .7, .4, 0); c.set_source(g); c.paint(); k3 = clamp((t - A('m12', 11) + .30) / .32); a = A('m12', 12) - .02; sw = .30 * math.exp(-max(0, t - a) * 1.5) * math.sin((t - a) * 8) if t > a else 0; e = ease((t - A('m12', 9) + .3) / 1.8); bs, bx, by = .84, 590, 440; v = pulse4(t)
    with Look(c, lerp(740, 960, e), lerp(500, 540, e), lerp(1.24, 1.0, e), 0, box=(0, 0, W, H)):
        x0, y0, x1, y1 = 1440, 130, 1850, 690; c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); sky7(c, 'eve', 470, t, ((1650, 230, 260, 40, 3, 2),)); w = Sea7('eve', 470, .5, .15, bottom=760)
        def out(c, w):
            with light_('eve'): stay7(c, 1590, w.at(2, 1590, t) + 10, 190, t, .02 * math.sin(t), win=.9); buoy7(c, 1745, w.at(2, 1745, t) + 6, 130, t, .015 * math.sin(t * 1.1), v, rust=0, broken=False, bird=on_top(t, .42, mood='calm'))
            shine7(c, w, 1745, t, mix(RIB, (1, .6, .5), .4), .8 * v, .12, 10, 4)
        w.draw(c, t, [(2, out)]); c.restore(); rr(c, x0, y0, x1 - x0, y1 - y0, 12); c.set_source_rgb(*INK); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgb(*rgb('F2EADA')); c.set_line_width(22); c.stroke(); line(c, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 24, INK); line(c, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 12, rgb('F2EADA')); c.rectangle(x0 - 36, y1 + 8, x1 - x0 + 72, 28); fill_stroke(c, rgb('F2EADA'), 9)
        q1, q2 = math.exp(-max(0, t - A('m12', 9)) * 2.4) * (t > A('m12', 9)), math.exp(-max(0, t - A('m12', 10)) * 2.4) * (t > A('m12', 10)); board7(c, bx, by, bs, t, mine='put' if t > a else None, third=k3, swing=sw + .025 * math.sin(t * 1.3), all_out=0)
        for q, x, s_ in ((q1, bx - 240 * bs, 'IN'), (q2, bx + 360 * bs, 'OUT')):
            if q > .02: glow(c, x, by - 238 * bs, 190, SUN, .9 * q); text(c, s_, x, by - 205 * bs, 104 * bs * (1 + .16 * q), mix(PAPER, SUN, q), stroke=12)
        if a - .02 < t < a + .5: q = (t - a) / .5; [line(c, [(bx + 787 * bs + math.cos(r) * (120 + 130 * q), 460 + math.sin(r) * (130 + 130 * q)), (bx + 787 * bs + math.cos(r) * (160 + 170 * q), 460 + math.sin(r) * (170 + 170 * q))], 9, SUN, 1 - q) for r in [math.pi * i / 6 for i in range(12)]]
    redlight(c, 1745, 380, v * .75, 1700, .06)
a_ = lambda k, i, d=.10: A(k, i) - d
SHOTS_C = [(CS[5], card5), (a_('n5a', 2), s_right), (a_('n5a', 11), s_wind), (a_('n5a', 19), s_bigger), (S0('n5b') - .12, s_drift5), (a_('n5b', 13), s_window), (a_('n5b', 22), s_toast), (S0('n5c') - .12, s_lights), (a_('n5c', 16), s_eleven), (a_('n5c', 20), s_getyou), (S0('n5d') - .12, s_yell), (a_('n5d', 4), s_nobody), (a_('n5d', 9), s_know),
           (S0('n5e') - .12, s_kid), (a_('n5e', 9), s_see5), (a_('n5e', 21), s_nosee5), (S0('n5f') - .15, s_under), (S0('n5g') - .12, s_anch), (a_('n5g', 5), s_seven), (a_('n5g', 25), s_twenty), (a_('n5g', 40), s_one7), (S0('n5h') - .15, s_choice), (S0('n5i') - .15, s_letgo5), (S0('n5j') - .12, s_falls), (a_('n5j', 6), s_behind5), (a_('n5j', 14), s_ask), (S0('n5k') - .35, s_does),
           (S0('n5l') - .15, s_dark5), (a_('n5l', 5), s_mirror), (a_('n5l', 23), s_ribbon), (S0('n5m') - .15, s_rhythm), (a_('n5m', 22), s_heart), (a_('n5m', 29), s_hat), (S0('e1') - .6, s_count5), (T_OWN - .05, s_flash1), (S0('n5n') - .12, s_first), (S0('n5o') - .15, s_first2), (S0('n5p') - .10, s_turns), (S0('n5q') - .15, s_next), (S0('n5r') - .16, s_job),
           (S0('m1') - .15, s_wait), (a_('m1', 21), s_keep), (a_('m1', 31), s_along), (491.96, s_twelve), (S0('m2') - .12, s_sunup), (S0('m3') - .15, s_faces), (S0('d4') - .15, s_d4), (S0('m4') - .14, s_no), (S0('d5') - .14, s_d5),
           (S0('m5') - .14, s_wanted), (a_('m5', 8), s_tide), (a_('m5', 29), s_tell5), (S0('m6') - .14, s_long), (a_('m6', 8), s_key), (S0('m7') - .12, s_off), (S0('m8') - .14, s_worst), (a_('m8', 9), s_dead5), (a_('m8', 13), s_safe2),
           (S0('m9') - .15, s_six), (S0('m10') - .14, s_sub), (S0('m11') - .14, s_tender), (a_('m11', 15), s_checked), (a_('m11', 21, .15), s_moved), (S0('m12') - .15, s_hooks)]
