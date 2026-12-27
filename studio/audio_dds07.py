from dd_sound import *
import dds07 as E
# A banjo roll of our own in G that keeps falling down five steps, like what falls in the yard. At the butcher's counter it stops on a question (it never gets home). For the vultures the same steps go down in G minor, slowly, on a bassoon. Only the last word lets the tune land on G.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, yard, taste, label_, seven, who, sick, proof, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
def banjo(f, d=.4): y = string(f, .7, .95, .988, int(f)); return filt(y, [180, 7000], 'band') * decay(.7, .22, .001)[:len(y)] * 1.3
def low(f, d): return upright(f, max(.32, d))
ROLL = notes('D5:.5 G4:.5 B4:.5 D5:.5 B4:.5 G4:.5 A4:.5 B4:.5 E5:.5 G4:.5 C5:.5 E5:.5 D5:.5 B4:.5 A4:.5 G4:.5 D5:.5 A4:.5 Fs4:.5 D4:.5 C5:.5 A4:.5 Fs4:.5 A4:.5 B4:.5 G4:.5 D4:.5 G4:.5 A4:.5 B4:.5 G4:1')
BASS = notes('G2:1 D3:1 G2:1 D3:1 C3:1 G3:1 G2:1 D3:1 D3:1 A2:1 D3:1 Fs2:1 G2:1 D3:1 G2:1 B2:1')
MIN = notes('D4:1 C4:1 As3:1 A3:1 G3:2 -:1 Ds4:1 D4:1 C4:1 As3:1 A3:2 -:1'); MINB = notes('G2:2 D3:2 G2:2 -:1 C3:2 D3:2 D2:2 -:1')
def hoe(a, b, g=1.0, beat=.30, tap_=True):
    seq(M, a, b, ROLL, beat, lambda f, d: banjo(f, d), .20 * g, .22); seq(M, a, b, BASS, beat, lambda f, d: low(f, .34), .26 * g, -.12); t, n = a, 0
    while t < b - .1 and tap_: M.add(under(tap(160 if n % 2 == 0 else 420), 2600), t, (.12 if n % 2 == 0 else .07) * g); t += beat; n += 1
ASK = notes('G4:1 A4:.5 B4:.5 D5:1 Cs5:1 -:1 G4:1 A4:.5 B4:.5 D5:1 Ds5:1 -:1'); ASKB = notes('G2:2 -:1 A2:1 -:1 G2:2 -:1 B2:1 -:1')
def ask(a, b, g=1.0, beat=.32): seq(M, a, b, ASK, beat, lambda f, d: pizz(f, .5), .30 * g, .2); seq(M, a, b, ASKB, beat, lambda f, d: low(f, .4), .24 * g, -.12)
def birds(a, b, g=1.0, beat=.34): seq(M, a, b, MIN, beat, lambda f, d: bassoon(f, d * .9), .13 * g, .15); seq(M, a, b, MINB, beat, lambda f, d: low(f, .5), .26 * g, -.15)
def slap(k=1.0, s=1): r = np.random.default_rng(s); w = filt(r.normal(0, 1, int(.13 * SR)), [260, 1900], 'band') * decay(.13, .028, .002); y = under(thump(82 + 8 * (s % 4)), 900); n = max(len(w), len(y)); return np.pad(y, (0, n - len(y))) * .8 * k + np.pad(w, (0, n - len(w))) * 1.1
def fall_(a, b, per=.20, g=1.0, seed=1):
    r = np.random.default_rng(seed); t = a
    while t < b - .1: X.add(slap(1, int(r.integers(99))), t, r.uniform(.10, .24) * g, r.uniform(-.7, .7)); t += per * r.uniform(.6, 1.5)
# ---- it rains ----
a, b = at('s_rain'); B.add(bubbling(b - a, 14, 180, 420), a, .05, .4); fall_(a + .04, at('s_raw')[0] - .05, .19, .85, 3); hoe(.02, at('s_raw')[0] - .06, .9); X.add(clank(620, .5), at('s_cow')[0] + .35, .07, -.2); X.add(slap(1.4, 5), at('s_cow')[0] + .65, .30, -.4); X.add(clank(560, .5), at('s_cow')[0] + .95, .05, -.1)
a, b = at('s_raw'); X.add(slap(1.5, 7), a + .02, .34); X.add(tap(260), a + .33, .16, .2)
a, b = at('s_sky'); X.add(slide_whistle(1100, 380, .9), a + .15, .035); [B.add(bird(3000 + 260 * i, i), a + .2 + .5 * i, .035, -.5 + .5 * i) for i in range(3)]
# ---- the yard ----
a, b = at('s_soap'); X.add(paper(.26), a, .2); B.add(bubbling(b - a, 34, 180, 460), a, .10, .3); hoe(a + .06, A(yard, 'when') - .04, .8); [X.add(creak(.22, 300, 360, 3 + i), a + .35 + .75 * i, .05, .3) for i in range(3)]; X.add(plip(420), A(yard, 'when') + .02, .16, .3); X.add(splashing(.5, .5, 4), A(yard, 'when') + .02, .16, .3)
a, b = at('s_down'); fall_(a + .05, b, .17, .8, 8); hoe(a + .02, b - .04, .85, .27); [X.add(clank(300 + 40 * (i % 3), .4), a + .12 + .24 * i, .09, .15 * (-1) ** i) for i in range(int((b - a - .2) / .24))]
a, b = at('s_strip'); X.add(paper(.26), a, .2); [X.add(slap(.6, 20 + i), a + .038 * i, .055, -.5 + .03 * i) for i in range(34)]; X.add(tape_zip(.5), A(yard, 'hundred') - .1, .10); ask(a + .05, b, .8)
# ---- the tasting ----
a, b = at('s_neigh'); X.add(paper(.26), a, .2); B.add(crowd(b - a, 11) * .5, a, .05); [M.add(pizz(N[k], .5), a + .15 + .34 * i, .28) for i, k in enumerate(('G3', 'Fs3', 'F3', 'E3'))]
a, b = at('s_two'); X.add(paper(.2), a, .12); [X.add(clink(2300 + 300 * i, i), a + .10 + .28 * i, .07, -.4 + .8 * i) for i in range(2)]; seq(M, a + .3, A(taste, 'taste') + .1, notes('D4:1 Ds4:1 E4:1 F4:1'), .24, lambda f, d: pizz(f, .3), .26); [X.add(chomp(), taste.t0 + 0 * i + A(taste, 'taste') - taste.t0 + .34 + .24 * i, .10, -.3 + .6 * i) for i in range(2)]
for k, q in (('s_mutton', 392.0), ('s_venison', 349.2)): a, b = at(k); X.add(tap(230), a + .10, .24); X.add(paper(.14), a, .10); M.add(bassoon(q / 2, .28), a + .12, .13)
# ---- the counter ----
a, b = at('s_counter'); X.add(paper(.26), a, .2); X.add(brassbell(hits=1), a + .1, .07, .4); X.add(tap(260), a + .17, .2); ask(a + .12, at('s_scope')[0] - .06, .95, .30)
a, b = at('s_bottles'); [X.add(clink(1500 + 170 * i, 3 + i), a + .10 * i + .04, .08, -.5 + .25 * i) for i in range(5)]; X.add(stamp_(), A(label_, 'and') - .05, .22); X.add(whoosh(.5), A(label_, 'experts') + .02, .16, .4)
a, b = at('s_frog'); X.add(tap(230), a + .09, .2); [X.add(frogcroak(), a + .42 + .52 * i, .10, .3) for i in range(2)]
a, b = at('s_plant'); X.add(paper(.24), a, .14); X.add(slide_whistle(300, 620, .4), a + .1, .03, -.3); [X.add(drip(900 + 120 * i), a + .3 + .22 * i, .05, -.4) for i in range(5)]
# ---- the microscopes ----
a, b = at('s_scope'); X.add(paper(.26), a, .18); X.add(squeaky(.25, 900), a + .25, .04); X.add(pop(300), a + .22, .14); X.add(squeaky(.25, 1100), a + .85, .03); [M.add(vibes(N[k], 1.0), a + .12 + .32 * i, .09) for i, k in enumerate(('G4', 'A4', 'B4', 'Cs5'))]
a, b = at('s_samp'); [X.add(clink(1300 + 130 * i, 9 + i), a + .06 * i + .03, .09, -.5 + .16 * i) for i in range(7)]
a, b = at('s_chart'); X.add(paper(.2), a, .12); q0, q1, q2 = A(seven, 'lung') - .15, A(seven, 'muscle') - .15, A(seven, 'gristle') - .15; [X.add(slap(.8, 40 + i), q, .22, p) for i, (q, p) in enumerate(((q0 + .05, -.4), (q0 + .17, -.1), (q1 + .05, .1), (q1 + .15, .4), (q1 + .25, .2), (q2 + .05, -.3), (q2 + .17, .3)))]; [M.add(pizz(N[k], .6), q, .30) for q, k in ((q0 + .3, 'G3'), (q1 + .35, 'B3'), (q2 + .3, 'D4'))]
a, b = at('s_weather'); X.add(tap(210), a, .22); X.add(ding(N['G5']), a + .05, .05); X.add(ding(N['E5']), a + .28, .05); X.add(scribble(.25), a + .46, .15)
a, b = at('s_window'); X.add(brassbell(hits=1), a + .05, .06, .4); hoe(a + .04, b - .05, .8, .28); X.add(tap(250), a + .28, .18); [X.add(squeaky(.2, 700 + 80 * i), a + .5 + .5 * i, .025, .4 * (-1) ** i) for i in range(2)]
# ---- the farmer, and who ----
a, b = at('s_farmer'); X.add(paper(.26), a, .2); hoe(a + .06, b - .08, .72, .36, False); B.add(crickets(b - a, 5, 4), a, .025); [B.add(clucks(seed=377 + i), a + .7 + 1.1 * i, .05, .5) for i in range(2)]
a, b = at('s_dont'); X.add(tap(200), a, .24); X.add(scribble(.25), A(who, 'was') + .03, .16); q = A(who, 'ask', 1); X.add(paper(.15), q - .06, .16); X.add(stamp_(), q + .02, .24); [M.add(low(N[k], .6), a + .1 + .42 * i, .28) for i, k in enumerate(('G2', 'Fs2', 'F2', 'E2', 'Ds2'))]
a, b = at('s_vult'); [X.add(flaps(4, .06), a + .02 + .10 * i, .12, (-.5, 0, .5)[i]) for i in range(3)]; birds(a + .05, b - .05, 1.0)
# ---- lunch ----
a, b = at('s_fright'); q = A(sick, 'throws') - .05; X.add(whoosh(.2), a, .12); M.add(orch_hit(196.0, .4), a + .08, .10); X.add(flaps(9, .05), q, .16); X.add(slide_whistle(260, 760, .3), q - .02, .05); [X.add(plip(330 + 40 * i), q + .06 + .13 * i, .11, .1 + .1 * i) for i in range(6)]; [X.add(slap(1, 60 + i), q + .85 + .13 * i, .16, .5) for i in range(4) if q + .85 + .13 * i < b]
a, b = at('s_said'); X.add(paper(.2), a, .12); birds(a + .05, A(sick, 'starts') - .06, .85, .30)
a, b = at('s_join'); q = A(sick, 'starts') - .05; B.add(doorwind(b - a, 9) * .6, a, .05); s0 = A(sick, 'others') - .1; [X.add(slide_whistle(300 + 60 * i, 700 + 60 * i, .22), (q if i == 0 else s0 + .11 * (i - 1)), .036, .5 * (-1) ** i) for i in range(5)]; fall_(s0 + .75, b, .12, .55, 21); [X.add(flaps(5, .11), a + .1 + .5 * i, .05, .6 * (-1) ** i) for i in range(4)]
# ---- the proof ----
a, b = at('s_empty'); X.add(paper(.26), a, .2); [B.add(bird(3200, 7), a + .9, .02, .6)]; X.add(tap(230), a + .56, .22); B.add(crickets(b - a, 5, 4), a, .03)
a, b = at('s_theory'); X.add(tap(210), a, .2); ask(a + .06, b, .85, .30); X.add(stamp_(), A(proof, 'theory') - .06, .26)
a, b = at('s_jar'); X.add(lampclick(), a, .2); [M.add(vibes(N[k], 1.5), a + .12 + .42 * i, .10) for i, k in enumerate(('G4', 'D5', 'B4', 'A4', 'Cs5', 'D5'))]; X.add(blip(300), a + 1.0, .05); X.add(blip(360), a + 1.9, .04)
a, b = at('s_uni'); X.add(paper(.2), a, .14); B.add(crowd(b - a, 9) * .4, a, .03); [M.add(pizz(N[k], .6), a + .12 + .34 * i, .26) for i, k in enumerate(('B3', 'A3', 'G3', 'Fs3'))]
# ---- the last label ----
a, b = at('s_gents'); X.add(paper(.26), a, .2); hoe(a + .06, A(end, 'farmer') - .1, .6, .32, False); q = A(end, 'farmer') - .2; [X.add(flaps(4, .11), q + .1 + .5 * i, .07, -.6 + .5 * i) for i in range(3)]; birds(q + .1, at('s_notmut')[0] - .04, .85, .30)
a, b = at('s_notmut'); X.add(paper(.15), a, .1); [(X.add(snip(), A(end, k) + .12, .20, p), X.add(whoosh(.35, False), A(end, k) + .2, .14, p)) for k, p in (('mutton', -.4), ('venison', .4))]
a, b = at('s_seconds'); X.add(flaps(3, .07), a + .05, .10); q = A(end, 'seconds') - .08; X.add(tap(230), q + .08, .2); r = end.t1 + .12; [M.add(banjo(N[k]), r + .14 * i, .26, .15) for i, k in enumerate(('D5', 'B4', 'A4', 'G4'))]; M.add(low(N['G2'], .7), r + .42, .40); M.add(banjo(N['G3']), r + .42, .2); X.add(clink(2300, 4), r + .62, .08, -.4)
clear_words(E, V, M, X, B, music=.88, more={'hook': 10, 'end': 10, 'yard': 9, 'sick': 9, 'seven': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds07', V, M, X, B, music=.88)
