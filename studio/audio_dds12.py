from dd_sound import *
import dds12 as E
# Supermarket music that goes downhill: an electric piano, a double bass and a shaker play a lazy tune that only walks down, and every time the butter gets further down the hill the whole band drops a key (E flat, D, D flat, C, B flat). At the table with the empty chair it stops on the last note but one; the guest at the end brings the last one.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, gov, fork, fight, down, bearl, where, plant, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
TUNE = [(12, 1), (11, .5), (9, 1), (7, .5), (4, 1), (9, 1), (7, .5), (5, 1), (4, .5), (2, 1), (7, 1), (5, .5), (4, 1), (2, .5), (0, 1), (4, 1), (2, .5), (0, 1), (-1, .5), (0, 1)]
BASS = [0, 4, 9, 7, 5, 9, 2, 7]; CH = [(4, 7, 11), (4, 7, 11), (0, 4, 7), (0, 4, 7), (0, 5, 9), (0, 5, 9), (2, 5, 11), (2, 5, 11)]
KEY = dict(Es=311.13, D=293.66, Des=277.18, C=261.63, B=233.08)
def shop(a, b, key='Es', beat=.44, g=1.0, lead=True, k0=0):
    r = KEY[key]; S = lambda n: r * 2 ** (n / 12); t, i = a, k0
    while t < b - .06:
        M.add(upright(S(BASS[i % 8]) / 4, .42), t, .30 * g, -.1); M.add(upright(S(BASS[i % 8]) / 2, .3), t, .15 * g, -.1); M.add(filt(white(.05), [4200, 10000], 'band') * decay(.05, .015), t, .045 * g, .35); M.add(filt(white(.05), [4200, 10000], 'band') * decay(.05, .012), t + beat * .62, .035 * g, .35)
        if i % 2: [M.add(epiano(S(n), .5, .25), t, .024 * g, .25) for n in CH[i % 8]]; M.add(rim(), t, .06 * g, .2)
        t += beat; i += 1
    if lead:
        t, i = a, 0; skip = k0 % 10
        while t < b - .10: n, l = TUNE[i % 20]; M.add(epiano(S(n + 12), 1.0, .5), t, .082 * g, -.15); t += l * beat; i += 1
def P(k, g=.16): X.add(paper(.24), at(k)[0], g)
def glug(t, g=.10, n=3): X.add(gulps(n, .16), t, g)
# ---- a freezer on fire ----
B.add(housefire(gov.t0 - .05, 3) * adsr(gov.t0 - .05, .05, .2), 0, .16); shop(.02, gov.t0 - .05, 'Es', .44, .95); X.add(firesiren(2.2, .8), .1, .035, .5)
a, b = at('s_river'); X.add(slosh(1.1, 3), a, .22); X.add(bubbling(b - a, 16, 180, 520), a, .07); X.add(tap(220), A(hook, 'butter'), .16); X.add(splat(), a + .1, .05)
a, b = at('s_stack'); P('s_stack'); shop(a, at('s_cows')[0] - .02, 'Es', .44, .9); [X.add(tap(190 + 4 * (i % 9)), gov.t0 + .1 + .06 * i, .085, .5 * (-1) ** i) for i in range(28)]; X.add(stamp_(), A(gov, 'government'), .22)
a, b = at('s_cows'); shop(a, at('s_wait')[0] - .02, 'Es', .44, .95, k0=2); [X.add(brassbell(f=620 + 110 * i, d=.5, hits=2, gap=.18), a + .1 + .4 * i, .06, (-.5, .2, .5)[i]) for i in range(3)]
a, b = at('s_toast'); [X.add(splat(.35, 3 + i), a + .06 + .13 * i, .035) for i in range(7)]; [M.add(epiano(311.13 * 2 ** (n / 12), .5), a + .06 + .13 * i, .10) for i, n in enumerate((0, 2, 4, 5, 7, 9, 11))]
a, b = at('s_wait'); P('s_wait'); B.add(doorwind(b - a + .2, 4), a, .40); [X.add(tick(1250 - 150 * (i % 2)), a + .35 + .5 * i, .07) for i in range(5)]; [M.add(epiano(f, 1.6), a + .35 + 1.0 * i, .10) for i, f in enumerate((466.2, 392.0))]
# ---- fire ----
a, b = at('s_fork'); X.add(motor(1.2) * adsr(1.2, .05, .3), a + .1, .10); [X.add(zap(.22, 3 + i), a + .15 + .52 * i, .10, .3 * (-1) ** i) for i in range(5)]; X.add(torchroar(1.6), a + .9, .10); B.add(housefire(fight.t0 - a, 6) * np.linspace(.2, 1, int((fight.t0 - a) * SR)), a, .14)
a, b = at('s_dread'); P('s_dread'); B.add(housefire(at('s_spray')[0] - a, 9), a, .15); shop(a + .1, at('s_sets')[0] - .03, 'D', .40, 1.0); M.add(orch_hit(146.8) , a + .08, .09)
a, b = at('s_hot'); X.add(whoosh(.5), a, .18); X.add(sizzle(b - a), a, .07)
a, b = at('s_spray'); y = filt(white(b - a), [900, 7000], 'band') * adsr(b - a, .1, .1); X.add(y / np.abs(y).max(), a, .11, .3); X.add(tap(230), A(fight, 'cold') - .05, .16); X.add(hiss(.6), a + 1.0, .06)
a, b = at('s_sets'); [X.add(splat(.4, 4 + i), a + .12 + .30 * i, .09) for i in range(3)]; [X.add(creak(.22, 220, 300, 5 + i), a + .25 + .3 * i, .07) for i in range(2)]; M.add(upright(73.4, .7), a + .1, .32)
a, b = at('s_waist'); shop(a, b - .02, 'D', .46, .85); X.add(bubbling(b - a, 14, 150, 420), a, .07); X.add(firesiren(2.4, 1.0), a, .025, -.4); X.add(slosh(.9, 5), a + .1, .14); X.add(tap(210), A(fight, 'waists') - .1, .17)
# ---- downhill, one key lower at every stop ----
a, b = at('s_hill'); P('s_hill'); shop(a + .05, b - .02, 'Des', .40, 1.0); X.add(slosh(1.4, 7), a, .15, -.4); X.add(slosh(1.4, 8), a + 1.5, .15); X.add(slosh(1.2, 9), a + 2.8, .13, .4); X.add(plip(900), A(down, 'creek') - .05, .16); X.add(plunge(1.0), A(down, 'lake') - .05, .10, .3)
a, b = at('s_dams'); X.add(motor(b - a, 30, 34), a, .16, -.2); X.add(crunch(.4), a + .3, .22); X.add(crunch(.4), a + .75, .22); M.add(upright(69.3, .6), a, .3); M.add(upright(69.3 * 1.5, .6), a + .4, .3); M.add(upright(69.3, .6), a + .8, .3)
a, b = at('s_rain'); B.add(rainfall(b - a + .1), a, .17); X.add(thunder(1.8, far=.3), a + .05, .10); q = A(down, 'two') - .1; [X.add(knock(130, .3), q + .2 * i, .30) for i in range(2)]; [M.add(epiano(277.18 * 2 ** (n / 12), .7), a + .25 * i, .09) for i, n in enumerate((12, 11, 9, 7, 5, 4, 2))]
a, b = at('s_check'); P('s_check'); [M.add(mbox(261.63 * 2 ** (n / 12) * 2, 1.0), a + .12 + .30 * i, .10) for i, n in enumerate((12, 11, 9, 7, 9, 7, 5, 4))]; X.add(scribble(.5), a + .45, .10); X.add(kaching(), A(bearl, 'twenty') - .03, .08)
a, b = at('s_kids'); [M.add(mbox(261.63 * 2 ** (n / 12) * 2, 1.0), a + .05 + .30 * i, .10) for i, n in enumerate((9, 7, 5, 4, 5, 4, 2, 0))]; X.add(huff(), a + .75, .10); [X.add(bird(3000 + 200 * i, i + 2), a + .3 + .8 * i, .03, .5) for i in range(3)]
a, b = at('s_where'); P('s_where'); X.add(bubbling(b - a, 10, 160, 420), a, .06); M.add(epiano(261.6, .9), a + .2, .11); M.add(epiano(247, .9), a + .7, .11); M.add(epiano(233.1, 1.0), a + 1.2, .11)
a, b = at('s_drain'); X.add(drain(1.0), a, .24); X.add(clank(260, .5), a + .02, .08)
a, b = at('s_pump'); shop(a, b - .02, 'C', .38, 1.0); B.add(pickup(b - a, 24, 24), a, .06); [X.add(slurp(.34) if i % 2 else gulps(1, .2), a + .1 + .38 * i, .055, .3 * (-1) ** i) for i in range(11)]; [X.add(tick(1500 + 30 * i), a + .07 * i, .04) for i in range(18)]; X.add(ding(1046), A(where, 'gallons'), .08)
# ---- dinner ----
a, b = at('s_plant'); P('s_plant'); shop(a, at('s_double')[0] - .02, 'B', .42, .95); X.add(bubbling(b - a, 14, 300, 900), a, .07)
a, b = at('s_bugs'); [X.add(pop(500 + 70 * i), a + .06 + .09 * i, .07, .4 * (-1) ** i) for i in range(5)]; B.add(bubbling(b - a, 22, 320, 950, 5), a, .07); q = A(plant, 'eat') - .1; [X.add(chomp(), q + .24 * i, .12, .4 * (-1) ** i) for i in range(4)]
a, b = at('s_double'); shop(a, b - .1, 'B', .42, .95, k0=4); X.add(tap(240), a + .05, .15); [X.add(splat(.35, 5 + i), A(plant, 'double') - .15 + .04 * i, .07, (-.4, 0, .4)[i]) for i in range(3)]; X.add(ding(1174.7), A(plant, 'double') - .1, .09)
a, b = at('s_managed'); X.add(frogcroak(.30, 150), a + .36, .16); X.add(tummy(.7), a, .10)
a, b = at('s_nobody'); shop(a, at('s_left')[0] - .02, 'B', .42, .95); X.add(tap(210), a + .02, .12)
a, b = at('s_lake'); B.add(lakeshore(b - a + .3), a, .08); [X.add(plip(700 + 160 * i), a + .5 + .6 * i, .10, .4 * (-1) ** i) for i in range(4)]; X.add(bird(3300, 2), a + .3, .03, .5); X.add(bird(3600, 3), a + 1.6, .03, -.5)
a, b = at('s_left'); [X.add(tick(1250 - 150 * (i % 2)), a + .3 + .5 * i, .07) for i in range(4)]; [M.add(epiano(233.08 * 2 ** (n / 12), 1.3), a + .1 + .55 * i, .11) for i, n in enumerate((7, 5, 4, 2))]
a, b = at('s_guest'); X.add(pop(420), a + .04, .12); X.add(creak(.3, 200, 240), a + .1, .05); z = end.t1 + .05; X.add(clink(2600), a + .75, .08); X.add(clink(2300, 2), a + 1.0, .08); [M.add(epiano(233.08 * 2 ** (n / 12), 1.5), z, .09) for n in (0, 4, 7, 12)]; M.add(upright(58.27, 1.0) + upright(116.5, 1.0), z, .36); [X.add(chomp(), z + .28 + .24 * i, .16) for i in range(2)]
X.b *= 1.35
clear_words(E, V, M, X, B, music=.86, more={'hook': 10, 'end': 10, 'fork': 9, 'fight': 9, 'plant': 9, 'bear': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds12', V, M, X, B, music=.86)
