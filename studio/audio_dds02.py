from dd_sound import *
import dds02 as E
# A funeral band that cannot stay sad: a slow march in C minor for harpsichord and tuba. When lunch comes it turns into a dance in C major, the same notes, three to a beat.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, dead, cause, mice, call, grave, lunch, lab, quote, court, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
MAR = notes('G4:1 G4:.5 Ds4:.5 F4:1 D4:1 Ds4:1 C4:.5 D4:.5 B3:2 C4:1 Ds4:.5 G4:.5 Gs4:1 F4:1 G4:.5 F4:.5 D4:1 C4:2'); BM = notes('C2:2 G2:2 Gs1:2 G1:2 C2:2 F2:2 G1:2 C2:2')
DAN = notes('G4:1 G4:1 E4:1 F4:1 F4:1 D4:1 E4:1 D4:1 C4:1 B3:2 G3:1 C4:1 E4:1 G4:1 A4:1 A4:1 F4:1 G4:1 F4:1 D4:1 C4:3'); BD = notes('C2:3 G2:3 C2:3 G1:3 C2:3 F2:3 G1:3 C2:3')
def march(a, b, beat=.36, g=1.0, tb=True): (seq(M, a, b, BM, beat, lambda f, d: tuba(f, min(d, .6)), .16 * g) if tb else None); seq(M, a, b, MAR, beat, harps, .15 * g, -.2); seq(M, a, b, [(None, 1), (1.0, 1)], beat, lambda f, d: filt(white(.16), [900, 6000], 'band') * decay(.16, .05), .035 * g, .3); seq(M, a + beat, b, notes('Ds4:2 D4:2 C4:2 D4:2 Ds4:2 F4:2 F4:2 Ds4:2'), beat, lambda f, d: pizz(f, .4), .09 * g, .3)
def dance(a, b, beat=.155, g=1.0): seq(M, a, b, BD, beat, lambda f, d: tuba(f, .3), .14 * g); seq(M, a, b, DAN, beat, harps, .14 * g, -.2); seq(M, a, b, [(1.0, 1), (1.0, .5), (1.0, .5), (1.0, 1)], beat, lambda f, d: jingle(.14) * 1.3, .10 * g, .35); seq(M, a + beat, b, notes('E4:1 G4:2 F4:1 G4:2'), beat, lambda f, d: pizz(f, .3), .08 * g, .3)
# ---- grave ----
march(.04, at('s_kitchen')[0]); w = by_shot(E, dict(s_grave=1, s_speech=1, s_trucks=.7, s_hole=.8, s_wreath=.7, s_lunch=.8, s_field=1, s_rumor=.8))
for ch in (0, 1): B.b[:, ch] += w * filt(white(TOT)[:n], [180, 800], 'band') * (.7 + .3 * np.sin(2 * np.pi * .21 * np.arange(n) / SR + ch)) * .035
X.add(reverb(bell(N['C4'], 2.6), 2.0, .6, 4500, .4), .03, .13); X.add(smallcough(.8), we(hook, 7) + .25, .10, -.5)
a, b = at('s_speech'); X.add(tap(260), a + .12, .25); X.add(paper(.2), a + .2, .10)
a, b = at('s_rain'); X.add(whoosh(.4, False), a - .1, .16); [X.add(tap(150 + (i * 37) % 90), a + .10 + .105 * i, .16 + .04 * (i % 3), -.6 + 1.2 * ((i * 5) % 9) / 9) for i in range(int((b - a) / .105) - 1)]; X.add(stamp_(), we(hook, 14) - .04, .20)
a, b = at('s_card'); X.add(paper(.3), a, .22); [X.add(tap(240), dead.at(i) - .06, .30) for i in (2, 3)]
a, b = at('s_kitchen'); dance(a, at('s_factory')[1]); [X.add(whoosh(.3), a + .15 + .8 * i, .07) for i in range(3)]; X.add(dishes(.5, 7), a + .05, .07, -.5)
a, b = at('s_factory'); [X.add(under(clunk(130, .5), 1800), a + .10 + .26 * i, .16) for i in range(5)]; X.add(motor(b - a, 44, 44, .4) * adsr(b - a, .05, .1), a, .07)
# ---- cause of death ----
a, b = at('s_card2'); X.add(paper(.3), a, .22); M.add(harps(N['C3'], 1.2), a + .06, .20); M.add(harps(N['Fs3'], 1.2), a + .10, .16)
a, b = at('s_cans'); seq(M, a, at('s_mice')[0] - .05, notes('C3:1 Ds3:1 Fs3:1 Ds3:1 B2:1 D3:1 F3:1 D3:1'), .27, pizz, .16); [X.add(creak(.5, 210 + 60 * i, 330 + 60 * i, i + 2), cause.at(11) - .05 + .16 * i, .10, -.5 + .35 * i) for i in range(4)]; X.add(pop(260), we(cause, 12) + .05, .2)
a, b = at('s_botu'); X.add(paper(.16), a + .1, .1); X.add(bubbling(1.0, 9, 170, 400), a + .1, .10)
a, b = at('s_lab'); X.add(glass(1900, .6), a + .9, .06, -.4); X.add(glass(2100, .6), a + 1.0, .06, .4); X.add(chatter(9, .075), a + 1.05, .12); [X.add(squeaky(.12, 2100 + 200 * i), a + 1.5 + .25 * i, .025, .6 * (-1) ** i) for i in range(2)]
a, b = at('s_mice'); X.add(reverb(bell(N['C4'], 2.0), 1.8, .6, 4000, .5), mice.t1 + .06, .15); [X.add(tick(1500), a + .02 + .45 * i, .03, .3) for i in range(4)]
# ---- the recall ----
a, b = at('s_sick'); march(a, at('s_plan2')[0], .30, .75, True); X.add(rings(.3, 7), a + .1, .05, .1); [X.add(paper(.12), a + .9 + .5 * i, .08, -.5) for i in range(3)]
a, b = at('s_recall'); X.add(paper(.28), a, .18); [X.add(filt(tap(200 + 20 * (i % 3)), 1800), a + .3 + .145 * i, .22, .4) for i in range(13)]
a, b = at('s_plan'); X.add(motor(b - a, 30, 34, .6) * adsr(b - a, .1, .1), a, .10); X.add(scribble(.24), call.at(19) + .42, .30)
a, b = at('s_plan2'); X.add(reverb(bell(N['G3'], 2.2), 2.0, .6, 4000, .4), call.at(24) - .06, .16); X.add(under(stamp_(), 1200), call.at(24) - .08, .28)
# ---- the burial ----
a, b = at('s_trucks'); march(a, at('s_lunch')[0] + .1, .36); X.add(pickup(b - a + .3, 27, 30), a, .24); X.add(paper(.28), a, .16); X.add(horn(.35), a + .04, .05, .4)
a, b = at('s_hole'); X.add(slide_whistle(980, 190, b - a - .6), a + .1, .032); X.add(thump(60), b - .45, .5)
a, b = at('s_wreath'); [X.add(ding(N[f]), grave.at(i), .055, p) for f, i, p in (('Ds5', 10, -.3), ('G5', 15, .3))]; X.add(tap(260), grave.at(14) - .08, .28, -.4); X.add(tap(300), grave.at(18) - .08, .28, .4)
# ---- lunch ----
a, b = at('s_lunch'); X.add(dishes(.6, 10, 4), a + .15, .07); M.add(harps(N['B3'], .5), we(lunch, 3) + .02, .10); X.add(clank(620, .8), lunch.at(4) - .14, .09); dance(lunch.at(4) - .10, at('s_lab2')[0])
a, b = at('s_bite'); X.add(chomp(), a + .50, .20); [X.add(shutter(), at('s_press')[0] + q, .13, p) for q, p in ((.12, -.5), (.38, .5), (.95, .1), (1.5, -.3))]; X.add(tap(260), lunch.at(18) - .1, .3)
a, b = at('s_lab2'); seq(M, a, lab.at(4) - .05, notes('C3:1 Ds3:1 Fs3:1 Ds3:1'), .27, pizz, .16); X.add(stamp_(), lab.at(5) - .08, .34); seq(M, lab.at(6), at('s_innocent')[0] - .05, notes('C4:1 E4:1 G4:1 E4:1'), .22, pizz, .14)
a, b = at('s_innocent'); [M.add(harps(N[f], 1.3), a + .04 * i, .15) for i, f in enumerate(('C4', 'E4', 'G4', 'C5', 'E5'))]; X.add(shimmer((N['C6'], N['E6'], N['G6']), .06, 1.0), a + .1, .04); X.add(stamp_(), lab.at(15) - .10, .34)
a, b = at('s_theory'); dance(a, quote.at(4) - .2, g=.7); [X.add(squeaky(.12, 2100 + 160 * i), quote.at(4) - .12 + .10 * i, .03, .6 * (-1) ** i) for i in range(2)]; M.add(tuba(N['G2'], .25), quote.t1 + .03, .15); M.add(tuba(N['C2'], .35), quote.t1 + .20, .15)
# ---- court ----
a, b = at('s_court'); X.add(paper(.28), a, .2); march(a, at('s_pie')[1] if 0 else court.at(18) - .15, .33, .8); [X.add(knock(190, .16), a + .10 + .7 * i, .26) for i in range(2)]; q = court.at(4) - .1; [X.add(tick(1700 + 60 * i), q + .06 * i, .035, .3) for i in range(13)]; X.add(jingle(.5), q + .85, .22)
a, b = at('s_pie'); X.add(tap(260), court.at(10) - .12, .26); X.add(slide_whistle(900, 260, .5), court.at(18) + .02, .028); [X.add(filt(tap(330 - 14 * i), 2200), court.at(18) + .22 + .055 * i, .15, -.5 + .14 * i) for i in range(7)]; X.add(stamp_(), court.at(21) - .10, .34); [M.add(tuba(N[f], .3), court.t1 + .02 + .0 * i, .10) for i, f in enumerate(('B1',))]
# ---- the end ----
a, b = at('s_field'); [X.add(chirps(i + 2, 3500 + 200 * i, 4), a + .25 + 1.1 * i, .045, .5 * (-1) ** i) for i in range(2)]; march(a, TOT - .1, .36, .9); X.add(paper(.28), a, .16)
a, b = at('s_rumor'); [X.add(pop(420 + 60 * i), end.at(9) - .1 + i * (end.at(11) + .35 - end.at(9)) / 4, .10, (-.6, -.3, .3, .6)[i]) for i in range(4)]; [X.add(filt(white(.09), [1800, 6000], 'band') * adsr(.09, .02, .05), end.t1 + .04 + .10 * i, .07, .5 * (-1) ** i) for i in range(5)]
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 11, 'mice': 12, 'quote': 11, 'lunch': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds02', V, M, X, B, music=.88)
