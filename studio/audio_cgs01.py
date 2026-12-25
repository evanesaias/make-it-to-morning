from cg_sound import *
import cgs01 as E
# A sly little waltz in D minor. Four hooks are four notes (D F A Cs); each hook adds one player: bass, clarinet, accordion, snaps. The fourth stops the band.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, each, one, two, three, four, who, cost, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]; Q = .27
BASS = notes('D2:3 A2:3 G2:3 D2:3 As1:3 F2:3 A1:3 A1:2 Cs2:1'); CH = notes('-:1 F3+A3+D4:1 F3+A3+D4:1 -:1 E3+A3+Cs4:1 E3+A3+Cs4:1 -:1 G3+As3+D4:1 G3+As3+D4:1 -:1 F3+A3+D4:1 F3+A3+D4:1 -:1 F3+As3+D4:1 F3+As3+D4:1 -:1 F3+A3+C4:1 F3+A3+C4:1 -:1 E3+G3+Cs4:1 E3+G3+Cs4:1 -:1 E3+G3+A3:1 -:1')
TUNE = notes('D4:1.5 Cs4:.5 D4:1 F4:2 E4:1 D4:1 As3:1 G3:1 A3:3 D4:1.5 E4:.5 F4:1 A4:2 F4:1 E4:1 Cs4:1 E4:1 A3:2 -:1'); SN = notes('-:1 -:1 D2:1'); HK = [N[k] for k in ('D4', 'F4', 'A4', 'Cs5')]
def band(a, b, who_='bcas', g=1.0, beat=Q):
    if 'b' in who_: seq(M, a, b, BASS, beat, lambda f, d: pluckb(f, .55), .40 * g)
    if 'c' in who_: seq(M, a, b, TUNE, beat, clar, .20 * g, -.25)
    if 'a' in who_: seq(M, a, b, CH, beat, lambda f, d: accord(f, d * .7), .20 * g, .3)
    if 's' in who_: seq(M, a, b, SN, beat, lambda f, d: fsnap(), .16 * g, .4); seq(M, a, b, notes('-:1 D2:1 D2:1'), beat, lambda f, d: brushk(), .10 * g, -.4)
def drop(k):
    a, b = at(k); i = ('s_door', 's_wall', 's_print', 's_visit').index(k); X.add(clunk(330, .3), a + .20, .05); M.add(reverb(clar(HK[i], .7) + pluckb(HK[i] / 4, .7), 1.2, .4, 4000, .3), a + .20, .30)
# ---- the hooks ----
band(.03, at('s_ghost')[0], 'bcas', .9); w = by_shot(E, dict(s_queue=1, s_hooks=.6, s_late=1.3, s_again=1)); r = crowd(TOT, 3)[:n]
for ch in (0, 1): B.b[:, ch] += w * (r if ch else np.roll(r, SR // 3)) * .07
a, b = at('s_hooks'); X.add(splat(), a + .1, .22)
a, b = at('s_ghost'); X.add(ding(N['A5']), a + .02, .05); X.add(whoosh(.30), a + .34, .25); X.add(stamp_(), a + .56, .40); X.add(cluster(55, 1.3), a + .5, .28)
a, b = at('s_tags'); [(X.add(clank(880 + 60 * i, .4), a + .30 + .22 * i, .07, -.4 + .27 * i), M.add(clar(HK[i], .30), a + .26 + .22 * i, .20, -.2)) for i in range(4)]; X.add(swish(.3), each.at(14) - .1, .3, .6); X.add(steps(2, .22, 1200), each.at(16), .10, .4)
# ---- one: the door ----
drop('s_door'); band(at('s_closed')[0], at('s_knob')[0], 'b', 1.0)
a, b = at('s_closed'); [X.add(bird(3000 + 300 * i, i + 1), a + .2 + .7 * i, .035, .5 * (-1) ** i) for i in range(2)]; X.add(woodcreak(.6), a + .1, .10); X.add(clank(300, .8), one.at(8) - .1, .10)
a, b = at('s_lift'); X.add(jingle(.2), a + .55, .06); X.add(woodcreak(.5, seed=31), a + .75, .16)
a, b = at('s_plan'); X.add(scribble(.9), a + .05, .16); X.add(stamp_(), a + .74 * (b - a), .42)
a, b = at('s_knob'); [X.add(clack_, a + .06 + .20 * i, .16) for i, clack_ in enumerate((clunk(420, .3), clunk(390, .3), clunk(430, .3)))]; X.add(pop(300), a + .62, .22); X.add(clunk(150, .7), one.at(32) - .12, .30)
a, b = at('s_plumber'); band(a, at('s_wall')[0], 'bc', .9); X.add(steps(3, .26, 1000), a, .20, -.6); X.add(clank(520, .4), a + .3, .06, -.6)
a, b = at('s_out'); X.add(woodcreak(.45, seed=77), a + .06, .22); X.add(ding(N['D5']), a + .34, .07)
# ---- two: the wall ----
drop('s_wall'); band(at('s_shrug')[0], at('s_isnt')[0] - .04, 'bca', .95)
a, b = at('s_shrug'); X.add(pop(330), a + .55, .20)
a, b = at('s_photo'); X.add(under(poof(.5), 3000), a + .95, .35, .3); X.add(shutter(), a + .93, .14, .3)
a, b = at('s_isnt'); X.add(stamp_(), a + .06, .30)
a, b = at('s_day'); [X.add(tick(1500 if i % 2 else 1250), a + .05 + .125 * i, .10, .2) for i in range(int((b - a) / .125))]; M.add(clar(N['Cs3'], 1.9), a + .1, .14); X.add(bell(N['D4'], 1.4), b - .42, .10)
# ---- three: the print ----
drop('s_print'); band(at('s_glass')[0], at('s_half')[0], 'bcas', .85)
a, b = at('s_glass'); X.add(glass(1700, .8), a + .5, .05); X.add(swish(.4), a + .1, .15)
a, b = at('s_card'); X.add(paper_ := filt(white(.25), [1400, 7000], 'band') * adsr(.25, .02, .18), a, .20); X.add(stamp_(), three.at(14) - .02, .42)
a, b = at('s_files'); [X.add(rub(.22, 200, 1400), a + .15 + .42 * i, .16, (-.5, .5, 0, -.3, .4)[i % 5]) for i in range(5)]; [X.add(filt(knock(170, .12), 1200), a + .36 + .42 * i, .20, (-.5, .5, 0, -.3, .4)[i % 5]) for i in range(5)]
a, b = at('s_half'); [X.add(tick(1500 if i % 2 else 1250), a + .1 + .20 * i, .11) for i in range(int((b - a) / .20))]; seq(M, a, b - .1, notes('D2:3 A1:3'), Q, lambda f, d: pluckb(f, .55), .36); X.add(ding(N['D5']), three.at(34) - .05, .10)
# ---- four: the visit ----
drop('s_visit'); a, b = at('s_street'); seq(M, a, at('s_there')[0] - .35, notes('D2:1 -:1 -:1 D2:1 -:1 Cs2:1'), Q, lambda f, d: pluckb(f, .5), .36); seq(M, a, at('s_there')[0] - .4, SN, Q, lambda f, d: fsnap(), .14, .4); X.add(steps(6, .29, 1100), a + .05, .22, -.4)
a, b = at('s_ask'); X.add(knock(210, .18), a - .04, .22); X.add(scribble(.7), a + .22, .13, -.4); X.add(steps(3, .25, 900), four.at(16) - .02, .16, -.6); X.add(doorslam(.5), b - .20, .18, -.7)
a, b = at('s_there'); X.add(cluster(49, 1.7), a + .04, .55); X.add(whoosh(.3), a + .02, .2); M.add(clar(N['Cs3'], 1.2), a + .1, .22)
# ---- who caught him ----
a, b = at('s_mirror'); X.add(splat(), a + .02, .3); seq(M, a + .1, who.at(5) - .16, notes('D4:1 -:1 D4:1 -:1'), Q, lambda f, d: clar(f, .16), .20, -.2); X.add(pop(300), a + .30, .15); X.add(swish(.25), who.at(5) - .16, .25); X.add(stamp_(), who.at(5) + .14, .42)
band(at('s_map')[0], at('s_call')[1] - .1, 'bcas', .95, .25)
a, b = at('s_map'); X.add(scribble(.8), a + .2, .12); X.add(trainhorn(.5), a + .1, .035, -.5); X.add(clack(b - a - .1, gap=.32), a + .1, .10)
a, b = at('s_offer'); X.add(whoosh(.35, False), a + .12, .20); X.add(ding(N['A5']), a + .46, .06); X.add(gasp(.35), a + .55, .06, .5)
a, b = at('s_call'); X.add(swish(.25), a + .14, .22); [X.add(clank(1500, .3), a + .55 + .16 * i, .14, .4 * (-1) ** i) for i in range(2)]
a, b = at('s_jail'); X.add(clank(210, 1.2), a + .05, .32); M.add(clar(N['D3'], 1.3), a + .1, .18)
a, b = at('s_boss'); M.add(clar(N['As2'], 1.4), a + .05, .18); X.add(steps(3, .42, 800), a + .1, .22); X.add(clunk(120, .5), b - .28, .16, .5)
# ---- the end ----
a, b = at('s_mask'); X.add(splat(), a + .03, .3); [X.add(filt(white(.12), [1200, 6000], 'band') * adsr(.12, .01, .08), a + .52 + .13 * i, .28, .4 * (-1) ** i) for i in range(2)]
a, b = at('s_chain'); [(M.add(clar(HK[i], .22), a + .20 + .28 * i, .22, -.5 + .33 * i), X.add(pop(330 + 50 * i), a + .24 + .28 * i, .12, -.5 + .33 * i)) for i in range(4)]
a, b = at('s_late'); band(a, TOT - .06, 'bcas', 1.0); [X.add(steps(8, .17, 1000), a + .05 + .04 * k, .12, .7 * (-1) ** k) for k in range(3)]; X.add(stamp_(), end.at(20) + .06, .30)
clear_words(E, V, M, X, B, music=.80, more={'hook': 10, 'end': 10, 'four': 10, 'who': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs01', V, M, X, B, music=.80)
