from sound_more import *
import ep08 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, look, title, relax, moon_, duck, pee, hold, rules, tall, safe, live, four, sun, none, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR; shot = lambda k: st[k]
# ---- beds: a still winter night outside, a small fire inside, almost nothing in the outhouse ----
wnd = by_shot(E, dict(s_first=.8, s_eyes=.5, s_howl1=.8, s_title=1.0, s_nomoon=.7, s_rise=.7, s_quiet=.8, s_howl2=.7, s_letters=.7, s_small=.6, s_far=1.0, s_burst=1.0, s_norun=.8, s_noback=.8, s_chase=1.0, s_tall=.8, s_back=.9, s_safe=.22, s_look=.25, s_howl3=.8, s_live=.15, s_circle=1.1, s_stare=.9, s_sunup=.4, s_face=.35, s_yawn=.3, s_home=.35, s_cam=.3, s_end=.7))
fire = by_shot(E, dict(s_sill=.8, s_breathe=1.0, s_myth=.9, s_drop=.5, s_up=.5, s_curtain=.9, s_bed=.3, s_dance=.8))
for ch in (0, 1):
    w = white(TOT)[:n]; g = .6 + .4 * np.sin(tt * .8 + ch) * np.sin(tt * .33 + 1); B.b[:, ch] += wnd * g * 1.15 * (filt(w, [130, 520], 'band') * .30 + filt(w, [800, 2400], 'band') * .08 * (.5 + .5 * np.sin(tt * .7 + 2 * ch)))
B.b += (fire * (crackle(TOT, 24)[:n] + .30 * filt(white(TOT)[:n], [90, 420], 'band')) * .20)[:, None]
# ---- our tune: a small lullaby in E minor. The pack sings in the same key ----
TUNE = ((493.9, 1), (659.3, 1), (784.0, 1.5), (740.0, .5), (659.3, 1), (587.3, 1), (659.3, 1.5), (493.9, .5))
def tune(t0, k=8, beat=.30, g=.11, voice='box', shift=1.0):
    t = t0
    for f, b in TUNE[:k]: f *= shift; M.add(reverb(mbox(f, 1.4), 1.3, .4, 7000, .4) if voice == 'box' else reverb(flute(f / 2, b * beat + .35), 1.6, .5, 3800, .4) if voice == 'flute' else pluck(f / 2, .6, 1700), t, g, .2 * np.sin(t * 3)); t += b * beat
def low(t0, t1, notes=(82.4, 123.5, 164.8, 196), g=.17, cut=760, a=.3, r=.3, det=.007): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def sneak(t0, t1, notes=(164.8, 0, 196, 185, 0, 164.8, 0, 155.6), step_=.19, g=.16):
    i = 0; t = t0
    while t < t1 - .10: f = notes[i % len(notes)]; (M.add(pluck(f, .4, 1500), t, g, .25 * (-1) ** i) if f else None); i += 1; t += step_
def no(t, g=1.0): X.add(buzz(), t, .15 * g); X.add(buzz(), t + .19, .13 * g); X.add(boom(.9, 60), t - .01, .46 * g)
def snowstep(t, g=.30, pan=0.0): X.add(crunch(.12), t, g, pan); X.add(thump(82), t, g * .5, pan)
def HOWL(t0, d, stop=None, seed=1, g=1.0, small=True): X.add(pack_howl(d, stop, seed, small=small), t0, .92 * g); X.add(boom(1.3, 50), t0, .34 * g)
def drops_(t0, seed=1, k=9):      # the letters land in the snow
    r = np.random.default_rng(seed); [(X.add(crunch(.10), t0 + .34 + .05 * i + r.uniform(0, .04), .34, r.uniform(-.7, .7)), X.add(pop(260 + 40 * i), t0 + .34 + .05 * i, .07, r.uniform(-.7, .7))) for i in range(k)]
# ---- shot by shot ----
a, b = shot('s_first'); low(0, b, (41.2, 82.4, 123.5, 155.6), .34, 620, .03, .4, .010); X.add(boom(1.6, 44), 0, .44); [snowstep(.10 + .215 * i, .20, .8 * (-1) ** i) for i in range(9)]; X.add(bear_breath(.8, seed=5), .95, .16, .5); [M.add(pluck(f, .7, 1500), .10 + .24 * i, .15, .4 * (-1) ** i) for i, f in enumerate((164.8, 196, 185, 155.6))]
X.add(boom(1.0, 56), hook.at(7) - .05, .36)
a, b = shot('s_sill'); [X.add(heart(), a + .10 + i * .52, .46) for i in range(3)]; low(a, b, (82.4, 87.3, 123.5), .20, 560, .1, .2, .012); X.add(squeak(.35, 700), a + .95, .022); X.add(rub(.5, 400, 2600), a + .8, .10)
a, b = shot('s_eyes'); [(M.add(pluck((329.6, 311.1, 392, 370, 440, 415.3, 493.9, 466.2, 523.3, 554.4)[i], .5, 2600), a + .08 + .10 * i, .15, .6 * np.sin(i * 2.2)), X.add(click(2600), a + .08 + .10 * i, .10, .6 * np.sin(i * 2.2))) for i in range(10)]; low(a, b, (61.7, 82.4, 87.3), .24, 420, .2, .2, .012)
a, b = shot('s_peek'); X.add(rings(.36, 7, 2), a + .02, .20); X.add(breath_in(.4, 1.0), b - .52, .26); X.add(sweep(180, 720, b - a - .1) * adsr(b - a - .1, .5, .03), a + .1, .045); X.add(heart(), a + .2, .44)
a, b = shot('s_howl1'); HOWL(a, 1.55, seed=1); low(a, b, (82.4, 123.5, 164.8, 246.9), .22, 900, .05, .3)
X.add(whoosh(.3), title.t0 - .24, .14); X.add(boom(1.9, 46), title.t0 - .04, .66); low(title.t0 - .02, title.t0 + 1.8, (41.2, 82.4, 123.5, 164.8, 196), .27, 900, .04, .6); tune(title.t0, 6, .205, .14)
a, b = shot('s_breathe'); X.add(breath_in(.42), a + .06, .30); X.add(breath_out(.95), a + .50, .44, .15); low(a, b + .1, (98, 146.8, 196, 246.9), .17, 1000, .2, .3)
a, b = shot('s_menu'); X.add(pop(420), a + .04, .24, -.4); X.add(ding(1174.7), a + .22, .08, -.4); sneak(a + .02, b, (196, 246.9, 293.7, 246.9), .17, .14); q = relax.at(5) - .10; X.add(pop(330), q, .24, .4); X.add(buzz(), q + .12, .12, .4); [X.add(filt(white(.09), [900, 3000], 'band') * adsr(.09, .02, .05), a + .18 + .17 * i, .16) for i in range(6)]
a, b = shot('s_myth'); q = relax.at(17) - .03; X.add(creak(.9, 190, 150, 6), a + .1, .07, -.2); low(a, q, (82.4, 123.5, 196, 246.9), .15, 900, .3, .1); tune(a + .1, 5, .30, .075, 'flute'); X.add(stamp_(), q, .62); X.add(boom(1.0, 60), q, .40); X.add(creak(.5, 260, 200, 8), q + .10, .10); no(q + .02, .25)
a, b = shot('s_nomoon'); X.add(whoosh(.35, False), a, .12); [X.add(reverb(mbox(f, .8), 1.0, .4, 8000, .6), a + .1 + .12 * i, .035, .6 * (-1) ** i) for i, f in enumerate((1568, 1976, 2349, 1760))]; X.add(knock(180, .2), a + .32, .30, .1); X.add(creak(.6, 230, 190, 11), a + .38, .08, .1)
a, b = shot('s_rise'); q = a + .48; M.add(reverb(flute(329.6, .7), 1.4, .4, 4000, .4), a + .02, .06); X.add(slide_whistle(330, 660, .5), a, .030); HOWL(q, 1.45, seed=2)
# duck, peek, duck: the gag lives on what is NOT heard
a, b = shot('s_drop'); q = duck.at(1); X.add(slide_whistle(780, 260, .24), q - .04, .075); X.add(thump(66), q + .14, .62); X.add(rub(.18, 300, 1800), q + .02, .24)
a, b = shot('s_quiet'); X.add(click(1300), a + .42, .06, .3)
a, b = shot('s_up'); X.add(slide_whistle(300, 560, .20), a + .02, .030)
a, b = shot('s_howl2'); q = duck.at(6) - .02; HOWL(a + .04, 1.9, stop=q - a - .04, seed=3)
a, b = shot('s_letters'); X.add(slide_whistle(780, 260, .22), q - .05, .060); X.add(thump(66), q + .14, .46); drops_(q + .04, 3)
a, b = shot('s_small'); q = duck.at(7) + .56; X.add(reverb(aroo(), .9, .25, 5000, .30), q, .42, .05); [M.add(pluck(f, .5, 1300), q + .64 + .20 * i, .20) for i, f in enumerate((164.8, 155.6))]; X.add(click(900), q + .60, .16, -.4)
# two o'clock
a, b = shot('s_curtain'); q = pee.at(1); X.add(rings(.24, 9, 5), q - .02, .24); X.add(thump(74), q + .18, .44); t0 = pee.at(2) + .1; [X.add(clap(), k * np.pi / 13, .22) for k in range(400) if t0 + .05 < k * np.pi / 13 < b]; sneak(a, b, (196, 0, 164.8, 0), .20, .13)
a, b = shot('s_bed'); [X.add(drip(950 + 120 * (i % 3)), a + .46 * (i + .8), .44, .4) for i in range(5) if a + .46 * (i + .8) < b]; [X.add(tick(1500 if i % 2 else 1900), a + .23 * i + .05, .055, -.4) for i in range(int((b - a) / .23))]; X.add(rub(.4, 200, 1500), a + .9, .14); low(a, b, (82.4, 87.3), .15, 420, .2, .2, .012)
for i in range(8): X.add(tick(2600), pee.at(3) - .33 + i * .040, .08)
a, b = shot('s_far'); X.add(creak(.8, 210, 170, 14), a + .25, .12, -.5); low(a, b, (41.2, 82.4, 87.3, 123.5), .32, 520, .08, .2, .010); X.add(boom(1.3, 46), a, .40); X.add(reverb(owl(330), 2.0, .6, 3000, .7), a + .62, .08, .5)
a, b = shot('s_dance'); K = [k * np.pi / 13 for k in range(1000) if a < k * np.pi / 13 < b - .04]; [X.add(thump(92 + 14 * (i % 2)), t, .20) for i, t in enumerate(K)]; sneak(a, b, (196, 233.1, 196, 246.9, 196, 261.6), .121, .10); X.add(pop(500), hold.at(3) + .16, .10, .4); q = hold.at(5) + .24; X.add(filt(white(b - q), [700, 4200], 'band') * adsr(b - q, .05, .05) * (.7 + .3 * np.sin(2 * np.pi * 21 * T(b - q))), q, .14, .4); [X.add(blip(520 + 80 * (i % 4), .06), q + .07 * i, .10, .4) for i in range(int((b - q) / .07))]
a, b = shot('s_burst'); X.add(thump(58), a + .03, .52); X.add(clunk(130, .8), a + .03, .22); X.add(whoosh(.4), a, .26); X.add(creak(.4, 200, 280, 15), a + .08, .10); [M.add(tuba(f, .22), a + .22 + .20 * i, .15) for i, f in enumerate((82.4, 77.8, 73.4))]
# the walk
a, b = shot('s_norun'); q = rules.at(2); X.add(whoosh(.4), a + .24, .22, -.5); [snowstep(a + .28 + .11 * i, .16, -.4) for i in range(4)]; no(q); low(a, b, (82.4, 123.5, 155.6), .14, 640)
a, b = shot('s_noback'); q = rules.at(7); low(a, b, (82.4, 87.3, 130.8), .20, 600, .3, .1, .012); [X.add(heart(), a + .1 + .42 * i, .40) for i in range(3)]; X.add(bear_breath(.7, seed=8), a + .3, .12, -.6); no(q)
a, b = shot('s_chase'); bt = .138
for i in range(int((b - a) / bt)): t = a + i * bt; M.add(tuba((82.4, 0, 123.5, 0)[i % 4] or 82.4, .12) if i % 2 == 0 else pluck((196, 246.9)[i // 2 % 2], .2, 2200), t, .15 if i % 2 == 0 else .16); snowstep(t, .17, .5); X.add(crunch(.06), t + .05, .15, -.6)
X.add(flutter(b - a), a, .16, .1); X.add(whoosh(b - a, True), a, .12)
a, b = shot('s_tall'); X.add(slide_whistle(260, 420, .2), tall.at(1) + .02, .045); X.add(slide_whistle(320, 560, .2), tall.at(2) + .02, .045); X.add(pop(380), tall.at(4) - .04, .26); sneak(a, tall.at(4) - .1, (164.8, 0, 196, 0), .18, .13); [M.add(pluck(f, .5, 2000), tall.at(4) + .12 * i, .11) for i, f in enumerate((246.9, 293.7, 329.6))]
a, b = shot('s_back'); [snowstep(t, .32, -.2) for t in [k * np.pi / 6.5 for k in range(400)] if a < t < b - .05]; q = tall.t1; X.add(pack_howl(q - a + .1, None, 6, .6, False) * np.linspace(.1, .5, int((q - a + 2.0) * SR))[:len(pack_howl(q - a + .1, None, 6, .6, False)), None], a + .30, .17); HOWL(q + .06, .80, seed=4, g=.62); low(a, b, (82.4, 123.5, 164.8, 185), .15, 760); X.add(flutter(b - a, 9), a, .07)
# the outhouse
a, b = shot('s_safe'); X.add(thump(54), a + .02, .56); X.add(clunk(170, .7), a + .02, .22); X.add(knock(210, .2), a + .02, .30); X.add(click(1800), a + .19, .5, .4); X.add(clunk(420, .3), a + .19, .20, .4); X.add(breath_out(.7), a + .30, .30); q = safe.at(5) - .1; [X.add(reverb(mbox(f, .9), 1.1, .4, 8000, .5), q + .07 * i, .07, .4 * (-1) ** i) for i, f in enumerate((987.8, 1318.5, 1568, 1976))]; low(q, b, (98, 146.8, 196, 246.9), .13, 1100, .3, .3)
a, b = shot('s_look'); X.add(rub(.5, 300, 1800), a + .05, .16); X.add(sweep(200, 760, b - a) * adsr(b - a, .4, .02), a, .018); X.add(breath_in(.3, .6), a + .02, .14)
a, b = shot('s_howl3'); HOWL(a + .05, 1.60, seed=5); low(a, b, (82.4, 123.5, 164.8, 246.9), .20, 900, .05, .3)
a, b = shot('s_live'); tune(a + .06, 6, .235, .13); low(a, b + .1, (98, 146.8, 246.9), .13, 900, .2, .3); X.add(knock(300, .15), a + .06, .22, -.4); X.add(knock(340, .15), a + .20, .20, .4)
for i in range(8): X.add(tick(2600), four.t0 - .33 + i * .040, .08)
a, b = shot('s_circle'); [X.add(tick(2400 if i % 2 else 2000), a + .11 * i, .055) for i in range(int((b - a) / .11))]; low(a, b, (61.7, 82.4, 123.5, 146.8), .24, 520, .5, .3); X.add(reverb(owl(300), 2.0, .6, 3000, .7), a + 1.6, .06, -.6); M.add(reverb(flute(246.9, 1.2), 1.6, .5, 3400, .5), a + .5, .035)
a, b = shot('s_stare'); low(a, b, (82.4, 87.3, 123.5), .19, 460, .4, .3, .012); sneak(a + .3, b - .3, (164.8, 0, 0, 155.6, 0, 0), .24, .12); [X.add(filt(white(.09), [900, 3000], 'band') * adsr(.09, .02, .05), a + 1.65 + .17 * i, .15) for i in range(8)]; [X.add(click(1100 + 200 * i), a + .5 + .55 * i, .07, .6 * (-1) ** i) for i in range(4)]
# sunrise
a, b = shot('s_sunup')
for i in range(8): X.add(tick(2600), sun.t0 - .35 + i * .040, .09)
M.add(pad((82.4, 123.5, 196, 246.9, 329.6, 392), b - a + .5, .06, .6, 2100), a, .36); X.add(boom(1.3, 58), a, .28); [M.add(pluck(f, 1.2, 4200), a + .1 + i * .11, .10, .5 * np.sin(i)) for i, f in enumerate((164.8, 196, 246.9, 329.6, 392, 493.9, 659.3))]; [X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + s_, .040, p) for i, (f, s_, p) in enumerate(((3300, .5, -.6), (2700, 1.2, .5), (3900, 1.8, .7)))]
a, b = shot('s_face'); cut = a + (sun.at(9) - a - .10) + .30; X.add(creak(.34, 180, 300, 17), a, .20, .1); X.add(pack_howl(1.6, cut - a - .20, 7), a + .20, .42); [M.add(reverb(mbox(f, 1.2), 1.4, .5, 8000, .5), cut + .02 + .05 * i, .085, .5 * (-1) ** i) for i, f in enumerate((659.3, 987.8, 1318.5, 1568))]; drops_(cut, 5, 7); M.add(pad((82.4, 164.8, 246.9, 311.1, 415.3), b - cut + .5, .08, .4, 2300), cut, .24)
a, b = shot('s_yawn'); [X.add(big_yawn(.62, f, i), a + .05 + .10 * i, g, p) for i, (f, g, p) in enumerate(((230, .34, -.5), (190, .30, .5), (420, .30, 0)))]
a, b = shot('s_home'); [snowstep(a + .06 + .13 * i, .15, -.4) for i in range(int((b - a) / .13))]; tune(a - .1, 8, .20, .10); X.add(reverb(bird(3100, 9), .8, .2, 8000, .3), a + .5, .045, .6)
# the camera
a, b = shot('s_cam'); X.add(whoosh(.25), a - .02, .16); X.add(click(1500), a + .24, .4); [(X.add(beeper(.05, 1900), a + q, .10), X.add(click(1100), a + q, .34, .2)) for q in (.52, .98, 1.44)]; low(a, b, (82.4, 123.5, 155.6, 196), .20, 700, .1, .2, .010); [M.add(pluck(f, .5, 1500), a + .1 + .46 * i, .14) for i, f in enumerate((164.8, 155.6, 146.8, 138.6))]
a, b = shot('s_end'); X.add(whoosh(.6), a + .02, .24); X.add(static(.4, 160), a + .1, .03); q = end.t1 + .13; m = pack_howl(2.3, 1.36, 8, .35)
cam_ = np.stack([np.tanh(filt(filt(m[:, i], [480, 2600], 'band'), 480, 'high') * 2.2) * .5 for i in (0, 1)], 1); w = np.clip((np.arange(len(m)) / SR - .06) / .40, 0, 1)[:, None]; X.add(cam_ * (1 - w) + m * w, q, .98); X.add(boom(1.6, 48), q + .44, .42); low(a, q, (61.7, 82.4, 87.3), .26, 420, .3, .2, .010)      # out of the little speaker, then for real
M.add(pad((82.4, 123.5, 196, 246.9, 329.6), 1.1, .1, .4, 1600), q + .30, .22); [X.add(tone(f, .16) * adsr(.16, .01, .08), q + .66, .02) for f in (880, 932)]
X.add(rings(.18, 7, 9), q + 1.25, .30); X.add(thump(72), q + 1.41, .52); low(q + 1.43, TOT, (41.2, 82.4, 123.5, 155.6), .30, 620, .1, .05, .010)
clear_words(E, V, M, X, B); mixdown(E, 'ep08', V, M, X, B)
