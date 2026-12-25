"""Episode 23: going down. His hotel is on fire on the ninth floor, and a golden elevator is already waiting for him. He knows better: he counted the doors, he takes the stairs. So it waits on every floor, each time with something nicer: his suitcase, waffles, a puppy in a cap, his mom. On two it does not ding. On one there are two doors, and the warm one smells like waffles.
He gets out, the sun comes up. The next night he sleeps in the woods, where there are no floors and no buttons. Ding.
It is in the picture from the start: the tag on his key says PLEASE RETURN. The key hangs from his pocket on every floor, he still has it at sunrise, and it hangs on his tent. His mom is a mop with a paper plate. On two the hand of the dial goes on to one: it is there before him."""
import sys, assets
from assets_hotel import *
from assets_home import crew
from assets_camp import tent_out
from assets_desert import timer3
from assets_cave import soundword
from assets_fire import backhand19, truck19

PLAN = [('hook', .10, .20), ('call', .05, .16), ('count', .05, .36), ('e1', .05, .16), ('no', .05, .18), ('title', .05, .34), ('f8', .05, .16), ('f7', .05, .18), ('f6', .05, .14), ('f5', .05, .20), ('f4', .05, .18), ('f3', .05, .30), ('f2', .05, .34), ('f1', .05, 1.36), ('ans', .05, .16), ('out', .05, .22), ('sun', .05, .34), ('woods', .05, 1.16), ('end', .05, 1.06)]
L, TOTAL = timeline('ep23', PLAN); SAY['lift'] = SAY['lift2'] = rgb('FF9EC4')
CH = caption_chunks(L)
hook, call, count, e1, no, title, f8, f7, f6, f5, f4, f3, f2, f1, ans, out, sun, woods, end = [L[k] for k, _, _ in PLAN]
for ch in CH:
    if ch['key'] == 'hook' and ch['t0'] > hook.at(11) - .10: ch['col'] = EMBER
CH = [ch for ch in CH if ch['key'] != 'title']
M0, M1 = 134, 440      # 2:14 AM; 7:20 AM, sunrise in New York on Jan 3
CLOCK = clock([(0, 134), (call.t1, 135), (count.t1, 136), (no.t1, 138), (title.t1, 139), (f7.t0, 140), (f6.t0, 141), (f5.t0, 143), (f4.t0, 144), (f3.t0, 145), (f2.t0, 146), (f1.t0, 147), (ans.t1, 149), (out.t1, 151), (sun.t0 - .06, 438), (sun.t0 + .10, 440), (TOTAL, 441)])
DING = end.t0 - .92      # two of them, in the woods
def sm(t, sp, ph=0.0): return math.sin(t * sp + ph)
def on(l, i): return l.at(i) - START[_now[0]]
_now = ['']
def at_(c, z, wx, wy, sx=540, sy=780, rot=0.0): return Cam(c, z, wx, wy, sx - wx, sy - wy, rot)
def wk(t, v=9.0, k=.13, up=.06): p = t * v; return ((-k * math.cos(p), -up * max(0, math.sin(p))), (k * math.cos(p), -up * max(0, -math.sin(p))))
def rays23(c, x, y, r, t, a=.5, n=14, col='FFE9A8'): [(poly(c, [(x, y), (x + math.cos(q) * r, y + math.sin(q) * r), (x + math.cos(q + math.pi / n) * r, y + math.sin(q + math.pi / n) * r)]), fillc(c, col, a)) for i in range(n) for q in [i * 2 * math.pi / n + t * .25]]
def shine(c, x, y, s, a=1.0): poly(c, [(x + math.cos(i * math.pi / 4) * s * (1 if i % 2 == 0 else .22), y + math.sin(i * math.pi / 4) * s * (1 if i % 2 == 0 else .22)) for i in range(8)]); fillc(c, 'FFFBE6', a)

# ---------------- 2:14 AM, the ninth floor ----------------
def s_hook(c, t, u, d):
    """Already waiting."""
    with Cam(c, lerp(1.0, 1.09, ease(u / d)), 540, 900): hall23(c, t, 9, .88, 430, 1.0, dict(open_=1, notes=1)); him23(c, 236, 1246, 385, crouch=.55, lean=.25, mood='scared', look=(1, -.2), hands=((-.12, .16), (.20, .02)), feet=((-.12, 0), (.12, 0)), swing=.2 * sm(t, 4))
    vignette(c, .40)
def s_inside(c, t, u, d):
    """It even rolls out the carpet."""
    k = out_cubic(ramp(u, .28, .92)); hop = u - .80; y = 1140 - (46 * math.sin(math.pi * clamp(hop / .22)) if hop > 0 else 0)
    def o(c):
        with Cam(c, .80, 540, 900, 0, 60): hall23(c, t, 9, .86, 430, 1.0)
        runner23(c, 540, 1240, 480, 1142, 290, k, 1.0, t); him23(c, 540, y - 4, 470, crouch=.25 if hop < 0 else .05, mood='scared' if hop < 0 else 'shock', look=(0, .9 if k > .2 else -.4), hands=((-.17, .12), (.17, .12)) if hop < 0 else ((-.24, -.08), (.24, -.08)))
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): inlift23(c, t, 1, o, '9', .5 + .5 * sm(t, 9))
    vignette(c, .34)
def s_wink(c, t, u, d):
    """It winks."""
    b = lambda a: math.exp(-((u - a) / .085) ** 2); o = 1 - .72 * max(b(.30), b(.62))
    with Cam(c, lerp(1.40, 1.50, ease(u / d)), 540, 905): hall23(c, t, 9, .88, 430, 1.0, dict(open_=o, notes=1, num=9 - .25 * abs(sm(t, 9)) * (o < .9)))
    vignette(c, .42)
def s_radio(c, t, u, d):
    """2:14."""
    f = u > .30
    with Cam(c, lerp(1.10, 1.20, ease(u / d)), 560, 860): bedside23(c, t, .84, '2:14' if f else '2:13', (836, 962, 96, -1.42), 1.0 if f else 0, 500)
    if f: [soundword(c, 'BEEP', 300 + 440 * (i % 2), 700 - 40 * i, 96, rgb('FF8A6A'), u - .32 - .34 * i, .6, 0, -30, -.10 + .2 * (i % 2), .15) for i in range(3)]
    vignette(c, .40)
def s_ninth(c, t, u, d):
    """All the way up there."""
    k = ease(ramp(u, 0, d * .86)); dy = lerp(-40, 700, k)
    with Cam(c, lerp(1.0, 1.22, k), 540, 640):
        ground23(c, 'night', -210, dy * .35); c.save(); c.translate(0, dy); hotel23(c, 500, 1240, 760, t, 'night', smoke=1.2); wx, wy = 500 + .0 * 760, 1240 - 1.713 * 760; c.save(); c.rectangle(wx - 34, wy - 37, 68, 74); c.clip(); head(c, wx + 3, wy + 22, 25, mood='scared', halo=False); c.restore(); c.restore()
    vignette(c, .40)
def s_key(c, t, u, d):
    """PLEASE RETURN."""
    k = out_back(ramp(u, .16, .58), 1.1); x, y, s, r = lerp(836, 470, k), lerp(962, 640, k), lerp(96, 300, clamp(k)), lerp(-1.42, .10, k) + .10 * sm(t, 3.2) * clamp(k); hx, hy = x + math.sin(r) * s * .52, y - math.cos(r) * s * .52
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 500, 800): c.save(); c.translate(0, 190 * clamp(k)); bedside23(c, t, .72, '2:14', None, .6, 300); c.restore(); key23(c, x, y, s, r); q = ramp(u, .0, .16); sleeve(c, (1330, 1180), (lerp(1180, hx + 26, ease(q)) if u < .16 else hx + 26, lerp(1120, hy, ease(q)) if u < .16 else hy), lerp(210, 270, clamp(k)), -1)
    if u > 1.3: shine(c, 372 + 10 * ramp(u, 1.3, 1.7), 760 + 210 * ramp(u, 1.3, 1.7), 46 * math.sin(math.pi * ramp(u, 1.3, 1.7)))
    vignette(c, .40)
def s_low(c, t, u, d):
    """The good air is down here."""
    c.save(); c.translate(0, -76); side23(c, t, 40 + 60 * u, 9, .86, 0, 740); crawl23(c, 300 + 190 * u, 1262, 470, t, 11, mood='scared', look=(1, .1)); c.restore(); vignette(c, .40)
def s_six(c, t, u, d):
    """One, two, three, four, five, six."""
    X = lerp(-90, 1990, clamp(u / d) ** .92); side23(c, t, X, 9, .90, (X + 420 - 270) / 340, 318); him23(c, 420, 1262, 410, lean=.42, crouch=.36, mood='scared', look=(1, 0), feet=wk(t, 15, .17, .08), hands=((-.16, .10), (.20, .02)), swing=.5 * sm(t, 15)); vignette(c, .36)
def s_yest(c, t, u, d):
    """When he still had a suitcase."""
    SUNNY[0] = 1.0; X = 1010 + 330 * u
    side23(c, t, X, 9, 1.0, (X + 640 - 270) / 340, None); wash(c, (1, .93, .70), .13); suitcase23(c, 252, 1262, 250, 1.0, False); him23(c, 470, 1262, 420, key=0, mood='happy', look=(1, -.5), feet=wk(t, 9), hands=((-.24, .12), (.26, -.14 + .03 * sm(t, 12)))); vignette(c, .16)
def s_e1(c, t, u, d):
    """Next to the stairs, of course."""
    o = out_cubic(ramp(u, .10, .36)); X = 2470
    side23(c, t, X, 9, .88, 6, 330, lift=dict(open_=o, notes=1)); him23(c, 330, 1270, 420, facing=-1, lean=-.10, mood='shock' if u > .22 else 'scared', look=(1, -.1) if u > .22 else (-1, -.2), hands=((.10, .12), (-.24, -.04)), feet=((.13, 0), (-.13, 0))); vignette(c, .36)
def s_no(c, t, u, d):
    """No."""
    with Cam(c, 1.0, 540, 900): side23(c, t, 2560, 9, .62, 0, 300); bust(c, 540 + 26 * math.sin(u * 26) * math.exp(-u * 2), 880, 205, t, hands=((.62, 1.98), (-.62, 2.10)), pack=False, mood='cross', look=(.2, -.1), halo=False)
    vignette(c, .40)
def s_shaft(c, t, u, d):
    """Somebody has to show what happens."""
    k = ease(ramp(u, .05, d * .74)); car = lerp(4.6, 9, k); j = shake(u, d * .74, 9)
    with at_(c, 1.62, 640, fy23(car) - 70, 540, 800 + j): section23(c, t, car, 9, None, .86, 0, 1, lambda c: dummy23(c, 0, 0, .84, 1.0), floors=(1, 10))
    vignette(c, .40)
def s_burns(c, t, u, d):
    """Your floor, sir."""
    o = out_cubic(ramp(u, .02, .30)); hot = ramp(u, .25, .7); turn = u > 1.02
    def o_(c): c.set_source_rgb(*rgb('5A1E1A')); c.paint(); glow(c, 540, 1100, 760, rgb('FF8A2E'), .8); flames19(c, 120, 960, 1250, 760, t, 8, 3); flames19(c, 160, 920, 1260, 470, t + 2, 7, 11); sparks19(c, t, 200, 880, 1200, 420, 22)
    with Cam(c, lerp(1.0, 1.07, ease(u / d)), 540, 860): inlift23(c, t, o, o_, '9', 0); wash(c, rgb('FF7A2E'), .16 * hot); h = ramp(u, .42, 1.3); dummy23(c, 540, 1262, 560, 1.0, back=not turn, hat=h if h < 1 else 1.0, soot=ease(ramp(u, .7, 1.1))); (wisps19(c, 540, 790, t, 5, .5, .7) if turn else None)
    vignette(c, .36)
def s_title(c, t, u, d):
    """The doors close on it."""
    o = 1 - ease(ramp(u, .0, .22)); c.set_source_rgb(*rgb('3A1A26')); c.paint(); lift23(c, 540, 1560, 860, t, o, 9, None, 1.0, notes=0, dial=False, panel=False, spill=.6); wash(c, (.06, .02, .08), .26 * ramp(u, .1, .25)); title_words(c, u - .06, 800) if u > .06 else None; vignette(c, .46)

# ---------------- eight, seven, six ----------------
def ears(c, t, hop=1.0):
    """What the window of the door shows on five."""
    c.save(); c.rectangle(806, 642, 88, 246); c.clip(); pup23(c, 850, 1010 - 120 * abs(math.sin(t * 7)) * hop, 215, t, lit=.10); c.restore()
def curlers(c, t):
    """And on four."""
    c.save(); c.rectangle(806, 642, 88, 246); c.clip(); mom23(c, 850, 1010, 300, t, 1.0, tilt=.05 * sm(t, 4)); c.restore()
def landing(c, t, u, num, p0, p1, stop, him=None, z=(1.0, 1.0), cx=560, cy=860, win=None, light=None, lit=.86, s=370, notes=1.0, **f):
    """He comes down, it dings, the light falls out of the door."""
    p = lerp(p0, p1, out_cubic(u / stop) if stop else 1); x, y = onstair23(p); go = u < stop * .8; l = ramp(u, .56, .68) if light is None else light
    def h(c): (win(c) if win and l > .1 else None); him23(c, x, y, s, **{**dict(mood='calm' if go else 'scared', look=(1, .1) if go else (1, -.1), lean=.12, feet=wk(t, 15, .13, .07) if go else ((-.12, -.09), (.13, .03)), hands=((-.16, .10), (.18, .04)), swing=.4 * sm(t, 11)), **f})
    with Cam(c, lerp(*z, ease(u / 1.2)), cx, cy): stair23(c, t, num, lit, 0, l, him=h, notes=l * notes)
def s_8a(c, t, u, d): landing(c, t, u, 8, .56, .86, .62); vignette(c, .36)
def reveal(c, t, u, d, fl, inside, z=(1.0, 1.10), t0=.06, lit=.95, **k):
    with Cam(c, lerp(*z, ease(u / d)), 540, 900): hall23(c, t, fl, lit, None, 0, {**dict(open_=out_cubic(ramp(u, t0, t0 + .24)), num=fl, notes=1, inside=inside), **k})
    vignette(c, .34)
def s_8b(c, t, u, d): reveal(c, t, u, d, 8, lambda c: suitcase23(c, 0, -.02, .74))
def car_in(c, t, x=540, y=1180, w=900, lamp=1.0):
    """Inside the car, close, with a spotlight."""
    L_ = .30 + .70 * lamp; q = lambda v: mt(v, L_); lgrad(c, 0, 280, 0, y, ((0, q('F6C878'), 1), (.6, q('D18E4C'), 1), (1, q('A9603A'), 1))); c.paint(); [rrect_(c, 60 + 330 * i, 330, 300, 500, 12, q('C27E44'), 12, q('7A4632')) for i in range(3)]; c.rectangle(-60, 880, W + 120, 34); fill_stroke(c, q(BRL23), 10, q('7A4632')); poly(c, [(-60, y - 110), (W + 60, y - 110), (W + 60, 2000), (-60, 2000)]); fillc(c, q('B83246')); line(c, [(-60, y - 110), (W + 60, y - 110)], 12, mink(L_)); (glow(c, x, 380, 900, rgb('FFF0C0'), .55 * lamp) if lamp > .02 else None)
def s_8c(c, t, u, d):
    """First prize."""
    k = out_back(ramp(u, 0, .22), 1.3)
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 800): car_in(c, t); rays23(c, 540, 820, 900, t, .26); suitcase23(c, 540, 1160, 600 * k, 1.0); [shine(c, x, y, 44 * abs(sm(t, 6, i * 2)), .95) for i, (x, y) in enumerate(((250, 640), (836, 560), (800, 980), (288, 960)))]; [line(c, [(540 + k_ * 190, 280), (540 + k_ * 190, 350)], 8, INK) for k_ in (-1, 1)]; rrect_(c, 268, 338, 544, 112, 16, PAPER, 12); text(c, 'WELCOME BACK', 540, 418, 74, rgb('C8354A'))
    vignette(c, .28)
def glasswin(c, t, col='FFD07A', g=1.0, him=None):
    """The window in the stairwell door, seen from the hallway."""
    c.set_source_rgb(*rgb('3E6472')); c.paint(); rrect_(c, 170, 350, 740, 860, 40, rgb('8A93B8'), 16); c.save(); rr(c, 214, 394, 652, 772, 26); c.clip(); c.set_source_rgb(*rgb('24405A')); c.paint(); [rrect_(c, 214 + 170 * i - (85 if j % 2 else 0), 394 + 96 * j, 156, 84, 6, rgb('2E4E68'), 0.1, rgb('2E4E68')) for i in range(6) for j in range(9)]
    if him: him(c)
    wash(c, rgb(col), .22 * g); [line(c, [(214 + 54 * i, 394), (214 + 54 * i, 1166)], 3, INK, .30) for i in range(1, 13)]; [line(c, [(214, 394 + 54 * i), (866, 394 + 54 * i)], 3, INK, .30) for i in range(1, 15)]; poly(c, [(300, 394), (420, 394), (250, 760), (214, 700)]); fillc(c, (1, 1, 1), .14); c.restore(); rr(c, 214, 394, 652, 772, 26); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
def s_8d(c, t, u, d):
    """Goodbye, clean socks."""
    k = ease(ramp(u, .16, d)); glasswin(c, t, g=1 - .8 * k, him=lambda c: bust(c, 540, 800 + 230 * k, 190, t, hands=((-.72, 1.05 - .2 * k), (1.0, 3.9)), pack=False, mood='sad', look=(0, .2), halo=False, tilt=-.05)); vignette(c, .38)
def s_7a(c, t, u, d):
    """Something is coming through the crack."""
    p = lerp(.60, .84, out_cubic(u / .6)); x, y = onstair23(p); l = ramp(u, .56, .68); go = u < .5
    def h(c): him23(c, x, y, 370, mood='calm' if go else 'happy', look=(1, -.2), lean=.12 if go else .20, feet=wk(t, 15) if go else ((-.12, -.09), (.13, .03)), hands=((-.16, .10), (.18, .04)), swing=.4 * sm(t, 11)); (warmwave23(c, [(850, 1168), (790, 1090), (720, 1010), (x + 96 + 40 * (1 - l), y - 262)], t, .9 * l, 24) if l > .05 else None)
    with Cam(c, lerp(1.22, 1.32, ease(u / d)), 640, 900): stair23(c, t, 7, .86, 0, l, him=h, notes=l)
    vignette(c, .36)
def s_7b(c, t, u, d): reveal(c, t, u, d, 7, lambda c: waffles23(c, 0, -.02, .60, t), z=(1.16, 1.40))
def s_7c(c, t, u, d):
    """His feet have left the building."""
    k = ease(ramp(u, 0, d)); x, y = lerp(420, 560, k), 930 + 14 * sm(t, 7)
    def h(c): warmwave23(c, [(850, 1168), (830, 1000), (760, 900), (x + 170, y - 6)], t, .95, 26); c.save(); c.translate(x, y); c.rotate(1.28 + .05 * sm(t, 6)); him23(c, 0, 160, 390, mood='happy', look=(.4, -.6), feet=((-.10, .02 + .03 * sm(t, 13)), (.06, -.01 - .03 * sm(t, 13))), hands=((-.13, .17), (.20, -.12)), swing=-1.2); c.restore()
    with Cam(c, 1.12, 600, 900): stair23(c, t, 7, .86, 0, 1, him=h, notes=1)
    vignette(c, .34)
def s_7d(c, t, u, d):
    """Nose shut, feet down."""
    p = lerp(.0, .42, u / d); x, y = lerp(690, -120, p), lerp(1180, 1880, math.floor(p * 11 + 1e-6) / 11)
    with Cam(c, 1.10, 480, 1060, 0, -210): stair23(c, t, 7, .86, 0, .9, notes=.6); him23(c, x - 20, y, 400, facing=-1, lean=-.14, mood='cross', look=(-.6, .1), feet=wk(t, 14, .13, .07), nose=True, hands=((.16, .10), (-.10, .12)), swing=.5 * sm(t, 13)); warmwave23(c, [(850, 1168), (840, 1040), (800, 930), (x + 110, y - 330)], t, .8, 24)
    vignette(c, .36)
def lamps(c, x, y, s): glow(c, x, y - s * .90, s * .55, rgb('FFF6D0'), .75); oval(c, x, y - s * .915, s * .045, s * .040); fillc(c, 'FFFDF0')
def climb(c, t, V, s=640, u_=-.46):
    for i, v in enumerate(V):
        if -.12 < v < 1.02: y, w, z = dz23(v); q = t * 9 + i * 1.7; b = abs(math.sin(q)); crew(c, 540 + u_ * w, y - 10 * b / z, s / z, feet=((-.08, -.09 * max(0, math.sin(q))), (.08, -.09 * max(0, -math.sin(q)))), hands=((-.17, .16), (.17, .16)), label='FD', look=(.3, .2)); lamps(c, 540 + u_ * w, y - 10 * b / z, s / z)
def s_6a(c, t, u, d):
    """Boots."""
    v = lerp(.08, .20, ease(u / d)); y, w, z = dz23(v)
    with Cam(c, lerp(1.24, 1.12, ease(u / d)), 540, 720): downstairs23(c, t, 6, .86, 0, lambda c: climb(c, t, [1.30 - .42 * u, 1.52 - .42 * u, 1.74 - .42 * u, 1.96 - .42 * u]), lambda c: him23(c, 540 + 20 * u, y, 560 / z, face=False, feet=wk(t, 11, .05, .05) if u < .5 else ((-.08, 0), (.08, 0)), hands=((-.17, .14), (.17, .14))))
    vignette(c, .36)
def s_6b(c, t, u, d):
    """Two lanes."""
    v = lerp(.10, .52, u / d); y, w, z = dz23(v); k = out_cubic(ramp(u, .0, .28))
    downstairs23(c, t, 6, .86, out_cubic(ramp(u, .10, .50)), lambda c: climb(c, t, [.78 - .42 * u, 1.0 - .42 * u, 1.22 - .42 * u, 1.44 - .42 * u, 1.66 - .42 * u]), lambda c: him23(c, 540 + lerp(.04, .50, k) * w, y - 8 * abs(sm(t, 9)) / z, 590 / z, face=False, feet=((-.07, -.05 * max(0, sm(t, 9))), (.07, -.05 * max(0, -sm(t, 9)))), hands=((-.15, .17), (.25, .02)), swing=.3 * sm(t, 9)))
    vignette(c, .34)

# ---------------- five, four ----------------
def s_5a(c, t, u, d):
    landing(c, t, u, 5, .56, .86, .62, win=lambda c: ears(c, t)); (soundword(c, 'ARF!', 700, 560, 150, rgb('FFE08A'), u - .70, .8, 20, -30, .10, .2) if u > .70 else None); vignette(c, .36)
def s_5b(c, t, u, d): reveal(c, t, u, d, 5, lambda c: pup23(c, 0, -.02, .86, t, .10 * sm(t, 5)), z=(1.0, 1.18))
def s_5c(c, t, u, d):
    """It practiced this."""
    k = ease(ramp(u, .12, .5))
    with Cam(c, lerp(1.0, 1.08, ease(u / d)), 540, 860): car_in(c, t); pup23(c, 540, 1240, 840, t, .20 * k, 1.0, 1 if .26 < u < .33 else 0, 1 - k, lerp(1.0, 1.42, k), k)
    vignette(c, .28)
def tear(c, x, y, r): c.new_path(); c.move_to(x, y - r * 1.5); c.curve_to(x + r * .8, y - r * .3, x + r, y + r * .8, x, y + r); c.curve_to(x - r, y + r * .8, x - r * .8, y - r * .3, x, y - r * 1.5); c.close_path(); fill_stroke(c, rgb('8FE0FF'), r * .32)
def s_5d(c, t, u, d):
    """He is going to remember this."""
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860):
        lgrad(c, 0, 280, 0, 1400, ((0, '5C8894', 1), (1, '345866', 1))); c.paint(); [(rr(c, -60 + 230 * i - (115 if j % 2 else 0), 120 + 110 * j, 214, 96, 8), fillc(c, '6C98A4', .35)) for j in range(15) for i in range(6) if (i * 5 + j * 3) % 4 < 2]; c.save(); c.translate(-10, -40); c.scale(1.0, 1.0); rrect_(c, 760, 420, 210, 470, 14, rgb('26405A'), 14); c.save(); rr(c, 766, 426, 198, 458, 12); c.clip(); glow(c, 865, 700, 360, rgb('FFC46A'), .9); pup23(c, 865, 1010 - 150 * abs(math.sin(t * 6)), 330, t, lit=.16); c.restore(); c.restore()
        bust(c, 440, 890, 205, t, hands=((-1.0, 3.9), (.66, .52)), bends=(1, 1), pack=False, mood='sad', look=(.9, -.1) if u < .5 else (-.2, .3), halo=False, tilt=-.06 + .02 * sm(t, 9)); [tear(c, 440 + (-86 if i % 2 else 92), 940 + 250 * ((u * 1.1 + i * .5) % 1), 17) for i in range(2) if u > .12]
    vignette(c, .34)
def s_4a(c, t, u, d): landing(c, t, u, 4, .56, .84, .62, win=lambda c: curlers(c, t)); vignette(c, .36)
def s_4b(c, t, u, d): reveal(c, t, u, d, 4, lambda c: mom23(c, 0, -.02, 1.22, t, 1.0, tilt=.06 * sm(t, 3)), z=(1.0, 1.24), lit=.66, notes=.8)
def s_4c(c, t, u, d):
    """Oh, come on."""
    a = .16; k = u > a; j = 7 * math.exp(-(u - a) * 7) * sm(t, 50) if k else 0
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 860, j):
        if k: car_in(c, t); mop23(c, 540, 1268, 900, t)
        else: car_in(c, t, lamp=.5); mom23(c, 540, 1268, 900, t, 1.0)
    if k and u - a < .09: wash(c, (1, 1, .92), .75 * (1 - (u - a) / .09))
    vignette(c, .28)
def s_4d(c, t, u, d):
    """The real one."""
    k = out_back(ramp(u, .02, .26), 1.3)
    with Cam(c, 1.0, 540, 900): stair23(c, t, 4, .74, 0, .4); him23(c, 300, 1262, 430, mood='smug', look=(.5, -1), lean=-.05, hands=((-.10, .17), (.13, .15)))
    with Cam(c, max(.02, k), 400, 900):
        [(c.new_path(), c.arc(x, y, r, 0, 2 * math.pi), fill_stroke(c, PAPER, 10)) for x, y, r in ((418, 872, 18), (470, 836, 28))]; rr(c, 404, 306, 604, 520, 110); fill_stroke(c, PAPER, 14); c.save(); rr(c, 422, 324, 568, 484, 96); c.clip(); c.set_source_rgb(*rgb('CFE6EE')); c.paint(); q = (t * 1.35) % 1; [(c.rectangle(380, 330 + 118 * (i - q), 660, 118), fillc(c, 'B4D2DC' if (i + int(t * 1.35)) % 2 else 'C2DCE4'), line(c, [(380, 330 + 118 * (i - q)), (1040, 330 + 118 * (i - q))], 7, INK, .55)) for i in range(6)]; momback23(c, 706, 792, 430, t); c.restore()
    vignette(c, .32)

# ---------------- three, two ----------------
def eyes23(c, x, y, r, look=(0, 0), blink=0.0): [(oval(c, x + k * r * .95, y, r * .62, r * .74 * (1 - .9 * blink)), fillc(c, (1, 1, 1)), oval(c, x + k * r * .95 + look[0] * r * .24, y + look[1] * r * .24, r * .26, r * .30 * (1 - .9 * blink)), fillc(c, INK)) for k in (-1, 1)]
def s_3(c, t, u, d):
    """Clunk. Clunk. Clunk."""
    a = on(f3, 4) - .10; dk = (0, .38, .64, .87)[0 if u < a else 1 if u < a + .17 else 2 if u < a + .34 else 3]; car = lerp(4.5, 2.15, ease(ramp(u, .0, d))); p = ramp(u, 0, a + .1) * .42; x, y, f = onsect23(3, p)
    with at_(c, lerp(1.49, 1.54, ease(u / d)), 502, fy23(2.75), 540, 800):
        def me(c): him23(c, x, y, 118, facing=f, lean=.10 * f, mood='scared', look=(f, 0), feet=wk(t, 14, .13, .06) if u < a + .3 else None, hands=((-.14, .10), (.14, .10)))
        section23(c, t, car, 9, None, .84, 0, 1 if u > .2 else 0, lambda c: (suitcase23(c, -.26, 0, .34), pup23(c, .22, 0, .46, t)), floors=(1, 10)); me(c)
        if dk: c.push_group(); c.set_source_rgba(.02, .02, .08, dk); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); soft(c, 765, fy23(car) - 75, 190, 170, (0, 0, 0), .97); c.set_operator(cairo.OPERATOR_OVER); g = c.pop_group(); c.set_source(g); c.paint(); (eyes23(c, x + 4 * f, y - 84, 9, (1, .2), 1 if u > a + .62 and u < a + .70 else 0) if dk > .8 else None)
    vignette(c, .40)
def s_2a(c, t, u, d):
    """Nothing."""
    x, y = onstair23(.88); k = ease(u / d)
    with Cam(c, lerp(1.06, 1.20, k), 640, 880):
        stair23(c, t, 2, .34, 0, 0, him=lambda c: him23(c, x, y, 390, mood='scared', look=(1, -.1) if u < 1.5 else (.2, .1), lean=.18, hands=((-.14, .15), (.22, -.04)), feet=((-.12, -.09), (.13, .03)), halo=True, blink=1 if .82 < u < .90 else 0)); glow(c, 850, 474, 300, rgb('5CF08A'), .55); rrect_(c, 758, 438, 184, 70, 12, rgb('27A060'), 9); text(c, 'EXIT', 850, 490, 52, PAPER); glow(c, x + 30, y - 300, 420, rgb('C9D4FF'), .30)
    vignette(c, .56)
def s_2b(c, t, u, d):
    """It is already on its way."""
    n = lerp(2, 1, ease(ramp(u, .22, .66)))
    with Cam(c, lerp(1.56, 1.74, ease(u / d)), 540, 640, 0, 130): hall23(c, t, 2, .40, None, 0, dict(open_=.03, num=n, notes=0, lamp=.9, call=0, lit=.62), lamps=0); glow(c, 540, 480, 260, rgb('FFD07A'), .35)
    vignette(c, .56)

# ---------------- one ----------------
DX, DY, DW = (290, 790), 1130, 350
def exits(c, t, k=0.0, a_=0.0, open_=0.0, outside=None, good=0.0, lit=.86):
    c.set_source_rgb(*rgb('4E5C80')); c.paint(); [(rr(c, -60 + 230 * i - (115 if j % 2 else 0), 60 + 104 * j, 216, 92, 8), fillc(c, '5C6A90', .45)) for j in range(12) for i in range(6) if (i * 5 + j * 7) % 4 < 2]; c.rectangle(-60, DY, W + 120, 1000); fillc(c, '39446A'); line(c, [(-60, DY), (W + 60, DY)], 12, INK)
    exitdoor23(c, DX[0], DY, DW, t, 'A', cold=1.0, lit=lit, k=k, open_=open_, outside=outside); exitdoor23(c, DX[1], DY, DW, t, 'B', warm=1.0, lit=lit, k=k); notes23(c, DX[1] + 60, DY - 120, 52, t, .9, 3, 4, .2, .8)
def paws(c, t):
    """Somebody is standing behind the warm one."""
    [oval(c, DX[1] + x + 7 * sm(t, 8, x), DY - 3, w, 9) or fillc(c, '3A1A14') for x, w in ((-104, 20), (-62, 20), (56, 15), (118, 15))]
def s_1a(c, t, u, d):
    """Left or right."""
    lx = -1 if u < .85 else 1
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 860): exits(c, t); paws(c, t); him23(c, 540, 1212, 300, mood='scared', look=(lx, -.4), hands=((-.17, .14), (.17, .14)))
    vignette(c, .38)
def s_1b(c, t, u, d):
    """Back of the hand."""
    j = 3 * sm(t, 44)
    with at_(c, lerp(1.62, 1.72, ease(u / d)), 300, 800, 540, 800): exits(c, t); [puff(c, 420 + 20 * i + 30 * u, 820 - 60 * u - 26 * i, 16 + 14 * u + 5 * i, (.90, .97, 1), .5 * (1 - u / d)) for i in range(4)]; c.save(); c.translate(372 + j, 850); c.rotate(-.50); c.scale(92, 92); line(c, [(0, .62), (.40, 9)], .86, INK); line(c, [(0, .62), (.40, 9)], .66, TEAL); c.restore(); backhand19(c, 372 + j, 850, 92, -.50)
    [soft(c, 200 + 180 * i, 1180 - 200 * ((t * .3 + i * .27) % 1), 90, 40, (.85, .95, 1), .25) for i in range(5)]; vignette(c, .36)
def s_1c(c, t, u, d):
    """Oh no. It is good."""
    with at_(c, lerp(1.34, 1.42, ease(u / d)), 700, 860, 540, 830): exits(c, t); paws(c, t); warmwave23(c, [(700, 1122), (640, 1040), (560, 980), (598 - 14 * u, 900)], t, .95, 26); him23(c, 520, 1150, 400, mood='happy', look=(.9, .1), lean=.16, hands=((-.14, .16), (.17, .08)))
    vignette(c, .34)
def s_ab(c, t, u, d):
    """A or B."""
    b = on(f1, 18); k = out_back(ramp(u, .02, .24), 1.8); T0 = f1.t1 + .02; q = clamp((t - T0) / (ans.t0 - .06 - T0))
    exits(c, t, k); paws(c, t); him23(c, 540, 1212, 300, mood='scared', look=(sm(t, 5) > 0 and 1 or -1, -.4), hands=((-.17, .14), (.17, .14)))
    if t >= T0:
        with Cam(c, .80, 540, 600): timer3(c, 540, 600, q)
    vignette(c, .32)
def coldstreet(c):
    c.set_source_rgb(*rgb('16205A')); c.paint(); lgrad(c, 0, 380, 0, 1130, ((0, '1A2466', 1), (1, '5A78C8', 1))); c.paint(); [(c.rectangle(110 + 52 * i, 760 - 60 * (i % 3), 46, 400), fillc(c, '2A3580')) for i in range(8)]; [(c.rectangle(122 + 52 * i, 800 + 40 * (i % 2), 10, 16), fillc(c, 'FFD27A', .9)) for i in range(8)]; c.rectangle(60, 1050, 480, 120); fillc(c, 'E4ECFF')
def s_cold(c, t, u, d):
    """Air."""
    o = out_cubic(ramp(u, .06, .34)); run = ramp(u, .26, d); s = lerp(420, 250, run); x, y = lerp(470, 300, ease(run)), lerp(1250, 1120, run)
    with at_(c, lerp(1.30, 1.46, ease(u / d)), 330, 850, 540, 800):
        exits(c, t, 1, open_=o, outside=coldstreet)
        if o > .1: c.save(); c.rectangle(DX[0] - DW * .48, DY - DW * 1.95, DW * .96, DW * 1.95); c.clip(); (him23(c, x, y, s, face=False, feet=wk(t, 17, .14, .09), hands=((-.22, -.02), (.22, -.02))) if run > .35 else None); c.restore(); (him23(c, x, y, s, face=False, feet=wk(t, 17, .14, .09), hands=((-.22, -.02), (.22, -.02))) if run <= .35 else None)
        else: him23(c, x, y, s, face=False, hands=((-.16, .12), (.10, -.06)))
        R = random.Random(5); [puff(c, 150 + (R.uniform(0, 420) + 260 * (t * R.uniform(.7, 1.5) + R.random()) % 1 * 1.6), 480 + R.uniform(0, 700), R.uniform(4, 9), (1, 1, 1), .9 * o) for _ in range(46)]
    vignette(c, .28)
def s_warm(c, t, u, d):
    """What was behind B."""
    a = on(ans, 8) - .05; c.set_source_rgb(*rgb('56648C')); c.paint(); [(rr(c, -60 + 190 * i - (95 if j % 2 else 0), 80 + 92 * j, 178, 80, 6), fillc(c, '6674A0', .4)) for j in range(12) for i in range(4) if (i * 5 + j * 7) % 4 < 2]; c.rectangle(-60, 1200, 520, 900); fillc(c, '3E4A72')
    c.save(); c.rectangle(500, -20, 700, 2000); c.clip(); c.set_source_rgb(*rgb('4A1C1E')); c.paint(); glow(c, 860, 1100, 700, rgb('FF8A2E'), .75); lift23(c, 860, 1200, 300, t, 1, 1, lambda c: (pup23(c, -.16, 0, .52, t), mom23(c, .20, 0, .98, t, .4)), 1.0, notes=1, panel=False); flames19(c, 480, 1130, 1230, 420, t, 7, 5); waffles23(c, 690, 1206, 200, t); flames19(c, 470, 1140, 1260, 210, t + 3, 9, 8); sparks19(c, t, 560, 1060, 1180, 460, 24); c.rectangle(480, 1200, 700, 900); fillc(c, '2E1420'); c.restore()
    c.rectangle(452, -20, 60, 470); fill_stroke(c, rgb('8A93B8'), 13); c.rectangle(470, 450, 36, 750); fill_stroke(c, rgb('C9744A'), 13); glow(c, 488, 900, 260, rgb('FF7A2E'), .55 + .15 * sm(t, 9)); rrect_(c, 420, 836, 52, 26, 10, rgb('C9D0EE'), 9); c.rectangle(-60, 1196, 560, 14); fillc(c, INK); [hot23(c, 440 - 34 * i, 700 + 150 * i, t + i) for i in range(3)]
    him23(c, 210, 1204, 470, mood='shock', look=(1, 0), lean=-.16, hands=((-.18, .06), (.20, -.10)), feet=((-.14, 0), (.08, 0)))
    if u > a: cross_(c, 488, 700, 130, u - a)
    vignette(c, .34)
def hot23(c, x, y, t): c.new_path(); [c.line_to(x + 14 * math.sin(i * .8 - t * 6), y - 14 * i) for i in range(9)]; c.set_source_rgba(*rgb('FFB48A'), .8); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------------- out, and up ----------------
UP = -104      # the street, moved up so that nobody stands behind the captions
def s_out(c, t, u, d):
    """Everybody got out."""
    with Cam(c, lerp(1.0, 1.06, ease(u / d)), 540, 900, 0, UP): ground23(c, 'night', -210, 40); hotel23(c, 700, 1216, 432, t, 'night', smoke=1.2); truck19(c, 160, 1262, 560, t, .95); [guest23(c, x, y, s, k, t, 1.0, (.3, -.6)) for x, y, s, k in ((560, 1330, 330, 0), (940, 1326, 330, 1), (728, 1346, 236, 2))]; him23(c, 350, 1346, 390, mood='calm', look=(.6, -.6), hands=((-.16, .16), (.16, .16)))
    snow(c, t, .25, .6, .6, (0, 1)); vignette(c, .34)
def lobby(c, t, z=1.0): ground23(c, 'night', -210, 0); hotel23(c, 640, 1216, 1500, t, 'night', fire=0, smoke=0)
def s_noback(c, t, u, d):
    """It has a lobby, too."""
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 900, 0, UP): lobby(c, t); glow(c, 640, 1080, 420, rgb('FFD07A'), .45 + .2 * sm(t, 5)); guest23(c, 906, 1336, 400, 3, t, 1.0, (-.6, 0), 'shock'); notes23(c, 640, 1040, 60, t, .9, 4, 3); him23(c, 330, 1340, 500, mood='cross', look=(-.5, .1), hands=((.10, .13), (-.10, .15)))
    snow(c, t, .25, .6, .6, (0, 1)); vignette(c, .32)
def s_trolley(c, t, u, d):
    """Not even a little."""
    k = out_back(ramp(u, .02, .40), 1.2)
    with Cam(c, lerp(1.10, 1.18, ease(u / d)), 520, 960, 0, UP - 20): lobby(c, t); c.save(); c.rectangle(-40, 0, 1200, 1500); c.clip(); waffles23(c, 640, lerp(1218, 1300, k), lerp(190, 280, k), t); c.restore(); warmwave23(c, [(560, 1000), (470, 930), (410, 860), (384, 900)], t, .95 * ramp(u, .3, .5), 26); him23(c, 270, 1330, 520, facing=-1, mood='cross', look=(-.8, -.1), nose=True, hands=((.14, .10), (-.10, .12)), swing=.2)
    snow(c, t, .25, .6, .6, (0, 1)); vignette(c, .32)
def s_dawn(c, t, u, d):
    """The other thing that goes up."""
    k = ease(clamp(u / d))
    with Cam(c, lerp(1.0, 1.04, k), 540, 900): ground23(c, 'dawn', -210, 40); sun_(c, 250, lerp(1010, 720, k), 74, t); rays(c, 250, lerp(1010, 720, k), t, .16); hotel23(c, 700, 1220, 470, t, 'dawn', fire=0, burnt=1, smoke=.35); truck19(c, 170, 1262, 520, t, 1.0, .3)
    vignette(c, .14)
def s_made(c, t, u, d):
    """He forgot to give it back."""
    SUNNY[0] = 1.0; r = .22 * sm(t, 4.2)
    with Cam(c, lerp(1.0, 1.05, ease(u / d)), 540, 880): ground23(c, 'dawn', -330, -120); sun_(c, 860, 560, 80, t); rays(c, 860, 560, t, .14); bust(c, 430, 880, 205, t, hands=((-1.0, 3.9), None), pack=False, mood='happy', look=(.8, .1), halo=True); key23(c, 772, 900, 190, r); sleeve(c, (598, 1238), (756, 850), 205, -1)
    vignette(c, .14)

# ---------------- the next night ----------------
def camp23(c, t, lamp=.8, fire=1.0, dark=0.0):
    blit(c, assets.woods('night', gap=1.0), -110, 0); tent_out(c, 240, 1262, 470, t, lamp); campfire23(c, 850, 1262, 230, t, fire) if fire > .02 else None
def hangkey(c, t, sw=0.0): line(c, [(398, 1016), (398, 1044)], 6, INK); key23(c, 398, 1046, 60, sw)
def s_woods(c, t, u, d):
    """Fresh air."""
    with Cam(c, lerp(1.09, 1.15, ease(u / d)), 540, 900, 0, -88): camp23(c, t); hangkey(c, t, .05 * sm(t, 2)); sit(c, 612, 1276, 300, t, cross=True, mood='happy', look=(.4, -.2)); line(c, [(700, 1206), (800, 1090)], 9, INK); rrect_(c, 786, 1060, 34, 34, 8, rgb('FFF6E9'), 7)
    vignette(c, .44)
def s_nofloors(c, t, u, d):
    """He checked."""
    a, b = on(woods, 8), on(woods, 10); c.set_source_rgb(*rgb('E0954A')); c.paint(); lgrad(c, 0, 200, 0, 1500, ((0, 'B8662E', 1), (.6, 'F2B25A', 1), (1, 'E0954A', 1))); c.paint(); [line(c, [(540, 180), (x, 1500)], 9, rgb('8E4A22'), .7) for x in (-240, 1320)]; line(c, [(540, 180), (540, 900)], 7, rgb('8E4A22'), .4); glow(c, 540, 420, 720, rgb('FFF0B0'), .6)
    with Cam(c, lerp(1.0, 1.04, ease(u / d)), 540, 900):
        rrect_(c, 150, 1010, 780, 190, 90, rgb('6C7BE0'), 14); head(c, 330, 1000, 128, mood='happy' if u > .2 else 'calm', look=(.6, -.7), tilt=-.10, halo=False); rrect_(c, 268, 1080, 700, 210, 96, rgb('4FB8A8'), 14); [line(c, [(420 + 130 * i, 1090), (420 + 130 * i, 1280)], 8, rgb('2E8A80')) for i in range(4)]
        for i, (q, fn) in enumerate(((a, lambda c, x, y: (rrect_(c, x - 92, y - 104, 184, 208, 22, rgb('8A93B8'), 13), text(c, '9', x, y + 62, 190, rgb('FFD24A'), stroke=10))), (b, lambda c, x, y: (rrect_(c, x - 74, y - 118, 148, 236, 26, rgb('E8B452'), 13), [(c.new_path(), c.arc(x, y + k * 54, 42, 0, 2 * math.pi), fill_stroke(c, rgb('F4E6C8'), 10), poly(c, [(x - 20, y + k * 54 - k * 12), (x + 20, y + k * 54 - k * 12), (x, y + k * 54 + k * 20)]), fillc(c, INK)) for k in (-1, 1)])))):
            z = out_back(ramp(u, q - .04, q + .18), 1.7); x, y = (330, 760)[i], 590
            if z > .03:
                with Cam(c, z, x, y, rot=(-.06, .06)[i]): fn(c, x, y)
                e = out_cubic(ramp(u, q + .20, q + .34)); (line(c, [(x - 118, y - 118), (x - 118 + 236 * e, y - 118 + 236 * e)], 50, INK), line(c, [(x - 118, y - 118), (x - 118 + 236 * e, y - 118 + 236 * e)], 27, rgb('F0283C'))) if e > .02 else None
    vignette(c, .36)
def lastlift(c, t, o, lamp=1.0, **k): lift23(c, 540, 1066, 300, t, o, 1, lambda c: (mop23(c, -.20, -.04, 1.16, t), waffles23(c, .27, -.05, .29, t), suitcase23(c, -.33, .02, .27, 1.0, False), pup23(c, .06, .03, .44, t, .08 * sm(t, 5))), .98, lamp, **k)
def s_trees(c, t, u, d):
    """Nothing but trees."""
    a = DING - START['s_trees']; g = ramp(u, a - .02, a + .12)
    with Cam(c, lerp(1.0, 1.03, ease(u / d)), 540, 900):
        camp23(c, t, .8, 0)
        if g > .02: glow(c, 540, 900, 620, rgb('FFC46A'), .55 * g); lift23(c, 540, 1066, 300, t, 0, 9, None, lerp(.2, .98, g), g, g)
        else: wash(c, (.01, .02, .08), .18)
        hangkey(c, t, .04 * sm(t, 2) + (.55 * math.exp(-(u - a) * 1.6) * math.sin((u - a) * 15) if u > a else 0)); 
        head(c, 250, 1176, 66, mood='calm' if u < a else 'shock', look=(0, .1) if u < a else (1, -.3), halo=False, blink=1 if .7 < u < .8 else 0)
    vignette(c, .44)
def s_end(c, t, u, d):
    """Going down?"""
    o = out_cubic(ramp(u, .04, .42))
    with Cam(c, lerp(1.03, 1.0, ease(u / d)), 540, 900): camp23(c, t, .8, 0); glow(c, 540, 900, 700, rgb('FFC46A'), .5); lastlift(c, t, o, notes=1); hangkey(c, t, .30 * math.sin(t * 9) * math.exp(-u * .8)); head(c, 250, 1176, 66, mood='scared' if u < 1.5 else 'tired', look=(1, -.2), halo=False)
    vignette(c, .40)

SHOTS = [(0, s_hook), (hook.at(5) - .06, s_inside), (hook.at(11) - .08, s_wink), (call.t0 - .06, s_radio), (call.at(2) - .06, s_ninth), (call.at(6) - .10, s_key), (call.at(17) - .08, s_low), (count.t0 - .06, s_six), (count.at(6) - .08, s_yest), (e1.t0 - .40, s_e1),
         (no.t0 - .06, s_no), (no.at(1) - .06, s_shaft), (no.at(8) - .08, s_burns), (title.t0 - .10, s_title),
         (f8.t0 - .06, s_8a), (f8.at(1) - .12, s_8b), (f8.at(4) - .06, s_8c), (f8.at(7) - .08, s_8d), (f7.t0 - .06, s_7a), (f7.at(1) - .12, s_7b), (f7.at(1) + .52, s_7c), (f7.at(2) - .06, s_7d), (f6.t0 - .06, s_6a), (f6.at(2) - .08, s_6b),
         (f5.t0 - .06, s_5a), (f5.at(1) - .12, s_5b), (f5.at(2) + .34, s_5c), (f5.at(3) - .08, s_5d), (f4.t0 - .06, s_4a), (f4.at(1) - .12, s_4b), (f4.at(4) - .28, s_4c), (f4.at(6) - .08, s_4d), (f3.t0 - .06, s_3), (f2.t0 - .06, s_2a), (f2.at(3) - .12, s_2b),
         (f1.t0 - .06, s_1a), (f1.at(5) - .06, s_1b), (f1.at(9) - .06, s_1c), (f1.at(17) - .06, s_ab), (ans.t0 - .06, s_cold), (ans.at(4) - .06, s_warm), (out.t0 - .06, s_out), (out.at(4) - .06, s_noback), (out.at(8) - .08, s_trolley),
         (sun.t0 - .06, s_dawn), (sun.at(5) - .08, s_made), (woods.t0 - .06, s_woods), (woods.at(8) - .06, s_nofloors), (woods.at(12) - .06, s_trees), (end.t0 - .42, s_end)]
START = {f.__name__: a for a, f in SHOTS}
STARTS = [a for a, _ in SHOTS] + [TOTAL]
DAY = {'s_dawn', 's_made'}
LABEL = {'s_yest': 'YESTERDAY', 's_woods': 'NEXT NIGHT', 's_nofloors': 'NEXT NIGHT'}

def draw(c, t):
    c.set_source_rgb(*rgb('0B0E2A')); c.paint(); i = max(j for j in range(len(SHOTS)) if STARTS[j] <= t + 1e-6); f = SHOTS[i][1]; nm = f.__name__; _now[0] = nm; SUNNY[0] = 0.0
    c.save(); f(c, t, t - STARTS[i], STARTS[i + 1] - STARTS[i]); c.restore(); SUNNY[0] = 0.0
    if nm in LABEL: k = out_back(clamp((t - START['s_woods' if nm == 's_nofloors' else nm]) / .22), 1.5); w = 250; rrect_(c, 540 - w, 154, 2 * w, 120, 40, INK, 0); text(c, LABEL[nm], 540, 242, 76 * max(.05, k), SUN_L)
    elif nm in ('s_trees', 's_end'): night_clock(c, 133 if t < DING else 134, M0, M1)
    elif nm != 's_title': night_clock(c, CLOCK(t), M0, M1, pulse=.5 + .5 * math.sin(t * 5) if nm in DAY else 0)
    draw_caption(c, CH, t, CAP_Y)

if __name__ == '__main__':
    print('length', round(TOTAL, 2), 's,', len(SHOTS), 'shots; longest', round(max(b - a for a, b in zip(STARTS, STARTS[1:])), 2))
    m = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if m == 'sheet':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 0; ts = [a + (b - a) * .62 for a, b in zip(STARTS, STARTS[1:])]; stills(draw, ts[P * 10:P * 10 + 10], f'out/ep23_s{P}.jpg', 5, .34)
    elif m == 'at': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 5, .34)
    elif m == 'big': stills(draw, [float(x) for x in sys.argv[3:]], sys.argv[2], 3, .55)
    elif m == 'render': render(draw, TOTAL, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif m == 'shots': [print(f'{a:6.2f} {b - a:5.2f} {f.__name__}') for (a, f), b in zip(SHOTS, STARTS[1:])]
