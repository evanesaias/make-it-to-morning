"""GG47, The Chair: it sinks in the middle of a meeting and he is too proud to say so. Nobody says so. python3 gg47.py sheet"""
from gg_genius import *
from gg_folk import *
import script_gg47 as SC
L, TOTAL, w = start('gg47', SC, dict(ceil=.03, sink=.16, chin=.02, comfy=.12, love=.30, see=.03, nose=.62, under=.05, first=.32, march=.30, lever=.05, wrong=.42, see2=.05, all=.42, new=.30, look=.55, good=.42, great=.50, again=1.45), dict(sink=.06, comfy=.05, love=.05, nose=.16, first=.16, wrong=.22, all=.12, new=.10, good=.10, great=.14, again=.42), {'CEILING,', 'A**', 'SINKING.', 'CHIN', 'COMFY?', 'LOVE', 'SH*T.', 'COFFEE,', 'COFFEE.', 'UNDER', 'CANDLE.', 'FIRST', 'TIME?', 'MARCH.', 'LEVER,', 'LEVER.', 'WRONG', 'SEE', 'ROOM', 'NEW', 'CHAIR?', 'NOBODY', 'EVERYBODY', 'YOU.', 'NOPE!'})
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); k = dict(deep='FF4A3A', greg='7FE0BE', boss='8FD0F0', carl='FFC86A').get(o.who if o else ''); return rgb(k) if k else d
GB.COL = Voice()
OFL = dict(sun=(.28, .85, .70), sunc=(.48, .46, .42), ambs=(.66, .67, .70), ambg=(.48, .48, .52), fogd=0); INL = dict(sun=(.12, .22, .97), sunc=(.42, .40, .36), ambs=(.80, .80, .80), ambg=(.76, .76, .76), fogd=0); ATTIC = dict(sun=(.2, .8, .7), sunc=(.30, .26, .24), ambs=(.46, .42, .50), ambg=(.34, .30, .38), fogd=0)
CAND = lambda p, t: lamp(dict(sun=(.1, .6, .9), sunc=(.10, .09, .14), ambs=(.28, .24, .34), ambg=(.20, .16, .22), fogd=0), p, (1.25 + .08 * math.sin(t * 17), .80, .38), 2.6)
BOSSL = dict(skin='E8A98A', hair='D9DCE4', top='27335C', legs='27335C', style='short', tie='EE3B3B', wide=1.22); DAVE = dict(skin='F0C09A', hair='5A3A28', top='E0A030', legs='4A4E62', style='curl', tie='3A6A5A'); LINL = dict(skin='F4C6A0', hair='C2482E', top='7A5AC0', legs='4A3A6A', style='bun'); TODDL = dict(skin='8A5638', hair='1D1512', top='E86A8A', legs='2F4A6A', style='long'); CARL = dict(skin='E3B08A', hair='8A5A34', top='C9C2B0', legs='5A5E72', style='long')
says = lambda key, t, r=20: L[key].t0 <= t < L[key].t1 and math.sin(t * r) > -.3
P = lambda q: lambda M, t, **k: person(M, t, **{**q, **k})
def boss(M, t, **k): return person(M, t, **{**BOSSL, **k})
def dave(M, t, **k): H_ = person(M, t, **{**DAVE, **k}); specs(H_); return H_
lin, tod = P(LINL), P(TODDL)
TY = .77                                  # the table; his eyes, his chin, his pride
SIT0, CHINY, EYEY, HAIRY = -.30, -.545, -.735, -.93     # how deep somebody sits: normal, chin on the table, eyes only, hair only
def chart(c, w_=700, h=460):
    c.scale(512 / 700, 512 / 700); c.set_source_rgb(*WHITE); c.paint(); ctext(c, 'CHAIR BUDGET', 350, 84, 78, INK); c.set_line_width(26); c.set_source_rgb(*RED); c.set_line_cap(1); c.set_line_join(1); [c.line_to(x, y) for x, y in ((70, 150), (190, 190), (300, 176), (430, 290), (520, 300), (630, 410))]; c.stroke(); c.move_to(660, 440); c.line_to(570, 420); c.line_to(640, 350); c.close_path(); c.fill()
def meet(col='9FB8C4', ch=True, y=2.0, x=0.0, ceil_=False):
    room(rgb(col), rgb('6A7488'), -2.2); put('box', T(0, .62, -2.13) @ S(18, 1.24, .05), mix(rgb(col), INK, .18)); ch and frame_('chrt', chart, x, y, -2.1, 1.25, .82); table_()
    if ceil_: ceiling()
def table_(w_=4.4, z=0.0): put('soft', T(0, TY - .04, z) @ S(w_, .08, .78), rgb('B5723F')); put('box', T(0, .35, z + .33) @ S(w_ * .98, .70, .05), rgb('8A5430'))
HOLE = [1]
def ceiling(y=2.72): HOLE[0] and put('cyl20', T(0, y - .010, -.45) @ S(.32, .03, .28), INK); put('box', T(0, y + .05, 1.5) @ S(12, .1, 9), rgb('E8ECF0'), .25); [put('box', T(x, y - .004, 1.5) @ S(.03, .02, 9), rgb('A8B0BC')) for x in np.arange(-3.15, 3.2, .9)]; [put('box', T(0, y - .004, z) @ S(12, .02, .03), rgb('A8B0BC')) for z in np.arange(-2.25, 3, .9)]; [put('box', T(x, y - .02, -.95) @ S(.7, .02, .22), WHITE, 1.0) for x in (-1.35, 1.35)]
def mugt(x, z, col=WHITE, s=1.35): mug(T(x, TY + .075 * s, z) @ S(s), col)
def donut(M, s=1.0): M = M @ S(s); [put('ball', M @ T(.085 * math.cos(a), 0, .085 * math.sin(a)) @ S(.052, .040, .052), rgb('D9A05A')) for a in np.arange(9) * .698]; [put('ball', M @ T(.085 * math.cos(a), .022, .085 * math.sin(a)) @ S(.046, .028, .046), rgb('FF8AC0')) for a in np.arange(9) * .698 + .35]
def papers(x, z, a=0): put('box', T(x, TY + .006, z) @ RY(a) @ S(.26, .008, .34), WHITE); [put('box', T(x, TY + .012, z) @ RY(a) @ T(-.02, 0, -.10 + .06 * i) @ S(.18, .003, .012), rgb('9AA3B5')) for i in range(4)]
def ochair(M, h=.46, col='3A4152'): c = rgb(col); [put('cyl', M @ along((0, .10, 0), (.26 * math.cos(a), .05, .26 * math.sin(a)), .026), METAL) for a in np.arange(5) * 1.2566]; [put('ball', M @ T(.27 * math.cos(a), .035, .27 * math.sin(a)) @ S(.038), INK) for a in np.arange(5) * 1.2566]; put('cyl20', M @ T(0, .10 + (h - .10) / 2, 0) @ S(.035, max(.02, h - .10), .035), METAL); put('cyl20', M @ T(0, .16, 0) @ S(.055, .16, .055), INK); put('soft', M @ T(0, h, 0) @ S(.54, .10, .52), c); put('soft', M @ T(0, h + .46, -.27) @ S(.50, .62, .09), mix(c, WHITE, .06))
def tile(M, s=1.0): put('soft', M @ S(.62 * s, .045, .50 * s), rgb('E8ECF0'))
def row(t, dy=0.0, look=(0, 0), skip=(), eye=1.0, yaw=0, **k): 'dave' in skip or dave(T(-.60, SIT0 + dy, -.62), t, **{**dict(eye=eye, look_=look, yaw=yaw, hands=((.20, 1.12 - dy, .34), (-.22, 1.12 - dy, .34)), mouth='flat'), **k}); 'lin' in skip or lin(T(.60, SIT0 + dy, -.62), t + 1, **{**dict(eye=eye, look_=look, yaw=yaw, hands=((.20, 1.12 - dy, .34), (-.22, 1.12 - dy, .34)), mouth='flat'), **k})
def gr(t, y, x=0.0, z=-.60, **k): return you(T(x, y, z), t, **{**dict(hands=((.26, .62, .10), (-.26, .62, .10)), breath=False), **k})
def crumbs(p, u, n=14, s=1.0): r = np.random.default_rng(3); [put('rock', T(p[0] + a * u * 1.5 * s, p[1] - 2.2 * u * u - .3 * u * b, p[2] + c * u * s) @ RZ(a * 9 + u * 6) @ S(.035 * d), rgb('E8ECF0')) for a, b, c, d in zip(r.uniform(-1, 1, n), r.uniform(0, 1, n), r.uniform(-.6, 1, n), r.uniform(.5, 1.6, n))]
def dangle(t, dy=0.0, kick=1.0, **k):
    """A bathrobe hangs out of the ceiling."""
    q = t * 9; return you(T(0, 1.37 + dy, -.45), t, **{**dict(feet=((.14, .10 + .16 * math.sin(q) * kick, .16 * math.cos(q) * kick), (-.14, .10 - .16 * math.sin(q) * kick, -.16 * math.cos(q) * kick)), hands=((.40, .78 + .10 * math.sin(q * 1.3), .22), (-.40, .78 - .10 * math.sin(q * 1.3), .22)), breath=False), **k})
# ---------- shots ----------
def hanging(t, u, fall=True):
    meet(ceil_=True, y=1.86, x=-.80); dangle(t); [tile(T(x, 2.67, z) @ RZ(a) @ RX(b), .8) for x, z, a, b in ((-.36, -.40, .7, .2), (.38, -.36, -.8, .1))]
def s_ceil(t, u, d):
    """Frame 1: a man in a bathrobe is stuck in the ceiling, and the meeting goes on."""
    hanging(t, u); row(t, 0, look=(0, 0), eye=.7); mugt(-.28, .05, rgb('4F9BE8')); donut(T(.22, TY + .035, .08), 1.2); papers(-.62, .08, .1); papers(.62, .08, -.1); boss_back(t); crumbs((0, 2.62, -.4), (u + .12) * 1.0); return shot((0, 1.62, 4.1 - .25 * u), (0, 1.50, -.3), 38, t, INL, hh=.1)
def boss_back(t): H_ = boss(T(.98, 0, -1.55) @ RY(-.35), t, eye=1.0, brow=-.3, mouth=say(t, 'open', 'flat'), hands=((.36, 1.0, .2), (-.52, 1.52, -.05)))
def s_head(t, u, d):
    """Up there. Somebody lives here too."""
    put('box', T(0, 1.10, 0) @ S(8, .1, 8), rgb('B9BFC9')); put('box', T(0, 2.2, -1.6) @ S(9, 4, .1), rgb('5A4A5E')); [put('cyl20', T(0, 1.95 + .28 * i, -1.2) @ RZ(math.pi / 2) @ S(.10, 9, .10), c) for i, c in enumerate((rgb('B5723F'), METAL))]; [put('box', T(x, 1.16, .4) @ S(.05, .05, 6), METAL) for x in (-.62, .62)]
    H_ = you(T(0, .02, 0), t, eye=1.3, brow=1.0, mouth='yell' if t < L['ceil'].t1 else say(t, 'open', 'flat'), look_=(.8, -.1) if u > .25 and t < L['ceil'].t1 else (0, 0), yaw=.25 if t < L['ceil'].t1 else 0, hands=((.3, .8, .1), (-.3, .8, .1)), breath=False); [tile(T(.33 * math.cos(a), 1.20, .33 * math.sin(a)) @ RY(-a) @ RZ(.75), .5) for a in np.arange(6) * 1.047 + .5]; put('soft', H_ @ T(-.04, .30, .02) @ RZ(.12) @ S(.46, .04, .36), rgb('E8ECF0'))
    N = T(.47, 1.16, .10); [put('cyl', N @ RY(a) @ T(0, .04 + .02 * (i % 3), .16) @ RZ(math.pi / 2) @ S(.012, .26, .012), WOOD_D) for i, a in enumerate(np.arange(16) * .393)]; pigeon(N @ T(0, .04, 0) @ RY(-1.0) @ S(.85), t, eye=1.0, nod=.15 * math.sin(t * 6)); return shot((.10, 1.66, punch(u, 2.2, 1.95)), (.10, 1.50, 0), 38, t, ATTIC, hh=.06)
def s_ass(t, u, d):
    """The other half, at eye level."""
    meet(ch=False); ceiling(1.99); q = t * 9; you(T(0, .16, -.35), t, feet=((.14, .80 + .14 * math.sin(q), .16 * math.cos(q)), (-.14, .80 - .14 * math.sin(q), -.16 * math.cos(q))), hip=1.30, hands=((.40, 1.2, .2), (-.40, 1.2, .2)), breath=False); row(t, 0, eye=.62, look=(0, .3)); papers(-.60, .08, .1); papers(.60, .08, -.1); mugt(.30, .1, rgb('4F9BE8')); return shot((0, 1.42, 2.7 - .1 * u), (0, 1.10, -.5), 38, t, INL, hh=.08)
def s_sink(t, u, d):
    """The one that did it."""
    k = ease(ramp(u, .0, d)); room(rgb('9FB8C4'), rgb('6A7488'), -2.2); h = lerp(.62, .20, k); M = T(0, 0, 0) @ RY(-.75); ochair(M, h); you(M @ T(0, h - .40, .02), t, hip=.46, feet=((.14, max(0, .40 - h) , .46), (-.14, max(0, .40 - h), .46)), hands=((.30, .52, .10), (-.30, .52, .10)), eye=lerp(.9, 1.25, k), brow=lerp(.1, 1.0, k), mouth='flat', look_=(.5, 0), breath=False); [put('ball', M @ T(.10 + .5 * q, .16 + .12 * q * math.sin(i), .05 * math.cos(i * 2)) @ S(.045 * (1 - q) + .01), WHITE, .6) for i in range(7) for q in [((t * 1.8 + i / 7) % 1)]]; K.pic('dnarr', lambda c: (c.set_source_rgb(*rgb('FF4A3A')), c.move_to(128, 250), c.line_to(20, 130), c.line_to(86, 130), c.line_to(86, 10), c.line_to(170, 10), c.line_to(170, 130), c.line_to(236, 130), c.close_path(), c.fill_preserve(), c.set_source_rgb(*WHITE), c.set_line_width(12), c.stroke()), T(-.40, lerp(1.15, .85, (t * 2) % 1), .2) @ S(.34), 256, 256, .7); return shot((-.05, 1.15, 3.3), (-.05, .62, 0), 38, t, OFL, hh=.08)
def s_chin(t, u, d):
    """Slowly. With dignity."""
    k = ease(ramp(u, .0, d)); meet(x=.0, y=2.02); row(t, 0, look=(.5, .2) if 0 else (0, 0), eye=.75); gr(t, lerp(SIT0 - .06, CHINY, k), eye=1.0, brow=.4 + .4 * k, mouth='flat', hands=((.22, 1.14 + (SIT0 - lerp(SIT0 - .06, CHINY, k)), .34), (-.22, 1.14 + (SIT0 - lerp(SIT0 - .06, CHINY, k)), .34))); mugt(-.28, .12, rgb('4F9BE8')); donut(T(.30, TY + .035, .12), 1.2); return shot((0, 1.45, 3.3 - .2 * u), (0, 1.10, -.5), 38, t, OFL, hh=.08)
def s_could(t, u, d):
    """He looks for help. There is a donut."""
    meet(ch=False); row(t, .02, skip=()); x = math.copysign(1, math.sin(u * 7)); gr(t, CHINY, eye=1.2, brow=1.0, mouth='flat' if u < .4 or u > .7 else 'open', look_=(.9 * x, -.1)); donut(T(.33, TY + .04, -.10), 1.35); mugt(-.33, -.08, rgb('4F9BE8'), 1.5); return shot((0, 1.20, 1.75 - .08 * u), (0, .94, -.5), 38, t, OFL, hh=.05)
def bosst(t, y=0.0, **k):
    room(rgb('C98A6A'), rgb('6A7488'), -2.2); frame_('chrt', chart, 0, 2.05, -2.1, 1.35, .88); H_ = boss(T(0, y, -.72), t, **k); table_(); papers(-.42, .05, .2); papers(.45, .02, -.15); return H_
def s_boss(t, u, d): bosst(t, 0, eye=1.0, brow=-.4, mouth='smile', hands=((.34, .86, .34), (-.34, .86, .34)), lean=.10); return shot((0, 1.45, 3.1 - .2 * u), (0, 1.32, -.6), 38, t, OFL, hh=.08)
def s_comfy(t, u, d): rays('2F5AA8', '5A9AE8', t); boss(T(0, 0, -.25), t, eye=1.25, brow=.3, by=8, mouth='yell' if says('comfy', t) else 'grin', hands=((.52, 1.35, .2), (-.52, 1.35, .2)), breath=False); return shot((0, 1.62, punch(u, 2.3, 1.75)), (0, 1.40, -.25), 36, t, RAY, .010, hh=.05)
def s_love(t, u, d):
    """Only half a face, and all of it lies."""
    meet(ch=False, col='7FC8B0'); H_ = gr(t, CHINY - .01, eye=1.25, brow=.8, by=8, mouth='open' if says('love', t) else 'grin', sweat=True); put('cyl', along((-.35, TY - .10, -.36), (-.33, TY + .16, -.31), .060), ROBE); M = T(-.33, TY + .20, -.30); thumb(M, (0, 0, 0)); return shot((0, 1.12, punch(u, 1.6, 1.22)), (-.02, .93, -.5), 38, t, OFL, .006, hh=.04)
def s_cant(t, u, d):
    """What is left of him is hair."""
    k = ease(ramp(u, 0, .5)); meet(x=0); row(t, -.06, eye=.7); gr(t, lerp(EYEY + .06, EYEY - .02, k), eye=1.2, brow=1.0, mouth='flat', look_=(.9 * math.sin(t * 8), -.6)); mugt(-.30, .02, rgb('4F9BE8'), 1.5); donut(T(.32, TY + .04, .05), 1.35); return shot((0, 1.38, 2.75 - .1 * u), (0, 1.00, -.5), 38, t, OFL, hh=.06)
def fingers(p, t, a=0.0, s=1.0): put('ball', T(*p) @ S(.078 * s), SKIN); [put('cyl', T(*p) @ RZ(a) @ along((.03 * i, .03, .03), (.045 * i, .13 + .015 * math.sin(t * 16 + i), .05), .020), SKIN) for i in (-1.5, -.5, .5, 1.5)]
def s_reach(t, u, d):
    """It walks."""
    k = ramp(u, 0, d); meet(ch=False); x = lerp(.10, -.40, ease(k)); y = TY + .09 + .03 * abs(math.sin(t * 13)); dave(T(-.60, SIT0 - .06, -.62), t, eye=.7, look_=(.5, .5), mouth='flat', hands=((.10, .8, .1), (-.22, 1.18, .34))); gr(t, EYEY - .06, x=.22, eye=.9, look_=(-.9, .2), brow=.3); put('cyl', along((.18, TY - .05, -.36), (x, y, -.12), .062), ROBE); [put('cyl', along((x - .02, y, -.10 + .035 * i), (x - .11, TY + .015 + .03 * max(0, math.sin(t * 20 + i * 1.6)), -.09 + .045 * i), .019), SKIN) for i in (-1.5, -.5, .5, 1.5)]; put('ball', T(x, y, -.10) @ S(.070), SKIN); mugt(-.12, .16, rgb('4F9BE8'), 1.5); return shot((-.18, 1.36, 2.3), (-.18, .98, -.4), 38, t, OFL, hh=.05)
def s_nose(t, u, d):
    """Two fingers. All the way."""
    meet(ch=False); q = .010 * math.sin(t * 11); H_ = dave(T(0, SIT0 + .02, -.62), 1.0, eye=.55 if u > .5 else 1.25, brow=.1 if u > .5 else .8, look_=(0, 0) if u > .5 else (.0, .9), mouth='flat', breath=False, tilt=.05 + q * 2, hands=((.28, .8, .1), (-.28, .8, .1))); n = at(H_, (0, -.085, .235)); w_ = (n[0] + .10, n[1] - .20 + q, n[2] + .16); put('cyl', along((.62, TY - .04, -.05), w_, .070), ROBE); put('ball', T(*w_) @ S(.082), SKIN); [put('cyl', along((w_[0] - .02 + s * .02, w_[1] + .03, w_[2]), (n[0] + s * .024, n[1] + .02 + q, n[2]), .021), SKIN) for s in (1, -1)]; [put('cyl', along((w_[0] + .02 + .03 * i, w_[1] + .02, w_[2] + .03), (w_[0] - .01 + .04 * i, w_[1] - .02, w_[2] + .10), .021), SKIN) for i in (0, 1)]; mugt(-.36, .02, rgb('4F9BE8'), 1.5); return shot((.06, 1.42, punch(u, 1.7, 1.35)), (.06, 1.10, -.5), 38, t, OFL, hh=.03)
# ---------- under the table ----------
def under_(t, legs_=True):
    """Under there it is night."""
    room(rgb('3A2A34'), rgb('4A3A3A'), -2.0); put('box', T(0, 1.56, 0) @ S(6, .10, 4), rgb('7A4A2A')); [put('box', T(x, .75, -1.4) @ S(.14, 1.6, .14), rgb('8A5430')) for x in (-1.0, 1.0)]
    if legs_: [(put('cyl', T(x + s * .10, .55, -1.55) @ S(.075, 1.2, .075), rgb(c)), put('soft', T(x + s * .10, .05, -1.44) @ S(.13, .10, .30), INK)) for x, c in ((-.62, '4A4E62'), (.0, '4A3A6A'), (.62, '2F4A6A')) for s in (1, -1)]
def candle(M, t, lit=1): put('cyl20', M @ T(0, .02, 0) @ S(.10, .03, .10), GOLD); put('cyl', M @ T(0, .13, 0) @ S(.036, .20, .036), rgb('FBF3DC')); lit and (put('ball', M @ T(.004 * math.sin(t * 19), .285, 0) @ S(.028, .058, .028), rgb('FFD23F'), 1.0), put('ball', M @ T(0, .268, .012) @ S(.014, .028, .014), rgb('FFF6D0'), 1.0))
def carl(M, t, lit=1, **k):
    H_ = person(M, t, **{**CARL, **dict(hip=.42, feet=((.26, 0, .30), (-.26, 0, .30)), hands=((.20, .62, .36), (-.24, .30, .34))), **k}); beard(H_, rgb('8A5A34'), 7); put('cyl', H_ @ T(0, .10, 0) @ S(.232, .050, .222), rgb('3A6AD0')); put('soft', H_ @ T(.25, .0, -.02) @ RZ(.12) @ S(.05, .30, .02), rgb('3A6AD0')); candle(M @ T(.20, .60, .42), t, lit); return H_
def s_under(t, u, d):
    """His head comes down like a sunset."""
    under_(t); k = ease(ramp(u, .05, .7)); H_ = you(T(0, lerp(.95, -.02, k), -.35), t, hip=.42, feet=((.24, 0, .30), (-.24, 0, .30)), eye=1.25, brow=.9, mouth='flat', look_=(0, .4) if u < .5 else (.9, 0), yaw=0 if u < .55 else .3, hands=((.28, .40, .20), (-.28, .40, .20))); put('box', T(0, 1.70, 1.0) @ S(6, .22, .1), rgb('B5723F')); return shot((0, 1.00, 2.9), (0, .82, -.3), 38, t, dict(ATTIC, ambs=(.62, .56, .66), ambg=(.46, .40, .48)), hh=.06)
def s_guy(t, u, d):
    """He was there the whole time."""
    under_(t); g = w('under', 'candle') - .10 - (t - u); lit = u > .22; carl(T(.30, 0, -.15) @ RY(-.35), t, lit, eye=.75, brow=.2, mouth='flat'); you(T(-.42, 0, -.25) @ RY(.55), t, hip=.42, feet=((.24, 0, .30), (-.24, 0, .30)), eye=1.3, brow=1.0, mouth='open', hands=((.28, .40, .20), (-.28, .40, .20))); return shot((-.04, 1.10, 2.85 - .15 * u), (-.04, .78, -.1), 38, t, CAND((.33, .95, .40), t) if lit else dict(ATTIC, ambs=(.20, .18, .28), ambg=(.14, .12, .2)), hh=.06)
def s_first(t, u, d): under_(t); H_ = carl(T(0, 0, -.2), t, 1, eye=.62, brow=.25, mouth='open' if says('first', t) else 'smile', tilt=.08, hands=((.24, .74, .36), (-.24, .30, .34)), nod=-.02); return shot((.02, 1.10, 1.95 - .22 * u), (.02, .98, -.2), 37, t, CAND((.25, 1.10, .45), t), hh=.05)
def s_march(t, u, d):
    """His things. His days."""
    under_(t, False); board(T(0, 1.18, -1.90), ('CARL',), .01, .01) if 0 else None; K.pic('tally', lambda c: (c.set_source_rgb(*rgb('F2D9A8')), c.set_line_width(7), [(c.move_to(30 + 118 * (i % 6) + 20 * j, 30 + 92 * (i // 6)), c.line_to(30 + 118 * (i % 6) + 20 * j, 96 + 92 * (i // 6)), c.stroke()) for i in range(30) for j in range(4)], [(c.move_to(18 + 118 * (i % 6), 86 + 92 * (i // 6)), c.line_to(104 + 118 * (i % 6), 40 + 92 * (i // 6)), c.stroke()) for i in range(30)]), T(.05, .98, -1.93) @ S(1.65, 1.05, 1), 760, 490, .75)
    carl(T(.36, 0, -.35) @ RY(-.3), t, 1, eye=.7, brow=.2, mouth='smile', hands=((.20, .62, .36), (-.36, .74 + .05 * math.sin(t * 9), .30))); you(T(-.44, 0, -.45) @ RY(.35), t, hip=.42, feet=((.24, 0, .30), (-.24, 0, .30)), eye=1.25, brow=1.0, mouth='wobble', look_=(-.6, -.6), hands=((.28, .40, .20), (-.28, .40, .20))); [mug(T(-.05 + .13 * (i % 3), .07 + .12 * (i // 3), .52 + .02 * (i % 2)) @ S(1.1), rgb(c)) for i, c in enumerate(('4F9BE8', 'FBF7EE', 'EE5A8A', 'FFC533', '6BC84F'))]; donut(T(-.40, .06, .55), 1.1); return shot((-.02, 1.10, 3.1 - .12 * u), (-.02, .80, -.4), 38, t, CAND((.36, .98, .15), t), hh=.06)
def s_lever(t, u, d):
    """One says UP. One is red."""
    k = ease(ramp(u, .75, 1.15)); room(rgb('3A2A34'), rgb('4A3A3A'), -1.6); put('soft', T(0, 1.55, -.4) @ S(2.2, .36, .7), rgb('3A4152')); put('cyl20', T(0, .75, -.45) @ S(.12, 1.5, .12), METAL)
    for x, c, s, wd in ((-.34, '6BC84F', 'UP', .30), (.30, 'EE3B3B', 'NO', .44)): y = 1.30; b = (x, y - .06, .32) if x < 0 else (x, y - .06 - .22 * k, .32 - .05 * k); put('cyl', along((x, y, -.2), b, .028), METAL); put('soft', T(b[0], b[1], b[2] + .05) @ S(wd * .62, .11, .10), rgb(c), .15); board(T(x, 1.56, .0), s, wd, .19, c, 'FFFFFF', .4)
    hx = lerp(-.34, .30, ease(ramp(u, .12, .55))) if u > .12 else -.34; hy = 1.30 - .06 - .22 * k - .10; put('cyl', along((hx - .25, .45, .75), (hx, hy, .40), .085), ROBE); fingers((hx, hy + .02, .40), t, 0, 1.25); return shot((0, 1.20, 2.75), (0, 1.10, 0), 38, t, lamp(dict(ATTIC), (.0, 1.0, 1.0), (.8, .55, .3), 3.0), hh=.05)
def s_wrong(t, u, d):
    """The table was in the way for a moment."""
    g = L['wrong'].t0 - (t - u) + .28; k = ramp(u, g, g + .30); HOLE[0] = k > .55; meet(ceil_=True, y=1.86, x=-.80); HOLE[0] = 1; boss_back(t)
    if k <= 0: row(t, -.10, eye=.75); gr(1.0, EYEY - .10 - .10 * ramp(u, 0, g), eye=1.3, brow=1.0, mouth='flat')
    else:
        row(t, -.10, eye=1.25, look=(0, -1) if k < 1 or u < g + .6 else (0, 0), mouth='open' if u < g + .6 else 'flat'); y = lerp(-.6, 1.37, k); H_ = you(T(0, y, -.45), t, eye=1.3, brow=1.0, mouth='yell', feet=((.14, .05, 0), (-.14, .05, 0)) if k < 1 else ((.14, .10 + .16 * math.sin(t * 9), .1), (-.14, .10 - .16 * math.sin(t * 9), -.1)), hands=((.28, .55, .05), (-.28, .55, .05)) if k < 1 else ((.40, .8, .2), (-.40, .8, .2)), breath=False); [put('ball', T(.12 * math.sin(i * 5), lerp(.8, y, i / 14), -.45) @ S(.07 + .10 * (1 - i / 14) * (1 - ramp(u, g + .3, g + 1.0))), WHITE, .5) for i in range(14)] if u < g + .8 else None; k >= 1 and ([tile(T(x, 2.67, z) @ RZ(a) @ RX(b), .8) for x, z, a, b in ((-.36, -.40, .7, .2), (.38, -.36, -.8, .1))], crumbs((0, 2.62, -.4), u - g - .30, 22))
    v = max(0, u - g - .30) if k >= 1 else 9; return shot((0, 1.62, 4.1), (0, 1.50, -.3), 38, t, INL, .05 * math.exp(-v * 7), hh=.06)
def s_see2(t, u, d): k = ease(ramp(u, .25, .7)); H_ = None; put('box', T(0, 1.10, 0) @ S(8, .1, 8), rgb('B9BFC9')); put('box', T(0, 2.2, -1.6) @ S(9, 4, .1), rgb('5A4A5E')); put('cyl20', T(0, 1.95, -1.2) @ RZ(math.pi / 2) @ S(.10, 9, .10), rgb('B5723F')); H_ = you(T(-.02, .02, 0), t, eye=lerp(.8, 1.3, k), brow=lerp(.2, 1.0, k), mouth='flat' if u < .5 else 'open', nod=.25 * k, look_=(0, .9 * k), breath=False, hands=((.3, .8, .1), (-.3, .8, .1))); put('soft', H_ @ T(-.04, .30, .02) @ RZ(.12) @ S(.46, .04, .36), rgb('E8ECF0')); [tile(T(-.02 + .33 * math.cos(a), 1.20, .33 * math.sin(a)) @ RY(-a) @ RZ(.75), .5) for a in np.arange(6) * 1.047 + .5]; pigeon(T(.44, 1.15, .12) @ RY(-.4) @ S(.95), t, nod=.5 * k, eye=1.2); return shot((.06, 1.62, 2.35 - .1 * u), (.06, 1.42, 0), 37, t, ATTIC, hh=.05)
def s_all(t, u, d):
    """Straight down: a table full of heads."""
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('6A7488')); put('soft', T(0, TY - .04, 0) @ S(1.02, .08, 2.6), rgb('B5723F')); q = .02 * math.sin(t * 3); s = .10 * ramp(u, 0, d)
    for i, (x, z, a, f) in enumerate(((-.50, -.72, math.pi / 2, dave), (-.50, .02, math.pi / 2, tod), (-.50, .76, math.pi / 2, P(CROWD[3])), (.50, -.72, -math.pi / 2, lin), (.50, .02, -math.pi / 2, P(CROWD[1])), (.50, .76, -math.pi / 2, P(CROWD[4])), (0, -1.30, 0, boss))): f(T(x, CHINY + .04 - s, z) @ RY(a), 1.0 + i, eye=1.25, brow=1.0, mouth='flat', look_=(.8 * math.sin(t * 5 + i * 2), -.2), nod=-.55, breath=False, hands=((.22, 1.36, .30), (-.22, 1.36, .30)))
    [papers(0, z, .2 * z) for z in (-.6, .3)]; donut(T(.05, TY + .04, -.15), 1.3); mugt(-.12, .75, rgb('4F9BE8')); return shot((0, 4.6 - .2 * u, 1.45), (0, .70, -.02), 38, t, OFL, hh=.08)
def s_new(t, u, d):
    """The chairman of the chair budget."""
    bosst(t, lerp(CHINY + .03, CHINY - .015, ramp(u, 0, d)), eye=.85, brow=.1 + .7 * ramp(u, 1.0, 2.0), mouth='open' if says('new', t) else 'flat', look_=(0, 0) if u < 1.2 else (.8 * math.sin(t * 3), 0), hands=((.42, 1.36, .30), (-.42, 1.36, .30)), breath=False); return shot((0, 1.28, 2.35 - .14 * u), (0, 1.02, -.6), 38, t, OFL, hh=.05)
def heads(t, u, look, dy=0.0, blink=0, mid=True):
    meet(x=0, y=1.92); row(1.0, EYEY + .10 - SIT0 + dy, look=(0, 0), eye=blink or 1.15, skip=('dave', 'lin')); dave(T(-.52, EYEY + .16 + dy, -.62), 1.0, eye=1.2, brow=.5, look_=(look, 0), yaw=.35 * look, mouth='flat', breath=False, hands=((.2, .6, .1), (-.2, .6, .1))); lin(T(.52, EYEY + .14 + dy, -.62), 1.0, eye=1.2, brow=.5, look_=(-look, 0), yaw=-.35 * look, mouth='flat', breath=False, hands=((.2, .6, .1), (-.2, .6, .1)))
def s_nob(t, u, d):
    """Only the mug is not afraid."""
    heads(t, u, 0); mugt(0, .05, rgb('4F9BE8'), 1.6); return shot((0, 1.36, 2.8), (0, 1.02, -.5), 38, t, OFL, hh=.02)
def s_look(t, u, d):
    """He is back. He brought some of the ceiling."""
    k = ramp(u, .0, .16); heads(t, u, ease(ramp(u, .45, .60))); y = EYEY + .17; H_ = gr(1.0, lerp(1.6, y, k), z=-.60, eye=1.28, brow=1.0, mouth='flat', look_=(0, 0)); tile(H_ @ T(0, .33, 0) @ RZ(.10 * math.sin(u * 25) * math.exp(-u * 4)), .95); crumbs((0, 1.6, -.4), u, 10, .6); return shot((0, 1.36, lerp(2.8, 2.1, ease(ramp(u, .45, d)))), (0, 1.02, -.5), 38, t, OFL, .03 * math.exp(-max(0, u - .16) * 9) * (u > .16), hh=.02)
def s_good(t, u, d):
    """The biggest lie of the fiscal year."""
    meet(ch=False, col='7FC8B0'); H_ = gr(1.0, CHINY - .005, eye=1.28, brow=1.0, by=8, mouth='open' if says('good', t) else 'grin', sweat=True, tilt=.03 * math.sin(t * 40)); tile(H_ @ T(0, .32, 0) @ RZ(.05), .85); return shot((0, 1.14, punch(u, 1.55, 1.12)), (0, .95, -.5), 38, t, OFL, .004, hh=.03)
def s_great(t, u, d):
    """The boss goes down with his ship."""
    k = ramp(u, .0, d); H_ = bosst(t, lerp(CHINY + .01, CHINY - .035, ramp(t, L['great'].t0, L['great'].t1)) - .62 * ease(ramp(t, L['great'].t1 - .05, L['great'].t1 + .42)), eye=.9, brow=.3, mouth='open' if says('great', t) else 'smile', breath=False, hands=((.42, 1.38, .28), (-.42, .7, .1))); thumb(T(.36, TY + .22 - .5 * ramp(t, L['great'].t1 + .25, L['great'].t1 + .55), -.42), (0, 0, 0), rgb('E8A98A')) if t > L['great'].t1 - .1 else None; return shot((0, 1.26, 2.05 - .1 * u), (0, 1.02, -.6), 38, t, OFL, hh=.04)
def s_again(t, u, d):
    """Everybody is here now."""
    out_ = d - .30; under_(t, False); H = [f(T(x, .0, z), 1.0 + i, hip=.42, feet=((.2, 0, .3), (-.2, 0, .3)), eye=1.25, brow=1.0, mouth='flat', look_=(-.7 * np.sign(x) if abs(x) > .1 else .0, 0), breath=False, hands=((.24, .40, .22), (-.24, .40, .22))) for i, (x, z, f) in enumerate(((-.92, -.75, dave), (.28, -1.0, lin), (-.30, -1.05, tod)))]
    you(T(-.52, 0, .10) @ RY(.45), 1.0, hip=.42, feet=((.2, 0, .3), (-.2, 0, .3)), eye=.75, brow=.2, mouth='flat' if u < 1.0 else 'smile', look_=(.8, 0), breath=False, hands=((.24, .40, .22), (-.24, .40, .22))); boss(T(.0, -.02, -.32), 1.0, hip=.42, feet=((.2, 0, .3), (-.2, 0, .3)), eye=1.3, brow=1.0, mouth='flat', look_=(.9, 0) if u > .25 else (0, 0), yaw=.35 * ease(ramp(u, .2, .4)), breath=False, hands=((.20, .40, .24), (-.20, .40, .24)))
    q = ease(ramp(u, 0, .22)); H_ = carl(T(lerp(.95, .50, q), 0, .08) @ RY(-.55), t, u < out_, eye=.62, brow=.3, mouth='open' if says('again', t) else 'smile', yaw=-.15); p = (lerp(.95, .50, q) - .05, .95, .52)
    return shot((0, 1.14, 3.15 - .10 * u), (0, .80, -.2), 38, t, CAND(p, t) if u < out_ else dict(sun=(0, 1, .2), sunc=(.02, .02, .03), ambs=(.05, .05, .09), ambg=(.03, .03, .06), fogd=0), hh=.05)
WIDE.update(s_could=1.38, s_love=1.22, s_great=1.1, s_ceil=1.12, s_ass=1.25, s_chin=1.18, s_cant=1.2, s_reach=1.15, s_guy=1.2, s_march=1.12, s_wrong=1.15, s_nob=1.27, s_look=1.27, s_again=1.36, s_all=1.2, s_head=1.12)
o = lambda k: L[k].t0 - .04
run('gg47', [(0, s_ceil), (w('ceil', 'ceiling') - .10, s_head), (w('ceil', 'a**') - .30, s_ass), (o('sink'), s_sink), (o('chin'), s_chin), (w('chin', 'could') - .20, s_could), (w('chin', 'but') - .05, s_boss), (o('comfy'), s_comfy), (o('love'), s_love), (o('see'), s_cant), (w('see', 'reach') - .22, s_reach), (o('nose'), s_nose), (o('under'), s_under), (w('under', 'guy') - .28, s_guy), (o('first'), s_first), (o('march'), s_march), (o('lever'), s_lever), (o('wrong') - .16, s_wrong), (o('see2'), s_see2), (o('all'), s_all), (o('new'), s_new), (o('look'), s_nob), (w('look', 'everybody') - .30, s_look), (o('good'), s_good), (o('great'), s_great), (o('again') - .36, s_again)], TOTAL)
if __name__ == '__main__': main('gg47')
