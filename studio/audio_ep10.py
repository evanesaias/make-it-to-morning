from sound_more import *
import ep10 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, calm, lost, title, top_, shore, flar, night, ship_, sun, wait, laugh, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR; shot = lambda k: st[k]
# ---- beds: almost nothing. Water at the hull, a breath of night air, and a low sea under everything ----
lap = by_shot(E, dict(s_flip=.5, s_miles=.8, s_bird=1.0, s_calm=1.0, s_shrug=1.0, s_radio=1.1, s_phone=1.0, s_title=.5, s_water=1.4, s_ontop=1.2, s_heat=1.0, s_shore=.9, s_far=1.0, s_spot=.3, s_one=.9, s_look=.5, s_mid=1.0, s_oneam=1.0, s_twoam=1.0, s_trails=.8, s_engine=.9, s_light=.5, s_red=.5, s_sunup=.8, s_still=.8, s_wait=.7, s_feet=1.3, s_two=1.2, s_laugh=.9, s_sink1=.3, s_head=.6, s_end=.2))
low = by_shot(E, dict(s_flip=.7, s_title=.7, s_phone=.3, s_trails=.35, s_red=.4, s_sink1=.8, s_sink2=1.0, s_sink3=1.2, s_end=.9)); air = by_shot(E, dict(s_miles=.9, s_calm=.5, s_shrug=.4, s_shore=.6, s_far=.6, s_mid=.6, s_oneam=.6, s_twoam=.6, s_trails=.9, s_engine=.7, s_red=.7, s_sunup=.5, s_still=.5, s_head=.4))
B.b += lapping(TOT)[:n] * lap[:, None] * .22
for ch in (0, 1):
    w = white(TOT)[:n]; B.b[:, ch] += low * (filt(filt(w, 150), 150) * .85 + .035 * np.sin(2 * np.pi * 49 * tt) * (1 + .4 * np.sin(tt * 1.7))) + air * (.6 + .4 * np.sin(tt * .5 + ch)) * filt(w, [180, 620], 'band') * .10
# ---- the bird has two notes. At the end somebody else has them too, three octaves down ----
def bird(t, g=.10, step_=.34, wet=.55): [M.add(reverb(mbox(f, 1.6), 1.8, .6, 7000, wet), t + i * step_, g, (-.25, .25)[i]) for i, f in enumerate((880.0, 622.3))]
def pad_(t0, t1, notes, g=.17, cut=760, a=.3, r=.3, det=.006): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def tune(t0, k=14, step_=.165, voice='pluck', g=.12, shift=1.0, major=False): M.add(reverb(shanty(k, step_, voice, shift, major), 1.0, .3, 5200, .22), t0, g)
def no(t, g=1.0): X.add(buzz(), t, .15 * g); X.add(buzz(), t + .19, .13 * g); X.add(boom(.9, 60), t - .01, .46 * g)
def pizz(t0, notes, step_=.12, g=.15, cut=1700): [M.add(pluck(f, .4, cut), t0 + i * step_, g, .25 * (-1) ** i) for i, f in enumerate(notes) if f]
def ticks(t, k=8, step_=.040, g=.09): [X.add(tick(2600), t + i * step_, g) for i in range(k)]
# ---- it flips ----
a, b = shot('s_flip'); q = hook.at(2) - .16; X.add(deep_groan(1.4, 44, 70, 3), 0, .24); X.add(boom(1.4, 46), 0, .30); X.add(creak(.7, 120, 260, 4), .02, .12, -.2); X.add(whoosh(.55, True), q, .26); X.add(twang(210), q + .12, .22, .4); X.add(splashing(1.3, 1.35, 7), q + .72, .66); X.add(boom(1.4, 50), q + .72, .52); X.add(clunk(150, .8), q + .72, .26); X.add(splashing(.8, .7, 9), q + 1.02, .34, .4); pad_(0, b, (36.7, 73.4, 110, 155.6), .30, 560, .04, .3, .009)
a, b = shot('s_miles'); pad_(a, b + .2, (73.4, 110, 146.8), .20, 500, .3, .5, .008); [X.add(stroke_, a + .08 + .38 * i, .16, .3) for i, stroke_ in enumerate([splashing(.34, .4, 20 + i) for i in range(3)])]; X.add(reverb(ding(1174.7), 2.2, .8, 6000, .9, 5), a + .1, .020)
a, b = shot('s_bird'); X.add(splashing(.6, .5, 11), a, .24, -.4); X.add(click(1700), a + .30, .34, -.2); bird(hook.at(11), .16); pad_(a, b, (73.4, 110, 155.6), .20, 560, .2, .3, .010); X.add(heart(), hook.at(14) + .30, .40)
# ---- a sea like glass ----
a, b = shot('s_calm'); [X.add(pop(380 + 60 * i), calm.at(q), .20, p) for i, (q, p) in enumerate(((2, -.3), (4, .3)))]; X.add(reverb(sweep(3400, 1700, .5) * adsr(.5, .10, .3), 1.8, .6, 9000, .9, 8), E.STAR, .028, .3); [X.add(reverb(mbox(f, .8), 1.4, .5, 9000, .6), E.STAR + .06 * i, .030, .5 - .2 * i) for i, f in enumerate((2349, 1760, 1480, 1175))]; pad_(a, b, (146.8, 220, 293.7, 440), .10, 900, .6, .5)
a, b = shot('s_shrug'); q = calm.at(8); pizz(calm.at(6), (293.7, 277.2), .22, .16); X.add(slide_whistle(420, 620, .16), q + .22, .040); X.add(whoosh(.22, False), q + .44, .16, .4); pizz(q + .62, (440, 311.1), .13, .13, 2400)
a, b = shot('s_radio'); X.add(thump(80), a + .04, .34); X.add(under(static(b - a - .2, 260), 900), a + .1, .30); X.add(mumble(b - a - .5), a + .30, .34); X.add(pop(300), lost.at(1), .22); X.add(bubbling(b - a, 12, 260, 700, 4), a, .16, .4); pizz(a + .06, (146.8, 0, 174.6, 0, 220), .19, .13)
a, b = shot('s_phone'); X.add(splashing(.6, .5, 13), a - .04, .30); X.add(under(ringtone(2, .8), 1500), a + .12, .26); X.add(under(ringtone(1), 620), a + 1.22, .22); X.add(bubbling(b - a, 20, 220, 720, 6), a + .1, .22); M.add(sweep(220, 110, b - a) * adsr(b - a, .2, .5), a, .030)
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 44), title.t0 - .04, .68); pad_(title.t0 - .02, title.t0 + 1.95, (36.7, 73.4, 110, 146.8, 174.6), .27, 900, .04, .7); M.add(reverb(shanty(9, .125, 'reed'), 1.0, .3, 5200, .25), title.t0 + .02, .085); X.add(deep_groan(1.6, 48, 34, 5), title.t0 + .3, .13)
# ---- get on top ----
a, b = shot('s_water'); X.add(splashing(.7, .7, 15), a, .34); X.add(np.tanh(filt(white(.9), [1800, 5200], 'band') * (np.sin(2 * np.pi * 11 * T(.9)) > .2)) * adsr(.9, .1, .3), a + .1, .050); pad_(a, b, (73.4, 77.8, 110), .18, 620, .1, .2, .010)
a, b = shot('s_ontop'); X.add(splashing(.9, .9, 17), a, .42, -.3); X.add(rub(.3, 300, 2200), a + .12, .28); X.add(thump(66), a + .42, .60); X.add(thump(74), a + .74, .40); X.add(ding(1174.7), a + .84, .085); pizz(a + .06, (220, 293.7, 349.2, 440), .10, .14); [X.add(drip(1000 + 120 * i), a + .5 + .17 * i, .12, .3) for i in range(3)]
a, b = shot('s_heat'); X.add(whoosh(.3), a, .20); X.add(clunk(240, .4), a + .28, .14); X.add(sweep(700, 170, b - a - .7) * adsr(b - a - .7, .1, .4), top_.at(9), .040, -.4); X.add(hiss(1.1), top_.at(9), .10, -.5); [X.add(tick(2300 - 90 * i), top_.at(9) + .22 * i, .10, -.4) for i in range(8)]; pad_(a, b, (73.4, 110, 146.8, 164.8), .17, 800, .2, .3)
# ---- the lights ----
a, b = shot('s_shore'); pad_(a, shore.at(8), (146.8, 220, 293.7, 370, 440), .18, 1500, .4, .1); M.add(reverb(shanty(5, .20, 'box'), 1.6, .5, 5200, .6), a + .2, .055); no(shore.at(8) - .02); pad_(shore.at(8), b, (73.4, 77.8, 116.5), .20, 600, .1, .2, .010)
a, b = shot('s_far'); [X.add(tick(1500 + 110 * i), shore.at(12) + .02 + (shore.at(16) + .3 - shore.at(12)) * (i / 7) ** .9, .22) for i in range(1, 8)]; X.add(whoosh(1.1, False), shore.at(12), .24); [X.add(splashing(.32, .4, 40 + i), a + .35 * i, .22, .4 * (-1) ** i) for i in range(5)]; pizz(a, (146.8, 138.6, 130.8, 123.5, 116.5, 110), .24, .15); X.add(boom(.9, 58), shore.at(16) + .26, .30)
a, b = shot('s_spot'); X.add(rotor(b - a + .1) * adsr(b - a + .1, .15, .3), a, .30); X.add(click(900), a + .04, .40); X.add(ding(987.8), shore.at(25), .085, .3); X.add(whoosh(.45, False), shore.at(26) - .1, .20, -.3); X.add(blip(900, .06), shore.at(26) + .38, .20, -.4); X.add(blip(700, .06), shore.at(26) + .52, .16, -.4); pad_(a, b, (73.4, 110, 146.8), .14, 620, .2, .2)
# ---- one flare ----
a, b = shot('s_one'); X.add(pop(420), flar.at(2), .24, .3); pizz(a + .04, (293.7, 0, 349.2, 0, 440, 0), .15, .13); q = flar.at(5) - .05; X.add(pop(330), q, .22, .3); [X.add(tick(1700 if i % 2 else 2150), q + .16 * i, .11, .3) for i in range(int((b - q) / .16))]; bird(flar.at(5) + .35, .085, .28); pad_(a, b, (73.4, 110, 174.6), .13, 760, .3, .3)
a, b = shot('s_look'); q = flar.at(14) - .08; X.add(whoosh(q - a), a, .14); pizz(a + .06, (220, 0, 207.7, 0, 196, 0, 185), .16, .14); X.add(boom(1.3, 52), q, .52); bird(q + .02, .17, .22); X.add(sweep(300, 900, .14) * adsr(.14, .01, .05), q, .10); pad_(q, b, (73.4, 77.8, 155.6), .22, 700, .05, .3, .012)
# ---- the long night ----
ticks(night.t0 - .34)
for i, nm in enumerate(('s_mid', 's_oneam', 's_twoam')): a, b = shot(nm); X.add(reverb(clank(420 - 40 * i, .8)[:, 0], 1.8, .6, 4200, .5, 3), a + .02, .16, .4); X.add(click(1500), a, .30); M.add(pluck((146.8, 164.8, 174.6)[i], .7, 1500), a + .02, .20); (X.add(squeak(.22, 700), a + .45, .025) if i == 2 else None)
for q in (night.at(1), night.at(3)): ticks(q - .24, 5)
a, b = shot('s_trails'); pad_(a, b + .2, (73.4, 110, 146.8, 220, 293.7, 440), .22, 1300, .5, .6); [M.add(reverb(mbox(f, 1.4), 2.0, .7, 8000, .7), a + .16 * i, .045, .6 * np.sin(i * 1.7)) for i, f in enumerate((587.3, 698.5, 880, 1174.7, 880, 1396.9, 1174.7, 1760, 1396.9, 2349))]; bird(night.at(9) + .02, .12, .40)
# ---- the engine ----
ticks(ship_.t0 - .34)
a, b = shot('s_engine'); d_ = shot('s_red')[1] - a; X.add(motor(d_, 21, 24, .4) * np.linspace(.25, 1, int(d_ * SR)), a, .15, .4); X.add(reverb(filt(horn(.9), 620), 2.4, .8, 1400, .8, 9), ship_.at(5), .20, .5); pad_(a, b, (73.4, 110, 146.8, 174.6), .15, 800, .3, .2); pizz(ship_.at(4), (293.7, 349.2, 440), .13, .13)
a, b = shot('s_light'); q = ship_.at(8) - .02; X.add(clunk(700, .2), q - .12, .22, .3); X.add(whoof(.8), q, .60); X.add(boom(1.2, 60), q, .46); X.add(flare_burn(shot('s_red')[1] - q), q + .02, .13, .2); pad_(q, shot('s_red')[1] + .1, (73.4, 146.8, 220, 293.7, 440), .27, 1900, .05, .3); [M.add(pluck(f, 1.0, 4200), q + .10 * i, .13, .5 * np.sin(i)) for i, f in enumerate((293.7, 349.2, 440, 587.3, 698.5, 880))]
a, b = shot('s_red'); X.add(reverb(horn(.55), 2.0, .7, 2600, .6, 9), a + .42, .15, -.5); X.add(deep_groan(1.5, 40, 31, 8), a + .1, .13)
# ---- morning ----
ticks(sun.t0 - .37)
a, b = shot('s_sunup'); pad_(a, b + .4, (73.4, 146.8, 220, 293.7, 370, 440), .34, 2200, .06, .6); X.add(boom(1.3, 58), a, .28); [X.add(gull(f, k, i), a + s_, .060, p) for i, (f, k, s_, p) in enumerate(((1450, 3, .5, -.6), (1250, 2, 1.5, .6)))]; tune(sun.at(5) - .02, 9, .135, 'pluck', .14, 2.0, True); X.add(splashing(.3, .3, 60), sun.at(6), .10)
a, b = shot('s_still'); pad_(a, b, (146.8, 220, 293.7, 440), .16, 1500, .3, .3); bird(sun.at(12), .11, .38); X.add(gull(1350, 2, 7), a + 1.3, .040, .7)
a, b = shot('s_wait'); X.add(tape_stop(pad((146.8, 220, 293.7), .5, .02, .02, 1500)[:, 0], .45), a - .05, .24); X.add(tick(1200), wait.at(0) + .34, .14); pizz(wait.at(1) - .30, (293.7,), .1, .14)
a, b = shot('s_feet'); bird(a + .02, .15, .30); X.add(drip(900), a + .20, .30); X.add(drip(1150), a + .55, .22, .3)
a, b = shot('s_two'); q = wait.at(7) - .08; tune(a, 14, .118, 'pluck', .16, 2.0, True); [M.add(bass(f, .2), a + .354 * i, .20) for i, f in enumerate((73.4, 110, 73.4, 110, 98, 110, 73.4, 110, 73.4)) if a + .354 * i < b - .1]; [X.add(knock(900 + 160 * (i % 2), .08), a + .15 + .177 * i, .06, .3) for i in range(int((wait.at(11) - a) / .177))]; X.add(pop(470), q, .28); X.add(slide_whistle(700, 230, .42), wait.at(11) + .02, .040); X.add(clap(), wait.at(11) + .10, .34)
a, b = shot('s_laugh'); q = laugh.at(5) - .02; hit = q + .52
for i in range(int((hit - a - .1) / .1848)): X.add(sing(196 - 6 * (i % 4), .10, i, 1.15), a + .06 + .1848 * i, .055, -.2)
X.add(slide_whistle(900, 260, .46), q + .04, .060, .2); X.add(splashing(.8, .7, 63), hit, .50, .3); X.add(blip(300, .14), hit + .08, .30, .3); M.add(pluck(146.8, .8, 1300), hit + .16, .22)
# ---- down ----
a, b = shot('s_sink1'); X.add(under(splashing(1.2, 1.0, 65), 760), a - .02, .50); X.add(bubbling(b - a, 24, 200, 720, 8), a, .26); X.add(sweep(420, 210, b - a) * adsr(b - a, .1, .1), a, .040); pad_(a, b, (73.4, 110, 146.8), .20, 520, .1, .1)
a, b = shot('s_sink2'); X.add(boom(1.6, 40), a, .40); X.add(sweep(210, 92, b - a) * adsr(b - a, .05, .1), a, .055); X.add(bubbling(b - a, 16, 130, 420, 9), a, .22); pad_(a, b, (55, 73.4, 77.8), .28, 360, .1, .1, .010); [X.add(under(clank(180, .8)[:, 0], 700), a + .5 + .5 * i, .10) for i in range(2)]; X.add(heart(), a + .42, .44); X.add(heart(), a + 1.02, .46)
a, b = shot('s_sink3'); q = laugh.t1 + .20; X.add(boom(1.6, 36), a, .42); X.add(sweep(92, 41, q - a) * adsr(q - a, .05, .02), a, .10); X.add(deep_groan(q - a + .1, 34, 58, 11, .3), a, .26); pad_(a, q, (36.7, 38.9, 55, 58.3), .26, 300, .2, .02, .012); [X.add(heart(), a + .15 + .34 * i, .46) for i in range(int((q - a - .1) / .34))]; X.add(chomp(), q, .46)      # and then it is dark, and there is no sound at all
bite = int((q + .42) * SR); e1 = int(end.t0 * SR) - int(.10 * SR)
a, b = shot('s_head'); X.add(gull(1300, 2, 12), a + .02, .022, -.7); [M.add(reverb(mbox(f, 1.4), 1.8, .6, 7000, .5), end.at(3) + .30 * i, .10, (-.2, .2)[i]) for i, f in enumerate((880.0, 622.3))]; pad_(end.at(3), b, (73.4, 77.8), .16, 420, .3, .1, .012)
# ---- not a bird ----
a, b = shot('s_end'); sn = TOT - .30
X.add(boom(2.4, 34), a, .40); X.add(boom(2.0, 41), a + .62, .30)
for i, f in enumerate((110.0, 77.8)): x = np.tanh(sum(tone(f * m, .95, (1, .7, .55, .4, .3, .2)) for m in (1, 1.004, .5)) * .8); M.add(reverb(filt(x, 900) * adsr(.95, .05, .3), 2.0, .7, 1800, .5, 31), a + .10 + .52 * i, .26)
pad_(a, sn, (36.7, 55, 77.8, 110, 155.6), .27, 900, .3, .02, .012); X.add(deep_groan(2.2, 52, 30, 14), end.t1 + .10, .25); X.add(creak(1.3, 60, 110, 21), end.t1 + .20, .20); X.add(under(bubbling(1.6, 26, 120, 420, 15)[:, 0], 900), end.t1 + .1, .26); [X.add(heart(), end.t1 + .30 + .42 * i, .40) for i in range(4)]; X.add(sweep(120, 520, .55) * adsr(.55, .5, .02), sn - .55, .09); X.add(chomp(), sn + .11, .50)
for Q in (M, X, B): f0 = np.ones(n); f0[bite:e1] = .0; Q.b *= smooth(f0, .02)[:, None] if Q is not X else 1
up = by_shot(E, dict(s_title=1.0, s_red=1.0, s_sink3=1.0, s_end=1.0, s_calm=1.9, s_radio=1.9, s_phone=2.0, s_wait=1.8, s_laugh=1.8, s_engine=1.9), 1.45)[:, None]; M.b *= up; B.b *= np.minimum(up, 1.6)      # the quiet shots may breathe a little louder
clear_words(E, V, M, X, B, more={'hook': 11.5}); shot_levels(E, V, M, X, B); mixdown(E, 'ep10', V, M, X, B)
