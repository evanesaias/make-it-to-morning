from sound_more import *
import ep21 as E
# A car in the rain. The wipers are the drummer, the chime of the seat belt light is the top note of the tune, and both keep the same time (one wipe, 1.10 s). At 3 AM he buckles in the empty seat a moment before the next chime is due: it does not come, and that hole is the turning point. The voice sits on the right the whole time: out of the dashboard as long as one takes it for the GPS, and right next to him from "Thank you" on.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
turn1, hook, call, title, foot, turn2, gone, half, stop, hill, ding_, thanks, gps, stare, sun, end = [E.L[k] for k, _, _ in E.PLAN]
for o in (turn1, turn2, stop): o.who = 'dash'
EFFECT['dash'] = carspeaker; ROOM['dash'] = (.5, .08, 4200, .10); GAIN['dash'] = 1.0; ROOM['voice'] = (.4, .05, 6000, .05); GAIN['voice'] = 1.0
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; shot = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]; K8 = E.PERL / 4
for o in (turn1, turn2, stop, thanks, end): i, j = int((o.t0 - .02) * SR), int((o.t1 + .30) * SR); V.b[i:j, 0] *= .60; V.b[i:j, 1] *= 1.12
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.005): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def tune(t0, t1, bar, g=.30, fade=.08, **k):
    """The tune between t0 and t1, near the beginning of its bar number bar, always on the beat of the wipers."""
    kg = int(np.ceil(t0 / K8 - 1e-6)); p = (kg + 4 * int(round((bar * 8 - kg) / 4))) % 64; m = max(1, int(np.ceil(t1 / K8 - 1e-6)) - kg); x = turntune(p, p + m, K8, **k); L_ = int((t1 - kg * K8) * SR); f = int(fade * SR); e = np.zeros(len(x)); e[:max(0, L_ - f)] = 1; e[max(0, L_ - f):max(0, L_)] = np.linspace(1, 0, max(0, L_) - max(0, L_ - f)); M.add(x * e[:, None], kg * K8, g)
def ep_(t, notes, g=.20, d=1.6, pan=.1, gap=.012): [M.add(epiano(f, d), t + gap * i, g, pan * (-1) ** i) for i, f in enumerate(notes)]
def pizz(t, f, g=.30): M.add(upright(f, .34), t, g, -.05)
G2, Bb2, C3, D3, Eb3, F3, G3, A3, Bb3, C4, D4, Eb4, F4, G4, A4, Bb4, C5, D5, F5 = 98.0, 116.5, 130.8, 146.8, 155.6, 174.6, 196.0, 220.0, 233.1, 261.6, 293.7, 311.1, 349.2, 392.0, 440.0, 466.2, 523.3, 587.3, 698.5
# ---- the rain, the wipers, the engine ----
INS = ('s_road', 's_saw', 's_dontask', 's_glove', 's_lamp', 's_nobody', 's_title', 's_turn2', 's_stop', 's_pat', 's_sleep', 's_tape', 's_enough', 's_buckle', 's_quiet', 's_belted', 's_remember', 's_nogps', 's_stare'); OUTS = ('s_brake', 's_time', 's_deep', 's_tell', 's_uturn', 's_puddle', 's_half', 's_hill', 's_sunup')
q0 = sun.at(3) + .55; m0 = int(q0 * SR); fall = np.clip((q0 - np.arange(n) / SR) / .6, 0, 1) ** 1.5; inn = by_shot(E, {**{k: 1.0 for k in INS}, 's_title': .7, 's_stare': .8}) * fall; out = by_shot(E, {**{k: 1.0 for k in OUTS}, 's_hill': .8, 's_sunup': .55, 's_puddle': .75}) * fall; hush = np.ones(n); i = int(E.CLICK * SR); hush[i:] = .42; hush[i:i + int(.06 * SR)] = np.linspace(1, .42, int(.06 * SR)); i = int(gps.at(5) * SR); hush[i:] = np.clip(.42 + (np.arange(n - i) / SR) * .10, 0, .75)
B.b[:m0] += rain_in(q0)[:m0] * (inn * hush)[:m0, None] * .34; B.b[:m0] += rainfall(q0)[:m0] * (out * hush)[:m0, None] * .30
wz = ding_.t0 - .06; wv = by_shot(E, {**{k: 1.0 for k in ('s_road', 's_saw', 's_dontask', 's_lamp', 's_nobody', 's_turn2', 's_stop', 's_pat')}, 's_title': .8, 's_brake': .25, 's_time': .15, 's_deep': .5, 's_uturn': .15, 's_glove': .35}); w = wiping(wz); X.b[:len(w)] += w * wv[:len(w), None] * .46
ez = stop.at(1) + .10; ev = by_shot(E, {**{k: .8 for k in ('s_road', 's_saw', 's_dontask', 's_lamp', 's_nobody', 's_title', 's_turn2', 's_stop')}, 's_brake': 1.0, 's_time': .7, 's_uturn': 1.0, 's_deep': .5, 's_puddle': .3}); y = motor(ez, 31, 31, .35); y[-int(.45 * SR):] = 0; X.b[:len(y)] += (y * ev[:len(y)])[:, None] * .050; X.add(motor(.6, 31, 12, .5) * np.linspace(1, 0, int(.6 * SR)), ez - .45, .055)
# ---- the little light: one chime with every wipe, until 3 AM ----
CH_ = dict(s_road=.17, s_saw=.10, s_dontask=.17, s_lamp=.25, s_nobody=.08, s_title=.08, s_turn2=.09, s_stop=.08, s_pat=.14, s_sleep=.25, s_tape=.26, s_enough=.22, s_buckle=.20)
for k in range(int(E.CLICK / E.PERL) + 1):
    t = k * E.PERL; nm = [f.__name__ for a, f in E.SHOTS if a <= t + .05][-1]
    if t < E.CLICK and nm in CH_: X.add(reverb(beltchime(), .7, .14, 6000, .10), t, CH_[nm], .12)
# ---- 11:40 PM ----
a, b = shot('s_road'); X.add(boom(1.6, 44), .02, .30); pad_(0, shot('s_brake')[1] + .3, (49.0, 98.0, 146.8, 233.1), .22, 520, .25, .4, .006); ep_(.02, (G3, Bb3, D4), .14)
a, b = shot('s_brake'); X.add(wetskid(1.05), a - .13, .20, .1); X.add(splashing(.7, .6, 4), a + .55, .12, .3); X.add(under(whoosh(.6), 1400), a, .20)
tune(3.30, shot('s_dontask')[0], 0, .34)
a, b = shot('s_dontask'); X.add(boom(1.7, 41), hook.at(14) - .04, .42); pad_(a, b, (49.0, 73.4, 98.0, 103.8), .24, 460, .2, .15, .008); X.add(reverb(tick(1500), .6, .12, 4000, .3), we(hook, 19) + .05, .10, -.3)
tune(shot('s_time')[0] - .05, shot('s_lot')[0] - .02, 1, .32)
# ---- yesterday ----
a, b = shot('s_lot'); M.add(lotjingle(2.55)[:int((b - a - .06) * SR)] * np.clip((b - a - .06 - T(b - a - .06)) / .05, 0, 1)[:, None], a + .02, .30); q1, q2 = call.at(4), call.at(8); [(X.add(flutter(.20, 20), q - .02, .11, .1), X.add(knock(520, .09), q + .20, .20, .1)) for q in (q1, q2)]; X.add(pop(420), q2 + .11, .12, .4); X.add(keyring(.45, 3, 14), q2 + .30, .060, .5); X.add(kaching(), we(call, 9) + .01, .15, .2)
a, b = shot('s_glove'); X.add(woodcreak(.22, 180, 420, 11, .3, 9), a - .06, .10); X.add(splashing(.9, .5, 9), a + .05, .16); X.add(frogcroak(), call.at(10) - .11, .24, .1); X.add(frogcroak(.20, 235), we(call, 14) - .06, .26, .1); [X.add(plip(1000 + 130 * i), a + .35 + .21 * i, .07, (-.4, .4, -.2)[i % 3]) for i in range(4)]; pizz(a + .02, G2, .3)
# ---- ding ----
tune(shot('s_lamp')[0] + .1, we(call, 24) + .02, 4, .30, lead=None, comp=.0, tap=1.2)
a, b = shot('s_nobody'); X.add(boom(1.7, 40), call.at(25) - .03, .30); pad_(a, b + .1, (49.0, 73.4, 103.8, 155.6), .24, 520, .3, .2, .010); X.add(filt(breath_out(1.0), 2600), a + .72, .13, .55); X.add(squeaky(.18, 900, 5), a + 1.35, .018, .5)
a, b = shot('s_title'); X.add(whoosh(.24), a - .20, .12); X.add(boom(1.7, 46), a + .02, .40); pad_(a, b, (98.0, 146.8, 196.0, 233.1), .24, 1000, .02, .25, .005); g0 = np.ceil(a / K8) * K8; [ep_(g0 + k * K8, (f / 2, f, f * 2), g, 1.5) for f, k, g in ((Bb4, 0, .15), (A4, 2, .13), (G4, 3, .16))]
# ---- one foot ----
tune(shot('s_deep')[0], shot('s_foot')[0] - .04, 2, .32); a, b = shot('s_tell'); [X.add(plip(1500 * .86 ** i, 1.0), a + .30 + .095 * i, .13, .3) for i in range(7)]; X.add(blip(130, .16), a + 1.02, .12, .3); X.add(under(bubbling(1.2, 9, 200, 560, 4), 1400), a + .4, .16)
a, b = shot('s_foot'); X.add(projector(b - a), a, .050, -.35); q = np.ceil(a / K8) * K8; y = turntune(0, 12, K8, lead='flute', major=True, shift=.667, tap=0, low=1.3).mean(1); wow = np.interp(np.arange(len(y)) + 26 * np.sin(2 * np.pi * 1.7 * np.arange(len(y)) / SR) * SR / 24000, np.arange(len(y)), y); wow = tinny(wow * 2.2)[:int((b - q) * SR)]; wow = wow / np.sqrt((wow ** 2).mean()) * .10; M.add(wow * np.clip((len(wow) - np.arange(len(wow))) / (.04 * SR), 0, 1), q, .62, -.1); X.add(stamp_(), foot.at(11) - .04, .22, -.4); X.add(splashing(1.1, .8, 6), foot.at(11), .12); X.add(under(whoosh(.9), 1800), foot.at(17) + .02, .28, .3); X.add(splashing(1.0, 1.1, 3), foot.at(17) + .2, .17, .4); [X.add(blip(300 + 40 * i, .08), we(foot, 20) - .1 + .11 * i, .08, .6) for i in range(3)]
a, b = shot('s_uturn'); X.add(blinker(b - a - .1), a, .15, -.3); X.add(under(whoosh(1.0), 1600), a + .1, .22); X.add(splashing(.9, .5, 12), a + .25, .08); [ep_(t_, (f, f * 2), g, 1.3) for f, t_, g in ((Bb4, foot.at(23), .15), (A4, foot.at(24), .13), (G4, foot.at(24) + .16, .17))]; pizz(foot.at(21), G2); pizz(foot.at(23), D3); pizz(foot.at(24) + .16, G2)
a, b = shot('s_turn2'); pad_(a, b, (98.0, 146.8, 233.1), .16, 620, .1, .15)
a, b = shot('s_puddle'); q = gone.at(6); [pizz(a + .06 + K8 * i, f, .28) for i, f in enumerate((G2, Bb2, D3, G3, F3, D3))]; [X.add(plip(1150 + 120 * (i % 3)), a + .2 + .33 * i, .09, .2 * (-1) ** i) for i in range(5)]; X.add(squeaky(.16, 1500, 4), we(gone, 5) + .02, .045, .2); X.add(squeaky(.12, 1300, 5), we(gone, 5) + .20, .030, .2)
X.add(sweep(150, 34, 1.3, .7) * adsr(1.3, .05, .5), q - .02, .34); X.add(under(whoosh(1.0, False), 700), q, .30); X.add(under(bubbling(1.5, 18, 160, 620, 7), 1500), q + .15, .28); pad_(q, b + .1, (49.0, 51.9, 73.4, 98.0), .30, 340, .4, .2, .010); X.add(reverb(plip(520), 2.0, .6, 1500, .7), we(gone, 12) + .02, .16)
# ---- more than half ----
a, b = shot('s_half'); X.add(boom(1.7, 42), half.at(0) - .02, .34); pad_(a, b + .1, (49.0, 73.4, 98.0, 116.5), .28, 420, .2, .4, .007); f0, f1 = half.at(5) - .1, half.at(11) + .25; tt = np.linspace(f0, f1, 600); kk = np.array([ez_ * ez_ * (3 - 2 * ez_) for ez_ in np.clip((tt - f0) / (f1 - f0), 0, 1)])
for i, (p, f) in enumerate(zip((6, 1, 8, 3, 0, 9), (D5, C5, Bb4, G4, F4, D4))): t = float(tt[np.argmax(kk * 6 >= i + .10)]); pan = ((p % 5) - 2) * .32; ep_(t, (f,), .17, 1.2, pan); X.add(under(bubbling(.8, 8, 190, 620, 11 + i), 1700), t + .05, .22, pan); X.add(sweep(300, 90, .30) * adsr(.30, .01, .2), t, .09, pan)
# ---- stop here ----
a, b = shot('s_stop'); X.add(np.concatenate([np.concatenate([click(1300) * .7 + click(700)[:int(.03 * SR)] * .5, np.zeros(int(.018 * SR))]) for _ in range(6)]), stop.at(1) + .34, .13, -.2); X.add(thump(70), stop.at(1) + .30, .18)
tune(shot('s_hill')[0], shot('s_pat')[1] - .10, 5, .30, lead='mbox'); a, b = shot('s_hill'); X.add(thunder(3.3, far=0), hill.at(6) + .03, .34, -.35)
a, b = shot('s_pat'); [X.add(under(thump(112), 900) + np.pad(knock(300, .07) * .5, (0, len(thump(112)) - len(knock(300, .07)))), a + .2992 * (k + 1), .26, .15) for k in range(4)]
# ---- all night ----
a, b = shot('s_sleep'); pad_(a, shot('s_enough')[0], (49.0, 73.4, 98.0), .14, 380, .5, .5, .006); [X.add(tick(1250 if i % 2 else 1500), a + .30 + .55 * i, .035, -.5) for i in range(6)]; X.add(filt(breath_out(.62), 2400), we(ding_, 3) + .06, .10, -.35)
a, b = shot('s_tape'); d3 = (b - a) / 3; X.add(tear(.26, 4), a + .02, .13); X.add(clap(), a + .26, .10); X.add(flaps(5, .05, 900), a + d3 + .02, .17); X.add(under(flutter(.18, 16), 2200), a + 2 * d3, .16); X.add(under(thump(90), 700), a + 2 * d3 + .06, .22)
a, b = shot('s_enough'); q = ding_.at(8); pad_(a, q, (49.0, 51.9, 73.4), .22, 420, .5, .05, .008); X.add(under(heartbeat(1.0, 2, .2), 700), a + .20, .22); X.add(thump(58), q - .02, .24); X.add(boom(1.5, 45), we(ding_, 10) - .02, .36)
a, b = shot('s_buckle'); X.add(beltreel(.42), a - .18, .16, .1); X.add(under(rub(.5, 200, 1500), 900), a + .5, .07, .1); pad_(a, E.CLICK - .02, (49.0, 73.4, 98.0, 116.5), .22, 480, .9, .015, .006)
q = E.CLICK; X.add(reverb(buckle(), 1.0, .22, 4200, .28), q - .046, .72, .1); X.add(boom(1.0, 48), q, .30)      # and here the chime would have been
# ---- thank you ----
a, b = shot('s_belted'); X.add(filt(breath_out(.9), 2800), a + .10, .17, .6); X.add(boom(1.9, 38), a - .02, .34); X.add(under(heartbeat(1.0, 4, .2), 700), a + .05, .30); X.add(under(heartbeat(1.0, 5, .2), 700), a + .78, .30); pad_(a - .05, shot('s_nogps')[0], (49.0, 51.9, 77.8, 146.8), .26, 520, .6, .1, .010); X.add(gasp(.26, 2), a - .30, .09, -.3)
a, b = shot('s_remember'); [ep_(t_, (f,), .10, 1.5, .4) for f, t_ in ((Bb4, gps.at(1)), (A4, gps.at(3)), (G4, gps.at(4)))]; X.add(reverse_swell(filt(turn2_ := vox['turn2'], 2200), .55, .3)[-int(.55 * SR):] * .5, we(gps, 4) - .50, .10, .5)
a, b = shot('s_nogps'); pad_(a, we(gps, 10) + .02, (49.0, 73.4, 98.0, 155.6), .24, 560, .1, .03, .008); [X.add(tick(1700 - 130 * i), gps.at(w) - .02, .07, (-.4, .3, 0)[i]) for i, w in enumerate((6, 7, 8))]; X.add(blip(520, .10), gps.at(10) - .60, .10); X.add(stamp_(), gps.at(10) + .22, .22, .2); X.add(boom(1.9, 38), we(gps, 10) - .02, .42)
# ---- straight ahead until sunrise: a clock that hurries, and somebody on the right hums ----
a, b = shot('s_stare'); [X.add(tick(1500 if i % 2 else 1250), np.ceil(a / K8) * K8 + .55 * i, .050, -.45) for i in range(5)]
X.add(reverb(humming(((Bb3, 2), (A3, 1), (G3, 3), (0, .5), (G3, 1), (F3, 1)), K8), .8, .16, 3600, .10), np.ceil(stare.at(2) / K8) * K8, .15, .6); pad_(a, stare.at(4) + .6, (98.0, 146.8), .10, 420, .3, .8, .005); pad_(stare.at(4) - .1, shot('s_sunup')[0] + 1.2, (146.8, 174.6, 233.1), .13, 1000, 1.3, .8, .004)
# ---- 7:25 AM ----
a, b = shot('s_sunup'); z = shot('s_how')[0]; pad_(a, b + .1, (58.3, 116.5, 174.6, 233.1, 293.7), .27, 1500, .5, .5, .004); [ep_(a + d, (f,), .12, 1.8) for f, d in ((Bb4, .25), (D5, .52), (F5, .80), (Bb4 * 2, 1.12))]; [X.add(reverb(chirps(i + 5, 3500 + 170 * i, 5), .9, .2, 6500, .12, 44), t_, .062, (-.6, .6, -.2, .4)[i % 4]) for i, t_ in enumerate((a + .35, sun.at(3) + .35, a + 2.35, shot('s_made')[0] + .3, shot('s_ask')[0] + .75, shot('s_how')[0] + 1.75, shot('s_end')[0] + .35, end.words[2][2] - .05))]
X.add(drain(1.15), sun.at(5) - .10, .24, .3); [X.add(plip(900 + 140 * i), sun.at(3) + .30 + .16 * i, .10, (-.5, .3, -.1)[i % 3]) for i in range(3)]; X.add(woodcreak(.34, 160, 320, 11, .3, 9), sun.at(6), .05, .3); X.add(ding(1174.7), sun.at(7) + .10, .05, .3)
a, b = shot('s_made'); [ep_(sun.at(9) + d, n_, g, 1.4) for n_, d, g in (((D5, F4, Bb3), 0, .09), ((C5, F4, A3), .16, .08), ((Bb4, D4, Bb3), .32, .16))]; pizz(sun.at(9), Bb2, .24); pizz(sun.at(9) + .32, Bb2 / 2 * 1.5, .24)
a, b = shot('s_ask'); pad_(a, z + .3, (98.0, 146.8, 233.1), .15, 760, .3, .4, .004); [pizz(t_, f, .22) for t_, f in ((a + .10, G2), (a + .65, Bb2), (a + 1.2, D3))]; X.add(squeak(.12, 520), sun.at(14) - .15, .022, -.2)
a, b = shot('s_how'); ep_(a + .06, (D5,), .10, 2.2, -.1); pad_(a, sun.t1 + .15, (98.0, 146.8, 220.0), .13, 700, .3, .5, .004)
# ---- because one night, I didn't ----
a, b = shot('s_end'); pad_(a - .1, end.t1 + .30, (49.0, 98.0, 146.8, 233.1), .20, 620, .5, .3, .005); X.add(filt(breath_in(.40), 3000), end.t0 - .42, .06, .6); [ep_(t_, (f,), .12, 1.6, .2) for f, t_ in ((Bb4, we(end, 2) + .02), (A4, we(end, 2) + .20))]; X.add(boom(1.6, 40), end.at(3) - .02, .22); pad_(end.at(3), E.SLACK + .02, (49.0, 51.9, 98.0), .20, 420, .1, .15, .008)
X.add(under(rub(.45, 240, 1900), 1800), E.SLACK - .02, .26, .3); X.add(clink(2300, 8), E.SLACK + .24, .10, .3); X.add(filt(breath_out(.45), 2600), E.SLACK, .08, .5)
X.add(reverb(beltchime(), .5, .14, 6000, .10), E.RED, .30, .12)
clear_words(E, V, M, X, B, more={k: 9.5 for k, _, _ in E.PLAN} | {'hook': 11, 'call': 11, 'title': 10, 'foot': 11, 'turn1': 11, 'turn2': 11, 'stop': 11, 'thanks': 14, 'end': 13, 'sun': 11, 'half': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'ep21', V, M, X, B)
