from cg_sound import *
import cgs02 as E
# Two worlds. What is only said has a tango in G minor, played by an accordion that is too sure of itself. What is proven has no tune at all: a typewriter, a stamp, footsteps, iron.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, story, piles, key, sheet_, alca, tower, arch, fair, name, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]; Q = .24
BASS = notes('G2:1.5 D3:.5 G2:1 D3:1 C3:1.5 G2:.5 C3:1 Ds3:1 D3:1.5 A2:.5 D3:1 Fs3:1 G2:1.5 D3:.5 G2:1 -:1')
CH = notes('-:1 G3+As3+D4:.5 -:.5 G3+As3+D4:1 -:1 -:1 G3+C4+Ds4:.5 -:.5 G3+C4+Ds4:1 -:1 -:1 Fs3+A3+D4:.5 -:.5 Fs3+A3+D4:1 -:1 -:1 G3+As3+D4:.5 -:.5 G3+As3+D4:1 -:1')
TUNE = notes('D5:.5 Cs5:.5 D5:1.5 As4:.5 G4:1 Ds5:.5 D5:.5 C5:1.5 G4:.5 Ds4:1 A4:.5 As4:.5 C5:.5 A4:.5 Fs4:1 D4:1 As4:1 A4:.5 Fs4:.5 G4:2')
def tango(a, b, who_='bct', g=1.0, beat=Q):
    if 'b' in who_: seq(M, a, b, BASS, beat, lambda f, d: pluckb(f, .45), .36 * g)
    if 'c' in who_: seq(M, a, b, CH, beat, lambda f, d: accord(f, d * .8), .22 * g, .3)
    if 't' in who_: seq(M, a, b, TUNE, beat, lambda f, d: accord((f,), d) * .8 + accord((f / 2,), d) * .5, .17 * g, -.25)
def typing(a, k, g=.09, gap=.085, sd=1):
    r = np.random.default_rng(sd); t = a
    for i in range(k): X.add(click(1900 + 500 * r.random()) + 0 * click(1500) + click(700) * .6, t, g * r.uniform(.7, 1.1), .25); t += gap * r.uniform(.7, 1.5) + (.09 if r.random() < .18 else 0)
def proven(k, t): X.add(stamp_(), t, .34); X.add(thump(58), t, .20)
def tray_(t): X.add(clunk(260, .4), t, .14)
# ---- the hook ----
tango(.03, at('s_receipt')[0] - .04, 'bct', .85); a, b = at('s_tower'); X.add(woodcreak(.5, seed=5), a + .3, .06, .3)
a, b = at('s_says'); r = crowd(b - a, 8); X.add(r, a, .12); [X.add(pop(330 + 60 * i), a + .10 + .16 * i, .13, -.5 + .5 * i) for i in range(3)]
a, b = at('s_receipt'); X.add(swish(.3), a + .02, .30); X.add(filt(white(.3), [1400, 7000], 'band') * adsr(.3, .02, .2), a + .1, .18); M.add(clar(N['G3'], .30), a + .35, .20); M.add(clar(N['Fs3'], .8), a + .70, .20)
# ---- the story: a little theatre ----
a, b = at('s_stage'); X.add(rub(.7, 300, 2600), a + .05, .16); [X.add(knock(190, .16), a + .02 + .14 * i, .18) for i in range(3)]; tango(a + .55, at('s_buys')[1] - .05, 'bct', .82)
a, b = at('s_official'); X.add(poof(.5), a + .75, .22); X.add(ding(N['D5']), a + .95, .05)
a, b = at('s_scrap'); [X.add(clank(250 + 70 * i, .8), story.at(18) + .15 + .24 * i, .12, -.3 + .3 * i) for i in range(3)]; X.add(woodcreak(.8, seed=12), story.at(18), .12)
a, b = at('s_buys'); [X.add(clink(2600 + 260 * i), a + .25 + .07 * i, .10, -.4) for i in range(5)]; X.add(stamp_(), a + .46, .30)
# ---- the trays ----
a, b = at('s_trays'); X.add(splat(), a + .05, .26); tray_(a + .52); tray_(a + .62); X.add(ding(N['G4']), piles.at(6) - .04, .08, -.4); X.add(ding(N['Cs5']), piles.at(7) + .02, .06, .4); seq(X, a + .8, b, notes('G2:1'), .5, lambda f, d: tick(1300), .05)
# ---- proven: no tune, only work ----
a, b = at('s_page1'); X.add(swish(.25), a, .25); proven('s_page1', a + .19); typing(key.at(1) + .1, 13, .10, .10, 2)
a, b = at('s_caught'); [X.add(clunk(500, .25), a + .03 + .05 * i, .16, -.6 + 1.2 * i) for i in range(2)]; X.add(steps(4, .19, 1000), a + .2, .18, -.5); M.add(cluster(49, 1.0), a, .30)
a, b = at('s_locker'); X.add(keyring(.4), a + .15, .10, .4); X.add(clunk(700, .25), a + .62, .14); X.add(clunk(420, .35), a + .82, .18)
a, b = at('s_inside'); X.add(creak(.35, 260, 340, 4), a + .02, .10); X.add(clank(230, .8), a + .28, .16); [X.add(filt(white(.05), [1800, 7000], 'band') * adsr(.05, .005, .03), key.at(17) + .11 * i, .16, .4 * (-1) ** i) for i in range(9)]; X.add(stamp_(), key.at(18) + .08, .28)
a, b = at('s_rope'); X.add(swish(.25), a, .2); proven('s_rope', a + .19); X.add(rub(.8, 200, 1500), a + .60, .16); [X.add(filt(knock(150, .1), 900), a + .75 + .22 * i, .14) for i in range(4)]; w = filt(white(2.6), [250, 900], 'band') * adsr(2.6, .5, .8); X.add(w, a + .4, .045)
a, b = at('s_wipe'); [X.add(squeaky(.16, 1500 + 140 * (i % 2), i + 1), a + .15 + .35 * i, .055, .3) for i in range(5)]; M.add(clar(N['D4'], .22), a + .25, .16); M.add(clar(N['As3'], .22), a + .5, .16); M.add(clar(N['G3'], .5), a + .75, .16)
a, b = at('s_again'); X.add(ticks_ := scribble(sheet_.at(22) - a), a + .02, .14); X.add(clank(190, 1.3), sheet_.at(22) + .10, .30); X.add(doorslam(.6), sheet_.at(22) + .08, .18)
a, b = at('s_years20'); X.add(swish(.25), a, .25); proven('s_years20', a + .19); X.add(bell(N['G3'], 1.8), a + .55, .10)
a, b = at('s_rock'); X.add(foghorn(1.6, 87.3), a, .05); [X.add(splashing(.9, .8, i + 2), a + .1 + .7 * i, .07, .5 * (-1) ** i) for i in range(3)]; X.add(gull(1450, 2, 3), a + .2, .025, .5)
a, b = at('s_300'); X.add(under(poof(.4), 3200), a + .05, .25); X.add(shutter(), a + .04, .16); proven('s_300', alca.at(6) + .02)
# ---- and the tower ----
a, b = at('s_lonely'); X.add(slide_whistle(900, 240, .32), a + .27, .035, .4); X.add(clank(420, 1.0), a + .60, .22, .4); M.add(clar(N['Cs4'], .5), a + .78, .20)
a, b = at('s_book'); X.add(filt(white(.35), [1200, 6500], 'band') * adsr(.35, .05, .2), a + .1, .18); tango(a + .2, at('s_years')[0], 'bt', .55)
a, b = at('s_years'); [X.add(tick(1500 if i % 6 else 1000), a + .25 + 1.3 * i / 36, .09, -.6 + 1.2 * i / 36) for i in range(37)]; X.add(bell(N['G3'], 1.8), a + 1.58, .14); seq(M, a, b - .1, notes('G2:4 Fs2:4'), Q, lambda f, d: pluckb(f, .6), .34)
a, b = at('s_shelves'); X.add(reverb(steps(5, .42, 900), 1.8, .5, 3000, .5), a + .05, .16); M.add(reverb(clar(N['D3'], 1.8), 1.8, .6, 3000, .5), a + .1, .15)
a, b = at('s_nothing'); X.add(rub(.3, 200, 1500), a, .22); X.add(clunk(180, .5), a + .28, .18); X.add(stamp_(), a + .52, .28); M.add(clar(N['Cs3'], .7), a + .5, .16)
a, b = at('s_nobuyer'); X.add(filt(white(.2), [1400, 7000], 'band') * adsr(.2, .02, .15), a + .02, .16); seq(X, a, b, notes('G2:1'), .33, lambda f, d: tick(1300), .05)
# ---- to be fair ----
a, b = at('s_scales'); X.add(clink(1500), a + .05, .08); [X.add(woodcreak(.3, seed=40 + i), a + .1 + .6 * i, .05) for i in range(2)]; seq(M, a, at('s_names')[0] - .15, notes('G2:2 D3:2 Ds3:2 D3:2'), Q, lambda f, d: pluckb(f, .5), .34); seq(M, a + Q, at('s_names')[0] - .3, notes('D4:2 G4:2 Fs4:2 As3:2'), Q, lambda f, d: clar(f, .22), .13, -.3)
a, b = at('s_shame'); X.add(clunk(480, .3), a + .02, .14)
a, b = at('s_names'); X.add(splat(), a + .04, .28); [X.add(filt(white(.14), [1500, 7000], 'band') * adsr(.14, .01, .1), a + .10 + .28 * i, .22, .5 * (-1) ** i) for i in range(4)]; [M.add(pluckb(N[f], .5), a + .12 + .28 * i, .36) for i, f in enumerate(('G2', 'As2', 'Cs3', 'Fs3'))]
# ---- the trick ----
a, b = at('s_trick'); X.add(whoosh(.4), a + .08, .16); M.add(sum(clar(N[f], end.at(5) - a - .1) * .5 for f in ('G3', 'As3', 'Cs4')) * (.6 + .4 * np.sin(2 * np.pi * 9 * T(end.at(5) - a - .1))), a + .1, .14); X.add(whoosh(.45), end.at(5), .32); X.add(poof(.4), end.at(7), .16)
a, b = at('s_story'); [X.add(pop(300 + 40 * i), a + .06 + .075 * i, .10, .4 * (-1) ** i) for i in range(11)]; tango(a + .02, TOT - .06, 'bct', .95)
a, b = at('s_works'); r = mumble(.9, 150, 3); X.add(filt(r, [600, 4000], 'band'), a + .1, .05, -.4)
a, b = at('s_tell'); X.add(ding(N['G5']), a + .36, .05, .4)
clear_words(E, V, M, X, B, music=.80, more={'hook': 11, 'end': 10, 'tower': 10, 'name': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs02', V, M, X, B, music=.80)
