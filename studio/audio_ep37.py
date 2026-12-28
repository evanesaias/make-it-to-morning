import math
from sound_sink import *
from sound_run import lighttune, LIGHT
from sound_raft import filling
from sound_band import bassdrum
from sound_rollbed import barefoot
from sound_ridge import winmotor
import ep37 as E
# One tape and one clock. The clock ticks once a second and stops for nobody. His mom hums on the same beat, and one hears the end of her song, four notes, three times before the car goes down: D, C sharp, B, A. Under the water she gets as far as the note before them. Somebody on the shore hums them, and a week later the tape goes on at exactly that place.
G = E.G; TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
EFFECT['mom'] = lambda x: ontape(x, small=.5, hiss_=0); ROOM['mom'] = (.45, .08, 4200, .08); GAIN['mom'] = 1.04
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); L = E.L; hook, title, no_, belt, win, m1, tape, grab, out, dark, light, down, fin, sun, dry, m2_, end = [L[k] for k, _, _ in E.PLAN]
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def level(x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(x, t0, t1, db=-30.0, fade=.25, cut=False):
    """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
    m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w; Mix.add(M, y, t0, level(y, db + 2.0, t1 - t0))
def chord(ch, t0, d, db=-30.0, seed=1, bright=.9, **k): y = strings(ch, d, seed, bright, **k); Mix.add(M, y, t0, level(y, db + 2.0, d))
def fit(x): x = np.asarray(x)[:n]; return np.pad(x, ((0, n - len(x)), (0, 0))) if x.ndim == 2 else np.pad(x, (0, n - len(x)))
def cut(x, d, r=.03): x = np.asarray(x, np.float64)[:int(d * SR)].copy(); f = min(len(x), int(r * SR)); w = np.linspace(1, 0, f); x[-f:] *= w[:, None] if x.ndim == 2 else w; return x
def shots(levels, default=0.0): return smooth(by_shot(E, levels, default), .04)[:, None]
two = lambda x: np.stack([x, x], 1) if np.asarray(x).ndim == 1 else np.asarray(x)
# ---- her tape, the whole of it, on the beat of the clock ----
T_ = np.zeros(n)
def hum(k0, k1, at_, seed, stop=0.0, last=None):
    N = [list(q) for q in LULLJ[k0:k1]]
    if last: N[-1][1] = last
    y = momsing([tuple(q) for q in N], .5, seed=seed)
    if stop: m = int((sum(b for _, b in N) * .5 + .05) * SR); y = tape_stop(y[:m], stop)
    i = int(at_ * SR); m = min(len(y), n - i); T_[i:i + m] += y[:m]
hum(9, 16, G(-7), 3); hum(0, 16, G(3), 5); hum(4, 16, G(33), 7); hum(0, 16, G(51), 9); hum(0, 12, G(75), 11, .62, 1.6); hum(12, 16, G(124), 13, 0, 2.2)
bi = np.asarray(breath_in(.36)); bi = bi if bi.ndim == 1 else bi.mean(1); bi = bi / np.abs(bi).max() * .16
for q in (G(3) - .36, G(33) - .36, G(51) - .34, G(75) - .34, G(124) - .38): i = int(q * SR); T_[i:i + len(bi)] += bi
RAW = T_ / np.sqrt((T_[np.abs(T_) > .02] ** 2).mean()); CARV = two(ontape(RAW * .25, small=.7, hiss_=.004)); CARV = CARV / np.sqrt((CARV[np.abs(CARV) > .004] ** 2).mean()); ROOMV = reverb(ontape(RAW * .25, small=.35, hiss_=.005), .7, .16, 5200, .14, 9)[:n]; ROOMV = ROOMV / np.sqrt((ROOMV[np.abs(ROOMV) > .004] ** 2).mean()); LOWV = np.stack([filt(filt(CARV[:, 0], 620), 900)] * 2, 1); FARV = fit(reverb(filt(filt(CARV[:, 0], 1500), 260, 'high'), 1.8, .5, 2200, .55, 21)); DEEPV = fit(fromdeep(RAW * .25)); DEEPV = DEEPV / np.sqrt((DEEPV[np.abs(DEEPV) > .004] ** 2).mean())
dbg = lambda d: 10 ** (d / 20) / .62
def lay(x, dbs): M.b[:] += x * shots({k: dbg(v) for k, v in dbs.items()})
lay(CARV, {'s_float': -25, 's_now': -22.5, 's_phone': -26, 's_belt': -26, 's_window': -26, 's_crank': -24.5, 's_voice': -24, 's_tape': -23, 's_only': -22, 's_three': -23.5, 's_dont': -24.5, 's_leave': -19.5, 's_climb': -26})
lay(LOWV, {'s_splash': -27, 's_title': -24, 's_door': -25, 's_climb': -27}); lay(ROOMV, {'s_mom': -22, 's_play': -17.0, 's_ask': -25}); lay(FARV, {'s_climb': -31, 's_black': -31, 's_which': -37}); lay(DEEPV, {'s_under': -27, 's_sing': -20.5})
for i, q in enumerate(E.POPS):      # the last three notes get out of their bubbles
    f, b = LULLJ[9 + i]; y = momsing([(f, (1, 2, 1.6)[i])], .5, seed=20 + i); y = tape_stop(y[:int(.86 * SR)], .62) if i == 2 else y; y = reverb(ontape(y * .7, small=.25, hiss_=0), 1.6, .5, 4200, .30, 5); Mix.add(M, y, q, level(y, -17.5, .5), -.2 + .15 * i); X.add(pop(700 + 90 * i), q - .015, .10, -.2 + .15 * i); X.add(plip(1150 + 160 * i), q, .06, -.2 + .15 * i)
X.add(pop(520), E.EMPTY - .015, .085, 0); X.add(cavedrip(820, .35, 1.4, .5, 3), E.EMPTY, .045, 0)
# ---- rooms: water against a car, a lake at night, under the lake, morning, a bedroom ----
CB = fit(np.stack([filt(filt(q, 1000), 1400) for q in lakeair(TOT + .1, 5).T], 1)); CB = CB / np.abs(CB).max(); BB = fit(np.concatenate([np.asarray(bubbling(9.0, 60, 180, 620, 30 + i)) for i in range(9)])); BB = np.stack([filt(q, 900) for q in BB.T], 1); BB = BB / np.abs(BB).max(); LA = fit(lakeair(TOT + .1, 9)); CR = fit(two(crickets(TOT + .2, 7))); CR = CR / np.abs(CR).max(); r0 = np.random.default_rng(8); UW = np.stack([filt(r0.normal(0, 1, n), [38, 210], 'band') for _ in (0, 1)], 1); UW = UW / np.abs(UW).max()
CARS = ('s_float', 's_now', 's_phone', 's_belt', 's_window', 's_crank', 's_voice', 's_tape', 's_only', 's_three', 's_dont', 's_leave')
B.b += CB * shots({**{k: .070 + .006 * i for i, k in enumerate(CARS)}, 's_dont': .14, 's_leave': .13, 's_climb': .12, 's_splash': .07}); B.b += BB * shots({**{k: .020 + .003 * i for i, k in enumerate(CARS)}, 's_door': .05, 's_under': .11, 's_sing': .10, 's_bottom': .035})
B.b += LA * shots({'s_title': .060, 's_black': .085, 's_which': .075, 's_there': .070, 's_ribbon': .075, 's_hold': .090, 's_pull': .100, 's_under': .080, 's_bubbles': .055, 's_hum': .070, 's_gone': .085, 's_dawn': .080, 's_cant': .060}); B.b += UW * shots({'s_door': .16, 's_sing': .20, 's_bottom': .20, 's_under': .10}); B.b += CR * shots({'s_gone': .022, 's_play': .012, 's_ask': .014, 's_every': .016, 's_mom': .010, 's_hum': .008})
hs = np.random.default_rng(4).normal(0, 1, n); hs = filt(hs, [1200, 7500], 'band'); hs = hs / np.abs(hs).max(); q0, q1 = dry.at(10) + .16, TOT - .42; e = np.clip((np.arange(n) / SR - q0) / .02, 0, 1) * np.clip((q1 - np.arange(n) / SR) / .012, 0, 1); B.b += (hs * e * .030)[:, None]      # the tape is running
# ---- the clock: once a second, and it gets nearer ----
def tk(t, g, f=0): X.add(tick(1900 if f else 2300), t, g, .12); X.add(woodblock(1240 if f else 1500, .06), t, g * .45, .12)
for i in range(1, 34):
    t = G(2 * i)
    if t > at['s_climb'][1] - .05: break
    nm = [f.__name__ for (a, f), b in zip(E.SHOTS, E.STARTS[1:]) if a <= t < b][0]
    if nm == 's_mom': continue
    tk(t, {'s_now': .17, 's_title': .085, 's_door': .045, 's_tape': .10, 's_only': .12, 's_three': .12, 's_leave': .12, 's_climb': .05}.get(nm, .075), i % 2)
    if i > 12: M.add(bassdrum(.9, .5, i), t, .15 + .010 * (i - 12)); M.add(upright(m2(33 if i % 2 else 40), .5, i), t, .13 + .005 * (i - 12), -.1)
tk(G(81), .06, 1); tk(G(83), .07); M.add(bassdrum(1.2, 1.4, 5), G(83), .34)
# ---- into the lake ----
a, b = at['s_splash']; X.add(carsplash(), 0, .85, .10); X.add(bigsplash(1.8, 9, dens=160.0, g2=.6, late=.5), .45, .22, -.4); M.add(upright(m2(33), 1.8, 5), .05, .16); chord([33, 45, 52, 58], .02, 1.4, -30, 3, .8, trem=9.0, att=.01, rel=.6); X.add(creak(.7, 170, 120, 5), 1.05, .07, -.2)
a, b = at['s_float']; X.add(gasp(.40, 2), a + .02, .10, -.2); X.add(creak(.8, 140, 175, 3), a + .75, .06, .3); X.add(cut(slosh(.8, 5, .8), .8), a + .1, .07, -.4)
a, b = at['s_now']; q = G(2); M.add(pizz(45, .6, 3), q, .20, 0); M.add(pizz(57, .5, 3), q, .12, 0); chord([45, 52], q + .02, b - q, -34, 5, .7, trem=8.0, att=.05, rel=.3)
a, b = at['s_title']; q = title.t0 - .02; M.add(bassdrum(1.2, 1.3, 3), a + .10, .38); chord([33, 45, 52, 57, 61], a + .10, b - a - .1, -30, 7, .9, att=.04, rel=.5); M.add(glass(m2(76), 1.6), a + .12, .06, .2)
no = lambda t, g=.20: (X.add(stamp_(), t, g, .05), M.add(upright(m2(38), .5, 3), t + .01, .15, -.05), M.add(upright(m2(37), .6, 4), t + .13, .15, .05))
a, b = at['s_phone']; X.add(dtmf(852, 1477, .10), a + .06, .05, .3); no(no_.at(2) + .02); X.add(whoosh(.3), no_.at(2) + .14, .06, .4)
a, b = at['s_door']; sh = [no_.at(5) - .30, no_.at(5) + .02, no_.at(8), no_.at(10)]
for i, q in enumerate(sh): X.add(clunk(190 + 15 * i, .25), q - .02, .13, -.4); X.add(under(thump(84), 700), q + .14, .22, .3); X.add(squeaky(.09, 620 + 40 * i, i + 2), q + .15, .022, .4)
no(no_.at(5) + .02, .17); [(X.add(boop36() if i == 1 else plopp((250, 205, 300)[i]), no_.at(6) + .04 + .15 * i, .10, .6)) for i in range(3)]; [M.add(pizz(k, .4, 3 + i), no_.at(6) + .04 + .15 * i, .12, .3) for i, k in enumerate((45, 49, 52))]
a, b = at['s_belt']; q = belt.at(2) + .02; X.add(buckle(), q - .03, .34, .2); X.add(whoosh(.28), q + .05, .07, -.2); X.add(clunk(420, .10), q + .30, .05, -.6); M.add(pizz(57, .5, 2), q, .12, 0); M.add(pizz(64, .5, 2), q + .10, .11, 0)
a, b = at['s_window']; q = win.at(2); X.add(ding(m2(81)), q - .02, .075, .1); M.add(harp(m2(69), 1.4, 2), q, .10, -.1); M.add(harp(m2(76), 1.4, 3), q + .09, .09, .1); [X.add(plip(m2(k)), win.at(6) + .06 + .09 * i, .09, -.4 + .4 * i) for i, k in enumerate((69, 73, 76))]
# ---- twelve turns ----
for k, (t0, d) in enumerate([(G(25), .5), (G(26), .5), (G(27), .5), (G(28), .5), (G(29), 1.0), (G(31), 1.0), (G(33), .9), (G(35), .9), (G(51), .5), (G(52), .5), (G(53), .5), (G(54), .5)]):
    X.add(crank37(d, k + 1), t0, (.15, .15, .15, .10, .07, .055, .05, .05, .13, .13, .14, .15)[k], .25)
[(M.add(pizz(k, .5, 4 + i), G(26 + i), .17, .1), M.add(marimba(m2(k + 12), .8, .5, 3 + i), G(26 + i), .11, .1)) for i, k in enumerate((57, 59, 61))]; [(M.add(pizz(k, .5, 4 + i), G(52 + i), .19, .1), M.add(marimba(m2(k + 12), .8, .5, 3 + i), G(52 + i), .13, .1)) for i, k in enumerate((61, 62, 64, 69))]
a, b = at['s_voice']; M.add(glass(m2(81), 1.8), a + .02, .035, .3)
# ---- it is a tape ----
a, b = at['s_tape']; q = tape.at(6); M.add(harp(m2(57), 1.8, 2), q - .02, .10, -.2); M.add(harp(m2(64), 1.8, 3), q + .07, .10, 0); M.add(harp(m2(69), 1.8, 4), q + .16, .10, .2); X.add(reeltick(4, .05), a + .5, .02, 0)
a, b = at['s_mom']; chord([45, 52, 57, 61, 64], a, b - a - .05, -31, 9, .6, att=.35, rel=.35); X.add(lampclick(3, False), tape.at(13) + .10, .09, .3); [M.add(glass(m2(k), 1.6), tape.at(9) - .10 + .13 * i, .045, -.5 + .1 * i) for i, k in enumerate((69, 73, 76, 81, 85))]
a, b = at['s_only']; M.add(upright(m2(38), 1.4, 5), a + .04, .16, 0); chord([38, 50, 57, 62], a + .02, b - a, -34, 11, .6, trem=7.0, att=.1, rel=.2)
# ---- three seconds ----
a, b = at['s_three']; [(X.add(woodblock(900 + 180 * i, .09), G(48 + i), .13, .3), M.add(pizz((50, 52, 54)[i], .5, 5 + i), G(48 + i), .17, .2)) for i in range(3)]
W = np.asarray(filling(at['s_leave'][1] - at['s_three'][0], 420.0, 1000.0)); X.add(W, at['s_three'][0], .055, -.3); RI = two(cut(riverrun(3.2), 3.1, .3)); X.add(RI * np.clip(np.arange(len(RI)) / SR / 1.6, 0, 1)[:, None], at['s_dont'][0], .16, -.2)
a, b = at['s_dont']; y = strings([45, 52, 57, 64], b - a, 13, .9, trem=11.0, att=.2, rel=.05); Mix.add(M, y * np.linspace(.35, 1.25, len(y))[:, None], a, level(y, -28.0, b - a)); [M.add(bassdrum(.8, .4, 9 + i), G(51 + i), .16) for i in range(5)]
a, b = at['s_leave']; chord([45, 52], a, b - a, -36, 15, .5, att=.05, rel=.3); X.add(cut(slosh(.9, 11, .9), .9), a + .4, .06, .4)
a, b = at['s_climb']; X.add(breath_in(.42), a + .02, .075, -.1); X.add(slosh(.9, 4, 1.0), a + .30, .15, -.3); X.add(creak(.6, 180, 260, 9), a + .45, .07, .2); X.add(cut(crash36(2.0, 85), 1.3, .25), b - .52, .30, .2); chord([45, 52, 57, 62, 64], a + .05, b - a - .05, -30, 17, .9, trem=11.0, att=.05, rel=.04)
# ---- nothing ----
a, b = at['s_black']; X.add(filt(gasp(.5, 5), 1800), a + .06, .05, .4); [X.add(filt(slosh(.6, 31 + i, .5), 1500), a + .50 + .55 * i, .055 - .012 * i, .5) for i in range(2)]; M.add(upright(m2(33), 2.4, 7), a + .02, .15, 0)
a, b = at['s_which']; q = dark.at(4); [(M.add(marimba(m2(k), 1.2, .4, 5 + i), q + (.0, .38, .74)[i], .12, (-.7, .7, 0)[i])) for i, k in enumerate((50, 49, 56))]; [X.add(filt(slosh(.6, 41 + i, .5), 1500), a + .15 + .75 * i, .035, .3 - .6 * i) for i in range(2)]
# ---- a light ----
a, b = at['s_there']; q = light.at(2); song(lighttune(.52, 'glass', 2.0, g=1.0), q - .02, at['s_hold'][1], -28.5, fade=.8); M.add(glass(m2(86), 2.2), q - .02, .05, .5)
a, b = at['s_ribbon']; [X.add(cut(slosh(.35, 30 + i, .5), .35), a + .25 + .55 * i, .045, .6 - .35 * i) for i in range(4)]
a, b = at['s_hold']; q = light.at(13); X.add(squish(4), light.at(12) + .14, .11, -.3); X.add(squish(6), q - .02, .11, .3); X.add(breath_in(.4), a + .02, .05, 0)
a, b = at['s_pull']; q = light.at(15); X.add(twang(150, .7), q - .04, .15, .3); M.add(bassdrum(1.3, 1.0, 4), q - .02, .34); [X.add(cut(crash36(1.4, 90 + i), .75, .2), q + .02 + .5 * i, .13 - .02 * i, -.2) for i in range(3)]; [M.add(harp(m2(k), 1.6, i + 2), q + .035 * i, .10, -.4 + .1 * i) for i, k in enumerate((45, 52, 57, 61, 64, 69, 73, 76))]; chord([45, 52, 57, 61, 64], q, b - q, -29, 19, 1.0, trem=8.0, att=.04, rel=.4)
# ---- under ----
a, b = at['s_under']; X.add(deep_groan(1.9, 78, 44, 3, .4), a + .15, .13, -.2); X.add(cut(slosh(1.0, 14, 1.0), 1.0), G(83) - .10, .13, -.1); chord([33, 45, 52], a + .1, b - a, -34, 21, .5, att=.3, rel=.5)
a, b = at['s_sing']; chord([45, 52, 57, 61], a, b - a + .1, -34, 23, .4, att=.3, rel=.6)
# ---- somebody ----
a, b = at['s_hum']; HN = [(LULLJ[i][0] * .7492, bb) for i, bb in ((9, 1), (10, 2), (11, 1))]; H1 = reverb(humming(HN, .5, 1.0, 77), 1.1, .25, 4500, .18, 15); H2 = reverb(humming([(LULLJ[12][0] * .7492, 1), (LULLJ[13][0] * .7492, 1), (LULLJ[14][0] * .7492, 1), (LULLJ[15][0] * .7492, 3)], .5, 1.0, 77), 1.4, .4, 4500, .22, 15)
Mix.add(M, H1, G(95), level(H1, -27.0, 2.0), .15); Mix.add(M, H2, G(99), level(H2, -19.5, 2.2), .15); X.add(gasp(.42, 9), a + .05, .06, -.3); chord([45, 52, 57], a + .05, G(99) - a, -36, 25, .4, att=.5, rel=.5); chord([50, 57, 62], G(99), .98, -33, 26, .5, att=.12, rel=.2); chord([40, 52, 56, 59], G(101), .48, -33, 27, .5, att=.08, rel=.15); chord([45, 52, 57, 61], G(102), 1.3, -31.5, 28, .6, att=.08, rel=.7)
a, b = at['s_gone']; [X.add(barefoot(3 + i, 0) if False else footfall(np.random.default_rng(60 + i)), a + .15 + .45 * i, .035 - .008 * i, .5) for i in range(3)]
# ---- morning ----
a, b = at['s_dawn']; chord([45, 52, 57, 61, 64, 69], a, 2.0, -28.5, 41, 1.0, att=.12, rel=.7); [M.add(harp(m2(k), 1.8, i + 1), a + .04 + .06 * i, .09, -.4 + .1 * i) for i, k in enumerate((57, 61, 64, 69, 73, 76, 81))]; [X.add(bird(3200 + 260 * i, i + 1), a + .25 + .5 * i, .035, .5 - .4 * i) for i in range(3)]; X.add(chain(.9, 4, 16), a + .05, .06, -.5); X.add(winmotor(1.0), a + .1, .045, .5); X.add(cut(riverrun(2.0), 1.9, .3), a, .07, -.6); q = sun.at(4) - .02; X.add(ding(m2(85)), q, .075, .1); M.add(glass(m2(81), 1.6), q, .07, 0)
a, b = at['s_bottom']; song(lull25(.5, 0, 5, 'vibes', True, .7492 / 2, 0, 2.0), G(108), b + .2, -30, fade=.5); [X.add(plopp((230, 330, 300, 380)[i]), a + (.10, .30, .62, 1.0)[i], .045, (-.5, .5, .4, -.4)[i]) for i in range(4)]
a, b = at['s_cant']; q = sun.at(20); chord([50, 57, 62, 66], a, q - a, -32, 43, .7, att=.08, rel=.15); chord([45, 52, 57, 61, 64], q, b - q, -30.5, 44, .8, att=.05, rel=.5); M.add(pizz(45, .7, 3), q, .15, 0); X.add(plip(1300), a + .3, .05, -.3); X.add(plip(1050), a + .95, .05, .2)
# ---- it has to dry ----
a, b = at['s_rinse']; X.add(cut(filling(1.0, 520.0, 700.0), b - a, .06), a, .10, .2); X.add(cut(riverrun(1.0), b - a, .06), a, .08, .2); [M.add(harp(m2(k), 1.2, i + 2), a + .05 + .125 * i, .09, -.2 + .1 * i) for i, k in enumerate((69, 73, 76, 81, 85))]
a, b = at['s_wait']; [X.add(tick(2600 if i % 2 else 2100), a + .02 + (b - a) / 18 * i, .045, .1) for i in range(18)]; [(X.add(bird(3300 + 140 * i, i + 3), a + (b - a) * (i / 3) + (.02 if i else 0), .035, .3) if i < 3 else None) for i in range(3)]; [X.add(cut(crickets(.5, 3 + i), .24, .08), a + (b - a) * ((i + .5) / 3) - .10, .035, -.4) for i in range(3)]; [M.add(marimba(m2(k), .7, .4, 3 + i), a + .02 + (b - a) / 9 * i, .085, -.2 + .05 * i) for i, k in enumerate((57, 61, 64, 61, 64, 69, 64, 69, 73))]
a, b = at['s_play']; q = dry.at(10) + .08; X.add(clunk(240, .2), q, .26, .1); X.add(click(1500), q + .005, .16, .1); X.add(click(2300), q + .075, .09, .1); M.add(harp(m2(57), 2.0, 5), q + .02, .07, 0)
a, b = at['s_ask']; chord([45, 52, 57], a + .2, b - a + .3, -37, 47, .4, att=.6, rel=.6)
a, b = at['s_every']; q = we(end, 1) + .06; [M.add(harp(m2(k), 2.4, i + 2), q + .075 * i, .10, -.3 + .1 * i) for i, k in enumerate((45, 52, 57, 61, 64, 69))]; chord([45, 52, 57, 61, 64], q, 1.0, -33, 49, .7, att=.12, rel=.35); [M.add(glass(m2(k), 1.4), q + .62 + .10 * i, .060, -.5 + .1 * i) for i, k in enumerate((81, 85, 88))]
X.add(clunk(230, .2), TOT - .43, .22, .3); X.add(click(1500), TOT - .425, .14, .3)
for q in (X, M, B): q.b[-int(.008 * SR):] *= np.linspace(1, 0, int(.008 * SR))[:, None]
def dipword(l, i, g=.22):
    """One word that is heard wrong gets everything else out of its way."""
    a_, b_ = l.words[i][1] - .06, l.words[i][2] + .05; t_ = np.arange(n) / SR; k = 1 - (1 - g) * np.clip(np.minimum((t_ - a_) / .05, (b_ - t_) / .06) + 0, 0, 1); [q.b.__imul__(k[:, None]) for q in (X, M, B)]
if __name__ == '__main__':
    clear_words(E, V, M, X, B, more={k: 10.5 for k, _, _ in E.PLAN} | {'title': 9.5, 'hook': 11, 'out': 10.5, 'tape': 12})
    dipword(tape, 19, .30); shot_levels(E, V, M, X, B); mixdown(E, 'ep37', V, M, X, B)
