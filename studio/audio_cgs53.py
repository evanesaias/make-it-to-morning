from cg_sound import *
import cgs53 as E
# A sneaking tune in D minor, played on what is lying about in a cell: a plucked bass and a low clarinet, with a drip that keeps the time. After every escape somebody hammers. In Tokyo the same tune is in D major, and nobody hammers.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); Q = .30
hook, who, one, two, soup, three, four, hero, last, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
BM = notes('D2:1 A2:1 F2:1 A2:1 D2:1 A2:1 E2:1 A2:1 As1:1 F2:1 D2:1 F2:1 A1:1 E2:1 Cs2:1 E2:1'); TM = notes('D3:.5 -:.5 F3:.5 G3:.5 A3:1 -:1 As3:.5 A3:.5 G3:.5 E3:.5 F3:1 -:1 D3:.5 -:.5 F3:.5 As3:.5 A3:1 G3:1 E3:1 Cs3:1 D3:1 -:1')
BJ = notes('D2:1 A2:1 Fs2:1 A2:1 G2:1 D3:1 A2:1 E2:1'); TJ = notes('D3:.5 -:.5 Fs3:.5 G3:.5 A3:1 -:1 B3:.5 A3:.5 G3:.5 E3:.5 Fs3:1 -:1')
def band(a, b, w='bcsk', g=1.0, major=False, beat=Q):
    if 'b' in w: seq(M, a, b, BJ if major else BM, beat, lambda f, d: pluckb(f, .45), .21 * g)
    if 'c' in w: seq(M, a, b, TJ if major else TM, beat, clar, .20 * g, -.25)
    if 'a' in w: seq(M, a, b, notes('-:.5 A3+D4+Fs4:.5' if major else '-:.5 A3+D4+F4:.5'), beat, lambda f, d: accord(f, d * .8), .13 * g, .3)
    n = 0; t = a
    while t < b - .12:
        if 's' in w and n % 2: M.add(fsnap(), t, .10 * g, .3)
        if 'k' in w: X.add(plip(980 + 180 * (n % 3), 1.0), t + beat / 2, .07 * g, .4 * (-1) ** n)
        t += beat; n += 1
def hammer(t, n=3, gap=.21, g=1.0): [X.add(knock(300, .18), t + gap * i, .30 * g, .1) or X.add(clank(1500, .2), t + gap * i, .035 * g, .1) for i in range(n)]
def ps(k, i): return k.at(i) - .04
# ---- soup on iron ----
a, b = at('s_drip'); band(.04, b - .06, 'bck', .95); [X.add(plip(900 + 120 * (i % 4)), a + .06 + .175 * i, .16, .1) for i in range(11)]; X.add(sizzle(b - a - .1) if 0 else filt(white(b - a), [2500, 7000], 'band') * adsr(b - a, .3, .2), a, .02)
a, b = at('s_break'); X.add(clank(260, 1.0), a + .22, .34); X.add(chain(.5), a + .26, .26, .2); X.add(whoosh(.35), a + .2, .14); M.add(cluster(73.4, 1.2), a + .22, .13); [X.add(clank(900 + 300 * i, .3), a + .7 + .13 * i, .05, .5 * (-1) ** i) for i in range(4)]
# ---- who ----
a, b = at('s_him'); X.add(swish(), a, .2); band(a, at('s_board')[0], 'bcs'); X.add(clank(420, .5), a + .1, .06, -.4)
a, b = at('s_board'); X.add(swish(), a, .2); band(a, b, 'b', .9); hammer(a + .24, 3, .45, .8)
# ---- 1936 ----
a, b = at('s_wire'); X.add(swish(), a, .2); band(a, b - .1, 'bck', .9); [X.add(scribble(.12, 4 + i), a + .5 + .33 * i, .07, .3) for i in range(5)]; X.add(clunk(420, .3), one.t0 + (one.at(9) - one.t0) + .10, .26); X.add(clank(1400, .3), one.at(9) + .13, .06)
a, b = at('s_fix1'); X.add(swish(), a, .2); hammer(a + .18, 3, .17, 1.0); band(a + .55, b, 'b', .9); X.add(chain(.35), ps(one, 18), .16)
# ---- 1942 ----
a, b = at('s_climb'); X.add(swish(), a, .2); X.add(chain(.4), a + .25, .16, -.4); band(a, at('s_sky')[1] - .05, 'bcs', .95); [X.add(under(tap_ if 0 else knock(210, .1), 1600), two.at(5) - .1 + .24 * i, .16, .3 * (-1) ** i) for i in range(6)]
a, b = at('s_sky'); X.add(filt(white(b - a), [900, 6500], 'band') * adsr(b - a, .1, .2), a, .045); X.add(creak(.5, 190, 260, 4), a + .05, .10, .4); X.add(whoosh(.4), a + .5, .10)
a, b = at('s_fix2'); X.add(splat(), a, .2); hammer(a + .30, 3, .17, 1.0); band(a + .7, b, 'b', .9); wd = b - a; X.add(filt(white(wd), [250, 1100], 'band') * adsr(wd, .3, .3) * (.6 + .4 * np.sin(2 * np.pi * .8 * T(wd))), a, .07); X.add(pop(420), ps(two, 16), .10, .4)
a, b = at('s_fix3'); hammer(a + .18, 4, .17, 1.0); band(a + .75, b, 'b', .9); X.add(clunk(150, .8), a + .95, .20)
# ---- the soup ----
a, b = at('s_feed'); X.add(swish(), a, .2); band(a, at('s_days')[1] - .1, 'bcsk', 1.0); X.add(dishes(.3, 4, 3), a + .2, .05, .2); [X.add(plip(1000), a + .3 + .5 * i, .12) for i in range(3)]
a, b = at('s_salt'); X.add(stamp_(), ps(soup, 8), .26); [X.add(glass(1800 + 260 * (i % 5), .3), a + .05 + .06 * i, .025, .5 * (-1) ** i) for i in range(12)]
a, b = at('s_hatch'); [X.add(plip(850 + 100 * (i % 3)), a + .1 + .19 * i, .13, -.1) for i in range(10)]
a, b = at('s_days'); k = (soup.at(25) - a) / 24; [X.add(tick(1700 if i % 5 else 1200), a + k * i, .07, .3) for i in range(24)]; X.add(creak(.7, 120, 80, 5), soup.at(25), .14); X.add(stamp_(), ps(soup, 28), .26)
# ---- 1944 ----
a, b = at('s_pop'); X.add(splat(), a, .2); wd = b - a; X.add(heartbeat(), a + .3, .20); X.add(heartbeat(), a + 1.0, .20); seq(M, a + .1, three.at(6) - .1, notes('D2:2 Ds2:2'), Q, lambda f, d: pluckb(f, .7), .22); q = ps(three, 6); X.add(cork(), q, .34, -.4); X.add(cork(), q + .10, .34, .4); X.add(bones(4), q + .02, .16)
a, b = at('s_slide'); X.add(rub(.9, 200, 1700), a + .05, .26); X.add(slide_whistle(620, 300, .8), a + .15, .025); X.add(clank(520, .5), a + 1.1, .08, .4); band(a, b, 'b', .9)
# ---- 1947 ----
a, b = at('s_new'); X.add(swish(), a, .2); band(a, at('s_dig')[1] - .05, 'bcs', .95); X.add(clunk(110, 1.0), a + .15, .22)
a, b = at('s_dig'); [X.add(scrape_snow(.22, i), a + .1 + .285 * i, .20, .2) for i in range(5)]; X.add(snoring(.6), a + .5, .05, -.5)
# ---- no hero ----
a, b = at('s_nohero'); X.add(swish(), a, .2); [M.add(clar(N[k], .8), a + .1 + .75 * i, .16) for i, k in enumerate(('D3', 'Cs3', 'C3'))]; X.add(scribble(.25), ps(hero, 2), .20)
a, b = at('s_farm'); wd = b - a; X.add(filt(white(wd), [200, 900], 'band') * adsr(wd, .3, .5), a, .05); M.add(clar(N['A2'], wd - .1), a + .05, .15); X.add(crickets(wd), a, .02)
# ---- number five ----
a, b = at('s_tokyo'); X.add(splat(), a, .16); band(a + .05, at('s_four')[0] - .05, 'bca', .95, True, .28)
a, b = at('s_plain'); X.add(swish(), a, .16); X.add(dishes(.3, 5, 4), a + .5, .06, .3)
a, b = at('s_open'); X.add(creak(.6, 150, 230, 3), a, .14); X.add(ding(1174.7), ps(last, 28), .10); [X.add(chirps(i + 3, 3500, 4), a + .8 + 1.0 * i, .05, .4) for i in range(2)]
# ---- the end ----
a, b = at('s_four'); X.add(swish(), a, .2); [X.add(stamp_(), a + .22 + .30 * i, .26, .3 * (-1) ** i) for i in range(4)]; seq(M, a, b - .1, notes('D2:1 As1:1 A1:1 A1:1'), Q, lambda f, d: pluckb(f, .5), .22)
a, b = at('s_fifth'); X.add(swish(), a, .16); [M.add(accord([N[z] for z in k], .9), a + .15 + .62 * i, .13) for i, k in enumerate((('G3', 'B3', 'D4'), ('A3', 'Cs4', 'E4')))]; M.add(accord([N['D3'], N['Fs3'], N['A3'], N['D4']], .7), end.t1 + .02, .18); M.add(pluckb(N['D2'], .8), end.t1 + .02, .26); [X.add(plip(900 + 150 * i), end.t1 + .22 + .16 * i, .13) for i in range(3)]
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 11, 'three': 9, 'hero': 10, 'last': 10, 'soup': 9, 'two': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'cgs53', V, M, X, B, music=.88)
