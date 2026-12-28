from dd_sound import *
import dds11 as E
# A ring of eight notes in F for a concertina and a tuba. Whenever the crowd comes closer the ring loses notes: eight, six, four, three, two, until one note is left that goes faster and faster. When the gas goes, it sinks. In the street at the end the ring is whole again and gets a flute on top.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, ring, early, small, basket, threat, shreds, town, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
RING = ['F4', 'A4', 'C5', 'F5', 'D5', 'C5', 'A4', 'G4']; LOW = ['F2', 'C3', 'A2', 'C3', 'As2', 'D3', 'C3', 'E3']
def loop(a, b, n=8, beat=.30, g=1.0, lead='reed', low=True, descant=False, off=0):
    t, i = a, off
    while t < b - .05:
        k = i % n; f = N[RING[k]]
        if lead == 'reed': M.add(reed(f, beat * .86), t, .085 * g, .2); M.add(reed(f * (1.26 if k in (0, 3) else 1.2 if k in (1, 6) else .75), beat * .5), t, .042 * g, .3)
        if lead == 'pizz': M.add(pizz(f, .4), t, .20 * g, .2)
        if lead == 'vibes': M.add(vibes(f, 1.4, 4), t, .12 * g, .15)
        if descant and k % 2 == 0: M.add(flute(N[('A5', 'C6', 'F5', 'E5')[k // 2]], beat * 1.8), t, .055 * g, -.25)
        if low: M.add(tuba(N[LOW[k]], beat * .8), t, .20 * g, -.15); M.add(filt(white(.06), [3200, 9000], 'band') * decay(.06, .018), t + beat / 2, .05 * g, .3); M.add(reed(N['C4'], .08), t + beat / 2, .035 * g, .2)
        t += beat; i += 1
def crowd_(a, b, g=1.0, s=6): d = b - a; B.add(crowd(d, s) * adsr(d, .08, .10), a, .10 * g)
def P(k, g=.16): X.add(paper(.24), at(k)[0], g)
# ---- fifty thousand people ----
crowd_(0, ring.t0 - .05, 1.0); loop(.02, at('s_tore')[0], 8, .30, 1.0)
a, b = at('s_wait'); [X.add(woodcreak(.7), t, .04, p) for t, p in ((.5, -.4), (2.6, .4))]; X.add(tap(230), A(hook, 'fifty') + .1, .16)
a, b = at('s_stuck'); X.add(creak(.6, 200, 260), a + .1, .07); X.add(creak(.6, 230, 180, 4), a + 1.2, .07)
a, b = at('s_tore'); [X.add(tear(.45, 2 + i), a + .02 + .36 * i, .26, (-.4, .4, 0, .3)[i]) for i in range(4)]
a, b = at('s_place'); P('s_place'); loop(a, at('s_ring')[0], 8, .30, .95, descant=True); crowd_(a, b, .6); X.add(flutter(b - a, 9), a, .08)
a, b = at('s_cox'); X.add(woodcreak(.8), a + .4, .05); X.add(tap(210), a + .25, .14)
a, b = at('s_ring'); loop(a, b, 8, .30, .9, 'vibes'); q = A(ring, 'ring') - .1; [X.add(tick(1500 + 40 * i), q + .08 * i, .05) for i in range(10)]; X.add(ding(1397), q + .85, .07)
a, b = at('s_eight'); crowd_(a, b, .8, 4); q0 = E.T('s_eight') + .35; dt = (A(ring, 'eight') + .1 - q0) / 8; [X.add(tap(200 + 18 * i), q0 + dt * i, .15, -.5 + .14 * i) for i in range(8)]; [M.add(tuba(N[n], .22), q0 + dt * i, .20) for i, n in enumerate(('F2', 'A2', 'C3', 'F3', 'D3', 'C3', 'A2', 'F2'))]
# ---- closer ----
a, b = at('s_poster'); P('s_poster'); loop(a, at('s_break')[0], 8, .28, .9)
a, b = at('s_break'); q = A(early, 'break') - .02; loop(a, q, 6, .28, .9); X.add(crunch(.3), q, .40); X.add(knock(170, .3), q, .35); [X.add(knock(260 + 40 * i, .12), q + .16 + .13 * i, .16, .4 * (-1) ** i) for i in range(4)]; crowd_(q, small.t0 - .05, 1.4, 9); X.add(footsteps(.9, 7, 3, many=3), q + .2, .12); loop(q + .28, small.t0 - .1, 5, .24, .8)
a, b = at('s_gent'); P('s_gent'); X.add(smallcough(1.0), a + .02, .14); loop(a + .2, at('s_pinch')[0], 4, .28, .9, 'pizz')
a, b = at('s_pinch'); X.add(pop(700), a + .05, .10); M.add(pizz(N['F6'], .3), a + .10, .16); M.add(pizz(N['C6'], .3), a + .38, .16); M.add(pizz(N['A5'], .3), a + .66, .16)
a, b = at('s_ninety'); loop(a, b, 8, .28, .85); q = A(small, 'billed') - .1; [X.add(pop(330 + 45 * i), q + .045 * i, .045, .3) for i in range(15)]; X.add(ding(1046), A(small, 'new', 1) - .05, .08); X.add(tap(230), A(small, 'ninety'), .16)
a, b = at('s_poke'); loop(a, b, 4, .24, .9); [X.add(squeaky(.14, 900 + 170 * (i % 4), i), a + .08 + .26 * i, .06, .5 * (-1) ** i) for i in range(5)]
a, b = at('s_notes'); q0 = basket.t0 + .15; dt = (A(basket, 'times') - .05 - q0) / 11; [(X.add(paper(.09), q0 + dt * i, .16, (-.4, 0, .4)[i % 3]), X.add(tap(260 + 9 * i), q0 + dt * i + .02, .13, (-.4, 0, .4)[i % 3])) for i in range(12)]; loop(a, b, 3, dt * 2, .8)
a, b = at('s_nobody'); P('s_nobody'); B.add(doorwind(b - a + .3, 5), a, .45); X.add(woodcreak(.7), a + .3, .05); M.add(tuba(N['F2'], .5), a + .15, .16)
a, b = at('s_jump'); q = A(basket, 'jump') - .15; loop(a, q, 3, .24, .9); crowd_(a, b, 1.1, 5); [(X.add(slide_whistle(900, 420, .32), q + .22 * i, .03, (-.3, 0, .3)[i]), X.add(knock(150 + 20 * i, .25), q + .22 * i + .33, .28, (-.3, 0, .3)[i])) for i in range(3)]; X.add(creak(.8, 170, 220), q + 1.0, .08); z = A(basket, 'everything'); loop(q + .95, z, 3, .22, .8); X.add(stamp_(), z, .26); M.add(tuba(N['F2'], .5), z, .24)
# ---- one note left ----
a, b = at('s_threat'); loop(a, b, 2, .22, .9); crowd_(a, b, .8, 7); X.add(creak(.4, 300, 360), a + .5, .06)
a, b = at('s_want'); loop(a, b, 2, .20, .75); X.add(tap(230), A(threat, 'ring') + .05, .16)
a, b = at('s_abuse'); X.add(roar(b - a + .2, 3) * .9, a, .10); [X.add(pop(400 + 90 * i), a + .08 + .16 * i, .08, .4 * (-1) ** i) for i in range(4)]; loop(a, b, 1, .18, .9)
a, b = at('s_inside'); loop(a, b, 1, .15, .85); X.add(woodcreak(.8), a + .2, .06); X.add(mumble(1.1, 170, 5), a + .1, .04, -.3)
a, b = at('s_gas'); q = A(threat, 'lets') + .05; n = 1.45; y = filt(white(n), [900, 6500], 'band') * adsr(n, .05, .5) * np.interp(T(n) / n, [0, .2, 1], [.6, 1, .25]); X.add(y / np.abs(y).max(), q, .15); X.add(slide_whistle(620, 150, 1.35), q, .045); f = np.linspace(N['F4'], N['F2'], int(1.4 * SR)); ph = 2 * np.pi * np.cumsum(f) / SR; M.add(filt(np.tanh(1.5 * (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph))), 1800) * adsr(1.4, .02, .4), q, .10)
# ---- pieces ----
a, b = at('s_rip'); [X.add(tear(.42, 6 + i), a + .02 + .3 * i, .26, .5 * (-1) ** i) for i in range(3)]; crowd_(a, b, 1.3, 8); [M.add(drum(80, .3), a + .16 * i, .22) for i in range(6)]
a, b = at('s_sell'); P('s_sell'); X.add(kaching(), a + .30, .10); [M.add(drum(80, .3), a + .16 * i, .16) for i in range(6)]
a, b = at('s_burn'); B.add(housefire(b - a), a, .17); X.add(whoosh(.5), a, .14); M.add(drum(62, .6), a + .02, .3)
a, b = at('s_hurt'); B.add(doorwind(b - a + .2, 3), a, .60); M.add(bell(N['F3'], 2.4), a + .05, .06)
a, b = at('s_cap'); [X.add(step(), a + .1 + .35 * i, .10, -.3 + .1 * i) for i in range(5)]; seq(M, a, b, notes('F2:1 A2:1 C3:1 A2:1 F2:1 C2:1'), .33, lambda f, d: tuba(f, d * .8), .18, -.1)
# ---- sorry ----
a, b = at('s_hall'); P('s_hall'); crowd_(a, b, .30, 3); X.add(knock(240, .2), a + .12, .22); X.add(knock(240, .2), a + .34, .22); loop(a + .5, b, 4, .32, .8, 'pizz', low=False)
a, b = at('s_fools'); loop(a, A(town, 'felons') - .1, 5, .32, .8, 'pizz', low=False); X.add(chain(.4), A(town, 'felons') - .05, .10, -.4); X.add(jingle(.4), A(town, 'fools') - .08, .12, .4); X.add(tick(1700), A(town, 'fools') + .25, .12)
a, b = at('s_collect'); loop(a, b, 6, .30, .9); [X.add(clink(2300 + 160 * (i % 5), i), a + .15 + .17 * i, .07, .3 * (-1) ** i) for i in range(int((b - a - .2) / .17))]
# ---- the ring ----
a, b = at('s_where'); P('s_where'); X.add(tap(200), a + .12, .18); loop(a + .2, b, 7, .32, .9, 'vibes', low=False)
a, b = at('s_hoop'); B.add(housefire(b - a, 12), a, .11); X.add(brassbell(f=1046, d=1.2, hits=1), a + .04, .10); M.add(vibes(N['F4'], 2.0, 4), a + .04, .16); M.add(vibes(N['C5'], 2.0, 4), a + .34, .14); M.add(vibes(N['A5'], 2.0, 4), a + .64, .12)
a, b = at('s_parade'); z = end.t1 + .06; loop(a, z - .02, 8, .29, 1.0, descant=True); [M.add(drum(84 if i % 2 == 0 else 120, .3), a + .29 * i, .16 if i % 2 == 0 else .08) for i in range(int((z - a) / .29))]; X.add(footsteps(b - a - .3, 3.45, 2, many=2), a, .10); crowd_(a, A(end, 'expect'), .55, 2)
[M.add(reed(N[n], .75), z, .06) for n in ('F4', 'A4', 'C5', 'F5')]; M.add(tuba(N['F2'], .7), z, .28); M.add(flute(N['F6'], .9), z, .06); M.add(drum(84, .5), z, .22); X.add(ding(1397), z, .08)
clear_words(E, V, M, X, B, music=.86, more={'hook': 10, 'end': 10, 'early': 9, 'shreds': 9, 'basket': 9, 'threat': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds11', V, M, X, B, music=.86)
