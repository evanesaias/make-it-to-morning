from dd_sound import *
import dds53 as E
# A lyre in a Greek mode plays a jolly raid. Whenever somebody has eaten the honey the same tune goes soft in the knees: every note bends and the beat limps. Rome marches in on drums and a low reed, and ends in the same limp.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, raid, dose, book, years, rome, free, trap, bees, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
LY = notes('E4:.5 F4:.5 G4:.5 A4:.5 B4:1 A4:.5 G4:.5 F4:.5 E4:.5 D4:.5 E4:.5 F4:1 E4:1'); LB = notes('E2:1 B2:1 E2:1 B2:1 F2:1 C3:1 E2:1 B2:1')
def lyre(f, d): return string(f, max(.5, d), .75, .993)
def dizzy(f, d):
    d = max(.55, d); t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + .035 * np.sin(2 * np.pi * 2.3 * t))) / SR; return sum(np.sin(ph * k) * a for k, a in ((1, 1), (2, .5), (3, .28), (4, .12))) * np.exp(-t / .34) * adsr(d, .006, .08) * .5
def greek(a, b, g=1.0, beat=.36): seq(M, a, b, LY, beat, lyre, .30 * g, .2); seq(M, a, b, LB, beat, lambda f, d: pizz(f, .5), .26 * g, -.15)
def drunk(a, b, g=1.0, beat=.44): seq(M, a, b, LY, beat, dizzy, .20 * g, .2, 1.3); seq(M, a, b, LB, beat, lambda f, d: bassoon(f, .26), .12 * g, -.15)
RM = notes('E3:1 E3:.5 E3:.5 G3:1 E3:1 F3:1 F3:.5 E3:.5 D3:1 E3:1')
def march(a, b, g=1.0, beat=.36):
    seq(M, a, b, RM, beat, lambda f, d: bassoon(f, min(d, .34)), .17 * g)
    n = 0; t = a
    while t < b - .1: M.add(drum(92, .4), t, (.30 if n % 2 == 0 else .16) * g); (M.add(rim() if 0 else tap(420), t + beat / 2, .08 * g) if n % 4 == 3 else None); t += beat; n += 1
def buzzing(d, f=210, g=1.0, seed=1): t = T(d); r = np.random.default_rng(seed); w = f * (1 + .05 * np.sin(2 * np.pi * 1.7 * t + seed)); ph = 2 * np.pi * np.cumsum(w) / SR; return filt(sum(np.sin(ph * k) / k for k in range(1, 7)) * (.75 + .25 * np.sin(2 * np.pi * 23 * t)), 1500) * adsr(d, .1, .15) * g
def birds(a, b, g=1.0): [X.add(chirps(i + 3, 3400 + 260 * (i % 3), 4), a + .25 + 1.4 * i, .05 * g, .6 * (-1) ** i) for i in range(int((b - a) / 1.4) + 1) if a + .25 + 1.4 * i < b - .5]
def fallover(q, size=1.0, pan=0): X.add(whoosh(.22), q + .06, .07 * size, pan); X.add(under(thump(70), 700), q + .33, .42 * size, pan); X.add(tap(170), q + .34, .20 * size, pan)
# ---- they go over ----
a, b = at('s_flop'); [fallover(a + q, z, p) for q, z, p in ((.14, 1, -.3), (.58, .85, .1), (1.0, .75, -.2), (1.42, .6, .2))]; drunk(a + .02, at('s_field')[1], 1.0); X.add(slurp(.35), a + .0, .0)
a, b = at('s_field'); X.add(paper(.2), a, .14); X.add(small_yawn(.7), a + .45, .06, .4); birds(a, b, .7)
# ---- the raid ----
a, b = at('s_map'); X.add(paper(.26), a, .2); X.add(tap(250), a + .2, .28); greek(a + .05, at('s_little')[0], 1.0); X.add(filt(white(b - a), [200, 900], 'band') * adsr(b - a, .3, .3) * (.6 + .4 * np.sin(2 * np.pi * .5 * T(b - a))), a, .035)
a, b = at('s_raid'); [X.add(tap(200 + 30 * (i % 3)), a + .1 + .17 * i, .07, .4 * (-1) ** i) for i in range(int((b - a - .2) / .17))]; X.add(jingle(.2), a + .7, .05, .4)
a, b = at('s_hives'); [X.add(pop(360 + 28 * i), a + .05 * i + .02, .08, -.5 + .1 * i) for i in range(11)]; X.add(buzzing(b - a, 205, 1, 2), a, .09, -.3); X.add(buzzing(b - a, 233, 1, 5), a, .07, .4)
# ---- the dose ----
a, b = at('s_little'); drunk(a, at('s_breakfast')[0] - .05, .9); X.add(tap(260), a + .03, .22); X.add(boing(210, .5), a + .9, .05)
a, b = at('s_lot'); X.add(tap(200), a + .03, .28); X.add(slide_whistle(520, 300, 1.1), a + .55, .035)
a, b = at('s_ground'); X.add(paper(.2), a, .10); [X.add(under(thump(62), 500), a + .15 + .45 * i, .16 - .02 * i, .5 * (-1) ** i) for i in range(3)]; birds(a, b, .8)
a, b = at('s_breakfast'); X.add(stamp_(), a + .06, .30); X.add(tap(210), a + .16, .24); [M.add(string(N[k], 1.2, .8, .994), dose.t1 + .02 + .06 * i, .20) for i, k in enumerate(('E4', 'G4', 'B4'))]
# ---- the writer ----
a, b = at('s_up'); greek(a, at('s_review')[0], .85, .40); [X.add(slide_whistle(300, 560, .3), book.at(5) - .1 + .16 * i, .022, .4 * (-1) ** i) for i in range(4)]; X.add(tap(260), book.at(2) - .02, .22)
a, b = at('s_writer'); [X.add(scribble(.22), a + .1 + .32 * i, .13, .1) for i in range(4)]
a, b = at('s_book'); X.add(paper(.26), a, .2); [X.add(tap(230 + 40 * i), book.at(w) - .08, .28) for i, w in enumerate((26, 28, 30))]; X.add(buzzing(.4, 220), book.at(28) + .05, .05, -.4)
a, b = at('s_review'); X.add(paper(.2), a, .14); X.add(ding(880), book.at(35) - .05, .10); X.add(tap(240), book.at(35) - .1, .22); [X.add(scribble(.16), book.at(35) + .42 + .2 * i, .10) for i in range(2)]
# ---- three hundred years ----
a, b = at('s_years'); [X.add(tick(1500 if i % 2 else 1250), a + .1 + (b - a - .2) * (1 - (1 - i / 16) ** 1.0), .08, .2) for i in range(16)]; [M.add(string(N[k], 1.5, .5, .996), a + .1 + .5 * i, .20) for i, k in enumerate(('E3', 'D3', 'C3', 'B2'))]; X.add(filt(white(b - a), [300, 1400], 'band') * adsr(b - a, .4, .5), a, .03)
# ---- Rome ----
a, b = at('s_rome'); X.add(paper(.26), a, .2); march(a + .02, at('s_strabo')[1] - .04, 1.0); [X.add(filt(white(.06), [500, 3000], 'band') * adsr(.06, .003, .04), a + .10 + .36 * i, .10, .3 * (-1) ** i) for i in range(int((b - a) / .36))]; X.add(jingle(.2), a + 1.0, .05, .4); X.add(tap(210), a + .04, .28)
a, b = at('s_strabo'); X.add(tap(260), rome.at(18) - .06, .22); X.add(pop(400), rome.at(15), .12, .3); [X.add(pop(360 + 40 * i), rome.at(24) - .15 + .10 * i, .10, .2 + .08 * i) for i in (0, 1, 2, 4, 5)]
a, b = at('s_free'); X.add(ding(988), a + .04, .10); X.add(tap(250), a + .02, .30); [M.add(string(N[k], .8, .9, .993), a + .02 + .03 * i, .18) for i, k in enumerate(('E4', 'Gs4', 'B4', 'E5'))]
a, b = at('s_war'); X.add(leaves(.5), a + .1, .12, -.5); X.add(leaves(.4), a + 1.0, .10, .5); [M.add(bassoon(N[k], .30), a + .35 + .42 * i, .10) for i, k in enumerate(('E2', 'F2', 'E2'))]
a, b = at('s_ate'); X.add(tap(230), a + .02, .2); X.add(gulps(2, .20), free.t1 + .03, .34)
# ---- the trap ----
a, b = at('s_wait'); X.add(leaves(.5), a + .02, .20); [X.add(under(thump(90), 900), a + .2 + .11 * i, .22, .4 * (-1) ** i) for i in range(3)]; drunk(a, b - .1, .7, .5); X.add(tap(150), a + .3, .2)
a, b = at('s_home'); wd = b - a; X.add(filt(white(wd), [220, 1100], 'band') * adsr(wd, .3, .5) * (.7 + .3 * np.sin(2 * np.pi * .7 * T(wd))), a, .06); [M.add(string(N[k], 2.2, .4, .997), a + .05 + .75 * i, .20) for i, k in enumerate(('E3', 'D3', 'C3', 'B2'))]; M.add(drum(60, .8), a + .05, .22)
# ---- the bees ----
a, b = at('s_bee'); X.add(paper(.26), a, .2); X.add(buzzing(b - a, 175, 1, 3), a, .10); greek(a, at('s_chain')[0], .8, .38); X.add(tap(260), a + .26, .20)
a, b = at('s_flower'); X.add(buzzing(b - a, 215, 1, 4), a, .07, -.4); birds(a, b, .7)
a, b = at('s_chain'); drunk(a, at('s_still')[1] - .04, .8, .42); X.add(pop(420), bees.at(15) + .1, .10); X.add(pop(500), bees.at(16) + .08, .10); X.add(tap(210), bees.at(20) - .1, .26); [X.add(drip(900 + 90 * i), a + .2 + .34 * i, .05, .1) for i in range(5)]
a, b = at('s_still'); X.add(tap(250), a + .02, .28); X.add(clink(2600), a + .06, .08)
# ---- the end is the beginning ----
a, b = at('s_warn'); X.add(paper(.26), a, .2); march(a, at('s_reader')[0], .85); X.add(scribble(.2), end.at(7) - .15, .14)
a, b = at('s_reader'); greek(a, end.at(14), .7, .42); drunk(end.at(14) + .0, TOT - .45, .9); [fallover(end.at(14) + q, z, .3) for q, z in ((0, .7), (.45, .6), (.9, .5))]
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 10, 'free': 9, 'book': 9, 'bees': 9, 'dose': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds53', V, M, X, B, music=.88)
