from audio_freeze import *
from sound_greg import *
from sound_booth import pickup5
from sound_booth import mouthwhistle
from sound_rollbed import springs
from sound_tent import marching
from sound_band import glock
from sound_river import marimba
from sound_tide import harp
from sound_booth import phonebell
from sound_fjord import strings
import gg10 as E
# GG10. The jingle of the company that sells Dennis: a shuffle in G for whistle, marimba, upright bass and finger snaps, as cheerful as a man who will not leave. With every step one player more: tuba for the line at the door, trombone-like reeds and claps for the couch,
# bells for Dennis Premium. It stops dead when he holds his mouth shut and again when they watch him sleep. On hold the same tune through a telephone. At the end the whole band plays in his house, and he stands outside.
ep = 'gg10'; TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w
def shout(x): y = x + .55 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.4)
def line_(x): y = filt(x, [240, 5200], 'band') + .25 * filt(x, [1800, 4600], 'band'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 1.8)
EFFECT.update(robot=line_, greg=shout, gregw=lambda x: x, dennis=tight, premium=deep); GAIN.update(robot=1.05, greg=1.05, gregw=1.05, dennis=1.02, premium=1.10); put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
MEL = (7, None, 9, 7, None, 4, 7, None, 12, None, None, 11, None, 9, 7, None, 5, None, 7, 5, None, 2, 5, None, 9, None, None, 7, None, 5, 4, None, 7, None, 9, 7, None, 4, 7, None, 12, None, 14, 16, None, 14, 12, None, 9, None, 12, 9, None, 7, 5, None, 4, 2, None, -1, 0, None, None, None)
CHD = ((0, 4, 7), (0, 4, 9), (5, 9, 12), (-5, -1, 2), (0, 4, 7), (-3, 0, 4), (2, 5, 9), (0, 4, 7)); R = 392.0; F = lambda n: R * 2 ** (n / 12)
def jingle_(a, b, k=0, z=.118, g=1.0, n=1, Z=M):
    """n: how many players. Swing: the off beats come late."""
    t = a
    while t < b - .04:
        j = k % 64; c = CHD[j // 8]; m = MEL[j]; q = t + (.028 if j % 2 else 0)
        if m is not None:
            Z.add(mouthwhistle(F(m + 12), .16, 1 + j % 5), q, .085 * g, .25); Z.add(marimba(F(m), .4), q, .17 * g, -.2)
            if n > 2: Z.add(reed(F(m - 12), .14), q, .10 * g, -.35)
            if n > 3: Z.add(glock(F(m + 12), .5), q, .055 * g, .4)
        if j % 4 == 0: Z.add(upright(F(c[0] - 24 + (7 if j % 8 == 4 else 0)), .28), t, .44 * g); n > 1 and Z.add(tuba(F(c[0] - 36 + (7 if j % 8 == 4 else 0)), .26), t, .26 * g)
        if j % 4 == 2: Z.add(snap(), t, .14 * g, -.3); [Z.add(uke(F(q_), .18), t + .006 * i, .055 * g, .1) for i, q_ in enumerate(c)]; n > 2 and Z.add(clap(), t, .09 * g, .3)
        j % 2 == 0 and Z.add(brush(.035), t, .05 * g, .35); t += z; k += 1
    return k
P = Mix(TOT); k = jingle_(0, s('s_door') - .02, 0, .112, 1.0, 1); k = jingle_(s('s_door'), s('s_no') - .02, k, .112, 1.1, 2); k = jingle_(s('s_more'), s('s_yes') - .02, k, .112, 1.0, 3); k = jingle_(s('s_yes'), s('s_shut') - .04, k, .112, .85, 1); k = jingle_(L['noth'].t0, s('s_hell') - .02, k, .112, 1.0, 3); jingle_(s('s_prem') + .06, s('s_watch') - .03, 32, .150, .85, 4)
jingle_(s('s_conn') + .05, s('s_this') - .04, 0, .118, 1.5, 1, P); y = filt(np.stack([filt(P.b[:, i], [420, 2900], 'band') for i in (0, 1)], 1).mean(1), 200, 'high'); M.b += np.stack([y, y], 1) * 1.3
k = jingle_(s('s_press'), s('s_what') - .02, 0, .112, .9, 2); k = jingle_(s('s_gone'), s('s_carry'), 32, .100, 1.0, 3); k = jingle_(s('s_carry'), s('s_bull') - .02, k, .100, 1.05, 3)
P2 = Mix(TOT); k2 = jingle_(s('s_bull'), s('s_end') - .02, k, .104, 1.4, 4, P2); M.b += np.stack([filt(P2.b[:, i], 520) for i in (0, 1)], 1) * .9; jingle_(s('s_end'), TOT, k2, .104, 1.05, 4)
def logo(t, g=.10, up=0): [X.add(glock(F(n + 12 + up), .7), t + .07 * i, g, .2) for i, n in enumerate((0, 4, 7, 12))]
# the room and the people
X.add(scream(.09, 640, 900, fall=.03), 0, .30); X.add(springs(), .02, .16); X.add(creak(.7, 240, 330), .25, .06, -.4); X.add(springs(d=.3), s('s_cancel') + .02, .12); logo(s('s_eleven') - .02, .08); [X.add(blip(700 + 60 * i), L['eleven'].t1 + .02 + .05 * i, .05) for i in range(4)]
a = s('s_door'); X.add(liftding(1), a - .06, .12); X.add(creak(.3, 300, 420), a, .09); X.add(footsteps(at['s_door'][1] - a, 7, 4, many=5), a, .10); X.add(shimmer((784, 988, 1175)), L['hi'].t1 + .02, .05); [X.add(squeaky(.07, 1500 + 90 * i), L['hi'].t1 + .06 + .05 * i, .04, (-.5, .5)[i % 2]) for i in range(5)]
X.add(orch_hit(82.4, .4), s('s_no') - .02, .18); X.add(whoosh(.12), s('s_no') - .08, .16); X.add(shimmer((1175, 1480, 1760)), s('s_more') + .02, .08); X.add(partyhorn(.4), L['more'].t1 + .0, .10); [X.add(springs(f=80 + 9 * i, d=.3), s('s_trial') + .02 + .22 * i, .10) for i in range(3)]
a = s('s_paper'); X.add(crinkle(.2), a, .16); [X.add(tick(1500 + 60 * (i % 5)), a + .10 + .035 * i, .09) for i in range(15)]; X.add(ding(1318), a + .64, .11)
X.add(blip(880), s('s_yes'), .08); X.add(blip(587), s('s_nob'), .08)
a, b = at['s_shut']; X.add(gasp(.25), a + .02, .12); [X.add(heart(), a + .22 + .36 * i, .30 + .05 * i) for i in range(4)]; X.add(creak(.8, 180, 290), a + .35, .10, -.5); X.add(creak(.6, 220, 320, 5), a + .7, .08, .5); X.add(gulps(1), a + .95, .12)
logo(s('s_noth') - .02, .08); a = w('noth', 'enjoy'); X.add(kaching(), a - .05, .12); X.add(partyhorn(.5, 392), L['noth'].t1, .10); X.add(springs(d=.3), s('s_hell'), .08)
a = s('s_prem'); X.add(harp(784, 1.2), a, .10); [X.add(harp(F(n + 12), 1.0), a + .045 * i, .07, -.3 + .06 * i) for i, n in enumerate((0, 4, 7, 11, 12, 16, 19, 23, 24))]; M.add(strings((67, 71, 74, 78), 1.2), a, .07); X.add(ding(2093), L['watch'].t1 + .02, .06)
a, b = at['s_watch'][0], at['s_holy'][1]; X.add(orch_hit(55, .9), a + .30, .10); [X.add(tick(1350 - 250 * (i % 2)), a + .08 + .42 * i, .20) for i in range(int((b - a) / .42))]; X.add(breath_in(.5), a + .35, .10, -.4); X.add(breath_out(.6), a + .85, .09, .4); X.add(squeaky(.16, 900), s('s_holy') + .02, .03)
X.add(orch_hit(98, .4), s('s_human') - .02, .16); X.add(boom(.5, 55), s('s_human'), .22); a = s('s_conn'); [X.add(phonebell(.38, 3), L['conn'].t1 + .05, .14)]
a = s('s_this'); X.add(phonebell(.22, 4), a - .16, .16, .5); X.add(pickup5(), a - .02, .22, .4); X.add(string(130.8, 1.0, .9), L['this'].t1 + .06, .16); X.add(creak(.35, 260, 380), L['this'].t1 + .08, .08)
X.add(shimmer((784, 988, 1175, 1568)), s('s_press') + .02, .07); M.add(pad((196, 246.9, 293.7), 1.6), w('press', 'dennis') - .1, .10); a, b = at['s_finger']; X.add(theremin(520, b - a), a, .035); X.add(drum(70, .3), a + .02, .16); X.add(heart(), a + .35, .26)
X.add(tape_zip(.18), s('s_what') - .05, .18); X.add(string(98, .9, .9), s('s_what'), .12); a = s('s_wh'); X.add(bird(3100, 2), L['wh'].t1 + .08, .06); X.add(gulps(1), L['wh'].t1 + .20, .16)
a = s('s_gone'); X.add(orch_hit(65.4, .5), a - .02, .20); X.add(partyhorn(.5, 311), L['gone'].t1 - .02, .11); X.add(buzz(), a, .10)
a = s('s_carry'); X.add(scream(.55, 620, 940), a + .02, .34); X.add(marching(.8, 8, 6, 3.4), a, .26); X.add(footsteps(.8, 8, 5, many=4), a, .22)
a = s('s_bull'); X.add(doorslam(.6), a - .04, .30); B.add(crickets(s('s_end') - a, 4, 4), a, .05); X.add(creak(.3, 320, 460), s('s_end') + .01, .10); B.add(crowd(TOT - s('s_end'), 6), s('s_end'), .035); a = L['end'].t1; X.add(slurp(.35), a + .26, .16); X.add(ding(1568), a + .62, .08)
M.b *= .85; clear_words(E, V, M, X, B, more={q: 10 for q in L}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
