from sound_run import *
import ep26 as E
# A true story. The hazard lights keep the time: one blink is one beat (.70 s), tick and tock, from the first car to the last one. The poles are the drums of the first three seconds. The wire makes no sound at all, that is the frightening thing about it; only when the film says "It's not dead" one hears the mains, very low, and from then on it lies under everything until three switches take it away one after the other. The light has its own six notes (sound_run.py).
TOT = E.TOTAL; n = int(TOT * SR); V, M, X, B = Mix(TOT), Mix(TOT), Mix(TOT), Mix(TOT); P = E.PER
hook, true, made, title, inch, dead, cold, rule, hours, light, sun, why, end = [E.L[k] for k, _, _ in E.PLAN]
st = {f.__name__: (a, b) for (a, f), b in zip(E.SHOTS, E.STARTS[1:])}; at = lambda k: st[k]; vox = put_voices(E, V); we = lambda l, i: l.words[i][2]
def beats(a, b): i = int(np.ceil(a / P - 1e-6)); return [(j, j * P) for j in range(i, i + 200) if a - 1e-6 <= j * P < b]
def pad_(a, b, notes, g=.17, cut=700, at_=.3, r=.35, det=.005): M.add(pad(notes, b - a, at_, r, cut, det), a, g)
def ep_(t, notes, g=.18, d=1.9, pan=.1, gap=.014): [M.add(epiano(f, d), t + gap * i, g, pan * (-1) ** i) for i, f in enumerate(notes)]
def pz(t, f, g=.34, d=.42): M.add(upright(f, d), t, g, -.05)
D2, E2, F2, G2, A2, Bb2, C3, D3, E3, F3, G3, A3, Bb3, C4, D4, E4, F4, G4, A4, C5, D5, F5 = 73.42, 82.41, 87.31, 98.0, 110.0, 116.54, 130.81, 146.83, 164.81, 174.61, 196.0, 220.0, 233.08, 261.63, 293.66, 329.63, 349.23, 392.0, 440.0, 523.25, 587.33, 698.46
CH = ((D2, D3, F3, A3, D4), (Bb2 / 2, D3, F3, Bb3, D4), (F2, C3, F3, A3, C4), (A2 / 2 * 1.0, C3, E3, A3, C4))      # Dm, Bb, F, Am: one bar each
def tune(a, b, g=1.0, bar0=0, top=1.0, low=1.0, walk=True):
    """Bass on every beat, a chord on the first, a high answer on the third."""
    for j, t in beats(a, b):
        c = CH[((j // 4) + bar0) % 4]; k = j % 4; f = (c[0], c[0] * 2, c[0] * 1.5, c[0] * 2)[k] if walk else c[0]
        if low: pz(t, f * (2 if f < 60 else 1), .40 * g * low)
        if k == 0 and top: ep_(t, c[2:], .105 * g * top, 2.4)
        if k == 2 and top: ep_(t, (c[4],), .075 * g * top, 1.4, .3); ep_(t + P / 2, (c[3],), .06 * g * top, 1.4, -.3)
def crack(t, g=1.0, pan=0.0, seed=1, late=.33, groan=True, snap_=True, cd=1.0):
    """One pole: it breaks, it groans, it hits the next one, it lies there."""
    (X.add(snap(), t - .02, .55 * g, pan) if snap_ else None); (X.add(woodcreak(.42, 190, 90, 40 + seed, .5, 10), t + .02, .30 * g, pan) if groan else None); X.add(zap(.26, seed), t + late, .17 * g, pan); (X.add(carcrash(cd, 11 + seed, .22, .55), t + .54, .50 * g, pan) if cd else None); X.add(blow(.7, seed, 60, 1500, .10), t + .54, .46 * g, pan); X.add(boom(1.0, 44), t + .54, .22 * g, pan)
# ---- rain, wind, night, birds ----
OUTS = dict(s_domino=1.0, s_fall=1.0, s_count=.75, s_nobody=.7, s_pencil=.45, s_you=.45, s_title=.7, s_spark=.40); INS = dict(s_stuck=1.0, s_inch=.8, s_hum=.0, s_spark=.0, s_dead=.45, s_driver=.6, s_minus=.45, s_august=.35)
z = cold.t1 + .4; m0 = int(z * SR); fade = np.clip((z - np.arange(n) / SR) / .5, 0, 1); B.b[:m0] += rainfall(z)[:m0] * (by_shot(E, OUTS) * fade)[:m0, None] * .30; B.b[:m0] += rain_in(z)[:m0] * (by_shot(E, INS) * fade)[:m0, None] * .34
w = doorwind(TOT, 5); w = w if w.ndim == 2 else np.stack([w, w], 1); w = w[:n] / (np.abs(w).max() + 1e-9); q = by_shot(E, dict(s_domino=1.0, s_fall=1.0, s_count=.4, s_nobody=.5, s_title=.5, s_there=.32, s_alone=.45, s_up=.32, s_ribbon=.30, s_sun=.12, s_still=.16, s_empty=.22, s_lamp=.3)); B.b[:len(w)] += w * q[:len(w), None] * .20
cr = crickets(TOT, 4, 6)[:n]; B.b[:len(cr)] += cr * by_shot(E, dict(s_h3=.4, s_throw=.45, s_catch=.2, s_dark=1.0, s_there=.9, s_alone=.55, s_up=.9, s_ribbon=.9, s_off=.8, s_queue=.6, s_shut=.35, s_lamp=.5))[:len(cr), None] * .060
[X.add(chirps(k, f), t, .10, p) for t, k, f, p in ((sun.t0 + .10, 1, 3620, -.5), (sun.t0 + .95, 4, 3300, .5), (sun.at(5) - .1, 2, 3800, -.2), (sun.at(8), 5, 3500, .6), (end.at(6), 3, 3620, -.4), (end.at(8) + .1, 6, 3400, .5), (end.t1 + .15, 1, 3700, -.2))]
# ---- the hazard lights ----
HZ = dict(s_domino=.35, s_fall=.35, s_stuck=.8, s_count=.6, s_nobody=1.1, s_pencil=.7, s_you=.7, s_title=.6, s_inch=.9, s_dead=.6, s_driver=.6, s_minus=.5, s_august=.35, s_alive=.35, s_step=.2, s_stay=.8, s_911=.4, s_wave=.6, s_h1=.8, s_h2=.8, s_h3=.8, s_throw=.45, s_catch=.4, s_dark=.8, s_there=.5, s_up=.4, s_ribbon=.35, s_shut=1.15)
y = blinker(TOT, P / 2)[:n]; X.b[:len(y)] += y[:, None] * by_shot(E, HZ)[:len(y), None] * .105
# ---- the poles ----
for i, t0 in enumerate(E.DOM): crack(max(0, t0) if t0 > -.2 else t0, (.85, .40, .46, .46, .40)[i], (-.7, -.35, 0, .35, .7)[i], 1 + i, groan=i in (0, 3), cd=(.36, 0, .36, .5, .8)[i])      # a groan right on "poles" turned it into "pools"
for i, t0 in list(enumerate(E.FALL))[:5][::-1]:
    if t0 > hook.at(6) - .2: crack(t0, (1.15, .50, .36, .26, .20)[i], .25, 3 + i, .30 if i > 1 else .52, i > 1, i > 1)
X.add(thunder(3.0, 726, .3, .3), .0, .22); X.add(boom(1.2, 40), .0, .40); pad_(0, at('s_stuck')[1], (D2 / 2, D2, A2, D3), .24, 420, .1, .3, .007)
a, b = at('s_stuck'); q = a + (b - a) * .52; X.add(under(whoosh(.42), 1500), q - .40, .36, .3); X.add(twang(150, .5), q - .01, .13, .3); X.add(doorslam(.5), q - .02, .42, .3); X.add(squeaky(.22, 700, 3), q + .18, .030, .3); X.add(gasp(.36, 1, .10), q + .10, .20) if 'gasp' in globals() else None
# ---- this really happened ----
a, b = at('s_real'); q = true.at(2) - .06; X.add(paper(.25) if 'paper' in globals() else crinkle(.22, 2), a, .12); X.add(stamp_(), q, .36); X.add(doorslam(.6), q, .62); [X.add(tick(1700 + 90 * (i % 3)), true.at(3) - .08 + .024 * i, .040, -.2) for i in range(20)]; [X.add(tick(1900 + 90 * (i % 3)), true.at(4) - .06 + .030 * i, .040, .2) for i in range(13)]; pad_(q, b, (D2, A2, D3), .20, 420, .02, .4); pz(q, D2 * 1.0, .5); pz(true.at(3), F2, .36); pz(true.at(4), A2, .36)
a, b = at('s_count'); c0, c1 = a + .02, true.at(6) + .16; [X.add(click(1700 + 30 * i), c0 + (c1 - c0) * ((i + 1) / 34) ** 1.25, .20 + .003 * i, .5 * np.sin(i * 1.7)) for i in range(34)]; X.add(stamp_(), c1, .24); X.add(doorslam(.5), c1, .28); X.add(boom(1.2, 50), c1, .34); pad_(c1, b + .1, (D2, A2, D3, F3), .20, 480, .1, .3); pz(c1, D2 * 2, .4)
a, b = at('s_nobody'); X.add(boom(2.0, 36), true.at(11) - .05, .46); pad_(a, b + .05, (D2 / 2, D2, Bb2 / 2 * 1.0, D3 * 1.06), .30, 330, .15, .25, .010); X.add(under(heartbeat(1.0, 2, .2), 600), true.at(13) + .02, .30)
# ---- a pencil ----
a, b = at('s_pencil'); q0, q1 = a + .30, made.at(6) + .10; X.add(under(whoosh(.30), 2400), a + .04, .13, .5); t = q0
r = np.random.default_rng(4)
while t < q1 - .05: d = r.uniform(.12, .24); X.add(scribble(d, int(r.integers(99))), t, .15, .1); t += d + r.uniform(.01, .04)
[X.add(scribble(.09, 20 + i), q1 + .02 + .08 * i, .17, .1) for i in range(4)]; X.add(pop(620), q1 + .38, .12); [pz(t_, f, .32, .3) for t_, f in ((made.at(1), D3), (made.at(4), F3), (made.at(5), A3), (made.at(6), D3), (made.at(8), A2))]
a, b = at('s_you'); X.add(scribble(.16, 9), a + .03, .14, -.4); X.add(scribble(.10, 10), a + .20, .14, -.3); X.add(pop(500), made.at(10) - .02, .14); pz(made.at(10), D3, .36, .3)
a, b = at('s_lamp'); X.add(scribble(.30, 14), a + .10, .13); X.add(scribble(.22, 15), a + .42, .13); q = made.at(13) + .09; X.add(shimmer((D5, A4 * 2, D5 * 2), .06, 1.4) if True else 0, q, .10); M.add(lighttune(P, 'glass', 2.0, LIGHT[:2]), q, .20)
a, b = at('s_title'); X.add(whoosh(.24), a - .20, .12); X.add(boom(1.8, 44), a + .02, .44); pad_(a, b, (D2, A2, D3, F3, A3), .26, 900, .02, .3); ep_(a + .05, (D4, F4, A4), .16, 1.8); X.add(thunder(2.6, 300, .1, .8), a + .5, .20, -.4)
# ---- one inch ----
a, b = at('s_inch'); X.add(woodcreak(.5, 120, 70, 11, .2, 7), a + .30, .05, .4); X.add(squeaky(.20, 620, 5), a + 1.35, .022, .4); q = inch.at(3) - .06; X.add(scribble(.12, 30), q, .13, .2); M.add(string(D5, 1.6, .5, .998), a + .02, .0) if False else None; pad_(a, b, (D3 * 2, D3 * 2.12), .055, 1500, .6, .3, .004); pz(a + .06, D2 * 2, .34); pz(q, D3, .3, .3)
a, b = at('s_spark'); X.add(under(drip(700), 2600), a + .30, .20); X.add(drip(980), a + .82, .10, .1)
a, b = at('s_hum'); X.add(rub(.16, 300, 2000), a + .04, .06)      # and nothing else: it does not hum
a, b = at('s_dead'); pz(a + .02, F2 * 2, .30, .3); pz(dead.at(1), A2, .30, .3); pz(dead.at(2), D3, .32, .3); pz(we(dead, 3) + .02, C3 * 1.0595, .30, .5); X.add(rub(.22, 300, 2200), a + .5, .07, .2)
# ---- forty below ----
a, b = at('s_driver'); pad_(a, b, (D2, A2, D3), .15, 420, .4, .2); [X.add(knock(900, .05), a + .82 + .285 * i, .10, .4) for i in range(4) if a + .82 + .285 * i < b - .1]
a, b = at('s_minus'); q = cold.at(8) - .08; X.add(static(.30, 200), q - .02, .15); X.add(blip(900, .07), q, .16); X.add(blip(450, .16), q + .09, .16); X.add(boom(1.8, 38), q + .02, .42); pad_(q, b, (D2, D2 * 1.06, D3, F3 * 1.06), .24, 600, .05, .3, .012); M.add(reverb(glass(F5 * 1.06, 1.8), 2.0, .6, 6000, .5, 4), q + .05, .17); M.add(reverb(glass(D5 * 2, 1.8), 2.0, .6, 6000, .5, 4), q + .12, .10)
a, b = at('s_august'); hb = heat_buzz(b - a + .1); hb = hb if hb.ndim == 2 else np.stack([hb, hb], 1); X.add(hb * np.clip(np.arange(len(hb)) / (.15 * SR), 0, 1)[:, None], a, .16); X.add(pop(420), a + .16, .12, .4); [X.add(plip(1100 + 90 * i), a + .45 + .36 * i, .08, .4) for i in range(3)]
# ---- it is not dead: the mains, until somebody turns them off ----
a, b = at('s_alive'); z0, (t1, t2, t3) = a + .06, E.OFF3; hm = mains(t3 - z0 + .1, 60.0, 1.0); k = np.arange(len(hm)) / SR + z0; loud = np.interp(k, (z0, z0 + .5, rule.at(3), rule.at(8), rule.at(11) + .1, rule.at(12) - .05, rule.at(12) + .1, at('s_h1')[0], at('s_dark')[0], at('s_there')[0], at('s_ribbon')[1] - .1, at('s_sun')[0], at('s_off')[0] - .02, at('s_off')[0] + .06, t1 - .01, t1 + .02, t2 - .01, t2 + .02, t3 - .01, t3 + .02), (0, 1.0, .8, 1.3, 1.6, .5, .20, .16, .16, .20, .20, .0, .0, 1.05, 1.05, .66, .66, .34, .34, 0)); X.b[int(z0 * SR):int(z0 * SR) + len(hm)] += (hm * loud)[:, None][:n - int(z0 * SR)] * .115
X.add(zap(.22, 8), a + .06, .10); X.add(boom(1.5, 42), rule.at(2) - .04, .30)
a, b = at('s_step'); q = rule.at(11) + .02; X.add(squeaky(.24, 520, 7), a + .02, .035, -.1); [X.add(zap(.12, 3 + i), rule.at(8) + .16 * i, .07 + .02 * i, .1) for i in range(5)]; X.add(zap(.40, 20), q - .06, .24); X.add(buzz(), q, .24); X.add(stamp_(), q, .30); X.add(doorslam(.6), q + .46, .26)
a, b = at('s_stay'); X.add(stamp_(), a + .24, .16); pz(a + .24, D3, .34, .3); pz(rule.at(17) - .02, A2, .34, .3)
a, b = at('s_burn'); X.add(whoosh(.2), a - .02, .12); f = housefire(b - a, 93, .5); X.add(f, a, .11); [X.add(boing(210 + 30 * i, .3), a + .18 + .66 * i, .06) for i in range(2)]; pz(a + .05, Bb2, .30, .3); pz(rule.at(21), F3, .30, .3)
a, b = at('s_911'); X.add(under(whoosh(.24), 2000), a, .14); g_ = rule.at(24) - .02; [X.add(dtmf(*q_, .11), g_ + .17 * i, .20) for i, q_ in enumerate(((852, 1477), (697, 1209), (697, 1209)))]
a, b = at('s_wave'); q = rule.at(27) + .10; X.add(footsteps(q - a, 3.4, 4), a, .22, .5); X.add(squeal(.22, 5, 900), q, .05, .5) if False else None; X.add(stamp_(), q, .30); X.add(scribble(.30, 40), q - .08, .10, .2); pz(q, D2 * 2, .4); X.add(footsteps(.6, 4.2, 9), q + .26, .20, .6)
# ---- one, two, three ----
for k_, w_, c_ in (('s_h1', 0, (D4, F4, A4)), ('s_h2', 2, (E4, G4, Bb3 * 2)), ('s_h3', 3, (F4, A4, C5))): a, b = at(k_); ep_(a + .02, c_, .15, 1.6); pz(a + .02, c_[0] / 2, .38); X.add(whoosh(.16), a - .06, .08)
X.add(bark(), at('s_h3')[0] + .20, .10, -.3)
a, b = at('s_throw'); r_ = hours.at(7) - .10; X.add(under(whoosh(.34), 3000), r_ - .10, .30, -.4); X.add(slosh(.5, 5, .5), r_ + .10, .12, .1); pad_(a, b, (D3, F3, A3), .11, 800, .2, .2); pz(a + .05, D2 * 2, .34); pz(r_, A2, .34)
a, b = at('s_catch'); q = a + .30; X.add(under(whoosh(.24), 2600), a + .02, .18, -.4); X.add(knock(420, .16), q - .01, .55); X.add(slosh(.4, 8, .5), q + .02, .16); X.add(boing(260, .45), q + .02, .10); X.add(clap(), q + .42, .16)
a, b = at('s_dark'); pad_(a, b + .1, (D2, A2, D3, F3), .15, 520, .5, .3); [X.add(click(1500), a + .12 + .17 * i, .09, (-.5, .3, .6)[i]) for i in range(3)]; tune(a, b, .55, 0, .6)
# ---- the light ----
a, b = at('s_there'); L0 = light.at(3) - .10; pad_(a, at('s_ribbon')[1], (D2, A2, D3, A3), .13, 520, .8, .8, .004); M.add(lighttune(P, 'glass', 2.0), L0, .25); q = L0 + 6 * P + .15; M.add(lighttune(P, 'mbox', 2.0), q, .15); M.add(lighttune(P, 'glass', 1.0), q, .12)
a, b = at('s_alone'); sn = light.at(7); g_ = filt(np.random.default_rng(3).normal(0, 1, int(1.0 * SR)), [400, 1800], 'band') * adsr(1.0, .25, .4); X.add(g_, sn - .10, .10); X.add(ice(1.8, 2400), sn + .05, .09, .3)
a, b = at('s_up'); [X.add(under(footfall(np.random.default_rng(i), .5), 1500), a + .10 + .36 * i, .10, .3 - .1 * i) for i in range(4)]
a, b = at('s_ribbon'); [X.add(rub(.10, 900, 4200), a + .45 + .19 * i, .07) for i in range(3)]; X.add(rub(.07, 1200, 5200), light.at(19) - .02, .11)
# ---- 6:13 ----
a, b = at('s_sun'); pad_(a, at('s_empty')[0] + .1, (D2, A2, D3, A3, D4), .17, 900, .5, .5, .003); ep_(a + .08, (D4, A4), .13, 2.4); ep_(sun.at(2), (F4, C5), .10, 2.2)
a, b = at('s_still'); [X.add(tick(1300), sun.at(6) + .05 + .06 * i, .025, .4 * np.sin(i)) for i in range(8)]; ep_(sun.at(7), (E4, Bb3 * 2), .11, 2.0)
a, b = at('s_empty'); X.add(boom(2.2, 34), sun.at(11) - .06, .50); pad_(sun.at(11) - .08, b - .05, (D2 / 2, D2, D2 * 1.06, A2 * .94), .32, 330, .1, .5, .012); X.add(under(heartbeat(1.0, 2, .2), 600), sun.at(14) + .05, .34); X.add(woodcreak(.7, 150, 60, 21, .2, 6), sun.at(13), .05, .4)
# ---- 10:30 ----
a, b = at('s_off')
for i, q in enumerate(E.OFF3): X.add(clunk(120 - 8 * i, .8), q, .50, (-.4, 0, .4)[i]); X.add(doorslam(.5), q, .42, (-.4, 0, .4)[i]); X.add(click(900), q, .40, (-.4, 0, .4)[i]); X.add(zap(.16, 30 + i), q, .12, (-.4, 0, .4)[i]); pz(q + .01, (A2, G2, F2)[i], .40, .6)
X.add(power_down(.6, 118), t3, .20)
W0 = at('s_queue')[0]; WARM = ((F2, A3, C4, F4), (C3, G3, C4, E4), (D2 * 2, A3, D4, F4), (Bb2, F3, Bb3, D4)); t = t3 + .16
hold = [t3 + .16, why.at(12), why.at(14) + .2, why.at(16) - .02, why.at(18) - .02, why.at(20) - .02]
for i, q in enumerate(hold): c = (WARM[0], WARM[1], WARM[2], WARM[0], WARM[3], WARM[1])[i]; pz(q, c[0], .42, .7); ep_(q, c[1:], .13, 2.4)
pad_(W0, at('s_load')[1], (F2, C3, F3, A3), .14, 900, .5, .4)
a, b = at('s_queue'); X.add(footsteps(b - a, 5.0, 11, .2), a, .11, .4); bu = motor(b - a, 34, 34, .5); X.add(bu * adsr(b - a, .3, .1), a, .07, .4); X.add(rub(.16, 900, 4500), why.at(12) + .10, .07, -.4)
a, b = at('s_load'); bu = motor(b - a, 40, 62, .5); X.add(bu * adsr(b - a, .1, .3), a, .11); X.add(airbrake(.6), a - .05, .10); ba = babble('ep26', b - a, 3, 10); X.add(ba * (np.linspace(1, .5, len(ba)) if ba.ndim == 1 else np.linspace(1, .5, len(ba))[:, None]), a, .05)
[(X.add(pop(430 + 90 * i), q - .02, .18), X.add(ding(1174.7 * (1, 1.122, 1.335)[i]), q - .01, .07)) for i, q in enumerate((why.at(16), why.at(18), why.at(20)))]; X.add(bark(.17), we(why, 21) + .04, .42, .3); X.add(bark(.17, 255), we(why, 21) + .27, .36, .3); X.add(panting(.7), we(why, 21) - .55, .05, .3)
# ---- nobody got out ----
a, b = at('s_shut'); tune(a, b, .85, 0, .8); pad_(a, b, (D2, A2, D3), .18, 460, .2, .3); [X.add(whoosh(.3), a + (b - a) * q, .06) for q in (.16, .48)]
a, b = at('s_home'); q = end.at(6) - .06; EN = ((q, F2, (A3, C4, F4)), (end.at(8), C3, (G3, C4, E4)), (end.at(10) - .02, F2, (A3, C4, F4, A4)))
for t_, lo, c in EN: pz(t_, lo, .46, .9); ep_(t_, c, .15, 2.6)
pad_(a, b, (F2, C3, F3, A3), .16, 1100, .3, .1); M.add(lighttune(.42, 'mbox', 2.0, ((349.23, .5), (440.0, 1.0), (523.25, 1.5)), 1, True), end.at(10) + .1, .16); [X.add(footfall(np.random.default_rng(40 + i), .6), a + .10 + .449 * i, .10, -.4 + .1 * i) for i in range(7)]; [X.add(lampclick(5 + i, False), t_ - .1, .10, p) for i, (t_, p) in enumerate(((end.at(6), -.5), (end.at(8), 0), (end.at(10), .4)))]
c0 = TOT - .42; X.add(woodcreak(.62), TOT - .86, .32, .4); X.add(snap(), TOT - .24, .55, .3); M.b[int((TOT - .24) * SR):] *= .0
for q in (X,): q.b[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR))[:, None]
e_ = np.ones(n); i, j = int(.20 * SR), int(2.60 * SR); e_[i:j] = .66; i, j = int(.54 * SR), int(1.03 * SR); e_[i:j] = .30; e_ = smooth(e_, .02)[:n]; X.b *= e_[:, None]; B.b *= e_[:, None]      # room for one word: "poles"
clear_words(E, V, M, X, B, more={'hook': 12, 'true': 9, 'end': 10, 'sun': 9}); shot_levels(E, V, M, X, B); mixdown(E, 'ep26', V, M, X, B)
