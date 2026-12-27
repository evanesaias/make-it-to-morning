"""Episode 34. The eye of a hurricane, and YOU are the pelican that has been in it for four days. A man with a moon for a head comes out of his house, because the wind has stopped. It is only half over, you know it, and pelicans do not make a sound. So you steal his hat and take it where he should be: inside, away from the windows, in the bathtub. Somebody with a light has tied the front door open for you, and you are the only one who saw his face. Facts: facts_ep34.md
python3 ep34.py sheet 0.. | at out.jpg 1.2 3 | big out.jpg 1.2 | render out.mp4 a b | shots"""
import sys
from assets_eye import *
from follow import night_tag, follow_button

NIGHT = 34
PLAN = [('hook', .10, .42), ('eye', .05, .30), ('title', .38, .42), ('house', .05, .45), ('over', .05, .35), ('half', .05, .30), ('tell', .05, .40), ('light', .10, .78), ('stars', .05, .25), ('hat', .10, .82), ('run', .05, .30), ('hit', .10, .45), ('sun', .15, .40), ('rob', .05, .35), ('ask', .05, 1.55)]
L, TOTAL = timeline('ep34', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, eye, title, house, over, half, tell, light, stars, hat, run, hit, sun, rob, ask = [L[k] for k, _, _ in PLAN]
SAY['soft'] = SAY['narrator']; CH = [ch for ch in CH if ch['key'] != 'title']
def cut_(key, at): ch = [q for q in CH if q['key'] == key][-1]; ch['t1'] = min(ch['t1'], at)
M0, M1 = 1548, 1884      # 1:48 AM, 7:24 AM
CLOCK = clock([(0, 1548), (hook.t1, 1549), (eye.t1, 1550), (title.t1 + .30, 1551), (title.t1 + .31, 1552), (half.t0 - .1, 1552.6), (half.t0, 1553), (tell.t0 - .1, 1554), (tell.t0, 1558), (light.t0 - .14, 1560), (light.t0 - .12, 1571), (light.t1, 1575), (stars.t0 - .10, 1576), (stars.t0 - .08, 1586), (hat.t0, 1589), (run.t0, 1590.2), (hit.t0 - .11, 1591.6), (hit.t0 - .10, 1592), (hit.at(7) - .09, 1592.6), (hit.at(7) - .08, 1660), (sun.t0 - .36, 1662), (sun.t0 - .35, 1884), (rob.t0 - .1, 1886), (rob.t0 - .08, 1904), (ask.t0 - .08, 1906), (ask.t0 - .06, 1912), (TOTAL, 1914)])
START = {}; _now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
def quake(u, a=9, f=61): return a * math.sin(u * f), a * .7 * math.sin(u * f * .83 + 1)
def cam(c, z, x, y, dx=0, dy=0, rot=0): return Cam(c, z, x, y, dx, dy, rot)
def blink_(u, *ts): return 1.0 if any(a < u < a + .11 for a in ts) else 0.0
def tag34(c, s, x, y, u, size=54, col=INK, ink=PAPER): pill(c, s, x, y, size, out_back(ramp(u, 0, .22), 1.6), col, ink) if u > 0 else None

# ---------------- you ----------------
def s_eye(c, t, u, d):
    """The first picture: a stadium of cloud, and somebody who has had enough of it."""
    F = ((.62, .9), (1.86, .7)); k = flashes34(u, F); b = 9 * math.sin(u * 2.6)
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 880):
        eye34(c, t, k); land34(c, t); (bolt34(c, 148, 760, 1290, 3, k) if .60 < u < .80 else bolt34(c, 960, 700, 1290, 9, k) if 1.84 < u < 2.02 else None); flock34(c, t, 540, 850, 520, 90, 26, 17, front=False)
        lk = (0, .1) if u < .74 else (-1, -.1) if u < 1.25 else (0, .1); pfly34(c, 540, 800 + b, 116, t, .35 + .75 * math.sin(u * 5.2), .97, .02 * math.sin(u * 2), look=lk, lid=.46 if u < .70 else .30 if u < 1.2 else .50, blink=blink_(u, 1.42), tuft=1, sway=.05 * math.sin(u * 3)); flock34(c, t, 540, 1000, 560, 120, 26, 17, front=True)
    vignette(c, .42)
def s_plan(c, t, u, d):
    """Four days ago. It was such a nice post."""
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 860): sunny34(c, t, u, ease(ramp(u, .34, .92)))
    tag34(c, '4 DAYS AGO', 540, 214, u + .12, 62); vignette(c, .24)
def s_pelican(c, t, u, d):
    k = flashes34(u, ((.30, .6),))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 760):
        with cam(c, 1.6, 540, 700): eye34(c, t, k)
        c.rectangle(-200, 1300, W + 400, 800); fillc(c, '141A44'); pbust34(c, 540, 700, 250, t, .98, look=(0, .1), lid=.52, blink=blink_(u, .72), tuft=1)
    vignette(c, .40)
def feather34(c, x, y, s, rot, lit=.95): ink = mink(lit); c.save(); c.translate(x, y); c.rotate(rot); path(c, ('M', -s * .5, 0), ('C', -s * .2, -s * .22, s * .3, -s * .20, s * .52, -s * .02), ('C', s * .3, s * .16, -s * .2, s * .16, -s * .5, 0), 'Z'); fill_stroke(c, mt('F7F0E4', lit), s * .045, ink); line(c, [(-s * .72, s * .03), (s * .36, -s * .02)], s * .035, ink); line(c, [(-s * .05, 0), (s * .05, -s * .14)], s * .025, ink); line(c, [(-s * .05, 0), (s * .08, s * .11)], s * .025, ink); c.restore()
def s_calm(c, t, u, d):
    """No wind: a feather falls straight down, and takes its time."""
    v = u / d; fx, fy = 540 + 34 * math.sin(u * 3.6), lerp(395, 1240, v); lk = (clamp((fx - 540) / 60, -1, 1) * .5, lerp(-1, 1, ramp(v, .05, .8)))
    with cam(c, lerp(1.0, 1.05, ease(v)), 540, 800):
        eye34(c, t, 0); land34(c, t); flock34(c, t, 540, 940, 520, 100); pbust34(c, 540, 800, 186, t, .97, look=lk, lid=.30, blink=blink_(u, 1.45), tuft=1); feather34(c, fx, fy, 150, .35 * math.cos(u * 3.6))
    vignette(c, .40)
def s_everest(c, t, u, d):
    """Somebody was proud until now."""
    q = on(eye, 8); k = ease(ramp(u, q - .15, q + .75)); fl = flashes34(u, ((q + 1.1, .55),))
    with cam(c, lerp(2.3, 1.0, k), lerp(490, 540, k), lerp(735, 840, k), 0, lerp(150, 0, k)): eye34(c, t, fl); land34(c, t, 1285); everest34(c, 480, 1302, 560, t); flock34(c, t, 700, 1010, 330, 60, 14, 13, front=True)
    vignette(c, .40)
def s_move(c, t, u, d):
    """The whole thing on the map, on its way."""
    v = ease(ramp(u, -.2, d + .15)); my = lerp(-760, 330, v); q = on(eye, 15); cy = 860
    with cam(c, lerp(1.0, 1.05, u / d), 540, 860):
        coast34(c, my); Y = lambda m: m + my
        c.set_dash([30, 26]); line(c, [(540, cy), (540, 2300)], 15, INK); line(c, [(540, cy), (540, 2300)], 8, SUN); c.set_dash([])
        storm34(c, 540, cy, .66, t * 1.6, .5); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.06, .08, .26), .24)
        for i, m in enumerate((1960, 1610, 1270)): y = Y(m); (c.new_path(), c.arc(540, y, 17, 0, 7), fill_stroke(c, SUN, 9, INK), pill(c, f'DAY {i + 1}', 710, y, 50, 1)) if y > cy + 60 else None
        home34(c, 540, Y(250), 132, out_back(ramp(u, q + .55, q + .78), 1.8)); hop = lm(u, q, 7); ptop34(c, 540, cy, 158 * (1 + .18 * hop), 0, .4 * math.sin(u * 14), 1.0, t)
    vignette(c, .30)
def s_title(c, t, u, d):
    fl = flashes34(u, ((1.25, .55),))
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 900): eye34(c, t, fl); land34(c, t); flock34(c, t, 540, 1010, 480, 80, 22, 15); pback34(c, 540 + 26 * math.sin(u * 1.7), lerp(1130, 1060, u / d), lerp(82, 62, u / d), t, .2 + .8 * math.sin(u * 6.2), .92, .05 * math.sin(u * 1.7))
    kd = ease(ramp(u, .02, .20)); c.rectangle(0, 0, W, 960); lgrad(c, 0, 0, 0, 960, ((0, (.03, .04, .14), .80 * kd), (.7, (.03, .04, .14), .62 * kd), (1, (.03, .04, .14), 0))); c.fill(); (title_words(c, u - .10, 640) if u > .10 else None); vignette(c, .40)

# ---------------- and he ----------------
def s_over(c, t, u, d):
    """The edge of the storm goes over the roof, and it is quiet."""
    q = on(house, 4); e = lerp(.08, .74, ease(ramp(u, .2, d + .6)))
    with cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900): above34(c, t, e, (lerp(860, 800, u / d), lerp(1780, 760, ease(ramp(u, .0, d + .3))), 330))
    vignette(c, .36)
HX, HY = 540, 1190      # the foot of his steps
def front34(c, t, tod='night', k=0.0, wind=0.0, open_=0.0, ribbon=0.0, glow_=0.0, inside=None, stuff=True, **kw):
    backwall34(c, t, k, tod, wind=wind); ground34(c, t, 1140, tod); (debris34(c, t, 1140, TD34[tod]['lit'] + .1) if stuff else None); house34(c, HX, HY, .98, t, tod, open_, ribbon, wind, glow_, inside, **kw)
def s_door(c, t, u, d):
    """Something in there has a flashlight."""
    a = ease(ramp(u, .22, d + .1)); 
    def ins(c_): glow(c_, 0, -150, 190, rgb('FFF0C0'), .55 * a); (c_.save(), head(c_, 26, -200, 60, sun=0, halo=False, mood='calm', look=(-.4, 0)), c_.restore()) if False else None
    with cam(c, lerp(1.62, 1.80, ease(u / d)), 540, 960, 0, -60): front34(c, t, open_=.66 * a, glow_=.10 + .25 * a, inside=ins)
    vignette(c, .46)
def s_that(c, t, u, d):
    """That."""
    q = on(house, 13); w = ramp(u, .0, q - .10); x = 540; y = HY - 98 * .98 + lerp(-2, 4, w); s = lerp(300, 345, w); up = out_back(ramp(u, q - .06, q + .14), 1.6)
    def ins(c_): glow(c_, 0, -150, 190, rgb('FFF0C0'), .4)
    with cam(c, lerp(1.72, 1.80, ease(u / d)), 540, 960, 0, -60):
        front34(c, t, open_=.80, glow_=.3, inside=ins); oval(c, x, y + 4, s * .20, 9); fillc(c, (0, 0, .05), .4); st = math.sin(u * 13) * (w < 1); him34(c, x, y, s, t, feet=((-.08 - .03 * st, -.03 * max(0, st)), (.08 + .03 * st, -.03 * max(0, -st))), hands=((lerp(-.15, -.30, up), lerp(.19, -.34, up)), (lerp(.15, .30, up), lerp(.19, -.34, up))), mood='happy' if up > .3 else 'calm', look=(0, 0), talk=0)
        if up > .1: [line(c, [(x + math.cos(b) * s * .62, y - s * .74 + math.sin(b) * s * .62), (x + math.cos(b) * s * (.62 + .16 * up), y - s * .74 + math.sin(b) * s * (.62 + .16 * up))], 8, SUN, clamp(1.6 - (u - q) * 2.2)) for b in (-2.7, -2.2, -1.57, -.95, -.45)]
    X = lerp(-560, -96, out_cubic(ramp(u, q + .04, q + .30))); pel34(c, X, 2010, 1240, 1, t, .80, bill=1.22, look=(1, -.2), lid=.44, brow=1.0, tuft=-1, legs=False) if u > q + .04 else None
    vignette(c, .40)
def s_lawn(c, t, u, d):
    """He has a chair out. Behind him stands the other half."""
    q = on(over, 5); k = ease(ramp(u, q - .20, q + .32)); fl = flashes34(u, ((q + .10, 1.0), (q + .62, .6))); f = out_back(ramp(u, .02, .26), 1.4); sq = lm(u, .22, 8) * .06
    with cam(c, lerp(1.52, 1.0, k), lerp(420, 540, k), lerp(1010, 960, k), 0, lerp(-60, 0, k)):
        backwall34(c, t, fl, cover=.22 * k); (bolt34(c, 820, 600, 1120, 5, fl) if q + .08 < u < q + .28 else None); ground34(c, t, 1140); debris34(c, t, 1140, .6, items=('can', 'branch')); oval(c, 372, 1548, 240, 26); fillc(c, (0, 0, .05), .35); lounge34(c, 372, 1540 - 60 * (1 - f), 640 * (1 - sq), t, .84, mood='happy' if u < q + .8 else 'calm', hands=((-.40, -.47), (.40, -.47 - .30 * ease(ramp(u, .45, .62)) * (1 - ease(ramp(u, .95, 1.15))))), tilt=-.10 * ease(ramp(u, .45, .62)) * (1 - ease(ramp(u, .95, 1.15))))
        px = lerp(1400, 940, out_cubic(ramp(u, q - .25, q + .15))); pel34(c, px, 1560, 640, -1, t, .92, bill=.88, look=(-.4, 0) if u < q + .55 else (0, .3), lid=.46, blink=blink_(u, q + .52), brow=.4, tuft=-1)
    vignette(c, .40)
def s_half(c, t, u, d):
    """The same thing on the map: where his house is, and what is coming."""
    q1, q2 = on(half, 1), on(half, 7); qb = on(half, 10); R_ = 300; cy = 800; v = ease(ramp(u, q1 + .15, q2 + .22)); hy = lerp(-.60, .84, v) * R_
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 820, *quake(u, 12 * lm(u, q2 + .22, 7), 50)):
        coast34(c, 700 + hy - lerp(-.60, .84, 0) * R_, z=2); storm34(c, 540, cy, 2.0, t * 1.3); c.rectangle(-300, -300, W + 600, H + 600); fillc(c, (.06, .08, .26), .24); c.set_dash([24, 20]); line(c, [(540, cy + hy + 20), (540, cy + R_ * .96)], 9, PAPER, .9) if v < .9 else None; c.set_dash([]); home34(c, 540, cy + hy + 46, 176); ptop34(c, 540 + 116 * math.cos(-t * 1.5), cy - 20 + 96 * math.sin(-t * 1.5), 116, -t * 1.5, .4 * math.sin(t * 12), 1.0, t) if False else None
        wayarc34(c, 540, cy, R_ + 86, -.95, -2.19, ease(ramp(u, .05, .40)), PAPER, 30); wayarc34(c, 540, cy, R_ + 86, 2.19, .95, ease(ramp(u, qb - .08, qb + .34)), EMBER, 34 + 10 * lm(u, qb + .3, 6))
        if u < q2 + .30: pill(c, f'{int(round(40 * (1 - v)))} MIN', 752, cy + hy * .55 + 60, 66, out_back(ramp(u, q1 - .05, q1 + .18), 1.7) * (1 - ease(ramp(u, q2 + .16, q2 + .30))))
    vignette(c, .30)
def yard34(c, t, k=0.0, cover=.10, wind=0.0): backwall34(c, t, k, cover=cover, wind=wind); ground34(c, t, 1140); debris34(c, t, 1140, .6, items=('can', 'branch'))
def s_tell(c, t, u, d):
    """She says it as loud as she can."""
    q = on(tell, 1); o = ease(ramp(u, q - .16, q + .10)); w = ease(ramp(u, q - .1, q + .12)); j = 3 * math.sin(u * 60) * o
    with cam(c, lerp(1.10, 1.18, ease(u / d)), 560, 1080): yard34(c, t); oval(c, 380, 1548, 240, 26); fillc(c, (0, 0, .05), .35); lounge34(c, 350, 1540, 640, t, .84, mood='calm', look=(1, -.1), tilt=.06); pel34(c, 1010 + j, 1560, 700, -1, t, .95, bill=lerp(.7, .05, o), open_=o, stretch=.5 * o, wing=w * .8, look=(-1, 0), lid=.05, tuft=-1, brow=-.6)
    vignette(c, .38)
def s_silent(c, t, u, d):
    """From in there one sees best how well he understands."""
    q, q2 = on(tell, 6), on(tell, 9); o = ease(ramp(u, 0, .16)) * (1 - .92 * ease(ramp(u, d - .16, d))); z = lerp(150, 262, ease(ramp(u, .05, .75))); hx = 540 + 10 * math.sin(u * 2.2); hy = 850 + 8 * math.sin(u * 3); ct = q2 + .10; v = u - ct
    backwall34(c, t, 0); head(c, hx, hy, z, mood='happy' if u > ct + .55 else 'calm', look=(-.5, 0) if u < .55 else (.5, .2) if u < 1.0 else (0, .5), tilt=.10 * math.sin(u * 2.4), halo=False, blink=blink_(u, .95)); h_ = ease(ramp(u, ct - .42, ct - .10)) * (1 - ease(ramp(u, ct + .15, ct + .4))); bot = 1255; mx, my = lerp(1000, 730, h_), lerp(1300, 1040, h_)
    if h_ > .02: sleeve(c, (1010, 1330), (mx, my), 250, -1)
    inbill34(c, t, o, .86); bones34(c, 330, 1530 + 20 * math.sin(u * 2), 150, -.3 + .05 * math.sin(u * 3)); cy = min(1500, my - 10 + 1500 * max(0, v) ** 2) if v > 0 else my - 10
    if h_ > .3 or v > 0: k = max(0, v - .5); c.save(); c.translate(mx - 30 - 60 * clamp(max(0, v) * 2), cy); c.rotate(.3 + 5 * min(max(0, v), .55)); rrect_(c, -52, -52, 104, 104, 16, rgb('F2C27A'), 11, INK); [(c.new_path(), c.arc(a, b, 6, 0, 7), fillc(c, '9A6436')) for a in (-22, 0, 22) for b in (-22, 0, 22)]; c.restore()
    vignette(c, .42)
# ---------------- the other one ----------------
def s_outofwall(c, t, u, d):
    """Nobody comes out of there. Somebody comes out of there."""
    q = on(light, 2); v = ramp(u, q - .30, d + .1); s = lerp(80, 300, v ** 1.25); y = lerp(1128, 1236, v ** 1.25); x = lerp(600, 585, v); a = ease(ramp(u, q - .30, q + .10)); fl = flashes34(u, ((.25, .6),))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 1080):
        backwall34(c, t, fl, cover=.16); ground34(c, t, 1140); debris34(c, t, 1140, .6, items=('can',)); soft(c, 600, 1130, 300, 60, rgb('FFE6A8'), .35 * a); (ribbonline34(c, [(x + s * .02, y - s * .52), (x + s * .3, y - s * .10), (620, 1160), (606, 1126)], max(3, s * .022), t, a), carrier(c, x, y, s, t * 1.15, 1, -1, a, light=1.0)) if a > .02 else None
        oval(c, 226, 1616, 230, 26); fillc(c, (0, 0, .05), .35); lounge34(c, 226, 1608, 590, t, .80, mood='calm', blink=1, zz=1, tilt=-.20 + .03 * math.sin(t * 2), soda=False, hands=((-.36, -.20), (.34, -.20))); pel34(c, 1010, 1660, 640, -1, t, .95, bill=1.12, look=(-1, -.1), lid=.40 if u < q + .05 else .0, blink=blink_(u, q + .62), brow=0 if u < q + .05 else -1.0, stretch=.7 * ease(ramp(u, q, q + .25)), tuft=-1)
    vignette(c, .42)
def s_tie(c, t, u, d):
    """A red ribbon, and the door stays open."""
    q = on(light, 15); k = ramp(u, q - .02, q + .18); px, py = HX - 247 * .98, HY - 248 * .98; b = .5 * ease(ramp(u, .1, .4)) * (1 - .6 * ease(ramp(u, q + .2, d)))
    with cam(c, lerp(1.62, 1.72, ease(u / d)), 350, 985, 90, -60):
        front34(c, t, open_=1.0, ribbon=k, bowk=max(.02, out_back(k, 2)), glow_=.0, stuff=False); g = c; X, Y = 196, HY - 98 * .98 + 2; ribbonline34(c, [(X, Y - 118), (X - 60, Y - 40), (X - 60, Y + 20), (X - 170, Y + 60)], 5, t); carrier(c, X, Y, 268, t, 0, 1, 1.0, light=1.0, bend=b, reach=(px - 6, py + 4 + 5 * math.sin(u * 22) * (u < q)))
    c.rectangle(0, 0, W, H); fillc(c, rgb('FFD98A'), .05); vignette(c, .44)
def dimhouse34(c, t, z=1.9):
    with cam(c, z, 330, 960, 160, -40): front34(c, t, open_=1.0, ribbon=1, stuff=False)
    c.rectangle(0, 0, W, H); fillc(c, (.03, .04, .12), .55)
def s_looks(c, t, u, d):
    k = ease(ramp(u, .0, .42)); dimhouse34(c, t)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 800): shh34(c, 560, 800, 112, t, 0, 1.0, lerp(-1.5, 0, k))
    vignette(c, .46)
def s_shh(c, t, u, d):
    """As if you could talk."""
    q1, q2 = on(light, 24), on(light, 27); dimhouse34(c, t, 2.4)
    with cam(c, lerp(1.0, 1.12, ease(u / d)), 540, 760): shh34(c, 540, 760, 176, t, ramp(u, q1 - .08, q2 + .12))
    vignette(c, .46)
def s_glance(c, t, u, d):
    """He, or him?"""
    lk = (0, 0) if u < .16 else (-1, .25) if u < .40 else (.9, 0)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 760):
        with cam(c, 1.5, 540, 760): eye34(c, t, 0)
        c.rectangle(-200, 1300, W + 400, 800); fillc(c, '141A44'); glow(c, 1080, 760, 900, rgb('FFD98A'), .30); pbust34(c, 540, 700, 250, t, 1.0, look=lk, lid=0, tuft=1, brow=-1.0)
    vignette(c, .40)
# ---------------- half past two ----------------
def s_stars(c, t, u, d):
    """Straight up. The hole in the ceiling moves on."""
    q = on(stars, 5); k = ease(ramp(u, .02, d + .25)); R = random.Random(5); cy = lerp(760, -60, k); cx = lerp(560, 330, k); fl = flashes34(u, ((q + .05, .8),))
    with cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 860):
        c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '060A26'), (.6, '142058'), (1, '2A3A86'))); c.fill()
        for i in range(240): x, y, r_ = R.uniform(-100, W + 100), R.uniform(-100, 1500), R.random() ** 3; c.new_path(); c.arc(x, y, 1.6 + 4.2 * r_, 0, 7); fillc(c, (1, 1, .95), (.45 + .55 * R.random()) * (.75 + .25 * math.sin(t * 3 + i)))
        storm34(c, cx, cy, 3.1, t * .9, .30, kind='night'); (c.rectangle(-300, -300, W + 600, H + 600), fillc(c, (.86, .84, 1), .30 * fl)) if fl > .02 else None
        for i in range(16): v = clamp(u * .62 - .05 * (i % 5)); a = i * 2.4; bird34(c, cx + 150 * math.cos(a) * (1 + v) + 100 * v, cy + 230 * math.sin(a) + 60, 20 + 5 * (i % 3), t * 11 + i, 'E6EAFF', .95)
    vignette(c, .40)
def s_photo(c, t, u, d):
    """He smiles for it."""
    q = on(stars, 11) + .16; fl = lm(u, q, 7); z = 1.0 + .03 * (u > q)
    with cam(c, lerp(1.0, 1.04, min(1, u / q)) if u < q else 1.04, 540, 900, rot=0 if u < q else -.035):
        backwall34(c, t if u < q else START['s_photo'] + q, .35, cover=.85, wind=.35 * ramp(u, 0, q)); ground34(c, t, 1140); pbust34(c, 836, 740, 118, t, .97, look=(-.2, .1) if u < q else (0, 0), lid=.50, tuft=1 if u < q - .3 else .3); bust(c, 380, 990, 196, t, hands=((-1.55, 1.62 + .06 * math.sin(u * 14) * (u < q)), None), bends=(-1, -1), mood='happy', halo=False, tilt=-.08)
        if u > q: c.rectangle(-60, -100, W + 120, H + 200); c.set_source_rgb(*PAPER); c.set_line_width(150); c.stroke(); line(c, [(15, -40), (15, H + 40)], 10, INK); line(c, [(W - 15, -40), (W - 15, H + 40)], 10, INK)
    if u < q:
        for sx in (0, 1):
            for sy in (0, 1): x, y = (90, 990)[sx], (400, 1230)[sy]; a, b = (1, -1)[sx], (1, -1)[sy]; line(c, [(x, y + b * 90), (x, y), (x + a * 90, y)], 10, PAPER, .9)
        c.new_path(); c.arc(936, 1186, 13, 0, 7); fillc(c, 'F0283C', 1.0 if (u * 3) % 1 < .5 else .2) if False else None
    if fl > .02: c.rectangle(0, 0, W, H); fillc(c, (1, 1, 1), min(1, 1.15 * fl))
    vignette(c, .30)
def s_snap(c, t, u, d):
    """SNAP."""
    q = here(hat.t1) + .04; dn = ease(ramp(u, 0, q)); up = ease(ramp(u, q + .08, q + .42)); hx, hy = 540, 1090; py = lerp(230, 596, dn) - 226 * up; sh = quake(u, 16 * lm(u, q, 8))
    with cam(c, lerp(1.0, 1.08, ease(ramp(u, 0, q))) + .03 * lm(u, q, 8), 540, 860, *sh):
        backwall34(c, t, 0, cover=.7, wind=.3); ground34(c, t, 1140); got = u > q + .10; [line(c, [(540 + kk * 92, 1210), (540 + kk * 132, 1990)], 26, SUN) for kk in ()]
        bust(c, hx, hy, 190, t, hands=((-1.45, lerp(2.4, -.4, ease(ramp(u, q + .16, q + .34)))), (1.45, lerp(2.4, -.4, ease(ramp(u, q + .16, q + .34))))), mood='calm' if u < q else 'shock', look=(0, -.2) if u < q else (0, -1), halo=False) if not got else bare34(lambda: bust(c, hx, hy, 190, t, hands=((-1.45, lerp(2.4, -.4, ease(ramp(u, q + .16, q + .34)))), (1.45, lerp(2.4, -.4, ease(ramp(u, q + .16, q + .34))))), mood='shock', look=(0, -1), halo=False))
        if got: [(c.new_path(), c.arc(hx + a * 190, hy + b * 190, r_ * 190, 0, 7), fillc(c, CRATER)) for a, b, r_ in ((-.30, -.62, .17), (.26, -.74, .11), (.42, -.44, .09))]
        pface34(c, 540 + 6 * math.sin(u * 30) * (u > q), py, 168, t, (0, .8) if u < q + .2 else (0, 0), .20 if u < q else .50, blink_(u, .45), .6, .98, neck=False, hat=1 if got else 0, pouch=.35 + .5 * up, bill=1.0)
    soundword(c, 'SNAP', 846, 560, 140, SUN, u - q, .8, 40, -60, .12) if u > q else None; vignette(c, .36)
def leaves34(c, t, n=16, v=1500, seed=3, y0=400, y1=1500):
    R = random.Random(seed)
    for i in range(n): sp = v * R.uniform(.7, 1.3); x = (R.uniform(0, 1500) + t * sp) % 1500 - 200; y = R.uniform(y0, y1) + 60 * math.sin(t * 5 + i); oval(c, x, y, 20, 10, t * 9 + i); fill_stroke(c, rgb(('5C8A5A', 'C98A4A', '3E7A5E')[i % 3]), 5, INK)
def s_chase(c, t, u, d):
    """Now he runs."""
    ph = u * 15; X = 640 * u
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 1000, 0, 5 * abs(math.sin(ph))):
        with cam(c, 1.0, 540, 900): backwall34(c, t, flashes34(u, ((.35, .7),)), cover=.75, wind=.7, pines=False)
        c.rectangle(-300, 1096, W + 600, 90); fillc(c, TD34['storm']['far']); [lpine34(c, (i * 118 - X * .55) % 1500 - 200, 1150, 330 + 50 * (i % 3), .34, TD34['night']['pine'], i, i % 5 == 2, t, 1.4) for i in range(12)]; ground34(c, t, 1140, puddles=False); [(oval(c, x, y, a, a * .16), fillc(c, 'A9B6F6', .5)) for i, (y, a) in enumerate(((1270, 130), (1600, 190), (1440, 150))) for x in [(i * 600 - X) % 1700 - 300]]
        R = random.Random(2); [line(c, [(x, y), (x + 190, y + 40)], 4, rgb('C6D2FF'), .4) for x, y in [((R.uniform(0, 1500) + t * 2600) % 1500 - 200, R.uniform(300, 1600)) for _ in range(46)]]
        oval(c, 570, 1412, 160, 18); fillc(c, (0, 0, .05), .35); pel34(c, 556 + 14 * math.sin(u * 5), 1404, 520, 1, t, .96, bill=.02, hat=1, walk=ph, stretch=.5, lid=.36, look=(-.6, 0), lean=.10, tuft=.9, hatrot=.1); f1, f2 = (.17 * math.cos(ph), -.12 * max(0, math.sin(ph))), (-.17 * math.cos(ph), -.12 * max(0, -math.sin(ph))); oval(c, 170, 1412, 130, 16); fillc(c, (0, 0, .05), .35); him34(c, 160, 1404, 540, t, True, 1, feet=(f1, f2), hands=((.24, -.12 + .03 * math.sin(ph * 2)), (.34, -.03 + .03 * math.sin(ph * 2 + 1))), lean=.22, mood='cross', look=(1, 0), talk=.7)
        leaves34(c, t)
    vignette(c, .40)
def s_floor(c, t, u, d):
    """The way there, and why it is the right one."""
    q1, q2, q3 = on(run, 5), on(run, 9), on(run, 15); way = lerp(0, .34, ease(ramp(u, 0, q1 + .2))) + .26 * ease(ramp(u, q1 + .3, q2 + .2)) + .40 * ease(ramp(u, q2 + .25, q3 + .30)); hot = ramp(u, q2 - .35, q2 - .1) * (1 - ramp(u, q3 - .2, q3 + .1)); good = ease(ramp(u, q3 - .05, q3 + .25)); k = out_back(ramp(u, 0, .22), 1.1)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 820): c.rectangle(-300, -300, W + 600, H + 600); lgrad(c, 0, 0, 0, H, ((0, '1A2352'), (1, '0E1434'))); c.fill(); [line(c, [(-200 + 140 * i, -200), (-200 + 140 * i, H + 200)], 3, rgb('4C58A6'), .25) for i in range(12)]; [line(c, [(-200, -200 + 140 * i), (W + 200, -200 + 140 * i)], 3, rgb('4C58A6'), .25) for i in range(17)]; plan34(c, 540, 840, 1.02, k, 1, hot, way, t, good); tick_(c, 700, 610, 62, u - q3 - .28)
    vignette(c, .30)
def tubpel(t, **k): return lambda c, T: pel34(c, 700, T + 172, 640, -1, t, .95, legs=False, tuft=k.pop('tuft', -.6), **k)
def s_tub(c, t, u, d):
    """No window, the lowest floor, and full of water."""
    q = .13; fall = clamp(u / q); sp = lm(u, q, 3.2); ty = lerp(-700, 0, fall ** 1.6); k = on(run, 19)
    with cam(c, lerp(1.05, 1.10, ease(u / d)), 560, 1050, *quake(u, 12 * lm(u, q, 7))):
        bath34(c, t, .92); x0 = lerp(-160, 186, out_cubic(ramp(u, .22, .52))); oval(c, x0, 1404, 120, 16); fillc(c, (0, 0, .05), .3)
        him34(c, x0, 1398, 560, t, True, 1, hands=((-.16, .20), (.20, .16)) if u < .8 else ((-.16, .20), (.34, -.06)), mood='cross' if u > .6 else 'shock', look=(1, -.1), lean=.05 + .05 * math.sin(u * 9) * (u < 1), talk=.5 * (.3 < u < .8))
        tub34(c, 660, 1420, 700, t, .96, 1.4 * sp + .12, inside=lambda c_, T: pel34(c_, 552, T + 168 + ty, 550, 1, t, .97, legs=ty < -60, bill=.16, hat=1, tuft=.5, lid=.45 if u > q + .3 else 0, look=(-.7, 0), blink=blink_(u, .82), stretch=.2)); duck34(c, 930, 1420 - 700 * .43 - 16 + 8 * math.sin(u * 8) - 150 * sp * max(0, math.sin((u - q) * 5)), 44, .96, .3 * math.sin(u * 7))
        if u > q: R = random.Random(4); [(c.new_path(), c.arc(640 + a * 320 * (1 + v * 1.5), 1126 - b * 640 * v + 1400 * v * v, r_ * (1 - .4 * v), 0, 7), fill_stroke(c, rgb('9CD4F2'), 7, INK)) for a, b, r_, w_ in [(R.uniform(-1, 1), R.uniform(.7, 1.7), R.uniform(9, 26), R.uniform(-.10, .14)) for _ in range(34)] for v in [u - q - w_] if 0 < v < .75]
    tick_(c, 540, 470, 74, u - k + .05); vignette(c, .34)
def s_hit(c, t, u, d):
    """The other way."""
    q = .06; a = 15 * math.exp(-u * .7); w = ease(ramp(u, 0, .22)); qh = on(hit, 6); fl = flashes34(u, ((.10, 1.0), (qh, .9), (qh + .75, .6)))
    with cam(c, lerp(1.08, 1.14, ease(u / d)), 540, 960, *quake(u, a + 10 * lm(u, qh, 5), 47), rot=.012 * w + .006 * math.sin(u * 23)):
        front34(c, t, 'storm', fl, wind=1.0 * w, ribbon=1); R = random.Random(int(t * 30)); [line(c, [(x, y), (x + 230, y + 56)], R.uniform(4, 8), rgb('C6D2FF'), R.uniform(.25, .6)) for x, y in [(R.uniform(-300, W + 100), R.uniform(-100, 1800)) for _ in range(100)]]
        v = u * 1.5; X = -300 + 1650 * ramp(u, .25, 1.05); (c.save(), c.translate(X, 1010 - 420 * math.sin(math.pi * ramp(u, .25, 1.05)) + 130), c.rotate(u * 9), deck34(c, 0, 150, 320, .75), c.restore()) if .2 < u < 1.1 else None; leaves34(c, t, 22, 2300, 7)
    soundword(c, 'WHAM', 560, 560, 190, PAPER, u - qh + .03, .8, 30, -30, -.08) if u > qh - .03 else None; vignette(c, .46)
def s_notyet(c, t, u, d):
    """Every time he reaches for it, it is somewhere else."""
    q1, q2 = on(hit, 10), on(hit, 12); a = 4 + 5 * abs(math.sin(u * 2)); r1 = ease(ramp(u, q1 - .30, q1 + .06)); away = ease(ramp(u, q1 + .02, q1 + .26)); no = ease(ramp(u, q2 - .05, q2 + .15))
    with cam(c, lerp(1.18, 1.26, ease(u / d)), 540, 1010, *quake(u, a, 43)):
        bath34(c, t, .62, dust=1.0, sway=2 * math.sin(u * 5)); c.save(); c.translate(190, 1396); glow(c, 0, -120, 620, rgb('FFE9A8'), .42); c.restore(); hx, hy = 330, 1396; rr_ = r1 * (1 - .5 * no); arm_ = (lerp(.20, .40, rr_), lerp(.16, -.20, rr_)); him34(c, hx, hy, 590, t, True, 1, hands=((-.14, .20), arm_), mood='cross' if u < q2 else 'sad', look=(1, -.3), lean=.06 * r1, talk=.6 * (.1 < u < q1))
        tub34(c, 730, 1420, 700, t, .84, .55, inside=lambda c_, T: pel34(c_, 748, T + 178, 640, -1, t, .88, legs=False, bill=lerp(.14, -.62, away), hat=1, tuft=-.5, lid=lerp(.40, 1.0, no), look=(-1, .2), stretch=.7 * away, hatrot=.25 + .1 * math.sin(u * 9), brow=.3 + .7 * no)); duck34(c, 985, 1420 - 301 - 14 + 10 * math.sin(u * 7), 44, .84, .35 * math.sin(u * 6)); torch(c, 120, 1330, 210, -1.45, 1.0, 0, .2, .9)
    vignette(c, .54)
# ---------------- morning ----------------
def s_open(c, t, u, d):
    """From inside. Nothing is left of it but the light."""
    q = on(sun, 1); k = ease(ramp(u, .10, .95)); w = 400 * k; x0, y0, y1 = 540, 430, 1330
    c.rectangle(0, 0, W, H); fillc(c, '1C1A36'); [line(c, [(0, 120 + 150 * i), (W, 120 + 150 * i)], 5, (.05, .05, .12), .7) for i in range(9)]; c.rectangle(0, y1, W, H); lgrad(c, 0, y1, 0, H, ((0, '4A3A52'), (1, '241E3C'))); c.fill(); gd = SUNNY[0]
    c.save(); c.rectangle(x0 - 210, y0, 420, y1 - y0); c.clip(); c.save(); c.translate(540, 870); c.scale(.74, .74); c.translate(-540, -930); wide34(c, t, .55); c.restore(); c.restore()
    dw = 420 * math.cos(1.50 * k); sk = 46 * math.sin(1.50 * k); poly(c, [(x0 - 210, y0), (x0 - 210 + dw, y0 - sk), (x0 - 210 + dw, y1 + sk), (x0 - 210, y1)]); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_stroke(c, mix(rgb('5A4A62'), rgb('F2DFB4'), .45 * k), 14, INK); c.rectangle(x0 - 210, y0, 420, y1 - y0); c.set_source_rgb(*rgb('0E0D22')); c.set_line_width(34); c.stroke()
    g = cairo.LinearGradient(0, y1, 0, H); g.add_color_stop_rgba(0, 1, .84, .52, .85 * k); g.add_color_stop_rgba(1, 1, .84, .52, .05 * k); r0 = x0 - 210 + dw; poly(c, [(max(r0, x0 - 210) if k < .98 else x0 - 210, y1), (x0 + 210, y1), (x0 + 520, H), (lerp(x0 + 400, x0 - 520, k), H)]); c.set_source(g); c.fill(); glow(c, 600, 900, 900, rgb('FFD98A'), .45 * k)
    him34(c, 336, 1440, 640, t, True, 1, hands=((-.15, .19), (.17, .17)), mood='calm', look=(.6, -.2), sun=gd); pel34(c, 800, 1452, 600, -1, t, .92, bill=1.08, hat=1, tuft=-.9, lid=.2, look=(-.4, -.5), blink=blink_(u, q + .55), hatrot=.5); vignette(c, .50)
def s_sky(c, t, u, d):
    """All the way down."""
    q1, q2 = on(sun, 8), on(sun, 13); k = ease(ramp(u, .15, q2 + .5)); up = ramp(u, 0, d); z = lerp(3.0, 1.0, k); X, Y = 296, 1206; S_ = .44
    with cam(c, z, lerp(332, 540, k), lerp(864, 860, k), 0, lerp(120, 0, k)):
        wide34(c, t, .35 + .65 * up); house34(c, X, Y, S_, t, 'dawn', 1.0, 1, .10 * math.sin(t)); him34(c, X + 150, Y + 44, 150, t, True, 1, hands=((-.28, -.30), (.28, -.30)) if u < 2.6 else ((-.15, .19), (.15, .19)), mood='happy'); br = ease(ramp(u, q1 + .2, q1 + .8)) * (1 - ease(ramp(u, q2 + .2, q2 + .9))); px, py = X + 34, Y - 836 * S_ + 4; pel34(c, px, py, 150, 1, t, 1.0, bill=.34 - .2 * br, look=(1, 0), lid=.2 + .7 * br, wear=1, stretch=.8 * br)
        flockx = 640; [bird34(c, flockx + 40 * i + 60 * up, 560 + 14 * abs(i - 3) - 40 * up, 14, t * 7 + i, '5A5A8E', .8) for i in range(7)]
    vignette(c, .16, (.3, .15, .1))
DEP34, NB1, NB2 = 5, 9, 17
def deputy34(c, x, y, s, lit=1.0, **k): r = folk26(c, x, y, s, DEP34, shirt='C9B48A', pants='5A4E3E', lit=lit, hat=lambda c_, a, b, q, l: hathat26(c_, a, b, q, l), **k); sh = r['shoulder']; q = s * .022; c.save(); c.translate(sh[0] + s * .036, sh[1] + s * .10); [c.line_to(q * (1 if i % 2 == 0 else .45) * math.cos(-math.pi / 2 + i * math.pi / 5), q * (1 if i % 2 == 0 else .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]; c.close_path(); fill_stroke(c, SUN, s * .008, INK); c.restore(); return r
def mug34(c, x, y, s, col): rr(c, x - s * .5, y - s * .6, s, s * 1.1, s * .16); fill_stroke(c, rgb(col), s * .13, INK); c.new_path(); c.arc(x + s * .62, y - s * .05, s * .26, -1.4, 1.4); c.set_source_rgb(*INK); c.set_line_width(s * .13); c.stroke()
def s_crowd(c, t, u, d):
    """Everybody listens. Nobody turns round."""
    w = math.sin(u * 8.5); q = on(rob, 2)
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 560, 1000):
        backwall34(c, t, 0, 'dawn'); ground34(c, t, 1140, 'dawn'); c.save(); house34(c, 250, 1170, .66, t, 'dawn', 1.0, 1); c.restore(); debris34(c, t, 1140, 1.0, items=('can',))
        [(oval(c, x, y, 74, 11), fillc(c, (.1, .1, .1), .22)) for x, y in ((120, 1372), (330, 1410), (610, 1384), (760, 1372))]; r = folk26(c, 120, 1370, 500, NB1, lit=1.0, hands=((-.13, .25), (.17, .09)), mood='calm', look=(1, 0), talk=0); mug34(c, r['shoulder'][0] + 500 * .19, r['shoulder'][1] + 500 * .06, 44, 'E8674F'); him34(c, 330, 1408, 500, t, True, 1, hands=((-.22, -.06 + .05 * w), (.36, -.10 - .05 * w)), mood='cross', look=(1, 0), talk=.4 + .5 * abs(w)); deputy34(c, 612, 1382, 545, hands=((-.17, .12), (.10, .10 + .008 * math.sin(u * 40))), look=(-1, .1), facing=-1); bx, by = 612 - 545 * .15, 1382 - 545 * .60; c.save(); c.translate(bx + 20, by + 14); c.rotate(-.16); rrect_(c, -38, -48, 76, 92, 6, PAPER, 7, INK); [line(c, [(-24, -24 + 18 * i), (24, -24 + 18 * i)], 4, INK, .5) for i in range(3)]; c.restore()
        P = [(890, 1420), (890, 1180)]; line(c, P, 44, INK); line(c, P, 24, rgb('B98A5E')); rr(c, 800, 1090, 210, 104, 50); fill_stroke(c, rgb('5A78C8'), 12, INK); text(c, '34', 902, 1162, 62, PAPER); poly(c, [(998, 1096), (998, 1030), (1040, 1030), (1040, 1058), (1006, 1058)]); fill_stroke(c, rgb('F0283C'), 8, INK); pel34(c, 912, 1092, 470, -1, t, 1.0, bill=.98, wear=1, look=(-.5, 0) if u < .7 else (.2, 0), lid=.45, blink=blink_(u, .72), brow=.5)
    vignette(c, .16)
def s_sketch(c, t, u, d):
    k = ramp(u, -.25, .55); b = out_back(ramp(u, 0, .2), 1.1)
    with cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 800):
        backwall34(c, t, 0, 'dawn'); ground34(c, t, 1140, 'dawn'); c.rectangle(-200, -200, W + 400, H + 400); fillc(c, 'FFF3D6', .30); sketch34(c, 540, lerp(1500, 800, b), 1.10, k, -.03); P = (540 + 90 * math.sin(u * 31), 900 + 70 * math.sin(u * 23)) if k < .98 else (790, 1080); pencil_ = lambda x, y: (c.save(), c.translate(x, y), c.rotate(-.8), rr(c, 0, -17, 230, 34, 6), fill_stroke(c, rgb('FFC93D'), 9, INK), poly(c, [(0, -17), (-46, 0), (0, 17)]), fill_stroke(c, rgb('F4DDB8'), 8, INK), c.restore()); pencil_(*P)
        for x, a in ((206, .25), (880, -.25)): c.new_path(); c.arc(x, lerp(1900, 1168, b), 62, 0, 7); fill_stroke(c, rgb('E3AE86'), 15, INK)
    vignette(c, .16)
def s_ribbon(c, t, u, d):
    """It is the same red."""
    q = on(ask, 4); k = ease(ramp(u, q - .35, q + .05)); lit = 1.0; pull = .03 * math.sin(u * 5)
    with cam(c, lerp(1.0, 1.08, ease(u / d)), 470, 860):
        c.rectangle(-300, -300, W + 600, H + 600); fillc(c, 'A9CBE0'); [line(c, [(-300, 60 + 118 * i), (W + 300, 60 + 118 * i)], 7, INK, .30) for i in range(16)]; c.rectangle(-300, 1420, W + 600, 900); lgrad(c, 0, 1420, 0, H, ((0, 'D9CBBE'), (1, 'A8968E'))); c.fill(); line(c, [(-300, 1420), (W + 300, 1420)], 14, INK); [line(c, [(540 + (x - 540) * .8, 1424), (540 + (x - 540) * 1.3, H + 60)], 6, INK, .35) for x in range(-100, 1300, 180)]
        rrect_(c, 420, -200, 900, 1630, 10, rgb('F2DFB4'), 18, INK); [rrect_(c, 560, y, 640, h, 10, rgb('EAD39E'), 9, mix(rgb('F2DFB4'), INK, .45)) for y, h in ((120, 520), (900, 420))]; rrect_(c, 286, -200, 92, 1640, 4, rgb('F4EEE2'), 17, INK); c.new_path(); c.arc(500, 800, 50, 0, 7); fill_stroke(c, SUN, 15, INK); [print29(c, 150 + 150 * i, 1560 + 62 * (i % 2) + 16 * i, 62, 1.35, 1 if i % 2 else -1, None, .55) for i in range(5)]
        gx, gy = lerp(1500, 880, k), 560; feather34(c, gx - 30, gy - 262, 150, -1.1); bust(c, gx, gy, 190, t, hands=(None, None), mood='calm', look=(-1, .7), halo=False, blink=blink_(u, q + .5)); bow(c, 500, 806, 250, t, .20, 1.0); sleeve(c, (gx - 160, gy + 330), (lerp(960, 640, k), lerp(1100, 860, k)), 170, -1)
    vignette(c, .20, (.3, .15, .1))
def s_asks(c, t, u, d):
    """The only witness."""
    q = on(ask, 12); k = out_back(ramp(u, q - .35, q - .10), 1.6); sw = .05 * math.sin(u * 7)
    with cam(c, lerp(1.14, 1.20, ease(u / d)), 540, 1010):
        backwall34(c, t, 0, 'dawn'); ground34(c, t, 1140, 'dawn'); debris34(c, t, 1140, 1.0, items=('branch',)); [(oval(c, x, 1408, 130, 15), fillc(c, (.1, .1, .1), .22)) for x in (262, 880)]; r = him34(c, 262, 1404, 620, t, False, 1, hands=((-.14, .20), (.34, .02 + .02 * math.sin(u * 7))), mood='calm', look=(1, -.1), lean=.08, talk=.7 * (u < on(ask, 14) + .2) * abs(math.sin(u * 16)), feet=((-.10, 0), (.10, 0))); hd = r['head']; feather34(c, hd[0] - 6, hd[1] - 620 * .185 * 1.42, 78, -1.1); bow(c, 262 + 620 * .345, 1404 - 620 * .50, 92, t, .4, 1.0); pel34(c, 920, 1412, 640, -1, t, 1.0, bill=.92, look=(-1, 0) if u < q + .3 else (-.2, .4), lid=.45, blink=blink_(u, q + .36), tuft=-.9, brow=.3)
        if k > .03: c.save(); c.translate(560, 632); c.scale(k, k); path(c, ('M', -40, 96), ('L', -120, 176), ('L', 30, 104), 'Z'); fill_stroke(c, PAPER, 13, INK); rr(c, -190, -112, 380, 224, 96); fill_stroke(c, PAPER, 13, INK); path(c, ('M', -60, 92), ('L', -100, 146), ('L', 24, 92), 'Z'); fillc(c, PAPER); glow(c, -64, -4, 110, SUN, .75); lantern(c, -64, 18, 118, 1.0); text(c, '?', 84, 52, 170, INK); c.restore()
    vignette(c, .16, (.3, .15, .1))
def mirror34(t, k):
    """What is in her eye: a small light, and a finger."""
    def f(c): c.save(); c.new_path(); c.arc(0, 0, .74, 0, 7); c.clip(); c.rectangle(-1, -1, 2, 2); fillc(c, (.04, .05, .14)); shh34(c, 0, -.12, .17 * k, t, 1.0); c.restore(); c.new_path(); c.arc(.40, -.40, .09, 0, 7); fillc(c, (1, 1, 1), .9)
    return f
def s_saw(c, t, u, d):
    """It is still in there."""
    q = on(ask, 18); k = ease(u / d)
    with cam(c, lerp(2.6, 4.3, k), 540 - .52 * 250, 700 - .1 * 250, lerp(110, 130, k), lerp(130, 150, k)):
        c.rectangle(0, 0, W, H); fillc(c, 'FFC9A2'); pface34(c, 540, 700, 250, t, (0, 0), .05, 0, -.9, 1.0, brow=-.7, spark=mirror34(t, lerp(.9, 1.15, k)))
    vignette(c, .34, (.2, .1, .1))
def s_end(c, t, u, d):
    """No comment."""
    q = on(ask, 22); b = ease(ramp(u, d - .5, d))
    with cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        backwall34(c, t, 0, 'dawn', pines=False); [lpine34(c, x, 1180, h_, -.05, TD34['dawn']['pine'], i, False, t) for i, (x, h_) in enumerate(((60, 380), (190, 300), (900, 330), (1030, 420)))]; ground34(c, t, 1160, 'dawn', False); pbust34(c, 540, 856, 236, t, 1.0, look=(0, .1), lid=.50, blink=blink_(u, q + .36), tuft=-.9)
    vignette(c, .16, (.3, .15, .1))

SHOTS = [(0, s_eye), (hook.at(8) - .07, s_plan), (hook.at(12) - .07, s_pelican), (eye.t0 - .06, s_calm), (eye.at(6) - .06, s_everest), (eye.at(12) - .07, s_move), (title.t0 - .36, s_title), (house.t0 - .10, s_over), (house.at(7) - .08, s_door), (house.at(10) - .06, s_that), (over.t0 - .10, s_lawn), (half.t0 - .07, s_half), (tell.t0 - .07, s_tell), (tell.at(3) - .08, s_silent), (light.t0 - .12, s_outofwall), (light.at(10) - .07, s_tie), (light.at(16) - .07, s_looks), (light.at(20) - .06, s_shh), (light.t1 + .10, s_glance), (stars.t0 - .08, s_stars), (stars.at(8) - .07, s_photo), (hat.t0 - .08, s_snap), (run.t0 - .10, s_chase), (run.at(3) - .08, s_floor), (run.at(16) - .10, s_tub), (hit.t0 - .10, s_hit), (hit.at(7) - .08, s_notyet), (sun.t0 - .35, s_open), (sun.at(3) - .10, s_sky), (rob.t0 - .08, s_crowd), (rob.at(3) - .06, s_sketch), (ask.t0 - .06, s_ribbon), (ask.at(8) - .07, s_asks), (ask.at(15) - .14, s_saw), (ask.at(19) - .12, s_end)]
START.update({f.__name__: a for a, f in SHOTS}); STARTS = [a for a, _ in SHOTS] + [TOTAL]; cut_('ask', TOTAL - .98); cut_('hit', sun.t0 - .37); cut_('light', light.t1 + .09); [ch.__setitem__('t1', q) for ch in CH for q in STARTS if ch['words'][-1][2] - .02 < q < ch['t1']]
NOCLOCK = {'s_title', 's_plan'}; GOLDFACE = {'s_sky', 's_crowd', 's_sketch', 's_ribbon', 's_asks', 's_saw', 's_end'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; u = t - STARTS[i]; SUNNY[0] = 1.0 if nm in GOLDFACE else ease(ramp(u, .45, 1.15)) if nm == 's_open' else 0.0
    c.save(); f(c, t, u, STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: a = {'s_hit': 6, 's_notyet': 2}.get(nm, 0); dx, dy = quake(t, a); c.save(); c.translate(dx, dy); night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in ('s_open', 's_sky') else 0); c.restore()
    night_tag(c, NIGHT); draw_caption(c, CH, t, CAP_Y); (follow_button(c, t - TOTAL + 1.0) if t > TOTAL - 1.0 else None)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep34_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'words': [print(k, [(i, w[0]) for i, w in enumerate(L[k].words)]) for k, _, _ in PLAN]
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
