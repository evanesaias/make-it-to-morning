from sound_more import *
import gg04 as E
# GG04. A soul shuffle that gets hired along with him: finger snaps and a bassoon (the pigeon) in the park, an electric piano when there is a manager, the whole band at the fryer, strings on the best day of his life. "So you ask for a raise" cuts it dead. A swan is two tubas. On the bench the bassoon plays the first two bars once more, slowly, and then there is only the park.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); hook, line_, kei, shift, fryer, month, raise_, swan_, out_, bench, dont, end = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; q = .27
ROOT = (87.3, 87.3, 73.4, 73.4, 98.0, 98.0, 65.4, 65.4); CHD = ((349.2, 440.0, 523.3), (293.7, 349.2, 440.0), (293.7, 392.0, 466.2), (329.6, 392.0, 466.2))
WALK = (1, 1.25, 1.5, 1.68); MEL = {0: 174.6, 3: 220.0, 5: 261.6, 6: 293.7, 8: 293.7, 11: 261.6, 13: 220.0, 16: 233.1, 19: 293.7, 21: 349.2, 22: 392.0, 24: 349.2, 27: 311.1, 29: 293.7, 30: 261.6}
def shuffle(a, b, n, k0=0, g=1.0):
    """n: 1 snaps, bass and bassoon, 2 electric piano, 3 brushes and claps, 4 reeds, 5 tuba and drum."""
    for k in range(int((b - a) / q + .001)):
        t = a + k * q; j = (k + k0) % 16; bar = j // 4; sw = t + q * .66; M.add(upright(ROOT[bar * 2] * WALK[j % 4], .30), t, .48 * g, -.1)
        if j % 2: M.add(snap(), t, .20 * g, .3)
        for i, x in ((0, t), (1, sw)):
            f = MEL.get(2 * j + i)
            if f: M.add(bassoon(f, .20), x, .30 * g, .15)
            if f and n > 3: M.add(reed(f * 2, .16), x, .10 * g, -.35)
        if n > 1 and j % 4 in (1, 3): [M.add(epiano(f, .5), sw if j % 4 == 1 else t, .085 * g, -.3) for f in CHD[bar]]
        if n > 2: M.add(brush(.10), t, .09 * g, .35); M.add(brush(.06), sw, .05 * g, .35); M.add(clap(), t, .13 * g, -.2) if j % 2 else None
        if n > 4: M.add(tuba(ROOT[bar * 2] / 1, .22), t, .32 * g) if j % 2 == 0 else None; M.add(drum(70, .2), t, .18 * g) if j % 2 == 0 else None
def coo(t, f=330.0, g=.12, pan=0.0):
    d = .52; n = T(d); fr = f * (1 + .16 * np.sin(np.pi * np.clip(n / d, 0, 1)) + .035 * np.sin(2 * np.pi * 26 * n)); X.add(filt(np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * n / d) ** .7 * (.7 + .3 * np.sin(2 * np.pi * 26 * n)), 1200), t, g, pan)
park = lambda a, b, g=.035: B.add(leaves(b - a, 249, 20), a, g * .6)
# ---- the park ----
a0 = .03; shuffle(a0, at['s_tells'][0] - .02, 1); park(0, kei.t1); coo(at['s_fry'][0] + .32, 340, .10); a, b = at['s_eat']; [X.add(crunch(.09), a + .10 + .2 * i, .26) for i in range(3)]; a, b = at['s_tells']; X.add(mumble(.35, 420, 4), a + .02, .07, -.2); M.add(upright(87.3, .5), hook.at(8) + .02, .5); X.add(squeak(.08, 900), hook.at(8), .03); coo(hook.t1 + .02, 300, .10, .3)
a, b = at['s_forty']; shuffle(a, kei.t0 - .06, 1, 0, .95); [coo(a + .1 + .21 * i, 270 + 37 * (i * 5 % 7), .06, -.6 + .2 * i) for i in range(7)]; a, b = at['s_queue']; X.add(footsteps(b - a, 14, 5, many=4), a, .10); a, b = at['s_bag']; X.add(crinkle(.3, 2), a + .03, .22); X.add(ding(1318.5), line_.t1 + .03, .07)
a, b = at['s_parts']; shuffle(kei.t0, shift.t0 - .05, 2); X.add(flutter(.55), a + .16, .10); X.add(footsteps(b - a, 10, 6, many=5), a, .10)
a, b = at['s_keith']; M.add(orch_hit(87.3, .4), a + .02, .20); a, b = at['s_late']; X.add(knock(620, .06), kei.at(17), .14, -.4); X.add(knock(620, .06), kei.at(17) + .16, .14, -.4); [X.add(tick(1900), a + .1 + .5 * i, .10, -.4) for i in range(5)]
a, b = at['s_huh']; [M.add(epiano(f, 1.3), a + .05, .10) for f in (311.1, 370.0, 440.0)]; X.add(small_yawn(.3)[:int(.3 * SR)] if 0 else gulps(1), shift.t1 - 1.5, .0); a, b = at['s_note']; [X.add(scribble(.11, 3 + i), a + .15 + .125 * i, .30) for i in range(7)]; coo(b - .42, 250, .07)
# ---- 5 AM ----
a, b = at['s_5am']; X.add(clunk(420, .3), a + .22, .40, -.3); X.add(click(1500), a + .20, .3, -.3); B.add(mains(at['s_eom'][0] - a, 60.0, .6), a, .012); X.add(big_yawn(.9), a + .85, .05); a, b = at['s_hat']; X.add(pop(420), a + .19, .16); shuffle(fryer.at(5) - .05, month.t0 - .06, 4, 0, .95)
a, b = at['s_frying']; B.add(sizzle(at['s_eom'][0] - a), a, .17); X.add(clank(520, .3), a + .05, .12); a, b = at['s_900']; [coo(a + .04 + .085 * i, 260 + 31 * (i * 7 % 9), .055, -.8 + .13 * i) for i in range(13)]; B.add(crowd(b - a, 8), a, .03); a, b = at['s_thanks']; X.add(chomp(), a + .10, .13); X.add(rub(.15, 300, 2000), a + .95, .10); [X.add(footfall(np.random.default_rng(i)), a + 1.1 + .16 * i, .10) for i in range(4)]
# ---- the best day ----
a, b = at['s_eom']; [M.add(vibes(f, 1.4), a + .02 + .09 * i, .15, .3) for i, f in enumerate((349.2, 440.0, 523.3, 698.5, 880.0))]; shuffle(month.t0 + .02, at['s_wing'][0] - .02, 5, 0, .85); X.add(shutter(), a + .10, .16); a, b = at['s_plaque']; [X.add(flutter(.5, 17 + i), a + .02 + .1 * i, .09, -.5 + .5 * i) for i in range(3)]; X.add(partyhorn(.5, 349.2), a + .05, .09, -.3)
S = at['s_wing'][0]; [M.add(pad(c, 1.25, .25, .4, 1900), S + i * 1.06, .30) for i, c in enumerate(((174.6, 261.6, 349.2, 440.0), (146.8, 220.0, 293.7, 349.2), (196.0, 293.7, 349.2, 466.2), (174.6, 261.6, 349.2, 523.3)))]; [M.add(string(f, 1.1, .6), S + .05 + .265 * i, .24, .2) for i, f in enumerate((349.2, 440.0, 523.3, 587.3, 523.3, 440.0, 392.0, 466.2, 587.3, 698.5, 659.3, 587.3, 523.3, 698.5))]; X.add(rub(.16, 260, 1400), month.at(14), .12, .2); a, b = at['s_tear']; X.add(sniff(2), a + .55, .08); X.add(sniff(2), a + 2.05, .07)
# ---- the raise ----
a, b = at['s_raise']; shuffle(a + .02, raise_.t1 - .10, 2, 0, .8); a, b = at['s_stare']; [X.add(tick(1700), a + .06 + .27 * i, .15) for i in range(3)]; X.add(smallcough(), a + .42, .0); a, b = at['s_calls']; X.add(clunk(300, .3), swan_.at(1) + .10, .28); X.add(buzz()[:int(.35 * SR)], swan_.at(1) + .14, .05)
a, b = at['s_swan']; X.add(fist_on_door(.6), a - .02, .22); [M.add(tuba(f, .5), a + dt, .60) for f, dt in ((43.7, .02), (46.2, .48), (43.7, .94), (41.2, 1.40))]; M.add(orch_hit(87.3, .5), swan_.at(6) - .02, .30); X.add(flutter(.4, 12), a + .22, .30); a, b = at['s_swanface']; X.add(gatorhiss(.7), a + .06, .10)
a, b = at['s_out']; ld = out_.at(5) + .06; X.add(slide_whistle(420, 1100, ld - a - .06), a + .02, .055); X.add(doorslam(.5), a - .02, .30); X.add(thump(58), ld, .70); X.add(crunch(.2), ld + .01, .22); X.add(plip(600), ld + .30, .10)
a, b = at['s_sever']; X.add(crinkle(.35, 4), a + .10, .22); [X.add(tick(1500), a + .5 + .25 * i, .0) for i in range(2)]; X.add(cork(), out_.at(11) - .06, .26); M.add(bassoon(116.5, .28), out_.t1 + .10, .34); M.add(bassoon(87.3, .45), out_.t1 + .40, .36)
# ---- the bench ----
a = at['s_bench'][0]; park(a, TOT, .05); B.add(crickets(TOT - a), a, .018); [M.add(bassoon(f, d), a + .05 + dt, .26) for f, dt, d in ((174.6, 0, .34), (220.0, .52, .30), (261.6, .92, .22), (293.7, 1.20, .5), (261.6, 1.85, .30), (220.0, 2.25, .55))]
a, b = at['s_lands']; X.add(flutter(.40, 16), a, .20, -.4); X.add(knock(260, .08), a + .36, .10, -.4); coo(at['s_two'][0] + .22, 300, .12, -.4)
a, b = at['s_give']; M.add(bassoon(174.6, .30), a + .10, .28); M.add(bassoon(220.0, .26), a + .42, .28); X.add(rub(.4, 220, 1200), a + .05, .07); [M.add(snap(), t, .16) for t in (TOT - .30,)]
M.b *= .64
clear_words(E, V, M, X, B, more={'hook': 10, 'end': 10, 'dont': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'gg04', V, M, X, B)
