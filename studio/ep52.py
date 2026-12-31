"""Episode 52. "Your friend stops shivering", told by a wood frog in Alaska. It freezes solid every fall and thaws in April, so it takes Kyle, who sits next to it in shorts and gets hypothermia, for a colleague, and gives him points for it. His friend with the lantern does everything right. Then the voice from 911 says that it is worse and not better, and the frog understands: "They can only do it once." It wants to see how it ends, and freezes in the middle of its own sentence. Five months later it goes on with it.
For people who watch twice: Kyle's teeth are the drum of the tune, and where they are silent the tune has lost its beat. The one with the lantern takes off his mitten when it is all over, and in January he comes back once and looks after the frog, which never finds out. In April he has only one mitten on. The plaster on the left knee. The new boots still have their size on them.
python3 ep52.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_frog import *
from follow import night_tag, follow_button

NIGHT = 52
PLAN = [('hook', .60, .10), ('title', .12, .26), ('solid', .14, .16), ('came', .14, .14), ('grum', .12, .06), ('k1', .06, .12), ('fum', .10, .04), ('k2', .10, .20), ('ten', .12, .32), ('friend', .16, .12), ('wrap', .10, .28), ('call', .20, .24), ('worse', .10, .34), ('once', .06, .50), ('come', .14, .16), ('lights', .12, 3.86), ('what', .10, .16), ('april', .14, .32), ('know', .16, .46), ('knees', .74, .22), ('end', .14, 1.28)]
L, TOTAL = timeline('ep52', PLAN); TOTAL = round(TOTAL * 30) / 30
SAY.update(frog=SUN, frogask=SUN, frogcold=rgb('FFE3A0'), frogice=rgb('BFE4FF'), kyle=rgb('C4E84A'), kyleslur=rgb('C4E84A'))
CH = caption_chunks(L)
hook, title, solid, came, grum, k1, fum, k2, ten, friend, wrap, call, worse, once, come, lights, what, april, know, knees, end = [L[k] for k, _, _ in PLAN]
CH = [ch for ch in CH if ch['key'] != 'title' or ch['t0'] > title.at(6) - .1]; join_caption(CH, 'once', 2); CH = recut(CH, {'know': {3: 4}})
M0, M1 = 1281, 1953      # 9:21 PM to 8:33 AM, sunrise in Fairbanks in the middle of October
CLOCK = clock([(0, 1312), (title.t0, 1312.4), (came.t0 - .2, 1312.41), (came.t0 - .19, 1281), (grum.t0, 1283), (fum.t0, 1290), (k2.t0, 1301), (ten.t0, 1308), (ten.at(4), 1312), (friend.t0, 1314), (friend.at(7), 1315), (wrap.t0, 1317), (wrap.at(9), 1326), (call.t0, 1328), (call.t1, 1330), (once.t1, 1332), (come.t0, 1338), (come.t1, 1346), (lights.t0, 1352), (lights.t1, 1355), (TOTAL, 1356)])
START = {}; _now = ['']
STOP = hook.at(2) - .16      # here his teeth stop, the first time
FREEZE = lights.words[8][2] + .10      # and here everything does
def on(l, i): return l.at(i) - START[_now[0]]
def hit(u, a, k=14, f=46): return math.exp(-(u - a) * k) * math.cos((u - a) * f) if u >= a else 0.0
def pop(u, a, d=.20, k=1.8): return max(0.0, out_back(ramp(u, a, a + d), k)) if u > a else 0.0
def push(c, u, d, z0, z1, x=540, y=800, sx=540, sy=800, rot=0): return view(c, lerp(z0, z1, ease(u / max(.01, d))), x, y, sx, sy, rot)
def fade(c, a, fn):
    if a <= .003: return
    c.push_group(); fn(c); c.pop_group_to_source(); c.paint_with_alpha(min(1, a))
BEAT = .0909      # his teeth: eleven times a second, four to the beat of the tune
def teeth(t, on_=1.0): return on_ * abs(math.sin(math.pi * t / BEAT))
def blink_(t, p=3.1, o=0.0): return 1.0 if ((t + o) % p) < .10 else 0.0
def tk52(c, x, y, t, a=1.0, size=78, n=3):
    """What one hears of his teeth."""
    if a <= .02: return
    for i in range(n): j = int(t / (BEAT * 2)) + i * 7; c.save(); c.translate(x + (i - (n - 1) / 2) * size * 1.35 + 5 * math.sin(j * 2.7), y + 16 * math.sin(j * 1.9 + i)); c.rotate(.16 * math.sin(j * 1.3)); c.scale(1 + .10 * math.sin(j * 3.1), 1); c.push_group(); text(c, 'TK', 0, 0, size, rgb('C4E84A'), stroke=size * .13); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def up52(c, t, dx=0.0, lit=1.0, aur=1.0):
    """Straight up, the way one looks if one is three inches tall: trunks that meet in the sky."""
    G = cairo.LinearGradient(0, 0, 0, 1920); [G.add_color_stop_rgb(p, *rgb(q)) for q, p in (('070C30', 0), ('0E1C5E', .5), ('1C2F82', 1))]; c.set_source(G); c.paint(); R = random.Random(6); [(c.new_path(), c.arc(R.uniform(0, 1080), R.uniform(0, 1500), R.uniform(1, 3), 0, 7), fillc(c, (1, 1, 1), R.uniform(.3, .9))) for _ in range(90)]; aurora52(c, t, .9 * aur, 520); vx, vy = 540 + dx, -420
    for x, w, k in ((-120, 210, 1.0), (170, 120, .7), (930, 130, .75), (1230, 230, 1.0), (330, 60, .45), (780, 64, .45)):
        q = lambda e, v: (lerp(x + e * w / 2, vx + e * w * .03, v), lerp(2000, vy, v)); col = mix(rgb('B9C6F2'), rgb('1C2F82'), 1 - k); ink = mix(rgb('151D50'), rgb('1C2F82'), .7 * (1 - k)); quad49(c, [q(-1, 0), q(1, 0), q(1, .93), q(-1, .93)], col, 9 * k, ink); quad49(c, [q(.15, 0), q(1, 0), q(1, .93), q(.25, .93)], mix(col, ink, .30)); RR = random.Random(int(x) + 500)
        for i in range(12): v = .04 + .072 * i; e = RR.uniform(-.7, .2); a, b = q(e, v), q(e + RR.uniform(.3, .7), v + .004); line(c, [a, b], max(1.5, 13 * k * (1 - v)), ink)
    for i in range(34): b = R.uniform(0, 6.3); r = R.uniform(.5, 1.15); leaf52(c, 540 + dx * .5 + math.cos(b) * 700 * r, 150 + math.sin(b) * 330 * r, R.uniform(26, 54), b + .3 * math.sin(t * 1.4 + i), ('aspen', 'birch')[i % 2], LEAFC[i % 7], .62 * lit, .8, lw=.06, vein=False)
def near52(c, t, y=1560, lit=.62):
    """Leaves right in front of us, so that somebody who is seen from the waist up does not go on forever."""
    c.rectangle(-60, y + 210, 1200, 900); lgrad(c, 0, y + 150, 0, y + 420, ((0, '141B50', 0), (.5, '141B50', 1), (1, '0C1140', 1))); c.fill()
    for i, (x, dy, s, r, k, col) in enumerate(((30, 40, 420, .5, 'cran', 'D8443A'), (330, 130, 380, -1.2, 'aspen', 'F2A02E'), (640, 60, 400, 2.4, 'birch', 'E8742A'), (930, 120, 400, -.5, 'cran', 'B4304A'), (1100, 0, 380, 1.2, 'aspen', 'F7BE34'), (180, 260, 420, 2.1, 'birch', 'C98A3C'), (520, 290, 430, .3, 'aspen', 'D8443A'), (840, 300, 420, -2.0, 'cran', 'E8742A'))): leaf52(c, x, y + dy, s, r + .02 * math.sin(t * .9 + i), k, col, lit, .62, lw=.040)
def judge(c, t, words, u, a, look=(.8, -.8), lit=.88, x=196, y=1222, s=300, mouth='calm', nod=0.0, side=1):
    """The jury, in the lower left corner."""
    k = pop(u, a, .24, 2.2); h = (.60, -.50) if k > .02 else None; frog52(c, x, y + 8 * abs(math.sin(nod)), s, t, lit, look=look, mouth='proud' if k > .5 else mouth, hands=(None, h), lid=.30, blink=blink_(t, 2.7, x * .01)); score52(c, x + s * .63, y - s * .52, 176, words, .10 + .05 * math.sin(t * 6) * k, lit + .1, k=k)
# ---------------- he has stopped shivering ----------------
def scene1(c, t, sh, u=0.0, sleep=0.0, frog=None, lit=.85, hush=0.0):
    floor52(c, t, 'night', tree=(790, 270)); m = 'chatter' if sleep < .15 else 'sleep'; ksit52(c, 780, 1120, 860, t, lit, sh, m, teeth(t, sh), tilt=.21 * ease(sleep), arms='hug' if sleep < .5 else 'down', knees='cold' if sleep < .15 else 'flat', cold=.85, look=(-.3 * (1 - sleep), .2)); tk52(c, 800, 372, t, sh)
    frog52(c, 285, 1195, 400, t, lit, **(frog or {}))
def s_teeth52(c, t, u, d):
    """The first thing one hears. Then one does not."""
    z = STOP; s_ = ease(ramp(u, z, z + .5)); lk = ease(ramp(u, z + .34, z + .5)); sh = 1.0 if u < z else 0.0
    with push(c, u, d, 1.02, 1.09, 520, 820, 520, 820): scene1(c, t, sh, u, s_, dict(look=(lerp(.95, 0, lk), lerp(-.55, .05, lk)), lid=.30, blink=1.0 if z + .30 < u < z + .40 else 0, mouth='flat' if u < z + .5 else 'calm'))
def s_friend52(c, t, u, d):
    """From down there a worried face is as big as the sky."""
    with push(c, u, d, 1.04, 1.12, 540, 760):
        up52(c, t, 60); spot49(c, 330, 1010, 900, 800, rgb('FFB04A'), .55); q = 1 - out_cubic(ramp(u, 0, .28)); x, y, r = 640 + 160 * q, 720 - 240 * q, 205; bust(c, x, y, r, t, hands=((-1.62, 1.62), None), mood='scared', look=(-.55, .75), tilt=-.16 + .02 * math.sin(t * 5), bends=(1, -1), pack=True, blink=1.0 if .92 < u < 1.0 else 0); lamp46(c, 292, 1172, 270, t, 1.0); near52(c, t)
def s_ten52(c, t, u, d):
    a = on(hook, 14) - .04; k = pop(u, a, .26, 2.2); q = ease(ramp(u, a - .12, a + .10))
    with push(c, u, d, 1.0, 1.06, 460, 900, 460, 900):
        floor52(c, t, 'night', tree=(1010, 210)); x, y, s = 392, 1262, 760; h = (lerp(.24, .625, q), lerp(-.06, -.44, q)); frog52(c, x, y, s, t, .92, look=(0, .05) if u < a else (.10, .05), lid=.30, mouth='flat' if u < a - .1 else 'proud', hands=(None, h) if q > .02 else None, blink=1.0 if .30 < u < .40 else 0, talk=0); score52(c, x + s * h[0] + 14, y + s * h[1] - 8, 330, '10', .10 + .07 * hit(u, a + .1, 7, 26), 1.0, k=k)
def s_title52(c, t, u, d):
    a = on(title, 6) - .06; b = on(title, 10) - .10
    with push(c, u, d, 1.0, 1.04, 540, 800):
        floor52(c, t, 'night', tree=(1010, 190), aur=1.0); k = pop(u, b, .24, 2.2); q = ease(ramp(u, a, a + .2)); x, y, s = 400, 1206, 300; h = (lerp(.24, .62, q), lerp(-.06, -.40, q)); frog52(c, x, y, s, t, .92, look=(.1, -.7) if u < a else (0, .1), hands=(None, h) if q > .02 else None, mouth='flat' if u < a else 'calm', blink=1.0 if a - .1 < u < a + .02 else 0)
        if k > .01: score52(c, x + s * h[0] + 6, y + s * h[1], 236, 'APRIL', .10 + .05 * hit(u, b + .1, 7, 26), 1.0, 'FFD24A', k=k)
    title_words(c, u - .02, 604)
# ---------------- how it does winter ----------------
def chart52(c, t):
    c.set_source_rgb(*rgb('142468')); c.paint(); [line(c, [(x, -10), (x, 1930)], 2, rgb('4A6AD0'), .28) for x in range(0, 1100, 72)]; [line(c, [(-10, y), (1090, y)], 2, rgb('4A6AD0'), .28) for y in range(24, 1940, 72)]
def tag52(c, words, x, y, k, off, t):
    """A label with a green light that goes out."""
    if k <= .02: return
    z = 1 + .10 * hit(off, 0, 9, 30) if off > 0 else 1; c.save(); c.translate(x, y); c.scale(k * z, k * z); w = tw(words, 60) + 120; rr(c, -w / 2, -48, w, 96, 48); c.set_source_rgba(*INK, .9); c.fill_preserve(); c.set_source_rgb(*(rgb('9CC8FF') if off > 0 else PAPER)); c.set_line_width(6); c.stroke(); text(c, words, 34, 21, 60, rgb('9CC8FF') if off > 0 else PAPER); X = -w / 2 + 52
    if off > 0: cross_(c, X, 0, 20, off)
    else: c.new_path(); c.arc(X, 0, 18, 0, 7); fillc(c, '39C46D'); glow(c, X, 0, 44, rgb('6CF09A'), .5 + .5 * math.sin(t * 9))
    c.restore()
def s_solid52(c, t, u, d):
    """Cut open: lungs, a heart, and the ice that comes up from its toes."""
    b1, b2 = on(solid, 6) + .10, on(solid, 8) + .12; ice = .46 * ease(ramp(u, on(solid, 2), b1 - .05)) + .15 * ease(ramp(u, b1 - .05, b1 + .16)) + .15 * ease(ramp(u, b2 - .10, b2 + .12)) + .24 * ease(ramp(u, b2 + .14, b2 + .42)); chart52(c, t); br = math.sin(u * 6.5) if u < b1 else 0; per = lerp(.46, 1.1, ramp(u, on(solid, 2), b2)); bt = max(0, math.exp(-((u % per) / .10))) if u < b2 else 0
    with push(c, u, d, .98, 1.05, 540, 800): xray52(c, 540, 1190, 640, t, ice, bt, br)
    tag52(c, 'BREATHING', 338, 432, pop(u, .10), u - b1, t); tag52(c, 'HEART', 812, 432, pop(u, .22), u - b2, t)
    if u > b2 + .40: wash(c, (1, 1, 1), .55 * (1 - ramp(u, b2 + .40, b2 + .62)))
def s_thaw52(c, t, u, d):
    """Spring, and what it does first."""
    a = on(solid, 13) - .05; b = on(solid, 18) - .10; ice = 1 - ease(ramp(u, a - .25, a + .25)); x, y, s = 360, 1200, 600; k = ramp(u, b, b + .07) * (1 - ease(ramp(u, b + .13, b + .30))); fx, fy = 890 + 26 * math.sin(t * 9), 640 + 22 * math.sin(t * 13); got = u > b + .07; mx, my = x, y - s * .56
    if got: fx, fy = lerp(890, mx, ease(ramp(u, b + .13, b + .30))), lerp(640, my, ease(ramp(u, b + .13, b + .30)))
    with push(c, u, d, 1.0, 1.05, 540, 800):
        floor52(c, t, 'spring', tree=(1010, 190)); [flower52(c, X, Y, S, t, 1, X) for X, Y, S in ((770, 1150, 170), (870, 1196, 210), (690, 1190, 130))]; frog52(c, x, y, s, t, 1.0, look=(.9, -.75) if u < b + .3 else (0, 0), ice=ice, lid=.30 if u > a else .5, mouth='oh' if 0 < k else 'proud' if u > b + .3 else 'calm', wide=.5 if a + .1 < u < b + .3 else 0, puff=.55 * hit(u, b + .34, 6, 18) if u > b + .34 else 0, tilt=.05 * k)
        if a - .2 < u < a + .7: R = random.Random(5); [(oval(c, x + R.uniform(-.5, .5) * s, y - R.uniform(.2, 1.0) * s + 900 * max(0, u - a - R.uniform(-.2, .2)) ** 2, 9, 14), fillc(c, '9CD4FF', .9)) for _ in range(22)]
        if k > .01: ex, ey = lerp(mx, 890, k), lerp(my, 640, k); A_ = [(mx, my), (lerp(mx, ex, .5), lerp(my, ey, .5) - 30 * k), (ex, ey)]; line(c, dense49(A_, 8), 44, INK); line(c, dense49(A_, 8), 26, rgb('F0607A')); c.new_path(); c.arc(ex, ey, 30, 0, 7); fs48(c, 'F0607A', 9)
        if not (got and u > b + .29): [(c.save(), c.translate(fx, fy), c.rotate(m * (.5 + .5 * math.sin(t * 90))), oval(c, m * 26, -20, 26, 11, m * -.5), fillc(c, (1, 1, 1), .75), c.restore()) for m in (-1, 1)]; oval(c, fx, fy, 24, 18); fs48(c, '3A4468', 7); [(c.new_path(), c.arc(fx + m * 9, fy - 8, 9, 0, 7), fs48(c, 'FFFFFF', 4), c.new_path(), c.arc(fx + m * 9, fy - 8, 3.5, 0, 7), fillc(c, INK)) for m in (-1, 1)]
# ---------------- a professional ----------------
def s_shorts52(c, t, u, d):
    """What a frog sees of somebody who comes along: his shoes, his socks and his two knees."""
    a, b = on(came, 2) + .02, on(came, 4) + .06; e = on(came, 5) - .06; q1, q2 = ease(ramp(u, a - .26, a)), ease(ramp(u, b - .26, b)); jolt = 16 * hit(u, a, 11, 40) + 16 * hit(u, b, 11, 40); k = ease(ramp(u, e, e + .36)); sh = .5 * ramp(u, e + .3, e + .5)
    with view(c, lerp(1.0, 1.34, k), 560, lerp(820, 620, k), 560, 820 - 30 * k, .006 * jolt / 16):
        c.translate(0, jolt); floor52(c, t, 'night', tree=(1010, 190))
        for i, (q, x0, x1, z) in enumerate(((q1, 1250, 760, 1.0), (q2, 980, 395, 1.0))):
            fx = lerp(x0, x1, q); lift = 170 * math.sin(math.pi * q); jx = sh * 9 * math.sin(t * 62 + i * 3); leg52(c, (lerp(fx, 575, .35) + (60 if i == 0 else -60), -190), (fx + (-26 if i == 0 else 30) + jx, 545 - lift * .9), (fx, 1150 - lift), 150, .86, t, i == 1, ('grump', 'flat')[i] if sh < .1 else 'cold', .55, .58, (0, 0)[i], True, 1.0 if e + .16 < u < e + .25 else 0)
        frog52(c, 578, 1226, 215, t, .88, look=(.2, -1), lid=.10, wide=.5, mouth='oh' if a < u < e else 'calm', squash=.6 * hit(u, a, 9, 30) + .6 * hit(u, b, 9, 30)); whirl52(c, 760, 1130, u - a, 9, 260, 3); whirl52(c, 395, 1130, u - b, 9, 260, 4)
def s_prof52(c, t, u, d):
    """It has waited for this."""
    a = on(came, 9); cl = abs(math.sin((u - a) * 13)) if u > a else 1.0
    with push(c, u, d, 1.0, 1.07, 540, 860, 540, 860): floor52(c, t, 'night', tree=(1010, 190)); g = .045 + .13 * cl; frog52(c, 540, 1262, 800, t, .92, look=(.35, -.75) if u < a - .2 else (0, 0), lid=.05 if u < a - .2 else .26, wide=.55 * (u < a - .2), mouth='calm' if u < a - .2 else 'proud', hands=((-g, -.40), (g, -.40)), blink=1.0 if a - .26 < u < a - .16 else 0)
def kbust52(c, x, y, r, t, lit=.9, **k):
    """Kyle from the waist up, with his arms crossed. He is fine."""
    ink = mink(lit); q = lambda v: mt(v, lit); lw = r * .115; path(c, ('M', x - r * 1.26, y + r * 9), ('C', x - r * 1.34, y + r * 2.1, x - r * 1.10, y + r * 1.26, x, y + r * 1.12), ('C', x + r * 1.10, y + r * 1.26, x + r * 1.34, y + r * 2.1, x + r * 1.26, y + r * 9), 'Z'); fs48(c, q(HOOD), lw, ink)
    for m in (-1, 1): path(c, ('M', x + m * r * .26, y + r * 1.24), ('C', x + m * r * .60, y + r * 1.20, x + m * r * .96, y + r * 1.42, x + m * r * 1.12, y + r * 1.80), ('L', x + m * r * 1.18, y + r * 9), ('L', x + m * r * .16, y + r * 9), 'Z'); fs48(c, q(VEST), lw * .9, ink); [line(c, [(x + m * r * .22, y + r * v), (x + m * r * 1.12, y + r * (v + .02))], lw * .55, ink, .6) for v in (2.15, 2.8, 3.45, 4.1)]
    path(c, ('M', x - r * .72, y + r * 1.22), ('C', x - r * .60, y + r * .80, x + r * .60, y + r * .80, x + r * .72, y + r * 1.22), ('C', x + r * .40, y + r * 1.56, x - r * .40, y + r * 1.56, x - r * .72, y + r * 1.22), 'Z'); fs48(c, q(mix(rgb(HOOD), INK, .14)), lw * .9, ink); khead52(c, x, y, r, t, lit=lit, **k)
    for m in (1, -1): A_ = [(x + m * r * 1.02, y + r * 1.92), (x + m * r * 1.52, y + r * 3.05), (x - m * r * .52, y + r * (2.72 if m > 0 else 2.92))]; line(c, A_, r * .62, ink); line(c, A_, r * .42, q(HOOD)); c.new_path(); c.arc(*A_[-1], r * .25, 0, 7); fs48(c, q(SKK), r * .09, ink)
def s_grum52(c, t, u, d):
    a = k1.t0 - START['s_grum52']; tk = talk_amt(k1, t); sh = .35 + .35 * math.sin(t * 3)
    with push(c, u, d, 1.0, 1.07, 600, 800): up52(c, t, 0); x = 640 + 3 * math.sin(t * 60) * sh; kbust52(c, x, 660, 190, t, .9, mood='fine', talk=tk, look=(-.2, .1) if u < a else (-.55, .55), cold=.45, tilt=.03 * math.sin(t * 9) * (tk > 0), blink=blink_(t, 1.9, .4)); near52(c, t, 1500)
    judge(c, t, '8.5', u, on(grum, 2) + .30)
def s_fum52(c, t, u, d):
    """His own zipper, and two hands that belong to somebody else."""
    a = on(fum, 1)
    with push(c, u, d, 1.0, 1.05, 540, 760):
        c.save(); c.translate(130, 0)
        c.set_source_rgb(*mt(VEST, .9)); c.paint(); [line(c, dense49([(-220, y), (270, y + 16), (560, y - 6), (1100, y + 12)], 6), 12, mt(VEST, .45), .8) for y in range(90, 1900, 235)]; rr(c, 400, -40, 280, 2000, 30); fs48(c, mt(HOOD, .9), 16, mink(.9)); line(c, [(540, 770), (540, 1960)], 34, mink(.9))
        for y in range(800, 1960, 34): line(c, [(526, y), (518, y + 8)], 10, rgb('E8ECFF')); line(c, [(554, y + 17), (562, y + 25)], 10, rgb('E8ECFF'))
        path(c, ('M', 540, 770), ('C', 500, 560, 470, 300, 440, -40), ('L', 640, -40), ('C', 610, 300, 580, 560, 540, 770), 'Z'); fs48(c, mt('2A1F52', .9), 12, mink(.9)); sw = .5 * math.sin(t * 8); c.save(); c.translate(540, 776); rr(c, -34, -30, 68, 66, 14); fs48(c, 'C9CFE6', 10); c.rotate(sw); rr(c, -17, 26, 34, 104, 16); fs48(c, 'E8ECFF', 9); c.restore()
        j = lambda p: 17 * math.sin(t * 57 + p); jx, jy = 60 * math.sin(t * 6.2), 44 * math.sin(t * 7.7)
        for m, hx, hy in ((-1, 392 + jx, 910 + jy), (1, 694 + jx * .7, 872 - jy)): hx += j(m); hy += j(m + 2) * .6; A_ = [(540 + m * 700, 1330), (hx + m * 210, hy + 150), (hx + m * 80, hy + 46)]; line(c, A_, 190, mink(.9)); line(c, A_, 150, mt(HOOD, .9)); sk = mt(mix(rgb(SKK), rgb('B9C6EE'), .3), .92); F_ = [((hx + m * 10, hy + 10 + 40 * i - 50), (hx - m * 118 + 10 * math.sin(t * 40 + i), hy - 64 + 44 * i)) for i in range(4)]; [line(c, P_, 62, mink(.9)) for P_ in F_]; oval(c, hx + m * 40, hy + 24, 92, 100); fs48(c, sk, 15, mink(.9)); [line(c, P_, 38, sk) for P_ in F_]
        c.restore()
    judge(c, t, '9.0', u, a + .06, x=150, s=230)
def s_stum52(c, t, u, d):
    """Down he comes, right next to the jury."""
    a = on(fum, 3) + .30; q = ramp(u, a - .30, a); fall = q * q; jolt = 26 * hit(u, a, 9, 34); fr = max(0, 1 - ((u - a - .16) / .20) ** 2) if u > a else 0
    with view(c, 1.03, 540, 900, 540, 900):
        c.translate(0, jolt); floor52(c, t, 'night', tree=None); [line(c, dense49([(830, 1146), (880, 1082), (960, 1070), (1030, 1138)], 6), w_, k_) for w_, k_ in ((58, INK), (36, mt('8FA0E0', .8)))]
        px, py = lerp(1130, 1010, ease(ramp(u, 0, a - .30))), 1126; c.save(); c.translate(px, py); c.rotate(-1.42 * fall); c.translate(-px, -py); kfull52(c, px, py, 760, t, .88, walk=13 if u < a - .30 else 0, face=-1, mood='fine' if u < a - .30 else 'oh', look=(-.7, .3), hands=((-.17, .20), (.17, .20)) if u < a - .30 else ((-.36, -.06), (-.28, .10)), feet=None if u < a - .30 else ((.02, -.02), (.17, -.06 - .10 * fall))); c.restore()
        frog52(c, 160, 1226 - 150 * fr, 262, t, .88, look=(.8, -.7) if u < a else (.5, .2), lid=.30 if u < a else .05, wide=.6 if u > a else 0, mouth='flat' if u < a else 'oh', squash=1.2 * hit(u, a + .36, 9, 30)); whirl52(c, 470, 1130, u - a, 22, 420, 9)
def s_mum52(c, t, u, d):
    a = k2.t0 - START['s_mum52']; tk = talk_amt(k2, t)
    with push(c, u, d, 1.03, 1.10, 600, 900, 600, 900): floor52(c, t, 'night', tree=None); [leaf52(c, x, y, s, r, k, col, .72, .5) for x, y, s, r, k, col in ((560, 1150, 210, .6, 'cran', 'D8443A'), (890, 1176, 240, -1, 'aspen', 'F2A02E'), (1020, 1080, 190, 2, 'birch', 'E8742A'))]; khead52(c, 716, 846, 292, t, (-.2, .3), 'mumble', talk=tk, tilt=-1.30 + .02 * math.sin(t * 50) * .6, cold=.8, lit=.88, blink=blink_(t, 1.6, .3)); leaf52(c, 640, 1150, 260, .2, 'aspen', 'F7BE34', .78, .42)
    judge(c, t, '9.5', u, a + 1.10, look=(.95, -.35), nod=u * 3)
def s_stop52(c, t, u, d):
    """The same picture as the first one."""
    z = on(ten, 4) + .10; s_ = ease(ramp(u, z, z + .5)); sh = 1.0 if u < z else 0.0
    with push(c, u, d, 1.0, 1.05, 520, 820, 520, 820): scene1(c, t, sh, u, s_, dict(look=(.95, -.55), lid=.30 if u < z else .10, wide=.4 * (u > z), mouth='calm' if u < z else 'proud'))
def s_points52(c, t, u, d):
    """Three out of three."""
    K = [pop(u, on(ten, i) - .06, .22, 2.4) for i in (5, 6, 8)]
    with push(c, u, d, 1.0, 1.05, 540, 860, 540, 860):
        floor52(c, t, 'night', tree=(1010, 190)); x, y, s = 540, 1236, 600; whirl52(c, 540, 700, u - .1, 26, 560, 12, .95, 60, .5); frog52(c, x, y, s, t, .95, look=(0, 0), mouth='proud', lid=.24, hands=((-.62, -.50), (.62, -.50)), blink=blink_(t, 1.7, .5)); score52(c, x - s * .63, y - s * .52, 268, '10', -.10, 1.05, 'F7BE34', K[0]); score52(c, x + s * .63, y - s * .52, 268, '10', .10, 1.05, 'F2A02E', K[1]); score52(c, x, y - s * .90, 300, '10', .04 * math.sin(t * 7), 1.05, 'FFD24A', K[2])
# ---------------- and ruins everything ----------------
def s_light52(c, t, u, d):
    a = on(friend, 3) + .04; b = on(friend, 7) - .06; q = ease(ramp(u, a - .22, a)); jolt = 14 * hit(u, a, 11, 40); w = ease(ramp(u, .0, b + .1))
    with view(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, 540, 860):
        c.translate(0, jolt); floor52(c, t, 'night', tree=(1010, 200), warm=(860, 900, 1050, .35 + .65 * w)); comes52(c, 650 + 40 * (1 - q), 1112, 216, t, q, lerp(.62, .97, w), .5 + .5 * w, 1.05, -.62); frog52(c, 205, 1204, 350, t, lerp(.80, .98, w), look=(.85, -.6), lid=lerp(.30, .46, w), mouth='flat' if u > a else 'proud', squash=.6 * hit(u, a, 9, 30)); whirl52(c, 790, 1100, u - a, 10, 280, 5, .95); score52(c, 205 + 350 * .52, 1204 - 40, 170, '10', 1.25, .95, k=1 if u < a + .2 else 1)
def s_ruin52(c, t, u, d):
    """It does not like him."""
    with push(c, u, d, 1.0, 1.08, 540, 860, 540, 860): floor52(c, t, 'night', tree=(1010, 190), warm=(1000, 700, 1000, .9)); frog52(c, 500, 1262, 800, t, .98, look=(.85, -.55) if u < .9 else (0, 0), lid=.44, brow=1.0, mouth='sad', blink=1.0 if .80 < u < .9 else 0); spot49(c, 1080, 640, 700, 800, rgb('FFB04A'), .35)
def helper52(c, x, y, s, t, mood='calm', look=(.6, .1), hands=((.10, .02), (.30, .06)), **k): return hero(c, x, y, s, feet=((-.12, 0), (.16, 0)), crouch=.9, lean=.22, hands=hands, facing=1, mood=mood, look=look, **k)
def s_wet52(c, t, u, d):
    a = on(wrap, 2) + .06; q = ramp(u, .02, a); X, Y = lerp(1050, 262, q), lerp(560, 930, q) - 300 * math.sin(math.pi * q) * (1 - .3 * q); land = u > a
    with view(c, 1.0, 540, 860, 540, 860):
        c.translate(0, 10 * hit(u, a, 11, 40)); floor52(c, t, 'night', tree=(880, 250), warm=(860, 860, 900, 1)); frog52(c, 262, 1202, 380, t, .96, look=(.8, -.8), lid=.10, wide=.6, mouth='oh', squash=1.4 * hit(u, a, 7, 26) + (.5 if land else 0))
        if land: hoodie52(c, 262, 1010 + 20 * hit(u, a, 9, 30), 470, .10, .95, t, 0); [(c.new_path(), c.arc(262 + m * 58, 846, 38, 0, 7), fs48(c, 'FFD04A', 12), c.new_path(), c.arc(262 + m * 58 + 6, 850, 18, 0, 7), fillc(c, INK)) for m in (-1, 1)]; drops52(c, 262, 930, u - a, 16, 300)
        else: hoodie52(c, X, Y, 430, -5.2 * q, .95, t, 1); drops52(c, X, Y, u * .8, 14, 260, 6)
    if land: soundword(c, 'SPLAT', 600, 800, 120, rgb('9CD4FF'), u - a, 1.2, 40, -60, -.10)
def s_dry52(c, t, u, d):
    """A sweater with a moose, and a hat."""
    a, b = on(wrap, 5) - .02, on(wrap, 7) - .04; dry = u > a
    with push(c, u, d, 1.0, 1.05, 560, 800):
        floor52(c, t, 'night', tree=(790, 270), warm=(420, 900, 1000, 1)); lamp46(c, 1000, 1170, 170, t, 1); k = pop(u, a, .20, 2); ksit52(c, 770, 1130, 850, t, .97, 0, 'sleep', tilt=.10, cold=.75, knees='flat', arms='down', dry=1.0, hat=0.0 if u < b else 1.0, wet=0)
        if u < b + .02 and u > b - .22: q = ramp(u, b - .22, b); c.save(); c.translate(0, -420 * (1 - q)); khead_hat52(c, 770 + 850 * .015, 1130 - 850 * .742, 850 * .150, .97); c.restore()
        helper52(c, 300, 1150, 760, t, 'calm' if u < b else 'happy', (.8, -.05), ((.20, .02), (.36, .02)) if u < b - .25 else ((.30, -.24), (.42, -.26 + .05 * hit(u, b, 9, 30))))
def khead_hat52(c, x, y, r, lit):
    """The hat alone, on its way down."""
    c.save(); c.rectangle(x - r * 2, y - r * 2.2, r * 4, r * 1.96); c.clip(); khead52(c, x, y, r, 0, lit=lit, hat=1.0, hair=False); c.restore()
def s_hug52(c, t, u, d):
    k = pop(u, 0.0, .24, 1.9)
    with push(c, u, d, 1.0, 1.05, 540, 800): floor52(c, t, 'night', tree=(870, 250), warm=(540, 860, 1100, 1)); c.save(); c.translate(540, 1150); c.scale(1 + .06 * (1 - k), .7 + .3 * k); c.translate(-540, -1150); burrito52(c, 540, 1150, 900, t, .98, 'sleep', hmood='happy' if u > .22 else 'calm', breathe=1); c.restore(); lamp46(c, 985, 1180, 180, t, 1)
def s_never52(c, t, u, d):
    """The jury cannot believe it."""
    a = on(wrap, 11); g = 6 * math.sin(t * 30) * (u > a)
    with push(c, u, d, 1.0, 1.07, 540, 860, 540, 860):
        floor52(c, t, 'night', tree=(1010, 190), warm=(950, 800, 900, .8)); burrito52(c, 880, 1040, 420, t, .9, 'sleep', hmood='happy', breathe=1); x, y, s = 420, 1262, 740; h = ((-.60, -.52 + .03 * math.sin(t * 17)), (.60, -.52 - .03 * math.sin(t * 17))) if u > a - .1 else None; frog52(c, x + g, y, s, t, .97, look=(.75, -.15) if u < a + .3 else (0, 0), lid=.04, wide=.7, mouth='sad', hands=h, talk=.9 * abs(math.sin(t * 16)) if u > a else 0)
        c.save(); c.translate(x + g - 60, y - s * 1.10); c.rotate(-.26); line(c, dense49([(-250, 150), (-190, 40), (0, -10), (220, 30), (330, 150)], 8), 132, INK); line(c, dense49([(-250, 150), (-190, 40), (0, -10), (220, 30), (330, 150)], 8), 100, mt(HOOD, .95)); rrect_(c, 292, 112, 92, 92, 26, mt(mix(rgb(HOOD), INK, .2), .95), 15, INK); c.restore(); v = (t * 1.1) % 1; oval(c, x + 330 + g, y - s * .92 + 480 * v * v, 11, 17); fillc(c, '9CD4FF', .9)
# ---------------- 911 ----------------
def s_call52(c, t, u, d):
    a = on(call, 7); tk = talk_amt(call, t)
    with push(c, u, d, 1.0, 1.05, 540, 800): floor52(c, t, 'night', tree=None, warm=(1080, 700, 700, .5)); bigphone52(c, 712, 730, .84, t, t - START['s_call52'], tk, -.09); waves52(c, 424, 800, t, .9 * (tk > .05)); frog52(c, 222, 1204, 372, t, .92, look=(.9, -.5), lid=.34 if u < on(call, 3) else lerp(.34, .02, ramp(u, a - .1, a + .15)), wide=.6 * ramp(u, a, a + .2), mouth='sad' if u < on(call, 3) else 'flat' if u < a else 'oh', brow=1.0 if u < on(call, 3) else 0, blink=1.0 if on(call, 5) < u < on(call, 5) + .1 else 0)
def s_warm52(c, t, u, d):
    """Where to warm somebody first."""
    A_ = [on(call, 10) + .06, on(call, 12) + .04, on(call, 15) + .02]; H_ = [ease(ramp(u, a, a + .25)) * (.82 + .18 * math.sin(t * 6)) for a in A_]; bx, by, bs = 640, 1160, 860
    with push(c, u, d, 1.0, 1.05, 540, 780):
        floor52(c, t, 'night', tree=(980, 200), warm=(640, 860, 1000, .8)); burrito52(c, bx, by, bs, t, .97, 'sleep', hmood='calm', hlook=(-.6, .1), breathe=1, hot=H_)
        for w, a, y, (hx, hy) in (('HEAD', A_[2], 560, (.27, .70)), ('NECK', A_[1], 720, (.22, .52)), ('CHEST', A_[0], 880, (.20, .37))):
            k = pop(u, a); X = 196
            if k > .02: line(c, [(X + 130, y), (bx - hx * bs, by - hy * bs)], 9, SUN, .9 * min(1, k)); c.save(); c.translate(X, y); c.scale(k, k); W_ = tw(w, 60) + 116; rr(c, -W_ / 2, -48, W_, 96, 48); c.set_source_rgba(*INK, .92); c.fill_preserve(); c.set_source_rgb(*PAPER); c.set_line_width(6); c.stroke(); text(c, w, 34, 21, 60, PAPER); tick_(c, -W_ / 2 + 50, 0, 30, u - a); c.restore()
# ---------------- only once ----------------
def s_worse52(c, t, u, d):
    a = once.t0 - START['s_worse52']; k = ease(ramp(u, a - .10, a + .5))
    with push(c, u, d, 1.0, 1.10, 540, 820, 540, 820): floor52(c, t, 'night', tree=(1010, 190), warm=(1040, 760, 900, .55)); x, y, s = 500, 1262, 800; frog52(c, x, y, s, t, .95, look=(.85, -.35) if u < a else (.5, .1 + .3 * k), lid=lerp(.04, .22, k), wide=.55 * (1 - k), mouth='oh' if u < a - .05 else 'sad', ice=.10, blink=1.0 if a - .06 < u < a + .04 else 0); score52(c, x + s * .60, y - s * .05 + 160 * k, 300, '10', .5 + 1.0 * k, .95)
def s_once52(c, t, u, d):
    """In its eye one sees whom it means."""
    z = lerp(1.0, 1.10, ease(u / d)); s = 3700 * z; ex, ey = 540, 760; fx = ex - .285 * s; y = ey + .905 * s; c.set_source_rgb(*rgb('3B2340')); c.paint(); frog52(c, fx, y, s, t, .95, look=(0, 0), lid=.10 + .06 * ease(u / d), part='head', shadow=False, sparkle=0); r = .118 * s * .60 * .97
    c.save(); oval(c, ex, ey, r, r * .92); c.clip(); c.set_source_rgb(*rgb('17142E')); c.paint(); c.translate(ex, ey + 14); c.scale(r / 560, r / 560); c.translate(-540, -860); G = cairo.RadialGradient(540, 900, 60, 540, 900, 760); G.add_color_stop_rgb(0, *rgb('6A4A5E')); G.add_color_stop_rgb(1, *rgb('17142E')); c.set_source(G); c.paint(); burrito52(c, 560, 1330, 1000, t, .82, 'sleep', hmood='sad', hlook=(-.8, .2), breathe=.6); spot49(c, 900, 1180, 420, 420, rgb('FFB04A'), .6); c.restore()
    c.new_path(); c.arc(ex - r * .56, ey - r * .50, r * .13, 0, 7); fillc(c, (1, 1, 1), .95); c.new_path(); c.arc(ex + r * .62, ey + r * .50, r * .07, 0, 7); fillc(c, (1, 1, 1), .7)
# ---------------- come on, Kyle ----------------
HOPS = [0.0]
def s_come52(c, t, u, d):
    """Its legs are ice already. It goes to him anyway."""
    q = 0; hop = 0; n = 3; per = d / (n + .3)
    for i in range(n): v = ramp(u, i * per + .10, i * per + .10 + .30); q += ease(v) / n; hop = max(hop, math.sin(math.pi * v))
    x = lerp(120, 372, q)
    with push(c, u, d, 1.0, 1.06, 540, 860, 540, 860): floor52(c, t, 'night', tree=(930, 240), warm=(1000, 900, 800, .7)); burrito52(c, 790, 1140, 820, t, .92, 'sleep', hmood='scared', hlook=(-.9, .2), breathe=.6); lamp46(c, 1040, 1190, 150, t, .9); frog52(c, x, 1212 - 74 * hop, 330, t, .93, look=(.95, -.7), lid=.08, wide=.4, mouth='sad', ice=.30, tilt=.10 * hop, squash=.5 * (hop < .05), talk=.8 * talk_amt(come, t))
def s_legs52(c, t, u, d):
    """The ice comes up, and it comes up in the picture, too."""
    a = on(come, 9); ice = lerp(.36, .60, ease(ramp(u, 0, a))) + .22 * ease(ramp(u, a, a + .7))
    with push(c, u, d, 1.0, 1.08, 540, 860, 540, 860): floor52(c, t, 'night', tree=(1010, 190), warm=(1040, 760, 800, .5)); frog52(c, 500, 1262, 800, t, .94, look=(0, .9) if .15 < u < a - .2 else (.85, -.45), lid=.12, wide=.35, mouth='sad', ice=ice, talk=.7 * talk_amt(come, t), blink=1.0 if a - .22 < u < a - .10 else 0)
    iced52(c, .10 + .18 * ease(u / d), t)
def s_quack52(c, t, u, d):
    """What people hear when a wood frog shouts."""
    a, b = on(come, 13), on(come, 14); lk = ease(ramp(u, a + .14, a + .32))
    with push(c, u, d, 1.0, 1.05, 560, 800): floor52(c, t, 'night', tree=(860, 250), warm=(600, 860, 1000, 1)); burrito52(c, 610, 1140, 880, t, .97, 'sleep', hmood='shock' if u > a + .16 else 'sad', hlook=(lerp(-.6, -1.0, lk), lerp(.1, .9, lk)), breathe=.6); lamp46(c, 1010, 1180, 170, t, 1); j = max(math.exp(-max(0, u - a) * 9) * (u > a), math.exp(-max(0, u - b) * 9) * (u > b)); frog52(c, 128, 1196 - 26 * j, 92, t, 1.0, look=(.9, -.6), lid=.05, wide=.5, mouth='oh' if j < .2 else 'flat', talk=j, ice=.75); spot49(c, 128, 1150, 120, 120, rgb('BFE4FF'), .35)
    soundword(c, 'QUACK!', 250, 1010, 74, rgb('FFE3A0'), u - a, .55, 30, -60, -.12); soundword(c, 'QUACK!', 300, 930, 96, rgb('FFE3A0'), u - b, .9, 40, -80, .08)
def s_trees52(c, t, u, d):
    """Through its own eyes, as long as they last."""
    a = on(lights, 2) - .05
    with push(c, u, d, 1.0, 1.06, 560, 860):
        floor52(c, t, 'night', tree=(1010, 200), aur=.5)
        for i, (x, y, s, dl) in enumerate(((250, 958, 200, 0), (420, 948, 170, .18), (610, 962, 214, .10), (150, 942, 140, .34))): k = ease(ramp(u, a + dl, a + dl + .25)); z = 1 + .22 * u; bob = 5 * math.sin(t * 7 + i * 2); X = lerp(x, 500, .10 * u); (sil50(c, X, y + bob + 40 * (z - 1), s * z, k, 1 if x < 500 else -1, t=t, beam=.5 * k), spot49(c, X + 8, y - s * z * .9 + bob, 110 * z, 110 * z, rgb('FFF6DC'), .90 * k), spot49(c, X, y + 30, 260 * z, 60 * z, rgb('FFE9B0'), .4 * k)) if k > .02 else None
    iced52(c, .27 + .10 * ease(u / d), t)
def s_he52(c, t, u, d):
    """Nearly."""
    a = FREEZE - START['s_he52']; k = .37 + .40 * ease(ramp(u, 0, a - .06)) + .6 * ramp(u, a - .03, a + .02); m = ramp(u, a - .34, a - .05)
    with push(c, min(u, a), d, 1.0, 1.08, 540, 960, 540, 960): floor52(c, t, 'night', tree=(900, 240), warm=(400, 960, 900, .9)); burrito52(c, 740, 1500, 1330, t, .95, 'sleep', hmood='shock', hlook=(-.9, .1), breathe=.5, klook=(0, -.2 * m), ktalk=0)
    iced52(c, k, t); wash(c, (.90, .96, 1), .55 * (1 - ramp(u, a, a + .20)) if u > a else 0)
# ---------------- five months ----------------
WX, WY, WS = 300, 1196, 470      # where the mitten stands, all winter long
def s_winter52(c, t, u, d):
    """The same place. It is there, it only does not know."""
    p, q_ = .60, .95; W0, W1, V0, V1, S0, S1 = 1.15, 1.45, 1.72, 2.62, 2.80, 3.25      # winter comes, he comes, spring comes
    mitt = ramp(u, p - .02, p + .06); w = ease(ramp(u, W0, W1)); sp = ease(ramp(u, S0, S1)); vis = ease(ramp(u, V0, V0 + .20)) * (1 - ease(ramp(u, V1 - .22, V1))); gone = 1 - ease(ramp(u, q_, q_ + .25)); lvl = lerp(1640, 950, ease(ramp(u, W0 + .02, V0 + .05))); lvl = lerp(lvl, 1075, ease(ramp(u, V0 + .25, V0 + .55))); lvl = lerp(lvl, 1020, ramp(u, V1, S0)); lvl = lerp(lvl, 1640, ease(ramp(u, S0 - .05, S1 + .10)))
    with view(c, 1.0, 540, 860, 540, 860):
        floor52(c, t, 'night', tree=(870, 240), aur=.7, warm=(980, 860, 900, gone) if gone > .01 else None); fade(c, w * (1 - sp), lambda g: floor52(g, t * 3, 'winter', tree=(870, 240), aur=1.0)) if w * (1 - sp) > .003 else None; fade(c, sp, lambda g: floor52(g, t, 'spring', tree=(870, 240)))
        if vis > .01: spot49(c, 900, 860, 900, 760, rgb('FFB04A'), .75 * vis)
        if gone > .01 and u < q_ + .3: sil50(c, 900 + 300 * (1 - gone), 1000, 330, 1, 1, gone, t=t)
        lt = lerp(.88, .92, vis); lt = lerp(lt, 1.0, sp); (fmit52(c, WX, WY + 10 * hit(u, p + .04, 9, 30), WS, t, lt, ice=1.0, lid=.5, look=(0, 0)) if mitt > .5 else frog52(c, WX, WY, 400, t, .88, ice=1.0, lid=.12, look=(.5, -.4), mouth='sad'))
        cap_ = ease(ramp(u, W1, V0)) * (1 - ease(ramp(u, V0 + .25, V0 + .5))) + .7 * ease(ramp(u, V1, S0)) * (1 - ramp(u, S0, S0 + .2))
        if cap_ > .02: [(oval(c, WX + m * WS * .26, WY - WS * .985, WS * .17 * cap_, WS * .085 * cap_), fillc(c, 'F4F9FF')) for m in (-1, 1)]; oval(c, WX, WY - WS * .93, WS * .20 * cap_, WS * .06 * cap_); fillc(c, 'F4F9FF')
        if lvl < 1600: snowfront52(c, lvl, t=t)
        if .3 < u < p + .30: v = ease(ramp(u, .32, p)) * (1 - ease(ramp(u, p + .06, p + .30))); bare52(c, (1150, 560), (lerp(1200, WX + 210, v), lerp(700, WY - 170, v)), 128, .95); (mitten52(c, lerp(1100, WX, ease(ramp(u, .32, p))), lerp(900, WY, ease(ramp(u, .32, p))) - 60 * math.sin(math.pi * ramp(u, .32, p)), WS, .95) if u < p else None)
        if vis > .01: rub = 60 * math.sin(u * 22) * (V0 + .22 < u < V0 + .55); bare52(c, (1160, 430), (lerp(1250, WX + 150 + rub, vis), lerp(640, WY - WS * .93, vis)), 128, .97); lamp46(c, lerp(1250, 890, vis), 1120, 230, t, vis)
        if w * (1 - sp) > .02: snow(c, t, .35, .9, .85 * w * (1 - sp), (0, 1, 2), .9)
        [flower52(c, X, Y, S * pop(u, S1 - .05 + dl, .3), t, 1, X) for X, Y, S, dl in ((640, 1150, 170, .0), (735, 1196, 210, .12), (560, 1196, 130, .2)) if u > S1 - .04 + dl]
    k = 1.30 * (1 - ease(ramp(u, .16, .48))); iced52(c, k, t); monthbar52(c, 6 * ramp(u, p + .1, S1 + .15)) if u > .3 else None
# ---------------- April ----------------
def aprils(c, t, tree=(870, 240)): floor52(c, t, 'spring', tree=tree); [flower52(c, X, Y, S, t, 1, X) for X, Y, S in ((640, 1150, 170), (735, 1196, 210), (560, 1196, 130))]
def s_what52(c, t, u, d):
    """It goes on where it stopped."""
    a = on(what, 0); ice = 1 - ease(ramp(u, 0, a + .10)); lk = (0, 0) if u < on(what, 1) else (.9, -.3) if u < on(what, 3) else (-.9, -.3)
    with push(c, u, d, 1.0, 1.05, 540, 800): floor52(c, t, 'spring', tree=(1010, 200)); fmit52(c, 500, 1300, 860, t, 1.0, ice=ice, lid=.02 if u > a else .5, wide=.6, look=lk, mouth='oh' if u < on(what, 1) else 'flat', talk=.8 * talk_amt(what, t)); R = random.Random(5); [(oval(c, 500 + R.uniform(-.5, .5) * 780, 560 + R.uniform(0, 300) + 900 * max(0, u - R.uniform(0, .3)) ** 2, 9, 14), fillc(c, '9CD4FF', .9)) for _ in range(20)] if u < 1.0 else None
def s_april52(c, t, u, d):
    a = on(april, 3)
    with push(c, u, d, 1.0, 1.05, 560, 800): aprils(c, t); fmit52(c, WX, WY, WS, t, 1.0, look=(.2, -.7) if u < a - .3 else (.95, -.1) if u < a + .1 else (-.8, -.1) if u < a + .42 else (.95, -.1), lid=.14, wide=.2, mouth='flat', blink=1.0 if a + .1 < u < a + .18 else 0)
def s_mitten52(c, t, u, d):
    a, b = on(april, 6) + .30, on(april, 9) - .10
    with push(c, u, d, 1.0, 1.08, 480, 900, 480, 900): aprils(c, t, (1010, 200)); fmit52(c, 470, 1270, 800, t, 1.0, look=(0, 1.0) if a - .34 < u < b else (0, 0), lid=.44 if a - .34 < u < b else .28, mouth='flat' if u < b + .55 else 'smile', blink=1.0 if b - .05 < u < b + .06 else 0)
def spot52(c, x, y, t):
    """Where he sat: two dents in the moss, and the plaster from his eyebrow."""
    for m in (-1, 1): oval(c, x + m * 82, y, 96, 26); fillc(c, '5E7436', .8)
    c.save(); c.translate(x + 190, y + 52); c.rotate(.3); c.scale(1, .6); rrect_(c, -52, -19, 104, 38, 18, rgb('FFB98A'), 8, INK); c.rectangle(-18, -13, 36, 26); fillc(c, 'FFDCC2'); c.restore()
def s_know52(c, t, u, d):
    """Nobody there."""
    with push(c, u, d, 1.0, 1.07, 640, 860, 640, 860): aprils(c, t, (790, 270)); spot52(c, 800, 1128, t); fmit52(c, 210, 1216, 400, t, 1.0, look=(.95, .15), lid=.30, mouth='sad', blink=blink_(t, 2.3, .2))
def s_knees52(c, t, u, d):
    """Somebody sits down."""
    a = on(knees, 0) + .02; b = on(knees, 2); q = ease(ramp(u, a - .52, a - .02)); J = 10 * hit(u, a - .04, 10, 36); look_ = ease(ramp(u, b - .1, b + .1))
    with push(c, max(0, u - b), d - b, 1.0, 1.10, 620, 660, 620, 660):
        c.translate(0, J); aprils(c, t, (1010, 200))
        for i, x in enumerate((556, 892)): leg52(c, (x + (40 if i else -40), 430 - 900 * (1 - q)), (x, 640 - 900 * (1 - q)), (x + (-14 if i == 0 else 14), 1160 - 900 * (1 - q)), 205, 1.0, t, i == 0, 'flat' if u < b else 'smile', .35, .55, -.8 * look_, True, 1.0 if b - .06 < u < b + .04 else 0, True)
        fmit52(c, 218, 1222, 400, t, 1.0, look=(.95, -.55), lid=.04, wide=.4 + .4 * ramp(u, b, b + .2), mouth='oh' if u < b else 'smile'); whirl52(c, 700, 1150, u - a + .02, 10, 260, 8, 1.0, 46)
def s_end52(c, t, u, d):
    """Good."""
    g = on(end, 3); k = pop(u, g - .02, .24, 2.2); q = ease(ramp(u, g - .14, g + .06))
    with push(c, u, d, 1.0, 1.05, 540, 800):
        aprils(c, t, (1010, 200)); rr(c, 380, 1010, 800, 150, 70); fs48(c, 'A8784E', 16); [line(c, [(430 + 90 * i, 1050 + 20 * (i % 3)), (490 + 90 * i, 1050 + 20 * (i % 3))], 8, rgb('6A4630'), .7) for i in range(8)]; oval(c, 392, 1086, 34, 72); fs48(c, 'E8C79A', 14); oval(c, 392, 1086, 17, 38); st48(c, 'A8784E', 7)
        hx, hs = 872, 560; sit(c, hx, 1160, hs, t, hug=1.0, mood='happy' if u > g else 'calm', look=(-.9, .3), sun=1, tilt=-.05 + .02 * math.sin(t * 2)); X, Y = hx + hs * .105, 1160 - hs * .215      # one mitten, and one hand without
        c.save(); c.translate(X, Y); [line(c, [(0, 0), (-34 * math.cos(b_), 34 * math.sin(b_))], w_, k_) for w_, k_ in ((30, INK), (16, GOLD)) for b_ in (-.55, -.05, .45, .95)]; c.new_path(); c.arc(0, 0, 32, 0, 7); fs48(c, GOLD, 11); [line(c, [(-8, 0), (-34 * math.cos(b_), 34 * math.sin(b_))], 16, GOLD) for b_ in (-.55, -.05, .45, .95)]; c.restore()
        ksit52(c, 560, 1156, 760, t, 1.0, 1.0, 'chatter', teeth(t), look=(-.7, .5), cold=.45, wet=0, knees='cold'); tk52(c, 590, 436, t, 1.0, 70)
        x, y, s = 196, 1222, 390; frog_h = (lerp(.30, .60, q), lerp(-.30, -.52, q)); fmit52(c, x, y, s, t, 1.0, look=(.95, -.45) if u < g - .2 else (0, 0), lid=.10 if u < g - .2 else .26, mouth='flat' if u < g - .2 else 'proud', blink=1.0 if g - .24 < u < g - .12 else 0)
        if q > .02: A_ = [(x + s * .22, y - s * .60), (x + s * .42, y - s * .52), (x + s * frog_h[0], y - s * .66)]; line(c, A_, s * .11, INK); line(c, A_, s * .06, rgb(FROG['skin'])); score52(c, x + s * frog_h[0] + 4, y - s * .68, 230, '10', .10 + .06 * hit(u, g + .1, 7, 26), 1.0, 'F7BE34', k)
SHOTS = [(0, s_teeth52), (hook.at(4) - .10, s_friend52), (hook.at(9) - .10, s_ten52), (title.t0 - .10, s_title52),
         (solid.t0 - .12, s_solid52), (solid.at(9) - .10, s_thaw52), (came.t0 - .14, s_shorts52), (came.at(7) - .10, s_prof52),
         (grum.t0 - .11, s_grum52), (fum.t0 - .11, s_fum52), (fum.at(2) - .06, s_stum52), (fum.at(4) - .10, s_mum52),
         (ten.t0 - .13, s_stop52), (ten.at(5) - .12, s_points52), (friend.t0 - .15, s_light52), (friend.at(8) - .06, s_ruin52),
         (wrap.t0 - .10, s_wet52), (wrap.at(3) - .06, s_dry52), (wrap.at(8) - .05, s_hug52), (wrap.at(10) - .12, s_never52),
         (call.t0 - .18, s_call52), (call.at(8) - .10, s_warm52), (worse.t0 - .12, s_worse52), (once.at(1) - .16, s_once52),
         (come.t0 - .14, s_come52), (come.at(4) - .12, s_legs52), (come.at(13) - .10, s_quack52), (lights.t0 - .12, s_trees52), (lights.at(6) - .10, s_he52),
         (FREEZE + .24, s_winter52), (what.t0 - .24, s_what52), (april.t0 - .14, s_april52), (april.at(4) - .12, s_mitten52), (know.t0 - .16, s_know52), (knees.t0 - .60, s_knees52), (end.t0 - .14, s_end52)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title52', 's_solid52', 's_thaw52', 's_winter52'}; MONTHS = {'s_what52', 's_april52', 's_mitten52', 's_know52', 's_knees52', 's_end52'}
def draw(c, t):
    c.set_source_rgb(*rgb('10143A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore()
    if nm in MONTHS: monthbar52(c, 6)
    elif nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + .95, y=1310) if t > TOTAL - .95 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep52_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
