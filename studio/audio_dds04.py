from dd_sound import *
import dds04 as E
# Two tunes for two floors. Upstairs: high vibes that tick like a machine over the engines. Downstairs: a skipping rhyme on a plucked string. They have the same chords, so they fit on top of each other, until 4:19. After that only the lower one is left, slower.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, up1, dn1, up2, dn2, up3, fall, boom_, after, hens, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
UPN = notes('A4:.5 E5:.5 A4:.5 D5:.5 A4:.5 E5:.5 Fs5:.5 E5:.5 G4:.5 D5:.5 G4:.5 B4:.5 G4:.5 D5:.5 E5:.5 D5:.5'); UB = notes('A2:4 G2:4')
DNN = notes('A3:.5 Cs4:.5 E4:1 Cs4:.5 E4:.5 Fs4:.5 E4:.5 G3:.5 B3:.5 D4:1 B3:.5 D4:.5 E4:.5 D4:.5'); DB = notes('A2:1 E3:1 A2:1 E3:1 G2:1 D3:1 G2:1 D3:1')
def ups(a, b, g=1.0, beat=.40, tick_=True): seq(M, a, b, UPN, beat, lambda f, d: vibes(f, .5, 0), .125 * g, .3); seq(M, a, b, UB, beat, lambda f, d: bassoon(f / 1, min(d, 1.4)), .13 * g)
def dns(a, b, g=1.0, beat=.40): seq(M, a, b, DNN, beat, lambda f, d: string(f, .7, .6, .992), .34 * g, -.25); seq(M, a, b, DB, beat, lambda f, d: pizz(f, .5), .24 * g)
def engines(a, b, g=1.0):
    d = b - a; x = (filt(white(d), [90, 700], 'band') * .9 + filt(white(d), [700, 2600], 'band') * .16 + tone(92, d, (.25, .15))) * adsr(d, .08, .12); B.add(x, a, .11 * g)
def birds(a, b, g=1.0): [X.add(chirps(i + 3, 3400 + 260 * (i % 3), 4), a + .25 + 1.3 * i, .05 * g, .6 * (-1) ** i) for i in range(int((b - a) / 1.3) + 1) if a + .25 + 1.3 * i < b - .5]
# ---- the hook ----
a, b = at('s_fall'); x = whistle(1700, 3.0, 2, .42); X.add(x, a + .05, .035); dns(.04, at('s_ours')[0], .8); X.add(clucks(k=1), hook.at(6) - .0, .035, .6); birds(a, b, .7); X.add(clank(300, .4), a, .0)
a, b = at('s_state'); X.add(tap(250), a + .02, .30); X.add(pop(420), a + .14, .10); a, b = at('s_ours'); X.add(whoosh(.4), a - .06, .16); X.add(stamp_(), a + .32, .30)
# ---- up and down ----
a, b = at('s_up1'); X.add(paper(.26), a, .18); engines(a, at('s_core')[1], 1); ups(a, at('s_play')[0]); X.add(tap(280), up1.at(4) - .06, .24)
a, b = at('s_core'); X.add(tap(260), up1.at(17) - .1, .26); [X.add(tap(150 + 14 * i), up1.at(21) - .1 + .044 * i, .15, .4 * (-1) ** i) for i in range(8)]; X.add(tap(200), up1.at(22) - .1, .30)
a, b = at('s_play'); X.add(paper(.26), a, .18); dns(a, b, 1.1); birds(a, b); engines(a, b, .25)
a, b = at('s_pin'); X.add(paper(.20), a - .20, .10); engines(a, at('s_crawl')[1], .9); ups(a + .5, at('s_crawl')[1]); X.add(tap(270), up2.at(3) - .1, .24); X.add(tap(200), up2.at(11) - .1, .28); [X.add(clank(360 + 30 * (i % 2), .3), up2.at(11) + .06 + .349 * i, .07, -.3) for i in range(4)]
a, b = at('s_crawl'); dns(a, b, .35); [X.add(under(clunk(150, .4), 1500), a + .3 + .4 * i, .10, -.4) for i in range(6)]
a, b = at('s_bored'); X.add(paper(.26), a, .18); [X.add(tick(1500 if i % 2 else 1250), a + .2 + .4 * i, .07, .1) for i in range(6)]; dns(a, b, .8, .52); birds(a, b, .8); engines(a, at('s_move')[1], .25)
a, b = at('s_move'); dns(a, b, 1.1, .36); birds(a, b, .8); X.add(tap(270), dn2.at(8) - .1, .26)
# ---- twelve minutes ----
a, b = at('s_search'); X.add(paper(.26), a, .18); engines(a, at('s_release')[1], .9); ups(a, at('s_jump')[1] - .2, 1); dns(a, b, .4); X.add(tap(270), up3.at(9) - .1, .26); [X.add(under(clunk(170, .3), 1600), a + .5 + .9 * i, .10, -.4) for i in range(3)]
a, b = at('s_jump'); X.add(tap(250), up3.at(13) - .12, .22); X.add(whoosh(.3), up3.at(15) - .02, .10); X.add(jingle(.2), up3.at(18) + .05, .08, .4)
a, b = at('s_release'); X.add(clunk(120, .9), a - .06, .26); X.add(tap(230), up3.at(23) - .12, .24); X.add(tap(190), up3.at(24) - .12, .28)
# ---- the fall ----
a, b = at('s_lands'); engines(a, at('s_hold')[0], 1); q = fall.at(1) + .18; X.add(clunk(80, 1.2), q, .30); X.add(under(thump(52), 600), q, .40); X.add(under(thump(90), 900), fall.at(6) + .36, .40); X.add(boing(150, .5), fall.at(6) + .38, .05)
seq(M, a, fall.at(14) - .1, notes('A2:1 As2:1'), .30, lambda f, d: bassoon(f, .22), .11); a, b = at('s_doors'); X.add(creak(.7, 150, 260, 4), fall.at(13) - .1, .12); X.add(clank(170, .8), fall.at(15), .14); X.add(whoosh(.5), a + .7, .16)
wd = at('s_through')[0] - at('s_hold')[0]; B.add(filt(white(wd + .2), [250, 2600], 'band') * adsr(wd + .2, .08, .2) * (.7 + .3 * np.sin(2 * np.pi * 3 * T(wd + .2))), at('s_hold')[0], .10); [X.add(creak(.25, 300, 360, i), at('s_hold')[0] + .3 + .7 * i, .06) for i in range(2)]
a, b = at('s_through'); X.add(whistle(1500, b - a, 3, .35), a + .02, .055); k = a + (b - a - .1) * .72; X.add(blow(.5, 5, 150, 3200, .06), k, .16); X.add(knock(190, .2), k, .34); X.add(knock(260, .2), k + .07, .26)
# ---- 4:19 ----
a, b = at('s_419'); X.add(tick(1250), a + .02, .10); Q = boom_.t1 + .10; X.add(reverb(blow(1.4, 7, 45, 1500, .22), 2.2, .7, 3000, .5), Q, .42); X.add(under(thump(42), 300), Q, .55); [X.add(filt(tap(150 + 40 * (i % 4)), 1800), Q + .35 + .07 * i, .14, .6 * (-1) ** i) for i in range(7)]
a, b = at('s_crater'); X.add(tap(220), a + .03, .16); dns(at('s_wreck')[0], at('s_feathers')[0], .8, .62); a, b = at('s_wreck'); X.add(creak(.5, 190, 150, 3), a + .3, .08, -.3); X.add(under(knock(200, .2), 1500), b - .25, .24, .3)
a, b = at('s_family'); X.add(tap(270), after.at(13) - .1, .22); a, b = at('s_feathers'); M.add(pizz(N['E3'], .5), a + .05, .16); M.add(pizz(N['A2'], .7), after.t1 + .02, .20)
# ---- the chickens ----
a, b = at('s_claim'); X.add(paper(.26), a, .2); dns(a, at('s_count')[0] - .02, .9, .38); [X.add(scribble(.14), a + .25 + .3 * i, .14, -.3) for i in range(2)]
a, b = at('s_count'); X.add(tap(250), a + .02, .26); [X.add(pop(380 + 50 * i), hens.at(13) - .06 + .03 * i, .07, -.4 + .15 * i) for i in range(6)]; [X.add(pop(440 + 40 * i), hens.at(14) - .06 + .03 * i, .07, -.4 + .1 * i) for i in range(8)]; X.add(clucks(k=1), we(hens, 14) + .04, .10, .3)
a, b = at('s_bodies'); dns(a, hens.at(20) - .1, .8, .38); X.add(clucks(k=2, gap=.2), hens.t1 + .02, .13, -.4)
# ---- lost and found ----
a, b = at('s_radio'); engines(a, b, .9); ups(a, b - .05, .9); X.add(static(.22), a + .05, .12); X.add(static(.14), end.t0 + (end.at(8) - end.t0) + .0, .0); X.add(beeper(.09, 1500), a + .02, .03); X.add(tap(240), end.at(11) - .1, .26); X.add(static(.2), end.words[12][2] + .03, .11)
a, b = at('s_found'); dns(a, TOT - .5, 1, .46); engines(a, b, .3); X.add(under(tap(150), 900), end.at(16) - .1, .28); X.add(chirps(4, 3500, 4), end.t1 + .12, .06, .4)
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 11, 'boom': 12, 'up3': 9, 'fall': 9, 'hens': 9, 'after': 10}); shot_levels(E, V, M, X, B); mixdown(E, 'dds04', V, M, X, B, music=.88)
