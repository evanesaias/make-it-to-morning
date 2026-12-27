"""GL01, "The Lemonade Stand": timeline, people and places. The street runs along x. Your side is z < 0 (you look to +z), Dot's side is z > 0 (she looks to -z)."""
import widescreen
from gg_folk import *
import gg_base as BASE
from gg_base import *
import re, engine, g3d
g3d.fast(K)
from script_gl01 import LINES
GAP = dict(o1=.10, o2=.30, o3=.35, d1=.18, d2=.18, m1=.55, o7=.25, o8=.75, a1=.55, a6=.30, a7=.12, b1=.55, b3=.35, b8=.45, b10=.45, b11=.30, i1=.20, i2=.25, c1=.75, c2=.35, d3=.45, d4=.25, c4=.20, d5=.25, c6=.55, c9=.80, e1=.75, l1=.15, e2=.35, l2=.15, e4=.45, e6=.40, e7=.45, i3=.55, e8=.25, i4=.20, e9=.20, e10=.70, e11=.55, f1=1.10, f2=.45, f3=.60, f4=.70, g1=.80, g2=.45, g3=.45, g4=.70, d6=.45, g5=.25, d7=.25, g6=.55, d8=.95, g7=.70, d9=.35, g8=.40, g9=.45, h1=.70, h2=.40, h3=.45, k1=.80, k2=.45, k3=.45, k4=.55, k5=.55, k6=2.10, k7=.45, d10=.55, k8=.70, k9=1.50, d11=.45, k10=.45, d12=.60, k11=.50)
HOLD = dict(o6=.10, a11=.30, a13=.45, b2=.2, b9=.35, b12=.15, i2=.95, c8=.35, c10=.80, l2=.45, i4=.35, e10=.70, e11=.55, f3=.95, f4=.5, g2=.5, d7=.25, g6=.75, d9=.5, g8=.55, g9=1.0, h3=.35, k3=.25, k4=.75, k6=.55, k7=.2, d10=.75, k8=1.45, d11=.1, k10=.3, k11=1.9)
PLAN = [(k, GAP.get(k, .20), HOLD.get(k, .10)) for k, _, _ in LINES]
L, TOTAL = timeline('gl01', PLAN, 0); TOTAL = round(TOTAL * 30) / 30
_c = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def A(key, word=None, n=1, end=False):
    """When a word of a line starts (end: ends)."""
    o = L[key]
    if word is None: return o.t1 if end else o.t0
    h = [q for q in o.words if _c(q[0]) == _c(word)]; assert len(h) >= n, (key, word, [q[0] for q in o.words]); return h[n - 1][2 if end else 1]
def talk(key, t, rest='flat', big='open'):
    """The mouth of somebody who says this line."""
    for w, a, b in L[key].words:
        if a - .02 <= t < b: return big if math.sin((t - a) * 23 + 1.2) > -.25 else 'flat'
    return rest
# ---------- light ----------
SUNNY = dict(sun=(.45, .85, .42), sunc=(.74, .67, .52), ambs=(.48, .53, .64), fogd=.006, low=rgb('CDEBFA')); SUNB = dict(SUNNY, sun=(.45, .80, -.55)); LATE = dict(sun=(.75, .42, -.35), sunc=(1.0, .70, .42), ambs=(.52, .48, .60), ambg=(.38, .31, .34), low=rgb('FFD09A'), high=rgb('6F8FD8'), fogd=.006); LATEG = dict(LATE, sun=(.75, .42, .40))
NIGHT = dict(DARK, sun=(-.45, .8, -.35), fogd=.010); NIGHTG = dict(DARK, fogd=.010); RAIN = dict(sun=(-.3, .9, .4), sunc=(.14, .18, .30), ambs=(.20, .24, .40), ambg=(.12, .13, .22), low=rgb('27304E'), high=rgb('10152C'), fogd=.016)
SHADE = dict(sun=(.2, .9, .45), sunc=(.12, .14, .22), ambs=(.34, .40, .58), ambg=(.22, .24, .34), low=rgb('A9CDEB'), high=rgb('4AA8EE'), fogd=.004)
IN = dict(sun=(.35, .70, .85), sunc=(.55, .50, .42), ambs=(.60, .58, .60), ambg=(.44, .40, .40), low=rgb('F3E3CC'), high=rgb('E9CFAE'), fogd=0); COOL = dict(sun=(.30, .75, .80), sunc=(.48, .50, .54), ambs=(.60, .64, .72), ambg=(.46, .48, .54), low=rgb('DDE6F2'), high=rgb('BFD0E6'), fogd=0)
def blend(a, b, k): a = {**DAY, **a}; b = {**DAY, **b}; return {q: (lerp3(a[q], b[q], k) if isinstance(a[q], tuple) else lerp(a[q], b[q], k)) for q in a}
# ---------- people ----------
def spec(H_, r=.066, col=INK, x=.076, y=.030, z=.214): [ring(H_ @ T(s * x, y, z) @ RY(s * .30), r, .013, col, 12) for s in (1, -1)]; put('cyl', H_ @ along((-.018, y + .012, z + .012), (.018, y + .012, z + .012), .007), col)
def kid(M, t=0.0, skin='D9A074', hair='3A2218', top='E8575F', over='F9C846', boots='3FA36A', buns=True, glasses=True, blazer=None, tie=None, hands=((.22, .46, .06), (-.22, .46, .06)), feet=((.08, 0, 0), (-.08, 0, 0)), hip=.40, lean=0.0, yaw=0.0, nod=0.0, tilt=0.0, brow=0.0, by=0, eye=1.0, look_=(0, 0), mouth='flat', tear=False, cap=None, stripe=True):
    """About 1.27 high, big head. Dot is the default."""
    sk, ha, to, ov, bo = [rgb(x) for x in (skin, hair, top, over, boots)]; b = .004 * math.sin(t * 5.1); B = M @ T(0, hip, 0) @ RX(lean); up = rgb(blazer) if blazer else to
    for s, f in zip((1, -1), feet): a = at(T(0, hip, 0) @ RX(lean * .3), (s * .065, -.01, 0)); an = (f[0], f[1] + .08, f[2]); limb(M, a, an, .18, .18, (0, 0, 1), .052, ov, ov); put('cyl', M @ T(f[0], f[1] + .09, f[2]) @ S(.062, .15, .066), bo); put('soft', M @ T(f[0], f[1] + .035, f[2] + .045) @ S(.115, .075, .21), bo)
    put('bell2', B @ T(0, .02, 0) @ S(.165, .18, .135), ov); put('bell', B @ T(0, .19, 0) @ S(.165, .30, .125), up); put('ball', B @ T(0, .32, 0) @ S(.13, .055, .095), up)
    if blazer: put('taper', B @ RX(-.14) @ T(0, .20, .100) @ S(.09, .24, .04), WHITE); [put('soft', B @ T(s * .045, .20, .118) @ RX(-.14) @ RZ(s * .22) @ S(.045, .27, .03), mix(up, INK, .25)) for s in (1, -1)]; put('taper', B @ RX(-.12) @ T(0, .18, .130) @ RX(math.pi) @ S(.055, .18, .02), rgb(tie or 'F9C846'))
    else:
        if stripe: [put('cyl', B @ T(0, y, 0) @ S(r, .022, r * .76), WHITE) for y, r in ((.285, .130), (.235, .146))]
        put('soft', B @ T(0, .13, .112) @ RX(-.10) @ S(.17, .17, .03), ov); [put('soft', B @ T(s * .075, .25, .100) @ RX(-.22) @ S(.030, .16, .02), ov) for s in (1, -1)]; [put('ball', B @ T(s * .072, .195, .124) @ S(.014), GOLD) for s in (1, -1)]
    for s, h in zip((1, -1), hands): a = at(T(0, hip, 0) @ RX(lean), (s * .150, .285 + b, 0)); put('ball', M @ T(*a) @ S(.055), up); e = limb(M, a, h, .175, .17, (s * .55, -.8, -.45), .046, up, up if blazer else sk, .040); put('ball', M @ T(*e) @ S(.048), sk)
    H_ = B @ T(0, .35 + b, 0) @ RY(yaw) @ RX(nod) @ RZ(tilt) @ T(0, .235, .01); put('cyl', B @ T(0, .36, 0) @ S(.045, .09, .045), sk); folkhead(H_, sk, ha, 'short', False, cap, brow, by, eye, look_, mouth, False, tear, t)
    if buns: [(put('ball', H_ @ T(s * .175, .235, -.05) @ S(.095), ha), put('cyl', H_ @ T(s * .145, .185, -.04) @ RZ(-s * .7) @ S(.055, .03, .055), rgb('F9C846'))) for s in (1, -1)]; [put('rock', H_ @ T(x, .185, .125) @ RY(x * 9) @ S(.062), ha) for x in (-.10, -.035, .035, .10)]
    if glasses: spec(H_)
    return H_
DOT = dict(); BOSS = dict(blazer='27335C'); KIDA = dict(skin='F0B48A', hair='D9A23A', top='5A8AE0', over='4A5A7A', boots='E0563F', buns=False, glasses=False); KIDB = dict(skin='8A5638', hair='1D1512', top='8AD0A0', over='6A4A8A', boots='F2C14E', buns=False, glasses=False)
MAIL = dict(skin='E3A67A', hair='C9CCD6', top='6FA0DC', legs='3A4A78', stache=True, hat='27335C'); RICK = dict(skin='E8B48C', hair='6A5040', top='7A6A4A', legs='4A4E62', hat='B84A3A', coat=True); INSP = dict(skin='B87A52', hair='241A16', top='A8456A', legs='3A2A3E', style='bun', skirt=True, tie='F6F0E0'); CRISP = dict(skin='EBC4A0', hair='2A2A34', top='8A8FA2', legs='6E7388', tie='4F6FD0', style='short', shoe='1D1B2A'); TURTLE = dict(skin='F2C6A0', hair='4A3A30', top='2A2834', legs='4A4456', style='bald'); GUARD = dict(skin='C98A5E', hair='1D1512', top='3A4A6A', legs='2A3048', hat='2A3048', wide=1.2); DESKMAN = dict(skin='F0C09A', hair='8A5A2A', top='27335C', legs='27335C', tie='F9C846')
def turtle(M, t, **k): H_ = person(M, t, **{**TURTLE, **k}); spec(H_, .070, rgb('E8573F')); put('cyl', M @ T(0, k.get('hip', .80) + .545, 0) @ S(.078, .11, .078), rgb('2A2834')); return H_
def star(c, x, y, r, col): c.set_source_rgb(*col); c.new_path(); [c.line_to(x + r * (1 if i % 2 == 0 else .45) * math.sin(i * math.pi / 5), y - r * (1 if i % 2 == 0 else .45) * math.cos(i * math.pi / 5)) for i in range(10)]; c.close_path(); c.fill()
STK = [rgb(c) for c in ('FFC533', 'FF7A9A', '7FD6FF', '8DE07A', 'C79AF2')]
def crisp(M, t, n=1, **k):
    """The lobbyist: 1.22 times as high as everybody. n stickers on his jacket."""
    Q = M @ S(1.10, 1.24, 1.10); H_ = person(Q, t, **{**CRISP, **k}); [put('rock', H_ @ T(x, .20 - abs(x) * .4, .10) @ S(.075, .06, .10), rgb('2A2A34')) for x in (-.11, -.04, .04, .11)]; B = Q @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); P = [(.115, .335), (.155, .27), (.105, .245), (.16, .19), (-.115, .335), (-.155, .27), (-.105, .245), (-.16, .19), (.11, .165)]
    for i in range(n): x, y = P[i]; K.pic(('stk', i % 5), (lambda i: lambda c: star(c, 64, 66, 60, STK[i % 5]))(i), B @ T(x, y, .172 - abs(x) * .28) @ RY(x * 2.2) @ RX(-.13) @ S(.072, .072, 1), 128, 128, .5)
    return H_
def folk(i, M, t, **k): return person(M, t + i * .83, **{**CROWD[i % 9], **k})
def fwalk(ph, w=.22, up=.10): return dict(feet=FEET(ph, w, up), hands=((.27, .80, .06 - .16 * math.sin(ph)), (-.27, .80, .06 + .16 * math.sin(ph))))
# ---------- props ----------
YEL, YEL2, PURP, CREAM = rgb('FFD62E'), rgb('FFE97A'), rgb('7A3FC0'), rgb('FFF6DF'); MINT = ROBE
def lemon(M, s=1.0, col=YEL): M = M @ S(s); put('ball2', M @ S(.062, .062, .080), col); [put('cone', M @ T(0, 0, q * .078) @ RX(q * math.pi / 2) @ S(.026, .034, .026), mix(col, INK, .06)) for q in (1, -1)]
def heap(n, box, seed=1, s=1.0, floor=None):
    """n lemons in a box (x0, x1, y0, y1, z0, z1), or on a hill: floor(x, z) gives its height."""
    r = np.random.default_rng(seed); X, Y, Z = r.uniform(box[0], box[1], n), r.uniform(box[2], box[3], n), r.uniform(box[4], box[5], n)
    for i in range(n): y = Y[i] if floor is None else floor(X[i], Z[i]) + Y[i]; put('ball', T(X[i], y, Z[i]) @ RY(i * 1.7) @ RX(i * .9) @ S(.095 * s, .095 * s, .125 * s), mix(YEL, rgb('F0A818') if i % 3 == 0 else rgb('FFEE70'), .22 * (i % 4)))
def pitcher(M, k=1.0): put('bell2', M @ T(0, .17, 0) @ S(.105, .34, .105), rgb('CFEAF2')); put('bell2', M @ T(0, .15 * k + .01, 0) @ S(.110, .27 * k + .02, .110), rgb('FFE060'), .15); put('cyl', M @ T(0, .345, 0) @ S(.092, .02, .092), rgb('E8F8FC')); ring(M @ T(.145, .19, 0), .070, .026, rgb('CFEAF2'), 9); [put('soft', M @ T(x, .29, z) @ RY(x * 20) @ S(.05), WHITE, .2) for x, z in ((.03, .03), (-.03, -.02))]
def cup(M, full=1.0, s=1.0, col=WHITE): M = M @ S(s); put('bell2', M @ T(0, .055, 0) @ RX(math.pi) @ S(.047, .11, .047), col); put('cyl', M @ T(0, .062, 0) @ RX(math.pi) @ S(.0455, .030, .0455), rgb('E0563F')); put('cyl', M @ T(0, .109, 0) @ S(.041, .006, .041), rgb('FFE060') if full else mix(WHITE, INK, .25), .2 if full else 0)
def card(lines, col=CREAM, ink=RED, sizes=None, w=768, h=480, inks=None, wob=0):
    def d(c):
        c.set_source_rgb(*col); c.paint(); n = len(lines); z = sizes or [min(h / n * .80, 1.75 * w / max(3, len(s))) for s in lines]; z = [min(q, 1.60 * w / max(2, len(s))) for q, s in zip(z, lines)]; tot = sum(z) * 1.08; y = (h - tot) / 2
        for i, s in enumerate(lines): y += z[i] * 1.08; ctext(c, s, w / 2, y - z[i] * .24, z[i], (inks or [ink] * n)[i])
    return d
def plate(M, key, lines, w=1.0, h=.6, wood=WOOD, e=0.0, pw=768, **k): put('soft', M @ S(w + .06, h + .06, .04), wood); K.pic(('plate', key, tuple(lines)), card(lines, w=pw, h=int(pw * h / w), **k), M @ T(0, 0, .024) @ S(w, h, 1), pw, int(pw * h / w), e)
def dsign(M, lines, w=.95, h=.50, **k): plate(M, 'dot', lines, w, h, WHITE, **{**dict(ink=PURP, col=rgb('FFFDF4')), **k})
def gsign(M, lines, w=1.05, h=.55, **k): plate(M, 'greg', lines, w, h, WOOD_D, **{**dict(ink=RED, col=CREAM), **k})
def jar(M, coins=.5): put('cyl20', M @ T(0, .10, 0) @ S(.075, .20, .075), rgb('D6EEF4')); put('cyl20', M @ T(0, .10 * coins + .005, 0) @ S(.079, .19 * coins, .079), rgb('D8B45A')); put('cyl20', M @ T(0, .205, 0) @ S(.066, .02, .066), rgb('9AC8D8')); K.pic('bike', card(['FOR A', 'BIKE'], CREAM, PURP, [88, 120], 256, 240), M @ T(0, .10, .083) @ S(.125, .115, 1), 256, 240)
def ctable(M, h=.74, w=1.5, col=rgb('8FA8C8'), d=.62): put('soft', M @ T(0, h - .025, 0) @ S(w, .05, d), col); [put('cyl', M @ along((x * w * .44, h - .04, z * d * .4), (x * w * .47, 0, z * d * .46), .018), METAL) for x in (1, -1) for z in (1, -1)]
def rope(M, w=1.2, belt=False):
    for s in (1, -1): put('cyl', M @ T(s * w / 2, .42, 0) @ S(.022, .84, .022), GOLD if not belt else WOOD); put('ball', M @ T(s * w / 2, .87, 0) @ S(.045), GOLD if not belt else WOOD); put('cyl', M @ T(s * w / 2, .015, 0) @ S(.13, .03, .13), GOLD if not belt else WOOD_D)
    f = lambda q: (lerp(-w / 2, w / 2, q), .78 - (.20 if not belt else .30) * math.sin(math.pi * q), 0); [put('cyl' if not belt else 'box', M @ along(f(i / 10), f(i / 10 + .1), .030 if not belt else .040), rgb('B8203A') if not belt else mix(ROBE, INK, .18)) for i in range(10)]
def deadbush(M, k=0.0, s=1.0):
    """k 0: green, 1: only sticks."""
    c = mix(rgb('4DB356'), rgb('9A7A3E'), clamp(k * 1.35)); q = 1 - .62 * max(0, k - .45) / .55; [put('cyl', M @ along((0, 0, 0), (x * s, y * s, z * s), .016 * s), WOOD_D) for x, y, z in ((.30, .48, .05), (-.32, .46, .03), (.10, .62, -.05), (-.10, .58, .12), (.02, .40, .25))] if k > .3 else None
    if k < .98: [put('ball', M @ T(x * s, y * s, z * s) @ RY(x * 4) @ S(r * s * q * (1 - .9 * ramp(k, .85, .98))), mix(c, WHITE, w)) for x, y, z, r, w in ((0, .25, 0, .36, 0), (.36, .24, .05, .28, .05), (-.36, .25, .03, .30, .08), (.12, .46, -.05, .24, .10))]
    if k > .25: r = np.random.default_rng(5); [put('soft', M @ T(x * s, .012, z * s) @ RY(x * 9) @ S(.09, .012, .06), rgb('A8843E')) for x, z in list(zip(r.uniform(-.7, .7, 40), r.uniform(-.55, .55, 40)))[:int(40 * k)]]
def coin(M, q=0): put('cyl20', M @ S(.062 if q == 0 else .046 if q == 1 else .054, .012, .062 if q == 0 else .046 if q == 1 else .054), rgb('D2D8E4') if q < 2 else rgb('C2C6CE')); put('cyl20', M @ T(0, .007, 0) @ S(.046 if q == 0 else .033 if q == 1 else .039, .004, .046 if q == 0 else .033 if q == 1 else .039), rgb('AEB6C6'))
def bigpalm(M, sk=SKIN, sleeve=ROBE, side=1):
    """An open hand seen from above, palm up, the arm comes from +z. About .5 wide."""
    put('soft', M @ S(.40, .10, .40), sk); [put('soft', M @ T(-.145 + .097 * i, .03, -.30 - .03 * (i in (1, 2))) @ RX(.25) @ S(.085, .075, .28), sk) for i in range(4)]; put('soft', M @ T(side * .25, .03, -.02) @ RY(-side * .75) @ S(.095, .08, .26), sk); put('cyl', M @ T(0, -.02, .42) @ RX(math.pi / 2) @ S(.13, .50, .11), sk); put('cyl', M @ T(0, -.03, .86) @ RX(math.pi / 2) @ S(.20, .55, .18), sleeve)
def couch(M, col=rgb('C4704F')): put('soft', M @ T(0, .28, 0) @ S(2.0, .34, .85), col); put('soft', M @ T(0, .68, -.34) @ S(2.0, .75, .24), mix(col, INK, .08)); [put('soft', M @ T(s * 1.0, .45, .02) @ S(.24, .52, .85), mix(col, WHITE, .08)) for s in (1, -1)]; [put('soft', M @ T(s * .46, .48, .06) @ S(.88, .14, .68), mix(col, WHITE, .12)) for s in (1, -1)]
def truck(M, t=0, drive=True):
    """Tod Citrus. Along z, the front looks to +z, 6 long."""
    put('soft', M @ T(0, 1.55, -.9) @ S(2.0, 2.2, 4.2), rgb('F6F2E4')); put('soft', M @ T(0, 1.05, 1.95) @ S(1.9, 1.5, 1.3), rgb('F0A818')); put('box', M @ T(0, 1.38, 2.62) @ S(1.55, .60, .05), rgb('BFE6F7'), .3); [put('box', M @ T(s * .96, 1.38, 2.05) @ S(.04, .5, .8), rgb('BFE6F7'), .3) for s in (1, -1)]; put('soft', M @ T(0, .42, .3) @ S(1.9, .24, 5.0), INK); [put('ball', M @ T(s * .68, .72, 2.62) @ S(.14, .14, .06), rgb('FFF3B0'), .9) for s in (1, -1)]; [put('cyl20', M @ T(s * .88, .40, z) @ RZ(math.pi / 2) @ S(.40, .26, .40), INK) for s in (1, -1) for z in (1.9, -1.0, -2.1)]
    def d(c): c.set_source_rgb(*rgb('F6F2E4')); c.paint(); c.set_source_rgb(*YEL); c.save(); c.translate(140, 200); c.rotate(-.4); c.scale(105, 80); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill(); ctext(c, 'TOD', 500, 210, 220, PURP); ctext(c, 'CITRUS', 500, 340, 120, INK)
    [K.pic('todt', d, M @ T(s * 1.012, 1.6, -.9) @ RY(s * math.pi / 2) @ S(3.7, 1.85, 1), 800, 400, .25) for s in (1, -1)]
# ---------- the street ----------
DZ, GZ = 3.1, -3.1
def tower(t, z=10.5, x=0.0, lit=.0, h=58.0, lemon_=True, sgn=None):
    """Forty-one floors on Dot's side."""
    c = rgb('5F7FB8'); put('box', T(x, h / 2, z) @ S(8, h, 6), c)
    def d(q):
        q.set_source_rgb(*mix(c, INK, .1)); q.paint(); r = np.random.default_rng(3)
        for j in range(41):
            for i in range(9): on = r.random() < .45; q.set_source_rgb(*(mix(rgb('A9D3F0'), rgb('FFE08A'), lit if on else 0) if lit < .5 or on else rgb('2A3A60'))); q.rectangle(16 + i * 55, 8 + j * 49.7, 42, 34); q.fill()
    [K.pic(('tow', lit), d, M_, 512, 2048, .25 + .55 * lit) for M_ in (T(x, h / 2, z - 3.02) @ RY(math.pi) @ S(8, h, 1), T(x - 4.02, h / 2, z) @ RY(-math.pi / 2) @ S(6, h, 1), T(x + 4.02, h / 2, z) @ RY(math.pi / 2) @ S(6, h, 1))]
    put('box', T(x, 1.6, z - 3.1) @ S(3.4, 3.2, .3), rgb('F6F2E4')); put('box', T(x, 1.35, z - 3.27) @ S(2.2, 2.7, .06), rgb('FFE9A8'), .7); put('box', T(x, 1.35, z - 3.31) @ S(.06, 2.7, .04), INK); plate(T(x, 3.75, z - 3.2) @ RY(math.pi), 'tw', [sgn or 'DOT'], 3.6, .95, rgb('F6F2E4'), ink=PURP, e=.4)
    if lemon_: put('cyl', T(x, h + 1, z) @ S(.3, 2.4, .3), METAL); lemon(T(x, h + 5.2, z) @ RY(t * .8 + 1.2) @ S(46), 1.0)
def street(dead=0.0, night_=False, tow=False, t=0.0, lit=0.0, dothouse=True, glit=0.0, wet=False, mess_=0):
    g = GRASS if not night_ else mix(GRASS, INK, .12); lawn(g, 140); put('box', T(0, .004, 0) @ S(140, .02, 3.6), rgb('555B6B') if not wet else rgb('3E4458')); [put('box', T(-39 + 3 * i, .018, 0) @ S(1.4, .012, .14), WHITE) for i in range(27)]; [put('box', T(0, .03, s * 2.15) @ S(140, .08, .75), rgb('D9D4C8') if not wet else rgb('A9A8AC')) for s in (1, -1)]
    house(T(-1.6, 0, -10), lit=glit); house(T(-10.5, 0, -10), rgb('F6B7B0'), rgb('7A5A8A'), lit=lit); house(T(8, 0, -10), rgb('CDE8B5'), rgb('A8553F'), lit=lit); house(T(-20, 0, -10), rgb('BBD8F2'), rgb('4B5A7A'), RED, lit=lit); house(T(17.5, 0, -10), rgb('F2D9A8'), rgb('5A8A6A'), lit=lit)
    R_ = RY(math.pi)
    if dothouse: house(T(1.8, 0, 10) @ R_, rgb('CBB8F0'), rgb('5A4A9A'), rgb('F2B13C'), lit=lit)
    house(T(11.2, 0, 10) @ R_, rgb('BBE0D8'), rgb('3F6A7A'), RED, lit=lit); house(T(-9.0, 0, 10) @ R_, rgb('F8C89A'), rgb('B5533F'), lit=lit); house(T(-18.5, 0, 10) @ R_, rgb('E6E2D4'), rgb('6A5A4A'), lit=lit); house(T(20.6, 0, 10) @ R_, rgb('F2B8C8'), rgb('6A4A5A'), lit=lit)
    [tree(T(x, 0, z), s, kind=k) for x, z, s, k in ((-6.1, -5.6, 1.1, 0), (3.6, -6.6, 1.0, 1), (12.6, -5.6, 1.2, 0), (-15.2, -6, 1.1, 1), (6.4, 6.0, 1.15, 0), (-4.4, 6.8, 1.0, 1), (-13.6, 5.6, 1.2, 0), (15.8, 6, 1.1, 1))]; [tree(T(x, 0, s * 18), 2.0, kind=int(x) % 2) for s in (1, -1) for x in (-21, -13, -5, 4, 11, 19)]; [bush(T(x, 0, -7.0), s=q) for x, q in ((-4.0, 1), (1.1, .9), (5.6, 1.0), (10.6, 1))]; [bush(T(x, 0, 7.0), s=q) for x, q in ((4.4, 1), (-6.6, .9), (8.6, 1.0))]
    put('box', T(-1.6, .012, -5) @ S(1.1, .03, 5), rgb('D9D4C8')); put('box', T(1.8, .012, 5) @ S(1.1, .03, 5), rgb('D9D4C8')) if dothouse else None; tufts(-9, 9, -7, -2.7, 110, g, 1); tufts(-9, 9, 2.7, 7, 110, g, 4); deadbush(T(1.35, 0, DZ + .15), dead, .95)
    if mess_: r = np.random.default_rng(2); [poop(T(x, 0, z), .8) for x, z in zip(r.uniform(-6, 5, mess_), r.uniform(-6.4, -3, mess_))]
    if night_ and not wet: [(put('ball2', T(6, 26, s * 50) @ S(3), rgb('FFF6D0'), 1), stars(60, 3, s * 58, (6, 60), (-60, 60), .16)) for s in (1, -1)]
    elif not night_: [cloud(x, y, s * z, q) for s in (1, -1) for x, y, z, q in ((-20, 15, 44, 1.5), (-6, 19, 46, 1.6), (9, 15, 42, 1.3), (23, 20, 46, 1.7))]
def dotstand(sign_, t=0.0, z=DZ, table_=True, jar_=True, full=1.0, ropes=False, coins=.4, cups=True, h=.60, sizes=None):
    """Her table. The sign hangs in front, to -z."""
    M = T(0, 0, z) @ RY(math.pi); ctable(M, h, 1.35, rgb('F2A8B8')); pitcher(M @ T(-.36, h, .02), full); jar(M @ T(.40, h, .10), coins) if jar_ else None; [cup(M @ T(-.10 + .11 * i, h, .12 - .02 * i)) for i in range(3 * cups)]; dsign(M @ T(0, h - .27, .34), sign_, .98, .46, sizes=sizes) if sign_ else None
    if ropes: rope(T(0, 0, z - .95), 1.5)
    return M
def dotpos(**k): return T(0, 0, DZ + .58) @ RY(math.pi)
def gregstand(sign_, t=0.0, x=0.0, z=GZ, ropes=False, sizes=None, cups=5, stuff=True, col=rgb('8FA8C8')):
    M = T(x, 0, z); ctable(M, .74, 1.7, col)
    if stuff: pitcher(M @ T(.52, .74, .0)); [cup(M @ T(-.45 + .13 * i, .74, .12)) for i in range(cups)]; [lemon(M @ T(-.62 + .15 * (i % 3), .80 + .10 * (i // 3), -.12) @ RY(i)) for i in range(4)]
    gsign(M @ T(0, .44, .36), sign_, 1.15, .52, sizes=sizes) if sign_ else None
    if ropes: rope(T(x, 0, z + .95), 1.5, True)
    return M
GP = T(0, 0, GZ - .62)
def line_up(n, x0, z0, dx, dz, face, t, seed=0, **k): [folk(i + seed, T(x0 + dx * i + .10 * math.sin(i * 2.7), 0, z0 + dz * i + .12 * math.sin(i * 4.1)) @ RY(face + .25 * math.sin(i * 1.9 + t * .5)), t, **k) for i in range(n)]
# ---------- the two tags in the corners: what a cup costs ----------
TAGS, SHOWN = [], []        # (from when, 'YOU' or 'DOT', text), (from, to)
_tg = {}
def tagpic(who, txt):
    if (who, txt) not in _tg:
        w, h = 330, 150; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); col = MINT if who == 'YOU' else rgb('CDB0F6'); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(60, 14); c.line_to(w - 14, 14); c.line_to(w - 14, h - 14); c.line_to(60, h - 14); c.line_to(14, h / 2); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.arc(52, h / 2, 10, 0, 7); c.set_source_rgb(*INK); c.fill(); ctext(c, who, 190, 52, 34, INK); z = min(74, 74 * 5.6 / max(5.6, len(txt))); ctext(c, txt, 190, 122, z, INK); s.flush(); _tg[(who, txt)] = np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4).copy()
    return _tg[(who, txt)]
def overlay(a, t):
    q = [w for w in SHOWN if w[0] <= t < w[1]]
    if not q: return a
    a = a.copy(); w0, w1 = q[0][:2]; IN_ = out(ramp(t, w0, w0 + .3)) * out(ramp(t, w1, w1 - .25))
    for who in ('YOU', 'DOT'):
        h = [x for x in TAGS if x[1] == who and x[0] <= t]
        if not h: continue
        t0, _, txt = h[-1]; p = tagpic(who, txt); k = 1 + .28 * math.exp(-(t - t0) * 7) * math.cos((t - t0) * 16) if t - t0 < 1 else 1; p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if abs(k - 1) > .004 else p; y = int(110 - p.shape[0] / 2); x = int((-340 + 375 * IN_) if who == 'YOU' else (W + 10 - 375 * IN_)); x0, x1 = max(0, x), min(W, x + p.shape[1]); y = max(0, y)
        if x1 <= x0: continue
        p = p[:a.shape[0] - y, x0 - x:x1 - x]; al = p[:, :, 3:].astype(np.uint16); r = a[y:y + p.shape[0], x0:x1]; r[:] = np.minimum(255, r.astype(np.uint16) * (255 - al) // 255 + p[:, :, 2::-1]).astype(np.uint8)
    return a
BASE.captions = overlay
def wsheet(ts, path, cols=5, s=.25): BASE.sheet(ts, path, cols, s)
def rain(t, n=260, seed=1, z=(-3, 5), x=(-7, 7), w=.010): r = np.random.default_rng(seed); [put('box', T(a, 7 - ((t * q + b) % 1) * 7, c) @ RZ(.06) @ S(w, .42, w), rgb('9FB8E8'), .45) for a, b, c, q in zip(r.uniform(*x, n), r.uniform(0, 1, n), r.uniform(*z, n), r.uniform(1.5, 2.2, n))]

_a = lambda t, w, x: TAGS.append((t, w, x))
_a(0, 'YOU', '45¢'); _a(0, 'DOT', '50¢'); _a(A('a8', 'dollar') + .05, 'DOT', '$1.00'); _a(A('a10', 'ninety') + .1, 'YOU', '95¢'); _a(A('a10', 'five', 2) + .1, 'DOT', '$5.00'); _a(A('a10', 'four') + .1, 'YOU', '$4.95'); _a(A('a12', 'forty'), 'DOT', '$40'); _a(A('a12', 'forty') + .35, 'YOU', '$39.95'); _a(A('b9', 'closed'), 'DOT', 'CLOSED'); _a(A('b10', 'nine'), 'YOU', '$900'); _a(A('c9') - 1, 'DOT', '$60'); _a(A('c9') - 1, 'YOU', '45¢')
SHOWN += [(A('a8') - .1, A('a13', end=True) + .35), (A('b9', 'closed') - .3, A('b10', end=True) + .05), (A('c9') + .1, A('c10', end=True) + .5)]
