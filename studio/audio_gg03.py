from sound_more import *
import gg03 as E
# GG03. A small street waltz: a flute and an accordion in town, the same tune on a guitar in Lisbon. From "he'll wait" on a taxi meter ticks under everything, on every beat, so quietly that nobody asks; when the music stops at the end it is still ticking.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); wave, arm, stop, drive, line_, carl, life, years, back_, end = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; q = .25
CH_ = [(130.8, (329.6, 392.0)), (110.0, (329.6, 440.0)), (146.8, (349.2, 440.0)), (98.0, (349.2, 493.9)), (130.8, (329.6, 392.0)), (174.6, (349.2, 440.0)), (98.0, (349.2, 493.9)), (130.8, (329.6, 392.0))]
MEL = [(659.3, 0, 784.0), (880.0, 784.0, 659.3), (698.5, 0, 587.3), (493.9, 587.3, 698.5), (659.3, 0, 523.3), (587.3, 659.3, 440.0), (392.0, 493.9, 587.3), (523.3, 0, 0)]
def waltz_(a, b, v='town', k0=0, g=1.0):
    for k in range(int((b - a) / q + .001)):
        t = a + k * q; bar, i = ((k + k0) // 3) % 8, (k + k0) % 3; lo, up = CH_[bar]; f = MEL[bar][i]
        if v == 'town':
            if i == 0: M.add(upright(lo, .4), t, .46 * g, -.1)
            else: [M.add(reed(x, .13), t, .085 * g, -.3) for x in up]
            if f: M.add(flute(f, .36), t, .13 * g, .25)
        else:
            if i == 0: M.add(string(lo, .9), t, .42 * g, -.1)
            else: [M.add(string(x, .5), t + .012 * j, .15 * g, -.3) for j, x in enumerate(up)]
            if f: M.add(string(f, .8, .7), t, .22 * g, .25); M.add(string(f * 1.003, .7, .7), t + .055, .10 * g, .35)
        if v == 'town' and i: M.add(brush(.08), t, .06 * g, .3)
def low(t, g=1.0): M.add(tuba(58.3, .55), t, .60 * g); M.add(tuba(55.0, .6), t + .28, .55 * g)
# ---- the town ----
waltz_(.02, wave.at(14) - .04, 'town'); B.add(crowd(drive.t0, 6), 0, .012); X.add(yoohoo(1.0, .28), .12, .10, -.2) ; w = wave.at(14); X.add(whoosh(.2), w - .10, .12); low(w + .28); X.add(gulps(1), w + .62, .14)
a, b = at['s_nine']; M.add(pad((233.1, 277.2, 311.1), arm.at(14) - arm.t0 - .1, .3, .2, 1100), arm.t0, .14); X.add(mumble(1.2, 150, 3), a + .05, .05, -.5); X.add(mumble(1.0, 210, 5), a + .25, .05, .5); X.add(smallcough(), a + .9, .10, .4); waltz_(arm.at(14) - .02, arm.t1 + .02, 'town', 0, .85); X.add(squeak(.12, 700), arm.at(16) + .05, .03)
a, b = at['s_stops']; X.add(slide_whistle(900, 330, .36), stop.t0, .07); X.add(brakes(.55), a, .16, .4); X.add(pass_by(.6, 150, 1100), a - .05, .20, .4); X.add(honk(494, .12), a + .56, .13); X.add(honk(494, .18), a + .74, .13); low(a + .50, .7)
a, b = at['s_polite']; B.add(pickup(at['s_wait'][0] - a, 32, 30), a, .10); X.add(doorslam(.5), a - .02, .22); waltz_(a + .10, at['s_wait'][0], 'town', 12, .8); X.add(honk(520, .12), at['s_out'][0] + .10, .10, -.4); X.add(pass_by(.6, 150, 1000), at['s_out'][0], .12)
# ---- the meter starts to run ----
T0 = drive.at(19); k = 0
while T0 + k * .25 < TOT - .02:
    t = T0 + k * .25; quiet = 1.0 if at['s_meter'][0] - .02 <= t < at['s_waited'][0] else .9 if t >= at['s_nobody'][0] + .35 and t < end.t0 else .34; X.add(tick(2250 if k % 2 else 1850), t, .20 * quiet, .15); k += 1
a, b = at['s_wait']; X.add(ding(1318.5), T0 + .02, .12); [M.add(mbox(f, 1.0), a + .02 + .16 * i, .10) for i, f in enumerate((784.0, 659.3, 523.3))]; X.add(crickets(.01), a, 0)
a, b = at['s_line']; B.add(crowd(at['s_plane'][0] - a, 9), a, .022); X.add(liftding(2), a + .05, .06); X.add(smallcough(), a + .55, .14, -.5); X.add(toe_ if 0 else knock(300, .08), a + 1.0, .10, .4); X.add(knock(300, .08), a + 1.18, .10, .4); waltz_(line_.at(8) - .04, line_.t1 + .10, 'town', 0, .9); X.add(pop(700), line_.at(14), .16)
a, b = at['s_plane']; X.add(pass_by(1.3, 110, 900), a - .10, .42); M.add(shimmer((523.3, 659.3, 784.0, 1046.5, 1318.5), .07, 1.0), a + .05, .12)
# ---- Lisbon ----
waltz_(at['s_sign'][0], carl.at(11) - .06, 'gtr', 0, .95); a, b = at['s_hope']; [M.add(vibes(f, 1.2), a + .02 + .13 * i, .13) for i, f in enumerate((523.3, 659.3, 784.0, 987.8))]; X.add(sniff(2), a + .60, .06); waltz_(carl.at(16) - .02, at['s_mayor'][0], 'gtr', 0, 1.0); X.add(sniff(3), at['s_carlos'][0] + 1.1, .09, -.4)
a, b = at['s_boat']; B.add(lapping(b - a), a, .20); X.add(gull(1450, 2), a + .15, .07, .5); X.add(slosh(.5), a + .30, .10); a, b = at['s_mother']; X.add(rub(.25, 220, 1300), a + .22, .16, -.3); X.add(sniff(2), a + 1.35, .10, -.4)
a, b = at['s_mayor']; m = life.at(19); [M.add(orch_hit(f, .4), t, g) for f, t, g in ((130.8, a + .02, .32), (146.8, a + .77, .28), (196.0, m, .55))]; X.add(partyhorn(.8, 330.0), m + .05, .16, -.3); X.add(shouting('gg03', 1.6, 3), m, .30); [X.add(clap(), m + .09 * i + .02 * (i % 3), .16, .5 * (-1) ** i) for i in range(14)]
a, b = at['s_statue']; [M.add(string(f, 1.4), a + .02 + .25 * i, .28) for i, f in enumerate((130.8, 164.8, 196.0, 246.9, 220.0, 196.0))]; B.add(doorwind(b - a), a, .14); X.add(flaps(7), a + .10, .16, .3); [X.add(yoohoo_ if 0 else tick(700), a, 0) for _ in (0,)]
a, b = at['s_far']; waltz_(a, back_.at(9) - .08, 'gtr', 12, .7); B.add(bubbling(b - a, 14), a, .05); X.add(yoohoo(.8, .28, far=.7), back_.at(6), .10); a, b = at['s_notfall']; [X.add(woodcreak(.35, 180, 700, 5 + i), a + .12 + .52 * i, .10) for i in range(3)]; [M.add(bassoon(f, .16), a + .06 + .25 * i, .40) for i, f in enumerate((164.8, 155.6, 164.8, 196.0, 164.8, 155.6))]
a, b = at['s_behind']; X.add(rub(.30, 220, 1300), a + .10, .16); a, b = at['s_nobody']; B.add(doorwind(b - a), a, .12); X.add(owl(560)[:int(.75 * SR)], a + .55, .07, .1)
# ---- he waited ----
a, b = at['s_driver']; M.add(orch_hit(98.0, .5), end.at(3) - .02, .30); X.add(honk(494, .12), end.t1 - end.t1 + a + .62, .13); X.add(honk(494, .20), a + .78, .13); a, b = at['s_meter']; X.add(kaching(), a + .06, .13)
X.add(ding(1318.5), end.at(7), .12); a, b = at['s_last']; [M.add(string(f, 1.2, .7), a + .30 + .25 * i, .30, .2) for i, f in enumerate((392.0, 493.9, 587.3, 523.3))]; M.add(string(130.8, 1.0), a + 1.05, .45)
M.b *= .80
clear_words(E, V, M, X, B, more={'wave': 10, 'end': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'gg03', V, M, X, B)
