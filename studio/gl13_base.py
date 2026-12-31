"""GL13, "The Lamp": the timeline, the frog, Walter, Judy, Sal, the professor, and the places. z > 0 is where the camera usually stands."""
from gl_set import *
from script_gl13 import LINES
GAP = dict(a1=.42, a2=1.05, a2d=.35, a3=.55, a4=.45, a5=.55, a6=.45, a7=1.20, a8=.75, a9=.70, w1=.25, a10=.22, w1b=.06, a11=.35, a12=.50, a13=.20, b1=.85, b2=.55, b3=.55, b4=.45, b5=.30, b6=.45, w2=.45, w3=1.05, b7=.50, w4=.45, b8=.45, b9=.85, c1=.85, c1d=.40, c2=.60, c3=.55, c4=.60, c5=.55, s1=.35, c6=.35, c6d=.45, s2=.50, c7=.25, s3=.45, c8=.25, w5=.40, s4=.50, c9=.35, c10=.90, d1=.55, d1d=.30, d2=.55, d3=.45, p1=.55, d4=.22, p2=.40, d5=.30, p3=.70, d6=.50, d6d=.55, p4=.60, e1=.45, e2=.70, s5=.50, e3=.75, e4=.45, f1=.80, x1=.45, f2=.30, x2=.40, f3=.35, x3=.45, f4=.25, f5=.45, x4=.50, f6=.40, f6b=.25, x5=.45, f7=.35, g1=1.25, g2=.60, w6=.45, g3=.35, w7=.65, g4=.65, w8=.55, g5=.65, w9=.60, g6=.55, w10=.55, g7=.30, w11=.45, g8=.50, g9=.75, j1=.45, w12=.40, j2=.35, w13=.45, j3=.75, w14=.85, j4=.35, w15=.25, g10=.35, g11=.55, g12=.75, h1=.85, h2=.30, h3=.45, h4=.50, h5=.25, p5=.45, h6=.45, h7=.35, p6=1.10, h8=.40, i1=.80, i2=.45, w16=.35, i3=.55, i4=.45, i5=1.15)
HOLD = dict(b9=.2, c1d=.2, e4=.2, g12=.35, h8=.3, i5=1.7, j3=.1, w14=.5)
TOTAL = setup('gl13', LINES, GAP, HOLD)
# ---------- when the frog croaks (picture and sound use the same list) ----------
CRK = [A('a1', end=True) + .18, A('a6', end=True) + .22, A('w2', end=True) + .28, A('c9', 'screaming') + .55, A('c9', 'screaming') + .95, A('c9', 'screaming') + 1.30, A('d3', 'listens') + .45, A('f7', 'frog') + .45, A('g1', 'lamp') + .55, A('i5', end=True) + .75]
def crk(t): return max([math.sin(math.pi * clamp((t - a) / .42)) ** .6 * (.75 + .25 * abs(math.sin((t - a) * 60))) for a in CRK if a <= t < a + .42] or [0.0])
# ---------- light ----------
DAYL = dict(IN, sun=(.30, .62, .85), sunc=(.70, .60, .44), ambs=(.60, .57, .60), ambg=(.42, .38, .40)); LATE = dict(sun=(-.60, .42, .60), sunc=(1.0, .72, .44), ambs=(.52, .50, .60), ambg=(.38, .32, .34), low=rgb('FFDDB0'), high=rgb('7FA8E0'), fogd=.004)
NITE = dict(sun=(-.40, .62, .75), sunc=(.36, .40, .60), ambs=(.33, .37, .56), ambg=(.22, .22, .36), low=rgb('2B3C78'), high=rgb('0D1438'), fogd=0); PAWNL = dict(IN, sunc=(.52, .44, .34), ambs=(.50, .47, .50), ambg=(.36, .32, .34)); STEPL = dict(sun=(-.5, .5, .75), sunc=(.55, .42, .40), ambs=(.42, .42, .58), ambg=(.30, .27, .36), low=rgb('F0A880'), high=rgb('4A4E8C'), fogd=.004)
AUCL = dict(sun=(.15, .75, .85), sunc=(.55, .46, .36), ambs=(.50, .44, .48), ambg=(.34, .28, .32), low=rgb('5A2A3A'), high=rgb('2A1424'), fogd=0); MUSL = dict(COOL, sunc=(.44, .43, .42), ambs=(.62, .63, .68)); PAST = dict(IN, sun=(-.4, .55, .8), sunc=(.72, .58, .38), ambs=(.60, .54, .48), ambg=(.44, .38, .34))
def lampl(L_, p, c=(.85, .65, .35), r=4.0): return dict(L_, lampp=p, lampc=c, lampr=r)
# ---------- the lamp ----------
GRN, GRN_D, GRN_L, CRM = rgb('5FA83A'), rgb('3F7A2A'), rgb('9BCB5A'), rgb('F2E8B8')
def stk(M, s=1.0, two=0, e=.1):
    """The sticker, in Greg's handwriting. M looks to +z."""
    def d(c):
        c.set_source_rgb(*rgb('FFD83A')); c.arc(128, 128, 122, 0, 7); c.fill(); c.set_source_rgb(*rgb('B8860A')); c.arc(128, 128, 118, 0, 7); c.set_line_width(5); c.stroke()
        c.save(); c.translate(128, 128); c.rotate(-.10); ctext(c, 'TWO' if two else 'ONE', -6, 2, 112, RED, 'Gochi Hand'); c.rotate(.16); ctext(c, 'DOLLARS' if two else 'DOLLAR', 4, 74, 60 if two else 72, RED, 'Gochi Hand'); c.restore()
    K.pic(('stk', two), d, M @ S(.16 * s, .16 * s, 1), 256, 256, e)
def frog(M, t=0.0, on=0, s=1.0, k=None, stick=1, brk=0):
    """The ugliest lamp in the world. k: how far the throat is blown up. The sticker is underneath."""
    k = crk(t) if k is None else k; M = M @ S(s) @ S(1 + .03 * k, 1 + .05 * k, 1 + .03 * k); put('cyl20', M @ T(0, .03, 0) @ S(.18, .06, .18), rgb('8A5A2E')); put('cyl20', M @ T(0, .065, 0) @ S(.155, .02, .155), GOLD)
    if stick: stk(M @ T(0, -.004, 0) @ RX(math.pi / 2), 1.6, 0, .45)
    for q in (1, -1): put('ball', M @ T(q * .135, .135, .02) @ S(.085, .075, .12), GRN_D); put('soft', M @ T(q * .125, .085, .15) @ RY(q * .3) @ S(.09, .03, .13), GRN_L)
    put('ball2', M @ T(0, .235, 0) @ S(.150, .175, .130), GRN); put('ball2', M @ T(0, .215, .045) @ S(.115, .135, .100), CRM); put('ball2', M @ T(0, .325, .075) @ S(.085 + .10 * k, .060 + .075 * k, .065 + .085 * k), mix(GRN_L, CRM, .5 * k + .1)); put('ball2', M @ T(0, .395, 0) @ S(.175, .100, .135), GRN)
    put('soft', M @ T(0, .378 - .012 * k, .122) @ S(.215, .014 + .075 * k, .035), rgb('6A1A2A')); [put('soft', M @ T(q * .118, .386, .112) @ RZ(q * .7) @ S(.05, .014, .03), GRN_D) for q in (1, -1)]
    for q, (lx, ly) in ((-1, (0, 0)), (1, (.030, .030))):      # one looks at you, the other one for help
        put('ball2', M @ T(q * .092, .482, .0) @ S(.068), GRN); put('ball2', M @ T(q * .092, .487, .026) @ S(.056), WHITE); put('ball', M @ T(q * .092 + lx, .487 + ly, .070 - abs(lx) * .5) @ S(.024), INK)
    B_ = M @ T(-.075, .215, .165) @ RZ(-.72); put('cyl20', B_ @ RX(math.pi / 2) @ S(.088, .035, .088), CRM); ring(B_ @ T(0, 0, .012), .086, .016, GOLD, 14); put('soft', B_ @ T(0, .20, 0) @ S(.028, .30, .022), WOOD); put('soft', B_ @ T(0, .365, 0) @ S(.050, .065, .024), WOOD_D); [put('box', B_ @ T(x, .12, .020) @ S(.003, .42, .003), WHITE) for x in (-.008, .008)]
    put('cyl', M @ along((-.135, .29, .03), (-.17, .20, .15), .026), GRN); put('cyl', M @ along((-.17, .20, .15), (-.09, .20, .20), .024), GRN); put('ball', M @ T(-.085, .20, .20) @ S(.034), GRN_L); put('cyl', M @ along((.135, .29, .03), (.19, .27, .14), .026), GRN); put('cyl', M @ along((.19, .27, .14), (.065, .335, .18), .024), GRN); put('ball', M @ T(.062, .337, .180) @ S(.032), GRN_L)
    if brk: return
    put('cyl', M @ T(0, .53, -.01) @ S(.016, .18, .016), GOLD); H_ = M @ T(0, .705, -.01) @ RZ(.07) @ RX(-.04 * k); c = rgb('E8628E'); put('bell2', H_ @ S(.215, .20, .215), c if not on else mix(c, rgb('FFE08A'), .5), .85 if on else .05); [put('cyl', H_ @ T(.212 * math.cos(a), -.125 + .01 * math.sin(t * 6 + a), .212 * math.sin(a)) @ S(.010, .055, .010), GOLD) for a in np.arange(16) * math.pi / 8]; put('ball', H_ @ T(0, .115, 0) @ S(.022), GOLD)
def shards(M):
    """What the vacuum left of the other one."""
    r = np.random.default_rng(3); [put('rock', M @ T(r.uniform(-.55, .55), .03, r.uniform(-.35, .35)) @ RY(i) @ S(r.uniform(.03, .08), .03, r.uniform(.03, .08)), (GRN, GRN_L, CRM, GRN_D)[i % 4]) for i in range(26)]; put('bell2', M @ T(.55, .11, .1) @ RZ(1.3) @ S(.215, .20, .215), rgb('E8628E')); [(put('ball2', M @ T(x, .06, z) @ S(.056), WHITE), put('ball', M @ T(x + .01, .09, z + .035) @ S(.024), INK)) for x, z in ((-.32, .22), (.18, .30))]; put('cyl20', M @ T(-.12, .04, -.10) @ RX(.4) @ S(.088, .03, .088), CRM); put('soft', M @ T(.10, .04, -.16) @ RY(1.0) @ S(.32, .02, .03), WOOD)
def hold(M, t, y=.92, z=.36, s=1.0, **k):
    """The lamp in both arms; gives the hands for it."""
    frog(M @ T(0, y, z), t, s=s, **k); return ((.17 * s + .03, y + .14 * s, z), (-.17 * s - .03, y + .14 * s, z))
# ---------- people ----------
def folk(i, M, t, **k): return person(M, t + i * .83, **{**CROWD[i % 9], **k})
WALT = dict(skin='EDBE98', hair='B8BCC8', top='B5653A', legs='5A5E72', shoe='5A3A24', style='bald', stache=True); JUDY = dict(skin='F0C6A4', hair='D8DCE6', top='7A6AC8', legs='4F5FA8', style='curl', skirt=True, shoe='4F5FA8'); SAL = dict(skin='D9A074', hair='1D1512', top='2F8A7A', legs='3A3A4A', style='bald', stache=True, wide=1.26)
PROF = dict(skin='F4C6A0', hair='F0F2F8', top='3A3A48', legs='2A2A38', style='curl', wide=.92); HAM = dict(skin='C98A5E', hair='1D1512', top='1D1B2A', legs='1D1B2A', tie='EE3B3B', style='short', stache=False); DUKE = dict(skin='F4C6A0', hair='8A5A34', top='8A2438', legs='F4F0E0', stache=True, coat=True); YACHT = dict(skin='E3A67A', hair='F2D9A8', top='FBF7EE', legs='27335C', style='short', hat='27335C'); GUY = dict(skin='EBC09A', hair='5A4030', top='7FA0B8', legs='6A6A5A', style='short', breath=False, mouth='flat', eye=1.05)
def walter(M, t, dis=0, hat=None, shoes=1, fake=0, **k):
    """dis: the big hat, the big coat and the sunglasses. fake: a second mustache over the first."""
    kw = {**WALT, **k}; hat = dis if hat is None else hat
    if dis: kw.update(top='A88A5E', coat=True)
    if not shoes: kw.update(shoe='F4F0E8')
    H_ = person(M, t, **kw)
    if hat: H = H_ @ T(0, .10, -.01) @ RX(-.04); c = rgb('5A3A2A'); put('cyl20', H @ T(0, .04, 0) @ S(.44, .035, .44), c); put('taper', H @ T(0, .16, 0) @ S(.44, .26, .44), c); put('cyl20', H @ T(0, .075, 0) @ S(.228, .05, .228), rgb('EE8A3A'))
    if dis == 1: [put('soft', H_ @ T(s * .085, .015, .215) @ S(.15, .10, .03), INK) for s in (1, -1)]; put('box', H_ @ T(0, .03, .225) @ S(.06, .02, .015), INK)
    if fake: [put('soft', H_ @ T(s * .085, -.08, .235) @ RZ(-s * .15) @ S(.18, .065, .04), INK) for s in (1, -1)]; [put('ball', H_ @ T(s * .175, -.055, .225) @ S(.035), INK) for s in (1, -1)]
    return H_
def judy(M, t, **k): H_ = person(M, t, **{**JUDY, **k}); [ring(H_ @ T(s * .085, .015, .222), .060, .010, rgb('D8487A'), 10) for s in (1, -1)]; return H_
def sal(M, t, **k): H_ = person(M @ S(1.06), t, **{**SAL, **k}); B = M @ S(1.06) @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); [put('ball', B @ T(.13 * math.sin(a), .40 - .09 * math.cos(a), .155 + .02 * math.cos(a)) @ S(.022), GOLD, .2) for a in np.linspace(-1.4, 1.4, 9)]; return H_
def prof(M, t, **k):
    H_ = person(M, t, **{**PROF, **k}); hd = {**dict(hands=((.30, .76, .06), (-.30, .76, .06))), **k}['hands']; [put('ball', M @ T(*h) @ S(.072), WHITE) for h in hd]; B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); c = rgb('D8362F'); put('cyl20', B @ T(0, .52, .0) @ S(.155, .10, .145), c); put('soft', B @ T(.07, .32, .19) @ RZ(.08) @ S(.10, .40, .04), c); put('box', B @ T(.075, .13, .20) @ S(.10, .05, .03), GOLD); ring(H_ @ T(.085, .015, .225), .066, .013, GOLD, 12); put('cyl', H_ @ along((.145, -.02, .20), (.17, -.22, .10), .006), GOLD); return H_
def hammerm(M, t, **k): return person(M, t, **{**HAM, **k})
def duke(M, t, **k): H_ = person(M, t, **{**DUKE, **k}); B = M @ T(0, k.get('hip', .80), 0); put('soft', B @ T(0, .24, .165) @ RZ(.62) @ S(.09, .56, .03), GOLD); put('cyl20', H_ @ T(0, .20, 0) @ S(.29, .03, .29), INK); put('cyl20', H_ @ T(0, .36, 0) @ S(.19, .34, .19), INK); put('cyl20', H_ @ T(0, .24, 0) @ S(.195, .05, .195), rgb('8A2438')); return H_
def guy(M, stick=1, **k): H_ = person(M, 1.0, **{**GUY, **k}); stick and stk(H_ @ T(0, .155, .19) @ RX(-.55), .95); return H_
def plate_(M, a, w=.5, h=.3, **k): plate(M, a, w, h, **k)
# ---------- the yard ----------
HOME_, WHOUSE = rgb('FFD98A'), rgb('A9C6E8')
def toast13(M): toastr(M @ S(1.25)); stk(M @ T(0, .13, .135), .95)
def cact13(M, s=.42): put('taper', M @ T(0, .10, 0) @ RX(math.pi) @ S(.26, .20, .26), rgb('C8643E')); cactus(M @ T(0, .18, 0), s); stk(M @ T(0, .11, .135), .95)
def fork13(M, s=1.0): put('soft', M @ T(0, .10, 0) @ S(.035 * s, .26 * s, .02), STEEL); put('soft', M @ T(0, .10 + .16 * s, 0) @ S(.10 * s, .07 * s, .02), STEEL); [put('soft', M @ T(x * s, .10 + .23 * s, 0) @ S(.018 * s, .12 * s, .015), STEEL) for x in (-.038, 0, .038)]; stk(M @ T(0, .10, .02), .62)
def ytable(M=T(0, 0, 0), w=2.3, col=rgb('8FA8C8')): put('soft', M @ T(0, .72, 0) @ S(w, .05, .72), col); [put('cyl', M @ along((x * w * .43, .70, z * .26), (x * w * .46, 0, z * .30), .022), METAL) for x in (1, -1) for z in (1, -1)]
def yard13(t, stuff=3, sg=1, own=HOME_, cou=1, tab=1):
    """His front yard, seen from the road. stuff 0..3."""
    lawn(GRASS); put('box', T(0, .004, 9.2) @ S(90, .02, 4), rgb('555B6B')); [put('box', T(-20 + 3 * i, .02, 9.2) @ S(1.4, .02, .14), WHITE) for i in range(16)]; put('box', T(0, .03, 6.6) @ S(90, .08, .7), rgb('D9D4C8')); put('box', T(-2.2, .012, 1.0) @ S(1.1, .03, 10.6), rgb('D9D4C8'))
    house(T(-2.2, 0, -7.5), own, rgb('E0563F'), rgb('3F6FD8')); house(T(-11.4, 0, -8), rgb('F6B7B0'), rgb('7A5A8A')); house(T(7.6, 0, -8), rgb('CDE8B5'), rgb('A8553F')); tree(T(3.0, 0, -4.2)); tree(T(-6.6, 0, -4.0), 1.1, kind=1); bush(T(-4.6, 0, -4.3)); bush(T(.4, 0, -4.4), s=.85); cloud(-7, 12, -38, 1.2); cloud(8, 15, -42, 1.4); cloud(1, 20, -44)
    if tab: ytable()
    if sg: sign(T(-1.95, 0, .55) @ RY(.22), 'ysale', ('YARD SALE', 'EVERYTHING', '1 DOLLAR'), w=1.05, h=.74, post=1.05, size=(120, 82, 120))
    if stuff >= 1: fork13(T(-.90, .74, .05) @ RX(-.25), 1.0)
    if stuff >= 2: toast13(T(-.55, .745, 0)); cou and (sofa_(T(2.35, 0, -.6) @ RY(-.35), rgb('B5653A')), stk(T(2.05, .75, -.08) @ RY(-.35), 1.6))
    if stuff >= 3: cact13(T(.72, .745, -.05), .36)
LX = 0.12
def seller(t, **k): return you(T(k.pop('x', 0), 0, k.pop('z', -.75)), t, **k)
# ---------- Walter's house ----------
def bushm(M, s=1.0, col=rgb('4DB356')): [put('ball', M @ T(x * s, y * s, z * s) @ RY(x * 4) @ S(r * s), mix(col, WHITE, k)) for x, y, z, r, k in ((0, .30, .10, .40, 0), (.40, .26, .10, .32, .05), (-.40, .27, .08, .34, .08), (.18, .62, .0, .26, .10), (-.20, .60, .02, .26, .04), (.0, .40, -.18, .36, .02))]
def peek(M, t, u=0, bino=0, **k):
    """Greg in the bush: only the head looks out."""
    H_ = you(M @ T(0, -.62, -.10), t, **{**dict(hands=((.18, 1.38, .26), (-.18, 1.38, .26)) if bino else ((.2, .9, .1), (-.2, .9, .1))), **k}); bushm(M @ T(0, .0, .12), .86); [put('soft', H_ @ T(x, y, z) @ RZ(a) @ S(.10, .05, .03), rgb('4DB356')) for x, y, z, a in ((.12, .27, .08, .4), (-.14, .24, .06, -.7), (.02, .33, 0, .1))]
    if bino: [(put('cyl20', H_ @ T(s * .085, .015, .32) @ RX(math.pi / 2) @ S(.075, .20, .075), INK), put('cyl20', H_ @ T(s * .085, .015, .425) @ RX(math.pi / 2) @ S(.066, .01, .066), rgb('9FD8FF'), .5)) for s in (1, -1)]; put('box', H_ @ T(0, .015, .30) @ S(.08, .05, .08), INK)
    return H_
def across(t, night=0, door=0.0, win=None, curt=0):
    """The house across the street, seen from his yard. win: f() draws what is behind the big window."""
    lawn(GRASS if not night else mix(GRASS, rgb('3A6A9A'), .25)); put('box', T(0, .004, 5.8) @ S(90, .02, 3.4), rgb('555B6B')); [put('box', T(-20 + 3 * i, .02, 5.8) @ S(1.4, .02, .14), WHITE) for i in range(16)]; put('box', T(0, .03, 3.8) @ S(90, .08, .6), rgb('D9D4C8')); put('box', T(-1.6, .012, .4) @ S(1.1, .03, 6.4), rgb('D9D4C8'))
    c = WHOUSE; w = -3.0; [put('box', T(x, 1.5, w) @ S(sx, 3.0, .2), c) for x, sx in ((-3.55, 2.9), (-.56, 1.0), (3.6, 2.2))]; put('box', T(1.25, .45, w) @ S(2.7, .90, .2), c); put('box', T(1.25, 2.72, w) @ S(2.7, .56, .2), c); put('box', T(-1.6, 2.65, w) @ S(1.2, .7, .2), c); [put('box', T(0, .25 + .40 * i, w + .105) @ S(9.9, .018, .01), mix(c, INK, .12)) for i in (0, 1, 6)]
    [put('box', T(x, 1.67, w + .06) @ S(.10, 1.66, .16), WHITE) for x in (-.10, 2.6)]; [put('box', T(x, 1.67, w + .06) @ S(.05, 1.66, .10), WHITE) for x in (.55, 1.95)]; [put('box', T(1.25, y, w + .06) @ S(2.8, .10, .16), WHITE) for y in (.88, 2.46)]; put('soft', T(1.25, .60, w + .25) @ S(2.5, .28, .34), WOOD_D); [put('ball', T(.2 + .30 * i, .82, w + .28) @ S(.12), rgb(('EE6A8A', 'FFC533', 'FFFFFF')[i % 3])) for i in range(8)]
    put('box', T(0, 2.95, w - .1) @ S(10.6, .22, 1.0), WHITE); M = T(0, 3.0, w - 2.3); put('roof', M @ S(10.8, 2.1, 5.4), rgb('4B5A7A')); D_ = T(-2.12, 0, w) @ RY(1.4 * door) @ T(.52, 0, 0); put('box', T(-1.6, 1.4, w - .7) @ S(1.6, 2.9, .05), rgb('5A4038')); put('box', D_ @ T(0, 1.10, .02) @ S(1.04, 2.18, .07), rgb('3FA36A')); put('ball', D_ @ T(.40, 1.02, .09) @ S(.05), GOLD); [put('box', T(x, 1.12, w + .06) @ S(.10, 2.34, .18), WHITE) for x in (-2.18, -1.02)]; put('soft', T(-1.6, .08, w + .55) @ S(1.6, .16, .9), rgb('D9D0C0'))
    put('box', T(1.25, 1.6, w - 3.2) @ S(7.4, 3.2, .1), rgb('E8C98A')); put('box', T(1.25, .02, w - 1.6) @ S(7.4, .04, 3.2), rgb('A8703E')); win and ([put('box', T(q, 1.6, w - 1.7) @ S(.1, 3.2, 3.2), rgb('D8B878')) for q in (-2.35, 4.6)], win())
    if curt: [put('soft', T(1.25 + s * lerp(1.2, .66, curt), 1.67, w - .16) @ S(lerp(.25, 1.36, curt), 1.6, .08), rgb('D8604E')) for s in (1, -1)]
    house(T(12.4, 0, -6), rgb('F2D08A'), rgb('B5533F')); house(T(-12.4, 0, -6), rgb('E8B0C0'), rgb('5A7A5A')); tree(T(-5.6, 0, -1.2)); tree(T(6.2, 0, -.8), .95, kind=1)
    if night: put('ball2', T(-9, 13, -40) @ S(2.0), rgb('FFF6D0'), 1.0); stars(50, y=(9, 34))
    else: cloud(-8, 13, -38, 1.2); cloud(8, 15, -40, 1.4)
def dinner(t, M=T(1.25, 0, -4.4), lampon=1, w=None, j=None, fr=1):
    """Walter and Judy at the table, the lamp between them."""
    put('soft', M @ T(0, .70, 0) @ S(1.3, .06, .8), WOOD); put('cyl20', M @ T(0, .35, 0) @ S(.10, .70, .10), WOOD_D); fr and frog(M @ T(0, .73, 0), t, lampon, .95); [put('cyl20', M @ T(x, .74, .12) @ S(.13, .015, .13), WHITE) for x in (-.45, .45)]; A1, A2 = M @ T(-1.0, 0, 0) @ RY(1.35), M @ T(1.0, 0, 0) @ RY(-1.35); [chair(q, WOOD) for q in (A1, A2)]
    seat_(walter, A1, t, .48, **{**dict(mouth='flat', eye=.8, brow=.5, look_=(0, .2)), **(w or {})}); seat_(judy, A2, t, .48, **{**dict(mouth='flat', eye=.8, brow=.5, look_=(0, .2)), **(j or {})})
def wliving(t, table_=1, win=1, lampon=0, wall=rgb('E8C98A')):
    """Walter's living room from inside, the window to the street in the back."""
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('A8703E')); T0 = T(0, 0, -2.6)
    if win: M_ = K.inst; winwall_(T0, wall)
    else: put('box', T(0, 2.6, -2.6) @ S(18, 5.4, .1), wall)
    put('soft', T(0, .012, .1) @ S(3.4, .02, 2.2), rgb('6A8FC8')); sofa_(T(-2.7, 0, -1.6) @ RY(.5), rgb('C8604E')); flamp(T(2.9, 0, -2.1)); K.pic('wed', wedpic, T(2.0, 1.75, -2.50) @ S(.62, .76, 1), 384, 470); put('soft', T(2.0, 1.75, -2.53) @ S(.72, .86, .04), GOLD)
    if table_: put('soft', T(.2, .62, -.5) @ S(.9, .06, .6), WOOD); [put('box', T(.2 + x, .31, -.5 + z) @ S(.05, .62, .05), WOOD_D) for x in (-.38, .38) for z in (-.22, .22)]
def winwall_(M, col, y0=.95, y1=2.35, w=2.0):
    P = lambda x, y, z, a, b, c, q: put('box', M @ T(x, y, z) @ S(a, b, c), q); P(0, y0 / 2, 0, 16, y0, .14, col); P(0, (y1 + 5) / 2, 0, 16, 5 - y1, .14, col); [P(s * (w / 2 + 3.5), (y0 + y1) / 2, 0, 7, y1 - y0, .14, col) for s in (1, -1)]; [P(s * w / 2, (y0 + y1) / 2, .05, .10, y1 - y0 + .1, .16, WHITE) for s in (1, -1)]; [P(0, y, .05, w + .2, .10, .16, WHITE) for y in (y0, y1)]; P(0, (y0 + y1) / 2, .02, .05, y1 - y0, .05, WHITE)
def wedpic(c):
    c.set_source_rgb(*rgb('BFE0F2')); c.paint(); c.set_source_rgb(*rgb('6BC84F')); c.rectangle(0, 330, 384, 140); c.fill()
    for x, b, h in ((130, INK, rgb('5A4030')), (254, WHITE, rgb('B8432E'))): c.set_source_rgb(*b); c.move_to(x - 60, 470); c.curve_to(x - 62, 250, x + 62, 250, x + 60, 470); c.fill(); c.set_source_rgb(*rgb('F0C6A4')); c.arc(x, 200, 48, 0, 7); c.fill(); c.set_source_rgb(*h); c.arc(x, 186, 50, math.pi, 0); c.fill(); c.set_source_rgb(*INK); [(c.arc(x + s * 17, 200, 6, 0, 7), c.fill()) for s in (1, -1)]; c.set_line_width(5); c.arc(x, 210, 18, .3, math.pi - .3); c.stroke()
    c.set_source_rgb(*GRN); c.arc(192, 360, 34, 0, 7); c.fill(); [(c.set_source_rgb(1, 1, 1), c.arc(192 + s * 18, 326, 13, 0, 7), c.fill(), c.set_source_rgb(*INK), c.arc(192 + s * 18 + (5 if s > 0 else 0), 326 - (5 if s > 0 else 0), 6, 0, 7), c.fill()) for s in (1, -1)]
def wdoor(t, a=0.0, light=1):
    """Walter's front door from the step, the camera at z > 0. a: how far it is open, inward, the hinge at the left."""
    c = WHOUSE; [put('box', T(s * 5.60, 2.6, 0) @ S(10, 5.4, .14), c) for s in (1, -1)]; put('box', T(0, 3.85, 0) @ S(1.3, 3.1, .14), c); [put('box', T(s * 3.6, .30 + .36 * i, .075) @ S(5.9, .016, .01), mix(c, INK, .14)) for s in (1, -1) for i in range(10)]; [put('box', T(s * .62, 1.15, .03) @ S(.12, 2.35, .20), WHITE) for s in (1, -1)]; put('box', T(0, 2.33, .03) @ S(1.35, .12, .20), WHITE)
    put('box', T(0, -.05, 2) @ S(30, .1, 4), rgb('D9D0C0')); put('box', T(0, -.05, -3) @ S(30, .1, 6), rgb('A8703E')); put('box', T(0, 2.6, -2.6) @ S(12, 5.4, .1), rgb('5A4038') if light else INK); D_ = T(-.56, 0, 0) @ RY(a) @ T(.56, 0, 0); g = rgb('3FA36A'); put('box', D_ @ T(0, 1.13, 0) @ S(1.12, 2.24, .07), g); [put('soft', D_ @ T(0, y, .045) @ S(.78, h, .02), mix(g, INK, .12)) for y, h in ((1.62, .80), (.62, .85))]; put('ball', D_ @ T(.44, 1.02, .09) @ S(.05), GOLD); plate(D_ @ T(0, 1.72, .07), ('14',), .22, .16, GOLD); put('soft', T(0, .02, .62) @ S(1.1, .035, .62), rgb('A8763E')); put('cyl', T(1.05, 1.9, .16) @ S(.05, .22, .05), INK); put('ball', T(1.05, 1.76, .16) @ S(.08), rgb('FFE6A8'), .9)
    return D_
# ---------- the pawn shop ----------
def guitar(M, col=rgb('D8703A')): put('cyl20', M @ T(0, .20, 0) @ RX(math.pi / 2) @ S(.19, .08, .19), col); put('cyl20', M @ T(0, .44, 0) @ RX(math.pi / 2) @ S(.14, .08, .14), col); put('cyl20', M @ T(0, .33, .042) @ RX(math.pi / 2) @ S(.05, .01, .05), INK); put('soft', M @ T(0, .80, .02) @ S(.05, .60, .03), WOOD_D); put('soft', M @ T(0, 1.13, .02) @ S(.09, .14, .03), INK)
def pawn(t, lampx=.55, tag=None, cnt=1):
    room(rgb('8A6A52'), rgb('6A4A3A'), -2.4); [put('soft', T(0, y, -2.1) @ S(7.2, .06, .5), WOOD) for y in (1.25, 1.95, 2.65)]; r = np.random.default_rng(8)
    for y in (1.28, 1.98):
        for i in range(13):
            x = -3.3 + .55 * i + r.uniform(-.06, .06); q = int(r.integers(0, 6)); c = rgb(('D8503E', '4F7FD0', 'E8B23A', '6A9A6A', 'A06AB0', 'C8CCD8')[int(r.integers(0, 6))])
            if y < 1.5 and lampx is not None and abs(x - lampx) < .42: continue
            if q == 0: put('soft', T(x, y + .16, -2.1) @ S(.36, .30, .26), c); put('cyl20', T(x, y + .16, -1.96) @ RX(math.pi / 2) @ S(.10, .02, .10), INK)
            elif q == 1: put('cyl20', T(x, y + .17, -2.1) @ S(.11, .34, .11), c); put('ball', T(x, y + .36, -2.1) @ S(.07), GOLD)
            elif q == 2: put('cyl20', T(x, y + .20, -2.1) @ RX(math.pi / 2) @ S(.19, .08, .19), GOLD); put('cyl20', T(x, y + .20, -2.05) @ RX(math.pi / 2) @ S(.155, .01, .155), WHITE); put('box', T(x, y + .25, -2.04) @ S(.015, .11, .01), INK); put('box', T(x + .04, y + .20, -2.04) @ S(.08, .015, .01), INK)
            elif q == 3: put('soft', T(x, y + .13, -2.1) @ S(.40, .26, .22), STEEL); put('box', T(x, y + .14, -1.98) @ S(.26, .15, .01), rgb('4A6A9A'), .3)
            elif q == 4: put('bell', T(x, y + .10, -2.1) @ S(.13, .20, .13), c); put('cyl', T(x, y + .24, -2.1) @ S(.05, .10, .05), c)
            else: [put('soft', T(x, y + .04 + .07 * j, -2.1) @ RY(.2 * j) @ S(.32, .06, .22), (c, WHITE, rgb('8A5A34'))[j]) for j in range(3)]
    [guitar(T(x, 2.70, -2.05), rgb(c)) for x, c in ((-2.4, 'D8703A'), (-1.7, '4F7FD0'), (2.4, 'EE3B3B'))]; lampx is not None and frog(T(lampx, 1.28, -2.0), t, 0, .82)
    if cnt: put('soft', T(0, .50, -.55) @ S(4.6, 1.0, .62), rgb('5A3A2A')); put('box', T(0, .62, -.235) @ S(4.2, .52, .01), rgb('9FC8D8'), .15); put('soft', T(0, 1.02, -.55) @ S(4.7, .06, .72), WOOD_D); [put('ball', T(-1.8 + .36 * i, .52, -.24) @ S(.05), GOLD, .2) for i in range(11)]; put('soft', T(-1.75, 1.20, -.6) @ S(.46, .32, .36), rgb('8A3A3A')); put('box', T(-1.75, 1.40, -.62) @ RX(-.3) @ S(.34, .14, .02), rgb('BFE8C0'), .4)
def balls3(x, y, z): [put('ball2', T(x + a, y + b, z) @ S(.17), GOLD, .1) for a, b in ((-.22, 0), (.22, 0), (0, -.30))]; put('cyl', T(x, y + .22, z) @ S(.02, .3, .02), INK)
def shopf(t, line=0):
    """The pawn shop from the street."""
    put('box', T(0, -.05, 0) @ S(80, .1, 40), rgb('CFC9BE')); put('box', T(0, .004, 5.6) @ S(80, .03, 4), rgb('555B6B')); building(T(0, 0, -3.5), 5.4, 7.6, rgb('9A6A5A'), 3); building(T(-6.2, 0, -3.5), 6.4, 9.0, rgb('8FB8D8'), 5); building(T(6.4, 0, -3.5), 6.6, 6.4, rgb('F2D08A'), 7); put('box', T(0, 1.35, -1.93) @ S(5.0, 2.7, .1), rgb('3A2A34')); put('box', T(-1.3, 1.35, -1.86) @ S(2.0, 1.7, .04), rgb('FFE2A0'), .55); door_(T(1.0, 0, -1.84), rgb('B5443A')); plate(T(0, 2.95, -1.80), ('PAWN SHOP',), 3.4, .62, GOLD, col=rgb('B5443A'), ink=rgb('FFE08A')); balls3(2.35, 3.0, -1.55); [guitar(T(x, .62, -1.80) @ S(.9), rgb(c)) for x, c in ((-1.9, 'D8703A'), (-.8, '4F7FD0'))]
# ---------- the auction ----------
def aroom(t, fr=1, ham=None, price=None, guards=1):
    room(rgb('7A2A3C'), rgb('5A3428'), -3.4); [put('soft', T(x, 2.4, -3.2) @ S(.62, 5.0, .22), rgb('A83A4E') if i % 2 else rgb('94304A')) for i, x in enumerate(np.arange(-6, 6.1, .60))]; put('soft', T(0, .16, -1.9) @ S(6.4, .32, 2.2), WOOD_D); put('box', T(0, .33, -1.9) @ S(6.2, .02, 2.1), rgb('B8242F')); put('taper', T(1.75, .86, -1.7) @ S(.90, 1.06, .62), WOOD); put('soft', T(1.75, 1.40, -1.7) @ S(.98, .07, .72), WOOD_D); hammerm(T(1.75, .33, -2.25), t, **(ham or {}))
    put('cyl20', T(-.55, .80, -1.75) @ S(.36, .94, .36), WHITE); put('soft', T(-.55, 1.33, -1.75) @ S(.72, .15, .62), rgb('6A2A8A')); fr and frog(T(-.55, 1.40, -1.75), t, 0, .95)
    if guards: [guard13(T(-.55 + x, .33, -1.75 + z) @ RY(r_), t, i) for i, (x, z, r_) in enumerate(((-1.05, .25, .3), (1.05, .25, -.3), (-.8, -.65, .1), (.8, -.65, -.1)))]
    if price: board13(T(-.55, 2.78, -3.0), price)
def board13(M, n): put('soft', M @ S(1.9, .74, .08), INK); K.pic(('brd', n), lambda c: ctext(c, n, 512, 270, min(250, 1500 / max(4, len(n)) * 1.05), rgb('FFD23F')), M @ T(0, 0, .05) @ S(1.8, .66, 1), 1024, 375, .8)
GRD = dict(skin='8A5638', hair='1D1512', top='27335C', legs='27335C', tie='EE3B3B', style='bald', wide=1.12)
def guard13(M, t, i=0, **k): H_ = person(M, t, **{**GRD, **(dict(skin='EBB58E', hair='8A5A34') if i in (1, 2) else {}), **dict(eye=.6, brow=-.4, hands=((.16, .84, .20), (-.16, .84, .20))), **k}); [put('soft', H_ @ T(s_ * .085, .015, .215) @ S(.14, .085, .03), INK) for s_ in (1, -1)]; return H_
def rowsb(t, z0=.6, n=9, rows=3, seed=0, skip=()):
    """The audience from behind (they look to -z)."""
    for j in range(rows):
        for i in range(n):
            x = (i - (n - 1) / 2) * .66 + (.33 if j % 2 else 0)
            if (j, i) not in skip: put('soft', T(x, .62, z0 + .28 + j * .95) @ S(.50, 1.10, .06), rgb('C8963A')); mini(T(x, -.24, z0 + j * .95) @ BACK, i * 3 + j * 2 + seed, 1.0)
def rowsf(t, z0=-.8, n=9, rows=3, eye=1.0, mouth='flat', skip=(), brow=0.0):
    """The audience from the stage (they look to +z)."""
    for j in range(rows):
        for i in range(n):
            x = (i - (n - 1) / 2) * .66 + (.33 if j % 2 else 0)
            if (j, i) not in skip: put('soft', T(x, .62, z0 - .24 - j * .95) @ S(.50, 1.10, .06), rgb('C8963A')); mini(T(x, -.24 + .10 * j, z0 - j * .95), i * 3 + j * 2, 1.0, eye, mouth, 0, brow)
def afront(t, who=None, zoomx=0, **k): room(rgb('6A3444'), rgb('5A3428'), -4.4); [put('cyl20', T(x, 2.4, -4.2) @ S(.24, 5, .24), rgb('E8D8B8')) for x in (-3.6, 3.6)]; put('box', T(0, 1.0, -4.33) @ S(18, .06, .04), GOLD); rowsf(t, **k); who and who()
def paddle(M, n='7'): put('cyl', M @ T(0, .10, 0) @ S(.016, .24, .016), WOOD); put('cyl20', M @ T(0, .33, 0) @ RX(math.pi / 2) @ S(.15, .025, .15), WHITE); K.pic(('pad', n), lambda c: ctext(c, n, 128, 178, 140, RED), M @ T(0, .33, .016) @ S(.24, .24, 1), 256, 256)
# from gl03_base.py
def boat(M, t=0.0, prop=0.0, flag=0.0, name=1):
    """A small motorboat along z, the bow at +z. People sit in it at hip .62."""
    w, r = WHITE, rgb('E8503A'); put('box', M @ T(0, .24, -.2) @ S(1.26, .10, 2.9), WOOD_D); [put('soft', M @ T(s * .64, .42, -.2) @ RZ(-s * .14) @ S(.10, .56, 3.0), w) for s in (1, -1)]; [put('soft', M @ T(s * .67, .52, -.2) @ RZ(-s * .14) @ S(.11, .14, 3.02), r) for s in (1, -1)]; put('soft', M @ T(0, .42, -1.68) @ S(1.36, .56, .10), w)
    for s in (1, -1): put('soft', M @ T(s * .36, .44, 1.72) @ RY(-s * .62) @ S(.10, .54, 1.24), w); put('soft', M @ T(s * .365, .54, 1.73) @ RY(-s * .62) @ S(.11, .14, 1.26), r)
    put('box', M @ T(0, .66, 1.42) @ S(1.0, .05, .7), w); put('box', M @ T(0, .92, 1.05) @ RX(-.5) @ S(1.1, .42, .03), rgb('BFE6F7'), .2); [put('soft', M @ T(0, .46, z) @ S(1.15, .07, .32), WOOD) for z in (-.95, .05)]; put('soft', M @ T(0, .10, -.1) @ S(.5, .2, 2.6), mix(w, INK, .2))
    E = M @ T(0, .72, -1.88); put('soft', E @ S(.34, .40, .30), rgb('3A4A7A')); put('soft', E @ T(0, -.45, -.02) @ S(.10, .60, .14), INK); P = E @ T(0, -.70, -.14) @ RZ(t * 40 * prop); [put('soft', P @ RZ(a) @ T(0, .13, 0) @ S(.09, .24, .02), GOLD) for a in (0, 2.09, 4.19)]
    put('cyl', M @ T(.5, 1.15, -1.6) @ S(.018, 1.0, .018), METAL); [put('box', M @ T(.5, 1.50, -1.68 - .13 * i) @ RY(.35 * math.sin(t * 14 * flag - i * 1.2)) @ S(.012, .26, .14), RED if i % 2 else WHITE) for i in range(4)]
    if name: K.pic('bname', lambda c: ctext(c, 'SHE FAST', 300, 74, 80, NAVY), M @ T(-.735, .37, -.3) @ RY(-math.pi / 2) @ RX(-.14) @ S(1.3, .21, 1), 600, 100)
# ---------- the steps ----------
def steps13(t):
    """The front steps of the auction house, in the evening."""
    put('box', T(0, -.05, 6) @ S(80, .1, 20), rgb('A89AA0')); [put('box', T(0, .11 + .22 * i, 1.2 - .55 * i) @ S(9, .22, .60), mix(rgb('D8CCC4'), INK, .03 * (i % 2))) for i in range(5)]; put('box', T(0, .55, -3.0) @ S(9, 1.1, 3.4), rgb('D8CCC4')); put('box', T(0, 3.6, -4.2) @ S(12, 6.4, .4), rgb('C8AFA6')); [put('cyl20', T(x, 3.4, -2.5) @ S(.30, 4.6, .30), rgb('EFE4DA')) for x in (-3.3, -1.75, 1.75, 3.3)]; put('box', T(0, 5.9, -2.8) @ S(9.4, .7, 2.6), rgb('EFE4DA')); door_(T(0, 1.1, -3.95) @ S(1.25), rgb('8A3A3A')); [put('ball', T(x, 2.9, -2.1) @ S(.15), rgb('FFE6A8'), 1.0) for x in (-1.75, 1.75)]; stars(24, y=(12, 34), z=-50)
SITS = dict(hip=.13, feet=((.12, -.42, .52), (-.12, -.42, .52)), hands=((.18, .28, .42), (-.18, .28, .42)))
STY = .66      # the step they sit on; z is .10
# ---------- the museum ----------
def ped(M, thing, h=.95, col=rgb('6A2A8A')): put('soft', M @ T(0, h / 2, 0) @ S(.56, h, .56), WHITE); put('soft', M @ T(0, h + .05, 0) @ S(.54, .12, .54), col); thing(M @ T(0, h + .11, 0))
def museum(t, items=1, guy_=1, sgn=1, z=-3.0):
    room(rgb('E6E9F0'), rgb('C9B8A4'), z); put('box', T(0, .25, z + .07) @ S(18, .5, .05), rgb('C8CCD8'))
    if sgn: plate(T(0, 3.0, z + .10), ('ONE DOLLAR', 'THE SATURDAY YEARS'), 3.4, .92, GOLD, col=rgb('27335C'), ink=GOLD, sizes=(105, 62))
    if items: ped(T(-2.1, 0, z + 1.0), lambda M: toast13(M)); ped(T(-.7, 0, z + 1.0), lambda M: cact13(M, .34)); ped(T(.7, 0, z + 1.0), lambda M: fork13(M, 1.5)); [ropepost(T(x, 0, z + 1.75)) for x in (-2.8, -1.4, 0, 1.4, 2.8)]; [rope((a, .78, z + 1.75), (a + 1.4, .78, z + 1.75)) for a in (-2.8, -1.4, 0, 1.4)]
    if items and guy_: ped(T(2.1, 0, z + 1.0), lambda M: guy(M, 1), .38)
