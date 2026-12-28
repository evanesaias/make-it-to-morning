from sound_more import *
import gg119 as E
# GG119. A ball game: a stadium that never stops breathing, a drum line and a cheap organ that climbs a tone with every hope. Everything dies for "it's an automatic door", and one person coughs.
def shout(x): y = x + .5 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.3)
def radio(x): return shout(filt(x, 130, 'high'))
EFFECT['narrator'] = radio; EFFECT['dale'] = radio; GAIN.update(narrator=1.06, dale=1.10, woman=1.0)
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); hold, who, far, dumb, jog, hate, arm, thank, ten, evil, back_, auto, well, still = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
S_ = [(f.__name__, a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])]; at = {}; [at.setdefault(n, (a, b)) for n, a, b in S_]
def organ(f, d): n = int(d * SR); t = np.arange(n) / SR; v = 1 + .004 * np.sin(2 * np.pi * 6.2 * t); x = sum(a * np.sin(2 * np.pi * f * k * t * v) for k, a in ((1, 1), (2, .6), (3, .35), (4, .28), (6, .12))); e = np.minimum(1, np.minimum(t / .008, (d - t) / .03)); return x * e * .28
MEL = (466, 0, 466, 523, 587, 0, 466, 0, 622, 0, 587, 523, 587, 0, 0, 0, 466, 0, 466, 523, 587, 0, 698, 0, 784, 698, 622, 523, 466, 0, 466, 0); BAS = (116.5, 87.3, 116.5, 87.3, 77.8, 87.3, 116.5, 87.3)
def march(a, b, n=2, e=.112, up=1.0, g=1.0):
    t, k = a, 0
    while t < b - .04:
        j = k % 32; f = MEL[j] * up
        if f: M.add(organ(f, .13), t, .20 * g, .15); n > 2 and M.add(organ(f * 2, .09), t, .08 * g, -.2)
        if j % 4 == 0: M.add(tuba(BAS[j // 4] * up, .15), t, .40 * g); M.add(drum(66, .2), t, .30 * g)
        if j % 4 == 2: n > 1 and [M.add(organ(c * up, .07), t, .07 * g, .3) for c in (233.1, 293.7, 349.2)]; M.add(gated(.08), t, .18 * g, -.1)
        n > 1 and j % 2 and M.add(brush(.04), t, .10 * g, .3); n > 2 and j % 8 > 5 and M.add(gated(.05), t + e / 2, .10 * g); t += e; k += 1
def hit(t, f=116.5, g=.28, b=.4): M.add(orch_hit(f, .5), t, g); X.add(boom(.7, 52), t, b)
def cheer(t, d, g=.22, s=1): X.add(roar(d, s), t, g)
quiet = at['s_silent'][0]; B.add(crowd(at['s_wait'][0] + .6, 8), 0, .07); B.add(crowd(quiet - back_.t0 + .1, 9), back_.t0 - .1, .10); B.add(crowd(TOT - still.at(1), 5), still.at(1), .10)
cheer(0, 1.6, .18, 1); a, b = at['s_booth']; march(.05, at['s_dale'][0] - .02, 2); a, b = at['s_dale']; hit(a, 87.3, .22, .35)
a, b = at['s_empty']; X.add(whistle(980, .9, 1), a + .15, .05); B.add(doorwind(b - a, 8), a, .10); X.add(smallcough(), b - .35, .05, .5)
a, b = at['s_far']; X.add(whoosh(.30), far.at(4) - .12, .34); X.add(ding(1568), far.at(4) + .08, .07); X.add(whoosh(.2), far.at(4) + .55, .22); [M.add(organ(f, .18), a + .05 + .14 * i, .12) for i, f in enumerate((349, 392, 415, 440))]; a, b = at['s_dumb']; hit(a, 77.8, .24, .42); cheer(a + .1, 1.4, .13, 2)
a, b = at['s_sees']; X.add(gasp(.35), a + .18, .26); a, b = at['s_jog']; [M.add(bassoon(f, .13), a + .02 + .165 * i, .30) for i, f in enumerate((116.5, 146.8, 116.5, 174.6, 116.5, 146.8, 130.8, 110.0, 116.5, 146.8, 116.5)) if a + .165 * i < b - .1]; X.add(footsteps(b - a, 3.0, 3), a, .26); [X.add(squeaky(.10, 1500 + 120 * (i % 2)), a + .08 + .33 * i, .04) for i in range(5)]
a, b = at['s_replay']; X.add(tape_zip(.4), a - .02, .10); X.add(scribble(.7), a + .22, .20); X.add(scribble(.3), a + .85, .18); X.add(pop(700), a + .92, .12); M.add(organ(233.1, .35), a + .1, .10); a, b = at['s_hates']; hit(a, 69.3, .26, .5); X.add(growl(.9, 60, 84), a + .1, .10)
a, b = at['s_arm']; X.add(creak(.7, 240, 420), a, .12); X.add(chatter(8, .07), a + .05, .10); march(at['s_cow'][0], at['s_thank'][0] - .05, 3, .100, 1.122); a, b = at['s_cow']; X.add(hooves(b - a, 300), a, .16); [X.add(bell(740, .6), a + .06 + .30 * i, .07) for i in range(3)]; X.add(moose_grunt(.55, 128, 3), a + .22, .30)
a, b = at['s_band']; [X.add(drum(120, .12), a + .1 * i, .22) for i in range(8)]; X.add(tuba(87.3, .3), a + .05, .40); X.add(tuba(116.5, .3), a + .42, .40); X.add(toot(698, .3), a + .2, .10, -.4); a, b = at['s_canoe']; [X.add(knock(180 - 10 * i, .2), a + .26 + .225 * i, .55) for i in range(4)]; X.add(clunk(110, .6), a + .28, .36)
a, b = at['s_thank']; X.add(buzz()[:int(.5 * SR)], thank.t1 + .02, .07); X.add(power_down(.9, 200), thank.t1 - .1, .12); M.add(organ(233.1, .4), a + .02, .10); M.add(organ(220.0, .5), a + .45, .10)
a, b = at['s_ten']; X.add(np.concatenate([gated(.05)[:int(.045 * SR)] for _ in range(36)]), a, .13); X.add(footsteps(b - a, 6.5, 5), a, .30); X.add(reverse_swell(orch_hit(174.6, .5), 1.1), ten.at(4) - .1, .14); cheer(a, 1.9, .16, 3)
a, b = at['s_wait']; X.add(rewind(vibes(784.0, .5), .3), a + .02, .08); [X.add(rub(.10, 300, 2200), a + .06 + .13 * i, .10) for i in range(3)]; X.add(slide_whistle(900, 330, .6), ten.at(8) + .1, .05); X.add(footsteps(1.0, 4, 6), ten.at(8) + .3, .22); [M.add(tuba(f, .25), ten.at(8) + .1 + .26 * i, .34) for i, f in enumerate((116.5, 110.0, 103.8, 98.0))]
a, b = at['s_evil']; B.add(crowd(b - a, 4), a, .015); a, b = at['s_die']; X.add(creak(.7, 300, 200), a, .14); X.add(whine(.45, 640), a + .15, .08)
a, b = S_[[i for i, s in enumerate(S_) if s[0] == 's_right'][1]][1:]; march(a, at['s_want'][0], 3, .098, 1.26, 1.05); cheer(a, 1.8, .22, 4); a, b = at['s_up']; cheer(a, 1.5, .24, 5); X.add(horn(.6), a + .2, .10, .5); X.add(shouting('gg119', 1.3), a, .12)
a, b = at['s_want']; [M.add(pad(c, .9, .1, .35, 1800), a + .65 * i, .30) for i, c in enumerate(((233.1, 293.7, 349.2, 466.2), (207.7, 311.1, 349.2, 523.3)))]; X.add(heartbeat(1.0), a + .1, .24); X.add(heartbeat(1.0), a + .75, .24)
# ---- nothing. Sixty thousand people hold their breath. ----
B.add(mains(still.at(1) - quiet, 60.0, .3), quiet, .006); X.add(plip(900), at['s_sign'][0], .0); X.add(neonhum(.8), at['s_sign'][0] + .02, .05); X.add(ding(1175), at['s_sign'][0] + .06, .07); X.add(power_down(.4, 300), auto.t1 + .02, .08); X.add(smallcough(), well.t0 - .25 + .02, .10, .6); a, b = at['s_rick']; X.add(squeak(.25, 1800), a + .02, .04)
a, b = at['s_still']; hit(a, 116.5, .24, .5); cheer(a, 1.9, .30, 6); cheer(a + .5, 1.8, .24, 7); march(a + .02, TOT, 3, .098, 1.122, 1.1); X.add(horn(.6), a + .5, .10, .5); X.add(firework(3, far=.5), a + .3, .12); X.add(shouting('gg119', 1.6, seed=8), a + .3, .14)
M.b *= 1.5
clear_words(E, V, M, X, B, more={k: 10 for k in E.L}); shot_levels(E, V, M, X, B); mixdown(E, 'gg119', V, M, X, B)
