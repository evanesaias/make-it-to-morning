"""GL02, "House Rules": timeline, the binder, Doug, Barb, the street, the mailboxes. Greg's side of the street is z < 5 (his mailbox MB, facing +z), the other side z > 9 (Phil PB, Marge GB_). Sun lights OUT looking at him, OUTB looking across."""
from gl_kit import *
from gg_beach import palmtree, sea, SAND
from script_gl02 import LINES
GAP = dict(o1=.0, b1=.25, o2=.35, b2=.30, o3=.40, o4=.35, o5=.45, b3=.45, o6=.35, b4=.45, o7=.45, o8=.45, b5=.35, o9=.30, b6=.35, d1=.55, o10=.45, o11=.45, o12=.45, o13=.55, m1=.80, m2=.45, m3=.50, v0=.30, m4=.70, b7=.75, m5=.25, p1=.10, m6=.20, m7=.55, b8=.40, m8=.55, m9=.55, r1=.80, r2=.45, x1=.55, r3=.35, x2=.35, r4=.25, x3=.45, r5=.70, r6=.60, v1=.20, r7=.40, r8=.40, r9=.55, r10=.60, x4=.25, r11=.45, n1=.90, n2=.45, n3=.40, n4=.40, n5=.40, n6=.45, n7=.45, n8=.35, n9=.45, n10=.45, z1=.45, n11=.40, n12=.50, n13=.60, f1=1.30, z2=.35, f2=.35, f3=.95, f4=.55, q1=1.10, q2=.90, q3=.65, q4=.90, x6=.70, q5=.60, q6=.55, q7=.50, q8=.40, q9=.50, q10=.75, q11=.75, b9=.55, q12=.75, q13=.55, s1=1.00, x7=.60, s2=.70, s3=.70, s4=.70, b10=.55, e1=1.10, kv1=.45, e2=.35, v2=.40, e3=.45, kv2=.45, e4=.65, v3=.80, d2=.75)
HOLD = dict(o1=.05, b3=.25, d1=.35, o10=.25, o13=.35, v0=.35, m4=.35, b8=.35, m9=.45, x1=.2, x3=.45, r8=.45, r11=1.3, n5=.2, n7=.35, n12=.3, n13=.6, z2=.6, f2=.9, f4=.7, q2=.3, q3=.6, x6=.3, q7=.25, q8=1.35, q9=.3, q10=.3, b9=.6, q13=.5, s1=.3, x7=.7, s2=.3, b10=.3, v2=.2, e4=.5, v3=.4, d2=3.5)
GAP = {k: round(v * .92, 2) if v > .3 else v for k, v in GAP.items()}
TOTAL = setup('gl02', LINES, GAP, HOLD, .30)
# ---------- light ----------
DAWN = dict(sun=(.80, .40, .55), sunc=(1.0, .70, .46), ambs=(.52, .50, .64), ambg=(.36, .32, .36), low=rgb('FFC9A0'), high=rgb('7FA8E0'), fogd=.005); DAWNB = dict(DAWN, sun=(.80, .40, -.55))
CELL = dict(sun=(.10, .12, .95), sunc=(.34, .36, .30), ambs=(.86, .90, .80), ambg=(.62, .66, .58), low=rgb('B9C4A8'), high=rgb('98A48C'), fogd=0); CELLB = dict(CELL, sun=(.1, .12, -.95)); HIGH = dict(sun=(.5, .55, .75), sunc=(.80, .76, .70), ambs=(.58, .64, .78), ambg=(.46, .50, .62), low=rgb('E6F0FA'), high=rgb('2F6FC8'), fogd=.012)
DUST = dict(sun=(.7, .4, .5), sunc=(.70, .50, .34), ambs=(.52, .46, .46), ambg=(.36, .30, .30), low=rgb('D9A878'), high=rgb('8A7A92'), fogd=.022); DUSTB = dict(DUST, sun=(.7, .4, -.5)); NIGHT = dict(sun=(-.4, .7, .6), sunc=(.30, .36, .56), ambs=(.30, .34, .54), ambg=(.20, .20, .34), low=rgb('3A4478'), high=rgb('141A40'), fogd=.006); FIRE = dict(sun=(.2, .6, .8), sunc=(.9, .45, .25), ambs=(.55, .36, .40), ambg=(.45, .22, .22), low=rgb('FF8A4A'), high=rgb('5A2A4A'), fogd=.006); OLD_ = dict(OUT, sunc=(.80, .62, .40), low=rgb('F2D8A8'), high=rgb('B8A888'), fogd=.01)
IN_ = .0254
# ---------- mailbox, tape, saw ----------
BLUE_ = rgb('3F6FD8'); YEL = rgb('FFD23F'); PHC, MGC = rgb('F2A03A'), rgb('9A5AD0')
def boxtop(M, col=RED, num='12', flag=0.0, open_=0.0):
    """The box itself, its floor at y = 0, .30 high, opens to +z."""
    d = mix(col, INK, .16); put('box', M @ T(0, .09, 0) @ S(.27, .18, .52), col); put('cyl20', M @ T(0, .17, 0) @ RX(math.pi / 2) @ S(.135, .52, .135), col); K.pic(('mbn', num, col), lambda c: ctext(c, num, 128, 100, 110, WHITE), M @ T(.137, .12, .02) @ RY(math.pi / 2) @ S(.24, .12, 1), 256, 128)
    D_ = M @ T(0, 0, .262) @ RX(1.5 * open_); put('box', D_ @ T(0, .09, 0) @ S(.25, .17, .02), d if not open_ else col); put('cyl20', D_ @ T(0, .17, 0) @ RX(math.pi / 2) @ S(.125, .02, .125), d if not open_ else col); put('ball', D_ @ T(0, .24, .02) @ S(.022), WHITE)
    if open_: put('box', M @ T(0, .10, .255) @ S(.23, .18, .015), INK)
    F_ = M @ T(-.15, .15, .06) @ RX(-1.5 * (1 - flag)); put('box', F_ @ T(0, .11, 0) @ S(.02, .22, .03), WHITE); put('box', F_ @ T(0, .20, .05) @ S(.02, .09, .13), YEL if col == RED else RED)
def mailbox(M, inch=46, col=RED, num='12', post=True, **k):
    """inch: how high the top is. 46 comes up to Greg's belt."""
    h = inch * IN_; post and put('box', M @ T(0, (h - .30) / 2, 0) @ S(.09, h - .30, .09), WOOD); post and put('soft', M @ T(0, h - .32, 0) @ S(.16, .05, .36), WOOD_D); boxtop(M @ T(0, h - .305, 0), col, num, **k); return h
def tape(M, inch, u=1.0, tag=True, e=.25):
    """The yellow tape next to the post, and the number at its end."""
    h = inch * IN_ * u; put('box', M @ T(0, h / 2, 0) @ S(.05, h, .008), YEL, e); [put('box', M @ T(.012, .0254 * 3 * i, .006) @ S(.026, .006, .004), INK) for i in range(1, int(h / .0762) + 1)]; put('box', M @ T(0, h, .02) @ S(.09, .015, .05), METAL)
    if tag: K.pic(('tp', inch), lambda c: (c.set_source_rgb(*INK), c.rectangle(0, 0, 300, 170), c.fill(), c.set_source_rgb(*YEL), c.rectangle(10, 10, 280, 150), c.fill(), ctext(c, f'{inch}"', 150, 128, 130, INK)), M @ T(-.19, h + .02, .03) @ S(.30, .17, 1), 300, 170, .6)
def saw(M, s=1.0):
    """Lies along x, handle at the left."""
    M = M @ S(s); put('taper', M @ T(.20, 0, 0) @ RZ(-math.pi / 2) @ S(.17, .56, .012), rgb('C9D3E0'), .15); [put('cone', M @ T(-.06 + .045 * i, -.095 + .0022 * i, 0) @ RX(math.pi) @ S(.020, .035, .006), rgb('C9D3E0'), .15) for i in range(12)]; put('soft', M @ T(-.15, 0, 0) @ S(.16, .20, .045), rgb('F08A2E')); put('soft', M @ T(-.15, 0, 0) @ S(.07, .10, .05), INK)
def bench(M, t=0.0, glow=False):
    """The saw on its two trestles. It is in the yard from the first shot to the last."""
    put('soft', M @ T(0, .60, 0) @ S(.95, .06, .34), WOOD); [put('box', M @ T(x, .30, z) @ RX(-.22 * np.sign(z)) @ S(.05, .62, .05), WOOD_D) for x in (-.38, .38) for z in (-.12, .12)]; saw(M @ T(-.10, .72, .02) @ RX(-.12), 1.05)
    if glow: q = abs(math.sin(t * 4)); K.pic('spk', spark, M @ T(.30, .80, .06) @ S(.16 + .14 * q), 128, 128, 1.0)
MB = (1.3, 0, 3.9); PB = (1.3, 0, 10.1); GB_ = (-5.2, 0, 10.1); BN = T(2.95, 0, 3.2) @ RY(-.35)
# ---------- people ----------
BARB = dict(skin='F0B48A', hair='F4DC98', top='8A5AC8', legs='5A3A8A', style='bun', wide=1.05); PHIL = dict(skin='EBB58E', hair='B5762A', top='E8B23A', legs='6A7084', stache=True, wide=.94); MARGE = dict(OLDLADY, top='3FA39A', legs='2F6F78'); POST = dict(skin='C98A5E', hair='3A2418', top='5A86C8', legs='3A4A78', hat='5A86C8', stache=True)
def nob(t): return t + .3 if (t % 3.1) < .3 else t       # nobody has ever seen her blink
def badge(B, y=.33, x=.11, s=1.0): put('cyl20', B @ T(x, y, .155) @ RX(math.pi / 2 - .15) @ S(.062 * s, .02, .062 * s), GOLD); K.pic('hoab', lambda c: ctext(c, 'HOA', 128, 156, 100, INK), B @ T(x, y, .170) @ RX(-.15) @ S(.115 * s, .115 * s, 1), 256, 256)
def barb(M, t, clip=True, bad=True, visor=True, young=0, **k):
    q = {**BARB, **dict(eye=1.0, brow=-.2, mouth='flat', hands=((.30, .84, .10), (-.17, 1.02, .30))), **k}; young and q.update(hair='8A4A2A', skin='F4C6A0'); H_ = person(M, nob(t), **q); B = M @ T(0, q.get('hip', .80), 0) @ RX(q.get('lean', 0)); bad and badge(B); specs(H_)
    if visor: c = rgb('3FA36A'); put('cyl20', H_ @ T(0, .10, 0) @ S(.236, .05, .226), WHITE); put('soft', H_ @ T(0, .115, .25) @ RX(.20) @ S(.32, .02, .20), c)
    if clip: h = q['hands'][1]; clipboard(M @ T(h[0] + .10, h[1] + .10, h[2] + .02) @ RX(-.55) @ RY(.2), .85)
    return H_
def phil(M, t, **k): H_ = person(M, t, **{**PHIL, **k}); specs(H_); return H_
def marge(M, t, **k): H_ = person(M, t, **{**MARGE, **k}); specs(H_); return H_
def postman(M, t, beard=0, bag=True, snow=0, **k):
    H_ = person(M, t, **{**POST, **k}); h = rgb('3A2418')
    if beard: [put('rock', H_ @ T(x, y, z) @ S(r), h) for x, y, z, r in ((0, -.20, .13, .11), (.11, -.15, .11, .09), (-.11, -.15, .11, .09), (0, -.32, .13, .10), (.05, -.43, .13, .08), (-.03, -.52, .13, .06))]
    if snow: [put('ball', H_ @ T(x, y, z) @ S(r), WHITE) for x, y, z, r in ((0, .27, 0, .13), (.12, .20, .1, .07), (0, -.40, .22, .05), (-.08, -.20, .23, .04))]
    if bag: put('soft', M @ T(.30, .72, .02) @ S(.16, .34, .40), rgb('8A5A34')); put('box', M @ T(.05, 1.12, .172) @ RZ(.75) @ S(.05, .62, .012), rgb('8A5A34'))
    return H_
def letter(M, s=1.0, seal=True): M = M @ S(s); put('box', M @ S(.34, .23, .012), WHITE); [put('box', M @ T(x * .083, .045, .008) @ RZ(-x * .55) @ S(.20, .008, .004), rgb('B8B0A0')) for x in (1, -1)]; seal and put('cyl20', M @ T(0, -.01, .010) @ RX(math.pi / 2) @ S(.030, .01, .030), RED)
def golfcart(M, t=0.0, col=WHITE):
    """Drives to +x."""
    put('soft', M @ T(0, .42, 0) @ S(1.9, .26, .95), col); put('soft', M @ T(.75, .62, 0) @ S(.42, .32, .92), col); put('soft', M @ T(-.35, .66, 0) @ S(.55, .16, .86), rgb('8A5A34')); put('soft', M @ T(-.62, .92, 0) @ S(.12, .45, .86), rgb('8A5A34')); put('soft', M @ T(-.05, 1.92, 0) @ S(1.75, .07, 1.05), rgb('3FA36A')); [put('cyl', M @ T(x, 1.28, z) @ S(.025, 1.25, .025), METAL) for x in (.70, -.80) for z in (.42, -.42)]
    for x in (.62, -.62):
        for z in (.44, -.44): put('cyl20', M @ T(x, .22, z) @ RX(math.pi / 2) @ S(.22, .14, .22), INK); put('cyl', M @ T(x, .22, z * 1.17) @ RX(math.pi / 2) @ RY(t * 9) @ S(.10, .02, .10), WHITE)
    put('cyl', M @ along((.62, .75, .0), (.36, 1.02, .0), .018), INK); ring(M @ T(.34, 1.04, 0) @ RY(math.pi / 2) @ RX(.0), .13, .025, INK, 10); K.pic('hoac', lambda c: ctext(c, 'HOA', 200, 110, 110, rgb('3FA36A')), M @ T(-.05, .43, .485) @ S(.46, .17, 1), 400, 148)
SITC = dict(hip=.62, feet=((.12, .10, .42), (-.12, .10, .42)))      # sitting in the cart or on a chair
# ---------- Doug ----------
WOOL = rgb('FFF6E6'); DFACE = rgb('4A4250')
def sheep(M, t=0.0, f=1.0, chew=1.0, walk=None, collar=True, eye=.62, look_=(0, 0), yaw=0.0, nod=0.0, talk_=0.0, dirt=0, stamp=False, brow=0.0):
    """f 1: a sheep, 2.4: nobody has given him a haircut. He looks to +z. About 1.0 high."""
    w = WOOL if not dirt else mix(WOOL, rgb('B08A5A'), .3); y0 = .62 + .30 * (f - 1); r = np.random.default_rng(3); put('ball2', M @ T(0, y0, -.10) @ S(.36 * f, .32 * f, .48 * f), w)
    for i in range(20): a = i * 2.4; v = 1 - 2 * (i + .5) / 20; q = math.sqrt(1 - v * v); put('ball', M @ T(.33 * f * q * math.cos(a), y0 + .27 * f * v, -.10 + .46 * f * q * math.sin(a)) @ RY(i) @ S(.155 * f), mix(w, INK, .05 * (i % 3 == 0)))
    for i, (s, z) in enumerate(((1, .22), (-1, .22), (1, -.40), (-1, -.40))): q = 0 if walk is None else math.sin(walk + (0 if i in (0, 3) else math.pi)); put('cyl', M @ along((s * .17, .42, z), (s * .17, .03, z + .16 * q), .050), DFACE)
    zf = .46 + .60 * (f - 1); H_ = M @ T(0, y0 + .30 - .10 * (f - 1), zf) @ RY(yaw) @ RX(nod) @ S(1 + .22 * (f - 1)); put('soft', H_ @ T(0, 0, .06) @ S(.25, .27, .24), DFACE); J = .018 * chew * math.sin(t * 7); put('soft', H_ @ T(0, -.075, .20) @ S(.19, .15, .18), mix(DFACE, WHITE, .10)); put('soft', H_ @ T(J, -.155 - .05 * talk_, .185) @ S(.15, .05, .16), mix(DFACE, WHITE, .16)); talk_ > .1 and put('soft', H_ @ T(0, -.145, .20) @ S(.12, .04, .14), rgb('8A2F3B')); [put('ball', H_ @ T(x, -.05, .292) @ S(.013), INK) for x in (-.035, .035)]
    if chew: put('box', H_ @ T(.07 + J, -.13, .29) @ RZ(-.7 + J * 8) @ S(.012, .13, .008), rgb('4DB356'))
    [put('ball', H_ @ T(x, y, z) @ S(q), w) for x, y, z, q in ((0, .17, .02, .13), (.09, .14, .04, .09), (-.09, .14, .04, .09), (0, .20, .09, .08))]
    for s in (1, -1):
        E = H_ @ T(s * .088, .035, .165); put('ball', E @ S(.052, .055 * max(.12, min(1.15, eye)), .034), WHITE); put('ball', E @ T(look_[0] * .02, look_[1] * .018 * eye, .024) @ S(.023, .026 * max(.15, min(1, eye)), .016), INK); eye < .85 and put('soft', E @ T(0, .055 * (.30 + .6 * eye) * .9, .008) @ RZ(-s * brow * .4) @ S(.120, .055 * (1.1 - eye) + .022, .064), mix(DFACE, INK, .3)); put('soft', H_ @ T(s * .20, .05, -.01) @ RZ(-s * .45) @ S(.20, .075, .045), DFACE)
    if collar: put('cyl20', H_ @ T(0, -.175, -.03) @ RX(.5) @ S(.155, .05, .155), RED); put('cyl20', H_ @ T(0, -.26, .115) @ RX(math.pi / 2 - .2) @ S(.05, .015, .05), GOLD); K.pic('dgt', lambda c: ctext(c, 'DOG', 64, 80, 52, INK), H_ @ T(0, -.26, .127) @ RX(-.2) @ S(.09, .09, 1), 128, 128)
    if stamp: K.pic('dgs', lambda c: (c.set_source_rgb(*rgb('2F8A4A')), c.set_line_width(14), c.rectangle(10, 10, 236, 108), c.stroke(), ctext(c, 'DOG', 128, 98, 96, rgb('2F8A4A'))), H_ @ T(0, .19, .235) @ RZ(.12) @ S(.30, .15, 1), 256, 128, .4)
    return H_
# ---------- the binder ----------
BCOL = rgb('B8283C')
def binder(M, t=0.0, eye=1.0, brow=0.0, mouth=0.0, look_=(0, 0), pages=1.0, arms=None, tilt=0.0, blink=True):
    """The rule book. He stands on y = 0, .92 high, looks to +z. Three metal teeth. pages 0: there is nothing left in him."""
    d = lerp(.10, .34, pages); M = M @ RZ(tilt); c = BCOL; k = mix(c, INK, .22); put('soft', M @ T(0, .46, -d) @ S(.70, .92, .05), k); put('box', M @ T(-.335, .46, -d / 2) @ S(.05, .90, d), k); pages > .03 and put('box', M @ T(.02, .455, -d / 2) @ S(.62, .84, d * .86), WHITE); pages > .03 and [put('box', M @ T(.332, .455, -d * (.2 + .15 * i)) @ S(.004, .84, .006), rgb('C8C0B0')) for i in range(5)]
    op = .05 + .16 * mouth; yL = .30; put('soft', M @ T(0, (yL + op / 2 + .94) / 2 , .02) @ S(.72, .94 - yL - op / 2, .055), c); put('soft', M @ T(0, (yL - op / 2) / 2, .02 + .03 * mouth) @ RX(.12 * mouth) @ S(.72, yL - op / 2, .055), c); put('box', M @ T(0, yL, .0) @ S(.64, op + .05, .03), rgb('3A0E18'))
    for x in (-.18, 0, .18): put('cone', M @ T(x, yL + op / 2 - .035, .045) @ RX(math.pi) @ S(.034, .085 + .02 * mouth, .034), rgb('DDE4EE'), .15)
    put('soft', M @ T(0, .86, .052) @ S(.44, .10, .012), WHITE); K.pic('hrl', lambda c_: ctext(c_, 'RULES', 256, 86, 90, INK), M @ T(0, .86, .060) @ S(.42, .095, 1), 512, 116); e = 0.0 if blink and (t % 3.7) < .10 and .3 < eye < 1.2 else eye
    for s in (1, -1):
        E = M @ T(s * .145, .63, .055); put('ball', E @ S(.098, .104 * max(.08, min(1.2, e)), .050), WHITE); e > .15 and put('ball', E @ T(look_[0] * .035, look_[1] * .034 * e, .038) @ S(.036 if e < 1.15 else .025, (.040 if e < 1.15 else .026) * max(.2, min(1, e)), .020), INK)
        if e < .9: put('soft', E @ T(0, .104 * (.30 + .6 * e) * .9, .012) @ RZ(-s * brow * .3) @ S(.215, .10 * (1.1 - e) + .03, .095), k)
        put('soft', E @ T(0, .150, .01) @ RZ(-s * brow * .5) @ S(.19, .040, .045), INK)
    for x, h in zip((1, -1), arms or ((.56, .18, .16), (-.56, .18, .16))): p = (x * .35, .40, -.03); e1, z = ik(p, h, .26, .26, (x, -.4, 0)); put('cyl', M @ along(p, e1, .026), INK); put('cyl', M @ along(e1, z, .026), INK); put('ball', M @ T(*z) @ S(.062), WHITE)
    return M
def rtalk(key, t):
    for w, a, b in L[key].words:
        if a - .02 <= t < b: return .55 + .45 * math.sin((t - a) * 23 + 1.2)
    return 0.0
def pagesfly(u, n=60, p=(0, 1, 0), sp=3.0, seed=4, g=1.6):
    r = np.random.default_rng(seed)
    for x, y, z, q in zip(r.uniform(-1, 1, n), r.uniform(.3, 1.3, n), r.uniform(-.6, 1, n), r.uniform(0, 6, n)): v = max(0, u - .02 * (q % 1) * 6); y1 = p[1] + y * sp * v - g * v * v * .5 * (1 - .5 * min(1, v)); y1 > .01 and v > 0 and put('box', T(p[0] + x * sp * .75 * v + .15 * math.sin(v * 5 + q), y1, p[2] + z * sp * .5 * v) @ RX(v * 4 + q) @ RZ(q + v * 2) @ S(.20, .27, .004), WHITE, .15)
# ---------- the street ----------
CAMO = [rgb(c) for c in ('5A7A3A', '3F5A2F', '8A8A4A', '6A5A3A')]
def camohouse(M, seed=4):
    house(M, CAMO[0], CAMO[1], CAMO[2]); r = np.random.default_rng(seed); [put('rock', M @ T(x, y, 2.50) @ RZ(q) @ S(a, a * .7, .05), CAMO[int(q * 9) % 4]) for x, y, a, q in zip(r.uniform(-2.8, 2.8, 26), r.uniform(.3, 2.6, 26), r.uniform(.25, .6, 26), r.uniform(0, 3, 26))]; [put('rock', M @ T(x, 3.2 + .9 * y, 2.95 - 1.45 * y * 1.3) @ RX(-.55) @ S(a, .05, a), CAMO[int(q * 9) % 4]) for x, y, a, q in zip(r.uniform(-3, 3, 16), r.uniform(0, 1, 16), r.uniform(.3, .6, 16), r.uniform(0, 3, 16))]; [bush(M @ T(x, 0, 3.2), CAMO[1], 1.3) for x in (-2.6, -1.4, 1.5, 2.7)]
STONE = rgb('A9B0BE')
def castle(M, up=0.0, t=0.0):
    """Marge's house: walls, two towers, water all around, a drawbridge (up 0..1)."""
    s = STONE; put('cyl20', M @ T(0, .012, 0) @ S(5.2, .03, 5.0), rgb('4FB0E8'), .15); put('cyl20', M @ T(0, .03, 0) @ S(3.9, .05, 3.7), GRASS); put('box', M @ T(0, 1.8, 0) @ S(5.4, 3.6, 4.4), s); [put('box', M @ T(-2.5 + .72 * i, 3.75, 2.15) @ S(.40, .42, .16), s) for i in range(8)]
    for x in (-2.9, 2.9): put('cyl', M @ T(x, 2.5, 1.9) @ S(.85, 5.0, .85), mix(s, INK, .06)); put('cone20', M @ T(x, 5.7, 1.9) @ S(1.05, 1.5, 1.05), MGC); put('cyl', M @ T(x, 6.7, 1.9) @ S(.03, .8, .03), INK); put('box', M @ T(x + .3, 6.9, 1.9) @ S(.6, .34, .02), RED)
    put('box', M @ T(0, 1.15, 2.22) @ S(1.8, 2.3, .06), INK); D_ = M @ T(0, .06, 2.4) @ RX(-1.5 * up); put('box', D_ @ T(0, 0, 1.4) @ S(1.8, .10, 2.8), WOOD); [put('box', D_ @ T(0, .055, .3 + .45 * i) @ S(1.8, .01, .03), WOOD_D) for i in range(6)]; [put('cyl', M @ along((x, 2.4, 2.3), tuple(np.linalg.inv(M) @ np.array([*at(D_, (x, .05, 2.6)), 1.0]))[:3], .025), METAL) for x in (-.8, .8)]
def runway(M, t=0.0): put('box', M @ T(0, .015, 0) @ S(4.2, .03, 26), rgb('4A4E5C')); [put('box', M @ T(0, .035, -11 + 2.4 * i) @ S(.20, .01, 1.2), WHITE) for i in range(10)]; [put('ball', M @ T(s * 2.0, .10, -12 + 2.0 * i) @ S(.10), YEL if (i + int(t * 6)) % 3 else RED, 1.0) for s in (1, -1) for i in range(13)]
def houseb(M, i=0): house(M, rgb(HC[i % 6]), rgb(('4B5A7A', 'B5533F', '7A5A8A', '5A7A5A')[i % 4]), rgb(('EE3B3B', '3F6FD8', '3FA36A', 'FFC533')[i % 4]))
def road_(z=7): put('box', T(0, .004, z) @ S(90, .02, 4), rgb('555B6B')); [put('box', T(-20 + 3 * i, .02, z) @ S(1.4, .02, .14), WHITE) for i in range(16)]; [put('box', T(0, .03, z + s * 2.3) @ S(90, .08, .7), rgb('D9D4C8')) for s in (1, -1)]
def mine(t, gr=0.0, inch=46, box=True, saw_=True, night_=False, glow=False, flag=0.0, dirt=False, open_=0.0):
    """His side. gr: how high the grass is in metres. The saw is always there."""
    yard(night_)
    if dirt: put('box', T(-.6, .02, -.1) @ S(9.3, .05, 9.0), rgb('6A4A30'))
    if box: mailbox(T(*MB), inch, flag=flag, open_=open_)
    if saw_: bench(BN, t, glow)
    if gr > .05: r = np.random.default_rng(8); n = 420; [put('cone', T(x, gr * q / 2, z) @ RZ(.10 * math.sin(t * 1.6 + x * 2)) @ S(.055, gr * q, .03), mix(GRASS, INK if i % 3 == 0 else WHITE, .10 + .05 * (i % 2))) for i, (x, z, q) in enumerate(zip(r.uniform(-5.0, 3.8, n), r.uniform(-4.2, 4.1, n), r.uniform(.75, 1.15, n))) if abs(x - MB[0]) > .35 or z < 3.2]
def across(t, ph='house', mg='house', pin=46, min_=46, boxes=True, extra=True):
    """The other side, seen from his mailbox."""
    lawn(GRASS); road_(); H = lambda x: T(x, 0, 21) @ BACK
    camohouse(H(1.6)) if ph == 'camo' else houseb(H(1.6), 1) if ph else None; castle(H(-7.6), 0, t) if mg == 'castle' else houseb(H(-7.0), 5) if mg else None
    if extra: houseb(H(9.8), 2); houseb(H(17.5), 3); houseb(H(-16.5), 0)
    [tree(T(x, 0, z), s, kind=k) for x, z, s, k in ((-2.6, 16, 1.0, 0), (5.6, 15.5, .9, 1), (13.6, 16, 1.1, 0), (-12.0, 16, 1.0, 1), (0, 33, 1.8, 1), (9, 33, 1.7, 0), (-9, 34, 1.9, 0))]; [cloud(x, y, 46, q) for x, y, q in ((-9, 13, 1.4), (6, 17, 1.6), (17, 12, 1.2))]
    if boxes: pin and mailbox(T(*PB) @ BACK, pin, PHC, '14'); min_ and mailbox(T(*GB_) @ BACK, min_, MGC, '16')
def ground(c='8A6A48'): lawn(rgb(c), 140)
def debris(n=60, seed=3, r0=1.6, r1=14, col=None):
    r = np.random.default_rng(seed); C_ = [WOOD, WOOD_D, rgb('E0563F'), rgb('BBD8F2'), rgb('FFD98A'), WHITE, STONE, rgb('4B5A7A')]
    for i, (a, q, s, h) in enumerate(zip(r.uniform(0, 6.283, n), r.uniform(r0, r1, n), r.uniform(.25, 1.0, n), r.uniform(0, 3, n))): put('box' if i % 3 else 'soft', T(q * math.cos(a), .10 + .12 * s, q * math.sin(a)) @ RY(h * 2) @ RZ(.4 * math.sin(h * 5)) @ RX(.4 * math.cos(h * 7)) @ S(1.5 * s, .10 + .16 * s * (i % 2), .25 + .5 * s * (i % 4 == 0)), C_[i % 8])
def rubble(t, side=1, box=False, inch=46, smoke=True):
    """What is left of the street."""
    ground(); put('box', T(0, .006, 7) @ S(90, .02, 4), rgb('4A4650')); debris(90, 3, 2.6, 17); [put('box', T(x, h / 2, z) @ RZ(q) @ S(.6, h, .6), rgb('B5533F')) for x, z, h, q in ((-3.4, -8, 2.6, .05), (6.2, -9, 1.8, -.10), (4.5, 16, 2.2, .08), (-8.5, 17, 3.0, -.04))]; [put('roof', T(x, .0, z) @ RY(q) @ S(5.5, 1.6, 5), c) for x, z, q, c in ((-11, -11, .4, rgb('E0563F')), (11, -13, -.5, rgb('4B5A7A')), (12, 18, .3, rgb('7A5A8A')))]
    if smoke: [put('ball', T(x + .3 * math.sin(t + i), 1.2 + ((t * .35 + i / 5) % 1) * 5, z) @ S(.5 + 1.1 * ((t * .35 + i / 5) % 1)), rgb('A8988E'), .25) for x, z in ((-7.5, -13), (8.4, -15), (-3, 24)) for i in range(5)]
    if box: mailbox(T(*MB), inch)
# ---------- towers ----------
def legs_(M, h, w=.9, col=WOOD, step=1.6):
    """A frame of posts and crosses, h high."""
    a = w / 2; [put('box', M @ T(x, h / 2, z) @ S(.10, h, .10), col) for x in (-a, a) for z in (-a, a)]; n = max(1, int(h / step))
    for i in range(n): y = i * h / n; s = h / n; [put('box', M @ along((x0, y, z0), (x1, y + s, z1), .035), mix(col, INK, .15)) for x0, z0, x1, z1 in ((-a, a, a, a), (a, -a, -a, -a), (a, a, a, -a), (-a, -a, -a, a))]; put('box', M @ T(0, y + s, 0) @ S(w + .12, .07, w + .12), mix(col, WHITE, .1))
def stairbox(M, h=5.0, t=0.0): put('cyl', M @ T(0, h / 2, 0) @ S(.22, h, .22), WOOD); [put('soft', M @ RY(i * .42) @ T(.62, .16 + .2 * i, 0) @ S(.90, .07, .34), WOOD_D if i % 2 else WOOD) for i in range(int(h / .2) - 2)]; boxtop(M @ T(0, h, 0) @ S(1.3), RED, '12')
def liftbox(M, h=6.0, t=0.0, col=MGC):
    k = .5 - .5 * math.cos(t * 2.2); put('box', M @ T(0, h / 2, -.35) @ S(1.1, h, .10), STONE); [put('box', M @ T(x, h / 2, .1) @ S(.08, h, .08), METAL) for x in (-.5, .5)]; y = .1 + k * (h - 2.2); put('box', M @ T(0, y + .95, -.05) @ S(.88, 1.8, .55), GOLD); put('box', M @ T(0, y + .95, .235) @ S(.72, 1.6, .02), rgb('FFF2C8'), .7); put('cyl', M @ T(0, (y + 1.85 + h) / 2, -.05) @ S(.015, h - y - 1.85, .015), INK); boxtop(M @ T(0, h, -.1) @ S(1.4), col, '16'); return y
def restbox(M, h=7.0, t=0.0, col=PHC, n=9):
    """A mailbox with a restaurant on top, and it spins."""
    put('cyl', M @ T(0, h / 2, 0) @ S(.38, h, .38), STONE); R_ = M @ T(0, h, 0) @ RY(t * .8); put('cyl20', R_ @ T(0, .1, 0) @ S(2.3, .22, 2.3), rgb('D8362F')); put('cyl20', R_ @ T(0, .85, 0) @ S(1.35, 1.3, 1.35), rgb('FFE9A8'), .55); put('cyl20', R_ @ T(0, 1.6, 0) @ S(2.4, .20, 2.4), rgb('D8362F')); [put('box', R_ @ RY(i * 2 * math.pi / n) @ T(0, .85, 2.0) @ S(.10, 1.3, .08), WHITE) for i in range(n)]
    for i in range(n): P = R_ @ RY((i + .5) * 2 * math.pi / n) @ T(0, .30, 1.78); put('ball2', P @ T(0, .62, .1) @ S(.17, .19, .17), rgb(CROWD[i]['skin'])); put('ball', P @ T(0, .70, .05) @ S(.17, .14, .16), rgb(CROWD[i]['hair'])); put('bell', P @ T(0, .28, .05) @ S(.18, .4, .14), rgb(CROWD[i]['top']))
    boxtop(M @ T(0, h + 1.75, 0) @ RY(math.sin(t)) @ S(2.0), col, '14')
def junk(M, i, t=0.0):
    """What the big one is made of."""
    [lambda: car(M @ S(.55), rgb('4F8FE8')), lambda: armchair(M @ S(.8), rgb('E0563F')), lambda: put('roof', M @ S(1.7, .7, 1.5), rgb('E0563F')), lambda: (put('soft', M @ T(0, .5, 0) @ S(.6, 1.0, .5), WHITE), put('box', M @ T(.2, .6, .26) @ S(.03, .3, .03), METAL)), lambda: ladder(M @ RZ(.9) @ T(0, -.6, .5), 1.8), lambda: put('soft', M @ T(0, .3, 0) @ S(1.5, .4, .8), rgb('8FD0F0'))][i % 6]()
def mega(M, y0, y1, t=0.0, step=2.0, jk=True):
    """A stretch of his, from y0 to y1."""
    legs_(M @ T(0, y0, 0), y1 - y0, 1.5, WOOD, step); jk and [junk(M @ T(.12 * math.sin(i * 3), y0 + step * i + .06, 0) @ RY(i * 1.1), i, t) for i in range(int((y1 - y0) / step))]
def snowfall(t, n=70, w=5, h=5, z0=-4, z1=2, y0=-1.0, sp=.35, wind=.8): r = np.random.default_rng(6); [put('ball', T(((x + wind * t) % (2 * w)) - w, y0 + (y - t * sp * (1 + q)) % h, z) @ S(.022 + .018 * q), WHITE, .7) for x, y, z, q in zip(r.uniform(0, 2 * w, n), r.uniform(0, h, n), r.uniform(z0, z1, n), r.uniform(0, 1, n))]
def cloudsea(t, y=-2.6, n=34, seed=2, z=(-46, 2), w=26, s=1.0): r = np.random.default_rng(seed); [put('ball2', T(x + .3 * math.sin(t * .5 + i), y - .5 * q, v) @ S(3.0 * q * s, 1.1 * q * s, 2.4 * q * s), WHITE, .45) for i, (x, v, q) in enumerate(zip(r.uniform(-w, w, n), r.uniform(*z, n), r.uniform(.7, 1.5, n)))]
TOP = T(0, 0, -.3)
def summit(t, lean=0.0, sway=1.0, box=True):
    """The top: a platform, his mailbox, a red light. The world is far below."""
    cloudsea(t); W_ = T(0, -9, 0) @ RZ(.012 * math.sin(t * 1.3) * sway + lean) @ T(0, 9, 0); mega(W_ @ TOP, -7.6, -.06, t); put('soft', W_ @ TOP @ T(0, -.05, 0) @ S(2.1, .10, 1.9), WOOD); put('soft', W_ @ TOP @ T(-.45, .02, -.4) @ S(1.1, .08, .9), WHITE); put('soft', W_ @ TOP @ T(.7, .02, .4) @ S(.6, .06, .7), WHITE); box and mailbox(W_ @ TOP @ T(0, 0, -.25), 46); q = .5 + .5 * math.sin(t * 5); put('cyl', W_ @ TOP @ T(.85, .35, -.7) @ S(.03, .7, .03), INK); put('ball', W_ @ TOP @ T(.85, .75, -.7) @ S(.085), mix(rgb('8A1F1F'), RED, q), q); return W_
# ---------- rooms ----------
def basement(t, hole=False, cookie=True, barb_=True):
    """The saddest room. Barb's table at the back, the chairs in front of it, a hole in the wall behind her later."""
    put('box', T(0, -.05, 0) @ S(24, .1, 24), rgb('8A8A78')); [put('box', T(-5 + 1.0 * i, .003, 0) @ S(.02, .006, 14), rgb('76766A')) for i in range(11)]; [put('box', T(0, .003, -4 + 1.0 * i) @ S(12, .006, .02), rgb('76766A')) for i in range(11)]; put('box', T(0, 1.5, -4.0) @ S(16, 3.2, .1), rgb('B4B89A')); put('box', T(0, .55, -3.94) @ S(16, 1.1, .02), rgb('8A9A7A')); put('box', T(0, 2.85, 0) @ S(16, .1, 16), rgb('C9CCB8')); [put('cyl', T(0, 2.55, z) @ RZ(math.pi / 2) @ S(.07, 16, .07), rgb('9A8A6A')) for z in (-3.7, -3.4)]
    fl = 1.0 if (t * 7 % 23) > .8 else .3; [put('soft', T(x, 2.76, -1.6) @ S(1.6, .07, .22), WHITE, fl) for x in (-1.8, 1.8)]; put('soft', T(-2.5, 1.85, -3.92) @ S(1.9, .82, .04), WOOD); K.pic('hoam', card(['HOA MEETING', '2ND TUESDAY', 'BE NICE'], sizes=[92, 62, 62], w=640, h=270, inks=[RED, INK, INK]), T(-2.5, 1.85, -3.89) @ S(1.8, .74, 1), 640, 270); clockf(T(2.7, 2.0, -3.92) @ S(.26), 11.0); pottedplant(T(3.9, 0, -3.4) @ S(1.2), t, eyes=False, droop=.8)
    if hole: hole_(T(1.35, 0, -3.94))
    put('soft', T(0, .74, -2.5) @ S(2.6, .06, .8), rgb('9A8468')); [put('cyl', T(x, .37, z) @ S(.03, .74, .03), METAL) for x in (-1.15, 1.15) for z in (-2.75, -2.25)]; cookie and (put('cyl20', T(-.95, .785, -2.4) @ S(.19, .02, .19), WHITE), put('cyl', T(-.95, .815, -2.4) @ S(.085, .035, .085), rgb('A8743E')), [put('ball', T(-.95 + x, .836, -2.4 + z) @ S(.014), INK) for x, z in ((.03, .02), (-.04, .01), (0, -.04), (.01, .05))])
def silh(c):
    """Barb, as a hole: bun, visor, one arm up with a suitcase."""
    def P(col, g):
        c.set_source_rgb(*col); c.arc(256, 180, 82 + g, 0, 7); c.fill(); c.arc(256, 82, 44 + g, 0, 7); c.fill(); c.rectangle(236 - g, 150 - g, 130 + 2 * g, 26 + 2 * g); c.fill(); c.move_to(176 - g, 270 - g); c.line_to(336 + g, 270 - g); c.line_to(366 + g, 560); c.line_to(146 - g, 560); c.close_path(); c.fill(); c.rectangle(176 - g, 540, 66 + 2 * g, 240); c.fill(); c.rectangle(272 - g, 540, 66 + 2 * g, 240); c.fill(); c.set_line_width(56 + 2 * g); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(330, 310); c.line_to(420, 420); c.stroke(); c.move_to(180, 310); c.line_to(88, 230); c.stroke(); c.rectangle(362 - g, 440 - g, 132 + 2 * g, 110 + 2 * g); c.fill()
    P(rgb('6A6E58'), 12); P(rgb('8FD0F0'), 0); c.save(); c.rectangle(0, 600, 512, 200); c.clip(); P(rgb('6BC84F'), 0); c.restore()
def hole_(M): K.pic('silh', silh, M @ T(0, .94, .03) @ S(1.22, 1.87, 1), 512, 784, .8); [put('rock', M @ T(x, .06, z) @ S(s), rgb('A4A88A')) for x, z, s in ((-.5, .3, .10), (.4, .4, .13), (.1, .5, .08), (-.2, .25, .07), (.65, .25, .08))]
def fchair(M): put('soft', M @ T(0, .45, 0) @ S(.42, .04, .40), rgb('6A7084')); put('soft', M @ T(0, .78, -.20) @ S(.42, .26, .03), rgb('6A7084')); [put('cyl', M @ along((x, 0, z0), (x, z1, z2), .015), METAL) for x in (-.19, .19) for z0, z1, z2 in ((.2, .45, -.12), (-.22, .9, -.2))]
SEAT = dict(hip=.50, feet=((.11, 0, .38), (-.11, 0, .38)), hands=((.14, .62, .28), (-.14, .62, .28)))
def desk(t, lampc=True):
    """His kitchen table at night or by day: the binder stands here."""
    room(rgb('F4C98B'), rgb('B9794A'), -2.4); put('box', T(-1.7, 1.75, -2.34) @ S(1.3, 1.2, .04), rgb('8FD0F0'), .6); put('box', T(-1.7, 1.75, -2.31) @ S(.05, 1.2, .03), WHITE); put('soft', T(1.9, .95, -2.05) @ S(.9, 1.9, .6), WHITE); put('box', T(1.6, 1.1, -1.73) @ S(.04, .4, .04), METAL); put('soft', T(0, .74, 0) @ S(2.2, .07, .95), WOOD); [put('box', T(x, .36, z) @ S(.08, .72, .08), WOOD_D) for x in (-1.0, 1.0) for z in (-.36, .36)]; saw(T(1.9, 1.98, -2.0) @ RX(-.3) @ RZ(.1), 1.0) if 0 else None
def desksaw(): put('box', T(1.05, 1.75, -2.30) @ S(.03, .10, .04), INK); saw(T(1.05, 1.60, -2.27) @ RZ(-math.pi / 2 + .1), 1.0)
def ostrich(M, t=0.0, i=0): c = rgb('3A3440'); n = rgb('F0B4A0'); b = .05 * math.sin(t * 9 + i); put('ball2', M @ T(0, 1.05, 0) @ S(.34, .30, .46), c); [put('ball', M @ T(x, 1.12, -.42) @ S(.17), WHITE) for x in (-.12, .12)]; [put('cyl', M @ along((x, .85, 0), (x, 0, .12 * math.sin(t * 9 + x * 20 + i)), .035), n) for x in (-.13, .13)]; put('cyl', M @ along((0, 1.2, .35), (0, 1.95 + b, .52), .055), n); H_ = M @ T(0, 2.02 + b, .56); put('ball2', H_ @ S(.12, .10, .13), n); put('taper', H_ @ T(0, -.02, .16) @ RX(math.pi / 2) @ S(.13, .14, .05), rgb('F2A03A')); [(put('ball', H_ @ T(s * .07, .045, .07) @ S(.052), WHITE), put('ball', H_ @ T(s * .075, .045, .115) @ S(.022), INK)) for s in (1, -1)]; [put('cone', H_ @ T(x, .12, -.02) @ RZ(-x * 4) @ S(.018, .10, .018), c) for x in (-.05, 0, .05)]
