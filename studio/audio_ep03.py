from sound import *
import ep03 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, call, title, q1, a1, back, mid, q2, a2, four, news, sun, look, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR
# ---- bed: wind in the pines and crickets. The crickets stop at 4:30, when it is standing right there ----
crk = by_shot(E, dict(s_stare=.7, s_face=.35, s_still=.6, s_watch=.7, s_alone=1.0, s_phone=.35, s_legs=.7, s_choice1=.35, s_big=.7, s_step=.8, s_paw=.8, s_above=.55, s_past=.35, s_slip=.45, s_choice2=.25, s_dark=.0)); wnd = by_shot(E, dict(s_stare=.8, s_face=.5, s_still=.8, s_watch=.7, s_alone=1.0, s_map=.1, s_phone=.5, s_title=.5, s_legs=.7, s_choice1=.4, s_big=.7, s_step=.7, s_paw=.8, s_above=1.0, s_past=.7, s_slip=.7, s_choice2=.4, s_bend=.3, s_dark=.25, s_backs=.35, s_relief=.12, s_rise=.5, s_gold=.4, s_shadow=.55, s_eye=.2, s_end=.5), .5)
B.b += crickets(TOT)[:n] * crk[:, None] * .16
for ch in (0, 1):
    w = white(TOT)[:n]; g = .6 + .4 * np.sin(tt * .8 + ch) * np.sin(tt * .31 + 1); B.b[:, ch] += wnd * g * (filt(w, [120, 520], 'band') * .30 + filt(w, [700, 2400], 'band') * .10 * (.5 + .5 * np.sin(tt * .6 + 2 * ch)))
# ---- effects, shot by shot ----
X.add(boom(1.6, 48), .0, .46); X.add(growl(2.1, 30, 36, .10), .05, .20); X.add(tone(2200, .3, (1, .3)) * decay(.3, .08), .02, .02)
a, b = st['s_face']; X.add(whoosh(.24), a - .20, .11); M.add(pad((65.4, 98, 138.6), b - a + .2, .1, .1, 700, .01), a, .24)
a, b = st['s_still']; X.add(whoosh(.35), hook.at(8) - .36, .10); X.add(boom(1.5, 46), hook.at(8) - .04, .62); X.add(snap(), a + .42, .26, .75); [X.add(heart(), a + .16 + i * .62, .40) for i in range(2)]
a, b = st['s_watch']; X.add(whoosh(.24, False), a - .02, .10); [X.add(tone(2093, .07) * adsr(.07, .003, .02), a + .30 + i * .13, .035) for i in (0, 1)]; M.add(reverb(flute(261.6, 1.6), 2, .6, 4000, .5), a + .1, .055)
a, b = st['s_alone']; X.add(reverb(owl(), 2.0, .6, 3000, .6), a + .15, .10, -.5); M.add(reverb(flute(311.1, 1.5), 2, .6, 4000, .5), a + .2, .05); X.add(creak(.7, 90, 70, 4), a + .7, .06, -.8)
a, b = st['s_map']; X.add(filt(white(.35), [1200, 6000], 'band') * adsr(.35, .05, .2), a, .10); [X.add(pop(380 + 40 * i), a + .16 + i * .15, .09) for i in range(5)]; X.add(pop(300), call.at(12) - .08, .24); X.add(drum(92, .4), call.at(12) - .06, .22)
a, b = st['s_phone']; k = call.at(17) - .05; X.add(click(900), a + .05, .16); X.add(buzz(), k, .075); X.add(buzz(), k + .20, .075)
X.add(whoosh(.3), title.t0 - .24, .13); X.add(boom(1.9, 46), title.t0 - .04, .70); M.add(pad((32.7, 65.4, 98, 130.8, 155.6), 1.9, .05, .7, 700), title.t0 - .02, .24); [X.add(pluck(1568 * m, .5, 5000), title.t0 + .0 + .2 * i, .05, (-.7, .7)[i]) for i, m in enumerate((1, 1.06))]
a, b = st['s_legs']; t0 = q1.at(5) + .05; X.add(filt(np.sign(np.sin(2 * np.pi * 26 * T(t0 - a))) * .3 + white(t0 - a) * .2, [120, 1200], 'band') * adsr(t0 - a, .1, .1), a, .06); t = t0
while t < b - .05: X.add(crunch(.10), t, .26); X.add(thump(80), t, .12); t += np.pi / 17
def cards(t0, d, t_tm, t_an):
    for i in (0, 1): X.add(whoosh(.24), t0 + d * i - .02, .13, (-.5, .5)[i]); X.add(pop((430, 520)[i]), t0 + d * i + .14, .20, (-.4, .4)[i])
    for i in range(3): X.add(tick((1900, 1900, 2300)[i]), t_tm + (t_an - t_tm) * i / 3, .30)
    [X.add(heart(), t_tm + .1 + i * .62, .34) for i in range(2)]; X.add(ding(), t_an, .10, .35); X.add(pop(600), t_an, .2, .35); X.add(buzz(), t_an + .03, .05, -.4)
cards(q1.at(7) - .06, q1.at(9) - q1.at(7), q1.t1 + .02, a1.t0); cards(q2.at(7) - .06, max(.3, q2.at(11) - q2.at(7)), q2.t1 + .02, a2.t0)
a, b = st['s_chase']; fz = a1.at(8) + .32; X.add(whoosh(.25), a - .18, .13); t = a
while t < fz - .04: X.add(thump(66), t, .26, -.3); X.add(crunch(.08), t + .05, .15, .3); t += .121
X.add(growl(fz - a, 40, 58, .8), a, .26, -.4); M.add(pad((130.8, 138.6, 196), fz - a, .1, .02, 1600, .01), a, .14); X.add(buzz(), fz, .11); X.add(boom(.8, 62), fz, .42)
X.add(whoosh(.30), a1.at(10) - .10, .18); X.add(whoosh(.34), a1.at(12) - .10, .22); X.add(filt(white(.16), [300, 2500], 'band') * decay(.16, .05), a1.at(12) + .20, .22); [M.add(pluck(f, .8, 2600), a1.at(15) + i * .09, .12) for i, f in enumerate((261.6, 311.1, 392, 523.3))]; X.add(reverb(creak(1.0, 75, 95, 6), 1.4, .4, 2000, .5), a1.at(14) + .1, .075, .8)
X.add(crunch(.24), back.at(1), .24); X.add(crunch(.2), back.at(2), .2); X.add(crunch(.26), back.at(7) + .24, .34); X.add(thump(85), back.at(7) + .24, .22); X.add(snap(), back.at(7) + .62, .16, .85)
X.add(thump(52), back.at(10) + .08, .52); X.add(crunch(.16), back.at(10) + .08, .20); X.add(growl(.9, 28, 30, .1), back.at(9), .16)
a, b = st['s_above']; X.add(reverb(sum(tone(130.8 * m, 2.2) * decay(2.2, q) * g for m, g, q in ((1, 1, .9), (2.02, .5, .6), (2.76, .35, .4), (5.4, .15, .2))), 2, .6, 4000, .4), mid.t0 - .05, .13); M.add(pad((32.7, 65.4, 69.3, 98), b - a + 2.4, .5, .5, 480, .008), a, .30); X.add(reverb(owl(330), 2.2, .7, 2400, .7), a + .9, .07, .4)
a, b = st['s_past']; M.add(reverb(flute(622.3, 1.3), 2, .7, 5000, .7), a + .1, .035); M.add(reverb(flute(587.3, 1.5), 2, .7, 5000, .7), a + .9, .04); X.add(snap(), a + 1.55, .20, -.8); [X.add(heart(), a + .3 + i * .8, .40) for i in range(3)]
ts = q2.at(3) - .02; X.add(click(1100), ts, .35, .4); X.add(sweep(900, 260, .4) * adsr(.4, .02, .1), ts, .045, .4); [X.add(filt(white(.10), [500, 4200], 'band') * decay(.10, .02) + tone(640 - 60 * i, .10) * decay(.10, .02) * .5, ts + .42 + q, .34 * .6 ** i, .5) for i, q in enumerate((0, .17, .30))]
X.add(filt(white(1.1), [200, 1400], 'band') * (.5 + .5 * np.sin(2 * np.pi * 9 * T(1.1))) * adsr(1.1, .1, .5), ts + .55, .11, .5); M.add(pad((466.2, 493.9, 523.3, 739.99), .75, .08, .3, 2600, .012), ts + .28, .20); X.add(boom(1.0, 44), ts + .30, .40)
a, b = st['s_bend']; X.add(whoosh(.3), a - .2, .13); M.add(pad((130.8, 155.6, 233.1), b - a, .4, .3, 900), a, .14); X.add(sweep(520, 300, .5) * adsr(.5, .05, .2), a2.at(4), .06); X.add(pop(300), a2.at(12), .28); X.add(whoosh(.2), a2.at(12) - .12, .14); X.add(ding(880), a2.at(16), .09); X.add(boom(.8, 58), a2.at(16), .34)
a, b = st['s_dark']; g0 = four.words[2][2] - .06; X.add(growl(1.15, 32, 54, 1.0, 8), g0, .60); X.add(boom(1.4, 42), g0, .40)
a, b = st['s_backs']; X.add(hiss(.7), a + .1, .10); X.add(growl(1.1, 52, 38, .3, 5), a + .8, .20); t = four.at(8)
while t < b - .1: X.add(crunch(.10), t, .17); X.add(thump(58), t, .16); t += .2
M.add(pad((69.3, 98, 103.8, 146.8), b - a + .1, .5, .3, 620, .01), a, .26)
a, b = st['s_relief']; M.add(pad((130.8, 164.8, 196, 246.9), b - a - .8, .1, .5, 1300), a, .16); M.add(reverb(flute(329.6, 1.0), 1.6, .5, 4000, .5), a + .05, .05); X.add(reverb(creak(1.3, 60, 84, 12), 1.6, .5, 1600, .6), a + .95, .11, .6); X.add(filt(white(1.1), [180, 900], 'band') * adsr(1.1, .5, .5), news.t1 - .05, .10, .5)   # it breathes
a, b = st['s_rise'][0], sun.t1 + .06; M.add(pad((65.4, 130.8, 196, 261.6, 329.6, 392), b - a, .06, .10, 2300), a, .42); X.add(boom(1.3, 58), a, .30); [M.add(pluck(f, 1.2, 4200), a + .1 + i * .11, .10, .5 * np.sin(i)) for i, f in enumerate((261.6, 329.6, 392, 523.3, 659.3, 784))]
[X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + s_, .045, p) for i, (f, s_, p) in enumerate(((3300, .3, -.6), (2700, .95, .5), (3900, 1.5, .7), (3100, 2.3, -.4), (2800, 3.1, .3), (3600, 3.7, -.7), (3000, 4.3, .6))) if a + s_ < b - .3]
s0 = sun.t1 + .06; e1 = st['s_shadow'][1]; X.add(boom(2.4, 38), s0, .66); X.add(sweep(300, 40, .5) * adsr(.5, .01, .2), s0, .10); M.add(pad((34.6, 65.4, 69.3, 98), e1 - s0 + .1, .1, .1, 420, .01), s0, .40); M.add(pad((587.3, 622.3, 659.3, 932.3), e1 - s0, e1 - s0 - .1, .04, 2600, .008), s0, .22); X.add(reverb(creak(1.4, 66, 100, 14), 1.6, .5, 1500, .6), s0 + .2, .10, -.5)
a, b = st['s_eye']; X.add(whoosh(.22), a - .16, .14); X.add(boom(1.6, 40), a, .46); [X.add(heart(), a + .15 + i * .72, .46) for i in range(3)]; M.add(pad((1174.7, 1244.5), b - a, .5, .1, 4000, .004), a, .055); M.add(pad((49, 51.9, 73.4), b - a + .1, .2, .1, 380, .008), a, .32)
a, b = st['s_end']; M.add(reverse_swell(vox['end'], .8, .3), end.t0 - .8, .42); X.add(boom(1.2, 44), end.at(0) - .03, .46); d = TOT - .10 - end.t1; X.add(filt(white(d), [160, 1100], 'band') * adsr(d, .35, .25), end.t1 - .02, .13, .3); X.add(sweep(130, 30, d) * adsr(d, .1, .05), end.t1, .26); M.add(pad((587.3, 622.3, 880, 932.3), TOT - a - .1, 1.0, .02, 2600, .006), a, .13); X.add(click(700), TOT - .10, .35)
# ---- drums under the two problems, C minor ----
def pulse(t0, t1, notes, g=.30, step_=.25):
    i = 0; t = t0
    while t < t1 - .05:
        if i % 8 in (0, 3, 6): X.add(drum((70, 0, 0, 82, 0, 0, 76)[i % 8 if i % 8 < 7 else 0] or 70, .4), t, .17)
        M.add(bass(notes[(i // 8) % len(notes)] * (2 if i % 8 in (3, 6) else 1)), t, g * (1 if i % 2 == 0 else .55)); M.add(filt(white(.04), 8000, 'high') * decay(.04, .010), t, .035 * (i % 2), .4 * (-1) ** (i // 2)); i += 1; t += step_
pulse(q1.t0 - .05, a1.at(2) - .1, (65.4, 65.4, 51.9, 49.0)); pulse(back.t0, mid.t0 - .4, (65.4, 58.3, 51.9, 49.0), .26); pulse(q2.at(7) - .06, a2.t0 + .1, (65.4, 69.3, 65.4, 49.0))
for q in (q1.t0 - .05, mid.t0 - .35, q2.t0 - .35, four.t0 - .35, sun.t0 - .38):
    for i in range(9): X.add(tick(2600), q + i * .042, .10)
mixdown(E, 'ep03', V, M, X, B)
