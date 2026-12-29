from dd_sound import *
import math
import dds14 as E
# The balloon has a tune of its own: a singing saw over a celesta in A flat, four slow beats. It never gets faster, louder or lower, whatever is going on around it. Everything else (drums, brass, sirens, officers) comes and goes in B flat minor and leaves it alone.
TOT = E.TOTAL; V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, job, fear, fire, count, call, down, end = [E.L[k] for k, _, _ in E.PLAN]; A = E.A
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V)
BEAT = .56
def saw_(f, d): d = d + .10; t = T(d); fr = f * (1 - .05 * np.exp(-t / .05)) * (1 + .013 * np.sin(2 * np.pi * 5.6 * t) * np.clip(t / .25, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR; return (np.sin(ph) + .12 * np.sin(2 * ph) + .05 * np.sin(3 * ph)) * adsr(d, .07, .14)
def cel(f, d=1.0): t = T(1.1); return (np.sin(2 * np.pi * f * t) + .30 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / .10)) * decay(1.1, .32)
SAW = notes('Ds5:2 C5:1 Gs4:1 As4:3 -:1 C5:1.5 Cs5:.5 C5:1 As4:1 Gs4:3 -:1 F5:2 Ds5:1 C5:1 Cs5:2 As4:2 C5:1 As4:1 G4:1 As4:1 Gs4:3 -:1')
CEL = notes('Gs4 Ds5 C5 Ds5 G4 Ds5 As4 Ds5 F4 C5 Gs4 C5 Cs4 Gs4 F4 Gs4 Gs4 Ds5 C5 Ds5 As4 F5 Cs5 F5 Ds4 As4 G4 As4 Gs4 Ds5 C5 Ds5')
LOW = notes('Gs2:4 Ds2:4 F2:4 Cs2:4 Gs2:4 As2:4 Ds2:4 Gs2:4')
PLACE = [0]
def tune(a, b, g=1.0, low=1.0):
    """Always from the same clock: the tune is where it would have been anyway."""
    for S, v, k, p in ((SAW, lambda f, d: saw_(f, d), .085, .1), (CEL, lambda f, d: cel(f), .060, -.2), (LOW, lambda f, d: upright(f, .9) + .5 * upright(f * 2, .9), .24 * low, 0)):
        t, i = .02, 0
        while t < b - .05:
            f, n = S[i % len(S)]; t1 = t + n * BEAT
            if f and t >= a - .02: M.add(v(f, min(n * BEAT, max(.1, b - t))), t, k * g, p)
            t = t1; i += 1
def brass(ns, t, d=.34, g=.06): [M.add(filt(np.tanh(sum(np.sin(2 * np.pi * N[n] * k * T(d) + k) / k for k in range(1, 7)) * 1.3), 2600) * adsr(d, .03, .10), t, g, .2 * (i - 1)) for i, n in enumerate(ns)]
def sdrum(t, g=.10): M.add(filt(white(.11), [700, 6500], 'band') * decay(.11, .03), t, g, .1)
def roll(a, b, g=.05): [sdrum(a + .07 * i, g * (.6 + .4 * i / max(1, (b - a) / .07))) for i in range(int((b - a) / .07))]
def march(a, b, g=1.0, beat=.28):
    t, i = a, 0
    while t < b - .06: sdrum(t, .09 * g * (1 if i % 4 == 0 else .55)); (M.add(upright(N[('As1', 'F2')[(i // 2) % 2]] * 2, .4), t, .26 * g) if i % 2 == 0 else None); t += beat; i += 1
def bang(t, g=.3, p=0): X.add(sonic(1.1, 314 + int(t * 7) % 9), t, g, p); X.add(peak1(filt(white(.35), [600, 5200], 'band') * decay(.35, .05)), t, g * .35, p)
def shot(t, g=.2, p=0): X.add(thump(70), t, g, p); X.add(peak1(filt(white(.2), [300, 3000], 'band') * decay(.2, .04)), t, g * .4, p)
# ---- under fire ----
tune(0, at('s_guns')[0], 1.0)
a, b = at('s_open'); [bang(.05 + .30 * i * 1.6, .22, .5 * (-1) ** i) for i in range(9)]
a, b = at('s_candle'); [bang(a + q, .16, .5) for q in (.15, .5)]; X.add(crackle(.8, 60), a, .04)
a, b = at('s_own'); X.add(stamp_(), A(hook, 'own') - .06, .28)
a, b = at('s_crew'); X.add(paper(.24), a, .16); X.add(whoosh(.5), a + .5, .08); B.add(crickets(at('s_six')[0] - a, 7, 5), a, .05)
a, b = at('s_six'); [X.add(tick(1700 if i % 2 else 1350), a + .1 + .14 * i, .07) for i in range(int((b - a - .2) / .14))]; [X.add(pop(400 + 60 * i), a + .10 + .72 * i, .07, (-.4, .4, -.4, .4)[i]) for i in range(4)]
a, b = at('s_wind'); X.add(doorwind(b - a, 5), a, .10); X.add(click(1500), a + .3, .08)
a, b = at('s_aim'); X.add(clank(200, .5), a + .1, .10); X.add(ding(988), A(job, 'miss') - .10, .06)
a, b = at('s_window'); X.add(paper(.24), a, .16); B.add(chatter(6), a + .1, .05); [X.add(flutter(.2, 14), a + .2 + .3 * i, .08, .5 * (-1) ** i) for i in range(4)]
a, b = at('s_sub'); X.add(paper(.24), a, .16); B.add(lapping(b - a), a, .12); X.add(ping(880), a + .5, .06); q = A(fear, 'shelled'); shot(q, .35, -.2); X.add(incoming_(.42, 900, 500), q + .03, .04); bang(q + .45, .30, .5)
a, b = at('s_light'); X.add(gasp(.4), a + .15, .10); 
# ---- everything goes up ----
a, b = at('s_guns'); e = at('s_col')[0]; tune(a, e, .95, .6); march(a, at('s_smoke')[0], 1.1, .27)
[shot(a + .05 + .27 * i, .30, (-.5, 0, .5)[i % 3]) for i in range(int((b - a) / .27))]; X.add(firesiren(2.2, .6), a, .05)
a, b = at('s_up'); [X.add(incoming_(.4, 500, 1500), a + .15 * i, .03, .5 * (-1) ** i) for i in range(4)]
a, b = at('s_smoke'); B.add(doorwind(b - a, 6), a, .10); [bang(a + .2 + .9 * i, .08, .5 * (-1) ** i) for i in range(2)]; q = A(fire, 'looked') + .1; brass(('As3', 'Cs4', 'F4'), q, .5, .05); X.add(motor(b - q, 40, 44) * adsr(b - q, .2, .1), q, .08)
a, b = at('s_more'); [bang(a + .05 + .24 * i, .20, .5 * (-1) ** i) for i in range(6)]; march(a, b, 1.0, .27)
# ---- officers ----
tune(e, at('s_five')[0] - .05, .95, .8)
for k, w, ns in (('s_col', A(count, 'twenty'), ('As3', 'Cs4', 'F4')), ('s_army', A(count, 'one'), ('Gs3', 'C4', 'F4')), ('s_navy', A(count, 'none'), ('F3', 'As3', 'Cs4'))): a, b = at(k); X.add(paper(.20), a + .30, .07); brass(ns, w - .08, .34, .05); X.add(stamp_(), w - .05, .20); roll(a + .15, w - .15, .035)
# ---- the men who knew ----
a, b = at('s_scope'); [bang(a + .3 + .54 * i, .11, .6 * (-1) ** i) for i in range(6)]; X.add(click(1300), a, .12)
a, b = at('s_phone'); [bang(a + q, .07, .7) for q in (.1, .6, 1.1, 1.6)]; X.add(static(.25), a + .1, .06, -.3); X.add(pop(500), A(call, "that's") - .04, .07)
a, b = at('s_order'); X.add(static(.3), a + .05, .10); B.add(mains(b - a), a, .03); q = A(call, 'shoot'); X.add(static(.2), q - .30, .08); brass(('As2', 'As3', 'E4'), q - .05, .5, .06); X.add(stamp_(), q - .04, .22)
a, b = at('s_none'); X.add(paper(.24), a, .16); B.add(crickets(b - a, 7, 6), a, .06); X.add(tap(210), A(down, 'no') + .1, .16)
a, b = at('s_rain'); [X.add(clink(1200 + 170 * (i % 6), i), a + .1 + .17 * i, .05, .6 * math.sin(i * 2.1)) for i in range(11)]; [X.add(clank(240 + 40 * i, .3), a + .3 + .5 * i, .06, .4 * (-1) ** i) for i in range(3)]
a, b = at('s_drive'); X.add(thump(70), a + .02, .35); X.add(crunch(.25), a + .04, .16)
a, b = at('s_bed'); X.add(flutter(.25, 12), a + .02, .14); X.add(thump(90), a + .05, .22)
# five candles: one note
a, b = at('s_five'); [M.add(saw_(N[n], b - a - .3) * adsr(b - a - .2, .4, .8)[:len(saw_(N[n], b - a - .3))], a + .05, .030, p) for n, p in (('Gs3', -.2), ('Ds4', .2))]; M.add(upright(N['Gs2'], 1.2), a + .05, .2)
# ---- and the balloon ----
tune(end.t0 - .1, end.t1 + .10, 1.0)
a, b = at('s_and'); X.add(whoosh(.8), a, .07); a, b = at('s_board'); X.add(paper(.24), a, .16); X.add(paper(.3), a + .8, .08)
a, b = at('s_float'); B.add(lapping(b - a), a, .09); [X.add(gull(1450, 2), a + .5, .02, .6)]
a, b = at('s_job'); B.add(doorwind(TOT - a, 5), a, .10); X.add(ding(1244.5), A(end, 'job') - .06, .06)
[M.add(cel(N[n]), end.t1 + .16 + .10 * i, .10, -.2 + .15 * i) for i, n in enumerate(('Gs4', 'C5', 'Ds5', 'Gs5'))]; M.add(upright(N['Gs2'], 1.0), end.t1 + .16, .28)
clear_words(E, V, M, X, B, music=.86, more={'hook': 10, 'fire': 9, 'call': 9, 'end': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'dds14', V, M, X, B, music=.86)
