from sound_bees import *
from sound_put import nyl, harmonica
from sound_band import bassdrum, glock, triangle
from sound_ridge import winmotor
from sound_rollbed import barefoot
from sound_lake import hum6
from sound_tent import rustle
from sound_greg import pitter
from sound_raft import rubbery
import ep42 as E
# The bees have a tune of their own, and it never stands still (move42): in minor on a kazoo as long as he runs, in major with a tuba once he knows that they are only moving. The dance is the same tune in three, a circle is six notes that come back to where they were. At three the light hums three notes, and ten thousand bees hum them back. At the very end they know all six.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.02
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, why, title, run, gap, land, move, want, dance, circ, light, tie, vote, end1, end2 = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
def level(x, k): """k: a curve over the length of x, as points (place, loudness)"""; t = np.linspace(0, 1, len(x)); e = np.interp(t, [q[0] for q in k], [q[1] for q in k]); return x * (e[:, None] if x.ndim == 2 else e)
def sw(a, b, g, k=((0, 1), (1, 1)), lo=None, pan=0.0, **kw): y = swarm42(b - a, **kw); y = np.stack([filt(filt(q, lo), lo) for q in y.T], 1) if lo else y; y = level(y, k); f = int(.012 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; X.add(y, a, g, pan)
# ---- the air ----
DAY = ('s_corner', 's_behind', 's_dont', 's_run', 's_jacket', 's_swat', 's_car', 's_land', 's_nobody', 's_movers', 's_queen', 's_homeless', 's_scouts', 's_boot', 's_door'); from sound_more import lakeshore
K.bed(np.concatenate([lakeshore(6.0, 5)] * (int(TOT / 6) + 1))[:int(TOT * SR)], {**{k: .030 for k in DAY}, 's_title': .03, 's_corner2': .035, 's_late': .022, 's_song': .02, 's_so': .02}); K.bed(crickets(TOT, 4, 6), {'s_homeless': .012, 's_scouts': .012, 's_boot': .014, 's_door': .014, 's_dance': .010, 's_angle': .010, 's_circle': .012, 's_late': .060, 's_glow': .030, 's_hums': .024, 's_back': .018, 's_song': .022, 's_tie': .030, 's_gap2': .034})
K.bed(swarm42(12.0, 26, 226, seed=5, lo=170, hi=1500)[np.arange(int(TOT * SR)) % int(12.0 * SR)], {'s_dark': .070, 's_really': .030, 's_dance': .020, 's_angle': .018, 's_circle': .024, 's_glow': .046, 's_hums': .022, 's_back': .030, 's_tie': .036, 's_gap2': .040, 's_sunrise': .022, 's_c1': .024, 's_c2': .034, 's_c3': .050, 's_found': .034, 's_bright': .050, 's_scouts': .036, 's_homeless': .030, 's_late': .040})
ding2 = lambda t, m, g=.12, pan=0.0: M.add(marimba(m2(m), 1.0, .5, 3), t, g, pan)
# ---- around the corner ----
a, b = at['s_corner']; z = at['s_dont'][1]; sw(a, z, .34, ((0, .42), (.30, .80), (.36, 1), (.62, .95), (1, .70)), n=46, f=228, seed=3); [X.add(onebee42(.55, 240 + 14 * i, .5, (-1) ** i, 3 + i), a + .12 + .42 * i, .10, 0) for i in range(3)]
song(move42(0, 12, .150, ('whistle',), True, comp=1.0), a + .02, b - .02, -30.5, cut=True); [X.add(toy_squeak(), t, .035, -.3) for t in (.05,)]
a, b = at['s_behind']; X.add(whoosh(.24), a - .10, .08, .2); q = a + .28; M.add(strings([62, 63, 68, 69], .9, 5, 1.0, trem=.7, att=.01), q, .16, 0); X.add(bassdrum(1.1, 1.0, 3), q, .22, 0); X.add(toy_squeak(), q + .02, .09, -.2); X.add(gasp(.30, 2), q + .10, .06, -.2)
a, b = at['s_dont']; q = hook.at(9) + .02; [X.add(woodblock(520, .12), q + d_, g, .3) for d_, g in ((0, .15),)]; X.add(filt(buzz(), 1300), q + .24, .07, .3); [X.add(toy_squeak(), t, .05, -.4) for t in (hook.at(11) + .16, we(hook, 13) + .04)]; song(move42(8, 20, .145, ('kazoo',), low=1, comp=0, block=.6), a, b, -31, cut=True)
# ---- they wait ----
a, b = at['s_wait']; X.add(plunge(1.2, 2, .8), a + .01, .12, -.3); sw(a, b, .10, ((0, .8), (1, .8)), 620, .3, n=20, f=222, seed=8); [X.add(tick(1500 if i % 2 else 1900), a + .35 + .55 * i, .16, .35) for i in range(5)]; [ding2(a + .35 + .55 * i, (62, 57)[i % 2], .10, .3) for i in range(5)]; X.add(under(bubbling(b - a, 26, 300, 900, 5), 1100), a + .1, .07, -.2)
# ---- can you make it to morning ----
a, b = at['s_title']; M.add(bassdrum(1.2, 1.3, 3), a + .06, .30); chord([50, 57, 62, 65, 69], a + .06, b - a - .1, -31, 11, .9, att=.03, rel=.4); [X.add(barefoot(3 + i, 1.0), a + .08 + .155 * i, .07, -.5 + .09 * i) for i in range(11)]; sw(a, b, .13, ((0, .5), (1, 1)), None, -.2, n=26, f=236, seed=9)
# ---- he runs, with a duck ----
a, b = at['s_run']; z = at['s_car'][0]; song(move42(0, 32, .118, ('kazoo',), comp=1.0, block=1.0), a, z, -27.0, cut=True); sw(a, z, .22, ((0, .8), (.4, 1), (.7, .8), (1, 1)), None, -.3, n=40, f=240, seed=11)
[X.add(at_pitch(toy_squeak(), 1.0 + .12 * (i % 2)), a + .06 + .165 * i, .055, .2) for i in range(int((at['s_swat'][0] - a) / .165))]; [X.add(thump(120), a + .02 + .165 * i, .06, .2) for i in range(int((at['s_swat'][0] - a) / .165))]
a, b = at['s_jacket']; X.add(rustle(.34, 33), run.at(3) - .06, .11, .2)
a, b = at['s_swat']; [X.add(whoosh(.16, i % 2 == 0), a + .05 + .19 * i, .10, -.2) for i in range(2)]; X.add(filt(buzz(), 1500)[:int(.13 * SR)] * np.linspace(1, .2, int(.13 * SR)), run.at(8) - .12, .15, 0)
a, b = at['s_car']; q = a + .30; X.add(doorslam(.7), q - .02, .42, .1); X.add(clunk(210, .5), q, .10, .1); X.add(toy_squeak(), a + .14, .08, .5); [X.add(thump(260 + 30 * i), q + .12 + .055 * i, .05, -.4 + .1 * i) for i in range(6)]
a, b = at['s_up']; [X.add(at_pitch(winmotor(.30), 1.0 + .10 * i), a + .07 + .075 * i, .10, (-.4, .4, -.4, .4)[i]) for i in range(4)]; [(X.add(pop(620 + 90 * i), a + .355 + .075 * i, .08, (-.4, .4, -.4)[i]), ding2(a + .36 + .075 * i, (74, 78, 81)[i], .12, (-.4, .4, -.4)[i])) for i in range(3)]; sw(a, b, .07, ((0, 1), (.7, .7), (1, .7)), 900, n=22, f=226, seed=13)
# ---- that one never does ----
a, b = at['s_gap']; X.add(at_pitch(winmotor(.55), .86), a + .02, .17, 0); X.add(at_pitch(winmotor(.30), .74), a + .62, .13, 0); X.add(rubbery(.4, 300, 4), a + .52, .12, .2); [X.add(boop36(), t, .07, s_) for t, s_ in ((a + .10, -.3), (a + .13, .3))]; sw(a, b, .055, ((0, .8), (1, .9)), 1000, n=20, f=226, seed=14)
[M.add(clar(m2(k), d_), a + t_, .085, .1) for k, t_, d_ in ((62, .10, .18), (65, .42, .16), (64, .74, .16), (61, 1.06, .30))]; q = gap.at(3) + .30; X.add(onebee42(.7, 262, .4, 1, 5), q, .17, .1); [M.add(glass(m2(k), 1.2), we(gap, 6) + .10 + .10 * i, .06, .1) for i, k in enumerate((81, 86))]; X.add(pop(760), we(gap, 6) + .10, .07, .1)
# ---- all ten thousand ----
a, b = at['s_land']; z = at['s_dark'][1]; sw(a, b, .34, ((0, .7), (.45, 1), (1, .55)), n=52, f=234, seed=15, wob=9); q = land.at(4); r_ = np.random.default_rng(4); [X.add(thump(r_.uniform(150, 420)), a + .15 + 1.25 * r_.beta(2.2, 2.0), r_.uniform(.02, .06), r_.uniform(-.7, .7)) for _ in range(46)]; X.add(pitter(1.1, 60, 3, 1500), a + .3, .06, 0); song(move42(16, 32, .135, ('kazoo', 'tuba'), comp=.6, block=.8), a, b, -29.5, cut=True)
a, b = at['s_dark']; M.add(tuba(m2(38), .9), a + .03, .20, 0); chord([38, 50, 53, 56], a, b - a, -33, 21, .5, trem=6.0, att=.1, rel=.1); [M.add(pizz(k, .4, 3), a + .55 + .22 * i, .07, .2 * (-1) ** i) for i, k in enumerate((62, 61, 62))]
# ---- they are moving ----
a, b = at['s_nobody']; sw(a, b, .15, ((0, 1), (.3, .8), (.4, .35), (1, .35)), n=30, f=222, seed=16); X.add(whoosh(.36), a - .02, .07, .2); [M.add(bone_, t, .11, .2) for bone_, t in ((tuba(m2(50), .16), a + .40), (tuba(m2(54), .16), a + .58), (tuba(m2(57), .30), a + .76))]; [M.add(uke(m2(k), .7, k), a + .76 + .012 * i, .10, -.2) for i, k in enumerate((62, 66, 69, 74))]; M.add(whistle(m2(81), .12, 2), a + 1.16, .05, .2); M.add(whistle(m2(86), .22, 3), a + 1.29, .05, .2)
a, b = at['s_movers']; z = at['s_queen'][1]; song(move42(0, 18, .142, ('clar', 'whistle'), True, bassv='tuba', comp=1.0, block=.7), a, z, -27.5, cut=True); [X.add(dishes(.3, 7, 3 + i), a + .12 + .33 * i, .085, -.4 + .4 * i) for i in range(3)]; sw(a, b, .15, n=16, f=236, seed=17)
a, b = at['s_queen']; sw(a, b, .17, ((0, .2), (.4, .9), (1, 1)), n=26, f=230, seed=18, pan=.2); [M.add(harp(m2(k), 1.2, i), move.at(7) - .05 + .045 * i, .07, .2) for i, k in enumerate((74, 78, 81, 86))]; X.add(pop(700), move.at(8) + .02, .16, .3); M.add(glock(m2(86), .9), move.at(8) + .02, .06, .3)
a, b = at['s_homeless']; [M.add(kazoo42(m2(k), d_, 3, .012, .5), a + t_, .055, .1) for k, t_, d_ in ((69, .04, .34), (65, .40, .30), (62, .74, .52))]; chord([38, 50, 57, 62, 65], a, b - a, -34, 23, .6, att=.2, rel=.2)
# ---- the scouts ----
a, b = at['s_scouts']; q = want.at(4); [X.add(snap(), a + .22 + .07 * i, .06, (-.5, 0, .5)[i]) for i in range(3)]; [X.add(onebee42(.62, 238 + 16 * i, .15, (-1, 1, 1)[i], 20 + i), q + .08 + .04 * i, .22, 0) for i in range(3)]; song(move42(0, 10, .150, ('marimba',), True, comp=.6, block=1), a, b, -30, cut=True)
a, b = at['s_boot']; q = want.at(9); X.add(onebee42(.5, 250, .6, 1, 31), a + .02, .16, -.2); X.add(cork(), q - .06, .20, -.1); [M.add(tuba(m2(k), d_), want.at(10) + t_ + .30, .13, 0) for k, t_, d_ in ((46, 0, .14), (45, .17, .34))]; [M.add(pizz(k, .4, 3), a + .10 + .20 * i, .08, .1) for i, k in enumerate((62, 64, 66, 67))]
a, b = at['s_door']; q = want.at(13); X.add(tape_zip(.44), q - .34, .17, -.1); X.add(pop(860), q + .30, .16, .2); X.add(onebee42(.6, 246, .3, 1, 33), a + .02, .13, -.2); [M.add(harp(m2(k), 1.4, i), q + .30 + .05 * i, .08, .2) for i, k in enumerate((74, 78, 81))]; ding2(q + .30, 74, .12, .2); [M.add(pizz(k, .4, 3), a + .08 + .20 * i, .08, .1) for i, k in enumerate((69, 67, 66, 64))]
# ---- the dance ----
RP = 1 / 1.05; a, b = at['s_dance']; z = at['s_angle'][1]; t0 = a - .02 * RP; song(waltz42(0, 5, RP / 3, ('marimba',), True, comp=1.0), max(t0, a), z, -28.0, cut=True)
def rounds_(a, b, per, off, run_=.5):
    k = math.ceil((0 - off)); out = []
    while (k - off) * per < b - a: out.append(a + (k - off) * per); k += 1
    return [t for t in out if t >= a - .01]
[X.add(waggle42(.5 * RP, 262, 15.0, i), t, .16, .15) for i, t in enumerate(rounds_(a, b, RP, .02))]; a2, b2 = at['s_angle']; [X.add(waggle42(min(.5 * RP, b2 - t), 262, 15.0, i), t, .12, -.1) for i, t in enumerate(rounds_(a2, b2, RP, 0))]
X.add(ding(m2(86)), a2 + .14, .09, -.1); M.add(glass(m2(86), 1.4), a2 + .14, .05, -.1); q = a2 + .35 * (dance.at(12) + .15 - a2); X.add(slide_whistle(620, 1180, .36), q, .09, .1); X.add(pop(900), q + .38, .12, .2)
a, b = at['s_far']; X.add(waggle42(dance.at(17) + .15 - a - .1, 268, 15.0, 3) * np.linspace(.5, 1, int((dance.at(17) + .15 - a - .1) * SR)), a + .10, .17, 0); [M.add(marimba(m2(k), .5, .5, 2), t, .12, 0) for k, t in zip((62, 64, 66, 67, 69, 71, 73, 74), np.linspace(a + .12, dance.at(17) + .10, 8))]; X.add(pop(700), dance.at(16) + .12, .14, -.2)
a, b = at['s_tree']; e = dance.words[22][2]; d_ = e - a - .05; X.add(waggle42(d_, 268, 15.0, 4), a + .05, .17, .1); [M.add(marimba(m2(k), .5, .5, 2), t, .12, .1) for k, t in zip((74, 76, 78, 79, 81, 83, 85, 86), np.linspace(a + .05, e - .04, 8))]; X.add(pop(980), e + .06, .16, .2); [M.add(harp(m2(k), 1.6, i), e + .06 + .04 * i, .13, .2) for i, k in enumerate((62, 69, 74, 78, 81, 86))]
# ---- a circle ----
a, b = at['s_circle']; z = at['s_close'][1]; song(round42s((z - a) / .80 + 1, .80, ('mbox',)), a, z, -29.0, cut=True); [X.add(onebee42(.80, 254, .5, 1, 40, 1 / .8), a + .8 * i, .15, 0) for i in range(3)]
a, b = at['s_close']; X.add(ping(660, .9), a + .12, .15, -.1); X.add(ping(660, .9), circ.at(10) + .10, .12, -.1); X.add(whoosh(.55), circ.at(11) + .05, .15, 0); chord([38, 50, 56, 62], a, b - a, -34, 31, .5, trem=5.0, att=.3, rel=.05)
a, b = at['s_really']; X.add(tape_zip(.42), a + .05, .19, -.2); q = circ.at(13); [M.add(clar(m2(k), d_), we(circ, 13) + .06 + t_, .10, .1) for k, t_, d_ in ((69, 0, .13), (75, .15, .30))]; X.add(gulps(1), we(circ, 13) + .30, .20, 0); M.add(pizz(50, .5, 3), a + .03, .12, 0); [X.add(tick(2300), a + .50 + .04 * i, .03, .2) for i in range(5)]
# ---- 3 AM ----
a, b = at['s_late']; chord([50, 57, 62], a, at['s_song'][1] - a, -36, 41, .35, att=.8, rel=.4); [X.add(np.asarray(snoring(.55, 3 + i)) if i % 2 else at_pitch(snoring(.5, 5), 1.9), (a - .02, a + 1.62, a + 2.1)[i], .055, .3 * (-1) ** i) for i in range(3)]; [X.add(barefoot(3 + i, 0), we(light, 0) + .06 + .36 * i, .12, -.6 + .12 * i) for i in range(4)]; M.add(glass(LIGHT[0][0], 2.4), a + 1.2, .09, -.4)
a, b = at['s_glow']; [M.add(glass(m2(k), 1.3), a + .03 + .085 * i, .075, -.6 + .2 * i) for i, k in enumerate((74, 76, 79, 81, 86, 88))]
a, b = at['s_hums']; X.add(under(thump(140), 700), a + .06, .10, .5); X.add(pitter(.42, 46, 7, 1700), a + .04, .05, .5); H0 = we(light, 8) + .08; NT = [(0, .25, 62, 0), (.26, .72, 69, 0), (1.0, .52, 67, 0)]; X.add(hum6(NT, seed=5, wet=.24)[1], H0, .30, .35)
a, b = at['s_song']; H1 = light.t1 + .06; HB = ((293.66, .26), (440.0, .74), (392.0, .60)); X.add(hum42(HB, 1.0, 7, 34), H1, .40, 0); M.add(np.asarray(hum42(HB, 1.0, 9, 16, .5)), H1, .16, 0); [M.add(harp(f / 2, 1.6, 3), H1 + d_, .07, 0) for f, d_ in ((293.66, 0), (440.0, .26), (392.0, 1.0))]
sw(light.at(12) - .05, light.t1 + .06, .05, ((0, .2), (1, 1)), 1600, n=22, f=294 / 2 * 1.5, seed=19)
a, b = at['s_tie']; q = tie.at(4) + .10; X.add(rub(.34, 900, 5200), a + .10, .12, -.2); X.add(rub(.26, 900, 5200), q - .28, .13, .2); X.add(under(pop(420), 1500), q + .04, .18, 0); [M.add(harp(m2(k), 1.8, i), q + .04 + .09 * i, .10, .1 * i) for i, k in enumerate((74, 81))]; X.add(pitter(.5, 30, 9, 1500), q + .40, .07, 0)
a, b = at['s_gap2']; q = tie.at(11); [M.add(glass(LIGHT[i][0] * 2, 2.0), q + .02 + d_, .10, .2) for i, d_ in ((3, 0), (4, .22), (5, .55))]; X.add(onebee42(.5, 266, .4, 1, 44), q - .30, .13, .3); X.add(blip(1500), q + .46, .09, .3)
# ---- the vote ----
a, b = at['s_sunrise']; [X.add(chirps(5 + i, 3500 + 260 * i, 5), a + .05 + .55 * i, .05, (-.6, .6, -.2)[i]) for i in range(3)]; chord([50, 57, 62, 66, 69, 74], a, b - a + .1, -29.0, 43, 1.0, att=.5, rel=.2); q = vote.at(1); X.add(boom(.5, 80), q + .10, .16, 0); X.add(knock(300, .2), q + .10, .12, 0); X.add(thump(150), we(vote, 3) + .04, .12, 0)
for (nm, vs, up, g) in (('s_c1', ('mbox',), 0, -28.0), ('s_c2', ('mbox', 'marimba'), 0, -26.5), ('s_c3', ('mbox', 'marimba', 'clar', 'pizz'), 0, -24.5)): a, b = at[nm]; song(round42s((b - a) / .87 + 1, .87, vs, True, up, 1.0 if nm != 's_c1' else 0), a, b, g, cut=True); X.add(pop(700 + 120 * len(vs)), a + .06, .10, 0); X.add(swarm42(b - a, 8 + 10 * len(vs), 240, seed=50 + len(vs)), a, .05 + .03 * len(vs), 0)
# ---- so did they ----
a, b = at['s_found']; chord([50, 57, 62, 66, 69, 74, 78], a, b - a + .15, -25.5, 47, 1.1, att=.12, rel=.3); [M.add(harp(m2(k), 1.8, i), a + .04 + .05 * i, .08, -.4 + .1 * i) for i, k in enumerate((62, 66, 69, 74, 78, 81, 86))]
a, b = at['s_so']; q = end1.at(3) - .10; y = swarm42(1.25, 50, 226, seed=23, wob=7); n = len(y); idx = np.minimum(n - 1, (np.cumsum(np.linspace(1.0, 2.3, n)) / 1.0)).astype(int); y = level(y[idx][:int(.86 * SR)], ((0, .5), (.55, 1), (.9, .9), (1, 0))); X.add(y, q, .34, .1); sw(a, q + .02, .10, n=26, f=226, seed=24); X.add(slurp(.62), q + .22, .16, .1); X.add(cork(), q + .90, .22, .1); X.add(onebee42(.36, 270, .3, 1, 25), q + 1.02, .10, .1); X.add(pop(1100), q + 1.28, .08, .1)
a, b = at['s_bright']; z = end2.t1 + .32; song(move42(0, 32, .150, ('clar', 'whistle'), True, bassv='tuba', comp=1.0, block=.7), a + .02, z, -27.5, fade=.1); X.add(buckle(), a + .10, .18, -.4); sw(a, b, .12, n=22, f=224, seed=61)
from sound_more import motor as mot
a, b = at['s_lane']; X.add(filt(mot(b - a, 38, 40, .5), 700) * .9, a, .16, -.2); [X.add(pass_by(.55, 150, 1100, 3 + i, 1), a + .10 + .50 * i, .10, .4) for i in range(4)]
a, b = at['s_corner2']; H2 = end2.t1 + .10; SIX = tuple((f, bt * .29) for f, bt in LIGHT); X.add(hum42(SIX, 1.0, 13, 34), H2, .30, .1); M.add(np.asarray(hum42(SIX, 1.0, 15, 16, .5)), H2, .12, 0); [M.add(uke(f, .9, 3), H2 + d_, .10, -.1) for f, d_ in ((293.66, 0), (440.0, .145), (392.0, .58), (329.63, .725), (369.99, .87), (293.66, 1.16))]
X.add(level(filt(mot(b - a, 26, 31, .5), 620), ((0, .3), (1, 1))), a, .15, .4); zz = TOT - .95; X.add(click(1500), zz + .62, .12, .1); X.add(pop(620), zz + .635, .12, .1); sw(TOT - .5, TOT, .12, ((0, 0), (1, 1)), None, .3, n=30, f=228, seed=3)
if __name__ == '__main__': K.finish('ep42', {'title': 9.5, 'hook': 10.5, 'why': 11, 'end1': 11.5, 'end2': 11.5, 'circ': 11, 'light': 11.5}, ((title, 4, .4), (title, 5, .4), (run, 8, .30)))
