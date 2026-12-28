"""GL28, parts 6 and 7: not a toilet; four minutes past nine."""
from gl28_base import *
from gl28_a import doorshot, hall, goat, station, shop
from gl28_b import hills, rain, onthrone, parkb, wetfield, square, choir, fountain, jet, aud, treeguy, field, smoke, flash, WAT
from gl28_a import chapel
SA_ = []
def cut(*w):
    def g(f): dt = w[-1] if isinstance(w[-1], float) else -.05; q = w[:-1] if isinstance(w[-1], float) else w; SA_.append((A(*q) + dt, f)); return f
    return g
BACK = RY(math.pi); PORC = rgb('FF8A2A'); PORD = rgb('D86A18')
def run(M, t, arm=True, **k):
    """Greg runs with Gary under his arm, big as he is."""
    b = .07 * abs(math.sin(t * 14)); s = gsize(t); M = M @ T(0, b, 0); gary(M @ T(.22 + s * .8, .72 - s * .5, .16), t, s, mouth='yell', brow=1.0, arms=panic(t), legs=True); return you(M, t, **{**dict(hands=((.34 + s, .86, .30), (-.30, 1.0, -.25 * math.sin(t * 14))), feet=FEET(t * 14, .36, .24), lean=.20, mouth=yell(t), brow=.9, eye=1.2), **k})
# ---- 6. not a toilet ----
@cut('f1')
def s_runf(t, u, d): wetfield(t); rain(t, 200); toilet(T(-1.3, 0, -2.4) @ S(1.1), GOLD, .1); run(T(0, 0, lerp(-2.0, 1.2, u / d)), t); return shot((.2, 1.5, 5.2), (.1, 1.05, 0), 38, t, RAINL, .01, hh=.4)
def mountain(t, z=-9.0):
    lawn(rgb('7A8A6A'), 160); r = np.random.default_rng(6); put('cone', T(0, 5.5, z - 4) @ S(11, 13, 9), rgb('6A7080')); put('cone', T(0, 9.9, z - 4) @ S(3.75, 4.3, 3.1), WHITE); put('cone', T(-10, 3.5, z - 8) @ S(8, 9, 7), rgb('5E6474')); put('cone', T(11, 3.8, z - 9) @ S(8, 10, 7), rgb('5E6474')); [put('rock', T(x, .2, q) @ RY(x) @ S(s), rgb('8A8F9E')) for x, q, s in zip(r.uniform(-9, 9, 22), r.uniform(z + 2, 2, 22), r.uniform(.2, .7, 22)) if abs(x) > 2.0]
def cliff(): lawn(rgb('7A8A6A'), 160); put('box', T(0, 6, -4.4) @ S(40, 13, .3), rgb('6A7080')); r = np.random.default_rng(6); [put('rock', T(x, y, -4.1) @ RY(x * 3) @ RX(y) @ S(s, s * .8, .5), mix(rgb('6A7080'), rgb('8A92A4'), k)) for x, y, s, k in zip(r.uniform(-9, 9, 60), r.uniform(0, 6, 60), r.uniform(.5, 1.3, 60), r.uniform(0, 1, 60))]; [put('rock', T(x, .15, z) @ RY(x) @ S(s), rgb('8A8F9E')) for x, z, s in ((-3.2, -1, .5), (3.4, -.6, .6), (-4.5, .5, .4), (2.9, -1.9, .35))]
def sdoor(k=0.0, signs=2):
    put('soft', T(0, 1.55, -3.4) @ S(4.2, 3.9, 1.6), rgb('5A6070')); put('box', T(0, 1.35, -2.58) @ S(2.3, 2.7, .06), INK); put('box', T(lerp(0, 1.9, k), 1.35, -2.54) @ S(2.1, 2.6, .08), rgb('A4AEC0')); [put('ball', T(lerp(0, 1.9, k) + x, y, -2.49) @ S(.05), rgb('6A7488')) for x in (-.95, .95) for y in (.2, 1.0, 1.8, 2.5)]; [put('box', T(-1.6 + .4 * i, 2.95, -2.57) @ RZ(-.6) @ S(.16, .42, .03), GOLD if i % 2 else INK) for i in range(9)]
    if signs > 0: plate(T(lerp(0, 1.9, k), 2.05, -2.47) @ RZ(.02), ['TOP SECRET'], 1.5, .40, INK, ink=RED)
    if signs > 1: plate(T(lerp(0, 1.9, k), 1.48, -2.47) @ RZ(-.03), ['NO ENTRY'], 1.3, .40, INK, ink=INK)
@cut('f1', 'and', 1)
def s_uphill(t, u, d): mountain(t); k = u / d; run(T(lerp(-2.4, 1.2, k), 0, -1.0) @ RY(1.5), t); return shot((0, 2.2, 7.0), (0, 2.6, -4), 44, t, dict(RAINL, ambs=(.52, .56, .70)), .006, hh=.3, reach=13)
@cut('f1', "there's")
def s_sdoor(t, u, d): cliff(); sdoor(signs=1 + (t > A('f1', 'no') - .1)); w = A('f1', 'no') - .1; s = gsize(t); M = T(-1.0, 0, -.6) @ RY(math.pi - .5); h = carry(M, t); you(M, t, hands=h, mouth='flat', yaw=-.2); return shot((.5, 1.7, 3.6 - .5 * ease(u / d)), (0, 1.6, -2.4), 40, t, dict(RAINL, ambs=(.52, .56, .70)), hh=.15)
@cut('f1', 'it', 3)
def s_notsay(t, u, d): cliff(); sdoor(); M = T(0, 0, .4); h = carry(M, t, dy=-.24, mouth='grin', brow=.4, eye=1.1); you(M, t, hands=h, mouth='smile', brow=-.3, eye=.7, yaw=.12 * math.sin(t * 5)); return shot((0, 1.6, punch(u, 3.7, 3.2)), (0, 1.35, .4), 38, t, dict(RAINL, ambs=(.52, .56, .70)), hh=.1)
def whitehall(t):
    put('box', T(0, -.05, -8) @ S(5, .1, 30), rgb('E8EEF4')); put('box', T(0, 3.05, -8) @ S(5, .1, 30), WHITE); [put('box', T(s * 2.3, 1.5, -8) @ S(.1, 3.2, 30), rgb('F4F7FA')) for s in (1, -1)]; put('box', T(0, 1.5, -19) @ S(5, 3.2, .1), rgb('F8FAFC')); [put('box', T(0, 2.98, 4 - 2.4 * i) @ S(1.4, .03, .5), WHITE, 1) for i in range(10)]; [put('box', T(s * 2.24, .9, -8) @ S(.02, .10, 30), PORC) for s in (1, -1)]; [put('box', T(0, .003, 4 - 1.2 * i) @ S(5, .006, .02), rgb('C4D0DC')) for i in range(20)]
def potty(M, k=0.0, occ=False, tag=False):
    """The most expensive thing on earth. k opens the door."""
    [put('box', M @ T(s * .62, 1.12, 0) @ S(.06, 2.2, 1.3), PORC) for s in (1, -1)]; put('box', M @ T(0, 1.12, -.64) @ S(1.28, 2.2, .06), PORC); put('soft', M @ T(0, 2.30, 0) @ S(1.40, .22, 1.46), WHITE); put('box', M @ T(0, .04, 0) @ S(1.36, .08, 1.40), rgb('4A5060')); put('cyl', M @ T(.42, 2.6, -.4) @ S(.05, .5, .05), rgb('8A93A8')); put('box', M @ T(0, 1.12, .60) @ S(1.18, 2.1, .02), INK) if k < .05 else None
    D_ = M @ T(-.60, 0, .64) @ RY(-1.75 * k) @ T(.60, 0, 0); put('box', D_ @ T(0, 1.14, 0) @ S(1.18, 2.1, .06), rgb('FFA24A')); put('soft', D_ @ T(0, 1.95, .035) @ S(.5, .16, .02), PORD); put('soft', D_ @ T(.44, 1.10, .05) @ S(.16, .10, .05), RED if occ else rgb('4DB356')); K.pic(('occ', occ), lambda c: ctext(c, 'BUSY' if occ else 'FREE', 128, 78, 74, WHITE), D_ @ T(.44, 1.10, .078) @ S(.14, .07, 1), 256, 112, .5)
    K.pic('man', lambda c: (c.set_source_rgb(1, 1, 1), c.arc(128, 60, 40, 0, 7), c.fill(), c.rectangle(80, 112, 96, 110), c.fill(), c.rectangle(84, 210, 38, 110), c.fill(), c.rectangle(134, 210, 38, 110), c.fill()), D_ @ T(0, 1.45, .034) @ S(.36, .48, 1), 256, 340)
    if tag: put('soft', D_ @ T(0, .72, .04) @ RZ(-.08) @ S(.86, .30, .01), rgb('FFF6A8')); K.pic('tmt', lambda c: ctext(c, 'time machine', 300, 124, 90, rgb('2F4A9A')), D_ @ T(0, .72, .048) @ RZ(-.08) @ S(.82, .26, 1), 600, 190)
@cut('f2')
def s_hallin(t, u, d): whitehall(t); potty(T(0, 0, -14)); k = u / d; M = T(0, 0, lerp(1.5, .2, k)) @ BACK; h = carry(M, t); you(M, t, hands=h, **{q: v for q, v in knees(t * 6).items() if q in ('hip', 'feet')}); return shot((.5, 1.7, 4.6 - .8 * k), (0, 1.35, -5), 40, t, HALLL, hh=.2)
@cut('f2', "there's")
def s_nobodyh(t, u, d): whitehall(t); potty(T(0, 0, -14)); k = ease(u / d); M = T(0, 0, -1.0); h = carry(M, t, look_=(-math.sin(t * 3), 0), mouth='flat', brow=.6); you(M, t, hands=h, look_=(math.sin(t * 3), 0), mouth='flat', brow=.7, eye=1.05, yaw=.35 * math.sin(t * 3)); return shot((0, 1.5, 2.2), (0, 1.15, -1), 40, t, HALLL, hh=.05)
@cut('f2', "there's", 2)
def s_potty(t, u, d): whitehall(t); potty(T(0, 0, -6)); K.pic('gl2', glow, T(0, 1.3, -6.8) @ S(3.6, 3.4, 1), 256, 256, 1.0); return shot((0, 1.4, lerp(1.5, -2.6, ease(u / d))), (0, 1.25, -6), 40, t, HALLL, hh=.04)
def glow(c): g = cairo.RadialGradient(128, 128, 4, 128, 128, 126); [g.add_color_stop_rgba(k, 1, .80, .35, a) for k, a in ((0, .9), (.45, .4), (1, 0))]; c.set_source(g); c.paint()
@cut('f3')
def s_getin(t, u, d): whitehall(t); w = A('f3', 'lock'); k = 1 - ease(ramp(t, w - .15, w + .25)); z = lerp(-3.9, -5.7, ease(ramp(u, 0, .45))); potty(T(0, 0, -6), k=max(.0, k), occ=t > w + .35); M = T(0, 0, z) @ BACK; u < .75 and (carry(M, t), you(M, t, hands=((.3, .9, .3), (-.3, .9, .3)))); return shot((.7, 1.5, -2.6 - .4 * (t > w)), (.05, 1.25, -6), 40, t, HALLL, .02 * (0 < t - w - .2 < .15), hh=.06)
def inside(t, lever=0.0, roll_=0.0, light=1.0):
    """Inside, the front is open for the camera. The seat is at z = -.35."""
    put('box', T(0, 1.2, -.9) @ S(2.6, 3.2, .06), PORC); [put('box', T(s * 1.05, 1.2, 0) @ S(.06, 3.2, 2), PORC) for s in (1, -1)]; [put('box', T(-1.2 + .3 * i, 1.2, -.865) @ S(.02, 3.2, .01), PORD) for i in range(9)]; put('box', T(0, -.02, 0) @ S(2.4, .04, 2), rgb('4A5060')); put('soft', T(0, .30, -.45) @ S(2.0, .60, .85), rgb('4A5A7A')); put('cyl20', T(0, .61, -.40) @ S(.30, .04, .34), INK); roll(T(-.86, 1.05, -.55) @ RY(.8)); put('soft', T(0, 2.25, -.84) @ S(.5, .14, .04), rgb('FFE9A8'), light)
    L_ = T(.88, 1.10, -.50); put('soft', L_ @ S(.12, .34, .22), rgb('8A93A8')); put('cyl', L_ @ along((-.05, 0, .1), (-.05, .24 * math.cos(lever * 2.4), .1 + .24 * math.sin(lever * 2.4)), .02), METAL); put('ball', L_ @ T(-.05, .24 * math.cos(lever * 2.4), .1 + .24 * math.sin(lever * 2.4)) @ S(.05), RED)
SITP = dict(hip=.70, feet=((.16, 0, .30), (-.16, 0, .30)), lean=.04)
def inpair(t, gk=None, x=-.42, **k):
    """The two of them inside: he on the left half of the seat, Gary takes the rest."""
    you(T(x, 0, -.42), t, **{**SITP, **dict(hands=((.16, .80, .32), (-.16, .80, .32))), **k}); s = min(.46, gsize(t)); return gary(T(.40, .60, -.36), t, s, **{**dict(legs=False, eye=1.1, brow=.9, mouth='wobble'), **(gk or {})})
@cut('f3', "nobody's")
def s_nolook(t, u, d): inside(t); w = A('f3', "nobody's", 2) - .05; q = t > w; inpair(t, look_=(math.sin(t * 5), 0) if not q else (0, .0), eye=1.0, brow=.6, mouth='flat', hands=((.16, .80, .32), (-.30, 1.45, .16)) if q else ((.16, .80, .32), (-.16, .80, .32)), gk=dict(look_=(-math.sin(t * 5), 0) if not q else (0, 0), mouth='flat')); return shot((0, 1.4, 1.9), (0, 1.12, -.4), 42, t, LAB, hh=.05)
@cut('f3', "there's")
def s_nochoir(t, u, d): inside(t); w = A('f3', 'you', 3) - .05 if 0 else A('f3', 'sit') - .2; inpair(t, mouth='smile', brow=.8, eye=.8, gk=dict(mouth='smile', eye=.8, brow=.7)); return shot((0, 1.35, 1.7 - .25 * ease(u / d)), (0, 1.12, -.4), 42, t, LAB, hh=.03)
@cut('f3', 'and')
def s_speaker(t, u, d): put('box', T(0, 1.5, -.5) @ S(6, 5, .1), rgb('F4F7FA')); put('soft', T(0, 1.5, -.3) @ S(1.0, .8, .3), rgb('8A93A8')); [put('cyl20', T(0, 1.5, .02 + .05 * i) @ RX(math.pi / 2) @ S(.30 + .04 * i, .06, .30 + .04 * i), rgb('C4CCDA')) for i in range(4)]; put('cyl20', T(0, 1.5, .21) @ RX(math.pi / 2) @ S(.36, .02, .36), INK); put('cyl20', T(0, 1.5, .23) @ RX(math.pi / 2) @ S(.12, .04, .12), rgb('C4CCDA')); return shot((.3, 1.4, punch(u, 2.8, 2.2)), (0, 1.5, 0), 38, t, LAB, hh=.05)
def control(t, alarm=0):
    """The professors look through a window into the hall."""
    room(rgb('5A6A86'), rgb('3A4458'), -2.4, w=6); put('box', T(0, 1.75, -2.32) @ S(4.2, 1.5, .04), rgb('F0F6FC'), .8); [put('box', T(x, 1.75, -2.29) @ S(.06, 1.5, .03), INK) for x in (-2.1, -.7, .7, 2.1)]; put('soft', T(1.35, 1.32, -2.27) @ S(.36, .60, .03), PORC); put('soft', T(1.35, 1.64, -2.26) @ S(.40, .07, .03), WHITE)
    put('soft', T(0, .45, .35) @ S(4.4, .9, .6), rgb('8A93A8')); [put('ball', T(-1.8 + .24 * i, .92, .45) @ S(.045), (RED, GOLD, rgb('4DB356'), rgb('4F9BE8'))[(i * 3) % 4], .9 if (i * 7 + int(t * 4)) % 3 else .1) for i in range(16)]; alarm and put('ball2', T(0, 2.75, -1.9) @ S(.2, .16, .2), RED, .5 + .5 * math.sin(t * 16))
@cut('p1')
def s_prof1(t, u, d): control(t); profm(T(0, 0, -.5), t, mouth=talk('p1', t, 'flat', 'open', 'flat'), brow=.6, eye=1.0, hands=((.27, .95, .25), (-.10, 1.30, .36))); mic(T(-.10, 1.36, -.12) @ RX(-.3)); person(T(-1.1, 0, -.9) @ RY(.3), t, **PROF2, mouth='flat', eye=1.1, brow=.6); person(T(1.05, 0, -.9) @ RY(-.3), t, **{**PROF2, **dict(skin='E3A67A', hair='D9B45A', style='long')}, mouth='flat', eye=1.1, brow=.6); return shot((0, 1.6, 2.5 - .3 * ease(u / d)), (0, 1.35, -.5), 38, t, dict(IN, ambs=(.58, .60, .70)), hh=.06)
@cut('f4')
def s_hasdoor(t, u, d): inside(t); q = [A('f4', w) - .06 for w in ('door', 'seat', 'hole')]; i = sum(t > x for x in q); inpair(t, mouth=yell(t, 20), brow=-.6, eye=1.1, hands=((.16, .80, .32), (-.40, 1.5, .2)) if i < 2 else ((.16, .80, .32), (-.40, .75, .3)), gk=dict(mouth='flat', brow=.6, look_=(-.6, .2))); [K.pic(('chk', w), (lambda w: lambda c: (ctext(c, w, 256, 96, 100, WHITE, stroke=24)))(w), T(-.45 + .45 * j, 1.80, .1) @ RZ(.05 * (-1) ** j) @ S(.55 * back(ramp(t, q[j], q[j] + .16)), .16, 1), 512, 150, 1.0) for j, w in enumerate(('DOOR!', 'SEAT!', 'HOLE!')) if t > q[j]]; return shot((0, 1.5, 2.1), (0, 1.28, -.3), 42, t, LAB, .004, hh=.04)
@cut('p2')
def s_tm(t, u, d): w = A('p2', 'it') - .05; control(t); profm(T(-.55, 0, -.5) @ RY(.2), t, mouth=talk('p2', t, 'flat', 'open', 'flat'), brow=.4, eye=.9, hands=((.45, 1.25, .25), (-.27, .9, .15)), look_=(.2, 0)); return shot((-.2, 1.6, 2.0), (-.15, 1.42, -.5), 38, t, dict(IN, ambs=(.58, .60, .70)), hh=.05)
@cut('p2', 'eleven', -.12)
def s_bill(t, u, d): put('box', T(0, 1.5, -.4) @ S(9, 7, .1), rgb('2F4A6A')); paper(T(0, 1.55, 0) @ RZ(.03), 'bill28', lambda c: (c.set_source_rgb(1, 1, 1), c.paint(), ctext(c, 'TIME MACHINE', 500, 110, 90, INK), ctext(c, 'INSIDE', 230, 250, 70, INK), ctext(c, '$11,000,000,000', 640, 250, 62, RED), ctext(c, 'OUTSIDE', 250, 370, 70, INK), ctext(c, '$89', 830, 370, 80, rgb('3FA34D')), c.set_source_rgb(*INK), c.rectangle(80, 420, 840, 10), c.fill(), ctext(c, 'SORRY', 500, 540, 90, rgb('8A8F9E'))), 1.7, 1.02, 1000); return shot((0, 1.5, punch(u, 2.6, 2.15)), (0, 1.53, 0), 38, t, RAY, hh=.03)
@cut('p2', 'there')
def s_outside(t, u, d): whitehall(t); potty(T(0, 0, -6), occ=True, tag=True); return shot((.5, 1.5, -2.7 - .4 * ease(u / d)), (0, 1.2, -6), 40, t, HALLL, hh=.04)
@cut('f5')
def s_dontgive(t, u, d): inside(t); w = A('f5', "you'll") - .05; inpair(t, mouth=yell(t), brow=-.8, eye=1.15, hands=((.30, 1.4, .3), (-.34, 1.45, .2)) if t < w else ((.16, .80, .32), (-.20, 1.42, .40)), gk=dict(mouth='yell' if t > w else 'grit', brow=-.7, arms=panic(t))); t > w and put('soft', T(-.62, 1.56, -.02) @ S(.035, .16, .035), SKIN); return shot((0, 1.45, 1.75), (0, 1.18, -.4), 42, t, LAB, .010, hh=.03)
@cut('p3')
def s_whatever(t, u, d): control(t, alarm=1); profm(T(0, 0, -.4), t, mouth=yell(t, 20), brow=1.0, by=8, eye=1.25, sweat=True, lean=.12, hands=((.30, 1.35, .45), (-.30, 1.35, .45))); [person(T(s * 1.05, 0, -.9) @ RY(-s * .3), t, **{**PROF2, **(dict(skin='E3A67A', hair='D9B45A', style='long') if s > 0 else {})}, mouth='open', eye=1.25, brow=1.0, hands=((.24, 1.5, .15), (-.24, 1.5, .15))) for s in (1, -1)]; return shot((0, 1.6, punch(u, 1.9, 1.4)), (0, 1.45, -.4), 38, t, dict(IN, ambs=(.66, .52, .56)), .012, hh=.03)
@cut('f6', -.12)
def s_flush(t, u, d): w = A('f6', 'flush'); k = ease(ramp(t, w, w + .2)); inside(t, lever=k * .75); hx, hy, hz = .83, 1.10 + .24 * math.cos(k * 1.8), -.40 + .24 * math.sin(k * 1.8); put('ball', T(hx, hy, hz) @ S(.075), RED); put('ball', T(hx - .10, hy, hz) @ S(.07), SKIN); put('cyl', along((hx - .13, hy, hz), (-.5, .85, .1), .07), ROBE); return shot((.25, 1.45, .95), (.62, 1.13, -.45), 36, t, LAB, .015 if k > .9 else 0, hh=.03)
def warp(t, c1='3A1F8A', c2='6FE0FF'): put('box', T(0, 1.5, -9) @ S(60, 40, .1), rgb('14082E')); [ring(T(.6 * math.sin(i + t * 3), 1.5 + .6 * math.cos(i * 1.3 + t * 2), 3 - ((i * 1.0 - t * 9) % 12)) @ RZ(t * 2 + i), 2.2 + .15 * (i % 3), .10, rgb(c2) if i % 2 else rgb('F08AF0'), 14) for i in range(12)]; r = np.random.default_rng(4); [put('box', T(x, 1.5 + y, 3 - ((z - t * 16) % 12)) @ S(.03, .03, .9), WHITE, 1) for x, y, z in zip(r.uniform(-3, 3, 60), r.uniform(-2.5, 2.5, 60), r.uniform(0, 12, 60))]
WARPL = dict(RAY, low=rgb('14082E'), high=rgb('2A1060'))
@cut('f6', 'flush', .42)
def s_warp(t, u, d): warp(t); potty(T(.2 * math.sin(t * 5), .5 + .2 * math.cos(t * 4), -2.2) @ RZ(t * 3.2) @ RY(t * 4) @ T(0, -1.1, 0), occ=True); return shot((0, 1.5, 4.0), (0, 1.3, -2), 44, t, WARPL, .02, hh=0)
def peek(M, t, **k):
    """The potty in the background, the door is open a little, both look out."""
    potty(M, k=.55, occ=True); you(M @ T(-.02, .08, .25), t, **{**dict(mouth='open', brow=.8, eye=1.2, look_=(-.6, 0)), **k}); s = .30; gary(M @ T(.40, .30, .70), t, s, mouth='wobble', brow=1.0, eye=1.2, look_=(-.6, .2), legs=False)
KNI = dict(skin='EBB58E', hair='8A5A34', top='A4AEC0', legs='8A95AA', shoe='6A7488', stache=True, wide=1.15)
@cut('f7', -.10)
def s_knight(t, u, d):
    lawn(); [tree(T(x, 0, -7), 1.3, kind=1) for x in (-6, 5.5, 8)]; cloudy(); c = rgb('A4A8B4'); put('box', T(-1.5, 1.9, -6) @ S(6.5, 3.8, 2), c); [put('box', T(-4.5 + 1.0 * i, 4.0, -5.2) @ S(.55, .5, .3), c) for i in range(7)]; [put('cyl20', T(x, 2.6, -5.4) @ S(.95, 5.2, .95), mix(c, INK, .06)) for x in (-4.9, 1.9)]; [put('cone20', T(x, 6.1, -5.4) @ S(1.15, 1.8, 1.15), RED) for x in (-4.9, 1.9)]; put('soft', T(-1.5, 1.1, -4.95) @ S(1.6, 2.2, .1), WOOD_D)
    j = .10 * abs(math.sin(t * 13)); M = T(-.75, j, 0) @ RY(.25); H_ = person(M, t, **KNI, mouth='grit' if math.sin(t * 9) > 0 else 'yell', brow=1.0, eye=1.2, sweat=True, hands=((.17, .74 + .05 * math.sin(t * 30), .22), (-.17, .74 - .05 * math.sin(t * 30), .22)), feet=((.10, j * .6, .05), (-.10, 0, -.05)), lean=.18); st = rgb('C4CCDA'); put('ball2', H_ @ T(0, .08, -.05) @ S(.27, .26, .25), st); put('soft', H_ @ T(0, .24, .16) @ RX(-.6) @ S(.36, .10, .20), mix(st, INK, .12)); put('cone', H_ @ T(0, .46, -.08) @ RX(-.4) @ S(.07, .34, .10), RED); put('bell2', M @ T(0, .78, 0) @ S(.27, .30, .22), st); [put('ball', M @ T(s * .26, 1.24, 0) @ S(.12), st) for s in (1, -1)]; [put('ball', M @ T(s * .13, .46, .14) @ S(.09), st) for s in (1, -1)]
    peek(T(1.75, 0, -1.5) @ RY(-.35), t); return shot((.2, 1.6, 4.3 - .2 * u), (.35, 1.25, -.5), 40, t, OUT, .004, hh=.15)
def desert(): lawn(rgb('EFCB86'), 200); cloud(-9, 15, -46); [put('box', T(x, .55 + 1.05 * j, -15 - q) @ S((9 - 1.05 * j) * s, 1.1, (9 - 1.05 * j) * s), mix(rgb('E0B05A'), WHITE, .05 * (j % 2))) for x, q, s in ((-3.2, 0, 1), (7.5, 6, .8)) for j in range(8)]
@cut('f8')
def s_pyramid(t, u, d): desert(); w = A('f8', 'not') - .1; put('soft', T(-3.2, .9, -10.4) @ S(1.1, 1.8, .2), INK); t > w and plate(T(-3.2, 3.2, -9.9) @ RZ(.04) @ S(back(ramp(t, w, w + .2)) + .01), ['4000 ROOMS', '0 BATHROOMS'], 5.0, 2.1, WOOD); [person(T(-1.6 + .8 * i, 0, -3.2), t + i, **{**CROWD[(i * 2 + 1) % 9], **dict(top='F6F0E0', legs='F6F0E0', skirt=True, coat=False, tie=None)}, **{k: v for k, v in knees(t * 7 + i).items()}, mouth='grit', brow=1.0) for i in range(5)]; return shot((0, 1.9, 4.2), (-.8, 2.2, -8), 42, t, OUT, hh=.15, reach=13)
PHA = dict(skin='B87A4A', hair='1D1512', top='FBF7EE', legs='FBF7EE', shoe='E0A030', skirt=True)
@cut('f8', "pharaoh's", -.22)
def s_pharaoh(t, u, d): desert(); q = knees(t * 8); M = T(-.5, 0, lerp(-.6, .4, u / d)); H_ = person(M, t, **PHA, **q, mouth='grit', brow=1.0, eye=1.15, sweat=True); [put('soft', H_ @ T(s * .23, -.06, -.02) @ RZ(s * .14) @ S(.13, .52, .24), GOLD) for s in (1, -1)]; put('ball2', H_ @ T(0, .13, -.04) @ S(.25, .17, .24), GOLD); [put('box', H_ @ T(s * .235, -.22 + .10 * i, .105) @ RZ(s * .14) @ S(.12, .03, .01), rgb('2F6FC0')) for s in (1, -1) for i in range(5)]; put('cone', H_ @ T(0, .20, .22) @ RX(.5) @ S(.035, .16, .035), rgb('3FA36A')); put('soft', H_ @ T(0, -.31, .16) @ S(.05, .16, .05), INK); peek(T(1.6, 0, -1.7) @ RY(-.35), t); return shot((.2, 1.5, 3.9), (.3, 1.2, -.4), 40, t, OUT, .004, hh=.12)
def rex(M, t, reach=0.0, mouth='sad'):
    g = rgb('5FAF5A'); l = rgb('BFE08A'); put('ball2', M @ T(0, 1.55, -.10) @ RX(-.25) @ S(.62, .85, .62), g); put('ball2', M @ T(0, 1.45, .18) @ RX(-.2) @ S(.46, .66, .42), l); [put('cyl', M @ along((0, 1.0 - .2 * i, -.5 - .5 * i), (0, .8 - .2 * i, -1.0 - .5 * i), .36 - .10 * i), g) for i in range(3)]; [(put('ball2', M @ T(s * .42, .75, .05) @ S(.30, .45, .36), g), put('soft', M @ T(s * .45, .12, .22) @ S(.34, .24, .62), g)) for s in (1, -1)]
    H_ = M @ T(0, 2.75, .30) @ RX(.05) @ RZ(.05 * math.sin(t * 4)); put('cyl', M @ along((0, 2.0, 0), (0, 2.6, .2), .34), g); put('soft', H_ @ S(.86, .62, .80), g); put('soft', H_ @ T(0, -.12, .52) @ S(.76, .40, .62), g); put('soft', H_ @ T(0, -.36, .42) @ S(.68, .14, .70), l); [put('cone', H_ @ T(-.30 + .12 * i, -.32, .80) @ RX(math.pi) @ S(.035, .11, .03), WHITE) for i in range(6)]
    for s in (1, -1):
        put('ball', H_ @ T(s * .26, .30, .30) @ S(.15, .16, .10), WHITE); put('ball', H_ @ T(s * .26 - .03, .28 - .02, .395) @ S(.055), INK); put('soft', H_ @ T(s * .27, .49, .33) @ RZ(-s * .45) @ S(.28, .06, .08), rgb('2F6A34')); a = (s * .40, 1.72, .38); b = (s * .40 + (.0 if s > 0 else -.10 * reach), 1.62 + .05 * math.sin(t * 22) * reach, .68 + .08 * reach); put('cyl', M @ along(a, b, .065), g); [put('cone', M @ T(b[0] + .03 * q, b[1], b[2] + .06) @ RX(math.pi / 2) @ S(.02, .08, .02), WHITE) for q in (-1, 1)]
def jungle(): lawn(rgb('5FA04A'), 160); [tree(T(x, 0, z), s, rgb('2F8A4A'), kind=0) for x, z, s in ((-5, -6, 1.6), (5.5, -7, 1.8), (-8, -9, 2), (1.5, -10, 2))]; put('cone', T(6, 3, -24) @ S(7, 8, 7), rgb('8A5A4A')); put('ball2', T(6, 7.6, -24) @ S(1.4, .8, 1.4), rgb('FF6A2A'), .9); tufts(-5, 5, -4, 2, 90, rgb('4F9A3A'), 2)
@cut('f9')
def s_dino(t, u, d): jungle(); rex(T(-.6, -.35, -1.4), t); [bush(T(x, 0, -.35 + .1 * (i % 2)), rgb('3F9A4A'), 1.25) for i, x in enumerate((-1.5, -.7, .1))]; peek(T(1.95, 0, -1.6) @ RY(-.4), t); return shot((.2, 1.7, 5.0), (.2, 1.6, -.8), 40, t, OUT, hh=.12)
@cut('f9', 'he', 2)
def s_reach(t, u, d): jungle(); rex(T(0, -.35, -1.2), t, reach=1); put('cyl', T(-1.55, .95, -.3) @ S(.05, 1.9, .05), WOOD_D); roll(T(-1.40, 1.62, -.2) @ S(1.9)); [bush(T(x, 0, -.1), rgb('3F9A4A'), 1.1) for x in (-.7, .2, 1.0)]; return shot((-.35, 1.75, 3.0 - .3 * ease(u / d)), (-.42, 1.80, -.7), 42, t, OUT, hh=.06)
@cut('g11')
def s_g104(t, u, d): warp(t); gary(T(0, .55, -.2), t, .56, mouth=talk('g11', t), brow=-.8, eye=1.3, arms=panic(t, 1.5), j=.04); return shot((0, 1.40, punch(u, 2.7, 1.8)), (0, 1.32, -.2), 38, t, WARPL, .03, hh=0)
@cut('f10')
def s_scream(t, u, d): q = int(t * 2.5) % 2; inside(t, light=.5 + .5 * math.sin(t * 20)); inpair(t, mouth=yell(t, 20), brow=-.7, eye=1.2, hands=((.26, 1.55, .2), (-.34, 1.55, .2)), tilt=.08 * math.sin(t * 13), gk=dict(mouth='yell', brow=-.7, arms=panic(t), eye=1.25)); return shot((.05 * math.sin(t * 9), 1.4, 1.75), (0, 1.15, -.4), 42, t, dict(LAB, ambs=(.62, .55, .78) if q else (.72, .70, .70)), .03, roll=.10 * math.sin(t * 5), hh=0)
@cut('f10', 'just')
def s_oneplace(t, u, d): inside(t, light=1); inpair(t, mouth=talk('f10', t, 'wobble'), brow=1.1, by=10, eye=1.1, tear=True, hands=((.13, 1.14, .30), (-.13, 1.14, .30)), gk=dict(mouth='wobble', brow=1.1, tear=True, eye=1.1, arms=((.4, .9, .95), (-.4, .9, .95)))); return shot((0, 1.45, 1.6 - .45 * ease(u / d)), (0, 1.2, -.4), 42, t, LAB, .008, hh=.03)
@cut('f11')
def s_ding(t, u, d): put('box', T(0, 1.5, -.4) @ S(9, 7, .1), PORC); w = A('f11', 'ding') - .05; q = t > w; put('soft', T(0, 1.5, 0) @ S(2.2, 1.0, .2), INK); K.pic(('dg', q), lambda c: (c.set_source_rgb(*rgb('14241A' if q else '2A1A1A')), c.paint(), ctext(c, 'HOME' if 0 else ('OKAY' if q else '...'), 400, 200, 190, rgb('8FFF9A' if q else 'FF9A6A'))), T(0, 1.5, .106) @ S(2.0, .8, 1), 800, 320, 1.0); q and u < d and [put('ball2', T(x, 2.2, .1) @ S(.10), rgb('8FFF9A'), 1.0) for x in (-.8, .8)]; return shot((0, 1.5, 3.0 if not q else punch(t - w, 3.0, 2.6)), (0, 1.52, 0), 38, t, LAB, hh=.02)
# ---- 7. four minutes past nine ----
def bathrev(t):
    """The wall with the door, seen from the toilet."""
    put('box', T(0, 1.6, 1.80) @ S(8, 3.4, .06), rgb('F2F8FA')); [put('box', T(-3.5 + .5 * i, 1.6, 1.765) @ S(.016, 3.4, .01), rgb('C8DCE6')) for i in range(15)]; [put('box', T(0, .5 * i, 1.765) @ S(8, .016, .01), rgb('C8DCE6')) for i in range(7)]; put('box', T(0, 1.52, 1.76) @ S(8, .10, .01), TOWEL); door_(T(0, 0, 1.74) @ BACK, rgb('7FB8C8')); put('soft', T(-.40, 1.22, 1.66) @ S(.16, .07, .05), GOLD)
def bsit(t, gk=None, M=T(0, 0, -1.0), gx=.0, **k):
    """On his own toilet at last."""
    you(M, t, **{**SIT, **dict(hands=((.20, .72, .36), (-.20, .72, .36))), **k})
    if gk is not False: s = gsize(t); big = s > .3; return gary(T(.72 if big else .30, 0 if big else .66, -.55 if big else -.66), t, s, **{**dict(legs=big), **(gk or {})})
@cut('k1', -.75)
def s_quiet(t, u, d):
    """Light comes up in a small white room."""
    k = ease(ramp(u, .15, 1.1)); bath(t); L_ = {q: (tuple(x * k for x in v) if q in ('sunc', 'ambs', 'ambg') else v) for q, v in COOL.items()}; return shot((.4, 1.5, 3.3 - .25 * u), (.1, 1.2, -1), 40, t, L_, hh=.05)
@cut('k1', "there's", 1)
def s_towel(t, u, d): bath(t); return shot((.75, 1.3, .5 - .2 * u), (.62, 1.15, -1.4), 36, t, COOL, hh=.05)
@cut('k1', "there's", 2)
def s_brush(t, u, d): bath(t); return shot((-1.2, 1.35, lerp(.6, .1, ease(u / d))), (-1.42, 1.10, -1.0), 34, t, COOL, hh=.04)
@cut('k1', 'you')
def s_youknow(t, u, d): bath(t); M = T(-.4, 0, -.3) @ RY(-.35); s = gsize(t); gary(T(.55, 0, -.4), t, s, mouth='open', brow=.9, eye=1.2, look_=(-.4, .4)); you(M, t, mouth='flat', brow=.8, eye=1.1, look_=(-.7, 0), hands=((.27, .82, .06), (-.27, .82, .06))); return shot((.1, 1.5, 2.8), (.08, 1.0, -.4), 38, t, COOL, hh=.05)
@cut('k2')
def s_yourbath(t, u, d): bath(t); w = A('k2', 'own') - .05; q = t > w; j = .10 * abs(math.sin(t * 11)) * q; you(T(-.35, j, -.3), t, mouth='open' if not q else 'yell', brow=1.0, by=12, eye=1.2, tear=q, hands=((.42, 1.72, .05), (-.42, 1.72, .05)) if q else ((.24, 1.45, .2), (-.24, 1.45, .2))); gary(T(.62, j, -.35), t, mouth='yell' if q else 'open', brow=1.0, eye=1.2, arms=panic(t), tear=q); return shot((.05, 1.5, 3.0 - .2 * u), (.05, 1.15, -.4), 38, t, COOL, .008 if q else 0, hh=.06)
@cut('k2', 'and', 1)
def s_nobodyb(t, u, d): bath(t); w = .5; return shot((.35, 1.45, .9 - .3 * ease(u / d)), (.05, .85, -1.2), 38, t, COOL, hh=.03)
@cut('k2', 'and', 2)
def s_clock904(t, u, d): bath(t); return shot((0, 2.0, lerp(1.2, -.35, ease(u / d))), (0, 2.08, -1.4), 36, t, COOL, hh=.03)
@cut('k3')
def s_lockdoor(t, u, d): bathrev(t); you(T(.10, 0, .95), t, hands=((.3, .9, .2), (-.10, 1.2, .48)), nod=.08); gary(T(1.0, 0, 1.0), t); return shot((-1.0, 1.5, -1.0), (-.05, 1.2, 1.6), 38, t, COOLB, hh=.05)
@cut('k3', 'and', 1)
def s_sitdown(t, u, d): bath(t); k = ease(ramp(u, .1, .5)); bsit(t, mouth='smile', brow=.9, eye=.9, hip=lerp(.8, .6, k), feet=((.13, 0, lerp(.3, .46, k)), (-.13, 0, lerp(.3, .46, k))), lean=lerp(.3, .06, k), gk=dict(mouth='wobble', brow=1.0, look_=(-.7, .3))); return shot((.2, 1.5, 2.3), (.25, 1.0, -1), 38, t, COOL, hh=.05)
@cut('k3', 'and', 2)
def s_garylook(t, u, d): bath(1.0); s = gsize(t); gary(T(.62, 0, -.55), 1.0, s, mouth='wobble', brow=1.1, by=6, eye=1.05, look_=(-.8, .5), tear=False); you(T(0, 0, -1.0), 1.0, **SIT, mouth='flat', eye=.9, look_=(.7, -.3), yaw=.3); return shot((.70, 1.2, 1.7 - .15 * u), (.36, .86, -.8), 38, t, COOL, hh=.02)
@cut('k3', 'and', 3)
def s_nod(t, u, d): bath(1.0); w = A('k3', 'nod') - .1; n = .28 * math.sin(math.pi * ramp(t, w, w + .55)); you(T(0, 0, -1.0), 1.0, **SIT, mouth='smile', brow=.5, eye=.85, look_=(.6, 0) if t < w - .2 else (.0, 0), nod=n); return shot((0, 1.4, .75 - .2 * ease(u / d)), (0, 1.33, -1), 36, t, COOL, hh=.02)
def bigwater(t, x0, x1, y1, z, n=26): [put('box', T(lerp(x0, x1, i / (n - 1)), y1 / 2, z + .25 * math.sin(i * 1.7 + t * 9)) @ S((x1 - x0) / n * 1.1, y1, .5), mix(WAT, WHITE, .35 + .35 * math.sin(t * 15 + i * 2.1)), .3) for i in range(n)]; [put('ball2', T(lerp(x0 - .5, x1 + .5, (i * .37) % 1), .4 + .6 * abs(math.sin(t * 7 + i)), z + .8 + .5 * math.sin(i)) @ S(.55), WHITE, .3) for i in range(24)]
def s_dam(t, u, d): hills(); cloudy(); c = rgb('B4B8C4'); [put('box', T(x, 3.0, -9) @ S(5.6, 6.0, 1.6), c) for x in (-5.6, 5.6)]; put('box', T(0, 6.2, -9) @ S(17, .5, 2.0), mix(c, INK, .1)); bigwater(t, -2.7, 2.7, 5.8 * min(1, .3 + u * 3), -8.2); return shot((0, 2.4, punch(u, 6.5, 5.0)), (0, 3.0, -8), 44, t, OUT, .03, hh=0, reach=12)
def s_relief2(t, u, d): rays('4F9BE8', 'BFE6FF', t * .6); fountain(T(0, .55, -.4), t * 1.4, 1.35, 12); [jet((s * .1, 1.9, -.3), (s * 2.2, 1.2, .2), t * 1.6 + i * .3, 14, .55, .06) for i, s in enumerate((1, -1))]; return shot((0, 1.5, 4.2 - .5 * u), (0, 1.6, 0), 40, t, RAY, hh=0)
def s_relief3(t, u, d): square(t, banner=False, f=False); choir(t); goat(T(-2.4, 0, .6) @ RY(.5) @ S(1.1), t, mouth=.7, bangs=True, up=.2); brenda(T(2.5, 0, .5) @ RY(-.5), t, mouth='smile', eye=.7, hands=((.25, 1.4 + .1 * math.sin(t * 18), .3), (-.25, 1.4 - .1 * math.sin(t * 18), .3))); chipm(T(1.6, 0, .9) @ RY(-.35), t, mouth='yell', tear=True, brow=1.0, hands=((.42, 1.7, .05), (-.42, 1.7, .05))); kevin(T(-1.4, 0, .9) @ RY(.35), t, wet=0, mouth='yell', brow=.6, hands=((.42, 1.7, .05), (-.42, 1.7, .05))); confetti(t, 90, 4.4, 4, -1, 2); return shot((0, 1.8, 5.6 - .4 * u), (0, 1.6, -.6), 42, t, OUT, .01, hh=.1, reach=11)
SA_.append((R0, s_dam)); SA_.append((R0 + 1.0, s_relief2)); SA_.append((R0 + 1.85, s_relief3))
@cut('g12', -.12)
def s_colors(t, u, d):
    k = .5 + .5 * math.sin(t * 1.6); rays('FFB0D0', 'B0E8FF', t * .3) if t > A('g12', 'oh', 2) - .1 else bath(1.0); q = t > A('g12', 'oh', 2) - .1; gary(T(0, .95, -.55 if not q else 0), t, .30, mouth='smile' if not (L['g12'].t0 < t < L['g12'].t1 and any(a <= t <= b for _, a, b in L['g12'].words)) else 'open', brow=1.0, by=14, eye=.25 if not q else 1.15, col=rgb('FFF08A'), arms=((1.3, .9, .3), (-1.3, .9, .3)) if not q else ((1.35, 2.0, .3), (-1.35, 2.0, .3)), wob=1.6); q and [K.pic('spk', spark, T(1.0 * math.sin(i * 2.1 + t), 1.4 + .6 * math.cos(i * 1.7), .3) @ S(.16 + .06 * math.sin(t * 5 + i)), 128, 128, 1.0) for i in range(7)]; return shot((0, 1.5, 1.6 if not q else 2.2 - .15 * u), (0, 1.36, 0), 36, t, COOL if not q else RAY, hh=.03)
@cut('k4')
def s_best(t, u, d): bath(t); bsit(t, mouth='smile', brow=1.0, by=10, eye=.25, nod=-.12, gk=dict(mouth='smile', brow=1.0, eye=.2, col=rgb('FFF08A'), arms=((1.2, 1.3, .2), (-1.2, 1.3, .2)))); [K.pic('spk', spark, T(1.1 * math.sin(i * 2.4 + t * .4), 1.6 + .55 * math.cos(i * 1.9), -.9) @ S(.12 + .06 * math.sin(t * 4 + i)), 128, 128, 1.0) for i in range(8)]; return shot((0, 1.5, 2.5 - .25 * ease(u / d)), (0, 1.12, -1), 36, t, dict(COOL, sunc=(.60, .54, .46)), hh=.03)
@cut('k4', "it's", 2)
def s_married(t, u, d): chapel(t); w = A('k4', 'and') - .05; you(T(-.45, 0, -.8) @ RY(.35), t, tie=True, mouth='smile', brow=1.0, by=8, eye=1.0, look_=(.6, -.2), hands=((.24, .95, .3), (-.24, .95, .3))); toilet(T(.5, 0, -.8) @ RY(-.35) @ S(1.2), GOLD, .15); V_ = T(.5, 0, -.8) @ RY(-.35) @ S(1.2); [put('soft', V_ @ T(x, .92 - .12 * abs(i - 2), -.10) @ RZ(.18 * (i - 2)) @ S(.14, .46, .03), WHITE, .3) for i, x in enumerate((-.32, -.17, 0, .17, .32))]; [put('ball', V_ @ T(-.2 + .1 * i, 1.09, -.16) @ S(.05), (rgb('F08AC0'), WHITE)[i % 2]) for i in range(5)]; confetti(t, 40, 3.4, 2.4, -1.2, .4); return shot((0, 1.6, 3.6 - .2 * u), (0, 1.15, -.7), 38, t, OUT, hh=.08)
@cut('k4', 'and', 2)
def s_knocks(t, u, d): bath(1.0); w = A('k4', 'knocks') - .05; q = t > w + .1; bsit(1.0 if q else t, mouth='smile' if not q else 'flat', brow=1.0, by=10 if not q else 4, eye=.25 if not q else 1.2, nod=-.12 * (not q), gk=dict(mouth='smile' if not q else 'flat', brow=1.0, eye=.2 if not q else 1.2, col=rgb('FFF08A'))); return shot((0, 1.45, 1.9 if not q else punch(t - w - .1, 1.8, 1.35)), (.04, 1.22, -1), 36, t, COOL, hh=.02)
@cut('k5')
def s_doorin(t, u, d): bathrev(t); K.pic('bng', lambda c: ctext(c, 'KNOCK KNOCK', 400, 110, 110, rgb('FFE24A'), stroke=26), T(.0, 1.62, 1.3) @ BACK @ RZ(.05 * math.sin(t * 30)) @ S(1.5, .3, 1), 800, 160, 1.0); return shot((.3, 1.3, -.4 + .3 * u), (.05, 1.3, 1.8), 38, t, COOLB, .012 if u < 1.2 else 0, hh=.03)
@cut('k5', 'and', 2)
def s_voice(t, u, d): bath(1.0); bsit(1.0, mouth='flat', brow=.6, eye=1.15, look_=(0, 0), gk=False); return shot((0, 1.45, .75 - .28 * ease(u / d)), (0, 1.38, -1), 36, t, COOL, hh=.02)
@cut('k5', "it's", 1)
def s_itsyou(t, u, d):
    """Outside, four minutes past nine. We have seen this before."""
    hall(t, shake=1); b = .10 * abs(math.sin(t * 14)); you(T(-.12, 0, -1.78) @ RY(math.pi - .35), t, hands=((.25, .85, .1), (-.10, 1.40, .30 + b)), yaw=-.5, mouth=yell(t), brow=-.5, eye=1.0); TNOW[0] = 23.0; gary(T(.72, 0, -1.5) @ RY(2.7), t, .15, eye=1.1, brow=.6, mouth='flat', look_=(0, .3)); TNOW[0] = t; return shot((2.1, 1.5, -.2), (.1, 1.12, -1.9), 38, t, IN, hh=.2)
@cut('k5', 'and', 3)
def s_noidea(t, u, d): hall(t); you(T(0, 0, -1.2), t, mouth='smile', brow=.6, by=8, eye=1.05, tilt=.12 + .05 * math.sin(t * 4)); return shot((0, 1.5, .7), (0, 1.42, -1.2), 36, t, IN, hh=.05)
@cut('k6')
def s_couldopen(t, u, d): bathrev(t); k = ease(u / d); put('ball', T(lerp(.5, -.22, k), lerp(.9, 1.05, k), lerp(.2, 1.42, k)) @ S(.075), SKIN); put('cyl', along((lerp(.5, -.20, k), lerp(.9, 1.04, k), lerp(.18, 1.36, k)), (.7, .7, -.6), .075), ROBE); return shot((.35, 1.35, .15), (-.30, 1.10, 1.7), 36, t, COOLB, hh=.03)
@cut('k6', 'the', 1)
def s_rgoat(t, u, d): rays('8A1F2A', 'FF7A3A', t); goat(T(0, .30, -.6), t, mouth=.9 + .3 * math.sin(t * 40), eye=1.35, up=.12, nod=-.12, bangs=True, yaw=.12 * math.sin(t * 25)); return shot((0, 1.45, 1.5), (0, 1.36, -.2), 40, t, RAY, .03, hh=0)
@cut('k6', 'the', 2)
def s_rrain(t, u, d): wetfield(t); rain(t); TNOW[0] = A('e9'); parkb(t, mouth='sad', brow=1.0, gk=dict(mouth='sad', brow=1.0)); TNOW[0] = t; return shot((0, 1.45, 2.9), (.02, 1.02, 0), 36, t, RAINL, hh=.04)
@cut('k6', 'the', 3)
def s_rday(t, u, d): inside(t); TNOW[0] = A('g11'); inpair(t, mouth='yell', brow=1.0, eye=1.25, gk=dict(mouth='yell', arms=panic(t), eye=1.25)); TNOW[0] = t; return shot((0, 1.4, 1.75), (0, 1.15, -.4), 42, t, LAB, .03, roll=.12 * math.sin(t * 8), hh=0)
@cut('k6', 'but')
def s_juststarted(t, u, d): bath(1.0); w = A('k6', 'started'); bsit(1.0, mouth='flat', brow=.3, eye=.85, look_=(-.6, -.2) if t < w else (0, 0), hands=((.20, .72, .36), (-.20, .72, .36)), gk=dict(mouth='flat', eye=.7, col=rgb('FFF08A'), look_=(-.5, .4))); return shot((0, 1.45, 1.7 - .2 * ease(u / d)), (.05, 1.18, -1), 36, t, COOL, hh=.02)
def shoutin(key, dist=1.5, tilt=0.0, hand=True):
    def f(t, u, d): bath(t); bsit(t, mouth=talk(key, t, 'flat'), brow=.4, by=8, eye=1.05, tilt=tilt, hands=((.19, 1.19, .30), (-.19, 1.19, .30)) if hand else ((.20, .72, .36), (-.20, .72, .36)), gk=dict(mouth='flat', brow=.6, eye=1.0, look_=(-.5, .4), col=rgb('FFF08A'))); return shot((0, 1.45, punch(u, dist + .5, dist)), (.03, 1.22 + .10 * (dist < 1), -1), 36, t, COOL, .006, hh=.02)
    return f
@cut('x1')
def s_x1(t, u, d): return shoutin('x1', .7)(t, u, d)
@cut('k7')
def s_asks(t, u, d): hall(t); TNOW[0] = 10.0; you(T(-.10, 0, -1.90) @ RY(math.pi - .15), t, lean=.18, hands=((.18, 1.32, .34), (-.24, 1.30, .34)), yaw=-1.3, mouth=talk('k7', t, 'flat', 'open', 'flat'), eye=1.1, brow=-.5); TNOW[0] = t; return shot((1.6, 1.45, -.6), (0, 1.32, -2.0), 36, t, IN, hh=.05)
@cut('x2')
def s_x2(t, u, d): return shoutin('x2', 1.1, -.08)(t, u, d)
@cut('k8')
def s_monster(t, u, d): bath(1.0); bsit(1.0, mouth='smile', brow=1.0, by=4, eye=.85, look_=(-.5, -.3) if u < d * .55 else (0, 0), hands=((.20, .72, .36), (-.06, 1.24, .34)), gk=dict(mouth='smile', eye=.8, brow=.6, col=rgb('FFF08A'), look_=(-.5, .4))); return shot((.05, 1.45, 1.75 - .1 * u), (.06, 1.18, -1), 36, t, COOL, hh=.03)
@cut('x3')
def s_x3(t, u, d): return shoutin('x3', 1.6, .06)(t, u, d)
@cut('x4')
def s_x4(t, u, d): return shoutin('x4', 1.15, -.06)(t, u, d)
@cut('x5')
def s_x5(t, u, d): return shoutin('x5', .7, .05)(t, u, d)
@cut('k9')
def s_outyell(t, u, d): hall(t, shake=.8); you(T(-.10, 0, -1.72) @ RY(math.pi - .25), t, lean=.10, hands=((.42, 1.45, .2), (-.42, 1.45, .2)), yaw=-.7, mouth=yell(t), brow=-.9, eye=1.15, tilt=.05 * math.sin(t * 13)); TNOW[0] = 40.0; gary(T(.70, 0, -1.35) @ RY(2.6), t, .18, mouth='yell', brow=-.8, arms=panic(t)); TNOW[0] = t; return shot((1.75, 1.5, -.35 - .1 * u), (.02, 1.28, -1.85), 38, t, IN, .010, hh=.05)
@cut('k9', "you're")
def s_inhear(t, u, d): bath(1.0); w = A('k9', 'biggest') - .05; bsit(1.0, mouth='flat', brow=.4 if t < w else .9, eye=.95 if t < w else 1.1, look_=(0, 0), nod=0, gk=dict(mouth='flat', eye=.95, brow=.7, col=rgb('FFF08A'), look_=(-.6, .5))); return shot((0, 1.45, 1.7 - .25 * ease(u / d)), (.05, 1.2, -1), 36, t, COOL, hh=.02)
def mirror(t, **k):
    """The mirror fills the picture: he looks at himself."""
    put('box', T(0, 1.6, -.6) @ S(8, 5, .06), rgb('F2F8FA')); [put('box', T(-3 + .5 * i, 1.6, -.565) @ S(.016, 5, .01), rgb('C8DCE6')) for i in range(13)]; [put('box', T(0, .5 * i, -.565) @ S(8, .016, .01), rgb('C8DCE6')) for i in range(8)]; put('soft', T(0, 1.55, -.55) @ S(1.55, 1.55, .06), WOOD); put('box', T(0, 1.55, -.51) @ S(1.35, 1.35, .02), rgb('BFDCEA'), .35); you(T(0, .14, -.36) @ S(.92), t, breath=False, **k)
@cut('k9', 'and', 2)
def s_mirror(t, u, d): mirror(1.0, mouth='flat', brow=.6, eye=.9, look_=(0, 0)); return shot((0, 1.55, 1.9 - .3 * ease(u / d)), (0, 1.52, -.4), 36, t, COOL, hh=.02)
@cut('x6')
def s_iknow(t, u, d): mirror(1.0, mouth=talk('x6', t, 'flat', 'open', 'flat'), brow=.8, eye=.75, look_=(0, -.6 if t > A('x6', 'i') + .1 else 0), nod=.12 * ramp(t, A('x6', 'yeah'), A('x6', 'yeah') + .4)); return shot((0, 1.55, 1.4 - .25 * ease(u / d)), (0, 1.53, -.4), 36, t, COOL, hh=.02)
@cut('k10')
def s_heleaves(t, u, d): hall(t); x = lerp(-.3, 2.6, u / 1.5); you(T(x, 0, -1.0) @ RY(math.pi / 2), t, **fwalk(u * 12), mouth='grit', brow=-.7, lean=.1); TNOW[0] = 48.0; gary(T(x - .55, 0, -.8) @ RY(math.pi / 2), t, .16, brow=-.4, mouth='flat'); TNOW[0] = t; return shot((.6, 1.5, 2.4), (.6, 1.05, -1.2), 38, t, IN, .02 if 0 < t - A('k10', 'slams') < .25 else 0, hh=.05)
@cut('k10', "it's", 1)
def s_over(t, u, d): bath(t); bsit(t, mouth='smile', brow=1.0, by=8, eye=.3, nod=-.10, gk=dict(mouth='smile', brow=1.0, eye=.2, col=rgb('FFF08A'), arms=((1.2, 1.3, .2), (-1.2, 1.3, .2)))); return shot((.35, 1.55, 2.6 - .2 * ease(u / d)), (.35, 1.12, -1), 40, t, dict(COOL, sunc=(.56, .52, .46)), hh=.02)
@cut('k10', 'and', 4)
def s_curtainmoves(t, u, d): w = A('k10', 'curtain') - .1; q = max(0, t - w); bath(1.0); tub_wob(t, w); bsit(1.0, mouth='smile' if t < w + .35 else 'flat', brow=1.0, by=8 if t < w + .35 else 12, eye=.3 if t < w + .35 else 1.2, look_=(1, 0) if t > w + .35 else (0, 0), gk=False); return shot((-.2, 1.55, 2.5 - .2 * ease(u / d)), (.75, 1.2, -.9), 40, t, COOL, hh=.02)
def tub_wob(t, w): 
    """One fold of the curtain bulges, as if somebody turned around behind it."""
    k = math.sin(math.pi * ramp(t, w, w + .7)) + .6 * math.sin(math.pi * ramp(t, w + .8, w + 1.3)); [put('soft', T(TX - .52 - .10 * k, 1.66, z) @ RZ(.03 * k * math.sin(t * 20)) @ S(.05, 2.38, .17), rgb('FF9AB0') if i % 2 else rgb('FFD0DA')) for i, z in enumerate((.10, .25, .40, .55))]
def crew(t, n=19, eye=.85, brow=.7, mouth='flat', umbs=0.0, garys=False, look_=(0, 0), first=None):
    """All the others, in the tub. The first one stands nearest to us."""
    P = [(TX + (-.24, .24)[i % 2] + .03 * math.sin(i * 3), .58 - .2 * (i // 2) - .10 * (i % 2)) for i in range(n)]
    for i, (x, z) in reversed(list(enumerate(P))):
        k = dict(mouth=mouth, eye=eye, brow=brow, look_=look_); k.update(first or {}) if i == 0 else None; up = (.56 + .05 * math.sin(i * 2.3)) if i % 2 == 0 else 1.0 + .05 * math.sin(i * 1.7); M = T(x, up, z) @ RY(-math.pi / 2 + .30 * (z < 0) + .1 * math.sin(i * 2)); you(M, 1.0 + i * .37, tilt=.06 * math.sin(i * 1.9), hands=((.10, .82, .22), (-.16, 1.02, .24)), breath=False, **k)
        if i % 3 != 1 and umbs > .02: umb(M @ T(-.16, 1.02, .24) @ RX(-.15) @ S(1, 1, 1), (RED, rgb('4F9BE8'), GOLD, rgb('4DB356'), rgb('F08AC0'))[i % 5], umbs * .62) 
        elif i % 3 != 1: put('cone', M @ T(-.18, .92, .27) @ RX(math.pi) @ S(.05, .62, .05), (RED, rgb('4F9BE8'), GOLD, rgb('4DB356'), rgb('F08AC0'))[i % 5]); put('cyl', M @ T(-.18, 1.26, .27) @ S(.012, .12, .012), INK)
@cut('w1', -.40)
def s_dude(t, u, d): k = ease(ramp(u, .05, .30)); bath(1.0, curtain=1 - .0, open_=0) if k <= 0 else bath(1.0, curtain=1 - .28 * k); you(T(TX - .1, .56, .52) @ RY(-1.35), 1.0, mouth=talk('w1', t, 'flat', 'open', 'flat'), eye=.62, brow=.3, hands=((.10, .82, .22), (-.16, 1.02, .24)), look_=(-.0, 0)); put('cone', T(TX - .42, 1.48, .62) @ RX(math.pi) @ S(.05, .62, .05), RED); put('cyl', T(TX - .42, 1.82, .62) @ S(.012, .12, .012), INK); s = .40; gary(T(TX - .25, 1.12 - 1.5 * (1 - back(ramp(u, .55, .85))), 1.14) @ RY(-1.3), 1.0, .24, col=rgb('FF4A3A'), legs=False, mouth='grit', brow=1.0, eye=1.2, sweat=True); return shot((-.15, 1.85, 1.55), (TX - .2, 1.60, .66), 40, t, TUBL, hh=.02)
@cut('k11')
def s_facetoface(t, u, d): bath(1.0, curtain=.72); you(T(TX - .1, .56, .52) @ RY(-1.35), 1.0, mouth='flat', eye=.62, brow=.3, hands=((.10, .82, .22), (-.16, 1.02, .24))); put('cone', T(TX - .42, 1.48, .62) @ RX(math.pi) @ S(.05, .62, .05), RED); bsit(1.0, mouth='open', brow=1.0, by=12, eye=1.25, yaw=.9, gk=False); return shot((-1.0, 1.7, 2.4), (.95, 1.35, -.3), 42, t, COOL, hh=.02)
@cut('k11', 'and', 1)
def s_theres(t, u, d): w = A('k11', "there's") - .1; k = ease(ramp(t, w, w + .35)); bath(1.0, curtain=lerp(.72, .45, k)); crew(t, n=4, eye=.8); return shot((.05, 1.95, 1.2), (TX, 1.75, .1), 42, t, TUBL, hh=.02)
@cut('k11', 'there', 1)
def s_nineteen(t, u, d): k = ease(ramp(u, .05, .5)); bath(1.0, curtain=lerp(.45, .0, k)); crew(t, eye=.85); return shot((lerp(-.3, -1.35, k), 2.15, lerp(1.0, .45, k)), (TX - .1, 1.75, -.32), 48, t, TUBL, .006 * (u < .5), hh=.02)
@cut('k11', 'and', 2)
def s_brought(t, u, d): w = A('k11', 'umbrella') - .25; k = back(ramp(t, w, w + .22)); bath(1.0, curtain=0); crew(t, eye=.85, umbs=k); return shot((-1.45, 2.15, .45), (TX - .1, 1.85, -.32), 50, t, TUBL, .008 * (0 < t - w < .3), hh=.02)
@cut('k11', "it", 1)
def s_didnthelp(t, u, d): bath(1.0, curtain=0); crew(t, eye=.6, mouth='sad', brow=1.0, umbs=1, look_=(0, .4)); [put('ball2', T(TX - .5 + .8 * ((i * .37) % 1), 2.3 - 1.4 * ((t * .8 + i * .29) % 1), .75 - 1.9 * ((i * .61) % 1)) @ S(.02, .034, .02), WAT, .4) for i in range(26)]; return shot((-.55, 2.1, .75), (TX - .1, 1.95, .0), 44, t, TUBL, hh=.02)
@cut('g13')
def s_garys(t, u, d):
    """Nineteen of them."""
    rays('8A1F2A', 'FF5A3A', t); [gary(T(-2.55 + .85 * (i % 7) + (.42 if (i // 7) % 2 else 0), .0 + .82 * (i // 7), -.3 - .35 * (i // 7)), t + i * .3, .36, col=mix(rgb('FF4A3A'), rgb('FF8A2A'), (i * 3 % 5) / 5), mouth=talk('g13', t + .04 * (i % 3), 'yell'), brow=-.8, eye=1.25, arms=panic(t + i), legs=i < 7) for i in range(19)]; return shot((0, 1.5, punch(u, 5.2, 4.3)), (0, 1.25, -.4), 40, t, RAY, .03, hh=0)
@cut('x7')
def s_lastdoor(t, u, d):
    """The same picture as after the first line. Then somebody with a mug comes around the corner."""
    hall(t, shake=1 if u < .8 else 0); q = .25 * math.sin(t * 3.1); [put('box', T(q + s * .10, .028, -2.355) @ S(.09, .045, .012), INK) for s in (1, -1)]; w = A('x7', end=True) + .25; k = ramp(t, w, w + 1.0)
    if k > 0: M = T(lerp(-2.9, -1.15, k), 0, -1.0) @ RY(1.0); TNOW[0] = 1.0; you(M, t, **{**fwalk(u * 7, .16, .06), **dict(hands=((.27, .82, .06), (-.10, 1.12, .34)))}, mouth='smile', eye=.8, brow=.2, by=4); mug(T(*at(M, (-.10, 1.18, .40))), GOLD); TNOW[0] = t
    return shot((0, 1.45, lerp(1.4, 2.1, ease(u / d))), (0, 1.22, -2.0), 38, t, IN, .010 if u < .8 else 0, hh=.05)
