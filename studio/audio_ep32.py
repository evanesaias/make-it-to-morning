from sound_fjord import *
import ep32 as E
# The film is a clock: from the first second something is on its way, and one hears it as short low strings. At 5:06 the strings come home, in major, with birds, because he has made it to morning. That chord is cut off at 5:26.
# Then the short strings are back, faster and lower the smaller the wave gets, and they turn into a train. When the water stops, everything stops. The last tune is the grumpy one from his back, now for everybody ("You love that root").
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); L = E.L; hook, true, title, spot, root, light, sun, fall, miles, roar, water, made, stay, radio, end, love = [L[k] for k, _, _ in E.PLAN]
ROOM['soft'] = ROOM['narrator']; EFFECT['soft'] = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; S0 = lambda k: at[k][0]; S1 = lambda k: at[k][1]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def level(x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(x, t0, t1, db=-30.0, fade=.25, cut=False, rise=0.0):
    """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
    m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w
    if rise: q = np.linspace(rise, 1, len(y)); y = y * (q[:, None] if y.ndim == 2 else q)
    Mix.add(M, y, t0, level(y, db, t1 - t0))
def chord(ch, t0, d, db=-30.0, seed=1, bright=.9, **k):
    """Strings that hold these notes for d seconds, db loud in the finished mix."""
    y = strings(ch, d, seed, bright, **k); Mix.add(M, y, t0, level(y, db, d))
def curve(keys): return np.interp(np.arange(n) / SR, [k[0] for k in keys], [k[1] for k in keys])[:, None]
def fit(x): x = np.asarray(x)[:n]; return np.pad(x, ((0, n - len(x)), (0, 0))) if x.ndim == 2 else np.pad(x, (0, n - len(x)))
def cut(x, d, r=.03): x = np.asarray(x, np.float64)[:int(d * SR)].copy(); f = min(len(x), int(r * SR)); w = np.linspace(1, 0, f); x[-f:] *= w[:, None] if x.ndim == 2 else w; return x
# ---- rain on the tent, the sea on the beach ----
RA, RT = rainfall(TOT + .1)[:n], rain_in(TOT + .1)[:n]
B.b += RA * curve([(0, 0), (S0('s_title') - .02, 0), (S0('s_title') + .2, .55), (S0('s_twotents'), .25), (S0('s_rootback') - .01, .30), (S0('s_rootback'), 0), (S0('s_comes') - .01, 0), (S0('s_comes'), .62), (S0('s_inside') - .01, .62), (S0('s_inside'), 0), (S0('s_sunrise') - .01, 0), (S0('s_sunrise'), .45), (S0('s_sunrise') + 1.0, .10), (S0('s_526'), .30), (S0('s_falls'), .2), (S0('s_runup'), 0), (S0('s_goup'), 0), (S0('s_gone'), .3), (S0('s_trees'), .15), (S0('s_stops'), .06), (S0('s_inches'), 0), (S0('s_madelight') - .01, 0), (S0('s_madelight'), .4), (S1('s_madelight'), 0), (S0('s_stay'), .12), (S1('s_stay'), 0), (TOT, 0)]) * .24
B.b += RT * curve([(0, 0), (S0('s_bed') - .01, 0), (S0('s_bed'), 0), (S0('s_rootback') - .01, 0), (S0('s_rootback'), .55), (S1('s_rootback') - .01, .55), (S1('s_rootback'), 0), (S0('s_inside') - .01, 0), (S0('s_inside'), .75), (S1('s_inside') - .02, .75), (S1('s_inside'), 0), (S0('s_wakes') - .01, 0), (S0('s_wakes'), .5), (S1('s_wakes'), .2), (S1('s_wakes') + .02, 0), (TOT, 0)]) * .24
LS = fit(lakeshore(TOT + .5)); B.b += norm(LS) * curve([(0, .55), (S0('s_bed') - .01, .5), (S0('s_bed'), .12), (S0('s_true'), .10), (S0('s_nobody'), .5), (S0('s_title'), .5), (S0('s_twotents'), .5), (S0('s_rootback'), .16), (S0('s_comes'), .6), (S0('s_inside'), .2), (S0('s_sunrise'), .5), (S0('s_falls'), .5), (S0('s_falls') + .3, 0), (S0('s_stops') + .5, 0), (S0('s_stops') + 1.0, .16), (S0('s_inches'), .34), (S0('s_madelight'), .3), (S0('s_where'), .42), (S0('s_stay'), .5), (S0('s_intree'), .45), (S0('s_yacht'), .5), (S0('s_ships'), .55), (S0('s_byinches'), .3), (S0('s_love'), .06), (TOT, .25)]) * .20
r_ = np.random.default_rng(3); rm = np.stack([filt(r_.normal(0, 1, n), [90, 620], 'band') for _ in (0, 1)], 1); B.b += rm / rm.std() * .0030
# ---- nine hours before ----
DM = (38, 45, 41, 45); a, b = at['s_future']; e = .25; song(cellos(0, int((S0('s_bed') - .06) / e) + 1, e, DM), .06, S0('s_bed') - .02, -30.5, cut=True)
Mix.add(M, lighttune(.5, 'glass', 2.0, g=1.0, notes=((587.33 / 2, .5),))[:SR * 2] * 0, 0, 0); X.add(cut(plunge32(2.2, 7), 1.5, .5), a + .02, .13); X.add(whoosh(.7), a + .02, .08, -.3)
q1, q2 = hook.at(4) - .05, hook.at(6) - .05; X.add(slide_whistle(620, 180, .55), q1 + .05, .030, .4); X.add(under(whoosh(.55), 1400), q1, .14, .4); X.add(cut(plunge32(1.6, 5), 1.1, .5), q2 + .02, .16); [M.add(harp(hz32(m), 1.2, i), q2 + .05 + .055 * i, .10 + .012 * i, -.4 + .12 * i) for i, m in enumerate((50, 53, 57, 62, 65, 69, 74))]
a, b = at['s_empire']; q = hook.at(15) - .10; d_ = q - a - .06; [X.add(tick(1500 + 45 * i), a + .12 + (d_ - .1) * i / 16, .035, .2 * (-1) ** i) for i in range(17)]; g_ = sweep(110, 440, d_, 1.1) * adsr(d_, .1, .03); X.add(filt(g_, 900), a + .08, .045); chord([50, 57, 62, 65], q + .02, b - q - .12, -29, 3, 1.0, att=.03); X.add(cut(bassdrum(1.0, 1.0), .6, .2), q + .02, .26); X.add(ding(1174.7), q + .50, .07, .4)
a, b = at['s_bed']; q = hook.t1 + .18; X.add(rustle(.35, 11), a + .16, .06, -.3); X.add(small_yawn(.9), a + .05, .035, -.1) if False else None; X.add(click(1400), q + .04, .26, .3); X.add(click(900), q + .07, .16, .3); song(snoretrio(b - a, 5), a, b, -44.0, cut=True)
# ---- a true story ----
a, b = at['s_true']; song(cellos(0, 12, e, DM, hard=.8), a + .02, b, -32.0, cut=True); X.add(rustle(.4, 21, 1200, 6200, 300), a, .10); X.add(scribble(.22), a + .06, .07, .5); X.add(brush(.60, 9.0), a + .66, .030, .1); X.add(pop(560), a + 1.90, .13, -.4) if a + 1.9 < b else None; X.add(stamp_(), true.at(3) - .03, .46, -.3)
a, b = at['s_nobody']; X.add(pebbles(5, 2), a + .42, .11, .5); [X.add(cavedrip(900 + 160 * i, .25, .8), a + 1.02 + .13 * i, .055, .5) for i in range(3)]; M.add(pizz(50, .7), a + .02, .34); M.add(pizz(57, .7, 2), a + .27, .24); M.add(norm(bassoon(hz32(53), .16)), a + 1.06, .16, -.2); M.add(norm(bassoon(hz32(52), .22)), a + 1.28, .16, -.2)
a, b = at['s_title']; X.add(boom(1.8, 40), a + .02, .42); X.add(whoosh(.22), a - .14, .10); chord([38, 50, 53, 57], a + .03, 1.4, -30, 7, .6, att=.04); X.add(click(1200), a + .34, .12); song(snoretrio(1.2, 7), a + .45, b, -42.0)
# ---- where is the tent? ----
a, b = at['s_twotents']; song(tenttune(0, 32, .19, comp=.5)[:int(8 * SR)], a + .04, S1('s_roots') - .02, -31.0, fade=.1); [X.add(pop(480 + 140 * i), spot.at(3) - .03 + .14 * i, .15, (-.4, .4)[i]) for i in (0, 1)]
a, b = at['s_beach']; X.add(cork(), a + .08, .14, -.4); X.add(flick(300), a + .12, .06, .1); X.add(cut(pebblestep(3), .4), spot.at(13) - .02, .05); X.add(gull24(2), a + .9, .018, .5)
a, b = at['s_roots']; X.add(cork(), a + .08, .14, -.4); X.add(leaves(.5), a + .1, .045, .3); [X.add(twang(150 + 40 * i, .4), spot.at(21) - .02 + .06 * i, .085, -.2 + .2 * i) for i in range(3)]
a, b = at['s_timer']; [X.add(tick(1500 if i % 2 == 0 else 1900), a + .02 + (b - a) / 6 * i, .13, .1 * (-1) ** i) for i in range(6)]; [M.add(pizz(m, .4, i), a + .02 + (b - a) / 6 * i, .30) for i, m in enumerate((45, 45, 46, 46, 47, 49))]
a, b = at['s_woods']; M.add(harp(hz32(62), 1.3), a + .05, .16); M.add(harp(hz32(66), 1.3, 2), a + .11, .16); M.add(harp(hz32(69), 1.3, 3), a + .17, .16); X.add(buzz(), a + .14, .11, -.4); X.add(cork(), a + .05, .10, .4)
a, b = at['s_rootback']; X.add(rustle(.5, 31), a + .35, .08, -.1); X.add(rubbery(.4, 190), a + .5, .035); X.add(small_yawn(.6) if False else twang(98, .6), root.at(4) - .02, .15, .1); q = root.at(8); [M.add(norm(bassoon(hz32(m - 12), max(.10, (we(root, i) - root.at(i)) * .85))), root.at(i) + .015, .26, -.15) for i, m in zip((8, 9, 10, 11), (57, 65, 64, 62))]; [M.add(pizz(m, .5, i), root.at(i) + .015, .26) for i, m in zip((8, 9, 10, 11), (33, 41, 40, 38))]; [X.add(logknock(i), q + .16 + .26 * i + .06, .20 - .02 * i, -.2) for i in range(3)]
# ---- the light ----
a, b = at['s_comes']; ld = L['light']; chord([38, 45, 50], a + .1, S1('s_ties') - a, -37, 11, .25, att=.6, rel=.8); T_ = [a + .02 + .357 * 2 * i for i in range(4)]; [X.add(pebblestep(i + 1), t_, .115 + .012 * i, -.6 + .22 * i) for i, t_ in enumerate(T_) if t_ < b - .05]
y = lighttune(.62, 'glass', 2.0, g=1.0); song(y, light.at(2) + .02, S1('s_inside') - .2, -30.5, fade=1.2)
a, b = at['s_ties']; X.add(rustle(.45, 41, 1600, 5200, 260), a + .25, .07, -.2); X.add(leaves(.3), a + .5, .05, -.1); q = light.at(12); X.add(rub(.16, 500, 3000), q - .05, .08, -.2); X.add(cork(), q + .02, .06, -.2)
a, b = at['s_inside']; song(snoretrio(b - a, 9), a + .05, b, -37.0, fade=.1); [X.add(under(pebblestep(i + 7), 700), light.at(17) + .05 + .42 * i, .085 - .018 * i, .1 + .25 * i) for i in range(4)]
# ---- morning, and it is not over ----
a, b = at['s_sunrise']; [chord(ch, t_, l, g, 20 + i, 1.0, att=(.7 if i == 0 else .06), rel=(.12 if i < 2 else .25)) for i, (ch, t_, l, g) in enumerate((((45, 57, 61, 64, 69), a + .05, sun.at(2) - a - .10, -32), ((43, 55, 59, 62, 67, 71), sun.at(2) + .02, sun.at(4) - sun.at(2) - .04, -29.5), ((45, 57, 61, 64, 69, 73), sun.at(4) + .02, sun.at(6) - sun.at(4) - .04, -29.5), ((38, 50, 57, 62, 66, 74, 78), sun.at(6) + .02, b - sun.at(6) - .14, -25.5)))]
[M.add(norm(glock(hz32(m), 1.1)), sun.at(6) + .06 + .075 * i, .060 + .004 * i, -.4 + .12 * i) for i, m in enumerate((74, 78, 81, 86, 90, 93))]; [X.add(chirps(sd, f), a + t_, g, p) for sd, f, t_, p, g in ((3, 3300, .9, .5, .05), (7, 3900, 1.5, -.6, .045), (4, 3000, 2.5, -.2, .06), (8, 4200, 2.8, .6, .05), (5, 3500, 3.2, -.5, .05)) if a + t_ + .5 < b]
a, b = at['s_526']; [X.add(snoring(.55, 4, 98.0), a + .05, .10, -.4)]; X.add(rockcrack(.8, 3), a + .38, .26, .5); X.add(pebbles(6, 9), a + .34, .12, .5); X.add(rockcrack(1.0, 5), a + .78, .20, .4)
a, b = at['s_falls']; q = fall.at(2) - .04; Mix.add(X, rockfall(fall.t1 - a + .35), a + .02, .46); X.add(rockcrack(1.3, 8), a + .02, .30, .3); Mix.add(X, plunge32(3.2, 4), fall.t1 + .03, .80)
a, b = at['s_runup']; k0, k1 = a, a + 1.12; [X.add(tick(1300 + 60 * i), a + .02 + 1.05 * (1 - (1 - i / 18) ** .5), .050, .2 * (-1) ** i) for i in range(18)]; Mix.add(X, flood(b - a + .5, 6), a, .40); chord([38, 41, 45, 50, 53, 57], a, b - a - .05, -27.0, 31, 1.0, trem=.7, att=.8, rel=.05); X.add(ding(1174.7), k1, .16, -.3); X.add(ding(1760.0), k1 + .06, .11, -.2); X.add(cymbals(1.4, 3, .5), k1 - .03, .10)
# ---- thirty-four miles ----
a, b = at['s_chart']; e2 = .165; T0, T1 = a + .02, S0('s_wakes') - .04; N_ = int((T1 - T0) / e2) + 1; song(cellos(0, N_, e2, (38, 38, 45, 38, 41, 38, 45, 38)), T0, T1, -29.5, cut=True); X.add(rustle(.3, 51, 1200, 6200, 300), a, .08)
Mix.add(B, flood(T1 - T0, 8) * np.linspace(.45, .9, int((T1 - T0) * SR))[:, None], T0, .050); [Mix.add(X, blow(.6, 3 + i), t_, g) for i, (t_, g) in enumerate(((miles.at(11) - .05, .15), (miles.at(13) - .05, .17)))]; [X.add(bassdrum(1.1, .9, 2), t_, .24) for t_ in (miles.at(11) - .05, miles.at(13) - .05)]
[M.add(norm(wind([(0, .55, m, 1)], 1.0, 'bone', .10, i)), t_, .12, p) for i, (m, t_, p) in enumerate(((50, miles.at(11) + .02, -.3), (45, miles.at(11) + .02, .3), (38, miles.at(13) + .02, -.3), (45, miles.at(13) + .02, .3)))]; a, b = at['s_shrink']; g_ = sweep(520, 130, miles.at(11) - a - .1, .7) * adsr(miles.at(11) - a - .1, .05, .1); X.add(filt(g_, 1200), a + .05, .040, .2); X.add(snoring(.5, 6, 98.0), miles.at(13) + .42, .07, .6)
# ---- a train ----
a, b = at['s_wakes']; TR = ftrain25(roar.at(8) - .09 - a); r1 = np.linspace(.10, 1, len(TR)) ** 1.6; Mix.add(X, np.stack([TR, np.roll(TR, 300)], 1) * r1[:, None], a, .40); X.add(gasp(.30, 5, .12), a + .30, .10, -.2); X.add(rattle_ := np.concatenate([clink(2300 + 200 * i, i)[:int(.07 * SR)] if clink(2300, 1).ndim == 1 else clink(2300 + 200 * i, i)[:int(.07 * SR), 0] for i in range(12)]), a + .45, .055, .5)
a, b = at['s_train']; X.add(cut(trainhorn(.62, wet=.35), .85, .2), roar.at(7) + .30, .16, .3) if roar.at(7) + .34 < roar.at(8) - .3 else X.add(cut(trainhorn(.40, wet=.3), .55, .15), a + .10, .13, -.3); [X.add(poof(.35), a + .18 + .35 * i, .05, -.3 + .15 * i) for i in range(5)]
a, b = at['s_goup']; [X.add(cut(leaves(.18, 249 + i), .18), a + .03 + .115 * i, .075, .1 * (-1) ** i) for i in range(8)]; [M.add(harp(hz32(m), 1.0, i), a + .02 + .115 * i, .12 + .012 * i, -.3 + .08 * i) for i, m in enumerate((57, 59, 61, 62, 64, 65, 67, 69))]; X.add(panting(.8, 6.0, 5), a + .1, .05, .2)
# ---- the water ----
a = S0('s_gone'); ST = water.at(17) - .05; Mix.add(X, flood(ST - a + .06, 4) * np.linspace(.75, 1.0, int((ST - a + .06) * SR))[:, None], a - .02, .30); STEP = (50, 52, 53, 55, 57, 58, 60, 61, 62, 64); d_ = (ST - a - .3) / len(STEP)
for i, m in enumerate(STEP): chord([m - 12, m], a + .10 + d_ * i, d_ * .92, -33.5 + .75 * i, 40 + i, .9, trem=.55, att=.03, rel=.05)
[X.add(logknock(i), t_, g, p) for i, (t_, g, p) in enumerate(((a + .55, .20, -.5), (a + 1.32, .22, .1), (a + 1.75, .18, -.3), (a + 2.6, .24, .2), (a + 3.4, .24, -.1), (a + 4.0, .22, .3)))]; X.add(rubbery(.35, 260), water.at(5), .05, -.3); X.add(woodcreak(.8), water.at(12), .06, .3)
X.add(cavedrip(1190.0, .5, 2.0), ST + .42, .16, -.2); X.add(cavedrip(900.0, .5, 1.6), ST + .98, .08, .3)
a, b = at['s_inches']; M.add(harp(hz32(81), 1.8), a + .16, .16, .1); M.add(harp(hz32(86), 1.8, 2), a + .24, .12, .2); X.add(cork(), a + .13, .10, 0); X.add(cavedrip(1050.0, .4, 1.6), a + 1.2, .07, -.4)
# ---- what is true ----
a, b = at['s_madelight']; q = made.at(1); M.add(glass(587.33, 1.6), a + .03, .12, .2); X.add(power_down(.4, 210), q + .02, .05); X.add(clap(), q + .20, .16, .4); X.add(cork(), q + .20, .14, .4)
a, b = at['s_maderoot']; q = made.at(7) - .05; X.add(slide_whistle(300, 170, .22), q - .02, .030); X.add(clap(), we(made, 7) + .02, .16, .3); X.add(cork(), we(made, 7) + .02, .14, .3)
a, b = at['s_where']; chord([38, 45], a, b - a - .1, -35.5, 51, .2, att=.8, rel=.6); y = lighttune(.46, 'glass', 2.0, g=1.0, notes=LIGHT[:3]); song(y, made.at(15) + .10, b + .2, -28.0, fade=.8)
# ---- what is left ----
a, b = at['s_stay']; X.add(woodcreak(.7, 120, 260, 8), a + .1, .08); M.add(pizz(50, .5), a + .03, .28); M.add(pizz(57, .5, 2), a + .30, .20); M.add(pizz(53, .5, 3), a + .57, .24); M.add(pizz(57, .5, 4), a + .84, .20)
a, b = at['s_bigger']; q = stay.at(5) - .05; X.add(cut(norm(hullhit(.7, 4)), 1.0, .3), a + .02, .12, -.5); [M.add(norm(wind([(0, .9, m, 1)], 1.4, 'bone', .10, 7 + i)), stay.at(9) + .02, .13, p) for i, (m, p) in enumerate(((38, -.3), (41, .3), (45, 0)))]; X.add(under(whoosh(.8), 1200), q, .14, .4)
a, b = at['s_intree']; song(tenttune(0, 32, .17, major=True, comp=.6), a + .03, radio.at(13) - .08, -30.0, cut=True); X.add(chirps(5, 3500), a + .5, .045, -.5); X.add(woodcreak(.5, 150, 230, 4), a + .2, .05, .3); q = radio.at(8); X.add(static(.35, 160), q + .02, .075, .1); X.add(beeper(.08, 1900), q + .30, .06, .1); X.add(cut(maelstrom(1.6), 1.6, .4), a + .1, .035, -.7)
a, b = at['s_yacht']; song(bossa(0, 32, .16), a + .02, b, -28.0, cut=True); X.add(cork(), a + .10, .16, -.4); X.add(clink(2700, 3), a + .55, .09, -.4); X.add(clink(3100, 5), a + .62, .07, -.2)
a, b = at['s_ships']; Mix.add(X, norm(shiphorn(.62, 77.8, .35)), a + .03, .20); X.add(gull24(3), a + 1.4, .035, -.6); [chord(ch, t_, l, -29.5, 60 + i, .8, att=.05, rel=.12) for i, (ch, t_, l) in enumerate((((43, 55, 59, 62, 67), a + .03, .95), ((45, 57, 61, 64, 69), a + 1.0, b - a - 1.1)))]
a, b = at['s_byinches']; M.add(pizz(50, .6), a + .03, .28); M.add(pizz(54, .6, 2), a + .33, .22); M.add(pizz(57, .6, 3), a + .63, .24); q = end.at(12); X.add(cork(), q - .04, .10); M.add(harp(hz32(81), 1.6), we(end, 12) + .02, .14, .1); X.add(chirps(3, 3300), a + .3, .035, .5)
a, b = at['s_love']; beat = .285; t0 = love.at(1) - beat + .02; y = roottune(beat, 'love'); song(y, t0, TOT - .25, -26.5, fade=.45); [X.add(pop(700 + 90 * i), love.at(3) + .16 * i + .12, .07, (-.4, .4, -.2, .2, 0)[i]) for i in range(5)]; X.add(cork(), TOT - .98, .09); X.add(click(1700), TOT - .40, .14)
for q in (X, M, B): q.b[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))[:, None]
clear_words(E, V, M, X, B, more={'hook': 10, 'true': 9.5, 'spot': 9.5, 'root': 9.5, 'light': 9.5, 'sun': 10, 'fall': 10, 'miles': 10, 'roar': 10, 'water': 10, 'made': 10, 'stay': 9.5, 'radio': 9.5, 'end': 9.5, 'love': 9.5}); shot_levels(E, V, M, X, B); mixdown(E, 'ep32', V, M, X, B)
