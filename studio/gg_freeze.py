"""The "he freezes and they take him for a statue" stories (GG122 to GG128, Evan's scripts): places, people and shots they share. A video sets E.* with setup('ggNNN', cfg) and builds its list with add(line, shot, ...)."""
import importlib
import gg_base as GB, gg_cast as C
from gg_folk import *
from gg_base import *
from g3d import fast
fast(C.K); K = C.K; TN = [0.0]; X = dict()
RAY = dict(sun=(.30, .70, .85), sunc=(.42, .36, .30), ambs=(.74, .68, .66), ambg=(.58, .50, .48), fogd=0)
COPU = dict(skin='EBB58E', hair='3A2A22', top='34508E', legs='27335C', hat='27335C', tie='1D1B2A', stache=True, wide=1.08); JAN = dict(skin='C98A5E', hair='8A8F9E', top='5A8A5A', legs='4A5A4A', hat='5A8A5A', stache=True); NURSE = dict(skin='8A5638', hair='1D1512', top='8AD8D0', legs='8AD8D0', style='bun'); STEW = dict(skin='F0B48A', hair='B8432E', top='2A3F8A', legs='2A3F8A', style='bun', skirt=True, tie='EE3B3B'); SECU = dict(skin='6E4530', hair='4A2E20', top='F2D03A', legs='2A2530', style='bald', stripe='E8ECF4', wide=1.2); BOUNCE = dict(skin='D9A074', hair='1D1512', top='1D1B2A', legs='1D1B2A', style='bald', wide=1.35)
TRUCKER = dict(skin='E3A67A', hair='8A5A34', top='B8432E', legs='3A4A7A', hat='4DB356', stache=True, wide=1.2); ROCKER = dict(skin='F4C6A0', hair='F08AC0', top='241A2E', legs='241A2E', style='long'); BDAD = dict(skin='EBC09A', hair='9A9FB0', top='8AB85A', legs='6A5A48', style='curl', stache=True); SURGEON = dict(skin='E3A67A', hair='2A1E1A', top='4DA8A0', legs='4DA8A0', hat='4DA8A0', stache=False); DJ = dict(skin='8A5638', hair='1D1512', top='7A3AD0', legs='1D1B2A'); PRINC = dict(skin='F2B98C', hair='C9CCD6', top='6A4A3A', legs='4A3A34', style='bald', stache=True, tie='B8323F'); PILOT = dict(skin='F0B48A', hair='4A4038', top='FBF7EE', legs='1D2A4A', tie='1D2A4A', stache=True)
def rays(c1, c2, t=0.0, z=-1.6, y=1.5): put('box', T(0, y, z - .1) @ S(14, 14, .05), rgb(c1), .8); [put('cone', T(0, y, z) @ RZ(a + t * .8) @ T(0, 3.1, 0) @ RX(math.pi) @ S(.85, 6.2, .02), rgb(c2), .8) for a in np.arange(12) * math.pi / 6]
def shot(eye, to, fov, t, light, a=0.0, **k): x, y = a * math.sin(t * 71), a * math.sin(t * 93 + 1); return cam((eye[0] + x, eye[1] + y, eye[2]), (to[0] + x * .4, to[1] + y * .4, to[2]), fov, t, light, **k)
def punch(u, a, b, d=.14): return lerp(a, b, back(ramp(u, 0, d)))
def yell(t, r=16): return 'yell' if math.sin(t * r) > -.3 else 'open'
# ---------- things ----------
def toilet(M, col=WHITE): put('taper', M @ T(0, .19, .02) @ S(.30, .38, .38), col); put('cyl20', M @ T(0, .42, .06) @ S(.23, .10, .28), col); put('cyl20', M @ T(0, .48, .06) @ S(.25, .03, .30), mix(col, INK, .10)); put('soft', M @ T(0, .72, -.26) @ S(.50, .48, .20), col); put('soft', M @ T(0, .98, -.26) @ S(.54, .06, .24), mix(col, INK, .06)); put('ball', M @ T(-.17, .86, -.14) @ S(.035), METAL)
def paperroll(M): put('cyl20', M @ RZ(math.pi / 2) @ S(.075, .13, .075), WHITE); put('box', M @ T(0, -.10, .07) @ S(.12, .20, .006), WHITE)
def boxers(M): [put('cyl', M @ T(s * .15, .11, .02) @ S(.115, .10, .13), rgb('EE5A8A')) for s in (1, -1)]; put('soft', M @ T(0, .11, .0) @ S(.32, .09, .16), rgb('EE5A8A')); [put('ball', M @ T(x, .13, .10) @ S(.022), WHITE) for x in (-.20, -.08, .06, .19)]
def web(M, s=1.0): [put('cyl', M @ along((0, 0, 0), (s * .5 * math.cos(a), -s * .5 * math.sin(a), 0), .006), WHITE) for a in (.05, .5, 1.0, 1.5)]; [put('cyl', M @ along((r * math.cos(a), -r * math.sin(a), 0), (r * math.cos(b), -r * math.sin(b), 0), .005), WHITE) for r in (.16 * s, .30 * s, .43 * s) for a, b in ((.05, .5), (.5, 1.0), (1.0, 1.5))]
def beard(H_, col, n=5): [put('rock', H_ @ T(x, -.19 - .085 * j, .13 - .02 * j) @ S(.095 - .012 * j), col) for j in range(n) for x in ((-.08, .08) if j < 2 else (0,))]
def clockf(M, h): put('cyl20', M @ RX(math.pi / 2) @ S(.82, .06, .82), GOLD); put('cyl20', M @ T(0, 0, .02) @ RX(math.pi / 2) @ S(.74, .06, .74), WHITE); [put('box', M @ T(0, 0, .056) @ RZ(-i * math.pi / 6) @ T(0, .62, 0) @ S(.05, .13, .01), INK) for i in range(12)]; put('box', M @ T(0, 0, .062) @ RZ(-h * math.pi / 6) @ T(0, .18, 0) @ S(.085, .40, .01), INK); put('box', M @ T(0, 0, .068) @ RZ(-h * 2 * math.pi) @ T(0, .27, 0) @ S(.05, .58, .01), RED)
def tiles(c1, c2, z, w=9): put('box', T(0, 1.7, z) @ S(w, 5, .08), rgb(c1)); [put('box', T(-3 + .5 * i, 1.7, z + .045) @ S(.018, 5, .01), rgb(c2)) for i in range(13)]; [put('box', T(0, .1 + .5 * i, z + .045) @ S(w, .018, .01), rgb(c2)) for i in range(8)]
def ground(c, z=0): put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb(c))
def stallwall(x, c, z=-.55): put('box', T(x, 1.12, z) @ S(.06, 1.85, 1.35), rgb(c)); put('cyl', T(x, .10, z + .6) @ S(.03, .22, .03), METAL)
# ---------- places: f(t, lit). x = 0 is Greg, x = 1.32 the other one ----------
def p_truck(t):
    ground('8A6A4A'); put('box', T(0, 1.6, -1.6) @ S(9, 4, .1), rgb('D8DCE6')); [put('box', T(-3 + .6 * i, 1.6, -1.52) @ S(.06, 4, .06), rgb('B4BACA')) for i in range(11)]; [put('box', T(-3 + .3 * i, .003, 0) @ S(.02, .01, 9), rgb('6A4E34')) for i in range(21)]
    for x, y, w, h, c in ((-1.25, .35, .75, .7, 'C98F55'), (-1.35, .98, .6, .55, 'D8A468'), (-1.2, 1.5, .55, .48, 'C98F55'), (2.4, .4, .8, .8, 'C98F55'), (2.45, 1.05, .6, .5, 'D8A468')): put('soft', T(x, y, -1.15) @ S(w, h, .6), rgb(c)); put('box', T(x, y, -.845) @ S(w, .07, .01), rgb('F2D9A8'))
    put('cyl', T(.66, 1.0, -1.3) @ S(.03, 1.9, .03), GOLD); put('cone20', T(.66, 1.95, -1.3) @ S(.26, .34, .26), rgb('F2C14E'))
def p_porta(t):
    ground('6BA84F'); [put('box', T(-2.2 + 1.32 * i, 1.35, -1.35) @ S(1.26, 2.7, .06), rgb('3A7FD0')) for i in range(5)]; [put('box', T(-.66 + 1.32 * i, 1.35, -.72) @ S(.07, 2.7, 1.25), rgb('2F6AB8')) for i in range(-1, 4)]; [put('soft', T(-2.64 + 1.32 * i + (0), 2.72, -.7) @ S(1.30, .16, 1.4), WHITE) for i in range(5)]; [(put('box', T(x - .42, .52, -1.0) @ S(.34, 1.04, .5), rgb('2A4A6A')), put('cyl20', T(x - .42, 1.05, -1.0) @ S(.15, .05, .2), INK)) for x in (0, 1.32)]; [K.pic('graf', lambda c: (ctext(c, 'JIM WAS HERE', 256, 80, 62, INK), ctext(c, 'JIM IS STILL HERE', 256, 160, 52, INK)), T(1.42, 2.05, -1.31) @ S(.62, .24, 1), 512, 200)]
def bench2(x): [put('soft', T(x, .46, -1.0 + .15 * i) @ S(1.15, .05, .12), WOOD) for i in range(3)]; [put('soft', T(x, .68 + .16 * i, -1.10) @ S(1.15, .12, .04), WOOD) for i in range(2)]; [put('box', T(x + s * .48, .23, -.85) @ S(.06, .46, .34), INK) for s in (1, -1)]
def p_park(t): lawn(); [tree(T(x, 0, z), s, kind=k) for x, z, s, k in ((-2.6, -4.5, 1.0, 0), (3.4, -5, 1.2, 1), (.7, -7, 1.3, 0), (-5, -7, 1.3, 1))]; cloud(-5, 9, -34); cloud(7, 12, -38, 1.3); tufts(-3, 4, -3, 2, 60, GRASS); bench2(-.35); bench2(1.42); put('box', T(0, .01, .75) @ S(40, .02, 1.0), rgb('D9D4C8'))
def cubicles(c1, c2, wall, floor_): ground(floor_); tiles(wall[0], wall[1], -1.45); [stallwall(x, c1) for x in (-.66, .66, 1.98)]; [put('box', T(x, 2.08, .13) @ S(.10, .06, .06), METAL) for x in (-.66, .66, 1.98)]; put('box', T(.66, 2.10, .13) @ S(4, .06, .06), METAL)
def p_hosp(t): cubicles('7FC8C0', '', ('E6F4F2', 'BFDCD8'), 'A8C4C0'); k = .5 + .5 * math.sin(t * 9); put('ball', T(0, 2.55, -1.3) @ S(.16, .12, .16), rgb('FF4030') if k > .5 else rgb('7A2020'), k)
def p_school(t): cubicles('E8A23A', '', ('F2E3C0', 'D8C49A'), 'B87A4A'); K.pic('grf2', lambda c: (ctext(c, 'I HATE MATH', 256, 84, 70, rgb('3A5AA0')), ctext(c, '2 + 2 = NO', 256, 170, 64, RED)), T(-.02, 1.95, -1.40) @ S(.80, .32, 1), 512, 206)
def p_alley(t): ground('4A4E62'); put('box', T(0, 2.4, -1.4) @ S(12, 6, .1), rgb('7A4048')); [put('box', T(0, .28 * i, -1.34) @ S(12, .02, .02), rgb('9A5A5E')) for i in range(18)]; k = .6 + .4 * (math.sin(t * 7) > -.6); put('soft', T(.66, 2.78, -1.30) @ S(1.5, .52, .06), INK); K.pic('club', lambda c: ctext(c, 'CLUB', 256, 130, 150, rgb('FF5AC0')), T(.66, 2.78, -1.26) @ S(1.40, .46, 1), 512, 170, k); put('soft', T(-1.35, .55, -.9) @ S(.95, 1.1, .7), rgb('3F7A5A')); put('soft', T(-1.35, 1.14, -.9) @ S(1.0, .10, .75), rgb('2F5A44')); [(put('soft', T(x - .40, .42, -.52) @ S(.52, .84, .36), rgb('C98F55')), put('box', T(x - .40, .60, -.335) @ S(.52, .06, .01), rgb('F2D9A8'))) for x in (0, 1.32)]
def p_plane(t): sh = .02 * math.sin(t * 37); ground('5A6A8A'); put('box', T(.66, 1.5, -1.35) @ S(9, 4, .1), rgb('EDEAE2')); [put('box', T(x, 1.4, -.62) @ S(.08, 3.2, 1.45), rgb('D8D4CA')) for x in (-.66, .66, 1.98)]; [(put('soft', T(x, 1.95, -1.28) @ S(.44, .56, .05), rgb('C4C0B6')), put('soft', T(x, 1.95 , -1.25) @ S(.34, .46, .05), rgb('8FD0F0'), .7), put('ball', T(x + .6 * math.sin(t * 2 + x) * .2, 1.90 + sh * 3, -1.22) @ S(.10, .05, .01), WHITE, .9)) for x in (0, 1.32)]; k = math.sin(t * 6) > -.4; put('soft', T(-.40, 2.35, -1.28) @ S(.36, .15, .04), INK); K.pic(('sb', k), lambda c: ctext(c, 'SIT DOWN', 150, 76, 56, rgb('FF9A2A') if k else rgb('6A4A2A')), T(-.40, 2.35, -1.255) @ S(.34, .13, 1), 300, 114, 1.0)
LT = dict(truck=dict(sun=(.2, .55, .9), sunc=(.50, .44, .34), ambs=(.58, .56, .58), ambg=(.42, .38, .38), fogd=0), porta=dict(sun=(.25, .55, .9), sunc=(.60, .52, .40), ambs=(.58, .60, .68), ambg=(.40, .40, .44)), park=dict(sun=(.40, .75, .85)), hosp=dict(sun=(.15, .6, .9), sunc=(.42, .42, .40), ambs=(.66, .68, .70), ambg=(.50, .52, .54), fogd=0), school=dict(sun=(.2, .6, .9), sunc=(.48, .42, .32), ambs=(.60, .56, .54), ambg=(.44, .38, .36), fogd=0), alley=dict(sun=(-.4, .6, .8), sunc=(.30, .34, .56), ambs=(.44, .42, .66), ambg=(.32, .28, .44), low=rgb('2B2C58'), high=rgb('0D1030'), fogd=0, lampp=(.66, 2.6, -.4), lampc=(.55, .22, .45), lampr=4.0), plane=dict(sun=(.15, .55, .9), sunc=(.42, .38, .32), ambs=(.66, .64, .64), ambg=(.50, .48, .48), fogd=0))
PL = dict(truck=p_truck, porta=p_porta, park=p_park, hosp=p_hosp, school=p_school, alley=p_alley, plane=p_plane)
# ---------- the people in place ----------
FRZ = dict(breath=False, eye=1.15, brow=.9, by=8, mouth='flat')
def someone(kind, x, t, fn, seat=None, **k):
    """sit, stand (sideways, a box in front) or kneel."""
    seat = seat or X['pose']; j = k.pop('j', 0.0)
    if seat == 'sit': toilet(T(x, 0, -.92)); boxers(T(x, 0, -.26)); M = T(x + j, 0, -.80); d = dict(hip=.60, feet=((.15, 0, .46), (-.15, 0, .46)), lean=.10, hands=((.17, .80, .36), (-.17, .80, .36)))
    elif seat == 'stand': M = T(x + .14 + j, 0, -.72) @ RY(-1.05); d = dict(hands=((.06, .92, .26), (-.06, .92, .26)), yaw=.85)
    else: M = T(x + .40 + j, 0, -.48) @ RY(-.35); d = dict(hip=.62, feet=((.14, 0, .10), (-.14, 0, -.20)), lean=.16, hands=((.16, .92, .40), (-.16, .92, .40)), yaw=.25)
    H_ = fn(M, t, **{**d, **k})
    if seat == 'kneel': diaper(M @ T(0, .96, .44), t); kidb(x - .42, t, kind)
    return H_
def diaper(M, t): put('soft', M @ S(.30, .05, .20), WHITE); put('soft', M @ T(0, .025, 0) @ S(.16, .02, .11), rgb('8A5A2C')); [put('soft', M @ T(s * .17, .02, 0) @ S(.05, .03, .09), rgb('8FD0F0')) for s in (1, -1)]; [put('ball', M @ T(-.08 + .08 * i + .02 * math.sin(t * 4 + i), .10 + .22 * ((t * .5 + i / 3) % 1), 0) @ S(.030 * (1 - ((t * .5 + i / 3) % 1) * .7)), rgb('9BE82A'), .6) for i in range(3)]
def kidb(x, t, kind): old_ = kind == 'other'; M = T(x, .46, -.80); H_ = baby(M @ S(.95), t, shades=old_, mouth='flat' if old_ else 'grin', eye=.8 if old_ else 1.1, brow=-.5 if old_ else 0, look_=(.6, 0)); old_ and (put('soft', M @ T(0, .30, .26) @ RX(-.3) @ S(.46, .34, .01), rgb('F4F0E0')), K.pic('news', lambda c: (ctext(c, 'NEWS', 200, 80, 84, INK), [(c.set_source_rgb(.6, .6, .6), c.rectangle(30, 110 + 26 * i, 340, 10), c.fill()) for i in range(6)]), M @ T(0, .30, .268) @ RX(-.3) @ S(.44, .32, 1), 400, 290))
def greg(t, **k): return someone('greg', 0, t, you, **{**FRZ, **k})
def other(t, **k):
    look = X['other']; H_ = someone('other', 1.32, t, lambda M, t, **q: person(M, t, **{**look, **q}), **{**dict(breath=False, eye=.62, brow=.2, mouth='flat'), **k}); X['trim'](H_); web(T(1.02, 2.0, -.9) @ RZ(0), .8); return H_
def visitor(t, x=0.0, z=.55, back_=True, **k): H_ = person(T(x, 0, z) @ RY(math.pi - .5 if back_ else 0), t, **{**X['vis'], **k}); X.get('vtrim') and X['vtrim'](H_); return H_
def place(t): PL[X['place']](t)
L_ = lambda: LT[X['place']]
def door(k, c=None):
    """Closes over him from the right. k 0 open, 1 shut."""
    c = rgb(X.get('door', 'E8A23A')); put('box', T(lerp(1.35, 0, ease(k)), 1.30, .16) @ S(1.30, 2.5, .06), c); put('ball', T(lerp(1.35, 0, ease(k)) - .52, 1.2, .21) @ S(.045), METAL)
# ---------- shots ----------
CY = lambda: 1.10 if X['pose'] == 'sit' else 1.36
GX = lambda: dict(sit=0, stand=.14, kneel=.36)[X['pose']]
HZ = lambda: dict(sit=-.70, stand=-.72, kneel=-.42)[X['pose']]
HY = lambda: dict(sit=1.38, stand=1.58, kneel=1.42)[X['pose']]
def wide(t, u, d): place(t); greg(t, eye=.9, brow=.2, by=0, mouth='smile', breath=True, look_=(.3 * math.sin(t * 2), 0)); return shot((GX(), 1.55, 4.0 - .35 * u), (GX() * .6, CY(), -.6), 34, t, L_(), X.get('shk', 0), hh=.4)
def alarm(t, u, d): place(t); greg(t, mouth='open', eye=1.25, yaw=(.85 if X['pose'] == 'stand' else 0) + .25 * math.sin(t * 9)); return shot((GX(), 1.6, 3.0 - .2 * u), (GX(), CY() + .12, -.6), 34, t, L_(), .012 + X.get('shk', 0), hh=.2)
def freeze(t, u, d): place(1.0); greg(1.0, eye=1.28, brow=1.1, by=10, mouth='grit', sweat=True); return cam((GX(), HY() + .10, punch(u, 1.9, .95)), (GX(), HY() + .02, HZ()), 34, t, L_(), hh=.06)
def heart_(t, u, d): place(1.0); q = .03 * max(0, math.sin(t * 9)); greg(1.0, eye=1.28, brow=1.1, by=10, mouth='wobble', sweat=True, j=.004 * math.sin(t * 60)); M = T(GX() + .02, 1.02, -.32) @ S(1 + 5 * q); K.pic('hrt', lambda c: (c.set_source_rgb(*RED), c.move_to(128, 220), c.curve_to(0, 130, 20, 30, 84, 30), c.curve_to(112, 30, 126, 52, 128, 66), c.curve_to(130, 52, 144, 30, 172, 30), c.curve_to(236, 30, 256, 130, 128, 220), c.fill()), M @ S(.30), 256, 256, 1.0); return shot((GX(), 1.55, 2.5 - .2 * u), (GX(), CY() + .10, -.6), 34, t, L_(), hh=.1)
def visit(t, u, d): place(t); greg(1.0, look_=(0, 0)); k = out(u / .5); visitor(t, lerp(-1.7, -.62, k) + GX(), .35, feet=FEET(t * 9, .16, .08) if k < .97 else ((.11, 0, 0), (-.11, 0, 0)), eye=1.1, mouth='flat', hands=((.3, .8, .1), (-.2, 1.1, .3))); return shot((GX() - .10, 1.65, 4.1 - .2 * u), (GX() - .20, 1.30, -.3), 34, t, L_(), X.get('shk', 0), hh=.3)
def stare(t, u, d): place(t); greg(1.0); visitor(t, GX() - .62, -.05, True, lean=.16, eye=1.2, brow=.4, mouth='open' if u > d * .6 else 'flat'); return shot((GX() - .02, 1.60, 2.5 - .2 * u), (GX() - .22, 1.42, -.5), 34, t, L_(), X.get('shk', 0), hh=.2)
def quote(t, u, d): rays(*X['col'], t); H_ = person(T(0, 0, -.25), t, **{**X['vis'], **dict(mouth=yell(t), brow=.5, by=12, eye=1.22, hands=((.38, 1.30, .22), (-.38, 1.30, .22)))}); X.get('vtrim') and X['vtrim'](H_); return shot((0, 1.60, punch(u, 2.3, 1.55)), (0, 1.50, -.25), 34, t, RAY, .010, hh=0)
def plaque(lines, key):
    def d(c): c.set_source_rgb(*rgb('E8B84A')); c.paint(); c.set_source_rgb(*rgb('B8862A')); c.set_line_width(12); c.rectangle(14, 14, 740, 372); c.stroke(); n = len(lines); [ctext(c, s, 384, 400 * (i + .5) / n + 24, min(330 / n * .95, 1220 / max(5, len(s))), INK) for i, s in enumerate(lines)]
    return d
def label(t, u, d):
    """He gets a brass plate, like in a museum."""
    place(1.0); greg(1.0, eye=.7, brow=.6, by=0, mouth='flat'); k = back(ramp(u, .0, .18)); w = X['w'][0]; M = T(GX(), HY() + .56, .30) @ S(max(.05, k) * .74) @ RZ(.03 * math.sin(t * 5)); put('soft', M @ S(1.02, .56, .04), rgb('B8862A')); K.pic(('plq', X['ep']), plaque(X['plate'], 0), M @ T(0, 0, .024) @ S(.98, .51, 1), 768, 400, .25); return shot((GX(), HY() + .15, punch(u, 3.1, 2.75)), (GX(), HY() + .06, 0), 34, t, L_(), hh=.1)
def order(t, u, d): place(t); greg(1.0, eye=.9); visitor(t, GX() - .60, .05, False, hands=((.14, 1.05, .30), (-.36, 1.38, .12)), mouth='open' if math.sin(t * 18) > 0 else 'flat', brow=-.5, eye=1.0, yaw=.3 * math.sin(t * 4)); clipboard(T(GX() - .44, 1.12, .40) @ RX(-.4), .9); return shot((GX() - .15, 1.6, 2.9 - .2 * u), (GX() - .20, 1.40, -.2), 34, t, L_(), X.get('shk', 0), hh=.2)
def leave(t, u, d):
    place(t); greg(1.0, look_=(1 if u > .5 else 0, 0))
    if X.get('door'): door(ramp(u, .15, .55)); return shot((GX(), 1.6, 3.7), (GX(), CY() + .08, -.4), 34, t, L_(), .02 * (.5 < u < .7), hh=.3)
    f = ramp(u, .1, 1.2); visitor(t, GX() - .6 - 1.6 * f, .4, True, feet=FEET(t * 9, .16, .08)); return shot((GX(), 1.6, 3.9), (GX() - .1, CY() + .1, -.4), 34, t, L_(), hh=.3)
def hours(t, u, d): h = X['hrs']; put('box', T(0, 1.4, -.3) @ S(9, 9, .1), rgb(X['col'][0])); clockf(T(0, 1.62, 0) @ S(.72), h[0] + (h[1] - h[0]) * ease(u / .6)); return shot((0, 1.5, punch(u, 3.6, 3.0)), (0, 1.40, 0), 34, t, RAY, .006, hh=.05)
def still(t, u, d): place(t); greg(1.0, eye=1.0, look_=(math.sin(t * 5), 0)); return shot((GX(), 1.6, 3.6 - .2 * u), (GX() * .7, CY() + .05, -.5), 34, t, L_(), X.get('shk', 0), hh=.3)
def passers(t, u, d):
    place(t); greg(1.0, eye=1.05, look_=(clamp(math.sin(u * 5), -1, 1), 0))
    for i, q in enumerate(X['pass']): x = (-2.2 + 1.9 * u + (-1.1 * i)) if i % 2 == 0 else (2.4 - 1.9 * u + .9 * i); person(T(x + GX(), 0, .55 + .14 * i) @ RY(math.pi / 2 * (1 if i % 2 == 0 else -1)), t, **{**q, **dict(feet=FEET(t * 9 + i, .22, .09), hands=((.26, .85, .2 * math.sin(t * 9)), (-.26, .85, -.2 * math.sin(t * 9))))})
    return shot((GX(), 1.6, 4.3), (GX(), 1.18, -.3), 34, t, L_(), hh=.3)
def zz(x, y, z, u): [K.pic('zz', lambda c: ctext(c, 'Z', 128, 200, 220, rgb('BFD8FF'), stroke=26), T(x + .10 * math.sin(3 * (q + u)), y + .60 * ((q + u * .8) % 1), z) @ S(.13 + .15 * ((q + u * .8) % 1)), 256, 256, 1.0) for q in (0, .33, .66)]
def numb(t, u, d): place(1.0); greg(1.0, eye=.95, brow=1.0, mouth='wobble', tilt=.03 * math.sin(t * 30), look_=(0, -1)); zz(GX() - .42, .85, -.05, u); return shot((GX() - .1, 1.45, punch(u, 3.0, 2.6)), (GX() - .08, CY() + .06, -.5), 34, t, L_(), X.get('shk', 0), hh=.2)
def shakes(t, u, d): place(1.0); greg(1.0, eye=1.25, brow=1.1, by=10, mouth='grit', sweat=True, j=.022 * math.sin(t * 62), tilt=.05 * math.sin(t * 57)); return shot((GX(), 1.5, 2.7), (GX(), CY(), -.5), 34, t, L_(), .012 + X.get('shk', 0), hh=0)
def cramp(t, u, d): rays('8A1F1F', 'EE5A3A', t); q = .03 * math.sin(t * 55); H_ = you(T(0, 0, -.25), 1.0, **{**FRZ, **dict(eye=1.25, brow=1.1, by=10, mouth='grit', sweat=True, tilt=.12, hands=((.44 + q, 1.42 + q, .16), (-.26, .8, .06)))}); [K.pic('bolt', lambda c: (c.set_source_rgb(*GOLD), c.move_to(150, 10), c.line_to(60, 140), c.line_to(120, 140), c.line_to(90, 246), c.line_to(200, 100), c.line_to(136, 100), c.close_path(), c.fill()), T(.52 + .10 * i, 1.55 + .12 * i, .1) @ S(.20 + .04 * math.sin(t * 30 + i)), 256, 256, 1.0) for i in (0, 1)]; return shot((.05, 1.55, 2.2), (.08, 1.42, -.25), 34, t, RAY, .012, hh=0)
def frozen(t, u, d):
    """Two raisins in ice cubes."""
    put('box', T(0, 1.4, -1.2) @ S(9, 9, .1), rgb('2F6AB8')); put('box', T(0, .95, -.3) @ S(9, .3, 3), rgb('DCEFFB'))
    for s in (1, -1):
        M = T(s * .205, 1.30, 0) @ S(.88) @ RZ(.03 * math.sin(t * 50 + s)); put('rock', M @ T(0, .02, .19) @ S(.12, .10, .03), rgb('5A3450')); [put('ball', M @ T(q * .042, .04, .215) @ S(.026), WHITE) for q in (1, -1)]; [put('ball', M @ T(q * .042, .032, .238) @ S(.011), INK) for q in (1, -1)]; put('soft', M @ T(0, -.022, .222) @ S(.05, .010, .01), INK); put('soft', M @ S(.42, .40, .36), rgb('8FD8F8'), .35); [put('cone', M @ T(x, -.0 + .20, .10) @ S(.03, .06, .03), WHITE) for x in (-.12, .10)]
    [put('ball', T(.9 * math.sin(i * 7), 2.3 - ((t * .5 + i / 14) % 1) * 1.3, .2 * math.cos(i * 3)) @ S(.018), WHITE, .9) for i in range(14)]; return shot((0, 1.55, punch(u, 3.0, 2.45)), (0, 1.20, 0), 34, t, dict(RAY, ambs=(.66, .74, .86)), hh=.1)
def turn(t, u, d): place(t); k = ease(ramp(u, d * .35, d * .75)); greg(1.0, look_=(k, 0), eye=1.1); other(1.0, yaw={'sit': 0, 'stand': .85, 'kneel': .25}[X['pose']] - 1.0 * k, eye=.6); return shot((.66 + GX() * .6, 1.6, 5.0 - .15 * u), (.66 + GX() * .6, CY() + .04, -.5), 34, t, L_(), X.get('shk', 0), hh=.3)
OX = lambda: 1.32 + GX()
def since(t, u, d): place(t); w = math.sin(t * 19) > -.2 and u < d - .2; other(1.0, mouth='open' if w else 'flat', eye=.62, brow=.2, yaw=0 if X['pose'] == 'sit' else .85 if X['pose'] == 'stand' else .25); return cam((OX(), HY() + .10, 2.0 - .30 * ease(u / d)), (OX(), HY() - .06, HZ()), 34, t, L_(), hh=.08)
def year(t, u, d): put('box', T(0, 1.4, -.4) @ S(9, 9, .1), rgb(X['col'][0])); y = X['year']; paper(T(0, 1.72, 0) @ RZ(.04), ('yr', y), lambda c: (c.set_source_rgb(1, 1, 1), c.paint(), c.set_source_rgb(*RED), c.rectangle(0, 0, 512, 150), c.fill(), ctext(c, 'SINCE', 256, 112, 104, WHITE), ctext(c, y, 256, 400, 210, INK)), .92, .98, 512); web(T(-.46, 2.21, .05), 1.2); return shot((0, 1.5, punch(u, 3.7, 3.1)), (0, 1.42, 0), 34, t, RAY, hh=.1)
def warn(t, u, d): place(1.0); other(1.0, mouth='open' if math.sin(t * 19) > -.2 and u < d - .25 else 'flat', eye=1.15, brow=-.9, yaw=0 if X['pose'] == 'sit' else .85 if X['pose'] == 'stand' else .25); return cam((OX(), HY() + .05, punch(u, 1.3, .55) + .004 * math.sin(t * 60)), (OX(), HY(), HZ()), 34, t, L_(), hh=0)
def pair(t, u, d): place(1.0); greg(1.0, eye=1.15, brow=1.0, mouth='wobble' if u < 1 else 'flat', look_=(0, 0)); other(1.0, eye=.7, mouth='flat'); return cam((.66 + GX() * .6, 1.6, 4.8 - .25 * ease(u / d)), (.66 + GX() * .6, CY() + .04, -.5), 34, t, L_(), hh=.05)
def fail(t, u, d): place(1.0); greg(1.0, eye=.62, brow=1.0, by=0, mouth='sad', tear=True, sweat=False); return cam((GX(), HY() + .06, punch(u, 1.6, .60)), (GX(), HY(), HZ()), 34, t, dict(L_(), ambs=(.52, .52, .64)), hh=.03)
def setup(ep, cfg):
    X.clear(); X.update({'trim': lambda H_: None, 'w': [0], **cfg}); X['ep'] = ep; SC = importlib.import_module(f'script_{ep}'); hold = {k: .22 if w != 'narrator' else .03 for k, w, _ in SC.LINES}; last = SC.LINES[-1][0]; hold[last] = 1.05; hold.update(cfg.get('hold', {}))
    PLAN = [(k, .03 if i else .06, hold[k]) for i, (k, _, _) in enumerate(SC.LINES)]; L, TOT = timeline(ep, PLAN, 0); TOT = round(TOT * 30) / 30; CH.extend(caption_chunks(L)); HOT.update(cfg.get('hot', ()))
    class Voice(dict):
        def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); return rgb('FF4A3A') if o and o.who == 'deep' else rgb('BFD8FF') if o and o.who == 'whisper' else d
    GB.COL = Voice(); SH = []
    for i, k in enumerate(L):
        for q in cfg['shots'][i]: fr, f = q if isinstance(q, tuple) else (0, q); SH.append((0 if not SH else L[k].t0 - .04 + fr * (L[k].t1 - L[k].t0), f))
    def clock(f):
        def g(t, u, d): TN[0] = t; return f(t, u, d)
        g.__name__ = f.__name__; return g
    WIDE.update(wide=1.15, visit=1.2, leave=1.2, turn=1.25, pair=1.25, passers=1.15, still=1.1, order=1.1); WIDE.update(cfg.get('wide', {})); play([(a, clock(f)) for a, f in SH], TOT); return L, TOT, PLAN, {k for k, w, _ in SC.LINES if w == 'deep'}
