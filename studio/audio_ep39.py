from sound_ash import *
from sound_more import heartbeat
import ep39 as E
# The ice cream truck three streets away plays our tune, and then the ash gets into it. At night the same tune is slow, in minor, and has gaps. Crickets until 11:52, then none. The big one is only breath, weight, and three hummed notes. In the last second the truck starts again, and that is how the film begins.
lerp, out_cubic, clamp, ramp = E.lerp, E.out_cubic, E.clamp, E.ramp
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
EFFECT['soft'] = lambda x: x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160); ROOM['soft'] = ROOM['narrator']; GAIN['soft'] = 1.02
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); L = E.L; hook, why, title, radio, land, gap, grow, know, spots, light, sun, gone, end = [L[k] for k, _, _ in E.PLAN]
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def level(x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(x, t0, t1, db=-30.0, fade=.25, cut=False, to=None):
    """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
    m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w; Mix.add(to or M, y, t0, level(y, db + 2.0, t1 - t0))
def chord(ch, t0, d, db=-30.0, seed=1, bright=.9, **k): y = strings(ch, d, seed, bright, **k); Mix.add(M, y, t0, level(y, db + 2.0, d))
def fit(x): x = np.asarray(x)[:n]; return np.pad(x, ((0, n - len(x)), (0, 0))) if x.ndim == 2 else np.pad(x, (0, n - len(x)))
def cut(x, d, r=.03): x = np.asarray(x, np.float64)[:int(d * SR)].copy(); f = min(len(x), int(r * SR)); w = np.linspace(1, 0, f); x[-f:] *= w[:, None] if x.ndim == 2 else w; return x
def shots(levels, default=0.0): return smooth(by_shot(E, levels, default), .04)[:, None]
two = lambda x: np.stack([x, x], 1) if np.asarray(x).ndim == 1 else np.asarray(x)
unit = lambda x: x / np.abs(x).max()
# ---- rooms: a street in July, the same street behind glass, rain, a morning ----
AS_ = unit(fit(ash39(TOT + .1, 5))); ASI = unit(np.stack([filt(q, 2300) for q in AS_.T], 1)); CR = unit(fit(two(crickets(TOT + .2, 7)))); CRI = unit(np.stack([filt(filt(q, 1500), 2400) for q in CR.T], 1)); RN = unit(fit(rainfall(TOT + .1))); RI = unit(np.stack([filt(q, 1400) for q in RN.T], 1)) if RN.ndim == 2 else unit(two(filt(RN, 1400))); RN = two(RN)
OUT = ('s_snow', 's_out', 's_flake', 's_shards', 's_title', 's_row', 's_pan', 's_gap', 's_shoulders', 's_head', 's_walks', 's_upto', 's_ties', 's_leaves')
B.b += AS_ * shots({**{k: .080 for k in OUT}, 's_snow': .055, 's_volcano': .045, 's_gap': .10, 's_shoulders': .11, 's_head': .11, 's_ties': .10}); B.b += ASI * shots({k: .11 for k in ('s_radio', 's_watch', 's_isnt', 's_stand', 's_face', 's_paper')})
t_ = np.arange(n) / SR; shut_ = radio.at(4) + .04; stop_ = gap.at(5); c0 = np.clip((shut_ - t_) / .05, 0, 1); c1 = np.clip((t_ - shut_) / .05, 0, 1) * np.clip((stop_ - t_) / .06, 0, 1); B.b += CR * (c0 * .095)[:, None] * (1 - .7 * ((t_ > at['s_volcano'][0]) & (t_ < at['s_volcano'][1])))[:, None] + CR * c1[:, None] * shots({'s_row': .080, 's_pan': .080, 's_gap': .090}) + CRI * c1[:, None] * shots({'s_towel': .070, 's_watch': .090, 's_radio': .080})
q0 = sun.at(3) - .15; rr_ = np.clip((t_ - q0) / .7, 0, 1) * np.clip((at['s_empty'][0] - t_) / .25, 0, 1); B.b += RN * rr_[:, None] * shots({'s_rain': 1.2, 's_wash': 1.35, 's_shoulders2': 1.0})
def birds(a, b, g=.05, seed=1, step=.62): [X.add(chirps(seed + i, 3500 + 260 * ((i * 7) % 4), 4 + (i * 3) % 4), t, g * (.7 + .3 * ((i * 5) % 3) / 2), (-.7, .6, -.2, .8)[i % 4]) for i, t in enumerate(np.arange(a, b - .3, step))]
def radio_(t, off, d, g=.10, pan=0.0): X.add(cut(radio39_(off, d + .05), d, .10), t, g, pan)
# ---- it is snowing, in July ----
e_ = .16; a, b = at['s_snow']; q = hook.at(7) - .04; J = truck39(cone39(0, 4, e_, 'marimba', low=0, comp=.6), .40); J = J.mean(1); y = tape_stop(J[:int((q + .10) * SR)], 1.05); y = np.stack([y, y * .8], 1); Mix.add(M, y, 0, level(y, -25.5, 1.4), .15)
X.add(chirps(5, 3700, 4), .52, .05, -.3); X.add(slurp(.30), .62, .035, .3)
a, b = at['s_out']; [M.add(pizz(k, .5, 2 + i), hook.at(4 + i) - .02, .16 + .03 * i, 0) for i, k in enumerate((50, 53, 57))]; X.add(doorslam(.8), q - .10, .52, .05); M.add(upright(m2(38), .9, 3), q, .20, 0); X.add(cut(splat(1.0, 5), .5, .2), q + .16, .10, -.1); X.add(creak(.25, 260, 200, 4), hook.at(4) - .02, .05, .1); X.add(clunk(520, .10), q + .32, .08, .1); X.add(chatter(5, .075, 3), q + .42, .035, .05)
a, b = at['s_flake']; q = a + .33; X.add(clink(3900, 2, .3), q, .15, -.1); M.add(glass(m2(93), 1.4), q, .07, -.1); X.add(whoosh(.28, False), a + .06, .035, 0); q = why.at(2) + .03; X.add(rim(), q, .15, .3); M.add(pizz(50, .5, 3), q, .19, .2); M.add(pizz(49, .6, 4), q + .14, .17, .2)
a, b = at['s_shards']; X.add(whoosh(.30), a + .02, .07, .4); q = why.at(4); X.add(stone(420, .16, 2), q - .02, .28, -.4); X.add(stone(610, .14, 5), q + .09, .16, -.4); q = why.at(6); X.add(clink(3300, 3, .3), q - .02, .20, .4); M.add(glass(m2(88), 1.4), q - .02, .11, .4); X.add(powder39(.95, 3), why.at(7) - .02, .15, 0); chord([50, 57, 62, 65], a, b - a, -34, 5, .6, trem=7.0, att=.2, rel=.2)
a, b = at['s_volcano']; X.add(boom(2.0, 46), a - .02, .50, -.3); X.add(avalanche(2.9, .8), a, .20, -.3); X.add(thunder(2.6, 726, .2, .7), a + .05, .16, -.2); M.add(bassdrum(1.4, 1.6, 4), a - .02, .34); chord([38, 50, 53, 57, 62], a, b - a, -29.5, 7, 1.0, trem=9.0, att=.06, rel=.4); q = why.at(14); X.add(pop(520), q, .10, .1); [M.add(marimba(m2(k), .8, .4, i), q + .13 * i, .13, -.4 + .16 * i) for i, k in enumerate((50, 53, 57, 60, 62, 65))]
a, b = at['s_title']; chord([38, 50, 57, 62, 65, 76], a + .10, b - a - .15, -29.5, 11, .9, att=.05, rel=.5); M.add(bassdrum(1.2, 1.3, 3), a + .10, .34); song(cone39(0, 1, .22, 'glass', True, 0, 0), a + .12, b + .3, -31, fade=.6)
# ---- what the radio says ----
a, b = at['s_radio']; X.add(squelch(.10, 3), a, .06, 0); radio_(a + .04, 0, b - a - .05, .15); q = radio.at(4) + .04; X.add(squeaky(.24, 430, 5), q - .28, .05, 0); X.add(rub(.30, 300, 1800), q - .28, .10, 0); X.add(under(thump(95), 900), q - .01, .34, 0); X.add(clunk(260, .2), q, .20, 0); song(cone39(0, 1, .20, 'pizz', True, .8, .9), a + .10, b, -30.5, fade=.2)
a, b = at['s_towel']; q = radio.at(7) + .10; X.add(rub(max(.2, q - a - .05), 200, 1300), a + .05, .10, -.3); X.add(squish(4), q - .10, .15, 0); X.add(squish(7), q + .16, .10, .3); [X.add(plip(700 + 160 * i), a + .25 + .3 * i, .05, .2) for i in range(3)]; [M.add(pizz(k, .5, 3 + i), a + .05 + .4 * i, .14, -.2) for i, k in enumerate((45, 49, 50))]; radio_(a, 2.4, b - a, .045)
a, b = at['s_row']; [(M.add(pizz(k, .5, 3 + i), radio.at(12) + .02 + .19 * i, .15, -.6 + .3 * i), X.add(click(1300 + 120 * i), radio.at(12) + .02 + .19 * i, .06, -.6 + .3 * i)) for i, k in enumerate((57, 62, 65, 69, 74))]; M.add(upright(m2(38), 1.0, 5), radio.at(14) - .02, .18, 0); chord([50, 57, 62, 65], radio.at(14) - .02, b - radio.at(14), -33, 15, .6, att=.05, rel=.25)
# ---- it comes down on everything ----
a, b = at['s_watch']; es = .205; w0 = a + .02; stopm = gap.at(6) - .02; song(cone39(0, 5, es, 'harp', True, .8, .7), w0, stopm, -30.0, cut=True); X.add(slurp(.40), a + 1.30, .05, .2); X.add(sizzle(.5), a + .2, .012, .2)
a, b = at['s_pan']; q = land.at(9) - .02; X.add(under(thump(75), 500), q, .16, -.1); X.add(creak(.5, 118, 98, 6), q + .02, .06, -.1); q = land.at(11) - .02; X.add(whoosh(.30), q - .34, .035, 0); X.add(clank(640, .5), q, .12, 0); q = land.at(13) - .02; X.add(whoosh(.30), q - .34, .035, 0); X.add(squeaky(.15, 760, 6), q, .06, 0); X.add(boop36(), q + .05, .10, 0)
a, b = at['s_gap']; X.add(bell(196, 2.2), gap.t0 - .02, .035, -.6); chord([50, 51], stopm, b - stopm + .1, -33, 17, .5, trem=6.0, att=.25, rel=.25); M.add(glass(m2(81), 2.2), gap.at(7) - .02, .06, 0)
a, b = at['s_isnt']; q = gap.at(11) + .02; M.add(bassdrum(1.3, 1.5, 5), q, .44); M.add(upright(m2(38), 1.4, 5), q, .20, 0); M.add(glass(m2(86), 2.0), q, .08, -.3); M.add(glass(m2(87), 2.0), q + .02, .07, .3); X.add(gasp(.34, 3), q + .10, .10, 0); X.add(clink(2100, 5), q + .20, .06, .2); chord([38, 45, 50, 51], q, b - q, -31, 19, .7, trem=8.0, att=.05, rel=.12)
# ---- it grows ----
a, b = at['s_shoulders']; chord([38, 50, 53, 57], a, b - a, -32, 21, .8, trem=9.0, att=.3, rel=.1); q = grow.at(2); X.add(tape_zip(.44), q - .16, .14, -.4); [X.add(tick(1700 + 90 * i), q - .16 + .042 * i, .05, -.4) for i in range(10)]; X.add(pop(560), q + .04, .10, -.3); X.add(powder39(.7, 7), a + .10, .025, 0)
a, b = at['s_head']; q = grow.at(7) - .02; Y = choir7([50, 57, 62, 65], b - a - .05, 3, 5); Y = np.asarray(Y); Mix.add(M, Y * np.linspace(.35, 1.2, len(Y))[:, None] if Y.ndim == 2 else two(Y), a + .02, level(Y, -28.5, 1.0)); M.add(bassdrum(1.4, 1.6, 7), q, .42); M.add(upright(m2(38), 1.4, 5), q, .16, 0); X.add(chirps(9, 3300, 2), q + .30, .035, 0)
# ---- it does not know ----
a, b = at['s_stand']; X.add(bigair39(False, 1.3, 1), a + .05, .16, 0); X.add(bigair39(True, 1.5, 2), a + 1.25, .22, 0); q = know.at(5) + .02; X.add(woodcreak(.5, 90, 190, 5), q, .035, 0); M.add(upright(m2(33), 1.6, 5), a + .02, .18, 0); chord([45, 50, 53], a, b - a, -35, 23, .5, att=.4, rel=.3); X.add(heartbeat(1.0, 2, .2, 420), a + .7, .10, 0); X.add(heartbeat(1.0, 3, .2, 420), a + 1.6, .10, 0)
a, b = at['s_face']; X.add(under(thump(70), 400), a + .30, .26, 0); X.add(squeaky(.14, 980, 4), a + .34, .03, .2); X.add(bigair39(True, 1.0, 6), a + .32, .30, 0); M.add(bassdrum(1.2, 1.1, 8), a + .30, .30); chord([44, 50, 56], a + .05, b - a - .1, -31, 25, .8, trem=11.0, att=.1, rel=.04)
a, b = at['s_paper']; X.add(cut(paper39(.40, 2, 1.4), .40), a + .01, .10, -.1); q = know.at(14); X.add(paper39(b - q - .05, 5, 2.0), q, .045, -.1); W_ = cone39(0, 2, .125, 'whistle', low=0, comp=0, wet=.15); song(W_, a + .46, b - .02, -27.5, fade=.02); [M.add(pizz(k, .35, 3 + i), a + .46 + .25 * i, .10, .2) for i, k in enumerate((50, 57, 50, 57, 45, 57))]
# ---- three summers ----
a, b = at['s_seed']; q1 = spots.at(15) - .02; song(cone39(0, 4, .15, 'uke', False, 1.0, 1.0), a + .02, q1, -26.5, cut=True); birds(a + .1, b, .045, 3, .8); X.add(shaker(b - a - .1, .15, (1, .4, .7, .4)), a + .04, .035, -.2)
for i, w in enumerate((2, 6, 8)): t = spots.at(w) + (-.05 if i == 0 else 0); X.add(ding(m2((86, 88, 90)[i])), t, .055, .3); X.add(pop(600 + 60 * i), t, .08, .3)
a, b = at['s_toes']; X.add(cut(rainfall(b - a + .1, 5), b - a, .1), a + .05, .10, .1); q = q1 + .02; M.add(tuba(m2(38), .6), q, .24, 0); M.add(tuba(m2(37), .7), q + .17, .20, 0); [X.add(squeaky(.07, 520 + 60 * i, i + 2), q + .06 + .075 * i, .065, -.5 + .2 * i) for i in range(6)]; X.add(plopp(240), q, .12, -.3)
# ---- twenty past two ----
a, b = at['s_walks']; X.add(bell(196, 2.0), light.t0 - .02, .030, -.6); X.add(bell(196, 2.0), light.t0 + .62, .026, -.6); [X.add(barefoot(3 + i, 0), t, .055 - .002 * i, .6 - .06 * i) for i, t in enumerate(np.arange(a + .5, at['s_upto'][0] + .8, .40))]; [X.add(filt(crunch(.12), 1800), t + .02, .030, .6 - .06 * i) for i, t in enumerate(np.arange(a + .5, at['s_upto'][0] + .8, .40))]
q = light.at(4) - .02; song(lighttune(.54, 'glass', 2.0, g=1.0), q, at['s_leaves'][1] - .2, -24.5, fade=.6); M.add(glass(m2(86), 2.2), q, .05, .4); X.add(bigair39(False, 1.5, 8), at['s_upto'][0] + .20, .11, -.1)
a, b = at['s_ties']; q = light.at(12); X.add(rub(.34, 900, 5200), a + .12, .055, 0); X.add(rub(.22, 1200, 6500), q - .02, .055, .1); X.add(under(pop(420), 1500), q + .26, .08, 0); M.add(harp(m2(74), 1.8, 4), q + .24, .09, -.1); M.add(harp(m2(81), 1.8, 5), q + .33, .08, .1)
a, b = at['s_leaves']; Y = hum25([((98.0, 131.0), .9)], .42, 3, .9, .2); song(Y, a + .50, a + 1.0, -24.5, fade=.7); [X.add(barefoot(12 + i, 0), a + .05 + .40 * i, .035 - .008 * i, .7) for i in range(3)]
# ---- it rains ----
a, b = at['s_rain']; chord([38, 50, 57, 62, 66, 69], a + .05, 2.6, -28.5, 41, 1.0, att=.7, rel=.6); [M.add(harp(m2(k), 1.8, i + 1), a + .25 + .16 * i, .085, -.4 + .1 * i) for i, k in enumerate((62, 66, 69, 74, 78, 81))]; X.add(thunder(2.6, 726, .05, 1.0), a + .3, .05, .5); [X.add(drip(700 + 90 * (i % 4)), sun.at(3) - .3 + .16 * i, .05, -.5 + .2 * (i % 6)) for i in range(6)]; birds(a + .15, a + .9, .035, 11)
song(cone39(0, 2, .19, 'harp', False, .9, .8), sun.at(6), sun.at(13) - .06, -30.0, fade=.25)
a, b = at['s_wash']; [X.add(clink(1500 + 210 * (i % 4), i), a + .06 + .105 * i, .030, -.4 + .2 * (i % 5)) for i in range(int((b - a - .1) / .105))]; X.add(under(thump(75), 500), sun.at(10) - .02, .12, -.1); X.add(clank(640, .5), sun.at(12) - .02, .10, 0); X.add(drain(.8, 420, 190), sun.at(12) + .1, .030, .1)
a, b = at['s_shoulders2']; q = sun.at(14) - .06; [M.add(harp(m2(k), 1.7, i + 1), q + .070 * i, .125 - .005 * i, .4 - .1 * i) for i, k in enumerate((86, 81, 78, 74, 69, 66, 62, 57, 50))]; X.add(bigair39(True, 1.3, 9, .25), q + .15, .10, 0); X.add(cut(slurp(.5), .5), q + .1, .02, 0); chord([50, 57, 62], a, q - a + .1, -33, 45, .6, att=.15, rel=.2)
# ---- like it always was ----
a, b = at['s_empty']; c = at['s_always']; song(cone39(0, 2, .165, 'uke', False, 1.0, 1.0), a + .02, gone.at(5) + .30, -27.0, fade=.25); birds(a + .05, c[1], .05, 21, .55); M.add(glass(m2(86), 1.8), a + .30, .05, .3)
a, b = c; song(cone39(2, 4, .165, 'pizz', False, .0, .9), a + .05, b, -30.0, fade=.10)
for i in range(5): t = a + (math.pi * (i + .5)) / 7.4 + .06; X.add(under(thump(48), 420), t, .26 - .012 * i, -.2 + .1 * i); X.add(squish(3 + i, 210.0), t + .01, .07, -.2 + .1 * i); M.add(tuba(m2((38, 45, 38, 45, 38)[i]), .28), t, .10, -.1)
a, b = at['s_door']; q1 = end.at(4); X.add(creak(.42, 190, 300, 7), a + .02, .11, -.1); [(X.add(under(thump(52), 420), a + .40 + .42 * i, .30, -.1 + .1 * i), X.add(floorboard(.40, .8), a + .42 + .42 * i, .06, 0)) for i in range(2)]; X.add(creak(.30, 280, 210, 9), q1 - .55, .07, -.1); X.add(clunk(230, .25), q1 - .22, .26, -.1); X.add(under(thump(90), 700), q1 - .22, .20, -.1); X.add(rub(.55, 200, 1300), q1 - .02, .10, 0); [X.add(squish(5 + i, 260.0), b - .62 + .20 * i, .075, .1) for i in range(2)]
radio_(a + .1, 0.0, end.at(5) + .25 - a, .055, .3); [M.add(pizz(k, .4, 3 + i), a + .42 + .28 * i, .11, 0) for i, k in enumerate((50, 57, 53, 57, 50, 57, 53))]; birds(a + .1, a + 1.0, .025, 31)
# ---- it heard that, too ----
a, b = at['s_behind']; z = TOT - 1.0; q = end.at(7) + .60; X.add(under(thump(64), 500), q, .34, .2); X.add(powder39(.35, 9), q, .035, .2); M.add(bassdrum(1.2, 1.4, 6), q, .36); M.add(upright(m2(38), 1.4, 5), q, .17, 0); X.add(bigair39(True, 1.2, 4), q + .10, .20, .3); M.add(glass(m2(86), 1.6), q, .05, .3); M.add(glass(m2(87), 1.6), q + .02, .045, -.3); radio_(a, 7.0, z - a, .030, .5)
Y = truck39(cone39(3, 5, e_, 'marimba', low=0, comp=.6), .50); Y = Y[:int(8 * e_ * SR)]; Mix.add(M, Y, TOT - 8 * e_, level(Y, -27.0, 8 * e_), .15); X.add(click(1500), z + .62, .13, .1); X.add(pop(620), z + .635, .13, .1); M.add(harp(m2(74), 1.0, 5), z + .635, .09, .1)
for q in (X, M, B): q.b[-int(.008 * SR):] *= np.linspace(1, 0, int(.008 * SR))[:, None]
def dipword(l, i, g=.22):
    """One word that is heard wrong gets everything else out of its way."""
    a_, b_ = l.words[i][1] - .06, l.words[i][2] + .05; t_ = np.arange(n) / SR; k = 1 - (1 - g) * np.clip(np.minimum((t_ - a_) / .05, (b_ - t_) / .06) + 0, 0, 1); [q.b.__imul__(k[:, None]) for q in (X, M, B)]
if __name__ == '__main__':
    clear_words(E, V, M, X, B, more={k: 10.5 for k, _, _ in E.PLAN} | {'title': 9.5, 'hook': 11, 'end': 11})
    dipword(title, 4, .4); dipword(title, 5, .4); dipword(end, 5, .4)
    shot_levels(E, V, M, X, B); mixdown(E, 'ep39', V, M, X, B)
