from sound import *
import ep02 as E
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)   # voice, music, effects, bed
hook, call, disp, title, q1, a1, mid, q2, a2, wait, mech, man, voi, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; vox = put_voices(E, V)
# ---- bed: lamp hum in the car, cold air from the shaft, real wind only outside ----
tt = np.arange(n) / SR; hum = by_shot(E, dict(s_stop=.5, s_open=.8, s_eyes=.7, s_button=.8, s_speaker=.8, s_look=.8, s_title=.5, s_hatch=.9, s_choice1=.7, s_roof=.3, s_hall1=.35, s_peek=.6, s_hall2=.35, s_thin=1.0, s_choice2=.8, s_breathe=.7, s_wait=.7, s_friend=.6, s_mech=.8, s_alive=.4, s_final=.7))
air = by_shot(E, dict(s_stop=.5, s_open=.9, s_eyes=.6, s_look=.4, s_roof=.9, s_hall1=1.0, s_peek=.6, s_hall2=1.1, s_gap=1.1, s_fall=1.5, s_beam=1.1, s_mech=.7, s_mface=.8, s_wires=.7, s_final=.6)); out = by_shot(E, dict(s_tower=.62, s_sunrise=.2))
for ch in (0, 1):
    w = white(TOT)[:n]; h_ = sum(a * np.sin(2 * np.pi * 60 * k * tt + ch * k) for k, a in ((1, .5), (2, 1), (4, .35), (6, .2)))
    low = filt(w, [70, 300], 'band') * (.7 + .3 * np.sin(tt * .7 + ch)); moan = filt(w, [340, 420], 'band', 1) * (.5 + .5 * np.sin(tt * .9 + 2 * ch)); gust = filt(w, [400, 1500], 'band') * (.55 + .45 * np.sin(tt * 1.3 + ch))
    B.b[:, ch] = hum * h_ * .012 + air * (low * .42 + moan * .55) + out * (low * .5 + gust * .55)
# ---- the tune: an own little waltz for a music box ----
G5 = 783.99; S = lambda k: G5 * 2 ** (k / 12); WALTZ = [(0, 0), (1, 4), (2, 7), (3, 5), (4, 2), (6, -1), (7, 2), (8, 5), (9, 4), (12, -3), (13, 0), (14, 4), (15, 2), (16, -3), (18, -5), (19, -1), (20, 2), (21, 0)]; MINOR = {4: 3, -3: -4, 9: 8}
def waltz(beat=.36, notes=24, minor=False, pitch=1.0, bass_=True):
    x = np.zeros(int((notes * beat + 2) * SR))
    def put(y, t, g): i = int(t * SR); m = min(len(y), len(x) - i); x[i:i + m] += y[:m] * g
    for b, k in WALTZ:
        if b < notes: put(mbox(S(MINOR.get(k, k) if minor else k) * pitch), b * beat, .5)
    if bass_:
        for b in range(0, notes, 3): r = (0, 5, 2, 0, 9, 2, 7, 0)[(b // 3) % 8]; put(mbox(S(r - 24) * pitch), b * beat, .30); put(mbox(S(r - 24 + 7) * pitch, .8), (b + 1) * beat, .14); put(mbox(S(r - 24 + 7) * pitch, .8), (b + 2) * beat, .14)
    return x
lofi = lambda x: np.tanh(filt(x, [420, 3400], 'band') * 2) * .6
# ---- effects, shot by shot ----
stop = hook.at(2); X.add(lofi(tape_stop(waltz(.21, 24)[:int((stop + .55) * SR)], .62)), 0, .16); X.add(motor(stop + .1, 52, 46, .3) * adsr(stop + .1, .03, .10), 0, .22)
X.add(reverb(clunk(150), 1.4, .4, 3000, .3), stop - .02, .30); X.add(boom(1.2, 55), stop - .02, .42); X.add(crackle(.6, 160) * decay(.6, .2), stop, .34); X.add(reverb(creak(1.1, 150, 120), 1, .3, 3000, .3), stop + .35, .10, -.3); X.add(reverb(creak(.7, 210, 260, 5), 1, .3, 3000, .3), stop + 1.0, .06, .4)
d0 = hook.at(6) - .08; X.add(slide(.55), d0, .30); X.add(boom(.5, 80), d0 + .52, .28); X.add(reverb(ding(1046.5), 1.4, .5, 6000, .5), d0 - .22, .10); X.add(whoosh(.35), hook.at(9) - .36, .10); X.add(boom(1.5, 48), hook.at(9) - .04, .62)
def relay(t, on, g=.12): X.add(click(2400 if on else 1500), t, g, .3); X.add(tone(120, .09, (1, .6, .5)) * adsr(.09, .002, .05), t, g * .4, .3) if on else None
a, b = st['s_open']; relay(d0 + .30, True); [relay(a + .95 * k - .05, True) or relay(a + .95 * k - .05 + .59, False) for k in (1,)]
a, b = st['s_eyes']; [X.add(heart(), a + .12 + i * .62, .44) for i in range(2)]
a, b = st['s_tower']; [X.add(jingle(.35, 5 + i), a + .15 + i * .36, .034 * (1 if i % 3 == 0 else .55), .4) for i in range(8)]; M.add(reverb(waltz(.36, 9), 2.2, .7, 5000, .5), a + .05, .13)
tp = call.at(9) + .02; X.add(click(700), tp + .02, .7); X.add(boom(.3, 120), tp + .02, .22); X.add(tone(988, .16, (1, .3)) * adsr(.16, .004, .05), tp + .10, .09); X.add(static(.42), tp + .26, .10)
for a, b in ((disp.t0 - .16, disp.t1 + .1), (voi.t0 - .12, voi.t1 + .12)): X.add(filt(white(b - a), [1200, 4200], 'band') * adsr(b - a, .02, .06), a, .012); X.add(crackle(b - a, 26), a, .10)
a, b = st['s_look']; X.add(pop(420), a + .12, .20, -.6); X.add(pop(520), a + .42, .20, .6); X.add(reverb(pluck(1174.7, .9, 3000), 1.6, .5, 5000, .6), a + .05, .10); X.add(reverb(pluck(1108.7, .9, 3000), 1.6, .5, 5000, .6), a + .42, .10)
a, b = st['s_sunrise']; M.add(pad((98, 146.8, 196, 246.9, 293.7), b - a + .3, .8, .3, 1500), a, .30); X.add(pop(500), disp.at(11) - .15, .2); X.add(ding(1568), disp.at(13), .05); [X.add(buzz(), disp.at(14) - .02 + i * .24, .075) for i in (0, 1)]; X.add(boom(.9, 60), disp.at(14), .32)
X.add(whoosh(.3), title.t0 - .24, .13); X.add(boom(1.9, 46), title.t0 - .04, .70); M.add(pad((49, 98, 146.8, 196, 233.1), title.t0 + .6 - title.t0 + 1.4, .05, .7, 700), title.t0 - .02, .24)
th = q1.at(4); [X.add(reverb(clunk(330 + 40 * (i % 2), .3), .8, .2, 4000, .3), th + .02 + i * .085, .16 * (1 - .13 * i)) for i in range(5)]; X.add(filt(white(.9), 5000, 'high') * decay(.9, .3), th + .1, .03)
def cards(t0, d, t_tm, t_an, answer=True):
    for i in (0, 1): X.add(whoosh(.24), t0 + d * i - .02, .13, (-.5, .5)[i]); X.add(pop((430, 520)[i]), t0 + d * i + .14, .20, (-.4, .4)[i])
    for i in range(3): X.add(tick((1900, 1900, 2300)[i]), t_tm + (t_an - t_tm) * i / 3, .30)
    [X.add(heart(), t_tm + .1 + i * .62, .34) for i in range(2)]
    if answer: X.add(ding(), t_an, .10, .35); X.add(pop(600), t_an, .2, .35); X.add(buzz(), t_an + .03, .05, -.4)
cards(q1.at(8) - .06, q1.at(11) - q1.at(8), q1.t1 + .02, a1.t0); cards(q2.at(5) - .06, q2.at(9) - q2.at(5), q2.t1 + .02, a2.t0); cards(end.at(1) - .05, .22, end.t1 + .05, TOT - .12, False)
a, b = st['s_movie']; [X.add(click(1900), t_, .07) for t_ in np.arange(a, b, 1 / 18)]; X.add(click(1200), a + .20, .9, .4); X.add(filt(white(.08), 1800) * decay(.08, .02), a + .20, .6, .4)
for f in (196, 246.9, 293.7, 392): M.add(filt(np.tanh(tone(f, .9, (1, .8, .6, .5, .35, .25)) * 1.2), 2600) * adsr(.9, .03, .3), a + .12, .10)
tm = a1.at(11); b = st['s_roof'][1]; d = b - tm; X.add(reverb(clunk(140), 1.2, .4, 3000, .3), tm - .02, .28); X.add(boom(1.3, 50), tm - .02, .42); X.add(motor(d, 24, 58, .5) * adsr(d, .05, .05), tm, .24); X.add(tone(740, d, (1, .4)) * (np.sin(2 * np.pi * 3.2 * T(d)) > 0) * adsr(d, .01, .05), tm + .05, .045); X.add(reverb(creak(1.0, 140, 320, 7), 1, .3, 3000, .3), tm + .2, .12)
a, b = st['s_hall1']
for k in range(int(b - a) + 1):
    relay(a + k * E.TP - .02 if k else a, True); relay(a + k * E.TP + .58, False)
M.add(filt(reverb(waltz(.50, 9, True, .944, False), 2.8, .9, 3000, .9)[:, 0], [300, 2600], 'band'), a + .1, .17)
a, b = st['s_peek']; [X.add(heart(), a + .05 + i * .50, .46) for i in range(2)]
a, b = st['s_hall2']   # lit: far off. dark. lit: close. dark. lit: gone
for k, (g, low) in enumerate(((.16, 0), (.34, 1))):
    t0 = a + k * E.TP; relay(t0, True); relay(t0 + .60, False); M.add(pad((466.2, 493.9, 698.5, 739.99) if low else (233.1, 246.9, 349.2), .66, .01, .10, 3000, .012), t0, g); X.add(boom(1.0, 42 if low else 60), t0, .25 + .40 * low); X.add(whoosh(.18), t0 - .14, .08 + .12 * low) if k else None
relay(a + 2 * E.TP, True, .2); X.add(filt(white(.42), [500, 1800], 'band') * adsr(.42, .2, .2), a + 2 * E.TP + .04, .06, -.5)
a, b = st['s_thin'][0], st['s_choice2'][1]; t = np.ceil(a * 7 / (2 * np.pi)) * 2 * np.pi / 7      # his breath follows the drawing
while t < b - .7: X.add(filt(white(.40), [700, 2600], 'band') * adsr(.40, .20, .18), t - .22, .10); X.add(filt(white(.40), [400, 1500], 'band') * adsr(.40, .08, .3), t + .24, .09); t += 2 * np.pi / 7
a, b = st['s_breathe']; X.add(filt(white(b - a), [500, 3000], 'band') * (.5 + .5 * np.sin(2 * np.pi * .42 * T(b - a))) * adsr(b - a, .3, .3), a, .06); M.add(pad((98, 146.8, 220, 246.9, 293.7), b - a + .3, .25, .5, 1500), a - .05, .30)
a, b = st['s_gap']; d = b - a; X.add(filt(white(d * .62), [160, 900], 'band') * (.6 + .4 * np.sin(2 * np.pi * 11 * T(d * .62))) * adsr(d * .62, .04, .03), a, .30, -.3); X.add(mbox(2093, .6), a + d * .62, .10)
a, b = st['s_fall']; d = b - a; X.add(filt(white(d), [300, 2400], 'band') * np.linspace(.2, 1, int(d * SR)) * adsr(d, .1, .25), a, .15); X.add(sweep(1500, 240, d) * adsr(d, .05, .3), a, .035)
for i, t_ in enumerate((.32, .74, 1.10, 1.42)): X.add(reverb(mbox(2093 * .94 ** i, .5), 2.2, .7, 5000, .5 + .4 * i), a + t_, .10 * .68 ** i, .5 * (-1) ** i)
X.add(reverb(boom(1.0, 40), 2.4, .8, 900, .9), b - .18, .055)
a, b = st['s_wait'][0], st['s_friend'][1]; M.add(reverb(waltz(.36, 12), 1.6, .5, 5000, .35), a + .1, .22); M.add(pad((98, 123.5, 146.8, 196), b - a + .2, .5, .7, 1100), a, .18); X.add(pop(700), a + .05, .10, .4); X.add(pop(480), a + .75, .10, -.2); X.add(pop(700), a + 1.45, .10, .4)
q = .15; t = st['s_friend'][0]
while t < mech.t0 - .15: X.add(tick(2500), t, .08); q = max(.05, q * .92); t += q
a, b = st['s_beam']; X.add(reverb(steps(4, .36), 1.6, .45, 2400, .6), a - .12, .24, .1); X.add(tone(100, .5, (1, .7, .6, .5)) * (np.sin(2 * np.pi * 13 * T(.5)) > .2) * adsr(.5, .01, .1), a, .05)
a, b = st['s_mech'][0], st['s_wires'][1]; M.add(pad((61.7, 92.5, 98.0), b - a + .4, .6, .3, 420, .01), a, .34); X.add(filt(white(.4), [500, 2600], 'band') * adsr(.4, .18, .2), mech.at(3) - .05, .10, .2); X.add(boom(.9, 58), mech.at(1) - .05, .34)
a, b = st['s_wires']; M.add(pad((466.2, 493.9, 698.5), b - a, 1.2, .06, 1800, .01), a, .10); X.add(reverb(creak(1.2, 230, 170, 9), 1.4, .4, 2600, .5), a + .1, .08, -.4); X.add(boom(1.4, 44), man.at(7) - .03, .46)
a, b = st['s_alive']; X.add(static(.34, 300), voi.t0 - .30, .20); X.add(click(900), voi.t0 - .30, .4); M.add(reverse_swell(vox['voice'], .9, .3), voi.t0 - .9, .55); X.add(tone(120, b - voi.t0 + .2, (1, .5, .3)) * adsr(b - voi.t0 + .2, .02, .2), voi.t0 - .25, .035)
t0 = voi.at(2); X.add(sweep(180, 900, .55) * adsr(.55, .4, .05), t0 - .35, .05); X.add(boom(1.8, 40), t0, .60); M.add(pad((587.3, 622.3, 932.3), b - t0, .02, .5, 2600, .006), t0, .13)
a, b = st['s_final']; M.add(pad((49, 73.4, 98, 103.8), b - a, .2, .02, 420, .008), a, .34); X.add(reverb(ding(1046.5), .1, .05, 6000, .2), TOT - .16, .16)
# ---- pulse under the two problems, G minor ----
def pulse(t0, t1, notes, g=.32, hat=.045, step_=.27):
    i = 0; t = t0
    while t < t1 - .05:
        M.add(bass(notes[(i // 6) % len(notes)] * (2 if i % 6 in (2, 5) else 1)), t, g * (1 if i % 3 == 0 else .6))
        if i % 2: M.add(filt(white(.05), 7000, 'high') * decay(.05, .012), t, hat, .3 * (-1) ** (i // 2))
        i += 1; t += step_
pulse(q1.t0 - .05, a1.at(3) - .1, (49.0, 49.0, 58.27, 43.65)); pulse(q2.t0 - .02, a2.t0 + .1, (49.0, 51.9, 49.0, 43.65))
M.add(pad((98, 116.5, 146.8), a1.t0 - q1.t0, 1.0, .6, 700), q1.t0, .12); M.add(pad((98, 103.8, 146.8), a2.t0 - q2.t0, .8, .5, 620), q2.t0, .16)
for q in (q1.t0 - .05, mid.t0 - .35, q2.t0 - .35):
    for i in range(9): X.add(tick(2600), q + i * .042, .10)
mixdown(E, 'ep02', V, M, X, B)
