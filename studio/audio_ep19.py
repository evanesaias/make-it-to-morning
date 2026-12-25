from sound_more import *
import ep19 as E
# The clock of the channel can be heard tonight: it ticks, until the smoke has it. A lullaby in A minor, on a music box: it is in the title, it is warm on the nights before, and at the end somebody hums it on the other side of the door. The last note never comes.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, title, low, shut, two, leave, out, sun, side, turn, held, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; shot = lambda k: st[k]; vox = put_voices(E, V); tt = np.arange(n) / SR; we = lambda l, i: l.words[i][2]
LUL = ((329.6, 2), (261.6, 1), (293.7, 2), (246.9, 1), (261.6, 3), (220.0, 3)); LUL2 = ((329.6, 2), (261.6, 1), (293.7, 2), (246.9, 1), (261.6, 3), (207.7, 3)); MAJ = {261.6: 277.2, 207.7: 207.7}
def box(t, notes=LUL, beat=.25, g=.06, up=4, major=False, pan=.25, ring=1.3, wet=.35):
    q = t
    for i, (f, b) in enumerate(notes): f = MAJ.get(f, f) if major else f; M.add(reverb(mbox(f * up, ring), 1.4, .45, 6000, wet, 61), q, g, pan * (-1) ** i); q += b * beat
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.005): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def tock(t, i, g=.085, cut=None): x = reverb(tick(1750 if i % 2 == 0 else 1320), .5, .10, 6000, .25, 12); X.add(under(x, cut) if cut else x, t, g, .12)
# ---- beds: the fire behind the door, the night outside, the morning ----
IN = dict(s_alarm=.55, s_handle=.9, s_donot=1.0, s_level=.8, s_title=.8, s_down=.9, s_clock=.9, s_floor=1.0, s_shut=.8, s_plan=.5, s_window=.9, s_ladder=.9, s_leave=1.0, s_go=1.25)
OUT = dict(s_fire=.7, s_hall=.85, s_cut=1.5, s_climb=1.0, s_mail=.55, s_never=.8, s_feet=1.7)
inside, near = by_shot(E, IN), by_shot(E, OUT); night = by_shot(E, dict(s_fire=1, s_hall=.7, s_open=.55, s_window=.25, s_climb=1, s_mail=1, s_never=.9)); day = by_shot(E, dict(s_sunup=1, s_out=1, s_carry=1, s_side=1, s_turn=.7)); k = np.arange(n) / SR; inside[(k > E.STEP - .05) & (k < shot('s_open')[0])] *= .18; inside = smooth(inside, .03)
for ch in (0, 1): w = white(TOT)[:n]; B.b[:, ch] += inside * housefire(TOT, 7 + ch, 1, 11, True)[:n] * .30 + near * housefire(TOT, 93 + ch, 1, 13.5)[:n] * .135 * (1.25 if ch == 0 else .75) + (night * .040 + day * .032) * filt(w, [200, 900], 'band')
[X.add(crickets(b - a, 4, 5), a, g) for k_, g in (('s_fire', .030), ('s_hall', .016), ('s_open', .022), ('s_mail', .034), ('s_never', .026)) for a, b in (shot(k_),)]
# ---- the alarm: the same two numbers as in the picture ----
bip, far_ = smokebeep(), under(smokebeep(), 2300)
GA = dict(s_alarm=.090, s_handle=.050, s_donot=.044, s_level=.040, s_title=.030, s_down=.040, s_clock=.030, s_floor=.034, s_shut=.040, s_window=.036, s_ladder=.034, s_leave=.040, s_go=.056)
FA = dict(s_fire=.030, s_hall=.024, s_cut=.012, s_climb=.030, s_mail=.020, s_never=.014, s_plan=.012)
for j in range(int(TOT / E.PER19) + 1):
    for q in E.ON19:
        t = j * E.PER19 + q; nm = next((k_ for k_, (a, b) in st.items() if a <= t < b), None)
        if nm in GA and t < shot('s_go')[1]: X.add(bip, t, GA[nm], .2)
        elif nm in FA: X.add(far_, t, FA[nm], -.2)
# ---- the clock ticks ----
c0 = shot('s_clock')[0]; T_, i = .50, 0; t = .25
while t < c0 - .05: tock(t, i); t += T_; i += 1
for v, cut, g in ((c0 + .06, 1500, .10), (c0 + .52, 800, .13), (c0 + 1.10, 420, .20)): tock(v, i, g, cut); i += 1      # it has the smoke over it, it slows down, that was it
# ---- 1:48 AM ----
a, b = shot('s_alarm'); X.add(rub(.30, 300, 2600), a + .02, .10); X.add(boom(1.5, 43), a + .01, .26); pad_(a, shot('s_donot')[1], (55.0, 82.4, 130.8), .22, 420, .6, .3, .006)
a, b = shot('s_handle'); X.add(under(whoosh(.55), 900), E.TOUCH - .58, .16); q = E.TOUCH; X.add(sizzle(.46) * np.exp(-T(.46) / .20), q + .01, .62, -.15); X.add(click(2300), q + .01, .30); X.add(squeak(.14, 880), q + .13, .040, -.3)
a, b = shot('s_donot'); X.add(boom(1.9, 40), hook.at(11) - .06, .46); X.add(under(heartbeat(1.0, 1, .2), 700), hook.t1 + .02, .55)
a, b = shot('s_fire')[0], shot('s_hall')[1]; X.add(under(whoosh(.4, False), 700), a - .05, .16); X.add(under(whoof(.6), 1400), shot('s_hall')[0] - .02, .24, -.4); [X.add(filt(crackle(.5, 30), 3000), a + .6 + 1.1 * i, .10, -.4) for i in range(3)]; pad_(a, b, (55.0, 82.4, 123.5), .15, 420, .2, .2, .006); box(call.words[1][2] + .02, ((329.6, 2), (261.6, 1)), .17, .030)
a, b = shot('s_level'); pad_(a, b, (55.0, 82.4, 130.8, 164.8), .20, 520, .1, .1, .006); r0, r1 = call.at(11) - .05, call.at(14) + .10
for i, f in enumerate((220.0, 196.0, 174.6, 164.8, 110.0)): u = next(v for v in np.linspace(0, 1, 400) if v * v * (3 - 2 * v) >= i / 4 - 1e-6); q = r0 + (r1 - r0) * u; X.add(tick(2300 - 260 * i), q, .11, .4); M.add(upright(f, .34), q, .30, .2)
a, b = shot('s_title'); box(a + .04, LUL, .150, .070); pad_(a, b + .05, (110.0, 164.8, 220.0, 261.6, 329.6), .30, 1300, .02, .25, .005); X.add(boom(1.7, 46), a + .02, .44); X.add(whoosh(.22), a - .20, .12)
# ---- down ----
a, b = shot('s_down'); q = we(low, 1) + .01; pad_(a, shot('s_clock')[1], (55.0, 82.4, 130.8), .22, 460, .1, .25, .006); X.add(thump(66), q, .60); X.add(rub(.20, 200, 1500), q + .02, .24); [X.add(rub(.16, 300, 1800), q + .28 + .285 * i, .09, .2 * (-1) ** i) for i in range(5)]; X.add(under(whoosh(.9, False), 500), a + 1.2, .20)
a, b = shot('s_clock'); X.add(under(whoosh(1.1, False), 380) * 1.4, a + .05, .34); X.add(under(poof(.5), 600), we(low, 12) - .02, .26); [M.add(mbox(f, .5), we(low, 12) + .02 + .10 * i, .030) for i, f in enumerate((1318.5, 1244.5))]
a, b = shot('s_floor'); X.add(breath_in(.24, .3), we(low, 12) + .0, .12, .3)
for q, k_, g, p in ((E.STEP, 1.0, .62, -.15), (E.STEP + .24, .80, .46, -.35)): X.add(floorboard(.50, k_), q, g, p); X.add(under(thump(52), 240), q, .12, p)      # who is that?
X.add(gasp(.22, 2), E.STEP + .34, .12, .4)
# ---- the nights before ----
a, b = shot('s_open'); th = (b - a) / 3; box(a + .02, LUL, (b - a) / 12.4, .075, 4, True, .2, 1.5); pad_(a, b - .02, (110.0, 164.8, 220.0, 277.2, 329.6), .20, 900, .25, .15, .004); [X.add(snoring(.61, i + 1), a + th * i + .34, .10, .4) for i in range(3)]; [(X.add(pop(430 + 60 * i), a + th * i, .13), X.add(flutter(.14, 14), a + th * i, .06)) for i in range(3)]
a, b = shot('s_shut'); q = E.SLAM; pad_(a, q, (110.0, 164.8, 220.0, 277.2), .16, 700, .05, .1, .004); X.add(woodcreak(.34, 120, 420, 518, .31, 13, .75, (1081, 1560, 1966, 3841, 3866), 66, .04, .12, 1.85), q - .36, .07); X.add(doorslam(), q, .82); X.add(boom(1.8, 42), q + .01, .30); pad_(q + .25, b, (51.9, 77.8, 130.8), .24, 420, .35, .1, .006); X.add(under(heartbeat(1.05, 2, .2), 700), q + .95, .40)
a, b = shot('s_cut'); m0, m1 = shut.at(19), shut.at(26); pad_(a, b, (55.0, 82.4, 110.0), .18, 380, .1, .1); x = sweep(320, 1500, m1 - m0, 1.3) * adsr(m1 - m0, .08, .06) * .5; X.add(x, m0, .040, -.5); X.add(pop(620), shut.at(24) - .02, .13, -.5); X.add(ding(1318.5), we(shut, 26) + .02, .045, -.5); X.add(pop(400), shut.at(28) - .02, .13, .5); [M.add(pluck(f, .4, 1500), we(shut, 29) + .01 + .10 * i, .16, .5) for i, f in enumerate((220.0, 164.8))]
# ---- the other way out ----
BT = .235
def run(t0, t1, k0=0, g=.24):      # small steps, always on: something has to be done
    i = 0
    while t0 + i * BT / 2 < t1 - .05: j = i + k0; M.add(upright((110.0, 110.0, 130.8, 110.0, 146.8, 130.8, 123.5, 103.8)[j // 2 % 8], .24), t0 + i * BT / 2, g) if j % 2 == 0 else M.add(pluck((440.0, 523.3, 493.9, 415.3)[j // 2 % 4], .12, 2200), t0 + i * BT / 2, .055, .3); i += 1
    return k0 + i
a, b = shot('s_plan'); K_ = run(a + .03, b); X.add(scribble(.28, 5), two.at(3) - .05, .20, -.4); X.add(scribble(.32, 7), two.at(4) + .03, .20, .4); q = we(two, 5) - .08; X.add(buzz(), q, .10, -.4); X.add(ding(1318.5), q + .12, .060, .4)
a, b = shot('s_window'); K_ = run(a + .02, b, K_); [X.add(rub(.16, 300, 1900), a + .10 + .24 * i, .11, -.3 + .1 * i) for i in range(5)]; X.add(flutter(.5, 7), a + .3, .050, .5)
a, b = shot('s_ladder'); K_ = run(a + .02, b, K_); [M.add(mbox(f, .5), a + .10 + .10 * i, .036, -.2) for i, f in enumerate((659.3, 784.0, 1046.5))]; q = we(two, 17) - .02; X.add(rub(.34, 160, 1300), q - .16, .30); X.add(thump(82), q - .16, .24); X.add(squeak(.12, 640), q + .02, .035)
a, b = shot('s_leave'); K_ = run(a + .02, b, K_, .28); [(X.add(under(stamp_(), 900), leave.at(k_) + .10, .40), X.add(buzz(), we(leave, k_) - .03, .06)) for k_ in (2, 5)]
a, b = shot('s_go'); X.add(under(heartbeat(1.1, 3, .25), 800), a + .02, .60); X.add(boom(1.1, 44), a + .01, .34); X.add(whoosh(.34), b - .30, .24, .4)
# ---- out ----
a, b = shot('s_climb'); [X.add(knock(560 - 30 * i, .05), a + .05 + .085 * i, .20, .2 * (-1) ** i) for i in range(5)]; X.add(chain(.45, 3, 7), a + .02, .10, .3); q = we(out, 1) + .01; X.add(smallcough(.62), q, .17)
a, b = shot('s_mail'); [X.add(filt(dtmf(*p, .09), [500, 3200], 'band'), out.at(4) - .04 + .13 * i, .055, .3) for i, p in enumerate(((852, 1477), (697, 1209), (697, 1209)))]; q = we(out, 7) + .02; X.add(filt((tone(440, .24) + tone(480, .24)) * adsr(.24, .01, .02), [350, 3000], 'band'), q, .050, .4)
t, i = a + .20, 0
while t < shot('s_never')[1] - .1: tock(t, i, .06); t += .5; i += 1
a, b = shot('s_never'); pad_(a, b + .1, (55.0, 82.4, 130.8, 155.6), .20, 420, .5, .3, .006); y = hummed('ep19', LUL, .29); X.add(reverb(behind_door(y), 1.8, .5, 1600, .6, 33), out.at(9), .060, -.35); X.add(firesiren(1.4, 1.0), out.t1 - .20, .075, .5); [X.add(filt(crackle(.5, 40), 3200), a + .4 + .9 * i, .11, -.3) for i in range(3)]
# ---- 7:29 AM ----
a, b = shot('s_sunup'); c1 = shot('s_turn')[0]; pad_(a, c1 + .30, (110.0, 164.8, 220.0, 277.2, 329.6, 440.0), .30, 1700, 1.2, .5, .004); X.add(hiss(.4), shot('s_out')[0], .04, -.3); [X.add(reverb(chirps(i + 5, 3500 + 170 * i, 5), .9, .2, 6500, .12, 44), t_, .060, (-.6, .6, -.2, .4)[i % 4]) for i, t_ in enumerate((a + .12, we(sun, 0) + .05, sun.at(4) + .3, sun.at(8) + .3, a + 4.4, a + 6.2, side.t0 + .5))]
box(we(sun, 0) + .02, LUL, .30, .055, 4, True); X.add(hiss(.55), we(sun, 8) + .02, .07, -.4); X.add(reverb(shimmer((880.0, 1108.7, 1318.5, 1760.0), .06, 1.2), 1.8, .6, 9000, .5), sun.at(4) - .02, .035)
a, b = shot('s_carry'); [X.add(filt(crunch(.10), 1700), a + .10 + .285 * i, .16, .3 * (-1) ** i) for i in range(int((b - a - .1) / .285))]; [X.add(huff(), t_, .14, .3) for t_ in (a + .02, we(sun, 17) + .02)]; box(a + .10, ((440.0, 2), (329.6, 1), (370.0, 2), (293.7, 1), (277.2, 3)), .26, .045, 4)
a, b = shot('s_side'); [X.add(knock(210, .16), t_, .34, .2) for t_ in (we(side, 5) + .03, we(side, 5) + .20)]; X.add(reverb(shimmer((1318.5, 1760.0, 2217.5), .05, 1.0), 1.6, .5, 9000, .5), side.at(4) - .04, .045)
# ---- and then they turn it around ----
a, b = shot('s_turn'); X.add(woodcreak(1.14), E.T1 + .02, .15); X.add(filt(crunch(.12), 1500), E.T1 + .1, .14, -.4); X.add(filt(crunch(.12), 1500), E.T1 + .5, .14, .4)
a, b = shot('s_sees'); X.add(gasp(.26, 1), a + .12, .20); X.add(under(heartbeat(.95, 4, .22), 700), b - .30, .50)
a, b = shot('s_black'); pad_(a, held.t0, (51.9, 55.0, 77.8), .34, 330, 1.0, .5, .010); X.add(filt(crackle(b - a + .6, 9), 5200), a, .22); X.add(boom(1.8, 38), a + .01, .30)
a, b = shot('s_prints'); X.add(under(whoosh(1.0), 700), a + .02, .34); q = turn.t1 + .03; X.add(reverb(boom(1.5, 40), 1.6, .4, 1200, .5, 9), q, .34); X.add(deep_groan(.9, 62, 41, 2, .5), q + .05, .10); M.add(reverb(mbox(1318.5, 1.4), 2.0, .7, 5200, .6), q + .12, .060)
a, b = shot('s_held'); pad_(a, b, (51.9, 77.8, 123.5), .24, 380, .1, .1, .008); X.add(under(heartbeat(.95, 5, .22), 700), held.t1 + .02, .50); X.add(under(thump(70), 300), a + .55, .30)
a, b = E.FEET, shot('s_feet')[1]; X.add(bip, a, .070, .2); X.add(bip, a + .46, .060, .2); X.add(floorboard(.50, 1.0), a + .10, .55, -.15); X.add(floorboard(.40, .80), a + .34, .42, -.35)
# ---- A or B ----
a, b = shot('s_ab'); pad_(a, E.BLACK, (51.9, 77.8, 110.0), .22, 360, .4, .2, .008); y = hummed('ep19', LUL2, .30); X.add(reverb(behind_door(y), 2.0, .6, 1700, .7, 33), end.at(0) + .10, .125, 0); X.add(pop(380), end.at(0) - .04, .10, -.5); X.add(pop(470), we(end, 4) + .30, .12, .5)
s_ = (E.BLACK - E.ASK) / 3
for i in range(6): tock(E.ASK + .02 + s_ * i / 2, i, .15 if i % 2 == 0 else .09)
X.add(under(whoosh(.3, False), 500), E.BLACK - .04, .24); X.add(knocks(2, .20), E.BLACK + .10, 1.0)
clear_words(E, V, M, X, B, more={'hook': 10, 'call': 9, 'title': 10, 'low': 9, 'shut': 9, 'two': 9, 'leave': 10, 'out': 9, 'turn': 11, 'held': 11, 'end': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'ep19', V, M, X, B)
