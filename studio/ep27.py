"""Episode 27. The crust in a corn bin breaks, the power goes out one second before it is too late, and somebody at the hatch says the right thing all night long. At sunrise the fire chief says the same words in the same voice: the other one is Carl, a crow, and Carl only says what he has heard before. Facts: facts_ep27.md
python3 ep27.py sheet 0.. | at out.jpg 1.2 3 | render out.mp4 a b | shots"""
import sys
from assets_bin import *
from assets_search import bubble18

PLAN = [('hook', .10, .10), ('call', .05, .20), ('crust', .05, .22), ('fast', .05, .60), ('title', .05, .34), ('v1', .22, .30), ('who', .05, .22), ('v2', .08, .20), ('arms', .05, .26), ('ask', .05, .14), ('v3', .14, .34), ('name', .05, .14), ('v4', .14, .52), ('three', .05, .16), ('v5', .14, .34), ('gone', .05, .52), ('sun', .05, .24), ('c1', .12, .16), ('c1b', .06, .20), ('n1', .05, .14), ('c2', .06, .26), ('v6', .20, .34), ('c3', .05, .16), ('n2', .05, .12), ('c4', .06, .22), ('n3', .05, .34), ('end', .12, .46)]
L, TOTAL = timeline('ep27', PLAN); TOTAL = round(TOTAL * 30) / 30; CH = caption_chunks(L); hook, call, crust, fast, title, v1, who, v2, arms, ask, v3, name, v4, three, v5, gone, sun, c1, c1b, n1, c2, v6, c3, n2, c4, n3, end = [L[k] for k, _, _ in PLAN]
CH = [ch for ch in CH if ch['key'] != 'title']; SAY['voice'] = SAY['chief'] = rgb('9CC8FF')      # the same colour on purpose
M0, M1 = 1026, 1904      # 5:06 PM; 7:44 AM, sunrise in Page County, Iowa, on Jan 6
CLOCK = clock([(0, 1026), (call.t1, 1027), (crust.t1, 1028), (fast.t1, 1029), (title.t1, 1031), (who.t0, 1033), (arms.t1, 1037), (ask.t0 - .10, 1038), (ask.t0 - .05, 1041), (v3.t1, 1042), (name.t0 - .05, 1043), (name.t0 + .30, 1287), (v4.t1 + .4, 1289), (three.t0 - .05, 1290), (three.at(1) + .25, 1620), (v5.t1, 1622), (gone.t0 - .05, 1623), (gone.at(1) + .25, 1740), (gone.t1 + .4, 1741), (sun.t0 - .05, 1742), (sun.t0 + .30, 1904), (TOTAL, 1922)])
_now = ['']
def on(l, i): return l.at(i) - START[_now[0]]
def here(x): return x - START[_now[0]]
def lm(t, a, b, k=1.0): return k * math.exp(-(t - a) * b) if t > a else 0
# ---------------- the crust ----------------
def s_solid(c, t, u, d):
    """The first picture shows all of it: him, the crust, and nothing under it."""
    x = lerp(446, 548, ease(clamp(u / (d - .10)))); f = u * 9; mv = 1 if u < d - .12 else 0
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 900): cut27(c, t, lambda c: heropack(c, x, CR27 + 5, 390, t, mood='smug', look=(.6, .2), feet=((-.11 * math.cos(f) * mv - .05 * (1 - mv), -.045 * max(0, math.sin(f)) * mv), (.11 * math.cos(f) * mv + .07 * (1 - mv), -.045 * max(0, -math.sin(f)) * mv)), hands=((-.15 - .05 * math.sin(f), .16), (.15 + .05 * math.sin(f), .16))), .10 + .22 * u / d, light=1)
    vignette(c, .22)
def s_dont(c, t, u, d):
    """One more step."""
    b = on(hook, 6); k = lerp(.10, .75, ease(ramp(u, 0, d))); z = lerp(1.50, 1.70, ease(u / d)); st = ease(ramp(u, .05, b)); sh = lm(u, b, 12, 9)
    with Cam(c, z, 548, 760, dy=184 + sh * math.sin(u * 80)):
        cut27(c, t, lambda c: heropack(c, 548 + 26 * st, CR27 + 5, 390, t, mood='smug', look=(.6, .4), feet=((-.09, 0), (lerp(-.02, .12, st), -.07 * math.sin(math.pi * st))), hands=((-.16, .15), (.17, .14))), k)
    vignette(c, .34)
def s_iowa(c, t, u, d):
    e = ease(u / d)
    def up(c, B):
        hx, hy = B['hatch']; k = clamp(.50 + .50 * u / d); lx = B['ladder']; y = lerp(1196, B['eave'] + 20, k); f = u * 10; heropack(c, lx + 2, y, 118, t, mood='happy', look=(.3, -1), feet=((-.06, -.05 * max(0, math.sin(f)) - .02), (.06, -.05 * max(0, -math.sin(f)) - .02)), hands=((-.10, -.10 + .10 * math.sin(f)), (.12, -.10 - .10 * math.sin(f))))
    with Cam(c, lerp(1.0, 1.16, e), 560, 1000): farm27(c, t, 'dusk', him=up)
    vignette(c, .20)
def s_stuck(c, t, u, d):
    """The last corn that comes out hits his cap."""
    b = on(call, 7) - .02; v = u - b
    def him(c): bust(c, 318, 1010 + lm(u, b + .02, 9, 16), 136, t, mood='calm' if v < 0 else 'cross', look=(.75, -1) if v < .1 else (.9, -.5), halo=False, tilt=-.10, blink=1 if 0 < v < .12 else 0)
    with Cam(c, lerp(1.0, 1.07, u / d), 460, 860):
        spout27(c, t, .55 * (1 - ramp(u, .0, .32)), him=him); q = clamp(u / b); kern27(c, lerp(474, 430, q), lerp(820, 884, q * q), 46, 5 * q, CORN[0]) if v < 0 else kern27(c, 430 + 420 * v, 884 - 620 * v + 1900 * v * v, 46, 5 + 14 * v, CORN[0]) if v < .5 else None; bed27(c, t)
        if 0 < v < .55: soundword(c, 'TINK', 700, 700, 110, SUN_L, v, .55, 20, -30, .10)
    vignette(c, .20)
def s_motor(c, t, u, d):
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 880): motor27(c, t)
    vignette(c, .42)
def s_kick(c, t, u, d):
    """One little kick."""
    b = on(call, 18) + .22; w = ease(ramp(u, .14, b - .10)); g = out_cubic(ramp(u, b - .09, b)); r = ease(ramp(u, b + .16, b + .40)); fx = lerp(lerp(.09, -.30, w), .32, g) * (1 - r) + .10 * r; fy = lerp(-.10 * w, -.16, g) * (1 - r); sh = lm(u, b, 10, 14)
    with Cam(c, lerp(1.0, 1.10, u / d), 540, 980, dx=sh * math.sin(u * 90), dy=sh * math.cos(u * 77)):
        inwall27(c, .85); cornfloor27(c, t, .95); beam27(c, 420, -40, 560, 1200, 90, 320, .8, (1, .90, .72), t); soft(c, 520, 1168, 170, 30, rgb('4A2010'), .5)
        if u > b: R = random.Random(4); v = u - b; [kern27(c, 700 + v * R.uniform(200, 900), 1120 - v * R.uniform(300, 1100) + 1900 * v * v, 44, v * 12 + i, CORN[i % 5]) for i in range(26)]; [(line(c, P, 15, (.30, .12, .03)), line(c, [(p[0] + 4, p[1] - 6) for p in P], 4, rgb('FFF0B8'), .7)) for P in ([(660, 1176), (740, 1200), (800, 1182), (800 + 300 * ramp(v, 0, .2), 1210)], [(640, 1184), (600, 1230), (520, 1236), (520 - 330 * ramp(v, .04, .25), 1270)], [(670, 1186), (720, 1250), (690, 1310)])]
        heropack(c, 510, 1168, 560, t, mood='smug' if u < b + .20 else 'calm', look=(.6, .6), feet=((-.06, 0), (fx, fy)), lean=lerp(0, -.16, w) * (1 - g) + .10 * g * (1 - r), hands=((-.20, .06), (.18, .04)))
        if b < u < b + .5: soundword(c, 'CRACK', 760, 560, 150, EMBER, u - b, .5, 0, -30, .08)
    vignette(c, .26)
def s_crack(c, t, u, d):
    e = ease(u / d)
    with Cam(c, lerp(1.32, 1.48, e), 540, 720, dy=60, dx=4 * math.sin(u * 60)): cut27(c, t, lambda c: heropack(c, 548, CR27 + 5, 390, t, mood='shock' if u > .28 else 'calm', look=(0, 1) if u > .28 else (.5, .2), feet=((-.10, 0), (.11, 0)), hands=((-.24, .06), (.24, .06))), lerp(.35, 1.0, e))
    vignette(c, .30)
def s_hole(c, t, u, d):
    """For a second he looks at us. Then there is no crust any more."""
    b = on(crust, 8) + .02; v = u - b; sh = lm(u, b, 7, 16)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 980, dx=sh * math.sin(u * 90), dy=sh * math.cos(u * 74)):
        y = CR27 + 5 + (1500 * v * v if v > 0 else 0); cut27(c, t, lambda c: heropack(c, 548, y, 390, t, mood='shock' if v > -.04 else 'tired', look=(0, .9) if v < -.75 else (0, 0) if v < 0 else (0, -1), feet=((-.10, 0), (.11, 0)) if v < 0 else ((-.15, -.04), (.11, -.09)), hands=((-.22, .08), (.22, .08)) if v < 0 else ((-.24, -.18), (.25, -.20))), 1, max(0, v))
        q = out_back(ramp(u, on(crust, 5) - .10, on(crust, 5) + .10), 1.6)
        if q > .03 and v < .1: [line(c, [(x_, yy + 34 * k), (x_, yy)], 22, INK) or line(c, [(x_, yy + 34 * k), (x_, yy)], 10, PAPER) for x_ in (820,) for yy, k in ((790, -1.6), (862, 1.6))]; text(c, 'CRUST', 822, 704, 84 * q, PAPER, stroke=15)
    vignette(c, .22)
# ---------------- four seconds, twenty seconds ----------------
YB = 1120
def deepy(deep, r): return YB - r * (2.10 - .75 * deep)
def inside(c, t, lit=.8, dip=0.0, flow=0.0, beam=(1, .90, .72), a=.7, speed=1.0):
    inwall27(c, lit * .92); cornfloor27(c, t, lit, None, dip, flow, (0, -1.0), speed)
    if a > .01: beam27(c, 470, -40, 540, 1240, 90, 340, a, beam, t)
def count27(c, n, u, col=PAPER, y=560, s=250, x=540):
    z = 1 + .22 * math.exp(-u * 11); c.save(); c.translate(x, y - 90); c.scale(z, z); text(c, str(n), 0, 100, s, col, stroke=34); c.restore()
def s_four(c, t, u, d):
    """Up to his chest, in the time it takes to say it."""
    a = .06; st = (on(fast, 6) + .16 - a) / 4; n = min(4, 1 + int(max(0, u - a) / st)); k = ease(clamp(u / (d - .2))); dp = lerp(-2.0, .10, k); r = 146; x = 540 + 14 * math.sin(u * 21)
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 1000): inside(c, t, .86, 1, 1, a=.7, speed=1.6); stuck27(c, t, x, deepy(dp, r), r, dp, 'up', .95, mood='shock', look=(.5 * math.sin(u * 9), .8), tilt=.06 * math.sin(u * 21), halo=False)
    count27(c, n, (u - a) % st if u > a and n < 4 else u - a - 3 * st if n == 4 else 0, PAPER if n < 4 else EMBER, 640, 270, 900); vignette(c, .26)
def s_twenty(c, t, u, d):
    """And up to his chin."""
    b = on(fast, 12) + .10; n = min(19, 5 + int(15 * clamp(u / b))); k = ease(clamp(u / (d - .1))); dp = lerp(.10, .98, k); r = lerp(150, 190, ease(u / d)); fr = (15 * clamp(u / b)) % 1; x = 540 + 8 * math.sin(u * 24) * (1 - k)
    inside(c, t, .74, .9, 1, a=.5, speed=1.8); stuck27(c, t, x, deepy(dp, r), r, dp, 'up' if dp < .6 else 'down', .86, mood='shock', look=(0, -1), halo=False); count27(c, n, fr * .07 if n < 19 else u - b, SUN if n < 16 else EMBER, 552, 232); vignette(c, .34)
def s_out(c, t, u, d):
    """The second before."""
    b = on(fast, 17) + .02; v = max(0, u - b); ph = .8 * (min(u, b) + (1 - math.exp(-v * 4.5)) / 4.5); k = ramp(u, b, b + .08)
    with Cam(c, lerp(1.08, 1.14, u / d), 540, 960): motor27(c, t, 1 - ease(ramp(u, b, b + .35)), lerp(.9, .42, k), k, ph)
    vignette(c, .46)
def s_farm(c, t, u, d):
    """One light after the other."""
    T = (.10, .24, .38); o = [1 - ramp(u, a, a + .05) for a in T]
    with Cam(c, lerp(1.03, 1.0, u / d), 540, 1000): farm27(c, t, 'dusk', (o[0], o[2], o[1]), flakes=.4)
    wash(c, (.02, .03, .12), .20 + .34 * sum(1 - q for q in o) / 3); vignette(c, .36)
def s_title(c, t, u, d):
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 1000): inside(c, t, .40, .5, 0, (.72, .82, 1), .9); stuck27(c, t, 540, 1130, 62, .75, 'down', .72, mood='scared', look=(0, -1), halo=False)
    wash(c, (.02, .02, .10), .26); title_words(c, u - .05, 720) if u > .05 else None; vignette(c, .46)
# ---------------- somebody ----------------
D_ = .62      # as deep as he stays
def night(c, t, lit=.52, r=150, x=540, arms='cross', col=(.72, .82, 1), a=.9, deep=D_, dy=0, **k):
    inside(c, t, lit, .35, 0, col, a); stuck27(c, t, x, deepy(deep, r) + dy, r, deep, arms, lit + .26, halo=False, **k)
def s_stop(c, t, u, d):
    """He pulls and pulls, until somebody says something."""
    b = here(v1.t0) + .08; w = 1 if u < b else 0; q = math.sin(u * 30) * w
    with Cam(c, lerp(1.0, 1.14, ease(u / d)), 540, 960):
        night(c, t, x=540 + 26 * q, tilt=.13 * q, arms='up', mood='scared' if w else 'shock', look=(.4 * q, .2) if w else (.1, -1))
        if w: R = random.Random(int(u * 30)); [kern27(c, 540 + R.uniform(-330, 330), 1080 + R.uniform(-60, 30), 34, R.uniform(0, 6), CORN[i % 5], .8) for i in range(12)]
        if u > b: q2 = out_back(ramp(u, b, b + .15), 2); text(c, '!', 800, 640, 190 * q2, SUN, stroke=24)
    vignette(c, .46)
def shp(t, o=None, tilt=0.0, x=520, y=652, s=118, sky='dusk', op=0.0):
    rim = {'dusk': (1, .78, .66), 'night': (.55, .68, 1), 'late': (.55, .68, 1), 'pre': (1, .72, .80)}[sky]; return lambda c: shape27(c, x, y + 4 * math.sin(t * 2.2) - (6 * talk_amt(o, t) if o else 0), s, t, tilt + (.035 * talk_amt(o, t) if o else 0), (talk_amt(o, t) if o else 0) * op, rim=rim)
def s_who(c, t, u, d):
    """A round piece of evening, and somebody in it."""
    k = out_cubic(ramp(u, .0, .34))
    with Cam(c, lerp(1.0, 1.18, ease(u / d)), 540, 650): hatch27(c, t, 'dusk', .46, lambda c: shp(t, None, .04 * math.sin(u * 3), y=lerp(980, 652, k))(c))
    vignette(c, .44)
def s_cross(c, t, u, d):
    with Cam(c, lerp(1.42, 1.50, u / d), 540, 650, dy=60): hatch27(c, t, 'dusk', .46, shp(t, v2, -.10 * ease(ramp(u, 0, .25))))
    vignette(c, .44)
def s_do(c, t, u, d):
    """He does as he is told."""
    q = ease(ramp(u, .06, .42)); dig27(c, t, q, 0, .15, mood='calm' if u > .3 else 'shock', look=(.1, -.9) if u < .5 else (0, .6), lit=.62); vignette(c, .40)
def s_air(c, t, u, d):
    a = ease(ramp(u, .10, .55)); q = out_back(ramp(u, on(arms, 9) - .06, on(arms, 9) + .14), 1.6)
    with Cam(c, lerp(1.0, 1.16, ease(u / d)), 540, 1010):
        dig27(c, t * 1.5, 1, a, .15 * (1 - a), mood='calm', look=(0, .7 if u < 1.2 else .1), lit=.66)
        if q > .03: [(line(c, [(540 + k * 300, 1010), (540 + k * (300 + 64), 1010)], 24, INK), line(c, [(540 + k * 300, 1010), (540 + k * (300 + 64), 1010)], 11, PAPER), poly(c, [(540 + k * 410, 1010), (540 + k * 356, 974), (540 + k * 356, 1046)]), fill_stroke(c, PAPER, 11)) for k in (-1, 1)]
    vignette(c, .36)
def s_tight(c, t, u, d):
    """Three wiggles, and it is as tight as a drum."""
    T = (on(arms, 16) - .02, on(arms, 18) + .02, on(arms, 20) - .02); n = sum(u > a for a in T); g = sum(ease(ramp(u, a + .06, a + .26)) for a in T) / 3; w = sum(math.sin((u - a) * 40) * math.exp(-(u - a) * 9) for a in T if u > a)
    with Cam(c, lerp(1.02, 1.10, ease(u / d)), 540, 900, dx=5 * w):
        dig27(c, t, 1, lerp(1, .30, g), g, w * 1.3, mood='calm' if n == 0 else 'scared', look=(.5 * w, .6), lit=.66)
        if n: a = T[n - 1]; k = 1 - ramp(u, a + .22, a + .40); [push27(c, 540 - s * lerp(500, 380, out_cubic(ramp(u, a, a + .2))), 990 + yy, s, k, .92) for s in (-1, 1) for yy in (0, 170)]
    if n: a = T[n - 1]; q = out_back(ramp(u, a + .02, a + .18), 1.8); c.save(); c.translate((190, 886, 196)[n - 1], (520, 520, 520)[n - 1]); c.rotate((-.10, .08, -.08)[n - 1]); text(c, ('TIGHT', 'TIGHTER', 'TIGHTEST')[n - 1], 0, 0, (104, 88, 80)[n - 1] * max(.05, q), (PAPER, SUN, EMBER)[n - 1], stroke=17); c.restore()
    vignette(c, .38)
def s_ask(c, t, u, d):
    k = out_back(ramp(u, .04, .24), 1.5)
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 950):
        night(c, t, .50, 140, x=470, mood='worry', look=(.3, -1), talk=talk_amt(ask, t), a=.75, col=(.86, .80, 1))
        def bub(c): bubble18(c, 640, 500, 640, 230, (560, 760), k); (text(c, 'DID YOU', 640, 492, 86 * k, INK), text(c, 'CALL 911?', 640, 580, 96 * k, rgb('D8343C'))) if k > .3 else None
        bub(c)
    vignette(c, .44)
def s_way(c, t, u, d):
    with Cam(c, lerp(1.24, 1.32, u / d), 540, 650, dy=40): hatch27(c, t, 'dusk', .42, shp(t, v3, .10 * ease(ramp(u, .05, .3)))); 
    wash(c, (.05, .04, .20), .14); vignette(c, .46)
def s_name(c, t, u, d):
    k = out_back(ramp(u, .04, .24), 1.5)
    with Cam(c, lerp(1.05, 1.0, u / d), 540, 950):
        night(c, t, .44, 140, x=610, mood='happy', look=(-.2, -1), talk=talk_amt(name, t))
        bubble18(c, 440, 500, 660, 230, (520, 760), k); (text(c, "WHAT'S", 440, 492, 86 * k, INK), text(c, 'YOUR NAME?', 440, 580, 96 * k, rgb('2B7FD0'))) if k > .3 else None
    vignette(c, .46)
def s_same(c, t, u, d):
    """The same picture, the same words, and a head that moves a little too fast."""
    b = here(v4.t0); q = out_cubic(ramp(u, b - .10, b - .02)); q2 = out_cubic(ramp(u, b + .95, b + 1.03))
    with Cam(c, lerp(1.24, 1.32, u / d), 540, 650, dy=40): hatch27(c, t, 'night', .38, shp(t, v4, -.20 * q + .34 * q2, sky='night', op=.35))
    vignette(c, .48)
def s_huh(c, t, u, d): night(c, t, .44, 176, mood='tired', look=(.3, -.9), tilt=.10 * ease(ramp(u, 0, .2))); vignette(c, .46)
def s_friend(c, t, u, d):
    """Three in the morning. He has laid something out of corn."""
    a, b = .05, on(three, 7); n = int(23 * clamp((u - a) / (b - a))); k = ease(ramp(u, 0, .5))
    with Cam(c, lerp(1.0, 1.12, ease(u / d)), 540, 1000):
        inside(c, t, .46, .2, 0, (.72, .82, 1), .85)
        r = 140; y = 1010 - r * (2.10 - .75 * .45); stuck27(c, t, 540, y - 60, r, .45, 'down', .80, mood='happy', look=(0, -1) if u > b - .1 else (0, .9), talk=talk_amt(three, t), halo=False); heart27(c, 540, 1130, 118, n, 1.0)
        for i, (x_, ph) in enumerate(((330, 0), (760, .5), (860, .25))):
            z = (u * .7 + ph) % 1
            if u > b - .15: s = 36 + 14 * i % 3; y_ = 800 - 420 * z; c.save(); c.translate(x_ + 20 * math.sin(t * 3 + i), y_); c.scale(s, s); path(c, ('M', 0, .9), ('C', -1.5, -.1, -.9, -1.2, 0, -.4), ('C', .9, -1.2, 1.5, -.1, 0, .9), 'Z'); fill_stroke(c, rgb('FF5A6E'), .26); c.restore()
    snow(c, t, .10, .5, .55, (0, 1), .7); vignette(c, .44)
def s_still(c, t, u, d):
    b = here(v5.t0); q = out_cubic(ramp(u, b - .12, b - .04))
    with Cam(c, lerp(1.24, 1.32, u / d), 540, 650, dy=40): hatch27(c, t, 'late', .36, shp(t, v5, .16 * q, sky='late', op=.5), snowy=.65)
    vignette(c, .48)
def s_gone(c, t, u, d):
    """Something black comes down, very slowly."""
    b = on(gone, 4) - .02; k = ease(ramp(u, b, b + .16)); f = u - b - .10
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 700):
        fl = lambda c: (shp(t, None, -.5 * k, 520 + 420 * k, 652 - 330 * k, sky='late')(c) if k < 1 else None); hatch27(c, t, 'late', .36, fl)
        if 0 < u - b < .22: v = (u - b) / .22; path(c, ('M', 540 + 200 * v, 700 - 300 * v), ('C', 700 + 200 * v, 460 - 200 * v, 900 + 200 * v, 520 - 300 * v, 1000 + 200 * v, 660 - 300 * v), ('C', 860 + 200 * v, 640 - 300 * v, 760 + 200 * v, 700 - 300 * v, 540 + 200 * v, 700 - 300 * v), 'Z') if False else None
        if f > 0: feather27(c, 560 + 90 * math.sin(f * 3.4), 690 + 330 * f, 240, .9 * math.cos(f * 3.4) + .5, .95)
    vignette(c, .48)
# ---------------- 7:44 AM ----------------
def s_sun(c, t, u, d):
    x = lerp(1500, 700, out_cubic(u / d * 1.05))
    with Cam(c, lerp(1.0, 1.05, u / d), 540, 1000): farm27(c, t, 'first', (0, 0, 0), engine=x, sun=u / d, truck=True, flakes=0)
    vignette(c, .12)
def s_rise(c, t, u, d):
    """First one comes up, then the other."""
    a, b = on(sun, 2), on(sun, 7) - .06; s = ramp(u, 0, on(sun, 5) - .05); q = out_back(ramp(u, b, b + .55), 1.15); y = lerp(1900, 800, q)
    with Cam(c, lerp(1.0, 1.04, u / d), 540, 900): over27(c, t, s, who=lambda c: chief27(c, 540, y, 178, t, mood='calm', look=(0, .9 if u > b + .5 else -.2)) if u > b else None, hands=lambda c: chiefarms27(c, 540, y, 178, (((-1.95, 3.25), (-1.18, 2.35)), ((1.95, 3.25), (1.18, 2.35)))) if u > b else None)
    vignette(c, .10)
def dawnhat(c, t, wh, z=1.0, sky='dawn'): hatch27(c, t, sky, .82, wh, glow_=.8)
def s_shape(c, t, u, d):
    """The same outline in the same place."""
    with Cam(c, lerp(1.24, 1.32, u / d), 540, 650, dy=40): dawnhat(c, t, lambda c: shape27(c, 520, 652 + 4 * math.sin(t * 2.2) - 6 * talk_amt(c1, t), 118, t, .035 * talk_amt(c1, t), 0, rim=(1, .95, .75), a=1))
    vignette(c, .30)
def s_lit(c, t, u, d):
    k = ease(ramp(u, .02, .20))
    with Cam(c, lerp(1.36, 1.46, u / d), 540, 650, dy=40):
        def w(c):
            chief27(c, 500, 660, 106, t, look=(.1, .9), talk=talk_amt(c1b, t), tilt=.05)
            if k < 1: c.push_group(); shape27(c, 520, 652, 118, t, 0, 0, rim=(1, .95, .75), a=1); c.pop_group_to_source(); c.paint_with_alpha(1 - k)
        dawnhat(c, t, w)
    vignette(c, .24)
def tubed(c, t, k, r=150, wall=1.0, **kw):
    SUNNY[0] = 1.0; inwall27(c, .96); cornfloor27(c, t, 1.0); beam27(c, 470, -40, 540, 1240, 100, 380, .9, (1, .92, .70), t); yb = 1140; y = yb - r * (2.10 - .75 * D_); tube27(c, 540, yb - 30, 330, 92, k, 1, False); stuck27(c, t, 540, y, r, D_, 'down', 1.0, halo=False, **kw); tube27(c, 540, yb - 10, 330, 104, k, 1, True)
def s_told(c, t, u, d):
    """Walls first, then the corn comes out. Nobody pulls."""
    k = clamp(u / (d - .5)) * 5.2
    with Cam(c, lerp(1.0, 1.06, u / d), 540, 950): tubed(c, t, k, mood='smug' if u > on(n1, 5) else 'happy', look=(.7, -.8), talk=talk_amt(n1, t))
    vignette(c, .20)
def s_other(c, t, u, d):
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 540, 760):
        lgrad(c, 0, 0, 0, H, ((0, '8FBCF2', 1), (.6, 'FFE2A8', 1), (1, 'FFC67A', 1))); c.paint(); soft(c, 300, 700, 700, 700, rgb('FFF6D8'), .8); q = ease(ramp(u, .1, .4)); chief27(c, 500, 760, 232, t, mood='huh', look=(.2, .6), talk=talk_amt(c2, t), tilt=.10 * q)
    vignette(c, .16)
def s_that(c, t, u, d):
    """Somebody lands next to him, and says it."""
    b = here(v6.t0); k = out_cubic(ramp(u, 0, b - .06)); la = lm(u, b - .06, 12, 10)
    q = ease(ramp(u, b - .1, b + .5))
    with Cam(c, lerp(1.30, 1.66, q), lerp(540, 620, q), 700, dx=lerp(0, -34, q), dy=la * math.sin(u * 60)):
        dawnhat(c, t, lambda c: (chief27(c, 402, 690, 84, t, mood='huh', look=(1, .1) if u > b else (.2, .5), tilt=-.06 * k), crow27(c, lerp(930, 688, k), lerp(480, 838, k), 53, t, face=-1, pose='fly' if k < .96 else 'sit', fl=1 if k < .96 else 0, talk=talk_amt(v6, t), look=(.3, .8), tilt=.10 * math.sin(u * 5))))
    vignette(c, .22)
def morning(c, x=300, y=640): lgrad(c, 0, 0, 0, H, ((0, '6EA6EC', 1), (.55, 'FFDFA0', 1), (1, 'FFB968', 1))); c.paint(); soft(c, x, y, 760, 760, rgb('FFF6D8'), .85)
def s_carl(c, t, u, d):
    k = out_back(ramp(u, on(c3, 1) - .06, on(c3, 1) + .14), 1.7)
    with Cam(c, lerp(1.0, 1.10, ease(u / d)), 500, 760): morning(c); rays(c, 300, 640, t, .16, 18, rgb('FFFFFF'), 1700); crow27(c, 470, 1210, 178, t, look=(.2, .1), tilt=.06 * math.sin(u * 7), blink=1 if .3 < u < .38 else 0)
    if k > .03: c.save(); c.translate(790, 1010); c.rotate(-.06); c.scale(k, k); rr(c, -200, -82, 400, 164, 22); fill_stroke(c, PAPER, 16); rr(c, -200, -82, 400, 52, 22); fillc(c, rgb('D8343C')); text(c, "HELLO, I'M", 0, -44, 40, PAPER); text(c, 'CARL', 0, 58, 104, INK); c.restore()
    vignette(c, .14)
def s_came(c, t, u, d):
    """Somebody knocks at five in the morning."""
    T = (.10, .30, .50); n = max((math.exp(-(u - a) * 16) for a in T if u > a), default=0)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 560, 860, dy=0):
        station27(c, t, lambda c: chief27(c, 372, 830, 124, t, mood='huh' if u > .30 else 'tired', look=(1, .5), tilt=.05)); crow27(c, 742, 1152, 84, t, face=-1, look=(.8, 0), tilt=.28 * n)
        for i, a in enumerate(T):
            if 0 < u - a < .34: soundword(c, 'TOK', (700, 800, 690)[i], (770, 690, 600)[i], 96, PAPER, u - a, .34, -20, -30, -.14 + .14 * i)
    vignette(c, .30)
def s_only(c, t, u, d):
    """Everything he said last night, in three bubbles. And something red on his leg."""
    B = ((on(c3, 9), 740, 420, 'STOP MOVING.'), (on(c3, 11), 700, 560, 'CROSS YOUR ARMS.'), (on(c3, 13), 680, 700, "HELP'S ON THE WAY.")); mo = max((.9 * math.exp(-(u - b[0]) * 7) for b in B if u > b[0]), default=0)
    with Cam(c, lerp(1.0, 1.05, u / d), 420, 900):
        morning(c, 240, 700); crow27(c, 330, 1240, 165, t, look=(.4, -.2), talk=mo, tilt=-.05 + .05 * math.sin(u * 8))
        for a, x_, y_, s in B:
            k = out_back(ramp(u, a - .04, a + .12), 1.6)
            if k > .03: w_ = tw(s, 60) + 90; bubble18(c, x_, y_, w_, 108, (520, 790), k); text(c, s, x_, y_ + 21, 60 * k, INK)
    vignette(c, .14)
def s_where(c, t, u, d):
    with Cam(c, lerp(1.10, 1.18, ease(u / d)), 540, 900): tubed(c, t, 5, 160, mood='shock', look=(.4, -1), talk=talk_amt(n2, t))
    vignette(c, .22)
def s_winter(c, t, u, d):
    """The same bin, one year before: the walls stand, the corn is gone from the middle, and nobody is in it any more. A ribbon hangs on the ladder."""
    b = on(c4, 2) - .08; k = ease(ramp(u, b, b + .16))
    if k < .5:
        with Cam(c, 1.34, 540, 650, dy=40): dawnhat(c, t, lambda c: (chief27(c, 402, 690, 84, t, look=(.3, .9), talk=talk_amt(c4, t)), crow27(c, 688, 838, 53, t, face=-1, look=(.3, .8))))
        vignette(c, .22); return
    with Cam(c, lerp(1.0, 1.08, ramp(u, b, d)), 540, 950):
        inwall27(c, .52); cornfloor27(c, t, .60); beam27(c, 470, -40, 540, 1240, 100, 380, .8, (.80, .90, 1), t); yb = 1140; tube27(c, 540, yb - 50, 330, 150, 5, .74, False, 190); c.save(); oval(c, 540, yb - 36, 304, 132); c.clip(); lgrad(c, 0, yb - 170, 0, yb + 100, ((0, '5A3418', 1), (.5, '24121C', 1), (1, '0E0814', 1))); c.paint(); [kern27(c, 540 + 280 * math.cos(q_), yb - 60 + 96 * math.sin(q_), 30, q_ * 7, CORN[int(q_ * 9) % 5], .5) for q_ in [math.pi + math.pi * i / 26 for i in range(27)]]; c.restore(); tube27(c, 540, yb - 26, 330, 150, 5, .74, True, 150); bow(c, 806, 640, 92, t, .7, 1.0)
    snow(c, t, .10, .5, .5, (0, 1), .7); wash(c, (.36, .50, .86), .16); q = out_back(ramp(u, b + .02, b + .2), 1.4); rr(c, 300, 380, 480, 110, 20); c.set_source_rgba(*INK, .86); c.fill(); text(c, 'LAST WINTER', 540, 460, 76 * max(.05, q), rgb('BFD8FF')); vignette(c, .44)
def s_guy(c, t, u, d):
    """They look at him. They look at each other."""
    a, b = on(n3, 5), on(n3, 5) + .55; lk = (.2, .9) if u < b else (1, .1)
    with Cam(c, lerp(1.46, 1.60, ease(u / d)), 540, 650, dy=60): dawnhat(c, t, lambda c: (chief27(c, 402, 690, 84, t, mood='calm' if u < b else 'tired', look=lk, blink=1 if b - .1 < u < b else 0), crow27(c, 688, 838, 53, t, face=-1, look=(.3, .8) if u < b + .12 else (.9, -.1), blink=1 if b + .02 < u < b + .12 else 0)))
    vignette(c, .24)
def s_again(c, t, u, d):
    """He knows this one."""
    b = here(end.t0); w = ease(ramp(u, d - .34, d - .04))
    with Cam(c, lerp(1.0, 1.16, ease(u / d)), 560, 800): morning(c, 260, 600); crow27(c, 400, 1640, 285, t, talk=talk_amt(end, t), look=(.35, .5), lid=.48 * ease(ramp(u, 0, .2)), tilt=.05)
    wing27(c, w); vignette(c, .16)
    if w > .97: c.set_source_rgb(*rgb(FEAD)); c.paint_with_alpha(ramp(w, .97, 1))

SHOTS = [(0, s_solid), (hook.at(4) - .10, s_dont), (call.t0 - .06, s_iowa), (call.at(4) - .10, s_stuck), (call.at(8) - .08, s_motor), (call.at(16) - .10, s_kick), (crust.t0 - .06, s_crack), (crust.at(3) - .08, s_hole),
         (fast.t0 - .08, s_four), (fast.at(7) - .06, s_twenty), (fast.at(13) - .06, s_out), (fast.t1 - .06, s_farm), (title.t0 - .10, s_title), (v1.t0 - .22, s_stop), (who.t0 - .06, s_who), (v2.t0 - .10, s_cross),
         (arms.t0 - .06, s_do), (arms.at(3) - .08, s_air), (arms.at(12) - .08, s_tight), (ask.t0 - .06, s_ask), (v3.t0 - .12, s_way), (name.t0 - .06, s_name), (v4.t0 - .12, s_same), (v4.t1 + .16, s_huh),
         (three.t0 - .06, s_friend), (v5.t0 - .12, s_still), (gone.t0 - .06, s_gone), (sun.t0 - .06, s_sun), (sun.at(1) - .10, s_rise), (c1.t0 - .12, s_shape), (c1b.t0 - .06, s_lit), (n1.t0 - .06, s_told), (c2.t0 - .06, s_other), (v6.t0 - .30, s_that),
         (c3.t0 - .06, s_carl), (c3.at(2) - .06, s_came), (c3.at(7) - .08, s_only), (n2.t0 - .06, s_where), (c4.t0 - .06, s_winter), (n3.t0 - .06, s_guy), (end.t0 - .12, s_again)]
START = {f.__name__: a for a, f in SHOTS}; STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_sun', 's_rise'}; NOCLOCK = {'s_title', 's_winter', 's_came'}
def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm not in NOCLOCK: night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)
if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2)); m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet': P_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P_ * 10:P_ * 10 + 10], f'out/ep27_s{P_}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
