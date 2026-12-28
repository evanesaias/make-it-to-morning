from sound_space import *
from sound_run import lighttune, LIGHT
from sound_sink import underwater
from sound_more import heartbeat, laughter
import ep38 as E
lerp, out_cubic, clamp, ramp = E.lerp, E.out_cubic, E.clamp, E.ramp
# A waltz that never lands: our own tune in Lydian. As long as the sun is up it has a bass. At sunset the bass floats up and away, and there is not one deep note until the helmet comes off (only on Earth, for two seconds, there is a floor). From "over your ears" on everything goes through water, and one hears his heart. Only the light is clear.
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); CLR = PeakMix(TOT); L = E.L; hook, true, tell, back, night, title, climb, deaf, valve, line_, light, wait, off, sun, snork, end = [L[k] for k, _, _ in E.PLAN]
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def level(x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(x, t0, t1, db=-30.0, fade=.25, cut=False, to=None):
    """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
    m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w; Mix.add(to or M, y, t0, level(y, db + 2.0, t1 - t0))
def chord(ch, t0, d, db=-30.0, seed=1, bright=.9, **k): y = strings(ch, d, seed, bright, **k); Mix.add(M, y, t0, level(y, db + 2.0, d))
def fit(x): x = np.asarray(x)[:n]; return np.pad(x, ((0, n - len(x)), (0, 0))) if x.ndim == 2 else np.pad(x, (0, n - len(x)))
def cut(x, d, r=.03): x = np.asarray(x, np.float64)[:int(d * SR)].copy(); f = min(len(x), int(r * SR)); w = np.linspace(1, 0, f); x[-f:] *= w[:, None] if x.ndim == 2 else w; return x
def shots(levels, default=0.0): return smooth(by_shot(E, levels, default), .03)[:, None]
two = lambda x: np.stack([x, x], 1) if np.asarray(x).ndim == 1 else np.asarray(x)
BT = .36; BAR = 3 * BT
def bassline(t0, bars, g=.17, b0=0): [M.add(upright(m2(LOW38[(b0 + b) % 8]), .9, 3 + b), t0 + b * BAR, g, -.05) for b in range(bars)]
# ---- rooms: the inside of a helmet, the control room, the lock, the cabin. Outside there is nothing ----
HEL = ('s_hook', 's_work', 's_wet', 's_tell', 's_again', 's_climb', 's_wipe', 's_valve', 's_leak', 's_lock')
F = fit(two(fan38(TOT + .1))); F = F / np.abs(F).max(); r0 = np.random.default_rng(8); UW = np.stack([filt(r0.normal(0, 1, n), [120, 420], 'band') for _ in (0, 1)], 1); UW = UW / np.abs(UW).max(); BB = fit(np.concatenate([np.asarray(bubbling(9.0, 46, 240, 760, 30 + i)) for i in range(9)])); BB = np.stack([filt(q, 1500) for q in two(BB).T], 1); BB = BB / np.abs(BB).max(); RA_ = fit(two(radioair(TOT + .1, 4))); RA_ = RA_ / np.abs(RA_).max()
B.b += F * shots({**{k: .050 for k in HEL}, 's_true': .012, 's_ways': .010, 's_sunset': .035, 's_earth': .0, 's_nodown': .012, 's_blind': .030, 's_dog': .008, 's_follow': .030, 's_off': .022, 's_cups': .012, 's_morning': .016, 's_snork': .014, 's_end': .040})
B.b += BB * shots({'s_climb': .030, 's_wipe': .050, 's_blind': .085, 's_deaf': .050, 's_valve': .045, 's_leak': .040, 's_follow': .035, 's_glow': .050, 's_lock': .035, 's_squeeze': .020}); B.b += UW * shots({'s_wipe': .10, 's_blind': .18, 's_deaf': .10, 's_valve': .10, 's_leak': .08, 's_dog': .05, 's_follow': .10, 's_glow': .10, 's_waves': .04, 's_lock': .06, 's_squeeze': .05}); B.b += RA_ * shots({'s_tell': .030, 's_drink': .040, 's_again': .030, 's_ways': .018})
def br(t, out=True, d=.85, g=.10, seed=1, fear=0.0): X.add(hbreath(out, d, seed, fear), t, g, 0)
# ---- a fishbowl ----
a, b = at['s_hook']; X.add(cut(slosh(1.3, 5, 1.0), 1.25), 0, .16, -.2); X.add(cut(gurgle38(1.6, 5), 1.46, .10), 0, .28, .1); X.add(hbreath(False, .34, 3), .04, .10, 0); [X.add(plip(900 + 170 * i), .30 + .27 * i, .06, -.4 + .3 * i) for i in range(4)]; M.add(pizz(50, .7, 3), .02, .22, 0); M.add(pizz(56, .7, 4), hook.at(4) - .04, .20, .1); X.add(tok38(4), hook.at(4) + .02, .10, 0); chord([50, 57], .05, b - .05, -34, 3, .7, trem=9.0, att=.02, rel=.10)
a, b = at['s_space']; q = a + .02; M.add(bassdrum(1.3, 1.6, 4), q, .44); chord([38, 50, 57, 62, 66, 68], q, b - a + .1, -26, 5, 1.0, att=.05, rel=.5); [M.add(glass(m2(k), 2.0), q + .05 + .09 * i, .075, -.5 + .2 * i) for i, k in enumerate((74, 78, 80, 85, 86))]; X.add(pop(620), a + (b - a) * .55, .07, 0)
# ---- it says so in the log ----
a, b = at['s_true']; q = true.at(3) + .14; X.add(stamp_(), q, .40, 0); X.add(under(thump(70), 500), q, .22, 0); M.add(upright(m2(38), 1.0, 3), q, .16, 0); X.add(squelch(.10, 3), a + .05, .06, .2); X.add(clink(2300, 4), a + .95, .03, .6)
# ---- work: the waltz, with a bass ----
a, b = at['s_work']; w0 = a + .02; song(float38(0, 8, BT, 'clar'), w0, w0 + 8 * BAR, -30.5, fade=.05); bassline(w0, 8, .15); song(float38(0, 3, BT, 'glass'), w0 + 8 * BAR, at['s_sunset'][0] + .30, -30.5, fade=.5); bassline(w0 + 8 * BAR, 2, .15)
[X.add(ratchet33(4, .045, 50 + i), a + .16 + .604 * i, .085, -.4) for i in range(3)]; br(a + .30, True, .9, .055, 2); br(a + 1.35, False, .7, .050, 3)
a, b = at['s_wet']; q = true.at(18); [X.add(drip(700 + 130 * i), a + .15 + (q - a - .2) * i / 4, .045 + .008 * i, .1 * (-1) ** i) for i in range(4)]; X.add(cut(slosh(.6, 9, .7), .6), q - .03, .12, 0); X.add(cut(gurgle38(1.2, 8), .9, .2), q - .10, .16, 0); X.add(squeaky(.16, 1250, 5), q + .06, .035, .1); chord([68, 74, 80], q, b - q, -33, 7, .8, trem=11.0, att=.02, rel=.15)
# ---- say it, and say it again ----
def call(t, g=.075): X.add(beep38(2525), t, g, 0); X.add(squelch(.09, 5), t + .20, .05, 0)
a, b = at['s_tell']; call(a - .14); X.add(filt(mumble(.45, 230, 4), [350, 3000], 'band'), a + .10, .06, -.3)
a, b = at['s_drink']; X.add(beep38(2475, .16), a - .02, .060, .2); X.add(pop(480), a + .10, .10, -.2); X.add(filt(mumble(.55, 130, 6), [350, 3000], 'band'), tell.at(7) - .1, .05, -.3); M.add(pizz(66, .5, 3), a + .11, .13, -.2); M.add(pizz(69, .5, 4), a + .24, .13, .1); X.add(slurp(.40), a + .55, .05, -.2)
a, b = at['s_again']; call(a - .14, .085); X.add(filt(mumble(.5, 260, 9), [350, 3000], 'band'), a + .08, .085, -.3); M.add(orch_hit(146.8, .40), a + .06, .12); X.add(cut(gurgle38(1.5, 12), 1.35, .15), a + .10, .17, .1)
a, b = at['s_ways']; X.add(beep38(2475, .16), a - .02, .060, .2); [M.add(pizz(k, .4, 2 + i), a + .14 + .15 * i, .16, .2 - .15 * i) for i, k in enumerate((69, 66, 62, 57))]; X.add(ding(m2(81)), a + .88, .06, -.4); q = back.at(4); X.add(whoosh(.35), q - .2, .06, 0); q1 = back.at(10) + .30; [M.add(marimba(m2(k), .6, .4, 3 + i), lerp(q + .20, q1, i / 11), .11, lerp(.7, -.5, i / 11)) for i, k in enumerate((57, 62, 66, 69, 74, 76, 78, 74, 69, 66, 62, 57))]; X.add(woodblock(700), back.at(10) + .0, .09, 0)
# ---- the floor floats away ----
a, b = at['s_sunset']; q = night.at(4); M.add(upright(m2(38), 1.0, 5), a + .06, .20, 0); U = np.arange(int(1.7 * SR)) / SR; f_ = 73.4 * 2 ** (np.clip(U - .35, 0, None) ** 1.7 * 2.0); ph = 2 * np.pi * np.cumsum(f_) / SR; G_ = (np.sin(ph) + .5 * np.sin(2 * ph) + .22 * np.sin(3 * ph)) * np.clip(U / .02, 0, 1) * np.clip((1.7 - U) / 1.1, 0, 1); M.add(reverb(two(G_), 1.8, .6, 5200, .3, 5), a + .10, .24, 0); chord([62, 69, 74, 80], a + .7, b - a - .5, -31.5, 9, .7, att=.7, rel=.4); br(a + .8, True, 1.0, .07, 5); X.add(cut(slosh(1.0, 17, .9), 1.0), a + 1.1, .08, .2); [M.add(glass(m2(k), 1.8), q - .02 + .16 * i, .05, -.4 + .3 * i) for i, k in enumerate((86, 81, 80))]
a, b = at['s_half']; q = night.at(10); q1 = q + .3; N_ = 18; [X.add(tick(2100 + 35 * i), a + .15 + (q1 - a - .15) * (i / N_) ** .92, .055, -.5 + i / N_) for i in range(N_)]; X.add(ding(m2(86)), q - .02, .085, 0); M.add(harp(m2(74), 1.6, 3), q, .10, -.1); M.add(harp(m2(80), 1.6, 4), q + .09, .10, .1); song(float38(3, 6, BT, 'glass'), a + .02, b + .1, -33, fade=.4)
a, b = at['s_title']; chord([62, 66, 69, 74, 80], a + .10, b - a - .15, -29.5, 11, 1.0, att=.05, rel=.5); [M.add(glass(m2(k), 2.2), a + .12 + .11 * i, .070, -.4 + .2 * i) for i, k in enumerate((74, 78, 80, 86, 90))]; X.add(whoosh(.4), a + .02, .05, 0)
# ---- on Earth there is a floor ----
a, b = at['s_earth']; b_ = climb.at(5) - .10; song(float38(0, 2, .30, 'uke', ground=True, low=1.2), a, b_, -26.5, cut=True); [X.add(bird(3300 + 240 * i, i + 2), a + .08 + .55 * i, .045, .6 - .5 * i) for i in range(3)]; X.add(cut(filling(1.4, 380.0, 760.0), 1.35), a + .10, .11, -.1); X.add(plopp(260), climb.at(4) + .02, .15, 0); X.add(slide(.3), a + .02, .02, 0)
a, b = at['s_nodown']; song(float38(1, 4, BT, 'saw', comp=.7), b_ + .02, b + .15, -29.5, fade=.3); ang = lambda u: 26 * out_cubic(u / (b - a + .5)); K_ = [u for u in np.arange(0, b - a, 1 / 400) if int(ang(u) / math.pi * 1.5) != int(ang(u - 1 / 400) / math.pi * 1.5)]; [X.add(woodblock(1250 - 14 * i, .05), a + u, .085, -.4) for i, u in enumerate(K_)]; X.add(cut(slosh(1.0, 21, .7), 1.0), a + .45, .07, -.3); X.add(plip(1500), climb.at(9) + .02, .10, -.2)
# ---- it climbs: ears, eyes, nose ----
a, b = at['s_climb']; Q = [climb.at(16), climb.at(19), climb.at(22)]; X.add(cut(gurgle38(1.6, 25), 1.3, .3), a + .05, .10, 0); br(a + .15, False, .7, .075, 6, .4)
for i, (q, ch) in enumerate(zip(Q, ((62, 69), (62, 68, 74), (64, 70, 76, 80)))):
    X.add(cut(slosh(.9, 31 + i, 1.0), .85), q - .10, .12 + .03 * i, (-.3, .3, 0)[i]); X.add(cut(gurgle38(1.2, 41 + i), 1.0, .3), q - .14, .17 + .05 * i, (-.3, .3, 0)[i]); X.add(filling(.45, 420.0 + 160 * i, 760.0 + 260 * i), q - .32, .035 + .006 * i, 0); e = (Q + [b])[i + 1]; chord(ch, q - .04, e - q + .04, -33 + 2.0 * i, 13 + i, .8 + .1 * i, trem=8.0 + 2 * i, att=.05, rel=.12); M.add(glass(m2((69, 74, 80)[i]), 1.4), q, .10, (-.4, .4, 0)[i]); M.add(marimba(m2((57, 62, 68)[i]), .8, .5, i), q, .15, 0)
X.add(gasp(.34, 7), Q[2] - .30, .14, 0); br(Q[1] - .42, True, .5, .09, 8, .8)
HB = []; t = Q[0] + .25; k = 0      # his heart: only when the ears are shut
while t < at['s_reel'][0] + .3:
    HB.append(t); X.add(heartbeat(1.0, k, .22, 420), t, .16 if t < at['s_blind'][0] else .24 if t < at['s_valve'][0] else .18, 0); t += lerp(.74, .52, clamp((t - Q[0]) / 6.0)); k += 1
for t in (at['s_reel'][0] + 1.25, at['s_dog'][0] + .9, at['s_dog'][0] + 1.9, at['s_follow'][0] + .7, at['s_lock'][0] + .5, at['s_lock'][0] + 1.5, at['s_squeeze'][0] + .05): X.add(heartbeat(1.0, 3, .22, 420), t, .11, 0)
# ---- cannot, cannot, cannot ----
a, b = at['s_wipe']; [X.add(tok38(i + 1, 1100 - 60 * i), a + q - .012, .42, (-.35, .35, -.3)[i]) for i, q in enumerate((.18, deaf.at(2) + .20 - a, 1.02))]; X.add(cut(gurgle38(1.1, 51), .95, .2), a + .10, .13, 0); X.add(filt(bubbling(.7, 26, 300, 900, 4), 2600), a + .5, .07, .2)
a, b = at['s_blind']; M.add(singsaw([(m2(80), 0, .9), (m2(74), .45, .5)], glide=.3, wet=.7), a + .02, .035, 0)
a, b = at['s_deaf']; BL = np.asarray(bubbling(.95, 34, 170, 520, 11)); X.add(BL, a + .16, .22, .2); X.add(np.asarray(underwater(mumble(.8, 170, 8))), a + .05, .14, -.1); q = deaf.at(9); X.add(squelch(.12, 6), a + .02, .06, -.6); X.add(rim(), q + .02, .16, -.5); M.add(pizz(50, .6, 4), q + .02, .20, -.4); M.add(pizz(49, .7, 5), q + .16, .18, -.4)
# ---- the valve ----
a, b = at['s_valve']; [M.add(marimba(m2(k), .6, .35, 3 + i), a + .10 + .22 * i, .085, .3) for i, k in enumerate((62, 68, 62, 68, 62, 69, 74))]; X.add(squeaky(.20, 520, 3), a + .85, .03, .3); q = valve.at(2); M.add(glass(m2(80), 1.3), q - .02, .08, .5); br(a + .5, True, .8, .06, 12, .5)
a, b = at['s_leak']; go = a + .10; q1 = valve.at(12) - .04; st = q1 + .46; H_ = hiss38(st - go + .05, 1500, 9000, 2900, 900, 1.2, .30, 5, .015, .012); hu = np.linspace(.55, 1.0, len(H_)); X.add(H_ * hu, go, .14, .4); CLR.add(H_ * hu, go, .085, .4); [X.add(plip(700 + 90 * (i % 5)), go + .05 + .105 * i, .055, .3 + .05 * (i % 4)) for i in range(int((q1 - go) / .105))]; [X.add(whoosh(.22), q1 + .10 * i, .05, .2 + .2 * i) for i in range(3)]; X.add(gasp(.36, 11), st - .28, .17, 0); X.add(clunk(330, .22), st, .24, .3); X.add(rim(), st + .01, .14, .3); chord([62, 68, 74], q1, st - q1, -31, 21, .9, trem=12.0, att=.06, rel=.02)
# ---- it has only one idea ----
a, b = at['s_reel']; q0 = line_.at(4); X.add(wind38(b - q0 + .02, 6.0, 15.0, 3), q0 - .04, .21, -.2); X.add(clunk(520, .10), q0 - .05, .13, -.2); song(float38(0, 2, .30, 'glass'), q0, b, -32.5, fade=.3)
a, b = at['s_dog']; [M.add(harp(m2(k), 1.3, i + 2), a + .06 + .09 * i, .085, -.6 + .08 * i) for i, k in enumerate((74, 78, 80, 85, 86, 90))]; TG = [(line_.at(8), 0, 1.0), (line_.at(8) + .42, 1, .6), (line_.at(13), 0, .9)]
def tug(q, k=0, g=1.0, clear=False): Mix.add(CLR if clear else M, pull38(k), q, level(pull38(k), -25.0 + 20 * math.log10(g), .5)); X.add(rub(.16, 500, 3000), q - .02, .05 * g, -.3); X.add(clink(1900, 3), q, .035 * g, -.2)
[tug(*q) for q in TG]; X.add(whine(.30, 830, 4), a + .72, .045, -.6); X.add(pop(560), line_.at(9), .08, -.4); X.add(woodblock(820), line_.at(13) + .02, .12, -.6); X.add(woodblock(980), line_.at(13) + .12, .08, -.6)
a, b = at['s_follow']; [(X.add(rub(.26, 300, 2200), a + .12 + .58 * i, .055, -.3), X.add(tok38(9 + i, 620), a + .34 + .58 * i, .05, -.2)) for i in range(2)]; tug(line_.at(16), 1, .8); br(a + .25, True, .9, .07, 15); chord([62, 69], a, b - a, -36, 23, .5, att=.3, rel=.3)
# ---- somebody. This one he hears as if there were no water ----
q = light.at(2) - .02; Y = lighttune(.54, 'glass', 2.0, g=1.0); song(Y, q, at['s_five'][0] + 1.3, -23.5, fade=1.3, to=CLR); CLR.add(glass(m2(86), 2.4), q, .10, .3); CLR.add(glass(m2(74), 2.4), light.at(4) - .02, .07, -.3); a, b = at['s_waves']; [CLR.add(np.asarray(barefoot38()), a + .30 + .52 * i, .05, .2) for i in range(2)] if False else None; X.add(whoosh(.26), a + .22, .04, .3); X.add(whoosh(.26), a + .74, .04, .3)
a, b = at['s_five']; q = light.at(15); X.add(pop(500), q, .09, .3); [X.add(tick(1700), a + .16 + .13 * i, .035, .6 - .08 * i) for i in range(12)]; [CLR.add(glass(m2(k), 1.8), q + .46 + .17 * i, .10, -.3) for i, k in enumerate((74, 80))]; chord([62, 68], a + .3, b - a - .4, -35, 25, .5, att=.4, rel=.3)
# ---- two of them, and no air yet ----
a, b = at['s_lock']; q = wait.at(2); X.add(whoosh(.30), q - .28, .06, .4); X.add(clank(150, 1.6), q - .01, .42, .1); X.add(thump(88), q - .01, .30, 0); X.add(clunk(210, .3), q + .20, .16, .2); qa = wait.at(4) - .1; X.add(hiss38(at['s_squeeze'][1] - qa - .1, 700, 5200, 1500, 700, .8, .22, 9, .9, .5), qa, .13, 0); song(float38(3, 5, BT, 'glass', comp=.6), q + .5, b + .3, -34.5, fade=.4)
a, b = at['s_squeeze']; q0, q1 = wait.at(9), wait.at(12); [(X.add(squeaky(.18, 430 + 50 * i, 2 + i), q0 + .16 + .30 * i, .075, 0), M.add(marimba(m2(62 + 7 * i), .9, .4, i), q0 + .20 + .30 * i, .16, -.1 + .2 * i)) for i in range(2)]; CLR.add(ding(m2(81)), q1 - .02, .13, .1); CLR.add(ding(m2(86)), q1 + .09, .12, .2); chord([62, 66, 69, 74], q1, off.t0 + .1 - q1, -31, 27, .8, att=.05, rel=.5)
# ---- 1:38. Air ----
OFF = off.at(4) - .04; a, b = at['s_off']; X.add(squeaky(.24, 300, 8), OFF - .52, .10, 0); X.add(clunk(300, .2), OFF - .28, .20, 0); r_ = np.asarray(filling(.5, 300.0, 900.0)); X.add(r_, OFF - .42, .045, 0)
CLR.add(cork(), OFF, .36, 0); CLR.add(plunge(1.3, 4, .9), OFF + .02, .12, 0); CLR.add(cut(gurgle38(1.7, 61), 1.5, .5), OFF + .02, .26, 0); CLR.add(cut(cavewater(1.6, 7), 1.3, .5), OFF + .03, .12, 0); CLR.add(hbreath(False, .62, 5), OFF + .08, .24, 0); CLR.add(bassdrum(1.3, 1.8, 6), OFF, .62, 0); CLR.add(upright(m2(38), 1.8, 7), OFF, .34, 0); CLR.add(upright(m2(26), 2.0, 8), OFF + .02, .24, 0); [CLR.add(plip(620 + 110 * i), OFF + .28 + .085 * i, .055, -.7 + .13 * i) for i in range(11)]
Mix.add(CLR, strings([38, 50, 57, 62, 66, 69, 74], 1.7, 31, 1.0, att=.04, rel=.6), OFF, level(strings([38, 50, 57, 62, 66, 69, 74], 1.7, 31, 1.0, att=.04, rel=.6), -24.5, 1.4)); br(OFF + .72, True, 1.1, .10, 21)
a, b = at['s_cups']; [(M.add(marimba(m2(k), 1.1, .5, i + 2), a + .06 + .125 * i, .17, -.4 + .16 * i), X.add(plopp(250 + 48 * i), a + .07 + .125 * i, .12, -.4 + .16 * i)) for i, k in enumerate((62, 66, 69, 74, 78, 81))]; M.add(upright(m2(45), 1.0, 5), a + .06, .22, 0); M.add(upright(m2(38), 1.2, 6), a + .06 + .125 * 6, .26, 0); M.add(harp(m2(86), 1.6, 9), a + .06 + .125 * 6, .10, .3)
# ---- morning ----
a, b = at['s_morning']; q = sun.at(3) - .03; chord([38, 45, 50, 54, 57, 62, 66, 69], a + .05, b - a + .3, -26.5, 41, 1.0, att=.30, rel=.6); [M.add(harp(m2(k), 1.9, i + 1), a + .10 + .07 * i, .12, -.5 + .1 * i) for i, k in enumerate((50, 57, 62, 66, 69, 74, 78, 81, 86))]; M.add(glass(m2(86), 2.4), q, .10, .1); M.add(glass(m2(90), 2.4), q + .12, .07, -.2); M.add(upright(m2(38), 1.4, 9), a + .05, .26, 0)
# ---- since that day ----
a, b = at['s_snork']; q = snork.at(5); song(float38(0, 3, .33, 'uke', ground=True), a + .02, b, -28.5, fade=.10); X.add(slide_whistle(320, 980, .42), q - .30, .040, 0); X.add(pop(700), q + .02, .13, .3); X.add(boing(190, .5), q + .10, .07, .1); [X.add(plopp(220 + 40 * (i % 3)), q + .62 + .21 * i, .075, .1) for i in range(5)]; M.add(tuba(m2(38), .5), q + .02, .15, 0)
# ---- one thing in it is made up ----
a, b = at['s_made']; q = end.at(7); Y = lighttune(.46, 'glass', 2.0, g=1.0); song(Y, a + .12, b + .1, -28.5, fade=.7); X.add(woodblock(760), q, .13, 0); X.add(woodblock(560), q + .10, .12, 0); [X.add(tone(2400 + 500 * i, .05) * adsr(.05, .002, .03), a + .3 + .5 * i, .010, -.5 + .5 * i) for i in range(2)]
a, b = at['s_end']; q = end.at(12) + .04; X.add(stamp_(), q, .40, .25); X.add(under(thump(70), 500), q, .20, .2); M.add(upright(m2(38), 1.2, 3), q, .20, 0); M.add(uke(m2(62), 1.0, 2), q + .02, .12, 0); M.add(uke(m2(66), 1.0, 3), q + .05, .12, 0); M.add(uke(m2(69), 1.0, 4), q + .08, .12, 0); X.add(squeaky(.12, 900, 4), a + .5, .02, -.3)
z = TOT - 1.0; X.add(plip(880), z + .02, .07, -.5); [X.add(plip(980 + 110 * i), z + .26 + .20 * i, .05 + .02 * i, -.4 + .15 * i) for i in range(3)]; X.add(click(1500), z + .62, .12, 0); X.add(pop(620), z + .635, .12, 0)
# ---- everything between "over your ears" and the helmet goes through water ----
t_ = np.arange(n) / SR; w_ = smooth(((t_ >= Q[0]) & (t_ < OFF)).astype(float), .025)[:, None]
for q in (X, M, B): q.b[:] = q.b * (1 - w_) + throughwater(q.b, 1500.0 if q is X else 1150.0) * w_ * 1.25
M.b[:] += CLR.b
for q in (X, M, B): q.b[-int(.008 * SR):] *= np.linspace(1, 0, int(.008 * SR))[:, None]
def dipword(l, i, g=.22):
    """One word that is heard wrong gets everything else out of its way."""
    a_, b_ = l.words[i][1] - .06, l.words[i][2] + .05; t_ = np.arange(n) / SR; k = 1 - (1 - g) * np.clip(np.minimum((t_ - a_) / .05, (b_ - t_) / .06) + 0, 0, 1); [q.b.__imul__(k[:, None]) for q in (X, M, B)]
if __name__ == '__main__':
    clear_words(E, V, M, X, B, more={k: 10.5 for k, _, _ in E.PLAN} | {'title': 9.5, 'hook': 11})
    dipword(snork, 7, .35); dipword(snork, 8, .25); dipword(wait, 11, .25)
    shot_levels(E, V, M, X, B); mixdown(E, 'ep38', V, M, X, B)
