"""Episode 33. An earthquake at 3:14 AM, and the official rule is: do not get out of bed. He keeps it, all night. But the bed has wheels and the house stands on a hill, so he rolls through every other rule on the sheet: outside, driving, in a theater, near the shore. Down at the water somebody with a light pushes him back up and ties the wheels. In the morning the bed is for sale, and so is he. Facts: facts_ep33.md
python3 ep33.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_rollbed import *
from assets_cave import glow_eyes
from assets_poles import house26
from follow import night_tag, follow_button

NIGHT = 33
PLAN = [('hook', .10, .15), ('why', .05, .30), ('wheel', .10, .95), ('title', .42, .32), ('out', .05, .42), ('drive', .05, .38), ('seat', .10, .72), ('shoes', .05, .60), ('shore', .30, 1.05), ('push', .10, .45), ('sun', .25, .42), ('tied', .05, .42), ('store', .05, .45), ('lady', .05, .55), ('rule', .05, .45), ('end', .15, 1.55)]
L, TOTAL = timeline('ep33', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, why, wheel, title, out, drive, seat, shoes, shore, push, sun, tied, store, lady, rule, end = [L[k] for k, _, _ in PLAN]
SAY['lady'] = rgb('F2B8E8'); [ch.__setitem__('t1', min(ch['t1'], out.at(17) - .34)) for ch in CH if ch['key'] == 'out' and out.at(14) - .1 < ch['t0'] < out.at(17) - .1]; CH = [ch for ch in CH if ch['key'] != 'title']
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
[cut_(k, a) for k, a in (('wheel', wheel.t1 + .60), ('seat', shoes.t0 - .07), ('shoes', shoes.t1 + .22), ('shore', shore.t1 + .10), ('drive', seat.t0 - .10), ('out', drive.t0 - .07), ('store', lady.t0 - .08), ('end', TOTAL - .95))]
[ch.__setitem__('t1', min(ch['t1'], lady.at(3) - .17)) for ch in CH if ch['key'] == 'lady' and ch['t0'] < lady.at(3) - .2]
M0, M1 = 1634, 1840      # 3:14 AM, 6:40 AM
CLOCK = clock([(0, 1634), (why.t1, 1634.4), (wheel.t0, 1635), (title.t0 - .43, 1635.4), (title.t0 - .42, 1636), (out.t1, 1637), (drive.t1, 1638), (seat.t1, 1639), (shoes.t1, 1640), (shore.t1, 1642), (push.t0, 1643), (push.at(5) - .16, 1644), (push.at(5) - .14, 1652), (push.at(8) - .09, 1716), (push.at(8) - .07, 1748), (push.t1 + .1, 1822), (sun.t0 - .21, 1823), (sun.t0 - .20, 1840), (sun.t1 + .3, 1841), (tied.t0, 1842), (tied.t1, 1844), (store.t0 - .08, 1845), (store.t0 - .06, 1980), (lady.t1, 1984), (rule.t1, 1985), (end.t0 - .22, 1986), (end.t0 - .20, 2234), (end.at(5) - .09, 2236), (end.at(5) - .08, 1633), (TOTAL, 1633.6)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def quake(u, a=9, f=61): return a * math.sin(u * f), a * .7 * math.sin(u * f * .83 + 1)
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def talk_(u, a, b): return (.35 + .65 * abs(math.sin(u * 17))) if a < u < b else 0
NT = TOD33['night']

# ---------------- the room ----------------
FY = 1180
def room(c, t, lit=.62, sway=0.0, drop=0.0, flap=0.0, on_=0.0, crack=0.0):
    """His bedroom, toward the foot of the bed."""
    walls33(c, t, lit, FY); window33(c, 770, 470, 230, 320, t, 'night', lit, flap); y = 610 + 1500 * max(0, drop) ** 2; frame33(c, 196, min(y, FY + 40), 208, .55 * math.sin(min(drop + .2, 1) * 9) if drop > -.2 else .10 * sway * 3, lit)
    if crack > .01: P_ = [(1100, 380), (1010, 402), (964, 380), (900, 418), (850, 396), (800, 440)] if False else [(-20, 420), (70, 452), (118, 432), (180, 470), (214, 452), (300, 500), (352, 486), (400, 530)]; n = max(2, int(len(P_) * crack)); line(c, P_[:n], 9, mink(lit)); line(c, [(x, y + 5) for x, y in P_[:n]], 4, (1, 1, 1), .18)
    lamp33(c, 540, 0, 372, sway, lit, on_)
def dust33(c, u, seed=1, n=16, y1=1300, a=1.0):
    R = random.Random(seed)
    for i in range(n): x, y0, r, v = R.uniform(0, W), R.uniform(-200, 500), R.uniform(3, 9), R.uniform(500, 900); y = y0 + v * u; (c.new_path(), c.arc(x, y, r, 0, 7), fillc(c, 'E8E2EE', .55 * a)) if y < y1 else None
def s_quake(c, t, u, d):
    """The first picture: everything moves, and the bed has wheels."""
    a = 13 * (1 - .35 * u / d); qx, qy = quake(u + .02, a); q = max(on(hook, 1) - .1, 0); fl = 1.0 if .10 < u < .17 or .30 < u < .36 or .62 < u < .66 else 0.0
    with cam(c, lerp(1.06, 1.12, ease(u / d)), 540, 900, qx, qy, .010 * math.sin(u * 27)):
        room(c, t, .66 + .20 * fl, .44 * math.sin(u * 7.4 - 1.25), u - .55, 1.0, fl, ramp(u, .1, .9)); dust33(c, u); h = 16 * abs(math.sin(u * 23)); bedfront33(c, 540 - 2.2 * qx, 1222, 800, t, 2 * math.sin(u * 21), 0, .92, 'shock', (0, .1 * math.sin(u * 9)), h, 0, 0, .018 * math.sin(u * 31))
    vignette(c, .34)
def s_donot(c, t, u, d):
    """One foot wants out. It stops."""
    q = on(hook, 7); q2 = on(hook, 11); dn = ease(ramp(u, 0, q + .02)); up = ease(ramp(u, q2 + .16, q2 + .5)); qx, qy = quake(u, 6); F = lerp(lerp(960, 1150, dn), 990, up); fz = lm(u, q, 7)
    with cam(c, 1.04 + .03 * ease(u / d) + .03 * fz, 420, 1040, qx, qy):
        walls33(c, t, .62, 1196); shards33(c, t, 5, 9, .8, 60, 700, 1230, 1500, .7, .35); bedside33(c, 118, 1212, 1700, t, .5 * math.sin(u * 19), 0, .92, 1, True, 'shock' if u > q - .1 else 'tired', (-1, .6) if u < q2 + .1 else (0, .2), pil=0, feet=False); leg33(c, 300, 850, F, 88, .95, -34 * (1 - up), t, 1.0 if q < u < q2 + .2 else 0, 1); path(c, ('M', 196, 760), ('C', 240, 736, 372, 740, 414, 764), ('C', 420, 830, 410, 880, 398, 912), ('C', 350, 934, 250, 936, 208, 908), ('C', 196, 860, 192, 810, 196, 760), 'Z'); c.save(); c.clip_preserve(); patch33(c, 190, 730, 420, 940, 112, .95, 4); c.restore(); path(c, ('M', 398, 912), ('C', 350, 934, 250, 936, 208, 908)); c.set_source_rgb(*mink(.95)); c.set_line_width(22); c.stroke()
        if q < u < q2 + .30: k = out_back((u - q) / .16, 2); [line(c, [(300 + r0 * math.cos(b), 1176 + r0 * .42 * math.sin(b)), (300 + r1 * math.cos(b), 1176 + r1 * .42 * math.sin(b))], 11, rgb('F0283C'), k) for b in (.35, 1.0, 1.65, 2.3, 2.9) for r0, r1 in ((92 * k, 142 * k),)]
    vignette(c, .36)
def floor33(c, lit): c.save(); c.translate(540, 960); c.rotate(math.pi / 2); c.translate(-960, -540); c.rectangle(-300, -300, 2600, 1700); fillc(c, mt('6A4656', lit)); [line(c, [(-300, 80 + 118 * i), (2300, 80 + 118 * i)], 6, mink(lit), .55) for i in range(-3, 12)]; R = random.Random(2); [line(c, [(X, 80 + 118 * i), (X, 198 + 118 * i)], 5, mink(lit), .45) for i in range(-3, 11) for X in [R.uniform(0, 400) + 640 * j for j in range(3)]]; c.restore()
def s_facedown(c, t, u, d):
    """From above: on his back, on his face, and the pillow."""
    q1, q2, q3 = on(why, 2), on(why, 4) - .06, on(why, 7) - .10; fl = ease(ramp(u, q1 - .06, q1 + .24)); pi = ramp(u, q2, q2 + .30) * .6 + .4 * ramp(u, q3 - .10, q3 + .12); a = 8 * (1 - .5 * u / d); qx, qy = quake(u, a)
    with cam(c, lerp(1.0, 1.06, ease(u / d)) + .02 * lm(u, q1 + .2, 9) + .02 * lm(u, q3 + .1, 9), 540, 800, qx, qy, .012 * math.sin(u * 25)):
        floor33(c, .62); shards33(c, t, 7, 12, .8, 40, 1040, 420, 1700, .5, .4); bedtop33(c, 540, 900, 690, t, .92, fl, pi, 'shock')
    vignette(c, .36)
def bootsandlight(c, x, y, s, t, lit, on_=0.0, tip=0.0):
    """The pair he has had since Night 29, and a flashlight."""
    [boot29(c, x + 74 * i * s / 200, y - 6 * (1 - i), s, lit, 1.0, 1, (-1.45 * tip if i == 0 else 0), 'ribbon' if i else 'yellow', 1, t) for i in (0, 1)]; torch(c, x + s * 1.66, y - s * .16, s * 1.10, 0, on_, 900 * on_, .16, lit)
def s_glass(c, t, u, d):
    """The floor, for one moment. Then the dark again."""
    q = on(why, 14) - .06; g = ramp(u, .15, .4) * (1 - ramp(u, q, q + .16)); dk = 1 - .62 * g
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 1000, *quake(u, 4 * (1 - u / d))):
        walls33(c, t, .40, 1090); bedside33(c, 330, 1130, 1500, t, 0, 0, .52, 1, True, 'scared', (-.7, 1), feet=False, lift=.35); bootsandlight(c, 150, 1206, 190, t, .52); shards33(c, t * 2.2, 11, 17, 1.0, 80, 1010, 1180, 1690, g * 1.4, .15 + .75 * g); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, '05071A', .86 * dk); b = 1.0 if q + .62 < u < q + .72 or q + 1.05 < u < q + 1.13 else 0
        hx, hy = 330 + 1500 * .33, 1130 - 1500 * .34; glow_eyes(c, hx, hy, 147, (-.5, 1) if u < q + .8 else (.2, .2), b, dk, 1.0)
    vignette(c, .40)
def s_question(c, t, u, d):
    """It is very quiet."""
    k = ease(u / d); lk = (-1, 0) if u < .42 else (1, 0) if u < .84 else (0, 1.2)
    with cam(c, lerp(1.0, 1.08, k), 540, 860):
        room(c, t, .56, .10 * math.sin(u * 2.4 + .4), 5, 0, 0, 1); bedfront33(c, 540, 1290, 960, t, 0, 0, .92, 'scared', lk, 0, .30, 1)
    vignette(c, .40)
def s_wheel(c, t, u, d):
    """It has wheels. And there is a lever on them that nobody ever looked at."""
    q = on(wheel, 6) + .10; a = ease(ramp(u, q, q + .16)) * .16 + ease(ramp(u, q + .34, q + .50)) * .20 + max(0, u - q - .62) ** 2 * 5.2; X = 430 + 560 * a; r = 172; ph = (X - 430) / r; y = 1236; lit = .80; ink = mink(lit); tl = .05 * ease(ramp(u, q - .1, q + .7))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 500, 1080, 0, 0, tl):
        walls33(c, t, .52, 1100); bootsandlight(c, 60, 1300, 190, t, .6); shards33(c, t, 11, 9, .8, 480, 1060, 1290, 1640, .5, .35)
        for k in (0, -1): XX = X + k * 1560; (patch33_rect(c, XX - 1500, y - 760, 1600, 260, lit) if k == 0 else None)
        line(c, [(X - 1700, y - 470), (X + 110, y - 470)], 104, ink); line(c, [(X - 1700, y - 470), (X + 110, y - 470)], 72, mt(BR, lit)); line(c, [(X - 1700, y - 488), (X + 110, y - 488)], 14, mt(BRL, lit), .8); line(c, [(X + 128, y - 380), (X + 128, 200)], 96, ink); line(c, [(X + 128, y - 380), (X + 128, 200)], 66, mt(BR, lit)); line(c, [(X + 114, y - 380), (X + 114, 200)], 13, mt(BRL, lit), .8); wheel33(c, X, y, r, ph, lit)
        lx, ly = X + 96, y - 330; line(c, [(lx, ly), (lx + 104, ly - 62)], 44, ink); line(c, [(lx, ly), (lx + 104, ly - 62)], 25, rgb('F0283C')); rrect_(c, X - 250, y - 372, 176, 74, 12, PAPER, 9, ink); text(c, 'LOCK', X - 186, y - 321, 38, INK); c.new_path(); c.arc(X - 108, y - 335, 16, 0, 7); fill_stroke(c, rgb('F0283C'), 6, INK); wheel33(c, X - 1290, y, r, ph, lit)
    if q < u: soundword(c, 'EEEK', 250, 1010, 92, SUN, u - q, .8, -40, -40, -.12); (soundword(c, 'EEEEEEK', 420, 600, 126, SUN, u - q - .40, 1.2, 160, -50, -.12) if u > q + .40 else None)
    vignette(c, .40)
def patch33_rect(c, x, y, w, h, lit): c.save(); c.rectangle(x, y, w, h); c.clip(); patch33(c, x, y, x + w, y + h, 150, lit, 2); c.restore(); line(c, [(x, y + h), (x + w, y + h)], 14, mink(lit))
def bricks33(c, u, x, y, s, n=26, seed=4, lit=.8):
    R = random.Random(seed)
    for i in range(n):
        a = R.uniform(-math.pi, 0) + (.4 if i % 5 == 0 else 0); v = R.uniform(420, 1250); X = x + s * .4 * math.cos(a) + v * math.cos(a) * u; Y = y - s * .35 + s * .3 * math.sin(a) + v * math.sin(a) * u + 1300 * u * u; z = R.uniform(16, 40) * (1 + .8 * u); c.save(); c.translate(X, Y); c.rotate(R.uniform(-9, 9) * u + a); rrect_(c, -z, -z * .55, 2 * z, z * 1.1, z * .15, mt(('E8907C', 'C8705E', 'E8E2EE')[i % 3], lit), 7, mink(lit)); c.restore()
def s_title(c, t, u, d):
    """The bed has left the house."""
    P = NT; lit = .74; ink = mink(lit); k = ease(ramp(u, 0, .55)); sh = quake(u, 16 * math.exp(-u * 5)); HX, HY = 540, 1290
    with cam(c, lerp(1.04, 1.0, k), 540, 1100, *sh):
        putsky33(c, 'night', 1100); poly(c, [(-300, 1180), (1400, 1180), (1400, 2300), (-300, 2300)]); fillc(c, rgb(P['walk'][1])); [rrect_(c, x, 760 + 40 * j, 330, 700, 4, mt(HC[(j * 3 + 2) % 8], .5), 12, ink) for j, x in ((0, -210), (1, 960))]
        rrect_(c, 130, 640, 820, HY - 640, 6, mt('E8907C', lit), 15, ink); [line(c, [(140, 700 + 58 * i), (940, 700 + 58 * i)], 5, ink, .15) for i in range(10)]; poly(c, [(60, 660), (540, 300), (1020, 660)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mt('6A3E5A', lit), 15, ink)
        for wx in (170, 800): rrect_(c, wx, 860, 110, 150, 6, mix(mt('5A6A9A', lit), rgb('FFD27A'), .85), 10, ink); line(c, [(wx + 55, 860), (wx + 55, 1010)], 8, ink)
        glow(c, HX, HY - 200, 520, rgb('FFD98A'), .55); holepath33(c, HX, HY, 470); c.save(); c.clip_preserve(); lgrad(c, 0, HY - 480, 0, HY, ((0, 'FFE3A0'), (1, 'C8864A'))); c.fill(); frame33(c, HX - 60, HY - 330, 90, .5, 1); c.restore(); holepath33(c, HX, HY, 470); c.set_source_rgb(*ink); c.set_line_width(26); c.stroke(); holepath33(c, HX, HY, 470); c.set_source_rgb(*mt('F4F1EA', .95)); c.set_line_width(12); c.stroke(); cracks33(c, HX, HY, 470, lit, 5, 1.2)
        poly(c, [(40, HY + 8), (1040, HY + 8), (1500, 2300), (-420, 2300)]); lgrad(c, 0, HY, 0, 1900, ((0, P['road'][0]), (1, P['road'][2]))); c.fill(); line(c, [(-300, HY + 6), (1400, HY + 6)], 12, ink); k2 = max(0, u - .55) / max(.1, d - .55); by = lerp(HY + 40, HY + 330, k) + 90 * k2 - 150 * math.sin(math.pi * clamp(u / .55)) + 10 * abs(math.sin(u * 21)) * (u > .55); oval(c, 540, lerp(HY + 60, HY + 345, k) + 92 * k2, 330 * lerp(.7, 1, k) * (1 + .14 * k2), 34); fillc(c, (0, 0, .04), .40); bricks33(c, u + .05, HX, HY, 470); bedfront33(c, 540, by, lerp(400, 600, k) * (1 + .14 * k2), t, u * 14, 1, .98, 'shock', (0, .6), 0, .45, 1, .10 * math.sin(u * 9) * math.exp(-u))
    kd = ease(ramp(u, .26, .46)); c.rectangle(0, 0, W, 960); lgrad(c, 0, 0, 0, 960, ((0, (.03, .04, .14), .80 * kd), (.7, (.03, .04, .14), .62 * kd), (1, (.03, .04, .14), 0))); c.fill(); (title_words(c, u - .36, 640) if u > .36 else None); vignette(c, .40)
# ---------------- down the hill, rule by rule ----------------
def s_rule(c, t, u, d):
    """He reads the sheet on the way down."""
    q = on(out, 5); i = int(clamp((u - q) / .16, 0, 4)) if u > q else None; q2 = on(out, 7) + .12; hi = 1 if u > q2 + .05 else i; jx, jy = quake(u, 3.5, 47)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): street33(c, t, 'night', 5.0 * u + 1)
    k = out_back(ramp(u, .02, .30), 1.2); leaflet33(c, 540 + jx, lerp(2300, 806, k) + jy, 716, t, (max(.001, u - .55),), hi, None, .025 * math.sin(u * 5), 1.0); vignette(c, .30)
PASS = [(12, -1, 'house'), (13, 1, 'tree'), (15, -1, 'pole')]
def lane(u, T_):
    """Where the bed is on the street while things come at it."""
    x = 0
    for (tt, sd) in T_: x += -sd * 185 * (ease(ramp(u, tt - .46, tt - .10)) - ease(ramp(u, tt + .14, tt + .46)))
    return x
def s_outside(c, t, u, d):
    """Buildings, trees, and power lines."""
    T_ = [(on(out, i) + .16, sd, kd) for i, sd, kd in PASS]; v = 6.2; bx = lane(u, [(a, b) for a, b, _ in T_]); vx = (lane(u + .04, [(a, b) for a, b, _ in T_]) - bx) / .04; roll = 5.0 * u + 3; hit = sum(lm(u, a, 9) for a, _, _ in T_); jx, jy = quake(u, 3 + 12 * hit, 53)
    with cam(c, 1.03, 540 + bx * .4, 1000, jx - bx * .22, jy, -vx * .000045):
        street33(c, t, 'night', roll); items = sorted([(2.66 + (a - u) * v, sd, kd) for a, sd, kd in T_], reverse=True)
        def item(dd, sd, kd):
            if not .5 < dd < 13: return
            X = sd * ((235 if kd == 'house' else 185) + 330 * max(0, 2.9 - dd)); x, y = pr33(X, dd); s = 1 / dd; al = 1.0
            if kd == 'house': house26(c, x - .30 * 1050 * s * (1 if sd < 0 else -1), y, 1080 * s, 'E8D06A', 'B8483E', 1.0, t, None, .82, 3)
            elif kd == 'tree': tree33(c, x, y, 1330 * s, dict(NT, lit=.74), 1, dd > 2.7, t)
            else: pole33(c, x, y, 1900 * s, dict(NT, lit=.74), t, .05 * sd, .9 * (dd < 6), -sd)
        [item(*q) for q in items if q[0] >= 2.66]; owl = u > T_[1][0]; oval(c, 540 + bx, 1252, 220, 20); fillc(c, (0, 0, .04), .45); bedback33(c, 540 + bx, 1250, 430, t, u * 20, .96, 7 * abs(math.sin(u * 26)), vx * .00012, 1.0)
        if owl: w = lm(u, T_[1][0], 2.2); owl33(c, 540 + bx + 215, 1250 - 430 * .70, 40, t, .95, -math.sin(u * 3), 0, 1.1, w)
        [item(*q) for q in items if q[0] < 2.66]
        a = u - T_[1][0]
        if 0 < a < 1.2: R = random.Random(8); [(oval(c, 540 + bx + R.uniform(-60, 320) + R.uniform(-160, 260) * a, 960 + R.uniform(-160, 100) - 180 * a + 420 * a * a, 17, 9, R.uniform(0, 6) + 5 * a), fill_stroke(c, rgb('3E8A6A'), 5, INK)) for _ in range(18)]
    R = random.Random(int(t * 15)); [line(c, [(540 + 640 * math.cos(b), 1000 + 900 * math.sin(b)), (540 + 1000 * math.cos(b), 1000 + 1400 * math.sin(b))], 7, (1, 1, 1), .16) for b in [R.uniform(0, 6.3) for _ in range(12)]]; card33(c, 1, u - .05); vignette(c, .32)
def leafy(c, x, y, r):
    """What the tree left on the pillow."""
    for a, b, q in ((-.9, -1.36, .5), (.55, -1.62, -.4), (1.05, -1.12, .9)): line(c, [(x + a * r, y + b * r), (x + (a + .28 * math.sin(q)) * r, y + (b - .34) * r)], r * .06, INK); [(oval(c, x + (a + .28 * math.sin(q) + e * .12) * r, y + (b - .34 + abs(e) * .10) * r, r * .16, r * .085, q + e), fill_stroke(c, rgb('3E9A6A'), r * .045, INK)) for e in (-1, 1)]
def rolling(c, t, u, s=600, y=1290, x=540, roll=0.0, dn=1, home=130, z=1.0, **k):
    """Him from the front, on the way down. The street runs away behind him."""
    upstreet33(c, t, roll, 'night', home); h = 6 * abs(math.sin(u * 27)); oval(c, x, y, s * .56, s * .05); fillc(c, (0, 0, .04), .45); bedfront33(c, x, y, s, t, u * 16, 1, .98, hop=h, **k); return h
def owlpost(c, t, x, y, s, h=0.0, side=1, **k): owl33(c, x + side * s * .50, y - s * .605 - h, s * .088, t, .98, **k)      # on a brass knob of the bed from the front
def s_sofar(c, t, u, d):
    """Leaves, a wire, and somebody new."""
    q = on(out, 20); x, y, s = 540, 1270, 640; jx, jy = quake(u, 2.5, 47)
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 940, jx, jy): h = rolling(c, t, u, s, y, x, -4.0 * u, home=150 - 26 * u / d, mood='calm' if u > .15 else 'scared', look=(0, 0) if u < q - .1 else (1, -.2), lift=.35); leafy(c, x, y - s * .665 - h, s * .175); owlpost(c, t, x, y, s, h, turn=0 if u < q - .1 else -1, blink=1 if .35 < u < .43 else 0)
    card33(c, 1, 9, max(0, u - q - .10)); vignette(c, .32)
def s_drive(c, t, u, d):
    """Somebody who does everything right."""
    q1, q2 = on(drive, 1), on(drive, 6) - .05; blink = 1.0 if (u * 2.6) % 1 < .55 else 0.0; bx = lerp(-560, 1680, ramp(u, .52, 1.95)); lk = clamp((bx - 560) / 420, -1, 1) if .52 < u else 0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 1050):
        P, Y = slope33(c, t, 'night', .22, 800, 420, (880, 400), 2, 640); a = math.atan(.22); X = lerp(420, 560, out_cubic(ramp(u, 0, q1 + .25))); c.save(); c.translate(X, Y(X) + 150); c.rotate(a + .010 * lm(u, q2, 8) * math.sin(u * 40))
        def who(c_, i, b):
            if i == 1: r = (b[3] - b[1]) * .40; x_, y_ = b[0] + (b[2] - b[0]) * .42, b[3] - r * .95; face26(c_, x_, y_, r, DRIVER33, lit=.98, mood='shock' if .9 < u < 1.5 else 'calm', look=(lk, 0)); [(c_.new_path(), c_.arc(b[0] + (b[2] - b[0]) * q, b[3] - r * .34, r * .24, 0, 7), fill_stroke(c_, rgb('E8B890'), r * .10, INK)) for q in (.72, .86)]
        side26(c, 0, 0, 740, 'sedan', '4FB4A8', .95, blink, .75, who, t=t); [glow(c, x_, -188, 120, rgb('FF9A2E'), .9 * blink) for x_ in (-352, 352)]; c.restore()
        k = out_back(ramp(u, q2, q2 + .2), 2); brake33(c, 540, 462, 150, k * (1 + .06 * lm(u, q2 + .3, 10)))
        if -500 < bx < 1600: s = 620; c.save(); c.translate(bx, Y(bx) + 392); c.rotate(a); oval(c, 0, 4, s * .5, 16); fillc(c, (0, 0, .04), .4); hb = 6 * abs(math.sin(u * 27)); bedside33(c, 0, 0, s, t, bx / 40, 1, .98, 1, True, 'calm', (0, -.6), hop=hb, flut=1.0); owl33(c, s * .5, -s * .34 - hb, s * .062, t, .98, -1); c.restore(); [line(c, [(bx - 380 - 90 * i, Y(bx - 380) + 232 + 60 * i), (bx - 560 - 120 * i, Y(bx - 560) + 232 + 60 * i)], 9, (1, 1, 1), .4) for i in range(3)]
    card33(c, 2, u - .05); vignette(c, .32)
def s_itsabed(c, t, u, d):
    """He looks for the brake."""
    q = on(drive, 11) + .10; x, y, s = 450, 1330, 860; jx, jy = quake(u, 3, 47); pop = u > q; T = y - s * .5; K = (x + s * .5, T - s * .055); w = 10 * math.sin(u * 30) * (u < q)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 640, 860, jx, jy):
        upstreet33(c, t, -4.0 * u - 5, 'night', 104); h = 5 * abs(math.sin(u * 27)); bedfront33(c, x, y, s, t, u * 16, 1, .98, 'scared' if not pop else 'calm', (1, .1) if not pop else (.9, -.5), h, .30, 1, knobs=(1, 0), hands=(1, 0)); e = out_cubic(ramp(u, q, q + .16)); hx, hy = lerp(K[0] + w, x + s * .37, e), lerp(K[1] + abs(w) * .4, T - s * .40, e); knob33(c, hx, hy - 34 * e - 6, s * .050, .98); sleeve(c, (x + s * .30, T - s * .02), (hx, hy + 22), 150, 1)
        if pop: soundword(c, 'POP', K[0] - 6, K[1] - 74, 104, SUN, u - q, .55, 10, -30, .1)
        owlpost(c, t, x, y, s, h, -1, turn=1, wide=1.0 + .25 * (pop and u < q + .5))
    card33(c, 2, 9, -(u - q - .30) if u > q + .30 else None); vignette(c, .32)
def s_theater(c, t, u, d):
    """The film goes on."""
    bx = lerp(-420, 1500, ramp(u, .10, d + .05))
    def bed(c): s = 580; hb = 6 * abs(math.sin(u * 27)); bedside33(c, bx, 1130, s, t, bx / 40, 1, .98, 1, True, 'calm', (1, -.4), hop=hb, flut=1.0); owl33(c, bx + s * .5, 1130 - s * .34 - hb, s * .062, t, .98, 1)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): theater33(c, t, u, bed)
    card33(c, 3, u - .05); vignette(c, .34)
def s_everybody(c, t, u, d):
    """Nobody leaves. Not one."""
    v = ramp(u, 0, .85); q = on(seat, 8); lk = lerp(1.0, -1.0, v) if u < q + .25 else -1 + ease(ramp(u, q + .25, q + .40)); hop = lm(u, q + .02, 6) * abs(math.sin((u - q) * 20))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900, 0, -10 * hop): crowd33(c, t, lk, lerp(1400, -320, v))
    card33(c, 3, 9, max(0, u - q - .20)); vignette(c, .34)
NEXTTO = (318, 1180, 540)      # where the bed stands in the two pictures of the shoes
def sidelamp(c, a): (c.rectangle(-200, -200, W + 400, H + 400), fillc(c, rgb('FFB45A'), .10 * a)) if a > 0 else None
def s_shoes(c, t, u, d):
    """The evening before. Everything where it belongs."""
    q1, q2, q3 = on(shoes, 3), on(shoes, 6), on(shoes, 7); x, y, s = NEXTTO
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 980):
        room(c, t, .92, .04 * math.sin(u * 2), -1, .1, 1.0); sidelamp(c, 1); bedfront33(c, x, y, s, t, 0, 0, 1.0, 'happy', (0, 0), 0, 0, 0, grip=False); B = (650, y + 40)
        for i in (0, 1): k = out_bounce(ramp(u, q1 - .30 + .08 * i, q1 + .02 + .08 * i)); boot29(c, B[0] + 78 * i, lerp(700, B[1] - 8 * (1 - i), k), 200, 1.0, 1.0, 1, 0, 'ribbon' if i else 'yellow', 1, t) if u > q1 - .30 + .08 * i else None
        kt = out_bounce(ramp(u, q2 - .30, q2 + .02)); (torch(c, 888, lerp(760, B[1] - 30, kt), 200, 0, 0, 0, .2, 1.0) if u > q2 - .30 else None); tick_(c, 694, y - 226, 54, u - q1 - .16); tick_(c, 896, y - 110, 54, u - q2 - .16)
    vignette(c, .28)
def out_bounce(k):
    if k <= 0: return 0
    if k >= 1: return 1
    return k * k * 2.6 if k < .62 else 1 - .18 * math.sin((k - .62) / .38 * math.pi)
def s_proud(c, t, u, d):
    x, y, s = 540, 1320, 800; jx, jy = quake(u, 3, 47)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 880, jx, jy): h = rolling(c, t, u, s, y, x, -4.0 * u - 8, home=92, mood='smug', look=(0, 0), lift=.35); leafy(c, x, y - s * .665 - h, s * .175); owlpost(c, t, x, y, s, h, turn=-1)
    vignette(c, .32)
def s_stillthere(c, t, u, d):
    """The same corner. The street lamp shines through the hole."""
    x, y, s = NEXTTO; q = on(shoes, 16) + .22; tip = 0
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 980):
        room(c, t, .60, .16 * math.sin(u * 2.6), 5, .5, 0, 1); c.save(); holepath33(c, x, y - 2, s); c.clip(); c.rectangle(0, 0, W, FY); fillc(c, rgb('FFE29A'), .80); c.restore(); g = cairo.LinearGradient(0, FY, 0, 1720); g.add_color_stop_rgba(0, 1, .85, .54, .44); g.add_color_stop_rgba(1, 1, .85, .54, 0); poly(c, [(x - s * .55, FY + 4), (x + s * .55, FY + 4), (x + s * .92, 1760), (x - s * .80, 1760)]); c.set_source(g); c.fill()
        [(oval(c, x + k * s * .44, y + 10, 30, 11), fillc(c, mink(.6), .75), line(c, [(x + k * s * .44, y + 12), (x + k * s * .70, 1800)], 14, mink(.6), .45)) for k in (-1, 1)]
        for i in (0, 1): boot29(c, 650 + 78 * i, y + 40 - 8 * (1 - i), 200, .86, 1.0, 1, -1.5 * tip if i == 0 and False else 0, 'ribbon' if i else 'yellow', 1, t)
        torch(c, 888, y + 10, 200, 0, 0, 0, .2, .86); R = random.Random(3); [(c.new_path(), c.arc(R.uniform(60, 760) + 14 * math.sin(t + i), (R.uniform(500, 1500) + 60 * u) % 1500 + 200, R.uniform(3, 7), 0, 7), fillc(c, 'FFE9B8', .5)) for i in range(26)]
        if u > q: v = u - q; yy = min(1236, 760 + 1500 * v * v); rrect_(c, 470, yy, 34, 24, 4, mt('E8E2EE', .8), 6, INK)
    vignette(c, .38)
# ---------------- the lowest place in town ----------------
PIER = (930, 1150)
def s_shore(c, t, u, d):
    """The street is over."""
    v = out_cubic(ramp(u, 0, 1.45)); bx = lerp(-330, 452, v); s = 560
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 520, 1000):
        pier33(c, t, NT, *PIER); carrier(c, 846, PIER[1], 330, t, 0, -1, light=1.0); hb = 5 * abs(math.sin(u * 24)) * (1 - v); bedside33(c, bx, PIER[1], s, t, bx / 40, 0, .96, 1, True, 'scared', (1, 0), hop=hb, flut=1 - v, lift=.3); owl33(c, bx + s * .5, PIER[1] - s * .34 - hb, s * .062, t, .98, 1, 0, 1 + .25 * v)
    card33(c, 4, u - .05); vignette(c, .34)
def s_high(c, t, u, d):
    """Where he is, and where he should be."""
    q = on(shore, 5) - .05; v = ease(ramp(u, q, q + .55)); k = out_back(ramp(u, .02, .22), 1.6)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 860):
        hillfront33(c, t, 'night', .85 + .15 * noise(t * 6)); y0, y1 = 1190, 588
        if v > .02: c.set_dash([30, 20], -t * 90); line(c, [(540, y0 - 30), (540, lerp(y0 - 30, y1, v))], 26, INK); line(c, [(540, y0 - 30), (540, lerp(y0 - 30, y1, v))], 14, SUN); c.set_dash([]); yy = lerp(y0 - 30, y1, v); poly(c, [(540, yy - 44), (500, yy + 16), (580, yy + 16)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, SUN, 10, INK)
        pin33(c, 540, 1236, 118, k); kk = out_back(ramp(u, q + .10, q + .34), 1.8)
        if kk > .03: c.save(); c.translate(778, 520); c.scale(kk, kk); rrect_(c, -176, -50, 352, 100, 18, rgb('2E8A5A'), 9, INK); text(c, 'HIGH GROUND', 0, 19, 52, PAPER); c.restore()
    card33(c, 4, 9); vignette(c, .30)
def s_meets(c, t, u, d):
    """Somebody is standing there. He does not want to know."""
    q = .42; k = ease(ramp(u, q, q + .14)); x, y, s = 250, 1330, 900
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 960):
        P = NT; putsky33(c, 'night', 760); sea33(c, t, P, 760, 1400); rrect_(c, -320, y, 1500, 700, 6, mt('9A745E', .74), 14, mink(.74)); [line(c, [(X, y + 6), (X - 60, H)], 7, mink(.74), .6) for X in range(-280, 1500, 118)]; carrier(c, 1010, y + 10, 830, t, 0, -1, light=1.0, reach=(x + s * .5 + 14, y - s * .30)); bedside33(c, x, y, s, t, 0, 0, 1.0, 1, True, 'scared', (1, -.6), lift=lerp(.5, -1.5, k), feet=False); owl33(c, x + s * .5, y - s * .34, s * .062, t, 1.0, 1, 0, 1.3)
    c.rectangle(0, 0, W, H); fillc(c, rgb('FFD98A'), .07); vignette(c, .36)
def s_feet(c, t, u, d):
    """All he sees."""
    q = on(push, 4) + .02; go = max(0, u - q); w = go * 7.0; st = (max(0, math.sin(w)) * .55, max(0, -math.sin(w)) * .55) if go else (0, 0); jx, jy = quake(u, 14 * lm(u, q, 8), 40)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000, jx, jy):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 400, 0, 1700, ((0, mix(rgb('9A745E'), rgb('FFD98A'), .45)), (.5, mix(rgb('9A745E'), rgb('FFC766'), .20)), (1, mt('6A4C44', .7)))); c.fill(); off = (go * 210) % 140
        for i in range(-2, 14): yy = 380 + 140 * i - off; line(c, [(-200, yy), (W + 200, yy)], 10, INK, .60); [(c.new_path(), c.arc(X, yy + 24, 6, 0, 7), fillc(c, INK, .5)) for X in (150, 540, 930)]
        glow(c, 540, 700, 760, rgb('FFE9A8'), .75); feet33(c, 540, 1010 + 10 * math.sin(w) * (go > 0), 128, 0 if go else t, 1.0, st)
        pillow33(c, 540, 640, 1500, .74); line(c, [(-100, 1640), (1180, 1640)], 150, INK); line(c, [(-100, 1640), (1180, 1640)], 112, mt(BR, .8)); line(c, [(-100, 1612), (1180, 1612)], 20, mt(BRL, .8), .8)
        for k in (-1, 1): c.new_path(); c.arc(540 + k * 392, 1560, 92, 0, 7); fill_stroke(c, mt(EMBER, .84), 20, INK)
    vignette(c, .50)
def pushpair(c, t, p, walk=1.0):
    """The two of them on the long street. p: 0 at the water, 1 at the top."""
    y = lerp(STREET33[0][1], STREET33[1][1] + 26, p); s = lerp(150, 34, p ** .8); bedfront33(c, 540, y - s * .20, s, t, t * 3, 0, .95, lift=-1.4); carrier(c, 540, y + s * .10, s * 1.05, t, walk, 1); glow(c, 540, y - s * .8, s * 3.2, rgb('FFD98A'), .5)
def s_uphill(c, t, u, d):
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1000): hillfront33(c, t, 'night'); pushpair(c, t * 1.6, lerp(.04, .34, u / d))
    card33(c, 4, 9, max(0, u - .55)); vignette(c, .34)
def s_covered(c, t, u, d):
    """What the one with the light sees."""
    q = on(push, 14); x, y, s = 540, 1300, 840; b = 7 * abs(math.sin(u * 5.2)); lf = lerp(-1.45, -.62, ease(ramp(u, q - .15, q + .30))) + (-.85) * ease(ramp(u, q + .62, q + .72)); a = .5 + .5 * ease(ramp(u, 1.6, 2.6))
    with cam(c, 1.03 + .02 * math.sin(u * 2.6), 540, 900, 5 * math.sin(u * 2.6), b):
        upstreet33(c, t, 1.1 * u, 'late' if u > 99 else 'night', 150 + 30 * u); bedfront33(c, x, y, s, t, -u * 3, 0, 1.0, 'scared' if u < q + .62 else 'scared', (0, 0), 0, lf, 1, blink=1); turn = 0 if u < q - .30 else -1 if u < q + .55 else 0; owlpost(c, t, x, y, s, 0, 1, turn=turn, wide=1.28, blink=1 if .55 < u < .63 or 2.0 < u < 2.08 else 0)
        for k in (-1, 1): h = (x + k * s * .33, y - s * .455); P_ = [(x + k * 470, H + 60), (x + k * 392, 1400), h]; line(c, P_, 104, rgb('FFF3C9')); line(c, P_, 88, (.05, .05, .13)); c.new_path(); c.arc(*h, 56, 0, 7); c.set_source_rgb(.05, .05, .13); c.fill_preserve(); c.set_source_rgb(*rgb('FFF3C9')); c.set_line_width(8); c.stroke(); [line(c, [(h[0] - 30 + 20 * i, h[1] - 50), (h[0] - 30 + 20 * i, h[1] - 16)], 6, rgb('FFF3C9')) for i in range(4)]
    g = cairo.RadialGradient(540, 1100, 60, 540, 1100, 1000); g.add_color_stop_rgba(0, 1, .90, .62, .20); g.add_color_stop_rgba(1, 1, .85, .5, 0); c.set_source(g); c.paint(); vignette(c, .42)
# ---------------- morning ----------------
def sitting(u, t, mood='happy', arms=1.0, look=(0, 0), talk=0.0):
    """He sits up in bed, with the pillow still on his head."""
    def f(c, T_, s, lit): r = s * .165; y = T_ - s * .36; e = arms; c.save(); c.rectangle(-2 * s, -4 * s, 4 * s, 4 * s + T_ + s * .06); c.clip(); bust(c, 0, y, r, t, hands=((lerp(-1.3, -2.1, e), lerp(2.6, -1.0, e)), (lerp(1.3, 2.1, e), lerp(2.6, -1.0, e))), bends=(1, -1), pack=False, mood=mood, look=look, talk=talk, halo=False); c.restore(); pillow33(c, 0, y - r * .50, r * 2.7, lit, .4, 0)
    return f
def s_sunrise(c, t, u, d):
    """The sun, and a very good night's sleep."""
    e = ease(ramp(u, .25, .65)) * (1 - ease(ramp(u, 1.45, 1.80))); x, y, s = 540, 1310, 700; up = ramp(u, 0, d)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000): dawntop33(c, t, 'dawn', ramp(u, 0, .3), 720, lerp(700, 610, up), 246); oval(c, x, y, s * .56, 24); fillc(c, (.1, .05, .2), .3); bedfront33(c, x, y, s, t, 0, 0, 1.0, him=False, sit=sitting(u, t, 'happy' if u < 1.5 else 'calm', e, talk=.8 * e * (u < 1.3))); owlpost(c, t, x, y, s, 0, 1, asleep=1 if u < 1.5 else 0, turn=-.4)
    vignette(c, .20, (.3, .15, .1))
def s_gotout(c, t, u, d):
    """From inside: the hole has his shape, and he is in it."""
    k = ease(u / d); w = .5 + .5 * math.sin(u * 13); lit = .80; HX, HY, s = 540, 1236, 800
    with cam(c, lerp(1.0, 1.12, k), 540, 860):
        walls33(c, t, lit, HY - 20, ('8A6A9C', '6A4E84'), '9A7AAC', ('A87A6A', '6A4A56')); c.save(); holepath33(c, HX, HY, s); c.clip(); c.save(); c.translate(540, 900); c.scale(.86, .86); c.translate(-540, -860); dawntop33(c, t, 'dawn', 1.0, 720, 600); bedfront33(c, 540, 1236, 330, t, 0, 0, 1.0, him=False, sit=lambda c_, T_, s_, l_: (c_.save(), c_.rectangle(-2 * s_, -4 * s_, 4 * s_, 4 * s_ + T_ + s_ * .06), c_.clip(), bust(c_, 0, T_ - s_ * .36, s_ * .165, t, hands=((-1.3, 2.6), (1.9 + .35 * math.sin(u * 13), -1.3)), bends=(1, -1), pack=False, mood='happy', halo=False), c_.restore(), pillow33(c_, 0, T_ - s_ * .36 - s_ * .082, s_ * .165 * 2.7, 1, .4, 0))); owlpost(c, t, 540, 1236, 330, 0, 1, asleep=1); c.restore(); c.restore()
        holepath33(c, HX, HY, s); c.set_source_rgb(*mink(lit)); c.set_line_width(36); c.stroke(); holepath33(c, HX, HY, s); c.set_source_rgb(*mt('F4F1EA', .95)); c.set_line_width(18); c.stroke(); cracks33(c, HX, HY, s, lit, 5, 1.1); g = cairo.LinearGradient(0, HY, 0, 1800); g.add_color_stop_rgba(0, 1, .88, .60, .55); g.add_color_stop_rgba(1, 1, .88, .60, 0); poly(c, [(HX - s * .5, HY + 4), (HX + s * .5, HY + 4), (HX + s * .78, 1850), (HX - s * .78, 1850)]); c.set_source(g); c.fill(); lamp33(c, 900, 0, 330, .03, lit)
        [boot29(c, 150 + 84 * i, 1690 - 8 * (1 - i), 230, .82, 1.0, 1, 0, 'ribbon' if i else 'yellow', 1, t) for i in (0, 1)]; torch(c, 880, 1650, 220, 0, 0, 0, .2, .82)
    vignette(c, .34, (.12, .05, .10))
def s_tophill(c, t, u, d):
    """The same map, the other way round."""
    z = lerp(2.5, 1.0, ease(ramp(u, .0, 1.0))); k = out_back(ramp(u, .55, .80), 1.6)
    with cam(c, z, 540, lerp(600, 860, 0), 0, lerp(230, 0, ease(ramp(u, 0, 1.0)))): hillfront33(c, t, 'dawn', 1); rrect_(c, 474, 556, 236, 24, 8, rgb(TOD33['dawn']['walk'][0]), 5, INK); home33(c, 540, 560, 104, .94, 0, 0); bedfront33(c, 646, 562, 74, t, 0, 0, 1.0, him=False, sit=sitting(u, t, 'happy', 0)); pin33(c, 646, 508, 104, k, 'YOU', 1, 1.0)
    vignette(c, .22, (.3, .15, .1))
def s_tied(c, t, u, d):
    """Somebody has been here."""
    q = on(tied, 9); X, y, r = 400, 1244, 178; lit = 1.0; ink = INK; sw = .05 * math.sin(u * 3); P = TOD33['dawn']
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 460, 1060):
        putsky33(c, 'dawn', 760); sea33(c, t, P, 760, 1200); c.rectangle(-300, 1010, W + 600, H); lgrad(c, 0, 1010, 0, H, ((0, P['walk'][0]), (1, P['walk'][1]))); c.fill(); line(c, [(-300, 1010), (1400, 1010)], 12, ink); [line(c, [(540 + (x - 540) * .62, 1016), (540 + (x - 540) * 1.7, H)], 6, ink, .25) for x in range(-300, 1500, 260)]; [print33(c, 620 + 118 * i, 1390 - 40 * i + 34 * (i % 2), 62 - 5 * i, 1.25, 1 if i % 2 else -1, .42) for i in range(5)]
        patch33_rect(c, X - 900, y - 780, 1090, 250, lit); line(c, [(X - 900, y - 490), (X + 180, y - 490)], 108, ink); line(c, [(X - 900, y - 490), (X + 180, y - 490)], 74, mt(BR, lit)); line(c, [(X - 900, y - 508), (X + 180, y - 508)], 14, mt(BRL, lit), .8); ribbonwheel33(c, X, y, r, t, lit)
        k = ease(ramp(u, .05, .40)); hx, hy = 846 + 10 * math.sin(u * 3), lerp(300, 770, k); B_ = [(470, 410), (640, 352), (800, 400), (hx - 4, lerp(300, 600, k))]
        for w_, col in ((236, INK), (202, TEAL)): c.set_line_join(cairo.LINE_JOIN_ROUND); line(c, B_, w_, col)
        line(c, [(X - 900, y - 780), (X + 150, y - 780)], 12, ink); patch33_rect(c, X - 900, y - 940, 1060, 420, lit); line(c, [(X + 196, y - 400), (X + 196, 440)], 98, ink); line(c, [(X + 196, y - 400), (X + 196, 440)], 68, mt(BR, lit)); line(c, [(X + 182, y - 400), (X + 182, 440)], 13, mt(BRL, lit), .8); knob33(c, X + 196, 424, 62, lit); line(c, [(X - 900, y - 490), (X + 150, y - 490)], 108, ink); line(c, [(X - 900, y - 490), (X + 150, y - 490)], 74, mt(BR, lit)); line(c, [(X - 900, y - 508), (X + 150, y - 508)], 14, mt(BRL, lit), .8)
        c.save(); c.translate(hx, hy); c.rotate(math.pi + .10 + sw); rr(c, -78, -170, 156, 60, 28) if False else None; head(c, 0, 0, 128, mood='calm', look=(.9, -.9) if u < q + .3 else (.2, 0), halo=False, blink=1 if q + .20 < u < q + .28 else 0); c.restore()
    vignette(c, .22, (.3, .15, .1))
DAY = TOD33['day']; BX, BY, BS = 600, 1310, 700
def seller(c, x, y, s, t, **k): r = folk26(c, x, y, s, SELLER33, shirt='F4F1EA', lit=1.0, **k); sh = r['shoulder']; rr(c, x - s * .066, sh[1] + s * .10, s * .132, s * .27, s * .02); fill_stroke(c, rgb('5A3AA8'), s * .018, INK); line(c, [(x - s * .05, sh[1] + s * .11), (x - s * .035, sh[1] + s * .02)], s * .018, rgb('5A3AA8')); line(c, [(x + s * .05, sh[1] + s * .11), (x + s * .035, sh[1] + s * .02)], s * .018, rgb('5A3AA8')); return r
def shop(c, t, beds=True): store33(c, t, DAY); (bedside33(c, -120, 1236, 560, t, lit=1, him=False, feet=False, face=1, tag='$120', hump=.35), bedside33(c, 1230, 1236, 560, t, lit=1, him=False, feet=False, face=-1, tag='$150', hump=.35)) if beds else None
def s_store(c, t, u, d):
    """A price tag, and another one."""
    q = on(store, 6); z = lerp(2.0, 1.0, ease(ramp(u, .05, .85))); k = out_back(ramp(u, q - .04, q + .18), 2)
    with cam(c, z, lerp(BX + 210, 540, ease(ramp(u, .05, .85))), lerp(1130, 900, ease(ramp(u, .05, .85))), lerp(-280, 0, ease(ramp(u, .05, .85))), lerp(-180, 0, ease(ramp(u, .05, .85)))):
        shop(c, t); a = ease(ramp(u, .55, q)); seller(c, lerp(1160, 1006, a), 1330, 560, t, hands=((-.13, .22), (lerp(.13, -.10, a), lerp(.25, .16, a))), facing=-1, feet=((-.07, 0), (.07, 0)) if a >= 1 else ((-.09 * math.cos(u * 14), 0), (.09 * math.cos(u * 14), 0)), mood='happy'); oval(c, BX, BY, BS * .52, 20); fillc(c, (.1, .05, .2), .22); bedside33(c, BX, BY, BS, t, 0, 0, 1.0, 1, True, 'calm' if u < q else 'shock', (0, 0) if u < q - .2 else (1, .3), ribbon=1, tag='$99' if u > q - .04 else None, lift=.35); owl33(c, BX + BS * .5, BY - BS * .34, BS * .062, t, 1.0, 0 if u < q else -1, asleep=1 if u < q else 0)
        if u > q - .04: soundword(c, 'KA-CHING', 700, 760, 84, SUN, u - q, .9, 40, -40, -.06)
        saleboard33(c, 190, 1800, 350)
    vignette(c, .16)
def bounce_(u, q):
    """How high she is above the bed (in pixels), and how deep the bed gives in."""
    if u < q: return 0, 1.0 * lm(u, q - .74, 5)
    v = u - q; T_ = .30; n = int(v / T_)
    if n > 2: return 0, .5 * math.exp(-(v - .9) * 6)
    p = v / T_ - n; h = (96, 66, 30)[n]; return h * 4 * p * (1 - p), (1.0, .8, .5)[n] * math.exp(-p * 9)
def ladyscene(c, t, u, q, talk=0.0, look=(0, 0), arm=None, sitk=1.0, mood='happy', him='calm', hlook=(-1, -.2), tag='$99', owlturn=-1):
    h, sq = bounce_(u, q); h2, _ = bounce_(u - .11, q); shop(c, t, False); oval(c, BX, BY, BS * .52, 20); fillc(c, (.1, .05, .2), .22); j = h2 * 1.25; bedside33(c, BX, BY, BS, t, 0, 0, 1.0, 1, True, 'shock' if j > 6 else him, hlook, ribbon=1, tag=tag, lift=.35, jump=j); owl33(c, BX + BS * .5, BY - BS * .34 - j * .5, BS * .062, t, 1.0, owlturn, 0, 1.15, min(1, j / 50))
    lx, ly = 440, BY - BS * .245 + 22 * sq; lady33(c, lx, lerp(ly - 330, ly, sitk) - h, 660, t, 1.0, talk, look, mood, arm, u * 5 + h * .05, sq)
def s_lady(c, t, u, d):
    """She tries it."""
    qs, qb = on(store, 9) + .06, on(store, 12) + .06; k = clamp((u - qs + .20) / .20); sit = k * k; kx = ease(ramp(u, 0, qs - .16))
    with cam(c, lerp(1.10, 1.16, ease(u / d)), 560, 1080, 0, -6 * lm(u, qs, 9)):
        if u < qs - .20: shop(c, t, False); oval(c, BX, BY, BS * .52, 20); fillc(c, (.1, .05, .2), .22); bedside33(c, BX, BY, BS, t, 0, 0, 1.0, 1, True, 'calm', (-1, -.3), ribbon=1, tag='$99', lift=.35); owl33(c, BX + BS * .5, BY - BS * .34, BS * .062, t, 1.0, -1); X = lerp(-60, 400, kx); folk26(c, X, 1420, 700, LADY33, feet=((-.09 * math.cos(u * 15), 0), (.09 * math.cos(u * 15), 0)), shirt='8E63C8', pants='6A4498', lit=1.0, mood='happy')
        else: ladyscene(c, t, u, qb, sitk=sit, him='shock' if u < qs + .3 else 'calm')
        for a, s_ in ((qs, 'FLOP'), (qb + .30, 'BOING'), (qb + .60, 'BOING')): soundword(c, s_, 330 if s_ == 'BOING' and a < qb + .4 else 620, 690, 88, PAPER if s_ == 'FLOP' else SUN, u - a, .7, 0, -60, -.08)
    vignette(c, .16)
def s_buy(c, t, u, d):
    q0, q1 = on(lady, 0), on(lady, 2) + .30; a = ease(ramp(u, q0 + .15, q0 + .40))
    with cam(c, lerp(1.42, 1.50, ease(u / d)), 470, 960, 70, 60): ladyscene(c, t, u, 99, talk_(u, q0, q1), (.2, 0), (lerp(.06, .16, a), lerp(-.09, .02, a)))
    vignette(c, .18)
def s_included(c, t, u, d):
    """Three faces."""
    q0, q1 = on(lady, 3), on(lady, 5) + .62; k = out_cubic(ramp(u, 0, .22)); lk = (-1, -.6) if u < q1 - .1 else (1, -.6) if u < q1 + .22 else (0, 0)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900):
        store33(c, t, DAY); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, 'FFF6E0', .16); x, y, s = 540, 1330, 820; bedfront33(c, x, y, s, t, 0, 0, 1.0, 'calm', lk, 0, .35, 1, ribbon=1, tag='$99'); owlpost(c, t, x, y, s, 0, 1, turn=-1 if u < q1 else 0)
        X = lerp(-190, 196, k); path(c, ('M', X - 420, 1560), ('C', X - 400, 1100, X - 250, 860, X - 60, 720), ('L', X + 66, 760), ('C', X + 40, 950, X - 30, 1180, X - 60, 1560), 'Z'); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, rgb('8E63C8'), 16, INK); c.save(); c.translate(X - 6, 756); c.rotate(.24); rr(c, -96, -30, 192, 66, 32); fill_stroke(c, rgb('FFC93A'), 14, INK); c.restore(); c.save(); c.translate(X, 640); c.rotate(.20); face26(c, 0, 0, 122, LADY33, talk=talk_(u, q0, q1), look=(1, .8), mood='calm'); c.restore(); sh = lm(u, q1 + .05, 3) * math.sin((u - q1) * 9) * .10
        X = lerp(1270, 900, k); path(c, ('M', X + 420, 1560), ('C', X + 400, 1100, X + 250, 840, X + 60, 700), ('L', X - 66, 740), ('C', X - 40, 930, X + 30, 1180, X + 60, 1560), 'Z'); fill_stroke(c, rgb('F4F1EA'), 16, INK); path(c, ('M', X + 300, 1560), ('C', X + 280, 1200, X + 190, 1000, X + 110, 900), ('L', X - 6, 930), ('C', X + 10, 1100, X + 50, 1300, X + 70, 1560), 'Z'); fill_stroke(c, rgb('5A3AA8'), 14, INK); c.save(); c.translate(X, 620); c.rotate(-.20 + sh); face26(c, 0, 0, 118, SELLER33, look=(-1, .8), mood='calm' if u < q1 else 'worry'); c.restore()
        X = lerp(-190, 196, k); A = [(X - 96, 990), (X + 20, 1150), (X + 196, 1010 + 8 * math.sin(u * 9))]; line(c, A, 92, INK); line(c, A, 58, rgb('8E63C8')); c.new_path(); c.arc(*A[2], 42, 0, 7); fill_stroke(c, rgb(SKIN33(LADY33)), 13, INK); line(c, [(A[2][0] + 22, A[2][1] - 14), (A[2][0] + 82, A[2][1] - 34)], 34, INK); line(c, [(A[2][0] + 22, A[2][1] - 14), (A[2][0] + 80, A[2][1] - 33)], 14, rgb(SKIN33(LADY33))); X = lerp(1270, 900, k); A = [(X + 110, 980), (X + 40, 1190), (X - 8, 1080 - 14 * lm(u, q1, 4))]; line(c, A, 88, INK); line(c, A, 54, rgb('F4F1EA')); c.new_path(); c.arc(*A[2], 40, 0, 7); fill_stroke(c, rgb(SKIN33(SELLER33)), 13, INK)
    vignette(c, .18)
def s_norule(c, t, u, d):
    """He looks it up."""
    q = on(rule, 2); qq = on(rule, 5); k = out_back(ramp(u, 0, .22), 1.2); hi = 3 if u < q - .1 else 4 if u < q + .25 else None
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 1080):
        store33(c, t, DAY); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, 'FFF6E0', .30); leaflet33(c, 540, lerp(2300, 796, k), 716, t, (9, 9, -9, 9, 9), hi, max(0, u - qq) if u > qq else 0.0, 0, .25)
        if u > q + .25: hh = 716 * 1.26; Y = lerp(2300, 796, k) - hh / 2 + 716 * .24 + (hh - 716 * .30) / 6 * 5.55; rr(c, 540 - 344, Y - 58, 688, 116, 22); c.set_source_rgba(*rgb('F0283C'), .9); c.set_line_width(11); c.set_dash([30, 18], -t * 50); c.stroke(); c.set_dash([])
    vignette(c, .18)
def s_herhill(c, t, u, d):
    """Up, and up."""
    K_ = -.46; a = math.atan(K_)
    with cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 1000):
        P, Y = slope33(c, t, 'day', K_, 1030, 330 * u + 60, None, 4, 1280); grade33(c, 1130 - 330 * u, Y(1130 - 330 * u) + 60, 180); X = lerp(420, 600, u / d); b = 5 * abs(math.sin(u * 22)); c.save(); c.translate(X, Y(X) + 330 - b); c.rotate(a); truck33(c, 0, 0, 800, t, 1.0, lambda c_, x, y, s: (bedside33(c_, x, y, s, t, 0, 0, 1.0, 1, True, 'scared', (-1, 0), lift=.35, tag='SOLD'), owl33(c_, x + s * .5, y - s * .34, s * .062, t, 1.0, -1, 0, 1.25)), u * 9); face26(c, 800 * .322, -800 * .356, 800 * .046, LADY33, mood='happy', look=(1, 0)); c.restore()
        [(c.new_path(), c.arc(X - 430 - 60 * j - 80 * ((u * 1.6 + j * .33) % 1), Y(X - 430) + 250 + 26 * j - 60 * ((u * 1.6 + j * .33) % 1), 20 + 26 * ((u * 1.6 + j * .33) % 1), 0, 7), fillc(c, (1, 1, 1), .7 * (1 - (u * 1.6 + j * .33) % 1))) for j in range(3)]
    vignette(c, .16)
def s_end(c, t, u, d):
    """The next night, 3:13 AM. The cat likes the ribbon."""
    q = on(end, 9); q2 = q + .62; lit = .74; s = 1900; bx, by = -30, 1262; sw = .30 * ease(ramp(u, q2 + .05, d)) * math.sin((u - q2) * 7.5) if u > q2 else 0; go = ease(ramp(u, q2, q2 + .14)) * .34 + ease(ramp(u, q2 + .36, q2 + .52)) * .42; ph = go; a = 5 * ramp(u, q2 + .1, d); qx, qy = quake(u, a); lk = (-1, -.3) if u < q - .05 else (1, .3) if u < q + .34 else (0, 0) if u < q2 else (-1, -.3)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 560, 1040, qx, qy):
        herroom33(c, t, lit, sw); k = ease(ramp(u, .02, .30)); bedside33(c, bx + go * 110, by, s, t, ph * 1.3, 0, .96, 1, False, feet=False); hx, hy = 520 + go * 110, lerp(760, 1010, k)
        for dx in (-118, 128): line(c, [(hx + dx * .8, 850), (hx + dx, 930)], 76, INK); line(c, [(hx + dx * .8, 850), (hx + dx, 930)], 50, TEAL); c.new_path(); c.arc(hx + dx, 934, 40, 0, 7); fill_stroke(c, EMBER, 12, INK)
        c.save(); c.rectangle(-200, 868, 2000, 900); c.clip(); c.save(); c.translate(hx, hy); c.rotate(math.pi - .06); head(c, 0, 0, 116, mood='calm' if u < q else 'shock', look=lk, halo=False, blink=1 if .55 < u < .62 else 0); c.restore(); c.restore(); X, Y_, S_ = 170, 1300, 330; cat_sit(c, X, Y_, S_, t, .95, 1.0, look=(.9, -.2) if u > q2 else (.3, 0), smug=.4, ear=.6 if u > q2 else 0); bow(c, X, Y_ - S_ * .47, S_ * .52, t, .2, 1.0, INK)
        owl33(c, bx + go * 110 + s * .5, by - s * .34, s * .040, t, .95, (-1 if u < q2 else 1), 1 if .9 < u < .97 else 0, 1.2)
    if u > q2: soundword(c, 'EEK', 900, 1040, 96, SUN, u - q2, .8, 30, -40, -.1)
    vignette(c, .38)

SHOTS = [(0, s_quake), (hook.at(6) - .07, s_donot), (why.t0 - .06, s_facedown), (why.at(8) - .06, s_glass), (wheel.t0 - .08, s_question), (wheel.at(2) - .10, s_wheel), (title.t0 - .42, s_title), (out.t0 - .06, s_rule), (out.at(8) - .06, s_outside), (out.at(17) - .42, s_sofar), (drive.t0 - .06, s_drive), (drive.at(8) - .12, s_itsabed), (seat.t0 - .08, s_theater), (seat.at(7) - .08, s_everybody), (shoes.t0 - .06, s_shoes), (shoes.at(11) - .06, s_proud), (shoes.at(14) - .12, s_stillthere), (shore.t0 - .32, s_shore), (shore.at(3) - .06, s_high), (shore.t1 + .14, s_meets), (push.t0 - .08, s_feet), (push.at(5) - .15, s_uphill), (push.at(8) - .08, s_covered), (sun.t0 - .20, s_sunrise), (sun.at(7) - .06, s_gotout), (tied.t0 - .06, s_tophill), (tied.at(7) - .08, s_tied), (store.t0 - .06, s_store), (store.at(7) - .08, s_lady), (lady.t0 - .06, s_buy), (lady.at(3) - .16, s_included), (rule.t0 - .06, s_norule), (end.t0 - .20, s_herhill), (end.at(5) - .08, s_end)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]
NOCLOCK = {'s_title'}; GOLDFACE = {'s_sunrise', 's_gotout', 's_tophill', 's_tied', 's_store', 's_lady', 's_buy', 's_included', 's_norule', 's_herhill'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 1.0 if nm in GOLDFACE else 0.0; u = t - STARTS[i]
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: a = {'s_quake': 7, 's_donot': 4, 's_facedown': 3}.get(nm, 0); dx, dy = quake(t, a); c.save(); c.translate(dx, dy); night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sunrise' else 0); c.restore()
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep33_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
