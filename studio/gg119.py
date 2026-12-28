"""GG119, "The Door", total chaos as a sports broadcast. python3 gg119.py sheet | shot out.jpg s_who .1,.5 | names"""
import gg_base as GB
from gg_folk import *
from gg_base import *
PLAN = [('hold', .04, .10), ('who', .0, .16), ('far', .0, .22), ('dumb', .0, .22), ('jog', .0, .18), ('hate', .0, .24), ('arm', .0, .16), ('thank', .0, .34), ('ten', .0, .34), ('evil', .10, .75), ('back', .0, .20), ('auto', .75, .50), ('well', .20, .30), ('still', .10, 1.0)]
L, TOTAL = timeline('gg119', PLAN, 0); TOTAL = round(TOTAL * 30) / 30; hold, who, far, dumb, jog, hate, arm, thank, ten, evil, back_, auto, well, still = [L[k] for k, _, _ in PLAN]
CH += caption_chunks(L); HOT |= {'DOOR!', 'F*CKING', 'WOMAN!', 'YARDS!', 'LITTLE', 'JOG!', 'JOG,', 'COW', 'BAND!', 'CANOE!', 'WALLET.', 'STADIUM', 'THANK', 'FEET!', 'AUTOMATIC'}
TN = [0.0]; TONE = dict(dale=rgb('8CC4FF'), woman=rgb('FF9AC0'))
class Voice(dict):
    def get(s, w, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); return TONE.get(o.who, d) if o else d
GB.COL = Voice()
WIDE.update(s_hold=1.12, s_booth=1.30, s_well=1.30, s_empty=1.2, s_cow=1.25, s_band=1.30, s_canoe=1.2, s_right=1.2, s_wait=1.2, s_up=1.3, s_still=1.12, s_evil=1.30, s_sign=1.18, s_silent=1.2, s_arm=1.1, s_thank=1.25)
STAD = dict(sun=(.40, .75, .85), fogd=.004); INN = dict(sun=(-.35, .6, -.7), sunc=(.60, .55, .46), ambs=(.72, .70, .68), ambg=(.60, .56, .52), fogd=.004); BURST = dict(sun=(.30, .70, .85), sunc=(.42, .36, .30), ambs=(.74, .68, .66), ambg=(.58, .50, .48), fogd=0); BOX = dict(sun=(.2, .6, .9), sunc=(.45, .40, .34), ambs=(.70, .68, .70), ambg=(.50, .46, .46), fogd=0)
SHE = dict(skin='E3A67A', hair='4A2A1E', top='7A4FC0', legs='3A4160', style='long'); FIELD = rgb('58B848')
def rays(z=-1.6, c1='FF5A3C', c2='FFC533', t=0.0, y=1.5): put('box', T(0, y, z - .1) @ S(14, 14, .05), rgb(c1), .8); [put('cone', T(0, y, z) @ RZ(a + t * .8) @ T(0, 3.1, 0) @ RX(math.pi) @ S(.85, 6.2, .02), rgb(c2), .8) for a in np.arange(12) * math.pi / 6]
def yell(t, r=15): return 'yell' if math.sin(t * r) > -.45 else 'open'
def shot(eye, to, fov, t, light, a=0.0, **k): x, y = a * math.sin(t * 71), a * math.sin(t * 93 + 1); return cam((eye[0] + x, eye[1] + y, eye[2]), (to[0] + x * .4, to[1] + y * .4, to[2]), fov, t, light, **k)
def confetti(u, n=60, y=3.2, w=1.6, z0=-.6, z1=1.8): r = np.random.default_rng(5); [put('box', T(a, y - ((u * .7 + b) % 1) * y, c) @ RX(u * 6 + a) @ RZ(b * 9) @ S(.05, .075, .004), q) for a, b, c, q in zip(r.uniform(-w, w, n), r.uniform(0, 1, n), r.uniform(z0, z1, n), [RED, GOLD, rgb('4F9BE8'), WHITE, rgb('F08AC0')] * n)]
# ---------- the place ----------
def field(t, rate=5.0, back=True, front=False):
    lawn(FIELD, 200); [put('box', T(0, .006, 3 + 4 * i) @ S(40, .012, .12), WHITE) for i in range(20)]; [put('box', T(0, .003, 5 + 8 * i) @ S(40, .010, 4), mix(FIELD, WHITE, .10)) for i in range(10)]; [put('box', T(s * 6, .008, 40) @ S(.14, .012, 90), WHITE) for s in (1, -1)]
    if back: stand(T(0, 0, -7), t, rate=rate)
    if front: front == 'side' or stand(T(0, 0, 88) @ RY(math.pi), t, 60, 18, rate=rate); [stand(T(s * 15, 0, 40) @ RY(-s * math.pi / 2), t, 90, 13, rate=rate, seed=5) for s in (1, -1)]
def band_(c): c.set_source_rgb(*rgb('2F6FC0')); c.paint(); ctext(c, 'AUTOMATIC DOOR', 400, 96, 88, WHITE)
def shopname(c): c.set_source_rgb(*rgb('D8362F')); c.paint(); ctext(c, 'SHOP', 300, 118, 122, WHITE)
HAND = (.60, 1.12, .92)
def leaf(a=1.62, sh=0.0):
    M = T(.56, 0, .06) @ RY(math.pi + a + sh); f = rgb('C4CCDA'); [put('box', M @ T(x, 1.05, 0) @ S(.07, 2.06, .05), f) for x in (.035, .965)]; [put('box', M @ T(.5, y, 0) @ S(1.0, h, .05), f) for y, h in ((.08, .16), (2.03, .09), (1.05, .06))]; K.pic('glass', lambda c: (c.set_source_rgba(.75, .92, 1, .34), c.paint(), c.set_source_rgba(1, 1, 1, .5), c.move_to(20, 180), c.line_to(100, 20), c.line_to(130, 20), c.line_to(50, 180), c.fill()), M @ T(.5, 1.05, 0) @ S(.88, 1.86, 1), 200, 400, .3); put('cyl', M @ along((.88, .85, .06), (.88, 1.35, .06), .022), INK)
def shop(sh=0.0, front=True):
    """The front of a shop with nothing around it. The doorway is 1.10 wide, the sign hangs above it."""
    w = rgb('F3E3CC'); [put('box', T(s * 1.36, 1.30, -.10) @ S(1.6, 2.6, .24), w) for s in (1, -1)]; put('box', T(0, 2.92, -.10) @ S(4.32, 1.46, .24), w); [put('box', T(s * .59, 1.10, .04) @ S(.08, 2.2, .10), METAL) for s in (1, -1)]; put('box', T(0, 2.22, .04) @ S(1.26, .08, .10), METAL)
    if front: put('soft', T(0, 2.44, .06) @ S(1.42, .30, .08), INK); K.pic('auto', band_, T(0, 2.44, .108) @ S(1.36, .245, 1), 800, 140, .35); put('soft', T(0, 3.02, .08) @ S(1.9, .56, .10), INK); K.pic('shopn', shopname, T(0, 3.02, .138) @ S(1.80, .48, 1), 600, 160, .3); [put('box', T(-1.28, 1.35, .04) @ S(1.02, 1.3, .05), mix(rgb('8FD0F0'), WHITE, .2)) for _ in (0,)]; [put('box', T(.62 * i, 2.70, .30) @ RX(.9) @ S(.30, .03, .55), RED if i % 2 else WHITE) for i in ()]
    leaf(sh=sh)
def G(t, ry=0.0, P=(1.0, 0, .95), sh=0.0, free=(.30, .80, .08), **k):
    """Greg, one hand on the door."""
    M = T(*P) @ RY(ry); q = np.linalg.inv(M) @ np.array([HAND[0], HAND[1] + sh, HAND[2], 1]); h = tuple(q[:3]); hs = (h, (-free[0], free[1], free[2])) if h[0] > 0 else (free, h); return you(M, t, hands=hs, **k)
def inside():
    [put('box', T(s * 1.95, 1.4, -2.0) @ S(.3, 3.4, 4.2), rgb('E8D6B8')) for s in (1, -1)]; put('box', T(0, .004, -2) @ S(4, .02, 4), rgb('B9794A')); put('box', T(0, 2.95, -.0) @ S(4.4, 1.4, .30), rgb('E8D6B8'))
    for s in (1,): [put('soft', T(s * 1.62, .5 + .5 * j, -1.2) @ S(.36, .05, 1.8), WOOD) for j in range(4)]; [put('cyl', T(s * 1.60, .64 + .5 * j, -1.95 + .30 * i) @ S(.09, .24, .09), (RED, GOLD, rgb('4F9BE8'), rgb('4DB356'))[(i + j) % 4]) for j in range(4) for i in range(6)]
# ---------- the people on the microphone ----------
def desk(): put('soft', T(0, .72, .55) @ S(2.2, .08, .60), WOOD); put('soft', T(0, .38, .80) @ S(2.2, .72, .08), NAVY); K.pic('dtv', lambda c: (ctext(c, 'DOOR', 260, 150, 150, GOLD), ctext(c, 'LIVE', 260, 270, 96, WHITE)), T(0, .40, .845) @ S(.80, .48, 1), 520, 310, .4)
def mic(x): put('cyl', T(x, .82, .72) @ S(.06, .03, .06), INK); put('cyl', T(x, .92, .70) @ S(.012, .22, .012), METAL); put('ball2', T(x, 1.05, .68) @ S(.05, .07, .05), INK)
def booth(t, r={}, d={}, rate=5.0):
    put('box', T(0, 1.4, -2.0) @ S(9, 6, .1), rgb('27335C')); put('box', T(0, 2.95, -1.2) @ S(9, .30, .1), INK); K.pic(('cb', int(t * rate) % 2 if rate else 2), crowdpic(int(t * rate) % 2 if rate else 2, 16, 5, 7), T(0, 1.55, -1.90) @ S(4.6, 2.4, 1), 1024, 500, .8); headset(person(T(-.36, 0, 0) @ RY(.12), t, **{**RICK, **dict(hands=((.20, .84, .42), (-.24, .84, .42))), **r})); headset(person(T(.40, 0, -.06) @ RY(-.12), t + 1, **{**DALE, **dict(hands=((.24, .84, .42), (-.20, .84, .42))), **d})); desk(); mic(-.36); mic(.38)
# ---------- shots ----------
def s_hold(t, u, d): field(t); shop(); G(t, mouth='grin', brow=.4, by=8, eye=1.05, tilt=.06, look_=(-.3, 0), free=(.24, 1.0, .20)); return shot((.25, 1.60, 7.1 - .7 * ease(u / d)), (.42, 1.56, .3), 34, t, STAD, .006, hh=.3)
def s_booth(t, u, d): j = .10 * abs(math.sin(t * 13)); booth(t, dict(mouth=yell(t), brow=-.3, by=12, eye=1.2, hands=((.34, 1.62 + j, .10), (-.34, 1.62 - j, .10))), dict(mouth='open', brow=.6, by=10, eye=1.15, look_=(-.7, 0))); return shot((0, 1.45, 3.5 - .3 * u), (0, 1.32, 0), 34, t, BOX, .022, hh=.3)
def s_dale(t, u, d): rays(c1='234C9A', c2='4F8FE0', t=t); headset(person(T(0, 0, -.25), t, **{**DALE, **dict(hands=((.40, 1.10, .20), (-.40, 1.10, .20)), mouth=yell(t), brow=-.5, eye=1.1)})); return shot((0, 1.60, 1.9 - .25 * u), (0, 1.48, -.2), 34, t, BURST, .012, hh=0)
def s_empty(t, u, d): field(t, 0, False, True); you(T(.34, 0, -.5), t, hands=((.42, 1.15, .05), (-.28, .85, .1))); put('rock', T(-1.6 + 1.5 * u, .30 + .14 * abs(math.sin(u * 6)), 3.4) @ RZ(-u * 7) @ S(.26), rgb('B98F55')); return shot((-.10, 1.95, -3.2), (-.12, 1.25, 6), 36, t, dict(STAD, sun=(.4, .8, -.5)), hh=.6)
def s_far(t, u, d):
    """Hard zoom on somebody very small."""
    field(t, 0, False, 'side'); a = far.at(4) - (t - u); k = out(ramp(u, a - .04, a + .16)); k2 = out(ramp(u, a + .62, a + .80)); person(T(0, 0, 60) @ RY(math.pi), t, **{**SHE, **dict(feet=FEET(t * 6, .16, .06), hands=((.26, .80, .12), (-.26, .80, .02)))}); bag(T(-.30, .60, 60.0)); f = 26 * (1 - k) + 4.6 * k; f = f * (1 - k2) + 3.0 * k2
    sign(T(-.72, 0, 60.3) @ RY(math.pi), 'y200', ['200', 'YARDS'], w=.80, h=.66, post=1.35); return shot((0, 1.7, 0), (lerp(.0, -.30, k), lerp(1.3, 1.02, k), 60), f, t, dict(STAD, sun=(.4, .8, -.6), fogd=.0025, mid=(0, 1, 60)), .010 * (1 - k), hh=.15)
def bag(M): put('soft', M @ S(.26, .30, .12), RED); ring(M @ T(0, .20, 0), .09, .018, RED, 8)
def s_dumb(t, u, d): rays(c1='234C9A', c2='4F8FE0', t=t); k = back(ramp(t, dumb.at(4) - .1, dumb.at(4) + .1)); headset(person(T(0, 0, -.25), t, **{**DALE, **dict(hands=((.27, 1.52 + .1 * k, .16), (-.27, 1.52 + .1 * k, .16)), mouth=yell(t), brow=.7, by=14, eye=1.25)})); return shot((0, 1.60, 1.95 - .45 * k), (0, 1.50, -.2), 34, t, BURST, .020, hh=0)
def s_sees(t, u, d): field(t, 0, False, True); person(T(0, 0, 3), 1.0, **{**SHE, **dict(mouth='flat' if u < .25 else 'grit', brow=0 if u < .25 else .8, by=0 if u < .25 else 14, eye=.8 if u < .25 else 1.28)}); return shot((0, 1.62, 4.75 - .35 * back(ramp(u, .22, .36))), (0, 1.54, 3), 34, t, dict(STAD, sun=(.4, .7, .8)), hh=.1)
def jogger(M, t, r=9.5, **k): b = .035 * abs(math.sin(t * r)); q = math.sin(t * r); person(M @ T(0, b, 0), t, **{**SHE, **dict(feet=FEET(t * r, .15, .10), hands=((.24, 1.02 + .05 * q, .24), (-.24, 1.02 - .05 * q, .24)), lean=.10, mouth='grit', brow=.5, eye=1.0), **k}); bag(M @ T(.30, .82 + b + .03 * math.sin(t * r * 2), .26) @ RZ(.25 * q))
def s_jog(t, u, d): field(t * 1, 5, True); jogger(T(0, 0, 2.2 + .5 * u), t, tilt=.10 * math.sin(t * 9.5)); return shot((0, 1.0, 6.2), (0, 1.12, 2.4), 34, t, STAD, .006, hh=.4)
def scribbles(k):
    def d(c):
        c.set_source_rgb(*rgb('FFE93B')); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); n = int(60 * min(1, k * 1.6)); [c.line_to(300 + (170 + 6 * math.sin(i)) * math.cos(-1.4 + i * .112), 190 + (165 + 5 * math.sin(i * 1.7)) * math.sin(-1.4 + i * .112)) for i in range(n)]; c.stroke()
        if k > .6: c.move_to(560, 470); c.line_to(440, 330); c.stroke(); c.move_to(440, 330); c.line_to(500, 335); c.move_to(440, 330); c.line_to(452, 390); c.stroke(); ctext(c, 'NOT HAPPY', 390, 590, 112, rgb('FFE93B'), stroke=18)
    return d
def s_replay(t, u, d): field(t, 0, False, True); q = u * .35 + 1; M = T(0, 0, 8) @ RY(-.55); jogger(M, q * 1.0 + .2, 9.5, mouth='grit', brow=.6); k = round(ramp(u, .15, .95) * 12) / 12; k > 0 and K.pic(('scr', k), scribbles(k), T(.03, 1.41, 9.0) @ S(.70, .571, 1), 760, 620, 1.0); return shot((0, 1.35, 11.4 - .15 * u), (0, 1.12, 8), 34, t, dict(STAD, sun=(.4, .7, .8)), hh=.1)
def s_hates(t, u, d): rays(c1='7A1F4A', c2='D0407A', t=t); person(T(0, .02 * abs(math.sin(t * 10)), -.25), t, **{**SHE, **dict(mouth='grit', brow=-.9, eye=.72, nod=-.02)}); return shot((0, 1.60, 1.7 - .25 * ease(u / d)), (0, 1.54, -.2), 34, t, BURST, .010, hh=0)
def s_arm(t, u, d): s = .025 * math.sin(t * 60); field(t); shop(sh=s * .6); G(t, sh=s, mouth='grit', brow=.9, by=6, eye=1.2, sweat=True, look_=(-.8, -.2), tilt=.06 * math.sin(t * 40)); return shot((.55, 1.48, 3.75 - .15 * u), (.86, 1.40, .9), 34, t, STAD, .008, hh=.2)
def s_cow(t, u, d): field(t, 5, False, True); inside(); shop(front=False); G(t, ry=math.pi + .15, P=(.60, 0, .42), mouth='smile', brow=.6, eye=1.1, look_=(.5, .3)); cow(T(-.14, 0, -.05 - 1.0 * u) @ RY(math.pi) @ S(.84), t, walk=t * 8, mouth=.5 + .5 * math.sin(t * 9)); return shot((-.15, 1.45, -4.3), (.10, 1.12, 0), 34, t, INN, hh=.4)
def s_band(t, u, d): field(t, 5, False, True); inside(); shop(front=False); G(t, ry=math.pi + .15, P=(.60, 0, .42), mouth='wobble', brow=.9, eye=1.15, sweat=True, look_=(.5, .3)); z = -.55 - .9 * u; [bandman(T(x - .12, 0, z + dz) @ RY(math.pi) @ S(.92), t + .2 * i, kd, sk) for i, (x, dz, kd, sk) in enumerate(((-.30, 0, 'drum', 'F0B48A'), (.32, .30, 'tuba', '8A5638'), (-.12, 1.15, 'trumpet', 'E3A67A')))]; return shot((0, 1.5, -4.3), (.05, 1.25, 0), 34, t, INN, .008, hh=.4)
def s_canoe(t, u, d):
    """He carries it across. It does not fit."""
    field(t); k = min(1, u / .28); b = abs(math.sin(u * 14)) if k >= 1 else 0; z = 1.25 - .72 * k + .10 * b; shop(sh=.03 * b); person(T(-.02, 0, z + .05) @ RY(math.pi), t, **{**CROWD[7], **dict(hands=((.34, 1.74, .0), (-.34, 1.74, .0)), feet=FEET(t * 12, .16, .08))}); canoe(T(-.02, 1.95, z - .02) @ RZ(.03 * math.sin(u * 14))); G(t, P=(1.0, 0, 1.15), mouth='grit', brow=.9, eye=1.25, sweat=True, look_=(-.7, .4), tilt=-.12); return shot((.20, 1.6, 7.2), (.36, 1.52, .3), 34, t, STAD, .03 * b, hh=.3)
def jumbo(n, key='j'): put('soft', T(0, 3.2, -3) @ S(3.3, 2.0, .2), INK); K.pic((key, n), lambda c: (c.set_source_rgb(*rgb('10131F')), c.paint(), ctext(c, 'THANK YOUS', 400, 130, 122, WHITE), ctext(c, str(n), 400, 400, 280, rgb('FF4A3A'))), T(0, 3.2, -2.88) @ S(3.1, 1.8, 1), 800, 465, 1.0); [put('box', T(s * 1.2, 1.1, -3.05) @ S(.14, 2.3, .14), METAL) for s in (1, -1)]
def s_thank(t, u, d): field(t, 5); jumbo(0); k = ramp(t, thank.at(4) - .1, thank.at(4) + .3); G(t, P=(0, 0, .6), mouth='sad' if k > .3 else 'wobble', brow=1.1, by=6, eye=.9 if k > .3 else 1.1, sweat=True, nod=.18 * k, look_=(0, -.5 * k)) if 0 else you(T(.10, 0, .2), t, hands=((.28, .80, .08), (-.52, 1.12, .10 + .02 * math.sin(t * 50))), mouth='sad', brow=1.1, by=6, eye=.95, sweat=True, look_=(.0, -.4), nod=.10 * k); M = T(-.46, 0, .28); [put('box', M @ T(0, 1.05, z) @ S(.05, 2.06, .06), METAL) for z in (-.02,)]; return shot((0, 1.75, 5.4 - .4 * u), (0, 2.0, 0), 38, t, STAD, .008, hh=.3)
def s_ten(t, u, d): field(t, 5, False, True); z = lerp(9.5, 2.6, ease(u / d) * .5 + u / d * .5); jogger(T(0, 0, z) @ RY(math.pi), t * 1.35, mouth='yell', brow=.7, eye=1.2, look_=(0, 0)); return shot((0, .75, 0), (0, 1.12, 6), 40, t, dict(STAD, sun=(.4, .8, -.6)), .020, hh=.3)
def pair(t, x=-.55, z=1.35, ry=.5, greg={}, she={}, sh=0.0, rate=5.0): field(t, rate); shop(sh=sh * .6); G(t, sh=sh, ry=-.35, **greg); return person(T(x, 0, z) @ RY(ry), t, **{**SHE, **she})
def s_right(t, u, d): pair(t, x=lerp(-1.05, -.55, out(u / .3)), greg=dict(mouth='grin', brow=.9, by=8, eye=1.15, sweat=True, look_=(-.7, 0)), she=dict(hands=((.24, 1.0, .24), (-.24, 1.0, .24)), feet=FEET(t * 12, .15, .1), mouth='open', brow=.3, eye=1.1), sh=.015 * math.sin(t * 50)); return shot((.15, 1.55, 6.6 - .4 * u), (.24, 1.45, .8), 34, t, STAD, .010, hh=.2)
def s_wait(t, u, d):
    """She stops with one foot in the air, feels her pockets, and turns around."""
    a = ten.at(8) - (t - u); k = ease(ramp(u, a - .02, a + .30)); w = math.sin(t * 22) * .05 * (u < a); pair(t, x=-.55 - .55 * ramp(u, a + .2, a + 1.0), z=1.35 + 1.0 * ramp(u, a + .25, a + 1.0), ry=lerp(.5, -.9, k), greg=dict(mouth='grin' if u < a + .2 else 'wobble', brow=1.0, by=8, eye=1.15 if u < a + .2 else 1.28, sweat=True, look_=(-.7, 0)), she=dict(hands=((.20, .84 + w, .16), (-.20, .84 - w, .16)), brow=.6, eye=1.1, mouth='flat', feet=FEET(t * 9, .16, .08) if u > a + .2 else ((.11, 0, 0), (-.11, 0, 0))), rate=0 if u < a else 0); return shot((.15, 1.55, 6.4), (.20, 1.45, .8), 34, t, STAD, hh=.2)
def s_evil(t, u, d): booth(t, dict(mouth='open', brow=1.0, by=12, eye=1.25, hands=((.24, 1.56, .10), (-.24, 1.56, .10))), dict(mouth='open' if evil.t0 < t < evil.t1 and math.sin(t * 22) > -.1 else 'flat', brow=.3, by=4, eye=.72, nod=.05, yaw=.12 * math.sin(t * 6)), 0); return cam((0, 1.42, 3.2 - .25 * ease(u / d)), (0, 1.32, 0), 34, t, BOX, hh=.2)
def s_die(t, u, d): s = .03 * math.sin(t * 70); field(t, 0); shop(sh=s * .6); G(1.0, sh=s, mouth='wobble', brow=1.2, by=6, eye=1.25, sweat=True, tear=True, look_=(0, 0)); return shot((.85, 1.55, 3.3 - .5 * ease(u / d)), (.98, 1.50, .95), 34, t, STAD, .006, hh=.1)
def mini(M, col, sk, t, i): j = .28 * abs(math.sin(t * 9 + i * 1.7)); M = M @ T(0, j, 0); put('bell', M @ T(0, .42, 0) @ S(.20, .64, .16), col); put('ball', M @ T(0, .92, 0) @ S(.17, .19, .17), sk); put('rock', M @ T(0, 1.02, -.04) @ S(.17, .13, .17), rgb(('3A2A22', 'D9B45A', '7A3B22')[i % 3])); [put('ball', M @ T(s * .065, .95, .15) @ S(.030, .035, .02), INK) for s in (1, -1)]; put('ball', M @ T(0, .84, .155) @ S(.045, .055, .02), rgb('7A1F2B')); [put('cyl', M @ along((s * .17, .62, 0), (s * .28, 1.08, .06), .05), col) for s in (1, -1)]
def s_up(t, u, d):
    put('box', T(0, 3, -4.2) @ S(14, 9, .1), rgb('4A5470')); C_ = [rgb(x) for x in ('EE5A4A', 'FFC533', '4F9BE8', 'FBF7EE', '4DB356', 'F08AC0', 'F08A3C')]; K_ = [rgb(x) for x in ('F2B98C', '8A5638', 'E3A67A', 'F4C6A0', '6E4530')]
    for j in range(6): put('box', T(0, .25 + .55 * j, -.62 * j - .1) @ S(12, .5, .62), rgb('6A7490')); [mini(T(-1.65 + .55 * i + .27 * (j % 2), .5 + .55 * j, -.62 * j), C_[(i * 3 + j) % 7], K_[(i + 2 * j) % 5], t, i * 3 + j) for i in range(7)]
    [foamfinger(T(x, y + .25 * abs(math.sin(t * 9 + x)), z) @ RZ(.3 * math.sin(t * 8 + x)) @ S(1.1), c) for x, y, z, c in ((-.75, 2.3, .1, RED), (.80, 3.2, -.7, GOLD))]; confetti(u, 40, 4.6, 1.9, -1, 1.2); return shot((0, 2.6, 6.0 - .4 * u), (0, 2.25, -1), 36, t, dict(BURST, sun=(.3, .8, .9)), .025, hh=.3)
def s_want(t, u, d): field(t); shop(); H_ = G(1.0, mouth='smile', brow=1.2, by=10, eye=1.1, sweat=True, look_=(-.5, .1)); shine(H_); return shot((.85, 1.55, 3.25 - .4 * ease(u / d)), (.98, 1.50, .95), 34, t, STAD, hh=.1)
def s_silent(t, u, d): pair(1.0, greg=dict(mouth='smile', brow=1.2, by=10, eye=1.15, sweat=True, look_=(-.7, 0)), she=dict(mouth='flat', eye=.8, look_=(.4, 0)), rate=0); return cam((.15, 1.62, 6.4 - .2 * u), (.24, 1.58, .8), 34, t, STAD, hh=0)
def s_says(t, u, d): field(t, 0); shop(); w = any(a <= t <= b for _, a, b in auto.words) and math.sin(t * 22) > -.2; person(T(-.25, 0, 1.2) @ RY(.25), t, **{**SHE, **dict(mouth='open' if w else 'flat', eye=.62, brow=-.1, look_=(.5, 0), yaw=.1)}); return cam((0, 1.62, 3.15 - .2 * u), (-.16, 1.52, 1.2), 34, t, STAD, hh=0)
def s_sign(t, u, d): field(t, 0); shop(); G(1.0, ry=math.pi + .25, P=(.98, 0, 1.15), mouth='flat', nod=-.35, eye=1.1); k = back(ramp(u, 0, .16)); return shot((.0, 1.95, 6.2 - 1.75 * k), (lerp(.35, 0, k), 2.06, 0), 34, t, STAD, .02 * (u < .25), hh=0)
def s_well(t, u, d): w = well.t0 < t < well.t1 and math.sin(t * 20) > -.2; booth(1.0, dict(mouth='flat', brow=.2, eye=.9, by=0), dict(mouth='open' if w else 'flat', brow=.2, eye=.8), 0); return cam((0, 1.42, 3.2), (0, 1.32, 0), 34, t, BOX, hh=0)
def s_rick(t, u, d): put('box', T(0, 1.4, -2.0) @ S(9, 6, .1), rgb('27335C')); K.pic(('cb', 2), crowdpic(2, 16, 5, 7), T(0, 1.55, -1.90) @ S(4.6, 2.4, 1), 1024, 500, .8); w = still.t0 < t < still.at(1) - .2; headset(person(T(0, 0, -.1), 1.0, **{**RICK, **dict(hands=((.20, .84, .42), (-.24, 1.45, .28)), mouth='open' if w else 'flat', brow=.5, by=12, eye=1.2, look_=(-.8, 0) if w else (.2, -.2))})); desk(); return cam((0, 1.55, 2.3 - .15 * u), (0, 1.45, 0), 34, t, BOX, hh=0)
def s_still(t, u, d): field(t, 7); shop(); j = 0; G(t, mouth='grin', brow=.4, by=8, eye=1.05, tilt=.06, look_=(-.3, 0), free=(.24, 1.0, .20)); confetti(u + .4, 70, 4.2, 2.0, .2, 2.4); return shot((.25, 1.60, 7.6 - 1.2 * ease(u / d)), (.42, 1.56, .3), 34, t, STAD, .022 * (u < 1.4), hh=.3)
SHOTS_ = [(0, s_hold), (hold.at(4) - .06, s_booth), (who.t0 - .05, s_dale), (who.at(3) - .08, s_empty), (far.t0 - .05, s_far), (dumb.t0 - .06, s_dumb), (jog.t0 - .05, s_sees), (jog.at(3) - .06, s_jog), (hate.t0 - .05, s_replay), (hate.at(6) - .06, s_hates), (arm.t0 - .05, s_arm), (arm.at(4) - .10, s_cow), (arm.at(8) - .10, s_band), (arm.at(11) - .10, s_canoe), (thank.t0 - .05, s_thank), (ten.t0 - .06, s_ten), (ten.at(4) - .06, s_right), (ten.at(7) - .04, s_wait), (evil.t0 - .10, s_evil), (evil.t1 + .02, s_die), (back_.t0 - .05, s_right), (back_.at(2) - .06, s_up), (back_.at(7) - .06, s_want), (back_.t1 + .12, s_silent), (auto.t0 - .06, s_says), (auto.at(3) + .42, s_sign), (well.t0 - .16, s_well), (still.t0 - .12, s_rick), (still.at(1) - .06, s_still)]
# ---------- the score at the top of the screen ----------
def yards(t):
    if t < far.at(6): return '???'
    P = [(far.at(6), 200), (jog.at(3), 200), (arm.t0, 120), (ten.t0 - .05, 11), (ten.at(2), 4), (ten.at(4), 1), (ten.at(8), 1), (evil.t0, 60), (evil.t1 + .2, 200), (back_.t0, 1), (99, 0)]; i = max(j for j in range(len(P)) if P[j][0] <= t); a, b = P[i], P[min(i + 1, len(P) - 1)]; v = b[1] if i == len(P) - 1 else lerp(a[1], b[1], ramp(t, a[0], b[0])); return str(1 if t > back_.t0 else int(round(v)))
HUD = {}
def hud(y, n, s):
    if (y, n, s) in HUD: return HUD[y, n, s]
    w, h = 940, 150; q = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(q); c.set_source_rgb(*INK); c.rectangle(0, 0, w, h); c.fill(); c.set_source_rgb(*RED); c.rectangle(8, 8, 300, h - 16); c.fill(); c.set_source_rgb(*NAVY); c.rectangle(316, 8, 280, h - 16); c.fill(); c.set_source_rgb(*rgb('10131F')); c.rectangle(604, 8, 328, h - 16); c.fill()
    for x, a, b, col in ((158, 'DOOR HELD', s, WHITE), (456, 'YARDS', y, WHITE), (768, 'THANK YOUS', n, rgb('FF6A5A'))): ctext(c, a, x, 48, 40, GOLD); ctext(c, b, x, 122, 74, col)
    q.flush(); a = np.frombuffer(q.get_data(), np.uint8).reshape(h, w, 4)[:, :, [2, 1, 0]].copy(); HUD.clear() if len(HUD) > 200 else None; HUD[y, n, s] = a; return a
_cap = GB.captions
def caps(a, t): s = 47 + int(t * 6.0); g = hud(yards(t), '0' if t < auto.at(4) + .10 else '-1', f'{s // 60}:{s % 60:02d}'); a = a.copy(); a[110:260, 70:1010] = g; return _cap(a, t)
GB.captions = caps
def clock(f):
    def g(t, u, d): TN[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg119')
