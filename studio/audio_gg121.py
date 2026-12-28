from sound_more import *
import gg121 as E
# GG121. The voice is the show: it jumps down on the punch lines, with weight under it and a small room behind. Quiet dreamy synth in the back, a low drop under every deep line, a sound for every picture. Nothing under "it got weird" and "nah".
def deep(x): low = filt(x, 220); y = x + .55 * low + .5 * filt(x, 1400, "high"); y = np.tanh(y / (np.abs(y).max() + 1e-6) * 1.8); r = reverb(y, .9, .22, 2600, .06, 3); r = r.mean(1) if r.ndim > 1 else r; n = max(len(y), len(r)); z = np.zeros(n); z[:len(r)] += r; z[:len(y)] += .25 * y; return z[:len(x)]
def tight(x): y = x + .25 * filt(x, 2500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 1.7)
EFFECT.update(narrator=tight, deep=deep, whisper=lambda x: x); GAIN.update(narrator=1.0, deep=1.12, whisper=1.0)
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w; vox = put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
MEL = (659, 0, 784, 0, 988, 880, 0, 784, 0, 659, 0, 587, 659, 0, 0, 0, 523, 0, 659, 0, 784, 740, 0, 659, 0, 587, 0, 494, 587, 0, 0, 0); CH_ = ((164.8, 246.9, 329.6), (146.8, 220.0, 293.7), (130.8, 196.0, 329.6), (146.8, 246.9, 293.7)); BS = (82.4, 73.4, 65.4, 73.4)
def dream(a, b, k0=0, e=.200, g=1.0, night=False):
    t, k = a, k0
    while t < b - .05:
        j = k % 32; c = j // 8
        if MEL[j]: M.add(epiano(MEL[j] * (.5 if night else 1), .7), t, .16 * g, .2)
        if j % 8 == 0: M.add(pad(CH_[c], min(1.7, b - t), .15, .3, 1300), t, .16 * g); M.add(bass(BS[c], .5), t, .30 * g)
        if j % 8 == 5: M.add(bass(BS[c], .25), t, .22 * g)
        if j % 4 == 2: M.add(snap(), t, .07 * g, -.3)
        M.add(brush(.04), t, .05 * g, .3); t += e; k += 1
    return k
k = dream(0, at['s_lights'][0] + .9); k = dream(at['s_sit'][0], at['s_gotweird'][0] - .05, k, .200, .85, True); k = dream(at['s_flies'][0], at['s_fly'][1], k, .200, .8, True); k = dream(at['s_kevin'][0], at['s_nah'][0] - .25, k); k = dream(at['s_life'][0], at['s_lips'][0], k); k = dream(at['s_freeze'][0], at['s_bro'][0], k, .200, .5); dream(at['s_end'][0], TOT, 0)
for key in E.DEEP: X.add(boom(.45, 44), L[key].t0 - .16, .15)
def s(n): return at[n][0]
X.add(footsteps(2.0, 1.7, 2), .05, .22); X.add(big_yawn(.8), 1.2, .05); X.add(rub(.4, 200, 1400), s('s_lean') + .45, .14); X.add(snoring(.5), s('s_one') + .05, .08)
X.add(footsteps(1.0, 6, 3, many=3), s('s_walkup'), .24); X.add(crowd(2.5, 4), s('s_walkup'), .05); [X.add(shutter(), s('s_photo') + q, .22) for q in (.45, 1.0, 1.55, 2.1)]; [X.add(tick(1500), s('s_eyes') + .45 * i, .05) for i in range(5)]; X.add(squeal(.4, f=1500), s('s_weird') + .02, .03)
[X.add(click(1500), s('s_dad') + .3 + .17 * i, .16) for i in range(9)]; X.add(whoosh(.3), s('s_post') - .05, .16); X.add(ding(1568), s('s_post') + .55, .09); X.add(slide_whistle(400, 900, .5), s('s_finger') + .3, .035); X.add(squeaky(.22, 900), s('s_nose') + .02, .15); X.add(string(784, 1.4), s('s_pro') + .1, .08); [X.add(squeaky(.12, 1000 + 160 * (i % 2)), s('s_wiggle') + .1 + .22 * i, .10) for i in range(6)]; X.add(kaching(), L['change2'].t1 + .02, .14)
X.add(squeak(.3, 700), s('s_mom') + .1, .05); X.add(gasp(.3), L['mom'].t1 - .55, .07); X.add(bell(130, 2.0), s('s_dead') + .05, .10); X.add(doorwind(1.6, 8), s('s_father'), .07); X.add(crinkle(.3), s('s_debt'), .22); X.add(whine(.4, 500), L['debt2'].t1, .06)
[X.add(rub(.10, 800, 4000), s('s_dust') + .06 + .18 * i, .16) for i in range(5)]; X.add(crinkle(.25, 3), s('s_list') + .1, .16); X.add(clunk(260, .3), s('s_tag') + .12, .22); X.add(creak(1.2, 260, 420), s('s_cart') + .05, .09); X.add(rub(1.2, 90, 500), s('s_cart') + .05, .18); X.add(thump(60), s('s_stand') + .02, .4)
[X.add(tick(1900 - 300 * (i % 2)), s('s_six') + .05 + .07 * i, .13) for i in range(9)]; X.add(snoring(.6), s('s_asleep') + .1, .10); X.add(snoring(.6, 2), s('s_asleep') + 1.0, .10); X.add(scribble(.4), s('s_form') + .1, .14); X.add(clunk(150, .4), s('s_form') + .67, .5); X.add(shimmer((784, 988)), s('s_pirate') + .1, .03); X.add(squeaky(.10, 1300), s('s_thought') + .56, .13)
X.add(string(587, .5, .8), s('s_back') + .05, .06); X.add(creak(1.6, 150, 330), s('s_back') + .1, .12); X.add(clunk(150, .4), s('s_divorce') + .04, .4); X.add(bell(520, 1.0), s('s_lights') + .15, .07); a = w('dark', 'lights') + .28; X.add(breaker(120), a, .34); X.add(power_down(.6, 160), a, .14); X.add(whoof(.8), s('s_thank') + .05, .20); X.add(whoof(.8), s('s_thank') + .35, .14)
X.add(creak(.5, 200, 330), s('s_sit') + .1, .09); X.add(chomp(), s('s_notwax') + .4, .14); X.add(mumble(1.2, 130), s('s_notwax') + .7, .07); X.add(footsteps(1.2, 8, 5), s('s_pee'), .18); X.add(drip(1150), s('s_pee') + 1.1, .10); X.add(tape_zip(.4), s('s_2009') - .02, .10); X.add(crickets(1.4), s('s_2009') + .3, .05); X.add(ding(880), s('s_raisin') + .02, .06); X.add(squeaky(.2, 700), L['raisin2'].t1 + .05, .08)
B.add(crickets(1.7), s('s_gotweird'), .05); [B.add(fm(178 + 14 * i, 5.4, 3.0, 1.0, 9.0) * (.6 + .4 * np.sin(np.arange(int(5.4 * SR)) / SR * (3 + i))), s('s_flies'), .010, (-.5, .5)[i]) for i in (0, 1)]; X.add(footsteps(1.2, 3, 7), s('s_flies') + 1.7, .12); X.add(footsteps(1.3, 4, 4), s('s_kevin'), .24); X.add(gull(1450, 2), s('s_kevin') + .3, .03); X.add(crinkle(.3), s('s_poster'), .20); [X.add(squeaky(.08, 900 + 200 * i), w('looks', 'looks', i), .06) for i in (0, 1)]
X.add(rain_in(1.8), s('s_gaveup') + .1, .05); X.add(big_yawn(.7, 250), s('s_yawn') + .05, .10); X.add(rub(.4, 200, 1400), s('s_yawn') + 1.3, .14); X.add(reverse_swell(orch_hit(73.4, .5), .9), L['dont2'].t0 - .95, .12); [X.add(clunk(200 - 12 * i, .3), s('s_exhibits') + .15 + .5 * i, .12, -.6 + .24 * i) for i in range(6)]; X.add(neonhum(1.0), s('s_owes'), .03); X.add(gulps(1), L['owes2'].t1 + .05, .22); X.add(squeak(.35, 600), L['owes2'].t1 + .25, .05)
X.add(brakes(.3), s('s_freeze') + .05, .05); [X.add(squeaky(.09, 900 + 200 * i), w('freeze', q), .07) for i, q in enumerate(('stares', 'looks'))]; B.add(neonhum(4.2), s('s_bro'), .02); X.add(footsteps(.8, 6, 3, many=2), s('s_end'), .22); X.add(shutter(), s('s_end') + 1.0, .30)
M.b *= .9
clear_words(E, V, M, X, B, more={k: 10 for k in L}); shot_levels(E, V, M, X, B); mixdown(E, 'gg121', V, M, X, B)
