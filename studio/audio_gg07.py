from sound_more import *
import gg07 as E
# GG07. A tarantella for the restaurant: one mandolin for one soup, and with every chair one more player and a little faster (bass, tambourine, clapping, a tuba for the firemen), until "There is no house" cuts it off in the middle of a bar. Then only wind and the printer. "Love you" stands in complete silence. The mandolin comes back for the coat, slowly, with strings.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); soup_, you_, sits, two, five, lob, chef_, steak_, kitch, men, ask, well, house_, pay, bye, end = [E.L[k] for k, _, _ in E.PLAN]; vox = put_voices(E, V)
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
A3, B3, C4, D4, Es, F4, G4, Gs, A4, B4, C5, D5, E5 = 220.0, 246.9, 261.6, 293.7, 329.6, 349.2, 392.0, 415.3, 440.0, 493.9, 523.3, 587.3, 659.3
TUNE = (E5, 0, E5, D5, C5, B4, A4, 0, C5, E5, 0, 0, D5, 0, D5, C5, B4, A4, Gs, 0, B4, D5, 0, 0, C5, B4, A4, F4, A4, C5, B4, A4, Gs, Es, Gs, B4, A4, C5, B4, A4, Gs, B4, A4, 0, Es, A4, 0, 0)
HARM = ((110.0, (C4, Es)), (110.0, (C4, Es)), (82.4, (B3, Es)), (82.4, (B3, Es)), (87.3, (A3, C4)), (82.4, (B3, D4)), (82.4, (B3, D4)), (110.0, (C4, Es)))
def tar(a, b, n, e=.150, k0=0, g=1.0, up=1.0):
    """n: 1 mandolin, 2 bass and chords, 3 tambourine, 4 clapping and a second mandolin, 5 tuba and drum."""
    t, k = a, 0
    while t < b - .04:
        j = (k + k0) % 48; f = TUNE[j]; r, ch = HARM[j // 6]
        if f: M.add(pluck(f * up, .30, 3400), t, .34 * g, -.18); M.add(pluck(f * up, .20, 3000), t + e * .5, .17 * g, -.18)
        if n > 1 and j % 3 == 0: M.add(upright(r * up * (1.5 if j % 6 == 3 else 1), .28), t, .42 * g, .1)
        if n > 1 and j % 3: [M.add(uke(c * up, .22, 1), t, .10 * g, .32) for c in ch]
        if n > 2: M.add(sleigh(.10, k % 5 + 1), t, (.15 if j % 3 == 0 else .07) * g, .4)
        if n > 3 and j % 6 == 3: M.add(clap(), t, .20 * g, -.35)
        if n > 3 and f: M.add(pluck(f * up * 2, .16, 4200), t, .10 * g, .3)
        if n > 4: (M.add(tuba(r * up, .2), t, .36 * g), M.add(drum(70, .2), t, .18 * g)) if j % 6 == 0 else None
        t += e; k += 1
    return (k + k0) % 48
def printer(a, n, g=.16):
    """n lines."""
    r = np.random.default_rng(int(a * 100)); [X.add(tick(1500 + 700 * r.random()), a + .02 + i * .021, g * r.uniform(.5, 1)) for i in range(5 + 5 * n)]; X.add(beltreel(.10 + .06 * n), a, .10)
def eat(a, b, r=5, g=.10, s=1): q = np.random.default_rng(s); [X.add(clink(2500 + 1500 * q.random(), i % 7), a + i / r + q.uniform(0, .1), g * q.uniform(.4, 1), q.uniform(-.6, .6)) for i in range(int((b - a) * r))]
room_end = at['s_nohouse'][0]; B.add(crowd(five.t0, 8), 0, .012)
# ---- one soup ----
X.add(clink(2300), .20, .22); X.add(slosh(.3), .22, .05); printer(at['s_bill1'][0], 1); X.add(ding(1318.5), at['s_bill1'][0] + .36, .06); k = tar(at['s_enjoy'][0], at['s_youtoo'][0] + .02, 1, .152)
a, b = at['s_youtoo']; M.add(pluck(A3, .8), you_.t1 + .10, .40); M.add(pluck(110.0, .8), you_.t1 + .10, .40); a, b = at['s_hears']; [M.add(string(f, .8, .5), a + .03 + .10 * i, .30) for i, f in enumerate((C5, E5, 880.0))]
a, b = at['s_sits']; X.add(rub(.16, 260, 1500), a + .15, .14); X.add(woodcreak(.35), sits.at(2) + .10, .16); M.add(pluck(Es, .5), a + .42, .30); M.add(pluck(A3, .6), a + .62, .30); printer(at['s_bill2'][0], 2)
# ---- table five ----
a = at['s_bill2'][0] + .30; k = tar(a, at['s_help'][0] - .02, 2, .150, 0); a, b = at['s_come']; X.add(footsteps(.7, 9, 5, many=4), a, .18); X.add(mumble(b - a, 150, 4), a + .1, .05, -.4); X.add(mumble(b - a - .2, 210, 6), a + .2, .05, .4)
a, b = at['s_help']; M.add(pluck(Gs, .5), a + .02, .3); M.add(pluck(B4, .5), a + .02, .24); X.add(gulps(1), five.t1 + .12, .2)
a, b = at['s_six']; k = tar(a, at['s_chefin'][0] - .02, 3, .142, 0, 1.0); eat(a, b, 9, .12); [X.add(slurp(.5), a + d, .06, p) for d, p in ((.1, -.4), (.5, .4))]; a, b = at['s_cake']; X.add(splat(.4), a + .06, .10); eat(a, b, 9, .14, 2)
a, b = at['s_chefin']; X.add(doorslam(.5), a, .36); X.add(clank(420, .5), a + .02, .12); M.add(orch_hit(110.0, .5), a + .02, .24); [M.add(tuba(f, .25), a + .45 + .30 * i, .36) for i, f in enumerate((55.0, 58.3, 55.0, 51.9)) if a + .45 + .3 * i < b - .1]
a, b = at['s_tired']; X.add(breath_out(.7), a + .08, .14); a, b = at['s_chefmelts']; [M.add(string(f, .9, .5), a + .02 + .12 * i, .17, .2) for i, f in enumerate((A4, C5, E5, D5))]; X.add(sniff(2), a + .22, .12)
# ---- steak and wine ----
printer(at['s_bill4'][0], 2); a, b = at['s_wine']; k = tar(a, at['s_kitchen'][0] - .02, 3, .140, 0, .95); X.add(cork(), steak_.t1 - .05, .30); X.add(gulps(3, .12), steak_.t1 + .02, .14)
a, b = at['s_kitchen']; B.add(bubbling(b - a, 40), a, .10); B.add(housefire(b - a, near=.3), a, .06); [X.add(tick(900), a + .2 + .5 * i, .10) for i in range(4)]
a, b = at['s_fire']; B.add(housefire(room_end - a), a, .10); X.add(whoosh(.5), a - .06, .30); X.add(boom(1.0, 55), a, .40)
a, b = at['s_firemen']; X.add(firesiren(b - a + .1), a - .1, .08); X.add(footsteps(.8, 11, 7, many=4), a, .26); a, b = at['s_good']; X.add(blip(880), a + .12, .06); M.add(pluck(A4, .4), a + .10, .22); M.add(pluck(E5, .5), a + .26, .22)
a, b = at['s_nobody']; [M.add(pad(c, 1.3, .3, .5, 1800), a + i * 1.0, .30) for i, c in enumerate(((A3, C4, Es, A4), (174.6, A3, C4, F4)))]; [M.add(string(f, 1.0, .5), a + .05 + .24 * i, .16, .2) for i, f in enumerate((Es, A4, C5, B4, A4, C5, F4, A4))]; X.add(sniff(2), ask.t1 + .20, .13, -.3)
# ---- well done ----
a, b = at['s_bill5']; printer(a, 2); k = tar(a + .1, room_end - .02, 5, .128, 0, 1.0); a, b = at['s_welldone']; [X.add(crunch(.10), a + .1 + .17 * i, .22, (-.4, .4)[i % 2]) for i in range(7)]; eat(a, b, 10, .10, 4); B.add(crowd(room_end - a, 8), a, .03); a, b = at['s_stands']; X.add(clink(2900), house_.t0 - .02, .20); [X.add(clink(2300 + 230 * i, i), house_.at(12) + .24 + .05 * i, .13, -.5 + .2 * i) for i in range(6)]
# ---- no house ----
B.add(doorwind(TOT - room_end), room_end, .28); X.add(cardboard(.0 * T(.1) + thump(70)[:len(T(.1))]) if 0 else thump(62), house_.t1 + .22, .36); X.add(woodcreak(.7), house_.t1 + .12, .16, .3); X.add(plip(700), house_.t1 + .62, .08)
a, b = at['s_pay']; X.add(crinkle(.35, 4), a + .10, .2); printer(at['s_tip'][0], 2, .18); printer(pay.at(6) - .06, 1, .18); X.add(kaching(), pay.t1 - .02, .26)
a, b = at['s_safe']; X.add(footsteps(b - a, 3.4, 8), a, .14); a, b = at['s_love']; X.add(tick(1500), bye.t1 + .30, .0)
a, b = at['s_waits']; [M.add(string(f, 1.2, .5), a + .02 + .11 * i, .34) for i, f in enumerate((C5, E5, 880.0, 1046.5))]; a, b = at['s_coat']; X.add(footsteps(.5, 6, 9), a, .22); X.add(rub(.35, 200, 1500), end.at(4), .16)
k = tar(end.t0 - .02, TOT - .30, 2, .185, 0, .62, 1.0); [M.add(pad(c, 1.5, .3, .6, 1800), end.t0 + i * 1.11, .24) for i, c in enumerate(((A3, C4, Es, A4), (A3, C4, Es, A4)))]; a, b = at['s_end']; X.add(footsteps(b - a, 3.8, 12, many=2), a, .13)
M.b *= .60
clear_words(E, V, M, X, B, more={'soup': 10, 'kitch': 11, 'lob': 13, 'two': 12, 'well': 11, 'steak': 11, 'five': 11, 'bye': 11, 'end': 13, 'house': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'gg07', V, M, X, B)
