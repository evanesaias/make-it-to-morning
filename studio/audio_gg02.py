from sound_more import *
import gg02 as E
# GG02. A lounge band that cannot sleep either: an upright bass alone, and after every beep it starts again with one more player. The beep cuts it dead each time. In the desert one slide guitar, then nothing at all, then the beep.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); hook, bat, new, ceil, fire, none, pers, house_, ins, des, happy, end = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V); BP = E.BEEP
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; q = .25
BASS = (82.4, 98.0, 110.0, 123.5, 130.8, 123.5, 110.0, 98.0, 110.0, 130.8, 146.8, 164.8, 123.5, 116.5, 110.0, 92.5)
VIB = {1: 392.0, 3: 493.9, 4: 587.3, 7: 659.3, 9: 587.3, 12: 493.9, 15: 466.2, 17: 440.0, 19: 523.3, 20: 659.3, 23: 784.0, 25: 740.0, 28: 622.3, 31: 493.9}
def lounge(a, b, n, k0=0, g=1.0):
    """n players: 1 bass, 2 brushes, 3 vibes, 4 a reed, 5 loud."""
    for k in range(int((b - a) / q + .001)):
        t = a + k * q; j = k + k0; M.add(upright(BASS[j % 16], .34 if k < int((b - a) / q) - 1 else .2), t, .52 * g, -.1); sw = t + q * .64
        if n > 1: M.add(brush(.10), t, .10 * g, .3); M.add(rim(), sw, .10 * g if j % 2 else 0, .3)
        for i in (0, 1):
            f = VIB.get((2 * j + i) % 32)
            if f and n > 2: M.add(vibes(f, .9), t if i == 0 else sw, .15 * g, .3)
            if f and n > 3: M.add(reed(f / 2, .20), t if i == 0 else sw, .13 * g, -.3)
        if n > 4: M.add(tuba(BASS[j % 16] / 2, .20), t, .45 * g); M.add(drum(70, .2), t, .16 * g if j % 2 == 0 else 0); M.add(clap(), t, .12 * g if j % 2 else 0)
def stop(t): M.add(upright(77.8, .18), t, .0)
for i, b in enumerate(BP): X.add(smokebeep(.26, 2640.0, .20), b, [.34, .30, .30, .28, .32, .30, .30, .30, .38][i])
cut = lambda i: BP[i] - .02
B.add(crickets(at['s_batt'][0]), 0, .03); lounge(hook.t0, bat.t1 + .24, 1); X.add(squeak(.18, 300), .22, .04); X.add(lampclick(5, False), at['s_batt'][0] + .02, .35); X.add(woodcreak(.5), at['s_batt'][0] + .1, .06); X.add(click(1600), bat.t1 - .10, .35); a = at['s_smug'][0]; X.add(rub(.2, 200, 1400), a, .12); X.add(small_yawn(.3)[:int(.3 * SR)], a, .05)
lounge(new.t0, cut(2), 2, 4); X.add(clunk(420, .3), new.at(5) - .06, .20); X.add(reeltick(4), new.at(5) - .30, .16); X.add(rub(.16, 260, 1500), new.at(5) + .36, .16); X.add(plip(480), new.at(5) + .52, .16); a = at['s_newone'][0]; X.add(ding(1318.5), a + .02, .10); X.add(click(1500), a, .3); X.add(shimmer((1046.5, 1318.5, 1568.0), .05, .6), a + .04, .05)
lounge(ceil.t0, ceil.t1 + .02, 3, 12); X.add(knock(200), ceil.at(0) - .02, .25); X.add(knock(200), ceil.at(0) + .16, .22); a = at['s_attic'][0]; X.add(crack_ if 0 else thump(80), a + .02, .5); X.add(rub(.35, 300, 2600), a + .03, .28); X.add(knock(150), a + .05, .3)
a, b = at['s_truck']; X.add(firesiren(b - a), a, .16); X.add(pickup(b - a, 40, 30), a, .14); X.add(brakes(.4), a + .16, .07); lounge(a, fire.at(12) - .06, 4, 0); X.add(footsteps(.8, 7, 3, many=3), at['s_four'][0], .22)
a, b = at['s_watch']; [X.add(tick(1900 if i % 2 else 2300), a + .02 + i * .1185, .10 + .006 * i) for i in range(int((fire.t1 + 1.0 - a) / .1185))]; B.add(crickets(none.t1 - fire.at(12)), fire.at(12), .05)
a, b = at['s_leave']; X.add(doorslam(.6), a + .32, .42); M.add(tuba(65.4, .5), none.t1 + .02, .4); X.add(clank(300, .4), none.t0 - .02, .03)
a, b = at['s_personal']; [M.add(orch_hit(f, .5), a + d, g) for f, d, g in ((82.4, .02, .5), (98.0, .36, .45))]; X.add(whoosh(.3), a, .2); lounge(at['s_noceil'][0], cut(5), 5, 0); [X.add(thump(64), t, .5) or X.add(crunch(.22), t + .01, .30) or X.add(dishes(.5, 9, s), t + .05, .10) for s, t in enumerate((at['s_noceil'][0] + .02, at['s_noceil'][0] + .52, at['s_noceil'][0] + 1.02, at['s_nowalls'][0] + .02, at['s_nowalls'][0] + .52, at['s_nowalls'][0] + 1.02))]
X.add(meow(500, .35), pers.t1 + .02, .06, -.4); lounge(house_.t0, cut(6), 5, 8); X.add(giantstep25(1.2, 3, .6), house_.t0 - .05, .30); [X.add(knock(130 + 20 * i), house_.t0 + .1 + .07 * i, .22) for i in range(6)]; B.add(doorwind(at['s_insure'][0] - house_.t0), house_.t0, .05); X.add(bird(3300, 2), house_.t1 + .02, .05, .6)
a = ins.t0; lounge(a, ins.at(13) - .1, 1, 0, .8); X.add(smallcough(), a - .02, .05); X.add(scribble(.22), ins.at(12) - .02, .28); X.add(scribble(.20), ins.at(16) - .08, .28); X.add(scribble(.16), ins.t1 - .04, .30); X.add(bird(3100, 5), at['s_both'][0] + .02, .05, .5)
# ---- the desert ----
X.add(woodcreak(.4), at['s_settle'][0] + .30, .12); X.add(thump(90), at['s_settle'][0] + .33, .35)
for t0, f, d in ((0, 164.8, .9), (.62, 196.0, .5), (.92, 220.0, 1.1), (1.75, 196.0, .5), (2.05, 164.8, 1.2), (3.0, 146.8, .5), (3.3, 164.8, 1.4)): M.add(twangy(f, d + .4, 2), des.t0 + t0, .30, -.2)
B.add(doorwind(happy.t1 - des.t0), des.t0, .10); X.add(gull(900, 1), at['s_sign'][0] + .5, .035, .5); [X.add(footfall(np.random.default_rng(i)), des.t0 + .1 + .35 * i, .22) for i in range(3)]
for i, f in enumerate((329.6, 415.3, 493.9, 659.3, 622.3, 493.9, 415.3, 493.9, 659.3)): M.add(vibes(f, 1.6), happy.t0 + .02 + .30 * i, .17, .3 * (-1) ** i)
M.add(pad((164.8, 246.9, 329.6, 415.3), happy.t1 - happy.t0 + .3, .5, .8, 1200), happy.t0, .22); B.add(crickets(BP[8] - happy.t1 - .30), happy.t1, .04); a = BP[8]
X.add(squeak(.12, 420), a + .10, .05); M.add(upright(82.4, .8), end.at(1) - .02, .55); M.add(upright(77.8, 1.0), end.at(3) + .02, .55); a = at['s_hold'][0]; X.add(rub(.16, 260, 1500), a + .02, .18); M.add(tuba(41.2, .9), a + .52, .55); B.add(crickets(TOT - end.t0), end.t0, .03)
M.b *= .78
clear_words(E, V, M, X, B, more={'hook': 10, 'end': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'gg02', V, M, X, B)
