"""GG54, The Goodbye: he says goodbye to Dave, and then Dave walks the same way. python3 gg54.py sheet"""
from gg_genius import *
from gg_folk import *
import script_gg54 as SC
L, TOTAL, w = start('gg54', SC, dict(cake=.04, dave=.55, hug=.06, out=.30, block=.05, hey=.15, shit=.12, wed=.42, stop=.22, only=.12, norw=.55, new=.22, foll=.22, run=.42, real=.10, left=1.75), dict(cake=.04, out=.05, hey=.05, shit=.05, stop=.06, norw=.08, new=.05, foll=.08, run=.10, left=.22), {'WEDDING', 'CAKE,', 'CAKE.', 'BATHROBE,', 'HUGGED.', 'CARE.', 'TWICE.', 'POCKETS,', 'BLOCK.', 'FENCE,', 'SLICE.', 'NORMAL', 'NAME.', 'MUSTACHE.', 'DAVE.', 'KNOCK.', 'FAKE', 'LAUGH.', 'CRY.', 'HUG,', 'GOODBYE.', 'ELEVEN', 'YEARS,'})
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); k = dict(deep='FF4A3A', greg='7FE0BE', dave='FFB03A').get(o.who if o else ''); return rgb(k) if k else d
GB.COL = Voice()
DAY_ = dict(sun=(.35, .75, .80), sunc=(.56, .50, .40), ambs=(.66, .66, .70), ambg=(.46, .44, .42), fogd=.004); WEDL = dict(sun=(.30, .80, .75), sunc=(.52, .46, .40), ambs=(.72, .68, .70), ambg=(.52, .48, .48), fogd=0); FJ = dict(sun=(-.40, .55, .75), sunc=(.40, .42, .54), ambs=(.58, .64, .80), ambg=(.46, .48, .60), low=rgb('9AD8D0'), high=rgb('27407A'), fogd=.004); CAB = dict(sun=(.30, .60, .85), sunc=(.34, .26, .18), ambs=(.56, .48, .46), ambg=(.40, .34, .34), fogd=0)
DAVEL = dict(skin='E3A67A', hair='E8B84A', top='FF8A2E', legs='3A4A7A', style='short', wide=1.10, shoe='FBF7EE'); SNOW = rgb('EAF2FA')
says = lambda key, t, r=20: L[key].t0 <= t < L[key].t1 and math.sin(t * r) > -.3
def dave(M, t, st=0, bow_=0, **k):
    """Dave is always happy to see you. st: the fake mustache (its tilt)."""
    H_ = person(M, t, **{**DAVEL, **k}); B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)); [put('soft', B @ T(0, y, .155) @ S(.40, .06, .06), WHITE) for y in (.22,) if not bow_]
    if st is not None and st != 0: tash(H_, st if st != 1 else 0)
    if bow_: bow(B @ T(0, .43, .165), INK)
    return H_
def tash(H_, tilt=0.0, col='6A3A1E', dy=0.0): [put('soft', H_ @ T(0, -.088 + dy, .232) @ RZ(tilt) @ T(s * .058, 0, 0) @ RZ(s * -.28) @ S(.135, .055, .05), rgb(col)) for s in (1, -1)]; [put('ball', H_ @ T(0, -.088 + dy, .232) @ RZ(tilt) @ T(s * .125, .012, 0) @ S(.028), rgb(col)) for s in (1, -1)]
def town(t, x0=0.0):
    """A pavement that runs from left to right, houses behind it. x0: how far they have walked."""
    put('box', T(0, -.05, 0) @ S(80, .1, 60), rgb('5A6072')); put('box', T(0, .03, -.3) @ S(80, .1, 2.6), rgb('C8C4BA')); lx = -(x0 % 4.4); [building(T(lx + 4.4 * i, 0, -4.6), 4.1, 6.5 + 1.3 * ((i + int(x0 // 4.4)) % 3), rgb(('B5605A', '8FA8D8', 'E8C07A', '7AB08A')[(i + int(x0 // 4.4)) % 4]), (i + int(x0 // 4.4)) % 7) for i in range(-2, 4)]; [put('box', T(-(x0 % 1.1) + 1.1 * i, .085, -.3) @ S(.03, .01, 2.6), rgb('A8A49A')) for i in range(-5, 6)]; [(put('cyl', T(-(x0 % 5.5) + 5.5 * i, 1.6, -1.4) @ S(.035, 3.2, .035), INK), put('ball', T(-(x0 % 5.5) + 5.5 * i, 3.25, -1.4) @ S(.13), rgb('FFE9A8'), .3)) for i in (-1, 0, 1)]
def pair(t, g={}, d_={}, gap=.34, z=-.3, ph=9.0, rob=ROBE):
    """Side by side, straight at the camera, nobody says a word."""
    st = FEET(t * ph, .17, .06); a = you(T(-gap, .08, z), t, robe=rob, **{**dict(feet=st, eye=1.1, brow=.8, mouth='flat', sweat=True, hands=((.29, .74, .10 * math.sin(t * ph)), (-.29, .74, -.10 * math.sin(t * ph)))), **g}); b = dave(T(gap, .08, z), t, **{**dict(feet=st, eye=1.1, brow=.6, mouth='flat', hands=((.31, .74, .10 * math.sin(t * ph)), (-.31, .74, -.10 * math.sin(t * ph)))), **d_}); return a, b
# ---------- the wedding ----------
CREAM, ROSE = rgb('FFF6EC'), rgb('F58AB0')
def tier(y, r, h, M=T()): put('cyl20', M @ T(0, y + h / 2, 0) @ S(r, h, r), CREAM); [put('ball', M @ T(r * math.cos(a), y + .03, r * math.sin(a)) @ S(.045), ROSE) for a in np.arange(int(r * 40)) * 2 * math.pi / int(r * 40)]; [put('ball', M @ T((r + .005) * math.cos(a), y + h - .035 + .02 * math.cos(a * 8), (r + .005) * math.sin(a)) @ S(.04, .05, .03), WHITE) for a in np.arange(int(r * 48)) * 2 * math.pi / int(r * 48)]
def cake_(M=T(), cut=0): put('cyl20', M @ T(0, .70, 0) @ S(.74, .05, .74), WHITE); put('cyl20', M @ T(0, .34, 0) @ S(.70, .68, .70), rgb('F2C9D8')); tier(.72, .62, .34, M); tier(1.06, .46, .30, M); tier(1.36, .32, .24, M)
def doll(M, who): person(M @ S(.20), 1.0, **(dict(BRIDE, mouth='smile') if who else dict(GROOM, mouth='smile'))); who and veil(None, M @ S(.20))
BRIDE = dict(skin='C98A5E', hair='3A2418', top='FBF7EE', legs='FBF7EE', style='long', skirt=True, shoe='FBF7EE'); GROOM = dict(skin='F0B48A', hair='3A2A22', top='2A2D44', legs='2A2D44', tie='F58AB0', style='short')
def veil(H_, M=None): q = H_ if H_ is not None else M @ T(0, 1.57, .01); put('soft', q @ T(0, .06, -.20) @ S(.44, .56, .06), WHITE); [put('ball', q @ T(x, .235, .06) @ S(.045), ROSE if i % 2 else WHITE) for i, x in enumerate((-.14, -.07, 0, .07, .14))]
def garden(t):
    lawn(); [tree(T(x, 0, z), k, kind=0) for x, z, k in ((-3.0, -5.5, 1.1), (3.2, -5.2, 1.0), (-.6, -8, 1.5), (5.5, -8, 1.4), (-5.8, -8, 1.3))]; cloud(-5, 9, -34); cloud(7, 12, -38, 1.3)
    [put('cyl', T(s * 1.35, 1.35, -2.4) @ S(.05, 2.7, .05), WHITE) for s in (1, -1)]; [put('ball', T(1.35 * math.cos(a), 2.6 + .75 * math.sin(a), -2.4) @ S(.17), (ROSE, WHITE, rgb('FFD9E6'))[i % 3]) for i, a in enumerate(np.linspace(0, math.pi, 17))]
    [put('cone', T(-2.6 + .4 * i, 3.55 - .30 * math.sin(math.pi * ((i * .4 + 5.2) % 2.6) / 2.6), -3.2) @ RX(math.pi) @ S(.13, .24, .02), rgb(('FF8AB0', 'FFD23F', '7FE0BE', '8AD0F0')[i % 4])) for i in range(14)]
def couple(t, gx=-.92, bx=.92, z=-.75, **k): H_ = person(T(bx, 0, z) @ RY(-.3), t, **{**BRIDE, **dict(mouth='grin', eye=.9, hands=((.30, .9, .2), (-.24, 1.0, .28))), **k.get('b', {})}); veil(H_); person(T(gx, 0, z) @ RY(.3), t + 1, **{**GROOM, **dict(mouth='grin', eye=.9), **k.get('g', {})})
def frost(H_, n=9): [put('ball', H_ @ T(*p) @ S(.05 + .02 * (i % 3), .035, .045), CREAM) for i, p in enumerate(((0, .33, .05), (.13, .25, .10), (-.14, .24, .08), (.20, .05, .10), (-.21, -.02, .08), (.06, .16, .20), (-.10, .14, .20), (.12, -.14, .18), (-.05, .36, -.02))[:n])]
def s_cake(t, u, d):
    """The photographer has not noticed yet."""
    garden(t); cake_(); couple(1.0, -.66, .66, -.95, b=dict(mouth='grin', eye=.8), g=dict(mouth='grin', eye=.8)); H_ = T(0, 1.80, .02) @ RY(.10 * math.sin(t * 5)); head_you(H_, eye=1.25, brow=1.0, by=8, mouth='grit', look_=(math.sin(t * 6), 0), sweat=True, t=1); frost(H_); [put('ball', T(s * .25, 1.62, .20) @ S(.062), SKIN) for s in (1, -1)]; [put('ball', T(.24 * math.cos(a), 1.61, .24 * math.sin(a)) @ S(.06, .04, .06), CREAM) for a in np.arange(10) * .628]
    doll(T(-.31, 1.36, .24) @ RY(.3), 0); doll(T(.31, 1.36, .24) @ RY(-.3), 1); a = shot((0, 1.75, 3.0 - .18 * u), (0, 1.36, -.1), 38, t, WEDL, .003, hh=.12); f = max(0, 1 - abs(u - .75) / .08); return np.clip(a + 150 * f, 0, 255).astype(np.uint8) if f > 0 else a
def s_feet(t, u, d):
    """The same cake, cut open for you. He is standing in the table."""
    garden(t); br = rgb('8A5236'); put('cyl20', T(0, .70, -.30) @ S(.74, .05, .40), WHITE); put('soft', T(0, .34, -.32) @ S(1.40, .68, .10), rgb('A8607A')); [put('soft', T(s * .69, .34, -.10) @ S(.07, .68, .46), rgb('F2C9D8')) for s in (1, -1)]
    for y, r, h in ((.72, .62, .34), (1.06, .46, .30), (1.36, .32, .24)): put('soft', T(0, y + h / 2, -.30) @ S(2 * r, h, .10), br); [put('box', T(0, y + h * q, -.245) @ S(2 * r - .06, .035, .012), CREAM) for q in (.35, .68)]; [put('soft', T(s * r, y + h / 2, -.12) @ S(.07, h, .40), CREAM) for s in (1, -1)]; [put('ball', T(s * r, y + .04, z) @ S(.05), ROSE) for s in (1, -1) for z in (.08, -.08)]; [put('ball', T(s * (r - .10 * i), y + h, .0 - .1 * (i % 2)) @ S(.05, .045, .05), WHITE) for s in (1, -1) for i in range(int((r - .20) / .10) + 1)]
    q = .02 * math.sin(t * 20); H_ = you(T(0, .20, -.05), t, eye=1.2, brow=1.0, mouth='grit', look_=(0, .2), sweat=True, hands=((.16, 1.02 + q, .16), (-.16, 1.02 - q, .16)), feet=((.10, 0, 0), (-.10, 0, 0)), breath=False); frost(H_); doll(T(-.27, 1.60, -.12) @ RY(.3) @ S(.9), 0); doll(T(.27, 1.60, -.12) @ RY(-.3) @ S(.9), 1); return shot((0, 1.45, 3.7 - .15 * u), (0, 1.06, -.1), 38, t, WEDL, .003, hh=.1)
def s_bye(t, u, d):
    """This was supposed to be the end of it."""
    town(t); k = ease(ramp(u, .55, .9)); q = lerp(.27, .62, k); wv = .10 * math.sin(t * 16); you(T(-q, .08, -.3) @ RY(1.25 * (1 - k) + .35), t, eye=.7, brow=.3, mouth='smile', hands=((.22, 1.16, .30), (-.22, 1.16, .30)) if k < .5 else ((.40 + wv, 1.62, .1), (-.3, .78, .06))); dave(T(q, .08, -.3) @ RY(-1.25 * (1 - k) - .35), t, eye=.7, brow=.3, mouth='grin', hands=((.22, 1.10, .30), (-.22, 1.10, .30)) if k < .5 else ((.3, .78, .06), (-.40 + wv, 1.62, .1))); return shot((0, 1.6, 3.1), (0, 1.12, -.3), 38, t, DAY_, hh=.15)
def s_same(t, u, d):
    """The longest street in the world."""
    town(t, 0); gl = 1 if (u % 1.5) > .75 else 0; pair(t, dict(look_=(gl, 0)), dict(look_=(-(1 - gl) * .9, 0))); return shot((0, 1.55, 2.5 - .10 * u), (0, 1.16, -.3), 38, t, DAY_, hh=.15)
def s_hug(t, u, d):
    """Four pats on the back. That is a contract."""
    rays('E8A03A', 'FFD98A', t); p = .02 * abs(math.sin(t * 18)); you(T(-.19, 0, .0) @ RY(1.15), 1.0, eye=0, brow=.3, mouth='smile', hands=((.16, 1.20 + p, .38), (-.16, 1.12 + p, .38)), lean=.08); dave(T(.19, 0, -.40) @ RY(-1.15), 1.0, eye=0, brow=.3, mouth='grin', hands=((.16, 1.26 + p, .38), (-.16, 1.16 + p, .38)), lean=.08); return shot((0, 1.55, punch(u, 2.6, 2.1)), (0, 1.24, -.2), 37, t, RAY, hh=.04)
def s_care(t, u, d):
    """He even pointed."""
    rays('2F8A6A', '7FE0BE', t); H_ = you(T(0, 0, -.2), t, eye=.85, brow=.3, mouth='grin' if math.sin(t * 15) > 0 else 'open', hands=((.24, 1.36, .36), (-.24, 1.36, .36)), tilt=.12); [thumb(T(s * .24, 1.43, .18), 0) if 0 else None for s in (1, -1)]; return shot((0, 1.58, punch(u, 2.1, 1.6)), (0, 1.34, -.2), 37, t, RAY, hh=.04)
def s_twice(t, u, d):
    """Not looking. Very much not looking."""
    town(t, 0); pair(t, dict(look_=(.9, 0), mouth='grit', eye=1.2), dict(look_=(-1, 0), mouth='grin', yaw=-.55, eye=1.0, brow=.3), gap=.30); return shot((-.14, 1.60, 1.65 - .06 * u), (-.12, 1.36, -.3), 38, t, DAY_, hh=.1)
def s_out(t, u, d):
    """He is trying."""
    town(t, 0); pair(t, dict(look_=(.4, -.6), mouth='open' if u < .7 else 'wobble', eye=1.1, brow=1.0), dict(look_=(-1, 0), yaw=-.4, mouth='smile')); k = back(ramp(u, .08, .24)); M = T(-.10, 2.24, -.1) @ S(max(.02, k)); put('soft', M @ S(.86, .42, .04), WHITE); put('taper', M @ T(-.18, -.26, 0) @ RZ(math.pi - .3) @ S(.14, .20, .03), WHITE); n = int(u * 5) % 4; [put('ball', M @ T(x, 0, .03) @ S(.045 if i < n else .02), INK) for i, x in enumerate((-.2, 0, .2))]; return shot((0, 1.72, 2.6), (0, 1.46, -.3), 38, t, DAY_, hh=.1)
def s_pat(t, u, d):
    """Oscar, please."""
    town(t, 0); q = math.sin(t * 24); H_ = you(T(-.16, .08, -.2), t, eye=1.1, brow=.8, mouth='open', hands=((.20, .78 + .10 * (q > 0), .24), (-.20, .78 + .10 * (q <= 0), .24)), nod=.12, look_=(.2, .6), lean=.05); dave(T(.62, .08, -.7) @ RY(-.5), t, mouth='smile', eye=.9, brow=.3); return shot((-.05, 1.58, 2.3 - .1 * u), (.02, 1.20, -.2), 38, t, DAY_, hh=.1)
def s_block(t, u, d):
    """The whole block. In slides."""
    street(); M = T(.06 * math.sin(t * 9), .05 * abs(math.sin(t * 14)), -.2); you(M, t, eye=1.25, brow=.3, mouth='grin', look_=(-.9 if u < d * .5 else 0, 0), yaw=-.5 if u < d * .5 else 0, feet=FEET(t * 15, .42, .26), lean=.22, hands=((.36, 1.12 + .22 * math.sin(t * 15), .30 * math.cos(t * 15)), (-.36, 1.12 - .22 * math.sin(t * 15), -.30 * math.cos(t * 15))), breath=False); [put('ball', T(.14 * math.sin(i * 5), .10 + .05 * i, -.55 - .25 * i - .2 * ((t * 5) % 1)) @ S(.09 + .02 * i), WHITE, .4) for i in range(5)]; return shot((.45, 1.10, 3.1 - .15 * u), (0, 1.02, -.2), 40, t, DAY_, .012, hh=.1)
def s_hey(t, u, d):
    """What are the odds."""
    rays('C8641E', 'FFB65A', t); wv = .12 * math.sin(t * 17); dave(T(0, 0, -.2), t, mouth='yell' if says('hey', t) else 'grin', eye=1.1, brow=.6, by=10, hands=((.34, 1.30, .28), (-.42 + wv, 1.62, .15))); return shot((0, 1.60, punch(u, 2.4, 1.6)), (0, 1.38, -.2), 37, t, RAY, .010, hh=.03)
def s_shit(t, u, d): town(t); you(T(0, .08, -.3), 1.0, eye=1.25, brow=1.0, by=8, mouth='open' if says('shit', t) else 'grit', sweat=True, hands=((.3, 1.0, .2), (-.3, 1.0, .2)), breath=False); return shot((0, 1.60, punch(u, 1.7, 1.15)), (0, 1.42, -.3), 37, t, DAY_, .008, hh=.03)
def s_fence(t, u, d):
    """He has not jumped a fence since school. It shows."""
    lawn(); cloud(-5, 9, -34); house(T(1.8, 0, -8)); tree(T(-2.6, 0, -4.5)); fence(-4, 4, -.4); k = u / d; x = lerp(-1.15, .15, k); y = .0 + .72 * math.sin(math.pi * min(1, k * .92)); you(T(x, y, -.1) @ RY(1.1) @ RX(.55), t, eye=1.3, brow=1.0, mouth='yell', hands=((.45, 1.35, .30), (-.45, 1.35, .30)), feet=((.16, .22, -.35), (-.16, .40, .10)), breath=False); return shot((0, 1.35, 3.7), (0, 1.18, -.2), 40, t, DAY_, .01, hh=.05)
def s_crash(t, u, d):
    """Excuse me. Sorry. Lovely dress."""
    garden(t); couple(t, -.72, .72, -.9, b=dict(mouth='open', eye=1.25, brow=.8, look_=(-.8, 0), hands=((.4, 1.3, .1), (-.4, 1.3, .1))), g=dict(mouth='open', eye=1.25, brow=.8, look_=(.8, 0))); z = lerp(-2.0, .55, ramp(u, 0, d)); you(T(0, .05 * abs(math.sin(t * 14)), z), t, eye=1.25, brow=.8, mouth='grit', feet=FEET(t * 15, .42, .26), lean=.25, hands=((.36, 1.12 + .22 * math.sin(t * 15), .3), (-.36, 1.12 - .22 * math.sin(t * 15), .3)), breath=False); [put('box', T(1.0 * math.sin(i * 2.3), 2.2 - ((t * .8 + i * .37) % 1.6), .2 * math.cos(i)) @ RZ(t * 4 + i) @ S(.05, .03, .01), rgb(('FF8AB0', 'FFFFFF', 'FFD23F')[i % 3]), .3) for i in range(20)]; return shot((0, 1.6, 3.5), (0, 1.15, -.6), 40, t, WEDL, .012, hh=.1)
def s_dive(t, u, d):
    """A ten from the grandmother in row two."""
    garden(t); cake_(); k = ramp(u, .0, .28); y = lerp(3.4, 1.05, k * k); kick = .10 * math.sin(t * 26) * (k >= 1); M = T(0, y + .95, 0) @ RX(math.pi)
    if k < 1: you(M @ T(0, -.6, 0), 1.0, eye=1.2, mouth='yell', hands=((.2, 1.9, .1), (-.2, 1.9, .1)), feet=((.13, 0, .1), (-.13, 0, -.1)), breath=False)
    else: [(put('cyl', along((s * .10, 1.55, 0), (s * .16 + kick * s, 2.12, .05), .062), SKIN), put('cyl', T(s * .16 + kick * s, 2.12, .05) @ S(.066, .18, .066), SOCK), put('soft', T(s * .17 + kick * s, 2.24, .10) @ S(.12, .08, .27), SOCK), put('soft', T(s * .17 + kick * s, 2.29, .10) @ S(.14, .036, .30), SLIDE)) for s in (1, -1)]; put('bell2', T(0, 1.66, 0) @ RX(math.pi) @ S(.24, .16, .22), ROBE); [put('ball', T((.35 + 1.5 * (u - .28)) * math.cos(a), 1.7 + 1.6 * (u - .28) - 3.4 * (u - .28) ** 2 + .2 * math.sin(a * 3), (.35 + 1.2 * (u - .28)) * math.sin(a)) @ S(.05), CREAM) for a in np.arange(14) * .449]
    return shot((0, 1.75, 3.3), (0, 1.35, 0), 38, t, WEDL, .04 * math.exp(-max(0, u - .28) * 7) * (k >= 1), hh=.05)
def s_slice(t, u, d):
    """Dark in here. Then it is not."""
    g = .52; put('box', T(0, 1.5, -.9) @ S(8, 8, .1), rgb('4A2F2A')); [put('ball', T(1.0 * math.sin(i * 2.4), 1.5 + .9 * math.cos(i * 1.7), -.75) @ S(.10 + .04 * (i % 3)), rgb(('6A443A', '5A3A32')[i % 2])) for i in range(22)]; k = ease(ramp(u, g, g + .35)); H_ = T(0, 1.42, -.25); head_you(H_, eye=1.25 if u > .3 else .9, brow=1.0, by=8, mouth='flat' if k < .5 else 'grit', look_=(0, 0) if k > 0 else (math.sin(u * 14), 0), sweat=True, t=1); frost(H_, 7)
    if u < g: put('soft', T(lerp(.02, 0, u), lerp(2.35, 1.35, ease(ramp(u, .22, g))), .42) @ S(.05, .95, .02), METAL)
    [put('soft', T(s * (.42 + .24 * k), 1.45, .40) @ S(.84, 2.6, .20), CREAM) for s in (1, -1)] if u >= g else None
    return shot((0, 1.48, 2.0), (0, 1.32, -.2), 38, t, lamp(dict(ROOM, sunc=(.10 + .4 * k,) * 3, ambs=(.34 + .4 * k, .32 + .4 * k, .36 + .4 * k), ambg=(.28 + .3 * k,) * 3, fogd=0), (0, 1.7, 1.4), (.3 + .6 * k, .3 + .6 * k, .3 + .5 * k), 3), .01 * (u < g), hh=.02)
def s_stop(t, u, d):
    """Best man. Of course he is the best man."""
    rays('C8641E', 'FFB65A', t); H_ = dave(T(0, 0, -.2), t, bow_=1, top='2A2D44', legs='2A2D44', mouth='yell' if says('stop', t) else 'grin', eye=1.1, brow=.6, by=8, hands=((.25, 1.14, .50), (-.30, 1.42, .46)), tilt=.06 * math.sin(t * 6)); put('ball', H_ @ T(.02, -.02, .255) @ S(.05, .04, .04), CREAM); plate(T(.25, 1.20, .38)); put('wedge', T(.25, 1.28, .38) @ S(.20, .14, .18), CREAM); put('ball', T(.25, 1.36, .38) @ S(.035), ROSE); put('soft', T(-.30, 1.62, .32) @ RZ(.2) @ S(.05, .30, .015), METAL); return shot((0, 1.60, punch(u, 2.5, 1.7)), (0, 1.36, -.2), 37, t, RAY, .010, hh=.03)
def s_only(t, u, d):
    """He has made up his mind."""
    garden(t); H_ = you(T(0, 0, -.2), 1.0, eye=.62, brow=-.2, mouth='flat', hands=((.3, .78, .06), (-.3, .78, .06)), breath=False); frost(H_); doll(T(.07, 1.69, -.18), 1); [put('ball', T(x, y, z) @ S(.07, .05, .05), CREAM) for x, y, z in ((.12, 1.18, .02), (-.16, 1.05, .04), (.20, 1.26, -.12), (-.05, .86, .06))]; return shot((0, 1.62, 1.9 - .22 * u), (0, 1.38, -.2), 37, t, WEDL, hh=.06)
def peak_(x, z, s, h, r_=0): put('cone', T(x, h / 2, z) @ RY(r_) @ S(s, h, s), rgb('5A6A8A')); put('cone', T(x, h * .80 + .02, z) @ RY(r_) @ S(s * .43, h * .42, s * .43), WHITE)
def aurora(t): [K.pic(('au', j), lambda c, j=j: [(c.set_source_rgba(*rgb(('5AF0B0', '7AE8E0', 'A98AF0')[j]), .55 * (1 - i / 60)), c.rectangle(0, 250 - i * 4, 512, 4), c.fill()) for i in range(60)], T(-7 + 7 * j, 13 + 1.2 * math.sin(t * .8 + j), -44) @ RZ(.18 * math.sin(t * .5 + j * 2)) @ S(13, 8, 1), 512, 256, 1.0) for j in range(3)]
def cabin(M, col='C83A32', lit=1.0): house(M @ S(.62), rgb(col), rgb('F4F8FC'), rgb('F4F8FC'), lit=lit)
def norway(t, cab=1, n=0):
    put('box', T(0, -.05, 0) @ S(120, .1, 120), SNOW); put('box', T(0, .0, -17) @ S(120, .06, 11), rgb('3A6A9A')); [peak_(*p) for p in ((-8, -27, 6.5, 10, .3), (1.5, -31, 8, 13, .9), (10, -28, 7, 9.5, 1.4), (-16, -30, 8, 12, .5), (19, -32, 9, 13, .2))]; aurora(t); stars(40, 5, z=-58, y=(16, 50)); r = np.random.default_rng(7)
    [tree(T(x, 0, z), .75, mix(rgb('2F6A5A'), WHITE, .25), kind=1) for x, z in ((-3.4, -5.5), (3.9, -6.5), (-5.2, -8), (5.6, -9), (-2.2, -10))]; cab and cabin(T(1.5, 0, -6.2)); [put('ball', T(a + .15 * math.sin(t * 2 + i), 4.2 - ((t * .55 + b) % 4.2), z) @ S(.022), WHITE, .9) for i, (a, b, z) in enumerate(zip(r.uniform(-2, 2, 60), r.uniform(0, 4.2, 60), r.uniform(-4, 1.6, 60)))]
def s_norw(t, u, d):
    """No forwarding address."""
    norway(t); M = T(-.10, 0, -1.6 - .25 * u) @ RY(math.pi * .92); H_ = you(M, t, yaw=0, hands=((.30, .78, .06), (-.32, .92, .0)), feet=FEET(t * 7, .15, .05)); put('cyl20', H_ @ T(0, .20, 0) @ S(.24, .12, .23), RED); put('ball', H_ @ T(0, .34, 0) @ S(.07), WHITE); suitcase(M @ T(-.34, 0, -.02), rgb('B5703F')); return shot((0, 1.5, 3.0 - .1 * u), (.08, 1.85, -3), 44, t, FJ, hh=.2)
def cabinroom(z=-2.3): room(rgb('B5713F'), rgb('7A4A2C'), z, trim=rgb('8A5230')); [put('box', T(0, .35 + .40 * i, z + .06) @ S(18, .03, .02), rgb('8A5230')) for i in range(11)]
def s_name(t, u, d):
    """Sven has no past."""
    norway(t, 0); put('cyl', T(.34, .55, -.2) @ S(.045, 1.1, .045), WOOD_D); M = T(.34, 1.16, -.15) @ RY(-.12); put('soft', M @ S(.66, .40, .42), RED); board(M @ T(0, .0, .215), 'SVEN', .56, .28); put('box', M @ T(0, .23, 0) @ S(.66, .07, .44), WHITE); gr_sven(T(-.30, 0, -.35) @ RY(.25), t, 0, eye=.8, brow=.2, mouth='smile', hands=((.42, 1.38, .30), (-.3, .78, .06))); return shot((.03, 1.60, 2.55), (.06, 1.22, -.3), 38, t, FJ, hh=.12)
SVEN = rgb('4F6FB0')
def gr_sven(M, t, st=1, tilt_=0, **k): H_ = you(M, t, **k); put('cyl20', H_ @ T(0, .20, 0) @ S(.24, .12, .23), RED); put('cyl20', H_ @ T(0, .15, 0) @ S(.245, .05, .235), WHITE); put('ball', H_ @ T(0, .34, 0) @ S(.07), WHITE); st and tash(H_, tilt_, '7A3B22'); return H_
def s_tash(t, u, d):
    """It is glued on. He checks."""
    rays('27407A', '5A8AC8', t); k = back(ramp(u, .05, .2)); H_ = gr_sven(T(0, 0, -.2), 1.0, 0, eye=.7, brow=-.3, mouth='smile', tilt=.08, hands=((.18, 1.32, .30), (-.3, .8, .06))); tash(H_, .10 * math.sin(u * 20) * (1 - min(1, u * 2)), '7A3B22', .0) if k > .02 else None; u > .2 and K.pic('spk54', lambda c: (c.set_source_rgb(1, 1, 1), [c.line_to(64 + r * math.sin(a), 64 - r * math.cos(a)) for a, r in zip(np.arange(8) * .7854, [62, 12] * 4)], c.close_path(), c.fill()), H_ @ T(.16, -.07, .29) @ RZ(t * 3) @ S(.14 * max(.01, math.sin(min(3.1, (u - .2) * 6)))), 128, 128, 1); return shot((0, 1.60, punch(u, 1.9, 1.3)), (0, 1.42, -.2), 37, t, RAY, hh=.04)
def daysign(M, who, n): put('soft', M @ S(1.18, .92, .05), WHITE); K.pic(('days', who, n), lambda c: (c.set_source_rgb(*rgb('2F8A5A')), c.paint(), c.set_source_rgb(*WHITE), c.rectangle(24, 24, 652, 498), c.fill(), ctext(c, 'DAYS WITHOUT', 350, 120, 82, INK), ctext(c, who, 350, 226, 110, rgb('EE3B3B')), c.set_source_rgb(*INK), c.rectangle(110, 262, 480, 220), c.fill(), ctext(c, n, 350, 444, 190, rgb('FFD23F'))), M @ T(0, 0, .034) @ S(1.12, .87, 1), 700, 544, .15)
def s_years(t, u, d):
    """4,015 is eleven years. He counted."""
    cabinroom(); n = int(lerp(1, 4015, ease(ramp(u, .0, d * .62)))); daysign(T(0, 2.10, -2.1), 'DAVE', f'{n // 5 * 5 if n < 4015 else n:,}'); gr_sven(T(-.0, -.24, -1.25), t, eye=.75, brow=.2, mouth='smile', hands=((.17, 1.10, .28), (-.17, 1.10, .28)), nod=-.04); mug(T(0, .90, -.92), RED); return shot((0, 1.72, 2.0 - .1 * u), (0, 1.33, -1.6), 39, t, lamp(CAB, (.9, 1.8, -.6), (.7, .45, .22), 3.6), hh=.12)
def indoor(t, k=0.0): cabinroom(-1.7); z = -1.64; put('box', T(0, 1.22, z) @ S(1.34, 2.5, .06), rgb('F4F8FC')); put('box', T(0, 1.20, z + .02) @ S(1.14, 2.32, .05), rgb('1B2A5A'), .5); [put('ball', T(-.5 + 1.0 * ((i * .377) % 1), 2.3 - ((t * .5 + i * .21) % 2.2), z + .06) @ S(.018), WHITE, 1) for i in range(16)] if k > .1 else None; D_ = T(-.57, 1.20, z + .07) @ RY(k * 1.85) @ T(.57, 0, 0); put('soft', D_ @ S(1.12, 2.30, .07), rgb('3F6F9A')); put('ball', D_ @ T(.45, -.05, .06) @ S(.045), GOLD); [put('soft', D_ @ T(0, y, .04) @ S(.80, .84, .02), rgb('5A8AB8')) for y in (.54, -.52)]
CABL = lambda: lamp(CAB, (.8, 2.0, -.2), (.75, .48, .24), 4.0)
def s_knock(t, u, d):
    """Nobody ever knocks."""
    indoor(t); gr_sven(T(.02, 0, -.35) @ RY(.55), 1.0, eye=1.2, brow=.6, mouth='flat', yaw=.35, look_=(.8, 0), hands=((.18, 1.10, .28), (-.3, .8, .06))); mug(T(.02, 0, -.35) @ RY(.55) @ T(.18, 1.16, .33), RED); return shot((0, 1.62, 2.6 - .12 * u), (0, 1.28, -.8), 38, t, CABL(), .010 * (math.sin(t * 9) > .6), hh=.06)
def s_fake(t, u, d):
    """The glue does not like the cold."""
    k = ease(ramp(u, .0, .22)); indoor(t, k)
    if k > .2: dave(T(.04, .04, -1.25), 1.0, st=.42, eye=.9, brow=.2, mouth='flat', top='4A6A3A', legs='3A3A4A', hands=((.3, .8, .06), (-.3, .8, .06)), hat=None, breath=False); H = T(.04, 1.61, -1.24); put('cyl20', H @ T(0, .20, 0) @ S(.25, .10, .24), rgb('3A6A9A')); put('ball', H @ T(0, .32, 0) @ S(.07), WHITE); [put('ball', T(.04 + s * .2, 1.31, -1.2) @ S(.07, .03, .08), WHITE) for s in (1, -1)]
    return shot((0, 1.62, punch(u - .5, 2.2, 1.0, .2) if u > .5 else 2.2), (.02, 1.38, -1.2), 38, t, CABL(), hh=.05)
def s_foll(t, u, d):
    """Now he is the angry one."""
    rays('A8321E', 'FF7A3A', t); f = ramp(u, .55, 1.0); H_ = dave(T(0, 0, -.2), t, top='4A6A3A', legs='3A3A4A', mouth='yell' if says('foll', t) else 'grit', eye=1.2, brow=-.9, hands=((.42, 1.36, .24), (-.20, 1.36, .44)), tilt=.05 * math.sin(t * 30)); put('cyl20', H_ @ T(0, .20, 0) @ S(.25, .10, .24), rgb('3A6A9A')); put('ball', H_ @ T(0, .32, 0) @ S(.07), WHITE); tash(H_, .42 + 1.6 * f, dy=-.55 * f * f); return shot((0, 1.60, punch(u, 2.3, 1.5)), (0, 1.38, -.2), 37, t, RAY, .014, hh=.03)
def s_run(t, u, d):
    """The same wall, in the only other house."""
    cabinroom(); daysign(T(0, 2.10, -2.1), 'GREG', '4,015'); dave(T(0, -.24, -1.25), 1.0, eye=.95, brow=.9, mouth='sad', top='4A6A3A', legs='3A3A4A', hands=((.17, 1.10, .28), (-.17, 1.10, .28)), tear=u > .9); mug(T(0, .90, -.92), rgb('3A6A9A')); return shot((0, 1.72, punch(u, 2.6, 1.95)), (0, 1.33, -1.6), 39, t, lamp(CAB, (-.9, 1.8, -.6), (.7, .45, .22), 3.6), hh=.1)
def fire_(t): put('soft', T(0, .95, -1.45) @ S(1.30, 1.9, .30), rgb('8A93A8')); put('box', T(0, .62, -1.28) @ S(.86, .95, .04), INK); flames(T(0, .22, -1.24), t, 9, .60, .55); put('soft', T(0, 1.92, -1.40) @ S(1.6, .10, .44), WOOD_D)
FIREL = lambda t: lamp(CAB, (0, .7, -.7), (1.0 + .1 * math.sin(t * 13), .55, .22), 3.4)
def both(t, g, d_, gap=.36, z=-.55, r_=.5): a = gr_sven(T(-gap, 0, z) @ RY(r_), t, **g); b = dave(T(gap, 0, z) @ RY(-r_), t + .4, **{**dict(top='4A6A3A', legs='3A3A4A'), **d_}); return a, b
def s_laugh(t, u, d): cabinroom(); fire_(t); q = .05 * abs(math.sin(t * 13)); both(t, dict(eye=0, brow=.4, mouth='yell', nod=-.18, hands=((.22, 1.22 + q, .36), (-.12, 1.0, .28))), dict(eye=0, brow=.4, mouth='yell', nod=-.18, hands=((.12, 1.0, .28), (-.22, 1.22 + q, .36)))); [mug(T(x, 1.30 + q, -.26), rgb('F2C14E')) for x in (-.07, .07)]; return shot((0, 1.6, 2.5 - .1 * u), (0, 1.22, -.6), 38, t, FIREL(t), hh=.12)
def s_cry(t, u, d): cabinroom(); fire_(t); both(t, dict(eye=.7, brow=1.0, mouth='wobble', tear=True, tilt=.12), dict(eye=.7, brow=1.0, mouth='wobble', tear=True, tilt=-.12), .30, r_=.2); return shot((0, 1.62, punch(u, 2.2, 1.75)), (0, 1.36, -.6), 38, t, FIREL(t), hh=.05)
def s_hug2(t, u, d): cabinroom(); fire_(t); p = .02 * abs(math.sin(t * 15)); gr_sven(T(-.19, 0, -.2) @ RY(1.15), 1.0, eye=0, brow=.8, mouth='smile', tear=True, hands=((.16, 1.20 + p, .38), (-.16, 1.12 + p, .38)), lean=.10); dave(T(.19, 0, -.60) @ RY(-1.15), 1.0, eye=0, brow=.8, mouth='smile', tear=True, top='4A6A3A', legs='3A3A4A', hands=((.16, 1.26 + p, .38), (-.16, 1.16 + p, .38)), lean=.10); return shot((0, 1.55, 2.2 - .15 * u), (0, 1.26, -.4), 37, t, FIREL(t), hh=.08)
def porch_(t): norway(t, 0); cabin(T(0, 0, -4.4))
def s_real(t, u, d):
    """It was a good goodbye. Everything was said."""
    porch_(t); wv = .10 * math.sin(t * 15); gr_sven(T(-.38, 0, -.6) @ RY(.55), t, eye=.75, brow=.6, mouth='smile', hands=((.3, .8, .06), (-.40 + wv, 1.62, .10))); dave(T(.38, 0, -.6) @ RY(-.55), t, eye=.75, brow=.6, mouth='grin', top='4A6A3A', legs='3A3A4A', hands=((.40 + wv, 1.62, .10), (-.3, .8, .06))); return shot((0, 1.6, 2.8 - .1 * u), (0, 1.25, -.7), 38, t, FJ, hh=.12)
def s_left(t, u, d):
    """The same picture as in second four, in the snow, eleven years later. Then they both feel their pockets."""
    g = L['left'].t0 - (t - u); e_ = L['left'].t1 - (t - u); norway(t, 0); v = u - e_; cab = cabin(T(2.9, 0, -8)); dk = dict(top='4A6A3A', legs='3A3A4A')
    if u < g + .75: k = ease(ramp(u, g + .15, g + .7)); a = lerp(0, 1, k); gr_sven(T(-.36, 0, -.6) @ RY(lerp(.5, 1.5, k)), t, eye=.9, brow=.3, mouth='smile'); dave(T(.36, 0, -.6) @ RY(lerp(-.5, 1.5, k)), t, eye=.9, brow=.3, mouth='smile', **dk); return shot((0, 1.6, 2.8), (0, 1.22, -.6), 38, t, FJ, hh=.1)
    p = v > 1.05; q = math.sin(t * 24); gl = 1 if v > .45 else 0; st = FEET(t * 8, .15, .05); H = ((.20, .78 + .10 * (q > 0), .24), (-.20, .78 + .10 * (q <= 0), .24)); wk = lambda s: ((.30, .74, .10 * math.sin(t * 8)), (-.30, .74, -.10 * math.sin(t * 8)))
    gr_sven(T(-.34, 0, -.3), t if p else t, feet=st, eye=1.15, brow=.9, mouth='flat' if not p else 'open', look_=(gl if not p else 0, 0 if not p else .6), nod=.10 * p, hands=H if p else wk(1)); dave(T(.34, 0, -.3), t, feet=st, eye=1.15, brow=.8, mouth='flat' if not p else 'open', look_=(-gl if not p else 0, 0 if not p else .6), nod=.10 * p, hands=H if p else wk(1), **dk); return shot((0, 1.55, 2.5 - .06 * u), (0, 1.16, -.3), 38, t, FJ, hh=.1)
WIDE.update(s_cake=1.12, s_bye=1.3, s_same=1.22, s_out=1.22, s_pat=1.1, s_fence=1.15, s_crash=1.1, s_laugh=1.2, s_hug=1.05, s_real=1.15, s_left=1.22, s_name=1.32, s_twice=1.1, s_cry=1.05)
o = lambda k: L[k].t0 - .04
run('gg54', [(0, s_cake), (w('cake', 'bathrobe') - .30, s_feet), (o('dave'), s_bye), (w('dave', 'then') - .12, s_same), (o('hug'), s_hug), (w('hug', 'already', 1) - .12, s_care), (w('hug', "can't") - .16, s_twice), (o('out'), s_out), (o('block'), s_pat), (w('block', 'run') - .16, s_block), (o('hey'), s_hey), (o('shit'), s_shit), (o('wed'), s_fence), (w('wed', 'crash') - .12, s_crash), (w('wed', 'dive') - .14, s_dive), (w('wed', 'somebody') - .20, s_slice), (o('stop'), s_stop), (o('only'), s_only), (o('norw'), s_norw), (L['norw'].t1 + .42, s_name), (w('new', 'new', 1) - .03, s_tash), (w('new', 'eleven') - .05, s_years), (w('new', 'then') - .05, s_knock), (w('new', "it's") - .06, s_fake), (o('foll'), s_foll), (o('run'), s_run), (o('real'), s_laugh), (w('real', 'cry') - .12, s_cry), (w('real', 'hug') - .16, s_hug2), (w('real', 'say') - .10, s_real), (o('left'), s_left)], TOTAL)
if __name__ == '__main__': main('gg54')
