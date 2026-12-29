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
# ---------- the bank and the brother (GG06) ----------
KEVIN = dict(skin='F2B98C', hair='7A3B22', top='3E6FA8', legs='4A4E62', style='curl', wide=1.06)
BANKB = rgb('2F7FD8')
def safeface(c, x, y, s, mood='smile', talk=0):
    """The bank: a small steel safe with a face (cairo, about 300 x 280 at s = 1). talk 0..2 opens the mouth."""
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); R = lambda a, b, w, h, col: (c.set_source_rgb(*col), c.rectangle(a, b, w, h), c.fill()); st = rgb('8FA6C4')
    [R(q, 128, 44, 26, INK) for q in (-118, 74)]; R(-154, -138, 308, 276, INK); R(-144, -128, 288, 256, st); R(-122, -106, 244, 212, mix(st, WHITE, .35)); [R(-150, q, 24, 44, GOLD) for q in (-84, 42)]
    hot = dict(pity=1, joy=1).get(mood, 0)
    for e in (-1, 1):
        ex, r = e * 54, dict(shock=40, joy=34, pity=38).get(mood, 32); c.arc(ex, -34, r, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.arc(ex, -34 + (6 if mood == 'pity' else 0), dict(shock=9, pity=22, joy=20).get(mood, 15), 0, 7); c.fill()
        if hot: c.arc(ex - 7, -44, 7, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
        b = dict(pity=.42, strict=-.42, shock=.15).get(mood, 0); by = dict(shock=-98, joy=-90, strict=-68).get(mood, -84); c.set_source_rgb(*INK); c.set_line_width(13); c.move_to(ex + e * 28, by + b * 26); c.line_to(ex - e * 28, by - b * 26); c.stroke()
        if hot: c.set_source_rgba(*rgb('FF8A9A'), .75); c.arc(e * 96, 22, 18, 0, 7); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(10)
    if mood == 'shock': c.save(); c.translate(0, 52); c.scale(1, 1.0 + .25 * talk); c.arc(0, 0, 20, 0, 7); c.restore(); c.fill()
    elif talk and mood in ('strict', 'pity'): c.save(); c.translate(0, 58 + 5 * talk); c.scale(40, -(16 + 12 * talk)); c.move_to(-1, 0); c.curve_to(-.8, 1.25, .8, 1.25, 1, 0); c.close_path(); c.restore(); c.set_source_rgb(*rgb('7A1F2B')); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    elif talk: c.save(); c.translate(0, 40); c.scale(46, 20 + 16 * talk); c.move_to(-1, 0); c.curve_to(-.8, 1.25, .8, 1.25, 1, 0); c.close_path(); c.restore(); c.set_source_rgb(*rgb('7A1F2B')); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    elif mood == 'joy': c.save(); c.translate(0, 34); c.scale(58, 44); c.move_to(-1, 0); c.curve_to(-.8, 1.3, .8, 1.3, 1, 0); c.close_path(); c.restore(); c.set_source_rgb(*rgb('7A1F2B')); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    elif mood == 'strict': c.move_to(-34, 54); c.line_to(34, 54); c.stroke()
    elif mood == 'pity': c.move_to(-28, 60); c.curve_to(-12, 44, 12, 44, 28, 60); c.stroke()
    else: c.move_to(-42, 40); c.curve_to(-24, 70, 24, 70, 42, 40); c.stroke()
    c.restore()
def laptop(M, key=None, draw=None, glow=.92, h=.448):
    """The hinge is the origin, the screen looks to +z, the keys lie in front of it."""
    c = rgb('4A5268'); put('soft', M @ T(0, .012, .21) @ S(.66, .026, .44), c); [put('box', M @ T(-.25 + .0835 * i + .012 * j, .029, .10 + .062 * j) @ S(.068, .012, .048), mix(c, WHITE, .35)) for i in range(7) for j in range(4)]; L_ = M @ RX(-.16) @ T(0, .021 + h / 2, -.012); put('soft', L_ @ S(.68, h + .042, .024), c); put('ball', L_ @ T(0, .02, -.016) @ S(.05, .05, .006), GOLD)
    if draw: K.pic(key, draw, L_ @ T(0, .002, .0145) @ S(.64, h, 1), 1000, round(1000 * h / .64), glow)
def kevin(M, t=0.0, wet=1.0, cap=True, **k):
    """Greg's brother: the same curls, a captain's cap and an orange life jacket. wet: weed, a small crab on the cap."""
    H_ = person(M, t, **{**KEVIN, **k}); hip, lean = k.get('hip', .80), k.get('lean', 0); B = M @ T(0, hip, 0) @ RX(lean); o = rgb('FF6A1F'); [put('soft', B @ T(s * .098, .27, .125) @ RX(-.12) @ S(.165, .40, .11), o) for s in (1, -1)]; put('soft', B @ T(0, .27, -.13) @ S(.36, .40, .10), o); [put('box', B @ T(0, y, .160) @ RX(-.12) @ S(.40, .035, .05), INK) for y in (.18, .32)]; [put('soft', B @ T(0, y, .192) @ S(.07, .05, .02), METAL) for y in (.18, .32)]; put('cyl', B @ T(0, .475, .02) @ S(.155, .07, .135), o)
    if cap: put('cyl20', H_ @ T(0, .185, -.01) @ S(.225, .09, .225), WHITE); put('cyl20', H_ @ T(0, .255, -.01) @ RX(.08) @ S(.275, .06, .275), WHITE); put('cyl20', H_ @ T(0, .150, -.01) @ S(.232, .045, .232), NAVY); put('soft', H_ @ T(0, .130, .20) @ RX(.25) @ S(.30, .025, .17), INK); put('ball', H_ @ T(0, .225, .232) @ S(.035, .035, .015), GOLD)
    if wet:
        g = rgb('3F8A5A'); [put('soft', q @ RZ(a) @ S(.045, h, .025), mix(g, WHITE, .12 * (i % 2))) for i, (q, a, h) in enumerate(((B @ T(.17, .40, .19), .3, .34), (B @ T(-.20, .12, .18), -.2, .30), (H_ @ T(-.205, .02, .10), .1, .34), (H_ @ T(.16, .30, .12), 1.1, .22)))]; q = H_ @ T(.06, .31, .06); r = rgb('FF5A3C')
        put('ball', q @ S(.055, .035, .042), r); [(put('ball', q @ T(s * .075, .02, .03) @ S(.024), r), put('cyl', q @ along((s * .022, .02, .02), (s * .026, .055, .025), .006), r), put('ball', q @ T(s * .026, .060, .025) @ S(.012), INK), put('box', q @ along((s * .05, -.01, 0), (s * .09, -.04, .01), .008), r)) for s in (1, -1)]
    return H_
def drips(M, t, w=.5, h=1.5, n=12, seed=3): r = np.random.default_rng(seed); [put('ball', M @ T(x, h * (1 - ((t * 1.1 + p) % 1) ** 2) * y, z) @ S(.013, .026, .013), rgb('8FDCFF'), .35) for x, y, z, p in zip(r.uniform(-w, w, n), r.uniform(.35, 1, n), r.uniform(.02, .24, n), r.uniform(0, 1, n))]
def rowboat(M, col=rgb('E8503A')):
    """Points to +x, 2.2 long, with a small cabin mast and a name on the side."""
    [put('soft', M @ T(-.15, .20, s * .42) @ RX(s * .20) @ S(1.9, .42, .08), col) for s in (1, -1)]; put('soft', M @ T(-.15, .04, 0) @ S(1.9, .08, .80), mix(col, INK, .25)); put('soft', M @ T(-1.08, .20, 0) @ S(.08, .42, .90), col); [put('soft', M @ along((.76, .20, s * .42), (1.22, .24, 0), .20, .04), col) for s in (1, -1)]; [put('soft', M @ T(x, .28, 0) @ S(.20, .05, .82), WOOD) for x in (-.55, .15)]; [put('soft', M @ T(-.15, .42, s * .46) @ S(1.95, .05, .07), WHITE) for s in (1, -1)]
def handset(M, col=RED): put('soft', M @ S(.045, .22, .04), col); [put('soft', M @ T(0, y, .035) @ S(.062, .062, .07), col) for y in (.095, -.095)]
# ---------- the restaurant (GG07) ----------
WAITER = dict(skin='D9A074', hair='1D1512', top='FBF7EE', legs='23212E', shoe='14121C', stache=True); CHEF = dict(skin='EBB58E', hair='5A4038', top='FFFFFF', legs='6A7080', stache=True, wide=1.18, hat=None); CLOTH = rgb('FFF8EA'); BURN = rgb('2A2328')
def bow(B, col=RED): [put('taper', B @ T(s * .045, 0, 0) @ RZ(s * math.pi / 2) @ S(.075, .075, .03), col) for s in (1, -1)]; put('ball', B @ S(.018), mix(col, INK, .2))
def waiter(M, t=0.0, coat=False, apron=True, **k):
    """Vest, bow tie, apron. coat: he is ready to go."""
    H_ = person(M, t, **{**WAITER, **(dict(top='B5803F', coat=True) if coat else {}), **k}); B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); v = rgb('2C2A3A')
    if not coat: [put('soft', B @ T(s * .105, .22, .100) @ RX(-.14) @ RZ(s * .06) @ S(.150, .40, .12), v) for s in (1, -1)]; [put('ball', B @ T(.012, .10 + .09 * i, .175 - .012 * i) @ S(.012), GOLD) for i in range(3)]; bow(B @ T(0, .435, .155))
    else: [put('soft', B @ T(s * .06, .30, .150) @ RX(-.15) @ RZ(s * .22) @ S(.07, .38, .035), rgb('8A5E2C')) for s in (1, -1)]; [put('ball', B @ T(.0, y, .20 + .03 * (y < 0)) @ S(.020), INK) for y in (.18, .04, -.12)]; put('cyl', B @ T(0, .475, .01) @ S(.135, .10, .125), RED); put('soft', B @ T(.10, .30, .185) @ RX(-.15) @ RZ(.08) @ S(.085, .34, .03), RED)
    if apron and not coat: put('bell2', B @ T(0, -.18, .015) @ S(.235, .40, .20), WHITE)
    return H_
def toque(H_, s=1.0): H_ = H_ @ T(0, .16, -.01) @ RX(-.05) @ S(s); put('cyl20', H_ @ T(0, .06, 0) @ S(.215, .16, .215), WHITE); [put('ball', H_ @ T(.13 * math.cos(a), .20 + .02 * (i % 2), .13 * math.sin(a)) @ S(.125), WHITE) for i, a in enumerate(np.arange(6) * 1.0472)]; put('ball', H_ @ T(0, .26, 0) @ S(.15), WHITE)
def chef(M, t=0.0, bags=True, **k):
    H_ = person(M, t, **{**CHEF, **k}); toque(H_); B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); [put('ball', B @ T(s * .06, .10 + .10 * i, .200 - .012 * i) @ S(.014), INK) for s in (1, -1) for i in range(3)]; bow(B @ T(0, .455, .165), rgb('3FA36A'))
    if bags: [put('soft', H_ @ T(s * .078, -.016, .197) @ RZ(s * .10) @ S(.070, .020, .016), mix(rgb('EBB58E'), rgb('6A3A5A'), .45)) for s in (1, -1)]
    return H_
def flames(M, t, n=9, w=1.0, h=.8, seed=1, z=.12):
    r = np.random.default_rng(seed)
    for i, (x, a, p, q) in enumerate(zip(np.linspace(-w / 2, w / 2, n), r.uniform(.6, 1.1, n), r.uniform(0, 6, n), r.uniform(-z, z, n))):
        k = h * a * (.80 + .20 * math.sin(t * 13 + p) + .08 * math.sin(t * 29 + p * 2)); L = M @ T(x, 0, q) @ RZ(.12 * math.sin(t * 9 + p)); g = w / n * 1.15; put('cone', L @ T(0, k * .5, 0) @ S(g, k, g), rgb('FF6A1F'), .85); put('ball', L @ T(0, .04, 0) @ S(g, g * .8, g), rgb('FF6A1F'), .85); put('cone', L @ T(0, k * .34, g * .45) @ S(g * .62, k * .66, g * .62), rgb('FFD23F'), 1.0)
def soup(M, t=0.0, spoon=True): put('taper', M @ T(0, .035, 0) @ RX(math.pi) @ S(.01), WHITE); put('cyl20', M @ T(0, .008, 0) @ S(.19, .016, .19), WHITE); put('cyl20', M @ T(0, .045, 0) @ S(.135, .07, .135), WHITE); put('cyl20', M @ T(0, .078, 0) @ S(.120, .012, .120), rgb('F08A2E')); [put('ball', M @ T(x, .086, z) @ S(.014, .006, .014), rgb('4DB356')) for x, z in ((.03, .02), (-.04, .03), (.01, -.05))]; spoon and put('soft', M @ T(.10, .10, .04) @ RZ(.9) @ S(.018, .20, .02), METAL)
def steak(M, burnt=False): c = rgb('9A4F32') if not burnt else rgb('1C181C'); put('cyl20', M @ T(0, .010, 0) @ S(.20, .02, .20), WHITE); put('soft', M @ T(0, .042, 0) @ RY(.4) @ S(.25, .055, .17), c); [put('box', M @ T(-.06 + .045 * i, .071, 0) @ RY(.4) @ S(.014, .006, .14), mix(c, INK, .6)) for i in range(4)]; burnt or put('soft', M @ T(.09, .044, .05) @ S(.05, .05, .05), rgb('F4D9B0'))
def bottle(M, label=True): g = rgb('2F5A3A'); put('cyl', M @ T(0, .15, 0) @ S(.055, .30, .055), g); put('cone', M @ T(0, .345, 0) @ S(.055, .10, .055), g); put('cyl', M @ T(0, .38, 0) @ S(.020, .14, .020), g); put('cyl', M @ T(0, .445, 0) @ S(.023, .05, .023), rgb('8A2436')); label and put('cyl', M @ T(0, .15, 0) @ S(.057, .13, .057), CLOTH)
def cake(M, left=1.0):
    """A wedding cake, two small people on top. left 0: what is left of it."""
    p = rgb('F7A8B8'); put('cyl20', M @ T(0, .012, 0) @ S(.36, .024, .36), METAL)
    if left <= 0: put('rock', M @ T(-.10, .06, .02) @ S(.10, .07, .09), rgb('F2D9A8')); [put('rock', M @ T(x, .035, z) @ S(.026), rgb('F2D9A8') if i % 2 else WHITE) for i, (x, z) in enumerate(((.10, .12), (.18, -.05), (.02, -.16), (-.20, .16), (.22, .10), (-.02, .20)))]; put('soft', M @ T(.13, .04, .08) @ RZ(1.5) @ S(.045, .15, .04), INK); put('ball', M @ T(.045, .045, .08) @ S(.03), SKIN); return
    for r, y, h in ((.30, .10, .15), (.22, .245, .14), (.14, .38, .13)): put('cyl20', M @ T(0, y, 0) @ S(r, h, r), WHITE); [put('ball', M @ T(r * math.cos(a), y - h * .42, r * math.sin(a)) @ S(.026), p) for a in np.arange(14) * .4488]
    [(put('soft', M @ T(s * .04, .50, 0) @ S(.05, .12, .05), INK if s > 0 else WHITE), put('ball', M @ T(s * .04, .58, 0) @ S(.030), SKIN)) for s in (1, -1)]
def longtable(M, z0, z1, w=.92): L_ = z1 - z0; m = (z0 + z1) / 2; put('soft', M @ T(0, .76, m) @ S(w, .05, L_), CLOTH); put('box', M @ T(0, .52, m) @ S(w * .97, .46, L_ * .985), mix(CLOTH, rgb('B8A890'), .22)); put('box', M @ T(0, .765, m) @ S(w * .30, .046, L_ * 1.003), RED)
# ---------- chaos (GG117) ----------
HORSE = rgb('A8683F')
def horsehead(D, eye=1.0, brow=0.0, mouth=0.0, look_=(0, 0), hat=False, t=0.0):
    c = HORSE; m = rgb('3A2A2A'); w = rgb('F4E4D0'); put('ball2', D @ S(.175, .215, .185), c); put('soft', D @ T(0, .05, .150) @ RX(-.15) @ S(.085, .30, .06), w); J = D @ T(0, -.075, .13) @ RX(.30)
    put('soft', J @ T(0, .025, .13) @ S(.205, .135, .32), c); put('soft', J @ T(0, .010, .275) @ S(.235, .150, .13), w); [put('ball', J @ T(s * .060, .045, .338) @ S(.024, .030, .012), m) for s in (1, -1)]; Q = J @ T(0, -.050, .02) @ RX(mouth * .62)
    if mouth > .05: put('soft', J @ T(0, -.070, .235) @ S(.190, .040, .16), WHITE); [put('box', J @ T(-.066 + .033 * i, -.075, .318) @ S(.004, .045, .004), INK) for i in range(5)]; put('soft', Q @ T(0, .004, .20) @ S(.17, .02, .24), rgb('B8323F')); put('soft', Q @ T(0, .022, .285) @ S(.150, .036, .04), WHITE)
    put('soft', Q @ T(0, -.030, .185) @ S(.190, .055, .28), c); put('soft', Q @ T(0, -.030, .285) @ S(.205, .070, .10), w)
    for s in (1, -1):
        E = D @ T(s * .098, .065, .135) @ RY(s * .35); put('ball', E @ S(.062, .068 * max(.12, min(1.35, eye)), .045), (1, 1, 1)); put('ball', E @ T(look_[0] * .02, look_[1] * .02, .036) @ S(.022 if eye > 1.1 else .030), INK); put('soft', E @ T(0, .080 + .02 * (eye > 1.1), .012) @ RZ(s * brow * .6) @ S(.12, .028, .035), m); put('cone', D @ T(s * .095, .235, -.03) @ RZ(-s * .25) @ S(.045, .15, .035), c)
    [put('rock', D @ T(.02 * math.sin(i * 2), .235 - .075 * i, -.06 - .05 * min(i, 2)) @ S(.085), m) for i in range(6)]; put('rock', D @ T(.02, .225, .09) @ S(.07, .08, .05), m)
    if hat: put('cone20', D @ T(0, .36, .0) @ S(.10, .24, .10), RED); put('ball', D @ T(0, .49, 0) @ S(.035), GOLD)
def horse(M, t=0.0, hands=((.34, .82, .08), (-.34, .82, .08)), feet=((.13, 0, 0), (-.13, 0, 0)), hip=.86, lean=0.0, yaw=0.0, nod=0.0, tilt=0.0, tag=True, **h):
    """The manager: a horse on two legs, white shirt, tie. About 2.0 high."""
    B = M @ T(0, hip, 0) @ RX(lean); sh = WHITE; n = rgb('2C3A5C'); hoof = rgb('2A2328')
    for s, f in zip((1, -1), feet): a = at(T(0, hip, 0) @ RX(lean * .3), (s * .10, -.02, 0)); limb(M, a, (f[0], f[1] + .10, f[2]), .40, .40, (0, 0, 1), .080, n, n); put('taper', M @ T(f[0], f[1] + .06, f[2] + .02) @ S(.19, .12, .21), hoof)
    put('bell2', B @ T(0, -.02, 0) @ S(.25, .24, .20), n); put('bell', B @ T(0, .27, 0) @ S(.27, .52, .20), sh); put('cyl', B @ T(0, .06, 0) @ S(.268, .05, .21), INK); put('ball', B @ T(0, .50, 0) @ S(.21, .08, .15), sh); q = B @ RX(-.13); put('soft', q @ T(0, .46, .185) @ S(.07, .06, .04), RED); put('taper', q @ T(0, .29, .195) @ RX(math.pi) @ S(.10, .30, .03), RED)
    if tag: put('soft', q @ T(.135, .36, .165) @ RY(.35) @ S(.15, .065, .015), GOLD); K.pic('mgr', lambda c: ctext(c, 'MANAGER', 200, 78, 74, INK), q @ T(.137, .36, .175) @ RY(.35) @ S(.14, .055, 1), 400, 110)
    for s, k in zip((1, -1), hands): a = at(T(0, hip, 0) @ RX(lean), (s * .255, .44, 0)); put('ball', M @ T(*a) @ S(.088), sh); e = limb(M, a, k, .30, .29, (s * .55, -.8, -.45), .072, sh, sh, .064); put('taper', M @ T(*e) @ S(.13, .13, .13), hoof)
    put('cyl', B @ along((0, .50, 0), (0, .72, .05), .105), HORSE); H_ = B @ T(0, .84, .06) @ RY(yaw) @ RX(nod) @ RZ(tilt); horsehead(H_, t=t, **h); return H_
def bowlguy(M, t=0.0, clap=0.0, point=None, eye=1.0, mouth='grin', hat=False, brow=0.0):
    """The soup. It has eyes, a mouth and two hands in white gloves. About .32 wide at s = 1."""
    put('cyl20', M @ T(0, .008, 0) @ S(.19, .016, .19), WHITE); put('taper', M @ T(0, .085, 0) @ RX(math.pi) @ S(.36, .15, .36), WHITE); put('cyl20', M @ T(0, .150, 0) @ S(.165, .022, .165), WHITE); put('cyl20', M @ T(0, .158, 0) @ S(.150, .014, .150), rgb('F08A2E')); [put('ball', M @ T(x, .168, z) @ S(.016, .007, .016), rgb('4DB356')) for x, z in ((.05, .03), (-.06, .04), (.01, -.07))]
    for s in (1, -1): E = M @ T(s * .058, .185, .10); put('ball', E @ S(.046, .050 * eye, .036), (1, 1, 1)); put('ball', E @ T(0, .002, .030) @ S(.018 if eye > 1.1 else .022), INK); brow and put('soft', E @ T(0, .060, .012) @ RZ(s * brow) @ S(.085, .018, .02), INK)
    F = M @ T(0, .080, .166) @ RX(.10); put('soft', F @ S(.15, .060 if mouth != 'flat' else .014, .02), INK if mouth == 'flat' else rgb('7A1F2B')); mouth == 'grin' and put('box', F @ T(0, .016, .011) @ S(.12, .020, .004), WHITE)
    for s in (1, -1):
        h = (s * (.045 + .17 * abs(math.sin(clap * math.pi))), .22, .24) if point is None else (point if s > 0 else (-.24, .06, .10)); a = (s * .165, .10, .02); e, b = ik(a, h, .15, .15, (s, -.3, 0)); put('cyl', M @ along(a, e, .015), INK); put('cyl', M @ along(e, b, .015), INK); put('ball2', M @ T(*b) @ S(.048), WHITE); d = np.array(b) - np.array(e); d = d / max(1e-6, np.linalg.norm(d))
        if point is not None and s > 0: put('soft', M @ along(b, tuple(np.array(b) + d * .12), .018), WHITE)
        else: [put('soft', M @ T(b[0] - s * .01, b[1] + .055, b[2] - .025 + .025 * i) @ S(.022, .06, .020), WHITE) for i in range(3)]
    if hat: put('cone20', M @ T(0, .33, .0) @ S(.07, .20, .07), rgb('4F9BE8')); put('ball', M @ T(0, .44, 0) @ S(.026), GOLD)
def lampguy(M, t=0.0, eye=.7, brow=-.2, mouth='flat', hat=False, look_=(0, 0), cord=1.4):
    """A hanging lamp with a face. The shade is .6 wide at s = 1, M is its middle."""
    put('cyl', M @ T(0, .22 + cord / 2, 0) @ S(.014, cord, .014), INK); put('cone20', M @ T(0, .02, 0) @ S(.36, .46, .36), GOLD); put('cyl20', M @ T(0, -.205, 0) @ S(.36, .03, .36), mix(GOLD, INK, .15)); put('ball', M @ T(0, -.24, 0) @ S(.12), rgb('FFF6C8'), 1.0); F = M @ T(0, -.10, .275) @ RX(-.62)
    for s in (1, -1): E = F @ T(s * .088, .085, .0); put('ball', E @ S(.066, .070 * max(.15, eye), .05), (1, 1, 1)); put('ball', E @ T(look_[0] * .02, look_[1] * .02 - .004, .040) @ S(.026, .026 * min(1, eye + .2), .018), INK); eye < .85 and put('soft', E @ T(0, .070 * eye * .8, .012) @ S(.145, .07 * (1.05 - eye) + .02, .085), mix(GOLD, INK, .12)); put('soft', E @ T(0, .10, .02) @ RZ(s * brow) @ S(.13, .026, .03), rgb('6A4A1A'))
    if mouth == 'flat': put('soft', F @ T(0, -.045, .03) @ S(.12, .018, .02), INK)
    elif mouth == 'open': put('soft', F @ T(0, -.050, .03) @ S(.12, .062, .02), rgb('7A1F2B'))
    else: put('soft', F @ T(0, -.045, .03) @ S(.18, .060, .02), rgb('7A1F2B')); put('box', F @ T(0, -.028, .042) @ S(.15, .020, .004), WHITE)
    if hat: put('cone20', M @ T(.10, .27, .06) @ RZ(-.35) @ S(.09, .24, .09), RED); put('ball', M @ T(.145, .39, .06) @ S(.032), WHITE)
def candles(M, n=5, r=.09, y=.445): [(put('cyl', M @ T(r * math.cos(a), y + .05, r * math.sin(a)) @ S(.010, .10, .010), RED), put('ball', M @ T(r * math.cos(a), y + .125, r * math.sin(a)) @ S(.014, .026, .014), rgb('FFD23F'), 1.0)) for a in np.arange(n) * 6.2832 / n]
# ---------- the kitchen loses it (GG118) ----------
CHROME = rgb('C4CCDA')
def toasterguy(M, t=0.0, eye=1.0, brow=0.0, mouth='flat', pop_=0.0, look_=(0, 0), arms=None):
    """A toaster with a face. About .5 wide at s = 1, stands on y = 0. pop_ 0..1 lifts the toast."""
    put('soft', M @ T(0, .20, 0) @ S(.52, .36, .32), CHROME); put('soft', M @ T(0, .035, 0) @ S(.54, .06, .34), INK); [put('box', M @ T(0, .382, z) @ S(.36, .012, .05), INK) for z in (-.07, .07)]; put('soft', M @ T(.285, .24, 0) @ S(.05, .05, .09), INK)
    for z in (-.07, .07): put('soft', M @ T(0, .30 + .24 * pop_, z) @ S(.30, .24, .045), rgb('C98A4A')) if pop_ > .02 else None; put('soft', M @ T(0, .30 + .24 * pop_, z + .024) @ S(.24, .18, .005), rgb('F2D09A')) if pop_ > .02 else None
    for s in (1, -1): E = M @ T(s * .095, .25, .165); put('ball', E @ S(.066, .070 * max(.15, min(1.3, eye)), .035), (1, 1, 1)); put('ball', E @ T(look_[0] * .02, look_[1] * .02, .030) @ S(.020 if eye > 1.1 else .027), INK); eye < .85 and put('soft', E @ T(0, .070 * eye * .8, .008) @ S(.145, .07 * (1.05 - eye) + .02, .07), mix(CHROME, INK, .2)); put('soft', E @ T(0, .098, .01) @ RZ(s * brow) @ S(.14, .028, .03), INK)
    F = M @ T(0, .115, .165)
    if mouth == 'flat': put('soft', F @ S(.15, .018, .02), INK)
    elif mouth == 'boo': put('cyl20', F @ RX(math.pi / 2) @ S(.050, .02, .058), rgb('7A1F2B')); ring(F @ T(0, 0, .008), .054, .014, INK, 10)
    else: put('soft', F @ S(.17, .080, .02), rgb('7A1F2B')); put('box', F @ T(0, .024, .011) @ S(.14, .022, .004), WHITE)
    for s, h in zip((1, -1), arms or ()): e, b = ik((s * .26, .20, 0), h, .17, .17, (s, -.3, 0)); put('cyl', M @ along((s * .26, .20, 0), e, .016), INK); put('cyl', M @ along(e, b, .016), INK); put('ball2', M @ T(*b) @ S(.050), WHITE)
def safeguy(M, t=0.0, mood='smile', talk=0, hands=((.42, .34, .10), (-.42, .34, .10)), feet=((.12, 0, 0), (-.12, 0, 0)), mega=False):
    """The bank in person: the safe from the laptop with arms and legs. About .85 high at s = 1."""
    st = rgb('8FA6C4'); put('soft', M @ T(0, .50, 0) @ S(.56, .52, .36), INK); put('soft', M @ T(0, .50, .012) @ S(.53, .49, .36), st); K.pic(('sf', mood, talk), lambda c: safeface(c, 256, 250, 1.52, mood, talk), M @ T(0, .497, .196) @ S(.60, .60, 1), 512, 512); [put('cyl', M @ T(-.27, y, .17) @ S(.03, .10, .03), GOLD) for y in (.62, .38)]
    for s, f in zip((1, -1), feet): put('cyl', M @ along((s * .12, .26, 0), (f[0], f[1] + .05, f[2]), .022), INK); put('soft', M @ T(f[0], f[1] + .03, f[2] + .04) @ S(.12, .06, .20), RED)
    for s, h in zip((1, -1), hands): e, b = ik((s * .27, .50, 0), h, .22, .22, (s, -.4, 0)); put('cyl', M @ along((s * .27, .50, 0), e, .020), INK); put('cyl', M @ along(e, b, .020), INK); put('ball2', M @ T(*b) @ S(.055), WHITE)
    if mega: megaphone(M @ T(hands[1][0], hands[1][1] + .03, hands[1][2]) @ RY(mega if mega is not True else .3))
def megaphone(M, s=1.0): M = M @ S(s); put('cone20', M @ T(0, .02, .20) @ RX(-math.pi / 2) @ S(.17, .42, .17), rgb('FF7A2F')); put('cyl20', M @ T(0, .02, .40) @ RX(math.pi / 2) @ S(.175, .03, .175), WHITE); put('cyl20', M @ T(0, .02, .418) @ RX(math.pi / 2) @ S(.13, .01, .13), INK); put('soft', M @ T(0, -.08, .08) @ S(.04, .16, .05), INK)
def blender(M, t=0.0, on=1.0, mouth=True):
    j = .008 * math.sin(t * 90) * on; M = M @ T(j, 0, 0); put('taper', M @ T(0, .11, 0) @ S(.30, .22, .28), RED); put('cyl', M @ T(0, .09, .135) @ RX(math.pi / 2) @ S(.045, .03, .045), WHITE); put('taper', M @ T(0, .42, 0) @ RX(math.pi) @ S(.32, .40, .32), rgb('BFE6F7'), .25); put('taper', M @ T(0, .36, 0) @ RX(math.pi) @ S(.29, .26, .29), rgb('F08AC0')); put('soft', M @ T(0, .635, 0) @ S(.30, .05, .30), INK)
    for s in (1, -1): put('ball', M @ T(s * .065, .47, .150) @ S(.042, .046, .03), (1, 1, 1)); put('ball', M @ T(s * .065, .47, .176) @ S(.018), INK); put('soft', M @ T(s * .065, .535, .165) @ RZ(s * .5) @ S(.10, .022, .03), INK)
    mouth and (put('soft', M @ T(0, .37, .150) @ S(.14, .07, .02), INK), [put('cone', M @ T(-.05 + .033 * i, .385, .164) @ RX(math.pi) @ S(.013, .034, .01), WHITE) for i in range(4)])
def shrimp(M, s=1.0): M = M @ S(s); c = rgb('FF9A7A'); [put('ball', M @ T(.10 * math.cos(a), .10 * math.sin(a), 0) @ S(.050 - .004 * i, .045 - .003 * i, .045 - .004 * i), mix(c, WHITE, .25 * (i % 2))) for i, a in enumerate(np.linspace(2.4, -1.6, 8))]; [put('soft', M @ T(-.02 + .03 * s_, -.13, 0) @ RZ(s_ * .5) @ S(.05, .07, .02), RED) for s_ in (1, -1)]
# ---------- the stadium (GG119) ----------
RICK = dict(skin='F0B48A', hair='D9B45A', top='E8772E', legs='3A4160', tie='27335C'); DALE = dict(skin='C98A5E', hair='3A2A22', top='2F6FC0', legs='3A4160', tie='EE3B3B', stache=True, wide=1.16)
def headset(H_): c = rgb('2A2A38'); [put('box', H_ @ T(.245 * math.cos(a), .02 + .275 * math.sin(a), -.02) @ RZ(a) @ S(.03, .085, .05), c) for a in np.linspace(.15, math.pi - .15, 10)]; [put('cyl20', H_ @ T(s * .235, -.01, -.01) @ RZ(math.pi / 2) @ S(.075, .06, .075), c) for s in (1, -1)]; put('cyl', H_ @ along((-.24, -.05, .02), (-.10, -.165, .235), .010), c); put('ball', H_ @ T(-.095, -.168, .24) @ S(.030), c)
def crowdpic(ph, n=22, rows=5, seed=3):
    """A stand full of people, drawn flat. ph 0 or 1: who is up, 2: nobody."""
    def d(c):
        r = np.random.default_rng(seed); c.set_source_rgb(*rgb('4A5470')); c.paint(); C_ = [rgb(x) for x in ('EE5A4A', 'FFC533', '4F9BE8', 'FBF7EE', '4DB356', 'F08AC0', 'F08A3C')]; K_ = [rgb(x) for x in ('F2B98C', '8A5638', 'E3A67A', 'F4C6A0', '6E4530')]
        for j in range(rows):
            c.set_source_rgb(*rgb('6A7490')); c.rectangle(0, 100 * j + 92, 1024, 8); c.fill()
            for i in range(n):
                x = (i + .5 * (j % 2) + .25) * 1024 / n; up = 16 * ((i * 7 + j * 3 + ph) % 2) * (ph < 2); y = 100 * j + 52 - up * .8; a = C_[r.integers(0, 7)]; k = K_[r.integers(0, 5)]; c.set_source_rgb(*a); c.rectangle(x - 13, y + 8, 26, 46); c.fill(); c.set_line_width(8)
                if up: [(c.move_to(x + s * 11, y + 16), c.line_to(x + s * 21, y - 18), c.stroke()) for s in (1, -1)]
                c.set_source_rgb(*k); c.arc(x, y, 12.5, 0, 7); c.fill(); c.set_source_rgb(*INK); [(c.arc(x + s * 4.5, y - 1, 1.9, 0, 7), c.fill()) for s in (1, -1)]; c.arc(x, y + 6, 3.4 if up else 1.6, 0, 7); c.fill()
    return d
def stand(M, t, w=26.0, h=9.0, rate=5.0, seed=3): ph = int(t * rate) % 2 if rate else 2; put('box', M @ T(0, .55, .10) @ S(w, 1.1, .2), rgb('2F6FC0')); K.pic(('crowd', ph, seed), crowdpic(ph, seed=seed), M @ T(0, 1.0, 0) @ RX(-.55) @ T(0, h / 2, 0) @ S(w, h, 1), 1024, 500, .55)
def cow(M, t=0.0, walk=None, mouth=0.0, eye=1.0):
    w, b, p = WHITE, INK, rgb('F5A3B5'); put('soft', M @ T(0, .86, -.10) @ S(.60, .62, 1.15), w); [put('soft', M @ T(x, y, z) @ S(sx, sy, sz), b) for x, y, z, sx, sy, sz in ((.20, 1.02, .10, .24, .34, .36), (-.22, .90, -.30, .20, .40, .40), (.05, 1.10, -.42, .34, .18, .30))]; put('ball', M @ T(0, .56, -.42) @ S(.14, .10, .14), p)
    for i, (s, z) in enumerate(((1, .32), (-1, .32), (1, -.52), (-1, -.52))): q = 0 if walk is None else math.sin(walk + (0 if i in (0, 3) else math.pi)); put('cyl', M @ along((s * .20, .62, z), (s * .20, .08, z + .16 * q), .075), w); put('cyl', M @ along((s * .20, .12, z + .15 * q), (s * .20, .0, z + .17 * q), .085), b)
    H_ = M @ T(0, 1.28, .62) @ RX(.06 * math.sin(t * 6)); put('soft', H_ @ S(.36, .42, .36), w); put('soft', H_ @ T(.11, .06, .02) @ S(.17, .30, .345), b); put('soft', H_ @ T(0, -.16, .17) @ S(.42, .24, .24), p); [put('ball', H_ @ T(s * .09, -.13, .29) @ S(.030, .036, .02), rgb('A8485A')) for s in (1, -1)]; put('soft', H_ @ T(.03 * math.sin(t * 9), -.225, .275) @ S(.20, .03 + .05 * mouth, .03), rgb('7A1F2B'))
    for s in (1, -1): E = H_ @ T(s * .105, .075, .175); put('ball', E @ S(.066, .072 * eye, .04), (1, 1, 1)); put('ball', E @ T(0, 0, .035) @ S(.028), INK); put('soft', H_ @ T(s * .27, .10, -.02) @ RZ(s * -.35) @ S(.22, .11, .06), b if s > 0 else w); put('cone', H_ @ T(s * .12, .27, 0) @ RZ(-s * .35) @ S(.04, .15, .04), rgb('F2E2B8'))
    put('cyl', M @ T(0, 1.06, .42) @ RX(1.1) @ S(.19, .06, .19), RED); put('taper', M @ T(0, .86, .56) @ S(.13, .15, .11), GOLD)
BANDC = rgb('C8283A')
def bandman(M, t, kind='tuba', skin='F0B48A', **k):
    """A marching band: red coat, tall hat. kind: tuba, drum, trumpet."""
    b = .06 * abs(math.sin(t * 9)); M = M @ T(0, b, 0); hd = dict(tuba=((.26, 1.05, .30), (-.20, .95, .32)), drum=((.24, .98 + .10 * math.sin(t * 18), .42), (-.24, .98 - .10 * math.sin(t * 18), .42)), trumpet=((.06, 1.42, .46), (-.06, 1.42, .40)))[kind]; H_ = person(M, t, **{**dict(skin=skin, hair='3A2A22', top='C8283A', legs='FBF7EE', stripe='FFC533', hands=hd, eye=1.1, brow=.2, feet=((.11, .16 * max(0, math.sin(t * 9)), .06), (-.11, .16 * max(0, -math.sin(t * 9)), .06)), mouth='open'), **k})
    put('cyl20', H_ @ T(0, .33, -.01) @ S(.19, .30, .19), BANDC); put('cyl20', H_ @ T(0, .19, -.01) @ S(.205, .05, .205), INK); put('soft', H_ @ T(0, .17, .19) @ S(.26, .03, .13), INK); put('cone', H_ @ T(0, .58, 0) @ S(.05, .22, .05), WHITE); put('ball', H_ @ T(0, .33, .19) @ S(.05, .05, .02), GOLD)
    if kind == 'tuba': put('cone20', M @ T(.30, 1.86, .02) @ RX(math.pi) @ S(.34, .52, .34), GOLD); put('cyl20', M @ T(.30, 2.115, .02) @ S(.33, .015, .33), rgb('8A6A1A')); put('cyl', M @ T(.30, 1.25, .10) @ S(.075, .80, .075), GOLD); ring(M @ T(.10, 1.0, .30), .20, .09, GOLD, 12)
    if kind == 'drum': put('cyl20', M @ T(0, .80, .42) @ S(.26, .26, .26), WHITE); [put('cyl20', M @ T(0, y, .42) @ S(.27, .04, .27), BANDC) for y in (.68, .93)]
    if kind == 'trumpet': put('cyl', M @ along((0, 1.44, .30), (0, 1.44, .78), .025), GOLD); put('cone20', M @ T(0, 1.44, .84) @ RX(-math.pi / 2) @ S(.12, .22, .12), GOLD)
def canoe(M, col=rgb('3F8A5A')): put('soft', M @ S(3.0, .30, .55), col); [put('taper', M @ T(s * 1.68, .0, 0) @ RZ(-s * math.pi / 2) @ S(.30, .50, .52), col) for s in (1, -1)]; put('box', M @ T(0, -.10, 0) @ S(3.1, .05, .57), rgb('F2D9A8'))
def foamfinger(M, col=RED): put('soft', M @ T(0, .10, 0) @ S(.26, .28, .09), col); put('soft', M @ T(.04, .38, 0) @ S(.10, .36, .08), col); put('soft', M @ T(-.15, .12, 0) @ RZ(.5) @ S(.08, .16, .08), col)
# ---------- the elevator (GG120) ----------
COPLOOK = dict(skin='EBB58E', hair='4A4038', top='B98F55', legs='4A4038', coat=True, stache=True, tie='5A2A2A'); BOSSY = dict(skin='F0B48A', hair='3A2A22', top='5A6480', legs='4A4E62', tie='EE3B3B'); OLDLADY = dict(skin='F4C6A0', hair='E4E6EE', top='D0609A', legs='7A4A8A', style='bun', skirt=True)
def fedora(H_, col=rgb('7A5A34'), s=1.0): H_ = H_ @ T(0, .15, -.01) @ RX(-.06) @ S(s); put('cyl20', H_ @ S(.36, .03, .36), col); put('taper', H_ @ T(0, .11, 0) @ S(.42, .22, .42), col); put('cyl20', H_ @ T(0, .035, 0) @ S(.222, .05, .222), INK)
def specs(H_): [ring(H_ @ T(s * .085, .015, .222), .062, .012, INK, 10) for s in (1, -1)]
def baby(M, t=0.0, mouth='flat', eye=1.0, brow=0.0, shades=False, hands=((.17, .30, .10), (-.17, .30, .10)), look_=(0, 0), yaw=0.0):
    """Sits or stands, about .75 high. A diaper, one curl, a face that has seen a lot."""
    sk = SKIN; put('ball2', M @ T(0, .16, 0) @ S(.17, .14, .15), WHITE); put('ball2', M @ T(0, .31, 0) @ S(.14, .15, .12), rgb('BFE0F7')); [(put('cyl', M @ along((s * .08, .12, .04), (s * .13, .05, .20), .05), sk), put('ball', M @ T(s * .13, .06, .23) @ S(.052, .06, .06), sk)) for s in (1, -1)]
    for s, h in zip((1, -1), hands): put('cyl', M @ along((s * .11, .38, .02), h, .038), rgb('BFE0F7')); put('ball', M @ T(*h) @ S(.045), sk)
    H_ = M @ T(0, .60, .02) @ RY(yaw) @ S(.92); put('ball2', H_ @ S(.215, .205, .20), sk); [put('ball', H_ @ T(s * .21, -.02, -.01) @ S(.035, .05, .04), sk) for s in (1, -1)]; put('ball', H_ @ T(0, -.045, .20) @ S(.03), mix(sk, RED, .2)); [put('rock', H_ @ T(.02 * i, .20 + .03 * i, .06 - .02 * i) @ S(.04), HAIR) for i in range(3)]
    q = (round(brow, 1), 0, round(eye, 1), round(look_[0], 1), round(look_[1], 1), mouth, False, False, False); K.pic(('baby',) + q, lambda c: face_you(c, *q), H_ @ S(.219, .209, .206), face=True)
    if shades: [put('soft', H_ @ T(s * .085, .02, .205) @ RY(s * .3) @ S(.145, .10, .03), INK) for s in (1, -1)]; put('box', H_ @ T(0, .045, .215) @ S(.10, .02, .02), INK)
    return H_
def pottedplant(M, t=0.0, eyes=True, droop=0.0):
    """It has eyes. droop 0..1."""
    put('taper', M @ T(0, .16, 0) @ RX(math.pi) @ S(.36, .32, .36), rgb('D8703A')); put('cyl20', M @ T(0, .31, 0) @ S(.19, .05, .19), rgb('B8562A')); g = rgb('3FA34D'); put('cyl', M @ T(0, .55, 0) @ S(.03, .50, .03), WOOD_D)
    for i in range(9): a = i * .7; h = .62 + .045 * i; r = lerp(.9, 2.3, droop) - .06 * i; put('soft', M @ T(0, h, 0) @ RY(a) @ RX(r) @ T(0, .22, 0) @ S(.13, .44, .02), mix(g, WHITE if i % 2 else INK, .10))
    if eyes: [(put('ball', M @ T(s * .075, .20, .165) @ S(.05, .055 if droop < .5 else .012, .03), (1, 1, 1)), put('ball', M @ T(s * .075, .20, .192) @ S(.018), INK) if droop < .5 else None) for s in (1, -1)]; put('soft', M @ T(0, .10, .165) @ S(.09, .02 if droop < .5 else .05, .02), INK)
# ---------- the wax museum (GG121) ----------
PIRATE = dict(skin='C98A5E', hair='241A1E', top='A82A34', legs='3A3040', style='long', stache=True, shoe='1D1B2A'); QUEEN = dict(skin='F4C6A0', hair='B8432E', top='6A3AB0', legs='6A3AB0', style='bun', skirt=True); CAVE = dict(skin='C98A5E', hair='3A2418', top='9A6234', legs='9A6234', style='curl', stache=True, coat=True, wide=1.12); ASTRO = dict(skin='8A5638', hair='1D1512', top='E8ECF4', legs='D4DAE6', shoe='8A93A8', wide=1.12); GUARD = dict(skin='EBB58E', hair='5A4038', top='3A5AA0', legs='27335C', hat='27335C', tie='1D1B2A', stache=True)
def pirate(M, t=0.0, patch=True, **k):
    H_ = person(M, t, **{**PIRATE, **k}); B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); put('cyl20', H_ @ T(0, .15, -.01) @ S(.30, .05, .27), INK); [put('soft', H_ @ T(s * .16, .22, .13) @ RY(s * .75) @ RX(-.25) @ S(.34, .19, .05), INK) for s in (1, -1)]; put('soft', H_ @ T(0, .22, -.22) @ S(.42, .19, .05), INK); put('ball', H_ @ T(0, .23, -.02) @ S(.20, .13, .19), INK); put('ball', H_ @ T(0, .20, .245) @ S(.05, .055, .02), WHITE); [put('ball', H_ @ T(s * .018, .205, .264) @ S(.012), INK) for s in (1, -1)]
    if patch: put('soft', H_ @ T(.088, .015, .212) @ RY(.35) @ S(.125, .115, .03), INK); put('soft', H_ @ T(-.02, .085, .205) @ RZ(.30) @ S(.34, .020, .03), INK)
    put('ball', H_ @ T(-.215, -.09, .02) @ S(.030), GOLD); put('soft', B @ T(0, .06, .185) @ S(.13, .10, .03), GOLD); put('soft', B @ T(0, .30, .150) @ RX(-.15) @ RZ(.55) @ S(.07, .46, .03), GOLD); return H_
def queen(M, t=0.0, **k): H_ = person(M, t, **{**QUEEN, **k}); put('cyl20', H_ @ T(0, .20, 0) @ S(.155, .07, .155), GOLD); [put('cone', H_ @ T(.145 * math.cos(a), .275, .145 * math.sin(a)) @ S(.035, .10, .035), GOLD) for a in np.arange(7) * .8976]; B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); [put('ball', B @ T(.12 * math.sin(a), .47, .12 * math.cos(a)) @ S(.045), WHITE) for a in np.arange(9) * .698]; return H_
def caveman(M, t=0.0, **k): H_ = person(M, t, **{**CAVE, **k}); h = rgb('3A2418'); [put('rock', H_ @ T(x, y, z) @ S(r), h) for x, y, z, r in ((0, -.20, .12, .10), (.10, -.16, .10, .08), (-.10, -.16, .10, .08), (0, -.29, .10, .07))]; return H_
def astronaut(M, t=0.0, **k):
    H_ = person(M, t, **{**ASTRO, **k}); w = rgb('E8ECF4'); B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); put('ball2', H_ @ T(0, .01, -.09) @ S(.30, .31, .24), w); ring(H_ @ T(0, .0, .10), .275, .06, w, 14); put('soft', B @ T(0, .26, -.20) @ S(.36, .50, .16), mix(w, INK, .12)); put('soft', B @ T(0, .26, .17) @ RX(-.13) @ S(.20, .14, .05), rgb('8A93A8')); [put('ball', B @ T(-.05 + .05 * i, .27, .20) @ S(.016), c) for i, c in enumerate((RED, GOLD, rgb('4DB356')))]; return H_
def ropepost(M): put('cyl20', M @ T(0, .02, 0) @ S(.13, .04, .13), GOLD); put('cyl', M @ T(0, .42, 0) @ S(.025, .80, .025), GOLD); put('ball', M @ T(0, .85, 0) @ S(.05), GOLD)
def rope(a, b, sag=.16, n=7): P = [tuple(lerp(a[i], b[i], k) - (sag * 4 * k * (1 - k) if i == 1 else 0) for i in range(3)) for k in np.linspace(0, 1, n)]; [put('cyl', along(p, q, .025), rgb('B8202C')) for p, q in zip(P, P[1:])]
def smartphone(M, key=None, draw=None): put('soft', M @ S(.17, .33, .025), INK); draw and K.pic(key, draw, M @ T(0, 0, .015) @ S(.155, .305, 1), 512, 1008, 1.0)
# ---------- GG11: a spider family (scale 1: the head is as big as Greg's; he stands .8 high and 1.3 wide). arms: where the two front legs go, in his own space ----------
FRANK = dict(col='6A4A78', cap='4A5A4A'); DONNA = dict(col='C0628E', curl=True, lips=True, stache=False, cap=None)
def spider(M, t=0.0, col='6A4A78', cap='4A5A4A', curl=False, lips=False, stache=True, eye=1.0, brow=0.0, look_=(0, 0), mouth=0.0, yaw=0.0, nod=0.0, tilt=0.0, walk=None, arms=None, spread=1.0, y=.56, legs=True, slippers=None, tie=False):
    c = rgb(col); d = mix(c, INK, .30); l = mix(c, WHITE, .14); b = .010 * math.sin(t * 4)
    put('ball2', M @ T(0, y + .10 + b, -.36) @ S(.30, .27, .33), c); [put('rock', M @ T(x, y + .10 + b + yy, -.36 + z) @ S(.075), l) for x, yy, z in ((0, .25, -.02), (.16, .20, -.08), (-.16, .20, -.08), (0, .20, -.20))]
    for s in (1, -1):
        for i, (a, r) in enumerate(((.55, .62), (.05, .72), (-.45, .72), (-1.0, .66))):
            up = 0 if walk is None else max(0, math.sin(walk + i * math.pi / 2 + (0 if s > 0 else math.pi))) * .12; sw = 0 if walk is None else .10 * math.cos(walk + i * math.pi / 2 + (0 if s > 0 else math.pi))
            p0 = (s * .16, y - .04 + b, -.02 - .07 * i); f = (s * r * spread * math.cos(a), up, .02 - .07 * i + r * .75 * math.sin(a) + sw)
            if i == 0 and arms is not None and arms[0 if s > 0 else 1] is not None: f = arms[0 if s > 0 else 1]; k = tuple((q + w) / 2 + e for q, w, e in zip(p0, f, (s * .16, -.02, .02)))
            elif not legs: continue
            else: k = (s * (.16 + r * spread * .58 * math.cos(a)), y + .26 + up * .5, (p0[2] + f[2]) / 2 + .10 * math.sin(a))
            put('cyl', M @ along(p0, k, .042, .034), d); put('ball', M @ T(*k) @ S(.045), l); put('cyl', M @ along(k, f, .034, .022), d); put('ball', M @ T(*f) @ S(.042), l if not slippers else rgb(slippers))
            if slippers and f[1] < .2: put('soft', M @ T(f[0], f[1] + .02, f[2] + .03) @ S(.10, .06, .15), rgb(slippers))
    H_ = M @ T(0, y + .03 + b, .10) @ RY(yaw) @ RX(nod) @ RZ(tilt); put('ball2', H_ @ S(.245, .225, .215), c)
    for s in (1, -1):
        E = H_ @ T(s * .092, .055, .170); put('ball2', E @ S(.088, .092 * max(.10, min(1.2, eye)), .060), (1, 1, 1)); put('ball', E @ T(look_[0] * .030, look_[1] * .030 * min(1, eye), .046) @ S(.034 if eye < 1.2 else .024, (.038 if eye < 1.2 else .026) * max(.2, min(1, eye)), .022), INK)
        if eye < .85: put('soft', E @ T(0, .092 - .080 * (1 - eye), .012) @ S(.196, .10 * (1.15 - eye) + .02, .110), mix(c, INK, .12))
        put('soft', E @ T(0, .118, .012) @ RZ(-s * brow * .5) @ S(.150, .034, .040), d)
        for x, yy, r in ((.185, .115, .034), (.135, .175, .026)): Q = H_ @ T(s * x, yy, .125); put('ball', Q @ S(r, r * max(.2, min(1, eye)), r), (1, 1, 1)); put('ball', Q @ T(0, 0, r * .8) @ S(r * .45), INK)
        if lips: [put('box', E @ T(s * (.03 + .035 * i), .100 + .012 * (2 - i), .030) @ RZ(-s * (.25 + .3 * i)) @ S(.012, .060, .012), INK) for i in range(3)]
        put('cone', H_ @ T(s * .045, -.150 - .05 * mouth, .185) @ RX(math.pi) @ S(.017, .045, .017), WHITE)
    mw = .13 if not lips else .15; put('soft', H_ @ T(0, -.112 - .03 * mouth, .190) @ S(mw, .026 + .100 * mouth, .045), rgb('7A1F2B') if mouth > .1 else INK)
    if lips: [put('soft', H_ @ T(0, -.112 - .03 * mouth + s * (.022 + .052 * mouth), .200) @ S(mw + .03, .030, .045), RED) for s in (1, -1)]
    if stache: [put('soft', H_ @ T(s * .060, -.062, .215) @ RZ(-s * .28) @ S(.130, .050, .045), INK) for s in (1, -1)]
    if cap: q = rgb(cap); put('cyl20', H_ @ T(0, .205, -.01) @ RX(-.10) @ S(.200, .075, .185), q); put('soft', H_ @ T(0, .190, .175) @ RX(.12) @ S(.27, .028, .17), mix(q, INK, .2)); put('ball', H_ @ T(0, .250, -.01) @ S(.025), q)
    if curl: [put('cyl', H_ @ T(x, yy, z) @ RZ(math.pi / 2) @ S(.050, .115, .050), rgb('FFB3D0')) for x, yy, z in ((0, .235, .05), (.125, .205, .02), (-.125, .205, .02), (0, .22, -.09), (.13, .19, -.10), (-.13, .19, -.10))]
    if tie: put('taper', M @ T(0, y - .16, .255) @ RX(math.pi) @ S(.075, .20, .025), RED)
    return H_
def ling(M, t=0.0, i=0, far=False, wave=0.0, mouth=False):
    """One of the four hundred. Stands .20 high."""
    c = [rgb(q) for q in ('8A5AA0', 'C0628E', '6A8AC8', '9A6A58', '7AA868')][i % 5]; b = .03 * abs(math.sin(t * 9 + i * 1.7)); B = M @ T(0, .11 + b, 0); put('ball', B @ S(.085, .080, .080), c); d = mix(c, INK, .35)
    [put('box', B @ T(s * .10, -.045 + (wave * (.13 + .03 * math.sin(t * 14 + i)) if j == 0 else 0), .05 - .05 * j) @ RZ(s * (-.8 if not (wave and j == 0) else .9)) @ S(.018, .13, .018), d) for s in (1, -1) for j in range(2 if far else 3)]
    [put('ball', B @ T(s * .034, .025, .070) @ S(.032), (1, 1, 1)) for s in (1, -1)]; [put('rock', B @ T(s * .034, .025, .098) @ S(.014), INK) for s in (1, -1)]
    if not far: put('soft', B @ T(0, .01, -.09) @ S(.10, .11, .05), [RED, rgb('2F7FD8'), GOLD][i % 3]); mouth and put('soft', B @ T(0, -.032, .078) @ S(.040, .030, .02), rgb('7A1F2B'))
EXTERM = dict(skin='D9A074', hair='3A2A22', top='5A8A4A', legs='5A8A4A', stache=True, wide=1.2, hat='5A8A4A')
def exterm(M, t=0.0, **k):
    H_ = person(M, t, **{**EXTERM, **k}); put('cyl20', M @ T(0, 1.18, -.26) @ S(.15, .52, .15), rgb('E8B23A')); put('cyl20', M @ T(0, 1.20, -.26) @ S(.155, .10, .155), INK); put('ball', M @ T(0, 1.46, -.26) @ S(.10), rgb('C9D0DE')); return H_
def showercap(H_, c=rgb('8FD0F0')): put('ball2', H_ @ T(0, .21, -.05) @ RX(-.18) @ S(.285, .19, .270), c); [put('ball', H_ @ T(.27 * math.cos(a), .17 + .04 * math.sin(a), -.05 + .262 * math.sin(a)) @ S(.04), WHITE) for a in np.arange(14) * math.pi / 7]
# ---------- GG09: the store ----------
KYLE = dict(skin='F0C09A', hair='D98A3A', top='D8362F', legs='3A4160', style='long')
def vestcap(H_, c=rgb('D8362F')): put('ball2', H_ @ T(0, .20, -.02) @ S(.250, .165, .240), c); put('cyl20', H_ @ T(0, .19, 0) @ S(.225, .09, .215), c); put('soft', H_ @ T(0, .165, .23) @ RX(.15) @ S(.28, .03, .20), mix(c, INK, .2)); put('soft', H_ @ T(0, .205, .215) @ S(.11, .07, .02), WHITE)
def nametag(M, s, y=1.10, x=.10, z=.165): put('soft', M @ T(x, y, z) @ S(.17, .075, .02), WHITE); K.pic(('ntag', s), lambda c: ctext(c, s, 128, 44, 46, INK), M @ T(x, y, z + .014) @ S(.16, .062, 1), 256, 64)
def banana(M, s=1.0): M = M @ S(s); y = rgb('FFD83A'); P = [(-.13, .055, 0), (-.07, .005, 0), (0, -.015, 0), (.07, .005, 0), (.13, .055, 0)]; [put('cyl6', M @ along(a, b, .034, .034), y) for a, b in zip(P, P[1:])]; [put('ball', M @ T(*p) @ S(.034), y) for p in P[1:4]]; put('cyl6', M @ along((.13, .055, 0), (.155, .095, 0), .014), WOOD_D); put('ball', M @ T(-.135, .060, 0) @ S(.020), WOOD_D)
def scface(c, mood='flat', lines=(), col='1F5FBF', talk=0, look_=0.0):
    """The screen of the self-checkout, 640 x 800: two square eyes, a mouth, and up to two lines of text."""
    c.set_source_rgb(*rgb(col)); c.paint(); c.set_source_rgb(1, 1, 1); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for s in (-1, 1):
        x = 320 + s * 130; h = dict(flat=46, angry=80, wide=100, smug=40)[mood]; c.rectangle(x - 62, 250 - h, 124, 2 * h); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(x + look_ * 34, 250 + (10 if mood == 'smug' else 0), 30, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood in ('angry', 'smug'): c.set_source_rgb(*rgb(col)); c.move_to(x - 90, 250 - h - (40 if s < 0 else -40) * (mood == 'angry') - 2); c.line_to(x + 90, 250 - h + (40 if s < 0 else -40) * (mood == 'angry') - 2); c.line_to(x + 90, 60); c.line_to(x - 90, 60); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(26); c.move_to(x - 74, 250 - h - (34 if s < 0 else -34) * (mood == 'angry')); c.line_to(x + 74, 250 - h + (34 if s < 0 else -34) * (mood == 'angry')); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(22)
    if talk: c.rectangle(230, 410, 180, 40 + 60 * talk); c.fill(); c.set_source_rgb(*rgb('7A1F2B')); c.rectangle(246, 424, 148, 12 + 60 * talk); c.fill()
    elif mood == 'smug': c.move_to(230, 430); c.curve_to(290, 480, 370, 470, 410, 410); c.stroke()
    else: c.move_to(236, 440); c.line_to(404, 440); c.stroke()
    for i, s in enumerate(lines): ctext(c, s, 320, 630 + 120 * i, min(130, 1040 / max(4, len(s))), GOLD if i else WHITE)
def checkout(M, mood='flat', lines=(), col='1F5FBF', talk=0, look_=0.0, lit=0.0, key=None):
    """Self-checkout, the front looks to +z. The tower with the screen on the left, the scanner in the middle, the scale (bagging area) on the right, .92 high."""
    g = rgb('D5DAE4'); put('soft', M @ T(0, .42, 0) @ S(1.45, .84, .62), g); put('box', M @ T(0, .16, .315) @ S(1.40, .20, .01), RED); put('soft', M @ T(-.03, .865, 0) @ S(.44, .05, .50), rgb('4A5062')); put('box', M @ T(-.03, .893, 0) @ S(.30, .01, .32), rgb('FF5A4A') if lit else rgb('241A1E'), lit)
    put('soft', M @ T(.46, .890, 0) @ S(.46, .06, .54), rgb('9AA3B5')); put('box', M @ T(.46, .923, 0) @ S(.40, .01, .46), rgb('C9D0DE'))
    B = M @ T(-.47, 1.36, 0); put('soft', B @ T(0, -.30, -.02) @ S(.26, .60, .16), rgb('8A93A8')); put('soft', B @ T(0, .14, 0) @ S(.56, .70, .12), INK); q = (mood, tuple(lines), col, round(talk * 2) / 2, round(look_, 1)); K.pic(('scf',) + q, lambda c: scface(c, *q), B @ T(0, .14, .065) @ S(.50, .625, 1), 640, 800, .75)
    put('cyl', B @ T(0, .60, 0) @ S(.02, .26, .02), INK); put('cyl20', B @ T(0, .74, 0) @ S(.055, .12, .055), rgb('FF4A3A') if mood in ('angry', 'wide') else rgb('6BE08A'), .9)
def cart(M):
    """A shopping cart that rolls to +z; the basket is .55 to 1.0 high."""
    g = rgb('A9B4C8'); L_ = lambda a, b, r=.012, c=g: put('cyl6', M @ along(a, b, r), c)
    for y, w, z0, z1 in ((.50, .26, -.34, .40), (.74, .29, -.37, .46), (.98, .32, -.40, .52)): [L_((s * w, y, z0), (s * w, y, z1)) for s in (1, -1)]; L_((-w, y, z1), (w, y, z1)); L_((-w, y, z0), (w, y, z0))
    [L_((s * .26, .50, z), (s * .32, .98, z * 1.25)) for s in (1, -1) for z in (-.32, -.14, .04, .22, .40)]; [L_((x, .50, .40), (x * 1.23, .98, .52)) for x in (-.13, 0, .13)]; [L_((x, .50, -.34), (x, .50, .40)) for x in (-.13, 0, .13)]
    L_((-.34, 1.06, -.50), (.34, 1.06, -.50), .028, RED); [L_((s * .32, .98, -.40), (s * .32, 1.06, -.50)) for s in (1, -1)]; [L_((s * .25, .50, z), (s * .25, .10, z)) for s in (1, -1) for z in (-.32, .36)]; [put('cyl', M @ T(s * .25, .07, z) @ RZ(math.pi / 2) @ S(.07, .04, .07), INK) for s in (1, -1) for z in (-.32, .36)]
def goods(x0, x1, z, rows=4, seed=1, y0=.10, dy=.62, face=1):
    """A store shelf full of boxes and cans, looks to +z (face 1)."""
    r = np.random.default_rng(seed); w = x1 - x0; m = (x0 + x1) / 2; put('box', T(m, y0 + dy * rows / 2, z - face * .24) @ S(w, dy * rows + .2, .05), rgb('E8E2D4')); P = ('EE3B3B', 'FFC533', '4F9BE8', '6BC84F', 'F08AC0', 'FF8A3A', '8A5AC0', 'FBF7EE')
    for j in range(rows):
        put('box', T(m, y0 + dy * j, z) @ S(w, .05, .46), WHITE); put('box', T(m, y0 + dy * j, z + face * .235) @ S(w, .06, .01), RED); x = x0 + .06; q = int(r.integers(0, 8))
        while x < x1 - .12:
            k = r.integers(0, 3); bw = (.20, .14, .26)[k]; bh = (.42, .24, .30)[k]; c = rgb(P[q % 8]); n = int(r.integers(2, 4)); q += 1
            for i in range(n):
                if x > x1 - .12: break
                Q = T(x + bw / 2, y0 + dy * j + .025 + bh / 2, z + face * .04); put('cyl' if k == 1 else 'soft', Q @ (S(bw * .46, bh, bw * .46) if k == 1 else S(bw * .92, bh, .20)), c); put('box' if k != 1 else 'cyl', Q @ (T(0, .02, face * .101) @ S(bw * .6, bh * .4, .006) if k != 1 else S(bw * .47, bh * .4, bw * .47)), mix(c, WHITE, .65)); x += bw
# ---------- GG10: Dennis (as many as you like) and the phone menu that never listens ----------
DENNIS = dict(skin='EFBE94', hair='8A5A34', top='E0A52E', legs='5A4632', shoe='3A2A22', stache=True, mouth='smile', eye=1.05)
def dennis(M, t=0.0, gold=False, tag=True, vest=True, **k):
    """A mild man with a parting, a mustache, a mustard sweater and a red bow tie. gold: Dennis Premium, with a sleep mask."""
    H_ = person(M, t, **{**DENNIS, **(dict(top='FFD23F', legs='F2B21E', shoe='FFE98A') if gold else {}), **k}); h = rgb('8A5A34'); put('soft', H_ @ T(.05, .235, .06) @ RZ(-.16) @ S(.36, .07, .28), h); put('soft', H_ @ T(-.12, .215, .06) @ RZ(.40) @ S(.16, .06, .26), h)
    B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); vest and bow(B @ T(0, .455, .150) @ S(1.25), RED if not gold else WHITE); tag and nametag(B @ T(0, -.80, 0), 'DENNIS', 1.08, -.095, .172)
    if gold: put('soft', H_ @ T(0, .035, .200) @ S(.40, .12, .07), rgb('6A3AB0')); [K.pic('lash', lambda c: (c.set_source_rgb(*WHITE), c.set_line_width(16), c.set_line_cap(cairo.LINE_CAP_ROUND), c.arc(64, 30, 40, .25, math.pi - .25), c.stroke()), H_ @ T(s * .085, .035, .238) @ S(.11), 128, 128) for s in (1, -1)]
    return H_
def robedennis(M, t=0.0, **k):
    """Dennis in Greg's robe, socks and slides."""
    old = C.head_you
    def h(Hd, brow=0, by=0, eye=1, look_=(0, 0), mouth='flat', *a, **q): folkhead(Hd, rgb(DENNIS['skin']), rgb(DENNIS['hair']), 'short', True, None, brow, by, eye, look_, mouth, t=t); c = rgb(DENNIS['hair']); put('soft', Hd @ T(.05, .235, .06) @ RZ(-.16) @ S(.36, .07, .28), c); put('soft', Hd @ T(-.12, .215, .06) @ RZ(.40) @ S(.16, .06, .26), c)
    C.head_you = h
    try: return you(M, t, **k)
    finally: C.head_you = old
def phoneface(c, mood='happy', lines=(), talk=0, col='7A4AE0', hold=0):
    """The phone menu, 640 x 1100: two eyes, a mouth, two lines of text in the upper two thirds."""
    c.set_source_rgb(*rgb(col)); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(1, 1, 1); c.rectangle(250, 34, 140, 26); c.fill()
    for s in (-1, 1):
        x = 320 + s * 120; c.set_source_rgb(1, 1, 1); c.set_line_width(34)
        if mood == 'happy': c.arc(x, 270, 58, math.pi * 1.08, math.pi * 1.92); c.stroke()
        elif mood == 'hold': [(c.arc(x + 46 * math.cos(a), 240 + 46 * math.sin(a), 6 + 12 * ((i + hold) % 8) / 8, 0, 7), c.fill()) for i, a in enumerate(np.arange(8) * math.pi / 4)]
        else: c.arc(x, 240, 62, 0, 7); c.fill(); c.arc(x + 16, 250, 26, 0, 7); c.set_source_rgb(*INK); c.fill(); c.set_source_rgb(*rgb(col)); c.rectangle(x - 80, 160, 160, 66); c.fill()
        c.arc(320 + s * 200, 352, 34, 0, 7); c.set_source_rgb(*rgb('FF8AC8')); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(24)
    if talk > .3: c.move_to(220, 380); c.curve_to(240, 380 + 170 * talk, 400, 380 + 170 * talk, 420, 380); c.close_path(); c.set_source_rgb(*rgb('4A101C')); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()
    elif mood == 'smug': c.move_to(230, 420); c.curve_to(300, 460, 390, 440, 430, 370); c.stroke()
    else: c.move_to(220, 385); c.curve_to(260, 450, 380, 450, 420, 385); c.stroke()
    for i, s in enumerate(lines): ctext(c, s, 320, 680 + 135 * i, min(140, 930 / max(4, len(s))), GOLD if i else WHITE)
def bigphone(M, mood='happy', lines=(), talk=0, col='7A4AE0', hold=0, e=.8): q = (mood, tuple(lines), round(talk * 3) / 3, col, hold); put('soft', M @ S(.72, 1.22, .08), INK); K.pic(('bph',) + q, lambda c: phoneface(c, *q), M @ T(0, 0, .046) @ S(.66, 1.13, 1), 640, 1100, e)
# ---------- GG13: a news studio, a bus, a volcano and a planet that yawn ----------
CHUCK = dict(skin='E3A67A', hair='2A1E1A', top='2A3F7A', legs='27335C', tie='EE3B3B', style='short', wide=1.08); CAROL = dict(skin='C98A5E', hair='3A2418', top='D0408A', legs='4A3A6A', style='long'); PROF = dict(skin='F0B48A', hair='E4E6EE', top='F4F6FA', legs='6A7080', style='curl', stache=True, coat=True, tie='4F9BE8')
def mic(M, col='D8362F'): put('cyl', M @ T(0, -.08, 0) @ S(.022, .20, .022), INK); put('soft', M @ T(0, .0, 0) @ S(.085, .075, .085), rgb(col)); put('ball', M @ T(0, .08, 0) @ S(.050, .058, .050), rgb('4A5062'))
def thingface(M, eye=1.0, mouth='flat', skin='4F8FE8', brow='1D1B2A', w=.8, h=.85, yaw_=0, flat=True, look_=(0, 0), lift=0, tilt=0):
    """A face for anything: a bus, a planet, a mountain."""
    q = (tilt, lift, round(eye, 1), round(look_[0], 1), round(look_[1], 1), mouth, False, False, False); a, b = C.HAIR, C.SKIN; C.HAIR, C.SKIN = rgb(brow), rgb(skin); K.pic(('tf', skin, brow) + q, lambda c: face_you(c, *q), M @ S(w, h, 1 if flat else w), 512, 512, .25, face=not flat); C.HAIR, C.SKIN = a, b
def volcano(M, t=0.0, eye=1.0, mouth='flat', hot=1.0, cap=False):
    b = rgb('8A5A4A'); put('taper', M @ T(0, 1.0, 0) @ S(3.2, 2.0, 3.2), b); put('taper', M @ T(0, 2.3, 0) @ S(1.72, .9, 1.72), mix(b, INK, .12)); put('cyl20', M @ T(0, 2.76, 0) @ S(.50, .06, .50), mix(rgb('5A3A3A'), rgb('FF6A2A'), hot), hot)
    [put('cyl', M @ along((x, 2.72, .46), (x * 1.6, y, 1.0), .07), mix(rgb('5A3A3A'), rgb('FF7A2A'), hot), hot * .9) for x, y in ((-.34, 1.7), (.10, 2.1), (.38, 1.8))]
    if hot > .3: [put('ball', M @ T(.3 * math.sin(i * 5), 2.8 + 1.1 * ((t * 1.3 + i / 9) % 1), .2 * math.cos(i * 3)) @ S(.09 * (1 - ((t * 1.3 + i / 9) % 1)) + .02), rgb('FFB03A'), 1) for i in range(9)]
    thingface(M @ T(0, 1.34, 1.50) @ RX(-.26), eye, mouth, '8A5A4A', '4A2A22', 2.1, 2.0)
    if cap: nightcap(M @ T(0, 2.72, 0) @ S(2.6))
def nightcap(M): r = rgb('D8362F'); put('cyl20', M @ T(0, .02, 0) @ S(.24, .07, .24), WHITE); put('cone20', M @ T(.04, .22, 0) @ RZ(-.22) @ S(.21, .40, .21), r); put('cone', M @ along((.10, .38, 0), (.30, .26, 0), .07), r); put('ball', M @ T(.32, .20, 0) @ S(.065), WHITE)
def globe(M, t=0.0, eye=0.0, mouth='flat'):
    put('ball2', M @ S(1.0), rgb('4F9BE8')); r = np.random.default_rng(11)
    for a, b, q in ((.95, .55, .34), (-1.0, .42, .36), (-.9, -.55, .28), (1.05, -.35, .30), (0, 1.15, .32), (.25, -1.2, .30), (-.5, .95, .22), (.62, -.95, .22)): put('rock', M @ T(.90 * math.sin(a) * math.cos(b), .90 * math.sin(b), .90 * math.cos(a) * math.cos(b)) @ S(q, q * .9, q * .5), rgb('6BC84F'))
    thingface(M @ S(1.02), eye, mouth, '4F9BE8', '27335C', 1.0, 1.0, flat=False); nightcap(M @ T(.12, .90, 0) @ RZ(-.12) @ S(2.0))
def citybus(M, t=0.0, eye=1.0, yawn=0.0, sign_='5 DOWNTOWN', side=True):
    """The front looks to +z: headlights, a windshield and a grille that can yawn. 2.3 wide, 2.9 high."""
    c = rgb('F2B21E'); put('soft', M @ T(0, 1.55, -2.6) @ S(2.3, 2.6, 5.4), c); put('soft', M @ T(0, 2.98, -2.6) @ S(2.1, .24, 5.1), WHITE); put('box', M @ T(0, 2.62, .11) @ S(1.7, .32, .04), INK); K.pic(('bsg', sign_), lambda c: ctext(c, sign_, 400, 108, 100, rgb('FFB03A')), M @ T(0, 2.62, .135) @ S(1.66, .30, 1), 800, 145, 1.0)
    put('box', M @ T(0, 1.98, .11) @ S(1.95, .84, .04), rgb('27405A')); put('box', M @ T(0, 1.98, .125) @ S(.05, .84, .03), c); [put('soft', M @ T(s * 1.30, 2.0, .16) @ S(.16, .42, .10), INK) for s in (1, -1)]
    for s in (1, -1):
        e = M @ T(s * .70, 1.18, .12); put('cyl20', e @ RX(math.pi / 2) @ S(.27, .10, .27), WHITE, .5); put('ball', e @ T(0, -.02, .06) @ S(.10, .10, .03), INK); (put('cyl20', e @ RX(math.pi / 2) @ S(.285, .20, .285), mix(c, INK, .14)), put('box', e @ T(0, -.02, .11) @ S(.40, .035, .01), INK)) if eye < .3 else eye < .95 and put('box', e @ T(0, .27 - .27 * (1 - eye), .075) @ S(.54, .54 * (1 - eye) + .02, .05), mix(c, INK, .14)); put('cyl20', M @ T(s * .95, .36, -.9) @ RZ(math.pi / 2) @ S(.40, .34, .40), INK)
    h = .10 + .62 * yawn; put('soft', M @ T(0, .30, .10) @ S(2.34, .26, .14), rgb('6A7080')); put('soft', M @ T(0, .86, .115) @ S(.56 + .12 * yawn, h, .05), rgb('4A101C')); yawn > .3 and (put('soft', M @ T(0, .86 - h * .28, .14) @ S(.40, h * .30, .04), rgb('F0708A')), put('box', M @ T(0, .86 + h * .40, .145) @ S(.44, h * .14, .03), WHITE))
    if side: [(put('box', M @ T(s * 1.155, 1.95, -1.0 - 1.0 * i) @ S(.02, .74, .82), rgb('8FD0F0'), .4)) for s in (1, -1) for i in range(4)]
