"""Big dogs for Bad Idea Greg (from GG131 on): bigdog in any size and fur, a scruffy mutt, dog shades, vest, mortarboard, the bite suit."""
from gg_money import *
CORSO = dict(fur=rgb('555B70'), ear=rgb('343949'), muz=rgb('3C4152')); PIT = dict(fur=rgb('C98A5A'), ear=rgb('9A5E38'), muz=rgb('FFF4E4'), smile=True); PRESA = dict(fur=rgb('B9823F'), ear=rgb('4A3222'), muz=rgb('2E2426'))
def bigdog(M, t=0.0, fur=None, ear=None, muz=None, smile=False, sit=0.0, lie=0.0, walk=None, wag=0.0, yaw=0.0, nod=0.0, tilt=0.0, eye=.7, brow=-.8, look_=(0, 0), mouth=0.0, tongue=False, collar=RED, gallop=0.0, glasses=False, drool=True, dy=0.0):
    """Built like a fridge. Scale 1 is .85 high, he looks to +z. Gives back his head."""
    y = lerp(.42 - .06 * sit, .21, lie) + dy + .05 * gallop * abs(math.sin((walk or 0) * .5)); R0 = M @ T(0, y, 0) @ RX(-.55 * sit + .10 * gallop * math.sin(walk or 0)); d = mix(fur, INK, .12)
    put('ball2', R0 @ S(.185, .180, .30), fur); put('ball', R0 @ T(0, .01, .17) @ S(.215, .205, .18), fur); put('ball', R0 @ T(0, 0, -.19) @ S(.170, .165, .16), fur); put('ball', R0 @ T(0, -.05, .29) @ S(.13, .12, .08), mix(fur, WHITE, .16) if not smile else muz)
    for i, (s, z) in enumerate(((1, .20), (-1, .20), (1, -.22), (-1, -.22))):
        ph = (walk or 0) + ((0 if i in (0, 3) else math.pi) if not gallop else (0 if z > 0 else 2.4) + .3 * s); st = 0 if walk is None else math.sin(ph); up = 0 if walk is None else max(0, math.cos(ph)) * (.08 + .06 * gallop); a = at(T(0, y, 0) @ RX(-.55 * sit), (s * .13, -.05, z)); f = (s * (.145 + .05 * lie + (.04 * sit if z < 0 else 0)), up, z + st * (.13 + .12 * gallop) + (.14 * sit if z < 0 else 0) + (.24 * lie if z > 0 else 0)); limb(M, a, (f[0], f[1] + .05, f[2]), .20, .20, (0, 0, -1 if z > 0 else 1), .066, fur, fur); put('soft', M @ T(f[0], f[1] + .034, f[2] + .025) @ S(.125, .068, .155), muz if smile else d)
    put('bell', R0 @ T(0, .08, -.31) @ RZ(.55 * math.sin(t * 14) * wag) @ RX(-.9) @ T(0, .09, 0) @ S(.030, .20, .030), fur)
    hy, hz = lerp(.30 + .07 * sit, .26, lie), .37 - .12 * sit; hd = M @ T(0, y + hy, hz); nk = at(R0, (0, .07, .20)); base = np.linalg.inv(M) @ hd; put('cyl', M @ along(at(np.eye(4), (0, y + .06 + .02 * sit, .16 - .03 * sit)), (base[0, 3], base[1, 3] - .02, base[2, 3] - .05), .135), fur); collar and put('cyl', M @ T(0, y + hy - .15, hz - .10) @ RX(.5) @ S(.150, .045, .150), collar)
    D = hd @ RY(yaw) @ RX(nod) @ RZ(tilt); put('ball2', D @ S(.205, .185, .190), fur); put('ball', D @ T(0, -.06, .02) @ S(.205, .135, .16), fur); J = D @ T(0, -.050, .165)
    put('soft', J @ T(0, .020, .055) @ S(.235, .125, .20), muz); [put('soft', J @ T(s * .088, -.045, .065) @ RZ(s * .16) @ S(.085, .125, .17), mix(muz, INK, .06)) for s in (1, -1)]; put('soft', J @ RX(mouth * .75) @ T(0, -.070, .035) @ S(.165, .055, .17), mix(muz, INK, .22)); put('soft', J @ T(0, .070, .150) @ S(.090, .062, .05), NOSE)
    if mouth > .25: put('soft', J @ RX(mouth * .45) @ T(0, -.050, .075) @ S(.120, .05, .12), rgb('8A2436')); [put('cone', J @ T(s * .062, -.050, .130) @ RX(math.pi) @ S(.016, .05, .016), WHITE) for s in (1, -1)]
    if tongue: put('soft', J @ RX(mouth * .75) @ T(.03, -.070, .135) @ RX(.6 + .1 * math.sin(t * 16)) @ S(.075, .022, .15), rgb('FF7C93'))
    if drool and not smile: put('ball', J @ T(.085, -.13 - .02 * (1 + math.sin(t * 2.4)), .10) @ S(.010, .045 + .02 * math.sin(t * 2.4), .010), rgb('BFE6FF'), .4)
    if not smile: [put('soft', D @ T(0, .115 - .036 * i, .168 + .008 * i) @ S(.11 - .02 * i, .014, .03), mix(fur, INK, .28)) for i in range(2)]
    for s in (1, -1):
        E = D @ T(s * .085, .045, .158); put('ball', E @ S(.043, .047 * max(.12, min(eye, 1.35)), .030), (1, 1, 1)); r = .55 if eye > 1.15 else 1.0; put('ball', E @ T(look_[0] * .016, look_[1] * .016, .021) @ S(.022 * r, .025 * r * max(.2, min(1, eye)), .015), INK); eye < .9 and put('soft', E @ T(0, .036 * (.2 + eye), .010) @ S(.105, .05 * (1.1 - eye) + .02, .058), mix(fur, INK, .10)); put('soft', E @ T(0, .066, .008) @ RZ(-s * brow * .5) @ S(.090, .026, .034), ear)
        put('soft', D @ T(s * .165, .125, -.03) @ RZ(-s * .55) @ S(.085, .10, .05), ear) if not smile else put('soft', D @ T(s * .175, .120, -.02) @ RZ(s * .8) @ T(0, -.05, 0) @ S(.05, .15, .10), ear)
        glasses and ring(E @ T(0, 0, .036), .058, .010, INK)
    if glasses: put('cyl', D @ along((-.03, .048, .196), (.03, .048, .196), .008), INK)
    return D
def mutt(M, t=0.0, yaw=0.0, nod=0.0, tilt=0.0, sit=1.0, mouth=.4, tongue=True, eye=1.0, walk=None, look_=(0, 0), wag=1.0, brow=.2):
    """Twelve pounds, one ear up, hair like a used broom."""
    f = rgb('E2C08A'); dog(M, t, .7 * sit, yaw, nod, tilt, walk, wag, None, fur=f, white=rgb('F4E2BC'), ear=rgb('A8743E'), mouth=mouth, tongue=tongue, eye=eye, look_=look_, brow=brow); q = .7 * sit; hd = M @ T(0, .40 - .10 * q + .24 + .08 * q, -.02 * q + .33 - .16 * q) @ RY(yaw) @ RX(nod) @ RZ(tilt)
    [put('cone', hd @ T(.09 * math.sin(i * 2.1), .13 + .02 * (i % 2), .03 + .06 * math.cos(i * 2.1)) @ RZ(-.9 * math.sin(i * 2.1)) @ RX(.5 * math.cos(i * 2.1)) @ S(.028, .15, .028), mix(f, WHITE, .12 * (i % 3))) for i in range(9)]; [put('cone', hd @ T(s * .075, -.10, .20) @ RZ(s * (math.pi - .5)) @ S(.025, .10, .025), rgb('F4E2BC')) for s in (1, -1)]; return hd
def line_(a, b, col, sag=.10, r=.014, n=8): P = [tuple(lerp(a[i], b[i], k) - (sag * 4 * k * (1 - k) if i == 1 else 0) for i in range(3)) for k in np.linspace(0, 1, n)]; [put('cyl', along(p, q, r), col) for p, q in zip(P, P[1:])]
def cool(H_): [put('soft', H_ @ T(s * .082, .030, .222) @ S(.135, .085, .03), INK) for s in (1, -1)]; put('box', H_ @ T(0, .055, .235) @ S(.07, .016, .02), INK); [put('box', H_ @ T(s * .19, .045, .11) @ RY(s * .42) @ S(.014, .018, .24), INK) for s in (1, -1)]
def dogcool(D): [put('soft', D @ T(s * .088, .045, .200) @ S(.150, .095, .03), INK) for s in (1, -1)]; put('box', D @ T(0, .070, .212) @ S(.06, .018, .02), INK)
def gradcap(D, s=1.0, z=0.0): M = D @ T(0, .20, z) @ RX(-.08) @ S(s); put('cyl20', M @ T(0, .02, 0) @ S(.13, .10, .13), NAVY); put('box', M @ T(0, .085, 0) @ RY(.6) @ S(.40, .025, .40), NAVY); put('cyl', M @ along((0, .10, 0), (.20, .08, .14), .008), GOLD); put('soft', M @ T(.20, .0, .14) @ S(.03, .14, .03), GOLD)
def tacvest(M, t=0.0, y=.42, pockets=(1, -1)):
    """Pockets, a radio, a lamp, two patches."""
    g = rgb('4E5A3C'); B = M @ T(0, y, 0); put('soft', B @ T(0, .02, .02) @ S(.44, .36, .46), g); [put('soft', B @ T(s * .235, z * .0 - .02, z) @ S(.05, .15, .15), mix(g, INK, .22)) for s in pockets for z in (-.10, .10)]; [put('box', B @ T(0, .03, z) @ S(.455, .37, .03), INK) for z in (-.16, .20)]
    put('soft', B @ T(.10, .27, .06) @ S(.09, .16, .07), INK); put('cyl', B @ T(.13, .45, .06) @ S(.008, .30, .008), INK); put('ball', B @ T(.13, .60, .06) @ S(.018), RED, .5 + .5 * math.sin(t * 9)); put('cyl20', B @ T(-.11, .23, .12) @ RX(math.pi / 2) @ S(.045, .20, .045), INK); put('cyl20', B @ T(-.11, .23, .225) @ RX(math.pi / 2) @ S(.040, .02, .040), rgb('FFF6C0'), 1)
TAN = rgb('5F78B8')
def bitesuit(M, t, arms=0.0, **k):
    """A sofa with a man in it. He cannot put his arms down."""
    q = .05 * math.sin(t * 9) * arms; h = ((.60, 1.10 + q, .10), (-.60, 1.10 - q, .10)); H_ = you(M, t, hands=h, breath=False, **k); d = mix(TAN, INK, .16)
    put('ball2', M @ T(0, .92, 0) @ S(.42, .44, .34), TAN); put('ball2', M @ T(0, .62, 0) @ S(.40, .30, .33), TAN); [put('ball2', M @ T(s * .17, .34, 0) @ S(.20, .30, .21), TAN) for s in (1, -1)]; put('cyl20', M @ T(0, 1.27, 0) @ S(.21, .13, .20), d)
    [(put('ball2', M @ T(s * .36, 1.12, .02) @ S(.20, .19, .19), TAN), put('ball2', M @ T(s * .50, 1.10 + s * q * .6, .06) @ S(.19, .17, .17), TAN), put('ball', M @ T(s * .68, 1.10 + s * q, .11) @ S(.075), SKIN)) for s in (1, -1)]
    [put('soft', M @ T(0, y, .30 + .03 * (y > .7)) @ S(.05, .05, .05), d) for y in (1.08, .92, .76)]; [put('cyl20', M @ T(0, y, 0) @ S(r, .022, r * .82), d) for y, r in ((1.17, .345), (1.0, .418), (.84, .428), (.56, .40))]; put('cyl20', M @ T(0, .74, 0) @ S(.415, .06, .345), ROBE); [put('soft', M @ T(.06 + .04 * i, .64, .36) @ RZ(.2 - .4 * i) @ S(.04, .20, .025), ROBE) for i in (0, 1)]; return H_
