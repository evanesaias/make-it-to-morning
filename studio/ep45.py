"""Episode 45. A slot canyon. There is a tree stuck between the walls thirty feet over his head, and his feet just got wet. Do not run: up is the way out. "Whatever put that tree up there is coming back." The storm is twenty-five miles away and the sky is blue. He sits on a ledge all night next to a pack rat and looks at the trees: all the same distance apart. At midnight one of them bends, nothing is touching it, it breaks, and something groans that is not the water. Somebody with a light pulls a red ribbon across, back and forth, and ties it tight. In the morning whoever put the trees up there is back: an old lady with a needle as long as a telephone pole. From above one sees what they are. Somebody stitched it closed. "Keep your voice down."
For people who watch twice: the first line about what is coming back is true twice. The bucket he sits on all night is a thimble, the pack rat collects buttons and a pin. The title is the same picture as the one from the sky, only from below. The cooler in the flood is the one from the night before, and the burgers are still in it. When it breathes, the walls move.
python3 ep45.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_slot import *
from assets_over import top44, rings44
from assets_ash import darkarm39
from follow import night_tag, follow_button

NIGHT = 45
PLAN = [('hook', .10, .30), ('back', .12, .32), ('title', .20, .30), ('sky', .14, .35), ('sign', .14, .55), ('up', .14, .45), ('wall', .95, .40), ('wait', .16, .40), ('same', .16, .45), ('bend', .25, 1.05), ('groan', .12, .50), ('light', .16, .75), ('sun', .16, .40), ('dot1', .22, .50), ('seam', .18, .55), ('dot2', .20, 1.75)]
L, TOTAL = timeline('ep45', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; SAY['dot'] = SAY['dotlow'] = rgb('8FE0F0'); CH = caption_chunks(L); CH = [ch for ch in CH if ch['key'] != 'title']
hook, back, title, sky, sign, up, wall, wait, same, bend, groan, light, sun, dot1, seam, dot2 = [L[k] for k, _, _ in PLAN]
M0, M1 = 1120, 1815      # 6:40 PM, 6:15 AM: the end of July
CLOCK = clock([(0, 1120), (hook.t1, 1122), (back.t1, 1124), (title.t1, 1126), (sky.t0, 1127), (sky.t1, 1130), (sign.t0, 1133), (sign.t1, 1137), (up.t0, 1138), (up.t1, 1139), (wall.t0, 1140), (wall.t1, 1142), (wait.t0 - .101, 1143), (wait.t0 - .10, 1150), (wait.at(8) - .08, 1262), (wait.t1, 1290), (same.t0 - .101, 1292), (same.t0 - .10, 1345), (same.t1, 1400), (bend.t0 - .101, 1410), (bend.t0 - .10, 1440), (bend.t1, 1441), (groan.t1, 1444), (light.t0 - .101, 1446), (light.t0 - .10, 1590), (light.t1, 1602), (sun.t0 - .121, 1612), (sun.t0 - .12, 1815), (sun.t1, 1817), (dot1.t0 - .141, 1818), (dot1.t0 - .14, 1838), (seam.t0, 1840), (dot2.t0, 1842), (TOTAL, 1843)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def say_(l, t): return next((.35 + .65 * abs(math.sin((t - w[1]) * 15 + .5)) for w in l.words if w[1] - .02 < t < w[2] + .02), 0.0)
def crumbs(c, u, x0, x1, y, n=14, g=2100, seed=3, col='E8A66A', s=(5, 14), y1=H + 60):
    """Sand that comes down from up there."""
    R = random.Random(seed)
    for i in range(n): v = u - R.uniform(0, .30); yy = y + .5 * g * v * v; (oval(c, R.uniform(x0, x1) + R.uniform(-30, 30) * v, yy, *[R.uniform(*s)] * 2), fillc(c, col, .95)) if v > 0 and yy < y1 else None
def dustwind(c, t, n=16, col='FFE0B0', a=.45, y0=420, y1=1700, sp=1500, seed=4):
    R = random.Random(seed); [line(c, [(x, y), (x - w, y + 7)], h, rgb(col), a * R.uniform(.4, 1)) for _ in range(n) for w, h, y in [(R.uniform(60, 240), R.uniform(3, 9), R.uniform(y0, y1))] for x in [(R.uniform(0, 1500) - t * sp * R.uniform(.7, 1.2)) % 1500 - 100]]
def beam45(c, x, y0, x1, y1, w0, w1, a=.30, col='FFF3C9'):
    """Sunlight that comes down into it, soft at its sides."""
    for i in range(9): q = 1 - i * .105; poly(c, [(x - w0 * q, y0), (x + w0 * q, y0), (x1 + w1 * q, y1), (x1 - w1 * q, y1)]); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *rgb(col), a * .17); g.add_color_stop_rgba(1, *rgb(col), 0); c.set_source(g); c.fill()
def him45(c, S, z, dx=0.0, s=5.6, **k): x, y = S.P(cx45(z) + dx, 0, z); return heropack(c, x, y, s * S.m(z), S.t, **k)
# ---------------- a tree ----------------
def s_tree(c, t, u, d):
    """How does a tree get there?"""
    v = ease(u / d); S = Slot45(t, 'day', zc=lerp(.20, .36, v), camh=12, hy=905); A = trees45(c, S); A.setdefault(.985, []).append(lambda: him45(c, S, .98, -.5, look=(0, -1), mood='calm' if u < .8 else 'shock', hands=((-.15, .19), (.15, .19)) if u < .8 else ((-.13, -.02), (.15, .16)), tilt=-.10))
    S.draw(c, A, under=[lambda: S.stream(c, .55, k=.72)]); x, y = S.P(cx45(1.08), 29, 1.08); beam45(c, x - 60, -40, 440, 1240, 90, 260, .26); crumbs(c, u - .55, x - 90, x + 90, y + 20, 9, 900, 3, s=(3, 7), y1=1230)
def s_thirty(c, t, u, d):
    """From up there he is not very big."""
    k = ease(ramp(u, on(hook, 7), on(hook, 7) + .45)); S = Slot45(t, 'day', zc=.30, camh=lerp(37, 38.5, u / d), hy=lerp(470, 440, ease(u / d))); z0 = 1.42; A = {z: v for z, v in trees45(c, S, z0=2).items()}; A[z0] = [lambda: him45(c, S, z0, -.4, look=(0, -1), mood='shock')]; A[.79] = [lambda: bridge45(c, S, .80, seed=1)]
    S.draw(c, A, under=[lambda: S.stream(c, .55, k=.72)]); gx, gy = S.P(cx45(z0) + 2.2, 0, z0); tx, ty = S.P(cx45(.80) + 2.6, 28.4, .80); X = gx + 60; ty += 14
    if k > .02: line(c, [(X, ty), (X, lerp(ty, gy, k))], 19, INK); line(c, [(X, ty), (X, lerp(ty, gy, k))], 9, PAPER); [(line(c, [(X - 26, y), (X + 26, y)], 19, INK), line(c, [(X - 26, y), (X + 26, y)], 9, PAPER)) for y, q in ((ty, 0), (gy, .95)) if k > q]
    pill(c, '30 FEET', X + 112, (ty + gy) / 2 + 6, 58, out_back(ramp(u, on(hook, 8) - .04, on(hook, 8) + .16), 1.7), INK, SUN_L)
def floor45(c, t, tod='day', y=760, seed=3):
    """The sandy floor from near, and the foot of the wall behind it."""
    P = P45(tod); stone45(c, tod, seed, 0, -260); c.rectangle(-300, y, W + 600, H); lgrad(c, 0, y, 0, y + 900, ((0, mix(rgb(P['sand2']), rgb(P['deep']), .25)), (.12, rgb(P['sand'])), (1, rgb(P['sand2'])))); c.fill(); line(c, [(x, y + 6 * math.sin(x * .02)) for x in range(-300, 1400, 30)], 11, rgb(P['deep']), .8); [line(c, [(x, y + 70 + 88 * j + 9 * math.sin(x * .013 + j * 1.3)) for x in range(-300, 1400, 30)], 7, rgb(P['line']), .30) for j in range(12)]
def water45(c, t, x1, y0, col, a=.86, edge=(1, 1, 1), amp=1.0, deep=0.0):
    """Water that comes over the sand from the left. x1: how far; y0: its upper edge on the floor."""
    f = lambda y: x1 + 70 * math.sin(y * .011 + 1.7) + 30 * math.sin(y * .031 + t * 3.1); Y = list(range(int(y0), H + 80, 30)); P_ = [(-300, y0)] + [(x, y0 + 7 * amp * math.sin(x * .016 + t * 5)) for x in range(-300, int(max(-280, f(y0))), 40)] + [(f(y), y) for y in Y]; poly(c, P_ + [(-300, H + 80)]); fillc(c, col, a); line(c, P_[1:], 13, edge, .85); R = random.Random(5)
    for i in range(26): y = R.uniform(y0 + 30, H); x = (R.uniform(-300, 1300) + t * 330 * (.6 + (y - y0) / 1200)) % 1700 - 300; w = R.uniform(40, 130); (line(c, [(x, y), (x + w * .5, y - 5), (x + w, y)], R.uniform(4, 9), edge, .45) if x + w < f(y) - 20 else None)
def boots45(c, t, lift=0.0, y=1150, lit=1.0):
    for i, (x, dy, r) in enumerate(((372, 0, 0), (676, 22, -.16 * lift))): X, Y = x, y + dy - 26 * lift * i; line(c, [(X - 34, Y - 330), (X - 40, Y - 760)], 132, INK); line(c, [(X - 34, Y - 330), (X - 40, Y - 760)], 100, rgb('3A3F70')); boot29(c, X, Y, 380, lit, 1.0, 1, r, 'ribbon' if i == 0 else 'yellow', 0, t)
def s_wet(c, t, u, d):
    """Cold, too."""
    q = on(hook, 14); x1 = lerp(-260, 1450, ease(ramp(u, .02, .95)))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1050): floor45(c, t); water45(c, t, x1, 1010, P45('day')['creek'], .88); boots45(c, t, out_back(ramp(u, q, q + .2), 2) * (1 - ramp(u, q + .5, q + .7))); water45(c, t + .4, x1 - 90, 1178, P45('day')['creek'], .72); [rings44(c, x, 1176 + 20 * i, 210, t + i * .3, 'FFFFFF', .7, 3, .7) if x1 > x + 100 else None for i, x in enumerate((400, 700))]
def s_run(c, t, u, d):
    """Somebody here knows better."""
    q = on(hook, 18) - .06; w = u < q; p = t * 30; x = 400 + (26 * math.sin(t * 40) if w else 0); sk = 60 * out_cubic(ramp(u, q, q + .22))
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 950):
        floor45(c, t, 'day', 980, 4); water45(c, t, 1500, 1110, P45('day')['creek'], .85)
        fe = ((.17 * math.cos(p), -.05 - .13 * abs(math.sin(p))), (.17 * math.cos(p + 3.1), -.05 - .13 * abs(math.sin(p + 3.1)))) if w else ((.02, 0), (.24, -.02)); heropack(c, x + sk, 1150, 560, t, lean=.30 if w else -.26, feet=fe, hands=((-.20, .02), (.22, -.02)) if w else ((-.20, -.06), (.20, -.10)), mood='scared' if w else 'shock', look=(1, 0) if w else (1, .5))
        if w: [(oval(c, x + 120 * math.cos(p * .5 + i * 1.05), 1092 + 52 * math.sin(p * .5 + i * 1.05), 34, 10, p * .5 + i), fillc(c, 'FFFFFF', .5)) for i in range(6)]
        rr(c, 742, 1020, 330, 170, 40); fs45(c, 'C8603E', 12); [line(c, [(770, 1068 + 34 * i), (1040, 1062 + 34 * i)], 10, rgb('FFD79C'), .4) for i in range(3)]; k = out_back(ramp(u, q - .10, q + .12), 1.8); rat45(c, 890, 1024, 300, t, 1, -1, (.4, -.3), hold=lambda g: (g.save(), g.translate(.14, -.36), g.scale(max(.02, k), max(.02, k)), line(g, [(0, .14), (0, -.40)], .06, INK), rr(g, -.30, -.86, .60, .46, .06), fs45(g, 'E8375A', .04), g.save(), g.scale(-1, 1), text(g, 'NO', 0, -.535, .34, PAPER), g.restore(), g.restore()))
# ---------------- what is coming back ----------------
def s_trees(c, t, u, d):
    """Look at all of them."""
    v = ease(u / d); S = Slot45(t, 'day', zc=lerp(.42, .92, v), camh=lerp(12, 20, v), hy=lerp(980, 1090, v)); S.draw(c, trees45(c, S), under=[lambda: S.stream(c, .7, k=.9)])
def s_dark(c, t, u, d):
    """Around that corner."""
    v = u / d; sh = 5 * v * math.sin(t * 61); S = Slot45(t, 'late', zc=lerp(1.95, 2.45, ease(v)), camh=11, hy=900 + sh); S.draw(c, trees45(c, S), under=[lambda: S.stream(c, .8, k=.95)]); x, y = S.P(cx45(5.2), 10, 5.2); glow(c, x, y, 420, rgb('1A0A26'), .85 * v); wash(c, rgb('2A1030'), .28 * v); R = random.Random(3)
    [oval(c, x + (R.uniform(-1, 1) * 1100) * k, y + (R.uniform(-.8, 1.1) * 900) * k, 5 + 22 * k, 3 + 9 * k, R.uniform(0, 3)) or fillc(c, 'F6D8A8' if i % 3 else '7E9A5A', .8 * min(1, k * 5)) for i in range(26) for k in [((t * .9 + i / 26) % 1) ** 2]]
def s_title(c, t, u, d):
    """Straight up."""
    with cam(c, lerp(1.0, 1.06, u / d), 540, 960): up45(c, t, 'day', -40 * u)
    wash(c, (.10, .03, .12), .20); title_words(c, u, 700)
def bird45(c, x, y, s, t): f = math.sin(t * 7); line(c, [(x - s, y - s * .5 * f), (x - s * .4, y - s * .15), (x, y), (x + s * .4, y - s * .15), (x + s, y - s * .5 * f)], s * .20, INK)
def s_blue(c, t, u, d):
    """See? Blue."""
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 850):
        up45(c, t, 'day', 60, trees=lambda n: {} if n < 3 else None, behind=lambda q: bird45(q, 470 + 90 * u, 330 - 60 * u, 40, t)); k = out_back(ramp(u, on(sky, 3) - .30, on(sky, 3) - .08), 1.7); bust(c, 470, 960, 178, t, mood='happy' if u > on(sky, 3) - .2 else 'calm', look=(.3, -1), tilt=-.10, hands=((-1.0, 3.2), (1.34, lerp(2.2, -1.25, k))), bends=(1, 1)); beam45(c, 540, 0, 560, 1500, 70, 420, .22)
def s_storm(c, t, u, d):
    """Somebody else's weather."""
    a, b, e = .30, 1.20, on(sky, 9); x0 = lerp(3350, 0, ease(ramp(u, a, b))) if u < e else lerp(0, 3350, ease(ramp(u, e, d - .10))); wu = ramp(u, e - .1, d - .12); storm45(c, t, wu, x0); v = abs(x0 - (lerp(3350, 0, ease(ramp(u - .04, a, b))) if u < e else lerp(0, 3350, ease(ramp(u - .04, e, d - .10)))))
    if v > 30: [line(c, [(0 if i % 2 else 200, y), (W if i % 2 else W - 200, y)], 5, (1, 1, 1), min(.35, v / 700)) for i, y in enumerate(range(420, 1200, 110))]
    pill(c, '25 MILES', lerp(540, 226, ramp(x0, 2600, 3350)) if u > e else 540, 1034, 66, out_back(ramp(u, on(sky, 11) - .05, on(sky, 11) + .16), 1.7), INK, SUN_L)
# ---------------- three signs ----------------
def s_brown(c, t, u, d):
    """It was clear a second ago."""
    q = on(sign, 2); k = ease(ramp(u, q, q + .55)); a, b = rgb(P45('day')['creek']), rgb('B87A48'); x1 = lerp(-300, 1500, ease(ramp(u, q - .1, q + .5)))
    with cam(c, lerp(1.10, 1.18, ease(u / d)), 540, 1090): floor45(c, t); water45(c, t, 1600, 1000, a, .88); water45(c, t, x1, 1000, b, .97, rgb('F2DCB8')); boots45(c, t); water45(c, t + .4, 1600, 1168, a, .72 * (1 - k)); water45(c, t + .4, x1 - 60, 1168, b, .93, rgb('F2DCB8')); [rings44(c, x, 1168 + 20 * i, 210, t + i * .3, 'F2DCB8', .7, 3, .9) for i, x in enumerate((400, 700))]
def stick45(c, x, y, s, rot, t): c.save(); c.translate(x, y); c.rotate(rot); line(c, [(-s, 0), (-s * .2, -s * .07), (s, 0)], s * .24, INK); line(c, [(-s * .1, -s * .05), (s * .30, -s * .36)], s * .19, INK); line(c, [(-s, 0), (-s * .2, -s * .07), (s, 0)], s * .13, rgb('9A6A44')); line(c, [(-s * .1, -s * .05), (s * .30, -s * .36)], s * .08, rgb('9A6A44')); oval(c, s * .36, -s * .42, s * .10, s * .05, -.8); fs45(c, '7E9A5A', s * .035); c.restore()
def s_stick(c, t, u, d):
    """Good water."""
    q = on(sign, 8) - .20; x = lerp(1250, 652, out_cubic(ramp(u, 0, q))) + (30 * abs(math.sin((u - q) * 13)) * math.exp(-(u - q) * 3) if u > q else 0); h = u > q + .30
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 950):
        floor45(c, t, 'day', 960, 4); water45(c, t, 1600, 1080, rgb('B87A48'), .97, rgb('F2DCB8')); heropack(c, 430, 1160, 600, t, mood='calm' if not h else 'happy', look=(.9, 1), hands=((-.15, .19), (.17, .17)) if not h else ((-.10, .10), (.12, .09)), lean=.08); water45(c, t + .5, 1600, 1144, rgb('B87A48'), .90, rgb('F2DCB8')); stick45(c, x, 1150 + 7 * math.sin(t * 5), 130, -.10 + .10 * math.sin(t * 4), t); [heart_(c, 330 + 60 * i, 560 - 90 * v, 46, 1 - ramp(v, .6, 1)) for i in range(2) for v in [(u - q - .34 - .15 * i) / .8] if 0 < v < 1]
def heart_(c, x, y, s, a): path(c, ('M', x, y + s * .5), ('C', x - s * .9, y - s * .1, x - s * .45, y - s * .75, x, y - s * .28), ('C', x + s * .45, y - s * .75, x + s * .9, y - s * .1, x, y + s * .5), 'Z'); c.set_source_rgba(*rgb('F0567E'), a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(s * .12); c.stroke()
def s_roar(c, t, u, d):
    """That is not a dog."""
    q = on(sign, 13) - .12; k = ramp(u, q, q + .3); sh = (4 + 12 * k) * math.sin(t * 57)
    with cam(c, lerp(1.04, 1.14, ease(u / d)), 540, 900, dx=sh * .6, dy=sh):
        S = Slot45(t, 'late', zc=2.3, camh=10, hy=760); S.draw(c, trees45(c, S), under=[lambda: S.stream(c, 1.6, 'B87A48', .95, 1)]); wash(c, rgb('2A1030'), .22)
        for i, ch in enumerate('ROOOOAR'):
            v = ramp(u, q + .03 * i, q + .34 + .03 * i)
            if v > .02: a = (i - 3) / 3; e = out_back(v, 1.4); x, y = 540 + a * 372 * e, 690 - 170 * (1 - a * a) * e + 12 * math.sin(t * 40 + i); c.save(); c.translate(x, y); c.rotate(a * .30); text(c, ch, 0, 52 * e, max(4, 164 * e), rgb('F2B27A'), stroke=max(1, 19 * e)); c.restore()
        bust(c, 540, 1010, 165, t, mood='calm' if u < q else 'shock', look=(0, 0) if u < q else (0, -.3), hands=((-1.0, 3.2), (1.0, 3.2)) if u < q else ((-1.55, .5), (1.55, .5)), tilt=.03 * math.sin(t * 50) * k, spark=None); crumbs(c, (t * 1.7) % 1.2, 60, 1000, 360, 16, 1500, int(t * 1.4), s=(4, 11), y1=1300); dustwind(c, t, 14, 'F6D8A8', .55 * k, 420, 1250, -1900)
# ---------------- not out, up ----------------
def s_race(c, t, u, d):
    """He is quite fast, for a person."""
    q = on(up, 3) + .10; k = min(u, q); him = .30 + .30 * k / q; w = .62 * ease(k / q)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 850): race45(c, t, him, w)
    cross_(c, *wig45(.60), 150, u - q)
def s_climb(c, t, u, d):
    """The locals are already on their way."""
    v = u / d; k = ease(v); y = lerp(1260, 1010, k)
    with cam(c, lerp(1.0, 1.06, k), 540, 900):
        stone45(c, 'late', 2, 0, 90 * k); R = random.Random(8)
        for i in range(9): x, yy = (300, 700, 480)[i % 3] + R.uniform(-50, 50), 380 + 105 * i + 90 * k; path(c, ('M', x - 74, yy), ('C', x - 60, yy - 26, x + 60, yy - 26, x + 74, yy), ('C', x + 40, yy + 30, x - 40, yy + 30, x - 74, yy), 'Z'); fs45(c, '8A3A40', 9); line(c, [(x - 56, yy - 9), (x + 56, yy - 9)], 9, rgb('F6C898'), .8)
        away29(c, 470, y, 470, u * 15, t, 'old', climb=True); rx, ry = 742, lerp(800, 560, k); c.save(); c.translate(rx, ry); c.rotate(-.35 + .06 * math.sin(t * 18)); rat45(c, 0, 90, 220, t, 1, -1, (.2, -.8), case=1); c.restore()
        f = lambda x, j: lerp(1390, 1230, k) + 46 * j + 20 * math.sin(x * .014 + t * 9 + j); X = list(range(-60, 1160, 24)); [(poly(c, [(x, f(x, j)) for x in X] + [(1160, 2100), (-60, 2100)]), fillc(c, mix(rgb('C08048'), rgb('7A4438'), .25 * j)), line(c, [(x, f(x, j)) for x in X], 12 - 2 * j, rgb('F6E2C0'), .85 - .2 * j)) for j in range(4)]
    line(c, [(150, 980), (150, 640)], 44, INK); poly(c, [(82, 690), (218, 690), (150, 560)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs45(c, '39C46D', 16); line(c, [(150, 970), (150, 676)], 26, rgb('39C46D'))
def s_feet(c, t, u, d):
    """It does not take much."""
    q, e = on(up, 10) - .05, on(up, 15) - .05; k = ease(ramp(u, q, q + .4)); wl = 1236; r = ease(ramp(u, 0, .30))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 600, 960):
        shelf45(c, t, 'late', 960, water=wl, x1=700); nest45(c, 90, 962, t); rat45(c, 330, 962, 190, t, 1, 1, (.5, .6))
        if u < .30: c.save(); c.translate(lerp(740, 560, r), lerp(1050, 960, r)); c.rotate(lerp(.9, 0, r)); heropack(c, 0, 0, 360, t, mood='shock', hands=((.2, -.1), (.22, .0))); c.restore()
        else: heropack(c, 560, 962, 360, t, mood='calm' if u < e else 'happy', look=(.8, .9), hands=((-.15, .19), (.13, .15)))
        X = 860
        if k > .02: [(line(c, [(X, wl - 6), (X, lerp(wl - 6, 964, k))], w_, col), [line(c, [(X - 34, y), (X + 34, y)], w_, col) for y, m in ((wl - 6, 0), (964, .95)) if k > m]) for w_, col in ((24, INK), (11, PAPER))]
        p = up.words[11][2] - START['s_feet']; pill(c, 'A FEW FEET', X - 20, 1096, 50, out_back(ramp(u, p - .02, p + .20), 1.7), INK, SUN_L); tick_(c, 860, 800, 84, u - e)
def front45(c, S, zf, hw):
    """The first of it: foam, trees and a noise."""
    k = S.m(zf); x, y = S.P(cx45(zf), 0, zf); h = hw * k; w = 12 * k; t = S.t; R = random.Random(4); top = lambda q: y - h * (.90 + .10 * math.sin(q * 17 + t * 13) + .06 * math.sin(q * 41 - t * 21))
    [log45(c, x + w * R.uniform(-.7, .5), y - h * R.uniform(.55, 1.2), x + w * R.uniform(-.4, .8), y - h * R.uniform(.3, 1.3), 1.5 * k, .9, i + 9) for i in range(5)]; Q = [i / 40 for i in range(41)]; face = lambda: poly(c, [(x - w, y)] + [(x - w + 2 * w * q, top(q)) for q in Q] + [(x + w, y)])
    face(); lgrad(c, 0, y - h, 0, y, ((0, 'E2B88A'), (.3, 'B87A48'), (1, '6E3A30'))); c.fill(); c.save(); face(); c.clip(); [line(c, [(x - w + 2 * w * (q + .012 * math.sin(v * 5 + i)), y - h * (1 - v)) for v in (0, .25, .5, .75, 1)], k * R.uniform(.12, .5), rgb('F6E2C0' if i % 3 else '7A4438'), .42) for i in range(46) for q in [(i / 46 + .02 * math.sin(t * 9 + i)) % 1]]; c.restore()
    for n, y0, d0, d1, r0, r1 in ((90, None, -.7, 2.4, .45, 1.35), (110, y, -1.5, .5, .35, 1.05)):
        for i in range(n): q, v, r = R.random(), R.random(), k * R.uniform(r0, r1); a = i / n; yy = (top(q) if y0 is None else y0) + k * lerp(d1, d0, v if y0 is None else 1 - v); c.new_path(); c.arc(x - w + 2 * w * q + k * .5 * math.sin(t * 19 + i), yy + k * .35 * math.cos(t * 23 + i * 2), r * (1.1 - .5 * a), 0, 7); fillc(c, ('9A5C3C', 'C89060', 'EBCDA4', 'FFF3DC')[min(3, int(a * 4))], 1)
    [(c.new_path(), c.arc(x - w + 2 * w * R.random(), y - h * (1.0 + .5 * ((t * 2.6 + R.random()) % 1)), k * R.uniform(.12, .32), 0, 7), fillc(c, 'FFF3DC', .9)) for _ in range(40)]
def s_flood(c, t, u, d):
    """Here it is."""
    zf = 1 / lerp(1 / 6.5, 1 / .42, ramp(u, 0, d) ** 1.25); sh = 16 * (u / d) * math.sin(t * 63); S = Slot45(t, 'late', zc=0, camh=17, hy=780 + sh, camx=.4); A = trees45(c, S); A.setdefault(zf, []).append(lambda: front45(c, S, zf, 11.5)); S.draw(c, A, water=lambda z: 10.5 if z >= zf else None, under=[lambda: S.stream(c, 2.0, 'B87A48', .95, 1)]); dustwind(c, t, 12, 'F6E2C0', .5 * u / d, 380, 1500, -2600)
def rush45(c, t, y0=900, tod='late'):
    """Brown water that goes past from right to left."""
    stone45(c, tod, 2, 0, -140); wash(c, rgb('2A1030'), .10); f = lambda x, j: y0 + 120 * j + (34 - 4 * j) * math.sin(x * .009 + t * 9 + j * 1.4) + 15 * math.sin(x * .026 + t * 15 + j); X = list(range(-80, 1180, 22)); return f, X
def sheet45(c, f, X, j, P=('C08048', '7A4438')): poly(c, [(x, f(x, j)) for x in X] + [(1180, 2200), (-80, 2200)]); fillc(c, mix(rgb(P[0]), rgb(P[1]), min(1, .16 * j))); line(c, [(x, f(x, j)) for x in X], 15 - 1.6 * j, rgb('F6E2C0'), .9 - .10 * j)
def rock45(c, x, y, r, rot, seed=1): R = random.Random(seed); c.save(); c.translate(x, y); c.rotate(rot); poly(c, [(r * R.uniform(.82, 1.12) * math.cos(a), r * R.uniform(.82, 1.12) * math.sin(a)) for a in [i * math.pi / 4.5 for i in range(9)]]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs45(c, '9A5A4C', 13); [line(c, [(-r * .4 + r * .3 * i, -r * .5), (-r * .1 + r * .3 * i, r * .2)], 8, INK, .35) for i in range(3)]; oval(c, -r * .3, -r * .45, r * .3, r * .13, -.4); fillc(c, 'E2A88A', .8); c.restore()
def s_trees2(c, t, u, d):
    """Whatever it finds."""
    f, X = rush45(c, t, 820); sh = 6 * math.sin(t * 50); q = on(wall, 1) - .10
    with cam(c, lerp(1.04, 1.10, u / d), 540, 950, dy=sh):
        sheet45(c, f, X, 0); x = lerp(1350, -420, ramp(u, -.10, .72)); log45(c, x - 260, 800 + 90 * math.sin(u * 9), x + 280, 760 - 100 * math.sin(u * 9), 104, 1, 5); [(c.new_path(), c.arc(x - 300 + 30 * a, 800 + 90 * math.sin(u * 9) + 44 * b, 40, 0, 7), fs45(c, '6A4A38', 10)) for a, b in ((-1, -1), (-1.4, 0), (-1, 1))]; sheet45(c, f, X, 1)
        if u > q: v = (u - q) / .62; [rock45(c, 1250 - 1500 * (v - .16 * i) - 60 * i, 880 + 60 * i - 330 * abs(math.sin((v - .16 * i) * 6.2)), (120, 84, 62)[i], -7 * v + i, i + 3) for i in range(3)]
        sheet45(c, f, X, 2); x2 = lerp(1500, -500, ramp(u, .30, 1.15)); log45(c, x2 - 210, 1010 + 60 * math.sin(u * 7), x2 + 230, 1050 - 70 * math.sin(u * 7), 84, 1, 8); [sheet45(c, f, X, j) for j in (3, 4, 5)]
def s_cooler(c, t, u, d):
    """The burgers made it, too."""
    f, X = rush45(c, t, 860); v = u / d; x = lerp(1180, -60, v); q = on(wall, 3)
    with cam(c, lerp(1.0, 1.08, ease(v)), 540, 900):
        poly(c, [(-300, 640), (330, 640), (356, 670), (310, 760), (350, 900), (300, 1500), (-300, 1500)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fs45(c, '8A3A50', 12); line(c, [(-300, 654), (322, 654)], 13, rgb('F6C898'), .85); [line(c, [(-300, 720 + 70 * i), (300, 730 + 66 * i)], 13, rgb('F6C898'), .22) for i in range(6)]; rat45(c, 196, 642, 230, t, 1, 1, (clamp((x - 200) / 400, -.6, 1), .8), scared=.5, ears=.8); [heart_(c, 392 + 54 * i, 560 - 90 * w_, 50, 1 - ramp(w_, .6, 1)) for i in range(3) for w_ in [(u - .40 - .16 * i) / .9] if 0 < w_ < 1]
        [sheet45(c, f, X, j) for j in (0, 1)]; y = f(x, 2) + 40; c.save(); c.translate(x, y); c.rotate(.16 * math.sin(t * 5)); lift = .5 + .5 * math.sin(t * 7); burger44(c, 20, -262 - 26 * lift, 200, t, 0); c.save(); c.rectangle(-300, -262, 700, 700); c.clip(); cooler44(c, 0, 0, 380, 262, t, 0, lid='2F7FD0'); c.restore(); c.save(); c.translate(-190, -262); c.rotate(-.55 - .30 * lift); rr(c, -6, -46, 402, 50, 14); fs45(c, 'F4F7FF', 12); c.restore(); c.restore(); [sheet45(c, f, X, j) for j in (2, 3, 4, 5)]
# ---------------- a long night ----------------
def seat45(c, t, tod, water, u, him, rat, lit, y=1040, dy=0.0):
    """The two of them on the ledge. He sits on a bucket that he has found there."""
    shelf45(c, t, tod, y, water=water, x1=800); nest45(c, 96, y + 2, t, lit); thimble45(c, 440, y + 2, 156, lit); r = heropack(c, 436, y - 24, 400, t, feet=((.15, .055), (.24, .055)), lit=lit, **him); rat45(c, 668, y + 2, 176, t, lit, -1, **rat); return r
def s_ledge(c, t, u, d):
    """The light goes, the water stays."""
    v = u / d; k = ease(ramp(v, .30, .62)); k2 = ease(ramp(v, .62, .95)); him = dict(mood='tired' if v > .5 else 'calm', look=(.8, .8), hands=((-.10, .20), (.12, .20)), blink=1 if .55 < v < .60 else 0); rat = dict(look=(.5, .5), blink=1 if .7 < v < .74 else 0); wl = lerp(1190, 1236, v)
    with cam(c, lerp(1.0, 1.05, v), 540, 960):
        seat45(c, t * 2, 'late', wl, u, him, rat, .95)
        for tod, a, lit in (('dusk', k, .84), ('night', k2, .76)):
            if a > .01: c.push_group(); seat45(c, t * 2, tod, wl, u, him, rat, lit); g = c.pop_group(); c.set_source(g); c.paint_with_alpha(a)
def s_look(c, t, u, d):
    """There is nothing else on tonight."""
    q = on(wait, 13) - .1; k = ease(ramp(u, q, q + .3)); b = 1 if .35 < u < .45 else 0
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 500, 900): stone45(c, 'night', 2, 0, -100); wash(c, (.03, .03, .12), .12); glow(c, 560, 200, 900, rgb('A8B4FF'), .30 * k); g = ease(ramp(u, .16, .42)) * (1 - ease(ramp(u, q - .20, q))); bust(c, 400, 890, 176, t, mood='tired' if u < .40 else 'calm', look=(lerp(.6, 1.0, g), lerp(.6, -1.1, k)), tilt=-.12 * k + .05 * g, blink=b); rat45(c, 800 - 26 * g, 1240, 400, t, .85, -1, (.5 * g, lerp(.4, -1.2, k)), blink=b, ears=.5 * k); button45(c, lerp(790, 712, g), lerp(1128, 1098, g), 62, .95, .12 * math.sin(t * 3) + .7 * g, '2CB5A8')
def ring45(c, y, u, a=1.0):
    """This one."""
    x, b = slit45(y)
    if u > 0: k = out_back(ramp(u, 0, .22), 1.6); c.save(); c.translate(x, y); c.scale((b + 118) * k, 86 * k); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*SUN_L, a); c.set_line_width(13); c.stroke()
def s_one(c, t, u, d):
    """There is another one."""
    q = on(same, 1) - .02
    with cam(c, lerp(1.10, 1.16, u / d), 540, 830): up45(c, t, 'night', 0, over=None); ring45(c, cut45(3), u - q)
def s_two(c, t, u, d):
    """And another one."""
    q = on(same, 4) - .02; k = ease(ramp(u, 0, .34))
    with cam(c, 1.16, 540, 830): dy = -STEP45 * k; up45(c, t, 'night', dy); ring45(c, cut45(3) + dy, .5, 1 - k); c.save(); c.translate(0, dy); ring45(c, cut45(4), u - q); c.restore()
def s_dist(c, t, u, d):
    """Somebody has measured."""
    with cam(c, lerp(1.0, .92, ease(u / d)), 540, 760):
        up45(c, t, 'night', 20)
        for i, n in enumerate((1, 2, 3)):
            k = out_back(ramp(u, on(same, 6) + .24 * i - .05, on(same, 6) + .24 * i + .14), 1.6); y0, y1 = cut45(n) + 20 + 34, cut45(n + 1) + 20 - 34; X = 846
            if k > .02: m = (y0 + y1) / 2; h = (y1 - y0) / 2 * k; [(line(c, [(X, m - h), (X, m + h)], w_, col), [line(c, [(X - 22, y), (X + 22, y)], w_, col) for y in (m - h, m + h)]) for w_, col in ((20, INK), (9, SUN_L))]; pill(c, '=', X + 96, m, 66, k, INK, SUN_L)
# ---------------- midnight ----------------
def beam_(c, t, u, bend_, crack=0.0, gone=0.0, w=0.0, sh=0.0, y=780, tod='night'):
    """One tree from near, with the sky behind it."""
    P = P45(tod); c.rectangle(-300, -300, W + 600, H + 700); lgrad(c, 0, 0, 0, H, ((0, rgb(P['sky'][0])), (1, rgb(P['sky'][1])))); c.fill(); R = random.Random(7); [(c.new_path(), c.arc(R.uniform(150, 930), R.uniform(380, 1700), R.choice((2, 3, 4)), 0, 7), c.set_source_rgba(1, 1, 1, R.uniform(.3, .95) * P['star']), c.fill()) for _ in range(60)]
    log45(c, 90 - w, y - 12 + sh, 990 + w, y + 14 - sh, 150, P['lit'] * 1.1, 4, bend_, crack, t, gone)
    for m in (-1, 1):
        E_ = [(540 + m * (330 + w + 46 * math.sin(j * .55 + (0 if m < 0 else 1.6)) + 18 * math.sin(j * 1.3)), -200 + 120 * j) for j in range(20)]; poly(c, E_ + [(540 + m * 1000, 2200), (540 + m * 1000, -200)]); g = cairo.LinearGradient(540 + m * 320, 0, 540 + m * 620, 0); g.add_color_stop_rgb(0, *rgb(P['hi'])); g.add_color_stop_rgb(.35, *rgb(P['mid'])); g.add_color_stop_rgb(1, *rgb(P['lo'])); c.set_source(g); c.fill(); c.save(); poly(c, E_ + [(540 + m * 1000, 2200), (540 + m * 1000, -200)]); c.clip(); [line(c, [(x + m * (24 + 44 * j + 9 * math.sin(yy * .01 + j)), yy) for x, yy in E_], 15, rgb(P['line'] if j % 2 else P['dark']), .36) for j in range(9)]; c.restore(); line(c, E_, 13, mink(P['lit']))
def s_mid(c, t, u, d):
    """One of them has had enough."""
    q = on(bend, 4) - .05; k = ease(ramp(u, q, d)); sh = 2.5 * k * math.sin(t * 40)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 800): beam_(c, t, u, 1.0 * k, .25 * k, 0, 10 * k, sh); crumbs(c, u - q, 210, 300, 720, 10, 1300, 3, 'A8A0E4', (4, 10)); crumbs(c, u - q - .4, 790, 880, 740, 10, 1300, 4, 'A8A0E4', (4, 10))
def s_nothing(c, t, u, d):
    """Nobody up there, nothing on it, no wind."""
    k = ease(ramp(u, 0, d)); sh = (2.5 + 5 * k) * math.sin(t * 44); q = on(bend, 7)
    with cam(c, lerp(1.10, 1.02, ease(u / d)), 540, 800): beam_(c, t, u, 1.0 + .75 * k, .25 + .75 * k, 0, 10 + 16 * k, sh); crumbs(c, (u * 1.0) % .9, 210, 330, 720, 12, 1300, 5, 'A8A0E4', (4, 11)); [(line(c, [(x, y), (x + dx, y + dy)], 13, SUN_L, .95 * a), poly(c, [(x + dx * 1.0 - dy * .22 - dx * .1, y + dy + dx * .22 - dy * .1), (x + dx * 1.42, y + dy * 1.42), (x + dx + dy * .22 - dx * .1, y + dy - dx * .22 - dy * .1)]), fillc(c, SUN_L, .95 * a)) for i, (x, y, dx, dy) in enumerate(((540, 500, 0, 90), (330, 560, 40, 70), (750, 560, -40, 70), (540, 1130, 0, -80))) for a in [ramp(u, q + .07 * i, q + .07 * i + .12) * (1 - ramp(u, d - .35, d - .2))] if a > .02]
def s_snap(c, t, u, d):
    """Now."""
    k = out_cubic(ramp(u, 0, .16)); sh = 26 * math.exp(-u * 6) * math.sin(u * 60)
    with cam(c, 1.02, 540, 800, dx=sh, dy=sh * .6): beam_(c, t, u, 1.75 * (1 - k), 0, .02 + .98 * ramp(u, .0, .70), 26 + 60 * k, 0); crumbs(c, u, 180, 900, 700, 34, 1700, 6, 'A8A0E4', (5, 18)); R = random.Random(3); [(c.save(), c.translate(540 + math.cos(a) * v * u, 860 + math.sin(a) * v * u + 900 * u * u), c.rotate(a + u * 9), poly(c, [(-26, -7), (30, 0), (-22, 8)]), fs45(c, 'B98A64', 6), c.restore()) for a, v in [(R.uniform(-3, .1), R.uniform(300, 1100)) for _ in range(12)]]
    soundword(c, 'CRACK', 540, 620, 170, PAPER, u, .9, 0, -30, -.06)
def s_groan(c, t, u, d):
    """The whole wall comes with it."""
    q = groan.words[3][2] - START['s_groan'] + .10; k = ease(ramp(u, q, q + .7)); sh = (2 + 15 * math.exp(-max(0, u - q) * 1.6) * (u > q)) * math.sin(t * 47)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 960, dx=sh * .7, dy=sh, rot=.010 * math.sin(t * 9)):
        seat45(c, t, 'night', 1236, u, dict(mood='shock' if u > q or u < .35 else 'calm', look=(1, .2) if u > q else (.2, -1) if u < .35 else (1, .3), hands=((-.18, -.05), (.18, -.02)) if u > q else ((-.12, .16), (.14, .16)), blink=1 if q - .16 < u < q - .08 else 0), dict(look=(0, .6) if u > q else (-1, -.2), scared=1.0 * (u > q), ears=1), .78); crumbs(c, u - q, 60, 1040, 380, 34, 1500, 3, 'A8A0E4', (4, 13)); crumbs(c, u - q - .55, 60, 1040, 380, 26, 1500, 5, 'A8A0E4', (4, 13))
        for i, ch in enumerate('OOOOOOH'):
            v = ramp(u, q + .07 * i, q + .30 + .07 * i)
            if v > .02: c.save(); c.translate(168 + 124 * i, 560 + 30 * math.sin(t * 6 + i * .9)); c.rotate(.10 * math.sin(t * 5 + i)); text(c, ch, 0, 0, 156 * out_back(v, 1.3) + 1, rgb('B4ACF4'), stroke=18); c.restore()
def s_notwater(c, t, u, d):
    """Something breathes out."""
    q = on(groan, 7) + .05; k = ease(ramp(u, .10, q)); p = u - q; wl = 1236; X = 905
    with cam(c, lerp(1.18, 1.28, ease(u / d)), 1000, 1500, dy=8 * math.exp(-max(0, p) * 6) * math.sin(p * 50) if p > 0 else 0):
        seat45(c, t, 'night', wl, u, dict(mood='scared' if p < 0 else 'shock', look=(1, .9), hands=((-.14, .10), (.15, .10)), lean=.10), dict(look=(-1, .9), scared=1, ears=1), .78)
        if p < 0: c.save(); c.rectangle(X - 300, 0, 700, wl + 96); c.clip(); oval(c, X, wl + 90, 250 * k, 220 * k * (1 + .04 * math.sin(t * 20))); fs45(c, mix(rgb(P45('night')['flood'][0]), (1, 1, 1), .16), 12, mink(.7)); oval(c, X - 80, wl - 40 * k, 60 * k, 26 * k, -.6); fillc(c, (1, 1, 1), .5); c.restore()
        else: [(oval(c, X + 330 * math.cos(a) * min(1, p * 4), wl + 60 + 330 * math.sin(a) * min(1, p * 4) * .8 + 700 * p * p, 20, 14), fs45(c, 'C8BCE8', 6)) for a in [-math.pi * i / 12 for i in range(1, 12)] if p < .5]; [(c.new_path(), c.arc(X + 60 * math.sin(i * 1.9 + t), wl - 40 - (560 + 60 * i) * ramp(p, 0, .9), 70 + 70 * ramp(p, 0, .9) + 8 * (i % 3), 0, 7), fillc(c, 'E4DCF8', .34 * (1 - ramp(p, .35, .95)))) for i in range(8)]
# ---------------- somebody with a light ----------------
def leaner45(c, x, y, m, s, t, w=1.0, hand=None, sway=0.0):
    """Somebody who leans over the edge, seen from down here: a hood, a shoulder, an arm and a lamp, dark against the sky. (x, y): the edge where he kneels; m: on which side he is (-1 left); hand: where his other hand is."""
    K, G = (.03, .04, .10), rgb('FFF3C9'); b = 5 * math.sin(t * 2.3) + sway; A, B_ = lips45(-500, H + 500, w); L_ = (x - m * s * 1.35, y - s * .95 + b); a_, b_ = slit45(L_[1]); vis = clamp(1 - max(0, a_ - b_ * w - L_[0], L_[0] - a_ - b_ * w) / 80); (glow(c, *L_, s * 5.0, SUN, .42 * vis), glow(c, *L_, s * 2.2, SUN_L, .70 * vis)) if vis > .02 else None
    c.save(); poly(c, A + B_[::-1]); c.clip(); sh = lambda: (c.save(), c.translate(x + m * s * .42, y + s * .10), c.rotate(m * .10), c.scale(s * 1.0, s * 1.55), c.new_path(), c.arc(0, 0, 1, 0, 7), c.restore()); hd = lambda: path(c, ('M', x + m * s * .30, y - s * .62 + b), ('C', x - m * s * .30, y - s * .80 + b, x - m * s * .92, y - s * .42 + b, x - m * s * .90, y + s * .04 + b), ('C', x - m * s * .90, y + s * .46 + b, x - m * s * .30, y + s * .66 + b, x + m * s * .30, y + s * .50 + b), 'Z'); arm = [(x + m * s * .1, y - s * .75), (x - m * s * .75, y - s * 1.32), (L_[0], L_[1] - s * .46)]
    for w_, col in ((s * .40, G), (s * .27, K)): line(c, arm, w_, col)
    if hand: [line(c, [(x + m * s * .1, y + s * .7), ((x + hand[0]) / 2 + m * s * .1, (y + hand[1]) / 2 + s * .5), hand], w_, col) for w_, col in ((s * .38, G), (s * .25, K))]
    for f in (sh, hd): f(); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .9); c.set_line_width(s * .07); c.stroke()
    f = .92 + .08 * noise(t * 1.7); q = s * .30; x_, y_ = L_; line(c, [(x_, y_ - q * 1.5), (x_, y_ - q * 1.0)], q * .22, K); rr(c, x_ - q * .72, y_ - q * 1.05, q * 1.44, q * 2.1, q * .30); c.set_source_rgba(1, .95, .72, f); c.fill_preserve(); c.set_source_rgb(*K); c.set_line_width(q * .26); c.stroke(); c.new_path(); c.arc(x_, y_ + q * .1, q * .45, 0, 7); c.set_source_rgb(1, 1, .96); c.fill(); c.restore()
def hole45(n): return None if n == 3 else {}
def s_warm(c, t, u, d):
    """Something warm goes by, up there."""
    k = ease(ramp(u, 0, d)); x = lerp(120, 940, k); b = 1 if .52 < u < .60 else 0
    with cam(c, lerp(1.08, 1.14, k), 540, 900): stone45(c, 'night', 2, 0, -100); wash(c, (.03, .03, .12), .16); glow(c, x, 380, 820, SUN, .55); glow(c, x, 340, 420, SUN_L, .45); L_ = lerp(-.9, 1.0, k); bust(c, 400, 890, 176, t, mood='calm', look=(L_, -1.1), tilt=.10 * L_, blink=b); rat45(c, 800, 1240, 400, t, .90, -1, (-L_, -1.2), blink=b, ears=.6); glow(c, x, 620, 560, SUN_L, .20)
def s_rim(c, t, u, d):
    """He walks along the edge as if he were looking for something he has dropped."""
    k = ease(ramp(u, -.10, d - .40)); Y = lerp(1180, cut45(3) + 30, k)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 860):
        def over(c_): a, b = slit45(Y); leaner45(c_, a - b * 1.42 - 6, Y, -1, 88, t, 1.42, None, 9 * math.sin(u * 7) * (k < 1))
        up45(c, t, 'night', 0, trees=hole45, w=1.42, over=over)
def s_sew(c, t, u, d):
    """Over, and back, and over."""
    A = [(0, 0), (on(light, 10), .02), (on(light, 13) + .22, .25), (on(light, 14) + .05, .27), (on(light, 14) + .36, .5), (on(light, 16), .52), (on(light, 16) + .20, .75), (on(light, 16) + .42, 1.0), (9, 1.0)]; k = next(lerp(a[1], b[1], ease(ramp(u, a[0], b[0]))) for a, b in zip(A, A[1:]) if u <= b[0]); w = lerp(1.42, 1.16, ease(ramp(u, on(light, 14), d)))
    with cam(c, lerp(1.08, 1.24, ease(u / d)), 540, 800):
        def over(c_): e = ribbon45(c_, cut45(3) + 26, max(.004, k), w, t, .95); a, b = slit45(cut45(3)); f = clamp((e[0] - (a - b * w)) / (2 * b * w)); m = -1 if f < .5 else 1; leaner45(c_, a + m * b * w + m * (6 + 260 * math.sin(math.pi * f) * (1 if .03 < f < .97 else 0)), cut45(3) - 40, m, 82, t, w, (e[0], e[1]))
        up45(c, t, 'night', 0, trees=hole45, w=w, over=over)
def s_tie(c, t, u, d):
    """One foot against the rock."""
    q = on(light, 20) - .06; p = ease(ramp(u, .10, q)); tied = u > q; j = 5 * math.sin(t * 38) * (0 if tied else p); G, K = rgb('FFF3C9'), (.03, .04, .10)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 960):
        glow_ = (850, 300); e, g = rim45(c, t, 1, ramp(u, q, q + .26), 1.0, 'night', p); glow(c, *glow_, 1000, SUN, .38); glow(c, *glow_, 520, SUN_L, .8); glow(c, *glow_, 230, (1, .98, .88), .95)
        ex = 540 + g + 8; hx, hy = 850 + 30 * p + j, 700 - 20 * p
        if not tied: line(c, [(540 - g - 8, 1150), (ex - 40, 1010), (hx, hy)], 36, mink(.9)); line(c, [(540 - g - 8, 1150), (ex - 40, 1010), (hx, hy)], 23, RIB)
        kn = (ex + 250, 760); f0 = (ex + 62, 1000)
        for w_, col in ((92, G), (74, K)): line(c, [(ex + 330, 560), kn, (f0[0] + 34, f0[1] - 70)], w_, col)
        c.save(); c.translate(f0[0], f0[1] + 4); c.rotate(.0); c.scale(-1, 1); Q = (('M', -.44, -1.0), ('C', -.46, -.60, -.56, -.36, -.50, -.10), ('C', -.46, .02, -.20, .02, -.05, -.05), ('C', .15, -.10, .30, .0, .55, .02), ('C', .86, .06, 1.02, -.06, .92, -.20), ('C', .80, -.34, .30, -.44, .10, -.72), ('L', .06, -1.0)); c.scale(128, 128); path(c, *Q); fillc(c, K); path(c, *Q); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*G); c.set_line_width(.075); c.stroke(); [line(c, [(.80 - .13 * i, -.16 - .03 * i), (.84 - .13 * i, -.02 - .01 * i)], .040, G, .9) for i in range(1, 4)]; c.restore()
        path(c, ('M', 700, 240), ('C', 760, 420, 800, 560, 760 + 6 * math.sin(t * 3), 720), ('L', 1200, 760), ('L', 1200, 200), 'Z'); c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgba(*G, .85); c.set_line_width(11); c.stroke()
        for a_, e_, h_, s_ in (((1010, 420), (980, 590), (hx, hy) if not tied else (870, 760), 1), ((960, 380), (760, 520), (hx - 60, hy + 40) if not tied else (780, 740), -1)): darkarm39(c, a_, e_, h_, s_, 58)
        if tied: [line(c, [(540 - g + math.cos(a) * 170, 1050 + math.sin(a) * 170), (540 - g + math.cos(a) * 230, 1050 + math.sin(a) * 230)], 12, SUN_L, 1 - ramp(u, q + .2, q + .4)) for a in [i * .628 for i in range(10)]]
def s_quiet(c, t, u, d):
    """It holds."""
    with cam(c, lerp(1.20, 1.14, ease(u / d)), 540, 800):
        def over(c_): ribbon45(c_, cut45(3) + 26, 1, 1.0, t * .3, .95, 1); Y = lerp(cut45(3) - 60, -420, ease(u / d)); a, b = slit45(Y); leaner45(c_, a + b + 6, Y, 1, 66, t, 1.0)
        up45(c, t, 'night', 0, trees=hole45, w=1.0, over=over)
def s_sleep(c, t, u, d):
    """Even the water whispers."""
    with cam(c, lerp(1.06, 1.12, ease(u / d)), 520, 960): seat45(c, t * .4, 'night', 1300, u, dict(mood='calm', blink=1, tilt=.12, hands=((-.10, .20), (.12, .20))), dict(blink=1), .80); [soundword(c, 'z', 560 + 26 * i, 700 - 20 * i, 72, PAPER, (u * 1.1 + i * .45) % 1.35, 1.3, 34, -56) for i in range(2)]
# ---------------- sunrise ----------------
def bowat45(c, S, z=1.08, h=30): x, y = S.P(cx45(z), h, z); k = S.m(z); i = 7; a, b = S.P(cx45(z) - gap45(i, h) - .6, h, z), S.P(cx45(z) + gap45(i + 40, h) + .6, h, z); [(line(c, [(a[0], y + q * k), (b[0], y - q * k)], .95 * k, INK), line(c, [(a[0], y + q * k), (b[0], y - q * k)], .55 * k, RIB)) for q in (.5, -.5)]; bow(c, x - 2.5 * k, y, 6.4 * k, S.t, .4, 1.0, INK)
def s_dawn(c, t, u, d):
    """Everything is orange, him included."""
    SUNNY[0] = ease(ramp(u, .10, .50)); v = ease(u / d); S = Slot45(t, 'dawn', zc=lerp(.10, .30, v), camh=12, hy=900); A = trees45(c, S, skip=(0,)); A.setdefault(1.08, []).append(lambda: bowat45(c, S)); A.setdefault(.985, []).append(lambda: (him45(c, S, .98, -.6, mood='calm' if u < .8 else 'happy', look=(0, -.6), hands=((-.22, -.16), (.22, -.18)) if u > .7 else ((-.15, .19), (.15, .19))), rat45(c, *S.P(cx45(.98) + 3.0, 0, .98), 2.1 * S.m(.98), t, 1, -1)))
    S.draw(c, A, under=[lambda: [(oval(c, *S.P(cx45(z) + o, 0, z), 2.4 * S.m(z), .5 * S.m(z)), fillc(c, 'D8ECF4', .85)) for z, o in ((.6, -2), (.8, 2.6), (1.4, -1.5), (1.9, 1), (2.6, 0), (3.4, .6)) if z - S.zc > .2]]); x = S.P(cx45(1.6), 0, 1.6)[0]; beam45(c, x + 40, -60, 420, 1500, 120, 420, .34, 'FFF6D8'); rays(c, x + 30, 260, t, .10, 14)
def land45(c, t, y=1010, tod='dawn', seed=3, dx=0.0, tilt=0.0, swell=0.0):
    """On top: the sky, some far tables of rock, and the ground."""
    P = P45(tod); c.rectangle(-400, -400, W + 800, H + 900); lgrad(c, 0, 0, 0, y, ((0, '6CA4EE'), (.6, 'FFDCB4'), (1, 'FFF0D0'))); c.fill(); sun_(c, 250 + dx * .1, y - 130, 74, t); [(poly(c, [(x, y + 10), (x + 40, y - h), (x + w - 40, y - h), (x + w, y + 10)]), fillc(c, 'E8A08A', .75)) for x, w, h in ((-60 + dx * .15, 230, 110), (560 + dx * .15, 330, 170), (960 + dx * .15, 240, 90))]
    g = lambda x: y - swell * 90 * math.exp(-((x - 540) / 420) ** 2) + 9 * math.sin(x * .010 + seed) + 5 * math.sin(x * .027); X = range(-400, 1500, 30); poly(c, [(x, g(x)) for x in X] + [(1500, 2400), (-400, 2400)]); lgrad(c, 0, y, 0, y + 760, ((0, 'F8B878'), (.5, 'DB7E4C'), (1, 'A84C4C'))); c.fill(); [line(c, [(x, g(x) + 58 + 64 * j + 11 * math.sin(x * .008 + j)) for x in X], 13, rgb('FFE4B4' if j % 2 else 'C8603E'), .32) for j in range(12)]; line(c, [(x, g(x)) for x in X], 11, INK); return g
def s_truck(c, t, u, d):
    """Somebody has come to work."""
    SUNNY[0] = 1.0; k = out_cubic(ramp(u, -.12, .62)); x = lerp(-620, 520, k); b = 5 * math.sin(t * 30) * (1 - k); n = .05 * math.exp(-max(0, u - .62) * 6) * math.sin((u - .62) * 26) if u > .62 else 0
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 940):
        land45(c, t, 1120); needle45(c, x - 560, 700 + b, 1180, .060 + n, 1, 1, t, 1.1); truck45(c, x, 1150 + b, 880, t, tilt=n, who=lambda q: (q.save(), q.scale(1 / 880, 1 / 880), dot45(q, 166, -292, 34, t, (.6, 0), hands=None, tape=False), q.restore()))
        R = random.Random(3); [(c.new_path(), c.arc(x - 470 - 90 * i - 60 * R.random(), 1130 - 30 * R.random(), (34 + 14 * i) * (1 - k * .7), 0, 7), fillc(c, 'FFE0B4', .7 * (1 - ramp(u, .5, 1.1)))) for i in range(6)]
def s_over(c, t, u, d):
    """That is one way to put a tree somewhere."""
    SUNNY[0] = 1.0; c.rectangle(0, 0, W, H); lgrad(c, 0, 0, 0, 1500, ((0, '6CA4EE'), (.7, 'FFDCB4'), (1, 'FFF0D0'))); c.fill(); rays(c, 540, 760, t, .42, 16, (1, 1, .9)); glow(c, 540, 760, 620, (1, 1, .9), .7)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 800): needle45(c, 880, 1500, 1900, -math.pi / 2 - .05, 1, 0, t, 1.3); dot45(c, 500, 800, 150, t, (0, .5), mood='squint', hands=(((190, 1200), (330, 1300)), ((850, 1180), (870, 1000)))); path(c, ('M', -300, 1250), ('C', 100, 1200, 300, 1230, 540, 1216), ('C', 800, 1200, 1000, 1240, 1400, 1210), ('L', 1400, 2300), ('L', -300, 2300), 'Z'); lgrad(c, 0, 1210, 0, 1900, ((0, 'F8B878'), (.4, 'DB7E4C'), (1, '8E3A4A'))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); [line(c, [(x, 1290 + 70 * j + 14 * math.sin(x * .009 + j)) for x in range(-100, 1240, 40)], 13, rgb('FFE4B4' if j % 2 else 'C8603E'), .32) for j in range(9)]
def s_dot(c, t, u, d):
    """She does not look at him. She looks at the trees."""
    SUNNY[0] = 1.0; q = dot1.t1 - START['s_dot']; lk = (.7, .7) if u < q else (-.7, .8)
    with cam(c, lerp(1.0, 1.09, ease(u / d)), 520, 800): land45(c, t, 1060, dx=200); truck45(c, 1010, 1100, 620, t, load=True); needle45(c, 1240, 330, 1500, math.pi * .86, 1, 0, t, 1.2); dot45(c, 470, 760, 172, t, lk, say_(dot1, t), 1 if .10 < u < .18 else 0, .03 * math.sin(t * 7) * (say_(dot1, t) > 0), 'squint', hands=(((120, 1200), (270, 1080)), ((800, 1240), (742, 1066))))
def s_bow(c, t, u, d):
    """That one."""
    SUNNY[0] = 1.0; k = out_back(ramp(u, .02, .22), 1.6)
    with cam(c, lerp(1.10, 1.18, u / d), 540, 800): up45(c, t, 'dawn', 0, trees=hole45, over=lambda c_: ribbon45(c_, cut45(3) + 26, 1, 1.0, t, 1.0, 1)); arm3(c, (120, 1700), (270, 1390), (lerp(330, 424, k), lerp(1380, 1080, k)), 210)
def tops45(c, t, a=1.0):
    """The two of them and the truck, from straight above, at the edge."""
    x, b = slit45(cut45(3)); X = x - b - 150; Y = cut45(3) + 20; c.save(); c.translate(X - 190, Y - 80); c.rotate(-1.35); rr(c, -62, -140, 124, 280, 26); fs45(c, '3FB6B0', 8); rr(c, -50, -126, 100, 120, 10); fs45(c, 'F4EBDD', 6); oval(c, 0, -76, 40, 40); fs45(c, 'E0463C', 6); [line(c, [(0, -76), (30 * math.cos(q), -76 + 30 * math.sin(q))], 4, INK, .6) for q in (0, 1.05, 2.1, 3.15, 4.2, 5.25)]; rr(c, -46, 14, 92, 50, 12); fs45(c, 'BDEBFF', 6); c.restore()
    c.save(); c.translate(12, 14); oval(c, X, Y + 20, 34, 26); fillc(c, (.10, .03, .12), .3); c.restore(); top44(c, X + 20, Y + 78, 50, t, False, 0, 1, 1.5, 1.0, 0); oval(c, X + 26, Y, 42, 26, 1.4); fs45(c, '5E7FC0', 7); c.new_path(); c.arc(X + 26, Y, 24, 0, 7); fs45(c, 'EDEAF6', 6); c.new_path(); c.arc(X + 26, Y + 2, 12, 0, 7); fs45(c, 'EDEAF6', 5); needle45(c, X - 130, Y - 130, 330, .62, 1, 0, t, .8)
def s_never(c, t, u, d):
    """From up here it looks different."""
    SUNNY[0] = 1.0; z = lerp(1.85, 1.30, ease(u / d)); y = cut45(3) + 40
    with view(c, z, 540 - 60, y, 540, 840): down45(c, t, hole45, 1.0, t * 1.6, 3); tops45(c, t)
def s_seam(c, t, u, d):
    """Oh."""
    SUNNY[0] = 1.0; k = ease(ramp(u, 0, d - .5)); z = math.exp(lerp(math.log(1.30), math.log(.50), k)); y = lerp(cut45(3) + 40, 960, k)
    with view(c, z, lerp(480, 540, k), y, 540, lerp(840, 860, k)): down45(c, t, hole45, 1.0, t * 1.6, 3); tops45(c, t)
def s_shh(c, t, u, d):
    """Please."""
    SUNNY[0] = 1.0; b = .5 - .5 * math.cos(u * 2.6); r = .022 * math.sin(u * 2.6)
    with cam(c, lerp(1.06, 1.18, ease(u / d)), 540, 780, rot=r, dy=-26 * b): land45(c, t, 1070, dx=200, swell=.9 * b); truck45(c, 985, 1090 - 50 * b, 560, t, tilt=.05 * b); dot45(c, 470, 800, 188, t, (.2, .1), say_(dot2, t), 1 if 1.35 < u < 1.44 else 0, -.04, 'warn', hands=(None, ((870, 1260), (736, 1026))), whisper=1)
def s_last(c, t, u, d):
    """And then it breathes in."""
    SUNNY[0] = 1.0; v = u / d; b = math.sin(u * 2.4); S = Slot45(t, 'day', zc=lerp(.30, .20, ease(v)), camh=12, hy=905); A = {z: [lambda z=z, i=i: bridge45(c, S, z, seed=i + 1, bend=.55 * max(0, b))] for i, z in enumerate(ZT45)}; A.setdefault(.985, []).append(lambda: (him45(c, S, .98, -.5, look=(0, -1), mood='scared', hands=((-.10, -.10), (.10, -.10)), tilt=-.10), rat45(c, *S.P(cx45(.98) + 3.0, 0, .98), 2.1 * S.m(.98), t, 1, -1, (0, -1), scared=1)))
    S.draw(c, A, shift=.55 * max(0, b), under=[lambda: S.stream(c, .55, k=.72)]); x, y = S.P(cx45(1.08), 29, 1.08); beam45(c, x - 60, -40, 440, 1240, 90, 260, .26); crumbs(c, u - .25, x - 110, x + 110, y + 20, 14, 900, 3, s=(3, 8), y1=1230)
SHOTS = [(0, s_tree), (hook.at(7) - .08, s_thirty), (hook.at(11) - .10, s_wet), (hook.at(17) - .08, s_run), (back.t0 - .08, s_trees), (back.at(6) - .08, s_dark), (title.t0 - .20, s_title),
         (sky.t0 - .10, s_blue), (sky.at(4) - .08, s_storm), (sign.t0 - .10, s_brown), (sign.at(4) - .08, s_stick), (sign.at(9) - .08, s_roar), (up.t0 - .10, s_race), (up.at(4) - .08, s_climb), (up.at(8) - .08, s_feet),
         (wall.t0 - 1.12, s_flood), (wall.t0 - .10, s_trees2), (wall.at(2) - .08, s_cooler), (wait.t0 - .10, s_ledge), (wait.at(8) - .08, s_look), (same.t0 - .10, s_one), (same.at(3) - .08, s_two), (same.at(6) - .08, s_dist),
         (bend.t0 - .10, s_mid), (bend.at(7) - .08, s_nothing), (bend.t1 + .28, s_snap), (groan.t0 - .06, s_groan), (groan.at(4) - .08, s_notwater), (light.t0 - .10, s_warm), (light.at(4) - .08, s_rim), (light.at(8) - .08, s_sew), (light.at(17) - .08, s_tie), (light.at(21) - .10, s_quiet), (light.at(23) + .26, s_sleep),
         (sun.t0 - .12, s_dawn), (sun.at(4) - .10, s_truck), (sun.at(11) - .24, s_over), (dot1.t0 - .14, s_dot), (dot1.t1 + .02, s_bow), (seam.t0 - .10, s_never), (seam.at(5) - .26, s_seam), (dot2.t0 - .10, s_shh), (dot2.t1 + .28, s_last)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title'}
def draw(c, t):
    c.set_source_rgb(*rgb('43265A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_dawn' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (c.save(), c.translate(0, 200), follow_button(c, t - TOTAL + 1.0), c.restore()) if t > TOTAL - 1.0 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep45_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
