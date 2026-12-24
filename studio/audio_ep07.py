from sound_more import *
import ep07 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)
hook, gasp, title, ten, coat_, turn, kick, und, out, warm, sun, sign, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V); tt = np.arange(n) / SR
# ---- beds: wind over the lake, water at the edge, the stove; almost nothing under water ----
wnd = by_shot(E, dict(s_crack=1.0, s_plunge=.25, s_notyet=.9, s_gasp=.7, s_minute=.5, s_title=1.3, s_ten=.8, s_limbs=.25, s_zip=.22, s_xray=.2, s_turn=1.1, s_thick=.9, s_kick=.9, s_edge=.9, s_sink=0, s_quiet=0, s_swim=0, s_belly=.9, s_stand=1.1, s_roll=1.2, s_hut=.22, s_chest=.14, s_wait=.55, s_wrong=.5, s_sign=.5, s_memory=0, s_end=.45))
lap = by_shot(E, dict(s_notyet=1.0, s_gasp=1.0, s_minute=.8, s_ten=.9, s_limbs=.6, s_zip=.6, s_xray=.6, s_turn=.6, s_thick=.9, s_kick=1.0, s_edge=.8))
low = by_shot(E, dict(s_plunge=.8, s_limbs=.5, s_zip=.45, s_xray=.45, s_sink=1.0, s_quiet=.75, s_swim=1.0, s_memory=.7)); fire = by_shot(E, dict(s_hut=1.0, s_chest=.9))
for ch in (0, 1):
    w = white(TOT)[:n]; g = .6 + .4 * np.sin(tt * .8 + ch) * np.sin(tt * .31 + 1); B.b[:, ch] += wnd * g * (filt(w, [120, 520], 'band') * .32 + filt(w, [800, 2600], 'band') * .10 * (.5 + .5 * np.sin(tt * .7 + 2 * ch)))
    w = white(TOT)[:n]; B.b[:, ch] += lap * filt(w, [260, 1100], 'band') * .16 * np.clip(np.sin(tt * 2 * np.pi * .9 + ch * .7), 0, 1) ** 2
    B.b[:, ch] += low * (filt(filt(w, 170), 170) * .85 + .035 * np.sin(2 * np.pi * 52 * tt) * (1 + .4 * np.sin(tt * 1.7)))
B.b += (fire * (crackle(TOT, 26)[:n] + .35 * filt(white(TOT)[:n], [90, 420], 'band')) * .22)[:, None]
# ---- our tune: eight notes on glass, E minor. After the crossing it runs backwards ----
TUNE = (659.3, 784.0, 987.8, 740.0, 880.0, 587.3, 740.0, 493.9)
def tune(k=8, step_=.25, d=1.5):
    x = np.zeros((int((k * step_ + d + .5) * SR), 2))
    for i, f in enumerate(TUNE[:k]): y = reverb(glass(f, d), .4, .3, 7000, .35); p = .4 * (-1) ** i; j = int(i * step_ * SR); m = min(len(y), len(x) - j); x[j:j + m] += y[:m] * np.array([1 - p, 1 + p])
    return x
def play(t0, k=8, step_=.25, g=.10): M.add(tune(k, step_), t0, g)
def back(t1, k=8, step_=.25, g=.10): x = tune(k, step_)[::-1]; M.add(x, t1 - len(x) / SR, g)       # ends at t1
def shot(name): return st[name]
def no(t, g=1.0): X.add(buzz(), t, .15 * g); X.add(buzz(), t + .19, .13 * g); X.add(boom(.9, 60), t - .01, .48 * g)
def gasps(t0, t1, w, g):      # one gasp every time his chest jumps in the picture
    for i in range(200):
        t = (np.pi / 2 + 2 * np.pi * i) / w
        if t0 < t < t1 and not gasp.at(6) - .06 < t < gasp.at(6) + .66: X.add(breath_in(.26, 1.0), t - .20, g, .1)     # quiet under "shock"
# ---- shot by shot ----
a, b = shot('s_crack'); X.add(crackle_ice(.7, 3, 1.0), .0, .46); X.add(boom(1.0, 60), .0, .34); X.add(groan_ice(1.1, 170, 80, 2), .12, .20); [X.add(crackle_ice(.22, 10 + i, .5), .20 + .11 * i, .22, .5 * (-1) ** i) for i in range(3)]; X.add(crackle_ice(.6, 6, 1.4), E.TB, .62); X.add(boom(1.7, 46), E.TB, .42); X.add(splashing(.8, .7, 4), E.TB + .10, .26); X.add(jingle(.3, 4), E.TB + .04, .06, -.6); M.add(pad((41.2, 82.4, 87.3, 123.5), b, .05, .2, 520, .008), .0, .30)
a, b = shot('s_plunge'); X.add(splashing(1.25, 1.25, 7), a - .02, .62); X.add(boom(1.8, 40), a, .44); X.add(under(splashing(1.3, 1.2, 9), 700), a + .20, .40); X.add(bubbling(b - a - .3, 34, 180, 620, 5), a + .3, .24); M.add(pad((41.2, 61.7, 82.4, 87.3), b - a, .3, .2, 420, .010), a, .34)
a, b = shot('s_notyet'); X.add(splashing(.7, .5, 11), a - .02, .34); X.add(breath_in(.36, 1.0), a + .05, .62); no(hook.at(10) - .02); X.add(rub(.35), hook.at(9), .16); M.add(pad((82.4, 123.5, 130.8), b - a, .2, .3, 700, .010), a, .20); X.add(breath_out(.6), hook.at(13) + .28, .30, .1); play(hook.at(13) - .02, 2, .27, .10)
a, b = shot('s_gasp'); gasps(a, b - .1, 11.5, .58); cs = gasp.at(5); X.add(ice(2.0, 3200)[:int(1.9 * SR)], gasp.at(6) + .34, .22); X.add(whoosh(.5, False), cs - .10, .14); X.add(boom(1.4, 48), cs - .04, .34); [X.add(heart(), a + .2 + i * .40, .42) for i in range(int((b - a - .2) / .40))]; M.add(pad((82.4, 87.3, 123.5, 174.6), b - a, .2, .3, 760, .012), a, .20); X.add(np.tanh(filt(white(.9), [1800, 5200], 'band') * (np.sin(2 * np.pi * 11 * T(.9)) > .2)) * adsr(.9, .1, .3), cs + .5, .05)
a, b = shot('s_minute'); t0 = gasp.at(8) - .10; X.add(pop(420), a + .02, .20); X.add(click(2400), a + .05, .30); i = 0
while t0 + i * .25 < b - .1: X.add(tick(1700 if i % 2 else 2150), t0 + i * .25, .11); i += 1
X.add(breath_in(gasp.at(16) - gasp.at(14) - .12), gasp.at(14) + .06, .60, -.1); X.add(breath_out(1.25), gasp.at(16) + .02, .66, .1); M.add(pad((82.4, 123.5, 196, 246.9), gasp.at(16) - gasp.at(14), .6, .2, 1100), gasp.at(14) - .06, .17); M.add(pad((98, 146.8, 196, 293.7), b - gasp.at(16) + .4, .2, .7, 1300), gasp.at(16) - .06, .19); [M.add(glass(f, 1.2), gasp.at(q) + .02, .055) for f, q in ((784, 14), (587.3, 16))]
X.add(whoosh(.3), title.t0 - .26, .14); X.add(boom(1.9, 44), title.t0 - .04, .70); M.add(pad((41.2, 82.4, 123.5, 164.8, 196), 1.95, .04, .7, 900), title.t0 - .02, .27); play(title.t0 + .02, 8, .165, .13); X.add(groan_ice(1.6, 130, 58, 5), title.t0 + .25, .20)
# the countdown: ticks that come closer together
def ticking(t0, t1, p0, p1, g, muff=False):
    t = t0; i = 0
    while t < t1: y = tick(2300 if i % 2 == 0 else 1750); X.add(under(y, 700) * 1.6 if muff else y, t, g, .15 * (-1) ** i); t += E.lerp(p0, p1, (t - t0) / (t1 - t0)); i += 1
def pulse(t0, t1, notes, step_=.25, g=.26):
    i = 0; t = t0
    while t < t1 - .06: M.add(bass(notes[(i // 8) % len(notes)] * (2 if i % 8 in (3, 6) else 1)), t, g * (1 if i % 2 == 0 else .55)); X.add(drum((70, 0, 0, 82, 0, 0, 76)[i % 8] or 70, .4), t, .15) if i % 8 in (0, 3, 6) else None; i += 1; t += step_
ticking(ten.at(1), st['s_edge'][1] - .5, .42, .17, .115)
a, b = shot('s_ten'); X.add(pop(330), a + .06, .28); X.add(clunk(210, .7), a + .08, .12); X.add(ding(987.8), a + .10, .08); pulse(ten.at(1), st['s_limbs'][1] - .5, (41.2, 41.2, 43.7, 49), .25, .30)
a, b = shot('s_limbs'); [(X.add(crackle(.75, 170) * adsr(.75, .08, .3), ten.at(i) - .03, .30, p), X.add(ice(1.3, f)[:int(1.2 * SR)], ten.at(i) - .02, .10, p)) for i, p, f in ((7, -.4, 2900), (9, .4, 2300))]; X.add(sweep(420, 70, .55) * adsr(.55, .02, .3), ten.at(11), .13); M.add(pad((82.4, 87.3, 123.5), b - a, .2, .2, 640, .012), a, .20)
a, b = shot('s_zip'); q = coat_.at(1) - .03; X.add(zipper(max(.16, q - a - .12), False), a + .06, .34, .2); no(q); M.add(pad((82.4, 123.5, 146.8), b - a, .2, .1, 760), a, .15); [X.add(blip(480 + 60 * i), a + .3 + .33 * i, .13, .3) for i in range(4)]
a, b = shot('s_xray'); [X.add(blip(520 + 46 * i, .06), a + .10 + .036 * i, .17, .6 * np.sin(i * 2.1)) for i in range(20)]; M.add(pad((98, 146.8, 196, 246.9), b - a, .1, .2, 1500), a, .19); [M.add(pluck(f, .8, 4200), coat_.at(10) + .10 * i, .11, .5 * np.sin(i)) for i, f in enumerate((392, 493.9, 587.3, 784, 987.8, 1174.7))]; X.add(blip(300, .14), a + 1.22, .26, .6); X.add(blip(360, .12), a + 1.40, .20, .6)
a, b = shot('s_turn'); X.add(whoosh(.45), turn.at(1) - .12, .26); X.add(splashing(.6, .35, 15), turn.at(1) - .05, .26); X.add(pop(470), turn.at(1) + .02, .22); X.add(groan_ice(.9, 190, 110, 8), a, .14)
a, b = shot('s_thick'); X.add(crackle_ice(.4, 21, .3), a + .28, .26, .7); X.add(buzz(), a + .34, .10, .6); X.add(thump(70), turn.at(4) - .06, .62, -.5); X.add(clunk(150, .4), turn.at(4) - .06, .10, -.5); X.add(ding(1174.7), turn.at(4) + .02, .085, -.4); pulse(a, b, (41.2, 49), .25, .26); [X.add(blip(420 + 90 * (i % 3)), a + .5 + .42 * i, .10) for i in range(5)]
a, b = shot('s_kick'); q = kick.at(1); X.add(thump(82), q, .70, -.3); X.add(crunch(.2), q, .34, -.3); t = kick.at(2) - .03; i = 0
while t < b - .05: X.add(splashing(.30, .40, 30 + i % 6), t, .34, .5); X.add(drum(74 + 6 * (i % 2), .3), t, .18); t += np.pi / 15; i += 1
M.add(pad((82.4, 123.5, 164.8, 196), b - a, .6, .1, 1300), a, .18); X.add(sweep(170, 420, b - a) * adsr(b - a, .5, .1), a, .035)
a, b = shot('s_edge'); q = kick.at(10) - .04; [X.add(crackle_ice(.20, 40 + i, .3), a + .22 + (.52 - .03 * i) * i ** .7 * .33, .20 + .03 * i, .6 * (-1) ** i) for i in range(5)]; X.add(creak(.8, 120, 300, 9), a + .1, .15); X.add(crackle_ice(.7, 50, 1.5), q, .58); X.add(boom(1.6, 44), q, .46); X.add(splashing(1.0, 1.0, 51), q + .10, .42); X.add(breath_in(.24, 1.0), q - .16, .40)
a, b = shot('s_sink'); X.add(under(splashing(1.2, 1.3, 52), 620), a - .02, .60); X.add(bubbling(b - a, 40, 150, 560, 12), a, .30); X.add(boom(2.0, 38), a, .50); X.add(under(whoosh(b - a + .2, False), 900), a, .40); M.add(pad((41.2, 43.7, 61.7), b - a + .4, .1, .6, 300, .010), a, .34); X.add(sweep(260, 62, b - a) * adsr(b - a, .1, .5), a, .10)
a, b = shot('s_quiet'); [X.add(heart(), a + .25 + 1.02 * i, .50 - .05 * i) for i in range(3)]; [X.add(blip(f, .12), a + q, g, p) for f, q, g, p in ((230, .55, .13, -.2), (300, 1.05, .10, .1), (210, 1.62, .13, -.1), (340, 2.15, .10, .5), (260, 2.55, .12, 0))]; M.add(under(tune(3, .62, 1.8), 1500), a + .55, .16); M.add(pad((61.7, 82.4, 123.5), b - a, .9, .6, 260), a, .20); M.add(pad((329.6, 493.9, 659.3), b - und.at(9) + .2, .5, .3, 900), und.at(9), .070)
a, b = shot('s_swim'); X.add(under(rub(b - a, 150, 900), 900) * np.linspace(.3, 1.4, int((b - a) * SR)), a, .40); [X.add(under(splashing(.35, .5, 60 + i), 800), a + .10 + np.pi / 8 * i, .26, .3 * (-1) ** i) for i in range(int((b - a) / (np.pi / 8)))]; M.add(pad((82.4, 123.5, 164.8, 246.9, 329.6), b - a, .9, .02, 1500), a, .30); X.add(filt(white(.9), [900, 6000], 'band') * np.linspace(0, 1, int(.9 * SR)) ** 3, b - .9, .16); [X.add(heart(), a + .1 + .44 * i, .42) for i in range(3)]; X.add(sweep(200, 620, b - a) * adsr(b - a, .6, .02), a, .05)
a, b = shot('s_belly'); X.add(splashing(1.0, 1.0, 70), a - .03, .60); X.add(breath_in(.52, 1.0), a + .02, .74); X.add(rub(b - a), a + .12, .38, .2); X.add(boom(1.1, 56), a, .34); X.add(ding(1318.5), out.at(5), .09); back(b + .25, 8, .17, .11)
a, b = shot('s_stand'); q = out.at(10) - .10; X.add(creak(.7, 150, 240, 3), out.at(7) - .1, .16); X.add(crackle_ice(.4, 71, .4), out.at(8), .26); no(q); [X.add(drip(1000 + 130 * i), a + .2 + .33 * i, .16, .4 * (-1) ** i) for i in range(3)]; M.add(pad((82.4, 87.3, 130.8), b - a, .2, .2, 700, .010), a, .19)
a, b = shot('s_roll'); s1 = out.at(16) - .06; t0 = out.at(11) - .06
for i in range(1, 7):      # a thump for every half turn, exactly when the picture shows it
    v = 1 - (1 - i / 6) ** (1 / 1.5); t = t0 + v * (s1 + .10 - t0); X.add(thump(64 + 5 * (i % 2)), t - .02, .62, .5 * (i / 6 - .5)); X.add(crunch(.13), t - .02, .22); X.add(rub(.22, 400, 3200), t - .12, .13)
[X.add(crackle_ice(.24, 80 + i, .3), t0 + .02 + .27 * i, .30 - .035 * i, -.6 + .15 * i) for i in range(5)]; X.add(ice(2.0, 2100)[:int(1.6 * SR)], s1 + .02, .16, -.4); X.add(breath_out(.75), s1 + .20, .40); M.add(pad((98, 146.8, 196), b - s1 + .3, .3, .4, 1000), s1, .15); back(b + .3, 4, .22, .08)
a, b = shot('s_hut'); X.add(thump(72), a + .02, .52, .5); X.add(clunk(130, .5), a + .02, .16, .5); X.add(np.tanh(filt(white(1.0), [1800, 5200], 'band') * (np.sin(2 * np.pi * 11 * T(1.0)) > .2)) * adsr(1.0, .1, .3), a + .25, .055); f0 = warm.at(6) - .06; X.add(whoosh(.36), f0 - .04, .28, -.2); X.add(rub(.16, 300, 2600) * 1.6, f0 + .32, .34, -.4); X.add(whoosh(.30), warm.at(7) - .22, .12); X.add(thump(58), warm.at(7) + .34, .44); X.add(rub(.35, 200, 1200), warm.at(7) + .34, .24); [X.add(drip(900 + 170 * (i % 4)), f0 + .55 + .29 * i, .15, -.5) for i in range(8)]; M.add(pad((98, 146.8, 196, 246.9), b - a + .3, .8, .3, 1000), a, .14); back(warm.at(9) + .2, 6, .26, .075)
a, b = shot('s_chest'); q = warm.at(12) - .10; X.add(thump(66), q + .10, .46); X.add(rub(.18, 300, 1500), q + .08, .24); X.add(ding(1174.7), q + .26, .10); M.add(pad((98, 146.8, 246.9, 293.7, 392), b - q, .3, .4, 1700), q, .20); X.add(buzz(), warm.at(14), .11); X.add(buzz(), warm.at(14) + .19, .09); [X.add(drip(1000 + 150 * (i % 3)), a + .4 + .55 * i, .11, -.6) for i in range(4)]
a, b = shot('s_wait'); q = sun.at(1); M.add(pad((82.4, 164.8, 246.9, 329.6, 392, 493.9), b - q + .3, .5, .6, 2300), q - .1, .34); X.add(boom(1.3, 58), sun.t0, .30); [X.add(reverb(bird(f, i), .8, .2, 8000, .3), a + s_, .042, p) for i, (f, s_, p) in enumerate(((3300, .5, .6), (2700, 1.1, -.5), (3900, 1.9, -.7), (3100, 2.5, .4)))]; [M.add(pluck(f, 1.2, 4200), sun.at(5) + .09 * i, .10, .5 * np.sin(i)) for i, f in enumerate((329.6, 392, 493.9, 659.3, 784, 987.8))]
a, b = shot('s_wrong'); q = sun.at(11) - .10; X.add(reverse_swell(boom(1.0, 60), .7, .3)[:, 0], q - .75, .16); X.add(boom(1.8, 42), q + .10, .52); M.add(pad((82.4, 87.3, 123.5, 174.6), b - q, .1, .5, 760, .012), q, .30); back(b + .35, 8, .21, .115); [X.add(reverb(bird(f, i + 5), .8, .2, 8000, .3)[::-1], a + s_, .040, p) for i, (f, s_, p) in enumerate(((3300, .3, .6), (2900, 1.4, -.5)))]
a, b = shot('s_sign'); q = sign.at(6) - .05; X.add(creak(.8, 140, 200, 12), a + .1, .14, .3); X.add(creak(.5, 210, 320, 14), q - .3, .14); X.add(pop(300), q, .22); X.add(boom(1.2, 48), q, .40); M.add(pad((82.4, 123.5, 130.8, 196), b - a, .2, .3, 760, .010), a, .20); back(q + .9, 4, .22, .10)
a, b = shot('s_memory'); X.add(whoosh(.34), a - .02, .20); X.add(bubbling(b - a - .2, 26, 190, 520, 21), a + .2, .20); q = sign.at(13) - .04; [X.add(sweep(760 - 90 * i, 190, .38) * adsr(.38, .01, .2), q + .07 * i, .13, (-.5, .5)[i]) for i in (0, 1)]; [X.add(heart(), a + .35 + .85 * i, .36) for i in range(4)]; M.add(pad((61.7, 82.4, 87.3, 123.5), b - a + .3, .3, .4, 420, .010), a, .30); X.add(boom(1.4, 44), sign.at(16), .40); M.add(under(tune(4, .30)[::-1], 1600), a + .4, .13)
a, b = shot('s_end'); r0, r1 = end.at(1) - .05, end.at(9) + .05; M.add(pad((41.2, 82.4, 123.5, 130.8), b - a, .3, .5, 620, .010), a, .30); X.add(filt(white(r1 - r0), [140, 900], 'band') * np.sin(np.pi * T(r1 - r0) / (r1 - r0)) ** 1.5, r0, .30); X.add(groan_ice(r1 - r0, 70, 150, 15), r0, .20); back(r1 + .1, 8, .20, .10); X.add(boom(1.7, 40), r1 - .10, .46); play(r1 + .06, 6, .20, .13); X.add(heart(), end.at(9) + .60, .40); X.add(crackle_ice(.34, 90, 1.4), TOT - .34, .62); X.add(boom(.34, 60), TOT - .34, .34)
for q in (warm.t0 - .35, sun.t0 - .37):
    for i in range(8): X.add(tick(2600), q + i * .040, .10)
clear_words(E, V, M, X, B); mixdown(E, 'ep07', V, M, X, B)
