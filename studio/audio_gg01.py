from sound_more import *
import gg01 as E
# GG01. A ukulele and a tuba walk along like a man with a plan. Every "Unfortunately" trips them: the band stops, a slide whistle falls, the tuba says one low note. In court the tune turns into a tango, at night the bassoon tiptoes, and the last word belongs to the squat.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); hook, sign_, teach, deed, law, jury, wit, lose, move, night, end = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
names = [getattr(f, '__name__', 'x').replace('<lambda>', 's_cry') for _, f in E.SHOTS]; st = {k: (a, b) for k, (a, _), b in zip(names, E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]
e = .165; CHO = [((130.8, 98.0), (392.0, 523.3, 659.3)), ((110.0, 82.4), (392.0, 554.4, 659.3)), ((146.8, 110.0), (440.0, 587.3, 740.0)), ((98.0, 146.8), (392.0, 493.9, 698.5))]
MEL = [(659.3, 784.0, 659.3, 523.3, 587.3, 659.3, 0, 784.0), (880.0, 0, 784.0, 659.3, 554.4, 0, 659.3, 0), (740.0, 880.0, 740.0, 587.3, 659.3, 740.0, 0, 880.0), (784.0, 698.5, 587.3, 493.9, 587.3, 0, 493.9, 392.0)]
def band(a, b, g=1.0, k0=0, mel=True, clapping=True):
    for k in range(int((b - a) / e + .001)):
        t = a + k * e; j = k + k0; bar, i = (j // 8) % 4, j % 8; (lo, hi), ch = CHO[bar]
        if i % 4 == 0: M.add(tuba(lo / 2 * (1 if i == 0 else hi / lo), .30), t, .62 * g)
        if i % 2 == 1: M.add(strum(ch, .30, i % 4 == 1), t, .20 * g, -.25)
        if mel and MEL[bar][i]: M.add(pluck(MEL[bar][i], .32, 3000), t, .22 * g, .22)
        if clapping and i % 4 == 2: M.add(clap(), t, .10 * g, .1)
def trip(t, d=.55): X.add(slide_whistle(980, 330, .42), t, .10, .1); M.add(tuba(49.0, .7), t + .10, .75); M.add(tuba(46.2, .7), t + .10, .35)
def tango(a, b, g=1.0, root=110.0):
    P = ((1, 1), (2.5, .7), (3, 1), (4, .8)); T = 0
    while a + T < b:
        for q, v in P:
            t = a + T + (q - 1) * .30
            if t < b: M.add(string(root, .5), t, .40 * v * g, -.1); M.add(reed(root * 2 * (1 if q < 4 else 1.189), .20), t, .15 * v * g, .2); M.add(reed(root * 2.378, .20), t, .12 * v * g, .25)
        T += 1.2; root *= (.89, 1.1236)[int(T / 1.2) % 2 == 0]
def sneak(a, b, g=1.0):
    N_ = (164.8, 0, 196.0, 0, 233.1, 0, 220.0, 0, 164.8, 0, 155.6, 0, 164.8, 0, 0, 0)
    for k in range(int((b - a) / .20)): (M.add(bassoon(N_[k % 16], .16), a + k * .20, .42 * g, -.1), M.add(pluck(N_[k % 16] * 2, .25, 1600), a + k * .20, .16 * g, .2)) if N_[k % 16] else None
bed = lambda k, x, g, a0=0.0: B.add(x(at(k)[1] - at(k)[0]), at(k)[0], g)
# ---- the lawn ----
u1 = sign_.at(6) - .04; band(.0, u1, .95); [X.add(splat(.35, 3 + i, dl=.0), t, .16 * g, p) if 0 else X.add(plip(520 - 30 * (i % 5), .8), t, .10, .6 * (-1) ** i) for i, t in enumerate(np.arange(at('s_lawn')[0], at('s_lawn')[1] - .05, .075))]; X.add(squeak(.30, 380), .10, .05); X.add(bird(3300, 2), .3, .05, .6)
X.add(whoosh(.25), at('s_lawn')[0] - .05, .16); a = at('s_lawn')[1] - .30; X.add(splat(.4, 5), a, .10)
for i in (2, 3, 5): h = sign_.at(i) + (.02 if i < 5 else .05); X.add(knock(190 + 20 * i), h, .50, .1); X.add(thump(70), h, .35)
trip(u1); X.add(whine(.30, 640), at('s_cant')[0] + .12, .09, -.2); X.add(squeak(.35, 420), sign_.at(9) + .02, .06); X.add(plip(420), sign_.t1 + .02, .22)
# ---- school ----
band(teach.t0 - .02, deed.t0 - .04, .95, 8); X.add(stone(700), at('s_school')[0] + .22, .12); X.add(stone(760), at('s_school')[0] + .42, .10); a, b = at('s_months'); [X.add(paper_ if 0 else rub(.05, 900, 5200), a + (b - a) * (i / 11) / 1.12, .10, .3) for i in range(1, 11)]; a, b = at('s_reads'); X.add(rub(.12, 700, 4200), a + .15, .10); X.add(ding(1318.5), a + .02, .10)
# ---- the deed ----
trip(deed.t0 - .02); a, b = at('s_finds'); X.add(rub(.25, 300, 1500), a, .14, -.4); sneak(deed.at(1), deed.at(12) - .1, .9); X.add(ping(1760), deed.at(5) + .02, .10, .2); a, b = at('s_deed'); X.add(pat_ if 0 else thump(90), a + .42, .45); X.add(rub(.14, 700, 4000), a + .05, .10)
a, b = at('s_fence'); X.add(whoosh(.3), a - .06, .14); X.add(beltreel(.42), deed.at(14) - .06, .16); M.add(orch_hit(147.0), deed.at(14) - .02, .26); X.add(pop(640), deed.at(15), .16); a, b = at('s_stare'); M.add(tuba(65.4, .5), a + .02, .5); X.add(gulps(1), a + .25, .16)
# ---- law ----
band(law.t0 - .02, law.at(5) - .04, .95, 16); X.add(ringtone(1, .5)[:int(.3 * SR)], at('s_bench')[0], .05); trip(law.at(5) - .02); a, b = at('s_nights'); B.add(crickets(b - a), a, .05); sneak(a + .25, b - .1, .8); [X.add(footfall(np.random.default_rng(i)), a + .1 + .285 * i, .16) for i in range(6)]
a, b = at('s_is'); X.add(doorslam(.8), a + .06, .50); M.add(orch_hit(98.0), a + .08, .55); M.add(orch_hit(130.8), a + .42, .45); M.add(orch_hit(196.0, .8), a + .75, .55); X.add(whoosh(.4), a, .20); M.add(pad((98.0, 146.8, 196.0, 246.9), b - a, .1, .3, 1200), a, .16)
# ---- court ----
tango(jury.t0, jury.at(12) - .05, .95); a, b = at('s_jury'); X.add(panting(b - a), a, .10); X.add(bark(seed=3), a + .28, .10, -.5); X.add(bark(f0=340, seed=5), a + .86, .08, .5); a, b = at('s_judge'); X.add(smallcough(), a + .06, .10); a, b = at('s_hope'); [M.add(mbox(f, 1.2), a + .10 + .11 * i, .16, .5 * (-1) ** i) for i, f in enumerate((523.3, 659.3, 784.0, 1046.5, 1318.5, 1568.0, 2093.0))]; M.add(pad((261.6, 392.0, 523.3), b - a, .2, .2, 1500), a, .16)
a, b = at('s_point'); X.add(tape_zip(.18), a - .04, .14); M.add(orch_hit(110.0), wit.at(1) + .02, .40); X.add(whoosh(.2), wit.at(1) - .05, .2); M.add(drum(66, .5), wit.at(3), .3); a, b = at('s_cat'); [M.add(drum(80, .12), a + .035 * i, .10 + .012 * i) for i in range(7)]; M.add(orch_hit(92.5, .6), wit.at(6) + .0, .30); X.add(meow(520, .55), wit.t1 - .02, .30); a, b = at('s_gasp'); X.add(gasp(.4), a + .04, .24); M.add(orch_hit(87.3, .9), a, .60)
a, b = at('s_bang'); g = lose.at(1) - .02; X.add(knock(210), g, .7); X.add(thump(75), g, .45); X.add(knock(210), g + .16, .45); band(lose.at(3) - .06, lose.t1 + .10, .95, 24); a, b = at('s_roll'); X.add(rub(.55, 180, 1100), a, .20); X.add(whoosh(.4), a, .14); a, b = at('s_sold'); X.add(knock(170), lose.at(7) + .02, .55); X.add(kaching(), lose.at(7) + .06, .16); a, b = at('s_drive'); X.add(pickup(b - a, 34, 46), a, .20); X.add(honk(494, .13), a + .22, .14); X.add(honk(494, .20), a + .40, .14)
# ---- the doghouse ----
a, b = at('s_doghouse'); [M.add(string(f, 1.0), a + .05 + .26 * i, .34) for i, f in enumerate((220.0, 207.7, 196.0, 185.0))]; M.add(tuba(55.0, .6), a + .05, .4); a, b = at('s_cozy'); [M.add(vibes(f, 1.4), a + .02 + .17 * i, .16, .3) for i, f in enumerate((261.6, 329.6, 392.0, 493.9, 440.0, 392.0, 329.6, 293.7, 329.6))]; [M.add(upright(f, .4), a + .34 * i, .34) for i, f in enumerate((130.8, 164.8, 196.0, 164.8, 130.8))]; X.add(crackle(b - a, 34), a, .06, -.4); X.add(slurp(.4), a + .3, .05); a, b = at('s_rate'); h = move.at(16); X.add(thump(80), h + .06, .6); X.add(knock(150), h + .06, .3); a, b = at('s_cry'); X.add(whine(.30, 700), a + .04, .16); M.add(tuba(58.3, .6), a + .02, .4)
# ---- the night ----
a, b = at('s_sneak')[0], at('s_revenge')[1]; B.add(crickets(b - a), a, .07); X.add(owl(392), a + .12, .10, .5); sneak(a + .05, at('s_revenge')[0], 1.15); [X.add(footfall(np.random.default_rng(i + 9)), a + .30 + .526 * i, .16) for i in range(4)]; a, b = at('s_revenge'); [M.add(drum(80, .12), a + .055 * i, .05 + .010 * i) for i in range(int((b - a) / .055))]; X.add(squeak(.40, 330), a + .55, .06); X.add(leaves(.3), a + .02, .10)
a, b = at('s_light'); X.add(lampclick(5, False), end.at(0) + .04, .6); trip(end.at(0) + .02); X.add(slurp(.4), end.t0 + .52, .08)
for i in (2, 3, 5): h = end.at(i) + (.02 if i < 5 else .05); X.add(knock(190 + 20 * i), h, .50, .1); X.add(thump(70), h, .35)
band(end.at(1), end.at(6) - .14, .8, 0, mel=False); w = end.at(9); X.add(gulps(1), end.at(8), .10); M.add(tuba(65.4, .5), end.t1 + .04, .6); X.add(squeak(.35, 420), w + .66, .08); band(w + .62, TOT, .9, 0)
M.b *= .72
clear_words(E, V, M, X, B, more={'hook': 10, 'end': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'gg01', V, M, X, B)
