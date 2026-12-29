"""Episode 47. "This picture is trying to save your life. And you keep fixing it." It rained for three days and has just stopped, so he thinks that it is over. The picture hangs crooked, the bedroom door sticks, there's a crack in the wall: he straightens it, sands it down, paints over it, and in the end he nails the picture down and goes to bed. All of it is the wrong choice, and it is one and the same message: the house is tilting, because the hill under it is moving. The camera is screwed to the house, so nobody sees it until he does. At two somebody with a light pulls out the nails, and lets it hang. The creek stops, he wakes up, and the picture turns out to be the only straight thing in the house. This time he fixes nothing: he gets out, wakes up the neighbors and goes up, out of its way. "At 4:10, the hill lets go. Nobody's home." In the morning they are in the school gym, somebody hangs up his picture, and it's crooked.
For people who watch twice: the lamp, the coat, the curtains, the water in the fishbowl and he himself hang or stand as crooked as the picture from the very first shot on. The ball is always a little further to the right. Great-aunt Prudence has a new expression in every scene, and she smiles once. In the gym the lines on the wall are straight, and she isn't.
python3 ep47.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots | words"""
import sys
from assets_plumb import *
from assets_plumb import _wall47, _gym47
from assets_ridge import rain31
from follow import night_tag, follow_button

NIGHT = 47
PLAN = [('hook', .10, .26), ('rain', .14, .30), ('title', .20, .34), ('door', .14, .30), ('crack', .14, .34), ('perf', .16, .52), ('nail', .16, .60), ('light', .22, 1.05), ('wake', .26, .55), ('see', .16, .70), ('why', .14, .30), ('out', .14, .55), ('goes', .22, 1.45), ('sun', .20, .55), ('end', .20, 2.05)]
L, TOTAL = timeline('ep47', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); CUTS = {'light': {5: 6}, 'wake': {9: [8, 11]}, 'why': {8: None, 11: 10}, 'sun': {11: 12}}; CH = [ch for ch in recut(CH, CUTS) if ch['key'] != 'title']
hook, rain, title, door, crack, perf, nail, light, wake, see, why, out, goes, sun, end = [L[k] for k, _, _ in PLAN]
D = math.pi / 180; SAY['soft'] = SAY['narrator']
M0, M1 = 1264, 1906      # 9:04 PM, 7:46 AM: Oregon in January
CLOCK = clock([(0, 1264), (hook.t1, 1265), (rain.t1, 1267), (title.t1, 1268), (door.t0 - .121, 1269), (door.t0 - .12, 1300), (door.t1, 1302), (crack.t0 - .121, 1303), (crack.t0 - .12, 1350), (crack.t1, 1352), (perf.t0 - .121, 1353), (perf.t0 + .60, 1440), (perf.t1, 1441), (nail.t0, 1446), (nail.t1, 1452), (light.t0 - .30, 1454), (light.t0 + .20, 1560), (light.t1, 1563), (wake.t0 - .30, 1564), (wake.t0 - .10, 1601), (wake.t1, 1602), (see.t1, 1604), (why.t1, 1606), (out.t0, 1607), (out.at(9), 1609), (out.t1, 1634), (goes.t0 - .24, 1636), (goes.t0 - .20, 1689), (goes.at(1), 1690), (goes.t1, 1690.9), (sun.t0 - .201, 1691), (sun.t0 - .20, 1906), (TOTAL, 1912)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def off(l, i): return l.words[i][2] - START[_now[0]]
def blinks(u, *ts, d=.11): return 1.0 if any(q < u < q + d for q in ts) else 0.0
def spring(u, a, b, f=9.0, d=3.2): return a if u <= 0 else b + (a - b) * math.exp(-u * d) * math.cos(u * f)      # from a to b, and past it, and back
# how far the house has turned by then
TH = dict(first=6.0, door=6.3, crack=6.6, mid=7.0, nail=7.2, two=8.0, wake=9.0, out=10.0, gym=6.0)
def th_(k): return TH[k] * D
def me(c, x, y, s, th, **k):
    """He stands on his own feet, so he leans with the picture and not with the wall."""
    with Plumb(c, x, y, th): return hero(c, x, y, s, pack=k.pop('pack', False), **k)
def clockword(t): m = int(CLOCK(t)); h = (m // 60) % 12 or 12; return f'{h}:{m % 60:02d}'
def twinkle(c, x, y, s, a=1.0):
    if a > .02 and s > 1: path(c, ('M', x, y - s), ('C', x + s * .12, y - s * .12, x + s * .12, y - s * .12, x + s, y), ('C', x + s * .12, y + s * .12, x + s * .12, y + s * .12, x, y + s), ('C', x - s * .12, y + s * .12, x - s * .12, y + s * .12, x - s, y), ('C', x - s * .12, y - s * .12, x - s * .12, y - s * .12, x, y - s), 'Z'); fillc(c, 'FFF6D0', a)
def mitt(c, a, e, h, r): arm3(c, a, e, h, r)
# ---------------- it hangs crooked ----------------
def s_save47(c, t, u, d):
    """First picture: two mittens, and a lady who has had enough."""
    th = th_('first'); q = ease(ramp(u, .50, 1.95)); tap = sum(.012 * math.exp(-(u - a) * 14) * math.sin((u - a) * 50) for a in (.55, 1.05, 1.5) if u > a); rot = lerp(-th, 0, q) + tap
    with view(c, lerp(1.92, 2.12, ease(u / d)), 548, 716, 540, 806):
        room47(c, t, th, 'lamp', pic=dict(rot=rot, look=((-1, .5) if .55 < u < 1.15 else (1, .5) if 1.15 < u < 1.75 else (0, .1)), brow=.9, mouth=-.8, lid=.34, blink=blinks(u, .42)), fish=False, coat=False)
        cs, sn = math.cos(rot), math.sin(rot); P = lambda x, y: (548 + x * cs - y * sn, 430 + x * sn + y * cs)
        for m in (-1, 1): h = P(m * 160, 318 * .98); mitt(c, (548 + m * 320, 1240), (548 + m * 262, 960), h, 128)
def s_fix47(c, t, u, d):
    """Straight. For a moment."""
    th = th_('first'); q = on(hook, 11) + .10; rot = 0 if u < q else spring(u - q, 0, -th, 8, 2.6)
    with view(c, lerp(1.34, 1.42, ease(u / d)), 470, 780, 540, 800):
        glad = u < q + .16
        room47(c, t, th, 'lamp', pic=dict(rot=rot, look=(-.8, .5), brow=.2 if glad else -.5, mouth=-.4 if glad else .3, lid=.30 if glad else .1), coat=True, him=lambda g: me(g, 330, 1262, 470, th, hands=((-.13, .12), (.13, .12)) if glad else ((-.20, .16), (.18, .18)), lean=.02, facing=1, mood='smug' if glad else 'cross', look=(.9, -.4), blink=blinks(u, .35)))
# ---------------- three days of rain ----------------
def s_rain47(c, t, u, d):
    """The street under the hill."""
    with view(c, lerp(1.24, 1.34, ease(u / d)), 540, 760, 540, 900):
        hill47(c, t, 'rain', 0, 0, on=(1, 1, 1)); rain31(c, t, 1.0, 190, 5, .10, 2500, (.84, .90, 1))
    for i, (w, x) in enumerate(((2, 250), (3, 540), (4, 830))): pill(c, ('FRI', 'SAT', 'SUN')[i], x, 500, 88, out_back(ramp(u, on(rain, w) - .06, on(rain, w) + .14), 1.7), INK, PAPER)
def s_drop47(c, t, u, d): gutter47(c, t, u - (on(rain, 9) + .32 - .98))
def s_over47(c, t, u, d):
    """The coat hangs on its hook, and not quite along the door."""
    th = th_('first'); k = ramp(u, .55, .75)
    with view(c, lerp(1.50, 1.58, ease(u / d)), 300, 860, 540, 800):
        room47(c, t, th, 'lamp', pic=dict(look=(-1, .3), brow=.6), fish=True, him=lambda g: me(g, 470, 1262, 480, th, facing=-1, hands=((lerp(-.33, -.12, k), lerp(-.36, .06 + .03 * math.sin(t * 24), k)), (lerp(.16, .02, k), .10 + .03 * math.sin(t * 24 + 3) * k)), lean=-.04, mood='happy', look=(-.6, -.1), blink=blinks(u, .4)))
def s_title47(c, t, u, d):
    """She has her doubts."""
    th = th_('first'); q = on(title, 5)
    with view(c, lerp(2.55, 2.75, ease(u / d)), 548, 684, 540, 560):
        room47(c, t, th, 'lamp', pic=dict(look=(-1, .1) if u < .55 else (0, .05), brow=lerp(.2, 1, ease(ramp(u, q - .1, q + .1))), mouth=lerp(-.3, -.9, ramp(u, q - .1, q + .1)), lid=lerp(.18, .42, ramp(u, q - .1, q + .1)), blink=blinks(u, .52)), fish=False)
    c.rectangle(0, 0, W, H); lgrad(c, 0, 700, 0, 1300, ((0, '0A0E2A', 0), (.35, '0A0E2A', .62), (1, '0A0E2A', .80))); c.fill(); title_words(c, u - .06, 1080)
# ---------------- the door ----------------
def s_door47(c, t, u, d):
    """It has never done that before."""
    th = th_('door'); y = abs(math.sin(u * 7.5)); j = 5 * y * math.sin(t * 50)
    with view(c, lerp(1.38, 1.46, ease(u / d)), 250, 880, 540, 800):
        room47(c, t, th, 'lamp', pic=dict(look=(-1, .4), brow=.1, mouth=-.2), coat=False, him=lambda g: me(g, 352 + j, 1262, 480, th, facing=-1, feet=((-.02, 0), (.20, 0)), hands=((-.300 - .02 * y, -.245), (-.290 - .02 * y, -.205)), lean=.30 + .10 * y, mood='cross', look=(-.9, .1), blink=0))
def s_wedge47(c, t, u, d):
    """The upper corner, from near."""
    q = ease(ramp(u, .20, .60))
    with view(c, lerp(1.24, 1.44, ease(u / d)), 800, 640, 590, 700):
        corner47(c, t, th_('door') * 1.15, math.exp(-((u % .55) - .12) ** 2 * 80) if u < 1.2 else 0); g_ = math.tan(th_('door') * 1.15)
        c.save(); poly(c, [(848, 602), (560 + 290 + (760 - 590) * g_, 598), (848 - 6, 1400)]); c.clip(); c.rectangle(500, 500, 700, 1000); fillc(c, 'FFD23C', .62 * q * (.8 + .2 * math.sin(u * 9))); c.restore()
def s_sand47(c, t, u, d):
    """There. Now it is as crooked as the house."""
    th = th_('door'); v = .5 - .5 * math.cos(u * 11); X = lerp(330, 700, v); R = random.Random(3)
    with view(c, lerp(1.20, 1.28, ease(u / d)), 540, 960, 540, 830):
        def him(g):
            hx = lerp(420, 620, v)
            with Plumb(g, hx, 1290, th): head(g, hx, 800, 92, halo=False, mood='smug', look=(.3 * math.cos(u * 11), .9), talk=0); rr(g, hx - 78, 876, 156, 220, 50); fs47(g, TEAL, 17, INK)
            for X_, k in ((330, 1), (770, -1)): line(g, [(X_ - 60, 1290), (X_, 1050)], 40, INK); line(g, [(X_ + 60, 1290), (X_, 1050)], 40, INK); line(g, [(X_ - 60, 1290), (X_, 1050)], 21, rgb('C27A4C')); line(g, [(X_ + 60, 1290), (X_, 1050)], 21, rgb('C27A4C'))
            rr(g, 150, 1006, 800, 62, 8); fs47(g, 'E9B85E', 15, INK); g.new_path(); g.arc(880, 1037, 14, 0, 7); fs47(g, 'F6E08A', 8, INK); [line(g, [(a, 1020), (b, 1020)], 6, rgb('F6DA9A')) for a, b in ((190, 420), (470, 640), (700, 830))]
            tool47(g, X, 1004, 160); [mitt(g, (hx + m * 66, 910), (lerp(hx + m * 66, X + m * 40, .5) + m * 34, 985), (X + m * 44, 950 - 6 * m), 84) for m in (-1, 1)]
            for i in range(10):
                a = i * .16; w = u - a
                if w > 0: x0 = lerp(330, 700, .5 - .5 * math.cos(a * 11)); vx, vy = R.uniform(-160, 260), R.uniform(-620, -380); y = min(1300 + 8 * (i % 3), 980 + vy * w + 1500 * w * w); wx = x0 + vx * min(w, .85); shaving47(g, wx, y, 74, i + 9 * min(w, .85))
        room47(c, t, th, 'lamp', pic=dict(look=(0, .9), brow=.7, mouth=-.6, lid=.3), fish=False, furniture=False, coat=False, him=him)
# ---------------- the crack ----------------
def s_crack47(c, t, u, d):
    """It runs down the wall, and she watches it."""
    th = th_('crack'); k = ramp(u, .16, .30) * .30 + ramp(u, .44, .56) * .34 + ramp(u, .78, .92) * .36; sh = sum(9 * math.exp(-(u - a) * 12) * math.sin((u - a) * 70) for a in (.16, .44, .78) if u > a)
    with view(c, lerp(1.62, 1.74, ease(u / d)), 660, 640, 540, 790 + sh):
        room47(c, t, th, 'lamp', pic=dict(look=(1, lerp(-.8, .9, k)), brow=-.8, mouth=-.2, lid=0, open_=.5 * ramp(u, .44, .56)), crack=k, coat=False)
def s_paint47(c, t, u, d):
    """Nobody will ever know."""
    th = th_('crack'); v = min(1, u / (d * .86)); w = .5 - .5 * math.cos(v * math.pi * 5); yy = 330 + 520 * v; X = lerp(780, 856, w); Y = max(350, yy - 60 * abs(math.sin(v * math.pi * 5)))
    with view(c, lerp(1.50, 1.58, ease(u / d)), 730, 700, 540, 800):
        def him(g): h = (-.20 + .02 * math.sin(v * 15), -.03 + .10 * (Y - 350) / 520); a = (960 + h[0] * 480 - 30, 993 + h[1] * 480 - 4); line(g, [(X + 6, Y + 50), a], 27, INK); line(g, [(X + 6, Y + 50), a], 13, rgb('F2D08A')); me(g, 960, 1262, 480, th, facing=-1, hands=(h, (.12, .16)), lean=-.05, mood='happy', look=(-.7, -.3), blink=blinks(u, .7))
        room47(c, t, th, 'lamp', pic=dict(look=(1, .1), brow=.9, mouth=-.9, lid=.5), crack=1, paint=v, coat=False, mid=lambda g: roller47(g, X, Y, 104, 1, .10), him=him)
# ---------------- midnight ----------------
def s_perf47(c, t, u, d):
    """Look at it. Perfect."""
    th = th_('mid'); q = on(perf, 5)
    with view(c, lerp(1.04, 1.0, ease(u / d)), 540, 860, 540, 850):
        room47(c, t, th, 'lamp', pic=dict(rot=0, look=(-.6, .5), brow=.5, mouth=-.6, lid=.3), crack=0, paint=1, ball=lerp(836, 850, u / d), him=lambda g: me(g, 330, 1268, 440, th, hands=((-.30, -.12 - .05 * math.sin(t * 3)), (.30, -.12 - .05 * math.sin(t * 3))) if u > q - .2 else ((-.13, .12), (.13, .12)), mood='smug', look=(.3, -.5), blink=blinks(u, .5)))
        [twinkle(c, x, y, 46 * math.sin(math.pi * clamp((u - q + .1 - o) / .5)), 1) for x, y, o in ((706, 520, 0), (800, 420, .14), (190, 560, .08), (420, 1010, .20), (930, 900, .26))]
def s_again47(c, t, u, d):
    """No, it isn't."""
    th = th_('mid'); q = on(perf, 9); rot = 0 if u < .12 else spring(u - .12, 0, -th, 8, 2.4); z = lerp(1.0, 1.66, out_cubic(ramp(u, q - .05, q + .16)))
    with view(c, z, lerp(540, 520, ramp(z, 1, 1.66)), lerp(860, 760, ramp(z, 1, 1.66)), 540, lerp(850, 800, ramp(z, 1, 1.66))):
        room47(c, t, th, 'lamp', pic=dict(rot=rot, look=(-.7, .3) if u > .5 else (0, 0), brow=-.2, mouth=.55, lid=.34), paint=1, ball=850, him=lambda g: me(g, 330, 1268, 440, th, hands=((-.14, .20), (.14, .20)), mood='tired' if u > .5 else 'smug', look=(.9, -.4) if u > .42 else (-.3, -.4), blink=blinks(u, .36, 1.3)))
# ---------------- four nails ----------------
def s_ham47(c, t, u, d):
    """All right."""
    th = th_('nail'); k = ease(ramp(u, .15, .55)); sw = .10 * math.sin(t * 5)
    with view(c, lerp(1.0, 1.08, ease(u / d)), 540, 900, 540, 860):
        put47(c, once47(('wall', 'lamp'), 1700, 2100, lambda g: _wall47(g, 'lamp')), -310, -60); lamp47(c, 150, -160, 420, 120, th, t)
        with Plumb(c, 540, 1500, th):
            mitt(c, (720, 1180), (900, 1120), (870, lerp(1250, 800, k)), 250); hammer47(c, 872, lerp(1240, 792, k), 420, .10 + sw); rr(c, 330, 1090, 420, 700, 150); fs47(c, TEAL, 26, INK); head(c, 540, 840, 268, halo=False, mood='cross', look=(.35, -.35), blink=blinks(u, .85)); [(line(c, [(560 + 44 * i, 1004), (566 + 60 * i, 1062)], 20, INK), line(c, [(560 + 44 * i, 1004), (566 + 60 * i, 1062)], 9, rgb('C9D0E0')), oval(c, 566 + 60 * i, 1066, 19, 9), fs47(c, 'D9DFEC', 7, INK)) for i in (-1, 0, 1)]; mitt(c, (360, 1190), (200, 1330), (290, 1420), 230)
HITS = [nail.at(5) + .30, nail.at(7) + .06, nail.at(9) + .30, nail.at(10) - .34]; CORN = ((-1, .305), (1, .305), (1, 1.495), (-1, 1.495))
def strike47(c, nx, ny, a, side, s=560):
    """A hammer, and who holds it. a: how far it is lifted (radians), 0 is when it hits (nx, ny). side: 1 comes from the right."""
    r0 = -.92; hx, hy = -(s * (-.40 * math.cos(r0) + .87 * math.sin(r0))), -(s * (-.40 * math.sin(r0) - .87 * math.cos(r0))); c.save(); c.translate(nx, ny); c.scale(side, 1); ex, ey = hx + 190, hy + 250
    for w, q in ((150, INK), (104, TEAL)): line(c, [(hx + 120, hy + 1700), (ex, ey), (hx + 16, hy + 12)], w, q)
    hammer47(c, hx, hy, s, r0 + a); c.save(); c.translate(hx, hy); c.rotate(r0 + a); c.new_path(); c.save(); c.scale(1, .86); c.arc(0, 0, 74, 0, 7); c.restore(); fs47(c, EMBER, 21, INK); [line(c, [(-44, y), (18, y)], 9, INK, .55) for y in (-22, 6)]; c.restore(); c.restore()
def s_four47(c, t, u, d):
    """One, two, three, four."""
    i = sum(t > HITS[j] + .20 for j in range(3)); kx, ky = CORN[i]; h = HITS[i]; s = 1250; X, Y = 540 - kx * 150, (600 if i < 2 else 1010); nx, ny = X + kx * .455 * s * 0, Y; w = t - h; bump = 16 * math.exp(-w * 16) * math.cos(w * 60) if w > 0 else 0; ps = (HITS[i - 1] + .20) if i else START['s_four47']
    put47(c, once47(('wall', 'lamp'), 1700, 2100, lambda g: _wall47(g, 'lamp')), -900, -300, 1.9); c.save(); c.translate(nx - kx * .455 * s, ny - ky * s + bump); lk = (kx * .9, -.8 if i < 2 else .9)
    prud47(c, 0, 0, s, t, rot=0, wire=True, look=lk, brow=-1 if w < 0 else (1 if i > 1 else -.6), mouth=-.9, lid=0, blink=1 if 0 < w < .10 else 0, nails=0, open_=.6 if w > 0 and i < 2 else 0)
    [nail47(c, a * .455 * s, b * s, .062 * s, 1, 0) for j, (a, b) in enumerate(CORN) if j < i]; c.restore()
    k = ramp(t, h - .17, h) ** 2 if w < 0 else 1 - .5 * ease(ramp(w, .03, .2)); drive = 0 if w >= 0 else .5; nail47(c, nx, ny + bump, .062 * s, 1, drive)
    strike47(c, nx + kx * 16, ny + bump * .5, lerp(1.05, 0, k) if w < 0 else .30 * ease(ramp(w, .04, .2)), kx)
    if 0 <= w < .22: q = w / .22; [line(c, [(nx + math.cos(f) * lerp(70, 150, q), ny + math.sin(f) * lerp(70, 150, q)), (nx + math.cos(f) * lerp(100, 250, q), ny + math.sin(f) * lerp(100, 250, q))], 20 * (1 - q) + 2, rgb('FFE08A')) for f in [n * math.pi / 5 + .2 for n in range(10)]]
def s_straight47(c, t, u, d):
    """She will remember this."""
    th = th_('nail'); p = max(0, math.sin(clamp((u - .25) / .5) * math.pi * 2))
    with view(c, lerp(1.70, 1.80, ease(u / d)), 500, 720, 540, 800):
        room47(c, t, th, 'lamp', pic=dict(rot=0, nails=4, brow=1, mouth=-1, lid=.36, blush=1, look=(0, .1), blink=0), paint=1, fish=False)
        mitt(c, (820, 1180), (800, 1000), (716 - 12 * p, 850), 120)
def s_bed47(c, t, u, d):
    """Good night."""
    q = on(nail, 16) + .22; dark = u > q; th = th_('nail')
    with view(c, lerp(1.10, 1.18, ease(u / d)), 470, 960, 540, 830): bed47(c, t, th, 'dark' if dark else 'lamp', him=dict(mood='smug' if not dark else 'calm', blink=1 if dark else blinks(u, .4), look=(.2, .2)), clockt=clockword(t))
# ---------------- 2 AM ----------------
def s_two47(c, t, u, d):
    """Somebody has come in."""
    th = th_('two'); k = ease(ramp(u, on(light, 1), on(light, 2) + .1))
    with view(c, lerp(1.86, 2.0, ease(u / d)), 548, 716, 540, 806):
        room47(c, t, th, 'dark', pic=dict(rot=0, nails=4, brow=lerp(.9, -.8, k), mouth=-.5, lid=lerp(.42, 0, k), look=(lerp(0, -1, k), lerp(0, .4, k)), blink=blinks(u, .30, on(light, 1) + .16), glow_=.8 * k), lampon=0, fish=False, coat=False, pool=(360, 1000, 60 + 900 * k, .30))
def s_stand47(c, t, u, d):
    """The one with the light, in front of a picture."""
    th = th_('two')
    with view(c, lerp(1.10, 1.18, ease(u / d)), 500, 830, 540, 820):
        def front(g):
            with Plumb(g, 350, 1270, th): caller47(g, 350, 1270, 640, t, arms=(((236, 930), (182, 968)), ((424, 900), (410, 1010)))); lantern47(g, 180, 1016, 120, t)
        room47(c, t, th, 'dark', pic=dict(rot=0, nails=4, brow=-.6, mouth=-.2, lid=0, look=(-1, -.2), glow_=.7), lampon=0, ball=905, paint=1, pool=(220, 960, 820, .36), front=front)
POPS = [light.at(13) + .10, light.at(16) + .02, light.at(18) - .02, light.at(19) + .02]
def s_pull47(c, t, u, d):
    """One by one."""
    th = th_('two')
    K_ = ((-1, .305), (1, .305), (1, 1.495), (-1, 1.495)); order = (3, 2, 1, 0); done = sum(t >= p for p in POPS); s = 318; at = lambda j: (548 + K_[order[j]][0] * .455 * s, 430 + K_[order[j]][1] * s)
    def hand(m, jobs, rest):
        """Where a hand is: at the nail when it is its turn, before and after that at the edge of the frame."""
        P_ = rest
        for j in jobs: a = ease(ramp(t, POPS[j] - .42, POPS[j] - .20)); P_ = (lerp(P_[0], at(j)[0], a), lerp(P_[1], at(j)[1], a)); o = ease(ramp(t, POPS[j] + .02, POPS[j] + .24)); y = ramp(t, POPS[j] - .16, POPS[j]) - o; P_ = (lerp(P_[0], rest[0], o) + m * 24 * y, lerp(P_[1], rest[1], o) + 10 * y)
        return P_
    HL, HR = hand(-1, (0, 3), (376, 800)), hand(1, (1, 2), (720, 800)); i = min(3, done); kx, ky = K_[order[i]]
    with view(c, lerp(1.86, 1.94, ease(u / d)), 548, 730, 540, 806):
        def front(g):
            for j in range(4):
                a, b = K_[order[j]]; X, Y = 548 + a * .455 * s, 430 + b * s; v = ramp(t, POPS[j] - .16, POPS[j]); (nail47(g, X, Y, .062 * s, .92, .75 * v) if v < 1 else None)
            for j in range(done): x = 412 + 34 * j; line(g, [(x, 974), (x + 2, 946)], 9, INK); line(g, [(x, 974), (x + 2, 946)], 4, rgb('C9D0E0')); oval(g, x + 2, 944, 9, 4.5); fs47(g, 'D9DFEC', 3.5, INK)
            for m, (hx, hy) in ((-1, HL), (1, HR)): darkarm39(g, (548 + m * 420, 1500), (548 + m * 300, max(960, hy + 230)), (hx + m * 26, hy + 34), -m, 50)
        room47(c, t, th, 'dark', pic=dict(rot=0, nails=0, brow=lerp(-.7, -.2, u / d), mouth=lerp(-.3, .3, u / d), lid=0, look=(kx * .9, -.8 if ky < 1 else .8), glow_=1), lampon=0, fish=False, coat=False, pool=(480, 760, 620, .40), front=front)
def s_hang47(c, t, u, d):
    """He lets it hang."""
    th = th_('two'); q = on(light, 21); rot = 0 if u < q - .05 else spring(u - q + .05, 0, -th, 5.2, 1.5); go = ease(ramp(u, d - .75, d - .05)); X = lerp(250, -60, go)
    with view(c, lerp(1.40, 1.50, ease(u / d)), 500, 740, 540, 800):
        def front(g):
            [(line(g, [(412 + 34 * j, 974), (414 + 34 * j, 946)], 9, INK), line(g, [(412 + 34 * j, 974), (414 + 34 * j, 946)], 4, rgb('C9D0E0')), oval(g, 414 + 34 * j, 944, 9, 4.5), fs47(g, 'D9DFEC', 3.5, INK)) for j in range(4)]
            with Plumb(g, X, 1270, th): caller47(g, X, 1270, 620, t, arms=(((X - 120, 900), (X - 150, 985)), ((X + 90, 900), (X + 76, 1000))), tilt=2); lantern47(g, X - 152, 1032, 112, t)
        room47(c, t, th, 'dark', pic=dict(rot=rot, ribbon=1, brow=-.15, mouth=1, lid=.14, blush=.9, look=(-1, .2), blink=blinks(u, q + .5), glow_=1 - .8 * go), lampon=0, coat=False, ball=908, pool=(lerp(340, -40, go), 820, lerp(760, 520, go), .36), front=front)
# ---------------- it's quiet ----------------
def s_wake47(c, t, u, d):
    """What is it? It isn't anything."""
    th = th_('wake'); q = on(wake, 2) - .06; up = ease(ramp(u, q, q + .22))
    with view(c, lerp(1.44, 1.58, ease(u / d)), 330, 930, 540, 820): bed47(c, t, th, 'dark', him=dict(mood='calm' if u < q else 'shock', blink=1 if u < q else blinks(u, q + .62), look=(0, 0) if u < q + .3 else ((-1, 0) if u < q + .85 else (1, -.2)), r=0) if False else dict(mood='calm' if u < q else 'scared', blink=1 if u < q else blinks(u, q + .62), look=(0, 0) if u < q + .3 else ((-1, 0) if u < q + .85 else (1, -.2))), clockt=clockword(t))
def s_creek47(c, t, u, d):
    """She doesn't understand it either."""
    with view(c, lerp(1.0, 1.10, ease(u / d)), 545, 1050, 540, 900): creek47(c, t, 0, look=-1 if .55 < u < 1.35 else 1)
def lamp_on(u, q): return 1.0 if u > q else 0.0
def s_see47(c, t, u, d):
    """The lamp goes on."""
    th = th_('wake'); q = .26; lit = u > q
    with view(c, lerp(1.16, 1.24, ease(u / d)), 480, 830, 540, 820):
        room47(c, t, th, 'lamp' if lit else 'dark', pic=dict(ribbon=1, brow=-.1, mouth=.2, look=(-1, .1), blink=0), lampon=1.0 if lit else 0, paint=1, ball=960, crack=0, him=lambda g: me(g, 262, 1268, 460, th, hands=((-.14, .18), (.20, -.30 + .16 * ramp(u, q, q + .3))), mood='shock' if u > .5 else 'tired', look=(.9, -.4), blink=blinks(u, q + .1)), front=nails_(4))
def nails_(n):
    def f(g): [(line(g, [(396 + 30 * j, 976), (398 + 30 * j, 950)], 9, INK), line(g, [(396 + 30 * j, 976), (398 + 30 * j, 950)], 4, rgb('C9D0E0')), oval(g, 398 + 30 * j, 948, 9, 4.5), fs47(g, 'D9DFEC', 3.5, INK)) for j in range(n)]
    return f
def s_isnt47(c, t, u, d):
    """A nail on a thread. It knows, too."""
    th = th_('wake'); sw = .16 * math.exp(-u * 2.2) * math.cos(u * 7.5); q = on(see, 7)
    with view(c, lerp(1.84, 1.96, ease(u / d)), 590, 716, 540, 806):
        room47(c, t, th, 'lamp', pic=dict(ribbon=1, brow=.2, mouth=.2, lid=.3, look=(1, .2), blink=blinks(u, .5)), fish=False, paint=1, coat=False)
        X, Y = 752, 470
        with Plumb(c, X, Y, th + sw): line(c, [(X, Y), (X, Y + 440)], 13, INK); line(c, [(X, Y), (X, Y + 440)], 7, (1, 1, 1)); line(c, [(X, Y + 440), (X, Y + 500)], 24, INK); line(c, [(X, Y + 440), (X, Y + 500)], 13, rgb('C9D0E0')); oval(c, X, Y + 438, 24, 10); fs47(c, 'D9DFEC', 7, INK)
        mitt(c, (940, 820), (900, 590), (X + 4, Y - 6), 118)
        k = ease(ramp(u, q, q + .30))
        if k > .02:
            for x0, y0 in ((548, 430), (752, 470)):
                with Plumb(c, x0, y0, th): xx = x0 + (.50 * 318 if x0 == 548 else 0); line(c, [(xx, y0 + 110), (xx, y0 + 110 + 380 * k)], 15, rgb('39C46D'), .95)
def s_only47(c, t, u, d):
    """The camera stands up straight, and now the house doesn't."""
    th = th_('wake'); a = ease(ramp(u, .10, .95)); rot = th * a; c.set_source_rgb(*rgb('1A1430')); c.paint()
    with view(c, lerp(1.24, 1.17, ease(u / d)), 540, 800, 540, 800, rot):
        room47(c, t, th, 'lamp', pic=dict(ribbon=1, brow=.3 if u < 1.5 else -.3, mouth=.5, lid=.34, look=(0, 0), blink=blinks(u, 1.35)), paint=1, ball=lerp(960, 1010, a), him=lambda g: me(g, 262, 1250, 440, th, hands=((-.30, .0), (.30, .0)) if a > .3 else ((-.14, .18), (.14, .18)), mood='shock', look=(clamp(math.sin(u * 4) * 1.4, -1, 1), -.4)), front=nails_(4))
# ---------------- the hill ----------------
def s_hill47(c, t, u, d):
    """Out there nothing is straight, either."""
    k = lerp(.62, 1.0, ease(ramp(u, on(why, 3) - .1, d))); sh = 3 * math.sin(t * 43) * ramp(u, on(why, 3), on(why, 3) + .2)
    with view(c, lerp(1.26, 1.46, ease(u / d)), 510, 790, 540, 800 + sh): hill47(c, t, 'night', 0, k, on=(0, 1, 0))
def s_wet47(c, t, u, d):
    """The rain is over. It just isn't at the bottom yet."""
    a, b = on(why, 9) - .10, on(why, 13); v = clamp((u - a) / (b - a)) * 3; dd = min(3, v); s = ease(ramp(u, b + .10, d - .1)); k = dd % 1 if dd < 3 else 1
    with view(c, lerp(1.0, 1.06, ease(u / d)), 540, 900, 540, 880): wet47(c, t, dd, s, 'day', sunx=(v % 1) if v < 3 else .5, wl=lerp(.18, 1.0, dd / 3))
    n = min(3, 1 + int(v)); pill(c, f'DAY {n}', 540, 440, 92, 1 + .16 * math.exp(-(v - (n - 1)) * 9), INK, SUN_L)
# ---------------- this time ----------------
def s_let47(c, t, u, d):
    """He lets the hammer go. It knows the way down."""
    th = th_('out'); q = on(out, 4); w = max(0, u - q); fall = min(1, (w / .30) ** 2); sl = max(0, w - .30); X, Y = 420 + 26 * min(1, w / .3) + 900 * sl ** 1.5, lerp(985, 1236, fall); c.set_source_rgb(*rgb('1A1430')); c.paint()
    with view(c, lerp(1.20, 1.28, ease(u / d)), 420, 900, 500, 742, th):
        def him(g):
            me(g, 330, 1250, 460, th, hands=((-.15, .17), (.17, .05 if u < q else .02)), mood='scared', look=(.6, .5) if u < q + .5 else (.8, -.1), blink=blinks(u, .4)); hammer47(g, X, Y, 190, lerp(.5, 1.45, fall))
        room47(c, t, th, 'lamp', pic=dict(ribbon=1, brow=-.6, mouth=.3, lid=0, look=(-.8, .6)), paint=1, crack=0, ball=1010, him=him); crackline47(c, ease(ramp(u, q + .35, q + .75)), 1.0, 940 - 110, 300, 14, 620, 9)
def bighouse47(c, t, x, y, s, th, kind='him', lit=.86, on=1.0, inwin=None, door=0.0): house47(c, x, y, s, t, th, kind, lit, on, inwin, door)
def s_out47(c, t, u, d):
    """Out of the window, with the fish and the lady."""
    sky47(c, 'night', 1000); k = ease(ramp(u, .0, .62)); y = 1190; th = th_('out')
    with view(c, lerp(1.0, 1.06, u / d), 540, 900, 540, 930):
        c.rectangle(-100, y - 14, 1300, 900); fillc(c, mt('3E7A56', .8)); line(c, [(-100, y - 14), (1300, y - 14)], 16, INK); house47(c, 330, y + 20, 1080, t, th * .8, 'him', .86, 1)
        x0, y0 = 640, 830; X, Y = lerp(x0, 740, k), lerp(y0 + 130, 1250, k) - 190 * math.sin(math.pi * k) * (k < 1)
        prud47(c, X - 118, Y - 470, 236, t, rot=.16 + .05 * math.sin(u * 14), ribbon=1, brow=-.9, mouth=.2, lid=0, look=(1, .2)); hero(c, X, Y, 470, pack=False, feet=((-.14 - .05 * math.sin(u * 20), -.02), (.16, -.04 * abs(math.sin(u * 20)))), hands=((-.10, .05), (.30, -.02)), lean=.16, facing=1, mood='scared', look=(.8, .1)); fish47(c, X + 168, Y - 215, 150, t, .10 * math.sin(t * 9), 1, 1, 1)
def s_neigh47(c, t, u, d):
    """Three doors, three lights."""
    sky47(c, 'night', 1000); y = 1150; th = th_('out'); T_ = (.22, .60, .98); X_ = (150, 545, 940); hx = lerp(-60, 1180, ramp(u, -.05, d + .15))
    with view(c, lerp(1.18, 1.24, u / d), 540, 1010, 540, 930):
        c.rectangle(-100, y - 14, 1300, 900); fillc(c, mt('3E7A56', .8)); line(c, [(-100, y - 14), (1300, y - 14)], 16, INK)
        for i, (x, kind, T, a) in enumerate(zip(X_, ('red', 'blue', 'green'), T_, (.10, .15, .08))):
            o = 1.0 if u > T else 0.0; house47(c, x, y + 10, 400, t, a, kind, .84, o, inwin=(lambda g, j, T=T, i=i: face26(g, 0, -.055, .075, 40 + i * 3 + j, j == 1 and i == 1, 'shock', (.5, .4), 1, 0)) if u > T + .10 else None, door=ease(ramp(u, T + .10, T + .3)))
            w = u - T + .10; [line(c, [(x + 6 + math.cos(f) * lerp(46, 80, w / .25), y - 88 + math.sin(f) * lerp(46, 80, w / .25)), (x + 6 + math.cos(f) * lerp(66, 130, w / .25), y - 88 + math.sin(f) * lerp(66, 130, w / .25))], 13 * (1 - w / .25) + 2, rgb('FFE08A')) for f in (-2.6, -2.0, -1.2, -.5)] if 0 < w < .25 else None
        hero(c, hx, 1262, 400, pack=False, feet=((-.15 * math.sin(u * 17), -.06 * max(0, math.cos(u * 17))), (.15 * math.sin(u * 17), -.06 * max(0, -math.cos(u * 17)))), hands=((-.12, .10), (.22, -.12 - .10 * math.sin(u * 34))), lean=.18, facing=1, mood='scared', look=(.4, -.3), talk=.8)
def s_up47(c, t, u, d):
    """Not down the hill in front of it: to the side, and then up."""
    k = lerp(.06, 1.0, ease(ramp(u, .15, d - .15)))
    with view(c, lerp(1.0, 1.06, ease(u / d)), 560, 900, 540, 950): way47(c, t, k)
def s_dark47(c, t, u, d):
    """Ten past four. All the windows are dark."""
    j = 2.2 * math.sin(t * 47) * ramp(u, d - .7, d)
    with view(c, lerp(1.30, 1.36, u / d), 500, 800, 540, 800 + j): hill47(c, t, 'night', 0, 1, on=(0, 0, 0))
def s_goes47(c, t, u, d):
    """It lets go."""
    k = .62 * ramp(u, .16, d + .0) ** 1.15; j = 10 * math.sin(t * 51) * ramp(u, .1, .4)
    with view(c, lerp(1.36, 1.0, ease(u / d)), lerp(500, 540, u / d), 800, 540, 800 + j): hill47(c, t, 'night', k, 1, on=(0, 0, 0), tip=.5 * k, dust=.35 * ramp(u, .5, d))
def s_inside47(c, t, u, d):
    """Inside there is only the nail."""
    th = lerp(th_('out'), 24 * D, (u / d) ** 1.6); j = 16 * math.sin(t * 57); c.set_source_rgb(*rgb('120E24')); c.paint()
    with view(c, 1.36, 520, 760, 540, 800 + j, th): room47(c, t, th * 1.2, 'dark', pic=None, lampon=0, fish=False, coat=False, ball=1010 + 600 * u, paint=1); nail47(c, 548, 430, 24, .8); crackline47(c, ramp(u, 0, d * .8), .6, 470, 240, 20, 760, 21); crackline47(c, ramp(u, .1, d), .6, 700, 200, 17, 800, 33); rope_(c, t)
def rope_(c, t): pass
def s_dust47(c, t, u, d):
    """And then there is no street any more."""
    k = lerp(.62, 1.0, ease(u / d)); j = 12 * math.sin(t * 49) * (1 - ramp(u, d * .7, d))
    with view(c, 1.0, 540, 800, 540, 800 + j): hill47(c, t, 'night', k, 1, on=(0, 0, 0), tip=.31 + .5 * (k - .62), dust=lerp(.42, .85, u / d))
def s_nobody47(c, t, u, d):
    """The bed is made. Nobody's in it."""
    c.save(); sky47(c, 'night', 1000); a = 1 - .75 * ease(ramp(u, 0, d))
    with view(c, lerp(1.0, 1.08, ease(u / d)), 540, 860, 540, 850):
        [fir47(c, x, y_, s, r, .62, i, '2A5E54') for i, (x, y_, s, r) in enumerate(((70, 760, 330, 1.05), (960, 740, 360, -1.2), (250, 700, 260, .7)))]
        path(c, ('M', -100, 900), ('C', 120, 780, 340, 820, 540, 860), ('C', 760, 900, 900, 780, 1200, 860), ('L', 1200, 2000), ('L', -100, 2000), 'Z'); lgrad(c, 0, 800, 0, 1500, ((0, mt('8A644A', .74)), (1, mt('4A3230', .74)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); house47(c, 560, 1120, 640, t, .30, 'him', .80, 0, door=1, broken=1)
        path(c, ('M', -100, 1120), ('C', 100, 1010, 300, 1060, 470, 1130), ('C', 640, 1200, 860, 1130, 1200, 1060), ('L', 1200, 2000), ('L', -100, 2000), 'Z'); lgrad(c, 0, 1050, 0, 1600, ((0, mt('9A7050', .74)), (1, mt('4E3430', .74)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); R = random.Random(12); [(oval(c, R.uniform(-40, 1120), R.uniform(1180, 1500), R.uniform(10, 40), R.uniform(8, 26), R.uniform(0, 3)), fs47(c, mt(('A8846A', '7E5E4E', '8A8298')[i % 3], .74), 7, INK)) for i in range(26)]; fir47(c, 210, 1190, 300, 1.35, .62, 4, '2A5E54'); fir47(c, 930, 1170, 260, -1.1, .62, 5, '2A5E54')
    cloud47(c, t * .5, .74, .8 * a, rgb(SKY47['night'][1]), 900 + 200 * u / d); c.restore()
# ---------------- the gym ----------------
FOLK = ((120, 1290, 410, 3, 'E8886A', False), (268, 1262, 300, 8, '7AB0D8', True), (820, 1290, 420, 5, '9CC48A', False), (952, 1266, 400, 12, 'F2C65A', False))
def s_sun47(c, t, u, d):
    """Everybody."""
    th = th_('gym')
    with view(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 540, 870):
        def ppl(g):
            for i, (x, y, s, sd, col, kid) in enumerate(FOLK):
                with Plumb(g, x, y, th): blanketed47(g, x, y, s, sd, t, col, kid, mood='happy' if i != 1 else 'calm', look=(.4 if x < 540 else -.4, .1), blink=blinks((t + i * .37) % 2.3, .4))
            me(g, 500, 1284, 480, th, hands=((-.10, .10), (.20, .08)), mood='happy', look=(.3, .3), blink=blinks(u, 1.2)); fish47(g, 560, 1146, 158, t, th); duck47(g, 690 + 10 * math.sin(t * .9), 1262, 170, t, 0, 1 if math.sin(t * 1.4) > -.2 else -1, 1)
        gym47(c, t, th, pic=None, people=ppl, ball=None)
def s_hangup47(c, t, u, d):
    """The coach is a tidy man. He does his best."""
    th = th_('gym'); q = on(sun, 11) + .30; rot = 0 if u < q else spring(u - q, 0, -th, 7, 2.2); a = ease(ramp(u, q + .05, q + .40))
    with view(c, lerp(1.26, 1.34, ease(u / d)), 500, 800, 540, 800):
        def ppl(g):
            with Plumb(g, 330 - 30 * a, 1290, th): coach47(g, 330 - 30 * a, 1290, 560, t, ((lerp(.10, -.14, a), lerp(-.30, .16, a)), (lerp(.34, .13, a), lerp(-.44, .18, a))), .06 * (1 - a), 1, (.7, -.6), 'happy' if u < q + .3 else 'worry', blinks(u, .5))
        gym47(c, t, th, pic=dict(ribbon=1, rot=rot, brow=.3, mouth=-.2, lid=.2, look=(-1, .3)), people=ppl, cots=True)
def s_crooked47(c, t, u, d):
    """The same picture as in the beginning. The same lady."""
    th = th_('gym')
    with view(c, lerp(1.92, 2.0, ease(u / d)), 548, 716, 540, 806): gym47(c, t, th, pic=dict(ribbon=1, brow=lerp(.2, 1, ramp(u, .3, .5)), mouth=-.8, lid=.36, look=(0, .05), blink=blinks(u, .24)), hoop=False, ropes=False, cots=False)
def s_stare47(c, t, u, d):
    """They know what that means."""
    with view(c, lerp(1.0, 1.06, ease(u / d)), 540, 900, 540, 880): put47(c, once47('gym', 1700, 2100, _gym47), -310, -60); faces47(c, t, 1.0 if .42 < u < .54 else 0.0, (0, -.35)); me(c, 516, 2010, 1150, 0, mood='shock', look=(0, -.4), blink=1.0 if .42 < u < .54 else 0.0)
def s_leave47(c, t, u, d):
    """Very quietly."""
    th = th_('gym'); k = u / d
    with view(c, 1.0, 540, 900, 540, 870):
        def ppl(g):
            for i, (x, s, sd, col, kid) in enumerate(((-120, 400, 3, 'E8886A', False), (40, 290, 8, '7AB0D8', True), (420, 410, 5, '9CC48A', False), (560, 390, 12, 'F2C65A', False))):
                X = x - 560 * k + 60; st = abs(math.sin(u * 9 + i * 1.3)); Y = 1290 - 16 * st
                with Plumb(g, X, Y, th): blanketed47(g, X, Y, s, sd, t, col, kid, mood='worry', look=(.9, -.5))
            X = 760 - 560 * k; me(g, X, 1300, 460, th, facing=-1, feet=((.12 * math.sin(u * 11), -.05 * max(0, math.cos(u * 11))), (-.12 * math.sin(u * 11), -.05 * max(0, -math.cos(u * 11)))), hands=((-.24, .02), (.10, .12)), lean=-.08, mood='scared', look=(.9, -.3)); fish47(g, X - 116, 1118, 140, t, th, 1, -1, 1); duck47(g, X + 150, 1330, 150, t, 0, -1, 1)
        gym47(c, t, th, pic=dict(ribbon=1, brow=.8, mouth=-.5, lid=.3, look=(-1, .7)), people=ppl, cots=False, ball=800)
def s_empty47(c, t, u, d):
    """At last. The ball agrees."""
    th = th_('gym'); q = ramp(u, .30, d); z = lerp(1.0, 1.86, ease(ramp(u, d - 1.35, d)))
    with view(c, z, lerp(540, 548, ramp(z, 1, 1.86)), lerp(900, 716, ramp(z, 1, 1.86)), 540, lerp(870, 806, ramp(z, 1, 1.86))):
        gym47(c, t, th, pic=dict(ribbon=1, brow=lerp(.6, -.1, ramp(u, .6, 1.0)), mouth=lerp(-.5, .9, ramp(u, .6, 1.0)), lid=.30, look=(0, 0), blush=.6 * ramp(u, .6, 1.0), blink=blinks(u, .55, d - .55)), cots=False, ball=800 + 520 * q ** 1.6)

SHOTS = [(0, s_save47), (hook.at(8) - .10, s_fix47), (rain.t0 - .12, s_rain47), (rain.at(5) - .10, s_drop47), (rain.at(11) - .10, s_over47), (title.t0 - .22, s_title47),
         (door.t0 - .12, s_door47), (door.at(4) - .10, s_wedge47), (door.at(9) - .10, s_sand47), (crack.t0 - .12, s_crack47), (crack.at(6) - .10, s_paint47), (perf.t0 - .14, s_perf47), (perf.at(6) - .10, s_again47),
         (nail.t0 - .14, s_ham47), (nail.at(5) - .10, s_four47), (nail.at(10) - .10, s_straight47), (nail.at(13) - .10, s_bed47),
         (light.t0 - .20, s_two47), (light.at(2) - .06, s_stand47), (light.at(11) - .10, s_pull47), (light.at(19) + .16, s_hang47),
         (wake.t0 - .24, s_wake47), (wake.at(6) - .10, s_creek47), (see.t0 - .14, s_see47), (see.at(5) - .10, s_isnt47), (see.at(9) - .12, s_only47),
         (why.t0 - .12, s_hill47), (why.at(5) - .10, s_wet47), (out.t0 - .12, s_let47), (out.at(7) - .10, s_out47), (out.at(10) - .10, s_neigh47), (out.at(15) - .10, s_up47),
         (goes.t0 - .20, s_dark47), (goes.at(4) - .10, s_goes47), (goes.t0 + 2.02, s_inside47), (goes.t0 + 2.50, s_dust47), (goes.at(6) - .12, s_nobody47),
         (sun.t0 - .18, s_sun47), (sun.at(8) - .10, s_hangup47), (end.t0 - .16, s_crooked47), (end.words[1][2] + .03, s_stare47), (end.at(2) - .10, s_leave47), (end.at(5) + .28, s_empty47)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title47', 's_stare47', 's_wet47'}
def draw(c, t):
    c.set_source_rgb(*rgb('1A1430')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 1.0 if t > sun.t0 - .19 else 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm == 's_sun47' else 0)
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); follow_button(c, t - TOTAL + 1.0, y=1296) if t > TOTAL - 1.0 else None
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep47_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]; [print(round(ch['t0'], 2), ch['key'], [w[0] for w in ch['words']]) for ch in CH]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
