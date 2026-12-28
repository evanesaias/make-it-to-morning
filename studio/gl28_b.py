"""GL28, parts 3 to 5: water day; the grand prize; the quietest place in the country."""
from gl28_base import *
from gl28_a import alley, barber, wc, hall, goat
SA_ = []
def cut(*w):
    def g(f): dt = w[-1] if isinstance(w[-1], float) else -.05; q = w[:-1] if isinstance(w[-1], float) else w; SA_.append((A(*q) + dt, f)); return f
    return g
BACK = RY(math.pi); WAT = rgb('7FD6FF'); BLUE = rgb('3F8AE8')
def flash(lines, t, u, light=None):
    """Back at the bathroom door, in blue, with what he said."""
    hall(t, shake=.5); K.pic(('fl', tuple(lines)), lambda c: [ctext(c, s, 500, 135 + 145 * i, 140, rgb('FFE24A'), stroke=28) for i, s in enumerate(lines)], T(0, 1.35, -1.2) @ RZ(.03 * math.sin(t * 9)) @ S(1.7, .55, 1), 1000, 320, 1.0); return shot((0, 1.35, punch(u, 1.3, .7)), (0, 1.32, -2.4), 36, t, dict(IN, sunc=(.2, .2, .3), ambs=(.40, .42, .62), ambg=(.30, .30, .46)), hh=.1)
# ---- 3. water day ----
def jet(p, q, t, n=16, h=.5, r=.035):
    """Water from p to q in a bow."""
    for i in range(n): k = ((t * 1.7 + i / n) % 1); put('ball2', T(*[lerp(a, b, k) for a, b in zip(p, q)]) @ T(.03 * math.sin(i * 5), h * 4 * k * (1 - k), .03 * math.cos(i * 7)) @ S(r * (1 + .5 * k)), WAT, .3)
def fountain(M, t, s=1.0, n=8):
    M = M @ S(s); put('cyl20', M @ T(0, .16, 0) @ S(.95, .32, .95), rgb('D9D4C8')); put('cyl20', M @ T(0, .31, 0) @ S(.84, .05, .84), WAT, .2); put('cyl', M @ T(0, .6, 0) @ S(.10, .8, .10), rgb('D9D4C8')); put('cyl20', M @ T(0, .95, 0) @ S(.36, .10, .36), rgb('D9D4C8')); put('ball2', M @ T(0, 1.1, 0) @ S(.12, .20, .12), WAT, .4)
    for i in range(n):
        a = i * 2 * math.pi / n; p = at(M, (.1 * math.cos(a), 1.15, .1 * math.sin(a))); q = at(M, (.62 * math.cos(a), .34, .62 * math.sin(a))); jet(p, q, t + i * .13, 5, .16 * s, .045 * s)
def bunting(z, y=4.4): [put('cone', T(-8 + .8 * i, y - .35 * math.sin((i % 7) * math.pi / 7), z) @ RX(math.pi) @ S(.22, .42, .04), (BLUE, WHITE, rgb('7FD6FF'))[i % 3]) for i in range(21)]
def square(t, banner=True, f=True):
    lawn(rgb('D9CDB4'), 120); [building(T(-13.5 + 6.6 * i, 0, -11), 6.2, 6 + (i * 5 % 4), rgb(HC[i % 6]), i, roof=rgb('B5533F') if i % 2 else None) for i in range(5)]; cloudy()
    if banner: [put('cyl', T(s * 4.3, 2.4, -5.5) @ S(.08, 4.8, .08), WOOD_D) for s in (1, -1)]; put('soft', T(0, 4.1, -5.5) @ S(8.4, 1.25, .06), BLUE); K.pic('wday', lambda c: ctext(c, 'HAPPY WATER DAY!', 700, 138, 150, WHITE, stroke=16), T(0, 4.1, -5.46) @ S(8.0, 1.12, 1), 1400, 196, .3)
    if f: [fountain(T(x, 0, z), t + x, s) for x, z, s in ((-3.6, -3.4, 1.1), (3.8, -3.6, 1.1), (0, -4.6, 1.3))]; bunting(-6.5, 5.6)
def folks(t, P, mouth='grin', **k): [person(T(x, .05 * abs(math.sin(t * 7 + i)), z) @ RY(a), t + i, **{**CROWD[i % 9], **dict(mouth=mouth, brow=.2, eye=.95, hands=((.32, 1.35 + .1 * math.sin(t * 8 + i), .15), (-.30, .85, .1))), **k}) for i, (x, z, a) in enumerate(P)]
@cut('c1')
def s_any(t, u, d):
    alley(); w = [A('c1', 'any', i) - .06 for i in (1, 2, 3)]; H = you(T(0, 0, .2), t, mouth='grit', brow=.9, eye=1.2, yaw=.9 * math.sin(t * 9), hands=((.12, .78, .24), (-.12, .78, .24)), **{k: v for k, v in knees(t * 9).items() if k in ('hip', 'feet')})
    q = [back(ramp(t, x, x + .2)) for x in w]; X_ = lambda M: K.pic('xx', lambda c: (c.set_source_rgb(*RED), c.set_line_width(56), c.set_line_cap(cairo.LINE_CAP_ROUND), c.move_to(46, 46), c.line_to(210, 210), c.stroke(), c.move_to(210, 46), c.line_to(46, 210), c.stroke()), M, 256, 256, 1.0)
    if q[0] > .02: M = T(-1.45, 0, -.5) @ RY(.3) @ S(max(.02, q[0])); put('box', M @ T(0, .95, -.05) @ S(.9, 1.9, .05), rgb('B5533F')); [put('box', M @ T(0, .2 * i, -.015) @ S(.9, .02, .02), rgb('E0A080')) for i in range(1, 10)]; put('box', M @ T(-.62, .95, .25) @ RY(1.1) @ S(.9, 1.9, .05), rgb('7FB8C8')); t > w[0] + .35 and X_(M @ T(0, 1.0, .1) @ S(.75))
    if q[1] > .02: M = T(1.35, 0, -.6) @ S(max(.02, q[1])); bush(M @ T(0, 0, -.1), s=1.2); cat(M @ T(0, .38, .25) @ S(1.1), t, shades=True, pearls=False); t > w[1] + .35 and X_(M @ T(0, 1.25, .2) @ S(.5))
    if q[2] > .02: M = T(.85, 0, .55) @ S(max(.02, q[2])); put('taper', M @ T(0, .2, 0) @ RX(math.pi) @ S(.42, .4, .42), METAL); goat(M @ T(.0, -.32, -.42) @ S(.8), t, bangs=True, key=False) if 0 else put('cyl20', M @ T(0, .39, 0) @ S(.2, .02, .2), INK); K.pic('hole2', lambda c: ctext(c, 'HOLE', 128, 90, 80, INK), M @ T(0, .2, .20) @ RX(.10) @ S(.32, .16, 1), 256, 128); t > w[2] + .3 and X_(M @ T(0, .62, .1) @ S(.36))
    return shot((0, 1.5, 3.6), (0, .98, -.2), 38, t, OUT, hh=.2)
@cut('c1', 'and', 2)
def s_banner(t, u, d): square(t, f=False); w = A('c1', 'happy') - .3; k = ease(ramp(t, w - .5, w + .4)); return shot((0, 1.8, 5.5), (0, lerp(1.2, 3.7, k), -5.5), 42, t, OUT, hh=.3, reach=14)
@cut('c2')
def s_town(t, u, d): square(t); r = np.random.default_rng(2); [mini(T(x, 0, z) @ RY(a), i, t, mouth='grin', up=.10 * abs(math.sin(t * 7 + i)), eye=.9) for i, (x, z, a) in enumerate(zip(r.uniform(-6.5, 6.5, 26), r.uniform(-7.5, -1.2, 26), r.uniform(-.7, .7, 26))) if abs(x) > .8 or z < -5]; M = T(0, 0, 1.6) @ BACK; you(M, t, hands=((.12, .78, .24), (-.12, .78, .24)), **{k: v for k, v in knees(t * 5).items() if k in ('hip', 'feet')}); gary(T(.75, 0, 1.6) @ BACK, t); return shot((.4, 2.3, 6.6 - .5 * u), (.2, 1.6, -3), 42, t, OUT, hh=.4, reach=14)
@cut('c2', 'nine')
def s_nine(t, u, d): lawn(rgb('D9CDB4'), 120); cloudy(); [building(T(-13.5 + 6.6 * i, 0, -13), 6.2, 7, rgb(HC[i % 6]), i) for i in range(5)]; [fountain(T(-2.6 + 2.6 * (i % 3), 0, .4 - 2.7 * (i // 3)), t + i, 1.05, 7) for i in range(9)]; return shot((lerp(-1.2, 1.2, u / d), 3.2, 5.6), (0, .8, -2.2), 42, t, OUT, hh=.2, reach=12)
def wtruck(t): 
    put('soft', T(0, .8, -2) @ S(5.4, .5, 2.2), rgb('4F9BE8')); put('soft', T(-3.4, 1.3, -2) @ S(1.5, 1.6, 2.1), rgb('E8503A')); put('box', T(-3.6, 1.7, -.93) @ S(.8, .6, .04), rgb('BFE6F7'), .3); [put('cyl20', T(x, .42, -.95) @ RX(math.pi / 2) @ S(.42, .28, .42), INK) for x in (-3.2, -1.4, 1.6)]; r = np.random.default_rng(7)
    [put('rock', T(x, y, -2.2) @ RY(x * 7) @ S(s), mix(rgb('8A8F9E'), rgb('5A6070'), k)) for x, y, s, k in zip(r.uniform(-2.0, 2.2, 30), r.uniform(1.1, 4.0, 30), r.uniform(.45, .8, 30), r.uniform(0, 1, 30))]; [put('box', T(-1.1 + .22 * i, 2.45, -1.42 + .06 * math.sin(i)) @ S(.16, 3.0, .06), mix(WAT, WHITE, .35 + .35 * math.sin(t * 13 + i * 2)), .3) for i in range(12)]; [put('ball2', T(-1.2 + .2 * i, 1.05 + .16 * abs(math.sin(t * 9 + i * 2)), -1.0) @ S(.17), WHITE, .3) for i in range(13)]; [put('ball2', T(-1.0 + .18 * i, 1.0 - 1.3 * ((t * 1.3 + i * .37) % 1), -.75) @ S(.06), WAT, .3) for i in range(12)]
@cut('c2', "there's", 1)
def s_wtruck(t, u, d): square(t, banner=False, f=False); wtruck(t); w = A('c2', 'truck') - .25; k = ease(ramp(t, w - .3, w + .2)); return shot((.3, 1.8, lerp(2.2, 5.2, k)), (lerp(0, -.6, k), lerp(2.6, 1.6, k), -2), 42, t, OUT, .004, hh=.2, reach=11)
def choir(t, sing=True, rows=3, big=None):
    for j in range(rows):
        put('soft', T(0, .15 + .35 * j, -1.2 - .75 * j) @ S(6.4, .3 + .7 * j, .75), rgb('8A5A34'))
        for i in range(9): x = -2.6 + .65 * i + .3 * (j % 2); c = CROWD[(i * 2 + j) % 9]; m = ('open' if (t * 2.6) % 1 < .55 else 'flat') if sing else 'flat'; person(T(x, .3 + .7 * j, -1.2 - .75 * j), 1.0, **{**c, **dict(top='4F9BE8', legs='4F9BE8', coat=True, skirt=False, tie=None, mouth=m, brow=.6, eye=.8, hands=((.13, 1.05, .30), (-.13, 1.05, .30)))}); put('soft', T(x, .3 + .7 * j + 1.05, -1.2 - .75 * j + .36) @ RX(-.5) @ S(.30, .22, .03), rgb('27335C'))
@cut('c2', "there's", 2)
def s_choir(t, u, d): square(t, banner=False, f=False); choir(t); return shot((lerp(-.8, .5, u / d), 2.1, 4.4), (0, 1.75, -1.8), 42, t, OUT, hh=.3, reach=11)
@cut('c2', 'and', 2)
def s_drip(t, u, d): square(t, banner=False, f=False); choir(t, rows=2); w = A('c2', 'drip') - .08; [K.pic('drip', lambda c: ctext(c, 'DRIP', 256, 128, 150, WHITE, stroke=30), T(x, 2.3 - .8 * ((t * 1.3 + p) % 1) + .55, -.4) @ S(.85, .28, 1), 512, 170, 1.0) for x, p in ((-1.2, 0), (0, .35), (1.2, .7))] if t > w else None; return shot((0, 1.75, punch(u, 2.0, 1.7) if t < w else punch(t - w, 1.7, 1.35)), (0, 1.75, -1.5), 42, t, OUT, .006 if t > w else 0, hh=.1)
@cut('g5')
def s_g86(t, u, d): w = A('g5', 'who', 2); q = t > w - .05; rays('1F4A8A', '4FB0E8', t); gary(T(0, .70, -.2), t, .46, mouth=talk('g5', t), brow=-.8 if q else .3, eye=1.25, arms=panic(t, 1.4), sweat=not q); return shot((0, 1.35, 2.4 if not q else punch(t - w + .05, 2.2, 1.45)), (0, 1.30, -.2), 38, t, RAY, .026 if q else .006, hh=0)
@cut('c3')
def s_hose(t, u, d): square(t, banner=False); M = T(1.5, 0, .3) @ RY(-1.35) @ S(.68); person(M, t, **KID, mouth='grin', brow=-.5, by=8, hands=((.10, 1.05, .45), (-.10, 1.05, .40))); p = at(M, (0, 1.08, .75)); put('cyl', along(at(M, (0, 1.05, .35)), p, .04), rgb('4DB356')); jet(p, (-.55, 1.45, .1), t * 1.8, 22, .12, .05); you(T(-.75, 0, 0) @ RY(.3), t, mouth='yell', eye=.2, brow=.9, tilt=.18, nod=-.1, hands=((.35, 1.5, .3), (-.3, 1.2, .3))); [put('ball2', T(-.6 + .5 * math.sin(i * 7) * ((t * 2 + i / 12) % 1), 1.5 + .5 * math.cos(i * 5) * ((t * 2 + i / 12) % 1), .25) @ S(.04), WAT, .4) for i in range(12)]; return shot((.2, 1.5, 3.4), (.1, 1.15, 0), 38, t, OUT, hh=.2)
@cut('c3', 'a', 3)
def s_melon(t, u, d): square(t, banner=False); k = back(ramp(u, .1, .35)); M = T(-.35, 0, 0); g = carry(T(-.35 - 1.25, 0, -.1), t, mouth='flat', brow=.6) if 0 else None; you(M, t, mouth='flat', eye=.8, brow=.5, look_=(0, 0) if u > .8 else (.4, -.5), hands=((.28, .98, .34), (-.28, .98, .34)), tear=False); put('ball2', M @ T(lerp(1.0, 0, k), 1.08, .38) @ S(.34, .27, .27), rgb('3F8A4A')); [put('ball2', M @ T(lerp(1.0, 0, k), 1.08, .38) @ RX(a) @ S(.343, .272, .03), rgb('2A5F34')) for a in (0, .7, 1.4, 2.1)]; person(T(.95, 0, -.1) @ RY(-.6), t, **CROWD[3], mouth='grin', eye=.9, hands=((.3, .9, .2), (-.35, 1.1, .4))); return shot((.1, 1.5, 2.9), (.15, 1.15, 0), 38, t, OUT, hh=.2)
def glass(M, k): put('cyl20', M @ T(0, .13, 0) @ S(.085, .26, .085), rgb('DCEFF6'), .15); k > .02 and put('cyl20', M @ T(0, .01 + .115 * k, 0) @ S(.088, .22 * k, .088), rgb('5FC0F0'), .25)
@cut('c3', 'and')
def s_oldlady(t, u, d):
    """She pours, he watches, nobody blinks."""
    square(t, banner=False); w = A('c3', 'pours') - .3; k = ramp(t, w, w + 2.2); tl = 1.05 * ease(ramp(t, w - .3, w + .1)); H_ = person(T(0, 0, -.3), 1.0, **OLDLADY, eye=.78, brow=-.1, mouth='smile', look_=(0, 0), hands=((.20, 1.22, .42), (-.20, .98, .42))); specs(H_); a = T(.17, 1.26, .16) @ RZ(tl * .9 + .05); glass(a @ T(0, -.05, 0), 1 - k); glass(T(-.17, .92, .16), .15 + .8 * k)
    if 0 < k < 1: put('cyl', along((-.03, 1.35, .16), (-.16, 1.02 + .1 * k, .16), .014), WAT, .4)
    return shot((0, 1.5, 2.6 - .95 * ease(u / d)), (0, 1.34, -.1), 36, t, OUT, hh=.06)
@cut('c4')
def s_noreason(t, u, d): square(1.0, banner=False, f=False); H_ = person(T(0, 0, -.3), 1.0, **OLDLADY, eye=.75, brow=-.3, mouth='smile'); specs(H_); return shot((0, 1.60, punch(u, .55, .15)), (0, 1.57, -.3), 36, t, OUT, hh=.03)
def dancer(M, i, t, **k): p = t * 7.5; return person(M, t, **{**CROWD[i % 9], **knees(p), **dict(mouth='grin', brow=.2, eye=.95), **k})
def street2(t): town(0, w=6.0, side=6.3); bunting(-6, 5.0)
def gwalk(M, t, **k): h = carry(M @ T(0, -.06, 0), t, mouth='wobble', brow=1.0, eye=1.2, sweat=True, j=.03); p = t * 7.5; q = knees(p); q.pop('hands'); return you(M, t, **{**q, **dict(hands=h, mouth='grit', brow=.9, eye=1.15, sweat=True), **k})
@cut('c5')
def s_walk(t, u, d): street2(t); gwalk(T(.05 * math.sin(t * 7.5), 0, lerp(-.9, .3, u / d)), t); return shot((.6, 1.2, 3.4), (0, .92, 0), 38, t, OUT, hh=.3)
@cut('c5', "it's", 1)
def s_kneesclose(t, u, d): street2(t); M = T(0, 0, 0); q = knees(t * 7.5); you(M, t, **q, mouth='grit'); return shot((.25, .55, 1.6), (0, .38, 0), 36, t, OUT, hh=.1)
@cut('c5', 'and', 1)
def s_dance3(t, u, d): street2(t); gwalk(T(0, 0, .4), t, look_=(-.6, 0)); [dancer(T(x, 0, z), i, t) for i, (x, z) in enumerate(((-.95, -.7), (.95, -.8), (0, -1.7)))]; return shot((.2, 1.5, 4.0), (0, 1.0, -.2), 38, t, OUT, hh=.3)
@cut('c5', 'by')
def s_sixty(t, u, d):
    street2(t); gwalk(T(0, 0, .6), t, look_=(0, 0), brow=1.0); [dancer(T(-2.0 + 1.0 * i + .5 * (j % 2), 0, -.8 - 1.15 * j), i * 2 + j, t) for j in range(4) for i in range(5) if not (j == 0 and i == 2)]; p = t * 7.5
    [mini(T(-2.4 + .7 * i + .35 * (j % 2) + .07 * math.sin(p), 0, -5.6 - 1.0 * j) @ RZ(.07 * math.sin(p)), i * 2 + j, t, mouth='grin') for j in range(5) for i in range(8)]; return shot((0, lerp(1.6, 3.6, ease(u / d)), lerp(4.0, 5.6, ease(u / d))), (0, 1.0, -2.2), 40, t, OUT, hh=.3, reach=11)
@cut('c5', 'it', 1)
def s_name(t, u, d): rays('7A3AD0', 'F08AC0', t); K.pic('tg', lambda c: (ctext(c, 'THE', 400, 130, 130, WHITE, stroke=28), ctext(c, 'GARY', 400, 330, 230, rgb('FFE24A'), stroke=36)), T(.75, 1.62, .1) @ RZ(.06 * math.sin(t * 7)) @ S(1.35, .64, 1), 800, 380, 1.0); gary(T(-.62, .72 + .10 * abs(math.sin(t * 7.5)), -.1) @ RZ(.15 * math.sin(t * 7.5)), t, .42, mouth='yell', brow=1.0, eye=1.2, arms=panic(t)); return shot((0, 1.45, punch(u, 3.4, 2.9)), (0, 1.38, 0), 38, t, RAY, hh=.1)
@cut('c5', 'it', 2)
def s_remix(t, u, d): 
    rays('1D1B2A', '3FD0C0', t * 2); put('soft', T(0, .62, .25) @ S(2.0, .75, .7), INK); [(put('cyl20', T(s * .55, 1.02, .3) @ RY(t * 9) @ S(.30, .03, .30), rgb('3A3850')), put('box', T(s * .55, 1.04, .3) @ RY(t * 9) @ S(.5, .01, .04), GOLD), put('cyl20', T(s * .55, 1.045, .3) @ S(.09, .02, .09), RED)) for s in (1, -1)]; H_ = goat(T(0, .55 + .06 * abs(math.sin(t * 14)), -.75), t, bangs=True, key=False, eye=.8, nod=.25 * math.sin(t * 14), mouth=.3); [put('cyl20', H_ @ T(s * .15, .03, -.03) @ RZ(math.pi / 2) @ S(.10, .07, .10), RED) for s in (1, -1)]; [put('box', H_ @ T(.17 * math.cos(a), .03 + .24 * math.sin(a), -.03) @ RZ(a) @ S(.03, .09, .05), RED) for a in np.linspace(.2, math.pi - .2, 8)]
    return shot((0, 1.75, 2.35), (0, 1.42, -.3), 38, t, dict(RAY, lampp=(.8 * math.sin(t * 9), 2.2, 1), lampc=(.7, .2, .6), lampr=4), .010, hh=.1)
@cut('c5', "you're")
def s_cooked(t, u, d): kx = .06 * math.sin(t * 13); put('box', T(0, 1, -2) @ S(20, 14, .1), rgb('FFB04A')); M = T(0, .62, 0) @ RZ(kx); put('cyl20', M @ S(1.15, .16, .95), INK); put('cyl20', M @ T(0, .07, 0) @ S(1.05, .06, .85), rgb('3A3850')); put('soft', M @ T(1.9, .05, 0) @ S(1.6, .12, .16), WOOD_D); flames(T(0, .02, .2), t, 11, 1.9, .55); you(M @ T(0, .10, 0) @ T(0, .06 * abs(math.sin(t * 13)), 0), t, hip=.40, feet=((.25, 0, .42), (-.25, 0, .42)), mouth='flat', eye=1.0, brow=.9, hands=((.35, .2, .2), (-.35, .2, .2))); gary(M @ T(-.62, .10 + .06 * abs(math.sin(t * 13 + 1)), .1), t, .24, mouth='flat', brow=.8); return shot((.1, 2.0, punch(u, 4.8, 4.0)), (.1, 1.12, 0), 38, t, RAY, hh=.1)
def endstreet(t, glow=1.0, k=0.0, on_=(True, True)):
    town(0, w=5.0, side=5.8); put('box', T(0, 4, -9) @ S(12, 9, 1), rgb('5A4A8A')); put('box', T(0, 1.25, -8.47) @ S(1.7, 2.5, .08), GOLD); D_ = T(-.7, 0, -8.42) @ RY(-1.4 * k) @ T(.7, 0, 0); put('box', T(0, 1.2, -8.44) @ S(1.4, 2.35, .06), INK); put('box', D_ @ T(0, 1.2, .02) @ S(1.4, 2.35, .07), RED); put('ball', D_ @ T(.52, 1.1, .1) @ S(.07), GOLD)
    if on_[1]: put('soft', T(0, 3.3, -8.4) @ S(4.4, 1.1, .16), INK); K.pic(('rr', int(t * 6) % 2), lambda c: ([(c.arc(x, y, 9, 0, 7), c.set_source_rgb(*(rgb('FFF2A8') if (i + int(t * 6)) % 2 else rgb('E0A030'))), c.fill()) for i, (x, y) in enumerate([(24 + 43 * q, y) for y in (20, 192) for q in range(19)])], ctext(c, 'RESTROOM', 410, 156, 150, WHITE)), T(0, 3.3, -8.30) @ S(4.2, 1.06, 1), 820, 212, 1.0)
@cut('c6')
def s_seeit(t, u, d): endstreet(t, on_=(True, t > A('c6', 'over'))); gwalk(T(0, 0, 1.2) @ BACK, t); k = ease(ramp(u, .3, d)); return shot((1.5, 2.1, 5.4 - 1.6 * k), (.35, 1.75, -4), 40, t, OUT, hh=.3, reach=13)
@cut('c6', 'and', 2)
def s_restsign(t, u, d): endstreet(t); [K.pic('gl', halo_y, T(0, 2.6, -8.2) @ S(7, 6, 1), 256, 256, 1.0)]; return shot((0, 1.5, lerp(-2.2, -3.6, ease(u / d))), (0, 2.35, -8.4), 40, t, OUT, hh=.1)
def halo_y(c): g = cairo.RadialGradient(128, 128, 4, 128, 128, 126); [g.add_color_stop_rgba(k, 1, .92, .55, a) for k, a in ((0, .55), (.4, .22), (1, 0))]; c.set_source(g); c.paint()
@cut('c7')
def s_crying(t, u, d): street2(t); H_ = you(T(-.1, 0, 0), t, mouth='smile', brow=1.2, by=10, eye=1.1, tear=True, hands=((.13, 1.14, .30), (-.13, 1.14, .30))); shine(H_); put('cyl', T(.62, .34, 0) @ S(.18, .68, .18), RED); put('ball', T(.62, .68, 0) @ S(.18, .10, .18), RED); gary(T(.62, .74, .05), t, .27, mouth='smile', brow=1.2, by=8, eye=1.1, tear=True); return shot((.15, 1.5, 2.1 - .2 * u), (.17, 1.32, 0), 36, t, OUT, hh=.12)
@cut('c7', 'you', 2)
def s_kick(t, u, d): w = A('c7', 'open') - .05; k = ease(ramp(t, w, w + .18)); endstreet(t, k=k); f = .55 * (1 - abs(2 * ramp(t, w - .25, w + .25) - 1)); r = ramp(t, w + .3, w + 1.0); gwalk(T(.1, 0, lerp(-6.9, -9.2, ease(r))) @ BACK, t, feet=((.11, f, f), (-.11, 0, 0)), hip=.8) if r < 1 else None; return shot((1.3, 1.7, -3.6), (.1, 1.3, -8.3), 40, t, OUT, .02 * (0 < t - w < .3), hh=.2)
@cut('c7', "it's")
def s_dark(t, u, d):
    """Only two pairs of eyes."""
    mv = (0, 0) if u < 1.4 else (.5 * math.sin(t * 5), 0)
    for x, y, r in ((-.55, 1.55, .13), (.60, .98, .15)):
        for s in (1, -1): b = .08 if (t % 2.1) < .08 else 1; put('ball2', T(x + s * r * .85, y, 0) @ S(r * .62, r * .66 * b, .03), WHITE, 1.0); put('ball2', T(x + s * r * .85 + .035 * mv[0], y, .035) @ S(r * .24, r * .26 * b, .02), INK, 1.0)
    return shot((0, 1.3, 2.7 - .2 * u), (0, 1.28, 0), 38, t, dict(low=(.02, .02, .05), high=(.01, .01, .03), sunc=(0, 0, 0), ambs=(.05, .05, .08), ambg=(.03, .03, .05), fogd=0), hh=.05)
# ---- 4. the grand prize ----
def stage(t, curtain=0.0, prize=False, lights=True, band_=True):
    """The show. The curtain in the middle hides the prize, z = -2.6."""
    put('box', T(0, -.1, 0) @ S(16, .2, 8), rgb('4A2A7A')); put('cyl20', T(0, .02, 0) @ S(2.6, .04, 1.7), rgb('8A5AD0')); put('cyl20', T(0, .03, 0) @ S(2.3, .05, 1.45), rgb('C79AF2')); put('box', T(0, 3, -3.4) @ S(18, 7, .1), rgb('3A1F6A')); [put('box', T(-7 + 1.0 * i, 3, -3.33) @ S(.12, 7, .02), rgb('5A34A0')) for i in range(15)]
    put('box', T(0, 1.5, -3.2) @ S(3.0, 3.0, .1), rgb('FFE9A8'), .6); put('soft', T(0, 3.55, -3.0) @ S(5.4, 1.0, .2), INK); K.pic(('rsr', int(t * 5) % 2), lambda c: ([(c.set_source_rgb(*(rgb('FFF2A8') if (i + int(t * 5)) % 2 else rgb('E0A030'))), c.arc(x, y, 8, 0, 7), c.fill()) for i, (x, y) in enumerate([(22 + 46 * q, y) for y in (18, 170) for q in range(22)])], ctext(c, 'REST! ROOM!', 500, 140, 130, rgb('FFE24A'))), T(0, 3.55, -2.88) @ S(5.2, .97, 1), 1000, 188, 1.0)
    for s in (1, -1): [put('cyl', T(s * (.12 + .23 * i) , 1.5 + 3.0 * curtain, -2.95 + .05 * (i % 2)) @ S(.14, 3.0, .10), rgb('D8304A') if i % 2 else rgb('B8203A')) for i in range(7)]
    if prize: put('cyl20', T(0, .10, -2.4) @ S(.8, .2, .7), GOLD); toilet(T(0, .2, -2.35) @ S(1.15), GOLD, .25)
    if band_: bandman(T(-3.1, 0, -1.6) @ RY(.6), t, 'tuba'); bandman(T(-3.9, 0, -.9) @ RY(.7), t + .3, 'drum', skin='8A5638'); bandman(T(-2.4, 0, -2.2) @ RY(.5), t + .6, 'trumpet', skin='E3A67A')
    put('soft', T(3.2, .5, -1.7) @ RY(-.5) @ S(2.6, 1.0, .5), rgb('4F9BE8'))
JUD = [(CROWD[7], 2.45, -2.5), (CROWD[2], 3.35, -2.1), (CROWD[3], 4.2, -1.6)]
def judges(t, bang=None, **k):
    for i, (c, x, z) in enumerate(JUD):
        if bang is not None and i == 1 and bang > .1: H_ = person(T(x, 0, z) @ RY(-.5), t, **{**c, **dict(skin='4A4048', top='3A3440', hair='1D1B2A', eye=1.2, brow=.6, mouth='flat')}); [put('ball2', T(x + .5 * math.sin(j * 2.4) * (1 + bang), 1.6 + .4 * bang + .4 * math.cos(j * 2.4), z + .2) @ S(.24 + .3 * bang), rgb('8A8490'), .2) for j in range(7)] if bang < 1.0 else None
        else: person(T(x, 0, z) @ RY(-.5), t + i, **{**c, **dict(mouth='grin', eye=1.0, brow=.3), **k})
def aud(t, rate=5.0, eyes=None): 
    """The audience, seen from the stage."""
    put('box', T(0, 3, -4.2) @ S(18, 9, .1), rgb('2A1A4A')); [put('box', T(0, .20 + .48 * j, -.62 * j - .1) @ S(14, .5, .62), rgb('5A3A8A')) for j in range(6)]; e, m, b = eyes or (1.0, 'grin', .2); [mini(T(-3.0 + .6 * i + .3 * (j % 2), .45 + .48 * j - .72, -.62 * j), i * 2 + j, t, eye=e, mouth=m, brow=b, up=.12 * abs(math.sin(t * rate + i * 1.7 + j)) if rate else 0) for j in range(6) for i in range(11)]
CP = T(1.15, 0, -.5) @ RY(-.35)
def gst(t, M=T(-.35, 0, -.4), **k): return you(M, t, **{**dict(hands=((.12, .78, .24), (-.12, .78, .24))), **k})
def gga(t, **k): return gary(T(k.pop('x', -1.15), 0, k.pop('z', -.1)), t, **k)
@cut('c7', 'and')
def s_lightson(t, u, d): stage(t); judges(t); gst(1.0, mouth='open', eye=1.25, brow=1.0, by=10, hands=((.10, .88, .24), (-.10, .88, .24))); gga(1.0, mouth='open', eye=1.25, brow=1.0); return shot((0, 1.6, punch(u, 6.6, 5.6)), (0, 1.45, -1.0), 42, t, SHOW, hh=.2)
@cut('h1')
def s_welcome(t, u, d): stage(t); judges(t); w = A('h1', 'rest') - .05; q = t > w; H_ = chipm(CP, t, mouth='grin' if t > L['h1'].t1 else talk('h1', t, 'grin'), brow=.3, by=8, eye=1.05, hands=((.55, 1.5, .1) if q else (.3, .9, .2), (-.12, 1.38, .26))); mic(CP @ T(-.10, 1.42, .28) @ RX(-.4)); gst(t, mouth='open', eye=1.2, brow=1.0, look_=(.7, 0)); gga(t, eye=1.2, mouth='wobble', brow=1.0); confetti(u, 40, 3.6, 3.0); return shot((.4, 1.55, 3.9 if not q else punch(t - w, 3.9, 3.3)), (.35, 1.35, -.6), 40, t, SHOW, .006 if q else 0, hh=.2)
@cut('d1')
def s_gameshow(t, u, d): stage(t); judges(t); chipm(CP, t, mouth='grin', brow=.3, eye=1.0, hands=((.5, 1.55 + .1 * math.sin(t * 9), .1), (-.12, 1.38, .26))); gst(t, mouth='flat', eye=1.2, brow=1.0); gga(t, eye=1.2, mouth='flat', brow=1.0); return shot((-1.6 + .5 * u, 2.4, 5.6), (0, 1.5, -1.2), 42, t, SHOW, hh=.2)
@cut('d1', 'there')
def s_aud(t, u, d): aud(t); return shot((0, 2.0, 5.2 - .4 * u), (0, 1.75, -1), 42, t, SHOW, hh=.3)
@cut('d1', 'and', 1)
def s_band(t, u, d): stage(t); return shot((-1.6, 1.4, 1.6), (-3.1, 1.3, -1.4), 42, t, SHOW, .006, hh=.2)
@cut('d1', 'and', 2)
def s_teeth(t, u, d):
    rays('5A1F9A', 'C79AF2', t); H_ = chipm(T(0, 0, -.3), t, mouth='flat', brow=.3, by=8, eye=.95, hands=((.45, 1.4, .1), (-.45, 1.4, .1))); k = back(ramp(t, A('d1', 'way') - .1, A('d1', 'way') + .15)); q = H_ @ T(0, -.105, .175); put('soft', q @ S(.24 + .10 * k, .105 + .04 * k, .07), INK); n = 11
    for r_ in (1, -1): [put('soft', q @ T((-.5 + (i + .5) / n) * (.23 + .10 * k), r_ * (.024 + .008 * k), .035) @ S((.21 + .10 * k) / n, .042 + .016 * k, .02), WHITE, .5) for i in range(n)]
    K.pic('spk', spark, q @ T(.10, .03, .08) @ S(.14 * abs(math.sin(t * 5))), 128, 128, 1.0); return shot((0, 1.6, punch(u, 1.5, .95) - .25 * max(0, k)), (0, 1.52, -.3), 38, t, RAY, hh=.03)
@cut('h2')
def s_question(t, u, d): stage(t); w = A('h2', 'what'); chipm(CP, t, mouth=talk('h2', t, 'grin'), brow=.2, by=6, eye=1.0, hands=((.42, 1.72, .1) if t < w - .2 else (.3, .9, .2), (-.12, 1.38, .26))); mic(CP @ T(-.10, 1.42, .28) @ RX(-.4)); gst(t, mouth='wobble', eye=1.15, brow=1.0, look_=(.6, .1), yaw=.3); gga(t, eye=1.2, mouth='wobble', brow=1.0, sweat=True); return shot((.5, 1.55, 3.3 - .1 * u), (.3, 1.3, -.5), 38, t, SHOW, hh=.2)
@cut('h2', 'what')
def s_number(t, u, d): stage(t, band_=False); M = T(0, 0, -.4); chipm(M, t, mouth=talk('h2', t, 'grin'), brow=.6, by=8, eye=.8, look_=(.3, .9), hands=((.27, 1.60, .18), (-.12, 1.38, .26))); mic(M @ T(-.10, 1.42, .28) @ RX(-.4)); k = back(ramp(u, .2, .4)); [put('ball2', T(.35 + .13 * i, 1.85 + .10 * i, -.3) @ S(.04 + .025 * i), WHITE, .7) for i in range(3)]; [put('ball2', T(1.02 + x, 2.30 + y, -.4) @ S(r * max(.02, k)), WHITE, .7) for x, y, r in ((0, 0, .34), (.3, .05, .26), (-.3, .03, .26), (0, .16, .26))]; k > .5 and K.pic('qm', lambda c: ctext(c, '?', 128, 220, 260, rgb('8A2FD0')), T(1.02, 2.33, .0) @ S(.42), 256, 256, 1.0); return shot((.3, 1.7, 2.3), (.36, 1.72, -.4), 38, t, SHOW, hh=.1)
@cut('d2')
def s_shitq(t, u, d): stage(t, band_=False); w = A('d2', 'how') - .1; gst(t, T(0, 0, -.4), mouth='open' if math.sin(t * 17) > 0 else 'grit', brow=-.7 if t < w else .3, eye=1.15, hands=((.48, 1.25 + .1 * math.sin(t * 13), .2), (-.48, 1.25 - .1 * math.sin(t * 13), .2)), yaw=.2 * math.sin(t * 6)); return shot((0, 1.55, 2.5 - .12 * u), (0, 1.35, -.4), 38, t, SHOW, hh=.15)
@cut('d2', 'oh', -.42)
def s_oh(t, u, d): stage(1.0, band_=False); w = A('d2', 'oh') - .04; gst(1.0, T(0, 0, -.4), mouth='flat' if t < w else 'open', brow=.6 if t < w else 1.0, by=0 if t < w else 14, eye=1.0 if t < w else 1.25); return shot((0, 1.58, 1.35 if t < w else punch(t - w, 1.35, .55)), (0, 1.53, -.4), 38, t, SHOW, hh=.03)
@cut('d3', -.42)
def s_remember41(t, u, d): return flash(['THE ANSWER', 'IS 41!'], t, u)
@cut('d3', 'forty', -.22)
def s_41(t, u, d): stage(1.0, band_=False); gst(t, T(0, 0, -.4), mouth='open' if A('d3', 'forty') < t < A('d3', 'one', end=True) else 'wobble', brow=1.0, by=8, eye=1.1, tilt=.12); gary(T(-.72, .75, -.3), t, mouth='wobble', brow=1.0, eye=1.2, legs=False, look_=(.6, .5)); return shot((-.2, 1.55, 1.9), (-.2, 1.40, -.4), 38, t, SPOT, hh=.06)
@cut('d3', 'one', .42)
def s_chipstill(t, u, d): stage(1.0, band_=False); chipm(T(0, 0, -.4), 1.0, mouth='grin' if u < .35 else 'flat', brow=.3 if u < .35 else 0, eye=1.0 if u < .35 else 1.2, hands=((.27, .82, .06), (-.12, 1.38, .26))); return shot((0, 1.6, 1.7 - .25 * u), (0, 1.5, -.4), 38, t, SPOT, hh=.03)
@cut('h3')
def s_twenty(t, u, d): stage(1.0, band_=False); M = T(0, 0, -.4); chipm(M, 1.0, mouth=talk('h3', t, 'flat', 'open', 'flat'), brow=.4, eye=1.15, sweat=True, hands=((.27, .82, .06), (-.12, 1.38, .26))); mic(M @ T(-.10, 1.42, .28) @ RX(-.4)); return shot((0, 1.62, 1.35 - .5 * ease(u / d)), (0, 1.52, -.4), 38, t, SPOT, hh=.03)
def smoke(p, u, n=12, s=1.0, c='FFB04A'): [put('ball2', T(p[0] + s * .9 * math.sin(i * 2.4) * out(u), p[1] + s * .8 * math.cos(i * 1.7) * out(u) + .3 * u, p[2] + .3 * math.sin(i)) @ S(max(.01, s * (.34 - .30 * clamp(u - .1)))), mix(rgb(c), WHITE, .4 * (i % 3)), .7) for i in range(n)] if 0 <= u < 1.2 else None
@cut('d4')
def s_boom(t, u, d): stage(t); judges(t); gst(t, mouth='yell', eye=1.2, brow=.8, by=10, hands=((.42, 1.72, .05), (-.42, 1.72, .05)), feet=((.11, .1 * abs(math.sin(t * 12)), 0), (-.11, .1 * abs(math.sin(t * 12)), 0))); gga(t, mouth='grin', arms=panic(t)); chipm(CP, t, mouth='yell', eye=1.2, brow=.5, hands=((.42, 1.72, .1), (-.42, 1.72, .1))); confetti(u, 130, 4.2, 4.5); w = A('d4', 'explodes') - .1; [smoke((x, 1.6, -1.6), t - w - .06 * i, 9, 1.0) for i, x in enumerate((-2.6, 2.6, 0))]; return shot((0, 1.8, punch(u, 6.0, 5.0)), (0, 1.5, -.8), 42, t, SHOW, .02, hh=.2)
@cut('d4', 'the', 2)
def s_bandx(t, u, d): stage(t); w = A('d4', 'explodes', 2) - .1; [smoke((-3.1 + .8 * (i - 1), 1.5, -1.3), t - w - .05 * i, 11, 1.1) for i in range(3)]; confetti(u + 1, 60, 3.6, 5); return shot((-1.4, 1.5, 2.0), (-3.0, 1.35, -1.4), 42, t, SHOW, .03 if t > w else 0, hh=.1)
@cut('d4', 'the', 3)
def s_confx(t, u, d): rays('4DB356', 'FFE24A', t); w = A('d4', 'explodes', 3) - .1; k = max(0, t - w); r = np.random.default_rng(3); [put('box', T(a * 3 * out(k * 1.5), 1.5 + b * 2.2 * out(k * 1.5) - .5 * k, c) @ RX(t * 7 + a * 9) @ RZ(b * 9) @ S(.12, .18, .006), q) for a, b, c, q in zip(r.uniform(-1, 1, 150), r.uniform(-1, 1, 150), r.uniform(-.5, 1.2, 150), [RED, GOLD, rgb('4F9BE8'), WHITE, rgb('F08AC0')] * 30)]; k < .05 and put('soft', T(0, 1.5, 0) @ RZ(.05 * math.sin(t * 50)) @ S(.6, .5, .5), RED); return shot((0, 1.5, 3.4), (0, 1.5, 0), 38, t, RAY, .02, hh=0)
@cut('d4', 'one')
def s_judgex(t, u, d): stage(t, band_=False); w = A('d4', 'explodes', 4) - .1; judges(t, bang=max(0, t - w) if t > w else None, look_=(0, 0) if t < w else (0, 0), mouth='grin' if t < w else 'open'); return shot((2.3, 1.6, 1.2), (3.3, 1.45, -2.0), 40, t, SHOW, .03 if 0 < t - w < .4 else 0, hh=.1)
@cut('d4', 'and', 2)
def s_curtain(t, u, d): w = A('d4', 'curtain'); k = ease(ramp(t, w, w + 1.0)); stage(t, curtain=k, prize=True, band_=False); [put('cyl', T(s_ * (.12 + .23 * i), 1.5 + 3.4 * k, -1.62 + .05 * (i % 2)) @ S(.14, 3.0, .10), rgb('D8304A') if i % 2 else rgb('B8203A')) for s_ in (1, -1) for i in range(8)]; [put('cone20', T(s * 1.6, 3.4, -2.6) @ RZ(-s * .75) @ S(.05, .05, .05), GOLD) for s in (1, -1)]; return shot((0, 1.5, 2.6 - .9 * ease(u / d)), (0, 1.25, -2.6), 40, t, dict(SHOW, lampp=(0, 2.8, -1.0), lampc=(1.0 * k, .85 * k, .5 * k), lampr=5), hh=.1)
@cut('h4')
def s_toilet1(t, u, d): rays('8A5A1A', 'FFD23F', t); toilet(T(0, .62, -.2) @ RY(.35 * math.sin(t * 1.5)) @ S(1.45), GOLD, .3); [K.pic('spk', spark, T(x, y, .35) @ S(.25 * abs(math.sin(t * 4 + i * 2))), 128, 128, 1.0) for i, (x, y) in enumerate(((.42, 1.9), (-.45, 1.4), (.4, 1.0)))]; return shot((0, 1.5, punch(u, 3.6, 2.7)), (0, 1.38, -.2), 38, t, RAY, .008, hh=0)
@cut('d5')
def s_heated(t, u, d): stage(t, curtain=1, prize=True, band_=False); [put('ball2', T(-.15 + .15 * i + .05 * math.sin(t * 3 + i), .98 + .7 * ((t * .7 + i / 3) % 1), -2.2) @ S(.05 + .05 * ((t * .7 + i / 3) % 1)), WHITE, .5) for i in range(3)]; q = A('d5', 'right') - .1; k = ease(ramp(t, q, q + .3)); you(T(lerp(-1.6, -1.0, k), 0, -1.6) @ RY(1.6), t, mouth='open', eye=1.25, brow=1.1, by=12, tear=True, hands=((.2, 1.2, .5), (-.2, 1.2, .5))); gary(T(-1.6, 0, -1.2) @ RY(1.8), t, mouth='open', eye=1.25, brow=1.1); return shot((.2, 1.5, 1.6), (-.3, 1.05, -2.0), 40, t, SHOW, hh=.15)
@cut('d5', 'holy')
def s_didit(t, u, d): aud(t, 9); j = .12 * abs(math.sin(t * 10)); you(T(-.35, j, 2.0) @ RY(math.pi) if 0 else T(-.35, .25 + j, 1.6), t, mouth='yell', eye=1.15, brow=.5, by=10, hands=((.42, 1.72, .05), (-.42, 1.72, .05)), tear=True); gary(T(.65, .35 + j, 1.7), t, mouth='yell', eye=1.1, brow=.5, arms=panic(t)); confetti(t, 70, 4, 3, .5, 2.5); return shot((.1, 1.5, 5.0), (.1, 1.45, 1.0), 40, t, SHOW, .012, hh=.1)
@cut('g6')
def s_g94(t, u, d): rays('8A5A1A', 'FFD23F', t * 2); gary(T(0, .66, -.2), t, .50, mouth=talk('g6', t), brow=.4, by=8, eye=1.25, arms=((1.5, 1.2 + .5 * math.sin(t * 24), .5), (-1.5, 1.2 + .5 * math.sin(t * 24), .5)), j=.02); return shot((0, 1.40, punch(u, 2.6, 1.7)), (0, 1.34, -.2), 38, t, RAY, .026, hh=0)
def onthrone(t, M=T(0, .2, -2.35), gk=None, **k):
    """On the gold toilet, Gary on his knees."""
    toilet(M @ S(1.15), GOLD, .25); you(M @ T(0, .06, .10), t, **{**SIT, **dict(hands=((.30, .72, .34), (-.30, .72, .34))), **k}); s = gsize(t); gary(M @ T(0, .62, .42), t, s * .9, **{**dict(legs=False), **(gk or {})})
@cut('d6')
def s_sit(t, u, d): stage(t, curtain=1, band_=False); put('cyl20', T(0, .10, -2.4) @ S(.8, .2, .7), GOLD); q = u > .5; onthrone(t, mouth='smile', brow=.6, eye=.8, gk=dict(mouth='grin', brow=.4)); return shot((0, 1.6, punch(u, 1.9, 1.3)), (0, 1.25, -2.3), 40, t, SHOW if not (t > A('d6', 'stops', end=True)) else SPOT, hh=.1)
@cut('d6', 'and', 2)
def s_lean(t, u, d): w = A('d6', 'lean'); k = ease(ramp(t, w - .2, w + .6)); put('box', T(0, 3, -4.2) @ S(18, 9, .1), rgb('2A1A4A')); [put('box', T(0, .20 + .48 * j, -.62 * j - .1) @ S(14, .5, .62), rgb('5A3A8A')) for j in range(6)]; [mini(T(-3.0 + .6 * i + .3 * (j % 2), .45 + .48 * j - .72, -.62 * j) @ RX(.42 * k), i * 2 + j, 1.0, eye=1.2, mouth='flat', brow=.6) for j in range(6) for i in range(11)]; return shot((0, 1.9, 4.6 - .3 * k), (0, 1.75, -1), 42, t, dict(SHOW, ambs=(.40, .34, .54)), hh=.05)
@cut('d6', 'and', 3)
def s_shy(t, u, d): stage(1.0, curtain=1, band_=False); put('cyl20', T(0, .10, -2.4) @ S(.8, .2, .7), GOLD); w = A('d6', 'shy') - .1; q = t > w; onthrone(1.0, mouth='smile' if not q else 'flat', brow=.8, eye=1.0, look_=(0, -.9), nod=.15, gk=dict(mouth='wobble', brow=1.0, eye=1.0 if q else 1.2, look_=(.7, -.5) if q else (0, 0), arms=((.45, 1.55, .85), (-.45, 1.55, .85)) if q else None, col=mix(gcol(95), rgb('FF6A8A'), .45 * ramp(t, w, w + .5)))); return shot((0, 1.45, .6 - .5 * ease(u / d)), (0, 1.12, -2.0), 38, t, SPOT, hh=.04)
@cut('g7')
def s_cant(t, u, d): stage(1.0, curtain=1, band_=False); gary(T(0, .55, -1.7), t, .42, mouth=talk('g7', t, 'wobble', 'open', 'flat'), brow=1.0, eye=.95, look_=(.8 * math.sin(t * 2.4), -.2), arms=((.45, 1.2, .9), (-.45, 1.2, .9)), col=mix(gcol(95), rgb('FF6A8A'), .45), tear=False); return shot((0, 1.25, .1 - .15 * u), (0, 1.13, -1.7), 38, t, SPOT, hh=.03)
@cut('d7')
def s_relax(t, u, d): stage(1.0, curtain=1, band_=False); put('cyl20', T(0, .10, -2.4) @ S(.8, .2, .7), GOLD); w = A('d7', 'he') - .05; q = t > w; toilet(T(0, .2, -2.35) @ S(1.15), GOLD, .25); you(T(-.30, .26, -2.25) @ RY(.5), t, **{**SIT, **dict(hands=((.30, .95, .34), (-.30, .72, .34)))}, mouth='open' if not q and math.sin(t * 18) > 0 else 'flat', brow=-.3, look_=(.6, -.3)); gary(T(.62, .55, -2.0) @ RY(-.6), t, mouth='yell' if q and math.sin(t * 18) > 0 else 'flat', brow=-.8 if q else .5, eye=1.1, look_=(-.4, .3), arms=panic(t) if q else None, legs=False); return shot((.15, 1.6, .7), (.12, 1.18, -2.2), 40, t, SPOT, hh=.08)
@cut('d7', 'so')
def s_eyesclosed(t, u, d): w = A('d7', 'close') - .1; aud(1.0, 0, (1.0, 'flat', .4) if t < w else (0.0, 'smile', .6)); return shot((0, 1.9, 4.4 - .15 * u), (0, 1.7, -1), 42, t, dict(SHOW, ambs=(.40, .34, .54)), hh=.05)
@cut('d7', 'but')
def s_listening(t, u, d):
    """The ears grow."""
    w = A('d7', 'listening') - .3; k = back(ramp(t, w, w + .4)); aud(1.0, 0, (0.0, 'smile', .6)); [[put('ball2', T(-3.0 + .6 * i + .3 * (j % 2) + s * (.19 + .10 * k), .45 + .48 * j - .72 + 1.40, -.62 * j + .05) @ S(.03 + .11 * k, .05 + .15 * k, .04), rgb(CROWD[(i * 2 + j) % 9]['skin'])) for s in (1, -1)] for j in range(6) for i in range(11)]; return shot((0, 1.9, 3.9 - .8 * ease(u / d)), (0, 1.7, -1), 40, t, dict(SHOW, ambs=(.40, .34, .54)), hh=.04)
@cut('h5')
def s_pressure(t, u, d): stage(1.0, curtain=1, band_=False); put('cyl20', T(0, .10, -2.4) @ S(.8, .2, .7), GOLD); onthrone(1.0, mouth='flat', brow=1.0, eye=1.2, look_=(0, 0), sweat=True, gk=dict(mouth='wobble', brow=1.0, eye=1.25, col=mix(gcol(95), rgb('FF6A8A'), .45))); M = T(.95, 0, -1.7) @ RY(-.25); chipm(M, t, lean=.18, mouth=talk('h5', t, 'grin', 'open', 'flat'), eye=.9, brow=.4, hands=((.27, .82, .06), (-.10, 1.36, .40)), look_=(0, 0)); mic(M @ T(-.10, 1.42, .44) @ RX(-.4)); return shot((.45, 1.55, .9 - .1 * u), (.42, 1.25, -2.0), 40, t, SPOT, hh=.05)
# ---- 5. the quietest place in the country ----
def tvframe(t, draw, key, e=.9): room(rgb('3A3456'), rgb('5A4A3A'), -1.2); put('soft', T(0, 1.45, -.4) @ S(3.5, 2.1, .2), INK); K.pic(key, draw, T(0, 1.47, -.285) @ S(3.3, 1.86, 1), 1200, 676, e)
def news(c): 
    c.set_source_rgb(*rgb('2F6FC0')); c.paint(); c.set_source_rgb(*rgb('4F9BE8')); [(c.arc(600, 330, r, 0, 7), c.set_line_width(20), c.stroke()) for r in (180, 300, 420, 540)]; c.set_source_rgb(*GOLD); c.rectangle(500, 250, 200, 50); c.fill(); c.arc(600, 330, 110, 0, 7); c.fill(); c.rectangle(520, 110, 160, 150); c.fill(); c.rectangle(560, 400, 80, 90); c.fill(); c.set_source_rgb(*RED); c.rectangle(0, 490, 1200, 100); c.fill(); ctext(c, 'MAN HAS TOILET, CANNOT GO', 600, 566, 80, WHITE); c.set_source_rgb(1, 1, 1); c.rectangle(0, 590, 1200, 86); c.fill(); ctext(c, 'BLADDER "SHY", SAYS BLADDER', 600, 652, 58, INK); c.set_source_rgb(*RED); c.rectangle(40, 36, 190, 76); c.fill(); ctext(c, 'LIVE', 135, 96, 64, WHITE)
@cut('e1')
def s_news(t, u, d): tvframe(t, news, 'news28'); return shot((0, 1.5, 3.4 - .55 * ease(u / d)), (0, 1.45, -.3), 40, t, dict(IN, sunc=(.2, .2, .26), ambs=(.4, .4, .5)), hh=.1)
def psign(M, lines, **k): put('box', M @ T(0, -.45, -.03) @ S(.05, .9, .03), WOOD); plate(M @ T(0, .2, 0), lines, .95, .55, WHITE, **k)
@cut('e1', 'and', 2)
def s_country(t, u, d):
    street2(t); [mini(T(-3.2 + .8 * i + .4 * (j % 2), 0, -2.2 - .9 * j), i * 2 + j, t, mouth='yell' if (i + j + int(t * 5)) % 2 else 'grin', brow=.3, up=.10 * abs(math.sin(t * 7 + i + j))) for j in range(5) for i in range(9)]; [(person(T(x, 0, -.8) , t + i, **CROWD[(i * 2 + 1) % 9], mouth='yell' if (i + int(t * 6)) % 2 else 'open', brow=.3, hands=((.22, 1.55, .2), (-.22, 1.55, .2))), psign(T(x, 2.15 + .06 * math.sin(t * 7 + i), -.55) @ RZ(.06 * math.sin(t * 5 + i)), l, ink=c)) for i, (x, l, c) in enumerate(((-1.35, ['LET GREG', 'GO'], RED), (0, ['FREE GARY'], rgb('8A2FD0')), (1.35, ['WE CAN', 'WAIT'], rgb('2F6FC0'))))]; return shot((0, 1.7, 3.3 - .1 * u), (0, 1.62, -1), 42, t, OUT, .004, hh=.2)
@cut('e2')
def s_tshirts(t, u, d): street2(t); [(person(T(x, 0, -.4), t + i, **{**c, **dict(top='FBF7EE')}, mouth='grin', eye=.95, brow=.2, hands=((.34, .85, .02), (-.34, .85, .02))), K.pic(('ts', l), (lambda l: lambda c_: (ctext(c_, l, 200, 100, 88, rgb('FF7A2A')), c_.set_source_rgb(*rgb('FFD23F')), c_.arc(200, 210, 78, 0, 7), c_.fill(), c_.set_source_rgb(*INK), c_.arc(175, 200, 10, 0, 7), c_.fill(), c_.arc(225, 200, 10, 0, 7), c_.fill(), c_.arc(200, 236, 14, 0, 7), c_.fill()))(l), T(x, 1.10, -.218) @ RX(-.12) @ S(.31, .24, 1), 400, 310)) for i, (x, c, l) in enumerate(((-.95, CROWD[1], 'GARY'), (0, CROWD[5], 'GARY'), (.95, CROWD[4], 'GARY')))]; return shot((0, 1.45, 2.3 - .15 * u), (0, 1.25, -.4), 38, t, OUT, hh=.15)
@cut('e2', 'there', 2)
def s_candles(t, u, d): lawn(rgb('2A3A34')); stars(60, 3, -50, (4, 40), (-40, 40), .16); [(mini(T(-3 + .75 * i + .37 * (j % 2), 0, -.6 - .9 * j), i + 3 * j, t, eye=.6, mouth='smile', brow=.8), put('cyl', T(-3 + .75 * i + .37 * (j % 2), 1.05, -.3 - .9 * j) @ S(.03, .18, .03), WHITE), put('ball2', T(-3 + .75 * i + .37 * (j % 2), 1.20 , -.3 - .9 * j) @ S(.035, .065 + .012 * math.sin(t * 17 + i * 3 + j), .035), rgb('FFC533'), 1.0)) for j in range(5) for i in range(9)]; return shot((lerp(-.4, .4, u / d), 1.7, 3.2), (0, 1.25, -1.4), 40, t, dict(DARK, lampp=(0, 1.6, .3), lampc=(.8, .5, .2), lampr=6), hh=.1)
def docu(c): c.set_source_rgb(*rgb('14121C')); c.paint(); c.set_source_rgb(*rgb('FF8A2A')); c.arc(600, 300, 190, 0, 7); c.fill(); c.set_source_rgb(*rgb('14121C')); c.rectangle(380, 300, 440, 200); c.fill(); [(c.set_source_rgb(1, 1, 1), c.arc(x, 235, 34, 0, 7), c.fill(), c.set_source_rgb(*INK), c.arc(x, 235, 12, 0, 7), c.fill()) for x in (540, 660)]; ctext(c, 'HOLDING ON', 600, 460, 150, WHITE); ctext(c, 'THE GARY STORY', 600, 545, 66, rgb('FFD23F')); ctext(c, '90 MINUTES. HE CAN\'T GO FOR ANY OF THEM.', 600, 625, 42, rgb('9A96A8'))
@cut('e2', "there's")
def s_docu(t, u, d): tvframe(t, docu, 'docu28'); return shot((0, 1.5, punch(u, 3.4, 3.0)), (0, 1.45, -.3), 40, t, dict(IN, sunc=(.2, .2, .26), ambs=(.4, .4, .5)), hh=.08)
def hills(c=rgb('8FCB5A')): lawn(c, 200); [put('ball2', T(x, -2.5, z) @ S(r, r * .42, r), mix(c, INK, k)) for x, z, r, k in ((-18, -34, 14, .06), (4, -40, 18, .10), (24, -32, 13, .04))]
@cut('e2', 'and', 1)
def s_drive(t, u, d):
    hills(); cloudy(); put('box', T(0, .006, .3) @ S(80, .02, 3.6), rgb('6A6F7E')); [put('box', T(-24 + ((3 * i + t * 6) % 48), .02, .3) @ S(1.3, .012, .12), WHITE) for i in range(16)]; [tree(T(-20 + ((i * 7.3 + t * 5) % 42), 0, -5 - i % 3), 1.1, kind=i % 2) for i in range(6)]; b = .03 * math.sin(t * 17); M = T(0, b, .3); put('soft', M @ T(.9, .62, 0) @ S(3.4, .22, 1.7), WOOD_D); put('soft', M @ T(-1.7, .95, 0) @ S(1.4, 1.3, 1.7), rgb('4F9BE8')); put('box', M @ T(-1.75, 1.25, .87) @ S(.8, .5, .03), rgb('BFE6F7'), .3); [put('cyl20', M @ T(x, .34, .8) @ RX(math.pi / 2) @ S(.34, .24, .34), INK) for x in (-1.6, .3, 2.0)]; plate(M @ T(.9, .66, 1.0), ["QUIET PLEASE"], 2.6, .34, WHITE, pw=1024)
    onthrone(t, M @ T(.75, .72, 0), mouth='flat', brow=.6, eye=.95, gk=dict(mouth='flat', brow=.6)); w = A('e2', 'drive') - .1; return shot((.2, 1.9, 6.2), (.1, 1.25, .2), 40, t, OUT, hh=.2, reach=11) if t < w else shot((.75 - .5 * ease((t - w) / 3), 2.0, 2.9), (.78, 1.72, .3), 38, t, OUT, .004, hh=.2, reach=11)
def treeguy(M, t, turn=0.0, eye=1.0):
    put('cyl', M @ T(0, .9, 0) @ S(.26, 1.8, .26), WOOD_D); [put('ball', M @ T(x, y, z) @ RY(x * 5) @ S(r), mix(rgb('3FA34D'), WHITE, k)) for x, y, z, r, k in ((0, 2.9, 0, 1.15, 0), (.75, 2.5, .2, .75, .06), (-.75, 2.55, .1, .78, .03), (.1, 3.7, -.1, .75, .10))]; F = M @ RY(turn) @ T(0, 1.05, .25)
    for s in (1, -1): put('ball', F @ T(s * .10, .10, 0) @ S(.085, .09 * eye, .06), (1, 1, 1)); put('ball', F @ T(s * .10, .10, .05) @ S(.03), INK); put('soft', F @ T(s * .10, .235, .02) @ RZ(-s * .3) @ S(.15, .035, .04), rgb('4A3018'))
    put('soft', F @ T(0, -.10, .015) @ S(.11, .025, .03), INK); [put('cyl', M @ RY(turn) @ along((s * .2, 1.25, 0), (s * .62, 1.0, .22), .045), WOOD_D) for s in (1, -1)]
def field(t, turn=math.pi, trail=True): hills(); tufts(-7, 7, -5, 3, 160, rgb('8FCB5A'), 3); treeguy(T(2.6, 0, -2.6), t, turn)
@cut('e3')
def s_field(t, u, d): field(t, turn=-.4); cloudy(); onthrone(t, T(-.5, 0, 0), mouth='flat', brow=.6, eye=1.0, look_=(math.sin(t * 2), 0), gk=dict(mouth='flat', brow=.5)); return shot((.6, 2.0, 9.0 - .6 * u), (.6, 1.6, -1), 40, t, OUT, hh=.2, reach=13)
@cut('e3', 'they')
def s_tree(t, u, d): w = A('e3', 'turn') - .1; k = ease(ramp(t, w, w + .7)); hills(); cloudy(); treeguy(T(.55, 0, -1.2), t, lerp(-.25, math.pi, k), eye=1.0 if t > w - .3 else 1.1); person(T(-.95, 0, -.4) @ RY(1.0), t, **CROWD[8], mouth='open' if math.sin(t * 16) > 0 and t < w + .4 else 'smile', brow=.8, hands=((.35, 1.3, .3), (-.3, .9, .2))); return shot((-.1, 1.5, 3.6), (0, 1.55, -.9), 40, t, OUT, hh=.12)
@cut('e4')
def s_airstop(t, u, d): w = A('e4', 'stop') - .1; k = min(u, w - (t - u)); plane(T(lerp(2.6, -.3, clamp(k / (w - (t - u)))), 1.6, -6) @ RY(-math.pi / 2 + .25) @ S(.8)); [cloud(x, y, -26, 1.2) for x, y in ((-7, -1), (5, 3.5), (9, -2.5))]; t > w + .1 and K.pic('screech', lambda c: ctext(c, '...', 200, 90, 160, WHITE, stroke=26), T(-.3, 3.0, -4.5) @ S(.9, .3, 1), 400, 133, 1.0); return shot((0, 1.5, 2.5), (0, 1.6, -6), 42, t, OUT, hh=.1)
@cut('e4', 'the', 2)
def s_highway(t, u, d): w = A('e4', 'stop', 2) - .1; k = clamp(u / max(.1, w - (t - u))); town(0, w=9, side=8.0); [car(T(-3.0 + 2.0 * j, 0, -14 + 4.2 * i + 3.0 * k * (1 + .2 * j)) @ RY(-math.pi / 2), rgb(('4F8FE8', 'E8503A', 'F2C14E', '8AB85A', 'F6F0E0')[(i * 2 + j) % 5]), t) for j in range(4) for i in range(4)]; return shot((0, 4.2, 8.5), (0, .6, -5), 42, t, OUT, .004 * (k < 1), hh=.1, reach=14)
@cut('e4', 'somebody')
def s_crickets(t, u, d):
    lawn(); tufts(-1, 1.4, -.8, .8, 70, GRASS, 6); g = rgb('4F9A3A'); q = t > A('e4', 'crickets') - .1
    for i, (x, z) in enumerate(((.42, 0), (.78, -.22), (.70, .24))): M = T(x, .0, z) @ RY(-1.2); put('ball2', M @ T(0, .14, -.06) @ S(.07, .08, .17), g); put('ball2', M @ T(0, .20, .12) @ S(.075), g); [(put('ball', M @ T(s * .04, .24, .17) @ S(.032), WHITE), put('ball', M @ T(s * .042, .24, .198) @ S(.013), INK), put('cyl', M @ along((s * .03, .27, .13), (s * .08, .46, .24), .007), INK), put('cyl', M @ along((s * .07, .13, -.08), (s * .15, .27, -.18), .014), g), put('cyl', M @ along((s * .15, .27, -.18), (s * .14, .0, -.22), .012), g)) for s in (1, -1)]
    person(T(-.62, 0, -.1) @ RY(1.5), t, **BOSSY, hip=.45, feet=((.12, 0, .15), (-.12, 0, -.15)), lean=.55, nod=.0, mouth='flat', brow=-.6, eye=.9, hands=((.05, .92, .62), (-.28, .5, .2))); return shot((.35, .8, 2.7 - .1 * u), (0, .60, 0), 38, t, OUT, hh=.08)
SHH = [(CROWD[2], -1.2), (BREN, -.4), (CROWD[1], .4), (OLDLADY, 1.2)]
def shh(M, t, c, f=person): H_ = f(M, 1.0, **{**c, **dict(mouth='flat', eye=1.15, brow=.6, hands=((.27, .82, .06), (-.03, 1.40, .30)))}); put('soft', M @ T(-.015, 1.50, .29) @ S(.035, .15, .035), rgb(c['skin'])); return H_
@cut('e4', 'and')
def s_three(t, u, d): put('box', T(0, 1.4, -.3) @ S(12, 9, .1), rgb('F2C14E')); clockf(T(0, 1.55, 0) @ S(.85), 2 + 59 / 60 + (1 / 60) * ramp(u, .4, .5)); return shot((0, 1.5, 3.2 - .4 * ease(u / d)), (0, 1.52, 0), 38, t, RAY, hh=.03)
@cut('e4', 'three', 2)
def s_shhall(t, u, d): street2(1.0); w = A('e4', 'shut') - .08; [shh(T(x, 0, -.3 - .1 * (i % 2)), t, c) if t > w else person(T(x, 0, -.3 - .1 * (i % 2)), t + i, **{**c, **dict(mouth='yell' if (i + int(t * 7)) % 2 else 'open', eye=1.0, brow=.2, yaw=.4 * (-1) ** i)}) for i, (c, x) in enumerate(SHH)]; [mini(T(-3 + .75 * i, 0, -1.7), i, 1.0 if t > w else t, eye=1.2 if t > w else 1.0, mouth='flat' if t > w else 'yell', up=0 if t > w else .06 * abs(math.sin(t * 9 + i))) for i in range(9)]; return shot((0, 1.55, punch(max(0, t - w), 3.1, 2.7) if t > w else 3.1), (0, 1.32, -.4), 40, t, OUT, .008 if t < w else 0, hh=.1)
@cut('e4', 'for', -.12)
def s_foryou(t, u, d): field(1.0); cloudy(); onthrone(1.0, T(-.5, 0, 0), mouth='wobble', brow=1.1, by=8, eye=1.1, gk=dict(mouth='wobble', brow=1.0)); return shot((-.5, 1.4, 3.0), (-.45, 1.05, 0), 38, t, OUT, hh=.05)
@cut('e4', 'you', .55)
def s_silence(t, u, d):
    """Nothing. A leaf."""
    field(1.0); cloudy(); onthrone(1.0, T(-.5, 0, 0), mouth='flat', brow=.8, eye=1.0, gk=dict(mouth='flat', brow=.6)); put('soft', T(1.9 - .5 * u + .12 * math.sin(u * 4), 2.0 - .75 * u, -.6) @ RZ(u * 3) @ RX(u * 2) @ S(.13, .02, .09), rgb('E8A23A')); return shot((1.0, 2.6, 13.0), (.8, 1.9, -1), 40, t, OUT, hh=.0, reach=14)
@cut('e5')
def s_working(t, u, d): field(1.0); w = A('e5', 'closes') - .1; onthrone(1.0, T(0, 0, 0), mouth='smile', brow=1.0, by=6, eye=1.05, look_=(0, -.9), nod=.12, gk=dict(mouth='flat' if t < w else 'smile', brow=.8, eye=1.0 if t < w else 0.0)); return shot((0, 1.35, 2.7 - .55 * ease(u / d)), (0, 1.05, .1), 36, t, OUT, hh=.03)
@cut('e5', 'he')
def s_breathe(t, u, d): field(1.0); k = math.sin(math.pi * ramp(u, .2, 1.4)); gary(T(0, .55, 0), 1.0, .42 * (1 + .05 * k), mouth='smile' if u < .4 else 'open', brow=.9, eye=0.0); [put('ball2', T(.12 + .28 * i, .78 - .02 * i, .50 + .10 * i * ramp(u, .4, 1.2)) @ S(.05 * k * (1 + .3 * i)), WHITE, .5) for i in range(3)] if u > .4 and k > .1 else None; return shot((0, 1.2, 1.7 - .15 * u), (0, 1.12, 0), 36, t, OUT, hh=.03)
@cut('e5', "it's", 2)
def s_happening(t, u, d): field(1.0); H_ = you(T(0, 0, 0), 1.0, **SIT, mouth='smile', brow=1.2, by=14, eye=1.1); shine(H_); return shot((0, 1.45, 1.5 - .55 * ease(u / d)), (0, 1.38, 0), 36, t, OUT, hh=.03)
@cut('kv1', -.14)
def s_kevin(t, u, d): hills(); cloudy(); kevin(T(0, 0, -1.0), t, wet=0, mouth=talk('kv1', t, 'grin'), brow=.4, by=8, eye=1.1, hands=((.42, 1.65, .1), (-.42, 1.55, .1))); foamfinger(T(-.44, 1.62, -.85) @ RZ(.3 * math.sin(t * 9)) @ S(1.3), GOLD); return shot((0, 1.5, punch(u, 6.5, 1.9, .2)), (0, 1.48, -1.0), 40, t, OUT, .01, hh=.05)
@cut('e6', -.45)
def s_dammit(t, u, d): field(1.0); w = A('e6') - .05; you(T(-.35, 0, 0), 1.0, **SIT, mouth='flat', brow=.2 if t < w else -.5, eye=.6, look_=(0, 0)); gary(T(.40, .60, .2), 1.0, .32, legs=False, mouth='flat', eye=.55, brow=-.2); return shot((.05, 1.45, punch(u, 2.0, 1.7)), (.03, 1.2, 0), 36, t, OUT, hh=.02)
@cut('g8')
def s_g98(t, u, d): w = A('g8', 'closed'); rays('8A1F2A', 'FF8A2A', t); gary(T(0, .62, -.2), t, .50, mouth=talk('g8', t), brow=-.7, eye=1.25, j=.03, arms=((.3, 1.4, 1.0), (-.3, 1.4, 1.0)) if t > w else panic(t)); t > w and plate(T(0, 1.02, .42) @ RZ(.06 * math.sin(t * 20)) @ S(.6), ['CLOSED'], .95, .38, WOOD); return shot((0, 1.42, punch(u, 2.8, 1.95)), (0, 1.32, -.2), 38, t, RAY, .024, hh=0)
def rain(t, n=330, x=(-7, 7), z=(-5, 1.7), seed=1): r = np.random.default_rng(seed); [put('box', T(a, 7 - ((t * q + b) % 1) * 7, c) @ RZ(.06) @ S(.012, .42, .012), rgb('AFC8EE'), .45) for a, b, c, q in zip(r.uniform(*x, n), r.uniform(0, 1, n), r.uniform(*z, n), r.uniform(1.5, 2.2, n))]
def wetfield(t, **k): hills(rgb('5F8F4A')); treeguy(T(2.6, 0, -2.6), t, k.get('turn', math.pi)); [put('cyl20', T(x, .008, z) @ S(r, .01, r * .6), rgb('8FA8C8')) for x, z, r in ((-1.6, .9, .6), (1.3, .5, .8), (.2, 1.8, .5))]
@cut('e7')
def s_rain(t, u, d): wetfield(t); k = ramp(u, .1, 1.0); rain(t, int(330 * k)); parkb(t, mouth='flat', brow=.8, eye=.9, look_=(0, -.9 if u < 1.0 else 0), nod=-.2 if u < 1.0 else 0, gk=dict(mouth='flat', brow=.7, look_=(0, -.8 if u < 1.0 else 0))); return shot((0, 1.5, 3.4 - .15 * u), (-.05, 1.15, 0), 38, t, RAINL, hh=.1)
@cut('e7', 'take', -.25)
def s_umbflash(t, u, d): return flash(['TAKE AN', 'UMBRELLA!'], t, u)
@cut('e8', -.40)
def s_didnt(t, u, d): wetfield(t); rain(t); parkb(t, mouth='flat', brow=.3, eye=.62, look_=(0, 0), gk=dict(mouth='flat', eye=.62, brow=-.3, look_=(-.9, .3))); [put('ball2', T(-.42 + .16 * math.sin(i * 2), 1.45 - .55 * ((t * 1.1 + i / 6) % 1), .24) @ S(.018, .03, .018), WAT, .4) for i in range(6)]; return shot((0, 1.45, 2.7 - .12 * u), (.02, 1.02, 0), 36, t, RAINL, hh=.06)
@cut('e8', 'because')
def s_idiotdoor(t, u, d): hall(t); w = A('e8', 'now'); tap_ = lambda s: .022 * max(0, math.sin(t * 9.8 + (0 if s > 0 else math.pi))) if t > w else 0; [put('box', T((.25 * math.sin(t * 2.4) if t < w else 0) + s * .10, .028 + tap_(s), -2.340) @ S(.09, .045, .012), INK) for s in (1, -1)]; K.pic('note', lambda c: [(ctext(c, '♪' if 0 else 'LA LA LA', 256, 100, 90, WHITE, stroke=20))], (T(.55 + .1 * math.sin(t * 2), 1.75 + .1 * ((t * .5) % 1), -2.1) @ RZ(-.1) @ S(.7, .2, 1) if t < w else T(.18 + .06 * math.sin(t * 2), .36 + .06 * ((t * .5) % 1), -2.2) @ RZ(-.08) @ S(.42, .12, 1)), 512, 146, 1.0); return shot((.2, 1.4, 1.1 - .4 * ease(u / d)), (.05, 1.25, -2.4), 38, t, IN, hh=.1) if t < w else shot((.16, .22, -1.15 - .25 * ease((t - w) / 3)), (.02, .16, -2.4), 40, t, IN, hh=.05)
@cut('e8', "you're", 1)
def s_fillingup(t, u, d): wetfield(t); rain(t); w = A('e8', 'filling') - .2; M = T(0, 0, 0); toilet(M @ S(1.15), GOLD, .15); k = ramp(t, w, w + .9); you(T(-.95, 0, -.1) @ RY(.5), t, mouth='flat', brow=.8, eye=.85, look_=(.6, -.8), nod=.15, hands=((.27, .82, .06), (-.27, .82, .06))); gary(T(.90, 0, .1) @ RY(-.5), t, .34, mouth='wobble', brow=1.0, look_=(-.6, .1)); put('cyl20', M @ T(0, .555, .07) @ S(.26, .02 + .02 * k, .31), rgb('5FC0F0'), .3); [put('ball2', M @ T(.30 * math.sin(i * 2.1), .55 - .5 * ((t * 1.4 + i / 7) % 1), .07 + .36 * abs(math.cos(i * 2.1))) @ S(.035), rgb('5FC0F0'), .4) for i in range(7)] if k > .4 else None; return shot((0, 1.5, 3.2 - .3 * ease(u / d)), (0, .92, 0), 38, t, RAINL, hh=.1)
@cut('e9')
def s_gohome(t, u, d): wetfield(t); rain(t, 260); [mini(T(-4.5 + 1.0 * i + (.3 * u) * (-1 if i < 5 else 1), 0, -3.2 - 1.1 * (i % 3) - .6 * u) @ RY(math.pi + .3 * (-1 if i < 5 else 1)), i, t, up=.04 * abs(math.sin(t * 7 + i))) for i in range(10)]; put('soft', T(-2.6, .02, 1.0) @ RY(.4) @ S(.8, .04, .5), WHITE); parkb(t, mouth='sad', brow=1.0, eye=.8, look_=(-.6, 0), gk=dict(mouth='sad', brow=1.0, look_=(.6, 0))); return shot((.1, 1.9, 5.2), (.1, 1.2, -1), 40, t, RAINL, hh=.08, reach=11)
@cut('e9', "it's")
def s_twoofus(t, u, d): wetfield(t); rain(t, 240); parkb(t, g=1); return shot((.1, 1.5, 5.6 - .7 * ease(u / d)), (.05, 1.0, 0), 38, t, RAINL, hh=.05)
def parkb(t, g=0, gk=None, **k):
    """They share the toilet lid: he on the left, Gary on the right on an upturned bucket."""
    toilet(T(-.42, 0, -.1) @ S(1.1), GOLD, .12); you(T(-.42, .04, 0), t, **{**SIT, **dict(mouth='flat', brow=.7, eye=.7, look_=(0, -.5), hands=((.20, .72, .36), (-.20, .72, .36))), **k}); put('taper', T(.52, .22, .1) @ S(.62, .44, .56), METAL); return gary(T(.52, .42, .1), t, .34, **{**dict(mouth='flat', brow=.8, eye=.7, look_=(0, -.4)), **(gk or {})})
@cut('g9')
def s_neverhi(t, u, d): wetfield(t); rain(t, 220); w = A('g9', 'you') - .1; parkb(t, gk=dict(mouth=talk('g9', t, 'sad', 'open', 'flat'), brow=1.1, eye=.85, look_=(0, -.3) if t < w else (-.7, .4), wob=.5), look_=(.7, -.2), yaw=.35); return shot((.45, 1.25, 2.7 - .3 * ease(u / d)), (.16, .98, 0), 36, t, RAINL, hh=.04)
@cut('e10')
def s_hitsyou(t, u, d): wetfield(t); rain(t, 220); w = A('e10', 'hi'); parkb(t, mouth='open' if w < t < w + .25 else 'flat', brow=1.0, by=4, eye=.95, look_=(0, -.5) if t < A('e10', 'say') - .1 else (.8, -.3), yaw=0 if t < A('e10', 'say') - .1 else .45, gk=dict(look_=(-.6, .4), brow=1.0, eye=1.0 if t > w else .7)); return shot((-.2, 1.5, 1.9 - .15 * u), (-.10, 1.2, 0), 36, t, RAINL, hh=.04)
@cut('e10', 'and', 2)
def s_hand(t, u, d): wetfield(t); rain(t, 200); k = ease(ramp(u, .1, .7)); parkb(t, hands=((lerp(.24, .52, k), .74, .42), (-.20, .72, .36)), look_=(.6, -.6), mouth='smile', brow=1.0, eye=.8, gk=dict(arms=((1.35, .75, .45), (lerp(-1.35, -1.15, k), .85, .9)), mouth='smile', brow=1.0, eye=.8, look_=(-.6, .2))); return shot((.08, 1.35, 3.2 - .35 * ease(u / d)), (.05, .98, 0), 36, t, RAINL, hh=.03)
@cut('g10', -.45)
def s_run(t, u, d): wetfield(1.0); w = A('g10') - .05; r = A('g10', 'run') - .05; gary(T(0, .55, 0), 1.0, .42, mouth='smile' if t < w else talk('g10', t, 'flat', 'open', 'flat'), brow=.9 if t < w else .2, eye=.8 if t < w else 1.25, look_=(0, 0), col=None); return shot((0, 1.2, 1.7 if t < w else 1.5 if t < r else punch(t - r, 1.4, .85)), (0, 1.12, 0), 36, t, RAINL, .012 if t > r else 0, hh=.02)
