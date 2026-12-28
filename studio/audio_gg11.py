from audio_freeze import *
from sound_greg import *
import gg11 as E
# GG11. A sneaky tiptoe tune in E minor on pizzicato strings, upright bass and finger snaps: eight notes to a bar, one for every leg. A theremin joins when he is afraid. Everything stops for Greg's screams. In the yard the same tune in major on uke, and at the end twice as fast.
ep = 'gg11'; EFFECT.update(narrator=tight, deep=deep); GAIN.update(narrator=1.0, deep=1.12, donna=1.10, guy=1.04, kids=1.0); TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); L = E.L; w = E.w
def shout(x): y = x + .55 * filt(x, 1500, 'high'); return np.tanh(y / (np.abs(y).max() + 1e-6) * 2.4)
def choir_(x):
    """One small voice becomes a school."""
    r = np.random.default_rng(3); z = .7 * x.copy()
    for i in range(16): q = resample_poly(x, 100, int(100 * r.uniform(.90, 1.16))); k = int(r.uniform(0, .07) * SR); m = min(len(q), len(z) - k); z[k:k + m] += q[:m] * r.uniform(.25, .5)
    return np.tanh(z / (np.abs(z).max() + 1e-6) * 1.6)
EFFECT.update(donna=shout, kids=choir_); put_voices(E, V); at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; s = lambda n: at[n][0]
MEL = (0, None, 3, None, 7, None, 6, 7, 8, None, 7, None, 3, None, None, None, 5, None, 8, None, 12, None, 11, 12, 10, None, 7, None, 3, 2, 0, None); BAS = (0, 0, 5, 7); R = 329.6; F = lambda n: R * 2 ** (n / 12)
def sneak(a, b, k=0, e=.158, g=1.0, major=False, th=False, lead=None):
    t = a
    while t < b - .05:
        j = k % 32; m = MEL[j]
        if m is not None: m = m + (major and m in (3, 8, 10)); M.add(lead(F(m)) if lead else string(F(m), .35, .7), t, .20 * g, .2); th and j % 4 == 0 and M.add(theremin(F(m + 12), min(.55, b - t)), t, .045 * g, -.2)
        if j % 4 == 0: M.add(upright(F(BAS[j // 8] - 24 + (7 if j % 8 == 4 else 0)), .32), t, .46 * g)
        if j % 4 == 2: M.add(snap(), t, .13 * g, -.3)
        M.add(brush(.035), t, (.06 if j % 2 else .035) * g, .35); t += e; k += 1
    return k
S_ = dict(voice='am_fenrir', ph='ˈaɪiː', rough=.7, vib=.008)
def aah(t, d, f1=760, g=.50, pan=0, **k): X.add(scream(d, f1 * .6, f1, **{**S_, **k}), t, g, pan)
u_ = lambda f: uke(f, .5)
k = sneak(.05, s('s_kill') - .04); k = sneak(s('s_calm'), L['good2'].t0 - .12, k); k = sneak(s('s_stay'), L['stay2'].t0 - .06, k); k = sneak(s('s_weave'), s('s_thru') - .03, 0, .132, 1.0); sneak(s('s_kar'), L['kar'].t1 + .05, 0, .105, 1.1, th=True); k = sneak(s('s_guy'), L['guy'].t1 + .02, 0, .158, 1.0, th=True)
k = sneak(s('s_kids'), L['kids2'].t0 - .10, 16, .125, 1.1); k = sneak(s('s_glass'), s('s_carry') - .02, 0, .145, 1.1); sneak(s('s_carry'), L['glass2'].t0 - .06, 0, .135, 1.1, True, lead=u_); k = sneak(s('s_next'), s('s_pull') - .02, 0, .158, .9); sneak(L['next2'].t1 + .10, TOT, 0, .088, 1.15, th=True)
for key in E.DEEP: X.add(boom(.45, 44), L[key].t0 - .16, .14)
def shower(a, b, g=.05): B.add(filt(white(b - a), [900, 6500], 'band') * adsr(b - a, .02, .04), a, g)
shower(0, s('s_drain'), .045); X.add(squeaky(.16, 1500), .25, .05); X.add(humming(((196, 1), (220, 1), (196, 1), (165, 2)), .22), .15, .07); X.add(drip(900), s('s_drain') + .15, .14); X.add(gulps(2), L['man2'].t1 - .02, .10)
X.add(clunk(300, .3), s('s_kill') + .02, .2); [X.add(clap(), s('s_kill') + .25 + .2 * i, .10, (-.4, .4)[i % 2]) for i in range(3)]; X.add(orch_hit(82.4, .4), s('s_kill2') - .02, .20); X.add(whoosh(.18), s('s_kill2') - .14, .16)
X.add(creak(.4, 220, 330), s('s_calm') + .03, .07); X.add(chatter(9, .07), s('s_scared') + .15, .13); X.add(whine(.6, 480), L['calm2'].t1 - .05, .08); [X.add(chomp(), s('s_pizza') + .15 + .24 * i, .17) for i in range(5)]; X.add(splat(.4), L['good'].t1 - .02, .16)
X.add(crinkle(.3), s('s_stay') + .02, .12); X.add(footsteps(.8, 9, 3), s('s_stay') + .2, .06); X.add(slide_whistle(1200, 500, 1.0), s('s_down') + .05, .055); X.add(clink(1500, 2), L['stay2'].t0 - .05, .10)
a, b = at['s_aah']; aah(a, b - a - .05, 940, .60); X.add(dishes(.7, 20), a + .05, .22); X.add(boom(.6, 52), a, .3); X.add(slurp(.35), L['day'].t1 - .02 if 0 else s('s_day') + .02, .08)
for n, f in (('s_day1', 860), ('s_day2', 980), ('s_day3', 900)): a, b = at[n]; aah(a, b - a - .02, f, .52); X.add(whoosh(.10), a - .05, .12)
shower(*at['s_day1'], .06); X.add(clunk(180, .4), s('s_day2'), .2)
[X.add(squeaky(.07, 1300 + 130 * (i % 4)), s('s_weave') + .08 + .13 * i, .06, (-.5, .5)[i % 2]) for i in range(9)]; [X.add(tick(1900 - 300 * (i % 2)), s('s_nine') + .04 + .07 * i, .09) for i in range(9)]; X.add(shimmer((784, 988, 1175, 1568)), s('s_nine') + .1, .06); X.add(big_yawn(.8), s('s_thru') + .15, .10); X.add(footsteps(1.2, 4, 3), s('s_thru'), .16)
a = s('s_ass'); X.add(crackle_ice(.4), a, .20); X.add(twang(150, .5), a + .02, .16); X.add(string(196, .8, .9), a + .02, .20)
for q in range(8): t = s('s_kar') + .05 + .24 * q; t < s('s_guy') - .1 and (X.add(whoosh(.13), t, .17, (-.5, .5)[q % 2]), t > L['kar'].t1 and aah(t + .05, .16, 840 + 60 * (q % 3), .22))
X.add(slurp(.5), L['kar2'].t1 + .02, .16); X.add(footsteps(.9, 4, 5), s('s_guy'), .26); X.add(clank(240, .3), w('guy', 'tank') + .12, .13); X.add(creak(.5, 180, 280), s('s_looks') + .1, .08); X.add(crinkle(.3), s('s_lease') - .02, .20); X.add(orch_hit(110, .3), s('s_lease') + .04, .10); X.add(crickets(.7), L['guy2'].t1 + .02, .06)
X.add(liftding(1), s('s_kids') - .05, .10); X.add(pitter(1.6, 60), s('s_kids'), .24); X.add(shouting(ep, 1.3, words=('Yay!', 'Woo!'), name='kid'), s('s_kids') + .05, .05); X.add(boom(.8, 46), s('s_400') + .02, .34); X.add(pitter(1.1, 160, 2), s('s_400'), .28); X.add(squeaky(.12, 1800), L['kids2'].t1 + .1, .06)
a, b = at['s_AAH']; aah(a, s('s_him') - a - .12, 960, .62, fall=.4); X.add(orch_hit(65.4, .6), a, .24); X.add(boom(1.0, 44), a, .4); X.add(whoosh(.3), s('s_lampy') - .12, .20); X.add(creak(.6, 260, 420), s('s_lampy') + .1, .14); X.add(pitter(.6, 120, 3), s('s_lampy'), .16)
X.add(thump(60), s('s_him') + .02, .4); X.add(clunk(140, .4), s('s_him') + .06, .25)
a = s('s_glass'); X.add(slide_whistle(1300, 420, .55), a + .16, .06); X.add(clunk(420, .5), a + .74, .30); X.add(glass(1174, 1.2), a + .74, .16); X.add(glass(880, .8), a + .95, .06); X.add(rub(.9, 500, 5200), s('s_paper') + .12, .13); [X.add(squeaky(.08, 1100), s('s_paper') + .3 + .31 * i, .07) for i in range(4)]
[X.add(bird(3000 + 300 * (i % 3), i + 1), s('s_carry') + .2 + 1.1 * i, .06, (-.6, .6)[i % 2]) for i in range(4)]; X.add(pitter(1.6, 70, 4), s('s_carry'), .20); aah(s('s_carry') + .15, .9, 900, .07); X.add(glass(1046, .5), w('glass', 'outside') + .1, .06)
shower(s('s_next'), s('s_burn'), .045); X.add(big_yawn(.6, 240), s('s_next') + .1, .07); X.add(pitter(.9, 18, 5), s('s_next'), .20); a = w('next', 'pull'); X.add(tape_zip(.35), a + .02, .18); [X.add(ping(1800 + 90 * i, .1), a + .04 + .03 * i, .04) for i in range(8)]; X.add(gasp(.3), s('s_shit') - .12, .10); X.add(crackle_ice(.3), s('s_shit') + .02, .08)
X.add(orch_hit(73.4, .5), s('s_two') - .04, .16); a = L['next2'].t1 + .13; aah(a, s('s_burn') - a - .03, 960, .42, -.4); aah(a + .03, s('s_burn') - a - .06, 800, .42, .4, voice='am_michael', seed=4)
X.add(orch_hit(65.4, .5), s('s_burn') - .02, .20); [X.add(bird(2900, 2), s('s_burn2') + .4, .04)]; X.add(pitter(2.2, 50, 6), s('s_burn2'), .14); a = L['burn'].t1 + .12; X.add(squeaky(.14, 1500), a, .12, -.2); X.add(squeaky(.14, 1250), a + .22, .12, .2); X.add(breath_out(.6), a + .30, .14)
M.b *= .85; clear_words(E, V, M, X, B, more={q: 10 for q in L}); shot_levels(E, V, M, X, B); mixdown(E, ep, V, M, X, B)
