"""GG35, The Pizza: he says keep the change, and it was a hundred. He follows the pizza guy home. python3 gg35.py sheet"""
from gg_genius import *
from gg_folk import *
import script_gg35 as SC
L, TOTAL, w = start('gg35', SC, dict(roof=.02, hund=.22, ask=.05, baby=.22, damn=.28, rod=.02, rod2=.25, wife=.18, cake=.22, arm=.12, lose=.45, diap=.10, shit=.38, dad=.10, keep=1.75), dict(roof=.06, baby=.08, damn=.12, wife=.05, lose=.10, shit=.16, keep=.16), {'ROOF', 'CHANGE,', 'CHANGE.', 'HUNDRED.', 'HUNDRED', 'HUGGING', 'BABY.', 'BABY', 'FISHING', 'ROD.', 'COUCH,', 'WIFE', 'CAKE.', 'BAND.', 'TATTOO.', 'WRESTLE', 'LOSE.', 'TWICE.', 'DIAPER,', 'DIAPER', 'FACE.', 'TEAR,'})
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); k = dict(deep='FF4A3A', pete='FFB03A', wife='FF9AD0').get(o.who if o else ''); return rgb(k) if k else d
GB.COL = Voice()
OFF = dict(sun=(.30, .75, .85), sunc=(.50, .46, .40), ambs=(.66, .66, .66), ambg=(.48, .46, .46), fogd=0); EVE = dict(sun=(.25, .70, .85), sunc=(.44, .36, .28), ambs=(.60, .54, .58), ambg=(.44, .38, .42), fogd=0)
PETEL = dict(skin='E3A67A', hair='3A2418', top='EE3B3B', legs='3A4160', hat='EE3B3B', stripe='FBF7EE', wide=1.05); WIFEL = dict(skin='C98A5E', hair='241A1E', top='8A6AD8', legs='5A4AA0', style='long', skirt=True); GRAN = dict(skin='F4C6A0', hair='E4E6EE', top='3FA39A', legs='3A6A70', style='bun', skirt=True)
talk = lambda key, t: 'open' if L[key].t0 <= t < L[key].t1 and math.sin(t * 21) > -.2 else 'smile'
loc = lambda M, p: at(np.linalg.inv(M), p)
BGRN, BGRD = rgb('8FD08A'), rgb('2F7A4A')
def pete(M, t, **k): H_ = person(M, t, **{**PETEL, **k}); put('soft', H_ @ T(0, .21, .185) @ RX(-.25) @ S(.17, .10, .03), WHITE); put('cone', H_ @ T(0, .205, .205) @ RX(-.25) @ RX(math.pi) @ S(.045, .075, .01), rgb('FFC94A')); return H_
def bill(M, s=1.0, t=0.0, flap=0.0):
    """The hundred. Two halves, so that it can bend."""
    M = M @ S(s)
    def d(c, side):
        c.set_source_rgb(*BGRN); c.paint(); c.set_source_rgb(*BGRD); c.set_line_width(14); c.rectangle(16 - 512 * side, 16, 992, 416); c.stroke(); c.save(); c.translate(512 - 512 * side, 224); c.scale(1, 1.15); c.arc(0, 0, 118, 0, 7); c.restore(); c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*BGRD); c.stroke(); ctext(c, '100', 512 - 512 * side, 262, 124, BGRD); ctext(c, '100', (132 if not side else 380), 120, 96, BGRD); ctext(c, '100', (132 if not side else 380), 400, 96, BGRD)
    for i, x in enumerate((-1, 1)): P = M @ RZ(0) @ RY(x * (.10 + flap * math.sin(t * 17 + i))) @ T(x * .125, 0, 0); put('box', P @ T(0, 0, -.004) @ S(.25, .215, .006), BGRN, .15); K.pic(('c100', i), lambda c, i=i: d(c, i), P @ T(0, 0, .002) @ S(.25, .215, 1), 512, 448, .2)
def gface(c, k=1.0): c.save(); c.scale(k, k); c.set_source_rgb(*SKIN); c.arc(256, 270, 205, 0, 7); c.fill(); c.set_source_rgb(*HAIR); [(c.arc(x, y, r, 0, 7), c.fill()) for x, y, r in ((110, 130, 62), (180, 80, 70), (256, 60, 76), (335, 82, 70), (402, 132, 62))]; face_you(c, 0, 0, 1.0, 0, 0, 'smile', False, False, False); c.restore()
def stink(x, y, z, t, n=7, s=1.0, h=.65): [put('ball', T(x + s * .18 * math.sin(i * 2.2 + t), y + s * h * ((t * .7 + i / n) % 1), z) @ S(s * (.035 + .07 * ((t * .7 + i / n) % 1))), rgb('B8E04A'), .45) for i in range(n)]
def drops(H_, t, s=1.0): [put('ball', H_ @ T(q * (.13 + .16 * v), .0 + .10 * math.sin(math.pi * v) - .22 * v, .20 + .1 * v) @ S(.020 * s, .028 * s, .020 * s), rgb('7FD6FF'), .4) for q in (1, -1) for i in range(4) for v in [(t * 1.5 + i / 4) % 1]]
# ---------- places ----------
def drive(t, v=13.0):
    put('box', T(0, -.05, 0) @ S(200, .1, 160), rgb('4C7A55')); put('box', T(0, 0, 0) @ S(6.6, .03, 160), rgb('4A4E62')); [put('box', T(0, .012, 8 - (i * 3.0 + (t * v) % 3.0)) @ S(.14, .02, 1.5), WHITE) for i in range(18)]
    for i in range(12):
        s = (1, -1)[i % 2]; z = 6 - ((i * 4.1 + t * v) % 50); (tree(T(s * 5.2, 0, z), 1.1, rgb('3F8A5A'), kind=i % 3 == 0) if i % 3 else house(T(s * 9.5, 0, z) @ RY(-s * math.pi / 2), rgb(('E8B07A', '9FB4E0', 'F0A8A0')[i % 3]), rgb('8A4A4A'), lit=1)); put('cyl', T(s * 3.7, 1.7, z + 2) @ S(.05, 3.4, .05), INK); put('ball', T(s * 3.7, 3.5, z + 2) @ S(.17), rgb('FFE9A8'), 1)
    stars(50, 4)
def home(party=0, win=True, wall='E8A98A', x=.62):
    room(rgb(wall), rgb('A8784A'), -2.0); put('soft', T(0, .012, -.4) @ S(2.6, .02, 1.7), rgb('6A8AC0'))
    if win: put('box', T(x, 1.62, -1.95) @ S(.92, 1.0, .04), WHITE); put('box', T(x, 1.62, -1.93) @ S(.80, .88, .04), rgb('27346E'), .5); put('ball2', T(x + .22, 1.86, -1.91) @ S(.09, .09, .01), rgb('FFF6D0'), 1)
    if party: [put('cone', T(-1.6 + .2 * i, 2.28 - .16 * math.sin(math.pi * ((i % 8) / 8)), -1.85) @ RX(math.pi) @ S(.075, .20, .02), rgb(('EE3B3B', 'FFC533', '4F9BE8', '6BC84F')[i % 4]), .2) for i in range(17)]
def confetti(t, n=26, z=-.2, y=1.0): r = np.random.default_rng(8); [put('box', T(x, y + 1.7 - ((t * .7 + p) % 1) * 1.9, z + q) @ RZ(t * 5 + p * 9) @ RX(t * 4 + p * 7) @ S(.035, .055, .006), rgb(('EE3B3B', 'FFC533', '4F9BE8', '6BC84F', 'F08AC0')[i % 5]), .3) for i, (x, p, q) in enumerate(zip(r.uniform(-1.1, 1.1, n), r.uniform(0, 1, n), r.uniform(-.8, .5, n)))]
# ---------- shots ----------
def s_roof(t, u, d):
    """Frame 1: a man in a bathrobe flat on the roof of a moving car. The driver sings."""
    drive(t); b = .02 * abs(math.sin(t * 15)); R_ = T(0, b, -.2) @ RZ(.025 * math.sin(t * 6)); car(R_ @ RY(-math.pi / 2) @ T(0, 0, 0), rgb('F2C14E'), t)
    put('box', R_ @ T(0, .985, .655) @ RX(-.42) @ S(1.10, .52, .02), rgb('35406A')); P = R_ @ T(.18, 1.13, .60) @ S(.68); (folkhead(P @ RZ(.12 * math.sin(t * 6)), rgb(PETEL['skin']), rgb(PETEL['hair']), 'short', False, 'EE3B3B', .3, 0, .95, (0, 0), 'yell' if math.sin(t * 13) > -.1 else 'grin', False, False, t)); notes(-.35, 1.0, .72, t, 3, .45)
    sg = R_ @ T(.0, 2.16, -1.25); [put('cyl', R_ @ T(q * .4, 1.6, -1.25) @ S(.03, .9, .03), INK) for q in (1, -1)]; put('soft', sg @ S(1.12, .46, .24), rgb('EE3B3B'), .4); K.pic('pzs', lambda c: ctext(c, 'PIZZA', 256, 142, 150, WHITE), sg @ T(0, 0, .125) @ S(1.06, .42, 1), 512, 203, .7)
    M = R_ @ T(-.06, 1.44, -.86) @ RX(math.pi / 2 - .10) @ RZ(.05 * math.sin(t * 9)); f = .10 * math.sin(t * 23)
    you(M @ T(0, -.55, 0), t + .5, hands=((.58, 1.28, .34 + f * .3), (-.60, 1.30, .34 - f * .3)), feet=((.32 + f, .05, .0), (-.34 + f, .05, -.05)), nod=-1.38, tilt=.10 * math.sin(t * 7), eye=1.28, brow=1.0, by=10, mouth='yell' if u > .35 else 'grit', breath=False); [put('box', T(x, y, 1.0 - ((t * 9 + i) % 5)) @ S(.012, .012, .9), WHITE, .8) for i, (x, y) in enumerate(((-.95, 2.1), (.9, 1.9), (-.8, 1.5), (1.0, 2.4), (.2, 2.7), (-.4, 2.55)))]
    return shot((.16, 1.85, 3.15 - .12 * u), (.04, 1.20, 0), 38, t, dict(DUSK, ambs=(.60, .54, .66), ambg=(.46, .40, .48)), .010, hh=.2)
def s_told(t, u, d):
    """An hour ago: a very generous man."""
    porch(t, 1.0, night=False); g = w('roof', 'keep') - (t - u); k = ease(ramp(u, g - .1, g + .25)); H_ = you(T(-.02, .1, -.75), t, eye=.55, brow=.1, mouth='open' if u > g and math.sin(t * 21) > -.2 and t < L['roof'].t1 else 'smile', nod=-.08 * k, tilt=.08 * k, hands=((.30, 1.0, .18), (lerp(-.30, -.44, k), lerp(1.0, 1.44, k), .30)))
    B = T(.26, 1.08, -.40); put('box', B @ S(.52, .10, .50), rgb('D9A86A')); put('box', B @ T(0, .052, 0) @ S(.53, .01, .51), rgb('E8C08A')); p = person(T(.44, .0, .30) @ RY(math.pi + .75), t, **{**PETEL, **dict(hands=((.24, 1.02, .30), (-.24, 1.42, .30)))}); bill(T(.86, 1.50, .28) @ RY(.2) @ RZ(.1 * math.sin(t * 8)), .9, t, .1) if 0 else None
    return shot((.10, 1.62, 2.75 - .12 * u), (.12, 1.30, -.6), 37, t, dict(sun=(.3, .6, .9), sunc=(.7, .6, .46), ambs=(.56, .56, .62), ambg=(.42, .40, .40)), hh=.12)
def s_hund(t, u, d):
    """He sees which one it was."""
    rays('3FA35A', '6BC84F', t); k = back(ramp(u, 0, .16)); H_ = you(T(-.0, 0, -.45), 1.0, eye=1.3, brow=1.1, by=10, mouth='flat' if u < .35 else 'wobble', sweat=True, breath=False, look_=(.0, .75), hands=((.3, .8, .1), (-.3, .8, .1))); bill(T(0, 1.24, .30) @ RZ(-.08 + .03 * math.sin(t * 9)) @ RX(-.1), 1.35 * k, t, .10); [put('soft', T(s * .31, 1.20, .35) @ S(.09, .13, .06), rgb(PETEL['skin'])) for s in (1, -1)]; return shot((0, 1.52, punch(u, 2.7, 2.25)), (0, 1.22, 0), 36, t, RAY, .008, hh=.06)
def s_ask(t, u, d):
    """The hand is that close to it."""
    porch(t, 1.0, night=False); g = w('ask', 'hugging') - (t - u); k = ease(ramp(u, 0, .22)); r = ease(ramp(u, .45, 1.0)) * (1 - ease(ramp(u, g + .55, g + .75))); sq = .02 * math.sin(t * 9)
    you(T(-.26 + sq, .16, -.55), t, eye=1.2 if u > .5 else 1.0, brow=.9, mouth='grit' if u < g else 'flat', look_=(.9 * r, .5 * r), tilt=-.12, hands=((.30 + .20 * r, 1.02, .30 + .30 * r), (-.34, .95, .12)))
    P = T(.24 + sq, -.02, -.36) @ RY(-.95); H_ = pete(P, t, tilt=.42, yaw=.35, lean=.10, eye=0, brow=.8, mouth='yell' if math.sin(t * 9) > 0 else 'wobble', tear=True, hands=((-.10, 1.30, .46), (-.34, 1.22, .40))); drops(H_, t, 1.2); bill(T(.34, 1.16, .14) @ RZ(.15 + .06 * math.sin(t * 9)), .85, t, .1)
    return shot((.06, 1.66, 2.55 - .10 * u), (.05, 1.26, -.4), 37, t, dict(sun=(.3, .6, .9), sunc=(.7, .6, .46), ambs=(.56, .56, .62), ambg=(.42, .40, .40)), hh=.12)
def s_baby(t, u, d):
    """He has a picture with him."""
    porch(t, 1.0, night=False); H_ = pete(T(-.16, .1, -.55), t, eye=1.15, brow=1.0, mouth=talk('baby', t) if t < L['baby'].t1 else 'wobble', tear=True, tilt=.08, hands=((.26, 1.22, .36), (-.30, 1.0, .2))); shine(H_)
    P = T(.20, 1.30, -.06) @ RZ(-.08 + .04 * math.sin(t * 8)); put('soft', P @ S(.34, .41, .02), WHITE)
    def ph(c): c.set_source_rgb(*rgb('8FD0F0')); c.paint(); c.save(); c.translate(60, 70); c.scale(.78, .78); c.set_source_rgb(*SKIN); c.arc(256, 270, 210, 0, 7); c.fill(); c.set_source_rgb(*HAIR); c.arc(256, 48, 34, 0, 7); c.fill(); c.arc(284, 20, 26, 0, 7); c.fill(); face_you(c, -.6, 0, .7, 0, 0, 'flat', False, False, False); c.restore()
    K.pic('bph', ph, P @ T(0, .025, .013) @ S(.30, .31, 1), 512, 512, .3); return shot((0.0, 1.62, 2.15 - .15 * u), (.0, 1.32, -.4), 37, t, dict(sun=(.3, .6, .9), sunc=(.7, .6, .46), ambs=(.56, .56, .62), ambg=(.42, .40, .40)), hh=.1)
def s_damn(t, u, d): rays('2F6A8A', '4F9BC0', t); you(T(0, 0, 0), 1.0, eye=.6, brow=.2, mouth='flat', breath=False, hands=((.3, .8, .1), (-.3, .8, .1))); return shot((0, 1.60, 1.35 - .10 * u), (0, 1.48, 0), 36, t, RAY, 0, hh=.05)
RX_ = -.24
def rodder(t, pull=0.0, **k):
    """Greg halfway through the window; gives back the tip of the rod."""
    M = T(RX_, .42, -2.16); you(M, t, **{**dict(lean=.95, nod=-.85, hands=((.20, .92, 1.10), (-.18, .84, .96)), breath=False), **k}); a, b = at(M, (-.22, .78, .92)), at(M, (.24, 1.02, 1.14)); tip = (RX_ + .74 + .10 * pull, 2.30 - .52 * pull, -.72 + .3 * pull); m = (RX_ + .52, 2.12 - .10 * pull, -.98); put('cyl', along(a, b, .024), WOOD_D); put('cyl', along(b, m, .017), rgb('E0563F')); put('cyl', along(m, tip, .011), rgb('E0563F')); put('cyl20', T(*b) @ T(0, -.07, 0) @ RZ(math.pi / 2) @ S(.06, .05, .06), METAL); return tip
def couchw(M, t, **k): sofa(M @ S(.72, .9, .9), '4F9B8A'); return seat(M @ T(0, .0, .06), person, t, .48, **{**WIFEL, **k})
def s_rod(t, u, d):
    """Night. The window is full of him."""
    home(x=RX_); g = w('rod', 'catch') - (t - u); tip = rodder(t, .35 * ramp(u, g, g + .2), eye=.75 if u < g else 1.15, brow=-.8 if u < g else .6, mouth='smile' if u < g else 'open', look_=(.4, .6)); x = RX_ + .55; M = T(x - .10, 0, -.25); sofa(M @ S(.72, .9, .9), '4F9B8A'); r = u if u < g else g; hk = (tip[0] + .05 * math.sin(r * 4), lerp(1.75, 1.02, ease(ramp(u, .3, g))), -.62); put('cyl', along(tip, hk, .005), WHITE); ring(T(*hk) @ T(0, -.05, 0), .045, .014, METAL, 8)
    put('cyl', T(-.62, .75, -1.6) @ S(.02, 1.5, .02), INK); put('taper', T(-.62, 1.52, -1.6) @ S(.34, .28, .34), rgb('FFE9A8'), .8); return shot((.06, 1.55, 2.75 - .12 * u), (.06, 1.24, -1.0), 37, t, lamp(EVE, (-.6, 1.5, -1.2), (.7, .5, .3), 3), hh=.12)
def s_rod2(t, u, d):
    """Up she goes. She has a mug."""
    home(x=RX_); k = back(ramp(u, 0, .35)); tip = rodder(t, .9 + .1 * math.sin(t * 30), eye=1.28, brow=1.0, by=8, mouth='grit', sweat=True, look_=(.4, .7)); y = .42 * k; M = T(.46, y - .06, -.25) @ RZ(.10 * math.sin(t * 7)); couchw(M, t, eye=1.2, brow=.9, mouth='open', hands=((.34, .82, .30), (-.30, .80, .26)), look_=(-.3, -.8)); mug(M @ T(-.30, .90, .34), WHITE); put('cyl', along(tip, at(M, (.24, .92, -.32)), .006), WHITE); put('cyl', T(-.62, .75, -1.6) @ S(.02, 1.5, .02), INK); put('taper', T(-.62, 1.52, -1.6) @ S(.34, .28, .34), rgb('FFE9A8'), .8)
    return shot((.10, 1.60, 3.5 - .10 * u), (.14, 1.24, -.8), 37, t, lamp(EVE, (-.6, 1.5, -1.2), (.7, .5, .3), 3), .010, hh=.12)
def s_wife(t, u, d):
    """She knows that face."""
    home(win=False); M = T(0, .42, -.4) @ RZ(.07 * math.sin(t * 5)); H_ = couchw(M, t, eye=1.2, brow=.7, by=8, mouth='grin' if math.sin(t * 19) < -.3 or t > L['wife'].t1 else 'yell', look_=(0, 0), hands=((.42, 1.42, .28), (-.46, 1.36, .26)), tilt=.05); shine(H_); put('cyl', along(at(M, (.30, .92, -.30)), (.5, 3.2, -.5), .006), WHITE); board(T(0, 2.12, -1.94), ('KEEP', 'CHANGE'), .1, .1) if 0 else None; confetti(t, 18, .0, 1.2) if u > .9 else None
    return shot((0, 1.72, punch(u, 2.6, 2.0)), (0, 1.44, -.4), 37, t, EVE, .006, hh=.12)
def cakeg(M, t):
    put('cyl20', M @ T(0, .02, 0) @ S(.44, .03, .44), rgb('C4CCDA')); put('cyl20', M @ T(0, .17, 0) @ S(.38, .28, .38), rgb('FF9AC0')); [put('ball', M @ T(.38 * math.cos(a), .30, .38 * math.sin(a)) @ S(.055), WHITE) for a in np.arange(16) * .393]; put('cyl20', M @ T(0, .315, 0) @ S(.36, .02, .36), WHITE)
    P = M @ T(0, .60, -.10); put('soft', P @ S(.58, .58, .05), rgb('8FD0F0')); K.pic('gck', lambda c: gface(c, 1.0), P @ T(0, 0, .03) @ S(.50, .50, 1), 512, 512, .2); [(put('cyl', M @ T(x, .42, .20) @ S(.013, .18, .013), RED), put('ball', M @ T(x, .545 + .01 * math.sin(t * 20 + x * 9), .20) @ S(.018, .035, .018), rgb('FFD23F'), 1)) for x in (-.24, .24)]
def s_cake(t, u, d): home(1, False, 'F2C98A'); board(T(0, 2.02, -1.90), 'THANK YOU, HUNDRED GUY', 1.30, .24, 'EE5A8A', 'FBF7EE', .2); put('box', T(0, .40, 0) @ S(1.5, .84, .8), WHITE); cakeg(T(0, .83 + .10 * (1 - back(ramp(u, 0, .2))), .05), t); H_ = pete(T(-.42, 0, -.75), t, eye=0, brow=.6, mouth='grin', hands=((.30, 1.6, .1), (-.40, 1.6, .1))); person(T(.46, 0, -.75), t, **{**WIFEL, **dict(eye=1.1, mouth='grin', hands=((.40, 1.6, .1), (-.30, 1.6, .1)))}); confetti(t); return shot((0, 1.66, punch(u, 2.9, 2.55)), (0, 1.36, -.3), 37, t, OFF, hh=.1)
def s_band(t, u, d): home(1, False, 'F2C98A'); bandman(T(-.46, 0, -.9), t, 'drum'); bandman(T(.44, 0, -.9), t + .3, 'tuba', '8A5638'); bandman(T(.02, 0, -.35) @ S(.96), t + .6, 'trumpet', 'C98A5E'); confetti(t); return shot((0, 1.55, punch(u, 3.2, 2.85)), (0, 1.34, -.4), 37, t, OFF, .010, hh=.1)
def s_tat(t, u, d):
    """Fresh. It is still wrapped."""
    home(1, False, 'F2C98A'); k = back(ramp(u, .02, .2)); H_ = person(T(.16, 0, -.3), t, **{**GRAN, **dict(eye=.7, brow=-.7, mouth='grin', yaw=-.15, tilt=.06, hands=((.34, .92, .22), (-.42, 1.10, .20)))}); specs(H_); put('soft', H_ @ T(0, .10, .19) @ S(.36, .06, .05), RED)
    A = T(-.40, 1.40, .04) @ RZ(.18); sk = rgb(GRAN['skin']); put('cyl20', along((-.02, 1.22, -.12), (-.50, 1.18, .02), .105), sk); put('ball2', T(-.27, 1.27, -.02) @ S(.19, .165, .13), sk); put('cyl', along((-.50, 1.16, .02), (-.46, 1.66, .02), .085), sk); put('ball', T(-.46, 1.72, .02) @ S(.105), sk); K.pic('gtt', lambda c: gface(c), T(-.27, 1.28, .118) @ S(.27 * k, .27 * k, 1), 512, 512, .1); [put('box', T(-.27, 1.28, .13) @ RZ(a + t) @ T(0, .24, 0) @ S(.015, .07, .004), GOLD, 1) for a in np.arange(8) * .785]; confetti(t, 16, -.6)
    return shot((-.10, 1.56, punch(u, 2.6, 2.3)), (-.10, 1.28, -.2), 37, t, OFF, hh=.1)
def tab(x=0): put('soft', T(x, .74, 0) @ S(1.5, .07, .66), WOOD); [put('box', T(x + q, .36, 0) @ S(.07, .72, .5), WOOD_D) for q in (-.62, .62)]
def s_has(t, u, d):
    """Light from above, a choir, and a very small fist."""
    room(rgb('4A3A5E'), rgb('3A2E4A'), -2.0); tab(); [put('cone20', T(0, 2.3, -.3) @ S(.62, 3.0, .3), rgb('FFF3B0'), .0) for _ in ()]; [put('box', T(0, 1.35, -.9) @ RZ(a + t * .4) @ T(0, 1.0, 0) @ S(.09, 1.1, .004), rgb('FFD23F'), .9) for a in np.arange(12) * math.pi / 6]; H_ = baby(T(0, .78, -.05) @ S(1.12), t, mouth='flat', eye=.6, brow=-.8, hands=((.27, .66 + .03 * math.sin(t * 9), .12), (-.20, .32, .12)), look_=(0, 0)); bill(T(.30, 1.70 + .03 * math.sin(t * 9), .15) @ RZ(-.12), .85, t, .15); return shot((.10, 1.52, 2.45 - .18 * u), (.10, 1.24, 0), 37, t, dict(RAY, ambs=(.66, .62, .62)), hh=.1)
def wrestle(t, a, gk={}, bk={}, dy=0.0):
    """a: 0 straight up, 1 his hand is flat on the table (toward him)."""
    M = T(-.50, 0, -.16) @ RY(.85); B = T(.44, .775, -.10) @ RY(-.85) @ S(1.08); h = (lerp(-.02, -.24, a), lerp(1.14, .86, a), .06); you(M, t, **{**dict(hip=.50, feet=((.14, 0, .1), (-.14, 0, -.2)), lean=.10, hands=(loc(M, h), (-.26, .84, .24)), yaw=-.35), **gk}); H_ = baby(B, t, **{**dict(hands=((.16, .24, .16), loc(B, (h[0] + .035, h[1] + .02, h[2] + .02))), eye=.55, brow=-.7, mouth='flat', yaw=.35), **bk}); bill(T(.62, 1.02, .16) @ RZ(.1), .62, t, .06); return H_
def s_arm(t, u, d): home(1, False, 'F2C98A'); tab(); q = .10 * math.sin(t * 13) * math.sin(t * 3); wrestle(t, .12 + q, dict(eye=1.1, brow=-1.2, mouth='grit', sweat=True, look_=(.8, .1), tilt=.05 * math.sin(t * 31))); [person(T(x, 0, -1.25), t + i, **{**p, **dict(eye=1.1, mouth='yell' if math.sin(t * 9 + i * 2) > 0 else 'grin', hands=((.36, 1.6 + .06 * math.sin(t * 11 + i), .1), (-.36, 1.6 + .06 * math.sin(t * 12 + i), .1)))}) for i, (x, p) in enumerate(((-.02, GRAN),))]; return shot((0, 1.55, 2.95 - .16 * u), (0, 1.18, -.1), 37, t, OFF, .006, hh=.12)
def s_lose(t, u, d):
    """Once. And then through the table."""
    home(1, False, 'F2C98A'); g = w('lose', 'twice') - (t - u); two = u >= g - .04
    if not two: k = ramp(u, .0, .10); tab(); wrestle(t, k, dict(eye=1.25, brow=1.0, mouth='yell', lean=.10 + .18 * k, tilt=.25 * k), dict(eye=.5)); return shot((0, 1.52, 2.7), (0, 1.22, -.1), 37, t, OFF, .05 * math.exp(-u * 6), hh=.08)
    v = u - g + .04; j = math.exp(-v * 5); [put('soft', T(s * (.46), .46, 0) @ RZ(-s * .75) @ S(.80, .07, .66), WOOD) for s in (1, -1)]; [put('box', T(s * .74, .30, .1) @ RZ(s * .3) @ S(.07, .60, .5), WOOD_D) for s in (1, -1)]; M = T(-.28, .0, .10); you(M @ RZ(.25) @ T(.1, 0, 0), t, hip=.40, feet=((.30, .02, .5), (-.30, .02, .4)), hands=((.36, .42, .36), (-.42, .60, .2)), eye=.35, brow=1.0, mouth='wobble', breath=False)
    baby(T(.26, .86, -.05) @ S(1.15), t, eye=.5, brow=-.8, mouth='flat', hands=((.34, .70, .06), (-.34, .70, .06)), yaw=-.0); [put('box', T(.26 + s * .09, .56, 0) @ S(.05, .62, .05), WOOD_D) for s in ()]; put('soft', T(.26, .43, -.05) @ S(.46, .86, .44), rgb('4F9BE8')); [put('box', T(1.1 * v * math.cos(a) * q, .8 + 1.6 * v * q - 3 * v * v, .2 + .3 * math.sin(a)) @ RZ(a * 3 + v * 9) @ S(.05, .16, .03), WOOD) for a, q in ((.3, 1), (1, 1.3), (1.8, .9), (2.6, 1.2), (3.0, .8), (.7, .7))]
    return shot((-.06, 1.60, 2.95), (-.06, 1.08, -.1), 37, t, OFF, .06 * j, hh=.08)
def s_diap(t, u, d):
    """He does not look away. Not once."""
    home(1, False, 'F2C98A'); o = t - u; g = w('diap', 'sticks') - o; e = w('diap', 'diaper') - o; k = ease(ramp(u, g - .05, e - .05)); put('soft', T(0, .35, -.05) @ S(.70, .86, .55), rgb('4F9BE8')); B = T(0, .78, 0) @ S(1.22); by_ = lerp(.40, .20, k); H_ = baby(B, t, eye=.55, brow=-1.0, mouth='flat', hands=((lerp(.27, .15, k), by_, lerp(.16, .17, k)), (-.20, .28, .14)), look_=(0, 0)); f = B @ T(lerp(.29, .10, k), lerp(.44, .20, k), lerp(.22, .175, k)); bill(f @ RZ(lerp(0, 1.45, k)), lerp(.75, .52, k), t, .08 * (1 - k))
    return shot((.09, 1.52, 2.35 - .30 * ease(u / d)), (.09, 1.16, 0), 37, t, OFF, hh=.06)
def s_face(t, u, d):
    """The face."""
    k = ramp(u, .0, .5); rays('C8703A', 'E8A04A', t * .4); B = T(.012 * math.sin(t * 60) * k, .78, 0) @ S(1.22); H_ = baby(B, t, eye=lerp(.7, 1.25, k), brow=-1.2, mouth='grit' if u > .12 else 'wobble', hands=((.20, .26, .20), (-.20, .26, .20)), look_=(0, 0)); [put('ball', H_ @ T(s * .13, -.06, .165) @ S(.05, .035, .02), rgb('EE5A5A')) for s in (1, -1)]; bill(B @ T(.10, .22, .17) @ RZ(1.45), .5); u > .35 and stink(0, .95, -.3, t, 9, 1.4); return shot((0, 1.60, lerp(1.7, 1.25, ease(k))), (0, 1.40, 0), 37, t, RAY, .010 * k, hh=.05)
def s_shit(t, u, d): home(1, False, 'F2C98A'); g = L['shit'].words[1][1] - (t - u); H_ = you(T(0, 0, -.2), 1.0, eye=1.3 if u < g else .45, brow=1.1, by=10 if u < g else 0, mouth='open' if u < g else 'flat', breath=False, hands=((.3, .8, .1), (-.3, .8, .1))); stink(.40, .95, .2, t, 7); stink(-.42, .85, .2, t + .4, 7); return shot((0, 1.62, 1.75 - .15 * u), (0, 1.42, -.2), 37, t, OFF, hh=.05)
def nappy(M, t, s=1.0): M = M @ S(s); put('ball2', M @ S(.17, .125, .13), WHITE); [put('soft', M @ T(q * .11, .05, .09) @ RZ(q * .5) @ S(.10, .05, .03), rgb('8FD0F0')) for q in (1, -1)]; put('ball', M @ T(.02, -.03, .10) @ S(.07, .05, .04), rgb('C9A06A')); bill(M @ T(.06, .15, .02) @ RZ(1.25), .62)
def give(t, u, k=1.0, **q):
    """Pete's hands around his hands around it."""
    home(1, False, 'F2C98A'); gk, pk = q.get('g', {}), q.get('p', {}); M = T(-.36, 0, -.30) @ RY(.55); P = T(.40, 0, -.30) @ RY(-.55); c = (.0, 1.06, .16); y = lerp(1.35, 1.06, k); c = (0, y, .16); h1 = you(M, t, **{**dict(eye=1.2, brow=1.0, mouth='wobble', hands=(loc(M, (.02, y - .11, .12)), loc(M, (-.13, y - .08, .16))), yaw=-.25), **gk}); H_ = pete(P, t, **{**dict(eye=1.0, brow=1.0, mouth='smile', tear=True, hands=(loc(P, (.14, y - .06, .16)), loc(P, (.06, y + .02, .06))), yaw=.25), **pk}); nappy(T(*c), t, .95); stink(0, y + .10, .1, t, 6, .7, .45); return H_
def s_dad(t, u, d): g = w('dad', 'wipes') - (t - u); a = w('dad', 'hands') - (t - u); b = ease(ramp(u, g - .15, g + .1)); P = T(.40, 0, -.30) @ RY(-.55); give(t, u, ease(ramp(u, a - .5, a)), p=dict(hands=(loc(P, (.14, 1.0, .16)), (lerp(-.10, -.06, b), lerp(1.06, 1.58, b), lerp(.36, .30, b))), eye=0 if u > g else 1.0), g=dict(look_=(.6, .9) if u > a - .2 else (.8, 0))); return shot((0, 1.60, 2.70 - .10 * u), (.02, 1.30, -.2), 37, t, OFF, hh=.12)
def s_dad0(t, u, d):
    """Dad at work. One sees only the back and the cloud."""
    home(1, False, 'F2C98A'); put('box', T(0, .42, .0) @ S(1.3, .84, .7), WHITE); H_ = pete(T(.0, 0, -.62), t, eye=1.0, brow=.8, mouth='smile', nod=.18, look_=(0, .8), hands=((.26 + .05 * math.sin(t * 17), 1.06, .36), (-.26 - .05 * math.sin(t * 19), 1.06, .36))); put('soft', T(0, .98, .12) @ S(.80, .26, .05), rgb('8FD0F0')); [put('ball', T(s * .16 + .04 * math.sin(t * 9 + s), 1.20 + .03 * math.sin(t * 11 + s), -.02) @ S(.055, .06, .06), SKIN) for s in (1, -1)]; stink(-.42, 1.05, -.1, t, 6, .9); stink(.44, 1.05, -.1, t + .5, 6, .9); [put('ball', T((-1) ** i * .6 * ((t * 1.1 + i / 6) % 1), 1.2 + .8 * ((t * 1.1 + i / 6) % 1) - .5 * ((t * 1.1 + i / 6) % 1) ** 2, -.1) @ S(.07), WHITE) for i in range(6)]; return shot((0, 1.62, 2.55), (0, 1.32, -.3), 37, t, OFF, hh=.1)
def s_keep(t, u, d):
    """His own words. Then nobody says anything, and the baby salutes."""
    a = L['keep'].t1 - (t - u) + .12
    if u < a: give(t, u, g=dict(look_=(.9, 0), eye=1.1, brow=.5, mouth='flat'), p=dict(mouth=talk('keep', t), eye=1.05, tear=True, look_=(-.8, 0))); return shot((.20, 1.62, punch(u, 2.3, 1.9)), (.18, 1.40, -.2), 37, t, OFF, hh=.1)
    v = u - a; home(1, False, 'F2C98A'); you(T(-.06, 0, -.15), t, eye=lerp(1.2, .55, ramp(v, .35, .5)), brow=.3, mouth='flat', look_=(0, .9) if v < .35 else (0, 0), breath=False, hands=((.13, 1.02, .34), (-.13, 1.02, .34))); nappy(T(-.06, 1.13, .24), t, 1.15); stink(-.46, 1.08, .1, t, 5, .7, .7); stink(.22, 1.05, .1, t + .4, 5, .6, .3); P = T(.50, 0, -.65); pete(P, t, eye=0, brow=.8, mouth='smile', tear=True, tilt=-.12, hands=((.12, .86, .32), (-.18, .86, .32))); s = ease(ramp(v, .55, .75)); B = P @ T(-.02, .84, .30) @ S(.72); baby(B, t, eye=.55, brow=-.6, mouth='flat' if s < .5 else 'smile', hands=((.17, .30, .10), (lerp(-.17, -.17, s), lerp(.30, .72, s), lerp(.10, .22, s)))); return shot((.10, 1.62, 2.6 - .10 * v), (.10, 1.24, -.2), 37, t, OFF, hh=.08)
WIDE.update(s_roof=1.12, s_told=1.15, s_ask=1.12, s_rod=1.12, s_rod2=1.15, s_cake=1.2, s_band=1.22, s_arm=1.25, s_lose=1.3, s_dad=1.2, s_dad0=1.1, s_keep=1.2, s_wife=1.2, s_tat=1.1)
o = lambda k: L[k].t0 - .04
run('gg35', [(0, s_roof), (w('roof', 'because') - .04, s_told), (o('hund'), s_hund), (o('ask'), s_ask), (o('baby'), s_baby), (o('damn'), s_damn), (o('rod'), s_rod), (o('rod2'), s_rod2), (o('wife'), s_wife), (o('cake'), s_cake), (w('cake', 'band') - .42, s_band), (w('cake', 'grandma') - .04, s_tat), (o('arm'), s_has), (w('arm', 'so') - .04, s_arm), (o('lose'), s_lose), (o('diap'), s_diap), (w('diap', 'makes') - .06, s_face), (o('shit'), s_shit), (o('dad'), s_dad0), (w('dad', 'puts') - .06, s_dad), (o('keep'), s_keep)], TOTAL)
if __name__ == '__main__': main('gg35')
