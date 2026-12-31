"""Episode 53. "Upside down in a tree well", and he makes the wrong choice. Two boots stick out of the snow next to a fir, and everybody skis past and says hi, because that is only Gary, the dummy of the ski patrol. On the last run he does the same, and hears three whistles, and likes them. At the bottom Gary sits on a sled in front of the dark hut. One minute down, eleven back up, and then he does all of it right.
For people who watch twice: Gary has a red bow on his left boot and red trousers, and he never moves. The boots in the evening have no bow, the trousers are dark, and one of them moves. The woman from the ski patrol has her whistle around her neck when one meets her for the first time. The bow is from the barefoot one: he had been there before everybody else and is the only one who looked. Below the snow somebody sleeps through all of it.
python3 ep53.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_gary import *
from assets_poles import pencil26
from follow import night_tag, follow_button

NIGHT = 53
PLAN = [('hook', .10, .08), ('gary', .10, .16), ('title', .10, .18), ('sixty', .14, .28), ('last', .16, .14), ('hut', .14, .36), ('who', .20, 1.26), ('cost', .10, .16), ('well', .14, .18), ('three', .14, .26), ('help', .14, .18), ('dig', .12, .34), ('inside', .16, 1.42), ('not', .12, .68), ('sled', .14, .50), ('list', .14, .96), ('morn', .14, .18), ('sign', .10, .30), ('end', .30, 1.62)]
L, TOTAL = timeline('ep53', PLAN); TOTAL = round(TOTAL * 30) / 30
SAY.update(patrol=rgb('FFB3A0'), soft=SUN)
CH = caption_chunks(L)
hook, gary, title, sixty, last, hut, who, cost, well, three, help_, dig, inside, not_, sled, list_, morn, sign, end = [L[k] for k, _, _ in PLAN]
CH = [ch for ch in CH if ch['key'] != 'title']
M0, M1 = 958, 1904      # 3:58 PM to 7:44 AM, sunrise in the Cascades on January 20
CLOCK = clock([(0, 958), (sixty.t0, 960), (last.t0 - .2, 964), (last.t0 - .1, 1006), (hut.t0 - .1, 1007), (cost.at(5) - .1, 1007), (cost.t1 + .1, 1018), (help_.t0, 1018), (dig.t0, 1019), (dig.t1, 1023), (sled.t0 - .15, 1023), (sled.t0 - .14, 1004), (list_.t0 - .15, 1004), (list_.t0 - .14, 1152), (morn.t0 - .15, 1153), (morn.t0 - .14, 1904), (TOTAL, 1904)])
START = {}; _now = ['']
WH = [last.t0 + 3.98 + .42 * i for i in range(3)]      # three whistles, from near
WF = [who.t1 + .14 + .40 * i for i in range(3)]      # from far away
WE = [end.t1 + .36 + .42 * i for i in range(3)]      # and once more
def on(l, i): return l.at(i) - START[_now[0]]
def rel(x): return x - START[_now[0]]
def hit(u, a, k=14, f=46): return math.exp(-(u - a) * k) * math.cos((u - a) * f) if u >= a else 0.0
def pop(u, a, d=.20, k=1.8): return max(0.0, out_back(ramp(u, a, a + d), k)) if u > a else 0.0
def push(c, u, d, z0, z1, x=540, y=800, sx=540, sy=800, rot=0): return view(c, lerp(z0, z1, ease(u / max(.01, d))), x, y, sx, sy, rot)
def blink_(t, p=3.1, o=0.0): return 1.0 if ((t + o) % p) < .10 else 0.0
def glit53(c, t, n=26, y0=1130, y1=1900, seed=4, a=.9):
    R = random.Random(seed)
    for i in range(n): x, y, p = R.uniform(-60, 1140), R.uniform(y0, y1), R.uniform(0, 6); k = max(0, math.sin(t * 2.6 + p)) ** 6; flake53(c, x, y, 5 + 13 * k, a * k, p, lw=.26) if k > .05 else None
# ---------------- in the afternoon ----------------
def s_boots53(c, t, u, d):
    """Two boots, and somebody who lives here."""
    q = ramp(u, .12, .58); e = out_cubic(q); h = ramp(u, 1.24, 1.44); X, Y = lerp(120, 404, e), lerp(430, 742, e) - 60 * math.sin(math.pi * q)
    with push(c, u, d, 1.42, 1.24, 545, 905, 540, 850 + 5 * hit(u, .58, 12, 40)): place53(c, t, 'day', sign=False); glit53(c, t); jay53(c, X + 74 * h, Y - 30 * math.sin(math.pi * h) - 3 * h, 128, t, (.6 if u > 1.0 else 0, 0), 1 if q < 1 else 0, 1, 1.0, .5 * (math.sin((u - 1.6) * 24) > 0) * (1.6 < u < 2.0)); puff53(c, 404, 742, u - .56, 60, 8, 3, .4)
def s_past53(c, t, u, d):
    """And everybody."""
    J = sum(hit(u, .20 + .42 * i, 9, 40) for i in range(4)) * 6
    with push(c, u, d, 1.24, 1.16, 545, 905, 540, 850 + J): place53(c, t, 'day', sign=False); f = ramp(u, .10, .70); jay53(c, lerp(478, 60, f), 739 - 620 * f ** 1.2, 128, t, (0, 0), 1 if u > .10 else 0, -1 if u > .10 else 1) if f < 1 else None
    for i, (k, s, y) in enumerate((('dad', 1160, 1440), ('board', 1080, 1380), ('gran', 1240, 1480), ('race', 1200, 1400))):
        v = (u - .02 - .42 * i) / .60
        if 0 < v < 1: x = lerp(-620, 1700, v); [line(c, [(x - 420 - 90 * j, y - 180 - 190 * j), (x - 900 - 60 * j, y - 176 - 190 * j)], 13, (1, 1, 1), .7) for j in range(4)]; skier53(c, x, y, s, t, k, 1.0, 1.0, look=(-.5, .2), ph=i)
def s_sign53(c, t, u, d):
    a = on(gary, 3); q = ease(ramp(u, .02, .46)); z = lerp(1.16, 1.86, q) + .05 * u
    with view(c, z, lerp(400, -52, q), lerp(905, 880, q), 540, 850): place53(c, t, 'day'); glit53(c, t); f = ramp(u, .34, .72); e = out_cubic(f); jay53(c, lerp(130, -10, e), lerp(420, 700, e), 92, t, (-.5, .3), 1 if f < 1 else 0, -1, 1.0, .6 * (1.12 < u < 1.24 or 1.32 < u < 1.44))
def s_dummy53(c, t, u, d):
    """What is on the other end of the boots."""
    a = on(gary, 6) - .04; k = pop(u, a, .22, 2.2)
    with push(c, u, d, 1.0, 1.30, 450, 900, 520, 850): cut53(c, t, 'day', 'gary')
    plate53(c, 770, 470, 'DUMMY', k, 'FFD24A', INK, 118, .06 + .05 * hit(u, a, 8, 30))
def s_practice53(c, t, u, d):
    """One meets her here, for two and a half seconds, and nobody pays attention."""
    a = on(gary, 10); b = on(gary, 16) - .05; P_ = (on(gary, 9) - .02, on(gary, 10) + .16, on(gary, 13)); p = sum(16 * hit(u, z, 11, 34) for z in P_); r = 30 * sum(math.exp(-((u - z + .14) / .06) ** 2) for z in P_)
    with push(c, u, d, 1.0, 1.10, 300, 860, 520, 830):
        slope53(c, t, 'day'); fir53(c, 850, 1090, 1240, 'day', 1); boots53(c, 500, 1120 + p * .4, 250, t, 1.0, 1.0); pfull53(c, 170, 1204, 830, t, 1.0, hands=((-.20, .10), (.285, .155 + (p - r) / 830)), mood='smile', look=(.7, .3) if u < b - .25 else (.1, .1), blink=blink_(t, 1.7, .3), lean=.04); drift53(c, 1130, 'day', x0=-420, x1=1560, bump=(500, 50, 160)); tracks53(c, 'day'); shovel18(c, -8, 850, 480, .03, 1.0, 0, 'day'); [puff53(c, 420, 736, u - z, 70, 7, 3, .35) for z in P_]
    plate53(c, 760, 440, "PRACTICE!", pop(u, b, .22, 2.2), 'FFF8E8', INK, 84, -.04)
def s_title53(c, t, u, d):
    with push(c, u, d, 1.10, 1.02, 470, 1000, 540, 1010): place53(c, t, 'day'); glit53(c, t)
    c.set_source_rgba(.05, .08, .28, .30 * ramp(u, 0, .2)); c.paint(); title_words(c, u - .02, 604)
SK53 = (('dino', 620, 1250, .02), ('banana', 540, 1235, .52), ('gran', 590, 1260, 1.02), ('board', 540, 1240, 1.52), ('pink', 640, 1262, 2.02), ('dad', 540, 1240, 2.52))
def s_count53(c, t, u, d):
    n = 57 + sum(1 for q in SK53 if u > q[3] + .52)
    with push(c, u, d, 1.0, 1.05, 380, 960, 540, 900): place53(c, t, 'day'); glit53(c, t, 16)
    for i, (k, s, y, a) in enumerate(SK53):
        v = (u - a) / 1.05
        if 0 < v < 1: x = lerp(-420, 1520, v); hx, hy, r = skier53(c, x, y, s, t, k, 1.0, 1.0, look=(-.2, .2), ph=i * 2, talk=.5 + .5 * math.sin(u * 30) if .2 < v < .7 else 0); hi53(c, clamp(hx - 70, 210, 870), max(566, hy - r * 2.1 - 66), k=pop(u, a + .16, .14), tail=(clamp(hx - clamp(hx - 70, 210, 870), -150, 150), 116), size=70)
    chip53(c, 540, 416, 'WENT PAST', n, pop(u, .06), size=62, w=620)
def s_nobody53(c, t, u, d):
    a = on(sixty, 9) - .05
    with push(c, u, d, 1.0, 1.12, 420, 960, 540, 900): place53(c, t, 'day', tracks=34); glit53(c, t)
    chip53(c, 540, 416, 'WENT PAST', 63, 1, size=62, w=620); chip53(c, 540, 548, 'STOPPED', 0, pop(u, a) * (1 + .05 * hit(u, a + .2, 6, 24)), 'FF8A7A', size=62, w=620)
# ---------------- the last run ----------------
def rush53(c, t, tod, v=1500, n=9):
    """The slope from beside him, while he goes."""
    slope53(c, t, tod, dx=60 * math.sin(t * .4), lift=False); T = TOD53[tod]
    for i, (s, y) in enumerate(((760, 1120), (600, 1090), (900, 1150))): x = 1700 - ((t * v * .62 + i * 830) % 2490); fir53(c, x, y, s, tod, 1)
    drift53(c, 1150, tod, amp=14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): y = 1206 + 66 * i; x = 1500 - ((t * v * (1 + .10 * i) + i * 377) % 2700); line(c, [(x, y), (x + 220 + 30 * i, y - 4)], 7 + i, (1, 1, 1), .55 * (.5 + .5 * T['lit']))
def s_lastrun53(c, t, u, d):
    with push(c, u, d, 1.04, 1.10, 540, 900, 540, 900, .10): rush53(c, t, 'dusk'); him53(c, 500, 1206, 860, t, .95, hands=((-.36, -.04), (.34, .02 + .02 * math.sin(t * 8))), mood='happy', tilt=.04 * math.sin(t * 3))
def s_wave53(c, t, u, d):
    """No bow."""
    a = on(last, 5); x = lerp(-460, 1500, u / d); s = 660
    with push(c, u, d, 1.0, 1.03, 330, 960, 540, 900): place53(c, t, 'dusk', 0, '2A3158', .4)
    him53(c, x, 1262, s, t, .95, hands=((-.22, -.30 + .05 * math.sin(t * 16)), (.30, .06)), mood='happy', look=(.5, .2)); hi53(c, clamp(x + 60, 260, 820), 520, k=pop(u, a - .06, .14), tail=(clamp(x + 70 - clamp(x + 60, 260, 820), -150, 150), 120), size=74)
def wig53(t): return sum(math.exp(-((t - w - .12) / .13) ** 2) for w in WH)
def s_whistle53(c, t, u, d):
    """He does that very well."""
    with push(c, u, d, 1.46, 1.66, 470, 905, 540, 850): place53(c, t, 'dusk', 0, '2A3158', .25 + 1.6 * wig53(t), lift=False)
    for i, w in enumerate(WH):
        v = t - w; X, Y = 560, 1180; [(c.new_path(), c.arc(X, Y, 90 + 420 * (v - .10 * j), math.pi * 1.08, math.pi * 1.92), c.set_source_rgba(*rgb('FFE27A'), max(0, .85 - (v - .1 * j) * 1.5)), c.set_line_width(15), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for j in range(3) if 0 < v - .1 * j < .56]
        soundword(c, 'FWEE!', (250, 560, 820)[i], (560, 470, 560)[i], 118, rgb('FFE27A'), v, 1.25 - .25 * i, 0, -46, (-.14, 0, .14)[i])
def s_touch53(c, t, u, d):
    q = pop(u, .06, .24, 1.6)
    with push(c, u, d, 1.0, 1.05, 540, 860, 540, 860, .05): rush53(c, t, 'dusk', 1300); bust(c, 470, 800, 212, t, hands=((-1.35, 2.9), (lerp(1.2, 1.86, q), lerp(2.6, 1.22, q))), bends=(1, 1), mood='happy', look=(.4, .1), tilt=.06 + .02 * math.sin(t * 6))
    for i in range(16): R = random.Random(i); x = 1200 - ((t * 1900 * R.uniform(.7, 1.2) + R.uniform(0, 1400)) % 1400); y = R.uniform(330, 1500); line(c, [(x, y), (x + 60, y - 8)], 8, (1, 1, 1), .7)
# ---------------- at the bottom ----------------
def dark53(c, a, fn, col='1B1C4E'):
    """Only the outline of something."""
    c.push_group(); fn(c); g = c.pop_group(); c.save(); c.set_source_rgba(*rgb(col), a); c.mask(g); c.restore()
def s_hut53(c, t, u, d):
    x = lerp(-300, 196, out_cubic(ramp(u, .10, .72))); st = ramp(u, .66, .80)
    with push(c, u, d, 1.0, 1.08, 580, 900, 560, 880):
        slope53(c, t, 'dusk', lift=False); [fir53(c, X, 1060, s, 'dusk', 1) for X, s in ((60, 560), (1060, 640))]; hut53(c, 560, 1080, 800, t, 'dusk'); drift53(c, 1100, 'dusk', amp=10); dark53(c, .92, lambda c: garysled53(c, 690, 1250, 460, t, 1.0)); him53(c, x, 1286, 420, t, .92, hands=((-.22, .04), (.24, .06)), lean=lerp(.30, .02, st), crouch=lerp(.42, .05, st), spray=1 - st, mood='happy' if u < .8 else 'calm', look=(.7, -.2)); puff53(c, x + 120, 1290, u - .56, 260, 20, 3)
def s_gary53(c, t, u, d):
    """From the bow to the buttons."""
    b = on(hut, 16); q = ease(ramp(u, b - .92, b - .08)); z = lerp(2.25, 1.42, q) + .10 * max(0, u - b); x, y = lerp(452, 512, q), lerp(1230, 880, q)
    with view(c, z, x, y, 540 + 9 * hit(u, b, 10, 40), 830): slope53(c, t, 'dusk', lift=False); hut53(c, 560, 1080, 1160, t, 'dusk'); drift53(c, 1120, 'dusk', amp=10); garysled53(c, 545, 1300, 760, t, .86, tilt=.05 + .02 * hit(u, b, 7, 20))
def s_who53(c, t, u, d):
    """He looks at Gary. Gary looks the way Gary looks."""
    a = on(who, 4) - .05; q = ease(ramp(u, a, a + .16)); J = 8 * hit(u, a, 12, 44)
    with push(c, u, d, 1.0, 1.12, 640, 830, 600, 830):
        slope53(c, t, 'dusk', lift=False); hut53(c, 330, 1160, 1300, t, 'dusk'); c.set_source_rgba(.06, .05, .25, .34); c.paint(); gary53(c, 150, 1390, 980, t, .80, .04, 1, 1); bust(c, 690 + J, 800, 218, t, hands=(None, None), mood='calm' if u < a else 'scared', look=(lerp(-.95, .75, q), lerp(.15, -.85, q)), tilt=lerp(-.06, .08, q), blink=1.0 if a - .12 < u < a else 0)
def s_far53(c, t, u, d):
    """Up there. Three times."""
    v = t - WF[0]
    with push(c, u, d, 1.04, 1.24, 690, 640, 620, 700): climb53(c, t, .30, None, 0, 1, whistle=0)
    for i, w in enumerate(WF): q = t - w; X, Y = 716, 640; [(c.new_path(), c.arc(X, Y, 30 + 230 * (q - .09 * j), math.pi * .86, math.pi * 1.62), c.set_source_rgba(*rgb('FFE27A'), max(0, .95 - (q - .09 * j) * 1.7)), c.set_line_width(10), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for j in range(2) if 0 < q - .09 * j < .55]; soundword(c, 'FWEE', (400, 470, 560)[i], (640, 520, 420)[i], 70, rgb('FFE27A'), q, 1.0, 0, -20, -.10)
def s_down53(c, t, u, d):
    q = ramp(u, .10, .10 + .85) ** 1.3
    with push(c, u, d, 1.0, 1.04, 500, 800): climb53(c, t, .30, 1 - q, 0, -1, down=q)
    bigword53(c, 270, 520, '1', 'MINUTE DOWN', pop(u, on(cost, 3) - .06, .2, 2))
def s_up53(c, t, u, d):
    q = ramp(u, .04, d - .22) ** .95; n = max(1, min(11, int(1 + 10.4 * ramp(u, .10, on(cost, 9) + .10))))
    with push(c, u, d, 1.0, 1.10, 560, 780): climb53(c, t, lerp(.30, 1, ease(q)), .02 + .92 * q, ramp(u, 0, .3), 1, down=1, up=q)
    bigword53(c, 270, 520, str(n), 'MINUTES UP', 1 + .10 * hit(u, on(cost, 9) + .10, 8, 30), 'FFD24A')
# ---------------- how such a hole works ----------------
def s_hole53(c, t, u, d):
    a = on(well, 7) - .06; q = ease(ramp(u, a, a + .30))
    with push(c, u, d, 1.0, 1.06, 500, 800, 520, 810): cut53(c, t, 'day', hole=q, crust=1, empty=True); e = ramp(u, 0, 1.5); gx = lerp(-260, 162, out_cubic(e)); upgary53(c, gx, 560, t, wob=.05 * math.sin(u * 5) * (1 - e) + .05 * hit(u, 1.5, 4, 14)); plate53(c, 440, 1010, 'TREE WELL', pop(u, a + .30, .22, 2.2), 'FFF8E8', INK, 84, -.03)
def mboots53(c, x, y, s, col, k=1.0):
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); [(line(c, [(m * s * .20, s * .5), (m * s * .20, -s * .30), (m * s * .20 + s * .24, -s * .36)], s * .34, INK), line(c, [(m * s * .20, s * .5), (m * s * .20, -s * .30), (m * s * .20 + s * .24, -s * .36)], s * .18, col)) for m in (-1, 1)]; c.restore()
def s_fall53(c, t, u, d):
    """Gary shows how it goes. Gary has done this before."""
    a = on(well, 12) - .16; f = ramp(u, a, a + .50) ** 1.35; J = 22 * hit(u, a + .50, 9, 42); b = on(well, 17) - .06
    with push(c, u, d, 1.06, 1.04, 500, 800, 520, 810): c.translate(0, J); cut53(c, t, 'day', 'gary', crust=1 if u < a + .40 else 0, fall=f, fill=.92 * ease(ramp(u, a + .62, a + 1.15))); puff53(c, 430, 560, u - a - .46, 330, 26, 2, .8); puff53(c, 520, 640, u - a - .66, 220, 18, 5, .7)
    if u > b:
        c.save(); c.translate(0, 0); rr(c, 60, 362, 960, 330, 44); c.set_source_rgba(*INK, .84 * ramp(u, b, b + .12)); c.fill()
        for i in range(10): X = 130 + 90 * i; k = pop(u, b + .03 * i, .16); mboots53(c, X, 460, 84, rgb('FFC52E') if i < 9 else rgb('8DF59A'), k); cross_(c, X + 8, 456, 30, u - b - .42 - .045 * i) if i < 9 else None
        (text(c, "9 OUT OF 10 CAN'T", 540, 612, 74, PAPER), text(c, 'IN A TEST WITH VOLUNTEERS', 540, 662, 36, rgb('B9C6F2'))) if u > b + .40 else None; c.restore()
# ---------------- three of anything ----------------
def s_music53(c, t, u, d):
    a = on(three, 2) - .02; e = on(three, 3) + .26; G = max(0, u - e)
    with push(c, u, d, 1.0, 1.05): slope53(c, t, 'night', lift=False); c.set_source_rgba(.03, .05, .22, .55); c.paint()
    for i in range(5): c.save(); c.translate(540, 660 + 58 * i + 1500 * G * G); c.rotate((-1) ** i * G * 1.1); line(c, [(-460, 0), (460, 0)], 10, PAPER, .9); c.restore()
    for i, (x, y) in enumerate(((250, 850), (540, 780), (830, 706))): whistle53(c, x, y - 26 * max(0, math.sin((u - .05 * i) * 11)) * math.exp(-u * 1.4), 250, -.12 + .06 * math.sin(t * 5 + i), 1.0, pop(u, .02 + .12 * i, .18, 2), cord=False)
    cross_(c, 540, 780, 150, u - a) if u < e + .3 else None
def s_three53(c, t, u, d):
    h = on(three, 11) - .05; dim = ramp(u, h, h + .12)
    with push(c, u, d, 1.0, 1.05): slope53(c, t, 'night', lift=False); c.set_source_rgba(.03, .05, .22, .55); c.paint()
    for r_, y in enumerate((520, 800, 1080)):
        for i, x in enumerate((230, 540, 850)):
            a = .02 + .30 * r_ + .075 * i; k = pop(u, a, .16, 2)
            if k <= .02: continue
            if r_ == 0: whistle53(c, x, y, 210, -.12, 1.0, k, cord=False)
            elif r_ == 1: f = .6 + .4 * math.sin(t * 22 + i * 2); spot49(c, x, y, 210, 210, SUN_L, .8 * k * f); lamp46(c, x, y + 96 * k, 180 * k, t, .5)
            else: hi53(c, x, y - 10, 'HEY!', k, (-30, 104), 76, 'FFF8E8', INK, .04 * math.sin(t * 9 + i))
    if dim > .01: c.set_source_rgba(.03, .05, .22, .62 * dim); c.paint(); k = pop(u, h, .22, 2.4); c.save(); c.translate(540, 830); c.scale(k, k); c.rotate(-.05 + .04 * hit(u, h + .1, 8, 34)); text(c, 'HELP!', 0, 100, 330, rgb('FF4A3E'), stroke=44, stroke_col=PAPER); c.restore()
# ---------------- he is the help ----------------
def night53(c, t, **k): place53(c, t, 'night', 0, '2A3158', .35 + .3 * math.sin(t * 5), lift=False, **k)
def s_stay53(c, t, u, d):
    """Right where he is."""
    a = on(help_, 2) + .05; b = on(help_, 5) + .02
    with push(c, u, d, 1.0, 1.06, 330, 960, 540, 900):
        night53(c, t); hero(c, 128, 1246, 560, feet=((-.07, 0), (.10, 0)), hands=((-.14, .20), (.22, .10)), lean=.14, crouch=.10, mood='scared' if u < b else 'cross', look=(.8, .5)); lamp46(c, 306, 1262, 210, t, 1.0); phone53(c, 716, 1196, 250, t, .14)
    plate53(c, 500, 412, 'HUT: 11 MINUTES', pop(u, .04), 'FFF8E8', INK, 70); cross_(c, 846, 412, 50, u - a); plate53(c, 500, 544, 'STAY. CALL. DIG.', pop(u, b, .2, 2), '8DF59A', INK, 74); tick_(c, 846, 544, 50, u - b)
def s_youare53(c, t, u, d):
    a = on(help_, 10) - .04
    with push(c, u, d, 1.02, 1.14, 540, 830, 540, 830): slope53(c, t, 'night', lift=False); fir53(c, 1010, 1240, 1400, 'night', 1); spot49(c, 260, 1080, 900, 800, rgb('FFB04A'), .55); shovel18(c, 876, 960, 640, .10, 1.0, 0, 'night'); bust(c, 540, 800 - 10 * hit(u, a, 9, 26), 222, t, hands=((-1.86, 1.02), (1.50, 1.02)), bends=(-1, 1), mood='cross', look=(.1, .1), tilt=-.03); lamp46(c, 127, 1322, 280, t, 1.0); c.new_path(); c.arc(127, 1022, 60, 0, 7); fs48(c, EMBER, 22)
def s_pull53(c, t, u, d):
    a = on(dig, 1) + .10; j = 1 - ramp(u, a, a + .1); p = 16 * math.sin(u * 26) * j
    with push(c, u, d, 1.62, 1.72, 512, 905, 540, 860): c.translate(0, p * .5); place53(c, t, 'night', 0, '2A3158', .2, lift=False, sign=False)
    spot49(c, 200, 1300, 900, 800, rgb('FFB04A'), .35)
    for m, x0, hx in ((-1, 20, 372), (1, 1080, 772)): sleeve(c, (x0, 1640), (hx, 960 + p), 230, -m)
    cross_(c, 560, 640, 170, u - a)
def s_find53(c, t, u, d):
    """The head first, then the way to it."""
    h = on(dig, 6) - .04; a = on(dig, 7) - .06; S = .96 * ease(ramp(u, a + .02, on(dig, 11) + .06)); G = ramp(u, a, a + .25)
    with push(c, u, d, 1.0, 1.10, 440, 930, 520, 880):
        cut53(c, t, 'night', 'her', side=S, glow_=G, fill=.92, dark=1, wig=.35, blow=-1, inside=lambda c, X, y: crawl53(c, X, y, t, mood='cross'))
        if u < a + .5: y = lerp(500, 1040, ease(ramp(u, .02, h))); c.new_path(); c.arc(430, y, 160 + 8 * math.sin(t * 7), 0, 7); c.set_dash([30, 22], t * 60); c.set_source_rgba(*rgb('FFD24A'), 1 - ramp(u, a + .3, a + .5)); c.set_line_width(15); c.stroke(); c.set_dash([])
        if S > .05: R = random.Random(int(t * 12)); [(oval(c, lerp(-60, 330, S) + R.uniform(-150, 10), 1060 + R.uniform(-90, 100), R.uniform(8, 20), R.uniform(6, 14)), fillc(c, (1, 1, 1), .9)) for _ in range(9)]
    plate53(c, 540, 430, 'HEAD', pop(u, h, .2, 2) * (1 - ramp(u, a - .05, a + .05)), 'FFD24A', INK, 92); plate53(c, 540, 430, 'FROM THE SIDE', pop(u, a + .02, .2, 2), 'FFF8E8', INK, 80)
def s_air53(c, t, u, d):
    q = ease(ramp(u, .06, .50)); k = pop(u, on(dig, 12) - .02, .22, 2.4)
    with push(c, u, d, 2.0, 2.16, 420, 1050, 560, 860): cut53(c, t, 'night', 'her', side=.96, glow_=1, fill=.92, clear=q, dark=1, wig=.35, blow=-1); x = lerp(150, 560, q); (c.save(), c.translate(x, 1020 + 26 * math.sin(u * 20)), c.rotate(.5), rr(c, -52, -40, 104, 80, 38), fs48(c, EMBER, 11), c.restore()) if q < .98 else None
    text(c, 'AIR', 250, 560, 230, rgb('6FE7D8'), stroke=30) if k > .9 else None; P = [(330, 620), (420, 740), (500, 830)]
    if k > .5: [(line(c, P, w_, k_), poly(c, [(560, 904), (548 - 80 * 1, 872), (548, 790)]), fs48(c, '6FE7D8', 14)) for w_, k_ in ((44, INK), (24, rgb('6FE7D8')))]
# ---------------- from in there ----------------
def s_inside53(c, t, u, d):
    e = rel(inside.t1); p = e + .10; g = ease(ramp(u, .95, p)); o = ease(ramp(u, p + .34, p + .66)); J = 16 * hit(u, p, 9, 44)
    with push(c, u, d, 1.03, 1.12, 550, 780, 550, 786 + J): inside53(c, t, g, .30 * ramp(u, p, p + .08) * (1 - o) + o, dict(mood='scared' if u < p + .95 else 'happy', look=(0, -.4), tilt=.03 * math.sin(t * 4)) if o > .02 else None, mitten=(1 - o) if u > p else 0, crumbs=ramp(u, p, p + 1.0) if u > p else 0)
def s_not53(c, t, u, d):
    """Her face, the way he sees it. Then the world turns the right way up."""
    a = rel(not_.t1) + .22; q = ramp(u, a, a + .42); k = ease(q); tk = talk_amt(not_, t); th = math.pi * (1 - k)
    G = cairo.RadialGradient(540, 800, 60, 540, 800, 1000); [G.add_color_stop_rgb(p, *rgb(v)) for p, v in ((0, 'FFE9B0'), (.45, 'F2A04E'), (1, '7A3E4A'))]; c.set_source(G); c.paint()
    with push(c, u, d, 1.04, 1.12, 540, 800):
        c.save(); c.translate(540, 800); c.rotate(th); patrol53(c, 0, -20, 236, t, talk=tk, mood='flat', look=(0, -.15 if q < .5 else .1), frost=1.0 - .4 * k, blink=1.0 if a + .56 < u < a + .66 else 0, hang=1 - k); c.restore()
    R = random.Random(5); n = 22; P = [(540 + (590 + R.uniform(-54, 54)) * math.cos(i / n * math.tau), 820 + (820 + R.uniform(-60, 60)) * math.sin(i / n * math.tau)) for i in range(n)]; m = [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]      # the edge of the tunnel
    def rim():
        c.move_to(*m[-1])
        for i in range(n): a_, b_, k_ = m[i - 1], m[i], P[i]; c.curve_to(a_[0] + (k_[0] - a_[0]) * .66, a_[1] + (k_[1] - a_[1]) * .66, b_[0] + (k_[0] - b_[0]) * .66, b_[1] + (k_[1] - b_[1]) * .66, *b_)
        c.close_path()
    c.save(); c.new_path(); c.rectangle(-20, -20, 1120, 1960); c.new_sub_path(); rim(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); lgrad(c, 0, 0, 0, 1920, ((0, '8FA9F0'), (1, '3C50B0'))); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.new_path(); rim(); c.set_source_rgb(*rgb('F4F9FF')); c.set_line_width(30); c.stroke(); c.restore()
# ---------------- two minutes before him ----------------
def s_came53(c, t, u, d):
    with push(c, u, d, 1.0, 1.08, 360, 960, 540, 900):
        place53(c, t, 'dusk', boots=False, bump=0); j = 6 * abs(math.sin(u * 7)); pfull53(c, 556, 1200, 640, t, .92, hands=((-.29, .21 + j / 800), (-.12, .24 + j / 800)), lean=-.16, mood='smile', look=(-.7, .4), facing=-1); garysled53(c, 330, 1262, 560, t, .88, tilt=.05 + .03 * math.sin(u * 9))
    plate53(c, 540, 412, '2 MINUTES BEFORE YOU', pop(u, .04), 'FFF8E8', INK, 68)
def s_left53(c, t, u, d):
    """Gary does not look back."""
    a = on(sled, 7) - .10; f0 = on(sled, 8) + .10; v = max(0, u - a); X = 330 + 60 * v + 1500 * v * v; r = ramp(u, f0, f0 + .42) ** 1.6; dn = u > f0 + .40
    with push(c, u, d, 1.0, 1.07, 380, 960, 540, 900):
        slope53(c, t, 'dusk'); fir53(c, 850, 1090, 1240, 'dusk', 1)
        if not dn: c.save(); px = lerp(400, 500, ease(ramp(u, a + .1, f0 + .3))); c.translate(px, lerp(860, 1150, r)); c.rotate(math.pi * .97 * r); pfull53(c, 0, 316, 720, t, .92, hands=((.16, .10), (.30, .02)) if u > a else ((-.2, .2), (.12, .24)), lean=.10 + .20 * ramp(u, a, a + .3), mood='calm', look=(.9, .2), talk=.7 if u > a + .15 else 0, brow=1.0); c.restore()
        else: boots53(c, 500, 1120, 250 * (1 + .08 * hit(u, f0 + .42, 9, 40)), t, .80, 0, .8 * ramp(u, f0 + .6, f0 + .8), '2A3158', ski=True)
        drift53(c, 1130, 'dusk', x0=-420, x1=1560, bump=(500, 50 * r, 160)); tracks53(c, 'dusk'); puff53(c, 500, 1120, u - f0 - .30, 330, 24, 2, .8); sign53(c, -60, 1168, 330, lit=.8, tod='dusk')
        if X < 1700: garysled53(c, X, 1262 + 60 * v * v, 560, t, .88, tilt=.05 - .10 * ramp(v, 0, .3)); [line(c, [(X - 330 - 70 * i, 1230 - 46 * i), (X - 330 - 70 * i - 260 * ramp(v, .1, .4), 1230 - 46 * i)], 9, (1, 1, 1), .7) for i in range(3) if v > .1]
# ---------------- in the hut ----------------
def blank53(c, x, y, r, col, k=1.0):
    [(path(c, ('M', x + m * r * .22, y + r * 1.16), ('C', x + m * r * 1.1, y + r * .98, x + m * r * 1.7, y + r * 1.8, x + m * r * 1.7, y + r * 9), ('L', x + m * r * .26, y + r * 9), ('C', x + m * r * .5, y + r * 4, x + m * r * .46, y + r * 2.4, x + m * r * .22, y + r * 1.16), 'Z'), fs48(c, col, r * .11)) for m in (-1, 1)]
def s_list53(c, t, u, d):
    a = on(list_, 3); b = on(list_, 5) - .06; tk = talk_amt(list_, t); p = ramp(u, b, b + .16)
    with push(c, u, d, 1.0, 1.06, 540, 800):
        warm53(c, t); phead = dict(helmet=False)
        bust(c, 196, 1062, 118, t, hands=(None, None), mood='sad' if u > a else 'calm', look=(.7, -.6) if u < a + .3 else (.1, .7), pack=False, blink=1.0 if a + .24 < u < a + .34 else 0); blank53(c, 196, 1062, 118, '7C5CC8'); patrol53(c, 866, 1040, 118, t, lit=1.0, talk=tk, mood='flat' if u < b else 'smile', look=(-.8, -.5) if u < b else (-.8, .1), hands=((-1.15, .05), None), bends=(1, -1), blanket=1.0); list53(c, 520, 660, 560, t, 64, 1 if p > 0 else 0, 0, -.03 + .01 * math.sin(t * 2), p)
        if p > 0: puff53(c, 300, 900, u - b, 90, 10, 4, .4, rgb('8DF59A'))
def s_dawn53(c, t, u, d):
    """The one who stopped."""
    a = on(list_, 8) - .10
    with push(c, u, d, 1.0, 1.12, 400, 1000, 480, 940): dawn53(c, t, pop(u, a, .30, 1.8))
    plate53(c, 800, 420, 'THAT MORNING', pop(u, .04), 'FFF8E8', INK, 60)
def s_tally53(c, t, u, d):
    """Another one."""
    q = ramp(u, .16, .36)
    with push(c, u, d, 1.0, 1.05, 540, 900): warm53(c, t); list53(c, 548, 640, 960, t, 64, 1, max(.02, q), -.02, 1.0, pop(u, .42, .18, 2)); X, Y = lerp(256, 262, q), lerp(992, 1112, q); v = ease(ramp(u, .36, .44)); pencil26(c, lerp(X, 480, v), lerp(Y, 1060, v), 400, -.62)
# ---------------- the next morning ----------------
def s_morn53(c, t, u, d):
    with push(c, u, d, 1.24, 1.40, 545, 905, 540, 850): place53(c, t, 'sun', sign=False, tracks=5); glit53(c, t); spot49(c, 60, 700, 760, 620, rgb('FFE9B0'), .55); jay53(c, 452, 740, 128, t, (.4, .6), 0, 1, .98, .7 * (.70 < u < .80 or .92 < u < 1.02 or 2.0 < u < 2.35))
ALL53 = (('dino', 128, 1262, 560, 1), ('banana', -56, 1330, 600, 1), ('gran', 860, 1262, 580, -1), ('board', 1010, 1330, 620, -1), ('pink', 250, 1390, 560, 1), ('dad', 742, 1412, 600, -1))
def s_all53(c, t, u, d):
    """Everybody."""
    a = on(morn, 13) - .06; e = out_cubic(ramp(u, 0, a + .05)); g = pop(u, a + .06, .18, 2); w = u > a + .52
    with push(c, u, d, .92, 1.0, 450, 1000, 540, 900):
        place53(c, t, 'sun', sign=False, tracks=30); spot49(c, 60, 700, 760, 620, rgb('FFE9B0'), .5)
        for i, (k, x, y, s, m) in enumerate(ALL53): X = x - m * 1100 * (1 - e); skier53(c, X, y, s, t, k, 1.0, 1.0 if not w else 0, look=(.6, .3), mood='shock' if u > a else 'happy', pose='ski' if not w else 'dig', spray=1 - ramp(u, a, a + .2), ph=i, flip=m); puff53(c, x + m * 200, y, u - a + .06, 190, 12, i, .6)
    hi53(c, 300, 560, 'GARY?', g, (-60, 130), 92); hi53(c, 800, 600, 'GARY?', pop(u, a + .20, .18, 2), (50, 130), 74)
def board53(c, t, k, dy=0.0): slope53(c, t, 'sun'); fir53(c, 1010, 1130, 1240, 'sun', 1); spot49(c, 60, 700, 760, 620, rgb('FFE9B0'), .55); drift53(c, 1180, 'sun', amp=14); sign53(c, 540, 1440 + dy, 700, small=('PLEASE CHECK.',), lit=.98, tod='sun', more='PROBABLY', k=k)
def pair53(c, t, hand, mood='calm', look=(.6, -.7), smile='flat', hlook=(-.5, -.6), blink=0.0, rot=.42):
    """The two who have made it. hand: where his brush is."""
    patrol53(c, 902, 1130, 112, t, mood=smile, look=hlook, blink=blink, hands=((-.2, 2.4), (.5, 2.5))); hx, hy = hand; x, y, r = 190, 1120, 112; bust(c, x, y, r, t, hands=(None, ((hx - x) / r, (hy - y) / r)), mood=mood, look=look, bends=(1, -1)); c.save(); c.translate(hx, hy); c.rotate(rot); line(c, [(0, 40), (0, -92)], 26, INK); line(c, [(0, 40), (0, -92)], 13, rgb('E9B872')); rr(c, -22, -128, 44, 42, 8); fs48(c, 'C9D0EE', 9); path(c, ('M', -22, -128), ('C', -26, -160, -8, -178, 4, -196), ('C', 14, -172, 26, -156, 22, -128), 'Z'); fs48(c, 'D8283C', 9); c.restore()
def s_newsign53(c, t, u, d):
    with push(c, u, d, 1.12, 1.0, 540, 700, 540, 720 + 12 * hit(u, .24, 10, 40)): board53(c, t, 0, -1100 * (1 - ramp(u, 0, .24) ** 1.6) - 26 * abs(hit(u, .24, 9, 16))); puff53(c, 540, 1440, u - .22, 300, 22, 4, .7); boots53(c, 664, 1206, 116, t, .98, 1.0, 0); drift53(c, 1210, 'sun', amp=6, bump=(664, 16, 70)); f = ramp(u, 1.02, 1.42); e = out_cubic(f); (jay53(c, lerp(960, 650, e), lerp(640, 1030, e), 74, t, (-.5, .3), 1 if f < 1 else 0, -1, .98, .6 * (2.2 < u < 2.32 or 2.42 < u < 2.54)) if f > 0 else None); pair53(c, t, (318, 1150 + 5 * math.sin(t * 2)), look=(.6, -.8), hlook=(-.6, -.7))
def s_end53(c, t, u, d):
    """One more word. And then something that one has learned by now."""
    a = on(end, 0) - .02; q = ramp(u, a, a + .52); hx = lerp(262, 830, q); hy = 946 + 26 * math.sin(q * 34) * (q < 1); w0, w1, w2 = [rel(w) for w in WE]; dn = u > a + .62; back = ease(ramp(u, a + .56, a + .9)); hr = u > w0 + .14
    with push(c, u, d, 1.0, 1.07, 540, 800, 540, 800):
        board53(c, t, q); boots53(c, 664, 1206, 116, t, .98, 1.0, 0); drift53(c, 1210, 'sun', amp=6, bump=(664, 16, 70)); [(c.new_path(), c.arc(664, 1200, 70 + 250 * (t - w - .09 * k), math.pi * 1.12, math.pi * 1.88), c.set_source_rgba(*rgb('F2602E'), max(0, .95 - (t - w - .09 * k) * 1.8)), c.set_line_width(13), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()) for w in WE for k in range(2) if 0 < t - w - .09 * k < .5]
        f = ramp(u, w0 + .06, w0 + .62); jay53(c, lerp(650, 340, f), lerp(1030, 520, f ** 1.2), 74, t, (0, 0), 1 if f > 0 else 0, -1, .98) if f < 1 else None
        look = (.8, -.7) if not dn else ((.6, 0) if not hr else (.8, .8)); pair53(c, t, (lerp(hx, 318, back), lerp(hy, 1150, back)), mood='calm' if not dn else 'happy' if not hr else ('calm' if u < w1 + .10 else 'scared'), look=look, smile='smile' if dn and not hr else 'flat' if not hr else 'calm', hlook=(-.6, -.6) if not hr else (-1.0, .75), blink=1.0 if w0 + .06 < u < w0 + .15 else 0, rot=lerp(-.55, .42, back))
    [soundword(c, 'FWEE', (600, 690, 640)[i], (1000, 990, 1000)[i], 70, rgb('FFE27A'), t - w, .50, 0, -30, (-.12, .10, -.05)[i], step_=.02) for i, w in enumerate(WE)]
SHOTS = [(0, s_boots53), (hook.at(8) - .12, s_past53), (gary.t0 - .08, s_sign53), (gary.at(4) - .08, s_dummy53), (gary.at(7) - .10, s_practice53), (title.t0 - .10, s_title53),
         (sixty.t0 - .12, s_count53), (sixty.at(8) - .12, s_nobody53), (last.t0 - .12, s_lastrun53), (last.at(4) - .12, s_wave53), (last.at(8) - .10, s_whistle53), (last.at(12) - .10, s_touch53),
         (hut.t0 - .12, s_hut53), (hut.at(7) - .12, s_gary53), (who.t0 - .16, s_who53), (who.t1 + .10, s_far53), (cost.t0 - .10, s_down53), (cost.at(5) - .10, s_up53),
         (well.t0 - .12, s_hole53), (well.at(11) - .10, s_fall53), (three.t0 - .14, s_music53), (three.at(4) - .10, s_three53), (help_.t0 - .14, s_stay53), (help_.at(7) - .10, s_youare53),
         (dig.t0 - .12, s_pull53), (dig.at(4) - .10, s_find53), (dig.at(12) - .10, s_air53), (inside.t0 - .16, s_inside53), (not_.t0 - .16, s_not53), (sled.t0 - .14, s_came53), (sled.at(5) - .12, s_left53),
         (list_.t0 - .14, s_list53), (list_.at(6) - .12, s_dawn53), (list_.t1 + .22, s_tally53), (morn.t0 - .14, s_morn53), (morn.at(11) - .12, s_all53), (sign.t0 - .10, s_newsign53), (end.t0 - .26, s_end53)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title53', 's_dummy53', 's_hole53', 's_fall53', 's_music53', 's_three53', 's_dawn53', 's_tally53'}
def draw(c, t):
    c.set_source_rgb(*rgb('10143A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore()
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + .95, y=1310) if t > TOTAL - .95 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep53_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
