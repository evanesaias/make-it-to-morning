"""GG36, The Nap: twenty minutes, and he wakes up with a beard in a bad future. It is a furniture store. python3 gg36.py sheet"""
from gg_genius import *
from gg_folk import *
import script_gg36 as SC
L, TOTAL, w = start('gg36', SC, dict(wake=.04, knee=.35, fam=.05, one=.15, oh=.35, fut=.12, exit=.38, table=.05, home=.45, sir=.95, dumb=.40, again=.22, funny=.16, pull=.30, ow=2.55), dict(wake=.06, one=.05, oh=.12, exit=.08, home=.06, sir=.15, dumb=.05, again=.10, funny=.08, pull=.06, ow=.10), {'TWENTY', 'BEARD,', 'BEARD.', 'KNEES.', 'FAMILY', 'NEVER', 'ONE!', 'YEARS!', 'MARRIED.', 'FUTURE', 'PLASTIC.', 'CARDBOARD.', 'ARROWS', 'EXIT.', "DADDY'S", 'HOME!', 'FRUIT!', 'RUG.', 'DUMBA**,', 'PULL', 'OW.'})
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); k = dict(deep='FF4A3A', wife='FF9AD0', clerk='8FD0F0', greg='7FE0BE').get(o.who if o else ''); return rgb(k) if k else d
GB.COL = Voice()
OFF = dict(sun=(.30, .75, .85), sunc=(.50, .46, .40), ambs=(.66, .66, .66), ambg=(.48, .46, .46), fogd=0); COLD = dict(sun=(.25, .80, .75), sunc=(.40, .42, .46), ambs=(.62, .66, .72), ambg=(.46, .48, .52), fogd=0); DUSTY = dict(sun=(.55, .55, .6), sunc=(.30, .28, .28), ambs=(.46, .45, .50), ambg=(.33, .32, .36), fogd=0)
WIFEL = dict(skin='F0B48A', hair='D9B45A', top='EE5A8A', legs='4A5AA0', style='bun'); DADL = dict(skin='E3A67A', hair='3A2418', top='4F7FD0', legs='8A7A5A', style='curl', wide=1.12); KIDL = dict(skin='F0B48A', hair='D9A23A', top='8AD05A', legs='4A5A7A'); CLERK = dict(skin='8A5638', hair='1D1512', top='2F6FC0', legs='3A4160', stripe='FFD23F'); SHOP = [CROWD[1], CROWD[3], CROWD[2]]
talk = lambda key, t: 'open' if L[key].t0 <= t < L[key].t1 and math.sin(t * 21) > -.2 else 'flat'
FURC = [rgb('FBF4E4'), rgb('EFE4CC'), rgb('FFFDF4')]; GRAY = [rgb('D9DCE4'), rgb('C4C8D4'), rgb('ECEEF4')]
SITP = ((0, 1.01, .19), (0, .92, .29), (0, .78, .36), (0, .62, .48), (0, .56, .66), (0, .40, .74), (0, .22, .72)); STANDP = ((0, 1.30, .19), (0, 1.20, .28), (0, 1.02, .28), (0, .82, .27), (0, .62, .27), (0, .42, .26), (0, .30, .25))
def fur(M, path=SITP, t=0.0, cols=FURC, k=1.0, sway=.02):
    """A beard as long as the path, all shaggy. k: how much of it there is."""
    P = np.array(path); n = int(26 * k)
    for j in range(n):
        q = j / 25 * (len(P) - 1); i = min(int(q), len(P) - 2); p = P[i] + (P[i + 1] - P[i]) * (q - i); wd = lerp(.12, .24, min(1, j / 10)) * (1 - .35 * max(0, (j - 20) / 6))
        for a in (-1, -.33, .33, 1): put('rock', M @ T(p[0] + a * wd * .78 + sway * j / 25 * math.sin(t * 3 + j * .3), p[1] + .02 * math.sin(j * 3 + a * 5), p[2] + .04 * (1 - a * a) + .015 * math.sin(j * 7 + a * 3)) @ RY(j + a) @ RZ(a * .4 + j) @ S(.082, .105, .062), cols[(j + int(a * 3)) % 3])
def chin(H_, cols=FURC): [put('rock', H_ @ T(x, y, z) @ RY(x * 9) @ RZ(x * 7) @ S(r), cols[i % 3]) for i, (x, y, z, r) in enumerate(((.19, -.10, .08, .070), (-.19, -.10, .08, .070), (.165, -.18, .10, .080), (-.165, -.18, .10, .080), (0, -.285, .13, .09), (.09, -.255, .13, .08), (-.09, -.255, .13, .08), (.20, -.02, .04, .06), (-.20, -.02, .04, .06)))]
def gregs(t, M=None, beard=1, cols=FURC, **k):
    """On the couch, with the beard."""
    M = T(0, 0, 0) if M is None else M; H_ = you(M @ T(0, .0, .06), t, **{**dict(hip=.50, feet=((.14, 0, .44), (-.14, 0, .44)), hands=((.36, .66, .30), (-.36, .66, .30))), **k}); beard and (fur(M, SITP, t, cols), chin(H_, cols)); return H_
def arrow(x, z, a, s=1.0, col='2F6FC0'): K.pic(('arw', col), lambda c: (c.set_source_rgb(*rgb(col)), c.move_to(128, 10), c.line_to(236, 128), c.line_to(168, 128), c.line_to(168, 246), c.line_to(88, 246), c.line_to(88, 128), c.line_to(20, 128), c.close_path(), c.fill()), T(x, .016, z) @ RY(a) @ RX(-math.pi / 2) @ S(.62 * s, .9 * s, 1), 256, 256, .4)
def tag(M, s, u=9): u > 0 and pricetag(M, s, u, 'FFD23F', '1D1B2A')
def lampst(x, z, lit=.8): put('cyl', T(x, .80, z) @ S(.02, 1.6, .02), INK); put('cyl20', T(x, .02, z) @ S(.16, .04, .16), INK); put('taper', T(x, 1.62, z) @ S(.38, .30, .38), rgb('FFE9A8'), lit)
def den(dust=0):
    """Living room number four. Nobody says so yet."""
    room(rgb('6FB0A8') if not dust else rgb('5A7F80'), rgb('B9895A') if not dust else rgb('7A6A5E'), -1.5); put('soft', T(0, .012, .5) @ S(2.7, .02, 1.7), rgb('E8C48A') if not dust else rgb('9A8A72')); lampst(-1.12, -1.0, .8 if not dust else 0)
    put('soft', T(.62, 1.95, -1.43) @ S(.66, .52, .04), GOLD); K.pic('ptd', lambda c: (c.set_source_rgb(*rgb('8FD0F0')), c.paint(), c.set_source_rgb(*rgb('FFD23F')), c.arc(330, 90, 46, 0, 7), c.fill(), c.set_source_rgb(*rgb('6BC84F')), c.move_to(0, 300), c.curve_to(150, 150, 260, 330, 440, 210), c.line_to(440, 360), c.line_to(0, 360), c.close_path(), c.fill()), T(.62, 1.95, -1.405) @ S(.58, .44, 1), 440, 340)
def couch(dust=0): sofa(T(0, 0, 0) @ S(1.12, 1, 1), 'E0563F' if not dust else '8A5048')
def aisle(t, dust=0, booths=True):
    """The store. It does not end."""
    put('box', T(0, -.05, 0) @ S(60, .1, 60), rgb('C9CED6') if not dust else rgb('7E8494')); put('box', T(0, 3, -9) @ S(40, 9, .1), rgb('DDE4EA') if not dust else rgb('6A7284'))
    if booths:
        for i, (x, z, c, f) in enumerate(((-3.0, -6.2, 'E8A98A', 0), (0.1, -7.2, '8FB8E0', 1), (3.1, -6.2, 'F2D27A', 2), (-3.9, -2.8, 'B8A0D8', 1), (3.9, -2.8, '8AC8A0', 0))): put('box', T(x, 1.1, z) @ S(2.5, 2.2, .1), rgb(c)); M = T(x, 0, z + .8); (sofa(M @ S(.8), ('7A5AB0', '4F7FD0', 'E0563F')[i % 3]) if f == 0 else bed(M @ T(0, 0, .3) @ S(.9), rgb('4F9B8A')) if f == 1 else (put('soft', M @ T(0, .7, 0) @ S(1.5, .07, .7), WOOD), chair(M @ T(-.4, 0, .5)), chair(M @ T(.4, 0, .5)))); put('soft', T(x, 2.0, z + .10) @ RZ(.05) @ S(.62, .26, .03), rgb('FFD23F'), .2); K.pic(('bpr', i), lambda c, i=i: ctext(c, ('$899', '$1,299', '$349', '$777', '$499')[i], 200, 108, 92, INK), T(x, 2.0, z + .12) @ RZ(.05) @ S(.58, .24, 1), 400, 160, .2)
    [(put('box', T(x, 3.6, z) @ S(1.5, .06, .16), WHITE, .9 if not dust else 0), put('cyl', T(x, 4.2, z) @ S(.012, 1.2, .012), INK)) for x in (-2.2, 2.2) for z in (-1.5, -4.5)]
def shopper(M, t, i=0, **k): return person(M, t, **{**SHOP[i % 3], **k})
def apple(M): put('ball2', M @ S(.10, .095, .10), RED); put('cyl', M @ T(0, .11, 0) @ S(.010, .05, .010), WOOD_D); put('soft', M @ T(.04, .12, 0) @ RZ(.5) @ S(.07, .012, .035), rgb('6BC84F'))
# ---------- shots ----------
def first(t, u, dust=0, cols=FURC, **k):
    den(dust); couch(dust); return gregs(t, beard=1, cols=cols, **k)
def s_wake(t, u, d):
    """Frame 1: a man in a bathrobe with two and a half feet of white beard, screaming."""
    k = ease(ramp(u, .9, 1.2)); first(t + .5, u, eye=1.3, brow=1.0, by=10, mouth='yell' if u < 1.5 or math.sin(t * 20) > 0 else 'grit', look_=(0, .9 * k), nod=.10 * k, tilt=.05 * math.sin(t * 9), hands=((.40, 1.22, .40), (-.40, 1.22, .40)), breath=False); return shot((0, 1.45, 2.75 - .16 * u), (0, .96, .2), 38, t, OFF, .012 * math.exp(-u * 2), hh=.1)
def s_knee(t, u, d):
    """All the way down. It just keeps going."""
    k = ease(ramp(u, .05, 1.0)); first(t, u, eye=1.25, brow=1.0, mouth='wobble', look_=(0, 1), nod=.22, hands=((.24, .62 - .05 * math.sin(t * 6), .62), (-.24, .62 + .05 * math.sin(t * 6), .62))); return shot((.35, lerp(1.45, 1.05, k), 2.1), (0, lerp(1.10, .42, k), .3), 38, t, OFF, hh=.1)
def fam(t, u, **k):
    b = abs(math.sin(t * 7)); den(); couch(); q = .02 * math.sin(t * 7); KD = person(T(-.30, .74 + .22 * b, -.42) @ S(.60), t, **{**KIDL, **dict(eye=1.1, mouth='grin', hands=((.36, 1.3, .1), (-.36, 1.3, .1)))}) if k.pop('kid', 1) else None
    seat(T(-.66, q, .08), person, t, .50, **{**DADL, **dict(eye=.9, brow=.3, mouth='smile', hands=((.36, .60 - 2 * q, .34), (-.36, .60 + 2 * q, .30)), look_=(0, .7), nod=.12), **k.pop('dad', {})}); W_ = seat(T(.66, -q, .08), person, t, .50, **{**WIFEL, **dict(eye=1.0, brow=.5, mouth='smile', hands=((.34, .62 + 2 * q, .34), (-.30, .64 - 2 * q, .34))), **k.pop('wife', {})}); return gregs(t, T(0, q, .05), **k), W_
def s_fam(t, u, d):
    """They are testing something."""
    g = w('fam', 'never') - (t - u); n = u - g; lk = 0 if n < 0 else (-.9 if n < .5 else .9); fam(t, u, eye=1.28, brow=1.0, by=8, mouth='flat' if n > 0 else 'open', yaw=lk * .5, look_=(lk, 0), hands=((.22, .74, .44), (-.22, .74, .44))); z = ease(ramp(u, g - .1, g + .25)); return shot((0, lerp(1.62, 1.50, z), lerp(3.7, 3.2, z)), (0, lerp(1.0, 1.0, z), 0), 37, t, OFF, hh=.12)
def s_one(t, u, d):
    """She has both hands on it. On the couch."""
    H2 = fam(t, u, kid=0, eye=1.25, brow=.9, mouth='flat', look_=(.9, 0), yaw=.35, wife=dict(eye=1.15, brow=.6, by=8, yaw=-.35, tilt=.10, mouth='grin' if math.sin(t * 19) < -.2 or t > L['one'].t1 else 'open', look_=(-.7, .2), hands=((.10, .80, .40), (-.42, .82, .36))))[1]; shine(H2); return shot((.32, 1.48, punch(u, 2.5, 2.15)), (.32, 1.08, 0), 37, t, OFF, hh=.1)
def s_oh(t, u, d):
    g = w('oh', 'you') - (t - u); rays('EE5A8A', 'FF9AC0', t); H_ = you(T(0, 0, 0), 1.0, eye=1.3 if u < g else .8, brow=1.0 if u < g else .4, by=8, mouth='open' if u < g else 'flat', breath=False, look_=(0, 0) if u < g else (0, 0), hands=((.3, .8, .1), (-.3, .8, .1))); fur(T(0, .0, .02), STANDP, t); chin(H_); u > g and [put('ball', T(s * (.42 + .05 * i), 1.35 + .22 * i + .04 * math.sin(t * 5 + i), .1) @ S(.05), rgb('FF3A6A'), .4) for s in (1, -1) for i in range(0)]; return shot((0, 1.62, punch(u, 1.9, 1.5)), (0, 1.42, 0), 36, t, RAY, .008, hh=.05)
def s_bad(t, u, d):
    """Over the back of the couch. It is worse than he thought."""
    aisle(t); o = t - u; put('soft', T(0, .66, .9) @ S(2.6, 1.0, .3), rgb('E0563F')); H_ = you(T(0, .0, .55), t, eye=1.2, brow=1.0, mouth='flat', look_=(.9 * math.sin(t * 4), 0), yaw=.35 * math.sin(t * 4), hands=((.34, 1.20, .30), (-.34, 1.20, .30)), hip=.62); fur(T(0, -.18, .53), STANDP[:4], t, k=.5); chin(H_); [shopper(T(lerp(-1.6, 1.4, (t * .16 + i * .37) % 1), 0, -2.3 - .7 * i) @ RY(1.3), t + i, i, feet=FEET(t * 7 + i, .2, .06), eye=.5, brow=.3, mouth='sad') for i in range(3)]; return shot((0, 1.72, 3.0 - .10 * u), (0, 1.32, -.5), 37, t, COLD, hh=.12)
def s_fruit(t, u, d):
    """It squeaks."""
    den(); put('soft', T(0, .80, .35) @ S(1.6, .08, .6), WOOD); put('taper', T(.36, .92, .35) @ RX(math.pi) @ S(.56, .16, .44), rgb('FBF7EE')); [apple(T(.36 + .13 * math.cos(i * 1.7), 1.03 + .05 * (i % 2), .35 + .08 * math.sin(i * 1.7))) for i in range(5)]; tag(T(.40, 1.36, .55) @ S(.62), '$9.99', u); b = u > .35; H_ = you(T(-.10, 0, -.25), t, eye=1.2 if b else .8, brow=.9 if b else .2, mouth='grit' if b else 'yell', look_=(.1, .7), hands=((.30, .95, .3), (-.08, 1.30, .36)), tilt=.06 * math.sin(t * 30) * b, breath=False); chin(H_); fur(T(-.10, 0, -.27), STANDP[:5], t, k=.6); apple(H_ @ T(-.01, -.115, .30)); return shot((.17, 1.52, 2.6 - .1 * u), (.17, 1.15, 0), 37, t, OFF, hh=.1)
def s_tv(t, u, d):
    """Hand through the news."""
    den(); put('soft', T(.0, .42, -.2) @ S(1.7, .80, .5), WHITE); k = ramp(u, .12, .26); c = rgb('C99A62'); M = T(.16, 1.34, -.05) @ RZ(-.03 + .03 * math.sin(t * 9)) @ S(.80); put('box', M @ S(1.10, .70, .05), INK); put('box', M @ T(0, 0, -.03) @ S(1.08, .68, .02), c)
    K.pic(('ctv', k > .5), lambda q: (q.set_source_rgb(*rgb('4F9BE8')), q.paint(), ctext(q, 'TV', 270, 230, 190, WHITE), ctext(q, '(NOT REAL)', 300, 320, 56, WHITE), k > .5 and (q.set_source_rgb(*c), [q.line_to(500 + r * math.cos(a), 170 + r * math.sin(a)) for a, r in zip(np.arange(16) * .3927, [100, 62] * 8)], q.fill(), q.set_source_rgb(*INK), q.arc(500, 170, 54, 0, 7), q.fill())), M @ T(0, 0, .028) @ S(1.03, .63, 1), 620, 380, .35)
    H_ = you(T(-.50, 0, .05) @ RY(.75), t, eye=1.25, brow=1.0, mouth='open', look_=(.7, .1), yaw=.1, hands=((.10, 1.28, .30), (-.2, 1.0, .3)), breath=False); chin(H_); fur(T(-.50, 0, .05) @ RY(.75), STANDP[:5], t, k=.6)
    if k > .4: put('cyl', along((.41, 1.36, .0), (.41, 1.37, .30), .062), ROBE); put('ball', T(.41, 1.37, .36) @ S(.075), SKIN); [put('cyl', along((.41 + .03 * i, 1.40, .38), (.41 + .045 * i, 1.49 + .01 * math.sin(t * 17 + i), .42), .017), SKIN) for i in (-1.5, -.5, .5, 1.5)]
    return shot((-.02, 1.55, 2.85), (-.02, 1.12, 0), 37, t, OFF, hh=.1)
def s_arrows(t, u, d):
    """Everybody obeys."""
    aisle(t); [arrow(-.10 + .30 * math.sin(i * 1.3), 1.55 - .95 * i, (.5, -.5, .1, 3.0, .4, -.4, .2, 0)[i], .95) for i in range(8)]; you(T(-.62, 0, -.2) @ RY(.9), t, eye=1.2, brow=1.0, mouth='flat', nod=.35, look_=(.5, .8)); fur(T(-.62, 0, -.2) @ RY(.9), STANDP, t)
    [shopper(T(.62, 0, z - u * .5) @ RY(math.pi + a), t + i, i, feet=FEET(t * 8 + i * 2, .20, .07), nod=.3) for i, (z, a) in enumerate(((-.3, .1), (-1.7, -.2)))]
    return shot((.10, 4.2, 4.2 - .2 * u), (.0, .10, -.3), 38, t, COLD, hh=.12)
def s_exit(t, u, d):
    """He came in for a lamp."""
    aisle(t); put('cyl', T(.42, 1.3, -.5) @ S(.045, 2.6, .045), INK)
    for i, (y, a, q) in enumerate(((2.42, .10, 1), (2.06, -.12, -1), (1.70, .06, 1))): M = T(.36, y, -.42) @ RZ(a); put('soft', M @ S(.88, .28, .04), rgb('3FA35A'), .2); K.pic(('ext', q), lambda c, q=q: (ctext(c, 'EXIT', 200, 96, 92, WHITE), c.set_source_rgb(*WHITE), [c.line_to(200 + q * x, yy) for x, yy in ((190, 64), (130, 20), (130, 108))], c.close_path(), c.fill()), M @ T(0, 0, .024) @ S(.84, .26, 1), 400, 128, .3)
    arrow(-.5, .6, 1.2); arrow(.6, .9, -1.5); arrow(.1, 1.3, 3.0); H_ = shopper(T(-.32, 0, .10), t, 0, hip=.46, feet=((.16, 0, .52), (-.16, 0, .52)), eye=.7, brow=1.0, mouth='wobble', tear=True, tilt=.12, look_=(.1, -.5), hands=((.22, .62, .36), (-.22, .62, .36))); lm = T(-.05, .62, .36); put('cyl', lm @ T(0, .1, 0) @ S(.03, .3, .03), GOLD); put('taper', lm @ T(0, .32, 0) @ S(.26, .2, .26), rgb('FFE9A8'), .3)
    x = lerp(.95, -.95, ramp(u, 0, d)); shopper(T(x, 0, -1.1) @ RY(-1.3), t, 1, feet=FEET(t * 9, .2, .07), eye=1.2, brow=1.0, mouth='open'); x2 = lerp(-1.0, .9, ramp(u, 0, d)); shopper(T(x2, 0, -1.7) @ RY(1.3), t + 1, 2, feet=FEET(t * 9, .2, .07), eye=1.2, brow=1.0, mouth='open'); return shot((.08, 1.62, 3.9 - .12 * u), (.08, 1.22, -.2), 38, t, COLD, hh=.12)
def tabley(): put('soft', T(0, .50, 0) @ S(1.5, .07, .8), WOOD); [put('box', T(x, .24, 0) @ S(.07, .48, .6), WOOD_D) for x in (-.62, .62)]
def speech(t, k=1.0, **q): tabley(); M = T(0, .54, 0); H_ = you(M, t, **{**dict(eye=1.25, brow=-1.0, mouth='yell' if math.sin(t * 17) > -.3 else 'open', hands=((.46, lerp(.9, 1.72, k), .12), (-.44, 1.10, .30)), breath=False), **q}); fur(M, STANDP, t, sway=.05); chin(H_); return H_
def s_table(t, u, d): aisle(t); k = ease(ramp(u, .1, .6)); tabley(); M = T(0, lerp(.0, .54, k), lerp(.65, 0, k)); H_ = you(M, t, eye=1.1, brow=-1.0, mouth='grit', hands=((.42, 1.2, .2), (-.42, 1.2, .2)), feet=((.12, .30 * math.sin(math.pi * k), .0), (-.12, 0, 0)), lean=.15 * (1 - k)); fur(M, STANDP, t, sway=.05); chin(H_); return shot((0, 1.10, 3.7 - .2 * u), (0, 1.50, 0), 38, t, COLD, hh=.12)
def s_home(t, u, d):
    """The whole store looks up."""
    aisle(t); g = w('home', 'put') - (t - u); late = t > L['home'].t1 + .02; speech(t if not late else L['home'].t1, 1.0, mouth='flat' if late else ('yell' if math.sin(t * 17) > -.3 else 'open'), hands=((.46, 1.72, .12), (-.44, 1.10, .30)) if u < g else ((.36, 1.02, .2), (-.20, 1.28, .62)))
    if u >= g - .05:
        H_ = person(T(-.40, -.18, .95) @ RY(math.pi - .5), t, **{**SHOP[1], **dict(hands=((-.34, 1.52, .22), (-.3, .9, .1)), breath=False)}); banana(T(-.10, 1.40, .80) @ RZ(.4) @ S(1.3))
    return shot((0 if u < g else -.12, 1.50, punch(u, 3.1, 2.5) if u < g else 3.35), (0 if u < g else -.12, 1.62 if u < g else 1.42, 0), 37, t, COLD, .010 if not late else 0, hh=.1)
def clerk(M, t, **k): H_ = person(M, t, **{**CLERK, **k}); nametag(M, 'TODD') ; return H_
def s_sir(t, u, d): aisle(t); clerk(T(0, 0, -.1), t, eye=.62, brow=.2, mouth=talk('sir', t), hands=((.16, 1.0, .28), (-.16, 1.0, .28))); return shot((0, 1.62, 2.15 - .10 * u), (0, 1.28, -.1), 37, t, COLD, hh=.06)
def s_rug(t, u, d):
    """Two fingers. It comes right off."""
    aisle(t); k = ease(ramp(u, .10, .50)); M = T(-.22, 0, -.05); H_ = you(M, 1.0, eye=1.25 if u < 1.0 else .8, brow=.9, mouth='flat', look_=(.8, .3) if u < 1.0 else (0, 0), breath=False, hands=((.28, .8, .1), (-.28, .8, .1)))
    C_ = T(.52, 0, -.15) @ RY(-.6); top = (lerp(-.06, .16, k), lerp(1.38, 1.62, k), lerp(.30, .34, k)); clerk(C_, t, eye=.6, brow=.2, mouth=talk('sir', t), hands=((.2, .9, .15), at(np.linalg.inv(C_), (top[0] + .04, top[1], top[2])))); R_ = T(top[0], top[1], top[2]) @ RZ(.05 * math.sin(t * 6)); 
    for j in range(11):
        for a in np.linspace(-1, 1, 5): put('rock', R_ @ T(a * .19, -.05 - .10 * j, .015 * math.sin(j * 7 + a * 5)) @ RY(j + a) @ RZ(a + j) @ S(.075, .085, .05), FURC[(j + int(a * 3)) % 3])
    k > .6 and tag(R_ @ T(.0, -.42, .12) @ S(.72), 'RUG $49', u - .45); return shot((.15, 1.60, 2.9 - .08 * u), (.15, 1.18, 0), 37, t, COLD, hh=.06)
def lying(t, u, dust=0, **k):
    M = T(.98, .60, .16) @ RZ(math.pi / 2) @ S(.86); return you(M, t, **{**dict(hip=.80, breath=False, hands=((.24, .9, .20), (-.20, 1.0, .24)), eye=0, mouth='flat'), **k})
def s_down(t, u, d):
    """With everybody watching."""
    den(); couch(); g = w('dumb', 'just') - (t - u); K_ = ease(ramp(u, g - .5, g - .1)); lying(t, u, eye=.9 if u < g else 0, look_=(0, 0), brow=.8 if u < g else .2, mouth='wobble' if u < g else 'smile', by=0); 
    for j in range(13):
        for a in np.linspace(-1, 1, 5): put('rock', T(-.12 + 1.05 * j / 12 + (1 - K_) * 1.6, .80 + .04 * math.sin(j * 2 + a) - .10 * max(0, a), .22 + a * .22) @ RY(j) @ RZ(a + j) @ S(.09, .06, .08), FURC[(j + int(a * 3)) % 3])
    [shopper(T(x, 0, -.72), t + i, i, eye=1.0, brow=.3, mouth='flat', look_=(0, .8), nod=.18, breath=False) for i, x in enumerate((-.52, .05, .60))] if u < g + .1 else None; u > g and zz(-.40, 1.10, .4, u - g); v = ramp(u, d - .45, d - .25); return shot((0, 1.60, lerp(3.4, 3.0, ease(ramp(u, g - .1, g + .4)))), (0, lerp(.78, .52, ease(ramp(u, g - .1, g + .4))), 0), 37, t, {q: (tuple(lerp3(OFF[q], DUSTY[q], v)) if isinstance(OFF[q], tuple) else OFF[q]) for q in OFF}, hh=.12)
def motes(t, n=16): [put('ball', T(1.0 * math.sin(i * 2.7 + t * .2), .5 + 1.5 * ((i * .37 + t * .03) % 1), .9 + .5 * math.cos(i * 1.9)) @ S(.010), rgb('E8E4D0'), .7) for i in range(n)]
def s_again(t, u, d):
    """The same picture. A little dust on it."""
    first(t + .5, u, 1, GRAY, eye=1.3, brow=1.0, by=10, mouth='yell' if u < .5 else 'flat', hands=((.40, 1.22, .40), (-.40, 1.22, .40)), breath=False); motes(t); return shot((0, 1.45, 2.75 - .16 * u), (0, .96, .2), 38, t, DUSTY, hh=.1)
def s_funny(t, u, d): first(t, u, 1, GRAY, eye=.55, brow=-.3, mouth='smile' if math.sin(t * 20) < 0 or t > L['funny'].t1 else 'open', look_=(math.copysign(.9, math.sin(t * 3.4)), 0), tilt=.10, hands=((.40, 1.05 + .03 * math.sin(t * 9), .45), (-.36, .66, .30))); motes(t); return shot((0, 1.45, 2.05 - .10 * u), (0, 1.10, .1), 38, t, DUSTY, hh=.1)
def s_pull(t, u, d): k = ramp(u, .30, .62) * (1 + .1 * math.sin(t * 40)); H_ = first(t, u, 1, GRAY, eye=.8 if k < .3 else 1.3, brow=-.6 if k < .3 else 1.0, mouth='grit', nod=.22 * k, lean=.12 * k, look_=(0, .8), hands=((.12, .80 - .10 * k, .46 + .14 * k), (-.12, .74 - .10 * k, .48 + .14 * k)), breath=False); motes(t); return shot((0, 1.45, 2.05 - .10 * u), (0, 1.02, .1), 38, t, DUSTY, .012 * k, hh=.08)
def s_ow(t, u, d):
    """It is his. And they are all still here."""
    a = L['ow'].t1 - (t - u) + .28
    if u < a: H_ = first(1.0, u, 1, GRAY, eye=1.3, brow=1.1, by=8, mouth='open' if u < .55 else 'flat', tear=False, breath=False, hands=((.12, .74, .56), (-.12, .70, .58))); return shot((0, 1.42, punch(u, 1.75, 1.35)), (0, 1.16, .1), 37, t, DUSTY, hh=.05)
    v = u - a; aisle(t, 1); put('soft', T(0, .012, .1) @ S(2.7, .02, 1.7), rgb('9A8A72')); couch(1); gregs(t, None, 1, GRAY, eye=1.2, brow=1.0, mouth='flat', look_=(math.copysign(.9, math.sin(v * 3.2 + .3)), 0), yaw=.3 * math.sin(v * 3.2 + .3)); [arrow(-1.0 + .75 * i, .98, -math.pi / 2, .8, 'C4C8D4') for i in range(5)]
    old = dict(hair='E4E6EE', stache=True, lean=.22, nod=-.10, eye=.5, brow=.6, mouth='sad'); H1 = person(T(lerp(-1.25, -.15, v / 2.2), 0, -1.05) @ RY(1.2), t, **{**DADL, **old, **dict(feet=FEET(t * 5, .12, .04), hands=((.2, .92, .34), (-.2, .92, .34)))}); chin(H1, GRAY); person(T(lerp(-1.95, -.85, v / 2.2), 0, -1.05) @ RY(1.2), t, **{**WIFEL, **{**old, 'stache': False}, **dict(feet=FEET(t * 5 + 1, .12, .04))}); H3 = person(T(lerp(1.5, .62, v / 2.2), 0, -1.6) @ RY(-1.2), t, **{**SHOP[0], **old, **dict(feet=FEET(t * 5 + 2, .12, .04), tilt=.1)}); lm = T(lerp(1.5, .62, v / 2.2) - .32, .95, -1.45); put('taper', lm @ S(.26, .2, .26), rgb('C8BC90')); put('cyl', lm @ T(0, -.2, 0) @ S(.03, .3, .03), GOLD)
    B = T(0, 2.42, -1.3) @ RZ(.05); put('soft', B @ S(1.62, .42, .04), rgb('D84A40'), .35); K.pic('fsl', lambda c: (ctext(c, 'STILL', 400, 74, 60, rgb('F2D9A8')), ctext(c, 'LOOKING FOR THE EXIT?', 400, 160, 74, WHITE)), B @ T(0, 0, .026) @ S(1.54, .38, 1), 800, 198, .5); motes(t, 22); return shot((0, 1.70, 3.95 - .10 * v), (0, 1.30, -.2), 37, t, DUSTY, hh=.1)
WIDE.update(s_wake=1.12, s_knee=1.1, s_fam=1.32, s_one=1.3, s_bad=1.1, s_fruit=1.05, s_tv=1.25, s_arrows=1.12, s_exit=1.2, s_table=1.05, s_home=1.05, s_rug=1.22, s_down=1.2, s_again=1.12, s_funny=1.05, s_pull=1.05, s_ow=1.15)
o = lambda k: L[k].t0 - .04
run('gg36', [(0, s_wake), (o('knee'), s_knee), (o('fam'), s_fam), (o('one'), s_one), (o('oh'), s_oh), (o('fut'), s_bad), (w('fut', 'fruit') - .16, s_fruit), (w('fut', 'tv') - .16, s_tv), (w('fut', "there's") - .04, s_arrows), (o('exit'), s_exit), (o('table'), s_table), (o('home'), s_home), (o('sir'), s_sir), (w('sir', "that's") - .10, s_rug), (o('dumb'), s_down), (o('again'), s_again), (o('funny'), s_funny), (o('pull'), s_pull), (o('ow'), s_ow)], TOTAL)
if __name__ == '__main__': main('gg36')
