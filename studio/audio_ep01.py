import json
from sound import *
import ep01 as E
TOT = E.TOTAL; n = int(TOT * SR)
V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT)   # voice, music, effects, wind bed
h, call, disp, title, q1, a1, dig, mid, q2, a2, rib, plo, ask, qui, dri, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}
# ---- voices ----
for o in E.L.values():
    x, sr = sf.read(o.wav); x = resample_poly(x, SR, sr); act = np.abs(x) > .02; x = x / np.sqrt((x[act] ** 2).mean()) * .15
    if o.who == 'narrator': x = x + .35 * filt(x, 3200, 'high') - .15 * filt(x, 160)
    if o.who == 'driver': x = x * 1.05
    if o.who == 'dispatcher': x = x * .82
    pk = np.tanh(x * 1.7) / 1.7 * 1.08; V.add(reverb(pk, .5, .09, 4500, .05) if o.who == 'narrator' else pk, o.t0)
# ---- wind, louder outside ----
lev = dict(s_dies=1.0, s_light=.42, s_eyes=.28, s_phone_face=.34, s_phone=.26, s_map=.22, s_title=.5, s_cold=.36, s_choice1=.24, s_pipe=.8, s_co=.2, s_dig=1.0, s_crack=.75, s_key=.16, s_midnight=.55, s_closer=.34, s_white=1.7, s_top=.8,
           s_thirst=.38, s_choice2=.24, s_colder=.42, s_gift=.2, s_antenna=1.35, s_move=.32, s_lapse=.7, s_plow=.3, s_talk=.2, s_ribbon=.34, s_point=.2, s_quiet=.22, s_lake=.3, s_prints=.34)
env = np.zeros(n); cut_in = np.zeros(n)
for k, (a, b) in st.items(): env[int(a * SR):int(b * SR)] = lev[k]; cut_in[int(a * SR):int(b * SR)] = float(k in ('s_light', 's_eyes', 's_phone_face', 's_cold', 's_choice1', 's_co', 's_key', 's_thirst', 's_choice2', 's_colder', 's_gift', 's_move'))
sm = lambda x, s=.05: filt(np.concatenate([np.full(SR, x[0]), x]), 1 / (2 * np.pi * s), 'low', 1)[SR:]
env, cut_in = sm(env, .06), sm(cut_in, .06); tt = np.arange(n) / SR
for ch in (0, 1):
    w = white(TOT)[:n]; gust = .62 + .38 * np.sin(tt * 1.1 + ch) * np.sin(tt * .43 + 2) ; lo = filt(w, [90, 420], 'band') * 2.0; hi = filt(w, [500, 1500], 'band') * (0.5 + .5 * np.sin(tt * .9 + 1 + ch * .6)); wh = filt(w, [880, 1010], 'band', 1) * (.5 + .5 * np.sin(tt * 1.7 + ch)) * 1.2
    B.b[:, ch] = env * gust * (lo * (1 - .2 * cut_in) + (hi + wh) * (1 - .80 * cut_in)) * .40
# ---- effects ----
die = h.at(2); eng = motor(die + .42, 26, 26, .4); eng *= np.clip((die + .42 - T(die + .42)[:len(eng)]) / .42, 0, 1); k0 = int(die * SR); eng[k0:] *= (np.sin(np.linspace(0, 40, len(eng) - k0)) > -.2); X.add(eng, 0, .42); X.add(boom(.5, 70), die + .36, .30); X.add(filt(white(.9), 2400, 'high') * decay(.9, .3), die + .3, .05)
lt = h.at(8); X.add(reverb(tone(880, 1.5, (1, .2, .1)) * adsr(1.5, .3, .9) * (1 + .3 * np.sin(T(1.5) * 34)), 1.5, .5, 5000, .5), lt - .1, .040, .35)
X.add(whoosh(.4), h.at(12) - .40, .10); X.add(boom(1.5, 50), h.at(12) - .04, .62)
b9 = call.at(6); [X.add(dtmf(*p), b9 + i * .15, .05) for i, p in enumerate(((852, 1477), (697, 1209), (697, 1209)))]
X.add(click(900), disp.t0 - .06, .22); X.add(pop(700), disp.at(3) - .05, .16); X.add(ding(1568), disp.at(3), .045)
for i in range(3): X.add(filt(white(.2), 700) * decay(.2, .05), disp.at(5) + i * .09, .55, (i - 1) * .4)
X.add(pop(360), disp.at(11) - .05, .2); X.add(ding(1174.7), disp.at(15) - .04, .06, -.2); X.add(sweep(900, 90, .28) * adsr(.28, .004, .1), title.t0 - .18, .12); X.add(click(500), title.t0 - .18, .3)
X.add(whoosh(.3), title.t0 - .24, .13); X.add(boom(1.9, 46), title.t0 - .04, .70)
def cards(t0, d, t_tm, t_an):
    for i in (0, 1): X.add(whoosh(.24), t0 + d * i - .02, .13, (-.5, .5)[i]); X.add(pop((430, 520)[i]), t0 + d * i + .14, .20, (-.4, .4)[i])
    for i in range(3): X.add(tick((1900, 1900, 2300)[i]), t_tm + (t_an - t_tm) * i / 3, .30)
    [X.add(heart(), t_tm + .1 + i * .62, .34) for i in range(2)]
    X.add(ding(), t_an, .10, .35); X.add(pop(600), t_an, .2, .35); X.add(buzz(), t_an + .03, .05, -.4)
cards(q1.at(4) - .06, q1.at(10) - q1.at(4), q1.t1 + .02, a1.t0); cards(q2.at(8) - .08, max(.2, q2.at(11) - q2.at(8)), q2.t1 + .02, a2.t0)
a, b = st['s_pipe']; X.add(motor(b - a, 24, 24, .6) * np.linspace(1, .35, int((b - a) * SR)), a, .13); X.add(filt(white(1.1), 500) * adsr(1.1, .5, .5), a1.at(4), .32); X.add(boom(.7, 60), a1.at(6), .3)
a, b = st['s_co']; d = b - a; X.add(pad((92.5, 98, 146.8), d + .2, .5, .3, 700, .012), a, .20); [X.add(heart(), a + .15 + i * (.78 + .10 * i), .42) for i in range(3)]
a, b = st['s_dig']; t = a
while t < b - .1: X.add(crunch(.2), t, .30, -.4); t += .285
gw = T(.42); X.add(filt(np.sign(np.sin(2 * np.pi * 95 * gw)) * .4 + white(.42) * .15, 900) * adsr(.42, .03, .08), dig.at(6), .13); X.add(filt(white(.8), [900, 5000], 'band') * adsr(.8, .15, .5), dig.at(7), .10)
tk = dig.at(11); X.add(click(1800), tk, .5); X.add(click(1100), tk + .16, .5); [X.add(motor(.10, 18, 22, 1.0) * adsr(.10, .01, .03), tk + .20 + i * .13, .46) for i in range(3)]; e0 = tk + .58; dd = st['s_key'][1] - e0; X.add(motor(max(.2, dd), 34, 27, .35) * adsr(max(.2, dd), .04, .12), e0, .38)
X.add(reverb(sum(tone(146.8 * m, 2.2) * decay(2.2, q) * g for m, g, q in ((1, 1, .9), (2.02, .5, .6), (2.76, .35, .4), (5.4, .15, .2))), 2, .6, 4000, .4), mid.t0 - .05, .14)
a, b = st['s_closer']; d = b - a; X.add(reverb(tone(880, d, (1, .3, .12)) * np.linspace(.2, 1, int(d * SR)) * (1 + .4 * np.sin(T(d) * 36)) * adsr(d, .1, .08), 1, .4, 5000, .5), a, .050, .25); per = np.pi / 5.2; t = np.ceil(a / per) * per
while t < b - .08: X.add(reverb(step(), .7, .2, 2600, .5), t, .24 + .22 * (t - a) / d, .3); t += per
X.add(filt(white(1.2), [300, 2600], 'band') * adsr(1.2, .5, .6), mid.at(10) - .1, .10)
a, b = st['s_top']; hit = mid.at(23); X.add(reverb(tone(1180, .3) * decay(.3, .08), 1.2, .4, 5000, .7), a + .1, .05); [X.add(tone(1760, .07) * adsr(.07, .003, .02), hit + i * .11, .07) for i in range(2)]
for q in (q1.t0 - .05, mid.t0 - .35, q2.t0 - .35):
    for i in range(9): X.add(tick(2600), q + i * .042, .10)
a, b = st['s_colder']; X.add(crackle(b - a, 85) * np.linspace(.3, 1, int((b - a) * SR)), a, .22); X.add(sweep(1300, 320, b - a) * adsr(b - a, .1, .3), a, .035)
X.add(filt(white(.5), [1400, 7000], 'band') * adsr(.5, .30, .05), rib.at(1), .16); X.add(whoosh(.3), rib.at(4), .15, .4)
a, b = st['s_antenna']; d = b - a; X.add(filt(white(d), [180, 1500], 'band') * (np.clip(np.sin(2 * np.pi * 9.5 * T(d)), 0, 1) ** 2) * adsr(d, .1, .05), a, .34, -.3)
a, b = st['s_move']; t = a
while t < b - .1: X.add(whoosh(.2, False), t, .10, .5 * (-1) ** int((t - a) / .3)); t += np.pi / 10.5
a, b = st['s_lapse']; d = b - a; X.add(filt(white(d), [400, 6000], 'band') * np.linspace(0, 1, int(d * SR)) ** 2.2 * adsr(d, .1, .02), a, .16); q = .16; t = rib.t1 + .1
while t < plo.t0 - .05: X.add(tick(2300), t, .13); q = max(.045, q * .86); t += q
a, b = st['s_plow']; d = b - a; X.add(motor(d + 1.6, 30, 40, 1.0) * np.interp(T(d + 1.6)[:int((d + 1.6) * SR)], [0, d, d + 1.6], [.12, 1, 0]), a, .42); X.add(reverb(horn(.55), 1.4, .4, 3500, .4), plo.at(1) + .02, .07)
a, b = st['s_talk'][0], st['s_point'][1]; X.add(motor(b - a, 21, 21, .5) * adsr(b - a, .8, .6), a, .06)
a, b = st['s_lake']; X.add(boom(2.6, 40), a + .05, .55); X.add(filt(white(.9), [300, 3500], 'band') * adsr(.9, .2, .6), a, .16); X.add(ice(), dri.at(3) + .30, .30, -.3); X.add(ice(f=1900), dri.at(3) + .85, .20, .4); X.add(crackle(.5, 60), dri.at(2), .3); X.add(pop(330), dri.at(3), .2)
a = st['s_prints'][0]; [X.add(heart(), t_, .46) for t_ in np.arange(a + .3, TOT - .9, .86)]; X.add(ice(f=2200), end.t1 + .30, .16, .5)
off = TOT - .62; X.add(tone(118, .32, (1, .6, .5, .4)) * (np.sin(2 * np.pi * 26 * T(.32)) > 0) * adsr(.32, .01, .01), off - .3, .06, .3); X.add(click(700), off, .6, .3); X.add(boom(.6, 44), off, .30)
# ---- score, D minor, 100 bpm ----
D, F, G, A, Bb, C5 = 73.42, 87.31, 98.0, 110.0, 116.54, 130.81; beat = .6
M.add(pad((D, A, D * 2, 174.6), title.t0 + .6, .6, .5, 520), 0, .24)
def pulse(t0, t1, notes, g=.30, hat=.0, step_=.3):
    i = 0; t = t0
    while t < t1 - .05:
        f = notes[(i // 8) % len(notes)]; M.add(bass(f * (2 if i % 8 in (3, 6) else 1)), t, g * (1 if i % 2 == 0 else .62))
        if hat and i % 2: M.add(filt(white(.05), 7000, 'high') * decay(.05, .012), t, hat, .3 * (-1) ** (i // 2))
        i += 1; t += step_
pulse(q1.t0 - .05, mid.t0 - .5, (D, D, Bb / 2, A / 2), .34, .05); M.add(pad((D * 2, F * 2, A * 2), mid.t0 - q1.t0, 1.5, 1.0, 700), q1.t0, .13)
M.add(pad((D, D * 2 * 1.0595, A * 2), q2.t0 - mid.t0 + .4, 1.0, .8, 620), mid.t0 - .1, .22)
for i, f in enumerate((587.3, 698.5, 622.3)): M.add(reverb(pluck(f, .9, 3000), 2, .7, 5000, .6), mid.t0 + 1.0 + i * 2.1, .13, .4 * (-1) ** i)
pulse(q2.t0 - .02, rib.at(22) - .1, (D, D, F, G, Bb / 2 * 2, A), .34, .05); M.add(pad((D * 2, F * 2, A * 2, 329.6), rib.at(22) - q2.t0, 1.0, .8, 800), q2.t0, .13)
a = rib.at(22) - .05; d = plo.t0 - a; arp = (293.7, 349.2, 440, 587.3, 698.5, 880)
for i in range(int(d / .1)): M.add(pluck(arp[i % 6] * (2 if i > d / .2 else 1), .35, 1400 + 200 * i), a + i * .1, .05 + .012 * i, .5 * np.sin(i))
M.add(pad((D, A, D * 2, 220, 293.7, 370), 3.6, .04, 1.6, 2400), plo.t0 - .02, .42); M.add(boom(1.4, 58), plo.t0, .35); M.add(pad((G, D * 2, 196, 246.9, 293.7), 3.4, .5, 1.4, 1700), plo.t0 + 2.9, .26); M.add(pad((D, A, 220, 293.7), ask.t1 - ask.t0 + .8, .5, .9, 900), ask.t0 - .2, .16)
a = st['s_lake'][0]; M.add(pad((D / 2, D, D * 1.0595, A * 1.03), TOT - a - .62, .3, .03, 420, .008), a, .34); d = TOT - end.t0 - .62
M.add(pad((587.3, 622.3, 880, 932.3), d, d * .8, .03, 2600, .006), end.t0, .10)
# ---- mix ----
vo = V.b; e = np.sqrt(np.maximum(1e-9, filt((vo ** 2).sum(1), 6, 'low', 1))); duck = 1 / (1 + (e / .05) ** 1.3 * .95); duck = np.minimum(duck, np.roll(duck, -int(.05 * SR)))[:, None]
mix = vo * 1.0 + M.b * .62 * (.40 + .60 * duck) + X.b * 1.02 * (.52 + .48 * duck) + B.b * (.30 + .70 * duck)
pk = np.abs(mix).max(); print('peak before limiting', round(pk, 2)); mix = np.tanh(mix * 1.5) / 1.5
mix[int((TOT - .025) * SR):] *= np.linspace(1, 0, n - int((TOT - .025) * SR))[:, None]
sf.write('audio/ep01/mix_raw.wav', mix.astype(np.float32), SR)
res = mix * 0
for o in E.L.values():
    i, j = int(o.t0 * SR), int(o.t1 * SR); v_ = vo[i:j]; r_ = (M.b * .62 * (.40 + .60 * duck) + X.b * 1.02 * (.52 + .48 * duck) + B.b * (.30 + .70 * duck))[i:j]
    sp = lambda q: filt(q, [300, 4000], 'band') if q.ndim == 1 else filt(q[:, 0], [300, 4000], 'band')
    print(f"{o.key:7s} voice over everything else: {20*np.log10(np.sqrt((v_**2).mean())/np.sqrt((r_**2).mean())):5.1f} dB   in the speech band: {20*np.log10(np.sqrt((sp(v_)**2).mean())/np.sqrt((sp(r_)**2).mean())):5.1f} dB")
r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print('rms dB  voice', round(r(vo), 1), ' music', round(r(M.b * .62), 1), ' effects', round(r(X.b * .8), 1), ' wind', round(r(B.b), 1))
