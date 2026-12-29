"""GG10, The Free Trial: Greg calls to cancel Dennis. A phone menu hears what it wants. python3 gg10.py sheet"""
import gg_base as GB
from gg_freeze import *
import script_gg10 as SC
HOLD = dict(cancel=.10, eleven=.22, hi=.30, more=.12, trial=.10, keep=1.35, noth=.16, hell=.62, watch=1.15, holy=.40, conn=.62, this=.55, press=.30, what=.10, wh=.40, gone=1.05, bull=.55, end=.95)
GAP = dict(thank=.10, watch=.10)
PLAN = [(k, GAP.get(k, .03), HOLD.get(k, .04)) for k, _, _ in SC.LINES]; L, TOTAL = timeline('gg10', PLAN, .03); TOTAL = round(TOTAL * 30) / 30
def w(key, word, n=0): return [a for q, a, _ in L[key].words if word in q.lower()][n]
CH += caption_chunks(L); HOT |= {'DENNIS!', 'DENNIS.', 'F*CKING', 'ELEVEN', 'PREMIUM!', 'PREMIUM?', 'SH*T.', 'G*DDAMN', 'GREG,', 'WHAT.', 'GREG.', 'BULLSH*T!', 'A**HOLE!', 'DAMN', 'TWO', 'NOTHING!', 'SLEEP.'}
VC = dict(robot='E3A6FF', dennis='FFC54A', premium='FFE98A')
class Voice(dict):
    def get(s, q, d=None): o = next((o for o in reversed(L.values()) if o.t0 - .04 <= TN[0]), None); c = VC.get(o.who) if o else None; return rgb(c) if c else d
GB.COL = Voice()
def talk(keys, t, r=17): return .9 * max(0, math.sin(t * r)) + .15 if any(a <= t <= b for k in keys.split() for _, a, b in L[k].words) else 0.0
BED = dict(sun=(.30, .70, .85), sunc=(.50, .42, .32), ambs=(.60, .56, .64), ambg=(.42, .36, .44), fogd=0); NIGHT = dict(sun=(.15, .9, .5), sunc=(.34, .38, .62), ambs=(.42, .44, .64), ambg=(.28, .28, .44), fogd=0); DAYIN = dict(sun=(.35, .70, .85), sunc=(.52, .46, .38), ambs=(.66, .62, .62), ambg=(.46, .40, .40), fogd=0)
PHC = '7A4AE0'
def handphone(M, tk=0): put('soft', M @ S(.13, .25, .03), INK); q = round(tk * 2) / 2; K.pic(('hp', q), lambda c: phoneface(c, 'happy', (), q, PHC), M @ T(0, 0, .018) @ S(.115, .225, 1), 640, 1100, .9)
# ---------- places ----------
def bedroom(z=-1.0, win=True):
    room(rgb('7A86C4'), rgb('8E5A3A'), z)
    if win: [(put('box', T(x, 2.35, z + .07) @ S(.90, .95, .04), WHITE), put('box', T(x, 2.35, z + .09) @ S(.76, .81, .03), rgb('27335C')), put('box', T(x, 2.35, z + .11) @ S(.04, .81, .02), WHITE)) for x in (-1.45, 1.45)]
def sheets(k=0): bed(T(0, 0, -.55), rgb('E0563F'), 1.7); put('soft', T(0, .70, .95) @ S(1.72, .22, 1.35), rgb('E0563F')); [put('box', T(-.6 + .4 * i, .815, .95) @ S(.06, .01, 1.30), rgb('F6B04A')) for i in range(4)]; put('soft', T(0, .80, .22) @ S(1.72, .12, .20), WHITE)
def sit(fn, x, t, **k): return fn(T(x, .10, .02), t, **{**dict(hip=.60, feet=((.10, .34, .80), (-.10, .34, .80)), hands=((.22, .80, .28), (-.22, .80, .28))), **k})
def crowdbed(t, n=7, look=None):
    """Two in bed with him, two behind the headboard, two at the foot, one on the lamp."""
    b = .02 * math.sin(t * 3); sit(dennis, .52, t, yaw=-.45, look_=(-.3, 0), tilt=.12); sit(dennis, -.52, t, yaw=.45, look_=(.3, 0), tilt=-.12)
    n > 2 and [dennis(T(s * .33, .58 + b * s, -.72), t, yaw=-s * .30, look_=(-s * .3, .4), nod=.12) for s in (1, -1)]
    n > 4 and [dennis(T(s * 1.02, -.12, .75) @ RY(-s * .55), t, hands=((.20, 1.02, .30), (-.20, 1.02, .30))) for s in (1, -1)]
    if n > 6: put('cyl', T(0, 3.45, .10) @ S(.02, .9, .02), INK); D = T(0, 3.12, .12) @ RZ(math.pi + .10 * math.sin(t * 2.4)); dennis(D @ T(0, -.62, 0), t, hands=((.34, 1.52, .22), (-.34, 1.52, .22)), feet=((.10, .1, 0), (-.10, .1, 0)))
# ---------- shots ----------
def s_open(t, u, d):
    """Frame 1: a man screams at his phone, in bed with six Dennises, and the seventh hangs from the lamp."""
    bedroom(); sheets(); crowdbed(t); q = .02 * math.sin(t * 60); H_ = sit(you, 0, t, mouth='yell', eye=1.28, brow=.9, by=12, breath=False, hands=((.34, 1.50 + q, .30), (-.36, 1.55 - q, .20))); handphone(T(.34, 1.70 + q, .40) @ RY(-.25), talk('thank', t)); return shot((0, 1.85, 3.75 - .35 * ease(u / d)), (0, 1.52, 0), 36, t, BED, .010, hh=.1)
def s_cancel(t, u, d):
    bedroom(); sheets(); q = .012 * math.sin(t * 55); [sit(dennis, s * .40, t, yaw=-s * .75, look_=(-s * .3, 0), tilt=s * .10) for s in (1, -1)]; sit(you, 0, t, mouth='yell' if talk('cancel', t) > .4 else 'grit', eye=1.2, brow=-.9, by=0, breath=False, hands=((.20, 1.02, .42), (-.30, 1.02, .30))); handphone(T(.16, 1.10 + q, .58) @ RX(-.7) @ RY(math.pi)); return shot((0, 1.62, punch(u, 2.2, 1.62)), (0, 1.40, 0), 36, t, BED, .012, hh=.05)
def phone(t, u, key, mood, lines, c1='5A2AB8', c2='B07AFF', col=PHC, hold=0, z=2.9, conf=False, a=.0):
    rays(c1, c2, t, y=1.7); bigphone(T(0, 1.72, 0) @ RZ(.05 * math.sin(t * 6)) @ S(1.12), mood, lines, talk(key, t, 19) if key else 0, col, hold)
    if conf: r = np.random.default_rng(3); [put('box', T(x, 3.4 - ((u * v + p) % 1) * 3.2, .4) @ RZ(t * 5 + p * 9) @ S(.05, .09, .01), rgb(q), .4) for x, v, p, q in zip(r.uniform(-.8, .8, 40), r.uniform(.5, 1.1, 40), r.uniform(0, 1, 40), ['FFD23F', 'FF7AB8', '7FE0BE', 'FFFFFF'] * 10)]
    return shot((0, 1.72, punch(u, z + .6, z)), (0, 1.60, 0), 34, t, RAY, a, hh=.05)
def s_eleven(t, u, d): return phone(t, u, 'eleven', 'happy', ('ELEVEN', 'MORE DENNIS'))
def s_door(t, u, d):
    """The front door is open, and they stand in line to the horizon."""
    lawn(); put('box', T(0, .01, -9) @ S(1.5, .02, 22), rgb('D9D4C8')); [tree(T(x, 0, z), 1.0, kind=i % 2) for i, (x, z) in enumerate(((-3, -8), (3.2, -10), (-4, -15), (4.5, -17)))]; cloud(-5, 9, -34); cloud(6, 12, -38, 1.3)
    for s in (1, -1): put('box', T(s * 1.35, 1.6, .02) @ S(1.3, 4.2, .16), rgb('F4C98B')); put('box', T(s * .74, 1.3, .06) @ S(.12, 2.8, .14), WHITE)
    put('box', T(0, 3.2, .02) @ S(2.4, 1.0, .16), rgb('F4C98B')); put('box', T(0, 2.72, .06) @ S(1.60, .12, .14), WHITE)
    for i in range(11): z = -.55 - 1.05 * i; dennis(T((.0, .22, -.22, .15, -.15)[i % 5] * (1 + .25 * i) if i else 0, 0, z), t, tag=i < 2, mouth=('open' if talk('hi', t) > .4 else 'smile') if i == 0 else 'smile', hands=((.36, 1.36 + .07 * math.sin(t * 12 + i), .16), (-.30, .74, .06)) if u > d * .55 or i == 0 else ((.30, .76, .06), (-.30, .76, .06))); i < 3 and suitcase(T(-.40, 0, z + .10) @ S(.8), rgb('8A4B22'))
    return shot((0, 1.70, 2.7 - .2 * u), (0, 1.30, -.6), 36, t, FRONT, hh=.2)
def s_no(t, u, d): rays('EE3B3B', 'FFD84A', t); q = .03 * math.sin(t * 70); you(T(q, 0, -.25), 1.0, mouth='yell', eye=1.28, brow=.9, by=14, hands=((.40, 1.52 + q, .16), (-.40, 1.52 - q, .16)), sweat=True, breath=False); return shot((0, 1.62, punch(u, 1.9, 1.15)), (0, 1.40, -.25), 34, t, RAY, .02, hh=0)
def s_more(t, u, d): return phone(t, u, 'more', 'happy', ('MORE!', 'GREAT CHOICE'), conf=True)
def couch(x=0, z=-.9, c='4F8A8A'): put('soft', T(x, .28, z) @ S(2.1, .36, .85), rgb(c)); put('soft', T(x, .72, z - .36) @ S(2.1, .90, .26), mix(rgb(c), INK, .1)); [put('soft', T(x + s * 1.05, .45, z) @ S(.24, .56, .86), mix(rgb(c), WHITE, .08)) for s in (1, -1)]
def s_trial(t, u, d):
    """He is on the couch, under them."""
    room(rgb('D9A0A0'), rgb('8E5A3A'), -2.6); couch(); b = .015 * math.sin(t * 8)
    S_ = lambda x, y, z, ry, i: dennis(T(x, y, z) @ RY(ry), t + i, hip=.62, feet=((.12, .10, .42), (-.12, .10, .42)), hands=((.18, .78, .34), (-.18, .78, .34)), yaw=-.3 * np.sign(x), look_=(-.3 * np.sign(x), .3))
    S_(.62, .02, -.80, -.2, 0); S_(-.62, .02, -.80, .2, 1); [dennis(T(x, .42 + b * (i % 2), -1.45), t + i, yaw=-x * .3) for i, x in enumerate((-.72, 0, .72))]; dennis(T(1.0, 0, -.1) @ RY(-1.0), t, hands=((.1, 1.0, .3), (-.2, 1.0, .3))); 
    you(T(0, .02, -.66), t, hip=.62, feet=((.12, .0, .42), (-.12, .0, .42)), mouth='yell' if talk('trial', t) > .35 else 'grit', eye=1.2, brow=.8, by=6, hands=((.30, 1.42, .30), (-.34, 1.30 + .06 * math.sin(t * 20), .24))); handphone(T(.30, 1.55, .40 - .66) @ RY(math.pi * .9)); return shot((0, 1.75, 2.75 - .2 * u), (0, 1.24, -.8), 36, t, DAYIN, .006, hh=.2)
def trialpic(c, n=2611):
    c.set_source_rgb(*rgb('FFFDF4')); c.paint(); c.set_source_rgb(*RED); c.rectangle(0, 0, 768, 190); c.fill(); ctext(c, 'FREE TRIAL', 384, 138, 130, WHITE); ctext(c, 'DENNIS, 7 DAYS', 384, 300, 84, INK); c.set_source_rgb(*rgb('C9C2B0')); c.set_line_width(8); c.move_to(60, 345); c.line_to(708, 345); c.stroke(); ctext(c, 'TODAY IS DAY', 384, 440, 84, rgb('6A7080')); ctext(c, f'{n:,}', 384, 660, 230, RED)
def s_paper(t, u, d): put('box', T(0, 1.4, -.5) @ S(9, 9, .1), rgb('8E5A3A')); n = int(round(lerp(7, 2611, ease(ramp(u, .08, .62)) ** 2))); n = n if u > .62 else n // 60 * 60 + 7; paper(T(0, 1.72, 0) @ RZ(.05), ('trial', n), lambda c: trialpic(c, n), .96, .92, 768); return shot((0, 1.5, punch(u, 3.8, 3.2)), (0, 1.42, 0), 34, t, RAY, hh=.1)
def s_yes(t, u, d): return phone(t, u, 'keep', 'happy', ('YES', '1 DENNIS'), '2F8A5A', '7FE0BE')
def s_nob(t, u, d): return phone(t, u, 'keep', 'happy', ('NO', '2 DENNIS'), 'B8282F', 'FF8A7A')
def s_shut(t, u, d):
    """He says nothing at all. They lean in."""
    bedroom(); sheets(); k = ease(ramp(u, .1, d)); sit(you, 0, 1.0, mouth='grit', eye=1.28, brow=1.0, by=10, breath=False, sweat=True, look_=(.8 * math.sin(u * 7), 0), hands=((.09, 1.17, .34), (-.09, 1.13, .36)))
    [sit(dennis, s * lerp(.95, .43, k), t, yaw=-s * .9, look_=(-s * .3, 0), tilt=s * .16) for s in (1, -1)]; dennis(T(0, lerp(.1, .60, k), -.72), t, nod=.25, look_=(0, .6)); return cam((0, 1.70, 2.35 - .40 * ease(u / d)), (0, 1.50, 0), 37, t, BED, hh=.03)
def s_noth(t, u, d): p = t > w('noth', 'enjoy') - .06; return phone(t, u, 'noth', 'happy', ('DENNIS', 'PREMIUM') if p else ('YOU SAID', 'NOTHING'), *(('C88A1E', 'FFE07A') if p else ('5A2AB8', 'B07AFF')), col='A8500E' if p else PHC, conf=p)
def s_hell(t, u, d): bedroom(); sheets(); [sit(dennis, s * .46, t, yaw=-s * .3, look_=(-s * .3, 0)) for s in (1, -1)]; sit(you, 0, t, mouth='open' if talk('hell', t) > .35 else 'flat', eye=1.15, brow=.6, by=8, hands=((.24, .95, .36), (-.24, .95, .36)), yaw=.15 * ramp(u, d - .4, d - .2), look_=(.6 * ramp(u, d - .4, d - .2), 0)); return shot((0, 1.62, punch(u, 1.9, 1.5)), (0, 1.40, 0), 36, t, BED, hh=.1)
def s_prem(t, u, d):
    """Dennis Premium comes down from the ceiling. He wears a sleep mask."""
    rays('B8761A', 'FFE07A', t * .6); y = lerp(1.3, 0, out(u / .55)); H_ = dennis(T(0, y, -.35), t, gold=True, tag=False, mouth='open' if talk('watch', t) > .4 else 'smile', hands=((.42, 1.05 + y * .3, .20), (-.42, 1.05 + y * .3, .20)), yaw=.18, tilt=.06); r = np.random.default_rng(5); [put('rock', T(x, yy, -.1 + .3 * z) @ RZ(t * 3) @ S(.05 * (.5 + .5 * math.sin(t * 8 + x * 9)) + .008), WHITE, 1) for x, yy, z in zip(r.uniform(-.75, .75, 16), r.uniform(.7, 2.4, 16), r.uniform(0, 1, 16))]; return shot((0, 1.62, 2.35 - .30 * ease(u / d)), (0, 1.36, -.35), 34, t, dict(RAY, sunc=(.52, .44, .26)), hh=.1)
def nightbed(t, m, **k):
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('4A3A5A')); put('soft', T(0, .30, .1) @ S(1.25, .5, 2.3), WHITE); put('soft', T(0, .60, -.62) @ S(.80, .16, .48), rgb('DDE4F6')); put('soft', T(0, .58, .55) @ S(1.30, .20, 1.45), rgb('E0563F')); put('soft', T(0, .68, -.13) @ S(1.30, .10, .18), WHITE)
    H_ = T(0, .74, -.52) @ RX(-math.pi / 2) @ RY(0); head_you(H_, 1.0, 10, 1.28, k.get('look_', (0, 0)), m, False); [put('ball', T(s * .24, .74, -.10) @ S(.07), SKIN) for s in (1, -1)]
    for i in range(9): a = -math.pi / 2 + (i - 4) * .62; x, z = 1.02 * math.cos(a), -.05 - 0 + 1.32 * math.sin(a) + .15; dennis(T(x, 0, z) @ RY(math.atan2(-x, -.45 - z)) @ S(.95), t + i, lean=.34, nod=.45, eye=1.1, look_=(0, .5), tag=False)
def s_watch(t, u, d):
    """What he sees when he lies on his back: the ceiling, and all of them."""
    put('box', T(0, 1.6, -1.5) @ S(12, 12, .1), rgb('5A629A')); k = ease(u / .5)
    for i in range(8): a = i * math.pi / 4 + .39; R_ = lerp(1.2, (.50, .86)[i % 2], k); dennis(T(0, 1.62, -.25 * (i % 2)) @ RZ(a) @ T(0, -R_ - 1.57, 0), t + i, eye=1.2, nod=.0, tilt=.05 * math.sin(t * 2 + i), hands=((.24, 1.0, .2), (-.24, 1.0, .2)), look_=(0, -.7))
    return cam((0, 1.62, 3.05 - .15 * u), (0, 1.62, 0), 36, t, dict(NIGHT, sun=(.2, .5, .9), sunc=(.50, .48, .52), ambs=(.52, .50, .58)), hh=.05, roll=.05 * math.sin(t))
def s_holy(t, u, d): nightbed(t, 'open' if talk('holy', t) > .3 else 'flat', look_=(clamp(math.sin(u * 6) * 1.3, -1, 1), 0)); return cam((0, 2.35, -.15), (0, .74, -.45), 38, t, NIGHT, hh=.02)
def s_human(t, u, d): rays('EE3B3B', 'FF9A3A', t); q = .02 * math.sin(t * 62); you(T(0, 0, -.25), 1.0, mouth='yell' if talk('human', t) > .3 else 'grit', eye=1.25, brow=-1.0, breath=False, hands=((.13, 1.20 + q, .42), (-.13, 1.20 - q, .42)), sweat=True); handphone(T(0, 1.20 + q, .24) @ RY(math.pi) @ S(1.15)); return shot((0, 1.62, punch(u, 1.9, 1.40)), (0, 1.44, -.25), 34, t, RAY, .02, hh=0)
def s_conn(t, u, d): return phone(t, u, 'conn', 'hold', ('CONNECTING', 'TO A HUMAN'), '1F5FBF', '7FB8FF', '1F5FBF', int(t * 12) % 8)
def s_this(t, u, d):
    """The human sits next to him."""
    bedroom(); sheets(); k = ease(ramp(u, L['this'].t1 - (t - u) + .05, L['this'].t1 - (t - u) + .40)); H2 = sit(dennis, .34, t, mouth='open' if talk('this', t) > .35 else 'smile', yaw=-.05 - .5 * k, look_=(-.3 * k, 0), hands=((.26, .85, .30), (-.22, .85, .30))); headset(H2); sit(you, -.30, t, eye=lerp(1.0, 1.28, k), brow=.9, by=8, mouth='flat', yaw=.95 * k, look_=(.5 * k + (0 if k else .0), 0), breath=False, hands=((.18, 1.32, .10), (-.24, .82, .28))); handphone(T(-.08, 1.40, .10) @ RY(1.3)); return shot((0, 1.62, 2.35 - .10 * u), (0, 1.36, 0), 40, t, BED, hh=.05)
def s_press(t, u, d): bedroom(); sheets(); k = ramp(u, .55, .8); [sit(dennis, s * .47, t, yaw=-s * .4, look_=(-s * .3, 0), mouth='sad' if k else 'smile', eye=1.1, brow=1.0 if k else 0) for s in (1, -1)]; sit(you, 0, t, mouth='grin' if k else 'open', eye=1.15, brow=.5, by=10, hands=((.12, 1.02, .42), (-.12, 1.02, .42))); handphone(T(0, 1.10, .52) @ RX(-.6) @ RY(math.pi)); return shot((0, 1.64, 2.0 - .28 * ease(u / d)), (0, 1.40, 0), 36, t, BED, hh=.1)
def s_finger(t, u, d):
    """The one, and a finger on its way."""
    k = lerp(1.0, .16, ease(u / d)); put('box', T(0, 1.4, -.3) @ S(9, 9, .1), rgb('27335C')); put('soft', T(0, 1.6, 0) @ S(1.5, 2.6, .12), INK); K.pic('keys', lambda c: (c.set_source_rgb(*rgb(PHC)), c.paint(), [(c.arc(120 + 200 * (i % 3), 330 + 220 * (i // 3), 86, 0, 7), c.set_source_rgb(*(GOLD if i == 0 else mix(rgb(PHC), WHITE, .25))), c.fill(), ctext(c, str(i + 1), 120 + 200 * (i % 3), 368 + 220 * (i // 3), 110, INK if i == 0 else WHITE)) for i in range(9)], ctext(c, 'CANCEL DENNIS', 320, 160, 78, WHITE)), T(0, 1.6, .065) @ S(1.36, 2.34, 1), 640, 1100, .8)
    M = T(-.42 + .25 * k, 2.02 - .35 * k, .06 + k * .7) @ RX(-.0); put('cyl', along(at(M, (0, 0, .06)), at(M, (.42, -1.1, 1.2)), .10), SKIN); put('ball', M @ T(0, 0, .06) @ S(.10), SKIN); put('ball', M @ T(-.01, .035, .0) @ S(.05, .04, .05), rgb('FFDCC4')); return shot((0, 1.60, 4.3 - .5 * ease(u / d)), (-.05, 1.42, 0), 36, t, RAY, hh=.15)
def s_what(t, u, d): return phone(t, u, 'what', 'smug', ('TO CANCEL', 'GREG, SAY'), '8A1F1F', 'EE5A3A', 'B8282F', z=2.7)
def s_wh(t, u, d): put('box', T(0, 1.6, -1.2) @ S(9, 6, .1), rgb('F2EDE0')); H_ = you(T(0, 0, -.25), 1.0, mouth='open' if L['wh'].t0 + .05 < t < L['wh'].t1 - .1 else 'flat', eye=1.0 if t < L['wh'].t1 + .12 else 1.28, brow=.4 if t < L['wh'].t1 + .12 else 1.0, by=0 if t < L['wh'].t1 + .12 else 10, breath=False, tilt=.12 if t < L['wh'].t1 + .12 else 0); return cam((0, 1.62, 1.12), (0, 1.42, -.25), 34, t, DAYIN, hh=.02)
def s_gone(t, u, d): return phone(t, u, 'gone', 'smug', ('GREG', 'CANCELED'), '8A1F1F', 'EE5A3A', 'B8282F', conf=True, a=.01)
UNDER = rgb('F4F1EA')
def s_carry(t, u, d):
    """Four of them carry him out of the house. One already has the robe."""
    yard(night_=True); z = lerp(-3.2, -1.1, u / d); b = .05 * abs(math.sin(t * 9)); [dennis(T(x, 0, z + dz), t + i, feet=FEET(t * 9 + i, .20, .10), hands=((.16, 1.86 + b, .05), (-.16, 1.86 + b, .05))) for i, (x, dz) in enumerate(((-.62, .15), (.62, .15), (-.62, -.5), (.62, -.5)))]
    G_ = T(.84, 1.98 + b, z - .10) @ RZ(math.pi / 2); you(G_, t, robe=UNDER, mouth='yell', eye=1.28, brow=1.0, by=10, feet=((.16, .05 * math.sin(t * 20), .10), (-.12, -.05 * math.sin(t * 20), .2)), hands=((.40, 1.60, .20 * math.sin(t * 18)), (-.36, 1.55, .3)), yaw=0, nod=0, tilt=-.3); return shot((0, 1.85, 3.1), (0, 1.42, z), 42, t, dict(DARK, ambs=(.36, .40, .60), ambg=(.24, .26, .42), sunc=(.40, .46, .70)), .006, hh=.3)
OUTL = dict(DARK, ambs=(.52, .52, .66), ambg=(.36, .34, .44), sun=(.3, .6, .85), sunc=(.48, .44, .48))
def s_bull(t, u, d): yard(night_=True); q = .02 * math.sin(t * 50); r = t > w('bull', "that's") - .05; you(T(0, 0, -.6), t, robe=UNDER, mouth='yell' if talk('bull', t) > .35 else 'grit', eye=1.2, brow=-1.0, hands=((.30, 1.42 + q, .55), (-.32, 1.0, .2)) if r else ((.38, 1.45 + q, .2), (-.38, 1.45 - q, .2)), yaw=.15 if r else 0); return shot((0, 1.62, punch(u, 2.3, 1.7)), (0, 1.36, -.6), 34, t, OUTL, .012, hh=.1)
def s_end(t, u, d):
    """His own front door. His own robe. Not him."""
    put('box', T(0, -.05, 0) @ S(30, .1, 30), rgb('8E5A3A')); put('box', T(0, 2, -3.2) @ S(9, 6, .1), rgb('F4C98B')); [dennis(T(x, .10 * abs(math.sin(t * 7 + i)), z), t + i, tag=False, hands=((.30, 1.75, .1), (-.30, 1.75, .1)), mouth='grin', hat=None) for i, (x, z) in enumerate(((-.62, -2.2), (.0, -2.6), (.62, -2.2), (-.32, -2.8), (.34, -2.9)))]; r = np.random.default_rng(3); [put('box', T(x, 3.0 - ((t * v + p) % 1) * 2.6, -1.6) @ RZ(t * 5 + p * 9) @ S(.05, .08, .01), rgb(q), .4) for x, v, p, q in zip(r.uniform(-.8, .8, 26), r.uniform(.3, .7, 26), r.uniform(0, 1, 26), ['FFD23F', 'FF7AB8', '7FE0BE', 'FFFFFF'] * 7)]
    for s in (1, -1): put('box', T(s * 1.35, 1.6, .02) @ S(1.3, 4.2, .16), rgb('FFD98A')); put('box', T(s * .74, 1.3, .06) @ S(.12, 2.8, .14), WHITE)
    put('box', T(0, 3.2, .02) @ S(2.4, 1.0, .16), rgb('FFD98A')); put('box', T(0, 2.72, .06) @ S(1.60, .12, .14), WHITE)
    M = T(0, 0, -.30); sip = t > L['end'].t1 + .22; tk = talk('end', t) > .4
    H_ = robedennis(M, t, mouth='open' if tk else 'smile', eye=1.2, brow=.2, hands=((.24, 1.36 if sip else 1.12, .30), (-.34, 1.42 + .08 * math.sin(t * 12) if not sip else .8, .16)), breath=True); mug(T(.24, (1.42 if sip else 1.18), .06))
    return shot((0, 1.66, 2.35 - .25 * ease(u / d)), (0, 1.36, -.3), 35, t, dict(OUTL, ambs=(.66, .60, .56), ambg=(.46, .40, .38)), hh=.1)
WIDE.update(s_open=1.12, s_cancel=1.05, s_trial=1.12, s_watch=1.1, s_this=1.12, s_carry=1.1)
o = lambda k: L[k].t0 - .04
SHOTS_ = [(0, s_open), (o('cancel'), s_cancel), (o('eleven'), s_eleven), (o('hi') - .14, s_door), (o('no'), s_no), (o('more'), s_more), (o('trial'), s_trial), (w('trial', 'for') - .06, s_paper), (o('keep'), s_yes), (w('keep', 'keep', 1) - .20, s_nob), (L['keep'].t1 + .08, s_shut), (o('noth'), s_noth), (o('hell'), s_hell), (L['hell'].t1 + .28, s_prem), (L['watch'].t1 + .16, s_watch), (o('holy') - .06, s_holy), (o('human'), s_human), (o('conn'), s_conn), (o('this') - .10, s_this), (o('press'), s_press), (w('press', 'press') - .08, s_finger), (o('what') - .04, s_what), (o('wh'), s_wh), (o('gone'), s_gone), (L['gone'].t1 + .10, s_carry), (o('bull'), s_bull), (o('end') - .30, s_end)]
def clock(f):
    def g(t, u, d): TN[0] = t; return f(t, u, d)
    g.__name__ = f.__name__; return g
play([(a, clock(f)) for a, f in SHOTS_], TOTAL)
if __name__ == '__main__': main('gg10')
