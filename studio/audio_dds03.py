from dd_sound import *
import dds03 as E
# Cool jazz on tiptoe, five beats to a bar, because a cat does not count to four: upright bass, vibes and a brush. When the cat gets its own way it turns into a lullaby, the same five notes in major.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, gear, job, good, bad, went, cost, taxi, home, memo, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
BL = notes('G2:1 As2:1 C3:1 Cs3:.5 D3:.5 F2:1 G2:1 F2:1 D2:1 Ds2:.5 E2:.5 Fs2:1'); VB = notes('-:1 D4:.5 F4:.5 G4:1 -:1 Cs4:.5 D4:.5 -:1 As3:.5 C4:.5 Cs4:.5 D4:.5 -:1 G3:1 -:1')
LB = notes('G2:2 D3:1 B2:2 C3:2 G2:1 D3:2'); LV = notes('D4:1 G4:1 B4:1 A4:1 G4:1 E4:1 G4:1 D4:2 -:1')
hush = lambda d=.12: filt(white(d), [2400, 8200], 'band') * adsr(d, .03, .08)
def cool(a, b, beat=.33, g=1.0, vib=True, i0=0):
    seq(M, a, b, BL, beat, lambda f, d: upright(f, max(.3, d)), .20 * g); seq(M, a, b, [(1.0, 1), (None, .66), (1.0, .34)], beat, lambda f, d: hush(), .030 * g, .35)
    if vib: seq(M, a, b, VB, beat, lambda f, d: vibes(f, .9), .11 * g, -.25)
def lull(a, b, beat=.29, g=1.0): seq(M, a, b, LB, beat, lambda f, d: upright(f, .6), .15 * g); seq(M, a, b, LV, beat, lambda f, d: mbox(f, 1.1), .12 * g, -.2)
w = by_shot(E, dict(s_park=1, s_under=1, s_tree=1, s_way=1, s_curtain=.2, s_taxi=.9, s_joke=.8, s_happy=.5))
for ch in (0, 1): B.b[:, ch] += w * filt(white(TOT)[:n], [200, 900], 'band') * (.7 + .3 * np.sin(2 * np.pi * .23 * np.arange(n) / SR + ch)) * .03
hum = lambda d: (filt(white(d), [900, 5200], 'band') * .25 + tone(120, d, (.5, .3))) * adsr(d, .03, .06)
# ---- the cat and the form ----
a, b = at('s_mic'); cool(.04, at('s_ear')[0], g=1); X.add(hum(b - a), a, .035, .5); X.add(catmeow(), we(hook, 9) + .04, .10, -.2)
a, b = at('s_review'); X.add(tick(1700), a + .02, .10); X.add(tap(260), hook.at(14) - .08, .30); X.add(tap(230), hook.at(15) - .08, .32)
a, b = at('s_badge'); X.add(paper(.26), a, .20); X.add(jingle(.3), a + .12, .06)
for i, (s, l, k) in enumerate((('s_ear', gear, 4), ('s_skin', gear, 8), ('s_fur', gear, 12))): a, b = at(s); X.add(tap(260 + 40 * i), a + .02, .28); X.add(pop(420 + 110 * i), l.at(k) - .04, .10); X.add(sweep(300 + 160 * i, 420 + 220 * i, .16) * adsr(.16, .02, .08), we(l, k) + .06, .035)
seq(M, at('s_ear')[0], at('s_park')[0] - .05, notes('G2:1 -:.5 Cs3:.5 D3:1'), .33, lambda f, d: upright(f, .4), .18)
# ---- the job ----
a, b = at('s_park'); cool(a, at('s_good')[0] - .02, g=.95); X.add(chirps(3, 3600, 4), a + .2, .05, .5); X.add(chirps(5, 3900, 3), a + 1.9, .04, -.5)
a, b = at('s_under'); X.add(mumble(b - a, 140, 4), a, .10, .4); a, b = at('s_van'); X.add(click(1800), a + .02, .22); X.add(hum(b - a), a, .06); X.add(tinny(mumble(b - a - .1, 150, 6)), a + .05, .05)
a, b = at('s_good'); X.add(paper(.26), a, .18); X.add(sweep(440, 880, .22) * adsr(.22, .02, .1), a + .25, .03); X.add(scribble(.24), good.at(2) + .10, .24); X.add(ding(N['G5']), we(good, 3) + .03, .06)
a, b = at('s_bad'); X.add(paper(.2), a, .16); X.add(under(thump(70), 900), bad.at(1) + .02, .45); M.add(upright(N['G2'], .6), bad.t1 + .06, .22); M.add(upright(N['Cs3'], .6), bad.t1 + .30, .20)
# ---- it went ----
a, b = at('s_way'); cool(a, at('s_hungry')[0], g=1.05); X.add(paper(.24), a, .15); [X.add(pizz(N[q], .25), a + .5 + .33 * i, .05, .6 * (-1) ** i) for i, q in enumerate(('D5', 'F5', 'Cs5', 'D5', 'As4', 'G5'))]
a, b = at('s_tree'); X.add(leaves(.7), a + .02, .10, .4); a, b = at('s_hungry'); X.add(tummy(.6), a + .30, .22); X.add(pop(500), a + .05, .12)
a, b = at('s_off'); cool(a, went.at(22) - .15, g=.8, vib=False); X.add(clunk(230, .5), went.at(22) - .08, .16, -.4); X.add(ding(N['D5']), went.at(22) + .02, .05, -.4)
# ---- the bill ----
a, b = at('s_years'); cool(a, at('s_curtain')[0] - .05, g=.85); [X.add(paper(.14), a + .24 * i, .16, .2 * (-1) ** i) for i in range(5)]
a, b = at('s_money'); X.add(jingle(.5), cost.at(6) - .05, .14); [X.add(tap(240 + 40 * i), cost.at(7) - .05 + .22 * i, .24, (-.4, .4, .4)[i]) for i in range(3)]
# ---- the famous ending ----
a, b = at('s_curtain'); X.add(rub(b - a - .1, 300, 2600), a + .05, .10); [M.add(vibes(N[q], 1.2), a + .04 * i, .09) for i, q in enumerate(('G3', 'As3', 'Cs4', 'E4'))]
a, b = at('s_taxi'); seq(M, a, taxi.at(8) - .16, notes('G2:1 G2:1 As2:1 G2:1 Cs3:1'), .20, lambda f, d: upright(f, .3), .20); X.add(horn(.28), we(taxi, 7) + .0, .05, .5) if 0 else None; X.add(squeal(.42), taxi.at(8) - .20, .05, .5); X.add(under(thump(74), 700), taxi.at(8) + .24, .22, .5); X.add(horn(.20), we(taxi, 8) + .03, .07, .5)
a, b = at('s_officer'); cool(a, at('s_joke')[0], g=.85, vib=False); X.add(pop(380), a + .05, .12)
a, b = at('s_joke'); cool(a, taxi.at(21) - .15, g=.7); X.add(whoosh(.32), taxi.at(21) - .10, .14); X.add(tap(170), taxi.at(21) + .22, .30); M.add(upright(N['D3'], .3), taxi.t1 + .02, .18); M.add(upright(N['G2'], .5), taxi.t1 + .16, .22)
# ---- home ----
a, b = at('s_out'); lull(a + .55, at('s_cia')[0] - .05); X.add(rub(b - a - .2, 700, 3800), a + .15, .03, .4)
a, b = at('s_happy'); X.add(purr(b - a), a, .30); a, b = at('s_cia'); [M.add(vibes(N[q], 1.6), a + .02, .08) for q in ('G3', 'Cs4', 'F4')]; seq(M, a, b, notes('G2:1 -:1 Cs3:1 D3:1 -:1'), .33, lambda f, d: upright(f, .4), .16); X.add(tap(220), home.at(17) - .06, .30)
# ---- the report ----
a, b = at('s_report'); cool(a, at('s_prize')[0], g=.8, vib=False); X.add(paper(.26), a, .18); X.add(stamp_(), memo.at(3) - .08, .32)
a, b = at('s_prize'); [M.add(vibes(N[q], 1.4), a + .06 * i, .11) for i, q in enumerate(('G3', 'B3', 'D4', 'G4', 'B4'))]; X.add(shimmer((N['D6'], N['G6'], N['B6']), .06, 1.0), a + .1, .04); X.add(tap(260), a + .05, .25); seq(M, a + .4, b, notes('G2:1 D3:1 B2:1 D3:1 G2:1'), .30, lambda f, d: upright(f, .4), .17)
a, b = at('s_short'); [M.add(upright(N[q], .3), memo.at(12) - .08 + .29 * i, .20) for i, q in enumerate(('G2', 'As2', 'C3', 'Cs3', 'D3'))]; X.add(purr(.8), b - .75, .22)
# ---- the question ----
a, b = at('s_hist'); lull(a, at('s_ask')[1] - .30, .33, .7); X.add(paper(.2), a + .1, .10); a, b = at('s_ask'); X.add(tap(260), end.at(12) - .1, .28)
a, b = at('s_room'); M.add(upright(N['G2'], .7), end.t1 + .05, .20); X.add(catmeow(), end.t1 + .32, .22); [X.add(tick(1500), end.t1 + q, .02, .4) for q in (.12, .86)]
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 11, 'bad': 12, 'taxi': 9, 'good': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds03', V, M, X, B, music=.88)
