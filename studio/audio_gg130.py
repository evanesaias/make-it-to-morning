from audio_freeze import *
from sound_greg import *
from sound_booth import mouthwhistle
from sound_band import glock
from sound_river import marimba
from sound_booth import cicadas
from sound_put import pour
from sound_tide import squish
import gg130 as E
# GG130. A lonesome cowboy who has no beard yet: twangy guitar over a slow walking bass in A, a whistle that never quite reaches its note. The ex gets the same tune as a grand western with a low choir of reeds and a drum. The lace beard gets a harp, then everything slides down with it. In the bar a honky-tonk that dies at the kiss. For the hedge trimmer the tune again with a small engine as the bass.
ep = 'gg130'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w; put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
TW = (0, None, 3, 5, None, 7, None, None, 10, None, 7, 5, None, 3, None, None, 5, None, 7, 5, None, 3, None, 0, -2, None, 0, None, None, None, None, None); BS = (0, 7, 0, 7, 5, 0, 7, 0); R = 220.0
def west(a, b, k=0, z=.150, g=1.0, big=False, tonk=False, bass=True):
    t = a; F = lambda n: R * 2 ** (n / 12)
    while t < b - .04:
        j = k % 32; m = TW[j]
        if m is not None: M.add(twangy(F(m), .6, wet=.2), t, .20 * g, -.2); tonk and [M.add(marimba(F(m + 12 + q), .22), t, .10 * g, .2) for q in (0, 4)]; big and (M.add(reed(F(m - 12), z * 1.8), t, .16 * g, .2), M.add(reed(F(m - 5), z * 1.8), t, .09 * g, -.3))
        if j % 4 == 0 and bass: M.add(upright(F(BS[j // 4] - 24), .34), t, .44 * g)
        if j % 4 == 2: M.add(uke(F(3), .16), t, .06 * g, .3); M.add(uke(F(7), .16), t + .01, .06 * g, .3); tonk and M.add(clap(), t, .07 * g)
        if j % 8 in (0, 3): M.add(clunk(900 if j % 8 else 700, .05), t, .08 * g, .4)
        big and j % 8 == 0 and M.add(drum(54, .4), t, .40 * g); t += z; k += 1
    return k
def cash(t, g=.12): X.add(kaching(), t, g)
k = west(.02, s('s_ex') - .02, 0, .150, .95); west(s('s_ex'), s('s_trans') - .02, 0, .155, 1.0, big=True); k = west(s('s_trans'), s('s_half'), 8, .140, .9); k = west(s('s_glue'), s('s_stuck') - .02, 0, .140, .95); west(s('s_bar'), s('s_kiss') - .02, 0, .115, 1.1, tonk=True); k = west(s('s_book'), s('s_trim') - .02, 0, .145, .95); k = west(s('s_trim'), s('s_last') - .02, k, .145, .8, bass=False)
B.add(filt(white(s('s_grow')), [500, 5200], 'band'), 0, .035); [X.add(squeaky(.05, 2100 + 120 * i), .12 + .28 * i, .05, .3) for i in range(5)]; [X.add(boing(260 + 90 * i, .3), L['jaw2'].t1 - .02 + .05 * i, .10) for i in range(3)]
q = s('s_oil'); cash(q + .22); X.add(pour(1.5), q + .15, .16); X.add(bubbling(1.4, 14), q + .2, .08); t = w('oil', '$', 1) - .1; cash(t + .04, .10); [X.add(tick(2600), t + .15 + .39 * i, .14) for i in range(4)]
q = s('s_ex'); X.add(boom(.9, 44), w('ex', 'has') + .1, .32); X.add(orch_hit(55, .5), w('ex', 'has') + .1, .12); X.add(pop(700), q + .55, .16); [X.add(bird(3100 + 200 * i, i + 1), q + .72 + .22 * i, .09, .2) for i in range(3)]; q = s('s_zero'); [X.add(chomp(), q + .15 + .55 * i, .16) for i in range(3)]; X.add(crinkle(.3), q + .4, .08); X.add(bird(3300, 4), L['ex2'].t1 + .1, .08)
q, e = at['s_trans']; cash(q + .27); [(X.add(clunk(340 + 20 * (i % 3), .15), q + .35 * i + .17, .26), X.add(squeaky(.05, 1500 + 70 * i), q + .35 * i + .20, .06)) for i in range(int((e - q) / .35))]; [X.add(scream(.10, 500, 700 + 40 * i, fall=.05), q + .60 + .70 * i, .08) for i in range(4)]
q = s('s_half'); [X.add(plip(1300 - 60 * i), q + .3 + .24 * i, .12) for i in range(5)]; z = L['half'].t1 + .12; X.add(breath_in(.35), z - .36, .18); (lambda y: X.add(y[0], z - y[1], .55))(sneeze(ep)); X.add(whoosh(.3), z, .20); [X.add(plip(900 - 70 * i), z + .30 + .07 * i, .13, (-.5, .5)[i % 2]) for i in range(6)]
q = s('s_lace'); cash(q + .27, .10); [M.add(glock(440 * 2 ** (n / 12), 1.0), q + .05 + .06 * i, .09, -.4 + .1 * i) for i, n in enumerate((0, 4, 7, 11, 12, 16, 19, 23))]; M.add(pad((220, 277.2, 329.6, 440), 2.8), q, .18); X.add(whoosh(.25), q + 1.45, .16); X.add(shimmer((880, 1109, 1319, 1760)), q + 1.75, .10)
q = s('s_slide'); X.add(slide_whistle(1100, 220, 1.15), q + .58, .12); X.add(squelch(.2) if 'squelch' in globals() else splat(.2), q + .55, .16); B.add(cicadas(s('s_glue') - q), q, .05); [X.add(plip(1500), q + .2 + .3 * i, .07) for i in range(4)]; X.add(splat(.3), s('s_cat') - .08, .20); X.add(meow(520), s('s_cat') + .22, .22)
q = s('s_glue'); cash(q + .27); [X.add(squish(), q + .4 + .7 * i, .16) for i in range(4)]; X.add(clunk(120, .5), q + .04, .18); q = s('s_stuck'); [(X.add(splat(.2), q + .02 + .18 * i, .22), X.add(clunk(300 + 60 * i, .2), q + .02 + .18 * i, .12)) for i in range(4)]; X.add(flutter(.5), q + .4, .10, .4)
B.add(crowd(s('s_book') - s('s_bar'), 5), s('s_bar'), .04); X.add(creak(.3, 200, 300), s('s_bar') + .02, .10); q = s('s_kiss'); X.add(twang(140, .5), q - .02, .12); X.add(slurp(.5), L['bar2'].t1 - .45, .07); X.add(ding(2093), q + .5, .07); [M.add(twangy(f_, .7, wet=.3), s('s_sad') + .04 + .22 * i, .20) for i, f_ in enumerate((220, 207.7, 196))]; X.add(flutter(.3), s('s_sad') + .2, .06)
q = s('s_book'); cash(q + .27); X.add(pour(2.4), q + .4, .12); X.add(creak(1.7, 110, 260), q + .8, .14); X.add(crinkle(1.4), q + .9, .10)
q, e = s('s_trim'), TOT; X.add(clack(.3, 3, 6), q, .08); d_ = s('s_last') - q; B.add(motor(d_, 62, 74, .8), q, .16); [X.add(tick(3000), q + .1 + .07 * i, .05) for i in range(int(d_ / .07))]; cash(w('end', '$') + .02, .10)
q = s('s_last'); X.add(power_down(.5), q - .05, .14); X.add(bird(2900, 2), q + .30, .06); X.add(flutter(.4), q + .50, .12); X.add(clunk(500, .1), q + .92, .10); X.add(boing(300, .3), q + .94, .08); M.add(twangy(220, 1.2, wet=.3), q + 1.05, .24); M.add(twangy(329.6, 1.2, wet=.3), q + 1.05, .16)
M.b *= .85; clear_words(E, V, M, X, B, most=14.0, more={**{q: 11 for q in L}, 'ex': 14, 'jaw2': 14, 'half': 14, 'bar': 13, 'end': 13}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
