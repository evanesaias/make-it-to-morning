import math
from sound_rattle import *
from sound_raft import rubbery
from sound_more import strum as ukestrum, UKE
import ep35 as E
# She has the last word in every line of the tune, as long as she is there: three beats for a guitar with a spring in its amplifier, and on the fourth, tss, tss. When she has left, nobody answers any more. The bag talks through a telephone from the first word on (whoever listens closely hears the three tones at 7:40 before it does).
# Somebody hums: the six notes of the light, for the first time with a voice. An owl asks the same question as the bag. In the morning the tune is in major, and at the very end she says her two words after all.
TOT = E.TOTAL; n = int(TOT * SR)
EFFECT['bag'] = bagged35; ROOM['bag'] = (.35, .05, 1900, .10); GAIN['bag'] = 1.10; EFFECT['phone'] = phone35; ROOM['phone'] = (.5, .08, 4000, .08); GAIN['phone'] = 1.04
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); L = E.L; hook, why, title, walk, v1, t1, v2, t2, v3, t3, v4, t4, go, bye, v5, how, sun, end = [L[k] for k, _, _ in E.PLAN]
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; S0 = lambda k: at[k][0]; S1 = lambda k: at[k][1]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def level(x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(x, t0, t1, db=-30.0, fade=.25, cut=False, rise=0.0):
    """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
    m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w
    if rise: q = np.linspace(rise, 1, len(y)); y = y * (q[:, None] if y.ndim == 2 else q)
    Mix.add(M, y, t0, level(y, db + 2.0, t1 - t0))
def chord(ch, t0, d, db=-30.0, seed=1, bright=.9, **k): y = strings(ch, d, seed, bright, **k); Mix.add(M, y, t0, level(y, db + 2.0, d))
def curve(keys): return np.interp(np.arange(n) / SR, [k[0] for k in keys], [k[1] for k in keys])[:, None]
def fit(x): x = np.asarray(x)[:n]; return np.pad(x, ((0, n - len(x)), (0, 0))) if x.ndim == 2 else np.pad(x, (0, n - len(x)))
def cut(x, d, r=.03): x = np.asarray(x, np.float64)[:int(d * SR)].copy(); f = min(len(x), int(r * SR)); w = np.linspace(1, 0, f); x[-f:] *= w[:, None] if x.ndim == 2 else w; return x
def stopped(x, d, s=.35): x = np.asarray(x, np.float64)[:int(d * SR)]; return np.stack([tape_stop(x[:, i], s) for i in (0, 1)], 1) if x.ndim == 2 else tape_stop(x, s)
r_ = np.random.default_rng(3); foot = lambda t, g=.12, pan=0.0, i=0: X.add(footfall(np.random.default_rng(40 + i)), t, g, pan)
no = lambda t, g=.30: (X.add(stamp_(), t, g, .05), M.add(upright(m2(39), .5, 3), t + .01, .20, -.05), M.add(upright(m2(38), .6, 4), t + .13, .20, .05))
# ---- the place: grass in a little wind by day, crickets by night, and one room in the morning ----
W_ = np.stack([filt(r_.normal(0, 1, n), [180, 1500], 'band') for _ in (0, 1)], 1); W_ = W_ / W_.std() * (.55 + .45 * smooth(np.interp(np.arange(n), np.linspace(0, n, 60), r_.uniform(0, 1, 60)), .3))[:, None]
B.b += W_ * curve([(0, 1), (S0('s_inside') - .01, 1), (S0('s_inside'), .3), (S1('s_inside') - .01, .3), (S1('s_inside'), 1.2), (S0('s_watch'), .8), (S0('s_dawn') - .06, .8), (S0('s_dawn'), 0), (S0('s_never') - .01, 0), (S0('s_never'), .9), (S1('s_never') - .01, .9), (S1('s_never'), 0), (TOT, 0)]) * .0050
CR = fit(st2(crickets(TOT + .2, 7))); CR = CR / np.abs(CR).max(); inn = lambda k, v: [(S0(k) - .01, v[0]), (S0(k), v[1]), (S1(k) - .01, v[1]), (S1(k), v[2])]
B.b += CR * curve([(0, 0), (S0('s_title'), 0), (S0('s_miles'), .30), (S0('s_run'), .30), (S0('s_slow') - .01, .1), (S0('s_slow') + .1, .7), (S0('s_sir'), .55), (S0('s_know') - .01, .5), (S0('s_know'), .15), (S0('s_watch'), .4), (t2.at(3), .4), (t2.at(5), 1), *inn('s_hum', (.9, .35, .8)), (S0('s_still'), 1.0), *inn('s_phone', (1.0, .25, 0)), *inn('s_heard', (0, 0, 1.0)), (S1('s_lights') - .05, 1.0), (S1('s_lights'), 0), (TOT, 0)]) * .030
rm = np.stack([filt(r_.normal(0, 1, n), [90, 620], 'band') for _ in (0, 1)], 1); B.b += rm / rm.std() * .0034
# ---- sunset ----
a, b = at['s_bite']; q = hook.at(4) - .10; X.add(chomp(), .02, .30, -.1); X.add(rattler(q + .55, seed=50, att=.01, rel=.3), .0, .30, -.45); M.add(twangy(m2(40), 1.8, 3, .3), .02, .34, 0); M.add(twangy(m2(46), 1.6, 5, .3), .03, .16, .2); X.add(cork(), we(hook, 4) + .02, .20, 0); X.add(cut(boing(210, .5), .3), we(hook, 4) + .05, .08, .1)
a, b = at['s_pack']; q = hook.at(11); X.add(rustle(.30, 12), a + .02, .06, 0); X.add(squeaky(.12, 700, 4), a + .05, .035, 0); X.add(through35(rattler(.5, seed=51), 2600), a + .06, .10, 0); X.add(rubbery(.28, 200), q - .34, .06, 0); X.add(zipper(.40), we(hook, 11) - .36, .22, .1); X.add(through35(rattler(.5, seed=52), 1500), we(hook, 11) + .04, .11, 0)
a, b = at['s_doctor']; q = why.at(6); G = snaketune(0, 8, .36, major=True, answer=0, seed=1); song(stopped(G, q - a + .06, .30), a + .01, q + .06, -29.0, cut=True); X.add(pop(620), a + .02, .10, .3); [X.add(clap(), a + .42 + .22 * i, .035, .5) for i in range(5) if a + .5 + .22 * i < q]; no(q + .01, .32); X.add(through35(rattler(.7, seed=53), 1700), we(why, 9) + .04, .15, -.4)
a, b = at['s_inside']; q = why.at(11); X.add(through35(rattler(.35, seed=54), 2200), a + .01, .08, 0); M.add(glock(1174.7, .9), q - .05, .12, .1); M.add(glock(1568.0, 1.0), q + .05, .11, .2); song(under(st2(tone(110, 2.4) * adsr(2.4, .2, .3)), 500), a + .05, b, -37); X.add(cut(hiss(.35), .35), we(why, 15) + .06, .055, 0)
a, b = at['s_title']; X.add(bassdrum(1.1, 1.2, 3), a + .10, .42); X.add(whoosh(.35), a - .05, .10); M.add(twangy(m2(40), 2.2, 9, .4), a + .11, .34, -.1); [M.add(twangy(m2(q_), 2.0, 11 + i, .4), a + .11 + .03 * i, .13, -.3 + .2 * i) for i, q_ in enumerate((47, 52, 55, 59))]; [foot(a + .25 + .449 * i, .05, 0, i) for i in range(4)]; X.add(through35(tss(.14), 3000), a + 1.55, .05, .3); X.add(through35(tss(.14, 51), 3000), a + 1.75, .04, .3)
a, b = at['s_miles']; song(snaketune(0, 5, .40, seed=2, foot=1.0), a + .02, b, -30.0, cut=True); X.add(knock(), a + .06, .16, .3); [X.add(squeaky(.07, 2300, 7 + i), we(walk, 2) + .10 + .13 * i, .045, .3) for i in range(2)]
a, b = at['s_run']; song(snaketune(0, 8, .185, seed=3, foot=1.6, answer=0), a + .01, b - .01, -29.0, cut=True); [foot(a + .04 + math.pi / 17 * i, .13, -.1 + .2 * (i % 2), i) for i in range(7) if a + .05 + math.pi / 17 * i < b]; X.add(rattler(b - a - .02, 44, seed=57, att=.05, rel=.02), a, .20, -.35); [X.add(squeaky(.06, 2500, 9 + i), a + t_, .03, .5) for i, t_ in enumerate((.18, .55, .80))]
a, b = at['s_slow']; q = walk.at(13); [M.add(pizz(m, .4, i), a + .10 + .37 * i, .15, -.2 + .1 * i) for i, m in enumerate((40, 43, 45)) if a + .1 + .37 * i < q + .35]; [foot(a + .05 + .745 * i, .035, 0, i + 9) for i in range(2)]; [X.add(through35(dial35(i, .075), 2300), b - .30 + .095 * i, .060, -.2) for i in range(3)]
# ---- 7:40 ----
a, b = at['s_sir']; M.add(twangy(m2(28), 1.8, 21, .35), we(v1, 0) + .10, .26, 0); X.add(heartbeat(), we(v1, 0) + .22, .11, -.3); M.add(twangy(m2(51), 1.4, 23, .45), we(v1, 3) + .06, .11, .2)
a, b = at['s_talks']; M.add(twangy(m2(40), 1.6, 25, .3), we(t1, 1) + .02, .26, 0); M.add(twangy(m2(46), 1.6, 26, .3), we(t1, 1) + .05, .16, .1); X.add(through35(tss(.14), 2400), we(t1, 1) + .22, .09, .3)
a, b = at['s_know']; q = t1.at(5); X.add(squeaky(.09, 900, 5), a + .10, .035, -.1); X.add(squeaky(.10, 1250, 6), we(t1, 5) - .02, .045, .2); X.add(squeaky(.08, 1450, 8), we(t1, 5) + .11, .035, .3)
a, b = at['s_watch']; q1, q2 = v2.at(3), v2.at(6); song(snaketune(16, 22, .42, seed=5, lead=.8, foot=.8, answer=0), a + .02, b, -32.5, fade=.1); X.add(buckle(), q1 - .22, .10, -.3); X.add(rustle(.25, 15), q1 - .1, .035, 0); X.add(click(700), q1 + .34, .16, .2); X.add(beeper(.05, 2500), q1 + .40, .035, .2); X.add(ding(1318.5), q1 + .53, .075, .3); X.add(keyring(.55), q2 - .46, .05, .5); X.add(clink(1900, 7), q2 + .08, .10, .2); X.add(ding(1568.0), q2 + .23, .075, .3)
a, b = at['s_balloon']; q0, q1, q2 = t2.at(2), t2.at(6), t2.at(9); song(snaketune(0, 9, .36, seed=6, foot=.8, answer=.9), a + .02, b, -31.5, cut=True); X.add(whoosh(.75), q0 + .02, .10, 0); [X.add(blownup(d_, f_, 3 + i, g_ > .12), t_, g_, .2) for i, (t_, d_, f_, g_) in enumerate(((q0 + .20, .32, 620, .10), (q0 + .66, .32, 760, .10), (we(t2, 9) - .16, .46, 980, .17)))]; X.add(boing(190, .5), we(t2, 9) + .28, .11, .2)
# ---- four times no ----
a, b = at['s_cut']; X.add(clink(2790, 3), a + .02, .10, .2); X.add(sweep(3200, 6800, .18) * adsr(.18, .01, .12), a + .02, .012, .2); no(max(v3.at(1) + .10, a + .30), .24)
a, b = at['s_ice']; [X.add(clink(f_, 11 + i), a + .03 + .06 * i, .06, .2) for i, f_ in enumerate((2400, 1900, 2150))]; no(v3.at(4) + .08, .24)
a, b = at['s_tie']; X.add(rustle(.35, 21), a + .05, .06, -.2); X.add(rub(.25, 500, 3000), a + .45, .05, -.3); no(v3.at(8) + .01, .24)
a, b = at['s_norun']; q = v3.at(13); [foot(a + .06 + math.pi / 17 * i, .11, -.1 + .2 * (i % 2), i + 3) for i in range(9) if a + .06 + math.pi / 17 * i < q - .05]; X.add(through35(rattler(max(.2, q - a), 44, seed=58), 2600), a + .02, .09, -.3); X.add(rub(.30, 300, 2600), q + .01, .15, .1); no(we(v3, 13) - .06, .28)
a, b = at['s_lot']; song(snaketune(0, 8, .40, seed=7, foot=.8, answer=0), a + .02, b, -31.0, fade=.12); X.add(through35(tss(.14), 2600), we(t3, 8) + .06, .07, .3); X.add(through35(tss(.14, 51), 2600), we(t3, 8) + .24, .05, .3); X.add(tick(900), t3.at(3) + .52, .035, .2)
# ---- somebody hums ----
a, b = at['s_hum']; [X.add(woodcreak(.10, 260 + 40 * i, 420, 3 + i), a + .34 + .13 * i, .016, -.5 + .25 * i) for i in range(5)]
def hums(t, notes, bt, g, pan=-.45, far=0.0, fil=None):
    """The light, with a voice: notes of its six."""
    s = 0.0; q = []
    for f, be in notes: q.append((s, be * bt * .98, 71 + 12 * math.log2(f / 440.0), 0)); s += be * bt
    y = hum6(q, seed=5, far=far, wet=.20)[1]; y = np.stack([fil(y[:, i]) for i in (0, 1)], 1) if fil else y; X.add(y, t, g, pan)
hums(t3.t1 + .20, LIGHT[:3], .58, .26)
a, b = at['s_who']; X.add(owlasks(), v4.t1 + .02, .17, -.1)
a, b = at['s_nobody']; M.add(pizz(40, .5, 3), a + .10, .13, -.2); M.add(pizz(39, .5, 4), a + .62, .13, .2)
a, b = at['s_stick']; X.add(whoosh(.5), a - .02, .05, 0); chord([40, 47, 52, 55], a + .05, b - a - .1, -37, 31, .6, att=.6, rel=.4); [M.add(glass(f, 1.8), t_, g_, p_) for f, t_, g_, p_ in ((587.33, we(t4, 4) + .04, .055, -.3), (880.0, we(t4, 8) + .06, .055, .2))]
a, b = at['s_long']; X.add(slide_whistle(330, 1320, .85), a + .22, .020, .1); [M.add(harp(m2(q_), 1.2, i), a + .22 + .085 * i, .05, -.3 + .06 * i) for i, q_ in enumerate((52, 55, 59, 64, 67, 71, 76, 79, 83))]; song(lighttune(.50, 'glass', 2.0, g=1.0, notes=LIGHT[:3]), we(t4, 14) + .05, b + .15, -31.0, fade=.4)
a, b = at['s_should']; q = go.at(9); song(snaketune(0, 6, .40, major=True, seed=8, foot=.8, answer=0), a + .02, b, -31.0, fade=.08); X.add(pop(620), a + .02, .10, .3); X.add(cut(rattler(.4, seed=55), .4), a + .55, .025, .5); X.add(ding(1318.5), we(go, 9) + .03, .11, .3); X.add(ding(1568.0), we(go, 9) + .12, .08, .3)
a, b = at['s_back']; q1 = go.at(14); [foot(a + .06 + .30 * i, .07, -.5, i + 5) for i in range(3)]; [M.add(upright(m2(m), .7, i), a + .06 + .42 * i, .22, -.05) for i, m in enumerate((40, 39, 38, 37, 36)) if a + .1 + .42 * i < b]; X.add(woodcreak(.35, 150, 260, 9), a + .70, .035, -.1); X.add(zipper(.45), we(go, 14) + .01, .13, .4)
a, b = at['s_letgo']; X.add(slither(1.5), a + .05, .10, -.1); X.add(rustle(.2, 33), a + .02, .06, .3); X.add(thump(70), a + .10, .16, .2); M.add(upright(m2(35), 1.2, 7), we(go, 21) + .03, .22, 0)
# ---- not a word ----
a, b = at['s_leaves']; q = bye.at(2); X.add(slither(max(.4, q - a), 24), a + .02, .085, .2); X.add(slither(.6, 25), b - .47, .085, .6); song(snaketune(0, 4, .42, seed=9, answer=0, foot=0), a + .05, q - .02, -32.0, cut=True); X.add(squeaky(.07, 1300, 12), we(bye, 6) + .10, .030, .4); X.add(tick(900), we(bye, 6) + .28, .035, .4)
a, b = at['s_still']; M.add(twangy(m2(28), 2.0, 31, .35), we(v5, 0) + .10, .28, 0); M.add(twangy(m2(51), 1.6, 32, .5), we(v5, 0) + .30, .10, .2); X.add(heartbeat(), we(v5, 0) + .32, .10, -.4); X.add(heartbeat(), we(v5, 4) + .02, .12, -.4)
a, b = at['s_phone']; X.add(rustle(.25, 41), a + .03, .05, -.3); song(under(st2(tone(110, 2.4) * adsr(2.4, .2, .3)), 500), a + .05, b, -37); M.add(glock(784.0, .9), we(how, 5) + .02, .11, 0); M.add(glock(1174.7, .9), we(how, 5) + .11, .10, .1)
a, b = at['s_called']; ks = [how.at(8) + .02, how.at(8) + .34, how.at(8) + .62]; [X.add(dial35(i, .16), k_, .11, (-.4, 0, .4)[i]) for i, k_ in enumerate(ks)]; [M.add(pizz(m, .4, i), k_ + .01, .14, (-.4, 0, .4)[i]) for i, (k_, m) in enumerate(zip(ks, (52, 55, 59)))]; X.add(through35(tone(440, .5) + tone(480, .5), 2400) * adsr(.5, .03, .05), we(how, 10) + .03, .055, 0)
a, b = at['s_heard']; X.add(crowd(b - a + .1), a, .020, 0); [X.add(click(1500 + 200 * (i % 3)), a + .08 + .11 * i + .03 * math.sin(i * 7), .025, .5) for i in range(9)]; X.add(slurp(.5), we(how, 13) + .03, .06, .5)
a, b = at['s_lights']; song(lighttune(.42, 'glass', 2.0, g=1.0), a + .02, b + .35, -28.5, fade=.5); [foot(a + .1 + .19 * i, .04, .5, i) for i in range(6)]; X.add(peawhistle(), a + .20, .035, .5)
# ---- morning ----
a, b = at['s_dawn']; chord([40, 47, 52, 56, 59], a, b - a + .1, -31, 41, .9, att=.25, rel=.4); [M.add(harp(m2(q_), 1.8, i), a + .05 + .07 * i, .09, -.3 + .08 * i) for i, q_ in enumerate((64, 68, 71, 76, 80, 83, 88))]; X.add(chirps(3, 3400), a + .35, .035, .5)
a, b = at['s_doc']; T0 = a; song(snaketune(0, 16, .40, major=True, seed=10, foot=.7, answer=0, tail=1.6), a + .02, S1('s_same'), -31.0, fade=.2); [X.add(beeper(.07, 1318), a + .30 + .80 * i, .020, -.5) for i in range(3)]; X.add(crinkle(.20, 4), a + .12, .06, -.4)
a, b = at['s_same']; [X.add(pop(430 + 60 * i), a + .04 + .07 * i, .060, -.5 + .14 * i) for i in range(8)]; X.add(cork(), sun.at(11) + .17, .10, 0); [X.add(tick(1200 + 90 * i), sun.at(14) + .08 + .06 * i, .035, -.5 + .14 * i) for i in range(8)]; [X.add(tss(.10, 50 + i % 4), we(sun, 15) + .06 + .055 * i, .022, -.6 + .17 * i) for i in range(8)]
a, b = at['s_never']; X.add(beeper(.06, 2500), a + .06, .035, 0); X.add(beeper(.06, 2500), a + .18, .035, 0); X.add(tss(.15), we(end, 4) + .17, .16, .1); X.add(tss(.15, 51), we(end, 4) + .35, .13, .1); M.add(upright(m2(40), .8, 5), a + .05, .20, 0)
a, b = at['s_needed']; M.add(upright(m2(40), 1.0, 51), we(end, 8) + .01, .22, 0); M.add(twangy(m2(47), .9, 52, .2), we(end, 8) + .02, .07, .1)
hums(we(end, 8) + .14, LIGHT[:3], .50, .24, .25, 0.0, lambda x: filt(x, 260, 'high') + .25 * phone35(x)); X.add(click(900), we(end, 8) + .06, .05, .25); X.add(cork(), TOT - .98, .08); X.add(click(1700), TOT - .40, .12)
for q in (X, M, B): q.b[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))[:, None]
def dipword(l, i, g=.22):
    """One word that is heard wrong gets everything else out of its way."""
    a_, b_ = l.words[i][1] - .06, l.words[i][2] + .05; t_ = np.arange(n) / SR; k = 1 - (1 - g) * np.clip(np.minimum((t_ - a_) / .05, (b_ - t_) / .06) + 0, 0, 1); [q.b.__imul__(k[:, None]) for q in (X, M, B)]
if __name__ == '__main__':
    clear_words(E, V, M, X, B, more={'hook': 11, 'why': 10, 'title': 9.5, 'walk': 10.5, 'v1': 12, 't1': 10.5, 'v2': 11.5, 't2': 10.5, 'v3': 11.5, 't3': 10, 'v4': 13, 't4': 10.5, 'go': 10, 'bye': 11, 'v5': 12, 'how': 10.5, 'sun': 10, 'end': 11})
    [dipword(l, i) for l, i in ((t3, 8), (v2, 6))]; shot_levels(E, V, M, X, B); mixdown(E, 'ep35', V, M, X, B)
