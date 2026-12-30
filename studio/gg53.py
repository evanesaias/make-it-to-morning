"""GG53, The Last Meatball: nobody wants to take the last one, so they cut it in half until they split the atom. python3 gg53.py sheet"""
from gg_genius import *
from gg_folk import *
import g3d, script_gg53 as SC
L, TOTAL, w = start('gg53', SC, dict(suits=.03, hole=.22, hour=.03, have=.12, deb=.20, half=.18, last=.25, stan=.05, crumb=.22, have2=.05, deb2=.18, cut=.50, atom=1.12, gone=.05, after=.05, after2=.22, smoke=.08, more=.28, eat=.42, one=1.25), dict(suits=.06, have=.05, last=.05, crumb=.05, have2=.04, atom=.10, gone=.06, more=.08, one=.20), {'HAZMAT', 'MEATBALL,', 'LAST', 'DINNER.', 'HALF.', 'HALF', 'MICROSCOPE,', 'STAN', 'LASER.', 'CRUMB.', 'QUIET.', 'QUIET', 'ATOM.', 'HOUSE.', 'STREET.', 'EYEBROWS.', 'GRANDMA', 'SMOKE,', 'TRAY.', 'EVERYBODY', 'EATS.', 'LEFT.', 'FIRST.'})
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); k = dict(deep='FF4A3A', greg='7FE0BE', deb='FF9AD0', nana='C9A6FF').get(o.who if o else ''); return rgb(k) if k else d
GB.COL = Voice()
EVE = dict(sun=(.25, .70, .85), sunc=(.46, .38, .28), ambs=(.66, .58, .54), ambg=(.46, .40, .38), fogd=0); LAB = dict(sun=(.10, .95, .45), sunc=(.34, .38, .44), ambs=(.44, .48, .62), ambg=(.30, .32, .44), fogd=0); ASH = dict(sun=(-.30, .60, .85), sunc=(.62, .48, .34), ambs=(.64, .58, .58), ambg=(.46, .40, .40), low=rgb('F0A070'), high=rgb('6A4A6A'), fogd=.006); HOLY = dict(sun=(.1, .7, .8), sunc=(.60, .54, .40), ambs=(.76, .72, .66), ambg=(.52, .48, .44), low=rgb('FFE6B0'), high=rgb('E8A860'), fogd=0)
DEB = dict(skin='C98A5E', hair='241A1E', top='E0569A', legs='8A3A6A', style='long', skirt=True); UNC = dict(skin='F0B48A', hair='B8763A', top='4F8FD8', legs='3A4160', style='bald', stache=True, wide=1.18); STAN = dict(skin='E3A67A', hair='2A1E1A', top='F4F6FA', legs='6A7080', style='curl', coat=True, tie='3F6FD8'); NANA = dict(skin='F4C6A0', hair='E4E6EE', top='8A6AD8', legs='5A4AA0', style='bun', skirt=True)
YEL, YEL_D, MEAT, MEAT_D, SAUCE, PINK = rgb('FFCE1F'), rgb('D99A10'), rgb('8A4A28'), rgb('6A341A'), rgb('E0331E'), rgb('C9785A')
says = lambda key, t, r=20: L[key].t0 <= t < L[key].t1 and math.sin(t * r) > -.3
TOP = .80
# half a ball: everything right of the middle is pressed flat onto it
_h = g3d.PRIMS['ball2'].copy(); _h[:, 0] = np.minimum(_h[:, 0], 0); g3d.PRIMS['hemi'] = _h
def meat(M, r=.13, half=0, face_=None):
    M = M @ S(r); p = 'hemi' if half else 'ball2'; put(p, M, MEAT); ok = lambda x: not half or x < -.15
    [put('rock', M @ T(x, y, z) @ RY(x * 7) @ S(q), MEAT_D if i % 2 else mix(MEAT, WHITE, .08)) for i, (x, y, z, q) in enumerate(((-.62, .25, .62, .20), (-.80, -.2, .40, .17), (.50, -.10, .78, .20), (.76, .22, .50, .16), (-.25, -.42, .80, .18), (.22, .30, .86, .15), (-.40, .55, .60, .15), (-.55, .1, -.7, .2), (.5, .3, -.7, .2))) if ok(x)]
    put(p, M @ T(0, .30, 0) @ S(.86, .76, .86), SAUCE); [put('ball', M @ T(x, y, z) @ S(.16, .26, .14), SAUCE) for x, y, z in ((-.52, .42, .56), (.40, .34, .70), (.70, .40, .30), (-.78, .36, .10)) if ok(x)]
    if half: put('cyl20', M @ T(.004, 0, 0) @ RZ(math.pi / 2) @ S(.93, .02, .93), PINK); [put('rock', M @ T(.02, y, z) @ S(.03, .10, .10), MEAT) for y, z in ((.3, .3), (-.2, .45), (-.4, -.2), (.1, -.4), (.05, .05), (.55, -.2))]
def shiny(t, x, y, z, s=.12): K.pic('spk', lambda c: (c.set_source_rgb(1, 1, 1), [c.line_to(64 + r * math.sin(a), 64 - r * math.cos(a)) for a, r in zip(np.arange(8) * .7854, [62, 12] * 4)], c.close_path(), c.fill()), T(x, y, z) @ RZ(t * 2) @ S(s * (.6 + .4 * math.sin(t * 9))), 128, 128, 1)
def steam(x, y, z, t, n=4): [put('ball', T(x + .05 * math.sin(t * 3 + i * 2), y + .30 * ((t * .6 + i / n) % 1), z) @ S(.035 * (1 - ((t * .6 + i / n) % 1)) + .006), WHITE, .5) for i in range(n)]
def dish(x=0, y=TOP, z=0, r=.34): put('cyl20', T(x, y + .012, z) @ S(r, .024, r), WHITE); put('cyl20', T(x, y + .026, z) @ S(r * .72, .012, r * .72), rgb('DDE4F6'))
def tab(lab=0): c = rgb('F6F2EA') if not lab else rgb('C9D3E0'); put('cyl20', T(0, TOP - .03, 0) @ S(1.05, .06, .80), c); put('cyl20', T(0, TOP - .30, 0) @ S(1.02, .50, .77), mix(c, INK, .14) if lab else rgb('D8453A')); put('cyl', T(0, .2, 0) @ S(.12, .5, .12), WOOD_D)
def home(lab=0):
    room(rgb('E8A860') if not lab else rgb('5F7F9A'), rgb('8E5A3A') if not lab else rgb('4A5268'), -2.3); tab(lab); frame_('pas', lambda c: (c.set_source_rgb(*rgb('8AD0F0')), c.paint(), c.set_source_rgb(*rgb('4DB356')), c.rectangle(0, 330, 512, 300), c.fill(), c.set_source_rgb(*rgb('FFD23F')), c.arc(380, 130, 60, 0, 7), c.fill()), -.95, 2.25, -2.2, .62, .52)
    if not lab: put('box', T(.95, 2.15, -2.22) @ S(.80, .95, .06), WHITE); put('box', T(.95, 2.15, -2.19) @ S(.68, .82, .04), rgb('F0A070'), .6); put('box', T(.95, 2.15, -2.16) @ S(.04, .82, .03), WHITE)
    put('cyl', T(0, 3.0, 0) @ S(.012, 1.0, .012), INK); put('cone20', T(0, 2.52, 0) @ S(.30, .24, .30), RED if not lab else INK); put('ball', T(0, 2.42, 0) @ S(.09), rgb('FFF0C0'), 1)
def eatstuff():
    [dish(x, TOP, z, .17) for x, z in ((-.66, .30), (.66, .30), (0, .58))]; [put('rock', T(x, TOP + .05, z) @ S(.035), SAUCE) for x, z in ((-.62, .28), (.70, .33), (.04, .60))]; [(put('cyl', T(x, TOP + .10, z) @ S(.045, .20, .045), rgb('BFE4F6'))) for x, z in ((-.40, .42), (.42, .44))]
def hood(H_, off=0.0):
    """A yellow hood around a head. off 1: up in the air."""
    q = H_ @ T(0, .9 * off, -.3 * off); put('ball2', q @ T(0, .07, -.15) @ S(.36, .42, .27), YEL); ring(q @ T(0, .045, .08) @ S(1, 1.12, 1), .300, .07, YEL_D, 16); put('soft', q @ T(0, .44, -.08) @ S(.10, .07, .16), INK)
def hz(M, t, who='greg', on=1, off=0.0, **k):
    if who == 'greg': H_ = you(M, t, robe=YEL if on else ROBE, **k)
    else: gup = k.pop('gup', 0); H_ = person(M, t, **{**dict(deb=DEB, unc=UNC, stan=STAN)[who], **(dict(top='FFCE1F', legs='FFCE1F', coat=True, tie=None, skirt=False) if on else {}), **k})
    if who == 'stan' : goggles(H_, 0 if on else gup)
    if on: hood(H_, off); B = M @ T(0, k.get('hip', .8), 0) @ RX(k.get('lean', 0)); put('soft', B @ T(0, .28, .20) @ S(.17, .17, .03), INK); K.pic('radio', lambda c: (c.set_source_rgb(*YEL), c.paint(), c.set_source_rgb(*INK), [(c.move_to(128, 128), c.arc(128, 128, 104, a, a + 1.047), c.close_path(), c.fill()) for a in (-2.094, 0, 2.094)], c.set_source_rgb(*YEL), c.arc(128, 128, 30, 0, 7), c.fill(), c.set_source_rgb(*INK), c.arc(128, 128, 20, 0, 7), c.fill()), B @ T(0, .28, .222) @ S(.15, .15, 1), 256, 256)
    return H_
def goggles(H_, up=0): [(ring(H_ @ T(s * .085, .02 + .17 * up, .215 - .03 * up), .068, .026, INK, 12), up and put('cyl20', H_ @ T(s * .085, .02 + .17 * up, .20) @ RX(math.pi / 2) @ S(.06, .02, .06), rgb('7FE08A'), .6)) for s in (1, -1)]; put('box', H_ @ T(0, .02 + .17 * up, .225 - .03 * up) @ S(.05, .02, .02), INK)
HU = ((.26, 1.02, .30), (-.26, 1.02, .30)); NOPE = ((.34, 1.22, .30), (-.34, 1.22, .30))
def four(t, lab=1, **k):
    """Greg in the middle, Deb on the right, the uncle on the left, Stan behind."""
    g, d_, u_ = k.get('g', {}), k.get('d', {}), k.get('u', {}); base = dict(hands=HU, breath=True)
    hz(T(0, .06, -1.02), t, 'greg', lab, **{**base, **g}); hz(T(.62, .0, -.92) @ RY(-.25), t + 1, 'deb', lab, **{**base, **d_}); hz(T(-.62, .0, -.92) @ RY(.25), t + 2, 'unc', lab, **{**base, **u_})
def laser(M, on=0, L_=.9): put('soft', M @ S(.12, .14, .42), rgb('DDE4F6')); put('soft', M @ T(0, -.14, -.10) @ RX(.3) @ S(.07, .20, .09), INK); put('cyl', M @ T(0, 0, .27) @ RX(math.pi / 2) @ S(.035, .18, .035), RED); [ring(M @ T(0, 0, .02 + .08 * i), .085, .02, RED, 10) for i in range(3)]; on and (put('cyl', M @ T(0, 0, .35 + L_ / 2) @ RX(math.pi / 2) @ S(.012, L_, .012), rgb('FF3A3A'), 1), put('cyl', M @ T(0, 0, .35 + L_ / 2) @ RX(math.pi / 2) @ S(.004, L_, .004), WHITE, 1))
LL = lambda t=0, a=1.0: lamp(LAB, (0, 2.0, .15), (1.0 * a, .86 * a, .55 * a), 3.4)
# ---------- shots ----------
def s_suits(t, u, d):
    """Four grown people and one piece of meat."""
    home(1); dish(0, TOP, .30, .30); meat(T(0, TOP + .15, .30), .125); j = .012 * math.sin(t * 47); four(1.0, g=dict(eye=1.25, brow=.9, by=8, mouth='grit', look_=(0, 1), nod=.18, lean=.26, sweat=True, hands=((.22 + j, 1.22, .72), (-.22, 1.22 + j, .72))), d=dict(eye=1.22, brow=.7, mouth='wobble', look_=(-.6, .9), nod=.15, lean=.18), u=dict(eye=1.22, brow=.7, mouth='grit', look_=(.6, .9), nod=.15, lean=.18))
    [put('cyl', along((s * .20 + j * (s > 0), 1.27, -.28), (s * .10, TOP + .19, .22), .014), METAL) for s in (1, -1)]; shiny(t, .09, TOP + .25, .44, .10); return shot((.0, 1.52, 2.75 - .14 * u), (0, 1.06, -.3), 38, t, LL(), .004, hh=.15)
def s_ball(t, u, d): home(1); dish(0, TOP, .0, .30); meat(T(0, TOP + .15, 0) @ RY(.5 * u), .13); steam(0, TOP + .30, 0, t); shiny(t, .07, TOP + .26, .10, .09); return shot((.0, 1.28, punch(u, 1.35, .95)), (0, .90, 0), 38, t, LL(), .003, hh=.1)
def s_hole(t, u, d):
    """Nobody says it."""
    home(1); q = math.sin(t * 2.6); H_ = hz(T(0, 0, -1.0), 1.0, 'greg', eye=1.0, brow=.5, mouth='flat', look_=(1 if q > 0 else -1, 0), sweat=True, hands=HU); return shot((0, 1.56, 1.05 - .06 * u), (0, 1.42, -1.0), 37, t, LL(), hh=.1)
def s_sus(t, u, d):
    """They are all watching each other."""
    home(1); dish(0, TOP, .30, .30); meat(T(0, TOP + .15, .30), .125); a = int(u * 2.6) % 2; four(1.0, g=dict(eye=.55, brow=-.5, look_=((1, -1)[a], 0), yaw=(.4, -.4)[a]), d=dict(eye=.5, brow=-.7, look_=(-1, 0), yaw=-.3), u=dict(eye=.5, brow=-.7, look_=(1, 0), yaw=.3)); return shot((0, 1.52, 2.55 - .1 * u), (0, 1.16, -.3), 38, t, LL(), hh=.12)
def s_dinner(t, u, d):
    """It was such a nice evening."""
    home(); eatstuff(); dish(0, TOP, -.02, .30); meat(T(0, TOP + .15, -.02), .12); steam(0, TOP + .3, 0, t); m = lambda r: 'grin' if math.sin(t * r) > -.4 else 'open'; b = .02 * abs(math.sin(t * 11)); four(t, 0, g=dict(mouth=m(13), brow=.3, eye=.9, hands=((.30, 1.05 + b, .3), (-.30, 1.42 + b, .25)), tilt=.06), d=dict(mouth=m(11), eye=.8, brow=.3, tilt=-.08), u=dict(mouth=m(12), eye=.8, brow=.3, nod=-.1)); put('cyl', T(-.30, 1.55 + b, -.72) @ S(.045, .16, .045), rgb('B8323F')); return shot((0, 1.62, 2.9 - .1 * u), (0, 1.15, -.4), 38, t, lamp(EVE, (0, 2.1, .3), (.5, .38, .2), 3.5), hh=.2)
def s_left(t, u, d):
    """Three pairs of eyes, one ball."""
    home(); eatstuff(); dish(0, TOP, .12, .30); meat(T(0, TOP + .15, .12), .125); shiny(t, .08, TOP + .26, .25, .12); q = dict(eye=1.2, brow=.2, by=6, mouth='flat', look_=(0, 1), nod=.22, breath=False); four(1.0, 0, g=q, d=dict(q, look_=(-.6, .9)), u=dict(q, look_=(.6, .9))); return shot((0, 1.42, punch(u, 2.6, 2.15)), (0, 1.12, -.4), 38, t, lamp(EVE, (0, 2.1, .3), (.5, .38, .2), 3.5), hh=.08)
def ray_(who, c1, c2, key, on=0, **k):
    def f(t, u, d): rays(c1, c2, t); hz(T(0, 0, -.2), t, who, on, **{**dict(mouth='yell' if says(key, t) else ('grin' if who == 'greg' else 'flat'), eye=1.1, hands=NOPE), **k}); return shot((0, 1.60, punch(u, 2.3, 1.65)), (0, 1.36, -.2), 37, t, RAY, .008, hh=.03)
    return f
s_have = ray_('greg', '2F8A6A', '55BFA0', 'have', brow=.5, by=6); s_deb = ray_('deb', 'B03A78', 'FF8AC0', 'deb', brow=-.7, hands=((.40, 1.45, .25), (-.40, 1.45, .25))); s_have2 = ray_('greg', '2F8A6A', '55BFA0', 'have2', 1, brow=.9, eye=1.2, sweat=True); s_deb2 = ray_('deb', 'B03A78', 'FF8AC0', 'deb2', 1, brow=.8, hands=((.12, .98, .30), (-.12, .98, .30)))
s_have.__name__, s_deb.__name__, s_have2.__name__, s_deb2.__name__ = 's_have', 's_deb', 's_have2', 's_deb2'
def blade(p, k, col=METAL, s=1.0, wood=WOOD_D): M = T(*p) @ T(0, .34 * (1 - k) * s, 0); put('soft', M @ T(0, .11 * s, .06) @ S(.014, .20 * s, .46 * s), col); put('soft', M @ T(0, .18 * s, -.38 * s) @ S(.04 * s, .07 * s, .26 * s), wood); put('ball', M @ T(0, .19 * s, -.48 * s) @ S(.07 * s), SKIN); put('cyl', M @ along((0, .20 * s, -.52 * s), (.12, .55, -1.3), .065 * s), ROBE)
def chop(r, g=.35, half=0, lab=0, tool=blade, far=1.0):
    """A piece of radius r is cut in two; one half leaves the picture."""
    def f(t, u, d):
        home(lab); dish(0, TOP, 0, .30); k = ramp(u, g, g + .08); a = ramp(u, g + .08, g + .22); y = TOP + .032 + r * .92
        if k < 1: meat(T(0, y, 0) @ RY(-.5 if half else 0), r, half)
        else: meat(T(-.35 * r - .5 * r * a, y, 0) @ RY(.3 * a), r * .97, 1); out_ = ease(ramp(u, g + .30, g + .62)); meat(T(.35 * r + .5 * r * a + .9 * out_, y + .25 * out_, 0) @ RY(math.pi - .3 * a), r * .97, 1)
        tool((0, y - r + .02, 0), k if u < g + .16 else 1 - ramp(u, g + .16, g + .34) * 1.0); return shot((.10 * far, TOP + .62 * far, 1.02 * far), (0, TOP + .0, 0), 34, t, lamp(EVE, (0, 2.1, .3), (.5, .38, .2), 3.5) if not lab else LL(), .02 * math.exp(-max(0, u - g) * 9) * (u > g), hh=.05)
    return f
s_half = chop(.13, w('half', 'cut') + .06 - L['half'].t0 + .04, far=1.42); s_c2 = chop(.10, .42, 1, far=1.15); s_c3 = chop(.065, .08, 1, 1, lambda p, k: blade(p, k, WHITE, .55, rgb('3F8FD8'))); s_half.__name__, s_c2.__name__, s_c3.__name__ = 's_half', 's_c2', 's_c3'
def s_last(t, u, d):
    """The half is worse than the whole."""
    home(); eatstuff(); dish(0, TOP, .16, .28); meat(T(.03, TOP + .15, .16) @ RY(-.9), .12, 1); k = out(ramp(u, .05, .3)); q = dict(eye=1.15, brow=.7, mouth='grit', lean=-.22 * k, nod=.1, look_=(0, .8)); four(1.0, 0, g=dict(q, hands=((.42, 1.36, .22), (-.42, 1.36, .22))), d=dict(q, hands=NOPE, yaw=.5 * k, look_=(-1, .5)), u=dict(q, hands=NOPE, yaw=-.5 * k, look_=(1, .5))); return shot((0, 1.50, 2.75 - .08 * u), (0, 1.14, -.4), 38, t, lamp(EVE, (0, 2.1, .3), (.5, .38, .2), 3.5), hh=.12)
def scope(M): put('soft', M @ T(0, .04, 0) @ S(.34, .08, .40), INK); put('soft', M @ T(0, .32, -.16) @ RX(.10) @ S(.12, .58, .12), rgb('DDE4F6')); put('soft', M @ T(0, .22, .02) @ S(.30, .03, .26), INK); put('cyl', M @ T(0, .50, .04) @ RX(.30) @ S(.065, .52, .065), rgb('DDE4F6')); put('cyl', M @ T(0, .76, .12) @ RX(.30) @ S(.050, .10, .050), INK); put('cyl', M @ T(0, .29, -.02) @ S(.03, .12, .03), METAL); [put('cyl20', M @ T(s * .10, .30, -.16) @ RZ(math.pi / 2) @ S(.055, .05, .055), GOLD) for s in (1, -1)]
def s_micro(t, u, d):
    """It is still dinner, technically."""
    home(1); scope(T(.20, TOP, .06) @ RY(-.5)); H_ = hz(T(0, .06, -.72), 1.0, 'greg', eye=1.1, brow=.3, mouth='open', lean=.10, look_=(.8, .9), nod=.16, yaw=.3, hands=((.26, 1.12, .55), (-.10, 1.05, .55))); hz(T(.66, 0, -1.1) @ RY(-.3), 2, 'deb', eye=1.1, brow=.4, mouth='wobble', look_=(-.8, .4), hands=HU); hz(T(-.66, 0, -1.1) @ RY(.3), 2, 'unc', eye=.6, brow=.2, mouth='flat', look_=(.8, .4), hands=HU); return shot((0, 1.72, 2.5 - .12 * u), (0, 1.22, -.4), 38, t, LL(), hh=.12)
def s_stan(t, u, d):
    """Nobody knows who called Stan."""
    rays('27335C', '3F6FD8', t); H_ = hz(T(0, 0, -.2), t, 'stan', 0, eye=1.0, brow=-.4, mouth='grin', hands=((.20, 1.08, .34), (-.24, 1.12, .30)), gup=1); laser(T(.02, 1.16, .34) @ RY(-1.25 + .1 * math.sin(t * 3)) @ RX(-.12) @ S(1.15), 0); u > .5 and shiny(t, .28, 1.32, .55, .2); return shot((0, 1.56, punch(u, 2.6, 1.95)), (0, 1.28, -.1), 37, t, RAY, .008, hh=.05)
def crumbface(c, sc=0): c.save(); c.translate(256, 256); [(c.set_source_rgb(1, 1, 1), c.arc(s * 70, -40, 52, 0, 7), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(10), c.stroke(), c.arc(s * 70 - 8, -28, 17, 0, 7), c.fill(), c.set_line_width(22), c.move_to(s * 30, -132), c.line_to(s * 122, -106), c.stroke()) for s in (1, -1)]; c.set_line_width(16); c.move_to(-60, 84); [c.curve_to(-50 + 30 * i, 84 - 26 * (-1) ** i, -40 + 30 * i, 84 - 26 * (-1) ** i, -30 + 30 * i, 84) for i in range(4)]; c.stroke(); c.restore()
def crumb(M, t): j = .012 * math.sin(t * 50); M = M @ T(j, 0, 0); put('rock', M @ S(.30, .27, .26), MEAT); [put('rock', M @ T(x, y, z) @ S(r), c) for x, y, z, r, c in ((.20, .12, .02, .12, MEAT_D), (-.22, .02, .02, .13, MEAT), (.05, -.20, .05, .12, MEAT_D), (-.08, .22, .02, .11, SAUCE), (.16, .22, -.03, .07, SAUCE))]; K.pic('crf', crumbface, M @ T(0, .0, .285) @ S(.48, .48, 1), 512, 512)
def s_crumb(t, u, d):
    """It did not ask for this."""
    put('box', T(0, 1.5, -.9) @ S(14, 14, .1), rgb('EAF6E0'), .7); [put('ball', T(1.1 * math.sin(i * 2.4), 1.45 + 1.0 * math.cos(i * 1.7), -.75) @ S(.05 + .03 * (i % 3)), rgb('BFE0B0'), .6) for i in range(14)]; crumb(T(0, 1.52, 0) @ RZ(.05 * math.sin(t * 6)) @ S(1.0), t); H = T(0, 1.45, .5)
    for i in range(28): a = i * math.pi / 14; put('soft', H @ RZ(a) @ T(0, 1.06, 0) @ S(.34, .95, .05), INK)
    [put('cyl', along(p, q, .006), INK) for p, q in (((-.62, 1.45, .45), (-.40, 1.45, .45)), ((.40, 1.45, .45), (.62, 1.45, .45)))]; return shot((0, 1.45, punch(u, 3.1, 2.6)), (0, 1.30, 0), 34, t, dict(RAY, ambs=(.8, .8, .8)), .004, hh=.02)
def s_aim(t, u, d):
    """Do not sneeze."""
    home(1); dish(0, TOP, .1, .30); put('rock', T(0, TOP + .05, .1) @ S(.022), MEAT); four(1.0, g=dict(eye=1.2, brow=.8, mouth='wobble', look_=(-.4, 1), nod=.1), d=dict(eye=1.2, brow=.8, mouth='grit', look_=(-.8, .8)), u=dict(eye=0, brow=.9, mouth='grit', hands=((.24, 1.42, .16), (-.24, 1.42, .16)))); g = w('cut', 'cuts') - (t - u); on = u > g and u < g + .5; M = T(.34, 1.42, .75); laser(M @ RY(math.pi + .50) @ RX(.72), on, .62); put('ball', M @ T(-.02, -.18, .14) @ S(.06), YEL); put('cyl', M @ along((-.02, -.18, .16), (.30, -.42, .8), .07), YEL); on and (put('ball', T(0, TOP + .06, .1) @ S(.05 + .02 * math.sin(t * 60)), WHITE, 1), shiny(t * 3, 0, TOP + .08, .16, .5)); return shot((-.05, 1.60, 2.75 - .1 * u), (0, 1.03, -.3), 38, t, LL(), .008 * on, hh=.1)
def s_quiet(t, u, d):
    """Even the lamp stopped."""
    home(1); dish(0, TOP, .42, .22); put('rock', T(-.045, TOP + .05, .42) @ S(.02), MEAT); put('rock', T(.045, TOP + .05, .42) @ S(.02), MEAT); q = dict(eye=1.25, brow=.6, by=8, mouth='flat', look_=(0, 1), breath=False, nod=.12); four(1.0, g=q, d=dict(q, look_=(-.6, 1)), u=dict(q, look_=(.6, 1))); return cam((0, 1.40, 2.4 - .05 * u), (0, 1.00, -.4), 38, t, lamp(dict(LAB, ambs=(.34, .36, .50)), (0, 1.0, .5), (1.1, 1.1, .8), 2.2), hh=.0)
BOOM = lambda: L['atom'].t1 + .34
def s_atom(t, u, d):
    """Stan went to school for this. Then the picture goes white."""
    b = BOOM() - (t - u); g = ease(ramp(u, .2, b)); home(1); hz(T(0, 0, -1.0), 1.0, 'stan', 1, eye=1.3, brow=1.0, by=12, mouth='wobble' if u < b - .3 else 'open', look_=(0, 1), sweat=True, hands=NOPE, breath=False); dish(0, TOP, -.05, .2); put('ball', T(0, TOP + .06, -.05) @ S(.02 + .22 * g), rgb('FFFBE0'), 1); a = shot((0, 1.52, 1.25 - .15 * g), (0, 1.36, -1.0), 37, t, lamp(dict(LAB, ambs=(.44 + .4 * g, .46 + .4 * g, .5 + .2 * g)), (0, .95, -.1), (1 + 2.2 * g, 1 + 2.0 * g, .7 + 1.2 * g), 2.6), .03 * g, hh=.02); k = ramp(u, b - .10, b); return (a * (1 - k) + 255 * k).astype(np.uint8) if k > 0 else a
def mush(x, z, k, s=1.0, t=0):
    """A mushroom cloud, k 0 to 1. It has a meatball for a hat."""
    h = 5.2 * s * out(k); c1, c2 = rgb('F6D9B0'), rgb('E8875A'); [put('ball', T(x + .55 * s * math.sin(i * 2.4 + t), .3 + h * i / 9, z + .4 * s * math.cos(i * 2.4)) @ S((.75 + .12 * math.sin(i * 3)) * s), mix(c2, c1, i / 9), .35) for i in range(9)]; [put('ball', T(x + 1.75 * s * k * math.cos(a), h + .35 * s * math.sin(a * 3 + t), z + 1.1 * s * k * math.sin(a)) @ S(1.05 * s * k), mix(c1, c2, .5 + .5 * math.sin(a * 2)), .35) for a in np.arange(9) * .698]; put('ball2', T(x, h + .75 * s, z) @ S(1.9 * s * k, 1.3 * s * k, 1.5 * s * k), MEAT, .2); put('ball2', T(x, h + 1.15 * s, z) @ S(1.65 * s * k, 1.05 * s * k, 1.3 * s * k), SAUCE, .25)
def s_boom(t, u, d):
    """Seen from across the town."""
    lawn(rgb('8FB04A')); r = np.random.default_rng(4); [house(T(x, 0, z) @ S(.36), rgb(c), rgb(q)) for x, z, c, q in ((-1.6, -4.4, 'FFD98A', 'E0563F'), (1.7, -4.0, 'BBD8F2', '4B5A7A'), (-2.8, -7.5, 'F6B7B0', '7A5A8A'), (2.9, -7.8, 'CDE8B5', 'A8553F'))]; [tree(T(x, 0, z), .4, kind=i % 2) for i, (x, z) in enumerate(((-.9, -3.4), (.8, -3.2), (2.2, -2.6), (-2.2, -2.8)))]; k = out(ramp(u, .0, .7)); mush(0, -11, .35 + .65 * k, 1.0, t * .8); ring(T(0, .15, -11) @ RX(math.pi / 2), 1 + 9 * k, .5, rgb('FFE9C0'), 26); a = shot((0, 1.9, 4.0), (0, 2.9, -8), 46, t, dict(ASH, low=rgb('FFC080'), high=rgb('C0503A'), sunc=(.9, .7, .45)), .07 * (1 - ramp(u, .3, 1.0)), hh=.0); f = 1 - ramp(u, .0, .22); return (a * (1 - f) + 255 * f).astype(np.uint8) if f > 0 else a
def waste(t, seed=2, hole=True):
    put('box', T(0, -.05, 0) @ S(120, .1, 120), rgb('4A3E40')); r = np.random.default_rng(seed); [put('rock', T(x, .03, z) @ RY(a) @ S(q, q * .6, q), mix(rgb('5A4C4C'), INK, k)) for x, z, a, q, k in zip(r.uniform(-7, 7, 60), r.uniform(-14, 1.0, 60), r.uniform(0, 3, 60), r.uniform(.05, .30, 60), r.uniform(0, .5, 60)) if abs(x) > 1.0 or z < -2.5]; [put('ball', T(x + .15 * math.sin(t + i), .5 + 1.6 * ((t * .16 + i * .23) % 1), z) @ S(.30 * (1 - .5 * ((t * .16 + i * .23) % 1))), rgb('8A7A7A'), .1) for i, (x, z) in enumerate(((-2.4, -4), (2.6, -5), (-1.6, -7), (1.4, -8), (3.6, -9), (-4, -9)))]
def scorch(f):
    """Burnt hair. The skin stays his own, there are only a few smudges on it (never paint a whole face dark)."""
    k = C.HAIR; C.HAIR = rgb('231C20')
    try: return f()
    finally: C.HAIR = k
def smudge(c):
    for x, y, a, q in ((120, 300, .5, 44), (165, 322, .3, 30), (372, 130, -.5, 46), (330, 118, .2, 28), (398, 330, .8, 30), (228, 104, 0, 24)):
        c.save(); c.translate(x, y); c.rotate(a); c.scale(q, q * .55); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*rgb('4A4448'), .62); c.fill()
BURN = dict(hair='231C20'); ROB_ = rgb('4F7A6C')
def burnt(M, t, who, **k):
    H_ = scorch(lambda: you(M, t, robe=ROB_, **k)) if who == 'greg' else person(M, t, **{**dict(deb=DEB, unc=UNC, stan=STAN)[who], **BURN, **dict(deb=dict(top='7A3A5A', legs='5A2A4A'), unc=dict(top='3A5478', legs='2A3040'), stan=dict(top='8A8A90', legs='4A4E58'))[who], **k})
    K.pic('smdg', smudge, H_ @ S(.2305, .2505, .2225), face=True); [put('rock', H_ @ T(x, .30 + .03 * abs(x) , -.02) @ RZ(-x * 4) @ S(.045, .15, .045), rgb('231C20')) for x in (-.16, -.06, .05, .15) if who != 'unc']
    [put('ball', H_ @ T(.06 * math.sin(t * 2 + i * 2 + len(who)), .36 + .34 * ((t * .5 + i / 3) % 1), -.02) @ S(.045 * (1 - .7 * ((t * .5 + i / 3) % 1))), rgb('9A9098'), .2) for i in range(3)]; return H_
def s_nohouse(t, u, d):
    """The front door made it."""
    waste(t); mush(-.6, -17, 1, .9, t * .3); put('box', T(0, .01, -2.5) @ S(1.6, .04, .9), rgb('6A5A58')); put('box', T(0, 1.15, -2.6) @ S(1.12, 2.3, .10), rgb('8A8078')); put('box', T(0, 1.12, -2.55) @ S(.92, 2.05, .08), rgb('3F6FD8')); put('ball', T(.33, 1.0, -2.48) @ S(.05), GOLD); [put('cone', T(x, .10, -2.5) @ RZ(x) @ S(.10, .4, .10), rgb('3A3032')) for x in (-1.1, .95)]; return shot((0, 1.6, 3.4 - .2 * u), (0, 1.55, -2.6), 42, t, ASH, .015, hh=.2)
def s_nostreet(t, u, d):
    """The stop sign too, a little."""
    waste(t, 6); M = T(.0, 0, -2.0) @ RZ(-.28); put('cyl', M @ T(0, .9, 0) @ S(.035, 1.8, .035), METAL); put('cyl', M @ T(0, 1.85, .02) @ RX(math.pi / 2) @ RY(math.pi / 8) @ S(.42, .05, .42), WHITE); [put('cyl20', M @ T(0, 1.85, .05) @ RX(math.pi / 2) @ S(.37, .03, .37), RED)]; K.pic('stopp', lambda c: ctext(c, 'STOP', 256, 300, 170, WHITE), M @ T(0, 1.85, .075) @ S(.62), 512, 512); return shot((0, 1.5, 2.4 - .1 * u), (.15, 1.40, -2.0), 40, t, ASH, .01, hh=.2)
def s_brow(t, u, d):
    """He is looking for them."""
    waste(t, 9); g = w('gone', 'eyebrows') - (t - u); burnt(T(0, 0, -.4), t, 'greg', by=-0 + 240, eye=1.25 if u > g else 1.0, look_=(0, -1) if u > g else (0, 0), mouth='flat' if u < g + .2 else 'wobble', hands=((.17, 1.62, .27), (-.17, 1.62, .27)) if u > g else HU); return shot((0, 1.56, punch(u, 1.9, 1.25)), (0, 1.38, -.4), 37, t, ASH, hh=.08)
def pit(t, **k):
    """Three heads at the edge of a very deep hole."""
    waste(t, 3); put('cyl20', T(0, .012, -1.0) @ S(1.35, .03, .75), rgb('15101A')); [put('rock', T(1.38 * math.cos(a), .03, -1.0 + .80 * math.sin(a)) @ RY(a * 3) @ S(.20, .15, .18), mix(rgb('6A5A58'), INK, .2 * (i % 3))) for i, a in enumerate(np.arange(22) * .2856)]; mush(1.6, -17, 1, .8, t * .3); y = -1.02
    [burnt(T(x, y, z) @ RY(r_), t + x, who, **{**dict(by=240 if who == 'greg' else 0, eye=1.05, mouth='flat', hands=((.26, 1.12, .20), (-.26, 1.12, .20))), **k.get(who, {})}) for who, x, z, r_ in (('unc', -.70, -1.05, .2), ('greg', 0, -.80, 0), ('deb', .70, -1.05, -.2))]
def s_pit(t, u, d): a = 1 if math.sin(u * 7) > 0 else -1; pit(t, greg=dict(look_=(a, 0), yaw=.4 * a), deb=dict(look_=(-1, 0), yaw=-.4), unc=dict(look_=(1, 0), yaw=.4)); return shot((0, 1.05, 2.5 - .1 * u), (0, .28, -1.0), 40, t, ASH, hh=.15)
def s_after(t, u, d): pit(t, deb=dict(mouth='open' if says('after', t) else 'smile', brow=.6, yaw=-.6, hands=((.30, 1.12, .2), (-.42, 1.40, .28))), greg=dict(look_=(1, 0), yaw=.6)); return shot((.52, .86, 1.45), (.50, .24, -1.0), 38, t, ASH, hh=.08)
def s_after2(t, u, d): pit(t, greg=dict(mouth='open' if says('after2', t) else 'smile', yaw=.45, look_=(.6, 0), hands=((.44, 1.38, .30), (-.26, 1.12, .2))), deb=dict(look_=(-1, 0), yaw=-.5, eye=.6, brow=-.5)); return shot((.0, .86, punch(u, 1.55, 1.25)), (.03, .24, -.9), 38, t, ASH, hh=.08)
def tray(M, n=14): put('soft', M @ S(.80, .05, .46), METAL); put('soft', M @ T(0, .02, 0) @ S(.72, .04, .38), mix(METAL, INK, .2)); P = [(x, .11, z) for x in (-.27, -.09, .09, .27) for z in (.09, -.09)] + [(x, .25, 0) for x in (-.18, 0, .18)] + [(x, .25, -.1) for x in (-.09, .09)] + [(0, .38, -.03)]; [meat(M @ T(*p), .095) for p in P[:n]]
def nana(M, t, **k): H_ = person(M, t, **{**NANA, **k}); specs(H_); B = M @ T(0, .8, 0); put('taper', B @ T(0, .08, .20) @ S(.30, .55, .04), rgb('FBF7EE')); [put('ball', B @ T(x, y, .225) @ S(.022), RED) for x, y in ((-.07, .15), (.06, .05), (-.03, -.08), (.08, .22))]; return H_
def fog(t, k=1.0): [put('ball', T(1.5 * math.sin(i * 2.1) * (1 + .25 * k), .2 + .34 * (i % 5), -1.9 + .4 * math.sin(i * 1.3)) @ S(.55 + .10 * math.sin(t * 2 + i)), mix(rgb('C9BDB8'), WHITE, .3 * (i % 3) / 2), .35) for i in range(16)]
def s_smoke(t, u, d):
    """Not a hair out of place."""
    waste(t, 7); k = ease(ramp(u, .15, d * .8)); fog(t, k); [put('taper', T(0, 2.0, -3.4) @ RZ(a + .08 * math.sin(t)) @ T(0, 2.6, 0) @ RX(math.pi) @ S(.55, 5.0, .02), rgb('FFE9A8'), 1) for a in np.arange(9) * .698]; z = lerp(-3.3, -.55, k); nana(T(0, 0, z), 1.0, feet=FEET(t * 9, .14, .06), hands=((.34, .88, .36), (-.34, .88, .36)), mouth='flat', eye=.8, brow=-.1); tray(T(0, .90, z + .46), 13); return shot((0, 1.5, 3.0 - .1 * u), (0, 1.16, -.9), 38, t, HOLY, hh=.15)
def s_more(t, u, d):
    """She had it in the oven the whole time."""
    rays('5A3AA0', 'A98AF0', t); nana(T(0, 0, -.3), t, mouth='yell' if says('more', t) else 'smile', brow=-.8, eye=1.0, hands=((.34, .88, .36), (-.34, .88, .36)), nod=-.04); tray(T(0, .90, .16), 13); return shot((0, 1.62, punch(u, 2.7, 1.95)), (0, 1.22, -.1), 37, t, RAY, .010, hh=.03)
def feast(t, n, **k):
    """In the crater, around a door on two rocks."""
    waste(t, 11); [put('rock', T(x, .35, 0) @ S(.36, .45, .36), rgb('5A4C4C')) for x in (-.62, .62)]; put('soft', T(0, TOP - .03, 0) @ S(1.95, .08, .92), rgb('3F6FD8')); put('ball', T(.80, TOP + .03, .25) @ S(.045), GOLD); tray(T(0, TOP + .04, .12), n); q = k.get('all', {})
    for who, x, z, r_ in (('greg', -.02, -1.0, 0), ('unc', -.66, -.92, .25), ('deb', .64, -.92, -.25)): burnt(T(x, 0, z) @ RY(r_), t + x, who, **{**dict(by=240 if who == 'greg' else 0, hands=HU), **q, **k.get(who, {})})
def s_eat(t, u, d):
    """Best dinner of their lives."""
    j = lambda i: .12 * max(0, math.sin(t * 13 + i * 2)); m = lambda i: 'yell' if math.sin(t * 13 + i * 2) > 0 else 'grin'; n = max(2, int(14 - 13 * ramp(u, .1, d - .1))); q = lambda i: dict(mouth=m(i), eye=.8, brow=.3, hands=((.14, 1.15 + j(i), .30), (-.20, 1.15 + j(i + 1), .30))); feast(t, n, greg=q(0), unc=q(1), deb=q(2)); [meat(T(.75 * math.sin(i * 2.2), 1.2 + .5 * abs(math.sin(t * 5 + i)), -.4) @ RZ(t * 5), .05) for i in range(4)]; return shot((0, 1.6, 2.9 - .1 * u), (0, 1.14, -.3), 38, t, HOLY, .01, hh=.15)
def s_oh(t, u, d):
    """Oh no."""
    q = dict(all=dict(eye=1.25, mouth='flat', look_=(0, 1), nod=.2, breath=False)); feast(1.0, 0, **q); meat(T(0, TOP + .18, .12), .11); return shot((0, 1.46, punch(u, 2.8, 2.35)), (0, 1.12, -.3), 38, t, ASH, hh=.03)
def s_one(t, u, d):
    """The same ball. The hoods go back on by themselves."""
    g = L['one'].t1 + .10 - (t - u)
    if u < g: feast(1.0, 0, all=dict(eye=1.2, look_=(0, 1), breath=False)); meat(T(0, TOP + .19, .12) @ RY(.3 * u), .12); shiny(t, .07, TOP + .29, .24, .10); return shot((0, 1.24, punch(u, 1.7, 1.15)), (0, .94, .1), 38, t, ASH, hh=.05)
    v = u - g; waste(1.0, 11); [put('rock', T(x, .35, 0) @ S(.36, .45, .36), rgb('5A4C4C')) for x in (-.62, .62)]; put('soft', T(0, TOP - .03, 0) @ S(1.95, .08, .92), rgb('3F6FD8')); tray(T(0, TOP + .04, .12), 0); meat(T(0, TOP + .18, .12), .11); k = back(ramp(v, .30, .46)); a = 1 if v > .62 else 0
    for who, x, z, r_ in (('greg', -.02, -1.0, 0), ('unc', -.66, -.92, .25), ('deb', .64, -.92, -.25)): H_ = burnt(T(x, 0, z) @ RY(r_), 1.0, who, by=240 if who == 'greg' else 0, eye=1.0 if not a else .55, look_=(0, 1) if v < .35 else (0, 0), mouth='flat', hands=HU, breath=False); v > .22 and hood(H_, 1 - k)
    if v > .62: q = out(ramp(v, .62, .80)); laser(T(lerp(1.4, .42, q), 1.30, .85) @ RY(math.pi + .55) @ RX(.62), v > 1.0, .55); put('cyl', along((lerp(1.44, .46, q), 1.14, .98), (1.4, .8, 1.9), .07), rgb('8A8A90'))
    return shot((0, 1.52, 2.75), (0, 1.14, -.3), 38, t, ASH, .004, hh=.04)
WIDE.update(s_suits=1.16, s_sus=1.18, s_dinner=1.22, s_left=1.25, s_last=1.25, s_micro=1.2, s_aim=1.2, s_quiet=1.25, s_pit=1.12, s_eat=1.22, s_oh=1.25, s_one=1.2, s_smoke=1.1)
o = lambda k: L[k].t0 - .04
run('gg53', [(0, s_suits), (w('suits', 'one') - .05, s_ball), (o('hole'), s_hole), (w('hole', 'who') - .05, s_sus), (o('hour'), s_dinner), (w('hour', 'one') - .05, s_left), (o('have'), s_have), (o('deb'), s_deb), (o('half'), s_half), (o('last'), s_last), (o('stan'), s_c2), (w('stan', 'and') - .04, s_c3), (w('stan', 'by') - .04, s_micro), (w('stan', 'guy') - .10, s_stan), (o('crumb'), s_crumb), (o('have2'), s_have2), (o('deb2'), s_deb2), (o('cut'), s_aim), (w('cut', 'and') + .02, s_quiet), (o('atom'), s_atom), (BOOM(), s_boom), (o('gone'), s_nohouse), (w('gone', 'you') - .04, s_brow), (w('gone', 'nobody') - .14, s_pit), (o('after'), s_after), (o('after2'), s_after2), (o('smoke'), s_smoke), (o('more'), s_more), (o('eat'), s_eat), (w('eat', 'then') - .10, s_oh), (o('one'), s_one)], TOTAL)
if __name__ == '__main__': main('gg53')
