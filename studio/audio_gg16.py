from audio_freeze import *
from sound_greg import *
from sound_rollbed import kaching
from sound_river import marimba
from sound_put import pour
import gg16 as E
# GG16. One holiday tune in F, and it costs more every time: alone on a ukulele in the bathroom, a steel band for the villa, strings and a harp for the private island, and under water the whole thing through two metres of sea. The storm plays it fast and in minor. She always gets the same two bars, on a whistle, for free. The last picture has one note for the like and one for the unlike.
ep = 'gg16'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w; put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
ME = (7, None, 9, 12, None, 9, 7, None, 4, None, 5, 9, None, 7, 4, None, 2, None, 4, 7, None, 5, 2, None, 0, None, 4, 7, None, 12, None, None); BA = (0, 7, -7, -2, -5, 2, 0, 7); F0 = 349.2
def tune(a, b, k=0, z=.140, g=1.0, kind='uke', sea_=False):
    t = a; o = (lambda x: filt(filt(x, 750) if x.ndim == 1 else x.mean(1), 750) * 1.7) if sea_ else (lambda x: x)
    while t < b - .04:
        j = k % 32; n = ME[j]
        if kind == 'storm': n = None if n is None else {4: 3, 9: 8}.get(n, n)
        f = None if n is None else F0 * 2 ** (n / 12)
        if f and kind == 'uke': M.add(uke(f, .45), t, .20 * g)
        if f and kind in ('band', 'rich'): M.add(o(steelpan(f, .8)), t, .15 * g, .25); M.add(o(marimba(f, .3)), t, .08 * g, -.3)
        if f and kind == 'rich': M.add(o(string(f * 2, .9, .5)), t, .07 * g, -.2); M.add(o(reed(f / 2, z * 2.4)), t, .08 * g, .3)
        if f and kind == 'storm': M.add(twangy(f / 2, .4, wet=.2), t, .16 * g); M.add(reed(f / 4, z * 1.6), t, .13 * g, .2)
        if j % 4 == 0: M.add(o(upright(F0 / 4 * 2 ** (BA[j // 4] / 12), .36)), t, .40 * g)
        if kind != 'uke': j % 4 == 2 and M.add(o(clap()), t, .08 * g); j % 8 in (0, 3, 6) and M.add(o(drum(82, .16)), t, .20 * g); M.add(o(shaker(.06)), t, .06 * g, .4)
        elif j % 4 == 2: M.add(uke(F0 / 2 * 1.26, .2), t, .06, .3); M.add(uke(F0 / 2 * 1.5, .2), t + .012, .06, .3)
        t += z; k += 1
    return k
def hers(t): [M.add(whistle(F0 * 2 * 2 ** (n / 12), .20), t + .15 * i, .12, .2) for i, n in enumerate((7, 9, 12, 9, 7, 4)) if t + .15 * i < TOT]
def cash(t, g=.12): X.add(kaching(), t, g)
def likes(a, b): [X.add(pop(900 + 60 * (i % 5)), a + .09 * i, .06, (-.4, .4)[i % 2]) for i in range(int((b - a) / .09))]
hers(s('s_post') + .02); k = tune(.02, s('s_post') - .02, 0, .125, .9); k = tune(s('s_click'), s('s_rental') - .02, 0, .125, 1.0); tune(s('s_rental') + .9, s('s_villa') - .02, 0, .150, .9); hers(s('s_rental') + .04); tune(s('s_villa'), s('s_storm') - .02, 0, .140, 1.0, 'band'); tune(s('s_storm') + .1, s('s_pay') - .02, 0, .100, 1.0, 'storm'); k = tune(s('s_pay'), s('s_arrive') - .02, 0, .140, .9); tune(s('s_arrive'), s('s_ping') + .20, 0, .125, 1.2, 'band'); hers(s('s_camp') + .05); hers(s('s_camp') + 1.05); tune(s('s_isle'), s('s_loan') - .02, 0, .135, 1.0, 'rich'); tune(s('s_loan'), s('s_last') - .04, 0, .150, 1.2, 'rich', sea_=True)
q = 0; X.add(splashing(.7), .02, .20); X.add(squeaky(.16, 1300), .22, .08, -.2); X.add(gull(1450, 2), .30, .05, .5); q = s('s_post'); X.add(shutter(), q, .16); likes(q + .10, q + .85); B.add(surfbed(1.0), q, .05)
q, e = at['s_click']; [X.add(clunk(300, .12), q + .06 + .349 * i, .22) for i in range(2)]; q = s('s_pack'); cash(w('book', '$') + .02); [X.add(creak(.28, 200, 320), q + .3 + .449 * i, .12) for i in range(6)]; [X.add(boing(220, .25), q + .10 + .449 * i, .07) for i in range(6)]
q = s('s_rental'); cash(w('ex', '$')); X.add(bird(3100, 2), q + .1, .05); q = s('s_pool'); X.add(splashing(1.2), q + .03, .20); X.add(splashing(.8), L['pool'].t1 + .02, .20); [X.add(toy_squeak(), L['pool'].t1 + .22, .14)]
q = s('s_villa'); X.add(shimmer((698, 880, 1047, 1397)), q + .04, .08); cash(w('up', '$')); X.add(ding(2093), L['up'].t1 + .03, .05)
q, e = at['s_storm']; B.add(rainfall(e - q), q, .22); B.add(howl(300, e - q) if False else filt(white(e - q), [250, 1100], 'band') * (.6 + .4 * np.sin(np.arange(int((e - q) * SR)) / SR * 5)), q, .09); X.add(thunder(2.2), q + .02, .30); X.add(thunder(1.6, crack=.7), q + 1.55, .34); X.add(scream(.8, 520, 760), L['storm'].t1 + .05, .26); X.add(whoosh(.5), q + .8, .12); X.add(squeaky(.2, 1500), L['storm'].t1 + .35, .07, .5)
q, e = at['s_pay']; [X.add(jingle(.18, i), q + .10 + .21 * i, .12, -.2) for i in range(int((e - q) / .21))]; X.add(oink(190, .22), q + .62, .06); cash(w('pay', '$')); q = s('s_seat'); X.add(clunk(150, .5), q + .02, .34); B.add(filt(white(at['s_seat'][1] - q), 420), q, .10); X.add(liftding(1), L['last'].t1 + .10, .16); X.add(creak(.4, 150, 200), L['last'].t1 + .36, .10)
q = s('s_arrive'); B.add(surfbed(s('s_ping') - q + .8), q, .07); X.add(gull(1400, 3), q + .1, .08, .5); q = s('s_ping'); X.add(ping(1318, .7), q + .04, .10); X.add(ping(1568, .7), q + .16, .10); q, e = at['s_camp']; X.add(shutter(), q, .12); likes(q + .15, q + 1.9); B.add(crickets(e - q), q, .05); B.add(crackle(e - q, 30), q, .05)
q = s('s_sad'); X.add(hiss(.7), q + .08, .13); X.add(slide_whistle(700, 160, .65), q + .08, .10); X.add(squeaky(.3, 900), q + .5, .06); [M.add(uke(f, .8), q + .14 + .19 * i, .20) for i, f in enumerate((349.2, 329.6, 311.1))]
q, e = at['s_isle']; B.add(surfbed(e - q), q, .08); cash(w('isle', '$')); X.add(bubbling(1.4, 22), q + 2.0, .10); X.add(gulps(2), e - .75, .10); M.add(string(98, .7, .4), q + 1.7, .06)
q = s('s_loan'); X.add(plunge(1.2), q - .02, .26); B.add(under(white(TOT - q - 2.6), 300), q, .05); cash(w('shoot', '$')); X.add(scribble(.3), q + .45, .10); [X.add(bubbling(.9, 12), q + .3 + 1.3 * i, .12, (-.4, .4)[i % 2]) for i in range(4)]; q = s('s_shoot'); [X.add(shutter(), q + .10 + .435 * i, .16, .4) for i in range(int((at['s_shoot'][1] - q) / .435))]
q, e = at['s_pose']; [X.add(heartbeat(1.0), e - 1.5 + .36 * i, .16) for i in range(4)]; X.add(bubbling(.7, 26), L['end'].t1 + .02, .16); X.add(shutter(), e - .06, .34)
q = s('s_last'); X.add(pop(700), q + .55, .30); M.add(steelpan(698.5, 1.0), q + .57, .26); X.add(power_down(.4, 200), q + 1.75, .20); X.add(plip(500), q + 1.75, .26); M.add(uke(174.6, 1.0), q + 1.95, .30)
M.b *= .85; clear_words(E, V, M, X, B, most=14.0, more={**{q: 11 for q in L}, 'post': 14, 'ex': 12, 'pool': 14, 'arr': 13, 'end': 13}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
