"""GG41, The Alarm Clock: he hits snooze and it hits back. Getting knocked out is free sleep. python3 gg41.py sheet"""
from gg_genius import *
from gg_folk import *
import script_gg41 as SC
L, TOTAL, w = start('gg41', SC, dict(hit=.05, mouth=.18, up=.03, five=.12, ref=.05, count=.10, warm=.03, free=.30, want=.03, me=.15, dirty=.05, mom=.32, plug=.10, shit=.30, run=.03, late=.10, sat=.62, bed=.06, again=1.70), dict(hit=.08, five=.03, count=.08, me=.05, mom=.08, plug=.05, shit=.22, late=.06, sat=.42, again=.10), {'SNOOZE,', 'BACK.', 'FACE.', 'GET', 'UP.', 'FIVE', 'MINUTES,', 'REFEREE', 'ONE!', 'TWO!', 'THREE!', 'WARM,', 'FREE', 'SLEEP.', 'WANT', 'IT.', 'HEAD', 'FIRST.', 'BLANKET.', 'MOM.', 'GREGORY?', 'BED?', 'PLUG.', 'AMAZING.', 'BATHROBE,', 'LATE!', 'SATURDAY.', 'BED.'})
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); k = dict(deep='FF4A3A', greg='7FE0BE', ref='8FD0F0', mom='FF9AD0', clock='FFB13A').get(o.who if o else ''); return rgb(k) if k else d
GB.COL = Voice()
MORN = dict(sun=(.30, .70, .85), sunc=(.54, .46, .36), ambs=(.66, .62, .62), ambg=(.46, .40, .40), fogd=0); RINGL = dict(sun=(.10, .95, .50), sunc=(.62, .58, .50), ambs=(.52, .50, .60), ambg=(.38, .34, .42), fogd=0); GLORY = dict(sun=(-.35, .55, .80), sunc=(.70, .56, .34), ambs=(.76, .72, .62), ambg=(.56, .50, .42), fogd=0); DARKO = dict(sun=(-.3, .8, .7), sunc=(.26, .28, .38), ambs=(.42, .44, .58), ambg=(.30, .30, .40), fogd=0)
YEL, CREAM, GLV, GLV_D = rgb('FFB62E'), rgb('FFF6E0'), rgb('E8322E'), rgb('B01F22')
REFL = dict(skin='E3A67A', hair='2A1E1A', top='FBF7EE', legs='1D1B2A', style='bald', stache=True, wide=1.05); MOML = dict(skin='F2B98C', hair='9A5A3A', top='EE7AB0', legs='EE7AB0', style='short', skirt=True); MOP = dict(skin='8A5638', hair='9A9FB0', top='4F7FA0', legs='3F5F80', style='short', stache=True, hat='4F7FA0')
says = lambda key, t, r=20: L[key].t0 <= t < L[key].t1 and math.sin(t * r) > -.3
# ---------- the clock ----------
def glove(M, s=1.0): M = M @ S(s); put('ball2', M @ S(.135, .125, .150), GLV); put('ball', M @ T(.085, .055, .03) @ S(.058, .055, .085), mix(GLV, WHITE, .10)); put('cyl20', M @ T(0, 0, -.155) @ RX(math.pi / 2) @ S(.088, .10, .088), WHITE); put('cyl20', M @ T(0, 0, -.115) @ RX(math.pi / 2) @ S(.092, .025, .092), GLV_D)
def aim(a, b):
    """A place at b whose z axis points away from a."""
    d = np.array(b, float) - np.array(a, float); d /= max(1e-6, np.linalg.norm(d)); x = np.cross((0, 1, 0), d); x /= max(1e-6, np.linalg.norm(x)); y = np.cross(d, x); m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = x, y, d, b; return m
def spring(M, a, b, n=9, r=.05):
    """A coil from a to b, with a glove on the end."""
    a, b = np.array(a, float), np.array(b, float); A = aim(a, b); P = [tuple(a + (b - a) * (i / (n * 4)) + (A[:3, 0] * math.cos(i * math.pi / 2) + A[:3, 1] * math.sin(i * math.pi / 2)) * r * min(1, i / 3, (n * 4 - i) / 3)) for i in range(n * 4 + 1)]; [put('cyl', M @ along(p, q, .013), METAL) for p, q in zip(P, P[1:])]; return A
def clock(M, t=0.0, eye=1.0, brow=0.0, mouth='flat', look_=(0, 0), lh=(.46, .44, .20), rh=(-.46, .44, .20), sp=None, ringing=0.0, sweat=False, dead=False, mask=False, hm=(7, 0), gs=1.0):
    """The alarm clock. lh, rh: where his gloves are; sp 0, 1: this arm is a spring."""
    j = .02 * ringing * math.sin(t * 95); M = M @ T(j, 0, 0) @ RZ(j * 2)
    for s in (1, -1): put('cyl', M @ along((s * .14, .16, 0), (s * .20, .03, .03), .030), INK); put('ball', M @ T(s * .20, .03, .05) @ S(.055, .035, .085), INK); put('ball2', M @ T(s * .19, .75, 0) @ RZ(-s * .5) @ S(.135, .10, .125), GOLD); put('ball', M @ T(s * .235, .845, 0) @ S(.028), INK); put('cyl', M @ along((s * .13, .62, 0), (s * .19, .74, 0), .022), INK)
    put('cyl', M @ T(0, .77, 0) @ S(.014, .14, .014), METAL); put('ball', M @ T(j * 3, .86, 0) @ S(.040), METAL); C_ = M @ T(0, .42, 0) @ RX(math.pi / 2); put('cyl20', C_ @ S(.335, .22, .335), YEL); put('cyl20', C_ @ T(0, .115, 0) @ S(.300, .02, .300), mix(YEL, INK, .18)); put('cyl20', C_ @ T(0, .122, 0) @ S(.275, .02, .275), CREAM)
    F = M @ T(0, .42, .136); [put('box', F @ RZ(i * math.pi / 6) @ T(0, .245, 0) @ S(.018 if i % 3 else .030, .034, .006), INK) for i in range(12)]
    for s in (1, -1):
        E = F @ T(s * .098, .065, .01)
        if dead: [put('box', E @ T(0, 0, .02) @ RZ(a) @ S(.13, .026, .012), INK) for a in (.785, -.785)]; continue
        if mask: continue
        put('ball', E @ S(.074, .080 * max(.10, min(1.3, eye)), .040), (1, 1, 1)); put('ball', E @ T(look_[0] * .028, look_[1] * .028, .032) @ S(.032 if eye < 1.12 else .019), INK); eye < .85 and put('soft', E @ T(0, .080 * eye * .72 + .012, .012) @ S(.160, .075 * (1.05 - eye) + .012, .070), YEL); put('soft', E @ T(0, .112 + .02 * (eye > 1.1), .02) @ RZ(-s * brow * .5) @ S(.150, .034, .03), INK)
    if mask: put('soft', F @ T(0, .070, .030) @ S(.46, .15, .05), rgb('7A5AD0')); K.pic('msk', lambda c: (c.set_source_rgb(*WHITE), c.set_line_width(16), c.set_line_cap(1), [(c.arc(x, 40, 56, .4, 2.74), c.stroke()) for x in (110, 290)]), F @ T(0, .07, .058) @ S(.42, .13, 1), 400, 124)
    Q = F @ T(0, -.115, .012)
    if mouth == 'flat': put('soft', Q @ S(.13, .022, .02), INK)
    elif mouth == 'smile': [put('soft', Q @ T(.045 * i, .010 * abs(i) ** 1.5, 0) @ RZ(.16 * i) @ S(.056, .022, .02), INK) for i in (-2, -1, 0, 1, 2)]
    elif mouth == 'sad': [put('soft', Q @ T(.04 * i, -.010 * abs(i) ** 1.5, 0) @ RZ(-.16 * i) @ S(.050, .022, .02), INK) for i in (-2, -1, 0, 1, 2)]
    elif mouth in ('open', 'yell'): r = dict(open=(.055, .045), yell=(.105, .080))[mouth]; put('cyl20', Q @ RX(math.pi / 2) @ S(r[0], .02, r[1]), rgb('7A1F2B')); mouth == 'yell' and put('soft', Q @ T(0, .050, .012) @ S(.13, .030, .01), WHITE)
    elif mouth == 'grin': put('soft', Q @ S(.25, .085, .02), INK); [put('box', Q @ T(.044 * i, 0, .012) @ S(.036, .062, .008), WHITE) for i in (-2, -1, 0, 1, 2)]
    if sweat: [put('ball', F @ T(s * .24, .13 - .10 * ((t * .9 + (s > 0) * .5) % 1), .05) @ S(.020, .032, .014), rgb('7FD6FF'), .3) for s in (1, -1)]
    for i, (s, h) in enumerate(((1, lh), (-1, rh))):
        if h is None: continue
        a = (s * .32, .42, 0)
        if sp == i: glove(M @ spring(M, a, h), gs)
        else: e, b = ik(a, h, .20, .20, (s * .6, -.7, -.3)); put('cyl', M @ along(a, e, .026), METAL); put('cyl', M @ along(e, b, .026), METAL); glove(M @ aim(tuple(e), tuple(b)), .82 * gs)
# ---------- places ----------
def windo(x=-1.12, sun=.5, col='8FD0F0'): put('box', T(x, 2.05, -2.12) @ S(1.1, 1.2, .06), WHITE); put('box', T(x, 2.05, -2.08) @ S(.96, 1.06, .04), rgb(col), sun); put('box', T(x, 2.05, -2.05) @ S(.04, 1.06, .03), WHITE); put('box', T(x, 2.05, -2.05) @ S(.96, .04, .03), WHITE)
def bedroom(wall='E79A86', bl='4F6FD8', sun=.5, win='8FD0F0'): room(rgb(wall), rgb('A8703F'), -2.2); windo(-1.12, sun, win); bed(T(0, 0, -1.75), rgb(bl), 1.7); put('soft', T(1.22, .34, -1.35) @ S(.62, .68, .5), WOOD_D); put('soft', T(1.22, .42, -1.09) @ S(.46, .22, .02), WOOD); put('ball', T(1.22, .42, -1.07) @ S(.03), GOLD)
NS = lambda ry=-.5: T(1.22, .68, -1.30) @ RY(ry)
SIT_ = dict(hip=.60, feet=((.12, 0, .40), (-.12, 0, .40)))
def inbed(t, M=None, **k): return you(T(0, .10, -.70) if M is None else M, t, **{**SIT_, **dict(hands=((.28, .70, .30), (-.28, .70, .30))), **k})
def ropes(z0=-2.0, z1=.55, x=1.55):
    """His bed is a boxing ring now."""
    for a in (1, -1): [put('cyl20', T(a * x, .72, z) @ S(.055, 1.44, .055), (RED, rgb('4F7FE0'))[a < 0]) for z in (z0, z1)]; [put('cyl', along((a * x, y, z0), (a * x, y, z1), .022), c) for y, c in ((.55, RED), (.90, WHITE), (1.25, rgb('4F7FE0')))]
    [put('cyl', along((-x, y, z0), (x, y, z0), .022), c) for y, c in ((.55, RED), (.90, WHITE), (1.25, rgb('4F7FE0')))]
def ref(M, t, **k):
    H_ = person(M, t, **{**REFL, **k}); h = k.get('hip', .80); B = M @ T(0, h, 0) @ RX(k.get('lean', 0)); [put('soft', B @ RY(a) @ T(0, .23, .150 + .062 * abs(math.sin(a))) @ RX(-.13) @ S(.042, .40, .05), INK) for a in (-1.15, -.70, -.24, .24, .70, 1.15)]; [put('cone', B @ T(s * .045, .49, .16) @ RZ(s * math.pi / 2) @ S(.035, .08, .02), INK) for s in (1, -1)]; return H_
def halo(H_, t, n=5, r=.34, v=4.0): [K.pic('star', lambda c: (c.set_source_rgb(*rgb('FFE03A')), [c.line_to(128 + q * math.sin(a), 128 - q * math.cos(a)) for a, q in zip(np.arange(10) * math.pi / 5, [120, 52] * 5)], c.close_path(), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(12), c.stroke()), T(*at(H_, (0, .40, 0))) @ T(r * math.cos(t * v + i * 6.283 / n), .03 * math.sin(t * 5 + i), r * .5 * math.sin(t * v + i * 6.283 / n)) @ S(.13), 256, 256, .8) for i in range(n)]
def print_(H_, s=1, k=1.0): put('ball', H_ @ T(s * .125, -.075, .165) @ RY(s * .62) @ S(.080 * k, .072 * k, .020), rgb('F0605A'))
def pow_(M, k=1.0, txt='POW!'): K.pic(('pow', txt), lambda c: ([(c.new_path(), [c.line_to(256 + q * r * math.sin(a), 256 - q * r * .92 * math.cos(a)) for a, q in zip(np.arange(24) * math.pi / 12, [1, .66, .88, .62] * 6)], c.close_path(), c.set_source_rgb(*rgb(cc)), c.fill()) for r, cc in ((250, '1D1B2A'), (232, 'FF4A2E'), (178, 'FFD23F'))], c.translate(256, 256), c.rotate(-.12), ctext(c, txt, 0, 46, 128, WHITE, stroke=26)), M @ S(max(.02, k)), 512, 512, .9)
def floor_(t, u, y=.20, **k):
    """Flat on his back, head on the left, on the rug in front of the bed."""
    return you(T(.98, y, 1.15) @ RZ(math.pi / 2) @ S(.86), t, **{**dict(hip=.80, breath=False, hands=((.36, .92, .16), (-.10, 1.12, .22)), feet=((.13, .02, .04), (-.13, .0, .0)), eye=0, mouth='smile'), **k})
def rug(): put('soft', T(0, .015, 1.25) @ S(2.9, .03, 1.3), rgb('F2D9A8')); put('soft', T(0, .02, 1.25) @ S(2.6, .03, 1.05), rgb('4DB3A2'))
def pillowhead(t, tilt=1.0, blan='4F6FD8', x=0.0, **k):
    """Greg's head on a pillow, large, blanket up to his chin."""
    room(rgb('C98A86'), rgb('A8703F'), -1.6); put('soft', T(0, 1.05, -.62) @ S(3.4, 1.5, .10), WOOD); put('soft', T(-.05, .86, -.20) @ RZ(.03) @ S(1.36, .46, .62), WHITE); put('soft', T(.0, .55, .0) @ S(3.4, .40, 1.3), rgb('F4F1EA')); Hd = T(x - .10, 1.12, .10) @ RZ(tilt); head_you(Hd, **{**dict(t=1.0), **k}); put('soft', T(.62, .92, .12) @ RZ(-.25) @ S(1.00, .52, .72), rgb(blan)); put('soft', T(.18, .93, .17) @ RZ(-.32) @ S(.16, .50, .74), WHITE); return Hd
# ---------- shots ----------
def s_hit(t, u, d):
    """Frame 1: a boxing glove is in his face, and an alarm clock is on the other end of it."""
    g = w('hit', 'hits') - .04 - (t - u); v = u if u < g else u - g; q = math.exp(-v * 7); k = .62 + .38 * math.cos(min(1, v / .55) * 0) ; bedroom(); s2 = u >= g; off = .30 * ease(ramp(v, .32, .55)) if not s2 else 0
    H_ = inbed(t + .5, T(-.27, .10, -.70), mouth='yell' if not s2 else 'grit', eye=1.3, brow=1.0, by=10, tilt=.34 + .30 * q - off * .6, yaw=-.10 - .12 * q, lean=0, breath=False, hands=((.42, 1.12, .24), (-.52, 1.20 + .1 * q, .12)), look_=(.8, 0)); p = at(H_, (.262 + off, -.05, .13)); M = T(.52, .84, -.40) @ RY(-.55) @ RZ(.08 * q); put('soft', T(.62, .42, -.45) @ S(.66, .84, .6), WOOD_D); clock(M, t, eye=.9, brow=-1.0, mouth='yell', look_=(-.9, .1), rh=at(np.linalg.inv(M), p), lh=(.44, .62, .16), sp=1, ringing=1, gs=1.25)
    [put('ball', T(p[0] - .05 + (.15 + v * 1.5) * math.cos(a), p[1] + (.12 + v * 1.4) * math.sin(a), p[2] + .1) @ S(.030 * max(.05, 1 - v * 2)), rgb('FFE03A'), .7) for a in np.arange(9) * .7]; return shot((.06, 1.56, 2.35 - .12 * u), (.06, 1.26, -.6), 38, t, MORN, .035 * q, hh=.1)
def s_face(t, u, d):
    """From his side. It comes slowly, and then all at once."""
    bedroom(); k = ramp(u, .10, d - .10) ** 2.2; M = T(0, .95, -.95) @ S(1.25); clock(M, t, eye=.8, brow=-1.0, mouth='grin', rh=(-.42, .40, .20), lh=(lerp(.36, .02, k), lerp(.40, .37, k), lerp(.25, 1.98, k)), sp=0, ringing=.6, gs=lerp(1.0, 1.35, k)); [put('box', T(1.0 * math.cos(a), 1.45 + 1.0 * math.sin(a), .3) @ RZ(a) @ S(.55, .018, .01), WHITE, .7) for a in np.arange(18) * .349 + .1]; return shot((0, 1.50, 2.0), (0, 1.44, -.9), 40, t, RINGL, .012 * k, hh=.05)
def s_norm(t, u, d):
    """Somebody else's bedroom."""
    bedroom('A8D8C0', 'F2C14E', .8); clock(NS(-.2), t, eye=.8, brow=.3, mouth='smile', lh=(.40, .30, .10), rh=(-.44, .72 + .05 * math.sin(t * 9), .10)); k = ease(ramp(u, .1, .5)); H_ = normal(T(-.05, .10, -.70), t, hip=lerp(.60, .84, k), feet=((.12, 0, lerp(.4, .05, k)), (-.12, 0, lerp(.4, .05, k))), top='8FB8E0', legs='8FB8E0', eye=.0 if u < .5 else 1.0, brow=.4, mouth='grin', hands=((.44, 1.5 + .2 * k, 0), (-.44, 1.5 + .2 * k, 0))); return shot((.12, 1.62, 3.3 - .1 * u), (.12, 1.28, -.7), 38, t, GLORY, hh=.1)
def s_go(t, u, d): bedroom(); H_ = inbed(t, eye=1.0, brow=-.7, mouth='flat', tilt=.14, hands=((.30, .72, .30), (-.34, 1.34, .30))); print_(H_, 1); halo(H_, t); put('ball', T(-.34, 1.44, -.40) @ S(.075), SKIN); palm(T(-.34, 1.42, -.38)) if 0 else None; return shot((0, 1.62, 1.9 - .2 * u), (0, 1.36, -.7), 37, t, MORN, hh=.08)
def s_five(t, u, d): rays('2F9A86', '7FE0BE', t); H_ = you(T(0, 0, -.2), 1.0, eye=.9, brow=-1.0, by=0, mouth=say(t), breath=False, hands=((.40, 1.28, .30), (-.36, .8, .1)), tilt=.05 * math.sin(t * 17)); print_(H_, 1); halo(H_, t); return shot((0, 1.62, punch(u, 2.2, 1.42)), (0, 1.40, -.2), 36, t, RAY, .014, hh=.04)
def s_ref(t, u, d):
    """Through the bedroom door. Nobody asked."""
    bedroom(); ropes(); k = back(ramp(u, .15, .45)); M = T(lerp(2.4, .56, k), 0, .25) @ RY(-.35); ref(M, t, feet=FEET(t * 11, .2, .1) if k < .9 else ((.17, 0, 0), (-.17, 0, 0)), eye=1.1, brow=-.8, mouth=say(t), hands=((.40, 1.62, .14), (-.20, 1.30, .32))); put('ball', M @ T(-.20, 1.33, .38) @ S(.04, .04, .06), METAL); H_ = inbed(t, T(-.22, .10, -.95), eye=1.2, brow=.9, mouth='open', look_=(.9, 0), yaw=.35); print_(H_, 1); clock(T(-.15, .60, -1.45) if 0 else T(-.62, .60, .0) @ RY(.55) @ S(.9), t, eye=.8, brow=-1.0, mouth='grin', lh=(.42, .60 + .06 * math.sin(t * 12), .22), rh=(-.42, .60 - .06 * math.sin(t * 12), .22)); return shot((0, 1.66, 3.75 - .1 * u), (0, 1.12, -.5), 38, t, RINGL, hh=.12)
def s_c0(t, u, d): bedroom(); ropes(); rug(); H_ = floor_(t, u); halo(H_, t, r=.30); ref(T(.10, .0, .62), t, hip=.52, lean=.55, feet=((.20, 0, -.1), (-.20, 0, .1)), eye=1.25, brow=-1.0, mouth=say(t), nod=.10, hands=((.46, .62, .40), (-.42, 1.35 - .5 * abs(math.sin(t * 9)), .30))); return shot((0, 1.50, 4.1), (0, .46, 1.0), 38, t, RINGL, .010, hh=.05)
def cnt(n):
    def f(t, u, d):
        c = (('C2331F', 'FF7A3A'), ('1F4FA8', '4F9BE8'), ('7A2A9A', 'C06AE0'))[n - 1]; rays(*c, t); k = punch(u, .3, 1, .12); K.pic(('cn', n), lambda c: ctext(c, str(n), 256, 440, 520, WHITE, stroke=40), T(.25, 1.99, -.6) @ RZ(-.10) @ S(.52 * k), 512, 512, .9); H_ = ref(T(-.06, .0, -.2), t, eye=1.3, brow=-1.0, by=8, mouth='yell', breath=False, hands=((.42, 1.10, .28), (-.36, 1.66, .22)), tilt=(.12, -.12, .12)[n - 1]); return shot((0, 1.62, punch(u, 2.3, 1.95)), (0, 1.44, -.2), 37, t, RAY, .016, hh=.03)
    f.__name__ = f's_n{n}'; return f
def s_warm(t, u, d):
    """The most comfortable man who ever lost a fight."""
    bedroom(); rug(); g = w('warm', 'realize') - .05 - (t - u); H_ = floor_(1.0, u, eye=0 if u < g else 1.2, mouth='smile', brow=.3, look_=(0, 0)); halo(H_, t, r=.30, v=1.6); zz(-.62, .62, 1.25, u) if u < g else None; z = ease(ramp(u, 0, d)); return shot((lerp(.0, -.40, z), lerp(1.45, 1.15, z), lerp(3.9, 2.75, z)), (lerp(-.05, -.42, z), lerp(.38, .10, z), 1.1), 38, t, MORN, hh=.05)
def s_free(t, u, d):
    """An idea. Look what it does to him."""
    put('box', T(0, .0, -.1) @ S(9, 9, .05), rgb('4DB3A2')); k = ease(ramp(u, .1, d)); head_you(T(0, 1.4, .1) @ RZ(.95 - .12 * k), eye=lerp(.6, 1.05, k), brow=-.5, by=6, look_=(0, 0), mouth='grin' if u > .5 else 'smile', t=1.0); [put('cone', T(0, 1.4, -.02) @ RZ(a + t * .5) @ T(0, 1.5, 0) @ RX(math.pi) @ S(.20, 2.6, .01), rgb('FFE03A'), .8) for a in np.arange(12) * .5236]; return shot((0, 1.42, lerp(1.7, 1.25, k)), (0, 1.30, 0), 37, t, RAY, hh=.03)
def s_want(t, u, d):
    """The clock has never seen this before."""
    bedroom(); ropes(); g = w('want', 'going') - (t - u); k = ramp(u, .0, d); M = T(lerp(-.62, -.34, k), 0, 1.0) @ RY(1.15); H_ = you(M, t, lean=.42, nod=-.42, eye=0 if u > g else 1.0, brow=.4, mouth='smile', feet=FEET(t * 7, .2, .08), hands=((.16, .95, -.34), (-.16, .95, -.34))); put('soft', H_ @ T(0, .02, -.30) @ RZ(.05) @ S(.70, .52, .20), WHITE); put('cyl', H_ @ T(0, .06, -.02) @ S(.24, .045, .24), rgb('B4BACA')); print_(H_, 1)
    clock(T(lerp(.40, .50, k), 0, 1.0) @ RY(-.62) @ S(1.4), t, eye=1.25, brow=.8, mouth='wobble' if 0 else 'sad', look_=(-.2, .1), lh=(.42, .16, .16), rh=(-.36, .62, .22), sweat=True); ref(T(.58, .42, -.9), t, eye=1.2, brow=.7, mouth='open', hands=((.24, .9, .2), (-.24, .9, .2)), look_=(-.4, 0)); return shot((.0, 1.45, 4.45 - .1 * u), (.0, .84, .7), 38, t, RINGL, hh=.12)
def s_me(t, u, d): rays('2F9A86', '7FE0BE', t); H_ = you(T(0, 0, -.2), 1.0, eye=1.3, brow=-1.0, by=6, mouth=say(t), breath=False, nod=-.12, lean=.10, hands=((.46, 1.15, .1), (-.46, 1.15, .1))); put('soft', H_ @ T(0, .04, -.24) @ S(.80, .58, .20), WHITE); put('cyl', H_ @ T(0, .135, 0) @ S(.236, .040, .226), rgb('B4BACA')); print_(H_, 1); return shot((0, 1.60, punch(u, 2.1, 1.35)), (0, 1.40, -.2), 36, t, RAY, .016, hh=.04)
def s_dirty(t, u, d):
    """He takes the gloves off. In his head."""
    bedroom('B05A6A'); clock(T(0, .75, -.45) @ S(1.3) @ RZ(.04 * math.sin(t * 3)), t, eye=.50, brow=-.9, mouth='grin' if u > .35 else 'flat', look_=(.7 * math.sin(t * 3), 0), lh=(.10, .10 + .02 * math.sin(t * 14), .32), rh=(-.10, .10 - .02 * math.sin(t * 14), .32)); return shot((0, 1.42, punch(u, 2.4, 2.05, .3)), (0, 1.14, -.4), 37, t, RINGL, hh=.05)
def s_blan(t, u, d):
    """The blanket leaves. He was holding on to it."""
    bedroom(); k = ease(ramp(u, .05, .55)); q = math.sin(t * 40) * .02; H_ = inbed(t, T(-.38, .10 + q * .3, -.62), eye=1.3, brow=1.0, mouth='yell', yaw=.5, tilt=-.1, hands=((.40, .92 + q, .40), (.12, .86 - q, .46)), breath=False); a = np.array((-.02, .98, -.20)); b = np.array((.34, .92, .12)); 
    for i in range(12): p = a + (b - a) * i / 11; put('soft', T(p[0], p[1] - .16 * math.sin(i / 11 * math.pi) + .05 * math.sin(i * 1.3 + t * 16), p[2]) @ RZ(.3 * math.sin(i + t * 12)) @ S(.17, .50 - .28 * abs(i / 11 - .5), .36), mix(rgb('4F6FD8'), WHITE, .10 * (i % 2)))
    clock(T(.48, .62, -.28) @ RY(-.45) @ S(1.25), t, eye=.8, brow=-1.0, mouth='grin', look_=(-.8, .2), lh=(.02, .18, .36), rh=(-.22, .20, .34)); return shot((.10, 1.66, 3.6), (.10, 1.08, 0), 38, t, MORN, .012, hh=.05)
def s_call(t, u, d):
    """No. Not that."""
    bedroom('B05A6A'); k = back(ramp(u, .0, .18)); clock(T(-.27, .72, -.55) @ RY(.15) @ S(1.2), t, eye=.5, brow=-.8, mouth='smile', look_=(.8, .1), lh=(.40, .66, .30), rh=(-.42, .36, .16)); M = T(.30, 1.56, -.10) @ RZ(-.06 + .05 * math.sin(t * 34)) @ RY(-.10) @ S(max(.05, k) * .82); put('soft', M @ S(.62, 1.10, .06), INK); K.pic('mom', lambda c: (c.set_source_rgb(*rgb('FF7AB0')), c.paint(), ctext(c, 'MOM', 256, 330, 210, WHITE), ctext(c, 'CALLING...', 256, 430, 74, WHITE), [(c.set_source_rgb(*rgb(q)), c.arc(x, 740, 74, 0, 7), c.fill()) for x, q in ((140, 'EE3B3B'), (372, '3FBF5A'))]), M @ T(0, 0, .034) @ S(.56, 1.03, 1), 512, 942, .9); return shot((.04, 1.52, 2.75), (.04, 1.26, -.3), 38, t, RINGL, .010, hh=.05)
def s_mom(t, u, d):
    """Curlers in. She was already awake."""
    rays('C83A7A', 'FF9AD0', t); H_ = person(T(0, 0, -.2), t, **{**MOML, **dict(eye=.62, brow=-.55, mouth='open' if says('mom', t) else 'flat', tilt=.10, hands=((.24, 1.32, .12), (-.34, .86, .10)))}); [(put('cyl20', H_ @ T(x, y, z) @ RZ(math.pi / 2) @ S(.062, .15, .062), rgb('8AD0F0')), put('cyl', H_ @ T(x, y, z) @ RZ(math.pi / 2) @ S(.066, .05, .066), rgb('9A5A3A'))) for x, y, z in ((0, .27, .05), (.16, .22, .02), (-.16, .22, .02), (0, .31, -.09), (.22, .10, -.02), (-.22, .10, -.02))]; handset(H_ @ T(.255, -.05, .03) @ RZ(-.12) @ RY(1.25) @ S(1.1)); specs(H_) if 'specs' in globals() else None; return shot((0, 1.60, punch(u, 2.0, 1.60)), (0, 1.38, -.2), 36, t, RAY, hh=.05)
def cord(a, b, sag=.2, n=8): P = [(lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n) - sag * math.sin(math.pi * i / n), lerp(a[2], b[2], i / n)) for i in range(n + 1)]; [put('cyl', along(p, q, .018), INK) for p, q in zip(P, P[1:])]
def s_plug(t, u, d):
    """The oldest trick there is."""
    bedroom(); ropes(); g = .42; k = ramp(u, g, g + .12); you(T(-.45, .0, 1.05) @ RY(.35), t, eye=1.0, brow=-1.0, mouth='grin' if k else 'grit', hands=((.42, 1.10 + .30 * k, .34), (-.36, 1.0 + .30 * k, .2)), lean=-.12 * k); p = (.11, 1.13 + .30 * k, 1.25); put('soft', T(*p) @ RZ(.4) @ S(.10, .12, .08), INK); [put('box', T(p[0] + x, p[1] - .10, p[2]) @ S(.016, .09, .016), METAL) for x in (-.01, .045)]; M = T(.45, 0, 1.0) @ RZ(-.10 * k) @ RY(-.25) @ S(1.35); clock(M, t if not k else 1.0, eye=1.3, brow=.9, mouth='yell' if not k else 'flat', look_=(-.8, -.5), lh=(.44, .30 if k else .66, .16), rh=(-.44, .28 if k else .66, .16), ringing=0, dead=k >= 1); cord(p, (.32, .22, .85), .45); k and u < g + .5 and [put('ball', T(p[0] + (u - g) * 1.6 * math.cos(a), p[1] - .1 + (u - g) * 1.4 * math.sin(a), p[2] + .05) @ S(.03 * max(.05, 1 - (u - g) * 2)), rgb('FFE03A'), 1) for a in np.arange(8) * .785]; return shot((.05, 1.45, 4.3 - .1 * u), (.05, .80, .8), 38, t, RINGL, hh=.1)
def s_sleep(t, u, d):
    """The referee is tired too."""
    bedroom('5A5A8A', '3A4A9A', 0, '1A2456'); clock(T(1.20, .68, -1.20) @ RZ(-.35) @ RY(-.3), 1.0, dead=True, lh=(.40, .10, .20), rh=(-.36, .10, .22)); put('soft', T(-.02, .92, -1.40) @ S(1.5, .40, .36), WHITE); q = .03 * math.sin(t * 2.2)
    head_you(T(-.36, 1.14, -1.05) @ RZ(-.30) @ RX(-.10), eye=0, mouth='smile', brow=.2, t=1); H_ = person(T(.40, .02 - .45, -1.12) @ RZ(.10), 1.0, **{**REFL, **dict(eye=0, brow=.2, mouth='open' if math.sin(t * 2.2) > 0 else 'flat', breath=False, nod=-.05)}); put('soft', T(0, .72 + q, -.55) @ S(1.86, .54 + q, 1.30), rgb('3A4A9A')); put('soft', T(0, .94 + q, -.98) @ S(1.88, .16, .34), WHITE); zz(-.40, 1.50, -.8, u); return shot((0, 1.85, 2.15 - .1 * u), (0, 1.08, -1.0), 38, t, lamp(NIGHT, (.2, 2.4, .6), (.55, .55, .75), 6), hh=.05)
HALO = lambda t: rays('FFD98A', 'FFF0B8', t * .4, z=-2.0, y=1.75)
def s_wake(t, u, d):
    """So much light."""
    bedroom('FFD9A0', '6FA8F0', 1.0, 'FFF6C8'); k = ease(ramp(u, .0, .5)); H_ = inbed(t, eye=0 if u < .35 else 1.0, brow=.4, mouth='grin', nod=-.08, hands=((lerp(.3, .62, k), lerp(.8, 1.62, k), .05), (-lerp(.3, .62, k), lerp(.8, 1.62, k), .05))); HALO(t)
    if u > .5: [pigeon(T(x, y + .04 * math.sin(t * 9 + i), z) @ RY(-x) @ S(.62), t + i, col=rgb(c), nod=.2 * math.sin(t * 13 + i)) for i, (x, y, z, c) in enumerate(((.62, 1.80, -.62, '6FC0F0'), (-.62, 1.80, -.62, 'F08AC0')))]
    return shot((0, 1.72, 3.0 - .15 * u), (0, 1.36, -.7), 38, t, GLORY, hh=.1)
def amaz(t, u, z, **k): bedroom('FFD9A0', '6FA8F0', 1.0, 'FFF6C8'); H_ = inbed(1.0, **{**dict(eye=1.1, brow=.5, by=6, mouth='grin', tilt=.06, hands=((.20, 1.02, .30), (-.20, 1.02, .30))), **k}); return H_, shot((.0, 1.60, z), (0, 1.36, -.7), 37, t, GLORY, hh=.04)
def s_amaz(t, u, d):
    """He has never felt this good. That should have told him."""
    bedroom('FFD9A0', '6FA8F0', 1.0, 'FFF6C8'); H_ = inbed(1.0, eye=1.1, brow=.5, by=6, mouth='grin', tilt=.06, hands=((.20, 1.02, .30), (-.20, 1.02, .30))); HALO(t); shine(H_); [K.pic('spk', lambda c: (c.set_source_rgb(1, 1, 1), [c.line_to(64 + r * math.sin(a), 64 - r * math.cos(a)) for a, r in zip(np.arange(8) * .7854, [62, 14] * 4)], c.close_path(), c.fill()), T(.55 * math.cos(i * 2.2), 1.55 + .35 * math.sin(i * 1.7), -.35) @ S(.16 * abs(math.sin(t * 4 + i))), 128, 128, 1) for i in range(7)]; return shot((0, 1.62, 1.35), (0, 1.38, -.7), 37, t, GLORY, hh=.04)
def s_shit(t, u, d):
    """Nobody feels like this at seven."""
    g = L['shit'].t0 - .05 - (t - u); bedroom('FFD9A0', '6FA8F0', 1.0, 'FFF6C8'); inbed(1.0, eye=1.3, brow=.9 if u > g else .5, by=10, mouth='grin' if u < g else ('open' if t < L['shit'].t1 else 'flat'), tilt=.06, hands=((.20, 1.02, .30), (-.20, 1.02, .30)), breath=False); HALO(t) if u < g else None; return shot((0, 1.62, 1.35 if u < g else punch(u - g, 1.35, .92)), (0, 1.40 if u > g else 1.38, -.7), 37, t, GLORY if u < g else dict(MORN, ambs=(.50, .50, .66)), .008 * (u > g), hh=.02)
def s_run(t, u, d):
    """Slides are not running shoes."""
    street(); M = T(.0 + .06 * math.sin(t * 9), .05 * abs(math.sin(t * 13)), -.2); you(M, t, eye=1.3, brow=1.0, mouth='yell', feet=FEET(t * 14, .42, .26), lean=.22, hands=((.36, 1.12 + .22 * math.sin(t * 14), .30 * math.cos(t * 14)), (-.36, 1.12 - .22 * math.sin(t * 14), -.30 * math.cos(t * 14))), breath=False); q = M @ T(0, 0, -.35); [put('ball', q @ T(.14 * math.sin(i * 5), .10 + .05 * i, -.25 * i - .2 * ((t * 5) % 1)) @ S(.09 + .02 * i), WHITE, .4) for i in range(5)]; return shot((.35, 1.10, 3.1 - .1 * u), (.0, 1.02, -.2), 40, t, dict(MORN, fogd=.004), .012, hh=.1)
def office(lit=0): room(rgb('93A6B4'), rgb('5F6B7C'), -4.2); [(put('soft', T(x, .72, z) @ S(1.05, .06, .55), WOOD), [put('box', T(x + s * .44, .36, z) @ S(.06, .70, .46), WOOD_D) for s in (1, -1)], put('soft', T(x, 1.0, z + .02) @ S(.50, .36, .05), INK), put('box', T(x, .80, z) @ S(.06, .16, .05), INK), chair(T(x, 0, z - .55), rgb('4A5268'))) for x, z in ((-1.35, -1.2), (1.35, -1.2), (-1.35, -2.9), (1.35, -2.9), (0, -3.3))]; [put('box', T(x, 3.3, -1.5) @ S(.9, .04, .25), WHITE, .9 * lit) for x in (-1, 1)]
def s_kick(t, u, d):
    """The door had a handle."""
    k = out(ramp(u, .22, .5)); room(rgb('93A6B4'), rgb('5F6B7C'), -1.6); put('box', T(0, 1.35, -1.52) @ S(1.42, 2.7, .06), WHITE); put('box', T(0, 1.32, -1.49) @ S(1.24, 2.5, .04), rgb('CDEBFA'), .7); D_ = T(-.62, 1.32, -1.44) @ RY(k * 1.9) @ T(.62, 0, 0) @ RZ(.04 * math.sin(t * 30) * (k > .5)); put('soft', D_ @ S(1.22, 2.46, .07), rgb('8A5A34')); board(D_ @ T(0, .45, .045), 'STAFF', .62, .20); put('ball', D_ @ T(.48, -.1, .07) @ S(.05), GOLD)
    if k > .02: you(T(.05, 0, -1.0 + .5 * k), t, eye=1.3, brow=1.0, mouth='yell', feet=((.12, 0, -.1), (-.10, .85 - .5 * ramp(u, .5, .8), .60 - .3 * ramp(u, .5, .8))), lean=-.18, hands=((.50, 1.25, .0), (-.50, 1.25, .0)), breath=False)
    return shot((.05, 1.45, 3.1), (.05, 1.18, -.8), 40, t, MORN, .02 * math.exp(-max(0, u - .22) * 6) * (u > .22), hh=.05)
def s_late(t, u, d): room(rgb('93A6B4'), rgb('5F6B7C'), -1.6); put('box', T(0, 1.32, -1.49) @ S(1.24, 2.5, .04), rgb('CDEBFA'), .7); H_ = you(T(0, 0, -.3), t, eye=1.28, brow=1.0, by=8, mouth=say(t), sweat=True, hands=((.50, 1.55, .15), (-.50, 1.55, .15)), breath=False); return shot((0, 1.60, punch(u, 2.2, 1.55)), (0, 1.40, -.3), 37, t, MORN, .012, hh=.04)
def s_sat(t, u, d):
    """One man, one mop, one mouse."""
    office(); g = L['sat'].t0 - (t - u); M = T(.30, 0, -.55) @ RY(-.12); H_ = person(M, 1.0, **{**MOP, **dict(eye=.62 if u < g + .4 else 0 if u < g + .48 else .62, brow=.1, mouth='flat', hands=((.10, 1.06, .32), (.02, .82, .34)), breath=False)}); put('cyl', M @ along((.10, 1.40, .30), (-.02, .06, .52), .020), WOOD); [put('cyl', M @ along((-.02, .12, .52), (-.02 + .13 * math.cos(a), .01, .52 + .13 * math.sin(a)), .020), rgb('E8E4D8')) for a in np.arange(9) * .7]; put('taper', T(-.42, .17, -.35) @ RX(math.pi) @ S(.20, .34, .20), rgb('FFC533')); B = T(-.42, 2.05, -1.0) @ RZ(.03); put('soft', B @ S(.80, .80, .05), WHITE); K.pic('cal', lambda c: (c.set_source_rgb(*WHITE), c.paint(), c.set_source_rgb(*RED), c.rectangle(0, 0, 512, 120), c.fill(), ctext(c, 'TODAY', 256, 92, 90, WHITE), ctext(c, 'SAT', 256, 400, 250, INK)), B @ T(0, 0, .03) @ S(.76, .76, 1), 512, 512, .3) if u >= g + .1 else (put('soft', B @ T(0, 0, .01) @ S(.76, .76, .04), rgb('E8E4D8')))
    return shot((0, 1.55, 3.4 - .06 * u), (0, 1.28, -.6), 38, t, DARKO, hh=.04)
def s_home(t, u, d):
    """Slowly this time."""
    street(); you(T(.0, 0, -.6 + .2 * u) , t, eye=.42, brow=.5, mouth='sad', lean=.16, nod=.12, feet=FEET(t * 5.5, .16, .05), hands=((.27, .66, .10), (-.27, .66, .10))); [put('ball', T(-.9 + .05 * i, .08, .8) @ S(.0), WHITE) for i in range(0)]; return shot((0, 1.5, 3.3), (0, 1.05, -.6), 38, t, dict(DUSK, fogd=0), hh=.12)
def clockbed(t, u, talk_=False, **k):
    bedroom('8A6FA8', '4F6FD8', .3, 'F0A070'); put('soft', T(0, .92, -1.36) @ S(1.4, .42, .34), WHITE); q = .02 * math.sin(t * 2.4); clock(T(0, .62 + q, -1.02) @ S(1.25), t, **{**dict(mask=True, mouth='smile', lh=(.40, .36, .16), rh=(-.40, .36, .16)), **k}); put('soft', T(0, .66 + q, -.35) @ S(1.80, .52, 1.05), rgb('4F6FD8')); put('soft', T(0, .86 + q, -.70) @ S(1.82, .15, .30), WHITE)
def s_bed(t, u, d):
    """In his bed, under his blanket, on his side."""
    clockbed(t, u); zz(.35, 1.55, -.6, u); return shot((.05, 1.78, 3.1 - .25 * u), (-.05, 1.12, -.6), 38, t, DUSK, hh=.08)
def s_again(t, u, d):
    """His own words. Then a hand comes down."""
    a = L['again'].t1 - (t - u) + .10
    if u < a: clockbed(t, u, mouth='open' if says('again', t) else 'smile'); zz(.42, 1.72, -.6, u) if u > a - .1 else None; return shot((0, 1.56, punch(u, 1.9, 1.35, .2)), (0, 1.06, -1.0), 37, t, DUSK, hh=.04)
    v = u - a
    if v < .62: rays('6A3A9A', 'A06AD0', t); you(T(0, 0, -.2), 1.0, eye=.45 + .1 * (v > .3), brow=-1.0, mouth='flat', look_=(0, .6), breath=False, hands=((.30, .8, .1), (-.40, lerp(1.0, 1.75, ease(v / .5)), .22))); return shot((0, 1.60, 1.75 - .3 * v), (0, 1.40, -.2), 37, t, RAY, hh=.03)
    if v < .82: k = ramp(v, .62, .76); clockbed(1.0, u, mouth='flat'); put('ball', T(0, lerp(2.4, 1.72, k), -.95) @ S(.20, .10, .22), SKIN); put('cyl', along((0, lerp(2.4, 1.72, k), -.95), (.35, lerp(3.4, 2.7, k), .1), .11), ROBE); return shot((0, 1.62, 1.9), (0, 1.36, -1.0), 38, t, DUSK, .02 * (k >= 1), hh=.02)
    q = v - .82; clockbed(t, u, mask=False, eye=.85, brow=-1.0, mouth='yell', ringing=1, lh=(lerp(.36, .02, min(1, q / .16)), .42, lerp(.3, 1.55, min(1, q / .16) ** 1.5)), rh=(-.42, .6, .2), sp=0, gs=1.35); pow_(T(0, 1.53, 1.02), .40 * back(ramp(q, .16, .28))) if q > .16 else None; return shot((0, 1.52, 1.9), (0, 1.26, -1.0), 38, t, RINGL, .03 * math.exp(-max(0, q - .16) * 6), hh=.02)
WIDE.update(s_hit=1.27, s_norm=1.1, s_go=1.0, s_ref=1.36, s_c0=1.32, s_warm=1.1, s_want=1.27, s_blan=1.28, s_call=1.12, s_plug=1.2, s_sleep=1.1, s_wake=1.15, s_sat=1.08, s_bed=1.12, s_free=1.05)
o = lambda k: L[k].t0 - .04
run('gg41', [(0, s_hit), (o('mouth'), s_face), (o('up'), s_norm), (w('up', 'but') - .05, s_go), (o('five'), s_five), (o('ref'), s_ref), (o('count'), s_c0), (w('count', 'one') - .04, cnt(1)), (w('count', 'two') - .04, cnt(2)), (w('count', 'three') - .04, cnt(3)), (o('warm'), s_warm), (o('free'), s_free), (o('want'), s_want), (o('me'), s_me), (o('dirty'), s_dirty), (w('dirty', 'takes') - .16, s_blan), (w('dirty', 'calls') - .06, s_call), (o('mom'), s_mom), (o('plug'), s_plug), (w('plug', 'sleep') - .22, s_sleep), (w('plug', 'wake') - .12, s_wake), (w('plug', 'feel') - .14, s_amaz), (L['plug'].t1 + .06, s_shit), (o('run'), s_run), (w('run', 'kick') - .30, s_kick), (o('late'), s_late), (L['late'].t1 + .10, s_sat), (o('bed'), s_home), (w('bed', "clock's") - .20, s_bed), (o('again'), s_again)], TOTAL)
if __name__ == '__main__': main('gg41')
