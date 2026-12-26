from dd_sound import *
import dds05 as E
# A school tune for a wooden xylophone and a recorder, in C. A bell for every question. The tune stops at "Pencils down", and after the bang it comes back in A minor, with holes in it, until somebody digs.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, q1, q2, q3, sum_, down, rain, marks, again, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
def wood(f, d=.4): t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / .03) + .12 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / .01)) * np.exp(-t / .16) * adsr(d, .002, .05)
TU = notes('C5:.5 E5:.5 G5:.5 E5:.5 F5:1 D5:1 B4:.5 D5:.5 F5:.5 D5:.5 E5:1 C5:1 A4:.5 C5:.5 E5:.5 C5:.5 D5:.5 E5:.5 F5:.5 D5:.5 G5:.5 F5:.5 E5:.5 D5:.5 C5:1 -:1')
BA = notes('C3:1 G3:1 F3:1 G3:1 G2:1 D3:1 C3:1 G3:1 A2:1 E3:1 D3:1 A3:1 G2:1 B2:1 C3:1 G2:1')
TM = notes('A4:.5 C5:.5 E5:.5 C5:.5 D5:1 -:1 Gs4:.5 B4:.5 D5:.5 B4:.5 C5:1 -:1'); BM = notes('A2:1 E3:1 D3:1 -:1 E2:1 B2:1 A2:1 -:1')
def school(a, b, g=1.0, beat=.34): seq(M, a, b, TU, beat, lambda f, d: wood(f, .4), .20 * g, .22); seq(M, a, b, BA, beat, lambda f, d: pizz(f, .5), .26 * g, -.12)
def oops(a, b, g=1.0, beat=.42): seq(M, a, b, TM, beat, lambda f, d: wood(f, .5), .19 * g, .22); seq(M, a, b, BM, beat, lambda f, d: bassoon(f, .30), .14 * g, -.12)
def sea(a, b, g=1.0): d = b - a; B.add(filt(white(d), [180, 1500], 'band') * adsr(d, .15, .2) * (.55 + .45 * np.sin(2 * np.pi * .33 * T(d) + a)), a, .055 * g)
def gulls(a, b, g=1.0, k=0): [X.add(gull24(3 + i % 2, 41 + i + k), a + .3 + 1.6 * i, .045 * g, .6 * (-1) ** i) for i in range(int((b - a) / 1.6) + 1) if a + .3 + 1.6 * i < b - .6]
def pen_(q, g=.16): X.add(scribble(.22), q, g)
def splat(q, g=.3, p=0): X.add(under(splashing(.5, .6, int(q * 7) % 9 + 1), 1500), q, g, p); X.add(under(thump(75), 600), q, g * 1.1, p)
def qbell(q): X.add(ding(N['G5']) + .6 * ding(N['C6']), q, .11); X.add(tap(260), q - .04, .22)
def crunch_(q, g=1.0): X.add(under(thump(52), 700), q, .8 * g); X.add(clank(240, .7), q + .01, .20 * g); X.add(dishes(.7, 14, 3), q + .03, .16 * g, .3); X.add(splashing(.6, .7, 3), q, .16 * g)
# ---- the slab ----
a, b = at('s_slab'); hit = hook.at(12) + .05; sea(a, b); gulls(a, hit, .6); X.add(slide_whistle(1500, 330, hit - .1), .05, .032); crunch_(hit, .8); X.add(horn(.5), hit + .22, .035, .2); school(hook.at(13) + .3, at('s_whale')[0] - .05, .85)
a, b = at('s_sum'); X.add(paper(.2), a, .16); X.add(pop(420), a + .25, .10); [X.add(tap(210 + 20 * i), a + .32 + .05 * i, .14) for i in range(4)]; X.add(pop(560), a + .62, .10)
# ---- question one ----
a, b = at('s_whale'); X.add(paper(.26), a, .2); qbell(a + .16); sea(a, at('s_smell')[1]); gulls(a + .8, b, .9, 2); school(a + .1, at('s_phone')[0] - .05, .8)
a, b = at('s_smell'); X.add(under(thump(58), 500), q1.at(12), .3); X.add(slide_whistle(300, 420, .7), q1.at(16) + .02, .03); X.add(squeaky(.2, 1300), q1.at(17) - .05, .05, -.3)
a, b = at('s_phone'); [X.add(ding(N['E6']) * (1 if i % 2 else .8) + ding(N['G6']), a + .06 + .055 * i, .035) for i in range(9)]; X.add(clunk(300, .25), q1.at(22) - .05, .22); X.add(tap(230), q1.at(22), .26); school(q1.at(22), b - .06, .9)
# ---- question two ----
a, b = at('s_road'); X.add(paper(.26), a, .2); qbell(a + .16); sea(a, b); school(a + .1, at('s_check')[0], .85); X.add(pop(380), a + .8, .10)
a, b = at('s_equal'); pen_(a + .1); X.add(under(thump(48), 400), q2.at(13) + .06, .55); X.add(tap(120), q2.at(13) + .06, .3)
a, b = at('s_crates'); [X.add(tap(150 + 9 * i), a + .06 * i + .14, .13, -.5 + .05 * i) for i in range(20)]; X.add(stamp_(), a + .36, .16)
# ---- question three ----
a, b = at('s_table'); X.add(paper(.26), a, .2); qbell(a + .16); X.add(gull24(5, 47), q3.at(5) + .08, .07, .3); X.add(clink(2300), q3.at(5) + .3, .06, -.3); X.add(clink(2700), q3.at(6) + .2, .05, .3)
a, b = at('s_plan'); X.add(paper(.2), a, .16); [X.add(pop(330 + 26 * i), q3.at(12) - .06 + .03 * i, .05, -.4 + .09 * i) for i in range(10)]; X.add(gull24(3, 44), q3.at(14) + .1, .05, .3)
# ---- check the sum: only the bass is left ----
a, b = at('s_check'); X.add(paper(.26), a, .2); pen_(sum_.at(5) + .05); seq(M, a + .05, at('s_brush')[0], BA, .40, lambda f, d: pizz(f, .5), .27, -.1); X.add(tap(250), sum_.at(8) - .06, .24); [X.add(tick(1500 if i % 2 else 1250), a + .2 + .4 * i, .05, .3) for i in range(20) if a + .2 + .4 * i < at('s_brush')[0]]
a, b = at('s_shrug'); sea(a, at('s_brush')[1], .8); X.add(boing(170, .5), sum_.at(13) + .02, .05); X.add(tap(240), sum_.at(15), .2)
a, b = at('s_visitor'); X.add(paper(.18), a, .14); X.add(tap(230), sum_.at(20), .2); pen_(sum_.at(26) + .02, .2); pen_(sum_.at(26) + .19, .2)
a, b = at('s_brush'); [X.add(brush(.24, 4), a + .12 + .27 * i, .14, -.2 + .2 * i) for i in range(5)]; X.add(slide_whistle(420, 760, .8), a + .3, .028, .3)
# ---- pencils down ----
a, b = at('s_pencils'); [X.add(knock(620 - 60 * i, .10), a + .16 + .06 * i, .32, -.3 + .3 * i) for i in range(3)]
a, b = at('s_boom'); bang = a + .42; sea(a - .3, bang, .9); X.add(sonic(), bang, .62); X.add(under(thump(38), 300), bang, .5); X.add(filt(white(1.6), [300, 3200], 'band') * adsr(1.6, .02, 1.3), bang + .02, .16)
# ---- it rains ----
r = np.random.default_rng(6); a, b = at('s_rain'); [splat(q, r.uniform(.08, .20), r.uniform(-.7, .7)) for q in np.arange(a - .15, b - .1, .21) + r.uniform(-.06, .06, len(np.arange(a - .15, b - .1, .21)))]; oops(a + .3, at('s_car')[0], .85); sea(a, b, .7)
a, b = at('s_nobody'); splat(a + .35, .18, .3); X.add(drip(700), a + .8, .08, -.3)
a, b = at('s_car'); hit = rain.at(22) + .06; X.add(slide_whistle(1200, 380, hit - a - .02), a, .03); crunch_(hit, .75); X.add(horn(.5), hit + .25, .03, .2)
a, b = at('s_owner'); [M.add(bassoon(N[k], .34), a + .15 + .36 * i, .13) for i, k in enumerate(('E3', 'Ds3', 'D3', 'Cs3'))]; X.add(jingle(.3), rain.at(30), .09, -.3); X.add(tap(200), a, .14)
# ---- the marks ----
a, b = at('s_marks'); X.add(paper(.26), a, .2); [pen_(a + .12 + .26 * i, .22) for i in range(3)]; oops(a + .1, at('s_again')[0] - .1, .8)
a, b = at('s_left'); sea(a, b); X.add(tap(210), marks.at(11) - .06, .24); X.add(drip(620), a + .7, .06)
a, b = at('s_gone'); [X.add(flaps(7, .06, 700), a + .1 + .35 * i, .10, -.3 + .4 * i) for i in range(4)]; X.add(gull24(4, 50), a + .55, .05, .5)
# ---- nine years later ----
a, b = at('s_again'); X.add(paper(.4), a, .22); X.add(tap(230), again.at(1), .22); pen_(again.at(4), .18); [M.add(string(N[k], 1.6, .5, .996), a + .1 + .55 * i, .19) for i, k in enumerate(('A3', 'G3', 'F3', 'E3', 'D3'))]
a, b = at('s_tally'); sea(a, at('s_dug')[1], 1.1); [M.add(string(N[k], 2.6, .4, .997), a + .05 + .8 * i, .18) for i, k in enumerate(('D3', 'A2', 'E3'))]; [X.add(scribble(.05), a + .16 * i, .05) for i in range(8)]
a, b = at('s_dug'); X.add(paper(.2), a, .12); pen_(again.at(17), .2); pen_(again.at(17) + .2, .2); q = again.at(20) - .1; [X.add(scrape_snow(.3, 2 + i), again.t1 - .12 + .26 * i, .13, -.4 + .4 * i) for i in range(3)]; pen_(q + .12, .14); X.add(ding(N['C6']), again.t1 + .1, .10); school(again.t1 + .02, TOT - .9, .8, .38)
# ---- the last lesson ----
a, b = at('s_learn'); X.add(paper(.26), a, .2); pen_(a + .7, .16)
a, b = at('s_there'); sea(a, TOT, .8); X.add(pop(480), end.at(10) + .05, .10, -.3); X.add(tap(250), end.at(12) - .08, .22)
a, b = at('s_parked'); X.add(blip(1250, .08), a + .10, .05); X.add(blip(1250, .08), a + .24, .05); X.add(slide_whistle(1900, 1450, b - a - .1), a + .15, .026)
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 10, 'sum': 11, 'rain': 11, 'marks': 9, 'again': 12, 'q1': 9, 'q2': 9, 'q3': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds05', V, M, X, B, music=.88)
