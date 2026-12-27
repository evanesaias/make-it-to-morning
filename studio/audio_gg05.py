from sound_more import *
import gg05 as E
# GG05. The kind of tune that plays under an instruction film: four bars, vibraphone and a plucked bass. Every step starts it again one tone higher and one instrument bigger, up to a brass band at the Ferris wheel. Nine feet of screw get one cello. After the moon it is the first four bars again, on a music box.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, end = E.ST; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; q = .235
MEL = {0: 0, 2: 4, 3: 7, 4: 9, 6: 7, 8: 5, 10: 9, 11: 12, 12: 14, 14: 12, 16: 11, 18: 7, 19: 5, 20: 4, 22: 2, 24: 0, 26: 4, 27: 7, 28: 12}
LOW = (0, 0, 5, 5, 7, 7, 0, 0); up = lambda b, n: b * 2 ** (n / 12)
def film(a, b, key, n, g=1.0, k0=0):
    """n players: 1 vibraphone and pluck, 2 shaker, 3 reed, 4 claps and upright, 5 tuba and drum."""
    c = 261.6 * 2 ** (key / 12)
    for k in range(int((b - a) / (q / 2) + .001)):
        t = a + k * q / 2; j = (k + k0) % 32; bar = j // 4
        if j in MEL: M.add(vibes(up(c, MEL[j]), .8), t, .17 * g, .25); n > 2 and M.add(reed(up(c, MEL[j]), .16), t, .09 * g, -.3); n > 4 and M.add(reed(up(c / 2, MEL[j]), .18), t, .12 * g, -.1)
        if k % 2 == 0:
            r = up(c / 2, LOW[bar]); odd = (j // 2) % 2; M.add(pluck(r if not odd else up(r, 7 if bar % 2 else 4), .3, 1500), t, .30 * g, -.2)
            if n > 1: M.add(brush(.06), t + q / 2, .07 * g, .35)
            if n > 3: M.add(upright(r / 2, .28), t, .40 * g); odd and M.add(clap(), t, .12 * g, -.2)
            if n > 4: M.add(tuba(r / 2, .20), t, .42 * g) if not odd else None; M.add(drum(70, .2), t, .20 * g) if not odd else None
def page(o): X.add(crinkle(.14, 3), o.t0 - .06, .16, -.4)
[page(o) for o in E.ST[1:]]
# 1 to 4
a, b = at['s_build']; film(.02, s2.t0 - .08, 0, 1); [X.add(knock(300 + 40 * i, .10), .27 + .06 * i, .24, -.4 + .15 * i) for i in range(6)]; [X.add(knock(420, .09), .10 + .185 * (2 * i + 1), .12) for i in range(4)]; X.add(whoosh(.25), 0, .10)
a, b = at['s_floor']; film(a, s2.at(9) - .1, 2, 1); X.add(clink(3100, 1), a + .28, .30); X.add(clink(3400, 2), a + .50, .16); X.add(clink(3700, 3), a + .70, .08); X.add(pop(620), s2.at(6) - .06, .16); a, b = at['s_normal']; film(a, b, 2, 1, .8, 16)
a, b = at['s_dontlook']; film(a, s3.at(2) - .04, 4, 2); X.add(rub(.25, 220, 1300), a + .1, .10); X.add(buzz(), s3.at(3) - .04, .075); film(s3.at(3) + .3, b - .05, 4, 2, .8, 8)
a, b = at['s_crawls']; [X.add(rub(.14, 220, 1300), a + .05 + .24 * i, .16) for i in range(3)]; film(a, at['s_caught'][0] + .25, 6, 2, .7); a, b = at['s_caught']; X.add(floorboard(.4), s4.at(2) - .06, .10); X.add(gulps(1), s4.t1 + .12, .14)
# 5
a, b = at['s_chair']; film(a, b - .04, 6, 3); [X.add(reeltick(3, .04), a + .10 + .27 * i, .13) for i in range(6)]; X.add(ding(1318.5), b - .16, .09); a, b = at['s_sits']; f = s5.at(9); film(a, f - .04, 6, 3, .8, 16); X.add(woodcreak(.3), a + .05, .08); X.add(clink(2300, 4), f + .22, .34, .3); X.add(clink(2500, 5), f + .42, .16, .3); X.add(woodcreak(.35), f + .22, .16); X.add(crunch(.25), f + .56, .5); X.add(thump(70), f + .60, .6); X.add(bones(5, 4), f + .60, .20)
# 6
a, b = at['s_door']; film(a, b - .02, 8, 4); [X.add(reeltick(3, .04), a + .10 + .25 * i, .13) for i in range(5)]; a, b = at['s_doorfalls']; X.add(woodcreak(.35), a, .16); X.add(doorslam(.8), a + .42, .55); X.add(thump(52), a + .42, .6); X.add(whoosh(.3), a + .10, .12); film(a + .70, b, 8, 4, .85, 8)
a, b = at['s_car']; film(a, b - .04, 9, 4, .85); [X.add(reeltick(3, .045), a + .08 + .24 * i, .15) for i in range(6)]; a, b = at['s_carbits']; X.add(twang(150, .5), a + .02, .20); X.add(carcrash(1.0, 11, .5, .2)[:int(.95 * SR)], a + .18, .34); X.add(hubcap(1.1), a + .50, .16, .5); X.add(squeak(.2, 700), a + .10, .06); X.add(honk(415, .30), a + .72, .09, .2)
# 7
a, b = at['s_putdown']; M.add(pad((146.8, 220.0, 311.1), b - a, .1, .3, 900), a, .16); [M.add(bassoon(f, .16), a + .10 + .47 * i, .30) for i, f in enumerate((146.8, 155.6, 164.8, 174.6, 185.0))]; X.add(rub(.25, 220, 1300), s7.at(2), .10); X.add(whistle(880, .5), s7.t1 - .32, .02)
# 8
a, b = at['s_ferris']; film(a, s8.t1 + .06, 11, 5, .8); [X.add(clank(300, .3), a + .15 + .40 * i, .12) for i in range(4)]; a, b = at['s_rolls']; X.add(deep_groan(.6), a - .03, .30); X.add(thump(46), a + .12, .5); X.add(incoming_(.01) if 0 else pass_by(1.0, 60, 500), a + .20, .27); [X.add(clank(240 + 30 * i, .3), a + .26 + .13 * i, .16, -.2 + .12 * i) for i in range(6)]; a, b = at['s_town']; X.add(pass_by(.75, 80, 800), a, .34); [X.add(clank(330, .25), a + .08 + .15 * i, .10, -.6 + .3 * i) for i in range(5)]; X.add(jingle(.35), a + .3, .05); X.add(slurp(.35), b - .30, .10, .4)
# 9
a, b = at['s_nine']; X.add(thump(44), a + .16, .6); X.add(clank(150, .9), a + .16, .22); [M.add(string(f, 1.5, .5), s9.at(2) + .52 * i, .26, .1) for i, f in enumerate((220.0, 207.7, 174.6, 164.8, 146.8, 164.8, 138.6, 146.8))]; X.add(sniff(3), s9.at(12) + .30, .09); X.add(sniff(2), s9.t1 + .06, .09)
# 10
a, b = at['s_looksup']; B.add(crickets(at['s_turn'][0] - a), a, .03); X.add(owl(392), a + .55, .06, .5); a, b = at['s_moon']; [M.add(vibes(f, 2.0), a + .03 + .16 * i, .15, -.3 + .15 * i) for i, f in enumerate((277.2, 370.0, 466.2, 554.4, 740.0))]; M.add(pad((138.6, 185.0, 277.2, 370.0), b - a + .1, .3, .3, 1500), a, .24); a, b = at['s_think']; [M.add(bassoon(f, .15), a + .85 + .30 * i, .30) for i, f in enumerate((138.6, 146.8, 155.6, 174.6))]
# 11
a, b = at['s_ladder']; [X.add(clank(520 + 20 * (i % 2), .15), a + .05 + .155 * i, .08) for i in range(4)]; M.add(pad((146.8, 220.0, 293.7), s11.at(5) - a + .3, .2, .15, 1600), a, .30); [M.add(drum(62, .3), a + .235 * i, .16 + .02 * i) for i in range(int((s11.at(5) + .2 - a) / .235))]; [M.add(string(f, .5, .7), s11.at(2) + .235 * i, .20, .2) for i, f in enumerate((293.7, 311.1, 329.6, 349.2, 370.0, 392.0, 415.3))]; [X.add(rub(.22, 160, 700), s11.at(2) + .05 + .37 * i, .18) for i in range(4)]; X.add(creak(.5, 120, 170), s11.at(5) + .22, .30); B.add(doorwind(at['s_falls'][0] - at['s_turn'][0]), at['s_turn'][0], .10)
a, b = at['s_lefty']; f = s11.t1 + .20; X.add(cork(), f, .50); X.add(slide_whistle(1100, 260, b - f), f + .04, .07); a, b = at['s_falls']; h = a + (b - a) * .55; X.add(incoming_(h - a), a, .13, -.3); X.add(boom(1.3, 46), h - .02, .7); X.add(crunch(.3), h, .5); X.add(dishes(.6, 16), h + .04, .22); X.add(bark(.16), h + .22, .10, .4)
# done
a, b = at['s_congr']; X.add(partyhorn(.55, 261.6), end.at(1) - .22, .10, -.3); X.add(poof(.4), a + .02, .10); [M.add(mbox(up(261.6, n), 1.2), a + .06 + dt, .16) for n, dt in ((0, 0), (4, .47), (7, .70), (9, .94), (7, 1.41), (5, 1.88), (9, 2.35), (12, 2.58))]; a, b = at['s_left']; M.add(shimmer((523.3, 659.3, 784.0, 1046.5), .06, 1.2), end.at(9) - .05, .12); [M.add(mbox(up(261.6, n), 1.2), end.at(6) + .5 + dt, .13) for n, dt in ((14, 0), (12, .47), (11, .94), (7, 1.41), (5, 1.64))]; B.add(neonhum(b - a, False), a, .012)
a, b = at['s_plink']; X.add(clink(3100, 1), a + .62, .32, -.2); X.add(clink(3400, 2), a + .82, .17, -.2); X.add(clink(3700, 3), a + .98, .09, -.2)
M.b *= .74
clear_words(E, V, M, X, B, more={'s1': 9, 'end': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'gg05', V, M, X, B)
