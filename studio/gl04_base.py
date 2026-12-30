"""GL04, "No Weirdos": the timeline, Randy, Steve, Mabel, Mister Crump, the band, and the building. z > 0 is where the camera usually stands."""
from gl_set import *
from script_gl04 import LINES
from gg_beach import mask
GAP = dict(a1=.62, a2=.30, a3=.35, a4=.35, a5=.90, a6=.55, a7=.60, a8=.70, a9=.55, a10=.30, b1=.90, b2=.35, b3=.35, b4=.45, b5=1.05, b6=.40, b7=.65, b8=.55, b9=.70, b10=.45, b11=.35, b12=1.25, b13=.40, b14=.30, b15=.75, b16=.55, b17=.55, b18=.60, b19=.25, b20=.45, b21=.45, c1=1.30, c2=.40, c3=1.65, c4=.30, c5=.25, c6=.25, c7=.40, c8=.75, c8d=.20, t1=.45, c9=.45, t2=.40, c10=.35, t3=.45, c11=.70, c12=.40, c13=.65, c14=.45, d1=1.00, d2=1.35, d3=1.05, d4=.40, d5=.30, d6=.55, l1=.35, d7=.45, d8=1.10, l2=.95, d9=.45, d10=.35, d10d=.55, d11=.25, d12=.30, d13=1.05, d14=.70, d15=6.60, e1=.90, e2=.45, e2d=.35, e3=.60, l3=.40, e4=.55, e5=.45, e6=1.15, e7=.60, e8=.25, e9=.30, e10=.75, m1=.40, e11=.75, e12=.60, f1=1.20, m2=.90, f2=.50, m3=.80, f3=.75, m4=.40, f4=.55, m5=.40, f5=.75, f6=.50, f7=.35, f8=.45, m6=.35, f9=.30, m7=.65, f10=1.05, f11=.40, f12=.45, m8=.45, f13=.60, g1=.85, g2=.50, g3=.55, g4=.45, g5=.45, g6=.60, g7=.90, g8=8.60, t4=.85, g9=.60, g10=.35, c15=.55, t5=.65, g11=.40, t6=.45, g12=.95, t7=.80, h1=.95, h2=.30, h3=.60, m9=.40, h4=.55, h5=.40, m10=1.60, h6=.50, m11=.40, h7=.45, h8=1.55)
HOLD = dict(a4=.2, c2=.3, d14=0, g7=0, h7=.2, h8=5.2, e9=.2)
TOTAL = setup('gl04', LINES, GAP, HOLD)
WALL, FLOOR, HALLW, HALLF = rgb('F0C05A'), rgb('B9794A'), rgb('B97F9E'), rgb('6A4A5E')
GOLD_ = rgb('FFC21F')
DAYL = dict(IN, sun=(.30, .62, .85), sunc=(.70, .60, .44), ambs=(.60, .57, .60), ambg=(.42, .38, .40))
EVEN = dict(IN, sun=(-.55, .45, .75), sunc=(.80, .52, .30), ambs=(.50, .45, .54), ambg=(.36, .30, .34))
NITE = dict(sun=(-.40, .62, .75), sunc=(.36, .40, .60), ambs=(.33, .37, .56), ambg=(.22, .22, .36), low=rgb('2B3C78'), high=rgb('0D1438'), fogd=0, lampp=(-1.2, 1.9, -.6), lampc=(.75, .56, .28), lampr=5.0)
HALL_ = dict(IN, sun=(.25, .60, .85), sunc=(.50, .44, .38), ambs=(.60, .56, .62), ambg=(.42, .36, .42)); HALLB = dict(HALL_, sun=(.10, .22, -.95), sunc=(.30, .27, .24), ambs=(.66, .62, .66), ambg=(.48, .42, .48), lampp=(.3, 2.0, -1.0), lampc=(.55, .45, .32), lampr=5.0)
BASEL = dict(sun=(-.35, .70, .70), sunc=(.22, .22, .30), ambs=(.34, .35, .46), ambg=(.24, .22, .30), low=rgb('3A3F58'), high=rgb('23263C'), fogd=0, lampp=(.2, 2.2, .7), lampc=(1.0, .74, .40), lampr=5.5)
STORM = dict(NITE, lampp=(0, 2.6, .5), lampc=(.80, .60, .32), lampr=6.0, sunc=(.42, .42, .56), ambs=(.42, .42, .56), ambg=(.30, .28, .38))
# ---------- glow ----------
def glowing(f, e=.42):
    """Whatever f puts into the picture shines a little by itself."""
    n = {k: len(v) for k, v in K.inst.items()}; m = len(K.pics); r = f()
    for p, l in K.inst.items():
        for i in range(n.get(p, 0), len(l)): l[i][19] = max(l[i][19], e)
    K.pics[m:] = [(a, b, max(c, e), d) for a, b, c, d in K.pics[m:]]; return r
# ---------- Randy ----------
RED_, PINK_ = rgb('FF4E32'), rgb('FF6FB8')
def tubeface(c, mood='grin'):
    for s in (-1, 1): x = 256 + s * 92; c.arc(x, 190, 74, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.arc(x + 14 * s * (mood == 'grin'), 200 if mood != 'sad' else 222, 34 if mood != 'shock' else 16, 0, 7); c.fill()
    if mood == 'lash': [(c.set_line_width(13), c.move_to(256 + s * (92 + 50 * math.sin(a)), 190 - 66 * math.cos(a)), c.line_to(256 + s * (92 + 82 * math.sin(a)), 190 - 108 * math.cos(a)), c.stroke()) for s in (-1, 1) for a in (.1, .6, 1.1)]
    c.set_line_width(12)
    if mood == 'sad': c.arc(256, 450, 80, math.pi * 1.15, math.pi * 1.85); c.set_line_width(20); c.stroke()
    else: c.move_to(120, 318); c.curve_to(150, 480, 362, 480, 392, 318); c.close_path(); c.set_source_rgb(*rgb('7A1F2B')); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.set_source_rgb(1, 1, 1); c.rectangle(158, 324, 196, 32); c.fill()
def fanbox(M, t=0.0, on=1.0, quiet=0):
    put('soft', M @ T(0, .17, 0) @ S(.62, .34, .52), rgb('3F4766')); put('cyl20', M @ T(0, .36, 0) @ S(.25, .06, .25), INK); put('cyl20', M @ T(0, .17, .262) @ RX(math.pi / 2) @ S(.13, .02, .13), INK); [put('soft', M @ T(0, .17, .276) @ RZ(t * 22 * on + i * 2.09) @ T(0, .055, 0) @ S(.05, .10, .01), METAL) for i in range(3)]; put('ball', M @ T(.24, .27, .265) @ S(.02), rgb('6BFF7A') if on else rgb('5A2020'), on)
    if quiet: put('soft', M @ T(-.05, .20, .34) @ RZ(.12) @ S(.62, .40, .16), WHITE)
def randy(M, t, k=1.0, amp=1.0, w=5.2, col=RED_, hair=rgb('FFD23F'), mood='grin', aim=None, fan_=1, quiet=0, s=1.0, base=True, arms=None, sway=0.0, tag=0):
    """A tube man, 2.75 high. k 0..1: how full of air. aim: a point in the world both arms point at. arms: angle the arms are held at instead of waving."""
    M = M @ S(s); base and fanbox(M, t, fan_, quiet); P = M @ T(0, .36, 0); sg = .235 * (.35 + .65 * k); n = 10; H_ = None
    for i in range(n):
        a = amp * (math.sin(t * w - i * .55) * (.035 + .012 * i) + .055 * math.sin(t * w * .47 + 1)) * k + (1 - k) * 1.32 * (-1) ** i + sway * .04 * i; b = amp * math.sin(t * w * .73 - i * .5 + 1) * (.012 + .005 * i) * k; P = P @ RZ(a if i or k < 1 else a * .4) @ RX(b); r = lerp(.25, .185, i / n) * (.55 + .45 * k); put('cyl', P @ T(0, sg / 2, 0) @ S(r, sg * 1.18, r), col); put('ball', P @ T(0, sg, 0) @ S(r * .99), col)
        if i == 8: H_ = P
        if i == 5 and k > .2:
            for q in (1, -1):
                A_ = at(P, (q * r * .8, sg * .5, 0))
                if aim is not None: d = np.array(aim, float) - A_; d /= np.linalg.norm(d); pts = [tuple(np.array(A_) + d * .21 * j * k + np.array([0, .05 * math.sin(t * 14 - j * 1.3 + q), .03 * math.cos(t * 11 - j)])) for j in range(6)]
                else:
                    Q = P @ T(q * r * .8, sg * .5, 0) @ RZ(-q * (1.25 if arms is None else arms)); pts = [at(Q, (0, 0, 0))]
                    for j in range(5): Q = Q @ RZ(q * (.24 + amp * .55 * math.sin(t * w * 1.35 - j * .9 + q * .8)) if arms is None else amp * .16 * math.sin(t * w * 1.5 - j + q)) @ T(0, .20 * k, 0); pts.append(at(Q, (0, 0, 0)))
                [put('cyl', along(a_, b_, .078 - .006 * j), col) for j, (a_, b_) in enumerate(zip(pts, pts[1:]))]; [put('ball', T(*p_) @ S(.077 - .006 * j), col) for j, p_ in enumerate(pts)]; e = np.array(pts[-1]); d = e - np.array(pts[-2]); d /= np.linalg.norm(d) + 1e-6; [put('cyl', along(tuple(e), tuple(e + d * .17 + np.array([.07 * math.sin(t * 17 + g * 2.1 + q), .06 * math.cos(t * 15 + g * 1.7), .05 * (g - 1)])), .015), hair) for g in range(3)]
        P = P @ T(0, sg, 0)
    TP = P; [put('soft', TP @ RY(g * 1.05) @ RX(.35 + .22 * math.sin(t * 13 + g)) @ T(0, .20, 0) @ S(.05, .34, .012), hair) for g in range(6)]
    r = .205 * (.55 + .45 * k); K.pic(('tube', mood), lambda c: tubeface(c, mood), H_ @ T(0, sg * .85, .012) @ S(r * 1.10, .50 * (.4 + .6 * k), r * 1.12), face=True)
    if tag: Q = H_ @ T(.13, -.42, .20) @ RZ(-.16); put('soft', Q @ S(.42, .26, .012), WHITE); K.pic(('saletag', tag), lambda c: (ctext(c, 'SALE', 256, 130, 130, RED), ctext(c, tag, 256, 270, 130, INK)), Q @ T(0, 0, .010) @ S(.40, .25, 1), 512, 320, .3)
    return H_
def limp(M, col=RED_, hair=rgb('FFD23F'), mood='sad', fan_=True):
    """Unplugged: an empty tube on the floor, its face up."""
    fan_ and fanbox(M, 0, 0); P = [(0, .36, 0), (.05, .30, .30), (.10, .08, .55), (.28, .05, .85), (.62, .05, 1.02), (1.0, .05, 1.0), (1.36, .05, .86), (1.72, .05, .80), (2.10, .05, .86)]
    for i, (a, b) in enumerate(zip(P, P[1:])): a, b = np.array(a), np.array(b); d = b - a; L = np.linalg.norm(d); put('soft', M @ T(*((a + b) / 2)) @ RY(math.atan2(d[0], d[2])) @ RX(-math.asin(d[1] / L)) @ S(.40, .07, L * 1.25), mix(col, INK, .05 * (i % 2)))
    [put('soft', M @ T(1.05 + .12 * j * q, .045, 1.0 + q * (.24 + .15 * j)) @ RY(.5 * q) @ S(.14, .05, .26), col) for q in (1, -1) for j in range(4)]; put('soft', M @ T(2.30, .05, .90) @ RY(1.7) @ S(.42, .08, .40), col); [put('soft', M @ T(2.62, .04, .72 + .09 * g) @ RY(.2 * g) @ S(.34, .012, .05), hair) for g in range(5)]; K.pic(('tube', mood), lambda c: tubeface(c, mood), M @ T(2.18, .115, .885) @ RY(-1.45) @ RX(-math.pi / 2) @ S(.40, .44, 1))
def scap(M):
    """Steve's nightcap: blue, with a yellow ball (a red one looks like Christmas)."""
    b = rgb('3F63C8'); put('cyl20', M @ T(0, .02, 0) @ S(.24, .07, .24), rgb('BFD4F8')); put('cone20', M @ T(.04, .22, 0) @ RZ(-.22) @ S(.21, .40, .21), b); put('cone', M @ along((.10, .38, 0), (.30, .26, 0), .07), b); put('ball', M @ T(.32, .20, 0) @ S(.065), GOLD_); [put('ball', M @ T(.13 * math.sin(a), .13 + .05 * (i % 2), .16 * math.cos(a) + .01) @ S(.022, .022, .014), rgb('FFE9A0')) for i, a in enumerate((-1.0, -.35, .35, 1.0))]
# ---------- Steve ----------
BRN, BRN_D, BRN_L = rgb('8A5A3A'), rgb('5E3A26'), rgb('D9B48A')
def bear(M, t=0.0, hands=((.50, .82, .16), (-.50, .82, .16)), feet=((.20, 0, 0), (-.20, 0, 0)), hip=.72, lean=0.0, yaw=0.0, nod=0.0, tilt=0.0, eye=1.0, brow=0.0, by=0, look_=(0, 0), mouth=0.0, cap=0, glasses=0, smile=0, tie=0):
    """Steve, 2.1 high, very calm."""
    M = M @ S(1.12); B = M @ T(0, hip, 0) @ RX(lean); b = .010 * math.sin(t * 2.2); put('ball2', B @ T(0, .20, 0) @ S(.42, .50 + b, .36), BRN); put('ball2', B @ T(0, .16, .075) @ S(.32, .39, .31), BRN_L); put('ball2', B @ T(0, .52, 0) @ S(.33, .28, .28), BRN); put('ball', B @ T(0, -.10, -.36) @ S(.10), BRN)
    for s, f in zip((1, -1), feet): a = (s * .19, hip - .08, 0); limb(M, a, (f[0], f[1] + .12, f[2]), .30, .30, (s * .25, 0, 1), .155, BRN, BRN, .135); put('soft', M @ T(f[0], f[1] + .07, f[2] + .06) @ S(.27, .14, .38), BRN_D)
    for s, h in zip((1, -1), hands): a = at(T(0, hip, 0) @ RX(lean), (s * .30, .56, 0)); put('ball', M @ T(*a) @ S(.145), BRN); e = limb(M, a, h, .32, .30, (s * .7, -.7, -.4), .115, BRN, BRN, .105); put('ball', M @ T(*e) @ S(.125), BRN_D)
    if tie: put('soft', B @ T(0, .60, .27) @ S(.10, .07, .06), RED); put('taper', B @ T(0, .38, .335) @ RX(math.pi - .1) @ S(.15, .40, .03), RED)
    H_ = B @ T(0, .86, .04) @ RY(yaw) @ RX(nod) @ RZ(tilt); put('ball2', H_ @ S(.285, .255, .255), BRN); [(put('ball', H_ @ T(s * .215, .205, -.03) @ S(.092, .092, .055), BRN), put('ball', H_ @ T(s * .215, .205, .012) @ S(.055, .055, .03), BRN_L)) for s in (1, -1)]
    J = H_ @ T(0, -.075, .21); put('soft', J @ RX(mouth * .5) @ T(0, -.062, .015) @ S(.20, .055, .17), mix(BRN_L, INK, .12)); mouth > .15 and put('soft', J @ RX(mouth * .25) @ T(0, -.035, .02) @ S(.17, .05, .16), rgb('7A1F2B')); put('soft', J @ T(0, .015, .035) @ S(.235, .125, .20), BRN_L); put('soft', J @ T(0, .070, .125) @ S(.105, .065, .06), NOSE)
    if smile: [put('soft', J @ T(s * .085, -.030, .115) @ RZ(s * .65) @ S(.06, .014, .03), NOSE) for s in (1, -1)]
    for s in (1, -1):
        E = H_ @ T(s * .105, .055, .218); o = max(.10, min(1.15, eye)); put('ball', E @ S(.050, .054 * o, .032), WHITE if eye > .15 else BRN_D); eye > .15 and put('ball', E @ T(look_[0] * .018, look_[1] * .016 * o, .024) @ S(.024, .028 * min(1, o), .016), INK)
        if eye < .85: put('soft', E @ T(0, .050 * (.25 + .7 * eye), .010) @ S(.125, .056 * (1.1 - eye) + .022, .062), mix(BRN, INK, .10))
        put('soft', E @ T(0, .088 + by * .01, .006) @ RZ(-s * brow * .5) @ S(.105, .028, .035), BRN_D); glasses and ring(E @ T(0, 0, .045), .072, .011, INK)
    if cap: scap(H_ @ T(0, .20, -.02) @ S(1.05))
    return H_
def sleeper(t, roll=0.0, M=None, eye=0.0, wave=0.0, **k):
    """Steve in Greg's bed (on `bunk`), the head to -x."""
    br = .018 * math.sin(t * 1.9); up = (-1, .20, 0); f = (0, math.cos(roll), math.sin(roll)); Q = lay((.10, .84 + br, -1.05), up, f, 1.0)
    H_ = bear(Q, t, eye=eye, cap=1, hands=((.34, .98, .34), (-.34, .98, .34 + wave * .55)), feet=((.17, .10, .05), (-.17, .10, .05)), mouth=.18 + .14 * math.sin(t * 1.9), **k); return Q, H_
def bunk(t, cover=1):
    """Greg's bed from the side, the pillow at -x."""
    put('soft', T(0, .25, -1.05) @ S(2.7, .24, 1.35), WOOD_D); put('soft', T(0, .46, -1.05) @ S(2.6, .24, 1.28), WHITE); put('soft', T(-1.40, .72, -1.05) @ S(.12, 1.30, 1.45), WOOD); put('soft', T(-.95, .66, -1.05) @ RZ(.10) @ S(.55, .20, .95), rgb('BFE0F7'))
    if cover: br = .02 * math.sin(t * 1.9); put('ball2', T(.58, .70, -1.05) @ S(.95, .50 + br, .70), rgb('4F7FD8')); put('soft', T(.60, .56, -.44) @ S(1.55, .30, .16), rgb('4F7FD8')); [put('ball2', T(1.20, .86, -1.05 + s * .22) @ S(.20, .26, .17), rgb('5F8FE4')) for s in (1, -1)]
def bedroom(t, night=1, door=0.0, snow=1):
    room(rgb('8FA3D6'), rgb('8A6A5A'), -2.0); windowf(.9, 1.95, -1.93, 1.1, 1.0, rgb('27407A') if night else rgb('CFE4F4'), .8); door_(T(2.75, 0, -1.95), rgb('EDEFF4'), door)
    if snow: [put('ball', T(.42 + .96 * ((i * .37) % 1), 1.50 + .9 * (1 - ((t * .13 + i * .29) % 1)), -1.88) @ S(.018), WHITE, 1.0) for i in range(14)]
    put('soft', T(-1.95, .32, -1.45) @ S(.55, .64, .5), WOOD_D); put('cyl20', T(-1.95, .76, -1.45) @ S(.13, .24, .13), rgb('FFB52E')); put('cyl20', T(-1.95, .90, -1.45) @ S(.14, .05, .14), WHITE); K.pic('honey', lambda c: ctext(c, 'HONEY', 128, 84, 72, INK), T(-1.95, .75, -1.315) @ S(.24, .11, 1), 256, 118)
# ---------- Mister Crump ----------
CRUMP = dict(skin='EDBE98', hair='4A3426', top='9A6038', legs='4E3A30', tie='2F8A6A', style='bald', wide=1.24)
def goldclip(M, s=1.0, gold=0): M = M @ S(s); put('soft', M @ S(.32, .42, .022), GOLD_ if gold else WOOD_D, .25 * gold); put('box', M @ T(0, -.015, .014) @ S(.27, .35, .006), WHITE); put('soft', M @ T(0, .185, .02) @ S(.13, .05, .03), METAL); [put('box', M @ T(0, .09 - .06 * i, .019) @ S(.20, .012, .004), mix(INK, WHITE, .4)) for i in range(4)]
def twinkle(M, t, s=.22): q = max(0, math.sin(t * 5.0)); q > .05 and K.pic('spark', spark, M @ RZ(t * 1.4) @ S(s * q), 128, 128, 1.0)
def crump(M, t, gold=0, clip=1, hat_=1, **k):
    """gold 0..5: a tooth, a hat, shoes, a chain, a golden clipboard. The landlord. He has a clipboard."""
    kw = {**CRUMP, **dict(hands=((.24, .98, .30), (-.30, .76, .06))), **k}
    if gold >= 3: kw['shoe'] = 'FFC21F'
    H_ = person(M, t, **kw); [put('soft', H_ @ T(s * .075, .118, .19) @ RZ(-s * .25) @ S(.13, .035, .05), rgb('4A3426')) for s in (1, -1)] if 0 else None
    if gold >= 1 and kw.get('mouth') in ('grin', 'open', 'yell', 'grit'): put('soft', H_ @ T(.042, -.112, .205) @ S(.040, .040, .02), GOLD_, .6); twinkle(H_ @ T(.042, -.10, .235), t, .12)
    if gold >= 2 and hat_: fedora(H_, GOLD_)
    if gold >= 4: B = M @ T(0, kw.get('hip', .80), 0) @ RX(kw.get('lean', 0)); [put('ball', B @ T(.15 * math.sin(a), .42 - .13 * math.cos(a * .5) ** 2 * (abs(a) < 2) , .13 + .06 * math.cos(a)) @ S(.030), GOLD_, .3) for a in np.linspace(-1.5, 1.5, 9)]
    if clip: h = kw['hands'][0]; goldclip(M @ T(h[0] - .05, h[1] + .12, h[2] + .07) @ RX(-.25) @ RY(math.pi if clip == 2 else 0), 1.0, gold >= 5)
    return H_
def coin(M, s=1.0): M = M @ S(s); put('cyl20', M @ RX(math.pi / 2) @ S(.10, .022, .10), GOLD_, .25); ring(M @ T(0, 0, .011), .092, .012, mix(GOLD_, INK, .18), 16); K.pic('coin', lambda c: ctext(c, '20', 128, 168, 128, rgb('9A6A10')), M @ T(0, 0, .0135) @ S(.17, .17, 1), 256, 256, .25)
# ---------- Mabel ----------
def mabel(M, t, tail=1, glasses=1, e=.40, **k):
    """She has been here since 1911."""
    kw = dict(skin='DCEFFA', hair='F6FBFF', top='9CCBEC', legs='7FB4DE', shoe='7FB4DE', style='bun', skirt=True, eye=.85, brow=.3, mouth='smile', feet=((.06, .34, -.10), (-.06, .34, -.10)), hands=((.12, .86, .24), (-.12, .86, .24))); kw.update(k); Q = M @ T(0, .06 + .035 * math.sin(t * 2.1), 0)
    def f():
        hp = kw.get('hip', .80); B = Q @ T(0, hp, 0) @ RX(kw.get('lean', 0)); to, le, sk = rgb(kw['top']), rgb(kw['legs']), rgb(kw['skin']); put('bell2', B @ T(0, -.15, 0) @ S(.285, .46, .24), le); put('bell', B @ T(0, .25, 0) @ S(.215, .48, .165), to); put('ball', B @ T(0, .46, 0) @ S(.18, .07, .13), to)
        for s, h in zip((1, -1), kw['hands']): a = at(T(0, hp, 0) @ RX(kw.get('lean', 0)), (s * .205, .42, 0)); put('ball', Q @ T(*a) @ S(.072), to); e_ = limb(Q, a, h, .27, .26, (s * .55, -.8, -.45), .058, to, to, .052); put('ball', Q @ T(*e_) @ S(.060), sk)
        N = B @ T(0, .52, 0); put('cyl', N @ S(.055, .12, .055), sk); H_ = N @ RY(kw.get('yaw', 0)) @ RX(kw.get('nod', 0)) @ RZ(kw.get('tilt', 0)) @ T(0, .25, .01); folkhead(H_, sk, rgb(kw['hair']), 'bun', False, None, kw['brow'], kw.get('by', 0), kw['eye'], kw.get('look_', (0, 0)), kw['mouth'], t=t); glasses and [ring(H_ @ T(s * .085, .015, .222), .060, .010, rgb('5A7AA8'), 10) for s in (1, -1)]; [put('ball', B @ T(.11 * math.sin(a), .47 - .05 * math.cos(a), .03 + .12 * math.cos(a)) @ S(.022), WHITE) for a in np.linspace(-1.4, 1.4, 7)]
        if tail: [put('ball', Q @ T(.05 * math.sin(t * 2.4 + i), hp - .36 - .085 * i, -.03 * i - .015 * i * i) @ S(.255 - .042 * i, .10, .22 - .036 * i), mix(rgb('7FB4DE'), WHITE, .10 * i)) for i in range(6)]
        return H_
    return glowing(f, e)
# ---------- the band ----------
BANDC_ = rgb('C8283A'); BSK = ['F0B48A', '8A5638', 'E3A67A', 'F4C6A0', 'C98A5E', '6E4530', 'EBC09A', 'D9A074']; KINDS = ['trumpet', 'tuba', 'drum', 'trombone', 'flute', 'trumpet', 'trombone', 'trumpet']
def tromb(M, s=1.0, sl=0.0):
    """A trombone, the mouthpiece at the origin, it points to +z. sl 0..1: the slide."""
    M = M @ S(s); g = GOLD; [put('cyl', M @ along((x, 0, .05), (x, 0, .75 + .35 * sl), .014), g) for x in (0, .09)]; put('cyl', M @ along((0, 0, .75 + .35 * sl), (.09, 0, .75 + .35 * sl), .016), g); put('cyl', M @ along((.09, 0, .05), (.09, .12, -.10), .016), g); put('cyl', M @ along((.09, .12, -.10), (.09, .12, .45), .018), g); put('cone20', M @ T(.09, .12, .55) @ RX(-math.pi / 2) @ S(.13, .26, .13), g); put('cyl20', M @ T(.09, .12, .675) @ RX(math.pi / 2) @ S(.122, .012, .122), mix(g, INK, .45)); put('ball', M @ S(.028), g)
def bmini(M, i, t, step=0.0, play=1, kind=None, eye=1.0, brow=0.0, look=0, socks=1, pil=0, aim=None, hat=1, mouth=None, arms=1):
    """One of the thirty one. step: the phase of his feet, play: lifts his horn, pil: a pillow over the bell, aim: points there."""
    kd = kind or KINDS[i % 8]; sk = rgb(BSK[(i * 3) % 8]); y = .03 * abs(math.sin(step)); M = M @ T(0, y, 0) @ S(.96 + .05 * ((i * 7) % 3 - 1), .96 + .06 * ((i * 5) % 3 - 1), 1); s0 = math.sin(step)
    for s in (1, -1): up = .16 * max(0, s * s0); put('cyl', M @ along((s * .08, .70, 0), (s * .09, .14 + up, .02 + up * .6), .062), rgb('FBF7EE')); put('soft', M @ T(s * .09, .05 + up, .05 + up * .6) @ S(.11, .10, .23), rgb('4F9BE8') if socks else INK)
    put('bell', M @ T(0, .92, 0) @ S(.21, .56, .165), BANDC_); put('cyl', M @ T(0, .72, 0) @ S(.205, .05, .165), GOLD); [put('box', M @ T(0, .88 + .08 * j, .150 - .010 * j) @ S(.16, .022, .02), GOLD) for j in range(3)]; H_ = M @ T(0, 1.38, 0) @ RY(look); put('ball2', H_ @ S(.195, .225, .195), sk); a, b = C.HAIR, C.SKIN; hc = rgb(('3A2A22', '1D1512', '8A3A22', 'C9CCD6')[i % 4]); C.HAIR, C.SKIN = hc, sk; mo = mouth or ('open' if play and kd != 'drum' else 'flat'); q = (round(brow, 1), 0, round(eye, 1), 0, 0, mo, False, False, False); K.pic(('bmini', sk, hc) + q, lambda c: face_you(c, *q), H_ @ S(.200, .230, .200), face=True); C.HAIR, C.SKIN = a, b; put('ball', H_ @ T(0, .02, -.05) @ S(.20, .20, .18), hc)
    if hat: put('cyl20', H_ @ T(0, .30, 0) @ S(.175, .27, .175), BANDC_); put('cyl20', H_ @ T(0, .175, 0) @ S(.19, .045, .19), INK); put('soft', H_ @ T(0, .16, .18) @ S(.24, .025, .12), INK); put('cone', H_ @ T(0, .52, 0) @ S(.045, .20, .045), WHITE)
    hd = [(.16, 1.0, .24), (-.16, 1.0, .24)]; L_ = .26 * abs(math.sin(step))
    if aim is not None: d = np.array(aim, float) - np.array(at(M, (0, 1.15, 0))); d = np.linalg.inv(M[:3, :3]) @ d; d /= np.linalg.norm(d); hd[0] = tuple(np.array((.18, 1.12, .02)) + d * (.80 if d[1] > .9 else .50))
    elif kd in ('trumpet', 'flute', 'trombone'): z = 1.36 if play else .98; hd = [(.05, z - .03, .40), (-.05, z - .03, .32)] if kd != 'flute' else [(.24, z - .02, .24), (.05, z - .02, .26)]
    if kd == 'tuba': put('cone20', M @ T(.26, 1.80, .02) @ RX(math.pi) @ S(.34, .50, .34), GOLD); put('cyl20', M @ T(.26, 2.045, .02) @ S(.33, .015, .33), rgb('8A6A1A')); put('cyl', M @ T(.26, 1.22, .08) @ S(.07, .75, .07), GOLD); ring(M @ T(.08, .98, .26), .19, .085, GOLD, 10); pil and put('soft', M @ T(.26, 2.10, .02) @ RZ(.1) @ S(.56, .18, .46), WHITE)
    elif kd == 'drum': put('cyl20', M @ T(0, .80, .40) @ S(.25, .24, .25), WHITE); [put('cyl20', M @ T(0, q_, .40) @ S(.26, .04, .26), BANDC_) for q_ in (.69, .91)]; hd = [(.18, 1.02 + .12 * math.sin(step * 2), .40), (-.18, 1.02 - .12 * math.sin(step * 2), .40)]; pil and put('soft', M @ T(0, .97, .40) @ S(.52, .12, .46), WHITE)
    elif aim is None and kd == 'trumpet': Q = M @ T(0, 1.34 if play else .98, .22); put('cyl', Q @ along((0, 0, 0), (0, 0, .46), .024), GOLD); put('cone20', Q @ T(0, 0, .52) @ RX(-math.pi / 2) @ S(.115, .20, .115), GOLD); put('soft', Q @ T(0, -.05, .2) @ S(.05, .10, .16), GOLD); pil and put('soft', Q @ T(0, 0, .66) @ S(.36, .30, .16), WHITE)
    elif aim is None and kd == 'trombone': Q = M @ T(0, 1.34 if play else .98, .22); tromb(Q, .9, .5 + .5 * math.sin(step * 1.0 + i)); pil and put('soft', Q @ T(.08, .11, .66) @ S(.36, .32, .16), WHITE)
    elif aim is None and kd == 'flute': put('cyl', M @ along((-.05, 1.34 if play else .98, .23), (.50, 1.32 if play else .98, .20), .018), rgb('DCE4F0'))
    [(put('cyl', M @ along((s * .19, 1.12, 0), h, .055), BANDC_), put('ball', M @ T(*h) @ S(.058), WHITE)) for s, h in zip((1, -1), hd) if arms]
    return H_
def cymbal(M, r=.36): put('cyl20', M @ RX(math.pi / 2) @ S(r, .018, r), GOLD, .1); put('cyl20', M @ RX(math.pi / 2) @ S(r * .30, .05, r * .30), mix(GOLD, WHITE, .2)); put('ball', M @ T(0, 0, -.05) @ S(.05), RED)
LENNY = dict(skin='F0C6A4', hair='D98A3A', top='6A8FC8', legs='5A5E72', style='curl', wide=.90)
def lenny(M, t, band=0, sp=1, **k):
    H_ = person(M @ S(.92), t, **{**LENNY, **(dict(top='C8283A', legs='FBF7EE') if band else {}), **k}); sp and [ring(H_ @ T(s * .085, .015, .222), .064, .012, INK, 10) for s in (1, -1)]
    if band: put('cyl20', H_ @ T(0, .33, -.01) @ S(.185, .28, .185), BANDC_); put('cyl20', H_ @ T(0, .20, -.01) @ S(.20, .05, .20), INK); put('soft', H_ @ T(0, .18, .19) @ S(.26, .03, .13), INK); put('cone', H_ @ T(0, .57, 0) @ S(.05, .22, .05), WHITE)
    return H_
# ---------- the flat ----------
def sweater(M, col=rgb('4DA58A')): put('soft', M @ T(0, .11, 0) @ S(.38, .24, .27), col); [put('soft', M @ T(0, y, 0) @ S(.385, .03, .275), WHITE) for y in (.07, .15)]; [put('soft', M @ T(s * .24, .06, .02) @ RZ(-s * .5) @ S(.09, .22, .10), col) for s in (1, -1)]
def fridgeb(M, op=0.0, stuff=0): c = rgb('DDE6EE'); put('soft', M @ T(0, 1.0, 0) @ S(.92, 2.0, .72), c); put('box', M @ T(0, 1.42, .365) @ S(.90, .02, .01), METAL); [put('soft', M @ T(-.36, y, .39) @ S(.04, h, .05), METAL) for y, h in ((1.68, .28), (1.05, .48))]
def flat(t, r=1, hush=0, night=0, bdoor=0.0, couch=1, stage=0, rk=None, seats=1, win=None, shh=0, dr=None):
    """Greg's one bedroom, from the front door. The kitchen is on the left, the couch in the middle, Randy in the corner, the bedroom door on the right."""
    room(WALL, FLOOR, -2.8); [K.pic(('sidew', s), lambda c: (c.set_source_rgb(*mix(WALL, INK, .07)), c.paint()), T(s * 4.9, 2.6, 1.0) @ RY(-s * math.pi / 2) @ S(8, 5.4, 1), 64, 64) for s in (1, -1)]
    counter(-4.75, -2.95, -2.35, rgb('5FA8B8')); put('soft', T(-3.9, 2.15, -2.6) @ S(1.7, .75, .36), rgb('5FA8B8')); toastr(T(-3.35, .95, -2.35)) if not hush else sweater(T(-3.35, .95, -2.35)); put('cyl20', T(-4.2, 1.03, -2.3) @ S(.16, .18, .16), rgb('D8503E')); fridgeb(T(-2.35, 0, -2.38))
    windowf(-.55, 1.95, -2.73, 1.5, 1.0, win or (rgb('27407A') if night else rgb('8FD0F0')), .75); couch and sofa_(T(-.45, 0, -1.95), rgb('5B78C8')); put('soft', T(-.3, .012, -.1) @ S(3.2, .02, 1.9), rgb('D8604E')); put('soft', T(-.3, .016, -.1) @ S(2.8, .02, 1.5), rgb('F6E2B8'))
    door_(T(3.05, 0, -2.75), rgb('EDEFF4'), bdoor); shh and plate(T(3.05, 1.55, -2.62) @ RZ(.05), ['SHH!'], .56, .34, WHITE, col=WHITE, ink=RED); r and randy(T(1.55, 0, -1.95), t, **(rk or {}))
    if dr: [put('box', T(3.05, .0, -2.6) @ S(.01), INK)]
def bathroom(t, tub=1):
    room(rgb('9FD4CE'), rgb('DDE6EA'), -1.8); put('box', T(0, .75, -1.73) @ S(18, 1.5, .04), WHITE); [put('box', T(x, .75, -1.705) @ S(.02, 1.5, .01), rgb('C8D8DC')) for x in np.arange(-4, 4.1, .4)]; [put('box', T(0, y, -1.705) @ S(18, .02, .01), rgb('C8D8DC')) for y in (.4, .8, 1.2)]
    if tub: put('soft', T(0, .36, -.95) @ S(2.2, .60, 1.05), WHITE); put('soft', T(0, .66, -.95) @ S(2.32, .08, 1.15), mix(WHITE, INK, .05)); put('soft', T(0, .69, -.95) @ S(1.95, .05, .80), rgb('8FD8F0')); put('cyl', T(1.0, .95, -1.35) @ S(.03, .6, .03), METAL); put('cyl', along((1.0, 1.2, -1.35), (.78, 1.2, -1.2), .03), METAL)
def tub_front(): put('soft', T(0, .36, -.42) @ S(2.2, .60, .06), WHITE)
# ---------- the hall and the front door ----------
def nameplate(M, s): put('soft', M @ S(.30, .18, .03), GOLD); K.pic(('np', s), lambda c: ctext(c, s, 128, 108, 104, INK), M @ T(0, 0, .02) @ S(.28, .16, 1), 256, 146)
def adsheet(M, s=1.0, lines=2, r=0.0):
    """The ad. lines: how often NO WEIRDOS is underlined."""
    def d(c):
        c.set_source_rgb(1, 1, .96); c.paint(); ctext(c, 'ROOMMATE', 300, 130, 100, INK); ctext(c, 'WANTED', 300, 235, 100, INK); ctext(c, '$40', 300, 430, 190, rgb('2F9A5A')); ctext(c, 'NO WEIRDOS', 300, 590, 88, RED); c.set_source_rgb(*RED); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); [(c.move_to(70, 620 + 30 * i), c.curve_to(200, 606 + 30 * i, 400, 632 + 30 * i, 530, 614 + 30 * i), c.stroke()) for i in range(lines)]
    M = M @ RZ(r) @ S(s); put('box', M @ T(0, 0, -.004) @ S(.50, .60, .006), WHITE); K.pic(('ad', lines), d, M @ T(0, 0, .002) @ S(.50, .60, 1), 600, 720, .15); put('ball', M @ T(0, .27, .01) @ S(.022), RED)
def front(t, a=0.0, back_=1, ad=0, no='4B', mat=1, inside=1, wl=HALLW):
    """The wall between the hall (z > 0) and the flat (z < 0), the door is at x = 0. a: how far it is open (radians, into the flat)."""
    put('box', T(0, -.05, 2.0) @ S(30, .1, 4.0), HALLF); put('box', T(0, -.05, -3.5) @ S(30, .1, 7.0), FLOOR); [put('box', T(s * 5.60, 2.6, 0) @ S(10, 5.4, .12), wl) for s in (1, -1)]; put('box', T(0, 3.85, 0) @ S(1.3, 3.1, .12), wl); [put('box', T(s * 3.5, .10, .08) @ S(5.7, .2, .04), WHITE) for s in (1, -1)]; [put('box', T(s * 3.5, 1.0, .07) @ S(5.7, .05, .03), mix(wl, WHITE, .35)) for s in (1, -1)]
    [put('box', T(s * .62, 1.15, .02) @ S(.11, 2.35, .20), WHITE) for s in (1, -1)]; put('box', T(0, 2.33, .02) @ S(1.35, .11, .20), WHITE); D_ = T(-.56, 0, 0) @ RY(a) @ T(.56, 0, 0); c = rgb('3F8FA8'); put('box', D_ @ T(0, 1.13, 0) @ S(1.12, 2.24, .07), c); [put('soft', D_ @ T(0, y, z) @ S(.78, h, .02), mix(c, INK, .12)) for y, h in ((1.62, .80), (.62, .85)) for z in (.045, -.045)]; [put('ball', D_ @ T(.44, 1.02, z) @ S(.05), GOLD) for z in (.09, -.09)]; nameplate(D_ @ T(0, 1.86, .062), no)
    ad and adsheet(D_ @ T(0, 1.40, .066), 1.0, ad); mat and put('soft', T(0, .02, .62) @ S(1.1, .035, .62), rgb('A8763E'))
    if inside: put('box', T(0, 2.6, -4.2) @ S(16, 5.4, .1), WALL); windowf(1.4, 1.95, -4.13, 1.4, 1.0); sofa_(T(-1.5, 0, -3.4), rgb('5B78C8'))
    if back_: put('box', T(0, 2.6, 3.6) @ S(30, 5.4, .1), wl); put('box', T(0, 1.0, 3.53) @ S(30, .05, .03), mix(wl, WHITE, .35)); door_(T(-2.2, 0, 3.52) @ BACK, rgb('3F8FA8')); [(put('cyl', T(x, 2.15, 3.45) @ S(.03, .16, .03), GOLD), put('bell', T(x, 2.32, 3.42) @ S(.13, .20, .13), rgb('FFE6A8'), .8)) for x in (-.9, 1.6)]
    return D_
def hallway(t, ad=0, x0=0): """The hall alone, for people who stand in it."""; return front(t, 0, 0, ad, inside=0)
# ---------- the building, the basement ----------
def mabelb(t, night=0, name=1, lit=.3, people=0, close=0):
    """THE MABEL, 1904, four floors. The name has been there the whole time."""
    c = rgb('C8644E') if not night else rgb('A85A58'); put('box', T(0, .0, 3) @ S(80, .02, 7), rgb('CFC9BE')); put('box', T(0, .0, 8.6) @ S(80, .05, 4.4), rgb('555B6B')); [put('box', T(-20 + 3 * i, .03, 8.6) @ S(1.4, .02, .14), WHITE) for i in range(16)]
    put('box', T(0, 4.4, -1.6) @ S(9.6, 8.8, 3), c); [put('box', T(0, .2 + .42 * i, -.095) @ S(9.6, .02, .02), mix(c, INK, .10)) for i in range(21)]; put('soft', T(0, 8.95, -1.5) @ S(10.1, .40, 3.4), rgb('F2E2C0')); r = np.random.default_rng(4)
    for j in range(4):
        for i in range(5):
            x = (i - 2) * 1.85
            if j < 2 and i == 2: r.random(); continue
            y = 1.35 + 1.95 * j + (.35 if j else 0); on_ = r.random() < lit; put('box', T(x, y, -.08) @ S(1.02, 1.22, .06), rgb('F2E2C0')); put('box', T(x, y, -.05) @ S(.84, 1.04, .05), rgb('FFE08A') if on_ else rgb('6F9CC4' if not night else '2B4276'), .9 if on_ else .25); put('box', T(x, y, -.02) @ S(.84, .04, .03), rgb('F2E2C0')); put('soft', T(x, y - .66, 0) @ S(1.15, .09, .22), rgb('F2E2C0'))
    put('box', T(0, 1.25, -.06) @ S(1.75, 2.5, .1), rgb('F2E2C0')); put('box', T(0, 1.15, -.01) @ S(1.35, 2.25, .06), rgb('2F6A5A')); put('box', T(0, 1.15, .03) @ S(.03, 2.25, .02), INK); [put('box', T(s * .33, 1.45, .03) @ S(.46, 1.2, .02), rgb('BFE6F7'), .3) for s in (1, -1)]; [put('ball', T(s * .09, 1.05, .06) @ S(.045), GOLD) for s in (1, -1)]; put('soft', T(0, .07, .55) @ S(2.2, .14, 1.1), rgb('D9D0C0'))
    put('soft', T(0, 2.86, .02) @ S(4.4, .66, .16), rgb('F2E2C0')); name and K.pic('mabelname', lambda c_: (ctext(c_, 'THE MABEL', 512, 108, 112, rgb('5A2A2A')), ctext(c_, '1904', 930, 104, 44, rgb('9A6A4A')), ctext(c_, 'EST.', 94, 104, 44, rgb('9A6A4A'))), T(0, 2.86, .106) @ S(4.3, .60, 1), 1024, 143, .1)
    [building(T(x, 0, -1.8), 6.2, h, rgb(q), 3 + i, lit=lit) for i, (x, h, q) in enumerate(((-8.2, 7, '9AA8C8'), (8.2, 6, 'D9B06A'), (-14.6, 9, 'C98A8A'), (14.6, 9, '8FB8A0')))]; [(put('cyl', T(x, .9, 4.4) @ S(.05, 1.8, .05), rgb('3A4058')), put('ball2', T(x, 1.95, 4.4) @ S(.18), rgb('FFF2C0'), 1.0 if night else .4)) for x in (-3.6, 3.6)]; tree(T(-5.4, 0, 3.6), .8); tree(T(5.6, 0, 3.6), .75)
    if night: stars(50, y=(9, 40), z=-40)
def basement(t, dry=1):
    room(rgb('7A8098'), rgb('5E6274'), -2.0); [put('box', T(x, 2.6, -1.94) @ S(.03, 5.4, .02), rgb('6A708A')) for x in np.arange(-6, 6.1, .8)]; [put('box', T(0, y, -1.94) @ S(18, .03, .02), rgb('6A708A')) for y in np.arange(.4, 4, .45)]; [put('cyl', along((-8, 2.95, z), (8, 2.95, z), r_), rgb(q)) for z, r_, q in ((-1.6, .09, 'B87A4A'), (-1.35, .06, '8A93A8'))]
    for i, x in enumerate((-1.75, -.85)):
        j = .012 * math.sin(t * 40) * (dry and i); put('soft', T(x + j, .52, -1.5) @ S(.84, 1.02, .74), WHITE); put('cyl20', T(x + j, .50, -1.12) @ RX(math.pi / 2) @ S(.29, .04, .29), METAL); put('cyl20', T(x + j, .50, -1.10) @ RX(math.pi / 2) @ S(.23, .04, .23), rgb('3A4668')); [put('soft', T(x + j, .50, -1.075) @ RZ(t * 4 * (i and dry) + q) @ T(.10, 0, 0) @ S(.15, .10, .01), rgb(cc)) for q, cc in ((0, 'EE6A5A'), (2.1, 'FFD23F'), (4.2, '6BC8A8'))]; [put('ball', T(x - .25 + .16 * k, .93, -1.12) @ S(.032), INK) for k in range(3)]
    put('cyl', T(.2, 3.1, .3) @ S(.012, 1.2, .012), INK); put('ball', T(.2, 2.45, .3) @ S(.075), rgb('FFF0B8'), 1.0); put('soft', T(2.3, .30, -1.5) @ S(.9, .6, .6), rgb('B98A5A')); put('soft', T(2.2, .75, -1.5) @ RY(.2) @ S(.6, .34, .5), rgb('A87848'))
def store(t, x0=-3.6, x1=3.6):
    room(rgb('EAF2F6'), rgb('C8D2DA'), -2.6); goods(-3.8, -1.2, -2.2, 4, 3); goods(1.2, 3.8, -2.2, 4, 5); plate(T(0, 2.95, -2.2), ['ON SALE'], 2.0, .56, RED, col=RED, ink=WHITE)
def lookg(**k): return dict(dict(mouth='flat'), **k)
CEREAL = lambda M: (put('cone20', M @ T(0, .05, 0) @ RX(math.pi) @ S(.14, .12, .14), rgb('4F9BE8')), put('cyl20', M @ T(0, .108, 0) @ S(.125, .01, .125), WHITE), [put('ball', M @ T(.07 * math.cos(a), .118, .07 * math.sin(a)) @ S(.018), rgb('E8A03A')) for a in range(6)])
def bees(p, t, n=26, r=.6, seed=2):
    g = np.random.default_rng(seed)
    for a, b, c, d in zip(g.uniform(0, 6.3, n), g.uniform(.4, 1.1, n), g.uniform(2, 5, n), g.uniform(-1, 1, n)): q = T(p[0] + r * b * math.cos(a + t * c), p[1] + r * .7 * d + .08 * math.sin(t * 7 + a), p[2] + r * b * math.sin(a + t * c)) @ RY(-a - t * c); put('ball', q @ S(.030, .024, .024), rgb('FFC21F')); put('ball', q @ S(.012, .026, .026), INK); put('box', q @ T(0, .026 + .008 * math.sin(t * 60 + a), 0) @ S(.02, .004, .06), WHITE, .5)
def tubai(M, s=1.0):
    """A tuba that stands on its own, 1.5 high."""
    M = M @ S(s); put('cone20', M @ T(.12, 1.20, 0) @ RX(math.pi) @ S(.42, .62, .42), GOLD); put('cyl20', M @ T(.12, 1.51, 0) @ S(.41, .02, .41), rgb('8A6A1A')); put('cyl', M @ T(.12, .62, 0) @ S(.10, .9, .10), GOLD); ring(M @ T(-.10, .45, .10), .30, .12, GOLD, 12); put('cyl', M @ along((-.38, .55, .10), (-.42, .95, .22), .03), GOLD); [put('cyl', M @ T(-.18 + .09 * i, .62, .20) @ S(.03, .20, .03), rgb('FFE9A0')) for i in range(3)]
def rentview(t, gold=0, a=0.0, **k):
    """Crump at the door, seen from the door side of the hall."""
    front(t, a, 1, inside=0); put('box', T(4.6, 2.6, 1.8) @ S(.1, 5.4, 4), mix(HALLW, INK, .10)); [put('box', T(4.54, 1.0, 1.8) @ S(.03, .05, 4), mix(HALLW, WHITE, .3))]; H_ = crump(T(.12, 0, 1.0) @ BACK, t, gold, **k); return H_
RENTE = ((-1.50, 1.58, .40), (.12, 1.42, .74))
def knockh(t, kn): q = max(0, math.sin((t - kn[0]) / (kn[1] - kn[0]) * 2 * math.pi)) if kn[0] < t < kn[2] + .15 else 0; return ((.24, .98, .30), (-.14, 1.40, .34 + .18 * q))
