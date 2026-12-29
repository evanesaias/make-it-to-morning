from audio_freeze import *
from sound_greg import *
from sound_booth import mouthwhistle
from sound_band import glock
from sound_river import marimba
import gg129 as E
# GG129. A strut: fat bass, finger snaps, claps and a clavinet-like pluck in E, and with every pair of boots the whole band moves up (two semitones for the platforms, four for the hydraulics, nine for the stilts, tiny and high). It trips over its own beat when he falls. Disco for the party, dead when he sees the guy. For the last picture the first tune, played by a fairground organ.
ep = 'gg129'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w; put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
BL = (0, None, None, 0, None, 3, None, 5, None, None, 0, None, 7, None, 5, 3, 0, None, None, 0, None, 3, None, 5, 6, None, 5, None, 3, None, -2, None); LD = (None, None, 12, None, 10, None, None, None, None, 12, None, 15, None, None, 12, None, None, None, 12, None, 10, None, 7, None, None, 10, None, 7, None, 5, None, None); R = 82.4
def strut(a, b, up=0, k=0, z=.125, g=1.0, organ=False, disco=False):
    t = a; F = lambda n: R * 2 ** ((n + up) / 12)
    while t < b - .04:
        j = k % 32; n, m = BL[j], LD[j]; q = t + (.02 if j % 2 else 0)
        if n is not None: M.add(upright(F(n), .26), q, .50 * g); M.add(string(F(n + 12), .12, .9), q, .10 * g, -.2)
        if m is not None: (M.add(reed(F(m + 24), .20), q, .16 * g, .2), M.add(reed(F(m + 31), .20), q, .07 * g, -.2)) if organ else (M.add(pluck(F(m + 24), .20, 3200), q, .17 * g, .25), M.add(marimba(F(m + 24), .3), q, .08 * g, -.3))
        if j % 8 == 4: M.add(clap(), t, .13 * g, .15); M.add(snap(), t, .10 * g, -.3)
        if j % 8 == 0 or (disco and j % 4 == 0): M.add(drum(56, .22), t, .34 * g)
        j % 2 == 0 and M.add(brush(.03), t, .05 * g, .35); disco and j % 4 == 2 and M.add(shaker(.07), t, .10 * g, .4); t += z; k += 1
    return k
k = strut(.02, s('s_boots') - .02, 0, 0, .125, .9, organ=True); k = strut(s('s_boots'), s('s_ex') - .02, 0, k); strut(s('s_ex'), s('s_seven') - .02, -5, 0, .165, .9); k = strut(s('s_seven'), s('s_tip') - .02, 2, 0); a, b = at['s_tip']; f = L['tip'].t1 - .10; [M.add(upright(R * 2 ** ((2 + n) / 12), .3), a + t, .42) for n, t in ((0, 0), (3, .22), (0, .50), (6, .66), (1, 1.02), (7, 1.12), (0, 1.50)) if a + t < f]
k = strut(s('s_hyd'), s('s_bonk') - .02, 4, 0); k = strut(s('s_raise'), s('s_party') - .02, 4, k, .118); strut(s('s_party'), s('s_guy') - .02, 5, 0, .110, 1.1, disco=True); strut(s('s_stilt'), s('s_end') - .02, 21, 0, .110, .55); strut(s('s_end'), s('s_last') - .02, 0, 0, .15, .6); strut(s('s_last'), TOT, 0, 0, .125, 1.1, organ=True)
def cash(t, g=.12): X.add(kaching(), t, g)
B.add(crowd(s('s_boots'), 6), 0, .03); X.add(squeaky(.10, 1200), .05, .10, -.3); X.add(squeaky(.10, 1250), .52, .08, -.3); X.add(slurp(.35), .85, .08, .5); cash(s('s_boots') + .14); [X.add(clunk(150, .4), s('s_boots') + .20 + d, .26) for d in (0, .10)]; X.add(slide_whistle(500, 900, .22), s('s_lift') + .02, .06)
X.add(boom(.7, 46), L['ex'].t1 - .02, .30); X.add(slide_whistle(900, 420, .4), L['ex'].t1 - .1, .05); [X.add(thump(64), s('s_sneak') + .04 + .42 * i, .30) for i in range(2)]; X.add(bird(3000, 2), s('s_sneak') + .9, .04)
[X.add(clunk(140, .4), s('s_seven') + .22 + d, .28) for d in (0, .10)]; X.add(slide_whistle(400, 1300, .9), s('s_seven') + .45, .055); cash(w('seven', '$') - .02)
[X.add(clunk(130 + 30 * (i % 2), .3), a + .08 + .45 * i, .24, (-.3, .3)[i % 2]) for i in range(int((f - a) / .45))]; X.add(creak(.8, 160, 260), a + .3, .10); X.add(scream(.40, 560, 880), f + .02, .34); X.add(whoosh(.3), f + .14, .20); X.add(boom(.6, 50), f + .42, .46); X.add(clunk(110, .6), f + .42, .40); X.add(dishes(.5, 12), f + .46, .14)
cash(s('s_hyd') + .18); [X.add(tick(2400), s('s_hyd') + .3 + .16 * i, .07, .4) for i in range(9)]; X.add(hiss(.5), s('s_hyd') + 1.6, .08); X.add(hiss(.8), s('s_heels') + .10, .16); X.add(sweep(90, 210, .6) * .8, s('s_heels') + .14, .10); X.add(scanbeep(900, .08), s('s_heels') + .8, .06)
q = s('s_door'); d_ = at['s_door'][1] - q; [X.add(hiss(.16), q + .05 + .38 * i, .08) or X.add(clunk(210, .3), q + .08 + .38 * i, .22) for i in range(int(d_ * .5 / .38) + 1)]; X.add(clunk(260, .7), q + d_ * .55, .50); X.add(boom(.4, 60), q + d_ * .55, .30); [X.add(bird(2600 + 300 * i, i + 1), s('s_bonk') + .1 + .28 * i, .06, (-.5, .5)[i % 2]) for i in range(4)]
cash(s('s_raise') + .18); [(X.add(clunk(180 + 25 * (i % 3), .4), s('s_raise') + .12 + .483 * i, .30), X.add(crunch(.2), s('s_raise') + .14 + .483 * i, .14)) for i in range(int((s('s_apart') - s('s_raise')) / .483))]; X.add(gasp(.4), s('s_apart') + .5, .16); X.add(hiss(.2), s('s_apart') + .1, .07)
B.add(crowd(s('s_stilt') - s('s_party'), 9), s('s_party'), .035); X.add(shimmer((784, 988, 1175)), L['party'].t1 + .05, .07); X.add(twang(150, .5), s('s_guy') - .02, .14); X.add(string(392, 1.0, .5), s('s_guy') + .3, .08); [M.add(string(f_, .8, .5), s('s_sad') + .05 + .22 * i, .20) for i, f_ in enumerate((329.6, 311.1, 293.7))]
q = s('s_stilt'); X.add(slide_whistle(300, 1900, .55), q + .04, .10); X.add(twang(120, .4), q + .55, .10); cash(w('stilt', '$') - .3, .10); X.add(flutter(.6), q + 1.0, .06, .4); X.add(squeaky(.14, 1800), q + 1.75, .08); B.add(desertwind(s('s_end') - q) if 'desertwind' in globals() else white(s('s_end') - q) * .02, q, .05)
q = s('s_end'); [X.add(scanbeep(880, .07), q + .1 + .6 * i, .05) for i in range(4)]; X.add(creak(1.4, 120, 330), L['end'].t0 + .6, .14); X.add(crinkle(.2), q + .05, .10); X.add(slide_whistle(260, 1500, .5), at['s_last'][0] - .10, .08)
q = s('s_last'); B.add(crowd(TOT - q, 6), q, .03); X.add(buzz(), q + .66, .22); X.add(slurp(.4), q + 1.15, .12, .5); [X.add(squeaky(.05, 1900 + 100 * i), q + 1.55 + .08 * i, .06, .5) for i in range(3)]
M.b *= .85; clear_words(E, V, M, X, B, most=13.0, more={**{q: 11 for q in L}, 'ex': 14, 'ex2': 13, 'door2': 13, 'hyd2': 13, 'end': 13}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
