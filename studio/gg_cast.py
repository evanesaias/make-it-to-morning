"""The cast and props of the comedy channel. "You" lives in a mint bathrobe, white socks and orange slides. The dog is a caramel beagle who can stand up when there is business to do."""
from g3d import *
K = Kit()
SKIN, ROBE, ROBE_D, SOCK, SLIDE, HAIR, SHIRT, SHORT = [rgb(x) for x in ('F2B98C', '7FE0BE', '55BFA0', 'FFFFFF', 'FF7A2F', '7A3B22', 'FFFFFF', 'F05A6E')]
FUR, FUR_D, FUR_W, NOSE = rgb('D98A45'), rgb('8A4B22'), rgb('FFF4E4'), rgb('241A1E')
GRASS, WOOD, WOOD_D, WHITE, INK, GOLD, RED, NAVY = [rgb(x) for x in ('6BC84F', 'C98F55', '8A5A34', 'FBF7EE', '1D1B2A', 'FFC533', 'EE3B3B', '27335C')]
put, FONT = K.put, 'Lilita One'
def ik(a, b, l1, l2, pole):
    """Where the elbow or knee goes."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = max(1e-4, np.linalg.norm(d)); u = d / L; L2 = min(L, (l1 + l2) * .999); x = (l1 * l1 - l2 * l2 + L2 * L2) / (2 * L2); h = math.sqrt(max(0, l1 * l1 - x * x)); p = np.array(pole, float); p = p - u * p.dot(u); p /= max(1e-6, np.linalg.norm(p)); return a + u * x + p * h, a + u * L2
def limb(M, a, b, l1, l2, pole, r, c1, c2, r2=None):
    e, b = ik(a, b, l1, l2, pole); r2 = r2 or r * .86; put('cyl', M @ along(a, e, r), c1); put('cyl', M @ along(e, b, r2), c2); put('ball', M @ T(*e) @ S(r), c1); return b
def ctext(c, s, x, y, size, col, font=FONT, stroke=0, sc=INK):
    c.select_font_face(font); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e[2] / 2 - e[0], y); c.text_path(s)
    if stroke: c.set_source_rgb(*sc); c.set_line_width(stroke); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
# ---------- faces ----------
def face_you(c, brow, by, eye, lx, ly, mouth, sweat, beard, tear):
    """A 512 x 512 face. brow: tilt (+ worried, - angry); by: how high; eye: open 0..1.4; mouth: name."""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if beard: c.set_source_rgb(*mix(HAIR, SKIN, .15)); c.move_to(60, 250); c.curve_to(80, 330, 150, 300, 256, 318); c.curve_to(362, 300, 432, 330, 452, 250); c.line_to(452, 512); c.line_to(60, 512); c.close_path(); c.fill()
    for s in (-1, 1):
        x, y, r = 256 + s * 84, 226, 44
        c.save(); c.translate(x, y); c.scale(1, max(.10, min(1.25, eye))); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        if eye > .3: c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip(); c.arc(x + lx * 20, y + ly * 20, 17 if eye < 1.15 else 11, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill(); c.restore()
        if eye < .75: c.save(); c.rectangle(x - r - 6, y - r - 6, 2 * r + 12, (2 * r) * (1 - eye) * .62 + 6); c.clip(); c.arc(x, y, r + 4, 0, 2 * math.pi); c.set_source_rgb(*mix(SKIN, HAIR, .16)); c.fill(); c.restore()
        c.move_to(x - s * 44, y - 70 - by - brow * 26); c.line_to(x + s * 46, y - 70 - by + brow * 26); c.set_source_rgb(*HAIR); c.set_line_width(25); c.stroke()
    m = mouth; y = 392; c.set_source_rgb(*INK); c.set_line_width(14)
    if m == 'flat': c.move_to(206, y); c.line_to(306, y); c.stroke()
    elif m == 'smile': c.move_to(186, y - 12); c.curve_to(216, y + 34, 296, y + 34, 326, y - 12); c.stroke()
    elif m == 'sad': c.move_to(194, y + 22); c.curve_to(220, y - 24, 292, y - 24, 318, y + 22); c.stroke()
    elif m == 'wobble': c.move_to(186, y); [c.curve_to(196 + 35 * i, y - 26 * (-1) ** i, 211 + 35 * i, y - 26 * (-1) ** i, 221 + 35 * i, y) for i in range(4)]; c.stroke()
    elif m in ('open', 'yell', 'grin', 'grit'):
        w, h = dict(open=(44, 46), yell=(70, 66), grin=(92, 44), grit=(80, 28))[m]; c.save(); c.translate(256, y + 6); c.scale(w, h)
        if m == 'grin': c.move_to(-1, -.7); c.curve_to(-.8, 1.3, .8, 1.3, 1, -.7); c.close_path()
        elif m == 'grit': c.rectangle(-1, -1, 2, 2)
        else: c.arc(0, 0, 1, 0, 2 * math.pi)
        c.restore(); c.set_source_rgb(*(rgb('7A1F2B') if m in ('open', 'yell') else (1, 1, 1))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
        if m in ('grin', 'grit'): c.set_line_width(5); [(c.move_to(256 + i * w / 2.6, y + 6 - h * .8), c.line_to(256 + i * w / 2.6, y + 6 + h * (.8 if m == 'grit' else .55)), c.stroke()) for i in (-2, -1, 0, 1, 2) if m == 'grit' or abs(i) < 2]
    elif m in ('yawn', 'yawn1'):   # GG13: a yawn that eats half the face; yawn1 is the way there
        w, h, cy = (96, 104, 392) if m == 'yawn' else (50, 62, 396); P = lambda: (c.save(), c.translate(256, cy), c.scale(w, h), c.arc(0, 0, 1, 0, 2 * math.pi), c.restore()); P(); c.set_source_rgb(*rgb('4A101C')); c.fill(); c.save(); P(); c.clip(); c.save(); c.translate(256, cy + h * .92); c.scale(w * .72, h * .62); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*rgb('F0708A')); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(256 - w * .62, cy - h, w * 1.24, h * .34); c.fill(); c.set_source_rgb(*rgb('C8405A')); c.save(); c.translate(256, cy - h * .52); c.scale(w * .13, h * .20); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill(); c.restore(); P(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    if sweat: [(c.move_to(x, y0 - 34), c.curve_to(x + 26, y0 + 4, x + 14, y0 + 26, x, y0 + 26), c.curve_to(x - 14, y0 + 26, x - 26, y0 + 4, x, y0 - 34), c.set_source_rgb(*rgb('7FD6FF')), c.fill_preserve(), c.set_source_rgb(1, 1, 1), c.set_line_width(5), c.stroke()) for x, y0 in ((66, 150), (452, 190))]
    if tear: [(c.set_source_rgb(*rgb('7FD6FF')), c.set_line_width(26), c.move_to(256 + s * 92, 276), c.line_to(256 + s * 100, 470), c.stroke()) for s in (-1, 1)]
def you(M, t=0.0, hands=((.30, .78, .06), (-.30, .78, .06)), feet=((.11, 0, 0), (-.11, 0, 0)), hip=.80, lean=0.0, yaw=0.0, nod=0.0, tilt=0.0, brow=.0, by=0, eye=1.0, look_=(0, 0), mouth='flat', sweat=False, beard=False, tear=False, tie=False, robe=ROBE, breath=True, hat=None):
    """Hands and feet are given in his own space: x to his left, y up, z forward."""
    b = .006 * math.sin(t * 5) if breath else 0; B = M @ T(0, hip, 0) @ RX(lean); D = mix(robe, INK, .18)
    for s, f in zip((1, -1), feet):
        a = at(T(0, hip, 0) @ RX(lean * .3), (s * .09, -.02, 0)); an = (f[0], f[1] + .10, f[2]); limb(M, a, an, .37, .37, (0, 0, 1), .058, SKIN, SKIN); put('cyl', M @ along((an[0], an[1] + .13, an[2]), (an[0], an[1] - .03, an[2]), .060), SOCK); put('soft', M @ T(f[0], f[1] + .055, f[2] + .055) @ S(.115, .085, .25), SOCK); put('soft', M @ T(f[0], f[1] + .018, f[2] + .055) @ S(.135, .036, .29), SLIDE); put('soft', M @ T(f[0], f[1] + .078, f[2] + .085) @ S(.140, .062, .10), SLIDE)
    put('bell2', B @ T(0, -.14, 0) @ S(.265, .46, .215), robe); put('bell', B @ T(0, .26, 0) @ S(.225, .46, .165), robe); put('ball', B @ T(0, .46, 0) @ S(.18, .07, .13), robe); put('cyl', B @ T(0, .06, 0) @ S(.232, .065, .182), D)
    put('taper', B @ RX(-.17) @ T(0, .33, .135) @ S(.13, .34, .05), SHIRT); [put('soft', B @ T(s * .055, .33, .158) @ RX(-.17) @ RZ(s * .20) @ S(.055, .40, .035), D) for s in (1, -1)]; [put('soft', B @ T(.05 + .03 * i, -.06 - .02 * i, .20) @ RZ(.2 - .4 * i) @ S(.03, .18, .02), D) for i in (0, 1)]
    if tie: put('soft', B @ RX(-.15) @ T(0, .44, .175) @ S(.06, .05, .04), RED); put('taper', B @ RX(-.15) @ T(0, .28, .185) @ RX(math.pi) @ S(.085, .28, .025), RED)
    for s, h in zip((1, -1), hands):
        a = at(T(0, hip, 0) @ RX(lean), (s * .215, .42 + b, 0)); put('ball', M @ T(*a) @ S(.075), robe); e = limb(M, a, h, .27, .26, (s * .55, -.8, -.45), .064, robe, robe, .060); put('ball', M @ T(*e) @ S(.062), SKIN); put('cyl', M @ T(*e) @ T(0, 0, 0) @ S(.001), SKIN)
    N = B @ T(0, .52 + b, 0); put('cyl', N @ S(.06, .12, .06), SKIN); Hd = N @ RY(yaw) @ RX(nod) @ RZ(tilt) @ T(0, .25, .01); head_you(Hd, brow, by, eye, look_, mouth, sweat, beard, tear, t, hat); return Hd
def head_you(Hd, brow=0, by=0, eye=1, look_=(0, 0), mouth='flat', sweat=False, beard=False, tear=False, t=0, hat=None):
    blink = 0.0 if eye and (t % 3.1) < .10 and .4 < eye < 1.2 else eye; q = (round(brow, 1), int(round(by / 4) * 4), round(blink, 1), round(look_[0], 1), round(look_[1], 1), mouth, sweat, beard, tear)
    put('ball2', Hd @ S(.225, .245, .215), SKIN); [put('ball', Hd @ T(s * .222, -.01, -.01) @ S(.035, .055, .04), SKIN) for s in (1, -1)]; put('ball', Hd @ T(0, -.035, .225) @ S(.038, .045, .045), mix(SKIN, RED, .18))
    for x, y, z, r in ((0, .235, -.02, .115), (.10, .205, .05, .085), (-.10, .205, .05, .085), (.16, .13, -.06, .09), (-.16, .13, -.06, .09), (0, .14, -.15, .13), (.09, .02, -.17, .10), (-.09, .02, -.17, .10), (.02, .29, .03, .07), (-.05, .28, -.05, .08)): put('rock', Hd @ T(x, y, z) @ RY(x * 9) @ S(r), HAIR)
    if beard: [put('rock', Hd @ T(x, y, z) @ S(r), HAIR) for x, y, z, r in ((0, -.24, .10, .10), (.10, -.20, .08, .08), (-.10, -.20, .08, .08), (.05, -.33, .08, .06))]
    K.pic(('you',) + q, lambda c: face_you(c, *q), Hd @ S(.229, .249, .221), face=True)
# ---------- the dog ----------
def doghead(D, eye=1.0, brow=0.0, look_=(0, 0), mouth=0.0, glasses=False, ears=0.0, fur=FUR, ear=FUR_D, tongue=False, up=0.0, white=FUR_W, smug=False):
    put('ball2', D @ S(.165, .155, .165), fur); put('taper', D @ T(0, .02, .148) @ S(.07, .22, .03), white) if white else None; J = D @ T(0, -.045, .15)
    put('soft', J @ T(0, .012, .055) @ S(.155, .085, .19), white or fur); put('soft', J @ RX(mouth * .55) @ T(0, -.042, .042) @ S(.125, .038, .155), mix(white or fur, INK, .10)); put('soft', J @ T(0, .055, .145) @ S(.068, .050, .05), NOSE)
    if tongue: put('soft', J @ RX(mouth * .55) @ T(.02, -.045, .125) @ RX(.5) @ S(.055, .018, .12), rgb('FF7C93'))
    if smug: [put('soft', J @ T(s * .07, -.008, .10) @ RZ(s * .7) @ S(.05, .014, .03), NOSE) for s in (1, -1)]
    for s in (1, -1):
        E = D @ T(s * .070, .045, .140); put('ball', E @ S(.044, .050 * max(.12, min(eye, 1.15)), .030), (1, 1, 1)); put('ball', E @ T(look_[0] * .016, look_[1] * .016 * eye, .020) @ S(.022, .026 * max(.15, min(1, eye)), .016), INK)
        if eye < .8: put('soft', E @ T(0, .050 * (.30 + .6 * eye) * .9, .008) @ S(.105, .05 * (1.1 - eye) + .02, .058), mix(fur, INK, .08))
        put('soft', E @ T(0, .078 + up * .02, .004) @ RZ(-s * brow * .5) @ S(.075, .020, .030), ear); put('soft', D @ T(s * .150, .080, -.02) @ RZ(s * (.32 + ears)) @ T(s * .012, -.105, 0) @ S(.045, .23, .125), ear)
        if glasses: ring(E @ T(0, -.002, .034), .054, .008, INK)
    if glasses: put('cyl', D @ along((-.022, .048, .178), (.022, .048, .178), .007), INK)
def ring(M, r, w, col, n=10): [put('box', M @ RZ(2 * math.pi * i / n) @ T(0, r, 0) @ S(2 * r * math.tan(math.pi / n) * 1.12, w, w), col) for i in range(n)]
def dog(M, t=0.0, squat=0.0, yaw=0.0, nod=0.0, tilt=0.0, walk=None, wag=1.0, collar=RED, **h):
    """On four legs. squat 0..1: he sits back over the lawn."""
    fur, white = h.get('fur', FUR), h.get('white', FUR_W); w = white or fur; tr = .006 * math.sin(t * 42) * squat; y = .40 - .10 * squat; B = M @ T(tr, y, -.02 * squat) @ RX(-.62 * squat)
    put('ball2', B @ S(.165, .165, .30), fur); put('ball', B @ T(0, -.03, .17) @ S(.145, .15, .14), w); put('ball', B @ T(0, .01, -.17) @ S(.150, .155, .15), fur)
    if white: put('ball', B @ T(.03, .075, -.02) @ S(.115, .105, .17), h.get('ear', FUR_D))
    for i, (s, z) in enumerate(((1, .20), (-1, .20), (1, -.20), (-1, -.20))):
        st = 0 if walk is None else math.sin(walk + (0 if i in (0, 3) else math.pi)); a = at(T(tr, y, -.02 * squat) @ RX(-.62 * squat), (s * .085, -.06, z)); f = (s * (.09 + (.05 * squat if z < 0 else 0)), max(0, math.cos(walk + (0 if i in (0, 3) else math.pi))) * .06 if walk is not None else 0, z + st * .12 + (.10 * squat if z < 0 else .03 * squat)); limb(M, a, (f[0], f[1] + .04, f[2]), .19, .19, (0, 0, -1 if z > 0 else 1), .048, fur, w); put('soft', M @ T(f[0], f[1] + .028, f[2] + .02) @ S(.09, .056, .12), w)
    e = at(B, (0, .05, -.29)); P = B @ T(0, .06, -.28) @ RZ(.45 * math.sin(t * 13) * wag) @ RX(.5 + .7 * squat); put('bell', P @ T(0, .11, 0) @ S(.032, .24, .032), fur); put('ball', P @ T(0, .24, 0) @ S(.032, .05, .032), w)
    nk = at(B, (0, .08, .24)); hd = np.array(at(T(tr, y, 0), (0, .24 + .08 * squat, .33 - .16 * squat))); hd = M @ T(*hd); put('cyl', along(nk, at(hd, (0, 0, -.04)), .095), fur); put('cyl', hd @ T(0, -.125, -.075) @ RX(.5) @ S(.108, .035, .108), collar) if collar else None; doghead(hd @ RY(yaw) @ RX(nod) @ RZ(tilt), **h)
def suitdog(M, t=0.0, hands=((.30, .62, .06), (-.30, .62, .06)), feet=((.09, 0, 0), (-.09, 0, 0)), hip=.52, lean=0.0, yaw=0.0, nod=0.0, tilt=0.0, suit=NAVY, tie=RED, robe=None, case=None, **h):
    """On two legs, dressed for work. robe: he wears your bathrobe."""
    fur, w = h.get('fur', FUR), h.get('white', FUR_W) or h.get('fur', FUR); col = robe or suit; D = mix(col, INK, .25); B = M @ T(0, hip, 0) @ RX(lean)
    for s, f in zip((1, -1), feet): a = (s * .085, hip - .02, 0); limb(M, a, (f[0], f[1] + .07, f[2]), .25, .25, (0, 0, 1), .066, fur if robe else col, fur if robe else col); put('soft', M @ T(f[0], f[1] + .035, f[2] + .04) @ S(.12, .07, .20), w if robe else INK)
    put('bell2', B @ T(0, -.02, 0) @ S(.215, .30 if not robe else .46, .175), col); put('bell', B @ T(0, .27, 0) @ S(.20, .36, .155), col); put('taper', B @ RX(-.14) @ T(0, .31, .128) @ S(.135, .27, .05), WHITE if not robe else w); [put('soft', B @ T(s * .058, .30, .148) @ RX(-.14) @ RZ(s * .24) @ S(.055, .32, .035), D) for s in (1, -1)]
    if tie and not robe: put('soft', B @ RX(-.13) @ T(0, .405, .168) @ S(.055, .05, .04), tie); put('taper', B @ RX(-.13) @ T(0, .265, .172) @ RX(math.pi) @ S(.080, .24, .024), tie); put('box', B @ T(.10, .29, .148) @ RZ(-.1) @ S(.055, .035, .02), WHITE)
    if robe: put('cyl', B @ T(0, .09, 0) @ S(.212, .06, .172), D)
    for s, q in zip((1, -1), hands): a = at(T(0, hip, 0) @ RX(lean), (s * .195, .38, 0)); put('ball', M @ T(*a) @ S(.07), col); e = limb(M, a, q, .21, .21, (s * .55, -.8, -.4), .058, col, col, .054); put('ball', M @ T(*e) @ S(.062), w)
    if case: q = hands[0 if case > 0 else 1]; C = M @ T(q[0], q[1] - .17, q[2]); put('soft', C @ S(.10, .22, .32), WOOD_D); put('soft', C @ T(0, .02, 0) @ S(.108, .025, .33), GOLD); put('soft', C @ T(0, .13, 0) @ S(.03, .03, .12), INK)
    e = M @ T(0, hip - .05, -.17) @ RX(-.7) @ RZ(.4 * math.sin(t * 12)); put('bell', e @ T(0, .11, 0) @ S(.03, .24, .03), fur); Hd = B @ T(0, .60, .02); put('cyl', B @ T(0, .46, 0) @ S(.085, .10, .085), fur); doghead(Hd @ RY(yaw) @ RX(nod) @ RZ(tilt), **h); return Hd
# ---------- the cat ----------
CAT, CAT_D = rgb('8C93A8'), rgb('5E647A')
def cat(M, t=0.0, eye=.55, yaw=0.0, nod=0.0, pearls=True, shades=False, paw=0.0, sit=True):
    put('bell', M @ T(0, .17, 0) @ S(.135, .34, .125), CAT); put('ball', M @ T(0, .20, .055) @ S(.085, .13, .075), WHITE); [put('soft', M @ T(s * .06, .03, .11) @ S(.065, .06, .12), WHITE) for s in (1, -1)]
    if paw: put('cyl', M @ along((-.10, .27, .06), (-.13, .27 + .22 * paw, .14), .036), CAT); put('ball', M @ T(-.13, .27 + .23 * paw, .14) @ S(.045), WHITE)
    P = [(0, .06, -.12), (.16, .05, -.16), (.24, .16 + .03 * math.sin(t * 3), -.12), (.21, .30, -.10 + .03 * math.sin(t * 3 + 1))]; [put('cyl', M @ along(a, b, .026), CAT if i < 2 else CAT_D) for i, (a, b) in enumerate(zip(P, P[1:]))]
    D = M @ T(0, .44, .02) @ RY(yaw) @ RX(nod); put('ball2', D @ S(.135, .115, .115), CAT); [(put('cone', D @ T(s * .085, .118, 0) @ RZ(-s * .25) @ S(.045, .11, .035), CAT), put('cone', D @ T(s * .083, .112, .012) @ RZ(-s * .25) @ S(.026, .08, .028), rgb('F5A3B5'))) for s in (1, -1)]
    put('ball', D @ T(0, -.035, .095) @ S(.055, .038, .04), WHITE); put('rock', D @ T(0, -.012, .132) @ S(.014), rgb('F5809A')); [[put('box', D @ T(s * .085, -.03 + .012 * j, .11) @ RZ(s * (.12 - .16 * j)) @ S(.11, .004, .004), WHITE) for j in (0, 1)] for s in (1, -1)]
    for s in (1, -1):
        E = D @ T(s * .052, .028, .092); put('ball', E @ S(.034, .036, .024), rgb('D8F06A')); put('box', E @ T(0, 0, .021) @ S(.010, .045, .012), INK); put('soft', E @ T(0, .040 - .036 * (1 - eye), .010) @ RZ(-s * .10) @ S(.080, .052 * (1.15 - eye) + .008, .040), CAT_D)
        if shades: put('soft', E @ T(0, 0, .030) @ S(.082, .058, .016), INK)
    if shades: put('box', D @ T(0, .04, .122) @ S(.06, .012, .012), INK)
    if pearls: [put('ball', M @ T(.095 * math.sin(a), .335 - .030 * math.cos(a), .095 * math.cos(a) + .01) @ S(.020), rgb('FFF8EC')) for a in [2 * math.pi * i / 12 for i in range(12)]]
# ---------- props ----------
def poop(M, s=1.0, steam=None): c = rgb('7A4A2A'); M = M @ S(s); [put('cyl', M @ T(0, y, 0) @ RZ(.06 * (-1) ** i) @ S(r, h, r), mix(c, WHITE, .05 * i)) for i, (y, r, h) in enumerate(((.03, .10, .06), (.085, .075, .055), (.135, .050, .05)))]; put('cone', M @ T(.008, .185, 0) @ RZ(-.25) @ S(.034, .08, .034), mix(c, WHITE, .16))
def sign(M, key, lines, col=WHITE, ink=RED, w=.95, h=.62, post=1.0, e=0.0, size=None, wood=WOOD):
    """A board on a post. M: where the post goes into the ground, the board looks to +z."""
    put('box', M @ T(0, post / 2, -.03) @ S(.07, post, .05), mix(wood, INK, .2)); B = M @ T(0, post, 0); put('soft', B @ S(w, h, .05), wood)
    def d(c):
        c.set_source_rgb(*col); c.rectangle(0, 0, 768, int(768 * h / w)); c.fill(); n = len(lines); hh = 768 * h / w
        for i, s in enumerate(lines): z = (size or [min(hh / n * .92, 1250 / max(4, len(s)))] * n)[i]; ctext(c, s, 384, hh * (i + .5) / n + z * .34, z, ink if i % 2 == 0 or len(lines) < 3 else INK)
    K.pic(('sign', key), d, B @ T(0, 0, .030) @ S(w * .93, h * .90, 1), 768, int(768 * h / w), e)
def paper(M, key, draw, w=.5, h=.65, pw=600): put('box', M @ T(0, 0, -.006) @ S(w, h, .008), WHITE); K.pic(('paper', key), draw, M @ T(0, 0, .003) @ S(w, h, 1), pw, int(pw * h / w))
def tree(M, s=1.0, col=rgb('3FA34D'), kind=0):
    M = M @ S(s); put('cyl', M @ T(0, .7, 0) @ S(.14, 1.4, .14), WOOD_D)
    if kind: [put('cone', M @ T(0, 1.3 + .7 * i, 0) @ RY(i) @ S(1.0 - .24 * i, 1.2, 1.0 - .24 * i), mix(col, WHITE, .06 * i)) for i in range(3)]
    else: [put('ball', M @ T(x, y, z) @ RY(x * 5) @ S(r), mix(col, WHITE, k)) for x, y, z, r, k in ((0, 2.1, 0, .85, 0), (.55, 1.8, .2, .55, .06), (-.55, 1.85, .1, .58, .03), (.1, 2.7, -.1, .55, .10))]
def bush(M, col=rgb('4DB356'), s=1.0): [put('ball', M @ T(x * s, y * s, z * s) @ RY(x * 4) @ S(r * s), mix(col, WHITE, k)) for x, y, z, r, k in ((0, .25, 0, .36, 0), (.36, .20, .05, .28, .05), (-.36, .21, .03, .30, .08), (.12, .42, -.05, .24, .10))]
def cloud(x, y, z, s=1.0): [put('ball', T(x + a * s, y + b * s, z) @ S(r * s, r * s * .62, r * s * .6), (1, 1, 1), .72) for a, b, r in ((0, 0, 1.3), (1.2, -.15, .9), (-1.2, -.1, 1.0), (.4, .45, .9))]
def house(M, wall=rgb('FFD98A'), roof=rgb('E0563F'), door=rgb('3F6FD8'), lit=0.0, w=6.0, number=None, garage=False):
    put('box', M @ T(0, 1.4, 0) @ S(w, 2.8, 5), wall); [put('box', M @ T(0, .45 + .42 * i, 2.52) @ S(w * 1.001, .02, .02), mix(wall, INK, .12)) for i in range(6)]; put('roof', M @ T(0, 2.8, 0) @ S(w + .7, 1.9, 5.9), roof); put('box', M @ T(w * .28, 4.3, -.6) @ S(.6, 1.3, .6), rgb('B5533F')); put('box', M @ T(0, .06, 3.1) @ S(1.9, .14, 1.2), rgb('D9D4C8'))
    put('box', M @ T(0, 1.10, 2.53) @ S(1.12, 2.15, .08), WHITE); put('box', M @ T(0, 1.08, 2.58) @ S(.92, 1.98, .06), door); put('ball', M @ T(.33, 1.0, 2.64) @ S(.045), GOLD)
    for x in (-w * .32, w * .32): put('box', M @ T(x, 1.5, 2.53) @ S(1.42, 1.22, .08), WHITE); put('box', M @ T(x, 1.5, 2.565) @ S(1.22, 1.02, .06), mix(rgb('8FD0F0'), rgb('FFE08A'), lit), lit); put('box', M @ T(x, 1.5, 2.60) @ S(.05, 1.02, .04), WHITE); put('box', M @ T(x, 1.5, 2.60) @ S(1.22, .05, .04), WHITE)
def fence(x0, x1, z, col=WHITE, n=None, along_z=False):
    n = n or int(abs(x1 - x0) / .24)
    for i in range(n + 1): v = lerp(x0, x1, i / n); P = T(z, 0, v) @ RY(math.pi / 2) if along_z else T(v, 0, z); put('box', P @ T(0, .40, 0) @ S(.13, .80, .04), col); put('roof', P @ T(0, .80, 0) @ RY(math.pi / 2) @ S(.04, .09, .13), col)
    for y in (.25, .62): P = T(z, y, (x0 + x1) / 2) @ RY(math.pi / 2) if along_z else T((x0 + x1) / 2, y, z); put('box', P @ T(0, 0, -.035) @ S(abs(x1 - x0), .07, .03), mix(col, INK, .08))
def doghouse(M, name='REX', lit=0): put('box', M @ T(0, .42, 0) @ S(1.15, .84, 1.2), RED); put('roof', M @ T(0, .84, 0) @ RY(math.pi / 2) @ S(1.42, .62, 1.42), rgb('8A2E2E')); put('box', M @ T(0, .34, .605) @ S(.62, .62, .03), INK); put('cyl20', M @ T(0, .62, .605) @ RX(math.pi / 2) @ S(.31, .03, .31), INK); put('soft', M @ T(0, 1.02, .66) @ S(.62, .20, .04), WHITE); K.pic(('dh', name), lambda c: ctext(c, name, 256, 122, 120, INK), M @ T(0, 1.02, .685) @ S(.60, .18, 1), 512, 154)
def mug(M, col=WHITE, key=None): put('cyl', M @ S(.05, .11, .05), col); ring(M @ T(.065, 0, 0) @ RX(0), .032, .012, col, 8); put('cyl', M @ T(0, .05, 0) @ S(.042, .014, .042), rgb('5A3520'))
def lawn(col=GRASS, size=90): put('box', T(0, -.05, 0) @ S(size, .1, size), col)
def tufts(x0, x1, z0, z1, n, col, seed=1):
    r = np.random.default_rng(seed); [put('cone', T(x, .05, z) @ RY(a) @ S(.045, .13, .02), mix(col, k and WHITE or INK, .10)) for x, z, a, k in zip(r.uniform(x0, x1, n), r.uniform(z0, z1, n), r.uniform(0, 3, n), r.integers(0, 2, n))]
