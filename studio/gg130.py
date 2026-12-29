"""GG130, The Beard (Evan's script): three hairs, and what they cost. python3 gg130.py sheet"""
from gg_money import *
import script_gg130 as SC
L, TOTAL, w = start('gg130', SC, dict(jaw=.12, jaw2=.12, oil=.15, ex2=.45, half=.95, slide=1.35, glue2=.65, bar=.06, bar2=.65, book=.15, end=1.70), dict(jaw=.10), {'WEAK,', 'BEARD.', 'BEARD', 'ZERO', 'HALF', 'SWEAT.', 'INDUSTRIAL', 'KISSING', 'CLEAN-SHAVEN', 'MONTHLY'})
HOME = dict(sun=(.35, .70, .85), sunc=(.52, .46, .38), ambs=(.66, .62, .62), ambg=(.46, .40, .40), fogd=0); BARL = dict(sun=(.25, .70, .85), sunc=(.50, .36, .26), ambs=(.56, .48, .54), ambg=(.40, .32, .38), fogd=0)
BH = rgb('5A2A18')
def few(H_, n=3, t=0, l=.13):
    """What he calls a beard."""
    for i in range(n): x = -.07 + .07 * i; a = .25 * math.sin(t * 5 + i * 2); p = (x, -.215, .13); put('cyl', H_ @ along(p, (x + a * .25 + (i - 1) * .03, -.215 - l, .17 + .01 * i), .0065), BH)
def bush_(H_, s=1.0, col=BH, dy=0.0, mouth=True, swing=0.0):
    """A full beard on the front of a head; s: how much of it."""
    B = H_ @ T(0, dy, 0) @ RZ(swing)
    for i in range(9): a = math.pi * (1.04 + .92 * i / 8); put('rock', B @ T(.205 * math.cos(a), -.045 + .20 * math.sin(a), .07 + .06 * abs(math.sin(a))) @ RY(i * 1.7) @ S(.085 * (.75 + .25 * s)), col)
    n = int(3 + 9 * s)
    for i in range(n): x = .13 * math.sin(i * 2.3) * (1 - .4 * i / n); y = -.20 - .30 * s * i / n; put('rock', B @ T(x, y, .14 - .04 * i / n) @ RY(i * 2.1) @ S(.105 - .04 * i / n), mix(col, WHITE, .05 * (i % 3)))
    [put('soft', B @ T(q * .062, -.082, .225) @ RZ(-q * .28) @ S(.145, .058, .05), mix(col, WHITE, .06)) for q in (1, -1)]
def tuft(H_, x, y, col=BH, s=1.0): z = .235 * math.sqrt(max(.05, 1 - (x / .24) ** 2 - (y / .26) ** 2)); [put('cyl', H_ @ along((x, y, z), (x * 1.18 + .018 * (j - 1), y - .018 + .012 * (j % 2), z + .055 * s), .008), col) for j in range(3)]
SPOTS = [(-.16, -.03), (-.13, -.09), (-.17, -.11), (.16, -.03), (.13, -.09), (.17, -.11), (-.10, -.15), (.10, -.15), (-.19, -.06), (.19, -.06), (0, -.20), (-.06, -.19), (.06, -.19)]
def bath(): room(rgb('BFE3E6'), rgb('D8DDE2'), -1.7); tiles('BFE3E6', 'E6F5F5', -1.6); put('soft', T(0, 1.95, -1.54) @ S(1.25, 1.35, .05), GOLD); put('soft', T(0, 1.95, -1.51) @ S(1.13, 1.23, .04), rgb('DDF0F8'), .25)
def oilb(M, s=1.0): M = M @ S(s); put('soft', M @ S(.20, .30, .14), rgb('B8701E')); put('cyl', M @ T(0, .19, 0) @ S(.045, .10, .045), INK); put('soft', M @ T(0, 0, .072) @ S(.17, .15, .01), rgb('FFF1C8')); K.pic('oil', lambda c: (ctext(c, 'BEARD', 128, 90, 78, INK), ctext(c, 'OIL', 128, 170, 84, RED)), M @ T(0, 0, .080) @ S(.16, .14, 1), 256, 224)
def comb(M): put('soft', M @ S(.50, .07, .03), rgb('F2C14E')); [put('box', M @ T(-.21 + .06 * i, -.09, 0) @ S(.022, .13, .02), rgb('F2C14E')) for i in range(8)]
# ---------- shots ----------
def s_open(t, u, d):
    """Frame 1: three hairs in the wind of a hair dryer, and a comb for a horse."""
    bath(); H_ = you(T(0, 0, -.35), t, mouth='grit', eye=1.15, brow=-.5, nod=-.16, hands=((.40, 1.12, .30), (-.40, 1.30, .22))); few(H_, 3, t * 3, .19); comb(T(.24, 1.14 + .05 * math.sin(t * 9), .06) @ RZ(.12)); D = T(-.44, 1.32, -.02) @ RY(1.2); put('cyl20', D @ RX(math.pi / 2) @ S(.075, .26, .075), RED); put('soft', D @ T(0, -.12, -.06) @ S(.05, .20, .07), INK); [put('ball', T(-.36 + .5 * ((t * 2.4 + i / 6) % 1), 1.26 + .03 * math.sin(i * 5), .04) @ S(.05, .008, .008), WHITE, .8) for i in range(6)]; return shot((0, 1.45, 1.75 - .30 * ease(u / d)), (0, 1.34, -.35), 37, t, HOME, .004, hh=.1)
def s_grow(t, u, d): put('box', T(0, 1.4, -1) @ S(9, 9, .1), rgb('F2EDE0')); H_ = head_big(t); k = back(ramp(u, .15, .5)); few(H_, 3, 0, .03 + .16 * k); [put('rock', at(H_, (0, 0, 0)) and T(.42 * q, 1.20 + .1 * q * q, .1) @ RZ(t * 3) @ S(.045 * k + .001), GOLD, 1) for q in (-1, 1)]; return shot((0, 1.30, 1.45 - .15 * u), (0, 1.30, -.2), 38, t, HOME, hh=.05)
def head_big(t, **k): return you(T(0, 0, -.25), t, **{**dict(mouth='grin', eye=.8, brow=.3, nod=-.24), **k})
def s_oil(t, u, d):
    """The whole bottle, on three hairs."""
    bath(); b = u > w('oil', '$', 1) - L['oil'].t0 - .1; H_ = you(T(0, 0, -.45), t, mouth='smile', eye=.12 if not b else 1.0, brow=.4, nod=-.10, hands=((.34, 1.72, .22), (-.34, .95, .2)) if not b else ((.40, 1.15, .34), (-.40, 1.15, .34))); few(H_, 3, t)
    if not b: oilb(T(.20, 2.06, -.12) @ RZ(2.5), 1.25); [put('ball', T(.05 + .10 * math.sin(i * 4), 2.0 - .95 * ((t * 1.1 + i / 14) % 1), -.18 + .06 * math.cos(i * 3)) @ S(.030, .055, .030), rgb('F2A83A'), .3) for i in range(14)]; pricetag(T(-.28, 2.06, .1) @ S(.72), '$380', u - .25)
    else:
        comb(T(.42, 1.32, .02) @ RZ(1.4)); [put('cyl', T(-.40, 1.26, .02) @ RZ(a) @ T(0, .13, 0) @ S(.018, .30, .018), METAL) for a in (.22 + .15 * math.sin(t * 16), -.22 - .15 * math.sin(t * 16))]; [ring(T(-.40 + q * .06, 1.08, .02), .045, .018, RED) for q in (1, -1)]; pricetag(T(.27, 2.04, .1) @ S(.72), '$220', u - (w('oil', '$', 1) - L['oil'].t0 - .1))
    return shot((0, 1.62, 2.4 - .12 * u), (0, 1.42, -.4), 38, t, HOME, hh=.2)
EXH = rgb('3A2418')
def exb(M, t, s=1.7, **k): H_ = ex(M, t, **k); bush_(H_, s, EXH, swing=.04 * math.sin(t * 2.2)); return H_
def s_ex(t, u, d):
    """A bird lives in it."""
    lawn(); [tree(T(x, 0, z), 1.2, kind=k) for x, z, k in ((-1.9, -4, 0), (2.1, -4.4, 1), (0, -7, 1), (-4, -7, 1))]; cloud(5, 10, -34); H_ = exb(T(0, 0, -.35) @ S(1.08), t, 2.0, mouth='smile', eye=.7, brow=-.1, hands=((.40, 1.02, .14), (-.40, 1.02, .14))); girl(T(-.62, 0, -.65), t, mouth='smile', look_=(.8, .1), yaw=.6, eye=.9); p = at(H_, (.09, -.36, .20)); k = ramp(u, .5, .75); put('ball', T(*p) @ S(.075), INK); put('ball', T(p[0], p[1], p[2] + .03 + .06 * k) @ S(.062 * k + .001), rgb('4F9BE8')); put('cone', T(p[0], p[1] - .005, p[2] + .11 * k + .02) @ RX(math.pi / 2) @ S(.022 * k + .001, .06, .022 * k + .001), GOLD); [put('ball', T(p[0] + q * .028, p[1] + .022, p[2] + .055 * k + .03) @ S(.012 * k + .001), INK) for q in (1, -1)]; return shot((0, 1.60, 2.5 - .3 * u), (0, 1.38, -.35), 37, t, FRONT, hh=.2)
def s_zero(t, u, d):
    """What he puts on it: a sandwich, by accident."""
    lawn(); [tree(T(x, 0, z), 1.2, kind=k) for x, z, k in ((-1.4, -4, 0), (1.9, -4.4, 1))]; H_ = exb(T(-.02, 0, -.35) @ S(1.08), t, 2.0, mouth='open' if math.sin(t * 11) > 0 else 'smile', eye=.75, brow=.1, hands=((.20, 1.38 + .05 * math.sin(t * 11), .32), (-.34, .9, .1))); M = T(.20, 1.52 + .05 * math.sin(t * 11), .06); [put('soft', M @ T(0, y, 0) @ S(.22, h, .16), rgb(c)) for y, h, c in ((-.045, .05, 'E3B06F'), (0, .035, '6BC84F'), (.03, .03, 'EE3B3B'), (.07, .05, 'E3B06F'))]; [put('rock', T(.05 + .16 * math.sin(i * 5), 1.45 - .35 * ((t * 1.4 + i / 7) % 1), .06) @ S(.022), rgb('E3B06F')) for i in range(7)]; return shot((0, 1.58, 1.9 - .1 * u), (0, 1.34, -.35), 37, t, FRONT, hh=.2)
def clinic(): room(rgb('D6E8F0'), rgb('9AB0B4'), -2.2); put('soft', T(-1.0, 1.9, -2.1) @ S(.8, 1.0, .04), WHITE)
def s_trans(t, u, d):
    """Planted one by one, with a hammer."""
    clinic(); hit = abs(math.sin(t * 9)); n = int(clamp(u / (d * .8)) * 13); H_ = you(T(-.16, 0, -.45), t, mouth='grit', eye=1.25 if hit > .85 else .9, brow=.9, by=6, hands=((.24, .9, .3), (-.24, .9, .3)), tilt=.03 * (hit > .85)); [tuft(H_, *q, s=1.3) for q in SPOTS[:n]]
    Hd = person(T(.50, 0, -.50) @ RY(-.95), t, **{**SURGEON, **dict(hands=((.05, 1.52 + .22 * hit, .30), (-.24, 1.40, .36)), eye=.7, brow=-.5, mouth='flat')}); M = T(.24, 1.52 + .22 * hit, -.16) @ RZ(.9 - .5 * hit); put('cyl', M @ T(0, .10, 0) @ S(.016, .28, .016), WOOD); put('soft', M @ T(0, .24, 0) @ S(.18, .07, .07), rgb('6A7080')); pricetag(T(-.25, 2.02, .1) @ S(.75), '$1,400', u - .3); return shot((0, 1.62, 2.3 - .12 * u), (0, 1.38, -.45), 38, t, HOME, .010 * (hit > .9), hh=.2)
def s_half(t, u, d):
    """One sneeze is enough."""
    clinic(); z = L['half'].t1 - (t - u) + .12; b = u > z; H_ = you(T(0, 0, -.4), t, mouth='flat' if u < z - .35 else 'open' if not b else 'yell' if u < z + .2 else 'wobble', eye=1.0 if u < z - .35 else .1 if u < z + .15 else 1.15, brow=.6, nod=-.15 * ramp(u, z - .35, z) if not b else .22 * math.exp(-(u - z) * 6), hands=((.24, .9, .2), (-.24, .9, .2))); [tuft(H_, *q, s=1.3) for i, q in enumerate(SPOTS) if i % 2 or (not b and u < .25 + .12 * i)]
    for i in range(0, 13, 2):
        f = u - (.25 + .12 * i) if u >= .25 + .12 * i and not (b and .25 + .12 * i > z) else u - z if b else -1
        if f > 0: x, y = SPOTS[i]; p = (x * 1.2 + (.05 * math.sin(f * 9 + i)), 1.55 + y - 1.1 * f * f, .0 + .2 * f); p[1] > .1 and [put('cyl', along(p, (p[0] + .03 * (j - 1), p[1] - .05, p[2] + .02), .007), BH) for j in range(3)]
    if b: r = np.random.default_rng(2); [put('ball', T(a * (u - z) * 3, 1.42 + bb * (u - z) * 2 - 1.5 * (u - z) ** 2, .0 + (u - z) * 2.2) @ S(.02), rgb('CFEBFF'), .5) for a, bb in zip(r.uniform(-.3, .3, 14), r.uniform(-.2, .3, 14)) if u < z + .5]
    return shot((0, 1.60, 1.65 - .1 * u), (0, 1.38, -.4), 37, t, HOME, .03 * (0 < u - z < .2), hh=.1)
def s_lace(t, u, d):
    """It comes in a gold box, with light."""
    rays('B8761A', 'FFE07A', t * .5); k = ease(ramp(u, d * .42, d * .60)); put('soft', T(0, .72, .05) @ S(.86, .36, .60), GOLD); put('soft', T(0, .91, .05) @ S(.74, .03, .50), rgb('6A1F3A')); H_ = you(T(0, 0, -.50), t, mouth='open' if k < .5 else 'grin', eye=1.2 if k < .5 else .6, brow=.7 if k < .5 else -.2, look_=(0, .8) if k < .5 else (0, 0), hands=((.26, lerp(1.02, 1.45, k), .36), (-.26, lerp(1.02, 1.45, k), .36)) if u < d * .75 else ((.40, 1.02, .05), (-.40, 1.02, .05))); p = at(H_, (0, 0, 0)); bush_(H_ @ T(0, -.42 * (1 - k), .36 * (1 - k)), 1.5, rgb('7A3218')); [put('rock', T(x, y, .15) @ RZ(t * 3) @ S(.05 * (.5 + .5 * math.sin(t * 8 + x * 9)) + .006), WHITE, 1) for x, y in ((-.55, 1.9), (.58, 1.75), (-.62, 1.2), (.5, 1.15), (.2, 2.15))]; pricetag(T(.22, 1.92, .1) @ S(.58), '$2,900', u - .3); return shot((0, 1.62, 2.35 - .2 * u), (0, 1.36, -.4), 37, t, dict(RAY, sunc=(.52, .44, .30)), hh=.1)
def s_slide(t, u, d):
    """Sun, sweat, and a beard on its way south."""
    lawn(rgb('E8D2A0')); cloud(-5, 9, -34); put('ball2', T(.75, 2.75, -4) @ S(.42), rgb('FFD23F'), 1); k = ramp(u, .55, 1.75) ** 1.6; H_ = you(T(0, 0, -.35), t, mouth='smile' if k < .15 else 'wobble', eye=.9 if k < .15 else 1.25, brow=.2 if k < .15 else 1.0, by=6, sweat=True, look_=(0, 0) if k < .2 else (0, 1), nod=.18 * ramp(k, .2, .6), hands=((.36, .95, .05), (-.36, .95, .05)) if k < .3 else ((.38, 1.15, .2), (-.38, 1.15, .2))); p = at(H_, (0, 0, 0)); bush_(T(p[0], p[1] - 1.05 * k, p[2] + .06 * min(1, k * 5)) , 1.5, rgb('7A3218'), swing=.18 * math.sin(k * 14)); [put('ball', T(.2 * math.sin(i * 7), 1.75 - .9 * ((t * 1.2 + i / 9) % 1), -.10) @ S(.018, .03, .018), rgb('7FD6FF'), .4) for i in range(9)]; return shot((0, 1.52, 2.5), (0, 1.22, -.35), 38, t, FRONT, hh=.2)
def s_cat(t, u, d):
    """It looks better on her."""
    put('box', T(0, -.05, 0) @ S(60, .1, 60), rgb('E8D2A0')); fence(-6, 6, -2.6); M = T(0, 0, 0) @ S(1.6); H_ = cat(M, t, eye=.5, pearls=False, nod=0); B = CATH(M); bush_(B, 1.0, rgb('7A3218')); return shot((0, .95, 2.0 - .2 * u), (0, .72, 0), 38, t, FRONT, hh=.1)
CATH = lambda M: M @ T(0, .45, .01) @ S(.55)
def s_glue(t, u, d):
    """The kind they use for bridges."""
    garage_(); put('cyl20', T(.48, .62, -.30) @ S(.36, .95, .36), rgb('E8B23A')); [put('cyl20', T(.48, y, -.30) @ S(.37, .04, .37), INK) for y in (.18, 1.08)]; K.pic('glu', lambda c: (c.set_source_rgb(1, 1, 1), c.paint(), ctext(c, 'GLUE', 200, 150, 140, INK), ctext(c, 'FOR BRIDGES', 200, 240, 62, RED)), T(.42, .93, .08) @ S(.46, .28, 1), 400, 272); q = math.sin(t * 9); H_ = you(T(-.26, 0, -.45), t, mouth='grit', eye=.9, brow=-.8, hands=((.22 + .08 * q, 1.40, .34), (-.30, .9, .2)), nod=-.15); put('cyl', T(-.02 + .08 * q, 1.42, -.05) @ RZ(1.0) @ S(.018, .5, .018), WOOD); put('soft', T(-.20 + .08 * q, 1.34, -.10) @ S(.22, .12, .06), WHITE); [put('ball', H_ @ T(x, y, .20) @ S(.05, .035, .03), rgb('F4F6FA'), .3) for x, y in ((-.10, -.12), (.10, -.13), (0, -.20), (-.14, -.05), (.14, -.05))]; pricetag(T(.24, 1.98, .1) @ S(.75), '$650', u - .3); return shot((0, 1.55, 2.6 - .15 * u), (.03, 1.24, -.4), 38, t, HOME, hh=.2)
def garage_(): room(rgb('8A93A8'), rgb('5A6072'), -2.2); [put('box', T(0, .3 + .5 * i, -2.12) @ S(8, .02, .02), rgb('6A7284')) for i in range(8)]
def stuck(H_, t, n=4):
    """Beard, mug, spatula, pigeon."""
    bush_(H_, 1.5, rgb('7A3218')); n > 0 and mug(H_ @ T(-.20, -.12, .20) @ RZ(.6) @ S(1.4)); n > 1 and (put('cyl', H_ @ along((.12, -.30, .22), (.34, -.55, .26), .014), INK), put('soft', H_ @ T(.09, -.26, .22) @ RZ(.7) @ S(.10, .14, .015), METAL)); n > 2 and pigeon(H_ @ T(.24, -.16, .08) @ RY(.7) @ S(.62), t, nod=.2 * math.sin(t * 9)); n > 3 and (put('soft', H_ @ T(-.02, -.42, .20) @ RZ(.3) @ S(.13, .24, .02), INK), put('soft', H_ @ T(-.02, -.42, .212) @ RZ(.3) @ S(.115, .21, .01), rgb('8FD0F0'), .7))
def s_stuck(t, u, d):
    """Everything else sticks as well."""
    garage_(); n = int(clamp(u / .75) * 4.99); q = .02 * math.sin(t * 40); H_ = you(T(0, 0, -.35), t, mouth='grit', eye=1.2, brow=.9, tilt=.12 * math.sin(t * 6), look_=(.8 * math.sin(t * 5), .5), hands=((.40, 1.25 + q, .28), (-.40, 1.25 - q, .28))); stuck(H_, t, n); return shot((0, 1.55, 1.85), (0, 1.30, -.35), 37, t, HOME, .008, hh=.1)
def pub(z=-2.6): room(rgb('6A3A2A'), rgb('4A2A1E'), z); [(put('soft', T(0, y, z + .22) @ S(3.4, .05, .30), WOOD), [put('cyl', T(-1.3 + .24 * i, y + .15, z + .22) @ S(.045, .26, .045), rgb(('2F5A3A', 'B8701E', '8A2436', 'DDE4F6')[(i + int(y * 3)) % 4]), .1) for i in range(12)]) for y in (1.5, 2.05, 2.6)]; put('soft', T(0, .55, z + .95) @ S(3.4, 1.10, .5), rgb('8A4B22')); put('soft', T(0, 1.12, z + .95) @ S(3.5, .07, .62), WOOD); [put('ball', T(x, 2.75, -1.1) @ S(.10), rgb('FFE08A'), 1) for x in (-.7, 0, .7)]
def s_bar(t, u, d): pub(); H_ = you(T(0, .03 * abs(math.sin(t * 7)), lerp(-1.1, -.45, u / d)), t, feet=FEET(t * 7), mouth='smile', eye=.6, brow=-.2, hands=((.38, 1.0, .05), (-.38, 1.0, .05)), nod=-.06); stuck(H_, t); return shot((0, 1.45, 2.7), (0, 1.22, -.5), 37, t, BARL, hh=.3)
def s_kiss(t, u, d):
    """His chin is as smooth as an egg."""
    pub(); k = .03 * math.sin(t * 5); girl(T(-.30, 0, -.5) @ RY(1.25), t, eye=0, brow=.4, mouth='smile', tilt=.12, lean=.10 + k * .3, hands=((.20, 1.32, .36), (-.24, 1.25, .34)), breath=False); H2 = normal(T(.30, 0, -.5) @ RY(-1.25), t, eye=0, brow=.4, mouth='smile', tilt=.12, lean=.10 + k * .3, hands=((.22, 1.0, .34), (-.24, 1.0, .30)), breath=False); p = at(H2, (.10, -.16, .17)); put('rock', T(p[0], p[1], p[2]) @ RZ(t * 3) @ S(.045 + .02 * math.sin(t * 9)), WHITE, 1); hearts(0, 1.90, -.2, t, 5); return shot((0, 1.62, 2.3 - .25 * u), (0, 1.42, -.5), 37, t, BARL, hh=.2)
def s_sad(t, u, d): pub(); H_ = you(T(0, 0, -.45), 1.0, mouth='flat', eye=1.15, brow=1.0, look_=(-.5, .1), breath=False, tear=u > .35); stuck(H_, 1.0); return cam((0, 1.55, lerp(1.6, 1.15, ease(u / d))), (0, 1.38, -.45), 37, t, BARL, hh=.03)
def hairball(H_, k=1.0, cube=0.0, col=BH, shag=1.0):
    """Full facial. All of it."""
    n = 150; g = math.pi * (3 - 5 ** .5)
    for i in range(int(n * k)):
        y = 1 - 2 * (i + .5) / n; r = math.sqrt(1 - y * y); a = i * g; v = np.array((r * math.cos(a), y, r * math.sin(a))); eyes = v[2] > .3 and abs(abs(v[0]) - .36) < .25 and -.12 < v[1] < .34
        if eyes: continue
        m = max(abs(v)); q = v * lerp(1.0, .92 / m, cube); R_ = .27 * (1 + .16 * shag * (1 - cube) * math.sin(i * 7.7)); put('rock', H_ @ T(q[0] * R_, q[1] * R_ - .01, q[2] * R_) @ RY(i) @ S(.066), mix(col, WHITE, .05 * (i % 4)))
    [(put('ball', H_ @ T(s * .083, .032, .225) @ S(.052, .056, .035), WHITE), put('ball', H_ @ T(s * .083, .030, .257) @ S(.021, .023, .012), INK)) for s in (1, -1)]
def s_book(t, u, d):
    """The doctor uses a watering can. It works."""
    clinic(); k = ramp(u, d * .22, d * .80); H_ = you(T(-.10, 0, -.45), t, mouth='smile', eye=1.0, brow=.5, hands=((.24, .9, .3), (-.24, .9, .3))); k > .02 and hairball(H_, k)
    person(T(.62, 0, -.62) @ RY(-.9), t, **{**SURGEON, **dict(hands=((.06, 1.92, .30), (-.24, 1.30, .30)), eye=.8, brow=.2, mouth='smile')}); M = T(.32, 2.08, -.36) @ RZ(.55); put('taper', M @ S(.22, .24, .22), rgb('4DB356')); put('cyl', M @ along((-.08, -.04, 0), (-.30, .08, 0), .022), rgb('4DB356')); put('cone20', M @ T(-.32, .09, 0) @ RZ(-1.2) @ S(.06, .07, .06), GOLD); [put('ball', T(-.02 - .18 * ((t * 1.6 + i / 12) % 1) + .05 * math.sin(i * 5), 2.10 - .42 * ((t * 1.6 + i / 12) % 1), -.36) @ S(.013, .025, .013), rgb('8FDCFF'), .4) for i in range(12)]; pricetag(T(-.28, 2.14, .1) @ S(.70), '$7,500', u - .3); return shot((0, 1.62, 2.4 - .1 * u), (0, 1.42, -.45), 38, t, HOME, hh=.2)
GARD = dict(skin='C98A5E', hair='3A2A22', top='6A8A4A', legs='4A5A7A', hat='D9B45A', stache=True, wide=1.1)
def trimmer(M, t): put('soft', M @ S(.12, .14, .22), RED); put('box', M @ T(0, 0, .42) @ S(.05, .015, .64), METAL); [put('cone', M @ T(q * .04 + .01 * math.sin(t * 60), 0, .16 + .08 * i) @ RZ(-q * math.pi / 2) @ S(.022, .06, .012), WHITE) for i in range(7) for q in (1, -1)]
def clip(t, n=16): [put('rock', T(-.05 + .45 * math.sin(i * 5.1), 1.95 - 1.3 * ((t * 1.1 + i / n) % 1) ** 1.6, -.15 + .2 * math.cos(i * 3)) @ RZ(t * 6 + i) @ S(.035), BH) for i in range(n)]
def s_trim(t, u, d):
    """Once a month a man comes with a hedge trimmer."""
    yard(); H_ = you(T(-.10, 0, -.6), t, mouth='flat', hands=((.30, .78, .06), (-.30, .78, .06))); hairball(H_, 1, 0, shag=1.8); person(T(.60, 0, -.55) @ RY(-1.15), t, **{**GARD, **dict(hands=((.12, 1.62 + .05 * math.sin(t * 6), .34), (-.10, 1.55 + .05 * math.sin(t * 6), .38)), eye=.6, brow=-.4, mouth='flat')}); trimmer(T(.30, 1.72 + .10 * math.sin(t * 6), -.42) @ RY(-1.35), t); clip(t); pricetag(T(-.28, 2.18, .1) @ S(.70), '$1,200', u - w('end', '$') + L['end'].t0); return shot((0, 1.62, 2.7 - .12 * u), (0, 1.42, -.6), 38, t, FRONT, .006, hh=.2)
def s_last(t, u, d):
    """Silent: a cube. She walks past with the smooth one. The hedge next to him has the same cut."""
    yard(); put('soft', T(.52, .45, -.75) @ S(.62, .9, .6), rgb('4DB356')); H_ = you(T(-.28, 0, -.6), t, mouth='flat', hands=((.38, 1.0, .05), (-.38, 1.0, .05))); hairball(H_, 1, 1.0); p = at(H_, (0, 0, 0)); [put('rock', T(.52 + .24 * math.sin(i * 2.4) , .92 + .02 * (i % 3), -.75 + .22 * math.cos(i * 2.4)) @ S(.10), rgb('4DB356')) for i in range(12)]; k = ease(ramp(u, .55, .9)); pigeon(T(lerp(1.4, p[0], k), lerp(2.6, p[1] + .24, k), -.58) @ S(.9), t, nod=.2 * math.sin(t * 6)); return shot((0, 1.45, 3.0 - .2 * u), (.02, 1.20, -.6), 38, t, FRONT, hh=.2)
WIDE.update(s_oil=1.2, s_trans=1.2, s_lace=1.15, s_glue=1.42, s_book=1.25, s_trim=1.25, s_last=1.25, s_ex=1.2, s_kiss=1.05, s_open=1.28)
o = lambda k: L[k].t0 - .04
run('gg130', [(0, s_open), (o('jaw2'), s_grow), (o('oil'), s_oil), (o('ex') - .04, s_ex), (o('ex2'), s_zero), (o('trans'), s_trans), (o('half'), s_half), (o('lace'), s_lace), (o('slide'), s_slide), (L['slide'].t1 + .62, s_cat), (o('glue'), s_glue), (L['glue2'].t1 - .10, s_stuck), (o('bar'), s_bar), (o('bar2'), s_kiss), (L['bar2'].t1 + .02, s_sad), (o('book'), s_book), (o('end'), s_trim), (L['end'].t1 + .20, s_last)], TOTAL)
if __name__ == '__main__': main('gg130')
