from dd_sound import *
import dds09 as E
# A round that grows like the house fills up: the same four bars in G lydian (the raised fourth floats), and every tenant brings an instrument. Tuesday a plucked bass alone; Wednesday the bison's bassoon; Thursday the beaver knocks on wood with a harpsichord; Friday the flutes of the bat people. When it turns out to be made up they leave again, and a music box plays the tune to an empty house. The last line brings everybody back.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, tue, wed, thu, fri, best, mon, made, pity, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
BT = .34      # one beat; three to the bar
BS = notes('G2:1 D3:1 D3:1 A2:1 E3:1 E3:1 B2:1 D3:1 D3:1 A2:1 D3:1 Fs3:1')
BN = notes('G3:1.5 B3:.5 D4:1 Cs4:1 A3:1 -:1 D4:1.5 B3:.5 G3:1 Fs3:1 A3:1 -:1')
HP = notes('B4:.5 D5:.5 G4:.5 B4:.5 D5:.5 G4:.5 Cs5:.5 E5:.5 A4:.5 Cs5:.5 E5:.5 A4:.5 D5:.5 G5:.5 B4:.5 D5:.5 G5:.5 B4:.5 A4:.5 D5:.5 Fs5:.5 D5:.5 A4:.5 Fs4:.5')
FL = notes('D6:2 Cs6:.5 B5:.5 Cs6:2 A5:1 B5:.5 D6:.5 G6:1 Fs6:.5 D6:.5 E6:1.5 Cs6:.5 D6:1')
def band(a, b, n, g=1.0, beat=BT):
    """n: how many tenants play."""
    seq(M, a, b, BS, beat, lambda f, d: pizz(f, .5), .30 * g, -.1)
    if n > 0: seq(M, a, b, BN, beat, lambda f, d: bassoon(f, d * .9), .15 * g, -.35)
    if n > 1:
        seq(M, a, b, HP, beat, lambda f, d: harps(f, .4), .10 * g, .35); t = a; i = 0
        while t < b - .05: M.add(knock((620, 840, 840)[i % 3], .07), t, (.10, .06, .06)[i % 3] * g, .2); t += beat; i += 1
    if n > 2: seq(M, a, b, FL, beat, lambda f, d: flute(f, d * .96), .075 * g, .15)
def boxtune(a, b, g=1.0, beat=.42, drop=1.0):
    r = np.random.default_rng(3); t = a; i = 0
    while t < b - .05:
        f, n = FL[i % len(FL)]
        if f and r.random() < drop: M.add(mbox(f, 1.4), t, .13 * g, .1)
        t += n * beat; i += 1
def ringbell(t, p=-.3): X.add(brassbell(f=1500, hits=3, gap=.07, ring=.4), t, .12, p)
def flap(a, b, g=.10, n=5): [X.add(flaps(4, .07, 720 + 110 * (i % 3)), a + (b - a) * i / n + .02, g, .5 * (-1) ** i) for i in range(n)]
# ---- people on the moon ----
a, b = at('s_bat'); band(.02, at('s_wings')[1] - .05, 3, .95); flap(a, b, .16, 5); X.add(whoosh(.4), .02, .12)
a, b = at('s_paper'); X.add(paper(.3), a, .26); [X.add(tick(1500), a + .5 + .5 * i, .03, -.5) for i in range(4)]; B.add(crowd(b - a, 3), a, .05)
a, b = at('s_wings'); X.add(whoosh(.4), a + .10, .26); X.add(flaps(3, .09, 620), a + .2, .22)
# ---- Tuesday: nobody in ----
band(tue.t0 - .02, at('s_empty')[0] - .06, 0, 1.0)
a, b = at('s_tolet'); X.add(creak(.5, 300, 240), a + .3, .05, .3); X.add(creak(.4, 330, 260), a + 1.0, .04, .3)
a, b = at('s_sun'); X.add(paper(.26), a, .2); X.add(tap(260), a + .06, .2); q = A(tue, 'one') + .16; X.add(clink(2600, 4), q, .10, .3); X.add(clink(3000, 6), q + .13, .05, .3)
a, b = at('s_scope'); X.add(creak(1.0, 140, 210), a + .05, .10); X.add(tap(230), a + .95, .15)
a, b = at('s_empty'); B.add(doorwind(b - a, 5) * .7, a, .10); X.add(knock(420, .12), a + .18, .16, -.2); X.add(knock(420, .12), a + .38, .16, -.2); [X.add(tick(2600), a + .9 + .22 * i, .03, -.5) for i in range(3)]
# ---- the tenants ----
band(wed.t0 - .02, at('s_beaver')[0] - .05, 1)
a, b = at('s_bison'); ringbell(a + .04); [X.add(under(thump(70), 700), a + .10 + .16 * i, .22) for i in range(4)]; X.add(snort(.3), a + 1.0, .13, .2); X.add(tap(200), a + .74, .22, -.3)
a, b = at('s_goat'); [X.add(knock(900, .05), a + .06 + .09 * i, .14) for i in range(6)]; X.add(tap(230), a + .56, .16, -.3); X.add(shimmer([1568, 1976, 2349, 2960], .05, 1.0), a + .75, .06)
band(thu.t0 - .02, at('s_bats')[0] - .05, 2)
a, b = at('s_beaver'); ringbell(a + .04); [X.add(thump(90), a + .12 + .17 * i, .14, .2) for i in range(4)]; X.add(tap(200), a + .84, .2, -.3); X.add(clap(), a + 1.15, .12, .5); X.add(squeaky(.14, 1900), A(thu, 'baby') + .42, .05, .3)
a, b = at('s_baby'); [X.add(creak(.3, 300, 250, 5 + i), a + .15 + .74 * i, .05) for i in range(3)]
a, b = at('s_hut'); y = housefire(b - a, 93); B.add(y / np.abs(y).max() * adsr(b - a, .08, .1), a, .42)
band(fri.t0 - .02, at('s_lens')[0] - .05, 3)
a, b = at('s_bats'); ringbell(a + .04); flap(a, b, .14, 6); X.add(whoosh(.4), a + .1, .10)
a, b = at('s_four'); X.add(rub(.35), a + .04, .12); X.add(tap(250), a + .5, .16)
a, b = at('s_fun'); y = tinny(crowd(b - a, 9)); B.add(under(y / np.abs(y).max(), 900), a, .12); [X.add(under(thump(80), 500), a + .1 + .42 * i, .16) for i in range(int((b - a) / .42))]; X.add(stamp_(), A(fri, "isn't") - .02, .24)
a, b = at('s_stack'); n = int(1.6 / .055); [X.add(paper(.06), a + .05 + .055 * i, .12, .3 * (-1) ** i) for i in range(n)]; X.add(stamp_(), a + 1.44, .22)
a, b = at('s_rivals'); X.add(tap(230), a + .3, .14, -.4); [X.add(huff(), a + .35 + .16 * i, .10, -.4) for i in range(4)]; q = A(best, 'others'); [X.add(scribble(.2), q + .24 * i, .13, .4) for i in range(4)]
# ---- a hole ----
a, b = at('s_lens'); band(a + .02, b - .3, 2, .7, .40); q = a + .5; X.add(sizzle(b - q), q, .14); X.add(snoring(.6), a + .2, .05, .5); X.add(snoring(.6, 2), a + 1.35, .05, .5)
a, b = at('s_hole'); X.add(whoof(.8), a, .34); X.add(crackle(1.2, 50), a + .2, .18); X.add(smear(.3) if False else thump(60), a + .02, .26)
a, b = at('s_nonews'); X.add(tear(.4), a + .02, .12); X.add(crackle(.9, 26), a + .4, .10); boxtune(a + .3, b, .8)
# ---- made up ----
a, b = at('s_editor'); X.add(paper(.3), a, .2); [X.add(knock(500 + 80 * (i % 3), .06), a + .1 + .15 * i, .10, .5 * (-1) ** i) for i in range(9)]; [M.add(harps(N[k], .5), a + .08 + .22 * i, .15) for i, k in enumerate(('G4', 'Cs5', 'D5', 'Cs5', 'G4', 'Fs4'))]
a, b = at('s_astro'); y = lakeshore(b - a + .2); y = y if y.ndim == 1 else y.mean(1); B.add(y / np.abs(y).max() * adsr(len(y) / SR, .2, .3), a, .10); boxtune(a + .1, at('s_letter')[1], 1.0); X.add(gull(1450, 2), a + 1.4, .03, .5)
a, b = at('s_told'); flap(a, b, .07, 3); X.add(pop(420), a + .1, .10)
a, b = at('s_wife'); [X.add(scribble(.22), a + .06 + .27 * i, .13, .3) for i in range(3)]
a, b = at('s_letter'); X.add(paper(.26), a, .16); [X.add(lampclick(5 + i), pity.t0 + .36 + .475 * (i + 0) + .1, .10, (.4, .3, 0, -.4)[i]) for i in range(4)]
# ---- look it up ----
a, b = at('s_claim'); X.add(paper(.26), a, .2); X.add(whoosh(.3), a + .15, .08); band(a + .05, at('s_closed')[0] - .06, 0, .9)
a, b = at('s_journal'); X.add(tap(170), a, .24)
a, b = at('s_closed'); X.add(rattle_ := chain(.4), a + .02, .07); X.add(tap(210), a + .05, .2); [X.add(creak(.22, 420, 360, 3 + i), a + .3 + .5 * i, .05) for i in range(2)]; B.add(doorwind(b - a, 5) * .7, a, .08)
a, b = at('s_look'); X.add(rub(.3), a + .12, .14); X.add(tap(330), a + .45, .18); boxtune(a + .1, b - .1, .8)
a, b = at('s_up'); flap(a + .1, b, .09, 6); X.add(gasp(.4), a + .02, .05); band(A(end, 'up', 1) + .02, TOT, 3, .9)
clear_words(E, V, M, X, B, music=.86, more={'hook': 10, 'end': 10, 'pity': 11, 'made': 9, 'best': 9, 'fri': 9, 'thu': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds09', V, M, X, B, music=.86)
