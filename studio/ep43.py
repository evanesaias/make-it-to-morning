"""Episode 43. A door falls shut behind him: he is locked out on a roof, in January, in bunny slippers. He only came up because somebody was walking around there with a light. Eight million people live in this city, and nobody looks up. Behind one little door there are forty-one pigeons, and they move over. At seven they all turn to the door, and nobody comes: the man who feeds them has fallen on the stairs, right behind it. So he lets them out, and the whole street looks up. They came for him, and they found Sal. Sal gives him the key.
For people who watch twice: the ribbon hangs on the little door from the second picture on, and it ends on the key. The pigeons' house has a note on the wall: breakfast 7 AM. The only one who looks up at midnight is the dog, and it is the first one on the stairs. One pigeon falls in love with the left slipper and stays with it to the last picture. There are always exactly forty-one.
python3 ep43.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_roof import *
from assets_white import panel41
from follow import night_tag, follow_button

NIGHT = 43
PLAN = [('hook', .10, .25), ('yell', .12, .40), ('title', .22, .30), ('why', .14, .30), ('wind', .12, .25), ('pig', .40, .40), ('warm', .12, .35), ('water', .14, .40), ('seven', .25, .55), ('late', .15, .25), ('sal1', .55, .25), ('both', .12, .40), ('open', .20, .80), ('found', .20, .35), ('key', .15, .30), ('sal2', .25, 2.05)]
L, TOTAL = timeline('ep43', PLAN); TOTAL = round(TOTAL * 30) / 30; SAY['soft'] = SAY['narrator']; SAY['sal'] = rgb('9CC8FF'); CH = caption_chunks(L); CH = [ch for ch in CH if ch['key'] != 'title']
hook, yell, title, why, wind, pig, warm, water, seven, late, sal1, both, open_, found, key, sal2 = [L[k] for k, _, _ in PLAN]
M0, M1 = 1421, 1878      # 11:41 PM, 7:18 AM: the middle of January
CLOCK = clock([(0, 1421), (yell.t0, 1422), (title.t0, 1423), (why.t0 - .101, 1424), (why.t0 - .10, 1419), (why.at(12), 1420), (why.at(13) - .101, 1420), (why.at(13) - .10, 1425), (wind.t0, 1427), (wind.t1, 1431), (pig.t0, 1433), (pig.at(13), 1436), (warm.t0, 1440), (warm.at(7), 1446), (warm.t1, 1475), (water.t0, 1482), (water.at(12), 1490), (water.at(13) - .10, 1500), (water.t1 + .30, 1858), (seven.t0 - .16, 1859.5), (seven.t0 - .10, 1860), (seven.t1, 1861), (late.t0 - .101, 1862), (late.t0 - .10, 1865), (late.at(1) - .101, 1866), (late.at(1) - .10, 1870), (late.t1, 1871), (sal1.t1, 1873), (both.t1, 1875), (open_.at(5), 1877), (open_.at(5) + .5, 1878), (open_.at(8), 1880), (open_.t1, 1883), (found.t0 - .101, 1884), (found.t0 - .10, 1893), (found.t1, 1896), (sal2.t0 - .13, 1897), (sal2.t0 - .12, 1859.6), (sal2.t0 + .1, 1860), (TOTAL, 1861)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def hm43(t): m = int(CLOCK(t)) % 720; return f'{m // 60 or 12}:{m % 60:02d}'
def say_(l, t): return next((.35 + .65 * abs(math.sin((t - w[1]) * 15 + .5)) for w in l.words if w[1] - .02 < t < w[2] + .02), 0.0)
def windlines43(c, t, y0, y1, n=12, sp=2600, a=.55, seed=2, w=7):
    R = random.Random(seed)
    for i in range(n): L_ = R.uniform(160, 420); x = (R.uniform(0, 1700) + t * sp * R.uniform(.8, 1.2)) % 1800 - 500; y = R.uniform(y0, y1); line(c, [(x + L_ * j / 6, y + 9 * math.sin(j * 1.1 + t * 6 + i)) for j in range(7)], w, (.93, .96, 1), a)
def clumps43(c, u, x0, x1, y, n=16, g=2300, seed=3, col='9FB0E4', s=(8, 26)):
    """Snow that falls off an edge."""
    R = random.Random(seed)
    for i in range(n):
        d = R.uniform(0, .16); v = u - d
        if v > 0: yy = y + .5 * g * v * v; (c.new_path(), c.arc(R.uniform(x0, x1) + R.uniform(-60, 60) * v, min(yy, 1225 + R.uniform(-6, 12)), R.uniform(*s), 0, 7), fill_stroke(c, col, 5, INK))
def feathers43(c, u, x, y, n=14, seed=4, sp=520, g=420, lit=1.0, s=26):
    R = random.Random(seed)
    for i in range(n):
        a, v = R.uniform(-math.pi, 0), R.uniform(.4, 1) * sp; k = u * 1.0; xx = x + math.cos(a) * v * k * math.exp(-k * .9); yy = y + math.sin(a) * v * k * math.exp(-k * 1.2) + g * k * k * .35; rot = R.uniform(0, 6) + u * R.uniform(-5, 5); c.save(); c.translate(xx, yy); c.rotate(rot); path(c, ('M', -s, 0), ('C', -s * .4, -s * .5, s * .6, -s * .4, s, 0), ('C', s * .5, s * .35, -s * .4, s * .4, -s, 0), 'Z'); fill_stroke(c, mt(R.choice(('9CA8C4', 'F4F2F6', '6A7398', 'C79A84')), lit), s * .12, INK); line(c, [(-s * .8, 0), (s * .8, 0)], s * .08, INK, .6); c.restore()
def prints43(c, P_, s=54, a=.9, squash=.42, col='5E70B2'):
    """Bare footprints on the snow, seen from the side: flat."""
    for i, (x, y, rot) in enumerate(P_): z = clamp((y - 1000) / 900, .25, 1.2); c.save(); c.translate(x, y); c.scale(1, squash); barefoot41(c, 0, 0, s * (.6 + z), rot, a, col, 1 if i % 2 else -1); c.restore()
WAY43 = [(330, 1830, .55), (405, 1770, .60), (420, 1690, .62), (500, 1640, .66), (520, 1575, .70), (598, 1530, .74), (625, 1478, .78), (700, 1440, .82), (735, 1398, .86), (805, 1368, .9), (845, 1332, .95), (900, 1306, 1.0), (928, 1280, 1.05)]
# ---------------- the door ----------------
def s_slam(c, t, u, d):
    """The door falls shut, and he hears it."""
    q = .10; op = .34 * (1 - ease(u / q)) if u < q else .035 * math.exp(-(u - q) * 16) * abs(math.cos((u - q) * 44)); turn = u > q + .20
    with view(c, lerp(1.46, 1.58, ease(u / d)), 385, 930, 540, 900 + shake(u, q, 20, 9, 58), .012 * shake(u, q, 1, 8, 50)):
        P, a, b = roof43(c, t, 'night', open_=op, ribbon=1); prints43(c, WAY43); clumps43(c, u - q, 40, 470, 575, 22); him43(c, 545, 1238, 345, t, facing=1 if not turn else -1, mood='calm' if not turn else 'shock', look=(.7, 0) if not turn else (-1, -.1), hands=((-.16, .18), (.15, .19)) if not turn else ((-.24, .02 + .01 * math.sin(t * 40)), (.22, .02 - .01 * math.sin(t * 40))), lean=0 if not turn else .10, ear=0 if not turn else out_back(ramp(u, q + .2, q + .34), 2), snow=0)
        soundword(c, 'SLAM', 262, 690, 118, PAPER, u - q, .80, 6, -12, -.08); snowfall43(c, t, 50, -40, .7)
def s_roof(c, t, u, d):
    """Eleven floors up, and not one light on this side."""
    with cam(c, lerp(1.16, 1.0, ease(u / d)), 540, 960):
        roof43(c, t, 'night', ribbon=1); prints43(c, WAY43); him43(c, 540, 1240, 330, t, facing=1 if math.sin(u * 5.5) > 0 else -1, mood='scared', look=(1, -.4) if math.sin(u * 5.5) > 0 else (-1, -.4), hands=((-.13, -.13), (.13, -.13)), ear=.3); snowfall43(c, t, 90, -50, .7)
def s_cold(c, t, u, d):
    """It could be warmer."""
    k = ease(u / .35); bricks43(c, -200, -200, W + 400, H + 400, '4A3A5E', TOD43['night'], 3, 150, 74)
    with cam(c, lerp(1.0, 1.10, u / d), 540, 800):
        glow(c, 540, 780, 620, rgb('6A9AF0'), .45); thermo43(c, 540, 780, 330, round(lerp(34, 11, k)), t, 1.0, 1); path(c, ('M', 180, 470), ('C', 300, 330, 760, 320, 900, 470), ('C', 780, 420, 640, 470, 540, 440), ('C', 420, 470, 300, 420, 180, 470), 'Z'); fill_stroke(c, 'E8F0FF', 10); [(poly(c, [(x - 20, 1085), (x + 20, 1085), (x, 1085 + l)]), fill_stroke(c, 'D4EAFF', 8)) for x, l in ((400, 100), (470, 150), (545, 110), (620, 170), (690, 90))]
        [soundword(c, 'BRRR', x, y, 92, rgb('BFE0FF'), u - .12 * i, .8, 20, -30, r) for i, (x, y, r) in enumerate(((250, 1170, -.2), (850, 600, .15)))]
    snowfall43(c, t, 60, -300, 1, 400, (5, 13))
def s_slip(c, t, u, d):
    """And these."""
    q = on(hook, 13) - .02; k = ease(ramp(u, q, q + .25)); c.set_source_rgb(*rgb('5E70B2')); c.paint(); c.rectangle(-100, 0, W + 200, 1010); lgrad(c, 0, 0, 0, 1010, ((0, '161A40'), (1, '3A4488'))); c.fill()
    with cam(c, lerp(1.0, 1.12, ease(u / d)), 540, 940, dy=shake(u, q, 6, 10, 60)):
        bricks43(c, -300, 560, W + 600, 380, '40325A', TOD43['night'], 3, 130, 62); c.rectangle(-300, 930, W + 600, 1400); lgrad(c, 0, 930, 0, 1700, ((0, '9FB0E4'), (1, '5E70B2'))); c.fill(); line(c, [(-300, 930), (W + 300, 930)], 9, INK, .7)
        for i, x in enumerate((312, 768)): bunnytop43(c, x, 1150, 400, 1, t + i, mood='sad', look=((.6 if i == 0 else -.6), -.2) if u < q else (0, -1), ears=lerp(.95, .12, k), snow=1, wig=1, blink=blinks(u + .4 * i, (.3, .9)))
        [(oval(c, x, 1160, 260, 40), fill_stroke(c, 'B8C6F0', 8)) for x in (312, 768)]
    snowfall43(c, t, 50, -60, 1, 220, (6, 15))
# ---------------- nobody looks up ----------------
def s_wall(c, t, u, d):
    """Everybody is home."""
    with cam(c, lerp(1.55, 1.0, ease(u / d)), 640, 880): wall43(c, t)
def s_down(c, t, u, d):
    """Eleven floors are a long way for a word."""
    q = on(yell, 8) + .16
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 760, dy=shake(u, q, 8, 9, 50)):
        F = look_down43(c, t); [fallword43(c, F, w, u - q - .34 * i, x, 420, 1.15, 9.8, .80, 300) if u > q + .34 * i else None for i, (w, x) in enumerate((('HELLO!', 170), ('HELP!', -190)))]; himback43(c, 540, 1500, 170, t, .05 * math.sin(t * 9), False)
def s_street(c, t, u, d):
    """One of them does."""
    q = on(yell, 11) - .12; up = out_back(ramp(u, q, q + .24), 1.6)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 480, 1000):
        street43(c, t); r = passers43(c, t, u); h = r[0]['shoulder']; x = 400 + 60 * u; line(c, [(h[0] + 45, h[1] + 120), (h[0] + 110, 1160), (x + 60, 1210)], 7, INK); dachs43(c, x, 1306, 330, t, .96, 1, up, .2 + .8 * up, 1 - up, wow=up)
        v = clamp(u / .62); yy = lerp(330, 1100, v * v); (text(c, 'hello', x + 170, yy, 58, PAPER, stroke=11, stroke_col=INK) if u < .62 else soundword(c, '?', x + 60, 985, 120, SUN_L, u - q - .05, .9, 0, -14))
def s_title(c, t, u, d):
    """He tries it with both arms."""
    w = math.sin(t * 15)
    with cam(c, lerp(1.0, 1.05, u / d), 540, 1000): roof43(c, t, 'night', ribbon=1); hop = abs(math.sin(t * 7.5)); him43(c, 540, 1236 - 34 * hop, 330, t, mood='scared', hands=((-.24, -.22 + .05 * w), (.24, -.22 - .05 * w)), look=(0, 0), ear=hop); snowfall43(c, t, 60, -40, .7)
    wash(c, (.02, .03, .10), .22); title_words(c, u, 640)
# ---------------- why he is up here ----------------
def ago_(c, u): pill(c, '3 MINUTES AGO', 540, 470, 50, out_back(ramp(u, .05, .25), 1.6), INK, SUN_L)
def s_peek(c, t, u, d):
    """The door opens a little. There is a light outside."""
    o = lerp(.18, .62, ease(u / .7)); x = lerp(1050, 760, u / d)
    with view(c, lerp(1.50, 1.62, ease(u / d)), 400, 985, 540, 930):
        def him(q): him43(q, 272, 1226, 330, t, mood='calm' if u < 1.0 else 'smug', look=(1, -.1), hands=((-.10, .20), (.20, .06)), lean=.12, blink=blinks(u, (.8,)))
        roof43(c, t, 'night', open_=o, who=him); prints43(c, WAY43[:4]); glow(c, x, 1000, 520, rgb('FFE9B0'), .55 + .08 * noise(t)); snowfall43(c, t, 40, -30, .7)
    ago_(c, u)
def s_light(c, t, u, d):
    """He walks across the roof as if it were a street, and ties something to the little door."""
    q = d - .62; x = lerp(500, 850, min(1, u / q)); st = u >= q; X = lerp(600, 760, ease(u / d))
    with view(c, lerp(1.26, 1.40, ease(u / d)), X, 1010, 540, 930):
        roof43(c, t, 'night', open_=.5, ribbon=ramp(u, d - .30, d - .12)); prints43(c, WAY43[:max(1, int(13 * clamp(u / q)))]); him43(c, 330, 1236, 340, t, mood='calm', look=(1, -.1), hands=((-.14, .19), (.16, .10)), lean=.05); carrier(c, x, 1212, 400, t if not st else 0, 0 if st else 1.0, 1, bend=.35 * ramp(u, q, q + .2), reach=(938, 1150) if st else None); snowfall43(c, t, 50, -30, .7)
def s_foot(c, t, u, d):
    """Nobody is there. But his feet were."""
    k = ease(u / d); z = lerp(2.0, 2.22, k)
    with view(c, z, 974, 1120, 520, 800): P, a, b = roof43(c, t, 'night', ribbon=1); glow(c, b[0] + 6, b[1] - 60, 90, SUN_L, .30 * ramp(u, .9, 1.2) * (1 + .3 * math.sin(t * 7)))
    with cam(c, lerp(1.0, 1.05, k), 520, 1000):
        for i in range(9): v = i / 8; q = .10 + .09 * i; a_ = ramp(u, q - .08, q); y = lerp(1900, 1085, v ** .72); sz = lerp(330, 66, v ** .8); sd = 1 if i % 2 else -1; c.save(); c.translate(lerp(330, 545, v) + sd * sz * .24, y); c.scale(1, .52); (barefoot41(c, 0, 0, sz * out_back(a_, 1.4), .10, .95, '46549E', sd) if a_ > .02 else None); c.restore()
        himback43(c, 868, lerp(1120, 1090, k), 132, t, -.10 + .03 * math.sin(t * 2), False)
    snowfall43(c, t, 50, -30, .7)
# ---------------- out of the wind ----------------
def s_wind(c, t, u, d):
    """Eleven degrees, and the wind makes it less."""
    city43(c, t, 'night', 1090); c.rectangle(-300, 1110, W + 600, 1100); lgrad(c, 0, 1110, 0, 1700, ((0, '9FB0E4'), (1, '5E70B2'))); c.fill(); line(c, [(-300, 1110), (W + 300, 1110)], 8, INK, .6); wash(c, (.02, .04, .16), .25); windlines43(c, t, 380, 1250, 14, 3000, .5)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900): bust(c, 520 + 8 * math.sin(t * 3), 860, 205, t, pack=False, hands=((.75, 1.95), (-.75, 2.15)), bends=(-1, 1), shiver=1, blue=.55, mood='cold', look=(-.5, 0), tilt=.06, blink=blinks(u, (.5,))); breath(c, 640, 960, 90, t, .9, .7)
    snowfall43(c, t, 90, 1500, 1, 330, (5, 14), 7); windlines43(c, t, 480, 1700, 8, 3600, .8, 5, 9); pill(c, 'RULE 1', 540, 470, 66, out_back(ramp(u, on(wind, 0), on(wind, 0) + .22), 1.7), INK, SUN)
def s_out(c, t, u, d):
    """Against it."""
    v = u / d; p = t * 9; st = .09 * math.sin(p)
    with view(c, lerp(1.34, 1.46, v), lerp(620, 730, v), 1050, 540, 940):
        roof43(c, t, 'night', ribbon=1); prints43(c, WAY43); him43(c, lerp(500, 650, v), 1244, 335, t, lean=.36, feet=((-.10 + st, 0), (.08 - st, -.02 * abs(math.sin(p)))), hands=((.16, .02), (.10, -.16)), mood='cold', look=(.6, .2), wind=1.0)
    windlines43(c, -t, 420, 1500, 16, 2900, .75, 3, 9); snowfall43(c, t, 90, -1700, 1, 300, (5, 13), 9)
def hind43(c, x, y, s, t, k=1.0):
    """What one sees of him when his front is already inside. x, y: the floor of the little door; k: how much is still outside."""
    w = math.sin(t * 17); q = 1 - k; c.save(); c.translate(0, 0); hx, hy = x + 6 * w, y - s * .40 + s * .06 * q
    for m in (-1, 1): kn = (hx + m * s * .20, hy + s * .24); ft = (hx + m * s * (.30 + .10 * math.sin(t * 13 + m)), y + s * (.16 - .14 * abs(math.sin(t * 13 + m * 1.6)))); line(c, [(hx + m * s * .10, hy), kn, ft], s * .19, INK); line(c, [(hx + m * s * .10, hy), kn, ft], s * .11, rgb('3A3F70')); bunny43(c, ft[0] + m * s * .05, ft[1] + s * .06, s * .36, 1, m, t, 0, 0, 'o' if math.sin(t * 5) > -.6 else 'h', .6)
    oval(c, hx, hy, s * .30 * (1 + .04 * w), s * .27 * (1 - .04 * w)); fill_stroke(c, '3A3F70', s * .036); line(c, [(hx, hy - s * .05), (hx, hy + s * .20)], s * .03, INK); path(c, ('M', hx - s * .29, hy - s * .02), ('C', hx - s * .32, hy - s * .30, hx + s * .32, hy - s * .30, hx + s * .29, hy - s * .02), ('C', hx + s * .14, hy - s * .10, hx - s * .14, hy - s * .10, hx - s * .29, hy - s * .02), 'Z'); fill_stroke(c, TEAL, s * .036); c.restore()
def s_crawl(c, t, u, d):
    """It was not made for him."""
    q = d - .24; k = 1 - ease(ramp(u, q, q + .12))
    with view(c, lerp(1.95, 2.15, ease(u / d)), 900, 1090, 540 + 5 * math.sin(t * 17), 860):
        P, a, b = roof43(c, t, 'night', ribbon=1, coopopen=.95); x, y, w, h = b
        if u < q + .10: hind43(c, x + w * .5, y, 150, t, k)
        feathers43(c, u - q, x + w * .5, y - h * .5, 16, 5, 300, 200, .8, 11); snowfall43(c, t, 30, -30, .7)
    soundword(c, 'POP', 560, 700, 130, SUN_L, u - q, .6, 20, -40, -.1)
# ---------------- forty-one ----------------
def s_eyes(c, t, u, d):
    """Somebody is home."""
    c.set_source_rgb(.045, .03, .075); c.paint()
    with cam(c, lerp(1.0, 1.04, u / d), 540, 860):
        for x, y, k, i in SEATS43: q = .04 + .40 * random.Random(i * 5).random(); (eyes43(c, x, y, 150, 1, (0, 0), 1 if u < q + .07 or q + .30 < u < q + .36 else 0) if u > q else None)
def note43(c, x, y, s, rot=-.05): c.save(); c.translate(x, y); c.rotate(rot); rr(c, -s * .5, -s * .28, s, s * .56, 6); fill_stroke(c, 'F6E7B8', 6); text(c, 'BREAKFAST', 0, -s * .02, s * .155, INK); text(c, '7 AM', 0, s * .19, s * .20, rgb('C9313F')); c.new_path(); c.arc(0, -s * .22, s * .035, 0, 7); fill_stroke(c, 'E0463C', 4); c.restore()
def s_shelf(c, t, u, d):
    """The light goes on."""
    f = 1.0 if u > .10 or int(u * 40) % 2 else .3
    with cam(c, lerp(1.0, 1.04, u / d), 540, 860): coop43in(c, t, .55 + .45 * f, bulb=f, f=lambda i, x, y: dict(wow=.7 * math.exp(-u * 4), blink=0)); bulb43(c, 540, -20, 62, t, f, .10); note43(c, 150, 1385, 190)
def s_look(c, t, u, d):
    """All of them think the same thing."""
    q = on(pig, 6) - .04; k = ease(ramp(u, q, q + .16))
    with cam(c, lerp(1.12, 1.50, ease(u / d)), 540, 800): coop43in(c, t, f=lambda i, x, y: dict(tilt=.42 * k * (1 if (i * 3) % 7 < 4 else -1), blink=1 if q + .42 < u < q + .52 else 0, wow=.35 * k)); bulb43(c, 540, -20, 62, t, 1, .05); note43(c, 150, 1385, 190)
def s_shoes(c, t, u, d):
    """And then the other thing."""
    k = lambda i: ease(ramp(u, .02 + .004 * i, .12 + .004 * i))
    with cam(c, 1.46, 540, 820): coop43in(c, t, f=lambda i, x, y: dict(look=(clamp((540 - x) / 500, -1, 1) * .7 * k(i), 1.5 * k(i)), wow=.3, blink=0)); bulb43(c, 540, -20, 62, t, 1, .05); note43(c, 150, 1385, 190)
def s_love(c, t, u, d):
    """One of them stays there."""
    wood43(c, -200, -200, W + 400, 1300, '6E4A40', 1, 12); strawfloor43(c, 1, 960, False); glow(c, 540, 700, 700, rgb('FFC861'), .30)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 420, 980):
        for i, x in enumerate((420, 830)): bunnytop43(c, x, 1160, 380, 1, t + i, mood='calm' if i or u < .35 else 'happy', look=(-.8, .6) if i == 0 else (-1, 0), ears=.7 + .3 * ramp(u, .2, .4) * (i == 0), wig=1)
        side43(c, 100, 1206, 320, t, 'white', 1, 1, math.sin(t * 6) * .4, 0, 0, (.3, 0), .3, .9 * abs(math.sin(u * 6.5))); [heart43(c, 250 + 46 * i + 16 * math.sin(t * 4 + i), 900 - 150 * v - 30 * i, 72 * out_back(clamp(v * 5)) * (1 if i else 1.25), 1 - ramp(v, .75, 1.0), 'F0567E', .15 * (i - 1)) for i in range(3) for v in [(u - .12 - .17 * i) / .95] if 0 < v < 1]
def s_move(c, t, u, d):
    """Closer together. There is room for one more."""
    wood43(c, -200, -200, W + 400, H + 400, '6E4A40', .96, 14); glow(c, 540, 560, 900, rgb('FFC861'), .30); q = on(pig, 15) - .06; k = clamp((u - q) / .62); step = k * 4; g = 196 * (math.floor(step) + ease((step % 1) * 1.6)) / 4 if k < 1 else 196
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 950):
        c.rectangle(-300, 1200, W + 600, 60); fill_stroke(c, '9A6A50', 10, INK); c.rectangle(-300, 1262, W + 600, 50); fillc(c, (0, 0, .04), .25); h = 26 * abs(math.sin(math.pi * step)) if 0 < k < 1 else 0
        for j, (y, s, n) in enumerate(((820, 210, 8),)): c.rectangle(-300, y, W + 600, 34); fill_stroke(c, '9A6A50', 8, INK); [pig43(c, 540 + (i - 3.5) * 150, y, s, t, KINDS43[(i * 5 + 3) % 11], .82, turn=0, look=(clamp((3.5 - i) / 3, -1, 1), 1.2), seed=i) for i in range(n)]
        for i in range(8):
            sg = -1 if i < 4 else 1; m = abs(i - 3.5) - .5; x = 540 + sg * (68 + 136 * m + g * (1 - .10 * m)); pig43(c, x, 1202 - (h if i % 2 else h * .6), 300, t, KINDS43[(i * 4 + 1) % 11], 1, look=(sg * .8 if 0 < k < 1 else -sg * .8, .5), seed=i, tilt=sg * .10 * (0 < k < 1), puff=-.3 * k, blink=blinks(t + i, (.4, 1.9)))
        if k >= 1: v = u - q - .62; [line(c, [(540 + 130 * math.cos(a), 1040 + 110 * math.sin(a)), (540 + (150 + 40 * ease(v / .15)) * math.cos(a), 1040 + (128 + 34 * ease(v / .15)) * math.sin(a))], 12, SUN_L, 1 - ramp(v, .25, .5)) for a in [math.pi * (1.1 + .16 * i) for i in range(6)]]
def s_heat(c, t, u, d):
    """The same picture with a heat camera."""
    c.set_source_rgb(*rgb('1C0C3A')); c.paint(); q = on(warm, 3) - .1; R = random.Random(3)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        [hotpig43(c, 540 + (i - 3) * 168, 800, 220, t, i, 0, .85) for i in range(7)]; c.rectangle(-200, 800, W + 400, 22); fillc(c, '4A2E9A'); heat43(c, lambda: bust(c, 540, 860, 168, t, pack=False, halo=False, hands=((.62, 2.5), (-.62, 2.7)), bends=(-1, 1)), 540, 1120, 420, COLD43); [(oval(c, 540 + m * 60 + 14 * math.sin(u * 3), 874, 17, 26), fillc(c, '1C0C3A')) for m in (-1, 1)]; c.new_path(); c.arc(540, 950, 26, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(*rgb('1C0C3A')); c.set_line_width(13); c.stroke()
        [hotpig43(c, x, y, s, t, i) for i, (x, y, s) in enumerate(((120, 1190, 330), (290, 1330, 330), (960, 1190, 330), (800, 1330, 330)))]
    c.set_source_rgba(.6, .4, 1, .10); [c.rectangle(0, y, W, 3) for y in range(0, H, 14)]; c.fill(); [line(c, P_, 12, PAPER, .9) for P_ in ([(70, 500), (70, 420), (150, 420)], [(1010, 500), (1010, 420), (930, 420)], [(70, 1560), (70, 1640), (150, 1640)], [(1010, 1560), (1010, 1640), (930, 1640)])]
    k1, k2 = out_back(ramp(u, q, q + .22), 1.7), out_back(ramp(u, on(warm, 5) - .06, on(warm, 5) + .16), 1.7); pill(c, '106\u00b0F', 172, 1064, 62, k1, rgb('B8307A'), rgb('FFE25A')); pill(c, '98\u00b0F', 540, 1120, 72, k2, rgb('2C2A80'), rgb('8FE0F0'))
def nest_(c, t, lit=1.0): wood43(c, -200, -200, W + 400, H + 400, '6E4A40', lit, 14); glow(c, 540, 420, 1000, rgb('FFC861'), .34 * lit); [(c.rectangle(-300, y, W + 600, 30), fill_stroke(c, mt('9A6A50', lit), 8, INK)) for y in (560,)]
def s_pile(c, t, u, d):
    """One blanket, forty-one parts."""
    q = on(warm, 8) - .1; b = 1 - ease(ramp(u, .5, 1.5))
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 860): nest_(c, t); bust(c, 540, 800, 196, t, pack=False, hands=((.5, 2.4), (-.5, 2.6)), bends=(-1, 1), shiver=b, blue=.6 * b, mood='cold' if u < .75 else 'happy', look=(0, .3)); pile43(c, 540, 800, 196, t, u + .12); [heart43(c, 830, 640 - 130 * v, 74 * out_back(clamp(v * 5)), 1 - ramp(v, .7, 1), rot=.15) for v in [(u - 1.35) / 1.0] if 0 < v < 1]
# ---------------- somebody was here ----------------
def s_bowl(c, t, u, d):
    """It makes rings."""
    wood43(c, -200, -200, W + 400, 1250, '6E4A40', 1, 12); strawfloor43(c, 1, 1000, False); glow(c, 540, 500, 900, rgb('FFC861'), .32); b = abs(math.sin(u * 4.6 + .3))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 560, 1000): bowl43(c, 640, 1230, 560, t, 1, (u - .16, u - .84, u - .5), name='COO'); side43(c, 250, 1190, 470, t, 'blue', 1, 1, .5, 0, 0, (.3, .3), .2, 1.15 * b); [(c.new_path(), c.arc(520 + 30 * i, 1010 - 60 * v + 260 * v * v, 10, 0, 7), fill_stroke(c, '8FD0F0', 4)) for i in range(3) for v in [(u - .2 - .06 * i) / .5] if 0 < v < 1]
def s_ice(c, t, u, d):
    """Outside, a bucket is a rock."""
    c.set_source_rgb(*rgb('2A2450')); c.paint(); k = out_back(ramp(u, 0, .16), 1.3)
    def out(q): city43(q, t, 'late', 700); q.rectangle(-300, 690, W + 600, 700); lgrad(q, 0, 690, 0, 1000, ((0, '9FB0E4'), (1, '5E70B2'))); q.fill(); bucket43(q, 540, 860, 330, t, .95); snowfall43(q, t, 40, -200, 1, 260, (5, 12))
    def ins(q): wood43(q, -100, 800, W + 200, 800, '6E4A40', 1, 12); strawfloor43(q, 1, 1150, False); glow(q, 540, 900, 600, rgb('FFC861'), .4); bowl43(q, 540, 1212, 430, t, 1, (u - .05, u - .5, u + .4), name='COO')
    panel41(c, 90, 400, 900, 400, out, '', -.012, k); panel41(c, 90, 850, 900, 385, ins, '', .010, out_back(ramp(u, .08, .24), 1.3)); cross_(c, 860, 520, 52, u - .22); tick_(c, 860, 970, 58, u - .40)
def s_chair(c, t, u, d):
    """A cushion that knows somebody."""
    wood43(c, -200, -200, W + 400, 1280, '6E4A40', .95, 12); strawfloor43(c, .95, 1030, False); glow(c, 520, 560, 900, rgb('FFC861'), .36); [shoe43(c, x, y, 70, r, .30) for x, y, r in ((180, 1120, .9), (300, 1150, 1.0), (420, 1110, 1.1), (840, 1180, -.3), (900, 1230, -.2))]; [(oval(c, x, y, 13, 8), fillc(c, (.05, .03, .08), .35)) for x, y in ((250, 1180), (370, 1190), (490, 1170))]
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 520, 960): chair43(c, 520, 1190, 640); thermos43(c, 800, 1190, 300, t); radio43(c, 210, 1190, 300, hm43(t), t=t); side43(c, 200, 1032, 190, t, 'red', 1, 1, .3 * math.sin(t * 5), look=(.4, 0)); note43(c, 830, 560, 270, .04); glow(c, 520, 860, 260, SUN_L, .22 * ramp(u, .4, .9));
def s_lapse(c, t, u, d):
    """The whole night, in the only warm bed on this roof."""
    v = u / d; k = ease((v - .45) / .5); lit = lerp(.62, .92, k); wood43(c, -200, -200, W + 400, H + 400, '6E4A40', lit, 14); coopwin43(c, t * 3, 170, 400, 740, 380, 'late', 'pre', k, lit, lambda q: snowfall43(q, t * 2, 50, -80, 1, 300) if v < .5 else None); glow(c, 540, 600, 700, rgb('FFB070'), .30 * k)
    with cam(c, lerp(1.0, 1.05, v), 540, 960): bust(c, 540, 985, 118, t, pack=False, mood='happy', blink=1, tilt=.10 + .02 * math.sin(t * 2), hands=((.5, 2.4), (-.5, 2.6)), bends=(-1, 1)); pile43(c, 540, 985, 118, t, 9, lit, sleepy=1); c.rectangle(-300, 1590, W + 600, 700); fill_stroke(c, mt('9A6A50', lit), 10, INK); [line(c, [(-300, 1590 + 90 * i), (W + 300, 1590 + 90 * i)], 5, INK, .5) for i in (1, 2, 3)]; [soundword(c, 'z', 690 + 24 * i, 860 - 20 * i, 76, PAPER, (u * 1.2 + i * .45) % 1.35, 1.3, 30, -50) for i in range(3)]
# ---------------- seven ----------------
def s_seven(c, t, u, d):
    """Six fifty-nine is over."""
    q = on(seven, 0) - .02; f = u > q; wood43(c, -200, -200, W + 400, 1230, '6E4A40', .92, 12); strawfloor43(c, .92, 980, False); glow(c, 900, 500, 800, rgb('FFB080'), .40); h = out_back(ramp(u, q + .10, q + .22), 2)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 500, 960, dy=shake(u, q, 7, 10, 60)): note43(c, 200, 520, 250); radio43(c, 500, 1190, 720, '7:00' if f else '6:59', on=1 if f else .85, t=t); pig43(c, 480, 806, 330, t, 'dark', 1, turn=1 if u > q + .16 else 0, blink=1 if u < q else 0, wow=h, tilt=0, seed=2); [line(c, [(385 + 300 * math.cos(a), 1010 + 230 * math.sin(a)), (385 + (330 + 60 * ease((u - q) / .16)) * math.cos(a), 1010 + (250 + 50 * ease((u - q) / .16)) * math.sin(a))], 14, SUN_L, 1 - ramp(u, q + .3, q + .6)) for a in (2.6, 2.95, 3.3)] if f else None
def s_turn(c, t, u, d):
    """All at once."""
    q = on(seven, 3) - .04; k = lambda i, x: u > q + (x / 1080) * .10
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 860): coop43in(c, t, .94, f=lambda i, x, y: dict(turn=1 if k(i, x) else 0, wow=.5, blink=0 if u > .1 else 1 if (i % 3 == 0) else 0, dx=-8 * math.sin(math.pi * ramp(u, q + x / 10800, q + .1 + x / 10800))), bulb=.5); glow(c, 1160, 700, 900, rgb('FFB080'), .50); note43(c, 150, 1385, 190)
def s_nobody(c, t, u, d):
    """The door does not."""
    watch43(c, t, 'pre', snow=1)
def s_five(c, t, u, d):
    """Five past."""
    with cam(c, lerp(1.10, 1.14, u / d), 640, 860): watch43(c, t, 'pre', 'sun', .22)
def s_ten(c, t, u, d):
    """Ten past."""
    with cam(c, lerp(1.24, 1.30, u / d), 640, 860): watch43(c, t, 'pre', 'sun', .42)
def s_stop(c, t, u, d):
    """Not one of them blinks."""
    wood43(c, -200, -200, W + 400, H + 400, '6E4A40', .96, 14); glow(c, 1160, 760, 1100, rgb('FFB080'), .60); q = .5
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 560, 900): [pig43(c, x, 1010, 330, t, KINDS43[(i * 3 + 1) % 11], .9, turn=1, wow=.4, seed=i, feet=False) for i, x in enumerate((60, 260, 460, 660, 860, 1050))]; bust(c, 530, 950, 150, t, pack=False, mood='calm' if u < q else 'sad', look=(-.6, .1) if u < q else (1, 0), hands=((-1.0, 3.2), (1.0, 3.2)), blink=blinks(u, (.25,))); [pig43(c, x, 1420, 430, t, k, 1, turn=1, wow=.4, seed=i, feet=False) for i, (x, k) in enumerate(((120, 'blue'), (370, 'white'), (700, 'dark'), (950, 'pied')))]
def s_ear(c, t, u, d):
    """Three times, very quiet."""
    K = [here(late.t1 + .02 + .20 * i) for i in range(3)]; j = next((v for v in [math.exp(-(u - k) * 22) * math.cos((u - k) * 90) for k in reversed(K) if u > k]), 0); heard = u > K[0] + .05
    with cam(c, lerp(1.02, 1.12, ease(u / d)), 560, 880):
        bricks43(c, -300, -300, 900, H + 600, 'A8685E', P43('pre'), 3, 130, 62); c.rectangle(560, -300, 60, H + 600); fill_stroke(c, '6A7090', 10); c.rectangle(610 + 4 * j, -300, 800, H + 600); fill_stroke(c, 'D23A44', 12); [(rr(c, 720 + 4 * j, y, 500, h, 10), fill_stroke(c, 'B92C3A', 9, '5A1424')) for y, h in ((-60, 560), (640, 1100))]; glow(c, 100, 400, 900, rgb('FFB890'), .35)
        [(c.new_path(), c.arc(700, 800, 90 + 330 * v, 0, 7), c.set_source_rgba(1, .96, .75, .9 * (1 - v)), c.set_line_width(16 * (1 - v) + 3), c.stroke()) for k in K for v in [(u - k) / .55] if 0 < v < 1]
        bust(c, 400 + 3 * j, 830, 190, t, pack=False, hands=((1.12, 2.02), None), bends=(-1, 1), tilt=.34, mood='calm' if not heard else 'shock', look=(1, -.2), blink=1 if not heard and u > .12 else 0); pig43(c, 330, 640, 190, t, 'white', 1, turn=1 if heard else 0, wow=1 if heard else 0)
        [soundword(c, 'KNOCK', 806, 560 + 140 * i, 92, PAPER, u - k, .9, 14, -8, .07 * (i - 1), step_=.010) for i, k in enumerate(K)]
# ---------------- the other side ----------------
def salup_(c, t, talk=0.0, x=742, y=1080, s=560, mood='sad', look=(-1, -.2), kn=0.0, **k):
    r = salsit43(c, x, y, s, t, 1, 1, hands=((-.27 + .03 * kn, .02), (.26, .30)), bad=(.44, .20), good=(.30, .24), mood=mood, look=look, talk=talk, **k); hx, hy = r['hands'][0]; cane43(c, hx - 8, hy - 60, hx - 20 + 14 * kn, 1068, 170); return r
def s_sal1(c, t, u, d):
    """He has been calling for a while."""
    kn = max(0, math.sin(t * 16)) if u < .2 else 0
    with cam(c, lerp(1.62, 1.76, ease(u / d)), 760, 905, dx=-20, dy=30): cut43(c, t, 'pre', sal=lambda q: salup_(q, t, say_(sal1, t), blink=blinks(u, (1.1,)), look=(-1, -.1) if u < 1.3 else (0, .5)), knock=kn)
def s_sal2(c, t, u, d):
    """Breakfast for forty-one, on the way down."""
    with view(c, lerp(1.20, 1.30, ease(u / d)), 985, 1150, 560, 960):
        ST = cut43(c, t, 'pre', sal=lambda q: salup_(q, t, say_(sal1, t), look=(.8, .9))); R = random.Random(5); bucket43(c, 1070, 1256, 150, t, ice=0, rot=1.50)
        for i, (x, y) in enumerate(ST): (grain43(c, x + 52, y + 55, 60, 9, 26, 1, 8 + i) if i > 2 else None)
        for i in range(12): v = (t * .8 + i / 12) % 1; k = v * 3; j = int(k); f = k - j; x = 1210 + 100 * k; y = 1080 + 58 * (j + 5) - 40 * math.sin(math.pi * f) + 58 * f * 0; oval(c, x, y - 4, 10, 7); fill_stroke(c, R.choice(('F4C95A', 'E0A03C', 'FFF0B8')), 3)
def s_both(c, t, u, d):
    """One door, two people, and it opens for neither."""
    a, b = here(both.words[3][2]) + .01, here(both.words[7][2]) + .01; k = ramp(u, .05, .9)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 880, dx=lerp(10, -10, u / d)):
        def him(q): p = math.sin(t * 20) * (u < a); him43(q, 385 + 6 * p, 1084, 450, t, mood='scared' if u < b else 'sad', look=(1, 0), hands=((.255, -.02), (.265, .10)), lean=.16 + .02 * p, ear=.4)
        cut43(c, t, 'pre', him=him, sal=lambda q: salup_(q, t, look=(-1, -.2) if u < b - .3 else (.2, .9), lean=-.06 * math.sin(t * 9) * (b - .5 < u < b)))
        cross_(c, 330, 560, 60, u - a); cross_(c, 860, 610, 60, u - b)
def s_tower(c, t, u, d):
    """The elevator goes to eleven. He is on twelve."""
    k = ease(ramp(u, .35, 1.7))
    with cam(c, lerp(1.0, 2.05, k), lerp(540, 720, k), lerp(960, 470, k), dy=lerp(0, 330, k)): tower43(c, t, 'pre', ring=ramp(u, .5, .9))
# ---------------- so he opens the little door ----------------
def s_latch(c, t, u, d):
    """The one door up here that he can open."""
    q = on(open_, 5) - .10; o = ease(ramp(u, q, q + .24)); r = ramp(u, .30, .55)
    with view(c, lerp(1.66, 1.86, ease(u / d)), 850, 1060, 540, 900):
        P, a, b = roof43(c, t, 'pre', ribbon=0 if u > .42 else 1, coopopen=o, hatch=(lambda q_, x, y, w, h: [pig43(q_, x + w * (.25 + .5 * (i % 2)), y - 4 - (i // 2) * 40, 74, t, KINDS43[i * 3], .95, feet=False, wow=.6) for i in (3, 2, 1, 0)]) if o > .05 else None); x, y, w, h = b
        him43(c, 760, 1262, 330, t, mood='calm' if u < q else 'happy', look=(1, .2), hands=((-.14, .19), (.30, .055 - .02 * r)) if u < q else ((-.14, .19), (.26, -.06)), lean=.14, ear=.5); (bow(c, 760 + 98, 1262 - 330 * .60, 46, t, .8, 1) if u > .42 else None)
def s_burst(c, t, u, d):
    """Forty-one."""
    SUNNY[0] = 1.0; v = u / d
    with view(c, lerp(1.50, 1.12, ease(v)), lerp(850, 640, ease(v)), lerp(1070, 960, ease(v)), 540, 930 + shake(u, 0, 10, 7, 50)):
        roof43(c, t, 'sun', sun=(300, 800), coopopen=1, pigs=False); him43(c, 742, 1262, 330, t, mood='laugh', talk=.7, look=(-.2, -.8), hands=((-.22, -.20), (.22, -.22)), ear=1); R = random.Random(9)
        def way(i, u_): a = -math.pi * (.30 + .62 * random.Random(i * 3 + 1).random()); k = u_ * 1.42 - .019 * i; return None if k <= 0 else (915 + math.cos(a) * 900 * k * (1 + k), 1165 + math.sin(a) * 820 * k * (1 + .7 * k), .55 + 2.3 * k * k, 1 if math.cos(a) > 0 else -1, -.35 if math.cos(a) > 0 else -.35)
        flock43(c, t, u, way, 41, 1.0, 150); feathers43(c, u, 910, 1120, 18, 6, 900, 300, 1, 20)
def arc43(i, u, cx=560, cy=720, rx=430, ry=250, sp=1.5):
    """Round and round over the street."""
    R = random.Random(i * 11 + 3); a = u * sp + i / 41 * 6.283 * .62 + R.uniform(-.10, .10); rr_ = R.uniform(.78, 1.16); x, y = cx + rx * rr_ * math.cos(a), cy + ry * rr_ * math.sin(a) + 40 * math.sin(a * 2); return x, y, .85 + .55 * (.5 + .5 * math.sin(a)), (1 if math.sin(a) < 0 else -1), -.25 * math.cos(a) * (1 if math.sin(a) < 0 else -1)
def s_flock(c, t, u, d):
    """The first sun is for them."""
    SUNNY[0] = 1.0; k = u / d
    with cam(c, lerp(1.0, 1.06, ease(k)), 540, 900): city43(c, t, 'sun', 1120, sun=(760, 760)); glow(c, 760, 760, 900, rgb('FFE9A6'), .55); rays(c, 760, 760, t, .20, 12); flock43(c, t, u + 1.2, lambda i, q: arc43(i, q), 41, 1, 132); roofedge43(c, t, u)
def roofedge43(c, t, u, y=1220, him=True):
    """Down in the corner: he on the edge, very small, with a red ribbon."""
    P = P43('sun'); c.rectangle(-300, y, W + 600, 900); lgrad(c, 0, y, 0, y + 260, ((0, 'B8685A'), (1, '7E4650'))); c.fill(); path(c, ('M', -300, y + 10), ('C', 0, y - 34, 300, y - 16, 540, y - 22), ('C', 800, y - 34, 1000, y - 14, W + 300, y - 20), ('L', W + 300, y + 40), ('L', -300, y + 40), 'Z'); fill_stroke(c, 'FFF0DE', 9)
    if him: w = math.sin(t * 11); him43(c, 250, y - 14, 260, t, mood='laugh', talk=.6, look=(.4, -.8), hands=((-.2, -.16), (.18 + .05 * w, -.30)), ear=1); ribbon43(c, 250 + 260 * (.18 + .05 * w), y - 14 - 260 * .86, 360, t, 30, -.16 + .10 * w)
def s_above(c, t, u, d):
    """First one, then all of them."""
    q = on(open_, 10) - .06; T = lambda i: q + .62 * (((i * 7) % 24) / 24) ** 1.1
    B = [(lerp(-200, 1300, ((i * .137 + u * .62) % 1)), 300 + 1300 * random.Random(i).random() - 220 * u, 62, t * 21 + i) for i in range(41)]
    with cam(c, lerp(1.14, 1.0, ease(u / d)), 540, 900): above43(c, t, lambda i: ramp(u, T(i), T(i) + .14), 1.0, B)
def s_wave(c, t, u, d):
    """Up here."""
    SUNNY[0] = 1.0; w = math.sin(t * 10)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 850):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1300, ((0, '5C86D4'), (.5, 'E8B0B0'), (1, 'FFE9A6'))); c.fill(); sun_(c, 540, 760, 330, 0, 1.0); rays(c, 540, 760, t, .25, 14); flock43(c, t, u + .3, lambda i, q: arc43(i, q, 540, 700, 520, 330, 2.2), 41, 1, 130); ribbon43(c, 470 + 175 * 1.5, 830 - 175 * (1.2 + .3 * w), 430, t, 54, -.42 + .22 * w, .35); bust(c, 470, 830, 175, t, pack=False, mood='laugh', talk=.8, look=(0, .6), hands=((-1.5, -1.0 + .3 * w), (1.5, -1.2 - .3 * w)), bends=(-1, 1))
        c.rectangle(-300, 1190, W + 600, 900); fill_stroke(c, 'B8685A', 10); bricks43(c, -300, 1200, W + 600, 900, 'B8685A', P43('sun'), 3, 120, 56); path(c, ('M', -300, 1210), ('C', 100, 1130, 400, 1160, 540, 1150), ('C', 800, 1130, 1000, 1160, W + 300, 1140), ('L', W + 300, 1220), ('L', -300, 1230), 'Z'); fill_stroke(c, 'FFF0DE', 10)
# ---------------- they came for him ----------------
def s_crew(c, t, u, d):
    """The one who heard it first runs in front."""
    fl = .5 + .5 * math.sin(t * 16); v = u / d; c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, 1500, ((0, 'E8B06A'), (.6, 'C98A5A'), (1, '7A5A6A'))); c.fill(); c.rectangle(-300, 700, W + 600, 1300); fillc(c, '7E9A7A', .9); glow(c, 0, 900, 900, rgb('FF4A3C'), .30 * fl)
    with cam(c, 1.0, 540, 960, dx=-60 * v, dy=60 * v + 6 * math.sin(t * 24)):
        rr(c, 150, 400, 330, 150, 14); fill_stroke(c, 'F6F2E4', 9); text(c, '11', 230, 512, 112, rgb('C9313F')); text(c, 'ROOF', 380, 470, 44, INK); line(c, [(330, 525), (420, 495)], 13, INK); poly(c, [(414, 476), (442, 488), (424, 514)]); fillc(c, INK); n = 15; X0, Y0 = -240, 1520; c.new_path(); c.move_to(X0, H + 400); c.line_to(X0, Y0)
        for i in range(n): c.line_to(X0 + 120 * i, Y0 - 70 * (i + 1)); c.line_to(X0 + 120 * (i + 1), Y0 - 70 * (i + 1))
        c.line_to(X0 + 120 * n, H + 400); c.close_path(); fill_stroke(c, '6A5A84', 11); [line(c, [(X0 + 120 * i + 7, Y0 - 70 * (i + 1) + 9), (X0 + 120 * (i + 1) + 8, Y0 - 70 * (i + 1) + 9)], 11, rgb('B8A8D4')) for i in range(n)]
        F = lambda x: Y0 - 70 * ((x - X0) / 120) - 40; p = t * 15
        for j, (x, s) in enumerate(((130 + 230 * v, 560), (430 + 250 * v, 580))): ph = p + j * 2.4; st = .15 * math.sin(ph); crew(c, x, F(x) - 14 * abs(math.sin(ph)) + 60, s, feet=((st - .02, -.12 * max(0, math.cos(ph)) - st * .5), (-st + .04, -.12 * max(0, -math.cos(ph)) + st * .5)), hands=((.18 * math.sin(ph + 3), .16), (.20 + .08 * math.sin(ph), .06)), lean=.26, look=(.8, -.2), label='11')
        x = 800 + 230 * v; c.save(); c.translate(x, F(x) + 26 - 26 * abs(math.sin(p))); c.rotate(-.50); dachs43(c, 0, 0, 330, t, 1, 1, .25, 1, 1, wow=.6); c.restore(); [line(c, [(X, Y), (X - 150, Y + 88)], 9, PAPER, .55) for i in range(8) for X, Y in [((i * 173 + 400 - t * 1500) % 1500 - 200, 620 + (i * 97) % 620)]]
def s_found(c, t, u, d):
    """The light falls on him."""
    k = ease(ramp(u, .02, .30)); q = on(found, 6) - .1
    def sal(g): r = salsit43(g, 520, 1010, 470, t, 1, 1, mood='shock' if u < q else 'happy', look=(0, .5), hands=((-.24, .30), (.10, -.10)) if u < q else ((-.24, .30), (.16, .24)), blink=0); (dachs43(g, 335, 1050 - 16 * abs(math.sin(t * 9)) * (u > q), 250, t, 1, 1, .55, 1, 0, wow=.5) if u > .16 else None)
    with cam(c, lerp(1.10, 1.28, ease(u / d)), 520, 900): stairs43(c, t, sal=sal, beam=.35 + .65 * k); glow(c, 540, 880, 520, rgb('FFF3C9'), .16 * k)
    x = 860 + 200 * (1 - ease(u / .28)); crew(c, x, 1560, 760, lean=-.16, facing=-1, look=(-.8, 0), hands=((-.20, .02), (-.24, .14)), label='11') if u > .02 else None
def s_cast(c, t, u, d):
    """Number forty-one is not dry yet."""
    SUNNY[0] = 1.0; home43(c, t); q = .12
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 960):
        rr(c, -40, 1130, 1200, 130, 40); fill_stroke(c, '3E7A8E', 12); cast43(c, 560, 1135, 900, t, 40, wig=1); k = ramp(u, q, q + .45); doodle43(c, 855, 925, 96, 'E0463C', -.06, out_back(k)); hx, hy = 905 - 50 * k + 10 * math.sin(t * 30), 846 + 40 * k + 8 * math.cos(t * 26); arm3(c, (1230, 620), (1130, 900), (hx + 60, hy - 30), 150); c.save(); c.translate(hx, hy); c.rotate(.6); rr(c, -14, -90, 30, 110, 8); fill_stroke(c, 'E0463C', 7); poly(c, [(-8, 20), (12, 20), (2, 44)]); fill_stroke(c, 'F6F2E4', 5); c.restore()
def s_ward(c, t, u, d):
    """Six weeks with his leg up."""
    SUNNY[0] = 1.0; home43(c, t, dx=-30)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 860):
        photo43(c, 960, 470, 140, 'red', .04); photo43(c, 820, 440, 110, 'blue', -.05); calendar43(c, 540, 400, 250, 6 * ease(u / (d * .92)), t); him43(c, 250, 1290, 600, t, mood='happy', look=(1, -.2), hands=((-.15, .19), (.16, .16)), ear=1); pig43(c, 262, 1290 - 600 * .905, 135, t, 'white', 1, turn=0, seed=1)
        armchair43(c, 760, 1270, 600); c.save(); c.rectangle(300, 300, 900, 800); c.clip(); salbust43(c, 760, 760, 108, t, mood='happy' if u > .5 else 'sad', hands=((-1.5, 2.7), (1.5, 2.8)), look=(-.8, .1)); c.restore(); rr(c, 566, 1150, 388, 96, 30); fill_stroke(c, '2E5E70', 10); bl = lambda: path(c, ('M', 556, 1040), ('C', 620, 1000, 900, 1000, 964, 1040), ('L', 972, 1196), ('L', 548, 1196), 'Z'); bl(); fill_stroke(c, 'C9443E', 10); c.save(); bl(); c.clip(); [(c.rectangle(560 + 74 * i, 1000, 20, 220), fillc(c, 'F2C14E', .8)) for i in range(6)]; [(c.rectangle(540, 1050 + 60 * i, 440, 18), fillc(c, '7E2338', .7)) for i in range(3)]; c.restore()
        rr(c, 60, 1150, 360, 90, 26); fill_stroke(c, '9A6A50', 9); [line(c, [(x, 1236), (x, 1300)], 26, INK) for x in (100, 380)]; cast43(c, 325, 1156, 500, t, 41, wig=.5)
def s_key(c, t, u, d):
    """The most important thing he owns."""
    SUNNY[0] = 1.0; q = on(key, 11) - .12; k = ease(ramp(u, 0, q)); c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, 'F0BC82'), (1, 'C98A6A'))); c.fill(); glow(c, 540, 860, 800, rgb('FFF0C0'), .8); rays(c, 540, 860, t, .22, 14)
    with cam(c, lerp(1.0, 1.12, ease(u / d)), 540, 900):
        y = lerp(470, 640, k); sw = .16 * math.sin(t * 4.2) * (1 - k); arm3(c, (-160, 1330), (180, 1330), (505, 1160), 330); salarm43(c, (1230, 250), (650, y - 46), 230, 1, 1, 1.5, (980, 330)); key43(c, 588, y, 430, sw, 1, True, t); [line(c, [(588 + 210 * math.cos(a), 860 + 210 * math.sin(a)), (588 + (260 + 40 * ramp(u, q, q + .2)) * math.cos(a), 860 + (260 + 40 * ramp(u, q, q + .2)) * math.sin(a))], 13, PAPER, .9) for a in [i * math.pi / 5 + .3 for i in range(10)] if abs(math.cos(a)) > .5] if u > q else None
# ---------------- every morning ----------------
def s_again(c, t, u, d):
    """At seven they all turn to the door."""
    SUNNY[0] = 1.0; q = on(sal2, 3) - .16; o = ease(ramp(u, q, q + .22)); hop = 1 if u > q + .15 else 0
    def who(g): him43(g, 655, 1100, 330, t, mood='happy', look=(-.3, .2), hands=((-.15, .19), (.17, .17)), ear=1); bucket43(g, 712, 1072, 62, t, ice=0, feed=1)
    with cam(c, lerp(1.06, 1.20, ease(u / d)), 640, 860): watch43(c, t, 'sun', open_=.98 * o, who=who, him=False, sun=(960, 520), turn=lambda i: (1.0 if xs43(i) < 640 else -1.0) if u > .16 + .02 * i else 0.0, hop=hop, inside='FFE08A')
    pill(c, 'EVERY MORNING', 540, 470, 56, out_back(ramp(u, .04, .24), 1.6), INK, SUN_L)
def xs43(i): return (70, 215, 360, 500, 640, 780, 920, 1050)[i]
def s_last(c, t, u, d):
    """The door falls shut. This time he only smiles."""
    SUNNY[0] = 1.0; q = d - .30; o = lerp(.80, .30, ease(ramp(u, q, d))) if u > q else .80; k = u > .55; lx = here(TOTAL) - .30
    with view(c, lerp(1.32, 1.44, ease(u / d)), 455, 980, 540, 910):
        roof43(c, t, 'sun', sun=(560, 760), open_=o); [pig43(c, x, y, s, t, KINDS43[i * 3 % 11], 1, seed=i, look=(clamp((560 - x) / 200, -1, 1), -.4), turn=0) for i, (x, y, s) in enumerate(((708, 1236, 96), (790, 1246, 100), (865, 1238, 94)))]; w = math.sin(t * 5)
        him43(c, 560, 1240, 345, t, facing=1, mood='happy' if u < q else 'smug', look=(.3, .3) if u < q else (-.9, -.1), hands=((.20, .17), (-.17, .19)) if not k else ((.20, .17), (-.20, -.08)), ear=1, eyes='h'); bucket43(c, 560 + 345 * .22, 1240 - 345 * .24, 74, t, ice=0, feed=1); (key43(c, 560 - 345 * .20, 1240 - 345 * .60, 92, .12 * w, 1, False, t) if k else None); pig43(c, 566, 1240 - 345 * .905, 82, t, 'pied', 1, seed=4); side43(c, 474, 1244, 92, t, 'white', 1, 1, .4 * w, 0, 0, bow_=.7 * abs(math.sin(t * 5))); heart43(c, 470, 1120 - 30 * ((t * .8) % 1), 26 * (1 - (t * .8) % 1) + 4, 1)
        [side43(c, x, y, s, t, k_, 1, f, 0, 0, bow_=1.1 * abs(math.sin(t * 6 + i * 1.7))) for i, (x, y, s, k_, f) in enumerate(((330, 1300, 110, 'blue', 1), (430, 1350, 116, 'red', -1), (640, 1330, 118, 'dark', -1), (760, 1345, 112, 'blue', -1)))]; grain43(c, 540, 1345, 330, 40, 70, 1, 6)
SHOTS = [(0, s_slam), (hook.at(4) - .08, s_roof), (hook.at(10) - .08, s_cold), (hook.at(12) - .10, s_slip), (yell.t0 - .10, s_wall), (yell.at(7) - .08, s_down), (yell.at(9) - .10, s_street), (title.t0 - .20, s_title),
         (why.t0 - .10, s_peek), (why.at(6) - .06, s_light), (why.at(13) - .10, s_foot), (wind.t0 - .10, s_wind), (wind.at(5) - .08, s_out), (wind.at(10) - .10, s_crawl),
         (pig.t0 - .30, s_eyes), (pig.at(1) - .10, s_shelf), (pig.at(4) - .06, s_look), (pig.at(8) - .06, s_shoes), (pig.at(12) + .02, s_love), (pig.at(13) - .06, s_move), (warm.t0 - .10, s_heat), (warm.at(7) - .10, s_pile),
         (water.t0 - .10, s_bowl), (water.at(6) - .08, s_ice), (water.at(8) - .10, s_chair), (water.at(13) - .08, s_lapse), (seven.t0 - .22, s_seven), (seven.at(1) - .08, s_turn), (seven.at(7) - .36, s_nobody), (late.t0 - .12, s_five), (late.at(1) - .12, s_ten), (late.at(2) - .10, s_stop), (late.at(6) - .06, s_ear),
         (sal1.t0 - .14, s_sal1), (sal1.at(3) - .08, s_sal2), (both.t0 - .10, s_both), (both.at(8) - .08, s_tower), (open_.t0 - .12, s_latch), (open_.at(5) + .46, s_burst), (open_.at(6) - .06, s_flock), (open_.at(8) - .08, s_above), (open_.t1 + .06, s_wave),
         (found.t0 - .12, s_crew), (found.at(4) - .12, s_found), (key.t0 - .12, s_cast), (key.at(2) - .10, s_ward), (key.at(6) - .10, s_key), (sal2.t0 - .12, s_again), (sal2.t1 + .30, s_last)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_cast', 's_ward', 's_key'}
def draw(c, t):
    c.set_source_rgb(*rgb('161A40')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in ('s_burst', 's_flock') else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep43_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
