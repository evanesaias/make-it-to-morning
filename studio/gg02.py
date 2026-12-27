"""GG02, "The Chirp": a smoke alarm beeps, a house has to go. python3 gg02.py sheet | shot out.jpg s_bed .1,.5 | at out.jpg 1.2 3 | names"""
from gg_folk import *
from gg_base import *
PLAN = [('hook', .74, .10), ('bat', .06, .86), ('new', .06, .82), ('ceil', .06, .95), ('fire', .04, 1.00), ('none', 0, 1.36), ('pers', .06, .66), ('house', .06, .78), ('ins', .05, 1.02), ('des', .06, .14), ('happy', .06, 1.75), ('end', .52, 1.30)]
L, TOTAL = timeline('gg02', PLAN, 0); TOTAL = round(TOTAL * 30) / 30; hook, bat, new, ceil, fire, none, pers, house_, ins, des, happy, end = [L[k] for k, _, _ in PLAN]
BEEP = [.16, bat.t1 + .34, new.t1 + .30, ceil.t1 + .40, none.t1 + .84, pers.t1 + .20, house_.t1 + .28, ins.t1 + .34, happy.t1 + 1.42]
CH += caption_chunks(L); CH += [dict(words=[('*BEEP*', b, b + .3)], who='narrator', key='beep', t0=b, t1=b + .46) for b in BEEP]; CH.sort(key=lambda c: c['t0'])
for a, b in zip(CH, CH[1:]): a['t1'] = min(a['t1'], b['t0'])
COL['*BEEP*'] = rgb('FF5A4A'); HOT |= {'3 AM,', 'SMOKE', 'ALARM.', '3', 'AM,', 'FORTY', 'BATTERY.', 'NEW', 'SH*T', 'CEILING.', 'FIRE', 'DEPARTMENT.', 'FOUR', 'THIRTY-NINE', 'NOTHING.', 'PERSONAL.', 'NOON,', 'TUESDAY,', 'WALLS.', 'G*DDAMN', 'HOUSE.', 'FIRE.', 'BEEP.', 'DESERT,', 'HAPPIEST', 'F*CKING', 'POCKET.'}
def on(t): return max([math.exp(-max(0, t - b - .10) * 14) for b in BEEP if b <= t < b + .6] + [0])
def since(t, b): return clamp((t - b) / .10)
NIGHT = dict(sun=(-.35, .45, .85), sunc=(.62, .56, .56), ambs=(.34, .36, .52), ambg=(.26, .25, .38), low=rgb('2B3C78'), high=rgb('0D1438'), fogd=0)
LAMP = dict(sun=(.35, .40, .85), sunc=(.62, .54, .42), ambs=(.62, .58, .58), ambg=(.60, .55, .54), low=rgb('F3E3CC'), high=rgb('E9CFAE'), fogd=0)
DAYL = dict(sun=(.40, .75, .85)); WALL, FLOOR = rgb('6F9FD8'), rgb('B9794A')
def G(M, t, pk=1.0, glow=0.0, **k):
    """Greg with the pocket. pk: 0 empty, 1 the old alarm is in it."""
    H_ = you(M, t, **k); B = M @ T(0, k.get('hip', .80), 0) @ RX(k.get('lean', 0)) @ T(.115, -.13, .212) @ RY(.42) @ RX(-.08); D = mix(ROBE, INK, .18)
    if pk > 0: A = B @ T(0, .040 + .03 * (glow > 0), -.012) @ RX(-math.pi / 2) @ S(.52); put('cyl20', A @ T(0, -.02, 0) @ S(.17, .07, .17), rgb('F4F1EA')); q = max(on(t), glow); put('ball', A @ T(.06, -.075, -.09) @ S(.036), mix(rgb('7A1A1A'), rgb('FF3020'), q), .3 + .7 * q); K.pic('halo', halo, A @ T(.06, -.14, -.09) @ RX(math.pi / 2) @ S(1.1 * glow, 1.1 * glow, 1), 256, 256, 1) if glow else None
    put('soft', B @ T(0, 0, .012) @ S(.185, .17, .05), D); put('soft', B @ T(0, .082, .016) @ S(.200, .026, .06), mix(ROBE, WHITE, .25)); return H_
def bedroom(ceiling=True, night=True, alarm=1, wall=WALL, hole=False):
    room(wall, FLOOR); W_ = T(-1.75, 1.75, -2.94); put('soft', W_ @ S(1.1, 1.3, .08), WHITE); put('box', W_ @ T(0, 0, .03) @ S(.92, 1.12, .05), rgb('1B2658') if night else rgb('A9DDF6'), .7); put('box', W_ @ T(0, 0, .06) @ S(.05, 1.12, .04), WHITE); put('box', W_ @ T(0, 0, .06) @ S(.92, .05, .04), WHITE)
    if night: put('ball2', W_ @ T(.22, .28, .05) @ S(.13, .13, .02), rgb('FFF6D0'), 1)
    if ceiling: put('box', T(0, 2.60, -.4) @ S(12, .10, 5.4), rgb('E8E4DA'))
    if alarm: smokealarm(T(0, 2.55, -.9), 0 if alarm > 1 else on(NOWT[0]), alarm > 1)
NOWT = [0.0]
def stand_bed(): bed(T(0, 0, -2.85))
def clockbox(M, s='3:00', e=1.0): put('soft', M @ T(0, .11, 0) @ S(.46, .24, .18), rgb('3A3048')); K.pic(('clk', s), lambda c: (c.set_source_rgb(*rgb('1A0E14')), c.paint(), ctext(c, s, 256, 170, 170, rgb('FF4A3A'))), M @ T(0, .11, .095) @ S(.42, .19, 1), 512, 232, e)
# ---------- shots ----------
def s_bed(t, u, d):
    NOWT[0] = t; k = since(t, BEEP[0]); put('box', T(0, 0, -.35) @ S(6, 6, .1), rgb('DDE4F4')); put('soft', T(0, .12, -.16) @ S(1.05, .78, .30), WHITE); head_you(T(0, .10, .10) @ RZ(.05), brow=.7 * k, by=int(14 * k), eye=1.25 * k, look_=(0, -.25 * k), mouth='flat', t=1); put('soft', T(0, -.66, .14) @ S(2.6, .96, .34), rgb('E0563F')); put('soft', T(0, -.24, .18) @ S(2.6, .18, .36), rgb('F6D9CF')); [put('ball', T(s * .26, -.19, .36) @ S(.075, .06, .06), SKIN) for s in (1, -1)]
    return cam((0, .02, 2.55 - .35 * ease(u / d)), (0, -.02, 0), 34, t, dict(NIGHT, sun=(-.3, .5, .8), lampp=(.7, 1.2, 1.2), lampc=(.55 * on(t), .08 * on(t), .06 * on(t)), lampr=4), hh=.3)
def s_alarm(t, u, d): NOWT[0] = t; bedroom(alarm=1); return cam((.10, 1.50, -.10 - .12 * u), (0, 2.50, -.86), 34, t, dict(NIGHT, sun=(-.3, -.6, .6), ambg=(.50, .50, .64)))
def s_clock(t, u, d):
    bedroom(alarm=0); stand_bed(); put('soft', T(.42, .30, -1.2) @ S(.8, .60, .5), WOOD); clockbox(T(.10, .60, -1.10) @ RY(-.05), e=.9); H_ = T(-.24, 1.10, -1.95) @ RY(.55) @ RZ(.25); put('soft', T(-.26, .92, -2.1) @ RZ(.10) @ S(.8, .32, .4), WHITE); head_you(H_, brow=-.5, eye=.6, look_=(.7, -.2), mouth='flat', t=1); return cam((.02, 1.0, 1.0 - .15 * u), (.0, .76, -1.4), 34, t, dict(NIGHT, lampp=(.26, .75, -.7), lampc=(.9, .15, .1), lampr=2.0))
def s_forty(t, u, d):
    NOWT[0] = t; bedroom(alarm=1); stand_bed(); you(T(0, 0, -2.45), t, hip=.66, feet=((.12, .40, .95), (-.12, .40, .95)), hands=((.16, .76, .42), (-.16, .76, .42)), brow=.3, eye=.55, mouth='flat', look_=(0, .8), nod=-.18); put('soft', T(0, .62, -1.40) @ S(1.5, .20, 1.5), rgb('E0563F')); return cam((0, 1.45, 2.6 - .35 * u), (0, 1.55, -2), 40, t, dict(NIGHT, lampp=(-1.4, 2.2, -1.5), lampc=(.75, .70, .72), lampr=6))
def s_batt(t, u, d):
    NOWT[0] = t; bedroom(alarm=1); chair(T(0, 0, -1.25)); k = ease(u / d * 1.6); y = lerp(1.45, 1.64, k); G(T(0, .49, -1.25), t, 0, hands=((.16, y, .26), (-.24, 1.02, .16)), nod=-.35, look_=(0, .7), brow=.2, mouth='smile', eye=.9); battery(T(.16, .49 + y + .12, -.98) @ RZ(.1), .8); return cam((.55, 1.45, 2.7), (.02, 1.88, -1.1), 34, t, dict(LAMP, sun=(.25, .05, .95)))
def s_smug(t, u, d):
    k = since(t, BEEP[1]); put('box', T(0, 0, -.35) @ S(6, 6, .1), rgb('DDE4F4')); put('soft', T(0, .12, -.16) @ S(1.05, .78, .30), WHITE); head_you(T(0, .10, .10) @ RZ(-.08), brow=-.5 * k, eye=.75 * k, look_=(0, .5 * k), mouth='smile' if k < .5 else 'flat', t=1); put('soft', T(0, -.66, .14) @ S(2.6, .96, .34), rgb('E0563F')); put('soft', T(0, -.24, .18) @ S(2.6, .18, .36), rgb('F6D9CF')); [put('ball', T(s * .26, -.19, .36) @ S(.075, .06, .06), SKIN) for s in (1, -1)]; q = on(t)
    return cam((0, .02, 2.45 - .15 * u), (0, -.02, 0), 34, t, dict(NIGHT, sun=(-.3, .5, .8), lampp=(.7, 1.2, 1.2), lampc=(.55 * q, .08 * q, .06 * q), lampr=4), hh=.3)
def s_down(t, u, d):
    """He takes it down and, without looking, lets it slide into the pocket."""
    bedroom(alarm=0); chair(T(0, 0, -1.25)); a = new.at(5) - .02; k = ease(ramp(t, a - .30, a + .02)); p = ease(ramp(t, a + .20, a + .52)); h = lerp3((.14, 1.66, .24), (.27, 1.36, .36), k); h = lerp3(h, (.17, .86, .30), p); M = T(0, .49, -1.25) @ RY(-.12); done = p > .98
    G(M, t, 1.0 if done else 0, hands=(h, (-.27, .82, .12)), nod=-.30 + .30 * k, look_=(.1, .8 - 1.0 * k + .5 * p), brow=-.6, eye=.85, mouth='grit' if k < .5 else 'flat')
    if not done: smokealarm(M @ T(h[0], h[1] + .10, h[2] + .03) @ RX(1.2 * p) @ S(.72 - .18 * p), 0)
    return cam((.25, 1.75, 2.85 - .1 * u), (.05, 1.88, -1.1), 34, t, dict(LAMP, sun=(.25, .05, .95)))
def boxpic(c): c.set_source_rgb(*rgb('2F6FD8')); c.paint(); ctext(c, 'MISTER', 256, 130, 130, WHITE); ctext(c, 'BEEP', 256, 250, 140, GOLD); ctext(c, 'NOW EVEN', 256, 350, 64, WHITE); ctext(c, 'LOUDER!', 256, 440, 90, rgb('FFD23F'))
def s_newone(t, u, d):
    NOWT[0] = t; k = since(t, BEEP[2]); bedroom(alarm=2); put('soft', T(-.55, 1.20, -1.8) @ S(.01), INK); chair(T(.05, 0, -1.25)); h = (-.30, 1.30, .30); M = T(.05, .49, -1.25); G(M, t, 1, hands=((.34, 1.42, .22) if k < .5 else (.30, .80, .10), h), nod=-.12, brow=.3 if k < .5 else -.5, mouth='grin' if k < .5 else 'flat', look_=(0, 0) if k < .5 else (.3, .9), eye=1.0 if k < .5 else .8)
    put('soft', M @ T(h[0], h[1] + .13, h[2] + .02) @ RZ(.08) @ S(.36, .34, .20), rgb('2F6FD8')); K.pic('buddy', boxpic, M @ T(h[0], h[1] + .13, h[2] + .125) @ RZ(.08) @ S(.34, .32, 1), 512, 480)
    if k < .5: thumb(M, (.34, 1.42, .22))
    return cam((.05, 1.75, 2.65 - .1 * u), (.02, 1.92, -1.1), 34, t, dict(LAMP, sun=(.25, .05, .95)))
def s_ear(t, u, d):
    bedroom(alarm=2); chair(T(.0, 0, -1.25)); G(T(0, .62, -1.25) @ RY(.35), t, 1, hands=((.40, 1.62, .10), (-.36, 1.66, .10)), tilt=.55, nod=-.05, look_=(-.9, .2), brow=-.4, eye=.8, mouth='flat'); put('soft', T(-.05, .55, -1.25) @ S(.5, .16, .42), rgb('B8323F')); return cam((-.25, 1.70, 2.35 - .2 * u), (-.02, 2.02, -1.1), 34, t, dict(LAMP, sun=(.2, .04, .95)))
def s_attic(t, u, d):
    k = since(t, BEEP[3]); put('box', T(0, -.10, -1) @ S(8, .1, 6), rgb('C98F55')); r = np.random.default_rng(4); [put('ball', T(x, .02, z) @ S(.34, .20, .30), mix(rgb('F7A8B8'), WHITE, q)) for x, z, q in zip(r.uniform(-2, 2, 40), r.uniform(-3, .5, 40), r.uniform(0, .5, 40)) if math.hypot(x, z) > .52]; [put('box', T(s * 1.55, 1.2, -1) @ RZ(s * .72) @ S(.12, 3.4, 6), rgb('8A5A34')) for s in (1, -1)]; [put('box', T(s * 1.35, 1.2, z) @ RZ(s * .72) @ S(.16, 3.4, .14), rgb('A06A42')) for s in (1, -1) for z in (-2.6, -1.4)]; put('box', T(0, 1, -3.4) @ S(6, 5, .1), rgb('6A4630'))
    y = back(ramp(u, .02, .30)); H_ = T(0, -.36 + .60 * y, .0) @ RZ(.05 * math.sin(t * 2)); head_you(H_, brow=.2 - .7 * k, eye=1.1, look_=(.9 * math.sin(u * 9) * (1 - k) + .0, .1 - .9 * k), mouth='flat' if k < .5 else 'grit', t=1); [put('rock', H_ @ T(*p) @ S(s), rgb('F7A8B8')) for p, s in (((.08, .33, .05), .08), ((-.12, .28, .10), .06), ((.20, -.05, .16), .05))]; [put('ball', T(s * .36, .02 + .02 * y, .26) @ S(.07), SKIN) for s in (1, -1)]
    if k > .5: put('rock', T(0, 0, 0) @ S(.01), INK)
    return cam((0, .52, 2.5 - .2 * u), (0, .26, 0), 34, t, dict(LAMP, ambs=(.42, .40, .44), ambg=(.34, .28, .28), sun=(.2, .5, .9)))
def s_truck(t, u, d):
    yard(True); put('box', T(0, .001, 0) @ S(90, .004, 60), rgb('3F8A4A')); f = math.sin(t * 14) > 0; x = lerp(-7.5, .35, out(ramp(u, 0, .45))); firetruck(T(x, .02, .2) @ RY(.55), t); G(T(-.62, 0, 4.4) @ RY(.25), t, 1, mouth='yell' if math.sin(t * 16) > 0 else 'open', brow=.6, eye=1.15, hands=((.42, 1.62 + .06 * math.sin(t * 20), .15), (-.36, 1.56, .10)), look_=(.4, 0)); return cam((-.1, 1.55, 9.6), (-.05, 1.25, 3), 34, t, dict(DARK, sunc=(.60, .60, .70), ambs=(.42, .44, .60), lampp=(1.0 if f else -.6, 2.4, 5.6), lampc=(1.0, .34, .28) if f else (.8, .6, .5), lampr=6))
def crew(t, hands, look_=(0, .6), brow=None, tilt=1.0, eye=.9):
    """Two on each side of him."""
    for i, F in enumerate(FIREMAN): person(T((-.90, -.46, .46, .90)[i], 0, -1.5 - .22 * (i in (1, 2))), t + i, hands=hands(i), look_=look_, eye=eye, brow=[-.2, .3, 0, -.4][i] if brow is None else brow, tilt=[.10, -.08, .10, -.08][i] * tilt, **F)
REST = ((.28, .78, .08), (-.28, .78, .08))
def s_four(t, u, d): bedroom(night=True, alarm=2); crew(t, lambda i: REST); G(T(0, 0, -1.25), t, 1, look_=(0, .9), nod=-.2, brow=.6, mouth='flat', hands=REST); return cam((0, 1.45, 6.1 - .3 * u), (0, 1.32, -1.5), 35, t, dict(LAMP, sun=(.25, .05, .95)))
def s_listen(t, u, d): bedroom(night=True, alarm=0); F = FIREMAN[0]; person(T(-.12, 0, -1.2) @ RY(.1), t, hands=((.33, 1.54, .10), (-.30, .76, .06)), tilt=-.22, look_=(.8, .6), eye=.75, brow=-.3, **F); person(T(.52, 0, -1.7), t + 1, hands=((.33, 1.54, .10), (-.30, .76, .06)), tilt=-.18, look_=(-.7, .6), eye=1.1, brow=.4, **FIREMAN[1]); return cam((0, 1.50, 1.55 - .25 * u), (.05, 1.52, -1.2), 34, t, dict(LAMP, sun=(.25, .05, .95)))
def s_watch(t, u, d):
    bedroom(night=True, alarm=0); a, b = fire.at(len(fire.words) - 2), fire.t1; n = int(clamp((t - STARTS[SHOTI[0]]) / (b - STARTS[SHOTI[0]] - .05)) * 39); W_ = T(0, 1.35, 0); put('cyl20', W_ @ RX(math.pi / 2) @ S(.34, .10, .34), GOLD); put('cyl20', W_ @ T(0, 0, .055) @ RX(math.pi / 2) @ S(.29, .02, .29), WHITE); put('cyl', W_ @ T(0, .38, 0) @ S(.05, .12, .05), GOLD); K.pic(('sw', n), lambda c: ctext(c, f'0:{n:02d}', 256, 312, 190, INK), W_ @ T(0, 0, .075) @ S(.50, .50, 1), 512, 512)
    [put('soft', W_ @ RZ(a_) @ T(0, .25, .07) @ S(.018, .05, .01), RED) for a_ in np.arange(0, 6.28, math.pi / 6)]; put('ball', W_ @ T(.24, -.32, -.02) @ S(.14, .16, .10), rgb('F0B48A')); put('cyl', along((.30, .98, .0), (.75, .30, .1), .11), rgb('D8A23C')); [put('cyl', W_ @ along((.18 + .02 * i, -.30 + .09 * i, .05), (.30, -.16 + .11 * i, .10), .040), rgb('F0B48A')) for i in range(3)]; return cam((0, 1.38, 2.0), (0, 1.30, 0), 34, t, dict(LAMP, sun=(.3, .4, .9)))
def s_nothing(t, u, d):
    NOWT[0] = 0; bedroom(night=True, alarm=2); s = ease(ramp(t, none.t0 - .05, none.t0 + .20)); crew(t, lambda i: ((.33, .84 + .34 * s, .22), (-.33, .84 + .34 * s, .22)), (0, .6 - .6 * s), .5 * s, s); G(T(0, 0, -1.10), t, 1, look_=(0, .9 - .9 * s), brow=.6, mouth='wobble' if s > .5 else 'flat', nod=-.2 + .2 * s, hands=REST); return cam((0, 1.45, 5.5), (0, 1.32, -1.5), 35, t, dict(LAMP, sun=(.25, .05, .95)))
def s_leave(t, u, d):
    k = since(t, BEEP[4]); room(WALL, FLOOR); o = 1 - ease(ramp(u, .10, .32)); put('soft', T(.28, 1.20, -2.92) @ S(1.24, 2.45, .10), WHITE); put('box', T(.28, 1.18, -2.88) @ S(1.04, 2.28, .06), rgb('0D1438')); D = T(-.24, 0, -2.84) @ RY(-1.3 * o); put('soft', D @ T(.52, 1.18, 0) @ S(1.02, 2.26, .07), rgb('3F6FD8')); put('ball', D @ T(.90, 1.12, .07) @ S(.05), GOLD)
    if o > .3: person(T(.45, 0, -3.35), t, yaw=math.pi, **FIREMAN[3])
    G(T(-.16, 0, -1.15) @ RY(-.05), t, 1, hands=((.36, 1.40 + .06 * math.sin(t * 16), .15) if k < .5 else (.30, .80, .08), (-.30, .78, .06)), mouth='smile' if k < .5 else 'grit', brow=.4 if k < .5 else -.9, eye=1.0 if k < .5 else 1.15, look_=(0, 0)); return cam((.02, 1.45, 2.3 - .75 * ease(ramp(t, BEEP[4], BEEP[4] + .35))), (-.04, 1.42 - .02 * k, -1.3), 34, t, dict(LAMP, sun=(.3, .4, .9)))
def s_personal(t, u, d): room(rgb('B5483F'), FLOOR); k = back(ramp(u, .02, .30)); G(T(-.05, 0, -1.3), t, 1, hands=((.22, 1.28, .20), (-.32, .78, .10)), brow=-1.0, eye=.75, mouth='grit', nod=.12); sledge(T(.20, 1.02, -1.06) @ RZ(-.50 * k) @ RX(-.35)); return cam((.10, .85, 1.75 - .2 * u), (.05, 1.32, -1.3), 38, t, dict(LAMP, sun=(.8, .1, .6), sunc=(1.0, .62, .42), ambs=(.60, .52, .54), ambg=(.50, .42, .42)))
def rubble(n, seed, x=(-3, 3), z=(-3, 2), keep=None, col=None):
    r = np.random.default_rng(seed)
    for a, b, s, q, c in zip(r.uniform(*x, n), r.uniform(*z, n), r.uniform(.10, .34, n), r.uniform(0, 6, n), r.integers(0, 4, n)):
        if keep and math.hypot(a - keep[0], b - keep[1]) < keep[2]: continue
        put(('box', 'rock', 'soft', 'box')[c], T(a, s * .3, b) @ RY(q) @ RX(q * .3) @ S(s, s * .7, s * (.3 if c == 0 else 1)), [WHITE, rgb('BBD8F2'), WALL, WOOD][c])
def shell(h=2.6):
    """The house without a lid: three walls and the furniture."""
    lawn(GRASS); put('box', T(0, .03, -1) @ S(5.6, .08, 5.0), FLOOR)
    if h > 0: put('box', T(0, h / 2, -3.4) @ S(5.6, h, .16), WALL); [put('box', T(s * 2.8, h / 2, -1) @ S(.16, h, 5.0), WALL) for s in (1, -1)]
    bed(T(-.95, .05, -3.2)); put('soft', T(.35, .35, -3.0) @ S(.6, .6, .5), WOOD); clockbox(T(.35, .66, -2.9), '12:00', .8); chair(T(1.7, .06, -2.4) @ RY(-.4))
def s_noceil(t, u, d): shell(); rubble(34, 5, (-2.5, 2.5), (-2.8, 1.2), (.35, -.9, .75)); G(T(.35, .06, -.9), t, 1, nod=-.75, look_=(0, .3), eye=.9, brow=-.6, mouth='grit', hands=((.30, 1.10, .25), (-.32, .80, .1))); sledge(T(.66, .65, -.65) @ RZ(-.5) @ RX(.2)); return cam((.45, 3.0 - .1 * u, 6.3), (.15, 1.38, -1.3), 35, t, dict(DAYL, sun=(.3, .95, .45)))
def s_nowalls(t, u, d):
    k = since(t, BEEP[5]); field(); lay(); rubble(26, 9, (-3.0, 2.6), (-2.6, 1.4), (-.1, -.2, .8)); bed(T(-.98, .05, -3.0)); put('soft', T(.55, .38, -2.7) @ S(.6, .6, .5), WOOD); clockbox(T(.55, .68, -2.6), '9:15', .8); cat(T(-1.0, .72, -1.6) @ RY(.3), t, eye=.45, pearls=False)
    G(T(.10, .06, -.3), t, 1, hands=((.28, 1.0, .25), (-.32, .78, .10)), brow=-.7, eye=.8 + .35 * k, mouth='grit' if k > .5 else 'flat', look_=(-.8 * math.sin(u * 5) * (1 - k), 0)); sledge(T(.38, .05, -.02) @ RZ(.05)); return cam((-.1, 1.95, 5.6 - .3 * u), (-.22, .98, -.8), 36, t, DAYL)
def lay(): put('box', T(-.2, .03, -1) @ S(5.6, .08, 5.0), FLOOR); [put('box', T(-2.8 + .5 * i, .075, -1) @ S(.02, .01, 5.0), mix(FLOOR, INK, .2)) for i in range(11)]
def field():
    lawn(GRASS); put('box', T(0, .012, -1.5) @ S(6.4, .05, 6.0), rgb('9A6A44')); house(T(8.2, 0, -8), rgb('BBD8F2'), rgb('4B5A7A'), RED); house(T(-9.4, 0, -8.5), rgb('F6B7B0'), rgb('7A5A8A')); tree(T(-4.4, 0, -6)); tree(T(4.0, 0, -7), .85, rgb('57B04A')); tree(T(-1, 0, -15), 1.6, kind=1); fence(-5.4, 3.0, 3.4, along_z=True); cloud(-6, 11, -34, 1.1); cloud(7, 14, -38, 1.4); cloud(0, 20, -42, 1.0); tufts(-7, 7, 1.8, 5, 60, GRASS, 3); put('box', T(-1.4, .5, 1.9) @ S(.08, 1.0, .08), WOOD); put('soft', T(-1.4, 1.08, 1.95) @ S(.26, .24, .42), rgb('4F7FD0'))
def lonedoor(M, k=0.0): [put('box', M @ T(s * .56, 1.1, 0) @ S(.12, 2.3, .14), WHITE) for s in (1, -1)]; put('box', M @ T(0, 2.25, 0) @ S(1.24, .12, .14), WHITE); D = M @ T(-.5, 0, 0) @ RY(-k); put('box', D @ T(.5, 1.08, 0) @ S(.98, 2.10, .07), rgb('3F6FD8')); put('ball', D @ T(.88, 1.0, .07) @ S(.05), GOLD)
def s_nohouse(t, u, d):
    k = since(t, BEEP[6]); field(); rubble(16, 12, (-2.6, 2.6), (-4, .8), (0, 0, 1.0)); lonedoor(T(-.42, .02, -1.2)); dog(T(2.6, 0, 1.0) @ RY(-1.1), t, eye=1.1, brow=.5) ; G(T(.42, .02, .3) @ RY(-.05), t, 1, hands=((.34, .80, .10), (-.34, .80, .10)), feet=((.14, 0, 0), (-.14, 0, 0)), brow=.2 - 1.0 * k, eye=.65 + .6 * k, mouth='smile' if k < .5 else 'wobble', look_=(0, 0)); return cam((.05, 1.55, 6.7 - .35 * u), (.0, 1.02, -.5), 35, t, DAYL)
def boardfile(M, key, draw): put('soft', M @ S(.42, .56, .025), WOOD_D); K.pic(key, draw, M @ T(0, -.01, .016) @ S(.37, .49, 1), 480, 640); put('soft', M @ T(0, .27, .02) @ S(.16, .05, .03), METAL)
def s_insure(t, u, d):
    field(); rubble(16, 12, (-2.6, 2.6), (-4, .8), (0, 0, 1.0)); lonedoor(T(-.95, .02, -2.2)); w = math.sin(t * 16) > 0 and t < ins.at(9) + .3; M = T(.40, .02, 0) @ RY(-.65); person(M, t, hands=((.16, 1.08, .32), (-.14, 1.00, .34)), mouth='open' if w else 'flat', brow=.3, look_=(-.4, 0), **INSURER); boardfile(M @ T(.02, 1.14, .36) @ RX(-.35) @ RY(math.pi), 'cb', lambda c: (c.set_source_rgb(1, 1, 1), c.paint())); G(T(-.44, .02, .20) @ RY(.45), t, 1, brow=.5, look_=(.5, 0), mouth='flat'); return cam((0, 1.50, 5.3 - .2 * u), (0, 1.12, 0), 34, t, DAYL)
def form(n):
    def d(c):
        c.set_source_rgb(*rgb('FFF6DF')); c.paint(); ctext(c, 'CAUSE OF LOSS', 240, 84, 60, INK); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i, s in enumerate(('FIRE', 'FLOOD', 'WIND', 'BEEP')):
            y = 176 + 92 * i; hand = i == 3
            if hand and n < 2: continue
            c.set_source_rgb(*INK); c.set_line_width(10); c.rectangle(60, y - 56, 60, 60); c.stroke(); c.select_font_face(FONT); c.set_font_size(78); c.move_to(160, y); c.set_source_rgb(*(RED if hand else INK)); c.show_text(s)
        if n >= 1: c.set_source_rgb(*RED); c.set_line_width(14); c.move_to(150, 148); c.line_to(330, 148); c.stroke()
        if n >= 3: c.set_source_rgb(*RED); c.set_line_width(18); c.move_to(64, 416); c.line_to(88, 444); c.line_to(140, 378); c.stroke()
    return d
def s_form(t, u, d):
    put('box', T(0, -.05, 0) @ S(20, .1, 20), rgb('9A6A44')); n = 0 if t < ins.at(12) else 1 if t < ins.at(16) - .10 else 2 if t < ins.t1 - .06 else 3; M = T(0, .10, 0) @ RX(-math.pi / 2) @ RZ(.03) @ S(2.2); put('soft', M @ S(.44, .58, .025), WOOD_D); K.pic(('form', n), form(n), M @ T(0, -.01, .016) @ S(.40, .533, 1), 480, 640); put('soft', M @ T(0, .275, .02) @ S(.16, .05, .03), METAL); P = [(.35, .16, -.10), (.18, .16, -.30), (.24, .16, .10), (-.12, .16, .10)][n]; j = .02 * math.sin(t * 30); put('cyl', along((P[0] + j, P[1], P[2]), (P[0] + .20, .52, P[2] + .32), .025), rgb('2F6FD8')); put('ball', T(P[0] + .16, .42, P[2] + .26) @ S(.10, .09, .10), rgb('EBB58E')); put('cyl', along((P[0] + .18, .42, P[2] + .30), (P[0] + .6, .7, 1.5), .10), rgb('6A6F86')); return cam((0, 2.45, .75), (0, 0, .12), 36, t, dict(ROOM, sun=(.3, 1, .3)), hh=.5)
def s_both(t, u, d):
    k = since(t, BEEP[7]); field(); rubble(16, 12, (-2.6, 2.6), (-4, .8), (0, 0, 1.0)); q = ease(ramp(t, BEEP[7] + .22, BEEP[7] + .36)); person(T(.42, .02, .1) @ RY(-.25), t, hands=((.20, 1.00, .30), (-.16, .98, .32)), mouth='flat', brow=.2 + .5 * q, eye=1.0, look_=(-1.0 * q, -1.0 * q), nod=.12 * q, yaw=-.25 * q, **INSURER); G(T(-.38, .02, .25) @ RY(.1), t, 1, brow=.2 - .9 * k, eye=.85 + .4 * k, look_=(.0, .95 * k), nod=-.12 * k, mouth='flat' if k < .5 else 'grit'); return cam((0, 1.40, 4.7 - .3 * u), (.0, 1.10, 0), 34, t, DAYL)
SAND = rgb('E9B872')
def desert(night=0.0):
    lawn(mix(SAND, rgb('5A5A8A'), .6 * night)); [put('taper', T(x, h / 2, z) @ RY(x) @ S(w, h, w * .8), mix(rgb('C8643F'), rgb('3A3560'), .75 * night)) for x, z, w, h in ((-13, -40, 12, 8), (10, -46, 15, 10), (24, -42, 10, 6), (-28, -44, 12, 7))]; cactus(T(-1.7, 0, -4.2)); cactus(T(3.6, 0, -9), 1.4); cactus(T(-5.4, 0, -12), 1.3); r = np.random.default_rng(6); [put('rock', T(x, .05, z) @ RY(x) @ S(s), mix(rgb('B5794A'), rgb('3A3560'), .6 * night)) for x, z, s in zip(r.uniform(-5, 5, 26), r.uniform(-9, 2, 26), r.uniform(.05, .20, 26)) if abs(x) > .8]
DUSK = dict(sun=(-.5, .35, .7), sunc=(1.0, .62, .38), ambs=(.56, .44, .52), ambg=(.42, .32, .32), low=rgb('FFC98A'), high=rgb('E0708A'), fogd=.006); DESD = dict(sun=(.40, .75, .85), low=rgb('FBE6C0'), high=rgb('58B4EE'), fogd=.006); DESN = dict(sun=(-.45, .6, .65), sunc=(.66, .62, .66), ambs=(.36, .38, .54), ambg=(.26, .25, .36), low=rgb('3A3A80'), high=rgb('0A0F30'), fogd=.004)
def seat(M, t, **k): lawnchair(M); G(M @ T(0, 0, -.02), t, 1, hip=.44, feet=((.13, 0, .42), (-.13, 0, .42)), hands=k.pop('hands', ((.32, .62, .20), (-.32, .62, .20))), **k)
def s_desert(t, u, d):
    desert(); k = u / d; put('box', T(0, .01, 2.2) @ S(60, .02, 2.2), rgb('6A6470')); M = T(lerp(-.25, .05, k), 0, .2) @ RY(.35); j = .02 * abs(math.sin(t * 9)); G(M @ T(0, j, 0), t, 1, hands=((.33, 1.66, .02), (-.33, 1.66, .02)), feet=FEET(t * 9, .16, .07), brow=.1, mouth='flat', eye=.75, look_=(.2, 0)); lawnchair(M @ T(0, 2.22 + j, 0) @ RY(math.pi) @ RX(math.pi - .1)); return cam((0, 1.45, 5.7), (0, 1.38, 0), 35, t, DESD)
def milepic(c): c.set_source_rgb(*rgb('2E8B57')); c.paint(); c.set_source_rgb(*WHITE); c.set_line_width(14); c.rectangle(20, 20, 728, 472); c.stroke(); ctext(c, 'NEXT BATTERY', 384, 170, 104, WHITE); ctext(c, '200 MILES', 384, 370, 140, WHITE)
def s_sign(t, u, d):
    desert(); put('box', T(0, .01, -6) @ S(3.2, .02, 60), rgb('6A6470')); [put('box', T(0, .03, -30 + 3 * i) @ S(.12, .02, 1.2), GOLD) for i in range(12)]; [put('box', T(.1 + s * .55, .9, -.2) @ S(.08, 1.8, .08), METAL) for s in (1, -1)]; put('soft', T(.1, 1.75, -.14) @ S(1.62, 1.12, .06), METAL); K.pic('mile', milepic, T(.1, 1.75, -.10) @ S(1.56, 1.04, 1), 768, 512); put('ball', T(.72, 2.42, -.14) @ S(.12, .14, .16), rgb('3A3038')); put('ball', T(.72, 2.60, -.04) @ S(.08), rgb('E0705A')); put('cone', T(.72, 2.58, .07) @ RX(math.pi / 2) @ S(.03, .10, .03), GOLD); return cam((-.05, 1.05, 6.0 - .45 * u), (.10, 1.36, -.2), 34, t, DESD)
def s_settle(t, u, d):
    k = ease(ramp(u, .12, .34)); q = shk(u, .34, .05) if u > .34 else 0; desert(); M = T(0, 0, .3); lawnchair(M); G(M @ T(0, 0, .16 * (1 - k)), t, 1, hip=.78 - .34 * k + q, feet=((.13, 0, .30 + .12 * k), (-.13, 0, .30 + .12 * k)), hands=((.32, .92 - .30 * k, .20), (-.32, .92 - .30 * k, .20)), mouth='flat' if u < .6 else 'smile', brow=.2, eye=.8, look_=(.7 * math.sin(u * 4), 0)); return cam((0, 1.25, 4.4 - .25 * u), (0, .98, .2), 35, t, DESD)
def s_happy(t, u, d): desert(.5); put('ball2', T(4.5, 5.2, -44) @ S(3.2), rgb('FFE7A0'), 1); seat(T(0, 0, .3), t, eye=0, mouth='smile', brow=.4, by=6, nod=-.16, tilt=.05 * math.sin(t * 1.2)); return cam((.0, 1.15, 3.5 - .85 * ease(u / d)), (0, .98, .2), 34, t, DUSK)
def s_quiet(t, u, d): desert(1); stars(); seat(T(0, 0, .3), t, eye=0, mouth='smile', brow=.4, nod=-.16); return cam((.0, 1.5, 10.5 - .5 * u), (0, 3.1, 0), 36, t, DESN, hh=.3)
def s_wide_eyes(t, u, d):
    k = since(t, BEEP[8]); desert(1); stars(); seat(T(0, 0, .3), t if k < .5 else 1.0, eye=0 if k < .5 else 1.25, mouth='smile' if k < .3 else 'flat', brow=.4, by=int(14 * k), nod=-.10 + .08 * k, look_=(0, 0)); q = on(t); return cam((0, 1.12, 2.15), (0, 1.02, .2), 34, t, dict(DESN, lampp=(.3, .7, .9), lampc=(.9 * q, .15 * q, .1 * q), lampr=2.4), hh=.3)
def s_look(t, u, d):
    desert(1); stars(); lawnchair(T(-.75, 0, -.9) @ RY(.3)); k = ease(ramp(t, end.at(1) - .05, end.at(3) - .02)); g = k * (.75 + .25 * math.sin(t * 16)); G(T(0, 0, .3), t, 1, max(.001, g), hands=((.36, .92, .10), (-.34, .84, .08)), eye=1.1, mouth='flat', brow=.6, nod=.05 + .32 * k, look_=(.3 * k, -.95 * k)); return cam((lerp(0, .22, k), lerp(1.45, 1.02, k), lerp(2.6, 2.15, k)), (lerp(0, .09, k), lerp(1.38, .70, k), .35), lerp(34, 32, k), t, dict(DESN, lampp=(.16, .72, .95), lampc=(.7 * g, .16 * g, .10 * g), lampr=1.2), hh=.3)
def s_hold(t, u, d):
    desert(1); stars(); lawnchair(T(-.75, 0, -.9) @ RY(.3)); M = T(0, 0, .3); k = ease(ramp(u, .0, .26)); h = lerp3((.20, .82, .30), (.13, 1.12, .40), k); f = ease(ramp(u, .46, .62)); G(M, t, 0, hands=(h, (-.34, .80, .08)), eye=.70 if f > .5 else .95, mouth='flat', brow=-.1 + .2 * f, nod=.24 - .24 * f, look_=(.25 * (1 - f), -.9 * (1 - f))); g = .7 + .3 * math.sin(t * 16); smokealarm(M @ T(h[0], h[1] + .13, h[2] + .07) @ RX(-math.pi / 2 + .15) @ S(.80), .5 * g); return cam((0, 1.40, 2.75 - .14 * u), (0, 1.24, .3), 34, t, dict(DESN, lampp=(.2, 1.2, 1.1), lampc=(.40 * g, .12 * g, .08 * g), lampr=1.4), hh=.3)
SHOTI = [0]
SHOTS_ = [(0, s_bed), (hook.t0 - .04, s_alarm), (hook.at(4) - .06, s_clock), (hook.at(7) - .06, s_forty), (bat.t0 - .05, s_batt), (bat.t1 + .02, s_smug), (new.t0 - .05, s_down), (new.at(9) - .06, s_newone), (ceil.t0 - .05, s_ear), (ceil.t1 + .04, s_attic), (fire.t0 - .04, s_truck), (fire.at(5) - .06, s_four), (fire.at(12) - .06, s_listen), (fire.at(14) - .08, s_watch), (fire.t1 + .22, s_nothing), (none.t1 + .22, s_leave),
          (pers.t0 - .05, s_personal), (pers.at(3) - .06, s_noceil), (pers.at(9) - .06, s_nowalls), (house_.t0 - .05, s_nohouse), (ins.t0 - .05, s_insure), (ins.at(9) - .06, s_form), (ins.t1 + .22, s_both), (des.t0 - .05, s_desert), (des.at(6) - .06, s_sign), (des.at(9) - .06, s_settle), (happy.t0 - .06, s_happy), (happy.t1 + .10, s_quiet), (BEEP[8] - .12, s_wide_eyes), (end.t0 - .06, s_look), (end.t1 + .16, s_hold)]
SHOTI[0] = [f for _, f in SHOTS_].index(s_watch)
play(SHOTS_, TOTAL)
if __name__ == '__main__': main('gg02')
