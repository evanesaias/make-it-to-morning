from sound_white import *
from sound_put import choir7
from sound_band import bassdrum, glock
import ep41 as E
# His tune goes up with every step, and it never gets any higher (climb41), and it stops dead whenever somebody measures. When he stops, the music stops climbing and rests for the first time. Out of the dark come the six notes of the light, always the same notes, only louder. In the morning everything slides down with the field (sink41), then his tune comes back as a plain scale: ten notes, and the eleventh is a long whistle down. On "the next mountain" the scale finally arrives.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
for w in ('soft', 'slow'): ROOM[w] = ROOM['narrator']; EFFECT[w] = R0; GAIN[w] = 1.02
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, white, title, sign, mitt, tent, small, think, stop, dark, close, sun, cloud, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
# ---- the air ----
DAY = ('s_walk', 's_go', 's_hour', 's_what', 's_trust', 's_halt', 's_title'); K.bed(hush41(TOT + .1), {**{k: .040 for k in DAY}, **{k: .016 for k in ('s_storm', 's_line', 's_flip', 's_palm', 's_but', 's_small', 's_sight', 's_people', 's_run')}, 's_orange': .03, 's_two': .03, **{k: .022 for k in ('s_late', 's_out', 's_comes', 's_big1', 's_big2', 's_tie', 's_back')}})
K.bed(np.stack([filt(q_, 200, 'high') for q_ in blizzard(TOT + .1, 30).T], 1), {**{k: .030 for k in ('s_walk', 's_go', 's_what', 's_halt')}, 's_wind': .13, 's_hour': .10, 's_hand': .06, 's_orange': .06, 's_two': .05, 's_dig': .12, 's_wait': .10, 's_late': .055, 's_out': .045, 's_comes': .035, 's_big1': .03, 's_big2': .025, 's_tie': .02, 's_back': .04}); K.bed(valley41(TOT + .1), {'s_shadow': .06, 's_sink': .10, 's_poke': .10, 's_cloud': .20, 's_eleven': .14, 's_next': .17, 's_over': .16, 's_foot': .17})
def steps41(a, b, ph0, rate, g=.12, gap=.11, sp=.0):
    """One boot each time his step is over (rate: his walk in the pictures, in radians a second)."""
    k = math.ceil((a * rate + ph0) / math.pi)
    while (k * math.pi - ph0) / rate < b - .05: X.add(snowstep41(k * 7 + 3, gap), (k * math.pi - ph0) / rate, 1.7 * g * (1 if k % 2 else .8), .15 * (-1) ** k); k += 1
def ticks41(a, b, n=14, g=.03): [X.add(tick(1900 + 260 * (i % 2)), lerp(a, b, i / n), g, .3) for i in range(n)]
ding2 = lambda t, m, g=.12, pan=0.0: M.add(marimba(m2(m), 1.0, .5, 3), t, g, pan)
# ---- it isn't getting any bigger ----
a, b = at['s_walk']; e = math.pi / 9.4 / 2; song(climb41(b - a, e, 0, 'pizz'), a, b, -26.5, cut=True); steps41(a, b, 0, 9.4, .13); ticks41(.30, we(hook, 8), 16)
a, b = at['s_same']; q = [hook.at(9) - .06, hook.at(10) - .02, hook.at(11) + .02, hook.at(13) - .04]; X.add(pop(520), q[0] + .05, .11, -.1); ding2(q[0] + .05, 72, .13, -.2); X.add(pop(520), q[1] + .05, .11, -.1); ding2(q[1] + .05, 72, .13, .2); X.add(tape_zip(.34), q[2], .06, .2); ding2(q[3] + .02, 72, .15); M.add(tuba(m2(48), .5), q[3] + .02, .13, 0)
# ---- white ----
a, b = at['s_storm']; [M.add(glass(m2(k), 1.2), a + .05 + .115 * i, .040, -.4 + .15 * i) for i, k in enumerate((93, 91, 88, 86, 84))]; X.add(plip(1500), a + .64, .10, 0); X.add(boop36(), a + .66, .05, 0)
a, b = at['s_line']; [(X.add(pfff41(.40, i + 1), white.at(w) - .02, .07, 0), M.add(glass(m2(k), 1.4), white.at(w) + .02, .05, .2 * (-1) ** i)) for i, (w, k) in enumerate(((3, 79), (5, 84)))]; q = white.at(8); X.add(slurp(.46), q - .04, .05, 0); X.add(slide_whistle(1500, 420, .44), q + .30, .045, 0); X.add(boing(190, .6), q + .64, .08, 0)
a, b = at['s_flip']; song(climb41(b - a, math.pi / 8 / 2, 2, 'clar', .6), a, b, -31, cut=True); steps41(a, b, 0, 8, .07); q = white.at(15) - .02; X.add(whoosh(.36), q, .08, 0); X.add(whoosh(.36, False), q + .10, .05, 0); ding2(q + .40, 60, .07)
a, b = at['s_palm']; q = white.at(21); [M.add(glass(m2(k), 1.5), a + .06 + .05 * i, .040, .3) for i, k in enumerate((84, 88, 91))]; X.add(cork(), we(white, 21) + .02, .08, .2); [M.add(clar(m2(k), .16), we(white, 21) + .10 + .13 * i, .06, .1) for i, k in enumerate((67, 73))]
# ---- can you make it to morning ----
a, b = at['s_title']; M.add(bassdrum(1.2, 1.3, 3), a + .10, .34); chord([43, 50, 55, 59, 64], a + .10, b - a - .15, -30, 11, .9, att=.05, rel=.5); steps41(a, b, 0, 8, .06); [M.add(shep41(lambda k: pizz(k, .5, 3), 60 + deg41(k)), a + .30 + .3927 * k, .05, .2 * (-1) ** k) for k in range(4)]
# ---- the sign ----
a, b = at['s_sign']; [X.add(chirps(5 + i, 3500 + 260 * i, 5), a + .05 + .8 * i, .045, (-.6, .6, -.2, .4)[i]) for i in range(4)]; m = Mix(3.6); [m.add(whistle(m2(k + 12), .24 * l, k), .02 + .245 * t_, .5) for t_, k, l in ((0, 67, 1), (1, 72, 1), (2, 76, 2), (4, 74, 1), (5, 71, 1), (6, 74, 2), (8, 72, 3))]; [m.add(uke(m2(k), .7, i), .02 + .245 * (2 * j + 1) + .012 * i, .34) for j in range(5) for i, k in enumerate(((60, 64, 67, 72), (60, 64, 67, 72), (59, 62, 67, 71), (59, 62, 67, 71), (60, 64, 67, 72))[j])]; song(m.b, a, b - .02, -30.0, fade=.08)
for w, f, g in ((3, 210, .10), (5, 150, .20), (7, 120, .20)): t = sign.at(w) + .04; X.add(knock(f, .2), t, g, 0); X.add(under(thump(f * .6), 600), t, g * .8, 0)
a, b = at['s_but']; q = sign.at(14) - .06; [M.add(clar(m2(k), .14), a + .10 + .20 * i, .055, .1) for i, k in enumerate((64, 65, 64, 62))]; X.add(pop(640), q + .06, .10, -.1); X.add(crackle(.9, 50), q + .10, .035, -.3); [M.add(harp(m2(k), 1.4, i), q + .10 + .045 * i, .07, -.3 + .2 * i) for i, k in enumerate((60, 64, 67, 72, 76))]
a, b = at['s_go']; q = sign.at(17) + .10; song(climb41(q - a, math.pi / 8 / 2, 4, 'pizz'), a, q - .01, -28, cut=True); steps41(a, b, 0, 8, .09); X.add(filt(buzz(), 1100), q + .05, .10, 0); X.add(at_pitch(unit(np.asarray(beep39 := honk(500, .13, 2))), 1.0), a + .34, .025, -.5) if False else None
# ---- one mitten ----
a, b = at['s_wind']; q = mitt.at(2) - .02; X.add(np.stack([filt(q_, 240, 'high') for q_ in gust41(1.55, 5, .36).T], 1), a - .06, .17, .1); X.add(flaps(6, .055, 900), q - .26, .05, .1); X.add(slide_whistle(520, 1900, .62), q + .05, .065, .3); chord([50, 57, 62, 63], a + .1, b - a - .1, -33, 21, .6, trem=9.0, att=.3, rel=.1); [M.add(harp(m2(k), 1.0, i), q + .02 + .07 * i, .05, .1 * i) for i, k in enumerate((74, 77, 81, 86, 89))]
a, b = at['s_hour']; song(climb41(b - a, math.pi / 10.5 / 2, 6, 'harp', 1.0), a, b, -27, cut=True); steps41(a, b, 0, 10.5, .11, .09); ticks41(a + .02, b - .04, 9)
a, b = at['s_hand']; qs = (mitt.at(10) - .02, mitt.at(10) + .22, mitt.at(12) - .04, mitt.at(12) + .18); [(X.add(woodblock(560 + 90 * (i % 2), .14), t, .13, .2), X.add(knock(300, .10), t, .06, .2)) for i, t in enumerate(qs)]; X.add(chatter(7, .085, 3), a + .06, .035, -.3); X.add(chatter(5, .085, 4), b - .46, .035, -.3)
# ---- people! ----
a, b = at['s_orange']; song(np.concatenate([np.zeros(1)]), a, a + .1, -40) if False else None; [M.add(harp(m2(k), 1.8, i), a + .62 + .12 * i, .06, -.2 + .1 * i) for i, k in enumerate((60, 64, 67, 71, 74))]; chord([48, 55, 64, 71, 74], tent.at(4), b - tent.at(4), -30.5, 5, .9, att=.25, rel=.05)
a, b = at['s_people']; [M.add(uke(m2(k), .6, i), a + .03 + .012 * i, .12, .1) for i, k in enumerate((60, 64, 67, 72, 76))]; [M.add(whistle(m2(k), .16, k), a + .05 + .13 * i, .08, .2) for i, k in enumerate((79, 84, 88))]; Mix.add(X, unit(herdcheer := np.asarray(spoken('ep41', 'yay', 'Yaaay!', 'am_puck', 1.1))), a + .06, .05) if False else None
a, b = at['s_run']; song(climb41(b - a, math.pi / 19 / 2 * 1.0, 0, 'marimba'), a, b, -25.5, cut=True); steps41(a, b, 0, 19, .11, .07); X.add(gust41(.9, 8, .5), a, .06, 0)
a, b = at['s_two']; q1, q2 = tent.at(10) + .06, tent.at(12) + .10
for q, g, p in ((q1, .30, -.5), (q2, .42, -.25)): X.add(boom(.8, 58), q - .02, g, p); X.add(snowstep41(int(q * 9), .10, 2.0), q - .01, g * .6, p); X.add(under(thump(90), 700), q - .01, g * .6, p)
X.add(boing(230, .45), q2 + .03, .08, .2)
a, b = at['s_small']; q = we(small, 2); X.add(cork(), a + .10, .05, .3); [M.add(tuba(m2(k), d_), q + .05 + t_, .20, -.1) for k, t_, d_ in ((46, 0, .16), (41, .19, .40))]; X.add(smear(.12, 3), q + .16, .06, .3)
# ---- why nobody can tell ----
a, b = at['s_sight']; q0, q1 = think.at(2) - .04, think.at(8) - .04; M.add(tuba(m2(36), .55), q0, .20, .4); X.add(boom(.6, 60), q0, .14, .4); X.add(filt(buzz(), 1000), think.at(5) + .06, .06, .3); M.add(glock(m2(96), .9), q1, .075, -.2); X.add(pop(980), q1, .07, -.2); X.add(ding(m2(84)), think.at(10) + .08, .07, 0); X.add(ding(m2(89)), think.at(10) + .17, .06, 0)
a, b = at['s_what']; chord([50, 57, 60, 65, 68], a + .10, b - a - .05, -31, 9, .8, att=.4, rel=.15); q = think.at(15); [M.add(clar(m2(k), d_), we(think, 15) + .03 + t_, .085, .2) for k, t_, d_ in ((65, 0, .13), (72, .14, .34))]
# ---- the right thing ----
a, b = at['s_trust']; [X.add(plip(700 + 200 * i), a + .43 + .09 * i, .06, 0) for i in range(2)]; X.add(heartbeat(1.7, 2, .85, 380), a + .15, .09, 0); q = stop.at(5) + .10; X.add(under(thump(75), 420), q + .13, .16, 0)
a, b = at['s_halt']; q = stop.at(9) + .02; X.add(whoosh(.20, False), q - .21, .07, .1); X.add(boom(.9, 66), q - .02, .34, .1); X.add(snowstep41(77, .05, 2.0), q - .01, .20, .1); X.add(clink(1900, 3), q, .06, .1); [M.add(harp(m2(k), 2.2, i), q + .02 + .018 * i, .10, -.3 + .1 * i) for i, k in enumerate((48, 55, 60, 64, 67, 72))]; X.add(ding(m2(84)), q + .14, .06, .2); X.add(ding(m2(91)), q + .23, .05, .2)
a, b = at['s_dig']; c = at['s_wait'][1]; song(climb41(c - a, .30, 0, 'harp', .8, True, 60), a + .02, c - .15, -29.5, fade=.8)      # for the first time it goes down, to rest
[X.add(shovel41(i + 1), a + .06 + .698 * i, .13, -.1) for i in range(2)]; [X.add(under(thump(110), 700), a + .10 + (.30, .58, .88)[i], .13, -.5) for i in range(3)]
a, b = at['s_wait']; ticks41(a + .15, b - .35, 18, .026); X.add(chatter(8, .08, 6), b - .85, .025, 0); X.add(ding(m2(84)), stop.at(19) + .02, .05, .3)
# ---- 2:14 AM ----
a, b = at['s_late']; X.add(breath_out(1.0), a + .30, .035, .1); chord([38, 45, 50], a, at['s_out'][0] - a + 1.6, -36, 31, .4, att=.6, rel=.5)
a, b = at['s_out']; q = dark.at(7) + .08; M.add(glass(m2(86), 1.0), a + .10, .030, .3); X.add(click(1700), q, .13, .3); X.add(np.asarray(reverse_swell(glass(m2(81), .9), .35))[:int(.35 * SR)], q - .34, .05, .3) if False else None
a = at['s_comes'][0] + .22; z = at['s_tie'][0] + .92; Y = lighttune(.60, 'glass', 2.0, g=1.0); n = int((z - a) * SR); Y = np.asarray(Y)[:n]; t = a + np.arange(len(Y)) / SR; c1, c2, c3 = at['s_big1'][0], at['s_big2'][0], at['s_tie'][0]; far = np.stack([filt(q_, 1700) for q_ in Y.T], 1); k = np.where(t < c1, 0.0, np.where(t < c2, .5, 1.0))[:, None]; g = np.where(t < c1, .30, np.where(t < c2, .62, 1.0))[:, None]; song((far * (1 - k) + Y * k) * g, a, z, -24.5, fade=.5)      # the same notes, nearer
steps_ = lambda a, b, g, seed: [(X.add(pfff41(.22, seed + i), t_, g, .15), X.add(ding(m2(93)), t_, g * .10, .15)) for i, t_ in enumerate(np.arange(a, b, .36))]
steps_(at['s_comes'][0] + .5, at['s_comes'][1], .018, 3); steps_(at['s_big1'][0] + .05, at['s_big1'][1], .045, 13)
a, b = at['s_big1']; chord([38, 50, 57, 62], a, at['s_tie'][1] - a, -31, 33, .8, trem=6.0, att=.8, rel=.5); a, b = at['s_big2']; X.add(gulps(1), a + .74, .10, 0); X.add(crushsn := snowstep41(9, .12), a + .36, .05, 0)
a, b = at['s_tie']; q = close.at(7) - .10; X.add(rub(.40, 900, 5200), a + .16, .06, .2); X.add(rub(.26, 900, 5200), q - .22, .06, .2); X.add(under(pop(420), 1500), q + .06, .10, .1); M.add(harp(m2(74), 1.8, 4), q + .06, .10, .1); M.add(harp(m2(81), 1.8, 5), q + .15, .10, .1)
a, b = at['s_back']; steps_(a + .04, a + 1.1, .030, 23); [M.add(glass(LIGHT[i][0] * 2, 2.0), a + .10 + .36 * j, .055 - .012 * j, .2) for j, i in enumerate((3, 4, 5))]; X.add(click(2000), a + 1.34, .08, .3); M.add(glass(m2(86), 1.0), a + 1.35, .035, .3)
# ---- the first sun ----
a, b = at['s_shadow']; q = sun.at(4); chord([48, 55, 60, 64, 67, 72], a, b - a + .3, -26.0, 41, 1.0, att=.35, rel=.5); [M.add(harp(m2(k), 1.8, i), a + .05 + .055 * i, .08, -.4 + .1 * i) for i, k in enumerate((60, 64, 67, 72, 76, 79, 84))]; [M.add(marimba(m2(k), .8, .4, 2), t_, g, p) for k, t_, g, p in ((76, we(sun, 5) + .04, .10, -.3), (79, we(sun, 5) + .16, .10, -.3), (64, we(sun, 5) + .34, .06, .4), (67, we(sun, 5) + .46, .06, .4))]      # hello. hello.
a, b = at['s_sink']; q = sun.at(9) - .05; song(sink41(b - q + 1.2, .13), q, b + .9, -28.0, fade=.4); K.bed(filt(polewind(TOT + .1, 9, .6)[:, 0], 240), {'s_sink': .20, 's_poke': .10}, ramp=(q, b + 1.0))
a, b = at['s_poke']; q = cloud.at(1) + .04; X.add(whoosh(.16), q - .16, .06, .2); X.add(pfff41(.60, 4), q - .01, .17, .2); X.add(gasp(.36, 2), we(cloud, 2) + .02, .05, 0); X.add(rustle41 := leaves(.2, 3), q + .1, .03, 0)
a, b = at['s_cloud']; X.add(gust41(b - a + .6, 12, .30), a, .22, .2); X.add(boom(1.6, 46), cloud.at(5) - .04, .24, .1); chord([36, 43, 48, 55, 60, 67], a + .05, b - a + .1, -27.0, 43, .9, att=.5, rel=.4); song(sink41(b - a, .5, 58, 5, (0, 7)), a, b - .1, -33, fade=.3)
a, b = at['s_eleven']; SC = [60 + deg41(i) for i in range(10)]
for i in range(10): t = a + .06 + .086 * (i + .55); M.add(marimba(m2(SC[i]), .7, .5, i), t, .13, -.3 + .06 * i); M.add(pizz(SC[i] - 12, .4, i), t, .08, -.3 + .06 * i); X.add(snowstep41(i + 30, .05), t, .05, 0)
t = a + 1.10; X.add(slide_whistle(1500, 260, .66), t, .085, .1); X.add(pfff41(.3, 8), t, .04, 0)
a, b = at['s_next']; chord([41, 48, 53, 57, 60, 65, 69], a, b - a + .2, -24.5, 51, 1.1, att=.10, rel=.6); [M.add(harp(m2(k), 2.0, i), a + .03 + .04 * i, .09, -.4 + .1 * i) for i, k in enumerate((53, 60, 65, 69, 72, 77, 81, 84))]; M.add(glass(m2(89), 2.4), a + .36, .07, .3); X.add(bassdrum(1.2, 1.3, 7), a + .02, .22, 0)
a, b = at['s_over']; song(lighttune(.42, 'glass', 2.0, g=1.0), a + .05, b + .2, -30.5, fade=.5); [X.add(barefoot(3 + i, 0), a + .20 + .150 * i, .030 * (1 - .05 * i), .1 + .02 * i) for i in range(13)]
# ---- on foot ----
a, b = at['s_foot']; q = end.at(14) - .02; t = we(end, 15); X.add(snowstep41(91, .06, 2.0), q + .44, .10, -.3); X.add(crumbs41(1.7, 18, 3), max(t + .06, q + .80), .16, .1); X.add(snowstep41(95, .05), q + 1.04, .10, -.3); [M.add(glass(LIGHT[i][0] * 2, 2.4), t + .30 + .42 * j, .055, .2) for j, i in enumerate((4, 5))]; z = TOT - .95; X.add(hushup := hush41(1.0, 9) * np.linspace(0, 1, int(1.0 * SR))[:, None] ** 1.5, TOT - 1.0, .10, 0); X.add(click(1500), z + .62, .12, .1); X.add(pop(620), z + .635, .12, .1); M.add(harp(m2(77), .8, 5), z + .635, .08, .1)
if __name__ == '__main__': K.dip(sun.at(15) - .04, we(sun, 15) + .16, .06); K.finish('ep41', {'title': 9.5, 'hook': 10, 'small': 12, 'end': 12, 'close': 11, 'mitt': 11.5, 'sun': 11.5}, ((title, 4, .4), (title, 5, .4), (mitt, 4, .3), (stop, 13, .5), (stop, 14, .5), (close, 0, .5)))
