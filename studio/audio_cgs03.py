from cg_sound import *
import cgs03 as E
# A line-up walk in A minor on an upright bass. Every suspect brings its own percussion: a scraped washboard, wood blocks, steel. Number four brings an engine, and that one drowns the band.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, one, two, three, jury, work, four, ln, cost, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); Q = .29
BS = notes('A2:1 C3:1 E3:1 Ds3:1 D3:1 F3:1 A2:1 Gs2:1 A2:1 E3:1 G3:1 Fs3:1 F3:1 C3:1 E2:1 Gs2:1')
RF = notes('-:1 E4:.5 G4:.5 A4:1.5 G4:.5 -:1 E4:.5 Ds4:.5 D4:2 -:1 C4:.5 D4:.5 E4:1.5 C4:.5 -:1 B3:.5 Gs3:.5 A3:2')
def ub(f, d): return upright(f, .5)
def scrape(up=True): return filt(white(.13), [1700, 6200], 'band') * (.35 + .65 * (np.sin(2 * np.pi * 62 * T(.13)) > 0)) * adsr(.13, .01, .05) * .8      # a thimble over ribs
def band(a, b, who='bv', g=1.0, off=0):
    if 'b' in who: seq(M, a, b, BS, Q, ub, .44 * g, off=off)
    if 'v' in who: seq(M, a, b, RF, Q, lambda f, d: vibes(f, max(.5, d)), .15 * g, .25)
    if 'c' in who: seq(M, a, b, RF, Q, lambda f, d: clar(f / 2, d), .16 * g, -.3)
    if 's' in who: seq(M, a, b, notes('-:1 D2:1'), Q, lambda f, d: fsnap(), .15 * g, .4)
    if 'w' in who: seq(M, a, b, notes('D2:.5 D2:.25 D2:.25'), Q, lambda f, d: scrape(), .16 * g, -.35)
    if 'k' in who: seq(M, a, b, notes('D5:.5 D5:.5 A4:1 -:.5 D5:.5 A4:1'), Q, lambda f, d: knock(f, .10), .15 * g, -.35)
    if 'i' in who: seq(M, a, b, notes('A5:1 -:.5 E6:.5 -:1 A5:1'), Q, lambda f, d: clank(f, .35), .045 * g, -.35)
def switch(k): a, b = at(k); X.add(clunk(300, .4), a + .02, .10); X.add(mains(b - a, 60, .6) * .4, a + .04, .05)
w = by_shot(E, dict(s_agents=.8, s_summer=1)); cr = crickets(TOT)[:n]
for ch in (0, 1): B.b[:, ch] += w * cr[:, ch] * .07
# ---- the hook ----
band(.03, at('s_maybe')[1] - .10, 'bvs')
X.add(swish(.25), .02, .15); a, b = at('s_wood'); X.add(cluster(55, 1.1), a + .02, .18)
[[X.add(bird(3000 + 280 * i, i + 1), at(k)[0] + .1 + .5 * i, .035, .5 * (-1) ** i) for i in range(2)] for k in ('s_proof', 's_brought', 's_cross')]; a, b = at('s_proof'); X.add(woodcreak(.4, seed=5), a + .20, .16); X.add(squeak(.35, 700), a + .42, .05); X.add(steps(4, .30, 1000), a + .30, .16, .4)
a, b = at('s_maybe'); X.add(knock(300, .2), hook.at(13), .34); X.add(orch_hit(220, .4), hook.at(14) - .02, .10); X.add(pop(280), hook.at(14), .22)
a, b = at('s_lineup'); X.add(steps(6, .15, 1300), a + .02, .22, -.4); [X.add(knock(f, .1), a + .15 + .2 * i, .18, -.4 + .4 * i) for i, f in enumerate((420, 330, 520))]; X.add(clunk(300, .4), b - .16, .12)
# ---- one, two, three ----
switch('s_one'); band(at('s_board')[0], at('s_two')[0], 'bw', 1.0)
a, b = at('s_one'); [X.add(scrape(), a + .28 + .10 * i, .20) for i in range(3)]
a, b = at('s_board'); [X.add(scrape(), one.at(5) - .05 + .09 * i, .16) for i in range(4)]; X.add(knock(260, .2), a + .60, .30)
a, b = at('s_paper'); X.add(filt(white(.25), [1400, 7000], 'band') * adsr(.25, .02, .18), a + .02, .22); X.add(stamp_(), a + .24, .22)
a, b = at('s_whittle'); [X.add(rub(.24, 900, 5200), a + .05 + i / 2.4, .17, -.1 + .2 * (i % 2)) for i in range(int((b - a) * 2.4))]
a, b = at('s_polish'); X.add(brush(min(1.0, b - a - .3), 7), a + .10, .22); X.add(ding(N['E6']), a + 1.02, .07); X.add(clank(900, .3), a + .12, .04, .4)
switch('s_two'); band(at('s_order')[0], at('s_three')[0], 'bk', 1.0, 4)
a, b = at('s_two'); [X.add(knock(f, .12), a + .28 + .11 * i, .22) for i, f in enumerate((440, 560, 440))]
a, b = at('s_order'); [X.add(rub(.20, 500, 3400), a + .10 + .26 * i, .16, .4 * (-1) ** i) for i in range(3)]; X.add(pop(330), a + .3, .10)
a, b = at('s_woodman'); X.add(swish(.3), a + .30, .22); X.add(knock(300, .15), a + .72, .22, .3)
a, b = at('s_brought'); X.add(steps(5, .24, 1000), a + .05, .20, -.3); X.add(stamp_(), two.at(21) + .02, .42)
switch('s_three'); band(at('s_smuggle')[0], at('s_noproof')[0], 'bi', 1.0, 8)
a, b = at('s_three'); [X.add(clank(f, .5), a + .28 + .13 * i, .10) for i, f in enumerate((620, 520))]
a, b = at('s_smuggle'); X.add(whoosh(.4), a + .04, .24); X.add(clank(260, .5), a + .46, .12)
a, b = at('s_paid'); X.add(crinkle(.3), a + .35, .20, -.4); X.add(whistle(N['E5'], .28), a + .85, .05, .5); X.add(whistle(N['A5'], .34), a + 1.15, .05, .5)
a, b = at('s_suspect'); [X.add(pop(260 + 14 * i), a + .02 + .03 * i, .06, (-.6, 0, .6)[i % 3]) for i in range(15)]; M.add(clar(N['Ds3'], .8), a + .55, .2)
a, b = at('s_noproof'); X.add(swish(.25), a, .14); X.add(flutter(.5, 12), a + .06, .07); X.add(drip(700), three.at(17) + .1, .06)
# ---- the jury, the picture, the book ----
band(at('s_jury')[0], at('s_which')[1] - .05, 'bvs', .95)
a, b = at('s_jury'); X.add(knock(190, .2), a + .04, .34); X.add(knock(190, .2), a + .22, .34); [X.add(pop(300 + 30 * i), jury.at(4) - .26 + .03 * i, .10, -.6 + .24 * i) for i in range(6)]
a, b = at('s_pose'); X.add(shutter(), jury.at(11) - .02, .30); X.add(poof(.6), jury.at(11), .30)
a, b = at('s_which'); X.add(knock(170, .25), a + .24, .26, -.3); X.add(knock(240, .2), a + .55, .16, .4); X.add(ding(N['A5']), jury.at(16), .06)
# ---- what it did ----
a, b = at('s_shadow'); X.add(cluster(49, 1.4), a + .30, .20); X.add(gasp(.35), a + .75, .08, -.4); seq(M, a + .3, at('s_cells')[1], notes('A2:1 -:1 E2:1 -:1'), Q, ub, .42)
a, b = at('s_cells'); X.add(brakes(.3, 900), work.at(12) - .30, .03); X.add(clank(150, 1.6), work.at(12) - .02, .42); X.add(clunk(110, .8), work.at(12) - .02, .28); X.add(keyring(.4), work.at(12) + .25, .07, .5)
band(at('s_machine')[0], at('s_machine')[1] - .06, 'bcsi', 1.0); a, b = at('s_machine'); X.add(steps(7, .28, 900), a + .06, .22); X.add(knock(320, .2), a + .55, .24, .5)
# ---- number four ----
a, b = at('s_dark4'); X.add(mains(b - a, 60, .5), a, .05); [X.add(tick(900), a + .16 + .33 * i, .10) for i in range(3)]; q = four.at(4); X.add(clunk(260, .5), q - .02, .26); X.add(motor(b - q + .1, 16, 24, .6), q, .24)
a, b = at('s_car'); X.add(motor(b - a, 26, 24, .6) * adsr(b - a, .03, .1), a, .24); X.add(horn(.34), a + .74, .13); X.add(horn(.24), a + 1.12, .11) if b - a > 1.4 else None
a, b = at('s_map'); band(a, at('s_court')[0] - .10, 'bcvs', 1.0); X.add(motor(b - a, 30, 38, .5) * adsr(b - a, .05, .1), a, .12); X.add(scribble(b - a - .5), a + .2, .10)
a, b = at('s_cross'); X.add(pass_by(1.4), a + .15, .16); X.add(motor(b - a, 38, 44, .5) * adsr(b - a, .05, .1), a, .15); X.add(thump(80), a + .95, .34); X.add(thump(72), a + 1.10, .30)
a, b = at('s_federal'); X.add(stamp_(), ln.at(18) + .06, .50); X.add(clack(.6, gap=.12), a + .05, .10)
a, b = at('s_agents'); X.add(siren(b - a, 420, 800, 1.6) * adsr(b - a, .15, .3), a, .05); X.add(steps(9, .24, 800), a + .02, .22); X.add(steps(8, .25, 1000), a + .12, .14, .5)
# ---- the trial that never came: no band, one clarinet ----
a, b = at('s_court'); M.add(clar(N['A2'], 2.4), a + .05, .20); M.add(clar(N['C3'], 2.2), at('s_officer')[0] + .35, .17, .2); X.add(bell(N['A3'], 2.4), at('s_officer')[0] + .10, .10)
a, b = at('s_summer'); M.add(clar(N['F2'], 1.9), a + .05, .18); X.add(rub(.35, 300, 1800), a + .15, .10); X.add(mains(b - a, 60, .8), a, .035)
a, b = at('s_never'); X.add(clunk(200, .5), a + .02, .16); X.add(stamp_(), cost.at(20) + .06, .42); M.add(clar(N['E2'], 1.3), a + .1, .16)
# ---- the end ----
band(at('s_argue')[0], at('s_opened')[1] - .04, 'bvs', 1.0); a, b = at('s_argue'); X.add(mumble(1.0, 150, 3), a + .1, .05, -.5); X.add(mumble(1.0, 190, 5), a + .3, .05, .5); X.add(glass(1700, .6), a + .75, .05)
X.add(knock(300, .2), end.at(6), .34); X.add(clank(520, .6), end.at(8), .16)
a, b = at('s_opened'); X.add(woodcreak(.5, seed=31), a + .06, .22); X.add(steps(2, .22, 1300), a + .7, .12)
a, b = at('s_hunt'); X.add(motor(b - a, 26, 46, .6) * adsr(b - a, .03, .08), a, .24); [X.add(horn(.22), a + .25 + .22 * i, .05, (-.6, .6, -.3, .4)[i]) for i in range(4)]; X.add(siren(b - a, 420, 800, 1.2) * adsr(b - a, .1, .1), a, .05); M.add(upright(N['A2'], .5), a + .02, .44); M.add(upright(N['E3'], .5), a + .31, .40)
clear_words(E, V, M, X, B, music=.80, more={'hook': 10, 'end': 10, 'cost': 9, 'line': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs03', V, M, X, B, music=.80)
