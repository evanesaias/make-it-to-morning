"""GG140, The Water Bottle (Evan's script): everybody on the plane thinks the worst. The cap is stuck. python3 gg140.py sheet"""
from gg_genius import *
import script_gg140 as SC
L, TOTAL, w = begin('gg140', SC, dict(a1=.02), {'BLANKET.', 'HARDER,', 'FUCK', 'BITCH.', 'STUCK.', 'SECURITY', 'WET', 'PANTS,', 'OKAY.'})
CAB = dict(sun=(.55, .22, .80), sunc=(.44, .40, .34), ambs=(.78, .76, .78), ambg=(.50, .46, .48), fogd=0); GX, GZ = -.22, 0.0
CREW = dict(skin='8A5638', hair='1D1512', top='2A8A8A', legs='2A8A8A', style='bun', skirt=True, shoe='1D1B2A'); NEXT = dict(skin='F4C6A0', hair='C9CCD6', top='C9853A', legs='5A5E72', style='bald', stache=True)
def seatb(M, c='4A3A8A'): c = rgb(c); put('soft', M @ T(0, .38, .04) @ S(.60, .16, .56), c); put('soft', M @ T(0, .92, -.26) @ RX(-.05) @ S(.58, 1.10, .15), c); put('soft', M @ T(0, 1.36, -.19) @ S(.40, .24, .06), WHITE); [put('soft', M @ T(s_ * .33, .60, .06) @ S(.07, .06, .48), INK) for s_ in (1, -1)]; put('box', M @ T(0, .16, 0) @ S(.12, .32, .30), METAL)
def cabin(t, a=0.0, look_at=None, up=False, skip=()):
    """Looking down the aisle. a: how much it shakes; look_at: everybody behind him stares."""
    q = a * math.sin(t * 31); put('box', T(0, -.05, -4) @ S(8, .1, 16), rgb('5A6080')); put('box', T(.42, .003, -4) @ S(.52, .02, 16), rgb('7A84A8')); put('box', T(0, 2.75, -4) @ S(5, .08, 16), rgb('EDEAE2')); put('box', T(.42, 2.70, -4) @ S(.40, .03, 16), rgb('FFF6D8'), 1.0); put('box', T(0, 1.4, -8.2) @ S(6, 3, .1), rgb('D8D4CA')); put('box', T(.42, 1.05, -8.1) @ S(.75, 2.1, .06), rgb('8A93A8'))
    for s_, x in ((-1, -1.62), (1, 2.46)):
        put('box', T(x, 1.4, -4) @ S(.10, 2.8, 16), rgb('EDEAE2')); [put('soft', T(x - s_ * .06, 1.48, .1 - 1.1 * i) @ S(.04, .44, .32), rgb('5A6A9A'), .25) for i in range(7)]
        for i in range(6): put('soft', T(x - s_ * .36, 2.32 + .02 * q, -.1 - 1.3 * i) @ RZ(s_ * .10) @ S(.66, .46, 1.26), rgb('C8C4BA')); put('soft', T(x - s_ * .66, 2.16, -.1 - 1.3 * i) @ S(.05, .05, .30), METAL)
    P = [p for p in CROWD]; n = 0
    for r in range(5):
        for x in (-.88, GX, 1.06, 1.74):
            z = GZ - 1.08 * r
            if r == 0 and x in (1.06, 1.74): z += .02
            seatb(T(x, 0, z)); n += 1
            if r == 0 and x in (-.88, GX): continue
            if (r, round(x, 2)) in skip: continue
            j = .02 * a * 10 * math.sin(t * 27 + n * 2); k = dict(mouth='flat', eye=.8, brow=0, hands=((.16, .70, .32), (-.16, .70, .32)))
            if look_at is not None: k.update(eye=1.25, brow=.7, mouth='open' if n % 3 == 0 else 'flat', yaw=clamp((GX - x) * .55, -.9, .9), look_=(clamp((GX - x), -1, 1), -.3), nod=-.05)
            seat(T(x, (.16 if up else 0) + j, z), person, t + n, **{**P[(n * 5 + r) % 9], **k})
BL, BLW = rgb('E0563F'), rgb('FFF1D8'); PATH = np.array([(.98, .13), (.90, .22), (.80, .30), (.72, .42), (.68, .56), (.64, .70), (.50, .80), (.30, .84), (.12, .87)])
def blanket(t, I=.5, M=None, fly=0.0):
    """One piece of cloth over chest, lap and knees. Two fists wrestle under it. I: how hard."""
    n, m = 22, 16; b = np.linspace(0, 1, n + 1); a = np.linspace(-1, 1, m + 1); s_ = np.linspace(0, 1, len(PATH)); py, pz = np.interp(b, s_, PATH[:, 0]), np.interp(b, s_, PATH[:, 1]); A_, B_ = np.meshgrid(a, b); Y = np.repeat(py[:, None], m + 1, 1); Z = np.repeat(pz[:, None], m + 1, 1); X = A_ * (.40 + .05 * B_)
    d = np.abs(A_) ** 3.2; Y -= .13 * d * (1 - B_ * .5); Z -= .20 * d * (1 - B_) ** .5; r = 7 + 9 * I; f = t * r * 1.0
    for k in (1, -1):
        ca = k * .30 + .10 * I * math.sin(f + k); cb = .15 + .05 * math.sin(f * 1.31 + 2 * k); h = (.10 + .11 * I) * (.50 + .50 * math.sin(f * 1.0 + (0 if k > 0 else math.pi))) * (1 - fly); g = h * np.exp(-((A_ - ca) / .20) ** 2 - ((B_ - cb) / .13) ** 2); Y += g * 1.05; Z += g * .55
    w_ = .012 * (1 + 1.6 * I) * np.sin(A_ * 9 + B_ * 14 + f * .9) * (.3 + B_); Y += w_ * (1 - B_ * .5); Z += w_; 
    if fly: Y += fly * (.25 * np.sin(A_ * 5 + t * 14) * B_ + .3 * B_); Z += fly * .15 * np.sin(B_ * 9 + t * 11)
    V = np.stack([X, Y, Z], -1); bands = dict(blr=[], blw=[])
    for i in range(n):
        key = 'blw' if i in (0, 1, 15, 16) else 'blr'
        for j in range(m): p, q, r_, s2 = V[i, j], V[i, j + 1], V[i + 1, j + 1], V[i + 1, j]; bands[key] += [p, q, r_, p, r_, s2]
    M = T(GX, .0, GZ) if M is None else M
    for key, col in (('blr', BL), ('blw', BLW)):
        for k in [k for k in K.tex if isinstance(k, tuple) and k and k[0] == key and len(k) == 2 and isinstance(k[1], int)]: b_, va = K.tex.pop(k); va.release(); b_.release()
        PRIMS[key] = np.array(bands[key], 'f4'); put(key, M, col)
def pbottle(M, s=1.0, cap=True, tilt_=0):
    M = M @ S(s); c = rgb('9ADCF6'); put('cyl20', M @ T(0, .13, 0) @ S(.060, .26, .060), c, .25); put('cone20', M @ T(0, .295, 0) @ S(.060, .08, .060), c, .25); put('cyl20', M @ T(0, .32, 0) @ S(.026, .05, .026), c, .2); put('cyl20', M @ T(0, .13, 0) @ S(.062, .11, .062), rgb('2F6FC0')); K.pic('wlab', lambda c_: ctext(c_, 'WATER', 128, 80, 74, WHITE), M @ T(0, .13, .064) @ S(.115, .10, 1), 256, 128, .3); cap and put('cyl20', M @ T(0, .358, 0) @ S(.036, .045, .036), WHITE)
def gr(t, I=.5, x=0.0, **k):
    """Greg in his seat, his shoulders at work, hands under the blanket."""
    r = 7 + 9 * I; q = math.sin(t * r); return seat(T(GX + x + .010 * I * q, .012 * I * abs(q), GZ), you, t, **{**dict(y=.52, tilt=.05 * I * q, hands=((.10 + .02 * q, .66 + .04 * I * q, .20), (-.10 + .02 * q, .66 - .04 * I * q, .20)), lean=.03 * I * math.sin(t * r * .5), mouth='grit', eye=1.0, brow=-.5, breath=False), **k})
def nb(t, **k): return seat(T(-.88, 0, GZ), person, t, **{**NEXT, **dict(mouth='flat', eye=.8, hands=((.14, .72, .32), (-.14, .72, .32))), **k})
def crew(t, x=.50, z=.30, **k): return person(T(x, 0, z) @ RY(k.pop('ry', -1.0)), t, **{**CREW, **k})
def neck(M): put('ball', M @ T(0, 1.24, .13) @ S(.07, .05, .04), GOLD)
SH = lambda t, a: dict(a=a)
# ---------- shots ----------
def s_open(t, u, d): cabin(t, .06); nb(t, eye=.5, mouth='flat'); gr(t, .75, sweat=True); blanket(t, .75); return shot((.02, 1.62, 2.55 - .15 * u), (-.26, 1.06, 0), 38, t, CAB, .016, hh=.2)
def sky(t, dark=0.0):
    for i in range(9): z = -30 + ((i * 7.7 + t * 34) % 46); cloud((-7, 6, -9, 9, 0, -5, 7, 3, -3)[i], (-3, -4, 4, 6, -7, 8, 1, -6, 7)[i], z, 1.0)
STORM = dict(sun=(.3, .8, .6), sunc=(.42, .42, .50), ambs=(.40, .42, .54), ambg=(.28, .28, .38), low=rgb('7A86A8'), high=rgb('2A3358'), fogd=.004)
def s_plane(t, u, d): sky(t); a = 1.0; plane(T(.35 * math.sin(t * 13), .5 * math.sin(t * 9), -4.5) @ RY(.62) @ RZ(.30 * math.sin(t * 11)) @ RX(.16 * math.sin(t * 8)) @ S(.62)); return shot((0, .6, 5.2), (0, .1, -4.5), 42, t, STORM, .05, hh=.4)
def s_move(t, u, d): cabin(t, .05); nb(t, eye=.6); gr(t, .6, eye=.9, brow=-.7, look_=(0, -.6), nod=.10); blanket(t, .7); return shot((-.10, 1.56, lerp(2.7, 2.15, ease(u / d))), (GX, 1.06, .1), 38, t, CAB, .012, hh=.15)
def s_ask(t, u, d): cabin(t, .03); nb(t, eye=.6, yaw=.2); gr(t, .45, mouth='smile', eye=1.2, brow=.7, yaw=.55, look_=(.8, .4), nod=-.08); blanket(t, .5); k = ease(u / .7); H_ = crew(t, .52, lerp(-1.3, .10, k), ry=-.55 if k > .9 else .1, feet=FEET(t * 9) if k < .95 else ((.11, 0, 0), (-.11, 0, 0)), mouth=say(t, 'open', 'smile', 13) if u > d * .45 else 'smile', eye=1.0, brow=.5, lean=.12 * k, nod=.12, hands=((.20, 1.02, .30), (-.20, 1.02, .30))); return shot((.10, 1.72, 3.1 - .1 * u), (.02, 1.14, 0), 38, t, CAB, .006, hh=.2)
def s_stretch(t, u, d): cabin(t, .03); nb(t, eye=.9, yaw=.35, look_=(.8, 0)); gr(t, .6, mouth='grin' if math.sin(t * 15) > -.1 else 'grit', eye=1.25, brow=.9, by=6, sweat=True, yaw=.25, look_=(.7, .1)); blanket(t, .6); return shot((-.02, 1.62, 2.3 - .12 * u), (GX, 1.14, .05), 36, t, CAB, .006, hh=.15)
def s_should(t, u, d): cabin(t, .03, skip=()); nb(t, eye=1.15, yaw=.5, look_=(.9, 0), brow=.4); gr(t, .85, mouth='grit', eye=.7, brow=-.8, by=0, sweat=True, look_=(-.8, 0)); blanket(t, .85); return shot((.0, 1.46, 2.2 - .15 * u), (GX, 1.06, .05), 36, t, CAB, .010, hh=.1)
def s_worse(t, u, d):
    """Everything that was not tied down."""
    cabin(t, .16); nb(t, eye=1.25, mouth='yell', brow=1.0, hands=((.40, 1.35, .1), (-.40, 1.35, .1))); gr(t, .9, mouth='grit', brow=-.9, sweat=True); blanket(t, .9); [suitcase(T(1.7 - 2.9 * ((u * 1.1 + q) % 1), 1.0 + 1.0 * math.sin(((u * 1.1 + q) % 1) * 3), .3 + .2 * i) @ RZ(5 * u + i * 2) @ S(.55), rgb(c)) for i, (q, c) in enumerate(((0, '4F6FD0'), (.35, 'F0A030'), (.7, '3F8A5A')))]; cat(T(-.9 + 1.5 * u, 1.65 + .2 * math.sin(u * 5), .5) @ RZ(-2.5 * u) @ S(.8), t, eye=1.0); [cupr(T(.3 + .5 * math.sin(i * 2.6), 1.5 + .5 * math.sin(u * 6 + i), .4) @ RZ(u * 8 + i), .7) for i in range(4)]; return shot((.05 + .10 * math.sin(t * 21), 1.60, 2.9), (-.10, 1.12, 0), 40, t, CAB, .05, roll=.10 * math.sin(t * 9), hh=.2)
def s_harder(t, u, d): cabin(t, .06); nb(t, eye=.9); gr(t, 1.0, mouth='grit' if math.sin(t * 7) > -.4 else 'yell', eye=.85, brow=-1.0, sweat=True, nod=.05); blanket(t, 1.15); return shot((-.12, 1.52, lerp(2.5, 1.95, ease(u / d))), (GX, 1.08, .1), 38, t, CAB, .020, hh=.1)
def s_look(t, u, d): cabin(t, .03); k = ease(ramp(u, .15, .55)); nb(1.0, eye=1.28, brow=lerp(0, 1.1, k), by=8 * k, yaw=.95 * k, nod=.25 * k, look_=(.7 * k, -.8 * k), mouth='flat' if u < .8 else 'open', breath=False); gr(t, 1.0, mouth='grit', eye=.8, brow=-1.0, sweat=True); blanket(t, 1.0); return shot((-.45, 1.60, 2.55 - .2 * u), (-.50, 1.12, .05), 38, t, CAB, .008, hh=.1)
def s_wtf(t, u, d): rays('8A5A1F', 'F0B050', t); person(T(0, 0, -.25), t, **{**NEXT, **dict(mouth=say(t), eye=1.28, brow=.8, by=12, hands=((.44, 1.30, .22), (-.44, 1.30, .22)), tilt=.08 * math.sin(t * 9))}); return shot((0, 1.60, punch(u, 2.5, 1.75)), (0, 1.44, -.25), 36, t, RAY, .010, hh=0)
def s_mind(t, u, d): cabin(t, .04); nb(1.0, eye=1.28, brow=1.0, by=8, yaw=.7, look_=(.8, -.2), lean=-.10); gr(t, .9, mouth=say(t), eye=1.15, brow=-1.0, yaw=-.62, look_=(-.7, 0), sweat=True); blanket(t, .95); return shot((-.36, 1.58, punch(u, 2.3, 1.85)), (-.46, 1.14, .05), 38, t, CAB, .014, hh=.1)
def beltsign(c, on):
    c.set_source_rgb(*rgb('141826')); c.paint(); col = rgb('FFB43A') if on else rgb('343A4E'); c.set_source_rgb(*col); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.arc(170, 100, 40, 0, 7); c.fill(); c.move_to(170, 170); c.line_to(170, 300); c.line_to(300, 300); c.line_to(300, 390); c.stroke(); c.move_to(110, 280); c.line_to(240, 210); c.stroke(); ctext(c, 'BUCKLE UP', 640, 190, 116, col); ctext(c, 'YES, YOU TOO, GREG', 640, 310, 66, col)
def s_belt(t, u, d): put('box', T(0, 1.5, -.3) @ S(6, 6, .1), rgb('EDEAE2')); put('soft', T(0, 1.45, 0) @ S(1.34, .62, .12), rgb('C8C4BA')); on = u > .22 and not .38 < u < .46; K.pic(('belt', on), lambda c: beltsign(c, on), T(0, 1.45, .064) @ S(1.24, .52, 1), 960, 420, 1.0); return shot((0, 1.45, 2.55 - .2 * u), (0, 1.36, 0), 38, t, CAB, .016, hh=.2)
def s_all(t, u, d): cabin(1.0, 0, GX, True); nb(1.0, eye=1.28, brow=1.0, by=8, yaw=.9, look_=(.8, -.5), mouth='open'); gr(t, 1.0, mouth='grit', eye=.7, brow=-1.0, sweat=True, look_=(0, -.6)); blanket(t, 1.1); return shot((.25, 1.85, 3.1 - .2 * u), (.05, 1.16, -.2), 40, t, CAB, .008, hh=.15)
def s_stop(t, u, d): cabin(1.0, 0, GX, True); nb(1.0, eye=1.28, brow=1.0, by=8, yaw=.8, look_=(.8, -.4)); I = 1.0 if u < d * .62 else .15; gr(t, I, mouth='grit' if u < d * .62 else 'wobble', eye=1.25, brow=.8, yaw=.5, look_=(.8, .5), sweat=True); blanket(t, I); q = u > d * .55; crew(t, .54, .14, ry=-.75, mouth='yell' if q else 'flat', eye=1.15, brow=-1.0, lean=.08, hands=((.12, .85, .20), (-.12, 1.42 if q else 1.0, .50 if q else .24))); q and palm(T(0, 0, 0), (.24, 1.40, .52), rgb('8A5638')); return shot((.12, 1.74, 3.0 - .15 * u), (.05, 1.16, 0), 38, t, CAB, hh=.2)
def s_pull(t, u, d): cabin(1.0, 0, GX, True); nb(1.0, eye=1.28, brow=1.0, by=8, yaw=.8, look_=(.8, -.4), mouth='open'); k = ramp(u, .30, d); H_ = gr(1.0, .0, mouth='open', eye=1.28, brow=1.0, by=10, yaw=.2, hands=((.09, .84, .34), (-.09, .74, .34))); crew(t, .56, .14, ry=-.75, mouth='grit', eye=1.1, brow=-.9, lean=.05 - .15 * k, hands=((.30, 1.0 + .5 * k, .30), (-.05, 1.0 + .7 * k, .42 - .1 * k))); blanket(t, 0.0, T(GX + .75 * k, .55 * k, .10 * k) @ RZ(-.7 * k), k); return shot((.10, 1.70, 3.0), (.05, 1.18, 0), 38, t, CAB, .010, hh=.15)
WC = lambda: w('w2', 'cap') - L['w2'].t0 + .55
def s_bottle(t, u, d):
    """That's it. That's what it was."""
    rays('1F6F8A', '7FE0F0', t); f = 0; k = back(ramp(u, .02, .2)); q = math.sin(t * 24); you(T(0, 0, -.35), t, mouth='grit', eye=1.0, brow=-1.0, sweat=True, tilt=.05 * q, hands=((.07, 1.36 + .01 * q, .42), (-.07, 1.06, .42)), breath=False); pbottle(T(0, 1.00, .10) @ RY(.35 * q) @ S(max(.02, k)), 1.18); return shot((0, 1.55, punch(u, 2.7, 2.1)), (0, 1.32, -.2), 36, t, RAY, .008, hh=0)
def s_pop(t, u, d):
    """The cap gives up."""
    cabin(1.0, 0, GX, True); f = d - .75; nb(1.0, eye=1.28 if u > f else .7, brow=1.0, yaw=.8, look_=(.8, -.4), mouth='open' if u > f else 'flat'); q = math.sin(t * 26) * (u < f); v = u - f; seat(T(GX, 0, GZ), you, 1.0 if u > f else t, y=.52, mouth='grit' if u < f else 'yell', eye=.9 if u < f else 1.28, brow=-1.0 if u < f else 1.0, by=0 if u < f else 10, sweat=u < f, tilt=.05 * q, breath=False, hands=((.06, 1.10, .40), (-.06, .86, .40)) if u < f else ((.34, 1.38, .20), (-.06, .86, .40))); pbottle(T(GX, .80, .42) @ RY(.4 * q) @ RZ(0 if u < f else .25), 1.0, u < f)
    if u > f: put('cyl20', T(GX + .1 + .9 * v, 1.2 + 2.6 * v, .45) @ RZ(v * 20) @ S(.036, .045, .036), WHITE); [put('ball', T(GX + .30 * math.sin(i * 2.4) * v * 2.4, 1.16 + 2.9 * v * (.35 + .65 * ((i * 7 % 10) / 10)) - 3.8 * v * v, .44 + .28 * math.cos(i * 1.7) * v * 2) @ S(.030 * (.6 + .4 * math.sin(i))), rgb('7FD6FF'), .6) for i in range(46)]
    return shot((0, 1.56, 2.35), (-.16, 1.04, 0), 38, t, CAB, .03 * math.exp(-max(0, v) * 5) * (u > f), hh=.1)
GUARDS = lambda t, x=(-.45, .45), **k: [guard(T(x[i], 0, -.9), t, i, **k) for i in (0, 1)]
def gate(): room(rgb('B8C2D6'), rgb('8A93A8'), -2.4); put('box', T(0, 1.6, -2.32) @ S(2.6, 1.6, .05), rgb('BFE6FA'), .6); board(T(0, 2.62, -2.2), 'ARRIVALS', 1.5, .32, '27335C', 'FFD23F', .8)
def s_land(t, u, d): lawn(); put('box', T(0, .01, -10) @ S(7, .02, 70), rgb('5A6072')); [put('box', T(0, .03, -2 - 4 * i) @ S(.24, .02, 2), WHITE) for i in range(10)]; k = u / d; plane(T(0, 1.15 + 1.6 * (1 - ramp(u, 0, .35)) ** 2, lerp(-26, -9, k)) @ RX(-.05 * (1 - k))); cloud(-6, 9, -34); cloud(6, 12, -38, 1.2); return shot((1.6, 1.5, 4.0), (0, 1.5, -10), 40, t, DAY, .02 * (u > .3), hh=.3)
def s_gate(t, u, d): gate(); GUARDS(t, mouth='flat', hands=((.10, 1.02, .24), (-.10, 1.00, .26))); put('soft', T(0, .5, -.35) @ S(.01), INK); return shot((0, 1.50, 3.3 - .25 * u), (0, 1.36, -.9), 38, t, HOME, hh=.2)
def wet(M): [put('soft', M @ T(x, y, .222) @ S(a, b, .02), rgb('4AA88C')) for x, y, a, b in ((0, .62, .26, .30), (.06, .48, .18, .20), (-.07, .50, .16, .16))]; [put('ball', M @ T(x, .34, .24) @ S(.018, .03, .018), rgb('7FD6FF'), .5) for x in (-.08, .02, .10)]
def s_walk(t, u, d): gate(); GUARDS(t, (-.72, .72), mouth='flat', yaw=.0); M = T(0, 0, lerp(-1.3, -.35, ease(u / d))); q = .04 * math.sin(t * 13); you(M, t, feet=FEET(t * 7, .14, .06), mouth='flat', eye=.8, brow=-.5, hands=((.13, .74 + q, .28), (-.13, .74 - q, .28)), look_=(0, -.7), nod=.14, tilt=.05 * math.sin(t * 7)); wet(M); return shot((0, 1.45, 2.9), (0, 1.10, -.7), 38, t, HOME, hh=.2)
def s_blame(t, u, d): gate(); GUARDS(t, (-.50, .50), mouth='flat', hands=((.14, 1.10, .24), (-.14, 1.10, .24))); M = T(0, 0, -.1); a = .08 * math.sin(t * 17); you(M, t, mouth='yell', eye=1.25, brow=-.8, by=6, hands=((.42, 1.50 + a, .25), (-.42, 1.50 - a, .25)), tilt=a * .5); wet(M); return shot((0, 1.52, punch(u, 2.8, 2.35)), (0, 1.26, -.2), 38, t, HOME, .012, hh=.1)
def s_last(t, u, d):
    """The one thing he did wrong."""
    gate(); board(T(.30, 1.16, -.28) @ RZ(-.05) @ RY(-.1), ('NO LIQUIDS', 'ON THE PLANE'), .84, .42, 'D8362F', 'FBF7EE', .5); guard(T(.42, 0, -.75) @ RY(-.35), t, 0, mouth='flat', eye=.6, hands=((.26, 1.10, .36), (-.22, 1.12, .40))); k = u > .75; you(T(-.36, 0, -.5) @ RY(.25), t, mouth='smile' if not k else 'wobble', eye=.9 if not k else 1.28, brow=.2 if not k else 1.0, by=0 if not k else 8, look_=(0, 0) if not k else (.9, -.4), hands=((.20, 1.22, .28), (-.30, .78, .06))); pbottle(T(-.36, 1.12, -.10) @ RZ(.08), .8, False); wet(T(-.36, 0, -.5) @ RY(.25)); return shot((0, 1.60, 3.1 - .15 * u), (.02, 1.34, -.6), 38, t, HOME, hh=.2)
wide_('s_open s_ask s_worse s_all s_stop s_pull', 1.40); wide_('s_pop s_look s_mind s_gate s_last', 1.30); wide_('s_belt', 1.5); wide_('s_move s_stretch s_should s_harder', 1.12); wide_('s_walk', 1.2); wide_('s_blame', 1.35)
o = lambda k: L[k].t0 - .04
rows = [(0, s_open), (o('a2') + .1, s_plane), (w('a2', 'he', 1) - .06, s_move), (o('b1'), s_ask), (o('b2'), s_stretch), (o('b3'), s_should), (o('c1'), s_worse), (o('c2'), s_harder), (w('c2', 'and') - .04, s_look), (o('d1') + .9, s_wtf), (o('d2'), s_mind), (o('e1'), s_belt), (w('e1', 'he', 1) - .06, s_all), (o('e2'), s_stop), (o('w1'), s_pull), (o('w2'), s_bottle), (w('w2', 'the') - .05, s_pop), (o('f1'), s_land), (w('f1', 'security') - .05, s_gate), (o('f2'), s_walk), (w('f2', 'and') - .04, s_blame), (o('z'), s_last)]
shots_('gg140', rows, TOTAL)
if __name__ == '__main__': main('gg140')
