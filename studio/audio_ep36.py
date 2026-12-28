import math
from sound_seacave import *
from sound_run import lighttune, LIGHT
from sound_raft import filling, shipbell
from sound_tent import rustle
from sound_band import bassdrum
import ep36 as E
# The water has no tune of its own at first: it plays whatever he plays, one beat later (he climbs three notes, it climbs three notes; he ducks, it ducks). The tune in six is as high as the water. Four billion years of reaching stop on the note before the last one, four times; when it touches him, the last note comes. The light has its six notes, and the ocean goes with it in major.
TOT = E.TOTAL; n = int(TOT * SR)
class PeakMix(Mix):
    """Everything is brought to peak 1 first, so g says how loud it is, whatever it is."""
    def add(s, x, t, g=1.0, pan=0.0): x = np.asarray(x, np.float64); m = np.abs(x).max(); super().add(x / m if m > 1e-9 else x, t, g, pan)
V, M, X, B = Mix(TOT), PeakMix(TOT), PeakMix(TOT), Mix(TOT); L = E.L; hook, why, title, plan, high, mid, out, lean, moon_, touch, light, go, sun, end = [L[k] for k, _, _ in E.PLAN]
at = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; S0 = lambda k: at[k][0]; S1 = lambda k: at[k][1]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def level(x, db, d): r = np.sqrt((x[:max(1, int(d * SR))] ** 2).mean()) + 1e-9; return 10 ** (db / 20) / .62 / r
def song(x, t0, t1, db=-30.0, fade=.25, cut=False):
    """Music from t0 to t1, db loud on average in the finished mix. cut: it stops dead."""
    m = int((t1 - t0 + (0 if cut else fade)) * SR); y = np.asarray(x, np.float64)[:m].copy(); f = max(1, min(len(y), int((.015 if cut else fade) * SR))); w = np.linspace(1, 0, f); y[-f:] *= w[:, None] if y.ndim == 2 else w; Mix.add(M, y, t0, level(y, db + 2.0, t1 - t0))
def chord(ch, t0, d, db=-30.0, seed=1, bright=.9, **k): y = strings(ch, d, seed, bright, **k); Mix.add(M, y, t0, level(y, db + 2.0, d))
def curve(keys): return np.interp(np.arange(n) / SR, [k[0] for k in keys], [k[1] for k in keys])[:, None]
def fit(x): x = np.asarray(x)[:n]; return np.pad(x, ((0, n - len(x)), (0, 0))) if x.ndim == 2 else np.pad(x, (0, n - len(x)))
def cut(x, d, r=.03): x = np.asarray(x, np.float64)[:int(d * SR)].copy(); f = min(len(x), int(r * SR)); w = np.linspace(1, 0, f); x[-f:] *= w[:, None] if x.ndim == 2 else w; return x
r_ = np.random.default_rng(3); foot = lambda t, g=.10, pan=0.0, i=0: X.add(in_cave(footfall(np.random.default_rng(40 + i)), .35), t, g, pan)
mar = lambda k, t, g=.16, major=False, pan=0.0: M.add(marimba(m2(deg36(k, major)), 1.1, .5, 3 + k), t, g, pan)
wat = lambda k, t, g=.13, major=False, pan=.3: (X.add(plip(m2(deg36(k + 7, major))), t, g * .9, pan), M.add(glass(m2(deg36(k + 7, major)), 1.0), t, g * .6, pan))
no = lambda t, g=.22: (X.add(stamp_(), t, g, .05), M.add(upright(m2(38), .5, 3), t + .01, .16, -.05), M.add(upright(m2(37), .6, 4), t + .13, .16, .05))
# ---- the room: water in stone, far surf outside, crickets at home ----
CAVE = {'s_lock', 's_swim', 's_out', 's_climb', 's_call', 's_boots', 's_phew', 's_still', 's_up', 's_look', 's_lean', 's_duck', 's_found', 's_touch', 's_asleep', 's_turns'}
CW = fit(np.concatenate([st2(np.asarray(cavewater(12.0, sd))) for sd in (85, 86, 85, 87, 85, 86, 85)])); CW = CW / np.abs(CW).max(); SF = fit(st2(np.asarray(surfbed(TOT + .1, 24, 5.2, .35)))); SF = SF / np.abs(SF).max(); CR = fit(st2(crickets(TOT + .2, 7))); CR = CR / np.abs(CR).max()
def shots(levels, default=0.0): return smooth(by_shot(E, levels, default), .04)[:, None]
B.b += CW * shots({**{k: .100 for k in CAVE}, 's_lock': .06, 's_out': .08, 's_title': .05, 's_loop': .09, 's_used': .085, 's_stayed': .06, 's_asleep': .055})
B.b += SF * shots({'s_title': .14, 's_out': .15, 's_dry': .045, 's_walker': .035, 's_puppy': .040, 's_who': .050, 's_sky': .055, 's_dawn': .09, 's_stayed': .035, 's_empty': .035}); B.b += CR * shots({'s_home': .045, 's_used': .020, 's_sky': .020})
# ---- the door shuts ----
a, b = at['s_lock']; X.add(crash36(), a - .02, .62, -.3); M.add(upright(m2(38), 1.6, 5), a + .02, .34, 0); chord([38, 45, 50, 53, 56], a + .02, 1.1, -31, 3, .8, trem=9.0, att=.01, rel=.5); X.add(urf(), we(hook, 8) + .05, .075, -.3)
a, b = at['s_swim']; X.add(slide_whistle(420, 560, .16), a + .02, .020, .2); no(we(hook, 10) + .01, .24); X.add(squeaky(.10, 1500, 4), we(hook, 11) + .02, .03, .3); X.add(urf(225, .20), we(hook, 13) + .02, .10, -.4)
a, b = at['s_out']; X.add(crash36(1.2, 84), a + .02, .13, -.5); X.add(crash36(1.6, 84), a + .90, .12, .3); q = a + 1.42; X.add(crash36(1.6), q - .02, .30, .2); X.add(clank(430, .5), q + .03, .15, .2); X.add(clank(560, .4), q + .30, .07, .3); X.add(clank(380, .4), q + .62, .05, .4)
a, b = at['s_climb']; [mar(k, a + .15 + .22 * i, .15, pan=-.2 + .2 * i) for i, k in enumerate((0, 2, 4))]; foot(a + .50, .11, 0, 1); foot(a + 1.06, .11, .2, 2); mar(7, a + 1.08, .13)
a, b = at['s_call']; [X.add(dtmf(*q_, .07), a + .02 + .09 * i, .030, .3) for i, q_ in enumerate(((852, 1477), (697, 1209), (697, 1209)))]; q = why.at(15); X.add(pop(560), q - .08, .09, 0); X.add(ding(1174.7), q - .02, .055, .1); song(tide36(0, 6, .25, 0, lead='kal', comp=0), a + .30, b, -34)
a, b = at['s_title']; X.add(bassdrum(1.1, 1.3, 3), a + .10, .40); X.add(crash36(2.0), a + .06, .16, .2); song(tide36(0, 12, .160, 0, lead='marimba', low=1.2, comp=.8), a + .11, b, -27.5, fade=.3); chord([38, 50, 57, 62, 65], a + .10, b - a - .1, -31, 7, .9, att=.05, rel=.5)
# ---- how it should go ----
a, b = at['s_high1']; song(tide36(0, 12, .19, 0, lead='kal', low=.9, comp=.5), a + .04, b, -30.5, fade=.1); q = plan.at(4); X.add(pop(620), q - .08, .10, -.2); X.add(ding(1174.7), q + .02, .06, -.2)
a, b = at['s_high2']; q = plan.at(10); song(tide36(12, 24, .19, 0, True, 'kal', .9, .5), a + .02, b, -31, fade=.2); X.add(pop(500), a + .32, .07, .3); X.add(slide_whistle(980, 330, 1.35), a + .42, .030, .1); X.add(cut(crash36(1.4), 1.3), a + .45, .045, .1); X.add(pop(700), a + (q - a) + .74, .10, .3); M.add(glock_(1174.7) if False else glass(1174.7, 1.0), q + .78, .10, .3); M.add(glass(1760.0, 1.0), q + .90, .09, .3)
# ---- 10:52, 12:30 ----
a, b = at['s_boots']; q = high.at(2); X.add(filling(max(.5, q + .16 - a)), a + .02, .16, -.1); X.add(boop36(), we(high, 2) + .02, .20, .1); [X.add(woodblock(1500 + 130 * (i % 2), .05), a + .22 + .11 * i, .055, .5) for i in range(int((q - a - .1) / .11))]; M.add(pizz(50, .5, 3), a + .05, .14, -.2); M.add(pizz(45, .5, 3), a + .75, .12, -.2)
a, b = at['s_phew']; X.add(breath_out(.55), we(high, 3) + .06, .05, .2); mar(4, we(high, 6) + .06, .13); mar(2, we(high, 6) + .20, .13); mar(0, we(high, 6) + .34, .15); X.add(urf(210, .18), b - .14, .05, -.4)
a, b = at['s_still']; [X.add(tick(1500 if i % 2 else 1250), a + .10 + .32 * i, .055, .3) for i in range(5) if a + .1 + .32 * i < b]; M.add(clar(m2(57), .30, seed=2), we(mid, 3) + .02, .06, .2); M.add(pizz(44, .6, 3), a + .06, .14, -.2)
a, b = at['s_up']; q0, q1 = mid.at(6), mid.at(9); [mar(k, q0 - .06 + .12 * i, .16) for i, k in enumerate((0, 2, 4))]; foot(q0 + .30, .13, .2, 4); [wat(k, q1 - .02 + .10 * i, .15) for i, k in enumerate((0, 2, 4))]; X.add(slosh(.8, 5, 1.0), q1 + .02, .16, -.2); X.add(urf(232, .2), we(mid, 9) + .10, .09, -.5); M.add(upright(m2(37), 1.0, 5), we(mid, 9) + .16, .20, 0)
# ---- three in the morning ----
a, b = at['s_look']; [M.add(pizz(m_, .4, 4), a + .06 + .24 * i, .12, .3 - .2 * i) for i, m_ in enumerate((50, 51, 53))]; X.add(rustle(.25, 5), a + .10, .06, .3)
a, b = at['s_dry']; chord([50, 57, 63], a + .03, 2.4, -35, 9, .5, att=.4, rel=1.0); [X.add(woodblock(1500 + 130 * (i % 2), .05), a + .30 + .12 * i, .045, -.1) for i in range(8)]
a, b = at['s_stayed']; q = out.at(13); [M.add(harp(m2(deg36(k)), 1.4, k + 1), a + .05 + .09 * k, .060, -.4 + .06 * k) for k in range(13)]; X.add(pop(480), a + .58, .08, -.6); X.add(pop(640), q - .03, .11, .1); wat(0, we(out, 15) + .06, .12); wat(4, we(out, 15) + .19, .12); wat(2, we(out, 15) + .32, .13); X.add(slosh(.7, 9, .8), we(out, 15) + .10, .09, .3)
a, b = at['s_lean']; q0, q1 = lean.at(1), lean.at(4); X.add(slide_whistle(560, 400, .26), we(lean, 2) + .01, .032, -.2); X.add(slide_whistle(1120, 800, .30), we(lean, 5) + .02, .026, -.4); X.add(slosh(.9, 4, 1.0), we(lean, 5) + .0, .15, -.4); M.add(pizz(50, .5, 2), a + .06, .14, 0); X.add(urf(250, .18), we(lean, 5) + .26, .06, -.6)
a, b = at['s_duck']; q0, q1 = lean.at(7), lean.at(9); X.add(slide_whistle(620, 300, .24), we(lean, 7) + .01, .034, 0); X.add(cut(slosh(.5, 12, .7), .4), we(lean, 9) - .10, .12, 0); T_ = q1 + .06; M.add(glass(1396.9, .5), T_ + .10, .05, .2)
for i, dl in enumerate((0, .05, .11)): X.add(slide_whistle(1300 + 260 * i, 520 + 100 * i, .17), T_ + .26 + dl, .026, (-.6, .6, .3)[i]); X.add(plopp((230, 200, 320)[i]), T_ + .26 + dl + .15, (.17, .19, .12)[i], (-.6, .6, .3)[i])
# ---- the reason ----
a, b = at['s_follow']; chord([50, 57, 62, 66, 69], a + .03, b - a, -33, 11, .7, att=.4, rel=.6); song(tide36(0, 18, .175, 0, True, 'harp', .8, 0), a + .05, b, -30.5, fade=.5)
a, b = at['s_sky']; X.add(doorwind(b - a, 3), a, .030, -.3); M.add(clar(m2(62), .28, seed=1), moon_.at(9) - .02 if False else a + .06, .07, .1); X.add(wetwhine(.42, 640, .7, .1, 3), we(moon_, 15) + .06, .11, .1)
a, b = at['s_found']; q = moon_.at(17); [M.add(harp(m2(deg36(k, True)), 1.5, k + 2), we(moon_, 19) + .02 + .045 * i, .11, -.3 + .1 * i) for i, k in enumerate((0, 2, 4, 7, 9, 11))]; chord([50, 57, 62, 66], we(moon_, 19) + .04, 1.2, -31, 13, .8, att=.10, rel=.7); X.add(pop(760), a + .40, .05, .4); X.add(wetwhine(.34, 820, .5, .3, 7), we(moon_, 19) + .30, .12, .4)
bb = [S0('s_ages'), touch.at(3) + .10, touch.at(6) + .06, touch.at(8) - .04, S1('s_ages')]
for i in range(4):      # up, up, up, and never there
    e_ = min(.115, (bb[i + 1] - bb[i]) / 6); [M.add(marimba(m2(m_), 1.0, .5, 5), bb[i] + .03 + e_ * j, .13, -.2 + .15 * j) for j, m_ in enumerate((62, 66, 69, 73))]; chord([57, 61, 64, 69 + 4], bb[i] + .03 + e_ * 3, bb[i + 1] - bb[i] - e_ * 3 - .04, -30.5, 20 + i, .9, att=.02, rel=.05); X.add(slosh(.5, 30 + i, .9), bb[i] + .04, .09, .1)
X.add(thunder(1.3, 726, .2, .7), bb[0] + .02, .13, -.4); X.add(deep_groan(.95, 150, 105, 3, .3), bb[1] + .05, .11, -.4); X.add(shipbell(990, 1.0, .2), bb[2] + .02, .10, -.4); X.add(foghorn(.75, 116.5), bb[3] + .05, .07, -.4)
a, b = at['s_touch']; q = touch.at(16) + .06; chord([57, 61, 64, 73], a + .02, q - a - .02, -35, 25, .5, trem=7.0, att=.05, rel=.03); q2 = we(touch, 17) + .02; X.add(boop36(), we(touch, 16) + .005, .16, .1)
[M.add(harp(m2(m_), 2.2, i + 3), q2 + .035 * i, .14, -.3 + .1 * i) for i, m_ in enumerate((50, 57, 62, 66, 69, 74, 78, 86))]; M.add(glass(m2(74), 2.2), q2, .16, 0); chord([50, 57, 62, 66, 69, 74], q2, 1.4, -28.5, 27, 1.0, att=.04, rel=.7); X.add(wag(7, .115, 3), q2 + .34, .10, .5)
# ---- ten past four ----
a, b = at['s_asleep']; X.add(snoring(.62, 1, 80.6), a + .10, .055, -.4); X.add(under(bigpurr(b - a), 900), a + .05, .06, .3); song(lighttune(.62, 'glass', 2.0, g=1.0, notes=LIGHT[:2]), b - .92, b + .5, -31.5, fade=.7)
a, b = at['s_walker']; song(lighttune(.40, 'glass', 2.0, g=1.0), a + .04, b + .3, -27.5, fade=.5); [X.add(squish(3 + i), a + .20 + .714 * i, .050, .4 - .25 * i) for i in range(4) if a + .2 + .714 * i < b]
a, b = at['s_turns']; q = light.at(12); X.add(pop(720), we(light, 13) + .02, .07, -.1); X.add(wetwhine(.50, 700, .75, .05, 9), we(light, 14) + .03, .15, -.1); [X.add(squeaky(.06, 1500 + 260 * i, 3 + i), q + .10 + .05 * i, .028, -.7 + .2 * i) for i in range(3)]; X.add(cut(slosh(.6, 15, .7), .6), q - .02, .07, 0)
a, b = at['s_puppy']; song(tide36(0, 18, .1163, 0, True, 'clar', 1.0, .8), a + .02, b, -28.5, fade=.15); [X.add(cut(slosh(.3, 50 + i, .6), .2), a + .349 * i + .05, .085, -.3 + .1 * (i % 3)) for i in range(int((b - a) / .349))]; X.add(wag(5, .105, 8), we(go, 6) + .02, .06, -.6); X.add(urf(255, .16), we(go, 6) + .24, .05, -.4)
a, b = at['s_empty']; [X.add(cavedrip(f_, .5, 1.8, .7, i + 1), t_, .19, p_) for i, (f_, t_, p_) in enumerate(((1190, a + .06, -.4), (940, we(go, 9) + .06, .4), (1320, we(go, 12) + .10, .1)))]; M.add(pizz(50, .6, 3), a + .30, .10, -.2); M.add(pizz(56, .7, 3), we(go, 12) + .08, .14, .1)
a, b = at['s_who']; song(lighttune(.50, 'glass', 2.0, g=1.0, notes=LIGHT[:5]), a + .02, b + .1, -32.0, fade=.4); chord([50, 56, 62], we(go, 16) + .02, .75, -33, 31, .6, att=.15, rel=.3)
# ---- morning ----
a, b = at['s_dawn']; chord([50, 57, 62, 66, 69, 74], a, 1.7, -29, 41, 1.0, att=.12, rel=.8); [M.add(harp(m2(deg36(k, True)), 1.8, k + 1), a + .03 + .055 * i, .10, -.4 + .1 * i) for i, k in enumerate((0, 2, 4, 7, 9, 11, 14))]; X.add(gull24(3), a + .30, .04, .5)
a, b = at['s_ranger']; X.add(click(1700), a + .06, .08, -.2); song(tide36(0, 12, .215, 0, True, 'kal', 1.1, .6), a + .06, b, -32, fade=.1); [X.add(footfall(np.random.default_rng(70 + i)), a + .25 + .52 * i, .05, -.1 + .05 * i) for i in range(5)]
a, b = at['s_point']; X.add(slide_whistle(420, 1174.7, .68), a + .03, .034, .1); X.add(ding(1174.7), we(sun, 14) + .04, .12, .1); mar(7, we(sun, 14) + .06, .15, True); mar(4, we(sun, 14) + .24, .12, True); mar(7, we(sun, 14) + .42, .13, True); [X.add(footfall(np.random.default_rng(80 + i)), a + .2 + .5 * i, .04, .2) for i in range(2)]
# ---- home ----
a, b = at['s_home']; M.add(epiano(m2(62), 2.0), a + .08, .07, -.1); M.add(epiano(m2(69), 2.0), a + .50, .06, .1)
a, b = at['s_used']; X.add(cut(crash36(1.6), .40, .22), we(end, 3) + .02, .15, -.3); X.add(cut(crash36(1.8, 84), 1.6), we(end, 12) - .02, .09, -.3); song(tide36(0, 18, .150, 0, True, 'uke', 1.1, .9, drip=.6), a + .02, S1('s_used') + .02, -28.5, fade=.15); X.add(wag(6, .11, 12), we(end, 12) + .05, .13, -.7); X.add(urf(228, .22), we(end, 12) + .16, .10, .5)
a, b = at['s_loop']; mar(4, a + .06, .13, True); mar(2, a + .24, .12, True); [M.add(marimba(m2(m_), 1.4, .5, 7), a + .42, .12, 0) for m_ in (50, 62)]; X.add(cork(), TOT - .98, .08); X.add(click(1700), TOT - .40, .11); y = crash36(1.4)[::-1]; X.add(cut(y[-int(.62 * SR):], .62, .004), TOT - .62, .22, -.3)
for q in (X, M, B): q.b[-int(.008 * SR):] *= np.linspace(1, 0, int(.008 * SR))[:, None]
def dipword(l, i, g=.22):
    """One word that is heard wrong gets everything else out of its way."""
    a_, b_ = l.words[i][1] - .06, l.words[i][2] + .05; t_ = np.arange(n) / SR; k = 1 - (1 - g) * np.clip(np.minimum((t_ - a_) / .05, (b_ - t_) / .06) + 0, 0, 1); [q.b.__imul__(k[:, None]) for q in (X, M, B)]
if __name__ == '__main__':
    clear_words(E, V, M, X, B, more={k: 10.5 for k, _, _ in E.PLAN} | {'title': 9.5, 'hook': 11, 'end': 11, 'moon': 11})
    [dipword(l, i, .12) for l, i in ((end, 4), (end, 5))]; shot_levels(E, V, M, X, B); mixdown(E, 'ep36', V, M, X, B)
