from dd_sound import *
import dds06 as E
# A galop of our own for a steam organ and a tuba, in G. When the police are asked, the same notes walk on tiptoe in G minor (plucked strings, a clock), and at the very end the organ laughs once.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, night, won, next_, riot, court, ladder_, lodge, sack, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
def organ(f, d): t = T(d); v = 1 + .006 * np.sin(2 * np.pi * 6 * t); ph = 2 * np.pi * np.cumsum(f * v) / SR; return (np.sin(ph) + .55 * np.sin(2 * ph) + .3 * np.sin(3 * ph) + .12 * np.sin(4 * ph) + .05 * filt(white(d), [2000, 6000], 'band')) * adsr(d, .012, .03) * .5
GA = notes('G5:.5 Fs5:.5 G5:.5 A5:.5 B5:1 D5:1 E5:.5 Ds5:.5 E5:.5 G5:.5 D5:1 B4:1 C5:.5 B4:.5 C5:.5 E5:.5 A5:1 G5:.5 Fs5:.5 G5:.5 D5:.5 E5:.5 Fs5:.5 G5:1 -:1')
GB = notes('G2:1 D3:1 G2:1 D3:1 C3:1 G2:1 G2:1 D3:1 C3:1 E3:1 D3:1 Fs3:1 G2:1 D3:1 G2:1 D3:1')
MI = notes('G4:.5 Fs4:.5 G4:.5 A4:.5 As4:1 D4:1 Ds4:.5 D4:.5 Ds4:.5 G4:.5 D4:1 -:1'); MB = notes('G2:1 -:1 D3:1 -:1 Ds3:1 -:1 D3:1 -:1')
def galop(a, b, g=1.0, beat=.27):
    seq(M, a, b, GA, beat, lambda f, d: organ(f, d * .92), .13 * g, .2); seq(M, a, b, GB, beat, lambda f, d: tuba(f, .24), .24 * g, -.15)
    t, n = a, 0
    while t < b - .1: M.add(under(tap(900), 5000) if n % 2 else drum(80, .22), t, (.05 if n % 2 else .13) * g); t += beat; n += 1
def tiptoe(a, b, g=1.0, beat=.38): seq(M, a, b, MI, beat, lambda f, d: pizz(f, .45), .27 * g, .2); seq(M, a, b, MB, beat, lambda f, d: bassoon(f, .22), .13 * g, -.15)
def fire_(a, b, g=1.0): d = b - a; x = housefire(d, 93 + int(a)); B.add(x / np.abs(x).max() * adsr(d, .15, .15), a, .20 * g)
def mob(a, b, g=1.0): d = b - a; x = crowd(d, 6 + int(a)); X.add(x / np.abs(x).max(), a, .10 * g)
def drop_(q, g=1.0, p=0): X.add(under(thump(66), 700), q, .5 * g, p); X.add(tap(150), q, .3 * g, p)
def steps_(a, b, g=1.0, per=.17): [X.add(tap(170 + 24 * (i % 3)), a + .08 + per * i, .08 * g, .4 * (-1) ** i) for i in range(int((b - a - .15) / per))]
# ---- the circus burns ----
a, b = at('s_fire'); fire_(a, b, 1.2); mob(a, b, .8); galop(.02, at('s_police')[0] - .04, .9); X.add(whoosh(.5), .10, .12)
a, b = at('s_clowns'); X.add(paper(.2), a, .12); X.add(honk(466, .16), a + .55, .11, -.3); X.add(honk(622, .20), a + .78, .11, .3); X.add(tap(230), a + .5, .2)
a, b = at('s_police'); fire_(a, at('s_nobody')[1], .8); tiptoe(a + .05, at('s_house')[0] - .05, .9); X.add(tap(200), a, .22)
a, b = at('s_nobody'); [X.add(tap(260 + 30 * i), a + .16 + .05 * i, .26, -.4 + .4 * i) for i in range(3)]
# ---- the night before ----
a, b = at('s_house'); X.add(paper(.26), a, .2); B.add(crickets(at('s_queue')[1] - a, 4, 4), a, .035); tiptoe(a + .08, at('s_hat')[0] - .04, .9, .34); steps_(a, b); X.add(squeaky(.18, 1500), a + 1.4, .035, -.4); X.add(squeaky(.18, 1350), a + 2.0, .035)
a, b = at('s_company'); steps_(a, b, 1.3, .15); X.add(clank(520, .4), a + .5, .06, .3)
a, b = at('s_hat'); [X.add(under(thump(90 + 20 * (i % 3)), 1100), a + .08 + .21 * i, .20, .4 * (-1) ** i) for i in range(9)]; X.add(dishes(.8, 18, 5), a + .4, .12); X.add(honk(392, .14), a + 1.0, .08); X.add(boing(220, .5), night.at(23), .05); galop(a, b, .7, .25)
a, b = at('s_queue'); X.add(tap(230), a + .02, .24); X.add(under(thump(80), 900), a + .22, .3); X.add(harrumph(), a + .7, .10, .3) if 'harrumph' in globals() else X.add(bassoon(N['D3'], .3), a + .75, .10)
# ---- who won ----
a, b = at('s_who'); X.add(paper(.26), a, .2); tiptoe(a + .05, at('s_finish')[0] - .05, .85); X.add(scribble(.25), won.at(4), .14); X.add(scribble(.25), a + 1.2, .12)
a, b = at('s_finish'); X.add(tap(210), a, .2); q = won.at(10) - .1; X.add(ding(N['D6']) + .8 * ding(N['G6']), q + .05, .12); [M.add(organ(N[k], .9), q + .02, .09) for k in ('G4', 'B4', 'D5', 'G5')]; M.add(tuba(N['G2'], .8), q + .02, .30); [X.add(chirps(3 + i, 3300, 3), a + .3 + .7 * i, .04, .6 * (-1) ** i) for i in range(3)]; X.add(crowd(.9, 4) * .4, q + .1, .12)
# ---- the thirteenth ----
a, b = at('s_march'); X.add(paper(.26), a, .2); steps_(a, b, 1.7, .175); mob(a, b, .5); [M.add(drum(70, .3), a + .05 + .35 * i, .26) for i in range(int((b - a - .1) / .35))]; seq(M, a + .05, b, notes('G3:1 G3:.5 G3:.5 As3:1 G3:1 D3:1 D3:.5 D3:.5 G3:2'), .35, lambda f, d: bassoon(f, min(d, .32)), .16); X.add(clank(880, .5), next_.at(9) - .02, .07, .3)
a, b = at('s_notout'); X.add(tap(170), a, .3); X.add(plip(900), a + .5, .07, -.3); X.add(stamp_(), a + .27, .26); X.add(drip(760), a + 1.3, .08, -.3)
# ---- the riot ----
a, b = at('s_wagons'); X.add(paper(.2), a, .1); galop(a + .02, at('s_phew')[0], 1.0, .235); mob(a, at('s_phew')[1], 1.0); X.add(creak(.5, 240, 420), a + .2, .14, -.3); drop_(a + .70, 1.1, -.3); X.add(dishes(.8, 20, 7), a + .72, .16, -.3)
a, b = at('s_top'); X.add(whoosh(.8), riot.at(6) - .1, .22); X.add(tear(.6), riot.at(6), .10); drop_(riot.at(6) + .5, .8); fire_(riot.at(8), b, 1.3)
a, b = at('s_lake'); steps_(riot.at(11), b, 1.2, .115); [X.add(splashing(1.0, 1.0, 2 + i), a + q, .26, .1 + .2 * i) for i, q in enumerate((.45, .90, 1.32, 1.74))]; X.add(honk(523, .13), a + .5, .06)
a, b = at('s_mayor'); fire_(a, at('s_phew')[1], .7); [X.add(squeak(.12, 700 + 60 * i), riot.at(23) + .10 * i, .035) for i in range(4)]; X.add(whoosh(.2), riot.at(25) + .1, .14); X.add(clank(1040, .5), riot.at(25) + .25, .08)
a, b = at('s_phew'); [M.add(pizz(N[k], .5), a + .1 + .30 * i, .30) for i, k in enumerate(('D4', 'Cs4', 'C4', 'B3', 'As3'))]; X.add(small_yawn(.5), a + 1.2, .05, -.2)
# ---- the parade ----
a, b = at('s_seventeen'); X.add(paper(.26), a, .2); [X.add(tap(180 + 12 * i), a + .05 * i + .07, .12, -.5 + .06 * i) for i in range(17)]; [M.add(pizz(N[k], .6), a + .9 + .38 * i, .28) for i, k in enumerate(('G3', 'Fs3', 'F3'))]
a, b = at('s_ask'); [X.add(knock(300, .16), a + .05 + .2 * i, .38) for i in range(2)]; TI = [X.add(tick(1500 if i % 2 else 1250), a + .5 + .38 * i, .08, .3) for i in range(40) if a + .5 + .38 * i < ladder_.t0]; tiptoe(a + .45, at('s_ladder')[0] - .10, .85)
for k, q in (('s_axeman', court.at(16)), ('s_ladderman', court.at(25))): X.add(stamp_(), q - .04, .20); X.add(paper(.2), at(k)[0], .14); X.add(clank(1200 if k == 's_axeman' else 420, .4), at(k)[0] + .2, .05, .3)
a, b = at('s_ladder'); X.add(paper(.2), a, .12); X.add(tap(330), ladder_.t1 + .10, .20); X.add(chirps(5, 3300, 4), ladder_.t1 + .22, .05, .5)
# ---- brothers ----
a, b = at('s_bro'); X.add(paper(.26), a, .2); seq(M, a + .05, b - .05, GA, .36, lambda f, d: organ(f / 2, d * .95), .10, .2); seq(M, a + .05, b - .05, GB, .36, lambda f, d: tuba(f, .3), .20, -.15); [X.add(paper(.12), lodge.at(11) - .12 + .09 * i, .10, -.4 + .26 * i) for i in range(4)]; X.add(tap(230), lodge.at(11) + .06, .2)
a, b = at('s_count'); X.add(tap(210), a, .24); q = lodge.at(18) - .1; X.add(lampclick(), q, .24); [X.add(knock(280, .18), q + .55, .35)]; M.add(bassoon(N['G2'], .7), q + .05, .16)
# ---- sacked ----
a, b = at('s_scandal'); [(X.add(paper(.16), a + .30 * i, .20, .2 * (-1) ** i), X.add(tap(200 + 20 * i), a + .30 * i + .14, .28)) for i in range(4)]; [M.add(bassoon(N[k], .28), a + .05 + .30 * i, .13) for i, k in enumerate(('G2', 'Gs2', 'A2', 'As2', 'B2', 'C3', 'Cs3'))]
a, b = at('s_sacked'); q = sack.at(10); X.add(clunk(150, .5), q, .45); X.add(creak(.3, 300, 200), q - .28, .08); [X.add(slide_whistle(900 - 90 * i, 260, .7), q + .10 + .07 * i, .030, -.5 + .33 * i) for i in range(4)]; [drop_(q + .85 + .10 * i, .45, -.4 + .3 * i) for i in range(4)]
a, b = at('s_new'); X.add(paper(.2), a, .1); X.add(tear(.3), sack.at(20) - .1, .16); X.add(chirps(2, 3500, 5), sack.at(20) + .3, .05, -.4); [M.add(pizz(N[k], .6), a + .1 + .3 * i, .28) for i, k in enumerate(('G3', 'B3', 'D4', 'G4', 'B4', 'D5'))]
# ---- the same men ----
a, b = at('s_fifty'); X.add(paper(.26), a, .2); [X.add(pop(330 + 6 * i), a + .02 + .0157 * i, .035, -.5 + .02 * i) for i in range(51)]; X.add(tap(230), end.at(3) - .04, .26); [X.add(pop(500), end.at(3) - .02 + .04 * i, .05) for i in range(3)]; tiptoe(a + .9, end.at(14), .9)
a, b = at('s_tash'); X.add(tap(210), a, .22); X.add(tap(240), end.at(12) - .08, .2); X.add(slide_whistle(620, 300, .45), end.at(14) - .06, .03); X.add(boing(160, .5), end.t1 + .06, .06); [M.add(organ(N[k], d), end.t1 + q, .14) for k, d, q in (('G5', .10, .20), ('D5', .10, .33), ('G4', .22, .46))]; M.add(tuba(N['G2'], .25), end.t1 + .46, .26)
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 10, 'night': 9, 'won': 9, 'next': 9, 'riot': 12, 'court': 9, 'lodge': 9, 'sack': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds06', V, M, X, B, music=.88)
