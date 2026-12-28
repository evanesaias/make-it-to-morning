from sound_bison import *
from sound_put import choir7
from sound_band import bassdrum
import ep40 as E
# A tour with a tune: the clarinet asks and always goes up, the tuba says no and always goes down two notes. When the tails go up, thirteen questions stand in one chord. At 3:12 AM the tune is gone, one hears only grass, a zipper and a nose. The light walks through with its six notes, and after "He asked." the tuba says yes for the first and only time. In the morning everybody plays.
for w in ('guide', 'guide2', 'calf', 'calf2'): ROOM[w] = (.5, .09, 4500, .05)
EFFECT['guide'] = EFFECT['guide2'] = lambda x: x + .30 * filt(x, 3000, 'high') - .12 * filt(x, 150); EFFECT['calf'] = EFFECT['calf2'] = lambda x: x - .25 * filt(x, 260)
GAIN['guide'] = 1.03; GAIN['guide2'] = 1.0; GAIN['calf'] = GAIN['calf2'] = 1.02
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, pet, no, title, calm, fast, half, hoof, arm, count, pass_, why, ask, sun, likes, meas, tour, next_ = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
e = .205; BAR = 8 * e
# ---- the night: crickets until eleven, almost nothing at three, birds in the morning ----
CR = crickets(TOT + .2, 7); NIGHT_ = ('s_look', 's_ring', 's_pet', 's_no', 's_title', 's_board', 's_fast', 's_half', 's_race', 's_told', 's_lift', 's_cover', 's_good', 's_thumb', 's_arm', 's_closer', 's_tail', 's_tails', 's_ans'); LATE = ('s_count', 's_calf', 's_zip', 's_stare', 's_part', 's_past', 's_tie', 's_why', 's_ask', 's_bows')
K.bed(CR, {**{k: .085 for k in NIGHT_}, 's_wild': .035, 's_walks': .012, 's_title': .10, **{k: .030 for k in LATE}}); AIR = np.stack([filt(np.random.default_rng(i + 3).normal(0, 1, K.n), [180, 900], 'band') for i in (0, 1)], 1) * (.75 + .25 * np.sin(2 * np.pi * .21 * np.arange(K.n) / SR))[:, None]; K.bed(AIR, {**{k: .020 for k in NIGHT_}, **{k: .030 for k in LATE}, **{k: .018 for k in ('s_sun', 's_likes', 's_meas', 's_goodh', 's_tour', 's_pics', 's_queue', 's_him')}})
def birds(a, b, g=.05, seed=1, step=.62): [X.add(chirps(seed + i, 3500 + 260 * ((i * 7) % 4), 4 + (i * 3) % 4), t, g * (.7 + .3 * ((i * 5) % 3) / 2), (-.7, .6, -.2, .8)[i % 4]) for i, t in enumerate(np.arange(a, b - .3, step))]
def walk(a, b, rate, g, pan=0.0, seed=1, size=1.0): [X.add(hoof40(seed + i, size), t, g * (.8 if i % 2 else 1), pan) for i, t in enumerate(np.arange(a, b, 1 / rate))]
# ---- stay back, everybody ----
a, b = at['s_look']; X.add(grunt40(.5, 66), a + .02, .16, -.3); walk(a + .10, b, 2.6, .10, .4, 3); X.add(bigair39(True, 1.2, 3), a + .55, .06, .5); M.add(p40(tuba(m2(41), .5)), a, .16, -.1); [M.add(pizz(k, .5, i), a + .42 * (i + 1), .10, .2) for i, k in enumerate((57, 60, 65))]
a, b = at['s_ring']; q = hook.at(3) - .02; X.add(tape_zip(.36), q, .10, .1); X.add(ding(m2(84)), q + .14, .06, .2); chord([53, 57, 60], a, b - a, -33, 3, .7, att=.08, rel=.2)
a, b = at['s_wild']; [X.add(click(1500 - 200 * i), a + .03 + .07 * i, .08, 0) for i in range(2)]; [X.add(filt(smear(.16, i), 1700), a + .18 + .17 * i, .05, 0) for i in range(5)]; q = hook.at(8) + .14; X.add(gulps(1), q + .05, .10, 0); M.add(p40(clar(m2(72), .30)), q, .06, .1)
a, b = at['s_pet']; M.add(shimmer([m2(k) for k in (84, 88, 91, 96)], .05, 1.2), a, .030, .1)
a, b = at['s_no']; q = no.t0; Mix.add(M, no40(), we(no, 0) + .01, .26); X.add(jingle(.22, 4), we(no, 0) + .06, .035, .1)
# ---- can you make it to morning ----
a, b = at['s_title']; M.add(bassdrum(1.2, 1.3, 3), a + .10, .34); chord([41, 48, 53, 56, 60], a + .10, b - a - .15, -29.5, 11, .9, att=.05, rel=.5); [X.add(woodblock(900 + 70 * (i * 5 % 9), .10), a + .02 + .012 * n_ + .05, .035, -.7 + .16 * (i % 9)) for i, n_ in enumerate(range(0, 34, 2))]; X.add(grunt40(.5, 60, 5), a + 1.25, .09, .5)
# ---- know your humans ----
a, b = at['s_board']; c = at['s_walks']; song(tour40(0, 6, e), a + .02, calm.at(16) - .06, -28.2, cut=True); X.add(creak(.3, 190, 160, 5), a, .04, .1)
for w in (2, 5, 7): t = calm.at(w) - .04; X.add(slap40(w), t + .05, .15, (-.5, 0, .5)[(w - 2) // 2 if w > 2 else 0]); X.add(pop(500 + 40 * w), t + .06, .07, 0)
for i, t in enumerate((c[0], calm.at(12) - .05, calm.at(16) - .05)): X.add(polaroid40_(), t, .12, (-.4, .4, 0)[i]); X.add(slap40(i + 4), t + .15, .20, (-.4, .4, 0)[i]); M.add(pizz((57, 60, 63)[i] - 12, .6, i), t + .16, .15, 0)
q = calm.at(16) + .12; X.add(slide_whistle(420, 1700, .34), we(calm, 19) + .03, .055, -.3); X.add(boing(150, .5), we(calm, 19) + .01, .09, .1)
# ---- is it fast ----
a, b = at['s_fast']; q = fast.at(1); walk(a, q, 9, .035, .2, 5, .4); X.add(twang(150, .5), q, .07, .1); X.add(under(thump(85), 700), q + .22, .20, .2); X.add(leaves(.25, 6), q + .22, .06, .2)
a, b = at['s_half']; q = half.at(1) + .10; X.add(boom(.9, 58), q - .02, .34, -.4); X.add(springs40 := boing(110, .5), q, .12, -.2); [X.add(blip(700 + 90 * i), q + .06 + .035 * i, .04, .3 + .07 * i) for i in range(7)]; M.add(p40(tuba(m2(36), .5)), q, .18, -.3); X.add(ding(m2(79)), half.at(2) - .03, .05, -.2)
a, b = at['s_race']; Q = [half.at(7) - .16, half.at(8) - .06, half.at(9) + .02]
for i, t in enumerate(Q): X.add(pass_by(.55, 90, 900, i + 1), t, .17, 0); [X.add(hoof40(i * 9 + j), t + .04 + (0, .072, .115)[j % 3] + .19 * (j // 3), .30 * math.sin(math.pi * (j + 1.5) / 11), lerp(-.8, .8, j / 8)) for j in range(9)]; X.add(ding(m2((77, 81, 84)[i])), t + .12, .055, .4)
[X.add(footfall(np.random.default_rng(i), .7), t, .045, 0) for i, t in enumerate(np.arange(a, b, .21))]
a, b = at['s_told']; [M.add(uke(m2(k), .9, i), a + .14 + .022 * i, .10, .1) for i, k in enumerate((65, 69, 72, 77))]; [M.add(uke(m2(k), .9, i), a + .46 + .022 * i, .10, .1) for i, k in enumerate((65, 70, 74, 77))]; X.add(pop(640), a + .14, .07, .3); M.add(p40(tuba(m2(41), .4)), we(half, 13) + .06, .15, -.2); M.add(p40(tuba(m2(36), .5)), we(half, 13) + .26, .15, -.2)
# ---- how to do it right ----
a, b = at['s_lift']; q0, q1 = hoof.at(0) + .02, hoof.at(3); c = at['s_thumb']; song(tour40(4, 12, e, comp=.8), a + .05, c[0] - .05, -29.4, fade=.25)
[X.add(whoosh(.14), q0 + .13 * i, .035, -.4 + .4 * i) for i in range(3)]; [X.add(blip(520 + 120 * i), q0 + .13 * i + .10, .06, -.4 + .4 * i) for i in range(3)]; [X.add(clink(2600 + 300 * i, i + 1), q1 + .12 + .10 * i, .030, -.4 + .4 * i) for i in range(3)]; X.add(slide_whistle(900, 300, .34), b - .50, .035, .1); X.add(boom(.6, 62), b - .13, .22, .2); X.add(leaves(.2, 3), b - .12, .06, .2)
a, b = at['s_cover']; q = hoof.at(8) - .10; X.add(whoosh(.30), q, .06, 0); X.add(under(thump(70), 500), q + .24, .20, 0); X.add(cork(), q + .26, .05, 0)
a, b = at['s_good']; X.add(tape_zip(.40), a + .10, .09, .1); t = hoof.at(15); X.add(ding(m2(84)), t, .08, .1); X.add(ding(m2(89)), t + .09, .07, .1)
a, b = at['s_thumb']; q = hoof.at(21) - .06; X.add(filt(buzz(), 900), a + .06, .05, .2); X.add(whoosh(.26, False), q - .28, .05, 0); X.add(ding(m2(84)), q + .06, .08, .2); X.add(ding(m2(89)), q + .15, .07, .2); [M.add(pizz(k, .5, i), a + .14 + .30 * i, .11, 0) for i, k in enumerate((53, 57, 60))]
# ---- the arm and the tail ----
a, b = at['s_arm']; q = arm.at(2) - .10; X.add(whoosh(.22), q, .06, .2); X.add(rustle40 := leaves(.18, 5), q, .02, .2); t = arm.at(7); X.add(click(2200), t, .09, .3); M.add(glass(m2(89), 1.6), t, .05, .3); O = herd40('ep40'); Mix.add(X, unit(O), arm.at(8) + .02, .15); chord([53, 56, 60], a, b - a, -34, 7, .5, trem=6.0, att=.3, rel=.2); [X.add(pip_pip(1900, 1), t_, .012, .3) for t_ in np.arange(a + .3, t, .71)]
a, b = at['s_closer']; [X.add(footfall(np.random.default_rng(i + 40), .8), a + .05 + .21 * i, .06 + .02 * i, 0) for i in range(7)]; [M.add(p40(clar(m2(k), .16)), a + .10 + .21 * i, .055 + .008 * i, .1) for i, k in enumerate((60, 61, 62, 63, 64, 65))]; X.add(pip_pip(2600, 2), b - .42, .04, .3); X.add(shutter(), b - .12, .16, .2)
a, b = at['s_tail']; q = arm.at(20) - .06; X.add(creak(.30, 120, 210, 8), q - .04, .05, 0); M.add(tailup40(.44), q, .19, 0); f = arm.at(23) - .30; [M.add(glass(m2(k), .9), f + .10 * i, .035, .6 - .12 * i) for i, k in enumerate((96, 94, 97, 93, 91))]; M.add(glass(m2(84), 1.8), arm.at(24) + .20, .10, 0); X.add(plip(1500), arm.at(24) + .20, .09, 0)
a, b = at['s_tails']; n = 0; SC = (53, 55, 57, 60, 62, 65, 67, 69, 72, 74, 77, 79, 81)
for i in range(13): j = [(k * 5) % 13 for k in range(13)].index(i); t = a + .02 + .045 * i; M.add(tailup40(.24, SC[i] - 8, SC[i], .8, i), t, .080, -.8 + 1.6 * ((j * 7) % 13) / 12)
chord([53, 60, 65, 69, 72], a + .50, b - a - .45, -30, 13, .9, trem=8.0, att=.08, rel=.15)
a, b = at['s_ans']; q = arm.at(30); Y = unit(np.asarray(hum25([((m2(41), m2(48), m2(53)), .8), ((m2(36), m2(43), m2(48)), 1.9)], .26, 3, .9, .1))) if False else None; Mix.add(M, no40(.20), we(arm, 30) + .02, .28); [M.add(p40(clar(m2(k), .2)), we(arm, 30) + .02 + .20 * i, .05, .2) for i, k in enumerate((69, 65))]; X.add(jingle(.2, 6), we(arm, 30) + .05, .03, 0)
# ---- 3:12 AM ----
a, b = at['s_count']; song(tour40(1, 2, .30, None, .0, 1.0, .0, True), a, a + 2.2, -36, fade=.4); q = [count.at(i) for i in range(3)]; walk(a + .05, q[0], 3.0, .08, -.4, 7); walk(q[0] + .44, q[1], 3.2, .08, 0, 17); walk(q[1] + .56, q[2] - .08, 3.2, .08, .3, 27); X.add(owl(330), a + .1, .030, .7)
for i in (0, 1): M.add(marimba(m2((65, 67)[i]), .9, .4, i), we(count, i) + .02, .12, -.3 + .4 * i); X.add(bigair39(True, 1.3, 3 + i), q[i] + .4, .035, -.4 + .5 * i)
t = we(count, 2) + .03; M.add(p40(clar(m2(68), .55)), t, .07, .3); M.add(upright(m2(29), 1.4, 5), t, .16, 0)
a, b = at['s_calf']; [X.add(bigsniff(.20, i + 1), a + (.10, .30, .66, .84)[i], .13, -.1) for i in range(4)]; [X.add(filt(crinkle(.10, i), 3500), a + .16 + .56 * i, .05, .1) for i in (0, 1)]; [X.add(blip(420 + 30 * (i % 2), .05), a + .1 + .13 * i, .012, -.6) for i in range(8)]
a, b = at['s_zip']; X.add(zipper(.48), a + .08, .13, .1); X.add(leaves(.20, 8), a + .50, .035, 0); t = a + .74; X.add(click(2200), t, .10, -.2); M.add(glass(m2(89), 1.8), t, .06, -.2); chord([53, 54, 60], a + .3, b - a - .3, -33, 21, .6, trem=9.0, att=.3, rel=.05)
a, b = at['s_stare']; M.add(tailup40(.40, 48, 64), a + .16, .20, 0); chord([41, 53, 54, 60, 63], a, b - a, -29, 23, .9, trem=11.0, att=.06, rel=.03); X.add(heartbeat(1.0, 2, .2, 420), a + .10, .13, 0); X.add(heartbeat(1.0, 3, .2, 420), a + .68, .13, 0); X.add(grunt40(.5, 58, 7), a + .55, .12, 0)
# ---- let him through ----
a, b = at['s_part']; t0 = a + .55; song(lighttune(.62, 'glass', 2.0, g=1.0), t0, at['s_bows'][0], -27.0, fade=.6); chord([38, 50, 57], a + .1, at['s_past'][1] - a, -34, 31, .5, att=.8, rel=.6); X.add(np.asarray(herdwalk40(1.3, 7, 2.4, 5)), pass_.at(1), .10, 0)
a, b = at['s_past']; [X.add(barefoot(3 + i, 0), t, .060, lerp(-.7, .7, i / 4)) for i, t in enumerate(np.arange(a + .10, b, .36))]; [X.add(filt(crunch(.12), 1700), t + .02, .035, lerp(-.7, .7, i / 4)) for i, t in enumerate(np.arange(a + .10, b, .36))]; [X.add(bigair39(True, 1.1, 11 + i), a + .10 + .5 * i, .060, -.5 + .5 * i) for i in range(3)]
a, b = at['s_tie']; X.add(leaves(.22, 11), a + .14, .04, .1); X.add(slap40(9), a + .50, .05, -.2); X.add(zipper(.28, False), a + .43, .12, .2); X.add(rub(.34, 900, 5200), a + .84, .05, .1); X.add(under(pop(420), 1500), a + 1.14, .09, .1); M.add(harp(m2(77), 1.8, 4), a + 1.12, .08, .1); M.add(harp(m2(81), 1.8, 5), a + 1.20, .08, .1)
# ---- he asked ----
t = we(ask, 1) + .10; Mix.add(M, yes40(), t, .24); chord([41, 53, 57, 60, 65], t + .48, at['s_sun'][0] - t - .45, -30, 41, .9, att=.10, rel=.35); [M.add(p40(clar(m2(k), .22 if i < 2 else 1.0)), t + .24 * i, .05, .2) for i, k in enumerate((60, 65, 69))]
# ---- morning ----
a, b = at['s_sun']; c = at['s_tour']; song(tour40(0, 8, e, 'clar', .8), a + .02, at['s_waits'][0] - .02, -28.0, fade=.10); X.add(np.asarray(herdwalk40(b - a, 12, 2.3, 9)), a, .11, .2); birds(a + .1, b, .05, 3, .55); [M.add(harp(m2(k), 1.7, i), a + .06 * i, .08, -.3 + .1 * i) for i, k in enumerate((65, 69, 72, 77, 81))]
a, b = at['s_waits']; Y = tour40(0, 8, e, 'clar', .8); Y = Y[int((a - at['s_sun'][0]) * SR):]; song(np.stack([filt(q_, 900) for q_ in Y.T], 1), a, b - .02, -29.5, fade=.05); [X.add(tick(1900 + 200 * (i % 2)), a + .62 + .25 * i, .035, .2) for i in range(5)]; X.add(np.stack([filt(q_, 500) for q_ in np.asarray(herdwalk40(b - a, 8, 2.3, 19)).T], 1), a, .06, .5)
a, b = at['s_likes']; [(X.add(boing(260 + 40 * i, .22), a + .02 + .383 * i, .06, .2), X.add(hoof40(i + 60, .7), a + .36 + .383 * i, .10, .2)) for i in range(3)]; birds(a, b, .04, 13); M.add(shimmer([m2(k) for k in (77, 81, 84)], .05, 1.0), a + .10, .05, -.3)
a, b = at['s_meas']; X.add(whoosh(.34), a + .16, .05, 0); X.add(cork(), a + .60, .07, 0); M.add(p40(clar(m2(72), .25)), a + .62, .05, .1); birds(a, b, .035, 17)
a, b = at['s_goodh']; t = we(meas, 4) + .04; Mix.add(M, yes40(), t - .30, .15); chord([53, 57, 60, 65], a, b - a, -33, 43, .7, att=.2, rel=.2)
a, b = at['s_tour']; q = we(tour, 8) - .02; song(tour40(4, 9, e, 'harp', .8), a + .02, tour.at(8) - .03, -29.3, cut=True); birds(a, tour.at(8), .045, 23); X.add(shutter(), at['s_tour'][0] + (tour.at(8) - .05 - a) + .55, .22, -.2); X.add(gulps(1), q + .14, .06, -.2)
a, b = at['s_pics']; Q = [0, .46, .92, 1.40]; [X.add(swipe40(.16), a + x_, .07, .1) for x_ in Q[1:]]; X.add(wipe40 := slurp(.25), a + .02, .04, 0); [X.add(plip(700 + 150 * i), a + .25 + .5 * i, .035, .2 * (-1) ** i) for i in range(4)]; M.add(marimba(m2(60), .8, .4, 1), a + .06, .11, 0); M.add(marimba(m2(64), .8, .4, 2), a + .52, .11, 0); M.add(glass(m2(86), 2.0), a + .98, .08, 0); M.add(glass(m2(93), 2.0), a + 1.12, .07, .2); t = a + 1.44; [M.add(harp(m2(k), 1.7, i), t + .03 * i, .09, -.3 + .1 * i) for i, k in enumerate((53, 60, 65, 69, 72, 77))]; Mix.add(X, unit(herd40('ep40', 'Heh heh heh heh.', 'heh', .72, .10, 5, ('am_onyx', 'bf_emma', 'am_fenrir', 'am_santa'))), t + .10, .10)
# ---- next group ----
a, b = at['s_queue']; song(tour40(0, 2, e, 'clar', 1.0), a + .02, at['s_him'][0] + .30, -28.0, fade=.10); X.add(moose_grunt(.5, 88, 2), we(next_, 2) + .20, .10, .1); X.add(beak(1.0, 3), we(next_, 0) + .02, .05, .2) if 'beak' in globals() else None; X.add(np.asarray(bleat40 := at_pitch(unit(np.asarray(spoken('ep40', 'meh', 'Mehhh.', 'am_puck', .9))), 1.25)), we(next_, 2) + .62, .06, .6)
a, b = at['s_him']; X.add(gulps(1), a + .44, .09, -.2); [X.add(shutter(), a + t_, .13, .2 + .15 * i) for i, t_ in enumerate((.60, .78, .98))]; Mix.add(M, no40(.18), a + .30, .22); z = TOT - 1.0; X.add(click(1500), z + .62, .13, .1); X.add(pop(620), z + .635, .13, .1); M.add(harp(m2(77), 1.0, 5), z + .635, .09, .1)
if __name__ == '__main__': K.finish('ep40', {'title': 9.5, 'hook': 11, 'ask': 12, 'no': 11}, ((title, 4, .4), (title, 5, .4), (pet, 2, .3), (next_, 2, .4)))
