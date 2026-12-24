"""Episode 16: the dud. A New Year's rocket does not go off, and a narrator gives very good advice about it: do not light it, do not lean over it, back up, more, gently. At 3 AM the bucket sneezes and he says "Excuse me."
He is the rocket. It says TO THE MOON on it, that is 239,000 miles straight up, and it is afraid of heights.
What gives it away: the two O's of MOON are full moons with craters, and the craters look at whoever has the lighter; some pictures are seen through two round holes in cardboard; the title says WE. The first and the last picture are the same label."""
import sys
from assets_dud import *
from assets_wolf import crescent

PLAN = [('hook', .22, .30), ('call', .08, .30), ('rules', .08, .28), ('back', .08, .50), ('title', .08, .42), ('label', .10, .50), ('wait', .10, .34), ('spark', .08, .62), ('buck', .10, .80), ('soak', .05, .62), ('torch', .12, .50), ('two', .12, .55), ('three', .12, .42), ('sleep', .08, .95), ('sun', .16, .48), ('ask', .12, .85), ('end', .12, 1.25)]
L, TOTAL = timeline('ep16', PLAN)
CH = caption_chunks(L); SAY['kyle'] = rgb('C4E84E'); SAY['rocket'] = SUN      # the narrator's own colour: it is him
hook, call, rules, back, title, label, wait, spark, buck, soak, torch, two, three, sleep_, sun, ask, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(8) - .10: ch['col'] = EMBER
FIZZ = hook.at(5) - .10                                   # the spark has gone in, and that is all
TIP = buck.at(14) + .16                                   # it slides off the shovel
WET = TIP + .34
ACHOO = three.words[4][2] + .30
DAWN = sun.t0 - .12
M0, M1 = 1440, 1934      # midnight; 8:14 AM, sunrise in Grand Rapids, Michigan, on Jan 1, 2027
minute = clock([(0, 1440), (call.t0, 1440), (rules.t0, 1441), (back.t0, 1442), (title.t0, 1443), (label.t0, 1444), (label.t1, 1445), (wait.t0 + .1, 1446), (wait.t1, 1449), (spark.t1, 1452), (buck.t0 - .12, 1453), (buck.t0 + .04, 1460), (WET, 1462), (soak.t0, 1463), (soak.t1 + .5, 1470), (torch.t0 - .10, 1471), (torch.t0 + .16, 1500), (torch.t1 + .4, 1503), (two.t0 - .10, 1504), (two.t0 + .16, 1560), (two.t1 + .45, 1563), (three.t0 - .10, 1564), (three.t0 + .16, 1620), (three.t1, 1621), (sleep_.t1 + .8, 1624), (DAWN - .04, 1625), (DAWN + .16, 1934), (TOTAL, 1936)])
def night_sky(t): return 1 - ramp(t, 15, 26)      # the neighbours run out of fireworks
def pt(c, t, **k): k.setdefault('show', night_sky(t)); bg16(c, 'party', t, **k)
EARS, DOWN = ((-.21, -.20), (.21, -.20)), ((-.15, .19), (.15, .19))
def mixh(a, b, k): return tuple((lerp(p[0], q[0], k), lerp(p[1], q[1], k)) for p, q in zip(a, b))
def shade_(c, x, y, a, b=None, k=.35): soft(c, x, y, a, b or a * .16, (.10, .06, .28), k)

# ---------------- nothing happens ----------------
def s_dud(c, t, u, d):
    """Three, two, one."""
    b = 1 - ramp(t, 0, FIZZ); on = t < FIZZ; h = ease(ramp(t, FIZZ + .30, FIZZ + .62)); q = t - FIZZ
    with Cam(c, 1.03 + .07 * ease(u / d), 540, 860):
        pt(c, t); shade_(c, 540, 1202, 420, 60); shade_(c, 128, 1240, 110); shade_(c, 962, 1240, 110)
        hero(c, 128, 1236, 330, hands=mixh(EARS, DOWN, h), mood='happy' if h < .5 else 'calm', look=(1, -.2), pack=False); kyle_small(c, 962, 1236, 350, t, face=-1, hands=mixh(((-.22, -.20), (.22, -.20)), ((-.17, .22), (.17, .22)), h), mood='grin' if h < .5 else 'oh', look=(-1, -.1), blink=1 if h < .5 else 0)
        rocket16(c, 540, 1195, 240, t, fuse=lerp(.42, 1, b), spark=(1 if on else 0), sh=1.0 if on else 0, board=True, flat=.6)
        if q > -.02: [puff(c, 625 + 30 * i + 26 * math.sin(i * 2) + 40 * q, 1150 - 150 * q * (1 + .3 * i) - 14 * i, (14 + 60 * q) * (1 - .12 * i), (.86, .86, .94), .75 * (1 - ramp(q, .2, 1.3))) for i in range(4)]
    vignette(c, .42)
def s_dont(c, t, u, d):
    """No."""
    n = hook.at(9) - .04; k = ease(ramp(u, .0, .42)); jx = 5 * math.sin(t * 23); lx = lerp(1180, 885, k)
    with Cam(c, 1.0 + .06 * ease(u / d), 600, 900, 0, shake(t, n, 14)):
        pt(c, t, dx=-240); shade_(c, 380, 1300, 560, 80); rocket16(c, 372, 1292, 440, t, fuse=.42, board=True, flat=.6, live=.45, look=(1.0, .55), rot=-.035 * k); sleeve(c, (1240, 1500), (lx + 70 + jx, 1190), 260, 1, rgb(HOOD), rgb(SKK)); lighter16(c, lx + jx, 1105, 260, 1 - ramp(t, n + .05, n + .12), t, -.10); cross_(c, 850, 985, 150, t - n)
    vignette(c, .42)
def s_stare(c, t, u, d):
    """What it sees when it opens its eyes for the first time."""
    lid = max(1 - ease(ramp(u, .02, .34)), math.exp(-((u - 1.62) / .06) ** 2)); b = math.sin(math.pi * ramp(t, call.at(3), call.at(3) + 1.1)) ** .6
    def seen(k): pt(k, t); [guest16(k, x, 838 + 16 * (i % 2), 124, i, look=(s_, .35), blow=b if i == 2 else 0) for i, (x, s_) in enumerate(((78, .8), (322, .5), (760, -.5), (1004, -.8)))]; bust(k, 540, 868, 138, t, mood='sad', look=(0, .5), halo=False)
    peep16(c, seen, lid, 352, 800, 440, sway=(4 * math.sin(t * 1.3), 3 * math.sin(t * 1.9)))
def s_kyle(c, t, u, d):
    """Kyle."""
    k = out_back((t - call.at(7)) / .26, 1.8); fl = .5 + .08 * math.sin(t * 27)
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 760): pt(c, t, dx=-120); wash(c, (.03, .02, .12), .22); kyle16(c, 540, 815, 180, t, hands=((-1.30, 3.3), (.86, 2.35)), bends=(1, -1), open_=(1, 0), mood='grin', look=(.35, .55), glint='FFB347'); soft(c, 560, 1000, 330, 420, rgb('FFB347'), .34 * fl); lighter16(c, 540 + .92 * 180, 815 + 1.72 * 180, 210, 1, t, .05); tally_sign(c, 'KYLE', 540, 386, k, rgb(VEST), 84, -.03)
    vignette(c, .45)
LIGHTERS = ('FF6438', '5CE0C0', 'F2578A', 'FFC23D')
def s_take(c, t, u, d):
    """He has more than one."""
    T0 = call.at(11) + .02; g = .47; n = int((t - T0) / g) if t > T0 else -1; v = (t - T0) - n * g if n >= 0 else 0; n = min(n, 3); grab = ease(ramp(v, .12, .24)) * (1 - ease(ramp(v, .26, .42))) if n >= 0 else 0; back_ = ease(ramp(v, .24, .42))
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 860):
        pt(c, t, dx=-200); kx, ky = 640, 905; hx, hy = lerp(392, 600, grab), lerp(1010, 930, grab)
        kyle16(c, 838, 742, 152, t, hands=((-1.32, 1.18), (1.25, 3.4)), bends=(-1, -1), front=(True, True), open_=(0, 1), mood='grin' if v < .22 else 'oh', look=(-.8, .4))
        bust(c, 262, 772, 150, t, hands=((-.55, 2.55), None), bends=(1, -1), front=(True, True), mood='tired', look=(1, .1), halo=False)
        [lighter16(c, 208 + 58 * i, 1095 - 20 * (i % 2), 150, 0, t, .25 * (-1) ** i, LIGHTERS[i]) for i in range(max(0, n))]; sleeve(c, (262 + 123, 772 + 262), (hx, hy), 150, -1)
        if 0 <= n <= 3:
            x, y = (kx - 6, ky - 62) if v < .24 else (lerp(kx - 6, 208 + 58 * n, back_), lerp(ky - 62, 1095, back_) - 130 * math.sin(math.pi * back_)); lighter16(c, x, y, 150 * max(.02, out_back(v / .10, 2)), 1 if v < .22 else 0, t, .9 * back_, LIGHTERS[n])
    vignette(c, .42)

# ---------------- the rules ----------------
def s_pick(c, t, u, d):
    """One."""
    n = rules.at(1) + .10; k = ease(ramp(u, 0, .30)); r_ = ease(ramp(t, n, n + .2)); hx = lerp(-60, 250, k) - 60 * r_
    with Cam(c, 1.02 + .05 * ease(u / d), 540, 800): pt(c, t, dx=-90); shade_(c, 620, 1214, 420, 60); rocket16(c, 640, 1200, 250, t, fuse=.42, board=True, flat=.7, live=.4, look=(-1, .1), rot=.045 * k); sleeve(c, (-240, 1330), (hx, 880), 260, 1); cross_(c, 285, 800, 165, t - n)
    vignette(c, .42)
def s_shake(c, t, u, d):
    """Two."""
    n = rules.at(6) - .02; a = 1 - .75 * ramp(t, n, n + .15); jx, jy = 34 * a * math.sin(t * 41), 18 * a * math.sin(t * 57); r = .16 * a * math.sin(t * 41 + .8)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 800): pt(c, t, dx=-210); bust(c, 540, 560, 158, t, hands=((-1.30, 2.62), (1.30, 2.62)), bends=(1, -1), front=(False, False), mood='happy', halo=False); c.save(); c.translate(540 + jx, 1010 + jy); c.rotate(r); rocket16(c, 0, 250, 225, t, fuse=.42, flat=1, live=1, dizzy=1, wide=.6); c.restore(); [(c.save(), c.translate(540 + k * 190 + jx, 975 + jy), c.rotate(k * -.35 + r), c.save(), c.scale(.8, 1), c.new_path(), c.arc(0, 0, 62, 0, 2 * math.pi), c.restore(), fill_stroke(c, EMBER, 15), c.restore()) for k in (-1, 1)]; [line(c, [(540 + k * (330 + 34 * i), 740 + 70 * i), (540 + k * (372 + 34 * i), 860 + 40 * i)], 13, PAPER, .9) for k in (-1, 1) for i in range(2)]; cross_(c, 540, 1080, 165, t - n)
    vignette(c, .42)
def s_face(c, t, u, d):
    """Three. From the other side."""
    k = ease(ramp(u, .10, rules.at(12) - rules.at(7) + .1)); q = t - rules.at(14); a = rules.at(16) - .05; o = ease(ramp(t, a - .25, a)); r = lerp(120, 392, k) + 24 * o; y = lerp(850, 770, k); lid = .50 * ease(ramp(t, a + .10, a + .35)) + .06 * math.sin(t * 40) * (t > a + .2)
    def seen(c_):
        pt(c_, t); bust(c_, 540, y, r, t, mood='calm' if o < .2 else 'happy', look=(0, .5) if o < .2 else (0, .2), talk=.95 * o, halo=False, tilt=.05 * math.sin(t * 2))
        if q > -.2:      # it is all over his face
            for dx, dy, w in ((-.30, .50, .11), (.30, .56, .09), (.12, .72, .07)): oval(c_, 540 + dx * r, y + dy * r, w * r * min(1, ramp(q, -.2, 0)), w * r * .7 * min(1, ramp(q, -.2, 0))); fill_stroke(c_, rgb('F7F2DC'), r * .03)
        if t > a: stink16(c_, 540, y + r * .55, r * 1.25, t, ramp(t, a, a + .3), 9); wash(c_, rgb('8FD84A'), .26 * ramp(t, a + .1, a + .5))
        if q > 0: kb = out_back(ramp(t, rules.at(16) - .12, rules.at(16) + .10), 1.6); dip16(c_, 838, lerp(1420, 1128, kb), 330, 1, t)
    peep16(c, seen, lid, 352, 800, 440, sway=(4 * math.sin(t * 1.3), 3 * math.sin(t * 1.9)))
def s_back(c, t, u, d):
    """Four. Take your time."""
    S = [1560, 900, 520, 0]; T_ = [back.at(1) - .02, back.at(3) + .04, back.at(4) + .04]; i = sum(1 for q in T_ if t > q); q = ease(ramp(t, T_[i - 1], T_[i - 1] + .24)) if i else 0; s0, s1 = S[max(0, i - 1)], S[i]; s_ = lerp(s0, s1, q) if i else S[0]; hop = 46 * math.sin(math.pi * q) if i and q < 1 else 0; happy = t > back.at(5) - .05
    feet = lambda s: 1012 + (s - 200) * .60
    def seen(c_):
        if i < 3 or q < .5: pt(c_, t); w = u * 22; hero(c_, 540, feet(s_) - hop, max(60, s_), feet=((-.08 + .05 * math.sin(w) * (q < 1), 0), (.08 - .05 * math.sin(w) * (q < 1), 0)), mood='calm' if i < 2 else 'scared', look=(0, .3), pack=True, hands=((-.24, -.02), (.24, -.02)) if i else DOWN)
        else: w = math.sin(t * 13) if happy else 0; pt(c_, t, behind=lambda k: (guest16(k, 250, 742, 46, 0, look=(1, .2)), kyle_head(k, 398, 738, 48, look=(1, .2), mood='grin'), bust(k, 540, 730, 50, t, hands=((-1.0, 3.2), (1.45 + .35 * w, -.75)), bends=(1, -1), mood='happy' if happy else 'calm', halo=False), guest16(k, 690, 742, 46, 1, look=(-1, .2)), guest16(k, 830, 744, 46, 3, look=(-1, .2), blow=.7 * (math.sin(t * 5) > .2))))
    peep16(c, seen, max(math.exp(-((t - back.at(5) - .30) / .07) ** 2), .16 * ease(ramp(t, back.at(5), back.at(5) + .3))), 352, 800, 440, sway=(4 * math.sin(t * 1.3), 3 * math.sin(t * 1.9)))
def s_title(c, t, u, d):
    with Cam(c, 1.07 - .06 * ease(u / d), 540, 1250):
        pt(c, t, dy=-40); glow(c, 540, 1130, 420, rgb('CFC4FF'), .45); shade_(c, 540, 1238, 230, 40); rocket16(c, 540, 1234, 128, t, fuse=.42, board=True, flat=.6, live=.4, look=(0, -.4)); drift16(c, 1392, 'party', 2)
        for x, y, i in ((92, 1452, 0), (262, 1470, 1), (836, 1466, 2), (1000, 1450, 3)): back16(c, x, y - 12 * abs(math.sin(t * 2 + x)), 74, i, .92, t)
        back16(c, 660, 1462, 76, 4, .92, t); c.save(); c.translate(0, 0); head(c, 452, 1456, 80, face=False, halo=False); c.restore(); drift16(c, 1562, 'party', 5)
    with Cam(c, .97, CX, 560): title16(c, u, 560)
    vignette(c, .45)

# ---------------- to the moon ----------------
def s_label(c, t, u, d):
    """They look at each other, both through two round holes."""
    m = label.at(5); lk = ease(ramp(t, m - .1, m + .15)); j = (7 * noise(t * .9), 6 * noise(t * .8, 2))
    peep16(c, lambda k: (pt(k, t, dx=-260, dy=-420), rocket16(k, 540 + j[0], 1640 + j[1], 525, t, fuse=.42, flat=.6, live=.25 + .6 * lk, look=(0, 0), wide=.5 * lk)), 0, 352, 800, 440, plastic=True)
    k = out_back(ramp(u, .12, .36), 1.6)
    if k > .05: [(c.save(), c.translate(x, 1160), c.rotate(s_ * .3), c.save(), c.scale(1, .82), c.new_path(), c.arc(0, 0, 118 * k, 0, 2 * math.pi), c.restore(), fill_stroke(c, EMBER, 20), c.restore()) for x, s_ in ((106, 1), (974, -1))]
def s_far(c, t, u, d):
    """That far."""
    v = ease(ramp(u, .06, d - .42)); n = int(239000 * v); sh = 5 * math.sin(math.pi * v)
    with Cam(c, 1.0, 540, 900, sh * noise(t * 9), 0): upward16(c, v, t)
    s_ = f'{n:,}'; rrect_(c, 540 - 330, 380, 660, 236, 58, INK, 10, PAPER); text(c, s_, 540, 520, 156, SUN); text(c, 'MILES', 540, 588, 62, PAPER, track=8); vignette(c, .35)
def s_up(c, t, u, d):
    """All of it in this direction."""
    a = label.at(9); k = ease(ramp(t, a - .05, a + .55)); g = ramp(t, label.t1 + .02, label.t1 + .22)
    with Cam(c, 1.02 + .04 * k, 540, 1000, 0, lerp(-110, 90, k)):
        pt(c, t, dx=-170, dy=-190); [poly(c, [(500, 340 - 170 * i - (t * 190) % 170), (540, 290 - 170 * i - (t * 190) % 170), (580, 340 - 170 * i - (t * 190) % 170)], False) or (c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_line_join(cairo.LINE_JOIN_ROUND), c.set_source_rgba(*SUN, .95), c.set_line_width(20), c.stroke()) for i in range(4)]
        shade_(c, 540, 1392, 520, 70); rocket16(c, 540, 1385, 288, t, fuse=.42, board=True, flat=1.0, live=lerp(.7, 1, k), look=(0, lerp(0, -1.05, k)), wide=.55 * k, sweat=ramp(t, a + .1, a + .3), sh=.9 * k, talk=.45 * math.sin(math.pi * g) if 0 < g < 1 else 0)
    vignette(c, .45)

# ---------------- Kyle, no ----------------
def s_wait(c, t, u, d):
    """Tick, tick."""
    left = 20 - 6.2 * ramp(t, wait.at(1), START['s_nobody'])
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 900): pt(c, t, dx=-60); shade_(c, 250, 1190, 200); shade_(c, 480, 1190, 120); sit(c, 236, 1184, 330, t, hug=1.0, mood='calm', look=(1, .1)); w = math.sin(t * 24); kyle_small(c, 470, 1186, 390, t, feet=((-.07, 0), (.08, -.03 * max(0, w))), hands=((-.20, .02), (.20, .02)), mood='grin', look=(1, .1)); eggtimer16(c, 800, 1240, 520, left, t)
    vignette(c, .42)
def s_nobody(c, t, u, d):
    """On tiptoe."""
    a = wait.at(8) - .02; got = t > a; w = u * 9; x = lerp(120, 470, ramp(u, 0, a - START['s_nobody'])) if not got else 470 - 150 * ease(ramp(t, a + .02, a + .34)); st = math.sin(w)
    with Cam(c, 1.0 + .05 * ease(u / d), 540, 900, 0, shake(t, a, 10)):
        pt(c, t, dx=-250); shade_(c, 820, 1222, 230, 36); shade_(c, x, 1234, 120); rocket16(c, 820, 1214, 150, t, fuse=.42, board=True, flat=.8, live=.75, look=(-1, .1), wide=.4 if u > .5 else 0)
        if got: g = ease(ramp(t, a - .02, a + .10)); hx = x - 118; line(c, [(x - 34, 1232 - 300), (hx, 1232 - 318)], 70, INK); line(c, [(x - 34, 1232 - 300), (hx, 1232 - 318)], 46, rgb(HOOD)); sleeve(c, (-190, 1090), (lerp(-120, hx, g), 1232 - 318), 200, 1)
        kyle_small(c, x, 1232 - 10 * abs(st), 520, t, feet=((-.10 - .07 * st, -.05 * max(0, st)), (.10 + .07 * st, -.05 * max(0, -st))) if not got else ((-.04, -.02), (.16, -.06)), hands=((.17, -.10 + .02 * math.sin(t * 9)), (.27, -.04 + .02 * math.cos(t * 9))) if not got else ((-.16, -.16), (.24, -.16)), lean=.24 if not got else -.10, mood='sneaky' if not got else 'oh', look=(1, .1) if t < a + .4 else (-1, 0), glint='FFB347' if not got else None)
    vignette(c, .42)
def s_spark(c, t, u, d):
    """Oooh."""
    a = spark.at(6) - .06; k = out_back((t - a) / .24, 1.8); f = .8 + .2 * math.sin(t * 31)
    with Cam(c, 1.0 + .07 * ease(u / d), 540, 780): pt(c, t, dx=-230); wash(c, (.03, .02, .12), .26); rocket16(c, 170, 1130, 128, t, fuse=.42, board=True, flat=1, live=1, look=(1, -.35), wide=.6, sh=.4, lit=.9); kyle16(c, 640, 830, 176, t, hands=((-1.25, 3.3), (.98, 1.45)), bends=(1, -1), open_=(1, 0), mood='grin', look=(.7, -.1), glint='FFF0B8'); soft(c, 810, 800, 520, 560, rgb('FFD27A'), .30 * f); sparkler16(c, 640 + 1.12 * 176, 830 + 1.35 * 176, 330, t, .10, 1.0, lerp(1, .82, u / d))
    if k > .05:
        with Cam(c, max(.02, k), 540, 430, rot=-.04): text(c, '2,000\u00b0F', 540, 480, 178, rgb('FFB02E'), stroke=24)
    vignette(c, .42)
def s_no(c, t, u, d):
    """No."""
    hit = spark.at(9) + .10; q = t - hit; v = ramp(t, hit - .34, hit); on = 1 if q < 0 else 0
    with Cam(c, 1.04 + .03 * ease(u / d), 560, 800, 0, shake(t, hit, 26, 8, 40)):
        pt(c, t, dx=-230); wash(c, (.03, .02, .12), .22); shade_(c, 150, 1150, 90); hero(c, 150, 1146, 330, hands=((-.20, .05), (.27, -.10 + .1 * v)), lean=.16, mood='smug', look=(1, 0)); kyle16(c, 660 + 46 * out_cubic(q / .3) * (q > 0), 830, 176, t, hands=((-1.25, 3.3), (.98, 1.45)), bends=(1, -1), open_=(1, 0), mood='grin' if q < 0 else 'oh', look=(.7, -.1), glint='FFF0B8' if on else None, snowy=1 if q > 0 else 0, tilt=.14 * out_cubic(q / .2) * (q > 0)); sparkler16(c, 660 + 1.12 * 176 + 46 * out_cubic(q / .3) * (q > 0), 830 + 1.35 * 176, 330, t, .10 + .3 * ease(ramp(q, .1, .5)), on, .82)
        if on: x, y = lerp(250, 660, v), lerp(950, 830, v) - 120 * math.sin(math.pi * v); c.new_path(); c.arc(x, y, 44, 0, 2 * math.pi); fill_stroke(c, rgb('F6F9FF'), 11) if v > 0 else None
        else: splat16(c, 700, 830, q, 1.2); [puff(c, 868 + 14 * math.sin(i), 730 - 210 * q * (1 + i * .3), 18 + 50 * q, (.8, .8, .88), .6 * (1 - ramp(q, .2, .9))) for i in range(4)]
    vignette(c, .42)

# ---------------- the bucket ----------------
def s_ring(c, t, u, d):
    """Time."""
    with Cam(c, 1.05 + .06 * ease(u / d), 540, 860): pt(c, t, dx=-60); shade_(c, 540, 1240, 300, 50); eggtimer16(c, 540, 1230, 760, 0, t, 1.0)
    vignette(c, .42)
def s_get(c, t, u, d):
    """Ready for anything."""
    b, sh_ = out_back(ramp(t, buck.at(3) - .12, buck.at(3) + .12), 1.6), out_back(ramp(t, buck.at(8) - .12, buck.at(8) + .12), 1.6); sw = .06 * math.sin(t * 6)
    with Cam(c, 1.02 + .05 * ease(u / d), 540, 860):
        pt(c, t, dx=-200); r = 150; x, y = 540, 640; bust(c, x, y, r, t, hands=((-1.95, 2.62), (1.85, 1.55)), bends=(1, -1), mood='calm', look=(0, .1), halo=False); goggles16(c, x, y, r, (0, .1))
        if b > .05: c.save(); c.translate(x - 1.95 * r, y + 2.55 * r); c.rotate(sw); c.scale(max(.02, b), max(.02, b)); bucket16(c, 0, 355, 330, t, slosh=1); c.restore(); c.save(); c.translate(x - 1.95 * r, y + 2.66 * r); c.scale(1, .8); c.new_path(); c.arc(0, 0, 44, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 14)
        if sh_ > .05: c.save(); c.translate(x + 1.95 * r, y + 1.55 * r); c.scale(max(.02, sh_), max(.02, sh_)); shovel_up16(c, 0, 0, 760, .10); c.restore(); c.new_path(); c.arc(x + 1.95 * r, y + 1.55 * r, 44, 0, 2 * math.pi); fill_stroke(c, EMBER, 14)
    vignette(c, .42)
def s_lower(c, t, u, d):
    """Nobody breathes."""
    k = ramp(u, 0, d); tr = 5 * math.sin(t * 19); bx = lerp(520, 640, ease(k)); hx = lerp(60, 170, ease(k)); by = 955 + tr * .5
    with Cam(c, 1.0 + .05 * ease(k), 600, 940):
        pt(c, t, dx=-120); shade_(c, 850, 1236, 220, 40); shade_(c, hx, 1236, 130); bucket16(c, 850, 1228, 350, t); w = math.sin(t * 5); hero(c, hx, 1232, 560, feet=((-.08 - .02 * w, 0), (.09 + .02 * w, -.02 * abs(w))), hands=((.23, .06), (.34, .01)), lean=-.06, mood='scared', look=(1, .1)); goggles16(c, hx + 1 + 34 * .06, 1232 - 560 * (.32 + .24 + .185), 560 * .185, (1, .1))
        shovel16(c, bx, by, bx - hx - 60, -.02, w=.42, load=lambda q: (q.save(), q.translate(-40, -78), q.rotate(math.pi / 2 - .02), rocket16(q, 0, 190, 128, t, fuse=.42, flat=1, live=1, look=(.4, -1), wide=.6, sh=.7), q.restore()))
    vignette(c, .42)
def s_plop(c, t, u, d):
    """I said gently."""
    v = ramp(t, TIP - .20, WET); q = t - WET; x = 540
    with Cam(c, 1.06 + .04 * ease(u / d), 540, 900, 0, shake(t, WET, 18, 7, 36)):
        pt(c, t, dx=-160); shade_(c, x, 1236, 330, 50); shovel16(c, 250 - 620 * ease(ramp(t, TIP + .05, TIP + .40)), 520 - 40 * v, 620, lerp(.16, .52, ease(ramp(t, TIP - .3, TIP + .05))), w=.34)
        inside = lambda k: rocket16(k, 0, -24 - 60 * math.exp(-max(0, q) * 7) * abs(math.sin(max(0, q) * 15)), 205, t, fuse=.42, flat=1, live=1, look=(0, -.2), wide=1 if q < .5 else .4, lid=.95 if .55 < q < .68 else 0, talk=.5 if q < .4 else 0, wet=1)
        if q < 0: c.save(); c.translate(lerp(380, x, v), lerp(620, 1190, v * v)); c.rotate(lerp(1.35, 0, ease(v))); rocket16(c, 0, 0, 205, t, fuse=.42, flat=1, live=1, wide=1, talk=.9, look=(0, .8)); c.restore(); bucket16(c, x, 1228, 460, t)
        else: bucket16(c, x, 1228, 460, t, inside, slosh=3 * math.exp(-q * 3)); splash16(c, x, 905, q, 1.25)
    vignette(c, .42)
def s_soak(c, t, u, d):
    """Everybody goes in. Not everybody."""
    k = ease(ramp(u, .05, 1.5)); off = 1 - ramp(u, .35, 1.0)
    with Cam(c, 1.10 - .08 * ease(u / d), 540, 1000): bg16(c, 'party', t, 'late', k, show=0, lights=off); shade_(c, 540, 1190, 200, 36); bucket16(c, 540, 1184, 250, t, lambda q: rocket16(q, 0, -14, 112, t, fuse=.42, flat=1, live=.8, look=(lerp(1, -1, ease(ramp(u, .5, 1.3))), 0)), lit=lerp(1, .86, k)); snow(c, t, .25, .5, .55 * k, (0, 1), .8)
    vignette(c, .42 + .14 * k)
def s_jan(c, t, u, d):
    """Eleven degrees."""
    a = soak.at(7); lk = ease(ramp(t, a + .30, a + .50)); ice = ease(ramp(u, .15, 1.1))
    with Cam(c, 1.0 + .07 * ease(u / d), 480, 860): bg16(c, 'late', t, lights=0, dx=-220, dy=-60); snow(c, t, .25, .5, .7, (0, 1)); shade_(c, 440, 1400, 480, 70); bucket16(c, 440, 1390, 650, t, lambda q: rocket16(q, 0, -36, 292, t, fuse=0, flat=1, live=1, look=(lerp(1.0, .1, lk), lerp(-.35, 0, lk)), wide=.35 * lk, frost=ice, sh=.7, small=False), lit=.92, ice=ice, handle=0); thermo16(c, 868, 600, 270, lerp(24, 11, ease(ramp(u, .1, .8)))); [breath(c, 420, 960, 80, t + .8 * i, 1.7, .5) for i in range(2)]
    vignette(c, .5)

# ---------------- one, two ----------------
def s_torch(c, t, u, d):
    """A little blue light on the other side of the fence."""
    a = torch.at(2) - .10; up = out_back(ramp(t, a, a + .30), 1.3); b = torch.at(7) - .06; m = 1 - ease(ramp(t, torch.at(5), torch.at(5) + .22)); fx = lerp(-60, 742, ease(ramp(u, .05, a - START['s_torch'] + .1)))
    def behind(k):
        if up > .02: y = lerp(1010, 690, up); kyle16(k, 640, y, 104, t, hands=((-1.2, 3.4), (1.28, .62)), bends=(1, -1), open_=(1, 0), mood='grin', look=(-.8, .5), mask=max(.02, m) if m > .02 else 0, glint='6FB4FF', lit=.92); blowtorch16(k, 640 + 1.45 * 104, y + .55 * 104, 170, t, -.35, 1.0)
        else: glow(k, fx, 800, 190, rgb('6FB4FF'), .95)
    with Cam(c, 1.03 + .05 * ease(u / d), 560, 860):
        bg16(c, 'late', t, lights=0, dx=-200, dy=-150, behind=behind); c.save(); c.rectangle(-60, 760, W + 120, 300); c.clip(); glow(c, fx if up < .05 else 770, 830, 330, rgb('6FB4FF'), .50); c.restore()
        shade_(c, 250, 1232, 250, 40); bucket16(c, 250, 1226, 300, t, lambda q: rocket16(q, 0, -16, 136, t, fuse=.42, flat=1, live=1, look=(1.0, -.75), wide=.8 if up > .3 else .3, frost=.7), lit=.86, ice=.8); snow(c, t, .25, .5, .55, (0, 1), .8)
    vignette(c, .5)
def s_glare(c, t, u, d):
    """Both of them."""
    k = ease(ramp(u, .0, .22))
    with Cam(c, 1.0 + .08 * ease(u / d), 540, 860): bg16(c, 'late', t, lights=0, dx=-90, dy=-90); snow(c, t, .25, .5, .6, (0, 1)); x, y, r = 335, 745, 156; soft(c, 1000, 700, 620, 700, rgb('6FB4FF'), .20); bust(c, x, y, r, t, hands=((.62, 2.45), (-.55, 2.72)), bends=(-1, 1), mood='cross' if k > .3 else 'calm', look=(1.1, -.15), halo=False); shade_(c, 780, 1290, 300, 50); bucket16(c, 780, 1284, 420, t, lambda q: rocket16(q, 0, -20, 190, t, fuse=0, flat=1.0, live=1, look=(1.0, -.15), lid=.34 * k, glare=.32, frost=.7), lit=.92, ice=.8)
    vignette(c, .48)
def s_blanket(c, t, u, d):
    """His own one."""
    k = ease(ramp(t, two.at(3) - .1, two.at(6) + .2)); done = k > .96
    with Cam(c, 1.02 + .06 * ease(u / d), 540, 900):
        bg16(c, 'late', t, lights=0, dx=-150, dy=-130); shade_(c, 640, 1256, 330, 50); q = 1 if k > .04 else 0; r = 138; bust(c, 300, 740, r, t, hands=((lerp(1.0, 1.35, k), lerp(2.2, 3.1, k)), None), bends=(-1, 1), mood='happy' if done else 'calm', look=(1, .7), halo=False)
        c.save(); c.rectangle(-50, lerp(700, 1500, k), W + 100, 900) if False else None; bucket16(c, 640, 1250, 430, t, lambda w: rocket16(w, 0, -22, 195, t, fuse=0, flat=lerp(1, .3, k), live=1, look=(lerp(0, -1, ramp(k, 0, .4)), lerp(.6, -.35, ramp(k, .5, 1))), wide=.4 * (1 - k), frost=1 - .7 * k, sh=.6 * (1 - k), blush=ramp(k, .7, 1)), lit=.94, ice=.8 * (1 - k), quilt=q * k); c.restore(); sleeve(c, (300 + r * .82, 740 + r * 1.75), (lerp(560, 790, k), lerp(1000, 1130, k)), r, -1); snow(c, t, .25, .5, .7, (0, 1, 2), .8)
    vignette(c, .46)
def s_nice(c, t, u, d):
    """Good company."""
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 880):
        bg16(c, 'late', t, lights=0, dx=-160, dy=-190); soft(c, 540, 1000, 620, 520, rgb('FFC98A'), .24); shade_(c, 540, 1246, 460, 54); q = sit(c, 338, 1240, 440, t, hug=1.0, mood='happy', tilt=.20, look=(1, 0)); bucket16(c, 664, 1236, 360, t, lambda w: rocket16(w, 0, -18, 164, t, rot=-.07, fuse=0, flat=0, live=1, look=(-.8, .0), lid=.30, blush=1, frost=.4), lit=.95, ice=.2, quilt=1); snow(c, t, .25, .5, .75, (0, 1, 2), .8)
    vignette(c, .46)

# ---------------- three ----------------
def s_sneeze(c, t, u, d):
    """Ah. Ah."""
    q = t - ACHOO; pre = ramp(t, three.at(3), ACHOO); hop = 0 if q < 0 else 96 * abs(math.sin(q * 9)) * math.exp(-q * 4.6); sq = .07 * math.sin(math.pi * pre) * (q < 0)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900, 0, shake(t, ACHOO, 24, 7, 40)):
        bg16(c, 'three', t, lights=0); shade_(c, 338, 1246, 260, 44); aw = q > .06; sit(c, 338, 1240 - (30 * math.exp(-q * 6) * abs(math.sin(q * 12)) if q > 0 else 0), 440, t, hug=1.0 if not aw else 0, mood='calm' if not aw else 'shock', blink=0 if aw else 1, tilt=.24 * (1 - ramp(q, 0, .12)), look=(1, 0)); shade_(c, 680, 1246, 240 - hop, 44); sl = .85 if pre < .35 else .55 + .2 * math.sin(t * 30)
        if not aw: [text(c, 'Z', 270 - 52 * i + 10 * math.sin(t * 2 + i), 760 - 82 * i - 26 * ((t * .6) % 1), 70 + 18 * i, PAPER, stroke=11) for i in range(3)]
        c.save(); c.translate(680, 1240 - hop); c.scale(1 - sq * .6, 1 + sq); c.rotate(.10 * math.sin(q * 17) * math.exp(-q * 5) if q > 0 else 0); bucket16(c, 0, 0, 360, t, lambda w: rocket16(w, 0, -18 - 26 * pre * (q < 0), 164, t, fuse=0, flat=1, live=1, lid=sl if q < 0 else 1.0 if q < .30 else 0, wide=0 if q < .3 else .8, look=(0, -.4) if q < .3 else (-1, 0), talk=(.35 * (math.sin(t * 13) > 0) * (pre > .4)) if q < 0 else (1 if q < .30 else 0), frost=.6), lit=.90, ice=.3, quilt=1); c.restore()
        if q > 0: splash16(c, 680, 960, q, 1.05, 12, 8)
        snow(c, t, .25, .5, .5, (0, 1), .8)
    if q > 0:
        k = out_back(q / .16, 2.2); f = 1 - ramp(q, .55, .85)
        if f > .01: c.push_group(); c.save(); c.translate(600, 560); c.rotate(-.09 + .03 * math.sin(t * 50) * math.exp(-q * 5)); c.scale(max(.02, k), max(.02, k)); text(c, 'ACHOO!', 0, 50, 214, rgb('9CD0FF'), stroke=28); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(f)
    vignette(c, .5)
def s_excuse(c, t, u, d):
    """Who said that?"""
    k = ease(ramp(u, .55, .80)); b = 1 if .34 < u < .44 else 0
    with Cam(c, 1.10 + .05 * ease(u / d), 540, 930): bg16(c, 'three', t, lights=0); shade_(c, 338, 1246, 260, 44); shade_(c, 680, 1246, 240, 44); sit(c, 338, 1240, 440, t, hug=0, mood='shock', look=(lerp(1.3, 0, k), lerp(.1, 0, k)), blink=b); bucket16(c, 680, 1240, 360, t, lambda w: rocket16(w, 0, -18, 164, t, fuse=0, flat=.6, live=0, wet=1), lit=.90, ice=.1, quilt=1); snow(c, t, .25, .5, .5, (0, 1), .8)
    vignette(c, .5)
def s_just(c, t, u, d):
    """Nothing to see here."""
    k = ease(ramp(u, .0, .35)); r = lerp(250, 330, k)
    def seen(c_): bg16(c_, 'three', t, lights=0); snow(c_, t, .25, .5, .6, (0, 1)); bust(c_, 540 + 30 * math.sin(t * 2.2), 812, r, t, mood='calm', look=(.5 * math.sin(t * 3.1), .3), halo=False, tilt=.10 * math.sin(t * 1.7)); wash(c_, (.02, .06, .12), .30); [(oval(c_, 540 + 240 * math.sin(i * 2.1), 560 + ((t * 130 + i * 97) % 560), 9, 15), fillc(c_, 'BFE4FF', .8)) for i in range(6)]
    peep16(c, seen, .36 + .05 * math.sin(t * 9), 352, 800, 440, sway=(3 * noise(t * 2), 3 * noise(t * 2, 3)))
def s_sleep(c, t, u, d):
    """He is out like a light. One of them is."""
    a = sleep_.t1; o1, o2 = ease(ramp(t, a + .02, a + .14)), ease(ramp(t, a + .16, a + .28)); lk = ramp(t, a + .30, a + .40); up = ease(ramp(t, a + .52, a + .62)); shut = ease(ramp(t, a + .84, a + .92))
    def rk(w):
        rocket16(w, 0, -18, 164, t, fuse=0, flat=lerp(.6, 1, o2), live=max(o1, o2) * (1 - shut) if o1 > 0 else 0, lid=0 if o1 <= 0 else max(1 - o2, shut) if o1 >= 1 else 1 - o1, look=(lerp(0, -1, ease(lk)) * (1 - up), -1.0 * up), wide=.35 * up)
    with Cam(c, 1.0 + .16 * ease(u / d), 600, 960): bg16(c, 'three', t, lights=0); shade_(c, 338, 1246, 260, 44); shade_(c, 680, 1246, 240, 44); sit(c, 338, 1240, 440, t, hug=1.0, mood='calm', blink=1, tilt=.24); bucket16(c, 680, 1240, 360, t, rk, lit=.90, ice=.1, quilt=1); [text(c, 'Z', 270 - 52 * i + 10 * math.sin(t * 2 + i), 760 - 82 * i - 26 * ((t * .6) % 1), 70 + 18 * i, PAPER, stroke=11) for i in range(3)] if u > .3 else None; snow(c, t, .25, .5, .5, (0, 1), .8)
    vignette(c, .5)

# ---------------- morning ----------------
def dawn16(c, t, up=1.0, **k): bg16(c, 'dawn', t, lights=.35, sun=(720, lerp(860, 560, up), 88, up), **k)
def s_sun(c, t, u, d):
    """Happy new year."""
    up = ease(ramp(t, sun.at(1) - .4, sun.at(4) + .1)); wake = t > sun.at(3)
    with Cam(c, 1.0 + .06 * ease(u / d), 540, 900): dawn16(c, t, up); wash(c, (.16, .10, .34), .36 * (1 - up)); shade_(c, 338, 1246, 260, 44); shade_(c, 680, 1246, 240, 44); s_ = ease(ramp(t, sun.at(3), sun.at(4))); sit(c, 338, 1240, 440, t, hug=1 - s_, mood='happy' if wake else 'calm', blink=0 if wake else 1, tilt=.24 * (1 - s_), look=(1, -.4)); bucket16(c, 680, 1240, 360, t, lambda w: rocket16(w, 0, -18, 164, t, fuse=0, flat=.2, live=0, droop=.75, frost=1), quilt=1)
    wash(c, (1, 1, .97), .75 * (1 - ease(ramp(u, 0, .35)))); vignette(c, .28)
def held(c, x, y, s, t, h=1.0, **k):
    """The rocket between his mittens. x, y: under it."""
    rocket16(c, x, y, s, t, **k); [(c.save(), c.translate(x + e * s * .60, y - s * .95 * h), c.rotate(e * -.30), c.save(), c.scale(.80, 1), c.new_path(), c.arc(0, 0, s * .26, 0, 2 * math.pi), c.restore(), fill_stroke(c, EMBER, s * .062), c.restore()) for e in (-1, 1)]
def s_made(c, t, u, d):
    """Both of them."""
    j = 90 * abs(math.sin((t - sun.at(5)) * 6.6)); R = random.Random(9)
    with Cam(c, punch(u, .07), 540, 900):
        dawn16(c, t); shade_(c, 540, 1246, 240 - j, 40); hero(c, 540, 1240 - j, 640, feet=((-.10, 0), (.10, 0)) if j < 12 else ((-.15, -.05), (.15, -.03)), hands=((-.17, -.44), (.17, -.44)), mood='happy', pack=True); held(c, 540, 1240 - j - 470, 128, t, fuse=0, flat=0, live=0, droop=.75, wet=1, rot=.05 * math.sin(t * 13))
        for i in range(34): x, v = R.uniform(-40, W + 40), R.uniform(150, 420); c.save(); c.translate(x + 30 * math.sin(t * 3 + i), (R.uniform(-300, 1200) + v * u * 1.6) % 1500 - 60); c.rotate(t * R.uniform(-6, 6)); c.rectangle(-13, -7, 26, 14); fillc(c, SPARKS16[i % 6], .95); c.restore()
    vignette(c, .26)
def three16(c, t, live=0.0, look=(0, 0), wide=0.0, talk=0.0, kt=0.0, kl=(-1, .1), hm='happy', hl=(1, 0), km='grin', flat=.4, lid=0.0, sweat=0.0, s=205, sh=0.0, soak_=1.0, x=540, y=1180, glare=0.0, blush=0.0):
    """Him, it, and Kyle with a very long match."""
    bust(c, 196, 770, 142, t, hands=None, mood=hm, look=hl, halo=False); kyle16(c, 902, 760, 140, t, hands=((-1.28, 1.95), (1.2, 3.4)), bends=(-1, -1), open_=(0, 1), mood=km, look=kl, talk=kt, glint='FFB347' if km == 'grin' else None)
    mx, my = 902 - 1.42 * 140, 760 + 1.90 * 140; line(c, [(mx + 22, my + 40), (mx - 26, my - 190)], 19, INK); line(c, [(mx + 22, my + 40), (mx - 26, my - 190)], 10, rgb('F0C98F')); c.new_path(); c.arc(mx - 26, my - 190, 13, 0, 2 * math.pi); fill_stroke(c, rgb('E8384F'), 6)
    rocket16(c, x, y, s, t, fuse=0, droop=.75, live=live, look=look, wide=wide, talk=talk, flat=flat, lid=lid, sweat=sweat, sh=sh, wet=.6 * soak_, glare=glare, blush=blush); sleeve(c, (196 + 116, 770 + 248), (x - s * .54, y - s * .80), 142, -1); c.save(); c.translate(x + s * .56, y - s * .55); c.scale(.8, 1); c.new_path(); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); fill_stroke(c, EMBER, 13)
def s_ask(c, t, u, d):
    """Seven hours in a bucket, and the first thing he hears is this."""
    a = ask.t1; tk = talk_amt(ask, t); o = ease(ramp(t, a + .22, a + .40)); kq = ease(ramp(t, a + .56, a + .66)); pop_ = out_back(ramp(u, 0, .24), 1.2)
    with Cam(c, 1.0 + .10 * ease(ramp(t, a, a + .8)), 540, 850): dawn16(c, t); c.save(); c.translate(0, 0); three16(c, t, live=o, look=(lerp(0, 1.0, kq), 0), lid=0 if o <= 0 or o >= 1 else 1 - o, wide=.35 * kq, kt=tk, kl=(-1, .15), hm='happy' if t < a else 'calm', hl=(1, .1), flat=lerp(.4, 1, o)); c.restore()
    vignette(c, .28)
def s_end(c, t, u, d):
    """There. Now you know."""
    a, b = end.at(0), end.at(2); tk = talk_amt(end, t); q = t - end.t1; up = ease(ramp(t, end.at(5) - .16, end.at(5) + .05)) * (1 - ease(ramp(q, .02, .20))); l_, r_ = ease(ramp(q, .24, .34)) * (1 - ease(ramp(q, .50, .60))), ease(ramp(q, .50, .60)) * (1 - ease(ramp(q, .74, .84))); shut = ease(ramp(q, .98, 1.08)); z = lerp(1.50, 1.70, ease(u / d)); gulp = math.sin(math.pi * ramp(q, .06, .22)) if q > 0 else 0
    look = (0, 0) if t < b - .1 else (r_ - l_, -1.05 * up)
    with Cam(c, z, 540, 852, 0, 20): dawn16(c, t); three16(c, t, live=1 - shut, look=look, wide=.25 + .45 * up, talk=max(tk, .3 * gulp), flat=lerp(1, .15, ease(ramp(q, .30, .7))), lid=shut if shut < 1 else 0, sweat=ramp(t, b, b + .3) * (1 - shut), sh=.8 * (t > b) * (1 - ramp(q, .2, .6)), km='oh', kl=(-1, .3), hm='shock', hl=(1, .3), blush=ease(ramp(q, .3, .6)) * (1 - shut))
    vignette(c, .30)

SHOTS = [(0, s_dud), (hook.at(8) - .10, s_dont), (call.t0 - .08, s_stare), (call.at(6) - .08, s_kyle), (call.at(11) - .08, s_take), (rules.t0 - .08, s_pick), (rules.at(4) - .08, s_shake), (rules.at(7) - .08, s_face), (back.t0 - .08, s_back), (title.t0 - .06, s_title),
         (label.t0 - .08, s_label), (label.at(6) - .08, s_far), (label.at(9) - .14, s_up), (wait.t0 - .08, s_wait), (wait.at(4) - .08, s_nobody), (spark.t0 - .06, s_spark), (spark.at(8) - .12, s_no), (buck.t0 - .10, s_ring), (buck.at(1) - .08, s_get), (buck.at(9) - .10, s_lower), (buck.at(14) - .10, s_plop),
         (soak.t0 - .02, s_soak), (soak.at(6) - .12, s_jan), (torch.t0 - .10, s_torch), (torch.at(8) - .10, s_glare), (two.t0 - .10, s_blanket), (two.at(9) - .14, s_nice), (three.t0 - .10, s_sneeze), (three.at(5) - .12, s_excuse), (sleep_.t0 - .08, s_just), (sleep_.at(4) - .10, s_sleep),
         (DAWN, s_sun), (sun.at(5) - .08, s_made), (ask.t0 - .10, s_ask), (end.t0 - .10, s_end)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]

def draw(c, t):
    c.set_source_rgb(*rgb('0B0A24')); c.paint(); SUNNY[0] = ease(ramp(t, sun.at(1) - .4, sun.at(4))) if t >= DAWN else 0.0
    i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore()
    if f is not s_title: night_clock(c, minute(t), M0, M1, 1.0, math.exp(-((t - DAWN - .3) * 2.2) ** 2) * 1.6 if t > DAWN - .3 else 0)
    draw_caption(c, CH, t, CAP_Y, hide=('title',))

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep16_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
