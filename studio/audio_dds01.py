from dd_sound import *
import dds01 as E
# The tune goes down stairs, like the picture: D minor, bassoon and plucked strings. When the canal runs backwards, the tune is played backwards.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, lake, und, drums, lights, lift, whirl, canal, who, report, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
TUNE = notes('A4:1 F4:.5 G4:.5 E4:1 D4:1 F4:1 D4:.5 E4:.5 Cs4:1 A3:1 D4:1 A3:.5 As3:.5 G3:1 E3:1 A3:1.5 -:.5 A3:1 -:1'); LOW = notes('D2:2 A1:2 As1:2 A1:2 G1:2 As1:2 A1:2 A1:1 Cs2:1')
bt = .27
def band(a, b, tune=TUNE, low=LOW, beat=bt, g=1.0, hi=1.0, lead=bassoon): seq(M, a, b, low, beat, lambda f, d: upright(f, .5), .30 * g); seq(M, a, b, tune, beat, lead, .115 * g * hi, -.25, .8); seq(M, a + beat, b, notes('-:0.0001 F4:2 E4:2 D4:2 E4:2') if 0 else notes('A4:2 G4:2 F4:2 E4:2 D4:2 D4:2 Cs4:2 E4:2'), beat, lambda f, d: pizz(f, .4), .10 * g, .35)
a = at('s_lift')[0]; band(.02, at('s_under')[0]); band(whirl.at(1) + .05, at('s_swallow')[0], beat=.225); band(at('s_plug')[0], at('s_door')[0]); band(at('s_report')[0], at('s_look')[0], beat=.33, g=.8, hi=.7)
band(at('s_canal')[0], canal.at(6), beat=.27); q = canal.at(8) + .02; band(q, at('s_pop')[1] - .05, TUNE[::-1], LOW[::-1], .27)
# ---- water: a bed that follows the lake ----
wet = by_shot(E, dict(s_drain=1.3, s_three=.35, s_deep=.3, s_rig=.55, s_gone=.7, s_drums=1.0, s_nostream=.55, s_whirl=1.5, s_swallow=1.8, s_land=1.5, s_canal=.7, s_pop=.8, s_look=.5, s_end=.2)); room = by_shot(E, dict(s_elec=1, s_drums=1, s_nostream=1, s_flick=1, s_out=1, s_four=1, s_drive=1))
for ch in (0, 1): w = white(TOT)[:n]; k = np.arange(n) / SR; B.b[:, ch] += wet * filt(w, [260, 2400], 'band') * (.7 + .3 * np.sin(2 * np.pi * .9 * k + ch)) * .045 + room * filt(w, [50, 260], 'band') * .05
# ---- the lake ----
X.add(cork() * 1.2, .05, .40); X.add(chain(.7, 3, 9), .12, .12, .2); X.add(slurp(1.5), .45, .30); X.add(maelstrom(2.4), .3, .16)
a, b = at('s_three'); X.add(paper(), a - .05, .16); X.add(shimmer((N['A5'], N['E5'], N['D5']), .10, .5), a + .1, .05); X.add(tap(210), we(hook, 11), .30)
a, b = at('s_map'); X.add(paper(.28), a, .22); X.add(tap(420), a + .33, .42, -.1); X.add(paper(.12), a + .34, .10)
a, b = at('s_deep'); X.add(bubbling(1.6, 12), a + .2, .11, -.2); X.add(toy_squeak(), lake.at(6) + .12, .05, -.5)
a, b = at('s_rig'); X.add(creak(1.5, 95, 60), lake.at(17) - .05, .26); X.add(deep_groan(1.4, 66, 40), lake.at(17), .20); X.add(clang() if 'clang' in globals() else clank(240, .8), lake.at(18) + .1, .14, .3)
a, b = at('s_gone'); X.add(splashing(1.2, 1.4), a + .02, .42); X.add(bubbling(.8, 9, 180, 500), a + .45, .20); X.add(plip(900), a + .56, .20)
a, b = at('s_tower'); X.add(paper(.28), a, .20); X.add(slide_whistle(260, 1150, .55), a + .30, .035, -.4); X.add(tap(260), lake.at(26) - .05, .38)
# ---- down the rule ----
a, b = at('s_under'); d = b - a - .1; NN = 14; sc = ('D5', 'C5', 'As4', 'A4', 'G4', 'F4', 'E4', 'D4', 'C4', 'As3', 'A3', 'G3', 'E3', 'D3'); u = np.linspace(.12, .98, NN)
for i, f in enumerate(sc): q = np.interp(i / (NN - 1), [v * v * (3 - 2 * v) for v in np.linspace(0, 1, 50)], np.linspace(.12, d - .15, 50)); M.add(pizz(N[f], .7), a + q, .24, .4 - .8 * (i % 2)); M.add(upright(N[f] / 2, .4), a + q, .10)
X.add(under(whoosh(d * .9), 700), a + .1, .22); X.add(clunk(120, .9), b - .20, .22)
# ---- the mine ----
a, b = at('s_elec'); [X.add(in_cave(clank(180 + 14 * i, .7), .5), und.at(13) + .22 * i + .02, (.10, .13, .20)[i], -.7) for i in range(3)]; [M.add(reverb(pizz(N[f], .7), 1.6, .5, 4000, .5), a + .1 + .45 * i, .12) for i, f in enumerate(('D3', 'E3', 'F3'))]
a, b = at('s_drums'); X.add(paper(.2), a, .14); [X.add(in_cave(clank(150 + 23 * (i * 3 % 4), .6), .4), a + .15 + .34 * i, .12, .6 * (-1) ** i) for i in range(7)]; X.add(splashing(1.6, .8, 5), a + .05, .16)
a, b = at('s_nostream'); X.add(scribble(.16), a + .78, .14, .4); X.add(bassoon(N['Gs2'], .30), drums.t1 + .0, .16)
for i, q in enumerate(E.FL): X.add(breaker(118, i + 1), q, .30, -.3); X.add(click(900), q + .135, .45, -.3)
a, b = at('s_out'); band(a, at('s_four')[0], notes('D4:.5 F4:.5 E4:.5 G4:.5'), notes('D2:1 A1:1'), .22); X.add(under(steps(7, .19, 1100), 1500), a, .30)
a, b = at('s_four'); [X.add(in_cave(knock(900 + 60 * (i % 3), .06), .3), a + .05 + .17 * i, .13, .6 * (-1) ** i) for i in range(8)]
a, b = at('s_drive'); X.add(pickup(b - a, 26, 44), a, .34); band(a, b, notes('D4:.5 F4:.5 E4:.5 G4:.5'), notes('D2:1 A1:1'), .22); X.add(horn(.16), a + .72, .05, .3); X.add(horn(.2), a + .92, .05, .3)
a, b = at('s_lift'); X.add(lift_hum(b - a, 60), a, .16); step_ = (E.lift.at(4) - a) / 4
for i in range(4): X.add(ding((N['D5'], N['F5'], N['A5'], N['D6'])[i]), a + step_ * (i + .80), .10, .3); X.add(tap(300), a + step_ * i + .03, .2)
a, b = at('s_lives'); [M.add(harps(N[f], .8), a + .05 + .07 * i, .16) for i, f in enumerate(('D4', 'Fs4', 'A4', 'D5', 'Fs5'))]; M.add(upright(N['D2'], .9), a + .05, .34); X.add(poof(.4), a + .1, .10)
# ---- upstairs ----
a, b = at('s_whirl'); X.add(maelstrom(b - a + 2.0), whirl.at(1), .22); X.add(tap(240), whirl.at(7), .3); X.add(tap(200), we(whirl, 12), .3)
a, b = at('s_swallow'); t0, t1 = whirl.at(15) - .15, whirl.at(17) - .15; [X.add(pop(320 + 38 * i), t0 + (t1 - t0) * (i + 1) / 11, .15, -.5 + .1 * i) for i in range(11)]; X.add(toot(520, .3), whirl.at(18) - .36, .08, .4); X.add(slurp(.9), whirl.at(18) + .25, .20)
a, b = at('s_land'); X.add(woodcreak(1.1), a + .15, .13); X.add(avalanche(b - a + .1), a + .3, .28); X.add(maelstrom(b - a), a, .12)
a, b = at('s_canal'); X.add(paper(.28), a, .2); X.add(creak(.6, 240, 330), canal.at(6), .16, -.2); X.add(tape_zip(.4), canal.at(8) - .30, .12); f = filt(white(at('s_pop')[0] - canal.at(9)), [300, 3800], 'band'); X.add(f * adsr(len(f) / SR, .5, .15), canal.at(9), .085, .5); X.add(tap(300), canal.at(13) - .08, .3, .4)
a, b = at('s_pop'); O = range(9); [(X.add(cork(), canal.at(16) - .1 + .19 * i, .24, -.6 + .15 * i), M.add(harps(N[k], .4), canal.at(16) - .1 + .19 * i, .10)) for i, k in enumerate(('D4', 'E4', 'F4', 'G4', 'A4', 'As4', 'C5', 'D5', 'F5'))]
# ---- who did it ----
a, b = at('s_plug'); X.add(paper(.28), a, .2); X.add(chain(.4, 5, 6), a + .15, .08)
a, b = at('s_money'); X.add(paper(.4), who.at(8), .16); X.add(stamp_(), who.at(14) - .08, .32); X.add(ding(N['D6']), we(who, 14) + .02, .10); X.add(jingle(.4), we(who, 14) + .05, .20)
a, b = at('s_door'); d = .45; X.add(filt(motor(b - a, 58, 70, 1.0), 1500) * adsr(b - a, .05, .3), a + .05, .20); X.add(stone(420), a + .27, .5); X.add(crackle(1.0, 40), a + .3, .16); [X.add(ding(f), we(who, 21) + .04 + .28 * i, .09, .3) for i, f in enumerate((N['Fs5'], N['D5']))]
a, b = at('s_report'); X.add(paper(.32), a, .24); X.add(stamp_(), report.at(4) - .06, .30)
a, b = at('s_look'); X.add(lapping(b - a), a, .12); M.add(pad((N['D2'], N['A2'], N['F3']), b - a, .3, .3, 600), a, .16); [X.add(bubbling(.5, 5, 160, 420, i), a + .5 + .6 * i, .14) for i in range(2)]
a, b = at('s_quote'); [X.add(tick(1500 if i % 2 else 1900), a + .18 + .5 * i, .055, .4) for i in range(6)]; [M.add(bassoon(N[f], .16), report.t1 + .02 + .13 * i, .13) for i, f in enumerate(('A2', 'D2'))]
# ---- again ----
a, b = at('s_end'); X.add(chain(.6, 7, 9), a + .10, .12, .2); q = end.at(2) + .10; X.add(cork() * 1.3, q, .30); X.add(slurp(1.2), end.t1 + .02, .36); X.add(maelstrom(b - q), q, .22); [M.add(upright(N[f], .4), end.t1 + .02 + .14 * i, .30) for i, f in enumerate(('A2', 'F2', 'E2', 'D2'))]
clear_words(E, V, M, X, B, music=.75, more={'hook': 10, 'end': 11, 'report': 10, 'who': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds01', V, M, X, B, music=.75)
