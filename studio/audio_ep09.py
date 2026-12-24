from sound_more import *
import ep09 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, live, sure, title, q1, a1, nine, disp, light, lamp_, mid_, cat_, ring, empty, couch, sun, end = [E.L[k] for k, _, _ in E.PLAN]
EFFECT['man'] = behind_door; ROOM['man'] = (.7, .16, 2200, .14); GAIN['man'] = 1.10
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR; shot = lambda k: st[k]
# ---- beds: the storm in the open, the same storm through the walls, a mechanical clock that does not need power ----
out_ = by_shot(E, dict(s_dark=1.0, s_cut=.55, s_run=1.7, s_title=1.0, s_peep=.45, s_try=.5, s_crowd=.4, s_round=1.0, s_waffles=.25, s_end=.10))
in_ = by_shot(E, dict(s_cut=.5, s_knob=.9, s_slip=.9, s_lucky=.8, s_live=.9, s_sure=.7, s_choice=.6, s_try=.6, s_dial=.7, s_addr=.7, s_black=.9, s_candle=.7, s_drawer=.6, s_click=.7, s_will=.7, s_tag=.7, s_waffles=.8, s_ring=.6, s_talk=.5, s_search=.7, s_couch=.8, s_lampon=.3))
clk = by_shot(E, dict(s_black=1, s_click=1, s_will=1, s_tag=1, s_ring=.6, s_talk=.5, s_couch=1.3))
for ch in (0, 1):
    w = white(TOT)[:n]; g = .55 + .45 * np.sin(tt * .9 + ch) * np.sin(tt * .37 + 1); B.b[:, ch] += out_ * g * 1.35 * (filt(w, [130, 560], 'band') * .32 + filt(w, [700, 2600], 'band') * .11 * (.5 + .5 * np.sin(tt * .7 + 2 * ch)) + filt(w, [430, 560], 'band') * .16 * (.5 + .5 * np.sin(tt * 1.3 + ch)) ** 2)
    w = white(TOT)[:n]; B.b[:, ch] += in_ * g * (filt(filt(w, 260), 260) * .95 + filt(w, [560, 680], 'band') * .10 * (.5 + .5 * np.sin(tt * .8 + ch)) ** 3)
k_ = 0
while k_ * .5 < TOT - .1: i = int(k_ * .5 * SR); y = tick(1250 if k_ % 2 else 1650) * .075 * clk[i]; B.b[i:i + len(y)] += y[:, None]; k_ += 1
# ---- our tune is the knock itself: three short notes and one that hangs ----
def motif(t0, notes=(164.8, 164.8, 164.8, 130.8), g=.17, voice='pluck', step_=.16):
    for i, f in enumerate(notes): d = .16 if i < 3 else 1.0; M.add(reverb(pluck(f, .4 if i < 3 else 1.2, 1500) if voice == 'pluck' else mbox(f * 4, 1.2) if voice == 'box' else tuba(f / 2, d + .12), .9, .25, 5000, .25), t0 + step_ * i, g)
def low(t0, t1, notes=(82.4, 123.5, 164.8, 196), g=.17, cut=760, a=.3, r=.3, det=.007): M.add(pad(notes, t1 - t0, a, r, cut, det), t0, g)
def sneak(t0, t1, notes=(164.8, 0, 155.6, 164.8, 0, 196, 185, 0), step_=.20, g=.16):
    i = 0; t = t0
    while t < t1 - .12: f = notes[i % len(notes)]; (M.add(pluck(f, .4, 1500), t, g, .25 * (-1) ** i) if f else None); i += 1; t += step_
def no(t, g=1.0): X.add(buzz(), t, .15 * g); X.add(buzz(), t + .19, .13 * g); X.add(boom(.9, 60), t - .01, .44 * g)
# ---- every knock, exactly when the picture shows it ----
for i, k in enumerate(E.KNOCKS): X.add(fist_on_door(1.0, i % 5), k - .01, .36 if i < 6 else (.18 if i < 8 else .34), -.25 if i < 3 else 0)
# ---- shot by shot ----
a, b = shot('s_dark'); low(0, b, (82.4, 123.5, 196, 246.9), .20, 1100, .02, .3); [X.add(power_down(.6, 124 - 9 * i, i), E.OFF[i], .30 + .05 * i, (-.7, -.2, .3, .6)[i]) for i in range(4)]; X.add(boom(1.5, 44), E.OFF[3] + .06, .40)
a, b = shot('s_cut'); low(E.K0, b, (41.2, 82.4, 87.3, 123.5), .34, 520, .04, .3, .010); X.add(breath_in(.28, 1.0), E.K0 + .40, .18, .4)
a, b = shot('s_knob'); q = hook.at(11); X.add(whoosh(.3), a + .02, .10); no(q + .18); X.add(rub(.4, 200, 1500), a + .1, .12); X.add(chain(.25, 4, 5), a + 1.5, .06, .3); [X.add(heart(), a + .3 + .52 * i, .42) for i in range(4)]; low(a, b, (82.4, 87.3, 130.8), .18, 560, .2, .3, .012)
a, b = shot('s_run'); X.add(whoosh(.5, False), a - .02, .22); [(X.add(crunch(.16), k * np.pi / 13, .36, .2 * (-1) ** k), X.add(thump(80), k * np.pi / 13, .18)) for k in range(400) if a < k * np.pi / 13 < b - .04]; [X.add(breath_out(.34), a + .3 + .48 * i, .14) for i in range(5)]; i = 0; t = a
while t < b - .06: M.add(bass((82.4, 82.4, 98, 87.3)[(i // 4) % 4]), t, .26 * (1 if i % 2 == 0 else .55)); i += 1; t += .1205
a, b = shot('s_slip'); X.add(thump(56), a + .12, .56); X.add(clunk(150, .6), a + .12, .24); X.add(knock(200, .2), a + .12, .34); [X.add(breath_out(.26), a + .30 + .35 * i, .20) for i in range(3)]; X.add(chain(.22, 3, 7), a + .42, .16, .3); X.add(click(1700), a + .86, .42, .3); X.add(clunk(400, .25), a + .87, .15, .3)
a, b = shot('s_lucky'); X.add(jingle(.4, 5), a + .10, .16, .4); X.add(jingle(.3, 7), a + .55, .09, .4); X.add(creak(.4, 300, 260, 5), a + .1, .04, .4); [M.add(pluck(f, .7, 2400), a + .10 + .15 * i, .13, .3 * (-1) ** i) for i, f in enumerate((196, 246.9, 293.7, 392))]; M.add(pluck(155.6, 1.0, 1400), a + 1.75, .16); X.add(reverb(mbox(1318.5, 1.0), 1.2, .4, 7000, .5), a + 1.28, .05, .4)
a, b = shot('s_live'); low(a, b, (41.2, 82.4, 87.3, 92.5), .32, 480, .03, .1, .012); X.add(boom(1.2, 48), a + .04, .34)
a, b = shot('s_sure'); [M.add(pluck(f, .5, 1700), a + .02 + .14 * i, .17) for i, f in enumerate((164.8, 185, 196))]; M.add(tuba(82.4, .35), sure.t1 + .02, .16)
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 46), title.t0 - .04, .66); low(title.t0 - .02, title.t0 + 1.8, (41.2, 82.4, 123.5, 164.8, 196), .27, 900, .04, .6); motif(title.t0 + .02, g=.13, voice='box'); motif(title.t1 - .02, (155.6, 155.6, 155.6, 123.5), .11, 'box')
a, b = shot('s_peep'); X.add(knock(320, .12), a + .06, .22); low(a, b, (61.7, 82.4, 87.3), .20, 300, .3, .2, .010); X.add(pop(420), q1.at(3) - .10, .09, -.4); X.add(clunk(480, .2), q1.t0 + 1.20, .07, -.4); X.add(pop(560), q1.at(8) - .06, .22, .4); X.add(ice(1.2, 3000)[:int(.9 * SR)], q1.at(8) - .02, .10, .4); [X.add(knock(900, .05), q1.at(8) + .22 + .07 * i, .09) for i in range(8)]
a, b = shot('s_choice'); [(X.add(whoosh(.2), q - .06, .15, p), X.add(knock(190 + 40 * i, .2), q + .12, .44, p)) for i, (q, p) in enumerate(((q1.at(9) - .04, -.2), (q1.at(12) - .04, .2)))]; t0, t1 = q1.t1 + .02, a1.t0 - .02; [X.add(tick((1900, 1900, 2300)[i]), t0 + (t1 - t0) * i / 3, .30) for i in range(3)]; [X.add(heart(), t0 + .04 + i * .5, .36) for i in range(2)]; low(a, t1, (82.4, 87.3, 123.5, 174.6), .15, 640, .3, .1, .010); X.add(chain(.14, 6, 5), t1 + .36, .15, .2); X.add(ding(), t1 + .02, .11, .3); X.add(snap(), t1, .20, -.3)
a, b = shot('s_try'); X.add(pop(480), a + .24, .18, .3); sneak(a, b, (164.8, 0, 196, 0, 185, 0), .17, .13); X.add(whoosh(.24), a + .72, .16, -.4); X.add(crunch(.16), a + .86, .20, -.5)
a, b = shot('s_crowd'); X.add(pop(400), a + .10, .06); [M.add(pluck(f, .3, 1200), a + .06 + .11 * i, .055, .5 * (-1) ** i) for i, f in enumerate((196, 246.9, 220, 261.6, 246.9, 293.7, 261.6, 329.6, 293.7, 349.2, 329.6))]; X.add(brush(b - a, 4), a, .025, .3)
a, b = shot('s_dial'); [X.add(dtmf(x, y, .13), a + s_, .30) for x, y, s_ in ((852, 1477, .24), (697, 1209, .52), (697, 1209, .80))]; low(a, b, (98, 146.8, 196), .13, 900)
a, b = shot('s_addr'); [X.add(np.tanh(tone(440, .38) + tone(480, .38)) * adsr(.38, .02, .05), a + .55 + 1.0 * i, .035) for i in range(1)]; X.add(pop(360), nine.at(5) - .02, .20); low(a, b, (98, 146.8, 185, 246.9), .13, 820); [X.add(tick(2600), nine.at(5) + .06 + .055 * i, .055) for i in range(14)]
a, b = shot('s_map'); X.add(sweep(1500, 420, .16) * adsr(.16, .01, .05), a + .22, .07, -.3); X.add(thump(70), a + .40, .50, -.3); X.add(ding(1174.7), a + .42, .09, -.3); [X.add(beeper(.05, 1760), a + .75 + .5 * i, .035) for i in range(4)]; X.add(siren(1.5, 520, 980, .75), disp.at(2) - .1, .030, .5); low(a, b, (82.4, 123.5, 164.8), .14, 700)
a, b = shot('s_black'); [X.add(steps(1, .1, 800), a + .10 + .20 * i, .20, -.3 + .2 * i) for i in range(3)]; X.add(knock(210, .24), a + .73, .55, .4); X.add(thump(84), a + .73, .40, .4); X.add(rub(.4, 300, 2000), a + .78, .14, .4); X.add(jingle(.2, 8), a + .80, .07, .4)
a, b = shot('s_candle'); q = light.at(8); X.add(whoof(.5), a + .02, .16); X.add(whoof(1.0), a + .72, .56, .3); X.add(crackle(1.1, 90) * np.linspace(.2, 1, int(1.1 * SR)), a + .60, .22, .3); no(q + .12, .9); X.add(hiss(.7), q + .18, .16); low(a, q, (82.4, 87.3, 116.5), .20, 640, .4, .1, .012)
a, b = shot('s_drawer'); q, q2 = light.at(12), light.at(16); X.add(slide(.30), q - .06, .26); X.add(thump(82), q + .14, .42); [X.add(jingle(.16, i), q + .30 + .13 * i, .09, .3 * (-1) ** i) for i in range(4)]; X.add(rub(.8, 400, 3000), q + .28, .10); X.add(toy_squeak(), light.t1 + .02, .34, .1); sneak(a, q - .1, (164.8, 0, 155.6, 0), .20, .13); [M.add(pluck(f, .5, 1400), light.t1 - .02 + .2 * i, .15) for i, f in enumerate((155.6, 146.8))]
a, b = shot('s_click'); q = lamp_.at(5) + .10; [(X.add(click(2100), q + d, .50, .1), X.add(jingle(.08, 3), q + d, .05, .1)) for d in (0, .42)]; low(a, b, (82.4, 123.5, 155.6), .15, 560)
a, b = shot('s_will'); [M.add(reverb(mbox(f, 1.0), 1.1, .4, 8000, .5), a + .16 + .07 * i, .055, .5) for i, f in enumerate((659.3, 830.6, 987.8, 1318.5))]; X.add(purr(b - a), a, .20, -.2); low(a, b, (82.4, 123.5, 164.8), .13, 620)
for i in range(8): X.add(tick(2600), mid_.t0 - .34 + i * .040, .09)
a, b = shot('s_round'); X.add(boom(1.4, 44), a, .36); low(a, b, (41.2, 61.7, 82.4, 87.3), .32, 460, .1, .3, .010); [X.add(crunch(.13), a + .12 + .115 * i, .26, -.2 + .06 * i) for i in range(12)]; X.add(pop(340), a + .02, .14, -.3); X.add(pop(500), mid_.at(5), .20)
a, b = shot('s_tag'); X.add(jingle(.35, 9), a + .06, .20); X.add(jingle(.2, 4), a + .45, .10); X.add(boom(1.0, 52), mid_.at(11) - .04, .34); low(a, b, (82.4, 87.3, 123.5, 130.8), .24, 520, .1, .2, .012); X.add(purr(.4), a, .2)
a, b = shot('s_waffles'); [X.add(steps(1, .1, 1900), a + .2 + .16 * i, .05, -.5 + .1 * i) for i in range(7)]; X.add(knock(620, .1), a + .5, .10); X.add(meow(560, .60), cat_.t1 + .04, .62, 0); X.add(purr(.7), cat_.t1 + .2, .30); low(a, b, (61.7, 82.4, 87.3), .28, 440, .1, .2, .010); motif(cat_.t1 + .10, (155.6, 155.6, 155.6, 123.5), .13)
for i in range(8): X.add(tick(2600), ring.t0 - .34 + i * .040, .09)
a, b = shot('s_ring'); X.add(ringtone(2, .96), a + .10, .22, .3); X.add(boom(1.0, 50), a, .28); low(a, b, (82.4, 87.3), .15, 420)
a, b = shot('s_talk'); X.add(click(1500), a, .30); low(a, b, (61.7, 82.4, 123.5), .20, 420, .2, .2)
a, b = shot('s_search'); X.add(click(1300), a + .02, .40, .4); [X.add(steps(1, .1, 700), a + .22 + .42 * i, .24, .4 - .15 * i) for i in range(5)]; X.add(creak(.7, 150, 120, 9), a + .9, .10, -.4); low(a, b, (41.2, 82.4, 87.3, 116.5), .34, 420, .2, .1, .012); X.add(static(.12, 420), empty.at(7) - .16, .07)
a, b = shot('s_couch'); X.add(boom(2.0, 38), a + .04, .50); [X.add(heart(), couch.t1 + .10 + .52 * i, .46) for i in range(2)]; low(a, b - .3, (61.7, 65.4, 82.4), .26, 340, .1, .5, .012); M.add(pad((1318.5, 1396.9), b - a, .8, .5, 3800, .004), a, .018)
# morning
a, b = shot('s_lampon'); q = sun.at(3) - .06
for i in range(8): X.add(tick(2600), sun.t0 - .36 + i * .040, .09)
X.add(boom(1.2, 58), a, .22); low(a, q, (82.4, 123.5, 164.8, 246.9), .18, 900, .2, .1); [X.add(static(.05, 700), q + s_, .16, .2) for s_ in (0, .15)]; X.add(power_up(1.1), q + .24, .20); X.add(click(1700), q + .30, .5, .2); M.add(pad((82.4, 164.8, 246.9, 311.1, 415.3, 493.9), shot('s_wall')[1] - q, .06, .5, 2200), q + .30, .30); X.add(purr(b - q), q, .18, -.3)
a, b = shot('s_wall'); [M.add(reverb(mbox(f, 1.1), 1.1, .35, 7500, .4), a + .08 + .16 * i, .10, .6 * np.sin(i * 1.7)) for i, f in enumerate((659.3, 659.3, 659.3, 830.6, 987.8, 987.8, 987.8, 1244.5, 1318.5, 1318.5))]
a, b = shot('s_every'); [(X.add(click(2400), a + (b - a) / 3 * i, .5), X.add(slide(.09), a + (b - a) / 3 * i + .02, .16), M.add(tuba((82.4, 98, 82.4)[i], .30), a + (b - a) / 3 * i, .20), M.add(pluck((246.9, 293.7, 329.6)[i], .3, 2200), a + (b - a) / 3 * i + .28, .13)) for i in range(3)]
a, b = shot('s_not'); X.add(boom(1.4, 46), a + .04, .44); X.add(whoosh(.24), a, .14); [M.add(tuba(f, d_), sun.at(18) + s_, .17) for f, s_, d_ in ((77.8, .02, .24), (73.4, .30, .24), (69.3, .58, .55))]
a, b = shot('s_rewind'); src = np.concatenate([vox['call'], vox['light'], vox['mid']]); r_ = rewind(src, b - a - .02, 2.9); X.add(r_, a, .085); X.add(sweep(300, 1500, .25) * adsr(.25, .02, .05), a - .02, .05); X.add(filt(white(b - a), [1200, 6000], 'band') * adsr(b - a, .05, .05) * (.5 + .5 * np.sin(2 * np.pi * 9 * T(b - a))), a, .045); X.add(click(900), b - .04, .5)
a, b = shot('s_end'); M.add(pad((82.4, 164.8, 246.9, 311.1, 415.3, 493.9), b - a, .2, .6, 2000), a, .24); X.add(whoosh(.8), a + .1, .10); p14, p16 = end.at(5) + .05, end.at(5) + .62; [(X.add(snowslide(.45), p, .24, q), X.add(thump(92), p + .34, .26, q)) for p, q in ((p14, -.5), (p16, .4))]; [X.add(crunch(.11), a + .5 + .15 * i, .13, -.4 + .05 * i) for i in range(11)]; [X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + s_, .040, p) for i, (f, s_, p) in enumerate(((3300, .3, .6), (2700, 1.9, -.5)))]; motif(end.t1 + .10, (164.8, 164.8, 164.8, 207.7), .17); X.add(siren(.5, 620, 1100, .5), a + .2, .018, -.6); M.add(tuba(82.4, .4), end.t1 + .58, .16)
clear_words(E, V, M, X, B); mixdown(E, 'ep09', V, M, X, B)
