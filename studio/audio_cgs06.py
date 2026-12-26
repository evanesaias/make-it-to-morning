from cg_sound import *
import cgs06 as E
# An evening of television in G: every channel has its own little signature tune (news, a sad one, the weather, a film, a railway, a quiz, Parliament), and between them the click of the knob and snow. Whenever the frame is on its own, five notes on the vibraphone. The last time the fifth note does not come.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, news, note, fee, film, lost, trial, fram, law, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
def ps(k, i): return k.at(i) - .04
def pl(d_=.42): return lambda f, d: pluckb(f, d_)
def ac(k=.8): return lambda f, d: accord(f, d * k)
def small(x): return filt(filt(x, 3400), 220, 'high')                    # out of a small loudspeaker
def knob(t): X.add(clunk(520, .15), t - .03, .24, .4); X.add(filt(white(.22), [1200, 7000], 'band') * adsr(.22, .01, .10), t, .13); X.add(lampclick(), t - .02, .12, .4)
def five(t, n=5, gap=.17, g=.20): [M.add(vibes(N[k], 1.2), t + gap * i, g, -.2 + .1 * i) for i, k in enumerate(('G5', 'E5', 'C5', 'D5', 'G5')[:n])]
def snaps(a, b, q, g=.09):
    t, n = a, 0
    while t < b - .1: M.add(fsnap() if n % 2 else brushk(.10), t, g, .3); t += q; n += 1
# ---- the hook: a cha-cha, and the painting leaves ----
CB = notes('G2:1.5 D3:.5 G2:1 D3:1 C2:1.5 G2:.5 D2:1 D3:1'); CC = notes('-:.5 B3+D4+G4:.5 -:1 B3+D4+G4:.5 -:.5 -:1 -:.5 C4+E4+G4:.5 -:1 C4+Fs4+A4:.5 -:.5 -:1'); CT = notes('D4:1 G4:.5 A4:.5 B4:1 G4:1 E4:1 G4:.5 E4:.5 D4:.5 Fs4:.5 A4:1')
def cha(a, b, w='boct', g=1.0, q=.25):
    if 'b' in w: seq(M, a, b, CB, q, pl(), .42 * g)
    if 'o' in w: seq(M, a, b, CC, q, ac(), .16 * g, .3)
    if 'c' in w: seq(M, a, b, CT, q, clar, .19 * g, -.25)
    if 't' in w: snaps(a, b, q, .09 * g); M.add(shaker(max(.3, b - a - .1), q / 2), a, .05 * g, -.3)
cha(.03, at('s_slip')[0], 'boct', .95); X.add(clunk(110, 1.2), .03, .32); X.add(clank(310, .9), .05, .14)
a, b = at('s_slip'); X.add(swish(), a, .18); X.add(whoosh(.5), a + .30, .18, .3); X.add(squeaky(.2, 1500, 4), a + .2, .03); five(a + .55, 5, .17, .20); seq(M, a, b, notes('G2:2 D2:2'), .25, pl(.7), .40)
# ---- 1: news ----
a, b = at('s_news'); knob(a); c1 = at('s_gone')[0]
NB = notes('G2:.5 G2:.5 G2:.5 D2:.5 G2:.5 G2:.5 As2:.5 C3:.5'); seq(M, a + .12, c1, NB, .27, pl(.25), .30); seq(M, a + .12, c1, notes('G4+B4+D5:.5 -:.5 G4+B4+D5:.25 G4+B4+D5:.25 -:1 A4+C5+D5:.5 -:1'), .27, ac(.7), .13, .3); [X.add(small(blip(980, .05)), a + .2 + .10 * i, .05, -.4) for i in range(int((b - a - .3) / .10)) if i % 7 not in (2, 5, 6)]
a, b = at('s_gallery'); X.add(crowd(b - a, 6), a, .035); [X.add(tick(1700), a + .35 + .085 * i, .07, .3) for i in range(19)]
a, b = at('s_price'); [X.add(clink(2300 + 170 * (i % 6), i), a + .05 + .13 * i, .07, -.4 + .1 * (i % 9)) for i in range(18)]; X.add(kaching(), news.at(19) - .02, .16)
a, b = at('s_gone'); X.add(tape_stop(pluckb(N['G2'], .5), .5), a, .4); M.add(cluster(49, 1.4), news.at(25) - .06, .26); X.add(gasp(.35), a + .25, .08, .4)
# ---- 2: the letter ----
a, b = at('s_letter'); knob(a); c1 = at('s_poor')[1]; seq(M, a + .15, c1, notes('E2:2 B2:2 C2:2 G2:2 A1:2 E2:2 B1:2 Ds2:2'), .27, pl(.6), .40); seq(M, a + .15, c1, notes('G4:1 E4:1 B3:2 A4:1 G4:.5 E4:.5 C4:2 E4:1 C4:1 A3:2 Fs4:2 Ds4:2'), .27, clar, .18, -.2); X.add(crinkle(.3), a + .2, .20); [X.add(stamp_(), ps(note, i), .22) for i in (5, 8)]
a, b = at('s_poor'); X.add(mains(b - a - .2), a + .05, .025, .4)
# ---- the licence: knock knock ----
a, b = at('s_lic'); X.add(stamp_(), a + .06, .40); M.add(accord((N['G3'], N['B3'], N['D4'], N['F4']), .7), a + .05, .22)
a, b = at('s_knock'); X.add(swish(), a, .16); X.add(knocks(3, .2), a + .10, .30, -.3); cha(a + .72, b, 'boct', .95); X.add(kaching(), fee.at(14) - .03, .15)
# ---- 3: the weather map ----
a, b = at('s_map'); knob(a); [M.add(vibes(N[k], .8), a + .16 + .12 * i, .16, -.3 + .12 * i) for i, k in enumerate(('D5', 'Fs5', 'A5', 'Fs5', 'D5', 'B4'))]; seq(M, a + .15, b, notes('D2:1 A2:1'), .26, pl(), .36)
# ---- 4: the film. A tune of our own, low and lazy ----
a, b = at('s_den'); knob(a); seq(M, a + .12, b, notes('D2:1 -:.5 D2:.5 A2:1 As2:1 D2:1 -:.5 D2:.5 C3:1 A2:1'), .29, pl(.5), .42); seq(M, a + .12, b, notes('-:1 D3:1.5 F3:.5 A3:2 -:.5 G3:.5 Gs3:1 D3:2'), .29, lambda f, d: twangy(f, d + .4) * .9, .17, -.2); snaps(a + .12 + .29, b, .58, .10); X.add(bubbling(2.6, 22), a + .4, .07, .4); X.add(filt(bubbling(1.0, 9), 900), a + 2.2, .06)
a, b = at('s_ward'); X.add(swish(), a, .18); X.add(woodcreak(.55, seed=9), a + .15, .20, -.2); X.add(squeaky(.18, 1300, 3), a + .55, .04, .4); M.add(clar(N['D4'], .18), a + .62, .16); M.add(clar(N['A3'], .30), a + .84, .16); seq(M, a, b, notes('G2:2 D2:2'), .28, pl(.6), .36)
# ---- 5: a railway station ----
a, b = at('s_left'); knob(a); c1 = at('s_says')[1]; seq(M, a + .12, c1, notes('C2:.5 C3:.5 G2:.5 C3:.5 A1:.5 A2:.5 E2:.5 A2:.5 D2:.5 D3:.5 A2:.5 D3:.5 G1:.5 G2:.5 D2:.5 G2:.5'), .26, pl(.25), .30); seq(M, a + .12, c1, notes('E4:1 G4:.5 E4:.5 C5:1 A4:1 F4:1 A4:.5 F4:.5 D4:1 B3:1'), .26, clar, .14, -.25)
t = a + .15
while t < b - .1: X.add(brushk(.09), t, .09, .3); X.add(brushk(.06), t + .13, .05, .3); t += .26
X.add(toot(740, .4), a + .30, .09, .5); X.add(toot(740, .25), a + .78, .07, .5); X.add(rub(.4, 200, 1500), lost.at(3), .20); X.add(clunk(200, .4), lost.at(5), .20)
a, b = at('s_yard'); [X.add(under(step(), 900), a + .1 + .285 * i, .34, -.4 + .1 * i) for i in range(9)]; X.add(creak(.4, 200, 260, 6), a + .05, .08, .4)
a, b = at('s_says'); X.add(whoosh(.3), a + .06, .12); X.add(ding(N['E6']), a + .20, .10); X.add(gasp(.3), a + .4, .07, .5)
# ---- 6: the quiz ----
a, b = at('s_quiz'); knob(a); QB = notes('G2:1 B2:1 D3:1 B2:1 C2:1 E2:1 D2:1 Fs2:1'); QT = notes('B4:.5 D5:.5 B4:.5 G4:.5 A4:.5 B4:.5 G4:1 E4:.5 G4:.5 C5:.5 E5:.5 D5:.5 C5:.5 A4:1')
seq(M, a + .12, trial.at(14) - .1, QB, .20, pl(.3), .42); seq(M, a + .12, trial.at(14) - .1, QT, .20, lambda f, d: small(accord((f, f * 2), d * .85)), .17, .2); snaps(a + .12, trial.at(14) - .1, .20, .08); X.add(crowd(1.6, 5), a + .1, .05)
a, b = at('s_isnt'); [X.add(whoosh(.18), a + .05 + .25 * i, .12) or X.add(stamp_(), a + .15 + .25 * i, .20) for i in range(3)]; X.add(liftding(2), trial.at(14) - .02, .16); [M.add(vibes(N[k], .9), trial.at(14) + .08 * i, .14) for i, k in enumerate(('G4', 'B4', 'D5'))]
a, b = at('s_jury'); X.add(mumble(1.2, 150), a + .1, .10, -.3); X.add(mumble(1.1, 190, 8), a + .15, .08, .3); M.add(drum(90, .9), a + .9, .10); w = trial.at(19) - .03; X.add(stamp_(), w, .34); [X.add(clap(), w + .05 + .037 * i, .045, -.5 + .1 * (i % 11)) for i in range(16)]; [M.add(accord((N[p], N[q], N[r]), .28), w + .17 * i, .22) for i, (p, q, r) in enumerate((('G3', 'B3', 'D4'), ('C4', 'E4', 'G4'), ('D4', 'G4', 'B4')))]
# ---- the frame ----
a, b = at('s_never'); X.add(tape_stop(accord((N['D4'], N['G4'], N['B4']), .5), .5), a, .26); seq(M, a + .3, fram.at(6) - .1, notes('G2:2 Fs2:2'), .28, pl(.7), .36); five(fram.at(6) - .02, 4, .16, .19)
a, b = at('s_guilty'); X.add(buzz(), a + .04, .22); X.add(stamp_(), a + .05, .30); X.add(clank(180, 1.1), fram.at(9) - .02, .34); M.add(cluster(49, 1.2), fram.at(9), .20)
# ---- 7: Parliament ----
a, b = at('s_law'); knob(a); c1 = at('s_files')[0]; seq(M, a + .15, c1, notes('C3+E3+G3+C4:1.5 C3+E3+G3+C4:.5 F3+A3+C4:1 G3+B3+D4:1 A3+C4+E4:1.5 G3+B3+D4:.5 F3+A3+C4:1 G3+B3+D4:1'), .33, ac(.92), .24); seq(M, a + .15, c1, notes('C2:2 F2:1 G2:1 A2:2 F2:1 G2:1'), .33, pl(.8), .38); X.add(crinkle(.4), a + .2, .18); X.add(rub(.5, 300, 2200), a + .2, .14)
a, b = at('s_files'); X.add(rub(.45, 160, 1200), a + .02, .28); X.add(clunk(150, .6), a + .48, .24); seq(M, a, at('s_shut')[1] - .1, notes('A1:2 -:1 E2:1 A1:2 -:1 Gs1:1'), .30, pl(.8), .42); M.add(clar(N['E3'], 1.0), law.at(18) - .05, .16)
a, b = at('s_shut'); X.add(clunk(120, .5), a + .04, .28); X.add(stamp_(), a + .24, .38)
# ---- 2000 ----
a, b = at('s_free'); X.add(splat(), a, .18); [(X.add(firework(3 + i), a + .15 + .75 * i, .13, -.5 + .25 * i)) for i in range(5)]; cha(a + .10, end.at(13) - .10, 'boct', .98); X.add(stamp_(), end.at(10) - .02, .34); X.add(clap(), end.at(10) + .3, .08, -.3)
a, b = at('s_zoom'); X.add(whoosh(.6, False), a + .02, .12); X.add(lampclick(), a + .34, .22); X.add(sweep(1800, 90, .30) * decay(.30, .10), a + .36, .10); five(a + .95, 4, .26, .24); M.add(pluckb(N['G2'], .9), a + .95, .40); M.add(pluckb(N['D2'], .9), a + 1.47, .36)
clear_words(E, V, M, X, B, music=.64, more={'hook': 10, 'end': 10, 'fram': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs06', V, M, X, B, music=.64)
