"""Everybody who is not Greg, and more props for the comedy channel (from GG02 on). person(M, t, look...) is a dressed adult; the looks are dicts, so that a character comes back the same."""
import gg_cast as C
from gg_cast import *
TAXI = rgb('FFC21F'); METAL = rgb('9AA3B5')
def person(M, t=0.0, skin='F2B98C', hair='3A2A22', top='4F7FD0', legs='3A4160', shoe='2A2530', style='short', skirt=False, stache=False, hat=None, stripe=None, tie=None, coat=False, wide=1.0, hands=((.30, .76, .06), (-.30, .76, .06)), feet=((.11, 0, 0), (-.11, 0, 0)), hip=.80, lean=0.0, yaw=0.0, nod=0.0, tilt=0.0, brow=0.0, by=0, eye=1.0, look_=(0, 0), mouth='flat', sweat=False, tear=False, breath=True):
    sk, ha, to, le, sh = [rgb(x) if isinstance(x, str) else x for x in (skin, hair, top, legs, shoe)]; b = .006 * math.sin(t * 4.3 + len(style)) if breath else 0; B = M @ T(0, hip, 0) @ RX(lean); D = mix(to, INK, .22)
    for s, f in zip((1, -1), feet):
        a = at(T(0, hip, 0) @ RX(lean * .3), (s * .09, -.02, 0)); an = (f[0], f[1] + .09, f[2]); limb(M, a, an, .37, .37, (0, 0, 1), .070 if not skirt else .055, sk if skirt else le, sk if skirt else le); put('soft', M @ T(f[0], f[1] + .045, f[2] + .05) @ S(.12, .09, .26), sh)
    if skirt: put('bell2', B @ T(0, -.15, 0) @ S(.29 * wide, .46, .24), le)
    elif coat: put('bell2', B @ T(0, -.10, 0) @ S(.27 * wide, .38, .22), to)
    else: put('bell2', B @ T(0, -.02, 0) @ S(.215 * wide, .20, .175), le)
    put('bell', B @ T(0, .25, 0) @ S(.225 * wide, .48, .170), to); put('ball', B @ T(0, .46, 0) @ S(.18, .07, .13), to); put('cyl', B @ T(0, .05, 0) @ S(.230 * wide, .05, .180), INK) if not skirt else None
    if stripe: st = rgb(stripe); [put('cyl', B @ T(0, y, 0) @ S(r * wide, .035, r * .76), st, .3) for y, r in ((.16, .222), (-.20 if coat else .24, .262 if coat else .205))]
    if tie: put('taper', B @ RX(-.17) @ T(0, .33, .130) @ S(.13, .34, .05), WHITE); put('taper', B @ RX(-.15) @ T(0, .30, .170) @ RX(math.pi) @ S(.075, .28, .025), rgb(tie))
    for s, h in zip((1, -1), hands):
        a = at(T(0, hip, 0) @ RX(lean), (s * .215 * wide, .42 + b, 0)); put('ball', M @ T(*a) @ S(.075), to); e = limb(M, a, h, .27, .26, (s * .55, -.8, -.45), .062, to, to, .056); put('ball', M @ T(*e) @ S(.062), sk)
    N = B @ T(0, .52 + b, 0); put('cyl', N @ S(.06, .12, .06), sk); H_ = N @ RY(yaw) @ RX(nod) @ RZ(tilt) @ T(0, .25, .01); folkhead(H_, sk, ha, style, stache, hat, brow, by, eye, look_, mouth, sweat, tear, t); return H_
def folkhead(H_, sk, ha, style='short', stache=False, hat=None, brow=0, by=0, eye=1, look_=(0, 0), mouth='flat', sweat=False, tear=False, t=0):
    bl = 0.0 if ((t + len(style) * .7) % 3.4) < .10 and .4 < eye < 1.2 else eye; q = (round(brow, 1), int(round(by / 4) * 4), round(bl, 1), round(look_[0], 1), round(look_[1], 1), mouth, sweat, False, tear)
    put('ball2', H_ @ S(.215, .245, .210), sk); [put('ball', H_ @ T(s * .212, -.01, -.01) @ S(.035, .055, .04), sk) for s in (1, -1)]; put('ball', H_ @ T(0, -.035, .218) @ S(.040, .042, .045), mix(sk, RED, .16)); R = lambda x, y, z, r: put('rock', H_ @ T(x, y, z) @ RY(x * 9) @ S(r), ha)
    if hat: [R(s * .17, .02, -.08, .08) for s in (1, -1)]; R(.08, -.02, -.16, .10); R(-.08, -.02, -.16, .10)
    elif style != 'bald': [R(*v) for v in ((0, .20, -.06, .13), (.11, .17, -.02, .10), (-.11, .17, -.02, .10), (.15, .08, -.08, .09), (-.15, .08, -.08, .09), (0, .10, -.16, .13), (.08, -.02, -.16, .10), (-.08, -.02, -.16, .10))]
    else: [R(s * .19, .02, -.08, .07) for s in (1, -1)]; R(.09, -.02, -.17, .09); R(-.09, -.02, -.17, .09)
    if style == 'bun': put('ball', H_ @ T(0, .31, -.08) @ S(.10), ha)
    if style == 'long': [put('soft', H_ @ T(s * .195, -.10, -.06) @ RZ(s * .10) @ S(.09, .42, .20), ha) for s in (1, -1)]; put('soft', H_ @ T(0, -.10, -.17) @ S(.36, .44, .10), ha)
    if style == 'curl': [R(.17 * math.cos(a), .15 + .10 * math.sin(a), -.03, .10) for a in np.linspace(0, math.pi, 6)]; [R(s * .22, .0, -.05, .09) for s in (1, -1)]
    if stache: [put('soft', H_ @ T(s * .055, -.085, .215) @ RZ(-s * .30) @ S(.13, .055, .05), ha) for s in (1, -1)]
    a, b = C.HAIR, C.SKIN; C.HAIR, C.SKIN = ha, sk
    K.pic(('folk', sk, ha) + q, lambda c: face_you(c, *q), H_ @ S(.219, .249, .216), face=True); C.HAIR, C.SKIN = a, b
    if hat == 'fire': c = rgb('D6322E'); put('cyl20', H_ @ T(0, .13, -.02) @ RX(-.06) @ S(.31, .035, .34), c); put('ball2', H_ @ T(0, .15, -.02) @ S(.225, .17, .235), c); put('soft', H_ @ T(0, .24, -.02) @ S(.04, .16, .40), mix(c, INK, .2)); put('soft', H_ @ T(0, .20, .205) @ RX(-.2) @ S(.12, .14, .03), GOLD)
    elif hat: c = rgb(hat); put('ball2', H_ @ T(0, .13, -.02) @ S(.232, .15, .228), c); put('soft', H_ @ T(0, .115, .22) @ RX(.12) @ S(.30, .03, .18), mix(c, INK, .25))
    return H_
FIREMAN = [dict(top='D8A23C', legs='D8A23C', stripe='F6FF8A', coat=True, hat='fire', shoe='1D1B2A', **k) for k in (dict(skin='F0B48A', hair='7A3B22', stache=True, wide=1.12), dict(skin='8A5638', hair='1D1512', style='short'), dict(skin='E3A67A', hair='2A1E1A', wide=.95), dict(skin='F4C6A0', hair='C9CCD6', stache=True, wide=1.18))]
INSURER = dict(skin='EBB58E', hair='4A4038', top='6A6F86', legs='4A4E62', tie='B8323F', style='bald')
def smokealarm(M, on=0.0, new=False, key='al'):
    """Hangs from y = 0, the lamp looks down."""
    c = rgb('F4F1EA') if not new else rgb('E9F2FF'); r = .17 if not new else .23; put('cyl20', M @ T(0, -.02, 0) @ S(r, .04, r), mix(c, INK, .12)); put('cyl20', M @ T(0, -.055, 0) @ S(r * .90, .05, r * .90), c); put('cyl20', M @ T(0, -.082, 0) @ S(r * .45, .012, r * .45), mix(c, INK, .10)); [put('box', M @ RY(i * math.pi / 6) @ T(r * .68, -.082, 0) @ S(.06, .008, .014), mix(c, INK, .55)) for i in range(12)]
    put('ball', M @ T(r * .30, -.090, r * .28) @ S(.022), mix(rgb('5A1A1A'), rgb('FF3020'), on), .2 + .8 * on)
    if on > .02: K.pic('halo', halo, M @ T(r * .30, -.115, r * .28) @ RX(math.pi / 2) @ S(.55 * on, .55 * on, 1), 256, 256, 1)
def halo(c): g = cairo.RadialGradient(128, 128, 4, 128, 128, 126); [g.add_color_stop_rgba(k, 1, .22, .12, a) for k, a in ((0, .85), (.25, .45), (1, 0))]; c.set_source(g); c.paint()
def battery(M, s=1.0): M = M @ S(s); put('soft', M @ S(.13, .22, .08), INK); put('soft', M @ T(0, .06, 0) @ S(.134, .09, .084), GOLD); [put('cyl', M @ T(x, .125, 0) @ S(.022, .03, .022), METAL) for x in (-.032, .032)]
def chair(M, col=WOOD): put('soft', M @ T(0, .46, 0) @ S(.52, .06, .50), col); [put('box', M @ T(x, .22, z) @ S(.05, .46, .05), mix(col, INK, .15)) for x in (-.21, .21) for z in (-.20, .20)]; [put('box', M @ T(x, .75, -.22) @ S(.05, .55, .05), mix(col, INK, .15)) for x in (-.21, .21)]; put('soft', M @ T(0, .92, -.22) @ S(.50, .18, .05), col)
def bed(M, blanket=rgb('E0563F'), w=1.5): put('soft', M @ T(0, .27, 1.05) @ S(w + .06, .22, 2.2), WOOD_D); put('soft', M @ T(0, .47, 1.05) @ S(w, .24, 2.1), WHITE); put('soft', M @ T(0, .72, -.04) @ S(w + .16, 1.35, .10), WOOD); put('soft', M @ T(0, .62, .28) @ S(w * .72, .16, .42), WHITE); put('soft', M @ T(0, .53, 1.42) @ S(w + .08, .24, 1.42), blanket); put('soft', M @ T(0, .60, .78) @ S(w + .06, .14, .26), mix(blanket, WHITE, .75))
def sledge(M): put('cyl', M @ T(0, .45, 0) @ S(.026, 1.05, .026), WOOD); put('soft', M @ T(0, .98, 0) @ S(.16, .16, .38), rgb('6A7080'))
def firetruck(M, t):
    c = rgb('D6322E'); put('soft', M @ T(0, .95, -.5) @ S(1.7, 1.3, 3.4), c); put('soft', M @ T(0, 1.05, 1.75) @ S(1.7, 1.5, 1.3), c); put('box', M @ T(0, 1.40, 2.42) @ S(1.35, .56, .08), rgb('BFE6F7'), .4); put('box', M @ T(.86, 1.40, 1.8) @ S(.04, .50, .8), rgb('BFE6F7'), .4); put('box', M @ T(0, .85, 0) @ S(1.74, .14, 5.0), WHITE); [put('cyl20', M @ T(s * .82, .36, z) @ RZ(math.pi / 2) @ S(.36, .20, .36), INK) for s in (1, -1) for z in (1.6, -1.2)]
    [put('box', M @ T(s * .3, 1.78, -.6) @ S(.06, .08, 3.6), METAL) for s in (1, -1)]; [put('box', M @ T(0, 1.78, -2.2 + .4 * i) @ S(.6, .05, .06), METAL) for i in range(9)]; f = math.sin(t * 14) > 0
    for s in (1, -1): put('soft', M @ T(s * .4, 1.90, 1.75) @ S(.5, .20, .28), rgb('FF4030') if (s > 0) == f else rgb('5A2020'), 1.0 if (s > 0) == f else 0)
def cactus(M, s=1.0): M = M @ S(s); g = rgb('4F9A5A'); put('cyl', M @ T(0, .9, 0) @ S(.20, 1.8, .20), g); put('ball', M @ T(0, 1.8, 0) @ S(.20), g); [(put('cyl', M @ along((0, y, 0), (d * .48, y, 0), .12), g), put('ball', M @ T(d * .48, y, 0) @ S(.13), g), put('cyl', M @ along((d * .48, y, 0), (d * .48, y + h, 0), .12), g), put('ball', M @ T(d * .48, y + h, 0) @ S(.12), g)) for d, y, h in ((1, .85, .55), (-1, 1.15, .42))]
def lawnchair(M, c=rgb('F6F0E0'), c2=rgb('4F9BE8')): [put('box', M @ T(x, .34, .05) @ S(.09, .03, .56), c2 if i % 2 else c) for i, x in enumerate(np.linspace(-.24, .24, 6))]; [put('box', M @ T(x, .68, -.30) @ RX(-.28) @ S(.09, .72, .03), c2 if i % 2 else c) for i, x in enumerate(np.linspace(-.24, .24, 6))]; [put('cyl', M @ along((s * .30, 0, a), (s * .30, .56, b), .018), METAL) for s in (1, -1) for a, b in ((.32, -.26), (-.34, .30))]; [put('soft', M @ T(s * .31, .57, .02) @ S(.07, .03, .56), WHITE) for s in (1, -1)]
def stars(n=70, seed=3, z=-60, y=(5, 60), x=(-26, 26), s=.13): r = np.random.default_rng(seed); [put('rock', T(a, b, z) @ S(s * q), (1, 1, 1), 1.0) for a, b, q in zip(r.uniform(*x, n), r.uniform(*y, n), r.uniform(.5, 1.3, n))]
# ---------- town and travel (GG03) ----------
CROWD = [dict(skin='F0B48A', hair='D9B45A', top='E0563F', legs='3A4160', style='long'), dict(skin='8A5638', hair='1D1512', top='F2C14E', legs='4A4E62'), dict(skin='E3A67A', hair='2A1E1A', top='4DB3A2', legs='6A4A3A', style='bun', skirt=True), dict(skin='F4C6A0', hair='C9CCD6', top='7A6AB8', legs='5A5E72', style='bald', stache=True), dict(skin='C98A5E', hair='2A1512', top='F08A3C', legs='2F4A6A', style='curl'),
         dict(skin='F2B98C', hair='8A3A22', top='5A8AE0', legs='3A3040', style='short'), dict(skin='6E4530', hair='15100E', top='EE6A8A', legs='7A3A5A', style='bun', skirt=True), dict(skin='EBC09A', hair='4A3020', top='8AB85A', legs='4A4E62', wide=1.12), dict(skin='D9A074', hair='1D1512', top='F6F0E0', legs='3A4160', style='long')]
WAVER = dict(skin='E3A67A', hair='2A1E1A', top='3FA36A', legs='4A4E62', stache=True); WOMAN = dict(skin='F0B48A', hair='B8432E', top='F2C14E', legs='4F6FD0', style='long', skirt=True); DRIVER = dict(skin='C98A5E', hair='D9DCE4', top='E8772E', legs='4A4038', stache=True, hat='6A4A32'); HOPEFUL = dict(skin='EBB58E', hair='2A1E1A', top='5A8AE0', legs='6A5A48', style='curl'); MAMA = dict(skin='E3A67A', hair='D9DCE4', top='7A4A8A', legs='4A3A6A', style='bun', skirt=True)
def pigeon(M, t=0.0, yaw=0.0, nod=0.0, eye=1.0, col=rgb('8C97B0'), step=0.0):
    put('ball2', M @ T(0, .17, 0) @ RX(-.25) @ S(.10, .10, .16), col); put('soft', M @ T(0, .15, -.19) @ RX(.15) @ S(.10, .025, .14), mix(col, INK, .3)); [put('soft', M @ T(s * .095, .18, -.03) @ RX(-.2) @ S(.025, .11, .22), mix(col, WHITE, .25)) for s in (1, -1)]; [put('box', M @ T(s * .097, .155, -.06) @ RX(-.2) @ S(.028, .02, .16), INK) for s in (1, -1)]
    H_ = M @ T(0, .30, .11 + .03 * nod) @ RY(yaw); put('cyl', M @ along((0, .20, .08), (0, .30, .11 + .03 * nod), .055), rgb('5F9A8C')); put('ball2', H_ @ S(.066, .070, .070), mix(col, INK, .15)); put('cone', H_ @ T(0, -.008, .085) @ RX(math.pi / 2) @ S(.022, .06, .018), GOLD); put('ball', H_ @ T(0, .014, .062) @ S(.024, .014, .02), WHITE)
    [(put('ball', H_ @ T(s * .048, .014, .034) @ S(.024), rgb('FF8A3C')), put('ball', H_ @ T(s * .060, .014, .044) @ S(.012), INK)) for s in (1, -1)]; [(put('cyl', M @ along((s * .04, .09, 0), (s * .04, .01, .02 + s * step), .011), rgb('E8705A')), put('soft', M @ T(s * .04, .008, .04 + s * step) @ S(.05, .012, .08), rgb('E8705A'))) for s in (1, -1)]
def checker(c): c.set_source_rgb(*WHITE); c.paint(); c.set_source_rgb(*INK); [(c.rectangle(32 * i, 32 * ((i + j) % 2) if 0 else 32 * j, 32, 32), c.fill()) for i in range(16) for j in range(2) if (i + j) % 2]
def taxi(M, t=0.0, sea=False, lit=True, win=True):
    """Along z, the front looks to +z."""
    c = TAXI; put('soft', M @ T(0, .52, 0) @ S(1.42, .52, 3.5), c); put('taper', M @ T(0, 1.05, -.15) @ S(1.34, .62, 1.9), c if not win else rgb('A9D3E6'), .0); put('soft', M @ T(0, 1.38, -.15) @ S(1.02, .10, 1.44), c)
    [put('box', M @ along((s * .66, .76, z0), (s * .49, 1.36, z1), .05), c) for s in (1, -1) for z0, z1 in ((.78, .52), (-.12, -.12), (-1.08, -.82))]
    for s in (1, -1): K.pic('chk', checker, M @ T(s * .722, .60, 0) @ RY(s * math.pi / 2) @ S(2.5, .16, 1), 512, 64); [(put('cyl20', M @ T(s * .66, .32, z) @ RZ(math.pi / 2) @ S(.32, .20, .32), INK), put('cyl', M @ T(s * .77, .32, z) @ RZ(math.pi / 2) @ S(.16, .04, .16), METAL)) for z in (1.10, -1.10)]; put('ball', M @ T(s * .48, .60, 1.73) @ S(.12, .12, .05), rgb('FFF3B0'), .8); put('ball', M @ T(s * .52, .60, -1.73) @ S(.10, .08, .05), RED, .5); put('box', M @ T(s * .725, .72, .32) @ S(.02, .03, .14), METAL)
    [put('soft', M @ T(0, .36, z) @ S(1.44, .14, .10), METAL) for z in (1.76, -1.76)]; put('soft', M @ T(0, 1.52, -.10) @ S(.66, .22, .20), WHITE, .3 if lit else 0); d = lambda c_: ctext(c_, 'TAXI', 256, 126, 140, INK); [K.pic('txs', d, M @ T(0, 1.52, -.10 + s * .106) @ RY(0 if s > 0 else math.pi) @ S(.60, .19, 1), 512, 160, .4) for s in (1, -1)]; [K.pic('txs', d, M @ T(s * .336, 1.52, -.10) @ RY(s * math.pi / 2) @ S(.19, .10, 1), 512, 160, .4) for s in (1, -1)]
    if sea:
        g = rgb('3F8A5A'); [put('soft', M @ T(x, y, z) @ RZ(a) @ S(.07, h, .05), mix(g, WHITE, .12 * (i % 2))) for i, (x, y, z, a, h) in enumerate(((.74, .80, .9, .1, .5), (.76, .70, .75, -.15, .4), (.62, 1.22, -.5, .3, .5), (-.74, .8, .4, 0, .5), (.76, .62, -.6, .2, .45), (.3, 1.45, .55, 1.2, .4), (-.3, .82, 1.6, 1.3, .6)))]
        for q in (M @ T(.745, .62, .35) @ RY(math.pi / 2), M @ T(-.30, .83, 1.35) @ RX(-math.pi / 2)): [put('taper', q @ RZ(a) @ T(0, .09, 0) @ S(.09, .18, .05), rgb('FF7A4A')) for a in np.arange(5) * 1.2566]
        [put('cone', M @ T(x, y, z) @ RZ(-math.pi / 2) @ S(.05, .06, .05), rgb('C9C4BC')) for x, y, z in ((.73, .45, .2), (.73, .40, .32), (.73, .48, -.4), (.73, .38, -.3))]
def building(M, w, h, col, seed=1, roof=None, floors=None, lit=0.0):
    put('box', M @ T(0, h / 2, 0) @ S(w, h, 3), col); n = floors or int(h / 1.25); m = max(1, int(w / 1.0)); put('box', M @ T(0, h + .06, .05) @ S(w + .2, .16, 3.2), roof or mix(col, WHITE, .4)); r = np.random.default_rng(seed)
    if roof: put('roof', M @ T(0, h + .1, 0) @ S(w + .3, .9, 3.3), roof)
    [(put('box', M @ T((i - (m - 1) / 2) * w / m, .95 + 1.22 * j, 1.51) @ S(w / m * .58, .80, .05), WHITE), put('box', M @ T((i - (m - 1) / 2) * w / m, .95 + 1.22 * j, 1.535) @ S(w / m * .46, .68, .04), mix(rgb('5F8FB8'), rgb('FFE08A'), lit * (r.random() > .4)), .25)) for i in range(m) for j in range(n)]
def suitcase(M, col): put('soft', M @ T(0, .34, 0) @ S(.42, .58, .24), col); [put('soft', M @ T(0, y, 0) @ S(.43, .03, .25), mix(col, INK, .3)) for y in (.22, .46)]; [put('cyl', M @ along((s * .10, .62, 0), (s * .10, .92, 0), .012), METAL) for s in (1, -1)]; put('soft', M @ T(0, .93, 0) @ S(.24, .04, .04), INK)
def plane(M): put('cyl20', M @ RX(math.pi / 2) @ S(.75, 7.0, .75), WHITE); put('ball2', M @ T(0, 0, 3.5) @ S(.75, .75, 1.2), WHITE); put('cone20', M @ T(0, .12, -4.4) @ RX(-math.pi / 2) @ S(.74, 1.9, .74), WHITE); [put('soft', M @ T(s * 2.6, -.2, .2) @ RY(s * .45) @ S(4.4, .10, 1.2), rgb('C9D3E0')) for s in (1, -1)]; [put('soft', M @ T(s * .95, .3, -4.7) @ RY(s * .4) @ S(1.7, .08, .7), rgb('C9D3E0')) for s in (1, -1)]; put('soft', M @ T(0, 1.2, -4.7) @ RX(-.4) @ S(.12, 1.7, 1.0), rgb('E8772E')); put('box', M @ T(0, -.12, .2) @ S(1.51, .12, 6.2), rgb('E8772E')); [put('soft', M @ T(s * .73, .20, 2.6 - .62 * i) @ S(.08, .26, .20), rgb('3A4A6A')) for s in (1, -1) for i in range(10)]
def thumb(M, h, sk=SKIN, side=1):
    """A thumbs-up that cannot be mistaken for anything else: a wide fist seen from the front, four fingers, a fat thumb on top."""
    Q = M @ T(*h) @ T(0, .02, .02); put('soft', Q @ S(.17, .15, .13), sk); [put('soft', Q @ T(0, .052 - .035 * i, .066) @ S(.150, .031, .035), mix(sk, INK, .07 + .03 * (i % 2))) for i in range(4)]; put('soft', Q @ T(-side * .045, .115, .01) @ RZ(side * .12) @ S(.060, .14, .065), sk); put('ball', Q @ T(-side * .055, .185, .01) @ S(.033), sk)
def palm(M, h, sk=SKIN, side=1): Q = M @ T(*h) @ T(0, .05, 0); put('soft', Q @ S(.13, .13, .05), sk); [put('soft', Q @ T((-.048 + .032 * i), .105 + .012 * (i in (1, 2)), 0) @ RZ(.10 * (1.5 - i)) @ S(.027, .11, .04), sk) for i in range(4)]; put('soft', Q @ T(-side * .082, .02, 0) @ RZ(side * .7) @ S(.03, .09, .04), sk)
def shine(H_): [put('ball', H_ @ T(s * .0745 + dx, .034 + dy, .2015) @ S(r), WHITE, 1.0) for s in (1, -1) for dx, dy, r in ((-.007, .010, .0065), (.008, -.007, .004))]
# ---------- the pigeon business (GG04) ----------
FRY = rgb('F9C846'); OUTLET = rgb('D8362F')
def fry(M, l=.17, r=.030, col=FRY): put('box', M @ S(r, l, r), col); put('box', M @ T(0, l * .5, 0) @ S(r * 1.04, l * .10, r * 1.04), mix(col, rgb('B5762A'), .45))
def frybox(M, s=1.0, n=11, seed=2):
    """A red paper box, the fries stick out of the top."""
    M = M @ S(s); r = np.random.default_rng(seed); put('taper', M @ T(0, .10, 0) @ RX(math.pi) @ S(.22, .20, .12), OUTLET); put('soft', M @ T(0, .11, .062) @ S(.10, .08, .01), WHITE); [fry(M @ T(x, .22 + h, z) @ RZ(-x * 1.6) , .17) for x, h, z in zip(np.linspace(-.075, .075, n), r.uniform(-.02, .05, n), r.uniform(-.03, .03, n))]
def clipboard(M, s=1.0): M = M @ S(s); put('soft', M @ S(.30, .40, .02), WOOD_D); put('box', M @ T(0, -.015, .014) @ S(.25, .33, .006), WHITE); put('soft', M @ T(0, .175, .02) @ S(.12, .05, .03), METAL); [put('box', M @ T(0, .08 - .06 * i, .019) @ S(.19, .012, .004), mix(INK, WHITE, .4)) for i in range(4)]
def keith(M, t=0.0, wing=0.0, clip=False, tag=True, brow=.35, wside=1, **k):
    """The manager: a dark pigeon with a tie. wing 0..1 lifts the wing on his left (wside -1: right)."""
    pigeon(M, t, col=rgb('6B7590'), **k); q = M @ T(0, .20, .155) @ RX(-.30); put('soft', q @ T(0, .035, .010) @ S(.040, .034, .024), RED); put('taper', q @ T(0, -.045, .008) @ RX(math.pi) @ S(.052, .13, .016), RED)
    H_ = M @ T(0, .30, .11 + .03 * k.get('nod', 0)) @ RY(k.get('yaw', 0)); [put('soft', H_ @ T(s * .040, .046, .050) @ RZ(s * brow) @ S(.052, .014, .024), INK) for s in (1, -1)]
    if tag: put('soft', M @ T(-.060, .205, .150) @ RY(-.5) @ RX(-.3) @ S(.060, .032, .010), WHITE)
    if wing > .02: a = lerp(-1.3, .25, wing); W_ = M @ T(wside * .085, .22, 0) @ RZ(wside * a); put('soft', W_ @ T(wside * .13, 0, 0) @ S(.26, .030, .13), rgb('6B7590')); [put('soft', W_ @ T(wside * .26, -.004, -.04 + .04 * i) @ S(.10, .022, .034), mix(rgb('6B7590'), INK, .25)) for i in range(3)]
    if clip: clipboard(M @ T(.17, .20, .12) @ RY(.25) @ RX(-.15), .62)
def paperhat(H_): put('taper', H_ @ T(0, .255, -.01) @ RX(-.06) @ S(.36, .17, .40), WHITE); put('soft', H_ @ T(0, .195, -.01) @ RX(-.06) @ S(.385, .055, .425), OUTLET)
def swan(M, t=0.0, spread=0.0, nod=0.0, yaw=0.0, cap=True, beak=0.0):
    """Security. About 1.75 high."""
    w = rgb('FFFFFF'); g = rgb('E4E8F0'); [(put('cyl', M @ along((s * .16, .42, 0), (s * .16, .05, .04), .035), rgb('3A3A48')), put('soft', M @ T(s * .16, .03, .10) @ S(.20, .05, .28), rgb('3A3A48'))) for s in (1, -1)]
    put('ball2', M @ T(0, .68, -.08) @ RX(-.20) @ S(.36, .34, .52), w); put('cone', M @ T(0, .84, -.62) @ RX(-1.2) @ S(.20, .36, .12), g)
    for s in (1, -1):
        W_ = M @ T(s * .28, .82, -.05) @ RZ(s * lerp(-1.25, .55, spread)); [put('soft', W_ @ T(s * (.16 + .20 * i) , -.02 * i * (1 - spread), -.02 * i) @ RZ(s * .10 * i) @ RX(-.9 * spread) @ S(.28, .06, .56 - .08 * i), mix(w, g, .3 * i)) for i in range(4)] if spread > .05 else put('ball', M @ T(s * .32, .72, -.12) @ RX(-.25) @ S(.10, .25, .44), g)
    P = [(0, .86, .30), (0, 1.08, .42), (0, 1.30, .36), (0, 1.48, .26), (0, 1.60, .30)]; [put('cyl', M @ along(a, b, .105 - .008 * i), w) for i, (a, b) in enumerate(zip(P, P[1:]))]; [put('ball', M @ T(*p) @ S(.106 - .008 * i), w) for i, p in enumerate(P)]
    H_ = M @ T(0, 1.64, .33) @ RY(yaw) @ RX(nod); put('ball2', H_ @ S(.135, .130, .155), w); put('soft', H_ @ T(0, -.015, .135) @ S(.13, .085, .07), INK); put('soft', H_ @ T(0, -.012, .235) @ S(.100, .045, .20), rgb('F28A2E')); put('soft', H_ @ RX(beak * .5) @ T(0, -.050, .215) @ S(.085, .024, .16), rgb('C96A1E'))
    for s in (1, -1): put('ball', H_ @ T(s * .085, .040, .095) @ S(.036, .034, .030), INK); put('ball', H_ @ T(s * .092, .052, .118) @ S(.009), WHITE, 1.0); put('soft', H_ @ T(s * .080, .083, .105) @ RZ(s * .42) @ S(.085, .022, .035), INK)
    if cap: c = rgb('27335C'); put('cyl20', H_ @ T(0, .135, -.01) @ S(.125, .07, .125), c); put('cyl20', H_ @ T(0, .180, -.01) @ S(.165, .045, .165), c); put('soft', H_ @ T(0, .108, .13) @ RX(.2) @ S(.20, .018, .12), INK); put('ball', H_ @ T(0, .150, .122) @ S(.030, .030, .012), GOLD); put('soft', M @ T(0, .86, .40) @ S(.001), c)
def parkbench(M): [put('soft', M @ T(0, .42, -.16 + .16 * i) @ S(1.75, .05, .13), WOOD) for i in range(3)]; [put('soft', M @ T(0, .62 + .17 * i, -.30 - .03 * i) @ RX(-.18) @ S(1.75, .13, .04), WOOD) for i in range(2)]; [(put('box', M @ T(s * .74, .21, z) @ S(.06, .42, .06), INK)) for s in (1, -1) for z in (.14, -.22)]; [put('box', M @ T(s * .74, .62, -.32) @ RX(-.18) @ S(.06, .50, .04), INK) for s in (1, -1)]
# ---------- things that come apart (GG05) ----------
SCREW = rgb('C9D0DE')
def screw(M, l=1.0, fat=1.0, col=SCREW):
    """The head sits at y = 0 and looks up, the tip is at y = -l."""
    r = l * .085 * fat; put('cyl20', M @ T(0, .02 * l, 0) @ S(r * 2.5, l * .085, r * 2.5), mix(col, WHITE, .3)); put('ball2', M @ T(0, .055 * l, 0) @ S(r * 2.35, l * .055, r * 2.35), mix(col, WHITE, .3)); [put('box', M @ T(0, .098 * l, 0) @ RY(a) @ S(r * 2.9, l * .035, r * .62), INK) for a in (0, math.pi / 2)]
    put('cyl', M @ T(0, -.40 * l, 0) @ S(r, l * .76, r), col); [put('cyl', M @ T(0, -(.14 + .078 * i) * l, 0) @ RZ(.16) @ S(r * 1.42, l * .026, r * 1.42), mix(col, INK, .22)) for i in range(9)]; put('cone', M @ T(0, -.88 * l, 0) @ RX(math.pi) @ S(r * .98, l * .24, r * .98), col)
def driver(M, l=.5): """A screwdriver, the tip at y = 0, the handle above."""; put('cyl', M @ T(0, l * .28, 0) @ S(.016 * l / .5, l * .56, .016 * l / .5), METAL); put('cyl', M @ T(0, l * .76, 0) @ S(.048 * l / .5, l * .46, .048 * l / .5), OUTLET); put('ball', M @ T(0, l * 1.0, 0) @ S(.048 * l / .5), OUTLET)
def shelf(M, u=99.0, col=rgb('E3B06F')):
    """1.10 wide, 1.30 high. u: seconds since the pieces started to fly in; 99 is done."""
    P = [((-.52, .65, 0), (.06, 1.30, .36)), ((.52, .65, 0), (.06, 1.30, .36)), ((0, .10, 0), (1.0, .06, .34)), ((0, .50, 0), (1.0, .06, .34)), ((0, .90, 0), (1.0, .06, .34)), ((0, 1.29, 0), (1.12, .06, .38))]
    for i, (p, s) in enumerate(P): k = out(ramp(u, .06 * i, .06 * i + .26)); a = (1 - k); d = ((-2.0, .5), (2.0, .7), (-1.6, 1.6), (1.8, 1.8), (-1.0, 2.4), (.6, 2.6))[i]; put('soft', M @ T(p[0] + d[0] * a, p[1] + d[1] * a, p[2] + a * .8) @ RZ(a * 2.5) @ RX(a * 2) @ S(*s), mix(col, WOOD_D, .10 * (i % 2)))
def car(M, col=rgb('4F8FE8'), t=0.0, k=0.0):
    """Along x, the front looks to +x. k 0..1: everything that was held by one screw lets go."""
    g = 1 - (1 - k) ** 2; dn = -.20 * g; put('soft', M @ T(0, .52 + dn, 0) @ S(3.1, .46, 1.40), col); put('taper', M @ T(-.15, .98 + dn, 0) @ S(1.75, .52, 1.26), rgb('BFE6F7')); put('soft', M @ T(-.15 - 1.0 * g, 1.26 + dn + .9 * math.sin(g * 3.0) * .6 - .9 * g * g, 0) @ RZ(1.9 * g) @ S(1.32, .08, 1.0), col); [put('box', M @ T(x, .98 + dn, z) @ S(.07, .52, .06), col) for x in (-.20, ) for z in (-.60, .60)]
    for i, (x, z) in enumerate(((1.0, .68), (-1.0, .68), (1.0, -.68), (-1.0, -.68))): s = 1 if x > 0 else -1; W_ = M @ T(x + s * 1.1 * g * (z > 0), .32, z + (.55 * g if z > 0 else 0)) @ RX(math.pi / 2) @ RY(-s * 4 * g); put('cyl20', W_ @ S(.32, .20, .32), INK); put('cyl6', W_ @ T(0, .11, 0) @ S(.17, .03, .17), METAL)
    D = M @ T(-.15, .30 + dn, .72) @ RX(1.45 * g) @ T(0, .20, 0); put('soft', D @ S(.95, .42, .05), mix(col, WHITE, .10)); put('soft', D @ T(-.30, .10, .04) @ S(.16, .04, .03), METAL); [put('soft', M @ T(s * (1.56 + .5 * g), .38 - .30 * g, 0) @ RZ(.3 * g) @ S(.10, .16, 1.42), METAL) for s in (1, -1)]; [put('ball', M @ T(1.54 + .25 * g, .60 + dn - .2 * g, z) @ S(.05, .11, .11), rgb('FFF3B0'), .7) for z in (-.45, .45)]
def ferriswheel(M, t=0.0, a=0.0, off=0.0, r=2.6, frame=True):
    """Faces +z, stands on y = 0. off: how far the wheel has come away from its stand along x (the caller rolls it with a)."""
    h = r + .75; cs = [rgb(c) for c in ('EE3B3B', 'FFC533', '4F9BE8', '6BC84F', 'F08AC0')]
    if frame: [put('cyl', M @ along((s * 1.5, 0, z), (0, h, z * .55), .09), WHITE) for s in (1, -1) for z in (.62, -.62)]; put('box', M @ T(0, .08, 0) @ S(3.6, .16, 1.7), rgb('8A93A8'))
    W_ = M @ T(off, h if off == 0 else r + .02, 0) @ RZ(a); [ring(W_ @ T(0, 0, z), r, .10, cs[0] if z > 0 else cs[1], 20) for z in (.32, -.32)]; [ring(W_ @ T(0, 0, z), r * .55, .06, WHITE, 12) for z in (.32, -.32)]; put('cyl', W_ @ RX(math.pi / 2) @ S(.22, .95, .22), GOLD)
    for i in range(10):
        q = 2 * math.pi * i / 10; [put('cyl', W_ @ along((0, 0, z), (r * math.cos(q), r * math.sin(q), z), .035), WHITE) for z in (.32, -.32)]; [put('ball', W_ @ T(r * math.cos(q + .31 * j) * 1.0, r * math.sin(q + .31 * j), .39) @ S(.055), rgb('FFF6C0'), 1.0 if (i + j + int(t * 5)) % 2 else .3) for j in (0, 1)]
        G_ = W_ @ T(r * math.cos(q), r * math.sin(q), 0) @ RZ(-a) @ T(0, -.26, 0); put('soft', G_ @ T(0, -.10, 0) @ S(.52, .28, .50), cs[i % 5]); put('cone', G_ @ T(0, .27, 0) @ S(.34, .18, .34), cs[(i + 1) % 5]); [put('cyl', G_ @ T(s * .21, .10, 0) @ S(.016, .30, .016), WHITE) for s in (1, -1)]
def moon(M, r=1.0, hole=True, e=.55, seed=8):
    """A pale ball with craters. The hole for the screw is a dark ring with a cross in it, in the middle of the side that looks to +z."""
    c = rgb('FFF2C4'); put('ball2', M @ S(r), c, e); g = np.random.default_rng(seed)
    for a, b, q in ((-.55, .45, .20), (.62, .30, .16), (.45, -.55, .22), (-.50, -.42, .15), (-.05, .72, .13), (.05, -.80, .12), (-.82, .02, .12)): z = math.sqrt(max(0, 1 - a * a - b * b)); n = np.array((a, b, z)); put('cyl', M @ along(tuple(n * r * .93), tuple(n * r * 1.005), q * r), mix(c, rgb('C9A860'), .45), e * .8)
    if hole: put('cyl20', M @ T(0, 0, r * .955) @ RX(math.pi / 2) @ S(r * .17, r * .10, r * .17), rgb('3A3040'), .1); put('cyl20', M @ T(0, 0, r * .95) @ RX(math.pi / 2) @ S(r * .21, r * .08, r * .21), mix(c, rgb('C9A860'), .7), .3)
def ladder(M, h, w=.42, col=rgb('E8B23A')): [put('box', M @ T(s * w / 2, h / 2, 0) @ S(.05, h, .05), col) for s in (1, -1)]; [put('box', M @ T(0, .25 + .30 * i, 0) @ S(w, .035, .04), mix(col, WHITE, .2)) for i in range(int((h - .2) / .30))]
