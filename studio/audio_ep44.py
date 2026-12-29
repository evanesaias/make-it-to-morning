from sound_boots import *
from sound_greg import pitter
from sound_river import woodblock, plopp
from sound_white import gust41
from sound_tent import rustle
from sound_raft import rubbery, swell, bowed
from sound_ash import paper39
from sound_roof import yell43
from sound_sink import bigsplash
import ep44 as E
# The tune (boots44) is a lonely steel guitar until the boots come up: its first bar are the two pops. A steel guitar and nylon strings at night, pizzicato for everything he works out, a small whistling band in the sun, and it stops dead at "nobody". The engine of the boat goes away from us for ten seconds and comes back once. The light has its own six notes, one for each step on the water.
R0 = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = R0; GAIN['soft'] = 1.03; EFFECT['swimmer'] = lambda x: x + .40 * filt(x, 2600, 'high') - .25 * filt(x, 200); ROOM['swimmer'] = (.5, .10, 5200, .06); GAIN['swimmer'] = 1.08
K = Kit(E); X, M, B, at, L, song, chord = K.X, K.M, K.B, K.at, E.L, K.song, K.chord; TOT = K.TOT; clamp, lerp, ramp = E.clamp, E.lerp, E.ramp
hook, boat, title, kick, air, job, shark, light, sun, wake, area, burg, heli, swim, end = [L[k] for k, _, _ in E.PLAN]; we = lambda l, i: l.words[i][2]
def level(x, k): t = np.linspace(0, 1, len(x)); e = np.interp(t, [q[0] for q in k], [q[1] for q in k]); return x * (e[:, None] if x.ndim == 2 else e)
def loop(x): x = two(x); n = int(TOT * SR); f = int(.4 * SR); y = x[:-f].copy(); w = np.linspace(0, 1, f)[:, None]; y[:f] = y[:f] * w + x[-f:] * (1 - w); return y[np.arange(n) % len(y)]
NIGHT = ('s_fall', 's_map', 's_leave', 's_title', 's_toes', 's_two', 's_job', 's_live', 's_said', 's_fins', 's_walks', 's_water', 's_lace', 's_before'); UNDER = ('s_drag', 's_turn', 's_trap', 's_arm', 's_sharks', 's_shleave'); DAY = ('s_sun', 's_nobody', 's_pass', 's_think', 's_boots', 's_swim', 's_twelve')
# ---- the air ----
K.bed(loop(swell(16.0, 3)), {**{k: .125 for k in NIGHT}, 's_snap': .10, 's_map': .08, 's_said': .05, 's_vest': .03, **{k: .085 for k in DAY}, 's_nobody': .11, 's_area': .05, 's_head': .11, 's_look': .0, 's_handle': .03, 's_heli': .04})
K.bed(loop(lap44(14.0)), {**{k: .055 for k in ('s_leave', 's_toes', 's_two', 's_job', 's_live', 's_fins', 's_walks', 's_lace', 's_before', 's_sun', 's_think', 's_twelve', 's_swim')}, 's_turn': .05, 's_arm': .045, 's_boots': .05, 's_title': .05})
K.bed(under(loop(bubbling(9.0, 46, 200, 700, 5)), 1500), {'s_drag': .16, 's_turn': .02, 's_trap': .05, 's_arm': .02, 's_sharks': .07, 's_shleave': .07})
near_, far_ = unit(diesel44(TOT)), None; K.bed(near_, {'s_snap': .30}); K.bed(filt(near_, 420), {'s_auto': .30, 's_sleep': .26, 's_vest': .16, 's_wakes': .14, 's_handle': .15, 's_look': .06})
a0, b0 = at['s_fall'][0], at['s_leave'][1]; y = filt(near_, 900)[int(a0 * SR):int(b0 * SR)]; y = y * np.interp(np.linspace(0, 1, len(y)), (0, .3, 1), (.24, .13, .055)); f_ = filt(y, 300); w_ = np.linspace(0, 1, len(y)); B.b[int(a0 * SR):int(a0 * SR) + len(y)] += two((y * (1 - w_) + f_ * w_ * 1.2))
a, b = at['s_pass']; y = filt(unit(diesel44(b - a, 31, 7)), 1400) * np.interp(np.linspace(0, 1, int((b - a) * SR)), (0, .5, 1), (.05, .16, .08)); pn = np.linspace(-.7, .5, len(y)); B.b[int(a * SR):int(a * SR) + len(y)] += np.stack([y * (1 - pn) * .7, y * (1 + pn) * .7], 1)
out_ = unit(.35 * unit(rotor44(TOT)) + unit(rotor44(TOT, inside=True, seed=3))); K.bed(out_, {'s_heli': .84, 's_boots': .24, 's_swim': .20, 's_twelve': .09}); K.bed(unit(rotor44(TOT, inside=True)), {'s_fuel': .34, 's_spot': .34, 's_cabin': .30})
a, b = burg.t1 - .10, heli.t0 + .10; y = unit(rotor44(b - a + .25, seed=5)); y = y * np.interp(np.arange(len(y)) / SR, (0, .42, b - a - .02, b - a + .24), (0, 1, 1, 0)); X.add(y, a, .62, .1); a, b = we(heli, 0), heli.words[1][1]; y = unit(rotor44(b - a + .1, seed=6)); X.add(y * np.interp(np.arange(len(y)) / SR, (0, .07, b - a, b - a + .1), (0, 1, 1, 0)), a - .03, .40, 0)      # it flies into his thoughts about burgers
# ---- one plastic handle ----
q = E.SN; X.add(rubbery(.16, 210, 3), .0, .10, 0); X.add(creak(.15, 260, 420, 3), .01, .10, .1); X.add(snap44(), q - .002, .80, .05); X.add(unit(clap()), q, .16, .05); X.add(boom(.6, 70), q, .14, 0)
[X.add(knock(150 + 20 * i, .10), q + .05 + .10 * i, .13, -.1 - .1 * i) for i in range(4)]; [X.add(whoosh(.13), q + .42 + .15 * i, .055, (-.3, .2)[i % 2]) for i in range(6)]; M.add(strings([74, 77, 81], 1.25, 5, .7, trem=13.0, att=.05, rel=.05), q + .10, .075, 0); [X.add(tick(1500 + 160 * i), q + .44 + .15 * i, .05, .3) for i in range(6)]
X.add(whoosh(.5, False), q + 1.24, .15, -.4); M.add(clar(m2(69), .16), q + 1.26, .05, -.2); M.add(clar(m2(62), .30), q + 1.42, .05, -.4); X.add(gasp(.24, 3), q + 1.20, .06, -.2)
a, b = at['s_fall']; X.add(bigsplash(2.2), a + .05, .62, -.15); X.add(boom(1.2, 46), a + .05, .26, 0); M.add(two(strings([38, 45, 50, 53], b - a, 5, .5, att=.4, rel=.3)), a + .1, .10, 0); X.add(gasp(.42, 5), a + .62, .13, -.1); X.add(plopp(260), a + .50, .10, -.1)
# ---- forty miles ----
a, b = at['s_map']; z = at['s_vest'][1]; song(boots44(0, 16, (z - a) / 16.0, ('guitar',), comp=.8, bass_=.9, low=.30), a + .02, z, -28.5); [X.add(tick(900 + 24 * i), a + .06 + .045 * i, .035, 0) for i in range(12)]; X.add(pop(520), hook.at(11) + .62, .09, 0); [X.add(ping(660, 1.0), a + t, .045, .3) for t in (.05, 1.05)]
a, b = at['s_leave']; [X.add(whoosh(.14), a + .12 + .24 * i, .030, .1) for i in range(5)]
a, b = at['s_auto']; X.add(creak(1.1, 150, 210, 5), a + .05, .07, -.3); [X.add(beeper(.06, 1560), a + t, .035, .4) for t in (.10, .95)]; X.add(rub(.5, 500, 2400), a + .5, .02, 0); [X.add(tick(1200), a + t, .03, -.2) for t in (.35, .8, 1.2)]
a, b = at['s_sleep']; [X.add(snoring(.62, 3 + i), a + .08 + .72 * i, .20, -.4) for i in range(2)]
a, b = at['s_vest']; X.add(creak(.7, 260, 330, 6), a + .1, .05, .1); X.add(pop(700), a + .24, .08, .4); X.add(paper39(.2, 3), a + .22, .05, .4); [M.add(clar(m2(k), d_), we(boat, 17) + .03 + t_, .05, 0) for k, t_, d_ in ((65, 0, .13), (64, .14, .34))]
a, b = at['s_title']; M.add(bassdrum(1.2, 1.3, 3), a + .06, .30); chord([38, 50, 57, 62, 65, 69], a + .06, b - a - .05, -30.5, 11, .9, att=.03, rel=.4); [M.add(guitar(m2(k), 1.6, i), a + t_, .09, .15) for i, (k, t_) in enumerate(((62, .10), (69, .34), (62, .92), (74, 1.16)))]
# ---- what everybody says ----
a, b = at['s_every']; song(boots44(0, 6, (b - a) / 6.0, ('tuba', 'pizz'), comp=.8, compv='pizz', bass_=.9, clap_=.9, kick=.8), a, b, -28.5, cut=True); X.add(crowd(b - a), a, .055, 0); X.add(gull24(2, 41), a + .15, .05, -.4); X.add(pop(560), a + .42, .09, 0); [X.add(blip(300 + 40 * i, .08), a + .3 + .5 * i, .05, .4) for i in range(3)]
a, b = at['s_drag']; X.add(sweep(300, 90, b - a) * adsr(b - a, .05, .3), a, .06, 0); M.add(tuba(m2(38), .5), a + .02, .16, 0); M.add(tuba(m2(37), .5), a + .52, .14, 0); q = kick.at(10) + .22; X.add(woodblock(280, .16), q, .16, 0); X.add(buzz(), q, .07, 0)
a, b = at['s_toes']; q1, q2 = kick.at(14) - .10, kick.at(16) - .10
for q_, k0, k1, p in ((q1, 62, 69, -.4), (q2, 62, 74, .4)): X.add(cork(), q_, .36, p); X.add(plopp(300), q_ + .02, .13, p); M.add(pizz(k0, .5, 3), q_ - .10, .13, p); M.add(marimba(m2(k1), .7), q_ + .005, .15, p); M.add(pizz(k1, .6, 3), q_ + .005, .12, p)
chord([50, 57, 62], a, q1 - a - .06, -34, 21, .5, trem=6.0, att=.2, rel=.05)
# ---- a trick with air ----
a, b = at['s_turn']; z = at['s_two'][0] + .84; song(boots44(8, 20, (z - a) / 12.0, ('marimba', 'pizz'), comp=.9, compv='pizz', bass_=.9, shake_=.7), a + .02, z - .06, -29.0, cut=True); q = air.at(4) - .04; X.add(rubbery(.22, 260, 4), q, .10, .3); X.add(whoosh(.2), q, .06, .3); X.add(pour(.95), q + .16, .15, .3)
a, b = at['s_trap']; X.add(two(glug44(.7)), a + .02, .26, 0); X.add(rubbery(.3, 170, 6), a, .05, 0); M.add(glass(m2(81), 1.0), a + .32, .07, 0); X.add(pop(620), a + .30, .07, 0)
a, b = at['s_arm']; q = air.at(14) - .10; X.add(rubbery(.2, 240, 7), q - .22, .08, .3); X.add(cork(), q, .32, .3); X.add(plopp(280), q + .02, .10, .3)
a, b = at['s_two']; q = air.at(19) - .08; X.add(rubbery(.2, 230, 8), q - .22, .08, -.3); X.add(cork(), q, .34, -.3); X.add(plopp(320), q + .02, .11, -.3); chord([50, 57, 62, 66, 69, 74], q + .01, b - q - .05, -27.0, 31, 1.1, att=.02, rel=.5); [M.add(harp(m2(k), 1.4, i), q + .03 + .045 * i, .06, -.2 + .08 * i) for i, k in enumerate((62, 66, 69, 74, 78, 81))]; X.add(breath_out(.8), q + .30, .05, 0)
# ---- one job ----
a, b = at['s_job']; z = at['s_live'][1]; song(boots44(16, 24, (z - a) / 8.0, ('guitar',), major=True, comp=.7, bass_=.6, low=.45), a + .02, z, -29.5); q = job.at(4) - .06; X.add(paper39(.3, 4), q, .09, 0); [X.add(rub(.07, 1800, 6500), q + .20 + .085 * i, .03, .1) for i in range(9)]
a, b = at['s_live']; [M.add(glass(m2(k), 2.0), a + .10 + .17 * i, .035, -.5 + .14 * i) for i, k in enumerate((86, 81, 90, 78, 93, 88, 85, 81))]; X.add(chatter(8, .06, 5), a + .3, .04, 0)
a, b = at['s_said']; M.add(epiano(m2(50), 1.9), a + .03, .14, -.1); [M.add(epiano(m2(k), 1.8), a + .03 + .02 * i, .10, .1) for i, k in enumerate((62, 66, 69))]; X.add(paper39(.25, 7), a + .02, .08, 0); X.add(shutter(), a + .10, .05, .2)
# ---- visitors ----
a, b = at['s_fins']; [M.add(bowed(m2(k), b - a + .25), a, .075, p) for k, p in ((33, 0), (40, -.2))]; X.add(whoosh(.5), a + .05, .06, .5); X.add(whoosh(.5), a + .25, .08, -.5)
a, b = at['s_sharks']; [M.add(tuba(m2(k), .22), a + t, .13, p) for k, t, p in ((38, .08, -.3), (45, .40, .3), (38, .72, -.3), (44, 1.04, .3))]; q = shark.at(4) - .1; X.add(tick(900), q + .22, .08, -.4); X.add(boing(210, .28), q + .52, .05, .4); X.add(blip(420, .09), q + .30, .06, -.4)
a, b = at['s_shleave']; [(M.add(tuba(m2(k), d_), a + .14 + t, .13, p)) for k, t, d_, p in ((46, 0, .12, -.2), (41, .16, .34, .2))]; [X.add(under(whoosh(.42), 1400), a + t, .20, p) for t, p in ((.46, -.5), (.52, .5))]; X.add(breath_out(.6), a + .85, .06, 0)
# ---- the one with the light ----
a, b = at['s_walks']; z = at['s_before'][1]; chord([50, 57, 64], a, b - a + .5, -35, 41, .35, att=.5, rel=.5); lt = lighttune(.52, 'glass', 2.0); M.add(lt[:int(3.0 * SR)], a + .20, .15, .3)
a, b = at['s_water']; T_ = 1.05; ST = sorted({round(a + (n - i * .5) * T_, 3) for n in range(0, 3) for i in (0, 1) if a - .02 <= a + (n - i * .5) * T_ < b}); [(X.add(steplight44(i + 3), t, .12, (.1, -.1)[i % 2]), X.add(plopp(240 + 30 * i), t, .045, 0)) for i, t in enumerate(ST)]; chord([50, 57, 62, 66], a, b - a, -36, 43, .4, att=.2, rel=.2)
a, b = at['s_lace']; q = light.at(12) - .04; X.add(rub(.22, 900, 5200), q, .085, .3); X.add(rub(.16, 900, 5200), q + .28, .085, .3); X.add(rubbery(.10, 520, 3), q + .46, .06, .3); [M.add(glass(LIGHT[i][0] * 2, 2.2), q + .52 + d_ * .22, .085, .25) for i, d_ in ((0, 0), (1, 1), (2, 2))]
a, b = at['s_before']; chord([50, 57, 62, 66, 69], a + .35, b - a - .30, -33, 45, .5, att=.9, rel=.12); [M.add(glass(LIGHT[i][0] * 2, 2.4), a + .50 + .34 * (i - 3), .06, .3) for i in (3, 4, 5)]
# ---- morning, and nobody knows ----
a, b = at['s_sun']; bt = (b - a) / 5.0; song(boots44(0, 8, bt, ('whistle', 'glock', 'guitar'), True, comp=1.0, bass_=1.0, shake_=1.0, kick=1.0, clap_=1.0, low=.8), a, b + .01, -24.0, cut=True); M.add(cymbals(2.0, 2), a, .10, 0); [M.add(harp(m2(k), 1.8, i), a + .03 * i, .06, -.4 + .1 * i) for i, k in enumerate((50, 57, 62, 66, 69, 74, 78, 81))]
a, b = at['s_nobody']; M.add(strings([86], b - a - .1, 3, .3, att=.5, rel=.4), a + .15, .030, 0); X.add(gust41(b - a, 8, .5), a + .1, .10, .2); X.add(gull24(3, 41), a + 1.42, .055, .4)
# ---- the handle again ----
a, b = at['s_wakes']; z = at['s_look'][1]; q = wake.at(4); [X.add(snoring(.5, 9), a + .05, .07, -.4)]; X.add(rustle(.35, 5), q - .05, .09, -.3); X.add(gasp(.24, 6), q + .06, .06, -.3); [X.add(beeper(.06, 1980), a + .10 + .16 * i, .045, .1) for i in range(3)]; song(boots44(0, 14, (z - q - .3) / 14.0, ('pizz',), comp=.6, compv='pizz', bass_=1.0), q + .30, z, -29.0, cut=True); X.add(pop(980), q + .5, .06, -.2)
a, b = at['s_handle']; q = wake.at(10) - .05; [X.add(knock(130 + 14 * i, .10), a + .05 + .16 * i, .08, -.4 + .1 * i) for i in range(3)]; X.add(twang(620, .5), q, .14, -.5); X.add(click(2200), q, .14, -.5); M.add(epiano(m2(69), 1.2), q, .10, -.2); M.add(epiano(m2(74), 1.2), q + .02, .10, .2)
a, b = at['s_look']; q = wake.at(15) - .05; X.add(rub(.42, 1400, 5200), q, .10, 0); X.add(paper39(.25, 9), a + .02, .06, 0); [X.add(tick(1700), a + t, .06, 0) for t in (.12, .30, .46)]
# ---- one head ----
a, b = at['s_area']; chord([38, 45, 50, 53], a, b - a + .1, -31, 61, .5, trem=9.0, att=.1, rel=.1); [X.add(tick(1300 - 300 * (i % 2)), a + .06 + .24 * i, .05, (-.3, .3)[i % 2]) for i in range(8)]; X.add(filt(unit(motor(b - a, 41, 41, .4)), [200, 1500], 'band'), a, .035, .4); X.add(pop(600), area.at(1) + .02, .06, 0)
a, b = at['s_head']; [M.add(glass(m2(k), 1.6), a + t, .032, p) for k, t, p in ((93, .08, -.6), (88, .30, .5), (97, .55, .2), (90, .80, -.4), (95, 1.04, .6), (86, 1.30, -.2), (92, 1.50, .3))]; X.add(pop(760), a + .44, .06, 0); M.add(pizz(50, .6, 3), a + .02, .12, 0)
# ---- BACK SOON ----
a, b = at['s_pass']; hey = np.asarray(yell43('ep44', 'hey', 'Hello!', d=.55, f0=235, wet=.10)); X.add(hey, a + .30, .10, -.4); X.add(at_pitch(hey, 1.06), a + 1.05, .10, -.4); song(boots44(0, 5, (b - a) / 5.0, ('tuba',), comp=.7, compv='pizz', bass_=.0), a, b, -31.0, cut=True); [X.add(whoosh(.12), a + .1 + .26 * i, .03, -.4) for i in range(7)]
a, b = at['s_think']; X.add(tummy(.7, 82), we(burg, 9) + .02, .11, 0); X.add(pop(420), a + .32, .06, .1); [M.add(harp(m2(k), 1.6, i), a + .60 + .06 * i, .05, -.3 + .1 * i) for i, k in enumerate((62, 66, 69, 73, 74, 78, 81))]
a, b = at['s_burger']; q = burg.at(15) - .06; X.add(creak(.2, 420, 560, 4), q - .16, .05, -.4); [M.add(ooh(k, b - q - .05, i + 2), q + .02 + .02 * i, .10, p) for i, (k, p) in enumerate(((62, -.5), (66, .5), (69, -.2), (74, .3), (78, 0)))]; chord([38, 50, 57, 62, 66, 69], q + .02, b - q, -27.5, 71, 1.0, att=.08, rel=.2); X.add(sizzle(b - q - .1), q + .08, .085, 0); X.add(ding(m2(86)), q + .02, .08, 0); [X.add(pop(500 + 120 * i), q + .10 + .05 * i, .05, (-.4, .4, 0)[i]) for i in range(3)]
# ---- three in the afternoon ----
a, b = at['s_heli']; z = at['s_boots'][0]; n_ = 0
for k_ in np.arange(a + .04, z - .05, .235): n_ += 1; M.add(pizz((50, 57, 62, 57)[n_ % 4] + (0 if k_ < at['s_spot'][0] else 1), .35, 3), k_, .085, (-.2, .2)[n_ % 2])
chord([38, 45, 53], a, z - a, -33, 81, .5, trem=8.0, att=.4, rel=.1)
a, b = at['s_fuel']; [X.add(beeper(.09, 1720), a + .02 + .4 * i, .075, 0) for i in range(4)]; X.add(tick(900), heli.at(6), .06, 0)
a, b = at['s_spot']; q = heli.at(9); X.add(whoosh(.35), q - .02, .08, 0); M.add(strings([62, 66, 69, 74], z - q, 9, 1.0, trem=0, att=z - q - .1, rel=.02), q, .12, 0)
a, b = at['s_boots']; song(boots44(0, 8, .335, ('whistle', 'glock', 'guitar'), True, comp=1.0, bass_=1.0, shake_=1.0, kick=1.0, clap_=1.0, low=.8), a, b, -25.0, fade=.10); M.add(cymbals(2.0, 2), a, .09, 0); X.add(unit(hey), a + 1.32, .10, 0); [X.add(whoosh(.13), a + .05 + .24 * i, .035, (-.4, .4)[i % 2]) for i in range(7)]
a, b = at['s_swim']; X.add(bigsplash(2.2), a + .01, .30, -.3); chord([50, 57, 62], a + .3, b - a - .2, -35, 91, .4, att=.3, rel=.2); X.add(drip(900), we(swim, 7) + .10, .05, -.3)
a, b = at['s_twelve']; q = we(end, 9) + .10; X.add(tick(1500), end.at(2), .03, 0); [(X.add(cork(), q + t, .20, p), M.add(pizz(k0, .4, 3), q + t - .09, .12, p), M.add(marimba(m2(k1), .7), q + t, .15, p), M.add(pizz(k1, .6, 3), q + t, .11, p)) for t, k0, k1, p in ((.10, 62, 69, -.3), (.42, 62, 74, .3))]
a, b = at['s_cabin']; q = b - .40; X.add(clunk(620, .15), a + .14, .10, -.5); X.add(click(1800), a + .13, .12, -.5); song(boots44(4, 8, .34, ('whistle', 'guitar'), True, comp=1.0, bass_=1.0, shake_=.8), a + .55, q - .02, -28.0, cut=True); X.add(pop(620), TOT - .97, .09, 0); X.add(creak(.14, 700, 1150, 5), q, .22, .4); X.add(at_pitch(snap44(), 1.5)[:int(.05 * SR)], q + .02, .14, .4); X.add(tick(2600), q + .20, .06, .4)
if __name__ == '__main__': K.finish('ep44', {'title': 9.5, 'hook': 11, 'swim': 12.5, 'end': 12, 'burg': 11.5}, ((title, 4, .4), (title, 5, .4), (burg, 15, .5)))
