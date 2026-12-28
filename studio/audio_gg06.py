from sound_more import *
import gg06 as E
# GG06. The bank's own hold music: an electric piano, vibes and a shaker, far too friendly. It goes a third lower for the secret, stops dead for "Holy sh*t", comes back prouder, and ends on "Biscuit is correct!" with a fanfare. From there on there is no tune at all: a purr, a dial, a clock, three knocks and water.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); weak, cap, feel, fine, honey, boat, holy, strong, quest, easy, wrong, rem, quiet, corr, turn, phone, end = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; q = .225
CH = ((293.7, 370.0, 440.0, 554.4), (246.9, 293.7, 370.0, 440.0), (329.6, 392.0, 493.9, 587.3), (277.2, 392.0, 440.0, 493.9)); BS = (73.4, 61.7, 82.4, 55.0)
MEL = {0: 740.0, 2: 880.0, 3: 740.0, 5: 659.3, 6: 587.3, 8: 740.0, 11: 587.3, 14: 554.4, 16: 587.3, 18: 784.0, 19: 659.3, 21: 587.3, 22: 493.9, 24: 554.4, 26: 659.3, 28: 784.0, 30: 659.3}
def hold(a, b, n=1, k0=0, sh=1.0, g=1.0):
    """n: 1 piano and vibes, 2 with bass and shaker, 3 strings on top."""
    for k in range(int((b - a) / q + .001)):
        t = a + k * q; j = (k + k0) % 32; c = j // 8
        if j % 8 in (0, 3, 6): [M.add(epiano(f * sh, .55), t + .006 * i, .085 * g, -.25) for i, f in enumerate(CH[c])]
        if j in MEL: M.add(vibes(MEL[j] * sh, .7), t, .15 * g, .25)
        if n > 1: M.add(shaker(.09), t, .07 * g * (1 if j % 2 else .6), .4); M.add(upright(BS[c] * sh * (1.5 if j % 8 == 6 else 1), .34), t, .34 * g, -.05) if j % 8 in (0, 4, 6) else None
        if n > 2 and j % 8 == 0: M.add(pad(tuple(f * sh / 2 for f in CH[c]), q * 8, .1, .3, 1700), t, .20 * g)
def keys(a, b, r=10.5, g=.16, s=1): r_ = np.random.default_rng(s); t = a; [X.add(click(1100 + 500 * r_.random()), a + i / r + r_.uniform(0, .03), g * r_.uniform(.6, 1), r_.uniform(-.2, .2)) for i in range(int((b - a) * r))]
def bad(t, g=.11): [M.add(fm(f, .16, 1.6), t + d, g) for f, d in ((311.1, 0), (233.1, .13))]
B.add(mains(corr.t0, 60.0, .5), 0, .008); B.add(crickets(at['s_clock'][0]), 0, .010)
# ---- the bank asks ----
bad(weak.t1 + .02); hold(weak.t1 + .30, fine.at(5) - .10, 1); keys(cap.t0 + .3, at['s_feel'][0] - .05); bad(feel.t0 - .10, .07); X.add(breath_out(.5), fine.t0 - .16, .10)
a, b = at['s_lonely']; [X.add(click(1300 - 40 * i), a + .10 + i * (b - a - .65) / 6 + .08, .24) for i in range(6)]; [M.add(vibes(f, 1.2), honey.t0 - .10 + .12 * i, .14, .2) for i, f in enumerate((740.0, 587.3, 440.0))]
a, b = at['s_secret']; hold(a, holy.t0 - .52, 2, 8, .794, .9); X.add(squeak(.12, 700), a + .02, .03); X.add(squeak(.12, 640), a + .5, .03); a, b = at['s_types']; keys(a, b, 15, .22, 3); X.add(gulps(1), a - .25, .16)
a, b = at['s_boat']; B.add(lapping(b - a), a, .16); X.add(cork(), a + .04, .34); X.add(bubbling(b - a - .2, 26), a + .2, .20, .3); X.add(under(foghorn(.9, 116.5), 900), boat.t1 - .15, .16, .3)
a, b = at['s_enter']; X.add(clunk(500, .2), a + .04, .09); M.add(tape_stop(epiano(233.1, .5) + epiano(293.7, .5), .4) if 0 else reverse_swell(vibes(587.3, .6), .5), a + .10, .05)
# ---- strong ----
a, b = at['s_strong']; [M.add(vibes(f, 1.0), a + .04 + .07 * i, .15, .2) for i, f in enumerate((587.3, 740.0, 880.0, 1174.7))]; X.add(ding(1174.7), a + .36, .08); hold(at['s_quest'][0], wrong.at(2) - .04, 3, 0, 1.0, .95)
bad(wrong.at(2) - .02, .24); X.add(buzz()[:int(.4 * SR)], wrong.at(2), .06); a, b = at['s_catbeat']; X.add(tick(1500), a + .12, .10); X.add(tick(1500), a + .42, .10)
# ---- last spring ----
a, b = at['s_rem']; hold(a, at['s_mad'][0] - .05, 1, 24, .794, .8); a, b = at['s_mad']; X.add(scrape_snow(.25) if 0 else rub(.30, 500, 2400), a + .30, .16); X.add(dishes(.5, 9), a + .94, .30); X.add(clink(), a + .95, .16); X.add(meow(480, .3), a + .10, .08, .2)
a, b = at['s_biscuit']; X.add(bark(), rem.t1 + .03, .22, .3); X.add(panting(b - a + .3), a + .05, .05); [M.add(tuba(f, .2), a + .03 + .2 * i, .34) for i, f in enumerate((73.4, 110.0, 73.4, 110.0))]; a, b = at['s_dogrun']; [M.add(tuba(f, .18), a + .06 + .2 * i, .34) for i, f in enumerate((73.4, 110.0, 82.4, 123.5, 73.4, 110.0, 73.4, 55.0, 73.4)) if a + .06 + .2 * i < b - .1]; [M.add(reed(f, .13), a + .06 + .1 * i, .07) for i, f in enumerate((587.3, 659.3, 740.0, 587.3, 659.3, 493.9, 587.3, 740.0, 880.0, 740.0, 659.3, 587.3, 554.4, 659.3, 587.3)) if a + .06 + .1 * i < b - .1]; X.add(footsteps(b - a, 9, 4), a, .16)
# ---- very quietly ----
a, b = at['s_quiet']; X.add(gulps(1), a + .35, .22); a, b = at['s_finger']; [X.add(click(900), a + .10 + (b - a - .25) * (i + .5) / 7.99, .13) for i in range(7)]
a, b = at['s_corr']; [M.add(orch_hit(f, .5), a + dt, g) for f, dt, g in ((146.8, .0, .30), (146.8, .22, .20), (196.0, .44, .34))]; [M.add(vibes(f, 1.2), a + .44 + .06 * i, .17) for i, f in enumerate((587.3, 740.0, 880.0, 1174.7, 1480.0))]; X.add(partyhorn(.6, 440.0), a + .05, .12); X.add(kaching(), corr.t1 - .10, .20)
# ---- behind him ----
a, b = at['s_confetti']; X.add(tick(1400), a + .12, .12); a = at['s_noturn'][0]; B.add(bigpurr(at['s_phone'][0] - a), a + .05, .16); M.add(pad((73.4, 110.0, 116.5), at['s_phone'][0] - a, .8, .4, 700), a, .26); X.add(heartbeat(1.0), turn.t0 + 1.0, .26); X.add(creak(.4, 210, 260), turn.t0 + .75, .04)
a, b = at['s_sawboat']; M.add(string(146.8, 1.0, .5), turn.at(12), .20); M.add(string(116.5, 1.4, .5), turn.at(16), .26); X.add(bubbling(.6, 7), turn.at(16) + .15, .12)
a, b = at['s_phone']; X.add(clunk(620, .25), a + .20, .30); [X.add(dtmf(*f, .09), phone.t1 + .06 + .11 * i, .10) for i, f in enumerate(((770, 1336), (852, 1209), (697, 1477), (770, 1209)))]
a, b = at['s_clock']; [X.add(tick(2000), a + .04 + .085 * i, .17) for i in range(8)]; ks = end.at(5) if 0 else end.at(6) + .02; [X.add(knock(170, .16), ks + d, .55) for d in (0, .20, .40)]
a, b = at['s_kevin']; X.add(woodcreak(.5), a, .16); r = np.random.default_rng(4); [X.add(plip(700 + 700 * r.random()), a + .25 + i * .17 + r.uniform(0, .06), .15, r.uniform(-.4, .4)) for i in range(int((TOT - a - .3) / .17))]; a, b = at['s_stare']; M.add(under(foghorn(1.1, 73.4), 700), a - .1, .075); X.add(splat(.5), end.t1 + .30, .07); X.add(gull(1450, 2), end.t1 + .45, .05, .4)
M.b *= .60
clear_words(E, V, M, X, B, more={'weak': 10, 'holy': 10, 'rem': 11, 'end': 10, 'turn': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'gg06', V, M, X, B)
