from sound_river import *
import ep28 as E
# Everything he owns is made of wood, and so is his music: marimba, wood blocks, a hollow log. The river runs through the whole film and is at the same height at the end as at the beginning, so the loop has no seam.
# He whistles nothing and says nothing about it, but the tune is the one of somebody who walks past a thing he would like to have. After the slap at 3 AM the frogs are quiet, as frogs are.
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); e8 = .20
L = E.L; hook, told, call, title, stand, back, boat, tree, fur, dry, lodge, tail, sun, come, how, end = [L[k] for k, _, _ in E.PLAN]
ROOM['beaver'] = (.6, .11, 5200, .07); GAIN['beaver'] = 1.0; EFFECT['beaver'] = lambda x: x + .28 * filt(x, 3000, 'high') - .12 * filt(x, 150)
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]; FL = E.FLIP
def pad_(a, b, notes, g=.17, cut=700, at_=.3, r=.35, det=.005): M.add(pad(notes, b - a, at_, r, cut, det), a, g)
def tune(a, b, g=.5, k0=0, e=e8, **k):      # cut off exactly at b
    m = int(np.ceil((b - a) / e)); y = woodtune(k0, k0 + max(1, m), e, **k); j = min(len(y), int((b - a + .06) * SR)); y = y[:j].copy(); f = min(j, int(.06 * SR)); y[-f:] *= np.linspace(1, 0, f)[:, None]; M.add(y, a, g); return k0 + m
def wb(t, f=930, g=.3, p=.2): X.add(woodblock(f), t, g, p)
def ld(t, f=98, g=.5): X.add(logdrum(f), t, g)
# ---- the river, under everything ----
r = riverrun(TOT, 8, dens=60)[:n]; lv = by_shot(E, dict(s_nice=.62, s_ask=.55, s_flip=.75, s_river=.95, s_snow=.55, s_title=.85, s_stand=.85, s_foot=.40, s_float=.85, s_log=.65, s_letgo=.65, s_no=.6, s_save=.7, s_tome=.55, s_tree=1.15, s_wont=.45, s_roll=1.0, s_top=1.0, s_out=.5, s_watch=.45, s_fur=.4, s_gasp=.35, s_wet=.4, s_dry=.35, s_quest=.4, s_lodge=.35, s_list=.35, s_kids=.45, s_wind=.3, s_slap=.45, s_all=.55, s_stay=.35, s_learn=.45, s_sun=.45, s_noask=.45, s_come=.55, s_note=.35, s_how=.65, s_roof=.35, s_door=.62)); B.b[:len(r)] += r * lv[:len(r), None] * .34
f_ = under(riverrun(TOT, 21, dens=30), 900)[:n]; q = by_shot(E, dict(s_foot=1.0)); B.b[:len(f_)] += f_ * q[:len(f_), None] * .5      # under the water
a0, a1 = at('s_out')[0], tail.at(3); y = peepers(a1 - a0, 3, 9); en = np.clip(T(len(y) / SR) / 2.5, 0, 1); y = y[:len(en)] * en[:len(y), None]; B.add(y, a0, .055); a2 = at('s_learn')[0] + .15; B.add(peepers(at('s_sun')[1] - a2, 5, 4) * np.linspace(1, .2, int((at('s_sun')[1] - a2) * SR))[:, None], a2, .040)
w = doorwind(TOT, 11); w = (w if w.ndim == 2 else np.stack([w, w], 1))[:n]; w = w / (np.abs(w).max() + 1e-9); q = by_shot(E, dict(s_wind=1.0, s_lodge=.3, s_stay=.3, s_title=.35)); B.b[:len(w)] += w * q[:len(w), None] * .26
# ---- three seconds ----
k = tune(.02, FL - .04, .52, 0); [X.add(splat(.5, 3 + i, drops=12), .30 + 1.208 * i, .10, .5) for i in range(4)]; h3 = hook.at(3); [(wb(h3 + i, 700 + 130 * i, .34, .3), X.add(pop(420 + 90 * i), h3 + i, .06, .3)) for i in range(3)]
X.add(woodcreak(.34, 120, 90, 12, .3, 7), FL - .30, .12, -.3); ld(FL - .01, 74, .62); X.add(thump(58), FL - .01, .34); X.add(hullhit(1.0, 3), FL + .02, .24, .3); X.add(splat(1.3, 5, drops=46), FL + .09, .46, .3); X.add(under(splat(1.2, 9), 1500), FL + .10, .34, .3); X.add(slide_whistle(620, 1500, .30), FL + .06, .060, .4); X.add(slide_whistle(1500, 520, .22), FL + .36, .050, .5); X.add(splat(1.0, 14, drops=30), FL + .54, .40, .5)
wb(told.t0 + .72, 690, .30, -.2); wb(told.t0 + .92, 520, .26, -.2)
# ---- his river ----
a, b = at('s_river'); k = tune(a + .10, b, .50, 0); X.add(gnawing(.55), a + .02, .10, .3); X.add(chirps(3, 3300), a + 1.5, .05, -.5)
a, b = at('s_snow'); [X.add(plip(1500 - 110 * i), a + .16 + .13 * i, .13, .3 * (-1) ** i) for i in range(9)]; X.add(slide_whistle(980, 330, .95), a + .28, .030); tune(a, b - .02, .30, k, lead=None, low=.6); X.add(plopp(420), b - .28, .22, .2)
a, b = at('s_title'); X.add(whoosh(.24), a - .18, .12); X.add(boom(1.9, 42), a + .02, .46); pad_(a, b, (73.42, 110.0, 146.83, 174.61, 220.0), .27, 900, .02, .3); [M.add(marimba(f, 1.2, .3), a + .06 + .07 * i, .30) for i, f in enumerate((293.66, 349.23, 440.0))]; X.add(gasp(.36, 2, .10), a + .10, .16); X.add(splat(.7, 21), a + .5, .14, -.3)
# ---- do not stand up ----
a, b = at('s_stand'); q = stand.at(5) - .03; [M.add(marimba(f, .8, .6), stand.at(3) - .02 + .06 * i, .34) for i, f in enumerate((293.66, 369.99, 440.0, 587.33))]; X.add(splat(.8, 31), a + .22, .22); tune(a, stand.at(3) - .06, .40, 0, lead=None); X.add(buzz(), q + .02, .20); X.add(stamp_(), q, .30); X.add(under(splat(.9, 33), 1600), q + .10, .28, .4)
a, b = at('s_foot'); q = stand.at(8) + .02; X.add(plunge(.9, 4, .6), a + .02, .16); X.add(chomp(), q - .02, .34); [X.add(stone(420 + 90 * i, .14, 3 + i), q + .01 * i, .50, (-.4, .4)[i % 2]) for i in range(2)]; X.add(thump(66), q, .34); X.add(bubbling(1.6, 22), q + .15, .11); [(X.add(under(rubbery(.30, 170 + 50 * i, 3 + i), 2600), t_, .22), X.add(woodcreak(.22, 110, 60, 14 + i, .3, 6), t_ + .06, .07)) for i, t_ in enumerate((stand.at(13), stand.at(14) + .10))]; pad_(a, b, (73.42, 77.78, 110.0), .22, 420, .3, .15, .010)
# ---- like a log ----
a, b = at('s_float'); k = tune(a + .02, at('s_log')[1], .50, 0, lead='marimba'); X.add(ding(1318.5), back.at(2) - .02, .15); X.add(pop(600), back.at(3) - .03, .11, .4); X.add(whoosh(.26), we(back, 6) - .02, .11, .4); X.add(splat(.7, 41), a + .02, .14)
a, b = at('s_log'); X.add(chirps(4, 3700, 3), a + .42, .11, -.5); X.add(chirps(7, 3200, 3), a + .82, .11, .5); X.add(plopp(300), back.at(10) - .16, .30); [wb(back.at(12) + .10 + .224 * i, 640, .22, .1) for i in range(3)]
# ---- the canoe ----
a, b = at('s_letgo'); ld(a + .04, 110, .30); X.add(hullhit(.5, 5), a + .05, .16, .2); pz = lambda t, f, g=.42: M.add(upright(f, .5), t, g, -.05); [pz(a + .10 + .40 * i, f) for i, f in enumerate((98.0, 98.0, 92.5, 98.0))]; [wb(a + .30 + .40 * i, 930, .14, .3) for i in range(4)]; X.add(splat(.5, 44), a + .40, .10, .5)
a, b = at('s_no'); [(X.add(rubbery(.26, 150 + 40 * i, 5 + i), t_, .13, (-.3, .3)[i]), ld(t_ + .16, 120 - 16 * i, .42), X.add(woodcreak(.30, 130, 80, 17 + i, .3, 7), t_ + .02, .13)) for i, t_ in enumerate((boat.at(6) - .05, boat.at(8) - .08))]
a, b = at('s_save'); X.add(chatter(7, .075, 4), a + .34, .14, -.3); X.add(shimmer((2093.0, 2349.3, 2793.8), .07, .9), a + .30, .040); X.add(splat(.9, 47), boat.at(15) - .06, .22, -.4); pad_(a, b, (98.0, 146.83, 233.08), .15, 520, .4, .3)
a, b = at('s_tome'); tune(a, b, .40, 0, lead='bassoon'); X.add(splat(.6, 49, drops=20), a + .1, .06, .4)
# ---- the tree ----
a, b = at('s_tree'); pad_(a, b, (73.42, 110.0, 146.83, 155.56), .20, 520, .5, .15, .008); [M.add(logdrum(92.5), a + .42 * i, .34) for i in range(5)]; X.add(woodcreak(.7, 95, 60, 12, .3, 7), a + .5, .10)
a, b = at('s_wont'); X.add(scribble(.5, 6), a + .02, .16); q = we(tree, 9) + .02; X.add(knock(300, .16), q + .02, .60); X.add(buzz(), q + .05, .16); X.add(stamp_(), q + .03, .30); [M.add(logdrum(92.5 + 4 * i), a + .42 * i, .36) for i in range(1, 5)]
a, b = at('s_roll'); q = tree.at(16); X.add(splat(1.0, 51), q + .06, .30); [X.add(splat(.42, 60 + i, drops=10), q + .36 + .175 * i, .20, .2 + .1 * i) for i in range(int((b - q - .4) / .175) + 1)]; [M.add(logdrum(98.0 * 2 ** (i / 12)), a + .21 * i, .34 + .02 * i) for i in range(int((b - a) / .21) + 1)]; X.add(breath_in(.4), q + .20, .10)
a, b = at('s_top'); q = tree.at(25) + .04; X.add(woodcreak(.6, 105, 60, 19, .3, 9), a + .06, .20); X.add(under(rub(.4), 1800), a + .1, .20); ld(q, 82, .60); X.add(splat(.8, 71, drops=30), q + .02, .22); X.add(ding(1318.5), q + .14, .17); [M.add(glass(f * 2, 2.4), q + .56 + .21 * i, .11, (-.3, .1, .3)[i]) for i, (f, _) in enumerate(LIGHT[:3])]      # three notes of the light: somebody has been here
# ---- fur ----
a, b = at('s_out'); X.add(chatter(12, .07, 6), a + .1, .12); [X.add(plip(1300 + 90 * (i % 4)), a + .2 + .17 * i, .08, .2 * (-1) ** i) for i in range(6)]
a, b = at('s_watch'); tune(a, b, .42, 0, lead=None, comp=.6)
a, b = at('s_fur'); q = fur.at(15) - .08; X.add(zipper(.34), a + .05, .16); X.add(whoosh(.24), q - .04, .20, .3); X.add(splat(.4, 77, drops=18), q + .10, .16, .4); [M.add(marimba(f, .9, .6), q + .12 + .07 * i, .36) for i, f in enumerate((392.0, 493.88, 587.33, 783.99))]
a, b = at('s_gasp'); X.add(gasp(.42, 3, .16), a + .02, .22); X.add(gasp(.34, 5, .22), a + .07, .14, -.5); X.add(gasp(.34, 6, .22), a + .10, .14, .5); wb(a + .52, 520, .20)
a, b = at('s_wet'); [X.add(splat(.8, 80 + i, 500, 2600, drops=50), dry.at(1) + .32 + .97 * i, .20, .2) for i in range(2)]; X.add(rubbery(.4, 210, 8), dry.at(1) + .2, .07); tune(a + .1, b, .34, 0, lead=None)
a, b = at('s_dry'); X.add(under(rub(.36, 300, 2600), 3000), dry.at(10) - .12, .20, .2); X.add(poof(), dry.at(12) - .06, .30); X.add(shimmer((784.0, 987.8, 1174.7, 1568.0), .05, .9), dry.at(12) - .02, .07)
a, b = at('s_quest'); [X.add(scribble(.17, 7 + i), a + .03 + .26 * i, .22, .4) for i in range(3)]; wb(b - .30, 690, .24); wb(b - .14, 520, .20)
# ---- his lodge ----
a, b = at('s_lodge'); X.add(flaps(7, .04, 700), a + .16, .16); X.add(whoosh(.32), a + .12, .16); ld(a + .40, 130, .40); tune(a + .02, b, .40, 0, lead=None)
a, b = at('s_list'); [(X.add(stamp_(), t_, .30, .4), wb(t_ + .02, 480, .22, .4)) for t_ in (lodge.at(6) - .12, lodge.at(8) - .12)]; q = lodge.at(8) + .28; X.add(scribble(.14, 9), q - .18, .16, .4); X.add(ding(1568.0), q, .16, .4); M.add(upright(98.0, .5), q + .22, .40); M.add(upright(92.5, .6), q + .44, .40)      # the only thing on the list that he likes
a, b = at('s_kids'); X.add(giggles(8, who=2), a - .02, .40); tune(a, b, .17, 16, lead=None)
a, b = at('s_wind'); X.add(flaps(16, .06, 520), lodge.at(17), .10, -.4); [X.add(ding(1318.5 * 2 ** (i * 2 / 12)), q, .14, (-.3, .3)[i]) for i, q in enumerate((lodge.at(19), lodge.at(23)))]; [M.add(mbox(f, 1.6), a + .30 + .40 * i, .16, .2 * (-1) ** i) for i, f in enumerate((392.0, 466.16, 587.33, 523.25, 466.16, 392.0))]; pad_(a, b, (98.0, 146.83, 233.08), .11, 520, .5, .4)
# ---- 3 AM ----
a, b = at('s_slap'); q = tail.at(3) + .03; X.add(whoosh(.30, False), q - .32, .18, .2); X.add(tailslap(), q - .004, .92); X.add(thump(62), q, .40)
a, b = at('s_all'); [(X.add(slide_whistle(700 + 90 * i, 420, .26), t_ + .08, .035, .3 * i - .2), X.add(plopp(250 + 70 * i), t_ + .40, .52, .2 + .2 * i)) for i, t_ in enumerate((tail.at(8) - .05, tail.at(9), tail.at(10) + .10))]; [M.add(upright(f, .5), a + .30 * i, .36) for i, f in enumerate((98.0, 0, 98.0, 0, 92.5, 0, 98.0)) if f]
a, b = at('s_stay'); [wb(tail.at(14) + .20 * i, (930, 690)[i % 2], .18) for i in range(3)]
a, b = at('s_learn'); X.add(plopp(330), a - .02, .22); [wb(tail.at(17) + .16 + .285 * i, 640, .18, .1) for i in range(2)]
# ---- 5:48 ----
a, b = at('s_sun'); pad_(a, at('s_noask')[0], (98.0, 146.83, 246.94, 293.66, 392.0), .17, 1100, 1.4, .25, .003); [X.add(chirps(k_, f), a + t_, g_, p) for t_, k_, f, g_, p in ((.3, 1, 3620, .07, -.5), (1.1, 4, 3300, .08, .5), (1.9, 2, 3800, .06, -.2), (2.7, 5, 3500, .06, .6))]; q = sun.at(9); [M.add(marimba(f, 1.4, .3), sun.at(1) + .22 * i, .22) for i, f in enumerate((196.0, 246.94, 293.66, 392.0, 493.88))]; X.add(shimmer((784.0, 987.8, 1174.7, 1568.0, 1975.5), .055, 1.3), q - .12, .10)
a, b = at('s_noask'); wb(sun.at(12) + .30, 690, .26); wb(sun.at(12) + .46, 520, .22); X.add(chirps(3, 3400, 3), a + .1, .05, .5)
a, b = at('s_come'); k = tune(a, at('s_note')[1] - .02, .46, 0, lead='whistle', major=True); X.add(yoohoo(1.0, .24, .5, .32, .6), a + .16, .07, .4); [X.add(splat(.4, 90 + i, drops=10), a + .1 + .6 * i, .08, .4) for i in range(2)]
a, b = at('s_note'); X.add(crinkle(.18, 3), a + .02, .16); X.add(ding(1568.0), come.at(11), .16, .3)
# ---- how he knew ----
a, b = at('s_how'); q = how.at(7) + .04; [M.add(upright(f, .5), a + .28 * i, .42) for i, f in enumerate((98.0, 116.54, 130.81, 138.59)) if a + .28 * i < q - .1]; X.add(woodcreak(.30, 120, 90, 12, .3, 7), q - .30, .15, -.4); ld(q, 74, .66); X.add(thump(58), q, .36); X.add(slide_whistle(500, 1700, .34), q + .05, .060, .3); X.add(hullhit(1.0, 3), q + .05, .32, .3); X.add(splat(1.3, 5, drops=46), q + .15, .50, .3)
a, b = at('s_roof'); X.add(whoosh(.22), a - .12, .10); ld(a + .02, 98, .50); [M.add(marimba(f, 1.6, .3), a + .04 + .05 * i, .26) for i, f in enumerate((196.0, 246.94, 293.66, 392.0))]; pad_(a, b, (98.0, 146.83, 246.94), .14, 700, .1, .2); X.add(giggles(4, seed=41, who=2), a + .72, .16, .4)
a, b = at('s_door'); tune(a, TOT - .02, .52, 0); [X.add(splat(.4, 95 + i, drops=10), a + .3 + 1.1 * i, .08, .4) for i in range(2)]; q = TOT - .42; wb(q, 700, .36, .3); X.add(pop(420), q, .06, .3)
for q in (X, M): q.b[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))[:, None]
clear_words(E, V, M, X, B, more={'hook': 10, 'told': 9, 'back': 9.5, 'boat': 10.5, 'tree': 9.5, 'how': 10, 'end': 11}); shot_levels(E, V, M, X, B); mixdown(E, 'ep28', V, M, X, B)
