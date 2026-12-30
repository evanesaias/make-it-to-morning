"""GL03, "The Heist": the timeline, the spatula, the crew and the places. Uses gl_kit.py. z > 0 is where the camera usually stands."""
from gl_kit import *
from script_gl03 import LINES
GAP = dict(o1=.25, o2=.35, o3=.18, o4=.35, o5=.55, o6=.35, o7=.40, o7d=.30, o8=.55, o8d=.20, o9=.45, o10=.55, o11=.55, o12=.30, c1=.90, c2=.35, c3=.45, c3d=.22, k1=.35, c4=.40, t1=.25, c5=.25, t2=.95, c6=.45, d1=.25, c7=.45, c7d=1.30, c8=.50, k2=.35, c9=.55, d2=.40, c10=.45, c11=.45, c11d=.18, h1=.90, k3=1.90, h2=.55, h2d=.35, h3=.45, d3=.45, h4=.30, d4=.35, h5=.60, h6=.40, h7=.70, k4=.10, h8=.25, h9=2.40, h9d=.50, h10=.60, p1=.45, h11=.45, p2=.25, h12=.50, h13=.55, g1=.50, g2=1.10, g2d=.30, k5=.55, g3=.75, g4=.60, g4d=.40, g5=1.30, g6=.50, g7=.50, k6=.55, g8=.55, g8d=.40, m1=1.00, b1=.90, b2=.55, b3=.55, b4=.55, b5=.70, m2=.80, b6=.70, t3=1.40, m3=.80, m3d=.55, r1=.90, r3=.40, r4=.70, t4=.55, r5=.45, r6=.45, r6d=.35, r7=.70, r8=.60, r9=.55, r10=.60, r10d=.25, r11=.60, r12=.70, k7=.35, r13=.45, p3=.50, r14=.30, p4=.15, r15=.15, p5=.12, r16=.45, e1=.80, e2=.40, b7=.80, b8=.60, e3=.65, e4=.60, e5=.90, mo1=.55, e6=1.00, e7=.70, e8=.70, e9=1.70)
HOLD = dict(h1=0, g1=.2, g3=.2, r3=.3, b6=.3, e6=.8, e9=2.6, c7=0, d3=.2, h8=.0)
TOTAL = setup('gl03', LINES, GAP, HOLD)
W1, W2, STEEL = rgb('F7D48A'), rgb('B9D3EE'), rgb('B8C2D2')
MORN = dict(IN, sun=(-.5, .55, .8), sunc=(.80, .66, .44), ambs=(.60, .58, .62)); MOON = dict(sun=(-.45, .75, .55), sunc=(.30, .38, .62), ambs=(.30, .35, .56), ambg=(.20, .21, .36), low=rgb('2B3C78'), high=rgb('0D1438'), fogd=.004)
MOONB = dict(MOON, sun=(.35, .7, -.7)); GAR = dict(IN, sunc=(.42, .38, .34), ambs=(.56, .55, .62), ambg=(.38, .36, .42), low=rgb('5A6078'), high=rgb('4A5068'), lampp=(0, 2.9, .3), lampc=(.55, .46, .28), lampr=5.5)
QUIET = dict(IN, sun=(-.7, .35, .6), sunc=(.70, .52, .36), ambs=(.50, .48, .56), ambg=(.36, .32, .36))
WINL = dict(OUT, sun=(.12, .30, .95), sunc=(.62, .58, .46), ambs=(.60, .60, .64), ambg=(.46, .44, .42), lampp=(.3, 2.0, -.2), lampc=(.40, .34, .22), lampr=4)
def torch(x, y=0.3, z=0.0, k=1.0, r=4.0): return dict(MOON, lampp=(x, y, z), lampc=(.95 * k, .85 * k, .55 * k), lampr=r)
# ---------- things ----------
def spat(M, name=0, s=1.0, glow=0.0):
    """The good one. The grip is at the origin, the blade is up. name: the letters on the handle."""
    M = M @ S(s); put('soft', M @ T(0, .02, 0) @ S(.052, .30, .038), WOOD, glow); put('cyl', M @ T(0, .20, 0) @ S(.013, .12, .013), STEEL, glow); B = M @ T(0, .26, 0) @ RX(-.32); put('soft', B @ T(0, .085, 0) @ S(.15, .19, .014), STEEL, glow); [put('box', B @ T(x, .09, .001) @ S(.016, .11, .016), INK) for x in (-.038, 0, .038)]
    if name: K.pic('sname', lambda c: ctext(c, 'BISCUIT', 256, 62, 74, rgb('5A2E14')), M @ T(0, .02, .0205) @ RZ(math.pi / 2) @ S(.27, .048, 1), 512, 90)
def pancake(M, s=1.0, dark=0): c = mix(rgb('E8B260'), INK, .6 * dark); put('cyl20', M @ S(.13 * s, .025 * s, .13 * s), c); put('cyl20', M @ T(0, .010 * s, 0) @ S(.112 * s, .018 * s, .112 * s), mix(c, rgb('A8622A'), .55))
def stack(M, n=5): put('cyl20', M @ T(0, .012, 0) @ S(.19, .024, .19), WHITE); [pancake(M @ T(.012 * math.sin(i * 2), .045 + .03 * i, .012 * math.cos(i * 3))) for i in range(n)]; put('soft', M @ T(0, .065 + .03 * n, 0) @ RY(.4) @ S(.06, .03, .06), rgb('FFE27A'))
def pan(M): put('cyl20', M @ T(0, .02, 0) @ S(.19, .04, .19), rgb('2C2E3A')); put('cyl20', M @ T(0, .042, 0) @ S(.165, .01, .165), rgb('474B5C')); put('soft', M @ T(0, .04, .32) @ S(.05, .035, .30), INK)
def lasagna(M, left=9):
    put('soft', M @ T(0, .035, 0) @ S(.92, .07, .66), rgb('5F88B8'))
    for i in range(min(left, 9)): x, z = (i % 3 - 1) * .27, (i // 3 - 1) * .19; [put('soft', M @ T(x, .075 + .04 * j, z) @ S(.255, .04, .175), rgb(c)) for j, c in enumerate(('E8C06A', 'C8402E', 'F2D27A', 'D8502E'))]; [put('rock', M @ T(x + a, .225, z + b) @ S(.045, .02, .04), rgb('FFE9A0')) for a, b in ((-.06, .03), (.06, -.03), (0, .0))]
    if left < 1: put('soft', M @ T(.2, .08, .05) @ RY(.5) @ S(.22, .02, .09), rgb('F2D27A'))
def tagb(M, s=1.0): """The white label: BISCUIT."""; put('soft', M @ S(.34 * s, .12 * s, .012), WHITE); K.pic('tagb', lambda c: ctext(c, 'BISCUIT', 256, 122, 128, RED), M @ T(0, 0, .008) @ S(.32 * s, .11 * s, 1), 512, 170, .3)
def sofa_(M, col=rgb('4F9B8A')): put('soft', M @ T(0, .27, 0) @ S(2.1, .34, .85), col); put('soft', M @ T(0, .68, -.34) @ S(2.1, .78, .24), mix(col, INK, .08)); [put('soft', M @ T(s * 1.02, .42, .02) @ S(.22, .50, .88), mix(col, WHITE, .10)) for s in (1, -1)]; [put('soft', M @ T(s * .46, .46, .05) @ S(.88, .12, .72), mix(col, WHITE, .05)) for s in (1, -1)]
def flamp(M, lit=1): put('cyl20', M @ T(0, .02, 0) @ S(.18, .04, .18), INK); put('cyl', M @ T(0, .75, 0) @ S(.02, 1.5, .02), GOLD); put('bell', M @ T(0, 1.55, 0) @ S(.26, .34, .26), rgb('FFE6A8'), .75 if lit else .1)
def telly(M): put('soft', M @ T(0, .25, 0) @ S(1.3, .5, .4), WOOD_D); put('soft', M @ T(0, .88, 0) @ S(1.2, .72, .08), INK); put('box', M @ T(0, .88, .045) @ S(1.1, .62, .01), rgb('4A6A9A'), .4)
def toastr(M): put('soft', M @ T(0, .10, 0) @ S(.32, .20, .20), STEEL); [put('box', M @ T(0, .20, z) @ S(.24, .012, .035), INK) for z in (-.045, .045)]; put('soft', M @ T(.17, .12, 0) @ S(.03, .03, .05), INK)
def grill(M): put('ball2', M @ T(0, .72, 0) @ S(.36, .26, .36), rgb('D8362F')); put('cyl20', M @ T(0, .72, 0) @ S(.375, .03, .375), INK); put('soft', M @ T(0, 1.0, 0) @ S(.14, .03, .04), WOOD); [put('cyl', M @ along((.2 * math.cos(a), .6, .2 * math.sin(a)), (.32 * math.cos(a), 0, .32 * math.sin(a)), .02), METAL) for a in (.5, 2.6, 4.7)]
def blower(M): put('soft', M @ S(.22, .24, .30), rgb('FF7A2F')); put('cyl20', M @ along((0, -.03, .12), (0, -.10, .75), .06), INK); put('soft', M @ T(0, .16, 0) @ S(.05, .05, .24), INK)
def photo_(M, key, w=.5, h=.6, lab=True):
    put('soft', M @ S(w + .1, h + .1, .05), GOLD)
    def head(c, x, y, r, fur, ear, white, curl=0, suit=NAVY, tie=RED):
        el = lambda a, b, p, q, k, rot=0: (c.save(), c.translate(x + a * r, y + b * r), c.rotate(rot), c.scale(p * r, q * r), c.arc(0, 0, 1, 0, 7), c.restore(), c.set_source_rgb(*k), c.fill())
        c.set_source_rgb(*suit); c.rectangle(x - 1.15 * r, y + 1.05 * r, 2.3 * r, 3 * r); c.fill(); el(0, 1.25, .45, .55, white); tie and (c.set_source_rgb(*tie), c.rectangle(x - .14 * r, y + 1.35 * r, .28 * r, 1.4 * r), c.fill())
        el(0, 0, 1, .95, fur); [el(s_ * .98, .28, .26, .82, ear, -s_ * .12) for s_ in (1, -1)]; el(0, -.35, .20, .60, white); el(0, .42, .46, .36, white); el(0, .24, .17, .12, NOSE); [(el(s_ * .42, -.12, .21, .23, WHITE), el(s_ * .40, -.10, .10, .12, INK)) for s_ in (1, -1)]; c.set_source_rgb(*INK); c.set_line_width(.05 * r); c.arc(x, y + .42 * r, .22 * r, .4, 2.74); c.stroke()
        if curl: [el(a, -.88 + .12 * abs(a), .30, .28, rgb('E8E4DE')) for a in (-.5, -.2, .15, .48)]; [(c.set_source_rgb(*GOLD), c.set_line_width(.06 * r), c.arc(x + s_ * .42 * r, y - .12 * r, .31 * r, 0, 7), c.stroke()) for s_ in (1, -1)]
    def d(c): c.set_source_rgb(*rgb('BFE0F0' if key != 'c' else 'F2D9A8')); c.paint(); head(c, 256, 270, 135, FUR, FUR_D, FUR_W)
    def e(c): c.set_source_rgb(*rgb('F7D0DC')); c.paint(); head(c, 175, 235, 92, FUR, FUR_D, FUR_W); head(c, 350, 330, 88, rgb('B9B2AA'), rgb('8A8480'), rgb('F2EEE8'), 1, rgb('C8527A'), None)
    K.pic(('photo', key), d if key != 'mom' else e, M @ T(0, 0, .03) @ S(w, h, 1), 512, 614)
def boat(M, t=0.0, prop=0.0, flag=0.0, name=1):
    """A small motorboat along z, the bow at +z. People sit in it at hip .62."""
    w, r = WHITE, rgb('E8503A'); put('box', M @ T(0, .24, -.2) @ S(1.26, .10, 2.9), WOOD_D); [put('soft', M @ T(s * .64, .42, -.2) @ RZ(-s * .14) @ S(.10, .56, 3.0), w) for s in (1, -1)]; [put('soft', M @ T(s * .67, .52, -.2) @ RZ(-s * .14) @ S(.11, .14, 3.02), r) for s in (1, -1)]; put('soft', M @ T(0, .42, -1.68) @ S(1.36, .56, .10), w)
    for s in (1, -1): put('soft', M @ T(s * .36, .44, 1.72) @ RY(-s * .62) @ S(.10, .54, 1.24), w); put('soft', M @ T(s * .365, .54, 1.73) @ RY(-s * .62) @ S(.11, .14, 1.26), r)
    put('box', M @ T(0, .66, 1.42) @ S(1.0, .05, .7), w); put('box', M @ T(0, .92, 1.05) @ RX(-.5) @ S(1.1, .42, .03), rgb('BFE6F7'), .2); [put('soft', M @ T(0, .46, z) @ S(1.15, .07, .32), WOOD) for z in (-.95, .05)]; put('soft', M @ T(0, .10, -.1) @ S(.5, .2, 2.6), mix(w, INK, .2))
    E = M @ T(0, .72, -1.88); put('soft', E @ S(.34, .40, .30), rgb('3A4A7A')); put('soft', E @ T(0, -.45, -.02) @ S(.10, .60, .14), INK); P = E @ T(0, -.70, -.14) @ RZ(t * 40 * prop); [put('soft', P @ RZ(a) @ T(0, .13, 0) @ S(.09, .24, .02), GOLD) for a in (0, 2.09, 4.19)]
    put('cyl', M @ T(.5, 1.15, -1.6) @ S(.018, 1.0, .018), METAL); [put('box', M @ T(.5, 1.50, -1.68 - .13 * i) @ RY(.35 * math.sin(t * 14 * flag - i * 1.2)) @ S(.012, .26, .14), RED if i % 2 else WHITE) for i in range(4)]
    if name: K.pic('bname', lambda c: ctext(c, 'SHE FAST', 300, 74, 80, NAVY), M @ T(-.735, .37, -.3) @ RY(-math.pi / 2) @ RX(-.14) @ S(1.3, .21, 1), 600, 100)
def toys(x0, x1, z0, z1, n=211, seed=4, keep=None):
    r = np.random.default_rng(seed); cs = [rgb(c) for c in ('EE3B3B', 'FFC533', '4F9BE8', 'F08AC0', '6BC84F', 'FF7A2F', 'A06AE0')]
    for i in range(n):
        x, z, a, k = r.uniform(x0, x1), r.uniform(z0, z1), r.uniform(0, 6), i % 6; c = cs[int(r.integers(0, 7))]
        if keep and keep(x, z): continue
        M = T(x, 0, z) @ RY(a)
        if k == 0: put('ball', M @ T(0, .07, 0) @ S(.08), c)
        elif k == 1: put('soft', M @ T(0, .05, 0) @ S(.22, .05, .05), WHITE); [put('ball', M @ T(s * .11, .05, q) @ S(.045), WHITE) for s in (1, -1) for q in (.03, -.03)]
        elif k == 2: put('ball', M @ T(0, .07, 0) @ S(.09, .07, .11), cs[1]); put('ball', M @ T(0, .16, .06) @ S(.055), cs[1]); put('soft', M @ T(0, .15, .12) @ S(.05, .02, .06), cs[5])
        elif k == 3: put('cyl', M @ T(0, .03, 0) @ S(.09, .04, .09), rgb('D9964A')); put('cyl', M @ T(0, .06, 0) @ S(.095, .025, .095), rgb('6A3A22')); put('ball', M @ T(0, .08, 0) @ S(.09, .05, .09), rgb('E3A552'))
        elif k == 4: put('cyl', M @ T(0, .03, 0) @ S(.10, .05, .10), c); put('cyl', M @ T(0, .045, 0) @ S(.05, .05, .05), INK)
        else: put('soft', M @ T(0, .05, 0) @ S(.12, .10, .16), c); put('ball', M @ T(0, .10, .09) @ S(.05), c)
def duck_(M, s=1.0): y = rgb('FFD23F'); M = M @ S(s); put('ball2', M @ T(0, .16, 0) @ S(.20, .15, .24), y); put('ball2', M @ T(0, .36, .12) @ S(.125), y); put('soft', M @ T(0, .34, .26) @ S(.11, .04, .12), rgb('FF7A2F')); [put('ball', M @ T(s_ * .055, .40, .22) @ S(.022), INK) for s_ in (1, -1)]; put('cone', M @ T(0, .24, -.22) @ RX(-.9) @ S(.08, .16, .06), y)
def burger_(M, s=1.0): M = M @ S(s); put('cyl20', M @ T(0, .06, 0) @ S(.22, .10, .22), rgb('D9964A')); put('cyl20', M @ T(0, .13, 0) @ S(.245, .05, .245), rgb('6BC84F')); put('cyl20', M @ T(0, .18, 0) @ S(.23, .07, .23), rgb('6A3A22')); put('ball2', M @ T(0, .22, 0) @ S(.23, .15, .23), rgb('E3A552')); [put('soft', M @ T(.12 * math.cos(a), .345, .12 * math.sin(a)) @ S(.03, .015, .02), WHITE) for a in range(6)]
def mailtoy(M, s=1.0): M = M @ S(s); b = rgb('4F7FD0'); put('bell', M @ T(0, .20, 0) @ S(.13, .36, .10), b); put('ball2', M @ T(0, .46, 0) @ S(.11), SKIN); put('cyl20', M @ T(0, .56, 0) @ S(.12, .06, .12), rgb('27335C')); [put('ball', M @ T(q * .04, .47, .10) @ S(.018), INK) for q in (1, -1)]; put('soft', M @ T(.13, .20, .05) @ S(.12, .12, .05), WOOD_D); put('soft', M @ T(0, .42, .105) @ S(.05, .012, .01), INK)
def fan(M, a=0.0): put('cyl', M @ T(0, .35, 0) @ S(.03, .7, .03), INK); put('cyl20', M @ S(.16, .14, .16), GOLD); [put('soft', M @ T(0, -.02, 0) @ RY(a + i * math.pi / 2) @ T(.62, 0, 0) @ RX(.15) @ S(.95, .025, .24), WOOD) for i in range(4)]
# ---------- the crew ----------
TODD = dict(skin='D9A074', hair='2A1E1A', top='3A4A6A', legs='4A4E62', style='bald', stache=True, wide=1.42)
def todd(M, t, **k): return person(M @ S(1.30), t, **{**TODD, **k})
def doris(M, t, **k): H_ = person(M @ S(.86), t, **{**OLDLADY, **k}); specs(H_); return H_
def bisc(M, t, **k):
    """The neighbor. apron, or pj (pajamas and a nightcap)."""
    ap, pj = k.pop('apron', 0), k.pop('pj', 0); H_ = suitdog(M, t, **{**(dict(suit=rgb('8FB8E8'), tie=None) if pj else {}), **k}); B = M @ T(0, k.get('hip', .52), 0) @ RX(k.get('lean', 0))
    if ap: put('soft', B @ T(0, .06, .19) @ S(.30, .42, .03), WHITE); put('soft', B @ T(0, .33, .185) @ RX(-.14) @ S(.20, .20, .03), WHITE); put('ball', B @ T(0, .06, .21) @ S(.05, .045, .01), RED)
    if pj: [put('ball', B @ T(0, .10 + .12 * i, .19 - .012 * i) @ S(.018), WHITE) for i in range(3)]; nightcap(H_ @ T(0, .13, -.02) @ S(.62))
    return H_
MUMC = dict(fur=rgb('B9B2AA'), white=rgb('F2EEE8'), ear=rgb('8A8480'), suit=rgb('C8527A'), tie=None)
def mum(M, t, **k):
    H_ = suitdog(M @ S(.80), t, **{**MUMC, **k}); B = M @ S(.80) @ T(0, k.get('hip', .52), 0) @ RX(k.get('lean', 0)); [put('ball', B @ T(.12 * math.sin(a), .43 - .03 * math.cos(a), .02 + .13 * math.cos(a)) @ S(.026), WHITE, .3) for a in np.linspace(-1.5, 1.5, 9)]; [put('rock', H_ @ T(x, y, z) @ S(.075), rgb('E8E4DE')) for x, y, z in ((0, .17, -.02), (.09, .15, -.02), (-.09, .15, -.02), (.05, .20, -.06), (-.05, .20, -.06))]; [ring(H_ @ T(s * .07, .045, .185), .054, .009, GOLD) for s in (1, -1)]; return H_
def dm(k, t): return .9 if talk(k, t, 'flat', 'yell', 'flat') == 'yell' else .1
def philface(M, t, k=None, s=1.0, eye=1.0, mz=0.0): """Phil is whatever has these glasses and this mustache."""; m = talk(k, t, 'flat', 'open', 'flat') if k else 'flat'; [ring(M @ T(q * .13 * s, .06 * s, .02), .095 * s, .02 * s, INK) for q in (1, -1)]; [(put('ball', M @ T(q * .13 * s, .06 * s, .01) @ S(.075 * s, .075 * s * eye, .03 * s), WHITE), put('ball', M @ T(q * .13 * s, .06 * s, .04 * s) @ S(.03 * s, .03 * s * min(1, eye), .02 * s), INK)) for q in (1, -1)]; [put('soft', M @ T(q * .075 * s, -.09 * s - .02 * (mz > 0), .03 + mz) @ RZ(-q * .3) @ S(.17 * s, .07 * s, .05 * s), rgb('3A2A22')) for q in (1, -1)]; put('soft', M @ T(0, -.17 * s - .02 * (mz > 0), .02 + mz) @ S(.13 * s, (.09 if m == 'open' else .018) * s, .03), rgb('7A1F2B') if m == 'open' else INK)
def label(M, a, b, s=1.0): K.pic(('lab', a, b), lambda c: (ctext(c, a, 400, 120, 140, rgb('FFD23F'), stroke=30), ctext(c, b, 400, 215, 72, WHITE, stroke=22)), M @ S(1.4 * s, .42 * s, 1), 800, 240, 1.0)
# ---------- places ----------
def counter(x0, x1, z, col, top=WOOD_D): n = round((x1 - x0) / .9); [put('soft', T(x0 + .45 + .9 * i, .44, z) @ S(.88, .88, .62), col) for i in range(n)]; [put('soft', T(x0 + .45 + .9 * i, .70, z + .32) @ S(.25, .03, .03), METAL) for i in range(n)]; put('soft', T((x0 + x1) / 2, .91, z) @ S(x1 - x0 + .1, .06, .70), top)
def stove(x, z): put('soft', T(x, .46, z) @ S(.80, .93, .66), rgb('EDEFF4')); put('box', T(x, .945, z) @ S(.78, .02, .62), INK); put('soft', T(x, .45, z + .34) @ S(.58, .42, .02), rgb('3A4050')); [put('cyl', T(x - .27 + .18 * i, .80, z + .34) @ RX(math.pi / 2) @ S(.035, .04, .035), INK) for i in range(4)]
def windowf(x, y, z, w, h, sky=rgb('8FD0F0'), e=.7): put('box', T(x, y, z) @ S(w + .14, h + .14, .05), WHITE); put('box', T(x, y, z + .03) @ S(w, h, .02), sky, e); put('box', T(x, y, z + .045) @ S(.04, h, .02), WHITE); put('box', T(x, y, z + .045) @ S(w, .04, .02), WHITE)
def gkitchen(t, ev=0):
    """His kitchen. The stove is in the middle, z = -1.7."""
    room(W1, rgb('C98F55'), -2.2); counter(-3.1, -.4, -1.75, rgb('8FC8B8')); counter(.4, 3.1, -1.75, rgb('8FC8B8')); stove(0, -1.72); [put('soft', T(x, 2.15, -2.0) @ S(.95, .80, .38), rgb('8FC8B8')) for x in (-2.4, -1.4)]; windowf(1.5, 1.80, -2.13, 1.3, 1.0); toastr(T(-1.0, .94, -1.75)); put('soft', T(-3.4, 1.0, -1.6) @ S(.95, 2.0, .8), WHITE)
def dkitchen(t):
    """The neighbor's kitchen, bare: one pan, one plate."""
    room(rgb('CFE0F2'), rgb('D8B080'), -2.2); counter(-2.2, -.4, -1.75, WHITE); counter(.4, 2.2, -1.75, WHITE); stove(0, -1.72); put('cyl20', T(.9, .95, -1.7) @ S(.17, .02, .17), WHITE); put('box', T(-1.3, 1.95, -2.13) @ S(.5, .6, .01), mix(rgb('CFE0F2'), WHITE, .5))
def winwall(col, y0=.95, y1=2.15, w=1.7, night=0):
    """An outside wall in the plane z = 0 with a real hole in it: look through it to z < 0."""
    put('box', T(0, y0 / 2 - .3, 0) @ S(14, y0 + .6, .16), col); put('box', T(0, (y1 + 5) / 2, 0) @ S(14, 5 - y1, .16), col); [put('box', T(s * (w / 2 + 3.5), (y0 + y1) / 2, 0) @ S(7, y1 - y0, .16), col) for s in (1, -1)]; [put('box', T(0, .3 + .32 * i, .085) @ S(14, .02, .02), mix(col, INK, .12)) for i in range(12) if not y0 - .1 < .3 + .32 * i < y1 + .1]
    [put('box', T(s * w / 2, (y0 + y1) / 2, .06) @ S(.10, y1 - y0 + .1, .16), WHITE) for s in (1, -1)]; put('box', T(0, y1, .06) @ S(w + .2, .10, .16), WHITE); put('box', T(0, y0 - .02, .12) @ S(w + .3, .08, .28), WHITE)
def garage(t, board=1):
    room(rgb('8A93A8'), rgb('8A8A92'), -2.6); [put('soft', T(x, 1.0, -2.3) @ S(.05, 2.0, .4), METAL) for x in (-3.4, -1.9)]; [put('soft', T(-2.65, y, -2.3) @ S(1.6, .05, .45), WOOD) for y in (.4, 1.0, 1.6)]; [put('soft', T(-3.2 + .36 * i, y + .17, -2.3) @ S(.26, .28, .28), rgb(c)) for y, cs in ((.4, 'E0563F 4F9BE8 F2C14E 6BC84F'), (1.0, 'F2C14E C8A8E0 E0563F'), (1.6, '4F9BE8 6BC84F F08AC0 F2C14E')) for i, c in enumerate(cs.split())]; ladder(T(3.0, 0, -2.25) @ RX(-.08), 2.4); put('cyl', T(0, 3.6, .3) @ S(.012, 1.3, .012), INK); put('cone20', T(0, 2.95, .3) @ S(.30, .22, .30), rgb('3F8A5A')); put('ball', T(0, 2.86, .3) @ S(.09), rgb('FFF6C8'), 1.0)
    if board:
        put('soft', T(.3, 1.85, -2.52) @ S(2.5, 1.25, .06), WOOD); put('box', T(.3, 1.85, -2.485) @ S(2.38, 1.13, .02), rgb('D9A86A'))
        def d(c):
            c.set_source_rgb(*rgb('D9A86A')); c.paint(); P = [(130, 110), (150, 380), (460, 240), (770, 100), (800, 390)]; c.set_source_rgb(*RED); c.set_line_width(7); [(c.move_to(*P[2]), c.line_to(*p), c.stroke()) for p in P]; Q = ('HOUSE', 'DOG', None, '11 STEPS', '3 AM')
            for (x, y), s in zip(P, Q):
                if s: c.set_source_rgb(1, 1, 1); c.rectangle(x - 105, y - 55, 210, 110); c.fill(); ctext(c, s, x, y + 18, 50, INK)
            x, y = P[2]; c.set_source_rgb(1, 1, 1); c.rectangle(x - 95, y - 130, 190, 260); c.fill(); c.set_source_rgb(*STEEL); c.rectangle(x - 42, y - 110, 84, 100); c.fill(); c.set_source_rgb(*INK); [(c.rectangle(x - 28 + 22 * i, y - 95, 11, 68), c.fill()) for i in range(3)]; c.set_source_rgb(*WOOD); c.rectangle(x - 13, y - 10, 26, 110); c.fill()
        K.pic('board', d, T(.3, 1.85, -2.47) @ S(2.38, 1.13, 1), 920, 480)
def ctable(M=T(0, 0, .2), left=9): put('soft', M @ T(0, .74, 0) @ S(2.0, .07, .95), WOOD); [put('box', M @ T(x, .36, z) @ S(.07, .72, .07), WOOD_D) for x in (-.9, .9) for z in (-.38, .38)]; left is not None and lasagna(M @ T(0, .775, 0), left)
YX = 3.9; FZ = -1.15
def street(t, night_=1, lit=(0, 0), boat_=None, mail=1, smash=0):
    """Both houses from the front: his is yellow (x = -3.9), the dog's is blue (x = 3.9). Driveways at x = -.9 and x = 7.6, the road at z = 5."""
    lawn(GRASS if not night_ else mix(GRASS, rgb('3A6A9A'), .25)); put('box', T(0, .004, 6.2) @ S(90, .02, 4), rgb('555B6B')); [put('box', T(-20 + 3 * i, .02, 6.2) @ S(1.4, .02, .14), WHITE) for i in range(16)]; put('box', T(0, .03, 3.9) @ S(90, .08, .6), rgb('D9D4C8')); [put('box', T(x, .014, .8) @ S(2.2, .03, 7.0), rgb('C4C0BC')) for x in (-7.9, 7.9)]
    house(T(-YX, 0, -6.5), rgb('FFD98A'), lit=lit[0]); house(T(YX, 0, -6.5), rgb('BBD8F2'), rgb('4B5A7A'), RED, lit=lit[1]); house(T(-13.6, 0, -7), rgb('F6B7B0'), rgb('7A5A8A')); house(T(14.8, 0, -7), rgb('CDE8B5'), rgb('A8553F')); [put('box', T(x, .012, -.2) @ S(1.1, .03, 7.6), rgb('D9D4C8')) for x in (-YX, YX)]
    [fence(a, b, 0, along_z=True) for a, b in ((-3.6, 3.2),)]; tree(T(-1.9, 0, -3.6)); tree(T(9.9, 0, -3), 1.0, kind=1); tree(T(1.6, 0, -9), 1.5, kind=1); [bush(T(x, 0, -3.5), s=.8) for x in (-5.8, -2.6, 2.2, 5.6)]
    for x in (-6.3, 6.3) if mail else (): put('box', T(x, .5, 3.4) @ S(.08, 1.0, .08), WOOD_D); put('soft', T(x, 1.08, 3.4) @ S(.24, .24, .44), rgb('4F7FD0')); put('soft', T(x + .14, 1.16, 3.45) @ S(.03, .18, .05), RED)
    if night_: put('ball2', T(-9, 13, -40) @ S(2.4), rgb('FFF6D0'), 1.0); stars(60, y=(9, 34))
    else: cloud(-9, 13, -38, 1.2); cloud(8, 15, -40, 1.4)
def fdoor(t, ang=0.0, flap=0.0, wall=W2, back_=0):
    """The dog's front door (red) in a wall at z = 0, with a flap in it, .50 wide. The front looks to +z. ang opens it inward. Returns the matrix that swings with it."""
    [put('box', T(s * 4.55, 1.6, 0) @ S(8, 3.4, .12), wall) for s in (1, -1)]; put('box', T(0, 2.85, 0) @ S(1.2, 1.2, .12), wall); [put('box', T(s * .60, 1.1, .02) @ S(.10, 2.25, .18), WHITE) for s in (1, -1)]; put('box', T(0, 2.25, .02) @ S(1.3, .10, .18), WHITE)
    D_ = T(-.55, 0, 0) @ RY(ang) @ T(.55, 0, 0); r = RED; put('box', D_ @ T(0, 1.46, 0) @ S(1.08, 1.46, .07), r); [put('box', D_ @ T(s * .42, .37, 0) @ S(.24, .74, .07), r) for s in (1, -1)]; put('box', D_ @ T(0, .03, 0) @ S(1.08, .06, .07), r); [put('soft', D_ @ T(0, 1.55, z) @ S(.7, .9, .02), mix(r, INK, .12)) for z in (.045, -.045)]; [put('ball', D_ @ T(.42, 1.02, z) @ S(.05), GOLD) for z in (.09, -.09)]; [put('box', D_ @ T(s * .31, .40, 0) @ S(.05, .70, .10), WHITE) for s in (1, -1)]; put('box', D_ @ T(0, .74, 0) @ S(.66, .05, .10), WHITE)
    if flap is not None: put('box', D_ @ T(0, .70, 0) @ RX(flap) @ T(0, -.31, 0) @ S(.56, .60, .025), rgb('E8ECF4'))
    return D_
def living(t, full=0, toy=1, couch=1, a=0.0, lamp=1, keep=None, wall=W2, fan_=1, rug=1, mess=0):
    """The dog's living room. Empty: only toys and the pale patches where the pictures were. full: with everything back in it."""
    room(wall, rgb('D8B080'), -3.0); [put('box', T(x, 1.6, -2.94) @ S(w, h, .01), mix(wall, WHITE, .45)) for x, w, h in ((-1.3, .62, .72), (0.0, .62, .72), (1.3, .62, .72))] if not full or mess else [photo_(T(x, 1.75, -2.93), k) for x, k in ((-1.3, 'a'), (0, 'mom'), (1.3, 'c'))]
    [K.pic(('side', wall), lambda c: (c.set_source_rgb(*wall), c.paint()), T(x, 2.6, 1.0) @ RY(-s * math.pi / 2) @ S(8, 5.4, 1), 64, 64) for x, s in ((-5.7, -1), (4.75, 1))]; door_(T(-3.6, 0, -2.95), rgb('EDEFF4')); windowf(3.4, 1.75, -2.93, 1.2, 1.2, rgb('27407A') if t < A('e1') else rgb('8FD0F0'), .8)
    if fan_: fan(T(0, 3.05, FZ), a)
    if full:
        rug and put('soft', T(0, .012, .2) @ S(4.2, .02, 2.4), rgb('E0705A')); rug and put('soft', T(0, .016, .2) @ S(3.8, .02, 2.0), rgb('F2C98A')); couch and sofa_(T(0, 0, -1.5)); flamp(T(-1.65, 0, -1.7) @ (RZ(1.45) if mess else T()), lamp); telly(T(2.7, 0, -1.7) @ RY(-.5)); pottedplant(T(1.6, 0, -1.9) @ (RZ(-1.5) if mess else T()), t, eyes=False); toastr(T(2.5, .5, -1.4) @ RY(-.5))
    if toy: toys(-4.2, 4.2, -2.4, 3.2, 211, 4, keep)
def hallv(t, open_=0.0, phil=None, wheel=0.0, eye=1.0, look=0):
    """The end of a dark hall: a steel door, 2.3 high. phil: the line he talks in, or 1."""
    room(rgb('9FB4CE'), rgb('B89060'), -1.6); [put('box', T(s * 1.75, 1.6, .5) @ S(.1, 3.6, 5), rgb('9FB4CE')) for s in (1, -1)]; put('soft', T(0, 1.2, -1.52) @ S(1.95, 2.5, .10), rgb('5A6478')); st = rgb('A8B2C4')
    if open_: put('box', T(0, 1.15, -1.46) @ S(1.6, 2.25, .02), rgb('FFF2C0'), 1.0)
    D_ = T(-.82, 0, -1.40) @ RY(-1.9 * open_) @ T(.82, 0, 0); put('soft', D_ @ T(0, 1.17, 0) @ S(1.64, 2.3, .16), st); [put('ball', D_ @ T(x, y, .09) @ S(.045), mix(st, INK, .25)) for x in (-.70, .70) for y in (.2, .6, 1.0, 1.4, 1.8, 2.15)]
    W_ = D_ @ T(0, .78, .14) @ RZ(wheel); ring(W_, .26, .05, mix(st, INK, .35), 14); [put('cyl', W_ @ RZ(q) @ S(.022, .5, .022), mix(st, INK, .35)) for q in (0, math.pi / 3, 2 * math.pi / 3)]; put('ball', W_ @ S(.07), GOLD)
    if phil: philface(D_ @ T(0, 1.55, .10), t, phil if isinstance(phil, str) else None, 1.55, eye); [put('cyl', D_ @ along((s * .80, 1.2, .05), (s * 1.02, .95, .25), .05), st) for s in (1, -1)]; [put('ball', D_ @ T(s * 1.02, .95, .25) @ S(.075), SKIN) for s in (1, -1)]
    return D_
def glounge(t, tags=0, wall=W1):
    """Greg's living room, everything in it is borrowed. tags: how many labels can be seen."""
    room(wall, rgb('B9794A'), -2.6); sofa_(T(0, 0, -1.3)); flamp(T(-1.55, 0, -1.6)); telly(T(2.5, 0, -1.5) @ RY(-.5)); ladder(T(-2.9, 0, -2.2) @ RX(-.08), 2.3); grill(T(-2.3, 0, -.9)); toastr(T(2.4, .5, -1.2) @ RY(-.5)); windowf(-1.3, 1.95, -2.53, 1.2, .9); pottedplant(T(1.55, 0, -1.8), t, eyes=False); put('soft', T(0, .012, .1) @ S(3.6, .02, 1.9), rgb('E0705A'))
    TG = [T(-2.9, 1.3, -2.05), T(-2.3, .78, -.52), T(2.4, .5, -1.2) @ RY(-.5) @ T(0, .10, .11), T(2.32, .98, -1.40) @ RY(-.5), T(-1.55, 1.52, -1.32), T(.62, .84, -1.50)]; [tagb(m @ RZ(.08 * (-1) ** i), 1.15) for i, m in enumerate(TG[:tags])]

def lay(p, up, fwd, piv=.95):
    """Puts a standing figure anywhere: up is where the head points, fwd where the belly looks, piv the height that lands on p."""
    u = np.array(up, float); u /= np.linalg.norm(u); f = np.array(fwd, float); f -= u * f.dot(u); f /= np.linalg.norm(f); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = np.cross(u, f), u, f, p; return m @ T(0, -piv, 0)
def robetag(M, name=0, up=0.0, s=1.0): """The label in the back of his collar; M is his hip."""; Q = M @ T(0, .47, -.155) @ RX(-.35 - up) @ S(s); put('soft', Q @ T(0, .035, 0) @ S(.10, .085, .010), WHITE); name and K.pic('rtag', lambda c: ctext(c, 'BISCUIT', 256, 170, 120, RED), Q @ T(0, .035, -.007) @ RY(math.pi) @ S(.095, .05, 1), 512, 270)
def hang(t, x=0.0, y=1.95, z=FZ, roll=.75, a=.05, spin=0.0, sp=1, top=2.98, **k):
    """Greg under the fan, by his belly, the head to +x, a spatula in his hand."""
    q = a * math.sin(t * 1.7); M = T(0, 0, 0) if not spin else T(0, 0, z) @ RY(spin) @ T(0, 0, -z); up = (math.cos(q), math.sin(q), 0); f = (0, -math.cos(roll), math.sin(roll)); G = M @ lay((x, y, z), up, f, .92); kw = dict(hands=((.30, 1.02, .52), (-.28, .92, .44)), feet=((.16, .10, -.12), (-.14, .02, .06)), nod=-.45, yaw=0.0, eye=1.15, brow=.7, mouth='wobble', sweat=True); kw.update(k); H_ = you(G, t, **kw)
    put('cyl', M @ along((x, y + .12, z), (0, top, z), .022), mix(ROBE, INK, .18)); put('cyl', G @ T(0, .90, 0) @ S(.262, .075, .212), mix(ROBE, INK, .22)); robetag(G @ T(0, .80, 0)); sp and spat(G @ T(*kw['hands'][0]) @ RX(.5) @ RZ(-.3), 0); return G
def snooze(t, M=None, eye=0.0, mouth=.0, phil=0, smile=1, **k):
    """The dog asleep on the couch, the head to +x."""
    M = M if M is not None else lay((-.10, .70, -1.36), (1, .10, 0), (0, .42, .92), .52); H_ = bisc(M, t, pj=1, eye=eye, mouth=mouth, smug=smile, **{**dict(hands=((.12, .72, .20), (-.12, .68, .20)), feet=((.10, -.02, .05), (-.10, .02, .02))), **k}); return H_
def zzz(M, t): [K.pic('zz', lambda c: ctext(c, 'Z', 64, 100, 110, WHITE, stroke=14), M @ T(.22 * q + .05 * math.sin(t * 3 + i), .62 * q, 0) @ S(.12 + .16 * q), 128, 128, 1.0) for i in range(3) for q in (((t * .45 + i / 3) % 1),)]
def seat_(f, M, t, y=.48, **k): """Somebody on a seat whose top is at y."""; return f(M, t, **{**dict(hip=y + .10, feet=((.13, 0, .42), (-.13, 0, .42)), hands=((.20, y + .20, .34), (-.20, y + .20, .34))), **k})
